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
        'To add or replace it, verify both your registered and new backup inboxes.': 'لإضافة البريد أو تغييره، تحقّق '
                                                                                     'من بريدك المسجل والبريد '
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
        'Incorrect or expired code. Request a new code if needed.': 'الرمز غير صحيح أو منتهي الصلاحية. اطلب رمزًا '
                                                                    'جديدًا إذا لزم الأمر.',
        'Account changed. Start again.': 'تغيّر الحساب. ابدأ مجددًا.',
        'This backup address cannot be used. Choose another.': 'لا يمكن استخدام هذا البريد الاحتياطي. اختر بريدًا آخر.',
        'Enter your currently verified backup address to remove it.': 'أدخل بريدك الاحتياطي الموثّق الحالي لحذفه.',
        'Backup email removed.': 'تم حذف البريد الاحتياطي.',
        'Backup email verified successfully.': 'تم توثيق البريد الاحتياطي بنجاح.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'إذا وُجد '
                                                                                                          'حساب مطابق، '
                                                                                                          'فسيُرسل '
                                                                                                          'بريده '
                                                                                                          'المسجل إلى '
                                                                                                          'بريدك '
                                                                                                          'الاحتياطي '
                                                                                                          'الموثّق.'},
 'tr': {'Backup email settings': 'Yedek e-posta ayarları',
        'Recover your registered email': 'Kayıtlı e-postanızı kurtarın',
        'A verified backup email is configured.': 'Doğrulanmış bir yedek e-posta yapılandırıldı.',
        'No verified backup email yet.': 'Henüz doğrulanmış yedek e-posta yok.',
        'To add or replace it, verify both your registered and new backup inboxes.': 'Eklemek veya değiştirmek için '
                                                                                     'kayıtlı ve yeni yedek e-posta '
                                                                                     'adreslerinizi doğrulayın.',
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
        'Incorrect or expired code. Request a new code if needed.': 'Kod yanlış veya süresi dolmuş. Gerekirse yeni kod '
                                                                    'isteyin.',
        'Account changed. Start again.': 'Hesap değişti. Baştan başlayın.',
        'This backup address cannot be used. Choose another.': 'Bu yedek adres kullanılamaz. Başka bir adres seçin.',
        'Enter your currently verified backup address to remove it.': 'Kaldırmak için mevcut doğrulanmış yedek '
                                                                      'adresinizi girin.',
        'Backup email removed.': 'Yedek e-posta kaldırıldı.',
        'Backup email verified successfully.': 'Yedek e-posta başarıyla doğrulandı.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'Eşleşen bir '
                                                                                                          'hesap varsa '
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
        'To add or replace it, verify both your registered and new backup inboxes.': 'Zum Hinzufügen oder Ändern '
                                                                                     'bestätigen Sie Ihre registrierte '
                                                                                     'und die neue Ersatz-E-Mail.',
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
        'Too many requests. Try again in 15 minutes.': 'Zu viele Anfragen. Versuchen Sie es in 15 Minuten erneut.',
        'Use a different backup email address.': 'Verwenden Sie eine andere Ersatz-E-Mail.',
        'Wait 60 seconds before requesting a new code.': 'Warten Sie 60 Sekunden, bevor Sie einen neuen Code '
                                                         'anfordern.',
        'Email delivery failed. Try again later.': 'E-Mail konnte nicht gesendet werden. Versuchen Sie es später '
                                                   'erneut.',
        'Check your email for verification codes.': 'Prüfen Sie Ihre E-Mails auf Bestätigungscodes.',
        'Request a new code first.': 'Fordern Sie zuerst einen neuen Code an.',
        'Enter the six-digit code(s).': 'Geben Sie die sechsstelligen Codes ein.',
        'Incorrect or expired code. Request a new code if needed.': 'Code falsch oder abgelaufen. Fordern Sie bei '
                                                                    'Bedarf einen neuen Code an.',
        'Account changed. Start again.': 'Das Konto hat sich geändert. Beginnen Sie erneut.',
        'This backup address cannot be used. Choose another.': 'Diese Ersatz-E-Mail kann nicht verwendet werden. '
                                                               'Wählen Sie eine andere.',
        'Enter your currently verified backup address to remove it.': 'Geben Sie zum Entfernen Ihre aktuell bestätigte '
                                                                      'Ersatz-E-Mail ein.',
        'Backup email removed.': 'Ersatz-E-Mail entfernt.',
        'Backup email verified successfully.': 'Ersatz-E-Mail erfolgreich bestätigt.',
        'If a matching account exists, its registered email will be sent to your verified backup inbox.': 'Wenn ein '
                                                                                                          'passendes '
                                                                                                          'Konto '
                                                                                                          'existiert, '
                                                                                                          'wird dessen '
                                                                                                          'registrierte '
                                                                                                          'Adresse an '
                                                                                                          'Ihre '
                                                                                                          'bestätigte '
                                                                                                          'Ersatz-E-Mail '
                                                                                                          'gesendet.'}}

def register_recovery(app, login_required, database_transaction, lookup, digest,
                      encrypt, decrypt, send_code_email, send_email, check_auth_limit):
    @app.context_processor
    def recovery_translations():
        language = str(session.get("lang", "en")).split("-")[0].lower()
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
