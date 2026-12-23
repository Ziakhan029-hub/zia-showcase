#!/usr/bin/env python3
# © 2026 Zia Khan (ziak6666@gmail.com). All rights reserved.
"""Builds index.html, professional/index.html and one page per course.
To add a subject:
  1. make professional/<id>/ with lesson/index.html, simulation/index.html, storyboard/01.jpg ...
     and cover.jpg, lesson.jpg, simulation.jpg (about 1280 px wide)
  2. add it to COURSES below and run: python3 src/build.py
schools/index.html is edited by hand."""
import pathlib, re, json
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://ziakhan029-hub.github.io/zia-showcase/'

COURSES = [
  dict(id='tool-check',
    subject=('Aviation maintenance', 'صيانة الطائرات'), title=('Tool check', 'فحص الأدوات'),
    line=('After every job, the technician checks that no tool is left inside the aircraft.', 'بعد كل عمل، يتأكد الفني من عدم بقاء أي أداة داخل الطائرة.'),
    method=('Count, search, close', 'عُدّ، ابحث، أغلق'), who=('Maintenance technicians and trainees', 'فنيو الصيانة والمتدربون'),
    lesson=('Three jobs in an engine bay: count the tray, search with a torch, then decide if the engine can close.', 'ثلاث مهام في محرك طائرة: عُدّ الأدوات، وابحث بالمصباح، ثم قرّر هل يُغلق المحرك.'),
    sim=('The same three jobs by hand in 3D. Tools have real weight, and an engine closed too early breaks.', 'المهام الثلاث نفسها باليد وبأبعاد ثلاثية. للأدوات وزن حقيقي، والمحرك الذي يُغلق مبكراً يتعطل.'),
    note=('Sample course. The aircraft, engine and people are fictional. It does not replace a company’s tool control procedure or the approved maintenance manual.', 'دورة نموذجية. الطائرة والمحرك والأشخاص خياليون، ولا تغني عن إجراءات الشركة لضبط الأدوات أو دليل الصيانة المعتمد.')),
  dict(id='find-the-real-need',
    subject=('Sales', 'المبيعات'), title=('Find the real need', 'اكتشف الحاجة الحقيقية'),
    line=('The seller asks questions, finds what the customer really needs, and chooses the right product.', 'يسأل البائع العميل، ويكتشف ما يحتاجه فعلاً، ثم يختار المنتج المناسب.'),
    method=('Ask, listen, choose', 'اسأل، استمع، اختر'), who=('Shop sellers', 'البائعون في المتاجر'),
    lesson=('Three customers, two questions each, one product to recommend. The face shows if the choice was right.', 'ثلاثة عملاء، وسؤالان لكل منهم، ومنتج واحد توصي به. ووجه العميل يخبرك إن أصبت.'),
    sim=('Stand behind the counter in 3D. Customers walk in and speak, and you hand over the laptop that fits.', 'قف خلف طاولة البيع بأبعاد ثلاثية. يدخل العملاء ويتحدثون، وتقدّم لهم الحاسوب المناسب.'),
    note=('Sample course. The shop, customers and products are fictional.', 'دورة نموذجية. المتجر والعملاء والمنتجات خياليون.')),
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
LANG = re.search(r'<button id="lang-btn".*?</button>', school, re.S).group(0)

def page(path, up, title, desc, img, area, body):
    cur = lambda a: ' aria-current="page"' if a == area else ''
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
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/site.css">
{HOME_REDIRECT if not area else ''}</head>
<body>

<header>
  <div class="wrap">
    <a class="logo" href="{up or './'}"><i></i>Zia Khan</a>
    <div class="head-end">
      <nav aria-label="Main"><a href="{up}schools/"{cur('schools')} data-ar="المدارس والجامعات">Schools and universities</a><a href="{up}professional/"{cur('pro')} data-ar="الدورات المهنية">Professional courses</a></nav>
      {LANG}
    </div>
  </div>
</header>

<main id="top">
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
<script src="{up}assets/site.js"></script>
<!-- visitor stats: https://ziakhan.goatcounter.com (no cookies) -->
<script data-goatcounter="https://ziakhan.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body>
</html>
'''
    f = ROOT / path / 'index.html'; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(html); print(f.relative_to(ROOT), len(html))

# old links such as /zia-showcase/#sims still open the right place
HOME_REDIRECT = "<script>if (/^#(motion|voices|lessons|sims|apps|web|skills)$/.test(location.hash)) location.replace('schools/' + location.search + location.hash);</script>\n"

import math
wave = 'M' + ' L'.join(f'{x} {180 - 92 * math.sin((x - 40) / 640 * 4 * math.pi):.1f}' for x in range(0, 641, 4))
grid = ''.join(f'<path d="M{x} 0V360"/>' for x in range(0, 641, 40)) + ''.join(f'<path d="M0 {y}H640"/>' for y in range(20, 360, 40))
WAVE = f'''<svg viewBox="0 0 640 360" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A wave on graph paper with an orange handle to drag"><g stroke="#e3e9f4">{grid}</g><path d="M0 180H640M320 0V360" stroke="#4a5875" stroke-width="2"/><path d="{wave}" fill="none" stroke="#2f6fde" stroke-width="7" stroke-linejoin="round"/><path d="M440 180V88" stroke="#d18a19" stroke-width="3" stroke-dasharray="7 6"/><circle cx="440" cy="88" r="30" fill="#f2a93b" opacity=".25"/><circle cx="440" cy="88" r="16" fill="#f2a93b" stroke="#1b2a4a" stroke-width="4"/></svg>'''
li = lambda *a: '<ul>' + ''.join(T(x, 'li') for x in a) + '</ul>'

page('', '', ('Zia Khan, Learning Designer', 'Zia Khan | مصمم تعليمي'),
  'Zia Khan, learning designer: math lessons, videos and simulations for schools and universities, and professional courses with an interactive lesson, storyboard and simulation.', 'cover-home.png', '', f'''  <div class="front">
    <div class="wrap">
      {T(('Lead Designer at Moosa Academy', 'المصمم الرئيسي في أكاديمية موسى'), 'div', 'class="role"')}
      {T(('I design learning you can watch, touch and play.', 'أصمّم تعليماً تشاهده، وتلمسه، وتلعب به.'), 'h1')}
      <div class="doors">
        <a class="door" href="schools/">
          <div class="pic">{WAVE}</div>
          <div class="txt">
            {T(('Schools and universities', 'المدارس والجامعات'), 'h2')}
            {T(('Math, electronics, networks and mechanics for students, in Arabic and English.', 'رياضيات وإلكترونيات وشبكات وميكانيكا للطلاب، بالعربية والإنجليزية.'), 'p')}
            {li(('Explainer videos', 'شروحات متحركة'), ('Interactive lessons', 'دروس تفاعلية'), ('Simulations', 'محاكاة'), ('Learning apps', 'تطبيقات تعليمية'), ('Web design', 'تصميم مواقع'))}
            <span class="btn">{T(('See school work', 'شاهد أعمال المدارس'))}{ARR}</span>
          </div>
        </a>
        <a class="door pro" href="professional/">
          <div class="pic"><img src="professional/tool-check/cover.jpg" width="1280" height="720" alt="An open aircraft engine in a hangar, with a tool cart in front"></div>
          <div class="txt">
            {T(('Professional courses', 'الدورات المهنية'), 'h2')}
            {T(('Workplace training by subject. Each one has a lesson, its storyboard and a simulation to practice in.', 'تدريب مهني حسب التخصص. لكل موضوع درس، وستوري بورد، ومحاكاة للتدرّب.'), 'p')}
            {li(*[c['subject'] for c in COURSES])}
            <span class="btn">{T(('See the courses', 'شاهد الدورات'))}{ARR}</span>
          </div>
        </a>
      </div>
    </div>
  </div>''')

def card(c):
    n = len(pages(c)); extra = {'lesson': ('8 screens', '8 شاشات'), 'storyboard': (f'{n} pages', f'{n} صفحة'), 'simulation': ('3D', 'ثلاثية الأبعاد')}
    parts = ''.join(f'<a class="part" href="{c["id"]}/#{k}">{ic}{T(t)}{T(extra[k], "small")}</a>' for k, t, ic in PARTS)
    return f'''      <article class="course" id="{c['id']}">
        <a class="pic" href="{c['id']}/" tabindex="-1" aria-hidden="true"><img src="{c['id']}/cover.jpg" width="1280" height="720" alt=""></a>
        <div class="txt">
          {T(c['subject'], 'p', 'class="subject"')}
          <h2><a href="{c['id']}/">{T(c['title'])}</a></h2>
          {T(c['line'], 'p')}
          <div class="parts">{parts}</div>
        </div>
      </article>'''
page('professional/', '../', ('Professional courses | Zia Khan', 'الدورات المهنية | Zia Khan'),
  'Workplace training by Zia Khan. Every subject has an interactive lesson, a storyboard with a Kirkpatrick plan, and a 3D simulation.', 'professional/tool-check/cover.jpg', 'pro', f'''  <div class="page-top">
    <div class="wrap">
      {T(('Professional courses', 'الدورات المهنية'), 'h1')}
      {T(('Every subject comes as a set of three: learn it in the lesson, see how it was planned in the storyboard, then practice in the simulation.', 'كل موضوع من ثلاثة أجزاء: تعلّم في الدرس، واطّلع على التخطيط في الستوري بورد، ثم تدرّب في المحاكاة.'), 'p')}
    </div>
  </div>
  <div class="wrap">
    <div class="courses">
{chr(10).join(card(c) for c in COURSES)}
    </div>
  </div>''')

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
    page(f"professional/{c['id']}/", '../../', (f"{c['title'][0]}: {c['subject'][0]} course | Zia Khan", f"{c['title'][1]} | Zia Khan"), c['line'][0], f"professional/{c['id']}/cover.jpg", 'pro', f'''  <div class="page-top">
    <div class="wrap">
      <div class="crumb"><a href="../" data-ar="الدورات المهنية">Professional courses</a><span aria-hidden="true">/</span>{T(c['subject'])}</div>
      {T(c['title'], 'h1')}
      {T(c['line'], 'p')}
      <dl class="facts">{fact(('Method', 'الطريقة'), c['method'])}{fact(('For', 'الفئة المستهدفة'), c['who'])}{fact(('Format', 'الصيغة'), ('HTML5, with a SCORM 1.2 package for an LMS', 'HTML5، مع حزمة SCORM 1.2 لأنظمة التعلّم'))}</dl>
    </div>
  </div>
  <section class="work">
    <div class="wrap">
      <div class="trio" role="tablist" aria-label="Course parts">{tabs}</div>
{live('lesson', c['lesson'], ('Start the lesson', 'ابدأ الدرس'))}
{board}
{live('simulation', c['sim'], ('Start the simulation', 'ابدأ المحاكاة'))}
      {T(c['note'], 'p', 'class="note"')}
      <div class="next">{T(('Next subject:', 'الموضوع التالي:'))}<a class="btn ghost" href="../{nx['id']}/">{T(nx['subject'])}{ARR}</a></div>
    </div>
  </section>''')
