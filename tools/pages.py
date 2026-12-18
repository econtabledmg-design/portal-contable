import sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from build import build

build('aguinaldo',
  title='Calculadora de aguinaldo (SAC) 2026: completo o proporcional | Estudio DMG',
  desc='Calculá gratis tu aguinaldo de junio o diciembre en Argentina: completo o proporcional por ingreso o egreso en el semestre, bruto y neto estimado.',
  h1='¿Cuánto vas a cobrar de aguinaldo?',
  lead='Calculá el sueldo anual complementario del semestre, completo o proporcional si entraste o te fuiste en el medio.',
  law='Ley 23.041 · Art. 121 a 123 LCT',
  form='''    <div class="two">
      <label>Semestre<select id="sem"><option value="1">1.º (enero a junio)</option><option value="2" selected>2.º (julio a diciembre)</option></select></label>
      <label>Año<input id="anio" type="number" min="2000" max="2100" value="2026"></label>
    </div>
    <label>Mejor sueldo mensual bruto del semestre
      <input id="sue" inputmode="decimal" value="1800000">
      <small>La remuneración mensual más alta del semestre, con todos los conceptos remunerativos.</small>
    </label>
    <label>Fecha de ingreso (si fue dentro del semestre)<input type="date" id="ing"></label>
    <label>Fecha de egreso (si te fuiste dentro del semestre)<input type="date" id="egr"></label>
    <label class="chk"><input type="checkbox" id="neto" checked> Mostrar neto estimado (descuentos del 17%)</label>''',
  totlabel='Aguinaldo bruto',
  rulesh='Cómo se calcula el aguinaldo',
  rules=[
    ('Cuánto es','El 50% de la mejor remuneración mensual devengada en el semestre.'),
    ('Cuándo se paga','La primera cuota vence el 30 de junio y la segunda el 18 de diciembre, con hasta 4 días hábiles de plazo.'),
    ('Proporcional','Si no trabajaste el semestre completo, cobrás la parte proporcional a los días trabajados.'),
    ('Descuentos','Lleva los aportes habituales: 11% jubilación, 3% PAMI y 3% obra social. Puede tener retención de Ganancias.'),
  ],
  js='''function calc(){
  const s=+$('sem').value,y=+$('anio').value||2026,S=num($('sue').value),ing=pd($('ing').value),egr=pd($('egr').value),neto=$('neto').checked;
  const a=new Date(y,s===1?0:6,1),b=new Date(y,s===1?5:11,s===1?30:31);
  const tot=(b-a)/DAY+1;
  const from=ing&&ing>a?ing:a,to=egr&&egr<b?egr:b;
  const msg=$('msg');msg.innerHTML='';
  if(!S||to<from){$('tot').textContent='$ 0';$('sum').textContent='Revisá el sueldo y las fechas.';$('rows').innerHTML='';return}
  const dias=Math.round((to-from)/DAY)+1,full=dias>=tot;
  const sac=S/2*(full?1:dias/tot),desc=sac*.17;
  $('tot').textContent=fmt(sac);
  $('sum').textContent=full?'Semestre completo.':`Proporcional: ${dias} de ${tot} días del semestre.`;
  const pago=s===1?'30 de junio':'18 de diciembre';
  let r=row('Aguinaldo bruto',fmt(sac),`50% de ${fmt(S)}${full?'':` × ${dias}/${tot} días`}.`);
  if(neto)r+=row('Descuentos (17%)','− '+fmt(desc),'Jubilación 11%, PAMI 3%, obra social 3%. No incluye Ganancias.')+row('Neto estimado',fmt(sac-desc),'Lo que te llegaría a la cuenta, aproximadamente.');
  r+=row('Fecha límite de pago',pago,'Con hasta 4 días hábiles de plazo para el empleador.');
  $('rows').innerHTML=r;
  if(egr&&egr<=b)msg.innerHTML='<div class="warn">Si te fuiste, el aguinaldo proporcional se cobra con la liquidación final.</div>';
  last=`Aguinaldo ${s}.º semestre ${y}\\nBruto: ${fmt(sac)}`+(neto?`\\nNeto estimado: ${fmt(sac-desc)}`:'')+'\\nResultado orientativo.';
}''')

