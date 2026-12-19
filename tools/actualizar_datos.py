"""Agente de datos: baja información oficial del BCRA y la guarda en data/*.json.
Lo corre GitHub Actions todos los días (.github/workflows/datos.yml).
Si una fuente falla, deja el archivo anterior y lo anota en data/estado.json."""
import json, os, re, ssl, time, urllib.request, datetime, unicodedata

BASE = 'https://api.bcra.gob.ar'
OUT = os.path.join(os.path.dirname(__file__), '..', 'data')
os.makedirs(OUT, exist_ok=True)
estado = {'actualizado': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%MZ'), 'fuentes': {}}


def get(path):
    url = BASE + path
    last = None
    for verify in (True, False):
        ctx = ssl.create_default_context() if verify else ssl._create_unverified_context()
        for intento in range(3):
            try:
                req = urllib.request.Request(url, headers={'Accept': 'application/json', 'Accept-Language': 'es-AR', 'User-Agent': 'EstudioDMG/1.0'})
                with urllib.request.urlopen(req, context=ctx, timeout=60) as r:
                    return json.loads(r.read().decode('utf-8'))
            except ssl.SSLError as e:
                last = e
                break  # probar sin verificar (datos públicos de solo lectura)
            except Exception as e:
                last = e
                time.sleep(3)
    raise RuntimeError(f'{url}: {last}')


def titulo(s):
    s = (s or '').strip()
    for a, b in [(' S.A.U.', ''), (' S.A.', ''), (' SOCIEDAD ANONIMA', ''), (' SOCIEDAD ANÓNIMA', '')]:
        s = s.replace(a, b)
    t = s.title()
    for sig in ('Bbva', 'Icbc', 'Hsbc', 'Cmf', 'Bica', 'Bacs', 'Bna'):
        t = re.sub(r'\b' + sig + r'\b', sig.upper(), t)
    for a, b in [(' De La ', ' de la '), (' Del ', ' del '), (' De ', ' de '), (' Y ', ' y ')]:
        t = t.replace(a, b)
    return t


def guardar(nombre, datos):
    with open(os.path.join(OUT, nombre), 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, separators=(',', ':'))


def prestamos(tipo, archivo):
    try:
        res = get(f'/transparencia/v1.0/Prestamos/{tipo}')['results']
        vistos, filas = set(), []
        for p in res:
            tea, cft = p.get('tasaEfectivaAnualMaxima'), p.get('costoFinancieroEfectivoTotalMaximo')
            if not tea or tea <= 0 or not re.search(r'\bBANCO\b', (p.get('descripcionEntidad') or '').upper()):
                continue
            f = {
                'banco': titulo(p.get('descripcionEntidad')), 'cod': p.get('codigoEntidad'),
                'linea': (p.get('nombreCompleto') or p.get('nombreCorto') or '').strip(),
                'mon': p.get('denominacion') or 'Pesos', 'tea': tea, 'cft': cft or tea,
                'plazo': p.get('plazoMaximoOtorgable'), 'max': p.get('montoMaximoOtorgable'),
                'min': p.get('montoMinimoOtorgable'), 'ing': p.get('ingresoMinimoMensual'),
                'rci': p.get('relacionCuotaIngreso'), 'ben': p.get('beneficiario'),
                'tasa': p.get('tipoTasa'), 'fecha': p.get('fechaInformacion'),
            }
            if 'UVA' in f['linea'].upper() or 'UVI' in f['linea'].upper():
                f['mon'] = 'UVA'
            if f['mon'] == 'Pesos' and tea < 10:   # tasas mal informadas (mensuales cargadas como anuales)
                continue
            k = (f['cod'], f['linea'], f['mon'], f['tea'], f['cft'], f['plazo'], f['ben'])
            if k in vistos:
                continue
            vistos.add(k)
            filas.append(f)
        filas.sort(key=lambda x: x['cft'])
        guardar(archivo, filas)
        estado['fuentes'][archivo] = {'ok': True, 'registros': len(filas)}
    except Exception as e:
        estado['fuentes'][archivo] = {'ok': False, 'error': str(e)[:300]}


def plazos_fijos_uva(res):
    """Plazos fijos UVA (tradicionales y precancelables) en pesos: tasa fija que se suma al ajuste por UVA."""
    try:
        mejores = {}
        for p in res:
            tea = p.get('tasaEfectivaAnualMinima')
            nom = (p.get('nombreCompleto') or '').upper()
            if tea is None or tea < 0 or tea > 30 or not re.search(r'\bBANCO\b', (p.get('descripcionEntidad') or '').upper()):
                continue
            if not any(x in nom for x in ('UVA', 'UVI')) or any(x in nom for x in ('DOLAR', 'DÓLAR', 'U$S', 'USD', 'PROCREAR')):
                continue
            f = {'banco': titulo(p.get('descripcionEntidad')), 'cod': p.get('codigoEntidad'),
                 'linea': (p.get('nombreCompleto') or '').strip(), 'pre': 'PRECANCEL' in nom or 'CANCELACION ANTICIPADA' in nom,
                 'canal': p.get('canalConstitucion'), 'tea': tea, 'dias': p.get('plazoMinimoInvertirDias'),
                 'min': p.get('montoMinimoInvertir'), 'fecha': p.get('fechaInformacion')}
            k = (f['cod'], f['pre'])
            if k not in mejores or f['tea'] > mejores[k]['tea']:
                mejores[k] = f
        filas = sorted(mejores.values(), key=lambda x: -x['tea'])
        if not filas:
            raise RuntimeError('sin líneas UVA')
        guardar('plazos-fijos-uva.json', filas)
        estado['fuentes']['plazos-fijos-uva.json'] = {'ok': True, 'registros': len(filas)}
    except Exception as e:
        estado['fuentes']['plazos-fijos-uva.json'] = {'ok': False, 'error': str(e)[:300]}


def plazos_fijos():
    try:
        res = get('/transparencia/v1.0/PlazosFijos')['results']
        plazos_fijos_uva(res)
        mejores = {}
        for p in res:
            tea = p.get('tasaEfectivaAnualMinima')
            nom = (p.get('nombreCompleto') or '').upper()
            if not tea or tea <= 0 or not re.search(r'\bBANCO\b', (p.get('descripcionEntidad') or '').upper()):
                continue
            if any(x in nom for x in ('UVA', 'UVI', 'PRECANCEL', 'DOLAR', 'DÓLAR', 'U$S', 'USD')):
                continue
            f = {'banco': titulo(p.get('descripcionEntidad')), 'cod': p.get('codigoEntidad'),
                 'linea': (p.get('nombreCompleto') or '').strip(), 'mon': p.get('denominacion'),
                 'canal': p.get('canalConstitucion'), 'tea': tea, 'dias': p.get('plazoMinimoInvertirDias'),
                 'min': p.get('montoMinimoInvertir'), 'fecha': p.get('fechaInformacion')}
            k = (f['cod'], f['canal'])
            if k not in mejores or f['tea'] > mejores[k]['tea']:
                mejores[k] = f
        filas = sorted(mejores.values(), key=lambda x: -x['tea'])
        guardar('plazos-fijos.json', filas)
        estado['fuentes']['plazos-fijos.json'] = {'ok': True, 'registros': len(filas)}
    except Exception as e:
        estado['fuentes']['plazos-fijos.json'] = {'ok': False, 'error': str(e)[:300]}


def sin_tildes(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s or '') if unicodedata.category(c) != 'Mn').lower()


