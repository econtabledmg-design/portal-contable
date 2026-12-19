"""Calculadoras financieras (usan los datos del agente de datos en /data). Se importa desde pages.py."""
from build import build

FIN_S = '<script src="../assets/financiero.js"></script>\n'
NOTA_FIN = 'Simulación orientativa con las tasas que los bancos informan al BCRA. No es una oferta ni una recomendación: la condición final la define cada banco.'
CARGA = "Datos del Régimen de Transparencia del BCRA, actualizados todos los días."
SIN = "Los datos de los bancos todavía no están disponibles: usá tu propia tasa."


def prestamo_js(archivo):
    return """let D=null;
const MON=()=>$('mone')?$('mone').value:'Pesos';
function pick(){return D?FIN.bancos($('bco'),$('lin'),D,+$('pla').value||0,MON()):{rk:[],linea:null}}
function calc(){
  const M=num($('mon').value),n=Math.max(1,+$('pla').value||1),sel=pick(),f=sel.linea,tea=f?f.tea:num($('tp').value),I=num($('ingr').value);
  $('tpw').hidden=!!f;
  const msg=$('msg');msg.innerHTML='';
  if(!M||!tea){$('tot').textContent='$ 0';$('sum').textContent='Cargá el monto y elegí un banco o una tasa.';$('rows').innerHTML='';return}
  const i=FIN.mensual(tea),c=FIN.cuota(M,i,n),T=c*n,uva=MON()==='UVA';
  $('tot').textContent=fmt(c);
  $('sum').textContent=`${n} cuotas · total ${fmt(T)}`+(f?` · ${f.banco}`:'')+(uva?' · cuota inicial, se ajusta por UVA':'');
  let r=row(uva?'Cuota inicial':'Cuota mensual',fmt(c),uva?'Línea en UVA: la cuota en pesos sube con la inflación.':'Sistema francés, sin IVA ni seguros.')+row('Total a pagar',fmt(T),uva?'En pesos de hoy, sin contar la inflación.':`Intereses: ${fmt(T-M)}.`)+row('Tasa efectiva anual (TEA)',FIN.pct(tea),`Mensual: ${FIN.pct(i*100)}.`);
  if(f){r+=row('Costo financiero total (CFT)',FIN.pct(f.cft),'Incluye IVA, seguros y gastos informados por el banco.')+row('Condiciones',f.plazo?`hasta ${f.plazo} meses`:'',`${FIN.esc(f.linea)} · ${FIN.esc(f.ben||'')}${f.max?` · hasta ${fmt(f.max)}`:''}${f.ing?` · ingreso mínimo ${fmt(f.ing)}`:''}. Informado al BCRA el ${FIN.fecha(f.fecha)}.`);
    if(f.max&&M>f.max)msg.innerHTML='<div class="warn">El monto supera el máximo de esta línea.</div>'}
  if(I&&f&&f.rci&&c>I*f.rci/100)msg.innerHTML+=`<div class="warn">La cuota supera el ${f.rci}% de tu ingreso que acepta el banco.</div>`;
  $('rows').innerHTML=r;
  if(sel.rk.length)msg.innerHTML+=FIN.tabla(sel.rk,x=>fmt(FIN.cuota(M,FIN.mensual(x.tea),n)),`Todos los bancos para ${n} cuotas, del más barato al más caro`);
  last=`Préstamo ${fmt(M)} en ${n} cuotas\\nCuota: ${fmt(c)}\\nTEA: ${FIN.pct(tea)}`+(f?`\\n${f.banco} · CFT ${FIN.pct(f.cft)}`:'');
}
(async()=>{D=await FIN.load('ARCHIVO');$('dat').textContent=D?'CARGA':'SIN';calc()})();""".replace('ARCHIVO', archivo).replace('CARGA', CARGA).replace('SIN', SIN)