build('vacaciones',
  conv="{sueldo:'sue',ing:'ing'}",
  title='Calculadora de vacaciones 2026: días y cuánto cobrás | Estudio DMG',
  desc='Calculá cuántos días de vacaciones te corresponden según tu antigüedad y cuánto cobrás (sueldo dividido 25), con las reglas vigentes tras la Ley 27.802.',
  h1='¿Cuántos días de vacaciones te tocan y cuánto cobrás?',
  lead='Días según tu antigüedad, valor de cada día y el plus que se cobra frente a un mes normal.',
  law='Art. 150 a 155 LCT · Ley 27.802',
  form='''    <label>Fecha de ingreso<input type="date" id="ing" value="2021-08-02"></label>
    <label>Vacaciones del año<input id="anio" type="number" min="2000" max="2100" value="2026"></label>
    <label>Sueldo mensual bruto
      <input id="sue" inputmode="decimal" value="1800000">
      <small>El sueldo vigente al tomar las vacaciones. Si tenés variables, el promedio del año o de los últimos 6 meses.</small>
    </label>''',
  totlabel='Cobrás por tus vacaciones',
  rulesh='Cómo se calculan las vacaciones',
  rules=[
    ('Días por antigüedad','14 días hasta 5 años, 21 hasta 10, 28 hasta 20 y 35 con más de 20. La antigüedad se cuenta al 31 de diciembre.'),
    ('Cuánto vale cada día','Para mensualizados, el sueldo se divide por 25 y se multiplica por los días de vacaciones.'),
    ('Si entraste en el año','Si no trabajaste al menos la mitad de los días hábiles del año, corresponde 1 día cada 20 trabajados.'),
    ('Lo nuevo de la Ley 27.802','Se pueden fraccionar por acuerdo en tramos de 7 días o más, y el aviso previo bajó de 45 a 30 días.'),
    ('Cuándo se cobran','Por adelantado, antes de empezar las vacaciones.'),
  ],
  js='''function bd(a,b){let n=0;for(let d=new Date(a);d<=b;d.setDate(d.getDate()+1)){const w=d.getDay();if(w&&w<6)n++}return n}
function calc(){
  const ing=pd($('ing').value),y=+$('anio').value||2026,S=num($('sue').value);
  const msg=$('msg');msg.innerHTML='';
  const dec=new Date(y,11,31),jan=new Date(y,0,1);
  if(!ing||!S||ing>dec){$('tot').textContent='$ 0';$('sum').textContent='Revisá la fecha de ingreso y el sueldo.';$('rows').innerHTML='';return}
  const aa=(dec-ing)/DAY/365.25;
  const esc=aa<=5?14:aa<=10?21:aa<=20?28:35;
  let dias=esc,nota=`Antigüedad al 31/12/${y}: ${Math.floor(aa)} años y ${Math.floor((aa%1)*12)} meses.`;
  if(ing>jan){
    const hab=bd(jan,dec),trab=bd(ing,dec);
    if(trab<hab/2){dias=Math.floor(trab/20);nota=`Entraste en ${y} y trabajaste menos de la mitad de los días hábiles: 1 día cada 20 trabajados (${trab} días hábiles aprox.).`}
  }
  const vd=S/25,tot=vd*dias,plus=dias*(S/25-S/30);
  $('tot').textContent=fmt(tot);
  $('sum').textContent=`${dias} días corridos de vacaciones. ${nota}`;
  $('rows').innerHTML=row('Días que corresponden',dias+' días',dias===esc?`Escala del art. 150 LCT para tu antigüedad.`:'Proporcional por ingreso en el año.')
    +row('Valor de cada día',fmt(vd),`${fmt(S)} ÷ 25.`)
    +row('Total de vacaciones',fmt(tot),`${dias} días × ${fmt(vd)}.`)
    +row('Plus frente a un mes normal',fmt(plus),'Diferencia entre dividir por 25 y por 30 los días de vacaciones.');
  if(ing>jan&&dias<esc)msg.innerHTML='<div class="warn">El cálculo de días hábiles es aproximado: no descuenta feriados ni ausencias.</div>';
  last=`Vacaciones ${y}\\nDías: ${dias}\\nValor por día: ${fmt(vd)}\\nTotal: ${fmt(tot)}\\nResultado orientativo.`;
}''')

