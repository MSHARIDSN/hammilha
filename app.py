import hashlib
import hmac
import html
import json
import os
import re
import secrets
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import timedelta, timezone

from flask import Flask, request, send_file, jsonify, Response, after_this_request, redirect
import yt_dlp

import pages
from store import make_store, now_utc, parse_iso

app = Flask(__name__)
DOWNLOAD_DIR = tempfile.mkdtemp(prefix="dl_")
store = make_store()

# ---------------------------------------------------------------- settings

FREE_DAILY = int(os.environ.get("FREE_DAILY", "3"))
SECRET = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
TAP_SECRET_KEY = os.environ.get("TAP_SECRET_KEY", "")
BASE_URL = os.environ.get("BASE_URL", "").rstrip("/")
TAP_API = "https://api.tap.company/v2"
RIYADH = timezone(timedelta(hours=3))
COOKIE = "hml_sub"

# Prices in SAR. Change them here.
PLANS = {
    "week":  {"name": "أسبوع",  "price": 5,  "days": 7,   "per": "تجربة قصيرة"},
    "month": {"name": "شهر",    "price": 15, "days": 30,  "per": "أوفر من الأسبوعي", "best": True},
    "year":  {"name": "سنة",    "price": 99, "days": 365, "per": "توفّر ٤٥٪ مقارنة بالشهري"},
}

if store.kind == "sqlite":
    app.logger.warning("SUPABASE_URL / SUPABASE_SERVICE_KEY not set: using local SQLite. "
                       "Subscriptions will be lost on every Render deploy.")

# ---------------------------------------------------------------- platforms

PLATFORMS = {
    "tiktok":    re.compile(r"^https?://([a-z0-9-]+\.)*tiktok\.com/", re.I),
    "instagram": re.compile(r"^https?://([a-z0-9-]+\.)*instagram\.com/", re.I),
    "x":         re.compile(r"^https?://([a-z0-9-]+\.)*(twitter|x)\.com/", re.I),
    "snapchat":  re.compile(r"^https?://([a-z0-9-]+\.)*snapchat\.com/", re.I),
}
PLATFORM_NAMES = {"tiktok": "تيك توك", "instagram": "انستقرام", "x": "إكس", "snapchat": "سناب شات"}

# Video CDNs the /proxy endpoint may relay from.
PROXY_HOSTS = (
    "tikwm.com", "tiktokcdn.com", "tiktokcdn-us.com", "tiktokv.com", "tiktokv.us", "muscdn.com",
    "cdninstagram.com", "fbcdn.net",
    "twimg.com",
    "sc-cdn.net", "snapchat.com", "snap-dev.net",
)

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
TIKWM = "https://www.tikwm.com"
BAD_URL = "الرابط لازم يكون من تيك توك أو انستقرام أو إكس أو سناب شات."
NOT_FOUND = "ما قدرنا نوصل للمقطع. قد يكون خاصاً أو محذوفاً، أو الرابط غير صالح."
SLIDESHOW = "هذا المنشور صور وليس فيديو، والموقع يحمّل الفيديوهات فقط."
NO_VIDEO = "هذا المنشور صور وما فيه فيديو. الموقع يحمّل الفيديوهات بس."
BLOCKED = {
    "instagram": "انستقرام رفض الطلب. تأكد أن الحساب عام وأن المنشور فيه فيديو، وجرّب بعد دقائق.",
    "x": "ما قدرنا نجيب المقطع من إكس. تأكد أن التغريدة فيها فيديو وأن الحساب عام.",
    "snapchat": "ما قدرنا نجيب المقطع من سناب. تأكد أن المقطع عام (سبوتلايت أو قصة عامة) وجرّب مرة ثانية.",
}


def detect(url):
    for name, rx in PLATFORMS.items():
        if rx.match(url):
            return name
    return None


def _url_from_form():
    url = (request.form.get("url") or "").strip()
    p = detect(url)
    return (url, p) if p else (None, None)


# ---------------------------------------------------------------- who is this visitor

def client_key():
    ip = (request.headers.get("X-Forwarded-For") or request.remote_addr or "").split(",")[0].strip()
    return hashlib.sha256((SECRET + "|" + ip).encode()).hexdigest()[:32]


