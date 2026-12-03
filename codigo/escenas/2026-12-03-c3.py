"""Plutón tiene un corazón: Tombaugh Regio, una región helada con forma de corazón de unos 1.590 km
que fotografió la sonda New Horizons al pasar junto a Plutón en julio de 2015.

Plutón (con ojos) se acerca girando sobre sí mismo; una sonda espacial original llega desde la
izquierda. La mancha clara gira hacia la cara visible y, en la REVELACION, la sonda hace la foto
(flash) y el corazón se enciende blanco y rosa, late y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.2    # flash de la foto: el corazón se ilumina
MUSICA = 2

rng = np.random.default_rng(15)
STARS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(110)]
CRATERS = [(rng.uniform(-180, 180), rng.uniform(-55, 55), rng.uniform(3, 7)) for _ in range(26)]

# Contornos en grados (u = longitud, v = latitud, hacia arriba) relativos a su centro
HEART = [(0, 0.55), [(-0.15, 1.0), (-1.1, 0.95), (-1.1, 0.3)], [(-1.1, -0.25), (-0.45, -0.6), (0.05, -1.0)],
         [(0.4, -0.55), (0.95, -0.2), (0.9, 0.35)], [(0.85, 0.9), (0.15, 0.95), (0, 0.55)]]
BLOB = [(-55, 0), [(-50, 18), (-20, 16), (0, 12)], [(15, 10), (28, 6), (32, -2)],
        [(30, -12), (10, -16), (-10, -14)], [(-30, -12), (-55, -14), (-55, 0)]]
# (lon, lat, escala, color) de las manchas oscuras rojizas
PATCHES = [(-50, -8, 1.0, "#7c3a2a"), (115, -6, 0.6, "#8a4632"), (195, 2, 0.8, "#7c3a2a"), (262, -12, 0.5, "#8a4632")]
HEART_LON, HEART_LAT = 10, -14


def norm(a):
    return (a + 180) % 360 - 180


def proj(lon, lat, cx, cy, R):
    lon = max(-90, min(90, norm(lon)))
    la, lo = math.radians(lat), math.radians(lon)
    return cx + R * math.cos(la) * math.sin(lo), cy - R * math.sin(la)


def shape(path, lon0, lat0, su, sv, cx, cy, R):
    """Proyecta un contorno de Bézier sobre la esfera. None si está entero detrás."""
    pts = [path[0]] + [p for c in path[1:] for p in c]
    if all(abs(norm(lon0 + u * su)) > 90 for u, v in pts):
        return None
    def P(p):
        x, y = proj(lon0 + p[0] * su, lat0 + p[1] * sv, cx, cy, R)
        return f"{x:.1f} {y:.1f}"
    d = "M" + P(path[0])
    for c in path[1:]:
        d += " C" + " ".join(P(p) for p in c)
    return d + " Z"


def star4(x, y, r, col, op):
    return (f"<path d='M{x:.1f} {y - r:.1f} Q{x + r * 0.18:.1f} {y - r * 0.18:.1f} {x + r:.1f} {y:.1f} "
            f"Q{x + r * 0.18:.1f} {y + r * 0.18:.1f} {x:.1f} {y + r:.1f} Q{x - r * 0.18:.1f} {y + r * 0.18:.1f} {x - r:.1f} {y:.1f} "
            f"Q{x - r * 0.18:.1f} {y - r * 0.18:.1f} {x:.1f} {y - r:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='4' opacity='{op:.2f}'/>")


def probe(t):
    """Sonda espacial original: cuerpo dorado, gran antena blanca, barra de energía y dos lentes-ojo."""
    k = clamp(t / 4.0); k = 1 - (1 - k) ** 2
    x = lerp(-230, 820, k); y = 1065 + 12 * math.sin(t * 2.2)
    rot = -8 + 4 * math.sin(t * 1.7)
    blink = 0.12 if (t % 2.7) < 0.11 else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale(0.9)'>"]
    # estela de propulsión mientras viaja
    if t < 4.2:
        for i in range(5):
            ph = (t * 3 + i * 0.2) % 1
            g.append(f"<circle cx='{110 + ph * 120:.0f}' cy='{-10 + 8 * math.sin(i * 2.1):.0f}' r='{14 * (1 - ph) + 3:.1f}' "
                     f"fill='#dff3ff' opacity='{0.7 * (1 - ph) * (1 - seg(t, 3.6, 4.2)):.2f}'/>")
    # barra de energía
    g.append(f"<line x1='30' y1='20' x2='150' y2='75' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>")
    g.append(f"<line x1='30' y1='20' x2='150' y2='75' stroke='#9aa3ad' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<rect x='128' y='52' width='52' height='38' rx='10' fill='#4b4f57' stroke='{INK}' stroke-width='6' transform='rotate(24,154,71)'/>")
    # antena pequeña
    ant = 10 * math.sin(t * 4)
    g.append(f"<g transform='translate(10,-48) rotate({ant:.1f})'><line x1='0' y1='0' x2='0' y2='-62' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
             f"<circle cx='0' cy='-68' r='11' fill='#ff5a5f' stroke='{INK}' stroke-width='5'/></g>")
    # cuerpo
    g.append(f"<path d='M-55 -48 L45 -55 L82 0 L45 52 L-55 48 L-80 0 Z' fill='#f0c04a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-40 -30 L-20 -10 L5 -32 M20 30 L38 10 L58 28' fill='none' stroke='#c9922a' stroke-width='5' stroke-linecap='round'/>")
    # ojos-lente
    for ex in (-22, 26):
        g.append(f"<circle cx='{ex}' cy='0' r='22' fill='#1e2a38' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<g transform='translate({ex - 4},2) scale(1,{blink})'><circle r='11' fill='#5ec8ff'/><circle cx='-4' cy='-5' r='4.5' fill='#fff'/></g>")
    # gran antena parabólica (mira hacia Plutón, abajo a la izquierda)
    g.append("<g transform='translate(-95,8) rotate(28)'>")
    g.append(f"<ellipse cx='0' cy='0' rx='38' ry='92' fill='#f4f4ee' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='-8' cy='0' rx='24' ry='70' fill='#dcdcd2' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<line x1='-8' y1='0' x2='-62' y2='0' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
             f"<circle cx='-64' cy='0' r='10' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    # flash de la foto
    fl = seg(t, 7.05, 7.25) * (1 - seg(t, 7.3, 7.9))
    if fl > 0.01:
        g.append(f"<circle cx='-150' cy='35' r='{60 + 90 * fl:.0f}' fill='#fffbe6' opacity='{0.85 * fl:.2f}'/>")
    g.append("</g>")
    return "".join(g), (x, y)


def frame(t):
    rev = seg(t, 7.2, 7.6)
    # Plutón se acerca desde el fotograma 0 y gira
    k = clamp(t / 3.0); k = 1 - (1 - k) ** 2
    cx, cy, R = 540, lerp(1520, 1430, k), lerp(235, 300, k)
    x = clamp(t / 7.2)
    off = -170 * (1 - x ** 1.5) if t < 7.2 else 11.7 * (1 - math.exp(-3 * (t - 7.2)))
    hx, hy = proj(HEART_LON + off, HEART_LAT, cx, cy, R)

    z = 1 + 0.17 * seg(t, 7.2, 8.1)
    zx, zy = lerp(cx, hx, 0.6), lerp(cy, hy, 0.6)

    defs = ("<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0b0a24'/>"
            "<stop offset='0.6' stop-color='#1a1544'/><stop offset='1' stop-color='#2a1c52'/></linearGradient>"
            "<radialGradient id='neb'><stop offset='0' stop-color='#7d4fb8' stop-opacity='0.35'/><stop offset='1' stop-color='#7d4fb8' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='hglow'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.9 * rev:.3f}'/>"
            f"<stop offset='0.35' stop-color='#ffc2dc' stop-opacity='{0.7 * rev:.3f}'/><stop offset='1' stop-color='#ff7ab0' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='haze'><stop offset='0.86' stop-color='#9fd4ff' stop-opacity='0'/><stop offset='0.93' stop-color='#9fd4ff' stop-opacity='0.55'/>"
            "<stop offset='1' stop-color='#9fd4ff' stop-opacity='0'/></radialGradient>"
            f"<clipPath id='pl'><circle cx='{cx:.1f}' cy='{cy:.1f}' r='{R:.1f}'/></clipPath>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    s.append(f"<g transform='translate({zx:.1f},{zy:.1f}) scale({z:.4f}) translate({-zx:.1f},{-zy:.1f})'>")
    # nebulosas suaves y estrellas
    s.append(f"<ellipse cx='{250 + 10 * math.sin(t * 0.4):.0f}' cy='520' rx='420' ry='240' fill='url(#neb)'/>")
    s.append("<ellipse cx='880' cy='1250' rx='360' ry='260' fill='url(#neb)'/>")
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.55 * (0.5 + 0.5 * math.sin(t * 2.6 + ph * 3))
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff8e0' opacity='{a:.2f}'/>")
    # Sol lejano (una estrella brillante)
    s.append(f"<circle cx='960' cy='760' r='{30 + 4 * math.sin(t * 3):.1f}' fill='#ffd86b' opacity='0.25'/><circle cx='960' cy='760' r='12' fill='#ffe58a'/>")

    # Caronte, la luna de Plutón
    chx = 930 + 18 * math.sin(t * 0.5); chy = 1795 - 8 * math.cos(t * 0.5)
    s.append(f"<circle cx='{chx:.1f}' cy='{chy:.1f}' r='72' fill='#b9b2ab' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M{chx - 52:.1f} {chy - 46:.1f} Q{chx:.1f} {chy - 22:.1f} {chx + 52:.1f} {chy - 46:.1f} Q{chx:.1f} {chy - 90:.1f} {chx - 52:.1f} {chy - 46:.1f} Z' fill='#8a4a3a' stroke='{INK}' stroke-width='5'/>")
    for ccx, ccy, cr in ((-20, 18, 10), (25, 30, 7), (5, -2, 6)):
        s.append(f"<circle cx='{chx + ccx:.1f}' cy='{chy + ccy:.1f}' r='{cr}' fill='#a29a92' stroke='{INK}' stroke-width='4'/>")

    # ---- Plutón ----
    s.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{R + 26:.1f}' fill='url(#haze)'/>")   # neblina azul
    s.append("<g clip-path='url(#pl)'>")
    s.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{R:.1f}' fill='{mix('#d9ab7f', '#e4ba8f', rev)}'/>")
    s.append(f"<ellipse cx='{cx:.1f}' cy='{cy - R * 0.98:.1f}' rx='{R * 0.95:.1f}' ry='{R * 0.33:.1f}' fill='#efd2a6' stroke='{INK}' stroke-width='5'/>")
    for lon, lat, sc, col in PATCHES:
        d = shape(BLOB, lon + off, lat, sc, sc, cx, cy, R)
        if d: s.append(f"<path d='{d}' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for lon, lat, rd in CRATERS:
        L = norm(lon + off)
        if abs(L) < 84 and not (abs(norm(lon + off - (HEART_LON + off))) < 40 and -50 < lat < 22):
            px, py = proj(L, lat, cx, cy, R)
            rr = R * math.radians(rd)
            s.append(f"<ellipse cx='{px:.1f}' cy='{py:.1f}' rx='{rr * math.cos(math.radians(L)):.1f}' ry='{rr * math.cos(math.radians(lat)) * 0.9:.1f}' "
                     f"fill='#c4936a' stroke='{INK}' stroke-width='4'/>")
    s.append("</g>")
    # brillo del corazón en la revelación
    if rev > 0:
        s.append(f"<circle cx='{hx:.1f}' cy='{hy:.1f}' r='{lerp(120, 360, rev) * (1 + 0.04 * math.sin(t * 7.5)):.1f}' fill='url(#hglow)'/>")
    # el corazón (late después de la revelación)
    beat = 1 + 0.05 * rev * max(0, math.sin(t * 2 * math.pi * 1.2)) ** 3
    d = shape(HEART, HEART_LON + off, HEART_LAT, 36 * beat, 34 * beat, cx, cy, R)
    s.append("<g clip-path='url(#pl)'>")
    if d:
        s.append(f"<path d='{d}' fill='{mix('#f3dfc2', '#fff6fa', rev)}' stroke='{mix(INK, '#c2185b', rev)}' stroke-width='{lerp(6, 9, rev):.1f}' stroke-linejoin='round'/>")
        if rev > 0:
            d2 = shape(HEART, HEART_LON + off, HEART_LAT, 26 * beat, 24 * beat, cx, cy, R)
            s.append(f"<path d='{d2}' fill='none' stroke='#ffb3d1' stroke-width='10' opacity='{0.8 * rev:.2f}'/>")
    # sombra (luz desde arriba a la derecha)
    s.append(f"<path d='M{cx - R:.1f} {cy:.1f} A{R:.1f} {R:.1f} 0 1 0 {cx + R:.1f} {cy:.1f} A{R:.1f} {R:.1f} 0 1 0 {cx - R:.1f} {cy:.1f} Z "
             f"M{cx + R * 0.2 - R * 1.08:.1f} {cy - R * 0.2:.1f} A{R * 1.08:.1f} {R * 1.08:.1f} 0 1 1 {cx + R * 0.2 + R * 1.08:.1f} {cy - R * 0.2:.1f} "
             f"A{R * 1.08:.1f} {R * 1.08:.1f} 0 1 1 {cx + R * 0.2 - R * 1.08:.1f} {cy - R * 0.2:.1f} Z' fill='#2a1030' opacity='{0.28 - 0.1 * rev:.2f}' fill-rule='evenodd'/>")
    s.append("</g>")
    s.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{R:.1f}' fill='none' stroke='{INK}' stroke-width='{LW + 1}'/>")

    # ojos de Plutón: miran a la sonda; se abren de sorpresa en la revelación
    pr, (prx, pry) = probe(t)
    blink = 0.1 if ((t + 1.2) % 3.3) < 0.12 and t < 7.0 else 1.0
    big = 1 + 0.22 * rev
    for ex in (-78, 62):
        exx, eyy = cx + ex * R / 300, cy - 150 * R / 300
        dx, dy = prx - exx, pry - eyy; n = math.hypot(dx, dy) or 1
        lx, ly = (dx / n * 10, dy / n * 10) if t < 7.2 else (lerp(dx / n * 10, 0, rev), lerp(dy / n * 10, 8, rev))
        sc = R / 300 * big
        s.append(f"<g transform='translate({exx:.1f},{eyy:.1f}) scale({sc:.3f},{sc * blink:.3f})'>"
                 f"<ellipse rx='34' ry='42' fill='#fff' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{lx:.1f}' cy='{ly:.1f}' r='19' fill='#2a1a14'/><circle cx='{lx - 6:.1f}' cy='{ly - 8:.1f}' r='7' fill='#fff'/></g>")
    # mejillas
    for ex in (-130, 115):
        s.append(f"<ellipse cx='{cx + ex * R / 300:.1f}' cy='{cy - 95 * R / 300:.1f}' rx='{22 * R / 300:.1f}' ry='{12 * R / 300:.1f}' fill='#ff8a8a' opacity='{0.35 + 0.4 * rev:.2f}'/>")

    # destellos alrededor del corazón
    for i in range(9):
        a0 = 7.25 + i * 0.07
        if t > a0:
            ang = i * 2 * math.pi / 9 + 0.3
            rr = 250 + 25 * math.sin(t * 2 + i)
            sz = (14 + 10 * (i % 3)) * ease((t - a0) / 0.3) * (0.75 + 0.25 * math.sin(t * 6 + i))
            s.append(star4(hx + rr * math.cos(ang), hy + rr * 0.85 * math.sin(ang), sz, '#fff3a6' if i % 2 else '#ffd0e6', 1))

    s.append(pr)
    s.append("</g>")
    # flash global de la foto
    fl = seg(t, 7.1, 7.25) * (1 - seg(t, 7.3, 7.8))
    if fl > 0.01:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.55 * fl:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
