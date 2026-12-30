/* Noctis – dezente Interaktionen
   Scroll-Reveal für .nt-reveal und Header-Zustand beim Scrollen */
(function () {
  'use strict';

  var doc = document;
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function initReveal() {
    var items = Array.prototype.slice.call(doc.querySelectorAll('.nt-reveal'));
    if (!items.length || reduceMotion || !('IntersectionObserver' in window)) {
      /* ohne JS / bei reduzierter Bewegung bleibt der Inhalt sichtbar */
      return;
    }
    doc.documentElement.classList.add('nt-js');

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('nt-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -10% 0px', threshold: 0.12 });

    items.forEach(function (el) { observer.observe(el); });
  }

  function initHeader() {
    var header = doc.getElementById('top');
    if (!header) { return; }
    var update = function () {
      header.classList.toggle('nt-scrolled', window.scrollY > 12);
    };
    update();
    window.addEventListener('scroll', update, { passive: true });
  }

  function init() {
    initReveal();
    initHeader();
  }

  if (doc.readyState === 'loading') {
    doc.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
