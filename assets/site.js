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

  document.querySelectorAll('[data-copy]').forEach((b) => b.addEventListener('click', () => {
    const label = b.innerHTML;
    const done = () => { b.textContent = root.lang === 'nl' ? 'Gekopieerd' : 'Copied'; setTimeout(() => (b.innerHTML = label), 1600); };
    try { navigator.clipboard.writeText(b.dataset.copy).then(done, () => {}); } catch {}
  }));
})();
