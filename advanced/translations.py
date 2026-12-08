# ============================================================
# ZAKI AI — COMPLETE MULTILINGUAL TRANSLATION SYSTEM
# 15 languages | RTL support | Authentication | AI Spaces
# ============================================================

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


# ============================================================
# PART 1 — CORE TRANSLATIONS
# ============================================================

KEYS = """
new_chat search settings my_account language appearance
login signup logout send placeholder save cancel delete
rename welcome
""".split()

WORDS = {
    "en": "New chat|Search|Settings|My account|Language|Appearance|Log in|Create account|Log out|Send|Ask ZAKI anything...|Save|Cancel|Delete|Rename|Welcome to ZAKI AI",

    "ar": "محادثة جديدة|بحث|الإعدادات|حسابي|اللغة|المظهر|تسجيل الدخول|إنشاء حساب|تسجيل الخروج|إرسال|اسأل ذكي عن أي شيء...|حفظ|إلغاء|حذف|إعادة التسمية|مرحباً بك في ذكي",

    "tr": "Yeni sohbet|Ara|Ayarlar|Hesabım|Dil|Görünüm|Giriş yap|Hesap oluştur|Çıkış yap|Gönder|ZAKI'ye istediğini sor...|Kaydet|İptal|Sil|Yeniden adlandır|ZAKI AI'ya hoş geldiniz",

    "de": "Neuer Chat|Suchen|Einstellungen|Mein Konto|Sprache|Darstellung|Anmelden|Konto erstellen|Abmelden|Senden|Frag ZAKI etwas...|Speichern|Abbrechen|Löschen|Umbenennen|Willkommen bei ZAKI AI",

    "fr": "Nouvelle discussion|Rechercher|Paramètres|Mon compte|Langue|Apparence|Connexion|Créer un compte|Déconnexion|Envoyer|Demandez à ZAKI...|Enregistrer|Annuler|Supprimer|Renommer|Bienvenue sur ZAKI AI",

    "es": "Nuevo chat|Buscar|Configuración|Mi cuenta|Idioma|Apariencia|Iniciar sesión|Crear cuenta|Cerrar sesión|Enviar|Pregúntale a ZAKI...|Guardar|Cancelar|Eliminar|Renombrar|Te damos la bienvenida a ZAKI AI",

    "it": "Nuova chat|Cerca|Impostazioni|Il mio account|Lingua|Aspetto|Accedi|Crea account|Esci|Invia|Chiedi qualsiasi cosa a ZAKI...|Salva|Annulla|Elimina|Rinomina|Ti diamo il benvenuto su ZAKI AI",

    "pt": "Nova conversa|Pesquisar|Configurações|Minha conta|Idioma|Aparência|Entrar|Criar conta|Sair|Enviar|Pergunte ao ZAKI...|Salvar|Cancelar|Excluir|Renomear|Boas-vindas ao ZAKI AI",

    "ru": "Новый чат|Поиск|Настройки|Мой аккаунт|Язык|Внешний вид|Войти|Создать аккаунт|Выйти|Отправить|Спросите ZAKI о чём угодно...|Сохранить|Отмена|Удалить|Переименовать|Добро пожаловать в ZAKI AI",

    "zh": "新建对话|搜索|设置|我的账户|语言|外观|登录|创建账户|退出登录|发送|向 ZAKI 提问...|保存|取消|删除|重命名|欢迎使用 ZAKI AI",

    "ja": "新しいチャット|検索|設定|マイアカウント|言語|外観|ログイン|アカウント作成|ログアウト|送信|ZAKI に何でも聞いてください...|保存|キャンセル|削除|名前を変更|ZAKI AI へようこそ",

    "ko": "새 채팅|검색|설정|내 계정|언어|화면 설정|로그인|계정 만들기|로그아웃|보내기|ZAKI에게 무엇이든 물어보세요...|저장|취소|삭제|이름 변경|ZAKI AI에 오신 것을 환영합니다",

    "hi": "नई चैट|खोजें|सेटिंग्स|मेरा खाता|भाषा|दिखावट|लॉग इन करें|खाता बनाएँ|लॉग आउट करें|भेजें|ZAKI से कुछ भी पूछें...|सहेजें|रद्द करें|हटाएँ|नाम बदलें|ZAKI AI में आपका स्वागत है",

    "ur": "نئی گفتگو|تلاش|ترتیبات|میرا اکاؤنٹ|زبان|ظاہری شکل|لاگ ان کریں|اکاؤنٹ بنائیں|لاگ آؤٹ کریں|بھیجیں|ZAKI سے کچھ بھی پوچھیں...|محفوظ کریں|منسوخ کریں|حذف کریں|نام تبدیل کریں|ZAKI AI میں خوش آمدید",

    "fa": "گفتگوی جدید|جستجو|تنظیمات|حساب من|زبان|ظاهر|ورود|ایجاد حساب|خروج از حساب|ارسال|هر چیزی از ZAKI بپرسید...|ذخیره|لغو|حذف|تغییر نام|به ZAKI AI خوش آمدید",
}


# ============================================================
# PART 2 — AI SPACES, SIDEBAR, TOOLS AND SETTINGS
# ============================================================

EXTRA_KEYS = """
ai_spaces general study coding writing creative research
language_coach recent_conversations pinned_conversations
archived_conversations online temporary tools thinking
profile personalization security data_controls privacy
light dark auto attach_file upload_image upload_pdf
web_search generate_image stop copy edit regenerate
read_aloud pin unpin archive unarchive export close
no_results backup_email delete_account response_language
website_language automatic log_out
""".split()

