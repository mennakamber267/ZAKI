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
