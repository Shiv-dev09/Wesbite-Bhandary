(function () {
  'use strict';

  var EMAIL = 'shivam@bhandary.co.in';
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Dot motifs on the cards ---------- */

  var motifs = {
    // Career: a rising staircase of dots.
    rise: function (x, y) {
      var h = 6 - y;
      if (x < h - 0) return 0;
      return x === h ? 1 : 0.55;
    },
    // Approach: two chevrons moving forward.
    flow: function (x, y) {
      var d = Math.abs(y - 3);
      if (x === d || x === d + 3) return 1;
      if (x === d + 1 || x === d + 4) return 0.45;
      return 0;
    },
    // Skills: a dense grid, alternating weight.
    grid: function (x, y) {
      if ((x + y) % 2 === 0) return 1;
      return x % 3 === 0 || y % 3 === 0 ? 0.5 : 0.22;
    },
    // Recognition: a burst from the centre.
    burst: function (x, y) {
      var dx = Math.abs(x - 3), dy = Math.abs(y - 3);
      if (dx === 0 && dy === 0) return 1.6;
      if (dx === 0 || dy === 0 || dx === dy) return dx + dy <= 3 ? 1 : 0.5;
      return dx + dy <= 3 ? 0.3 : 0;
    }
  };

  function renderMotif(el) {
    var fn = motifs[el.getAttribute('data-motif')];
    if (!fn) return;
    var ns = 'http://www.w3.org/2000/svg';
    var svg = document.createElementNS(ns, 'svg');
    svg.setAttribute('viewBox', '0 0 140 140');
    svg.setAttribute('aria-hidden', 'true');
    for (var y = 0; y < 7; y++) {
      for (var x = 0; x < 7; x++) {
        var v = fn(x, y);
        if (!v) continue;
        var c = document.createElementNS(ns, 'circle');
        c.setAttribute('cx', 10 + x * 20);
        c.setAttribute('cy', 10 + y * 20);
        c.setAttribute('r', v > 1 ? 9.5 : 7.5);
        c.setAttribute('fill', '#fff');
        c.setAttribute('fill-opacity', Math.min(v, 1));
        svg.appendChild(c);
      }
    }
    el.appendChild(svg);
  }
  document.querySelectorAll('[data-motif]').forEach(renderMotif);

  /* ---------- Menu ---------- */

  var menu = document.getElementById('menu');
  var openBtn = document.querySelector('[data-menu-open]');
  var closeBtn = document.querySelector('[data-menu-close]');

  function setMenu(open) {
    if (!menu) return;
    menu.classList.toggle('open', open);
    menu.setAttribute('aria-hidden', String(!open));
    openBtn.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
    (open ? closeBtn : openBtn).focus();
  }
  if (openBtn) openBtn.addEventListener('click', function () { setMenu(true); });
  if (closeBtn) closeBtn.addEventListener('click', function () { setMenu(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && menu && menu.classList.contains('open')) setMenu(false);
  });

  /* ---------- Copy email ---------- */

  var toast = document.querySelector('.toast');
  var toastTimer;
  function say(msg) {
    if (!toast) return;
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 2200);
  }
  document.querySelectorAll('[data-copy-email]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var done = function () { say('Email copied: ' + EMAIL); };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(EMAIL).then(done, function () { say(EMAIL); });
      } else {
        var t = document.createElement('textarea');
        t.value = EMAIL; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
        document.body.appendChild(t); t.select();
        try { document.execCommand('copy'); done(); } catch (err) { say(EMAIL); }
        t.remove();
      }
    });
  });

  /* ---------- Scroll reveal ---------- */

  var reveals = document.querySelectorAll('.reveal');
  if (reduceMotion || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Card fan (home) ---------- */

  var stage = document.querySelector('[data-stage]');
  if (!stage) return;

  var cards = Array.prototype.slice.call(stage.querySelectorAll('.card'));
  var active = Math.min(parseInt(stage.getAttribute('data-start') || '0', 10), cards.length - 1);
  var drag = 0;

  function spreadPx() {
    return parseFloat(getComputedStyle(stage).getPropertyValue('--spread')) || 200;
  }

  function layout() {
    cards.forEach(function (card, i) {
      var off = i - active + drag;
      var abs = Math.abs(off);
      card.style.setProperty('--off', off.toFixed(3));
      card.style.setProperty('--abs', abs.toFixed(3));
      card.style.zIndex = String(100 - Math.round(abs * 10));
      var isActive = i === active;
      card.classList.toggle('is-active', isActive);
      card.setAttribute('tabindex', '0');
    });
  }

  function go(i) {
    active = Math.max(0, Math.min(cards.length - 1, i));
    drag = 0;
    layout();
  }

  // Click: a side card comes to the front first; the front card opens its page.
  var suppressClick = false;
  cards.forEach(function (card, i) {
    card.addEventListener('click', function (e) {
      if (suppressClick) { e.preventDefault(); suppressClick = false; return; }
      if (i !== active) { e.preventDefault(); go(i); }
    });
    card.addEventListener('focus', function () { if (i !== active) go(i); });
  });

  document.addEventListener('keydown', function (e) {
    if (menu && menu.classList.contains('open')) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); go(active + 1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); go(active - 1); }
  });

  // Drag or swipe.
  var startX = null, moved = false, pid = null;
  stage.addEventListener('pointerdown', function (e) {
    if (e.button !== 0) return;
    startX = e.clientX; moved = false; pid = e.pointerId;
  });
  stage.addEventListener('pointermove', function (e) {
    if (startX === null || e.pointerId !== pid) return;
    var dx = e.clientX - startX;
    if (!moved && Math.abs(dx) > 8) {
      moved = true;
      stage.classList.add('dragging');
      try { stage.setPointerCapture(pid); } catch (err) { /* ignore */ }
    }
    if (moved) {
      var d = dx / spreadPx();
      // Resist past the ends.
      var target = active - d;
      if (target < 0 || target > cards.length - 1) d *= 0.35;
      drag = d;
      layout();
    }
  });
  function end(e) {
    if (startX === null || (e && e.pointerId !== pid)) return;
    stage.classList.remove('dragging');
    if (moved) {
      suppressClick = true;
      setTimeout(function () { suppressClick = false; }, 0);
      go(Math.round(active - drag));
    }
    startX = null; pid = null;
  }
  stage.addEventListener('pointerup', end);
  stage.addEventListener('pointercancel', end);

  layout();
})();
