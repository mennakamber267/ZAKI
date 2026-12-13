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


# Welcome page and Google sign-in labels
WELCOME_KEYS = ['welcome_eyebrow', 'welcome_title_first', 'welcome_title_accent', 'welcome_description', 'privacy_focused', 'designed_around_you', 'continue_google']
WELCOME_VALUES = {'en': 'Your personal AI companion|Intelligence,|made personal.|A space to think, learn, create and discover. Meet an AI assistant designed around '
       'you.|Privacy-focused|Designed around you.|Continue with Google',
 'ar': 'رفيقك الشخصي بالذكاء الاصطناعي|ذكاء|صُمم خصيصاً لك.|مساحة للتفكير والتعلم والإبداع والاكتشاف. تعرّف على مساعد ذكي صُمم من أجلك.|يركز على '
       'الخصوصية|صُمم من أجلك.|المتابعة باستخدام Google',
 'tr': 'Kişisel yapay zekâ arkadaşınız|Zekâ,|size özel.|Düşünmek, öğrenmek, üretmek ve keşfetmek için bir alan. Size özel tasarlanmış bir yapay zekâ '
       'asistanıyla tanışın.|Gizlilik odaklı|Sizin için tasarlandı.|Google ile devam et',
 'de': 'Dein persönlicher KI-Begleiter|Intelligenz,|ganz persönlich.|Ein Raum zum Denken, Lernen, Gestalten und Entdecken. Lerne einen '
       'KI-Assistenten kennen, der auf dich zugeschnitten ist.|Datenschutzorientiert|Für dich entwickelt.|Mit Google fortfahren',
 'fr': 'Votre compagnon IA personnel|Une intelligence|à votre image.|Un espace pour réfléchir, apprendre, créer et découvrir. Découvrez un assistant '
       'IA conçu pour vous.|Axé sur la confidentialité|Conçu pour vous.|Continuer avec Google',
 'es': 'Tu compañero personal de IA|Inteligencia|a tu medida.|Un espacio para pensar, aprender, crear y descubrir. Conoce un asistente de IA '
       'diseñado para ti.|Centrado en la privacidad|Diseñado para ti.|Continuar con Google',
 'it': 'Il tuo compagno IA personale|Intelligenza|su misura per te.|Uno spazio per pensare, imparare, creare e scoprire. Scopri un assistente IA '
       'progettato per te.|Attento alla privacy|Progettato per te.|Continua con Google',
 'pt': 'Seu companheiro pessoal de IA|Inteligência|feita para você.|Um espaço para pensar, aprender, criar e descobrir. Conheça um assistente de IA '
       'desenvolvido para você.|Foco na privacidade|Feito para você.|Continuar com Google',
 'ru': 'Ваш личный ИИ-помощник|Интеллект,|созданный для вас.|Пространство для размышлений, обучения, творчества и открытий. Познакомьтесь с '
       'ИИ-помощником, созданным для вас.|Забота о конфиденциальности|Создано для вас.|Продолжить с Google',
 'zh': '你的专属 AI 伙伴|智能，|为你而生。|一个思考、学习、创造和探索的空间。认识为你量身打造的 AI 助手。|注重隐私|为你设计。|使用 Google 继续',
 'ja': 'あなた専用のAIパートナー|知性を、|もっとあなたらしく。|考え、学び、創造し、発見するための空間。あなたのために設計されたAIアシスタントに出会いましょう。|プライバシー重視|あなたのために。|Googleで続行',
 'ko': '나만의 AI 동반자|지능을,|나에게 맞게.|생각하고 배우고 창작하고 발견하는 공간. 당신을 위해 설계된 AI 어시스턴트를 만나보세요.|개인정보 보호 중심|당신을 위해 설계되었습니다.|Google로 계속하기',
 'hi': 'आपका निजी AI साथी|बुद्धिमत्ता,|आपके लिए खास।|सोचने, सीखने, बनाने और खोजने की जगह। आप के लिए बनाए गए AI सहायक से मिलें।|गोपनीयता पर '
       'केंद्रित|आपके लिए बनाया गया।|Google से जारी रखें',
 'ur': 'آپ کا ذاتی AI ساتھی|ذہانت،|خاص آپ کے لیے۔|سوچنے، سیکھنے، تخلیق کرنے اور دریافت کرنے کی جگہ۔ آپ کے لیے بنائے گئے AI معاون سے ملیں۔|رازداری پر '
       'توجہ|آپ کے لیے بنایا گیا۔|Google کے ساتھ جاری رکھیں',
 'fa': 'همراه شخصی هوش مصنوعی شما|هوشمندی،|ویژه شما.|فضایی برای اندیشیدن، یادگیری، خلق و کشف. با دستیار هوش مصنوعی طراحی\u200cشده برای شما آشنا '
       'شوید.|متمرکز بر حریم خصوصی|طراحی\u200cشده برای شما.|ادامه با Google'}

for language, values in build_translations(WELCOME_KEYS, WELCOME_VALUES).items():
    TRANSLATIONS[language].update(values)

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

