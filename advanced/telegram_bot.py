"""ZAKI Telegram text-chat worker and authenticated account-linking page.

Run exactly one worker with `python telegram_bot.py`. No polling on import.
Install the website route with register_telegram_routes in app.py.
"""
import hashlib
import hmac
import logging
import os
import re
import secrets
import time

import requests

LOG = logging.getLogger("zaki.telegram")
TOKEN_RE = re.compile(r"[A-Za-z0-9_-]{43}\Z")


def code_digest(code):
    return hashlib.sha256(code.encode("ascii")).hexdigest()


def identity(backend, telegram_id):
    # Store a pseudonymous identifier rather than the raw Telegram user ID.
    return hmac.new(backend.derive("zaki-v3-telegram-identity"),
                    str(telegram_id).encode("ascii"), hashlib.sha256).hexdigest()


def chunks(text, limit=1800):
    # Even if every character needs two UTF-16 units, stay below 4096.
    while text:
        if len(text) <= limit:
            yield text
            return
        cut = text.rfind("\n", 0, limit)
        if cut < limit // 2:
            cut = text.rfind(" ", 0, limit)
        if cut < limit // 2:
            cut = limit
        yield text[:cut]
        text = text[cut:].lstrip("\n ")


PAGE = '''{% extends "base.html" %}
{% block title %}Telegram — {{ t.brand_name }}{% endblock %}
{% block content %}
<main class="auth-main" style="padding:24px">
  <section class="auth-card" style="max-width:560px;margin:auto;width:100%;box-sizing:border-box">
    <a class="back-link" href="{{ url_for('chat') }}">{{ t.get('back', 'Back') }}</a>
    <h1>Telegram</h1>
    <p>Use your ZAKI account in a private Telegram bot conversation.</p>
    <p>Messages sent through Telegram are processed by Telegram and the AI provider. They are saved to your ZAKI account and use your shared daily AI quota. Telegram bot conversations are not end-to-end encrypted.</p>
    <p><a href="{{ url_for('privacy') }}">{{ t.get('privacy_policy', 'Privacy policy') }}</a></p>
    {% if linked %}
      <p>Your account is linked.</p>
      <form method="post" action="{{ url_for('telegram_link_page') }}">
        <input type="hidden" name="csrf" value="{{ csrf }}">
        <button class="secondary-button" name="action" value="unlink">{{ t.get('disconnect_telegram', 'Disconnect Telegram') }}</button>
      </form>
    {% else %}
      {% if username %}<p><a href="https://t.me/{{ username }}" target="_blank" rel="noopener noreferrer">Open the ZAKI Telegram bot</a></p>{% endif %}
      <form method="post" action="{{ url_for('telegram_link_page') }}">
        <input type="hidden" name="csrf" value="{{ csrf }}">
        <label><input type="checkbox" name="consent" value="1" required> I understand the Telegram data processing described above.</label>
        <p><button class="primary-button" name="action" value="create">{{ t.get('connect_telegram', 'Connect Telegram') }}</button></p>
      </form>
      {% if code %}
        <p>Send this command only to the official ZAKI bot. It expires in five minutes. Never share this code with anyone else.</p>
        <textarea readonly rows="2" aria-label="One-time linking command" style="width:100%;box-sizing:border-box;direction:ltr">/link {{ code }}</textarea>
      {% endif %}
    {% endif %}
  </section>
</main>
{% endblock %}'''


