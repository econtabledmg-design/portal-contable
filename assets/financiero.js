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
