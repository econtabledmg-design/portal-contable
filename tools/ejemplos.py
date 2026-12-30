"""Ejemplos resueltos y guía relacionada que se muestran en cada calculadora, antes de las preguntas frecuentes.
Los inserta tools/seo.py entre los marcadores <!--ej--> y <!--/ej-->. Números de ejemplo, con la cuenta a la vista.
Ganancias: sin montos de ahorro ni topes de deducciones (criterio del dueño)."""

# slug: (título, cuerpo HTML)
EJEMPLOS = {
'plazo-fijo-uva': ('Cómo funciona el plazo fijo UVA, con un ejemplo', '''
<p>En un plazo fijo UVA tus pesos se convierten en UVA, una unidad que publica el BCRA todos los días y que se ajusta por el CER, que sigue a la inflación. Al vencimiento, las UVA se vuelven a pasar a pesos al valor de ese día y además cobrás una tasa fija, que suele ser baja. El plazo mínimo es de 90 días.</p>
<p><b>Ejemplo:</b> Martina invierte $1.000.000 a 90 días. Con la UVA a $2.262,32, compra 442,02 UVA.</p>
<ul><li><b>Si la inflación fuera de 1,5% por mes</b>, la UVA subiría cerca de 4,57% en los tres meses y sus UVA valdrían unos $1.045.678.</li>
<li><b>Con una tasa fija de ejemplo del 1% anual</b>, cobraría unos $1.048.257 al vencimiento.</li>
<li><b>Un plazo fijo tradicional</b> a una TNA de ejemplo del 25% le daría $1.061.644 en el mismo plazo.</li></ul>
<p>Con esos números le conviene el tradicional. El UVA gana si la inflación de esos meses supera cerca de 1,93% mensual: esa es la <b>inflación de equilibrio</b>, que la calculadora te muestra con las tasas reales de cada banco.</p>
<h3>Tradicional, a 90 días o precancelable</h3>
<ul><li><b>UVA tradicional:</b> la plata queda inmovilizada todo el plazo, desde 90 días.</li>
<li><b>UVA precancelable:</b> en general te deja retirar la plata desde el día 30. Si la sacás antes, no cobrás el ajuste por UVA sino una tasa fija que fija cada banco, que suele ser menor que la de un plazo fijo común.</li></ul>
<h3>Errores comunes</h3>
<ul><li><b>Comparar con la inflación del último mes.</b> La UVA ajusta con un retraso de alrededor de un mes y medio, así que lo que cobrás refleja la inflación de meses anteriores.</li>
<li><b>Precancelar sin mirar la tasa.</b> Si es probable que necesites la plata antes, la tasa de precancelación es la que define cuánto ganás.</li>
<li><b>Olvidarse de los impuestos.</b> Los depósitos en bancos argentinos están exentos de Bienes Personales, pero los intereses con ajuste pueden tener un tratamiento distinto en Ganancias si presentás declaración jurada. Si es tu caso, consultanos.</li></ul>'''),
'sueldo-por-convenio': ('Cómo se arma un sueldo de convenio, con un ejemplo', '''
<p>Cada convenio colectivo fija un sueldo básico por categoría y los adicionales que se suman encima. Las escalas se actualizan cuando el sindicato y las cámaras firman un acuerdo paritario, en general cada uno a tres meses, y muchas veces suman montos no remunerativos que no llevan aportes.</p>
<p><b>Ejemplo con un básico de ejemplo:</b> Diego es empleado de comercio, tiene 5 años de antigüedad y el básico de su categoría fuera de $1.200.000.</p>
<ul><li><b>Antigüedad (1% por año):</b> $1.200.000 × 5% = $60.000.</li>
<li><b>Presentismo (una doceava parte, 8,33%):</b> ($1.200.000 + $60.000) ÷ 12 = $105.000.</li>
<li><b>Remunerativo:</b> $1.365.000, sobre el que se calculan los aportes, el aguinaldo y las vacaciones.</li>
<li><b>Más las sumas no remunerativas</b> que fije el acuerdo vigente.</li></ul>
<p>La calculadora hace esta cuenta con la escala vigente de cada convenio y te muestra el neto estimado.</p>
<h3>Convenios cargados</h3>
<p>Comercio (CCT 130/75), metalúrgicos UOM (260/75), televisión SATSAID (223/75), telefónicos FOETRA (Telecom, Telefónica y Claro), Sanidad (122/75), construcción UOCRA (76/75) y gastronómicos (389/04). Cuando una escala todavía no tiene la planilla oficial, la calculadora la marca como estimada.</p>
<h3>Próximos aumentos ya acordados</h3>
<ul><li><b>Comercio:</b> hasta mayo de 2027, cada mes pasan $20.000 de la suma no remunerativa al básico.</li>
<li><b>UOM:</b> 2% en enero, 3,5% en marzo y 4% en abril de 2027.</li>
<li><b>UOCRA:</b> 1,8% en enero y 1,8% en febrero de 2027.</li>
<li><b>Sanidad:</b> el acuerdo incluye la escala de enero de 2027.</li></ul>
<h3>Errores comunes</h3>
<ul><li><b>Estar mal categorizado.</b> Si hacés tareas de una categoría más alta, te corresponde esa escala.</li>
<li><b>No contar la antigüedad o el presentismo.</b> Son parte del sueldo y suman para el aguinaldo y la indemnización.</li>
<li><b>Mezclar remunerativo y no remunerativo.</b> Las sumas no remunerativas no llevan aportes y, salvo que el acuerdo diga otra cosa, no suman para el aguinaldo.</li></ul>
<p>Si tu recibo no coincide con la escala, puede haber diferencias a reclamar. Escribinos y revisamos tu caso.</p>'''),
'aguinaldo': ('Ejemplo: aguinaldo completo y proporcional', '''
<p>Sofía cobró como mejor sueldo bruto del segundo semestre $1.400.000.</p>
<ul><li><b>Si trabajó todo el semestre:</b> el aguinaldo es la mitad de ese sueldo, $1.400.000 ÷ 2 = <b>$700.000</b> bruto.</li>
<li><b>Si entró el 1 de septiembre:</b> trabajó 122 de los 184 días del semestre, así que cobra $700.000 × 122 ÷ 184 = <b>$464.130</b>.</li>
<li><b>Neto aproximado:</b> con los descuentos del 17% (jubilación, PAMI y obra social), los $700.000 quedan en $581.000.</li></ul>
<p><b>Error común:</b> tomar el último sueldo. Se usa el mejor del semestre, con todos los conceptos remunerativos.</p>'''),
'sueldo-neto': ('Ejemplo: de bruto a neto', '''
<p>Pablo tiene un sueldo bruto de $1.300.000.</p>
<ul><li><b>Jubilación (11%):</b> $143.000.</li><li><b>PAMI (3%):</b> $39.000.</li><li><b>Obra social (3%):</b> $39.000.</li>
<li><b>Neto antes de cuota sindical y Ganancias:</b> $1.300.000 − $221.000 = <b>$1.079.000</b>.</li></ul>
<p>Los aportes tienen un tope: se calculan hasta la base máxima que fija ANSES cada mes. Si el bruto la supera, el 17% se aplica solo hasta ese tope y el neto crece más que proporcionalmente.</p>
<p><b>Error común:</b> calcular el neto sobre el sueldo básico. Los aportes van sobre todo lo remunerativo: básico, antigüedad, presentismo y adicionales.</p>'''),
'horas-extra': ('Ejemplo: cuánto vale una hora extra', '''
<p>Lucía trabaja 48 horas por semana y cobra $1.200.000 por mes.</p>
<ul><li><b>Valor de la hora normal:</b> $1.200.000 ÷ 200 horas mensuales = $6.000.</li>
<li><b>Hora extra al 50%</b> (lunes a sábado hasta las 13): $6.000 × 1,5 = <b>$9.000</b>.</li>
<li><b>Hora extra al 100%</b> (sábados después de las 13, domingos y feriados): $6.000 × 2 = <b>$12.000</b>.</li></ul>
<p>Si en el mes hizo 10 horas al 50%, cobra $90.000 más. Las horas extra son remunerativas: llevan aportes y suman para el aguinaldo y las vacaciones.</p>
<p><b>Error común:</b> dividir el sueldo por 30 días y por 8 horas. La cuenta correcta usa las horas mensuales de la jornada (200 para 48 horas semanales).</p>'''),
'plazo-fijo': ('Ejemplo: cuánto rinde un plazo fijo a 30 días', '''
<p>Ana deposita $1.000.000 a 30 días con una tasa nominal anual (TNA) de ejemplo del 30%.</p>
<ul><li><b>Interés:</b> $1.000.000 × 30% × 30 ÷ 365 = <b>$24.658</b>.</li>
<li><b>Al vencimiento retira:</b> $1.024.658.</li></ul>
<p>La TNA no es lo que ganás en un mes: hay que pasarla a los días del plazo. Si renovás todos los meses el capital más los intereses, el rendimiento del año es un poco mayor que la TNA por el interés compuesto (eso es la TEA).</p>
<p><b>Error común:</b> comparar el plazo fijo con la inflación anual sin pasar las dos al mismo período. La calculadora te muestra el resultado frente a la inflación esperada.</p>'''),
'iva': ('Ejemplo: agregar y quitar el IVA', '''
<ul><li><b>Agregar:</b> un servicio de $10.000 más IVA del 21% cuesta $10.000 × 1,21 = <b>$12.100</b>.</li>
<li><b>Quitar:</b> si el precio final es $12.100, el neto es $12.100 ÷ 1,21 = <b>$10.000</b>, y el IVA incluido es $2.100.</li></ul>
<p><b>Error común:</b> restarle el 21% al precio final. $12.100 menos el 21% da $9.559, que no es el neto: para sacar el IVA hay que dividir por 1,21 (o por 1,105 si la alícuota es del 10,5%).</p>'''),
}

