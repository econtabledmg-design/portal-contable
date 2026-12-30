"""Guías (artículos) del sitio: /guias/ y /guias/<slug>/.
Texto propio, explicativo, con la norma citada y un enlace a la calculadora del tema.
Se genera con seo.inject_all() (tools/pages.py) o suelto: python3 tools/guias.py desde la raíz.
Criterio Ganancias: no dar montos de ahorro; invitar a consultar."""
import json, os, html, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
import seo

SITE = seo.SITE
MAIL = seo.MAIL

# slug: título, descripción, fecha (publicada), actualizada, calculadora (ruta, texto), cuerpo HTML
GUIAS = {}

GUIAS['indemnizacion-por-despido-ley-27802'] = dict(
t='Indemnización por despido con la Ley 27.802: qué cambió y cómo se calcula',
d='Cómo se calcula la indemnización por despido sin causa después de la reforma laboral: base, tope, piso, preaviso, integración y ejemplo paso a paso.',
pub='2026-12-30', mod='2026-12-30', calc=('indemnizacion/', 'Calculá tu indemnización'),
c='''<p class="lead">Si te despiden sin causa, la ley te da derecho a una indemnización por antigüedad y a otros rubros que se pagan junto con ella. La Ley 27.802 de Modernización Laboral, publicada en el Boletín Oficial el 6 de marzo de 2026, cambió la forma de calcular la base. En esta guía te contamos qué cambió, qué sigue igual y cómo hacer la cuenta.</p>

<h2>Qué cobrás si te despiden sin causa</h2>
<p>La liquidación final de un despido sin causa suele tener cinco partes:</p>
<ul>
<li><b>Indemnización por antigüedad</b> (art. 245 de la Ley de Contrato de Trabajo): un sueldo por cada año trabajado o fracción mayor de tres meses.</li>
<li><b>Preaviso</b>, si el empleador no te avisó con anticipación: un mes de sueldo si tenés hasta cinco años de antigüedad, y dos meses si tenés más.</li>
<li><b>Integración del mes de despido</b>: los días que faltan para terminar el mes en que te despidieron, cuando no hubo preaviso.</li>
<li><b>Días trabajados del mes</b>, aguinaldo proporcional y vacaciones no gozadas del año.</li>
<li>El <b>aguinaldo sobre el preaviso y la integración</b>, que suele sumarse porque esos rubros son sueldos que te deberían haber pagado.</li>
</ul>

<h2>Qué cambió con la Ley 27.802</h2>
<p>El artículo 51 de la ley reemplazó el texto del artículo 245. Los cambios más importantes son tres:</p>
<ul>
<li><b>La base es el mejor sueldo "normal y habitual".</b> Se toma la mejor remuneración mensual del último año, pero sin el aguinaldo, sin las vacaciones y sin premios o bonos que no se cobran todos los meses. Un concepto es habitual si lo cobraste al menos seis meses del último año. Si tu sueldo es variable, se usa un promedio.</li>
<li><b>El piso del 67% quedó escrito en la ley.</b> El tope sigue siendo tres veces el promedio de los sueldos del convenio colectivo, pero ahora la ley dice que, si el tope te reduce la base, no puede bajarla más allá del 67% de tu sueldo. Antes ese piso venía de un fallo de la Corte Suprema (el caso Vizzoti).</li>
<li><b>La indemnización es la única reparación del despido</b>, salvo que haya un delito de por medio.</li>
</ul>
<p>Además, la Ley 27.742 (la "Ley Bases", de 2024) ya había eliminado las multas por trabajo no registrado de las leyes 24.013 y 25.323, y fijó el período de prueba en seis meses. Si te despiden dentro de ese período, no corresponde indemnización por antigüedad ni preaviso.</p>

<h2>Qué sigue igual</h2>
<ul>
<li>Un sueldo por año de antigüedad o fracción mayor de tres meses.</li>
<li>El mínimo: la indemnización nunca puede ser menor a un sueldo.</li>
<li>El preaviso de uno o dos meses según la antigüedad, y la integración del mes de despido.</li>
<li>El aguinaldo proporcional y las vacaciones no gozadas.</li>
</ul>

<h2>Ejemplo paso a paso</h2>
<p>Supongamos que Laura trabajó 4 años y 5 meses en un comercio, su mejor sueldo normal y habitual del último año fue de $1.500.000 y la despidieron sin preaviso el 10 de un mes de 30 días.</p>
<ol>
<li><b>Antigüedad.</b> Son 4 años completos y una fracción de 5 meses. Como la fracción supera los tres meses, cuenta como un año más: 5 sueldos.</li>
<li><b>Tope.</b> Hay que comparar su sueldo con tres veces el promedio del convenio. Si el tope fuera más alto que $1.500.000, no se aplica y la base queda en $1.500.000. Si fuera más bajo, la base baja hasta el tope, pero nunca por debajo de $1.005.000 (el 67%).</li>
<li><b>Indemnización por antigüedad.</b> 5 × $1.500.000 = $7.500.000.</li>
<li><b>Preaviso.</b> Tiene menos de cinco años, así que le corresponde un mes: $1.500.000, más el aguinaldo sobre ese mes ($125.000).</li>
<li><b>Integración del mes.</b> Faltaban 20 días para terminar el mes: $1.500.000 ÷ 30 × 20 = $1.000.000, más su aguinaldo.</li>
<li><b>Lo demás.</b> Los 10 días trabajados, el aguinaldo proporcional del semestre y las vacaciones del año que no llegó a tomar.</li>
</ol>
<p>Los números son de ejemplo. En la calculadora podés cargar tu sueldo, tus fechas y tu convenio y ver cada rubro por separado.</p>

<h2>Errores comunes</h2>
<ul>
<li><b>Tomar el último sueldo en lugar del mejor.</b> La base es la mejor remuneración normal y habitual del último año, aunque no sea la del último mes.</li>
<li><b>Sumar el aguinaldo a la base.</b> Con la ley nueva queda afuera de la base de la indemnización por antigüedad.</li>
<li><b>Olvidarse de la fracción de meses.</b> Cuatro años y cuatro meses son cinco sueldos, no cuatro.</li>
<li><b>Firmar sin revisar.</b> Antes de firmar una liquidación final, conviene que alguien revise cada rubro, sobre todo si cobrabas premios, horas extra o comisiones.</li>
</ul>

<h2>Fuentes</h2>
<p>Ley 20.744 de Contrato de Trabajo, arts. 231, 232, 233 y 245, con las modificaciones de la Ley 27.742 y de la Ley 27.802 (Boletín Oficial, 6/3/2026). Esta guía es informativa y no reemplaza el asesoramiento profesional sobre tu caso.</p>''')

