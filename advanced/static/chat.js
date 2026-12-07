
'use strict';

const $ = selector => document.querySelector(selector);

const workspace = $('#workspace');
const box = $('#message');
const list = $('#messages');
const form = $('#composer');
const send = $('#send');
const stop = $('#stop');
const mode = $('#mode');
const palette = $('#palette');
const settings = $('#settingsDialog');

let controller = null;
let action = 'send';
let messageId = '';
let temporaryHistory = [];

const modes = {
    general: {
        title: 'General',
        starters: [
            'Explain something interesting',
            'Help me organize my day',
            'Compare two different ideas'
        ]
    },

    study: {
        title: 'Study Studio',
        starters: [
            'Teach me a difficult concept',
            'Create a practice exam',
            'Check my understanding'
        ]
    },

    coding: {
        title: 'Coding',
        starters: [
            'Help me debug my code',
            'Explain an algorithm',
            'Write code with edge cases'
        ]
    },

    writing: {
        title: 'Writing',
        starters: [
            'Improve my writing',
            'Write a professional email',
            'Give me two versions of an introduction'
        ]
    },

    creative: {
        title: 'Creative Studio',
        starters: [
            'Create a mood and color palette',
            'Brainstorm creative project ideas',
            'Write an image generation prompt'
        ]
    },

    research: {
        title: 'Deep Research',
        starters: [
            'Research a topic with reliable sources',
            'Compare recent studies',
            'Create a referenced research summary'
        ]
    },

    language: {
        title: 'Language Coach',
        starters: [
            'Practice English conversation',
            'Correct my grammar',
            'Teach me useful vocabulary'
        ]
    }
};

function sidebar(open) {
    workspace.classList.toggle('closed', !open);
    $('#toggleSide').setAttribute(
        'aria-expanded', String(open)
    );
}

sidebar(!matchMedia('(max-width: 720px)').matches);

$('#toggleSide').onclick = () => {
    sidebar(workspace.classList.contains('closed'));
};

$('#closeSide').onclick = () => sidebar(false);

$('#search').oninput = event => {
    const query = event.target.value.toLowerCase();

    document.querySelectorAll('.chat-item').forEach(item => {
        item.hidden = !item.querySelector('a')
            .textContent.toLowerCase().includes(query);
    });
};

function fillPrompt(text) {
    box.value = text;
    box.focus();
}

function renderStarters() {
    const container = $('#starters');

    if (!container) return;

    container.replaceChildren();

    modes[mode.value].starters.forEach(text => {
        const button = document.createElement('button');

        button.type = 'button';
        button.className = 'starter';
        button.textContent = text;
        button.onclick = () => fillPrompt(text);

        container.append(button);
    });
}

function chooseMode(value) {
    if (!modes[value]) return;

    mode.value = value;

    if (value === 'research') {
        form.elements.web.checked = true;
    }

    renderStarters();
}

mode.onchange = () => chooseMode(mode.value);

renderStarters();

Object.entries(modes).forEach(([value, config]) => {
    const button = document.createElement('button');

    button.type = 'button';
    button.textContent = config.title;
    button.className = 'starter';

    button.onclick = () => {
        chooseMode(value);
        palette.close();
        box.focus();
    };

    $('#paletteModes').append(button);
});

$('#openPalette').onclick = () => palette.showModal();
$('#closePalette').onclick = () => palette.close();

$('#openSettings').onclick = () => settings.showModal();
$('#closeSettings').onclick = () => settings.close();

document.addEventListener('keydown', event => {
    if ((event.ctrlKey || event.metaKey) &&
        event.key.toLowerCase() === 'k') {

        event.preventDefault();

        if (palette.open) {
            palette.close();
        } else {
            palette.showModal();
        }
    }
});

const language = {
    en: 'en-US',
    ar: 'ar-SA',
    tr: 'tr-TR',
    de: 'de-DE'
}[document.documentElement.lang] || 'en-US';

const Recognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition;

const mic = $('#mic');

if (!Recognition) {
    mic.disabled = true;
    mic.title = 'Voice input unavailable in this browser';
} else {
    const recognition = new Recognition();

    recognition.lang = language;

    recognition.onresult = event => {
        box.value +=
            (box.value ? ' ' : '') +
            event.results[0][0].transcript;
    };

    recognition.onend = () => {
        mic.classList.remove('recording');
    };

    recognition.onerror = () => {
        mic.classList.remove('recording');
    };

    mic.onclick = () => {
        if (mic.classList.contains('recording')) {
            recognition.stop();
            return;
        }

        try {
            recognition.start();
            mic.classList.add('recording');
        } catch {
            mic.classList.remove('recording');
        }
    };
}

