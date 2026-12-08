
# ==================================================
# ZAKI AI — MULTILINGUAL TRANSLATION SYSTEM
# ==================================================

LANGUAGES = {
    "en": "English",
    "ar": "العربية",
    "tr": "Türkçe",
    "de": "Deutsch",
    "fr": "Français",
    "es": "Español",
    "it": "Italiano",
    "pt": "Português",
    "ru": "Русский",
    "zh": "简体中文",
    "ja": "日本語",
    "ko": "한국어",
    "hi": "हिन्दी",
    "ur": "اردو",
    "fa": "فارسی",
}

RTL_LANGUAGES = {"ar", "ur", "fa"}

SPEECH_LANGUAGES = {
    "en": "en-US",
    "ar": "ar-SA",
    "tr": "tr-TR",
    "de": "de-DE",
    "fr": "fr-FR",
    "es": "es-ES",
    "it": "it-IT",
    "pt": "pt-BR",
    "ru": "ru-RU",
    "zh": "zh-CN",
    "ja": "ja-JP",
    "ko": "ko-KR",
    "hi": "hi-IN",
    "ur": "ur-PK",
    "fa": "fa-IR",
}

KEYS = (
    "new_chat",
    "search",
    "settings",
    "my_account",
    "language",
    "appearance",
    "login",
    "signup",
    "logout",
    "send",
    "placeholder",
    "save",
    "cancel",
    "delete",
    "rename",
    "welcome",
)

