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
  set(root.lang === 'nl' ? 'nl' : 'en');

  const top = document.querySelector('.top');
  const onScroll = () => top && top.classList.toggle('scrolled', window.scrollY > 8);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // cookie consent (only present when analytics is on): nothing is stored until "Accept"
  const bar = document.getElementById('consent');
  let choice = null;
  try { choice = localStorage.getItem('consent'); } catch {}
  if (bar && !choice) bar.hidden = false;
  document.querySelectorAll('[data-consent]').forEach((b) => b.addEventListener('click', () => {
    const v = b.dataset.consent;
    try { localStorage.setItem('consent', v); } catch {}
    if (typeof gtag === 'function') gtag('consent', 'update', { analytics_storage: v });
    if (bar) bar.hidden = true;
  }));
  document.querySelectorAll('[data-consent-open]').forEach((b) => b.addEventListener('click', () => { if (bar) bar.hidden = false; }));

  // Analytics: which button sends people to the Chrome Web Store (only counted after consent, see head)
  document.addEventListener('click', (e) => {
    const a = e.target.closest && e.target.closest('a[href*="chromewebstore.google.com"]');
    if (!a || typeof gtag !== 'function') return;
    const p = location.pathname;
    const placement = a.closest('header') ? 'header' : a.closest('footer') ? 'footer' : a.closest('.hero') ? 'hero'
      : a.closest('.closing') ? 'closing' : p.includes('/guides/') ? 'guide' : p.includes('/j/') ? 'invite' : p.includes('/bye/') ? 'bye' : 'other';
    gtag('event', 'add_to_chrome', { placement, page_language: root.lang, transport_type: 'beacon' });
  });

  document.querySelectorAll('[data-copy]').forEach((b) => b.addEventListener('click', () => {
    const label = b.innerHTML;
    const done = () => { b.textContent = root.lang === 'nl' ? 'Gekopieerd' : 'Copied'; setTimeout(() => (b.innerHTML = label), 1600); };
    try { navigator.clipboard.writeText(b.dataset.copy).then(done, () => {}); } catch {}
  }));
})();
