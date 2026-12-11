(() => {
  'use strict';
  const root = document.documentElement;
  const storageKey = 'sera-cuento-nav-origin';
  const paths = new Set(['/', '/guia', '/como-funciona', '/privacidad']);
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  let main, status, observer, fontWork, finished = false, navigationInitialized = false;
  function criticalFonts() {
    if (!fontWork) fontWork = new Promise(resolve => {
      const fallback = setTimeout(resolve, 2500);
      const pending = document.fonts ? Promise.all([400, 500, 600, 700].map(weight =>
        document.fonts.load(`${weight} 16px Poppins`).catch(() => []))) : Promise.resolve();
      pending.finally(() => { clearTimeout(fallback); resolve(); });
    });
    return fontWork;
  }
  root.classList.add('page-preparing');

  function finish() {
    if (finished) return;
    finished = true;
    clearTimeout(watchdog);
    observer?.disconnect();
    root.classList.remove('page-preparing');
    if (main) {
      main.removeAttribute('inert');
      main.removeAttribute('aria-hidden');
      main.removeAttribute('aria-busy');
    }
    if (status) status.textContent = '';
  }
  // A failed font/image/script must never leave content inaccessible.
  const watchdog = setTimeout(finish, 3000);
  function prepare() {
    if (finished) return;
    main = document.getElementById('contenido');
    status = document.getElementById('page-load-status');
    if (!main) return;
    main.setAttribute('aria-busy', 'true');
    main.setAttribute('inert', '');
    main.setAttribute('aria-hidden', 'true');
    if (status && !status.textContent) status.textContent = 'Preparando la página…';
    if (!navigationInitialized) {
      navigationInitialized = true;
      setupNavigation();
    }
    observer.disconnect();
  }
  observer = new MutationObserver(prepare);
  observer.observe(root, { childList: true, subtree: true });

  function setupNavigation() {
    const nav = document.querySelector('.main-nav');
    const current = nav?.querySelector('[aria-current="page"]');
    if (!current) return;
    let previous = null;
    try {
      const stored = JSON.parse(sessionStorage.getItem(storageKey) || 'null');
      sessionStorage.removeItem(storageKey);
      if (stored && stored.to === location.pathname && paths.has(stored.from) &&
          Date.now() - stored.at < 5000 && Date.now() >= stored.at) {
        previous = [...nav.querySelectorAll('a')].find(a => a.getAttribute('href') === stored.from);
      }
    } catch { /* Storage restrictions never block ordinary links. */ }

    function position(link, animate = false) {
      const range = document.createRange();
      range.selectNodeContents(link);
      const text = range.getBoundingClientRect(), bounds = nav.getBoundingClientRect();
      const anchor = link.getBoundingClientRect();
      nav.toggleAttribute('data-indicator-motion', animate && !reduced.matches);
      nav.style.setProperty('--nav-x', `${text.left - bounds.left}px`);
      nav.style.setProperty('--nav-y', `${anchor.bottom - bounds.top - 3}px`);
      nav.style.setProperty('--nav-w', `${text.width}px`);
      nav.setAttribute('data-indicator', '');
    }
    position(reduced.matches ? current : (previous || current));
    // The origin marker is painted before the first visible destination frame.
    criticalFonts().then(() => {
      position(reduced.matches ? current : (previous || current));
      requestAnimationFrame(() => requestAnimationFrame(() => {
        position(current, !!previous);
        let navWidth = nav.getBoundingClientRect().width;
        new ResizeObserver(() => {
          const width = nav.getBoundingClientRect().width;
          if (Math.abs(width - navWidth) > 1) {
            navWidth = width;
            position(current);
          }
        }).observe(nav);
      }));
    }).catch(() => position(current));
    reduced.addEventListener('change', () => position(current));
    nav.addEventListener('click', event => {
      const link = event.target.closest('a');
      if (!link || event.defaultPrevented || event.button !== 0 || event.metaKey ||
          event.ctrlKey || event.shiftKey || event.altKey || link.target || link.hasAttribute('download')) return;
      const url = new URL(link.href);
      if (url.origin !== location.origin || !paths.has(url.pathname) || url.pathname === location.pathname) return;
      try {
        sessionStorage.setItem(storageKey, JSON.stringify({ from: location.pathname, to: url.pathname, at: Date.now() }));
      } catch { /* A static current-page underline is the fallback. */ }
    });
  }

  document.addEventListener('DOMContentLoaded', () => {
    prepare();
    const fonts = criticalFonts();
    // Use the destination's real image boxes; hidden carousel slides are not critical.
    const images = [...document.querySelectorAll('main img[src]')].filter(image => {
      const rect = image.getBoundingClientRect();
      return rect.width > 0 && rect.height > 0 && rect.top < innerHeight && !image.complete;
    }).map(image => image.decode().catch(() => {}));
    const settle = new Promise(resolve => setTimeout(resolve, reduced.matches ? 0 : 160));
    Promise.allSettled([fonts, ...images, settle]).then(() => {
      finish();
    }).catch(finish);
  }, { once: true });
  window.addEventListener('pageshow', event => { if (event.persisted) finish(); });
})();
