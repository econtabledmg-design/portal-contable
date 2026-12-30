"""Ejemplos resueltos y guía relacionada que se muestran en cada calculadora, antes de las preguntas frecuentes.
Los inserta tools/seo.py entre los marcadores <!--ej--> y <!--/ej-->. Números de ejemplo, con la cuenta a la vista.
Ganancias: sin montos de ahorro ni topes de deducciones (criterio del dueño)."""

# slug: (título, cuerpo HTML)
EJEMPLOS = {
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
       '.ej li{margin:4px 0}.ej .gr{margin:14px 0 0;font-size:15px}</style>')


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
