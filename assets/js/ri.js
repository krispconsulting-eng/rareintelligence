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

  // Hero figures: each one fades into the next every 8 s while that many people in a crowd of 100 light up, left to right.
  // Pausable; with reduced motion the button steps through by hand.
  var rolls = document.getElementById('rolls');
  if (rolls) {
    var figs = Array.prototype.slice.call(rolls.querySelectorAll('.roll')), at = 0, held = false, over = false, seen = true;
    var rb = document.getElementById('roll-pause');
    // Five plain silhouettes on a 20 x 40 cell, mixed through a 20 x 5 crowd. Columns fill first, so the lit block reads as a share.
    var FOLK = [
      '<circle cx="10" cy="6" r="4"/><rect x="4.5" y="11.5" width="11" height="14" rx="4"/><rect x="6" y="20" width="3.5" height="18" rx="1.7"/><rect x="10.5" y="20" width="3.5" height="18" rx="1.7"/>',
      '<circle cx="10" cy="6" r="4"/><path d="M10 11.5c-3.4 0-4.5 1.8-5 4.6L3 28.4c-.1.7.3 1.1 1 1.1h12c.7 0 1.1-.4 1-1.100L15 16.100c-.5-2.8-1.6-4.6-5-4.600z"/><rect x="6.3" y="27" width="2.8" height="11" rx="1.4"/><rect x="10.9" y="27" width="2.8" height="11" rx="1.4"/>',
      '<circle cx="10" cy="17" r="3.7"/><rect x="5.5" y="21.8" width="9" height="10" rx="3.5"/><rect x="6.5" y="28" width="3" height="10" rx="1.5"/><rect x="10.5" y="28" width="3" height="10" rx="1.5"/>',
      '<circle cx="10" cy="10" r="3.9"/><rect x="4.7" y="15.2" width="10.6" height="12" rx="4"/><rect x="6.1" y="22" width="3.4" height="16" rx="1.7"/><rect x="10.5" y="22" width="3.4" height="16" rx="1.7"/>',
      '<circle cx="8" cy="11" r="3.8"/><rect x="4.8" y="16" width="7" height="12" rx="3.2"/><rect x="6" y="24.5" width="10" height="3.4" rx="1.7"/><rect x="13.4" y="24.5" width="2.6" height="12" rx="1.3"/><circle cx="7.5" cy="31.5" r="5.6" fill="none" stroke="currentColor" stroke-width="1.8"/>'
    ];
    var TINT = [1,2,3,2,1,3,3,1,2,1,3], MIX = [0,1,3,0,2,1,0,3,1,4,0,3,1,2,0,1,3], crowd = document.getElementById('crowd'), html = '';
    for (var j = 0; j < 100; j++) {
      var col = Math.floor(j / 5), row = j % 5;
      html += '<g transform="translate(' + col * 20 + ' ' + row * 40 + ')"><g class="p t' + TINT[(j * 3 + col * 2) % 11] + '" style="--col:' + col + '">' + FOLK[MIX[(j * 5 + col) % MIX.length]] + '</g></g>';
    }
    crowd.innerHTML = html;
    var folk = Array.prototype.slice.call(crowd.querySelectorAll('.p'));
    var light = function () {
      var n = +figs[at].getAttribute('data-share');
      folk.forEach(function (p, j) {
        p.classList.toggle('lit', j < n);
        // A small hop as the colour reaches each person
        if (!reduce && j < n && p.animate) p.animate([{ transform: 'translateY(0)' }, { transform: 'translateY(-5px)' }, { transform: 'translateY(0)' }], { duration: 520, delay: Math.floor(j / 5) * 45, easing: 'ease-in-out' });
      });
    };
    var icon = function (d) { rb.querySelector('path').setAttribute('d', d); };
    var PAUSE = 'M2 1h3v10H2zM7 1h3v10H7z', PLAY = 'M2 1l9 5-9 5z', NEXT = 'M0 5h8L5 2l1-1 5 5-5 5-1-1 3-3H0z';
    var show = function (k) { figs[at].classList.remove('on'); at = k % figs.length; figs[at].classList.add('on'); rolls.setAttribute('data-tone', at); light(); };
    rb.hidden = false;
    setTimeout(light, reduce ? 0 : 500);
    if (reduce) {
      rb.setAttribute('aria-label', 'Next figure'); icon(NEXT);
      rb.addEventListener('click', function () { show(at + 1); });
    } else {
      rb.addEventListener('click', function () {
        held = !held; rb.setAttribute('aria-label', held ? 'Play figures' : 'Pause figures');
        icon(held ? PLAY : PAUSE);
      });
      rolls.addEventListener('mouseenter', function () { over = true; }); rolls.addEventListener('mouseleave', function () { over = false; });
      if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; }).observe(rolls);
      setInterval(function () { if (!held && !over && seen && !document.hidden) show(at + 1); }, 8000);
    }
  }

  // Carousel: five cards in view on a loop, centre card enlarged; auto-advances every 6 s unless paused or motion is reduced
  var track = document.getElementById('car-track');
  if (track) {
    var cards = Array.prototype.slice.call(track.children), idx = 0, timer = null, paused = reduce;
    var pauseBtn = document.getElementById('car-pause'), live = document.getElementById('car-live');
    cards.forEach(function (c) { var ph = c.getAttribute('data-photo'); if (ph) c.style.backgroundImage = 'url(' + ph + ')'; });
    var n = cards.length, hop = null, movingUntil = 0, inView = true, hover = false;
    var box = track.parentNode;
    box.classList.add('js');
    // Timing: one move takes 900 ms with a soft start and stop; a card then rests for about five seconds.
    var DUR = 900, REST = 6000;
    var EASE = 'cubic-bezier(0.65, 0, 0.35, 1)';      // soft start, soft stop
    var EASE_OUT = 'cubic-bezier(0.2, 0.55, 0.3, 1)'; // a click while cards are still moving, and the card re-entering on a two-card move
    // Five cards in view on a loop: slot 0 is the centre, -1/1 and -2/2 sit either side, -3/3 wait out of sight
    var place = function (dir) {
      cards.forEach(function (c, k) {
        var d = ((k - idx) % n + n) % n;
        if (d > n / 2) d -= n;
        if (d >= 3 || d <= -3) d = (Math.abs(d) * 2 === n) ? (dir > 0 ? -3 : 3) : (d > 0 ? 3 : -3);
        c.setAttribute('data-pos', d);
        c.classList.toggle('active', d === 0);
        c.setAttribute('aria-hidden', d === 0 ? 'false' : 'true');
      });
    };
    var step = function (dir, announce, dur, ease) {
      var now = Date.now();
      dur = dur || DUR;
      ease = ease || (now < movingUntil ? EASE_OUT : EASE);
      box.style.setProperty('--car-dur', dur + 'ms');
      box.style.setProperty('--car-ease', ease);
      // Move the waiting card to the side it will enter from, without animating the jump
      cards.forEach(function (c) {
        var p = +c.getAttribute('data-pos');
        if (Math.abs(p) === 3 && p !== dir * 3) { c.classList.add('no-anim'); c.setAttribute('data-pos', dir * 3); }
      });
      void track.offsetWidth;
      cards.forEach(function (c) { c.classList.remove('no-anim'); });
      idx = (idx + dir + n) % n;
      place(dir);
      movingUntil = now + dur;
      if (announce) live.textContent = cards[idx].querySelector('.car-label').textContent;
    };
    var goTo = function (k) {
      var d = +cards[k].getAttribute('data-pos');
      if (!d || Math.abs(d) > 2 || hop) return;
      var dir = d > 0 ? 1 : -1;
      if (Math.abs(d) === 1) { step(dir, true); return; }
      // Two cards away: every card makes one continuous move. The card leaving the far edge fades out there,
      // then fades back in on the opposite edge, so nothing crosses the row.
      var wrap = null, total = 1000;
      cards.forEach(function (c) { if (+c.getAttribute('data-pos') === -2 * dir) wrap = c; });
      step(dir, false, total, EASE);
      idx = (idx + dir + n) % n;
      place(dir);
      live.textContent = cards[idx].querySelector('.car-label').textContent;
      if (wrap) wrap.setAttribute('data-pos', -3 * dir);
      hop = setTimeout(function () {
        if (wrap) {
          wrap.classList.add('no-anim'); wrap.setAttribute('data-pos', 3 * dir);
          void track.offsetWidth;
          wrap.classList.remove('no-anim');
          wrap.style.transitionDuration = (total / 2) + 'ms';
          wrap.style.transitionTimingFunction = EASE_OUT;
          wrap.setAttribute('data-pos', 2 * dir);
        }
        hop = setTimeout(function () {
          hop = null;
          if (wrap) { wrap.style.transitionDuration = ''; wrap.style.transitionTimingFunction = ''; }
        }, total / 2);
      }, total / 2);
    };
    var start = function () {
      stop();
      if (paused || hover || !inView) return;
      timer = setInterval(function () { if (!document.hidden && !hop) step(1); }, REST);
    };
    var stop = function () { if (timer) clearInterval(timer); timer = null; };
    document.getElementById('car-next').addEventListener('click', function () { if (!hop) step(1, true); start(); });
    document.getElementById('car-prev').addEventListener('click', function () { if (!hop) step(-1, true); start(); });
    cards.forEach(function (c, k) { c.addEventListener('click', function () { goTo(k); start(); }); });
    pauseBtn.addEventListener('click', function () {
      paused = !paused; pauseBtn.setAttribute('aria-pressed', paused ? 'true' : 'false');
      pauseBtn.setAttribute('aria-label', paused ? 'Play carousel' : 'Pause carousel');
      pauseBtn.firstChild.innerHTML = paused ? '&#9654;' : '&#10074;&#10074;';
      paused ? stop() : start();
    });
    if (reduce) { pauseBtn.setAttribute('aria-pressed', 'true'); pauseBtn.setAttribute('aria-label', 'Play carousel'); pauseBtn.firstChild.innerHTML = '&#9654;'; }
    box.addEventListener('mouseenter', function () { hover = true; stop(); });
    box.addEventListener('mouseleave', function () { hover = false; start(); });
    // Only cycle while the carousel is on screen, so visitors arrive at the first card
    if ('IntersectionObserver' in window) {
      inView = false;
      new IntersectionObserver(function (es) { inView = es[0].isIntersecting; inView ? start() : stop(); }, { threshold: 0.35 }).observe(box);
    }
    cards.forEach(function (c) { c.classList.add('no-anim'); });
    place(1); void track.offsetWidth;
    cards.forEach(function (c) { c.classList.remove('no-anim'); });
    start();
  }

  // Newsletter: posts to /api/subscribe, which writes to the Notion CRM.
  // If that isn't available it opens an email to info@ so no sign-up is lost.
  var form = document.getElementById('nl-form');
  if (form) form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var email = form.email.value.trim(), status = document.getElementById('nl-status');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { status.textContent = 'Please enter a valid email address.'; form.email.focus(); return; }
    var endpoint = form.getAttribute('data-endpoint');
    var viaEmail = function () {
      window.location.href = 'mailto:info@krispierce.com.au?subject=' + encodeURIComponent('Subscribe me to Rare Signal') + '&body=' + encodeURIComponent('Please add ' + email + ' to Rare Signal.');
      status.textContent = 'Your email app will open to confirm your subscription.';
    };
    if (!endpoint) { viaEmail(); return; }
    status.textContent = 'Adding you…';
    fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email: email, company: form.company ? form.company.value : '' }) })
      .then(function (r) {
        if (r.ok) { status.textContent = 'Thank you. You\u2019re on the list for Rare Signal.'; form.reset(); }
        else if (r.status === 400) { status.textContent = 'Please enter a valid email address.'; }
        else { viaEmail(); }
      })
      .catch(viaEmail);
  });
})();
