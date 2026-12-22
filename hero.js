// Topo: a cada passo, os formatos de uma marca. Pausa no hover, no foco, fora da tela e no botão.
(() => {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -6% 0px' });
  document.querySelectorAll('.rv').forEach(el => io.observe(el));

  // showreels: capa limpa com botao de play; os controles do navegador so aparecem ao tocar
  const reels = [...document.querySelectorAll('.reels video')];
  reels.forEach(v => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'play'; b.setAttribute('aria-label', 'Play ' + v.getAttribute('aria-label').toLowerCase());
    b.innerHTML = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5l7 4.5-7 4.5z" fill="currentColor"/></svg>';
    v.controls = false; v.after(b);
    const start = () => { b.remove(); v.controls = true; v.focus({ preventScroll: true }); v.play().catch(() => {}); };
    b.onclick = start;
    v.addEventListener('click', () => { if (!v.controls) start(); });
    v.addEventListener('play', () => reels.forEach(o => { if (o !== v) o.pause(); }));
  });

  const stage = document.getElementById('stage'), now = document.getElementById('now');
  const sets = [...stage.querySelectorAll('.set')], bars = [...now.querySelectorAll('.bars button')];
  const link = now.querySelector('a'), btn = now.querySelector('.pause');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const STEP = 5200;
  let cur = 0, t0 = performance.now(), gone = 0, hold = false, seen = true, paused = reduce, req = 0;

  const load = i => Promise.all([...sets[i].querySelectorAll('img')].map(im => {
    if (im.dataset.src) { im.src = im.dataset.src; delete im.dataset.src; }
    return im.decode().catch(() => {});
  }));
  async function show(i) {
    const id = ++req; gone = 0;
    await load(i); if (id !== req) return;
    sets.forEach((s, n) => {
      const on = n === i; s.classList.toggle('on', on);
      if (on) { s.removeAttribute('tabindex'); s.removeAttribute('aria-hidden'); } else { s.tabIndex = -1; s.setAttribute('aria-hidden', 'true'); }
    });
    bars.forEach((b, n) => { b.classList.toggle('on', n === i); b.firstChild.style.transform = ''; });
    link.textContent = sets[i].dataset.name; link.href = sets[i].getAttribute('href');
    cur = i; gone = 0; load((i + 1) % sets.length);
  }
  const sync = () => { btn.setAttribute('aria-pressed', paused); btn.setAttribute('aria-label', paused ? 'Play slideshow' : 'Pause slideshow'); };
  btn.onclick = () => { paused = !paused; sync(); };
  bars.forEach((b, i) => b.onclick = () => show(i));
  for (const el of [stage, now]) {
    el.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') hold = true; });
    el.addEventListener('pointerleave', () => hold = false);
    el.addEventListener('focusin', e => { if (e.target.matches(':focus-visible')) hold = true; });
    el.addEventListener('focusout', () => hold = false);
  }
  new IntersectionObserver(es => seen = es[0].isIntersecting).observe(stage);

  // paralaxe leve com o mouse
  let mx = 0, my = 0, x = 0, y = 0;
  if (!reduce && matchMedia('(hover:hover)').matches) addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; }, { passive: true });

  function tick(t) {
    const dt = Math.min(t - t0, 100); t0 = t;
    if (seen) {
      x += (mx - x) * .06; y += (my - y) * .06;
      stage.style.setProperty('--mx', x.toFixed(4)); stage.style.setProperty('--my', y.toFixed(4));
      if (!paused && !hold) {
        gone += dt; bars[cur].firstChild.style.transform = `scaleX(${Math.min(gone / STEP, 1)})`;
        if (gone >= STEP) show((cur + 1) % sets.length);
      }
    }
    requestAnimationFrame(tick);
  }
  sync(); addEventListener('load', () => load(1)); requestAnimationFrame(tick);
})();