EXTRA_VALUES = {
    "en": (
        "AI Spaces|General|Study Studio|Coding|Writing|"
        "Creative Studio|Deep Research|Language Coach|"
        "Recent conversations|Pinned conversations|"
        "Archived conversations|Online|Temporary chat|"
        "Tools|Thinking...|Profile|Personalization|"
        "Security|Data controls|Privacy|Light|Dark|System|"
        "Attach file|Upload image|Upload PDF|Web search|"
        "Generate image|Stop|Copy|Edit|Regenerate|"
        "Read aloud|Pin|Unpin|Archive|Unarchive|Export|"
        "Close|No results found|Backup email|Delete account|"
        "AI response language|Website language|Automatic|Log out"
    ),

    "ar": (
        "مساحات الذكاء الاصطناعي|عام|استوديو الدراسة|البرمجة|"
        "الكتابة|استوديو الإبداع|البحث المتعمق|مدرب اللغات|"
        "المحادثات الأخيرة|المحادثات المثبتة|المحادثات المؤرشفة|"
        "متصل|محادثة مؤقتة|الأدوات|جارٍ التفكير...|"
        "الملف الشخصي|التخصيص|الأمان|إدارة البيانات|الخصوصية|"
        "فاتح|داكن|حسب النظام|إرفاق ملف|رفع صورة|رفع ملف PDF|"
        "البحث في الإنترنت|إنشاء صورة|إيقاف|نسخ|تعديل|"
        "إعادة إنشاء الرد|القراءة بصوت عالٍ|تثبيت|إلغاء التثبيت|"
        "أرشفة|إلغاء الأرشفة|تصدير|إغلاق|لا توجد نتائج|"
        "البريد الإلكتروني الاحتياطي|حذف الحساب|"
        "لغة رد الذكاء الاصطناعي|لغة الموقع|تلقائي|تسجيل الخروج"
    ),

    "tr": (
        "Yapay zekâ alanları|Genel|Çalışma stüdyosu|Kodlama|"
        "Yazma|Yaratıcılık stüdyosu|Derin araştırma|Dil koçu|"
        "Son sohbetler|Sabitlenen sohbetler|Arşivlenen sohbetler|"
        "Çevrimiçi|Geçici sohbet|Araçlar|Düşünüyor...|"
        "Profil|Kişiselleştirme|Güvenlik|Veri yönetimi|Gizlilik|"
        "Açık|Koyu|Sistem|Dosya ekle|Görsel yükle|PDF yükle|"
        "İnternette ara|Görsel oluştur|Durdur|Kopyala|Düzenle|"
        "Yeniden oluştur|Sesli oku|Sabitle|Sabitlemeyi kaldır|"
        "Arşivle|Arşivden çıkar|Dışa aktar|Kapat|"
        "Sonuç bulunamadı|Yedek e-posta|Hesabı sil|"
        "Yapay zekâ yanıt dili|Web sitesi dili|Otomatik|Çıkış yap"
    ),

    "de": (
        "KI-Bereiche|Allgemein|Lernstudio|Programmieren|"
        "Schreiben|Kreativstudio|Vertiefte Recherche|Sprachcoach|"
        "Letzte Unterhaltungen|Angeheftete Unterhaltungen|"
        "Archivierte Unterhaltungen|Online|Temporärer Chat|"
        "Werkzeuge|Denkt nach...|Profil|Personalisierung|"
        "Sicherheit|Datenverwaltung|Datenschutz|Hell|Dunkel|"
        "System|Datei anhängen|Bild hochladen|PDF hochladen|"
        "Websuche|Bild erstellen|Stoppen|Kopieren|Bearbeiten|"
        "Neu generieren|Vorlesen|Anheften|Lösen|Archivieren|"
        "Archivierung aufheben|Exportieren|Schließen|"
        "Keine Ergebnisse gefunden|Wiederherstellungs-E-Mail|"
        "Konto löschen|KI-Antwortsprache|Websitesprache|"
        "Automatisch|Abmelden"
    ),

    "fr": (
        "Espaces IA|Général|Studio d'étude|Programmation|"
        "Rédaction|Studio créatif|Recherche approfondie|"
        "Coach linguistique|Conversations récentes|"
        "Conversations épinglées|Conversations archivées|"
        "En ligne|Conversation temporaire|Outils|"
        "Réflexion en cours...|Profil|Personnalisation|"
        "Sécurité|Gestion des données|Confidentialité|"
        "Clair|Sombre|Système|Joindre un fichier|"
        "Importer une image|Importer un PDF|Recherche web|"
        "Générer une image|Arrêter|Copier|Modifier|Régénérer|"
        "Lire à voix haute|Épingler|Désépingler|Archiver|"
        "Désarchiver|Exporter|Fermer|Aucun résultat trouvé|"
        "E-mail de récupération|Supprimer le compte|"
        "Langue des réponses IA|Langue du site|"
        "Automatique|Se déconnecter"
    ),

    "es": (
        "Espacios de IA|General|Estudio de aprendizaje|"
        "Programación|Escritura|Estudio creativo|"
        "Investigación profunda|Tutor de idiomas|"
        "Conversaciones recientes|Conversaciones fijadas|"
        "Conversaciones archivadas|En línea|Chat temporal|"
        "Herramientas|Pensando...|Perfil|Personalización|"
        "Seguridad|Control de datos|Privacidad|Claro|Oscuro|"
        "Sistema|Adjuntar archivo|Subir imagen|Subir PDF|"
        "Buscar en internet|Generar imagen|Detener|Copiar|"
        "Editar|Regenerar|Leer en voz alta|Fijar|Desfijar|"
        "Archivar|Desarchivar|Exportar|Cerrar|"
        "No se encontraron resultados|Correo de recuperación|"
        "Eliminar cuenta|Idioma de respuesta de IA|"
        "Idioma del sitio web|Automático|Cerrar sesión"
    ),

    "it": (
        "Spazi IA|Generale|Studio di apprendimento|"
        "Programmazione|Scrittura|Studio creativo|"
        "Ricerca approfondita|Tutor linguistico|"
        "Conversazioni recenti|Conversazioni fissate|"
        "Conversazioni archiviate|Online|Chat temporanea|"
        "Strumenti|Sto pensando...|Profilo|Personalizzazione|"
        "Sicurezza|Gestione dei dati|Privacy|Chiaro|Scuro|"
        "Sistema|Allega file|Carica immagine|Carica PDF|"
        "Ricerca web|Genera immagine|Interrompi|Copia|"
        "Modifica|Rigenera|Leggi ad alta voce|Fissa|"
        "Rimuovi fissaggio|Archivia|Rimuovi dall'archivio|"
        "Esporta|Chiudi|Nessun risultato trovato|"
        "Email di recupero|Elimina account|"
        "Lingua delle risposte IA|Lingua del sito|Automatico|Esci"
    ),

    "pt": (
        "Espaços de IA|Geral|Estúdio de estudos|Programação|"
        "Escrita|Estúdio criativo|Pesquisa aprofundada|"
        "Tutor de idiomas|Conversas recentes|Conversas fixadas|"
        "Conversas arquivadas|Online|Conversa temporária|"
        "Ferramentas|Pensando...|Perfil|Personalização|"
        "Segurança|Controle de dados|Privacidade|Claro|Escuro|"
        "Sistema|Anexar arquivo|Enviar imagem|Enviar PDF|"
        "Pesquisa na web|Gerar imagem|Parar|Copiar|Editar|"
        "Gerar novamente|Ler em voz alta|Fixar|Desafixar|"
        "Arquivar|Desarquivar|Exportar|Fechar|"
        "Nenhum resultado encontrado|E-mail de recuperação|"
        "Excluir conta|Idioma das respostas da IA|"
        "Idioma do site|Automático|Sair"
    ),

    "ru": (
        "Пространства ИИ|Общее|Учебная студия|Программирование|"
        "Написание текстов|Творческая студия|Глубокое исследование|"
        "Языковой помощник|Недавние разговоры|"
        "Закреплённые разговоры|Архивные разговоры|"
        "В сети|Временный чат|Инструменты|Думаю...|"
        "Профиль|Персонализация|Безопасность|Управление данными|"
        "Конфиденциальность|Светлая|Тёмная|Системная|"
        "Прикрепить файл|Загрузить изображение|Загрузить PDF|"
        "Поиск в интернете|Создать изображение|Остановить|"
        "Копировать|Редактировать|Создать заново|Читать вслух|"
        "Закрепить|Открепить|Архивировать|Разархивировать|"
        "Экспорт|Закрыть|Результаты не найдены|Резервная почта|"
        "Удалить аккаунт|Язык ответов ИИ|Язык сайта|"
        "Автоматически|Выйти"
    ),

    "zh": (
        "AI 空间|通用|学习工作室|编程|写作|创意工作室|"
        "深度研究|语言教练|最近对话|置顶对话|已归档对话|"
        "在线|临时对话|工具|正在思考...|个人资料|个性化|"
        "安全|数据管理|隐私|浅色|深色|跟随系统|添加附件|"
        "上传图片|上传 PDF|网络搜索|生成图片|停止|复制|"
        "编辑|重新生成|朗读|置顶|取消置顶|归档|取消归档|"
        "导出|关闭|未找到结果|备用电子邮箱|删除账户|"
        "AI 回复语言|网站语言|自动|退出登录"
    ),

    "ja": (
        "AI スペース|一般|学習スタジオ|プログラミング|"
        "文章作成|クリエイティブスタジオ|詳細リサーチ|"
        "語学コーチ|最近の会話|固定された会話|"
        "アーカイブ済みの会話|オンライン|一時チャット|"
        "ツール|考えています...|プロフィール|"
        "パーソナライズ|セキュリティ|データ管理|"
        "プライバシー|ライト|ダーク|システム|"
        "ファイルを添付|画像をアップロード|PDFをアップロード|"
        "ウェブ検索|画像を生成|停止|コピー|編集|再生成|"
        "読み上げ|固定|固定を解除|アーカイブ|"
        "アーカイブを解除|エクスポート|閉じる|"
        "結果が見つかりません|予備のメールアドレス|"
        "アカウントを削除|AI の応答言語|"
        "ウェブサイトの言語|自動|ログアウト"
    ),

    "ko": (
        "AI 공간|일반|학습 스튜디오|코딩|글쓰기|창작 스튜디오|"
        "심층 조사|언어 코치|최근 대화|고정된 대화|보관된 대화|"
        "온라인|임시 채팅|도구|생각하는 중...|프로필|개인화|"
        "보안|데이터 관리|개인정보 보호|라이트|다크|시스템|"
        "파일 첨부|이미지 업로드|PDF 업로드|웹 검색|이미지 생성|"
        "중지|복사|편집|다시 생성|소리 내어 읽기|고정|"
        "고정 해제|보관|보관 해제|내보내기|닫기|검색 결과 없음|"
        "복구 이메일|계정 삭제|AI 응답 언어|웹사이트 언어|"
        "자동|로그아웃"
    ),

    "hi": (
        "AI कार्यक्षेत्र|सामान्य|अध्ययन स्टूडियो|कोडिंग|लेखन|"
        "रचनात्मक स्टूडियो|गहन शोध|भाषा प्रशिक्षक|हाल की बातचीत|"
        "पिन की गई बातचीत|संग्रहीत बातचीत|ऑनलाइन|अस्थायी चैट|"
        "उपकरण|सोच रहा है...|प्रोफ़ाइल|वैयक्तिकरण|सुरक्षा|"
        "डेटा नियंत्रण|गोपनीयता|हल्का|गहरा|सिस्टम|"
        "फ़ाइल संलग्न करें|चित्र अपलोड करें|PDF अपलोड करें|"
        "वेब खोज|चित्र बनाएँ|रोकें|कॉपी करें|संपादित करें|"
        "दोबारा बनाएँ|ज़ोर से पढ़ें|पिन करें|पिन हटाएँ|"
        "संग्रहित करें|संग्रह से हटाएँ|निर्यात करें|बंद करें|"
        "कोई परिणाम नहीं मिला|बैकअप ईमेल|खाता हटाएँ|"
        "AI उत्तर की भाषा|वेबसाइट की भाषा|स्वचालित|लॉग आउट करें"
    ),

    "ur": (
        "مصنوعی ذہانت کے شعبے|عمومی|مطالعہ اسٹوڈیو|کوڈنگ|"
        "تحریر|تخلیقی اسٹوڈیو|گہری تحقیق|زبان کا استاد|"
        "حالیہ گفتگو|پن کی گئی گفتگو|محفوظ شدہ گفتگو|"
        "آن لائن|عارضی گفتگو|اوزار|سوچ رہا ہے...|پروفائل|"
        "ذاتی ترتیبات|سیکیورٹی|ڈیٹا کا انتظام|رازداری|"
        "روشن|تاریک|سسٹم|فائل منسلک کریں|تصویر اپ لوڈ کریں|"
        "PDF اپ لوڈ کریں|ویب تلاش|تصویر بنائیں|روکیں|"
        "کاپی کریں|ترمیم کریں|دوبارہ بنائیں|بلند آواز میں پڑھیں|"
        "پن کریں|پن ہٹائیں|آرکائیو کریں|آرکائیو سے نکالیں|"
        "برآمد کریں|بند کریں|کوئی نتیجہ نہیں ملا|متبادل ای میل|"
        "اکاؤنٹ حذف کریں|AI جواب کی زبان|ویب سائٹ کی زبان|"
        "خودکار|لاگ آؤٹ کریں"
    ),

    "fa": (
        "فضاهای هوش مصنوعی|عمومی|استودیوی مطالعه|"
        "برنامه‌نویسی|نویسندگی|استودیوی خلاقیت|پژوهش عمیق|"
        "مربی زبان|گفتگوهای اخیر|گفتگوهای سنجاق‌شده|"
        "گفتگوهای بایگانی‌شده|آنلاین|گفتگوی موقت|ابزارها|"
        "در حال فکر کردن...|نمایه|شخصی‌سازی|امنیت|"
        "مدیریت داده‌ها|حریم خصوصی|روشن|تیره|سیستم|"
        "پیوست فایل|بارگذاری تصویر|بارگذاری PDF|جستجوی وب|"
        "ایجاد تصویر|توقف|کپی|ویرایش|تولید مجدد|"
        "خواندن با صدای بلند|سنجاق کردن|برداشتن سنجاق|"
        "بایگانی|خروج از بایگانی|خروجی گرفتن|بستن|"
        "نتیجه‌ای یافت نشد|ایمیل پشتیبان|حذف حساب|"
        "زبان پاسخ هوش مصنوعی|زبان وب‌سایت|خودکار|خروج از حساب"
    ),
}


