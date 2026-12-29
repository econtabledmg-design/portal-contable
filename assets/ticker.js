/* Barra de cotizaciones debajo del encabezado. Lee data/mercado.json (lo genera tools/mercado.py). */
(function () {
  const me = document.currentScript;
  const base = (me && me.getAttribute('src') || '').replace(/assets\/ticker\.js.*$/, '');
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const f2 = n => n.toLocaleString('es-AR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const val = i => i.fmt === 'pct' ? f2(i.v) + '%' : i.fmt === 'pb' ? Math.round(i.v).toLocaleString('es-AR') + ' pb' : '$ ' + f2(i.v);
  const st = document.createElement('style');
  st.textContent = `.tk{background:#081C36;color:#fff;border-bottom:1px solid #1A4BA8;overflow:hidden;position:relative;font-size:14px}
.tk .tr{display:flex;width:max-content;animation:tkm var(--dur,60s) linear infinite}
.tk:hover .tr,.tk:focus-within .tr,.tk.p .tr{animation-play-state:paused}
.tk .it{display:flex;gap:6px;align-items:baseline;padding:9px 18px;white-space:nowrap;border-right:1px solid rgba(255,255,255,.12)}
.tk .it span{color:#A9C8FF}.tk .it b{font-variant-numeric:tabular-nums;font-weight:600}
.tk .up{color:#7be0a0}.tk .dn{color:#ff9a8a}.tk small{font-size:12px}
@keyframes tkm{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.tk{overflow-x:auto}.tk .tr{animation:none}}`;
  document.head.appendChild(st);
  const bar = document.createElement('div');
  bar.className = 'tk';
  bar.setAttribute('aria-label', 'Cotizaciones del día');
  const header = document.querySelector('header');
  (header ? header.after(bar) : document.body.prepend(bar));
  bar.addEventListener('click', () => bar.classList.toggle('p'));
  fetch(base + 'data/mercado.json', { cache: 'no-cache' }).then(r => r.ok ? r.json() : null).then(d => {
    if (!d || !d.items || !d.items.length) { bar.remove(); return; }
    const html = d.items.filter(i => i.tk !== false).map(i => {
      const v = i.var;
      const flecha = v == null || Math.abs(v) < 0.005 ? '' : `<small class="${v > 0 ? 'up' : 'dn'}">${v > 0 ? '▲' : '▼'} ${f2(Math.abs(v))}${i.fmt === 'pct' ? ' pp' : '%'}</small>`;
      return `<div class="it"><span>${esc(i.n)}</span><b>${val(i)}</b>${flecha}</div>`;
    }).join('');
    bar.innerHTML = `<div class="tr" style="--dur:${Math.max(30, d.items.length * 5)}s">${html}${html}</div>`;
  }).catch(() => bar.remove());
})();