build('liquidacion-final-renuncia',
  title='Calculadora de liquidación final por renuncia 2026 | Estudio DMG',
  desc='Calculá cuánto cobrás si renunciás a tu trabajo en Argentina: días trabajados, aguinaldo proporcional y vacaciones no gozadas, con las reglas vigentes tras la Ley 27.802.',
  h1='¿Cuánto cobrás si renunciás?',
  lead='Cuando renunciás no hay indemnización, pero sí una liquidación final con todo lo que ya generaste.',
  law='Art. 240 LCT · Ley 27.802',
  conv="{sueldo:'sue',ing:'ing'}",
  form='''    <div class="two">
      <label>Fecha de ingreso<input type="date" id="ing" value="2022-04-04"></label>
      <label>Último día de trabajo<input type="date" id="egr" value="2026-12-20"></label>
    </div>
    <label>Sueldo mensual bruto
      <input id="sue" inputmode="decimal" value="1500000">
      <small>El sueldo del último mes, con los conceptos remunerativos.</small>
    </label>
    <label>Días de vacaciones del año ya tomados<input id="vg" type="number" min="0" value="0"></label>
    <label class="chk"><input type="checkbox" id="pre" checked> Avisé la renuncia con 15 días de anticipación</label>
    <label class="chk"><input type="checkbox" id="sac" checked> Sumar aguinaldo sobre las vacaciones no gozadas <small>(criterio habitual)</small></label>''',
  totlabel='Liquidación final estimada',
  rulesh='Qué se cobra al renunciar',
  rules=[
    ('Sin indemnización','La renuncia no genera indemnización por antigüedad ni preaviso a cargo del empleador.'),
    ('Días trabajados','El sueldo de los días trabajados en el último mes.'),
    ('Aguinaldo proporcional','La parte del aguinaldo del semestre en curso.'),
    ('Vacaciones no gozadas','Los días de vacaciones proporcionales del año que no te tomaste, a sueldo ÷ 25 cada uno.'),
    ('Preaviso de 15 días','Quien renuncia tiene que avisar con 15 días. La renuncia se hace por telegrama gratuito o ante la autoridad laboral.'),
  ],
  js='''function calc(){
  const ing=pd($('ing').value),egr=pd($('egr').value),S=num($('sue').value),vg=Math.max(0,+$('vg').value||0),pre=$('pre').checked,k=$('sac').checked?1/12:0;
  const msg=$('msg');msg.innerHTML='';
  if(!ing||!egr||!S||egr<=ing){$('tot').textContent='$ 0';$('sum').textContent='Completá fechas válidas y el sueldo.';$('rows').innerHTML='';return}
  const y=egr.getFullYear(),m=egr.getMonth(),d=egr.getDate(),DM=new Date(y,m+1,0).getDate();
  const dias=S/DM*d;
  const semI=new Date(y,m<6?0:6,1),from=ing>semI?ing:semI,semF=new Date(y,m<6?6:12,1);
  const sacp=S/2*((egr-from)/DAY+1)/((semF-semI)/DAY);
  const aa=(new Date(y,11,31)-ing)/DAY/365.25,vd=aa<=5?14:aa<=10?21:aa<=20?28:35;
  const yI=new Date(y,0,1),fy=ing>yI?ing:yI,wd=(egr-fy)/DAY+1;
  const vdays=Math.max(0,vd*wd/365-vg),vac=S/25*vdays*(1+k);
  const tot=dias+sacp+vac;
  $('tot').textContent=fmt(tot);
  $('sum').textContent='Sin indemnización: es una renuncia.';
  $('rows').innerHTML=row('Días trabajados del mes',fmt(dias),`${d} días de ${DM}.`)+row('Aguinaldo proporcional',fmt(sacp),'Del semestre en curso.')+row('Vacaciones no gozadas',fmt(vac),`${vdays.toFixed(1)} días (${vd} por año según antigüedad)${k?' + aguinaldo':''}.`);
  if(!pre)msg.innerHTML='<div class="warn">Si no avisaste con 15 días, el empleador podría reclamar ese período. Es un tema discutido: muchos fallos entienden que no puede descontarse del sueldo.</div>';
  last=`Liquidación final por renuncia\\nTotal: ${fmt(tot)}\\nResultado orientativo.`;
}''')

