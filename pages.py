"""HTML for حمّلها. Kept apart from app.py so the logic stays readable."""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lalezar&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap">')

BASE_CSS = r"""
  :root {
    --bg:#F1F3F6; --card:#FFFFFF; --ink:#14172B; --muted:#4A5068; --line:#DDE1EA;
    --accent:#E8462A; --accent-soft:#FFD3C8; --soft:#EEF0F5; --ok:#17663A; --ok-bg:#E6F6EC;
    --display:'Lalezar','IBM Plex Sans Arabic',Tahoma,sans-serif;
    --body:'IBM Plex Sans Arabic',Tahoma,sans-serif;
  }
  * { box-sizing:border-box; }
  [hidden] { display:none !important; }
  html,body { margin:0; }
  body { font-family:var(--body); color:var(--ink); background:var(--bg); min-height:100vh;
         display:flex; flex-direction:column; -webkit-text-size-adjust:100%; }
  a { color:var(--ink); text-decoration:none; } a:hover { color:var(--accent); }
  button:focus-visible, a:focus-visible, summary:focus-visible, input:focus-visible { outline:3px solid var(--ink); outline-offset:3px; }
  .wrap { width:100%; max-width:1080px; margin:0 auto; }
  header { padding:20px max(20px, env(safe-area-inset-right)) 20px max(20px, env(safe-area-inset-left)); }
  header .wrap { display:flex; align-items:center; justify-content:space-between; gap:16px; flex-wrap:wrap; }
  .logo { display:flex; align-items:center; gap:10px; }
  .logo-mark { width:40px; height:40px; border-radius:12px; background:var(--accent); display:flex; align-items:center; justify-content:center; }
  .logo-text { font-family:var(--display); font-size:30px; line-height:1; }
  nav { display:flex; gap:20px; font-size:15px; font-weight:500; flex-wrap:wrap; }
  nav .pro-link { color:var(--accent); font-weight:700; }
  h1 { margin:0; font-family:var(--display); font-weight:400; font-size:clamp(38px,8.5vw,68px); line-height:1.15; text-wrap:balance; }
  h1 span { color:var(--accent); }
  h2 { margin:0; font-family:var(--display); font-weight:400; font-size:36px; text-align:center; }
  .btn { min-height:52px; border:0; border-radius:14px; font-family:inherit; font-size:16px; font-weight:700; cursor:pointer;
         display:inline-flex; align-items:center; justify-content:center; gap:8px; padding:0 20px; text-decoration:none; }
  .btn-soft { background:var(--soft); color:var(--ink); font-weight:600; flex:0 0 auto; }
  .btn-main { background:var(--accent); color:#fff; flex:1 1 auto; font-size:17px; padding:0 28px; }
  .btn-main:hover { color:#fff; filter:brightness(1.05); }
  .btn-dark { background:var(--ink); color:#fff; flex:1 1 200px; }
  .btn-dark:hover { color:#fff; }
  .btn-line { background:var(--card); color:var(--ink); border:2px solid var(--line); font-weight:600; flex:0 1 auto; }
  .btn:disabled { opacity:.7; cursor:wait; }
  footer { border-top:1px solid var(--line); padding:28px max(20px, env(safe-area-inset-right)) calc(28px + env(safe-area-inset-bottom)) max(20px, env(safe-area-inset-left)); }
  footer .wrap { display:flex; flex-wrap:wrap; justify-content:space-between; gap:12px; font-size:14px; color:var(--muted); }
  footer strong { color:var(--ink); direction:ltr; unicode-bidi:isolate; }
  footer .links a { color:var(--muted); text-decoration:underline; }
  .sr { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); }
  .plans { display:grid; grid-template-columns:repeat(auto-fit, minmax(230px, 1fr)); gap:16px; width:100%; }
  .plan { position:relative; background:var(--card); border:2px solid var(--line); border-radius:22px; padding:24px;
          display:flex; flex-direction:column; gap:12px; text-align:right; }
  .plan.best { border-color:var(--accent); box-shadow:0 12px 32px rgba(232,70,42,.14); }
  .plan .tag { position:absolute; top:-13px; inset-inline-start:20px; background:var(--accent); color:#fff;
               font-size:13px; font-weight:700; border-radius:999px; padding:3px 12px; }
  .plan .pname { font-size:18px; font-weight:700; }
  .plan .price { font-family:var(--display); font-size:46px; line-height:1; }
  .plan .price small { font-family:var(--body); font-size:16px; font-weight:600; color:var(--muted); }
  .plan .per { font-size:14px; color:var(--muted); }
  .plan ul { margin:0; padding:0; list-style:none; display:flex; flex-direction:column; gap:8px; font-size:15px; color:var(--muted); }
  .plan li::before { content:"✓"; color:var(--ok); font-weight:700; margin-inline-end:8px; }
  .plan .btn { width:100%; margin-top:auto; flex:0 0 auto; }
"""