WORDS = {

    "en": (
        "New chat",
        "Search",
        "Settings",
        "My account",
        "Language",
        "Appearance",
        "Log in",
        "Create account",
        "Log out",
        "Send",
        "Ask ZAKI anything...",
        "Save",
        "Cancel",
        "Delete",
        "Rename",
        "Welcome to ZAKI AI",
    ),

    "ar": (
        "محادثة جديدة",
        "بحث",
        "الإعدادات",
        "حسابي",
        "اللغة",
        "المظهر",
        "تسجيل الدخول",
        "إنشاء حساب",
        "تسجيل الخروج",
        "إرسال",
        "اسأل زكي عن أي شيء...",
        "حفظ",
        "إلغاء",
        "حذف",
        "إعادة التسمية",
        "مرحباً بك في ZAKI AI",
    ),

    "tr": (
        "Yeni sohbet",
        "Ara",
        "Ayarlar",
        "Hesabım",
        "Dil",
        "Görünüm",
        "Giriş yap",
        "Hesap oluştur",
        "Çıkış yap",
        "Gönder",
        "ZAKI'ye istediğini sor...",
        "Kaydet",
        "İptal",
        "Sil",
        "Yeniden adlandır",
        "ZAKI AI'ya hoş geldiniz",
    ),

    "de": (
        "Neuer Chat",
        "Suchen",
        "Einstellungen",
        "Mein Konto",
        "Sprache",
        "Darstellung",
        "Anmelden",
        "Konto erstellen",
        "Abmelden",
        "Senden",
        "Frag ZAKI etwas...",
        "Speichern",
        "Abbrechen",
        "Löschen",
        "Umbenennen",
        "Willkommen bei ZAKI AI",
    ),

    "fr": (
        "Nouvelle discussion",
        "Rechercher",
        "Paramètres",
        "Mon compte",
        "Langue",
        "Apparence",
        "Connexion",
        "Créer un compte",
        "Déconnexion",
        "Envoyer",
        "Demandez ce que vous voulez à ZAKI...",
        "Enregistrer",
        "Annuler",
        "Supprimer",
        "Renommer",
        "Bienvenue sur ZAKI AI",
    ),

    "es": (
        "Nuevo chat",
        "Buscar",
        "Configuración",
        "Mi cuenta",
        "Idioma",
        "Apariencia",
        "Iniciar sesión",
        "Crear cuenta",
        "Cerrar sesión",
        "Enviar",
        "Pregúntale lo que quieras a ZAKI...",
        "Guardar",
        "Cancelar",
        "Eliminar",
        "Renombrar",
        "Te damos la bienvenida a ZAKI AI",
    ),

    "it": (
        "Nuova chat",
        "Cerca",
        "Impostazioni",
        "Il mio account",
        "Lingua",
        "Aspetto",
        "Accedi",
        "Crea account",
        "Esci",
        "Invia",
        "Chiedi qualsiasi cosa a ZAKI...",
        "Salva",
        "Annulla",
        "Elimina",
        "Rinomina",
        "Ti diamo il benvenuto su ZAKI AI",
    ),

    "pt": (
        "Nova conversa",
        "Pesquisar",
        "Configurações",
        "Minha conta",
        "Idioma",
        "Aparência",
        "Entrar",
        "Criar conta",
        "Sair",
        "Enviar",
        "Pergunte qualquer coisa ao ZAKI...",
        "Salvar",
        "Cancelar",
        "Excluir",
        "Renomear",
        "Boas-vindas ao ZAKI AI",
    ),

    "ru": (
        "Новый чат",
        "Поиск",
        "Настройки",
        "Мой аккаунт",
        "Язык",
        "Внешний вид",
        "Войти",
        "Создать аккаунт",
        "Выйти",
        "Отправить",
        "Спросите ZAKI о чём угодно...",
        "Сохранить",
        "Отмена",
        "Удалить",
        "Переименовать",
        "Добро пожаловать в ZAKI AI",
    ),

    "zh": (
        "新建对话",
        "搜索",
        "设置",
        "我的账户",
        "语言",
        "外观",
        "登录",
        "创建账户",
        "退出登录",
        "发送",
        "向 ZAKI 提问...",
        "保存",
        "取消",
        "删除",
        "重命名",
        "欢迎使用 ZAKI AI",
    ),

    "ja": (
        "新しいチャット",
        "検索",
        "設定",
        "マイアカウント",
        "言語",
        "外観",
        "ログイン",
        "アカウント作成",
        "ログアウト",
        "送信",
        "ZAKI に何でも聞いてください...",
        "保存",
        "キャンセル",
        "削除",
        "名前を変更",
        "ZAKI AI へようこそ",
    ),

    "ko": (
        "새 채팅",
        "검색",
        "설정",
        "내 계정",
        "언어",
        "화면 설정",
        "로그인",
        "계정 만들기",
        "로그아웃",
        "보내기",
        "ZAKI에게 무엇이든 물어보세요...",
        "저장",
        "취소",
        "삭제",
        "이름 변경",
        "ZAKI AI에 오신 것을 환영합니다",
    ),

    "hi": (
        "नई चैट",
        "खोजें",
        "सेटिंग्स",
        "मेरा खाता",
        "भाषा",
        "दिखावट",
        "लॉग इन करें",
        "खाता बनाएँ",
        "लॉग आउट करें",
        "भेजें",
        "ZAKI से कुछ भी पूछें...",
        "सहेजें",
        "रद्द करें",
        "हटाएँ",
        "नाम बदलें",
        "ZAKI AI में आपका स्वागत है",
    ),

    "ur": (
        "نئی گفتگو",
        "تلاش",
        "ترتیبات",
        "میرا اکاؤنٹ",
        "زبان",
        "ظاہری شکل",
        "لاگ ان کریں",
        "اکاؤنٹ بنائیں",
        "لاگ آؤٹ کریں",
        "بھیجیں",
        "ZAKI سے کچھ بھی پوچھیں...",
        "محفوظ کریں",
        "منسوخ کریں",
        "حذف کریں",
        "نام تبدیل کریں",
        "ZAKI AI میں خوش آمدید",
    ),

    "fa": (
        "گفتگوی جدید",
        "جستجو",
        "تنظیمات",
        "حساب من",
        "زبان",
        "ظاهر",
        "ورود",
        "ایجاد حساب",
        "خروج از حساب",
        "ارسال",
        "هر چیزی از ZAKI بپرسید...",
        "ذخیره",
        "لغو",
        "حذف",
        "تغییر نام",
        "به ZAKI AI خوش آمدید",
    ),
}


# ==================================================
# CORE TRANSLATION FUNCTIONS
# ==================================================

def normalize_language(language="en"):

    if not isinstance(language, str):
        return "en"

    language = (
        language.strip()
        .lower()
        .replace("_", "-")
        .split("-")[0]
    )

    return language if language in LANGUAGES else "en"


def get_direction(language="en"):

    language = normalize_language(language)

    return "rtl" if language in RTL_LANGUAGES else "ltr"


def get_speech_language(language="en"):

    language = normalize_language(language)

    return SPEECH_LANGUAGES.get(language, "en-US")


def build_translations(keys, values):

    result = {}

    for language in LANGUAGES:

        if language not in values:

            raise ValueError(
                f"Missing translations for {language}"
            )

        words = values[language]

        if len(words) != len(keys):

            raise ValueError(
                f"Invalid translation length for "
                f"{language}: {len(words)} "
                f"instead of {len(keys)}"
            )

        result[language] = dict(
            zip(keys, words)
        )

    return result


TRANSLATIONS = build_translations(
    KEYS,
    WORDS
)


def get_translations(language="en"):

    language = normalize_language(language)

    return {
        **TRANSLATIONS["en"],
        **TRANSLATIONS.get(language, {})
    }