build('horas-extra',
  title='Calculadora de horas extra 2026: al 50% y al 100% | Estudio DMG',
  desc='Calculá cuánto cobrás por tus horas extra en Argentina: valor de la hora, recargo del 50% en días comunes y del 100% sábados después de las 13, domingos y feriados.',
  h1='¿Cuánto te pagan las horas extra?',
  lead='Cargá tu sueldo, tu jornada y las horas extra del mes.',
  law='Art. 201 LCT · Ley 11.544',
  form='''    <label>Sueldo mensual bruto<input id="sue" inputmode="decimal" value="1500000"></label>
    <label>Jornada semanal (horas)
      <input id="jor" type="number" min="1" max="48" value="48">
      <small>Jornada completa: 48 horas. Si trabajás menos, poné tus horas.</small>
    </label>
    <div class="two">
      <label>Horas al 50%<small>Lunes a sábado hasta las 13</small><input id="h50" type="number" min="0" value="10"></label>
      <label>Horas al 100%<small>Sábado después de las 13, domingo y feriado</small><input id="h100" type="number" min="0" value="4"></label>
    </div>''',
  totlabel='Cobrás por horas extra',
  rulesh='Cómo se pagan las horas extra',
  rules=[
    ('Recargo del 50%','Las horas extra de lunes a sábado hasta las 13 se pagan con un 50% más.'),
    ('Recargo del 100%','Sábados después de las 13, domingos y feriados se pagan al doble.'),
    ('Valor de la hora','Sueldo mensual dividido las horas del mes. Para 48 horas semanales se toman 200 horas.'),
    ('Límites','Como máximo 3 horas extra por día, 30 por mes y 200 por año.'),
    ('Banco de horas','Con la Ley 27.802 se pueden compensar horas extra con descanso si hay acuerdo escrito. Los recargos siguen vigentes.'),
  ],
  js='''function calc(){
  const S=num($('sue').value),j=Math.min(48,Math.max(1,+$('jor').value||48)),a=Math.max(0,+$('h50').value||0),b=Math.max(0,+$('h100').value||0);
  const msg=$('msg');msg.innerHTML='';
  if(!S){$('tot').textContent='$ 0';$('sum').textContent='Cargá tu sueldo.';$('rows').innerHTML='';return}
  const hm=j*200/48,vh=S/hm,t50=a*vh*1.5,t100=b*vh*2,tot=t50+t100;
  $('tot').textContent=fmt(tot);
  $('sum').textContent=`${a+b} horas extra en el mes.`;
  $('rows').innerHTML=row('Valor de tu hora normal',fmt(vh),`${fmt(S)} ÷ ${Math.round(hm)} horas por mes.`)+row('Horas al 50%',fmt(t50),`${a} × ${fmt(vh*1.5)}.`)+row('Horas al 100%',fmt(t100),`${b} × ${fmt(vh*2)}.`);
  if(a+b>30)msg.innerHTML='<div class="warn">Superás el límite legal de 30 horas extra por mes.</div>';
  last=`Horas extra\\nValor hora: ${fmt(vh)}\\nTotal: ${fmt(tot)}\\nResultado orientativo.`;
}''')

build('iva', nota='Resultado orientativo.',
  title='Calculadora de IVA Argentina 2026: agregar o quitar IVA | Estudio DMG',
  desc='Sumá o sacá el IVA de un precio en segundos: 21%, 10,5%, 27% y otras alícuotas vigentes en Argentina. Neto, IVA y total.',
  h1='Agregar o quitar IVA a un precio',
  lead='Elegí si el monto ya tiene IVA o no, y la alícuota.',
  law='Ley de IVA (t.o. 1997)',
  conv='',
  form='''    <label>Monto<input id="mon" inputmode="decimal" value="100000"></label>
    <label>El monto que cargaste es<select id="modo"><option value="neto">Sin IVA (le sumo el IVA)</option><option value="total">Con IVA incluido (le saco el IVA)</option></select></label>
    <label>Alícuota<select id="ali"><option value="21" selected>21% · general</option><option value="10.5">10,5% · reducida</option><option value="27">27% · luz, gas y teléfono para empresas</option><option value="5">5%</option><option value="2.5">2,5%</option></select></label>''',
  totlabel='Resultado',
  rulesh='Cómo se calcula',
  rules=[
    ('Sumar IVA','Precio sin IVA × (1 + alícuota). Ej.: 100.000 × 1,21 = 121.000.'),
    ('Sacar IVA','Precio con IVA ÷ (1 + alícuota). Ej.: 121.000 ÷ 1,21 = 100.000.'),
    ('21%','Es la alícuota general para la mayoría de bienes y servicios.'),
    ('10,5%','Alícuota reducida: por ejemplo ciertos alimentos, bienes de capital y obras de vivienda.'),
  ],
  js='''function calc(){
  const M=num($('mon').value),a=+$('ali').value/100,total=$('modo').value==='total';
  if(!M){$('tot').textContent='$ 0';$('sum').textContent='Cargá un monto.';$('rows').innerHTML='';return}
  const neto=total?M/(1+a):M,iva=neto*a,t=neto+iva;
  $('tot').textContent=total?fmt(neto):fmt(t);
  $('sum').textContent=total?'Precio sin IVA.':'Precio con IVA.';
  const f=n=>'$ '+n.toLocaleString('es-AR',{minimumFractionDigits:2,maximumFractionDigits:2});
  $('rows').innerHTML=row('Neto (sin IVA)',f(neto),'')+row(`IVA ${String(a*100).replace('.',',')}%`,f(iva),'')+row('Total (con IVA)',f(t),'');
  last=`IVA ${a*100}%\\nNeto: ${f(neto)}\\nIVA: ${f(iva)}\\nTotal: ${f(t)}`;
}''')