def prest_form(monto, plazo, tasa):
    return (
        f'    <label>Monto que pedís<input id="mon" inputmode="decimal" value="{monto}"></label>\n'
        f'    <label>Plazo (meses)<input id="pla" type="number" min="1" max="480" value="{plazo}"></label>\n'
        '    <label>Moneda del préstamo<select id="mone"><option value="Pesos">Pesos (tasa fija)</option><option value="UVA">UVA (se ajusta por inflación)</option></select></label>\n'
        '    <label>Buscar banco<input id="q" type="search" placeholder="Ej.: Santander, Nación, Santa Cruz" autocomplete="off"></label>\n'
        '    <label>Banco<select id="bco"><option value="">Usar mi propia tasa</option></select><small id="dat">Cargando bancos...</small></label>\n'
        '    <label>Línea del banco<select id="lin"></select></label>\n'
        f'    <label id="tpw">Tasa efectiva anual (TEA %)<input id="tp" inputmode="decimal" value="{tasa}"></label>\n'
        '    <label>Tu ingreso mensual neto (opcional)<input id="ingr" inputmode="decimal" placeholder="Para ver si la cuota entra"></label>')


build('prestamos-personales', conv='', scripts=FIN_S, nota=NOTA_FIN,
  title='Simulador de préstamos personales 2026: tasas de todos los bancos | Estudio DMG',
  desc='Compará préstamos personales de todos los bancos de Argentina con las tasas oficiales del BCRA: cuota, TEA y costo financiero total (CFT) según monto y plazo. Se actualiza todos los días.',
  h1='¿Cuánto pagás por un préstamo personal?',
  lead='Elegí cualquier banco y compará la cuota y el costo total de todos, con las tasas que informan al Banco Central.',
  law='Régimen de Transparencia BCRA · actualizado a diario',
  form=prest_form('3000000', '24', '80'),
  totlabel='Cuota mensual',
  rulesh='Cómo leer un préstamo',
  rules=[('TEA', 'Tasa efectiva anual: el interés puro del préstamo en un año.'), ('CFT', 'Costo financiero total: suma intereses, IVA, seguros y gastos. Es el número para comparar.'), ('Sistema francés', 'La cuota es fija y al principio pagás más intereses que capital.'), ('Datos oficiales', 'Las tasas son las que cada banco informa al BCRA. La oferta final depende de tu perfil.')],
  js=prestamo_js('prestamos-personales.json'))

build('prestamos-prendarios', conv='', scripts=FIN_S, nota=NOTA_FIN,
  title='Simulador de préstamos prendarios para autos 2026: todos los bancos | Estudio DMG',
  desc='Simulá un préstamo prendario para comprar un auto con las tasas de todos los bancos de Argentina informadas al BCRA, en pesos o UVA: cuota, TEA y CFT. Actualizado todos los días.',
  h1='¿Cuánto pagás por un crédito prendario?',
  lead='Créditos para comprar un vehículo, en pesos o en UVA, con las tasas oficiales de cada banco.',
  law='Régimen de Transparencia BCRA · actualizado a diario',
  form=prest_form('10000000', '48', '45'),
  totlabel='Cuota mensual',
  rulesh='Cómo funciona un prendario',
  rules=[('Garantía', 'El vehículo queda prendado a favor del banco hasta que terminás de pagar.'), ('Pesos o UVA', 'En pesos la cuota es fija. En UVA arranca más baja pero sube con la inflación.'), ('CFT', 'Compará siempre el costo financiero total, que incluye seguros y gastos.'), ('Datos oficiales', 'Tasas informadas por cada banco al BCRA.')],
  js=prestamo_js('prestamos-prendarios.json'))

