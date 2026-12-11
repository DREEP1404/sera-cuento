/* Native transitions may be skipped or interrupted; ordinary links remain in control. */
(() => {
  'use strict';
  function acknowledgeTransition(event) {
    if (!event.viewTransition) return;
    // A skipped snapshot rejects ready. It is not a navigation failure.
    event.viewTransition.ready.catch(() => {});
  }
  window.addEventListener('pageswap', acknowledgeTransition);
  window.addEventListener('pagereveal', acknowledgeTransition);
})();
