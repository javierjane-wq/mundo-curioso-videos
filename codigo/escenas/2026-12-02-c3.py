"""2026-12-02-c3 · Historia: en la antigua Roma la ropa se lavaba con pis; el amoníaco de la orina
quitaba la grasa y la suciedad (World History Encyclopedia «The Fullers of Ancient Rome», Wikipedia «Fullo»).

0-2,5 s  calle romana con acueducto; un ánfora con cara llega dando saltitos junto a una pila de
         piedra donde flota una túnica muy sucia (moscas alrededor)
2,5-5    el ánfora mira la túnica, se balancea; burbujas en el agua
5-7,3    el ánfora se inclina y vierte un chorro amarillo: el agua se vuelve amarilla y hace espuma
7,35     REVELACION: la túnica sale de la pila blanquísima, brillo, destellos y zoom
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.35
MUSICA = 8

rng = np.random.default_rng(31)
CLOUDS = [(160, 330, 1.1, 10), (760, 520, 0.9, 7), (430, 760, 0.75, 12)]
BUBBLES = [(rng.uniform(-230, 230), rng.uniform(0, 1), rng.uniform(7, 15), rng.uniform(0.7, 1.4)) for _ in range(14)]
FOAM = [(rng.uniform(-250, 250), rng.uniform(-30, 30), rng.uniform(18, 34)) for _ in range(22)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(220, 430), rng.uniform(0, 1)) for _ in range(12)]
FLIES = [(rng.uniform(0, 6.28), rng.uniform(1.6, 2.6), rng.uniform(60, 130)) for _ in range(4)]
STONES = [(x, y) for y in (1300, 1390, 1490, 1600, 1720, 1850) for x in range(-60 if (y // 10) % 2 else 20, 1140, 170)]

TUB_X, TUB_Y = 650, 1500     # centro de la boca de la pila
TUB_RX, TUB_RY = 285, 62


def tunic_path():
    """Túnica romana en forma de T, centrada en 0,0 (cuello arriba)."""
    return ("M-70 -150 Q0 -118 70 -150 L165 -130 L230 -40 L170 0 L130 -50 L135 170 Q0 190 -135 170 "
            "L-130 -50 L-170 0 L-230 -40 L-165 -130 Z")


def tunic(t, clean):
    dirty = 1 - clean
    col = mix("#9c8458", "#ffffff", clean)
    g = [f"<path d='{tunic_path()}' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"]
    # cuello
    g.append(f"<path d='M-70 -150 Q0 -100 70 -150' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # franja roja (clavus) para que se vea romana
    for sx in (-60, 60):
        g.append(f"<path d='M{sx} -128 L{sx*1.05:.0f} 178' stroke='{mix('#7a3a2a', '#c8322b', clean)}' stroke-width='18' stroke-linecap='round'/>")
    # pliegues
    for fx, c in ((-95, 0.5), (0, 0.3), (95, 0.5)):
        g.append(f"<path d='M{fx} -40 Q{fx + 14} 60 {fx - 6} 165' fill='none' stroke='{mix('#6e5a38', '#c9d6e6', clean)}' stroke-width='6' stroke-linecap='round' opacity='0.8'/>")
    # manchas de barro
    if dirty > 0.02:
        for mx, my, mr in ((-80, -60, 34), (40, 20, 42), (-30, 110, 30), (95, 120, 22), (150, -60, 20), (-170, -50, 16)):
            g.append(f"<ellipse cx='{mx}' cy='{my}' rx='{mr}' ry='{mr*0.75:.0f}' fill='#5b4026' opacity='{0.85*dirty:.2f}'/>")
    return "".join(g)


def amphora(t):
    """Ánfora de barro con dos asas, pie puntiagudo y cara."""
    x = lerp(-200, 285, seg(t, 0, 2.1))
    hop = abs(math.sin(t * math.pi * 2.4)) * 55 * (1 - seg(t, 1.8, 2.2))
    sway = 4 * math.sin(t * 2.6) * (1 - seg(t, 4.8, 5.3))
    tilt = lerp(0, 66, seg(t, 4.9, 5.7)) * (1 - seg(t, 7.2, 7.9))
    happy = seg(t, 7.35, 7.6)
    lift = 170 * seg(t, 4.8, 5.5) * (1 - seg(t, 7.2, 7.9))
    y = 1440 - hop - lift
    x += 40 * seg(t, 4.8, 5.5) * (1 - seg(t, 7.2, 7.9))
    blink = 0.12 if ((t + 0.4) % 2.9) < 0.12 else 1.0
    look = lerp(0, 12, seg(t, 2.4, 3.0))
    g = [f"<ellipse cx='{x:.1f}' cy='1640' rx='{lerp(110, 80, (hop + lift) / 225):.0f}' ry='20' fill='#000' opacity='0.2'/>"]
    g.append(f"<g transform='translate({x:.1f},{y:.1f}) scale(0.85) rotate({tilt + sway:.1f},0,120)'>")
    body = ("M-55 -175 L55 -175 L60 -140 Q170 -90 160 40 Q150 140 30 210 L0 255 L-30 210 "
            "Q-150 140 -160 40 Q-170 -90 -60 -140 Z")
    # asas
    for sx in (-1, 1):
        g.append(f"<path d='M{sx*58} -150 Q{sx*150} -170 {sx*128} -70' fill='none' stroke='{INK}' stroke-width='34' stroke-linecap='round'/>"
                 f"<path d='M{sx*58} -150 Q{sx*150} -170 {sx*128} -70' fill='none' stroke='#c9713f' stroke-width='18' stroke-linecap='round'/>")
    g.append(f"<path d='{body}' fill='#d9824a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # brillo y bandas decorativas
    g.append("<path d='M-110 -40 Q-120 40 -80 110' fill='none' stroke='#f2b07a' stroke-width='16' stroke-linecap='round' opacity='0.8'/>")
    g.append(f"<path d='M-150 -20 Q0 10 150 -20' fill='none' stroke='#8e4524' stroke-width='10'/>")
    g.append(f"<path d='M-130 130 Q0 160 130 130' fill='none' stroke='#8e4524' stroke-width='10'/>")
    # boca
    g.append(f"<rect x='-70' y='-200' width='140' height='34' rx='12' fill='#c9713f' stroke='{INK}' stroke-width='{LW}'/>")
    # cara
    for ex in (-48, 48):
        g.append(f"<ellipse cx='{ex}' cy='-70' rx='27' ry='{31*blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + look:.1f}' cy='-64' r='13' fill='{INK}'/><circle cx='{ex + look - 5:.1f}' cy='-70' r='5' fill='#fff'/>")
    if happy > 0.5:
        g.append(f"<path d='M-40 -20 Q0 40 40 -20 Z' fill='#6b1f24' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-28 -18 Q0 6 28 -18' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append("<ellipse cx='-86' cy='-28' rx='18' ry='10' fill='#ff8f7a' opacity='0.7'/><ellipse cx='86' cy='-28' rx='18' ry='10' fill='#ff8f7a' opacity='0.7'/>")
    g.append("</g>")
    return "".join(g), x, y, tilt


def background(t):
    s = []
    # nubes
    for i, (cx, cy, sc, sp) in enumerate(CLOUDS):
        dx = (cx + t * sp * 3) % 1400 - 160
        s.append(f"<g transform='translate({dx:.0f},{cy}) scale({sc})' opacity='0.95'>"
                 f"<path d='M0 60 Q-10 0 60 10 Q90 -40 160 -5 Q230 -30 250 40 Q290 60 260 80 L10 80 Q-30 78 0 60 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # colinas lejanas
    s.append(f"<path d='M0 1040 Q220 960 460 1020 T1080 990 L1080 1300 L0 1300 Z' fill='#9cc77a' stroke='{INK}' stroke-width='7'/>")
    # cipreses
    for cx, hh in ((70, 230), (150, 180), (980, 250), (1040, 190)):
        s.append(f"<path d='M{cx} {1150 - hh} Q{cx + 34} {1150 - hh*0.4:.0f} {cx + 22} 1150 L{cx - 22} 1150 Q{cx - 34} {1150 - hh*0.4:.0f} {cx} {1150 - hh} Z' fill='#3f7d4a' stroke='{INK}' stroke-width='6'/>")
    # acueducto
    top = 1010
    s.append(f"<rect x='180' y='{top}' width='780' height='40' fill='#e6c79a' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='180' y='{top + 40}' width='780' height='160' fill='#e9cfa6' stroke='{INK}' stroke-width='7'/>")
    for ax in range(210, 960, 125):
        s.append(f"<path d='M{ax} {top + 200} L{ax} {top + 105} A47 47 0 0 1 {ax + 94} {top + 105} L{ax + 94} {top + 200} Z' fill='#bfe3f2' stroke='{INK}' stroke-width='6'/>")
    # casas con tejado de teja
    for hx, hw, hh, col in ((0, 230, 120, '#f3dfc0'), (840, 240, 110, '#f0d2b0')):
        s.append(f"<rect x='{hx}' y='{1260 - hh}' width='{hw}' height='{hh + 40}' fill='{col}' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<path d='M{hx - 14} {1260 - hh} L{hx + hw / 2} {1260 - hh - 50} L{hx + hw + 14} {1260 - hh} Z' fill='#c4532e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        s.append(f"<rect x='{hx + hw / 2 - 26}' y='{1220 - hh + 70}' width='52' height='70' rx='24' fill='#7a4a2c' stroke='{INK}' stroke-width='6'/>")
    # suelo empedrado
    s.append(f"<rect x='0' y='1260' width='{W}' height='{H - 1260}' fill='#d8c3a0' stroke='{INK}' stroke-width='{LW}'/>")
    for sx, sy in STONES:
        s.append(f"<rect x='{sx}' y='{sy}' width='150' height='{70 + (sy - 1300) // 12}' rx='18' fill='#cbb48e' stroke='#a88f68' stroke-width='5'/>")
    # vasijas de recogida junto a la pared (decorado)
    for vx in (930, 1020):
        s.append(f"<path d='M{vx - 34} 1300 Q{vx - 50} 1360 {vx - 22} 1390 L{vx + 22} 1390 Q{vx + 50} 1360 {vx + 34} 1300 Z' fill='#b9683a' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='{vx - 38}' y='1290' width='76' height='16' rx='6' fill='#a65a30' stroke='{INK}' stroke-width='5'/>")
    return "".join(s)


def frame(t):
    pour = seg(t, 5.5, 6.0) * (1 - seg(t, 7.0, 7.35))
    yellow = seg(t, 5.7, 7.0)
    clean = seg(t, 7.35, 7.9)
    rise = seg(t, 7.3, 8.1)
    sky_top = mix("#7cc6f2", "#9fd8ff", clean); sky_low = mix("#d7f0ff", "#fff6d8", clean)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{sky_top}'/>"
            f"<stop offset='1' stop-color='{sky_low}'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0' stop-color='#fffbe6' stop-opacity='{0.95*clean:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffe680' stop-opacity='{0.55*clean:.3f}'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol
    s.append(f"<circle cx='880' cy='{250}' r='{70 + 4*math.sin(t*2):.0f}' fill='#ffe066' stroke='#ffb347' stroke-width='8'/>")
    z = 1 + 0.09 * seg(t, 7.35, 9.5)
    back = background(t)
    inner = []

    am, ax, ay, tilt = amphora(t)
    # pila de piedra: parte de atrás
    inner.append(f"<ellipse cx='{TUB_X}' cy='1690' rx='{TUB_RX + 30}' ry='26' fill='#000' opacity='0.2'/>")
    inner.append(f"<ellipse cx='{TUB_X}' cy='{TUB_Y}' rx='{TUB_RX}' ry='{TUB_RY}' fill='#9a9a92' stroke='{INK}' stroke-width='{LW}'/>")
    water = mix(mix("#7a8a6a", "#e8c93a", yellow), "#f3e27a", clean)
    inner.append(f"<ellipse cx='{TUB_X}' cy='{TUB_Y + 6}' rx='{TUB_RX - 22}' ry='{TUB_RY - 16}' fill='{water}' stroke='{INK}' stroke-width='5'/>")
    # ondas
    for k in range(2):
        ph = (t * 0.8 + k * 0.5) % 1
        inner.append(f"<ellipse cx='{TUB_X}' cy='{TUB_Y + 6}' rx='{(TUB_RX - 40) * ph:.0f}' ry='{(TUB_RY - 24) * ph:.0f}' fill='none' stroke='#ffffff' stroke-width='4' opacity='{0.5 * (1 - ph):.2f}'/>")
    # túnica: flota en la pila y en la revelación sale volando, limpia
    bob = 6 * math.sin(t * 2.2)
    tx = TUB_X + lerp(0, -10, rise)
    ty = lerp(TUB_Y - 40 + bob, 1198 + 8 * math.sin(t * 2.5), rise)
    tsc = lerp(0.82, 1.0, rise)
    trot = lerp(-8 + 3 * math.sin(t * 1.7), 2 * math.sin(t * 2.5), rise)
    # brillo detrás de la túnica limpia
    if clean > 0.01:
        inner.append(f"<circle cx='{tx:.0f}' cy='{ty:.0f}' r='{lerp(120, 470, clean):.0f}' fill='url(#glow)'/>")
        for i in range(12):
            a = i * 30 + t * 18
            inner.append(f"<path d='M0 0 L-26 -440 L26 -440 Z' transform='translate({tx:.0f},{ty:.0f}) rotate({a:.1f})' fill='#fff3b0' opacity='{0.35*clean:.2f}'/>")
    inner.append(f"<g transform='translate({tx:.1f},{ty:.1f}) rotate({trot:.1f}) scale({tsc:.3f})'>{tunic(t, clean)}</g>")
    # parte delantera de la pila (tapa la túnica bajo el borde)
    front = (f"M{TUB_X - TUB_RX} {TUB_Y} A{TUB_RX} {TUB_RY} 0 0 0 {TUB_X + TUB_RX} {TUB_Y} "
             f"L{TUB_X + TUB_RX - 20} {TUB_Y + 170} Q{TUB_X} {TUB_Y + 215} {TUB_X - TUB_RX + 20} {TUB_Y + 170} Z")
    inner.append(f"<path d='{front}' fill='#b3b3aa' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    inner.append(f"<path d='M{TUB_X - TUB_RX + 30} {TUB_Y + 95} Q{TUB_X} {TUB_Y + 140} {TUB_X + TUB_RX - 30} {TUB_Y + 95}' fill='none' stroke='#8c8c84' stroke-width='8'/>")
    for bx in (-180, 20, 190):
        inner.append(f"<rect x='{TUB_X + bx - 30}' y='{TUB_Y + 120 + abs(bx) * 0.05:.0f}' width='60' height='30' rx='8' fill='#9e9e95' stroke='#7c7c74' stroke-width='4'/>")
    # burbujas
    for bx, ph, br, sp in BUBBLES:
        k = (t * sp + ph) % 1
        if yellow > 0.05 or k < 0.6:
            inner.append(f"<circle cx='{TUB_X + bx:.0f}' cy='{TUB_Y - 10 - k * 120 * (0.4 + yellow):.0f}' r='{br * (0.6 + yellow):.1f}' fill='#ffffff' stroke='{INK}' stroke-width='3' opacity='{(1 - k) * 0.85:.2f}'/>")
    # espuma al echar el pis
    fo = seg(t, 6.0, 7.0)
    if fo > 0.01:
        for fx, fy, fr in FOAM:
            if abs(fx) < TUB_RX - 40:
                inner.append(f"<circle cx='{TUB_X + fx:.0f}' cy='{TUB_Y + fy * 0.6 - 4:.0f}' r='{fr * fo * (1 + 0.08*math.sin(t*6 + fx)):.1f}' fill='#fffbe0' stroke='{INK}' stroke-width='3'/>")
    # chorro amarillo desde la boca del ánfora
    if pour > 0.01:
        ang = math.radians(tilt)
        # boca a (0,-185) girada alrededor de (0,120)
        mx = ax + math.sin(ang) * 305 * 0.85
        my = ay + (120 - math.cos(ang) * 305) * 0.85
        ex, ey = max(mx + 150, TUB_X - 160), TUB_Y + 4
        cxp, cyp = mx + 120, my - 20
        wob = 6 * math.sin(t * 20)
        inner.append(f"<path d='M{mx:.0f} {my:.0f} Q{cxp:.0f} {cyp:.0f} {ex + wob:.0f} {ey:.0f}' fill='none' stroke='{INK}' stroke-width='{34 * pour + 10:.0f}' stroke-linecap='round'/>"
                     f"<path d='M{mx:.0f} {my:.0f} Q{cxp:.0f} {cyp:.0f} {ex + wob:.0f} {ey:.0f}' fill='none' stroke='#f5d02e' stroke-width='{34 * pour:.0f}' stroke-linecap='round'/>")
        for i in range(5):
            k = (t * 2.5 + i / 5) % 1
            inner.append(f"<circle cx='{ex - 40 + 90 * k + 15*math.sin(i*3):.0f}' cy='{ey - 50 * math.sin(math.pi * k):.0f}' r='9' fill='#f5d02e' stroke='{INK}' stroke-width='3'/>")
    inner.append(am)
    # moscas alrededor de la túnica sucia
    fly_a = 1 - seg(t, 7.3, 7.6)
    if fly_a > 0.02:
        for ph, sp, rr in FLIES:
            fx = TUB_X + rr * 1.6 * math.cos(t * sp * 2 + ph)
            fy = TUB_Y - 170 + rr * 0.6 * math.sin(t * sp * 3 + ph)
            wing = 0.5 + 0.5 * math.sin(t * 60 + ph)
            inner.append(f"<g transform='translate({fx:.0f},{fy:.0f})' opacity='{fly_a:.2f}'>"
                         f"<ellipse cx='-6' cy='-10' rx='10' ry='{4 + 6*wing:.1f}' fill='#e8f4ff' stroke='{INK}' stroke-width='3'/>"
                         f"<ellipse cx='8' cy='-10' rx='10' ry='{4 + 6*wing:.1f}' fill='#e8f4ff' stroke='{INK}' stroke-width='3'/>"
                         f"<circle r='10' fill='{INK}'/></g>")
    # destellos de limpieza
    if clean > 0.01:
        for a0, rr, ph in SPARK:
            k = (t * 0.9 + ph) % 1
            a = a0 + t * 0.4
            px = tx + math.cos(a) * rr; py = ty + math.sin(a) * rr * 0.9
            sc = (0.5 + math.sin(math.pi * k)) * clean * 1.2
            inner.append(f"<path d='M0 -30 L8 -8 L30 0 L8 8 L0 30 L-8 8 L-30 0 L-8 -8 Z' transform='translate({px:.0f},{py:.0f}) scale({sc:.2f})' fill='#ffffff' stroke='{INK}' stroke-width='4'/>")
    fg = f"<g transform='translate(540,1560) scale(1.25) translate(-540,-1500)'>{''.join(inner)}</g>"
    s.append(f"<g transform='translate(600,1300) scale({z:.4f}) translate(-600,-1300)'>{back}{fg}</g>")
    s.append("</svg>")
    return "".join(s)