build('credito-hipotecario-uva', conv='', scripts=FIN_S, nota=NOTA_FIN,
  title='Simulador de crédito hipotecario UVA 2026: todos los bancos | Estudio DMG',
  desc='Calculá la cuota inicial de un crédito hipotecario UVA con el valor UVA del día y las tasas de todos los bancos informadas al BCRA. Ingreso necesario y comparación entre bancos.',
  h1='¿Cuánto pagás por un crédito hipotecario UVA?',
  lead='Cuota inicial en pesos y en UVAs, con el valor UVA del día y las tasas de cada banco.',
  law='Créditos UVA · Régimen de Transparencia BCRA',
  form=('    <label>Monto que pedís (en pesos)<input id="mon" inputmode="decimal" value="80000000"></label>\n'
        '    <label>Plazo (años)<input id="anios" type="number" min="1" max="40" value="20"></label>\n'
        '    <label>Buscar banco<input id="q" type="search" placeholder="Ej.: Santander, Nación, Santa Cruz" autocomplete="off"></label>\n'
        '    <label>Banco<select id="bco"><option value="">Usar mi propia tasa</option></select><small id="dat">Cargando bancos...</small></label>\n'
        '    <label>Línea del banco<select id="lin"></select></label>\n'
        '    <label id="tpw">Tasa efectiva anual sobre UVA (TEA %)<input id="tp" inputmode="decimal" value="6"></label>\n'
        '    <label>Valor UVA<input id="uva" inputmode="decimal" placeholder="Se carga solo"><small id="uvad"></small></label>\n'
        '    <label>Tu ingreso mensual neto (opcional)<input id="ingr" inputmode="decimal"></label>'),
  totlabel='Cuota inicial',
  rulesh='Cómo funciona un crédito UVA',
  rules=[('UVA', 'La deuda se mide en UVAs, que se ajustan todos los días por inflación (CER).'), ('La cuota sube', 'La cuota en UVAs es fija, pero en pesos aumenta con la inflación.'), ('Relación cuota-ingreso', 'Los bancos piden que la cuota no supere un porcentaje de tu ingreso, en general 25% a 30%.'), ('Datos oficiales', 'Valor UVA y tasas del BCRA, actualizados a diario.')],
  js="""let D=null,U=null;
function calc(){
  const M=num($('mon').value),n=Math.max(1,(+$('anios').value||1)*12),uva=num($('uva').value),I=num($('ingr').value);
  const sel=D?FIN.bancos($('bco'),$('lin'),D,n,'UVA'):{rk:[],linea:null},f=sel.linea,tea=f?f.tea:num($('tp').value);
  $('tpw').hidden=!!f;
  const msg=$('msg');msg.innerHTML='';
  if(!M||!uva||!tea){$('tot').textContent='$ 0';$('sum').textContent='Cargá el monto, el valor UVA y una tasa.';$('rows').innerHTML='';return}
  const mu=M/uva,i=FIN.mensual(tea),cu=FIN.cuota(mu,i,n),c=cu*uva,rci=(f&&f.rci)||25;
  $('tot').textContent=fmt(c);
  $('sum').textContent=`${n} cuotas · ${cu.toLocaleString('es-AR',{maximumFractionDigits:2})} UVA por mes`+(f?` · ${f.banco}`:'');
  let r=row('Deuda en UVAs',mu.toLocaleString('es-AR',{maximumFractionDigits:0})+' UVA',`${fmt(M)} ÷ ${uva.toLocaleString('es-AR')}.`)+row('Cuota en UVAs',cu.toLocaleString('es-AR',{maximumFractionDigits:2}),'Fija durante todo el crédito.')+row('Ingreso necesario',fmt(c/(rci/100)),`Para que la cuota sea el ${rci}% del ingreso.`)+row('Tasa (TEA sobre UVA)',FIN.pct(tea),'');
  if(f)r+=row('Costo financiero total (CFT)',FIN.pct(f.cft),`${FIN.esc(f.linea)} · ${FIN.esc(f.ben||'')}${f.max?` · hasta ${fmt(f.max)}`:''}. Informado el ${FIN.fecha(f.fecha)}.`);
  if(I&&c>I*rci/100)msg.innerHTML='<div class="warn">Con tu ingreso, la cuota supera el '+rci+'% que suelen aceptar los bancos.</div>';
  if(f&&f.max&&M>f.max)msg.innerHTML+='<div class="warn">El monto supera el máximo de esta línea.</div>';
  $('rows').innerHTML=r;
  if(sel.rk.length)msg.innerHTML+=FIN.tabla(sel.rk,x=>fmt(FIN.cuota(mu,FIN.mensual(x.tea),n)*uva),`Todos los bancos a ${n/12} años, del más barato al más caro`);
  last=`Hipotecario UVA ${fmt(M)} a ${n/12} años\\nCuota inicial: ${fmt(c)} (${cu.toFixed(2)} UVA)\\nTEA: ${FIN.pct(tea)}`;
}
(async()=>{[D,U]=await Promise.all([FIN.load('prestamos-hipotecarios.json'),FIN.load('indices.json')]);
  if(U&&U.uva){if(!$('uva').value)$('uva').value=String(U.uva.valor).replace('.',',');$('uvad').textContent=`Valor oficial del BCRA al ${FIN.fecha(U.uva.fecha)}.`}else $('uvad').textContent='Cargalo a mano: el valor del día no está disponible.';
  $('dat').textContent=D?'CARGA':'SIN';
  calc()})();""".replace('CARGA', CARGA).replace('SIN', SIN))

