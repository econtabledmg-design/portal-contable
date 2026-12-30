"""Arma los datos del panel (dashboard):
- data/sitio.json: calculadoras publicadas y su fecha (desde el historial de git).
- data/visitas.json: visitas por día, por origen (Google, otros) y por página, desde GoatCounter,
  solo si existe el secreto GOATCOUNTER_TOKEN y la variable GOATCOUNTER_SITE (ej.: estudiodmg).
Lo corre GitHub Actions: con el agente de datos (diario), con el de cotizaciones y con panel.yml (cada hora).
Con el argumento --visitas solo actualiza visitas.json (no hace falta el historial de git)."""
import json, os, subprocess, datetime, urllib.request, urllib.parse, urllib.error

RAIZ = os.path.join(os.path.dirname(__file__), '..')
OUT = os.path.join(RAIZ, 'data')
os.makedirs(OUT, exist_ok=True)
NO_CALC = {'assets', 'tools', 'data', 'dashboard', '.github'}


def sitio():
    calcs = []
    for d in sorted(os.listdir(RAIZ)):
        p = os.path.join(RAIZ, d, 'index.html')
        if d in NO_CALC or d.startswith('.') or not os.path.isfile(p):
            continue
        try:
            f = subprocess.run(['git', 'log', '--diff-filter=A', '--format=%ad', '--date=short', '--', f'{d}/index.html'],
                               cwd=RAIZ, capture_output=True, text=True).stdout.split()
            fecha = f[-1] if f else datetime.date.today().isoformat()
        except Exception:
            fecha = datetime.date.today().isoformat()
        html = open(p, encoding='utf-8').read()
        t = html.split('<title>')[1].split('</title>')[0] if '<title>' in html else d
        calcs.append({'slug': d, 'titulo': t.split(' | ')[0], 'fecha': fecha})
    json.dump({'calculadoras': calcs, 'actualizado': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')},
              open(os.path.join(OUT, 'sitio.json'), 'w', encoding='utf-8'), ensure_ascii=False)


def gc(path, params):
    site, token = os.environ.get('GOATCOUNTER_SITE') or 'estudiodmg', os.environ.get('GOATCOUNTER_TOKEN')
    url = f'https://{site}.goatcounter.com/api/v0/{path}?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def visitas():
    if not os.environ.get('GOATCOUNTER_TOKEN'):
        return
    hoy = datetime.datetime.now(datetime.timezone.utc)
    rango = {'start': (hoy - datetime.timedelta(days=60)).strftime('%Y-%m-%dT00:00:00Z'), 'end': hoy.strftime('%Y-%m-%dT23:59:59Z')}
    out = {'actualizado': hoy.strftime('%Y-%m-%dT%H:%MZ'), 'ok': True, 'errores': {}}

    def pedir(nombre, path, params, vacio):
        # GoatCounter a veces responde 404 "not found" de forma pasajera: se reintenta hasta 4 veces
        import time
        for intento in range(4):
            try:
                out['errores'].pop(nombre, None)
                return gc(path, params)
            except urllib.error.HTTPError as e:
                out['errores'][nombre] = f'{e.code} {e.read().decode(errors="ignore")[:200]}'
                if e.code in (401, 403):
                    return vacio
            except Exception as e:
                out['errores'][nombre] = str(e)[:200]
            time.sleep(2 * (intento + 1))
        return vacio

    tot = pedir('total', 'stats/total', rango, {})
    out['por_dia'] = [{'f': s.get('day'), 'v': s.get('daily', 0)} for s in tot.get('stats', [])]
    out['total'] = tot.get('total', 0)
    hits = pedir('paginas', 'stats/hits', {**rango, 'limit': 100}, {})
    lista = hits.get('hits', [])
    out['por_pagina'] = [{'p': h.get('path'), 'v': h.get('count', 0)} for h in lista]
    # Si stats/total no responde, se arman las visitas por día sumando el detalle diario de cada página
    # (sin contar los eventos, como los clics en "Consultar mi caso").
    if not out['por_dia'] and lista:
        dias = {}
        for h in lista:
            if h.get('event'):
                continue
            for s in h.get('stats') or []:
                if s.get('day'):
                    dias[s['day'][:10]] = dias.get(s['day'][:10], 0) + (s.get('daily') or 0)
        if dias:
            d0 = datetime.date.fromisoformat(min(dias))
            d1 = (hoy - datetime.timedelta(hours=3)).date()  # día de hoy en Argentina (GoatCounter puede ir un día adelantado en UTC)
            out['por_dia'] = [{'f': (d0 + datetime.timedelta(days=i)).isoformat(), 'v': dias.get((d0 + datetime.timedelta(days=i)).isoformat(), 0)}
                              for i in range((d1 - d0).days + 1)]
            out['total'] = sum(dias.values())
            out['errores'].pop('total', None)
    # GoatCounter cuenta los días en UTC: después de las 21 h de Argentina ya aparece "mañana" con 0.
    hoy_ar = (hoy - datetime.timedelta(hours=3)).date().isoformat()
    out['por_dia'] = [x for x in out['por_dia'] if not x.get('f') or x['f'][:10] <= hoy_ar]
    refs = pedir('origen', 'stats/toprefs', {**rango, 'limit': 20}, {})
    out['por_origen'] = [{'o': s.get('name') or '(directo)', 'v': s.get('count', 0)} for s in refs.get('stats', [])]
    loc = pedir('paises', 'stats/locations', {**rango, 'limit': 20}, {})
    out['por_pais'] = [{'o': s.get('name') or s.get('id'), 'v': s.get('count', 0)} for s in loc.get('stats', [])]
    if not out['total'] and not out['por_pagina'] and len(out['errores']) == 4:
        out['ok'] = False
        out['error'] = '; '.join(f'{k}: {v}' for k, v in out['errores'].items())[:400]
    json.dump(out, open(os.path.join(OUT, 'visitas.json'), 'w', encoding='utf-8'), ensure_ascii=False)


import sys
if '--visitas' not in sys.argv:
    sitio()
visitas()
print("panel ok")
