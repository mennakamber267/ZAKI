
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

    const aliases = {
        usage_limit: "daily_limit", request_failed: "error",
        response_failed: "error", stream_interrupted: "connection_error",
        suggestion_detail: "explain_more", suggestion_example: "give_example",
        suggestion_summary: "summarize_answer", file_size_limit: "file_too_large",
        invalid_file_type: "unsupported_file", toggle_sidebar: "ai_spaces",
        language_error: "error", appearance_error: "error"
    };
    const tr = (key, fallback) => window.ZAKI?.translations?.[key] ||
        window.ZAKI?.translations?.[aliases[key]] || fallback;

    // Prefer explicit server status; never equate an unavailable server with logout.
    const failureCopy = {
        en: ["Please sign in again. Your draft remains here.", "Security check failed. Copy your draft before refreshing this page.", "Connection interrupted. Check your conversation before sending again.", "The response reached its length limit."],
        ar: ["يرجى تسجيل الدخول مجدداً. مسودتك محفوظة هنا.", "فشل التحقق الأمني. انسخ مسودتك قبل تحديث الصفحة.", "انقطع الاتصال. تحقق من محادثتك قبل الإرسال مجدداً.", "بلغ الرد الحد الأقصى للطول."],
        tr: ["Tekrar giriş yapın. Taslağınız burada duruyor.", "Güvenlik kontrolü başarısız. Sayfayı yenilemeden önce taslağınızı kopyalayın.", "Bağlantı kesildi. Tekrar göndermeden önce sohbetinizi kontrol edin.", "Yanıt uzunluk sınırına ulaştı."],
        de: ["Bitte erneut anmelden. Dein Entwurf bleibt hier.", "Sicherheitsprüfung fehlgeschlagen. Kopiere deinen Entwurf vor dem Neuladen.", "Verbindung unterbrochen. Prüfe den Chat vor dem erneuten Senden.", "Die Antwort hat das Längenlimit erreicht."],
        fr: ["Reconnectez-vous. Votre brouillon reste ici.", "Échec du contrôle de sécurité. Copiez votre brouillon avant d’actualiser.", "Connexion interrompue. Vérifiez la conversation avant de renvoyer.", "La réponse a atteint sa limite de longueur."],
        es: ["Inicia sesión de nuevo. Tu borrador sigue aquí.", "Falló la comprobación de seguridad. Copia tu borrador antes de actualizar.", "Conexión interrumpida. Revisa el chat antes de volver a enviar.", "La respuesta alcanzó su límite de longitud."],
        it: ["Accedi di nuovo. La bozza rimane qui.", "Controllo di sicurezza fallito. Copia la bozza prima di ricaricare.", "Connessione interrotta. Controlla la chat prima di inviare di nuovo.", "La risposta ha raggiunto il limite di lunghezza."],
        pt: ["Entre novamente. Seu rascunho permanece aqui.", "Falha na verificação de segurança. Copie o rascunho antes de atualizar.", "Conexão interrompida. Confira a conversa antes de reenviar.", "A resposta atingiu o limite de tamanho."],
        ru: ["Войдите снова. Черновик остался здесь.", "Ошибка проверки безопасности. Скопируйте черновик перед обновлением.", "Соединение прервано. Проверьте чат перед повторной отправкой.", "Ответ достиг предельной длины."],
        zh: ["请重新登录。草稿仍保留在此页面。", "安全检查失败。刷新前请复制草稿。", "连接中断。重新发送前请检查对话。", "回复已达到长度上限。"],
        ja: ["再ログインしてください。下書きはこのページに残っています。", "セキュリティ確認に失敗しました。更新前に下書きをコピーしてください。", "接続が中断されました。再送信前に会話を確認してください。", "回答が長さの上限に達しました。"],
        ko: ["다시 로그인하세요. 초안은 여기에 남아 있습니다.", "보안 확인에 실패했습니다. 새로 고침 전에 초안을 복사하세요.", "연결이 끊겼습니다. 다시 보내기 전에 대화를 확인하세요.", "응답이 길이 제한에 도달했습니다."],
        hi: ["फिर से लॉग इन करें। आपका मसौदा यहाँ है।", "सुरक्षा जाँच विफल। पेज रीफ़्रेश करने से पहले मसौदा कॉपी करें।", "कनेक्शन टूट गया। दोबारा भेजने से पहले बातचीत देखें।", "उत्तर लंबाई सीमा तक पहुँच गया।"],
        ur: ["دوبارہ لاگ ان کریں۔ مسودہ یہیں موجود ہے۔", "سکیورٹی جانچ ناکام۔ صفحہ ریفریش کرنے سے پہلے مسودہ کاپی کریں۔", "کنکشن منقطع۔ دوبارہ بھیجنے سے پہلے گفتگو دیکھیں۔", "جواب طوالت کی حد تک پہنچ گیا۔"],
        fa: ["دوباره وارد شوید. پیش‌نویس اینجا باقی مانده است.", "بررسی امنیتی ناموفق بود. پیش از تازه‌سازی، پیش‌نویس را کپی کنید.", "اتصال قطع شد. پیش از ارسال دوباره گفتگو را بررسی کنید.", "پاسخ به حد مجاز طول رسید."]
    };
    const failureText = index => (failureCopy[window.ZAKI?.language || document.documentElement.lang] || failureCopy.en)[index];
    async function requestFailure(response) {
        if (response.status === 401) return failureText(0);
        if (response.status === 403) {
            const session = await window.ZAKI?.checkSession?.();
            return session?.status === "authentication_required" ? failureText(0) : failureText(1);
        }
        if (response.status === 429) return tr("daily_limit", "Daily limit reached.");
        if (response.status >= 500) return failureText(2);
        return tr("error", "Something went wrong.");
    }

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

    const modeTitle = value => tr(
        value === "language" ? "language_coach" : value,
        (modes[value] || modes.general).title
    );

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
        if (!text || !text.trim()) return false;
        try {
            await navigator.clipboard.writeText(text);

            notify(tr(
                "copied",
                "Copied to clipboard."
            ));
            return true;

        } catch {
            notify(tr(
                "clipboard_error",
                "Clipboard access is unavailable."
            ));
            return false;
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
        setField(
            "chat_id",
            value ? String(value) : ""
        );
    }

    function setBusy(busy) {
        box.readOnly = busy;
        if (send) {
            send.hidden = busy;
            send.disabled = busy;
        }

        if (stop) {
            stop.hidden = !busy;
            stop.disabled = false;
        }

        box.setAttribute(
            "aria-busy",
            String(busy)
        );

        form.classList.toggle(
            "generating",
            busy
        );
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

        const overlay = $("#sidebarOverlay") ||
            $(".sidebar-overlay");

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

        let visible = 0;

        $$(".conversation-item, .chat-item")
            .forEach(item => {

                const title = $(
                    ".conversation-title, .conversation-link, a",
                    item
                );

                const matches = (
                    title?.textContent || ""
                ).toLocaleLowerCase().includes(query) ||
                    (item.dataset.title || "").toLocaleLowerCase().includes(query);

                item.hidden = !matches;

                if (matches) visible++;

                if (query && matches) {
                    const details = item.closest("details");

                    if (details) {
                        details.open = true;
                    }
                }
            });

        const noResults = $("#noSearchResults");

        if (noResults) {
            noResults.hidden = !query || visible > 0;
        }
    });

    /* ==================================================
       04. DROPDOWN MENUS
       ================================================== */

    let activeTrigger = null;
    let menuPlaceholder = null;

    function closeMenus() {

        if (activeMenu && menuPlaceholder) {

            menuPlaceholder.replaceWith(activeMenu);

            activeMenu.style.removeProperty("position");
            activeMenu.style.removeProperty("left");
            activeMenu.style.removeProperty("right");
            activeMenu.style.removeProperty("top");
            activeMenu.style.removeProperty("bottom");
            activeMenu.style.removeProperty("z-index");
            activeMenu.style.removeProperty("max-height");
            activeMenu.style.removeProperty("overflow-y");

            activeMenu.classList.remove("floating-menu");
        }

        $$(".dropdown-menu").forEach(menu => {
            menu.hidden = true;
        });

        $$("[data-menu], [data-menu-toggle]")
            .forEach(button => {

                button.setAttribute(
                    "aria-expanded",
                    "false"
                );
            });

        activeMenu = null;
        activeTrigger = null;
        menuPlaceholder = null;
    }

    function toggleMenu(menu, trigger) {

        if (!menu || !trigger) return;

        const wasOpen =
            activeMenu === menu && !menu.hidden;

        closeMenus();

        if (wasOpen) return;

        activeMenu = menu;
        activeTrigger = trigger;

        menuPlaceholder =
            document.createComment("zaki-menu");

        menu.before(menuPlaceholder);

        document.body.append(menu);

        menu.hidden = false;

        menu.classList.add("floating-menu");

        menu.style.position = "fixed";
        menu.style.zIndex = "9999";
        menu.style.right = "auto";
        menu.style.bottom = "auto";
        menu.style.left = "0px";
        menu.style.top = "0px";
        menu.style.maxHeight = "calc(100vh - 24px)";
        menu.style.overflowY = "auto";

        const rect = trigger.getBoundingClientRect();

        const width = menu.offsetWidth;
        const height = menu.offsetHeight;

        const rtl =
            document.documentElement.dir === "rtl";

        let left = rtl
            ? rect.right - width
            : rect.left;

        let top = rect.bottom + 8;

        if (
            top + height > window.innerHeight - 12
        ) {
            top = rect.top - height - 8;
        }

        left = Math.max(
            12,
            Math.min(
                left,
                window.innerWidth - width - 12
            )
        );

        top = Math.max(
            12,
            Math.min(
                top,
                window.innerHeight - height - 12
            )
        );

        menu.style.left = left + "px";
        menu.style.top = top + "px";

        trigger.setAttribute(
            "aria-expanded",
            "true"
        );
    }

    document.addEventListener("click", event => {

        if (!(event.target instanceof Element)) return;

        const trigger = event.target.closest(
            "[data-menu], [data-menu-toggle]"
        );

        if (trigger) {

            const id = trigger.dataset.menu ||
                trigger.dataset.menuToggle;

            if (!id) return;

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

    window.addEventListener("resize", closeMenus);

    document.addEventListener("keydown", event => {
        if (event.key === "Escape") {
            const trigger = activeTrigger;

            closeMenus();

            trigger?.focus();
        }
    });

 
    /* ==================================================
       05. AI MODES AND PROMPT STARTERS
       ================================================== */

    function localizedStarterTitle(title) {
        const original = String(title || "").trim();
        for (const [modeName, config] of Object.entries(modes)) {
            const index = config.starters.findIndex(text => text === original);
            if (index !== -1) return tr(`starter_${modeName}_${index + 1}`, original);
        }
        return original;
    }

    function refreshStarterTitles() {
        $$(".conversation-item[data-title]").forEach(item => {
            const label = $(".conversation-title", item);
            if (label) label.textContent = localizedStarterTitle(item.dataset.title);
        });
    }

    function renderStarters() {
        refreshStarterTitles();

        const container = $("#starters");

        if (!container) return;

        const selected = mode?.value || "general";

        const config = modes[selected] || modes.general;

        container.replaceChildren();

        config.starters.forEach((text, index) => {

            const translated = tr(
                `starter_${selected}_${index + 1}`,
                text
            );

            const button = document.createElement("button");

            button.type = "button";

            button.append(
                icon(config.icon),
                document.createTextNode(translated)
            );

            button.addEventListener("click", () => {
                fillPrompt(translated);
            });

            container.append(button);
        });
    }

    function chooseMode(value) {

        if (!modes[value] || controller) return;

        const previous = mode?.value;

        setField("mode", value);

        workspace.dataset.mode = value;

        const label = $("#selectedModeLabel");

        if (label) {
            label.textContent = modeTitle(value);
        }

        $$("[data-mode], [data-select-mode]")
            .forEach(button => {

                if (button === workspace) return;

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

        if (value === "research") {
            setField("web", "1");
        } else if (previous === "research") {
            setField("web", "0");
        }

        renderStarters();

        updateTools();

        closeMenus();

        if (palette?.open) {
            palette.close();
        }

        if (mobile.matches) {
            sidebar(false);
        }
    }

    document.addEventListener("click", event => {

        const button = event.target.closest(
            "button[data-mode], button[data-select-mode]"
        );

        if (button) {

            event.preventDefault();

            chooseMode(
                button.dataset.selectMode ||
                button.dataset.mode
            );

            box.focus();

            return;
        }

        const starter = event.target.closest(
            "[data-prompt]"
        );

        if (starter) {

            event.preventDefault();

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

        const search = query
            .trim()
            .toLocaleLowerCase();

        Object.entries(modes).forEach(
            ([value, config]) => {

                const translatedTitle = modeTitle(value);

                const matches = (
                    translatedTitle + " " + config.title
                ).toLocaleLowerCase().includes(search);

                if (!matches) return;

                const button =
                    document.createElement("button");

                button.type = "button";
                button.className = "mode-option";

                const symbol =
                    document.createElement("span");

                symbol.className = "mode-icon";

                symbol.append(icon(config.icon));

                const label =
                    document.createElement("span");

                label.className = "mode-information";

                const title =
                    document.createElement("strong");

                title.textContent = translatedTitle;

                label.append(title);

                button.append(symbol, label);

                button.addEventListener("click", () => {

                    chooseMode(value);

                    box.focus();
                });

                container.append(button);
            }
        );

        if (!container.children.length) {

            const empty = document.createElement("p");

            empty.className = "history-empty";

            empty.textContent = tr(
                "no_results",
                "No results found"
            );

            container.append(empty);
        }
    }

    function openPalette() {

        if (!palette || palette.open) return;

        closeMenus();

        const search = $("#commandSearch");

        if (search) {
            search.value = "";
        }

        renderPalette();

        palette.showModal();

        search?.focus();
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

        if (
            (event.ctrlKey || event.metaKey) &&
            event.shiftKey &&
            event.key.toLowerCase() === "f"
        ) {

            event.preventDefault();

            sidebar(true);

            $("#search")?.focus();
        }

        if (event.key === "Escape") {

            closeMenus();

            if (mobile.matches) {
                sidebar(false);
            }
        }
    });


    /* ==================================================
       07. ACCOUNT SETTINGS
       ================================================== */

    function selectSettingsTab(selected = "profile") {

        const panels = $$("[data-settings-panel]");

        if (!panels.some(panel =>
            panel.dataset.settingsPanel === selected
        )) {
            selected = "profile";
        }

        $$("[data-settings-tab]").forEach(item => {

            const active =
                item.dataset.settingsTab === selected;

            item.classList.toggle("active", active);

            item.setAttribute(
                "aria-selected",
                String(active)
            );
        });

        panels.forEach(panel => {

            panel.hidden =
                panel.dataset.settingsPanel !== selected;
        });
    }

    function openSettings(selected = "profile") {

        closeMenus();

        if (!settings) return;

        selectSettingsTab(selected);

        if (!settings.open) {
            settings.showModal();
        }
    }

    bind("#openSettings", "click", () => {
        openSettings("profile");
    });

    bind("#closeSettings", "click", () => {
        settings?.close();
    });

    document.addEventListener("click", async event => {

        const open = event.target.closest(
            "[data-open-settings]"
        );

        if (open) {

            event.preventDefault();

            openSettings(
                open.dataset.openSettings || "profile"
            );

            return;
        }

        const tab = event.target.closest(
            "[data-settings-tab]"
        );

        if (tab) {

            event.preventDefault();

            selectSettingsTab(
                tab.dataset.settingsTab
            );

            return;
        }

        const close = event.target.closest(
            "[data-close-dialog]"
        );

        if (close) {

            event.preventDefault();

            const dialog = document.getElementById(
                close.dataset.closeDialog
            );

            if (dialog?.open) {
                dialog.close();
            }

            return;
        }

        const themeButton = event.target.closest(
            "[data-set-theme], " +
            "[data-theme-value], " +
            "[data-appearance]"
        );

        if (themeButton) {

            event.preventDefault();

            const value =
                themeButton.dataset.setTheme ||
                themeButton.dataset.themeValue ||
                themeButton.dataset.appearance;

            if (
                !["light", "dark", "auto"].includes(value)
            ) return;

            if (window.updateZAKISettings) {

                try {

                    await window.updateZAKISettings({
                        theme: value
                    });

                    updateAppearanceCards();

                } catch {

                    notify(tr(
                        "appearance_error",
                        "Unable to save appearance."
                    ));
                }
            }
        }
    });

    function updateAppearanceCards() {

        $$(
            "[data-set-theme], " +
            "[data-theme-value], " +
            "[data-appearance]"
        ).forEach(button => {

            const value =
                button.dataset.setTheme ||
                button.dataset.themeValue ||
                button.dataset.appearance;

            const active =
                value === window.ZAKI?.theme;

            button.classList.toggle(
                "active",
                active
            );

            button.setAttribute(
                "aria-pressed",
                String(active)
            );
        });
    }

    document.addEventListener("zaki:settings", () => {

        updateAppearanceCards();

        const label = $("#selectedModeLabel");

        if (label) {

            label.textContent = modeTitle(
                mode?.value || "general"
            );
        }

        renderStarters();

        updateTools();

        if (palette?.open) {

            renderPalette(
                $("#commandSearch")?.value || ""
            );
        }

        updateInterfaceTranslations();
    });

    $$("dialog").forEach(dialog => {

        dialog.addEventListener("click", event => {

            if (event.target !== dialog) return;

            const rect =
                dialog.getBoundingClientRect();

            const outside =
                event.clientX < rect.left ||
                event.clientX > rect.right ||
                event.clientY < rect.top ||
                event.clientY > rect.bottom;

            if (outside) {
                dialog.close();
            }
        });
    });

    bind("#openDeleteAccount", "click", () => {

        closeMenus();

        const dialog = $("#deleteAccountDialog");

        if (!dialog) return;

        settings?.close();

        const password = $("#deletePassword");

        if (password) {
            password.value = "";
        }

        if (!dialog.open) {
            dialog.showModal();
        }

        password?.focus();
    });


    /* ==================================================
       08. CHAT MANAGEMENT
       ================================================== */

    async function manageChat(
        id,
        operation,
        title = ""
    ) {

        if (controller) {

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return;
        }

        if (!id) return;

        const data = new FormData();

        data.set("csrf", csrf);
        data.set("chat_id", id);
        data.set("action", operation);
        data.set("title", title);
        data.set("ajax", "1");

        try {

            const response = await fetch(
                "/chat/manage",
                {
                    method: "POST",
                    body: data,
                    credentials: "same-origin",
                    redirect: "error"
                }
            );

            if (!response.ok) throw new Error(await requestFailure(response));

            const result = await response.json();

            if (
                result.error ||
                result.success === false
            ) {

                throw new Error(
                    result.error ||
                    "Update failed."
                );
            }

            if (
                operation === "delete" &&
                String(id) === chatId()
            ) {

                location.assign("/chat");

            } else {

                const current = chatId();

                location.assign(
                    current
                        ? "/chat?id=" +
                          encodeURIComponent(current)
                        : "/chat"
                );
            }

        } catch (error) {

            notify(error.message);
        }
    }

    function openRenameDialog(id, currentTitle) {

        if (controller) {

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return;
        }

        closeMenus();

        const dialog = $("#renameDialog");

        const idInput = $("#renameChatId");

        const titleInput = $("#renameTitle");

        if (!dialog || !idInput || !titleInput) {

            const title = prompt(
                tr("rename", "Rename"),
                currentTitle
            );

            if (title?.trim()) {

                manageChat(
                    id,
                    "rename",
                    title.trim()
                );
            }

            return;
        }

        idInput.value = id;

        titleInput.value = currentTitle || "";

        if (!dialog.open) {
            dialog.showModal();
        }

        titleInput.focus();

        titleInput.select();
    }

    function openDeleteChatDialog(id) {

        if (controller) {

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return;
        }

        closeMenus();

        const dialog = $("#deleteChatDialog");

        const idInput = $("#deleteChatId");

        if (!dialog || !idInput) {

            if (confirm(tr(
                "confirm_delete_chat",
                "Permanently delete this conversation?"
            ))) {

                manageChat(id, "delete");
            }

            return;
        }

        idInput.value = id;

        if (!dialog.open) {
            dialog.showModal();
        }
    }

    document.addEventListener("click", event => {

        const button = event.target.closest(
            "[data-chat-action], " +
            "[data-rename-chat], " +
            "[data-delete-chat]"
        );

        if (!button) return;

        event.preventDefault();

        const item =
            button.closest(".conversation-item") ||
            activeTrigger?.closest(".conversation-item");

        const id =
            button.dataset.renameChat ||
            button.dataset.deleteChat ||
            button.dataset.chatId ||
            item?.dataset.chatId ||
            item?.dataset.id;

        if (!id) {

            notify(tr(
                "chat_not_found",
                "Conversation could not be identified."
            ));

            return;
        }

        let operation = button.dataset.chatAction;

        if (button.hasAttribute("data-rename-chat")) {
            operation = "rename";
        }

        if (button.hasAttribute("data-delete-chat")) {
            operation = "delete";
        }

        const title =
            button.dataset.currentTitle ||
            item?.dataset.title ||
            item?.querySelector(
                ".conversation-title"
            )?.textContent.trim() ||
            "";

        closeMenus();

        if (operation === "rename") {

            openRenameDialog(id, title);

        } else if (operation === "delete") {

            openDeleteChatDialog(id);

        } else if (
            operation === "pin" ||
            operation === "archive"
        ) {

            manageChat(id, operation);
        }
    });

    document.addEventListener("click", event => {

        const link = event.target.closest(
            "a.conversation-link"
        );

        if (!link) return;

        if (controller) {

            event.preventDefault();

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return;
        }

        closeMenus();
    });

    document.addEventListener("submit", event => {

        const submitted = event.target;

        if (!(submitted instanceof HTMLFormElement)) {
            return;
        }

        if (submitted === form) return;

        const url = new URL(
            submitted.action,
            location.href
        );

        if (
            url.origin === location.origin &&
            url.pathname === "/chat/manage"
        ) {

            event.preventDefault();

            const data = new FormData(submitted);

            const id = data.get("chat_id");

            const operation = data.get("action");

            const title = String(
                data.get("title") || ""
            ).trim();

            if (
                operation === "rename" &&
                (!title || title.length > 80)
            ) {

                notify(tr(
                    "invalid_chat_title",
                    "Enter a title of 1–80 characters."
                ));

                return;
            }

            submitted.closest("dialog")?.close();

            closeMenus();

            manageChat(id, operation, title);
        }
    });

    /* ==================================================
       09. REFRESH BEHAVIOR
       ================================================== */

    const navigation =
        performance.getEntriesByType("navigation")[0];

    if (
        navigation?.type === "reload" &&
        new URLSearchParams(location.search).has("id")
    ) {

        location.replace("/chat");

        return;
    }

    /* ==================================================
       10. ATTACHMENTS
       ================================================== */

    const fileInput = $("#attachments") ||
        $('input[type="file"]', form);

    const allowedTypes = [
        "application/pdf",
        "image/png",
        "image/jpeg",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "text/plain", "text/csv", "application/vnd.ms-excel"
    ];

    function renderAttachments() {

        const container =
            $("#attachmentPreviews") ||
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
                tr("remove_attachment", "Remove attachment"),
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

                notify(tr(
                    "attachment_limit",
                    "You can attach up to three files."
                ));

                return;
            }

            if (!file.size) {
                notify(tr("empty_attachment", "This file is empty. Please choose another file."));
                return;
            }

            if (!allowedTypes.includes(file.type) &&
                !(file.type === "" && /\.(pdf|png|jpe?g|docx|txt|csv)$/i.test(file.name))) {

                notify(tr(
                    "invalid_file_type",
                    "Please use PDF, PNG, JPEG, DOCX, TXT or CSV files."
                ));

                return;
            }

            if (file.size > 5 * 1024 * 1024) {

                notify(tr(
                    "file_size_limit",
                    "Each attachment must be under 5 MB."
                ));

                return;
            }

            const duplicate = attachments.some(item =>

                item.name === file.name &&
                item.size === file.size &&
                item.lastModified === file.lastModified
            );

            if (!duplicate) {
                attachments.push(file);
            }
        });

        renderAttachments();

        box.focus();
    }

    function openFilePicker(type = "all") {

        if (!fileInput || controller) return;

        closeMenus();

        if (type === "image") {

            fileInput.accept =
                ".png,.jpg,.jpeg,image/png,image/jpeg";

        } else if (type === "pdf") {

            fileInput.accept =
                ".pdf,application/pdf";

        } else {

            fileInput.accept =
                ".pdf,.png,.jpg,.jpeg,.docx,.txt,.csv";
        }

        fileInput.value = "";

        fileInput.click();
    }

    document.addEventListener("click", event => {

        const button = event.target.closest(
            "[data-upload-type]"
        );

        if (!button) return;

        event.preventDefault();

        openFilePicker(
            button.dataset.uploadType || "all"
        );
    });

    fileInput?.addEventListener("change", () => {

        addFiles(fileInput.files);

        fileInput.value = "";
    });

    ["#attachButton", "#attachmentButton", "#attach"]
        .forEach(selector => {

            bind(selector, "click", () => {

                openFilePicker("all");
            });
        });

    form.addEventListener("dragover", event => {

        if (
            event.dataTransfer?.types.includes("Files")
        ) {

            event.preventDefault();

            form.classList.add("dragging");
        }
    });

    form.addEventListener("dragleave", event => {

        if (!form.contains(event.relatedTarget)) {

            form.classList.remove("dragging");
        }
    });

    form.addEventListener("drop", event => {

        form.classList.remove("dragging");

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
       11. AI TOOLS
       ================================================== */

    function normalizeTool(name) {

        if (name === "image") {
            return "generate_image";
        }

        return name;
    }

    function updateTools() {

        const labels = {

            web: tr(
                "web_search",
                "Web search"
            ),

            generate_image: tr(
                "generate_image",
                "Generate image"
            ),

            temporary: tr(
                "temporary",
                "Temporary chat"
            )
        };

        $$("[data-tool]").forEach(button => {

            const name = normalizeTool(
                button.dataset.tool
            );

            const active = enabled(name);

            button.setAttribute(
                "aria-pressed",
                String(active)
            );

            button.classList.toggle(
                "active",
                active
            );
        });

        const temporaryButton =
            $("#temporaryToggle");

        if (temporaryButton) {

            temporaryButton.setAttribute(
                "aria-pressed",
                String(temporary)
            );

            temporaryButton.classList.toggle(
                "active",
                temporary
            );
        }

        const container =
            $("#activeTools") ||
            $(".active-tools");

        if (!container) return;

        container.replaceChildren();

        Object.entries(labels).forEach(
            ([name, label]) => {

                if (!enabled(name)) return;

                const chip =
                    document.createElement("span");

                chip.className = "tool-chip";

                const symbol =
                    name === "web"
                        ? "globe"
                        : name === "generate_image"
                            ? "image"
                            : "clock";

                chip.append(
                    icon(symbol),
                    document.createTextNode(label)
                );

                chip.append(
                    iconButton(
                        "close",
                        tr("disable", "Disable") +
                            " " + label,
                        () => toggleTool(name)
                    )
                );

                container.append(chip);
            }
        );

        container.hidden =
            !container.children.length;
    }

    function toggleTool(name) {

        if (controller) {

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return;
        }

        name = normalizeTool(name);

        if (name === "temporary") {

            setTemporary(!temporary);

            closeMenus();

            return;
        }

        if (
            !["web", "generate_image"].includes(name)
        ) return;

        const next = !enabled(name);

        if (name === "generate_image" && next) {

            if (!temporary) {

                const changed = setTemporary(true);

                if (!changed) return;
            }

            setField("web", "0");
        }

        if (name === "web" && next) {

            setField("generate_image", "0");
        }

        setField(
            name,
            next ? "1" : "0"
        );

        updateTools();

        closeMenus();

        box.focus();
    }

    document.addEventListener("click", event => {

        const button = event.target.closest(
            "[data-tool]"
        );

        if (!button) return;

        event.preventDefault();

        toggleTool(button.dataset.tool);
    });


    /* ==================================================
       12. TEMPORARY CHAT
       ================================================== */

    function clearConversation() {

        list.replaceChildren();

        const suggestions =
            $("#followUpSuggestions");

        if (suggestions) {

            suggestions.replaceChildren();

            suggestions.hidden = true;
        }

        const welcome = $("#welcome");

        if (welcome) {
            welcome.hidden = false;
        }

        const starters = $("#starters");

        if (starters) {
            starters.hidden = false;
        }

        workspace.classList.add("empty-chat");

        $(".chat-main")?.classList.add(
            "empty-chat"
        );

        $$(".conversation-item").forEach(item => {

            item.classList.remove("active");

            item.querySelector("a")
                ?.removeAttribute("aria-current");
        });

        workspace.dataset.chatId = "";

        setChatId("");

        action = "send";

        messageId = "";

        editingText = "";

        setField("action", "send");

        setField("message_id", "");

        const editingBanner = $("#editingBanner");

        if (editingBanner) {
            editingBanner.hidden = true;
        }

        box.value = "";

        attachments = [];

        renderAttachments();

        resizeComposer();
    }

    function setTemporary(value) {

        if (controller) {

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return false;
        }

        value = Boolean(value);

        if (temporary === value) {
            return true;
        }

        const hasMessages =
            Boolean(list.querySelector(".message"));

        const hasDraft =
            Boolean(box.value.trim()) ||
            attachments.length > 0;

        if (hasMessages || hasDraft) {

            const confirmation = temporary

                ? tr(
                    "leave_temporary_confirm",
                    "Leave temporary chat? Unsaved messages and drafts will be lost."
                )

                : tr(
                    "start_temporary_confirm",
                    "Start a temporary chat? Your saved conversations will remain available, but your current draft will be cleared."
                );

            if (!confirm(confirmation)) {
                return false;
            }
        }

        temporary = value;

        temporaryHistory = [];

        clearConversation();

        setField(
            "temporary",
            value ? "1" : "0"
        );

        if (!value) {

            setField("generate_image", "0");
        }

        history.replaceState(
            {},
            "",
            "/chat"
        );

        const banner =
            $("#temporaryBanner") ||
            $(".temporary-banner");

        if (banner) {

            banner.hidden = !value;
        }

        updateTools();

        renderStarters();

        box.focus();

        return true;
    }

    bind("#temporaryToggle", "click", event => {

        event.preventDefault();

        setTemporary(!temporary);
    });

    bind("#startTemporaryChat", "click", event => {

        event.preventDefault();

        if (setTemporary(true)) {

            settings?.close();

            closeMenus();
        }
    });

    bind("#newChatForm", "submit", event => {

        if (controller) {

            event.preventDefault();

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return;
        }

        if (
            temporary &&
            (
                list.querySelector(".message") ||
                box.value.trim() ||
                attachments.length
            )
        ) {

            const accepted = confirm(tr(
                "leave_temporary_confirm",
                "Leave temporary chat? Unsaved messages and drafts will be lost."
            ));

            if (!accepted) {

                event.preventDefault();
            }
        }
    });


    /* ==================================================
       13. VOICE INPUT
       ================================================== */

    function currentSpeechLanguage() {

        const language =
            window.ZAKI?.language ||
            document.documentElement.lang ||
            "en";

        return speechLanguages[language] || "en-US";
    }

    function stopRecording() {

        if (!recognition) return;

        try {

            recognition.stop();

        } catch {

            // Recognition may already have stopped.
        }
    }

    function startVoice() {

        if (controller) return;

        if (recording) {

            stopRecording();

            return;
        }

        const SpeechRecognition =
            window.SpeechRecognition ||
            window.webkitSpeechRecognition;

        if (!SpeechRecognition) {

            notify(tr(
                "voice_unsupported",
                "Voice input is not supported by this browser."
            ));

            return;
        }

        recognition = new SpeechRecognition();

        recognition.lang =
            currentSpeechLanguage();

        recognition.continuous = false;

        recognition.interimResults = false;

        recognition.onstart = () => {

            recording = true;

            $("#mic")?.classList.add(
                "recording"
            );

            $("#mic")?.setAttribute(
                "aria-pressed",
                "true"
            );
        };

        recognition.onresult = event => {

            const transcript = Array.from(
                event.results
            )
                .map(result =>
                    result[0].transcript
                )
                .join(" ");

            box.value = (
                box.value + " " + transcript
            ).trim();

            resizeComposer();

            box.focus();
        };

        recognition.onerror = event => {

            if (event.error === "aborted") return;

            if (
                event.error === "not-allowed" ||
                event.error === "service-not-allowed"
            ) {

                notify(tr(
                    "microphone_permission",
                    "Please allow microphone access in your browser."
                ));

            } else if (
                event.error === "no-speech"
            ) {

                notify(tr(
                    "no_speech",
                    "No speech was detected. Please try again."
                ));

            } else {

                notify(tr(
                    "voice_error",
                    "Voice input failed. Please try again."
                ));
            }
        };

        recognition.onend = () => {

            recording = false;

            recognition = null;

            $("#mic")?.classList.remove(
                "recording"
            );

            $("#mic")?.setAttribute(
                "aria-pressed",
                "false"
            );
        };

        try {

            recognition.start();

        } catch {

            recording = false;

            recognition = null;

            notify(tr(
                "voice_start_error",
                "Unable to start voice input."
            ));
        }
    }

    bind("#mic", "click", event => {

        event.preventDefault();

        startVoice();
    });


    /* ==================================================
       14. READ ALOUD
       ================================================== */

    function detectSpeechLanguage(text) {

        if (/[\u0600-\u06FF]/.test(text)) {

            const preferred = $("#responseLanguageSelect")?.value;
            const selected = ["fa", "ur", "ar"].includes(preferred) ? preferred : window.ZAKI?.language;

            if (selected === "fa") {
                return "fa-IR";
            }

            if (selected === "ur") {
                return "ur-PK";
            }

            return "ar-SA";
        }

        if (/[\u3040-\u30FF]/.test(text)) {
            return "ja-JP";
        }

        if (/[\uAC00-\uD7AF]/.test(text)) {
            return "ko-KR";
        }

        if (/[\u4E00-\u9FFF]/.test(text)) {
            return "zh-CN";
        }

        if (/[\u0400-\u04FF]/.test(text)) {
            return "ru-RU";
        }

        if (/[\u0900-\u097F]/.test(text)) {
            return "hi-IN";
        }

        if (/[ğışİĞŞ]/.test(text)) {
            return "tr-TR";
        }

        return currentSpeechLanguage();
    }

    let speakingMessage = null;
    function speak(text, message) {

        if (!("speechSynthesis" in window)) {

            notify(tr(
                "read_aloud_unsupported",
                "Read aloud is unavailable."
            ));

            return;
        }

        if (speechSynthesis.speaking || speechSynthesis.pending) {
            const same = speakingMessage === message;
            speechSynthesis.cancel();
            speakingMessage = null;
            if (same) return;
        }

        const cleaned = String(text || "")
            .replace(/```[\s\S]*?```/g, " ")
            .replace(/!\[[^\]]*\]\([^)]*\)/g, "")
            .replace(/\[([^\]]+)\]\([^)]*\)/g, "$1")
            .replace(/https?:\/\/\S+/g, "")
            .replace(/[#*_`~]/g, "")
            .trim();

        if (!cleaned) return;

        const utterance =
            new SpeechSynthesisUtterance(cleaned);

        utterance.lang =
            detectSpeechLanguage(cleaned);

        utterance.rate = 1;

        utterance.pitch = 1;

        const voices =
            speechSynthesis.getVoices();

        const voice = voices.find(item =>

            item.lang.toLowerCase() ===
            utterance.lang.toLowerCase()

        ) || voices.find(item =>

            item.lang.split("-")[0] ===
            utterance.lang.split("-")[0]
        );

        if (voice) {

            utterance.voice = voice;
        }

        utterance.onerror = event => {

            if (
                event.error === "interrupted" ||
                event.error === "canceled"
            ) return;

            notify(tr(
                "read_aloud_error",
                "Unable to read this message aloud."
            ));
        };

        speakingMessage = message;
        utterance.onend = () => { if (speakingMessage === message) speakingMessage = null; };
        speechSynthesis.speak(utterance);
    }

    window.addEventListener("pagehide", () => {

        stopRecording();

        if ("speechSynthesis" in window) {

            speechSynthesis.cancel();
        }
    });

    /* ==================================================
       15. MESSAGE RENDERING
       ================================================== */

    function getMessageId(message) {

        return message?.dataset.messageId ||
            message?.dataset.id ||
            "";
    }

    function setMessageId(message, id) {

        if (!message || !id) return;

        message.dataset.messageId = String(id);

        message.dataset.id = String(id);
    }

    function getRawMessage(message) {

        if (!message) return "";

        if (rawMessages.has(message)) {

            return rawMessages.get(message);
        }

        const raw = $(".raw-message", message);

        if (raw) {

            try {

                const content = JSON.parse(
                    raw.textContent
                );

                if (typeof content === "string") {

                    rawMessages.set(
                        message,
                        content
                    );

                    return content;
                }

            } catch {

                // Fall back to visible message text.
            }
        }

        const content =
            message.dataset.raw ||
            $(".message-bubble", message)?.innerText ||
            "";

        rawMessages.set(message, content);

        return content;
    }

    function setRawMessage(message, content) {

        if (!message) return;

        rawMessages.set(
            message,
            String(content || "")
        );
    }

    function hideWelcome() {

        const welcome = $("#welcome");

        if (welcome) {
            welcome.hidden = true;
        }

        const starters = $("#starters");

        if (starters) {
            starters.hidden = true;
        }

        workspace.classList.remove(
            "empty-chat"
        );

        $(".chat-main")?.classList.remove(
            "empty-chat"
        );
    }

    function appendMessage(
        role,
        content = "",
        id = ""
    ) {

        hideWelcome();

        const message =
            document.createElement("article");

        message.className =
            "message " + role;

        message.dataset.role = role;

        setMessageId(message, id);

        const author =
            document.createElement("div");

        author.className = "message-author";

        if (role === "assistant") {

            const avatar =
                document.createElement("span");

            avatar.className = "assistant-avatar";

            avatar.append(icon("sparkles"));

            const name =
                document.createElement("span");

            name.textContent = tr("brand_name", "ZAKI AI");
            name.dataset.i18n = "brand_name";

            author.append(avatar, name);

        } else {

            const name =
                document.createElement("span");

            name.textContent = tr(
                "you",
                "You"
            );

            author.append(name);
        }

        const bubble =
            document.createElement("div");

        bubble.className = "message-bubble";

        bubble.dir = "auto";

        bubble.textContent = content;

        message.append(author, bubble);

        setRawMessage(message, content);

        list.append(message);

        addMessageActions(message);

        scrollBottom(true);

        return message;
    }

    function renderFormatted(
        message,
        content,
        html = null
    ) {

        const bubble =
            $(".message-bubble", message);

        if (!bubble) return;

        setRawMessage(message, content);

        bubble.dir = "auto";

        if (
            message.dataset.role === "assistant" &&
            typeof html === "string"
        ) {

            // HTML must come from the backend's
            // sanitized safe_markdown formatter.

            bubble.innerHTML = html;

            enhanceFormattedContent(bubble);

        } else {

            bubble.textContent = content;
        }
    }

    async function formatResponse(content) {

        try {

            const response = await fetch(
                "/api/format",
                {
                    method: "POST",

                    credentials: "same-origin",

                    headers: { "X-CSRF-Token": csrf },
                    body: new URLSearchParams({ content })
                }
            );

            if (!response.ok) return null;

            const result = await response.json();

            return typeof result.html === "string"
                ? result.html
                : null;

        } catch {

            return null;
        }
    }

    function enhanceFormattedContent(root) {

        $$("pre", root).forEach(pre => {

            if (
                pre.parentElement?.classList.contains(
                    "code-container"
                )
            ) return;

            const code = $("code", pre);

            if (!code) return;

            const wrapper =
                document.createElement("div");

            wrapper.className = "code-container";

            const toolbar =
                document.createElement("div");

            toolbar.className = "code-toolbar";

            const language =
                document.createElement("span");

            const languageClass = Array.from(
                code.classList
            ).find(name =>
                name.startsWith("language-")
            );

            language.textContent =
                languageClass
                    ?.replace("language-", "") ||
                tr("code", "Code");

            const copy = iconButton(
                "copy",
                tr("copy", "Copy"),
                () => copyText(code.textContent)
            );

            toolbar.append(language, copy);

            pre.before(wrapper);

            wrapper.append(toolbar, pre);
        });

        $$("table", root).forEach(table => {

            if (
                table.parentElement?.classList.contains(
                    "table-scroll"
                )
            ) return;

            const wrapper =
                document.createElement("div");

            wrapper.className = "table-scroll";

            wrapper.style.maxWidth = "100%";

            wrapper.style.overflowX = "auto";

            table.before(wrapper);

            wrapper.append(table);
        });

        $$("a", root).forEach(link => {

            if (
                link.protocol === "https:" ||
                link.protocol === "http:"
            ) {

                link.target = "_blank";

                link.rel = "noopener noreferrer";
            }
        });

        $$("img", root).forEach(image => {

            image.loading = "lazy";

            image.style.maxWidth = "100%";

            image.style.height = "auto";
        });
    }


    /* ==================================================
       16. MESSAGE STATUS
       ================================================== */

    function setMessageStatus(
        message,
        status = "",
        detail = ""
    ) {

        if (!message) return;

        message.dataset.responseStatus = status;

        let element =
            $(".message-status", message);

        if (!status || status === "complete") {

            element?.remove();

            return;
        }

        if (!element) {

            element =
                document.createElement("div");

            element.className = "message-status";

            message.append(element);
        }

        element.className =
            "message-status status-" + status;

        const labels = {

            pending: tr(
                "thinking",
                "Thinking..."
            ),

            stopped: tr(
                "response_stopped",
                "Response stopped."
            ),

            failed: tr(
                "response_failed",
                "Unable to complete the response."
            )
        };

        element.textContent =
            detail ||
            labels[status] ||
            status;
    }


    /* ==================================================
       17. MESSAGE ACTIONS
       ================================================== */

    function previousUserMessage(message) {

        let previous =
            message?.previousElementSibling;

        while (previous) {

            if (
                previous.dataset.role === "user" ||
                previous.classList.contains("user")
            ) {

                return previous;
            }

            previous =
                previous.previousElementSibling;
        }

        return null;
    }

    function addMessageActions(message) {

        if (!message) return;

        $(".message-actions", message)?.remove();

        const role =
            message.dataset.role ||
            (
                message.classList.contains("user")
                    ? "user"
                    : "assistant"
            );

        message.dataset.role = role;

        const actions =
            document.createElement("div");

        actions.className = "message-actions";

        const copy = iconButton(
            "copy",
            tr("copy", "Copy"),
            async () => {
                if (copy.disabled) return;
                copy.disabled = true;
                try {
                    if (await copyText(getRawMessage(message))) {
                        copy.title = tr("copied", "Copied to clipboard.");
                        copy.setAttribute("aria-label", copy.title);
                        setTimeout(() => {
                            copy.title = tr("copy", "Copy");
                            copy.setAttribute("aria-label", copy.title);
                        }, 1500);
                    }
                } finally { copy.disabled = false; }
            }
        );

        actions.append(copy);

        if (role === "user") {

            const edit = iconButton(
                "edit",
                tr("edit", "Edit"),
                () => beginEdit(message)
            );

            actions.append(edit);

            if (
                ["failed", "stopped"].includes(message.dataset.responseStatus)
            ) {

                const retry = iconButton(
                    "refresh",
                    tr("regenerate", "Regenerate"),
                    () => regenerateMessage(message)
                );

                actions.append(retry);
            }

        } else {

            const read = iconButton(
                "volume",
                tr("read_aloud", "Read aloud"),
                () => {

                    speak(
                        getRawMessage(message), message
                    );
                }
            );

            const regenerate = iconButton(
                "refresh",
                tr("regenerate", "Regenerate"),
                () => regenerateMessage(message)
            );

            actions.append(read, regenerate);
        }

        if (message.classList.contains("streaming")) actions.hidden = true;
        message.append(actions);
    }

    function refreshMessageActions() {

        $$(".message", list).forEach(message => {

            addMessageActions(message);
        });
    }


    /* ==================================================
       18. EDIT MESSAGES
       ================================================== */

    function beginEdit(message) {

        if (controller) {

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return;
        }

        if (temporary) {

            notify(tr(
                "temporary_edit_unavailable",
                "Editing saved messages is unavailable in temporary chat."
            ));

            return;
        }

        const id = getMessageId(message);

        if (!id) {

            notify(tr(
                "message_not_found",
                "Message could not be identified."
            ));

            return;
        }

        if (action !== "edit") {

            editingText = box.value;
        }

        action = "edit";

        messageId = id;

        setField("action", "edit");

        setField("message_id", id);

        box.value = getRawMessage(message);

        const banner = $("#editingBanner");

        if (banner) {

            banner.hidden = false;
        }

        $$(".message", list).forEach(item => {

            item.classList.toggle(
                "editing",
                item === message
            );
        });

        resizeComposer();

        box.focus();

        box.setSelectionRange(
            box.value.length,
            box.value.length
        );

        $("#composerArea")?.scrollIntoView({
            block: "nearest",
            behavior: "smooth"
        });
    }

    function cancelEdit(
        restoreDraft = true
    ) {

        if (restoreDraft && action === "edit") {

            box.value = editingText;
        }

        action = "send";

        messageId = "";

        editingText = "";

        setField("action", "send");

        setField("message_id", "");

        const banner = $("#editingBanner");

        if (banner) {

            banner.hidden = true;
        }

        $$(".message.editing", list)
            .forEach(message => {

                message.classList.remove(
                    "editing"
                );
            });

        resizeComposer();
    }

    bind("#cancelEdit", "click", event => {

        event.preventDefault();

        cancelEdit(true);

        box.focus();
    });

    function removeMessagesAfter(message) {

        if (!message) return;

        let next =
            message.nextElementSibling;

        while (next) {

            const following =
                next.nextElementSibling;

            next.remove();

            next = following;
        }
    }

    function findMessage(id) {

        return $$(".message", list).find(
            message =>
                getMessageId(message) === String(id)
        ) || null;
    }


    /* ==================================================
       19. REGENERATE RESPONSES
       ================================================== */

    function regenerateMessage(message) {

        if (controller) {

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return;
        }

        if (temporary) {

            notify(tr(
                "temporary_regenerate_unavailable",
                "Regeneration is unavailable in temporary chat."
            ));

            return;
        }

        const userMessage =
            message.dataset.role === "user"
                ? message
                : previousUserMessage(message);

        if (!userMessage) {

            notify(tr(
                "message_not_found",
                "Message could not be identified."
            ));

            return;
        }

        const id = getMessageId(userMessage);

        if (!id) return;

        const content =
            getRawMessage(userMessage);

        if (!content.trim()) return;

        if (userMessage.nextElementSibling) {

            const accepted = confirm(tr(
                "regenerate_confirm",
                "Regenerate this response? Later messages in this conversation may be replaced."
            ));

            if (!accepted) return;
        }

        cancelEdit(false);

        action = "regenerate";

        messageId = id;

        setField("action", "regenerate");

        setField("message_id", id);

        sendMessage({
            text: content,
            operation: "regenerate",
            targetId: id
        });
    }


    /* ==================================================
       20. FOLLOW-UP SUGGESTIONS
       ================================================== */

    function clearSuggestions() {

        const container =
            $("#followUpSuggestions");

        if (!container) return;

        container.replaceChildren();

        container.hidden = true;
    }

    function renderSuggestions(suggestions = []) {

        const container =
            $("#followUpSuggestions");

        if (!container) return;

        container.replaceChildren();

        if (!Array.isArray(suggestions)) {

            container.hidden = true;

            return;
        }

        const translationKeys = {

            "Explain in more detail":
                "suggestion_detail",

            "Give an example":
                "suggestion_example",

            "Summarize the answer":
                "suggestion_summary"
        };

        const unique = Array.from(
            new Set(
                suggestions.filter(item =>
                    typeof item === "string" &&
                    item.trim()
                )
            )
        ).slice(0, 3);

        unique.forEach(suggestion => {

            const key =
                translationKeys[suggestion];

            const text = key
                ? tr(key, suggestion)
                : suggestion;

            const button =
                document.createElement("button");

            button.type = "button";

            button.className =
                "follow-up-button";

            button.append(
                icon("sparkles"),
                document.createTextNode(text)
            );

            button.addEventListener("click", () => {

                if (controller) return;

                fillPrompt(text);

                clearSuggestions();
            });

            container.append(button);
        });

        container.hidden =
            !container.children.length;
    }


    /* ==================================================
       21. GENERATED IMAGES
       ================================================== */

    function renderGeneratedImage(
        message,
        imageData
    ) {

        if (
            typeof imageData !== "string" ||
            !imageData.length
        ) return;

        const bubble =
            $(".message-bubble", message);

        if (!bubble) return;

        let source = imageData;

        if (
            /^[A-Za-z0-9+/=\r\n]+$/.test(imageData)
        ) {

            source =
                "data:image/png;base64," +
                imageData.replace(/\s/g, "");
        }

        if (
            !/^data:image\/(?:png|jpeg|webp);base64,[A-Za-z0-9+/=]+$/i
                .test(source)
        ) {

            notify(tr(
                "invalid_generated_image",
                "The generated image could not be displayed."
            ));

            return;
        }

        bubble.replaceChildren();

        const wrapper =
            document.createElement("div");

        wrapper.className =
            "generated-image-container";

        const image =
            document.createElement("img");

        image.className = "generated-image";

        image.src = source;

        image.alt = tr(
            "generated_image",
            "AI-generated image"
        );

        image.style.maxWidth = "100%";

        image.style.height = "auto";

        const download =
            document.createElement("a");

        download.className =
            "generated-image-download";

        download.href = source;

        const extension =
            source.startsWith("data:image/jpeg")
                ? "jpg"
                : source.startsWith("data:image/webp")
                    ? "webp"
                    : "png";

        download.download =
            "ZAKI-AI-" +
            Date.now() +
            "." +
            extension;

        download.append(
            icon("download"),
            document.createTextNode(
                tr(
                    "download_image",
                    "Download image"
                )
            )
        );

        wrapper.append(image, download);

        bubble.append(wrapper);

        setRawMessage(
            message,
            tr(
                "generated_image",
                "AI-generated image"
            )
        );

        image.addEventListener("load", () => {

            scrollBottom(true);
        });

        scrollBottom(true);
    }


    /* ==================================================
       22. RESTORE SAVED MESSAGES
       ================================================== */

    function initializeMessages() {

        $$(".message", list).forEach(message => {

            const role =
                message.dataset.role ||
                (
                    message.classList.contains("user")
                        ? "user"
                        : "assistant"
                );

            message.dataset.role = role;

            const id = getMessageId(message);

            if (id) {

                setMessageId(message, id);
            }

            getRawMessage(message);

            const bubble =
                $(".message-bubble", message);

            if (bubble) {

                bubble.dir = "auto";

                if (role === "assistant") {

                    enhanceFormattedContent(bubble);
                }
            }

            addMessageActions(message);
        });

        if (list.querySelector(".message")) {

            hideWelcome();

            scrollBottom(true);
        }
    }

    /* ==================================================
       23. CONVERSATION HISTORY
       ================================================== */

    function updateHistoryItem(id, text) {

        if (!id || temporary) return;

        const container = $("#conversationHistory");

        if (!container) return;

        const existing = $$(".conversation-item")
            .find(item =>
                item.dataset.chatId === String(id)
            );

        $$(".conversation-item").forEach(item => {

            item.classList.remove("active");

            item.querySelector("a")
                ?.removeAttribute("aria-current");
        });

        if (existing) {

            existing.classList.add("active");

            existing.querySelector("a")
                ?.setAttribute(
                    "aria-current",
                    "page"
                );

            return;
        }

        const title = String(text || "")
            .replace(/\s+/g, " ")
            .trim()
            .slice(0, 60) ||
            tr("new_chat", "New chat");

        const item =
            document.createElement("div");

        item.className =
            "conversation-item active";

        item.dataset.conversation = "";

        item.dataset.chatId = String(id);

        item.dataset.title = title;

        const link =
            document.createElement("a");

        link.className = "conversation-link";

        link.href =
            "/chat?id=" +
            encodeURIComponent(id);

        link.setAttribute(
            "aria-current",
            "page"
        );

        const label =
            document.createElement("span");

        label.className = "conversation-title";

        label.textContent = localizedStarterTitle(title);

        link.append(label);

        const more =
            document.createElement("button");

        more.type = "button";

        more.className =
            "icon-button conversation-more";

        more.dataset.menuToggle =
            "chat-menu-" + id;

        more.setAttribute(
            "aria-label",
            tr("more", "More options")
        );

        more.setAttribute(
            "aria-expanded",
            "false"
        );

        more.append(icon("more"));

        const menu =
            document.createElement("div");

        menu.className =
            "dropdown-menu conversation-menu";

        menu.id = "chat-menu-" + id;

        menu.hidden = true;

        const operations = [

            {
                action: "rename",
                icon: "edit",
                label: tr("rename", "Rename")
            },

            {
                action: "pin",
                icon: "pin",
                label: tr("pin", "Pin")
            },

            {
                action: "archive",
                icon: "archive",
                label: tr("archive", "Archive")
            },

            {
                action: "delete",
                icon: "trash",
                label: tr("delete", "Delete")
            }
        ];

        operations.forEach(operation => {

            const button =
                document.createElement("button");

            button.type = "button";

            button.dataset.chatAction =
                operation.action;

            button.dataset.chatId =
                String(id);

            button.dataset.currentTitle =
                title;

            button.append(
                icon(operation.icon),
                document.createTextNode(
                    operation.label
                )
            );

            if (operation.action === "delete") {

                button.classList.add(
                    "danger-text"
                );
            }

            menu.append(button);
        });

        item.append(link, more, menu);

        const sections =
            $$(".history-section", container);

        const recent =
            sections[sections.length - 1] ||
            container;

        $(".history-empty", recent)?.remove();

        const first =
            $(".conversation-item", recent);

        if (first) {

            first.before(item);

        } else {

            recent.append(item);
        }

        const noResults = $("#noSearchResults");

        if (noResults) {

            noResults.hidden = true;
        }

        const search = $("#search");

        if (search) {

            search.value = "";

            search.dispatchEvent(
                new Event("input")
            );
        }
    }


    /* ==================================================
       24. TEMPORARY CONVERSATION HISTORY
       ================================================== */

    function buildTemporaryHistory() {

        return temporaryHistory
            .filter(item =>

                ["user", "assistant"]
                    .includes(item.role) &&

                typeof item.content === "string" &&

                item.content.trim()
            )
            .slice(-20)
            .map(item => ({

                role: item.role,

                content: item.content
            }));
    }

    function rememberTemporaryMessage(
        role,
        content
    ) {

        if (!temporary || !content) return;

        temporaryHistory.push({

            role,

            content: String(content)
        });

        temporaryHistory =
            temporaryHistory.slice(-20);
    }


    /* ==================================================
       25. STREAMING RESPONSE HELPERS
       ================================================== */

    function showThinking(message) {

        const bubble =
            $(".message-bubble", message);

        if (!bubble) return;

        bubble.replaceChildren();

        const indicator =
            document.createElement("div");

        indicator.className =
            "thinking-indicator";

        const dots =
            document.createElement("span");

        dots.className = "thinking-dots";

        for (let index = 0; index < 3; index++) {

            const dot =
                document.createElement("span");

            dots.append(dot);
        }

        const label =
            document.createElement("span");

        label.textContent = tr(
            "thinking",
            "Thinking..."
        );

        indicator.append(dots, label);

        bubble.append(indicator);

        message.classList.add("streaming");

        message.setAttribute(
            "aria-busy",
            "true"
        );

        $(".message-actions", message)
            ?.setAttribute("hidden", "");
    }

    function finishThinking(message) {

        if (!message) return;

        message.classList.remove(
            "streaming"
        );

        message.setAttribute(
            "aria-busy",
            "false"
        );

        $(".thinking-indicator", message)
            ?.remove();

        addMessageActions(message);
    }

    function renderStreamingContent(
        message,
        content,
        html = null
    ) {

        const bubble =
            $(".message-bubble", message);

        if (!bubble) return;

        const scroll = $(".chat-scroll") || list;
        const follow = scroll.scrollHeight - scroll.scrollTop - scroll.clientHeight < 180;
        setRawMessage(message, content);

        if (typeof html === "string") {

            // Only accept HTML returned by
            // the backend's safe Markdown formatter.

            bubble.innerHTML = html;

        } else {

            bubble.textContent = content;
        }

        bubble.dir = "auto";

        if (follow) scrollBottom(true);
    }

    async function readStream(
        response,
        onEvent
    ) {

        if (!response.body) {

            throw new Error(tr(
                "stream_unavailable",
                "Streaming is unavailable."
            ));
        }

        const reader =
            response.body.getReader();

        const decoder =
            new TextDecoder("utf-8");

        let buffer = "";

        function processLine(line) {

            const cleaned = line.trim();

            if (!cleaned) return;

            let event;

            try {

                event = JSON.parse(cleaned);

            } catch {

                throw new Error(tr(
                    "invalid_response",
                    "The server returned an invalid response."
                ));
            }

            onEvent(event);
        }

        try {

            while (true) {

                const result =
                    await reader.read();

                if (result.done) break;

                buffer += decoder.decode(
                    result.value,
                    { stream: true }
                );

                const lines =
                    buffer.split("\n");

                buffer = lines.pop() || "";

                for (const line of lines) {

                    processLine(line);
                }
            }

            buffer += decoder.decode();

            if (buffer.trim()) {

                processLine(buffer);
            }

        } catch (error) {

            try {

                await reader.cancel();

            } catch {

                // The stream may already be closed.
            }

            throw error;

        } finally {

            reader.releaseLock();
        }
    }


    /* ==================================================
       26. SEND MESSAGE
       ================================================== */

    async function sendMessage(options = {}) {

        if (controller) return;

        const text = String(
            options.text ?? box.value
        ).trim();

        const operation =
            options.operation || action || "send";

        const targetId =
            options.targetId || messageId || "";

        const selectedMode =
            mode?.value || "general";

        const imageEnabled =
            enabled("generate_image");

        const webEnabled =
            enabled("web") ||
            selectedMode === "research";

        if (!text && !attachments.length) {

            box.focus();

            return;
        }

        if (text.length > 12000) {

            notify(tr(
                "message_too_long",
                "Your message is too long."
            ));

            return;
        }

        if (imageEnabled && !text) {

            notify(tr(
                "image_prompt_required",
                "Describe the image you want to generate."
            ));

            return;
        }

        if (
            temporary &&
            operation !== "send"
        ) {

            notify(tr(
                "temporary_edit_unavailable",
                "Editing is unavailable in temporary chat."
            ));

            return;
        }

        if (
            ["edit", "regenerate"]
                .includes(operation) &&
            !targetId
        ) {

            notify(tr(
                "message_not_found",
                "Message could not be identified."
            ));

            return;
        }

        if (imageEnabled && !temporary) {

            notify(tr(
                "image_temporary_required",
                "Image generation requires temporary chat."
            ));

            return;
        }

        const originalDraft = box.value;

        const originalAttachments =
            attachments.slice();

        const requestAttachments =
            operation === "regenerate"
                ? []
                : attachments.slice();

        const originalChatId = chatId();

        const target =
            targetId
                ? findMessage(targetId)
                : null;

        if (
            operation !== "send" &&
            !target
        ) {

            notify(tr(
                "message_not_found",
                "Message could not be identified."
            ));

            return;
        }

        const data = new FormData();

        data.set("csrf", csrf);

        data.set("message", text);

        data.set("chat_id", originalChatId);

        data.set("mode", selectedMode);
        data.set("response_language", $("#responseLanguageSelect")?.value || "auto");

        data.set("action", operation);

        data.set("message_id", targetId);

        data.set(
            "temporary",
            temporary ? "1" : "0"
        );

        data.set(
            "web",
            webEnabled && !imageEnabled
                ? "1"
                : "0"
        );

        data.set(
            "generate_image",
            imageEnabled ? "1" : "0"
        );

        if (temporary) {

            data.set(
                "history",
                JSON.stringify(
                    buildTemporaryHistory()
                )
            );
        }

        requestAttachments.forEach(file => {

            data.append(
                "attachments",
                file,
                file.name
            );
        });

        controller = new AbortController();

        const requestController = controller;

        let userMessage = null;

        let assistantMessage = null;

        let reply = "";

        let accepted = false;

        let completed = false;

        let receivedImage = false;

        let temporaryUserRecorded = false;

        let finalHTML = null;
        let lastStreamHTML = null;

        let suggestions = [];

        let responseChatId = originalChatId;

        let responseUserId = "";

        let responseAssistantId = "";

        clearSuggestions();

        closeMenus();

        stopRecording();

        setBusy(true);

        if (operation === "send") {

            userMessage = appendMessage(
                "user",
                text
            );

            if (requestAttachments.length) {

                const files =
                    document.createElement("div");

                files.className =
                    "message-attachments";

                requestAttachments.forEach(file => {

                    const chip =
                        document.createElement("span");

                    chip.className =
                        "attachment-chip";

                    chip.append(
                        icon(
                            file.type.startsWith("image/")
                                ? "image"
                                : "attachment"
                        ),

                        document.createTextNode(
                            file.name
                        )
                    );

                    files.append(chip);
                });

                userMessage.append(files);
            }

            assistantMessage = appendMessage(
                "assistant",
                ""
            );

            showThinking(assistantMessage);

        } else {

            userMessage = target;
        }

        if (operation !== "regenerate") {

            box.value = "";

            attachments = [];

            renderAttachments();

            resizeComposer();
        }

        function acceptRequest(event) {

            if (accepted) return;

            accepted = true;

            if (event.chat_id) {

                responseChatId =
                    String(event.chat_id);

                setChatId(responseChatId);

                workspace.dataset.chatId =
                    responseChatId;

                history.replaceState(
                    {},
                    "",
                    "/chat?id=" +
                    encodeURIComponent(
                        responseChatId
                    )
                );

                updateHistoryItem(
                    responseChatId,
                    text
                );
            }

            if (event.user_message_id) {

                responseUserId =
                    String(
                        event.user_message_id
                    );
            }

            if (
                operation === "edit" ||
                operation === "regenerate"
            ) {

                removeMessagesAfter(
                    userMessage
                );

                if (operation === "edit") {

                    renderFormatted(
                        userMessage,
                        text
                    );
                }

                assistantMessage =
                    appendMessage(
                        "assistant",
                        ""
                    );

                showThinking(
                    assistantMessage
                );
            }

            if (responseUserId) {

                setMessageId(
                    userMessage,
                    responseUserId
                );
            }

            if (
                temporary &&
                !temporaryUserRecorded
            ) {

                rememberTemporaryMessage(
                    "user",
                    text
                );

                temporaryUserRecorded = true;
            }

            setMessageStatus(
                userMessage,
                "complete"
            );

            addMessageActions(userMessage);

            cancelEdit(false);
        }

        try {

            const response = await fetch(
                "/api/answer",
                {
                    method: "POST",

                    credentials: "same-origin",

                    headers: {

                        "X-CSRF-Token": csrf
                    },

                    body: data,

                    redirect: "error",
                    signal: requestController.signal
                }
            );

            if (!response.ok) {
                throw new Error(await requestFailure(response));
            }
            if (!/application\/(?:x-)?ndjson/i.test(response.headers.get("content-type") || "")) {
                throw new Error(failureText(2));
            }

            await readStream(
                response,
                event => {

                    if (
                        !event ||
                        typeof event !== "object"
                    ) return;

                    if (event.error) {

                        if (
                            event.user_message_id &&
                            !accepted
                        ) {

                            acceptRequest({

                                chat_id:
                                    event.id,

                                user_message_id:
                                    event.user_message_id
                            });
                        }

                        throw new Error(
                            event.code === "response_interrupted" ? failureText(2) : tr("error", "Something went wrong.")
                        );
                    }

                    if (
                        event.chat_id ||
                        event.user_message_id
                    ) {

                        acceptRequest(event);
                    }

                    if (
                        typeof event.delta ===
                        "string"
                    ) {

                        if (!accepted) {

                            acceptRequest(event);
                        }

                        reply += event.delta;
                        lastStreamHTML = typeof event.html === "string" ? event.html : null;

                        renderStreamingContent(
                            assistantMessage,
                            reply,
                            event.html
                        );
                    }

                    if (
                        typeof event.image ===
                        "string"
                    ) {

                        if (!accepted) {

                            acceptRequest(event);
                        }

                        receivedImage = true;

                        renderGeneratedImage(
                            assistantMessage,
                            event.image
                        );
                    }

                    if (event.done === true) {

                        if (!accepted) {

                            acceptRequest({

                                chat_id:
                                    event.id,

                                user_message_id:
                                    event.user_message_id
                            });
                        }

                        completed = true;
                        if (event.truncated === true) notify(failureText(3));

                        if (event.id && !temporary) {

                            responseChatId =
                                String(event.id);

                            setChatId(
                                responseChatId
                            );

                            workspace.dataset.chatId =
                                responseChatId;

                            history.replaceState(
                                {},
                                "",
                                "/chat?id=" +
                                encodeURIComponent(
                                    responseChatId
                                )
                            );

                            updateHistoryItem(
                                responseChatId,
                                text
                            );
                        }

                        if (
                            event.assistant_message_id
                        ) {

                            responseAssistantId =
                                String(
                                    event.assistant_message_id
                                );

                            setMessageId(
                                assistantMessage,
                                responseAssistantId
                            );
                        }

                        if (
                            typeof event.html ===
                            "string"
                        ) {

                            finalHTML = event.html;
                        }

                        if (
                            Array.isArray(
                                event.suggestions
                            )
                        ) {

                            suggestions =
                                event.suggestions;
                        }
                    }
                }
            );

            if (!completed) {

                throw new Error(failureText(2));
            }

            if (!receivedImage) {

                if (
                    finalHTML === null &&
                    reply
                ) {

                    finalHTML =
                        await formatResponse(
                            reply
                        );
                }

                renderFormatted(
                    assistantMessage,
                    reply,
                    finalHTML
                );

                if (temporary) {

                    rememberTemporaryMessage(
                        "assistant",
                        reply
                    );
                }
            }

            setMessageStatus(
                assistantMessage,
                "complete"
            );

            setMessageStatus(
                userMessage,
                "complete"
            );

            finishThinking(
                assistantMessage
            );

            addMessageActions(userMessage);

            renderSuggestions(suggestions);

            if (imageEnabled) {

                setField(
                    "generate_image",
                    "0"
                );

                updateTools();
            }

            scrollBottom(true);

        } catch (error) {

            const stopped = requestController.signal.aborted;
            const failureMessage = error instanceof TypeError ? failureText(2) : (error.message || failureText(2));

            if (accepted) {

                if (
                    assistantMessage &&
                    !receivedImage
                ) {

                    renderFormatted(
                        assistantMessage,
                        reply,
                        lastStreamHTML
                    );
                }

                if (
                    temporary &&
                    reply
                ) {

                    rememberTemporaryMessage(
                        "assistant",
                        reply
                    );
                }

                setMessageStatus(
                    assistantMessage,
                    stopped
                        ? "stopped"
                        : "failed",
                    stopped
                        ? tr(
                            "response_stopped",
                            "Response stopped."
                        )
                        : failureMessage
                );

                setMessageStatus(
                    userMessage,
                    stopped
                        ? "stopped"
                        : "failed"
                );

                finishThinking(
                    assistantMessage
                );

                addMessageActions(
                    userMessage
                );

            } else {

                if (operation === "send") {

                    userMessage?.remove();

                    assistantMessage?.remove();
                }

                box.value = originalDraft;

                attachments =
                    originalAttachments;

                renderAttachments();

                resizeComposer();

                if (
                    !list.querySelector(
                        ".message"
                    )
                ) {

                    const welcome =
                        $("#welcome");

                    if (welcome) {

                        welcome.hidden = false;
                    }

                    const starters =
                        $("#starters");

                    if (starters) {

                        starters.hidden = false;
                    }

                    workspace.classList.add(
                        "empty-chat"
                    );
                }

                if (
                    operation === "edit" &&
                    targetId
                ) {

                    action = "edit";

                    messageId = targetId;

                    setField(
                        "action",
                        "edit"
                    );

                    setField(
                        "message_id",
                        targetId
                    );

                    const banner =
                        $("#editingBanner");

                    if (banner) {

                        banner.hidden = false;
                    }

                } else {

                    cancelEdit(false);
                }
            }

            if (!stopped) {

                notify(
                    failureMessage
                );
            }

        } finally {

            if (
                controller === requestController
            ) {

                controller = null;
            }

            setBusy(false);

            resizeComposer();

            if (!mobile.matches && !document.querySelector("dialog[open]")) {
                box.focus({ preventScroll: true });
            }
        }
    }


    /* ==================================================
       27. COMPOSER EVENTS
       ================================================== */

    form.addEventListener(
        "submit",
        event => {

            event.preventDefault();

            if (controller) return;

            sendMessage();
        }
    );

    box.addEventListener(
        "input",
        resizeComposer
    );

    box.addEventListener(
        "keydown",
        event => {

            if (
                event.key !== "Enter" ||
                event.shiftKey ||
                event.isComposing ||
                event.keyCode === 229
            ) return;

            event.preventDefault();

            if (!controller) {

                form.requestSubmit();
            }
        }
    );

    stop?.addEventListener(
        "click",
        event => {

            event.preventDefault();

            if (!controller) return;

            stop.disabled = true;

            controller.abort();
        }
    );

    window.addEventListener(
        "beforeunload",
        event => {

            const hasTemporaryContent =
                temporary &&
                (
                    temporaryHistory.length > 0 ||
                    box.value.trim() ||
                    attachments.length > 0
                );

            if (
                controller ||
                hasTemporaryContent
            ) {

                event.preventDefault();

                event.returnValue = "";
            }
        }
    );

    /* ==================================================
       28. MULTILINGUAL WELCOME
       ================================================== */

    const welcomeMessages = {

        en: {
            greeting: "Hello",
            anonymous: "Welcome to ZAKI AI",
            subtitle: "What can I help you with today?"
        },

        ar: {
            greeting: "مرحباً",
            anonymous: "مرحباً بك في ذكي",
            subtitle: "كيف يمكنني مساعدتك اليوم؟"
        },

        tr: {
            greeting: "Merhaba",
            anonymous: "ZAKI AI'ya hoş geldiniz",
            subtitle: "Bugün size nasıl yardımcı olabilirim?"
        },

        de: {
            greeting: "Hallo",
            anonymous: "Willkommen bei ZAKI AI",
            subtitle: "Wie kann ich Ihnen heute helfen?"
        },

        fr: {
            greeting: "Bonjour",
            anonymous: "Bienvenue sur ZAKI AI",
            subtitle: "Comment puis-je vous aider aujourd’hui ?"
        },

        es: {
            greeting: "Hola",
            anonymous: "Bienvenido a ZAKI AI",
            subtitle: "¿En qué puedo ayudarte hoy?"
        },

        it: {
            greeting: "Ciao",
            anonymous: "Benvenuto su ZAKI AI",
            subtitle: "Come posso aiutarti oggi?"
        },

        pt: {
            greeting: "Olá",
            anonymous: "Boas-vindas ao ZAKI AI",
            subtitle: "Como posso ajudar você hoje?"
        },

        ru: {
            greeting: "Здравствуйте",
            anonymous: "Добро пожаловать в ZAKI AI",
            subtitle: "Чем я могу помочь вам сегодня?"
        },

        zh: {
            greeting: "你好",
            anonymous: "欢迎使用 ZAKI AI",
            subtitle: "今天有什么可以帮助您的？"
        },

        ja: {
            greeting: "こんにちは",
            anonymous: "ZAKI AIへようこそ",
            subtitle: "今日はどのようなお手伝いができますか？"
        },

        ko: {
            greeting: "안녕하세요",
            anonymous: "ZAKI AI에 오신 것을 환영합니다",
            subtitle: "오늘 무엇을 도와드릴까요?"
        },

        hi: {
            greeting: "नमस्ते",
            anonymous: "ZAKI AI में आपका स्वागत है",
            subtitle: "आज मैं आपकी कैसे मदद कर सकता हूँ?"
        },

        ur: {
            greeting: "السلام علیکم",
            anonymous: "ZAKI AI میں خوش آمدید",
            subtitle: "آج میں آپ کی کیا مدد کر سکتا ہوں؟"
        },

        fa: {
            greeting: "سلام",
            anonymous: "به ZAKI AI خوش آمدید",
            subtitle: "امروز چگونه می‌توانم به شما کمک کنم؟"
        }
    };

    function currentLanguage() {

        return (
            window.ZAKI?.language ||
            document.documentElement.lang ||
            "en"
        ).toLowerCase().split("-")[0];
    }

    function updateWelcome() {

        const language = currentLanguage();

        const content =
            welcomeMessages[language] ||
            welcomeMessages.en;

        const name = String(
            workspace.dataset.name || ""
        ).trim();

        const greeting = $("#welcomeGreeting");

        const subtitle = $("#welcomeSubtitle");

        const date = $("#welcomeDate");

        if (greeting) {

            greeting.dir = "auto";

            greeting.textContent = name

                ? content.greeting +
                  (
                      language === "ar" ||
                      language === "fa" ||
                      language === "ur"
                          ? "، "
                          : language === "zh"
                              ? "，"
                              : " "
                  ) +
                  name

                : content.anonymous;
        }

        if (subtitle) {

            subtitle.textContent =
                content.subtitle;
        }

        if (date) {

            try {

                date.textContent =
                    new Intl.DateTimeFormat(
                        language,
                        {
                            weekday: "long",
                            month: "long",
                            day: "numeric"
                        }
                    ).format(new Date());

            } catch {

                date.textContent =
                    new Date().toLocaleDateString();
            }
        }
    }


    /* ==================================================
       29. INTERFACE TRANSLATIONS
       ================================================== */

    function updateInterfaceTranslations() {

        $$("[data-i18n]").forEach(element => {

            const key = element.dataset.i18n;

            const translation =
                window.ZAKI?.translations?.[key];

            if (typeof translation !== "string") {
                return;
            }

            const hasChildren =
                element.children.length > 0;

            if (!hasChildren) {

                element.textContent = translation;

            } else {

                const label = $(
                    "[data-i18n-label]",
                    element
                );

                if (label) {

                    label.textContent = translation;

                } else {

                    const textNodes =
                        Array.from(element.childNodes)
                            .filter(node =>

                                node.nodeType ===
                                Node.TEXT_NODE &&

                                node.textContent.trim()
                            );

                    if (textNodes.length) {

                        textNodes[0].textContent =
                            " " + translation + " ";

                        textNodes.slice(1)
                            .forEach(node => {

                                node.textContent = "";
                            });
                    }
                }
            }
        });

        $$("[data-i18n-placeholder]")
            .forEach(element => {

                const key =
                    element.dataset.i18nPlaceholder;

                const translation =
                    window.ZAKI?.translations?.[key];

                if (typeof translation === "string") {

                    element.placeholder =
                        translation;
                }
            });

        $$("[data-i18n-title]")
            .forEach(element => {

                const key =
                    element.dataset.i18nTitle;

                const translation =
                    window.ZAKI?.translations?.[key];

                if (typeof translation === "string") {

                    element.title =
                        translation;
                }
            });

        $$("[data-i18n-aria]")
            .forEach(element => {

                const key =
                    element.dataset.i18nAria;

                const translation =
                    window.ZAKI?.translations?.[key];

                if (typeof translation === "string") {

                    element.setAttribute(
                        "aria-label",
                        translation
                    );
                }
            });

        const language = currentLanguage();

        document.documentElement.lang =
            language;

        document.documentElement.dir =
            ["ar", "ur", "fa"].includes(language)
                ? "rtl"
                : "ltr";

        if (window.ZAKI) {

            window.ZAKI.speechLanguage =
                speechLanguages[language] ||
                "en-US";
        }

        const selectedMode =
            mode?.value || "general";

        const selectedModeLabel =
            $("#selectedModeLabel");

        if (selectedModeLabel) {

            selectedModeLabel.textContent =
                modeTitle(selectedMode);
        }

        $$(
            "button[data-select-mode], " +
            "button[data-mode]"
        ).forEach(button => {

            const value =
                button.dataset.selectMode ||
                button.dataset.mode;

            if (!modes[value]) return;

            const label =
                $(".mode-information strong", button) ||
                $("strong", button) ||
                $("[data-mode-label]", button) ||
                $("span:not(.mode-icon)", button);

            if (label && !label.querySelector("svg")) {

                label.textContent =
                    modeTitle(value);
            }
        });

        $$(".message.user .message-author", list)
            .forEach(author => {

                const label = $("span", author);

                if (label && !label.querySelector("svg")) {

                    label.textContent =
                        tr("you", "You");
                }
            });

        updateWelcome();

        renderStarters();

        updateTools();

        refreshMessageActions();

        updateAppearanceCards();
    }


    /* ==================================================
       30. LANGUAGE SETTINGS
       ================================================== */

    let savingLanguage = false;

    document.addEventListener(
        "change",
        async event => {

            const element = event.target;

            if (!(element instanceof Element)) {
                return;
            }

            if (
                !element.matches(
                    "[data-chat-language-select]"
                )
            ) return;

            if (savingLanguage) return;

            if (
                typeof window.updateZAKISettings !==
                "function"
            ) return;

            const draft = box.value;

            const previous =
                currentLanguage();

            savingLanguage = true;

            element.disabled = true;

            try {

                await window.updateZAKISettings({

                    lang: element.value
                });

                box.value = draft;

                resizeComposer();

                updateInterfaceTranslations();

            } catch {

                element.value = previous;

                notify(tr(
                    "language_error",
                    "Unable to save your language."
                ));

            } finally {

                savingLanguage = false;

                element.disabled = false;
            }
        }
    );


    /* ==================================================
       31. EXPORT CONVERSATIONS
       ================================================== */

    function conversationTitle() {

        const active =
            $(".conversation-item.active");

        return (
            $(".conversation-title", active || document)
                ?.textContent.trim() ||
            "ZAKI AI Conversation"
        );
    }

    function buildExportText(markdown = false) {

        const messages =
            $$(".message", list);

        const title =
            conversationTitle();

        const output = [

            markdown
                ? "# " + title
                : title,

            new Date().toLocaleString(
                currentLanguage()
            ),

            ""
        ];

        messages.forEach(message => {

            const author =
                message.dataset.role === "user"

                    ? tr("you", "You")

                    : "ZAKI AI";

            output.push(

                markdown
                    ? "## " + author
                    : author + ":",

                "",

                getRawMessage(message),

                "",

                markdown ? "---" : "",

                ""
            );
        });

        return output.join("\n");
    }

    function downloadTextFile(
        content,
        extension,
        type
    ) {

        const blob = new Blob(
            [content],
            {
                type: type + ";charset=utf-8"
            }
        );

        const url =
            URL.createObjectURL(blob);

        const link =
            document.createElement("a");

        const filename =
            conversationTitle()
                .replace(/[<>:"/\\|?*\u0000-\u001F]/g, "")
                .trim()
                .slice(0, 80) ||
            "ZAKI-AI-Conversation";

        link.href = url;

        link.download =
            filename + "." + extension;

        document.body.append(link);

        link.click();

        link.remove();

        setTimeout(() => {

            URL.revokeObjectURL(url);

        }, 1000);
    }

    function exportConversation(
        format = "txt"
    ) {

        if (controller) {

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return;
        }

        if (!list.querySelector(".message")) {

            notify(tr(
                "nothing_to_export",
                "There is no conversation to export."
            ));

            return;
        }

        closeMenus();

        if (format === "md") {

            downloadTextFile(
                buildExportText(true),
                "md",
                "text/markdown"
            );

        } else {

            downloadTextFile(
                buildExportText(false),
                "txt",
                "text/plain"
            );
        }
    }

    function printConversation() {

        if (controller) {

            notify(tr(
                "stop_first",
                "Stop the current response first."
            ));

            return;
        }

        if (!list.querySelector(".message")) {

            notify(tr(
                "nothing_to_export",
                "There is no conversation to export."
            ));

            return;
        }

        closeMenus();

        settings?.close();

        document.body.classList.add(
            "printing-conversation"
        );

        window.print();
    }

    bind("#exportText", "click", event => {

        event.preventDefault();

        exportConversation("txt");
    });

    bind("#exportMarkdown", "click", event => {

        event.preventDefault();

        exportConversation("md");
    });

    bind("#exportPDF", "click", event => {

        event.preventDefault();

        printConversation();
    });

    document.addEventListener(
        "click",
        event => {

            const button = event.target.closest(
                "[data-export-format]"
            );

            if (!button) return;

            event.preventDefault();

            const format =
                button.dataset.exportFormat;

            if (format === "pdf") {

                printConversation();

            } else {

                exportConversation(format);
            }
        }
    );

    window.addEventListener(
        "afterprint",
        () => {

            document.body.classList.remove(
                "printing-conversation"
            );
        }
    );


    /* ==================================================
       32. KEYBOARD AND ACCESSIBILITY
       ================================================== */

    document.addEventListener(
        "keydown",
        event => {

            if (event.key === "Escape") {

                if (
                    action === "edit" &&
                    !controller
                ) {

                    cancelEdit(true);
                }
            }

            if (
                (event.ctrlKey || event.metaKey) &&
                event.shiftKey &&
                event.key.toLowerCase() === "o"
            ) {

                event.preventDefault();

                if (controller) return;

                $("#newChatForm")?.requestSubmit();
            }
        }
    );

    function initializeAccessibility() {

        const labels = [

            ["#send", "send", "Send message"],

            ["#stop", "stop", "Stop response"],

            ["#mic", "voice_input", "Voice input"],

            ["#toggleSide", "toggle_sidebar", "Toggle sidebar"],

            ["#openPalette", "command_palette", "Command palette"],

            ["#temporaryToggle", "temporary", "Temporary chat"]
        ];

        labels.forEach(
            ([selector, key, fallback]) => {

                const element = $(selector);

                if (!element) return;

                element.setAttribute(
                    "aria-label",
                    tr(key, fallback)
                );

                element.setAttribute(
                    "data-i18n-aria",
                    key
                );

                if (!element.title) {

                    element.title =
                        tr(key, fallback);
                }
            }
        );

        box.setAttribute(
            "aria-label",
            tr("placeholder", "Message ZAKI AI")
        );

        box.setAttribute(
            "data-i18n-aria",
            "placeholder"
        );

        list.setAttribute(
            "role",
            "log"
        );

        list.setAttribute(
            "aria-live",
            "polite"
        );

        list.setAttribute(
            "aria-relevant",
            "additions"
        );
    }


    /* ==================================================
       33. LOGOUT
       ================================================== */

    document.addEventListener(
        "submit",
        event => {

            const submitted =
                event.target;

            if (
                !(submitted instanceof HTMLFormElement)
            ) return;

            const url = new URL(
                submitted.action,
                location.href
            );

            if (
                url.origin !== location.origin ||
                url.pathname !== "/logout"
            ) return;

            if (controller) {

                event.preventDefault();

                notify(tr(
                    "stop_first",
                    "Stop the current response first."
                ));

                return;
            }

            if (
                temporary &&
                (
                    temporaryHistory.length ||
                    box.value.trim() ||
                    attachments.length
                )
            ) {

                const accepted = confirm(tr(
                    "logout_temporary_confirm",
                    "Log out? Your temporary conversation will be lost."
                ));

                if (!accepted) {

                    event.preventDefault();

                    return;
                }
            }

            closeMenus();

            temporary = false;

            temporaryHistory = [];

            attachments = [];

            stopRecording();

            if ("speechSynthesis" in window) {

                speechSynthesis.cancel();
            }
        }
    );


    /* ==================================================
       34. FINAL INITIALIZATION
       ================================================== */

    function initializeZAKI() {
        if (workspace.dataset.initialized === "true") return;
        closeMenus();

        const responseLanguage = $("#responseLanguageSelect");
        if (responseLanguage) {
            responseLanguage.hidden = false;
            responseLanguage.disabled = false;
            $("#responseLanguageFallback")?.setAttribute("hidden", "");
        }
        const initialMode =
            workspace.dataset.mode ||
            mode?.value ||
            "general";

        const selectedMode =
            modes[initialMode]
                ? initialMode
                : "general";

        setField(
            "mode",
            selectedMode
        );

        setField(
            "temporary",
            "0"
        );

        setField(
            "action",
            "send"
        );

        setField(
            "message_id",
            ""
        );

        setField(
            "generate_image",
            "0"
        );

        setField(
            "web",
            selectedMode === "research"
                ? "1"
                : "0"
        );

        temporary = false;

        temporaryHistory = [];

        action = "send";

        messageId = "";

        const banner =
            $("#temporaryBanner");

        if (banner) {

            banner.hidden = true;
        }

        const editingBanner =
            $("#editingBanner");

        if (editingBanner) {

            editingBanner.hidden = true;
        }

        const initialChatId =
            workspace.dataset.chatId ||
            chatId();

        if (initialChatId) {

            setChatId(initialChatId);
        }

        initializeMessages();

        initializeAccessibility();

        chooseMode(selectedMode);

        updateInterfaceTranslations();

        updateAppearanceCards();

        renderAttachments();

        updateTools();

        resizeComposer();

        setBusy(false);

        if (
            list.querySelector(".message")
        ) {

            hideWelcome();

            requestAnimationFrame(() => {

                scrollBottom(true);
            });

        } else {

            const welcome =
                $("#welcome");

            if (welcome) {

                welcome.hidden = false;
            }

            workspace.classList.add(
                "empty-chat"
            );
        }

        if (
            !mobile.matches &&
            !list.querySelector(".message")
        ) {

            box.focus({
                preventScroll: true
            });
        }

        workspace.dataset.initialized =
            "true";

        console.info(
            "ZAKI AI workspace initialized."
        );
    }

    if (
        document.readyState === "loading"
    ) {

        document.addEventListener(
            "DOMContentLoaded",
            initializeZAKI,
            { once: true }
        );

    } else {

        initializeZAKI();
    }

})();

/* ======================================================
   END OF ZAKI AI CHAT JAVASCRIPT
   ====================================================== */