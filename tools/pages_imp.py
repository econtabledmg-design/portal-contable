"""Calculadoras impositivas (usan data/impuestos.json, que mantiene el agente impositivo). Se importa desde pages.py."""
from build import build

NOTA_IMP = 'Resultado orientativo con las tablas oficiales vigentes. No reemplaza el asesoramiento de un profesional sobre tu caso.'

# Carga común de data/impuestos.json. Cada página define calc() (y opcionalmente init()).
LOAD = """let D=null;
const pf=n=>'$ '+n.toLocaleString('es-AR',{minimumFractionDigits:2,maximumFractionDigits:2});
const fdate=s=>{if(!s)return'';const[y,m,d]=s.split('-');return d?`${d}/${m}/${y}`:`${m}/${y}`};
const MESES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
const mesN=s=>{const[y,m]=s.split('-');return MESES[+m-1]+' '+y};
fetch('../data/impuestos.json',{cache:'no-cache'}).then(r=>r.json()).then(j=>{D=j;if(typeof init==='function')init();calc()}).catch(()=>{$('sum').textContent='No se pudieron cargar las tablas oficiales. Probá recargar la página.'});
"""

# ---------------------------------------------------------------- Ganancias
build('ganancias-cuarta-categoria', conv="{sueldo:'sue'}", nota=NOTA_IMP,
  title='Calculadora de Ganancias 2026 para empleados (cuarta categoría) | Estudio DMG',
  desc='Calculá cuánto te retienen de Impuesto a las Ganancias por mes sobre tu sueldo en 2026, con las deducciones personales y la escala del art. 94 publicadas por ARCA.',
  h1='¿Cuánto Ganancias te descuentan del sueldo?',
  lead='Estimación de la retención mensual para empleados en relación de dependencia, con las tablas oficiales de ARCA para 2026.',
  law='Ley de Ganancias arts. 30 y 94 · tablas ARCA 2026',
  form='''    <label>Sueldo bruto mensual
      <input id="sue" inputmode="decimal" value="4500000">
      <small>Remunerativo, antes de descuentos. Si varía, usá un promedio.</small>
    </label>
    <label class="chk"><input type="checkbox" id="sac" checked> Sumar el aguinaldo (dos medios sueldos por año)</label>
    <label class="chk"><input type="checkbox" id="cony"> Cónyuge o conviviente a cargo (sin ingresos propios por encima del mínimo)</label>
    <div class="two">
      <label>Hijos a cargo<input id="hij" type="number" min="0" max="12" value="0"><small>Menores de 18 años.</small></label>
      <label>Hijos con discapacidad<input id="hin" type="number" min="0" max="12" value="0"><small>Incapacitados para el trabajo.</small></label>
    </div>
    <label class="chk"><input type="checkbox" id="mit" checked> Deduzco el 100% de los hijos (si lo comparten los dos padres, destildá: 50% cada uno)</label>
    <label>Otras deducciones por mes (opcional)
      <input id="otr" inputmode="decimal" placeholder="Ej.: alquiler, prepaga, servicio doméstico">
      <small>Las que cargás en SiRADIG, con sus topes.</small>
    </label>''',
  totlabel='Retención mensual estimada',
  rulesh='Cómo se calcula Ganancias sobre el sueldo',
  rules=[
    ('Ganancia neta', 'Sueldo bruto del año (con aguinaldo) menos aportes de jubilación, PAMI y obra social (17%) y las deducciones que cargues en SiRADIG.'),
    ('Deducciones personales', 'Se restan la ganancia no imponible, la deducción especial para empleados y las cargas de familia (cónyuge e hijos), con los montos que publica ARCA.'),
    ('Escala del art. 94', 'Lo que queda paga por tramos: del 5% al 35%. Cada tramo tiene un monto fijo más un porcentaje sobre el excedente.'),
    ('Retención mensual', 'El empleador retiene mes a mes sobre los importes acumulados. Acá se estima el impuesto del año y se divide en 12 meses.'),
  ],
  js=LOAD + """function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D){tot.textContent='$ 0';sum.textContent='Cargando las tablas de ARCA...';rows.innerHTML='';return}
  const G=D.ganancias,T=G.anual,d=T.deducciones;
  const S=num($('sue').value),sac=$('sac').checked,c=$('cony').checked,h=Math.max(0,+$('hij').value||0),hi=Math.max(0,+$('hin').value||0),fh=$('mit').checked?1:.5,O=num($('otr').value)*12;
  if(!S){tot.textContent='$ 0';sum.textContent='Cargá tu sueldo bruto.';rows.innerHTML='';return}
  const bruto=S*(sac?13:12),ap=bruto*.17,neta=Math.max(0,bruto-ap-O);
  const fam=(c?d.conyuge:0)+h*d.hijo*fh+hi*d.hijo_incapacitado*fh;
  const ded=d.gni+d.especial_empleado+fam;
  const imp=Math.max(0,neta-ded);
  let tr=T.escala[0];for(const e of T.escala){if(imp>e[0])tr=e}
  const anual=imp>0?tr[2]+(imp-tr[0])*tr[3]/100:0,mes=anual/12;
  tot.textContent=fmt(mes);
  sum.textContent=anual>0?`Impuesto anual estimado ${fmt(anual)} · ${(anual/bruto*100).toLocaleString('es-AR',{maximumFractionDigits:1})}% de tu sueldo bruto.`:'Con estos datos no te corresponde retención de Ganancias.';
  let r=row('Sueldo bruto anual',fmt(bruto),sac?'12 sueldos + aguinaldo.':'12 sueldos, sin aguinaldo.')
   +row('Aportes (17%)','− '+fmt(ap),'Jubilación 11%, PAMI 3% y obra social 3%. No se aplica el tope de la base de aportes.')
   +(O?row('Otras deducciones','− '+fmt(O),'Lo que cargaste por mes × 12.'):'')
   +row('Ganancia no imponible','− '+fmt(d.gni),'Art. 30 inc. a).')
   +row('Deducción especial empleados','− '+fmt(d.especial_empleado),'Art. 30 inc. c) apartado 2.')
   +(fam?row('Cargas de familia','− '+fmt(fam),`${c?'Cónyuge. ':''}${h?h+' hijo(s). ':''}${hi?hi+' hijo(s) con discapacidad. ':''}${fh<1?'Hijos al 50%.':''}`):'')
   +row('Ganancia sujeta a impuesto',fmt(imp),'Lo que queda después de restar todo.');
  if(anual>0)r+=row('Tramo de la escala',tr[3]+'%',`${fmt(tr[2])} fijos + ${tr[3]}% sobre lo que excede ${fmt(tr[0])}.`)+row('Impuesto anual',fmt(anual),'Dividido en 12 meses: '+fmt(mes)+'.');
  r+=row('Tablas usadas',T.titulo,`${G.norma}. <a href="${T.fuente_deducciones}" target="_blank" rel="noopener" style="color:inherit">Deducciones</a> · <a href="${T.fuente_escala}" target="_blank" rel="noopener" style="color:inherit">Escala</a> (ARCA).`);
  rows.innerHTML=r;
  msg.innerHTML='<div class="warn">La retención real varía mes a mes: el empleador calcula sobre importes acumulados y en junio y diciembre suma el aguinaldo. Si tu sueldo supera el tope de la base de aportes, los aportes reales son menores y el impuesto un poco mayor.</div>';
  last=`Ganancias 2026 (estimado)\\nSueldo bruto: ${fmt(S)}\\nRetención mensual: ${fmt(mes)}\\nImpuesto anual: ${fmt(anual)}\\nResultado orientativo.`;
}""")

