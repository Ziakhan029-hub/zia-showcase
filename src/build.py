#!/usr/bin/env python3
# © 2026 Zia Khan (ziak6666@gmail.com). All rights reserved.
"""Builds index.html, professional/index.html, one page per course, and the 3D studio at the top of schools/index.html.
To add a subject:
  1. make professional/<id>/ with lesson/index.html, simulation/index.html, storyboard/01.jpg ...
     and cover.jpg, lesson.jpg, simulation.jpg (about 1280 px wide), plus studio-wide.webp and studio-tall.webp (pictures of its studio), og.jpg,
     and light copies named *-s.webp of lesson, simulation and storyboard/03; then make assets/studio/still/<id>-*.webp (pictures shown while the 3D loads)
  2. add it to COURSES below and run: python3 src/build.py
Studio plans: things standing on the floor are [x, z, turn, roll]; things that fly are [x, height, z, turn].
The rest of schools/index.html is edited by hand."""
import pathlib, re, json
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://ziakhan029-hub.github.io/zia-showcase/'

en = lambda w: [' ' if c == ' ' else 'l-' + c.lower() for c in w]
COURSES = [
  dict(id='tool-check', aim=1.35, r=.92, tone='#dc3522',
    subject=('Aviation maintenance', 'صيانة الطائرات'), title=('Tool check', 'فحص الأدوات'),
    line=('After every job, the technician checks that no tool is left inside the aircraft.', 'بعد كل عمل، يتأكد الفني من عدم بقاء أي أداة داخل الطائرة.'),
    method=('Count, search, close', 'عُدّ، ابحث، أغلق'), who=('Maintenance technicians and trainees', 'فنيو الصيانة والمتدربون'),
    lesson=('Three jobs in an engine bay: count the tray, search with a torch, then decide if the engine can close.', 'ثلاث مهام في محرك طائرة: عُدّ الأدوات، وابحث بالمصباح، ثم قرّر هل يُغلق المحرك.'),
    sim=('The same three jobs by hand in 3D. Tools have real weight, and an engine closed too early breaks.', 'المهام الثلاث نفسها باليد وبأبعاد ثلاثية. للأدوات وزن حقيقي، والمحرك الذي يُغلق مبكراً يتعطل.'),
    note=('Sample course. The aircraft, engine and people are fictional. It does not replace a company’s tool control procedure or the approved maintenance manual.', 'دورة نموذجية. الطائرة والمحرك والأشخاص خياليون، ولا تغني عن إجراءات الشركة لضبط الأدوات أو دليل الصيانة المعتمد.'),
    letters=dict(en=dict(wide=[dict(t=en('TOOL CHECK'), h=1.22, z=-.9, gap=.5)], tall=[dict(t=en('TOOL'), h=1.35, z=-1.9, x=-3.4), dict(t=en('CHECK'), h=1.42, z=1.35)]),
                 ar=dict(wide=[dict(t=['ar-tools', ' ', 'ar-check'], h=1.62, z=-.9, gap=.5)], tall=[dict(t=['ar-check'], h=1.5, z=-1.9, x=-3.4), dict(t=['ar-tools'], h=1.7, z=1.35)])),
    items=[('laptop', 1.15, 'lesson', 'lesson.jpg', [-3.5, 3.35, .3], [-1.85, 3.7, .3]), ('board', 1.0, 'storyboard', 'storyboard/03.jpg', [-.9, 3.3, -.05], [2.45, -1.9, -.25]), ('jet', 3.0, 'simulation', None, [6.35, -.4, 1.0], [1.65, 4.35, .85]),
           ('pump', 1.75, 'simulation', None, [-6.35, -.3, .5], None), ('ecu', 1.15, 'simulation', None, [-5.9, 1.9, .5], [-2.7, -.5, .3]), ('spanner', 1.35, 'lesson', None, [1.2, 1.55, 1.1], [-1.2, -.5, 1.3]), ('pliers', 1.15, 'lesson', None, [2.5, 1.6, .3], [.35, -.5, .6]),
           ('ratchet', 1.3, 'lesson', None, [1.75, 3.0, 1.25], [.2, 2.6, 1.3]), ('driver', 1.2, 'lesson', None, [3.75, 2.2, -.4], [1.5, -.5, .9]), ('mallet', 1.35, 'simulation', None, [5.1, 2.4, -.85], None), ('hex', .8, 'lesson', None, [3.2, 3.2, .5], None), ('radio', 1.05, 'simulation', None, [4.3, 3.5, -.5], [3.0, .1, -.3])]),
  dict(id='find-the-real-need', aim=1.25, r=.84, tone='#07834f',
    subject=('Sales', 'المبيعات'), title=('Find the real need', 'اكتشف الحاجة الحقيقية'),
    line=('The seller asks questions, finds what the customer really needs, and chooses the right product.', 'يسأل البائع العميل، ويكتشف ما يحتاجه فعلاً، ثم يختار المنتج المناسب.'),
    method=('Ask, listen, choose', 'اسأل، استمع، اختر'), who=('Shop sellers', 'البائعون في المتاجر'),
    lesson=('Three customers, two questions each, one product to recommend. The face shows if the choice was right.', 'ثلاثة عملاء، وسؤالان لكل منهم، ومنتج واحد توصي به. ووجه العميل يخبرك إن أصبت.'),
    sim=('Stand behind the counter in 3D. Customers walk in and speak, and you hand over the laptop that fits.', 'قف خلف طاولة البيع بأبعاد ثلاثية. يدخل العملاء ويتحدثون، وتقدّم لهم الحاسوب المناسب.'),
    note=('Sample course. The shop, customers and products are fictional.', 'دورة نموذجية. المتجر والعملاء والمنتجات خياليون.'),
    letters=dict(en=dict(wide=[dict(t=en('REAL NEED'), h=1.4, z=-.9, gap=.55)], tall=[dict(t=en('REAL'), h=1.35, z=-1.9, x=-3.4), dict(t=en('NEED'), h=1.6, z=1.35)]),
                 ar=dict(wide=[dict(t=['ar-real', ' ', 'ar-need'], h=1.2, z=-.9, gap=.5)], tall=[dict(t=['ar-need'], h=1.4, z=-1.9, x=-3.4), dict(t=['ar-real'], h=1.4, z=1.35)])),
    items=[('laptop', 1.15, 'lesson', 'lesson.jpg', [-3.3, 3.3, .3], [-1.85, 3.7, .3]), ('board', 1.0, 'storyboard', 'storyboard/03.jpg', [-.35, 3.3, -.05], [2.45, -1.9, -.25]), ('laptop', 1.15, 'simulation', 'simulation.jpg', [2.7, 3.2, -.3], [1.8, 3.9, -.3]),
           ('chair', 1.8, 'simulation', None, [-6.3, -.4, .7], None), ('phones', 1.9, 'simulation', None, [6.1, -.4, -.45], None), ('camera', 1.0, 'simulation', None, [5.1, 2.0, -.4], [-2.3, -.45, .3]), ('pos', 1.1, 'simulation', None, [4.7, 3.4, .5], [-.4, -.5, .9]), ('pos', 1.1, 'lesson', None, [-5.4, 2.4, -.4], [1.4, -.45, -.5])]),
  dict(id='first-day', aim=1.2, r=.92, tone='#6a35d9',
    subject=('Retail', 'تجارة التجزئة'), title=('First day at the store', 'اليوم الأول في المتجر'),
    line=('New staff learn to help a customer, keep the store safe and ask when they are not sure.', 'يتعلّم الموظف الجديد كيف يساعد العميل، ويحافظ على سلامة المتجر، ويسأل عندما لا يكون متأكداً.'),
    method=('Look, act, tell', 'لاحظ، تصرّف، أبلغ'), who=('New store staff', 'الموظفون الجدد في المتاجر'),
    lesson=('Three small jobs on day one: a customer with an allergy question, a blocked fire exit and old milk on the shelf.', 'ثلاث مهام في اليوم الأول: عميلة تسأل عن الحساسية، ومخرج طوارئ مسدود، وحليب انتهت صلاحيته على الرف.'),
    sim=('Walk through a 3D store and do four jobs by hand. Walk past the wet floor, and a trolley hits the cans.', 'تجوّل في متجر ثلاثي الأبعاد ونفّذ أربع مهام بيدك. إن تجاهلت الأرضية المبللة، تنزلق عربة وتصطدم بالعلب.'),
    note=('Sample course. The store, people and products are fictional. It does not replace a store’s own safety and food rules.', 'دورة نموذجية. المتجر والأشخاص والمنتجات خياليون، ولا تغني عن قواعد السلامة والغذاء الخاصة بالمتجر.'),
    letters=dict(en=dict(wide=[dict(t=en('FIRST DAY'), h=1.4, z=-.9, gap=.55)], tall=[dict(t=en('FIRST'), h=1.16, z=-1.9, x=-3.4), dict(t=en('DAY'), h=1.5, z=1.5, x=-3.25)]),
                 ar=dict(wide=[dict(t=['ar-first', ' ', 'ar-day'], h=1.75, z=-.9, gap=.5)], tall=[dict(t=['ar-day'], h=1.5, z=-1.9, x=-3.3), dict(t=['ar-first'], h=1.6, z=1.5, x=-3.0)])),
    items=[('laptop', 1.15, 'lesson', 'lesson.jpg', [-3.3, 3.3, .3], [-1.85, 3.7, .3]), ('board', 1.0, 'storyboard', 'storyboard/05.jpg', [-.35, 3.3, -.05], [2.45, -1.9, -.25]), ('laptop', 1.15, 'simulation', 'simulation.jpg', [2.7, 3.2, -.3], None),
           ('trolley', 2.0, 'simulation', None, [-6.15, .1, -.5], [1.75, 4.15, -.6]), ('wet', 1.75, 'simulation', None, [6.15, -.4, -.4], [2.5, 1.45, -.3]), ('ext', 1.3, 'simulation', None, [4.9, 1.75, -.5], [3.0, -.6, -.4]), ('milk', 1.0, 'lesson', None, [-5.35, 3.0, .4], [-2.8, -.75, .3]),
           ('cake', 1.15, 'lesson', None, [5.05, 3.35, .2], [1.45, -.75, .2]), ('carton', 1.1, 'lesson', None, [-1.55, 1.6, .35], [-1.55, -.8, .3]), ('can', .56, 'simulation', None, [.75, 1.7, .4], [-.4, -.75, .4]), ('can', .56, 'simulation', None, [1.35, 1.55, 1.3], [.35, -.55, 1.3]), ('can', .56, 'simulation', None, [1.15, 2.1, 2.2], None)]),
  dict(id='spot-the-hazard', aim=1.2, r=.92, tone='#007a96',
    subject=('Workplace safety', 'السلامة المهنية'), title=('Spot the hazard', 'لاحظ الخطر'),
    line=('Warehouse staff learn to see a danger before somebody gets hurt, and to do the right thing.', 'يتعلّم العاملون في المستودع أن يلاحظوا الخطر قبل أن يُصاب أحد، وأن يتصرّفوا بشكل صحيح.'),
    method=('Down, around, up', 'انظر للأسفل، ثم حولك، ثم للأعلى'), who=('Warehouse and store staff', 'العاملون في المستودعات والمتاجر'),
    lesson=('Three pictures of a warehouse, three dangers in each: on the floor, around you and over your head.', 'ثلاث صور لمستودع، وفي كل صورة ثلاثة أخطار: على الأرض، ومن حولك، وفوق رأسك.'),
    sim=('Stand in a 3D warehouse and look for yourself. Nobody says how many dangers are left, and a missed one happens.', 'قف في مستودع ثلاثي الأبعاد وابحث بنفسك. لن يخبرك أحد كم خطراً بقي، والخطر الذي تتركه يقع أمامك.'),
    note=('Sample course. The warehouse and people are fictional. It does not replace a company’s own risk assessment, forklift training or safety rules.', 'دورة نموذجية. المستودع والأشخاص خياليون، ولا تغني عن تقييم المخاطر أو تدريب الرافعات الشوكية أو قواعد السلامة في الشركة.'),
    letters=dict(en=dict(wide=[dict(t=en('HAZARD'), h=1.55, z=-.9)], tall=[dict(t=en('SPOT'), h=1.35, z=-1.9, x=-3.4), dict(t=en('HAZARD'), h=1.12, z=1.4)]),
                 ar=dict(wide=[dict(t=['ar-hazard', ' ', 'ar-spot'], h=1.45, z=-.9, gap=.5)], tall=[dict(t=['ar-spot'], h=1.3, z=-1.9, x=-3.3), dict(t=['ar-hazard'], h=1.6, z=1.5, x=-3.0)])),
    items=[('laptop', 1.15, 'lesson', 'lesson.jpg', [-3.0, 3.3, .3], [-1.85, 3.7, .3]), ('board', 1.0, 'storyboard', 'storyboard/06.jpg', [-.15, 3.3, -.05], [2.45, -1.9, -.25]), ('laptop', 1.15, 'simulation', 'simulation.jpg', [2.8, 3.2, -.3], None),
           ('forklift', 2.5, 'simulation', None, [-5.85, -.1, .75], [1.7, 4.0, -.75]), ('jack', 1.45, 'simulation', None, [-5.35, 3.0, .7], None), ('drum', 1.6, 'simulation', None, [5.9, -.5, -.3], None), ('cone', .95, 'simulation', None, [4.75, 1.5, .2], [2.85, -.6, .2]),
           ('cone', .95, 'simulation', None, [6.0, 1.75, .5], [-2.85, -.7, .4]), ('helmet', 1.2, 'lesson', None, [5.0, 3.4, -.55], [.1, -.65, -.4]), ('carton', 1.05, 'lesson', None, [-1.35, 1.6, .35], [-1.5, -.75, .3]), ('ext', 1.0, 'lesson', None, [1.1, 1.8, -.4], [1.5, -.65, -.4])]),
]