def today():
    return now_utc().astimezone(RIYADH).strftime("%Y-%m-%d")


def current_sub():
    code = request.cookies.get(COOKIE, "")
    if not code or len(code) > 40:
        return None
    try:
        sub = store.get_sub(code)
    except Exception:
        app.logger.exception("sub lookup failed")
        return None
    if sub and parse_iso(sub["expires_at"]) > now_utc():
        return sub
    return None


def expiry_label(sub):
    return parse_iso(sub["expires_at"]).astimezone(RIYADH).strftime("%Y/%m/%d")


def make_token():
    exp = str(int(time.time()) + 15 * 60)
    sig = hmac.new(SECRET.encode(), (exp + "|" + client_key()).encode(), hashlib.sha256).hexdigest()[:32]
    return exp + "." + sig


def token_ok(tok):
    try:
        exp, sig = (tok or "").split(".", 1)
        if int(exp) < time.time():
            return False
    except ValueError:
        return False
    good = hmac.new(SECRET.encode(), (exp + "|" + client_key()).encode(), hashlib.sha256).hexdigest()[:32]
    return hmac.compare_digest(sig, good)


# ---------------------------------------------------------------- lookups

class SlideshowError(Exception):
    pass


def _abs(u):
    if u and u.startswith("/"):
        return TIKWM + u
    return u or ""


def tikwm_info(url, hd):
    q = urllib.parse.urlencode({"url": url, "hd": 1})
    req = urllib.request.Request(f"{TIKWM}/api/?{q}", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        payload = json.load(r)
    d = payload.get("data")
    if payload.get("code") != 0 or not d:
        raise ValueError(payload.get("msg") or "tikwm: no data")
    if d.get("images"):
        raise SlideshowError()
    video = _abs((d.get("hdplay") or d.get("play")) if hd else (d.get("play") or d.get("hdplay")))
    if not video:
        raise ValueError("tikwm: no video url")
    return {
        "id": str(d.get("id") or "video"),
        "title": (d.get("title") or "")[:200],
        "author": (d.get("author") or {}).get("unique_id", ""),
        "thumbnail": _abs(d.get("cover") or d.get("origin_cover")),
        "video": video,
    }


def ytdlp_format(hd):
    # Only single-file formats with both sound and picture: Render has no ffmpeg to merge.
    both = "[vcodec!=none][acodec!=none]"
    if hd:
        return f"best{both}[protocol^=http]/best{both}/best"
    return f"best{both}[height<=720][protocol^=http]/best{both}[protocol^=http]/best{both}/best"


def ytdlp_info(url, hd):
    opts = {"quiet": True, "no_warnings": True, "noplaylist": True, "format": ytdlp_format(hd),
            "http_headers": {"User-Agent": UA}}
    with yt_dlp.YoutubeDL(opts) as ydl:
        meta = ydl.extract_info(url, download=False)
    if meta.get("_type") == "playlist":
        entries = [e for e in (meta.get("entries") or []) if e]
        if not entries:
            raise LookupError("no video")
        meta = entries[0]
    if not meta.get("url") and not meta.get("requested_formats"):
        raise LookupError("no video")
    video = meta.get("url") or ""
    if not video.startswith("http") or ".m3u8" in video:
        video = ""  # browser can't save a stream; /download handles it
    return {
        "id": str(meta.get("id") or "video"),
        "title": (meta.get("description") or meta.get("title") or "")[:200],
        "author": meta.get("uploader_id") or meta.get("uploader") or meta.get("creator") or "",
        "thumbnail": meta.get("thumbnail") or "",
        "video": video,
    }


# ---------------------------------------------------------------- instagram

IG_CODE_RE = re.compile(r"instagram\.com/(?:[A-Za-z0-9_.]+/)?(?:p|reel|reels|tv)/([A-Za-z0-9_-]+)", re.I)


def _unescape_js(v):
    while "\\\\" in v:
        v = v.replace("\\\\", "\\")
    v = v.replace("\\/", "/")
    return re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), v)


def _js_field(page, name):
    m = re.search(r'\\*"' + name + r'\\*"\s*:\s*\\*"(https?:.*?)\\*"', page)
    return _unescape_js(m.group(1)) if m else ""


