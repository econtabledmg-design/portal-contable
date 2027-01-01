"""Calculadoras laborales e impositivas nuevas (diciembre 2026). Usan data/impuestos.json (agente impositivo).
Se importa desde pages.py."""
from build import build
from pages_imp import LOAD, NOTA_IMP

# Helpers comunes: escala de Ganancias anual, aportes con tope.
GAN = """const escala=(E,x)=>{if(x<=0)return 0;let t=E[0];for(const e of E){if(x>e[0])t=e}return t[2]+(x-t[0])*t[3]/100};
const pc=n=>(+n).toLocaleString('es-AR',{maximumFractionDigits:2})+'%';
function aportes(S){const s=D.seguridad_social,b=Math.min(Math.max(S,0),s.base_max);return {jub:b*s.aportes.jubilacion/100,pami:b*s.aportes.pami/100,os:b*s.aportes.obra_social/100,base:b,tope:S>s.base_max}}
function ganMensual(S,sac,cony,hijos){const T=D.ganancias.anual,d=T.deducciones,n=sac?13:12,a=aportes(S),ap=(a.jub+a.pami+a.os)*n;
  const neta=S*n-ap,ded=d.gni+d.especial_empleado+(cony?d.conyuge:0)+hijos*d.hijo,imp=Math.max(0,neta-ded);return escala(T.escala,imp)/12}
"""

# ---------------------------------------------------------------- Sueldo neto
build('sueldo-neto', nota='Resultado orientativo. Tu recibo puede tener otros conceptos (horas extra, adicionales, embargos, cuota sindical distinta).',
  title='Calculadora de sueldo neto 2027: de bruto a neto con aportes y Ganancias | Estudio DMG',
  desc='Calculá tu sueldo neto (de bolsillo) a partir del bruto en enero 2027: jubilación, PAMI, obra social, cuota sindical y la retención estimada de Ganancias, con el tope de aportes vigente.',
  h1='¿Cuánto cobrás de bolsillo?',
  lead='Pasá tu sueldo bruto a neto con los descuentos de ley, el tope de aportes vigente y una estimación de Ganancias.',
  law='Ley 24.241 (aportes) · Res. ANSES 347/2026 (tope de enero 2027) · Ley de Ganancias',
  form='''    <label>Sueldo bruto mensual
      <input id="sue" inputmode="decimal" value="1500000">
      <small>Lo remunerativo del recibo, antes de descuentos.</small>
    </label>
    <label>Sumas no remunerativas (opcional)<input id="nr" inputmode="decimal" placeholder="Bonos o sumas fijas no remunerativas"><small>No tienen aportes jubilatorios.</small></label>
    <label>Cuota sindical (%)<input id="sin" inputmode="decimal" placeholder="0"><small>Solo si estás afiliado. Suele ser entre 2% y 3%.</small></label>
    <label class="chk"><input type="checkbox" id="gan" checked> Estimar retención de Ganancias</label>
    <div class="two">
      <label class="chk"><input type="checkbox" id="cony"> Cónyuge a cargo</label>
      <label>Hijos a cargo<input id="hij" type="number" min="0" max="12" value="0"></label>
    </div>''',
  totlabel='Sueldo neto estimado',
  rulesh='Qué te descuentan del sueldo',
  rules=[('Jubilación 11%', 'Va al sistema previsional (SIPA).'), ('PAMI 3%', 'Ley 19.032, para la obra social de los jubilados.'), ('Obra social 3%', 'Para tu obra social.'),
         ('Tope de aportes', 'Los aportes se calculan hasta un sueldo máximo que ANSES actualiza todos los meses. Lo que supera el tope no paga aportes.'),
         ('Ganancias', 'Solo si tu sueldo supera las deducciones del año. Estimamos el impuesto anual y lo dividimos en 12; la retención real varía mes a mes.')],
  js=LOAD + GAN + """function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D||!D.seguridad_social){tot.textContent='$ 0';sum.textContent='Cargando datos oficiales...';rows.innerHTML='';return}
  const S=num($('sue').value),nr=num($('nr').value),si=num($('sin').value)/100;
  if(!S){tot.textContent='$ 0';sum.textContent='Cargá tu sueldo bruto.';rows.innerHTML='';return}
  const a=aportes(S),sind=(S+nr)*si,g=$('gan').checked?ganMensual(S,true,$('cony').checked,Math.max(0,+$('hij').value||0)):0;
  const desc=a.jub+a.pami+a.os+sind+g,neto=S+nr-desc;
  tot.textContent=fmt(neto);
  sum.textContent=`Te descuentan ${fmt(desc)} (${pc(desc/(S+nr)*100)} de lo que cobrás en bruto).`;
  let r=row('Sueldo bruto',fmt(S),'Remunerativo.')+(nr?row('No remunerativo','+ '+fmt(nr),'Sin aportes jubilatorios.'):'')
   +row('Jubilación (11%)','− '+fmt(a.jub),a.tope?`Calculado sobre el tope de ${fmt(D.seguridad_social.base_max)}.`:'')
   +row('PAMI (3%)','− '+fmt(a.pami),'')+row('Obra social (3%)','− '+fmt(a.os),'')
   +(sind?row('Cuota sindical','− '+fmt(sind),pc(si*100)+' del total.'):'')
   +($('gan').checked?row('Ganancias (estimado)','− '+fmt(g),g?'Promedio mensual del impuesto anual, con aguinaldo.':'Con este sueldo no te retienen Ganancias.'):'')
   +row('Neto en mano',fmt(neto),'Lo que te depositan.')
   +row('Fuente','ANSES · ARCA',`${D.seguridad_social.norma}. Tope de aportes: ${fmt(D.seguridad_social.base_max)}.`);
  rows.innerHTML=r;
  if(g)msg.innerHTML='<div class="topes"><h3>¿Te retienen Ganancias?</h3><p>Cargando bien tus deducciones en SiRADIG (alquiler, prepaga, hijos, servicio doméstico) podés bajar la retención. Te ayudamos.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero pagar menos Ganancias</button></div>';
  last=`Sueldo bruto: ${fmt(S)}\\nNeto estimado: ${fmt(neto)}\\nResultado orientativo.`;
}""")