GUIAS['vacaciones-cuantos-dias-y-como-se-pagan'] = dict(
t='Vacaciones: cuántos días te corresponden y cómo se pagan',
d='Cuántos días de vacaciones te tocan según tu antigüedad, cómo se calcula el pago, cuándo se avisan y qué cambió con la reforma laboral.',
pub='2026-12-30', mod='2026-12-30', calc=('vacaciones/', 'Calculá tus vacaciones'),
c='''<p class="lead">Las vacaciones pagas son un derecho de todo trabajador en relación de dependencia. Cuántos días te tocan depende de tu antigüedad, y el pago tiene una cuenta propia que hace que ese mes cobres un poco más que un sueldo normal. La Ley 27.802 cambió cómo se pueden dividir y avisar, pero no la cantidad de días.</p>

<h2>Cuántos días te corresponden</h2>
<p>El artículo 150 de la Ley de Contrato de Trabajo fija los días según la antigüedad que tengas al 31 de diciembre del año al que corresponden las vacaciones:</p>
<table class="tb"><tr><th>Antigüedad</th><th>Días corridos</th></tr>
<tr><td>Hasta 5 años</td><td>14</td></tr>
<tr><td>Más de 5 y hasta 10 años</td><td>21</td></tr>
<tr><td>Más de 10 y hasta 20 años</td><td>28</td></tr>
<tr><td>Más de 20 años</td><td>35</td></tr></table>
<p>Son días corridos, no hábiles: los sábados, domingos y feriados que caen dentro de tus vacaciones cuentan como días de descanso. Tu convenio colectivo puede darte más días, nunca menos.</p>

<h2>Si entraste este año</h2>
<p>Para tener las vacaciones completas tenés que haber trabajado al menos la mitad de los días hábiles del año. Si no llegaste, te corresponde un día de vacaciones por cada 20 días de trabajo efectivo. Por ejemplo, si entraste en septiembre y trabajaste 70 días hábiles hasta fin de año, te tocan 3 días.</p>

<h2>Cómo se calcula el pago</h2>
<p>El artículo 155 dice que, para un sueldo mensual, cada día de vacaciones vale el sueldo dividido por 25, no por 30. Por eso las vacaciones se pagan un poco mejor que un día común.</p>
<p><b>Ejemplo:</b> Martín tiene 7 años de antigüedad y un sueldo bruto de $1.200.000. Le corresponden 21 días. El valor de cada día es $1.200.000 ÷ 25 = $48.000, así que sus vacaciones valen 21 × $48.000 = $1.008.000. En el recibo, esos 21 días se pagan a $48.000 y el resto del mes a valor normal.</p>
<p>El pago tiene que hacerse antes de que empiecen las vacaciones. Lleva los mismos descuentos que el sueldo: 11% de jubilación, 3% de PAMI y 3% de obra social, y puede tener retención de Ganancias.</p>

<h2>Qué cambió con la reforma laboral</h2>
<p>La Ley 27.802 reemplazó el artículo 154, que regula cuándo y cómo se toman:</p>
<ul>
<li><b>Aviso con 30 días de anticipación.</b> El empleador tiene que avisarte por escrito la fecha de tus vacaciones con 30 días de anticipación. Antes eran 45.</li>
<li><b>Se pueden dividir.</b> Si los dos están de acuerdo, las vacaciones se pueden tomar en partes, siempre que ninguna sea menor a 7 días corridos.</li>
<li><b>El período sigue siendo de octubre a abril.</b> Las vacaciones se otorgan entre el 1 de octubre y el 30 de abril. Fuera de ese período hace falta que las dos partes estén de acuerdo.</li>
<li><b>Verano al menos cada tres años.</b> Si no te tocan todos los años en verano, te tienen que tocar por lo menos una vez cada tres.</li>
<li><b>Si te enfermás durante las vacaciones</b>, los días que no pudiste disfrutar se tienen que reprogramar.</li>
</ul>

<h2>Si te vas de la empresa</h2>
<p>Las vacaciones no se pueden cambiar por plata mientras trabajás. La excepción es cuando termina la relación laboral, por renuncia o despido: ahí te tienen que pagar las vacaciones proporcionales al tiempo trabajado en el año, que no llegaste a tomar.</p>

<h2>Errores comunes</h2>
<ul>
<li><b>Dividir por 30.</b> El valor del día de vacaciones es el sueldo dividido por 25.</li>
<li><b>Contar la antigüedad a la fecha de las vacaciones.</b> Se cuenta al 31 de diciembre del año al que corresponden.</li>
<li><b>Olvidarse del convenio.</b> Algunos convenios dan más días o un adicional por vacaciones. Revisá el tuyo antes de hacer la cuenta.</li>
</ul>

<h2>Fuentes</h2>
<p>Ley 20.744 de Contrato de Trabajo, arts. 150 a 157, con el art. 154 según la Ley 27.802 (Boletín Oficial, 6/3/2026). Tu convenio colectivo puede tener condiciones más favorables. Esta guía es informativa y no reemplaza el asesoramiento profesional.</p>''')