# Localized authentication and planned feature labels (all 15 languages).
_LOCALIZED_UPGRADE = {'en': {'welcome_back': 'Welcome back.',
        'sign_in_workspace': 'Sign in to your personal workspace.',
        'begin_journey': 'Begin your journey.',
        'create_personal': 'Create your personal ZAKI AI account.',
        'protected_email': 'Protected with email verification.',
        'back_login': 'Back to login',
        'reset_intro': "Enter your registered email address. We'll send a verification code to help you securely "
                       'reset your password.',
        'registered_email': 'Registered email address',
        'send_recovery': 'Send recovery code',
        'expires_five': 'Verification codes expire after 5 minutes.',
        'find_account': 'Find your account.',
        'backup_required': 'Account recovery requires a previously verified backup email address.',
        'recovery_unavailable': 'Recovery is not available yet.',
        'recovery_future': 'You will be able to recover your registered email using a verified backup email when '
                           'this feature becomes available.',
        'return_login': 'Return to login',
        'password_min': 'Use at least 12 characters.',
        'password_basic': 'Basic password',
        'password_fair': 'Fair password',
        'password_good': 'Good password',
        'password_strong': 'Strong password',
        'passwords_match': 'Passwords match.',
        'account_verification': 'Account verification',
        'signup_verify_intro': "You're one step closer to your personal AI workspace.",
        'account_recovery': 'Account recovery',
        'reset_verify_intro': 'Verify your identity and choose a new password.',
        'secure_signin': 'Secure sign in',
        'check_inbox': 'Check your inbox.',
        'login_verify_intro': 'Enter the verification code to securely access your account.',
        'six_digits': 'Enter your 6-digit code',
        'code_ready': 'Code ready to verify.',
        'all_digits': 'Enter all six digits.',
        'no_email': "Didn't receive the email?",
        'spam_folder': 'Check your spam or junk folder too.',
        'different_email': 'Use a different email address',
        'never_share': 'Never share your verification code with anyone.',
        'password_toggle': 'Show or hide password',
        'consent_read': 'I have read the',
        'new_to_zaki': 'New to ZAKI AI?',
        'digit': 'Digit',
        'audio_message': 'Audio message',
        'play_audio': 'Play audio',
        'pause_audio': 'Pause audio',
        'pronunciation': 'Pronunciation',
        'telegram': 'Telegram',
        'connect_telegram': 'Connect Telegram',
        'disconnect_telegram': 'Disconnect Telegram',
        'animated_pets': 'Animated pets',
        'show_pets': 'Show pets',
        'hide_pets': 'Hide pets',
        'study_studio': 'Study Studio',
        'creative_studio': 'Creative Studio',
        'deep_research': 'Deep Research',
        'flashcards': 'Flashcards',
        'quiz': 'Quiz',
        'notebook': 'Notebook',
        'whiteboard': 'Whiteboard',
        'planner': 'Planner',
        'calendar': 'Calendar',
        'reminders': 'Reminders',
        'goals': 'Goals',
        'timer': 'Timer',
        'achievements': 'Achievements',
        'concise': 'Concise',
        'detailed': 'Detailed',
        'formal': 'Formal',
        'casual': 'Casual',
        'compare_responses': 'Compare responses',
        'custom_background': 'Custom background',
        'ambient_sounds': 'Ambient sounds',
        'ai_personality': 'AI personality',
        'zaki_world': 'ZAKI World',
        'avatar': 'Avatar',
        'outfits': 'Outfits',
        'mini_games': 'Mini-games'},
 'ar': {'welcome_back': 'مرحباً بعودتك.',
        'sign_in_workspace': 'سجّل الدخول إلى مساحتك الشخصية.',
        'begin_journey': 'ابدأ رحلتك.',
        'create_personal': 'أنشئ حسابك الشخصي في ذكي.',
        'protected_email': 'محمي بالتحقق من البريد الإلكتروني.',
        'back_login': 'العودة لتسجيل الدخول',
        'reset_intro': 'أدخل بريدك المسجل. سنرسل رمز تحقق لإعادة تعيين كلمة المرور بأمان.',
        'registered_email': 'البريد الإلكتروني المسجل',
        'send_recovery': 'إرسال رمز الاسترداد',
        'expires_five': 'تنتهي صلاحية رموز التحقق بعد 5 دقائق.',
        'find_account': 'اعثر على حسابك.',
        'backup_required': 'يتطلب استرداد الحساب بريداً احتياطياً تم التحقق منه مسبقاً.',
        'recovery_unavailable': 'الاسترداد غير متاح بعد.',
        'recovery_future': 'ستتمكن من استرداد بريدك المسجل باستخدام بريد احتياطي موثّق عند توفر الميزة.',
        'return_login': 'العودة لتسجيل الدخول',
        'password_min': 'استخدم 12 حرفاً على الأقل.',
        'password_basic': 'كلمة مرور أساسية',
        'password_fair': 'كلمة مرور متوسطة',
        'password_good': 'كلمة مرور جيدة',
        'password_strong': 'كلمة مرور قوية',
        'passwords_match': 'كلمتا المرور متطابقتان.',
        'account_verification': 'التحقق من الحساب',
        'signup_verify_intro': 'أنت على بعد خطوة من مساحتك الشخصية للذكاء الاصطناعي.',
        'account_recovery': 'استرداد الحساب',
        'reset_verify_intro': 'تحقق من هويتك واختر كلمة مرور جديدة.',
        'secure_signin': 'تسجيل دخول آمن',
        'check_inbox': 'تحقق من صندوق الوارد.',
        'login_verify_intro': 'أدخل رمز التحقق للوصول إلى حسابك بأمان.',
        'six_digits': 'أدخل رمزك المكون من 6 أرقام',
        'code_ready': 'الرمز جاهز للتحقق.',
        'all_digits': 'أدخل الأرقام الستة كلها.',
        'no_email': 'لم يصلك البريد؟',
        'spam_folder': 'تحقق أيضاً من مجلد الرسائل غير المرغوب فيها.',
        'different_email': 'استخدم بريداً إلكترونياً آخر',
        'never_share': 'لا تشارك رمز التحقق مع أي شخص.',
        'password_toggle': 'إظهار أو إخفاء كلمة المرور',
        'consent_read': 'لقد قرأت',
        'new_to_zaki': 'جديد في ذكي؟',
        'digit': 'الرقم',
        'audio_message': 'رسالة صوتية',
        'play_audio': 'تشغيل الصوت',
        'pause_audio': 'إيقاف الصوت مؤقتاً',
        'pronunciation': 'النطق',
        'telegram': 'تيليجرام',
        'connect_telegram': 'ربط تيليجرام',
        'disconnect_telegram': 'إلغاء ربط تيليجرام',
        'animated_pets': 'حيوانات أليفة متحركة',
        'show_pets': 'إظهار الحيوانات',
        'hide_pets': 'إخفاء الحيوانات',
        'study_studio': 'استوديو الدراسة',
        'creative_studio': 'استوديو الإبداع',
        'deep_research': 'البحث المعمق',
        'flashcards': 'بطاقات تعليمية',
        'quiz': 'اختبار',
        'notebook': 'دفتر الملاحظات',
        'whiteboard': 'السبورة',
        'planner': 'المخطط',
        'calendar': 'التقويم',
        'reminders': 'التذكيرات',
        'goals': 'الأهداف',
        'timer': 'المؤقت',
        'achievements': 'الإنجازات',
        'concise': 'مختصر',
        'detailed': 'مفصل',
        'formal': 'رسمي',
        'casual': 'ودي',
        'compare_responses': 'مقارنة الإجابات',
        'custom_background': 'خلفية مخصصة',
        'ambient_sounds': 'أصوات محيطية',
        'ai_personality': 'شخصية الذكاء الاصطناعي',
        'zaki_world': 'عالم ذكي',
        'avatar': 'الصورة الرمزية',
        'outfits': 'الأزياء',
        'mini_games': 'ألعاب صغيرة'},
 'tr': {'welcome_back': 'Tekrar hoş geldiniz.',
        'sign_in_workspace': 'Kişisel çalışma alanınıza giriş yapın.',
        'begin_journey': 'Yolculuğunuza başlayın.',
        'create_personal': 'Kişisel ZAKI AI hesabınızı oluşturun.',
        'protected_email': 'E-posta doğrulamasıyla korunur.',
        'back_login': 'Girişe dön',
        'reset_intro': 'Kayıtlı e-posta adresinizi girin. Şifrenizi güvenle sıfırlamanız için bir doğrulama kodu '
                       'göndereceğiz.',
        'registered_email': 'Kayıtlı e-posta adresi',
        'send_recovery': 'Kurtarma kodu gönder',
        'expires_five': 'Doğrulama kodları 5 dakika sonra geçersiz olur.',
        'find_account': 'Hesabınızı bulun.',
        'backup_required': 'Hesap kurtarma için önceden doğrulanmış bir yedek e-posta gerekir.',
        'recovery_unavailable': 'Kurtarma henüz kullanılamıyor.',
        'recovery_future': 'Bu özellik kullanıma açıldığında doğrulanmış yedek e-postanızla kayıtlı e-postanızı '
                           'kurtarabilirsiniz.',
        'return_login': 'Girişe dön',
        'password_min': 'En az 12 karakter kullanın.',
        'password_basic': 'Temel şifre',
        'password_fair': 'Orta şifre',
        'password_good': 'İyi şifre',
        'password_strong': 'Güçlü şifre',
        'passwords_match': 'Şifreler eşleşiyor.',
        'account_verification': 'Hesap doğrulama',
        'signup_verify_intro': 'Kişisel yapay zekâ alanınıza bir adım daha yaklaştınız.',
        'account_recovery': 'Hesap kurtarma',
        'reset_verify_intro': 'Kimliğinizi doğrulayın ve yeni bir şifre seçin.',
        'secure_signin': 'Güvenli giriş',
        'check_inbox': 'Gelen kutunuzu kontrol edin.',
        'login_verify_intro': 'Hesabınıza güvenle erişmek için doğrulama kodunu girin.',
        'six_digits': '6 haneli kodunuzu girin',
        'code_ready': 'Kod doğrulamaya hazır.',
        'all_digits': 'Altı hanenin tamamını girin.',
        'no_email': 'E-posta gelmedi mi?',
        'spam_folder': 'Spam klasörünüzü de kontrol edin.',
        'different_email': 'Farklı bir e-posta adresi kullan',
        'never_share': 'Doğrulama kodunuzu kimseyle paylaşmayın.',
        'password_toggle': 'Şifreyi göster veya gizle',
        'consent_read': 'Okudum:',
        'new_to_zaki': 'ZAKI AI’da yeni misiniz?',
        'digit': 'Hane',
        'audio_message': 'Sesli mesaj',
        'play_audio': 'Sesi oynat',
        'pause_audio': 'Sesi duraklat',
        'pronunciation': 'Telaffuz',
        'telegram': 'Telegram',
        'connect_telegram': "Telegram'ı bağla",
        'disconnect_telegram': 'Telegram bağlantısını kaldır',
        'animated_pets': 'Animasyonlu evcil hayvanlar',
        'show_pets': 'Evcil hayvanları göster',
        'hide_pets': 'Evcil hayvanları gizle',
        'study_studio': 'Çalışma Stüdyosu',
        'creative_studio': 'Yaratıcı Stüdyo',
        'deep_research': 'Derin Araştırma',
        'flashcards': 'Bilgi kartları',
        'quiz': 'Test',
        'notebook': 'Not defteri',
        'whiteboard': 'Beyaz tahta',
        'planner': 'Planlayıcı',
        'calendar': 'Takvim',
        'reminders': 'Hatırlatıcılar',
        'goals': 'Hedefler',
        'timer': 'Zamanlayıcı',
        'achievements': 'Başarılar',
        'concise': 'Kısa',
        'detailed': 'Ayrıntılı',
        'formal': 'Resmî',
        'casual': 'Samimi',
        'compare_responses': 'Yanıtları karşılaştır',
        'custom_background': 'Özel arka plan',
        'ambient_sounds': 'Ortam sesleri',
        'ai_personality': 'Yapay zekâ kişiliği',
        'zaki_world': 'ZAKI Dünyası',
        'avatar': 'Avatar',
        'outfits': 'Kıyafetler',
        'mini_games': 'Mini oyunlar'},
 'de': {'welcome_back': 'Willkommen zurück.',
        'sign_in_workspace': 'Melde dich in deinem persönlichen Arbeitsbereich an.',
        'begin_journey': 'Beginne deine Reise.',
        'create_personal': 'Erstelle dein persönliches ZAKI AI-Konto.',
        'protected_email': 'Geschützt durch E-Mail-Verifizierung.',
        'back_login': 'Zurück zur Anmeldung',
        'reset_intro': 'Gib deine registrierte E-Mail-Adresse ein. Wir senden dir einen Code zum sicheren '
                       'Zurücksetzen deines Passworts.',
        'registered_email': 'Registrierte E-Mail-Adresse',
        'send_recovery': 'Wiederherstellungscode senden',
        'expires_five': 'Bestätigungscodes laufen nach 5 Minuten ab.',
        'find_account': 'Finde dein Konto.',
        'backup_required': 'Für die Wiederherstellung ist eine bestätigte Ersatz-E-Mail-Adresse erforderlich.',
        'recovery_unavailable': 'Die Wiederherstellung ist noch nicht verfügbar.',
        'recovery_future': 'Sobald diese Funktion verfügbar ist, kannst du deine registrierte Adresse über eine '
                           'bestätigte Ersatzadresse wiederherstellen.',
        'return_login': 'Zur Anmeldung zurückkehren',
        'password_min': 'Verwende mindestens 12 Zeichen.',
        'password_basic': 'Einfaches Passwort',
        'password_fair': 'Mittleres Passwort',
        'password_good': 'Gutes Passwort',
        'password_strong': 'Starkes Passwort',
        'passwords_match': 'Die Passwörter stimmen überein.',
        'account_verification': 'Kontoverifizierung',
        'signup_verify_intro': 'Du bist deinem persönlichen KI-Arbeitsbereich einen Schritt näher.',
        'account_recovery': 'Kontowiederherstellung',
        'reset_verify_intro': 'Bestätige deine Identität und wähle ein neues Passwort.',
        'secure_signin': 'Sichere Anmeldung',
        'check_inbox': 'Überprüfe deinen Posteingang.',
        'login_verify_intro': 'Gib den Bestätigungscode ein, um sicher auf dein Konto zuzugreifen.',
        'six_digits': 'Gib deinen sechsstelligen Code ein',
        'code_ready': 'Der Code ist bereit zur Überprüfung.',
        'all_digits': 'Gib alle sechs Ziffern ein.',
        'no_email': 'Keine E-Mail erhalten?',
        'spam_folder': 'Überprüfe auch deinen Spamordner.',
        'different_email': 'Andere E-Mail-Adresse verwenden',
        'never_share': 'Teile deinen Bestätigungscode niemals mit anderen.',
        'password_toggle': 'Passwort anzeigen oder ausblenden',
        'consent_read': 'Ich habe Folgendes gelesen:',
        'new_to_zaki': 'Neu bei ZAKI AI?',
        'digit': 'Ziffer',
        'audio_message': 'Sprachnachricht',
        'play_audio': 'Audio abspielen',
        'pause_audio': 'Audio pausieren',
        'pronunciation': 'Aussprache',
        'telegram': 'Telegram',
        'connect_telegram': 'Telegram verbinden',
        'disconnect_telegram': 'Telegram trennen',
        'animated_pets': 'Animierte Haustiere',
        'show_pets': 'Haustiere anzeigen',
        'hide_pets': 'Haustiere ausblenden',
        'study_studio': 'Lernstudio',
        'creative_studio': 'Kreativstudio',
        'deep_research': 'Tiefenrecherche',
        'flashcards': 'Lernkarten',
        'quiz': 'Quiz',
        'notebook': 'Notizbuch',
        'whiteboard': 'Whiteboard',
        'planner': 'Planer',
        'calendar': 'Kalender',
        'reminders': 'Erinnerungen',
        'goals': 'Ziele',
        'timer': 'Timer',
        'achievements': 'Erfolge',
        'concise': 'Kurz',
        'detailed': 'Ausführlich',
        'formal': 'Formell',
        'casual': 'Locker',
        'compare_responses': 'Antworten vergleichen',
        'custom_background': 'Eigener Hintergrund',
        'ambient_sounds': 'Umgebungsgeräusche',
        'ai_personality': 'KI-Persönlichkeit',
        'zaki_world': 'ZAKI-Welt',
        'avatar': 'Avatar',
        'outfits': 'Outfits',
        'mini_games': 'Minispiele'},
 'fr': {'welcome_back': 'Bon retour.',
        'sign_in_workspace': 'Connectez-vous à votre espace personnel.',
        'begin_journey': 'Commencez votre aventure.',
        'create_personal': 'Créez votre compte personnel ZAKI AI.',
        'protected_email': 'Protégé par la vérification de votre adresse e-mail.',
        'back_login': 'Retour à la connexion',
        'reset_intro': 'Saisissez votre adresse e-mail enregistrée. Nous vous enverrons un code pour '
                       'réinitialiser votre mot de passe en toute sécurité.',
        'registered_email': 'Adresse e-mail enregistrée',
        'send_recovery': 'Envoyer le code de récupération',
        'expires_five': 'Les codes expirent après 5 minutes.',
        'find_account': 'Retrouvez votre compte.',
        'backup_required': 'La récupération nécessite une adresse secondaire préalablement vérifiée.',
        'recovery_unavailable': "La récupération n'est pas encore disponible.",
        'recovery_future': 'Vous pourrez retrouver votre adresse enregistrée grâce à une adresse secondaire '
                           'vérifiée lorsque cette fonction sera disponible.',
        'return_login': 'Revenir à la connexion',
        'password_min': 'Utilisez au moins 12 caractères.',
        'password_basic': 'Mot de passe basique',
        'password_fair': 'Mot de passe moyen',
        'password_good': 'Bon mot de passe',
        'password_strong': 'Mot de passe fort',
        'passwords_match': 'Les mots de passe correspondent.',
        'account_verification': 'Vérification du compte',
        'signup_verify_intro': 'Vous êtes à un pas de votre espace IA personnel.',
        'account_recovery': 'Récupération du compte',
        'reset_verify_intro': 'Vérifiez votre identité et choisissez un nouveau mot de passe.',
        'secure_signin': 'Connexion sécurisée',
        'check_inbox': 'Consultez votre boîte de réception.',
        'login_verify_intro': 'Saisissez le code de vérification pour accéder à votre compte en toute sécurité.',
        'six_digits': 'Saisissez votre code à 6 chiffres',
        'code_ready': 'Le code est prêt à être vérifié.',
        'all_digits': 'Saisissez les six chiffres.',
        'no_email': "Vous n'avez pas reçu l'e-mail ?",
        'spam_folder': 'Vérifiez aussi vos courriers indésirables.',
        'different_email': 'Utiliser une autre adresse e-mail',
        'never_share': 'Ne partagez jamais votre code de vérification.',
        'password_toggle': 'Afficher ou masquer le mot de passe',
        'consent_read': "J'ai lu",
        'new_to_zaki': 'Vous découvrez ZAKI AI ?',
        'digit': 'Chiffre',
        'audio_message': 'Message audio',
        'play_audio': "Lire l'audio",
        'pause_audio': 'Mettre en pause',
        'pronunciation': 'Prononciation',
        'telegram': 'Telegram',
        'connect_telegram': 'Connecter Telegram',
        'disconnect_telegram': 'Déconnecter Telegram',
        'animated_pets': 'Animaux animés',
        'show_pets': 'Afficher les animaux',
        'hide_pets': 'Masquer les animaux',
        'study_studio': "Studio d'étude",
        'creative_studio': 'Studio créatif',
        'deep_research': 'Recherche approfondie',
        'flashcards': 'Fiches de révision',
        'quiz': 'Quiz',
        'notebook': 'Carnet',
        'whiteboard': 'Tableau blanc',
        'planner': 'Planificateur',
        'calendar': 'Calendrier',
        'reminders': 'Rappels',
        'goals': 'Objectifs',
        'timer': 'Minuteur',
        'achievements': 'Réussites',
        'concise': 'Concis',
        'detailed': 'Détaillé',
        'formal': 'Formel',
        'casual': 'Décontracté',
        'compare_responses': 'Comparer les réponses',
        'custom_background': 'Arrière-plan personnalisé',
        'ambient_sounds': "Sons d'ambiance",
        'ai_personality': "Personnalité de l'IA",
        'zaki_world': 'Monde ZAKI',
        'avatar': 'Avatar',
        'outfits': 'Tenues',
        'mini_games': 'Mini-jeux'},
 'es': {'welcome_back': 'Bienvenido de nuevo.',
        'sign_in_workspace': 'Inicia sesión en tu espacio personal.',
        'begin_journey': 'Comienza tu aventura.',
        'create_personal': 'Crea tu cuenta personal de ZAKI AI.',
        'protected_email': 'Protegido mediante verificación por correo electrónico.',
        'back_login': 'Volver al inicio de sesión',
        'reset_intro': 'Introduce tu correo registrado. Te enviaremos un código para restablecer tu contraseña de '
                       'forma segura.',
        'registered_email': 'Correo electrónico registrado',
        'send_recovery': 'Enviar código de recuperación',
        'expires_five': 'Los códigos caducan después de 5 minutos.',
        'find_account': 'Encuentra tu cuenta.',
        'backup_required': 'La recuperación requiere un correo alternativo verificado previamente.',
        'recovery_unavailable': 'La recuperación aún no está disponible.',
        'recovery_future': 'Podrás recuperar tu correo registrado mediante un correo alternativo verificado '
                           'cuando esta función esté disponible.',
        'return_login': 'Regresar al inicio de sesión',
        'password_min': 'Utiliza al menos 12 caracteres.',
        'password_basic': 'Contraseña básica',
        'password_fair': 'Contraseña aceptable',
        'password_good': 'Contraseña buena',
        'password_strong': 'Contraseña segura',
        'passwords_match': 'Las contraseñas coinciden.',
        'account_verification': 'Verificación de cuenta',
        'signup_verify_intro': 'Estás un paso más cerca de tu espacio personal de IA.',
        'account_recovery': 'Recuperación de cuenta',
        'reset_verify_intro': 'Verifica tu identidad y elige una nueva contraseña.',
        'secure_signin': 'Inicio de sesión seguro',
        'check_inbox': 'Revisa tu bandeja de entrada.',
        'login_verify_intro': 'Introduce el código para acceder a tu cuenta de forma segura.',
        'six_digits': 'Introduce tu código de 6 dígitos',
        'code_ready': 'El código está listo para verificarse.',
        'all_digits': 'Introduce los seis dígitos.',
        'no_email': '¿No recibiste el correo?',
        'spam_folder': 'Revisa también el correo no deseado.',
        'different_email': 'Usar otro correo electrónico',
        'never_share': 'Nunca compartas tu código de verificación.',
        'password_toggle': 'Mostrar u ocultar contraseña',
        'consent_read': 'He leído',
        'new_to_zaki': '¿Eres nuevo en ZAKI AI?',
        'digit': 'Dígito',
        'audio_message': 'Mensaje de audio',
        'play_audio': 'Reproducir audio',
        'pause_audio': 'Pausar audio',
        'pronunciation': 'Pronunciación',
        'telegram': 'Telegram',
        'connect_telegram': 'Conectar Telegram',
        'disconnect_telegram': 'Desconectar Telegram',
        'animated_pets': 'Mascotas animadas',
        'show_pets': 'Mostrar mascotas',
        'hide_pets': 'Ocultar mascotas',
        'study_studio': 'Estudio de aprendizaje',
        'creative_studio': 'Estudio creativo',
        'deep_research': 'Investigación profunda',
        'flashcards': 'Tarjetas de estudio',
        'quiz': 'Cuestionario',
        'notebook': 'Cuaderno',
        'whiteboard': 'Pizarra',
        'planner': 'Planificador',
        'calendar': 'Calendario',
        'reminders': 'Recordatorios',
        'goals': 'Objetivos',
        'timer': 'Temporizador',
        'achievements': 'Logros',
        'concise': 'Conciso',
        'detailed': 'Detallado',
        'formal': 'Formal',
        'casual': 'Informal',
        'compare_responses': 'Comparar respuestas',
        'custom_background': 'Fondo personalizado',
        'ambient_sounds': 'Sonidos ambientales',
        'ai_personality': 'Personalidad de IA',
        'zaki_world': 'Mundo ZAKI',
        'avatar': 'Avatar',
        'outfits': 'Atuendos',
        'mini_games': 'Minijuegos'},
 'it': {'welcome_back': 'Bentornato.',
        'sign_in_workspace': 'Accedi al tuo spazio personale.',
        'begin_journey': 'Inizia il tuo viaggio.',
        'create_personal': 'Crea il tuo account personale ZAKI AI.',
        'protected_email': 'Protetto dalla verifica tramite e-mail.',
        'back_login': "Torna all'accesso",
        'reset_intro': 'Inserisci il tuo indirizzo e-mail registrato. Ti invieremo un codice per reimpostare la '
                       'password in sicurezza.',
        'registered_email': 'Indirizzo e-mail registrato',
        'send_recovery': 'Invia codice di recupero',
        'expires_five': 'I codici scadono dopo 5 minuti.',
        'find_account': 'Trova il tuo account.',
        'backup_required': 'Il recupero richiede un indirizzo alternativo precedentemente verificato.',
        'recovery_unavailable': 'Il recupero non è ancora disponibile.',
        'recovery_future': 'Potrai recuperare il tuo indirizzo registrato tramite un indirizzo alternativo '
                           'verificato quando la funzione sarà disponibile.',
        'return_login': 'Torna alla pagina di accesso',
        'password_min': 'Utilizza almeno 12 caratteri.',
        'password_basic': 'Password di base',
        'password_fair': 'Password discreta',
        'password_good': 'Buona password',
        'password_strong': 'Password sicura',
        'passwords_match': 'Le password coincidono.',
        'account_verification': "Verifica dell'account",
        'signup_verify_intro': 'Sei a un passo dal tuo spazio IA personale.',
        'account_recovery': "Recupero dell'account",
        'reset_verify_intro': 'Verifica la tua identità e scegli una nuova password.',
        'secure_signin': 'Accesso sicuro',
        'check_inbox': 'Controlla la posta in arrivo.',
        'login_verify_intro': 'Inserisci il codice per accedere al tuo account in sicurezza.',
        'six_digits': 'Inserisci il codice di 6 cifre',
        'code_ready': 'Il codice è pronto per la verifica.',
        'all_digits': 'Inserisci tutte e sei le cifre.',
        'no_email': "Non hai ricevuto l'e-mail?",
        'spam_folder': 'Controlla anche la cartella spam.',
        'different_email': 'Usa un altro indirizzo e-mail',
        'never_share': 'Non condividere mai il codice di verifica.',
        'password_toggle': 'Mostra o nascondi password',
        'consent_read': 'Ho letto',
        'new_to_zaki': 'È la tua prima volta su ZAKI AI?',
        'digit': 'Cifra',
        'audio_message': 'Messaggio audio',
        'play_audio': 'Riproduci audio',
        'pause_audio': 'Metti in pausa',
        'pronunciation': 'Pronuncia',
        'telegram': 'Telegram',
        'connect_telegram': 'Collega Telegram',
        'disconnect_telegram': 'Scollega Telegram',
        'animated_pets': 'Animali animati',
        'show_pets': 'Mostra animali',
        'hide_pets': 'Nascondi animali',
        'study_studio': 'Studio di apprendimento',
        'creative_studio': 'Studio creativo',
        'deep_research': 'Ricerca approfondita',
        'flashcards': 'Schede di studio',
        'quiz': 'Quiz',
        'notebook': 'Taccuino',
        'whiteboard': 'Lavagna',
        'planner': 'Agenda',
        'calendar': 'Calendario',
        'reminders': 'Promemoria',
        'goals': 'Obiettivi',
        'timer': 'Timer',
        'achievements': 'Traguardi',
        'concise': 'Conciso',
        'detailed': 'Dettagliato',
        'formal': 'Formale',
        'casual': 'Informale',
        'compare_responses': 'Confronta risposte',
        'custom_background': 'Sfondo personalizzato',
        'ambient_sounds': 'Suoni ambientali',
        'ai_personality': 'Personalità IA',
        'zaki_world': 'Mondo ZAKI',
        'avatar': 'Avatar',
        'outfits': 'Abiti',
        'mini_games': 'Minigiochi'},
 'pt': {'welcome_back': 'Bem-vindo de volta.',
        'sign_in_workspace': 'Entre no seu espaço pessoal.',
        'begin_journey': 'Comece sua jornada.',
        'create_personal': 'Crie sua conta pessoal ZAKI AI.',
        'protected_email': 'Protegido por verificação de e-mail.',
        'back_login': 'Voltar ao login',
        'reset_intro': 'Digite seu e-mail cadastrado. Enviaremos um código para redefinir sua senha com '
                       'segurança.',
        'registered_email': 'E-mail cadastrado',
        'send_recovery': 'Enviar código de recuperação',
        'expires_five': 'Os códigos expiram após 5 minutos.',
        'find_account': 'Encontre sua conta.',
        'backup_required': 'A recuperação exige um e-mail alternativo previamente verificado.',
        'recovery_unavailable': 'A recuperação ainda não está disponível.',
        'recovery_future': 'Você poderá recuperar seu e-mail cadastrado usando um e-mail alternativo verificado '
                           'quando esse recurso estiver disponível.',
        'return_login': 'Retornar ao login',
        'password_min': 'Use pelo menos 12 caracteres.',
        'password_basic': 'Senha básica',
        'password_fair': 'Senha razoável',
        'password_good': 'Senha boa',
        'password_strong': 'Senha forte',
        'passwords_match': 'As senhas coincidem.',
        'account_verification': 'Verificação da conta',
        'signup_verify_intro': 'Você está um passo mais perto do seu espaço pessoal de IA.',
        'account_recovery': 'Recuperação da conta',
        'reset_verify_intro': 'Verifique sua identidade e escolha uma nova senha.',
        'secure_signin': 'Login seguro',
        'check_inbox': 'Verifique sua caixa de entrada.',
        'login_verify_intro': 'Digite o código para acessar sua conta com segurança.',
        'six_digits': 'Digite seu código de 6 dígitos',
        'code_ready': 'O código está pronto para verificação.',
        'all_digits': 'Digite todos os seis dígitos.',
        'no_email': 'Não recebeu o e-mail?',
        'spam_folder': 'Verifique também a pasta de spam.',
        'different_email': 'Usar outro endereço de e-mail',
        'never_share': 'Nunca compartilhe seu código de verificação.',
        'password_toggle': 'Mostrar ou ocultar senha',
        'consent_read': 'Li',
        'new_to_zaki': 'É novo no ZAKI AI?',
        'digit': 'Dígito',
        'audio_message': 'Mensagem de áudio',
        'play_audio': 'Reproduzir áudio',
        'pause_audio': 'Pausar áudio',
        'pronunciation': 'Pronúncia',
        'telegram': 'Telegram',
        'connect_telegram': 'Conectar Telegram',
        'disconnect_telegram': 'Desconectar Telegram',
        'animated_pets': 'Mascotes animados',
        'show_pets': 'Mostrar mascotes',
        'hide_pets': 'Ocultar mascotes',
        'study_studio': 'Estúdio de estudos',
        'creative_studio': 'Estúdio criativo',
        'deep_research': 'Pesquisa aprofundada',
        'flashcards': 'Cartões de estudo',
        'quiz': 'Questionário',
        'notebook': 'Caderno',
        'whiteboard': 'Quadro branco',
        'planner': 'Planejador',
        'calendar': 'Calendário',
        'reminders': 'Lembretes',
        'goals': 'Metas',
        'timer': 'Temporizador',
        'achievements': 'Conquistas',
        'concise': 'Conciso',
        'detailed': 'Detalhado',
        'formal': 'Formal',
        'casual': 'Informal',
        'compare_responses': 'Comparar respostas',
        'custom_background': 'Fundo personalizado',
        'ambient_sounds': 'Sons ambientes',
        'ai_personality': 'Personalidade da IA',
        'zaki_world': 'Mundo ZAKI',
        'avatar': 'Avatar',
        'outfits': 'Roupas',
        'mini_games': 'Minijogos'},
 'ru': {'welcome_back': 'С возвращением.',
        'sign_in_workspace': 'Войдите в своё личное рабочее пространство.',
        'begin_journey': 'Начните своё путешествие.',
        'create_personal': 'Создайте личный аккаунт ZAKI AI.',
        'protected_email': 'Защищено подтверждением электронной почты.',
        'back_login': 'Вернуться ко входу',
        'reset_intro': 'Введите зарегистрированный адрес электронной почты. Мы отправим код для безопасного '
                       'сброса пароля.',
        'registered_email': 'Зарегистрированный адрес электронной почты',
        'send_recovery': 'Отправить код восстановления',
        'expires_five': 'Коды действуют 5 минут.',
        'find_account': 'Найдите свой аккаунт.',
        'backup_required': 'Для восстановления необходим ранее подтверждённый резервный адрес.',
        'recovery_unavailable': 'Восстановление пока недоступно.',
        'recovery_future': 'Когда функция станет доступна, вы сможете восстановить зарегистрированный адрес через '
                           'подтверждённую резервную почту.',
        'return_login': 'Вернуться на страницу входа',
        'password_min': 'Используйте не менее 12 символов.',
        'password_basic': 'Простой пароль',
        'password_fair': 'Средний пароль',
        'password_good': 'Хороший пароль',
        'password_strong': 'Надёжный пароль',
        'passwords_match': 'Пароли совпадают.',
        'account_verification': 'Подтверждение аккаунта',
        'signup_verify_intro': 'Вы на шаг ближе к своему личному пространству ИИ.',
        'account_recovery': 'Восстановление аккаунта',
        'reset_verify_intro': 'Подтвердите личность и выберите новый пароль.',
        'secure_signin': 'Безопасный вход',
        'check_inbox': 'Проверьте входящие сообщения.',
        'login_verify_intro': 'Введите код для безопасного доступа к аккаунту.',
        'six_digits': 'Введите шестизначный код',
        'code_ready': 'Код готов к проверке.',
        'all_digits': 'Введите все шесть цифр.',
        'no_email': 'Не получили письмо?',
        'spam_folder': 'Проверьте также папку спама.',
        'different_email': 'Использовать другой адрес',
        'never_share': 'Никому не сообщайте код подтверждения.',
        'password_toggle': 'Показать или скрыть пароль',
        'consent_read': 'Я ознакомился с документом:',
        'new_to_zaki': 'Впервые в ZAKI AI?',
        'digit': 'Цифра',
        'audio_message': 'Аудиосообщение',
        'play_audio': 'Воспроизвести аудио',
        'pause_audio': 'Пауза',
        'pronunciation': 'Произношение',
        'telegram': 'Telegram',
        'connect_telegram': 'Подключить Telegram',
        'disconnect_telegram': 'Отключить Telegram',
        'animated_pets': 'Анимированные питомцы',
        'show_pets': 'Показать питомцев',
        'hide_pets': 'Скрыть питомцев',
        'study_studio': 'Учебная студия',
        'creative_studio': 'Творческая студия',
        'deep_research': 'Глубокое исследование',
        'flashcards': 'Учебные карточки',
        'quiz': 'Викторина',
        'notebook': 'Блокнот',
        'whiteboard': 'Доска',
        'planner': 'Планировщик',
        'calendar': 'Календарь',
        'reminders': 'Напоминания',
        'goals': 'Цели',
        'timer': 'Таймер',
        'achievements': 'Достижения',
        'concise': 'Кратко',
        'detailed': 'Подробно',
        'formal': 'Формально',
        'casual': 'Неформально',
        'compare_responses': 'Сравнить ответы',
        'custom_background': 'Свой фон',
        'ambient_sounds': 'Фоновые звуки',
        'ai_personality': 'Личность ИИ',
        'zaki_world': 'Мир ZAKI',
        'avatar': 'Аватар',
        'outfits': 'Наряды',
        'mini_games': 'Мини-игры'},
 'zh': {'welcome_back': '欢迎回来。',
        'sign_in_workspace': '登录你的个人工作空间。',
        'begin_journey': '开启你的旅程。',
        'create_personal': '创建你的个人 ZAKI AI 账户。',
        'protected_email': '通过电子邮件验证提供保护。',
        'back_login': '返回登录',
        'reset_intro': '输入注册的电子邮件地址。我们将发送验证码，帮助你安全地重置密码。',
        'registered_email': '已注册的电子邮件地址',
        'send_recovery': '发送恢复验证码',
        'expires_five': '验证码将在5分钟后失效。',
        'find_account': '找回你的账户。',
        'backup_required': '账户恢复需要事先验证过的备用邮箱。',
        'recovery_unavailable': '账户恢复功能暂不可用。',
        'recovery_future': '此功能上线后，你可以通过已验证的备用邮箱找回注册邮箱。',
        'return_login': '返回登录页面',
        'password_min': '请至少使用12个字符。',
        'password_basic': '基础密码',
        'password_fair': '一般密码',
        'password_good': '良好密码',
        'password_strong': '强密码',
        'passwords_match': '两次输入的密码一致。',
        'account_verification': '账户验证',
        'signup_verify_intro': '距离你的个人 AI 工作空间又近了一步。',
        'account_recovery': '账户恢复',
        'reset_verify_intro': '验证你的身份并设置新密码。',
        'secure_signin': '安全登录',
        'check_inbox': '请检查你的收件箱。',
        'login_verify_intro': '输入验证码以安全访问你的账户。',
        'six_digits': '输入6位验证码',
        'code_ready': '验证码已准备好验证。',
        'all_digits': '请输入全部6位数字。',
        'no_email': '没有收到电子邮件？',
        'spam_folder': '请同时检查垃圾邮件文件夹。',
        'different_email': '使用其他电子邮件地址',
        'never_share': '请勿向任何人透露验证码。',
        'password_toggle': '显示或隐藏密码',
        'consent_read': '我已阅读',
        'new_to_zaki': '第一次使用 ZAKI AI？',
        'digit': '数字',
        'audio_message': '语音消息',
        'play_audio': '播放音频',
        'pause_audio': '暂停音频',
        'pronunciation': '发音',
        'telegram': 'Telegram',
        'connect_telegram': '连接 Telegram',
        'disconnect_telegram': '断开 Telegram',
        'animated_pets': '动画宠物',
        'show_pets': '显示宠物',
        'hide_pets': '隐藏宠物',
        'study_studio': '学习工作室',
        'creative_studio': '创意工作室',
        'deep_research': '深度研究',
        'flashcards': '学习卡片',
        'quiz': '测验',
        'notebook': '笔记本',
        'whiteboard': '白板',
        'planner': '计划工具',
        'calendar': '日历',
        'reminders': '提醒',
        'goals': '目标',
        'timer': '计时器',
        'achievements': '成就',
        'concise': '简洁',
        'detailed': '详细',
        'formal': '正式',
        'casual': '随意',
        'compare_responses': '比较回答',
        'custom_background': '自定义背景',
        'ambient_sounds': '环境音效',
        'ai_personality': 'AI 个性',
        'zaki_world': 'ZAKI 世界',
        'avatar': '头像',
        'outfits': '服装',
        'mini_games': '小游戏'},
 'ja': {'welcome_back': 'おかえりなさい。',
        'sign_in_workspace': 'あなた専用のワークスペースにログインしてください。',
        'begin_journey': '新しい旅を始めましょう。',
        'create_personal': 'あなた専用の ZAKI AI アカウントを作成しましょう。',
        'protected_email': 'メール認証で保護されています。',
        'back_login': 'ログインに戻る',
        'reset_intro': '登録済みのメールアドレスを入力してください。安全にパスワードを再設定するための認証コードを送信します。',
        'registered_email': '登録済みメールアドレス',
        'send_recovery': '復旧コードを送信',
        'expires_five': '認証コードは5分後に無効になります。',
        'find_account': 'アカウントを見つける。',
        'backup_required': '復旧には事前に認証された予備のメールアドレスが必要です。',
        'recovery_unavailable': '復旧機能はまだ利用できません。',
        'recovery_future': 'この機能が利用可能になると、認証済みの予備メールアドレスで登録済みアドレスを確認できます。',
        'return_login': 'ログイン画面に戻る',
        'password_min': '12文字以上を使用してください。',
        'password_basic': '基本的なパスワード',
        'password_fair': '普通のパスワード',
        'password_good': '良好なパスワード',
        'password_strong': '強力なパスワード',
        'passwords_match': 'パスワードが一致しています。',
        'account_verification': 'アカウント認証',
        'signup_verify_intro': 'あなた専用のAIワークスペースまであと一歩です。',
        'account_recovery': 'アカウントの復旧',
        'reset_verify_intro': '本人確認を行い、新しいパスワードを設定してください。',
        'secure_signin': '安全なログイン',
        'check_inbox': '受信トレイを確認してください。',
        'login_verify_intro': '認証コードを入力して安全にアカウントへアクセスしてください。',
        'six_digits': '6桁のコードを入力',
        'code_ready': 'コードを確認できます。',
        'all_digits': '6桁すべてを入力してください。',
        'no_email': 'メールが届きませんか？',
        'spam_folder': '迷惑メールフォルダーも確認してください。',
        'different_email': '別のメールアドレスを使用',
        'never_share': '認証コードは誰にも教えないでください。',
        'password_toggle': 'パスワードを表示または非表示',
        'consent_read': '以下を読みました：',
        'new_to_zaki': 'ZAKI AI は初めてですか？',
        'digit': '桁',
        'audio_message': '音声メッセージ',
        'play_audio': '音声を再生',
        'pause_audio': '音声を一時停止',
        'pronunciation': '発音',
        'telegram': 'Telegram',
        'connect_telegram': 'Telegramを連携',
        'disconnect_telegram': 'Telegramの連携を解除',
        'animated_pets': 'アニメーションペット',
        'show_pets': 'ペットを表示',
        'hide_pets': 'ペットを非表示',
        'study_studio': '学習スタジオ',
        'creative_studio': 'クリエイティブスタジオ',
        'deep_research': '詳細リサーチ',
        'flashcards': 'フラッシュカード',
        'quiz': 'クイズ',
        'notebook': 'ノート',
        'whiteboard': 'ホワイトボード',
        'planner': 'プランナー',
        'calendar': 'カレンダー',
        'reminders': 'リマインダー',
        'goals': '目標',
        'timer': 'タイマー',
        'achievements': '実績',
        'concise': '簡潔',
        'detailed': '詳細',
        'formal': 'フォーマル',
        'casual': 'カジュアル',
        'compare_responses': '回答を比較',
        'custom_background': 'カスタム背景',
        'ambient_sounds': '環境音',
        'ai_personality': 'AIの性格',
        'zaki_world': 'ZAKIワールド',
        'avatar': 'アバター',
        'outfits': '衣装',
        'mini_games': 'ミニゲーム'},
 'ko': {'welcome_back': '다시 오신 것을 환영합니다.',
        'sign_in_workspace': '개인 작업 공간에 로그인하세요.',
        'begin_journey': '새로운 여정을 시작하세요.',
        'create_personal': '나만의 ZAKI AI 계정을 만드세요.',
        'protected_email': '이메일 인증으로 보호됩니다.',
        'back_login': '로그인으로 돌아가기',
        'reset_intro': '등록된 이메일 주소를 입력하세요. 안전한 비밀번호 재설정을 위한 인증 코드를 보내드립니다.',
        'registered_email': '등록된 이메일 주소',
        'send_recovery': '복구 코드 보내기',
        'expires_five': '인증 코드는 5분 후에 만료됩니다.',
        'find_account': '계정을 찾으세요.',
        'backup_required': '계정 복구에는 이전에 인증된 보조 이메일 주소가 필요합니다.',
        'recovery_unavailable': '복구 기능은 아직 사용할 수 없습니다.',
        'recovery_future': '이 기능이 제공되면 인증된 보조 이메일로 등록된 이메일 주소를 복구할 수 있습니다.',
        'return_login': '로그인 화면으로 돌아가기',
        'password_min': '최소 12자를 사용하세요.',
        'password_basic': '기본 비밀번호',
        'password_fair': '보통 비밀번호',
        'password_good': '양호한 비밀번호',
        'password_strong': '강력한 비밀번호',
        'passwords_match': '비밀번호가 일치합니다.',
        'account_verification': '계정 인증',
        'signup_verify_intro': '나만의 AI 작업 공간에 한 걸음 더 가까워졌습니다.',
        'account_recovery': '계정 복구',
        'reset_verify_intro': '본인 확인 후 새로운 비밀번호를 설정하세요.',
        'secure_signin': '안전한 로그인',
        'check_inbox': '받은편지함을 확인하세요.',
        'login_verify_intro': '인증 코드를 입력하여 계정에 안전하게 접속하세요.',
        'six_digits': '6자리 코드 입력',
        'code_ready': '코드를 인증할 준비가 되었습니다.',
        'all_digits': '6자리를 모두 입력하세요.',
        'no_email': '이메일을 받지 못하셨나요?',
        'spam_folder': '스팸 메일함도 확인하세요.',
        'different_email': '다른 이메일 주소 사용',
        'never_share': '인증 코드를 다른 사람과 공유하지 마세요.',
        'password_toggle': '비밀번호 표시 또는 숨기기',
        'consent_read': '다음 내용을 읽었습니다:',
        'new_to_zaki': 'ZAKI AI가 처음이신가요?',
        'digit': '숫자',
        'audio_message': '음성 메시지',
        'play_audio': '오디오 재생',
        'pause_audio': '오디오 일시 정지',
        'pronunciation': '발음',
        'telegram': 'Telegram',
        'connect_telegram': 'Telegram 연결',
        'disconnect_telegram': 'Telegram 연결 해제',
        'animated_pets': '움직이는 반려동물',
        'show_pets': '반려동물 표시',
        'hide_pets': '반려동물 숨기기',
        'study_studio': '학습 스튜디오',
        'creative_studio': '창작 스튜디오',
        'deep_research': '심층 연구',
        'flashcards': '학습 카드',
        'quiz': '퀴즈',
        'notebook': '노트',
        'whiteboard': '화이트보드',
        'planner': '플래너',
        'calendar': '캘린더',
        'reminders': '알림',
        'goals': '목표',
        'timer': '타이머',
        'achievements': '업적',
        'concise': '간결하게',
        'detailed': '자세하게',
        'formal': '격식 있게',
        'casual': '편하게',
        'compare_responses': '답변 비교',
        'custom_background': '사용자 지정 배경',
        'ambient_sounds': '환경음',
        'ai_personality': 'AI 성격',
        'zaki_world': 'ZAKI 월드',
        'avatar': '아바타',
        'outfits': '의상',
        'mini_games': '미니게임'},
 'hi': {'welcome_back': 'फिर से स्वागत है।',
        'sign_in_workspace': 'अपने निजी कार्यक्षेत्र में लॉग इन करें।',
        'begin_journey': 'अपनी यात्रा शुरू करें।',
        'create_personal': 'अपना निजी ZAKI AI खाता बनाएँ।',
        'protected_email': 'ईमेल सत्यापन द्वारा सुरक्षित।',
        'back_login': 'लॉगिन पर वापस जाएँ',
        'reset_intro': 'अपना पंजीकृत ईमेल दर्ज करें। हम सुरक्षित रूप से पासवर्ड रीसेट करने के लिए सत्यापन कोड '
                       'भेजेंगे।',
        'registered_email': 'पंजीकृत ईमेल पता',
        'send_recovery': 'रिकवरी कोड भेजें',
        'expires_five': 'सत्यापन कोड 5 मिनट बाद समाप्त हो जाते हैं।',
        'find_account': 'अपना खाता खोजें।',
        'backup_required': 'खाता पुनर्प्राप्ति के लिए पहले से सत्यापित वैकल्पिक ईमेल आवश्यक है।',
        'recovery_unavailable': 'पुनर्प्राप्ति अभी उपलब्ध नहीं है।',
        'recovery_future': 'यह सुविधा उपलब्ध होने पर आप सत्यापित वैकल्पिक ईमेल से अपना पंजीकृत ईमेल पुनर्प्राप्त '
                           'कर सकेंगे।',
        'return_login': 'लॉगिन पर लौटें',
        'password_min': 'कम से कम 12 अक्षरों का उपयोग करें।',
        'password_basic': 'साधारण पासवर्ड',
        'password_fair': 'मध्यम पासवर्ड',
        'password_good': 'अच्छा पासवर्ड',
        'password_strong': 'मजबूत पासवर्ड',
        'passwords_match': 'पासवर्ड मेल खाते हैं।',
        'account_verification': 'खाता सत्यापन',
        'signup_verify_intro': 'आप अपने निजी AI कार्यक्षेत्र के एक कदम और करीब हैं।',
        'account_recovery': 'खाता पुनर्प्राप्ति',
        'reset_verify_intro': 'अपनी पहचान सत्यापित करें और नया पासवर्ड चुनें।',
        'secure_signin': 'सुरक्षित लॉगिन',
        'check_inbox': 'अपना इनबॉक्स देखें।',
        'login_verify_intro': 'अपने खाते में सुरक्षित प्रवेश के लिए सत्यापन कोड दर्ज करें।',
        'six_digits': 'अपना 6 अंकों का कोड दर्ज करें',
        'code_ready': 'कोड सत्यापन के लिए तैयार है।',
        'all_digits': 'सभी छह अंक दर्ज करें।',
        'no_email': 'ईमेल नहीं मिला?',
        'spam_folder': 'स्पैम फ़ोल्डर भी देखें।',
        'different_email': 'दूसरा ईमेल पता उपयोग करें',
        'never_share': 'अपना सत्यापन कोड किसी से साझा न करें।',
        'password_toggle': 'पासवर्ड दिखाएँ या छिपाएँ',
        'consent_read': 'मैंने यह पढ़ लिया है:',
        'new_to_zaki': 'ZAKI AI पर नए हैं?',
        'digit': 'अंक',
        'audio_message': 'ऑडियो संदेश',
        'play_audio': 'ऑडियो चलाएँ',
        'pause_audio': 'ऑडियो रोकें',
        'pronunciation': 'उच्चारण',
        'telegram': 'Telegram',
        'connect_telegram': 'Telegram जोड़ें',
        'disconnect_telegram': 'Telegram हटाएँ',
        'animated_pets': 'एनिमेटेड पालतू जानवर',
        'show_pets': 'पालतू जानवर दिखाएँ',
        'hide_pets': 'पालतू जानवर छिपाएँ',
        'study_studio': 'अध्ययन स्टूडियो',
        'creative_studio': 'रचनात्मक स्टूडियो',
        'deep_research': 'गहन शोध',
        'flashcards': 'फ्लैशकार्ड',
        'quiz': 'प्रश्नोत्तरी',
        'notebook': 'नोटबुक',
        'whiteboard': 'व्हाइटबोर्ड',
        'planner': 'योजना उपकरण',
        'calendar': 'कैलेंडर',
        'reminders': 'अनुस्मारक',
        'goals': 'लक्ष्य',
        'timer': 'टाइमर',
        'achievements': 'उपलब्धियाँ',
        'concise': 'संक्षिप्त',
        'detailed': 'विस्तृत',
        'formal': 'औपचारिक',
        'casual': 'अनौपचारिक',
        'compare_responses': 'उत्तर की तुलना करें',
        'custom_background': 'कस्टम पृष्ठभूमि',
        'ambient_sounds': 'परिवेश ध्वनियाँ',
        'ai_personality': 'AI व्यक्तित्व',
        'zaki_world': 'ZAKI दुनिया',
        'avatar': 'अवतार',
        'outfits': 'पोशाकें',
        'mini_games': 'मिनी गेम'},
 'ur': {'welcome_back': 'دوبارہ خوش آمدید۔',
        'sign_in_workspace': 'اپنے ذاتی ورک اسپیس میں لاگ ان کریں۔',
        'begin_journey': 'اپنا سفر شروع کریں۔',
        'create_personal': 'اپنا ذاتی ZAKI AI اکاؤنٹ بنائیں۔',
        'protected_email': 'ای میل کی تصدیق کے ذریعے محفوظ۔',
        'back_login': 'لاگ ان پر واپس جائیں',
        'reset_intro': 'اپنا رجسٹرڈ ای میل پتہ درج کریں۔ ہم پاس ورڈ محفوظ طریقے سے تبدیل کرنے کے لیے تصدیقی کوڈ '
                       'بھیجیں گے۔',
        'registered_email': 'رجسٹرڈ ای میل پتہ',
        'send_recovery': 'ریکوری کوڈ بھیجیں',
        'expires_five': 'تصدیقی کوڈ 5 منٹ بعد ختم ہو جاتے ہیں۔',
        'find_account': 'اپنا اکاؤنٹ تلاش کریں۔',
        'backup_required': 'اکاؤنٹ کی بازیابی کے لیے پہلے سے تصدیق شدہ متبادل ای میل ضروری ہے۔',
        'recovery_unavailable': 'بازیابی ابھی دستیاب نہیں ہے۔',
        'recovery_future': 'یہ سہولت دستیاب ہونے پر آپ تصدیق شدہ متبادل ای میل سے اپنا رجسٹرڈ ای میل بازیاب کر '
                           'سکیں گے۔',
        'return_login': 'لاگ ان پر واپس جائیں',
        'password_min': 'کم از کم 12 حروف استعمال کریں۔',
        'password_basic': 'بنیادی پاس ورڈ',
        'password_fair': 'درمیانہ پاس ورڈ',
        'password_good': 'اچھا پاس ورڈ',
        'password_strong': 'مضبوط پاس ورڈ',
        'passwords_match': 'پاس ورڈ ایک جیسے ہیں۔',
        'account_verification': 'اکاؤنٹ کی تصدیق',
        'signup_verify_intro': 'آپ اپنے ذاتی AI ورک اسپیس کے ایک قدم اور قریب ہیں۔',
        'account_recovery': 'اکاؤنٹ کی بازیابی',
        'reset_verify_intro': 'اپنی شناخت کی تصدیق کریں اور نیا پاس ورڈ منتخب کریں۔',
        'secure_signin': 'محفوظ لاگ ان',
        'check_inbox': 'اپنا ان باکس دیکھیں۔',
        'login_verify_intro': 'اپنے اکاؤنٹ تک محفوظ رسائی کے لیے تصدیقی کوڈ درج کریں۔',
        'six_digits': 'اپنا 6 ہندسوں کا کوڈ درج کریں',
        'code_ready': 'کوڈ تصدیق کے لیے تیار ہے۔',
        'all_digits': 'تمام چھ ہندسے درج کریں۔',
        'no_email': 'ای میل موصول نہیں ہوئی؟',
        'spam_folder': 'اسپیم فولڈر بھی دیکھیں۔',
        'different_email': 'دوسرا ای میل پتہ استعمال کریں',
        'never_share': 'اپنا تصدیقی کوڈ کسی کے ساتھ شیئر نہ کریں۔',
        'password_toggle': 'پاس ورڈ دکھائیں یا چھپائیں',
        'consent_read': 'میں نے پڑھ لیا ہے:',
        'new_to_zaki': 'ZAKI AI پر نئے ہیں؟',
        'digit': 'ہندسہ',
        'audio_message': 'آڈیو پیغام',
        'play_audio': 'آڈیو چلائیں',
        'pause_audio': 'آڈیو روکیں',
        'pronunciation': 'تلفظ',
        'telegram': 'Telegram',
        'connect_telegram': 'Telegram منسلک کریں',
        'disconnect_telegram': 'Telegram کا رابطہ ختم کریں',
        'animated_pets': 'متحرک پالتو جانور',
        'show_pets': 'پالتو جانور دکھائیں',
        'hide_pets': 'پالتو جانور چھپائیں',
        'study_studio': 'مطالعہ اسٹوڈیو',
        'creative_studio': 'تخلیقی اسٹوڈیو',
        'deep_research': 'گہری تحقیق',
        'flashcards': 'فلیش کارڈز',
        'quiz': 'کوئز',
        'notebook': 'نوٹ بک',
        'whiteboard': 'وائٹ بورڈ',
        'planner': 'منصوبہ ساز',
        'calendar': 'کیلنڈر',
        'reminders': 'یاد دہانیاں',
        'goals': 'اہداف',
        'timer': 'ٹائمر',
        'achievements': 'کامیابیاں',
        'concise': 'مختصر',
        'detailed': 'تفصیلی',
        'formal': 'رسمی',
        'casual': 'غیر رسمی',
        'compare_responses': 'جوابات کا موازنہ',
        'custom_background': 'پسندیدہ پس منظر',
        'ambient_sounds': 'ماحول کی آوازیں',
        'ai_personality': 'AI شخصیت',
        'zaki_world': 'ZAKI کی دنیا',
        'avatar': 'اوتار',
        'outfits': 'لباس',
        'mini_games': 'چھوٹے کھیل'},
 'fa': {'welcome_back': 'خوش آمدید.',
        'sign_in_workspace': 'وارد فضای کاری شخصی خود شوید.',
        'begin_journey': 'سفر خود را آغاز کنید.',
        'create_personal': 'حساب شخصی ZAKI AI خود را ایجاد کنید.',
        'protected_email': 'محافظت\u200cشده با تأیید ایمیل.',
        'back_login': 'بازگشت به ورود',
        'reset_intro': 'نشانی ایمیل ثبت\u200cشده خود را وارد کنید. برای بازنشانی امن گذرواژه، کد تأیید ارسال '
                       'می\u200cکنیم.',
        'registered_email': 'نشانی ایمیل ثبت\u200cشده',
        'send_recovery': 'ارسال کد بازیابی',
        'expires_five': 'کدهای تأیید پس از ۵ دقیقه منقضی می\u200cشوند.',
        'find_account': 'حساب خود را پیدا کنید.',
        'backup_required': 'بازیابی حساب به ایمیل پشتیبان از پیش تأییدشده نیاز دارد.',
        'recovery_unavailable': 'بازیابی هنوز در دسترس نیست.',
        'recovery_future': 'پس از ارائه این قابلیت می\u200cتوانید ایمیل ثبت\u200cشده خود را از طریق ایمیل پشتیبان '
                           'تأییدشده بازیابی کنید.',
        'return_login': 'بازگشت به صفحه ورود',
        'password_min': 'حداقل از ۱۲ نویسه استفاده کنید.',
        'password_basic': 'گذرواژه ساده',
        'password_fair': 'گذرواژه متوسط',
        'password_good': 'گذرواژه خوب',
        'password_strong': 'گذرواژه قوی',
        'passwords_match': 'گذرواژه\u200cها مطابقت دارند.',
        'account_verification': 'تأیید حساب',
        'signup_verify_intro': 'یک قدم به فضای کاری شخصی هوش مصنوعی خود نزدیک\u200cتر شده\u200cاید.',
        'account_recovery': 'بازیابی حساب',
        'reset_verify_intro': 'هویت خود را تأیید کرده و گذرواژه جدید انتخاب کنید.',
        'secure_signin': 'ورود امن',
        'check_inbox': 'صندوق ورودی خود را بررسی کنید.',
        'login_verify_intro': 'برای دسترسی امن به حساب، کد تأیید را وارد کنید.',
        'six_digits': 'کد شش\u200cرقمی خود را وارد کنید',
        'code_ready': 'کد آماده تأیید است.',
        'all_digits': 'هر شش رقم را وارد کنید.',
        'no_email': 'ایمیل را دریافت نکردید؟',
        'spam_folder': 'پوشه هرزنامه را نیز بررسی کنید.',
        'different_email': 'استفاده از نشانی ایمیل دیگر',
        'never_share': 'هرگز کد تأیید خود را با کسی به اشتراک نگذارید.',
        'password_toggle': 'نمایش یا پنهان کردن گذرواژه',
        'consent_read': 'این مورد را خوانده\u200cام:',
        'new_to_zaki': 'در ZAKI AI تازه\u200cوارد هستید؟',
        'digit': 'رقم',
        'audio_message': 'پیام صوتی',
        'play_audio': 'پخش صدا',
        'pause_audio': 'توقف موقت صدا',
        'pronunciation': 'تلفظ',
        'telegram': 'تلگرام',
        'connect_telegram': 'اتصال تلگرام',
        'disconnect_telegram': 'قطع اتصال تلگرام',
        'animated_pets': 'حیوانات خانگی متحرک',
        'show_pets': 'نمایش حیوانات',
        'hide_pets': 'پنهان کردن حیوانات',
        'study_studio': 'استودیوی مطالعه',
        'creative_studio': 'استودیوی خلاقیت',
        'deep_research': 'پژوهش عمیق',
        'flashcards': 'فلش\u200cکارت',
        'quiz': 'آزمون',
        'notebook': 'دفترچه یادداشت',
        'whiteboard': 'تخته سفید',
        'planner': 'برنامه\u200cریز',
        'calendar': 'تقویم',
        'reminders': 'یادآوری\u200cها',
        'goals': 'اهداف',
        'timer': 'زمان\u200cسنج',
        'achievements': 'دستاوردها',
        'concise': 'مختصر',
        'detailed': 'مفصل',
        'formal': 'رسمی',
        'casual': 'غیررسمی',
        'compare_responses': 'مقایسه پاسخ\u200cها',
        'custom_background': 'پس\u200cزمینه سفارشی',
        'ambient_sounds': 'صداهای محیطی',
        'ai_personality': 'شخصیت هوش مصنوعی',
        'zaki_world': 'دنیای ZAKI',
        'avatar': 'آواتار',
        'outfits': 'لباس\u200cها',
        'mini_games': 'بازی\u200cهای کوچک'}}