# ============================================================
# PART 3 — WELCOME AND AUTHENTICATION
# ============================================================

AUTH_KEYS = """
brand_name welcome_title welcome_subtitle intelligent
multilingual private email password confirm_password
forgot_password forgot_email remember_me continue back
already_have_account dont_have_account verify_email
verification_code code_sent resend_code verify reset_password
new_password display_name onboarding_title onboarding_subtitle
get_started privacy_policy agree_privacy show_password
hide_password
""".split()

AUTH_VALUES = {
    "en": (
        "ZAKI AI|Intelligence, designed around you.|"
        "Your personal AI assistant for learning, creating and exploring.|"
        "Intelligent|Multilingual|Private|Email address|Password|"
        "Confirm password|Forgot password?|Forgot email?|"
        "Remember me|Continue|Back|Already have an account?|"
        "Don't have an account?|Verify your email|Verification code|"
        "We sent a verification code to your email.|Resend code|"
        "Verify|Reset password|New password|Display name|"
        "What would you like ZAKI to call you?|"
        "Personalize your experience with ZAKI AI.|Get started|"
        "Privacy policy|I agree to the privacy policy.|"
        "Show password|Hide password"
    ),

    "ar": (
        "ذكي|ذكاء صُمم خصيصاً لك.|"
        "مساعدك الشخصي للتعلم والإبداع والاستكشاف.|"
        "ذكي|متعدد اللغات|خصوصية|البريد الإلكتروني|كلمة المرور|"
        "تأكيد كلمة المرور|نسيت كلمة المرور؟|نسيت البريد الإلكتروني؟|"
        "تذكرني|متابعة|رجوع|هل لديك حساب بالفعل؟|ليس لديك حساب؟|"
        "تحقق من بريدك الإلكتروني|رمز التحقق|"
        "أرسلنا رمز التحقق إلى بريدك الإلكتروني.|إعادة إرسال الرمز|"
        "تحقق|إعادة تعيين كلمة المرور|كلمة المرور الجديدة|اسم العرض|"
        "بماذا تريد أن يناديك ذكي؟|خصص تجربتك مع ذكي.|"
        "ابدأ الآن|سياسة الخصوصية|أوافق على سياسة الخصوصية.|"
        "إظهار كلمة المرور|إخفاء كلمة المرور"
    ),

    "tr": (
        "ZAKI AI|Sizin için tasarlanmış zekâ.|"
        "Öğrenmek, üretmek ve keşfetmek için kişisel yapay zekâ asistanınız.|"
        "Akıllı|Çok dilli|Gizlilik|E-posta adresi|Şifre|"
        "Şifreyi onayla|Şifrenizi mi unuttunuz?|E-postanızı mı unuttunuz?|"
        "Beni hatırla|Devam et|Geri|Zaten hesabınız var mı?|"
        "Hesabınız yok mu?|E-postanızı doğrulayın|Doğrulama kodu|"
        "E-postanıza bir doğrulama kodu gönderdik.|Kodu tekrar gönder|"
        "Doğrula|Şifreyi sıfırla|Yeni şifre|Görünen ad|"
        "ZAKI size nasıl hitap etsin?|ZAKI AI deneyiminizi kişiselleştirin.|"
        "Başlayın|Gizlilik politikası|Gizlilik politikasını kabul ediyorum.|"
        "Şifreyi göster|Şifreyi gizle"
    ),

    "de": (
        "ZAKI AI|Intelligenz, für Sie entwickelt.|"
        "Ihr persönlicher KI-Assistent zum Lernen, Gestalten und Entdecken.|"
        "Intelligent|Mehrsprachig|Privat|E-Mail-Adresse|Passwort|"
        "Passwort bestätigen|Passwort vergessen?|E-Mail vergessen?|"
        "Angemeldet bleiben|Weiter|Zurück|Bereits ein Konto?|"
        "Noch kein Konto?|E-Mail bestätigen|Bestätigungscode|"
        "Wir haben Ihnen einen Bestätigungscode gesendet.|"
        "Code erneut senden|Bestätigen|Passwort zurücksetzen|"
        "Neues Passwort|Anzeigename|Wie soll ZAKI Sie nennen?|"
        "Personalisieren Sie Ihr Erlebnis mit ZAKI AI.|Loslegen|"
        "Datenschutzerklärung|Ich akzeptiere die Datenschutzerklärung.|"
        "Passwort anzeigen|Passwort ausblenden"
    ),

    "fr": (
        "ZAKI AI|Une intelligence conçue pour vous.|"
        "Votre assistant IA personnel pour apprendre, créer et explorer.|"
        "Intelligent|Multilingue|Confidentiel|Adresse e-mail|Mot de passe|"
        "Confirmer le mot de passe|Mot de passe oublié ?|"
        "Adresse e-mail oubliée ?|Se souvenir de moi|Continuer|Retour|"
        "Vous avez déjà un compte ?|Vous n'avez pas de compte ?|"
        "Vérifiez votre adresse e-mail|Code de vérification|"
        "Nous avons envoyé un code de vérification à votre adresse e-mail.|"
        "Renvoyer le code|Vérifier|Réinitialiser le mot de passe|"
        "Nouveau mot de passe|Nom affiché|"
        "Comment souhaitez-vous que ZAKI vous appelle ?|"
        "Personnalisez votre expérience avec ZAKI AI.|Commencer|"
        "Politique de confidentialité|J'accepte la politique de confidentialité.|"
        "Afficher le mot de passe|Masquer le mot de passe"
    ),

    "es": (
        "ZAKI AI|Inteligencia diseñada para ti.|"
        "Tu asistente personal de IA para aprender, crear y explorar.|"
        "Inteligente|Multilingüe|Privado|Correo electrónico|Contraseña|"
        "Confirmar contraseña|¿Olvidaste tu contraseña?|"
        "¿Olvidaste tu correo electrónico?|Recordarme|Continuar|Volver|"
        "¿Ya tienes una cuenta?|¿No tienes una cuenta?|"
        "Verifica tu correo electrónico|Código de verificación|"
        "Enviamos un código de verificación a tu correo electrónico.|"
        "Reenviar código|Verificar|Restablecer contraseña|"
        "Nueva contraseña|Nombre visible|¿Cómo quieres que ZAKI te llame?|"
        "Personaliza tu experiencia con ZAKI AI.|Empezar|"
        "Política de privacidad|Acepto la política de privacidad.|"
        "Mostrar contraseña|Ocultar contraseña"
    ),

    "it": (
        "ZAKI AI|Intelligenza progettata per te.|"
        "Il tuo assistente IA personale per imparare, creare ed esplorare.|"
        "Intelligente|Multilingue|Riservato|Indirizzo email|Password|"
        "Conferma password|Password dimenticata?|Email dimenticata?|"
        "Ricordami|Continua|Indietro|Hai già un account?|"
        "Non hai un account?|Verifica la tua email|Codice di verifica|"
        "Abbiamo inviato un codice di verifica alla tua email.|"
        "Invia nuovamente il codice|Verifica|Reimposta password|"
        "Nuova password|Nome visualizzato|Come vuoi che ZAKI ti chiami?|"
        "Personalizza la tua esperienza con ZAKI AI.|Inizia|"
        "Informativa sulla privacy|Accetto l'informativa sulla privacy.|"
        "Mostra password|Nascondi password"
    ),

    "pt": (
        "ZAKI AI|Inteligência criada para você.|"
        "Seu assistente pessoal de IA para aprender, criar e explorar.|"
        "Inteligente|Multilíngue|Privado|Endereço de e-mail|Senha|"
        "Confirmar senha|Esqueceu a senha?|Esqueceu o e-mail?|"
        "Lembrar de mim|Continuar|Voltar|Já tem uma conta?|"
        "Não tem uma conta?|Verifique seu e-mail|Código de verificação|"
        "Enviamos um código de verificação para seu e-mail.|"
        "Reenviar código|Verificar|Redefinir senha|Nova senha|"
        "Nome de exibição|Como você gostaria que ZAKI chamasse você?|"
        "Personalize sua experiência com ZAKI AI.|Começar|"
        "Política de privacidade|Aceito a política de privacidade.|"
        "Mostrar senha|Ocultar senha"
    ),

    "ru": (
        "ZAKI AI|Интеллект, созданный для вас.|"
        "Ваш персональный ИИ-помощник для обучения, творчества и открытий.|"
        "Интеллектуальный|Многоязычный|Конфиденциальный|"
        "Электронная почта|Пароль|Подтвердите пароль|"
        "Забыли пароль?|Забыли электронную почту?|Запомнить меня|"
        "Продолжить|Назад|Уже есть аккаунт?|Нет аккаунта?|"
        "Подтвердите электронную почту|Код подтверждения|"
        "Мы отправили код подтверждения на вашу почту.|"
        "Отправить код повторно|Подтвердить|Сбросить пароль|"
        "Новый пароль|Отображаемое имя|Как ZAKI должен к вам обращаться?|"
        "Настройте ZAKI AI под себя.|Начать|Политика конфиденциальности|"
        "Я принимаю политику конфиденциальности.|"
        "Показать пароль|Скрыть пароль"
    ),

    "zh": (
        "ZAKI AI|为你而设计的智能。|"
        "你的专属 AI 助手，助你学习、创作和探索。|"
        "智能|多语言|隐私保护|电子邮箱|密码|确认密码|"
        "忘记密码？|忘记邮箱？|记住我|继续|返回|"
        "已有账户？|还没有账户？|验证你的邮箱|验证码|"
        "我们已向你的邮箱发送验证码。|重新发送验证码|"
        "验证|重置密码|新密码|显示名称|你希望 ZAKI 如何称呼你？|"
        "打造你的专属 ZAKI AI 体验。|开始使用|隐私政策|"
        "我同意隐私政策。|显示密码|隐藏密码"
    ),

    "ja": (
        "ZAKI AI|あなたのために設計された知性。|"
        "学び、創造し、探求するためのパーソナル AI アシスタント。|"
        "スマート|多言語対応|プライバシー|メールアドレス|"
        "パスワード|パスワードの確認|パスワードをお忘れですか？|"
        "メールアドレスをお忘れですか？|ログイン情報を保存|"
        "続ける|戻る|すでにアカウントをお持ちですか？|"
        "アカウントをお持ちではありませんか？|"
        "メールアドレスを確認|認証コード|"
        "メールアドレスに認証コードを送信しました。|"
        "コードを再送信|確認する|パスワードをリセット|"
        "新しいパスワード|表示名|ZAKI に何と呼んでほしいですか？|"
        "ZAKI AI をあなた好みに設定しましょう。|始める|"
        "プライバシーポリシー|プライバシーポリシーに同意します。|"
        "パスワードを表示|パスワードを非表示"
    ),

    "ko": (
        "ZAKI AI|당신을 위해 설계된 지능.|"
        "학습, 창작, 탐구를 위한 개인 AI 도우미.|"
        "지능형|다국어 지원|개인정보 보호|이메일 주소|"
        "비밀번호|비밀번호 확인|비밀번호를 잊으셨나요?|"
        "이메일을 잊으셨나요?|로그인 정보 기억하기|계속|뒤로|"
        "이미 계정이 있으신가요?|계정이 없으신가요?|"
        "이메일 인증|인증 코드|이메일로 인증 코드를 보냈습니다.|"
        "코드 다시 보내기|인증|비밀번호 재설정|새 비밀번호|"
        "표시 이름|ZAKI가 어떻게 불러 드릴까요?|"
        "나만의 ZAKI AI 환경을 설정하세요.|시작하기|"
        "개인정보 처리방침|개인정보 처리방침에 동의합니다.|"
        "비밀번호 표시|비밀번호 숨기기"
    ),

    "hi": (
        "ZAKI AI|आपके लिए बनाई गई बुद्धिमत्ता।|"
        "सीखने, बनाने और खोजने के लिए आपका निजी AI सहायक।|"
        "बुद्धिमान|बहुभाषी|निजी|ईमेल पता|पासवर्ड|"
        "पासवर्ड की पुष्टि करें|पासवर्ड भूल गए?|ईमेल भूल गए?|"
        "मुझे याद रखें|जारी रखें|वापस|पहले से खाता है?|"
        "खाता नहीं है?|अपना ईमेल सत्यापित करें|सत्यापन कोड|"
        "हमने आपके ईमेल पर सत्यापन कोड भेजा है।|कोड फिर भेजें|"
        "सत्यापित करें|पासवर्ड रीसेट करें|नया पासवर्ड|प्रदर्शित नाम|"
        "आप चाहते हैं कि ZAKI आपको क्या बुलाए?|"
        "ZAKI AI के अनुभव को अपने अनुसार बनाएँ।|शुरू करें|"
        "गोपनीयता नीति|मैं गोपनीयता नीति से सहमत हूँ।|"
        "पासवर्ड दिखाएँ|पासवर्ड छिपाएँ"
    ),

    "ur": (
        "ZAKI AI|آپ کے لیے تیار کردہ ذہانت۔|"
        "سیکھنے، تخلیق کرنے اور دریافت کرنے کے لیے آپ کا ذاتی AI معاون۔|"
        "ذہین|کثیر لسانی|نجی|ای میل ایڈریس|پاس ورڈ|"
        "پاس ورڈ کی تصدیق|پاس ورڈ بھول گئے؟|ای میل بھول گئے؟|"
        "مجھے یاد رکھیں|جاری رکھیں|واپس|پہلے سے اکاؤنٹ ہے؟|"
        "اکاؤنٹ نہیں ہے؟|اپنی ای میل کی تصدیق کریں|تصدیقی کوڈ|"
        "ہم نے آپ کی ای میل پر تصدیقی کوڈ بھیجا ہے۔|"
        "کوڈ دوبارہ بھیجیں|تصدیق کریں|پاس ورڈ دوبارہ ترتیب دیں|"
        "نیا پاس ورڈ|ظاہری نام|آپ چاہتے ہیں کہ ZAKI آپ کو کیا کہہ کر پکارے؟|"
        "ZAKI AI کے تجربے کو اپنی پسند کے مطابق بنائیں۔|شروع کریں|"
        "رازداری کی پالیسی|میں رازداری کی پالیسی سے متفق ہوں۔|"
        "پاس ورڈ دکھائیں|پاس ورڈ چھپائیں"
    ),

    "fa": (
        "ZAKI AI|هوشی که برای شما طراحی شده است.|"
        "دستیار شخصی هوش مصنوعی شما برای یادگیری، خلاقیت و کشف.|"
        "هوشمند|چندزبانه|خصوصی|آدرس ایمیل|رمز عبور|"
        "تأیید رمز عبور|رمز عبور را فراموش کرده‌اید؟|"
        "ایمیل را فراموش کرده‌اید؟|مرا به خاطر بسپار|ادامه|بازگشت|"
        "از قبل حساب دارید؟|حساب ندارید؟|ایمیل خود را تأیید کنید|"
        "کد تأیید|یک کد تأیید به ایمیل شما ارسال کردیم.|"
        "ارسال مجدد کد|تأیید|بازنشانی رمز عبور|رمز عبور جدید|"
        "نام نمایشی|دوست دارید ZAKI شما را چه صدا کند؟|"
        "تجربه خود را با ZAKI AI شخصی‌سازی کنید.|شروع کنید|"
        "سیاست حریم خصوصی|با سیاست حریم خصوصی موافقم.|"
        "نمایش رمز عبور|پنهان کردن رمز عبور"
    ),
}