def instagram_embed_info(url):
    """Read a post from Instagram's public embed page, which is blocked less often than the main site."""
    m = IG_CODE_RE.search(url)
    if not m:
        raise LookupError("no shortcode")
    code = m.group(1)
    req = urllib.request.Request(f"https://www.instagram.com/p/{code}/embed/captioned/",
                                 headers={"User-Agent": UA, "Accept-Language": "ar,en;q=0.8"})
    with urllib.request.urlopen(req, timeout=20) as r:
        page = r.read(3_000_000).decode("utf-8", "replace")
    video = _js_field(page, "video_url")
    if not video:
        vm = re.search(r'<video[^>]+src="([^"]+)"', page)
        video = html.unescape(vm.group(1)) if vm else ""
    if not video:
        says_photo = re.search(r'\\*"is_video\\*"\s*:\s*false', page)
        says_video = re.search(r'\\*"is_video\\*"\s*:\s*true', page) or "GraphVideo" in page or "XDTGraphVideo" in page
        if says_photo and not says_video:
            raise LookupError("photo post")
        raise ValueError("instagram embed: no video found")
    um = re.search(r'\\*"username\\*"\s*:\s*\\*"([A-Za-z0-9_.]+)', page)
    return {"id": code, "title": "", "author": um.group(1) if um else "",
            "thumbnail": _js_field(page, "display_url"), "video": video}


def ytdlp_error(platform, e):
    msg = str(e).lower()
    if "no video" in msg or "there is no video" in msg or "no media" in msg:
        return NO_VIDEO, 404
    return BLOCKED.get(platform, NOT_FOUND), 502


# ---------------------------------------------------------------- snapchat

NEXT_DATA_RE = re.compile(r'<script[^>]+id="__NEXT_DATA__"[^>]*>(.*?)</script>', re.S)
OG_VIDEO_RE = re.compile(r'<meta[^>]+property="og:video(?::secure_url|:url)?"[^>]+content="([^"]+)"', re.I)


def _walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from _walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from _walk(v)


def _first_str(d, *paths):
    for path in paths:
        cur = d
        for k in path:
            cur = cur.get(k) if isinstance(cur, dict) else None
        if isinstance(cur, str) and cur:
            return cur
    return ""


