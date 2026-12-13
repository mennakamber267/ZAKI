BEGIN;
ALTER TABLE zaki3_users ADD COLUMN IF NOT EXISTS backup_email_verified boolean NOT NULL DEFAULT false;
CREATE TABLE IF NOT EXISTS zaki3_verified_backup_emails (
 user_id bigint PRIMARY KEY REFERENCES zaki3_users(id) ON DELETE CASCADE,
 backup_lookup text UNIQUE NOT NULL,
 verified_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS zaki3_email_recovery_challenges (
 scope text PRIMARY KEY, challenge text UNIQUE NOT NULL,
 purpose text NOT NULL CHECK (purpose IN ('setup','recover')),
 user_id bigint REFERENCES zaki3_users(id) ON DELETE CASCADE,
 auth_version integer, backup_lookup text NOT NULL,
 primary_digest text NOT NULL, backup_digest text NOT NULL,
 sent timestamptz NOT NULL, expires timestamptz NOT NULL,
 attempts integer NOT NULL DEFAULT 0
);
ALTER TABLE zaki3_verified_backup_emails ENABLE ROW LEVEL SECURITY;
ALTER TABLE zaki3_email_recovery_challenges ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON zaki3_verified_backup_emails, zaki3_email_recovery_challenges FROM PUBLIC, anon, authenticated;
CREATE INDEX IF NOT EXISTS zaki3_recovery_expiry ON zaki3_email_recovery_challenges(expires);
COMMIT;