# ---------------------------------------------------------------- Monotributo
build('monotributo', conv='', nota=NOTA_IMP,
  title='Calculadora de monotributo 2026: qué categoría te corresponde y cuánto pagás | Estudio DMG',
  desc='Averiguá tu categoría de monotributo (A a K) según tus ingresos, superficie, energía y alquileres, y cuánto pagás por mes con los valores vigentes de ARCA.',
  h1='¿Qué categoría de monotributo te toca?',
  lead='Cargá tus números de los últimos 12 meses y te decimos la categoría y la cuota mensual, con la tabla vigente de ARCA.',
  law='Ley 24.977 · categorías ARCA vigentes',
  form='''    <label>Actividad<select id="act"><option value="s">Servicios (locaciones y prestaciones)</option><option value="v">Venta de cosas muebles</option></select></label>
    <label>Ingresos brutos de los últimos 12 meses
      <input id="ib" inputmode="decimal" value="20000000">
      <small>Todo lo facturado, sin descontar gastos.</small>
    </label>
    <div class="two">
      <label>Superficie del local (m²)<input id="sup" inputmode="decimal" placeholder="0 si no tenés"></label>
      <label>Energía eléctrica anual (kWh)<input id="ene" inputmode="decimal" placeholder="Del local"></label>
    </div>
    <label>Alquileres pagados en 12 meses<input id="alq" inputmode="decimal" placeholder="Del local, si alquilás"></label>
    <label id="puw">Precio unitario más alto que vendés<input id="pu" inputmode="decimal" placeholder="Solo para venta de cosas muebles"></label>
    <label class="chk"><input type="checkbox" id="sipa" checked> Pago el aporte jubilatorio (SIPA)</label>
    <label class="chk"><input type="checkbox" id="os" checked> Pago la obra social</label>
    <p class="sample">Si además trabajás en relación de dependencia o sos jubilado, en general no pagás SIPA ni obra social: destildalos.</p>''',
  totlabel='Cuota mensual',
  rulesh='Cómo se define tu categoría',
  rules=[
    ('Ingresos', 'Se miran los ingresos brutos de los últimos 12 meses al momento de recategorizarte.'),
    ('Otros parámetros', 'También cuentan la superficie del local, la energía consumida y los alquileres. Te toca la categoría más alta que marque cualquiera de ellos.'),
    ('Qué pagás', 'La cuota suma el impuesto integrado, el aporte jubilatorio (SIPA) y la obra social.'),
    ('Recategorización', 'Es cada seis meses, en enero y julio. Los montos se actualizan por inflación en febrero y agosto.'),
  ],
  js=LOAD + """function catDe(cs,campo,val){if(!val)return 0;const i=cs.findIndex(c=>val<=c[campo]);return i<0?cs.length:i}
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  const ven=$('act').value==='v';$('puw').hidden=!ven;
  if(!D){tot.textContent='$ 0';sum.textContent='Cargando la tabla de ARCA...';rows.innerHTML='';return}
  const M=D.monotributo,cs=M.categorias;
  const IB=num($('ib').value),sup=num($('sup').value),ene=num($('ene').value),alq=num($('alq').value),pu=ven?num($('pu').value):0,si=$('sipa').checked,os=$('os').checked;
  if(!IB){tot.textContent='$ 0';sum.textContent='Cargá tus ingresos de los últimos 12 meses.';rows.innerHTML='';return}
  const p=[['Ingresos brutos',catDe(cs,'ingresos',IB)]];
  if(sup)p.push(['Superficie',catDe(cs,'superficie',sup)]);if(ene)p.push(['Energía',catDe(cs,'energia',ene)]);if(alq)p.push(['Alquileres',catDe(cs,'alquileres',alq)]);
  if(pu)p.push(['Precio unitario',catDe(cs,'precio_unitario',pu)]);
  const idx=Math.max(...p.map(x=>x[1]));
  if(idx>=cs.length){
    const q=p.filter(x=>x[1]>=cs.length).map(x=>x[0].toLowerCase()).join(', ');
    tot.textContent='Excluido';sum.textContent=`Superás el máximo de la categoría K en: ${q}.`;
    rows.innerHTML=row('Qué significa','Régimen general','Con esos valores no podés estar en el monotributo: tendrías que inscribirte en IVA y Ganancias.');
    msg.innerHTML='<div class="warn">Si estás cerca del límite, conviene revisarlo antes de que ARCA te excluya de oficio.</div>';
    last='Monotributo: excluido del régimen con esos valores.';return}
  const c=cs[idx],it=ven?c.impuesto_ventas:c.impuesto_servicios,cuota=it+(si?c.sipa:0)+(os?c.obra_social:0);
  tot.textContent='Categoría '+c.cat+' · '+fmt(cuota);
  sum.textContent=`Valores vigentes desde el ${fdate(M.vigencia)}. Tope de ingresos de la categoría: ${fmt(c.ingresos)}.`;
  const def=p.reduce((a,x)=>x[1]>a[1]?x:a,p[0]);
  let r=row('Impuesto integrado',pf(it),ven?'Venta de cosas muebles.':'Locaciones y servicios.')
   +row('Aporte jubilatorio (SIPA)',si?pf(c.sipa):'No paga','')
   +row('Obra social',os?pf(c.obra_social):'No paga','Por el titular. Cada familiar adherido suma otra cuota.')
   +row('Total por mes',pf(cuota),'')
   +row('Qué definió la categoría',def[0],p.map(x=>`${x[0]}: ${x[1]<cs.length?cs[x[1]].cat:'excede K'}`).join(' · '));
  if(idx<cs.length-1)r+=row('Margen hasta la próxima categoría',fmt(c.ingresos-IB),`Podés facturar hasta ${fmt(c.ingresos)} en 12 meses sin pasar a la ${cs[idx+1].cat}.`);
  r+=row('Fuente',`ARCA · ${fdate(M.vigencia)}`,`${M.norma}. <a href="${M.fuente}" target="_blank" rel="noopener" style="color:inherit">Ver tabla oficial</a>.`);
  rows.innerHTML=r;
  if(IB>c.ingresos*.9&&idx<cs.length-1)msg.innerHTML='<div class="warn">Estás a menos del 10% del tope de tu categoría.</div>';
  last=`Monotributo\\nCategoría ${c.cat}\\nCuota mensual: ${pf(cuota)}\\nResultado orientativo.`;
}""")

