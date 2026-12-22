/* Datos de convenios colectivos. Un solo archivo para todas las calculadoras.
   Para actualizar una escala: cambiar "mes", "fuente" y los básicos de "cats".
   verificar: lista de puntos que el contador todavía no confirmó (se muestran en pantalla).
   Fórmula del sueldo remunerativo mensual estimado:
     básico + antigüedad (antPct% del básico por año, o antFijo $ por año) + presentismo (presPct% sobre básico+antigüedad, o presSobreBasico% solo sobre el básico)
   noRem: sumas no remunerativas habituales (se informan aparte, no entran en el sueldo). */
window.CONVENIOS = [
  {
    id: 'comercio', nombre: 'Comercio', cct: '130/75', mes: 'diciembre 2026',
    fuente: 'https://tributum.news/wp-content/uploads/2026/10/Planillas-Paritarias-OCT26-Firmadas.pdf',
    antPct: 1, presPct: 8.33,
    noRem: 100000, noRemNota: 'Suma fija de $100.000 en diciembre. Baja $20.000 por mes hasta mayo de 2027, a medida que pasa al básico (en enero, $80.000). En el convenio la antigüedad y el presentismo también se calculan sobre esta suma.',
    cats: [
      ['Maestranza A', 1278222], ['Maestranza B', 1281807], ['Maestranza C', 1294369],
      ['Administrativo A', 1291680], ['Administrativo B', 1297068], ['Administrativo C', 1302449],
      ['Administrativo D', 1318603], ['Administrativo E', 1332061], ['Administrativo F', 1351804],
      ['Cajero A', 1296165], ['Cajero B', 1302449], ['Cajero C', 1310526],
      ['Auxiliar A', 1296165], ['Auxiliar B', 1305139], ['Auxiliar C', 1334754],
      ['Auxiliar especializado A', 1306938], ['Auxiliar especializado B', 1323088],
      ['Vendedor A', 1296165], ['Vendedor B', 1323091], ['Vendedor C', 1332061], ['Vendedor D', 1351804]
    ],
    verificar: []
  },
  {
    id: 'uom', nombre: 'Metalúrgicos UOM (Rama 17, mensualizados)', cct: '260/75', mes: 'diciembre 2026',
    fuente: 'https://jorgevega.com.ar/pdfs/uom/2026-08-14/planillas.pdf',
    antPct: 1, presPct: 0,
    noRem: 40000, noRemNota: 'Gratificación extraordinaria de $40.000 en diciembre y enero. En enero los básicos suben otro 2%. Ingreso mínimo global de referencia: $1.219.153 (dic.) y $1.242.469 (ene.).',
    cats: [
      ['Administrativo de 1.ª', 937301.34], ['Administrativo de 2.ª', 1040226.86], ['Administrativo de 3.ª', 1201095.99], ['Administrativo de 4.ª', 1311783.60],
      ['Técnico de 1.ª', 937301.34], ['Técnico de 2.ª', 1040387.53], ['Técnico de 3.ª', 1112005.25], ['Técnico de 4.ª', 1261416.31], ['Técnico de 5.ª', 1311834.80], ['Técnico de 6.ª', 1436317.45],
      ['Auxiliar de 1.ª', 901665.38], ['Auxiliar de 2.ª', 981285.75], ['Auxiliar de 3.ª', 1116714.03]
    ],
    verificar: ['Adicional por antigüedad: se toma 1% del básico por año.', 'Los operarios que cobran por hora están en el otro convenio UOM de la lista.']
  },
  {
    id: 'uom-hora', nombre: 'Metalúrgicos UOM (Rama 17, operarios por hora)', cct: '260/75', mes: 'diciembre 2026',
    fuente: 'https://jorgevega.com.ar/pdfs/uom/2026-08-14/planillas.pdf',
    porHora: true, horas: 200, antPct: 1, presPct: 0,
    noRem: 40000, noRemNota: 'Se toman 200 horas por mes (48 semanales): cambialas por las de tu recibo. Gratificación extraordinaria de $40.000 en diciembre y enero. La antigüedad es 1% del valor hora por año (art. 27 del convenio). En enero los básicos suben otro 2%. Ingreso mínimo global de referencia: $1.219.153 (dic.) y $1.242.469 (ene.).',
    cats: [
      ['Ingresante', 4852.02],
      ['Operario calificado', 5256.19],
      ['Medio oficial', 5664.91],
      ['Operario especializado', 6060.15],
      ['Operario especializado múltiple', 6406.81],
      ['Oficial', 6702.88],
      ['Oficial múltiple', 7220.05],
      ['Operador CNC: oficial superior', 7220.05],
      ['Operador CNC: oficial múltiple superior', 7726.04],
      ['Foguista con patente de 3.ª', 6406.81],
      ['Foguista con patente de 2.ª', 6702.88],
      ['Foguista con patente de 1.ª', 7236.25],
      ['Chofer con registro de carga', 6406.81],
      ['Chofer con registro profesional', 6702.88],
      ['Chofer con registro de DNV', 7236.25]
    ],
    verificar: ['No están las categorías específicas de cada rama, los menores ni los aprendices.']
  },
  {
    id: 'satsaid', nombre: 'TV por cable e internet SATSAID-ATVC', cct: '223/75', mes: 'diciembre 2026',
    fuente: 'https://satsaid.com.ar/wp-content/uploads/2026/10/Acuerdo-Salarial-SATSAID-ATVC-Paritaria-2026-Septiembre-Octubre-2026-19-10-2026-1.pdf',
    antFijo: 18681.79, presSobreBasico: 10,
    noRem: null, noRemNota: 'El viático general ya está sumado. Desde el 1/12/2026 el aumento del 3,6% es remunerativo y está incluido en el básico. El aumento del 3,7% de diciembre es no remunerativo hasta el 31/1/2027 y pasa a ser remunerativo el 1/2/2027: está sumado aparte, neto de aportes, con el mismo cálculo de las actas anteriores.',
    adic: [
      { id: 'tit', n: 'Adicional por título', rem: true, ops: [['Sin título', 0], ['Secundario', 88434.05], ['Terciario', 176868.09]] },
      { id: 'via', n: 'Viático general', rem: false, monto: 201136.29, def: true }
    ],
    noRemCatN: 'Asignación no remunerativa de diciembre (3,7%, estimada)',
    noRemCat: [68269.94, 65030.29, 61603.90, 58567.44, 55663.53, 52961.09, 50389.49, 47946.99, 45636.21, 42862.32, 40882.97, 39001.87],
    cats: [
      ['Grupo 1', 1868178.79], ['Grupo 2', 1768680.94], ['Grupo 3', 1663447.80], ['Grupo 4', 1570190.21],
      ['Grupo 5', 1481003.92], ['Grupo 6', 1398005.25], ['Grupo 7', 1319024.88], ['Grupo 8', 1244009.41],
      ['Grupo 9', 1173039.67], ['Grupo 10', 1087846.47], ['Grupo 11', 1027055.58], ['Grupo 12', 969282.29]
    ],
    verificar: ['Si el viático general es remunerativo o no a efectos de la indemnización y el aguinaldo.', 'Montos exactos del 3,7% de diciembre 2026: son estimados hasta que el sindicato publique la grilla.']
  },
  {
    id: 'tel-telecom-movil', nombre: 'Telefónicos: Telecom (Personal) móvil', cct: 'FOETRA', mes: 'diciembre 2026 (estimado)',
    fuente: 'https://www.perfil.com/noticias/economia/paritaria-telecomunicaciones-cuanto-salario-empleados-claro-telecom-y-telefonica-octubre-a35.phtml',
    antPct: 0, presPct: 0,
    noRemNota: 'Monto estimado = total conformado de octubre 2026 (básico + suma a cuenta + ajuste convencional) + 3,6%, el porcentaje que desde diciembre 2026 se incorpora a la escala.',
    cats: [['A',1585783],['B',1604625],['C',1631943],['D',1713445],['E',1767697],['F',1845455],['TO',1924642],['T1',2169075],['T2',2379046],['T3',2590992],['T4',2731072],['T5',2964614],['T6',3158417],['T7',3388902],['T8',3630346],['T9',3847393],['T10',4035870]],
    verificar: ['Montos estimados: escala de octubre + 3,6% hasta que FOETRA publique la planilla de diciembre.', 'Adicional por antigüedad y otros adicionales del convenio: no se cargan.']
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
    id: 'tel-telecom-noc', nombre: 'Telefónicos: Telecom NOC', cct: 'FOETRA', mes: 'diciembre 2026 (estimado)',
    fuente: 'https://www.perfil.com/noticias/economia/paritaria-telecomunicaciones-cuanto-salario-empleados-claro-telecom-y-telefonica-octubre-a35.phtml',
    antPct: 0, presPct: 0,
    noRemNota: 'Monto estimado = subtotal remunerativo de octubre 2026 (básico + adicional especial) + 3,6%. Aparte se pagan viáticos no remunerativos (en octubre: NOC 3 $335.027, NOC 2 $361.352, NOC 1 $386.865) y un adicional NOC A mensual.',
    cats: [['NOC 3',2464032],['NOC 2',2658527],['NOC 1',2846989]],
    verificar: ['Montos estimados: subtotal remunerativo de octubre + 3,6% hasta que FOETRA publique la planilla de diciembre (el 3,6% podría ir en parte a viáticos).', 'Adicional por antigüedad y adicional NOC A: no se cargan.']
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
    id: 'sanidad', nombre: 'Sanidad: clínicas y sanatorios FATSA', cct: '122/75', mes: 'diciembre 2026',
    fuente: 'https://biblioteca.adecra.org.ar/wp-content/uploads/2026/10/acuerdo-122-octubre-de-2026.pdf',
    antPct: 0, presPct: 0,
    noRem: 70000, noRemNota: 'Asignación no remunerativa de $70.000 en noviembre y diciembre ($60.000 desde enero 2027). El acuerdo fija un tope indemnizatorio de $3.808.497,04 para diciembre 2026.',
    cats: [
      ['Profesionales (bioquímicos, nutricionistas, farmacéuticos, kinesiólogos)', 1624533.72],
      ['Obstétricas e instrumentadoras', 1477384.16],
      ['Cabos de cirugía', 1477384.16],
      ['Cabos de piso o pabellón', 1451484.98],
      ['Enfermeros de cirugía y personal de esterilización', 1412637.65],
      ['Auxiliar técnico de rayos X', 1412637.65],
      ['Pedicuros y masajistas', 1412637.65],
      ['Enfermero de piso o consultorios externos', 1373783.26],
      ['Personal de terapia intensiva, unidad coronaria y nursery', 1373783.26],
      ['Atención de enfermos mentales y nerviosos', 1373783.26],
      ['Técnicos de hemoterapia, fisioterapia, anatomía patológica y laboratorio', 1313354.09],
      ['Ayudantes de radiología, fisioterapia, hemoterapia y laboratorio', 1313354.09],
      ['Mucamas de cirugía', 1220541.33],
      ['Asistente geriátrica', 1194642.63],
      ['Asistente de comedores con atención al público', 1188169.06],
      ['Camilleros y fotógrafos', 1188169.06],
      ['Lavadero y ropería', 1168742.79],
      ['Mucamas de piso, consultorios externos y geriátricos', 1162270.83],
      ['Mantenimiento: oficiales', 1336013.29],
      ['Mantenimiento: medio oficiales', 1258304.90],
      ['Mantenimiento: ascensoristas, porteros y serenos', 1207590.94],
      ['Mantenimiento: peones en general', 1188169.06],
      ['Mantenimiento: jardineros', 1162270.83],
      ['Cocina: primer cocinero, repostero o fiambrero', 1336013.29],
      ['Cocina: segundo cocinero, repostero o fiambrero', 1262627.27],
      ['Cocina: cocinero de geriátricos', 1262627.27],
      ['Cocina: encargado de office, cafeteros y jefe de despacho', 1262627.27],
      ['Cocina: ayudante de cocina y cacerolero', 1236729.97],
      ['Cocina: peones', 1162270.83],
      ['Administrativo de primera', 1300400.20],
      ['Administrativo de segunda', 1262627.27],
      ['Administrativo de tercera', 1224858.75],
      ['Cadete', 1092116.29],
      ['Geriátricos: auxiliar de enfermería', 1245358.72]
    ],
    verificar: ['Adicional por antigüedad del convenio: todavía no se carga (cargá el sueldo de tu recibo).']
  },
  {
    id: 'uocra', nombre: 'Construcción UOCRA', cct: '76/75', mes: 'diciembre 2026 (zona A)',
    fuente: 'https://contadoresenred.com/wp-content/uploads/2026/12/UOCRA-Acuerdo-Salarial-dic26-feb27.pdf',
    porHora: true, antPct: 0, presPct: 20,
    noRem: null, noRemNota: 'Básicos por hora de la zona A. El sereno cobra $1.055.478 mensuales. Se toman 176 horas por mes (44 horas semanales) y el 20% de asistencia. En enero y febrero de 2027 hay un 1,8% más cada mes.',
    cats: [['Oficial especializado', 7985], ['Oficial', 6831], ['Medio oficial', 6312], ['Ayudante', 5810]],
    aviso: 'La construcción tiene un régimen propio (Ley 22.250): en lugar de indemnización y preaviso, el empleador deposita un Fondo de Cese Laboral. Esta calculadora de indemnización no aplica a obreros de la construcción.',
    verificar: ['Horas mensuales (176) y forma de cálculo del 20% de asistencia.', 'Vigencia de la Ley 22.250 tras la Ley 27.802.']
  },
  {
    id: 'gastro', nombre: 'Gastronómicos UTHGRA-FEHGRA', cct: '389/04', mes: 'diciembre 2026',
    fuente: 'https://www.contala.com.ar/escalas/gastronomia',
    antPct: 0, presSobreBasico: 10,
    noRemNota: 'Básico según la clase del establecimiento (D a Especial) y la función (1 a 7), vigente desde el 1/10/2026 (septiembre + 8,03%). En diciembre 2026 se suman gratificaciones no remunerativas del acta del 16/12/2026 (para función 1, clase D: $50.000 + $50.000 de retroactivo + $38.200 + $19.100 de retroactivo); el monto varía por categoría.',
    cats: [
      ['Clase D · Función 1',1070097],['Clase D · Función 2',1132079],['Clase D · Función 3',1187400],['Clase D · Función 4',1250862],['Clase D · Función 5',1308222],['Clase D · Función 6',1395776],
      ['Clase C · Función 1',1094718],['Clase C · Función 2',1167106],['Clase C · Función 3',1240704],['Clase C · Función 4',1291048],['Clase C · Función 5',1343264],['Clase C · Función 6',1444562],
      ['Clase B · Función 1',1121481],['Clase B · Función 2',1190841],['Clase B · Función 3',1275073],['Clase B · Función 4',1315419],['Clase B · Función 5',1373384],['Clase B · Función 6',1495880],['Clase B · Función 7',1661822],
      ['Clase A · Función 1',1160574],['Clase A · Función 2',1232627],['Clase A · Función 3',1318904],['Clase A · Función 4',1387233],['Clase A · Función 5',1465445],['Clase A · Función 6',1544808],['Clase A · Función 7',1988788],
      ['Especial · Función 1',1303683],['Especial · Función 2',1384158],['Especial · Función 3',1450123],['Especial · Función 4',1539016],['Especial · Función 5',1602480],['Especial · Función 6',1647248],['Especial · Función 7',2128704]
    ],
    verificar: ['Acuerdos del 24/7 y del 16/12/2026 sin homologar.', 'Antigüedad (1% a 14% según años, art. 11.3), alimentación 10% y complemento de servicio 12%: no se cargan.', 'Gratificaciones no remunerativas de diciembre para funciones y clases distintas de la función 1 clase D.', 'Una nota del acta del 16/12 muestra la clase D entre $9 y $11 más alta que estos montos: confirmar con el acta.']
  }
];