# ---------------------------------------------------------------- Costo laboral
build('costo-laboral', nota='Resultado orientativo. La alícuota de ART depende de tu aseguradora y actividad, y el convenio puede sumar otras contribuciones.',
  title='Calculadora de costo laboral 2027: cuánto cuesta un empleado | Estudio DMG',
  desc='Calculá cuánto le cuesta al empleador un trabajador en 2027: sueldo, contribuciones patronales (18% o 20,4%, o 5% con el RIFL de la Ley 27.802), obra social, ART y aguinaldo.',
  h1='¿Cuánto cuesta un empleado?',
  lead='El costo real para el empleador: sueldo bruto más contribuciones patronales, obra social, ART y la parte proporcional del aguinaldo.',
  law='Ley 27.541 art. 19 · Ley 27.802 (RIFL y FAL) · Res. ANSES 347/2026',
  form='''    <label>Sueldo bruto mensual del empleado<input id="sue" inputmode="decimal" value="1500000"></label>
    <label>Tipo de empleador<select id="tip"><option value="p">Pyme (18%)</option><option value="g">Grande de comercio o servicios (20,4%)</option></select></label>
    <label class="chk"><input type="checkbox" id="rifl"> Es un empleado nuevo dado de alta en el Régimen de Incentivo a la Formalización Laboral (RIFL)</label>
    <label>ART (% del sueldo)<input id="art" inputmode="decimal" value="3"><small>Depende de la aseguradora y la actividad. Suele ir de 2% a 5%.</small></label>
    <label class="chk"><input type="checkbox" id="sac" checked> Sumar el aguinaldo proporcional (1/12 por mes)</label>''',
  totlabel='Costo mensual para el empleador',
  rulesh='Qué paga el empleador además del sueldo',
  rules=[('Contribuciones', 'Jubilación, PAMI, asignaciones familiares y fondo de empleo: 18% para pymes y 20,4% para grandes empresas de comercio y servicios.'),
         ('Detracción', 'Por cada empleado se resta un monto fijo de $7.003,68 de la base de las contribuciones (Ley 27.541).'),
         ('Sin tope', 'Las contribuciones se calculan sobre todo el sueldo: el tope de ANSES corre solo para los aportes del empleado. Hay una base mínima.'),
         ('RIFL', 'La Ley 27.802 baja las contribuciones al 5% durante 48 meses para empleados nuevos que entren al régimen, con altas entre el 1/5/2026 y el 30/4/2027 (arts. 156 a 160).'),
         ('Obra social y ART', 'La obra social lleva 6% a cargo del empleador. La ART es un porcentaje más una suma fija que fija cada aseguradora.'),
         ('FAL', 'El Fondo de Asistencia Laboral (2,5% pymes, 1% el resto) rige desde los sueldos de diciembre de 2026. En el régimen general se descuenta de las contribuciones y no suma costo; con RIFL no hay esa reducción y se paga aparte (Ley 27.802, arts. 60 y 76; Decreto 408/2026, art. 24; RG ARCA 5907/2026, arts. 8 y 15).')],
  js=LOAD + GAN + """function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D||!D.seguridad_social){tot.textContent='$ 0';sum.textContent='Cargando datos oficiales...';rows.innerHTML='';return}
  const C=D.seguridad_social.contribuciones,S=num($('sue').value),rf=$('rifl').checked,art=num($('art').value)/100,sac=$('sac').checked;
  if(!S){tot.textContent='$ 0';sum.textContent='Cargá el sueldo bruto.';rows.innerHTML='';return}
  const base=Math.max(S,D.seguridad_social.base_min);
  const al=rf?C.rifl:($('tip').value==='g'?C.general_grandes:C.general_pymes);
  const contr=rf?base*al/100:Math.max(0,base-C.detraccion)*al/100,os=base*C.obra_social/100,ar=S*art,fp=$('tip').value==='g'?C.fal_resto:C.fal_pyme,fal=rf?base*fp/100:0;
  const mes=S+contr+os+ar+fal,prov=sac?mes/12:0,total=mes+prov;
  tot.textContent=fmt(total);
  sum.textContent=`Por cada $ 100 de sueldo, el empleado le cuesta al empleador unos ${fmt(total/S*100)}.`;
  rows.innerHTML=row('Sueldo bruto',fmt(S),'')
   +row(`Contribuciones (${pc(al)})`,fmt(contr),rf?'RIFL: 2% seguridad social + 3% PAMI, por 48 meses.':`Sobre el sueldo menos la detracción de ${fmt(C.detraccion)}.`)
   +(rf?row(`FAL (${pc(fp)})`,fmt(fal),'Con RIFL no se resta de las contribuciones.'):'')+row('Obra social (6%)',fmt(os),'')+row('ART',fmt(ar),pc(art*100)+' del sueldo (estimado).')
   +(sac?row('Aguinaldo proporcional',fmt(prov),'1/12 del costo mensual, para tenerlo previsto.'):'')
   +row('Costo anual',fmt(total*12),'Doce meses con aguinaldo.')
   +row('Fuente','ARCA · ANSES',`${C.norma}. Las contribuciones no tienen tope máximo (guía de bases imponibles del Libro de Sueldos Digital de ARCA). Base mínima ${fmt(D.seguridad_social.base_min)}: ${D.seguridad_social.norma}.`);
  msg.innerHTML='<div class="topes"><h3>¿Vas a contratar a alguien?</h3><p>Te ayudamos a ver si te conviene el RIFL, a dar el alta y a liquidar los sueldos.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero asesoramiento laboral</button></div>';
  last=`Costo laboral de un sueldo de ${fmt(S)}\\nCosto mensual: ${fmt(total)}\\nResultado orientativo.`;
}""")

