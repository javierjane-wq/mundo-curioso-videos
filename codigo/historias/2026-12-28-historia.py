"""Episodio: "5 misterios que la ciencia resolvió (II)" con Pesqui, una lupa detective con hélice (original).

Datos (verificados el 28-12-2026):
- Círculos submarinos de Japón: en 1995 unos buceadores vieron en el fondo del mar, frente a Japón, un dibujo
  circular perfecto de unos 2 m (7 pies) de diámetro; nadie sabía explicarlo. Lo hace el macho de un pez globo
  de solo unos 12 cm (5 pulgadas), que aletea contra la arena mientras nada; tarda unos 7-9 días; lo hace para
  atraer a las hembras, que ponen los huevos en el centro (Smithsonian Magazine «Pufferfish Create Underwater
  Crop Circles When They Mate»; Scientific American/LiveScience «Pufferfish courtship explains mysterious
  underwater circles»; Kawase et al., Scientific Reports 2013).
- Ojo del Sáhara (estructura de Richat, meseta de Adrar, norte de Mauritania): mide unos 40 km de ancho; al
  principio se pensó que era un cráter de impacto, pero es «una cúpula geológica profundamente erosionada,
  formada por el levantamiento de la roca sobre una intrusión subterránea de material ígneo»; los astronautas
  Ed White y James McDivitt la fotografiaron en la misión Gemini IV (NASA Science / Earth Observatory «Eyeing
  the Richat Structure» 2026 y «The Eye of Sahara»).
- Duendes rojos (sprites): los pilotos, entre otros, contaban haber visto extrañas luces sobre las tormentas,
  pero esos relatos no se tomaban en serio; la primera imagen la captaron por accidente el 6 de julio de 1989
  Robert Franz, Robert Nemzek y John Winckler (Universidad de Minnesota) mientras probaban una cámara de vídeo
  muy sensible apuntada sobre una tormenta; empiezan a unos 75 km y llegan hasta unos 100 km de altura; son un
  brillo rojo fugaz (Guinness World Records «First image of a sprite»; American Scientist «Invisible Lights in
  the Sky»).
- Calamar gigante (el kraken de las leyendas): primeras observaciones de un calamar gigante vivo en su medio:
  a las 9.15 del 30-09-2004, cerca de Chichijima (islas Ogasawara, Japón), uno atacó el calamar de cebo de una
  cámara a 900 m de profundidad; medía más de 8 m de longitud total con los tentáculos largos; se tomaron más
  de 550 fotos en unas 4 horas (Kubodera y Mori, Proc. R. Soc. B 2005; Nature News 28-09-2005; Smithsonian
  Magazine, que lo relaciona con el mito del kraken).
- Papiros de Herculano: cientos de rollos quedaron enterrados por el Vesubio en el 79 d. C. bajo unos 20 m de
  ceniza y se carbonizaron; más de 600 siguen enrollados y sin abrir porque se deshacen. Con tomografía de
  rayos X y una red neuronal (inteligencia artificial) que busca la tinta, en octubre de 2023 Luke Farritor, un
  estudiante de 21 años, leyó la primera palabra de un rollo cerrado: πορφύραc, «púrpura» (Youssef Nader la
  encontró también por su cuenta); en febrero de 2024 Nader, Farritor y Julian Schilliger ganaron el gran
  premio de 700.000 dólares por leer 15 columnas parciales de texto (Scientific American 12-10-2023;
  Universidad de Kentucky, UKNow 12-10-2023 y 05-02-2024).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-28-historia"
TITULO = "5 misterios que la ciencia resolvió"
VOZ = "ef_dora"
VELOCIDAD = 0.96
MUSICA = 59

W, H = 1920, 1080
rng = np.random.default_rng(28)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 600), rng.uniform(2, 4.5), rng.uniform(0, 6)) for _ in range(70)]
NIEVE = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5), rng.uniform(8, 25)) for _ in range(60)]
CENIZA = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 7), rng.uniform(40, 110)) for _ in range(80)]
CONFETI = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.4, 1.0), c) for c in
           ["#ff5a5f", "#ffd23f", "#4fd36b", "#3a8dff", "#c77dff", "#ff8a3d"] * 6]
MANCHAS = [(rng.uniform(-45, 45), rng.uniform(-32, 20), rng.uniform(4, 8)) for _ in range(14)]
DUNAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(60, 160)) for _ in range(46)]


# ================= piezas comunes =================
def cielo(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def nubes(t, y0=150, col="#ffffff", op=1.0, vel=16):
    s = []
    for i, (cx, cy, sc) in enumerate([(250, y0 + 60, 1.2), (900, y0, 0.9), (1600, y0 + 110, 1.0), (1250, y0 + 200, 0.7)]):
        x = (cx + t * vel * (1 + i * 0.25)) % 2300 - 250
        s.append(f"<g transform='translate({x:.0f},{cy}) scale({sc})' opacity='{op:.2f}'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    return "".join(s)


def estrellas(t, op=1.0, ymax=600):
    return "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff8d8' opacity='{op * (0.55 + 0.45 * math.sin(t * 2 + f)):.2f}'/>"
                   for x, y, r, f in ESTRELLAS if y < ymax)


def destellos(cx, cy, k, n=10, r=220, col="#fff6a8"):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for i in range(n):
        a = i / n * 2 * math.pi
        d = r * (0.4 + 0.6 * k)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        e = 18 * (1 - k) + 6
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def flash(k, col="#fff6d0", fuerza=0.6):
    if k <= 0 or k >= 1:
        return ""
    return f"<rect width='{W}' height='{H}' fill='{col}' opacity='{fuerza * (1 - k):.2f}'/>"


def burbujas(t, x, y, n=8, sube=320, tam=1.0, fase=0.0):
    s = []
    for i in range(n):
        k = ((t * 0.9 + i / n + fase) % 1)
        bx = x + 22 * math.sin(t * 3 + i * 1.7) - i * 4
        by = y - k * sube
        r = (5 + (i % 4) * 3) * tam * (0.6 + k)
        s.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{r:.1f}' fill='#d8f3ff' fill-opacity='0.35' stroke='#ffffff' stroke-width='3' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def interrog(x, y, s, op, col="#ffd23f"):
    if op <= 0:
        return ""
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-30 -40 Q-30 -80 0 -80 Q34 -80 34 -46 Q34 -22 8 -12 Q0 -8 0 10' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M-30 -40 Q-30 -80 0 -80 Q34 -80 34 -46 Q34 -22 8 -12 Q0 -8 0 10' fill='none' stroke='{col}' stroke-width='14' stroke-linecap='round'/>"
            f"<circle cx='0' cy='40' r='13' fill='{col}' stroke='{INK}' stroke-width='6'/></g>")


def pesqui(x, y, s, t, ang=0.0, guino=False, mira=(0.0, 0.0), sonrie=0.0, haz=0.0, haz_ang=60.0, dentro="", id_="lp"):
    """Pesqui: lupa detective con hélice. Lente con dos ojos que parpadean, aro dorado, mango de madera y pajarita roja.
    `dentro`: contenido (coordenadas locales, centrado en 0,0) que se ve aumentado dentro de la lente; entonces los
    ojos se suben al aro."""
    parp = 0.12 if (t % 3.6) < 0.13 or guino else 1.0
    hel = abs(math.sin(t * 20))
    mx, my = mira
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if haz > 0.01:
        g.append(f"<defs><linearGradient id='hz{id_}' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.8'/>"
                 "<stop offset='1' stop-color='#fff6c8' stop-opacity='0'/></linearGradient></defs>"
                 f"<path d='M0 -70 L620 -230 L620 230 L0 70 Z' fill='url(#hz{id_})' opacity='{haz:.2f}' transform='rotate({haz_ang:.0f})'/>")
    # hélice
    g.append(f"<line x1='0' y1='-108' x2='0' y2='-150' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
             f"<line x1='0' y1='-108' x2='0' y2='-150' stroke='#9aa3ad' stroke-width='6' stroke-linecap='round'/>"
             f"<ellipse cx='0' cy='-152' rx='{12 + 72 * hel:.0f}' ry='11' fill='#ff8a3d' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='0' cy='-152' r='10' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    # mango
    g.append(f"<g transform='rotate(-38)'>"
             f"<rect x='-20' y='98' width='40' height='150' rx='18' fill='#9a5a2c' stroke='{INK}' stroke-width='{LW}'/>"
             f"<line x1='-12' y1='150' x2='12' y2='150' stroke='#6e3c1c' stroke-width='6' stroke-linecap='round'/>"
             f"<line x1='-12' y1='180' x2='12' y2='180' stroke='#6e3c1c' stroke-width='6' stroke-linecap='round'/>"
             f"<line x1='-12' y1='210' x2='12' y2='210' stroke='#6e3c1c' stroke-width='6' stroke-linecap='round'/>"
             f"<rect x='-26' y='92' width='52' height='26' rx='8' fill='#e0a82e' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M0 104 L-34 86 L-34 124 Z M0 104 L34 86 L34 124 Z' fill='#e8382f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
             f"<circle cx='0' cy='104' r='8' fill='#c81e1a' stroke='{INK}' stroke-width='4'/></g>")
    # lente
    g.append(f"<defs><clipPath id='cl{id_}'><circle r='90'/></clipPath></defs>")
    g.append(f"<circle r='90' fill='#d6f1ff'/>")
    if dentro:
        g.append(f"<g clip-path='url(#cl{id_})'>{dentro}</g>")
    g.append(f"<path d='M-58 -40 Q-40 -66 -8 -72' fill='none' stroke='#ffffff' stroke-width='12' stroke-linecap='round' opacity='0.8'/>")
    # aro
    g.append(f"<circle r='100' fill='none' stroke='{INK}' stroke-width='34'/>"
             f"<circle r='100' fill='none' stroke='#e9b43a' stroke-width='19'/>"
             f"<path d='M-70 -70 A99 99 0 0 1 40 -92' fill='none' stroke='#fff0b0' stroke-width='5' stroke-linecap='round'/>")
    # cara
    if dentro:
        for ex in (-30, 30):
            g.append(f"<circle cx='{ex}' cy='-104' r='17' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                     f"<g transform='translate({ex + 4 * mx:.1f},{-104 + 4 * my:.1f}) scale(1,{parp})'><circle r='8' fill='{INK}'/><circle cx='-3' cy='-3' r='3' fill='#fff'/></g>")
    else:
        for ex in (-32, 32):
            g.append(f"<ellipse cx='{ex}' cy='-12' rx='22' ry='26' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                     f"<g transform='translate({ex + 7 * mx:.1f},{-8 + 7 * my:.1f}) scale(1,{parp})'><circle r='12' fill='{INK}'/><circle cx='-4' cy='-5' r='4.5' fill='#fff'/></g>")
        g.append(f"<ellipse cx='-55' cy='26' rx='13' ry='8' fill='#ff9aa8' opacity='0.7'/><ellipse cx='55' cy='26' rx='13' ry='8' fill='#ff9aa8' opacity='0.7'/>")
        boca = lerp(8, 22, sonrie)
        g.append(f"<path d='M-22 30 Q0 {30 + boca:.0f} 22 30' fill='{'#c8434a' if sonrie > 0.5 else 'none'}' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def mar_fondo(t, p=0.3, id_="mf"):
    top = mix("#3fb4e8", "#0a3c70", p); bot = mix("#1a7fc0", "#041a36", p)
    s = [cielo(id_, top, bot)]
    for i in range(6):
        x = 150 + i * 330 + 60 * math.sin(t * 0.4 + i)
        s.append(f"<path d='M{x - 40:.0f} 0 L{x + 60:.0f} 0 L{x + 260:.0f} {H} L{x + 60:.0f} {H} Z' fill='#ffffff' opacity='{(1 - p) * (0.08 + 0.05 * math.sin(t * 0.7 + i * 2)):.2f}'/>")
    for x, y, r, v in NIEVE:
        yy = (y + t * v) % H
        s.append(f"<circle cx='{x + 12 * math.sin(t * 0.5 + x):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#e8f6ff' opacity='{0.12 + 0.3 * p:.2f}'/>")
    return "".join(s)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


# ================= capítulo 1: círculos del pez globo =================
def pez_globo(x, y, s, t, dirx=1, col="#c99a5a", hembra=False, op=1.0):
    """Pez globo de manchas blancas: cuerpo redondeado pardo con lunares blancos, vientre claro, aletas que baten."""
    a = 14 * math.sin(t * 16)
    parp = 0.15 if (t % 3.1) < 0.12 else 1
    vientre = "#f4ead2"
    lun = "".join(f"<circle cx='{mx:.0f}' cy='{my:.0f}' r='{mr:.1f}' fill='#fdf8ec'/>" for mx, my, mr in MANCHAS)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})' opacity='{op:.2f}'>"
            f"<path d='M-52 0 L-86 {-26 + a * 0.6:.0f} Q-80 0 -86 {26 + a * 0.6:.0f} Z' fill='{mix(col, '#000000', 0.2)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-14 -40 Q2 {-64 - a * 0.3:.0f} 18 -40 Z' fill='{mix(col, '#000000', 0.2)}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M-10 40 Q4 {62 + a * 0.3:.0f} 16 38 Z' fill='{mix(col, '#000000', 0.2)}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='0' rx='58' ry='44' fill='{col}' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-46 18 Q0 46 52 14 Q30 40 0 42 Q-30 40 -46 18 Z' fill='{vientre}'/>"
            f"<g>{lun}</g>"
            f"<ellipse cx='0' cy='0' rx='58' ry='44' fill='none' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M8 6 Q20 {20 + a:.0f} 6 30' fill='{mix(col, '#ffffff', 0.3)}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<circle cx='30' cy='-12' r='13' fill='#fff' stroke='{INK}' stroke-width='5'/>"
            f"<g transform='translate(34,-12) scale(1,{parp})'><circle r='6.5' fill='{INK}'/><circle cx='-2' cy='-2' r='2.5' fill='#fff'/></g>"
            + (f"<path d='M22 -30 l6 -10 l6 10' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>" if hembra else "")
            + f"<path d='M56 4 Q64 6 58 12' fill='#e8a07a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")


def circulo_arena(cx, cy, rx, ry, k, t, brillo=0.0):
    """Nido-dibujo del pez globo visto en perspectiva: surcos radiales que van apareciendo (k de 0 a 1)."""
    s = []
    if brillo > 0:
        s.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx * 1.15:.0f}' ry='{ry * 1.25:.0f}' fill='#fff6c8' opacity='{0.25 * brillo:.2f}'/>")
    s.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx:.0f}' ry='{ry:.0f}' fill='#e9cf9a' opacity='{min(1, k * 3):.2f}'/>")
    n = 36
    vis = int(n * k + 0.999) if k > 0 else 0
    for i in range(vis):
        a = i / n * 2 * math.pi
        x1, y1 = cx + 0.42 * rx * math.cos(a), cy + 0.42 * ry * math.sin(a)
        x2, y2 = cx + 0.98 * rx * math.cos(a), cy + 0.98 * ry * math.sin(a)
        s.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#b48a52' stroke-width='12' stroke-linecap='round'/>")
        a2 = a + math.pi / n
        x1, y1 = cx + 0.44 * rx * math.cos(a2), cy + 0.44 * ry * math.sin(a2)
        x2, y2 = cx + 0.96 * rx * math.cos(a2), cy + 0.96 * ry * math.sin(a2)
        s.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#fbeccb' stroke-width='7' stroke-linecap='round'/>")
    if k > 0.5:
        o = clamp((k - 0.5) * 2)
        for rr in (0.36, 0.26):
            pts = " ".join(f"{cx + rr * rx * (1 + 0.06 * math.sin(j * 1.3)) * math.cos(j / 24 * 2 * math.pi):.0f},"
                           f"{cy + rr * ry * (1 + 0.06 * math.sin(j * 1.3)) * math.sin(j / 24 * 2 * math.pi):.0f}" for j in range(24))
            s.append(f"<polygon points='{pts}' fill='none' stroke='#b48a52' stroke-width='9' opacity='{o:.2f}' stroke-linejoin='round'/>")
        s.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{0.18 * rx:.0f}' ry='{0.18 * ry:.0f}' fill='#f6e7c4' opacity='{o:.2f}'/>")
    if k > 0.9:   # borde festoneado
        o = clamp((k - 0.9) * 10)
        for i in range(n):
            a = (i + 0.5) / n * 2 * math.pi
            s.append(f"<circle cx='{cx + rx * math.cos(a):.0f}' cy='{cy + ry * math.sin(a):.0f}' r='10' fill='#c9a06a' opacity='{o:.2f}'/>")
    return "".join(s)


def buceador(x, y, s, t, op=1.0):
    """Buceador en silueta azul oscuro con linterna."""
    p = 10 * math.sin(t * 3)
    c = "#163552"
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M40 30 L520 200 L520 -60 Z' fill='#fff6c8' opacity='0.16'/>"
            f"<path d='M-150 {-8 + p:.0f} L-230 {-40 + p:.0f} L-225 {10 + p:.0f} Z M-150 {12 - p:.0f} L-235 {20 - p:.0f} L-215 {55 - p:.0f} Z' fill='{c}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<rect x='-160' y='-6' width='120' height='26' rx='13' fill='{c}' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='-70' y='-42' width='90' height='28' rx='14' fill='#e0a82e' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='-20' cy='4' rx='70' ry='34' fill='{c}' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='58' cy='-4' r='28' fill='{c}' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='60' y='-18' width='30' height='22' rx='6' fill='#8fd8ff' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M20 20 L48 40' stroke='{INK}' stroke-width='18' stroke-linecap='round'/><path d='M20 20 L48 40' stroke='{c}' stroke-width='10' stroke-linecap='round'/>"
            f"<rect x='42' y='32' width='22' height='14' rx='4' fill='#ffd23f' stroke='{INK}' stroke-width='4'/></g>")


def suelo_arena(t, y=760):
    return (f"<path d='M0 {y} Q240 {y - 30} 480 {y - 6} T960 {y - 10} T1440 {y} T1920 {y - 14} L1920 1080 L0 1080 Z' fill='#e2c48e' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M0 {y + 140} Q300 {y + 115} 640 {y + 135} T1280 {y + 128} T1920 {y + 140} L1920 1080 L0 1080 Z' fill='#d4b179'/>"
            + "".join(f"<path d='M{120 + i * 260} {y + 60 + (i % 3) * 30} q40 -14 80 0' fill='none' stroke='#c9a46a' stroke-width='6' stroke-linecap='round'/>" for i in range(8))
            + "".join(f"<g transform='translate({x},{y + 20})'><path d='M0 0 Q-10 -60 6 -110 M0 0 Q14 -50 30 -90' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                      f"<path d='M0 0 Q-10 -60 6 -110 M0 0 Q14 -50 30 -90' fill='none' stroke='#4fb36b' stroke-width='7' stroke-linecap='round' transform='rotate({4 * math.sin(t * 1.5 + x)})'/></g>"
                      for x in (90, 1830)))


def esc_circulos(t, dur, m):
    R = m[2] + 2.6   # «¡un pez globo…!»
    s = [mar_fondo(t, 0.35, "mc"), suelo_arena(t, 760)]
    cx, cy, rx, ry = 1040, 860, 520, 150
    k = seg(t, m[1] - 0.5, m[1] + 2.5)                   # el dibujo ya está cuando llegan los buceadores
    k = k if t < R else lerp(0.25, 1.0, seg(t, m[3] - 0.2, m[3] + 5.5))   # al revelar al pez, lo vemos construirlo
    brillo = seg(t, m[2], m[2] + 0.8) * (1 - seg(t, R - 0.5, R))
    s.append(circulo_arena(cx, cy, rx, ry, k, t, brillo))
    # buceador que lo descubre (frases 1-2)
    bu = seg(t, m[1] - 0.6, m[1] + 1.2) * (1 - seg(t, R - 0.6, R))
    if bu > 0:
        s.append(buceador(lerp(2100, 1450, bu), 430 + 10 * math.sin(t * 1.3), 0.95, t, bu))
        s.append(burbujas(t, lerp(2100, 1450, bu) + 60, 400, 6, 300, 0.8))
        s.append(interrog(lerp(2100, 1450, bu) + 30, 300, 0.9, seg(t, m[2], m[2] + 0.5) * bu))
    # el pez constructor (desde la frase 3) da vueltas al borde, levantando arena
    if t > R - 0.4:
        ap = seg(t, R - 0.4, R + 0.6)
        a = (t - R) * 0.9
        fx, fy = cx + 0.86 * rx * math.cos(a), cy - 30 + 0.86 * ry * math.sin(a)
        dirx = -1 if math.sin(a) > 0 else 1
        for i in range(5):
            kk = (t * 1.6 + i / 5) % 1
            s.append(f"<circle cx='{fx - dirx * 40 - dirx * kk * 90:.0f}' cy='{fy + 30 - kk * 40:.0f}' r='{8 + 26 * kk:.0f}' fill='#f2deb0' opacity='{0.6 * (1 - kk) * ap:.2f}'/>")
        s.append(pez_globo(fx, fy, 0.55 * ap, t, dirx))
    # la hembra llega y pone los huevos en el centro (frase 5)
    he = seg(t, m[4] - 0.2, m[4] + 2.0)
    if he > 0:
        hx, hy = lerp(-200, cx - 40, he), lerp(500, cy - 40, he) + 8 * math.sin(t * 3)
        s.append(pez_globo(hx, hy, 0.62, t, 1, "#d8b07a", hembra=True))
        hu = seg(t, m[4] + 1.6, m[4] + 3.0)
        for i in range(int(14 * hu)):
            a = i * 2.4
            s.append(f"<circle cx='{cx + 20 + 50 * math.cos(a) * (0.3 + 0.7 * (i % 3) / 2):.0f}' cy='{cy + 6 + 16 * math.sin(a):.0f}' r='7' fill='#fff6d8' stroke='#c9a06a' stroke-width='3'/>")
        for i in range(4):
            kk = ((t - m[4]) * 0.5 + i / 4) % 1
            s.append(f"<path transform='translate({cx - 120 + i * 80 + 20 * math.sin(i * 2 + t):.0f},{cy - 80 - kk * 260:.0f}) scale(1.2)' d='M0 18 C-30 -6 -22 -30 0 -16 C22 -30 30 -6 0 18 Z' "
                     f"fill='#ff5a8a' stroke='{INK}' stroke-width='5' opacity='{he * (1 - kk):.2f}'/>")
    # Pesqui: observa y, en la frase 3, aumenta al pez con su lente
    zoom = seg(t, R + 0.3, R + 1.3) * (1 - seg(t, m[4] - 0.6, m[4] + 0.2))
    px = lerp(lerp(-250, 380, seg(t, 0, 2.6)), 620, zoom)
    py = lerp(lerp(700, 440, seg(t, 0, 2.6)), 470, zoom) + 14 * math.sin(t * 1.7)
    dentro = ""
    if zoom > 0.05:
        dentro = (f"<rect x='-100' y='-100' width='200' height='200' fill='#e2c48e'/>"
                  f"<rect x='-100' y='-100' width='200' height='70' fill='#2a8cc8'/>"
                  + pez_globo(0, 10, 1.15, t, 1))
    s.append(pesqui(px, py, 0.95 + 0.6 * zoom, t, ang=6 * math.sin(t * 1.3), mira=(0.6, 0.5), dentro=dentro,
                    sonrie=seg(t, m[4], m[4] + 1), id_="c1"))
    if zoom > 0.05:
        s.append(f"<path d='M{px + 100:.0f} {py + 60:.0f} L{1040 + 0.86 * 520 * math.cos((t - R) * 0.9) - 40:.0f} {800 + 0.86 * 150 * math.sin((t - R) * 0.9):.0f}' "
                 f"stroke='#fff6c8' stroke-width='6' stroke-dasharray='14 12' opacity='{0.7 * zoom:.2f}'/>")
    s.append(destellos(px, py, seg(t, R + 0.4, R + 2.0), 12, 260))
    s.append(burbujas(t, px - 60, py - 40, 5, 240, 0.7))
    return "".join(s)


# ================= capítulo 2: el Ojo del Sáhara =================
ANILLOS = ["#8a5b3c", "#e4b878", "#5f5872", "#d29c5e", "#7a4e34", "#efc98c", "#6b6584", "#c98d52", "#f2d6a0"]


def ojo_sahara(cx, cy, r, k, t, brillo=0.0):
    """Estructura de Richat vista desde arriba: anillos concéntricos algo irregulares."""
    s = []
    if brillo > 0:
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{r * 1.2:.0f}' fill='#fff6c8' opacity='{0.25 * brillo:.2f}'/>")
    n = len(ANILLOS)
    for i, c in enumerate(ANILLOS):
        rr = r * (1 - i / n) * k
        if rr < 2:
            continue
        pts = " ".join(f"{cx + rr * (1 + 0.05 * math.sin(j * 0.7 + i) + 0.03 * math.sin(j * 2.1)) * math.cos(j / 40 * 2 * math.pi):.0f},"
                       f"{cy + rr * 0.94 * (1 + 0.05 * math.sin(j * 0.7 + i) + 0.03 * math.sin(j * 2.1)) * math.sin(j / 40 * 2 * math.pi):.0f}" for j in range(40))
        s.append(f"<polygon points='{pts}' fill='{c}' stroke='{INK}' stroke-width='{6 if i == 0 else 3}' stroke-linejoin='round'/>")
    return "".join(s)


def desierto_arriba(t):
    s = [cielo("ds", "#f0cf8a", "#e2b06a")]
    for x, y, r in DUNAS:
        s.append(f"<path d='M{x - r:.0f} {y:.0f} Q{x:.0f} {y - r * 0.35:.0f} {x + r:.0f} {y:.0f}' fill='none' stroke='#c99456' stroke-width='6' stroke-linecap='round' opacity='0.6'/>")
    return "".join(s)


def nube_sombra(t, i, y):
    x = (300 + i * 700 + t * 40) % 2400 - 250
    return (f"<ellipse cx='{x + 60:.0f}' cy='{y + 120:.0f}' rx='150' ry='40' fill='#000' opacity='0.12'/>"
            f"<g transform='translate({x:.0f},{y}) scale(1.1)'><path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.92'/></g>")


def meteorito(x, y, s, op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 -40 L-320 -200 L-300 -150 L-380 -150 L0 40 Z' fill='#ffb13d' opacity='0.75'/>"
            f"<path d='M0 -22 L-220 -130 L-200 -90 L0 22 Z' fill='#fff1a8' opacity='0.85'/>"
            f"<circle r='46' fill='#7a5a48' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='-14' cy='-10' r='11' fill='#5a3e30'/><circle cx='16' cy='14' r='8' fill='#5a3e30'/></g>")


def corte_capas(t, b, cut, magma):
    """Vista de lado: capas de roca que se abomban (b) y la erosión que las rebaja hasta la línea `cut`."""
    s = [cielo("cc", "#7fd3ff", "#e3f7ff"),
         f"<circle cx='1650' cy='200' r='70' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>"]
    xs = list(range(-20, 1960, 40))
    capa_col = ["#e4b878", "#8a5b3c", "#d29c5e", "#5f5872", "#efc98c", "#7a4e34", "#c98d52"]
    s.append(f"<defs><clipPath id='ccorte'><rect x='0' y='{cut:.0f}' width='{W}' height='{H}'/></clipPath></defs>")
    s.append("<g clip-path='url(#ccorte)'>")
    for i in range(len(capa_col)):
        base = 560 + i * 70
        def yy(x):
            return base - 240 * b * (1 - i * 0.06) * math.exp(-((x - 960) / 330) ** 2)
        d = "M-20 1080 " + " ".join(f"L{x} {yy(x):.0f}" for x in xs) + " L1960 1080 Z"
        s.append(f"<path d='{d}' fill='{capa_col[i]}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    if magma > 0:
        s.append(f"<ellipse cx='960' cy='{1060 - 160 * magma:.0f}' rx='{300 * magma:.0f}' ry='{150 * magma:.0f}' fill='#ff7a2a' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<ellipse cx='960' cy='{1060 - 160 * magma:.0f}' rx='{200 * magma:.0f}' ry='{90 * magma:.0f}' fill='#ffd23f' opacity='{0.6 + 0.2 * math.sin(t * 6):.2f}'/>")
    s.append("</g>")
    if cut > 300:
        s.append(f"<line x1='0' y1='{cut:.0f}' x2='{W}' y2='{cut:.0f}' stroke='{INK}' stroke-width='{LW}' opacity='{clamp((cut - 300) / 40):.2f}'/>")
    return "".join(s)


def esc_ojo(t, dur, m):
    lado = seg(t, m[4] - 0.3, m[4] + 0.3) * (1 - seg(t, m[5] + 5.2, m[5] + 5.8))
    if lado < 0.5:
        s = [desierto_arriba(t)]
        k = seg(t, m[1] - 0.3, m[1] + 2.2)
        zoom = 1 + 0.12 * seg(t, m[2], m[2] + 3)
        ojo = ojo_sahara(1060, 600, 340 * zoom, k, t, brillo=seg(t, m[2], m[2] + 1) * (1 - seg(t, m[3], m[3] + 1)) + seg(t, m[5] + 5.2, m[5] + 6))
        s.append(ojo)
        for i in range(3):
            s.append(nube_sombra(t, i, 300 + i * 220))
        # el meteorito que «todos imaginaban» (frase 3), y la gran cruz cuando resulta que no
        me = seg(t, m[3] + 0.4, m[3] + 2.6)
        if t > m[3] + 0.2 and lado < 0.5:
            mx_, my_ = lerp(2100, 1180, me), lerp(-150, 520, me)
            s.append(meteorito(mx_, my_, 0.9, 1 - seg(t, m[4] - 0.4, m[4])))
        s.append(pesqui(380 + 30 * math.sin(t * 0.8), 360 + 16 * math.sin(t * 1.6), 0.9, t, ang=10, mira=(0.8, 0.5),
                        sonrie=seg(t, m[5] + 5.3, m[5] + 6), id_="c2"))
        s.append(destellos(1060, 600, seg(t, m[2] + 0.2, m[2] + 2), 14, 420))
        s.append(destellos(1060, 600, seg(t, m[5] + 5.4, m[5] + 7), 14, 420))
    else:
        b = seg(t, m[4] + 0.6, m[4] + 3.0)
        cut = lerp(150, 545, seg(t, m[5] + 0.3, m[5] + 4.5))
        magma = seg(t, m[4] + 0.2, m[4] + 2.0)
        s = [corte_capas(t, b, cut, magma)]
        # flechas de empuje desde abajo
        em = seg(t, m[4] + 0.2, m[4] + 0.8) * (1 - seg(t, m[5], m[5] + 0.6))
        for i, ax in enumerate((760, 960, 1160)):
            ay = 860 - 40 * ((t * 1.2 + i * 0.3) % 1)
            s.append(f"<g transform='translate({ax},{ay:.0f})' opacity='{em:.2f}'><rect x='-20' y='0' width='40' height='90' fill='#ff7a2a' stroke='{INK}' stroke-width='6'/>"
                     f"<path d='M-48 4 L48 4 L0 -60 Z' fill='#ff7a2a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
        # viento y lluvia que desgastan (frase 5)
        er = seg(t, m[5], m[5] + 0.6) * (1 - seg(t, m[5] + 4.6, m[5] + 5.2))
        if er > 0:
            for i in range(5):
                kx = (t * 500 + i * 400) % 2200 - 200
                yv = cut - 60 - (i % 3) * 40
                s.append(f"<path d='M{kx:.0f} {yv:.0f} q60 -30 120 0 t120 0' fill='none' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='{er:.2f}'/>")
            for i in range(26):
                rx_ = 400 + (i * 97) % 1100
                ry_ = (t * 700 + i * 53) % max(1, cut) if cut > 10 else 0
                s.append(f"<line x1='{rx_}' y1='{ry_:.0f}' x2='{rx_ - 8}' y2='{ry_ + 30:.0f}' stroke='#5ab0ff' stroke-width='5' stroke-linecap='round' opacity='{0.8 * er:.2f}'/>")
            for i in range(8):
                kk = (t * 0.8 + i / 8) % 1
                s.append(f"<circle cx='{760 + i * 55 + kk * 300:.0f}' cy='{cut - 10 - kk * 60:.0f}' r='{6 + 10 * kk:.0f}' fill='#e4b878' opacity='{er * (1 - kk):.2f}'/>")
        s.append(pesqui(430, 330 + 14 * math.sin(t * 1.6), 0.8, t, mira=(1, 0.4), id_="c2b"))
    s.append(flash(seg(t, m[4] - 0.3, m[4] + 0.4), "#ffffff", 0.5))
    s.append(flash(seg(t, m[5] + 5.2, m[5] + 5.9), "#ffffff", 0.5))
    return "".join(s)


# ================= capítulo 3: duendes rojos =================
def nube_tormenta(x, y, s, t, rayo=0.0):
    col = mix("#3a3f66", "#c8c8ff", rayo)
    sombra = mix("#262a48", "#8f90c8", rayo)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-420 160 Q-440 60 -330 40 Q-320 -60 -200 -50 Q-150 -150 -20 -120 Q60 -200 170 -130 Q300 -150 330 -40 Q450 -20 430 160 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-380 160 Q-360 90 -260 100 Q-200 40 -100 80 Q0 20 100 70 Q220 30 300 90 Q400 90 400 160 Z' fill='{sombra}'/>"
            f"<path d='M-150 -120 Q-40 -230 120 -175 Q300 -200 380 -150 Q240 -140 160 -120 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def rayo_zig(x, y, largo, op):
    if op <= 0:
        return ""
    d = f"M{x} {y} l-30 {largo * 0.3:.0f} l40 0 l-40 {largo * 0.35:.0f} l36 0 l-50 {largo * 0.35:.0f}"
    return (f"<path d='{d}' fill='none' stroke='#fff7a8' stroke-width='18' stroke-linejoin='round' opacity='{op * 0.5:.2f}'/>"
            f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='7' stroke-linejoin='round' opacity='{op:.2f}'/>")


def duende(x, y, s, k, t):
    """Duende rojo (sprite): copa roja brillante con tentáculos que cuelgan, azulados abajo."""
    if k <= 0:
        return ""
    w = 1 + 0.04 * math.sin(t * 20)
    s_ = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s * w:.2f},{s:.2f})' opacity='{k:.2f}'>",
          "<defs><radialGradient id='dg'><stop offset='0' stop-color='#ff6b7a' stop-opacity='0.9'/><stop offset='1' stop-color='#ff2a4a' stop-opacity='0'/></radialGradient>"
          "<linearGradient id='dt' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ff3b5c'/><stop offset='0.6' stop-color='#c0306a'/><stop offset='1' stop-color='#5a6bff' stop-opacity='0.2'/></linearGradient></defs>",
          "<ellipse cx='0' cy='40' rx='330' ry='230' fill='url(#dg)'/>"]
    for i in range(9):
        dx = -160 + i * 40
        L = 260 + 60 * math.sin(i * 1.7)
        cw = 9 + 4 * (i % 3)
        s_.append(f"<path d='M{dx} 20 Q{dx + 14 * math.sin(t * 3 + i):.0f} {L / 2:.0f} {dx * 0.6:.0f} {L:.0f}' fill='none' stroke='url(#dt)' stroke-width='{cw}' stroke-linecap='round'/>")
    s_.append("<path d='M-200 20 Q-190 -90 0 -100 Q190 -90 200 20 Q100 50 0 40 Q-100 50 -200 20 Z' fill='#ff3b5c' opacity='0.9'/>"
              "<path d='M-130 0 Q-110 -60 0 -66 Q110 -60 130 0 Q60 16 0 12 Q-60 16 -130 0 Z' fill='#ffb3c0' opacity='0.8'/>")
    s_.append("</g>")
    return "".join(s_)


def avion(x, y, s, op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-40 0 L-90 -60 L-50 -60 L30 0 Z' fill='#cfd8e6' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-160 -10 L-190 -60 L-160 -60 L-120 -12 Z' fill='#e62117' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<rect x='-180' y='-22' width='330' height='44' rx='22' fill='#f2f5fa' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M120 -16 Q160 -14 168 0 Q160 14 120 16 Z' fill='#f2f5fa' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M122 -12 Q148 -10 156 -2 L122 -2 Z' fill='#8fd8ff' stroke='{INK}' stroke-width='4'/>"
            + "".join(f"<circle cx='{-120 + i * 34}' cy='-4' r='6' fill='#8fd8ff' stroke='{INK}' stroke-width='3'/>" for i in range(7))
            + f"<path d='M-30 6 L-80 70 L-40 70 L40 6 Z' fill='#cfd8e6' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<circle cx='165' cy='0' r='5' fill='#ff4444'/></g>")


def camara_tripode(x, y, s, rec=0.0, t=0.0):
    luz = "#ff2a2a" if rec > 0 and (t * 2) % 1 < 0.6 else "#5a1a1a"
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M0 0 L-60 150 M0 0 L60 150 M0 0 L0 160' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
            f"<path d='M0 0 L-60 150 M0 0 L60 150 M0 0 L0 160' stroke='#9aa3ad' stroke-width='5' stroke-linecap='round'/>"
            f"<g transform='rotate(-20)'><rect x='-80' y='-80' width='140' height='90' rx='14' fill='#3a4250' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='56' y='-50' width='50' height='50' rx='8' fill='#5a6474' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='108' cy='-25' r='22' fill='#8fd8ff' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='-40' cy='-40' r='10' fill='{luz}' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='-45' cy='-122' r='42' fill='#3a4250' stroke='{INK}' stroke-width='7'/><circle cx='-45' cy='-122' r='12' fill='#9aa3ad'/>"
            f"<circle cx='30' cy='-118' r='36' fill='#3a4250' stroke='{INK}' stroke-width='7'/><circle cx='30' cy='-118' r='10' fill='#9aa3ad'/></g></g>")


def esc_duendes(t, dur, m):
    s = [cielo("cd", "#05081f", "#272a62"), estrellas(t, 1.0, 650),
         f"<circle cx='300' cy='180' r='60' fill='#f4f0d8' stroke='{INK}' stroke-width='{LW}'/><circle cx='322' cy='164' r='52' fill='#05081f' opacity='0.0'/>"]
    rayo = max(0.0, math.sin(t * 2.3) ** 30) + max(0.0, math.sin(t * 1.7 + 1) ** 40)
    rayo = clamp(rayo)
    s.append(nube_tormenta(1350, 820, 1.25, t, rayo * 0.5))
    s.append(nube_tormenta(700, 900, 0.9, t, rayo * 0.3))
    s.append(rayo_zig(1300, 900, 180, rayo))
    # destello rojo pequeño que ven los pilotos (frase 1)
    p1 = seg(t, m[1] + 0.8, m[1] + 1.1) * (1 - seg(t, m[1] + 1.3, m[1] + 2.0))
    s.append(duende(1500, 470, 0.45, p1 * 0.8, t))
    # avión con pilotos (frases 0-1)
    av = seg(t, 0, m[2])
    if t < m[2] + 1.5:
        s.append(avion(lerp(-300, 900, av), 430 + 8 * math.sin(t * 1.4), 0.9, 1 - seg(t, m[2] + 0.5, m[2] + 1.5)))
        s.append(interrog(lerp(-300, 900, av) + 120, 320, 0.8, seg(t, m[1] + 1.2, m[1] + 1.8) * (1 - seg(t, m[2] - 0.5, m[2]))))
    # colina con la cámara de Minnesota (frase 2)
    ca = seg(t, m[2] - 0.4, m[2] + 1.0)
    s.append(f"<path d='M-20 1080 L-20 {lerp(1100, 820, ca):.0f} Q200 {lerp(1100, 760, ca):.0f} 560 {lerp(1100, 860, ca):.0f} L620 1080 Z' fill='#1c2438' stroke='{INK}' stroke-width='{LW}'/>")
    if ca > 0:
        rec = seg(t, m[3] - 0.2, m[3] + 0.2)
        s.append(camara_tripode(300, lerp(1200, 640, ca), 1.0, rec, t))
        if rec > 0:
            s.append(f"<path d='M380 590 L1380 230 L1650 470 Z' fill='#fff6c8' opacity='{0.10 * rec:.2f}'/>")
    # el gran duende rojo (frase 3) y sus réplicas
    g = seg(t, m[3] + 0.1, m[3] + 0.8)
    g = g * (0.75 + 0.25 * math.sin(t * 7)) if t < m[4] + 2 else 0.85 * max(0.0, math.sin((t - m[4]) * 1.6)) ** 2
    s.append(duende(1480, 360, 1.05, g, t))
    s.append(flash(seg(t, m[3] + 0.1, m[3] + 0.7), "#ff8a9a", 0.4))
    s.append(destellos(1480, 360, seg(t, m[3] + 0.3, m[3] + 2.0), 12, 340, "#ffb3c0"))
    # regla de altura (frase 4)
    al = seg(t, m[4] - 0.2, m[4] + 0.8)
    if al > 0:
        bx, y0, y1 = 1830, 900, 250
        s.append(f"<g opacity='{al:.2f}'><line x1='{bx}' y1='{y0}' x2='{bx}' y2='{y1}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<line x1='{bx}' y1='{y0}' x2='{bx}' y2='{lerp(y0, y1, al):.0f}' stroke='#ffd23f' stroke-width='8' stroke-linecap='round'/>"
                 + "".join(f"<line x1='{bx - 22}' y1='{y0 - i * 65}' x2='{bx + 22}' y2='{y0 - i * 65}' stroke='#ffffff' stroke-width='5'/>" for i in range(11))
                 + f"<circle cx='{bx}' cy='{y1}' r='22' fill='#ff3b5c' stroke='{INK}' stroke-width='6'/>"
                 + avion(bx - 70, y0 - 65, 0.25) + "</g>")
    s.append(pesqui(lerp(-200, 560, seg(t, 0.3, 3)) + lerp(0, 120, seg(t, m[2], m[2] + 2)), lerp(600, 320, seg(t, 0.3, 3)) + 18 * math.sin(t * 1.5), 0.85, t,
                    mira=(0.9, -0.2) if t > m[3] else (0.8, 0.4), sonrie=seg(t, m[3] + 0.5, m[3] + 1.5), id_="c3"))
    return "".join(s)


# ================= capítulo 4: el kraken =================
def calamar(x, y, s, t, col="#c8573c", agarre=None, op=1.0):
    """Calamar gigante: manto largo y puntiagudo con aletas, gran ojo, 8 brazos y 2 tentáculos largos con mazas.
    Mira a la izquierda. `agarre` = punto local (x,y) que abrazan los tentáculos."""
    osc = mix(col, "#000000", 0.3)
    parp = 0.15 if (t % 4.2) < 0.14 else 1
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    # aletas y manto
    g.append(f"<path d='M470 0 L560 -110 L620 0 L560 110 Z' fill='{osc}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M0 -70 Q260 -95 600 0 Q260 95 0 70 Q-30 0 0 -70 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i in range(7):
        g.append(f"<circle cx='{80 + i * 60}' cy='{-20 + 30 * math.sin(i * 1.9):.0f}' r='{7 + i % 3 * 2}' fill='{osc}' opacity='0.7'/>")
    # brazos
    for i in range(8):
        yy = -50 + i * 14
        L = 330 - abs(i - 3.5) * 22
        o = 30 * math.sin(t * 2 + i)
        d = f"M-60 {yy} Q{-60 - L * 0.5:.0f} {yy + o:.0f} {-60 - L:.0f} {yy * 1.6 - o * 0.6:.0f}"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>"
                 f"<path d='{d}' fill='none' stroke='{col if i % 2 else osc}' stroke-width='19' stroke-linecap='round'/>")
    # tentáculos largos
    for sgn in (-1, 1):
        if agarre:
            ax, ay = agarre
            ex, ey = ax + 20, ay + sgn * 26
            c1 = (-300, sgn * 160 + 20 * math.sin(t * 2))
        else:
            ex, ey = -760 + 40 * math.sin(t * 1.3 + sgn), sgn * 120 + 40 * math.sin(t * 1.7 + sgn)
            c1 = (-420, sgn * 200)
        d = f"M-60 {sgn * 10} Q{c1[0]:.0f} {c1[1]:.0f} {ex:.0f} {ey:.0f}"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
                 f"<path d='{d}' fill='none' stroke='{col}' stroke-width='12' stroke-linecap='round'/>"
                 f"<ellipse cx='{ex:.0f}' cy='{ey:.0f}' rx='40' ry='20' fill='{col}' stroke='{INK}' stroke-width='7'/>"
                 + "".join(f"<circle cx='{ex - 22 + j * 15:.0f}' cy='{ey:.0f}' r='5' fill='#ffd9c8'/>" for j in range(4)))
    # cabeza y ojo
    g.append(f"<ellipse cx='-30' cy='0' rx='80' ry='62' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='-40' cy='-6' r='40' fill='#f6f2e0' stroke='{INK}' stroke-width='7'/>"
             f"<g transform='translate(-48,-6) scale(1,{parp})'><circle r='22' fill='#1a1a2a'/><circle cx='-7' cy='-8' r='8' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def barco_leyenda(cx, cy, r, t, op):
    """Viñeta de la leyenda: barco de vela atacado por un monstruo de tentáculos, en tonos sepia."""
    if op <= 0:
        return ""
    s = [f"<g opacity='{op:.2f}'><defs><clipPath id='cleg'><circle cx='{cx}' cy='{cy}' r='{r}'/></clipPath></defs>",
         f"<circle cx='{cx}' cy='{cy}' r='{r + 10}' fill='#fff6e0' stroke='{INK}' stroke-width='{LW}'/>",
         f"<g clip-path='url(#cleg)'><rect x='{cx - r}' y='{cy - r}' width='{2 * r}' height='{2 * r}' fill='#f0d9a8'/>",
         f"<rect x='{cx - r}' y='{cy + 40}' width='{2 * r}' height='{r}' fill='#b88a54'/>"]
    b = 6 * math.sin(t * 2)
    s.append(f"<g transform='translate({cx},{cy + 30}) rotate({b:.1f})'>"
             f"<path d='M-110 0 L110 0 L80 50 L-80 50 Z' fill='#7a4e2c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<line x1='-20' y1='0' x2='-20' y2='-150' stroke='{INK}' stroke-width='8'/><line x1='40' y1='0' x2='40' y2='-120' stroke='{INK}' stroke-width='8'/>"
             f"<path d='M-20 -140 Q20 -110 -20 -40 Z' fill='#fbf0d6' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M40 -110 Q76 -86 40 -30 Z' fill='#fbf0d6' stroke='{INK}' stroke-width='5'/></g>")
    for i, (bx, ph) in enumerate(((-150, 0), (-70, 1.3), (120, 2.1), (170, 0.7))):
        h = 150 + 30 * math.sin(t * 2 + ph)
        d = f"M{cx + bx} {cy + 120} Q{cx + bx + 40 * math.sin(t + ph):.0f} {cy + 120 - h * 0.6:.0f} {cx + bx * 0.6:.0f} {cy + 120 - h:.0f} q-30 -20 -10 -40"
        s.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
                 f"<path d='{d}' fill='none' stroke='#8a5a3a' stroke-width='15' stroke-linecap='round'/>")
    s.append(f"<path d='M{cx - r} {cy + 40} " + " ".join(f"q30 -18 60 0" for _ in range(int(2 * r / 60) + 1)) + "' fill='none' stroke='#fff6e0' stroke-width='7'/>")
    s.append("</g>")
    for i in range(3):
        s.append(f"<circle cx='{cx - r * 0.75 - 40 - i * 34}' cy='{cy + r * 0.6 + i * 34}' r='{18 - i * 5}' fill='#fff6e0' stroke='{INK}' stroke-width='5'/>")
    s.append("</g>")
    return "".join(s)


def camara_cebo(x, y, s, t, fl=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<line x1='0' y1='-900' x2='0' y2='-40' stroke='#e8f0ff' stroke-width='5' opacity='0.8'/>"
            f"<rect x='-55' y='-50' width='110' height='90' rx='14' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='0' cy='-5' r='26' fill='#3a4250' stroke='{INK}' stroke-width='6'/><circle cx='0' cy='-5' r='12' fill='#8fd8ff'/>"
            f"<rect x='22' y='-44' width='26' height='16' rx='4' fill='{mix('#c9ced6', '#ffffff', fl)}' stroke='{INK}' stroke-width='4'/>"
            + (f"<circle cx='35' cy='-36' r='{60 + 160 * fl:.0f}' fill='#ffffff' opacity='{0.6 * fl:.2f}'/>" if fl > 0 else "")
            + f"<line x1='0' y1='40' x2='0' y2='150' stroke='#e8f0ff' stroke-width='4' opacity='0.8'/>"
            f"<g transform='translate(0,190) rotate(90)'><path d='M-40 0 Q0 -18 40 0 Q0 18 -40 0 Z' fill='#f2b49a' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M40 0 L70 -14 M40 0 L72 0 M40 0 L70 14' stroke='#f2b49a' stroke-width='6' stroke-linecap='round'/>"
            f"<path d='M-40 0 L-56 -14 L-56 14 Z' fill='#f2b49a' stroke='{INK}' stroke-width='4'/></g></g>")


def esc_kraken(t, dur, m):
    s = [mar_fondo(t, 0.92, "mk"), f"<rect width='{W}' height='{H}' fill='#000' opacity='0.25'/>"]
    # viñeta de la leyenda (frases 1-2)
    le = seg(t, m[1] - 0.3, m[1] + 0.6) * (1 - seg(t, m[3] - 0.6, m[3] + 0.1))
    s.append(barco_leyenda(1180, 520, 240, t, le))
    # cámara con cebo que baja (frase 3)
    ba = seg(t, m[3] + 0.3, m[3] + 3.5)
    camx, camy = 1000, lerp(-300, 420, ba)
    # flashes de fotos (frase 4 en adelante)
    fl = 0.0
    if t > m[4] + 0.6:
        fase = (t - m[4] - 0.6) % 0.7
        fl = max(0.0, 1 - fase / 0.25) * (1 - seg(t, m[5] + 0.5, m[5] + 1.5))
    # el calamar gigante: llega en la frase 4 desde la derecha
    ll = seg(t, m[4] - 0.5, m[4] + 1.0)
    if t > m[4] - 0.6 and ba > 0:
        rev = clamp(0.25 + 0.75 * seg(t, m[4] + 0.6, m[4] + 2.5) + 0.3 * fl)
        col = mix("#3a1e2a", "#d0583c", rev)
        se = seg(t, m[5] + 0.5, m[5] + 3.5)
        sx = lerp(2500, 1330, ll) + lerp(0, 800, se)
        sy = 600 + 14 * math.sin(t * 1.2)
        agarre = (camx - sx + 70, camy + 190 - sy) if se < 0.05 else None
        if ll > 0:
            s.append(calamar(sx, sy, 1.0, t, col, agarre))
    if ba > 0:
        s.append(camara_cebo(camx, camy, 1.0, t, fl))
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.25 * fl:.2f}'/>")
    s.append(destellos(1300, 560, seg(t, m[4] + 0.6, m[4] + 2.4), 14, 420))
    # Pesqui ilumina con su lente
    pmira = (0.9, 0.2) if t < m[5] + 0.5 else (0.2, -1.0)
    s.append(pesqui(lerp(-250, 380, seg(t, 0, 2.6)), lerp(700, 500, seg(t, 0, 2.6)) + 16 * math.sin(t * 1.3), 0.85, t, ang=5 * math.sin(t), mira=pmira,
                    haz=0.7 * (1 - le), haz_ang=8, sonrie=seg(t, m[4] + 1.5, m[4] + 2.5) * (1 - seg(t, m[5], m[5] + 0.6)), id_="c4"))
    s.append(burbujas(t, 300, 420, 6, 300, 0.8))
    return "".join(s)


# ================= capítulo 5: los papiros de Herculano =================
def vesubio(t, erup):
    s = [f"<path d='M300 760 L820 300 L960 330 L1100 300 L1620 760 Z' fill='#6a5a52' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M820 300 L960 330 L1100 300 L1050 380 L960 360 L880 390 Z' fill='#4a3e3a'/>"]
    if erup > 0:
        for i in range(14):
            k = ((t * 0.25 + i / 14) % 1)
            cx = 960 + 120 * math.sin(i * 2.1 + k * 3) * k
            cy = 300 - k * 420 * erup
            r = 50 + k * 160
            s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r * erup:.0f}' fill='{mix('#6a6066', '#3a3236', k)}' stroke='{INK}' stroke-width='5' opacity='{0.95 * (1 - k * 0.5):.2f}'/>")
        s.append(f"<path d='M850 310 Q960 260 1070 310 L1040 330 Q960 300 880 330 Z' fill='#ff7a2a' opacity='{erup:.2f}'/>")
        for i, (dx, ln) in enumerate(((-60, 220), (40, 300), (100, 180))):
            s.append(f"<path d='M{960 + dx} 330 Q{960 + dx * 2.2:.0f} {330 + ln * 0.5:.0f} {960 + dx * 3:.0f} {330 + ln}' fill='none' stroke='#ff7a2a' stroke-width='14' stroke-linecap='round' opacity='{erup:.2f}'/>")
    return "".join(s)


def villa(x, y, s, ceniza=0.0):
    pared = mix("#f2e2c4", "#8a8088", ceniza)
    techo = mix("#c0573a", "#6a6068", ceniza)
    s_ = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>",
          f"<rect x='-300' y='-150' width='600' height='170' fill='{pared}' stroke='{INK}' stroke-width='{LW}'/>",
          f"<path d='M-340 -150 L0 -260 L340 -150 Z' fill='{techo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"]
    for i in range(6):
        cx = -250 + i * 100
        s_.append(f"<rect x='{cx - 18}' y='-150' width='36' height='170' fill='{mix('#ffffff', '#9a909a', ceniza)}' stroke='{INK}' stroke-width='6'/>")
    s_.append(f"<rect x='-340' y='20' width='680' height='30' fill='{mix('#d8c8a8', '#7a7078', ceniza)}' stroke='{INK}' stroke-width='7'/></g>")
    return "".join(s_)


def rollo(x, y, s, carbon=0.0, ang=0.0, roto=0.0, t=0.0):
    """Rollo de papiro tumbado; carbon=1 lo convierte en un tronquito negro y agrietado."""
    c = mix("#e8d3a0", "#2b2523", carbon)
    c2 = mix("#c9ae74", "#171312", carbon)
    s_ = [f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>",
          f"<rect x='-200' y='-55' width='400' height='110' rx='{10 + 30 * carbon:.0f}' fill='{c}' stroke='{INK}' stroke-width='{LW}'/>",
          f"<path d='M-200 -20 Q0 -8 200 -20' fill='none' stroke='{c2}' stroke-width='6'/>"
          f"<path d='M-200 22 Q0 34 200 22' fill='none' stroke='{c2}' stroke-width='6'/>",
          f"<ellipse cx='200' cy='0' rx='30' ry='55' fill='{c2}' stroke='{INK}' stroke-width='{LW}'/>"]
    for r in (40, 28, 16):
        s_.append(f"<ellipse cx='200' cy='0' rx='{r * 0.55:.0f}' ry='{r}' fill='none' stroke='{c}' stroke-width='4'/>")
    if carbon > 0.5:
        o = clamp((carbon - 0.5) * 2)
        s_.append(f"<path d='M-150 -55 l20 40 l-15 30 M-40 55 l15 -35 l25 -10 M80 -55 l-10 30 l20 25' fill='none' stroke='#5a4a44' stroke-width='5' opacity='{o:.2f}'/>")
        s_.append(f"<path d='M-200 -55 L-180 -64 L-150 -52 L-110 -63 L-70 -54 L-20 -65 L30 -53 L90 -64 L140 -54 L200 -60' fill='none' stroke='{INK}' stroke-width='6' opacity='{o:.2f}'/>")
    if roto > 0:
        for i in range(10):
            k = clamp(roto * 1.4 - i * 0.04)
            px = -180 + i * 36
            s_.append(f"<path d='M{px} {55 + k * 260:.0f} l18 -8 l10 16 l-20 8 Z' fill='#2b2523' stroke='{INK}' stroke-width='3' "
                      f"transform='rotate({k * 200 + i * 30:.0f},{px},{55 + k * 260:.0f})' opacity='{1 - k:.2f}'/>")
    s_.append("</g>")
    return "".join(s_)


def pantalla(x, y, w, h, letras, palabra, columnas):
    """Monitor con la hoja «desenrollada» virtualmente: van apareciendo líneas de tinta (garabatos, sin texto real)."""
    s = [f"<rect x='{x - 20}' y='{y - 20}' width='{w + 40}' height='{h + 40}' rx='22' fill='#2c3340' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8' fill='#141a24'/>",
         f"<rect x='{x + 20}' y='{y + 20}' width='{w - 40}' height='{h - 40}' rx='6' fill='#3a3230'/>",
         f"<rect x='{x + w / 2 - 30}' y='{y + h + 20}' width='60' height='40' fill='#2c3340' stroke='{INK}' stroke-width='6'/>",
         f"<rect x='{x + w / 2 - 110}' y='{y + h + 56}' width='220' height='22' rx='10' fill='#2c3340' stroke='{INK}' stroke-width='6'/>"]
    ncol = 1 + int(columnas * 4)
    cw = (w - 60) / max(1, ncol)
    for c in range(ncol):
        filas = 7
        for f in range(filas):
            vis = letras if c == 0 else clamp(columnas * 4 - c + 1)
            if f / filas > vis:
                continue
            lx = x + 30 + c * cw + 6; ly = y + 50 + f * (h - 80) / filas
            ln = cw - 18
            d = f"M{lx:.0f} {ly:.0f} " + " ".join(f"q{ln / 12:.0f} {-10 if j % 2 else 8} {ln / 6:.0f} 0" for j in range(6))
            es = (c == 0 and f == 2)
            col = mix("#1a1414", "#c04cff", palabra) if es else "#1a1414"
            sw = 9 if es else 6
            if es and palabra > 0:
                s.append(f"<rect x='{lx - 8:.0f}' y='{ly - 22:.0f}' width='{ln + 16:.0f}' height='44' rx='10' fill='#c04cff' opacity='{0.35 * palabra:.2f}'/>")
            s.append(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{sw}' stroke-linecap='round'/>")
    s.insert(3, f"<rect x='{x + 20}' y='{y + 20}' width='{w - 40}' height='{h - 40}' rx='6' fill='#e8d3a0'/>")
    return "".join(s)


def esc_herculano(t, dur, m):
    interior = seg(t, m[2] - 0.3, m[2] + 0.3)
    if interior < 0.5:
        osc = seg(t, m[1], m[1] + 3)
        s = [cielo("ch", mix("#7fc6ff", "#4a3a44", osc), mix("#ffe0a8", "#8a6a5a", osc))]
        erup = seg(t, 0.3, 2.0)
        s.append(vesubio(t, erup))
        s.append(f"<path d='M0 760 Q480 730 960 760 T1920 750 L1920 1080 L0 1080 Z' fill='#a8b860' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(villa(560, 790, 0.75, osc))
        for i in range(3):   # cipreses
            cx = 1300 + i * 150
            s.append(f"<path d='M{cx} 780 Q{cx - 40} 680 {cx} 560 Q{cx + 40} 680 {cx} 780 Z' fill='{mix('#2f7d4a', '#5a5a5e', osc)}' stroke='{INK}' stroke-width='6'/>")
        # ceniza que cae y lo cubre todo
        for x, y, r, v in CENIZA:
            yy = (y + t * v * 3) % H
            s.append(f"<circle cx='{x:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#8a8088' opacity='{0.8 * osc:.2f}'/>")
        cub = seg(t, m[1] + 0.5, m[2])
        s.append(f"<path d='M0 {lerp(1100, 640, cub):.0f} Q480 {lerp(1100, 600, cub):.0f} 960 {lerp(1100, 630, cub):.0f} T1920 {lerp(1100, 620, cub):.0f} L1920 1080 L0 1080 Z' fill='#7a7078' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(pesqui(lerp(-250, 400, seg(t, 0, 2.4)), lerp(650, 420, seg(t, 0, 2.4)) + 14 * math.sin(t * 1.5), 0.8, t, mira=(1, 0.3), id_="c5a"))
    else:
        s = [cielo("cl", "#3a3550", "#1e1b2c")]
        s.append(f"<rect x='0' y='760' width='{W}' height='320' fill='#5a4636' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<rect x='0' y='760' width='{W}' height='26' fill='#7a5e46'/>")
        carb = seg(t, m[2] + 0.2, m[2] + 2.2)
        intento = seg(t, m[3] + 0.6, m[3] + 3.0) * (1 - seg(t, m[4] - 0.4, m[4]))
        escaneo = seg(t, m[4] - 0.2, m[4] + 0.6)
        rx_, ry_ = lerp(760, 560, escaneo), 680
        if escaneo > 0:   # anillo del escáner que gira alrededor del rollo
            ang = t * 240
            s.append(f"<ellipse cx='{rx_:.0f}' cy='{ry_}' rx='110' ry='230' fill='none' stroke='{INK}' stroke-width='60' opacity='{escaneo:.2f}'/>"
                     f"<ellipse cx='{rx_:.0f}' cy='{ry_}' rx='110' ry='230' fill='none' stroke='#dfe6f0' stroke-width='44' opacity='{escaneo:.2f}'/>")
        s.append(rollo(rx_, ry_, 1.15, carb, ang=-3 * intento, roto=intento, t=t))
        if escaneo > 0:
            ang = t * 240
            for j in range(3):
                a = math.radians(ang + j * 120)
                bx, by = rx_ + 110 * math.cos(a), ry_ + 230 * math.sin(a)
                s.append(f"<line x1='{bx:.0f}' y1='{by:.0f}' x2='{2 * rx_ - bx:.0f}' y2='{2 * ry_ - by:.0f}' stroke='#5affd0' stroke-width='6' opacity='{0.6 * escaneo:.2f}'/>")
            s.append(f"<path d='M{rx_ + 120:.0f} {ry_ - 240} A110 230 0 0 1 {rx_ + 120:.0f} {ry_ + 240}' fill='none' stroke='#5ac8ff' stroke-width='8' opacity='{0.6 * escaneo:.2f}'/>")
        # pantalla: letras (frase 5), palabra púrpura (frase 6), columnas (frase 6 final)
        pa = seg(t, m[4] + 0.6, m[4] + 1.4)
        if pa > 0:
            letras = seg(t, m[5] - 0.5, m[5] + 2.0)
            palabra = seg(t, m[6] - 0.2, m[6] + 0.8)
            columnas = seg(t, m[6] + 2.0, m[6] + 5.5)
            g = pantalla(1000, 300, 760, 400, letras, palabra, columnas)
            s.append(f"<g transform='translate(1380,520) scale({0.6 + 0.4 * ease(pa):.2f}) translate(-1380,-520)' opacity='{pa:.2f}'>{g}</g>")
            s.append(f"<path d='M{rx_ + 230:.0f} {ry_:.0f} Q900 600 990 560' fill='none' stroke='#5affd0' stroke-width='8' stroke-dasharray='16 14' opacity='{0.7 * pa:.2f}'/>")
            s.append(destellos(1200, 420, seg(t, m[6] - 0.1, m[6] + 1.6), 12, 260, "#e3b0ff"))
            s.append(destellos(1380, 500, seg(t, m[6] + 4.0, m[6] + 5.8), 14, 420))
        s.append(pesqui(340, 410 + 14 * math.sin(t * 1.5), 0.8, t, mira=(1, 0.5) if escaneo < 0.5 else (1, -0.1),
                        sonrie=seg(t, m[5] + 0.5, m[5] + 1.5), id_="c5b"))
        if t > m[6] + 2:
            for a, v, c in CONFETI:
                k = clamp((t - m[6] - 2.0) / 3)
                if 0 < k < 1:
                    x = 1380 + math.cos(a) * 600 * v * k
                    y = 500 + math.sin(a) * 300 * v * k + 400 * k * k
                    s.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='18' height='10' fill='{c}' transform='rotate({a * 90 + t * 300:.0f},{x:.0f},{y:.0f})' opacity='{1 - k:.2f}'/>")
    s.append(flash(seg(t, m[2] - 0.3, m[2] + 0.4), "#fff6d0", 0.6))
    return "".join(s)


# ================= intro y final =================
def esc_intro(t, dur, m):
    s = [cielo("ci", "#2a2a6e", "#ff9a7a")]
    s.append(estrellas(t, 0.8, 380))
    s.append(f"<circle cx='1760' cy='240' r='60' fill='#fff3c4' stroke='{INK}' stroke-width='{LW}'/>")
    # mar con el corte bajo el agua
    ola = "".join(f"Q{60 + i * 120:.0f} {455 + 10 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 460 " for i in range(17))
    s.append("<defs><linearGradient id='mi' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2a8cc8'/><stop offset='1' stop-color='#0a3c70'/></linearGradient></defs>")
    s.append(f"<path d='M0 460 {ola} L1920 1080 L0 1080 Z' fill='url(#mi)' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 740 Q480 710 960 735 T1920 730 L1920 1080 L0 1080 Z' fill='#e2c48e' stroke='{INK}' stroke-width='{LW}'/>")
    # el círculo misterioso brilla en el fondo desde el fotograma 0
    s.append(circulo_arena(1000, 820, 470, 95, clamp(0.35 + t / 3), t, brillo=0.6 + 0.4 * math.sin(t * 3)))
    # interrogantes que suben
    for i in range(5):
        k = (t * 0.25 + i / 5) % 1
        s.append(interrog(300 + i * 330 + 30 * math.sin(t + i), 860 - k * 520, 0.7 + 0.2 * (i % 2), math.sin(math.pi * k) * 0.9,
                          ["#ffd23f", "#7af0ff", "#ff8ac0", "#b8ff7a", "#ffffff"][i]))
    # el libro quemado por un volcán (frase 2), en una burbuja
    ap = seg(t, m[1] + 1.6, m[1] + 2.5) * (1 - seg(t, m[2] - 0.3, m[2] + 0.4))
    if ap > 0:
        bx, by = 1360, 300 + 10 * math.sin(t * 2)
        e = 0.6 + 0.4 * ease(ap)
        s.append(f"<g opacity='{ap:.2f}'><circle cx='{bx}' cy='{by}' r='{175 * e:.0f}' fill='#ffcf9a' fill-opacity='0.85' stroke='{INK}' stroke-width='8'/>"
                 + "".join(f"<circle cx='{bx - 60 + j * 50 + 10 * math.sin(t * 3 + j):.0f}' cy='{by - 40 - ((t * 60 + j * 30) % 100):.0f}' r='{14 + j * 3}' fill='#8a8088' opacity='0.6'/>" for j in range(3))
                 + rollo(bx, by + 30, 0.6 * e, 1.0) + "</g>")
        s.append(destellos(bx, by, seg(t, m[1] + 1.8, m[1] + 3.2), 12, 230, "#ffb13d"))
    # Pesqui ilumina el agua desde el fotograma 0
    x = lerp(430, 760, seg(t, 0, 2.6)) + lerp(0, -150, seg(t, m[2] - 0.2, m[2] + 1.0))
    y = 330 + 14 * math.sin(t * 2.0)
    s.append(pesqui(x, y, 1.0 + 0.15 * seg(t, m[2] - 0.2, m[2] + 1.0), t, ang=8 * math.sin(t * 1.4), mira=(0.4, 1.0) if t < m[2] else (0.6, 0.0),
                    haz=0.75 * (1 - seg(t, m[2] - 0.3, m[2] + 0.3)), haz_ang=72, guino=(m[2] + 2.0 < t < m[2] + 2.4),
                    sonrie=seg(t, m[2], m[2] + 0.6), id_="ci"))
    s.append(destellos(x, y, seg(t, m[2] + 2.2, m[2] + 3.6), 12, 300))
    return "".join(s)


def esc_final(t, dur, m):
    s = [cielo("cf", "#ff8a6b", "#ffd9a0")]
    s.append(f"<circle cx='960' cy='{lerp(560, 640, seg(t, 0, dur)):.0f}' r='120' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nubes(t, 120, "#ffe9dc"))
    ola = "".join(f"Q{60 + i * 120:.0f} {640 + 12 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 645 " for i in range(17))
    s.append("<defs><linearGradient id='mfin' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2a7fc0'/><stop offset='1' stop-color='#0b3d70'/></linearGradient></defs>")
    s.append(f"<path d='M0 645 {ola} L1920 1080 L0 1080 Z' fill='url(#mfin)' stroke='{INK}' stroke-width='{LW}'/>")
    # las cinco pistas resueltas, como estrellitas que brillan sobre el mar
    for i in range(5):
        ex, ey = 180 + i * 150, 820 + 20 * math.sin(t * 2 + i)
        on = seg(t, 0.4 + i * 0.35, 0.8 + i * 0.35)
        s.append(f"<g transform='translate({ex},{ey}) scale({0.6 + 0.4 * on:.2f}) rotate({t * 40 + i * 20:.0f})' opacity='{on:.2f}'>"
                 f"<path d='M0 -40 L11 -12 L40 -12 L17 6 L26 36 L0 18 L-26 36 L-17 6 L-40 -12 L-11 -12 Z' fill='#ffd23f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    llega = seg(t, 0, 2.4)
    lx = lerp(-300, 470, llega) + lerp(0, -40, seg(t, m[1] - 0.5, m[1] + 1.0)); ly = lerp(650, 450, llega) + 16 * math.sin(t * 2)
    s.append(pesqui(lx, ly, 0.95, t, ang=6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8), sonrie=1, mira=(1, 0), id_="cf"))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    by = 470
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,{by}) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='{by}' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, by, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, by, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(1000, by + 15, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, by + 20, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1180, by, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    if hecho:
        for a, v, c in CONFETI:
            k = clamp((t - pulsa) / 2.5)
            if 0 < k < 1:
                x = 1180 + math.cos(a) * 520 * v * k
                y = by + math.sin(a) * 300 * v * k + 400 * k * k
                s.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='18' height='10' fill='{c}' transform='rotate({a * 90 + t * 300:.0f},{x:.0f},{y:.0f})' opacity='{1 - k:.2f}'/>")
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Quién dibuja círculos en el fondo del mar?", "escena": esc_intro, "susc": 2,
     "frases": ["¿Quién dibuja círculos perfectos en el fondo del mar?",
                "Hoy resolvemos cinco misterios, y el último, un libro quemado que se leyó sin abrirlo, te dejará con la boca abierta.",
                "Nos acompaña Pesqui, la lupa detective. ¡Suscríbete y empezamos!"]},
    {"titulo": "1. Los círculos del fondo del mar", "escena": esc_circulos, "tarjeta": "CAPÍTULO 1 · CÍRCULOS BAJO EL MAR",
     "frases": ["Primer misterio: nos sumergimos frente a la costa de Japón.",
                "En mil novecientos noventa y cinco, unos buceadores encontraron en la arena un dibujo perfecto, como una flor, de unos dos metros.",
                "Nadie sabía quién lo hacía… hasta que descubrieron al artista: ¡un pez globo de solo doce centímetros!",
                "El macho aletea contra la arena, una y otra vez, durante siete a nueve días…",
                "¡para enamorar a una hembra, que pone sus huevos justo en el centro!"],
     "grandes": {1: "2 METROS", 2: "12 cm"}},
    {"titulo": "2. El ojo gigante del Sáhara", "escena": esc_ojo, "tarjeta": "CAPÍTULO 2 · EL OJO DEL SÁHARA",
     "frases": ["Segundo misterio: volamos muy alto sobre el desierto del Sáhara.",
                "¡Y aparece un ojo gigante de anillos que mira al cielo!",
                "Es el Ojo del Sáhara, en Mauritania, y mide unos cuarenta kilómetros de ancho.",
                "Durante años se pensó que era el cráter de un meteorito.",
                "Pero no: aquí la roca se levantó como una burbuja, empujada desde abajo por roca fundida.",
                "Luego, el viento y el agua la fueron gastando, y dejaron al aire sus capas, como una cebolla cortada."],
     "grandes": {2: "40 km", 4: "¡NO ERA UN METEORITO!"}, "extra": 1.5},
    {"titulo": "3. Los duendes rojos del cielo", "escena": esc_duendes, "tarjeta": "CAPÍTULO 3 · DUENDES EN EL CIELO",
     "frases": ["Tercer misterio: subimos de noche por encima de una tormenta.",
                "Algunos pilotos contaban que veían destellos rojos sobre las nubes… pero casi nadie les creía.",
                "Hasta que en mil novecientos ochenta y nueve, unos científicos de Minnesota probaban una cámara muy sensible…",
                "¡y grabaron uno por casualidad!",
                "Son los duendes rojos: descargas gigantes que brillan hasta a cien kilómetros de altura, muy por encima de los rayos."],
     "grandes": {3: "¡GRABADO!", 4: "HASTA 100 km"}, "extra": 1.0},
    {"titulo": "4. El kraken existe", "escena": esc_kraken, "tarjeta": "CAPÍTULO 4 · EL MONSTRUO DEL MAR",
     "frases": ["Cuarto misterio: bajamos a la oscuridad del océano.",
                "Los marineros contaban historias del kraken, un monstruo marino con brazos gigantes.",
                "Y tenía algo de verdad: el calamar gigante. Pero nadie lo había visto nunca vivo en su casa.",
                "Hasta que en dos mil cuatro, en Japón, unos científicos bajaron una cámara con cebo a novecientos metros.",
                "¡Y el gigante atacó! Medía más de ocho metros, y la cámara le hizo más de quinientas fotos.",
                "Pero el último misterio es todavía más increíble…"],
     "grandes": {3: "900 m", 4: "MÁS DE 8 m"}},
    {"titulo": "5. El libro quemado que se leyó sin abrirlo", "escena": esc_herculano, "tarjeta": "CAPÍTULO 5 · EL LIBRO DEL VOLCÁN",
     "frases": ["Viajamos al año setenta y nueve, a la antigua Roma.",
                "El volcán Vesubio entierra la ciudad de Herculano bajo una montaña de ceniza.",
                "Allí había una biblioteca, y el calor convirtió sus rollos de papiro en carbón.",
                "Quedan más de seiscientos sin abrir: si intentas desenrollarlos, se deshacen.",
                "Así que los escanearon con rayos X y entrenaron una inteligencia artificial para encontrar la tinta.",
                "En dos mil veintitrés, un estudiante de veintiún años leyó la primera palabra… ¡sin abrir el rollo!",
                "Era «púrpura». ¡Y un año después ya se leían quince columnas de texto!"],
     "grandes": {3: "MÁS DE 600", 6: "«PÚRPURA»"}, "extra": 1.5},
    {"titulo": "Suscríbete para más misterios", "escena": esc_final,
     "frases": ["Y así, Pesqui cierra su cuaderno de detective: ¡cinco misterios resueltos!",
                "Si te ha gustado, ayúdanos: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
