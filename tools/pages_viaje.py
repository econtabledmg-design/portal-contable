"""Calculadora de cómo conviene pagar en el exterior según el destino (dic. 2026).
Se importa desde pages.py. Usa data/mercado.json (cotizaciones) y data/viajes.json (beneficios por país,
percepción del 30% y cotización de referencia de Pix), que mantiene el agente impositivo."""
from build import build

build('como-pagar-en-el-exterior', conv='', scripts='<script src="../assets/financiero.js"></script>\n',
  nota='Resultado orientativo con cotizaciones de referencia del día. Tu banco, tu tarjeta o tu billetera pueden usar otra cotización o cobrar comisiones. Los beneficios de cada país dependen de que el comercio los aplique.',
  title='¿Cómo conviene pagar en tus vacaciones? Calculadora por destino 2027 | Estudio DMG',
  desc='Elegí tu destino (Brasil, Uruguay, Chile, Europa, Estados Unidos y más) y compará cuánto pagás con tarjeta en pesos, con tus dólares, en efectivo o con Pix, con la devolución de IVA de cada país.',
  h1='¿Cómo conviene pagar en tus vacaciones?',
  lead='Elegí a dónde viajás y cuánto vas a gastar. Te mostramos cuánto te sale en pesos con cada medio de pago, con los recargos de Argentina y los beneficios para turistas de cada país.',
  law='Percepción del 30% en pagos en pesos (RG ARCA 5617/2024) · cotizaciones del día · beneficios oficiales de cada país',
  form=('    <label>¿A dónde viajás?<select id="dest"></select></label>\n'
        '    <label>¿En qué vas a gastar?<select id="gas"><option value="rest">Restaurantes y bares</option><option value="aloj">Hotel o alojamiento</option><option value="auto">Alquiler de auto</option><option value="comp">Compras</option><option value="otro">Otros gastos</option></select></label>\n'
        '    <div class="two"><label>Monto<input id="mon" inputmode="decimal" value="1000"></label>\n'
        '    <label>Moneda<select id="cur"></select></label></div>\n'
        '    <label id="ltf" hidden>¿En qué país comprás?<select id="tfp"></select></label>\n'
    '    <label id="lpix" hidden>Cotización del real en tu billetera (Pix)<input id="pix" inputmode="decimal" placeholder=""><small id="pixh"></small></label>\n'
        '    <label id="leur" hidden>Cotización del euro en efectivo de tu banco<input id="eur" inputmode="decimal" placeholder="Ej.: la que ves en tu home banking"><small>Opcional, para comparar con llevar euros en efectivo.</small></label>\n'
        '    <label>Lo que te cobra la casa de cambio allá (%)<input id="casa" inputmode="decimal" placeholder="0"><small>Opcional, si pensás cambiar dólares en efectivo en el destino.</small></label>'),
  totlabel='La forma más barata de pagar',
  rulesh='Qué tenés que saber antes de viajar',
  rules=[('El 30% solo si pagás en pesos', 'Los consumos con tarjeta de crédito o débito en el exterior, las extracciones, los pasajes y los paquetes llevan una percepción del 30% cuando se pagan en pesos (RG ARCA 5617/2024). Si pagás con tus dólares, no.'),
         ('Pagá el resumen en dólares', 'Pedile al banco el stop debit del débito automático y cancelá los consumos en dólares con dólares que compres antes del vencimiento.'),
         ('Elegí la moneda del país', 'Si el posnet te pregunta en qué moneda cobrar, elegí la del país. Si elegís dólares o pesos argentinos, el comercio pone su propia cotización.'),
         ('Cuidado con el cajero', 'Sacar efectivo con la tarjeta de crédito es un adelanto: tiene comisión e intereses. Si necesitás efectivo, usá la de débito de tu cuenta en dólares.'),
         ('El 30% se recupera', 'Lo que te percibieron se descuenta de Ganancias o Bienes Personales, o se pide la devolución a ARCA al año siguiente.')],
  js="""let MK=null,V=null,listo=false;
const cot=id=>MK&&MK.items?MK.items.find(i=>i.id===id&&i.v):null;
const p2=n=>(+n).toLocaleString('es-AR',{minimumFractionDigits:2,maximumFractionDigits:2});
const lnk=t=>t.url?` <a href="${FIN.esc(t.url)}" target="_blank" rel="noopener" style="color:var(--sky)">${FIN.esc(t.f||'Fuente')}</a>`:(t.f?` <span style="color:var(--mute)">${FIN.esc(t.f)}</span>`:'');
let prevDest='';
function fillCur(D){const s=$('cur'),fx=D.fx&&cot(D.fx),pv=s.value;
  s.innerHTML=(D.mon!=='USD'&&fx?`<option value="L">${FIN.esc(D.monN)}</option>`:'')+'<option value="USD">dólares</option>';
  if(prevDest!==D.id){s.value=s.options[0].value;$('mon').value=D.mon==='USD'||!fx?'500':String(D.ej||1000);prevDest=D.id}else if([...s.options].some(o=>o.value===pv))s.value=pv}
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!MK||!V){tot.textContent='—';sum.textContent=!listo?'Cargando cotizaciones...':'No pudimos cargar las cotizaciones. Probá de nuevo en un rato.';rows.innerHTML='';return}
  const D=V.destinos.find(x=>x.id===$('dest').value)||V.destinos[0];fillCur(D);
  const g=$('gas').value,M=num($('mon').value),loc=$('cur').value==='L',fx=D.fx?cot(D.fx):null;
  $('lpix').hidden=!D.pix;$('leur').hidden=!D.eur;
  const TF=D.taxfree&&g==='comp'?D.taxfree:null;$('ltf').hidden=!TF;if(TF){const sl=$('tfp'),pv=sl.value;if(sl.dataset.d!==D.id){sl.innerHTML=TF.map((x,i)=>`<option value="${i}">${FIN.esc(x.n)}</option>`).join('');sl.dataset.d=D.id}else if(pv)sl.value=pv}
  const of=cot('usd_oficial'),mep=cot('usd_bolsa'),may=cot('usd_mayorista')||of,tj=cot('usd_tarjeta');
  if(!of||!may){tot.textContent='—';sum.textContent='No hay cotización del dólar oficial hoy.';rows.innerHTML='';return}
  if(!M){tot.textContent='—';sum.textContent='Cargá cuánto vas a gastar.';rows.innerHTML='';return}
  const usd=loc?M*fx.v/may.v:M,lc=loc?M:(fx?M*may.v/fx.v:null);
  const dol=mep&&mep.v<of.v?{v:mep.v,n:'MEP'}:{v:of.v,n:'oficial'};
  const tar=tj?tj.v:of.v*(1+V.percepcion.pct/100);
  const hoy=new Date().toISOString().slice(0,10);
  const dc=D.desc&&D.desc.gastos.includes(g)&&hoy<=D.desc.hasta?D.desc.pct/100:0;
  const casa=num($('casa').value)/100;
  const ops=[],fin=[0,6].includes(new Date().getDay()),pc=V.percepcion.pct,ivaT=dc?' Ya tiene restado el IVA.':'';
  const pm=mep?mep.v:dol.v;
  V.medios.forEach(m=>{if(m.solo&&!m.solo.includes(D.id))return;let f=null,det=m.det;
    if(m.tipo==='tarjeta'){f=usd*(1-dc)*tar;det+=` Dólar tarjeta a ${fmt(tar)}.`+ivaT}
    else if(m.tipo==='dolar'){f=usd*(1-dc)*dol.v;det+=` Sin el ${pc}%. Dólares comprados al ${dol.n} a ${fmt(dol.v)}.`+ivaT}
    else if(m.tipo==='nexo'){const c=D.mon==='USD'?0:(fin?m.finde:m.fee);f=usd*(1-dc)*pm*(1+c/100);det+=c?` En ${D.monN} cobra ${p2(c).replace(',00','')}% de comisión${fin?' (fin de semana)':''}.`:' En dólares no cobra comisión.';det+=ivaT}
    else if(m.tipo==='bybit'){f=usd*(1-dc)*of.v*(1+m.fee/100)*(1+m.conv/100)*(1+pc/100);det+=ivaT}
    else if(m.tipo==='mp'){f=usd*(1-dc)*of.v*m.ratio;det+=` Unos ${fmt(of.v*m.ratio)} por dólar el ${FIN.fecha(m.fecha)}: confirmalo en la app.`+ivaT}
    else if(m.tipo==='efectivo'){if(D.mon==='USD'){f=usd*dol.v;det='Llevás dólares comprados al '+dol.n+' y pagás con ellos.'}else{f=usd*dol.v*(1+casa);det=casa?`Dólares al ${dol.n} y ${p2(casa*100)}% de la casa de cambio.`:`Dólares al ${dol.n}, sin contar lo que cobre la casa de cambio, que suele ser más que la tarjeta.`}if(dc)det+=' En efectivo no hay descuento de IVA.'}
    else if(m.tipo==='eur'){if(!D.eur)return;const e=num($('eur').value);if(e&&lc!=null){f=lc*e;det=`Con la cotización de tu banco: ${fmt(e)} por euro.`}else det='Cargá arriba la cotización del euro de tu banco para compararlo.'}
    else if(m.tipo==='pix'){if(!D.pix||lc==null)return;const pv=num($('pix').value);
      if(pv)ops.push({n:'Pix con tu billetera',f:lc*pv,det:`Con la cotización que cargaste: ${fmt(pv)} por real.`,src:m});
      V.pix.billeteras.forEach(b=>ops.push({n:'Pix con '+b.n,f:lc*b.v,det:`${fmt(b.v)} por real el ${FIN.fecha(V.pix.fecha)} (${V.pix.fuente}). Cambia durante el día.`,src:m}));return}
    ops.push({n:m.tipo==='efectivo'&&D.mon!=='USD'?'Dólares en efectivo cambiados allá':m.n,f,det,src:m})});
  const ok=ops.filter(x=>x.f!=null).sort((a,b)=>a.f-b.f),top=ok[0],tp0=ok.find(x=>x.src&&x.src.tipo==='tarjeta');
  tot.textContent=top.n;
  const mf0=n=>loc?p2(n)+' '+D.monN:'US$ '+p2(n);sum.textContent=`Te sale unos ${fmt(top.f)}`+(tp0&&tp0.f>top.f?`, ${fmt(tp0.f-top.f)} menos que con tarjeta pagando en pesos.`:'.')+(dc?` Precio: ${mf0(M)}. Con tarjeta te cobran ${mf0(M*(1-dc))}, porque ${D.n} no les cobra IVA a los turistas.`:'');
  const max=Math.max(...ok.map(x=>x.f));
  rows.innerHTML=ok.concat(ops.filter(x=>x.f==null)).map(x=>x.f==null?row(FIN.esc(x.n),'—',FIN.esc(x.det)):
    `<div class="row"><b>${FIN.esc(x.n)}</b><span class="v">${fmt(x.f)}</span><em>${FIN.esc(x.det)}${x.src&&x.src.url?lnk(x.src):''}</em><i style="grid-column:1/-1;display:block;height:6px;border-radius:3px;background:${x===top?'var(--sky)':'var(--line)'};width:${Math.max(4,x.f/max*100)}%"></i></div>`).join('')
    +row('Tu gasto',(loc?p2(M)+' '+FIN.esc(D.monN):'US$ '+p2(M)),`Equivale a US$ ${p2(usd)}`+(loc?` (cotización BCRA del ${FIN.fecha(fx.f)}).`:'.'));
  const mf=n=>loc?p2(n)+' '+FIN.esc(D.monN):'US$ '+p2(n);
  if(dc){const ref=ok.find(x=>x.src&&x.src.tipo==='dolar');msg.innerHTML+=`<div class="topes" style="border-color:var(--sky)"><h3>Tu beneficio: ${Math.round(dc*100)}% menos por el IVA</h3><ul><li><b>Precio en ${FIN.esc(D.n)}</b><span>${mf(M)}</span></li><li><b>Te cobran si pagás con tarjeta</b><span>${mf(M*(1-dc))}</span><em>Cualquier tarjeta emitida en Argentina: crédito, débito o prepaga.</em></li><li><b>Te ahorrás</b><span>${mf(M*dc)}</span>${ref?`<em>Unos ${fmt(usd*dc*dol.v)} con tus dólares. En efectivo pagás el precio completo.</em>`:''}</li></ul><small>${FIN.esc(D.desc.norma)}, hasta el ${FIN.fecha(D.desc.hasta)}.${lnk(D.desc)}</small></div>`}
  if(TF){const t=TF[+$('tfp').value||0],r=t.iva/(100+t.iva),lcM=loc?M:lc;let h=`<div class="topes" style="border-color:var(--sky)"><h3>Devolución de impuestos por tus compras en ${FIN.esc(t.n)}</h3><ul><li><b>Precio con ${t.imp||'IVA'} (${t.iva}%)</b><span>${mf(M)}</span></li><li><b>${t.imp||'IVA'} incluido${t.dev?'':': lo máximo que te pueden devolver'}</b><span>${mf(M*r)}</span>${t.dev?'':`<em>Unos ${fmt(usd*r*dol.v)} con tus dólares.</em>`}</li>`;
    if(t.dev)h+=`<li><b>${FIN.esc(t.op)}</b><span>${mf(M*r*t.dev/100)}</span><em>Unos ${fmt(usd*r*t.dev/100*dol.v)} con tus dólares. ${FIN.esc(t.opTxt)}</em></li>`;else if(t.neto)h+=`<li><b>Con Global Blue, Planet u otra empresa</b><span>hasta ${mf(M*t.neto/100)}</span><em>${FIN.esc(t.netoTxt)}</em></li>`;else h+=`<li><b>${FIN.esc(t.op||'Con Global Blue, Planet u otra empresa')}</b><span>menos</span><em>${FIN.esc(t.opTxt||'Te pagan enseguida pero se quedan con una comisión que no es fija: mirala en el formulario antes de firmar.')}</em></li>`;
    let mn=FIN.esc(t.minTxt);if(t.min&&lcM!=null){const base=t.minIncl?lcM:lcM/(1+t.iva/100);if(base<=t.min)mn='<b style="color:var(--pink)">Con este monto no llegás al mínimo.</b> '+mn}
    h+=`<li style="display:block"><em style="font-size:13px">${mn}</em></li></ul><small>Alícuota y requisitos: ${lnk(t)}</small></div>`;msg.innerHTML+=h}
  else if(g==='comp'&&D.tfNo)msg.innerHTML+=`<div class="warn"><b>Devolución de impuestos por compras:</b> ${FIN.esc(D.tfNo)}${D.tfUrl?lnk({f:D.tfF,url:D.tfUrl}):''}</div>`;
  if(D.aloj&&g==='aloj'){const r=1/(1+D.aloj.iva/100);msg.innerHTML+=`<div class="topes" style="border-color:var(--sky)"><h3>Tu beneficio en el hotel: sin el ${D.aloj.iva}% de impuesto</h3><ul><li><b>Precio con impuesto</b><span>${mf(M)}</span></li><li><b>Te cobran sin impuesto</b><span>${mf(M*r)}</span><em>${FIN.esc(D.aloj.txt)}</em></li><li><b>Te ahorrás</b><span>${mf(M*(1-r))}</span><em>Unos ${fmt(usd*(1-r)*dol.v)} con tus dólares. Si el precio que te pasaron ya viene sin impuesto, no hay ahorro extra.</em></li></ul><small>${lnk(D.aloj)}</small></div>`}
  if(D.desc&&D.desc.gastos.includes(g)&&hoy>D.desc.hasta)msg.innerHTML+=`<div class="warn">El beneficio de IVA de ${FIN.esc(D.n)} vencía el ${FIN.fecha(D.desc.hasta)} y no lo contamos: confirmá si lo renovaron.</div>`;
  const tp=D.tips.filter(t=>!t.gastos||t.gastos.includes(g));
  if(tp.length)msg.innerHTML+=`<div class="topes"><h3>Para tener en cuenta en ${FIN.esc(D.n)}</h3><ul>${tp.map(t=>`<li style="display:block"><b style="font-weight:400">${FIN.esc(t.t)}</b><em style="display:block;margin-top:4px">${lnk(t)}</em></li>`).join('')}</ul><small>Revisado el ${FIN.fecha(V.revisado)}.</small></div>`;
  msg.innerHTML+='<div class="topes"><h3>¿Ya te cobraron el 30% en otros viajes o compras?</h3><p>Lo que te percibieron en 2026 se puede descontar de Ganancias o Bienes Personales, o pedir que ARCA te lo devuelva desde enero de 2027. Te ayudamos a recuperarlo.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero recuperar mi 30%</button></div>';
  last=`Cómo pagar en ${D.n} (${$('gas').selectedOptions[0].text})\\nGasto: ${loc?p2(M)+' '+D.monN:'US$ '+p2(M)}\\n`+ok.map(x=>`${x.n}: ${fmt(x.f)}`).join('\\n')+'\\nResultado orientativo.';
}
(async()=>{[MK,V]=await Promise.all([FIN.load('mercado.json'),FIN.load('viajes.json')]);listo=true;
  if(V){$('dest').innerHTML=V.destinos.map(d=>`<option value="${d.id}">${FIN.esc(d.n)}</option>`).join('');
    $('pix').placeholder='Ej.: '+p2(V.pix.ref);$('pixh').textContent='Opcional. La ves en la app antes de confirmar el pago.'}
  calc()})();""")
