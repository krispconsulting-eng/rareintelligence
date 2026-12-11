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

  // Statistic count-up, 1200 ms; final value shown when motion is reduced
  var n = document.querySelector('[data-count]');
  if (n && !reduce) {
    var target = +n.getAttribute('data-count'), start = null;
    n.textContent = '0';
    var step = function (t) {
      if (!start) start = t;
      var p = Math.min((t - start) / 1200, 1), eased = 1 - Math.pow(1 - p, 3);
      n.textContent = Math.round(target * eased);
      if (p < 1) requestAnimationFrame(step);
    };
    setTimeout(function () { requestAnimationFrame(step); }, 300);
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