$('#attachments').onchange = event => {
    const files = Array.from(event.target.files);

    if (
        files.length > 3 ||
        files.some(file => file.size > 5 * 1024 * 1024)
    ) {
        alert('Select up to 3 files, maximum 5 MB each.');
        event.target.value = '';
        $('#attachmentNames').textContent = '';
        return;
    }

    $('#attachmentNames').textContent =
        files.map(file => file.name).join(' · ');
};

function scrollDown() {
    list.scrollTop = list.scrollHeight;
}

function addButton(container, label, className) {
    const button = document.createElement('button');

    button.type = 'button';
    button.className = className;
    button.textContent = label;

    container.append(button);

    return button;
}

function appendMessage(role, text) {
    const article = document.createElement('article');

    article.className = 'message ' + role;

    const label = document.createElement('div');
    label.className = 'message-label';
    label.textContent = role === 'user' ? 'You' : 'ZAKI AI';

    const bubble = document.createElement('div');
    bubble.className = 'bubble';
    bubble.textContent = text;

    const controls = document.createElement('div');
    controls.className = 'message-actions';

    addButton(controls, 'Copy', 'copy');

    if (role === 'assistant') {
        addButton(controls, 'Read aloud', 'speak');
    }

    article.append(label, bubble, controls);
    list.append(article);

    scrollDown();

    return bubble;
}

list.addEventListener('click', async event => {
    const button = event.target.closest('button');

    if (!button) return;

    const message = button.closest('.message');

    if (!message) return;

    const bubble = message.querySelector('.bubble');
    const text = bubble.innerText;

    if (button.classList.contains('copy')) {
        try {
            await navigator.clipboard.writeText(text);
            button.textContent = 'Copied';

            setTimeout(() => {
                button.textContent = 'Copy';
            }, 1500);
        } catch {
            button.textContent = 'Copy failed';
        }
    }

    if (button.classList.contains('speak')) {
        if (!('speechSynthesis' in window)) return;

        speechSynthesis.cancel();

        const utterance =
            new SpeechSynthesisUtterance(text);

        utterance.lang = language;

        speechSynthesis.speak(utterance);
    }

    if (
        button.classList.contains('edit') ||
        button.classList.contains('regen')
    ) {
        if (controller || !message.dataset.mid) return;

        if (!confirm(
            'This will replace this answer and later messages. Continue?'
        )) return;

        messageId = message.dataset.mid;

        action = button.classList.contains('edit')
            ? 'edit'
            : 'regenerate';

        fillPrompt(text);

        if (action === 'regenerate') {
            form.requestSubmit();
        }
    }
});

function showSuggestions(bubble, suggestions) {
    const container = document.createElement('div');
    container.className = 'suggestions';

    suggestions.slice(0, 3).forEach(text => {
        const button = addButton(
            container, text, 'starter'
        );

        button.onclick = () => fillPrompt(text);
    });

    bubble.parentNode.append(container);
}

form.addEventListener('submit', async event => {
    event.preventDefault();

    if (controller) return;

    const text = box.value.trim();

    if (!text) return;

    const data = new FormData(form);

    data.delete('attachments');

    for (const file of $('#attachments').files) {
        if (file.name && file.size > 0) {
            data.append('attachments', file);
        }
    }

    data.set('action', action);
    data.set('message_id', messageId);

    const temporary = data.get('temporary') === '1';

    if (temporary) {
        data.set(
            'temporary_history',
            JSON.stringify(temporaryHistory.slice(-12))
        );
    }

    action = 'send';
    messageId = '';

    controller = new AbortController();

    send.disabled = true;
    stop.hidden = false;

    $('#welcome')?.remove();

    appendMessage('user', text);

    const bubble = appendMessage('assistant', '');

    bubble.classList.add('thinking');

    box.value = '';

    let reply = '';
    let completed = false;
    let chatId = null;

    try {
        const response = await fetch('/api/answer', {
            method: 'POST',
            body: data,
            signal: controller.signal
        });

        if (!response.ok) {
            let error = {};

            try {
                error = await response.json();
            } catch {}

            throw new Error(
                error.error || 'Request failed. Refresh and try again.'
            );
        }

        const reader = response.body.getReader();
        const decoder = new TextDecoder();

        let pending = '';

        function processLine(line) {
            if (!line.trim()) return;

            const result = JSON.parse(line);

            if (result.error) {
                throw new Error(result.error);
            }

            if (result.delta) {
                bubble.classList.remove('thinking');

                reply += result.delta;
                bubble.textContent = reply;
            }

            if (result.image) {
                const image = document.createElement('img');

                image.src =
                    'data:image/png;base64,' + result.image;

                image.alt = 'Generated image';
                image.className = 'generated-image';

                bubble.append(image);
            }

            if (result.done) {
                completed = true;
                chatId = result.id;

                if (result.suggestions) {
                    showSuggestions(
                        bubble, result.suggestions
                    );
                }
            }

            scrollDown();
        }

        while (true) {
            const {done, value} = await reader.read();

            if (done) break;

            pending += decoder.decode(
                value, {stream: true}
            );

            const lines = pending.split('\n');
            pending = lines.pop();

            lines.forEach(processLine);
        }

        pending += decoder.decode();

        if (pending.trim()) {
            processLine(pending);
        }

        if (!completed) {
            throw new Error('The response was interrupted.');
        }

        if (temporary && reply) {
            temporaryHistory.push(
                {role: 'user', content: text},
                {role: 'assistant', content: reply}
            );
        }

        if (chatId && !temporary) {
            window.location.href =
                '/chat?id=' + encodeURIComponent(chatId);
        }

    } catch (error) {
        const notice = document.createElement('p');

        notice.textContent =
            error.name === 'AbortError'
                ? 'Generation stopped.'
                : error.message;

        bubble.append(notice);

        if (!box.value) {
            box.value = text;
        }

    } finally {
        bubble.classList.remove('thinking');

        controller = null;
        send.disabled = false;
        stop.hidden = true;

        $('#attachments').value = '';
        $('#attachmentNames').textContent = '';
    }
});

