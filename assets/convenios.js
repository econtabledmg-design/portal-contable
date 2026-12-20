/* Datos de convenios colectivos. Un solo archivo para todas las calculadoras.
   Para actualizar una escala: cambiar "mes", "fuente" y los básicos de "cats".
   verificar: lista de puntos que el contador todavía no confirmó (se muestran en pantalla).
   Fórmula del sueldo remunerativo mensual estimado:
     básico + antigüedad (antPct% del básico por año, o antFijo $ por año) + presentismo (presPct% sobre básico+antigüedad, o presSobreBasico% solo sobre el básico)
   noRem: sumas no remunerativas habituales (se informan aparte, no entran en el sueldo). */
window.CONVENIOS = [
  {
    id: 'comercio', nombre: 'Comercio', cct: '130/75', mes: 'noviembre 2026',
    fuente: 'https://calcularsueldo.com.ar/?p=16667',
    antPct: 1, presPct: 8.33,
    noRem: 120000, noRemNota: 'Suma fija de $120.000 (desde diciembre empieza a pasar al básico en cuotas de $20.000). En el convenio la antigüedad y el presentismo también se calculan sobre esta suma.',
    cats: [
      ['Maestranza A', 1233448], ['Maestranza B', 1236969], ['Maestranza C', 1249305],
      ['Administrativo A', 1246664], ['Administrativo B', 1251955], ['Administrativo C', 1257240],
      ['Administrativo D', 1273103], ['Administrativo E', 1286320], ['Administrativo F', 1305707],
      ['Cajero A', 1251069], ['Cajero B', 1257240], ['Cajero C', 1265171],
      ['Auxiliar A', 1251069], ['Auxiliar B', 1259881], ['Auxiliar C', 1288963],
      ['Auxiliar especializado A', 1261647], ['Auxiliar especializado B', 1277508],
      ['Vendedor A', 1251069], ['Vendedor B', 1277511], ['Vendedor C', 1286320], ['Vendedor D', 1305707]
    ],
    verificar: []
  },
  {
    id: 'uom', nombre: 'Metalúrgicos UOM (Rama 17, mensualizados)', cct: '260/75', mes: 'noviembre 2026',
    fuente: 'https://calcularsueldo.com.ar/?p=16718',
    antPct: 1, presPct: 0,
    noRem: 50000, noRemNota: 'Gratificación extraordinaria de $50.000 de noviembre. En diciembre rige un aumento del 4% sobre los básicos. Ingreso mínimo global de referencia: $1.187.653 (nov.) y $1.219.153 (dic.).',
    cats: [
      ['Administrativo de 1.ª', 901251.29], ['Administrativo de 2.ª', 1000218.13], ['Administrativo de 3.ª', 1154899.99], ['Administrativo de 4.ª', 1261330.39],
      ['Técnico de 1.ª', 901251.29], ['Técnico de 2.ª', 1000372.62], ['Técnico de 3.ª', 1069235.81], ['Técnico de 4.ª', 1212900.30], ['Técnico de 5.ª', 1261379.61], ['Técnico de 6.ª', 1381074.47],
      ['Auxiliar de 1.ª', 866985.94], ['Auxiliar de 2.ª', 943543.99], ['Auxiliar de 3.ª', 1073763.49]
    ],
    verificar: ['Adicional por antigüedad: se toma 1% del básico por año.', 'Los operarios jornalizados cobran por hora y no están en esta lista.']
  },
  {
    id: 'satsaid', nombre: 'TV por cable e internet SATSAID-ATVC', cct: '223/75', mes: 'noviembre 2026',
    fuente: 'https://calcularsueldo.com.ar/?p=16441',
    antFijo: 18032.61, presSobreBasico: 10,
    noRem: null, noRemNota: 'El viático general y la asignación no remunerativa del grupo ya están sumados. Desde el 1/12/2026 el aumento del 3,6% pasa a ser remunerativo.',
    adic: [
      { id: 'tit', n: 'Adicional por título', rem: true, ops: [['Sin título', 0], ['Secundario', 85361.05], ['Terciario', 170722.10]] },
      { id: 'via', n: 'Viático general', rem: false, monto: 194147, def: true }
    ],
    noRemCatN: 'Asignación no remunerativa',
    noRemCat: [64116.61, 61074.05, 57856.11, 55004.37, 52277.13, 49739.11, 47323.95, 45030.04, 42859.85, 40254.71, 38395.78, 36629.12],
    cats: [
      ['Grupo 1', 1803261.38], ['Grupo 2', 1707220.98], ['Grupo 3', 1605644.60], ['Grupo 4', 1515627.61],
      ['Grupo 5', 1429540.47], ['Grupo 6', 1349425.92], ['Grupo 7', 1273190.04], ['Grupo 8', 1200781.28],
      ['Grupo 9', 1132277.67], ['Grupo 10', 1050044.86], ['Grupo 11', 991366.39], ['Grupo 12', 935600.67]
    ],
    verificar: ['Si el viático general es remunerativo o no a efectos de la indemnización y el aguinaldo.', 'Si desde diciembre 2026 la asignación no remunerativa pasa a formar parte del básico.']
  },
  {
    id: 'tel-telecom-movil', nombre: 'Telefónicos: Telecom (Personal) móvil', cct: 'FOETRA', mes: 'octubre 2026',
    fuente: 'https://www.perfil.com/noticias/economia/paritaria-telecomunicaciones-cuanto-salario-empleados-claro-telecom-y-telefonica-octubre-a35.phtml',
    antPct: 0, presPct: 0,
    noRemNota: 'Monto = total conformado (básico + suma a cuenta + ajuste convencional). En octubre y noviembre hubo sumas extraordinarias del 3,6% que desde diciembre 2026 se incorporan a la escala.',
    cats: [['A',1530679],['B',1548866],['C',1575235],['D',1653904],['E',1706271],['F',1781327],['TO',1857763],['T1',2093702],['T2',2296376],['T3',2500958],['T4',2636170],['T5',2861597],['T6',3048665],['T7',3271141],['T8',3504195],['T9',3713700],['T10',3895627]],
    verificar: ['Adicional por antigüedad y otros adicionales del convenio: no se cargan.', 'Falta sumar el 3,6% que se incorpora en diciembre 2026.']
  },
  {
    id: 'tel-telefonica-movil', nombre: 'Telefónicos: Telefónica (Movistar) móvil', cct: 'FOETRA', mes: 'octubre 2026',
    fuente: 'https://www.perfil.com/noticias/economia/paritaria-telecomunicaciones-cuanto-salario-empleados-claro-telecom-y-telefonica-octubre-a35.phtml',
    antPct: 0, presPct: 0,
    noRemNota: 'Monto = total (básico + suma a cuenta + ajuste convencional). Desde diciembre 2026 se incorpora a la escala el 3,6% que en octubre y noviembre se pagó como suma extraordinaria.',
    cats: [['A',1530734],['B',1548809],['C',1575329],['D',1589484],['E',1641800],['F',1716767],['TO',1857744],['T1',2093736],['T2',2296376],['T3',2500928],['T4',2636252],['T5',2861717],['T6',3048620],['T7',3271115],['T8',3504222],['T9',3713661],['T10',3895644]],
    verificar: ['Adicional por antigüedad y otros adicionales del convenio: no se cargan.', 'Falta sumar el 3,6% que se incorpora en diciembre 2026.']
  },
  {
    id: 'tel-telecom-noc', nombre: 'Telefónicos: Telecom NOC', cct: 'FOETRA', mes: 'octubre 2026',
    fuente: 'https://www.perfil.com/noticias/economia/paritaria-telecomunicaciones-cuanto-salario-empleados-claro-telecom-y-telefonica-octubre-a35.phtml',
    antPct: 0, presPct: 0,
    noRemNota: 'Monto = subtotal remunerativo (básico + adicional especial). Aparte se pagan viáticos no remunerativos (NOC 3 $335.027, NOC 2 $361.352, NOC 1 $386.865) y un adicional NOC A mensual.',
    cats: [['NOC 3',2378409],['NOC 2',2566146],['NOC 1',2748059]],
    verificar: ['Adicional por antigüedad y adicional NOC A: no se cargan.', 'Falta sumar el 3,6% que se incorpora en diciembre 2026.']
  },
  {
    id: 'tel-claro', nombre: 'Telefónicos: Claro', cct: 'FOETRA', mes: 'octubre 2026',
    fuente: 'https://www.perfil.com/noticias/economia/paritaria-telecomunicaciones-cuanto-salario-empleados-claro-telecom-y-telefonica-octubre-a35.phtml',
    antPct: 0, presPct: 0,
    noRemNota: 'Monto = total conformado (básico + adicional especial), AMBA e interior.',
    cats: [['Asesor 6 horas',1288681],['Técnico 6 horas',1527417],['Asesor 8 horas',1916039],['Técnico 8 horas',2036560]],
    verificar: ['Adicional por antigüedad: no se carga.', 'Falta sumar el 3,6% que se incorpora en diciembre 2026.', 'Falta la escala de telefonía fija (CCT 201/92).']
  },
  {
    id: 'sanidad', nombre: 'Sanidad: clínicas y sanatorios FATSA', cct: '122/75', mes: 'noviembre 2026',
    fuente: 'https://hacecuentas.com/trabajo/escalas/sanidad-clinicas-122-75',
    antPct: 0, presPct: 0,
    noRem: 70000, noRemNota: 'Asignación no remunerativa de $70.000 en noviembre y diciembre ($60.000 desde enero 2027).',
    cats: [
      ['Obstetricia e instrumentación', 1451261.46], ['Enfermería de piso o consultorios externos', 1349492.40],
      ['Oficial de mantenimiento', 1312390.26], ['Personal administrativo de primera', 1277406.87]
    ],
    verificar: ['Adicional por antigüedad del convenio: todavía no se carga (cargá el sueldo de tu recibo).', 'Solo hay 4 categorías cargadas.']
  },
  {
    id: 'uocra', nombre: 'Construcción UOCRA', cct: '76/75', mes: 'noviembre 2026 (zona A)',
    fuente: 'https://www.elonce.com/uid-894487',
    porHora: true, antPct: 0, presPct: 20,
    noRem: null, noRemNota: 'Básicos por hora de la zona A. El sereno cobra $1.034.783 mensuales. Se toman 176 horas por mes (44 horas semanales) y el 20% de asistencia.',
    cats: [['Oficial especializado', 7828], ['Oficial', 6697], ['Medio oficial', 6188], ['Ayudante', 5696]],
    aviso: 'La construcción tiene un régimen propio (Ley 22.250): en lugar de indemnización y preaviso, el empleador deposita un Fondo de Cese Laboral. Esta calculadora de indemnización no aplica a obreros de la construcción.',
    verificar: ['Horas mensuales (176) y forma de cálculo del 20% de asistencia.', 'Vigencia de la Ley 22.250 tras la Ley 27.802.']
  },
  {
    id: 'gastro', nombre: 'Gastronómicos UTHGRA-FEHGRA', cct: '389/04', mes: '',
    fuente: 'https://mundoempresarial.ar/escala-salarial-gastronomicos-2026/',
    antPct: 0, presPct: 0, cats: [],
    noRemNota: 'La escala cruza la clase del establecimiento (D a Especial) con la función del trabajador (1 a 7). Todavía no está cargada: usá el sueldo de tu recibo.',
    verificar: ['Cargar la escala vigente y los adicionales (antigüedad, presentismo, alimentación).']
  }
];

