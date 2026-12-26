"""La primera bicicleta no tenía pedales: la «máquina para correr» (Laufmaschine) de Karl Drais, de madera
(fresno) y con dos ruedas, se movía empujando el suelo con los pies. Su primer paseo conocido fue el
12-06-1817 en Mannheim (de Mannheim al Schwetzinger Relaishaus y vuelta, unos 14 km en más o menos una hora).
Fuentes: Wikipedia «Karl Drais»; The Irish Times (10-06-2017); DPMA «200 years ago».

Composición: cielo tranquilo arriba (logo y textos); camino de tierra, colinas y un pueblito al fondo en la
mitad de abajo. Un caballero original con chistera monta una draisiana de madera y avanza empujando con los
pies. En la tensión aparecen unos pedales «fantasma» en la rueda delantera; en la revelación se esfuman con
un ¡puf!, la cámara se acerca a los pies, que levantan polvo, sale un abanico de luz y acelera.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 6.8    # los pedales fantasma desaparecen: ¡sin pedales!
MUSICA = 7

rng = np.random.default_rng(1817)
STONES = [(rng.uniform(0, 1600), rng.uniform(1730, 1900), rng.uniform(10, 24)) for _ in range(26)]
TUFTS = [(rng.uniform(0, 1700), rng.uniform(1650, 1700)) for _ in range(12)]
SPARK = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 6.28)) for _ in range(14)]
BIRDS = [(260, 640, 0.0), (340, 600, 0.4), (410, 660, 0.8)]

GROUND = 1700          # línea del suelo (donde pisan los pies)
WR = 100               # radio de las ruedas
RX0, RX1 = 40, 470   # entrada del jinete


def rider_x(t):
    return lerp(RX0, RX1, seg(t, 0, 2.3))


def travel(t):
    """Distancia recorrida (px): más rápido después de la revelación."""
    return 360 * t + 340 * max(0.0, t - 7.1) + 170 * seg(t, 6.8, 7.4) * 0.6


def scroll(t):
    return max(0.0, travel(t) - (rider_x(t) - RX0))


def ik(hx, hy, fx, fy, l1, l2):
    d = min(math.hypot(fx - hx, fy - hy), l1 + l2 - 1)
    a = math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1))
    base = math.atan2(fy - hy, fx - hx)
    return hx + l1 * math.cos(base - a), hy + l1 * math.sin(base - a)


def foot(phase):
    """Pie respecto a la cadera: apoyo (empuja hacia atrás) y vuelo (vuelve adelante levantado)."""
    p = phase % 1.0
    if p < 0.55:
        k = p / 0.55
        return lerp(70, -110, k), 100, True
    k = (p - 0.55) / 0.45
    return lerp(-110, 70, ease(k)), 100 - 70 * math.sin(math.pi * k), False


def leg(t, phase, near):
    hx, hy = -30, -150
    fx, fy, down = foot(phase)
    kx, ky = ik(hx, hy, fx, fy - 18, 140, 140)
    trou = "#f2e3c0" if near else "#d6c49c"
    boot = "#3b2a20" if near else "#2a1d16"
    g = [f"<path d='M{hx} {hy} L{kx:.1f} {ky:.1f} L{fx:.1f} {fy - 18:.1f}' fill='none' stroke='{INK}' stroke-width='42' stroke-linecap='round' stroke-linejoin='round'/>",
         f"<path d='M{hx} {hy} L{kx:.1f} {ky:.1f} L{fx:.1f} {fy - 18:.1f}' fill='none' stroke='{trou}' stroke-width='27' stroke-linecap='round' stroke-linejoin='round'/>",
         f"<path d='M{fx - 22:.1f} {fy - 40:.1f} L{fx + 6:.1f} {fy - 40:.1f} Q{fx + 44:.1f} {fy - 26:.1f} {fx + 46:.1f} {fy - 2:.1f} L{fx - 24:.1f} {fy - 2:.1f} Z' "
         f"fill='{boot}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"]
    return "".join(g)


def wheel(cx, rot):
    g = [f"<g transform='translate({cx},0) rotate({rot:.1f})'>",
         f"<circle r='{WR}' fill='#4a3a30' stroke='{INK}' stroke-width='{LW}'/>",
         f"<circle r='{WR - 14}' fill='#f6e7c8' stroke='{INK}' stroke-width='6'/>",
         f"<circle r='{WR - 26}' fill='none' stroke='#b5763a' stroke-width='14'/>"]
    for a in range(0, 360, 36):
        g.append(f"<line x1='0' y1='0' x2='{(WR - 20) * math.cos(math.radians(a)):.1f}' y2='{(WR - 20) * math.sin(math.radians(a)):.1f}' "
                 f"stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                 f"<line x1='0' y1='0' x2='{(WR - 20) * math.cos(math.radians(a)):.1f}' y2='{(WR - 20) * math.sin(math.radians(a)):.1f}' "
                 f"stroke='#c98b4a' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle r='20' fill='#c98b4a' stroke='{INK}' stroke-width='6'/><circle r='7' fill='{INK}'/></g>")
    return "".join(g)


def ghost_pedals(t, rot):
    """Pedales «fantasma» en la rueda delantera durante la tensión; se esfuman en la revelación."""
    a = seg(t, 5.0, 5.6) * (1 - seg(t, 6.75, 6.95))
    if a < 0.02:
        return ""
    pul = 0.85 + 0.15 * math.sin(t * 12)
    g = [f"<g transform='translate(170,0)' opacity='{a * pul:.2f}'>",
         f"<circle r='76' fill='#7fe3ff' fill-opacity='0.35' stroke='#ffffff' stroke-width='8' stroke-dasharray='16 10'/>"]
    for s in (1, -1):
        ang = math.radians(rot * 1.0 + (0 if s > 0 else 180))
        x, y = 62 * math.cos(ang), 62 * math.sin(ang)
        g.append(f"<line x1='0' y1='0' x2='{x:.1f}' y2='{y:.1f}' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
                 f"<line x1='0' y1='0' x2='{x:.1f}' y2='{y:.1f}' stroke='#7fe3ff' stroke-width='14' stroke-linecap='round'/>"
                 f"<rect x='{x - 26:.1f}' y='{y - 9:.1f}' width='52' height='18' rx='6' fill='#bff1ff' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    # ¡puf! de humo al desaparecer
    k = clamp((t - 6.8) / 0.55)
    if 0 < k < 1:
        g.append(f"<g transform='translate(170,0)' opacity='{1 - k:.2f}'>")
        for i in range(7):
            ang = i * 2 * math.pi / 7
            r = 40 + 90 * k
            g.append(f"<circle cx='{r * math.cos(ang):.1f}' cy='{r * math.sin(ang):.1f}' r='{30 * (1 - 0.4 * k):.1f}' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
        g.append("</g>")
    return "".join(g)


def rider(t, rev):
    """Caballero original con chistera y frac azul sobre una draisiana de madera (sin pedales)."""
    x = rider_x(t)
    tr = travel(t)
    rot = math.degrees(tr / WR)
    phase = tr / 310.0
    bob = 4 * math.sin(phase * 4 * math.pi)
    blink = 0.12 if (t % 2.9) < 0.12 else 1.0
    tails = 10 * math.sin(t * 9) + 14 * rev
    g = [f"<g transform='translate({x:.1f},{GROUND}) scale(1.15) translate(0,{-WR})'>",
         f"<ellipse cx='0' cy='{WR + 6}' rx='300' ry='22' fill='#000' opacity='0.18'/>"]
    # pierna del fondo
    g.append(leg(t, phase + 0.5, False))
    # ruedas
    g.append(wheel(-170, rot) + wheel(170, rot))
    # horquillas
    g.append(f"<path d='M-190 -118 L-172 0 M-150 -118 L-168 0' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
             f"<path d='M-190 -118 L-172 0 M-150 -118 L-168 0' stroke='#8a5426' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M176 0 L150 -225' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M176 0 L150 -225' stroke='#8a5426' stroke-width='11' stroke-linecap='round'/>")
    # viga de madera
    g.append(f"<path d='M-235 -138 Q-60 -150 205 -132 L205 -110 Q-60 -124 -235 -114 Z' fill='#b5763a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<line x1='-200' y1='-125' x2='180' y2='-121' stroke='#8a5426' stroke-width='4'/>")
    # apoyabrazos acolchado y manillar
    g.append(f"<path d='M70 -132 L82 -178' stroke='{INK}' stroke-width='12'/>"
             f"<path d='M40 -190 Q82 -206 124 -190 L120 -172 Q82 -186 44 -172 Z' fill='#c0392b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<line x1='150' y1='-225' x2='110' y2='-232' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<line x1='150' y1='-225' x2='110' y2='-232' stroke='#6b3f1d' stroke-width='8' stroke-linecap='round'/>")
    # sillín
    g.append(f"<path d='M-90 -146 Q-30 -170 30 -148 L26 -136 L-86 -136 Z' fill='#6b3f1d' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # pedales fantasma
    g.append(ghost_pedals(t, rot))
    # pierna de delante
    g.append(leg(t, phase, True))
    # cuerpo con frac (los faldones ondean detrás)
    g.append(f"<g transform='translate(0,{bob:.1f})'>")
    g.append(f"<path d='M-60 -170 Q-110 {-150 + tails * 0.3:.0f} -150 {-110 + tails:.0f} L-128 {-96 + tails:.0f} Q-90 -130 -40 -140 Z' fill='#245bb5' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-62 -150 Q-74 -250 -20 -305 L30 -305 Q64 -250 46 -150 Z' fill='#2f6fd6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-6 -300 L14 -230 L32 -300 Z' fill='#fff7e6' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<circle cx='26' cy='-215' r='6' fill='#ffd23f' stroke='{INK}' stroke-width='3'/><circle cx='28' cy='-180' r='6' fill='#ffd23f' stroke='{INK}' stroke-width='3'/>")
    # brazo (al manillar)
    sx, sy = 2, -285
    hx, hy = 112 - bob * 0, -232 - bob
    ex, ey = ik(sx, sy, hx, hy, 82, 82)
    ey = ey + 16  # codo un poco hacia abajo
    g.append(f"<path d='M{sx} {sy} L{ex:.1f} {ey:.1f} L{hx:.1f} {hy:.1f}' fill='none' stroke='{INK}' stroke-width='34' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M{sx} {sy} L{ex:.1f} {ey:.1f} L{hx:.1f} {hy:.1f}' fill='none' stroke='#2f6fd6' stroke-width='21' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<circle cx='{hx:.1f}' cy='{hy:.1f}' r='15' fill='#ffd7b5' stroke='{INK}' stroke-width='6'/>")
    # cabeza
    tilt = -4 * math.sin(t * 3) - 6 * rev
    g.append(f"<g transform='translate(14,-360) rotate({tilt:.1f})'>")
    g.append(f"<path d='M-12 40 L-12 62 L22 62 L22 40 Z' fill='#ffd7b5' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-28 50 Q5 74 40 50 L44 66 Q5 86 -32 66 Z' fill='#fff7e6' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle r='56' fill='#ffd7b5' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='-50' cy='6' rx='12' ry='16' fill='#ffc59a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-56 -14 Q-60 20 -40 34 L-34 -6 Z' fill='#7a4a24' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    eye = lerp(13, 16, rev)
    for ex2 in (6, 32):
        g.append(f"<ellipse cx='{ex2}' cy='-2' rx='9' ry='{eye * blink:.1f}' fill='{INK}'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex2 + 3}' cy='-7' r='3.5' fill='#fff'/>")
    g.append(f"<path d='M10 -24 Q20 -30 28 -24' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("<circle cx='48' cy='18' r='9' fill='#ff8fa3' opacity='0.75'/><circle cx='-6' cy='20' r='9' fill='#ff8fa3' opacity='0.75'/>")
    g.append(f"<path d='M44 6 Q60 12 46 20' fill='#ffc59a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    mo = lerp(8, 22, rev)
    g.append(f"<path d='M8 28 Q24 {28 + mo:.0f} 40 26 Z' fill='#8a2433' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # chistera (salta un poco en la revelación)
    hat_up = 26 * math.sin(math.pi * clamp((t - 6.8) / 0.6))
    g.append(f"<g transform='translate(0,{-hat_up:.1f}) rotate({-8 * clamp((t - 6.8) / 0.6) * (1 - clamp((t - 7.4) / 0.4)):.1f})'>")
    g.append(f"<rect x='-66' y='-58' width='132' height='18' rx='9' fill='#2b2b3a' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-40 -52 L-46 -150 Q0 -160 46 -150 L40 -52 Z' fill='#2b2b3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-42 -82 L42 -82 L41 -66 L-41 -66 Z' fill='#e63946'/>")
    g.append("</g></g></g>")
    # polvo de los pies al empujar
    for k in range(6):
        pp = (phase - k * 0.17) % 1.0
        for off in (0, 0.5):
            q = (phase + off) % 1.0
            age = (q - 0.45) % 1.0
            if age < 0.4:
                size = (14 + 26 * age / 0.4) * (1 + 0.6 * rev)
                op = 0.9 * (1 - age / 0.4)
                g.append(f"<circle cx='{-120 - 140 * age - 60 * rev:.1f}' cy='{WR - 6 - 40 * age:.1f}' r='{size:.1f}' fill='#f3dcae' "
                         f"stroke='{INK}' stroke-width='4' opacity='{op:.2f}'/>")
        break
    g.append("</g>")
    return "".join(g)


def cloud(x, y, s, col):
    return (f"<g transform='translate({x:.0f},{y}) scale({s})'>"
            f"<path d='M0 60 Q-10 10 50 16 Q70 -30 130 0 Q190 -20 210 30 Q260 34 250 60 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def house(x, y, w, h, wall, roof):
    return (f"<rect x='{x}' y='{y - h}' width='{w}' height='{h}' fill='{wall}' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M{x - 8} {y - h} L{x + w / 2} {y - h - w * 0.55} L{x + w + 8} {y - h} Z' fill='{roof}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<rect x='{x + w * 0.3}' y='{y - h * 0.6}' width='{w * 0.4}' height='{h * 0.3}' fill='#ffe08a' stroke='{INK}' stroke-width='4'/>")


def town(dx):
    g = [f"<g transform='translate({dx:.1f},0)'>"]
    for base in (0, 1400):
        b = base
        g.append(house(b + 40, 1330, 90, 80, "#f7e1c3", "#d9534f"))
        g.append(house(b + 150, 1330, 110, 100, "#fff3d6", "#b8553a"))
        # torre de iglesia
        g.append(f"<rect x='{b + 290}' y='1160' width='70' height='170' fill='#f2dcc0' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M{b + 284} 1160 Q{b + 325} 1120 {b + 366} 1160 Z' fill='#5c9e8f' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M{b + 305} 1135 Q{b + 325} 1070 {b + 345} 1135 Z' fill='#5c9e8f' stroke='{INK}' stroke-width='6'/>"
                 f"<line x1='{b + 325}' y1='1085' x2='{b + 325}' y2='1050' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{b + 325}' cy='1200' r='16' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        g.append(house(b + 390, 1330, 100, 90, "#ffe9c9", "#c44536"))
        g.append(house(b + 520, 1330, 80, 70, "#f7e1c3", "#d9534f"))
        g.append(house(b + 840, 1330, 120, 95, "#fff3d6", "#b8553a"))
        g.append(house(b + 990, 1330, 90, 75, "#ffe9c9", "#c44536"))
        g.append(house(b + 1120, 1330, 110, 105, "#f7e1c3", "#d9534f"))
    g.append("</g>")
    return "".join(g)


def tree(x, y, s, sway):
    return (f"<g transform='translate({x:.1f},{y}) scale({s})'>"
            f"<rect x='-14' y='-90' width='28' height='95' fill='#8a5426' stroke='{INK}' stroke-width='6'/>"
            f"<g transform='rotate({sway:.1f},0,-90)'><circle cx='0' cy='-150' r='72' fill='#3f9b4a' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='-44' cy='-110' r='48' fill='#4cb35a' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='44' cy='-112' r='50' fill='#4cb35a' stroke='{INK}' stroke-width='7'/></g></g>")


def frame(t):
    rev = seg(t, 6.8, 7.4)
    sc = scroll(t)
    top = mix("#5ab8f5", "#ffc14d", rev); mid = mix("#a8defa", "#ffe59a", rev); low = mix("#fff1c9", "#fff6d8", rev)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         "<radialGradient id='sunglow'><stop offset='0' stop-color='#fff8d0' stop-opacity='0.9'/><stop offset='1' stop-color='#ffd36b' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='burst'><stop offset='0' stop-color='#fff7c2' stop-opacity='{0.85 * rev:.2f}'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol y nubes (arriba, tranquilo)
    s.append("<circle cx='860' cy='300' r='230' fill='url(#sunglow)'/>")
    s.append(f"<circle cx='860' cy='300' r='{86 + 4 * math.sin(t * 2):.1f}' fill='#ffe066' stroke='{INK}' stroke-width='8'/>")
    for i, (cx, cy, scl) in enumerate([(120, 470, 1.0), (620, 760, 0.8), (-200, 880, 1.2)]):
        x = (cx + t * (18 + 8 * i) - 0.05 * sc) % 1500 - 260
        s.append(cloud(x, cy, scl, "#ffffff"))
    # pájaros
    for bx, by, ph in BIRDS:
        x = (bx + t * 60) % 1300 - 100
        f = 14 * math.sin(t * 10 + ph * 6)
        s.append(f"<path d='M{x - 22:.0f} {by + f * 0.3:.0f} Q{x - 11:.0f} {by - f:.0f} {x:.0f} {by:.0f} Q{x + 11:.0f} {by - f:.0f} {x + 22:.0f} {by + f * 0.3:.0f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # cámara: acercamiento a los pies en la revelación
    rx = rider_x(t)
    z = 1 + 0.15 * seg(t, 6.8, 7.8)
    cx, cy = rx + 10, 1690
    s.append(f"<g transform='translate({cx:.1f},{cy}) scale({z:.4f}) translate({-cx:.1f},{-cy})'>")
    # abanico de luz detrás del jinete (revelación)
    if rev > 0.01:
        s.append(f"<circle cx='{rx:.1f}' cy='1250' r='{lerp(200, 760, rev):.0f}' fill='url(#burst)'/>")
        rays = []
        for i in range(16):
            a0 = math.radians(i * 22.5 + t * 25); a1 = a0 + math.radians(9)
            R = 900
            rays.append(f"M{rx:.0f} 1250 L{rx + R * math.cos(a0):.0f} {1250 + R * math.sin(a0):.0f} L{rx + R * math.cos(a1):.0f} {1250 + R * math.sin(a1):.0f} Z")
        s.append(f"<path d='{' '.join(rays)}' fill='#fff3b0' opacity='{0.45 * rev:.2f}'/>")
    # colinas
    hx = -(0.15 * sc) % 1080
    for base in (hx - 1080, hx, hx + 1080):
        s.append(f"<path d='M{base} 1290 Q{base + 200} 1150 {base + 420} 1240 T{base + 820} 1210 T{base + 1080} 1290 L{base + 1080} 1500 L{base} 1500 Z' fill='#8fd17a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # pueblo
    s.append(town(-(0.3 * sc) % 1400 - 1400))
    s.append(f"<rect x='-400' y='1330' width='{W + 800}' height='400' fill='#6cbf5e' stroke='{INK}' stroke-width='{LW}'/>")
    # árboles
    for i in range(6):
        x = (i * 330 + 120 - 0.6 * sc) % 1980 - 300
        s.append(tree(x, 1470, 0.85 + 0.1 * (i % 2), 3 * math.sin(t * 2 + i)))
    # camino
    s.append(f"<path d='M-400 1660 L{W + 400} 1660 L{W + 400} 1960 L-400 1960 Z' fill='#d9a066' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-400 1660 L{W + 400} 1660' stroke='#b9824c' stroke-width='6' transform='translate(0,14)'/>")
    for x0, y0, r0 in STONES:
        x = (x0 - sc) % 1600 - 260
        s.append(f"<ellipse cx='{x:.0f}' cy='{y0:.0f}' rx='{r0:.0f}' ry='{r0 * 0.55:.0f}' fill='#b98a5a' stroke='{INK}' stroke-width='5'/>")
    for x0, y0 in TUFTS:
        x = (x0 - 0.8 * sc) % 1700 - 300
        s.append(f"<path d='M{x:.0f} 1662 L{x + 10:.0f} 1626 L{x + 18:.0f} 1660 L{x + 30:.0f} 1632 L{x + 36:.0f} 1662 Z' fill='#4cb35a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    if rev > 0.01:
        # líneas de velocidad
        for i in range(7):
            y = 1380 + i * 52
            x = (900 - (t * 1600 + i * 270) % 1400)
            s.append(f"<line x1='{x:.0f}' y1='{y}' x2='{x + 180:.0f}' y2='{y}' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='{0.8 * rev:.2f}'/>")
    s.append(rider(t, rev))
    # destellos en la revelación
    if rev > 0.01:
        for dx, dy, ph in SPARK:
            a = rev * (0.5 + 0.5 * math.sin(t * 8 + ph))
            px, py = rx + dx * 380, 1400 + dy * 260
            r = 18 * a + 4
            s.append(f"<path d='M{px:.0f} {py - r:.0f} L{px + r * 0.3:.0f} {py - r * 0.3:.0f} L{px + r:.0f} {py:.0f} L{px + r * 0.3:.0f} {py + r * 0.3:.0f} "
                     f"L{px:.0f} {py + r:.0f} L{px - r * 0.3:.0f} {py + r * 0.3:.0f} L{px - r:.0f} {py:.0f} L{px - r * 0.3:.0f} {py - r * 0.3:.0f} Z' fill='#ffe066' stroke='{INK}' stroke-width='3' opacity='{a:.2f}'/>")
    s.append("</g></svg>")
    return "".join(s)