def snapchat_info(url):
    """Follow Snapchat share links (snapchat.com/t/...) and read the video from the page data.
    Covers Spotlight, public stories and profile highlight links."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "ar,en;q=0.8"})
    with urllib.request.urlopen(req, timeout=20) as r:
        final = r.geturl()
        page = r.read(4_000_000).decode("utf-8", "replace")
    path_parts = [p for p in urllib.parse.urlparse(final).path.split("/") if p]
    want = path_parts[-1] if path_parts else ""

    candidates = []  # (score, video, thumb, title, author, id)
    m = NEXT_DATA_RE.search(page)
    if m:
        data = json.loads(m.group(1))
        for d in _walk(data):
            md = d.get("metadata") if isinstance(d.get("metadata"), dict) else None
            if md and isinstance(md.get("videoMetadata"), dict) and md["videoMetadata"].get("contentUrl"):
                vm, sid = md["videoMetadata"], _first_str(d, ("story", "storyId", "value"))
                candidates.append((3 if want and want == sid else 1, vm["contentUrl"], vm.get("thumbnailUrl", ""),
                                   md.get("description") or vm.get("description") or vm.get("name") or "",
                                   _first_str(vm, ("creator", "personCreator", "username")), sid or want))
                continue
            vm = d.get("videoMetadata") if isinstance(d.get("videoMetadata"), dict) else None
            if vm and vm.get("contentUrl"):
                sid = _first_str(d, ("story", "storyId", "value"), ("id",))
                candidates.append((2 if want and want == sid else 1, vm["contentUrl"], vm.get("thumbnailUrl", ""),
                                   vm.get("description") or vm.get("name") or "",
                                   _first_str(vm, ("creator", "personCreator", "username")), sid or want))
            snap_urls = d.get("snapUrls") if isinstance(d.get("snapUrls"), dict) else None
            if snap_urls and snap_urls.get("mediaUrl") and d.get("snapMediaType", 1) in (1, "SNAP_MEDIA_TYPE_VIDEO"):
                sid = _first_str(d, ("snapId", "value"))
                candidates.append((2 if want and want == sid else 1, snap_urls["mediaUrl"],
                                   _first_str(snap_urls, ("mediaPreviewUrl", "value")), "", "", sid or want))
        author = _first_str(data, ("props", "pageProps", "userProfile", "publicProfileInfo", "username"),
                            ("props", "pageProps", "userProfile", "userInfo", "username"))
    else:
        author = ""
    if not candidates:
        og = OG_VIDEO_RE.search(page)
        if og:
            candidates.append((0, html.unescape(og.group(1)), "", "", "", want))
    if not candidates:
        raise LookupError("no snapchat video")
    candidates.sort(key=lambda c: -c[0])
    _, video, thumb, title, who, vid = candidates[0]
    return {"id": re.sub(r"[^A-Za-z0-9_-]", "", vid)[:60] or "video", "title": title[:200],
            "author": who or author, "thumbnail": thumb or "", "video": video}


PAGE_READERS = {"snapchat": snapchat_info, "instagram": instagram_embed_info}

# ---------------------------------------------------------------- pages

def days_label(d):
    return f"لمدة {d} أيام" if d <= 10 else f"لمدة {d} يوم"


def plans_html():
    out = []
    for pid, p in PLANS.items():
        perks = ["تحميل بلا حد", "أعلى جودة متاحة", "كل المنصات الأربع"]
        tag = '<span class="tag">الأكثر طلباً</span>' if p.get("best") else ""
        out.append(
            f'<div class="plan{" best" if p.get("best") else ""}">{tag}'
            f'<span class="pname">باقة {p["name"]}</span>'
            f'<span class="price">{p["price"]} <small>ر.س</small></span>'
            f'<span class="per"><b>{days_label(p["days"])}</b><br>{p["per"]}</span>'
            f'<ul>{"".join(f"<li>{x}</li>" for x in perks)}</ul>'
            f'<a class="btn {"btn-main" if p.get("best") else "btn-dark"}" href="/plans?plan={pid}">اشترك</a></div>')
    return "".join(out)


def page(title, body, narrow=True, robots="index,follow", status=200):
    return Response(pages.shell(title, body, narrow, robots), status=status, mimetype="text/html")


@app.get("/")
def index():
    return Response(pages.index(plans_html(), FREE_DAILY), mimetype="text/html")


@app.get("/privacy")
def privacy():
    return page("سياسة الخصوصية", pages.PRIVACY_BODY, narrow=False)


@app.get("/terms")
def terms():
    return page("شروط الاستخدام", pages.TERMS_BODY, narrow=False)


@app.get("/api/me")
def api_me():
    sub = current_sub()
    if sub:
        return jsonify(subscribed=True, plan=sub["plan"], expires_label=expiry_label(sub))
    try:
        used = store.used(client_key(), today())
    except Exception:
        app.logger.exception("usage read failed")
        used = 0
    return jsonify(subscribed=False, free_limit=FREE_DAILY, free_left=max(0, FREE_DAILY - used))


@app.post("/claim")
def claim():
    """Called right before a download. Subscribers always pass; free users use one of today's downloads."""
    if current_sub():
        return jsonify(token=make_token())
    try:
        n = store.consume(client_key(), today(), FREE_DAILY)
    except Exception:
        app.logger.exception("consume failed")
        return jsonify(error="حدث خطأ، حاول مرة أخرى."), 500
    if n < 0:
        return jsonify(error="limit", free_left=0), 402
    return jsonify(token=make_token(), free_left=max(0, FREE_DAILY - n))


@app.post("/info")
def info():
    url, platform = _url_from_form()
    if not url:
        return jsonify(error=BAD_URL), 400
    hd = current_sub() is not None
    meta = None
    if platform == "tiktok":
        try:
            meta = tikwm_info(url, hd)
        except SlideshowError:
            return jsonify(error=SLIDESHOW), 400
        except Exception:
            app.logger.exception("tikwm info failed, trying yt-dlp")
    if platform in PAGE_READERS:
        try:
            meta = PAGE_READERS[platform](url)
        except LookupError:
            return jsonify(error=NO_VIDEO), 404
        except Exception as e:
            app.logger.warning("%s page read failed, trying yt-dlp: %s", platform, e)
    if meta is None:
        try:
            meta = ytdlp_info(url, hd)
        except LookupError:
            return jsonify(error=NO_VIDEO), 404
        except Exception as e:
            app.logger.warning("yt-dlp info failed (%s): %s", platform, e)
            msg, code = ytdlp_error(platform, e)
            return jsonify(error=msg), code
    meta["platform"] = platform
    return jsonify(meta)


