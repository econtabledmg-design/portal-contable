"""Calculadoras financieras nuevas: plazo fijo UVA, compra de dólares y comparador de inversiones en pesos.
Se importa desde pages.py. Usan data/*.json que generan los agentes de datos (BCRA, CAFCI, DolarAPI)."""
from build import build

FIN_S = '<script src="../assets/financiero.js"></script>\n'
NOTA_INV = 'Simulación orientativa con datos públicos del día. No es una oferta ni una recomendación de inversión: las tasas cambian y la inflación futura es una estimación.'

# Funciones comunes de las tres páginas
COMUN = """const pc=n=>(+n).toLocaleString('es-AR',{minimumFractionDigits:2,maximumFractionDigits:2})+'%';
const fin=(M,tea,d)=>M*Math.pow(1+tea/100,d/365);
const inflDe=m=>{const i=m&&m.items&&m.items.find(x=>x.id==='inflacion');return i?i.v:null};
const btnAse=(t,b)=>`<div class="topes"><h3>${t}</h3><p>${b}</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero asesoramiento financiero</button></div>`;
"""

# ---------------------------------------------------------------- Plazo fijo UVA
build('plazo-fijo-uva', conv='', scripts=FIN_S, nota=NOTA_INV,
  title='Simulador de plazo fijo UVA 2027: tradicional y precancelable, a 90 días | Estudio DMG',
  desc='Simulá un plazo fijo UVA a 90 días o precancelable con las tasas de cada banco informadas al BCRA y la inflación que esperás, y comparalo con el plazo fijo tradicional.',
  h1='¿Conviene un plazo fijo UVA?',
  lead='Te ajusta por inflación (UVA) y además paga una tasa fija. Simulalo con las tasas de los bancos y comparalo con el plazo fijo común.',
  law='Plazos fijos en UVA · BCRA (mínimo 90 días) · tasas del Régimen de Transparencia',
  form=('    <label>Monto<input id="mon" inputmode="decimal" value="1000000"></label>\n'
        '    <label>Días<input id="dias" type="number" min="90" max="1095" value="180"><small>Mínimo 90 días.</small></label>\n'
        '    <label>Inflación mensual que esperás (%)<input id="inf" inputmode="decimal" value="2"><small id="infh">Por defecto, el último dato del INDEC.</small></label>\n'
        '    <label>Buscar banco<input id="q" type="search" placeholder="Ej.: Nación, Provincia, Galicia" autocomplete="off"></label>\n'
        '    <label>Banco<select id="bco"></select><small id="dat">Cargando bancos...</small></label>\n'
        '    <label id="tpw">Tasa fija anual sobre UVA (%)<input id="tp" inputmode="decimal" value="1"></label>'),
  totlabel='Ganarías aproximadamente',
  rulesh='Cómo funciona el plazo fijo UVA',
  rules=[('Ajuste por UVA', 'Tu plata se convierte en UVA el día que lo hacés y se vuelve a pesos al vencimiento. La UVA sube con la inflación (índice CER).'),
         ('Tasa fija', 'Encima del ajuste, el banco paga una tasa anual chica (suele ser de 0% a 1%).'),
         ('Plazo mínimo', 'Es de 90 días. En la versión precancelable podés retirar la plata antes (desde el día 30), pero cobrás una tasa fija menor y perdés el ajuste.'),
         ('Rezago', 'La UVA refleja la inflación con un atraso de alrededor de un mes y medio. Si la inflación baja, el UVA tarda en reflejarlo; si sube, también.'),
         ('Cuándo conviene', 'Si la inflación que viene es mayor que la tasa del plazo fijo tradicional, el UVA rinde más. Abajo te mostramos esa inflación de equilibrio.')],
  js=COMUN + """let U=null,PF=null,MK=null,base=null,ini=0;
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  const M=num($('mon').value),d=Math.max(1,+$('dias').value||180),inf=num($('inf').value)/100;
  const q=FIN.norm($('q').value.trim()),sel=$('bco'),prev=sel.value;
  if(!U)ini=0;const L=(U||[]).filter(x=>!q||FIN.norm(x.banco).includes(q));
  sel.innerHTML='<option value="">Usar mi propia tasa</option>'+L.map(x=>`<option value="${U.indexOf(x)}">${FIN.esc(x.banco)} · ${x.pre?'precancelable':'tradicional'} · ${pc(x.tea)}</option>`).join('');
  const ids=L.map(x=>String(U.indexOf(x)));if(prev===''&&!ini&&L.length){sel.value=ids[0];ini=1}else if(q&&L.length&&!ids.includes(prev))sel.value=ids[0];else if([...sel.options].some(o=>o.value===prev))sel.value=prev;
  const f=sel.value!==''?U[+sel.value]:null;
  $('tpw').hidden=!!f;
  const tea=f?f.tea:num($('tp').value);
  if(!M){tot.textContent='$ 0';sum.textContent='Cargá el monto.';rows.innerHTML='';return}
  const fu=Math.pow(1+inf,d/(365/12)),fM=M*fu*Math.pow(1+tea/100,d/365),g=fM-M;
  tot.textContent=fmt(g);
  sum.textContent=`Al final cobrarías unos ${fmt(fM)}${f?' en '+f.banco:''}, si la inflación es del ${pc(inf*100)} por mes.`;
  let r=row('Ajuste por UVA',fmt(M*fu-M),`La UVA subiría un ${pc((fu-1)*100)} en ${d} días.`)
   +row('Tasa fija',fmt(fM-M*fu),`${pc(tea)} anual sobre el capital ajustado.`)
   +row('Monto final',fmt(fM),'Antes de cualquier impuesto o comisión.');
  if(f)r+=row('Condiciones',f.pre?'Precancelable':'No se puede retirar antes',`${FIN.esc(f.linea)}${f.min?' · mínimo '+fmt(f.min):''}. Informado al BCRA el ${FIN.fecha(f.fecha)}.`);
  if(base){const fP=fin(M,base.tea,d),ieq=Math.pow((1+base.tea/100)/(1+tea/100),(365/12)/365)-1;
    r+=row('Plazo fijo tradicional (el que más paga)',fmt(fP-M),`${FIN.esc(base.banco)} · TEA ${pc(base.tea)}, renovando cada 30 días.`)
     +row('Inflación de equilibrio',pc(ieq*100)+' por mes',`Con más inflación que esto, el UVA rinde más que el tradicional; con menos, rinde menos.`);
    msg.innerHTML=`<div class="warn">${fM>=fP?'Con la inflación que cargaste, el UVA rinde más':'Con la inflación que cargaste, el tradicional rinde más'} (diferencia ${fmt(Math.abs(fM-fP))}).</div>`;}
  if(MK&&MK.items){const u=MK.items.find(x=>x.id==='uva');if(u)r+=row('Valor de la UVA hoy','$ '+u.v.toLocaleString('es-AR',{minimumFractionDigits:2}),'Fuente: BCRA.')}
  if(d<90)msg.innerHTML='<div class="warn">El plazo mínimo de un plazo fijo UVA es de 90 días.</div>'+msg.innerHTML;
  rows.innerHTML=r;
  msg.innerHTML+=btnAse('¿UVA, tradicional o fondo común?','Depende de cuándo necesitás la plata y qué esperás de la inflación. Lo vemos con vos.');
  last=`Plazo fijo UVA ${fmt(M)} a ${d} días\\nInflación supuesta: ${pc(inf*100)} mensual\\nGanancia estimada: ${fmt(g)}\\nResultado orientativo.`;
}
(async()=>{[U,PF,MK]=await Promise.all([FIN.load('plazos-fijos-uva.json'),FIN.load('plazos-fijos.json'),FIN.load('mercado.json')]);
  const i=inflDe(MK);if(i){$('inf').value=String(i).replace('.',',');$('infh').textContent='Por defecto, la última inflación mensual del INDEC ('+String(i).replace('.',',')+'%). Cambiala si esperás otra.'}
  if(PF)base=PF.filter(x=>!x.min||x.min<=num($('mon').value)).sort((a,b)=>b.tea-a.tea)[0]||null;
  $('dat').textContent=U&&U.length?'Tasas que cada banco informa al BCRA, actualizadas a diario.':'Las tasas de los bancos todavía no están disponibles: usá tu propia tasa.';
  calc()})();""")

