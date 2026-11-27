(() => {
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