# ---------------------------------------------------------------- Empleada doméstica
build('empleada-domestica', conv='', nota='Son los sueldos mínimos de la escala oficial. Se puede pagar más. No incluye bonos no remunerativos que fije la Comisión ni los aportes que paga el empleador.',
  title='Calculadora de sueldo de empleada doméstica enero 2027: hora y mes | Estudio DMG',
  desc='Calculá cuánto pagarle a una empleada doméstica en enero 2027: valor por hora y mensual de cada categoría, con o sin retiro, antigüedad y zona desfavorable, con la última escala oficial.',
  h1='¿Cuánto pagarle a una empleada doméstica?',
  lead='Con la última escala oficial del personal de casas particulares (diciembre de 2026). Para enero de 2027 todavía no hay un aumento nuevo publicado.',
  law='Ley 26.844 · escala de la Comisión Nacional de Trabajo en Casas Particulares',
  form='''    <label>Categoría<select id="cat"></select></label>
    <label>Modalidad<select id="ret"><option value="c">Con retiro (vuelve a su casa)</option><option value="s">Sin retiro (vive en la casa)</option></select></label>
    <label>¿Cómo trabaja?<select id="mod"><option value="h">Por horas</option><option value="m">Jornada completa (sueldo mensual)</option></select></label>
    <label id="hw">Horas por semana<input id="hs" type="number" min="1" max="48" value="8"></label>
    <div class="two">
      <label>Años de antigüedad<input id="ant" type="number" min="0" max="40" value="0"></label>
      <label class="chk"><input type="checkbox" id="zon"> Zona desfavorable (+31%)</label>
    </div>''',
  totlabel='Sueldo mensual',
  rulesh='Cómo se calcula el sueldo de casas particulares',
  rules=[('Por horas', 'Se multiplica el valor de la hora por las horas trabajadas en el mes (en promedio, 4,33 semanas).'),
         ('Antigüedad', '1% más por cada año trabajado con el mismo empleador.'),
         ('Zona desfavorable', '31% más en La Pampa, Río Negro, Chubut, Neuquén, Santa Cruz, Tierra del Fuego y Patagones.'),
         ('Aguinaldo y vacaciones', 'Tiene los mismos derechos que cualquier trabajador registrado: aguinaldo, vacaciones pagas y licencias.')],
  js=LOAD + GAN + """function init(){const C=D.casas_particulares;$('cat').innerHTML=C.categorias.map((c,i)=>`<option value="${i}">${c.n}</option>`).join('');$('cat').value=C.categorias.length-1}
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  const hora=$('mod').value==='h';$('hw').hidden=!hora;
  if(!D||!D.casas_particulares){tot.textContent='$ 0';sum.textContent='Cargando la escala...';rows.innerHTML='';return}
  const C=D.casas_particulares,c=C.categorias[+$('cat').value],sr=$('ret').value==='s'||c.solo_sin_retiro;
  const vh=sr?c.hs:c.hc,vm=sr?c.ms:c.mc,hs=Math.max(1,+$('hs').value||1),an=Math.max(0,+$('ant').value||0),z=$('zon').checked;
  const base=hora?vh*hs*52/12:vm,adA=base*an*C.antiguedad_pct/100,adZ=z?(base+adA)*C.zona_pct/100:0,t=base+adA+adZ;
  tot.textContent=fmt(t);
  sum.textContent=hora?`${hs} horas por semana a ${fmt(vh)} la hora (${sr?'sin':'con'} retiro).`:`Jornada completa ${sr?'sin':'con'} retiro.`;
  rows.innerHTML=row(hora?'Horas del mes':'Sueldo de la categoría',hora?`${(hs*52/12).toLocaleString('es-AR',{maximumFractionDigits:1})} h`:fmt(vm),hora?`${hs} h × 4,33 semanas.`:'')
   +(hora?row('Valor hora',fmt(vh),c.n+'.'):'')+row('Básico del mes',fmt(base),'')
   +(an?row('Antigüedad',fmt(adA),`${an} año(s) × 1%.`):'')+(z?row('Zona desfavorable',fmt(adZ),'31%.'):'')
   +(hora?row('Por semana',fmt(vh*hs),`${hs} horas.`):'')
   +row('Aguinaldo de diciembre',fmt(t/2),'Medio sueldo si trabajó todo el semestre.')
   +row('Fuente','Escala '+mesN(C.vigencia),`${C.norma}. <a href="${C.fuente}" target="_blank" rel="noopener" style="color:inherit">Ver escala</a>.`);
  msg.innerHTML='<div class="topes"><h3>¿Tenés que registrarla?</h3><p>Te ayudamos con el alta en ARCA, los recibos y los aportes de casas particulares. Además, lo que pagás se puede deducir de Ganancias.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero ayuda para registrarla</button></div>';
  last=`Empleada doméstica · ${c.n}\\nSueldo mensual: ${fmt(t)}\\nResultado orientativo.`;
}""")

