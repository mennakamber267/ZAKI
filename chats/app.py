import functools
import os
import re
import secrets
import sqlite3
import time
from datetime import datetime, timezone

import anthropic
import requests
from flask import (Flask, flash, g, redirect, render_template, request,
                   session, url_for)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")
BREVO_API_KEY = os.environ.get("BREVO_API_KEY", "")
SENDER_EMAIL = os.environ.get("SENDER_EMAIL", "")
DB_PATH = os.environ.get("DB_PATH", "zaki.db")

CODE_TTL_MINUTES = 10
HISTORY_LIMIT = 20
DISPLAY_LIMIT = 50
LANGS = ("en", "ar", "tr", "de")
THEMES = ("light", "dark")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
SYSTEM_PROMPT = "You are ZAKI AI, a helpful assistant. Reply in the same language the user writes in."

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
    },
}


# ---------- Database ----------

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS login_codes (
            email TEXT NOT NULL,
            code TEXT NOT NULL,
            expires_at REAL NOT NULL
        );
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
    """)
    conn.commit()
    conn.close()


init_db()


# ---------- Helpers ----------

@app.context_processor
def inject_ui():
    lang = session.get("lang", "en")
    return {"lang": lang, "theme": session.get("theme", "light"), "t": T[lang]}


def current_t():
    return T[session.get("lang", "en")]


def login_required(view):
    @functools.wraps(view)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapper


def send_code_email(email, code):
    # If Brevo is not configured, print the code in the logs so you can still log in.
    if not (BREVO_API_KEY and SENDER_EMAIL):
        print(f"[LOGIN CODE for {email}]: {code}", flush=True)
        return True

    response = requests.post(
        "https://api.brevo.com/v3/smtp/email",
        headers={
            "api-key": BREVO_API_KEY,
            "content-type": "application/json",
            "accept": "application/json",
        },
        json={
            "sender": {"email": SENDER_EMAIL, "name": "ZAKI AI"},
            "to": [{"email": email}],
            "subject": "Your ZAKI AI login code",
            "htmlContent": (
                f"<p>Your login code is <b>{code}</b>.</p>"
                f"<p>It expires in {CODE_TTL_MINUTES} minutes.</p>"
            ),
        },
        timeout=15,
    )
    if response.status_code >= 300:
        print("Brevo error:", response.status_code, response.text, flush=True)
        return False
    return True


# ---------- Routes ----------

@app.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("chat"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        t = current_t()
        email = request.form.get("email", "").strip().lower()
        if not EMAIL_RE.match(email):
            flash(t["invalid_email"])
            return redirect(url_for("login"))

        code = str(secrets.randbelow(900000) + 100000)
        expires_at = time.time() + CODE_TTL_MINUTES * 60

        db = get_db()
        db.execute("DELETE FROM login_codes WHERE email = ?", (email,))
        db.execute(
            "INSERT INTO login_codes (email, code, expires_at) VALUES (?, ?, ?)",
            (email, code, expires_at),
        )
        db.commit()

        if not send_code_email(email, code):
            flash(t["email_failed"])
            return redirect(url_for("login"))

        session["pending_email"] = email
        flash(t["code_sent"])
        return redirect(url_for("verify"))

    return render_template("login.html")


@app.route("/verify", methods=["GET", "POST"])
def verify():
    email = session.get("pending_email")
    if not email:
        return redirect(url_for("login"))

    if request.method == "POST":
        t = current_t()
        code = request.form.get("code", "").strip()
        db = get_db()
        row = db.execute(
            "SELECT code, expires_at FROM login_codes WHERE email = ? "
            "ORDER BY expires_at DESC LIMIT 1",
            (email,),
        ).fetchone()

        if row and row["expires_at"] > time.time() and secrets.compare_digest(row["code"], code):
            db.execute("DELETE FROM login_codes WHERE email = ?", (email,))
            db.execute(
                "INSERT OR IGNORE INTO users (email, created_at) VALUES (?, ?)",
                (email, datetime.now(timezone.utc).isoformat()),
            )
            db.commit()
            user = db.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
            session.pop("pending_email", None)
            session["user_id"] = user["id"]
            session["email"] = email
            return redirect(url_for("chat"))

        flash(t["invalid_code"])
        return redirect(url_for("verify"))

    return render_template("verify.html", email=email)


@app.route("/logout")
def logout():
    # Keep language and theme; remove only the login details.
    session.pop("user_id", None)
    session.pop("email", None)
    session.pop("pending_email", None)
    return redirect(url_for("login"))


@app.route("/settings", methods=["POST"])
def settings():
    lang = request.form.get("lang")
    theme = request.form.get("theme")
    if lang in LANGS:
        session["lang"] = lang
    if theme in THEMES:
        session["theme"] = theme
    return redirect(request.referrer or url_for("login"))


@app.route("/chat")
@login_required
def chat():
    rows = get_db().execute(
        "SELECT role, content FROM messages WHERE user_id = ? "
        "ORDER BY id DESC LIMIT ?",
        (session["user_id"], DISPLAY_LIMIT),
    ).fetchall()
    messages = [dict(r) for r in reversed(rows)]
    return render_template("chat.html", messages=messages)


@app.route("/chat/send", methods=["POST"])
@login_required
def send():
    t = current_t()
    text = request.form.get("message", "").strip()
    if not text:
        return redirect(url_for("chat"))

    if not ANTHROPIC_API_KEY:
        flash(t["not_configured"])
        return redirect(url_for("chat"))

    uid = session["user_id"]
    db = get_db()
    rows = db.execute(
        "SELECT role, content FROM messages WHERE user_id = ? "
        "ORDER BY id DESC LIMIT ?",
        (uid, HISTORY_LIMIT),
    ).fetchall()
    history = [{"role": r["role"], "content": r["content"]} for r in reversed(rows)]
    # The conversation must start with a user message.
    while history and history[0]["role"] != "user":
        history.pop(0)
    history.append({"role": "user", "content": text})

    try:
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        response = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=history,
        )
        reply = "".join(
            block.text for block in response.content if getattr(block, "type", "") == "text"
        )
    except Exception as exc:
        print("Claude API error:", exc, flush=True)
        flash(t["error"])
        return redirect(url_for("chat"))

    now = datetime.now(timezone.utc).isoformat()
    db.execute(
        "INSERT INTO messages (user_id, role, content, created_at) VALUES (?, 'user', ?, ?)",
        (uid, text, now),
    )
    db.execute(
        "INSERT INTO messages (user_id, role, content, created_at) VALUES (?, 'assistant', ?, ?)",
        (uid, reply, now),
    )
    db.commit()
    return redirect(url_for("chat"))


@app.route("/chat/new", methods=["POST"])
@login_required
def new_chat():
    db = get_db()
    db.execute("DELETE FROM messages WHERE user_id = ?", (session["user_id"],))
    db.commit()
    return redirect(url_for("chat"))


if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 5000)))