esc = lambda s: s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')
def T(p, tag='span', attr=''):
    return f'<{tag}{" " + attr if attr else ""} data-ar="{esc(p[1])}">{esc(p[0])}</{tag}>'
svg = lambda d, w=2: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" aria-hidden="true">{d}</svg>'
I_LESSON = svg('<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M10 8l4 2.5-4 2.5z"/>')
I_BOARD = svg('<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8v5H8zM8 16h8"/>')
I_SIM = svg('<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M3 7l9 5 9-5M12 12v10"/>')
PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 3.5l14 8.5-14 8.5z"/></svg>'
ARR = '<svg class="arr" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
EXT = svg('<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 01-1 1H5a1 1 0 01-1-1V7a1 1 0 011-1h5"/>', 2.5)
PARTS = [('lesson', ('Interactive lesson', 'درس تفاعلي'), I_LESSON), ('storyboard', ('Storyboard', 'ستوري بورد'), I_BOARD), ('simulation', ('Simulation', 'محاكاة'), I_SIM)]
pages = lambda c: sorted(p.name for p in (ROOT / 'professional' / c['id'] / 'storyboard').glob('*.jpg'))

school = (ROOT / 'schools/index.html').read_text()
reach = re.search(r'<div class="reach">.*?\n    </div>', school, re.S).group(0)
reach = reach.replace('<b data-i18n="whatsapp">WhatsApp</b>', T(('WhatsApp', 'واتساب'), 'b')).replace('<b data-i18n="email">Email</b>', T(('Email', 'البريد الإلكتروني'), 'b')).replace('<b data-i18n="linkedin">LinkedIn</b>', T(('LinkedIn', 'لينكدإن'), 'b'))
assert 'data-i18n' not in reach
LANG = '''<button id="lang-btn" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg><span id="lang-label" class="to-ar">العربية</span></button>'''

