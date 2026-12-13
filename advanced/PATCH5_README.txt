ZAKI AI — PATCH 6 (cumulative patches 1–6)
==========================================
This is a replacement-file package, NOT a complete repository. Preserve your existing
configuration, database.py, translations.py, base.html, requirements.txt, style.css,
other templates, migrations and environment variables. Back up source and database.

1. DATABASE FIRST (staging recommended)
Run PATCH6_RECOVERY.sql in Supabase SQL Editor. It includes the Patch 5 migration
and adds an expiry index; safe to run again against the compatible existing zaki3
schema. Assumes prior auth/account/chat migrations and bigint user IDs. If any SQL
fails, stop rather than dropping tables. Telegram also requires the existing
Telegram tables (accounts, codes, updates) and the existing usage/message schema.
No new Python packages required by this patch. Preserve SECRET_KEY and
DATA_ENCRYPTION_KEY. Do not commit tokens or .env files.

2. COPY FILES INTO advanced/
Replace app.py, telegram_bot.py, static/chat.js, templates/chat.html.
Add or replace recovery.py and templates/recovery.html.
Keep PATCH6_RECOVERY.sql at the root, not in templates; it need not be served.
If Patch 5 was installed, replace the same six files and run the new SQL.

3. TELEGRAM (choose exactly one mode)
Polling: existing behavior, TELEGRAM_MODE=polling (or unset); keep one separate
worker running python telegram_bot.py, and no registered Telegram webhook.
If Telegram is disabled, do not enable it just to install this patch.
Webhook (experimental): stop polling worker; set TELEGRAM_ENABLED=1,
TELEGRAM_MODE=webhook, TELEGRAM_WEBHOOK_SECRET=<random token> on the web service.
Keep TELEGRAM_BOT_TOKEN, TELEGRAM_BOT_USERNAME and ANTHROPIC_API_KEY configured.
Generate a secret with: python -c "import secrets; print(secrets.token_urlsafe(32))"
Set that exact value both on Render and when registering the webhook.
Deploy the web app first. From a trusted terminal where TELEGRAM_BOT_TOKEN and
TELEGRAM_WEBHOOK_SECRET are already securely set in environment variables, run:

python -c "import os, requests; r=requests.post('https://api.telegram.org/bot'+os.environ['TELEGRAM_BOT_TOKEN']+'/setWebhook', json={'url':'https://zakichats.com/telegram/webhook','secret_token':os.environ['TELEGRAM_WEBHOOK_SECRET'],'allowed_updates':['message'],'max_connections':1}, timeout=20); print('Webhook registration:', r.ok and r.json().get('ok',False))"

Change the hostname if your actual HTTPS deployment differs. Do not share the
secret or token. The endpoint authenticates the Telegram secret header, rejects
oversized or malformed updates and deduplicates update IDs. Browser CSRF is
bypassed only for this endpoint. Webhook processing is synchronous: long AI calls
can exceed hosting request timeouts and a crash after claiming an update can lose
it. Use polling for production until a durable job queue has been implemented and
live-tested. In webhook mode, schedule periodic deletion of expired Telegram codes
and update IDs older than seven days using your existing database maintenance job.
To switch back, remove the webhook via Telegram deleteWebhook (without dropping
pending updates), then set polling mode and restart only one polling worker.

4. RECOVERY
Four translated interface languages: English, Arabic, Turkish, German. Other
languages use English fallback. Verification emails remain English. The recovery
form uses the saved session language and theme. The existing per-address/account
limits are retained; a global cap of 60 outgoing-code budget units per 15 minutes
counts setup as two units. This may throttle legitimate users under heavy load;
consider infrastructure rate limiting before a public launch. Expired recovery
challenges are removed on accepted start requests; for inactive periods schedule
DELETE FROM zaki3_email_recovery_challenges WHERE expires < now();
Recovery requires proof of access to both inboxes at setup and backup inbox when
recovering. No password reset or automatic login is performed by email recovery.

5. TEST BEFORE DEPLOYING TO PRODUCTION
Validate existing login/signup, Google login, password reset, correct/wrong/expired
recovery codes, backup removal and replacement, duplicate or unknown backup,
account deletion, attachment types/limits, mobile chat, pets, streaming and quota.
For Telegram test linking, unlinking, text response, duplicate update, wrong secret,
and API timeout. Confirm account history and encryption work with existing data.

Validation is local only: Python compilation, Node syntax check, Jinja parsing and
simulated webhook cases. Flask and production service dependencies were unavailable
for full integration tests. PostgreSQL, Brevo, Claude, Google and Telegram live
calls have not been tested. This is the final planned development patch, not a
production-readiness guarantee. Deployment and any resulting fixes remain.
