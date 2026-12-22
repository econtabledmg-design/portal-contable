"""Preguntas frecuentes de cada calculadora (se muestran en la página y como datos estructurados FAQPage).
Reglas: respuestas cortas, ciertas y coherentes con los criterios de CLAUDE.md. Sin montos que cambien seguido
(para eso está la calculadora y los datos de data/*.json). Las agrega tools/seo.py."""

FAQS = {
'indemnizacion': [
 ('¿Cómo se calcula la indemnización por despido sin causa?', 'Es un mes de sueldo por cada año trabajado o fracción mayor a tres meses, tomando la mejor remuneración mensual, normal y habitual del último año. La Ley 27.802 aclara que no se cuentan el aguinaldo, las vacaciones ni los premios que no son mensuales.'),
 ('¿Qué conceptos cobro además de la indemnización?', 'El preaviso (si no te avisaron con anticipación), la integración del mes de despido, los días trabajados del mes, el aguinaldo proporcional y las vacaciones no gozadas, cada uno con su aguinaldo cuando corresponde.'),
 ('¿Hay un tope para la indemnización?', 'Sí. La base mensual no puede superar tres veces el promedio de las remuneraciones del convenio colectivo, pero ese tope no puede dejar la base por debajo del 67% de tu mejor sueldo (art. 245 de la Ley de Contrato de Trabajo, según la Ley 27.802).'),
 ('¿Me corresponde indemnización si trabajé menos de 6 meses?', 'No. Durante el período de prueba no hay indemnización por antigüedad ni preaviso, aunque sí cobrás los días trabajados, el aguinaldo y las vacaciones proporcionales.'),
 ('¿Cuánto preaviso me corresponde?', 'Un mes si tenés hasta 5 años de antigüedad y dos meses si tenés más. Si el empleador no te avisa con ese tiempo, te lo tiene que pagar.'),
],
'liquidacion-final-renuncia': [
 ('¿Qué me pagan si renuncio?', 'Los días trabajados del mes, el aguinaldo proporcional del semestre y las vacaciones que no te tomaste, con su parte de aguinaldo. No hay indemnización.'),
 ('¿Tengo que dar preaviso si renuncio?', 'La ley pide avisar con 15 días de anticipación. Si no lo hacés, el empleador podría reclamarlo, pero en la práctica casi nunca se descuenta.'),
 ('¿Cómo se presenta la renuncia?', 'Por telegrama laboral gratuito o ante la autoridad administrativa del trabajo (art. 240 de la Ley de Contrato de Trabajo). Conviene que quede una constancia con fecha.'),
 ('¿Cuándo me tienen que pagar la liquidación final?', 'Dentro de los 4 días hábiles desde que termina la relación laboral, junto con el certificado de trabajo.'),
],
'aguinaldo': [
 ('¿Cuánto es el aguinaldo?', 'Es el 50% de la mejor remuneración mensual del semestre. Si no trabajaste los seis meses completos, cobrás la parte proporcional a los días trabajados.'),
 ('¿Cuándo se paga el aguinaldo?', 'La primera cuota vence el 30 de junio y la segunda el 18 de diciembre. El empleador tiene hasta 4 días hábiles más para pagarlo.'),
 ('¿El aguinaldo tiene descuentos?', 'Sí, los mismos aportes que el sueldo: 11% de jubilación, 3% de PAMI y 3% de obra social. También puede tener retención de Ganancias.'),
 ('¿Qué conceptos entran en el cálculo?', 'Todos los conceptos remunerativos: básico, antigüedad, presentismo, horas extra y adicionales. Las sumas no remunerativas no entran, salvo que el convenio diga otra cosa.'),
 ('¿Cómo se calcula el aguinaldo proporcional?', 'Se divide la mejor remuneración por 2, se divide por los días del semestre y se multiplica por los días que trabajaste.'),
],
'vacaciones': [
 ('¿Cuántos días de vacaciones me corresponden?', '14 días corridos con menos de 5 años de antigüedad, 21 de 5 a 10 años, 28 de 10 a 20 años y 35 con más de 20. La antigüedad se cuenta al 31 de diciembre.'),
 ('¿Cómo se calcula el pago de las vacaciones?', 'Se divide el sueldo mensual por 25 y se multiplica por los días de vacaciones. Por eso cobrás un poco más que en un mes normal.'),
 ('¿Qué pasa si trabajé poco tiempo en el año?', 'Si trabajaste menos de la mitad de los días hábiles del año, te corresponde un día de vacaciones cada 20 días trabajados.'),
 ('¿Cuándo me las tienen que pagar?', 'Antes de empezar las vacaciones. Las no gozadas se pagan al terminar la relación laboral.'),
],
'horas-extra': [
 ('¿Cuánto se paga una hora extra?', 'Con un recargo del 50% los días hábiles y los sábados hasta las 13, y del 100% los sábados después de las 13, domingos y feriados.'),
 ('¿Cómo se calcula el valor de la hora?', 'Se divide el sueldo mensual por las horas que trabajás en el mes. Con jornada de 48 horas semanales son 200 horas por mes.'),
 ('¿Hay un límite de horas extra?', 'Sí, en general 30 horas por mes y 200 por año, según el Decreto 484/2000. Superarlo puede ser una infracción del empleador.'),
 ('¿Las horas extra tienen descuentos?', 'Sí, son remunerativas: llevan los aportes habituales y se cuentan para el aguinaldo y las vacaciones.'),
],
'sueldo-neto': [
 ('¿Cuánto me descuentan del sueldo bruto?', 'En general 17%: 11% de jubilación, 3% de PAMI y 3% de obra social. Además puede haber cuota sindical y retención de Ganancias.'),
 ('¿Qué es el tope de aportes?', 'Es un sueldo máximo sobre el que se calculan los aportes. ANSES lo actualiza todos los meses; lo que supere el tope no paga jubilación, PAMI ni obra social.'),
 ('¿Desde qué sueldo se paga Ganancias?', 'Depende de tus deducciones (cónyuge, hijos, alquiler, etc.). La calculadora lo estima con las tablas vigentes de ARCA.'),
 ('¿Las sumas no remunerativas tienen descuentos?', 'No pagan jubilación, pero según el convenio pueden pagar obra social o cuota sindical.'),
],
'sueldo-por-convenio': [
 ('¿Cuánto cobra un empleado de comercio?', 'Depende de la categoría y la antigüedad. La calculadora usa la escala vigente del CCT 130/75 y suma antigüedad (1% por año), presentismo y las sumas no remunerativas acordadas.'),
 ('¿Qué es el básico de convenio?', 'Es el sueldo mínimo que fija el convenio colectivo para cada categoría. La empresa puede pagar más, pero no menos.'),
 ('¿Cada cuánto se actualizan las escalas?', 'Cuando el sindicato y las cámaras firman un nuevo acuerdo paritario, en general cada uno a tres meses.'),
 ('¿Qué hago si mi recibo no coincide con la escala?', 'Revisá tu categoría y antigüedad. Si te pagan menos que el básico de convenio, podés reclamar las diferencias.'),
],
'empleada-domestica': [
 ('¿Cuánto se le paga por hora a una empleada doméstica?', 'Depende de la categoría y de si trabaja con o sin retiro. La calculadora usa la escala vigente de la Comisión Nacional de Trabajo en Casas Particulares.'),
 ('¿Tiene aguinaldo y vacaciones?', 'Sí. El personal de casas particulares registrado tiene aguinaldo, vacaciones pagas, licencias e indemnización como cualquier trabajador (Ley 26.844).'),
 ('¿Cómo se paga la antigüedad?', 'Un 1% más del sueldo por cada año trabajado con el mismo empleador.'),
 ('¿Lo que le pago se deduce de Ganancias?', 'Sí. Si pagás Ganancias, podés deducir el sueldo y los aportes de la trabajadora registrada, hasta un tope anual.'),
],
'costo-laboral': [
 ('¿Cuánto le cuesta un empleado al empleador?', 'Además del sueldo, el empleador paga contribuciones a la seguridad social (18% o 20,4%), 6% de obra social, la ART y la parte proporcional del aguinaldo. En total suele ser entre 30% y 40% más que el sueldo bruto.'),
 ('¿Qué es el RIFL?', 'Es el Régimen de Incentivo a la Formalización Laboral de la Ley 27.802: para empleados nuevos que entran al régimen, las contribuciones bajan al 5% durante 48 meses. Vale para altas entre el 1/5/2026 y el 30/4/2027 y el trabajador tiene que cumplir alguna de las condiciones de la ley, por ejemplo, llevar 6 meses sin empleo registrado.'),
 ('¿Qué es la detracción?', 'Es un monto fijo por empleado que se resta de la base sobre la que se calculan las contribuciones, según la Ley 27.541.'),
 ('¿Cuánto cuesta la ART?', 'Cada aseguradora fija un porcentaje del sueldo más una suma fija según la actividad y el riesgo. Suele estar entre 2% y 5%.'),
],
'ganancias-cuarta-categoria': [
 ('¿Desde qué sueldo se paga Ganancias en 2026?', 'Depende de tus cargas de familia y deducciones. La calculadora usa las deducciones y la escala vigentes de ARCA para estimar el impuesto anual y la retención mensual.'),
 ('¿Qué deducciones puedo cargar para pagar menos?', 'Alquiler de tu vivienda, servicio doméstico, prepaga, honorarios médicos, gastos educativos de tus hijos, seguros de vida, intereses hipotecarios y donaciones, entre otras. Cada una tiene su tope.'),
 ('¿Dónde se cargan las deducciones?', 'En el SiRADIG Trabajador, dentro de la web de ARCA con clave fiscal. Tu empleador las toma en cuenta para calcular la retención.'),
 ('¿El aguinaldo paga Ganancias?', 'Sí. El aguinaldo forma parte de la ganancia anual, por eso la calculadora lo incluye.'),
 ('¿Puedo recuperar Ganancias que me retuvieron de más?', 'Sí. Si no cargaste deducciones a tiempo, podés hacerlo hasta el 31 de marzo del año siguiente y el empleador te devuelve la diferencia en la liquidación anual.'),
],
'monotributo': [
 ('¿Cómo sé qué categoría de monotributo me corresponde?', 'Se toma la más alta que te marque cualquiera de los parámetros: ingresos de los últimos 12 meses, superficie del local, energía consumida, alquileres y, si vendés, el precio unitario máximo.'),
 ('¿Cuándo hay que recategorizarse?', 'Dos veces por año, en enero y en julio, con los ingresos de los últimos 12 meses.'),
 ('¿Qué incluye la cuota del monotributo?', 'El impuesto integrado, el aporte jubilatorio (SIPA) y la obra social. Si trabajás en relación de dependencia o sos jubilado, puede que no pagues los aportes.'),
 ('¿Qué pasa si supero la categoría K?', 'Quedás excluido del monotributo y tenés que pasar al régimen general como Responsable Inscripto.'),
 ('¿El monotributo incluye Ingresos Brutos?', 'Depende de la provincia. En Buenos Aires existe el Monotributo Unificado, que suma una cuota fija de Ingresos Brutos.'),
],
'iva': [
 ('¿Cuál es la alícuota general del IVA?', '21%. También existen la reducida del 10,5% (por ejemplo, algunos alimentos y la construcción de viviendas) y la del 27% para algunos servicios a empresas como luz, gas y teléfono.'),
 ('¿Cómo le saco el IVA a un precio?', 'Dividí el precio por 1,21 (con IVA del 21%). Por ejemplo, $12.100 / 1,21 = $10.000 de neto.'),
 ('¿Cómo le sumo el IVA a un precio?', 'Multiplicá el neto por 1,21. Por ejemplo, $10.000 × 1,21 = $12.100.'),
 ('¿Los monotributistas cobran IVA?', 'No. Emiten factura C sin IVA discriminado.'),
],
'ingresos-brutos-arba': [
 ('¿Cuánto pago de Ingresos Brutos si soy monotributista en Buenos Aires?', 'Una cuota fija mensual según tu categoría y si vendés o das servicios, que se paga junto con el monotributo (Monotributo Unificado).'),
 ('¿Qué alícuota de Ingresos Brutos me corresponde?', 'Depende de tu código de actividad y de lo que facturaste el año anterior: la Ley Impositiva fija alícuotas más bajas para quienes facturan menos.'),
 ('¿Puedo restar las retenciones y percepciones?', 'Sí. Lo que te retuvieron bancos y clientes se descuenta del impuesto del mes. Si sobra, queda saldo a favor.'),
 ('¿Cuándo se actualizan las cuotas del régimen simplificado?', 'ARBA las actualiza junto con el monotributo, en febrero y en agosto.'),
],
'bienes-personales': [
 ('¿Desde qué monto se paga Bienes Personales en 2026?', 'Cuando tus bienes gravados al 31 de diciembre superan el mínimo no imponible que publica ARCA. La casa donde vivís está exenta hasta un monto alto.'),
 ('¿Qué bienes no se cuentan?', 'Los depósitos en bancos argentinos (caja de ahorro y plazo fijo), los bonos del Estado y algunos fondos comunes están exentos.'),
 ('¿Cuáles son las alícuotas?', 'Para el período 2026 la escala tiene dos tramos: 0,50% y 0,75% sobre lo que excede el mínimo no imponible.'),
 ('¿Cuándo se presenta la declaración jurada?', 'A mitad del año siguiente, en general en junio, según el calendario de vencimientos de ARCA.'),
 ('¿Qué pasa si adherí al REIBP?', 'Quienes adhirieron al Régimen Especial de Ingreso de Bienes Personales ya pagaron por adelantado los períodos 2023 a 2027.'),
],
'monotributo-o-responsable-inscripto': [
 ('¿Cuándo conviene pasarse a Responsable Inscripto?', 'Cuando superás los topes del monotributo, cuando le vendés sobre todo a empresas que necesitan factura A, o cuando tenés muchas compras con IVA que podrías descontar.'),
 ('¿Qué impuestos paga un Responsable Inscripto?', 'IVA sobre la diferencia entre ventas y compras, Ganancias sobre la ganancia del año, aportes de autónomo e Ingresos Brutos.'),
 ('¿Puedo volver al monotributo?', 'Sí, pero en general tenés que esperar tres años desde que dejaste el monotributo por renuncia.'),
 ('¿El IVA es un costo para mí?', 'Si le vendés a consumidores finales, sí, porque sale de tu precio. Si le vendés a empresas, el IVA lo pagan ellas y lo descuentan.'),
],
'autonomos': [
 ('¿Qué categoría de autónomo me corresponde?', 'Profesionales, oficios y comerciantes van a las categorías I o II, y directores y socios de sociedades a las III, IV o V, según sus ingresos.'),
 ('¿Cada cuánto cambian los aportes de autónomos?', 'Todos los meses, desde el día 15, por la movilidad jubilatoria.'),
 ('¿Los autónomos tienen obra social?', 'No está incluida en el aporte: hay que contratarla aparte.'),
 ('¿Qué pasa si no pago los aportes de autónomos?', 'Se generan deuda e intereses, y esos meses no cuentan para la jubilación.'),
],
'impuesto-de-sellos-arba': [
 ('¿Cuánto se paga de sellos por un contrato de alquiler en Buenos Aires?', 'En general 1,2% sobre el total de los alquileres del contrato. Para vivienda única familiar es 0,5%, y está exento si la valuación fiscal es baja.'),
 ('¿Quién paga el impuesto de sellos?', 'Las partes del contrato, en general por mitades, salvo que acuerden otra cosa. Ambas responden ante ARBA.'),
 ('¿Cuánto se paga por la compraventa de un auto usado?', '3% entre particulares y 1% si lo vende una agencia o concesionaria habitualista con factura.'),
 ('¿En qué plazo hay que pagarlo?', 'Dentro de los 15 días hábiles desde la firma del contrato.'),
],
'impuesto-al-cheque': [
 ('¿Cuánto es el impuesto al cheque?', '0,6% sobre lo que entra y 0,6% sobre lo que sale de una cuenta corriente o de pago.'),
 ('¿Se puede descontar de Ganancias?', 'Sí. En general el 33% de lo pagado se toma como pago a cuenta de Ganancias; las micro y pequeñas empresas pueden tomar el 100%.'),
 ('¿Las cajas de ahorro pagan el impuesto?', 'Las cuentas sueldo y de jubilados están exentas por los sueldos y haberes que reciben.'),
 ('¿Los monotributistas lo pueden recuperar?', 'No, porque no pagan Ganancias. Para ellos es un costo.'),
],
'prestamos-personales': [
 ('¿Qué banco da el préstamo personal más barato?', 'La calculadora ordena todos los bancos por su costo financiero total (CFT), con las tasas que informan al BCRA y se actualizan todos los días.'),
 ('¿Qué es el CFT?', 'El costo financiero total: incluye la tasa de interés, el IVA, seguros y comisiones. Es el número correcto para comparar préstamos.'),
 ('¿Cómo se calcula la cuota de un préstamo?', 'Con el sistema francés: una cuota fija que incluye interés y capital. Al principio pagás más interés y al final más capital.'),
 ('¿Conviene sacar un préstamo con la inflación actual?', 'Depende de cómo se comparen la tasa del préstamo y la inflación esperada, y de para qué lo uses. Si la tasa es mayor que la inflación, el préstamo se encarece en términos reales.'),
],
'prestamos-prendarios': [
 ('¿Qué es un préstamo prendario?', 'Un préstamo para comprar un auto en el que el vehículo queda como garantía (prenda) hasta que terminás de pagarlo.'),
 ('¿Conviene en pesos o en UVA?', 'En UVA la cuota inicial es más baja, pero se ajusta por inflación. En pesos la cuota es fija y más alta al principio.'),
 ('¿Cuánto financian los bancos?', 'En general entre el 50% y el 80% del valor del vehículo, según el banco, la antigüedad del auto y tus ingresos.'),
],
'credito-hipotecario-uva': [
 ('¿Cómo funciona un crédito hipotecario UVA?', 'La deuda se expresa en UVA, que se ajusta por inflación. La cuota en pesos sube con la inflación, pero la tasa de interés es baja.'),
 ('¿Cuánto ingreso necesito?', 'En general los bancos piden que la cuota no supere el 25% o 30% de los ingresos del grupo familiar.'),
 ('¿Qué pasa si los sueldos suben menos que la inflación?', 'La cuota pesa más sobre tus ingresos. Por eso conviene dejar un margen y revisar las opciones de extender el plazo que ofrece cada banco.'),
],
'plazo-fijo': [
 ('¿Qué banco paga más por un plazo fijo hoy?', 'La calculadora muestra las tasas que cada banco informa al BCRA, actualizadas todos los días, ordenadas de mayor a menor.'),
 ('¿Qué diferencia hay entre TNA y TEA?', 'La TNA es la tasa nominal anual. La TEA es lo que ganarías en un año si renovaras el plazo fijo cada 30 días con los intereses: siempre es un poco mayor.'),
 ('¿El plazo fijo tiene seguro?', 'Sí, los depósitos en bancos están cubiertos por el Seguro de Garantía de los Depósitos hasta un monto por persona.'),
 ('¿Los intereses del plazo fijo pagan impuestos?', 'Los intereses de plazos fijos en pesos de personas humanas están exentos de Ganancias, y el depósito está exento de Bienes Personales.'),
],
'fondos-comunes-de-inversion': [
 ('¿Qué es un fondo money market?', 'Un fondo que invierte en plazos fijos y cauciones de muy corto plazo. Se puede rescatar en el momento y rinde algo parecido a un plazo fijo.'),
 ('¿Los fondos comunes son seguros?', 'Están regulados por la CNV, pero no tienen garantía de rendimiento ni el seguro de depósitos de los plazos fijos.'),
 ('¿Cómo se calcula el rendimiento?', 'Por la suba del valor de la cuotaparte entre dos fechas, llevada a una tasa anual para compararla con un plazo fijo.'),
 ('¿Qué fondos usan las billeteras virtuales?', 'Muchas billeteras invierten el saldo en fondos money market. Por eso su rendimiento es parecido al de esos fondos.'),
],
'plazo-fijo-uva': [
 ('¿Cómo funciona el plazo fijo UVA?', 'Tu plata se ajusta por la UVA, que sigue a la inflación, y además cobrás una tasa fija pequeña. El plazo mínimo es de 90 días.'),
 ('¿Conviene más que el plazo fijo tradicional?', 'Conviene si la inflación de los próximos meses es mayor que la tasa del plazo fijo tradicional. La calculadora te muestra esa inflación de equilibrio.'),
 ('¿Qué es el UVA precancelable?', 'Una versión que te deja retirar la plata desde el día 30, pero si lo hacés cobrás una tasa fija y perdés el ajuste por inflación.'),
],
'donde-invertir-pesos': [
 ('¿Dónde conviene poner los pesos hoy?', 'Depende del plazo y del riesgo que quieras tomar. La calculadora compara plazo fijo, plazo fijo UVA, fondos money market y billeteras con las tasas de hoy.'),
 ('¿Cómo sé si le gano a la inflación?', 'Comparando lo que ganás con la inflación esperada en el mismo plazo. La calculadora te dice cuánto tendría que crecer tu plata para no perder.'),
 ('¿Es mejor una billetera o un plazo fijo?', 'La billetera te deja usar la plata cuando quieras; el plazo fijo suele pagar algo más, pero la inmoviliza al menos 30 días.'),
 ('¿Cuánto paga Mercado Pago, Ualá, Naranja X o Personal Pay?', 'Mercado Pago y Personal Pay invierten el saldo en un fondo money market, así que su tasa cambia todos los días. Ualá y Naranja X pagan una tasa fija que deciden ellas, con un tope de monto. La calculadora muestra la tasa de hoy de cada una.'),
],
'compra-de-dolares': [
 ('¿Se puede comprar dólar oficial sin límite?', 'Sí. Desde abril de 2025 las personas pueden comprar dólares en el banco sin cepo y sin la percepción del 30%.'),
 ('¿Qué es el dólar MEP?', 'El que se obtiene comprando un bono en pesos y vendiéndolo en dólares. Es legal, no tiene impuestos y se hace desde el home banking o un broker.'),
 ('¿Por qué el dólar tarjeta es más caro?', 'Porque los consumos en el exterior con tarjeta pagan una percepción del 30% a cuenta de Ganancias o Bienes Personales.'),
 ('¿Puedo recuperar el 30% de percepción?', 'Sí. Se descuenta de Ganancias o Bienes Personales, o se pide la devolución a ARCA al año siguiente si no pagás esos impuestos.'),
],
'interes-compuesto': [
 ('¿Qué es el interés compuesto?', 'Ganar intereses sobre los intereses: lo que ganás cada mes se suma al capital y genera más ganancia el mes siguiente.'),
 ('¿Cómo se calcula?', 'Capital × (1 + tasa mensual) elevado a la cantidad de meses. La tasa mensual es la TNA dividida por 12.'),
 ('¿Qué es el valor real?', 'Lo que vale tu ahorro descontando la inflación: muestra si de verdad ganaste poder de compra.'),
],
'actualizacion-alquiler': [
 ('¿Cómo se actualiza el alquiler por IPC?', 'Se encadenan las variaciones mensuales del índice de precios al consumidor (IPC) del INDEC de los meses del período de ajuste.'),
 ('¿Cada cuánto se puede actualizar el alquiler?', 'Lo que hayan pactado las partes en el contrato. Desde el DNU 70/2023 la periodicidad y el índice son de libre acuerdo.'),
 ('¿Qué pasa si el INDEC todavía no publicó un mes?', 'Se usa el último mes publicado. La calculadora toma los meses disponibles y te avisa cuáles usa.'),
],
}
