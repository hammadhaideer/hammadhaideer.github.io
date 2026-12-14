(() => {
  document.querySelectorAll('img[data-fallback]').forEach(img => {
    const useFallback = () => {
      const fallback = img.dataset.fallback;
      if (!fallback) return;
      delete img.dataset.fallback;
      img.src = fallback;
    };
    img.addEventListener('error', useFallback, {once:true});
    if (img.complete && !img.naturalWidth) useFallback();
  });
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#primary-nav');
  const mobile = window.matchMedia('(max-width:760px)');
  const update = () => {
    toggle.hidden = !mobile.matches;
    nav.dataset.collapsed = String(mobile.matches);
    toggle.setAttribute('aria-expanded', 'false');
  };
  toggle.addEventListener('click', () => {
    const expanded = toggle.getAttribute('aria-expanded') !== 'true';
    toggle.setAttribute('aria-expanded', String(expanded));
    nav.dataset.collapsed = String(!expanded);
  });
  nav.addEventListener('keydown', event => {
    if (event.key === 'Escape' && mobile.matches) {
      toggle.setAttribute('aria-expanded', 'false');
      nav.dataset.collapsed = 'true';
      toggle.focus();
    }
  });
  mobile.addEventListener('change', update);
  update();
})();
