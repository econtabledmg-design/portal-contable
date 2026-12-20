"""Placas para Instagram de Estudio DMG (1080x1350).

Uso: python3 tools/instagram.py ig/cola.json
Cada posteo de la cola: {"id","tipo","etiqueta","titulo","grande","texto","pie","caption"}
tipo: dato | tip | vencimiento. Genera ig/<id>.png (se publica en calculosclaros.com.ar/ig/).
"""
import json, sys, pathlib
from PIL import Image, ImageDraw, ImageFont

R = pathlib.Path(__file__).resolve().parent
FONT = str(R / 'fonts' / 'Montserrat.ttf')
W, H = 1080, 1350
NOCHE, AZUL, NARANJA, DORADO, BLANCO = '#0B2545', '#1A4BA8', '#FF6B1A', '#B59A76', '#FFFFFF'
FONDO = {'dato': NOCHE, 'tip': AZUL, 'vencimiento': NOCHE}


def f(size, peso='Bold'):
    ft = ImageFont.truetype(FONT, size)
    try:
        ft.set_variation_by_name(peso)
    except Exception:
        pass
    return ft


def wrap(d, txt, ft, ancho):
    out = []
    for par in txt.split('\n'):
        linea = ''
        for w in par.split():
            prueba = (linea + ' ' + w).strip()
            if d.textlength(prueba, font=ft) <= ancho:
                linea = prueba
            else:
                out.append(linea); linea = w
        out.append(linea)
    return out


def ajustar(d, txt, ancho, max_size, min_size, max_lineas, peso='Bold'):
    s = max_size
    while s > min_size:
        ft = f(s, peso); ls = wrap(d, txt, ft, ancho)
        if len(ls) <= max_lineas and all(d.textlength(l, font=ft) <= ancho for l in ls):
            return ft, ls
        s -= 4
    ft = f(min_size, peso)
    return ft, wrap(d, txt, ft, ancho)


def placa(p, destino):
    img = Image.new('RGB', (W, H), FONDO.get(p.get('tipo'), NOCHE))
    d = ImageDraw.Draw(img)
    M = 90; ancho = W - 2 * M
    # franja naranja superior y logo
    d.rectangle([0, 0, W, 14], fill=NARANJA)
    logo = Image.open(R / 'fonts' / 'logo-oscuro.png').convert('RGBA')
    lw = 440; logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    img.paste(logo, (M - 24, 60), logo)
    y = 60 + logo.height + 50
    # etiqueta
    et = (p.get('etiqueta') or '').upper()
    if et:
        ft = f(30, 'SemiBold'); tw = d.textlength(et, font=ft)
        d.rounded_rectangle([M, y, M + tw + 44, y + 58], radius=29, fill=NARANJA)
        d.text((M + 22, y + 11), et, font=ft, fill=BLANCO)
        y += 100
    # título
    ft, ls = ajustar(d, p['titulo'], ancho, 76, 48, 4)
    for l in ls:
        d.text((M, y), l, font=ft, fill=BLANCO); y += int(ft.size * 1.18)
    y += 30
    # número grande
    if p.get('grande'):
        ft, ls = ajustar(d, p['grande'], ancho, 150, 70, 2, 'ExtraBold')
        for l in ls:
            d.text((M, y), l, font=ft, fill=NARANJA if p.get('tipo') != 'tip' else DORADO); y += int(ft.size * 1.12)
        y += 30
    # texto
    if p.get('texto'):
        ft, ls = ajustar(d, p['texto'], ancho, 42, 30, 9, 'Medium')
        for l in ls:
            d.text((M, y), l, font=ft, fill='#D6DEEC'); y += int(ft.size * 1.4)
    # pie
    d.line([M, H - 170, W - M, H - 170], fill=DORADO, width=2)
    d.text((M, H - 140), p.get('pie') or 'Calculalo gratis en calculosclaros.com.ar', font=f(34, 'SemiBold'), fill=BLANCO)
    d.text((M, H - 88), 'Información orientativa · Link en la bio', font=f(26, 'Medium'), fill=DORADO)
    img.save(destino)


if __name__ == '__main__':
    cola = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'ig/cola.json')
    data = json.loads(cola.read_text(encoding='utf-8'))
    for p in data['posteos']:
        placa(p, cola.parent / f"{p['id']}.png")
        print('ok', p['id'])