def translate(key, language="en"):

    return get_translations(language).get(
        key,
        key
    )

LANGUAGES = {
    "en": "English",
    "ar": "العربية",
    "tr": "Türkçe",
    "de": "Deutsch",
    "fr": "Français",
    "es": "Español",
    "it": "Italiano",
    "pt": "Português",
    "ru": "Русский",
    "zh": "简体中文",
    "ja": "日本語",
    "ko": "한국어",
    "hi": "हिन्दी",
    "ur": "اردو",
    "fa": "فارسی",
}

RTL_LANGUAGES = {"ar", "ur", "fa"}

SPEECH_LANGUAGES = {
    "en": "en-US",
    "ar": "ar-SA",
    "tr": "tr-TR",
    "de": "de-DE",
    "fr": "fr-FR",
    "es": "es-ES",
    "it": "it-IT",
    "pt": "pt-BR",
    "ru": "ru-RU",
    "zh": "zh-CN",
    "ja": "ja-JP",
    "ko": "ko-KR",
    "hi": "hi-IN",
    "ur": "ur-PK",
    "fa": "fa-IR",
}

KEYS = (
    "new_chat",
    "search",
    "settings",
    "my_account",
    "language",
    "appearance",
    "login",
    "signup",
    "logout",
    "send",
    "placeholder",
    "save",
    "cancel",
    "delete",
    "rename",
    "welcome",
)

WORDS = {
    "en": (
        "New chat", "Search", "Settings", "My account",
        "Language", "Appearance", "Log in",
        "Create account", "Log out", "Send",
        "Ask ZAKI anything...", "Save", "Cancel",
        "Delete", "Rename", "Welcome to ZAKI AI",
    ),

    "ar": (
        "محادثة جديدة", "بحث", "الإعدادات", "حسابي",
        "اللغة", "المظهر", "تسجيل الدخول",
        "إنشاء حساب", "تسجيل الخروج", "إرسال",
        "اسأل زكي أي شيء...", "حفظ", "إلغاء",
        "حذف", "إعادة التسمية", "مرحباً بك في زكي",
    ),

    "tr": (
        "Yeni sohbet", "Ara", "Ayarlar", "Hesabım",
        "Dil", "Görünüm", "Giriş yap",
        "Hesap oluştur", "Çıkış yap", "Gönder",
        "ZAKI'ye bir şey sor...", "Kaydet", "İptal",
        "Sil", "Yeniden adlandır", "ZAKI AI'ye hoş geldiniz",
    ),

    "de": (
        "Neuer Chat", "Suchen", "Einstellungen", "Mein Konto",
        "Sprache", "Darstellung", "Anmelden",
        "Konto erstellen", "Abmelden", "Senden",
        "Frag ZAKI etwas...", "Speichern", "Abbrechen",
        "Löschen", "Umbenennen", "Willkommen bei ZAKI AI",
    ),

    "fr": (
        "Nouvelle discussion", "Rechercher", "Paramètres",
        "Mon compte", "Langue", "Apparence", "Connexion",
        "Créer un compte", "Déconnexion", "Envoyer",
        "Demandez à ZAKI...", "Enregistrer", "Annuler",
        "Supprimer", "Renommer", "Bienvenue sur ZAKI AI",
    ),

    "es": (
        "Nuevo chat", "Buscar", "Configuración", "Mi cuenta",
        "Idioma", "Apariencia", "Iniciar sesión",
        "Crear cuenta", "Cerrar sesión", "Enviar",
        "Pregunta a ZAKI...", "Guardar", "Cancelar",
        "Eliminar", "Renombrar", "Bienvenido a ZAKI AI",
    ),

    "it": (
        "Nuova chat", "Cerca", "Impostazioni", "Il mio account",
        "Lingua", "Aspetto", "Accedi",
        "Crea account", "Esci", "Invia",
        "Chiedi a ZAKI...", "Salva", "Annulla",
        "Elimina", "Rinomina", "Benvenuto in ZAKI AI",
    ),

    "pt": (
        "Nova conversa", "Pesquisar", "Configurações",
        "Minha conta", "Idioma", "Aparência", "Entrar",
        "Criar conta", "Sair", "Enviar",
        "Pergunte ao ZAKI...", "Salvar", "Cancelar",
        "Excluir", "Renomear", "Bem-vindo ao ZAKI AI",
    ),

    "ru": (
        "Новый чат", "Поиск", "Настройки", "Мой аккаунт",
        "Язык", "Внешний вид", "Войти",
        "Создать аккаунт", "Выйти", "Отправить",
        "Спросите ZAKI...", "Сохранить", "Отмена",
        "Удалить", "Переименовать", "Добро пожаловать в ZAKI AI",
    ),

    "zh": (
        "新对话", "搜索", "设置", "我的账户",
        "语言", "外观", "登录",
        "创建账户", "退出登录", "发送",
        "向 ZAKI 提问...", "保存", "取消",
        "删除", "重命名", "欢迎使用 ZAKI AI",
    ),

    "ja": (
        "新しいチャット", "検索", "設定", "マイアカウント",
        "言語", "外観", "ログイン",
        "アカウント作成", "ログアウト", "送信",
        "ZAKI に質問する...", "保存", "キャンセル",
        "削除", "名前を変更", "ZAKI AI へようこそ",
    ),

    "ko": (
        "새 채팅", "검색", "설정", "내 계정",
        "언어", "테마", "로그인",
        "계정 만들기", "로그아웃", "보내기",
        "ZAKI에게 질문하세요...", "저장", "취소",
        "삭제", "이름 변경", "ZAKI AI에 오신 것을 환영합니다",
    ),

    "hi": (
        "नई चैट", "खोजें", "सेटिंग्स", "मेरा खाता",
        "भाषा", "दिखावट", "लॉग इन",
        "खाता बनाएँ", "लॉग आउट", "भेजें",
        "ZAKI से कुछ भी पूछें...", "सहेजें", "रद्द करें",
        "हटाएँ", "नाम बदलें", "ZAKI AI में आपका स्वागत है",
    ),

    "ur": (
        "نئی گفتگو", "تلاش", "ترتیبات", "میرا اکاؤنٹ",
        "زبان", "ظاہری شکل", "لاگ ان",
        "اکاؤنٹ بنائیں", "لاگ آؤٹ", "بھیجیں",
        "ZAKI سے کچھ بھی پوچھیں...", "محفوظ کریں", "منسوخ کریں",
        "حذف کریں", "نام تبدیل کریں", "ZAKI AI میں خوش آمدید",
    ),

    "fa": (
        "گفتگوی جدید", "جستجو", "تنظیمات", "حساب من",
        "زبان", "ظاهر", "ورود",
        "ایجاد حساب", "خروج", "ارسال",
        "از ZAKI بپرسید...", "ذخیره", "لغو",
        "حذف", "تغییر نام", "به ZAKI AI خوش آمدید",
    ),
}

