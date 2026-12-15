// The dot tracks the latest event. Only the ring has inertia.
(() => {
  const enabled = matchMedia('(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)');
  const ring = document.createElement('i');
  const dot = document.createElement('i');
  ring.className = 'cursor-circle';
  dot.className = 'cursor-dot';
  document.body.append(ring, dot);
  let x, y, tx, ty, last, frame = 0;
  function hide() {
    cancelAnimationFrame(frame);
    frame = 0;
    x = undefined;
    ring.hidden = dot.hidden = true;
  }
  function draw(now) {
    // Exponential smoothing keeps the same response time at different refresh rates.
    const weight = 1 - Math.exp(-Math.max(0,now-last)/52);
    last = now;
    x += (tx-x)*weight;
    y += (ty-y)*weight;
    const moving = Math.hypot(tx-x,ty-y) > .1;
    if (!moving) { x = tx; y = ty; }
    dot.style.transform = 'translate3d('+tx+'px,'+ty+'px,0)';
    ring.style.transform = 'translate3d('+x+'px,'+y+'px,0)';
    ring.hidden = dot.hidden = false;
    frame = moving ? requestAnimationFrame(draw) : 0;
  }
  hide();
  addEventListener('pointermove', e => {
    if (!enabled.matches || e.pointerType !== 'mouse') return hide();
    tx = e.clientX;
    ty = e.clientY;
    if (x === undefined) { x = tx; y = ty; }
    if (!frame) {
      last = performance.now()-8;
      frame = requestAnimationFrame(draw);
    }
  }, {passive:true});
  document.documentElement.addEventListener('pointerleave',hide);
  addEventListener('blur',hide);
  document.addEventListener('visibilitychange',hide);
  enabled.addEventListener('change',hide);
})();