build('plazo-fijo', conv='', scripts=FIN_S, nota=NOTA_FIN,
  title='Calculadora de plazo fijo 2026: tasas de todos los bancos | Estudio DMG',
  desc='Calculá cuánto gana tu plazo fijo con las tasas de todos los bancos de Argentina informadas al BCRA. Interés, TNA y TEA según monto y días. Se actualiza todos los días.',
  h1='¿Cuánto gana tu plazo fijo?',
  lead='Elegí cualquier banco o cargá tu tasa, el monto y los días.',
  law='Régimen de Transparencia BCRA · actualizado a diario',
  form=('    <label>Monto<input id="mon" inputmode="decimal" value="1000000"></label>\n'
        '    <label>Días<input id="dias" type="number" min="1" max="3650" value="30"></label>\n'
        '    <label>Buscar banco<input id="q" type="search" placeholder="Ej.: Santander, Nación, Santa Cruz" autocomplete="off"></label>\n'
        '    <label>Banco<select id="bco"><option value="">Usar mi propia tasa</option></select><small id="dat">Cargando bancos...</small></label>\n'
        '    <label>Canal<select id="lin"></select></label>\n'
        '    <label id="tpw">Tasa nominal anual (TNA %)<input id="tp" inputmode="decimal" value="30"></label>'),
  totlabel='Ganás de intereses',
  rulesh='Cómo se calcula un plazo fijo',
  rules=[('TNA', 'Tasa nominal anual: la que suelen publicitar los bancos.'), ('Interés', 'Monto × TNA × días ÷ 365.'), ('TEA', 'Si renovás todo cada 30 días, la ganancia anual efectiva es mayor que la TNA.'), ('Datos oficiales', 'Las tasas son las que cada banco informa al BCRA. Puede variar según el canal (online o sucursal).')],
  js="""let D=null;
const tnaDe=f=>(Math.pow(1+f.tea/100,30/365)-1)*365/30*100;
const filaPF=(x,M,d)=>`<div class="row"><b>${FIN.esc(x.banco)}</b><span class="v">${fmt(M*tnaDe(x)/100*d/365)}</span><em>TNA ${FIN.pct(tnaDe(x))} · ${FIN.esc(x.canal||'')}</em></div>`;
function calc(){
  const M=num($('mon').value),d=Math.max(1,+$('dias').value||30);
  let f=null,rk=[];
  if(D){const s=FIN.bancos($('bco'),$('lin'),D,0,null);f=s.linea;rk=s.rk}
  $('tpw').hidden=!!f;
  const tna=f?tnaDe(f):num($('tp').value);
  const msg=$('msg');msg.innerHTML='';
  if(!M||!tna){$('tot').textContent='$ 0';$('sum').textContent='Cargá el monto y la tasa.';$('rows').innerHTML='';return}
  const int=M*tna/100*d/365,tea=(Math.pow(1+tna/100*30/365,365/30)-1)*100;
  $('tot').textContent=fmt(int);
  $('sum').textContent=`Al final cobrás ${fmt(M+int)}`+(f?` · ${f.banco}`:'');
  $('rows').innerHTML=row('TNA',FIN.pct(tna),'Tasa nominal anual.')+row('TEA',FIN.pct(tea),'Si renovás capital e intereses cada 30 días.')+row('Monto final',fmt(M+int),`${d} días.`)+(f?row('Condiciones',f.dias?`desde ${f.dias} días`:'',`${FIN.esc(f.canal||'')}${f.min?` · mínimo ${fmt(f.min)}`:''}. Informado el ${FIN.fecha(f.fecha)}.`):'');
  const q=FIN.q();if(q)rk=rk.filter(x=>FIN.norm(x.banco).includes(q));
  if(D&&q&&!rk.length)msg.innerHTML='<div class="warn">Ningún banco coincide con la búsqueda.</div>';
  if(rk.length)msg.innerHTML=`<div class="rows"><div class="row"><b>Todos los bancos para ${d} días, del que más paga al que menos (${rk.length})</b><span></span></div>`+(q?rk:rk.slice(0,10)).map(x=>filaPF(x,M,d)).join('')+(rk.length>10&&!q?`<details><summary style="cursor:pointer;padding:12px 0;color:var(--sky)">Ver los ${rk.length} bancos</summary>`+rk.slice(10).map(x=>filaPF(x,M,d)).join('')+'</details>':'')+'</div>';
  last=`Plazo fijo ${fmt(M)} a ${d} días\\nIntereses: ${fmt(int)}\\nTNA: ${FIN.pct(tna)}`;
}
(async()=>{D=await FIN.load('plazos-fijos.json');if(D)D.forEach(x=>{x.cft=-x.tea;x.linea=x.canal||'';x.ben=''});$('dat').textContent=D?'CARGA':'SIN';calc()})();""".replace('CARGA', CARGA).replace('SIN', SIN))