# Build translation dictionaries.

TRANSLATIONS = {
    lang: dict(zip(KEYS, values))
    for lang, values in WORDS.items()
}

# Validate translation completeness.

for lang, values in WORDS.items():
    if len(values) != len(KEYS):
        raise ValueError(
            f"Incomplete translations for {lang}"
        )


def normalize_language(language):
    if not language:
        return "en"

    language = language.lower().split("-")[0]

    return language if language in LANGUAGES else "en"


def get_direction(language):
    language = normalize_language(language)

    return "rtl" if language in RTL_LANGUAGES else "ltr"


def get_translations(language):
    language = normalize_language(language)

    return {
        **TRANSLATIONS["en"],
        **TRANSLATIONS.get(language, {})
    }


def translate(key, language="en"):
    translations = get_translations(language)

    return translations.get(key, key)


def get_speech_language(language):
    language = normalize_language(language)

    return SPEECH_LANGUAGES.get(language, "en-US")

# ==================================================
# ZAKI AI — EXTENDED INTERFACE TRANSLATIONS V11
# ==================================================

EXTRA_KEYS = (
    "ai_spaces",
    "general",
    "study",
    "coding",
    "writing",
    "creative",
    "research",
    "language_coach",
    "recent_conversations",
    "pinned_conversations",
    "archived_conversations",
    "online",
    "temporary",
    "tools",
    "thinking",
    "profile",
    "personalization",
    "security",
    "data_controls",
    "privacy",
    "light",
    "dark",
    "auto",
    "attach_file",
    "upload_image",
    "upload_pdf",
    "web_search",
    "generate_image",
    "stop",
    "copy",
    "edit",
    "regenerate",
    "read_aloud",
    "pin",
    "unpin",
    "archive",
    "unarchive",
    "export",
    "close",
    "no_results",
    "backup_email",
    "delete_account",
    "response_language",
    "website_language",
    "automatic",
    "log_out",
)