for _language in LANGUAGES:
    TRANSLATIONS[_language].update(_LOCALIZED_UPGRADE[_language])
validate_translations()



# Chat prompt starters and help label — all 15 languages.
_CHAT_STARTER_KEYS = ('starter_general_1', 'starter_general_2', 'starter_general_3', 'starter_study_1', 'starter_study_2', 'starter_study_3', 'starter_coding_1', 'starter_coding_2', 'starter_coding_3', 'starter_writing_1', 'starter_writing_2', 'starter_writing_3', 'starter_creative_1', 'starter_creative_2', 'starter_creative_3', 'starter_research_1', 'starter_research_2', 'starter_research_3', 'starter_language_1', 'starter_language_2', 'starter_language_3', 'help')
_CHAT_STARTER_VALUES = {'en': 'Explain something interesting|Help me organize my day|Compare two different ideas|Teach me a difficult '
       'concept|Create a practice exam|Test my understanding|Help me debug my code|Explain an algorithm|Write code '
       'with edge cases|Improve my writing|Write a professional email|Give me two versions of an introduction|Create a '
       'mood and color palette|Brainstorm creative ideas|Design an image concept|Research a topic with reliable '
       'sources|Compare recent studies|Create a referenced research summary|Practice English conversation|Correct my '
       'grammar|Teach me useful vocabulary|Help',
 'ar': 'اشرح لي شيئًا ممتعًا|ساعدني في تنظيم يومي|قارن بين فكرتين مختلفتين|علّمني مفهومًا صعبًا|أنشئ اختبارًا '
       'تدريبيًا|اختبر مدى فهمي|ساعدني في تصحيح أخطاء الكود|اشرح خوارزمية|اكتب كودًا يراعي الحالات الحدية|حسّن أسلوبي '
       'في الكتابة|اكتب بريدًا إلكترونيًا احترافيًا|أعطني نسختين من مقدمة|أنشئ لوحة للأجواء والألوان|اقترح أفكارًا '
       'إبداعية|صمّم فكرة لصورة|ابحث في موضوع باستخدام مصادر موثوقة|قارن بين الدراسات الحديثة|أنشئ ملخصًا بحثيًا '
       'موثقًا بالمراجع|تدرّب معي على المحادثة بالإنجليزية|صحّح أخطائي النحوية|علّمني مفردات مفيدة|المساعدة',
 'tr': 'İlginç bir şey açıkla|Günümü düzenlememe yardım et|İki farklı fikri karşılaştır|Bana zor bir kavram öğret|Bir '
       'deneme sınavı hazırla|Anlayıp anlamadığımı test et|Kodumdaki hataları bulmama yardım et|Bir algoritmayı '
       'açıkla|Sınır durumlarını kapsayan kod yaz|Yazımı geliştir|Profesyonel bir e-posta yaz|Bir girişin iki farklı '
       'versiyonunu ver|Bir atmosfer ve renk paleti oluştur|Yaratıcı fikirler üret|Bir görsel konsepti '
       'tasarla|Güvenilir kaynaklarla bir konuyu araştır|Güncel çalışmaları karşılaştır|Kaynakçalı bir araştırma özeti '
       'hazırla|İngilizce konuşma pratiği yapalım|Dil bilgisi hatalarımı düzelt|Bana yararlı kelimeler öğret|Yardım',
 'de': 'Erkläre mir etwas Interessantes|Hilf mir, meinen Tag zu organisieren|Vergleiche zwei verschiedene '
       'Ideen|Erkläre mir ein schwieriges Konzept|Erstelle eine Übungsprüfung|Teste mein Verständnis|Hilf mir, Fehler '
       'in meinem Code zu finden|Erkläre einen Algorithmus|Schreibe Code, der Grenzfälle berücksichtigt|Verbessere '
       'meinen Schreibstil|Schreibe eine professionelle E-Mail|Gib mir zwei Varianten einer Einleitung|Erstelle eine '
       'Stimmungs- und Farbpalette|Sammle kreative Ideen|Entwirf ein Bildkonzept|Recherchiere ein Thema mit '
       'zuverlässigen Quellen|Vergleiche aktuelle Studien|Erstelle eine Forschungszusammenfassung mit Quellen|Übe mit '
       'mir englische Konversation|Korrigiere meine Grammatik|Bringe mir nützliche Wörter bei|Hilfe',
 'fr': 'Explique-moi quelque chose d’intéressant|Aide-moi à organiser ma journée|Compare deux idées '
       'différentes|Explique-moi un concept difficile|Crée un examen blanc|Teste ma compréhension|Aide-moi à déboguer '
       'mon code|Explique un algorithme|Écris du code qui gère les cas limites|Améliore mon style d’écriture|Rédige un '
       'e-mail professionnel|Propose deux versions d’une introduction|Crée une ambiance et une palette de '
       'couleurs|Propose des idées créatives|Conçois un concept d’image|Étudie un sujet avec des sources '
       'fiables|Compare des études récentes|Crée une synthèse de recherche avec des références|Pratiquons la '
       'conversation en anglais|Corrige ma grammaire|Apprends-moi du vocabulaire utile|Aide',
 'es': 'Explícame algo interesante|Ayúdame a organizar mi día|Compara dos ideas diferentes|Enséñame un concepto '
       'difícil|Crea un examen de práctica|Pon a prueba mi comprensión|Ayúdame a depurar mi código|Explica un '
       'algoritmo|Escribe código que contemple casos límite|Mejora mi escritura|Redacta un correo profesional|Dame dos '
       'versiones de una introducción|Crea una ambientación y una paleta de colores|Propón ideas creativas|Diseña un '
       'concepto de imagen|Investiga un tema con fuentes fiables|Compara estudios recientes|Crea un resumen de '
       'investigación con referencias|Practiquemos conversación en inglés|Corrige mi gramática|Enséñame vocabulario '
       'útil|Ayuda',
 'it': 'Spiegami qualcosa di interessante|Aiutami a organizzare la giornata|Confronta due idee diverse|Insegnami un '
       'concetto difficile|Crea una prova di esame|Verifica la mia comprensione|Aiutami a correggere gli errori nel '
       'codice|Spiega un algoritmo|Scrivi codice che gestisca i casi limite|Migliora il mio stile di scrittura|Scrivi '
       'un’e-mail professionale|Dammi due versioni di un’introduzione|Crea un’atmosfera e una palette di '
       'colori|Proponi idee creative|Progetta un concept per un’immagine|Fai ricerche su un tema con fonti '
       'affidabili|Confronta studi recenti|Crea una sintesi della ricerca con riferimenti|Facciamo pratica di '
       'conversazione in inglese|Correggi la mia grammatica|Insegnami parole utili|Aiuto',
 'pt': 'Explique algo interessante|Ajude-me a organizar meu dia|Compare duas ideias diferentes|Ensine-me um conceito '
       'difícil|Crie uma prova simulada|Teste minha compreensão|Ajude-me a depurar meu código|Explique um '
       'algoritmo|Escreva código que trate casos extremos|Melhore minha escrita|Escreva um e-mail profissional|Dê-me '
       'duas versões de uma introdução|Crie uma atmosfera e uma paleta de cores|Sugira ideias criativas|Crie um '
       'conceito de imagem|Pesquise um tema com fontes confiáveis|Compare estudos recentes|Crie um resumo de pesquisa '
       'com referências|Vamos praticar conversação em inglês|Corrija minha gramática|Ensine-me vocabulário útil|Ajuda',
 'ru': 'Расскажи мне что-нибудь интересное|Помоги мне организовать день|Сравни две разные идеи|Объясни мне сложное '
       'понятие|Составь пробный экзамен|Проверь моё понимание|Помоги найти ошибки в моём коде|Объясни алгоритм|Напиши '
       'код с учётом граничных случаев|Улучши мой стиль письма|Напиши деловое электронное письмо|Предложи два варианта '
       'введения|Подбери настроение и цветовую палитру|Предложи творческие идеи|Разработай концепцию '
       'изображения|Исследуй тему с использованием надёжных источников|Сравни недавние исследования|Подготовь обзор '
       'исследования со ссылками|Давай практиковать разговорный английский|Исправь мои грамматические ошибки|Научи '
       'меня полезной лексике|Помощь',
 'zh': '给我讲一件有趣的事|帮我安排今天的日程|比较两种不同的想法|教我一个难懂的概念|创建一份模拟试卷|测试我的理解程度|帮我调试代码|解释一个算法|编写考虑边界情况的代码|改进我的写作|写一封专业邮件|给我两个版本的引言|创建氛围和配色方案|构思创意点子|设计一个图像概念|使用可靠来源研究一个主题|比较近期研究|创建附参考文献的研究摘要|练习英语口语对话|纠正我的语法|教我实用词汇|帮助',
 'ja': '何か面白いことを教えて|一日の予定を整理するのを手伝って|異なる2つのアイデアを比較して|難しい概念を教えて|模擬試験を作って|私の理解度を確認して|コードのデバッグを手伝って|アルゴリズムを説明して|境界条件を考慮したコードを書いて|文章を改善して|ビジネスメールを書いて|導入文を2通り提案して|雰囲気とカラーパレットを作って|創造的なアイデアを考えて|画像のコンセプトをデザインして|信頼できる情報源でテーマを調査して|最近の研究を比較して|参考文献付きの研究概要を作って|英会話を練習しよう|文法を訂正して|役立つ語彙を教えて|ヘルプ',
 'ko': '흥미로운 것을 설명해 줘|하루 일정을 정리하도록 도와줘|서로 다른 두 아이디어를 비교해 줘|어려운 개념을 가르쳐 줘|모의시험을 만들어 줘|내 이해도를 확인해 줘|코드 디버깅을 도와줘|알고리즘을 '
       '설명해 줘|경계 사례를 고려한 코드를 작성해 줘|내 글을 개선해 줘|전문적인 이메일을 작성해 줘|도입부를 두 가지 버전으로 제안해 줘|분위기와 색상 팔레트를 만들어 줘|창의적인 아이디어를 제안해 '
       '줘|이미지 콘셉트를 디자인해 줘|신뢰할 수 있는 출처로 주제를 조사해 줘|최근 연구를 비교해 줘|참고문헌을 포함한 연구 요약을 만들어 줘|영어 회화를 연습하자|내 문법을 고쳐 줘|유용한 어휘를 '
       '가르쳐 줘|도움말',
 'hi': 'मुझे कुछ दिलचस्प समझाओ|मेरा दिन व्यवस्थित करने में मदद करो|दो अलग-अलग विचारों की तुलना करो|मुझे एक कठिन '
       'अवधारणा सिखाओ|एक अभ्यास परीक्षा बनाओ|मेरी समझ की जाँच करो|मेरे कोड की त्रुटियाँ ढूँढने में मदद करो|एक '
       'एल्गोरिदम समझाओ|सीमांत स्थितियों को ध्यान में रखकर कोड लिखो|मेरे लेखन को बेहतर बनाओ|एक पेशेवर ईमेल लिखो|परिचय '
       'के दो संस्करण दो|एक माहौल और रंग योजना बनाओ|रचनात्मक विचार सुझाओ|चित्र की अवधारणा तैयार करो|विश्वसनीय स्रोतों '
       'से किसी विषय पर शोध करो|हालिया अध्ययनों की तुलना करो|संदर्भों सहित शोध सारांश बनाओ|अंग्रेज़ी बातचीत का अभ्यास '
       'करें|मेरे व्याकरण की गलतियाँ सुधारो|मुझे उपयोगी शब्द सिखाओ|सहायता',
 'ur': 'مجھے کوئی دلچسپ بات سمجھائیں|میرا دن منظم کرنے میں مدد کریں|دو مختلف خیالات کا موازنہ کریں|مجھے ایک مشکل تصور '
       'سکھائیں|ایک مشقی امتحان تیار کریں|میری سمجھ کو جانچیں|میرے کوڈ کی غلطیاں تلاش کرنے میں مدد کریں|ایک الگورتھم '
       'سمجھائیں|حدی صورتوں کو مدنظر رکھ کر کوڈ لکھیں|میری تحریر بہتر بنائیں|ایک پیشہ ورانہ ای میل لکھیں|تعارف کے دو '
       'مختلف نمونے دیں|ماحول اور رنگوں کا مجموعہ بنائیں|تخلیقی خیالات تجویز کریں|ایک تصویر کا تصور ڈیزائن کریں|معتبر '
       'ذرائع سے کسی موضوع پر تحقیق کریں|حالیہ مطالعات کا موازنہ کریں|حوالوں کے ساتھ تحقیقی خلاصہ بنائیں|انگریزی گفتگو '
       'کی مشق کریں|میری گرامر درست کریں|مجھے مفید الفاظ سکھائیں|مدد',
 'fa': 'موضوع جالبی را برایم توضیح بده|کمکم کن روزم را برنامه\u200cریزی کنم|دو ایده متفاوت را مقایسه کن|مفهوم دشواری '
       'را به من یاد بده|یک آزمون تمرینی بساز|درک مرا ارزیابی کن|برای رفع اشکال کدم کمکم کن|یک الگوریتم را توضیح '
       'بده|کدی بنویس که حالت\u200cهای مرزی را پوشش دهد|نوشته\u200cام را بهتر کن|یک ایمیل حرفه\u200cای بنویس|دو نسخه '
       'از یک مقدمه ارائه کن|یک حال\u200cوهوا و پالت رنگ بساز|ایده\u200cهای خلاقانه پیشنهاد بده|مفهومی برای یک تصویر '
       'طراحی کن|درباره موضوعی با منابع معتبر تحقیق کن|پژوهش\u200cهای اخیر را مقایسه کن|خلاصه پژوهشی همراه با منابع '
       'تهیه کن|مکالمه انگلیسی تمرین کنیم|اشتباهات دستوری مرا اصلاح کن|واژگان مفید به من یاد بده|راهنما'}