GUIAS['recategorizacion-monotributo-enero-2027'] = dict(
t='Recategorización del monotributo de enero 2027: fechas y qué revisar',
d='Cuándo hay que recategorizarse en el monotributo en enero de 2027, hasta qué día hay tiempo, qué parámetros se miran y qué pasa si superás la categoría K.',
pub='2026-12-30', mod='2026-12-30', calc=('monotributo/', 'Calculá tu categoría'),
c='''<p class="lead">Dos veces por año, en enero y en julio, los monotributistas tienen que revisar si siguen en la categoría correcta. En enero de 2027 toca la primera recategorización del año, y conviene hacerla con tiempo para no pagar de más ni quedar en una categoría que no te corresponde.</p>

<h2>Las fechas</h2>
<ul>
<li><b>Cuándo abre:</b> en enero de 2027, cuando ARCA publique las escalas nuevas, que se actualizan con la inflación del semestre.</li>
<li><b>Hasta cuándo:</b> el trámite vence el 5 de febrero de 2027.</li>
<li><b>Desde cuándo rige:</b> las escalas nuevas valen del 1 de febrero al 31 de julio de 2027, y la cuota de tu nueva categoría se paga desde febrero.</li>
</ul>
<p>Hasta que ARCA publique las escalas nuevas, la cuota de enero se paga con la categoría y los valores actuales.</p>

<h2>Qué se mira para saber tu categoría</h2>
<p>La categoría es la más alta que te marque cualquiera de estos parámetros, mirando los últimos 12 meses (de enero a diciembre de 2026 en esta recategorización):</p>
<ul>
<li><b>Ingresos brutos:</b> todo lo que facturaste en esos 12 meses.</li>
<li><b>Superficie afectada</b> a la actividad, si tenés local u oficina. No rige en localidades de hasta 40.000 habitantes.</li>
<li><b>Energía eléctrica</b> consumida en el año.</li>
<li><b>Alquileres</b> que pagaste por el lugar donde trabajás.</li>
<li><b>Precio unitario máximo</b>, solo si vendés cosas muebles.</li>
</ul>
<p>Por ejemplo, si por tus ingresos estás en la categoría C pero el alquiler de tu local te ubica en la D, te corresponde la D.</p>

<h2>Cómo se hace</h2>
<ol>
<li>Entrá al portal de Monotributo de ARCA con tu CUIT y tu clave fiscal.</li>
<li>Revisá los datos que muestra: ingresos, superficie, energía y alquileres. Si algo no coincide con lo real, corregilo con tus comprobantes.</li>
<li>El sistema te propone la categoría que corresponde. Si está bien, confirmala.</li>
<li>Descargá la nueva credencial de pago.</li>
</ol>
<p>Si con los valores nuevos seguís en la misma categoría, no tenés que hacer nada. Igual conviene entrar y mirar, porque los topes cambian cada semestre.</p>

<h2>Si bajaste de categoría</h2>
<p>Recategorizarse no es solo para subir. Si facturaste menos que en el semestre anterior, podés bajar de categoría y pagar una cuota menor desde febrero. Si no hacés el trámite, seguís pagando la cuota de tu categoría actual.</p>

<h2>Si superaste la categoría K</h2>
<p>Si tus ingresos de los últimos 12 meses superan el tope de la categoría más alta, o superás otro de los límites del régimen, quedás excluido del monotributo y tenés que pasar al régimen general como Responsable Inscripto: IVA, Ganancias y aportes de autónomo. Es un cambio grande, así que conviene anticiparse y ver los números antes de llegar al límite.</p>

<h2>Errores comunes</h2>
<ul>
<li><b>Mirar solo la facturación.</b> El alquiler o la superficie del local pueden subirte de categoría aunque tus ingresos no.</li>
<li><b>Dejarlo para el último día.</b> Si te equivocás o el sistema muestra datos que no son tuyos, necesitás tiempo para revisarlos.</li>
<li><b>No recategorizarse.</b> ARCA cruza tu facturación y tus gastos, y puede recategorizarte de oficio si detecta que te corresponde una categoría más alta.</li>
<li><b>Olvidarse de Ingresos Brutos.</b> En la Provincia de Buenos Aires, con el Monotributo Unificado, la cuota de Ingresos Brutos también cambia con tu categoría.</li>
</ul>

<h2>Fuentes</h2>
<p>Ley 24.977 (Anexo), con las modificaciones de la Ley 27.743, y Resolución General AFIP 5546/2024. Las fechas son las informadas para enero de 2027; confirmalas en el portal de ARCA cuando abra la recategorización. Esta guía es informativa y no reemplaza el asesoramiento profesional.</p>''')