# ---------------------------------------------------------------- Compra de dólares
build('compra-de-dolares', conv='', scripts=FIN_S,
  nota='Cotizaciones de referencia del día. Cada banco, broker o app tiene su propio precio y puede cobrar comisiones.',
  title='Calculadora para comprar dólares hoy: oficial, MEP, blue, cripto y tarjeta | Estudio DMG',
  desc='Calculá cuántos dólares comprás con tus pesos (o cuántos pesos necesitás) al dólar oficial, MEP, blue, cripto y tarjeta, con los impuestos vigentes y cotizaciones actualizadas.',
  h1='¿Cuántos dólares podés comprar?',
  lead='Compará todos los tipos de dólar con la cotización de hoy y los impuestos que corresponden a cada uno.',
  law='Percepción 30% solo en consumos con tarjeta (RG ARCA 5617/2024) · cotizaciones DolarAPI',
  form=('    <label>¿Qué querés calcular?<select id="modo"><option value="p">Tengo pesos: ¿cuántos dólares compro?</option><option value="u">Quiero dólares: ¿cuántos pesos necesito?</option></select></label>\n'
        '    <label id="lm">Pesos que tenés<input id="mon" inputmode="decimal" value="1000000"></label>\n'
        '    <label>Tipo de dólar<select id="tip"><option value="usd_oficial">Oficial (en tu banco)</option><option value="usd_bolsa">MEP (con bonos, en tu banco o broker)</option><option value="usd_cripto">Cripto (USDT)</option><option value="usd_blue">Blue (informal)</option><option value="usd_tarjeta">Tarjeta (consumos en el exterior)</option></select></label>\n'
        '    <label>Comisión del banco o broker (%)<input id="com" inputmode="decimal" placeholder="0"><small>Opcional. Algunos cobran entre 0,5% y 1%.</small></label>'),
  totlabel='Resultado',
  rulesh='Qué tenés que saber de cada dólar',
  rules=[('Oficial', 'Desde abril de 2025 las personas pueden comprar en el banco sin límites y sin la percepción del 30%. Cada banco fija su precio.'),
         ('MEP', 'Se compra con bonos en pesos y se venden en dólares. Es legal, sin impuestos y sin límite, pero el precio cambia minuto a minuto.'),
         ('Tarjeta', 'Los consumos en dólares con tarjeta pagan el oficial más 30% de percepción de Ganancias o Bienes Personales. Si pagás el resumen con dólares propios, no hay recargo.'),
         ('Percepción recuperable', 'El 30% no es un impuesto final: se descuenta de Ganancias o Bienes Personales, o se pide la devolución a ARCA al año siguiente.'),
         ('Blue', 'Es el mercado informal: no tiene respaldo legal ni comprobante.')],
  js=COMUN + """let MK=null;
const NOM={usd_oficial:'Oficial',usd_bolsa:'MEP',usd_cripto:'Cripto',usd_blue:'Blue',usd_tarjeta:'Tarjeta'};
const fu=n=>'US$ '+n.toLocaleString('es-AR',{minimumFractionDigits:2,maximumFractionDigits:2});
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  const u=$('modo').value==='u';$('lm').firstChild.textContent=u?'Dólares que querés':'Pesos que tenés';
  if(!MK){tot.textContent='—';sum.textContent='Cargando cotizaciones...';rows.innerHTML='';return}
  const M=num($('mon').value),c=num($('com').value)/100,t=$('tip').value;
  const cot=id=>{const x=MK.items.find(i=>i.id===id);return x?x:null};
  const efect=id=>{const x=cot(id);return x?x.v*(1+c):null};
  if(!M){tot.textContent='—';sum.textContent='Cargá el monto.';rows.innerHTML='';return}
  const p=efect(t);if(!p){tot.textContent='—';sum.textContent='No hay cotización para ese dólar.';rows.innerHTML='';return}
  tot.textContent=u?fmt(M*p):fu(M/p);
  sum.textContent=`Dólar ${NOM[t].toLowerCase()} a ${fmt(p)}${c?' con comisión':''}. Cotización del ${FIN.fecha(cot(t).f)}.`;
  let r='';
  if(t==='usd_tarjeta'){const o=cot('usd_oficial');if(o){const per=u?M*o.v*.3:M/p*o.v*.3;
    r+=row('Dólar oficial',fmt(o.v),'Precio base del consumo.')+row('Percepción 30%',fmt(per),'A cuenta de Ganancias o Bienes Personales. Se puede recuperar.')}}
  r+=Object.keys(NOM).map(id=>{const v=efect(id);if(!v)return'';return row(NOM[id]+(id===t?' (elegido)':''),u?fmt(M*v):fu(M/v),`A ${fmt(v)} por dólar.`)}).join('');
  rows.innerHTML=r;
  const o=efect('usd_oficial'),m=efect('usd_bolsa');
  if(o&&m)msg.innerHTML=`<div class="warn">Hoy el más barato para comprar es el ${o<=m?'oficial':'MEP'}. Si tenés gastos en dólares con tarjeta, pagar el resumen con dólares comprados al oficial te ahorra el 30% de percepción.</div>`;
  msg.innerHTML+='<div class="topes"><h3>¿Te cobraron percepciones del 30%?</h3><p>Las que te cobraron en 2026 se pueden descontar de Ganancias o Bienes Personales, o pedir su devolución a ARCA desde enero de 2027. Te ayudamos con el trámite.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero recuperar mis percepciones</button></div>';
  last=u?`${fu(M)} al dólar ${NOM[t]}: ${fmt(M*p)}`:`${fmt(M)} al dólar ${NOM[t]}: ${fu(M/p)}`;
}
(async()=>{MK=await FIN.load('mercado.json');calc()})();""")