TIDY = svg('<path d="M4 12a8 8 0 108-8H7M10 1L7 4l3 3"/>', 2.4)
V = '5'   # raise after changing site.css, site.js or the studio, so returning visitors get the new files
EARLY = '''<script>(function (h, m, l) { try { l = new URLSearchParams(location.search).get('lang') || localStorage.getItem('lang'); } catch (e) {} if (l === 'ar') { h.lang = 'ar'; h.dir = 'rtl'; } function t() { h.classList.toggle('tall', m.matches); } t(); m.addEventListener('change', t); })(document.documentElement, matchMedia('(max-aspect-ratio: 41/50)'));</script>'''
# the ready-made picture shows at once; the 3D loads behind it and takes its place
STILL = '''(function (i, h) { window.showStill = function () { var s = i.dataset.src + (h.classList.contains('tall') ? 'tall' : 'wide') + (h.lang === 'ar' ? '-ar' : '') + '.webp'; if (i.getAttribute('src') !== s) i.src = s; }; showStill(); new MutationObserver(function () { if (!document.body.classList.contains('ready')) showStill(); }).observe(h, { attributes: true, attributeFilter: ['lang', 'class'] }); })(document.getElementById('still'), document.documentElement);'''
LOADER = '''(function (Q, d, i, on) {
  window.exports = {}; window.require = function () { return { performance: window.performance }; }; window.CANNON = window.exports;
  function flat() { if (!d.body.classList.contains('ready')) d.body.classList.add('flat'); }
  function go() {
    if (on) return; on = 1; d.body.classList.add('loading'); Q.get = {};
    var h = d.documentElement, L = Q.letters[h.lang] || Q.letters.en, t = h.classList.contains('tall') ? 'tall' : 'wide', k = [];
    L[t].forEach(function (r) { k = k.concat(r.t); }); Q.items.forEach(function (o) { if (!o.img) k.push(o.m); });
    k.forEach(function (m) { if (m !== ' ' && !Q.get[m]) { Q.get[m] = fetch(Q.up + 'assets/studio/m/' + m + '.bin'); Q.get[m].catch(function () {}); } });
    ['https://cdn.jsdelivr.net/npm/three@0.159.0/build/three.min.js', 'https://cdn.jsdelivr.net/npm/cannon-es@0.20.0/dist/cannon-es.cjs.js', Q.up + 'assets/studio/core.js?v=' + Q.v, Q.up + 'assets/studio/studio.js?v=' + Q.v].forEach(function (u) { var s = d.createElement('script'); s.async = false; s.src = u; s.onerror = flat; d.body.appendChild(s); });
    setTimeout(flat, 40000);
  }
  var c = navigator.connection || {};
  if (!window.DecompressionStream || c.saveData || /2g/.test(c.effectiveType)) { d.body.classList.add('flat'); return; }   // old browser or very slow line: the picture is enough
  if (i.complete) go(); else { i.addEventListener('load', go); i.addEventListener('error', go); setTimeout(go, 3000); }
})(window.STUDIO, document, document.getElementById('still'));'''
def scripts(up, plan):
    return f'<script>window.STUDIO = {json.dumps(dict(plan, up=up, v=V), ensure_ascii=False, separators=(",", ":"))};</script>\n<script>{LOADER}</script>'