GUIAS['devolucion-percepciones-dolar-tarjeta'] = dict(
t='Cómo pedir la devolución del 30% del dólar tarjeta',
d='Quién puede recuperar las percepciones del 30% de las compras con tarjeta en el exterior, desde cuándo, qué hace falta y qué hacen los que pagan Ganancias o Bienes Personales.',
pub='2026-12-30', mod='2026-12-30', calc=('como-pagar-en-el-exterior/', 'Compará cómo pagar en tu viaje'),
c='''<p class="lead">Cuando pagás en pesos una compra en el exterior con tarjeta, te cobran una percepción del 30% además del dólar oficial. Esa percepción no es un impuesto definitivo: es un adelanto de Ganancias o de Bienes Personales. Por eso, si no pagás esos impuestos, podés pedir que te la devuelvan.</p>

<h2>Qué es el 30% y cuándo te lo cobran</h2>
<p>La Resolución General ARCA 5617/2024 fija una percepción del 30% sobre los consumos en el exterior con tarjeta de crédito o débito, las extracciones de efectivo afuera, los servicios digitales del exterior, los pasajes y los paquetes turísticos, siempre que se paguen en pesos. Si pagás el resumen con dólares propios, no te cobran la percepción.</p>
<p>Desde abril de 2025, la compra de dólares para ahorro ya no lleva percepción.</p>

<h2>Quién puede pedir la devolución</h2>
<p>Pueden pedirla las personas que no están inscriptas en Ganancias ni en Bienes Personales y que no tienen obligación de inscribirse. Por ejemplo:</p>
<ul>
<li><b>Monotributistas</b> que no pagan Bienes Personales.</li>
<li><b>Empleados en relación de dependencia</b> a los que no les retienen Ganancias sobre el sueldo.</li>
<li><b>Jubilados</b> y otras personas sin inscripción en esos impuestos.</li>
</ul>
<p>Si la tarjeta es de un familiar adicional que no está inscripto, ese familiar puede pedir su propia devolución.</p>

<h2>Desde cuándo</h2>
<p>Las percepciones de un año se piden desde el 1 de enero del año siguiente. Las que te cobraron durante 2026 se pueden pedir desde el 1 de enero de 2027.</p>

<h2>Qué necesitás</h2>
<ul>
<li>CUIT o CUIL y clave fiscal nivel 3.</li>
<li>Una cuenta bancaria a tu nombre, con su CBU declarado en ARCA.</li>
<li>El Domicilio Fiscal Electrónico activo, porque por ahí te avisan cómo sigue el trámite.</li>
<li>Los resúmenes de tu tarjeta, para controlar cada percepción y su fecha.</li>
</ul>

<h2>Cómo es el trámite</h2>
<ol>
<li>Entrá a ARCA con tu clave fiscal y abrí el servicio "Devolución de percepciones". Si no lo tenés, agregalo desde el Administrador de Relaciones.</li>
<li>El sistema muestra las percepciones que informaron los bancos y las tarjetas, mes por mes. Compará con tus resúmenes.</li>
<li>Si falta alguna, podés cargarla a mano con los datos del resumen.</li>
<li>Confirmá la solicitud. Si la aprueban, ARCA te transfiere la plata a tu CBU.</li>
</ol>
<p>No hay un plazo fijo para el pago: depende de la revisión de ARCA y puede tardar de semanas a algunos meses.</p>

<h2>Si pagás Ganancias o Bienes Personales</h2>
<p>En ese caso no pedís la devolución. La percepción funciona como un pago a cuenta: la descontás del impuesto a pagar en tu declaración jurada anual. Si sos empleado y te retienen Ganancias, la cargás en el SiRADIG para que tu empleador la compute en la liquidación anual.</p>

<h2>Errores comunes</h2>
<ul>
<li><b>No revisar los resúmenes.</b> A veces una percepción no aparece en el sistema y hay que cargarla a mano.</li>
<li><b>Tener el CBU o el domicilio electrónico sin configurar.</b> Sin eso el trámite no avanza.</li>
<li><b>Pedir la devolución estando inscripto.</b> Si pagás Ganancias o Bienes Personales, va en la declaración jurada.</li>
</ul>

<h2>Fuentes</h2>
<p>Resolución General ARCA 5617/2024 y servicio "Devolución de percepciones" de ARCA. Esta guía es informativa y no reemplaza el asesoramiento profesional sobre tu caso.</p>''')

