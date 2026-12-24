# Estudio DMG (sitio de calculadoras)

Sitio de calculadoras laborales, impositivas y financieras 100% argentinas. El dueño es contador, todavía sin matrícula: NO poner en el sitio su nombre, su avatar ni frases como "contador público" o "revisado por un contador". La marca pública es solo "Estudio DMG". No programa: explicarle todo en lenguaje simple y en español rioplatense.

## Objetivo
- Tráfico orgánico desde Google (SEO): una página por calculadora.
- Ingresos: captar clientes para el estudio contable (botón "Consultar mi caso"), anuncios y afiliados.
- Más adelante: panel de visitas y agentes que consulten fuentes oficiales (BCRA, Boletín Oficial, ARCA, ARBA, IGJ, CPCE).

## Estructura
- `index.html`: inicio con el listado de calculadoras en HTML estático (mejor para Google). Al publicar una calculadora nueva, cambiar su `<div class="item">` por un `<a class="item" href="carpeta/">` sin "Próximamente" y sumarla a `sitemap.xml`.
- Cada calculadora vive en su propia carpeta: `nombre-calculadora/index.html`, autocontenida (HTML + CSS + JS en un archivo).
- Hosting: GitHub Pages desde la rama `main`, con dominio propio **https://calculosclaros.com.ar** (archivo `CNAME`; registrado en NIC Argentina a nombre del dueño, DNS en Cloudflare cuenta econtabledmg@gmail.com, registros A a GitHub en modo "DNS only"). La dirección vieja econtabledmg-design.github.io/portal-contable redirige al dominio. Todas las URLs absolutas (sitemap, robots) usan el dominio.

## Reglas para cada calculadora
- Normativa argentina vigente, con la ley o norma citada en la página. Verificar en fuentes oficiales antes de escribir reglas.
- `<title>` y `<meta name="description">` pensados para búsquedas reales ("calculadora de ... 2026").
- Aviso de resultado orientativo, botón "Consultar mi caso" y espacio publicitario marcado.
- Montos en formato es-AR. Que funcione bien en celular.
- Nada de generar calculadoras en masa sin revisión: calidad antes que cantidad.