def indices():
    buscar = {'uva': 'unidad de valor adquisitivo', 'cer': 'coeficiente de estabilizacion de referencia',
              'icl': 'contratos de locacion'}
    try:
        lista = get('/estadisticas/v4.0/monetarias?limit=3000')['results']
        out = {}
        for clave, texto in buscar.items():
            v = next((x for x in lista if texto in sin_tildes(x.get('descripcion'))), None)
            if not v:
                continue
            idv = v.get('idVariable')
            hasta = datetime.date.today() + datetime.timedelta(days=40)
            desde = datetime.date.today() - datetime.timedelta(days=400)
            serie = get(f'/estadisticas/v4.0/monetarias/{idv}?desde={desde}&hasta={hasta}&limit=3000')['results']
            # v4 puede devolver [{idVariable, detalle:[{fecha, valor}]}] o directamente [{fecha, valor}]
            puntos = serie[0].get('detalle', serie) if serie and isinstance(serie[0], dict) and 'detalle' in serie[0] else serie
            puntos = sorted([(p['fecha'], p['valor']) for p in puntos if 'fecha' in p and 'valor' in p])
            hoy = datetime.date.today().isoformat()
            pasados = [p for p in puntos if p[0] <= hoy] or puntos
            out[clave] = {'id': idv, 'descripcion': v.get('descripcion'), 'fecha': pasados[-1][0], 'valor': pasados[-1][1],
                          'serie': [{'f': f, 'v': val} for f, val in puntos[-400:]]}
        if not out:
            raise RuntimeError('no se encontraron las variables')
        guardar('indices.json', out)
        estado['fuentes']['indices.json'] = {'ok': True, 'variables': list(out)}
    except Exception as e:
        estado['fuentes']['indices.json'] = {'ok': False, 'error': str(e)[:300]}


prestamos('Personales', 'prestamos-personales.json')
prestamos('Hipotecarios', 'prestamos-hipotecarios.json')
prestamos('Prendarios', 'prestamos-prendarios.json')
plazos_fijos()
indices()
guardar('estado.json', estado)
print(json.dumps(estado, ensure_ascii=False, indent=1))
