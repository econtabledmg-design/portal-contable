"""Buscador de alícuotas de Ingresos Brutos (PBA y CABA). Datos en data/iibb-alicuotas.json. Se importa desde pages.py."""
from build import build

build('alicuotas-ingresos-brutos', conv='',
  nota='Orientativo: no reemplaza la lectura de la norma ni el análisis de tu caso. El encuadre final depende del código con el que estés inscripto y de los requisitos de cada ley.',
  title='Buscador de alícuotas de Ingresos Brutos 2026 y 2027: Provincia de Buenos Aires y CABA | Estudio DMG',
  desc='Buscá tu actividad por nombre o código y mirá qué alícuota de Ingresos Brutos te corresponde en la Provincia de Buenos Aires (ARBA) y en CABA (AGIP), con su ley y el tramo según lo que facturaste el año anterior.',
  h1='¿Qué alícuota de Ingresos Brutos te corresponde?',
  lead='Buscá tu actividad por nombre o por código y te mostramos la alícuota en la Provincia de Buenos Aires y en la Ciudad, con la ley de donde sale.',
  law='Ley 15.558 y Ley 15.762 (PBA) · Ley 6927, Ley 6948 y Ley 7020 (CABA)',
  form='''    <style>#tot{font-size:clamp(26px,5vw,40px)}</style>
    <div class="two">
      <label>Año
        <select id="anio"><option value="2026">2026</option><option value="2027">2027</option></select>
      </label>
      <label>Jurisdicción
        <select id="jur"><option value="pba">Provincia de Buenos Aires</option><option value="caba">Ciudad de Buenos Aires</option><option value="ambas" selected>Las dos</option></select>
      </label>
    </div>
    <label>Actividad o código
      <input id="q" type="search" autocomplete="off" placeholder="Ej.: kiosco, peluquería, 692000">
      <small>Escribí una palabra o el código de tu constancia de inscripción.</small>
    </label>
    <label>Elegí tu actividad
      <select id="act"></select>
      <small id="hit"></small>
    </label>
    <label>Lo que facturaste el año anterior
      <input id="ant" inputmode="decimal" placeholder="Opcional">
      <small>Todos tus ingresos, de todas las actividades y lugares. Define el tramo.</small>
    </label>
    <label class="chk"><input type="checkbox" id="cmp"> Comparar 2026 con 2027</label>''',
  totlabel='Alícuota de Ingresos Brutos',
  rulesh='Cómo funciona el buscador',
  rules=[
    ('De dónde salen las alícuotas', 'Provincia de Buenos Aires: artículo 20 de la Ley Impositiva 2026 (Ley 15.558) y de la Ley Impositiva 2027 (Ley 15.762, publicada el 30/12/2026). Ciudad de Buenos Aires: Ley Impositiva 2026 (Ley 6927), con los montos que cambió la Ley 6948 desde junio de 2026.'),
    ('Tramos por facturación', 'En las dos jurisdicciones la alícuota baja si facturaste menos el año anterior. Se cuentan todos tus ingresos, de todas las actividades y lugares. Si empezaste este año, se mira lo facturado en los primeros meses.'),
    ('Monotributistas', 'Si sos monotributista, en general pagás Ingresos Brutos con una cuota fija mensual junto con el monotributo, y no con estas alícuotas.'),
    ('Exenciones', 'Algunas actividades pueden estar exentas, por ejemplo profesiones universitarias en la Ciudad. Cada exención tiene requisitos: el buscador te avisa cuando puede aplicar.'),
    ('2027', 'Las dos leyes de 2027 ya fueron votadas. En la Provincia todavía no salió publicada en el Boletín Oficial, así que los montos de 2027 son los informados y pueden cambiar.'),
  ],
  js=r"""let D=null;
fetch('../data/iibb-alicuotas.json',{cache:'no-cache'}).then(r=>r.json()).then(j=>{D=j;fill();calc()}).catch(()=>{$('sum').textContent='No se pudieron cargar las alícuotas. Probá recargar la página.'});
const pc=n=>n.toLocaleString('es-AR',{maximumFractionDigits:2})+'%';
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const POP=['4771','471130','471191','472120','5610','6920','6910','6201','9602','4100','8621','8549','6810','4752','9310','7110','4922','492120','4791','9521'];
let EX='';
function matches(q){
  const A=D.acts;q=norm(q.trim());EX='';
  if(!q)return POP.map(c=>A.find(a=>a.c===c)).filter(Boolean);
  if(/^\d{2,6}$/.test(q)){
    const e=A.find(a=>a.c===q);if(e)return[e].concat(A.filter(a=>a!==e&&a.c.startsWith(q)));
    if(q.length===6){const c4=A.find(a=>a.c===q.slice(0,4));if(c4){EX=q;return[c4]}}
    return A.filter(a=>a.c.startsWith(q)||q.startsWith(a.c)).slice(0,40);
  }
  const w=q.split(/\s+/).filter(x=>x.length>1);
  return A.filter(a=>w.every(x=>norm(a.n).includes(x))).slice(0,40);
}
function fill(){
  if(!D)return;const L=matches($('q').value),s=$('act'),prev=s.value;
  s.innerHTML=L.length?L.map(a=>`<option value="${a.c}">${a.c} · ${a.n}</option>`).join(''):'<option value="">No encontramos esa actividad</option>';
  if(L.some(a=>a.c===prev))s.value=prev;
  $('hit').textContent=EX?`Tu código ${EX} está dentro del grupo ${EX.slice(0,4)}, que es el que fija la alícuota.`:($('q').value.trim()?`${L.length} resultado${L.length===1?'':'s'}`:'Las más buscadas. Escribí arriba para buscar entre más de 500 actividades.');
}
function pbaAl(a,ant,y){
  const T=y==='2027'?D.pba.t2027:D.pba.tramos,v=a.p;
  if(!ant){const mn=Math.min(...v),mx=Math.max(...v);return{al:null,txt:mn===mx?pc(mx):`entre ${pc(mn)} y ${pc(mx)}`,tr:mn===mx?'La misma alícuota para cualquier nivel de facturación.':'Depende de lo que facturaste el año anterior: cargalo para ver tu tramo.',rng:[mn,mx]}}
  let t=0;T.forEach((lim,i)=>{if(ant<=lim)t=i+1});
  return{al:v[t],txt:pc(v[t]),tr:t===0?`Facturaste más de ${fmt(T[0])}: se aplica la alícuota general.`:`Tramo ${t}: facturación del año anterior hasta ${fmt(T[t-1])}.`,rng:[v[t],v[t]]};
}
function cabaAl(a,ant,y){
  const k=a.k,i=y==='2027'?1:0;
  if(!k)return null;
  if(k.t==='fx')return{al:k.a,txt:pc(k.a),tr:k.s+'.',art:k.art,rng:[k.a,k.a]};
  if(k.t==='opc')return{al:null,txt:'según el tipo',tr:k.s,art:k.art,rng:[1.5,4.5]};
  if(k.t==='tr'){const u=k.u[i];
    if(!ant)return{al:null,txt:`${pc(k.a[0])} o ${pc(k.a[1])}`,tr:`${k.s}. ${pc(k.a[0])} si facturaste hasta ${fmt(u)} el año anterior; ${pc(k.a[1])} si superaste ese monto.`,art:k.art,rng:k.a};
    const al=ant<=u?k.a[0]:k.a[1];return{al,txt:pc(al),tr:`${k.s}. ${ant<=u?'Facturaste hasta':'Facturaste más de'} ${fmt(u)} el año anterior.`,art:k.art,rng:[al,al]}}
  if(k.t==='al'){if(i===1)return{al:null,txt:'1,5%, 3% o 5%',tr:`${k.s}. Los montos de cada tramo para 2027 todavía no los pudimos confirmar en el texto oficial.`,art:k.art,rng:[1.5,5]};
    const u=k.u;if(!ant)return{al:null,txt:'1,5%, 3% o 5%',tr:`${k.s}. 1,5% hasta ${fmt(u[0])}, 3% hasta ${fmt(u[1])} y 5% si facturaste más.`,art:k.art,rng:[1.5,5]};
    const al=ant<=u[0]?1.5:ant<=u[1]?3:5;return{al,txt:pc(al),tr:`${k.s}, según lo que facturaste el año anterior.`,art:k.art,rng:[al,al]}}
  return null;
}
const CTA='<button type="button" class="pri" onclick="document.getElementById(\'cta\').click()">Consultanos tu caso</button>';
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D){tot.textContent='—';sum.textContent='Cargando las alícuotas...';rows.innerHTML='';return}
  const a=D.acts.find(x=>x.c===$('act').value);
  if(!a){tot.textContent='—';sum.textContent='Buscá tu actividad por nombre o código.';rows.innerHTML='';last='';return}
  const y=$('anio').value,j=$('jur').value,ant=num($('ant').value),cmp=$('cmp').checked,oy=y==='2026'?'2027':'2026';
  const pb=j!=='caba',cb=j!=='pba';let r='',big=[],txt=[`Alícuotas de Ingresos Brutos ${y}`,`Actividad: ${a.c} · ${a.n}`];
  r+=row('Actividad',a.c,a.n+(EX?` (incluye tu código ${EX}).`:'.'));
  if(pb){const p=pbaAl(a,ant,y),o=pbaAl(a,ant,oy);big.push((cb?'PBA ':'')+p.txt);
    r+=row('Provincia de Buenos Aires',p.txt,p.tr+` <br>${y==='2027'?'Ley 15.762 (Impositiva 2027), art. 20':'Ley 15.558, art. 20'}.`);
    if(y==='2027')r+=row('2027 en la Provincia','Ley 15.762',D.pba.n2027);
    if(cmp&&o.txt!==p.txt)r+=row(`Provincia en ${oy}`,o.txt,o.tr);else if(cmp)r+=row(`Provincia en ${oy}`,o.txt,'Sin cambios para este caso.');
    if(a.p[0]>0&&a.p.slice(1).every(x=>x===0))r+=row('Alícuota 0% en los tramos',pc(0),'La ley fija 0% hasta el tramo 1 para esta actividad. Esas alícuotas reducidas pueden tener requisitos: revisalos antes de aplicarlas.');
    txt.push(`PBA: ${p.txt} (${y==='2027'?'Ley 15.762':'Ley 15.558'}, art. 20)`)}
  if(cb){const c=cabaAl(a,ant,y),o=cabaAl(a,ant,oy);
    if(c){big.push((pb?'CABA ':'')+c.txt);r+=row('Ciudad de Buenos Aires',c.txt,c.tr+` <br>Ley Impositiva ${y==='2027'?'2027 (Ley 7020)':'2026 (Ley 6927, montos según Ley 6948)'}, ${c.art}.`);
      if(cmp&&o)r+=row(`Ciudad en ${oy}`,o.txt,o.txt===c.txt?'Sin cambios para este caso.':o.tr);
      txt.push(`CABA: ${c.txt} (${c.art})`)}
    else{big.push((pb?'CABA ':'')+'a consultar');r+=row('Ciudad de Buenos Aires','A consultar','En la Ciudad esta actividad puede tener un tratamiento especial según el código exacto. Escribinos y lo revisamos.');txt.push('CABA: a consultar')}
    if(a.x)r+=row('Posible exención en CABA','Revisar','Si ejercés una profesión universitaria (carrera de 4 años o más) sin organización de empresa, en la Ciudad podrías estar exento (Código Fiscal de la Ciudad, art. 298). Hay que anotarse en el registro de profesionales autodeclarados exentos.')}
  tot.textContent=big.join(' · ');
  sum.textContent=ant?`Con ${fmt(ant)} facturados el año anterior.`:'Cargá lo que facturaste el año anterior para ver tu tramo exacto.';
  rows.innerHTML=r;
  msg.innerHTML=`<div class="warn">¿Tenés varias actividades, vendés en otras provincias (Convenio Multilateral) o sos monotributista? La alícuota puede cambiar. Te ayudamos a encuadrarte bien.<div style="margin-top:10px">${CTA}</div></div>`;
  last=txt.concat(ant?[`Facturación del año anterior: ${fmt(ant)}`]:[],['Resultado orientativo.']).join('\n');
}
$('q').addEventListener('input',()=>{fill()});
$('jur').addEventListener('change',calc);""")
