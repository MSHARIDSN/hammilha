"""HTML for حمّلها. Kept apart from app.py so the logic stays readable."""

APP_META = ('<link rel="manifest" href="/manifest.webmanifest">'
            '<meta name="theme-color" content="#1B1640">'
            '<link rel="icon" href="/static/icon.svg" type="image/svg+xml">'
            '<link rel="icon" href="/static/favicon-32.png" sizes="32x32" type="image/png">'
            '<link rel="apple-touch-icon" href="/static/apple-touch-icon.png">'
            '<meta name="apple-mobile-web-app-capable" content="yes">'
            '<meta name="mobile-web-app-capable" content="yes">'
            '<meta name="apple-mobile-web-app-title" content="حمّلها">'
            '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">')

FONTS = APP_META + ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap">')

BASE_CSS = r"""
  :root {
    --indigo:#1B1640; --indigo-2:#2A2360; --indigo-3:#3A3180; --haze:#CFCBEA;
    --paper:#F7F6FB; --card:#FFFFFF; --ink:#1B1640; --muted:#5B5878; --line:#E3E0F0; --tint:#EEEBFA;
    --accent:#FF4D2E; --accent-dk:#E23A1C; --sun:#FFC93C; --mint:#3BE0A6; --ok:#0E7A55; --ok-bg:#E3F8EF;
    --pc:var(--accent);
    --display:'IBM Plex Sans Arabic',Tahoma,sans-serif;
    --body:'IBM Plex Sans Arabic',Tahoma,sans-serif;
  }
  * { box-sizing:border-box; }
  [hidden] { display:none !important; }
  html,body { margin:0; }
  body { font-family:var(--body); color:var(--ink); background:var(--paper); min-height:100vh;
         display:flex; flex-direction:column; -webkit-text-size-adjust:100%; }
  a { color:inherit; text-decoration:none; }
  :focus-visible { outline:3px solid var(--sun); outline-offset:3px; }
  main :focus-visible { outline-color:var(--ink); }
  .wrap { width:100%; max-width:1080px; margin:0 auto; }
  header { background:var(--indigo); color:#fff;
           padding:18px max(20px, env(safe-area-inset-right)) 18px max(20px, env(safe-area-inset-left)); }
  header .wrap { display:flex; align-items:center; justify-content:space-between; gap:14px 20px; flex-wrap:wrap; }
  .logo { display:flex; align-items:center; gap:10px; color:#fff; }
  .logo-mark { width:46px; height:46px; display:block; }
  .logo-word { height:30px; width:auto; display:block; color:#fff; }
  nav { display:flex; gap:20px; font-size:15px; font-weight:500; flex-wrap:wrap; }
  nav a { color:var(--haze); } nav a:hover { color:#fff; }
  nav .pro-link { color:var(--sun); font-weight:700; }
  .install { display:inline-flex; align-items:center; gap:7px; background:rgba(255,255,255,.1); color:#fff; border:1px solid rgba(255,255,255,.2);
             border-radius:12px; padding:9px 14px; font:600 14px var(--body); cursor:pointer; }
  .install:hover { background:rgba(255,255,255,.16); }
  @media (display-mode: standalone) { .install { display:none !important; } }
  .tabbar { display:none; }
  @media (max-width: 760px) {
    .topnav { display:none; }
    header .wrap { flex-wrap:nowrap; }
    body { padding-bottom:calc(74px + env(safe-area-inset-bottom)); }
    .tabbar { display:flex; position:fixed; z-index:40; bottom:0; left:0; right:0; gap:4px;
              padding:8px 10px calc(8px + env(safe-area-inset-bottom)); background:rgba(27,22,64,.92);
              -webkit-backdrop-filter:blur(16px) saturate(1.4); backdrop-filter:blur(16px) saturate(1.4); border-top:1px solid rgba(255,255,255,.08); }
    .tabbar a { flex:1; display:flex; flex-direction:column; align-items:center; gap:3px; padding:6px 0 4px; border-radius:14px;
                color:var(--haze); font-size:12px; font-weight:600; }
    .tabbar svg { width:24px; height:24px; fill:none; stroke:currentColor; stroke-width:2.1; stroke-linecap:round; stroke-linejoin:round; }
    .tabbar a.on { color:#fff; background:rgba(255,255,255,.08); }
    .tabbar a.on svg { stroke:var(--sun); }
  }
  .sheet-bg { position:fixed; inset:0; z-index:60; background:rgba(14,11,36,.55); }
  .sheet { position:fixed; z-index:61; left:12px; right:12px; bottom:calc(12px + env(safe-area-inset-bottom)); max-width:460px; margin:0 auto;
           background:var(--card); color:var(--ink); border-radius:28px; padding:24px; display:flex; flex-direction:column; align-items:center; gap:12px;
           box-shadow:0 30px 60px -20px rgba(0,0,0,.6); text-align:right; }
  .sheet img { border-radius:16px; }
  .sheet strong { font-family:var(--display); font-weight:700; font-size:26px; }
  .sheet ol { align-self:stretch; margin:0; padding-inline-start:22px; display:flex; flex-direction:column; gap:8px; font-size:16px; line-height:1.7; color:var(--muted); }
  .sheet ol svg { vertical-align:-3px; color:var(--accent); }
  .sheet .btn { align-self:stretch; flex:0 0 auto; }
  h1 { margin:0; font-family:var(--display); font-weight:700; line-height:1.25; text-wrap:balance; }
  h2 { margin:0; font-family:var(--display); font-weight:700; font-size:clamp(28px,5vw,38px); line-height:1.3; }
  .btn { min-height:54px; border:0; border-radius:16px; font-family:inherit; font-size:16px; font-weight:700; cursor:pointer;
         display:inline-flex; align-items:center; justify-content:center; gap:8px; padding:0 22px; text-decoration:none;
         transition:transform .12s ease, background-color .15s ease; }
  .btn:active { transform:translateY(1px); }
  .btn-soft { background:var(--tint); color:var(--ink); font-weight:600; flex:0 0 auto; }
  .btn-main { background:var(--accent); color:#fff; flex:1 1 auto; font-size:17px; padding:0 28px; box-shadow:inset 0 -4px 0 rgba(0,0,0,.16); }
  .btn-main:hover { background:var(--accent-dk); }
  .btn-dark { background:var(--indigo); color:#fff; flex:1 1 200px; }
  .btn-dark:hover { background:var(--indigo-3); }
  .btn-line { background:var(--card); color:var(--ink); border:2px solid var(--line); font-weight:600; flex:0 1 auto; }
  .btn:disabled { opacity:.6; cursor:wait; }
  @media (prefers-reduced-motion: reduce) { .btn, .field, .chip { transition:none !important; } }
  footer { background:var(--indigo); color:var(--haze); margin-top:auto;
           padding:32px max(20px, env(safe-area-inset-right)) calc(32px + env(safe-area-inset-bottom)) max(20px, env(safe-area-inset-left)); }
  footer .wrap { display:flex; flex-wrap:wrap; justify-content:space-between; gap:14px; font-size:14px; line-height:1.8; }
  footer strong { color:#fff; direction:ltr; unicode-bidi:isolate; }
  footer .links a { color:#fff; text-decoration:underline; text-underline-offset:3px; }
  .sr { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); }
  .plans { display:grid; grid-template-columns:repeat(auto-fit, minmax(240px, 1fr)); gap:18px; width:100%; align-items:stretch; }
  .plan { position:relative; background:var(--card); border:2px solid var(--line); border-radius:24px; padding:26px 24px 24px;
          display:flex; flex-direction:column; gap:10px; text-align:right; }
  .plan.best { background:var(--indigo); border-color:var(--indigo); color:#fff; box-shadow:0 24px 48px -16px rgba(27,22,64,.55); }
  .plan .tag { position:absolute; top:-14px; inset-inline-start:22px; background:var(--sun); color:var(--indigo);
               font-size:13px; font-weight:700; border-radius:10px; padding:4px 12px; }
  .plan .pname { font-size:18px; font-weight:700; }
  .plan .price { font-family:var(--display); font-weight:700; font-size:54px; line-height:.95; margin-top:6px; }
  .plan .price small { font-family:var(--body); font-size:17px; font-weight:600; color:var(--muted); }
  .plan.best .price small, .plan.best .per, .plan.best li { color:var(--haze); }
  .plan .per { font-size:14px; color:var(--muted); line-height:1.6; }
  .plan .per b { color:inherit; font-weight:700; }
  .plan ul { margin:8px 0 6px; padding:0; list-style:none; display:flex; flex-direction:column; gap:9px; font-size:15px; color:var(--muted); }
  .plan li { display:flex; gap:10px; align-items:center; }
  .plan li::before { content:""; flex:0 0 18px; height:18px; border-radius:6px; background:var(--ok-bg)
      url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%230E7A55' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12l5 5 9-10'/%3E%3C/svg%3E") center/12px no-repeat; }
  .plan.best li::before { background-color:rgba(59,224,166,.16);
      background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%233BE0A6' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12l5 5 9-10'/%3E%3C/svg%3E"); }
  .plan .btn { width:100%; margin-top:auto; flex:0 0 auto; }
"""

