"""2026-12-12-c4 · Historia: la serpiente de luz de Chichén Itzá.

En los equinoccios, al atardecer, los escalones de la pirámide de El Castillo (Kukulcán) proyectan
sobre la escalera norte una fila de triángulos de luz y sombra (unos siete) que forman el cuerpo de
una serpiente y se une a la cabeza de serpiente de piedra de la base (NASA, Exploratorium).

Composición: pirámide escalonada de 9 terrazas con escalera central en la mitad de abajo; un tucán
original entra volando y se posa en una rama; el Sol baja hacia la derecha (oeste), el cielo pasa
del día al atardecer y en la REVELACION aparecen los triángulos de luz de arriba abajo, la cabeza de
piedra se ilumina y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.3
MUSICA = 8

rng = np.random.default_rng(1212)
CLOUDS = [(150, 560, 1.3), (760, 420, 1.0), (430, 800, 0.9), (980, 720, 1.1)]
SPARK = [(rng.uniform(0, 1), rng.uniform(-25, 25), rng.uniform(4, 9), rng.uniform(0, 6.28)) for _ in range(26)]
BIRDS = [(0, 0), (60, 30), (-50, 35), (120, 55)]

BASE_Y, TOP_Y = 1720, 1180
N_TER = 9
TER_H = (BASE_Y - TOP_Y) / N_TER


def hw_ter(i):
    return 470 - i * 32.0


def stair_in(y):
    """Borde exterior de la alfarda derecha (la escalera se estrecha hacia arriba)."""
    k = (y - TOP_Y) / (BASE_Y - TOP_Y)
    return 540 + lerp(86, 118, k)


def stair_out(y):
    """Borde exterior de la pared lateral de la escalera (sobresale más abajo)."""
    k = (y - TOP_Y) / (BASE_Y - TOP_Y)
    return stair_in(y) + 120 * k


def pyramid(t, dusk, rev):
    g = []
    front = mix("#e7cf98", "#9c7f6a", dusk)        # cara norte, va quedando en sombra
    front_dk = mix("#cdb178", "#7d6354", dusk)
    side_lit = mix("#f3dcaa", "#ffc27a", dusk)     # cara oeste, la ilumina el Sol poniente
    # sombra en el suelo
    g.append(f"<ellipse cx='560' cy='{BASE_Y + 18}' rx='560' ry='40' fill='#000' opacity='0.20'/>")
    # terrazas
    for i in range(N_TER):
        yb = BASE_Y - i * TER_H; yt = yb - TER_H
        hb = hw_ter(i); ht = hb - 10
        # lateral derecho (cara oeste) asomando: da volumen
        g.append(f"<path d='M{540 + hb:.0f} {yb:.0f} L{540 + hb + 26:.0f} {yb - 14:.0f} L{540 + ht + 26:.0f} {yt - 14:.0f} L{540 + ht:.0f} {yt:.0f} Z' "
                 f"fill='{side_lit}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        g.append(f"<path d='M{540 - hb:.0f} {yb:.0f} L{540 + hb:.0f} {yb:.0f} L{540 + ht:.0f} {yt:.0f} L{540 - ht:.0f} {yt:.0f} Z' "
                 f"fill='{front}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        # moldura de la terraza
        g.append(f"<rect x='{540 - ht:.0f}' y='{yt + 6:.0f}' width='{2 * ht:.0f}' height='12' fill='{front_dk}'/>")
        # paneles verticales
        for px in np.linspace(-ht + 40, ht - 40, 7):
            g.append(f"<line x1='{540 + px:.0f}' y1='{yt + 24:.0f}' x2='{540 + px:.0f}' y2='{yb - 8:.0f}' stroke='{front_dk}' stroke-width='5'/>")
    # pared lateral derecha de la escalera (donde se dibuja la serpiente)
    wall_col = mix("#c9a873", "#4a3430", seg(t, 4.6, 6.9))
    pts_in = [(stair_in(y), y) for y in np.linspace(TOP_Y, BASE_Y, 12)]
    pts_out = [(stair_out(y), y) for y in np.linspace(BASE_Y, TOP_Y, 12)]
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts_in + pts_out) + " Z"
    g.append(f"<path d='{d}' fill='{wall_col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # triángulos de luz: aparecen de arriba abajo (la serpiente "baja")
    nT = 7
    for k in range(nT):
        ya = TOP_Y + 20 + k * (BASE_Y - TOP_Y - 20) / nT
        yb = TOP_Y + 20 + (k + 1) * (BASE_Y - TOP_Y - 20) / nT
        ym = (ya + yb) / 2
        a = seg(t, 6.75 + k * 0.13, 6.95 + k * 0.13)
        if a <= 0:
            continue
        glow = 0.85 + 0.15 * math.sin(t * 9 + k)
        tri = (f"M{stair_out(ya) - 4:.0f} {ya + 4:.0f} L{stair_out(yb) - 4:.0f} {yb - 4:.0f} "
               f"L{stair_in(ym) + 6:.0f} {ym:.0f} Z")
        g.append(f"<path d='{tri}' fill='#ffd75e' opacity='{0.45 * a:.2f}' stroke='#fff3b0' stroke-width='22' stroke-linejoin='round'/>")
        g.append(f"<path d='{tri}' fill='{mix('#ffd75e', '#fff6c8', glow - 0.85)}' opacity='{a:.2f}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # escalera
    sl = TOP_Y
    g.append(f"<path d='M{540 - 118} {BASE_Y} L{540 + 118} {BASE_Y} L{540 + 86} {sl} L{540 - 86} {sl} Z' fill='{mix('#efdcac', '#a98c74', dusk)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for y in np.linspace(sl + 16, BASE_Y - 10, 30):
        k = (y - TOP_Y) / (BASE_Y - TOP_Y); w = lerp(62, 86, k)
        g.append(f"<line x1='{540 - w:.0f}' y1='{y:.0f}' x2='{540 + w:.0f}' y2='{y:.0f}' stroke='{mix('#bfa173', '#6e5546', dusk)}' stroke-width='4'/>")
    # alfardas (barandillas de piedra)
    for s in (-1, 1):
        g.append(f"<path d='M{540 + s * 118} {BASE_Y} L{540 + s * 92} {BASE_Y} L{540 + s * 64} {sl} L{540 + s * 86} {sl} Z' fill='{mix('#dcc290', '#8e735f', dusk)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # plataforma y templo
    g.append(f"<rect x='{540 - 200}' y='{TOP_Y - 14}' width='400' height='22' rx='4' fill='{front_dk}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M{540 + 130} {TOP_Y - 14} L{540 + 150} {TOP_Y - 26} L{540 + 150} {TOP_Y - 108} L{540 + 130} {TOP_Y - 96} Z' fill='{side_lit}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<rect x='{540 - 130}' y='{TOP_Y - 96}' width='260' height='84' fill='{front}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='{540 - 142}' y='{TOP_Y - 128}' width='284' height='36' rx='4' fill='{front_dk}' stroke='{INK}' stroke-width='7'/>")
    for px in range(-120, 121, 40):
        g.append(f"<rect x='{540 + px - 8}' y='{TOP_Y - 122}' width='16' height='24' fill='{front}' stroke='{INK}' stroke-width='4'/>")
    for dx, w in ((-70, 34), (0, 46), (70, 34)):
        g.append(f"<rect x='{540 + dx - w / 2:.0f}' y='{TOP_Y - 78}' width='{w}' height='66' rx='5' fill='#3a2a24' stroke='{INK}' stroke-width='6'/>")
    return "".join(g)


def serpent_head(t, cx, cy, flip, lit):
    """Cabeza de serpiente de piedra al pie de la alfarda (vista de frente)."""
    stone = mix("#d9c08d", "#ffd56a", lit)
    g = [f"<g transform='translate({cx},{cy}) scale({flip},1)'>"]
    if lit > 0:
        g.append(f"<circle cx='0' cy='10' r='{110 + 12 * math.sin(t * 8):.0f}' fill='#ffe27a' opacity='{0.45 * lit:.2f}'/>")
    # penacho de plumas (serpiente emplumada)
    for px, rot in ((-46, -24), (0, 0), (46, 24)):
        g.append(f"<g transform='translate({px},-64) rotate({rot})'><path d='M-14 6 Q-20 -40 0 -48 Q20 -40 14 6 Z' fill='{mix('#8fbf6a', '#ffe58a', lit)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    g.append(f"<path d='M-88 -24 Q-82 -70 -30 -72 L30 -72 Q82 -70 88 -24 L92 30 Q88 66 52 70 L-52 70 Q-88 66 -92 30 Z' fill='{stone}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # boca abierta con colmillos y lengua bífida
    g.append(f"<path d='M-70 16 Q0 36 70 16 L62 58 Q0 70 -62 58 Z' fill='#7a2e28' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for fx in (-44, 44):
        g.append(f"<path d='M{fx - 10} 22 L{fx} 46 L{fx + 10} 23 Z' fill='#fff8e8' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    g.append(f"<path d='M0 40 L0 70 M0 70 L-12 86 M0 70 L12 86' stroke='#e2465a' stroke-width='7' fill='none' stroke-linecap='round'/>")
    # orificios nasales
    for nx in (-16, 16):
        g.append(f"<ellipse cx='{nx}' cy='-2' rx='6' ry='4' fill='{INK}'/>")
    # ojos a los lados: cerrados (piedra dormida) hasta que llega la luz
    open_k = clamp(lit * 1.3)
    blink = 0.12 if (t % 2.3) < 0.12 and lit > 0.9 else 1.0
    for ex in (-52, 52):
        g.append(f"<ellipse cx='{ex}' cy='-34' rx='20' ry='{max(3, 16 * open_k * blink):.1f}' fill='{mix('#8a6f52', '#fff7d0', open_k)}' stroke='{INK}' stroke-width='6'/>")
        if open_k * blink > 0.3:
            g.append(f"<ellipse cx='{ex}' cy='-33' rx='5' ry='{12 * open_k * blink:.1f}' fill='{INK}'/>"
                     f"<circle cx='{ex - 5}' cy='-39' r='4' fill='#fff'/>")
    # escamas
    for sx in (-30, 0, 30):
        g.append(f"<path d='M{sx - 12} -56 Q{sx} -46 {sx + 12} -56' stroke='{mix('#a88b5c', '#e0a838', lit)}' stroke-width='5' fill='none'/>")
    g.append("</g>")
    return "".join(g)


def toucan(t):
    """Tucán original: cuerpo negro, babero blanco y pico grande naranja con punta negra."""
    land = seg(t, 0, 1.5)
    x = lerp(-90, 205, land); y = lerp(1330, 1525, land) - 60 * math.sin(math.pi * land)
    flying = t < 1.5
    flap = math.sin(t * 26) if flying else 0
    bob = 0 if flying else 4 * math.sin(t * 3.2)
    look = seg(t, 6.8, 7.5)                    # gira la cabeza hacia la escalera
    blink = 0.12 if (t % 2.7) < 0.13 else 1.0
    g = [f"<g transform='translate({x:.1f},{y + bob:.1f})'>"]
    # cola
    g.append(f"<path d='M-30 40 L-58 118 L-24 112 L-8 48 Z' fill='#1d1b22' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<ellipse cx='0' cy='10' rx='48' ry='62' fill='#1d1b22' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M8 -36 Q46 -20 40 22 Q22 30 10 10 Z' fill='#fff6e0' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M8 22 Q26 34 36 24' stroke='#e2465a' stroke-width='9' fill='none' stroke-linecap='round'/>")
    # ala
    wing_rot = -50 * flap - (0 if flying else 0)
    g.append(f"<g transform='translate(-10,0) rotate({wing_rot:.1f})'>"
             f"<path d='M0 -10 Q-46 10 -40 62 Q-6 40 10 4 Z' fill='#2c2933' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # cabeza
    g.append(f"<g transform='translate(12,-46) rotate({lerp(0, 8, look):.1f})'>")
    g.append(f"<circle cx='0' cy='0' r='34' fill='#1d1b22' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='12' cy='-2' rx='15' ry='{15 * blink:.1f}' fill='#7fd6c8' stroke='{INK}' stroke-width='5'/>")
    if blink > 0.5:
        g.append(f"<circle cx='{15 + 3 * look:.1f}' cy='-1' r='6.5' fill='{INK}'/><circle cx='{12 + 3 * look:.1f}' cy='-4' r='2.6' fill='#fff'/>")
    # pico grande
    g.append(f"<path d='M22 -14 Q86 -26 112 6 Q96 14 64 14 Q38 14 24 12 Z' fill='#ff9a2e' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M24 2 Q70 4 106 4' stroke='{INK}' stroke-width='4' fill='none'/>")
    g.append(f"<path d='M98 -6 Q108 -2 112 6 Q104 9 96 8 Z' fill='#1d1b22'/>")
    g.append(f"<path d='M24 -12 Q44 -18 52 -16 L48 -2 L24 -2 Z' fill='#7ed957' opacity='0.9'/>")
    g.append("</g>")
    # patas
    if not flying:
        g.append(f"<path d='M-8 70 L-12 86 M14 70 L14 86' stroke='#5a6ea8' stroke-width='8' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    dusk = seg(t, 2.6, 7.4)
    rev = seg(t, REVELACION - 0.2, REVELACION + 0.5)
    top = mix("#3f9be0", "#3b2a72", dusk); mid = mix("#8fd0f2", "#d8607e", dusk); low = mix("#f4e8b8", "#ffb24a", dusk)
    sun_x = lerp(820, 930, seg(t, 0, 9)); sun_y = lerp(640, 1150, seg(t, 0, 9))
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='sunglow'><stop offset='0' stop-color='#fff4c8' stop-opacity='0.9'/><stop offset='1' stop-color='{mix('#fff0b0', '#ff8a3a', dusk)}' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='magic'><stop offset='0' stop-color='#fff1a0' stop-opacity='{0.55 * rev:.3f}'/><stop offset='1' stop-color='#ffb84a' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # cámara: acercamiento suave desde el principio y zoom fuerte en la revelación
    z = 1.0 + 0.035 * seg(t, 0, 7) + 0.2 * seg(t, REVELACION - 0.3, 8.1)
    cx, cy = 660, 1560
    s.append(f"<g transform='translate({cx},{cy}) scale({z:.4f}) translate({-cx},{-cy})'>")
    # Sol
    s.append(f"<circle cx='{sun_x:.0f}' cy='{sun_y:.0f}' r='260' fill='url(#sunglow)'/>")
    s.append(f"<circle cx='{sun_x:.0f}' cy='{sun_y:.0f}' r='78' fill='{mix('#fff8d8', '#ffcf6a', dusk)}' stroke='{mix('#ffd86a', '#ff7a3a', dusk)}' stroke-width='8'/>")
    # nubes
    for i, (ccx, ccy, sc) in enumerate(CLOUDS):
        dx = (t * (10 + 4 * i)) % 1500 - 250
        col = mix("#ffffff", "#ffc2a8", dusk)
        s.append(f"<g transform='translate({(ccx + dx) % 1500 - 250:.0f},{ccy}) scale({sc})' opacity='0.9'>"
                 f"<path d='M0 50 Q10 0 70 14 Q100 -34 160 4 Q220 -12 236 50 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # bandada lejana
    bx = lerp(-150, 1250, (t / 10)); by = 1120 + 12 * math.sin(t * 2)
    for ox, oy in BIRDS:
        w = 14 * math.sin(t * 12 + ox)
        s.append(f"<path d='M{bx + ox - 18:.0f} {by + oy + w * 0.3:.0f} Q{bx + ox - 8:.0f} {by + oy - 10 - w:.0f} {bx + ox:.0f} {by + oy:.0f} Q{bx + ox + 8:.0f} {by + oy - 10 - w:.0f} {bx + ox + 18:.0f} {by + oy + w * 0.3:.0f}' "
                 f"stroke='{mix('#2a3a5a', '#3a1f2a', dusk)}' stroke-width='5' fill='none' stroke-linecap='round'/>")
    # selva lejana
    j1 = mix("#3f9a5c", "#3a4a4a", dusk); j2 = mix("#2f8048", "#2c3a3c", dusk)
    s.append(f"<path d='M0 1400 Q60 1330 130 1380 Q200 1310 280 1370 Q360 1320 440 1380 Q520 1330 600 1375 Q690 1315 770 1372 Q850 1330 930 1380 Q1010 1320 1080 1370 L1080 1920 L0 1920 Z' fill='{j1}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 1500 Q90 1440 180 1490 Q280 1430 380 1495 L700 1495 Q800 1440 900 1490 Q990 1440 1080 1480 L1080 1920 L0 1920 Z' fill='{j2}' stroke='{INK}' stroke-width='{LW}'/>")
    # explanada de hierba
    s.append(f"<path d='M0 1690 L1080 1690 L1080 1920 L0 1920 Z' fill='{mix('#8fcf5a', '#5e7a44', dusk)}' stroke='{INK}' stroke-width='{LW}'/>")
    for gx in range(30, 1080, 90):
        gy = 1800 + (gx * 37) % 90
        s.append(f"<path d='M{gx} {gy} l8 -22 l6 22 l8 -18 l4 18' stroke='{mix('#5fa83c', '#3e5a30', dusk)}' stroke-width='5' fill='none' stroke-linejoin='round'/>")
    # halo mágico tras la escalera
    s.append(f"<circle cx='{stair_out(1450):.0f}' cy='1450' r='520' fill='url(#magic)'/>")
    s.append(pyramid(t, dusk, rev))
    lit = seg(t, 7.55, 7.95)
    s.append(serpent_head(t, 540 - 112, 1748, -1, 0))
    s.append(serpent_head(t, 540 + 112, 1748, 1, lit))
    # chispas a lo largo del cuerpo de luz
    if rev > 0:
        for u, off, r, ph in SPARK:
            yy = lerp(TOP_Y + 30, BASE_Y - 20, (u + t * 0.25) % 1)
            a = rev * (0.5 + 0.5 * math.sin(t * 7 + ph))
            s.append(f"<circle cx='{stair_out(yy) - 20 + off:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fff6c0' opacity='{a:.2f}'/>")
    # rama en primer plano y tucán
    s.append(f"<path d='M-20 1640 Q120 1600 300 1622' stroke='{INK}' stroke-width='40' fill='none' stroke-linecap='round'/>"
             f"<path d='M-20 1640 Q120 1600 300 1622' stroke='{mix('#8a5a3a', '#5a3a2a', dusk)}' stroke-width='26' fill='none' stroke-linecap='round'/>")
    for lx, ly, rot in ((40, 1610, -30), (250, 1606, 20), (150, 1660, 160)):
        sway = 6 * math.sin(t * 2 + lx)
        s.append(f"<g transform='translate({lx},{ly}) rotate({rot + sway:.1f})'><path d='M0 0 Q40 -34 96 -6 Q44 20 0 0 Z' fill='{mix('#4cb36a', '#3a6a4a', dusk)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    s.append(toucan(t))
    # hojas grandes en la esquina inferior derecha
    for lx, ly, rot, sc in ((1040, 1880, -140, 1.8), (990, 1930, -110, 1.6)):
        sway = 5 * math.sin(t * 1.7 + lx)
        s.append(f"<g transform='translate({lx},{ly}) rotate({rot + sway:.1f}) scale({sc})'><path d='M0 0 Q50 -40 120 -8 Q56 26 0 0 Z' fill='{mix('#3fa45c', '#2e5a3e', dusk)}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M6 0 Q60 -10 112 -8' stroke='{INK}' stroke-width='3' fill='none'/></g>")
    s.append("</g>")
    # destello en la revelación
    flash = clamp(1 - abs(t - (REVELACION + 0.1)) / 0.35)
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff3c0' opacity='{0.35 * flash:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