# ---------------------------------------------------------------- Alquileres
build('actualizacion-alquiler', conv='', nota='Resultado orientativo. Revisá qué dice tu contrato sobre el índice y los meses que se toman.',
  title='Calculadora de actualización de alquiler por IPC 2026 (INDEC) | Estudio DMG',
  desc='Calculá el aumento de tu alquiler por inflación (IPC del INDEC): elegí los meses del período y obtené el nuevo valor. Datos oficiales mes a mes, actualizados.',
  h1='¿Cuánto aumenta tu alquiler por IPC?',
  lead='Actualizá el valor del alquiler con la inflación oficial del INDEC para los meses que fija tu contrato.',
  law='IPC INDEC · art. 1199 Código Civil y Comercial',
  form='''    <label>Alquiler actual<input id="alq" inputmode="decimal" value="600000"></label>
    <label>Ajusta cada<select id="per"><option value="3">3 meses</option><option value="4">4 meses</option><option value="6" selected>6 meses</option><option value="12">12 meses</option></select></label>
    <div class="two">
      <label>IPC desde<select id="des"></select></label>
      <label>IPC hasta<select id="has"></select></label>
    </div>
    <p class="sample">Por defecto se toman los últimos meses publicados. Si tu contrato dice otros meses, cambialos.</p>''',
  totlabel='Nuevo alquiler',
  rulesh='Cómo se actualiza un alquiler por IPC',
  rules=[
    ('Qué es el IPC', 'El índice de precios al consumidor del INDEC mide la inflación mes a mes. Se usa el nivel general, cobertura nacional.'),
    ('Cómo se calcula', 'Se encadenan las variaciones mensuales del período: (1 + inflación de cada mes) multiplicadas entre sí.'),
    ('Qué dice la ley', 'Desde el DNU 70/2023 las partes eligen libremente el índice y la periodicidad del ajuste (art. 1199 del Código Civil y Comercial).'),
    ('Cuándo sale el dato', 'El INDEC publica el IPC a mediados de cada mes, con la inflación del mes anterior.'),
  ],
  js=LOAD + """function init(){
  const L=D.alquileres.ipc,o=L.map((x,i)=>`<option value="${i}">${mesN(x.mes)}</option>`).join('');
  $('des').innerHTML=o;$('has').innerHTML=o;defs();
}
function defs(){const n=D.alquileres.ipc.length,p=+$('per').value;$('has').value=n-1;$('des').value=Math.max(0,n-p)}
$('per').addEventListener('change',()=>{if(D){defs();calc()}});
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D){tot.textContent='$ 0';sum.textContent='Cargando el IPC del INDEC...';rows.innerHTML='';return}
  const A=D.alquileres,L=A.ipc,V=num($('alq').value);let a=+$('des').value,b=+$('has').value;
  if(!V){tot.textContent='$ 0';sum.textContent='Cargá el alquiler actual.';rows.innerHTML='';return}
  if(a>b)[a,b]=[b,a];
  let f=1,r='';for(let i=a;i<=b;i++){f*=1+L[i].var/100;r+=row(mesN(L[i].mes),L[i].var.toLocaleString('es-AR')+'%',`Acumulado: ${((f-1)*100).toLocaleString('es-AR',{maximumFractionDigits:2})}%`)}
  const nv=V*f,pc=(f-1)*100;
  tot.textContent=fmt(nv);
  sum.textContent=`Aumento de ${pc.toLocaleString('es-AR',{maximumFractionDigits:2})}% (${fmt(nv-V)} más por mes), con ${b-a+1} meses de IPC.`;
  r=row('Alquiler actual',fmt(V),'')+row('Nuevo alquiler',fmt(nv),`Coeficiente ${f.toLocaleString('es-AR',{maximumFractionDigits:4})}.`)+r
   +row('Fuente',`INDEC · publicado ${fdate(A.publicado)}`,`IPC nivel general, cobertura nacional. Último dato: ${mesN(A.ultimo_mes)}. <a href="${A.fuente_ultimo}" target="_blank" rel="noopener" style="color:inherit">Informe oficial</a>.`);
  rows.innerHTML=r;
  if(b-a+1!==+$('per').value)msg.innerHTML='<div class="warn">La cantidad de meses elegida no coincide con la periodicidad del ajuste. Revisá tu contrato.</div>';
  last=`Actualización de alquiler por IPC\\nActual: ${fmt(V)}\\nNuevo: ${fmt(nv)} (+${pc.toFixed(2).replace('.',',')}%)\\nIPC ${mesN(L[a].mes)} a ${mesN(L[b].mes)}`;
}""")