GUIAS['siradig-deducciones-ganancias'] = dict(
t='SiRADIG: los errores que te hacen perder deducciones y cuándo conviene un contador',
d='Por qué muchos empleados pagan más Ganancias de lo que deberían, los errores más comunes en el SiRADIG, las fechas del año 2026 y cuándo conviene que lo cargue un contador.',
pub='2026-12-30', mod='2026-12-30', calc=('ganancias-cuarta-categoria/', 'Mirá tu nivel de retención'),
c='''<p class="lead">Si sos empleado y te retienen Ganancias, lo que informás en el SiRADIG define cuánto te descuentan. Muchas personas pagan de más porque no cargan gastos que podían deducir, o los cargan mal y después tienen que devolver. En esta guía te contamos dónde están los errores más comunes y cuándo conviene dejarlo en manos de un profesional.</p>

<h2>Qué es el SiRADIG y por qué importa</h2>
<p>Es el formulario de ARCA donde el empleado le informa a su empleador sus cargas de familia, sus deducciones, otros sueldos si tiene más de un trabajo y algunas percepciones. Con esa información la empresa calcula la retención de cada mes y hace la liquidación anual. Si no cargás nada, la empresa retiene como si no tuvieras ningún gasto que deducir.</p>

<h2>Qué tipo de gastos pueden bajar la retención</h2>
<p>Entre otros: cargas de familia, medicina prepaga, honorarios médicos, alquiler de la vivienda, intereses de un crédito hipotecario, servicio doméstico, gastos educativos de los hijos, indumentaria de trabajo, seguros de vida y de retiro, donaciones y gastos de sepelio. Cada uno tiene condiciones, comprobantes y límites distintos, que cambian todos los años.</p>

<h2>Los errores que más plata cuestan</h2>
<ul>
<li><b>No cargar nada.</b> Es el más común: la retención sale completa aunque tengas gastos deducibles todos los meses.</li>
<li><b>Cargar un gasto que no corresponde.</b> Si ARCA lo objeta después, la diferencia se paga con intereses.</li>
<li><b>Comprobantes que no sirven.</b> Facturas a nombre de otra persona, de otro período o de un tipo que no se acepta para esa deducción.</li>
<li><b>Hijos mal repartidos.</b> Cuando los dos padres trabajan, la forma de cargarlos cambia el resultado de los dos.</li>
<li><b>Otro empleo sin informar.</b> Si tenés dos sueldos y no lo informás, te retienen de menos y en la liquidación anual aparece un saldo a pagar.</li>
<li><b>Percepciones olvidadas.</b> Las del dólar tarjeta se pueden computar contra Ganancias, pero solo si se informan a tiempo.</li>
<li><b>Llegar tarde.</b> Lo que no se carga antes del cierre ya no se recupera por esta vía.</li>
</ul>

<h2>Las fechas del año 2026</h2>
<ul>
<li><b>Sueldo de diciembre:</b> el corte para que impactara fue el 15 de diciembre de 2026, y cada empresa fija el suyo.</li>
<li><b>Liquidación anual:</b> hay tiempo hasta el 31 de marzo de 2027 para cargar o corregir las deducciones de 2026. La empresa las computa en la liquidación anual, que suele verse en el sueldo de abril.</li>
<li><b>Percepciones de 2026:</b> se pueden informar desde el 1 de enero de 2027.</li>
</ul>
<p>Si no llegaste para diciembre, todavía estás a tiempo de recuperar lo del año.</p>

<h2>Cuándo conviene que lo haga un contador</h2>
<ul>
<li>Tenés más de un trabajo, o cambiaste de empleo durante el año.</li>
<li>Tenés hijos y tu pareja también trabaja.</li>
<li>Pagás alquiler, prepaga, servicio doméstico o un crédito hipotecario.</li>
<li>Viajaste y te cobraron el 30% del dólar tarjeta.</li>
<li>Tenés ingresos además del sueldo, como alquileres, inversiones o un monotributo.</li>
<li>Nunca cargaste el SiRADIG o no sabés si lo que cargaste está bien.</li>
</ul>
<p>En cualquiera de esos casos, revisar el formulario con un profesional suele recuperar más de lo que cuesta, y evita reclamos de ARCA más adelante.</p>

<h2>Fuentes</h2>
<p>Ley de Impuesto a las Ganancias (t.o. 2019), arts. 30 y 85, y Resolución General AFIP 4003/2017 (régimen de retención para empleados). Fechas informadas para el período fiscal 2026. Esta guía es informativa y no reemplaza el asesoramiento profesional. En Estudio DMG cargamos y revisamos tu SiRADIG por vos.</p>''')

