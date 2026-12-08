// Lightbox (galerias por grupo), autoplay de vídeo só quando visível, reveal.
(() => {
  const lb = document.getElementById('lb');
  const fig = lb.querySelector('figure');
  let group = [], idx = 0;

  function render() {
    const el = group[idx];
    const cap = el.dataset.cap || '';
    const media = el.dataset.video
      ? `<video src="${el.dataset.video}" controls autoplay loop playsinline></video>`
      : el.dataset.full.includes('_full.')
        ? `<div class="long" tabindex="0"><img src="${el.dataset.full}" alt="${el.dataset.alt || ''}"></div>`
        : `<img src="${el.dataset.full}" alt="${el.dataset.alt || ''}">`;
    fig.innerHTML = media + `<figcaption>${cap} ${group.length > 1 ? `· ${idx + 1} / ${group.length}` : ''}</figcaption>`;
  }
  function open(el) {
    group = [...document.querySelectorAll(`[data-group="${el.dataset.group}"]`)];
    idx = group.indexOf(el);
    render(); lb.classList.add('on'); document.body.style.overflow = 'hidden';
    lb.querySelector('.x').focus();
  }
  function close() { lb.classList.remove('on'); fig.innerHTML = ''; document.body.style.overflow = ''; }
  function step(d) { idx = (idx + d + group.length) % group.length; render(); }

  document.addEventListener('click', e => {
    const el = e.target.closest('[data-group]');
    if (el && !lb.contains(el)) { e.preventDefault(); open(el); }
  });
  lb.querySelector('.x').onclick = close;
  lb.querySelector('.prev').onclick = () => step(-1);
  lb.querySelector('.next').onclick = () => step(1);
  lb.addEventListener('click', e => { if (e.target === lb) close(); });
  document.addEventListener('keydown', e => {
    if (!lb.classList.contains('on')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowRight') step(1);
    if (e.key === 'ArrowLeft') step(-1);
  });
  let x0 = null;
  lb.addEventListener('touchstart', e => x0 = e.touches[0].clientX, { passive: true });
  lb.addEventListener('touchend', e => {
    if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1); x0 = null;
  });

  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const vio = new IntersectionObserver(es => es.forEach(en => {
    const v = en.target;
    if (en.isIntersecting) { if (!v.src) v.src = v.dataset.src; if (!reduce) v.play().catch(() => {}); }
    else v.pause();
  }), { rootMargin: '200px' });
  document.querySelectorAll('video[data-src]').forEach(v => vio.observe(v));

  const rio = new IntersectionObserver(es => es.forEach(en => {
    if (en.isIntersecting) { en.target.classList.add('in'); rio.unobserve(en.target); }
  }), { threshold: .12 });
  document.querySelectorAll('.reveal').forEach(el => rio.observe(el));
})();
