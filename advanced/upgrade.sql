
-- =====================================================
-- ZAKI AI — DATABASE UPGRADE
-- Compatible with the existing ZAKI v3 database
-- =====================================================

BEGIN;

-- =====================================================
-- 1. USER AUTHENTICATION
-- =====================================================

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS password_hash TEXT;

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS auth_version INTEGER
NOT NULL DEFAULT 0;

-- Google authentication

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS google_sub TEXT;

CREATE UNIQUE INDEX IF NOT EXISTS
zaki3_users_google_sub_idx
ON public.zaki3_users (google_sub);


-- =====================================================
-- 2. PERSONALIZATION
-- =====================================================

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS profile TEXT;

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS preferences TEXT;

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS memory_enabled BOOLEAN
NOT NULL DEFAULT FALSE;

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS onboarding_completed BOOLEAN
NOT NULL DEFAULT FALSE;

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS preferred_language TEXT
NOT NULL DEFAULT 'en';

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS preferred_theme TEXT
NOT NULL DEFAULT 'auto';


-- =====================================================
-- 3. BACKUP EMAIL RECOVERY
-- =====================================================

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS backup_email_cipher TEXT;

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS backup_email_lookup TEXT;

ALTER TABLE public.zaki3_users
ADD COLUMN IF NOT EXISTS backup_email_verified BOOLEAN
NOT NULL DEFAULT FALSE;

CREATE UNIQUE INDEX IF NOT EXISTS
zaki3_backup_email_unique
ON public.zaki3_users (backup_email_lookup)
WHERE backup_email_verified = TRUE;


-- =====================================================
-- 4. VERIFICATION CODES
-- =====================================================

ALTER TABLE public.zaki3_codes
ADD COLUMN IF NOT EXISTS challenge TEXT;

ALTER TABLE public.zaki3_codes
ADD COLUMN IF NOT EXISTS purpose TEXT;

ALTER TABLE public.zaki3_codes
ADD COLUMN IF NOT EXISTS pending_hash TEXT;

ALTER TABLE public.zaki3_codes
ADD COLUMN IF NOT EXISTS auth_version INTEGER;


-- =====================================================
-- 5. ACCOUNT RECOVERY TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS public.zaki3_recovery_codes (

    challenge TEXT PRIMARY KEY,

    email_lookup TEXT NOT NULL,

    digest TEXT NOT NULL,

    purpose TEXT NOT NULL,

    pending_cipher TEXT,

    expires TIMESTAMPTZ NOT NULL,

    sent TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    attempts INTEGER NOT NULL DEFAULT 0

);

CREATE INDEX IF NOT EXISTS
zaki3_recovery_expiry_idx
ON public.zaki3_recovery_codes (expires);


-- =====================================================
-- 6. AUTHENTICATION RATE LIMITS
-- =====================================================

CREATE TABLE IF NOT EXISTS public.zaki3_auth_limits (

    email TEXT PRIMARY KEY,

    window_start TIMESTAMPTZ NOT NULL,

    attempts INTEGER NOT NULL DEFAULT 0

);


-- =====================================================
-- 7. CHAT MANAGEMENT
-- =====================================================

ALTER TABLE public.zaki3_chats
ADD COLUMN IF NOT EXISTS pinned BOOLEAN
NOT NULL DEFAULT FALSE;

ALTER TABLE public.zaki3_chats
ADD COLUMN IF NOT EXISTS archived BOOLEAN
NOT NULL DEFAULT FALSE;

ALTER TABLE public.zaki3_chats
ADD COLUMN IF NOT EXISTS mode TEXT
NOT NULL DEFAULT 'general';


-- =====================================================
-- 8. MESSAGE MANAGEMENT
-- =====================================================

ALTER TABLE public.zaki3_messages
ADD COLUMN IF NOT EXISTS suggestions_cipher TEXT;

ALTER TABLE public.zaki3_messages
ADD COLUMN IF NOT EXISTS response_status TEXT
NOT NULL DEFAULT 'complete';


-- =====================================================
-- 9. DAILY AI USAGE
-- =====================================================

CREATE TABLE IF NOT EXISTS public.zaki3_usage (

    user_id BIGINT NOT NULL
    REFERENCES public.zaki3_users(id)
    ON DELETE CASCADE,

    day DATE NOT NULL DEFAULT CURRENT_DATE,

    count INTEGER NOT NULL DEFAULT 0,

    PRIMARY KEY (user_id, day)

);


-- =====================================================
-- 10. DATABASE PERFORMANCE
-- =====================================================

CREATE INDEX IF NOT EXISTS
zaki3_chat_history_index
ON public.zaki3_messages (chat_id, id);

CREATE INDEX IF NOT EXISTS
zaki3_user_chats_index
ON public.zaki3_chats (user_id, updated DESC);

CREATE INDEX IF NOT EXISTS
zaki3_sidebar_index
ON public.zaki3_chats (
    user_id,
    archived,
    pinned DESC,
    updated DESC
);


-- =====================================================
-- 11. ROW LEVEL SECURITY
-- =====================================================

ALTER TABLE public.zaki3_users
ENABLE ROW LEVEL SECURITY;

ALTER TABLE public.zaki3_codes
ENABLE ROW LEVEL SECURITY;

ALTER TABLE public.zaki3_chats
ENABLE ROW LEVEL SECURITY;

ALTER TABLE public.zaki3_messages
ENABLE ROW LEVEL SECURITY;

ALTER TABLE public.zaki3_usage
ENABLE ROW LEVEL SECURITY;

ALTER TABLE public.zaki3_auth_limits
ENABLE ROW LEVEL SECURITY;

ALTER TABLE public.zaki3_recovery_codes
ENABLE ROW LEVEL SECURITY;


-- Restrict direct access through public API roles.
-- Flask continues using its authorized database connection.

REVOKE ALL ON TABLE

    public.zaki3_users,
    public.zaki3_codes,
    public.zaki3_chats,
    public.zaki3_messages,
    public.zaki3_usage,
    public.zaki3_auth_limits,
    public.zaki3_recovery_codes

FROM PUBLIC, anon, authenticated;


-- =====================================================
-- 12. COMPLETE MIGRATION
-- =====================================================

COMMIT;

SELECT 'ZAKI AI database upgrade completed' AS status;