GUIAS['bienes-personales-2026'] = dict(
t='Bienes Personales 2026: quién paga y qué hay que declarar',
d='Quién paga Bienes Personales por el período 2026, cuál es el mínimo no imponible, qué bienes están exentos, cómo se valúa todo al 31 de diciembre y quiénes presentan la declaración informativa.',
pub='2026-12-30', mod='2026-12-30', calc=('bienes-personales/', 'Calculá si pagás y cuánto'),
c='''<p class="lead">Bienes Personales es un impuesto anual sobre lo que tenés al 31 de diciembre: inmuebles, autos, dinero, inversiones y otros bienes. Lo pagan las personas cuyo patrimonio supera un mínimo que se actualiza cada año. Esta guía repasa qué cambia para el período fiscal 2026.</p>

<h2>La fecha que importa: 31 de diciembre</h2>
<p>El impuesto mira tu patrimonio en una sola foto: el 31 de diciembre de 2026. No importa cuánto tuviste durante el año, sino lo que tenías ese día. Por eso las decisiones de fin de año, como dónde tenés tus ahorros, cambian el resultado.</p>

<h2>Quién paga</h2>
<ul>
<li><b>Residentes en Argentina</b> pagan por sus bienes en el país y en el exterior.</li>
<li><b>Mínimo no imponible 2026:</b> $512.200.873,06. Si tu patrimonio gravado no lo supera, no pagás.</li>
<li><b>Casa-habitación:</b> la vivienda donde vivís está exenta hasta $1.792.703.055,71 de valuación.</li>
<li><b>Alícuotas:</b> sobre lo que supera el mínimo se paga 0,5% hasta $70.113.662,07 y 0,75% sobre el resto.</li>
</ul>

<h2>Qué bienes no se cuentan</h2>
<p>Hay bienes exentos que no suman para el mínimo ni pagan, con sus condiciones:</p>
<ul>
<li>Cajas de ahorro y plazos fijos en bancos argentinos, en pesos o en dólares.</li>
<li>Títulos públicos argentinos.</li>
<li>Algunos fondos comunes de inversión y obligaciones negociables con oferta pública.</li>
<li>Inmuebles rurales, en ciertos casos.</li>
</ul>
<p>Sí se cuentan, entre otros: inmuebles (salvo la exención de la vivienda), autos, dinero en efectivo, cuentas y dólares en el exterior, acciones, CEDEARs, criptomonedas y créditos a cobrar.</p>

<h2>Ejemplo</h2>
<p>Carlos tiene al 31 de diciembre de 2026 un departamento donde vive, un auto valuado en $25.000.000, dólares en efectivo por $40.000.000 y un plazo fijo de $60.000.000.</p>
<ul>
<li>El departamento está dentro de la exención de casa-habitación.</li>
<li>El plazo fijo está exento.</li>
<li>Su patrimonio gravado es $65.000.000 (auto y efectivo), muy por debajo del mínimo: no paga.</li>
</ul>
<p>Si en lugar del plazo fijo tuviera esos $60.000.000 en efectivo, el patrimonio gravado sería $125.000.000: tampoco llegaría al mínimo, pero conviene seguir la cuenta año a año.</p>

<h2>La declaración informativa</h2>
<p>Algunos empleados, jubilados y pensionados tienen que presentar una declaración jurada informativa aunque no paguen el impuesto: los que en 2026 tuvieron ingresos brutos de más de $262.223.383,21. Quienes adhirieron al Régimen Especial de Ingreso (REIBP) están dispensados de presentar por los períodos 2024 a 2027.</p>

<h2>Cuándo se presenta</h2>
<p>La declaración jurada del período 2026 se presenta a mediados de 2027, según el calendario de vencimientos que publica ARCA. Las percepciones del dólar tarjeta que te imputaron a Bienes Personales se descuentan del impuesto a pagar.</p>

<h2>Errores comunes</h2>
<ul>
<li><b>Valuar a precio de mercado.</b> Cada bien tiene su regla: los inmuebles, por ejemplo, se valúan con criterios propios del impuesto.</li>
<li><b>Olvidarse de lo que está afuera.</b> Las cuentas, las billeteras y los bienes en el exterior se declaran.</li>
<li><b>Seguir inscripto sin necesidad.</b> Si ya no superás el mínimo, se puede pedir la baja, que no borra los períodos anteriores.</li>
</ul>

<h2>Fuentes</h2>
<p>Ley 23.966, Título VI, con el texto de la Ley 27.743, y valores informados por ARCA para el período fiscal 2026. Esta guía es informativa y no reemplaza el asesoramiento profesional sobre tu caso.</p>''')