def item(m, s, name, url, img, wide, tall, fly=False):
    if img: img = re.sub(r'\.jpg$', '-s.webp', img)   # light copy for the small 3D screens: cwebp -q 80 -resize 900 0
    d = dict(m=m, s=s, name=name, url=url, wide=wide, tall=tall)
    if img: d['img'] = img
    if fly: d['fly'] = 1
    return d
def go(href, p): return f'<a class="go3" href="{href}">{T(p)}{ARR}</a>'
def stage(still, label, say, gos, many=False, r=1):
    mid = f'''<div class="mid"><span id="wait" data-ar="يتم تحميل المشهد ثلاثي الأبعاد…">Loading the 3D…</span>{T(('Pick anything up', 'التقط أي شيء'), attr='id="hint"')}<button type="button" id="tidy" data-ar="رتّب">Tidy up</button><button type="button" id="snd" aria-pressed="true" data-ar="الصوت">Sound</button></div>'''
    return f'''<div id="stage">
  <div class="say">{say}</div>
  <div id="set" style="--r:{r}">
    <img id="still" alt="" fetchpriority="high" data-src="{still}">
    <script>{STILL}</script>
    <canvas id="cv" role="img" aria-label="{esc(label)}"></canvas>
    <a id="tag" hidden><span id="tagname"></span>{ARR}</a>
  </div>
  <div class="dock">{'<div class="gos many">' if many is True else '<div class="gos full">' if many else '<div class="gos">'}{''.join(gos)}</div>{mid}</div>
</div>'''

