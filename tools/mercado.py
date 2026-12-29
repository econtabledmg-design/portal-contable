"""Agente de mercado: cotizaciones para la barra del encabezado (data/mercado.json).
Lo corre GitHub Actions cada 30 minutos en horario de mercado (.github/workflows/mercado.yml).
Fuentes: DolarAPI (dólares), BCRA Estadísticas Cambiarias (monedas), ArgentinaDatos (inflación y riesgo país),
y el valor UVA que ya baja el agente de datos (data/indices.json). Si una fuente falla, conserva el valor anterior."""
import json, os, ssl, urllib.request, datetime

OUT = os.path.join(os.path.dirname(__file__), '..', 'data')
ARCH = os.path.join(OUT, 'mercado.json')
os.makedirs(OUT, exist_ok=True)
try:
    prev = {i['id']: i for i in json.load(open(ARCH, encoding='utf-8')).get('items', [])}
except Exception:
    prev = {}


def get(url):
    for verify in (True, False):
        ctx = ssl.create_default_context() if verify else ssl._create_unverified_context()
        try:
            req = urllib.request.Request(url, headers={'Accept': 'application/json', 'User-Agent': 'EstudioDMG/1.0'})
            with urllib.request.urlopen(req, context=ctx, timeout=30) as r:
                return json.loads(r.read().decode('utf-8'))
        except ssl.SSLError:
            continue
        except Exception:
            return None
    return None


items, errores = [], []


def add(id_, nombre, valor, var=None, fmt='peso', fecha=None, fuente='', dec=2):
    """var: si viene dada (ej. inflación) se usa tal cual; si no, variación contra el cierre del día anterior."""
    if valor is None:
        if id_ in prev:
            items.append(prev[id_])
        else:
            errores.append(id_)
        return
    valor = round(float(valor), dec)
    p = prev.get(id_) or {}
    dia = (fecha or '')[:10]
    ayer = p.get('ayer')
    if p and (p.get('f') or '')[:10] and (p.get('f') or '')[:10] != dia:
        ayer = p.get('v')          # cambió el día: el último valor previo pasa a ser el cierre de referencia
    if var is None and ayer:
        var = (valor / ayer - 1) * 100
    items.append({'id': id_, 'n': nombre, 'v': valor, 'var': None if var is None else round(var, 2),
                  'ayer': ayer, 'fmt': fmt, 'f': fecha, 'src': fuente})


def variacion(id_, nuevo):
    return None


# Dólares (venta)
dol = get('https://dolarapi.com/v1/dolares') or []
casas = {d.get('casa'): d for d in dol if isinstance(d, dict)}
for casa, nombre in [('oficial', 'Dólar oficial'), ('blue', 'Dólar blue'), ('bolsa', 'Dólar MEP'),
                     ('contadoconliqui', 'Dólar CCL'), ('tarjeta', 'Dólar tarjeta'), ('mayorista', 'Dólar mayorista'), ('cripto', 'Dólar cripto')]:
    d = casas.get(casa)
    v = d.get('venta') if d else None
    add('usd_' + casa, nombre, v, variacion('usd_' + casa, v), 'peso', (d or {}).get('fechaActualizacion'), 'DolarAPI')

# Monedas (BCRA, tipo de cambio en pesos)
cot = get('https://api.bcra.gob.ar/estadisticascambiarias/v1.0/Cotizaciones')
det = ((cot or {}).get('results') or {}).get('detalle', []) if isinstance((cot or {}).get('results'), dict) else []
fecha_bcra = ((cot or {}).get('results') or {}).get('fecha') if isinstance((cot or {}).get('results'), dict) else None
mon = {m.get('codigoMoneda'): m for m in det}
for cod, nombre in [('EUR', 'Euro'), ('BRL', 'Real'), ('GBP', 'Libra'), ('CLP', 'Peso chileno'), ('UYU', 'Peso uruguayo'), ('CNY', 'Yuan')]:
    m = mon.get(cod)
    v = m.get('tipoCotizacion') if m else None
    add('fx_' + cod, nombre, v, variacion('fx_' + cod, v), 'peso', fecha_bcra, 'BCRA', 4)
# Monedas solo para la calculadora de pagos en el exterior (no van en la barra: tk False)
for cod, nombre in [('PYG', 'Guaraní'), ('MXN', 'Peso mexicano'), ('PEN', 'Sol peruano')]:
    m = mon.get(cod)
    v = m.get('tipoCotizacion') if m else None
    add('fx_' + cod, nombre, v, variacion('fx_' + cod, v), 'peso', fecha_bcra, 'BCRA', 4)
    if items and items[-1]['id'] == 'fx_' + cod:
        items[-1]['tk'] = False

# Inflación mensual (INDEC, vía ArgentinaDatos)
inf = get('https://api.argentinadatos.com/v1/finanzas/indices/inflacion') or []
if isinstance(inf, list) and inf:
    u = sorted(inf, key=lambda x: x.get('fecha', ''))
    ult = u[-1]
    ant = u[-2]['valor'] if len(u) > 1 else None
    add('inflacion', 'Inflación mensual', ult.get('valor'), None if ant is None else ult['valor'] - ant, 'pct', ult.get('fecha'), 'INDEC')
    anual = 1.0
    for x in u[-12:]:
        anual *= 1 + x['valor'] / 100
    add('inflacion12', 'Inflación 12 meses', (anual - 1) * 100, None, 'pct', ult.get('fecha'), 'INDEC')
else:
    add('inflacion', 'Inflación mensual', None)
    add('inflacion12', 'Inflación 12 meses', None)

# Riesgo país
rp = get('https://api.argentinadatos.com/v1/finanzas/indices/riesgo-pais/ultimo')
v = rp.get('valor') if isinstance(rp, dict) else None
add('riesgo', 'Riesgo país', v, variacion('riesgo', v), 'pb', rp.get('fecha') if isinstance(rp, dict) else None, 'JP Morgan')

# UVA (del agente de datos)
try:
    uva = json.load(open(os.path.join(OUT, 'indices.json'), encoding='utf-8')).get('uva')
    add('uva', 'UVA', uva['valor'], variacion('uva', uva['valor']), 'peso', uva['fecha'], 'BCRA')
except Exception:
    add('uva', 'UVA', None)

json.dump({'actualizado': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), 'items': items, 'sin_datos': errores},
          open(ARCH, 'w', encoding='utf-8'), ensure_ascii=False)
print(len(items), 'valores; sin datos:', errores)