CSS = '''<style>
:root{--bg:#F4F6FA;--ink:#0B2545;--sky:#1A4BA8;--pink:#FF6B1A;--card:#fff;--line:#DCE3EE;--mute:#5B6B82}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.65}
.wrap{max-width:760px;margin:0 auto;padding:0 18px}
header{background:#0B2545;padding:12px 0}header .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
header img{height:34px;vertical-align:middle}header nav a{color:#fff;text-decoration:none;font-size:14px;margin-left:14px}
main{padding:24px 0 40px}.miga{font-size:13px;color:var(--mute)}.miga a{color:var(--mute)}
h1{font-weight:300;font-size:clamp(28px,5vw,40px);line-height:1.2;margin:8px 0 6px}.fecha{font-size:13px;color:var(--mute);margin:0 0 18px}
h2{font-size:21px;margin:30px 0 8px}.lead{font-size:18px}li{margin:4px 0}a{color:var(--sky)}
.tb{border-collapse:collapse;width:100%;background:var(--card);margin:8px 0}.tb th,.tb td{border:1px solid var(--line);padding:8px 10px;text-align:left}
.calc{background:var(--card);border:1px solid var(--sky);border-radius:14px;padding:16px 18px;margin:24px 0}.calc b{display:block;margin-bottom:8px}
.btn{display:inline-block;background:#FF6B1A;color:#fff;font-weight:600;text-decoration:none;border-radius:99px;padding:11px 20px}
.cta{background:#0B2545;color:#fff;border-radius:16px;padding:18px 20px;margin:30px 0 0}.cta p{margin:0 0 12px;color:#cfdcf0}
.lista a{display:block;background:var(--card);border:1px solid var(--sky);border-radius:14px;padding:16px;margin:0 0 12px;text-decoration:none;color:var(--ink)}
.lista b{display:block;font-size:18px;font-weight:600}.lista span{display:block;color:var(--mute);font-size:14.5px;margin-top:4px}
footer{background:#0B2545;color:#cfdcf0;padding:18px 0;font-size:13px}.pie{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px}.pie a{color:inherit;text-decoration:underline}
</style>'''