def head_bar(up, area):
    cur = lambda a: ' aria-current="page"' if a == area else ''
    if not area: return f'''<header><div class="wrap"><div class="head-end"><a href="#contact" class="to-contact" data-ar="تواصل معي">Contact</a>{LANG}</div></div></header>'''
    return f'''<header>
  <div class="wrap">
    <a class="logo" href="{up}">Zia Khan</a>
    <div class="head-end">
      <nav aria-label="Main"><a href="{up}schools/"{cur('schools')} data-ar="المدارس والجامعات">Schools and universities</a><a href="{up}professional/"{cur('pro')} data-ar="الدورات المهنية">Professional courses</a></nav>
      {LANG}
    </div>
  </div>
</header>'''

def page(path, up, title, desc, img, area, top, body, plan, look=''):
    html = f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<!-- © 2026 Zia Khan (ziak6666@gmail.com). All rights reserved. No copying, reuse or redistribution without written permission. -->
<meta name="author" content="Zia Khan">
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title[0])}</title>
<meta name="title-ar" content="{esc(title[1])}">
<meta name="description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title[0])}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}{img}">
<meta property="og:url" content="{SITE}{path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/site.css?v={V}">
{EARLY}
{HOME_REDIRECT if not area else ''}</head>
<body{' class="home"' if not area else ''}{f' style="{look}"' if look else ''}>

{head_bar(up, area)}

<main id="top">
{top}
{body}
</main>

<section class="contact" id="contact">
  <div class="wrap">
    {T(("Let's build learning people remember.", 'لنصنع معاً تعليماً لا يُنسى.'), 'h2')}
    {T(('Tap to message me directly.', 'اضغط لمراسلتي مباشرة.'), 'p')}
    {reach}
  </div>