build('interes-compuesto', nota='Simulación orientativa. No es una recomendación de inversión.',
  title='Calculadora de interés compuesto en pesos 2026 | Estudio DMG',
  desc='Calculá cuánto crece tu ahorro con interés compuesto: capital inicial, aporte mensual, tasa anual y plazo. Con ajuste opcional por inflación.',
  h1='¿Cuánto crece tu ahorro?',
  lead='Interés compuesto con aportes mensuales. Sumá la inflación esperada para ver el valor real.',
  law='Capitalización mensual',
  conv='',
  form='''    <label>Capital inicial<input id="cap" inputmode="decimal" value="1000000"></label>
    <label>Aporte mensual<input id="apo" inputmode="decimal" value="100000"></label>
    <div class="two">
      <label>Tasa nominal anual (%)<input id="tna" inputmode="decimal" value="30"></label>
      <label>Plazo (años)<input id="ani" type="number" min="1" max="50" value="5"></label>
    </div>
    <label>Inflación anual esperada (%, opcional)<input id="inf" inputmode="decimal" placeholder="Ej.: 25"></label>''',
  totlabel='Tendrías al final',
  rulesh='Cómo funciona el interés compuesto',
  rules=[
    ('Intereses sobre intereses','Cada mes los intereses se suman al capital y al mes siguiente también generan intereses.'),
    ('Tasa','Se usa la tasa nominal anual (TNA) dividida 12, capitalizando mes a mes.'),
    ('Valor real','Si cargás la inflación, también ves cuánto vale ese monto en pesos de hoy.'),
    ('Ojo','Es una simulación: las tasas cambian y no es una recomendación de inversión.'),
  ],
  js='''function calc(){
  const C=num($('cap').value),A=num($('apo').value),r=num($('tna').value)/100/12,n=Math.round((+$('ani').value||1)*12),inf=num($('inf').value)/100;
  let v=C,rows='',ap=C;
  for(let i=1;i<=n;i++){v=v*(1+r)+A;ap+=A;if(i%12===0||i===n){const yr=Math.ceil(i/12);rows+=row(`Año ${yr}`,fmt(v),`Aportado ${fmt(ap)} · intereses ${fmt(v-ap)}`)}}
  $('tot').textContent=fmt(v);
  const real=inf?v/Math.pow(1+inf,n/12):0;
  $('sum').textContent=`Aportaste ${fmt(ap)} y ganaste ${fmt(v-ap)} de intereses.`+(inf?` En pesos de hoy: ${fmt(real)}.`:'');
  $('rows').innerHTML=rows;
  last=`Interés compuesto\\nFinal: ${fmt(v)}\\nAportado: ${fmt(ap)}`+(inf?`\\nEn pesos de hoy: ${fmt(real)}`:'');
}''')

FIN_S = '<script src="../assets/financiero.js"></script>\n'