# ---------------------------------------------------------------- Comparador
build('donde-invertir-pesos', conv='', scripts=FIN_S, nota=NOTA_INV,
  title='¿Dónde rinde más tu plata? Comparador de plazo fijo, UVA, FCI y billeteras 2027 | Estudio DMG',
  desc='Compará cuánto ganás con un plazo fijo, un plazo fijo UVA, un fondo money market o billeteras como Mercado Pago, Ualá, Naranja X y Personal Pay, con tasas de hoy y contra la inflación.',
  h1='¿Dónde rinde más tu plata?',
  lead='Cargá cuánto querés invertir y por cuánto tiempo. Te comparamos las opciones en pesos con las tasas de hoy y te decimos cuáles le ganan a la inflación.',
  law='Datos del día: BCRA (plazos fijos), CAFCI (fondos, Mercado Pago y Personal Pay) y tasas que publican Ualá, Naranja X y otras billeteras',
  form=('    <label>Monto<input id="mon" inputmode="decimal" value="1000000"></label>\n'
        '    <label>Días<input id="dias" type="number" min="1" max="1095" value="90"></label>\n'
        '    <label>Inflación mensual que esperás (%)<input id="inf" inputmode="decimal" value="2"><small id="infh">Para saber si le ganás a la inflación.</small></label>\n'
        '    <label>Tasa de tu billetera o cuenta (TNA %)<input id="bil" inputmode="decimal" placeholder="Ej.: la de tu banco u otra app"><small>Opcional, si usás otra billetera o cuenta. La ves en la app.</small></label>'),
  totlabel='La opción que más rinde',
  rulesh='Cómo comparamos las opciones',
  rules=[('Plazo fijo', 'El banco que más paga hoy según el BCRA, renovando cada 30 días. Tasa fija y seguro de depósitos.'),
         ('Plazo fijo UVA', 'Ajusta por inflación más una tasa fija. Necesita al menos 90 días.'),
         ('Fondo money market', 'El que mejor rindió últimamente. Se rescata en el momento, pero el rendimiento no está garantizado.'),
         ('Billeteras', 'Mercado Pago y Personal Pay invierten tu saldo en un fondo money market: usamos lo que rindió ese fondo según CAFCI. Ualá y Naranja X pagan una tasa fija hasta un tope de monto: la tomamos de su sitio. También sumamos otras que informan su tasa, y la tuya si la cargás.'),
         ('Contra la inflación', 'Ganancia real es lo que te queda después de descontar la inflación que cargaste.')],
  js=COMUN + """let PF=null,U=null,F=null,MK=null;
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  const M=num($('mon').value),d=Math.max(1,+$('dias').value||90),inf=num($('inf').value)/100,bil=num($('bil').value);
  if(!M){tot.textContent='—';sum.textContent='Cargá el monto.';rows.innerHTML='';return}
  const fi=Math.pow(1+inf,d/(365/12));
  const op=[];
  if(PF){const b=PF.filter(x=>!x.min||x.min<=M).sort((a,c)=>c.tea-a.tea)[0];if(b)op.push({n:'Plazo fijo',det:`${b.banco} · TEA ${pc(b.tea)}`,f:fin(M,b.tea,d)})}
  if(U&&U.length){const b=U.filter(x=>!x.min||x.min<=M).sort((a,c)=>c.tea-a.tea)[0];
    if(b)op.push(d>=90?{n:'Plazo fijo UVA',det:`${b.banco} · inflación + ${pc(b.tea)}`,f:M*fi*Math.pow(1+b.tea/100,d/365)}:{n:'Plazo fijo UVA',det:'Necesita 90 días o más',f:null})}
  if(F&&F.tipos&&F.tipos.mercadoDinero&&F.tipos.mercadoDinero.fondos.length){const b=F.tipos.mercadoDinero.fondos[0];op.push({n:'Fondo money market',det:`${b.fondo} · TEA ${pc(b.tea)}`,f:fin(M,b.tea,d)})}
  const hoyS=new Date().toISOString().slice(0,10);
  if(F&&F.billeteras_conocidas)F.billeteras_conocidas.forEach(b=>{
    if(b.tipo==='fci'){op.push({n:'Billetera '+b.entidad,det:`Invierte en el fondo ${b.fondo} · TNA ${pc(b.tna)} (lo que rindió al ${FIN.fecha(b.fecha)}, puede variar)`,f:fin(M,b.tea,d)});return}
    const base=b.min&&M<b.min?0:Math.min(M,b.tope||M);
    let det=b.min&&M<b.min?`Rinde desde ${fmt(b.min)}`:`Cuenta remunerada · TNA ${pc(b.tna)}`+(b.tope?` hasta ${fmt(b.tope)}${M>b.tope?' (el resto no rinde)':''}`:'');
    if(b.condicion)det+=`. ${b.condicion}`;
    det+=(b.revisar||(b.hasta&&hoyS>b.hasta))?`. La tasa puede haber cambiado: confirmala en la app`:`. Tasa publicada en su sitio (revisada el ${FIN.fecha(b.control||b.revisado)})`;
    op.push({n:'Billetera '+b.entidad,det,f:M+base*(Math.pow(1+b.tna/36500,d)-1)})});
  if(F&&F.billeteras)F.billeteras.slice(0,3).forEach(b=>op.push({n:'Billetera '+b.entidad,det:`TEA ${pc(b.tea)} (informada el ${FIN.fecha(b.fecha)})`,f:fin(M,b.tea,d)}));
  if(bil)op.push({n:'Tu billetera o cuenta',det:`TNA ${pc(bil)}, con interés diario`,f:M*Math.pow(1+bil/36500,d)});
  op.push({n:'Dejarla quieta',det:'Caja de ahorro o efectivo',f:M});
  const ok=op.filter(x=>x.f!=null).sort((a,b)=>b.f-a.f),top=ok[0];
  tot.textContent=top.n;
  sum.textContent=`Ganarías ${fmt(top.f-M)} en ${d} días (${top.det}).`;
  const max=Math.max(...ok.map(x=>x.f-M),1),real=M*fi;
  rows.innerHTML=ok.concat(op.filter(x=>x.f==null)).map(x=>{
    if(x.f==null)return row(x.n,'—',x.det);
    const g=x.f-M,re=x.f-real;
    return `<div class="row"><b>${FIN.esc(x.n)}</b><span class="v">${fmt(g)}</span><em>${FIN.esc(x.det)}. ${re>=0?'Le gana':'Pierde'} a la inflación por ${fmt(Math.abs(re))}.</em><i style="grid-column:1/-1;display:block;height:6px;border-radius:3px;background:${re>=0?'var(--sky)':'var(--pink)'};width:${Math.max(2,g/max*100)}%"></i></div>`}).join('');
  msg.innerHTML=`<div class="warn">Para no perder contra la inflación en ${d} días, tu plata tendría que pasar de ${fmt(M)} a ${fmt(real)}.</div>`
   +btnAse('¿Querés armar un plan para tus ahorros?','Fondos, plazos fijos, dólar o bonos según tus objetivos y cuándo necesitás la plata. Te asesoramos.');
  last=`Comparación para ${fmt(M)} a ${d} días\\n`+ok.map(x=>`${x.n}: ${fmt(x.f-M)}`).join('\\n')+'\\nResultado orientativo.';
}
(async()=>{[PF,U,F,MK]=await Promise.all(['plazos-fijos.json','plazos-fijos-uva.json','fci.json','mercado.json'].map(n=>FIN.load(n)));
  const i=inflDe(MK);if(i){$('inf').value=String(i).replace('.',',');$('infh').textContent='Por defecto, la última inflación mensual del INDEC ('+String(i).replace('.',',')+'%).'}
  calc()})();""")
