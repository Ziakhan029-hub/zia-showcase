/* © 2026 Zia Khan (ziak6666@gmail.com). All rights reserved. */
(() => {
  /* ---------- language: English in the HTML, Arabic in data-ar ---------- */
  const els = [...document.querySelectorAll('[data-ar]')];
  els.forEach(el => { el.dataset.en = el.textContent; });
  const titleEn = document.title, titleAr = document.querySelector('meta[name="title-ar"]').content;
  let lang = 'en';
  function setLang(l) {
    lang = l;
    document.documentElement.lang = l;
    document.documentElement.dir = l === 'ar' ? 'rtl' : 'ltr';
    els.forEach(el => { el.textContent = el.dataset[l]; });
    const label = document.getElementById('lang-label');
    label.textContent = l === 'ar' ? 'English' : 'العربية';
    label.className = l === 'ar' ? '' : 'to-ar';
    document.title = l === 'ar' ? titleAr : titleEn;
    try { localStorage.setItem('lang', l); } catch (e) {}
  }
  document.getElementById('lang-btn').onclick = () => setLang(lang === 'ar' ? 'en' : 'ar');
  let start = new URLSearchParams(location.search).get('lang');
  if (!start) { try { start = localStorage.getItem('lang'); } catch (e) {} }
  setLang(start === 'ar' ? 'ar' : 'en');

  /* the header turns solid once the studio has scrolled away */
  if (!document.body.classList.contains('home')) addEventListener('scroll', () => document.querySelector('header').classList.toggle('solid', scrollY > document.getElementById('stage').offsetHeight - 90), { passive: true });

  /* ---------- course page: lesson, storyboard, simulation ---------- */
  const tabs = [...document.querySelectorAll('.trio .tab')];
  if (!tabs.length) return;
  const W = 1280, H = 800, live = [...document.querySelectorAll('.screen')];
  const fit = s => { const f = s.querySelector('iframe'); if (f && s.clientWidth) f.style.transform = `scale(${s.clientWidth / W})`; };
  const stop = s => { const f = s.querySelector('iframe'); if (f) { f.remove(); document.body.classList.remove('playing'); } s.querySelector('.start').style.display = ''; s.parentElement.querySelector('.go').hidden = false; };
  live.forEach(s => {
    const go = s.parentElement.querySelector('.go'), cover = s.querySelector('.start');
    [go, cover].forEach(b => b.addEventListener('click', e => {
      if (innerWidth < 760 || e.metaKey || e.ctrlKey || e.shiftKey) return;   // small screens: the link opens it full screen
      e.preventDefault();
      const f = document.createElement('iframe');
      f.title = s.dataset.live === 'lesson/' ? 'Interactive lesson' : 'Simulation';
      f.allow = 'autoplay; fullscreen'; f.src = s.dataset.live;
      f.style.width = W + 'px'; f.style.height = H + 'px';
      document.body.classList.add('playing');   // the studio rests while a lesson runs
      s.append(f); cover.style.display = 'none'; go.hidden = true; fit(s); f.focus({ preventScroll: true });
      scrollTo({ top: scrollY + s.getBoundingClientRect().top - 84, behavior: 'smooth' });
    }));
    new ResizeObserver(() => fit(s)).observe(s);
  });
  function show(k, push) {
    tabs.forEach(t => {
      const on = t.dataset.k === k;
      t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1;
      const pane = document.getElementById(t.dataset.k + '-pane');
      if (!on) { const s = pane.querySelector('.screen'); if (s) stop(s); }   // no sound or 3D from a hidden tab
      pane.hidden = !on;
    });
    if (push) history.replaceState(null, '', '#' + k);
  }
  tabs.forEach((t, i) => {
    t.onclick = () => show(t.dataset.k, true);
    t.onkeydown = e => {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      const d = (e.key === 'ArrowRight' ? 1 : -1) * (lang === 'ar' ? -1 : 1), n = tabs[(i + d + tabs.length) % tabs.length];
      n.focus(); show(n.dataset.k, true);
    };
  });
  const fromHash = () => { const k = location.hash.slice(1); if (tabs.some(t => t.dataset.k === k)) { show(k); document.querySelector('.trio').scrollIntoView({ block: 'start' }); } };
  show('lesson'); fromHash(); addEventListener('hashchange', fromHash);
  document.querySelectorAll('#stage a[href^="#"], #tag').forEach(a => a.addEventListener('click', e => { if (a.getAttribute('href') === location.hash) { e.preventDefault(); fromHash(); } }));

  /* ---------- storyboard pages ---------- */
  const img = document.getElementById('sb'), link = img.parentElement, n = +document.querySelector('.book').dataset.pages;
  const thumbs = [...document.querySelectorAll('.thumbs button')], prev = document.getElementById('sb-prev'), next = document.getElementById('sb-next');
  let p = 0;
  const go = i => {
    p = Math.max(0, Math.min(n - 1, i));
    const src = `storyboard/${String(p + 1).padStart(2, '0')}.jpg`;
    img.src = src; img.alt = 'Storyboard page ' + (p + 1); link.href = src;
    document.getElementById('sb-n').textContent = `${p + 1} / ${n}`;
    prev.disabled = p === 0; next.disabled = p === n - 1;
    thumbs.forEach((b, j) => b.setAttribute('aria-current', j === p));
    const b = thumbs[p], tr = b.parentElement; tr.scrollTo({ left: b.offsetLeft - tr.offsetLeft - (tr.clientWidth - b.offsetWidth) / 2, behavior: 'smooth' });
  };
  prev.onclick = () => go(p - 1); next.onclick = () => go(p + 1);
  thumbs.forEach((b, j) => { b.onclick = () => go(j); });
  go(0);
})();
