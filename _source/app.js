(function () {
  const stage = document.getElementById('stage');
  const slides = [...document.querySelectorAll('.slide')];
  const STATIC = /[?&]static=1/.test(location.search);
  const RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  let startAt = (location.hash.match(/^#(\d+)$/) || [])[1];
  if (!startAt && location.hash.length > 1) { const t = document.querySelector('.slide.' + CSS.escape(location.hash.slice(1))); if (t) startAt = +t.dataset.i + 1; }
  let cur = -1, busy = false;
  function fit() { const s = Math.min(innerWidth / 1920, innerHeight / 1080); stage.style.transform = `translate(-50%,-50%) scale(${s})`; }
  addEventListener('resize', fit); fit();

  const fmt = (v, dec, sep) => { let s = Number(v).toFixed(dec); if (sep) s = Number(s).toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec }); return s; };
  function finalState(sl) {
    sl.querySelectorAll('[data-count]').forEach(el => { const t = parseFloat(el.dataset.count), d = +(el.dataset.dec || 0); el.textContent = fmt(t, d, el.dataset.sep) + (el.dataset.suf || ''); });
    sl.querySelectorAll('[data-w]').forEach(el => { el.style.width = (parseFloat(el.dataset.w) / 100 * 420) + 'px'; });
    sl.querySelectorAll('[data-wpx]').forEach(el => { el.style.width = el.dataset.wpx + 'px'; });
    sl.querySelectorAll('.mk').forEach(el => { el.style.right = el.dataset.r + 'px'; el.style.opacity = 1; });
  }
  const CARD_SEL = '.x5pil .pcol,.x5apps .aptile,.x5who>div,.x5rh>div,.x3goals .gl,.x4kpi .kp,.x4jour .jc,.x3tasks .tk,.x3team .tm,.x3std .sc,.x3su .s,.x4ch .c,.x4sat .sa,.x3imp .im,.x3inn .in,.x4rc,.cm,.pftile,.hicard,.pfben,.pfo,.gcard,.cstep,.initv,.mem,.ptile,.medal,.nx,.pfqr,.sd-val,.sd-tr,.sd-st,.sd-tm,.sd-pl,.sd-pil,.sd-ms,.sd-iv,.sd-ev,.sd-su,.sd-fc';
  document.querySelectorAll(CARD_SEL).forEach(el => { el.classList.add('fxcard'); el.dataset.a = 'card'; el.dataset.t0 = el.style.transform || ''; });
  function animateIn(sl) {
    const items = [...sl.querySelectorAll('[data-a]')];
    if (STATIC || RM || !window.gsap) { items.forEach(e => { e.style.opacity = 1; }); finalState(sl); return; }
    const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });
    items.forEach((el, i) => {
      const t = 0.15 + i * 0.07, a = el.dataset.a;
      if (a === 'up') tl.fromTo(el, { opacity: 0, y: 46 }, { opacity: 1, y: 0, duration: .9 }, t);
      else if (a === 'zoom') tl.fromTo(el, { opacity: 0, scale: .86 }, { opacity: 1, scale: 1, duration: 1.1, ease: 'expo.out' }, t);
      else if (a === 'card') tl.fromTo(el, { opacity: 0, y: 70, rotationX: -32, scale: .94, filter: 'blur(8px)', transformPerspective: 1300, transformOrigin: '50% 100%' }, { opacity: 1, y: 0, rotationX: 0, scale: 1, filter: 'blur(0px)', duration: 1.15, ease: 'expo.out', clearProps: 'transform,filter', onComplete: () => { if (el.dataset.t0) el.style.transform = el.dataset.t0; el.classList.add('lit'); } }, 0.25 + i * 0.06);
      else if (a === 'pop') tl.fromTo(el, { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: .7, ease: 'back.out(2.4)', clearProps: 'transform' }, 0.9 + (el.parentNode ? [...el.parentNode.querySelectorAll('[data-a=pop]')].indexOf(el) : 0) * 0.22);
      else if (a === 'rib') tl.fromTo(el, { opacity: 0, x: -160, clipPath: 'inset(0 0 0 100%)' }, { opacity: 1, x: 0, clipPath: 'inset(0 0 0 0%)', duration: 1, ease: 'expo.out', clearProps: 'transform,clipPath' }, .5 + [...el.parentNode.children].indexOf(el) * .16);
      else if (a === 'row') tl.fromTo(el, { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: .7, ease: 'power3.out', clearProps: 'transform' }, .45 + (+el.style.getPropertyValue('--i') || 0) * .12);
      else if (a === 'wipe') tl.fromTo(el, { opacity: 1, clipPath: 'inset(0 0 0 100%)' }, { opacity: 1, clipPath: 'inset(0 0 0 0%)', duration: 1.4, ease: 'power3.inOut', clearProps: 'clipPath' }, .35);
      else if (a === 'q') tl.fromTo(el, { opacity: 0, x: 140 * (+el.dataset.qx || 0), y: 110 * (+el.dataset.qy || 0), scale: .82 }, { opacity: 1, x: 0, y: 0, scale: 1, duration: 1.3, ease: 'expo.out', clearProps: 'transform' }, 0.35 + i * 0.05);
      else tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: 1.0 }, t);
    });
    // animated report page: blocks build the page
    sl.querySelectorAll('.pgv').forEach(pv => {
      const bl = [...pv.querySelectorAll('.pgb')], veil = pv.querySelector('.pgveil'), full = pv.querySelector('.pgfull img');
      tl.fromTo(pv, { opacity: 0, y: 40, rotationX: 8, transformPerspective: 1600 }, { opacity: 1, y: 0, rotationX: 0, duration: 1, ease: 'expo.out', clearProps: 'transform' }, .05);
      if (full) tl.fromTo(full, { scale: 1.25, opacity: 0 }, { scale: 1.02, opacity: 1, duration: 1.8, ease: 'expo.out', clearProps: 'transform' }, .2);
      if (veil) { tl.set(veil, { opacity: 1 }, 0); tl.to(veil, { opacity: 0, duration: .8 }, .5 + bl.length * .14 + .6); }
      bl.forEach((b, j) => {
        const k = b.dataset.k, t = .4 + j * .14;
        if (k === 'hdr') tl.fromTo(b, { y: -60, opacity: 0 }, { y: 0, opacity: 1, duration: .8, ease: 'expo.out', clearProps: 'transform' }, .2);
        else if (k === 'ftr') tl.fromTo(b, { y: 50, opacity: 0 }, { y: 0, opacity: 1, duration: .8, ease: 'expo.out', clearProps: 'transform' }, t);
        else if (k === 'big') tl.fromTo(b, { clipPath: 'inset(0 0 100% 0)', opacity: 1, scale: .98 }, { clipPath: 'inset(0 0 0% 0)', scale: 1, duration: 1.3, ease: 'power3.inOut', clearProps: 'transform,clipPath' }, t);
        else tl.fromTo(b, { opacity: 0, y: 26, scale: .9, filter: 'blur(6px)' }, { opacity: 1, y: 0, scale: 1, filter: 'blur(0px)', duration: .75, ease: 'back.out(1.6)', clearProps: 'transform,filter' }, t);
      });
    });
    sl.querySelectorAll('[data-grow]').forEach(el => { tl.fromTo(el, { scaleY: 0, scaleX: 0 }, { scaleY: 1, scaleX: 1, duration: 1.4, ease: 'power2.inOut' }, .5); });
    sl.querySelectorAll('[data-draw]').forEach((el, i) => { const L = el.getTotalLength(); const keep = el.getAttribute('stroke-dasharray'); tl.fromTo(el, { strokeDasharray: L, strokeDashoffset: L }, { strokeDashoffset: 0, duration: i ? 1.6 : 1.4, ease: 'power2.inOut', onComplete: () => { if (keep) { el.style.strokeDasharray = ''; el.setAttribute('stroke-dasharray', keep); el.style.strokeDashoffset = ''; } } }, i ? 2.2 : .7); });
    sl.querySelectorAll('[data-count]').forEach((el) => {
      const t = parseFloat(el.dataset.count), d = +(el.dataset.dec || 0), o = { v: 0 };
      tl.to(o, { v: t, duration: 1.8, ease: 'power2.out', onUpdate: () => { el.textContent = fmt(o.v, d, el.dataset.sep) + (el.dataset.suf || ''); }, onComplete: () => { el.textContent = fmt(t, d, el.dataset.sep) + (el.dataset.suf || ''); } }, .35);
    });
    sl.querySelectorAll('[data-w]').forEach(el => { tl.fromTo(el, { width: 0 }, { width: (parseFloat(el.dataset.w) / 100 * 420), duration: 1.4, ease: 'power3.out' }, .6); });
    sl.querySelectorAll('[data-wpx]').forEach(el => { tl.fromTo(el, { width: 0 }, { width: +el.dataset.wpx, duration: 1.4, ease: 'power3.out' }, .8); });
    sl.querySelectorAll('.mk').forEach((el, i) => { tl.fromTo(el, { right: 120, opacity: 0 }, { right: +el.dataset.r, opacity: 1, duration: 1.8, ease: 'power3.inOut' }, .4 + i * .15); });
    sl.querySelectorAll('.nd1,.nd2').forEach((el, i) => { tl.fromTo(el, { rotate: -66 - i * 3 }, { rotate: 0, duration: 1.8, ease: 'elastic.out(1,.6)' }, .5 + i * .15); });
  }
  function go(n) {
    if (n < 0 || n >= slides.length || n === cur || busy) return;
    const prev = slides[cur], next = slides[n];
    busy = !STATIC;
    next.classList.add('active');
    next.querySelectorAll('.kb').forEach(k => { k.style.animation = 'none'; k.offsetHeight; k.style.animation = ''; });
    if (prev) { prev.classList.remove('active'); prev.classList.add('leaving'); }
    if (!STATIC && !RM && window.gsap) {
      next.querySelectorAll('[data-a]').forEach(e => e.style.opacity = 0);
      gsap.fromTo(next, { opacity: 0, scale: 1.04 }, { opacity: 1, scale: 1, duration: .8, ease: 'power2.out', onComplete: () => { if (prev) prev.classList.remove('leaving'); busy = false; } });
      animateIn(next);
    } else { next.style.opacity = 1; if (prev) prev.classList.remove('leaving'); animateIn(next); busy = false; }
    if (prev) prev.querySelectorAll('.pgv.focus').forEach(p => { p.classList.remove('focus'); p.querySelector('.pgk').style.transform = ''; });
    if (prev) prev.querySelectorAll('.lit').forEach(e => e.classList.remove('lit'));
    if (prev) prev.querySelectorAll('video').forEach(v => { try { v.pause(); } catch (e) {} });
    next.querySelectorAll('video').forEach(v => { try { v.currentTime = 0; if (!STATIC) { const pr = v.play(); if (pr) pr.catch(() => {}); } } catch (e) {} });
    [n - 1, n, n + 1, n + 2].forEach(k => { if (slides[k]) slides[k].querySelectorAll('img.lz[data-src]').forEach(im => { im.src = im.dataset.src; im.removeAttribute('data-src'); }); });
    cur = n; armAuto();
    document.body.style.background = next.classList.contains('dark') || next.classList.contains('bg-ink') ? '#0B3B39' : '#FEFAEE';
    document.querySelector('#prog i').style.width = ((n + 1) / slides.length * 100) + '%';
    document.getElementById('cnt').textContent = (n + 1) + ' / ' + slides.length;
    history.replaceState(null, '', '#' + (n + 1));
  }
  addEventListener('keydown', e => {
    const LB = document.getElementById('lb'); if (LB && LB.classList.contains('on')) { if (e.key === 'Escape' || e.key === ' ' || e.key === 'Enter') { LB.classList.remove('on'); e.preventDefault(); } return; }
    if (['ArrowLeft', 'ArrowDown', 'PageDown', ' ', 'Enter'].includes(e.key)) { e.preventDefault(); go(cur + 1); }
    else if (['ArrowRight', 'ArrowUp', 'PageUp', 'Backspace'].includes(e.key)) { e.preventDefault(); go(cur - 1); }
    else if (e.key === 'Home' || e.code === 'KeyW') restart(); else if (e.key === 'End') go(slides.length - 1);
    else if (e.code === 'KeyA') toggleAuto();
    else if (e.key === 'f' || e.key === 'F' || e.key === 'ب') { document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen(); }
  });
  function restart() { busy = false; go(0); }
  // autoplay (optional, off by default)
  let auto = false, timer = null; const ab = document.getElementById('auto');
  function armAuto() { clearTimeout(timer); if (!auto || cur >= slides.length - 1) return; const d = +(slides[cur].dataset.dur || 25); timer = setTimeout(() => { busy = false; go(cur + 1); }, d * 1000); }
  function toggleAuto() { auto = !auto; ab.classList.toggle('on', auto); ab.textContent = auto ? '❚❚ إيقاف' : '▶ تلقائي'; armAuto(); }
  ab.addEventListener('click', e => { e.stopPropagation(); toggleAuto(); });
  // report viewer (initiative PDFs)
  const lb = document.createElement('div'); lb.id = 'lb'; lb.innerHTML = '<img alt="">'; document.body.appendChild(lb);
  lb.addEventListener('click', e => { e.stopPropagation(); lb.classList.remove('on'); });
  document.querySelectorAll('.rview').forEach(v => {
    const n = +v.dataset.n, key = v.dataset.rep, img = v.querySelector('.rimg'); let pg = 1;
    const pad = x => String(x).padStart(2, '0');
    function show(p, dir) {
      p = Math.max(1, Math.min(n, p)); if (p === pg && img.src) return; const old = pg; pg = p;
      const src = `img/rep/${key}/p-${pad(p)}.jpg`;
      if (window.gsap && !STATIC && !RM) { gsap.to(img, { opacity: 0, x: (p > old ? -40 : 40), duration: .18, onComplete: () => { img.src = src; gsap.fromTo(img, { opacity: 0, x: (p > old ? 40 : -40) }, { opacity: 1, x: 0, duration: .35, ease: 'power2.out' }); } }); }
      else img.src = src;
      v.querySelector('.rcur').textContent = pad(p);
      v.querySelector('.rfill').style.width = (p / n * 100) + '%';
      v.querySelectorAll('[data-rp]').forEach(c => c.classList.toggle('on', +c.dataset.rp === p));
      if (p < n) { const pre = new Image(); pre.src = `img/rep/${key}/p-${pad(p + 1)}.jpg`; }
    }
    v.querySelectorAll('[data-rp]').forEach(c => c.addEventListener('click', e => { e.stopPropagation(); show(+c.dataset.rp); }));
    v.querySelectorAll('[data-rnav]').forEach(c => c.addEventListener('click', e => { e.stopPropagation(); show(pg + (+c.dataset.rnav)); }));
    const zoom = e => { e.stopPropagation(); lb.querySelector('img').src = `img/rep/${key}/p-${pad(pg)}.jpg`; lb.classList.add('on'); };
    v.querySelector('.rpage').addEventListener('click', zoom); v.querySelector('[data-rzoom]').addEventListener('click', zoom);
  });
  document.querySelectorAll('[data-lb]').forEach(el => el.addEventListener('click', e => { e.stopPropagation(); lb.querySelector('img').src = el.dataset.lb; lb.classList.add('on'); }));
  // growing lines
  document.querySelectorAll('.pgv').forEach(pv => {
    const k = pv.querySelector('.pgk');
    pv.addEventListener('click', e => {
      e.stopPropagation();
      if (pv.classList.contains('focus')) { pv.classList.remove('focus'); k.style.transform = ''; return; }
      const W = pv.clientWidth, H = pv.clientHeight; let bx = 0, by = 0, bw = W, bh = H;
      const b = e.target.closest('.pgb');
      if (b) { bx = b.offsetLeft; by = b.offsetTop; bw = b.offsetWidth; bh = b.offsetHeight; }
      else { const r = pv.getBoundingClientRect(), sc = r.width / W; const cx = (e.clientX - r.left) / sc, cy = (e.clientY - r.top) / sc; bw = W / 2.2; bh = H / 2.2; bx = cx - bw / 2; by = cy - bh / 2; }
      const s = Math.max(1.2, Math.min(2.8, .9 * W / bw, .9 * H / bh));
      let tx = W / 2 - s * (bx + bw / 2), ty = H / 2 - s * (by + bh / 2);
      tx = Math.min(0, Math.max(W - s * W, tx)); ty = Math.min(0, Math.max(H - s * H, ty));
      k.style.transform = `translate(${tx}px,${ty}px) scale(${s})`; pv.classList.add('focus');
    });
  });
  // beneficiary filter on the platforms index
  document.querySelectorAll('[data-filter]').forEach(ch => ch.addEventListener('click', e => {
    e.stopPropagation(); const f = ch.dataset.filter, wrap = ch.closest('.slide'), grid = wrap.querySelector('.pfgrid');
    wrap.querySelectorAll('[data-filter]').forEach(c => c.classList.toggle('on', c === ch));
    grid.classList.toggle('filtered', !!f);
    grid.querySelectorAll('.pftile').forEach(t => t.classList.toggle('hit', !!f && t.dataset.ben.split('|').includes(f)));
  }));
  document.addEventListener('click', e => {
    const g = e.target.closest('[data-go]');
    if (g) { const t = document.querySelector('.slide.' + g.dataset.go); if (t) { busy = false; return go(+t.dataset.i); } }
    if (e.clientX > innerWidth * 0.75) go(cur - 1); else go(cur + 1);
  });
  document.addEventListener('contextmenu', e => { e.preventDefault(); go(cur - 1); });
  window.__go = go;
  go(startAt ? Math.min(slides.length - 1, Math.max(0, startAt - 1)) : 0);
})();
