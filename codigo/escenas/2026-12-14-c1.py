"""2026-12-14-c1 · Historia: los primeros pasajeros de un globo (Versalles, 19-09-1783) fueron una oveja,
un pato y un gallo, en la cesta de un globo de los hermanos Montgolfier, ante Luis XVI.

0-2,8 s   el globo azul y dorado se infla delante de un palacio (cesta en el suelo, atada)
2,8-4,4   globo lleno, se balancea; banderas, pájaros
4,4-7,1   se sueltan las cuerdas y despega: el suelo baja, pasan nubes; la cesta tiembla y sale una pluma
7,1       REVELACION: asoman una oveja, un pato y un gallo; rayos de luz dorada y zoom a la cesta
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.1   # asoman los animales: golpe musical
MUSICA = 7

rng = np.random.default_rng(14)
BIRDS = [(rng.uniform(-300, -60), rng.uniform(1150, 1350), rng.uniform(150, 230), rng.uniform(0, 6)) for _ in range(3)]
CONF = [(rng.uniform(-420, 420), rng.uniform(-500, -120), rng.uniform(-80, 80), rng.uniform(180, 320),
         ["#ff5a5f", "#ffd23f", "#5ec8ff", "#7ee081", "#ff9f43"][i % 5], rng.uniform(0, 360)) for i in range(34)]
# nubes del cielo alto (lentas) y nubes que pasan al subir (y en coordenadas del "mundo")
CLOUDS_TOP = [(160, 300, 1.0), (820, 520, 0.8), (470, 760, 0.65)]
CLOUDS_RISE = [(120, 700, 1.3), (900, 420, 1.1), (330, 160, 1.4), (980, -60, 1.0), (560, -330, 1.2)]

BX, BY = 540, 1520      # centro del borde de la cesta (en pantalla, antes del despegue)


def nube(x, y, sc, col="#ffffff", op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-150 40 Q-160 -10 -100 -15 Q-90 -70 -20 -60 Q20 -110 80 -60 Q150 -70 150 0 Q190 20 160 40 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def pajaro(x, y, t, ph):
    a = 18 * math.sin(t * 9 + ph)
    return (f"<path d='M{x - 26:.0f} {y - a * 0.6:.0f} Q{x - 12:.0f} {y - 10:.0f} {x:.0f} {y:.0f} Q{x + 12:.0f} {y - 10:.0f} {x + 26:.0f} {y - a * 0.6:.0f}' "
            f"fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")


def ojo(cx, cy, r, t, ph, mira=0.0):
    blink = 0.12 if ((t + ph) % 2.9) < 0.13 else 1.0
    return (f"<g transform='translate({cx},{cy}) scale(1,{blink})'>"
            f"<circle r='{r}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='{mira * r * 0.3:.1f}' cy='{r * 0.1:.1f}' r='{r * 0.55:.1f}' fill='{INK}'/>"
            f"<circle cx='{mira * r * 0.3 - r * 0.2:.1f}' cy='{-r * 0.15:.1f}' r='{r * 0.2:.1f}' fill='#fff'/></g>")


def palacio(dy):
    """Palacio genérico al fondo con patio, árboles y banderas (todo baja al despegar)."""
    g = [f"<g transform='translate(0,{dy:.1f})'>"]
    # árboles lejanos
    for i, x in enumerate(range(-40, 1120, 95)):
        r = 70 + 18 * math.sin(i * 1.7)
        g.append(f"<circle cx='{x}' cy='{1555 - r * 0.4:.0f}' r='{r:.0f}' fill='#4f9e4a' stroke='{INK}' stroke-width='7'/>")
    # cuerpo central y alas
    g.append(f"<rect x='90' y='1440' width='900' height='150' fill='#f4e3c1' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M70 1445 L130 1395 L950 1395 L1010 1445 Z' fill='#5f7d9c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='400' y='1380' width='280' height='210' fill='#f8ead0' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M380 1385 L540 1310 L700 1385 Z' fill='#5f7d9c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for x in list(range(120, 400, 55)) + list(range(720, 990, 55)):
        g.append(f"<rect x='{x}' y='1470' width='30' height='60' rx='12' fill='#8fc7ef' stroke='{INK}' stroke-width='5'/>")
    for x in range(425, 680, 62):
        g.append(f"<rect x='{x}' y='1420' width='34' height='90' rx='14' fill='#8fc7ef' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<rect x='505' y='1525' width='70' height='65' rx='30' fill='#b5651d' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    return "".join(g)


def banderas(dy, t):
    g = []
    for x, y in ((130, 1395), (950, 1395), (540, 1310)):
        w = 10 * math.sin(t * 6 + x)
        yy = y + dy
        g.append(f"<line x1='{x}' y1='{yy:.0f}' x2='{x}' y2='{yy - 90:.0f}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
        g.append(f"<path d='M{x} {yy - 88:.0f} Q{x + 30} {yy - 98 + w:.0f} {x + 62} {yy - 84 + w:.0f} Q{x + 34} {yy - 68 - w * 0.5:.0f} {x} {yy - 58:.0f} Z' "
                 f"fill='#2f6fd6' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    return "".join(g)


def suelo(dy):
    g = [f"<g transform='translate(0,{dy:.1f})'>",
         f"<path d='M-20 1585 L1100 1585 L1100 2700 L-20 2700 Z' fill='#e8d3a6' stroke='{INK}' stroke-width='{LW}'/>",
         f"<path d='M-20 1700 Q260 1660 540 1690 T1100 1680 L1100 2700 L-20 2700 Z' fill='#7cc35a' stroke='{INK}' stroke-width='{LW}'/>"]
    for x in range(30, 1080, 120):
        g.append(f"<path d='M{x} 1760 l10 -22 l10 22 M{x + 50} 1830 l8 -18 l8 18' fill='none' stroke='#4f9e4a' stroke-width='6' stroke-linecap='round'/>")
    # estacas donde se atan las cuerdas
    for x in (300, 780):
        g.append(f"<rect x='{x - 10}' y='1650' width='20' height='50' rx='5' fill='#8a5a2b' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    return "".join(g)


def globo(t):
    """Globo de aire caliente del siglo XVIII (original): azul con adornos dorados."""
    infla = seg(t, 0, 2.6)
    sy = lerp(0.45, 1.0, infla) + 0.03 * math.sin(t * 7) * (1 - seg(t, 2.6, 3.4))
    sx = lerp(0.7, 1.0, infla)
    g = [f"<g transform='translate(0,240) scale({sx:.3f},{sy:.3f}) translate(0,-240)'>"]
    env = "M0 -240 C250 -240 270 20 140 150 L80 215 L-80 215 L-140 150 C-270 20 -250 -240 0 -240 Z"
    g.append(f"<path d='{env}' fill='#2f6fd6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # gajos
    for k in (-0.62, -0.3, 0.3, 0.62):
        x1 = 230 * k
        g.append(f"<path d='M0 -238 Q{x1 * 1.25:.0f} -60 {x1 * 0.5:.0f} 210' fill='none' stroke='#1f4fa8' stroke-width='6'/>")
    # banda dorada con soles
    g.append(f"<path d='M-232 -30 Q0 10 232 -30 L222 30 Q0 70 -222 30 Z' fill='#ffcc33' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for x in (-150, -50, 50, 150):
        g.append(f"<circle cx='{x}' cy='{20 - abs(x) * 0.12:.0f}' r='16' fill='#ff7a45' stroke='{INK}' stroke-width='5'/>")
    # guirnalda roja inferior
    g.append(f"<path d='M-150 140 Q-112 170 -75 140 Q-37 170 0 140 Q37 170 75 140 Q112 170 150 140' fill='none' stroke='#e63946' stroke-width='12' stroke-linecap='round'/>")
    # copete dorado
    g.append(f"<path d='M-110 -205 Q0 -265 110 -205 Q60 -175 0 -178 Q-60 -175 -110 -205 Z' fill='#ffcc33' stroke='{INK}' stroke-width='7'/>")
    # brillo
    g.append(f"<path d='M-150 -150 Q-185 -70 -170 10' fill='none' stroke='#9cc8ff' stroke-width='16' stroke-linecap='round' opacity='0.8'/>")
    # cuello
    g.append(f"<rect x='-82' y='210' width='164' height='30' rx='8' fill='#ffcc33' stroke='{INK}' stroke-width='7'/>")
    g.append("</g>")
    return "".join(g)


def oveja(t, ph):
    g = ["<g>"]
    for a in range(0, 360, 40):   # lana
        x = 62 * math.cos(math.radians(a)); y = -20 + 50 * math.sin(math.radians(a))
        g.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='36' fill='#fbf7ee' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-20' r='60' fill='#fbf7ee'/>")
    ear = 8 * math.sin(t * 5 + ph)
    g.append(f"<ellipse cx='-62' cy='{-28 + ear:.0f}' rx='28' ry='13' fill='#4a3b3a' stroke='{INK}' stroke-width='5' transform='rotate(-20 -62 -28)'/>")
    g.append(f"<ellipse cx='62' cy='{-28 - ear:.0f}' rx='28' ry='13' fill='#4a3b3a' stroke='{INK}' stroke-width='5' transform='rotate(20 62 -28)'/>")
    g.append(f"<path d='M-34 -50 Q0 -70 34 -50 L30 20 Q0 48 -30 20 Z' fill='#4a3b3a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for x in (-24, 0, 24):
        g.append(f"<circle cx='{x}' cy='-62' r='18' fill='#fbf7ee' stroke='{INK}' stroke-width='5'/>")
    g.append(ojo(-15, -22, 12, t, ph))
    g.append(ojo(15, -22, 12, t, ph))
    g.append(f"<ellipse cx='0' cy='14' rx='10' ry='6' fill='#e88a9a'/>")
    g.append("</g>")
    return "".join(g)


def pato(t, ph):
    tilt = 6 * math.sin(t * 4 + ph)
    return (f"<g transform='rotate({tilt:.1f})'>"
            f"<path d='M-28 60 Q-34 0 -10 -40 L22 -40 Q30 10 30 60 Z' fill='#fdfdfb' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='-50' r='40' fill='#fdfdfb' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-30 -46 Q-78 -50 -84 -36 Q-74 -22 -32 -28 Z' fill='#ff9f1c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-34 -36 L-78 -37' stroke='{INK}' stroke-width='4'/>"
            + ojo(-8, -60, 11, t, ph, -1) + "</g>")


def gallo(t, ph):
    tilt = 7 * math.sin(t * 5 + ph)
    g = [f"<g transform='rotate({tilt:.1f})'>"]
    # cola
    for i, (c, a) in enumerate((("#1d6b4f", -10), ("#2a2a6e", 10), ("#1d6b4f", 30))):
        g.append(f"<path d='M10 30 Q120 {-40 + a:.0f} {70 + i * 26} {-120 + a + i * 34:.0f} Q50 {-50 + a:.0f} 20 60 Z' fill='{c}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M-26 60 Q-34 0 -10 -36 L22 -36 Q34 10 30 60 Z' fill='#e0742f' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-48' r='36' fill='#f08a3c' stroke='{INK}' stroke-width='{LW}'/>")
    # cresta
    g.append(f"<path d='M-26 -76 Q-30 -112 -10 -100 Q-4 -128 12 -104 Q26 -122 30 -92 Q40 -84 26 -74 Z' fill='#e63946' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # pico y barbilla
    g.append(f"<path d='M28 -54 L62 -44 L28 -34 Z' fill='#ffd23f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M26 -30 Q36 -6 22 -2 Q12 -12 18 -30 Z' fill='#e63946' stroke='{INK}' stroke-width='5'/>")
    g.append(ojo(8, -56, 10, t, ph, 1))
    g.append("</g>")
    return "".join(g)


def cesta(t, lift):
    """Cesta de mimbre: fondo, animales (asoman en la revelación) y frente."""
    wig = 0.0
    if 5.0 < t < REVELACION:
        wig = 4.5 * math.sin(t * 26) * seg(t, 5.0, 5.4)
    g = [f"<g transform='rotate({wig:.2f} 0 60)'>"]
    g.append(f"<ellipse cx='0' cy='0' rx='150' ry='26' fill='#6b4420' stroke='{INK}' stroke-width='{LW}'/>")
    # animales recortados por el frente de la cesta
    g.append("<g clip-path='url(#dentro)'>")
    for x, a, fn, ph in ((-88, REVELACION, pato, 0.4), (0, REVELACION + 0.12, oveja, 1.3), (88, REVELACION + 0.24, gallo, 2.1)):
        k = rebote(t, a, 0.55)
        up = lerp(190, 0, clamp(k))
        if k > 1: up = -14 * (k - 1) / 0.12
        bob = 4 * math.sin(t * 6 + ph) if t > a + 0.6 else 0
        sc = 0.86 if fn is oveja else 0.95
        g.append(f"<g transform='translate({x},{up + bob - 42:.1f}) scale({sc})'>{fn(t, ph)}</g>")
    g.append("</g>")
    # frente de mimbre
    g.append(f"<path d='M-150 0 Q-146 110 -120 135 Q0 158 120 135 Q146 110 150 0 Q0 30 -150 0 Z' fill='#c98a3e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for y in (35, 70, 105):
        g.append(f"<path d='M-145 {y} Q0 {y + 28} 145 {y}' fill='none' stroke='#8a5a2b' stroke-width='6'/>")
    for x in range(-120, 130, 40):
        g.append(f"<line x1='{x}' y1='{18 + abs(x) * -0.05:.0f}' x2='{x * 0.85:.0f}' y2='{140 - abs(x) * 0.08:.0f}' stroke='#8a5a2b' stroke-width='5'/>")
    g.append(f"<path d='M-150 0 Q0 30 150 0' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-150 0 Q0 30 150 0' fill='none' stroke='#e0a95a' stroke-width='5' transform='translate(0,-4)'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    lift = seg(t, 4.4, 7.4)
    dy = 1150 * ease(clamp((t - 4.4) / 3.6)) ** 1.3     # el suelo baja al subir el globo
    rev = seg(t, REVELACION - 0.05, REVELACION + 0.6)
    gold = seg(t, REVELACION, REVELACION + 1.0)
    top = mix("#4aa8ef", "#5fb4f2", gold); mid = mix("#8fd0f7", "#ffe1a3", gold); low = mix("#d9f1ff", "#ffc98a", gold)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff8d6' stop-opacity='{0.95 * rev:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffd76a' stop-opacity='{0.55 * rev:.3f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>"
            f"<clipPath id='dentro'><rect x='-200' y='-400' width='400' height='420'/></clipPath>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol suave arriba a la derecha
    s.append(f"<circle cx='930' cy='300' r='90' fill='#fff3b0' stroke='#ffd23f' stroke-width='10' opacity='0.9'/>")
    for cx, cy, sc in CLOUDS_TOP:
        x = (cx + t * 18 * sc) % 1400 - 160
        s.append(nube(x, cy, sc, "#ffffff", 0.9))
    kz = seg(t, REVELACION - 0.1, REVELACION + 1.0)
    z = 1 + 0.3 * kz
    zx, zy = BX, BY - 40
    pan = 270 * kz      # la cámara baja el globo para dejar sitio a los textos y al cierre
    s.append(f"<g transform='translate({zx},{zy + pan:.1f}) scale({z:.4f}) translate({-zx},{-zy})'>")
    # rayos dorados detrás del globo en la revelación
    if rev > 0:
        s.append(f"<circle cx='{BX}' cy='{BY - 120}' r='{lerp(200, 760, rev):.0f}' fill='url(#halo)'/>")
        rot = t * 12
        for i in range(14):
            a = math.radians(rot + i * 360 / 14)
            a2 = a + math.radians(8)
            R = 1300
            s.append(f"<path d='M{BX} {BY - 120} L{BX + R * math.cos(a):.0f} {BY - 120 + R * math.sin(a):.0f} "
                     f"L{BX + R * math.cos(a2):.0f} {BY - 120 + R * math.sin(a2):.0f} Z' fill='#fff1b8' opacity='{0.35 * rev:.2f}'/>")
    # nubes que pasan al subir (bajan por la pantalla)
    for cx, cy, sc in CLOUDS_RISE:
        y = cy + dy * 1.05
        if -200 < y < 2100:
            s.append(nube(cx + 10 * math.sin(t + cx), y, sc, "#ffffff", 0.95))
    # pájaros cruzando
    for bx, by, sp, ph in BIRDS:
        x = bx + t * sp
        if x < 1150: s.append(pajaro(x, by + 30 * math.sin(t + ph) + dy * 0.6, t, ph))
    # palacio, banderas y suelo
    if dy < 1100:
        s.append(palacio(dy * 0.85))
        s.append(banderas(dy * 0.85, t))
        s.append(suelo(dy))
    # globo y cesta (posición en pantalla)
    rise = -70 * lift
    sway = 3.5 * math.sin(t * 1.8) * (0.4 + lift)
    gy = BY + rise
    s.append(f"<g transform='translate({BX},{gy:.1f}) rotate({sway:.2f} 0 -300)'>")
    # cuerdas de amarre al suelo (se sueltan al despegar)
    tie = 1 - seg(t, 4.2, 4.6)
    if tie > 0:
        for sx, ex in ((-140, 300), (140, 780)):
            s.append(f"<path d='M{sx} 60 Q{(sx + ex - BX) / 2:.0f} {150 + 60 * (1 - tie):.0f} {ex - BX} {150 - rise + dy:.0f}' "
                     f"fill='none' stroke='#8a5a2b' stroke-width='7' opacity='{tie:.2f}'/>")
    # cuerdas del globo a la cesta
    for sx, ex in ((-80, -140), (-30, -55), (30, 55), (80, 140)):
        s.append(f"<line x1='{sx}' y1='-90' x2='{ex}' y2='4' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<g transform='translate(0,-282) scale(0.8)'>{globo(t)}</g>")
    s.append(cesta(t, lift))
    s.append("</g>")
    # pluma que sale de la cesta (pista)
    if 5.6 < t < 8.6:
        k = (t - 5.6) / 3.0
        fx = BX + 60 + 160 * k + 30 * math.sin(t * 4); fy = gy - 30 + 260 * k
        s.append(f"<g transform='translate({fx:.0f},{fy:.0f}) rotate({30 * math.sin(t * 5):.0f})' opacity='{1 - seg(t, 8.0, 8.6):.2f}'>"
                 f"<path d='M0 -34 Q20 -10 0 34 Q-20 -10 0 -34 Z' fill='#fdfdfb' stroke='{INK}' stroke-width='5'/>"
                 f"<line x1='0' y1='-30' x2='0' y2='40' stroke='{INK}' stroke-width='4'/></g>")
    # confeti en la revelación
    if t >= REVELACION:
        k = t - REVELACION
        for cx, cy, vx, vy, col, ph in CONF:
            x = BX + cx * 0.3 + vx * k * 3
            y = BY - 140 + cy * clamp(k * 3) + vy * max(0, k - 0.3)
            s.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='18' height='10' rx='3' fill='{col}' stroke='{INK}' stroke-width='3' "
                     f"transform='rotate({ph + k * 200:.0f} {x:.0f} {y:.0f})'/>")
    s.append("</g></svg>")
    return "".join(s)