# ============================================================
# PART 4 — NOTIFICATIONS, ERRORS AND CONFIRMATIONS
# ============================================================

STATUS_KEYS = """
loading saved copied success error try_again
network_error invalid_email invalid_password
passwords_not_match invalid_code expired_code
required_field daily_limit file_too_large
unsupported_file response_stopped
delete_confirmation account_delete_confirmation
settings_saved chat_deleted chat_renamed
chat_archived chat_pinned
""".split()

STATUS_VALUES = {
    "en": (
        "Loading...|Saved|Copied|Success|Something went wrong|"
        "Try again|Connection error|Invalid email address|"
        "Invalid password|Passwords do not match|"
        "Invalid verification code|Verification code expired|"
        "This field is required|Daily limit reached|File is too large|"
        "Unsupported file type|Response stopped|"
        "Delete this conversation?|Permanently delete your account?|"
        "Settings saved|Conversation deleted|Conversation renamed|"
        "Conversation archived|Conversation pinned"
    ),

    "ar": (
        "جارٍ التحميل...|تم الحفظ|تم النسخ|تم بنجاح|حدث خطأ|"
        "حاول مرة أخرى|خطأ في الاتصال|البريد الإلكتروني غير صالح|"
        "كلمة المرور غير صحيحة|كلمتا المرور غير متطابقتين|"
        "رمز التحقق غير صحيح|انتهت صلاحية رمز التحقق|"
        "هذا الحقل مطلوب|تم بلوغ الحد اليومي|حجم الملف كبير جداً|"
        "نوع الملف غير مدعوم|تم إيقاف الرد|"
        "هل تريد حذف هذه المحادثة؟|هل تريد حذف حسابك نهائياً؟|"
        "تم حفظ الإعدادات|تم حذف المحادثة|تم تغيير اسم المحادثة|"
        "تمت أرشفة المحادثة|تم تثبيت المحادثة"
    ),

    "tr": (
        "Yükleniyor...|Kaydedildi|Kopyalandı|Başarılı|Bir hata oluştu|"
        "Tekrar deneyin|Bağlantı hatası|Geçersiz e-posta adresi|"
        "Geçersiz şifre|Şifreler eşleşmiyor|Geçersiz doğrulama kodu|"
        "Doğrulama kodunun süresi doldu|Bu alan zorunludur|"
        "Günlük sınıra ulaşıldı|Dosya çok büyük|"
        "Desteklenmeyen dosya türü|Yanıt durduruldu|"
        "Bu sohbet silinsin mi?|Hesabınız kalıcı olarak silinsin mi?|"
        "Ayarlar kaydedildi|Sohbet silindi|Sohbet yeniden adlandırıldı|"
        "Sohbet arşivlendi|Sohbet sabitlendi"
    ),

    "de": (
        "Wird geladen...|Gespeichert|Kopiert|Erfolgreich|"
        "Ein Fehler ist aufgetreten|Erneut versuchen|Verbindungsfehler|"
        "Ungültige E-Mail-Adresse|Ungültiges Passwort|"
        "Passwörter stimmen nicht überein|Ungültiger Bestätigungscode|"
        "Bestätigungscode abgelaufen|Dieses Feld ist erforderlich|"
        "Tageslimit erreicht|Datei ist zu groß|"
        "Nicht unterstützter Dateityp|Antwort gestoppt|"
        "Diese Unterhaltung löschen?|Konto dauerhaft löschen?|"
        "Einstellungen gespeichert|Unterhaltung gelöscht|"
        "Unterhaltung umbenannt|Unterhaltung archiviert|"
        "Unterhaltung angeheftet"
    ),

    "fr": (
        "Chargement...|Enregistré|Copié|Réussi|Une erreur est survenue|"
        "Réessayer|Erreur de connexion|Adresse e-mail invalide|"
        "Mot de passe invalide|Les mots de passe ne correspondent pas|"
        "Code de vérification invalide|Code de vérification expiré|"
        "Ce champ est obligatoire|Limite quotidienne atteinte|"
        "Fichier trop volumineux|Type de fichier non pris en charge|"
        "Réponse interrompue|Supprimer cette conversation ?|"
        "Supprimer définitivement votre compte ?|"
        "Paramètres enregistrés|Conversation supprimée|"
        "Conversation renommée|Conversation archivée|Conversation épinglée"
    ),

    "es": (
        "Cargando...|Guardado|Copiado|Éxito|Algo salió mal|"
        "Intentar de nuevo|Error de conexión|Correo electrónico no válido|"
        "Contraseña no válida|Las contraseñas no coinciden|"
        "Código de verificación no válido|Código de verificación caducado|"
        "Este campo es obligatorio|Límite diario alcanzado|"
        "El archivo es demasiado grande|Tipo de archivo no compatible|"
        "Respuesta detenida|¿Eliminar esta conversación?|"
        "¿Eliminar tu cuenta permanentemente?|"
        "Configuración guardada|Conversación eliminada|"
        "Conversación renombrada|Conversación archivada|Conversación fijada"
    ),

    "it": (
        "Caricamento...|Salvato|Copiato|Operazione riuscita|"
        "Si è verificato un errore|Riprova|Errore di connessione|"
        "Indirizzo email non valido|Password non valida|"
        "Le password non coincidono|Codice di verifica non valido|"
        "Codice di verifica scaduto|Questo campo è obbligatorio|"
        "Limite giornaliero raggiunto|File troppo grande|"
        "Tipo di file non supportato|Risposta interrotta|"
        "Eliminare questa conversazione?|Eliminare definitivamente l'account?|"
        "Impostazioni salvate|Conversazione eliminata|"
        "Conversazione rinominata|Conversazione archiviata|Conversazione fissata"
    ),

    "pt": (
        "Carregando...|Salvo|Copiado|Sucesso|Algo deu errado|"
        "Tente novamente|Erro de conexão|Endereço de e-mail inválido|"
        "Senha inválida|As senhas não coincidem|"
        "Código de verificação inválido|Código de verificação expirado|"
        "Este campo é obrigatório|Limite diário atingido|"
        "Arquivo muito grande|Tipo de arquivo não suportado|"
        "Resposta interrompida|Excluir esta conversa?|"
        "Excluir permanentemente sua conta?|Configurações salvas|"
        "Conversa excluída|Conversa renomeada|"
        "Conversa arquivada|Conversa fixada"
    ),

    "ru": (
        "Загрузка...|Сохранено|Скопировано|Успешно|Произошла ошибка|"
        "Попробовать снова|Ошибка подключения|Неверный адрес почты|"
        "Неверный пароль|Пароли не совпадают|Неверный код подтверждения|"
        "Срок действия кода истёк|Обязательное поле|"
        "Достигнут дневной лимит|Файл слишком большой|"
        "Неподдерживаемый тип файла|Ответ остановлен|"
        "Удалить этот разговор?|Удалить аккаунт навсегда?|"
        "Настройки сохранены|Разговор удалён|Разговор переименован|"
        "Разговор архивирован|Разговор закреплён"
    ),

    "zh": (
        "正在加载...|已保存|已复制|成功|发生错误|重试|"
        "连接错误|电子邮箱无效|密码无效|两次密码不一致|"
        "验证码无效|验证码已过期|此项为必填项|"
        "已达到每日限额|文件过大|不支持的文件类型|"
        "回复已停止|删除此对话？|永久删除账户？|"
        "设置已保存|对话已删除|对话已重命名|对话已归档|对话已置顶"
    ),

    "ja": (
        "読み込み中...|保存しました|コピーしました|成功|"
        "エラーが発生しました|再試行|接続エラー|"
        "無効なメールアドレス|無効なパスワード|"
        "パスワードが一致しません|無効な認証コード|"
        "認証コードの有効期限が切れました|必須項目です|"
        "1日の上限に達しました|ファイルが大きすぎます|"
        "対応していないファイル形式|応答を停止しました|"
        "この会話を削除しますか？|アカウントを完全に削除しますか？|"
        "設定を保存しました|会話を削除しました|"
        "会話の名前を変更しました|会話をアーカイブしました|"
        "会話を固定しました"
    ),

    "ko": (
        "불러오는 중...|저장됨|복사됨|성공|오류가 발생했습니다|"
        "다시 시도|연결 오류|잘못된 이메일 주소|잘못된 비밀번호|"
        "비밀번호가 일치하지 않습니다|잘못된 인증 코드|"
        "인증 코드가 만료되었습니다|필수 입력 항목입니다|"
        "일일 한도에 도달했습니다|파일이 너무 큽니다|"
        "지원하지 않는 파일 형식|응답이 중지되었습니다|"
        "이 대화를 삭제하시겠습니까?|계정을 영구 삭제하시겠습니까?|"
        "설정이 저장되었습니다|대화가 삭제되었습니다|"
        "대화 이름이 변경되었습니다|대화가 보관되었습니다|"
        "대화가 고정되었습니다"
    ),

    "hi": (
        "लोड हो रहा है...|सहेजा गया|कॉपी किया गया|सफल|"
        "कुछ गलत हुआ|फिर कोशिश करें|कनेक्शन त्रुटि|"
        "अमान्य ईमेल पता|अमान्य पासवर्ड|पासवर्ड मेल नहीं खाते|"
        "अमान्य सत्यापन कोड|सत्यापन कोड की अवधि समाप्त|"
        "यह फ़ील्ड आवश्यक है|दैनिक सीमा पूरी हो गई|"
        "फ़ाइल बहुत बड़ी है|असमर्थित फ़ाइल प्रकार|उत्तर रोक दिया गया|"
        "यह बातचीत हटाएँ?|अपना खाता स्थायी रूप से हटाएँ?|"
        "सेटिंग्स सहेजी गईं|बातचीत हटाई गई|बातचीत का नाम बदला गया|"
        "बातचीत संग्रहीत की गई|बातचीत पिन की गई"
    ),

    "ur": (
        "لوڈ ہو رہا ہے...|محفوظ ہو گیا|کاپی ہو گیا|کامیاب|"
        "کچھ غلط ہو گیا|دوبارہ کوشش کریں|کنکشن کی خرابی|"
        "غلط ای میل ایڈریس|غلط پاس ورڈ|پاس ورڈ مماثل نہیں ہیں|"
        "غلط تصدیقی کوڈ|تصدیقی کوڈ کی مدت ختم ہو گئی|"
        "یہ خانہ ضروری ہے|روزانہ کی حد پوری ہو گئی|"
        "فائل بہت بڑی ہے|غیر معاون فائل کی قسم|جواب روک دیا گیا|"
        "یہ گفتگو حذف کریں؟|اپنا اکاؤنٹ مستقل طور پر حذف کریں؟|"
        "ترتیبات محفوظ ہو گئیں|گفتگو حذف ہو گئی|"
        "گفتگو کا نام تبدیل ہو گیا|گفتگو آرکائیو ہو گئی|گفتگو پن ہو گئی"
    ),

    "fa": (
        "در حال بارگذاری...|ذخیره شد|کپی شد|موفق|خطایی رخ داد|"
        "دوباره تلاش کنید|خطای اتصال|آدرس ایمیل نامعتبر|"
        "رمز عبور نامعتبر|رمزهای عبور یکسان نیستند|"
        "کد تأیید نامعتبر|کد تأیید منقضی شده است|"
        "این فیلد الزامی است|به محدودیت روزانه رسیده‌اید|"
        "فایل بیش از حد بزرگ است|نوع فایل پشتیبانی نمی‌شود|"
        "پاسخ متوقف شد|این گفتگو حذف شود؟|حساب برای همیشه حذف شود؟|"
        "تنظیمات ذخیره شد|گفتگو حذف شد|نام گفتگو تغییر کرد|"
        "گفتگو بایگانی شد|گفتگو سنجاق شد"
    ),
}