# ---------------------------------------------------------------- Sueldo por convenio
build('sueldo-por-convenio', conv='', nota='Escalas cargadas por Estudio DMG a partir de fuentes públicas. Si tu recibo tiene otros ítems (horas extra, guardias, zona, premios), cargalos en "Otros conceptos" para acercarte al sueldo real.',
  title='Calculadora de sueldo por convenio 2027: Comercio, UOM, Sanidad, UOCRA y más | Estudio DMG',
  desc='Calculá cuánto cobra un empleado de comercio, metalúrgico, de sanidad, de la construcción o telefónico según su categoría y antigüedad, con la escala vigente y el sueldo neto estimado.',
  h1='¿Cuánto cobrás según tu convenio?',
  lead='Elegí tu convenio y tu categoría y te mostramos el sueldo bruto de la escala, los adicionales y el neto estimado.',
  law='Escalas salariales de convenios colectivos de trabajo · aportes Ley 24.241',
  form='''    <label>Convenio<select id="cv"></select></label>
    <label>Categoría<select id="ct"></select></label>
    <label>Años de antigüedad<input id="an" type="number" min="0" max="60" value="0"></label>
    <div id="adic" style="display:grid;gap:12px"></div>
    <label>Otros conceptos remunerativos de tu recibo ($)<input id="orem" inputmode="decimal" placeholder="0"><small>Horas extra, guardias, zona, turno, premios: la suma del mes.</small></label>
    <label>Otros conceptos no remunerativos ($)<input id="onr" inputmode="decimal" placeholder="0"><small>Viáticos, refrigerio u otras sumas sin aportes que no figuren arriba.</small></label>
    <label>Cuota sindical (%)<input id="sin" inputmode="decimal" value="2"><small>Si estás afiliado. Ponelo en 0 si no.</small></label>''',
  totlabel='Sueldo neto estimado',
  rulesh='Cómo se arma el sueldo de convenio',
  rules=[('Básico', 'Es el mínimo que fija la escala para tu categoría.'), ('Antigüedad', 'Un porcentaje o un monto por cada año trabajado, según el convenio.'),
         ('Presentismo', 'Un adicional si no faltás. En Comercio es una doceava parte del sueldo (8,33%).'),
         ('Sumas no remunerativas', 'Montos fijos acordados en las paritarias que no tienen aportes jubilatorios.')],
  js=LOAD + GAN + """const CV=(window.CONVENIOS||[]).filter(c=>c.cats&&c.cats.length);
function init(){$('cv').innerHTML=CV.map((c,i)=>`<option value="${i}">${c.nombre} (${/^\\d/.test(c.cct)?'CCT ':''}${c.cct})</option>`).join('');cats()}
function cats(){const c=CV[+$('cv').value];$('ct').innerHTML=c.cats.map((k,i)=>`<option value="${i}">${k[0]}</option>`).join('');$('adic').innerHTML=convAdicForm(c,'ad')}
let cvAnt='0';
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D||!D.seguridad_social||!CV.length){tot.textContent='$ 0';sum.textContent='Cargando...';rows.innerHTML='';return}
  if($('cv').value!==cvAnt){cvAnt=$('cv').value;cats()}
  const c=CV[+$('cv').value],k=c.cats[+$('ct').value]||c.cats[0],s=convSueldo(c,k[1],Math.max(0,+$('an').value||0),convHoras(c,'ad')),si=num($('sin').value)/100;
  const ad=convAdic(c,+$('ct').value||0,'ad'),orem=num($('orem').value),onr=num($('onr').value),rem=s.total+ad.rem+orem,nr=ad.noRem+onr;
  const a=aportes(rem),sind=(rem+nr)*si,g=ganMensual(rem,true,false,0),neto=rem+nr-a.jub-a.pami-a.os-sind-g;
  tot.textContent=fmt(neto);
  sum.textContent=`${k[0]} · ${c.nombre}. Escala de ${c.mes}.`;
  rows.innerHTML=row('Básico',fmt(s.basico),c.porHora?`Valor hora ($ ${k[1].toLocaleString('es-AR')}) × ${convHoras(c,'ad')} horas.`:'')+(s.ant?row('Antigüedad',fmt(s.ant),''):'')+(s.pres?row('Presentismo',fmt(s.pres),''):'')
   +ad.items.map(x=>row(x[0],(x[2]?'':'+ ')+fmt(x[1]),x[2]?'':'No remunerativo: no paga aportes.')).join('')
   +(orem?row('Otros remunerativos','+ '+fmt(orem),'Lo que cargaste de tu recibo.'):'')
   +row('Sueldo bruto remunerativo',fmt(rem),'Base de aportes, aguinaldo e indemnización.')
   +(nr?row('Total no remunerativo','+ '+fmt(nr),c.noRemNota||''):'')+(nr?row('Bruto total del recibo',fmt(rem+nr),''):'')
   +row('Aportes (17%)','− '+fmt(a.jub+a.pami+a.os),'Jubilación, PAMI y obra social.')+(sind?row('Cuota sindical','− '+fmt(sind),''):'')
   +(g?row('Ganancias (estimado)','− '+fmt(g),''):'')+row('Neto en mano',fmt(neto),'')
   +row('Fuente','Escala '+c.mes,`<a href="${c.fuente}" target="_blank" rel="noopener" style="color:inherit">Ver fuente</a>.`);
  const tabla=c.cats.map(x=>{const t=convSueldo(c,x[1],Math.max(0,+$('an').value||0),convHoras(c,'ad')).total;return `<div class="row"><b>${x[0]}</b><span class="v">${fmt(t)}</span></div>`}).join('');
  msg.innerHTML=(c.aviso?`<div class="warn">${c.aviso}</div>`:'')+`<div class="rows"><div class="row"><b>Todas las categorías de ${c.nombre} (bruto)</b><span></span></div>${tabla}</div>`
   +'<div class="topes"><h3>¿Tu recibo no coincide?</h3><p>Revisamos tu recibo de sueldo y vemos si te están pagando lo que corresponde.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero que revisen mi recibo</button></div>';
  last=`${c.nombre} · ${k[0]}\\nBruto remunerativo: ${fmt(rem)}\\nNo remunerativo: ${fmt(nr)}\\nNeto estimado: ${fmt(neto)}\\nResultado orientativo.`;
}""")

