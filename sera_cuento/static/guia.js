(() => {
  'use strict';
  const carousel = document.getElementById('guide-carousel');
  if (!carousel) return;
  const slides = Array.from(carousel.querySelectorAll('[data-guide-slide]'));
  const dots = Array.from(carousel.querySelectorAll('[data-guide-target]'));
  const controls = carousel.querySelector('.guide-controls');
  const previous = document.getElementById('guide-prev');
  const next = document.getElementById('guide-next');
  const counter = document.getElementById('guide-counter');
  const announcement = document.getElementById('guide-announcement');
  if (!slides.length || !previous || !next || !controls || !counter || !announcement) return;
  let index = 0;

  function showSlide(target, announce = true) {
    const nextIndex = Math.max(0, Math.min(slides.length - 1, target));
    if (!Number.isInteger(nextIndex)) return;
    index = nextIndex;
    slides.forEach((slide, position) => { slide.hidden = position !== index; });
    dots.forEach((dot, position) => {
      if (position === index) dot.setAttribute('aria-current', 'true');
      else dot.removeAttribute('aria-current');
    });
    previous.disabled = index === 0;
    next.disabled = index === slides.length - 1;
    counter.textContent = `${index + 1} / ${slides.length}`;
    if (announce) announcement.textContent = `Ejemplo ${index + 1} de ${slides.length}: ${slides[index].dataset.guideTitle}.`;
  }

  previous.addEventListener('click', () => { showSlide(index - 1); });
  next.addEventListener('click', () => { showSlide(index + 1); });
  dots.forEach(dot => {
    dot.addEventListener('click', () => { showSlide(Number(dot.dataset.guideTarget)); });
  });
  controls.addEventListener('keydown', event => {
    let target;
    if (event.key === 'ArrowLeft') target = index - 1;
    else if (event.key === 'ArrowRight') target = index + 1;
    else if (event.key === 'Home') target = 0;
    else if (event.key === 'End') target = slides.length - 1;
    else return;
    event.preventDefault();
    showSlide(target);
    if (dots[index]) dots[index].focus();
  });
  controls.hidden = false;
  showSlide(0, false);
})();