# ============================================================
# PART 5 — GREETINGS, PROMPTS AND CHAT EXPERIENCE
# ============================================================

CHAT_KEYS = """
welcome_greeting good_morning good_afternoon good_evening
how_can_i_help chat_subtitle explain_topic write_something
help_with_code brainstorm_ideas research_topic
practice_language explain_more give_example summarize_answer
no_conversations temporary_notice disclaimer
listening memory_enabled export_text export_pdf
""".split()

CHAT_VALUES = {
    "en": (
        "Hello|Good morning|Good afternoon|Good evening|"
        "How can I help you today?|Ask, learn, create and explore.|"
        "Explain a topic|Write something|Help me with code|"
        "Brainstorm ideas|Research a topic|Practice a language|"
        "Explain in more detail|Give an example|Summarize the answer|"
        "No conversations yet|This conversation will not appear in your history.|"
        "ZAKI AI can make mistakes. Verify important information.|"
        "Listening...|Memory enabled|Export as text|Export as PDF"
    ),

    "ar": (
        "مرحباً|صباح الخير|طاب نهارك|مساء الخير|"
        "كيف يمكنني مساعدتك اليوم؟|اسأل وتعلم وأبدع واستكشف.|"
        "اشرح موضوعاً|اكتب شيئاً|ساعدني في البرمجة|"
        "اقترح أفكاراً|ابحث عن موضوع|تدرب على لغة|"
        "اشرح بمزيد من التفصيل|أعطني مثالاً|لخص الإجابة|"
        "لا توجد محادثات بعد|لن تظهر هذه المحادثة في سجل محادثاتك.|"
        "قد يخطئ ذكي. تحقق من المعلومات المهمة.|"
        "جارٍ الاستماع...|الذاكرة مفعلة|تصدير كنص|تصدير بصيغة PDF"
    ),

    "tr": (
        "Merhaba|Günaydın|İyi günler|İyi akşamlar|"
        "Bugün size nasıl yardımcı olabilirim?|Sorun, öğrenin, üretin ve keşfedin.|"
        "Bir konuyu açıkla|Bir şey yaz|Kodlamada yardımcı ol|"
        "Fikir üret|Bir konuyu araştır|Dil pratiği yap|"
        "Daha ayrıntılı açıkla|Bir örnek ver|Yanıtı özetle|"
        "Henüz sohbet yok|Bu sohbet geçmişinizde görünmeyecek.|"
        "ZAKI AI hata yapabilir. Önemli bilgileri doğrulayın.|"
        "Dinleniyor...|Bellek etkin|Metin olarak dışa aktar|PDF olarak dışa aktar"
    ),

    "de": (
        "Hallo|Guten Morgen|Guten Tag|Guten Abend|"
        "Wie kann ich Ihnen heute helfen?|Fragen, lernen, gestalten und entdecken.|"
        "Ein Thema erklären|Etwas schreiben|Beim Programmieren helfen|"
        "Ideen sammeln|Ein Thema recherchieren|Eine Sprache üben|"
        "Ausführlicher erklären|Ein Beispiel geben|Antwort zusammenfassen|"
        "Noch keine Unterhaltungen|Diese Unterhaltung erscheint nicht im Verlauf.|"
        "ZAKI AI kann Fehler machen. Prüfen Sie wichtige Informationen.|"
        "Hört zu...|Gedächtnis aktiviert|Als Text exportieren|Als PDF exportieren"
    ),

    "fr": (
        "Bonjour|Bonjour|Bon après-midi|Bonsoir|"
        "Comment puis-je vous aider aujourd'hui ?|"
        "Questionnez, apprenez, créez et explorez.|"
        "Expliquer un sujet|Écrire quelque chose|Aide à la programmation|"
        "Trouver des idées|Rechercher un sujet|Pratiquer une langue|"
        "Expliquer plus en détail|Donner un exemple|Résumer la réponse|"
        "Aucune conversation pour le moment|Cette conversation ne figurera pas dans votre historique.|"
        "ZAKI AI peut faire des erreurs. Vérifiez les informations importantes.|"
        "Écoute en cours...|Mémoire activée|Exporter en texte|Exporter en PDF"
    ),

    "es": (
        "Hola|Buenos días|Buenas tardes|Buenas noches|"
        "¿Cómo puedo ayudarte hoy?|Pregunta, aprende, crea y explora.|"
        "Explicar un tema|Escribir algo|Ayudarme con código|"
        "Generar ideas|Investigar un tema|Practicar un idioma|"
        "Explicar con más detalle|Dar un ejemplo|Resumir la respuesta|"
        "Todavía no hay conversaciones|Esta conversación no aparecerá en tu historial.|"
        "ZAKI AI puede cometer errores. Verifica la información importante.|"
        "Escuchando...|Memoria activada|Exportar como texto|Exportar como PDF"
    ),

    "it": (
        "Ciao|Buongiorno|Buon pomeriggio|Buonasera|"
        "Come posso aiutarti oggi?|Chiedi, impara, crea ed esplora.|"
        "Spiegare un argomento|Scrivere qualcosa|Aiutarmi con il codice|"
        "Trovare idee|Ricercare un argomento|Praticare una lingua|"
        "Spiegare più in dettaglio|Fare un esempio|Riassumere la risposta|"
        "Nessuna conversazione|Questa conversazione non apparirà nella cronologia.|"
        "ZAKI AI può commettere errori. Verifica le informazioni importanti.|"
        "In ascolto...|Memoria attiva|Esporta come testo|Esporta come PDF"
    ),

    "pt": (
        "Olá|Bom dia|Boa tarde|Boa noite|"
        "Como posso ajudar você hoje?|Pergunte, aprenda, crie e explore.|"
        "Explicar um assunto|Escrever algo|Ajudar com código|"
        "Gerar ideias|Pesquisar um assunto|Praticar um idioma|"
        "Explicar com mais detalhes|Dar um exemplo|Resumir a resposta|"
        "Ainda não há conversas|Esta conversa não aparecerá no seu histórico.|"
        "ZAKI AI pode cometer erros. Verifique informações importantes.|"
        "Ouvindo...|Memória ativada|Exportar como texto|Exportar como PDF"
    ),

    "ru": (
        "Здравствуйте|Доброе утро|Добрый день|Добрый вечер|"
        "Чем я могу помочь сегодня?|Спрашивайте, учитесь, творите и исследуйте.|"
        "Объяснить тему|Написать текст|Помочь с кодом|"
        "Предложить идеи|Исследовать тему|Практиковать язык|"
        "Объяснить подробнее|Привести пример|Кратко изложить ответ|"
        "Пока нет разговоров|Этот разговор не появится в вашей истории.|"
        "ZAKI AI может ошибаться. Проверяйте важную информацию.|"
        "Слушаю...|Память включена|Экспорт в текст|Экспорт в PDF"
    ),

    "zh": (
        "你好|早上好|下午好|晚上好|今天有什么可以帮你？|"
        "提问、学习、创作与探索。|解释一个主题|写点东西|"
        "帮助我编程|集思广益|研究一个主题|练习一门语言|"
        "详细解释|举个例子|总结答案|暂无对话|"
        "此对话不会出现在你的历史记录中。|"
        "ZAKI AI 可能会出错，请核实重要信息。|"
        "正在聆听...|记忆已启用|导出为文本|导出为 PDF"
    ),

    "ja": (
        "こんにちは|おはようございます|こんにちは|こんばんは|"
        "今日はどのようなお手伝いができますか？|"
        "質問し、学び、創造し、探求しましょう。|"
        "トピックを説明する|文章を書く|コードを手伝う|"
        "アイデアを考える|テーマを調査する|言語を練習する|"
        "もっと詳しく説明する|例を挙げる|回答を要約する|"
        "まだ会話がありません|この会話は履歴に表示されません。|"
        "ZAKI AI は間違えることがあります。重要な情報は確認してください。|"
        "聞き取り中...|メモリが有効です|テキストでエクスポート|"
        "PDFでエクスポート"
    ),

    "ko": (
        "안녕하세요|좋은 아침입니다|좋은 오후입니다|좋은 저녁입니다|"
        "오늘 무엇을 도와드릴까요?|질문하고 배우고 창작하고 탐구하세요.|"
        "주제 설명하기|글 작성하기|코딩 도움 받기|"
        "아이디어 구상하기|주제 조사하기|언어 연습하기|"
        "더 자세히 설명하기|예시 제공하기|답변 요약하기|"
        "아직 대화가 없습니다|이 대화는 기록에 표시되지 않습니다.|"
        "ZAKI AI는 실수할 수 있습니다. 중요한 정보를 확인하세요.|"
        "듣는 중...|메모리 활성화|텍스트로 내보내기|PDF로 내보내기"
    ),

    "hi": (
        "नमस्ते|सुप्रभात|शुभ दोपहर|शुभ संध्या|"
        "आज मैं आपकी कैसे मदद कर सकता हूँ?|पूछें, सीखें, बनाएँ और खोजें।|"
        "किसी विषय को समझाएँ|कुछ लिखें|कोडिंग में मदद करें|"
        "नए विचार सुझाएँ|किसी विषय पर शोध करें|भाषा का अभ्यास करें|"
        "और विस्तार से समझाएँ|एक उदाहरण दें|उत्तर का सारांश दें|"
        "अभी कोई बातचीत नहीं है|यह बातचीत आपके इतिहास में नहीं दिखाई देगी।|"
        "ZAKI AI गलतियाँ कर सकता है। महत्वपूर्ण जानकारी सत्यापित करें।|"
        "सुन रहा है...|मेमोरी सक्रिय है|टेक्स्ट के रूप में निर्यात करें|"
        "PDF के रूप में निर्यात करें"
    ),

    "ur": (
        "سلام|صبح بخیر|دوپہر بخیر|شام بخیر|"
        "آج میں آپ کی کیا مدد کر سکتا ہوں؟|پوچھیں، سیکھیں، بنائیں اور دریافت کریں۔|"
        "کسی موضوع کی وضاحت کریں|کچھ لکھیں|کوڈنگ میں مدد کریں|"
        "نئے خیالات تجویز کریں|کسی موضوع پر تحقیق کریں|زبان کی مشق کریں|"
        "مزید تفصیل سے سمجھائیں|ایک مثال دیں|جواب کا خلاصہ کریں|"
        "ابھی کوئی گفتگو نہیں ہے|یہ گفتگو آپ کی تاریخ میں ظاہر نہیں ہوگی۔|"
        "ZAKI AI غلطی کر سکتا ہے۔ اہم معلومات کی تصدیق کریں۔|"
        "سن رہا ہے...|میموری فعال ہے|متن کے طور پر برآمد کریں|"
        "PDF کے طور پر برآمد کریں"
    ),

    "fa": (
        "سلام|صبح بخیر|بعدازظهر بخیر|عصر بخیر|"
        "امروز چگونه می‌توانم به شما کمک کنم؟|بپرسید، یاد بگیرید، بسازید و کشف کنید.|"
        "موضوعی را توضیح دهید|چیزی بنویسید|در برنامه‌نویسی کمک کنید|"
        "ایده‌پردازی کنید|درباره موضوعی تحقیق کنید|زبان تمرین کنید|"
        "با جزئیات بیشتر توضیح دهید|مثالی ارائه دهید|پاسخ را خلاصه کنید|"
        "هنوز گفتگویی وجود ندارد|این گفتگو در تاریخچه شما نمایش داده نمی‌شود.|"
        "ZAKI AI ممکن است اشتباه کند. اطلاعات مهم را بررسی کنید.|"
        "در حال گوش دادن...|حافظه فعال است|خروجی متنی|خروجی PDF"
    ),
}


