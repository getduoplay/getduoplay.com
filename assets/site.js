// getduoplay.com: language switch, header border on scroll, copy buttons.
(() => {
  const root = document.documentElement;
  const set = (lang) => {
    root.lang = lang;
    document.querySelectorAll('.lang button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.lang === lang)));
    document.querySelectorAll('img[data-alt-nl]').forEach((im) => {
      if (!im.dataset.altEn) im.dataset.altEn = im.alt;
      im.alt = lang === 'nl' ? im.dataset.altNl : im.dataset.altEn;
    });
  };
  // remember an explicit language choice (the English pages send Dutch browsers to /nl/ otherwise)
  document.querySelectorAll('.lang a').forEach((a) => a.addEventListener('click', () => { try { localStorage.setItem('lang', a.dataset.lang); } catch {} }));
  set(root.lang); // keeps de/fr/it/es/sv on the guide pages that have them

  const top = document.querySelector('.top');
  const onScroll = () => top && top.classList.toggle('scrolled', window.scrollY > 8);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // cookie consent (only present when analytics is on): nothing is stored until "Accept"
  const bar = document.getElementById('consent');
  let choice = null;
  try { choice = localStorage.getItem('consent'); } catch {}
  // The bar is shown automatically in Europe only (by time zone; if unsure, show it). Elsewhere analytics is on by default
  // and every visitor can still decline under "Cookie settings" in the footer. Google applies the same split itself (see head).
  const inEurope = () => {
    try { const z = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; return !z || /^Europe\//.test(z) || /^Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe)$/.test(z); } catch { return true; }
  };
  if (bar && !choice && inEurope()) bar.hidden = false;
  document.querySelectorAll('[data-consent]').forEach((b) => b.addEventListener('click', () => {
    const v = choice = b.dataset.consent;
    try { localStorage.setItem('consent', v); } catch {}
    if (typeof gtag === 'function') gtag('consent', 'update', { analytics_storage: v });
    if (bar) bar.hidden = true;
  }));
  document.querySelectorAll('[data-consent-open]').forEach((b) => b.addEventListener('click', () => { if (bar) bar.hidden = false; }));

  const stores = [
    ['chrome', 'chromewebstore.google.com', '/detail/'],
    ['edge', 'microsoftedge.microsoft.com', '/addons/detail/'],
    ['firefox', 'addons.mozilla.org', '/firefox/addon/'],
    ['opera', 'addons.opera.com', '/extensions/details/'],
  ];

  document.addEventListener('click', (e) => {
    const a = e.target.closest?.('a[href]');
    if (!a || a.getAttribute('aria-disabled') === 'true' || typeof gtag !== 'function') return;
    if (choice !== 'granted' && (choice === 'denied' || inEurope())) return;

    const store = stores.find(([, host, path]) => a.hostname === host && a.pathname.includes(path));
    if (!store) return;
    const [browser] = store;
    const p = location.pathname;
    const placement = a.closest('header') ? 'header' : a.closest('footer') ? 'footer' : a.closest('.hero') ? 'hero'
      : a.closest('.closing') ? 'closing' : p.includes('/guides/') ? 'guide' : p.includes('/j/') ? 'invite' : p.includes('/bye/') ? 'bye' : 'other';
    gtag('event', `add_to_${browser}`, { browser, placement, page_language: root.lang, transport_type: 'beacon' });
  });

  document.querySelectorAll('[data-copy]').forEach((b) => b.addEventListener('click', () => {
    const label = b.innerHTML;
    const done = () => { b.textContent = root.lang === 'nl' ? 'Gekopieerd' : 'Copied'; setTimeout(() => (b.innerHTML = label), 1600); };
    try { navigator.clipboard.writeText(b.dataset.copy).then(done, () => {}); } catch {}
  }));
})();

// Cards slide in when they scroll into view (only those still below the fold; no effect without JS)
(() => {
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const els = [...document.querySelectorAll('.steps li, .features li, .faq details')].filter(e => e.getBoundingClientRect().top > innerHeight);
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const i = [...e.target.parentNode.children].indexOf(e.target);
    e.target.style.transitionDelay = Math.min(i, 5) * 70 + 'ms';
    e.target.classList.add('in');
    io.unobserve(e.target);
  }), { rootMargin: '0px 0px -8% 0px' });
  els.forEach(e => { e.classList.add('rv'); io.observe(e); });
})();

// Hero: the clock runs on both screens at the same moment (that is the point); stops when the tab is hidden
(() => {
  const st = document.querySelector('.stage');
  if (!st) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { st.querySelectorAll('.dots').forEach(e => e.remove()); return; }
  const T = 3160, f = s => Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
  let t = 1453;
  setInterval(() => {
    if (document.hidden) return;
    t = t >= T - 1 ? 60 : t + 1;
    st.querySelectorAll('.live-time').forEach(e => { e.textContent = e.dataset.fmt === 'badge' ? 'In sync · ' + f(t) : f(t) + ' / ' + f(T); });
    st.querySelectorAll('.live-fill').forEach(e => { const w = 270 * t / T; e.setAttribute('width', w.toFixed(1)); e.nextElementSibling.setAttribute('cx', (+e.dataset.x + w).toFixed(1)); });
  }, 1000);
})();

// Browser chooser (hero and closing card stay in step): Chrome is live; the others stay "coming soon" until their URL is filled in build.py
(() => {
  const boxes = [...document.querySelectorAll('.chooser')];
  if (!boxes.length) return;
  const scopes = [document.querySelector('.hero'), document.querySelector('.closing'), document.querySelector('.top'), ...document.querySelectorAll('.doc .chooser')].filter(Boolean);
  const hdr = document.querySelector('.hdr-cta');
  const pick = b => boxes.forEach(box => {
    const btn = box.querySelector('.cta-main'), label = btn.querySelector('span');
    box._first = box._first || label.textContent; box._href = box._href || btn.getAttribute('href');
    const chip = box.querySelector(`.chip[data-b="${b}"]`), ok = !!chip.dataset.url;
    box.querySelectorAll('.chip').forEach(c => { c.classList.toggle('on', c === chip); c.setAttribute('aria-pressed', c === chip); });
    scopes.forEach(sc => { sc.dataset.b = b; });
    btn.classList.toggle('soon', !ok);
    btn.querySelectorAll('svg[data-i]').forEach(s => { s.style.display = s.dataset.i === b ? '' : 'none'; });
    if (ok) { btn.href = chip.dataset.url; btn.removeAttribute('aria-disabled'); btn.removeAttribute('tabindex'); }
    else { btn.removeAttribute('href'); btn.setAttribute('aria-disabled', 'true'); btn.tabIndex = -1; }
    label.textContent = b === 'chrome' ? box._first : (ok ? box.dataset.add : box.dataset.soon).replace('{b}', chip.dataset.name);

    if (hdr) {
      hdr.classList.toggle('soon', !ok); hdr.querySelectorAll('svg[data-i]').forEach(s => { s.style.display = s.dataset.i === b ? '' : 'none'; });
      if (ok) { hdr.href = chip.dataset.url; hdr.removeAttribute('aria-disabled'); hdr.removeAttribute('tabindex'); }
      else { hdr.removeAttribute('href'); hdr.setAttribute('aria-disabled', 'true'); hdr.tabIndex = -1; }
      hdr.querySelector('span').textContent = (ok ? hdr.dataset.add : hdr.dataset.soon).replace('{b}', chip.dataset.name);
    }
  });
  boxes.forEach(box => box.querySelectorAll('.chip').forEach(c => c.addEventListener('click', () => pick(c.dataset.b))));
})();