for _language, _entries in build_translations(_CHAT_STARTER_KEYS, _CHAT_STARTER_VALUES).items():
    TRANSLATIONS[_language].update(_entries)
validate_translations()


# Consolidated multilingual interface: legacy keys and chat controls.
_CONSOLIDATED_UI = {'en': {'subtitle': 'Ask me anything',
        'send_code': 'Send code',
        'verify_title': 'Enter your code',
        'verify_text': 'We sent a six-digit code to your email.',
        'welcome_text': 'Think. Learn. Create. Discover.',
        'powered': 'Powered by Claude AI',
        'email_failed': 'Unable to send the email.',
        'not_configured': 'AI provider is not configured.',
        'you': 'You',
        'code': 'Code',
        'more': 'More options',
        'remove_attachment': 'Remove attachment',
        'disable': 'Disable',
        'stop_first': 'Stop the current response first.',
        'chat_not_found': 'Conversation could not be identified.',
        'invalid_chat_title': 'Enter a title of 1–80 characters.',
        'attachment_limit': 'You can attach up to three files.',
        'empty_attachment': 'This file is empty. Please choose another file.',
        'file_size_limit': 'Each attachment must be under 5 MB.',
        'voice_unsupported': 'Voice input is not supported by this browser.',
        'microphone_permission': 'Please allow microphone access in your browser.',
        'no_speech': 'No speech was detected. Please try again.',
        'voice_error': 'Voice input failed. Please try again.',
        'read_aloud_unsupported': 'Read aloud is unavailable.',
        'read_aloud_error': 'Unable to read this message aloud.',
        'nothing_to_export': 'There is no conversation to export.',
        'message_too_long': 'Your message is too long.',
        'title': 'ZAKI AI',
        'login_title': 'Log in',
        'code_label': 'Verification code'},
 'ar': {'subtitle': 'اسألني أي شيء',
        'send_code': 'إرسال الرمز',
        'verify_title': 'أدخل رمزك',
        'verify_text': 'أرسلنا رمزًا من ستة أرقام إلى بريدك الإلكتروني.',
        'welcome_text': 'فكّر. تعلّم. أبدع. اكتشف.',
        'powered': 'مدعوم بتقنية Claude AI',
        'email_failed': 'تعذّر إرسال البريد الإلكتروني.',
        'not_configured': 'مزود الذكاء الاصطناعي غير مُعدّ.',
        'you': 'أنت',
        'code': 'الكود',
        'more': 'خيارات إضافية',
        'remove_attachment': 'إزالة المرفق',
        'disable': 'تعطيل',
        'stop_first': 'أوقف الرد الحالي أولًا.',
        'chat_not_found': 'تعذّر تحديد المحادثة.',
        'invalid_chat_title': 'أدخل عنوانًا من 1 إلى 80 حرفًا.',
        'attachment_limit': 'يمكن إرفاق ثلاثة ملفات كحد أقصى.',
        'empty_attachment': 'الملف فارغ. اختر ملفًا آخر.',
        'file_size_limit': 'يجب أن يقل حجم كل مرفق عن 5 ميغابايت.',
        'voice_unsupported': 'هذا المتصفح لا يدعم الإدخال الصوتي.',
        'microphone_permission': 'اسمح للمتصفح بالوصول إلى الميكروفون.',
        'no_speech': 'لم يتم اكتشاف كلام. حاول مرة أخرى.',
        'voice_error': 'تعذّر الإدخال الصوتي. حاول مرة أخرى.',
        'read_aloud_unsupported': 'القراءة الصوتية غير متاحة.',
        'read_aloud_error': 'تعذّرت قراءة الرسالة بصوت عالٍ.',
        'nothing_to_export': 'لا توجد محادثة لتصديرها.',
        'message_too_long': 'رسالتك طويلة جدًا.',
        'title': 'ذكي',
        'login_title': 'تسجيل الدخول',
        'code_label': 'رمز التحقق'},
 'tr': {'subtitle': 'Bana her şeyi sor',
        'send_code': 'Kodu gönder',
        'verify_title': 'Kodunuzu girin',
        'verify_text': 'E-postanıza altı haneli bir kod gönderdik.',
        'welcome_text': 'Düşün. Öğren. Üret. Keşfet.',
        'powered': 'Claude AI ile çalışır',
        'email_failed': 'E-posta gönderilemedi.',
        'not_configured': 'Yapay zekâ sağlayıcısı yapılandırılmamış.',
        'you': 'Siz',
        'code': 'Kod',
        'more': 'Diğer seçenekler',
        'remove_attachment': 'Eki kaldır',
        'disable': 'Devre dışı bırak',
        'stop_first': 'Önce mevcut yanıtı durdurun.',
        'chat_not_found': 'Sohbet belirlenemedi.',
        'invalid_chat_title': '1–80 karakterlik bir başlık girin.',
        'attachment_limit': 'En fazla üç dosya ekleyebilirsiniz.',
        'empty_attachment': 'Bu dosya boş. Başka bir dosya seçin.',
        'file_size_limit': 'Her ek 5 MB’tan küçük olmalıdır.',
        'voice_unsupported': 'Bu tarayıcı sesli girişi desteklemiyor.',
        'microphone_permission': 'Tarayıcınızda mikrofon erişimine izin verin.',
        'no_speech': 'Konuşma algılanmadı. Tekrar deneyin.',
        'voice_error': 'Sesli giriş başarısız oldu. Tekrar deneyin.',
        'read_aloud_unsupported': 'Sesli okuma kullanılamıyor.',
        'read_aloud_error': 'Bu mesaj sesli okunamadı.',
        'nothing_to_export': 'Dışa aktarılacak sohbet yok.',
        'message_too_long': 'Mesajınız çok uzun.',
        'title': 'ZAKI AI',
        'login_title': 'Giriş yap',
        'code_label': 'Doğrulama kodu'},
 'de': {'subtitle': 'Frag mich alles',
        'send_code': 'Code senden',
        'verify_title': 'Code eingeben',
        'verify_text': 'Wir haben einen sechsstelligen Code an deine E-Mail-Adresse gesendet.',
        'welcome_text': 'Denken. Lernen. Gestalten. Entdecken.',
        'powered': 'Mit Claude AI',
        'email_failed': 'E-Mail konnte nicht gesendet werden.',
        'not_configured': 'KI-Anbieter ist nicht eingerichtet.',
        'you': 'Du',
        'code': 'Code',
        'more': 'Weitere Optionen',
        'remove_attachment': 'Anhang entfernen',
        'disable': 'Deaktivieren',
        'stop_first': 'Stoppe zuerst die aktuelle Antwort.',
        'chat_not_found': 'Unterhaltung konnte nicht identifiziert werden.',
        'invalid_chat_title': 'Gib einen Titel mit 1–80 Zeichen ein.',
        'attachment_limit': 'Du kannst bis zu drei Dateien anhängen.',
        'empty_attachment': 'Diese Datei ist leer. Wähle eine andere Datei.',
        'file_size_limit': 'Jeder Anhang muss kleiner als 5 MB sein.',
        'voice_unsupported': 'Dieser Browser unterstützt keine Spracheingabe.',
        'microphone_permission': 'Erlaube den Mikrofonzugriff im Browser.',
        'no_speech': 'Keine Sprache erkannt. Versuche es erneut.',
        'voice_error': 'Spracheingabe fehlgeschlagen. Versuche es erneut.',
        'read_aloud_unsupported': 'Vorlesen ist nicht verfügbar.',
        'read_aloud_error': 'Diese Nachricht konnte nicht vorgelesen werden.',
        'nothing_to_export': 'Keine Unterhaltung zum Exportieren.',
        'message_too_long': 'Deine Nachricht ist zu lang.',
        'title': 'ZAKI AI',
        'login_title': 'Anmelden',
        'code_label': 'Bestätigungscode'},
 'fr': {'subtitle': 'Demandez-moi ce que vous voulez',
        'send_code': 'Envoyer le code',
        'verify_title': 'Saisissez votre code',
        'verify_text': 'Nous avons envoyé un code à six chiffres à votre adresse e-mail.',
        'welcome_text': 'Penser. Apprendre. Créer. Découvrir.',
        'powered': 'Propulsé par Claude AI',
        'email_failed': 'Impossible d’envoyer l’e-mail.',
        'not_configured': 'Le fournisseur IA n’est pas configuré.',
        'you': 'Vous',
        'code': 'Code',
        'more': 'Autres options',
        'remove_attachment': 'Retirer la pièce jointe',
        'disable': 'Désactiver',
        'stop_first': 'Arrêtez d’abord la réponse en cours.',
        'chat_not_found': 'Conversation introuvable.',
        'invalid_chat_title': 'Saisissez un titre de 1 à 80 caractères.',
        'attachment_limit': 'Vous pouvez joindre jusqu’à trois fichiers.',
        'empty_attachment': 'Ce fichier est vide. Choisissez-en un autre.',
        'file_size_limit': 'Chaque fichier joint doit faire moins de 5 Mo.',
        'voice_unsupported': 'Ce navigateur ne prend pas en charge la saisie vocale.',
        'microphone_permission': 'Autorisez l’accès au microphone dans le navigateur.',
        'no_speech': 'Aucune parole détectée. Réessayez.',
        'voice_error': 'Échec de la saisie vocale. Réessayez.',
        'read_aloud_unsupported': 'Lecture à voix haute indisponible.',
        'read_aloud_error': 'Impossible de lire ce message à voix haute.',
        'nothing_to_export': 'Aucune conversation à exporter.',
        'message_too_long': 'Votre message est trop long.',
        'title': 'ZAKI AI',
        'login_title': 'Connexion',
        'code_label': 'Code de vérification'},
 'es': {'subtitle': 'Pregúntame lo que quieras',
        'send_code': 'Enviar código',
        'verify_title': 'Introduce tu código',
        'verify_text': 'Enviamos un código de seis dígitos a tu correo.',
        'welcome_text': 'Piensa. Aprende. Crea. Descubre.',
        'powered': 'Con tecnología de Claude AI',
        'email_failed': 'No se pudo enviar el correo.',
        'not_configured': 'El proveedor de IA no está configurado.',
        'you': 'Tú',
        'code': 'Código',
        'more': 'Más opciones',
        'remove_attachment': 'Quitar adjunto',
        'disable': 'Desactivar',
        'stop_first': 'Detén primero la respuesta actual.',
        'chat_not_found': 'No se pudo identificar la conversación.',
        'invalid_chat_title': 'Introduce un título de 1–80 caracteres.',
        'attachment_limit': 'Puedes adjuntar hasta tres archivos.',
        'empty_attachment': 'Este archivo está vacío. Elige otro.',
        'file_size_limit': 'Cada adjunto debe pesar menos de 5 MB.',
        'voice_unsupported': 'Este navegador no admite la entrada de voz.',
        'microphone_permission': 'Permite el acceso al micrófono en el navegador.',
        'no_speech': 'No se detectó voz. Inténtalo de nuevo.',
        'voice_error': 'Falló la entrada de voz. Inténtalo de nuevo.',
        'read_aloud_unsupported': 'La lectura en voz alta no está disponible.',
        'read_aloud_error': 'No se pudo leer este mensaje en voz alta.',
        'nothing_to_export': 'No hay conversación para exportar.',
        'message_too_long': 'Tu mensaje es demasiado largo.',
        'title': 'ZAKI AI',
        'login_title': 'Iniciar sesión',
        'code_label': 'Código de verificación'},
 'it': {'subtitle': 'Chiedimi qualsiasi cosa',
        'send_code': 'Invia codice',
        'verify_title': 'Inserisci il codice',
        'verify_text': 'Abbiamo inviato un codice a sei cifre alla tua e-mail.',
        'welcome_text': 'Pensa. Impara. Crea. Scopri.',
        'powered': 'Basato su Claude AI',
        'email_failed': 'Impossibile inviare l’e-mail.',
        'not_configured': 'Il fornitore IA non è configurato.',
        'you': 'Tu',
        'code': 'Codice',
        'more': 'Altre opzioni',
        'remove_attachment': 'Rimuovi allegato',
        'disable': 'Disattiva',
        'stop_first': 'Interrompi prima la risposta corrente.',
        'chat_not_found': 'Impossibile identificare la conversazione.',
        'invalid_chat_title': 'Inserisci un titolo di 1–80 caratteri.',
        'attachment_limit': 'Puoi allegare fino a tre file.',
        'empty_attachment': 'Il file è vuoto. Scegline un altro.',
        'file_size_limit': 'Ogni allegato deve essere inferiore a 5 MB.',
        'voice_unsupported': 'Questo browser non supporta l’input vocale.',
        'microphone_permission': 'Consenti l’accesso al microfono nel browser.',
        'no_speech': 'Nessuna voce rilevata. Riprova.',
        'voice_error': 'Input vocale non riuscito. Riprova.',
        'read_aloud_unsupported': 'La lettura ad alta voce non è disponibile.',
        'read_aloud_error': 'Impossibile leggere questo messaggio ad alta voce.',
        'nothing_to_export': 'Nessuna conversazione da esportare.',
        'message_too_long': 'Il messaggio è troppo lungo.',
        'title': 'ZAKI AI',
        'login_title': 'Accedi',
        'code_label': 'Codice di verifica'},
 'pt': {'subtitle': 'Pergunte o que quiser',
        'send_code': 'Enviar código',
        'verify_title': 'Digite seu código',
        'verify_text': 'Enviamos um código de seis dígitos para seu e-mail.',
        'welcome_text': 'Pense. Aprenda. Crie. Descubra.',
        'powered': 'Com tecnologia Claude AI',
        'email_failed': 'Não foi possível enviar o e-mail.',
        'not_configured': 'O provedor de IA não está configurado.',
        'you': 'Você',
        'code': 'Código',
        'more': 'Mais opções',
        'remove_attachment': 'Remover anexo',
        'disable': 'Desativar',
        'stop_first': 'Interrompa primeiro a resposta atual.',
        'chat_not_found': 'Não foi possível identificar a conversa.',
        'invalid_chat_title': 'Digite um título de 1–80 caracteres.',
        'attachment_limit': 'Você pode anexar até três arquivos.',
        'empty_attachment': 'Este arquivo está vazio. Escolha outro.',
        'file_size_limit': 'Cada anexo deve ter menos de 5 MB.',
        'voice_unsupported': 'Este navegador não oferece entrada de voz.',
        'microphone_permission': 'Permita o acesso ao microfone no navegador.',
        'no_speech': 'Nenhuma fala detectada. Tente novamente.',
        'voice_error': 'Falha na entrada de voz. Tente novamente.',
        'read_aloud_unsupported': 'Leitura em voz alta indisponível.',
        'read_aloud_error': 'Não foi possível ler esta mensagem em voz alta.',
        'nothing_to_export': 'Não há conversa para exportar.',
        'message_too_long': 'Sua mensagem é longa demais.',
        'title': 'ZAKI AI',
        'login_title': 'Entrar',
        'code_label': 'Código de verificação'},
 'ru': {'subtitle': 'Спроси меня о чём угодно',
        'send_code': 'Отправить код',
        'verify_title': 'Введите код',
        'verify_text': 'Мы отправили шестизначный код на вашу почту.',
        'welcome_text': 'Думай. Учись. Создавай. Открывай.',
        'powered': 'На базе Claude AI',
        'email_failed': 'Не удалось отправить письмо.',
        'not_configured': 'Поставщик ИИ не настроен.',
        'you': 'Вы',
        'code': 'Код',
        'more': 'Другие варианты',
        'remove_attachment': 'Удалить вложение',
        'disable': 'Отключить',
        'stop_first': 'Сначала остановите текущий ответ.',
        'chat_not_found': 'Не удалось определить чат.',
        'invalid_chat_title': 'Введите заголовок из 1–80 символов.',
        'attachment_limit': 'Можно прикрепить до трёх файлов.',
        'empty_attachment': 'Файл пуст. Выберите другой.',
        'file_size_limit': 'Размер каждого вложения должен быть меньше 5 МБ.',
        'voice_unsupported': 'Этот браузер не поддерживает голосовой ввод.',
        'microphone_permission': 'Разрешите доступ к микрофону в браузере.',
        'no_speech': 'Речь не обнаружена. Повторите попытку.',
        'voice_error': 'Ошибка голосового ввода. Повторите попытку.',
        'read_aloud_unsupported': 'Чтение вслух недоступно.',
        'read_aloud_error': 'Не удалось прочитать сообщение вслух.',
        'nothing_to_export': 'Нет разговора для экспорта.',
        'message_too_long': 'Сообщение слишком длинное.',
        'title': 'ZAKI AI',
        'login_title': 'Войти',
        'code_label': 'Код подтверждения'},
 'zh': {'subtitle': '有问题尽管问',
        'send_code': '发送验证码',
        'verify_title': '请输入验证码',
        'verify_text': '我们已向您的邮箱发送六位验证码。',
        'welcome_text': '思考。学习。创造。探索。',
        'powered': '由 Claude AI 提供支持',
        'email_failed': '无法发送邮件。',
        'not_configured': '尚未配置 AI 提供商。',
        'you': '您',
        'code': '代码',
        'more': '更多选项',
        'remove_attachment': '移除附件',
        'disable': '停用',
        'stop_first': '请先停止当前回复。',
        'chat_not_found': '无法识别对话。',
        'invalid_chat_title': '请输入 1–80 个字符的标题。',
        'attachment_limit': '最多可附加三个文件。',
        'empty_attachment': '此文件为空，请选择其他文件。',
        'file_size_limit': '每个附件必须小于 5 MB。',
        'voice_unsupported': '此浏览器不支持语音输入。',
        'microphone_permission': '请在浏览器中允许麦克风访问。',
        'no_speech': '未检测到语音，请重试。',
        'voice_error': '语音输入失败，请重试。',
        'read_aloud_unsupported': '无法使用朗读功能。',
        'read_aloud_error': '无法朗读此消息。',
        'nothing_to_export': '没有可导出的对话。',
        'message_too_long': '消息过长。',
        'title': 'ZAKI AI',
        'login_title': '登录',
        'code_label': '验证码'},
 'ja': {'subtitle': '何でも聞いてください',
        'send_code': 'コードを送信',
        'verify_title': 'コードを入力',
        'verify_text': 'メールに6桁のコードを送信しました。',
        'welcome_text': '考える。学ぶ。作る。発見する。',
        'powered': 'Claude AI 搭載',
        'email_failed': 'メールを送信できませんでした。',
        'not_configured': 'AI プロバイダーが未設定です。',
        'you': 'あなた',
        'code': 'コード',
        'more': 'その他のオプション',
        'remove_attachment': '添付を削除',
        'disable': '無効にする',
        'stop_first': '先に現在の回答を停止してください。',
        'chat_not_found': '会話を特定できませんでした。',
        'invalid_chat_title': '1～80文字のタイトルを入力してください。',
        'attachment_limit': 'ファイルは3個まで添付できます。',
        'empty_attachment': 'このファイルは空です。別のファイルを選択してください。',
        'file_size_limit': '添付ファイルは1個5 MB未満にしてください。',
        'voice_unsupported': 'このブラウザーは音声入力に対応していません。',
        'microphone_permission': 'ブラウザーでマイクへのアクセスを許可してください。',
        'no_speech': '音声が検出されませんでした。再試行してください。',
        'voice_error': '音声入力に失敗しました。再試行してください。',
        'read_aloud_unsupported': '読み上げは利用できません。',
        'read_aloud_error': 'このメッセージを読み上げられませんでした。',
        'nothing_to_export': 'エクスポートする会話がありません。',
        'message_too_long': 'メッセージが長すぎます。',
        'title': 'ZAKI AI',
        'login_title': 'ログイン',
        'code_label': '認証コード'},
 'ko': {'subtitle': '무엇이든 물어보세요',
        'send_code': '코드 보내기',
        'verify_title': '코드 입력',
        'verify_text': '이메일로 6자리 코드를 보냈습니다.',
        'welcome_text': '생각하고, 배우고, 만들고, 발견하세요.',
        'powered': 'Claude AI 기반',
        'email_failed': '이메일을 보낼 수 없습니다.',
        'not_configured': 'AI 제공자가 설정되지 않았습니다.',
        'you': '나',
        'code': '코드',
        'more': '추가 옵션',
        'remove_attachment': '첨부 파일 제거',
        'disable': '비활성화',
        'stop_first': '먼저 현재 응답을 중지하세요.',
        'chat_not_found': '대화를 확인할 수 없습니다.',
        'invalid_chat_title': '1–80자 제목을 입력하세요.',
        'attachment_limit': '파일은 최대 3개까지 첨부할 수 있습니다.',
        'empty_attachment': '이 파일은 비어 있습니다. 다른 파일을 선택하세요.',
        'file_size_limit': '각 첨부 파일은 5 MB 미만이어야 합니다.',
        'voice_unsupported': '이 브라우저는 음성 입력을 지원하지 않습니다.',
        'microphone_permission': '브라우저에서 마이크 접근을 허용하세요.',
        'no_speech': '음성이 감지되지 않았습니다. 다시 시도하세요.',
        'voice_error': '음성 입력에 실패했습니다. 다시 시도하세요.',
        'read_aloud_unsupported': '읽어주기 기능을 사용할 수 없습니다.',
        'read_aloud_error': '이 메시지를 소리 내어 읽을 수 없습니다.',
        'nothing_to_export': '내보낼 대화가 없습니다.',
        'message_too_long': '메시지가 너무 깁니다.',
        'title': 'ZAKI AI',
        'login_title': '로그인',
        'code_label': '인증 코드'},
 'hi': {'subtitle': 'मुझसे कुछ भी पूछें',
        'send_code': 'कोड भेजें',
        'verify_title': 'अपना कोड दर्ज करें',
        'verify_text': 'हमने आपके ईमेल पर छह अंकों का कोड भेजा है।',
        'welcome_text': 'सोचें। सीखें। बनाएँ। खोजें।',
        'powered': 'Claude AI द्वारा संचालित',
        'email_failed': 'ईमेल नहीं भेजा जा सका।',
        'not_configured': 'AI प्रदाता कॉन्फ़िगर नहीं है।',
        'you': 'आप',
        'code': 'कोड',
        'more': 'अधिक विकल्प',
        'remove_attachment': 'अटैचमेंट हटाएँ',
        'disable': 'अक्षम करें',
        'stop_first': 'पहले वर्तमान उत्तर रोकें।',
        'chat_not_found': 'बातचीत की पहचान नहीं हो सकी।',
        'invalid_chat_title': '1–80 अक्षरों का शीर्षक दर्ज करें।',
        'attachment_limit': 'आप अधिकतम तीन फ़ाइलें जोड़ सकते हैं।',
        'empty_attachment': 'फ़ाइल खाली है। दूसरी फ़ाइल चुनें।',
        'file_size_limit': 'प्रत्येक अटैचमेंट 5 MB से छोटा होना चाहिए।',
        'voice_unsupported': 'यह ब्राउज़र वॉइस इनपुट का समर्थन नहीं करता।',
        'microphone_permission': 'ब्राउज़र में माइक्रोफ़ोन की अनुमति दें।',
        'no_speech': 'कोई आवाज़ नहीं मिली। फिर कोशिश करें।',
        'voice_error': 'वॉइस इनपुट विफल। फिर कोशिश करें।',
        'read_aloud_unsupported': 'ज़ोर से पढ़ना उपलब्ध नहीं है।',
        'read_aloud_error': 'इस संदेश को पढ़ा नहीं जा सका।',
        'nothing_to_export': 'निर्यात करने के लिए कोई बातचीत नहीं है।',
        'message_too_long': 'आपका संदेश बहुत लंबा है।',
        'title': 'ZAKI AI',
        'login_title': 'लॉग इन करें',
        'code_label': 'सत्यापन कोड'},
 'ur': {'subtitle': 'مجھ سے کچھ بھی پوچھیں',
        'send_code': 'کوڈ بھیجیں',
        'verify_title': 'اپنا کوڈ درج کریں',
        'verify_text': 'ہم نے آپ کی ای میل پر چھ ہندسوں کا کوڈ بھیجا ہے۔',
        'welcome_text': 'سوچیں۔ سیکھیں۔ تخلیق کریں۔ دریافت کریں۔',
        'powered': 'Claude AI سے چلتا ہے',
        'email_failed': 'ای میل نہیں بھیجی جا سکی۔',
        'not_configured': 'AI فراہم کنندہ مقرر نہیں ہے۔',
        'you': 'آپ',
        'code': 'کوڈ',
        'more': 'مزید اختیارات',
        'remove_attachment': 'منسلک فائل ہٹائیں',
        'disable': 'غیر فعال کریں',
        'stop_first': 'پہلے موجودہ جواب روکیں۔',
        'chat_not_found': 'گفتگو کی شناخت نہیں ہو سکی۔',
        'invalid_chat_title': '1–80 حروف کا عنوان درج کریں۔',
        'attachment_limit': 'آپ تین فائلیں منسلک کر سکتے ہیں۔',
        'empty_attachment': 'یہ فائل خالی ہے۔ دوسری فائل منتخب کریں۔',
        'file_size_limit': 'ہر منسلک فائل 5 MB سے چھوٹی ہو۔',
        'voice_unsupported': 'یہ براؤزر صوتی ان پٹ کی حمایت نہیں کرتا۔',
        'microphone_permission': 'براؤزر میں مائیکروفون تک رسائی کی اجازت دیں۔',
        'no_speech': 'کوئی آواز نہیں ملی۔ دوبارہ کوشش کریں۔',
        'voice_error': 'صوتی ان پٹ ناکام ہوا۔ دوبارہ کوشش کریں۔',
        'read_aloud_unsupported': 'بلند آواز سے پڑھنا دستیاب نہیں۔',
        'read_aloud_error': 'یہ پیغام بلند آواز سے نہیں پڑھا جا سکا۔',
        'nothing_to_export': 'برآمد کرنے کے لیے کوئی گفتگو نہیں ہے۔',
        'message_too_long': 'آپ کا پیغام بہت طویل ہے۔',
        'title': 'ZAKI AI',
        'login_title': 'لاگ ان کریں',
        'code_label': 'تصدیقی کوڈ'},
 'fa': {'subtitle': 'هر چیزی می\u200cخواهید بپرسید',
        'send_code': 'ارسال کد',
        'verify_title': 'کد خود را وارد کنید',
        'verify_text': 'یک کد شش\u200cرقمی به ایمیل شما ارسال کردیم.',
        'welcome_text': 'فکر کن. یاد بگیر. خلق کن. کشف کن.',
        'powered': 'با فناوری Claude AI',
        'email_failed': 'ارسال ایمیل ممکن نبود.',
        'not_configured': 'ارائه\u200cدهنده هوش مصنوعی تنظیم نشده است.',
        'you': 'شما',
        'code': 'کد',
        'more': 'گزینه\u200cهای بیشتر',
        'remove_attachment': 'حذف پیوست',
        'disable': 'غیرفعال کردن',
        'stop_first': 'ابتدا پاسخ فعلی را متوقف کنید.',
        'chat_not_found': 'گفت\u200cوگو شناسایی نشد.',
        'invalid_chat_title': 'عنوانی بین ۱ تا ۸۰ نویسه وارد کنید.',
        'attachment_limit': 'حداکثر سه فایل می\u200cتوانید پیوست کنید.',
        'empty_attachment': 'این فایل خالی است. فایل دیگری انتخاب کنید.',
        'file_size_limit': 'هر پیوست باید کمتر از ۵ مگابایت باشد.',
        'voice_unsupported': 'این مرورگر از ورودی صوتی پشتیبانی نمی\u200cکند.',
        'microphone_permission': 'دسترسی میکروفون را در مرورگر مجاز کنید.',
        'no_speech': 'گفتاری تشخیص داده نشد. دوباره تلاش کنید.',
        'voice_error': 'ورودی صوتی ناموفق بود. دوباره تلاش کنید.',
        'read_aloud_unsupported': 'بلندخوانی در دسترس نیست.',
        'read_aloud_error': 'بلندخوانی این پیام ممکن نبود.',
        'nothing_to_export': 'گفت\u200cوگویی برای خروجی گرفتن وجود ندارد.',
        'message_too_long': 'پیام شما بیش از حد طولانی است.',
        'title': 'ZAKI AI',
        'login_title': 'ورود',
        'code_label': 'کد تأیید'}}