stop.onclick = () => controller?.abort();

form.elements.temporary.onchange = () => {
    temporaryHistory = [];
};

$('#exportText').onclick = () => {
    const content = Array.from(
        document.querySelectorAll('.message')
    ).map(message => {
        const role = message.classList.contains('user')
            ? 'You'
            : 'ZAKI AI';

        return '## ' + role + '\n\n' +
            message.querySelector('.bubble').innerText;
    }).join('\n\n---\n\n');

    const blob = new Blob(
        ['# ZAKI AI Conversation\n\n' + content],
        {type: 'text/markdown;charset=utf-8'}
    );

    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');

    link.href = url;
    link.download = 'zaki-conversation.md';
    link.click();

    setTimeout(() => URL.revokeObjectURL(url), 1000);
};

$('#exportPDF').onclick = () => window.print();

box.addEventListener('keydown', event => {
    if (
        event.key === 'Enter' &&
        !event.shiftKey &&
        !event.isComposing
    ) {
        event.preventDefault();
        form.requestSubmit();
    }
});

scrollDown();

// ========================================
// ZAKI AI — PREMIUM WORKSPACE INTERACTIONS
// ========================================

const mainWorkspace = $('.chat-main');

function updateWorkspaceLayout() {
    const hasMessages =
        list.querySelector('.message') !== null;

    mainWorkspace.classList.toggle(
        'is-empty',
        !hasMessages
    );
}

// Automatically move the composer
// when a conversation begins.

const workspaceObserver = new MutationObserver(() => {
    updateWorkspaceLayout();
});

workspaceObserver.observe(list, {
    childList: true
});

updateWorkspaceLayout();


// Sidebar AI modes

function highlightActiveMode() {
    document.querySelectorAll('.nav-button')
        .forEach(button => {
            const active =
                button.dataset.mode === mode.value;

            button.classList.toggle('active', active);

            button.setAttribute(
                'aria-pressed',
                String(active)
            );
        });
}

document.querySelectorAll('.nav-button')
    .forEach(button => {

        button.addEventListener('click', () => {

            chooseMode(button.dataset.mode);

            highlightActiveMode();

            if (matchMedia('(max-width: 720px)').matches) {
                sidebar(false);
            }

            box.focus();
        });
    });

mode.addEventListener(
    'change',
    highlightActiveMode
);

$('#paletteModes').addEventListener(
    'click',
    highlightActiveMode
);

highlightActiveMode();


// Welcome suggestion buttons

document.querySelectorAll('[data-prompt]')
    .forEach(button => {

        button.addEventListener('click', () => {

            const selectedMode =
                button.dataset.starterMode;

            if (selectedMode) {
                chooseMode(selectedMode);
            }

            fillPrompt(button.dataset.prompt);

            highlightActiveMode();

            resizeComposer();
        });
    });


// Automatically resize the message input

function resizeComposer() {

    box.style.height = 'auto';

    box.style.height =
        Math.min(
            Math.max(box.scrollHeight, 52),
            180
        ) + 'px';
}

box.addEventListener('input', resizeComposer);

form.addEventListener('submit', () => {
    requestAnimationFrame(resizeComposer);
});

resizeComposer();


// Close conversation menus when
// clicking outside them.

document.addEventListener('click', event => {

    document.querySelectorAll('.chat-item details[open]')
        .forEach(menu => {

            if (!menu.contains(event.target)) {
                menu.open = false;
            }
        });
});


// Highlight the current conversation.

const currentChatId =
    new URLSearchParams(location.search).get('id');

document.querySelectorAll('.chat-link')
    .forEach(link => {

        const linkId =
            new URL(link.href)
                .searchParams.get('id');

        if (currentChatId && linkId === currentChatId) {

            link.setAttribute(
                'aria-current',
                'page'
            );
        }
    });
