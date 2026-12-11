// Rare Intelligence · reveal, statistic count and newsletter form
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Header: transparent over the hero, solid once past it
  var header = document.getElementById('site-header'), hero = document.querySelector('.hero');
  if (header && hero) {
    var onScroll = function () { header.classList.toggle('over-dark', hero.getBoundingClientRect().bottom > header.offsetHeight); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  // Headlines: split into words, group by line, reveal line by line (80 ms stagger)
  var heads = document.querySelectorAll('.rl');
  if (!reduce && 'IntersectionObserver' in window) {
    heads.forEach(function (h) {
      var wrap = function (node) {
        Array.prototype.slice.call(node.childNodes).forEach(function (c) {
          if (c.nodeType === 3) {
            var frag = document.createDocumentFragment();
            c.textContent.split(/(\s+)/).forEach(function (part) {
              if (!part) return;
              if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
              var w = document.createElement('span'); w.className = 'w'; w.textContent = part; frag.appendChild(w);
            });
            node.replaceChild(frag, c);
          } else if (c.nodeType === 1) { wrap(c); }
        });
      };
      wrap(h);
      var top = null, line = -1;
      h.querySelectorAll('.w').forEach(function (w) {
        if (w.offsetTop !== top) { top = w.offsetTop; line++; }
        w.style.transitionDelay = (line * 80) + 'ms';
      });
    });
    var ho = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); ho.unobserve(e.target); } });
    }, { threshold: 0.2 });
    heads.forEach(function (h) { ho.observe(h); });
  }

  // Reveal on scroll, 80 ms stagger within a group
  var items = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    items.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      var i = 0;
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.style.transitionDelay = (i++ * 80) + 'ms';
        e.target.classList.add('in');
        io.unobserve(e.target);
      });
    }, { threshold: 0.15 });
    items.forEach(function (el) { io.observe(el); });
  }

  // Statistic count-up, 1200 ms, started when the figure scrolls into view.
  // Timed with Date.now() so it never depends on the frame timestamp; the final
  // value stays in the markup and is restored if anything goes wrong.
  var n = document.querySelector('[data-count]');
  if (n && !reduce && 'IntersectionObserver' in window) {
    var target = parseInt(n.getAttribute('data-count'), 10);
    if (isFinite(target)) {
      var run = function () {
        var start = Date.now();
        var step = function () {
          var p = Math.min((Date.now() - start) / 1200, 1), v = Math.round(target * (1 - Math.pow(1 - p, 3)));
          n.textContent = isFinite(v) ? v : target;
          if (p < 1) requestAnimationFrame(step); else n.textContent = target;
        };
        n.textContent = '0'; requestAnimationFrame(step);
        setTimeout(function () { n.textContent = target; }, 2000);
      };
      var cio = new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) { cio.disconnect(); run(); }
      }, { threshold: 0.4 });
      cio.observe(n);
    }
  }

  // Carousel: centre card enlarged; auto-advances every 5 s unless paused or motion is reduced
  var track = document.getElementById('car-track');
  if (track) {
    var cards = Array.prototype.slice.call(track.children), idx = 0, timer = null, paused = reduce;
    var pauseBtn = document.getElementById('car-pause'), live = document.getElementById('car-live');
    cards.forEach(function (c) { var ph = c.getAttribute('data-photo'); if (ph) c.style.backgroundImage = 'url(' + ph + ')'; });
    var show = function (i, announce) {
      idx = (i + cards.length) % cards.length;
      cards.forEach(function (c, k) { c.classList.toggle('active', k === idx); c.setAttribute('aria-hidden', k === idx ? 'false' : 'true'); });
      var m = window.matchMedia('(max-width: 860px)').matches, small = m ? 220 : 280, activeW = m ? 300 : 400, gap = 24;
      var vw = track.parentNode.clientWidth, left = idx * (small + gap);
      track.style.transform = 'translateX(' + (vw / 2 - left - activeW / 2) + 'px)';
      if (announce) live.textContent = cards[idx].querySelector('.car-label').textContent;
    };
    var start = function () { stop(); if (!paused) timer = setInterval(function () { show(idx + 1); }, 5000); };
    var stop = function () { if (timer) clearInterval(timer); timer = null; };
    document.getElementById('car-next').addEventListener('click', function () { show(idx + 1, true); start(); });
    document.getElementById('car-prev').addEventListener('click', function () { show(idx - 1, true); start(); });
    cards.forEach(function (c, k) { c.addEventListener('click', function () { show(k, true); start(); }); });
    pauseBtn.addEventListener('click', function () {
      paused = !paused; pauseBtn.setAttribute('aria-pressed', paused ? 'true' : 'false');
      pauseBtn.setAttribute('aria-label', paused ? 'Play carousel' : 'Pause carousel');
      pauseBtn.firstChild.innerHTML = paused ? '&#9654;' : '&#10074;&#10074;';
      paused ? stop() : start();
    });
    if (reduce) { pauseBtn.setAttribute('aria-pressed', 'true'); pauseBtn.setAttribute('aria-label', 'Play carousel'); pauseBtn.firstChild.innerHTML = '&#9654;'; }
    track.parentNode.addEventListener('mouseenter', stop);
    track.parentNode.addEventListener('mouseleave', start);
    window.addEventListener('resize', function () { show(idx); });
    show(2); start();
  }

  // Newsletter: posts to the provider endpoint once one is set in data-endpoint.
  // Until then it opens an email to info@ so no sign-up is lost.
  var form = document.getElementById('nl-form');
  if (form) form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var email = form.email.value.trim(), status = document.getElementById('nl-status');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { status.textContent = 'Please enter a valid email address.'; form.email.focus(); return; }
    var endpoint = form.getAttribute('data-endpoint');
    if (endpoint) {
      fetch(endpoint, { method: 'POST', body: new FormData(form) })
        .then(function (r) { status.textContent = r.ok ? 'Thank you. Please check your inbox to confirm.' : 'Something went wrong. Please try again.'; })
        .catch(function () { status.textContent = 'Something went wrong. Please try again.'; });
    } else {
      window.location.href = 'mailto:info@krispierce.com.au?subject=' + encodeURIComponent('Subscribe me to the Rare Intelligence briefing') + '&body=' + encodeURIComponent('Please add ' + email + ' to the monthly briefing.');
      status.textContent = 'Your email app will open to confirm your subscription.';
    }
  });
})();