HEADER = r"""
<header>
  <div class="wrap">
    <a class="logo" href="/" aria-label="حمّلها، الرئيسية">
      <img class="logo-mark" src="/static/mark.svg" alt="" width="46" height="46">
      <svg class="logo-word" viewBox="39 -762 2380 950" role="img" aria-label="حمّلها"><path fill="currentColor" d="M244 0C276 0 293 -17 293 -49V-189C208 -189 185 -198 185 -264V-756H45V-234C45 -69 145 0 244 0ZM294 -189C262 -189 245 -172 245 -140V0C280 0 314 -3 348 -8C376 108 444 182 567 182C690 182 772 106 771 0H772C803 0 820 -17 820 -48V-189C795 -189 735 -191 681 -195C708 -236 723 -281 723 -330C723 -429 659 -515 548 -515C391 -515 341 -343 334 -190C321 -189 308 -189 294 -189ZM536 -355C571 -355 604 -328 604 -298C604 -258 548 -220 443 -201C449 -283 478 -355 536 -355ZM556 -81C621 -57 658 -30 658 -11C658 11 613 22 578 22C533 22 493 4 469 -40C500 -51 529 -65 556 -81ZM820 -189C789 -189 772 -172 772 -141V0C807 0 855 -11 887 -46L906 -138C937 -42 1014 0 1091 0C1123 0 1140 -17 1140 -49V-189C1055 -189 1032 -198 1032 -264V-756H892V-234C892 -221 893 -208 894 -196C876 -191 854 -189 820 -189ZM1561 -698 1574 -615C1581 -572 1560 -571 1555 -571C1522 -571 1518 -606 1518 -667H1469C1469 -601 1444 -559 1410 -559C1392 -559 1378 -571 1378 -619V-656H1325V-613C1325 -557 1343 -507 1401 -507C1450 -507 1473 -544 1484 -581C1490 -557 1502 -519 1551 -519C1601 -519 1631 -559 1623 -619L1611 -705ZM1140 -189C1109 -189 1092 -172 1092 -141V0C1127 0 1183 -11 1221 -46L1244 -142C1270 -53 1344 0 1437 0C1484 0 1524 -14 1550 -29L1589 -140L1600 -116C1638 -28 1696 0 1755 0C1786 0 1803 -17 1803 -48V-189C1720 -189 1700 -215 1677 -269L1663 -302C1622 -399 1556 -450 1458 -450C1320 -450 1234 -348 1234 -216C1234 -210 1234 -204 1235 -199C1208 -191 1179 -189 1140 -189ZM1455 -165C1385 -165 1344 -184 1344 -222C1344 -262 1389 -290 1444 -290C1518 -290 1547 -238 1559 -211L1572 -181C1536 -172 1496 -165 1455 -165ZM1974 -325C2016 -325 2061 -296 2114 -264C2014 -213 1926 -189 1804 -189C1772 -189 1755 -172 1755 -140V0C2039 0 2073 -184 2320 -184H2413V-318H2370C2195 -318 2129 -490 1972 -490C1855 -490 1808 -394 1785 -332L1890 -271C1908 -295 1931 -325 1974 -325Z"/></svg>
    </a>
    <nav class="topnav">
      <a href="/#how">طريقة الاستخدام</a>
      <a href="/#faq">أسئلة شائعة</a>
      <a href="/account">حسابي</a>
      <a class="pro-link" href="/plans">الباقات</a>
    </nav>
    <button type="button" class="install" id="installBtn" hidden>
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M12 7v7M9 11l3 3 3-3"/></svg>
      ثبّت التطبيق
    </button>
  </div>
</header>"""

FOOTER = r"""
<footer>
  <div class="wrap">
    <span>صُمّم بواسطة <strong>MSHARIDSN</strong></span>
    <span class="links"><a href="/account">حسابي</a> · <a href="/privacy">سياسة الخصوصية</a> · <a href="/terms">شروط الاستخدام</a></span>
    <span>حمّل فقط محتواك أو المحتوى اللي عندك إذن فيه.</span>
  </div>
</footer>

<nav class="tabbar" aria-label="التنقل">
  <a href="/" data-tab="home">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg><span>تحميل</span></a>
  <a href="/plans" data-tab="plans">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/></svg><span>الباقات</span></a>
  <a href="/account" data-tab="account">
    <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20c1.4-3.6 4.2-5.3 7.5-5.3s6.1 1.7 7.5 5.3"/></svg><span>حسابي</span></a>
</nav>

<div class="sheet-bg" id="sheetBg" hidden></div>
<section class="sheet" id="iosSheet" role="dialog" aria-modal="true" aria-labelledby="sheetTitle" hidden>
  <img src="/static/icon-192.png" alt="" width="64" height="64">
  <strong id="sheetTitle">ثبّت «حمّلها» على جوالك</strong>
  <ol>
    <li>اضغط زر المشاركة <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5v10h14V11h-1"/></svg> تحت في سفاري.</li>
    <li>انزل واختر «إضافة إلى الشاشة الرئيسية».</li>
    <li>اضغط «إضافة»، ويطلع لك التطبيق بأيقونته.</li>
  </ol>
  <button type="button" class="btn btn-dark" id="sheetClose">تمام</button>
</section>

<script>
(function () {
  var p = location.pathname, tab = p === '/' ? 'home' : (p.indexOf('/plans') === 0 ? 'plans' : ((p === '/account' || p === '/restore') ? 'account' : ''));
  document.querySelectorAll('.tabbar a').forEach(function (a) { if (a.dataset.tab === tab) { a.classList.add('on'); a.setAttribute('aria-current', 'page'); } });
  var btn = document.getElementById('installBtn'), sheet = document.getElementById('iosSheet'), bg = document.getElementById('sheetBg'), dp = null;
  var standalone = matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  var ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  if (!standalone && ios) btn.hidden = false;
  addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); dp = e; if (!standalone) btn.hidden = false; });
  addEventListener('appinstalled', function () { btn.hidden = true; });
  function closeSheet() { sheet.hidden = true; bg.hidden = true; btn.focus(); }
  btn.onclick = function () {
    if (dp) { dp.prompt(); dp.userChoice.finally(function () { dp = null; btn.hidden = true; }); }
    else { sheet.hidden = false; bg.hidden = false; document.getElementById('sheetClose').focus(); }
  };
  document.getElementById('sheetClose').onclick = closeSheet; bg.onclick = closeSheet;
  addEventListener('keydown', function (e) { if (e.key === 'Escape' && !sheet.hidden) closeSheet(); });
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('/sw.js').catch(function () {});
})();
</script>"""

