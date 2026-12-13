BEGIN;
ALTER TABLE public.zaki3_users ADD COLUMN IF NOT EXISTS profile_photo_cipher text;
COMMIT;