def register_telegram_routes(app, login_required, database_transaction):
    """Call once, before Flask starts. Existing CSRF protection covers POSTs."""
    from flask import abort, render_template_string, request, session

    @app.route("/telegram", methods=["GET", "POST"])
    @login_required
    def telegram_link_page():
        if os.getenv("TELEGRAM_ENABLED", "0") != "1":
            abort(404)
        uid = session["user_id"]
        version = session["auth_version"]
        username = os.getenv("TELEGRAM_BOT_USERNAME", "").lstrip("@")
        if not re.fullmatch(r"[A-Za-z0-9_]{5,32}", username):
            username = ""
        code = None
        with database_transaction() as db:
            user = db.execute("""SELECT id FROM zaki3_users
                WHERE id=%s AND auth_version=%s FOR UPDATE""", (uid, version)).fetchone()
            if not user:
                abort(401)
            db.execute("DELETE FROM zaki3_telegram_codes WHERE expires <= now()")
            db.execute("DELETE FROM zaki3_telegram_accounts WHERE user_id=%s AND auth_version<>%s", (uid, version))
            linked = bool(db.execute("SELECT 1 FROM zaki3_telegram_accounts WHERE user_id=%s", (uid,)).fetchone())
            if request.method == "POST":
                action = request.form.get("action")
                if action == "unlink":
                    db.execute("DELETE FROM zaki3_telegram_accounts WHERE user_id=%s", (uid,))
                    db.execute("DELETE FROM zaki3_telegram_codes WHERE user_id=%s", (uid,))
                    linked = False
                elif action == "create" and not linked:
                    if request.form.get("consent") != "1":
                        abort(400)
                    code = secrets.token_urlsafe(32)
                    db.execute("DELETE FROM zaki3_telegram_codes WHERE user_id=%s", (uid,))
                    db.execute("""INSERT INTO zaki3_telegram_codes
                        (digest,user_id,auth_version,expires)
                        VALUES (%s,%s,%s,now()+interval '5 minutes')""",
                        (code_digest(code), uid, version))
                else:
                    abort(400)
        return render_template_string(PAGE, linked=linked, code=code, username=username)


class TelegramError(Exception):
    pass