EXTRA_VALUES = {

    "en": (
        "AI Spaces",
        "General",
        "Study Studio",
        "Coding",
        "Writing",
        "Creative Studio",
        "Deep Research",
        "Language Coach",
        "Recent conversations",
        "Pinned conversations",
        "Archived conversations",
        "Online",
        "Temporary",
        "Tools",
        "Thinking...",
        "My profile",
        "Personalization",
        "Security",
        "Data controls",
        "Privacy",
        "Light",
        "Dark",
        "System",
        "Attach file",
        "Upload image",
        "Upload PDF",
        "Web search",
        "Generate image",
        "Stop",
        "Copy",
        "Edit",
        "Regenerate",
        "Read aloud",
        "Pin",
        "Unpin",
        "Archive",
        "Unarchive",
        "Export",
        "Close",
        "No results found",
        "Backup email",
        "Delete account",
        "Response language",
        "Website language",
        "Automatic",
        "Log out",
    ),

    "tr": (
        "Yapay Zekâ Alanları",
        "Genel",
        "Çalışma Stüdyosu",
        "Kodlama",
        "Yazma",
        "Yaratıcı Stüdyo",
        "Derin Araştırma",
        "Dil Koçu",
        "Son sohbetler",
        "Sabitlenen sohbetler",
        "Arşivlenen sohbetler",
        "Çevrimiçi",
        "Geçici sohbet",
        "Araçlar",
        "Düşünüyor...",
        "Profilim",
        "Kişiselleştirme",
        "Güvenlik",
        "Veri yönetimi",
        "Gizlilik",
        "Açık",
        "Koyu",
        "Sistem",
        "Dosya ekle",
        "Görsel yükle",
        "PDF yükle",
        "İnternette ara",
        "Görsel oluştur",
        "Durdur",
        "Kopyala",
        "Düzenle",
        "Yeniden oluştur",
        "Sesli oku",
        "Sabitle",
        "Sabitlemeyi kaldır",
        "Arşivle",
        "Arşivden çıkar",
        "Dışa aktar",
        "Kapat",
        "Sonuç bulunamadı",
        "Yedek e-posta",
        "Hesabı sil",
        "Yanıt dili",
        "Site dili",
        "Otomatik",
        "Çıkış yap",
    ),

    "ar": (
        "مساحات الذكاء الاصطناعي",
        "عام",
        "استوديو الدراسة",
        "البرمجة",
        "الكتابة",
        "الاستوديو الإبداعي",
        "البحث العميق",
        "مدرب اللغة",
        "المحادثات الأخيرة",
        "المحادثات المثبتة",
        "المحادثات المؤرشفة",
        "متصل",
        "محادثة مؤقتة",
        "الأدوات",
        "جارٍ التفكير...",
        "ملفي الشخصي",
        "التخصيص",
        "الأمان",
        "إدارة البيانات",
        "الخصوصية",
        "فاتح",
        "داكن",
        "النظام",
        "إرفاق ملف",
        "رفع صورة",
        "رفع ملف PDF",
        "البحث في الإنترنت",
        "إنشاء صورة",
        "إيقاف",
        "نسخ",
        "تعديل",
        "إعادة الإنشاء",
        "القراءة بصوت عالٍ",
        "تثبيت",
        "إلغاء التثبيت",
        "أرشفة",
        "إلغاء الأرشفة",
        "تصدير",
        "إغلاق",
        "لا توجد نتائج",
        "البريد الإلكتروني الاحتياطي",
        "حذف الحساب",
        "لغة الرد",
        "لغة الموقع",
        "تلقائي",
        "تسجيل الخروج",
    ),

    "de": (
        "KI-Bereiche",
        "Allgemein",
        "Lernstudio",
        "Programmieren",
        "Schreiben",
        "Kreativstudio",
        "Tiefenrecherche",
        "Sprachcoach",
        "Letzte Unterhaltungen",
        "Angeheftete Unterhaltungen",
        "Archivierte Unterhaltungen",
        "Online",
        "Temporärer Chat",
        "Werkzeuge",
        "Denkt nach...",
        "Mein Profil",
        "Personalisierung",
        "Sicherheit",
        "Datenverwaltung",
        "Datenschutz",
        "Hell",
        "Dunkel",
        "System",
        "Datei anhängen",
        "Bild hochladen",
        "PDF hochladen",
        "Websuche",
        "Bild erstellen",
        "Stopp",
        "Kopieren",
        "Bearbeiten",
        "Neu generieren",
        "Vorlesen",
        "Anheften",
        "Loslösen",
        "Archivieren",
        "Archivierung aufheben",
        "Exportieren",
        "Schließen",
        "Keine Ergebnisse",
        "Ersatz-E-Mail",
        "Konto löschen",
        "Antwortsprache",
        "Websitesprache",
        "Automatisch",
        "Abmelden",
    ),

    "fr": (
        "Espaces IA",
        "Général",
        "Studio d'étude",
        "Programmation",
        "Rédaction",
        "Studio créatif",
        "Recherche approfondie",
        "Coach linguistique",
        "Conversations récentes",
        "Conversations épinglées",
        "Conversations archivées",
        "En ligne",
        "Chat temporaire",
        "Outils",
        "Réflexion...",
        "Mon profil",
        "Personnalisation",
        "Sécurité",
        "Gestion des données",
        "Confidentialité",
        "Clair",
        "Sombre",
        "Système",
        "Joindre un fichier",
        "Importer une image",
        "Importer un PDF",
        "Recherche web",
        "Générer une image",
        "Arrêter",
        "Copier",
        "Modifier",
        "Régénérer",
        "Lire à voix haute",
        "Épingler",
        "Désépingler",
        "Archiver",
        "Désarchiver",
        "Exporter",
        "Fermer",
        "Aucun résultat",
        "E-mail de secours",
        "Supprimer le compte",
        "Langue de réponse",
        "Langue du site",
        "Automatique",
        "Se déconnecter",
    ),

    "es": (
        "Espacios de IA",
        "General",
        "Estudio de aprendizaje",
        "Programación",
        "Escritura",
        "Estudio creativo",
        "Investigación profunda",
        "Tutor de idiomas",
        "Conversaciones recientes",
        "Conversaciones fijadas",
        "Conversaciones archivadas",
        "En línea",
        "Chat temporal",
        "Herramientas",
        "Pensando...",
        "Mi perfil",
        "Personalización",
        "Seguridad",
        "Control de datos",
        "Privacidad",
        "Claro",
        "Oscuro",
        "Sistema",
        "Adjuntar archivo",
        "Subir imagen",
        "Subir PDF",
        "Buscar en internet",
        "Generar imagen",
        "Detener",
        "Copiar",
        "Editar",
        "Regenerar",
        "Leer en voz alta",
        "Fijar",
        "Desfijar",
        "Archivar",
        "Desarchivar",
        "Exportar",
        "Cerrar",
        "Sin resultados",
        "Correo de respaldo",
        "Eliminar cuenta",
        "Idioma de respuesta",
        "Idioma del sitio",
        "Automático",
        "Cerrar sesión",
    ),

    "it": (
        "Spazi IA",
        "Generale",
        "Studio di apprendimento",
        "Programmazione",
        "Scrittura",
        "Studio creativo",
        "Ricerca approfondita",
        "Tutor linguistico",
        "Conversazioni recenti",
        "Conversazioni fissate",
        "Conversazioni archiviate",
        "Online",
        "Chat temporanea",
        "Strumenti",
        "Sto pensando...",
        "Il mio profilo",
        "Personalizzazione",
        "Sicurezza",
        "Gestione dei dati",
        "Privacy",
        "Chiaro",
        "Scuro",
        "Sistema",
        "Allega file",
        "Carica immagine",
        "Carica PDF",
        "Ricerca web",
        "Genera immagine",
        "Interrompi",
        "Copia",
        "Modifica",
        "Rigenera",
        "Leggi ad alta voce",
        "Fissa",
        "Rimuovi fissaggio",
        "Archivia",
        "Ripristina",
        "Esporta",
        "Chiudi",
        "Nessun risultato",
        "Email di recupero",
        "Elimina account",
        "Lingua della risposta",
        "Lingua del sito",
        "Automatico",
        "Esci",
    ),

    "pt": (
        "Espaços de IA",
        "Geral",
        "Estúdio de estudos",
        "Programação",
        "Escrita",
        "Estúdio criativo",
        "Pesquisa aprofundada",
        "Tutor de idiomas",
        "Conversas recentes",
        "Conversas fixadas",
        "Conversas arquivadas",
        "Online",
        "Chat temporário",
        "Ferramentas",
        "Pensando...",
        "Meu perfil",
        "Personalização",
        "Segurança",
        "Controle de dados",
        "Privacidade",
        "Claro",
        "Escuro",
        "Sistema",
        "Anexar arquivo",
        "Enviar imagem",
        "Enviar PDF",
        "Pesquisa na web",
        "Gerar imagem",
        "Parar",
        "Copiar",
        "Editar",
        "Gerar novamente",
        "Ler em voz alta",
        "Fixar",
        "Desafixar",
        "Arquivar",
        "Desarquivar",
        "Exportar",
        "Fechar",
        "Nenhum resultado",
        "E-mail de recuperação",
        "Excluir conta",
        "Idioma da resposta",
        "Idioma do site",
        "Automático",
        "Sair",
    ),

    "ru": (
        "Пространства ИИ",
        "Общее",
        "Учебная студия",
        "Программирование",
        "Письмо",
        "Творческая студия",
        "Глубокое исследование",
        "Языковой помощник",
        "Недавние беседы",
        "Закреплённые беседы",
        "Архивные беседы",
        "В сети",
        "Временный чат",
        "Инструменты",
        "Размышляю...",
        "Мой профиль",
        "Персонализация",
        "Безопасность",
        "Управление данными",
        "Конфиденциальность",
        "Светлая",
        "Тёмная",
        "Системная",
        "Прикрепить файл",
        "Загрузить изображение",
        "Загрузить PDF",
        "Поиск в интернете",
        "Создать изображение",
        "Остановить",
        "Копировать",
        "Редактировать",
        "Создать заново",
        "Читать вслух",
        "Закрепить",
        "Открепить",
        "Архивировать",
        "Разархивировать",
        "Экспорт",
        "Закрыть",
        "Нет результатов",
        "Резервная почта",
        "Удалить аккаунт",
        "Язык ответа",
        "Язык сайта",
        "Автоматически",
        "Выйти",
    ),

    "zh": (
        "AI 空间",
        "通用",
        "学习工作室",
        "编程",
        "写作",
        "创意工作室",
        "深度研究",
        "语言教练",
        "最近对话",
        "置顶对话",
        "已归档对话",
        "在线",
        "临时聊天",
        "工具",
        "思考中...",
        "我的资料",
        "个性化",
        "安全",
        "数据管理",
        "隐私",
        "浅色",
        "深色",
        "系统",
        "附加文件",
        "上传图片",
        "上传 PDF",
        "网络搜索",
        "生成图片",
        "停止",
        "复制",
        "编辑",
        "重新生成",
        "朗读",
        "置顶",
        "取消置顶",
        "归档",
        "取消归档",
        "导出",
        "关闭",
        "没有结果",
        "备用邮箱",
        "删除账户",
        "回复语言",
        "网站语言",
        "自动",
        "退出登录",
    ),

    "ja": (
        "AI スペース",
        "一般",
        "学習スタジオ",
        "プログラミング",
        "文章作成",
        "クリエイティブスタジオ",
        "詳細リサーチ",
        "言語コーチ",
        "最近の会話",
        "固定した会話",
        "アーカイブ済みの会話",
        "オンライン",
        "一時チャット",
        "ツール",
        "考え中...",
        "プロフィール",
        "パーソナライズ",
        "セキュリティ",
        "データ管理",
        "プライバシー",
        "ライト",
        "ダーク",
        "システム",
        "ファイルを添付",
        "画像をアップロード",
        "PDFをアップロード",
        "ウェブ検索",
        "画像を生成",
        "停止",
        "コピー",
        "編集",
        "再生成",
        "読み上げ",
        "固定",
        "固定を解除",
        "アーカイブ",
        "アーカイブ解除",
        "エクスポート",
        "閉じる",
        "結果がありません",
        "予備メール",
        "アカウントを削除",
        "回答言語",
        "サイトの言語",
        "自動",
        "ログアウト",
    ),

    "ko": (
        "AI 공간",
        "일반",
        "학습 스튜디오",
        "코딩",
        "글쓰기",
        "크리에이티브 스튜디오",
        "심층 연구",
        "언어 코치",
        "최근 대화",
        "고정된 대화",
        "보관된 대화",
        "온라인",
        "임시 채팅",
        "도구",
        "생각 중...",
        "내 프로필",
        "개인 설정",
        "보안",
        "데이터 관리",
        "개인정보 보호",
        "라이트",
        "다크",
        "시스템",
        "파일 첨부",
        "이미지 업로드",
        "PDF 업로드",
        "웹 검색",
        "이미지 생성",
        "중지",
        "복사",
        "편집",
        "다시 생성",
        "소리 내어 읽기",
        "고정",
        "고정 해제",
        "보관",
        "보관 해제",
        "내보내기",
        "닫기",
        "검색 결과 없음",
        "백업 이메일",
        "계정 삭제",
        "응답 언어",
        "웹사이트 언어",
        "자동",
        "로그아웃",
    ),

    "hi": (
        "एआई स्पेस",
        "सामान्य",
        "अध्ययन स्टूडियो",
        "कोडिंग",
        "लेखन",
        "रचनात्मक स्टूडियो",
        "गहन शोध",
        "भाषा प्रशिक्षक",
        "हाल की बातचीत",
        "पिन की गई बातचीत",
        "संग्रहीत बातचीत",
        "ऑनलाइन",
        "अस्थायी चैट",
        "उपकरण",
        "सोच रहा है...",
        "मेरी प्रोफ़ाइल",
        "वैयक्तिकरण",
        "सुरक्षा",
        "डेटा प्रबंधन",
        "गोपनीयता",
        "हल्का",
        "गहरा",
        "सिस्टम",
        "फ़ाइल संलग्न करें",
        "चित्र अपलोड करें",
        "PDF अपलोड करें",
        "वेब खोज",
        "चित्र बनाएँ",
        "रोकें",
        "कॉपी करें",
        "संपादित करें",
        "फिर से बनाएँ",
        "ज़ोर से पढ़ें",
        "पिन करें",
        "पिन हटाएँ",
        "संग्रहित करें",
        "संग्रह से हटाएँ",
        "निर्यात करें",
        "बंद करें",
        "कोई परिणाम नहीं",
        "बैकअप ईमेल",
        "खाता हटाएँ",
        "उत्तर की भाषा",
        "वेबसाइट की भाषा",
        "स्वचालित",
        "लॉग आउट",
    ),

    "ur": (
        "اے آئی اسپیسز",
        "عمومی",
        "مطالعہ اسٹوڈیو",
        "کوڈنگ",
        "تحریر",
        "تخلیقی اسٹوڈیو",
        "گہری تحقیق",
        "زبان کا کوچ",
        "حالیہ گفتگو",
        "پن کی گئی گفتگو",
        "محفوظ شدہ گفتگو",
        "آن لائن",
        "عارضی چیٹ",
        "ٹولز",
        "سوچ رہا ہے...",
        "میرا پروفائل",
        "ذاتی ترتیبات",
        "سیکیورٹی",
        "ڈیٹا کا انتظام",
        "رازداری",
        "روشن",
        "تاریک",
        "سسٹم",
        "فائل منسلک کریں",
        "تصویر اپ لوڈ کریں",
        "PDF اپ لوڈ کریں",
        "ویب تلاش",
        "تصویر بنائیں",
        "روکیں",
        "کاپی کریں",
        "ترمیم کریں",
        "دوبارہ بنائیں",
        "بلند آواز سے پڑھیں",
        "پن کریں",
        "پن ہٹائیں",
        "آرکائیو کریں",
        "آرکائیو سے نکالیں",
        "برآمد کریں",
        "بند کریں",
        "کوئی نتیجہ نہیں",
        "متبادل ای میل",
        "اکاؤنٹ حذف کریں",
        "جواب کی زبان",
        "ویب سائٹ کی زبان",
        "خودکار",
        "لاگ آؤٹ",
    ),

    "fa": (
        "فضاهای هوش مصنوعی",
        "عمومی",
        "استودیوی مطالعه",
        "برنامه‌نویسی",
        "نوشتن",
        "استودیوی خلاقیت",
        "پژوهش عمیق",
        "مربی زبان",
        "گفتگوهای اخیر",
        "گفتگوهای سنجاق‌شده",
        "گفتگوهای بایگانی‌شده",
        "آنلاین",
        "گفتگوی موقت",
        "ابزارها",
        "در حال فکر کردن...",
        "نمایه من",
        "شخصی‌سازی",
        "امنیت",
        "مدیریت داده‌ها",
        "حریم خصوصی",
        "روشن",
        "تاریک",
        "سیستم",
        "پیوست فایل",
        "بارگذاری تصویر",
        "بارگذاری PDF",
        "جستجوی وب",
        "ساخت تصویر",
        "توقف",
        "کپی",
        "ویرایش",
        "تولید دوباره",
        "خواندن با صدای بلند",
        "سنجاق کردن",
        "برداشتن سنجاق",
        "بایگانی",
        "خروج از بایگانی",
        "خروجی گرفتن",
        "بستن",
        "نتیجه‌ای یافت نشد",
        "ایمیل پشتیبان",
        "حذف حساب",
        "زبان پاسخ",
        "زبان وب‌سایت",
        "خودکار",
        "خروج از حساب",
    ),
}


# Validate translation lengths to prevent shifted labels.

for _lang, _values in EXTRA_VALUES.items():

    if len(_values) != len(EXTRA_KEYS):

        raise ValueError(
            f"Invalid translation length for {_lang}: "
            f"{len(_values)} instead of {len(EXTRA_KEYS)}"
        )


EXTENDED_TRANSLATIONS = {

    language: dict(zip(EXTRA_KEYS, values))

    for language, values in EXTRA_VALUES.items()

}


# Preserve the existing translation function.

_original_get_translations = get_translations


def get_translations(language="en"):

    language = normalize_language(language)

    result = dict(
        _original_get_translations(language)
    )

    result.update(
        EXTENDED_TRANSLATIONS["en"]
    )

    result.update(
        EXTENDED_TRANSLATIONS.get(language, {})
    )

    result["logout"] = result["log_out"]

    return result


# ==================================================
# END OF EXTENDED TRANSLATIONS V11
# ==================================================
