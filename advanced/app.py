from werkzeug.security import generate_password_hash, check_password_hash
import functools
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
import markdown
import bleach
from flask import jsonify
import os
import re
import secrets
import psycopg
from psycopg.rows import dict_row
import hmac
import hashlib
import time
from datetime import datetime, timezone

import anthropic
import requests
from flask import (Flask, flash, g, redirect, render_template, request,
                   session, url_for)

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]
app.config.update(SESSION_COOKIE_NAME="zaki_v3_session", SESSION_COOKIE_SECURE=True, SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax", MAX_CONTENT_LENGTH=16*1024*1024)

ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")
BREVO_API_KEY = os.environ.get("BREVO_API_KEY", "")
SENDER_EMAIL = os.environ.get("SENDER_EMAIL", "")
DATABASE_URL = os.environ["DATABASE_URL"]
master = bytes.fromhex(os.environ['DATA_ENCRYPTION_KEY'])
if len(master) != 32: raise ValueError('DATA_ENCRYPTION_KEY must be 64 hex characters')
def derive(label):
    return HKDF(algorithm=hashes.SHA256(), length=32, salt=None, info=label.encode()).derive(master)
aead = AESGCM(derive('zaki-v3-encryption'))
lookup_key = derive('zaki-v3-email-lookup')
code_key = derive('zaki-v3-code')
def encrypt(value, purpose):
    nonce = secrets.token_bytes(12)
    return base64.urlsafe_b64encode(nonce + aead.encrypt(nonce,value.encode(),purpose.encode())).decode()
def decrypt(value, purpose):
    raw = base64.urlsafe_b64decode(value)
    return aead.decrypt(raw[:12],raw[12:],purpose.encode()).decode()
def lookup(email):
    return hmac.new(lookup_key,email.encode(),hashlib.sha256).hexdigest()
@app.template_filter('safe_markdown')
def safe_markdown(value):
    return bleach.clean(markdown.markdown(value,extensions=['fenced_code','tables']),tags=['p','br','strong','em','ul','ol','li','pre','code','blockquote','h1','h2','h3','h4','table','thead','tbody','tr','th','td','hr'],attributes={},strip=True)
@app.after_request
def private_headers(response):
    response.headers['Cache-Control']='no-store'
    response.headers['X-Content-Type-Options']='nosniff'
    response.headers['Referrer-Policy']='same-origin'
    response.headers['X-Frame-Options']='DENY'
    return response


CODE_TTL_MINUTES = 5
HISTORY_LIMIT = 20
DISPLAY_LIMIT = 50
LANGS = ("en", "ar", "tr", "de")
THEMES = ("light", "dark", "auto")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
SYSTEM_PROMPT = "You are ZAKI AI. Reply in the user’s language. Explain clearly, use examples when helpful, distinguish facts from uncertainty, and never invent sources. Use concise Markdown when useful."

T = {
    "en": {
        "title": "ZAKI AI", "subtitle": "Ask me anything",
        "login_title": "Sign in", "email": "Email address", "send_code": "Send code",
        "verify_title": "Enter your code", "verify_text": "We sent a 6-digit code to your email.",
        "code_label": "6-digit code", "verify": "Verify", "back_login": "Use a different email",
        "logout": "Log out", "new_chat": "New chat", "language": "Language", "theme": "Theme",
        "light": "Light", "dark": "Dark", "send": "Send", "placeholder": "Type your message...",
        "welcome": "Welcome to ZAKI AI", "welcome_text": "Start a conversation by typing a message below",
        "powered": "Powered by Claude AI", "code_sent": "We sent a code to your email.",
        "invalid_email": "Please enter a valid email address.",
        "invalid_code": "The code is wrong or has expired.",
        "error": "Sorry, something went wrong. Please try again.",
        "not_configured": "The AI is not configured yet. Add ANTHROPIC_API_KEY in Render.",
        "email_failed": "We could not send the email. Please try again later.",
    },
    "ar": {
        "title": "ZAKI AI", "subtitle": "اسألني أي شيء",
        "login_title": "تسجيل الدخول", "email": "البريد الإلكتروني", "send_code": "إرسال الرمز",
        "verify_title": "أدخل الرمز", "verify_text": "أرسلنا رمزا من 6 أرقام إلى بريدك الإلكتروني.",
        "code_label": "الرمز المكون من 6 أرقام", "verify": "تحقق", "back_login": "استخدام بريد آخر",
        "logout": "تسجيل الخروج", "new_chat": "دردشة جديدة", "language": "اللغة", "theme": "المظهر",
        "light": "فاتح", "dark": "داكن", "send": "إرسال", "placeholder": "اكتب رسالتك...",
        "welcome": "أهلا بك في ZAKI AI", "welcome_text": "ابدأ محادثة بكتابة رسالة أدناه",
        "powered": "مدعوم من Claude AI", "code_sent": "أرسلنا رمزا إلى بريدك الإلكتروني.",
        "invalid_email": "يرجى إدخال بريد إلكتروني صحيح.",
        "invalid_code": "الرمز غير صحيح أو انتهت صلاحيته.",
        "error": "عذرا، حدث خطأ. حاول مرة أخرى.",
        "not_configured": "الذكاء الاصطناعي غير مُعد بعد. أضف ANTHROPIC_API_KEY في Render.",
        "email_failed": "تعذر إرسال البريد. حاول لاحقا.",
    },
    "tr": {
        "title": "ZAKI AI", "subtitle": "Bana her şey sorabilirsin",
        "login_title": "Giriş yap", "email": "E-posta adresi", "send_code": "Kod gönder",
        "verify_title": "Kodunuzu girin", "verify_text": "E-postanıza 6 haneli bir kod gönderdik.",
        "code_label": "6 haneli kod", "verify": "Doğrula", "back_login": "Farklı bir e-posta kullan",
        "logout": "Çıkış yap", "new_chat": "Yeni sohbet", "language": "Dil", "theme": "Tema",
        "light": "Açık", "dark": "Koyu", "send": "Gönder", "placeholder": "Mesajınızı yazın...",
        "welcome": "ZAKI AI'ye hoş geldiniz", "welcome_text": "Aşağıya bir mesaj yazarak sohbete başlayın",
        "powered": "Claude AI tarafından desteklenmektedir", "code_sent": "E-postanıza bir kod gönderdik.",
        "invalid_email": "Lütfen geçerli bir e-posta adresi girin.",
        "invalid_code": "Kod yanlış veya süresi dolmuş.",
        "error": "Üzgünüz, bir sorun oluştu. Lütfen tekrar deneyin.",
        "not_configured": "Yapay zeka henüz yapılandırılmadı. Render'da ANTHROPIC_API_KEY ekleyin.",
        "email_failed": "E-posta gönderilemedi. Lütfen daha sonra tekrar deneyin.",
    },
    "de": {
        "title": "ZAKI AI", "subtitle": "Frag mich alles",
        "login_title": "Anmelden", "email": "E-Mail-Adresse", "send_code": "Code senden",
        "verify_title": "Code eingeben", "verify_text": "Wir haben einen 6-stelligen Code an Ihre E-Mail gesendet.",
        "code_label": "6-stelliger Code", "verify": "Bestätigen", "back_login": "Andere E-Mail verwenden",
        "logout": "Abmelden", "new_chat": "Neuer Chat", "language": "Sprache", "theme": "Design",
        "light": "Hell", "dark": "Dunkel", "send": "Senden", "placeholder": "Geben Sie Ihre Nachricht ein...",
        "welcome": "Willkommen bei ZAKI AI", "welcome_text": "Starten Sie ein Gespräch, indem Sie unten eine Nachricht eingeben",
        "powered": "Unterstützt von Claude AI", "code_sent": "Wir haben einen Code an Ihre E-Mail gesendet.",
        "invalid_email": "Bitte geben Sie eine gültige E-Mail-Adresse ein.",
        "invalid_code": "Der Code ist falsch oder abgelaufen.",
        "error": "Entschuldigung, etwas ist schiefgelaufen. Bitte versuchen Sie es erneut.",
        "not_configured": "Die KI ist noch nicht eingerichtet. Fügen Sie ANTHROPIC_API_KEY in Render hinzu.",
        "email_failed": "Die E-Mail konnte nicht gesendet werden. Bitte versuchen Sie es später erneut.",