# ---------------------------------------------------------------- Bienes Personales
build('bienes-personales', conv='', nota=NOTA_IMP,
  title='Calculadora de Bienes Personales 2026: mínimo no imponible y cuánto pagás | Estudio DMG',
  desc='Calculá si pagás Bienes Personales por el período 2026 y cuánto: mínimo no imponible de $512 millones, exención de casa-habitación y escala de 0,5% y 0,75% (Ley 27.743).',
  h1='¿Pagás Bienes Personales?',
  lead='Cargá tus bienes al 31 de diciembre de 2026 y te decimos si superás el mínimo y cuánto pagarías, con los valores que publicó ARCA.',
  law='Ley 23.966 (texto Ley 27.743) · valores ARCA período fiscal 2026',
  form='''    <label>Casa donde vivís (valuación)<input id="ch" inputmode="decimal" placeholder="0"><small>Está exenta hasta cierto monto.</small></label>
    <label>Otros inmuebles (valuación)<input id="inm" inputmode="decimal" placeholder="0"><small>Casas, departamentos, terrenos, locales.</small></label>
    <label>Autos, motos y otros vehículos<input id="aut" inputmode="decimal" placeholder="0"></label>
    <label>Dólares o pesos en efectivo, cripto y bienes en el exterior<input id="otr" inputmode="decimal" value="600000000"><small>En pesos, al tipo de cambio del 31/12.</small></label>
    <label>Otros bienes gravados<input id="bie" inputmode="decimal" placeholder="Muebles de la casa, créditos, etc."></label>
    <label class="chk"><input type="checkbox" id="reibp"> Adherí al REIBP (régimen especial de la Ley 27.743)</label>
    <p class="sample">Los depósitos en bancos argentinos (caja de ahorro y plazo fijo) y los bonos del Estado están exentos: no los cargues. Las acciones de sociedades argentinas las paga la sociedad.</p>''',
  totlabel='Bienes Personales a pagar',
  rulesh='Cómo se calcula Bienes Personales',
  rules=[('Foto al 31/12', 'Se miran los bienes que tenés el 31 de diciembre de cada año, con las reglas de valuación de la ley.'),
         ('Mínimo no imponible', 'Si tus bienes gravados no superan el mínimo, no pagás. Si lo superan, pagás solo sobre el excedente.'),
         ('Casa-habitación', 'La vivienda donde vivís está exenta hasta un monto alto; solo cuenta lo que lo supera.'),
         ('Exentos', 'Depósitos en bancos argentinos, bonos públicos y algunos fondos están exentos.'),
         ('REIBP', 'Quienes adhirieron al régimen especial ya pagaron por adelantado los períodos 2023 a 2027.')],
  js=LOAD + GAN + """function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D||!D.bienes_personales){tot.textContent='$ 0';sum.textContent='Cargando valores de ARCA...';rows.innerHTML='';return}
  const B=D.bienes_personales,ch=num($('ch').value),chg=Math.max(0,ch-B.casa_habitacion);
  const grav=chg+num($('inm').value)+num($('aut').value)+num($('otr').value)+num($('bie').value),exc=Math.max(0,grav-B.mni),imp=escala(B.escala,exc);
  if($('reibp').checked){tot.textContent='$ 0';sum.textContent='Con el REIBP no presentás ni pagás por el período 2026.';rows.innerHTML=row('Régimen','REIBP','Ley 27.743: cubre los períodos 2023 a 2027.');last='Bienes Personales 2026: adherido al REIBP.';return}
  tot.textContent=fmt(imp);
  sum.textContent=grav>B.mni?`Tus bienes gravados superan el mínimo por ${fmt(exc)}.`:`No superás el mínimo no imponible de ${fmt(B.mni)}: no pagás.`;
  rows.innerHTML=(ch?row('Casa-habitación',fmt(chg),chg?`Paga solo lo que supera ${fmt(B.casa_habitacion)}.`:`Exenta: no supera ${fmt(B.casa_habitacion)}.`):'')
   +row('Total de bienes gravados',fmt(grav),'')+row('Mínimo no imponible','− '+fmt(B.mni),'Período fiscal 2026.')
   +row('Excedente',fmt(exc),'Sobre esto se aplica la escala.')
   +(exc?row('Alícuota',exc>B.escala[1][0]?'0,75% sobre lo que excede '+fmt(B.escala[1][0]):'0,5%',''):'')
   +row('Fuente','ARCA · período 2026',`${B.norma}.`);
  msg.innerHTML='<div class="topes"><h3>La parte difícil es valuar bien</h3><p>Inmuebles a valuación fiscal ajustada, autos según la tabla de ARCA, dólares al cierre del año, cripto y bienes en el exterior: cada uno tiene su regla. Te armamos la declaración jurada.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero que me hagan Bienes Personales</button></div>'
   +(grav>B.mni*.8&&grav<=B.mni?'<div class="warn">Estás cerca del mínimo: con otra valuación podrías superarlo.</div>':'');
  last=`Bienes Personales 2026 (estimado)\\nBienes gravados: ${fmt(grav)}\\nImpuesto: ${fmt(imp)}\\nResultado orientativo.`;
}""")