# ---------------------------------------------------------------- ARBA (borrador, en rama: alícuotas a confirmar)
build('ingresos-brutos-arba', conv='', nota=NOTA_IMP,
  title='Calculadora de Ingresos Brutos ARBA 2026: régimen simplificado y anticipo | Estudio DMG',
  desc='Calculá cuánto pagás de Ingresos Brutos en la provincia de Buenos Aires (ARBA) en 2026: cuota del régimen simplificado o anticipo mensual según tu actividad.',
  h1='¿Cuánto pagás de Ingresos Brutos en ARBA?',
  lead='Cuota fija si estás en el régimen simplificado, o anticipo mensual estimado según tu actividad si estás en el régimen general.',
  law='Ley 15.558 (Impositiva 2026) · ARBA',
  form='''    <label>Régimen<select id="reg"><option value="s">Simplificado (monotributista)</option><option value="g">General (local, sin Convenio Multilateral)</option></select></label>
    <div id="ws"><label>Categoría de monotributo<select id="cat"></select></label>
    <label>Actividad<select id="act"><option value="s">Servicios</option><option value="v">Venta de cosas muebles</option></select></label></div>
    <div id="wg" hidden><label>Actividad<select id="rub"></select></label>
    <label>Ingresos brutos del mes<input id="ing" inputmode="decimal" value="3000000"></label></div>''',
  totlabel='Ingresos Brutos por mes',
  rulesh='Cómo funciona Ingresos Brutos en Buenos Aires',
  rules=[('Régimen simplificado', 'Los monotributistas con domicilio en la provincia pagan una cuota fija por categoría, junto con el monotributo.'),
    ('Régimen general', 'Se paga un anticipo mensual: ingresos del mes por la alícuota de la actividad, con un mínimo fijado por la Ley Impositiva.'),
    ('Alícuotas', 'La Ley Impositiva fija una alícuota por actividad y tasas menores según los ingresos del año anterior.'),
    ('Ojo', 'Retenciones y percepciones sufridas se restan del anticipo.')],
  js=LOAD + """function init(){const A=D.arba;$('cat').innerHTML=A.simplificado.categorias.map((c,i)=>`<option value="${i}">${c.cat}</option>`).join('');$('rub').innerHTML=A.actividades.map((a,i)=>`<option value="${i}">${a.act}</option>`).join('')}
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';const g=$('reg').value==='g';$('ws').hidden=g;$('wg').hidden=!g;
  if(!D||!D.arba){tot.textContent='$ 0';sum.textContent='Cargando las tablas de ARBA...';rows.innerHTML='';return}
  const A=D.arba;
  if(!g){const c=A.simplificado.categorias[+$('cat').value||0],v=$('act').value==='v'?c.ventas:c.servicios;
    tot.textContent=fmt(v);sum.textContent=`Categoría ${c.cat} · valores desde ${fdate(A.simplificado.vigencia)}.`;
    rows.innerHTML=row('Cuota fija mensual',fmt(v),A.simplificado.nota)+row('Fuente','ARBA',`<a href="${A.simplificado.fuente}" target="_blank" rel="noopener" style="color:inherit">Régimen Simplificado</a>.`);
    last=`IIBB ARBA simplificado cat. ${c.cat}: ${fmt(v)} por mes`;return}
  const a=A.actividades[+$('rub').value||0],I=num($('ing').value),x=I*a.gral/100,ant=Math.max(x,A.minimo_anticipo);
  tot.textContent=fmt(ant);sum.textContent=`Alícuota general ${String(a.gral).replace('.',',')}% (código ${a.cod}).`;
  rows.innerHTML=row('Impuesto determinado',fmt(x),`${fmt(I)} × ${String(a.gral).replace('.',',')}%.`)+row('Anticipo mínimo',fmt(A.minimo_anticipo),'Art. 25 Ley 15.558.')+row('Fuente',A.norma,`<a href="${A.fuente_ley}" target="_blank" rel="noopener" style="color:inherit">Ley Impositiva 2026</a>.`);
  msg.innerHTML='<div class="warn">A confirmar: '+A.verificar.join(' ')+' Si tus ingresos del año anterior fueron bajos, tu alícuota puede ser menor.</div>';
  last=`IIBB ARBA anticipo: ${fmt(ant)}`;
}""")