def _stream(upstream):
    try:
        while True:
            chunk = upstream.read(64 * 1024)
            if not chunk:
                break
            yield chunk
    finally:
        upstream.close()


def _host_allowed(host):
    host = (host or "").lower()
    return any(host == h or host.endswith("." + h) for h in PROXY_HOSTS)


@app.get("/proxy")
def proxy():
    """Relay a video file the browser found but couldn't save itself (known video CDNs only)."""
    if not token_ok(request.args.get("t")):
        return jsonify(error="انتهت صلاحية الطلب، اضغط حفظ مرة ثانية."), 403
    target = request.args.get("u", "")
    parts = urllib.parse.urlparse(target)
    if parts.scheme != "https" or not _host_allowed(parts.hostname):
        return jsonify(error=BAD_URL), 400
    referer = TIKWM + "/" if "tik" in (parts.hostname or "") else None
    headers = {"User-Agent": UA}
    if referer:
        headers["Referer"] = referer
    try:
        upstream = urllib.request.urlopen(urllib.request.Request(target, headers=headers), timeout=60)
    except Exception:
        app.logger.exception("proxy fetch failed")
        return jsonify(error="تعذّر تحميل المقطع."), 502
    out = {}
    length = upstream.headers.get("Content-Length")
    if length:
        out["Content-Length"] = length
    return Response(_stream(upstream), mimetype="video/mp4", headers=out)


@app.post("/download")
def download():
    if not token_ok(request.form.get("t")):
        return jsonify(error="انتهت صلاحية الطلب، اضغط حفظ مرة ثانية."), 403
    url, platform = _url_from_form()
    if not url:
        return jsonify(error=BAD_URL), 400
    hd = current_sub() is not None

    if platform == "tiktok":
        try:
            meta = tikwm_info(url, hd)
            req = urllib.request.Request(meta["video"], headers={"User-Agent": UA, "Referer": TIKWM + "/"})
            upstream = urllib.request.urlopen(req, timeout=60)
            headers = {"Content-Disposition": f'attachment; filename="hammilha_tiktok_{meta["id"]}.mp4"'}
            length = upstream.headers.get("Content-Length")
            if length:
                headers["Content-Length"] = length
            return Response(_stream(upstream), mimetype="video/mp4", headers=headers)
        except SlideshowError:
            return jsonify(error=SLIDESHOW), 400
        except Exception:
            app.logger.exception("tikwm download failed, trying yt-dlp")

    if platform in PAGE_READERS:
        try:
            meta = PAGE_READERS[platform](url)
            upstream = urllib.request.urlopen(urllib.request.Request(meta["video"], headers={"User-Agent": UA}), timeout=60)
            headers = {"Content-Disposition": f'attachment; filename="hammilha_{platform}_{meta["id"]}.mp4"'}
            length = upstream.headers.get("Content-Length")
            if length:
                headers["Content-Length"] = length
            return Response(_stream(upstream), mimetype="video/mp4", headers=headers)
        except LookupError:
            return jsonify(error=NO_VIDEO), 404
        except Exception as e:
            app.logger.warning("%s page download failed, trying yt-dlp: %s", platform, e)

    file_id = uuid.uuid4().hex
    opts = {
        "outtmpl": os.path.join(DOWNLOAD_DIR, file_id + ".%(ext)s"),
        "format": ytdlp_format(hd),
        "noplaylist": True,
        "playlist_items": "1",
        "quiet": True,
        "no_warnings": True,
        "max_filesize": 300 * 1024 * 1024,
        "http_headers": {"User-Agent": UA},
    }
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            meta = ydl.extract_info(url, download=True)
            if meta.get("_type") == "playlist":
                meta = next(e for e in meta.get("entries") or [] if e)
            path = ydl.prepare_filename(meta)
    except Exception as e:
        app.logger.warning("yt-dlp download failed (%s): %s", platform, e)
        msg, code = ytdlp_error(platform, e)
        return jsonify(error=msg), code

    if not os.path.exists(path):
        return jsonify(error="لم يُعثر على الملف بعد التحميل."), 500

    @after_this_request
    def cleanup(response):
        try:
            os.remove(path)
        except OSError:
            pass
        return response

    ext = os.path.splitext(path)[1] or ".mp4"
    return send_file(path, as_attachment=True, download_name=f"hammilha_{platform}_{meta.get('id', 'video')}{ext}")


