"""Agente de datos: rendimientos de fondos comunes de inversión (FCI) en pesos.
Fuente: ArgentinaDatos (valores de cuotaparte informados por CAFCI).
Guarda una foto diaria (data/fci-historia.json) y calcula el rendimiento de los últimos ~30 días de cada fondo y lo guarda en data/fci.json.
Si falla, deja el archivo anterior y lo anota en data/estado.json."""
import json, os, ssl, time, datetime, urllib.request

API = 'https://api.argentinadatos.com/v1/finanzas/fci'
OUT = os.path.join(os.path.dirname(__file__), '..', 'data')
TIPOS = {'mercadoDinero': 'Money market (liquidez inmediata)', 'rentaFija': 'Renta fija'}
PATRIMONIO_MIN = 1_000_000_000  # fondos chicos o sin movimiento quedan afuera
EXCLUIR = ('dolar', 'dólar', 'usd', 'u$s', 'liq. final', 'valor de liq', 'fae', 'cerrado', 'fcic', 'dollar', 'hard')


def get(url):
    last = None
    for intento in range(3):
        try:
            req = urllib.request.Request(url, headers={'Accept': 'application/json', 'User-Agent': 'EstudioDMG/1.0'})
            with urllib.request.urlopen(req, context=ssl.create_default_context(), timeout=60) as r:
                return json.loads(r.read().decode('utf-8'))
        except Exception as e:
            last = e
            time.sleep(3)
    raise RuntimeError(f'{url}: {last}')


def tipo_fci(tipo, hist):
    """Rendimiento de cada fondo contra la foto más vieja guardada (ideal ~30 días).
    Mientras no hay historia suficiente, compara contra el día hábil anterior (penultimo)."""
    ult = get(f'{API}/{tipo}/ultimo')
    fechas = sorted({d['fecha'] for d in ult if d.get('fecha')})
    if not fechas:
        raise RuntimeError('sin fechas')
    hoy = fechas[-1]
    vivos = [d for d in ult if d.get('fecha') == hoy and d.get('vcp') and (d.get('patrimonio') or 0) >= PATRIMONIO_MIN
             and not any(x in (d.get('fondo') or '').lower() for x in EXCLUIR)]
    h = hist.setdefault(tipo, {})
    h[hoy] = {d['fondo']: d['vcp'] for d in vivos}
    for f in sorted(h)[:-45]:
        del h[f]
    dhoy = datetime.date.fromisoformat(hoy)
    meta = (dhoy - datetime.timedelta(days=30)).isoformat()
    previas = [f for f in sorted(h) if f < hoy]
    base_f = max([f for f in previas if f <= meta], default=None) or (previas[0] if previas else None)
    base = h.get(base_f, {}) if base_f else {}
    if not base_f or (dhoy - datetime.date.fromisoformat(base_f)).days < 1:
        pen = get(f'{API}/{tipo}/penultimo')
        base = {d['fondo']: d['vcp'] for d in pen if d.get('vcp')}
        base_f = max((d['fecha'] for d in pen if d.get('fecha') and d['fecha'] < hoy), default=None)
    if not base_f:
        raise RuntimeError('sin fecha de comparación')
    dias = max(1, (dhoy - datetime.date.fromisoformat(base_f)).days)
    filas = []
    for d in vivos:
        a = base.get(d['fondo'])
        if not a:
            continue
        r = d['vcp'] / a - 1
        if r <= -0.05 or r > 0.15 or r * 365 / dias > 2:  # saltos raros (cambio de cuotaparte, errores)
            continue
        filas.append({'fondo': d['fondo'], 'horizonte': d.get('horizonte'), 'r': round(r * 100, 4),
                      'tna': round(r * 365 / dias * 100, 2), 'tea': round(((1 + r) ** (365 / dias) - 1) * 100, 2),
                      'patrimonio': round(d['patrimonio']), 'vcp': d['vcp']})
    filas.sort(key=lambda x: -x['tna'])
    if tipo != 'mercadoDinero' and dias < 7:
        # un solo día de bonos llevado a tasa anual da números engañosos: esperar a juntar historia
        return {'nombre': TIPOS[tipo], 'fecha': hoy, 'desde': base_f, 'dias': dias, 'fondos': [], 'pendiente': True}
    return {'nombre': TIPOS[tipo], 'fecha': hoy, 'desde': base_f, 'dias': dias, 'fondos': filas}


def main():
    ep = os.path.join(OUT, 'estado.json')
    try:
        estado = json.load(open(ep, encoding='utf-8'))
    except Exception:
        estado = {'fuentes': {}}
    try:
        hp = os.path.join(OUT, 'fci-historia.json')
        try:
            hist = json.load(open(hp, encoding='utf-8'))
        except Exception:
            hist = {}
        out = {'fuente': 'ArgentinaDatos (CAFCI)', 'url': 'https://argentinadatos.com', 'tipos': {}}
        for t in TIPOS:
            out['tipos'][t] = tipo_fci(t, hist)
        try:
            hoy = datetime.date.today()
            bill = []
            for e in get('https://api.argentinadatos.com/v1/finanzas/rendimientos'):
                for r in e.get('rendimientos') or []:
                    if r.get('moneda') == 'ARS' and r.get('apy') and r.get('fecha') and \
                            (hoy - datetime.date.fromisoformat(r['fecha'][:10])).days <= 15 and 0 < r['apy'] < 200:
                        bill.append({'entidad': e['entidad'].capitalize(), 'tea': r['apy'], 'fecha': r['fecha'][:10]})
            out['billeteras'] = sorted(bill, key=lambda x: -x['tea'])
        except Exception as e:
            out['billeteras_error'] = str(e)[:200]
        with open(hp, 'w', encoding='utf-8') as f:
            json.dump(hist, f, ensure_ascii=False, separators=(',', ':'))
        if not any(v['fondos'] for v in out['tipos'].values()):
            raise RuntimeError('ningún fondo con datos')
        with open(os.path.join(OUT, 'fci.json'), 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
        estado.setdefault('fuentes', {})['fci.json'] = {'ok': True, 'registros': sum(len(v['fondos']) for v in out['tipos'].values())}
    except Exception as e:
        estado.setdefault('fuentes', {})['fci.json'] = {'ok': False, 'error': str(e)[:300]}
    with open(ep, 'w', encoding='utf-8') as f:
        json.dump(estado, f, ensure_ascii=False, separators=(',', ':'))
    print(json.dumps(estado.get('fuentes', {}).get('fci.json'), ensure_ascii=False))


if __name__ == '__main__':
    main()
