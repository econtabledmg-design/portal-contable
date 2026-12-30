"""SEO y páginas institucionales.
- inject_all(): agrega a cada calculadora la sección "Preguntas frecuentes" (visible + JSON-LD FAQPage, desde tools/faqs.py)
  y los enlaces del pie (servicios, sobre nosotros, contacto, privacidad, términos). Es idempotente: reemplaza lo que haya entre
  los marcadores <!--faq--> y <!--pie-->, así sirve también para las páginas escritas a mano (indemnizacion, index).
- legales(): genera /sobre-nosotros/, /contacto/, /privacidad/ y /terminos/ (las pide Google AdSense).
Se ejecuta al final de tools/pages.py."""
import json, os, re, html
from faqs import FAQS
import ejemplos

SITE = 'https://calculosclaros.com.ar/'
MAIL = 'econtabledmg@gmail.com'
ADS = '<!--ads--><script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-3126743660018702" crossorigin="anonymous"></script><!--/ads-->'
GC = '<script data-goatcounter="https://estudiodmg.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'

CSS_FAQ = ('<style>.faq{border-top:1px solid var(--line);padding:30px 0 34px}.faq h2{font-weight:300;font-size:clamp(24px,4vw,34px);margin:0 0 14px}'
           '.faq details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:0 16px;margin:0 0 10px}'
           '.faq summary{cursor:pointer;font-weight:600;padding:14px 0;list-style:none}.faq summary::-webkit-details-marker{display:none}'
           '.faq summary::after{content:"+";float:right;color:var(--sky);font-weight:400}.faq details[open] summary::after{content:"−"}'
           '.faq p{margin:0 0 14px;color:var(--mute);font-size:15px;line-height:1.55}'
           '.pie{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px}.pie a{color:inherit;text-decoration:underline}</style>')


def faq_block(slug):
    items = FAQS.get(slug)
    if not items:
        return ''
    vis = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in items)
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage',
          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}
    return (f'<!--faq-->{CSS_FAQ}<section class="faq"><div class="wrap"><h2>Preguntas frecuentes</h2>{vis}</div></section>'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><!--/faq-->\n')


def pie(prefix):
    links = [('Guías', prefix + 'guias/'), ('Servicios', prefix + '#servicios'), ('Sobre nosotros', prefix + 'sobre-nosotros/'),
             ('Contacto', prefix + 'contacto/'), ('Privacidad', prefix + 'privacidad/'),
             ('Términos', prefix + 'terminos/')]
    return '<!--pie--><nav class="pie" aria-label="Institucional">' + ''.join(f'<a href="{u}">{n}</a>' for n, u in links) + '</nav><!--/pie-->'


def inject(path, slug, prefix):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'<!--faq-->.*?<!--/faq-->\n?', '', s, flags=re.S)
    s = re.sub(r'<!--ej-->.*?<!--/ej-->\n?', '', s, flags=re.S)
    s = re.sub(r'<!--pie-->.*?<!--/pie-->', '', s, flags=re.S)
    s = re.sub(r'<!--ads-->.*?<!--/ads-->', '', s, flags=re.S)
    s = s.replace('</head>', ADS + '</head>', 1)
    s = s.replace('<footer>', (ejemplos.bloque(slug, prefix) if slug else '') + faq_block(slug) + '<footer>', 1)
    s = re.sub(r'(<footer><div class="wrap">)(.*?)(</div></footer>)', lambda m: m.group(1) + m.group(2) + pie(prefix) + m.group(3), s, count=1, flags=re.S)
    if 'class="pie"' in s and '.pie{' not in s:
        s = s.replace('</head>', '<style>.pie{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px}.pie a{color:inherit;text-decoration:underline}</style></head>', 1)
    open(path, 'w', encoding='utf-8').write(s)


PAGINA = '''<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo} | Estudio DMG</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{ads}<link rel="icon" href="../assets/isotipo.svg">
<style>
:root{{--bg:#F4F6FA;--ink:#0B2545;--sky:#1A4BA8;--pink:#FF6B1A;--card:#fff;--line:#DCE3EE;--mute:#5B6B82}}
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6}}
.wrap{{max-width:780px;margin:0 auto;padding:0 18px}}
header{{background:#0B2545;padding:12px 0}}header a{{color:#fff;text-decoration:none;font-weight:700}}header img{{height:34px;vertical-align:middle}}
main{{padding:28px 0 40px}}h1{{font-weight:300;font-size:clamp(28px,5vw,40px);margin:0 0 12px}}h2{{font-size:20px;margin:26px 0 8px}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}a{{color:var(--sky)}}
.btn{{display:inline-block;background:#FF6B1A;color:#fff;font-weight:600;text-decoration:none;border-radius:99px;padding:12px 22px}}
footer{{background:#0B2545;color:#cfdcf0;padding:18px 0;font-size:13px}}
.pie{{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px}}.pie a{{color:inherit;text-decoration:underline}}
</style></head><body>
<header><div class="wrap"><a href="../"><img src="../assets/logo-oscuro.svg" alt="Estudio DMG"></a></div></header>
<main class="wrap"><h1>{titulo}</h1>{cuerpo}</main>
<footer><div class="wrap">Estudio DMG · Calculadoras laborales, impositivas y financieras argentinas.{pie}</div></footer>
{gc}
</body></html>
'''

