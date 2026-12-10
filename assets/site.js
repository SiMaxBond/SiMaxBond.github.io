// Small progressive enhancements: scroll reveal, reading progress, TOC highlight, image lightbox.
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Reveal on scroll
  var rv = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    rv.forEach(function (el) { io.observe(el); });
  } else {
    rv.forEach(function (el) { el.classList.add('in'); });
  }

  // Reading progress
  var bar = document.querySelector('.progress');
  if (bar) {
    var tick = function () {
      var h = document.documentElement.scrollHeight - innerHeight;
      bar.style.setProperty('--p', h > 0 ? Math.min(1, scrollY / h) : 0);
    };
    addEventListener('scroll', tick, { passive: true }); addEventListener('resize', tick); tick();
  }

  // TOC highlight
  var links = document.querySelectorAll('.toc a');
  if (links.length && 'IntersectionObserver' in window) {
    var map = {};
    links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var heads = Object.keys(map).map(function (id) { return document.getElementById(id); }).filter(Boolean);
    var set = function () {
      var cur = heads[0];
      heads.forEach(function (h) { if (h.getBoundingClientRect().top < 140) cur = h; });
      links.forEach(function (a) { a.classList.toggle('on', cur && a === map[cur.id]); });
    };
    addEventListener('scroll', set, { passive: true }); set();
  }

  // Lightbox for figure images
  var imgs = document.querySelectorAll('.figs img');
  if (imgs.length) {
    var lb = document.createElement('div'); lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
    lb.innerHTML = '<img alt=""><p></p>'; document.body.appendChild(lb);
    var big = lb.querySelector('img'), cap = lb.querySelector('p'), last = null;
    var close = function () { lb.classList.remove('open'); if (last) last.focus(); };
    imgs.forEach(function (im) {
      im.tabIndex = 0;
      var open = function () {
        last = im; big.src = im.currentSrc || im.src; big.alt = im.alt;
        var fc = im.closest('figure').querySelector('figcaption'); cap.textContent = fc ? fc.textContent : '';
        lb.classList.add('open'); lb.tabIndex = -1; lb.focus();
      };
      im.addEventListener('click', open);
      im.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });
    });
    lb.addEventListener('click', close);
    addEventListener('keydown', function (e) { if (e.key === 'Escape' && lb.classList.contains('open')) close(); });
  }
})();