/* Convenios por hora: "horas" son las horas mensuales por defecto (176 si no se indica); el usuario las puede cambiar. */
window.convHorasDef = c => c.horas || 176;
window.convHoras = function (c, p) {
  const el = document.getElementById(p + 'hs');
  return (el && +el.value > 0) ? +el.value : convHorasDef(c);
};
window.convSueldo = function (c, basico, anios, horas) {
  if (c.porHora) basico = basico * (horas || convHorasDef(c));
  const ant = c.antFijo ? c.antFijo * anios : basico * (c.antPct || 0) / 100 * anios;
  const pres = c.presSobreBasico ? basico * c.presSobreBasico / 100 : (basico + ant) * (c.presPct || 0) / 100;
  return { basico, ant, pres, total: basico + ant + pres };
};


/* Adicionales propios de cada convenio (título, viáticos, sumas por categoría). */
window.convAdicForm = function (c, p) {
  const e = s => String(s).replace(/[&<>"']/g, x => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[x]));
  return (c.porHora ? `<label>Horas trabajadas en el mes<input id="${p}hs" type="number" min="1" max="300" value="${convHorasDef(c)}"></label>` : '') + (c.adic || []).map(a => a.ops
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
  const b = c.cats.map(x => c.porHora ? x[1] * convHorasDef(c) : x[1]);
  return b.reduce((a, x) => a + x, 0) / b.length;
};