# __PLANS__ is filled by app.py with plan cards.
INDEX = r"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>حمّلها — حمّل الصور والفيديو من تيك توك وانستقرام وإكس وسناب</title>
<meta name="description" content="حمّل الصور والفيديو من تيك توك وانستقرام وإكس وسناب شات من جوالك، بدون إعلانات.">
__FONTS__
<style>
__BASE_CSS__
  .band { background:var(--indigo); color:#fff; border-radius:0 0 40px 40px;
          padding:28px max(20px, env(safe-area-inset-right)) 56px max(20px, env(safe-area-inset-left)); }
  .hero { width:100%; max-width:720px; margin:0 auto; display:flex; flex-direction:column; align-items:center; gap:22px; text-align:center; }
  .hero h1 { font-size:clamp(28px, calc((100vw - 44px) / 8.6), 64px); line-height:1; display:flex; flex-direction:column; align-items:center; gap:.12em; color:#fff; }
  .hero h1 svg { display:block; }
  .lead { margin:0; font-size:18px; line-height:1.85; color:var(--haze); max-width:540px; }
  .chips { display:flex; flex-wrap:wrap; justify-content:center; gap:8px; }
  .chip { --c:#fff; display:inline-flex; align-items:center; gap:8px; border-radius:12px; padding:8px 14px;
          background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.14); font-size:14px; font-weight:600; color:#fff;
          transition:background-color .2s ease, color .2s ease, border-color .2s ease; }
  .chip svg { width:16px; height:16px; fill:var(--c); flex:0 0 auto; transition:fill .2s ease; }
  .chip.on { background:var(--c); border-color:var(--c); color:var(--on, #fff); }
  .chip.on svg { fill:var(--on, #fff); }
  form { width:100%; }
  .field { display:flex; flex-wrap:wrap; gap:8px; background:var(--card); border-radius:24px; padding:8px;
           border:3px solid transparent; box-shadow:0 0 0 0 transparent, 0 20px 50px -12px rgba(0,0,0,.45);
           transition:border-color .2s ease, box-shadow .25s ease; }
  .field:focus-within { border-color:var(--sun); }
  .field.got { border-color:var(--pc); box-shadow:0 0 0 7px color-mix(in srgb, var(--pc) 30%, transparent), 0 20px 50px -12px rgba(0,0,0,.45); }
  .field input { flex:999 1 240px; min-width:0; border:0; background:transparent; font-family:inherit; font-size:17px;
                 padding:14px 12px; color:var(--ink); direction:ltr; text-align:left; outline:none; }
  .field input::placeholder { color:#8E8AA8; direction:rtl; }
  .actions { flex:1 1 auto; display:flex; gap:8px; }
  .spin { animation:spin .9s linear infinite; }
  @keyframes spin { to { transform:rotate(360deg); } }
  @media (prefers-reduced-motion: reduce) { .spin { animation:none; } }
  .status { width:100%; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:8px 14px;
            background:rgba(255,255,255,.07); border-radius:16px; padding:12px 16px; font-size:15px; text-align:right; color:#E9E7F7; }
  .status b { font-weight:700; color:#fff; }
  .status a { color:var(--sun); font-weight:700; }
  .status.pro { background:rgba(59,224,166,.12); }
  .status.pro b { color:var(--mint); }
  .meter { display:inline-flex; gap:4px; vertical-align:middle; margin-inline-start:8px; }
  .meter i { width:20px; height:7px; border-radius:4px; background:var(--sun); }
  .meter i.off { background:rgba(255,255,255,.16); }
  .alert { width:100%; display:flex; align-items:center; gap:10px; background:#FFE9E4; color:#9E2410;
           border-radius:16px; padding:14px 16px; font-size:15px; font-weight:600; text-align:right; }
  .result { width:100%; display:flex; flex-direction:column; gap:16px; background:var(--card); color:var(--ink);
            border-radius:28px; padding:16px; text-align:right; box-shadow:0 28px 60px -18px rgba(0,0,0,.55); }
  .result-head { display:flex; flex-wrap:wrap; gap:20px; }
  .grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(96px, 1fr)); gap:8px; }
  .tile { position:relative; aspect-ratio:1; border:0; padding:0; border-radius:14px; overflow:hidden; cursor:pointer;
          background:var(--indigo-2) center/cover no-repeat; }
  .tile img { width:100%; height:100%; object-fit:cover; display:block; }
  .tile .k { position:absolute; top:6px; inset-inline-end:6px; background:rgba(27,22,64,.82); color:#fff; font-size:11px; font-weight:700;
             border-radius:7px; padding:2px 7px; }
  .tile .s { position:absolute; bottom:6px; inset-inline-start:6px; width:30px; height:30px; border-radius:10px; background:var(--accent);
             display:flex; align-items:center; justify-content:center; box-shadow:0 2px 6px rgba(0,0,0,.3); }
  .tile.done .s { background:var(--ok); }
  .tile:disabled { cursor:wait; opacity:.75; }
  .thumb { flex:0 0 128px; width:128px; aspect-ratio:9/16; height:auto; max-width:100%; border-radius:18px; background:var(--indigo-2); object-fit:cover; }
  .result-body { flex:999 1 220px; min-width:0; display:flex; flex-direction:column; gap:12px; justify-content:center; }
  .badges { display:flex; gap:8px; flex-wrap:wrap; }
  .ready, .qual { font-size:13px; font-weight:700; border-radius:9px; padding:4px 10px; }
  .ready { background:var(--ok-bg); color:var(--ok); }
  .qual { background:var(--tint); color:var(--muted); }
  .title { font-size:18px; font-weight:700; line-height:1.6; overflow-wrap:anywhere; }
  .author { font-size:15px; color:var(--muted); direction:ltr; text-align:right; }
  .row { display:flex; flex-wrap:wrap; gap:10px; margin-top:4px; }
  .paywall { width:100%; background:var(--sun); color:var(--indigo); border-radius:28px; padding:26px 24px; text-align:right;
             display:flex; flex-direction:column; gap:10px; }
  .paywall strong { font-family:var(--display); font-weight:700; font-size:32px; line-height:1.2; }
  .paywall p { margin:0; line-height:1.8; font-weight:500; }
  .paywall .btn-main { background:var(--indigo); }
  .paywall .btn-line { background:transparent; border-color:rgba(27,22,64,.3); color:var(--indigo); }
  main { flex:1; display:flex; flex-direction:column; align-items:center; gap:80px;
         padding:72px max(20px, env(safe-area-inset-right)) 80px max(20px, env(safe-area-inset-left)); }
  .sec { width:100%; max-width:1080px; display:flex; flex-direction:column; gap:28px; }
  .sec h2 { text-align:center; }
  .sec-sub { margin:-14px auto 0; text-align:center; color:var(--muted); font-size:16px; line-height:1.8; max-width:480px; }
  .steps { display:grid; grid-template-columns:repeat(auto-fit, minmax(240px, 1fr)); gap:14px; counter-reset:s; }
  .step { display:flex; gap:16px; align-items:flex-start; background:var(--card); border:2px solid var(--line); border-radius:20px; padding:20px; }
  .step b { flex:0 0 52px; height:52px; border-radius:16px; display:flex; align-items:center; justify-content:center;
            font-family:var(--display); font-weight:700; font-size:30px; line-height:1; background:var(--indigo); color:var(--sun); }
  .step div { display:flex; flex-direction:column; gap:6px; }
  .step strong { font-size:18px; }
  .step p { margin:0; font-size:15px; line-height:1.8; color:var(--muted); }
  .compare { width:100%; border-collapse:separate; border-spacing:0; background:var(--card); border:2px solid var(--line); border-radius:20px; overflow:hidden; font-size:15px; }
  .compare th, .compare td { padding:15px 16px; text-align:right; border-bottom:1px solid var(--line); }
  .compare tr:last-child td { border-bottom:0; }
  .compare th { background:var(--tint); font-weight:700; }
  .compare th:last-child { background:var(--indigo); color:var(--sun); }
  .compare td:not(:first-child), .compare th:not(:first-child) { text-align:center; }
  .compare .yes { color:var(--ok); font-weight:700; }
  .faq { width:100%; max-width:720px; display:flex; flex-direction:column; gap:10px; }
  .faq h2 { margin-bottom:14px; text-align:center; }
  details { background:var(--card); border:2px solid var(--line); border-radius:18px; padding:0 20px; }
  details[open] { border-color:var(--indigo); }
  summary { cursor:pointer; font-size:17px; font-weight:700; padding:18px 0; list-style:none; display:flex; justify-content:space-between; align-items:center; gap:12px; }
  summary::-webkit-details-marker { display:none; }
  summary::after { content:"+"; font-family:var(--display); font-size:28px; line-height:1; color:var(--accent); transition:transform .2s ease; }
  details[open] summary::after { transform:rotate(45deg); }
  details p { margin:0 0 18px; font-size:15px; line-height:1.9; color:var(--muted); }
  details a { color:var(--accent); font-weight:700; }
</style>
</head>
<body>
__HEADER__

<div class="band">
  <section class="hero">
    <h1 class="h1-art" aria-label="حمّل الصور والمقاطع بضغطة وحدة"><svg viewBox="24 -809 8531 1182" aria-hidden="true" style="width:8.531em;height:1.182em"><path fill="currentColor" d="M48 -312C59 -314 72 -316 89 -319C116 -251 151 -193 193 -147C112 -97 39 -33 39 100C39 279 172 367 345 367C411 367 484 354 553 324L522 178C477 187 427 192 373 192C260 192 159 170 159 87C159 15 234 -31 307 -79C378 -18 457 0 565 0C602 0 614 -15 614 -45V-189H443C440 -189 438 -189 435 -189C510 -242 541 -300 541 -353C541 -464 404 -498 275 -498C195 -498 135 -485 30 -458ZM237 -291 216 -333C232 -333 248 -334 263 -334C345 -334 421 -325 421 -293C421 -266 367 -235 305 -212C279 -227 257 -251 237 -291ZM596 -189C577 -189 566 -178 566 -159V0H858C1111 0 1224 -92 1224 -264C1224 -430 1119 -500 998 -500C930 -500 866 -478 806 -430V-756H666V-261C653 -238 640 -215 628 -189ZM971 -335C1068 -335 1104 -285 1104 -254C1104 -216 1052 -189 874 -189H754C808 -283 872 -335 971 -335ZM1498 0C1530 0 1547 -17 1547 -49V-189C1462 -189 1439 -198 1439 -264V-756H1299V-234C1299 -69 1399 0 1498 0ZM2031 0C2064 0 2080 -16 2080 -49V-189C2034 -189 1992 -191 1953 -194C1985 -232 2009 -282 2009 -344C2009 -455 1932 -540 1799 -540C1647 -540 1570 -430 1570 -325C1570 -275 1588 -229 1618 -189C1593 -189 1569 -189 1548 -189C1516 -189 1499 -172 1499 -140V0C1537 0 1603 -4 1637 -15L1758 -75C1849 -26 1955 0 2031 0ZM1704 -620 1779 -696 1854 -620 1945 -712 1854 -803 1779 -728 1704 -803 1613 -712ZM1680 -312C1680 -351 1724 -375 1788 -375C1855 -375 1889 -349 1889 -311C1889 -269 1849 -240 1804 -219C1724 -241 1680 -274 1680 -312ZM2080 -189C2049 -189 2032 -172 2032 -141V0C2067 0 2123 -11 2161 -46L2184 -142C2210 -53 2284 0 2377 0C2424 0 2464 -14 2490 -29L2529 -140L2540 -116C2578 -28 2636 0 2695 0C2726 0 2743 -17 2743 -48V-189C2660 -189 2640 -215 2617 -269L2603 -302C2562 -399 2496 -450 2398 -450C2260 -450 2174 -348 2174 -216C2174 -210 2174 -204 2175 -199C2148 -191 2119 -189 2080 -189ZM2395 -165C2325 -165 2284 -184 2284 -222C2284 -262 2329 -290 2384 -290C2458 -290 2487 -238 2499 -211L2512 -181C2476 -172 2436 -165 2395 -165ZM2743 -189C2712 -189 2695 -172 2695 -141V0C2877 0 2929 -131 2929 -313V-756H2789V-239C2789 -203 2773 -189 2743 -189ZM3174 0V-756H3034V0ZM3329 240C3656 240 3726 9 3726 -166C3726 -372 3628 -497 3483 -497C3363 -497 3264 -411 3264 -254C3264 -112 3344 -47 3435 -47C3475 -47 3512 -60 3555 -89L3599 -205C3604 -188 3606 -168 3606 -147C3606 -39 3546 75 3315 75H3278V240ZM3470 -217C3423 -217 3374 -232 3374 -271C3374 -307 3417 -327 3458 -327C3510 -327 3568 -295 3593 -225C3562 -221 3521 -217 3470 -217ZM4065 -389C4096 -254 4117 -169 4117 -96C4117 11 4071 75 3932 75H3893V240H3963C4178 240 4248 88 4248 -95C4248 -200 4225 -307 4197 -423ZM4373 287C4629 287 4728 145 4758 0H4792C4824 0 4841 -17 4841 -49V-189H4766C4746 -353 4655 -450 4527 -450C4407 -450 4308 -364 4308 -206C4308 -65 4387 0 4473 0H4628C4594 69 4516 122 4359 122H4322V287ZM4418 -233C4418 -264 4461 -285 4503 -285C4553 -285 4608 -255 4635 -189H4512C4466 -189 4418 -200 4418 -233ZM5095 -238V-302H4955V-202C4920 -192 4885 -189 4841 -189C4810 -189 4793 -172 4793 -141V0C4828 0 4888 -11 4929 -46L4958 -158C4977 -45 5080 0 5211 0H5382C5478 0 5554 -13 5611 -39C5666 -16 5724 0 5777 0C5809 0 5826 -17 5826 -49V-189C5802 -189 5771 -191 5741 -194C5746 -216 5748 -239 5748 -264C5748 -430 5643 -500 5522 -500C5381 -500 5257 -404 5153 -191C5112 -194 5095 -205 5095 -238ZM5495 -335C5592 -335 5628 -285 5628 -254C5628 -216 5576 -189 5398 -189H5278C5332 -283 5396 -335 5495 -335ZM5826 -189C5795 -189 5778 -172 5778 -141V0C5960 0 6012 -131 6012 -313V-756H5872V-239C5872 -203 5856 -189 5826 -189ZM6257 0V-756H6117V0ZM6605 -317C6597 -290 6573 -213 6573 -130C6573 2 6633 174 6844 174C6941 174 7076 138 7137 -21C7165 -7 7196 0 7227 0C7259 0 7276 -17 7276 -49V-189C7191 -189 7168 -198 7168 -264V-756H7028V-129C7028 -31 6940 -7 6864 -7C6771 -7 6702 -43 6702 -161C6702 -208 6713 -262 6721 -298ZM7697 -698 7710 -615C7717 -572 7696 -571 7691 -571C7658 -571 7654 -606 7654 -667H7605C7605 -601 7580 -559 7546 -559C7528 -559 7514 -571 7514 -619V-656H7461V-613C7461 -557 7479 -507 7537 -507C7586 -507 7609 -544 7620 -581C7626 -557 7638 -519 7687 -519C7737 -519 7767 -559 7759 -619L7747 -705ZM7276 -189C7245 -189 7228 -172 7228 -141V0C7263 0 7319 -11 7357 -46L7380 -142C7406 -53 7480 0 7573 0C7620 0 7660 -14 7686 -29L7725 -140L7736 -116C7774 -28 7832 0 7891 0C7922 0 7939 -17 7939 -48V-189C7856 -189 7836 -215 7813 -269L7799 -302C7758 -399 7692 -450 7594 -450C7456 -450 7370 -348 7370 -216C7370 -210 7370 -204 7371 -199C7344 -191 7315 -189 7276 -189ZM7591 -165C7521 -165 7480 -184 7480 -222C7480 -262 7525 -290 7580 -290C7654 -290 7683 -238 7695 -211L7708 -181C7672 -172 7632 -165 7591 -165ZM8110 -325C8152 -325 8197 -296 8250 -264C8150 -213 8062 -189 7940 -189C7908 -189 7891 -172 7891 -140V0C8175 0 8209 -184 8456 -184H8549V-318H8506C8331 -318 8265 -490 8108 -490C7991 -490 7944 -394 7921 -332L8026 -271C8044 -295 8067 -325 8110 -325Z"/></svg><svg viewBox="24 -850 5664 1138" aria-hidden="true" style="width:5.664em;height:1.138em"><path fill="currentColor" d="M103 -511 90 -416C42 -319 30 -266 30 -209C30 -48 127 0 248 0C420 0 521 -97 521 -266C521 -427 409 -507 103 -511ZM183 -593 258 -669 333 -593 424 -685 333 -776 258 -701 183 -776 92 -685ZM401 -234C401 -196 360 -170 265 -170C193 -170 140 -185 140 -237C140 -261 152 -305 182 -346C391 -323 401 -252 401 -234ZM691 -272H571C571 -132 604 0 780 0C848 0 905 -20 951 -53L981 -163L992 -134C1030 -34 1080 0 1150 0C1182 0 1199 -17 1199 -49V-189C1138 -189 1120 -192 1101 -245L979 -589L842 -531L964 -208C919 -198 854 -189 801 -189C695 -189 691 -227 691 -272ZM1370 -325C1412 -325 1457 -296 1510 -264C1410 -213 1322 -189 1200 -189C1168 -189 1151 -172 1151 -140V0C1435 0 1469 -184 1716 -184H1809V-318H1766C1591 -318 1525 -490 1368 -490C1251 -490 1204 -394 1181 -332L1286 -271C1304 -295 1327 -325 1370 -325ZM1911 240C2238 240 2308 9 2308 -166C2308 -372 2210 -497 2065 -497C1945 -497 1846 -411 1846 -254C1846 -112 1926 -47 2017 -47C2057 -47 2094 -60 2137 -89L2181 -205C2186 -188 2188 -168 2188 -147C2188 -39 2128 75 1897 75H1860V240ZM2052 -217C2005 -217 1956 -232 1956 -271C1956 -307 1999 -327 2040 -327C2092 -327 2150 -295 2175 -225C2144 -221 2103 -217 2052 -217ZM3131 0C3162 0 3179 -17 3179 -48V-189C3113 -189 3069 -196 3069 -252V-581H2939V-504L2779 -441C2647 -389 2617 -292 2617 -220C2617 -108 2688 -31 2794 -31C2841 -31 2891 -46 2913 -59L2946 -158C2967 -57 3035 0 3131 0ZM2864 -661 2939 -737 3014 -661 3105 -753 3014 -844 2939 -769 2864 -844 2773 -753ZM2826 -316 2939 -352V-228C2939 -225 2939 -221 2939 -218C2899 -208 2856 -200 2819 -200C2771 -200 2731 -214 2731 -246C2731 -276 2765 -297 2826 -316ZM3161 -189C3142 -189 3131 -178 3131 -159V0H3423C3519 0 3595 -13 3653 -39C3708 -16 3766 0 3819 0C3851 0 3868 -17 3868 -49V-189C3844 -189 3813 -191 3782 -194C3787 -216 3789 -239 3789 -264C3789 -430 3684 -500 3563 -500C3495 -500 3431 -478 3371 -430V-756H3231V-261C3218 -238 3205 -215 3193 -189ZM3536 -335C3633 -335 3669 -285 3669 -254C3669 -216 3617 -189 3439 -189H3319C3373 -283 3437 -335 3536 -335ZM3891 -312C3902 -314 3915 -316 3932 -319C3951 -271 3974 -228 4001 -191C3957 -189 3911 -189 3868 -189L3820 -148V0C3904 0 3987 -10 4046 -38L4126 -102C4203 -22 4287 0 4408 0C4445 0 4457 -15 4457 -45V-189H4286C4283 -189 4281 -189 4278 -189C4353 -242 4384 -300 4384 -353C4384 -464 4247 -498 4118 -498C4038 -498 3978 -485 3873 -458ZM4158 -578 4263 -684 4158 -789 4053 -684ZM4080 -291 4059 -333C4075 -333 4091 -334 4106 -334C4188 -334 4264 -325 4264 -293C4264 -266 4210 -235 4148 -212C4122 -227 4100 -251 4080 -291ZM4711 -238V-302H4571V-202C4536 -192 4501 -189 4457 -189C4426 -189 4409 -172 4409 -141V0C4444 0 4504 -11 4545 -46L4574 -158C4593 -45 4696 0 4827 0H4998C5094 0 5170 -13 5227 -39C5282 -16 5340 0 5393 0C5425 0 5442 -17 5442 -49V-189C5418 -189 5387 -191 5357 -194C5362 -216 5364 -239 5364 -264C5364 -430 5259 -500 5138 -500C4997 -500 4873 -404 4769 -191C4728 -194 4711 -205 4711 -238ZM5111 -335C5208 -335 5244 -285 5244 -254C5244 -216 5192 -189 5014 -189H4894C4948 -283 5012 -335 5111 -335ZM4795 -440 4900 -546 4795 -651 4690 -546ZM5394 0C5579 0 5720 -104 5673 -354L5651 -468L5505 -440L5536 -268C5548 -200 5528 -189 5443 -189C5411 -189 5394 -172 5394 -140ZM5528 282 5633 176 5528 71 5423 176Z"/></svg></h1>
    <p class="lead">انسخ رابط المنشور من تيك توك أو انستقرام أو إكس أو سناب، الصقه هنا، وتحفظ الصور والفيديو في جوالك.</p>

    <div class="chips" id="chips">
      <span class="chip" data-p="tiktok" style="--c:#FE2C55"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="5"/></svg>تيك توك</span>
      <span class="chip" data-p="instagram" style="--c:#E1306C"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="5"/></svg>انستقرام</span>
      <span class="chip" data-p="x" style="--c:#FFFFFF;--on:#1B1640"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="5"/></svg>إكس</span>
      <span class="chip" data-p="snapchat" style="--c:#FFFC00;--on:#1B1640"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="5"/></svg>سناب شات</span>
    </div>

    <form id="form" novalidate>
      <label for="url" class="sr">رابط المنشور</label>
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
      <div class="result-head">
        <img class="thumb" id="thumb" alt="" referrerpolicy="no-referrer" hidden>
        <div class="result-body">
          <div class="badges"><span class="ready">جاهز للتحميل</span><span class="qual" id="kind"></span><span class="qual" id="qual"></span></div>
          <div class="title" id="rTitle"></div>
          <div class="author" id="rAuthor"></div>
          <div class="row">
            <button type="button" class="btn btn-dark" id="save">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11"/><path d="M7 10l5 5 5-5"/><path d="M5 20h14"/></svg>
              <span id="saveLabel">حفظ</span>
            </button>
            <button type="button" class="btn btn-line" id="again">رابط ثاني</button>
            <a class="btn btn-line" id="openLink" target="_blank" rel="noopener" hidden>افتح الملف</a>
          </div>
        </div>
      </div>
      <div class="grid" id="grid" hidden></div>
    </div>
  </section>
</div>

<main>

  <section class="sec" id="how">
    <h2>ثلاث خطوات وبس</h2>
    <div class="steps">
      <div class="step"><b>١</b><div><strong>انسخ الرابط</strong><p>في التطبيق اضغط «مشاركة» ثم «نسخ الرابط».</p></div></div>
      <div class="step"><b>٢</b><div><strong>الصقه هنا</strong><p>الصق الرابط في الخانة واضغط «تحميل». الموقع يعرف المنصة لحاله.</p></div></div>
      <div class="step"><b>٣</b><div><strong>احفظ المقطع</strong><p>اضغط «حفظ» وتنحفظ الصور والفيديو في جوالك. ولو المنشور فيه أكثر من وحدة، تختار اللي تبي أو تحفظها كلها.</p></div></div>
    </div>
  </section>

  <section class="sec" id="plans">
    <h2>الباقات</h2>
    <p class="sec-sub">__FREE__ تحميلات مجانية كل يوم. اشترك وحمّل بلا حد وبأعلى جودة.</p>
    <div class="plans">__PLANS__</div>
    <table class="compare">
      <tr><th></th><th>مجاني</th><th>مشترك</th></tr>
      <tr><td>عدد التحميلات</td><td>__FREE__ منشورات باليوم</td><td class="yes">بلا حد</td></tr>
      <tr><td>الجودة</td><td>عادية</td><td class="yes">أعلى جودة متاحة</td></tr>
      <tr><td>صور وفيديو من المنصات الأربع</td><td class="yes">✓</td><td class="yes">✓</td></tr>
      <tr><td>إعلانات</td><td>بدون</td><td class="yes">بدون</td></tr>
    </table>
  </section>

  <section class="faq" id="faq">
    <h2>أسئلة شائعة</h2>
    <details><summary>من وين أقدر أحمّل؟</summary><p>الصور والفيديو من تيك توك (ومنها منشورات الصور)، ومنشورات وريلز انستقرام العامة، وتغريدات إكس، وسبوتلايت وقصص سناب شات العامة.</p></details>
    <details><summary>كيف يشتغل الاشتراك؟</summary><p>تختار الباقة وتدفع بمدى أو أبل باي أو البطاقة. بعد الدفع يتفعّل اشتراكك في جوالك على طول ويوصلك كود اشتراك. احتفظ بالكود عشان تفعّل اشتراكك في جهاز ثاني. الاشتراك ما يتجدد تلقائياً.</p></details>
    <details><summary>غيّرت جوالي أو مسحت بيانات المتصفح</summary><p>ادخل صفحة <a href="/restore">استرجاع اشتراك</a> واكتب الكود اللي وصلك بعد الدفع.</p></details>
    <details><summary>وين تنحفظ الصور والمقاطع في الآيفون؟</summary><p>يطلع لك زر المشاركة، اختر «حفظ الصور» أو «حفظ الفيديو» وتروح للألبوم. أو تلقاها في تطبيق «الملفات» داخل مجلد التنزيلات.</p></details>
    <details><summary>ليش ما يتحمّل بعض المنشورات؟</summary><p>المنشورات الخاصة أو المحذوفة، والحسابات الخاصة، ما يمكن تحميلها. وأحياناً المنصة توقف التحميل مؤقتاً، جرّب بعد شوي.</p></details>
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
  let col = '';
  document.querySelectorAll('.chip').forEach(c => {
    const on = !!p && c.dataset.p === p.id; c.classList.toggle('on', on);
    if (on) col = getComputedStyle(c).getPropertyValue('--c').trim();
  });
  const field = document.querySelector('.field');
  field.classList.toggle('got', !!p);
  if (col) field.style.setProperty('--pc', col); else field.style.removeProperty('--pc');
});

$('paste').onclick = async () => {
  try { urlIn.value = (await navigator.clipboard.readText()).trim(); urlIn.dispatchEvent(new Event('input')); } catch (e) { urlIn.focus(); }
};
$('again').onclick = () => { urlIn.value = ''; urlIn.dispatchEvent(new Event('input')); result.hidden = true; clearError(); current = null; urlIn.focus(); };

const TIKWM = 'https://www.tikwm.com';
const absUrl = (u) => (u && u.startsWith('/')) ? TIKWM + u : (u || '');
const postForm = (path, obj) => fetch(path, { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(obj) });

// TikTok: look the post up from the visitor's own connection first (cloud servers get blocked).
async function tiktokInBrowser(url) {
  const res = await postForm(TIKWM + '/api/', { url, hd: '1' });
  const j = await res.json();
  if (j.code !== 0 || !j.data) throw new Error(j.msg || 'no data');
  const d = j.data, cover = absUrl(d.cover || d.origin_cover);
  let media;
  if (d.images && d.images.length) media = d.images.map(u => ({ type: 'image', url: absUrl(u), thumb: absUrl(u) }));
  else media = [{ type: 'video', url: absUrl(me.subscribed ? (d.hdplay || d.play) : (d.play || d.hdplay)), thumb: cover }];
  return { title: d.title || '', author: (d.author || {}).unique_id || '', thumbnail: cover || media[0].thumb, id: String(d.id || 'post'), media };
}

// X's embed service wants a small token made from the post id.
function xToken(url) {
  const m = url.match(/\/status(?:es)?\/(\d+)/);
  return m ? ((Number(m[1]) / 1e15) * Math.PI).toString(36).replace(/(0+|\.)/g, '') : '';
}

async function lookupOnServer(url, platform) {
  const body = { url };
  if (platform === 'x') body.xt = xToken(url);
  const res = await postForm('/info', body);
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || 'حدث خطأ، حاول مرة أخرى.');
  return data;
}

const SAVE_ICON = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11"/><path d="M7 10l5 5 5-5"/><path d="M5 20h14"/></svg>';
const DONE_ICON = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>';

function kindText(media) {
  const v = media.filter(m => m.type === 'video').length, i = media.length - v;
  if (media.length === 1) return v ? 'فيديو' : 'صورة';
  const parts = [];
  if (i) parts.push(i === 1 ? 'صورة' : (i === 2 ? 'صورتين' : i + ' صور'));
  if (v) parts.push(v === 1 ? 'فيديو' : (v === 2 ? 'فيديوين' : v + ' فيديو'));
  return parts.join(' و');
}
function saveText() {
  const m = current.media;
  if (m.length > 1) return 'حفظ الكل (' + m.length + ')';
  return m[0].type === 'video' ? 'حفظ الفيديو' : 'حفظ الصورة';
}

function renderResult(data, p, url) {
  current = { url, platform: p, id: data.id || 'post', media: data.media || [], token: null, tokenAt: 0 };
  $('rTitle').textContent = data.title || (current.media.length > 1 ? 'منشور من ' : 'من ') + p.name;
  $('rAuthor').textContent = data.author ? '@' + data.author : '';
  $('kind').textContent = kindText(current.media);
  const hasVideo = current.media.some(m => m.type === 'video');
  $('qual').hidden = !hasVideo;
  $('qual').textContent = me.subscribed ? 'أعلى جودة' : 'جودة عادية';
  const t = $('thumb'), thumb = data.thumbnail || (current.media[0] || {}).thumb;
  if (thumb && current.media.length < 2) { t.src = thumb; t.hidden = false; } else { t.hidden = true; }
  $('saveLabel').textContent = saveText();
  const grid = $('grid');
  grid.innerHTML = '';
  grid.hidden = current.media.length < 2;
  current.media.forEach((m, i) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'tile';
    b.setAttribute('aria-label', (m.type === 'video' ? 'حفظ الفيديو ' : 'حفظ الصورة ') + (i + 1));
    if (m.thumb) { const im = document.createElement('img'); im.src = m.thumb; im.alt = ''; im.referrerPolicy = 'no-referrer'; im.loading = 'lazy'; b.append(im); }
    if (m.type === 'video') { const k = document.createElement('span'); k.className = 'k'; k.textContent = 'فيديو'; b.append(k); }
    const sv = document.createElement('span'); sv.className = 's'; sv.innerHTML = SAVE_ICON; b.append(sv);
    b.onclick = () => saveItems([i], b);
    grid.append(b);
  });
  result.hidden = false;
}

form.onsubmit = async (e) => {
  e.preventDefault();
  clearError();
  $('openLink').hidden = true;
  const url = urlIn.value.trim();
  if (!url) return showError('الصق رابط المنشور أولاً.');
  const p = detect(url);
  if (!p) return showError('الرابط لازم يكون من تيك توك أو انستقرام أو إكس أو سناب شات. انسخه من زر «مشاركة» في التطبيق.');
  busy(true);
  try {
    let data;
    if (p.id === 'tiktok') {
      try { data = await tiktokInBrowser(url); }
      catch (err) { data = await lookupOnServer(url, p.id); }
    } else {
      data = await lookupOnServer(url, p.id);
    }
    if (!data.media || !data.media.length) throw new Error('ما لقينا صور أو فيديو في هذا الرابط.');
    renderResult(data, p, url);
  } catch (err) {
    showError(err.message);
  } finally {
    busy(false);
  }
};

// One claim covers every file in the post for 14 minutes.
async function claim() {
  if (current.token && Date.now() - current.tokenAt < 14 * 60 * 1000) return current.token;
  const r = await postForm('/claim', {});
  const j = await r.json().catch(() => ({}));
  if (r.status === 402) { const e = new Error('limit'); e.limit = true; throw e; }
  if (!r.ok) throw new Error(j.error || 'حدث خطأ، حاول مرة أخرى.');
  if (typeof j.free_left === 'number') { me.free_left = j.free_left; renderMe(); }
  current.token = j.token; current.tokenAt = Date.now();
  return j.token;
}

async function fetchBlob(item, i, token) {
  if (item.url) {
    try { const r = await fetch(item.url); if (r.ok) return await r.blob(); } catch (_) {}
    try { const r = await fetch('/proxy?t=' + encodeURIComponent(token) + '&u=' + encodeURIComponent(item.url)); if (r.ok) return await r.blob(); } catch (_) {}
    if (item.type === 'image') throw new Error('ما قدرنا نحمّل الصورة.');
  }
  const r = await postForm('/download', { url: current.url, t: token, i: String(i) });
  if (!r.ok) {
    let msg = 'تعذّر التحميل، حاول مرة أخرى.';
    try { msg = (await r.json()).error || msg; } catch (_) {}
    throw new Error(msg);
  }
  return await r.blob();
}

const EXT = { 'image/jpeg': 'jpg', 'image/jpg': 'jpg', 'image/png': 'png', 'image/webp': 'webp', 'image/heic': 'heic', 'image/gif': 'gif' };
function toFile(blob, item, i) {
  let type = blob.type || (item.type === 'video' ? 'video/mp4' : 'image/jpeg');
  if (item.type === 'video' && !type.startsWith('video/')) type = 'video/mp4';
  if (item.type === 'image' && !type.startsWith('image/')) type = 'image/jpeg';
  const ext = type.startsWith('video/') ? 'mp4' : (EXT[type] || 'jpg');
  const n = current.media.length > 1 ? '_' + (i + 1) : '';
  return new File([blob], 'hammilha_' + current.platform.id + '_' + current.id + n + '.' + ext, { type });
}

async function saveItems(indices, tile) {
  if (!current) return;
  const btn = $('save'), label = $('saveLabel');
  const tiles = indices.map(i => $('grid').children[i]).filter(Boolean);
  btn.disabled = true; tiles.forEach(t => t.disabled = true);
  label.textContent = 'جارٍ التحميل…';
  let token;
  try {
    token = await claim();
  } catch (err) {
    btn.disabled = false; tiles.forEach(t => t.disabled = false); label.textContent = saveText();
    if (err.limit) { result.hidden = true; paywall.hidden = false; me.free_left = 0; renderMe(); paywall.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
    else showError(err.message);
    return;
  }
  const files = [], failed = [];
  for (let k = 0; k < indices.length; k++) {
    const i = indices[k], item = current.media[i];
    if (indices.length > 1) label.textContent = 'جارٍ التحميل ' + (k + 1) + ' من ' + indices.length + '…';
    try { files.push(toFile(await fetchBlob(item, i, token), item, i)); }
    catch (err) { failed.push({ i, err }); }
  }
  try {
    if (files.length) {
      let shared = false;
      if (navigator.canShare && navigator.canShare({ files })) {
        try { await navigator.share({ files }); shared = true; } catch (e) { if (e && e.name === 'AbortError') shared = true; }
      }
      if (!shared) {
        for (const f of files) {
          const a = document.createElement('a');
          a.href = URL.createObjectURL(f); a.download = f.name;
          document.body.appendChild(a); a.click(); a.remove();
          setTimeout(() => URL.revokeObjectURL(a.href), 10000);
          await new Promise(r => setTimeout(r, 350));
        }
      }
      tiles.forEach((t, k) => { if (!failed.some(f => f.i === indices[k])) { t.classList.add('done'); t.querySelector('.s').innerHTML = DONE_ICON; } });
      label.textContent = 'تم ✓';
    }
    if (failed.length) {
      const first = current.media[failed[0].i];
      if (first.url) { const link = $('openLink'); link.href = first.url; link.hidden = false; }
      showError(files.length
        ? 'انحفظ ' + files.length + ' وما قدرنا نحفظ ' + failed.length + '. اضغط «افتح الملف» واحفظه من زر المشاركة.'
        : (first.url ? 'ما قدرنا نحفظه تلقائياً. اضغط «افتح الملف» ثم زر المشاركة واحفظه.' : failed[0].err.message));
      result.hidden = false;
    }
  } finally {
    btn.disabled = false; tiles.forEach(t => t.disabled = false);
    setTimeout(() => { label.textContent = saveText(); }, 3000);
  }
}

$('save').onclick = () => saveItems(current.media.map((_, i) => i));

// Opened from the share menu (Android) or with ?u=: fill the link and start right away.
(function () {
  const u = new URLSearchParams(location.search).get('u');
  if (u) { urlIn.value = u; urlIn.dispatchEvent(new Event('input')); history.replaceState(null, '', '/'); form.requestSubmit(); }
})();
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
  main { flex:1; width:100%; max-width:760px; margin:0 auto; padding:32px 20px 72px; display:flex; flex-direction:column; gap:20px; }
  main.narrow { max-width:520px; }
  h1 { font-size:clamp(34px,7vw,48px); }
  .date { color:var(--muted); font-size:14px; margin:-8px 0 0; }
  main h2 { font-family:var(--body); font-weight:700; font-size:19px; text-align:right; margin:12px 0 -8px; }
  main p, main li { font-size:16px; line-height:1.9; color:#2E3350; margin:0; }
  main ul { padding-inline-start:22px; margin:0; }
  .card { background:var(--card); border:2px solid var(--line); border-radius:24px; padding:22px; display:flex; flex-direction:column; gap:14px; }
  label { font-weight:700; font-size:15px; display:flex; flex-direction:column; gap:8px; }
  label small { font-weight:500; color:var(--muted); }
  input[type=text], input[type=email] { font-family:inherit; font-size:17px; border:2px solid var(--line); border-radius:14px; padding:13px 14px; color:var(--ink); background:#fff; }
  input:focus { border-color:var(--indigo); outline:none; box-shadow:0 0 0 4px var(--tint); }
  input.ltr { direction:ltr; text-align:left; }
  .choice { display:flex; flex-direction:column; gap:10px; }
  .opt { display:flex; flex-direction:row; align-items:center; gap:12px; border:2px solid var(--line); border-radius:16px; padding:14px 16px; cursor:pointer; background:#fff; font-weight:600; }
  .opt:has(input:checked) { border-color:var(--indigo); background:var(--tint); }
  .opt input { accent-color:var(--indigo); width:20px; height:20px; margin:0; }
  .opt .o-name { flex:1; }
  .opt .o-price { font-family:var(--display); font-weight:700; font-size:24px; }
  .opt .o-price small { font-family:var(--body); font-size:14px; color:var(--muted); font-weight:600; }
  .note { font-size:14px; color:var(--muted); line-height:1.8; }
  .alert { background:#FFF1EE; border:1px solid #F6B8AA; color:#A3260F; border-radius:14px; padding:14px 16px; font-weight:500; }
  .ok { background:var(--ok-bg); border:1px solid #BFE6CD; color:var(--ok); border-radius:14px; padding:14px 16px; font-weight:600; }
  .code { font-family:ui-monospace,Menlo,monospace; direction:ltr; font-size:clamp(22px,6vw,30px); font-weight:700; letter-spacing:.06em;
          background:var(--tint); border:2px dashed var(--indigo-3); color:var(--indigo); border-radius:16px; padding:16px; text-align:center; user-select:all; }
  .back { font-weight:600; color:var(--accent); align-self:flex-start; }
  .big { font-size:52px; line-height:1; }
  .acc-hero { background:var(--indigo); border-color:var(--indigo); color:#fff; gap:8px; }
  .acc-hero.pro { background:linear-gradient(160deg, var(--indigo) 0%, var(--indigo-3) 100%); }
  .acc-hero strong { font-family:var(--display); font-weight:700; font-size:34px; line-height:1.2; }
  .acc-hero p { color:var(--haze); }
  .acc-tag { align-self:flex-start; background:var(--sun); color:var(--indigo); font-weight:700; font-size:13px; border-radius:9px; padding:3px 10px; }
  .acc-hero.pro .acc-tag { background:var(--mint); }
  .links-card { padding:6px 22px; gap:0; }
  .links-card a { padding:15px 0; font-weight:600; border-bottom:1px solid var(--line); display:flex; justify-content:space-between; }
  .links-card a::after { content:"‹"; color:var(--muted); font-size:20px; line-height:1; }
  .links-card a:last-child { border-bottom:0; }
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
