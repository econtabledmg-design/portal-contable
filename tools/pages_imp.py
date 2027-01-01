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
build('ganancias-cuarta-categoria', conv='', nota=NOTA_IMP,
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
    <p class="sample">Este cálculo no incluye alquiler, prepaga, servicio doméstico ni otras deducciones: abajo te mostramos cuáles podrías sumar.</p>''',
  totlabel='Retención mensual estimada',
  rulesh='Cómo se calcula Ganancias sobre el sueldo',
  rules=[
    ('Ganancia neta', 'Sueldo bruto del año (con aguinaldo) menos aportes de jubilación, PAMI y obra social (17%). Las deducciones de SiRADIG (alquiler, prepaga, etc.) la bajan más.'),
    ('Deducciones personales', 'Se restan la ganancia no imponible, la deducción especial para empleados y las cargas de familia (cónyuge e hijos), con los montos que publica ARCA.'),
    ('Escala del art. 94', 'Lo que queda paga por tramos: del 5% al 35%. Cada tramo tiene un monto fijo más un porcentaje sobre el excedente.'),
    ('Retención mensual', 'El empleador retiene mes a mes sobre los importes acumulados. Acá se estima el impuesto del año y se divide en 12 meses.'),
  ],
  js=LOAD + """function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  let cb=$('cartel');if(!cb){cb=document.createElement('div');cb.id='cartel';cb.className='topes';rows.before(cb)}cb.innerHTML='';cb.hidden=true;
  if(!D){tot.textContent='$ 0';sum.textContent='Cargando las tablas de ARCA...';rows.innerHTML='';return}
  const G=D.ganancias,T=G.anual,d=T.deducciones;
  const S=num($('sue').value),sac=$('sac').checked,c=$('cony').checked,h=Math.max(0,+$('hij').value||0),hi=Math.max(0,+$('hin').value||0),fh=$('mit').checked?1:.5;const O=0;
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
   +row('Ganancia no imponible','− '+fmt(d.gni),'Art. 30 inc. a).')
   +row('Deducción especial empleados','− '+fmt(d.especial_empleado),'Art. 30 inc. c) apartado 2.')
   +(fam?row('Cargas de familia','− '+fmt(fam),`${c?'Cónyuge. ':''}${h?h+' hijo(s). ':''}${hi?hi+' hijo(s) con discapacidad. ':''}${fh<1?'Hijos al 50%.':''}`):'')
   +row('Ganancia sujeta a impuesto',fmt(imp),'Lo que queda después de restar todo.');
  if(anual>0)r+=row('Tramo de la escala',tr[3]+'%',`${fmt(tr[2])} fijos + ${tr[3]}% sobre lo que excede ${fmt(tr[0])}.`)+row('Impuesto anual',fmt(anual),'Dividido en 12 meses: '+fmt(mes)+'.');
  r+=row('Tablas usadas',T.titulo,`${G.norma}. <a href="${T.fuente_deducciones}" target="_blank" rel="noopener" style="color:inherit">Deducciones</a> · <a href="${T.fuente_escala}" target="_blank" rel="noopener" style="color:inherit">Escala</a> (ARCA).`);
  rows.innerHTML=r;
  const tp=G.topes_art85||{},n5=neta*.05,lt=(n,v,e)=>`<li><b>${n}</b><span>${v}</span><em>${e}</em></li>`;
  // Cartel según el resultado. HON = honorario mensual de referencia del estudio.
  // Baja: el impuesto del año no llega a 12 honorarios (ni cargando todo se paga el servicio).
  // Alta: el impuesto del año supera 36 honorarios. En el medio, media.
  const HON=50000;
  const btn=t=>`<button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">${t}</button>`;
  const niv=(t,c)=>`<p class="cta2" style="margin-top:0"><span style="display:inline-block;padding:4px 12px;border-radius:99px;font-weight:700;font-size:14px;color:#fff;background:${c}">${t}</span></p>`;
  let cartel;
  if(anual<HON*12){
    cartel=niv(anual>0?'Retención baja':'Sin retención','var(--mute)')
     +'<p class="cta2">'+(anual>0?'Cargar deducciones casi no cambiaría lo que te descuentan.':'Con estos datos no te descuentan Ganancias.')+' Te podemos ayudar con otros temas:</p><ul>'
     +lt('Monotributo','','Alta, categoría y recategorización, si tenés ingresos por tu cuenta.')
     +lt('Asesoría financiera','','Dónde invertir tus ahorros en pesos o dólares.')
     +'</ul>'+btn('Contanos qué necesitás');
  }else if(anual<HON*36){
    cartel=niv('Retención moderada','var(--sky)')
     +'<p class="cta2">Si pagás alquiler, prepaga, servicio doméstico o el colegio de tus hijos, puede convenirte cargarlo en SiRADIG. Revisamos tu caso y te decimos si vale la pena.</p>'+btn('Cargamos tus deducciones por vos');
  }else{
    cartel=niv('Retención alta','var(--pink)')
     +'<p class="cta2">Te descuentan bastante Ganancias. Con las deducciones que te correspondan, lo más probable es que puedas pagar menos. Revisamos tu caso y te cargamos todo en SiRADIG.</p>'+btn('Consultanos para pagar menos');
  }
  cartel+='<p class="cta2" style="margin-top:16px"><b>Bienes Personales:</b> si tenés propiedades, auto o ahorros, puede que tengas que presentar Bienes Personales. Consultanos y lo revisamos.</p>';
  cb.innerHTML=cartel;cb.hidden=false;
  msg.innerHTML='<div class="topes"><h3>Deducciones que pueden bajar tu Ganancias</h3><p>No las sumamos en el cálculo: cada una tiene requisitos y comprobantes. Te decimos cuánto podés deducir en tu caso.</p><ul>'
   +'<li><b>Alquiler de tu vivienda</b></li>'+'<li><b>Servicio doméstico</b></li>'+'<li><b>Prepaga y obra social adicional</b></li>'+'<li><b>Honorarios médicos</b></li>'+'<li><b>Gastos educativos de hijos</b></li>'+'<li><b>Seguro de vida y de retiro</b></li>'+'<li><b>Intereses de crédito hipotecario</b></li>'+'<li><b>Donaciones</b></li>'
   +'</ul>'
   +(tp.fuente?`<small>Fuente: <a href="${tp.fuente}" target="_blank" rel="noopener" style="color:inherit">ARCA, deducciones generales</a> · ${tp.norma}.</small>`:'')+'</div>'
   +'<div class="warn">La retención real varía mes a mes: el empleador calcula sobre importes acumulados y en junio y diciembre suma el aguinaldo. Si tu sueldo supera el tope de la base de aportes, los aportes reales son menores y el impuesto un poco mayor.</div>';
  last=`Ganancias 2026 (estimado)\\nSueldo bruto: ${fmt(S)}\\nRetención mensual: ${fmt(mes)}\\nImpuesto anual: ${fmt(anual)}\\nResultado orientativo.`;
}""")

# ---------------------------------------------------------------- Monotributo
build('monotributo', conv='', nota=NOTA_IMP,
  title='Calculadora de monotributo 2027: recategorización, categoría y cuánto pagás | Estudio DMG',
  desc='Recategorización de monotributo de enero 2027: averiguá tu categoría (A a K) según tus ingresos de los últimos 12 meses, superficie, energía y alquileres, y cuánto pagás por mes con la tabla vigente de ARCA.',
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
  title='Calculadora de actualización de alquiler por IPC 2027 (INDEC) | Estudio DMG',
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

# ---------------------------------------------------------------- Ingresos Brutos ARBA
build('ingresos-brutos-arba', conv='', nota=NOTA_IMP,
  title='Calculadora de Ingresos Brutos ARBA 2027: cuánto pagás por mes | Estudio DMG',
  desc='Calculá cuánto pagás de Ingresos Brutos en la provincia de Buenos Aires en 2027: cuota fija si sos monotributista o alícuota por actividad y tramo de facturación (Ley Impositiva 2027, Ley 15.762).',
  h1='¿Cuánto pagás de Ingresos Brutos en ARBA?',
  lead='Para la provincia de Buenos Aires. Si sos monotributista te mostramos la cuota fija; si estás en el régimen general, la alícuota según tu actividad y lo que facturaste el año pasado.',
  law='Ley 15.762 (Impositiva 2027) · Código Fiscal art. 227 duodecies',
  form='''    <label>¿Cómo estás inscripto?<select id="reg"><option value="s">Monotributista (Ingresos Brutos Simplificado)</option><option value="g">Régimen general (Responsable Inscripto, sociedades)</option></select></label>
    <div id="bs">
      <label>Actividad<select id="sact"><option value="servicios">Servicios (locaciones y prestaciones)</option><option value="venta">Venta de cosas muebles</option></select></label>
      <label>Categoría de monotributo<select id="scat"></select><small>La misma que tenés en ARCA. Si no la sabés, usá nuestra calculadora de monotributo.</small></label>
    </div>
    <div id="bg" hidden>
      <label>Actividad principal<select id="gact"></select></label>
      <label>Facturación total del año pasado
        <input id="ant" inputmode="decimal" value="40000000">
        <small>De todas tus actividades y en todas las provincias. Define el tramo de alícuota.</small>
      </label>
      <label>Facturación del mes
        <input id="mes" inputmode="decimal" value="4000000">
        <small>Sin IVA si sos Responsable Inscripto.</small>
      </label>
      <label>Retenciones y percepciones sufridas en el mes (opcional)
        <input id="ret" inputmode="decimal" placeholder="Las que te hicieron bancos y clientes">
      </label>
    </div>''',
  totlabel='Ingresos Brutos por mes',
  rulesh='Cómo se calcula Ingresos Brutos en la provincia de Buenos Aires',
  rules=[
    ('Monotributistas', 'Pagan una cuota fija mensual según la categoría de monotributo, junto con la cuota de ARCA (Monotributo Unificado). No presentan declaraciones juradas.'),
    ('Régimen general', 'Se paga un porcentaje (alícuota) sobre lo facturado en el mes. La alícuota depende del código de actividad (NAIIB-18).'),
    ('Tramos por facturación', 'La Ley Impositiva 2027 (Ley 15.762, art. 20) fija siete tramos con alícuotas reducidas según los ingresos del año anterior. Si superás $2.503.000.000 se aplica la alícuota general.'),
    ('Retenciones y percepciones', 'Lo que te retuvieron bancos y clientes se descuenta del impuesto del mes. Si sobra, queda saldo a favor.'),
    ('Si empezaste este año', 'El tramo se mide con lo facturado en los dos primeros meses de actividad.'),
  ],
  js=LOAD + """let SC=null;
function init(){
  const I=D.iibb_arba;
  $('scat').innerHTML=Object.keys(I.simplificado.servicios).map(c=>`<option>${c}</option>`).join('');
  $('gact').innerHTML=I.actividades.map((a,i)=>`<option value="${i}">${a.n} (${a.cod})</option>`).join('');
  $('gact').value=4;
}
function tramoDe(T,v){let t=0;T.forEach((lim,i)=>{if(v<=lim)t=i+1});return t}
const pc=n=>n.toLocaleString('es-AR',{maximumFractionDigits:2})+'%';
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  const gen=$('reg').value==='g';$('bs').hidden=gen;$('bg').hidden=!gen;
  if(!D||!D.iibb_arba){tot.textContent='$ 0';sum.textContent='Cargando las tablas de ARBA...';rows.innerHTML='';return}
  const I=D.iibb_arba;
  if(!gen){
    const S=I.simplificado,a=$('sact').value,c=$('scat').value,v=S[a][c];
    tot.textContent=fmt(v);
    sum.textContent=`Cuota fija de la categoría ${c}, vigente desde ${mesN(S.desde)}. Se paga junto con el monotributo.`;
    rows.innerHTML=row('Régimen','Ingresos Brutos Simplificado','Monotributo Unificado: un solo pago mensual con ARCA.')
     +row('Actividad',a==='venta'?'Venta de cosas muebles':'Servicios','')
     +row('Cuota mensual',pf(v),'Vence junto con el monotributo, el día 20 de cada mes.')
     +row('Cuota anual',pf(v*12),'Doce cuotas, si no cambian los valores. ARBA los actualiza en febrero y agosto.')
     +row('Fuente','ARBA · '+mesN(S.desde),`${I.norma.split(';')[1]||I.norma}. <a href="${I.fuente_simplificado}" target="_blank" rel="noopener" style="color:inherit">Ver tabla</a>.`);
    last=`Ingresos Brutos ARBA (simplificado)\\nCategoría ${c}\\nCuota mensual: ${pf(v)}\\nResultado orientativo.`;return}
  const A=I.actividades[+$('gact').value],ant=num($('ant').value),mes=num($('mes').value),ret=num($('ret').value);
  if(!mes){tot.textContent='$ 0';sum.textContent='Cargá lo facturado en el mes.';rows.innerHTML='';return}
  const t=tramoDe(I.tramos_hasta,ant),al=A.alic[t],imp=mes*al/100,saldo=imp-ret;
  const tn=t===0?'Alícuota general':`Tramo ${t} (hasta ${fmt(I.tramos_hasta[t-1])})`;
  tot.textContent=saldo>=0?fmt(saldo):'Saldo a favor '+fmt(-saldo);
  sum.textContent=`${A.n}: alícuota del ${pc(al)} sobre lo facturado en el mes.`;
  let r=row('Tramo por facturación del año pasado',tn,`Facturaste ${fmt(ant)}. Alícuota general de la actividad: ${pc(A.alic[0])}.`)
   +row('Alícuota que te corresponde',pc(al),'Código NAIIB-18 '+A.cod+'.')
   +row('Impuesto del mes',pf(imp),`${fmt(mes)} × ${pc(al)}.`);
  if(ret)r+=row('Menos retenciones y percepciones',pf(ret),'')+row(saldo>=0?'A pagar':'Saldo a favor',pf(Math.abs(saldo)),saldo<0?'Se usa en los meses siguientes o se puede pedir que te bajen la alícuota de recaudación.':'');
  if(t>0&&A.alic[0]>al)r+=row('Ahorro por el tramo',pf(mes*(A.alic[0]-al)/100),'Lo que pagarías de más con la alícuota general.');
  r+=row('Fuente','Ley 15.762 · 2027',`Alícuotas del Título II. <a href="${I.fuente}" target="_blank" rel="noopener" style="color:inherit">Ver ley</a>.`);
  rows.innerHTML=r;
  msg.innerHTML='<div class="warn">Si tu actividad no está en la lista o tenés varias, la alícuota puede ser otra: revisá tu código de actividad en ARBA.</div>';
  last=`Ingresos Brutos ARBA\\n${A.n}\\nAlícuota ${pc(al)}\\nA pagar: ${pf(Math.max(saldo,0))}\\nResultado orientativo.`;
}""")