# ---------------------------------------------------------------- Monotributo o Responsable Inscripto
build('monotributo-o-responsable-inscripto', conv='', nota='Comparación simplificada para orientarte. No incluye Ingresos Brutos (se paga en los dos regímenes), percepciones ni casos especiales. Antes de cambiar de régimen, consultalo.',
  title='¿Monotributo o Responsable Inscripto? Calculadora para comparar 2027 | Estudio DMG',
  desc='Compará cuánto pagarías por año como monotributista y como Responsable Inscripto (IVA, Ganancias y autónomos) con tus ingresos y gastos, con los valores vigentes de ARCA.',
  h1='¿Te conviene el monotributo o ser Responsable Inscripto?',
  lead='Una comparación anual aproximada con tus números, para saber cuál te conviene antes de hablar con un profesional.',
  law='Ley 24.977 (monotributo) · Ley de IVA · Ley de Ganancias · Ley 24.241 (autónomos)',
  form='''    <label>Actividad<select id="act"><option value="s">Servicios</option><option value="v">Venta de cosas muebles</option></select></label>
    <label>Facturación anual (sin IVA)<input id="ing" inputmode="decimal" value="40000000"></label>
    <label>Gastos anuales del negocio<input id="gas" inputmode="decimal" value="8000000"><small>Alquiler, insumos, servicios, mercadería.</small></label>
    <label>¿Qué parte de esos gastos tiene factura A con IVA? (%)<input id="giva" inputmode="decimal" value="50"></label>
    <label class="chk"><input type="checkbox" id="cf" checked> Mis clientes son mayormente consumidores finales (no pueden descontar el IVA)</label>
    <label class="chk"><input type="checkbox" id="osri" checked> Sumar una obra social como Responsable Inscripto, para comparar con la misma cobertura</label>''',
  totlabel='Te conviene',
  rulesh='Qué pagás en cada régimen',
  rules=[('Monotributo', 'Una cuota fija por mes que incluye impuesto, jubilación y obra social. Tiene topes de facturación.'),
         ('Responsable Inscripto', 'Pagás IVA sobre la diferencia entre lo que vendés y lo que comprás, Ganancias sobre la ganancia, y aportes de autónomo.'),
         ('IVA y tus clientes', 'Si le vendés a empresas, el IVA lo pagan ellas y lo descuentan: para vos no es un costo. Si le vendés al público, el IVA sale de tu precio.'),
         ('Autónomos', 'Usamos la categoría que corresponde a servicios o comercio. Con altos ingresos puede ser otra.'),
         ('Obra social', 'El monotributo la incluye. Como Responsable Inscripto no es obligatoria: la sumamos estimada igual que en el monotributo, y podés sacarla.')],
  js=LOAD + GAN + """function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D||!D.autonomos){tot.textContent='—';sum.textContent='Cargando valores de ARCA...';rows.innerHTML='';return}
  const ven=$('act').value==='v',I=num($('ing').value),G=num($('gas').value),gi=Math.min(100,num($('giva').value))/100,cf=$('cf').checked;
  if(!I){tot.textContent='—';sum.textContent='Cargá tu facturación anual.';rows.innerHTML='';return}
  const cs=D.monotributo.categorias,idx=cs.findIndex(c=>I<=c.ingresos);
  let mono=null,cat=null;if(idx>=0){cat=cs[idx];mono=((ven?cat.impuesto_ventas:cat.impuesto_servicios)+cat.sipa+cat.obra_social)*12}
  const ivaDeb=I*.21,ivaCred=G*gi*.21,iva=Math.max(0,ivaDeb-ivaCred),ivaCosto=cf?iva:0;
  const aut=D.autonomos.categorias.II*12,d=D.ganancias.anual.deducciones;
  const gn=Math.max(0,I-G-aut-ivaCosto),gImp=escala(D.ganancias.anual.escala,Math.max(0,gn-d.gni-d.especial_autonomo));
  const osri=$('osri').checked,os=cat&&osri?cat.obra_social*12:0,ri=ivaCosto+gImp+aut+os;
  const gana=mono===null||ri<mono?'Responsable Inscripto':'Monotributo';
  tot.textContent=mono===null?'Responsable Inscripto':gana;
  sum.textContent=mono===null?`Con ${fmt(I)} por año superás el tope del monotributo: tenés que ser Responsable Inscripto.`:`Diferencia estimada: ${fmt(Math.abs(ri-mono))} por año a favor del ${gana.toLowerCase()}.`;
  rows.innerHTML=(mono!==null?row('Monotributo (categoría '+cat.cat+')',fmt(mono)+' por año',`${fmt(mono/12)} por mes con jubilación y obra social.`):row('Monotributo','No podés','Superás la categoría K.'))
   +row('Responsable Inscripto',fmt(ri)+' por año','Suma de los conceptos de abajo.')
   +row('· IVA a pagar',fmt(iva),cf?'21% de lo que vendés menos el IVA de tus compras. Sale de tu precio.':'Lo pagan tus clientes y lo descuentan: no es costo tuyo.')
   +row('· Ganancias',fmt(gImp),`Sobre una ganancia de ${fmt(gn)}, con las deducciones de autónomo.`)
   +row('· Autónomos (categoría II)',fmt(aut),`${fmt(D.autonomos.categorias.II)} por mes.`)
   +(osri?row('· Obra social',fmt(os),cat?'Estimada igual que en el monotributo (los autónomos la contratan aparte).':'Sin categoría de monotributo para estimarla.'):'')
   +row('Fuente','ARCA',`Monotributo: ${D.monotributo.norma}. Autónomos: ${D.autonomos.norma}.`);
  msg.innerHTML='<div class="topes"><h3>Cambiar de régimen es una decisión importante</h3><p>Facturación, IVA, Ganancias, anticipos e Ingresos Brutos cambian por completo. Lo analizamos con tus números reales antes de que des el paso.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero analizar mi caso</button></div>';
  last=`Monotributo vs Responsable Inscripto\\nFacturación: ${fmt(I)}\\nMonotributo: ${mono===null?'excluido':fmt(mono)}\\nResponsable Inscripto: ${fmt(ri)}\\nResultado orientativo.`;
}""")

