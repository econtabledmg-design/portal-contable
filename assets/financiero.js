/* Ayudas comunes para las calculadoras financieras. Los datos los genera el agente de datos (tools/actualizar_datos.py) en /data. */
window.FIN = {
  cache: {},
  async load(nombre) {
    if (this.cache[nombre]) return this.cache[nombre];
    try {
      const r = await fetch('../data/' + nombre, { cache: 'no-cache' });
      if (!r.ok) throw new Error(r.status);
      return (this.cache[nombre] = await r.json());
    } catch (e) { return (this.cache[nombre] = null); }
  },
  mensual: tea => Math.pow(1 + tea / 100, 1 / 12) - 1,
  cuota: (M, i, n) => i ? M * i / (1 - Math.pow(1 + i, -n)) : M / n,
  pct: n => n.toLocaleString('es-AR', { maximumFractionDigits: 2 }) + '%',
  esc: s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])),
  fecha: f => { if (!f) return ''; const [y, m, d] = String(f).slice(0, 10).split('-'); return `${d}/${m}/${y}`; },
  /* Rellena un <select> con líneas de préstamo (ordenadas por CFT) filtradas por plazo y moneda. */
  fillLineas(sel, filas, { plazo = 0, mon = null, max = 60 } = {}) {
    if (!sel.dataset.w) { sel.dataset.w = 1; sel.addEventListener('change', () => sel.dataset.touched = 1); }
    const prev = sel.value;
    const vis = new Set();
    const ok = filas.filter(f => (!plazo || !f.plazo || f.plazo >= plazo) && (!mon || f.mon === mon)).filter(f => { const k = f.banco + f.tea + f.cft + f.ben; return !vis.has(k) && vis.add(k); }).slice(0, max);
    sel.innerHTML = '<option value="">Usar mi propia tasa</option>' + ok.map((f, i) =>
      `<option value="${filas.indexOf(f)}">${this.esc(f.banco)} · TEA ${this.pct(f.tea)} · CFT ${this.pct(f.cft)}</option>`).join('');
    if ((prev !== '' || sel.dataset.touched) && [...sel.options].some(o => o.value === prev)) sel.value = prev;
    else if (ok.length) sel.value = String(filas.indexOf(ok[0]));
    return ok;
  }
};

/* Selector en dos pasos: banco (todos, por orden alfabético) y línea de ese banco. */
FIN.norm = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
FIN.q = () => { const e = document.getElementById('q'); return e ? FIN.norm(e.value.trim()) : ''; };
FIN.ok = (f, plazo, mon) => (!plazo || !f.plazo || f.plazo >= plazo) && (!mon || f.mon === mon);
FIN.ranking = function (filas, plazo, mon) {
  const best = {};
  filas.forEach(f => { if (FIN.ok(f, plazo, mon) && (!best[f.banco] || f.cft < best[f.banco].cft)) best[f.banco] = f; });
  return Object.values(best).sort((a, b) => a.cft - b.cft);
};
FIN.bancos = function (bco, lin, filas, plazo, mon) {
  if (!bco.dataset.w) { bco.dataset.w = 1; bco.addEventListener('change', () => { bco.dataset.touched = 1; lin.dataset.touched = ''; }); lin.addEventListener('change', () => lin.dataset.touched = 1); }
  const rk = FIN.ranking(filas, plazo, mon);
  const q = FIN.q();
  const nombres = rk.map(f => f.banco).filter(n => !q || FIN.norm(n).includes(q)).sort((a, b) => a.localeCompare(b, 'es'));
  const prev = bco.value;
  bco.innerHTML = '<option value="">Usar mi propia tasa</option>' + nombres.map(n => `<option>${FIN.esc(n)}</option>`).join('');
  if ((prev !== '' || bco.dataset.touched) && nombres.includes(prev)) bco.value = prev;
  else if (q && nombres.length) bco.value = (rk.find(f => nombres.includes(f.banco)) || {}).banco;
  else if (!bco.dataset.touched && rk.length) bco.value = rk[0].banco;
  else bco.value = '';
  const lineas = [], vis = new Set();
  filas.forEach((f, i) => { if (f.banco === bco.value && FIN.ok(f, plazo, mon)) { const k = f.linea + f.tea + f.cft + f.ben; if (!vis.has(k)) { vis.add(k); lineas.push([i, f]); } } });
  lineas.sort((a, b) => a[1].cft - b[1].cft);
  const lp = lin.value;
  lin.innerHTML = lineas.map(([i, f]) => `<option value="${i}">${FIN.esc(f.linea || 'Línea')} · ${FIN.esc(f.ben || '')} · ${f.cft < 0 ? "TEA " + FIN.pct(f.tea) : "CFT " + FIN.pct(f.cft)}</option>`).join('');
  if (lin.dataset.touched && lineas.some(([i]) => String(i) === lp)) lin.value = lp;
  lin.closest('label').hidden = !lineas.length;
  return { rk, linea: lineas.length ? filas[+lin.value] : null };
};
FIN.tabla = function (rk, cuotaDe, etiqueta, abiertos = 10) {
  const q = FIN.q();
  if (q) { rk = rk.filter(f => FIN.norm(f.banco).includes(q)); abiertos = rk.length; }
  if (!rk.length) return '<div class="warn">Ningún banco coincide con la búsqueda.</div>';
  const fila = f => `<div class="row"><b>${FIN.esc(f.banco)}</b><span class="v">${cuotaDe(f)}</span><em>CFT ${FIN.pct(f.cft)} · ${FIN.esc(f.ben || '')}</em></div>`;
  return `<div class="rows"><div class="row"><b>${etiqueta} (${rk.length} bancos)</b><span></span></div>${rk.slice(0, abiertos).map(fila).join('')}${rk.length > abiertos ? `<details><summary style="cursor:pointer;padding:12px 0;color:var(--sky)">Ver los ${rk.length} bancos</summary>${rk.slice(abiertos).map(fila).join('')}</details>` : ''}</div>`;
};