window.convSueldo = function (c, basico, anios) {
  if (c.porHora) basico = basico * 176;
  const ant = c.antFijo ? c.antFijo * anios : basico * (c.antPct || 0) / 100 * anios;
  const pres = c.presSobreBasico ? basico * c.presSobreBasico / 100 : (basico + ant) * (c.presPct || 0) / 100;
  return { basico, ant, pres, total: basico + ant + pres };
};


/* Adicionales propios de cada convenio (título, viáticos, sumas por categoría). */
window.convAdicForm = function (c, p) {
  const e = s => String(s).replace(/[&<>"']/g, x => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[x]));
  return (c.adic || []).map(a => a.ops
    ? `<label>${e(a.n)}<select id="${p}${a.id}">${a.ops.map((o, i) => `<option value="${i}">${e(o[0])}${o[1] ? ' ($ ' + Math.round(o[1]).toLocaleString('es-AR') + ')' : ''}</option>`).join('')}</select></label>`
    : `<label style="display:flex;gap:10px;align-items:center"><input type="checkbox" id="${p}${a.id}" ${a.def !== false ? 'checked' : ''} style="width:22px;height:22px;min-height:0">${e(a.n)} ($ ${Math.round(a.monto).toLocaleString('es-AR')}${a.rem ? '' : ', no remunerativo'})</label>`).join('');
};
window.convAdic = function (c, ci, p) {
  const items = [], g = id => document.getElementById(p + id);
  (c.adic || []).forEach(a => {
    const el = g(a.id);
    if (a.ops) { const o = a.ops[el ? +el.value : 0] || a.ops[0]; if (o[1]) items.push([a.n + ' (' + o[0].toLowerCase() + ')', o[1], a.rem]); }
    else if ((el ? el.checked : a.def !== false) && a.monto) items.push([a.n, a.monto, a.rem]);
  });
  if (c.noRemCat && c.noRemCat[ci]) items.push([c.noRemCatN || 'Suma no remunerativa', c.noRemCat[ci], false]);
  if (c.noRem) items.push(['Suma no remunerativa', c.noRem, false]);
  return { items, rem: items.filter(x => x[2]).reduce((t, x) => t + x[1], 0), noRem: items.filter(x => !x[2]).reduce((t, x) => t + x[1], 0) };
};

window.convPromedio = function (c) {
  if (!c.cats.length) return 0;
  const b = c.cats.map(x => c.porHora ? x[1] * 176 : x[1]);
  return b.reduce((a, x) => a + x, 0) / b.length;
};
