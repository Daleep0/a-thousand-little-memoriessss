/* A Thousand Little Memories · shared effects engine */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var page = document.body.getAttribute('data-page') || 'home';
  var isLight = page === 'boxer' || page === 'sahej';

  /* ---------- scroll reveals ---------- */
  function reveals() {
    var els = document.querySelectorAll('[data-reveal], .lines');
    if (reduce || !('IntersectionObserver' in window)) {
      els.forEach(function (e) { e.classList.add('in'); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (e) { io.observe(e); });
  }

  /* ---------- lightbox ---------- */
  function lightbox() {
    var lb = document.getElementById('lightbox');
    if (!lb) return;
    var img = lb.querySelector('img');
    var cap = lb.querySelector('figcaption');
    function open(src, alt, caption) {
      img.src = src; img.alt = alt || 'Photograph';
      if (cap) cap.textContent = caption || '';
      lb.classList.add('open');
      document.body.style.overflow = 'hidden';
    }
    function close() { lb.classList.remove('open'); document.body.style.overflow = ''; }
    document.addEventListener('click', function (e) {
      var t = e.target.closest('.gallery-image, .polaroid img, [data-lb]');
      if (t && t.tagName === 'IMG') {
        var fig = t.closest('.polaroid, figure');
        var c = fig ? fig.querySelector('.caption') : null;
        open(t.currentSrc || t.src, t.alt, c ? c.textContent : '');
      }
    });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.closest('.x')) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  }

  /* ---------- chapter navigation ---------- */
  function nav() {
    document.querySelectorAll('[data-next]').forEach(function (b) {
      b.addEventListener('click', function () {
        try { parent.postMessage({ type: 'navigate', id: b.getAttribute('data-next') }, '*'); } catch (e) {}
      });
    });
  }

  /* ---------- hidden stars ---------- */
  var STAR_TOTAL = 5;
  function getStars() { try { return JSON.parse(localStorage.getItem('atlms-stars') || '[]'); } catch (e) { return []; } }
  function toast(msg) {
    var t = document.getElementById('toast');
    if (!t) { t = document.createElement('div'); t.id = 'toast'; t.className = 'toast'; document.body.appendChild(t); }
    t.textContent = msg; t.classList.add('show');
    clearTimeout(t._h); t._h = setTimeout(function () { t.classList.remove('show'); }, 2600);
  }
  function stars() {
    document.querySelectorAll('.hidden-star').forEach(function (s) {
      var id = s.getAttribute('data-star');
      if (getStars().indexOf(id) > -1) s.classList.add('found');
      s.addEventListener('click', function () {
        var arr = getStars();
        if (arr.indexOf(id) === -1) { arr.push(id); localStorage.setItem('atlms-stars', JSON.stringify(arr)); }
        s.classList.add('found');
        toast('✦ Hidden star found · ' + arr.length + ' / ' + STAR_TOTAL);
        try { parent.postMessage({ type: 'stars', count: arr.length }, '*'); } catch (e) {}
        if (page === 'finale') finaleBonus();
      });
    });
  }
  function finaleBonus() {
    var box = document.getElementById('starBonus');
    if (!box) return;
    var n = getStars().length;
    if (n >= STAR_TOTAL) {
      box.hidden = false;
      box.querySelector('.msg').textContent = 'You found all five hidden stars. That means you really looked — and that is exactly how the best memories are made: by paying attention to the little things. ♡';
    } else {
      box.hidden = false;
      box.querySelector('.msg').textContent = 'You have found ' + n + ' of ' + STAR_TOTAL + ' hidden stars tucked around the scrapbook. A few are still waiting in the chapters — keep wandering. ✦';
    }
  }

  /* ---------- interactive: exhibits, quiz, envelopes, jar ---------- */
  function interactives() {
    document.querySelectorAll('.exhibit .flip').forEach(function (b) {
      b.addEventListener('click', function () {
        var c = b.closest('.exhibit'); c.classList.toggle('open');
        b.textContent = c.classList.contains('open') ? 'Hide note' : 'Reveal note';
      });
    });
    document.querySelectorAll('.quiz .opt').forEach(function (b) {
      b.addEventListener('click', function () {
        var res = document.getElementById('quizResult');
        var ok = b.getAttribute('data-answer') === 'yes';
        document.querySelectorAll('.quiz .opt').forEach(function (o) { o.classList.remove('right', 'wrong'); });
        if (ok) { b.classList.add('right'); if (res) res.textContent = 'Correct. Oyeee timeee! ✦'; burst(); }
        else { b.classList.add('wrong'); if (res) res.textContent = 'Not this exhibit. Try again 😭'; }
      });
    });
    document.querySelectorAll('.env').forEach(function (env) {
      env.addEventListener('click', function () { env.classList.toggle('open'); });
      env.setAttribute('role', 'button'); env.setAttribute('tabindex', '0');
      env.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); env.classList.toggle('open'); } });
    });
    var jar = document.querySelector('.jar');
    var draw = document.getElementById('drawNote');
    var out = document.getElementById('jarOutput');
    var notes = window.__jarNotes || [];
    function pick() {
      if (!out || !notes.length) return;
      if (jar && !reduce) { jar.classList.remove('shake'); void jar.offsetWidth; jar.classList.add('shake'); }
      setTimeout(function () {
        out.textContent = notes[Math.floor(Math.random() * notes.length)];
        out.classList.remove('pop'); void out.offsetWidth; out.classList.add('pop');
      }, reduce ? 0 : 320);
    }
    if (draw) draw.addEventListener('click', pick);
    if (jar) jar.addEventListener('click', pick);
  }

  /* ---------- canvas particle field ---------- */
  var cv, ctx, W, H, dpr, parts = [], raf, running = true, shooters = [], bursts = [];
  function rand(a, b) { return a + Math.random() * (b - a); }
  function setupCanvas() {
    cv = document.getElementById('fx');
    if (!cv) return;
    ctx = cv.getContext('2d');
    resize();
    window.addEventListener('resize', resize);
    document.addEventListener('visibilitychange', function () {
      running = !document.hidden;
      if (running && !reduce) loop();
    });
    seed();
    if (!reduce) loop(); else drawStatic();
  }
  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = window.innerWidth; H = window.innerHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    cv.style.width = W + 'px'; cv.style.height = H + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  function count() { return W < 600 ? 34 : 70; }
  function seed() {
    parts = [];
    var n = count();
    for (var i = 0; i < n; i++) parts.push(makePart());
  }
  function palette() {
    if (page === 'kimi') return ['0,210,190', '225,6,0', '255,255,255'];
    if (page === 'moon') return ['201,214,232', '169,213,242', '255,255,255'];
    if (page === 'damon') return ['163,36,63', '199,201,209', '120,30,50'];
    if (page === 'tom' || page === 'finale') return ['232,201,139', '240,220,170', '184,169,232'];
    if (isLight) return ['169,118,47', '198,139,78', '185,138,68'];
    return ['184,169,232', '232,201,139', '169,213,242'];
  }
  function makePart() {
    var pal = palette();
    var c = pal[Math.floor(Math.random() * pal.length)];
    if (page === 'kimi') {
      return { x: rand(-100, W), y: rand(0, H), len: rand(30, 120), sp: rand(4, 11), a: rand(.06, .22), c: c, w: rand(.6, 1.6) };
    }
    return { x: rand(0, W), y: rand(0, H), r: rand(.6, 2.2), sp: rand(.08, .4), drift: rand(-.12, .12), a: rand(.15, .6), tw: rand(0, Math.PI * 2), tws: rand(.005, .02), c: c };
  }
  function drawStatic() {
    ctx.clearRect(0, 0, W, H);
    parts.forEach(function (p) {
      ctx.beginPath(); ctx.fillStyle = 'rgba(' + p.c + ',' + (p.a * .6) + ')';
      ctx.arc(p.x, p.y, p.r || 1, 0, 7); ctx.fill();
    });
  }
  function burst(x, y) {
    if (reduce) return;
    x = x == null ? rand(W * .2, W * .8) : x;
    y = y == null ? rand(H * .15, H * .5) : y;
    var pal = palette(), c = pal[Math.floor(Math.random() * pal.length)];
    var n = 36;
    for (var i = 0; i < n; i++) {
      var ang = (Math.PI * 2 * i) / n, sp = rand(1.4, 4.2);
      bursts.push({ x: x, y: y, vx: Math.cos(ang) * sp, vy: Math.sin(ang) * sp, life: 1, c: c, r: rand(1, 2.4) });
    }
  }
  window.burst = burst;
  function loop() {
    if (!running) return;
    ctx.clearRect(0, 0, W, H);
    var i, p;
    if (page === 'kimi') {
      for (i = 0; i < parts.length; i++) {
        p = parts[i];
        ctx.strokeStyle = 'rgba(' + p.c + ',' + p.a + ')'; ctx.lineWidth = p.w;
        ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(p.x + p.len, p.y); ctx.stroke();
        p.x += p.sp; if (p.x > W + 120) { p.x = -p.len - rand(0, 200); p.y = rand(0, H); }
      }
    } else {
      for (i = 0; i < parts.length; i++) {
        p = parts[i];
        p.tw += p.tws; var a = p.a * (0.55 + 0.45 * Math.sin(p.tw));
        ctx.beginPath(); ctx.fillStyle = 'rgba(' + p.c + ',' + a + ')';
        ctx.arc(p.x, p.y, p.r, 0, 7); ctx.fill();
        p.y -= p.sp; p.x += p.drift;
        if (p.y < -6) { p.y = H + 6; p.x = rand(0, W); }
        if (p.x < -6) p.x = W + 6; if (p.x > W + 6) p.x = -6;
      }
    }
    if (page === 'moon' && Math.random() < 0.006 && shooters.length < 2) {
      shooters.push({ x: rand(W * .3, W), y: rand(0, H * .4), vx: -rand(5, 9), vy: rand(2, 4), life: 1 });
    }
    for (i = shooters.length - 1; i >= 0; i--) {
      var s = shooters[i];
      var g = ctx.createLinearGradient(s.x, s.y, s.x - s.vx * 8, s.y - s.vy * 8);
      g.addColorStop(0, 'rgba(255,255,255,' + s.life + ')'); g.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.strokeStyle = g; ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.moveTo(s.x, s.y); ctx.lineTo(s.x - s.vx * 8, s.y - s.vy * 8); ctx.stroke();
      s.x += s.vx; s.y += s.vy; s.life -= 0.02;
      if (s.life <= 0) shooters.splice(i, 1);
    }
    for (i = bursts.length - 1; i >= 0; i--) {
      var b = bursts[i];
      ctx.beginPath(); ctx.fillStyle = 'rgba(' + b.c + ',' + b.life + ')';
      ctx.arc(b.x, b.y, b.r, 0, 7); ctx.fill();
      b.x += b.vx; b.y += b.vy; b.vy += 0.03; b.vx *= 0.985; b.vy *= 0.985; b.life -= 0.018;
      if (b.life <= 0) bursts.splice(i, 1);
    }
    if (page === 'finale' && Math.random() < 0.02) burst();
    raf = requestAnimationFrame(loop);
  }

  /* ---------- page-specific touches ---------- */
  function touches() {
    if (page === 'tom') setTimeout(function () { document.body.classList.add('lb'); }, 400);
    if (page === 'finale') { finaleBonus(); if (!reduce) { setTimeout(function () { burst(); }, 500); setTimeout(function () { burst(); }, 1300); } }
  }

  /* ---------- boot ---------- */
  function boot() {
    reveals(); lightbox(); nav(); stars(); interactives(); setupCanvas(); touches();
    requestAnimationFrame(function () { document.querySelectorAll('.lines').forEach(function (l) { l.classList.add('in'); }); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
