"""2026-12-03-c4 · Récords: el castillo de arena más alto del mundo (21,16 m, Blokhus, Dinamarca, 2021).

Un cangrejito junto a un castillo de arena "normal" (tamaño cubo); de pronto el castillo crece y crece
hasta convertirse en un castillo gigante con banderas al atardecer (revelación).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.2    # el castillo llega a su tamaño gigante: banderas, luz dorada y zoom
MUSICA = 6

rng = np.random.default_rng(12)
SPARKS = [(rng.uniform(0, W), rng.uniform(1160, 1320), rng.uniform(3, 7), rng.uniform(0, 6.28)) for _ in range(26)]
GRAINS = [(rng.uniform(-300, 300), rng.uniform(0, 1), rng.uniform(4, 9), rng.uniform(0, 6.28)) for _ in range(40)]
SHELLS = [(90, 1860, 0.9, "#ffd1dc"), (980, 1880, 1.1, "#fff1c9"), (640, 1890, 0.8, "#ffe0b8"), (1010, 1620, 0.7, "#ffd1dc")]
GLITTER = [(rng.uniform(-420, 420), rng.uniform(-760, 40), rng.uniform(8, 18), rng.uniform(0, 6.28)) for _ in range(30)]

CX, BASE_Y = 440, 1730          # centro de la base del castillo
SAND = "#f4c77c"; SAND_D = "#dba55a"; SAND_L = "#fbe0a8"; WIN = "#7a4a22"


def almenas(x0, x1, y, alto=34, n=None, fill=SAND):
    """Muro con almenas: rectángulo de x0 a x1 cuya parte superior está en y (dientes por encima)."""
    w = x1 - x0
    n = n or max(3, int(w / 70))
    paso = w / (2 * n - 1)
    pts = [(x0, y + 30), (x0, y - alto)]
    for i in range(2 * n - 1):
        xb = x0 + (i + 1) * paso
        if i % 2 == 0:
            pts += [(xb, y - alto)] + ([(xb, y)] if i < 2 * n - 2 else [])
        else:
            pts += [(xb, y), (xb, y - alto)]
    pts.append((x1, y + 30))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + " Z"
    return f"<path d='{d}' fill='{fill}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"


def ventana(x, y, w=34, h=50):
    return (f"<path d='M{x - w/2:.1f} {y + h/2:.1f} L{x - w/2:.1f} {y - h/2 + w/2:.1f} "
            f"A{w/2:.1f} {w/2:.1f} 0 0 1 {x + w/2:.1f} {y - h/2 + w/2:.1f} L{x + w/2:.1f} {y + h/2:.1f} Z' "
            f"fill='{WIN}' stroke='{INK}' stroke-width='6'/>")


def bandera(x, y, t, k, col="#ff4d5a", fase=0.0):
    """Mástil con bandera ondeando; k = 0..1 (aparece con rebote)."""
    if k <= 0: return ""
    o = 10 * math.sin(t * 7 + fase)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({k:.3f})'>"
            f"<line x1='0' y1='0' x2='0' y2='-110' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
            f"<path d='M2 -108 Q40 {-118 + o:.1f} 80 {-96 + o:.1f} Q42 {-84 - o*0.5:.1f} 2 -70 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def castillo(t, s, flags):
    """Castillo de arena en coordenadas locales (base en 0,0; hacia arriba y negativo), escala s."""
    g = [f"<g transform='translate({CX},{BASE_Y}) scale({s:.4f})'>"]
    g.append(f"<ellipse cx='0' cy='8' rx='380' ry='34' fill='#000' opacity='0.18'/>")
    # torres laterales
    for tx in (-300, 300):
        g.append(f"<rect x='{tx - 70}' y='-300' width='140' height='300' fill='{SAND}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(almenas(tx - 85, tx + 85, -300, 36, 3))
        g.append(ventana(tx, -190, 36, 60))
        g.append(f"<path d='M{tx - 70} -80 Q{tx} -60 {tx + 70} -86' fill='none' stroke='{SAND_D}' stroke-width='7'/>")
    # muro bajo (nivel 1)
    g.append(f"<rect x='-240' y='-220' width='480' height='220' fill='{SAND}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(almenas(-250, 250, -220, 32, 5))
    g.append(f"<path d='M-60 0 L-60 -90 A60 60 0 0 1 60 -90 L60 0 Z' fill='{WIN}' stroke='{INK}' stroke-width='{LW}'/>")
    for wx in (-160, 160): g.append(ventana(wx, -130, 34, 52))
    g.append(f"<path d='M-230 -40 Q-120 -26 -70 -44 M70 -44 Q140 -28 230 -46' fill='none' stroke='{SAND_D}' stroke-width='7'/>")
    # nivel 2
    g.append(f"<rect x='-170' y='-420' width='340' height='200' fill='{SAND_L}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(almenas(-180, 180, -420, 30, 4, SAND_L))
    for wx in (-90, 0, 90): g.append(ventana(wx, -320, 32, 50))
    g.append(f"<path d='M-160 -250 Q-60 -236 0 -252 Q80 -238 160 -256' fill='none' stroke='{SAND_D}' stroke-width='7'/>")
    # nivel 3
    g.append(f"<rect x='-110' y='-570' width='220' height='150' fill='{SAND}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(almenas(-120, 120, -570, 28, 3))
    for wx in (-45, 45): g.append(ventana(wx, -490, 28, 44))
    # torre central con tejado cónico
    g.append(f"<rect x='-55' y='-660' width='110' height='90' fill='{SAND_L}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(ventana(0, -612, 26, 40))
    g.append(f"<path d='M-75 -655 L0 -760 L75 -655 Z' fill='{SAND_D}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # conchas decorativas
    for sx, sy in ((-200, -60), (200, -66), (-120, -380), (120, -384), (0, -530)):
        g.append(f"<path d='M{sx - 16} {sy} A16 16 0 0 1 {sx + 16} {sy} Z' fill='#ffb3c1' stroke='{INK}' stroke-width='4'/>")
    # banderas (aparecen en la revelación)
    g.append(bandera(0, -755, t, flags[0], "#ff4d5a", 0))
    g.append(bandera(-300, -336, t, flags[1], "#3fa9f5", 1.3))
    g.append(bandera(300, -336, t, flags[2], "#ffd23f", 2.4))
    g.append("</g>")
    return "".join(g)


def cubo(x, y):
    return (f"<g transform='translate({x},{y}) rotate(-14)'>"
            f"<path d='M-55 -70 L55 -70 L42 40 L-42 40 Z' fill='#3fa9f5' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='-70' rx='55' ry='14' fill='#2a7fc4' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-52 -66 Q0 -150 52 -66' fill='none' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='-42' y='-20' width='84' height='16' fill='#ffd23f' stroke='{INK}' stroke-width='5'/></g>"
            f"<g transform='translate({x + 95},{y + 30}) rotate(28)'>"
            f"<rect x='-7' y='-80' width='14' height='80' rx='6' fill='#ff8a3d' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-26 0 L26 0 L20 46 Q0 62 -20 46 Z' fill='#ff8a3d' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def cangrejo(t):
    """Cangrejito original: caparazón ancho, ojos en pedúnculos, dos pinzas y seis patas."""
    x = lerp(1050, 850, seg(t, 0, 2.2))
    walking = t < 2.3
    asust = seg(t, 5.2, 6.0)                     # se asusta y retrocede un poco
    x += 25 * asust
    hop = 0
    if t > REVELACION: hop = -46 * abs(math.sin((t - REVELACION) * 5.5)) * math.exp(-(t - REVELACION) * 1.2)
    bob = 5 * math.sin(t * 20) if walking else 3 * math.sin(t * 2.6)
    y = 1745 + bob + hop
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    look_up = seg(t, 5.0, 6.0)
    pup_dy = lerp(3, -9, look_up); pup_dx = lerp(-6, -9, look_up)
    eye_r = lerp(20, 24, look_up)
    snap = 0.5 + 0.5 * math.sin(t * 9)          # pinzas que se abren y cierran
    leg = 14 * math.sin(t * 18) if walking else 3 * math.sin(t * 3)
    c, cd = "#ff6a4a", "#d94a30"
    g = [f"<g transform='translate({x:.1f},{y:.1f})'>",
         f"<ellipse cx='0' cy='70' rx='120' ry='16' fill='#000' opacity='0.18'/>"]
    # patas
    for side in (-1, 1):
        for i, (ox, oy) in enumerate(((60, 14), (72, 30), (64, 44))):
            sw = leg * (1 if i % 2 == 0 else -1)
            g.append(f"<path d='M{side*ox:.1f} {oy} Q{side*(ox + 40):.1f} {oy - 14 + sw:.1f} {side*(ox + 52):.1f} {oy + 34 + sw*0.5:.1f}' "
                     f"fill='none' stroke='{INK}' stroke-width='17' stroke-linecap='round'/>"
                     f"<path d='M{side*ox:.1f} {oy} Q{side*(ox + 40):.1f} {oy - 14 + sw:.1f} {side*(ox + 52):.1f} {oy + 34 + sw*0.5:.1f}' "
                     f"fill='none' stroke='{cd}' stroke-width='8' stroke-linecap='round'/>")
    # brazos y pinzas
    for side in (-1, 1):
        lift = lerp(0, -30, look_up) + (-20 * abs(math.sin((t - REVELACION) * 6)) if t > REVELACION else 0)
        ax, ay = side * 108, -38 + lift
        g.append(f"<path d='M{side*62} -6 Q{side*96} -6 {ax:.1f} {ay + 10:.1f}' fill='none' stroke='{INK}' stroke-width='19' stroke-linecap='round'/>"
                 f"<path d='M{side*62} -6 Q{side*96} -6 {ax:.1f} {ay + 10:.1f}' fill='none' stroke='{c}' stroke-width='10' stroke-linecap='round'/>")
        ang = 14 + 18 * snap
        g.append(f"<g transform='translate({ax:.1f},{ay:.1f}) scale({side},1)'>"
                 f"<path d='M-18 6 Q-6 -58 36 -46 Q14 -26 10 -6 Z' fill='{c}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<g transform='rotate({ang:.1f},10,-2)'><path d='M-14 8 Q20 6 40 -16 Q30 18 -4 22 Z' fill='{c}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>"
                 f"<circle cx='-4' cy='8' r='24' fill='{c}' stroke='{INK}' stroke-width='7'/></g>")
    # caparazón
    g.append(f"<path d='M-92 26 Q-100 -46 0 -52 Q100 -46 92 26 Q60 56 0 56 Q-60 56 -92 26 Z' fill='{c}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-56 -24 Q0 -40 56 -24' fill='none' stroke='#ff9a7a' stroke-width='9' stroke-linecap='round'/>")
    for sx in (-48, 48): g.append(f"<circle cx='{sx}' cy='18' r='9' fill='#ff9aa8' opacity='0.8'/>")
    # boca
    mouth = lerp(0, 1, look_up)
    if mouth < 0.5:
        g.append(f"<path d='M-20 20 Q0 36 20 20' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='0' cy='26' rx='13' ry='{12 + 4*mouth:.1f}' fill='#7a1f1f' stroke='{INK}' stroke-width='6'/>")
    # ojos en pedúnculos
    for side in (-1, 1):
        sx = side * 30 + 4 * math.sin(t * 2 + side)
        g.append(f"<line x1='{side*20}' y1='-44' x2='{sx:.1f}' y2='-100' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                 f"<line x1='{side*20}' y1='-44' x2='{sx:.1f}' y2='-100' stroke='{c}' stroke-width='6' stroke-linecap='round'/>")
        g.append(f"<circle cx='{sx:.1f}' cy='-110' r='{eye_r:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<g transform='translate({sx + pup_dx*0.6:.1f},{-110 + pup_dy:.1f}) scale(1,{blink})'><circle r='10' fill='{INK}'/>"
                 f"<circle cx='-3' cy='-4' r='4' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    grow = seg(t, 5.0, REVELACION)
    k = ease(grow)
    s = lerp(0.31, 0.9, k * k * (1.6 - 0.6 * k))   # arranca despacio y se dispara
    rev = seg(t, REVELACION - 0.1, REVELACION + 0.8)
    dusk = seg(t, 7.2, 8.2)
    shake = 6 * math.sin(t * 60) * (seg(t, 5.0, 5.4) - seg(t, 7.2, REVELACION)) if 5.0 < t < REVELACION else 0
    top = mix("#7fd0ff", "#c9a8e8", dusk * 2) if dusk < 0.5 else mix("#c9a8e8", "#ff9a6b", dusk * 2 - 1); mid = mix("#bfe8ff", "#ffc48a", dusk); low = mix("#e8f7ff", "#ffe2a8", dusk)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#2f8fd8', '#4a7fc8', dusk)}'/>"
            f"<stop offset='1' stop-color='{mix('#5cc8e8', '#7ab8d8', dusk)}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff6cf' stop-opacity='{0.9*rev:.3f}'/>"
            f"<stop offset='0.45' stop-color='#ffd36b' stop-opacity='{0.6*rev:.3f}'/><stop offset='1' stop-color='#ff9a3d' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='sunglow'><stop offset='0' stop-color='#fff8d8' stop-opacity='0.8'/><stop offset='1' stop-color='#ffd27a' stop-opacity='0'/></radialGradient>")
    out = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
           f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.10 * seg(t, REVELACION, 10)
    fx, fy = CX + 140, 1500
    out.append(f"<g transform='translate({fx},{fy}) scale({z:.4f}) translate({-fx},{-fy})'>")
    # sol que baja
    sun_y = lerp(820, 1080, seg(t, 0, 10)); sun_x = 860
    out.append(f"<circle cx='{sun_x}' cy='{sun_y:.0f}' r='230' fill='url(#sunglow)'/>")
    out.append(f"<circle cx='{sun_x}' cy='{sun_y:.0f}' r='74' fill='{mix('#fff3b0', '#ffb347', dusk)}' stroke='{mix('#ffd23f', '#ff7a3d', dusk)}' stroke-width='8'/>")
    # nubes lentas
    for i, (cx, cy, sc) in enumerate([(150, 760, 1.3), (760, 600, 1.0), (420, 930, 0.9)]):
        dx = (t * 12 * (1 + 0.4 * i)) % 1500 - 250
        col = mix("#ffffff", "#ffe1cc", dusk)
        out.append(f"<g transform='translate({cx + dx - 300:.0f},{cy}) scale({sc})'>"
                   f"<path d='M0 50 Q-10 0 50 6 Q80 -40 140 -6 Q200 -24 220 30 Q250 50 220 60 L10 60 Q-10 60 0 50 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # mar
    out.append(f"<rect x='-100' y='1150' width='1280' height='260' fill='url(#sea)' stroke='{INK}' stroke-width='{LW}'/>")
    for i, yy in enumerate((1200, 1250, 1300)):
        off = (t * (30 + 12 * i)) % 160
        d = "".join(f"M{x0 - off:.0f} {yy} q20 -12 40 0 " for x0 in range(-160, 1300, 160))
        out.append(f"<path d='{d}' fill='none' stroke='#e6f8ff' stroke-width='5' stroke-linecap='round' opacity='0.8'/>")
    for sx, sy, sr, ph in SPARKS:
        a = 0.5 + 0.5 * math.sin(t * 4 + ph)
        out.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr*a:.1f}' fill='#fff' opacity='{0.8*a:.2f}'/>")
    # orilla con espuma que va y viene
    wv = 18 * math.sin(t * 1.6)
    out.append(f"<path d='M-20 {1360 + wv:.0f} Q140 {1330 + wv:.0f} 300 {1365 + wv:.0f} T620 {1360 + wv:.0f} T940 {1362 + wv:.0f} T1100 {1350 + wv:.0f} L1100 1420 L-20 1420 Z' fill='#fdfcf2' stroke='{INK}' stroke-width='7'/>")
    # arena
    out.append(f"<path d='M-20 {1395 + wv*0.6:.0f} Q260 1370 540 1392 T1100 1385 L1100 1940 L-20 1940 Z' fill='#f7d79a' stroke='{INK}' stroke-width='{LW}'/>")
    out.append(f"<path d='M-20 1500 Q300 1470 600 1500 T1100 1490' fill='none' stroke='#ebc27c' stroke-width='10' opacity='0.8'/>")
    for x0, y0, sc, col in SHELLS:
        out.append(f"<g transform='translate({x0},{y0}) scale({sc})'><path d='M-24 10 Q-26 -26 0 -30 Q26 -26 24 10 Z' fill='{col}' stroke='{INK}' stroke-width='6'/>"
                   + "".join(f"<line x1='0' y1='8' x2='{dx}' y2='-24' stroke='{INK}' stroke-width='3'/>" for dx in (-14, 0, 14)) + "</g>")
    # halo dorado de la revelación
    if rev > 0:
        out.append(f"<circle cx='{CX}' cy='{BASE_Y - 380}' r='{lerp(300, 620, rev):.0f}' fill='url(#halo)'/>")
        for i in range(12):
            a = i * math.pi / 6 + t * 0.4
            r1, r2 = 380, lerp(420, 720, rev)
            out.append(f"<line x1='{CX + r1*math.cos(a):.0f}' y1='{BASE_Y - 380 + r1*math.sin(a):.0f}' x2='{CX + r2*math.cos(a):.0f}' "
                       f"y2='{BASE_Y - 380 + r2*math.sin(a):.0f}' stroke='#fff2b8' stroke-width='14' stroke-linecap='round' opacity='{0.55*rev:.2f}'/>")
    # castillo
    flags = [rebote(t, REVELACION + 0.05, 0.5), rebote(t, REVELACION + 0.25, 0.5), rebote(t, REVELACION + 0.4, 0.5)]
    out.append(f"<g transform='translate({shake:.1f},0)'>{castillo(t, s, flags)}</g>")
    # granos de arena que caen mientras crece
    if 5.0 < t < REVELACION + 0.6:
        hh = 760 * s
        for gx, gy, gr, ph in GRAINS:
            yy = BASE_Y - hh * (1 - ((gy + t * 1.3) % 1))
            out.append(f"<circle cx='{CX + gx * s + 6*math.sin(t*5 + ph):.0f}' cy='{yy:.0f}' r='{gr:.1f}' fill='{SAND_D}' stroke='{INK}' stroke-width='2'/>")
    # brillos tras la revelación
    if t > REVELACION:
        for gx, gy, gr, ph in GLITTER:
            a = clamp(0.5 + 0.5 * math.sin(t * 6 + ph)) * seg(t, REVELACION, REVELACION + 0.4)
            px, py = CX + gx, BASE_Y + gy
            out.append(f"<path d='M{px:.0f} {py - gr*1.6:.0f} L{px + gr*0.4:.0f} {py:.0f} L{px:.0f} {py + gr*1.6:.0f} L{px - gr*0.4:.0f} {py:.0f} Z "
                       f"M{px - gr*1.6:.0f} {py:.0f} L{px:.0f} {py - gr*0.4:.0f} L{px + gr*1.6:.0f} {py:.0f} L{px:.0f} {py + gr*0.4:.0f} Z' fill='#fffbe0' opacity='{a:.2f}'/>")
    out.append(cubo(150, 1830))
    out.append(cangrejo(t))
    out.append("</g></svg>")
    return "".join(out)
