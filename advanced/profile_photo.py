"""Private, optional profile photos. No third-party request until explicit consent."""
import base64
import io
import warnings
from urllib.parse import urlsplit
import requests
from PIL import Image, ImageOps, ImageDraw, UnidentifiedImageError
from flask import request, session, Response, redirect, url_for, flash, abort
from translations import get_translations

MAX_BYTES = 3 * 1024 * 1024
PALETTES = {'sand':('#e9dfcc','#806443'),'rose':('#f1d8df','#99556b'),'sage':('#e1e9d8','#537451'),'ocean':('#d8e8f1','#416c90'),'lavender':('#e9e0f4','#7962a1'),'night':('#344152','#d0d8e5')}

def valid_google_picture(value):
    if not isinstance(value,str) or len(value)>1000: return False
    try:
        u=urlsplit(value)
        return u.scheme=='https' and u.hostname in {'lh3.googleusercontent.com','lh4.googleusercontent.com','lh5.googleusercontent.com','lh6.googleusercontent.com'} and not u.username and not u.password and u.port in (None,443) and not u.fragment
    except ValueError: return False

def sanitize_photo(raw):
    if not raw or len(raw)>MAX_BYTES: raise ValueError('size')
    with warnings.catch_warnings():
        warnings.simplefilter('error',Image.DecompressionBombWarning)
        with Image.open(io.BytesIO(raw)) as im:
            if im.format not in {'JPEG','PNG','WEBP'} or im.width*im.height>16_000_000: raise ValueError('format')
            im=ImageOps.fit(ImageOps.exif_transpose(im).convert('RGB'),(192,192),method=Image.Resampling.LANCZOS)
            out=io.BytesIO(); im.save(out,'JPEG',quality=85)
            return out.getvalue()

def avatar_image(name):
    bg,fg=PALETTES[name]; im=Image.new('RGB',(192,192),bg); d=ImageDraw.Draw(im)
    d.ellipse((65,30,127,92),fill=fg); d.rounded_rectangle((36,105,156,205),radius=48,fill=fg)
    out=io.BytesIO(); im.save(out,'JPEG',quality=90); return out.getvalue()

def download_google_picture(url):
    if not valid_google_picture(url): raise ValueError('invalid Google photo')
    with requests.get(url,stream=True,allow_redirects=False,timeout=(4,8)) as res:
        if res.status_code!=200: raise ValueError('photo unavailable')
        raw=bytearray()
        for part in res.iter_content(16384):
            raw.extend(part)
            if len(raw)>MAX_BYTES: raise ValueError('size')
        return sanitize_photo(bytes(raw))

def register_profile_photo(app,login_required,transaction,encrypt,decrypt):
    @app.get('/account/avatar/<avatar>')
    @login_required
    def profile_avatar_sample(avatar):
        if avatar not in PALETTES: abort(404)
        return Response(avatar_image(avatar),mimetype='image/jpeg')

    @app.get('/account/profile/photo')
    @login_required
    def profile_photo_image():
        uid=session['user_id']
        with transaction() as db:
            row=db.execute('SELECT profile_photo_cipher FROM zaki3_users WHERE id=%s AND auth_version=%s',(uid,session['auth_version'])).fetchone()
        if not row or not row['profile_photo_cipher']: abort(404)
        try: raw=base64.b64decode(decrypt(row['profile_photo_cipher'],f'photo:{uid}'),validate=True)
        except Exception: abort(404)
        return Response(raw,mimetype='image/jpeg')

    @app.post('/account/profile/photo')
    @login_required
    def profile_photo_save():
        uid=session['user_id']; t=get_translations(session.get('lang','en'))
        action=request.form.get('action'); avatar=request.form.get('avatar')
        try:
            if avatar in PALETTES: raw=avatar_image(avatar)
            elif action=='remove': raw=None
            elif action=='google':
                if session.get('google_photo_uid')!=uid: raise ValueError('consent source')
                raw=download_google_picture(session.get('google_photo_candidate'))
            elif action=='upload':
                file=request.files.get('camera') or request.files.get('photo')
                if not file or not file.filename:
                    flash(t['photo_choose']); return redirect(url_for('chat',id=session.get('chat_id')),code=303)
                raw=sanitize_photo(file.stream.read(MAX_BYTES+1))
            else: abort(400)
        except (ValueError,OSError,Image.DecompressionBombError,Image.DecompressionBombWarning,requests.RequestException):
            flash(t['photo_error']); return redirect(url_for('chat',id=session.get('chat_id')),code=303)
        cipher=encrypt(base64.b64encode(raw).decode('ascii'),f'photo:{uid}') if raw is not None else None
        with transaction() as db:
            changed=db.execute('UPDATE zaki3_users SET profile_photo_cipher=%s WHERE id=%s AND auth_version=%s RETURNING id',(cipher,uid,session['auth_version'])).fetchone()
        if not changed: abort(401)
        flash(t['photo_saved'])
        return redirect(url_for('chat',id=session.get('chat_id')),code=303)
