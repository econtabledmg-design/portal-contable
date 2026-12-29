import sys,os
HEAD='''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="icon" href="../assets/isotipo.svg" type="image/svg+xml">
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@300;400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light;--bg:#F4F6FA;--ink:#0B2545;--sky:#1A4BA8;--pink:#FF6B1A;--card:#fff;--line:#DCE3EE;--mute:#5B6B82;--night:#0B2545}}
*{{box-sizing:border-box;min-width:0}}
[hidden]{{display:none!important}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Hanken Grotesk",system-ui,sans-serif;overflow-x:clip}}
h1,h2{{line-height:1.05;margin:0}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 18px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
header{{border-bottom:1px solid var(--line)}}
header .wrap{{display:flex;gap:18px;align-items:center;padding-block:14px;flex-wrap:wrap}}
.logo{{font-weight:700;font-size:18px;color:inherit;text-decoration:none}}.logo b{{color:var(--pink)}}
nav{{display:flex;gap:6px;overflow-x:auto}}
nav a{{flex:none;color:var(--mute);text-decoration:none;padding:8px 12px;border-radius:99px;font-size:14px}}
nav a.on{{background:var(--sky);color:var(--bg);font-weight:600}}
.hero{{padding:34px 0 10px}}
.hero h1{{font-weight:300;font-size:clamp(32px,6vw,52px)}}
.hero p{{color:var(--mute);max-width:66ch;margin:10px 0 0}}
.law{{display:inline-block;margin-top:14px;font-size:13px;border:1px solid var(--line);border-radius:99px;padding:4px 12px;color:var(--sky)}}
.grid{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:22px;padding:22px 0 30px}}
@media(max-width:860px){{.grid{{grid-template-columns:minmax(0,1fr)}}}}
form{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;display:grid;gap:14px;align-content:start}}
label{{display:grid;gap:5px;font-size:14px;color:var(--mute)}}
label small{{font-size:13px;opacity:.85}}
input,select{{font:inherit;font-size:16px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:10px 12px;min-height:44px;width:100%}}
input:focus-visible,select:focus-visible,button:focus-visible{{outline:3px solid var(--sky);outline-offset:2px}}
.two{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}}
.chk{{display:flex;gap:10px;align-items:flex-start;color:var(--ink)}}
.chk input{{width:22px;min-height:22px;margin-top:2px;accent-color:var(--pink)}}
.sample{{font-size:13px;color:var(--mute);margin:0}}
.out{{display:grid;gap:16px;align-content:start}}
.total{{border-radius:16px;background:var(--sky);color:var(--bg);padding:22px}}
.total span{{font-size:14px;font-weight:600}}
.total strong{{display:block;font-size:clamp(34px,6vw,52px);font-weight:700;line-height:1.05;margin:6px 0}}
.total p{{margin:0;font-size:14px}}
.rows{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:6px 18px}}
.row{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 12px;padding:12px 0;border-bottom:1px solid var(--line)}}
.row:last-child{{border:0}}
.row b{{font-weight:600}}.row em{{grid-column:1/-1;font-style:normal;font-size:13px;color:var(--mute)}}
.row .v{{font-variant-numeric:tabular-nums;font-weight:600;text-align:end}}
.acts{{display:flex;gap:10px;flex-wrap:wrap}}
button{{font:inherit;font-weight:600;min-height:44px;padding:10px 18px;border-radius:99px;border:0;cursor:pointer}}
.pri{{background:var(--pink);color:#fff}}.sec{{background:transparent;color:var(--ink);border:1px solid var(--line)}}
.note{{font-size:13px;color:var(--mute)}}
.pro{{display:flex;gap:14px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px}}.pro img{{width:64px;height:64px;border-radius:14px;flex:none}}.pro b{{display:block;font-size:16px}}.pro span{{font-size:13px;color:var(--mute)}}
.topes{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin:0 0 12px}}.topes h3{{margin:0 0 4px;font-size:17px}}.topes>p{{margin:0 0 10px;color:var(--mute);font-size:14px}}.topes ul{{list-style:none;margin:0;padding:0}}.topes li{{display:grid;grid-template-columns:1fr auto;gap:2px 10px;padding:9px 0;border-bottom:1px solid var(--line)}}.topes li b{{font-size:14px}}.topes li span{{font-weight:700;color:var(--sky);white-space:nowrap}}.topes li em{{grid-column:1/-1;font-style:normal;font-size:12.5px;color:var(--mute)}}.topes .cta2{{margin:12px 0 10px;font-size:14px}}.topes .pri{{width:100%}}.topes small{{display:block;margin-top:10px;color:var(--mute);font-size:12px}}
.warn{{border-left:3px solid var(--pink);padding:10px 14px;background:var(--card);border-radius:0 10px 10px 0;font-size:14px}}
.ad{{border:1px dashed var(--line);border-radius:14px;padding:18px;text-align:center;color:var(--mute);font-size:14px;margin-bottom:28px}}
.rules{{border-top:1px solid var(--line);padding:30px 0 40px}}
.rules h2{{font-weight:300;font-size:clamp(26px,4vw,36px);margin-bottom:16px}}
.rl{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:14px}}
.rl div{{background:var(--card);border-radius:14px;padding:16px}}
.rl b{{display:block;color:var(--sky);margin-bottom:4px}}
.rl p{{margin:0;font-size:15px;color:var(--mute)}}
footer{{border-top:1px solid var(--line);padding:18px 0;font-size:13px;color:var(--mute)}}
header{{background:var(--night);color:#fff;border:0}}header .wrap{{padding-block:10px}}nav a{{color:#cfdcf0}}nav a:hover{{color:#fff}}nav a.on{{background:#fff;color:var(--night)}}.total{{background:var(--sky)!important;color:#fff!important}}input,select{{background:#fff!important}}form,.rows,.rl div,.pro{{box-shadow:0 1px 2px rgba(11,37,69,.06)}}.hero{{background:linear-gradient(180deg,#fff,var(--bg));border-bottom:1px solid var(--line)}}footer{{background:var(--night);color:#cfdcf0;border:0}}
</style>
</head>
<body>
<header><div class="wrap">
  <a class="logo" href="../"><img src="../assets/logo-oscuro.svg" alt="Estudio DMG" height="64" style="display:block;height:64px;width:auto"></a>
  <nav aria-label="Calculadoras">{nav}</nav>
</div></header>
<section class="hero"><div class="wrap">
  <h1>{h1}</h1>
  <p>{lead}</p>
  <span class="law">{law}</span>
</div></section>
<main class="wrap grid">
  <form id="f" novalidate>
{convdiv}{form}
    <p class="sample">Los valores cargados son un ejemplo.</p>
  </form>
  <section class="out" aria-live="polite">
    <div class="total"><span>{totlabel}</span><strong id="tot">$ 0</strong><p id="sum"></p></div>
    <div class="rows" id="rows"></div>
    <div id="msg"></div>
    <div class="pro"><img src="../assets/isotipo.svg" alt="" width="72" height="72"><div><b>¿Tenés dudas con tu caso?</b><span>Estudio DMG · Escribinos y lo vemos</span></div></div>
    <div class="acts">
      <button type="button" class="pri" id="cta">Consultar mi caso</button>
      <button type="button" class="sec" id="cp">Copiar resultado</button>
    </div>
    <p class="note" id="ctaMsg" hidden>Se abrió tu aplicación de mail con el cálculo. Si no se abrió, escribinos a <a href="mailto:econtabledmg@gmail.com" style="color:inherit">econtabledmg@gmail.com</a>.</p>
    <p class="note">{nota}</p>
  </section>
</main>
<div class="wrap"><div class="ad">Espacio publicitario</div></div>
<section class="rules"><div class="wrap">
  <h2>{rulesh}</h2>
  <div class="rl">{rules}</div>
</div></section>
<footer><div class="wrap">Estudio DMG · Calculadoras laborales, impositivas y financieras argentinas.</div></footer>
{scripts}<script src="../assets/convenios.js"></script>
<script src="../assets/ticker.js"></script>
<script src="../assets/convenio-ui.js"></script>
<script>
{{
const $=i=>document.getElementById(i);
const fmt=n=>'$ '+Math.round(n).toLocaleString('es-AR');
const num=s=>{{s=String(s).replace(/\\./g,'').replace(',','.').replace(/[^\\d.]/g,'');return parseFloat(s)||0}};
const pd=s=>{{if(!s)return null;const[y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d)}};
const DAY=864e5;
let last='';
const row=(n,v,e)=>`<div class="row"><b>${{n}}</b><span class="v">${{v}}</span><em>${{e}}</em></div>`;
{js}
$('f').addEventListener('input',calc);
$('f').addEventListener('submit',e=>e.preventDefault());
$('cta').addEventListener('click',()=>{{const t=document.title.split('|')[0].trim();const b='Hola, quiero consultar mi caso.\\n\\n'+(last||'')+'\\n\\nMis datos de contacto y mi consulta:\\n';try{{window.goatcounter&&goatcounter.count({{path:'consulta'+location.pathname.replace(/^\\/portal-contable/,''),title:'Consulta: '+t,event:true}})}}catch(e){{}}location.href='mailto:econtabledmg@gmail.com?subject='+encodeURIComponent('Consulta: '+t)+'&body='+encodeURIComponent(b);$('ctaMsg').hidden=false}});
$('cp').addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(last);$('cp').textContent='Copiado'}}catch(e){{$('cp').textContent='No se pudo copiar'}}setTimeout(()=>$('cp').textContent='Copiar resultado',1800)}});
calc();
{convinit}
}}
</script>
<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={{}},t={{}},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{{was[e.id]=v(e)}}));addEventListener('input',e=>{{t[e.target.id]=1;h?.snapshot(()=>({{_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))])}}))}},true);h?.ready(async d=>{{await L;d._?.forEach(([i,a,b])=>{{const e=$(i);if(e&&was[i]===a){{if(b===!!b)e.checked=b;else e.value=b;e.dispatchEvent(new Event('input',{{bubbles:true}}))}}}})}})</script>
<script data-goatcounter="https://estudiodmg.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
'''
NAV=[("Inicio","../"),("Laborales","../#laborales"),("Impuestos","../#impuestos"),("Finanzas","../#finanzas")]
CAT={"sueldo-neto":"Laborales","costo-laboral":"Laborales","empleada-domestica":"Laborales","sueldo-por-convenio":"Laborales","bienes-personales":"Impuestos","monotributo-o-responsable-inscripto":"Impuestos","autonomos":"Impuestos","impuesto-de-sellos-arba":"Impuestos","impuesto-al-cheque":"Impuestos","indemnizacion":"Laborales","aguinaldo":"Laborales","vacaciones":"Laborales","liquidacion-final-renuncia":"Laborales","horas-extra":"Laborales","iva":"Impuestos","ganancias-cuarta-categoria":"Impuestos","monotributo":"Impuestos","ingresos-brutos-arba":"Impuestos","alicuotas-ingresos-brutos":"Impuestos","actualizacion-alquiler":"Finanzas","prestamos-personales":"Finanzas","prestamos-prendarios":"Finanzas","credito-hipotecario-uva":"Finanzas","plazo-fijo":"Finanzas","fondos-comunes-de-inversion":"Finanzas","plazo-fijo-uva":"Finanzas","compra-de-dolares":"Finanzas","como-pagar-en-el-exterior":"Finanzas","donde-invertir-pesos":"Finanzas","interes-compuesto":"Finanzas"}
def build(slug,**k):
    k.setdefault('scripts','')
    k.setdefault('nota','Resultado orientativo. No reemplaza el asesoramiento de un profesional. Tu convenio colectivo puede prever condiciones más favorables.')
    k.setdefault('conv',"{sueldo:'sue'}")
    k['convdiv']='    <div id="conv"></div>\n' if k['conv'] else ''
    k['convinit']=f"window.initConvenio&&initConvenio({k['conv']});" if k['conv'] else ''
    k['nav']='\n    '.join(f'<a{" class=\"on\"" if n==CAT.get(slug) else ""} href="{u}">{n}</a>' for n,u in NAV)
    k['rules']=''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a,b in k['rules'])
    os.makedirs(slug,exist_ok=True)
    open(f'{slug}/index.html','w',encoding='utf-8').write(HEAD.format(**k))