def prestamo_js(archivo, mon, extra_rows=''):
    return '''let D=null;
const lineaSel=()=>D&&$('lin').value!==''?D[+$('lin').value]:null;
function refill(){if(D)FIN.fillLineas($('lin'),D,{plazo:+$('pla').value||0,mon:%s})}
$('pla').addEventListener('input',refill);
function calc(){
  const M=num($('mon').value),n=Math.max(1,+$('pla').value||1),f=lineaSel(),tea=f?f.tea:num($('tp').value),I=num($('ingr').value);
  $('tpw').hidden=!!f;
  const msg=$('msg');msg.innerHTML='';
  if(!M||!tea){$('tot').textContent='$ 0';$('sum').textContent='Cargá el monto y elegí una línea o una tasa.';$('rows').innerHTML='';return}
  const i=FIN.mensual(tea),c=FIN.cuota(M,i,n),T=c*n;
  $('tot').textContent=fmt(c);
  $('sum').textContent=`${n} cuotas · total a pagar ${fmt(T)}`+(f?` · ${f.banco}`:'');
  let r=row('Cuota mensual',fmt(c),'Sistema francés, sin IVA ni seguros.')+row('Total a pagar',fmt(T),`Intereses: ${fmt(T-M)}.`)+row('Tasa efectiva anual (TEA)',FIN.pct(tea),`Mensual: ${FIN.pct(i*100)}.`);
  if(f){r+=row('Costo financiero total (CFT)',FIN.pct(f.cft),'Incluye IVA, seguros y gastos informados por el banco.')+row('Condiciones',f.plazo?`hasta ${f.plazo} meses`:'',`${FIN.esc(f.linea)} · ${FIN.esc(f.ben||'')}${f.max?` · hasta ${fmt(f.max)}`:''}${f.ing?` · ingreso mínimo ${fmt(f.ing)}`:''}. Informado al BCRA el ${FIN.fecha(f.fecha)}.`);
    if(f.max&&M>f.max)msg.innerHTML='<div class="warn">El monto supera el máximo de esta línea.</div>'}
  %s
  if(I&&f&&f.rci&&c>I*f.rci/100)msg.innerHTML+=`<div class="warn">La cuota supera el ${f.rci}%% de tu ingreso que acepta el banco.</div>`;
  $('rows').innerHTML=r;
  if(D){const vis=new Set(),top=D.filter(x=>(!x.plazo||x.plazo>=n)&&x.mon===%s&&!vis.has(x.banco)&&vis.add(x.banco)).slice(0,8);
    msg.innerHTML+='<div class="rows"><div class="row"><b>El banco más barato de cada uno para '+n+' cuotas (por CFT)</b><span></span></div>'+top.map(x=>`<div class="row"><b>${FIN.esc(x.banco)}</b><span class="v">${fmt(FIN.cuota(M,FIN.mensual(x.tea),n))}</span><em>CFT ${FIN.pct(x.cft)} · ${FIN.esc(x.ben||'')}</em></div>`).join('')+'</div>'}
  last=`Préstamo ${fmt(M)} en ${n} cuotas\\nCuota: ${fmt(c)}\\nTEA: ${FIN.pct(tea)}`+(f?`\\n${f.banco} · CFT ${FIN.pct(f.cft)}`:'');
}
(async()=>{D=await FIN.load('%s');if(D){refill();$('dat').textContent=`Tasas del Régimen de Transparencia del BCRA: ${D.length} líneas.`}else{$('dat').textContent='Los datos de los bancos todavía no están disponibles: usá tu propia tasa.'}calc()})();''' % (mon, extra_rows, mon, archivo)

PREST_FORM = '''    <label>Monto que pedís<input id="mon" inputmode="decimal" value="%s"></label>
    <label>Plazo (meses)<input id="pla" type="number" min="1" max="480" value="%s"></label>
    <label>Banco y línea<select id="lin"><option value="">Usar mi propia tasa</option></select><small id="dat">Cargando tasas de los bancos…</small></label>
    <label id="tpw">Tasa efectiva anual (TEA %%)<input id="tp" inputmode="decimal" value="%s"></label>
    <label>Tu ingreso mensual neto (opcional)<input id="ingr" inputmode="decimal" placeholder="Para ver si la cuota entra"></label>'''

build('prestamos-personales', conv='', scripts=FIN_S, nota='Simulación orientativa con las tasas que los bancos informan al BCRA. No es una oferta ni una recomendación: la condición final la define cada banco.',
  title='Simulador de préstamos personales 2026: tasas de todos los bancos | Estudio DMG',
  desc='Compará préstamos personales de los bancos de Argentina con las tasas oficiales del BCRA: cuota, TEA y costo financiero total (CFT) según monto y plazo. Se actualiza todos los días.',
  h1='¿Cuánto pagás por un préstamo personal?',
  lead='Compará la cuota y el costo total de los préstamos de los bancos con las tasas que informan al Banco Central.',
  law='Régimen de Transparencia BCRA · actualizado a diario',
  form=PREST_FORM % ('3000000', '24', '80'),
  totlabel='Cuota mensual',
  rulesh='Cómo leer un préstamo',
  rules=[('TEA','Tasa efectiva anual: el interés puro del préstamo en un año.'),('CFT','Costo financiero total: suma intereses, IVA, seguros y gastos. Es el número para comparar.'),('Sistema francés','La cuota es fija y al principio pagás más intereses que capital.'),('Datos oficiales','Las tasas son las que cada banco informa al BCRA. La oferta final depende de tu perfil.')],
  js=prestamo_js('prestamos-personales.json', "'Pesos'"))