# ============================================================
# PART 6 — TRANSLATION ENGINE AND FINAL INTEGRATION
# ============================================================

def normalize_language(language="en"):
    """
    Normalize language codes and safely fall back to English.
    """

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
    """
    Return RTL for Arabic, Urdu and Persian.
    """

    language = normalize_language(language)

    return "rtl" if language in RTL_LANGUAGES else "ltr"


def get_speech_language(language="en"):
    """
    Return the corresponding speech recognition language.
    """

    language = normalize_language(language)

    return SPEECH_LANGUAGES.get(language, "en-US")


def build_translations(keys, values):
    """
    Build translation dictionaries and validate every language.
    """

    result = {}

    for language in LANGUAGES:

        if language not in values:
            raise ValueError(
                f"Missing translations for {language}"
            )

        words = values[language]

        if isinstance(words, str):
            words = words.split("|")

        if len(words) != len(keys):
            raise ValueError(
                f"Invalid translation count for {language}: "
                f"{len(words)} instead of {len(keys)}"
            )

        result[language] = dict(zip(keys, words))

    return result


# ============================================================
# BUILD ALL TRANSLATION SECTIONS
# ============================================================

TRANSLATIONS = build_translations(
    KEYS,
    WORDS
)

EXTENDED_TRANSLATIONS = build_translations(
    EXTRA_KEYS,
    EXTRA_VALUES
)