LEGALES = {
'sobre-nosotros': ('Sobre nosotros', 'Quiénes somos en Estudio DMG, cómo armamos las calculadoras y guías, de dónde salen los datos y cómo los mantenemos al día.',
 '''<div class="card"><p><b>Estudio DMG</b> es un estudio contable argentino que trabaja a distancia. Ayudamos a empleados, monotributistas y pequeños contribuyentes con Ganancias, Bienes Personales, monotributo, temas laborales y finanzas personales.</p>
<p>Armamos este sitio porque muchas de las consultas que recibimos empiezan con la misma pregunta: "¿esto está bien calculado?". Las calculadoras y las guías buscan que cualquier persona pueda entender su caso en minutos y llegar a una consulta con los números claros.</p></div>
<h2>Qué vas a encontrar</h2>
<ul><li><b>Calculadoras laborales:</b> indemnización, liquidación final, aguinaldo, vacaciones, horas extra, sueldo neto, sueldo por convenio, empleada doméstica y costo laboral.</li>
<li><b>Calculadoras impositivas:</b> Ganancias, monotributo, Ingresos Brutos, Bienes Personales, autónomos, sellos, impuesto al cheque e IVA.</li>
<li><b>Calculadoras financieras:</b> plazos fijos, fondos comunes, préstamos, créditos UVA, dólares, pagos en el exterior y alquileres.</li>
<li><b><a href="../guias/">Guías</a>:</b> explicaciones paso a paso, con ejemplos y la norma citada.</li></ul>
<h2>De dónde salen los datos</h2>
<p>Cada calculadora cita la ley o norma en la que se basa. Los datos vienen de fuentes oficiales: ARCA, ANSES, INDEC, BCRA, ARBA, el Boletín Oficial y las escalas de los convenios colectivos de trabajo.</p>
<p>Las tasas de los bancos, las cotizaciones y los índices como UVA, CER e ICL se toman todos los días de la API oficial del BCRA y de otras fuentes públicas. Los valores impositivos, como escalas, topes y alícuotas, se revisan cada semana. Cuando un dato todavía no tiene confirmación oficial, lo marcamos como "estimado" o "A confirmar".</p>
<h2>Cómo corregimos errores</h2>
<p>Si encontrás algo que no coincide con tu recibo, con una norma o con lo que dice un organismo, escribinos a <a href="mailto:econtabledmg@gmail.com">econtabledmg@gmail.com</a>. Revisamos cada aviso y, si hay un error, lo corregimos en la calculadora y en la guía que corresponda.</p>
<h2>Los resultados son orientativos</h2>
<p>Las calculadoras dan una estimación para que tengas una idea clara de tu caso. No reemplazan el asesoramiento profesional: cada situación puede tener particularidades que cambian el resultado.</p>
<h2>Cómo se sostiene el sitio</h2>
<p>El sitio es gratuito y no pide registrarse. Se sostiene con las consultas que nos llegan y, más adelante, con publicidad. Ningún anuncio cambia el resultado de una calculadora.</p>
<h2>¿Necesitás ayuda con tu caso?</h2>
<p>Te ayudamos con Ganancias y Bienes Personales, monotributo, temas laborales y asesoría financiera.</p>
<p><a class="btn" href="../contacto/">Escribinos</a></p>'''),
'contacto': ('Contacto', 'Escribile a Estudio DMG para consultar tu caso de Ganancias, monotributo, temas laborales o inversiones.',
 f'''<div class="card"><p>¿Tenés una consulta sobre tu caso o encontraste algo para corregir en una calculadora? Escribinos y te respondemos a la brevedad.</p>
<p><b>Mail:</b> <a href="mailto:{MAIL}">{MAIL}</a></p>
<p><a class="btn" href="mailto:{MAIL}?subject=Consulta%20Estudio%20DMG">Enviar un mail</a></p></div>
<h2>En qué te podemos ayudar</h2>
<ul><li>Ganancias: carga de SiRADIG, declaraciones juradas, autónomos e inversiones.</li>
<li>Bienes Personales.</li><li>Monotributo: alta, recategorización, Ingresos Brutos y bajas.</li>
<li>Liquidaciones laborales: despidos, renuncias, sueldos y casas particulares.</li>
<li>Asesoría financiera: plazos fijos, fondos comunes, dólares y préstamos.</li></ul>'''),
'privacidad': ('Política de privacidad', 'Cómo trata Estudio DMG los datos de quienes usan sus calculadoras: estadísticas sin cookies, publicidad y contacto.',
 f'''<p><i>Última actualización: diciembre de 2026.</i></p>
<h2>Las calculadoras no guardan tus datos</h2>
<p>Los números que cargás en las calculadoras se procesan en tu propio navegador. No se envían a ningún servidor ni se guardan.</p>
<h2>Estadísticas de visitas</h2>
<p>Usamos GoatCounter para contar visitas de forma anónima: qué páginas se ven y desde dónde llegan las visitas, sin cookies y sin identificar a las personas.</p>
<h2>Publicidad</h2>
<p>Este sitio puede mostrar anuncios de Google AdSense. Google y sus socios pueden usar cookies para mostrarte anuncios según tus visitas a este y otros sitios. Podés desactivar la publicidad personalizada en la <a href="https://adssettings.google.com" rel="noopener">configuración de anuncios de Google</a> y leer cómo usa Google los datos en <a href="https://policies.google.com/technologies/ads" rel="noopener">policies.google.com/technologies/ads</a>.</p>
<h2>Enlaces de terceros</h2>
<p>Algunas páginas enlazan a sitios de bancos, organismos públicos u otras empresas. Algunos enlaces pueden ser de afiliados: si abrís una cuenta desde ellos, podemos recibir una comisión sin costo para vos. Esos sitios tienen sus propias políticas de privacidad.</p>
<h2>Si nos escribís</h2>
<p>Si nos mandás un mail, usamos tus datos solo para responder tu consulta. No los vendemos ni los compartimos.</p>
<h2>Tus derechos</h2>
<p>Según la Ley 25.326 de Protección de los Datos Personales, podés pedir acceso, corrección o eliminación de tus datos escribiendo a <a href="mailto:{MAIL}">{MAIL}</a>. La Agencia de Acceso a la Información Pública es el órgano de control de la Ley 25.326.</p>'''),
'terminos': ('Términos y condiciones', 'Condiciones de uso de las calculadoras de Estudio DMG: resultados orientativos, fuentes oficiales, publicidad y contacto.',
 f'''<p><i>Última actualización: diciembre de 2026.</i></p>
<p>Estos términos explican las condiciones para usar calculosclaros.com.ar, el sitio de calculadoras de Estudio DMG. Si usás el sitio, aceptás estas condiciones.</p>
<h2>Uso del sitio</h2>
<p>Las calculadoras son gratuitas y no hace falta registrarse. Podés usarlas para tus cuentas personales o de trabajo.</p>
<h2>Los resultados son orientativos</h2>
<p>Cada resultado es una estimación hecha con los datos que cargás y con las normas vigentes al momento de la última actualización. No es asesoramiento contable, impositivo, laboral, legal ni financiero sobre tu caso, y no reemplaza la consulta con un profesional. Antes de tomar una decisión importante, como firmar una liquidación, presentar una declaración jurada o invertir, conviene que alguien revise tu situación.</p>
<h2>Fuentes y actualización</h2>
<p>Usamos datos de fuentes oficiales, como ARCA, ANSES, INDEC, BCRA, ARBA, el Boletín Oficial y los convenios colectivos de trabajo. Las tasas y cotizaciones se actualizan todos los días y los valores impositivos se revisan cada semana. Aun así, puede haber demoras o diferencias con la información oficial. Los valores marcados como "estimado" o "A confirmar" todavía no tienen confirmación oficial. Si encontrás un error, escribinos y lo revisamos.</p>
<h2>Responsabilidad</h2>
<p>Hacemos lo posible para que las calculadoras sean correctas y estén siempre disponibles, pero no podemos garantizar que no tengan errores ni que el sitio funcione sin interrupciones. En la medida en que lo permita la ley, Estudio DMG no se responsabiliza por decisiones tomadas solo en base a los resultados del sitio.</p>
<h2>Publicidad y enlaces de terceros</h2>
<p>El sitio puede mostrar anuncios de Google AdSense, que usan cookies, y tener enlaces a bancos, organismos públicos y otras empresas. Algunos enlaces pueden ser de afiliados. Esos sitios tienen sus propias condiciones y no dependen de nosotros. Cómo se usan las cookies y los datos está explicado en la <a href="../privacidad/">política de privacidad</a>.</p>
<h2>Contenido del sitio</h2>
<p>Los textos, el diseño, el logo y las calculadoras son de Estudio DMG. Podés compartir los enlaces libremente, pero no copiar ni reproducir el contenido sin nuestro permiso.</p>
<h2>Cambios en estos términos</h2>
<p>Podemos actualizar estos términos. La fecha de arriba indica la última versión.</p>
<h2>Ley aplicable</h2>
<p>Estos términos se rigen por las leyes de la República Argentina.</p>
<h2>Contacto</h2>
<p>Por cualquier consulta sobre estos términos, escribinos a <a href="mailto:{MAIL}">{MAIL}</a>.</p>'''),
}


def legales():
    for slug, (t, d, c) in LEGALES.items():
        os.makedirs(slug, exist_ok=True)
        open(f'{slug}/index.html', 'w', encoding='utf-8').write(
            PAGINA.format(ads=ADS, titulo=t, desc=d, url=SITE + slug + '/', cuerpo=c, pie=pie('../'), gc=GC))


def inject_all():
    legales()
    import guias
    guias.generar()
    for slug in FAQS:
        p = f'{slug}/index.html'
        if os.path.exists(p):
            inject(p, slug, '../')
    inject('index.html', '', '')