def fecha(iso):
    a, m, d = iso.split('-')
    meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
    return f'{int(d)} de {meses[int(m) - 1]} de {a}'


def pagina(titulo, desc, url, cuerpo, pre, ld=''):
    return f'''<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titulo)} | Estudio DMG</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">{seo.ADS}<link rel="icon" href="{pre}assets/isotipo.svg">{CSS}{ld}</head><body>
<header><div class="wrap"><a href="{pre}"><img src="{pre}assets/logo-oscuro.svg" alt="Estudio DMG"></a><nav><a href="{pre}">Calculadoras</a><a href="{pre}guias/">Guías</a></nav></div></header>
<main class="wrap">{cuerpo}</main>
<footer><div class="wrap">Estudio DMG · Calculadoras laborales, impositivas y financieras argentinas.{seo.pie(pre)}</div></footer>
{seo.GC}
</body></html>
'''


def generar():
    os.makedirs('guias', exist_ok=True)
    items = ''
    for slug, g in GUIAS.items():
        url = SITE + f'guias/{slug}/'
        ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': g['t'], 'description': g['d'],
              'datePublished': g['pub'], 'dateModified': g['mod'], 'inLanguage': 'es-AR', 'mainEntityOfPage': url,
              'author': {'@type': 'Organization', 'name': 'Estudio DMG', 'url': SITE},
              'publisher': {'@type': 'Organization', 'name': 'Estudio DMG', 'logo': {'@type': 'ImageObject', 'url': SITE + 'assets/isotipo.svg'}}}
        ld = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
        ruta, txt = g['calc']
        calc = f'<div class="calc"><b>Hacé la cuenta con tus números</b><a class="btn" href="../../{ruta}">{txt}</a></div>'
        cta = (f'<div class="cta"><p>¿Querés que veamos tu caso? En Estudio DMG te ayudamos a distancia y en lenguaje claro.</p>'
               f'<a class="btn" href="mailto:{MAIL}?subject={urllib.parse.quote("Consulta: " + g["t"])}">Escribinos</a></div>')
        mod = f' · Actualizada el {fecha(g["mod"])}' if g['mod'] != g['pub'] else ''
        cuerpo = (f'<p class="miga"><a href="../../">Inicio</a> › <a href="../">Guías</a></p><h1>{html.escape(g["t"])}</h1>'
                  f'<p class="fecha">Por Estudio DMG · {fecha(g["pub"])}{mod}</p>{g["c"]}{calc}{cta}')
        os.makedirs(f'guias/{slug}', exist_ok=True)
        open(f'guias/{slug}/index.html', 'w', encoding='utf-8').write(pagina(g['t'], g['d'], url, cuerpo, '../../', ld))
        items += f'<a href="{slug}/"><b>{html.escape(g["t"])}</b><span>{html.escape(g["d"])}</span></a>'
    cuerpo = ('<p class="miga"><a href="../">Inicio</a> › Guías</p><h1>Guías</h1>'
              '<p class="lead">Explicaciones claras sobre sueldos, impuestos y trámites en Argentina, con la norma citada y un ejemplo. '
              'Cada guía tiene al lado su calculadora para que hagas la cuenta con tus números.</p>'
              f'<div class="lista">{items}</div>')
    open('guias/index.html', 'w', encoding='utf-8').write(
        pagina('Guías de sueldos, impuestos y trámites', 'Guías claras sobre indemnización, vacaciones, monotributo, percepciones y otros temas laborales e impositivos de Argentina.',
               SITE + 'guias/', cuerpo, '../'))


if __name__ == '__main__':
    generar()