AUTH_TRANSLATIONS = build_translations(
    AUTH_KEYS,
    AUTH_VALUES
)

STATUS_TRANSLATIONS = build_translations(
    STATUS_KEYS,
    STATUS_VALUES
)

CHAT_TRANSLATIONS = build_translations(
    CHAT_KEYS,
    CHAT_VALUES
)


# ============================================================
# MERGE ALL TRANSLATIONS
# ============================================================

for language in LANGUAGES:

    TRANSLATIONS[language].update(
        EXTENDED_TRANSLATIONS[language]
    )

    TRANSLATIONS[language].update(
        AUTH_TRANSLATIONS[language]
    )

    TRANSLATIONS[language].update(
        STATUS_TRANSLATIONS[language]
    )

    TRANSLATIONS[language].update(
        CHAT_TRANSLATIONS[language]
    )

    TRANSLATIONS[language]["log_out"] = (
        TRANSLATIONS[language]["logout"]
    )


# ============================================================
# CORRECT ARABIC BRANDING
# ============================================================

TRANSLATIONS["ar"].update({
    "brand_name": "ذكي",
    "welcome": "مرحباً بك في ذكي",
    "placeholder": "اسأل ذكي عن أي شيء...",
    "welcome_title": "ذكاء صُمم خصيصاً لك.",
    "onboarding_title": "بماذا تريد أن يناديك ذكي؟",
    "onboarding_subtitle": "خصص تجربتك مع ذكي.",
    "disclaimer": "قد يخطئ ذكي. تحقق من المعلومات المهمة.",
})


# ============================================================
# COMPATIBILITY ALIASES
# ============================================================

ALIASES = {
    "sign_in": "login",
    "sign_up": "signup",
    "create_account": "signup",
    "sign_out": "logout",
    "my_profile": "profile",
    "theme": "appearance",
    "system": "auto",
    "system_theme": "auto",
    "light_theme": "light",
    "dark_theme": "dark",
    "language_mode": "language_coach",
    "deep_research": "research",
    "study_studio": "study",
    "creative_studio": "creative",
    "temporary_chat": "temporary",
    "recent_chats": "recent_conversations",
    "pinned_chats": "pinned_conversations",
    "archived_chats": "archived_conversations",
    "search_chats": "search",
    "attach": "attach_file",
    "image_generation": "generate_image",
    "search_web": "web_search",
    "stop_generating": "stop",
    "copy_response": "copy",
    "edit_message": "edit",
    "regenerate_response": "regenerate",
    "speak": "read_aloud",
    "download": "export",
    "email_address": "email",
    "password_confirmation": "confirm_password",
    "forgot_password_link": "forgot_password",
    "forgot_email_link": "forgot_email",
    "verify_code": "verify",
    "send_again": "resend_code",
    "name": "display_name",
    "hello": "welcome_greeting",
    "greeting": "welcome_greeting",
    "welcome_heading": "welcome_title",
    "welcome_description": "welcome_subtitle",
    "message_placeholder": "placeholder",
    "chat_placeholder": "placeholder",
    "ai_language": "response_language",
    "ui_language": "website_language",
    "privacy_notice": "privacy_policy",
    "chat_disclaimer": "disclaimer",
    "connection_error": "network_error",
    "saved_successfully": "saved",
    "copied_successfully": "copied",
    "no_search_results": "no_results",
    "confirm_delete": "delete_confirmation",
    "confirm_delete_account": "account_delete_confirmation",
}

for language in LANGUAGES:

    for alias, original in ALIASES.items():

        if original in TRANSLATIONS[language]:

            TRANSLATIONS[language].setdefault(
                alias,
                TRANSLATIONS[language][original]
            )