# slug: (ruta de la guía desde la raíz, título)
GUIA_REL = {
'indemnizacion': ('guias/indemnizacion-por-despido-ley-27802/', 'Indemnización por despido con la Ley 27.802'),
'liquidacion-final-renuncia': ('guias/indemnizacion-por-despido-ley-27802/', 'Indemnización por despido con la Ley 27.802'),
'vacaciones': ('guias/vacaciones-cuantos-dias-y-como-se-pagan/', 'Vacaciones: cuántos días te corresponden y cómo se pagan'),
'monotributo': ('guias/recategorizacion-monotributo-enero-2027/', 'Recategorización del monotributo de enero 2027'),
'ingresos-brutos-arba': ('guias/recategorizacion-monotributo-enero-2027/', 'Recategorización del monotributo de enero 2027'),
'compra-de-dolares': ('guias/devolucion-percepciones-dolar-tarjeta/', 'Devolución del 30% del dólar tarjeta: quién puede recuperarlo'),
'como-pagar-en-el-exterior': ('guias/devolucion-percepciones-dolar-tarjeta/', 'Devolución del 30% del dólar tarjeta: quién puede recuperarlo'),
'ganancias-cuarta-categoria': ('guias/siradig-deducciones-ganancias/', 'SiRADIG: los errores que te hacen perder deducciones'),
'sueldo-neto': ('guias/siradig-deducciones-ganancias/', 'SiRADIG: los errores que te hacen perder deducciones'),
'bienes-personales': ('guias/bienes-personales-2026/', 'Bienes Personales 2026: quién paga y qué hay que declarar'),
}

CSS = ('<style>.ej{border-top:1px solid var(--line);padding:30px 0 10px}.ej h2{font-weight:300;font-size:clamp(24px,4vw,34px);margin:0 0 14px}'
       '.ej .bx{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:6px 18px;line-height:1.6}'
       '.ej li{margin:4px 0}.ej h3{font-size:17px;margin:18px 0 6px}.ej .gr{margin:14px 0 0;font-size:15px}</style>')


def bloque(slug, prefix):
    e, g = EJEMPLOS.get(slug), GUIA_REL.get(slug)
    if not e and not g:
        return ''
    h = ''
    if e:
        h += f'<h2>{e[0]}</h2><div class="bx">{e[1]}</div>'
    if g:
        h += f'<p class="gr">Guía relacionada: <a href="{prefix}{g[0]}">{g[1]}</a></p>'
    return f'<!--ej-->{CSS}<section class="ej"><div class="wrap">{h}</div></section><!--/ej-->\n'