## Criterios confirmados por el contador
- Indemnización (Ley 27.802): base = mejor sueldo mensual normal y habitual (sin SAC, vacaciones ni premios no mensuales); tope 3 × promedio CCT con piso del 67% (el piso está en el art. 245 LCT según la Ley 27.802, ya no es solo jurisprudencia); mínimo un sueldo; sin indemnización ni preaviso en los primeros 6 meses; preaviso 1 mes (hasta 5 años inclusive) o 2 meses; integración del mes de despido; SAC sobre preaviso, integración y vacaciones como opción activada por defecto.
- Aguinaldo: 50% de la mejor remuneración mensual del semestre; proporcional por días trabajados en el semestre; neto estimado con 17% de aportes (sin Ganancias); vence 30/6 y 18/12 con 4 días hábiles de plazo.
- Vacaciones: escala art. 150 (14/21/28/35 días, antigüedad al 31/12); valor día = sueldo/25 (art. 155, sin cambios por Ley 27.802); si trabajó menos de la mitad de los días hábiles del año, 1 día cada 20 trabajados (días hábiles aproximados, sin feriados).
- Renuncia: se presenta por telegrama gratuito o ante la autoridad administrativa del trabajo (art. 240 LCT, Ley 27.802). Liquidación final = días trabajados + SAC proporcional + vacaciones no gozadas (+SAC opcional); sin indemnización; preaviso del trabajador 15 días, solo como aviso (no se descuenta).
- Horas extra: valor hora = sueldo ÷ (jornada semanal × 200/48); 50% lunes a sábado hasta las 13, 100% resto; aviso si supera 30 h/mes. La Ley 27.802 (banco de horas) no cambió los recargos.
- IVA: alícuotas 21, 10,5, 27, 5 y 2,5%. Interés compuesto: TNA/12 capitalizada mensual, aporte mensual, inflación opcional para valor real.
- Ganancias cuarta categoría: a pedido del contador, NO calcula las deducciones generales (art. 85) ni muestra sus topes: solo lista sus nombres ("Te decimos cuánto podés deducir en tu caso"), para que pidan la consulta. Sin selector de convenio: solo sueldo bruto (22/12/2026).
- Ganancias, cartel bajo el resultado (confirmado por el dueño el 22/12/2026): muestra solo el nivel, sin montos de ahorro. Corte con honorario de referencia `HON` = $50.000 por mes (en tools/pages_imp.py): impuesto anual < 12 × HON = Retención baja (ofrece monotributo y asesoría financiera, botón "Contanos qué necesitás"); < 36 × HON = Retención moderada (botón "Cargamos tus deducciones por vos"); si no, Retención alta (botón "Consultanos para pagar menos"). Debajo, aviso de Bienes Personales sin montos. Todos los botones abren el mail de consulta (#cta).
- Ganancias cuarta categoría (cálculo): estimación anual con las tablas de liquidación anual 2026 de ARCA (deducciones art. 30 y escala art. 94); aportes 17% sin tope; SAC opcional (13 sueldos); deducción especial empleados (art. 30 inc. c ap. 2); hijos al 100% o 50%; retención mensual = impuesto anual ÷ 12.
- Monotributo: categoría = la más alta que marque cualquier parámetro (ingresos, superficie, energía, alquileres y precio unitario solo en ventas); cuota = impuesto integrado + SIPA + obra social (estos dos se pueden destildar); si supera K, excluido.
- Actualización de alquiler: encadena las variaciones mensuales del IPC nacional nivel general (INDEC) de los meses elegidos; por defecto, los últimos N meses publicados según la periodicidad.
- Ingresos Brutos ARBA: monotributista = cuota fija del régimen simplificado por categoría y actividad (art. 227 duodecies CF, se actualiza en febrero y agosto); régimen general = facturación del mes × alícuota de la actividad (Ley 15.558) según el tramo por ingresos del año anterior (7 tramos, general si supera $1.834.326.000), menos retenciones y percepciones. Datos en `iibb_arba` de `data/impuestos.json` (12 actividades comunes).
- Buscador de alícuotas de Ingresos Brutos (`/alicuotas-ingresos-brutos/`, `tools/pages_iibb.py`, publicado el 23/12/2026 con el sí del dueño): datos en `data/iibb-alicuotas.json`. PBA: 522 actividades del art. 20 de la Ley 15.558 (código de 4 o 6 dígitos, alícuota general + tramos a–g por ingresos del año anterior), cruzadas con el buscador NAIIB-18 de ARBA; 2027 con las mismas alícuotas y los tramos nuevos informados por la prensa (la Ley Impositiva 2027 se sancionó el 18/12/2026 y faltaba publicarla: confirmar `t2027` cuando salga). CABA: encuadre por rubro (Ley 6927, montos de la Ley 6948 desde el 1/6/2026; 2027 = Ley 7020) más incisos del art. 19; las actividades dudosas dicen "a consultar" (no se pudieron leer las planillas de códigos NAES). Aviso de posible exención de profesionales universitarios en CABA (Código Fiscal art. 298). Criterio: orienta e invita a consultar. Más adelante: evaluar sumar otras provincias según visitas.
- Calculadoras de `tools/pages_new.py` (dic. 2026), con datos en `data/impuestos.json`:
  - Sueldo neto: aportes 11+3+3 hasta el tope `seguridad_social.base_max` (Res. ANSES mensual), cuota sindical opcional, Ganancias estimada (anual ÷ 12 con SAC).
  - Costo laboral: contribuciones 18% pyme / 20,4% grandes (Ley 27.541 art. 19) sobre base SIN tope máximo (solo base mínima; guía G18 de bases imponibles del LSD de ARCA, confirmado por el dueño el 22/12/2026) y menos detracción $7.003,68, o 5% RIFL (Ley 27.802); obra social 6%; ART editable; SAC 1/12. FAL (desde devengado dic. 2026, 2,5% pyme / 1% resto): en el régimen general no suma costo (se resta de contribuciones); con RIFL no hay esa resta y se suma sobre la base SIPA sin detracción (Ley 27.802 arts. 60 y 76, Dto. 408/2026 art. 24, RG ARCA 5907/2026 arts. 8 y 15; un estudio, Brons & Salas, interpreta que con RIFL no se paga, pero ninguna norma lo dice). RIFL: solo altas entre 1/5/2026 y 30/4/2027 (Ley 27.802 arts. 156 a 160).
  - Empleada doméstica: escala `casas_particulares` (CNTCP), por hora (×52/12 semanas) o mensual, antigüedad 1%/año, zona 31%.
  - Sueldo por convenio: usa `assets/convenios.js` (solo convenios con escala cargada).
  - Bienes Personales: MNI, casa-habitación y escala 0,5%/0,75% del período 2026 (`bienes_personales`); exentos depósitos y bonos; REIBP no paga. Gancho: la valuación de bienes.
  - Monotributo o RI: comparación anual aproximada (IVA 21% neto de compras con factura A, costo solo si vende a consumidor final; Ganancias con GNI + especial autónomo; autónomos cat. II; obra social del RI = la del monotributo, con casilla para sacarla (confirmado 22/12/2026); sin IIBB).
  - Autónomos: categorías I–V y prima (`autonomos`, ARCA mensual desde el día 15). Por defecto II (servicios/comercio) o V (directores), confirmado por el dueño el 22/12/2026: las tablas de ingresos de la categorización (II desde $20.001, V desde $30.001 anuales) nunca se actualizaron.
  - Sellos ARBA: alícuotas Ley 15.558 art. 39 (`sellos_arba`): alquiler 1,2%, vivienda única 0,5% o exenta si valuación ≤ $1.731.600 (art. 39 inc. 9 c y d), temporario turístico 2%, boleto 1,2%, escritura 2%, escritura de vivienda única exenta si la valuación fiscal sin coeficiente ≤ $1.154.400 (art. 43, art. 297 CF), auto usado 3% (1% por agencia), otros 1,2%. Los montos de exención están en `exento_vf` de cada operación (confirmado por el dueño el 22/12/2026).
  - Impuesto al cheque: 0,6% + 0,6% (Ley 25.413); cómputo en Ganancias 33% general, 100% micro/pequeña, 60% mediana tramo 1 industrial.
- `data/impuestos.json` lo mantiene el agente impositivo (tarea programada de Claude, miércoles 7:42, no GitHub Actions): revisa los 10 bloques (ganancias, monotributo, alquileres/IPC, iibb_arba, seguridad_social, autonomos, casas_particulares, bienes_personales, sellos_arba, cheque), cada uno con norma, vigencia y enlace a la fuente. Las páginas lo leen con fetch. El código está en `tools/pages_imp.py`. Incluye `iibb_arba`.
- `tools/build.py` tiene la plantilla común de las calculadoras y `tools/pages.py` sus contenidos. Las calculadoras sin sueldo (IVA, interés compuesto) usan `conv=''` para no mostrar el selector de convenio. Para regenerar: `python3 tools/pages.py` desde la raíz del repo. La de indemnización es anterior y está escrita a mano.

## Convenios colectivos
- `assets/convenios.js`: escalas y adicionales de cada convenio (Comercio 130/75, UOM 260/75, SATSAID-ATVC 223/75, telefónicos FOETRA: Telecom móvil, Telefónica móvil, Telecom NOC y Claro, Sanidad 122/75, UOCRA 76/75, Gastronómicos 389/04). Es el único archivo a actualizar cuando cambian las paritarias: cambiar `mes`, `fuente` y los básicos de `cats`.
- `assets/convenio-ui.js`: selector que se muestra arriba de cada calculadora (`<div id="conv">` + `initConvenio({...})`). Calcula básico + antigüedad + presentismo y carga el sueldo; en indemnización también carga el promedio del convenio para el tope (estimado como promedio de los básicos).
- Cada convenio tiene una lista `verificar` con puntos que el contador todavía no confirmó; se muestran en pantalla como "A confirmar". Al confirmarlos, borrarlos de la lista.
- Próximas escalas ya acordadas (dic. 2026): UOCRA +1,8% en enero y en febrero 2027; Sanidad tiene escala de enero en la misma acta; Comercio suma $20.000 al básico y baja $20.000 el no remunerativo cada mes hasta mayo 2027. UOM (planilla firmada que aportó el dueño, RE-2026-79536710): +2% en enero, +3,5% en marzo y +4% en abril 2027. SATSAID: 3,7% de diciembre aprobado (confirmado por el dueño el 21/12/2026), no remunerativo hasta el 31/1/2027; asignación estimada = 3,7% × (80% de básico + presentismo, más el viático), la fórmula que reproduce al centavo las actas de abril y octubre 2026; reemplazarla por la grilla oficial cuando salga.
- Gastronómicos (dic. 2026): básicos desde el 1/10/2026 = septiembre + 8,03% (acta 24/7/2026), cargados como clase × función. El acta del 16/12/2026 fija básicos nuevos desde el 1/1/2027 y el 1/4/2027 y gratificaciones no remunerativas de oct. 2026 a mar. 2027 (solo se vio la clase D en una nota de ignacioonline.com.ar; cargar la grilla completa cuando aparezca). Nada homologado.
- Telecom móvil y NOC (dic. 2026): cargados como estimado = octubre + 3,6% (acuerdo CONSITEL, se incorpora desde diciembre). Reemplazar por la planilla de FOETRA cuando la publique. Telefónica móvil y Claro siguen con octubre y tienen pendiente el mismo 3,6%.
- Convenios por hora (`porHora`): `horas` son las mensuales por defecto (UOCRA 176 con 20% de asistencia sobre el básico, UOM operarios 200, confirmado por el contador) y el usuario las edita en pantalla. UOM operarios (`uom-hora`): antigüedad 1% del valor hora por año (art. 27 CCT 260/75). Al actualizar la UOM, cambiar los dos bloques: `uom` y `uom-hora`.
- UOCRA: régimen de Fondo de Cese Laboral (Ley 22.250, sigue vigente: la Ley 27.802 no la deroga y la excluye del FAL en su art. 58), la indemnización del art. 245 no aplica; se muestra un aviso.
- Criterios confirmados por el dueño el 22/12/2026: UOM mensualizados antigüedad 1% del básico por año; SATSAID viático general remunerativo (`rem: true`, entra en aguinaldo e indemnización).

## Agente de datos (automático, sin Claude)
- `.github/workflows/datos.yml` corre todos los días 8:17 (hora Argentina) en GitHub Actions y ejecuta `tools/actualizar_datos.py`.
- Baja de la API oficial del BCRA: Régimen de Transparencia (préstamos personales, hipotecarios, prendarios y plazos fijos de cada banco) y Estadísticas Monetarias v4.0 (UVA, CER, ICL). Guarda en `data/*.json` y el estado de cada fuente en `data/estado.json`. Si una fuente falla, deja el archivo anterior.
- FCI: `tools/fci.py` (mismo workflow) baja de ArgentinaDatos (cuotapartes CAFCI) los fondos money market y renta fija en pesos con patrimonio > $1.000 M, guarda una foto diaria en `data/fci-historia.json` (45 días) y calcula TNA/TEA contra la foto de hace ~30 días (mientras no hay historia, contra el día anterior). Sale en `data/fci.json`; la calculadora `fondos-comunes-de-inversion` lo compara con el mejor plazo fijo.
- Plazos fijos UVA: `actualizar_datos.py` también guarda `data/plazos-fijos-uva.json` (mejor tasa fija por banco y modalidad tradicional/precancelable, sin Procrear). `fci.py` agrega a `fci.json` las billeteras con tasa en pesos de ArgentinaDatos (`billeteras`) y las 4 más usadas (`billeteras_conocidas`): Personal Pay y Mercado Pago con la TNA de su fondo en CAFCI (Delta Pesos Clase X y Mercado Fondo Clase A, `BILLETERAS_FCI`; la clase coincide con la TNA que publican los rankings), y Ualá y Naranja X con la tasa fija de `data/billeteras-tasas.json`, que se edita a mano cuando la billetera la cambia (tasa, tope, mínimo, condición, `hasta`, `revisado`). Cada día fci.py entra al sitio de Ualá y de Naranja X y, si ya no encuentra el texto de `control` (ej. "20% TNA"), marca `revisar` y la página dice "La tasa puede haber cambiado"; lo mismo cuando pasa la fecha `hasta`. El comparador además deja cargar la tasa propia.
- `tools/pages_fin2.py`: plazo-fijo-uva (UVA × inflación mensual esperada, por defecto la última del INDEC de mercado.json, + tasa fija; compara con el mejor plazo fijo y muestra la inflación de equilibrio), compra-de-dolares (cotizaciones de mercado.json; oficial y MEP sin percepción, tarjeta = oficial + 30% RG 5617/2024; botón para recuperar percepciones) y donde-invertir-pesos (comparador de PF, PF UVA ≥90 días, mejor FCI money market, billeteras, tasa propia y dejarla quieta, contra la inflación).
- Calculadoras que usan esos datos: prestamos-personales, prestamos-prendarios, credito-hipotecario-uva, plazo-fijo (con `assets/financiero.js`). Si no hay datos, permiten cargar una tasa propia.
- Ganancias, monotributo, alquileres e Ingresos Brutos ARBA usan datos del agente impositivo.

## Contacto y servicios
- Botón "Consultar mi caso" (plantilla e indemnización): abre un mail a econtabledmg@gmail.com con el cálculo y registra un evento `consulta/<calculadora>` en GoatCounter.
- El inicio tiene la sección `#servicios`: Ganancias y Bienes Personales, Monotributo, Asesoría financiera.

## SEO y páginas institucionales
- `tools/faqs.py`: 3 a 5 preguntas frecuentes por calculadora (respuestas ciertas, sin montos que cambien seguido). `tools/seo.py` las inserta al final de `tools/pages.py` como sección visible + JSON-LD FAQPage, también en las páginas a mano (marcadores `<!--faq-->` y `<!--pie-->`, idempotente). Calculadora nueva = sumarle sus preguntas en faqs.py.
- `tools/seo.py` genera `/sobre-nosotros/`, `/contacto/`, `/privacidad/` y `/terminos/` (requisito de AdSense; privacidad menciona GoatCounter sin cookies, AdSense, afiliados y Ley 25.326; términos: resultados orientativos, fuentes, responsabilidad, publicidad, ley argentina, sin datos del dueño) y los enlaces del pie en todas las páginas.
- Agente de temporada (tarea programada mensual de Claude, día 1): refuerza títulos, descripciones y preguntas de las calculadoras cuya temporada se acerca (aguinaldo jun/dic, monotributo ene/jul, Ganancias y Bienes Personales mar–jun, vacaciones oct–dic, etc.).

## Publicidad
- AdSense: cuenta del dueño, editor pub-3126743660018702. `ads.txt` en la raíz (no borrar) y el script de AdSense en el <head> de todas las páginas públicas (lo inserta tools/seo.py con marcadores `<!--ads-->`; no va en dashboard). Los anuncios todavía no están activos: cuando Google apruebe el sitio, reemplazar los bloques "Espacio publicitario" por el código de AdSense.

## Marca
- Nombre público: Estudio DMG. Sin datos personales del dueño (ni nombre, ni avatar, ni matrícula).
- Colores: azul #1A4BA8, azul noche #0B2545, naranja #FF6B1A, dorado #B59A76, blanco.
- Logo: "DMG" en Playfair Display + "ESTUDIO" en Montserrat 600 + "cálculos claros" en Great Vibes. Texto convertido a trazos.
- `assets/logo-oscuro.svg` (el del sitio), `assets/logo-claro.svg`, `assets/logo-azul.svg`, `assets/isotipo.svg` (favicon y tarjeta de contacto), `assets/isotipo-noche.svg`.

## Panel y visitas
- `dashboard/` es el panel privado (noindex, fuera del menú y del sitemap): calculadoras publicadas, visitas, origen, páginas más vistas, ingresos estimados y estado de los agentes. Lee `data/sitio.json`, `data/visitas.json` y `data/estado.json`.
- Calculadora de honorarios (solo en el panel, no en la web pública): `data/honorarios.json` con las tareas y módulos de la Res. CD 3331 del CPCE Provincia de Buenos Aires (PDF que aportó el dueño) y el valor del módulo vigente (`modulo`, `vigencia`, de https://www.cpba.com.ar/historia/item/772-valores-actuales). Honorario = módulos × valor del módulo; sueldos con base mínima por rango; el recargo propio del dueño se guarda solo en su navegador (localStorage). El valor del módulo lo actualiza el agente impositivo.
- Actualización del panel: `.github/workflows/panel.yml` corre `tools/sitio_y_visitas.py --visitas` cada hora (minuto 41) y el agente de cotizaciones también lo corre. GitHub corre las tareas programadas cuando tiene lugar, a veces con horas de atraso, por eso se lanzan varias. El panel muestra la hora de Argentina y "hace cuánto", y relee los datos cada 5 minutos sin recargar. Las visitas por día salen de `stats/total`; si GoatCounter responde 404, se arman sumando el detalle diario de `stats/hits` (sin eventos).
- Visitas: GoatCounter, cuenta `estudiodmg` (https://estudiodmg.goatcounter.com). El script de conteo está en todas las páginas públicas (plantilla y páginas a mano). `tools/sitio_y_visitas.py` lee la API de GoatCounter con el secreto de GitHub `GOATCOUNTER_TOKEN` (permiso "Read statistics").

## Diseño y barra de cotizaciones
- Tema claro: fondo #F4F6FA, tarjetas blancas, encabezado y pie azul noche, acento azul #1A4BA8 y naranja #FF6B1A. Menú: Inicio · Laborales · Impuestos · Finanzas (anclas del inicio, `CAT` en tools/build.py marca la sección activa).
- Inicio con buscador "¿Qué querés calcular?" que filtra las tarjetas.
- `assets/ticker.js`: barra que se desplaza debajo del encabezado con dólares, monedas, inflación, riesgo país y UVA. Lee `data/mercado.json`, que genera `tools/mercado.py` (DolarAPI, BCRA Estadísticas Cambiarias, ArgentinaDatos) vía `.github/workflows/mercado.yml` cada 30 min en horario de mercado.

## Instagram
- Cuenta de Instagram del estudio: @estudio_dmg, nombre visible "Estudio DMG" (antes contador.dmg), conectada a Buffer (cuenta econtabledmg@gmail.com, plan gratis: 3 canales, 10 programados). En el mismo Buffer está @edumatch.lp, que es de otro proyecto del dueño: el agente usa solo el canal llamado estudio_dmg (buscarlo por nombre, el ID cambia si se reconecta) y nunca toca los posteos de otros canales.
- `tools/instagram.py` genera placas 1080×1350 con la marca desde `ig/cola.json` (tipos dato, tip, vencimiento); las imágenes quedan en `/ig/` del sitio y Buffer las toma por URL.
- Agente de Instagram (tarea programada de Claude, domingos y miércoles 19:13): prepara 2 posteos con datos de `data/*.json` y los programa directamente en Buffer (autorizado por el dueño el 20/12/2026); le avisa al celular qué programó y él puede frenarlos desde Buffer. Si algo falla o el dato no está confirmado, quedan como borrador.

## Tareas programadas de Claude (agentes)
Viven en el Project "Estudio DMG" de Claude (migradas el 21/12/2026; cada corrida abre un hilo nuevo en el proyecto y usa los conectores y el modelo del proyecto). IDs para encontrarlas con list_triggers:
- Revisión semanal: `trig_015ixjWR582Cn7WXBSP1DgRE` (lunes 8:56).
- Agente impositivo: `trig_01PVL4xMV7K3TuywPUfh93QB` (miércoles 7:42, incluye el módulo del CPCE).
- Agente de temporada SEO: `trig_01TNbL31BbCuhSKsBznfWrTz` (día 1 de cada mes, 10:23).
- Agente de Instagram: `trig_01CAujELR8JTtXurxZtRLn4K` (domingos y miércoles 19:13, usa el conector Buffer; programa directo en @estudio_dmg, autorizado por el dueño el 20/12/2026).
Las viejas, creadas desde un chat suelto, quedaron desactivadas sin borrar: `trig_01PRhBpHbxsPDa35Y7XHhQwP`, `trig_01SZBGdsejY76LGrzPme2HQt`, `trig_018Fd2KDTHG2cw8M2UTkmjkN`, `trig_01Xtm3NcCS5BiD59WndTnoBM`.
Criterios del "punto 2" (sellos vivienda única, autónomos por defecto, obra social en monotributo vs RI, tope de contribuciones en costo laboral, `verificar` de UOM, SATSAID y UOCRA) confirmados por el dueño el 22/12/2026. En `verificar` quedan solo datos que esperan a terceros (planillas sindicales, homologaciones).
