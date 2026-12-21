"""En pleno invierno del norte la Tierra está MÁS CERCA del Sol que en verano.

Una Tierra original con gorro de lana en el polo norte entra tiritando entre copos, con la Luna dando
vueltas. Mira al Sol, chiquito y lejano (línea de distancia). Se enciende su eje inclinado: el norte
queda de espaldas al Sol y los rayos dan de lleno más abajo. En la REVELACION el Sol crece de golpe,
la Tierra se le acerca con los brazos abiertos y, detrás, más lejos, se ve la Tierra de julio con
gafas de sol. El espacio se tiñe de naranja, chispas y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, svg, zoom

DUR = 10.0
REVELACION = 7.2   # el Sol se acerca: golpe musical
MUSICA = 8

R = 205
TILT = 23.4
rng = np.random.default_rng(12212)
STARS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(110)]
FLAKES = [(rng.uniform(-330, 330), rng.uniform(0, 1), rng.uniform(13, 25), rng.uniform(0, 6.28), rng.uniform(0.22, 0.4)) for _ in range(16)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(230, 430), rng.uniform(9, 17), rng.uniform(0, 1)) for _ in range(22)]

NAM = "M-168 -96 Q-140 -160 -60 -176 Q0 -182 26 -150 Q0 -128 14 -100 Q-22 -92 -34 -58 Q-60 -52 -58 -24 Q-44 -8 -22 4 Q-20 18 -40 14 Q-84 -4 -96 -34 Q-132 -58 -168 -96 Z"
SAM = "M-36 22 Q6 6 44 38 Q92 54 80 92 Q56 122 34 160 Q22 192 6 186 Q4 130 -28 92 Q-52 52 -36 22 Z"
AFR = "M206 -74 Q150 -64 132 -14 Q126 28 164 36 Q170 88 206 104 Z"
GRO = "M46 -186 Q86 -190 98 -160 Q84 -132 62 -130 Q42 -154 46 -186 Z"
CAP = "M-210 -98 Q-176 -84 -146 -112 Q-112 -92 -78 -116 Q-40 -94 -4 -120 Q34 -98 70 -118 Q112 -92 146 -112 Q176 -84 210 -98 L210 -230 L-210 -230 Z"
ANT = "M-210 176 Q-120 150 -60 168 Q10 152 70 168 Q130 152 210 176 L210 230 L-210 230 Z"


def estado(t):
    """Posición de la Tierra y del Sol en cada momento."""
    e = seg(t, 0, 1.5)
    rv = seg(t, REVELACION - 0.05, REVELACION + 0.65)
    x = lerp(850, 660, e); y = lerp(1490, 1440, e)
    x = lerp(x, 610, rv); y = lerp(y, 1262, rv)
    y += 9 * math.sin(t * 2.1)
    frio = (1 - seg(t, 4.8, 5.4)) if t < REVELACION else 0
    x += frio * 5 * math.sin(t * 46) * (0.45 + 0.55 * (math.sin(t * 3.1) > -0.2))
    lejos = seg(t, 2.6, 4.0)
    sr = lerp(lerp(92, 66, lejos), 330, rv) * (1 + 0.012 * math.sin(t * 5))
    sx = lerp(lerp(190, 135, lejos), 90, rv); sy = lerp(lerp(1185, 1130, lejos), 1650, rv)
    return x, y, sx, sy, sr, rv, frio


def ojo(x, y, px, py, blink, r=39, pr=20):
    return (f"<g transform='translate({x},{y}) scale(1,{blink:.2f})'><ellipse rx='{r}' ry='{r * 1.16:.0f}' fill='#fff' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='{px:.1f}' cy='{py:.1f}' r='{pr}' fill='{INK}'/><circle cx='{px - 6:.1f}' cy='{py - 8:.1f}' r='7' fill='#fff'/></g>")


def sol(t, x, y, r, rv):
    k = r / 100
    g = [f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * lerp(2.5, 2.7, rv):.0f}' fill='url(#sg)'/>",
         f"<g transform='translate({x:.1f},{y:.1f}) scale({k:.3f})'>"]
    sw = LW / k if k < 1 else lerp(LW, 11, rv) / k
    a0 = t * 16
    for i in range(12):
        L = 158 + 9 * math.sin(t * 5 + i * 1.9)
        g.append(f"<path d='M-17 -112 L0 {-L:.1f} L17 -112 Z' transform='rotate({a0 + i * 30:.1f})' fill='#ff9d2e' stroke='{INK}' stroke-width='{sw:.2f}' stroke-linejoin='round'/>")
    g.append(f"<circle r='100' fill='#ffd23f' stroke='{INK}' stroke-width='{sw:.2f}'/>")
    g.append("<path d='M-74 -46 A88 88 0 0 1 -6 -87' fill='none' stroke='#fff3b0' stroke-width='11' stroke-linecap='round'/>")
    b = 1.0 if (t + 1.1) % 2.7 > 0.13 else 0.12
    fx = lerp(8, 30, rv); fy = lerp(4, 8, rv)      # mira hacia la Tierra
    for ex in (-28, 28):
        g.append(f"<g transform='translate({ex + fx:.1f},{fy - 10:.1f}) scale(1,{b})'><ellipse rx='13' ry='17' fill='{INK}'/><circle cx='-4' cy='-6' r='5' fill='#fff'/></g>")
        g.append(f"<ellipse cx='{ex * 1.75 + fx:.1f}' cy='{fy + 17:.1f}' rx='12' ry='8' fill='#ff8a5c' opacity='0.75'/>")
    g.append(f"<path d='M{fx - 18:.1f} {fy + 16:.1f} Q{fx:.1f} {fy + 40:.1f} {fx + 18:.1f} {fy + 16:.1f} Z' fill='#a83232' stroke='{INK}' stroke-width='{max(sw * .6, 2):.2f}' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def brazo(sx, sy, hx, hy, bend):
    """Bracito con manopla roja."""
    mx, my = (sx + hx) / 2, (sy + hy) / 2 + bend
    d = f"M{sx:.0f} {sy:.0f} Q{mx:.0f} {my:.0f} {hx:.0f} {hy:.0f}"
    lado = -1 if sx < 0 else 1
    ang = math.degrees(math.atan2(hy - my, hx - mx)) + 90
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='36' stroke-linecap='round'/>"
            f"<path d='{d}' fill='none' stroke='#3aa0ee' stroke-width='20' stroke-linecap='round'/>"
            f"<g transform='translate({hx:.0f},{hy:.0f}) rotate({ang:.0f})'>"
            f"<ellipse cx='{-lado * 27}' cy='-10' rx='13' ry='19' fill='#e8433f' stroke='{INK}' stroke-width='7' transform='rotate({-lado * 28} {-lado * 27} -10)'/>"
            f"<ellipse cx='0' cy='-18' rx='29' ry='35' fill='#e8433f' stroke='{INK}' stroke-width='{LW - 1}'/>"
            f"<rect x='-27' y='8' width='54' height='20' rx='10' fill='#fff' stroke='{INK}' stroke-width='7'/></g>")


def globo(t, uid, r=R, nieve=1.0):
    """Esfera con continentes (América en el centro), eje vertical en su propio sistema."""
    g = [f"<clipPath id='{uid}'><circle r='{R}'/></clipPath><circle r='{R}' fill='#2f8fe8'/><g clip-path='url(#{uid})'>",
         f"<circle cx='-70' cy='30' r='{R - 40}' fill='#4aa8f5' opacity='0.75'/>"]
    for d in (NAM, SAM, AFR, GRO):
        g.append(f"<path d='{d}' fill='#55c56b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    if nieve > 0.02:
        g.append(f"<g transform='translate(0,{lerp(-90, 0, nieve):.0f})'><path d='{CAP}' fill='#f4fbff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    g.append(f"<path d='{ANT}' fill='#f4fbff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    return "".join(g)


def tierra(t, x, y, sx, sy, rv, frio):
    eje = seg(t, 4.95, 5.5) * (1 - 0.0 * rv)
    bal = 2.5 * math.sin(t * 1.7) * (1 - eje) + 4 * math.sin(t * 5) * rv
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({1 - 0.12 * rv:.3f})'>",
         f"<circle r='{R + 60}' fill='url(#atm)'/>"]
    # eje inclinado (barra roja) y vertical de referencia
    late = 1 + 0.10 * math.sin(t * 9)
    if eje > 0.01:
        o = eje * (1 - seg(t, 7.0, 7.3))
        if o > 0.01:
            L = 390 * ease(clamp(eje * 1.1))
            g.append(f"<line x1='0' y1='{-L:.0f}' x2='0' y2='{L * .8:.0f}' stroke='#fff' stroke-width='8' stroke-dasharray='20 16' opacity='{0.75 * o:.2f}'/>")
            a = math.radians(TILT)
            g.append(f"<path d='M0 -400 A400 400 0 0 1 {400 * math.sin(a) * eje:.0f} {-400 * math.cos(a * eje):.0f}' fill='none' stroke='#ffd23f' stroke-width='{13 * late:.1f}' stroke-linecap='round' opacity='{o:.2f}'/>")
            for s_ in (-1, 1):
                g.append(f"<g transform='rotate({TILT})' opacity='{o:.2f}'><line x1='0' y1='{s_ * 190}' x2='0' y2='{s_ * L * 1.1:.0f}' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>"
                         f"<line x1='0' y1='{s_ * 190}' x2='0' y2='{s_ * L * 1.1:.0f}' stroke='#ff5a5f' stroke-width='14' stroke-linecap='round'/></g>")
    g.append(f"<g transform='rotate({TILT + bal:.2f})'>")
    g.append(globo(t, "ct"))
    g.append("</g>")
    # noche: lado opuesto al Sol, y luz cálida en el lado del Sol
    ang = math.degrees(math.atan2(sy - y, sx - x))    # dirección hacia el Sol
    g.append(f"<g transform='rotate({ang - 180:.1f})'><path d='M0 {-R} A{R} {R} 0 0 1 0 {R} A{R * 0.45:.0f} {R} 0 0 0 0 {-R} Z' fill='#0b1240' opacity='{lerp(0.30, 0.2, rv):.2f}' transform='translate(0,0)'/>"
             f"<path d='M0 {-R} A{R} {R} 0 0 0 0 {R} A{R * 0.62:.0f} {R} 0 0 1 0 {-R} Z' fill='#ffd76a' opacity='{0.30 * max(eje, rv):.2f}'/></g>")
    g.append(f"<circle r='{R}' fill='none' stroke='{INK}' stroke-width='{LW + 1}'/>")
    # gorro de lana en el polo norte
    g.append(f"<g transform='rotate({TILT + bal:.2f}) translate(0,{-8 * rebote(t, REVELACION, .5):.1f})'>")
    pom = 7 * math.sin(t * 7)
    g.append(f"<path d='M-124 -158 Q-122 -292 0 -300 Q122 -292 124 -158 Z' fill='#e8433f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("<path d='M-104 -212 L-74 -240 L-44 -212 L-14 -240 L16 -212 L46 -240 L76 -212 L104 -236' fill='none' stroke='#fff' stroke-width='13' stroke-linejoin='round' stroke-linecap='round'/>")
    g.append(f"<rect x='-142' y='-188' width='284' height='54' rx='27' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>")
    for lx in range(-108, 120, 36):
        g.append(f"<line x1='{lx}' y1='-176' x2='{lx}' y2='-146' stroke='#c9d6e6' stroke-width='7' stroke-linecap='round'/>")
    if eje * (1 - rv) < 0.5 or True:
        g.append(f"<g transform='translate({pom:.1f},-312)'><circle r='38' fill='#fff' stroke='{INK}' stroke-width='{LW}'/><path d='M-16 -8 Q-4 -20 10 -14 M-12 12 Q2 18 16 6' fill='none' stroke='#c9d6e6' stroke-width='7' stroke-linecap='round'/></g>")
    g.append("</g>")
    # cara
    b = 1.0 if (t + 0.4) % 2.9 > 0.13 else 0.1
    d = math.hypot(sx - x, sy - y)
    mira = max(seg(t, 2.4, 2.9) * (1 - seg(t, 5.0, 5.4)), rv)
    px = lerp(4 * math.sin(t * 1.3), (sx - x) / d * 17, mira); py = lerp(2, (sy - y) / d * 17, mira)
    px = lerp(px, 11, seg(t, 5.1, 5.5) * (1 - rv)); py = lerp(py, -17, seg(t, 5.1, 5.5) * (1 - rv))   # mira su eje
    g.append(f"<g transform='rotate({8 + bal:.1f})'>")
    er = lerp(39, 45, rv)
    for ex in (-58, 48):
        g.append(ojo(ex, -30, px, py, b, r=round(er), pr=20))
        g.append(f"<ellipse cx='{ex * 1.62 + 3:.0f}' cy='36' rx='25' ry='16' fill='{mix('#8fb8ff', '#ff8fa0', max(rv, seg(t, 4.9, 5.4)))}' opacity='0.85'/>")
    cej = lerp(-6, -26, rv) - 6 * mira
    q = 9 * (1 - rv)
    g.append(f"<path d='M-88 {-88 + cej + q:.0f} L-34 {-92 + cej - q:.0f} M24 {-92 + cej - q:.0f} L78 {-88 + cej + q:.0f}' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>")
    if rv > 0.4:                              # sonrisa enorme
        g.append(f"<path d='M-50 34 Q-5 {30:.0f} 40 34 Q36 98 -5 98 Q-46 98 -50 34 Z' fill='#8e2430' stroke='{INK}' stroke-width='{LW - 1}' stroke-linejoin='round'/><path d='M-28 84 Q-5 62 20 84 Q8 95 -5 95 Q-18 95 -28 84 Z' fill='#ff8fa0'/>")
    elif t < 2.5:                             # castañetea los dientes
        j = 3 * math.sin(t * 46)
        g.append(f"<g transform='translate(0,{j:.1f})'><rect x='-46' y='34' width='82' height='34' rx='15' fill='#fff' stroke='{INK}' stroke-width='8'/><path d='M-44 51 L34 51 M-19 36 L-19 66 M8 36 L8 66' stroke='{INK}' stroke-width='5'/></g>")
    elif t < 4.95:                            # duda
        g.append(f"<path d='M-34 56 Q-16 40 0 54 T34 50' fill='none' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>")
    else:                                     # «¡ah!»
        g.append(f"<ellipse cx='-5' cy='58' rx='19' ry='{20 + 4 * math.sin(t * 6):.0f}' fill='#8e2430' stroke='{INK}' stroke-width='8'/>")
    g.append("</g>")
    # brazos
    abr = rv; tir = 7 * math.sin(t * 40) * frio
    pens = seg(t, 2.6, 3.1) * (1 - seg(t, 4.8, 5.2))
    lx, ly = -72 + tir, 128
    rx_, ry_ = 62 - tir, 132
    rx_ = lerp(rx_, 84, pens); ry_ = lerp(ry_, 92, pens)
    baja = seg(t, 4.9, 5.3)
    lx, ly = lerp(lx, -262, baja), lerp(ly, 96 + 10 * math.sin(t * 4), baja)
    rx_, ry_ = lerp(rx_, 258, baja), lerp(ry_, 110 + 10 * math.sin(t * 4 + 1), baja)
    ola = 24 * math.sin(t * 9)
    lx, ly = lerp(lx, -300, abr), lerp(ly, -36 + ola, abr)
    rx_, ry_ = lerp(rx_, 304, abr), lerp(ry_, -56 - ola, abr)
    g.append(brazo(-192, 72, lx, ly, lerp(42, 26, baja)))
    g.append(brazo(192, 72, rx_, ry_, lerp(42, 26, baja)))
    g.append("</g>")
    return "".join(g)


def luna(t, x, y, delante):
    a = t * 0.95 + 2.4
    if (math.sin(a) > 0) != delante:
        return ""
    lx, ly = x + 350 * math.cos(a), y + 40 + 92 * math.sin(a)
    r = 34 + 6 * math.sin(a)
    return (f"<g transform='translate({lx:.1f},{ly:.1f})'><circle r='{r:.1f}' fill='#e6e8ef' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='-9' cy='-7' r='8' fill='#c3c8d6'/><circle cx='11' cy='5' r='6' fill='#c3c8d6'/><circle cx='-4' cy='14' r='4.5' fill='#c3c8d6'/></g>")


def copo(x, y, r, giro, o):
    p = "".join(f"<g transform='rotate({a})'><path d='M0 0 L0 {-r:.1f} M0 {-r * .6:.1f} L{r * .32:.1f} {-r * .92:.1f} M0 {-r * .6:.1f} L{-r * .32:.1f} {-r * .92:.1f}'/></g>" for a in range(0, 360, 60))
    return f"<g transform='translate({x:.1f},{y:.1f}) rotate({giro:.0f})' stroke='#eaf7ff' stroke-width='5' stroke-linecap='round' fill='none' opacity='{o:.2f}'>{p}</g>"


def julio(t, k):
    """La Tierra de julio: más lejos del Sol, pequeñita, con gafas de sol."""
    if k <= 0.01:
        return ""
    e = 0.43 * k
    b = 5 * math.sin(t * 4)
    return (f"<g transform='translate(932,{1735 + b:.0f}) scale({e:.3f})'>"
            f"<circle r='{R + 34}' fill='none' stroke='#fff' stroke-width='12' stroke-dasharray='34 24' transform='rotate({t * 20:.0f})' opacity='0.9'/>"
            f"<g transform='rotate({TILT})'>{globo(t, 'cj', nieve=0.35)}</g><circle r='{R}' fill='none' stroke='{INK}' stroke-width='17'/>"
            f"<path d='M-122 -58 L122 -58 L112 -4 Q104 34 64 34 Q22 34 14 -16 L-14 -16 Q-22 34 -64 34 Q-104 34 -112 -4 Z' fill='#1c2233' stroke='{INK}' stroke-width='14' stroke-linejoin='round'/>"
            f"<path d='M-92 -34 L-62 4 M38 -34 L68 4' stroke='#8fb3e8' stroke-width='13' stroke-linecap='round'/>"
            f"<path d='M-50 84 Q0 126 50 84' fill='none' stroke='{INK}' stroke-width='17' stroke-linecap='round'/></g>")


def frame(t):
    x, y, sx, sy, sr, rv, frio = estado(t)
    warm = seg(t, 7.15, 7.9)
    top = mix("#0b1238", "#3a1650", warm); mid = mix("#1a2560", "#8a2f63", warm); low = mix("#2d3f8f", "#f07a3c", warm)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='sg'><stop offset='0.3' stop-color='#ffe27a' stop-opacity='0.75'/><stop offset='0.6' stop-color='#ffb13d' stop-opacity='0.32'/><stop offset='1' stop-color='#ff8a2e' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='atm'><stop offset='0.74' stop-color='{mix('#8fd6ff', '#ffe08a', warm)}' stop-opacity='0.6'/><stop offset='1' stop-color='{mix('#8fd6ff', '#ffe08a', warm)}' stop-opacity='0'/></radialGradient>"
            f"<linearGradient id='ray' gradientUnits='userSpaceOnUse' x1='{sx:.0f}' y1='{sy:.0f}' x2='{x:.0f}' y2='{y + 60:.0f}'><stop offset='0' stop-color='#ffe27a' stop-opacity='0.95'/><stop offset='1' stop-color='#ffe27a' stop-opacity='0.6'/></linearGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    c = []
    # nebulosas suaves
    neb = mix("#3a4db0", "#d0506a", warm)
    dx = 14 * math.sin(t * 0.5)
    c.append(f"<path d='M-60 {1010} Q240 {930 + dx:.0f} 520 1030 T1140 960 L1140 1130 Q800 1190 540 1130 T-60 1190 Z' fill='{neb}' opacity='0.28'/>")
    c.append(f"<path d='M-60 {1700} Q300 {1600 - dx:.0f} 620 1720 T1140 1640 L1140 1980 L-60 1980 Z' fill='{neb}' opacity='0.38'/>")
    c.append(f"<path d='M-60 {1820} Q260 {1750 + dx:.0f} 560 1830 T1140 1790 L1140 1980 L-60 1980 Z' fill='{neb}' opacity='0.45'/>")
    for px, py, pr, ph in STARS:
        a = (0.55 + 0.45 * math.sin(t * 3 + ph)) * (0.55 if py < 950 else 1)
        c.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{pr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # estrella fugaz de adorno
    f = (t - 3.0) / 0.7
    if 0 < f < 1:
        fx, fy = lerp(1120, 760, f), lerp(960, 1090, f)
        c.append(f"<path d='M{fx:.0f} {fy:.0f} l130 -47' stroke='#fff' stroke-width='9' stroke-linecap='round' opacity='{math.sin(math.pi * f):.2f}'/>")
    # línea de distancia Sol–Tierra (alargándose)
    dl = seg(t, 2.6, 3.8) * (1 - seg(t, 4.8, 5.1))
    u = math.hypot(x - sx, y - sy); ux, uy = (x - sx) / u, (y - sy) / u
    if dl > 0.01:
        a0, a1 = sr * 1.75, lerp(sr * 1.75, u - R - 26, seg(t, 2.6, 3.8))
        p0 = (sx + ux * a0, sy + uy * a0); p1 = (sx + ux * a1, sy + uy * a1)
        for col, w_ in ((INK, 24), ("#ffffff", 12)):
            c.append(f"<path d='M{p0[0]:.0f} {p0[1]:.0f} L{p1[0]:.0f} {p1[1]:.0f}' stroke='{col}' stroke-width='{w_}' stroke-linecap='round' stroke-dasharray='30 30' stroke-dashoffset='{-t * 60:.0f}' opacity='{dl:.2f}'/>")
    # rayos de luz: dan de lleno en la mitad sur
    lz = seg(t, 5.3, 5.9) * (1 - seg(t, 7.0, 7.3))
    if lz > 0.01:
        q1 = (x - 196, y - 60); q2 = (x - 40, y + 200)
        c.append(f"<path d='M{sx + 20:.0f} {sy - 20:.0f} L{q1[0]:.0f} {q1[1]:.0f} L{q2[0]:.0f} {q2[1]:.0f} L{sx - 10:.0f} {sy + 40:.0f} Z' fill='url(#ray)' opacity='{lz * (0.85 + 0.15 * math.sin(t * 8)):.2f}'/>")
    # comparación de distancias en la revelación
    kj = rebote(t, 7.55, 0.5)
    if kj > 0.05:
        for col, w_ in ((INK, 20), ("#ffffff", 10)):
            c.append(f"<path d='M{sx + sr:.0f} 1705 L{lerp(sx + sr, 815, clamp(kj)):.0f} 1730' stroke='{col}' stroke-width='{w_}' stroke-linecap='round' stroke-dasharray='26 26' stroke-dashoffset='{-t * 50:.0f}'/>")
    # onda de luz del Sol
    w = (t - REVELACION) / 1.1
    if 0 < w < 1:
        c.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{lerp(200, 1150, w):.0f}' fill='none' stroke='#ffe27a' stroke-width='{lerp(60, 6, w):.0f}' opacity='{0.75 * (1 - w):.2f}'/>")
    c.append(sol(t, sx, sy, sr, rv))
    c.append(julio(t, kj))
    c.append(luna(t, x, y, False))
    c.append(tierra(t, x, y, sx, sy, rv, frio))
    c.append(luna(t, x, y, True))
    # copos alrededor de la mitad norte
    kf = 1 - seg(t, 6.9, 7.4)
    if kf > 0.01:
        for fx, f0, fr, ph, vel in FLAKES:
            k = (f0 + t * vel) % 1
            yy = y - 440 + k * 470
            c.append(copo(x + fx + 26 * math.sin(t * 1.6 + ph), yy, fr, t * 50 + ph * 57, kf * math.sin(math.pi * k)))
    # chispas de calor
    if rv > 0.05:
        for a, d, r, ph in SPARK:
            k = ((t - REVELACION) * 0.75 + ph) % 1
            px, py = x + math.cos(a) * (d * 0.75 + 90 * k), y + math.sin(a) * (d * 0.7 + 80 * k)
            o = math.sin(math.pi * k) * rv
            q = r * (0.6 + 0.6 * k)
            c.append(f"<path d='M{px:.0f} {py - q * 1.5:.0f} L{px + q * .4:.0f} {py - q * .4:.0f} L{px + q * 1.5:.0f} {py:.0f} L{px + q * .4:.0f} {py + q * .4:.0f} L{px:.0f} {py + q * 1.5:.0f} L{px - q * .4:.0f} {py + q * .4:.0f} L{px - q * 1.5:.0f} {py:.0f} L{px - q * .4:.0f} {py - q * .4:.0f} Z' fill='#fff3b0' opacity='{o:.2f}'/>")
    z = 1 + 0.05 * seg(t, 4.9, 6.8) * (1 - seg(t, 7.0, 7.3)) + 0.06 * seg(t, 7.2, 9.6)
    s.append(zoom(560, 1400, z, "".join(c)))
    fl = seg(t, 7.12, 7.22) * (1 - seg(t, 7.25, 7.7))
    if fl > 0.01:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff1b8' opacity='{0.55 * fl:.2f}'/>")
    return svg("".join(s), defs)
