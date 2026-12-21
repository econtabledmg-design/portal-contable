/* Selector de convenio común a todas las calculadoras.
   Uso: initConvenio({sueldo:'sue', cct:'cct', ing:'ing'}) con un <div id="conv"></div> dentro del formulario. */
window.initConvenio = function (o) {
  const box = document.getElementById('conv');
  if (!box || !window.CONVENIOS) return;
  const $ = i => document.getElementById(i);
  const fmt = n => '$ ' + Math.round(n).toLocaleString('es-AR');
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const st = document.createElement('style');
  st.textContent = '#conv{display:grid;gap:12px;border:1px solid var(--line);border-radius:12px;padding:14px}#conv h3{margin:0;font-size:15px}#conv .cvbox{display:grid;gap:8px;font-size:14px}#conv .cvl{display:flex;justify-content:space-between;gap:10px}#conv .cvl b{font-variant-numeric:tabular-nums}#conv ul{margin:0;padding-left:18px;color:var(--mute);font-size:13px}#conv .cvn{font-size:13px;color:var(--mute);margin:0}#conv .cvw{font-size:13px;border-left:3px solid var(--pink);padding:6px 10px;margin:0}#conv a{color:var(--sky)}';
  document.head.appendChild(st);
  box.innerHTML = '<h3>¿Estás en convenio? Calculá el sueldo con la escala</h3>' +
    '<label>Convenio<select id="cv"><option value="">Sin convenio / cargo mi sueldo</option>' +
    CONVENIOS.map(c => `<option value="${c.id}">${esc(c.nombre)} (${/^\d/.test(c.cct) ? 'CCT ' : ''}${esc(c.cct)})</option>`).join('') + '</select></label>' +
    '<div id="cvrest" hidden><div class="two"><label>Categoría<select id="cvcat"></select></label>' +
    '<label>Años de antigüedad<input id="cvant" type="number" min="0" max="60" value="0"></label></div>' +
    '<div id="cvadic" style="display:grid;gap:10px"></div><div class="cvbox" id="cvbox"></div></div>';
  let cur = null;
  const years = () => {
    const d = o.ing && $(o.ing) && $(o.ing).value;
    if (!d) return null;
    const [y, m, dd] = d.split('-').map(Number);
    return Math.max(0, Math.floor((new Date() - new Date(y, m - 1, dd)) / 864e5 / 365.25));
  };
  function draw() {
    const c = cur; const b = $('cvbox');
    if (!c) return;
    let h = '';
    if (c.aviso) h += `<p class="cvw">${esc(c.aviso)}</p>`;
    if (c.cats.length) {
      const k = c.cats[+$('cvcat').value] || c.cats[0];
      const s = convSueldo(c, k[1], +$('cvant').value || 0, convHoras(c, 'cva')), ad = convAdic(c, +$('cvcat').value || 0, 'cva');
      h += `<div class="cvl"><span>Básico${c.porHora ? ' (' + convHoras(c, 'cva') + ' h × ' + k[1].toLocaleString('es-AR') + ')' : ''}</span><b>${fmt(s.basico)}</b></div>`;
      if (s.ant) h += `<div class="cvl"><span>Antigüedad</span><b>${fmt(s.ant)}</b></div>`;
      if (s.pres) h += `<div class="cvl"><span>${c.porHora ? 'Asistencia' : 'Presentismo'}</span><b>${fmt(s.pres)}</b></div>`;
      ad.items.forEach(x => { h += `<div class="cvl"><span>${esc(x[0])}${x[2] ? '' : ' (no rem.)'}</span><b>${fmt(x[1])}</b></div>`; });
      h += `<div class="cvl"><span>Sueldo remunerativo estimado</span><b>${fmt(s.total + ad.rem)}</b></div>`;
      if (ad.noRem) h += `<div class="cvl"><span>Total bruto con no remunerativos</span><b>${fmt(s.total + ad.rem + ad.noRem)}</b></div>`;
      h += '<button type="button" class="sec" id="cvuse">Usar este sueldo en la calculadora</button>';
    }
    h += `<p class="cvn">${esc(c.noRemNota || '')}</p>`;
    h += `<p class="cvn">Escala: ${esc(c.mes || 'sin cargar')}. <a href="${esc(c.fuente)}" target="_blank" rel="noopener">Ver fuente</a>. Las sumas no remunerativas no se incluyen en el sueldo.${o.cct ? ' El botón también carga el promedio del convenio para el tope, estimado como promedio de los básicos de la escala: confirmalo con el tope oficial.' : ''}</p>`;
    if (c.verificar && c.verificar.length) h += '<ul>' + c.verificar.map(v => `<li>A confirmar: ${esc(v)}</li>`).join('') + '</ul>';
    b.innerHTML = h;
    const u = $('cvuse');
    if (u) u.addEventListener('click', () => {
      const k = c.cats[+$('cvcat').value] || c.cats[0];
      const s = convSueldo(c, k[1], +$('cvant').value || 0, convHoras(c, 'cva')), ad = convAdic(c, +$('cvcat').value || 0, 'cva');
      $(o.sueldo).value = Math.round(s.total + ad.rem);
      if (o.cct && $(o.cct)) $(o.cct).value = Math.round(convPromedio(c));
      $(o.sueldo).dispatchEvent(new Event('input', { bubbles: true }));
      u.textContent = 'Sueldo cargado';
      setTimeout(() => u.textContent = 'Usar este sueldo en la calculadora', 1600);
    });
  }
  $('cv').addEventListener('change', () => {
    cur = CONVENIOS.find(c => c.id === $('cv').value) || null;
    $('cvrest').hidden = !cur;
    if (!cur) return;
    $('cvcat').innerHTML = cur.cats.map((k, i) => `<option value="${i}">${esc(k[0])}</option>`).join('') || '<option>Sin escala cargada</option>';
    const y = years(); if (y !== null) $('cvant').value = y;
    $('cvadic').innerHTML = convAdicForm(cur, 'cva');
    $('cvadic').querySelectorAll('input,select').forEach(e => { e.addEventListener('input', ev => { ev.stopPropagation(); draw(); }); });
    draw();
  });
  $('cvcat').addEventListener('change', draw);
  $('cvant').addEventListener('input', draw);
  ['cv', 'cvcat', 'cvant'].forEach(i => $(i).addEventListener('input', e => e.stopPropagation()));
};