# ---------------------------------------------------------------- Fondos comunes de inversión
build('fondos-comunes-de-inversion', conv='', scripts=FIN_S,
  nota='Resultado orientativo: usa el rendimiento reciente de cada fondo, que puede cambiar. Los fondos comunes no tienen rendimiento garantizado. No es una recomendación de inversión.',
  title='Calculadora de fondos comunes de inversión (FCI) 2026: cuánto rinde cada uno | Estudio DMG',
  desc='Compará cuánto rinden los fondos comunes de inversión en pesos (money market y renta fija) de Argentina y cuánto ganarías con tu plata, frente al mejor plazo fijo. Datos diarios de CAFCI.',
  h1='¿Cuánto rinde tu plata en un fondo común?',
  lead='Rendimiento reciente de los fondos en pesos de Argentina, actualizado todos los días, comparado con el mejor plazo fijo.',
  law='Valores de cuotaparte informados a CAFCI · actualizado a diario',
  form=('    <label>Tipo de fondo<select id="tip"><option value="mercadoDinero">Money market (rescate inmediato, como las billeteras)</option><option value="rentaFija">Renta fija (rescate en 24 a 48 h)</option></select></label>\n'
        '    <label>Monto<input id="mon" inputmode="decimal" value="1000000"></label>\n'
        '    <label>Días<input id="dias" type="number" min="1" max="3650" value="30"></label>\n'
        '    <label>Buscar fondo<input id="q" type="search" placeholder="Ej.: Fima, Galicia, 1810, Mercado" autocomplete="off"></label>\n'
        '    <label>Fondo<select id="fon"></select><small id="dat">Cargando fondos...</small></label>'),
  totlabel='Ganarías aproximadamente',
  rulesh='Cómo funcionan los fondos comunes de inversión',
  rules=[('Cuotapartes', 'Al invertir comprás cuotapartes. Lo que ganás sale de cuánto sube el valor de la cuotaparte entre que entrás y salís.'),
         ('Rendimiento reciente', 'Calculamos cuánto subió la cuotaparte de cada fondo en los últimos días y lo llevamos a una tasa anual para compararla con un plazo fijo.'),
         ('Money market', 'Invierten en plazos fijos y cauciones de muy corto plazo. Se rescatan en el momento y rinden parecido a un plazo fijo, todos los días.'),
         ('Renta fija', 'Invierten en bonos y letras. Suelen rendir algo más, pero su valor puede subir o bajar.'),
         ('Sin garantía', 'A diferencia del plazo fijo, los fondos no tienen el seguro de depósitos ni un rendimiento asegurado.')],
  js="""let D=null,PF=null;
const pc=n=>n.toLocaleString('es-AR',{minimumFractionDigits:2,maximumFractionDigits:2})+'%';
const norm=s=>String(s||'').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
const gan=(M,tea,d)=>M*(Math.pow(1+tea/100,d/365)-1);
let tipoAnt='';
function lista(){
  const T=D.tipos[$('tip').value];if(!T)return [];
  const q=norm($('q').value.trim());
  return T.fondos.filter(x=>!q||norm(x.fondo).includes(q));
}
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D){tot.textContent='$ 0';sum.textContent='Cargando los fondos...';rows.innerHTML='';return}
  const t=$('tip').value,T=D.tipos[t],L=lista(),sel=$('fon');
  const prev=sel.value;
  sel.innerHTML=L.map(x=>`<option value="${FIN.esc(x.fondo)}">${FIN.esc(x.fondo)} · ${pc(x.tna)}</option>`).join('');
  if(L.some(x=>x.fondo===prev)&&tipoAnt===t)sel.value=prev;
  tipoAnt=t;
  const f=L.find(x=>x.fondo===sel.value)||L[0];
  const M=num($('mon').value),d=Math.max(1,+$('dias').value||30);
  if(!T||!T.fondos.length){tot.textContent='$ 0';sum.textContent=T&&T.pendiente?'Estamos juntando una semana de datos para medir bien los fondos de renta fija. Mientras, mirá los money market.':'Todavía no hay datos de este tipo de fondo.';rows.innerHTML='';msg.innerHTML='';return}
  if(!f){tot.textContent='$ 0';sum.textContent='Ningún fondo coincide con la búsqueda.';rows.innerHTML='';return}
  if(!M){tot.textContent='$ 0';sum.textContent='Cargá el monto.';rows.innerHTML='';return}
  const g=gan(M,f.tea,d);
  tot.textContent=fmt(g);
  sum.textContent=`En ${d} días tendrías ${fmt(M+g)} en ${f.fondo}, si mantiene el rendimiento de los últimos ${T.dias} día${T.dias>1?'s':''}.`;
  let r=row('Rendimiento anual (TNA)',pc(f.tna),`Según la suba de la cuotaparte del ${FIN.fecha(T.desde)} al ${FIN.fecha(T.fecha)}.`)
   +row('Rendimiento efectivo anual (TEA)',pc(f.tea),'Reinvirtiendo lo que ganás.')
   +row('Tamaño del fondo',fmt(f.patrimonio),'Patrimonio administrado.');
  let best=null;
  if(PF){for(const x of PF){if(x.min&&x.min>M)continue;if(!best||x.tea>best.tea)best=x}}
  if(best){const gp=gan(M,best.tea,d),dif=g-gp;
    r+=row('Mejor plazo fijo para ese monto',fmt(gp),`${FIN.esc(best.banco)} · TEA ${pc(best.tea)} (${FIN.esc(best.canal||'')}). Tiene seguro de depósitos y tasa fija.`)
     +row(dif>=0?'El fondo te daría':'El plazo fijo te daría',fmt(Math.abs(dif))+' más','En el mismo plazo, con los rendimientos de hoy.');}
  r+=row('Fuente','CAFCI · '+FIN.fecha(T.fecha),`Valores de cuotaparte vía <a href="${D.url}" target="_blank" rel="noopener" style="color:inherit">ArgentinaDatos</a>. Se actualiza todos los días hábiles.`);
  rows.innerHTML=r;
  const fila=x=>`<div class="row"><b>${FIN.esc(x.fondo)}</b><span class="v">${fmt(gan(M,x.tea,d))}</span><em>TNA ${pc(x.tna)}</em></div>`;
  msg.innerHTML=`<div class="rows"><div class="row"><b>Fondos ${T.nombre.toLowerCase()} para ${d} días, del que más rinde al que menos (${L.length})</b><span></span></div>`+L.slice(0,10).map(fila).join('')
   +(L.length>10?`<details><summary style="cursor:pointer;padding:12px 0;color:var(--sky)">Ver los ${L.length} fondos</summary>`+L.slice(10).map(fila).join('')+'</details>':'')+'</div>'
   +'<div class="topes"><h3>¿No sabés dónde poner tu plata?</h3><p>Fondo, plazo fijo, dólar o bonos: depende de cuándo la vas a necesitar y cuánto riesgo querés correr. Lo vemos con vos.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero asesoramiento financiero</button></div>'
   +'<div class="warn">Rendimientos pasados no aseguran rendimientos futuros. Antes de invertir, leé el reglamento del fondo.</div>';
  last=`Fondo común: ${f.fondo}\\nMonto: ${fmt(M)} a ${d} días\\nGanancia estimada: ${fmt(g)} (TNA ${pc(f.tna)})\\nResultado orientativo.`;
}
(async()=>{D=await FIN.load('fci.json');PF=await FIN.load('plazos-fijos.json');
  $('dat').textContent=D?'Fondos en pesos con más de $1.000 millones. Ordenados por rendimiento.':'No se pudieron cargar los fondos. Probá más tarde.';calc()})();""")