build('prestamos-prendarios', conv='', scripts=FIN_S, nota='Simulación orientativa con las tasas que los bancos informan al BCRA. No es una oferta ni una recomendación: la condición final la define cada banco.',
  title='Simulador de préstamos prendarios para autos 2026 | Estudio DMG',
  desc='Simulá un préstamo prendario para comprar un auto con las tasas de los bancos de Argentina informadas al BCRA: cuota, TEA y CFT. Actualizado todos los días.',
  h1='¿Cuánto pagás por un crédito prendario?',
  lead='Créditos para comprar un vehículo, con las tasas oficiales de cada banco.',
  law='Régimen de Transparencia BCRA · actualizado a diario',
  form=PREST_FORM % ('10000000', '48', '45'),
  totlabel='Cuota mensual',
  rulesh='Cómo funciona un prendario',
  rules=[('Garantía','El vehículo queda prendado a favor del banco hasta que terminás de pagar.'),('Financiación','Los bancos suelen financiar un porcentaje del valor del vehículo, no el total.'),('CFT','Compará siempre el costo financiero total, que incluye seguros y gastos.'),('Datos oficiales','Tasas informadas por cada banco al BCRA.')],
  js=prestamo_js('prestamos-prendarios.json', "'Pesos'"))

build('credito-hipotecario-uva', conv='', scripts=FIN_S, nota='Simulación orientativa con las tasas que los bancos informan al BCRA. No es una oferta ni una recomendación: la condición final la define cada banco.',
  title='Simulador de crédito hipotecario UVA 2026: cuota y bancos | Estudio DMG',
  desc='Calculá la cuota inicial de un crédito hipotecario UVA con el valor UVA del día y las tasas de los bancos informadas al BCRA. Ingreso necesario y comparación entre bancos.',
  h1='¿Cuánto pagás por un crédito hipotecario UVA?',
  lead='Cuota inicial en pesos y en UVAs, con el valor UVA del día y las tasas de cada banco.',
  law='Créditos UVA · Régimen de Transparencia BCRA',
  form='''    <label>Monto que pedís (en pesos)<input id="mon" inputmode="decimal" value="80000000"></label>
    <label>Plazo (años)<input id="anios" type="number" min="1" max="40" value="20"></label>
    <label>Banco y línea<select id="lin"><option value="">Usar mi propia tasa</option></select><small id="dat">Cargando tasas de los bancos…</small></label>
    <label id="tpw">Tasa efectiva anual sobre UVA (TEA %)<input id="tp" inputmode="decimal" value="6"></label>
    <label>Valor UVA<input id="uva" inputmode="decimal" placeholder="Se carga solo"><small id="uvad"></small></label>
    <label>Tu ingreso mensual neto (opcional)<input id="ingr" inputmode="decimal"></label>''',
  totlabel='Cuota inicial',
  rulesh='Cómo funciona un crédito UVA',
  rules=[('UVA','La deuda se mide en UVAs, que se ajustan todos los días por inflación (CER).'),('La cuota sube','La cuota en UVAs es fija, pero en pesos aumenta con la inflación.'),('Relación cuota-ingreso','Los bancos piden que la cuota no supere un porcentaje de tu ingreso, en general 25% a 30%.'),('Datos oficiales','Valor UVA y tasas del BCRA, actualizados a diario.')],
  js='''let D=null,U=null;
const lineaSel=()=>D&&$('lin').value!==''?D[+$('lin').value]:null;
function refill(){if(D)FIN.fillLineas($('lin'),D,{plazo:(+$('anios').value||1)*12,mon:'UVA'})}
$('anios').addEventListener('input',refill);
function calc(){
  const M=num($('mon').value),n=Math.max(1,(+$('anios').value||1)*12),f=lineaSel(),tea=f?f.tea:num($('tp').value),uva=num($('uva').value),I=num($('ingr').value);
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
  last=`Hipotecario UVA ${fmt(M)} a ${n/12} años\\nCuota inicial: ${fmt(c)} (${cu.toFixed(2)} UVA)\\nTEA: ${FIN.pct(tea)}`;
}
(async()=>{[D,U]=await Promise.all([FIN.load('prestamos-hipotecarios.json'),FIN.load('indices.json')]);
  if(U&&U.uva){if(!$('uva').value)$('uva').value=String(U.uva.valor).replace('.',',');$('uvad').textContent=`Valor oficial del BCRA al ${FIN.fecha(U.uva.fecha)}.`}else $('uvad').textContent='Cargalo a mano: el valor del día no está disponible.';
  if(D){D=D.filter(x=>x.mon==='UVA').concat(D.filter(x=>x.mon!=='UVA'));refill();$('dat').textContent=`Tasas del Régimen de Transparencia del BCRA.`}else $('dat').textContent='Los datos de los bancos todavía no están disponibles: usá tu propia tasa.';
  calc()})();''')

