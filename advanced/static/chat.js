
"use strict";

/* ==================================================
   ZAKI AI — Interactive Workspace
   ================================================== */

(() => {

    const $ = (selector, root = document) =>
        root.querySelector(selector);

    const $$ = (selector, root = document) =>
        Array.from(root.querySelectorAll(selector));

    const workspace = $("#workspace");
    const form = $("#composer");
    const box = $("#message");
    const list = $("#messages");
    const send = $("#send");
    const stop = $("#stop");
    const mode = $("#mode");
    const palette = $("#palette");
    const settings = $("#settingsDialog");

    if (!workspace || !form || !box || !list) return;

    const csrf = window.ZAKI?.csrf ||
        $('meta[name="csrf-token"]')?.content ||
        form.elements.csrf?.value;

    const mobile = matchMedia("(max-width: 768px)");

    let controller = null;
    let action = "send";
    let messageId = "";
    let editingText = "";
    let temporary = false;
    let temporaryHistory = [];
    let attachments = [];
    let recognition = null;
    let recording = false;
    let activeMenu = null;

    const rawMessages = new WeakMap();

    const modes = {
        general: {
            title: "General",
            icon: "sparkles",
            starters: [
                "Explain something interesting",
                "Help me organize my day",
                "Compare two different ideas"
            ]
        },

        study: {
            title: "Study Studio",
            icon: "book",
            starters: [
                "Teach me a difficult concept",
                "Create a practice exam",
                "Test my understanding"
            ]
        },

        coding: {
            title: "Coding",
            icon: "code",
            starters: [
                "Help me debug my code",
                "Explain an algorithm",
                "Write code with edge cases"
            ]
        },

        writing: {
            title: "Writing",
            icon: "edit",
            starters: [
                "Improve my writing",
                "Write a professional email",
                "Give me two versions of an introduction"
            ]
        },

        creative: {
            title: "Creative Studio",
            icon: "image",
            starters: [
                "Create a mood and color palette",
                "Brainstorm creative ideas",
                "Design an image concept"
            ]
        },

        research: {
            title: "Deep Research",
            icon: "globe",
            starters: [
                "Research a topic with reliable sources",
                "Compare recent studies",
                "Create a referenced research summary"
            ]
        },

        language: {
            title: "Language Coach",
            icon: "book",
            starters: [
                "Practice English conversation",
                "Correct my grammar",
                "Teach me useful vocabulary"
            ]
        }
    };

    const speechLanguages = {
        en: "en-US",
        ar: "ar-SA",
        tr: "tr-TR",
        de: "de-DE",
        fr: "fr-FR",
        es: "es-ES",
        it: "it-IT",
        pt: "pt-BR",
        ru: "ru-RU",
        zh: "zh-CN",
        ja: "ja-JP",
        ko: "ko-KR",
        hi: "hi-IN",
        ur: "ur-PK",
        fa: "fa-IR"
    };


    /* ==================================================
       01. SHARED HELPERS
       ================================================== */

    function notify(message) {
        if (typeof window.showToast === "function") {
            window.showToast(message);
        } else {
            alert(message);
        }
    }

    function icon(name) {
        const svg = document.createElementNS(
            "http://www.w3.org/2000/svg",
            "svg"
        );

        svg.setAttribute("class", "icon");
        svg.setAttribute("aria-hidden", "true");

        const use = document.createElementNS(
            "http://www.w3.org/2000/svg",
            "use"
        );

        use.setAttribute("href", "#icon-" + name);

        svg.append(use);

        return svg;
    }

    function iconButton(name, label, callback) {
        const button = document.createElement("button");

        button.type = "button";
        button.className = "icon-button";
        button.title = label;
        button.setAttribute("aria-label", label);
        button.append(icon(name));
        button.addEventListener("click", callback);

        return button;
    }

    function bind(selector, event, callback) {
        $(selector)?.addEventListener(event, callback);
    }

    function field(name) {
        return form.elements.namedItem(name);
    }

    function setField(name, value) {
        let element = field(name);

        if (!element) {
            element = document.createElement("input");
            element.type = "hidden";
            element.name = name;
            form.append(element);
        }

        if (element.type === "checkbox") {
            element.checked = value === "1";
        } else {
            element.value = value;
        }
    }

    function enabled(name) {
        const element = field(name);

        if (!element) return false;

        return element.type === "checkbox"
            ? element.checked
            : element.value === "1";
    }

    async function copyText(text) {
        try {
            await navigator.clipboard.writeText(text);
            notify("Copied to clipboard.");
        } catch {
            notify("Clipboard access is unavailable.");
        }
    }

    function scrollBottom(force = false) {
        const scroll = $(".chat-scroll") || list;

        const distance =
            scroll.scrollHeight -
            scroll.scrollTop -
            scroll.clientHeight;

        if (force || distance < 180) {
            scroll.scrollTop = scroll.scrollHeight;
        }
    }

    function resizeComposer() {
        box.style.height = "auto";

        box.style.height =
            Math.min(box.scrollHeight, 180) + "px";
    }

    function fillPrompt(text) {
        if (controller) return;

        box.value = text;
        resizeComposer();
        box.focus();
    }

    function chatId() {
        return field("chat_id")?.value || "";
    }

    function setChatId(value) {
        setField("chat_id", value ? String(value) : "");
    }

    function setBusy(busy) {
        if (send) {
            send.hidden = busy;
            send.disabled = busy;
        }

        if (stop) {
            stop.hidden = !busy;
            stop.disabled = false;
        }

        box.setAttribute("aria-busy", String(busy));
        form.classList.toggle("generating", busy);
    }


    /* ==================================================
       02. SIDEBAR
       ================================================== */

    function sidebar(open) {
        workspace.classList.toggle(
            "sidebar-collapsed",
            !open && !mobile.matches
        );

        workspace.classList.toggle(
            "sidebar-open",
            open && mobile.matches
        );

        const overlay = $(".sidebar-overlay");

        if (overlay) {
            overlay.hidden = !(open && mobile.matches);
        }

        $("#toggleSide")?.setAttribute(
            "aria-expanded",
            String(open)
        );
    }

    sidebar(!mobile.matches);

    bind("#toggleSide", "click", () => {
        const open = mobile.matches
            ? workspace.classList.contains("sidebar-open")
            : !workspace.classList.contains(
                "sidebar-collapsed"
            );

        sidebar(!open);
    });

    bind(".sidebar-overlay", "click", () => {
        sidebar(false);
    });

    mobile.addEventListener("change", () => {
        sidebar(!mobile.matches);
    });


    /* ==================================================
       03. CONVERSATION SEARCH
       ================================================== */

    bind("#search", "input", event => {
        const query = event.target.value
            .trim()
            .toLocaleLowerCase();

        $$(".conversation-item, .chat-item").forEach(item => {
            const title = $(
                ".conversation-title, .conversation-link, a",
                item
            );

            item.hidden = !(
                title?.textContent || ""
            ).toLocaleLowerCase().includes(query);

            if (query && !item.hidden) {
                const details = item.closest("details");

                if (details) details.open = true;
            }
        });
    });


    /* ==================================================
       04. DROPDOWN MENUS
       ================================================== */

    function closeMenus() {
        $$(".dropdown-menu").forEach(menu => {
            menu.hidden = true;
        });

        $$("[data-menu], [data-menu-toggle]").forEach(button => {
            button.setAttribute("aria-expanded", "false");
        });

        activeMenu = null;
    }

    function toggleMenu(menu, trigger) {
        if (!menu) return;

        const wasOpen = !menu.hidden;

        closeMenus();

        if (wasOpen) return;

        menu.hidden = false;
        activeMenu = menu;

        trigger?.setAttribute("aria-expanded", "true");

        if (menu.classList.contains("conversation-menu")) {
            const rect = trigger.getBoundingClientRect();

            menu.classList.add("floating-menu");

            const width = menu.offsetWidth;
            const height = menu.offsetHeight;

            menu.style.left = Math.max(
                8,
                Math.min(
                    rect.right - width,
                    window.innerWidth - width - 8
                )
            ) + "px";

            menu.style.top = Math.max(
                8,
                Math.min(
                    rect.bottom + 5,
                    window.innerHeight - height - 8
                )
            ) + "px";
        }
    }

    document.addEventListener("click", event => {
        const trigger = event.target.closest(
            "[data-menu], [data-menu-toggle]"
        );

        if (trigger) {
            const id = trigger.dataset.menu ||
                trigger.dataset.menuToggle;

            const menu = document.getElementById(
                id.replace(/^#/, "")
            );

            if (menu) {
                event.preventDefault();
                toggleMenu(menu, trigger);
                return;
            }
        }

        if (
            activeMenu &&
            !activeMenu.contains(event.target)
        ) {
            closeMenus();
        }
    });

    const menuPairs = [
        ["#accountButton", "#accountMenu"],
        ["#modeButton", "#modeMenu"],
        ["#toolsButton", "#toolsMenu"],
        ["#moreButton", "#moreMenu"],
        ["#headerMore", "#headerMenu"]
    ];

    menuPairs.forEach(([buttonSelector, menuSelector]) => {
        const button = $(buttonSelector);

        if (
            button &&
            !button.dataset.menu &&
            !button.dataset.menuToggle
        ) {
            button.addEventListener("click", event => {
                event.stopPropagation();
                toggleMenu($(menuSelector), button);
            });
        }
    });


    /* ==================================================
       05. AI MODES AND PROMPT STARTERS
       ================================================== */

    function renderStarters() {
        const container = $("#starters");

        if (!container) return;

        const config = modes[mode?.value] || modes.general;

        container.replaceChildren();

        config.starters.forEach(text => {
            const button = document.createElement("button");

            button.type = "button";
            button.append(
                icon(config.icon),
                document.createTextNode(text)
            );

            button.addEventListener("click", () => {
                fillPrompt(text);
            });

            container.append(button);
        });
    }

    function chooseMode(value) {
        if (!modes[value] || controller) return;

        setField("mode", value);

        const label = $("#selectedModeLabel");

        if (label) {
            label.textContent = modes[value].title;
        }

        $$("[data-mode]").forEach(button => {
            const active = button.dataset.mode === value;

            button.classList.toggle("active", active);
            button.setAttribute(
                "aria-pressed",
                String(active)
            );
        });

        if (value === "research") {
            setField("web", "1");
        }

        renderStarters();
        updateTools();
        closeMenus();

        if (palette?.open) palette.close();
    }

    document.addEventListener("click", event => {
        const button = event.target.closest("[data-mode]");

        if (button) {
            event.preventDefault();
            chooseMode(button.dataset.mode);
        }

        const starter = event.target.closest("[data-prompt]");

        if (starter) {
            fillPrompt(starter.dataset.prompt);
        }
    });

    mode?.addEventListener("change", () => {
        chooseMode(mode.value);
    });


    /* ==================================================
       06. COMMAND PALETTE
       ================================================== */

    function renderPalette(query = "") {
        const container = $("#paletteModes");

        if (!container) return;

        container.replaceChildren();

        Object.entries(modes).forEach(([value, config]) => {
            if (
                !config.title.toLowerCase()
                    .includes(query.toLowerCase())
            ) return;

            const button = document.createElement("button");

            button.type = "button";
            button.className = "mode-option";

            const symbol = document.createElement("span");
            symbol.className = "mode-icon";
            symbol.append(icon(config.icon));

            const label = document.createElement("span");
            label.className = "mode-information";

            const title = document.createElement("strong");
            title.textContent = config.title;

            label.append(title);
            button.append(symbol, label);

            button.addEventListener("click", () => {
                chooseMode(value);
                box.focus();
            });

            container.append(button);
        });
    }

    function openPalette() {
        if (!palette || palette.open) return;

        closeMenus();
        renderPalette();

        palette.showModal();

        $("#commandSearch")?.focus();
    }

    bind("#openPalette", "click", openPalette);

    bind("#closePalette", "click", () => {
        palette?.close();
    });

    bind("#commandSearch", "input", event => {
        renderPalette(event.target.value);
    });

    document.addEventListener("keydown", event => {
        if (
            (event.ctrlKey || event.metaKey) &&
            event.key.toLowerCase() === "k"
        ) {
            event.preventDefault();
            openPalette();
        }

        if (event.key === "Escape") {
            closeMenus();

            if (mobile.matches) sidebar(false);
        }
    });


    /* ==================================================
       07. ACCOUNT SETTINGS
       ================================================== */

    function openSettings() {
        closeMenus();

        if (settings && !settings.open) {
            settings.showModal();
        }
    }

    bind("#openSettings", "click", openSettings);

    bind("#closeSettings", "click", () => {
        settings?.close();
    });

    document.addEventListener("click", event => {
        const open = event.target.closest(
            "[data-open-settings]"
        );

        if (open) openSettings();

        const tab = event.target.closest(
            "[data-settings-tab]"
        );

        if (tab) {
            const selected = tab.dataset.settingsTab;

            $$("[data-settings-tab]").forEach(item => {
                const active =
                    item.dataset.settingsTab === selected;

                item.classList.toggle("active", active);
                item.setAttribute(
                    "aria-selected",
                    String(active)
                );
            });

            $$("[data-settings-panel]").forEach(panel => {
                panel.hidden =
                    panel.dataset.settingsPanel !== selected;
            });
        }

        const themeButton = event.target.closest(
            "[data-theme-value], [data-appearance]"
        );

        if (themeButton) {
            const value = themeButton.dataset.themeValue ||
                themeButton.dataset.appearance;

            if (window.updateZAKISettings) {
                window.updateZAKISettings({
                    theme: value
                }).catch(() => {
                    notify("Unable to save appearance.");
                });
            }
        }
    });

    document.addEventListener("zaki:settings", () => {
        $$("[data-theme-value], [data-appearance]")
            .forEach(button => {
                const value = button.dataset.themeValue ||
                    button.dataset.appearance;

                const active = value === window.ZAKI?.theme;

                button.classList.toggle("active", active);
                button.setAttribute(
                    "aria-pressed",
                    String(active)
                );
            });
    });

    $$("dialog").forEach(dialog => {
        dialog.addEventListener("click", event => {
            if (event.target !== dialog) return;

            const rect = dialog.getBoundingClientRect();

            const outside =
                event.clientX < rect.left ||
                event.clientX > rect.right ||
                event.clientY < rect.top ||
                event.clientY > rect.bottom;

            if (outside) dialog.close();
        });
    });


    /* ==================================================
       08. CHAT MANAGEMENT
       ================================================== */

    async function manageChat(id, operation, title = "") {
        if (controller) {
            notify("Stop the current response first.");
            return;
        }

        const data = new FormData();

        data.set("csrf", csrf);
        data.set("chat_id", id);
        data.set("action", operation);
        data.set("title", title);
        data.set("ajax", "1");

        try {
            const response = await fetch("/chat/manage", {
                method: "POST",
                body: data,
                credentials: "same-origin"
            });

            if (!response.ok) {
                throw new Error("Unable to update conversation.");
            }

            const result = await response.json();

            if (result.error || result.success === false) {
                throw new Error(
                    result.error || "Update failed."
                );
            }

            if (
                operation === "delete" &&
                String(id) === chatId()
            ) {
                location.href = "/chat";
            } else {
                location.reload();
            }

        } catch (error) {
            notify(error.message);
        }
    }

    document.addEventListener("click", event => {
        const button = event.target.closest(
            "[data-chat-action]"
        );

        if (!button) return;

        event.preventDefault();

        const item = button.closest(
            ".conversation-item, .chat-item"
        );

        const id = button.dataset.chatId ||
            item?.dataset.chatId ||
            item?.dataset.id;

        const operation = button.dataset.chatAction;

        if (!id) {
            notify("Conversation could not be identified.");
            return;
        }

        closeMenus();

        if (operation === "rename") {
            const oldTitle = $(
                ".conversation-title",
                item || document
            )?.textContent.trim() || "";

            const title = prompt(
                "Enter a new conversation title:",
                oldTitle
            );

            if (title === null) return;

            const cleaned = title.trim();

            if (!cleaned || cleaned.length > 80) {
                notify("Enter a title of 1–80 characters.");
                return;
            }

            manageChat(id, "rename", cleaned);

        } else if (operation === "delete") {

            if (confirm(
                "Permanently delete this conversation?"
            )) {
                manageChat(id, "delete");
            }

        } else if (
            operation === "pin" ||
            operation === "archive"
        ) {
            manageChat(id, operation);
        }
    });


    /* ==================================================
       09. ATTACHMENTS
       ================================================== */

    const fileInput = $("#attachments") ||
        $('input[type="file"]', form);

    const allowedTypes = [
        "application/pdf",
        "image/png",
        "image/jpeg"
    ];

    function renderAttachments() {
        const container = $("#attachmentPreviews") ||
            $("#attachmentNames") ||
            $(".attachment-previews");

        if (!container) return;

        container.replaceChildren();
        container.hidden = attachments.length === 0;

        attachments.forEach((file, index) => {
            const chip = document.createElement("div");

            chip.className = "attachment-chip";

            const name = document.createElement("span");
            name.textContent = file.name;
            name.title = file.name;

            const remove = iconButton(
                "close",
                "Remove attachment",
                () => {
                    attachments.splice(index, 1);
                    renderAttachments();
                }
            );

            chip.append(
                icon(
                    file.type.startsWith("image/")
                        ? "image"
                        : "attachment"
                ),
                name,
                remove
            );

            container.append(chip);
        });
    }

    function addFiles(files) {
        if (controller) return;

        Array.from(files).forEach(file => {
            if (attachments.length >= 3) {
                notify("You can attach up to three files.");
                return;
            }

            if (!allowedTypes.includes(file.type)) {
                notify("Please use PDF, PNG or JPEG files.");
                return;
            }

            if (file.size > 5 * 1024 * 1024) {
                notify("Each attachment must be under 5 MB.");
                return;
            }

            const duplicate = attachments.some(item =>
                item.name === file.name &&
                item.size === file.size &&
                item.lastModified === file.lastModified
            );

            if (!duplicate) attachments.push(file);
        });

        renderAttachments();
    }

    fileInput?.addEventListener("change", () => {
        addFiles(fileInput.files);

        // Reset so the same file can be selected again.
        fileInput.value = "";
    });

    ["#attachButton", "#attachmentButton", "#attach"]
        .forEach(selector => {
            bind(selector, "click", () => {
                fileInput?.click();
            });
        });

    form.addEventListener("dragover", event => {
        if (event.dataTransfer?.types.includes("Files")) {
            event.preventDefault();
        }
    });

    form.addEventListener("drop", event => {
        if (!event.dataTransfer?.files.length) return;

        event.preventDefault();
        addFiles(event.dataTransfer.files);
    });

    box.addEventListener("paste", event => {
        const files = event.clipboardData?.files;

        if (files?.length) {
            addFiles(files);
        }
    });


    /* ==================================================
       10. CHAT TOOLS
       ================================================== */

    function updateTools() {
        const labels = {
            web: "Web search",
            generate_image: "Image generation",
            temporary: "Temporary chat"
        };

        $$("[data-tool]").forEach(button => {
            const name = button.dataset.tool;

            button.setAttribute(
                "aria-pressed",
                String(enabled(name))
            );
        });

        const container = $("#activeTools") ||
            $(".active-tools");

        if (!container) return;

        container.replaceChildren();

        Object.entries(labels).forEach(([name, label]) => {
            if (!enabled(name)) return;

            const chip = document.createElement("span");
            chip.className = "tool-chip";

            chip.append(document.createTextNode(label));

            chip.append(iconButton(
                "close",
                "Disable " + label,
                () => toggleTool(name)
            ));

            container.append(chip);
        });

        container.hidden = !container.children.length;
    }

    function clearConversation() {
        $$(".message", list).forEach(message => {
            message.remove();
        });

        $$(".follow-up-suggestions").forEach(item => {
            item.remove();
        });

        const welcome = $("#welcome");

        if (welcome) welcome.hidden = false;

        const starters = $("#starters");

        if (starters) starters.hidden = false;

        workspace.classList.add("empty-chat");
        $(".chat-main")?.classList.add("empty-chat");
    }

    function setTemporary(value) {
        if (controller || temporary === value) return;

        if (
            list.querySelector(".message") &&
            !confirm(
                "Start a separate conversation? " +
                "Unsaved temporary messages will be lost."
            )
        ) {
            return;
        }

        temporary = value;
        temporaryHistory = [];

        setField("temporary", value ? "1" : "0");
        setChatId("");

        action = "send";
        messageId = "";

        clearConversation();

        history.replaceState({}, "", "/chat");

        const banner = $("#temporaryBanner") ||
            $(".temporary-banner");

        if (banner) banner.hidden = !value;

        updateTools();
    }

    function toggleTool(name) {
        if (controller) return;

        if (name === "temporary") {
            setTemporary(!temporary);
            return;
        }

        if (!["web", "generate_image"].includes(name)) {
            return;
        }

        setField(name, enabled(name) ? "0" : "1");
        updateTools();
        closeMenus();
    }

    document.addEventListener("click", event => {
        const button = event.target.closest("[data-tool]");

        if (button) {
            event.preventDefault();
            toggleTool(button.dataset.tool);
        }
    });


    /* ==================================================
       11. VOICE INPUT
       ================================================== */

    function currentSpeechLanguage() {
        const language =
            window.ZAKI?.language ||
            document.documentElement.lang ||
            "en";

        return speechLanguages[language] || "en-US";
    }

    function stopRecording() {
        if (recognition) {
            try {
                recognition.stop();
            } catch {
                // Recognition may already have stopped.
            }
        }
    }

    function startVoice() {
        if (recording) {
            stopRecording();
            return;
        }

        const SpeechRecognition =
            window.SpeechRecognition ||
            window.webkitSpeechRecognition;

        if (!SpeechRecognition) {
            notify(
                "Voice input is not supported by this browser."
            );
            return;
        }

        recognition = new SpeechRecognition();

        recognition.lang = currentSpeechLanguage();
        recognition.continuous = false;
        recognition.interimResults = false;

        recognition.onstart = () => {
            recording = true;

            $("#mic")?.classList.add("recording");

            $("#mic")?.setAttribute(
                "aria-pressed",
                "true"
            );
        };

        recognition.onresult = event => {
            const transcript = Array.from(event.results)
                .map(result => result[0].transcript)
                .join(" ");

            box.value = (
                box.value + " " + transcript
            ).trim();

            resizeComposer();
        };

        recognition.onerror = () => {
            notify(
                "Voice input failed. Check microphone permissions."
            );
        };

        recognition.onend = () => {
            recording = false;

            $("#mic")?.classList.remove("recording");

            $("#mic")?.setAttribute(
                "aria-pressed",
                "false"
            );
        };

        try {
            recognition.start();
        } catch {
            notify("Unable to start voice input.");
        }
    }

    bind("#mic", "click", startVoice);


    /* ==================================================
       12. READ ALOUD
       ================================================== */

    function speak(text) {
        if (!("speechSynthesis" in window)) {
            notify("Read aloud is unavailable.");
            return;
        }

        if (speechSynthesis.speaking) {
            speechSynthesis.cancel();
            return;
        }

        const utterance = new SpeechSynthesisUtterance(text);

        utterance.lang = currentSpeechLanguage();
        utterance.rate = 1;
        utterance.pitch = 1;

        const voices = speechSynthesis.getVoices();

        const voice = voices.find(item =>
            item.lang.toLowerCase() ===
            utterance.lang.toLowerCase()
        ) || voices.find(item =>
            item.lang.split("-")[0] ===
            utterance.lang.split("-")[0]
        );

        if (voice) utterance.voice = voice;

        speechSynthesis.speak(utterance);
    }


    /* ==================================================
       13. MESSAGE RENDERING
       ================================================== */

    function messageBubble(message) {
        return $(
            ".message-bubble, .bubble",
            message
        );
    }

    function messageText(message) {
        return rawMessages.get(message) ??
            message.dataset.raw ??
            messageBubble(message)?.innerText ??
            "";
    }

    function showConversation() {
        const welcome = $("#welcome");

        if (welcome) welcome.hidden = true;

        const starters = $("#starters");

        if (starters) starters.hidden = true;

        workspace.classList.remove("empty-chat");
        $(".chat-main")?.classList.remove("empty-chat");
    }

    function appendMessage(role, content, id = "") {
        showConversation();

        const message = document.createElement("article");

        message.className = "message " + role;
        message.dataset.role = role;

        if (id) message.dataset.id = String(id);

        if (role === "assistant") {
            const author = document.createElement("div");

            author.className = "message-author";

            const avatar = document.createElement("img");

            avatar.src = "/static/logo.svg";
            avatar.alt = "";
            avatar.className = "assistant-avatar";

            const label = document.createElement("strong");
            label.textContent = "ZAKI AI";

            author.append(avatar, label);
            message.append(author);
        }

        const bubble = document.createElement("div");

        bubble.className = "message-bubble";
        bubble.textContent = content;

        message.append(bubble);

        rawMessages.set(message, content);

        list.append(message);

        scrollBottom(true);

        return message;
    }

    function addMessageActions(message) {
        $(".message-actions", message)?.remove();

        const actions = document.createElement("div");

        actions.className = "message-actions";

        const role = message.dataset.role ||
            (
                message.classList.contains("user")
                    ? "user"
                    : "assistant"
            );

        actions.append(iconButton(
            "copy",
            "Copy message",
            () => copyText(messageText(message))
        ));

        if (role === "assistant") {
            actions.append(iconButton(
                "volume",
                "Read aloud",
                () => speak(
                    messageBubble(message)?.innerText || ""
                )
            ));

            if (message.dataset.id && !temporary) {
                actions.append(iconButton(
                    "refresh",
                    "Regenerate response",
                    () => regenerate(message)
                ));
            }

        } else if (message.dataset.id && !temporary) {

            actions.append(iconButton(
                "edit",
                "Edit message",
                () => editMessage(message)
            ));
        }

        message.append(actions);
    }


    /* ==================================================
       14. MARKDOWN AND CODE BLOCKS
       ================================================== */

    function enhanceCodeBlocks(message) {
        $$("pre", message).forEach(pre => {
            if (pre.parentElement.classList.contains(
                "code-block-wrapper"
            )) return;

            const code = $("code", pre);

            const language = Array.from(
                code?.classList || []
            ).find(name =>
                name.startsWith("language-")
            )?.replace("language-", "") || "Code";

            const wrapper = document.createElement("div");

            wrapper.className = "code-block-wrapper";

            const header = document.createElement("div");

            header.className = "code-block-header";

            const label = document.createElement("span");
            label.textContent = language;

            const copy = iconButton(
                "copy",
                "Copy code",
                () => copyText(code?.textContent ||
                    pre.textContent)
            );

            header.append(label, copy);

            pre.before(wrapper);
            wrapper.append(header, pre);
        });
    }

    function renderFormatted(message, html) {
        const bubble = messageBubble(message);

        if (!bubble) return;

        // Only use HTML returned by the backend's
        // sanitized Markdown renderer.
        bubble.innerHTML = html;

        enhanceCodeBlocks(message);

        $$("a", bubble).forEach(link => {
            link.target = "_blank";
            link.rel = "noopener noreferrer";
        });
    }

    async function formatResponse(message, content) {
        const data = new FormData();

        data.set("csrf", csrf);
        data.set("content", content);

        try {
            const response = await fetch("/api/format", {
                method: "POST",
                body: data,
                credentials: "same-origin"
            });

            if (!response.ok) return;

            const result = await response.json();

            if (typeof result.html === "string") {
                renderFormatted(message, result.html);
            }

        } catch {
            // Preserve the readable plain-text response.
        }
    }


    /* ==================================================
       15. FOLLOW-UP SUGGESTIONS
       ================================================== */

    function renderSuggestions(suggestions) {
        $$(".follow-up-suggestions").forEach(item => {
            item.remove();
        });

        if (!Array.isArray(suggestions)) return;

        const container = document.createElement("div");

        container.className = "follow-up-suggestions";

        suggestions.slice(0, 4).forEach(text => {
            if (typeof text !== "string") return;

            const button = document.createElement("button");

            button.type = "button";
            button.textContent = text;

            button.addEventListener("click", () => {
                fillPrompt(text);
            });

            container.append(button);
        });

        if (container.children.length) {
            list.append(container);
        }
    }


    /* ==================================================
       16. EDIT AND REGENERATE
       ================================================== */

    function cancelEditing() {
        action = "send";
        messageId = "";
        editingText = "";

        const banner = $("#editingBanner") ||
            $(".editing-banner");

        if (banner) banner.hidden = true;
    }

    function editMessage(message) {
        if (controller || temporary) return;

        messageId = message.dataset.id || "";

        if (!messageId) return;

        action = "edit";
        editingText = messageText(message);

        const banner = $("#editingBanner") ||
            $(".editing-banner");

        if (banner) banner.hidden = false;

        fillPrompt(editingText);
    }

    bind("#cancelEdit", "click", () => {
        cancelEditing();
        box.value = "";
        resizeComposer();
    });

    function regenerate(message) {
        if (controller || temporary) return;

        let previous = message.previousElementSibling;

        while (
            previous &&
            !previous.classList.contains("user")
        ) {
            previous = previous.previousElementSibling;
        }

        if (!previous?.dataset.id) {
            notify("Original message could not be found.");
            return;
        }

        if (!confirm(
            "Regenerate this response? " +
            "Later messages in this conversation will be replaced."
        )) return;

        action = "regenerate";
        messageId = previous.dataset.id;

        submitMessage(messageText(previous), true);
    }

    function removeFromMessage(id) {
        const messages = $$(".message", list);

        const index = messages.findIndex(message =>
            message.dataset.id === String(id)
        );

        if (index < 0) return;

        messages.slice(index).forEach(message => {
            message.remove();
        });
    }


    /* ==================================================
       17. STREAMING AI RESPONSES
       ================================================== */

    async function submitMessage(
        text,
        confirmed = false
    ) {
        if (controller) return;

        text = text.trim();

        if (!text && !attachments.length) {
            box.focus();
            return;
        }

        if (text.length > 12000) {
            notify("Your message is too long.");
            return;
        }

        const requestAction = action;
        const targetId = messageId;

        if (
            requestAction === "edit" &&
            !confirmed &&
            !confirm(
                "Editing this message replaces it " +
                "and later messages in this conversation."
            )
        ) return;

        const requestTemporary = temporary ||
            enabled("temporary");

        const requestImage = enabled("generate_image");

        if (requestImage && !requestTemporary) {
            if (!confirm(
                "Generated images are not saved yet. " +
                "Open a separate temporary image conversation?"
            )) return;

            setTemporary(true);

            if (!temporary) return;
        }

        const data = new FormData(form);

        data.set("csrf", csrf);
        data.set("message", text);
        data.set("mode", mode?.value || "general");
        data.set("action", requestAction);
        data.set("message_id", targetId);
        data.set("chat_id", temporary ? "" : chatId());
        data.set("temporary", temporary ? "1" : "0");
        data.set("web", enabled("web") ? "1" : "0");
        data.set(
            "generate_image",
            requestImage ? "1" : "0"
        );

        data.delete("attachments");

        attachments.forEach(file => {
            data.append("attachments", file, file.name);
        });

        if (temporary) {
            data.set(
                "history",
                JSON.stringify(temporaryHistory.slice(-20))
            );
        }

        closeMenus();

        $$(".follow-up-suggestions").forEach(item => {
            item.remove();
        });

        controller = new AbortController();

        setBusy(true);

        const userMessage = appendMessage(
            "user",
            text || "Attached files"
        );

        const assistant = appendMessage(
            "assistant",
            "Thinking..."
        );

        assistant.classList.add("streaming");

        const bubble = messageBubble(assistant);

        let reply = "";
        let completed = false;
        let receivedImage = false;
        let accepted = false;
        let buffer = "";

        box.value = "";
        resizeComposer();

        cancelEditing();

        function acceptRequest(event) {
            if (accepted) return;

            accepted = true;

            if (
                requestAction !== "send" &&
                targetId
            ) {
                const messages = $$(".message", list);

                const index = messages.findIndex(item =>
                    item.dataset.id === String(targetId)
                );

                if (index >= 0) {
                    messages.slice(index).forEach(item => {
                        if (
                            item !== userMessage &&
                            item !== assistant
                        ) item.remove();
                    });
                }
            }

            if (event.chat_id && !temporary) {
                setChatId(event.chat_id);

                history.replaceState(
                    {},
                    "",
                    "/chat?id=" +
                        encodeURIComponent(event.chat_id)
                );
            }

            if (event.user_message_id) {
                userMessage.dataset.id =
                    String(event.user_message_id);
            }

            attachments = [];
            renderAttachments();
        }

        function processEvent(event) {
            if (event.error) {
                if (
                    event.id ||
                    event.user_message_id
                ) {
                    acceptRequest({
                        chat_id: event.id,
                        user_message_id:
                            event.user_message_id
                    });
                }

                throw new Error(event.error);
            }

            if (
                event.chat_id ||
                event.user_message_id
            ) {
                acceptRequest(event);
            }

            if (typeof event.delta === "string") {
                reply += event.delta;
            
                if (typeof event.html === "string") {
                    bubble.innerHTML = event.html;
                } else {
                    bubble.textContent = reply;
                }
            
                rawMessages.set(assistant, reply);
            
                scrollBottom();
            }

            if (typeof event.image === "string") {
                const source = event.image.startsWith(
                    "data:image/"
                )
                    ? event.image
                    : "data:image/png;base64," + event.image;

                if (!/^data:image\/(png|jpeg|webp);base64,/
                    .test(source)) {
                    throw new Error(
                        "Invalid generated image."
                    );
                }

                const image = document.createElement("img");

                image.src = source;
                image.alt = "Generated image";
                image.className = "generated-image";

                bubble.replaceChildren(image);

                receivedImage = true;
            }

            if (event.done) {
                acceptRequest(event);

                completed = true;

                if (event.id && !temporary) {
                    setChatId(event.id);

                    history.replaceState(
                        {},
                        "",
                        "/chat?id=" +
                            encodeURIComponent(event.id)
                    );
                }

                if (event.assistant_message_id) {
                    assistant.dataset.id = String(
                        event.assistant_message_id
                    );
                }

                if (typeof event.html === "string") {
                    renderFormatted(
                        assistant,
                        event.html
                    );
                }

                renderSuggestions(event.suggestions);

                if (temporary && !receivedImage) {
                    temporaryHistory.push(
                        {
                            role: "user",
                            content: text
                        },
                        {
                            role: "assistant",
                            content: reply
                        }
                    );

                    temporaryHistory =
                        temporaryHistory.slice(-20);
                }
            }
        }

        try {
            const response = await fetch("/api/answer", {
                method: "POST",
                body: data,
                credentials: "same-origin",
                signal: controller.signal
            });

            if (!response.ok) {
                let message = "Unable to generate a response.";

                try {
                    const result = await response.json();
                    message = result.error || message;
                } catch {
                    // Non-JSON error response.
                }

                throw new Error(message);
            }

            if (!response.body) {
                throw new Error("Streaming is unavailable.");
            }

            const reader = response.body.getReader();

            const decoder = new TextDecoder();

            try {
                while (true) {
                    const { value, done } =
                        await reader.read();

                    if (done) break;

                    buffer += decoder.decode(value, {
                        stream: true
                    });

                    const lines = buffer.split("\n");

                    buffer = lines.pop() || "";

                    for (const line of lines) {
                        if (!line.trim()) continue;

                        processEvent(JSON.parse(line));
                    }
                }

                buffer += decoder.decode();

                if (buffer.trim()) {
                    processEvent(JSON.parse(buffer));
                }

            } finally {
                reader.releaseLock();
            }

            if (!completed) {
                throw new Error(
                    "The response ended before completion."
                );
            }

            if (!receivedImage && reply) {
                await formatResponse(assistant, reply);
            }

            addMessageActions(userMessage);
            addMessageActions(assistant);

            if (!temporary && chatId()) {
                updateHistoryItem(chatId(), text);
            }

        } catch (error) {

            const stopped = error.name === "AbortError";

            if (!accepted && !reply && !receivedImage) {
                userMessage.remove();
                assistant.remove();

                box.value = text;
                resizeComposer();

                if (!list.querySelector(".message")) {
                    clearConversation();
                }

                notify(
                    stopped
                        ? "Generation stopped."
                        : error.message
                );

            } else {
                if (!reply && !receivedImage) {
                    bubble.textContent = "";
                }

                const status = document.createElement("div");

                status.className = stopped
                    ? "message-status"
                    : "message-error";

                status.textContent = stopped
                    ? "Generation stopped."
                    : error.message;

                assistant.append(status);

                if (reply) {
                    await formatResponse(assistant, reply);
                }

                addMessageActions(userMessage);
                addMessageActions(assistant);
            }

        } finally {
            assistant.classList.remove("streaming");

            controller = null;

            setBusy(false);
            updateTools();
            scrollBottom(true);
        }
    }


    /* ==================================================
       18. UPDATE SIDEBAR HISTORY
       ================================================== */

    function updateHistoryItem(id, title) {
        const existing = $$(".conversation-item, .chat-item")
            .find(item =>
                String(item.dataset.chatId || item.dataset.id)
                    === String(id)
            );

        if (existing) return;

        const container = $("#recentChats") ||
            $("#recentHistory") ||
            $(".recent-chats") ||
            $(".conversation-history");

        if (!container) return;

        const item = document.createElement("div");

        item.className = "conversation-item active";
        item.dataset.chatId = String(id);

        const link = document.createElement("a");

        link.className = "conversation-link";
        link.href = "/chat?id=" + encodeURIComponent(id);

        const label = document.createElement("span");

        label.className = "conversation-title";
        label.textContent =
            title.slice(0, 60) || "New conversation";

        link.append(label);
        item.append(link);

        const menu = document.createElement("div");

        menu.className = "dropdown-menu conversation-menu";
        menu.hidden = true;

        [
            ["edit", "Rename", "rename"],
            ["pin", "Pin", "pin"],
            ["archive", "Archive", "archive"],
            ["trash", "Delete", "delete"]
        ].forEach(([symbol, label, operation]) => {
            const button = document.createElement("button");

            button.type = "button";

            button.dataset.chatAction = operation;
            button.dataset.chatId = String(id);

            button.append(
                icon(symbol),
                document.createTextNode(label)
            );

            menu.append(button);
        });

        const more = iconButton(
            "more",
            "Conversation options",
            event => {
                event.stopPropagation();
                toggleMenu(menu, more);
            }
        );

        more.classList.add("conversation-more");

        item.append(more, menu);

        $$(".conversation-item.active").forEach(element => {
            element.classList.remove("active");
        });

        container.prepend(item);

        $(".history-empty", container)?.remove();
    }


    /* ==================================================
       19. COMPOSER EVENTS
       ================================================== */

    form.addEventListener("submit", event => {
        event.preventDefault();
        submitMessage(box.value);
    });

    box.addEventListener("input", resizeComposer);

    box.addEventListener("keydown", event => {
        if (
            event.key === "Enter" &&
            !event.shiftKey &&
            !event.isComposing &&
            !mobile.matches
        ) {
            event.preventDefault();

            if (!controller) {
                form.requestSubmit();
            }
        }
    });

    stop?.addEventListener("click", () => {
        if (controller) {
            stop.disabled = true;
            controller.abort();
        }
    });


    /* ==================================================
       20. CONVERSATION EXPORT
       ================================================== */

    function exportMarkdown() {
        const messages = $$(".message", list);

        if (!messages.length) {
            notify("There is no conversation to export.");
            return;
        }

        const content = [
            "# ZAKI AI — Conversation",
            "",
            "Exported: " + new Date().toLocaleString(),
            ""
        ];

        messages.forEach(message => {
            const role = message.classList.contains("user")
                ? "You"
                : "ZAKI AI";

            content.push(
                "## " + role,
                "",
                messageText(message),
                ""
            );
        });

        const blob = new Blob(
            [content.join("\n")],
            { type: "text/markdown;charset=utf-8" }
        );

        const url = URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = url;

        link.download =
            "ZAKI-conversation-" +
            new Date().toISOString().slice(0, 10) +
            ".md";

        document.body.append(link);

        link.click();
        link.remove();

        setTimeout(() => {
            URL.revokeObjectURL(url);
        }, 1000);

        closeMenus();
    }

    bind("#exportText", "click", exportMarkdown);

    bind("#exportPDF", "click", () => {
        closeMenus();
        window.print();
    });

    document.addEventListener("click", event => {
        const button = event.target.closest("[data-export]");

        if (!button) return;

        if (button.dataset.export === "markdown") {
            exportMarkdown();
        }

        if (button.dataset.export === "pdf") {
            closeMenus();
            window.print();
        }
    });


    /* ==================================================
       21. INITIALIZE EXISTING MESSAGES
       ================================================== */

    $$(".message", list).forEach(message => {
        const bubble = messageBubble(message);

        if (!bubble) return;

        if (!message.dataset.id && message.dataset.messageId) {
            message.dataset.id = message.dataset.messageId;
        }

        if (!message.dataset.role) {
            message.dataset.role =
                message.classList.contains("user")
                    ? "user"
                    : "assistant";
        }

        rawMessages.set(
            message,
            message.dataset.raw || bubble.innerText
        );

        enhanceCodeBlocks(message);
        addMessageActions(message);
    });


    /* ==================================================
       22. NAVIGATION PROTECTION
       ================================================== */

    window.addEventListener("beforeunload", event => {
        if (controller) {
            event.preventDefault();
            event.returnValue = "";
        }
    });

    window.addEventListener("pagehide", () => {
        if (controller) controller.abort();

        if ("speechSynthesis" in window) {
            speechSynthesis.cancel();
        }

        stopRecording();
    });


    /* ==================================================
       23. INITIAL STARTUP
       ================================================== */

    closeMenus();

    temporary = enabled("temporary");

    chooseMode(mode?.value || "general");

    renderAttachments();
    renderPalette();
    updateTools();
    resizeComposer();
    setBusy(false);

    if (list.querySelector(".message")) {
        showConversation();
        scrollBottom(true);
    }

})();

/* ==================================================
   END OF ZAKI AI WORKSPACE
   ================================================== */

/* ==================================================
   ZAKI AI — FUNCTIONALITY CORRECTIONS V11
   Preserves the existing visual design.
   ================================================== */

(() => {
    "use strict";

    function initialize() {

        const $ = (selector, root = document) =>
            root.querySelector(selector);

        const $$ = (selector, root = document) =>
            Array.from(root.querySelectorAll(selector));

        const workspace = $("#workspace");
        const composer = $("#composer");

        if (!workspace || !composer) return;

        const csrf = window.ZAKI?.csrf ||
            $('meta[name="csrf-token"]')?.content ||
            composer.elements.csrf?.value;

        const mode = $("#mode");
        const message = $("#message");

        function notify(text) {
            if (typeof window.showToast === "function") {
                window.showToast(text);
            } else {
                alert(text);
            }
        }

        function busy() {
            return composer.classList.contains("generating");
        }

        function closeMenus() {
            $$(".dropdown-menu").forEach(menu => {
                menu.hidden = true;
            });

            $$("[data-menu-toggle]").forEach(button => {
                button.setAttribute(
                    "aria-expanded",
                    "false"
                );
            });
        }

        /* ==========================================
           1. REFRESH OPENS A NEW CHAT
           ========================================== */

        const navigation =
            performance.getEntriesByType("navigation")[0];

        if (
            navigation?.type === "reload" &&
            new URLSearchParams(location.search).has("id")
        ) {
            location.replace("/chat");
            return;
        }

        /* ==========================================
           2. AI SPACES
           ========================================== */

        const modeNames = {
            general: "General",
            study: "Study Studio",
            coding: "Coding",
            writing: "Writing",
            creative: "Creative Studio",
            research: "Deep Research",
            language: "Language Coach"
        };

        function selectMode(value) {

            if (!modeNames[value] || !mode || busy()) {
                return;
            }

            mode.value = value;

            mode.dispatchEvent(
                new Event("change", {
                    bubbles: true
                })
            );

            $$("[data-select-mode], [data-mode]")
                .forEach(button => {

                    const selected =
                        button.dataset.selectMode ||
                        button.dataset.mode;

                    const active = selected === value;

                    button.classList.toggle(
                        "active",
                        active
                    );

                    button.setAttribute(
                        "aria-pressed",
                        String(active)
                    );
                });

            const label = $("#selectedModeLabel");

            if (label) {
                label.textContent = modeNames[value];
            }

            closeMenus();

            if (matchMedia("(max-width: 768px)").matches) {
                workspace.classList.remove("sidebar-open");

                const overlay = $("#sidebarOverlay");

                if (overlay) overlay.hidden = true;
            }

            message?.focus();
        }

        /* ==========================================
           3. SETTINGS PANELS
           ========================================== */

        function selectSettingsPanel(value) {

            const dialog = $("#settingsDialog");

            if (!dialog) return;

            const panels = $$(
                "[data-settings-panel]",
                dialog
            );

            if (!panels.some(panel =>
                panel.dataset.settingsPanel === value
            )) {
                value = "profile";
            }

            panels.forEach(panel => {
                panel.hidden =
                    panel.dataset.settingsPanel !== value;
            });

            $$("[data-settings-tab]", dialog)
                .forEach(tab => {

                    const active =
                        tab.dataset.settingsTab === value;

                    tab.classList.toggle("active", active);

                    tab.setAttribute(
                        "aria-selected",
                        String(active)
                    );
                });

            closeMenus();

            if (!dialog.open) {
                dialog.showModal();
            }
        }

        /* ==========================================
           4. THEME SELECTION
           ========================================== */

        function updateThemeCards() {

            const current =
                window.ZAKI?.theme ||
                document.documentElement.dataset.theme;

            $$("[data-set-theme]").forEach(button => {

                const active =
                    button.dataset.setTheme === current;

                button.classList.toggle("active", active);

                button.setAttribute(
                    "aria-pressed",
                    String(active)
                );
            });
        }

        async function setTheme(value) {

            if (!["light", "dark", "auto"].includes(value)) {
                return;
            }

            try {

                if (
                    typeof window.updateZAKISettings
                    !== "function"
                ) {
                    throw new Error(
                        "Settings service is unavailable."
                    );
                }

                await window.updateZAKISettings({
                    theme: value
                });

                updateThemeCards();

            } catch (error) {
                notify(error.message);
            }
        }

        /* ==========================================
           5. SAVED CONVERSATION DIALOGS
           ========================================== */

        function renameChat(button) {

            const dialog = $("#renameDialog");
            const id = $("#renameChatId");
            const title = $("#renameTitle");

            if (!dialog || !id || !title) return;

            id.value = button.dataset.renameChat ||
                button.closest("[data-chat-id]")
                    ?.dataset.chatId || "";

            title.value =
                button.dataset.currentTitle ||
                button.closest(".conversation-item")
                    ?.querySelector(".conversation-title")
                    ?.textContent.trim() || "";

            if (!id.value) {
                notify("Conversation could not be identified.");
                return;
            }

            closeMenus();

            if (!dialog.open) dialog.showModal();

            title.focus();
            title.select();
        }

        function deleteChat(button) {

            const dialog = $("#deleteChatDialog");
            const id = $("#deleteChatId");

            if (!dialog || !id) return;

            id.value = button.dataset.deleteChat ||
                button.closest("[data-chat-id]")
                    ?.dataset.chatId || "";

            if (!id.value) {
                notify("Conversation could not be identified.");
                return;
            }

            closeMenus();

            if (!dialog.open) dialog.showModal();
        }

        /* ==========================================
           6. ATTACHMENT MENU
           ========================================== */

        function upload(type) {

            if (busy()) return;

            const input = $("#attachments");

            if (!input) {
                notify("Attachment input is unavailable.");
                return;
            }

            const accepted = {
                all: ".pdf,.png,.jpg,.jpeg",
                image: ".png,.jpg,.jpeg",
                pdf: ".pdf"
            };

            input.accept = accepted[type] || accepted.all;

            closeMenus();

            input.click();
        }

        /* ==========================================
           7. TEMPORARY CHAT
           ========================================== */

        function toggleTemporary() {

            if (busy()) return;

            const field =
                composer.elements.namedItem("temporary");

            if (!field) return;

            const desired = field.value !== "1";

            // Reuse the existing temporary-chat handler.
            // This preserves its conversation isolation.
            const bridge = document.createElement("button");

            bridge.type = "button";
            bridge.hidden = true;
            bridge.dataset.tool = "temporary";

            document.body.append(bridge);

            bridge.click();
            bridge.remove();

            const active = field.value === "1";

            $("#temporaryToggle")?.setAttribute(
                "aria-pressed",
                String(active)
            );

            if (active === desired) {
                $("#settingsDialog")?.close();
            }
        }

        /* ==========================================
           8. WEB AND IMAGE TOOLS
           ========================================== */

        function selectImageTool(button) {

            // The HTML uses "image", while the API
            // expects "generate_image".

            button.dataset.tool = "generate_image";

            button.click();
        }

        /* ==========================================
           9. ACCOUNT DELETION
           ========================================== */

        function openDeleteAccount() {

            const settings = $("#settingsDialog");
            const dialog = $("#deleteAccountDialog");

            if (!dialog) return;

            if (settings?.open) settings.close();

            if (!dialog.open) dialog.showModal();
        }

        /* ==========================================
           10. CONNECT EXISTING BUTTONS
           ========================================== */

        document.addEventListener("click", event => {

            const target = event.target;

            if (!(target instanceof Element)) return;

            const modeButton =
                target.closest("[data-select-mode]");

            if (modeButton) {

                event.preventDefault();
                event.stopImmediatePropagation();

                selectMode(
                    modeButton.dataset.selectMode
                );

                return;
            }

            const settingsButton =
                target.closest("[data-open-settings]");

            if (settingsButton) {

                event.preventDefault();
                event.stopImmediatePropagation();

                selectSettingsPanel(
                    settingsButton.dataset.openSettings ||
                    "profile"
                );

                return;
            }

            const closeButton =
                target.closest("[data-close-dialog]");

            if (closeButton) {

                event.preventDefault();
                event.stopImmediatePropagation();

                const dialog = document.getElementById(
                    closeButton.dataset.closeDialog
                );

                if (dialog?.open) dialog.close();

                return;
            }

            const themeButton =
                target.closest("[data-set-theme]");

            if (themeButton) {

                event.preventDefault();
                event.stopImmediatePropagation();

                setTheme(themeButton.dataset.setTheme);

                return;
            }

            const renameButton =
                target.closest("[data-rename-chat]");

            if (renameButton) {

                event.preventDefault();
                event.stopImmediatePropagation();

                if (!busy()) renameChat(renameButton);

                return;
            }

            const deleteButton =
                target.closest("[data-delete-chat]");

            if (deleteButton) {

                event.preventDefault();
                event.stopImmediatePropagation();

                if (!busy()) deleteChat(deleteButton);

                return;
            }

            const uploadButton =
                target.closest("[data-upload-type]");

            if (uploadButton) {

                event.preventDefault();
                event.stopImmediatePropagation();

                upload(uploadButton.dataset.uploadType);

                return;
            }

            if (
                target.closest("#temporaryToggle") ||
                target.closest("#startTemporaryChat")
            ) {

                event.preventDefault();
                event.stopImmediatePropagation();

                toggleTemporary();

                return;
            }

            const imageButton =
                target.closest('[data-tool="image"]');

            if (imageButton) {

                event.preventDefault();
                event.stopImmediatePropagation();

                selectImageTool(imageButton);

                return;
            }

            if (target.closest("#openDeleteAccount")) {

                event.preventDefault();
                event.stopImmediatePropagation();

                openDeleteAccount();

                return;
            }

            /* Open saved conversations normally. */

            const conversation =
                target.closest("a.conversation-link");

            if (
                conversation &&
                !event.ctrlKey &&
                !event.metaKey &&
                !event.shiftKey &&
                !event.altKey &&
                event.button === 0
            ) {

                const destination = new URL(
                    conversation.href,
                    location.origin
                );

                if (
                    destination.origin !== location.origin ||
                    destination.pathname !== "/chat"
                ) return;

                event.preventDefault();
                event.stopImmediatePropagation();

                if (busy()) {
                    notify(
                        "Stop the current response first."
                    );
                    return;
                }

                location.assign(destination.href);
            }

        }, true);

        /* ==========================================
           11. LOGOUT
           ========================================== */

        const accountMenu = $("#accountMenu");

        if (
            accountMenu &&
            csrf &&
            !accountMenu.querySelector(
                'form[action$="/logout"]'
            )
        ) {

            const logoutForm =
                document.createElement("form");

            logoutForm.method = "POST";
            logoutForm.action = "/logout";

            const token =
                document.createElement("input");

            token.type = "hidden";
            token.name = "csrf";
            token.value = csrf;

            const button =
                document.createElement("button");

            button.type = "submit";

            button.textContent =
                window.ZAKI?.translations?.logout ||
                "Log out";

            button.dataset.i18n = "logout";

            logoutForm.append(token, button);
            accountMenu.append(logoutForm);
        }

        /* ==========================================
           12. SEARCH RESULTS
           ========================================== */

        $("#search")?.addEventListener("input", event => {

            const query =
                event.target.value.trim().toLowerCase();

            let matches = 0;

            $$(".conversation-item").forEach(item => {

                const title =
                    item.querySelector(".conversation-title")
                        ?.textContent ||
                    item.dataset.title ||
                    "";

                const visible =
                    title.toLowerCase().includes(query);

                item.hidden = !visible;

                if (visible) matches++;
            });

            const empty = $("#noSearchResults");

            if (empty) {
                empty.hidden = !query || matches > 0;
            }
        });

        /* ==========================================
           13. KEYBOARD SHORTCUT FOR SEARCH
           ========================================== */

        document.addEventListener("keydown", event => {

            if (
                (event.ctrlKey || event.metaKey) &&
                event.key.toLowerCase() === "k"
            ) {

                event.preventDefault();
                event.stopImmediatePropagation();

                workspace.classList.remove(
                    "sidebar-collapsed"
                );

                if (
                    matchMedia("(max-width: 768px)").matches
                ) {
                    workspace.classList.add("sidebar-open");

                    const overlay = $("#sidebarOverlay");

                    if (overlay) overlay.hidden = false;
                }

                $("#search")?.focus();
            }

        }, true);

        /* ==========================================
           14. INITIALIZATION
           ========================================== */

        document.addEventListener(
            "zaki:settings",
            updateThemeCards
        );

        updateThemeCards();

        const currentMode = mode?.value || "general";

        $$("[data-select-mode]").forEach(button => {

            const active =
                button.dataset.selectMode === currentMode;

            button.classList.toggle("active", active);

            button.setAttribute(
                "aria-pressed",
                String(active)
            );
        });

        console.info(
            "ZAKI AI: functionality corrections V11 loaded."
        );
    }

    if (document.readyState === "loading") {

        document.addEventListener(
            "DOMContentLoaded",
            initialize,
            { once: true }
        );

    } else {

        initialize();
    }

})();