# ---------------------------------------------------------------- subscriptions

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def base_url():
    if BASE_URL:
        return BASE_URL
    root = request.host_url.rstrip("/")
    return root.replace("http://", "https://", 1) if "localhost" not in root and "127.0.0.1" not in root else root


def checkout_form(selected="month", name="", email="", error=""):
    opts = []
    for pid, p in PLANS.items():
        chk = " checked" if pid == selected else ""
        opts.append(
            f'<label class="opt"><input type="radio" name="plan" value="{pid}"{chk}>'
            f'<span class="o-name">باقة {p["name"]}<br><small style="color:var(--muted);font-weight:500">{days_label(p["days"])}</small></span>'
            f'<span class="o-price">{p["price"]} <small>ر.س</small></span></label>')
    err = f'<div class="alert" role="alert">{html.escape(error)}</div>' if error else ""
    sub = current_sub()
    already = (f'<div class="ok">عندك اشتراك فعّال لين {expiry_label(sub)}. إذا اشتريت باقة جديدة تنضاف مدتها على الباقي.</div>'
               if sub else "")
    off = "" if TAP_SECRET_KEY else '<div class="alert">الدفع غير مفعّل حالياً. جرّب بعد شوي.</div>'
    return f"""
<a class="back" href="/#plans">→ الرجوع</a>
<h1>اشترك في حمّلها</h1>
<p>تحميل بلا حد وبأعلى جودة من تيك توك وانستقرام وإكس وسناب.</p>
{already}{off}{err}
<form class="card" method="post" action="/checkout">
  <div class="choice">{''.join(opts)}</div>
  <label>الاسم<input type="text" name="name" required maxlength="60" autocomplete="given-name" value="{html.escape(name)}"></label>
  <label>البريد الإلكتروني <small>يوصلك عليه إيصال الدفع</small>
    <input class="ltr" type="email" name="email" required maxlength="120" autocomplete="email" inputmode="email" value="{html.escape(email)}"></label>
  <button class="btn btn-main" type="submit"{" disabled" if not TAP_SECRET_KEY else ""}>ادفع الحين</button>
  <p class="note">الدفع عن طريق Tap بمدى أو أبل باي أو البطاقة. الاشتراك ما يتجدد تلقائياً.
  بالدفع أنت توافق على <a href="/terms" style="text-decoration:underline">شروط الاستخدام</a>.</p>
</form>"""


@app.get("/plans")
def plans_page():
    sel = request.args.get("plan", "month")
    return page("الباقات", checkout_form(sel if sel in PLANS else "month"), robots="noindex")