class Worker:
    def __init__(self, backend, token):
        self.b = backend
        self.url = "https://api.telegram.org/bot" + token + "/"
        self.http = requests.Session()
        self.ai = backend.anthropic.Anthropic(api_key=backend.ANTHROPIC_API_KEY,
                                              timeout=120, max_retries=1)

    def api(self, method, data=None, timeout=15):
        # Never log request URLs, exceptions or Telegram payloads: URLs contain the token.
        try:
            response = self.http.post(self.url + method, json=data or {}, timeout=(10, timeout))
            result = response.json()
        except (requests.RequestException, ValueError):
            raise TelegramError("Telegram connection failed") from None
        if not response.ok or not result.get("ok"):
            raise TelegramError("Telegram API rejected request")
        return result["result"]

    def send(self, chat, text):
        for part in chunks(text):
            self.api("sendMessage", {"chat_id": chat, "text": part,
                     "link_preview_options": {"is_disabled": True}})

    def claim(self, update_id):
        # Claim before side effects; prevents duplicate quota charges on redelivery.
        # A crash after claiming can lose that update; no automatic replay of AI calls.
        with self.b.database_transaction() as db:
            row = db.execute("""INSERT INTO zaki3_telegram_updates(update_id)
                VALUES (%s) ON CONFLICT DO NOTHING RETURNING update_id""", (update_id,)).fetchone()
            return bool(row)

    def link(self, key, code):
        if not TOKEN_RE.fullmatch(code):
            return False
        with self.b.database_transaction() as db:
            candidate = db.execute("""SELECT user_id,auth_version FROM zaki3_telegram_codes
                WHERE digest=%s AND expires>now()""", (code_digest(code),)).fetchone()
            if not candidate:
                return False
            user = db.execute("""SELECT id FROM zaki3_users WHERE id=%s AND auth_version=%s
                AND onboarding_completed FOR UPDATE""",
                (candidate["user_id"], candidate["auth_version"])).fetchone()
            if not user:
                return False
            token = db.execute("""DELETE FROM zaki3_telegram_codes WHERE digest=%s AND expires>now()
                AND user_id=%s AND auth_version=%s RETURNING user_id""",
                (code_digest(code), candidate["user_id"], candidate["auth_version"])).fetchone()
            if not token:
                return False
            db.execute("""DELETE FROM zaki3_telegram_accounts a USING zaki3_users u
                WHERE a.user_id=u.id AND a.auth_version<>u.auth_version
                AND (a.user_id=%s OR a.telegram_key=%s)""", (candidate["user_id"], key))
            result = db.execute("""INSERT INTO zaki3_telegram_accounts(telegram_key,user_id,auth_version)
                VALUES (%s,%s,%s) ON CONFLICT DO NOTHING RETURNING user_id""",
                (key, candidate["user_id"], candidate["auth_version"])).fetchone()
            return bool(result)

    def active(self, db, key, lock=False):
        return db.execute("""SELECT a.user_id,a.auth_version,a.chat_id FROM zaki3_telegram_accounts a
            JOIN zaki3_users u ON u.id=a.user_id AND u.auth_version=a.auth_version
            WHERE a.telegram_key=%s AND u.onboarding_completed""" +
            (" FOR UPDATE OF a" if lock else ""), (key,)).fetchone()

    def prepare(self, key, text):
        b = self.b
        with b.database_transaction() as db:
            account = self.active(db, key, True)
            if not account:
                return None, "Connect your account first using /start."
            uid = account["user_id"]
            cid = account["chat_id"]
            history = []
            if cid:
                chat = db.execute("""SELECT id FROM zaki3_chats WHERE id=%s AND user_id=%s
                    FOR UPDATE""", (cid, uid)).fetchone()
                if not chat:
                    cid = None
                else:
                    rows = db.execute("""SELECT role,content,response_status FROM zaki3_messages
                        WHERE chat_id=%s ORDER BY id DESC LIMIT 24""", (cid,)).fetchall()
                    if any(r["response_status"] == "pending" for r in rows):
                        return None, "A response in this chat is pending. Finish or retry it on the website, or use /new."
                    for r in reversed(rows):
                        if r["role"] in ("user", "assistant") and r["response_status"] == "complete":
                            history.append({"role": r["role"], "content": b.decrypt(r["content"], f"message:{cid}:{r['role']}")})
            while history and history[0]["role"] != "user":
                history.pop(0)
            quota = db.execute("""INSERT INTO zaki3_usage(user_id,day,count) VALUES (%s,current_date,1)
                ON CONFLICT(user_id,day) DO UPDATE SET count=zaki3_usage.count+1
                WHERE zaki3_usage.count<%s RETURNING count""", (uid, b.DAILY_LIMIT)).fetchone()
            if not quota:
                return None, "Your shared daily ZAKI request limit has been reached."
            if not cid:
                cid = db.execute("""INSERT INTO zaki3_chats(user_id,title,mode)
                    VALUES (%s,%s,'general') RETURNING id""",
                    (uid, b.encrypt("Telegram: " + text[:50], f"title:{uid}"))).fetchone()["id"]
                db.execute("UPDATE zaki3_telegram_accounts SET chat_id=%s WHERE telegram_key=%s", (cid, key))
            mid = db.execute("""INSERT INTO zaki3_messages(chat_id,role,content,response_status)
                VALUES (%s,'user',%s,'pending') RETURNING id""",
                (cid, b.encrypt(text, f"message:{cid}:user"))).fetchone()["id"]
            db.execute("UPDATE zaki3_chats SET updated=now() WHERE id=%s AND user_id=%s", (cid, uid))
            return (account, cid, mid, history), None

    def finish(self, key, pending, reply):
        b = self.b
        account, cid, mid, _ = pending
        with b.database_transaction() as db:
            current = self.active(db, key, True)
            if not current or current["user_id"] != account["user_id"] or current["auth_version"] != account["auth_version"] or current["chat_id"] != cid:
                return False
            chat = db.execute("SELECT id FROM zaki3_chats WHERE id=%s AND user_id=%s FOR UPDATE",
                              (cid, account["user_id"])).fetchone()
            if not chat:
                return False
            last = db.execute("SELECT id,response_status FROM zaki3_messages WHERE chat_id=%s ORDER BY id DESC LIMIT 1", (cid,)).fetchone()
            if not last or last["id"] != mid or last["response_status"] != "pending":
                return False
            db.execute("""INSERT INTO zaki3_messages(chat_id,role,content,response_status)
                VALUES (%s,'assistant',%s,'complete')""", (cid, b.encrypt(reply, f"message:{cid}:assistant")))
            db.execute("UPDATE zaki3_messages SET response_status='complete' WHERE id=%s AND chat_id=%s", (mid, cid))
            db.execute("UPDATE zaki3_chats SET updated=now() WHERE id=%s", (cid,))
            return True

    def fail(self, pending):
        _, cid, mid, _ = pending
        with self.b.database_transaction() as db:
            db.execute("UPDATE zaki3_messages SET response_status='failed' WHERE id=%s AND chat_id=%s AND response_status='pending'", (mid, cid))

    def answer(self, chat, key, text):
        if len(text) > 12000:
            self.send(chat, "Please keep your message under 12,000 characters.")
            return
        pending, error = self.prepare(key, text)
        if error:
            self.send(chat, error)
            return
        try:
            try:
                self.api("sendChatAction", {"chat_id": chat, "action": "typing"})
            except TelegramError:
                pass
            result = self.ai.messages.create(model=self.b.CLAUDE_MODEL,
                max_tokens=min(self.b.MAX_RESPONSE_TOKENS, 4096),
                system=self.b.SYSTEM_PROMPT + "\nRespond in readable plain text for Telegram. Match the user language and dialect. No attachment content is available here. Do not claim to send media or perform web searches.",
                messages=pending[3] + [{"role": "user", "content": text}])
            reply = "".join(block.text for block in result.content if block.type == "text").strip()
            if not reply:
                raise ValueError("Empty AI response")
            saved = self.finish(key, pending, reply)
        except Exception as exc:
            LOG.warning("AI response failed: %s", type(exc).__name__)
            try:
                self.fail(pending)
            except Exception:
                LOG.warning("Could not mark pending message failed")
            self.send(chat, "The response could not be completed. Check your saved chat or send a new message. Your request may have used daily quota.")
            return
        if not saved:
            self.fail(pending)
            self.send(chat, "The conversation or account link changed. Please try again.")
            return
        # Commit before sending; if Telegram delivery fails, reply remains on ZAKI.
        self.send(chat, reply)
        if result.stop_reason == "max_tokens":
            self.send(chat, "The response reached its length limit. Ask me to continue if needed.")

    def handle(self, update):
        msg = update.get("message") or {}
        sender = msg.get("from") or {}
        chat = msg.get("chat") or {}
        if chat.get("type") != "private" or sender.get("is_bot") or chat.get("id") != sender.get("id") or not isinstance(chat.get("id"), int):
            return
        cid = chat["id"]
        key = identity(self.b, sender["id"])
        if not msg.get("text"):
            self.send(cid, "Telegram supports text only. Upload documents and images at https://zakichats.com instead.")
            return
        text = (msg.get("text") or "").strip()
        command, _, arg = text.partition(" ")
        command = command.split("@", 1)[0].lower()
        if command in ("/start", "/help"):
            self.send(cid, "Welcome to ZAKI AI. Link your account at https://zakichats.com/telegram and send the generated /link command here. Your messages are saved in ZAKI and share its daily quota. Use /new for a new conversation or /unlink to disconnect. Text only in this version. Privacy: https://zakichats.com/privacy")
        elif command == "/link":
            ok = self.link(key, arg.strip())
            self.send(cid, "Account connected. Send a message to begin." if ok else "Code invalid, expired, or account already linked. Generate a new code on ZAKI; disconnect any existing link first.")
        elif command == "/unlink":
            with self.b.database_transaction() as db:
                db.execute("DELETE FROM zaki3_telegram_accounts WHERE telegram_key=%s", (key,))
            self.send(cid, "Disconnected. Saved chats remain in your ZAKI account.")
        elif command == "/new":
            with self.b.database_transaction() as db:
                row = self.active(db, key, True)
                if row:
                    db.execute("UPDATE zaki3_telegram_accounts SET chat_id=NULL WHERE telegram_key=%s", (key,))
            self.send(cid, "New conversation started." if row else "Connect your account first using /start.")
        elif not text:
            self.send(cid, "This version supports text messages only.")
        elif command.startswith("/"):
            self.send(cid, "Use /help to see available commands.")
        else:
            self.answer(cid, key, text)

    def run(self):
        # Do not delete an existing webhook automatically.
        if self.api("getWebhookInfo").get("url"):
            raise TelegramError("Remove existing webhook before enabling polling")
        self.api("getMe")
        LOG.info("Telegram worker ready")
        offset = None
        last_cleanup = 0
        while True:
            try:
                if time.monotonic() - last_cleanup > 3600 or last_cleanup == 0:
                    with self.b.database_transaction() as db:
                        db.execute("DELETE FROM zaki3_telegram_updates WHERE created_at < now()-interval '7 days'")
                        db.execute("DELETE FROM zaki3_telegram_codes WHERE expires<=now()")
                    last_cleanup = time.monotonic()
                params = {"timeout": 25, "limit": 10, "allowed_updates": ["message"]}
                if offset is not None:
                    params["offset"] = offset
                updates = self.api("getUpdates", params, timeout=40)
                for update in updates:
                    update_id = update["update_id"]
                    if self.claim(update_id):
                        try:
                            self.handle(update)
                        except Exception as exc:
                            LOG.warning("Update failed: %s", type(exc).__name__)
                    offset = update_id + 1
            except Exception as exc:
                LOG.warning("Polling paused: %s", type(exc).__name__)
                time.sleep(5)


