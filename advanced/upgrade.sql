
BEGIN;

-- Backup email recovery information

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS backup_email_cipher TEXT;

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS backup_email_lookup TEXT;

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS backup_email_verified
BOOLEAN NOT NULL DEFAULT FALSE;

CREATE UNIQUE INDEX IF NOT EXISTS
zaki3_backup_email_unique
ON public.zaki3_users (backup_email_lookup)
WHERE backup_email_verified = TRUE;

-- Recovery verification challenges

CREATE TABLE IF NOT EXISTS
public.zaki3_recovery_codes (
    challenge TEXT PRIMARY KEY,
    email_lookup TEXT NOT NULL,
    digest TEXT NOT NULL,
    purpose TEXT NOT NULL,
    pending_cipher TEXT,
    expires TIMESTAMPTZ NOT NULL,
    sent TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    attempts INTEGER NOT NULL DEFAULT 0
);

-- Conversation modes

ALTER TABLE public.zaki3_chats
ADD COLUMN IF NOT EXISTS mode
TEXT NOT NULL DEFAULT 'general';

-- Follow-up suggestions

ALTER TABLE public.zaki3_messages
ADD COLUMN IF NOT EXISTS suggestions_cipher TEXT;

-- Faster conversation history retrieval

CREATE INDEX IF NOT EXISTS
zaki3_chat_history_index
ON public.zaki3_messages (chat_id, id);

CREATE INDEX IF NOT EXISTS
zaki3_user_chats_index
ON public.zaki3_chats (user_id, updated DESC);

-- Protect recovery information

ALTER TABLE public.zaki3_recovery_codes
ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON public.zaki3_recovery_codes
FROM anon, authenticated, PUBLIC;

COMMIT;
BEGIN;

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS google_sub TEXT;

CREATE UNIQUE INDEX IF NOT EXISTS zaki3_users_google_sub_idx
ON public.zaki3_users (google_sub);

COMMIT;