def tap(method, path, body=None):
    req = urllib.request.Request(
        TAP_API + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": "Bearer " + TAP_SECRET_KEY, "Content-Type": "application/json",
                 "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.load(e)
        except Exception:
            return e.code, {}


@app.post("/checkout")
def checkout():
    plan = request.form.get("plan", "")
    name = (request.form.get("name") or "").strip()[:60]
    email = (request.form.get("email") or "").strip().lower()[:120]
    if plan not in PLANS:
        return page("الباقات", checkout_form(error="اختر باقة."), robots="noindex", status=400)
    if not name or not EMAIL_RE.match(email):
        return page("الباقات", checkout_form(plan, name, email, "اكتب اسمك وبريد إلكتروني صحيح."),
                    robots="noindex", status=400)
    if not TAP_SECRET_KEY:
        return page("الباقات", checkout_form(plan, name, email), robots="noindex", status=503)

    p = PLANS[plan]
    order_id = "ord_" + uuid.uuid4().hex[:20]
    store.create_order({"id": order_id, "email": email, "name": name, "plan": plan,
                        "amount": p["price"], "status": "pending"})
    root = base_url()
    status, res = tap("POST", "/charges/", {
        "amount": p["price"],
        "currency": "SAR",
        "customer_initiated": True,
        "threeDSecure": True,
        "save_card": False,
        "description": f"اشتراك حمّلها - باقة {p['name']}",
        "metadata": {"order": order_id, "plan": plan},
        "reference": {"transaction": order_id, "order": order_id},
        "receipt": {"email": True, "sms": False},
        "customer": {"first_name": name, "email": email},
        "source": {"id": "src_all"},
        "post": {"url": root + "/pay/webhook"},
        "redirect": {"url": root + "/pay/return"},
    })
    pay_url = (res.get("transaction") or {}).get("url")
    if status not in (200, 201) or not pay_url:
        app.logger.error("tap create charge failed: %s %s", status, res)
        store.mark_order(order_id, "failed")
        return page("الباقات", checkout_form(plan, name, email, "ما قدرنا نفتح صفحة الدفع. حاول مرة ثانية."),
                    robots="noindex", status=502)
    store.set_order_charge(order_id, res.get("id"))
    return redirect(pay_url, code=303)


def new_code():
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    raw = "".join(secrets.choice(alphabet) for _ in range(12))
    return f"HML-{raw[:4]}-{raw[4:8]}-{raw[8:]}"


def activate(charge_id):
    """Verify a charge with Tap and create the subscription. Safe to call more than once.
    Returns (sub, None) on success or (None, reason)."""
    if not charge_id or not re.match(r"^chg_[A-Za-z0-9]+$", charge_id):
        return None, "bad"
    existing = store.get_sub_by_charge(charge_id)
    if existing:
        return existing, None
    status, ch = tap("GET", "/charges/" + charge_id)
    if status != 200:
        app.logger.error("tap retrieve failed: %s %s", status, ch)
        return None, "error"
    if ch.get("status") != "CAPTURED":
        return None, (ch.get("status") or "unknown").lower()
    order_id = (ch.get("metadata") or {}).get("order") or (ch.get("reference") or {}).get("order")
    order = store.get_order(order_id) if order_id else None
    if not order:
        app.logger.error("charge %s has no matching order (%s)", charge_id, order_id)
        return None, "error"
    plan = PLANS.get(order["plan"])
    try:
        paid = float(ch.get("amount"))
    except (TypeError, ValueError):
        paid = -1
    if not plan or ch.get("currency") != "SAR" or abs(paid - float(plan["price"])) > 0.001:
        app.logger.error("charge %s amount/plan mismatch", charge_id)
        return None, "error"
    start = now_utc()
    last = store.latest_expiry_for_email(order["email"])
    if last and last > start:
        start = last
    sub = {"code": new_code(), "email": order["email"], "plan": order["plan"],
           "expires_at": start + timedelta(days=plan["days"]), "charge_id": charge_id}
    if not store.insert_sub(sub):
        return store.get_sub_by_charge(charge_id), None
    store.mark_order(order_id, "paid")
    return store.get_sub_by_charge(charge_id) or sub, None


def set_sub_cookie(resp, sub):
    resp.set_cookie(COOKIE, sub["code"], max_age=400 * 24 * 3600, httponly=True, samesite="Lax",
                    secure=request.is_secure or request.headers.get("X-Forwarded-Proto") == "https")
    return resp


@app.get("/pay/return")
def pay_return():
    charge_id = request.args.get("tap_id", "")
    try:
        sub, why = activate(charge_id)
    except Exception:
        app.logger.exception("activation failed")
        sub, why = None, "error"
    if not sub:
        if why in ("initiated", "in_progress", "unknown"):
            msg = "الدفع لسه ما اكتمل. إذا انخصم المبلغ، حدّث الصفحة بعد دقيقة."
        elif why == "error":
            msg = "صار خطأ أثناء تفعيل اشتراكك. إذا انخصم المبلغ، راسلنا على msharialkhaldi11@gmail.com ونفعّله لك."
        else:
            msg = "الدفع ما تم، وما انخصم منك شي. تقدر تحاول مرة ثانية."
        body = f"""<div class="big" aria-hidden="true">⚠️</div><h1>ما اكتمل الاشتراك</h1>
<div class="alert">{msg}</div>
<a class="btn btn-main" href="/plans">حاول مرة ثانية</a>"""
        return page("الدفع", body, robots="noindex")
    plan = PLANS.get(sub["plan"], {"name": ""})
    body = f"""<div class="big" aria-hidden="true">🎉</div>
<h1>اشتراكك فعّال</h1>
<div class="ok">باقة {plan["name"]}، وينتهي في {expiry_label(sub)}</div>
<div class="card">
  <p><b>كود اشتراكك:</b></p>
  <div class="code">{html.escape(sub["code"])}</div>
  <p class="note">اشتراكك مفعّل في هذا الجهاز. صوّر الكود أو احفظه، عشان تفعّل اشتراكك في جهاز ثاني أو لو مسحت بيانات المتصفح، من صفحة «استرجاع اشتراك».</p>
</div>
<a class="btn btn-main" href="/">ابدأ التحميل</a>"""
    return set_sub_cookie(page("اشتراكك فعّال", body, robots="noindex"), sub)


@app.post("/pay/webhook")
def pay_webhook():
    # Never trust the posted body: take the charge id and check it with Tap ourselves.
    data = request.get_json(silent=True) or {}
    charge_id = data.get("id", "")
    try:
        activate(charge_id)
    except Exception:
        app.logger.exception("webhook activation failed")
    return "", 200


def restore_body(error="", code=""):
    err = f'<div class="alert" role="alert">{html.escape(error)}</div>' if error else ""
    return f"""<a class="back" href="/">→ الرجوع</a>
<h1>استرجاع اشتراك</h1>
<p>اكتب كود الاشتراك اللي طلع لك بعد الدفع، ويتفعّل اشتراكك في هذا الجهاز.</p>
{err}
<form class="card" method="post" action="/restore">
  <label>كود الاشتراك<input class="ltr" type="text" name="code" required maxlength="40" placeholder="HML-XXXX-XXXX-XXXX"
    autocomplete="off" autocapitalize="characters" spellcheck="false" value="{html.escape(code)}"></label>
  <button class="btn btn-main" type="submit">فعّل</button>
  <p class="note">ضاع منك الكود؟ راسلنا على msharialkhaldi11@gmail.com من البريد اللي اشتركت فيه.</p>
</form>"""


@app.get("/restore")
def restore_page():
    return page("استرجاع اشتراك", restore_body(), robots="noindex")


_restore_hits = {}


@app.post("/restore")
def restore():
    # Light brute-force guard: 10 tries per visitor per hour (per server process).
    key, hour = client_key(), int(time.time() // 3600)
    n = _restore_hits.get((key, hour), 0)
    if n >= 10:
        return page("استرجاع اشتراك", restore_body("محاولات كثيرة. جرّب بعد ساعة."), robots="noindex", status=429)
    _restore_hits[(key, hour)] = n + 1
    if len(_restore_hits) > 5000:
        _restore_hits.clear()

    raw = re.sub(r"[^A-Z0-9]", "", (request.form.get("code") or "").upper())[:40]
    if raw.startswith("HML"):
        raw = raw[3:]
    code = f"HML-{raw[:4]}-{raw[4:8]}-{raw[8:]}" if len(raw) == 12 else ""
    sub = store.get_sub(code) if code else None
    if not sub:
        return page("استرجاع اشتراك", restore_body("الكود غير صحيح. تأكد منه وحاول مرة ثانية.", code),
                    robots="noindex", status=404)
    if parse_iso(sub["expires_at"]) <= now_utc():
        return page("استرجاع اشتراك", restore_body(f"هذا الاشتراك انتهى في {expiry_label(sub)}.", code),
                    robots="noindex", status=410)
    body = f"""<div class="big" aria-hidden="true">✅</div><h1>رجع اشتراكك</h1>
<div class="ok">اشتراكك مفعّل في هذا الجهاز لين {expiry_label(sub)}.</div>
<a class="btn btn-main" href="/">ابدأ التحميل</a>"""
    return set_sub_cookie(page("رجع اشتراكك", body, robots="noindex"), sub)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
