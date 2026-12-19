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
