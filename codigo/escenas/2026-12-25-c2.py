"""2026-12-25-c2 · Un roble grande "suda" por sus hojas unos 150.000 litros de agua al año (USGS).

Prado soleado con un corte del suelo. Un roble original con carita en el tronco aparece con un
rebote; gotas azules suben por las raíces y el tronco (2,4 s), de las hojas empiezan a salir
volutas de vapor (4,6 s) y en la REVELACION estalla una gran columna de vapor que forma una nube
sobre el árbol, el cielo se ilumina y la cámara se acerca.
Protagonista y acción en la mitad de abajo (y > 1000); arriba solo cielo tranquilo.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 6.9    # estalla el vapor: golpe musical
MUSICA = 6

GROUND = 1640       # línea del suelo (debajo, corte de tierra con raíces)
CX = 540            # centro del árbol

rng = np.random.default_rng(1225)
# copa: círculos (x, y, r) que forman la silueta del roble
CROWN = [(540, 1120, 170), (380, 1200, 150), (700, 1200, 150), (270, 1310, 120), (810, 1310, 120),
         (430, 1330, 150), (650, 1330, 150), (540, 1250, 170), (330, 1150, 95), (750, 1150, 95)]
HIGHLIGHTS = [(470, 1080, 60), (330, 1190, 45), (690, 1160, 50), (560, 1230, 55), (800, 1290, 38), (260, 1300, 36)]
ACORNS = [(420, 1395), (660, 1405), (300, 1380), (760, 1385), (540, 1420)]
# raíces: polilíneas desde la punta hasta la base del tronco
ROOTS = [
    [(130, 1880), (230, 1800), (360, 1730), (470, 1665)],
    [(300, 1910), (380, 1820), (450, 1740), (500, 1665)],
    [(560, 1915), (550, 1820), (545, 1740), (540, 1665)],
    [(800, 1900), (720, 1810), (630, 1730), (585, 1665)],
    [(980, 1860), (850, 1790), (720, 1720), (615, 1665)],
]
TRUNK_LINES = [505, 540, 575]
VAPOR_SRC = [(x, y - r * 0.85) for (x, y, r) in CROWN[:8]]
STONES = [(90, 1720, 22), (690, 1880, 18), (930, 1760, 26), (420, 1890, 16), (250, 1690, 14)]
FLOWERS = [(90, 1625, "#ff5f7e"), (210, 1640, "#ffd23f"), (880, 1630, "#ff8a3d"), (1000, 1645, "#ff5f7e"),
           (760, 1648, "#ffffff"), (320, 1650, "#ffffff")]
CLOUDS = [(160, 1130, 0.9, 12), (900, 1050, 0.75, 9), (620, 930, 0.6, 7)]


def pt_on(poly, k):
    """Punto a fracción k (0-1) del recorrido de una polilínea."""
    segs = [(poly[i], poly[i + 1]) for i in range(len(poly) - 1)]
    lens = [math.dist(a, b) for a, b in segs]
    d = k * sum(lens)
    for (a, b), l in zip(segs, lens):
        if d <= l:
            f = d / l if l else 0
            return lerp(a[0], b[0], f), lerp(a[1], b[1], f)
        d -= l
    return poly[-1]


def drop(x, y, s=1.0, op=1.0):
    return (f"<path transform='translate({x:.1f},{y:.1f}) scale({s:.2f})' d='M0 -16 Q11 -2 9 6 A9 9 0 0 1 -9 6 Q-11 -2 0 -16 Z' "
            f"fill='#3aa8ff' stroke='{INK}' stroke-width='4' opacity='{op:.2f}'/>"
            f"<circle cx='{x - 3 * s:.1f}' cy='{y + 2 * s:.1f}' r='{2.6 * s:.1f}' fill='#d8f1ff' opacity='{op:.2f}'/>")


def wisp(x, y, s, op):
    """Voluta de vapor (trazo ondulado blanco con contorno suave)."""
    d = f"M0 0 q-18 -20 0 -40 q18 -20 0 -40"
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='{d}' fill='none' stroke='#8fbcd6' stroke-width='34' stroke-linecap='round'/>"
            f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='22' stroke-linecap='round'/></g>")


def cloud(x, y, sc, col="#ffffff", op=1.0):
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sc:.3f})' opacity='{op:.2f}'>"
            f"<path d='M-150 40 Q-160 -20 -95 -25 Q-80 -90 -10 -75 Q40 -120 95 -60 Q170 -65 160 10 Q190 40 150 55 L-140 55 Q-175 50 -150 40 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def tree(t, rev, inner=""):
    s = 0.86 + 0.14 * ease(t / 1.1) + 0.04 * math.sin(math.pi * clamp((t - 0.6) / 0.6)) * (t > 0.6)
    sway = 1.6 * math.sin(t * 1.9)
    g = [f"<g transform='translate({CX},{GROUND}) scale({s:.4f}) translate({-CX},{-GROUND})'>"]
    # tronco
    trunk = (f"M430 {GROUND + 10} Q480 1600 486 1470 Q490 1400 440 1330 L500 1310 Q530 1360 540 1300 "
             f"Q552 1360 580 1310 L640 1330 Q592 1400 596 1470 Q602 1600 652 {GROUND + 10} Z")
    g.append(f"<path d='{trunk}' fill='#8b5a2b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M500 1600 Q505 1520 498 1450' fill='none' stroke='#6b4220' stroke-width='6' stroke-linecap='round'/>"
             f"<path d='M585 1610 Q578 1540 586 1470' fill='none' stroke='#6b4220' stroke-width='6' stroke-linecap='round'/>")
    # canales de agua dentro del tronco (se ven con las gotas)
    flow = seg(t, 2.2, 2.8)
    if flow > 0:
        for x in TRUNK_LINES:
            g.append(f"<line x1='{x}' y1='{GROUND}' x2='{x}' y2='1330' stroke='#7fd0ff' stroke-width='5' opacity='{0.55 * flow:.2f}' stroke-dasharray='14 10'/>")
    g.append(inner)
    # placa de corteza detrás de la cara (las gotas pasan por debajo)
    g.append(f"<ellipse cx='541' cy='1528' rx='70' ry='58' fill='#8b5a2b'/>")
    # cara
    blink = 0.12 if ((t + 0.5) % 2.9) < 0.13 or abs(t - 5.3) < 0.07 else 1.0
    eye_y = 1505
    look = 6 * math.sin(t * 0.9)
    for ex in (510, 572):
        g.append(f"<ellipse cx='{ex}' cy='{eye_y}' rx='22' ry='{26 * blink:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + look:.1f}' cy='{eye_y + 3}' r='12' fill='{INK}'/><circle cx='{ex + look - 4:.1f}' cy='{eye_y - 2}' r='4.5' fill='#fff'/>")
    mouth = lerp(16, 30, rev)
    g.append(f"<path d='M515 1555 Q541 {1555 + mouth:.1f} 567 1555' fill='{mix('#8b5a2b', '#7a2a1a', rev)}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='496' cy='1545' rx='12' ry='7' fill='#ff8a8a' opacity='0.6'/><ellipse cx='586' cy='1545' rx='12' ry='7' fill='#ff8a8a' opacity='0.6'/>")
    # copa (silueta con contorno único)
    leaf = mix("#3f9e35", "#4fc23f", rev)
    light = mix("#6fcf4f", "#8ef06a", rev)
    g.append(f"<g transform='rotate({sway:.2f},540,1420)'>")
    g.append("".join(f"<circle cx='{x}' cy='{y}' r='{r + LW}' fill='{INK}'/>" for x, y, r in CROWN))
    g.append("".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{leaf}'/>" for x, y, r in CROWN))
    for i, (x, y, r) in enumerate(HIGHLIGHTS):
        dy = 4 * math.sin(t * 2.3 + i)
        g.append(f"<circle cx='{x}' cy='{y + dy:.1f}' r='{r}' fill='{light}' opacity='0.9'/>")
    # hojitas de roble (lobuladas) sueltas sobre la copa
    for i, (x, y) in enumerate([(400, 1260), (620, 1120), (720, 1260), (480, 1170), (300, 1240), (560, 1360)]):
        a = 15 * math.sin(t * 2 + i * 1.3)
        g.append(f"<path transform='translate({x},{y}) rotate({a:.1f})' d='M0 -26 q12 4 8 12 q12 2 6 12 q10 4 0 12 q-4 6 -14 2 q-10 4 -14 -2 q-10 -8 0 -12 q-6 -10 6 -12 q-4 -8 8 -12 Z' "
                 f"fill='{mix('#2f7f2a', '#3caa30', rev)}' stroke='{INK}' stroke-width='3.5'/>")
    # bellotas
    for i, (x, y) in enumerate(ACORNS):
        yy = y + 3 * math.sin(t * 3 + i)
        g.append(f"<ellipse cx='{x}' cy='{yy + 12:.1f}' rx='13' ry='17' fill='#c9862f' stroke='{INK}' stroke-width='4'/>"
                 f"<path d='M{x - 16} {yy + 2:.1f} Q{x} {yy - 14:.1f} {x + 16} {yy + 2:.1f} Z' fill='#7a4a22' stroke='{INK}' stroke-width='4'/>")
    g.append("</g></g>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.8)
    flash = clamp(1 - abs(t - REVELACION - 0.15) / 0.35)
    top = mix("#5ab4ec", "#7fd3ff", rev)
    low = mix("#cdeefe", "#fff4c9", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.62' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='sun'><stop offset='0' stop-color='#fff8d0' stop-opacity='{0.75 + 0.25 * rev:.2f}'/>"
            f"<stop offset='1' stop-color='#ffd560' stop-opacity='0'/></radialGradient>"
            f"<linearGradient id='soil' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#9a6440'/><stop offset='1' stop-color='#6e4329'/></linearGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = (1 + 0.03 * seg(t, 0, REVELACION)) * (1 + 0.11 * seg(t, REVELACION, REVELACION + 1.1))
    c = []
    # sol con rayos que giran (derecha, a media altura)
    sx, sy = 900, 1020
    heat = seg(t, 4.4, REVELACION)
    c.append(f"<circle cx='{sx}' cy='{sy}' r='{lerp(170, 260, heat):.0f}' fill='url(#sun)'/>")
    rot = t * 12
    rays = "".join(f"<rect x='-8' y='{-lerp(120, 140, heat):.0f}' width='16' height='34' rx='8' fill='#ffc93c' stroke='{INK}' stroke-width='4' transform='rotate({a + rot:.1f})'/>"
                   for a in range(0, 360, 30))
    c.append(f"<g transform='translate({sx},{sy})'>{rays}<circle r='{lerp(78, 86, heat):.0f}' fill='{mix('#ffe066', '#fff2a8', heat)}' stroke='{INK}' stroke-width='{LW}'/></g>")
    # nubes que pasan
    for i, (x, y, sc, sp) in enumerate(CLOUDS):
        xx = (x + t * sp) % 1400 - 160
        c.append(cloud(xx, y, sc, op=0.95))
    # colinas lejanas
    c.append(f"<path d='M0 1500 Q180 1400 380 1470 Q600 1380 820 1460 Q960 1410 1080 1450 L1080 {GROUND + 20} L0 {GROUND + 20} Z' fill='#7fcf62' stroke='{INK}' stroke-width='{LW}'/>")
    # pájaros cruzando
    for i, (y0, sp, ph) in enumerate([(1170, 120, 0), (1220, 95, 300)]):
        bx = (t * sp + ph) % 1500 - 200
        flap = 14 * math.sin(t * 10 + i)
        c.append(f"<path d='M{bx - 22:.1f} {y0 - flap:.1f} Q{bx - 10:.1f} {y0 - 6:.1f} {bx:.1f} {y0:.1f} Q{bx + 10:.1f} {y0 - 6:.1f} {bx + 22:.1f} {y0 - flap:.1f}' "
                 f"fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    # suelo: hierba + corte de tierra
    c.append(f"<rect x='0' y='{GROUND}' width='{W}' height='{H - GROUND}' fill='url(#soil)' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(0, W, 60):
        c.append(f"<circle cx='{i + 25}' cy='{1760 + 70 * ((i * 37) % 3)}' r='5' fill='#5a3620' opacity='0.6'/>")
    for x, y, r in STONES:
        c.append(f"<ellipse cx='{x}' cy='{y}' rx='{r}' ry='{r * 0.7:.0f}' fill='#b9a48e' stroke='{INK}' stroke-width='5'/>")
    # agua subterránea (brillo azul bajo las raíces)
    c.append(f"<path d='M0 1890 Q270 1860 540 1885 T1080 1880 L1080 1920 L0 1920 Z' fill='#4fb6ff' opacity='0.55'/>")
    # raíces
    for poly in ROOTS:
        d = "M" + " L".join(f"{x} {y}" for x, y in poly)
        c.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round' stroke-linejoin='round'/>"
                 f"<path d='{d}' fill='none' stroke='#8b5a2b' stroke-width='16' stroke-linecap='round' stroke-linejoin='round'/>")
    # hierba
    c.append(f"<path d='M0 {GROUND - 18} Q270 {GROUND - 40} 540 {GROUND - 22} T1080 {GROUND - 20} L1080 {GROUND + 12} L0 {GROUND + 12} Z' fill='#5dbb3f' stroke='{INK}' stroke-width='{LW}'/>")
    for i, x in enumerate(range(20, W, 70)):
        b = 6 * math.sin(t * 3 + i)
        c.append(f"<path d='M{x} {GROUND - 10} q{4 + b:.1f} -30 {10 + b:.1f} -38 M{x + 14} {GROUND - 10} q{-2 + b:.1f} -22 {-8 + b:.1f} -28' fill='none' stroke='#2f7a22' stroke-width='6' stroke-linecap='round'/>")
    for i, (x, y, col) in enumerate(FLOWERS):
        b = 4 * math.sin(t * 2.5 + i)
        c.append(f"<line x1='{x}' y1='{y + 10}' x2='{x + b:.1f}' y2='{y - 24}' stroke='#2f7a22' stroke-width='5'/>"
                 + "".join(f"<circle cx='{x + b + 11 * math.cos(a):.1f}' cy='{y - 30 + 11 * math.sin(a):.1f}' r='8' fill='{col}' stroke='{INK}' stroke-width='3'/>" for a in np.linspace(0, 6.28, 5, endpoint=False))
                 + f"<circle cx='{x + b:.1f}' cy='{y - 30}' r='6' fill='#ffb000' stroke='{INK}' stroke-width='3'/>")
    # gotas subiendo por raíces y tronco (desde 2,4 s; más rápidas en la revelación)
    inner = []
    if t > 2.4:
        speed = lerp(0.45, 1.2, seg(t, 4.6, REVELACION))
        for i, poly in enumerate(ROOTS):
            for j in range(2):
                k = ((t - 2.4) * speed + j * 0.5 + i * 0.17) % 1.0
                x, y = pt_on(poly, k)
                c.append(drop(x, y, 0.9, min(1, (t - 2.4) * 3)))
        for i, x in enumerate(TRUNK_LINES):
            for j in range(3):
                k = ((t - 2.6) * speed * 0.9 + j / 3 + i * 0.11) % 1.0
                if t > 2.6:
                    inner.append(drop(x, lerp(GROUND - 10, 1330, k), 0.8, min(1, (t - 2.6) * 3)))
    c.append(tree(t, rev, "".join(inner)))
    # vapor saliendo de las hojas (desde 4,6 s; estalla en la revelación)
    if t > 4.6:
        amt = seg(t, 4.6, REVELACION - 0.2)
        n = 1 + int(2 * amt) + int(3 * rev)
        for i, (x, y) in enumerate(VAPOR_SRC):
            for j in range(n):
                life = 1.4
                ph = ((t - 4.6) + j * life / n + i * 0.37) % life / life
                yy = y + 30 - ph * lerp(110, 140, rev)
                sc = lerp(0.5, 0.75, amt) * (1 + 0.3 * rev) * (0.7 + 0.4 * ph)
                op = math.sin(math.pi * ph) * lerp(0.6, 0.95, max(amt, rev))
                op *= clamp((yy - 960) / 140)   # se desvanece antes de subir a la zona de textos
                c.append(wisp(x + 12 * math.sin(t * 2 + i + j), yy, sc, op))
    # nube que se forma con el vapor sobre el árbol
    if rev > 0:
        c.append(cloud(540, lerp(1090, 1050, rev), lerp(0.3, 1.05, rev) + 0.02 * math.sin(t * 3), "#ffffff", rev))
        for i in range(10):
            a = i * 0.628 + t * 0.6
            rr = lerp(150, 430, rev)
            c.append(f"<circle cx='{540 + rr * math.cos(a):.1f}' cy='{1250 + 0.55 * rr * math.sin(a):.1f}' r='{lerp(4, 10, rev):.1f}' fill='#ffffff' opacity='{0.9 * (1 - seg(t, 8.6, 9.8)):.2f}'/>")
    s.append(zoom(540, 1500, z, "".join(c)))
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.45 * flash:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
