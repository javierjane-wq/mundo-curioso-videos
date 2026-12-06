"""Más de la mitad de los huesos del cuerpo están en las manos y los pies.

Un esqueleto simpático entra andando en un aula de ciencias, saluda, niega con la cabeza cuando
se iluminan el cráneo y las costillas y, en la REVELACION, levanta los brazos: manos y pies
brillan en amarillo (27 huesos en cada mano, 26 en cada pie = 106 de 206) mientras la sala se
oscurece y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 6.8   # manos y pies se encienden en amarillo
MUSICA = 5

BONE = "#fff4dc"
GLOW = "#ffd23f"

rng = np.random.default_rng(46)
MOTES = [(rng.uniform(0, W), rng.uniform(0, 1700), rng.uniform(3, 7), rng.uniform(15, 45), rng.uniform(0, 6.28)) for _ in range(34)]
DOTS = [(x, y) for y in range(70, 1600, 110) for x in range(((y // 110) % 2) * 55 + 30, W, 110)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(60, 190), rng.uniform(0, 1)) for _ in range(14)]


def bone(x1, y1, x2, y2, w, col, ink=6):
    """Hueso de dibujo animado: barra con dos nudos en cada extremo."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    px, py = -dy / L, dx / L
    rk = w * 0.62
    knobs = [(x1 + px * w * 0.38, y1 + py * w * 0.38), (x1 - px * w * 0.38, y1 - py * w * 0.38),
             (x2 + px * w * 0.38, y2 + py * w * 0.38), (x2 - px * w * 0.38, y2 - py * w * 0.38)]
    o = [f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{INK}' stroke-width='{w + 2 * ink:.1f}' stroke-linecap='round'/>"]
    o += [f"<circle cx='{kx:.1f}' cy='{ky:.1f}' r='{rk + ink:.1f}' fill='{INK}'/>" for kx, ky in knobs]
    o.append(f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{col}' stroke-width='{w:.1f}' stroke-linecap='round'/>")
    o += [f"<circle cx='{kx:.1f}' cy='{ky:.1f}' r='{rk:.1f}' fill='{col}'/>" for kx, ky in knobs]
    return "".join(o)


def seg_line(x1, y1, x2, y2, w, col, ink=4):
    """Falange: cápsula sencilla."""
    return (f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{INK}' stroke-width='{w + 2 * ink:.1f}' stroke-linecap='round'/>"
            f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{col}' stroke-width='{w:.1f}' stroke-linecap='round'/>")


def hand(wx, wy, ang, s, col, spread=1.0, wig=0.0):
    """Mano (27 huesos): carpo, 5 metacarpianos y falanges. Dedos hacia +y en local."""
    g = [f"<g transform='translate({wx:.1f},{wy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    # carpo (8 huesecillos)
    for cx, cy, r in ((-12, 4, 8), (0, 2, 8), (12, 4, 8), (-16, 15, 7), (-5, 15, 7), (6, 15, 7), (16, 15, 7), (0, 24, 6)):
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{r + 4}' fill='{INK}'/>")
    for cx, cy, r in ((-12, 4, 8), (0, 2, 8), (12, 4, 8), (-16, 15, 7), (-5, 15, 7), (6, 15, 7), (16, 15, 7), (0, 24, 6)):
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{col}'/>")
    # cuatro dedos
    fingers = [(-17, -26, (17, 13, 10)), (-6, -9, (21, 15, 11)), (6, 9, (22, 16, 11)), (17, 26, (17, 12, 9))]
    for i, (x0, x1, lens) in enumerate(fingers):
        x1 = x0 + (x1 - x0) * spread
        y0, y1 = 26, 62
        g.append(seg_line(x0, y0, x1, y1, 8, col))
        dx, dy = (x1 - x0), (y1 - y0)
        L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        # pequeño meneo de los dedos
        bend = wig * math.sin(i * 1.3)
        ca, sa = math.cos(bend), math.sin(bend)
        ux, uy = ux * ca - uy * sa, ux * sa + uy * ca
        px, py = x1, y1
        for ln in lens:
            nx, ny = px + ux * (ln + 7), py + uy * (ln + 7)
            g.append(seg_line(px + ux * 5, py + uy * 5, nx, ny, 7, col))
            px, py = nx, ny
    # pulgar
    tx = -40 - 8 * spread
    g.append(seg_line(-19, 16, tx, 40, 8, col))
    g.append(seg_line(tx - 3, 45, tx - 14, 61, 7, col))
    g.append(seg_line(tx - 16, 66, tx - 24, 78, 7, col))
    g.append("</g>")
    return "".join(g)


def foot(ax, ay, side, s, col, tap=0.0):
    """Pie (26 huesos) visto desde arriba en perspectiva, apuntando hacia fuera."""
    ang = -side * (95 - tap)
    g = [f"<g transform='translate({ax:.1f},{ay:.1f}) scale(1,0.7) rotate({ang:.1f}) scale({s:.3f})'>"]
    tars = ((0, 0, 16), (-13, 14, 10), (13, 14, 10), (-18, 30, 8), (-6, 31, 8), (6, 31, 8), (18, 30, 8))
    for cx, cy, r in tars:
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{r + 4}' fill='{INK}'/>")
    for cx, cy, r in tars:
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{col}'/>")
    toes = [(-20, -30, 2, 11), (-9, -14, 3, 8), (0, 0, 3, 8), (9, 13, 3, 7), (19, 26, 3, 7)]
    for x0, x1, n, w in toes:
        g.append(seg_line(x0, 38, x1, 78, w, col))
        dx, dy = x1 - x0, 40; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        px, py = x1, 78
        for k in range(n):
            ln = 13 if n == 2 else 9
            nx, ny = px + ux * (ln + 4), py + uy * (ln + 4)
            g.append(seg_line(px + ux * 4, py + uy * 4, nx, ny, w - 1, col))
            px, py = nx, ny
    g.append("</g>")
    return "".join(g)


def limb(sx, sy, side, a1, a2, l1, l2):
    """Devuelve codo/rodilla y muñeca/tobillo. Ángulos en grados desde 'abajo', positivos hacia fuera."""
    r1, r2 = math.radians(a1), math.radians(a2)
    ex, ey = sx + side * l1 * math.sin(r1), sy + l1 * math.cos(r1)
    wx, wy = ex + side * l2 * math.sin(r2), ey + l2 * math.cos(r2)
    return ex, ey, wx, wy


def skeleton(t):
    rv = seg(t, REVELACION - 0.15, REVELACION + 0.5)
    walk = 1 - seg(t, 1.3, 1.7)
    dx = lerp(-340, 0, seg(t, 0, 1.6))
    step = math.sin(t * 13) * walk
    bob = -abs(math.sin(t * 13)) * 22 * walk + 4 * math.sin(t * 3.1) * (1 - walk) - 26 * math.sin(math.pi * seg(t, REVELACION - 0.1, REVELACION + 0.6))
    dim = 0.3 * rv
    col = mix(BONE, "#b9b2c8", dim)
    hcol = mix(BONE, GLOW, rv)
    out = [f"<g transform='translate({dx:.1f},{bob:.1f})'>"]
    # ----- piernas -----
    legs = []
    for side, hx in ((-1, 497), (1, 583)):
        b1 = 4 + side * 16 * step * (-1)
        b2 = 2 + max(0, -side * step) * 18
        kx, ky, ax, ay = limb(hx, 1548, side, b1, b2, 132, 128)
        legs.append((side, ax, ay))
        out.append(bone(hx, 1548, kx, ky, 26, col))
        # rótula
        out.append(f"<circle cx='{kx:.1f}' cy='{ky:.1f}' r='17' fill='{col}' stroke='{INK}' stroke-width='6'/>")
        # tibia y peroné
        out.append(bone(kx - side * 6, ky + 8, ax - side * 6, ay - 4, 20, col))
        out.append(bone(kx + side * 16, ky + 12, ax + side * 12, ay - 6, 9, col, ink=5))
    # ----- pelvis -----
    pel = []
    for cx, cy, rx, ry, rot in ((495, 1515, 56, 40, -25), (585, 1515, 56, 40, 25)):
        pel.append((f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' transform='rotate({rot} {cx} {cy})'", ""))
    sac = "<path d='M515 1490 L565 1490 L552 1560 L540 1572 L528 1560 Z'"
    for p, _ in pel:
        out.append(f"{p} fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}'/>")
    out.append(f"{sac} fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}' stroke-linejoin='round'/>")
    for p, _ in pel:
        out.append(f"{p} fill='{col}'/>")
    out.append(f"{sac} fill='{col}'/>")
    for cx in (488, 592):
        out.append(f"<ellipse cx='{cx}' cy='{1532}' rx='16' ry='12' fill='#3a2c3c' stroke='{INK}' stroke-width='5'/>")
    # ----- columna -----
    sway = 3 * math.sin(t * 2.6)
    for i in range(12):
        y = 1262 + i * 20
        x = 540 + sway * (1 - i / 12)
        out.append(f"<rect x='{x - 17:.1f}' y='{y}' width='34' height='15' rx='7' fill='{col}' stroke='{INK}' stroke-width='5'/>")
    # ----- costillas (respiran) -----
    br = 1 + 0.03 * math.sin(t * 3.4)
    out.append(f"<g transform='translate(540,1300) scale({br:.3f},1) translate(-540,-1300)'>")
    for i in range(5):
        y0 = 1300 + i * 30
        wdt = 118 - i * 7
        for sd in (-1, 1):
            d = f"M{540 + sd * 16} {y0} Q{540 + sd * (wdt + 18)} {y0 - 6} {540 + sd * (wdt - 18)} {y0 + 46}"
            out.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>")
            out.append(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='10' stroke-linecap='round'/>")
    out.append(f"<rect x='527' y='1288' width='26' height='120' rx='12' fill='{col}' stroke='{INK}' stroke-width='6'/>")
    out.append("</g>")
    # ----- brazos -----
    wave = seg(t, 0.9, 1.4) * (1 - seg(t, 4.2, 4.7))
    up = seg(t, REVELACION - 0.2, REVELACION + 0.35)
    arms = []
    for side, sx in ((-1, 412), (1, 668)):
        a1 = 10 + 4 * math.sin(t * 2 + side) + (step * 14 * side)
        a2 = 6 + 4 * math.sin(t * 2 + side)
        if side == 1:
            a1 = lerp(a1, 105, wave)
            a2 = lerp(a2, 165 + 22 * math.sin(t * 10), wave)
        a1 = lerp(a1, 118, up) + 6 * math.sin(t * 7) * up
        a2 = lerp(a2, 158, up) + 8 * math.sin(t * 7 + 1) * up
        ex, ey, wx, wy = limb(sx, 1292, side, a1, a2, 138, 128)
        arms.append((side, ex, ey, wx, wy, a2))
    # clavículas
    for side, sx in ((-1, 412), (1, 668)):
        out.append(bone(540 + side * 12, 1280, sx, 1290, 13, col, ink=5))
    for side, ex, ey, wx, wy, a2 in arms:
        sx = 412 if side < 0 else 668
        out.append(bone(sx, 1292, ex, ey, 22, col))
        out.append(bone(ex - 6, ey, wx - 6, wy, 11, col, ink=5))
        out.append(bone(ex + 7, ey + 4, wx + 7, wy, 11, col, ink=5))
    # ----- cráneo -----
    shake = 13 * math.sin((t - 4.6) * 13) * seg(t, 4.6, 4.8) * (1 - seg(t, 6.5, 6.8))
    tilt = -9 * seg(t, 2.5, 3.0) * (1 - seg(t, 4.3, 4.7)) + shake
    jaw = 7 * abs(math.sin(t * 9)) * (1 - seg(t, 6.6, 6.8)) + 18 * up
    sk = [f"<g transform='rotate({tilt:.2f} 540 1240)'>"]
    sk.append(f"<rect x='522' y='1215' width='36' height='60' rx='10' fill='{col}' stroke='{INK}' stroke-width='6'/>")
    cran = "<ellipse cx='540' cy='1102' rx='98' ry='92'"
    face = "<rect x='474' y='1120' width='132' height='82' rx='34'"
    jawr = f"<rect x='488' y='{1192 + jaw:.1f}' width='104' height='42' rx='20'"
    for s_ in (jawr, cran, face):
        sk.append(f"{s_} fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}'/>")
    sk.append(f"{jawr} fill='{col}'/>")
    sk.append(f"{cran} fill='{col}'/>")
    sk.append(f"{face} fill='{col}'/>")
    # boca y dientes
    sk.append(f"<rect x='500' y='1186' width='80' height='{10 + jaw:.1f}' rx='5' fill='#3a2c3c'/>")
    for i in range(6):
        sk.append(f"<rect x='{502 + i * 13}' y='1180' width='11' height='14' rx='3' fill='#ffffff' stroke='{INK}' stroke-width='3'/>")
        sk.append(f"<rect x='{502 + i * 13}' y='{1190 + jaw:.1f}' width='11' height='12' rx='3' fill='#ffffff' stroke='{INK}' stroke-width='3'/>")
    # nariz
    sk.append("<path d='M540 1140 L528 1162 Q540 1170 552 1162 Z' fill='#3a2c3c' stroke='#2a1a14' stroke-width='4' stroke-linejoin='round'/>")
    # cuencas con ojos que parpadean
    blink = 0.12 if ((t + 1.0) % 2.9) < 0.12 or 4.0 < t < 4.1 else 1.0
    lookx = 6 * math.sin(t * 1.3) + 8 * up
    for ex_ in (500, 580):
        sk.append(f"<ellipse cx='{ex_}' cy='1108' rx='31' ry='34' fill='#3a2c3c' stroke='{INK}' stroke-width='6'/>")
        ecol = mix("#7ad8ff", "#fff3a0", rv)
        sk.append(f"<g transform='translate({ex_ + lookx * 0.4:.1f},1110) scale(1,{blink})'>"
                  f"<circle r='17' fill='{ecol}'/><circle r='8' fill='#1b2b4a'/><circle cx='-6' cy='-7' r='6' fill='#fff'/></g>")
    # mofletes
    for cx in (476, 604):
        sk.append(f"<ellipse cx='{cx}' cy='1150' rx='14' ry='9' fill='#ff8fa3' opacity='0.5'/>")
    sk.append("</g>")
    # ----- halos de revelación (detrás de manos y pies) -----
    halos = []
    if rv > 0:
        pts = [(wx, wy) for _, _, _, wx, wy, _ in arms] + [(ax, ay + 30) for _, ax, ay in legs]
        for i, (px, py) in enumerate(pts):
            r = (120 + 14 * math.sin(t * 6 + i)) * rv
            halos.append(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='{r:.1f}' fill='url(#hglow)'/>")
            for a, dist, ph in SPARK[i * 3:(i * 3) + 5]:
                k = ((t * 0.9 + ph) % 1)
                d = dist * (0.6 + 0.6 * k) * rv
                sx_, sy_ = px + d * math.cos(a + t * 0.6), py + d * math.sin(a + t * 0.6)
                sz = 16 * (1 - k) * rv
                halos.append(f"<path d='M{sx_:.1f} {sy_ - sz:.1f} L{sx_ + sz * 0.3:.1f} {sy_ - sz * 0.3:.1f} L{sx_ + sz:.1f} {sy_:.1f} "
                             f"L{sx_ + sz * 0.3:.1f} {sy_ + sz * 0.3:.1f} L{sx_:.1f} {sy_ + sz:.1f} L{sx_ - sz * 0.3:.1f} {sy_ + sz * 0.3:.1f} "
                             f"L{sx_ - sz:.1f} {sy_:.1f} L{sx_ - sz * 0.3:.1f} {sy_ - sz * 0.3:.1f} Z' fill='#fff7c2' stroke='{INK}' stroke-width='3'/>")
    # ----- pistas (anillos azules sobre cráneo y costillas) -----
    hint = []
    k1 = seg(t, 4.6, 4.9) * (1 - seg(t, 5.6, 5.8))
    k2 = seg(t, 5.7, 6.0) * (1 - seg(t, 6.6, 6.8))
    if k1 > 0:
        hint.append(f"<ellipse cx='540' cy='1150' rx='{150 + 8 * math.sin(t * 12):.1f}' ry='145' fill='#7fe0ff' opacity='{0.22 * k1:.2f}' stroke='#3fb6ff' stroke-width='10' stroke-dasharray='26 16'/>")
    if k2 > 0:
        hint.append(f"<ellipse cx='540' cy='1365' rx='{160 + 8 * math.sin(t * 12):.1f}' ry='105' fill='#7fe0ff' opacity='{0.22 * k2:.2f}' stroke='#3fb6ff' stroke-width='10' stroke-dasharray='26 16'/>")
    # orden de dibujo
    body = "".join(out)
    hands = "".join(hand(wx, wy, -side * a2, 1.32, hcol, spread=1 + 0.35 * up, wig=0.25 * math.sin(t * 8) * up)
                    for side, ex, ey, wx, wy, a2 in arms)
    feet = "".join(foot(ax, ay, side, 1.5, hcol, tap=(18 * max(0, math.sin(t * 9)) if side == 1 else 0) * up) for side, ax, ay in legs)
    return (f"<g transform='translate({dx:.1f},{bob:.1f})'>" + "".join(halos) + "</g>" + body + feet + "".join(sk) + hands
            + "".join(hint) + "</g>")


def plant(t):
    sw = 5 * math.sin(t * 1.7)
    g = [f"<g transform='translate(120,1640)'>"]
    g.append(f"<g transform='rotate({sw:.1f} 0 -80)'>")
    for ang, ln in ((-38, 190), (-14, 240), (10, 220), (34, 180), (-60, 140), (55, 150)):
        g.append(f"<g transform='translate(0,-80) rotate({ang})'><path d='M0 0 Q-34 {-ln * 0.55:.0f} 0 {-ln} Q34 {-ln * 0.55:.0f} 0 0 Z' fill='#4fbf6a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<line x1='0' y1='-6' x2='0' y2='{-ln + 16}' stroke='#2f8f4a' stroke-width='5'/></g>")
    g.append("</g>")
    g.append(f"<path d='M-62 -92 L62 -92 L48 22 L-48 22 Z' fill='#e86a3c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-72' y='-110' width='144' height='30' rx='10' fill='#f08a55' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("</g>")
    return "".join(g)


def stool(t):
    return (f"<g transform='translate(930,1650)'>"
            f"<line x1='-50' y1='0' x2='-62' y2='130' stroke='{INK}' stroke-width='22' stroke-linecap='round'/><line x1='-50' y1='0' x2='-62' y2='130' stroke='#c47a3a' stroke-width='10' stroke-linecap='round'/>"
            f"<line x1='50' y1='0' x2='62' y2='130' stroke='{INK}' stroke-width='22' stroke-linecap='round'/><line x1='50' y1='0' x2='62' y2='130' stroke='#c47a3a' stroke-width='10' stroke-linecap='round'/>"
            f"<rect x='-80' y='-26' width='160' height='34' rx='14' fill='#e0954d' stroke='{INK}' stroke-width='{LW}'/>"
            # libro y matraz sobre el taburete
            f"<rect x='-66' y='-64' width='86' height='38' rx='6' fill='#5a7bd8' stroke='{INK}' stroke-width='7'/>"
            f"<line x1='-58' y1='-36' x2='12' y2='-36' stroke='#fff' stroke-width='5'/>"
            f"<path d='M38 -120 L56 -120 L56 -86 L80 -32 Q84 -26 76 -26 L18 -26 Q10 -26 14 -32 L38 -86 Z' fill='#cfefff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M26 -52 L68 -52 L78 -32 Q80 -28 74 -28 L20 -28 Q14 -28 16 -32 Z' fill='#ff5fa2'/>"
            f"<circle cx='{46 + 6 * math.sin(t * 3):.1f}' cy='{-62 - (t * 40) % 60:.1f}' r='6' fill='#ffd1e6' stroke='{INK}' stroke-width='3'/>"
            "</g>")


def frame(t):
    rv = seg(t, REVELACION - 0.15, REVELACION + 0.6)
    top = mix("#c7f0ea", "#2b1f5c", rv)
    low = mix("#9fdcd3", "#4a2f86", rv)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<radialGradient id='hglow'><stop offset='0' stop-color='#fff8c8' stop-opacity='0.95'/><stop offset='0.45' stop-color='#ffd23f' stop-opacity='0.6'/>"
            "<stop offset='1' stop-color='#ff9f1c' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='burst' cx='0.5' cy='0.5' r='0.5'><stop offset='0' stop-color='#ffe680' stop-opacity='{0.55 * rv:.3f}'/><stop offset='1' stop-color='#ffe680' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    # papel pintado de lunares suaves
    dcol = mix("#b5e6de", "#3b2a74", rv)
    for x, y in DOTS:
        s.append(f"<circle cx='{x}' cy='{y}' r='9' fill='{dcol}'/>")
    z = 1 + 0.12 * seg(t, REVELACION - 0.1, 8.0)
    scene = []
    # rayos de la revelación
    if rv > 0:
        rot = t * 12
        rays = "".join(f"<path d='M0 0 L{1500 * math.cos(math.radians(a - 5)):.0f} {1500 * math.sin(math.radians(a - 5)):.0f} "
                       f"L{1500 * math.cos(math.radians(a + 5)):.0f} {1500 * math.sin(math.radians(a + 5)):.0f} Z' fill='#7d5bd6' opacity='{0.45 * rv:.2f}'/>"
                       for a in range(0, 360, 24))
        scene.append(f"<g transform='translate(540,1420) rotate({rot:.1f})'>{rays}</g>")
        scene.append(f"<circle cx='540' cy='1420' r='700' fill='url(#burst)'/>")
    # zócalo y suelo
    scene.append(f"<rect x='-60' y='1600' width='1200' height='44' fill='{mix('#6fb8ae', '#2a1c52', rv)}' stroke='{INK}' stroke-width='{LW}'/>")
    fl = mix("#e8b26a", "#6b4a8f", rv); fl2 = mix("#d79a52", "#5a3c7c", rv)
    scene.append(f"<rect x='-60' y='1644' width='1200' height='400' fill='{fl}' stroke='{INK}' stroke-width='{LW}'/>")
    for i, x in enumerate(range(-600, 1700, 150)):
        scene.append(f"<line x1='{540 + (x - 540) * 0.45:.0f}' y1='1648' x2='{x}' y2='1940' stroke='{fl2}' stroke-width='7'/>")
    for y in (1720, 1815):
        scene.append(f"<line x1='-60' y1='{y}' x2='1140' y2='{y}' stroke='{fl2}' stroke-width='6'/>")
    scene.append(plant(t))
    scene.append(stool(t))
    # sombra del esqueleto
    dxs = lerp(-340, 0, seg(t, 0, 1.6))
    scene.append(f"<ellipse cx='{540 + dxs:.1f}' cy='1835' rx='190' ry='30' fill='#000' opacity='0.2'/>")
    scene.append(skeleton(t))
    # motas de polvo brillantes
    for px, py, pr, sp, ph in MOTES:
        yy = (py - t * sp) % 1750
        a = 0.35 + 0.25 * math.sin(t * 2 + ph)
        c = mix("#ffffff", "#ffe680", rv)
        scene.append(f"<circle cx='{px + 18 * math.sin(t * 0.8 + ph):.1f}' cy='{yy:.1f}' r='{pr:.1f}' fill='{c}' opacity='{a:.2f}'/>")
    s.append(zoom(540, 1520, z, "".join(scene)))
    s.append("</svg>")
    return "".join(s)
