"""Verified backup-email recovery. No recovery address stored in plaintext."""
import hmac
import secrets
import re
from html import escape
from flask import request, session, redirect, url_for, flash, render_template


RECOVERY_TEXT = {'ar': {'Backup email settings': 'إعدادات البريد الاحتياطي',
        'Recover your registered email': 'استعادة بريدك المسجل',
        'A verified backup email is configured.': 'تم إعداد بريد احتياطي موثّق.',
        'No verified backup email yet.': 'لم يتم توثيق بريد احتياطي بعد.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'لإضافة البريد أو '
                                                                                     'تغييره، تحقّق من بريدك '
                                                                                     'المسجل والبريد '
                                                                                     'الاحتياطي الجديد.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'أدخل '
                                                                                                                                    'بريدك '
                                                                                                                                    'الاحتياطي '
                                                                                                                                    'الموثّق '
                                                                                                                                    'سابقًا. '
                                                                                                                                    'لن '
                                                                                                                                    'يُرسل '
                                                                                                                                    'بريدك '
                                                                                                                                    'المسجل '
                                                                                                                                    'إلا '
                                                                                                                                    'إلى '
                                                                                                                                    'ذلك '
                                                                                                                                    'البريد '
                                                                                                                                    'بعد '
                                                                                                                                    'التحقق.',
        'Backup email': 'البريد الاحتياطي',
        'Send verification code(s)': 'إرسال رموز التحقق',
        'Registered inbox code': 'رمز البريد المسجل',
        'Backup inbox code': 'رمز البريد الاحتياطي',
        'Verify': 'تحقق',
        'Verify and remove current backup': 'تحقق واحذف البريد الاحتياطي الحالي',
        'Go back': 'رجوع',
        'Manage verified backup email': 'إدارة البريد الاحتياطي الموثّق',
        'Enter a valid backup email address.': 'أدخل بريدًا احتياطيًا صالحًا.',
        'Too many requests. Try again in 15 minutes.': 'طلبات كثيرة. حاول مجددًا بعد 15 دقيقة.',
        'Use a different backup email address.': 'استخدم بريدًا احتياطيًا مختلفًا.',
        'Wait 60 seconds before requesting a new code.': 'انتظر 60 ثانية قبل طلب رمز جديد.',
        'Email delivery failed. Try again later.': 'تعذر إرسال البريد. حاول لاحقًا.',
        'Check your email for verification codes.': 'تحقق من بريدك للحصول على رموز التحقق.',
        'Request a new code first.': 'اطلب رمزًا جديدًا أولًا.',
        'Enter the six-digit code(s).': 'أدخل رموز التحقق المكونة من ستة أرقام.',
        'Incorrect or expired code. Request a new code if needed.': 'الرمز غير صحيح أو منتهي الصلاحية. اطلب '
                                                                    'رمزًا جديدًا إذا لزم الأمر.',
        'Account changed. Start again.': 'تغيّر الحساب. ابدأ مجددًا.',
        'This backup address cannot be used. Choose another.': 'لا يمكن استخدام هذا البريد الاحتياطي. اختر '
                                                               'بريدًا آخر.',
        'Enter your currently verified backup address to remove it.': 'أدخل بريدك الاحتياطي الموثّق الحالي '
                                                                      'لحذفه.',
        'Backup email removed.': 'تم حذف البريد الاحتياطي.',
        'Backup email verified successfully.': 'تم توثيق البريد الاحتياطي بنجاح.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'إذا '
                                                                                                          'وُجد '
                                                                                                          'حساب '
                                                                                                          'مطابق، '
                                                                                                          'فسيُرسل '
                                                                                                          'بريده '
                                                                                                          'المسجل '
                                                                                                          'إلى '
                                                                                                          'بريدك '
                                                                                                          'الاحتياطي '
                                                                                                          'الموثّق.'},
 'tr': {'Backup email settings': 'Yedek e-posta ayarları',
        'Recover your registered email': 'Kayıtlı e-postanızı kurtarın',
        'A verified backup email is configured.': 'Doğrulanmış bir yedek e-posta yapılandırıldı.',
        'No verified backup email yet.': 'Henüz doğrulanmış yedek e-posta yok.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'Eklemek veya '
                                                                                     'değiştirmek için '
                                                                                     'kayıtlı ve yeni yedek '
                                                                                     'e-posta adreslerinizi '
                                                                                     'doğrulayın.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'Daha '
                                                                                                                                    'önce '
                                                                                                                                    'doğrulanmış '
                                                                                                                                    'yedek '
                                                                                                                                    'e-postanızı '
                                                                                                                                    'girin. '
                                                                                                                                    'Kayıtlı '
                                                                                                                                    'adresiniz '
                                                                                                                                    'doğrulama '
                                                                                                                                    'sonrasında '
                                                                                                                                    'yalnızca '
                                                                                                                                    'bu '
                                                                                                                                    'adrese '
                                                                                                                                    'gönderilir.',
        'Backup email': 'Yedek e-posta',
        'Send verification code(s)': 'Doğrulama kodlarını gönder',
        'Registered inbox code': 'Kayıtlı e-posta kodu',
        'Backup inbox code': 'Yedek e-posta kodu',
        'Verify': 'Doğrula',
        'Verify and remove current backup': 'Doğrula ve mevcut yedeği kaldır',
        'Go back': 'Geri',
        'Manage verified backup email': 'Doğrulanmış yedek e-postayı yönet',
        'Enter a valid backup email address.': 'Geçerli bir yedek e-posta girin.',
        'Too many requests. Try again in 15 minutes.': 'Çok fazla istek. 15 dakika sonra tekrar deneyin.',
        'Use a different backup email address.': 'Farklı bir yedek e-posta kullanın.',
        'Wait 60 seconds before requesting a new code.': 'Yeni kod istemeden önce 60 saniye bekleyin.',
        'Email delivery failed. Try again later.': 'E-posta gönderilemedi. Daha sonra tekrar deneyin.',
        'Check your email for verification codes.': 'Doğrulama kodları için e-postanızı kontrol edin.',
        'Request a new code first.': 'Önce yeni bir kod isteyin.',
        'Enter the six-digit code(s).': 'Altı haneli kodları girin.',
        'Incorrect or expired code. Request a new code if needed.': 'Kod yanlış veya süresi dolmuş. '
                                                                    'Gerekirse yeni kod isteyin.',
        'Account changed. Start again.': 'Hesap değişti. Baştan başlayın.',
        'This backup address cannot be used. Choose another.': 'Bu yedek adres kullanılamaz. Başka bir adres '
                                                               'seçin.',
        'Enter your currently verified backup address to remove it.': 'Kaldırmak için mevcut doğrulanmış '
                                                                      'yedek adresinizi girin.',
        'Backup email removed.': 'Yedek e-posta kaldırıldı.',
        'Backup email verified successfully.': 'Yedek e-posta başarıyla doğrulandı.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'Eşleşen '
                                                                                                          'bir '
                                                                                                          'hesap '
                                                                                                          'varsa '
                                                                                                          'kayıtlı '
                                                                                                          'adresi '
                                                                                                          'doğrulanmış '
                                                                                                          'yedek '
                                                                                                          'e-postanıza '
                                                                                                          'gönderilecektir.'},
 'de': {'Backup email settings': 'Einstellungen der Ersatz-E-Mail',
        'Recover your registered email': 'Registrierte E-Mail wiederherstellen',
        'A verified backup email is configured.': 'Eine bestätigte Ersatz-E-Mail ist eingerichtet.',
        'No verified backup email yet.': 'Noch keine bestätigte Ersatz-E-Mail vorhanden.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'Zum Hinzufügen oder '
                                                                                     'Ändern bestätigen Sie '
                                                                                     'Ihre registrierte und '
                                                                                     'die neue '
                                                                                     'Ersatz-E-Mail.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'Geben '
                                                                                                                                    'Sie '
                                                                                                                                    'Ihre '
                                                                                                                                    'zuvor '
                                                                                                                                    'bestätigte '
                                                                                                                                    'Ersatz-E-Mail '
                                                                                                                                    'ein. '
                                                                                                                                    'Ihre '
                                                                                                                                    'registrierte '
                                                                                                                                    'Adresse '
                                                                                                                                    'wird '
                                                                                                                                    'erst '
                                                                                                                                    'nach '
                                                                                                                                    'der '
                                                                                                                                    'Bestätigung '
                                                                                                                                    'ausschließlich '
                                                                                                                                    'dorthin '
                                                                                                                                    'gesendet.',
        'Backup email': 'Ersatz-E-Mail',
        'Send verification code(s)': 'Bestätigungscodes senden',
        'Registered inbox code': 'Code der registrierten E-Mail',
        'Backup inbox code': 'Code der Ersatz-E-Mail',
        'Verify': 'Bestätigen',
        'Verify and remove current backup': 'Bestätigen und aktuelle Ersatz-E-Mail entfernen',
        'Go back': 'Zurück',
        'Manage verified backup email': 'Bestätigte Ersatz-E-Mail verwalten',
        'Enter a valid backup email address.': 'Geben Sie eine gültige Ersatz-E-Mail ein.',
        'Too many requests. Try again in 15 minutes.': 'Zu viele Anfragen. Versuchen Sie es in 15 Minuten '
                                                       'erneut.',
        'Use a different backup email address.': 'Verwenden Sie eine andere Ersatz-E-Mail.',
        'Wait 60 seconds before requesting a new code.': 'Warten Sie 60 Sekunden, bevor Sie einen neuen Code '
                                                         'anfordern.',
        'Email delivery failed. Try again later.': 'E-Mail konnte nicht gesendet werden. Versuchen Sie es '
                                                   'später erneut.',
        'Check your email for verification codes.': 'Prüfen Sie Ihre E-Mails auf Bestätigungscodes.',
        'Request a new code first.': 'Fordern Sie zuerst einen neuen Code an.',
        'Enter the six-digit code(s).': 'Geben Sie die sechsstelligen Codes ein.',
        'Incorrect or expired code. Request a new code if needed.': 'Code falsch oder abgelaufen. Fordern '
                                                                    'Sie bei Bedarf einen neuen Code an.',
        'Account changed. Start again.': 'Das Konto hat sich geändert. Beginnen Sie erneut.',
        'This backup address cannot be used. Choose another.': 'Diese Ersatz-E-Mail kann nicht verwendet '
                                                               'werden. Wählen Sie eine andere.',
        'Enter your currently verified backup address to remove it.': 'Geben Sie zum Entfernen Ihre aktuell '
                                                                      'bestätigte Ersatz-E-Mail ein.',
        'Backup email removed.': 'Ersatz-E-Mail entfernt.',
        'Backup email verified successfully.': 'Ersatz-E-Mail erfolgreich bestätigt.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'Wenn '
                                                                                                          'ein '
                                                                                                          'passendes '
                                                                                                          'Konto '
                                                                                                          'existiert, '
                                                                                                          'wird '
                                                                                                          'dessen '
                                                                                                          'registrierte '
                                                                                                          'Adresse '
                                                                                                          'an '
                                                                                                          'Ihre '
                                                                                                          'bestätigte '
                                                                                                          'Ersatz-E-Mail '
                                                                                                          'gesendet.'},
 'fr': {'Backup email settings': 'Paramètres de l’adresse de secours',
        'Recover your registered email': 'Récupérer votre adresse inscrite',
        'A verified backup email is configured.': 'Une adresse de secours vérifiée est configurée.',
        'No verified backup email yet.': 'Aucune adresse de secours vérifiée pour le moment.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'Pour l’ajouter ou la '
                                                                                     'remplacer, vérifiez '
                                                                                     'les deux boîtes de '
                                                                                     'réception : celle de '
                                                                                     'votre adresse inscrite '
                                                                                     'et celle de la '
                                                                                     'nouvelle adresse de '
                                                                                     'secours.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'Saisissez '
                                                                                                                                    'votre '
                                                                                                                                    'adresse '
                                                                                                                                    'de '
                                                                                                                                    'secours '
                                                                                                                                    'déjà '
                                                                                                                                    'vérifiée. '
                                                                                                                                    'Votre '
                                                                                                                                    'adresse '
                                                                                                                                    'inscrite '
                                                                                                                                    'sera '
                                                                                                                                    'envoyée '
                                                                                                                                    'uniquement '
                                                                                                                                    'à '
                                                                                                                                    'cette '
                                                                                                                                    'boîte '
                                                                                                                                    'après '
                                                                                                                                    'vérification.',
        'Backup email': 'Adresse de secours',
        'Send verification code(s)': 'Envoyer les codes de vérification',
        'Registered inbox code': 'Code de la boîte inscrite',
        'Backup inbox code': 'Code de la boîte de secours',
        'Verify': 'Vérifier',
        'Verify and remove current backup': 'Vérifier et supprimer l’adresse de secours actuelle',
        'Go back': 'Retour',
        'Manage verified backup email': 'Gérer l’adresse de secours vérifiée',
        'Enter a valid backup email address.': 'Saisissez une adresse de secours valide.',
        'Too many requests. Try again in 15 minutes.': 'Trop de demandes. Réessayez dans 15 minutes.',
        'Use a different backup email address.': 'Utilisez une autre adresse de secours.',
        'Wait 60 seconds before requesting a new code.': 'Attendez 60 secondes avant de demander un nouveau '
                                                         'code.',
        'Email delivery failed. Try again later.': 'Échec de l’envoi. Réessayez plus tard.',
        'Check your email for verification codes.': 'Consultez vos e-mails pour trouver les codes de '
                                                    'vérification.',
        'Request a new code first.': 'Demandez d’abord un nouveau code.',
        'Enter the six-digit code(s).': 'Saisissez les codes à six chiffres.',
        'Incorrect or expired code. Request a new code if needed.': 'Code incorrect ou expiré. Demandez-en '
                                                                    'un nouveau si nécessaire.',
        'Account changed. Start again.': 'Le compte a changé. Recommencez.',
        'This backup address cannot be used. Choose another.': 'Cette adresse de secours ne peut pas être '
                                                               'utilisée. Choisissez-en une autre.',
        'Enter your currently verified backup address to remove it.': 'Saisissez votre adresse de secours '
                                                                      'actuellement vérifiée pour la '
                                                                      'supprimer.',
        'Backup email removed.': 'Adresse de secours supprimée.',
        'Backup email verified successfully.': 'Adresse de secours vérifiée avec succès.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'Si '
                                                                                                          'un '
                                                                                                          'compte '
                                                                                                          'correspondant '
                                                                                                          'existe, '
                                                                                                          'son '
                                                                                                          'adresse '
                                                                                                          'inscrite '
                                                                                                          'sera '
                                                                                                          'envoyée '
                                                                                                          'à '
                                                                                                          'votre '
                                                                                                          'boîte '
                                                                                                          'de '
                                                                                                          'secours '
                                                                                                          'vérifiée.'},
 'es': {'Backup email settings': 'Configuración del correo de respaldo',
        'Recover your registered email': 'Recuperar tu correo registrado',
        'A verified backup email is configured.': 'Hay un correo de respaldo verificado configurado.',
        'No verified backup email yet.': 'Aún no hay un correo de respaldo verificado.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'Para añadirlo o '
                                                                                     'sustituirlo, verifica '
                                                                                     'tanto tu buzón '
                                                                                     'registrado como el '
                                                                                     'nuevo buzón de '
                                                                                     'respaldo.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'Introduce '
                                                                                                                                    'tu '
                                                                                                                                    'correo '
                                                                                                                                    'de '
                                                                                                                                    'respaldo '
                                                                                                                                    'previamente '
                                                                                                                                    'verificado. '
                                                                                                                                    'Tu '
                                                                                                                                    'dirección '
                                                                                                                                    'registrada '
                                                                                                                                    'solo '
                                                                                                                                    'se '
                                                                                                                                    'enviará '
                                                                                                                                    'a '
                                                                                                                                    'ese '
                                                                                                                                    'buzón '
                                                                                                                                    'tras '
                                                                                                                                    'la '
                                                                                                                                    'verificación.',
        'Backup email': 'Correo de respaldo',
        'Send verification code(s)': 'Enviar códigos de verificación',
        'Registered inbox code': 'Código del buzón registrado',
        'Backup inbox code': 'Código del buzón de respaldo',
        'Verify': 'Verificar',
        'Verify and remove current backup': 'Verificar y eliminar el correo de respaldo actual',
        'Go back': 'Volver',
        'Manage verified backup email': 'Gestionar el correo de respaldo verificado',
        'Enter a valid backup email address.': 'Introduce un correo de respaldo válido.',
        'Too many requests. Try again in 15 minutes.': 'Demasiadas solicitudes. Inténtalo de nuevo en 15 '
                                                       'minutos.',
        'Use a different backup email address.': 'Usa otro correo de respaldo.',
        'Wait 60 seconds before requesting a new code.': 'Espera 60 segundos antes de solicitar otro código.',
        'Email delivery failed. Try again later.': 'No se pudo enviar el correo. Inténtalo más tarde.',
        'Check your email for verification codes.': 'Revisa tu correo para obtener los códigos de '
                                                    'verificación.',
        'Request a new code first.': 'Solicita primero un código nuevo.',
        'Enter the six-digit code(s).': 'Introduce los códigos de seis dígitos.',
        'Incorrect or expired code. Request a new code if needed.': 'Código incorrecto o caducado. Solicita '
                                                                    'uno nuevo si es necesario.',
        'Account changed. Start again.': 'La cuenta ha cambiado. Empieza de nuevo.',
        'This backup address cannot be used. Choose another.': 'No se puede usar este correo de respaldo. '
                                                               'Elige otro.',
        'Enter your currently verified backup address to remove it.': 'Introduce tu correo de respaldo '
                                                                      'actualmente verificado para '
                                                                      'eliminarlo.',
        'Backup email removed.': 'Correo de respaldo eliminado.',
        'Backup email verified successfully.': 'Correo de respaldo verificado correctamente.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'Si '
                                                                                                          'existe '
                                                                                                          'una '
                                                                                                          'cuenta '
                                                                                                          'coincidente, '
                                                                                                          'su '
                                                                                                          'correo '
                                                                                                          'registrado '
                                                                                                          'se '
                                                                                                          'enviará '
                                                                                                          'a '
                                                                                                          'tu '
                                                                                                          'buzón '
                                                                                                          'de '
                                                                                                          'respaldo '
                                                                                                          'verificado.'},
 'it': {'Backup email settings': 'Impostazioni e-mail di riserva',
        'Recover your registered email': 'Recupera la tua e-mail registrata',
        'A verified backup email is configured.': 'È configurata un’e-mail di riserva verificata.',
        'No verified backup email yet.': 'Non è ancora presente un’e-mail di riserva verificata.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'Per aggiungerla o '
                                                                                     'sostituirla, verifica '
                                                                                     'sia la casella '
                                                                                     'registrata sia la '
                                                                                     'nuova casella di '
                                                                                     'riserva.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'Inserisci '
                                                                                                                                    'l’e-mail '
                                                                                                                                    'di '
                                                                                                                                    'riserva '
                                                                                                                                    'già '
                                                                                                                                    'verificata. '
                                                                                                                                    'L’indirizzo '
                                                                                                                                    'registrato '
                                                                                                                                    'verrà '
                                                                                                                                    'inviato '
                                                                                                                                    'solo '
                                                                                                                                    'a '
                                                                                                                                    'quella '
                                                                                                                                    'casella '
                                                                                                                                    'dopo '
                                                                                                                                    'la '
                                                                                                                                    'verifica.',
        'Backup email': 'E-mail di riserva',
        'Send verification code(s)': 'Invia i codici di verifica',
        'Registered inbox code': 'Codice della casella registrata',
        'Backup inbox code': 'Codice della casella di riserva',
        'Verify': 'Verifica',
        'Verify and remove current backup': 'Verifica e rimuovi l’e-mail di riserva attuale',
        'Go back': 'Indietro',
        'Manage verified backup email': 'Gestisci l’e-mail di riserva verificata',
        'Enter a valid backup email address.': 'Inserisci un’e-mail di riserva valida.',
        'Too many requests. Try again in 15 minutes.': 'Troppe richieste. Riprova tra 15 minuti.',
        'Use a different backup email address.': 'Usa un altro indirizzo e-mail di riserva.',
        'Wait 60 seconds before requesting a new code.': 'Attendi 60 secondi prima di richiedere un nuovo '
                                                         'codice.',
        'Email delivery failed. Try again later.': 'Invio non riuscito. Riprova più tardi.',
        'Check your email for verification codes.': 'Controlla la posta per i codici di verifica.',
        'Request a new code first.': 'Richiedi prima un nuovo codice.',
        'Enter the six-digit code(s).': 'Inserisci i codici a sei cifre.',
        'Incorrect or expired code. Request a new code if needed.': 'Codice errato o scaduto. Richiedine uno '
                                                                    'nuovo se necessario.',
        'Account changed. Start again.': 'L’account è cambiato. Ricomincia.',
        'This backup address cannot be used. Choose another.': 'Questo indirizzo di riserva non può essere '
                                                               'utilizzato. Scegline un altro.',
        'Enter your currently verified backup address to remove it.': 'Inserisci l’indirizzo di riserva '
                                                                      'attualmente verificato per '
                                                                      'rimuoverlo.',
        'Backup email removed.': 'E-mail di riserva rimossa.',
        'Backup email verified successfully.': 'E-mail di riserva verificata con successo.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'Se '
                                                                                                          'esiste '
                                                                                                          'un '
                                                                                                          'account '
                                                                                                          'corrispondente, '
                                                                                                          'la '
                                                                                                          'sua '
                                                                                                          'e-mail '
                                                                                                          'registrata '
                                                                                                          'verrà '
                                                                                                          'inviata '
                                                                                                          'alla '
                                                                                                          'tua '
                                                                                                          'casella '
                                                                                                          'di '
                                                                                                          'riserva '
                                                                                                          'verificata.'},
 'pt': {'Backup email settings': 'Configurações do e-mail alternativo',
        'Recover your registered email': 'Recuperar seu e-mail cadastrado',
        'A verified backup email is configured.': 'Um e-mail alternativo verificado está configurado.',
        'No verified backup email yet.': 'Ainda não há um e-mail alternativo verificado.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'Para adicionar ou '
                                                                                     'substituir, verifique '
                                                                                     'tanto a caixa '
                                                                                     'cadastrada quanto a '
                                                                                     'nova caixa '
                                                                                     'alternativa.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'Digite '
                                                                                                                                    'seu '
                                                                                                                                    'e-mail '
                                                                                                                                    'alternativo '
                                                                                                                                    'já '
                                                                                                                                    'verificado. '
                                                                                                                                    'Seu '
                                                                                                                                    'endereço '
                                                                                                                                    'cadastrado '
                                                                                                                                    'só '
                                                                                                                                    'será '
                                                                                                                                    'enviado '
                                                                                                                                    'a '
                                                                                                                                    'essa '
                                                                                                                                    'caixa '
                                                                                                                                    'após '
                                                                                                                                    'a '
                                                                                                                                    'verificação.',
        'Backup email': 'E-mail alternativo',
        'Send verification code(s)': 'Enviar códigos de verificação',
        'Registered inbox code': 'Código da caixa cadastrada',
        'Backup inbox code': 'Código da caixa alternativa',
        'Verify': 'Verificar',
        'Verify and remove current backup': 'Verificar e remover o e-mail alternativo atual',
        'Go back': 'Voltar',
        'Manage verified backup email': 'Gerenciar e-mail alternativo verificado',
        'Enter a valid backup email address.': 'Digite um e-mail alternativo válido.',
        'Too many requests. Try again in 15 minutes.': 'Muitas solicitações. Tente novamente em 15 minutos.',
        'Use a different backup email address.': 'Use outro e-mail alternativo.',
        'Wait 60 seconds before requesting a new code.': 'Aguarde 60 segundos antes de solicitar outro '
                                                         'código.',
        'Email delivery failed. Try again later.': 'Falha no envio do e-mail. Tente mais tarde.',
        'Check your email for verification codes.': 'Verifique seu e-mail para obter os códigos.',
        'Request a new code first.': 'Solicite primeiro um novo código.',
        'Enter the six-digit code(s).': 'Digite os códigos de seis dígitos.',
        'Incorrect or expired code. Request a new code if needed.': 'Código incorreto ou expirado. Solicite '
                                                                    'outro se necessário.',
        'Account changed. Start again.': 'A conta mudou. Comece novamente.',
        'This backup address cannot be used. Choose another.': 'Este e-mail alternativo não pode ser usado. '
                                                               'Escolha outro.',
        'Enter your currently verified backup address to remove it.': 'Digite seu endereço alternativo '
                                                                      'atualmente verificado para removê-lo.',
        'Backup email removed.': 'E-mail alternativo removido.',
        'Backup email verified successfully.': 'E-mail alternativo verificado com sucesso.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'Se '
                                                                                                          'existir '
                                                                                                          'uma '
                                                                                                          'conta '
                                                                                                          'correspondente, '
                                                                                                          'o '
                                                                                                          'e-mail '
                                                                                                          'cadastrado '
                                                                                                          'será '
                                                                                                          'enviado '
                                                                                                          'à '
                                                                                                          'sua '
                                                                                                          'caixa '
                                                                                                          'alternativa '
                                                                                                          'verificada.'},
 'ru': {'Backup email settings': 'Настройки резервной почты',
        'Recover your registered email': 'Восстановление зарегистрированной почты',
        'A verified backup email is configured.': 'Настроен подтверждённый резервный адрес.',
        'No verified backup email yet.': 'Подтверждённого резервного адреса пока нет.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'Чтобы добавить или '
                                                                                     'заменить его, '
                                                                                     'подтвердите доступ к '
                                                                                     'зарегистрированному и '
                                                                                     'новому резервному '
                                                                                     'ящику.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'Введите '
                                                                                                                                    'ранее '
                                                                                                                                    'подтверждённый '
                                                                                                                                    'резервный '
                                                                                                                                    'адрес. '
                                                                                                                                    'Зарегистрированный '
                                                                                                                                    'адрес '
                                                                                                                                    'будет '
                                                                                                                                    'отправлен '
                                                                                                                                    'только '
                                                                                                                                    'на '
                                                                                                                                    'него '
                                                                                                                                    'после '
                                                                                                                                    'проверки.',
        'Backup email': 'Резервная почта',
        'Send verification code(s)': 'Отправить коды подтверждения',
        'Registered inbox code': 'Код из зарегистрированного ящика',
        'Backup inbox code': 'Код из резервного ящика',
        'Verify': 'Подтвердить',
        'Verify and remove current backup': 'Подтвердить и удалить текущий резервный адрес',
        'Go back': 'Назад',
        'Manage verified backup email': 'Управление подтверждённой резервной почтой',
        'Enter a valid backup email address.': 'Введите действительный резервный адрес.',
        'Too many requests. Try again in 15 minutes.': 'Слишком много запросов. Повторите через 15 минут.',
        'Use a different backup email address.': 'Используйте другой резервный адрес.',
        'Wait 60 seconds before requesting a new code.': 'Подождите 60 секунд перед запросом нового кода.',
        'Email delivery failed. Try again later.': 'Не удалось отправить письмо. Повторите позже.',
        'Check your email for verification codes.': 'Проверьте почту, чтобы получить коды подтверждения.',
        'Request a new code first.': 'Сначала запросите новый код.',
        'Enter the six-digit code(s).': 'Введите шестизначные коды.',
        'Incorrect or expired code. Request a new code if needed.': 'Код неверен или истёк. При '
                                                                    'необходимости запросите новый.',
        'Account changed. Start again.': 'Аккаунт изменился. Начните заново.',
        'This backup address cannot be used. Choose another.': 'Этот резервный адрес использовать нельзя. '
                                                               'Выберите другой.',
        'Enter your currently verified backup address to remove it.': 'Для удаления введите текущий '
                                                                      'подтверждённый резервный адрес.',
        'Backup email removed.': 'Резервный адрес удалён.',
        'Backup email verified successfully.': 'Резервный адрес успешно подтверждён.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'Если '
                                                                                                          'подходящий '
                                                                                                          'аккаунт '
                                                                                                          'существует, '
                                                                                                          'его '
                                                                                                          'зарегистрированный '
                                                                                                          'адрес '
                                                                                                          'будет '
                                                                                                          'отправлен '
                                                                                                          'на '
                                                                                                          'вашу '
                                                                                                          'подтверждённую '
                                                                                                          'резервную '
                                                                                                          'почту.'},
 'zh': {'Backup email settings': '备用邮箱设置',
        'Recover your registered email': '找回注册邮箱',
        'A verified backup email is configured.': '已设置经过验证的备用邮箱。',
        'No verified backup email yet.': '尚未设置经过验证的备用邮箱。',
        'To add or replace it, verify both your registered and new backup inboxes.': '添加或更换备用邮箱时，请验证注册邮箱和新的备用邮箱。',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': '请输入之前验证过的备用邮箱。验证成功后，注册邮箱地址只会发送至该备用邮箱。',
        'Backup email': '备用邮箱',
        'Send verification code(s)': '发送验证码',
        'Registered inbox code': '注册邮箱验证码',
        'Backup inbox code': '备用邮箱验证码',
        'Verify': '验证',
        'Verify and remove current backup': '验证并移除当前备用邮箱',
        'Go back': '返回',
        'Manage verified backup email': '管理已验证的备用邮箱',
        'Enter a valid backup email address.': '请输入有效的备用邮箱地址。',
        'Too many requests. Try again in 15 minutes.': '请求过多，请在 15 分钟后重试。',
        'Use a different backup email address.': '请使用另一个备用邮箱地址。',
        'Wait 60 seconds before requesting a new code.': '请等待 60 秒后再申请新验证码。',
        'Email delivery failed. Try again later.': '邮件发送失败，请稍后重试。',
        'Check your email for verification codes.': '请查收邮件中的验证码。',
        'Request a new code first.': '请先申请新的验证码。',
        'Enter the six-digit code(s).': '请输入六位验证码。',
        'Incorrect or expired code. Request a new code if needed.': '验证码错误或已过期，请按需重新申请。',
        'Account changed. Start again.': '账户已变更，请重新开始。',
        'This backup address cannot be used. Choose another.': '无法使用此备用邮箱，请选择其他地址。',
        'Enter your currently verified backup address to remove it.': '要移除备用邮箱，请输入当前已验证的备用邮箱地址。',
        'Backup email removed.': '已移除备用邮箱。',
        'Backup email verified successfully.': '备用邮箱验证成功。',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': '如果存在匹配的账户，其注册邮箱地址将发送至您已验证的备用邮箱。'},
 'ja': {'Backup email settings': '予備メール設定',
        'Recover your registered email': '登録メールアドレスを復元',
        'A verified backup email is configured.': '認証済みの予備メールが設定されています。',
        'No verified backup email yet.': '認証済みの予備メールはまだありません。',
        'To add or replace it, verify both your registered and new backup inboxes.': '追加・変更するには、登録メールと新しい予備メールの両方を認証してください。',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': '以前認証した予備メールを入力してください。認証後、登録メールアドレスはその受信箱にのみ送信されます。',
        'Backup email': '予備メール',
        'Send verification code(s)': '確認コードを送信',
        'Registered inbox code': '登録メールの確認コード',
        'Backup inbox code': '予備メールの確認コード',
        'Verify': '確認',
        'Verify and remove current backup': '確認して現在の予備メールを削除',
        'Go back': '戻る',
        'Manage verified backup email': '認証済みの予備メールを管理',
        'Enter a valid backup email address.': '有効な予備メールアドレスを入力してください。',
        'Too many requests. Try again in 15 minutes.': 'リクエストが多すぎます。15分後に再試行してください。',
        'Use a different backup email address.': '別の予備メールアドレスを使用してください。',
        'Wait 60 seconds before requesting a new code.': '新しいコードを要求する前に60秒待ってください。',
        'Email delivery failed. Try again later.': 'メールの送信に失敗しました。後で再試行してください。',
        'Check your email for verification codes.': 'メールで確認コードを確認してください。',
        'Request a new code first.': 'まず新しいコードを要求してください。',
        'Enter the six-digit code(s).': '6桁のコードを入力してください。',
        'Incorrect or expired code. Request a new code if needed.': 'コードが正しくないか期限切れです。必要なら新しいコードを要求してください。',
        'Account changed. Start again.': 'アカウントが変更されました。最初からやり直してください。',
        'This backup address cannot be used. Choose another.': 'この予備メールは使用できません。別のアドレスを選択してください。',
        'Enter your currently verified backup address to remove it.': '削除するには現在認証済みの予備メールを入力してください。',
        'Backup email removed.': '予備メールを削除しました。',
        'Backup email verified successfully.': '予備メールを認証しました。',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': '一致するアカウントが存在する場合、その登録メールアドレスは認証済みの予備メールに送信されます。'},
 'ko': {'Backup email settings': '백업 이메일 설정',
        'Recover your registered email': '등록 이메일 복구',
        'A verified backup email is configured.': '인증된 백업 이메일이 설정되어 있습니다.',
        'No verified backup email yet.': '아직 인증된 백업 이메일이 없습니다.',
        'To add or replace it, verify both your registered and new backup inboxes.': '추가하거나 변경하려면 등록 이메일과 새 '
                                                                                     '백업 이메일을 모두 인증하세요.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': '이전에 '
                                                                                                                                    '인증한 '
                                                                                                                                    '백업 '
                                                                                                                                    '이메일을 '
                                                                                                                                    '입력하세요. '
                                                                                                                                    '인증 '
                                                                                                                                    '후 '
                                                                                                                                    '등록 '
                                                                                                                                    '이메일 '
                                                                                                                                    '주소는 '
                                                                                                                                    '해당 '
                                                                                                                                    '백업 '
                                                                                                                                    '이메일로만 '
                                                                                                                                    '전송됩니다.',
        'Backup email': '백업 이메일',
        'Send verification code(s)': '인증 코드 보내기',
        'Registered inbox code': '등록 이메일 인증 코드',
        'Backup inbox code': '백업 이메일 인증 코드',
        'Verify': '인증',
        'Verify and remove current backup': '인증하고 현재 백업 이메일 삭제',
        'Go back': '뒤로',
        'Manage verified backup email': '인증된 백업 이메일 관리',
        'Enter a valid backup email address.': '유효한 백업 이메일 주소를 입력하세요.',
        'Too many requests. Try again in 15 minutes.': '요청이 너무 많습니다. 15분 후 다시 시도하세요.',
        'Use a different backup email address.': '다른 백업 이메일 주소를 사용하세요.',
        'Wait 60 seconds before requesting a new code.': '새 코드를 요청하기 전에 60초 기다리세요.',
        'Email delivery failed. Try again later.': '이메일 전송에 실패했습니다. 나중에 다시 시도하세요.',
        'Check your email for verification codes.': '이메일에서 인증 코드를 확인하세요.',
        'Request a new code first.': '먼저 새 코드를 요청하세요.',
        'Enter the six-digit code(s).': '6자리 코드를 입력하세요.',
        'Incorrect or expired code. Request a new code if needed.': '코드가 잘못되었거나 만료되었습니다. 필요하면 새 코드를 요청하세요.',
        'Account changed. Start again.': '계정이 변경되었습니다. 처음부터 다시 시작하세요.',
        'This backup address cannot be used. Choose another.': '이 백업 이메일은 사용할 수 없습니다. 다른 주소를 선택하세요.',
        'Enter your currently verified backup address to remove it.': '삭제하려면 현재 인증된 백업 이메일 주소를 입력하세요.',
        'Backup email removed.': '백업 이메일이 삭제되었습니다.',
        'Backup email verified successfully.': '백업 이메일이 인증되었습니다.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': '일치하는 '
                                                                                                          '계정이 '
                                                                                                          '있는 '
                                                                                                          '경우 '
                                                                                                          '등록 '
                                                                                                          '이메일 '
                                                                                                          '주소가 '
                                                                                                          '인증된 '
                                                                                                          '백업 '
                                                                                                          '이메일로 '
                                                                                                          '전송됩니다.'},
 'hi': {'Backup email settings': 'बैकअप ईमेल सेटिंग्स',
        'Recover your registered email': 'अपना पंजीकृत ईमेल वापस पाएँ',
        'A verified backup email is configured.': 'सत्यापित बैकअप ईमेल सेट है।',
        'No verified backup email yet.': 'अभी कोई सत्यापित बैकअप ईमेल नहीं है।',
        'To add or replace it, verify both your registered and new backup inboxes.': 'जोड़ने या बदलने के लिए '
                                                                                     'पंजीकृत और नए बैकअप, '
                                                                                     'दोनों ईमेल इनबॉक्स '
                                                                                     'सत्यापित करें।',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'पहले '
                                                                                                                                    'सत्यापित '
                                                                                                                                    'किया '
                                                                                                                                    'गया '
                                                                                                                                    'बैकअप '
                                                                                                                                    'ईमेल '
                                                                                                                                    'दर्ज '
                                                                                                                                    'करें। '
                                                                                                                                    'सत्यापन '
                                                                                                                                    'के '
                                                                                                                                    'बाद '
                                                                                                                                    'पंजीकृत '
                                                                                                                                    'पता '
                                                                                                                                    'केवल '
                                                                                                                                    'उसी '
                                                                                                                                    'इनबॉक्स '
                                                                                                                                    'में '
                                                                                                                                    'भेजा '
                                                                                                                                    'जाएगा।',
        'Backup email': 'बैकअप ईमेल',
        'Send verification code(s)': 'सत्यापन कोड भेजें',
        'Registered inbox code': 'पंजीकृत ईमेल का कोड',
        'Backup inbox code': 'बैकअप ईमेल का कोड',
        'Verify': 'सत्यापित करें',
        'Verify and remove current backup': 'सत्यापित करें और वर्तमान बैकअप हटाएँ',
        'Go back': 'वापस जाएँ',
        'Manage verified backup email': 'सत्यापित बैकअप ईमेल प्रबंधित करें',
        'Enter a valid backup email address.': 'मान्य बैकअप ईमेल पता दर्ज करें।',
        'Too many requests. Try again in 15 minutes.': 'बहुत अधिक अनुरोध। 15 मिनट बाद फिर कोशिश करें।',
        'Use a different backup email address.': 'कोई दूसरा बैकअप ईमेल पता उपयोग करें।',
        'Wait 60 seconds before requesting a new code.': 'नया कोड माँगने से पहले 60 सेकंड प्रतीक्षा करें।',
        'Email delivery failed. Try again later.': 'ईमेल भेजने में विफलता। बाद में फिर कोशिश करें।',
        'Check your email for verification codes.': 'सत्यापन कोड के लिए ईमेल देखें।',
        'Request a new code first.': 'पहले नया कोड माँगें।',
        'Enter the six-digit code(s).': 'छह अंकों वाले कोड दर्ज करें।',
        'Incorrect or expired code. Request a new code if needed.': 'कोड गलत है या समय सीमा समाप्त हो गई है। '
                                                                    'आवश्यकता होने पर नया कोड माँगें।',
        'Account changed. Start again.': 'खाता बदल गया है। फिर से शुरू करें।',
        'This backup address cannot be used. Choose another.': 'यह बैकअप पता उपयोग नहीं किया जा सकता। दूसरा '
                                                               'चुनें।',
        'Enter your currently verified backup address to remove it.': 'हटाने के लिए वर्तमान सत्यापित बैकअप '
                                                                      'पता दर्ज करें।',
        'Backup email removed.': 'बैकअप ईमेल हटा दिया गया।',
        'Backup email verified successfully.': 'बैकअप ईमेल सफलतापूर्वक सत्यापित हुआ।',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'यदि '
                                                                                                          'मेल '
                                                                                                          'खाता '
                                                                                                          'मौजूद '
                                                                                                          'है, '
                                                                                                          'तो '
                                                                                                          'उसका '
                                                                                                          'पंजीकृत '
                                                                                                          'ईमेल '
                                                                                                          'आपके '
                                                                                                          'सत्यापित '
                                                                                                          'बैकअप '
                                                                                                          'इनबॉक्स '
                                                                                                          'में '
                                                                                                          'भेजा '
                                                                                                          'जाएगा।'},
 'ur': {'Backup email settings': 'بیک اپ ای میل کی ترتیبات',
        'Recover your registered email': 'اپنی رجسٹرڈ ای میل بازیافت کریں',
        'A verified backup email is configured.': 'تصدیق شدہ بیک اپ ای میل مقرر ہے۔',
        'No verified backup email yet.': 'ابھی کوئی تصدیق شدہ بیک اپ ای میل نہیں ہے۔',
        'To add or replace it, verify both your registered and new backup inboxes.': 'شامل کرنے یا تبدیل '
                                                                                     'کرنے کے لیے رجسٹرڈ اور '
                                                                                     'نئی بیک اپ دونوں ای '
                                                                                     'میلز کی تصدیق کریں۔',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'پہلے '
                                                                                                                                    'سے '
                                                                                                                                    'تصدیق '
                                                                                                                                    'شدہ '
                                                                                                                                    'بیک '
                                                                                                                                    'اپ '
                                                                                                                                    'ای '
                                                                                                                                    'میل '
                                                                                                                                    'درج '
                                                                                                                                    'کریں۔ '
                                                                                                                                    'تصدیق '
                                                                                                                                    'کے '
                                                                                                                                    'بعد '
                                                                                                                                    'رجسٹرڈ '
                                                                                                                                    'پتہ '
                                                                                                                                    'صرف '
                                                                                                                                    'اسی '
                                                                                                                                    'ان '
                                                                                                                                    'باکس '
                                                                                                                                    'میں '
                                                                                                                                    'بھیجا '
                                                                                                                                    'جائے '
                                                                                                                                    'گا۔',
        'Backup email': 'بیک اپ ای میل',
        'Send verification code(s)': 'تصدیقی کوڈ بھیجیں',
        'Registered inbox code': 'رجسٹرڈ ان باکس کا کوڈ',
        'Backup inbox code': 'بیک اپ ان باکس کا کوڈ',
        'Verify': 'تصدیق کریں',
        'Verify and remove current backup': 'تصدیق کریں اور موجودہ بیک اپ ہٹائیں',
        'Go back': 'واپس جائیں',
        'Manage verified backup email': 'تصدیق شدہ بیک اپ ای میل منظم کریں',
        'Enter a valid backup email address.': 'درست بیک اپ ای میل پتہ درج کریں۔',
        'Too many requests. Try again in 15 minutes.': 'بہت زیادہ درخواستیں۔ 15 منٹ بعد دوبارہ کوشش کریں۔',
        'Use a different backup email address.': 'دوسرا بیک اپ ای میل پتہ استعمال کریں۔',
        'Wait 60 seconds before requesting a new code.': 'نیا کوڈ مانگنے سے پہلے 60 سیکنڈ انتظار کریں۔',
        'Email delivery failed. Try again later.': 'ای میل نہیں بھیجی جا سکی۔ بعد میں دوبارہ کوشش کریں۔',
        'Check your email for verification codes.': 'تصدیقی کوڈ کے لیے اپنی ای میل دیکھیں۔',
        'Request a new code first.': 'پہلے نیا کوڈ مانگیں۔',
        'Enter the six-digit code(s).': 'چھ ہندسوں والے کوڈ درج کریں۔',
        'Incorrect or expired code. Request a new code if needed.': 'کوڈ غلط ہے یا میعاد ختم ہو گئی ہے۔ '
                                                                    'ضرورت ہو تو نیا کوڈ مانگیں۔',
        'Account changed. Start again.': 'اکاؤنٹ بدل گیا ہے۔ دوبارہ شروع کریں۔',
        'This backup address cannot be used. Choose another.': 'یہ بیک اپ پتہ استعمال نہیں ہو سکتا۔ دوسرا '
                                                               'منتخب کریں۔',
        'Enter your currently verified backup address to remove it.': 'ہٹانے کے لیے موجودہ تصدیق شدہ بیک اپ '
                                                                      'پتہ درج کریں۔',
        'Backup email removed.': 'بیک اپ ای میل ہٹا دی گئی۔',
        'Backup email verified successfully.': 'بیک اپ ای میل کی تصدیق کامیاب رہی۔',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'اگر '
                                                                                                          'متعلقہ '
                                                                                                          'اکاؤنٹ '
                                                                                                          'موجود '
                                                                                                          'ہے '
                                                                                                          'تو '
                                                                                                          'اس '
                                                                                                          'کی '
                                                                                                          'رجسٹرڈ '
                                                                                                          'ای '
                                                                                                          'میل '
                                                                                                          'آپ '
                                                                                                          'کے '
                                                                                                          'تصدیق '
                                                                                                          'شدہ '
                                                                                                          'بیک '
                                                                                                          'اپ '
                                                                                                          'ان '
                                                                                                          'باکس '
                                                                                                          'میں '
                                                                                                          'بھیجی '
                                                                                                          'جائے '
                                                                                                          'گی۔'},
 'fa': {'Backup email settings': 'تنظیمات ایمیل پشتیبان',
        'Recover your registered email': 'بازیابی ایمیل ثبت\u200cشده',
        'A verified backup email is configured.': 'ایمیل پشتیبان تأییدشده تنظیم شده است.',
        'No verified backup email yet.': 'هنوز ایمیل پشتیبان تأییدشده وجود ندارد.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'برای افزودن یا '
                                                                                     'جایگزینی، صندوق ایمیل '
                                                                                     'ثبت\u200cشده و ایمیل '
                                                                                     'پشتیبان جدید را تأیید '
                                                                                     'کنید.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'ایمیل '
                                                                                                                                    'پشتیبان '
                                                                                                                                    'قبلاً '
                                                                                                                                    'تأییدشده '
                                                                                                                                    'را '
                                                                                                                                    'وارد '
                                                                                                                                    'کنید. '
                                                                                                                                    'پس '
                                                                                                                                    'از '
                                                                                                                                    'تأیید، '
                                                                                                                                    'نشانی '
                                                                                                                                    'ثبت\u200cشده '
                                                                                                                                    'فقط '
                                                                                                                                    'به '
                                                                                                                                    'همان '
                                                                                                                                    'صندوق '
                                                                                                                                    'ارسال '
                                                                                                                                    'می\u200cشود.',
        'Backup email': 'ایمیل پشتیبان',
        'Send verification code(s)': 'ارسال کدهای تأیید',
        'Registered inbox code': 'کد صندوق ایمیل ثبت\u200cشده',
        'Backup inbox code': 'کد صندوق ایمیل پشتیبان',
        'Verify': 'تأیید',
        'Verify and remove current backup': 'تأیید و حذف پشتیبان فعلی',
        'Go back': 'بازگشت',
        'Manage verified backup email': 'مدیریت ایمیل پشتیبان تأییدشده',
        'Enter a valid backup email address.': 'نشانی ایمیل پشتیبان معتبر وارد کنید.',
        'Too many requests. Try again in 15 minutes.': 'درخواست\u200cها بیش از حد است. پس از ۱۵ دقیقه دوباره '
                                                       'تلاش کنید.',
        'Use a different backup email address.': 'از نشانی ایمیل پشتیبان دیگری استفاده کنید.',
        'Wait 60 seconds before requesting a new code.': 'پیش از درخواست کد جدید ۶۰ ثانیه صبر کنید.',
        'Email delivery failed. Try again later.': 'ارسال ایمیل ناموفق بود. بعداً دوباره تلاش کنید.',
        'Check your email for verification codes.': 'برای دریافت کدهای تأیید ایمیل خود را بررسی کنید.',
        'Request a new code first.': 'ابتدا کد جدید درخواست کنید.',
        'Enter the six-digit code(s).': 'کدهای شش\u200cرقمی را وارد کنید.',
        'Incorrect or expired code. Request a new code if needed.': 'کد اشتباه یا منقضی شده است. در صورت '
                                                                    'نیاز کد جدید درخواست کنید.',
        'Account changed. Start again.': 'حساب تغییر کرده است. دوباره شروع کنید.',
        'This backup address cannot be used. Choose another.': 'این نشانی پشتیبان قابل استفاده نیست. نشانی '
                                                               'دیگری انتخاب کنید.',
        'Enter your currently verified backup address to remove it.': 'برای حذف، نشانی پشتیبان فعلیِ '
                                                                      'تأییدشده را وارد کنید.',
        'Backup email removed.': 'ایمیل پشتیبان حذف شد.',
        'Backup email verified successfully.': 'ایمیل پشتیبان با موفقیت تأیید شد.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'اگر '
                                                                                                          'حساب '
                                                                                                          'منطبقی '
                                                                                                          'وجود '
                                                                                                          'داشته '
                                                                                                          'باشد، '
                                                                                                          'ایمیل '
                                                                                                          'ثبت\u200cشده '
                                                                                                          'آن '
                                                                                                          'به '
                                                                                                          'صندوق '
                                                                                                          'پشتیبان '
                                                                                                          'تأییدشده '
                                                                                                          'شما '
                                                                                                          'ارسال '
                                                                                                          'می\u200cشود.'},
 'en': {'Backup email settings': 'Backup email settings',
        'Recover your registered email': 'Recover your registered email',
        'A verified backup email is configured.': 'A verified backup email is configured.',
        'No verified backup email yet.': 'No verified backup email yet.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'To add or replace it, '
                                                                                     'verify both your '
                                                                                     'registered and new '
                                                                                     'backup inboxes.',
        'Enter your previously verified backup email. Your registered address will only be sent to that inbox after verification.': 'Enter '
                                                                                                                                    'your '
                                                                                                                                    'previously '
                                                                                                                                    'verified '
                                                                                                                                    'backup '
                                                                                                                                    'email. '
                                                                                                                                    'Your '
                                                                                                                                    'registered '
                                                                                                                                    'address '
                                                                                                                                    'will '
                                                                                                                                    'only '
                                                                                                                                    'be '
                                                                                                                                    'sent '
                                                                                                                                    'to '
                                                                                                                                    'that '
                                                                                                                                    'inbox '
                                                                                                                                    'after '
                                                                                                                                    'verification.',
        'Backup email': 'Backup email',
        'Send verification code(s)': 'Send verification code(s)',
        'Registered inbox code': 'Registered inbox code',
        'Backup inbox code': 'Backup inbox code',
        'Verify': 'Verify',
        'Verify and remove current backup': 'Verify and remove current backup',
        'Go back': 'Go back',
        'Manage verified backup email': 'Manage verified backup email',
        'Enter a valid backup email address.': 'Enter a valid backup email address.',
        'Too many requests. Try again in 15 minutes.': 'Too many requests. Try again in 15 minutes.',
        'Use a different backup email address.': 'Use a different backup email address.',
        'Wait 60 seconds before requesting a new code.': 'Wait 60 seconds before requesting a new code.',
        'Email delivery failed. Try again later.': 'Email delivery failed. Try again later.',
        'Check your email for verification codes.': 'Check your email for verification codes.',
        'Request a new code first.': 'Request a new code first.',
        'Enter the six-digit code(s).': 'Enter the six-digit code(s).',
        'Incorrect or expired code. Request a new code if needed.': 'Incorrect or expired code. Request a '
                                                                    'new code if needed.',
        'Account changed. Start again.': 'Account changed. Start again.',
        'This backup address cannot be used. Choose another.': 'This backup address cannot be used. Choose '
                                                               'another.',
        'Enter your currently verified backup address to remove it.': 'Enter your currently verified backup '
                                                                      'address to remove it.',
        'Backup email removed.': 'Backup email removed.',
        'Backup email verified successfully.': 'Backup email verified successfully.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'If '
                                                                                                          'a '
                                                                                                          'matching '
                                                                                                          'account '
                                                                                                          'exists, '
                                                                                                          'its '
                                                                                                          'registered '
                                                                                                          'email '
                                                                                                          'will '
                                                                                                          'be '
                                                                                                          'sent '
                                                                                                          'to '
                                                                                                          'your '
                                                                                                          'verified '
                                                                                                          'backup '
                                                                                                          'inbox.'}}

def register_recovery(app, login_required, database_transaction, lookup, digest,
                      encrypt, decrypt, send_code_email, send_email, check_auth_limit):
    @app.context_processor
    def recovery_translations():
        language = str(session.get("lang", "en")).strip().lower().replace("_", "-").split("-")[0]
        return {"rt": lambda text: RECOVERY_TEXT.get(language, {}).get(text, text)}

    def code():
        return str(secrets.randbelow(900000) + 100000)

    def valid(value):
        return len(value) <= 254 and bool(re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', value))

    def page(purpose, endpoint, configured=False):
        state = session.get('recovery_state', {})
        return render_template('recovery.html', purpose=purpose, endpoint=endpoint,
                               pending=state.get('purpose') == purpose, configured=configured)

    def start(purpose, uid=None):
        address = request.form.get('backup_email', '').strip().lower()
        if not valid(address):
            flash('Enter a valid backup email address.')
            return
        bid = lookup(address)
        scope = 'setup:' + str(uid) if purpose == 'setup' else 'recover:' + bid
        if not check_auth_limit(lookup('recovery:' + scope)) or not check_auth_limit(lookup('recovery-address:' + bid)):
            flash('Too many requests. Try again in 15 minutes.')
            return
        # Global cap protects the email provider against rotating addresses.
        # Count both outgoing emails during setup.
        with database_transaction() as db:
            row = db.execute("""INSERT INTO zaki3_auth_limits(email,window_start,attempts)
                VALUES (%s,now(),%s) ON CONFLICT(email) DO UPDATE SET
                attempts=CASE WHEN zaki3_auth_limits.window_start < now()-interval '15 minutes'
                    THEN excluded.attempts ELSE zaki3_auth_limits.attempts+excluded.attempts END,
                window_start=CASE WHEN zaki3_auth_limits.window_start < now()-interval '15 minutes'
                    THEN now() ELSE zaki3_auth_limits.window_start END RETURNING attempts""",
                (lookup('recovery:global-email-budget'),2 if purpose=='setup' else 1)).fetchone()
            if row['attempts'] > 60:
                flash('Too many requests. Try again in 15 minutes.')
                return
            db.execute('DELETE FROM zaki3_email_recovery_challenges WHERE expires < now()')
        challenge = secrets.token_hex(32)
        pc, bc = code(), code()
        with database_transaction() as db:
            if purpose == 'setup':
                user = db.execute('SELECT id, email_lookup, email_cipher, auth_version FROM zaki3_users WHERE id=%s AND auth_version=%s', (uid, session.get('auth_version'))).fetchone()
                if not user or user['email_lookup'] == bid:
                    flash('Use a different backup email address.')
                    return
            else:
                user = db.execute('SELECT u.id, u.auth_version FROM zaki3_users u JOIN zaki3_verified_backup_emails b ON b.user_id=u.id WHERE b.backup_lookup=%s', (bid,)).fetchone()
            row = db.execute('''INSERT INTO zaki3_email_recovery_challenges
                (scope,challenge,purpose,user_id,auth_version,backup_lookup,primary_digest,backup_digest,sent,expires,attempts)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,now(),now()+interval '5 minutes',0)
                ON CONFLICT(scope) DO UPDATE SET challenge=excluded.challenge,purpose=excluded.purpose,user_id=excluded.user_id,
                auth_version=excluded.auth_version,backup_lookup=excluded.backup_lookup,primary_digest=excluded.primary_digest,
                backup_digest=excluded.backup_digest,sent=now(),expires=excluded.expires,attempts=0
                WHERE zaki3_email_recovery_challenges.sent < now()-interval '60 seconds' RETURNING scope''',
                (scope,challenge,purpose,user['id'] if user else None,user['auth_version'] if user else None,bid,
                 digest(challenge+':primary',pc),digest(challenge+':backup',bc))).fetchone()
        if not row:
            flash('Wait 60 seconds before requesting a new code.')
            return
        # Send a code to every valid recovery address, including unknown addresses,
        # so the verification screen and initial email do not disclose membership.
        ok = send_code_email(address, bc)
        if purpose == 'setup':
            ok = send_code_email(decrypt(user['email_cipher'], 'email:'+user['email_lookup']), pc) and ok
        if not ok:
            session.pop('recovery_state', None)
            flash('Email delivery failed. Try again later.')
            return
        session['recovery_state'] = {'purpose':purpose,'scope':scope,'challenge':challenge,'address':encrypt(address,'recovery-address')}
        flash('Check your email for verification codes.')

    def verify(purpose, uid=None, remove=False):
        state = session.get('recovery_state', {})
        if state.get('purpose') != purpose:
            flash('Request a new code first.')
            return
        bc = request.form.get('backup_code','').strip()
        pc = request.form.get('primary_code','').strip()
        if not re.fullmatch('[0-9]{6}',bc) or (purpose=='setup' and not re.fullmatch('[0-9]{6}',pc)):
            flash('Enter the six-digit code(s).')
            return
        challenge = state['challenge']
        try:
            address = decrypt(state['address'],'recovery-address')
        except Exception:
            session.pop('recovery_state', None)
            flash('Request a new code first.')
            return
        bid = lookup(address)
        primary = None
        with database_transaction() as db:
            row = db.execute('''UPDATE zaki3_email_recovery_challenges SET attempts=attempts+1
                WHERE scope=%s AND challenge=%s AND purpose=%s AND backup_lookup=%s AND expires>now() AND attempts<5
                RETURNING user_id,auth_version,primary_digest,backup_digest''',
                (state['scope'],challenge,purpose,bid)).fetchone()
            if not row or not hmac.compare_digest(row['backup_digest'],digest(challenge+':backup',bc)) or (purpose=='setup' and not hmac.compare_digest(row['primary_digest'],digest(challenge+':primary',pc))):
                flash('Incorrect or expired code. Request a new code if needed.')
                return
            db.execute('DELETE FROM zaki3_email_recovery_challenges WHERE scope=%s AND challenge=%s',(state['scope'],challenge))
            if purpose=='setup':
                if row['user_id'] != uid or row['auth_version'] != session.get('auth_version'):
                    flash('Account changed. Start again.')
                    return
                user = db.execute('SELECT id FROM zaki3_users WHERE id=%s AND auth_version=%s FOR UPDATE',(uid,row['auth_version'])).fetchone()
                if not user:
                    flash('Account changed. Start again.')
                    return
                # Serialize competing claims for the same backup address.
                db.execute('SELECT pg_advisory_xact_lock(hashtextextended(%s,0))',(bid,))
                existing = db.execute('SELECT user_id FROM zaki3_verified_backup_emails WHERE backup_lookup=%s',(bid,)).fetchone()
                if existing and existing['user_id'] != uid:
                    flash('This backup address cannot be used. Choose another.')
                    return
                if remove:
                    if not existing or existing['user_id'] != uid:
                        flash('Enter your currently verified backup address to remove it.')
                        return
                    db.execute('DELETE FROM zaki3_verified_backup_emails WHERE user_id=%s AND backup_lookup=%s',(uid,bid))
                    db.execute('UPDATE zaki3_users SET backup_email_verified=false WHERE id=%s',(uid,))
                else:
                    db.execute('''INSERT INTO zaki3_verified_backup_emails(user_id,backup_lookup) VALUES (%s,%s)
                    ON CONFLICT(user_id) DO UPDATE SET backup_lookup=excluded.backup_lookup,verified_at=now()''',(uid,bid))
                    db.execute('UPDATE zaki3_users SET backup_email_verified=true WHERE id=%s',(uid,))
            elif row['user_id'] is not None:
                user = db.execute('''SELECT u.email_lookup,u.email_cipher FROM zaki3_users u
                    JOIN zaki3_verified_backup_emails b ON b.user_id=u.id
                    WHERE u.id=%s AND u.auth_version=%s AND b.backup_lookup=%s''',(row['user_id'],row['auth_version'],bid)).fetchone()
                if user:
                    primary=decrypt(user['email_cipher'],'email:'+user['email_lookup'])
        session.pop('recovery_state',None)
        if purpose=='setup':
            flash('Backup email removed.' if remove else 'Backup email verified successfully.')
        else:
            if primary:
                delivered = send_email(address,'ZAKI AI account recovery','<p>Your registered email is: '+escape(primary)+'</p><p>This does not reset your password or sign you in.</p>')
                if not delivered:
                    app.logger.warning('Recovery email delivery failed.')
            flash('If a matching account exists, its registered email will be sent to your verified backup inbox.')

    @app.route('/account/recovery',methods=['GET','POST'])
    @login_required
    def recovery_setup():
        uid=session['user_id']
        if request.method=='POST':
            if request.form.get('action') in {'verify','remove'}: verify('setup',uid,request.form.get('action')=='remove')
            else: start('setup',uid)
            return redirect(url_for('recovery_setup'))
        with database_transaction() as db:
            configured=bool(db.execute('SELECT 1 FROM zaki3_verified_backup_emails WHERE user_id=%s',(uid,)).fetchone())
        return page('setup','recovery_setup',configured)

    @app.route('/recover-email',methods=['GET','POST'])
    def recover_email():
        if request.method=='POST':
            if request.form.get('action')=='verify': verify('recover')
            else: start('recover')
            return redirect(url_for('recover_email'))
        return page('recover','recover_email')
