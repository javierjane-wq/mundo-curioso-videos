"""2027-01-02-c2 · La aurora polar: el Sol lanza partículas, el campo magnético de la Tierra las lleva
a los polos y allí chocan con el oxígeno del aire, que brilla VERDE (a unos 100 km de altura).

Protagonista: la Tierra (original, con cara) en la mitad de abajo; el Sol asoma por la izquierda.
Revelación: se enciende una corona de cortinas verdes en el polo norte + zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 6.9    # se enciende la aurora verde: golpe musical
MUSICA = 5

rng = np.random.default_rng(1207)
STARS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(110)]
# partículas del viento solar: (retardo, y de salida, y intermedia, polo norte?, tamaño)
PART = [(rng.uniform(0, 2.0), rng.uniform(-160, 160), rng.uniform(-260, 260), i % 2 == 0, rng.uniform(6, 9.5))
        for i in range(46)]
SPARK = [(rng.uniform(-260, 260), rng.uniform(-260, -60), rng.uniform(0, 0.6)) for _ in range(12)]
R = 230   # radio de la Tierra


def earth_pos(t):
    x = lerp(1000, 700, seg(t, 0, 1.7))
    bob = 10 * math.sin(t * 2.1)
    wob = 6 * math.sin(t * 17) * seg(t, 4.9, 5.4) * (1 - seg(t, 6.4, 6.9))   # tiembla con la ráfaga
    return x + wob, 1470 + bob


def sun(t):
    cx, cy, r = -30, 1270, 235
    puls = 1 + 0.03 * math.sin(t * 5) + 0.08 * math.exp(-((t - 4.95) / 0.35) ** 2)
    g = [f"<circle cx='{cx}' cy='{cy}' r='{r * 2.1 * puls:.0f}' fill='url(#sunglow)'/>"]
    g.append(f"<g transform='translate({cx},{cy}) rotate({t * 12:.1f})'>")
    for k in range(16):
        a = k * 360 / 16
        ln = 70 + 18 * math.sin(t * 6 + k)
        g.append(f"<path d='M{-22} {-(r - 10)} L0 {-(r + ln):.0f} L22 {-(r - 10)} Z' fill='#ffb627' stroke='{INK}' "
                 f"stroke-width='6' stroke-linejoin='round' transform='rotate({a:.1f})'/>")
    g.append("</g>")
    g.append(f"<circle cx='{cx}' cy='{cy}' r='{r * puls:.0f}' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='{cx}' cy='{cy}' r='{r * 0.78 * puls:.0f}' fill='#ffe477' opacity='0.9'/>")
    for sx, sy, sr in ((80, -90, 26), (140, 40, 18), (60, 120, 22)):
        g.append(f"<circle cx='{cx + sx}' cy='{cy + sy}' r='{sr}' fill='#ffb627' opacity='0.8'/>")
    return "".join(g)


def bez(p0, p1, p2, u):
    a = (1 - u) ** 2; b = 2 * u * (1 - u); c = u * u
    return a * p0[0] + b * p1[0] + c * p2[0], a * p0[1] + b * p1[1] + c * p2[1]


def particles(t, ex, ey):
    g = []
    rate = 1 + 0.9 * seg(t, 4.8, 5.3)          # más partículas con la llamarada
    for i, (d, y0, ym, norte, sz) in enumerate(PART):
        if i >= 30 and rate < 1.4:
            continue
        per = 2.3
        u = ((t * (1.0 + 0.25 * (rate - 1)) + d) / per) % 1.0
        p0 = (180, 1270 + y0)
        p1 = (ex - R * 1.75, ey + ym * 0.6)
        p2 = (ex + (22 if norte else -22) * math.sin(i), ey - R + 12 if norte else ey + R - 12)
        x, y = bez(p0, p1, p2, u)
        xb, yb = bez(p0, p1, p2, max(0, u - 0.06))
        a = min(1, u * 6) * (1 - seg(u, 0.88, 1.0))
        if a < 0.03:
            continue
        g.append(f"<line x1='{xb:.0f}' y1='{yb:.0f}' x2='{x:.0f}' y2='{y:.0f}' stroke='#ffe27a' stroke-width='{sz * 0.9:.1f}' "
                 f"stroke-linecap='round' opacity='{0.45 * a:.2f}'/>")
        g.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{sz:.1f}' fill='#fff3b0' stroke='{INK}' stroke-width='3' opacity='{a:.2f}'/>")
    return "".join(g)


def field(t, ex, ey):
    k = seg(t, 2.2, 3.2)
    if k < 0.01:
        return ""
    g = []
    off = -t * 60
    for i, (sl, sr) in enumerate(((1.25, 1.9), (1.55, 2.5), (1.85, 3.2))):
        lw = 7 - i
        op = k * (0.85 - i * 0.18)
        for side, s in ((-1, sl), (1, sr)):
            c = ex + side * R * s
            d = (f"M{ex:.0f} {ey - R + 8:.0f} C{c:.0f} {ey - R * (1.05 + 0.2 * i):.0f} {c:.0f} {ey + R * (1.05 + 0.2 * i):.0f} "
                 f"{ex:.0f} {ey + R - 8:.0f}")
            g.append(f"<path d='{d}' fill='none' stroke='#7fe3ff' stroke-width='{lw}' stroke-dasharray='20 16' "
                     f"stroke-dashoffset='{off:.0f}' stroke-linecap='round' opacity='{op:.2f}'/>")
    return "".join(g)


def earth(t, ex, ey):
    rev = seg(t, REVELACION, REVELACION + 0.6)
    g = [f"<circle cx='{ex:.0f}' cy='{ey:.0f}' r='{R * 1.22:.0f}' fill='url(#atmo)'/>",
         f"<clipPath id='ec'><circle cx='{ex:.0f}' cy='{ey:.0f}' r='{R}'/></clipPath>",
         f"<circle cx='{ex:.0f}' cy='{ey:.0f}' r='{R}' fill='#2f9cf0'/>",
         f"<g clip-path='url(#ec)'>"]
    # continentes que giran (se desplazan hacia la izquierda y se repiten)
    shift = (-t * 38) % 900
    for rep in (-900, 0):
        ox = ex - 450 + shift + rep
        g.append(f"<g transform='translate({ox:.0f},{ey:.0f})'>"
                 f"<path d='M40 -150 Q120 -210 200 -160 Q250 -110 210 -40 Q180 20 120 10 Q70 60 30 0 Q-10 -70 40 -150 Z' fill='#5cc45a' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M300 40 Q380 10 430 70 Q460 150 390 190 Q330 210 300 150 Q270 90 300 40 Z' fill='#6fd36a' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M520 -120 Q620 -170 720 -110 Q780 -40 700 10 Q640 40 600 -10 Q530 -40 520 -120 Z' fill='#5cc45a' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M640 90 Q700 60 760 110 Q790 170 730 200 Q660 190 640 90 Z' fill='#e0c26a' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M-60 80 Q-10 60 20 110 Q30 170 -30 180 Q-80 150 -60 80 Z' fill='#6fd36a' stroke='{INK}' stroke-width='6'/>"
                 "</g>")
    # casquetes polares
    g.append(f"<ellipse cx='{ex:.0f}' cy='{ey - R + 10:.0f}' rx='{R * 0.62:.0f}' ry='58' fill='#f4fbff' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='{ex:.0f}' cy='{ey + R - 8:.0f}' rx='{R * 0.55:.0f}' ry='48' fill='#f4fbff' stroke='{INK}' stroke-width='6'/>")
    # nubes
    cs = (-t * 70) % 1000
    for rep in (-1000, 0):
        ox = ex - 500 + cs + rep
        for cx_, cy_, s in ((60, -60, 1.0), (420, 120, 0.8), (760, -10, 0.9)):
            g.append(f"<g transform='translate({ox + cx_:.0f},{ey + cy_:.0f}) scale({s})' opacity='0.92'>"
                     f"<path d='M-60 10 Q-55 -25 -20 -22 Q0 -50 35 -30 Q70 -30 65 10 Z' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    # sombra de la noche (lado derecho)
    g.append(f"<circle cx='{ex + 120:.0f}' cy='{ey - 20:.0f}' r='{R * 1.05:.0f}' fill='url(#night)'/>")
    g.append("</g>")
    g.append(f"<circle cx='{ex:.0f}' cy='{ey:.0f}' r='{R}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    # cara
    blink = 0.12 if (t % 2.7) < 0.12 and t < REVELACION - 0.2 else 1.0
    look_x = lerp(-14, 0, rev) if t > 1.7 else 0
    look_y = lerp(0, -16, rev)
    eye_s = 1 + 0.18 * rev
    for sx in (-72, 72):
        x0, y0 = ex + sx, ey + 30
        g.append(f"<g transform='translate({x0:.0f},{y0:.0f}) scale({eye_s:.3f},{eye_s * blink:.3f})'>"
                 f"<ellipse rx='38' ry='46' fill='#ffffff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{look_x:.1f}' cy='{look_y + 4:.1f}' r='20' fill='#1f2433'/>"
                 f"<circle cx='{look_x - 7:.1f}' cy='{look_y - 5:.1f}' r='7' fill='#ffffff'/></g>")
    g.append(f"<ellipse cx='{ex - 120:.0f}' cy='{ey + 92:.0f}' rx='26' ry='15' fill='#ff8fa3' opacity='0.75'/>")
    g.append(f"<ellipse cx='{ex + 120:.0f}' cy='{ey + 92:.0f}' rx='26' ry='15' fill='#ff8fa3' opacity='0.75'/>")
    if rev < 0.5:
        g.append(f"<path d='M{ex - 40:.0f} {ey + 100:.0f} Q{ex:.0f} {ey + 135:.0f} {ex + 40:.0f} {ey + 100:.0f}' fill='none' "
                 f"stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='{ex:.0f}' cy='{ey + 115:.0f}' rx='24' ry='{28 * rev:.0f}' fill='#7a2a2a' stroke='{INK}' stroke-width='6'/>")
    return "".join(g)


def aurora(t, ex, ey, norte=True):
    k = seg(t, REVELACION - 0.05, REVELACION + 0.7)
    if k < 0.01:
        return ""
    s = 1.0 if norte else 0.6
    cy = ey - R + 26 if norte else ey + R - 20
    rx, ry = R * 0.74 * s, 44 * s
    g = [f"<ellipse cx='{ex:.0f}' cy='{cy - 40 * s:.0f}' rx='{rx * 1.6:.0f}' ry='{150 * s:.0f}' fill='url(#aglow)' opacity='{k:.2f}'/>"]
    pts = []
    for j in range(36):
        a = math.radians(j * 10 + 5)
        pts.append((math.sin(a), ex + rx * math.cos(a), cy + ry * math.sin(a), j))
    pts.sort()   # primero las de atrás (sin < 0)
    for sn, x, y, j in pts:
        h = k * s * (105 + 45 * math.sin(3 * j * 0.45 + t * 4.5) + 20 * math.sin(t * 7 + j))
        w = 16 * s
        sway = 8 * math.sin(t * 3 + j * 0.7)
        op = (0.55 if sn < 0 else 0.95) * k
        if not norte:
            g.append(f"<path d='M{x - w / 2:.1f} {y:.1f} L{x + sway - w / 2:.1f} {y + h:.1f} L{x + sway + w / 2:.1f} {y + h:.1f} L{x + w / 2:.1f} {y:.1f} Z' "
                     f"fill='url(#acurS)' opacity='{op:.2f}'/>")
        else:
            g.append(f"<path d='M{x - w / 2:.1f} {y:.1f} L{x + sway - w / 2:.1f} {y - h:.1f} L{x + sway + w / 2:.1f} {y - h:.1f} L{x + w / 2:.1f} {y:.1f} Z' "
                     f"fill='url(#acur)' opacity='{op:.2f}'/>")
    g.append(f"<ellipse cx='{ex:.0f}' cy='{cy:.0f}' rx='{rx:.0f}' ry='{ry:.0f}' fill='none' stroke='#b8ffcf' stroke-width='{7 * s:.1f}' opacity='{0.9 * k:.2f}'/>")
    return "".join(g)


def frame(t):
    ex, ey = earth_pos(t)
    rev = seg(t, REVELACION, REVELACION + 0.8)
    top = mix("#070b24", "#071a22", rev); mid = mix("#10163d", "#0c2a35", rev); low = mix("#1b2050", "#123a3c", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<radialGradient id='sunglow'><stop offset='0.35' stop-color='#ffcf5a' stop-opacity='0.55'/>"
            "<stop offset='1' stop-color='#ff8a2a' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='atmo'><stop offset='0.78' stop-color='#8fd8ff' stop-opacity='0.55'/>"
            "<stop offset='1' stop-color='#8fd8ff' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='night' cx='0.75' cy='0.5' r='0.6'><stop offset='0.55' stop-color='#0a1030' stop-opacity='0'/>"
            "<stop offset='1' stop-color='#0a1030' stop-opacity='0.45'/></radialGradient>"
            "<radialGradient id='aglow'><stop offset='0' stop-color='#5dff8f' stop-opacity='0.7'/>"
            "<stop offset='0.6' stop-color='#2fd07a' stop-opacity='0.25'/><stop offset='1' stop-color='#2fd07a' stop-opacity='0'/></radialGradient>"
            "<linearGradient id='acur' x1='0' y1='1' x2='0' y2='0'><stop offset='0' stop-color='#d8ffe4'/>"
            "<stop offset='0.25' stop-color='#4dff88'/><stop offset='0.7' stop-color='#22d36f' stop-opacity='0.8'/>"
            "<stop offset='1' stop-color='#ff5c8a' stop-opacity='0'/></linearGradient>"
            "<linearGradient id='acurS' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#d8ffe4'/>"
            "<stop offset='0.3' stop-color='#4dff88'/><stop offset='1' stop-color='#22d36f' stop-opacity='0'/></linearGradient>"
            "<radialGradient id='bigglow'><stop offset='0' stop-color='#3dff88' stop-opacity='0.35'/>"
            "<stop offset='1' stop-color='#3dff88' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         f"<defs>{defs}</defs>", f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # estrellas (fuera del zoom: el fondo queda tranquilo)
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.45 * math.sin(t * 2.4 + ph)
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#ffffff' opacity='{a:.2f}'/>")
    z = 1 + 0.26 * seg(t, REVELACION, REVELACION + 1.2)
    c = []
    if rev > 0.01:
        c.append(f"<circle cx='{ex:.0f}' cy='{ey - R:.0f}' r='{620 * rev:.0f}' fill='url(#bigglow)'/>")
    c.append(sun(t))
    c.append(field(t, ex, ey))
    c.append(aurora(t, ex, ey, norte=False))
    c.append(earth(t, ex, ey))
    c.append(particles(t, ex, ey))
    c.append(aurora(t, ex, ey, norte=True))
    # chispas al encenderse
    for dx, dy, dl in SPARK:
        k = rebote(t, REVELACION + dl, 0.45) * (1 - seg(t, REVELACION + dl + 0.8, REVELACION + dl + 1.6))
        if k > 0.02:
            px, py = ex + dx, ey - R + dy
            s4 = 16 * k
            c.append(f"<path d='M{px:.0f} {py - s4 * 1.6:.0f} L{px + s4 * 0.4:.0f} {py - s4 * 0.4:.0f} L{px + s4 * 1.6:.0f} {py:.0f} "
                     f"L{px + s4 * 0.4:.0f} {py + s4 * 0.4:.0f} L{px:.0f} {py + s4 * 1.6:.0f} L{px - s4 * 0.4:.0f} {py + s4 * 0.4:.0f} "
                     f"L{px - s4 * 1.6:.0f} {py:.0f} L{px - s4 * 0.4:.0f} {py - s4 * 0.4:.0f} Z' fill='#eafff0'/>")
    s.append(zoom(ex, ey - R + 60, z, "".join(c)))
    fl = math.exp(-((t - REVELACION - 0.08) / 0.12) ** 2) * 0.35
    if fl > 0.01:
        s.append(f"<rect width='{W}' height='{H}' fill='#c8ffd8' opacity='{fl:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