# ---------------------------------------------------------------- Autónomos
build('autonomos', conv='', nota=NOTA_IMP,
  title='Calculadora de aportes de autónomos 2027: cuánto pagás por categoría | Estudio DMG',
  desc='Calculá cuánto pagás de aportes como trabajador autónomo según tu actividad y categoría (I a V), con los valores vigentes de ARCA, que cambian cada mes desde el día 15.',
  h1='¿Cuánto pagás de autónomos?',
  lead='Los aportes mensuales vigentes según tu actividad, actualizados por ARCA todos los meses.',
  law='Ley 24.241 · valores ARCA desde el 15/12/2026',
  form='''    <label>¿Qué hacés?<select id="act"><option value="s">Profesión, oficio o servicios</option><option value="c">Comercio u otra actividad</option><option value="d">Director, administrador o socio de una sociedad</option></select></label>
    <label>Categoría<select id="cat"><option value="">La que corresponde a mi actividad</option><option>I</option><option>II</option><option>III</option><option>IV</option><option>V</option></select></label>
    <label class="chk"><input type="checkbox" id="pri"> Actividad penosa o riesgosa (régimen diferencial)</label>''',
  totlabel='Aporte mensual',
  rulesh='Cómo se define tu categoría de autónomo',
  rules=[('Por actividad', 'Profesionales, oficios y comerciantes van a las categorías I o II; directores y socios de sociedades, a las III, IV o V.'),
         ('Por ingresos', 'La ley fija la categoría mínima según los ingresos del año. Como esos montos no se actualizan, en la práctica la mayoría queda en la II (servicios y comercio) o en la V (directores).'),
         ('Actualización', 'Los montos suben todos los meses con la movilidad jubilatoria, desde el día 15.'),
         ('Vencimiento', 'Se pagan por mes, en general en la primera quincena del mes siguiente según tu CUIT.')],
  js=LOAD + GAN + """function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D||!D.autonomos){tot.textContent='$ 0';sum.textContent='Cargando valores de ARCA...';rows.innerHTML='';return}
  const A=D.autonomos,ac=$('act').value,cat=$('cat').value||(ac==='d'?'V':'II'),tab=$('pri').checked?A.prima:A.categorias,v=tab[cat];
  tot.textContent=fmt(v);
  sum.textContent=`Categoría ${cat}${$('pri').checked?' (prima)':''}, vigente desde el ${fdate(A.vigencia)}.`;
  rows.innerHTML=Object.keys(tab).map(k=>row('Categoría '+k+(k===cat?' (la tuya)':''),fmt(tab[k]),k<'III'?'Profesiones, oficios y comercio.':'Directores y socios de sociedades.')).join('')
   +row('Por año',fmt(v*12),'Doce meses al valor de hoy.')
   +row('Fuente','ARCA',`${A.norma}. <a href="${A.fuente}" target="_blank" rel="noopener" style="color:inherit">Ver tabla oficial</a>.`);
  msg.innerHTML='<div class="topes"><h3>¿Te conviene el monotributo?</h3><p>Si sos autónomo y Responsable Inscripto, a veces conviene pasarse al monotributo (o al revés). Lo vemos con tus números.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero analizar mi caso</button></div>';
  last=`Autónomos categoría ${cat}: ${fmt(v)} por mes.`;
}""")

# ---------------------------------------------------------------- Sellos ARBA
build('impuesto-de-sellos-arba', conv='', nota=NOTA_IMP,
  title='Calculadora de impuesto de sellos ARBA 2026: alquiler, auto e inmueble | Estudio DMG',
  desc='Calculá el impuesto de sellos en la provincia de Buenos Aires para contratos de alquiler, compraventa de autos usados, boletos y escrituras, con las alícuotas de la Ley 15.558.',
  h1='¿Cuánto pagás de sellos en ARBA?',
  lead='El impuesto de sellos de la provincia de Buenos Aires para los contratos más comunes, con las alícuotas de 2026.',
  law='Ley 15.558 (Impositiva 2026) art. 39 · Código Fiscal PBA',
  form='''    <label>Tipo de contrato<select id="op"></select></label>
    <label id="lm">Monto<input id="mon" inputmode="decimal" value="12000000"><small id="bh"></small></label>
    <label id="vfw" hidden>Valuación fiscal de la vivienda<input id="vf" inputmode="decimal" placeholder="Figura en la boleta de ARBA"><small id="vfh"></small></label>
    <label class="chk"><input type="checkbox" id="mit" checked> Se paga entre las dos partes por mitades</label>''',
  totlabel='Impuesto de sellos',
  rulesh='Cómo funciona el impuesto de sellos',
  rules=[('Qué grava', 'Los contratos firmados por escrito: alquileres, compraventas, boletos, préstamos y otros.'),
         ('Quién paga', 'Las partes del contrato, en general por mitades, salvo que el contrato diga otra cosa. Responden en forma solidaria.'),
         ('Alquileres', 'Se calcula sobre el total de los alquileres de todo el contrato.'),
         ('Plazo', 'Hay que pagarlo dentro de los 15 días hábiles desde la firma.')],
  js=LOAD + GAN + """function init(){const S=D.sellos_arba;$('op').innerHTML=S.operaciones.map((o,i)=>`<option value="${i}">${o.n}</option>`).join('')}
function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D||!D.sellos_arba){tot.textContent='$ 0';sum.textContent='Cargando alícuotas...';rows.innerHTML='';return}
  const S=D.sellos_arba,o=S.operaciones[+$('op').value],M=num($('mon').value),viv=o.exento_vf>0,tope=o.exento_vf||0;
  $('bh').textContent='Base: '+o.base+'.';$('vfw').hidden=!viv;$('vfh').textContent=o.vf_ayuda||'';
  if(!M){tot.textContent='$ 0';sum.textContent='Cargá el monto.';rows.innerHTML='';return}
  const vf=num($('vf').value),ex=viv&&vf&&vf<=tope,al=ex?0:o.alic,imp=M*al/100,mit=$('mit').checked;
  tot.textContent=fmt(imp);
  sum.textContent=ex?`Exento: la valuación fiscal de la vivienda no supera ${fmt(tope)}.`:`${pc(al)} sobre ${fmt(M)}.`;
  rows.innerHTML=row('Alícuota',pc(al),o.n+'.')+row('Impuesto total',fmt(imp),'')
   +(mit?row('A cargo de cada parte',fmt(imp/2),'Si se paga por mitades.'):'')
   +(o.nota?row('Atención','',o.nota):'')+(viv&&!vf?row('Atención','',`Cargá la valuación fiscal: si no supera ${fmt(tope)}, está exento.`):'')
   +row('Plazo de pago',S.plazo,'')+row('Fuente','ARBA · 2026',`${S.norma}${viv&&o.exento_norma?'. Exención: '+o.exento_norma:''}.`);
  msg.innerHTML='<div class="topes"><h3>¿Firmás un contrato?</h3><p>Te ayudamos a liquidar el sellado y revisar las cláusulas impositivas antes de firmar.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero consultar</button></div>';
  last=`Sellos ARBA · ${o.n}\\nMonto: ${fmt(M)}\\nImpuesto: ${fmt(imp)}\\nResultado orientativo.`;
}""")