def register_telegram_webhook(app, backend):
    """Optional synchronous webhook; authenticated separately from browser CSRF."""
    from flask import request, abort
    import hmac
    for name in ("urllib3", "httpx", "httpcore"):
        logging.getLogger(name).setLevel(logging.CRITICAL)

    @app.post('/telegram/webhook')
    def telegram_webhook():
        if os.getenv('TELEGRAM_ENABLED', '0') != '1' or os.getenv('TELEGRAM_MODE', 'polling') != 'webhook':
            abort(404)
        secret = os.getenv('TELEGRAM_WEBHOOK_SECRET', '')
        supplied = request.headers.get('X-Telegram-Bot-Api-Secret-Token', '')
        if not re.fullmatch(r'[A-Za-z0-9_-]{32,256}', secret) or not hmac.compare_digest(secret.encode(), supplied.encode()):
            abort(403)
        token = os.getenv('TELEGRAM_BOT_TOKEN', '').strip()
        if not token or not backend.ANTHROPIC_API_KEY:
            abort(503)
        if request.content_length is None or request.content_length > 262144:
            abort(413)
        update = request.get_json(silent=True)
        if not isinstance(update, dict) or type(update.get('update_id')) is not int or not 0 <= update['update_id'] < 2**63:
            abort(400)
        if not isinstance(update.get('message'), dict):
            return '', 200
        worker = Worker(backend, token)
        try:
            if worker.claim(update['update_id']):
                try:
                    worker.handle(update)
                except Exception as exc:
                    # Do not replay a claimed AI request or expose private payloads.
                    LOG.warning('Webhook update failed: %s', type(exc).__name__)
            return '', 200
        finally:
            worker.http.close()
            worker.ai.close()


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    # Silence HTTP client logging, which could include token-bearing URLs.
    for name in ("urllib3", "httpx", "httpcore"):
        logging.getLogger(name).setLevel(logging.CRITICAL)
    if os.getenv("TELEGRAM_MODE", "polling") != "polling":
        raise SystemExit("Polling worker disabled in webhook mode.")
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    if os.getenv("TELEGRAM_ENABLED", "0") != "1" or not token:
        raise SystemExit("Telegram is disabled or TELEGRAM_BOT_TOKEN is missing.")
    import app as backend
    if not backend.ANTHROPIC_API_KEY:
        raise SystemExit("ANTHROPIC_API_KEY is missing.")
    try:
        Worker(backend, token).run()
    except TelegramError:
        raise SystemExit("Telegram startup failed. Check the bot token and webhook configuration.") from None


if __name__ == "__main__":
    main()