for _language, _entries in _CONSOLIDATED_UI.items():
    TRANSLATIONS[_language].update(_entries)
validate_translations()


_PROFILE_PHOTO_LABELS = {'en': {'photo_title': 'Profile photo', 'photo_upload': 'Upload from device', 'photo_camera': 'Take a photo', 'photo_avatar': 'Choose an avatar', 'photo_google': 'Use Google photo', 'photo_remove': 'Remove photo', 'photo_save': 'Save photo', 'photo_error': 'Photo could not be saved. Use a JPEG, PNG or WebP under 3 MB.', 'photo_saved': 'Photo saved.', 'photo_private': 'Your photo is private and optional.', 'photo_choose': 'Choose a photo first.'}, 'ar': {'photo_title': 'صورة الملف الشخصي', 'photo_upload': 'رفع من الجهاز', 'photo_camera': 'التقاط صورة', 'photo_avatar': 'اختيار صورة رمزية', 'photo_google': 'استخدام صورة Google', 'photo_remove': 'إزالة الصورة', 'photo_save': 'حفظ الصورة', 'photo_error': 'تعذر حفظ الصورة. اختر JPEG أو PNG أو WebP أقل من 3 ميغابايت.', 'photo_saved': 'تم حفظ الصورة.', 'photo_private': 'صورتك خاصة واختيارية.', 'photo_choose': 'اختر صورة أولاً.'}, 'tr': {'photo_title': 'Profil fotoğrafı', 'photo_upload': 'Cihazdan yükle', 'photo_camera': 'Fotoğraf çek', 'photo_avatar': 'Avatar seç', 'photo_google': 'Google fotoğrafını kullan', 'photo_remove': 'Fotoğrafı kaldır', 'photo_save': 'Fotoğrafı kaydet', 'photo_error': 'Fotoğraf kaydedilemedi. 3 MB altında JPEG, PNG veya WebP seçin.', 'photo_saved': 'Fotoğraf kaydedildi.', 'photo_private': 'Fotoğrafınız gizlidir ve isteğe bağlıdır.', 'photo_choose': 'Önce bir fotoğraf seçin.'}, 'de': {'photo_title': 'Profilfoto', 'photo_upload': 'Vom Gerät hochladen', 'photo_camera': 'Foto aufnehmen', 'photo_avatar': 'Avatar wählen', 'photo_google': 'Google-Foto verwenden', 'photo_remove': 'Foto entfernen', 'photo_save': 'Foto speichern', 'photo_error': 'Foto konnte nicht gespeichert werden. JPEG, PNG oder WebP unter 3 MB wählen.', 'photo_saved': 'Foto gespeichert.', 'photo_private': 'Dein Foto ist privat und optional.', 'photo_choose': 'Wähle zuerst ein Foto.'}, 'fr': {'photo_title': 'Photo de profil', 'photo_upload': 'Importer depuis l’appareil', 'photo_camera': 'Prendre une photo', 'photo_avatar': 'Choisir un avatar', 'photo_google': 'Utiliser la photo Google', 'photo_remove': 'Supprimer la photo', 'photo_save': 'Enregistrer la photo', 'photo_error': 'Impossible d’enregistrer la photo. Choisissez un JPEG, PNG ou WebP de moins de 3 Mo.', 'photo_saved': 'Photo enregistrée.', 'photo_private': 'Votre photo est privée et facultative.', 'photo_choose': 'Choisissez d’abord une photo.'}, 'es': {'photo_title': 'Foto de perfil', 'photo_upload': 'Subir desde el dispositivo', 'photo_camera': 'Tomar una foto', 'photo_avatar': 'Elegir un avatar', 'photo_google': 'Usar foto de Google', 'photo_remove': 'Eliminar foto', 'photo_save': 'Guardar foto', 'photo_error': 'No se pudo guardar la foto. Elige JPEG, PNG o WebP de menos de 3 MB.', 'photo_saved': 'Foto guardada.', 'photo_private': 'Tu foto es privada y opcional.', 'photo_choose': 'Elige primero una foto.'}, 'it': {'photo_title': 'Foto del profilo', 'photo_upload': 'Carica dal dispositivo', 'photo_camera': 'Scatta una foto', 'photo_avatar': 'Scegli un avatar', 'photo_google': 'Usa la foto Google', 'photo_remove': 'Rimuovi foto', 'photo_save': 'Salva foto', 'photo_error': 'Impossibile salvare la foto. Scegli JPEG, PNG o WebP sotto 3 MB.', 'photo_saved': 'Foto salvata.', 'photo_private': 'La foto è privata e facoltativa.', 'photo_choose': 'Scegli prima una foto.'}, 'pt': {'photo_title': 'Foto do perfil', 'photo_upload': 'Enviar do dispositivo', 'photo_camera': 'Tirar uma foto', 'photo_avatar': 'Escolher avatar', 'photo_google': 'Usar foto do Google', 'photo_remove': 'Remover foto', 'photo_save': 'Salvar foto', 'photo_error': 'Não foi possível salvar. Escolha JPEG, PNG ou WebP de até 3 MB.', 'photo_saved': 'Foto salva.', 'photo_private': 'Sua foto é privada e opcional.', 'photo_choose': 'Escolha uma foto primeiro.'}, 'ru': {'photo_title': 'Фото профиля', 'photo_upload': 'Загрузить с устройства', 'photo_camera': 'Сделать фото', 'photo_avatar': 'Выбрать аватар', 'photo_google': 'Использовать фото Google', 'photo_remove': 'Удалить фото', 'photo_save': 'Сохранить фото', 'photo_error': 'Не удалось сохранить фото. Выберите JPEG, PNG или WebP до 3 МБ.', 'photo_saved': 'Фото сохранено.', 'photo_private': 'Фото является личным и необязательным.', 'photo_choose': 'Сначала выберите фото.'}, 'zh': {'photo_title': '个人头像', 'photo_upload': '从设备上传', 'photo_camera': '拍照', 'photo_avatar': '选择头像', 'photo_google': '使用 Google 头像', 'photo_remove': '移除照片', 'photo_save': '保存照片', 'photo_error': '无法保存照片。请选择小于 3 MB 的 JPEG、PNG 或 WebP。', 'photo_saved': '照片已保存。', 'photo_private': '照片为私人信息，且非必填。', 'photo_choose': '请先选择照片。'}, 'ja': {'photo_title': 'プロフィール写真', 'photo_upload': '端末からアップロード', 'photo_camera': '写真を撮る', 'photo_avatar': 'アバターを選択', 'photo_google': 'Google の写真を使用', 'photo_remove': '写真を削除', 'photo_save': '写真を保存', 'photo_error': '保存できませんでした。3 MB 未満の JPEG、PNG、WebP を選択してください。', 'photo_saved': '写真を保存しました。', 'photo_private': '写真は非公開で任意です。', 'photo_choose': '先に写真を選択してください。'}, 'ko': {'photo_title': '프로필 사진', 'photo_upload': '기기에서 업로드', 'photo_camera': '사진 찍기', 'photo_avatar': '아바타 선택', 'photo_google': 'Google 사진 사용', 'photo_remove': '사진 삭제', 'photo_save': '사진 저장', 'photo_error': '사진을 저장할 수 없습니다. 3 MB 미만의 JPEG, PNG, WebP를 선택하세요.', 'photo_saved': '사진이 저장되었습니다.', 'photo_private': '사진은 비공개이며 선택 사항입니다.', 'photo_choose': '먼저 사진을 선택하세요.'}, 'hi': {'photo_title': 'प्रोफ़ाइल फ़ोटो', 'photo_upload': 'डिवाइस से अपलोड करें', 'photo_camera': 'फ़ोटो लें', 'photo_avatar': 'अवतार चुनें', 'photo_google': 'Google फ़ोटो इस्तेमाल करें', 'photo_remove': 'फ़ोटो हटाएँ', 'photo_save': 'फ़ोटो सहेजें', 'photo_error': 'फ़ोटो सहेजी नहीं जा सकी। 3 MB से कम JPEG, PNG या WebP चुनें।', 'photo_saved': 'फ़ोटो सहेजी गई।', 'photo_private': 'आपकी फ़ोटो निजी और वैकल्पिक है।', 'photo_choose': 'पहले फ़ोटो चुनें।'}, 'ur': {'photo_title': 'پروفائل تصویر', 'photo_upload': 'ڈیوائس سے اپ لوڈ کریں', 'photo_camera': 'تصویر لیں', 'photo_avatar': 'اوتار منتخب کریں', 'photo_google': 'Google کی تصویر استعمال کریں', 'photo_remove': 'تصویر ہٹائیں', 'photo_save': 'تصویر محفوظ کریں', 'photo_error': 'تصویر محفوظ نہیں ہوئی۔ 3 MB سے کم JPEG، PNG یا WebP منتخب کریں۔', 'photo_saved': 'تصویر محفوظ ہوگئی۔', 'photo_private': 'آپ کی تصویر نجی اور اختیاری ہے۔', 'photo_choose': 'پہلے تصویر منتخب کریں۔'}, 'fa': {'photo_title': 'عکس پروفایل', 'photo_upload': 'بارگذاری از دستگاه', 'photo_camera': 'گرفتن عکس', 'photo_avatar': 'انتخاب آواتار', 'photo_google': 'استفاده از عکس Google', 'photo_remove': 'حذف عکس', 'photo_save': 'ذخیره عکس', 'photo_error': 'ذخیره عکس ممکن نبود. JPEG، PNG یا WebP کمتر از ۳ مگابایت انتخاب کنید.', 'photo_saved': 'عکس ذخیره شد.', 'photo_private': 'عکس شما خصوصی و اختیاری است.', 'photo_choose': 'ابتدا عکس را انتخاب کنید.'}}
_original_get_translations = get_translations
def get_translations(language="en"):
    result = dict(_original_get_translations(language))
    result.update(_PROFILE_PHOTO_LABELS.get(normalize_language(language), _PROFILE_PHOTO_LABELS["en"]))
    return result
