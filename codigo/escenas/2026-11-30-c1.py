"""2026-11-30-c1 · El muelle que bajó andando (1943) y se convirtió en juguete.

Un muelle metálico se cae de la estantería de un taller y, en vez de pararse, baja "andando":
estantería -> pila de libros -> mesa -> suelo. En la REVELACION se vuelve un juguete de colores,
con foco, confeti y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.0    # el muelle se vuelve juguete: foco, colores y confeti
MUSICA = 5

rng = np.random.default_rng(30)
DUST = [(rng.uniform(0, W), rng.uniform(1000, 1800), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(30)]
CONF = [(rng.uniform(560, 1080), rng.uniform(-300, 0), rng.uniform(140, 260), rng.uniform(0, 360),
         rng.uniform(-260, 260), ["#ff4d6d", "#ffd23f", "#3ec1d3", "#7bd389", "#a76cf0", "#ff8c42"][i % 6])
        for i in range(60)]

H0 = 165           # alto del muelle recogido
L0 = 430           # largo máximo estirado
NR = 19            # número de espiras
RX, RY = 64, 17    # radio de cada espira

P = [(205.0, 1128.0), (380.0, 1330.0), (610.0, 1522.0), (870.0, 1790.0)]   # estante, libros, mesa, suelo
PASOS = [(0, 0.0, 2.2), (1, 2.4, 4.5), (2, 4.7, 6.8)]


def b2(p0, c, p1, k):
    return ((1 - k) ** 2 * p0[0] + 2 * (1 - k) * k * c[0] + k * k * p1[0],
            (1 - k) ** 2 * p0[1] + 2 * (1 - k) * k * c[1] + k * k * p1[1])


def b3(p0, p1, p2, p3, k):
    u = 1 - k
    return (u ** 3 * p0[0] + 3 * u * u * k * p1[0] + 3 * u * k * k * p2[0] + k ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * k * p1[1] + 3 * u * k * k * p2[1] + k ** 3 * p3[1])


def estado(t):
    """Extremo fijo F, extremo móvil M y fase v (0..1) del muelle."""
    for i, a, b in PASOS:
        if a <= t < b:
            pk, pn = P[i], P[i + 1]
            dx = pn[0] - pk[0]
            u = (t - a) / (b - a)
            if u < 0.5:
                v = u * 2; k = ease(v)
                s0 = (pk[0], pk[1] - H0)
                m = b3(s0, (s0[0] + dx * 0.25, s0[1] - 170), (pn[0], pn[1] - 270), pn, k)
                return pk, m, v
            v = (u - 0.5) * 2; k = ease(v)
            e = (pn[0], pn[1] - H0)
            m = b3(pk, (pk[0], pk[1] - 270), (e[0] - dx * 0.25, e[1] - 170), e, k)
            return pn, m, v
    # recogido en el último escalón alcanzado
    idx = 0
    for i, a, b in PASOS:
        if t >= b: idx = i + 1
    p = P[idx]
    return p, (p[0], p[1] - H0), 0.0


def aterrizajes():
    """Momentos en que la punta toca el siguiente escalón."""
    return [(a + (b - a) * 0.5, P[i + 1]) for i, a, b in PASOS] + [(b, P[i + 1]) for i, a, b in PASOS]


def curva(t):
    f, m, v = estado(t)
    d = math.hypot(m[0] - f[0], m[1] - f[1])
    lt = max(H0 + (L0 - H0) * math.sin(math.pi * v), d * lerp(1.0, 1.3, clamp((d - H0) / 150)))
    s = min(math.sqrt(max(0.0, (lt * lt - d * d) * 3 / 16)), 0.5 * d + 15)
    nx, ny = (m[1] - f[1]), -(m[0] - f[0])
    if d > 1e-6: nx, ny = nx / d, ny / d
    if nx * 0.3 - ny < 0: nx, ny = -nx, -ny          # siempre hacia arriba
    mid = ((f[0] + m[0]) / 2, (f[1] + m[1]) / 2)
    c = (mid[0] + nx * 2 * s, mid[1] + ny * 2 * s)
    return f, c, m


def hue(h):
    h = h % 1.0
    r = abs(h * 6 - 3) - 1; g = 2 - abs(h * 6 - 2); b = 2 - abs(h * 6 - 4)
    return "#%02x%02x%02x" % tuple(int(255 * clamp(0.25 + 0.75 * clamp(x))) for x in (r, g, b))


def muelle(t):
    f, c, m = curva(t)
    # pequeño "aplastón" al quedarse recogido tras cada aterrizaje
    squash = 0.0
    for ta, _ in aterrizajes()[3:]:
        if 0 <= t - ta < 0.45: squash = 0.12 * math.sin((t - ta) / 0.45 * math.pi)
    color = seg(t, REVELACION, REVELACION + 0.6)
    g = []
    pts = []
    for i in range(NR):
        k = i / (NR - 1)
        x, y = b2(f, c, m, k)
        k2 = min(1, k + 0.02); k1 = max(0, k - 0.02)
        x1, y1 = b2(f, c, m, k1); x2, y2 = b2(f, c, m, k2)
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1)) - 90
        if abs(x2 - x1) + abs(y2 - y1) < 1e-6: ang = 180
        if squash and abs(m[0] - f[0]) < 1:
            y = f[1] + (y - f[1]) * (1 - squash)
        pts.append((x, y))
        metal = mix("#c3ccd6", "#eef2f6", 0.5 + 0.5 * math.sin(i * 0.9))
        col = mix(metal, hue(i / NR + t * 0.15), color)
        rxx = RX * (1 + squash * 0.6)
        g.append(f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>"
                 f"<ellipse rx='{rxx:.1f}' ry='{RY}' fill='none' stroke='{INK}' stroke-width='12'/>"
                 f"<ellipse rx='{rxx:.1f}' ry='{RY}' fill='none' stroke='{col}' stroke-width='7'/>"
                 f"<path d='M{-rxx*0.7:.1f} {RY*0.55:.1f} Q0 {RY+3:.1f} {rxx*0.7:.1f} {RY*0.55:.1f}' fill='none' stroke='#fff' stroke-width='2.5' opacity='0.75'/></g>")
    # carita en el centro del muelle
    fx, fy = b2(f, c, m, 0.5)
    blink = 1.0 if (t % 2.7) > 0.13 else 0.12
    look = 8 if m[0] > f[0] + 5 else 3
    g.append(f"<g transform='translate({fx:.1f},{fy:.1f})'>")
    for ex in (-24, 24):
        g.append(f"<g transform='translate({ex},-4) scale(1,{blink})'>"
                 f"<ellipse rx='19' ry='22' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{look}' cy='3' r='10' fill='{INK}'/><circle cx='{look-4}' cy='-2' r='4' fill='#fff'/></g>")
    smile = 10 + 8 * seg(t, REVELACION, REVELACION + 0.5)
    g.append(f"<path d='M-14 24 Q0 {24+smile:.1f} 14 24' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='-44' cy='18' rx='9' ry='5' fill='#ff8fa3' opacity='0.8'/><ellipse cx='44' cy='18' rx='9' ry='5' fill='#ff8fa3' opacity='0.8'/>")
    g.append("</g>")
    sombra = f"<ellipse cx='{f[0]:.1f}' cy='{f[1]+4:.1f}' rx='{RX+16}' ry='12' fill='#000' opacity='0.18'/>"
    return sombra + "".join(g)


def libro(x, y, w, h, col, tilt=0):
    return (f"<g transform='rotate({tilt:.2f},{x + w/2:.1f},{y + h:.1f})'>"
            f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='6' fill='{col}' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='{x + w - 18}' y='{y + 8}' width='10' height='{h - 16}' rx='3' fill='#fff' opacity='0.55'/>"
            f"<line x1='{x + 14}' y1='{y + h/2:.1f}' x2='{x + w - 34}' y2='{y + h/2:.1f}' stroke='#fff' stroke-width='5' opacity='0.5' stroke-linecap='round'/></g>")


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.8)
    top = mix("#ffeccb", "#ffe1a8", rev); low = mix("#f6c98d", "#ffbf7a", rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<linearGradient id='foco' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fffbe6' stop-opacity='0'/>"
         f"<stop offset='0.6' stop-color='#fff6c8' stop-opacity='{0.55*rev:.3f}'/><stop offset='1' stop-color='#fff2a8' stop-opacity='{0.75*rev:.3f}'/></linearGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#fff8d0' stop-opacity='{0.9*rev:.3f}'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    # rayas suaves del papel pintado (fondo tranquilo arriba)
    for x in range(40, W, 120):
        s.append(f"<rect x='{x}' y='0' width='46' height='{H}' fill='#ffffff' opacity='0.16'/>")
    z = 1 + 0.3 * seg(t, REVELACION, REVELACION + 1.0)
    cx, cy = 840, 1720
    s.append(f"<g transform='translate({cx},{cy}) scale({z:.4f}) translate({-cx},{-cy})'>")
    # zócalo de madera
    s.append(f"<rect x='-20' y='1610' width='{W + 40}' height='190' fill='{mix('#d99a5e', '#e8aa66', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(30, W, 150):
        s.append(f"<rect x='{x}' y='1640' width='110' height='130' rx='10' fill='none' stroke='#b0703f' stroke-width='6' opacity='0.7'/>")
    # suelo de tablas
    s.append(f"<rect x='-20' y='1790' width='{W + 40}' height='160' fill='{mix('#b8733f', '#c98048', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(-60, W + 100, 180):
        s.append(f"<line x1='{x}' y1='1790' x2='{x - 60}' y2='1920' stroke='{INK}' stroke-width='5' opacity='0.5'/>")
    # foco del escenario en la revelación
    if rev > 0:
        s.append(f"<path d='M760 1000 L980 1000 L1120 1880 L620 1880 Z' fill='url(#foco)'/>")
        s.append(f"<ellipse cx='870' cy='1795' rx='{220*rev:.0f}' ry='{50*rev:.0f}' fill='#fff6c0' opacity='{0.7*rev:.2f}'/>")
    # estantería (izquierda)
    shake = 3 * math.sin(t * 50) * (1 - seg(t, 0, 0.7))
    s.append(f"<path d='M60 1160 L60 1230 L120 1160 Z' fill='#8a5a33' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M260 1160 L260 1230 L320 1160 Z' fill='#8a5a33' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<rect x='-20' y='1126' width='360' height='36' rx='6' fill='#c47d43' stroke='{INK}' stroke-width='{LW}'/>")
    # bote de tornillos y caja de herramientas en el estante
    s.append(f"<g transform='translate({shake:.1f},0)'>"
             f"<rect x='20' y='1030' width='80' height='96' rx='12' fill='#bfe8f2' stroke='{INK}' stroke-width='7' opacity='0.95'/>"
             f"<rect x='14' y='1016' width='92' height='24' rx='6' fill='#e05a47' stroke='{INK}' stroke-width='7'/>"
             + "".join(f"<circle cx='{x}' cy='{y}' r='7' fill='#8a96a3' stroke='{INK}' stroke-width='3'/>" for x, y in ((40, 1105), (60, 1112), (80, 1103), (50, 1088), (72, 1090)))
             + "</g>")
    s.append(f"<rect x='112' y='1066' width='70' height='60' rx='8' fill='#3a7bd5' stroke='{INK}' stroke-width='7'/>"
             f"<path d='M130 1066 Q147 1040 164 1066' fill='none' stroke='{INK}' stroke-width='7'/>")
    # mesa
    s.append(f"<rect x='280' y='1550' width='34' height='240' fill='#9b5f35' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='770' y='1550' width='34' height='240' fill='#9b5f35' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='250' y='1520' width='586' height='40' rx='8' fill='#d68a4c' stroke='{INK}' stroke-width='{LW}'/>")
    # pila de libros sobre la mesa (tiembla al recibir el muelle)
    wob = 0.0
    for ta, p in aterrizajes():
        if p == P[1] and 0 <= t - ta < 0.6: wob = 2.2 * math.sin((t - ta) * 30) * (1 - (t - ta) / 0.6)
    s.append(libro(268, 1474, 214, 46, "#e85d75", wob * 0.3))
    s.append(libro(280, 1428, 196, 46, "#4caf7a", wob * 0.6))
    s.append(libro(262, 1380, 222, 48, "#f2b134", wob))
    s.append(libro(286, 1332, 186, 48, "#5b7fde", wob * 1.3))
    # nubecillas al aterrizar
    for ta, p in aterrizajes()[:3]:
        k = (t - ta) / 0.55
        if 0 <= k < 1:
            for sgn in (-1, 1):
                s.append(f"<circle cx='{p[0] + sgn * lerp(50, 120, k):.1f}' cy='{p[1] - 10 - 20 * k:.1f}' r='{lerp(10, 22, k):.1f}' "
                         f"fill='#fff' stroke='{INK}' stroke-width='4' opacity='{1 - k:.2f}'/>")
    # polvo flotando
    for px, py, pr, ph in DUST:
        yy = 1000 + (py - 1000 - t * 18) % 800
        s.append(f"<circle cx='{px + 20 * math.sin(t * 0.8 + ph):.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#fff' opacity='0.45'/>")
    if rev > 0:
        s.append(f"<circle cx='870' cy='1700' r='{260*rev:.0f}' fill='url(#halo)'/>")
    sz = 1 + 0.35 * seg(t, REVELACION, REVELACION + 0.6) + 0.04 * math.sin(t * 6) * seg(t, REVELACION, REVELACION + 0.6)
    s.append(f"<g transform='translate({P[3][0]},{P[3][1]}) scale({sz:.4f}) translate({-P[3][0]},{-P[3][1]})'>" + muelle(t) + "</g>")
    # destellos y confeti en la revelación
    if t >= REVELACION:
        tr = t - REVELACION
        for i in range(6):
            a = i * math.pi / 3 + tr * 0.8
            r = 190 + 20 * math.sin(tr * 5 + i)
            sx, sy = 870 + r * 1.15 * math.cos(a), 1700 + r * 0.7 * math.sin(a)
            sc = (0.6 + 0.4 * math.sin(tr * 7 + i * 2)) * seg(t, REVELACION, REVELACION + 0.4)
            s.append(f"<g transform='translate({sx:.1f},{sy:.1f}) scale({sc:.2f})'><path d='M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7 Z' fill='#fff3a0' stroke='{INK}' stroke-width='4'/></g>")
        for x0, y0, vy, rot, vx, col in CONF:
            x0 -= 85
            y = 1000 + y0 + vy * tr * 2.2
            if y > 1880: continue
            x = x0 + vx * tr * 0.4 + 20 * math.sin(tr * 4 + rot)
            s.append(f"<rect x='-9' y='-5' width='18' height='10' rx='2' fill='{col}' stroke='{INK}' stroke-width='3' "
                     f"transform='translate({x:.1f},{y:.1f}) rotate({rot + tr * 300:.0f})'/>")
    s.append("</g></svg>")
    return "".join(s)