HEADER = r"""
<header>
  <div class="wrap">
    <a class="logo" href="/">
      <div class="logo-mark" aria-hidden="true">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11"/><path d="M7 10l5 5 5-5"/><path d="M5 20h14"/></svg>
      </div>
      <span class="logo-text">حمّلها</span>
    </a>
    <nav>
      <a href="/#how">طريقة الاستخدام</a>
      <a href="/#faq">أسئلة شائعة</a>
      <a class="pro-link" href="/#plans">الباقات</a>
    </nav>
  </div>
</header>"""

FOOTER = r"""
<footer>
  <div class="wrap">
    <span>صُمّم بواسطة <strong>MSHARIDSN</strong></span>
    <span class="links"><a href="/restore">استرجاع اشتراك</a> · <a href="/privacy">سياسة الخصوصية</a> · <a href="/terms">شروط الاستخدام</a></span>
    <span>حمّل فقط مقاطعك أو المقاطع التي لديك إذن بها.</span>
  </div>
</footer>"""

# __PLANS__ is filled by app.py with plan cards.
INDEX = r"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>حمّلها — حمّل من تيك توك وانستقرام وإكس وسناب</title>
<meta name="description" content="حمّل مقاطع تيك توك وانستقرام وإكس وسناب شات بصيغة MP4 من جوالك، بدون إعلانات.">
<meta name="theme-color" content="#F1F3F6">
__FONTS__
<style>
__BASE_CSS__
  main { flex:1; display:flex; flex-direction:column; align-items:center; gap:72px;
         padding:24px max(20px, env(safe-area-inset-right)) 64px max(20px, env(safe-area-inset-left)); }
  .hero { width:100%; max-width:760px; display:flex; flex-direction:column; align-items:center; gap:24px; text-align:center; }
  .pill { background:var(--card); border:1px solid var(--line); border-radius:999px; padding:6px 14px; font-size:14px; font-weight:600; color:var(--muted); }
  .lead { margin:0; font-size:18px; line-height:1.8; color:var(--muted); max-width:560px; }
  .chips { display:flex; flex-wrap:wrap; justify-content:center; gap:8px; }
  .chip { display:inline-flex; align-items:center; gap:8px; background:var(--card); border:1px solid var(--line); border-radius:999px;
          padding:7px 14px 7px 12px; font-size:14px; font-weight:600; }
  .chip i { width:10px; height:10px; border-radius:50%; display:inline-block; }
  .chip.on { border-color:var(--ink); box-shadow:0 0 0 1px var(--ink); }
  form { width:100%; }
  .field { display:flex; flex-wrap:wrap; gap:8px; background:var(--card); border:2px solid var(--line); border-radius:20px; padding:8px; }
  .field:focus-within { border-color:var(--accent); box-shadow:0 0 0 3px var(--accent-soft); }
  .field input { flex:999 1 240px; min-width:0; border:0; background:transparent; font-family:inherit; font-size:17px;
                 padding:14px 12px; color:var(--ink); direction:ltr; text-align:left; outline:none; }
  .field input::placeholder { color:#8A90A6; }
  .actions { flex:1 1 auto; display:flex; gap:8px; }
  .spin { animation:spin .9s linear infinite; }
  @keyframes spin { to { transform:rotate(360deg); } }
  @media (prefers-reduced-motion: reduce) { .spin { animation:none; } }
  .status { width:100%; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px;
            background:var(--card); border:1px solid var(--line); border-radius:14px; padding:10px 14px; font-size:15px; text-align:right; }
  .status b { font-weight:700; }
  .status a { color:var(--accent); font-weight:700; }
  .status.pro { background:var(--ok-bg); border-color:#BFE6CD; color:var(--ok); }
  .meter { display:inline-flex; gap:4px; vertical-align:middle; margin-inline-start:6px; }
  .meter i { width:18px; height:6px; border-radius:3px; background:var(--accent); }
  .meter i.off { background:var(--line); }
  .alert { width:100%; display:flex; align-items:center; gap:10px; background:#FFF1EE; border:1px solid #F6B8AA; color:#A3260F;
           border-radius:14px; padding:14px 16px; font-size:15px; font-weight:500; text-align:right; }
  .result { width:100%; display:flex; flex-wrap:wrap; gap:20px; background:var(--card); border:1px solid var(--line);
            border-radius:24px; padding:16px; text-align:right; box-shadow:0 12px 32px rgba(20,23,43,.08); }
  .thumb { flex:0 0 132px; height:200px; max-width:100%; border-radius:16px; background:var(--ink); object-fit:cover; }
  .result-body { flex:999 1 220px; min-width:0; display:flex; flex-direction:column; gap:12px; justify-content:center; }
  .badges { display:flex; gap:8px; flex-wrap:wrap; }
  .ready { background:var(--ok-bg); color:var(--ok); font-size:13px; font-weight:700; border-radius:999px; padding:4px 12px; }
  .qual { background:var(--soft); color:var(--muted); font-size:13px; font-weight:700; border-radius:999px; padding:4px 12px; }
  .title { font-size:18px; font-weight:700; line-height:1.6; overflow-wrap:anywhere; }
  .author { font-size:15px; color:var(--muted); direction:ltr; text-align:right; }
  .row { display:flex; flex-wrap:wrap; gap:10px; margin-top:4px; }
  .paywall { width:100%; background:var(--ink); color:#fff; border-radius:24px; padding:24px; text-align:right;
             display:flex; flex-direction:column; gap:12px; }
  .paywall strong { font-family:var(--display); font-weight:400; font-size:30px; line-height:1.2; }
  .paywall p { margin:0; color:#C9CDE0; line-height:1.8; }
  .paywall .row .btn-line { background:transparent; color:#fff; border-color:#3A3F5C; }
  .sec { width:100%; max-width:1080px; display:flex; flex-direction:column; gap:28px; }
  .sec-sub { margin:-16px 0 0; text-align:center; color:var(--muted); font-size:16px; }
  .steps { display:grid; grid-template-columns:repeat(auto-fit, minmax(240px, 1fr)); gap:16px; }
  .step { background:var(--card); border-radius:20px; padding:24px; display:flex; flex-direction:column; gap:10px; }
  .step b { font-family:var(--display); font-weight:400; font-size:40px; line-height:1; color:var(--accent); }
  .step strong { font-size:18px; }
  .step p, details p { margin:0; font-size:15px; line-height:1.8; color:var(--muted); }
  .compare { width:100%; border-collapse:separate; border-spacing:0; background:var(--card); border-radius:20px; overflow:hidden; font-size:15px; }
  .compare th, .compare td { padding:14px 16px; text-align:right; border-bottom:1px solid var(--line); }
  .compare tr:last-child td { border-bottom:0; }
  .compare th { background:var(--soft); font-weight:700; }
  .compare td:not(:first-child), .compare th:not(:first-child) { text-align:center; }
  .compare .yes { color:var(--ok); font-weight:700; }
  .faq { width:100%; max-width:760px; display:flex; flex-direction:column; gap:12px; }
  .faq h2 { margin-bottom:12px; }
  details { background:var(--card); border-radius:16px; padding:18px 20px; }
  summary { cursor:pointer; font-size:17px; font-weight:700; }
  details p { margin-top:12px; }
</style>
</head>
<body>
__HEADER__

<main>
  <section class="hero">
    <span class="pill">بدون إعلانات · يعمل من الجوال · MP4</span>
    <h1>حمّل أي مقطع <span>بضغطة وحدة</span></h1>
    <p class="lead">انسخ رابط المقطع من تيك توك أو انستقرام أو إكس أو سناب، الصقه هنا، ويوصلك ملف MP4 جاهز تحفظه في جوالك.</p>

    <div class="chips" id="chips">
      <span class="chip" data-p="tiktok"><i style="background:#14172B"></i>تيك توك</span>
      <span class="chip" data-p="instagram"><i style="background:#D62976"></i>انستقرام</span>
      <span class="chip" data-p="x"><i style="background:#5B6275"></i>إكس</span>
      <span class="chip" data-p="snapchat"><i style="background:#F5C400"></i>سناب شات</span>
    </div>

    <form id="form" novalidate>
      <label for="url" class="sr">رابط المقطع</label>
      <div class="field">
        <input id="url" type="url" inputmode="url" autocomplete="off" placeholder="الصق الرابط هنا… https://">
        <div class="actions">
          <button type="button" class="btn btn-soft" id="paste">لصق</button>
          <button type="submit" class="btn btn-main" id="go">
            <svg id="spinner" class="spin" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" style="display:none" aria-hidden="true"><path d="M21 12a9 9 0 1 1-9-9"/></svg>
            <span id="goLabel">تحميل</span>
          </button>
        </div>
      </div>
    </form>

    <div class="status" id="status" hidden></div>

    <div class="alert" id="alert" role="alert" hidden>
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#A3260F" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5"/><path d="M12 16.5v.01"/></svg>
      <span id="alertText"></span>
    </div>

    <div class="paywall" id="paywall" hidden>
      <strong>خلصت تحميلاتك المجانية لليوم</strong>
      <p>اشترك وحمّل بلا حد وبأعلى جودة من كل المنصات. أو ارجع بكرة وتتجدد تحميلاتك المجانية.</p>
      <div class="row">
        <a class="btn btn-main" href="#plans">شوف الباقات</a>
        <a class="btn btn-line" href="/restore">عندي كود اشتراك</a>
      </div>
    </div>

    <div class="result" id="result" hidden>
      <img class="thumb" id="thumb" alt="" referrerpolicy="no-referrer" hidden>
      <div class="result-body">
        <div class="badges"><span class="ready">جاهز للتحميل</span><span class="qual" id="qual"></span></div>
        <div class="title" id="rTitle"></div>
        <div class="author" id="rAuthor"></div>
        <div class="row">
          <button type="button" class="btn btn-dark" id="save">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11"/><path d="M7 10l5 5 5-5"/><path d="M5 20h14"/></svg>
            <span id="saveLabel">حفظ الفيديو MP4</span>
          </button>
          <button type="button" class="btn btn-line" id="again">مقطع آخر</button>
          <a class="btn btn-line" id="openLink" target="_blank" rel="noopener" hidden>افتح الفيديو</a>
        </div>
      </div>
    </div>
  </section>

  <section class="sec" id="how">
    <h2>ثلاث خطوات وبس</h2>
    <div class="steps">
      <div class="step"><b>١</b><strong>انسخ الرابط</strong><p>في التطبيق اضغط «مشاركة» ثم «نسخ الرابط».</p></div>
      <div class="step"><b>٢</b><strong>الصقه هنا</strong><p>ضع الرابط في الخانة أعلى الصفحة واضغط «تحميل». الموقع يعرف المنصة لحاله.</p></div>
      <div class="step"><b>٣</b><strong>احفظ المقطع</strong><p>يتحمّل الملف بصيغة MP4 مباشرة في جوالك.</p></div>
    </div>
  </section>

  <section class="sec" id="plans">
    <h2>الباقات</h2>
    <p class="sec-sub">__FREE__ تحميلات مجانية كل يوم. اشترك وحمّل بلا حد وبأعلى جودة.</p>
    <div class="plans">__PLANS__</div>
    <table class="compare">
      <tr><th></th><th>مجاني</th><th>مشترك</th></tr>
      <tr><td>عدد التحميلات</td><td>__FREE__ باليوم</td><td class="yes">بلا حد</td></tr>
      <tr><td>الجودة</td><td>عادية</td><td class="yes">أعلى جودة متاحة</td></tr>
      <tr><td>تيك توك وانستقرام وإكس وسناب</td><td class="yes">✓</td><td class="yes">✓</td></tr>
      <tr><td>إعلانات</td><td>بدون</td><td class="yes">بدون</td></tr>
    </table>
  </section>

  <section class="faq" id="faq">
    <h2>أسئلة شائعة</h2>
    <details><summary>من وين أقدر أحمّل؟</summary><p>من تيك توك، وريلز ومنشورات انستقرام العامة، ومقاطع إكس (تويتر)، وسبوتلايت وقصص سناب شات العامة.</p></details>
    <details><summary>كيف يشتغل الاشتراك؟</summary><p>تختار الباقة وتدفع بمدى أو أبل باي أو البطاقة. بعد الدفع يتفعّل اشتراكك في جوالك على طول ويوصلك كود اشتراك. احتفظ بالكود عشان تفعّل اشتراكك في جهاز ثاني. الاشتراك ما يتجدد تلقائياً.</p></details>
    <details><summary>غيّرت جوالي أو مسحت بيانات المتصفح</summary><p>ادخل صفحة <a href="/restore">استرجاع اشتراك</a> واكتب الكود اللي وصلك بعد الدفع.</p></details>
    <details><summary>وين ينحفظ المقطع في الآيفون؟</summary><p>يطلع لك زر المشاركة، اختر «حفظ الفيديو». أو تلقاه في تطبيق «الملفات» داخل مجلد التنزيلات.</p></details>
    <details><summary>ليش ما تحمّل بعض المقاطع؟</summary><p>المقاطع الخاصة أو المحذوفة، والحسابات الخاصة، ما يمكن تحميلها. وأحياناً المنصة توقف التحميل مؤقتاً، جرّب بعد شوي.</p></details>
  </section>
</main>
__FOOTER__

<script>
const $ = (id) => document.getElementById(id);
const form = $('form'), urlIn = $('url'), go = $('go'), spinner = $('spinner'), goLabel = $('goLabel');
const alertBox = $('alert'), alertText = $('alertText'), result = $('result'), paywall = $('paywall'), statusBox = $('status');
let current = null;
let me = { subscribed: false, free_left: null, free_limit: null };

const PLATFORMS = [
  { id: 'tiktok',    name: 'تيك توك',  re: /^https?:\/\/([a-z0-9-]+\.)*tiktok\.com\//i },
  { id: 'instagram', name: 'انستقرام', re: /^https?:\/\/([a-z0-9-]+\.)*instagram\.com\//i },
  { id: 'x',         name: 'إكس',      re: /^https?:\/\/([a-z0-9-]+\.)*(twitter|x)\.com\//i },
  { id: 'snapchat',  name: 'سناب شات', re: /^https?:\/\/([a-z0-9-]+\.)*snapchat\.com\//i },
];
const detect = (u) => PLATFORMS.find(p => p.re.test(u)) || null;

function showError(msg) { alertText.textContent = msg; alertBox.hidden = false; result.hidden = true; }
function clearError() { alertBox.hidden = true; paywall.hidden = true; }
function busy(on, label) { go.disabled = on; spinner.style.display = on ? '' : 'none'; goLabel.textContent = on ? (label || 'جارٍ التحقق…') : 'تحميل'; }

function renderMe() {
  statusBox.hidden = false;
  if (me.subscribed) {
    statusBox.className = 'status pro';
    statusBox.innerHTML = '';
    const s = document.createElement('span');
    s.innerHTML = '<b>مشترك ✓</b> تحميل بلا حد وبأعلى جودة';
    const e = document.createElement('span'); e.textContent = 'ينتهي ' + me.expires_label;
    statusBox.append(s, e);
  } else {
    statusBox.className = 'status';
    const left = Math.max(0, me.free_left), lim = me.free_limit;
    let bars = ''; for (let i = 0; i < lim; i++) bars += '<i class="' + (i < left ? '' : 'off') + '"></i>';
    statusBox.innerHTML = '<span>باقي لك <b>' + left + ' من ' + lim + '</b> تحميلات مجانية اليوم<span class="meter" aria-hidden="true">' + bars + '</span></span><a href="#plans">حمّل بلا حد</a>';
  }
}
async function loadMe() { try { me = await (await fetch('/api/me')).json(); renderMe(); } catch (_) {} }
loadMe();

urlIn.addEventListener('input', () => {
  const p = detect(urlIn.value.trim());
  document.querySelectorAll('.chip').forEach(c => c.classList.toggle('on', !!p && c.dataset.p === p.id));
});

$('paste').onclick = async () => {
  try { urlIn.value = (await navigator.clipboard.readText()).trim(); urlIn.dispatchEvent(new Event('input')); } catch (e) { urlIn.focus(); }
};
$('again').onclick = () => { urlIn.value = ''; urlIn.dispatchEvent(new Event('input')); result.hidden = true; clearError(); current = null; urlIn.focus(); };

const TIKWM = 'https://www.tikwm.com';
const absUrl = (u) => (u && u.startsWith('/')) ? TIKWM + u : (u || '');
const postForm = (path, obj) => fetch(path, { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(obj) });

// TikTok: look the video up from the visitor's own connection first (cloud servers get blocked).
async function tiktokInBrowser(url) {
  const res = await postForm(TIKWM + '/api/', { url, hd: '1' });
  const j = await res.json();
  if (j.code !== 0 || !j.data) throw new Error(j.msg || 'no data');
  const d = j.data;
  if (d.images && d.images.length) { const e = new Error('هذا المنشور صور وليس فيديو، والموقع يحمّل الفيديوهات فقط.'); e.final = true; throw e; }
  const video = absUrl(me.subscribed ? (d.hdplay || d.play) : (d.play || d.hdplay));
  return { title: d.title || '', author: (d.author || {}).unique_id || '', thumbnail: absUrl(d.cover || d.origin_cover),
           video, id: String(d.id || 'video'), hd: !!(me.subscribed && d.hdplay) };
}

async function lookupOnServer(url) {
  const res = await postForm('/info', { url });
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || 'حدث خطأ، حاول مرة أخرى.');
  return data;
}

form.onsubmit = async (e) => {
  e.preventDefault();
  clearError();
  $('openLink').hidden = true;
  const url = urlIn.value.trim();
  if (!url) return showError('الصق رابط المقطع أولاً.');
  const p = detect(url);
  if (!p) return showError('الرابط لازم يكون من تيك توك أو انستقرام أو إكس أو سناب شات. انسخه من زر «مشاركة» في التطبيق.');
  busy(true);
  try {
    let data;
    if (p.id === 'tiktok') {
      try { data = await tiktokInBrowser(url); }
      catch (err) { if (err.final) throw err; data = await lookupOnServer(url); }
    } else {
      data = await lookupOnServer(url);
    }
    current = { url, platform: p, video: data.video || '', id: data.id || 'video' };
    $('rTitle').textContent = data.title || ('مقطع من ' + p.name);
    $('rAuthor').textContent = data.author ? '@' + data.author : '';
    $('qual').textContent = me.subscribed ? 'أعلى جودة' : 'جودة عادية';
    const t = $('thumb');
    if (data.thumbnail) { t.src = data.thumbnail; t.hidden = false; } else { t.hidden = true; }
    result.hidden = false;
  } catch (err) {
    showError(err.message);
  } finally {
    busy(false);
  }
};

async function claim() {
  const r = await postForm('/claim', {});
  const j = await r.json().catch(() => ({}));
  if (r.status === 402) { const e = new Error('limit'); e.limit = true; throw e; }
  if (!r.ok) throw new Error(j.error || 'حدث خطأ، حاول مرة أخرى.');
  if (typeof j.free_left === 'number') { me.free_left = j.free_left; renderMe(); }
  return j.token;
}

async function fetchVideoBlob(token) {
  if (current.video) {
    try { const r = await fetch(current.video); if (r.ok) return await r.blob(); } catch (_) {}
    try { const r = await fetch('/proxy?t=' + encodeURIComponent(token) + '&u=' + encodeURIComponent(current.video)); if (r.ok) return await r.blob(); } catch (_) {}
  }
  const r = await postForm('/download', { url: current.url, t: token });
  if (!r.ok) {
    let msg = 'تعذّر التحميل، حاول مرة أخرى.';
    try { msg = (await r.json()).error || msg; } catch (_) {}
    throw new Error(msg);
  }
  return await r.blob();
}

$('save').onclick = async () => {
  if (!current) return;
  const btn = $('save'), label = $('saveLabel');
  btn.disabled = true; label.textContent = 'جارٍ التحميل…';
  let token;
  try {
    token = await claim();
  } catch (err) {
    btn.disabled = false; label.textContent = 'حفظ الفيديو MP4';
    if (err.limit) { result.hidden = true; paywall.hidden = false; me.free_left = 0; renderMe(); paywall.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
    else showError(err.message);
    return;
  }
  try {
    const blob = await fetchVideoBlob(token);
    const name = 'hammilha_' + current.platform.id + '_' + current.id + '.mp4';
    const file = new File([blob], name, { type: 'video/mp4' });
    if (navigator.canShare && navigator.canShare({ files: [file] })) {
      try { await navigator.share({ files: [file] }); label.textContent = 'تم ✓'; return; } catch (_) {}
    }
    const a = document.createElement('a');
    a.href = URL.createObjectURL(file); a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 10000);
    label.textContent = 'تم التحميل ✓';
  } catch (err) {
    if (current.video) {
      const link = $('openLink'); link.href = current.video; link.hidden = false;
      showError('ما قدرنا نحفظه تلقائياً. اضغط «افتح الفيديو» ثم زر المشاركة ← «حفظ الفيديو».');
      result.hidden = false;
    } else {
      showError(err.message);
    }
    label.textContent = 'حفظ الفيديو MP4';
  } finally {
    btn.disabled = false;
    setTimeout(() => { label.textContent = 'حفظ الفيديو MP4'; }, 3000);
  }
};
</script>
</body>
</html>"""

# Simple page shell for plans/checkout, payment result, restore and legal pages.
SHELL = r"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>__TITLE__ — حمّلها</title>
<meta name="robots" content="__ROBOTS__">
__FONTS__
<style>
__BASE_CSS__
  main { flex:1; width:100%; max-width:760px; margin:0 auto; padding:16px 20px 64px; display:flex; flex-direction:column; gap:20px; }
  main.narrow { max-width:520px; }
  h1 { font-size:clamp(34px,7vw,48px); }
  .date { color:var(--muted); font-size:14px; margin:-8px 0 0; }
  main h2 { font-family:var(--body); font-weight:700; font-size:19px; text-align:right; margin:12px 0 -8px; }
  main p, main li { font-size:16px; line-height:1.9; color:#2E3350; margin:0; }
  main ul { padding-inline-start:22px; margin:0; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:22px; padding:22px; display:flex; flex-direction:column; gap:14px; }
  label { font-weight:700; font-size:15px; display:flex; flex-direction:column; gap:8px; }
  label small { font-weight:500; color:var(--muted); }
  input[type=text], input[type=email] { font-family:inherit; font-size:17px; border:2px solid var(--line); border-radius:14px; padding:13px 14px; color:var(--ink); background:#fff; }
  input:focus { border-color:var(--accent); outline:none; box-shadow:0 0 0 3px var(--accent-soft); }
  input.ltr { direction:ltr; text-align:left; }
  .choice { display:flex; flex-direction:column; gap:10px; }
  .opt { display:flex; flex-direction:row; align-items:center; gap:12px; border:2px solid var(--line); border-radius:16px; padding:14px 16px; cursor:pointer; background:#fff; font-weight:600; }
  .opt:has(input:checked) { border-color:var(--accent); box-shadow:0 0 0 3px var(--accent-soft); }
  .opt input { accent-color:var(--accent); width:20px; height:20px; margin:0; }
  .opt .o-name { flex:1; }
  .opt .o-price { font-family:var(--display); font-weight:400; font-size:24px; }
  .opt .o-price small { font-family:var(--body); font-size:14px; color:var(--muted); font-weight:600; }
  .note { font-size:14px; color:var(--muted); line-height:1.8; }
  .alert { background:#FFF1EE; border:1px solid #F6B8AA; color:#A3260F; border-radius:14px; padding:14px 16px; font-weight:500; }
  .ok { background:var(--ok-bg); border:1px solid #BFE6CD; color:var(--ok); border-radius:14px; padding:14px 16px; font-weight:600; }
  .code { font-family:ui-monospace,Menlo,monospace; direction:ltr; font-size:clamp(22px,6vw,30px); font-weight:700; letter-spacing:.06em;
          background:var(--soft); border:2px dashed var(--line); border-radius:16px; padding:16px; text-align:center; user-select:all; }
  .back { font-weight:600; color:var(--accent); }
  .big { font-size:52px; line-height:1; }
</style>
</head>
<body>
__HEADER__
<main class="__MAINCLASS__">
__BODY__
</main>
__FOOTER__
</body>
</html>"""


def shell(title, body, narrow=True, robots="index,follow"):
    return (SHELL.replace("__FONTS__", FONTS).replace("__BASE_CSS__", BASE_CSS)
            .replace("__HEADER__", HEADER).replace("__FOOTER__", FOOTER)
            .replace("__MAINCLASS__", "narrow" if narrow else "")
            .replace("__ROBOTS__", robots)
            .replace("__TITLE__", title).replace("__BODY__", body))


def index(plans_html, free_limit):
    return (INDEX.replace("__FONTS__", FONTS).replace("__BASE_CSS__", BASE_CSS)
            .replace("__HEADER__", HEADER).replace("__FOOTER__", FOOTER)
            .replace("__PLANS__", plans_html).replace("__FREE__", str(free_limit)))


PRIVACY_BODY = """
<h1>سياسة الخصوصية</h1>
<p class="date">آخر تحديث: ٢٠ ديسمبر ٢٠٢٦</p>
<p>هذه السياسة توضح ما يحدث لبياناتك عند استخدام موقع «حمّلها».</p>
<h2>ما نجمعه</h2>
<ul>
  <li>التحميل المجاني ما يحتاج تسجيل. نحسب عدد تحميلاتك اليومية برمز مشفّر مأخوذ من عنوان IP، ولا نحتفظ بالعنوان نفسه.</li>
  <li>عند الاشتراك نحفظ اسمك وبريدك والباقة وتاريخ انتهائها، عشان نفعّل اشتراكك ونخدمك لو احتجت مساعدة.</li>
  <li>بيانات البطاقة تُدخلها في صفحة الدفع الخاصة بشركة Tap، ولا تمر علينا ولا نحفظها.</li>
  <li>الرابط الذي تلصقه يُستخدم فقط لجلب المقطع، ولا نحتفظ به. والمقاطع لا تُخزَّن عندنا؛ تُمرَّر إليك مباشرة وتُحذف أي نسخة مؤقتة فور انتهاء التحميل.</li>
  <li>نحفظ في متصفحك ملف تعريف ارتباط (Cookie) واحد فيه كود اشتراكك، عشان يبقى اشتراكك مفعّل.</li>
  <li>خادم الاستضافة يسجّل بيانات تقنية عادية (مثل عنوان IP ونوع المتصفح ووقت الطلب) لأغراض التشغيل والأمان.</li>
</ul>
<h2>خدمات خارجية</h2>
<p>لجلب المقاطع يتصل متصفحك أو خادمنا بخوادم المنصة نفسها (تيك توك، انستقرام، إكس، سناب شات) وبخدمة tikwm.com لمقاطع تيك توك. الدفع يتم عبر Tap Payments، وبيانات الاشتراك محفوظة في Supabase. لكل منها سياساته الخاصة.</p>
<h2>الأطفال</h2>
<p>الموقع غير موجّه لمن هم دون ١٣ عاماً.</p>
<h2>التغييرات</h2>
<p>قد نحدّث هذه السياسة، وسيظهر تاريخ آخر تحديث أعلى الصفحة.</p>
"""

TERMS_BODY = """
<h1>شروط الاستخدام</h1>
<p class="date">آخر تحديث: ٢٠ ديسمبر ٢٠٢٦</p>
<p>باستخدامك موقع «حمّلها» فإنك توافق على هذه الشروط.</p>
<h2>الاستخدام المسموح</h2>
<ul>
  <li>الموقع أداة لحفظ المقاطع العامة من تيك توك وانستقرام وإكس وسناب شات للاستخدام الشخصي.</li>
  <li>أنت مسؤول عن التأكد من أن لديك الحق في تحميل المقطع واستخدامه، كأن يكون من مقاطعك أو لديك إذن صاحبه.</li>
  <li>يُمنع استخدام المقاطع المحمّلة بما ينتهك حقوق أصحابها، مثل إعادة نشرها على أنها لك أو استخدامها تجارياً دون إذن.</li>
</ul>
<h2>الاشتراكات</h2>
<ul>
  <li>الاشتراك يبدأ من لحظة الدفع ويستمر للمدة المكتوبة في الباقة، ولا يتجدد تلقائياً.</li>
  <li>الاشتراك يعطيك تحميلاً بلا حد وبأعلى جودة متاحة من المنصة. ما نضمن توفر كل مقطع، لأن المنصات قد تمنع التحميل أو تغيّر أنظمتها في أي وقت.</li>
  <li>كود الاشتراك شخصي. مشاركته مع الآخرين قد توقف اشتراكك.</li>
  <li>إذا ما قدرت تستخدم الخدمة بسبب عطل من جهتنا، تواصل معنا على msharialkhaldi11@gmail.com ونعوّضك بمدة إضافية أو نرجع لك المبلغ.</li>
</ul>
<h2>الملكية</h2>
<p>«حمّلها» غير تابع لتيك توك ولا انستقرام ولا إكس ولا سناب شات. حقوق المقاطع محفوظة لأصحابها.</p>
<h2>إخلاء المسؤولية</h2>
<p>الموقع مقدَّم «كما هو» دون ضمانات، وقد يتوقف أو يتغير في أي وقت. لا نتحمل مسؤولية أي استخدام للمقاطع المحمّلة.</p>
"""
