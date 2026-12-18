"""2026-12-18-c4 · Récords: la galleta de jengibre (hombrecito de jengibre) más grande pesó 651 kg.

La galleta de jengibre con forma de hombrecito más grande del mundo pesó 651 kg (1.435 lb 3 oz),
horneada en una sola pieza; se hizo en Oslo (Noruega) el 9 de noviembre de 2009 (récord Guinness
«Largest gingerbread man»; AP/CBS News 12-11-2009).
Escena: cocina navideña. Un hombrecito de jengibre original llega dando saltitos a la bandeja del
horno, saluda y parpadea; a su lado una taza humeante muestra lo pequeño que es. Empieza a temblar,
la luz se vuelve dorada y en la REVELACION crece de golpe hasta ser enorme (la taza queda diminuta),
con rayos dorados, una lluvia de virutas de colores y zoom de cámara.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, pulso

DUR = 10.0
REVELACION = 6.6    # crece de golpe: golpe musical
MUSICA = 6

rng = np.random.default_rng(1435)
FLOUR = [(rng.uniform(0, W), rng.uniform(1000, 1900), rng.uniform(3, 7), rng.uniform(15, 40), rng.uniform(0, 6.28)) for _ in range(26)]
SPRINK = [(rng.uniform(0, 6.28), rng.uniform(250, 620), rng.uniform(0, 360), rng.choice(["#ff4d6d", "#3ecf8e", "#ffd23f", "#4dabff", "#ffffff"])) for _ in range(46)]
BULBS = [(-20 + i * 92) for i in range(13)]
BULB_COL = ["#ff4d6d", "#ffd23f", "#3ecf8e", "#4dabff"]

COOKIE, COOKIE_D = "#c97a3d", "#a65f2a"
FLOOR_Y = 1600          # encimera


def back_out(k):
    k = clamp(k); c = 2.2
    return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2


def limb(x1, y1, x2, y2, w, col, outline):
    if outline:
        return (f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{INK}' "
                f"stroke-width='{w + 2 * LW}' stroke-linecap='round'/>")
    return (f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{col}' "
            f"stroke-width='{w}' stroke-linecap='round'/>")


def zig(x1, y1, x2, y2, n=4, a=9):
    """Glaseado en zigzag perpendicular al tramo (x1,y1)-(x2,y2)."""
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    pts = []
    for i in range(n * 2 + 1):
        k = i / (n * 2); s = a if i % 2 else -a
        pts.append(f"{x1 + dx * k + nx * s:.1f},{y1 + dy * k + ny * s:.1f}")
    return (f"<polyline points='{' '.join(pts)}' fill='none' stroke='#fffaf0' stroke-width='7' "
            f"stroke-linecap='round' stroke-linejoin='round'/>")


def galleta(t, surprise):
    """Hombrecito de jengibre original. Origen = pies (sobre la bandeja). Mide ~270 px."""
    wave = -35 + 28 * math.sin(t * 6) if t < 4.3 else lerp(-35, -70, seg(t, 6.5, 6.9)) + 8 * math.sin(t * 9)
    lwave = 0 if t < 6.5 else -25 * seg(t, 6.5, 6.9) + 6 * math.sin(t * 9 + 1)
    # hombros y extremos de brazos (el derecho saluda)
    shR = (42, -138); shL = (-42, -138)
    aR = math.radians(wave); aL = math.radians(180 - lwave)
    hR = (shR[0] + 82 * math.cos(aR), shR[1] + 82 * math.sin(aR))
    hL = (shL[0] + 82 * math.cos(aL), shL[1] + 82 * math.sin(aL))
    legs = [((-26, -70), (-50, -26)), ((26, -70), (50, -26))]
    g = []
    for outline in (True, False):
        col = COOKIE
        g.append(limb(shR[0], shR[1], hR[0], hR[1], 52, col, outline))
        g.append(limb(shL[0], shL[1], hL[0], hL[1], 52, col, outline))
        for (a, b) in legs:
            g.append(limb(a[0], a[1], b[0], b[1], 58, col, outline))
        g.append(limb(0, -150, 0, -82, 112, col, outline))
        r = 62 + (LW if outline else 0)
        g.append(f"<circle cx='0' cy='-212' r='{r}' fill='{INK if outline else col}'/>")
    # borde tostado suave
    g.append("<ellipse cx='-14' cy='-226' rx='26' ry='16' fill='#e09a5c' opacity='0.6'/>")
    # glaseado en muñecas y tobillos
    for sh, hd in ((shR, hR), (shL, hL)):
        k = 0.72
        px, py = sh[0] + (hd[0] - sh[0]) * k, sh[1] + (hd[1] - sh[1]) * k
        ux, uy = (hd[0] - sh[0]) / 82, (hd[1] - sh[1]) / 82
        g.append(zig(px - uy * 22, py + ux * 22, px + uy * 22, py - ux * 22, 3, 6))
    for (a, b) in legs:
        k = 0.78
        px, py = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
        g.append(zig(px - 25, py + 2, px + 25, py - 2, 3, 6))
    # botones de caramelo
    for by, bc in ((-138, "#ff4d6d"), (-112, "#3ecf8e"), (-86, "#ffd23f")):
        g.append(f"<circle cx='0' cy='{by}' r='11' fill='{bc}' stroke='{INK}' stroke-width='5'/>")
    # cara: ojos de glaseado que parpadean
    blink = 0.12 if (t % 2.7) < 0.12 or (5.9 < t < 6.0) else 1.0
    eye_r = 15 + 5 * surprise
    for ex in (-23, 23):
        g.append(f"<g transform='translate({ex},-222) scale(1,{blink})'>"
                 f"<ellipse rx='{eye_r:.1f}' ry='{eye_r + 3:.1f}' fill='#fffaf0' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='2' cy='2' r='{8 + 1.5 * surprise:.1f}' fill='{INK}'/>"
                 f"<circle cx='-2' cy='-3' r='3.5' fill='#fff'/></g>")
    for cx in (-38, 38):
        g.append(f"<ellipse cx='{cx}' cy='-196' rx='11' ry='7' fill='#ff7f8a' opacity='0.8'/>")
    if surprise > 0.5:
        g.append(f"<ellipse cx='0' cy='-186' rx='13' ry='{11 + 4 * surprise:.1f}' fill='{INK}'/>"
                 f"<ellipse cx='0' cy='-182' rx='8' ry='5' fill='#ff7f8a'/>")
    else:
        g.append("<path d='M-22 -194 Q0 -174 22 -194' fill='none' stroke='#fffaf0' stroke-width='7' stroke-linecap='round'/>")
    # glaseado en la cabeza (flequillo)
    g.append("<path d='M-40 -255 Q-28 -266 -16 -255 Q-4 -266 8 -255 Q20 -266 32 -255' fill='none' stroke='#fffaf0' stroke-width='7' stroke-linecap='round'/>")
    return "".join(g)


def taza(t, x):
    s = [f"<g transform='translate({x},{FLOOR_Y})'>"]
    s.append("<ellipse cx='0' cy='4' rx='75' ry='12' fill='#000' opacity='0.18'/>")
    s.append(f"<path d='M58 -110 Q110 -110 104 -68 Q98 -34 56 -40' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>")
    s.append("<path d='M58 -110 Q110 -110 104 -68 Q98 -34 56 -40' fill='none' stroke='#e8394f' stroke-width='10' stroke-linecap='round'/>")
    s.append(f"<path d='M-62 -150 L62 -150 L54 -10 Q52 0 40 0 L-40 0 Q-52 0 -54 -10 Z' fill='#e8394f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<ellipse cx='0' cy='-150' rx='62' ry='14' fill='#6b3a1f' stroke='{INK}' stroke-width='6'/>")
    for dx, dy in ((-28, -100), (12, -70), (30, -112), (-14, -40)):
        s.append(f"<circle cx='{dx}' cy='{dy}' r='8' fill='#fff' opacity='0.9'/>")
    # vapor
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1
        yy = -175 - ph * 130; xx = (i - 1) * 28 + 12 * math.sin(t * 3 + i)
        s.append(f"<path d='M{xx:.1f} {yy + 40:.1f} q14 -20 0 -40' fill='none' stroke='#fff' stroke-width='9' "
                 f"stroke-linecap='round' opacity='{0.75 * (1 - ph):.2f}'/>")
    s.append("</g>")
    return "".join(s)


def rodillo():
    y = FLOOR_Y - 34
    return (f"<g><ellipse cx='175' cy='{FLOOR_Y + 4}' rx='140' ry='10' fill='#000' opacity='0.15'/>"
            f"<rect x='40' y='{y - 8}' width='40' height='22' rx='10' fill='#b06a35' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='270' y='{y - 8}' width='40' height='22' rx='10' fill='#b06a35' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='76' y='{y - 30}' width='198' height='64' rx='30' fill='#e8b884' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M100 {y - 16} L250 {y - 16}' stroke='#f6d6ac' stroke-width='8' stroke-linecap='round'/></g>")


def frame(t):
    glow = seg(t, 4.4, 6.5)
    rev = seg(t, 6.5, 7.1)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{mix(mix('#1f5c6b', '#7a3b1e', glow * 0.4), '#ffb43c', rev * 0.55)}'/>"
         f"<stop offset='0.55' stop-color='{mix(mix('#3e8b94', '#c8743a', glow * 0.4), '#ffd27a', rev * 0.6)}'/>"
         f"<stop offset='1' stop-color='{mix(mix('#8cc7c2', '#f0b06a', glow * 0.4), '#fff0b8', rev * 0.6)}'/></linearGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#fff6cf' stop-opacity='{0.9 * max(glow * 0.6, rev):.3f}'/>"
         f"<stop offset='0.5' stop-color='#ffc44d' stop-opacity='{0.6 * max(glow * 0.6, rev):.3f}'/>"
         f"<stop offset='1' stop-color='#ff9a2e' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    z = 1 + 0.1 * seg(t, 6.5, 9.8)
    body = []
    # copos de nieve suaves en la pared (motivo tranquilo)
    for i in range(9):
        cx = 90 + (i * 131) % 980; cy = 180 + (i * 257) % 700
        a = 0.10 + 0.05 * math.sin(t * 1.5 + i)
        body.append(f"<g transform='translate({cx},{cy}) rotate({t * 8 + i * 20:.1f})' opacity='{a:.2f}'>"
                    + "".join(f"<line x1='0' y1='0' x2='0' y2='-26' stroke='#fff' stroke-width='6' stroke-linecap='round' transform='rotate({k * 60})'/>" for k in range(6))
                    + "</g>")
    # azulejos (fondo de cocina)
    body.append(f"<rect x='0' y='1150' width='{W}' height='{FLOOR_Y - 1150}' fill='{mix('#e9f4ef', '#fff3d6', rev)}'/>")
    for yy in range(1150, FLOOR_Y, 90):
        body.append(f"<line x1='0' y1='{yy}' x2='{W}' y2='{yy}' stroke='{mix('#b9d8d0', '#f1d39a', rev)}' stroke-width='5'/>")
    for row, yy in enumerate(range(1150, FLOOR_Y, 90)):
        off = 45 if row % 2 else 0
        for xx in range(-90 + off, W + 90, 90):
            body.append(f"<line x1='{xx}' y1='{yy}' x2='{xx}' y2='{min(yy + 90, FLOOR_Y)}' stroke='{mix('#b9d8d0', '#f1d39a', rev)}' stroke-width='5'/>")
    body.append(f"<line x1='0' y1='1150' x2='{W}' y2='1150' stroke='{INK}' stroke-width='{LW}'/>")
    # guirnalda de luces
    body.append(f"<path d='M-20 960 Q270 1080 540 1000 Q810 920 1100 1050' fill='none' stroke='#2f4a2a' stroke-width='8'/>")
    for i, bx in enumerate(BULBS):
        k = (bx + 20) / 1120
        if k <= 0.5:
            u = k / 0.5; by = (1 - u) ** 2 * 960 + 2 * (1 - u) * u * 1080 + u * u * 1000
        else:
            u = (k - 0.5) / 0.5; by = (1 - u) ** 2 * 1000 + 2 * (1 - u) * u * 920 + u * u * 1050
        on = 0.55 + 0.45 * math.sin(t * 5 + i * 1.7)
        c = BULB_COL[i % 4]
        body.append(f"<circle cx='{bx}' cy='{by + 26:.0f}' r='{26 + 8 * on:.1f}' fill='{c}' opacity='{0.25 * on:.2f}'/>"
                    f"<rect x='{bx - 7}' y='{by:.0f}' width='14' height='12' fill='#55606b' stroke='{INK}' stroke-width='4'/>"
                    f"<ellipse cx='{bx}' cy='{by + 28:.0f}' rx='13' ry='18' fill='{mix('#888888', c, 0.4 + 0.6 * on)}' stroke='{INK}' stroke-width='5'/>")
    # halo y rayos dorados
    cxh, cyh = 540, 1330
    body.append(f"<circle cx='{cxh}' cy='{cyh}' r='{lerp(260, 760, rev):.0f}' fill='url(#halo)'/>")
    if rev > 0:
        rays = []
        for i in range(16):
            a = math.radians(i * 22.5 + t * 14)
            a2 = a + math.radians(7)
            R = 900
            rays.append(f"M{cxh} {cyh} L{cxh + R * math.cos(a):.0f} {cyh + R * math.sin(a):.0f} L{cxh + R * math.cos(a2):.0f} {cyh + R * math.sin(a2):.0f} Z")
        body.append(f"<path d='{' '.join(rays)}' fill='#fff7d1' opacity='{0.35 * rev:.2f}'/>")
    # encimera y armarios
    body.append(f"<rect x='-20' y='{FLOOR_Y}' width='{W + 40}' height='70' fill='#b5713d' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(f"<path d='M0 {FLOOR_Y + 22} L{W} {FLOOR_Y + 22}' stroke='#d08b52' stroke-width='8'/>")
    body.append(f"<rect x='-20' y='{FLOOR_Y + 70}' width='{W + 40}' height='{H - FLOOR_Y}' fill='#e66b4f' stroke='{INK}' stroke-width='{LW}'/>")
    for dx in (30, 560):
        body.append(f"<rect x='{dx}' y='{FLOOR_Y + 105}' width='490' height='220' rx='18' fill='#f07f62' stroke='{INK}' stroke-width='7'/>"
                    f"<rect x='{dx + 205}' y='{FLOOR_Y + 125}' width='80' height='20' rx='10' fill='#ffe08a' stroke='{INK}' stroke-width='5'/>")
    # bandeja
    body.append(f"<rect x='330' y='{FLOOR_Y - 22}' width='420' height='26' rx='12' fill='#aeb7c2' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(rodillo())
    # protagonista: llega a saltitos, tiembla y crece
    k_in = seg(t, 0, 1.6)
    x = lerp(130, 540, k_in)
    hop = -abs(math.sin(k_in * math.pi * 3)) * 80 if t < 1.6 else 0
    if 1.6 <= t < 2.1:
        hop = -abs(math.sin((t - 1.6) / 0.5 * math.pi)) * 14
    shake = 0
    if 4.4 < t < 6.6:
        shake = 7 * glow * math.sin(t * 70)
    sc = lerp(1.0, 1.14, glow)
    if t >= 6.5:
        sc = lerp(1.14, 2.25, back_out((t - 6.5) / 0.7))
    sc *= 1 + 0.012 * math.sin(t * 4)       # respira
    tilt = 6 * math.sin(t * 8) if t < 1.6 else 2 * math.sin(t * 2.5)
    surprise = seg(t, 4.6, 5.2) * (1 - seg(t, 7.6, 8.2))
    body.append(f"<ellipse cx='{x + shake:.1f}' cy='{FLOOR_Y - 18}' rx='{70 * sc:.0f}' ry='{10 * sc:.0f}' fill='#000' opacity='0.2'/>")
    body.append(f"<g transform='translate({x + shake:.1f},{FLOOR_Y - 20 + hop:.1f}) rotate({tilt:.1f}) scale({sc:.4f})'>{galleta(t, surprise)}</g>")
    # taza delante (marca la escala)
    body.append(taza(t, 905))
    # harina flotando
    for px, py, pr, sp, ph in FLOUR:
        yy = (py - t * sp) % 950 + 1000
        body.append(f"<circle cx='{px + 18 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#fffdf5' opacity='0.6'/>")
    # lluvia de virutas de colores en la revelación
    if t > 6.55:
        u = t - 6.55
        for ang, dist, rot, c in SPRINK:
            d = dist * ease(min(1, u / 0.9)) + 30 * u
            sx = cxh + d * math.cos(ang); sy = cyh + d * math.sin(ang) * 0.75 + 70 * u * u
            if sy < 1000:
                continue
            a = 1 - seg(t, 9.0, 9.9)
            body.append(f"<rect x='-14' y='-5' width='28' height='10' rx='5' fill='{c}' stroke='{INK}' stroke-width='3' "
                        f"opacity='{a:.2f}' transform='translate({sx:.0f},{sy:.0f}) rotate({rot + u * 200:.0f})'/>")
    s.append(zoom(540, 1500, z, "".join(body)))
    s.append("</svg>")
    return "".join(s)
