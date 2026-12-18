"""Arma los datos del panel (dashboard):
- data/sitio.json: calculadoras publicadas y su fecha (desde el historial de git).
- data/visitas.json: visitas por día, por origen (Google, otros) y por página, desde GoatCounter,
  solo si existe el secreto GOATCOUNTER_TOKEN y la variable GOATCOUNTER_SITE (ej.: estudiodmg).
Lo corre GitHub Actions todos los días junto con el agente de datos."""
import json, os, subprocess, datetime, urllib.request, urllib.parse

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
    site, token = os.environ.get('GOATCOUNTER_SITE'), os.environ.get('GOATCOUNTER_TOKEN')
    url = f'https://{site}.goatcounter.com/api/v0/{path}?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def visitas():
    if not (os.environ.get('GOATCOUNTER_SITE') and os.environ.get('GOATCOUNTER_TOKEN')):
        return
    hoy = datetime.date.today()
    rango = {'start': (hoy - datetime.timedelta(days=60)).isoformat(), 'end': hoy.isoformat()}
    out = {'actualizado': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), 'ok': True}
    try:
        tot = gc('stats/total', rango)
        out['por_dia'] = [{'f': s.get('day'), 'v': s.get('daily', 0)} for s in tot.get('stats', [])]
        out['total'] = tot.get('total', 0)
        hits = gc('stats/hits', {**rango, 'limit': 100})
        out['por_pagina'] = [{'p': h.get('path'), 'v': h.get('count', 0)} for h in hits.get('hits', [])]
        refs = gc('stats/toprefs', {**rango, 'limit': 20})
        out['por_origen'] = [{'o': s.get('name') or '(directo)', 'v': s.get('count', 0)} for s in refs.get('stats', [])]
        loc = gc('stats/locations', {**rango, 'limit': 20})
        out['por_pais'] = [{'o': s.get('name') or s.get('id'), 'v': s.get('count', 0)} for s in loc.get('stats', [])]
    except Exception as e:
        out = {'ok': False, 'error': str(e)[:300], 'actualizado': out['actualizado']}
    json.dump(out, open(os.path.join(OUT, 'visitas.json'), 'w', encoding='utf-8'), ensure_ascii=False)


sitio()
visitas()
print('ok')