# ---------------------------------------------------------------- Impuesto al cheque
build('impuesto-al-cheque', conv='', nota=NOTA_IMP,
  title='Calculadora del impuesto al cheque 2027 (débitos y créditos bancarios) | Estudio DMG',
  desc='Calculá cuánto pagás de impuesto a los débitos y créditos bancarios (0,6% + 0,6%) y cuánto podés descontar de Ganancias: 33% en general o 100% si sos micro o pequeña empresa.',
  h1='¿Cuánto te cobran de impuesto al cheque?',
  lead='El impuesto a los débitos y créditos en cuentas bancarias, y la parte que podés recuperar en Ganancias.',
  law='Ley 25.413 · Dto. 409/2018 · Ley 27.264 art. 6',
  form='''    <label>Lo que entra a tu cuenta por mes<input id="cre" inputmode="decimal" value="10000000"><small>Depósitos y transferencias recibidas.</small></label>
    <label>Lo que sale de tu cuenta por mes<input id="deb" inputmode="decimal" value="9000000"><small>Pagos, transferencias y extracciones.</small></label>
    <label>¿Quién sos?<select id="per"><option value="general">Responsable Inscripto o empresa (computa 33%)</option><option value="micro_pequena">Micro o pequeña empresa con certificado MiPyME (100%)</option><option value="mediana_t1_manufactura">Mediana tramo 1 industrial (60%)</option><option value="no">Monotributista o no pago Ganancias</option></select></label>''',
  totlabel='Impuesto por mes',
  rulesh='Cómo funciona el impuesto al cheque',
  rules=[('Alícuotas', '0,6% sobre lo que entra y 0,6% sobre lo que sale de una cuenta corriente o de pago.'),
         ('Exentas', 'Las cuentas sueldo y las de jubilados no pagan por el sueldo o haber que reciben.'),
         ('Pago a cuenta', 'Quien paga Ganancias puede descontar el 33% de lo que le cobraron; las micro y pequeñas empresas, el 100%.'),
         ('Cómo se usa', 'Se descuenta en los anticipos o en la declaración jurada anual de Ganancias.')],
  js=LOAD + GAN + """function calc(){
  const tot=$('tot'),sum=$('sum'),rows=$('rows'),msg=$('msg');msg.innerHTML='';
  if(!D||!D.cheque){tot.textContent='$ 0';sum.textContent='Cargando...';rows.innerHTML='';return}
  const Q=D.cheque,c=num($('cre').value)*Q.alic_credito/100,d=num($('deb').value)*Q.alic_debito/100,t=c+d,p=$('per').value,cp=p==='no'?0:Q.computo[p],rec=t*cp/100;
  tot.textContent=fmt(t);
  sum.textContent=cp?`Podés descontar ${fmt(rec)} por mes de Ganancias (${cp}%). Costo real: ${fmt(t-rec)}.`:'Si no pagás Ganancias, no lo podés recuperar.';
  rows.innerHTML=row('Sobre lo que entra (0,6%)',fmt(c),'')+row('Sobre lo que sale (0,6%)',fmt(d),'')+row('Total por mes',fmt(t),'')
   +row('Computable en Ganancias',fmt(rec),cp?cp+'% del impuesto pagado.':'No aplica.')+row('Costo real por año',fmt((t-rec)*12),'')
   +row('Fuente','ARCA',`${Q.norma}.`);
  msg.innerHTML='<div class="topes"><h3>¿Lo estás computando?</h3><p>Muchos se olvidan de descontar el impuesto al cheque y pagan Ganancias de más. Revisamos tus declaraciones.</p><button type="button" class="pri" onclick="document.getElementById(&quot;cta&quot;).click()">Quiero revisar mis impuestos</button></div>';
  last=`Impuesto al cheque: ${fmt(t)} por mes\\nComputable en Ganancias: ${fmt(rec)}\\nResultado orientativo.`;
}""")