build('plazo-fijo', conv='', scripts=FIN_S, nota='Simulación orientativa con las tasas que los bancos informan al BCRA. No es una oferta ni una recomendación: la condición final la define cada banco.',
  title='Calculadora de plazo fijo 2026: tasas de todos los bancos | Estudio DMG',
  desc='Calculá cuánto gana tu plazo fijo con las tasas de los bancos de Argentina informadas al BCRA. Interés, TNA y TEA según monto y días. Se actualiza todos los días.',
  h1='¿Cuánto gana tu plazo fijo?',
  lead='Elegí el banco o cargá tu tasa, el monto y los días.',
  law='Régimen de Transparencia BCRA · actualizado a diario',
  form='''    <label>Monto<input id="mon" inputmode="decimal" value="1000000"></label>
    <label>Días<input id="dias" type="number" min="1" max="3650" value="30"></label>
    <label>Banco<select id="lin"><option value="">Usar mi propia tasa</option></select><small id="dat">Cargando tasas de los bancos…</small></label>
    <label id="tpw">Tasa nominal anual (TNA %)<input id="tp" inputmode="decimal" value="30"></label>''',
  totlabel='Ganás de intereses',
  rulesh='Cómo se calcula un plazo fijo',
  rules=[('TNA','Tasa nominal anual: la que suelen publicitar los bancos.'),('Interés','Monto × TNA × días ÷ 365.'),('TEA','Si renovás todo cada 30 días, la ganancia anual efectiva es mayor que la TNA.'),('Datos oficiales','Las tasas son las que cada banco informa al BCRA. Puede variar según el canal (online o sucursal).')],
  js='''let D=null;
function fill(){if(!D)return;const sel=$('lin'),prev=sel.value;sel.innerHTML='<option value="">Usar mi propia tasa</option>'+D.slice(0,80).map((f,i)=>`<option value="${i}">${FIN.esc(f.banco)} · ${FIN.esc(f.canal||'')} · TEA ${FIN.pct(f.tea)}${f.mon&&f.mon!=='Pesos'?' · '+FIN.esc(f.mon):''}</option>`).join('');sel.value=prev||'0'}
function calc(){
  const M=num($('mon').value),d=Math.max(1,+$('dias').value||30),f=D&&$('lin').value!==''?D[+$('lin').value]:null;
  $('tpw').hidden=!!f;
  const tna=f?((Math.pow(1+f.tea/100,30/365)-1)*365/30*100):num($('tp').value);
  if(!M||!tna){$('tot').textContent='$ 0';$('sum').textContent='Cargá el monto y la tasa.';$('rows').innerHTML='';return}
  const int=M*tna/100*d/365,tea=(Math.pow(1+tna/100*30/365,365/30)-1)*100;
  $('tot').textContent=fmt(int);
  $('sum').textContent=`Al final cobrás ${fmt(M+int)}`+(f?` · ${f.banco}`:'');
  $('rows').innerHTML=row('TNA',FIN.pct(tna),'Tasa nominal anual.')+row('TEA',FIN.pct(tea),'Si renovás capital e intereses cada 30 días.')+row('Monto final',fmt(M+int),`${d} días.`)+(f?row('Condiciones',f.dias?`desde ${f.dias} días`:'',`${FIN.esc(f.linea)} · ${FIN.esc(f.canal||'')}${f.min?` · mínimo ${fmt(f.min)}`:''}. Informado el ${FIN.fecha(f.fecha)}.`):'');
  last=`Plazo fijo ${fmt(M)} a ${d} días\\nIntereses: ${fmt(int)}\\nTNA: ${FIN.pct(tna)}`;
}
(async()=>{D=await FIN.load('plazos-fijos.json');if(D){fill();$('dat').textContent=`Tasas del Régimen de Transparencia del BCRA.`}else $('dat').textContent='Los datos de los bancos todavía no están disponibles: usá tu propia tasa.';calc()})();''')