</section>
<footer><div class="wrap">{T(('© 2026 Zia Khan. Built by hand with HTML, CSS and JavaScript.', '© 2026 Zia Khan. صُمّم وبُني يدوياً بـ HTML وCSS وJavaScript.'))} <a href="mailto:ziak6666@gmail.com">ziak6666@gmail.com</a> · {T(('All rights reserved.', 'جميع الحقوق محفوظة.'))}</div></footer>
<script src="{up}assets/site.js?v={V}"></script>
{scripts(up, plan)}
<!-- visitor stats: https://ziakhan.goatcounter.com (no cookies) -->
<script data-goatcounter="https://ziakhan.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body>
</html>
'''
    f = ROOT / path / 'index.html'; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(html); print(f.relative_to(ROOT), len(html))

# old links such as /zia-showcase/#sims still open the right place
HOME_REDIRECT = "<script>if (/^#(motion|voices|lessons|sims|apps|web|skills)$/.test(location.hash)) location.replace('schools/' + location.search + location.hash);</script>\n"

LAB = 'https://ziakhan029-hub.github.io/moosa-tv-circuit-lab/'
ENGINE, MECH, DRONE, POWER, CIRC = ('Engine Lab', 'مختبر المحرك'), ('Mechanics lab', 'مختبر الميكانيكا'), ('Drone Lab', 'مختبر الطائرات المسيّرة'), ('Electrical power lab', 'مختبر القوى الكهربائية'), ('Circuit Lab', 'مختبر الدوائر')
ENGINE_URL = 'https://ziakhan029-hub.github.io/engine-assembly-simulator/simulator/'
part = {k: t for k, t, _ in PARTS}
of = lambda c, k: (f"{c['title'][0]}: {part[k][0].lower()}", f"{c['title'][1]}: {part[k][1]}")
TOOL, NEED, FIRST, SPOT = COURSES

ZK = lambda: dict(en=dict(wide=[dict(t=en('ZIA KHAN'), h=1.5, z=-.9, gap=.6)], tall=[dict(t=en('ZIA'), h=1.5, z=-3.1, x=-3.35), dict(t=en('KHAN'), h=1.5, z=.95)]))
tc, rn = 'professional/tool-check/', 'professional/find-the-real-need/'
page('', '', ('Zia Khan, Learning Designer', 'Zia Khan | مصمم تعليمي'),
  'Zia Khan, learning designer: math lessons, videos and simulations for schools and universities, and professional courses with an interactive lesson, storyboard and simulation.', 'og.jpg', '',
  stage('assets/studio/still/home-', 'A 3D studio with letters that spell Zia Khan and objects from his projects. Everything can be picked up. All projects can also be reached with the two buttons.',
    T(('I design learning you can watch, touch and play.', 'أصمّم تعليماً تشاهده، وتلمسه، وتلعب به.'), 'h1'),
    [go('schools/', ('Schools and universities', 'المدارس والجامعات')), go('professional/', ('Professional courses', 'الدورات المهنية'))]), '',
  dict(tone=['#2468e8', '#ff9a0d'], split=-1.35, letters=ZK(), items=[
    item('v8', 1.95, ENGINE, ENGINE_URL, None, [-6.0, -.45, .62], [2.25, -2.75, .5]), item('robot', 1.5, MECH, LAB + '?mod=car', None, [-5.35, 2.0, -.35], [-2.9, -1.35, -.35]),
    item('drone', 1.8, DRONE, LAB + '?sec=el&drone=1', None, [-1.35, 2.75, -.6, .5], [.75, 1.8, -2.95, .5], True), item('bulb', 1.3, POWER, LAB + '?mod=ac', None, [-2.55, 1.6, .3, 1.62], [-1.35, -1.55, .3, 1.62]),
    item('mcu', 1.25, CIRC, LAB + '?sec=el&mod=circ', None, [-3.85, 2.6, .38], [.25, -1.5, .3]), item('transistor', 1.05, CIRC, LAB + '?sec=el&mod=circ', None, [-2.35, 3.05, .5, -1.5], [1.35, -1.35, .5, -1.5]), item('resistor', 1.2, CIRC, LAB + '?sec=el&mod=circ', None, [-3.95, 1.25, -.5], [.55, -2.55, -.4]),
    item('camera', .95, ('Animated explainers', 'شروحات متحركة'), 'schools/#motion', None, [-.75, 2.1, .35], [2.6, -1.3, -.3]), item('jet', 3.0, (TOOL['title'][0] + ': aviation course', TOOL['title'][1] + ': دورة صيانة الطائرات'), tc, None, [6.35, -.4, 1.0], [1.45, 4.3, .8]),
    item('laptop', 1, (NEED['title'][0] + ': sales course', NEED['title'][1] + ': دورة المبيعات'), rn, 'assets/studio/shop.jpg', [3.0, 2.45, -.25], [-1.85, 3.35, .3]), item('phones', 1.25, of(NEED, 'simulation'), rn + '#simulation', None, [.95, 2.1, -.35], [2.6, 2.4, -.35]),
    item('milk', .95, (FIRST['title'][0] + ': retail course', FIRST['title'][1] + ': دورة التجزئة'), 'professional/first-day/', None, [-.1, 3.7, -.3], [-.3, 2.35, .2]), item('mallet', 1.35, of(TOOL, 'simulation'), tc + '#simulation', None, [5.05, 2.35, -.85], [-1.9, 5.0, 1.0]), item('helmet', 1.0, (SPOT['title'][0] + ': safety course', SPOT['title'][1] + ': دورة السلامة'), 'professional/spot-the-hazard/', None, [1.55, 3.5, -.45], [1.1, 2.3, -.4])]))

def band(c, up, small=False):
    parts = ''.join(go(f"{up}{c['id']}/#{k}", t) for k, t, _ in PARTS) if not small else go(f"{up}{c['id']}/", ('Open this course', 'افتح الدورة'))
    kind = T(c['subject'], 'p', 'class="kind"') if not small else T((f"Next: {c['subject'][0]}", f"التالي: {c['subject'][1]}"), 'p', 'class="kind"')
    return f'''<section class="band{' small' if small else ''}" id="{c['id']}" style="--tone:{c['tone']};--wide:url(../professional/{c['id']}/studio-wide.webp);--tall:url(../professional/{c['id']}/studio-tall.webp)">
  <div class="wrap">
    <div>{kind}<h2><a href="{up}{c['id']}/">{T(c['title'])}</a></h2>{T(c['line'], 'p', 'class="line"')}</div>
    <div class="gos">{parts}</div>
  </div>
