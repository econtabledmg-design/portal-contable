import sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from build import build

build('aguinaldo',
  title='Calculadora de aguinaldo (SAC) 2026: completo o proporcional | Portal Contable AR',
  desc='Calculá gratis tu aguinaldo de junio o diciembre en Argentina: completo o proporcional por ingreso o egreso en el semestre, bruto y neto estimado. Revisada por contador público.',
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
  title='Calculadora de vacaciones 2026: días y cuánto cobrás | Portal Contable AR',
  desc='Calculá cuántos días de vacaciones te corresponden según tu antigüedad y cuánto cobrás (sueldo dividido 25), con las reglas vigentes tras la Ley 27.802. Revisada por contador público.',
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