# ============================================================
# PUBLIC FUNCTIONS USED BY APP.PY
# ============================================================

def get_translations(language="en"):
    """
    Return all translations for the requested language.
    English is the fallback for missing keys.
    """

    language = normalize_language(language)

    return {
        **TRANSLATIONS["en"],
        **TRANSLATIONS.get(language, {})
    }


def translate(key, language="en", **kwargs):
    """
    Translate an individual interface label.
    """

    value = get_translations(language).get(key, key)

    if kwargs:

        try:
            return value.format(**kwargs)

        except (KeyError, ValueError, IndexError):
            return value

    return value


def get_language_name(language="en"):
    """
    Return the native name of a supported language.
    """

    language = normalize_language(language)

    return LANGUAGES.get(language, "English")


def is_rtl(language="en"):
    """
    Check whether a language uses right-to-left direction.
    """

    return normalize_language(language) in RTL_LANGUAGES


def get_supported_languages():
    """
    Return supported languages and their configuration.
    """

    return [
        {
            "code": language,
            "name": name,
            "direction": get_direction(language),
            "speech_language": get_speech_language(language),
        }

        for language, name in LANGUAGES.items()
    ]


# ============================================================
# FINAL VALIDATION
# ============================================================

def validate_translations():

    required_keys = set(TRANSLATIONS["en"])

    for language in LANGUAGES:

        missing = required_keys.difference(
            TRANSLATIONS[language]
        )

        if missing:

            raise ValueError(
                f"Missing keys for {language}: "
                f"{', '.join(sorted(missing))}"
            )

    return True


for _lang, _labels in {'en': {'hero_eyebrow': 'Your personal AI companion', 'hero_first': 'Intelligence,', 'hero_second': 'made personal.', 'hero_description': 'A space to think, learn, create and discover. Meet an AI assistant designed around you.', 'hero_privacy': 'Privacy-focused', 'hero_footer': 'Designed around you.', 'google_continue': 'Continue with Google'}, 'ar': {'hero_eyebrow': 'رفيقك الشخصي بالذكاء الاصطناعي', 'hero_first': 'ذكاء', 'hero_second': 'صُمم خصيصاً لك.', 'hero_description': 'مساحة للتفكير والتعلم والإبداع والاكتشاف. تعرّف على مساعد ذكي صُمم من أجلك.', 'hero_privacy': 'يركز على الخصوصية', 'hero_footer': 'صُمم من أجلك.', 'google_continue': 'المتابعة باستخدام Google'}, 'tr': {'hero_eyebrow': 'Kişisel yapay zekâ arkadaşınız', 'hero_first': 'Zekâ,', 'hero_second': 'size özel.', 'hero_description': 'Düşünmek, öğrenmek, üretmek ve keşfetmek için bir alan. Sizin için tasarlanmış bir yapay zekâ asistanıyla tanışın.', 'hero_privacy': 'Gizlilik odaklı', 'hero_footer': 'Sizin için tasarlandı.', 'google_continue': 'Google ile devam et'}, 'de': {'hero_eyebrow': 'Ihr persönlicher KI-Begleiter', 'hero_first': 'Intelligenz,', 'hero_second': 'ganz persönlich.', 'hero_description': 'Ein Raum zum Denken, Lernen, Gestalten und Entdecken. Lernen Sie Ihren persönlichen KI-Assistenten kennen.', 'hero_privacy': 'Datenschutzorientiert', 'hero_footer': 'Für Sie gestaltet.', 'google_continue': 'Mit Google fortfahren'}, 'fr': {'hero_eyebrow': 'Votre compagnon IA personnel', 'hero_first': 'L’intelligence,', 'hero_second': 'à votre image.', 'hero_description': 'Un espace pour penser, apprendre, créer et découvrir. Découvrez un assistant IA conçu pour vous.', 'hero_privacy': 'Respect de la vie privée', 'hero_footer': 'Conçu pour vous.', 'google_continue': 'Continuer avec Google'}, 'es': {'hero_eyebrow': 'Tu compañero personal de IA', 'hero_first': 'Inteligencia,', 'hero_second': 'a tu medida.', 'hero_description': 'Un espacio para pensar, aprender, crear y descubrir. Conoce un asistente de IA diseñado para ti.', 'hero_privacy': 'Centrado en la privacidad', 'hero_footer': 'Diseñado para ti.', 'google_continue': 'Continuar con Google'}, 'it': {'hero_eyebrow': 'Il tuo compagno IA personale', 'hero_first': 'Intelligenza,', 'hero_second': 'su misura.', 'hero_description': 'Uno spazio per pensare, imparare, creare e scoprire. Incontra un assistente IA pensato per te.', 'hero_privacy': 'Attento alla privacy', 'hero_footer': 'Pensato per te.', 'google_continue': 'Continua con Google'}, 'pt': {'hero_eyebrow': 'Seu companheiro pessoal de IA', 'hero_first': 'Inteligência,', 'hero_second': 'feita para você.', 'hero_description': 'Um espaço para pensar, aprender, criar e descobrir. Conheça um assistente de IA feito para você.', 'hero_privacy': 'Foco na privacidade', 'hero_footer': 'Feito para você.', 'google_continue': 'Continuar com Google'}, 'ru': {'hero_eyebrow': 'Ваш личный ИИ-помощник', 'hero_first': 'Интеллект,', 'hero_second': 'созданный для вас.', 'hero_description': 'Пространство для размышлений, обучения, творчества и открытий. Познакомьтесь с ИИ-помощником, созданным для вас.', 'hero_privacy': 'Забота о конфиденциальности', 'hero_footer': 'Создано для вас.', 'google_continue': 'Продолжить с Google'}, 'zh': {'hero_eyebrow': '您的专属 AI 伙伴', 'hero_first': '智能，', 'hero_second': '为您定制。', 'hero_description': '一个思考、学习、创造和探索的空间。认识专为您设计的 AI 助手。', 'hero_privacy': '注重隐私', 'hero_footer': '为您设计。', 'google_continue': '使用 Google 继续'}, 'ja': {'hero_eyebrow': 'あなた専属のAIパートナー', 'hero_first': '知性を、', 'hero_second': 'あなたのために。', 'hero_description': '考え、学び、創造し、発見する場所。あなたのために設計されたAIアシスタントに出会いましょう。', 'hero_privacy': 'プライバシー重視', 'hero_footer': 'あなたのために。', 'google_continue': 'Googleで続行'}, 'ko': {'hero_eyebrow': '나만의 AI 동반자', 'hero_first': '지능을,', 'hero_second': '나에게 맞게.', 'hero_description': '생각하고 배우고 창작하고 발견하는 공간. 당신을 위해 설계된 AI 도우미를 만나보세요.', 'hero_privacy': '개인정보 보호 중심', 'hero_footer': '당신을 위해 설계되었습니다.', 'google_continue': 'Google로 계속하기'}, 'hi': {'hero_eyebrow': 'आपका निजी AI साथी', 'hero_first': 'बुद्धिमत्ता,', 'hero_second': 'आपके लिए।', 'hero_description': 'सोचने, सीखने, रचने और खोजने की जगह। आपके लिए बनाए गए AI सहायक से मिलें।', 'hero_privacy': 'गोपनीयता पर केंद्रित', 'hero_footer': 'आपके लिए बनाया गया।', 'google_continue': 'Google से जारी रखें'}, 'ur': {'hero_eyebrow': 'آپ کا ذاتی AI ساتھی', 'hero_first': 'ذہانت،', 'hero_second': 'آپ کے لیے۔', 'hero_description': 'سوچنے، سیکھنے، تخلیق اور دریافت کی جگہ۔ اپنے لیے تیار کردہ AI معاون سے ملیں۔', 'hero_privacy': 'رازداری پر توجہ', 'hero_footer': 'آپ کے لیے تیار کردہ۔', 'google_continue': 'Google کے ساتھ جاری رکھیں'}, 'fa': {'hero_eyebrow': 'همراه شخصی هوش مصنوعی شما', 'hero_first': 'هوش،', 'hero_second': 'ویژه شما.', 'hero_description': 'فضایی برای فکر کردن، یادگیری، خلق و کشف. با دستیار هوش مصنوعی طراحی\u200cشده برای خود آشنا شوید.', 'hero_privacy': 'متمرکز بر حریم خصوصی', 'hero_footer': 'طراحی\u200cشده برای شما.', 'google_continue': 'ادامه با Google'}}.items():
    TRANSLATIONS[_lang].update(_labels)

validate_translations()


# ============================================================
# OPTIONAL LOCAL TEST
# ============================================================

if __name__ == "__main__":

    print("=" * 50)
    print("ZAKI AI — Translation System")
    print("=" * 50)

    print("Supported languages:", len(LANGUAGES))

    for language, name in LANGUAGES.items():

        print(
            language,
            name,
            get_direction(language),
            len(TRANSLATIONS[language]),
            "translation keys"
        )

    print("=" * 50)
    print("Arabic branding:", translate("brand_name", "ar"))
    print("Arabic placeholder:", translate("placeholder", "ar"))
    print("Translation validation passed.")
    print("=" * 50)


# ============================================================
# END OF TRANSLATIONS.PY
# ============================================================