</section>'''
page('professional/', '../', ('Professional courses | Zia Khan', 'الدورات المهنية | Zia Khan'),
  'Workplace training by Zia Khan. Every subject has an interactive lesson, a storyboard with a Kirkpatrick plan, and a 3D simulation.', 'professional/og.jpg', 'pro',
  stage('../assets/studio/still/courses-', 'A 3D studio with letters that spell Courses, and objects from each course. Everything can be picked up.',
    T(('Every course is a set of three: a lesson, its storyboard and a simulation.', 'كل دورة من ثلاثة أجزاء: درس، وستوري بورد، ومحاكاة.'), 'h1'),
    [go(f"{c['id']}/", c['title']) for c in COURSES], 'full', r=.9), chr(10).join(band(c, '') for c in COURSES),
  dict(tone=['#ff9a0d', '#ff9a0d'], aimTall=1.2, letters=dict(en=dict(wide=[dict(t=en('COURSES'), h=1.5, z=-.9)], tall=[dict(t=en('COURSES'), h=1.04, z=.9)]), ar=dict(wide=[dict(t=['ar-courses'], h=2.3, z=-.9)], tall=[dict(t=['ar-courses'], h=1.9, z=.9)])), items=[
    item('jet', 3.0, TOOL['title'], 'tool-check/', None, [6.35, -.4, 1.0], [1.5, -1.7, .8]), item('trolley', 2.1, FIRST['title'], 'first-day/', None, [-6.2, -.35, -.5], [-2.1, -1.35, -.5]),
    item('laptop', 1.15, NEED['title'], 'find-the-real-need/', 'find-the-real-need/simulation.jpg', [-3.3, 3.2, .3], [-1.8, 3.2, .3]), item('board', 1.05, of(TOOL, 'storyboard'), 'tool-check/#storyboard', 'tool-check/storyboard/03.jpg', [2.7, 3.2, -.25], [1.8, 3.1, -.3]),
    item('helmet', 1.1, of(SPOT, 'lesson'), 'spot-the-hazard/#lesson', None, [-5.35, 2.5, .5], [2.1, 4.5, -.4]), item('camera', 1.0, of(NEED, 'lesson'), 'find-the-real-need/#lesson', None, [-1.1, 1.75, .3], [-1.0, 4.65, .3]), item('pos', 1.1, of(NEED, 'lesson'), 'find-the-real-need/#lesson', None, [-1.2, 3.6, .7], [.4, 4.6, .6]),
    item('forklift', 1.8, SPOT['title'], 'spot-the-hazard/', None, [.6, 2.3, .8], None), item('mallet', 1.35, of(TOOL, 'simulation'), 'tool-check/#simulation', None, [5.1, 2.3, -.85], None), item('milk', .95, of(FIRST, 'lesson'), 'first-day/#lesson', None, [4.45, 3.4, -.6], None)]), '--tone:#ff9a0d;--on:#101a33')

# schools/index.html: only the header, studio and scripts between the marks are generated
f = ROOT / 'schools/index.html'; h = f.read_text(); L2 = lambda k: ('Interactive lessons', 'دروس تفاعلية')
top = stage('../assets/studio/still/schools-', 'A 3D studio with letters that spell Schools, and objects from the lessons and labs. Everything can be picked up.',
  T(('I make math you can watch, touch and play.', 'أصنع دروس رياضيات تشاهدها، وتلمسها، وتلعب بها.'), 'h1'),
  [go('#motion', ('Explainer videos', 'شروحات متحركة')), go('#lessons', ('Interactive lessons', 'دروس تفاعلية')), go('#sims', ('Simulations', 'محاكاة')), go('#apps', ('Learning apps', 'تطبيقات تعليمية')), go('#web', ('Web design', 'تصميم مواقع'))], True)
plan = dict(tone=['#2468e8', '#2468e8'], aimTall=.75, letters=dict(en=dict(wide=[dict(t=en('SCHOOLS'), h=1.5, z=-.9)], tall=[dict(t=en('SCHOOLS'), h=1.05, z=.3)]), ar=dict(wide=[dict(t=['ar-schools'], h=2.1, z=-.9)], tall=[dict(t=['ar-schools'], h=1.75, z=.3)])), items=[
    item('v8', 1.95, ENGINE, ENGINE_URL, None, [-6.2, -.45, .62], [-2.0, -2.6, .62]), item('robot', 2.1, MECH, LAB + '?mod=car', None, [6.0, -.3, 2.6], [.7, -2.6, -.4]), item('drone', 1.8, DRONE, LAB + '?sec=el&drone=1', None, [-1.0, 2.75, -.6, .5], [2.55, 1.6, -2.8, .5], True),
    item('plane', 1.9, ('Explainer videos', 'شروحات متحركة'), '#motion', None, [3.4, 2.95, -.8, 2.5], [2.6, 1.4, -.75, 2.5], True), item('laptop', 1.2, ('Interactive lessons', 'دروس تفاعلية'), '#lessons', '../assets/studio/math.jpg', [.2, 3.2, 0], [-1.6, 3.0, .3]), item('bulb', 1.4, POWER, LAB + '?mod=ac', None, [-2.4, 1.9, .3, 1.62], [1.0, 2.0, .3, 1.62]),
    item('mcu', 1.35, CIRC, LAB + '?sec=el&mod=circ', None, [-4.4, 2.3, .38], [1.7, 3.2, .3]), item('transistor', 1.05, CIRC, LAB + '?sec=el&mod=circ', None, [-3.0, 3.5, .5, -1.5], [-1.9, 4.5, .5, -1.5]), item('resistor', 1.2, CIRC, LAB + '?sec=el&mod=circ', None, [2.6, 3.5, -.4], [2.4, 4.3, -.4]), item('camera', 1.05, ('Explainer videos', 'شروحات متحركة'), '#motion', None, [2.4, 1.9, -.35], [.6, 4.4, .2]), item('pliers', 1.1, ENGINE, ENGINE_URL, None, [4.7, 2.7, -.3], [2.9, 1.7, .6])])
SUB = '''  <div class="subnav"><div class="wrap"><a href="#motion" data-ar="الرسوم المتحركة">Videos</a><a href="#lessons" data-ar="الدروس">Lessons</a><a href="#sims" data-ar="المحاكاة">Simulations</a><a href="#apps" data-ar="التطبيقات">Apps</a><a href="#web" data-ar="المواقع">Web</a></div></div>
</header>'''
def put(name, text):
    global h; a, b = f'<!-- {name} -->', f'<!-- /{name} -->'; i, j = h.index(a) + len(a), h.index(b); h = h[:i] + '\n' + text + '\n' + h[j:]
h = re.sub(r'assets/site\.css[^"]*">\n(<script>.*?</script>\n)?', lambda m: f'assets/site.css?v={V}">\n{EARLY}\n', h, count=1); put('studio-head', head_bar('../', 'schools').replace('</header>', SUB)); put('studio', top); put('studio-scripts', scripts('../', plan)); f.write_text(h); print('schools/index.html', len(h))

for i, c in enumerate(COURSES):
    ps = pages(c); n = len(ps); nx = COURSES[(i + 1) % len(COURSES)]
    desc = {'lesson': ('Learn it', 'تعلّم'), 'storyboard': ('See the plan', 'اطّلع على الخطة'), 'simulation': ('Practice it', 'تدرّب')}
    tabs = ''.join(f'<button class="tab" role="tab" id="t-{k}" aria-controls="{k}-pane" aria-selected="{str(k == "lesson").lower()}" data-k="{k}">{ic}<div>{T(t, "b")}{T(desc[k])}</div></button>' for k, t, ic in PARTS)
    def live(k, text, go):
        return f'''      <div class="pane" id="{k}-pane" role="tabpanel" aria-labelledby="t-{k}"{'' if k == 'lesson' else ' hidden'}>
        <div class="pane-head">{T(text, 'p')}<a class="btn go" href="{k}/" target="_blank" rel="noopener" data-goatcounter-click="start-{c['id']}-{k}">{PLAY}{T(go)}</a></div>
        <div class="screen" data-live="{k}/"><img src="{k}.jpg" width="1280" height="800" alt=""{'' if k == 'lesson' else ' loading="lazy"'}><a class="start" href="{k}/" target="_blank" rel="noopener" data-goatcounter-click="start-{c['id']}-{k}" aria-label="{go[0]}"><i>{PLAY}</i></a></div>
        <div class="under"><a class="open-link" href="{k}/" target="_blank" rel="noopener">{EXT}{T(('Open full screen', 'افتح بملء الشاشة'))}</a>{T(('In English', 'باللغة الإنجليزية'))}</div>
      </div>'''
    thumbs = ''.join(f'<button aria-label="Page {j + 1}" data-p="{j}"><img src="storyboard/{p}" width="1287" height="910" alt="" loading="lazy"></button>' for j, p in enumerate(ps))
    board = f'''      <div class="pane" id="storyboard-pane" role="tabpanel" aria-labelledby="t-storyboard" hidden>
        {T(('Every screen, what the learner does and what they see next, plus the Kirkpatrick plan and a checklist for the workplace.', 'كل شاشة، وما يفعله المتعلّم وما يراه بعدها، مع خطة كيركباتريك وقائمة تحقق لمكان العمل.'), 'p')}
        <div class="book" data-pages="{n}"><a href="storyboard/{ps[0]}" target="_blank" rel="noopener" title="Open this page larger"><img id="sb" src="storyboard/{ps[0]}" width="1287" height="910" alt="Storyboard page 1" loading="lazy"></a></div>
        <div class="pager" dir="ltr"><button class="car-btn" id="sb-prev" aria-label="Previous page">{svg('<path d="M15 5l-7 7 7 7"/>', 2.5)}</button><span id="sb-n" aria-live="polite">1 / {n}</span><button class="car-btn" id="sb-next" aria-label="Next page">{svg('<path d="M9 5l7 7-7 7"/>', 2.5)}</button></div>
        <div class="thumbs" dir="ltr">{thumbs}</div>
      </div>'''
    fact = lambda a, b: f'<div>{T(a, "dt")}{T(b, "dd")}</div>'
    top = stage(f"../../assets/studio/still/{c['id']}-", f"A 3D studio with letters that spell {c['title'][0]} and objects from the course. Everything can be picked up.",
      f'''<p><a href="../" data-ar="الدورات المهنية">Professional courses</a>{T((f" / {c['subject'][0]}", f" / {c['subject'][1]}"))}</p>{T(c['line'], 'h1')}''', [go('#' + k, t) for k, t, _ in PARTS], r=c['r'])
    items = [item(m, sz, of(c, k), '#' + k, img, w, tl) for m, sz, k, img, w, tl in c['items']]
    page(f"professional/{c['id']}/", '../../', (f"{c['title'][0]}: {c['subject'][0]} course | Zia Khan", f"{c['title'][1]} | Zia Khan"), c['line'][0], f"professional/{c['id']}/og.jpg", 'pro', top, f'''  <section class="work">
    <div class="wrap">
      {T(c['title'], 'h2')}
      <div class="trio" role="tablist" aria-label="Course parts">{tabs}</div>
{live('lesson', c['lesson'], ('Start the lesson', 'ابدأ الدرس'))}
{board}
{live('simulation', c['sim'], ('Start the simulation', 'ابدأ المحاكاة'))}
      <dl class="facts" style="margin:clamp(36px,4vw,56px) 0 0">{fact(('Method', 'الطريقة'), c['method'])}{fact(('For', 'الفئة المستهدفة'), c['who'])}{fact(('Format', 'الصيغة'), ('HTML5, with a SCORM 1.2 package for an LMS', 'HTML5، مع حزمة SCORM 1.2 لأنظمة التعلّم'))}</dl>
      {T(c['note'], 'p', 'class="note"')}
    </div>
  </section>
{band(nx, '../', True)}''', dict(tone=[c['tone']] * 2, aimTall=c['aim'], letters=c['letters'], items=items), f"--tone:{c['tone']}")
