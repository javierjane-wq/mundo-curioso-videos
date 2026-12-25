"""2026-12-25-c1 · El pájaro carpintero golpea el tronco hasta 20 veces por segundo.

Bosque nevado de invierno. Un pájaro carpintero (original: dorso negro, pecho blanco, nuca roja)
llega volando y se agarra a un tronco seco, picotea despacio, cada vez más rápido y, en la
REVELACION, el pico se vuelve un borrón con estallido de astillas, destello y zoom.
Protagonista y acción en la mitad de abajo (y > 1000); arriba solo cielo y nieve suave.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.0    # el pico se vuelve un borrón: golpe musical
MUSICA = 2

TX = 600            # borde izquierdo del tronco (donde golpea el pico)
BY = 1370           # altura de las patas del pájaro
HOLE_Y = BY - 159   # altura del agujero

rng = np.random.default_rng(25)
SNOW = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 8), rng.uniform(40, 90), rng.uniform(0, 6.28))
        for _ in range(70)]
CLOUDS = [(150, 330, 1.2, 9), (760, 520, 1.0, 13), (420, 760, 0.8, 7)]
PINES = [(60, 1215, 1.0), (180, 1190, 1.3), (300, 1225, 0.9), (960, 1200, 1.2), (1050, 1230, 0.9),
         (410, 1240, 0.8), (880, 1240, 0.8)]


def freq(t):
    """Golpes por segundo (visual): 0 en vuelo, despacio, acelera y borrón en la revelación."""
    if t < 2.0:
        return 0.0
    if t < 4.6:
        return 2.2
    if t < REVELACION:
        return lerp(2.2, 7.0, seg(t, 4.6, REVELACION))
    return 14.0


DT = 0.002
_TS = np.arange(0, DUR + 0.1, DT)
_PH = np.cumsum([freq(x) * DT for x in _TS])
CONTACTS = []
for i in range(1, len(_PH)):
    if math.floor(_PH[i]) > math.floor(_PH[i - 1]):
        CONTACTS.append(_TS[i])


def phase(t):
    i = min(len(_PH) - 1, max(0, int(t / DT)))
    return _PH[i]


def hits_before(t):
    return sum(1 for c in CONTACTS if c <= t)


def sky(t):
    r = seg(t, REVELACION - 0.05, REVELACION + 0.35)
    top = mix("#6fb9ea", "#ff9a5c", r)
    mid = mix("#a9dcf7", "#ffcf7a", r)
    low = mix("#e3f5fd", "#fff0c4", r)
    return top, mid, low


def pine(x, y, s, col):
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<rect x='-9' y='0' width='18' height='40' fill='#6b4a33' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M0 -170 L60 -60 L35 -60 L75 10 L-75 10 L-35 -60 L-60 -60 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M0 -170 L22 -130 L8 -122 L-6 -134 L-20 -126 Z' fill='#ffffff'/>"
            f"<path d='M-35 -60 L-8 -52 L12 -62 L35 -60 L50 -34 L20 -40 L-10 -32 L-48 -38 Z' fill='#ffffff' opacity='0.9'/>"
            "</g>")


def trunk(t, shake):
    hole = clamp(hits_before(t) / 40.0)
    g = [f"<g transform='translate({shake:.1f},0)'>"]
    # tronco seco (tocón alto) con corte dentado arriba
    g.append(f"<path d='M{TX} 1920 L{TX} 1040 L{TX+40} 990 L{TX+85} 1030 L{TX+130} 975 L{TX+175} 1025 "
             f"L{TX+220} 985 L{TX+260} 1035 L{TX+260} 1920 Z' fill='#8b5a36' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # nieve encima del corte
    g.append(f"<path d='M{TX-8} 1046 Q{TX+20} 1000 {TX+40} 992 Q{TX+70} 1020 {TX+85} 1032 Q{TX+110} 990 {TX+130} 978 "
             f"Q{TX+160} 1012 {TX+175} 1027 Q{TX+200} 995 {TX+220} 988 Q{TX+250} 1020 {TX+268} 1040 "
             f"Q{TX+130} 1075 {TX-8} 1046 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # vetas de la corteza
    for bx, y1, y2 in ((TX + 55, 1110, 1380), (TX + 120, 1180, 1520), (TX + 190, 1080, 1300),
                       (TX + 75, 1480, 1760), (TX + 210, 1400, 1700), (TX + 150, 1620, 1900)):
        g.append(f"<path d='M{bx} {y1} Q{bx+12} {(y1+y2)/2:.0f} {bx-4} {y2}' fill='none' stroke='#5e3a22' stroke-width='7' stroke-linecap='round'/>")
    # nudo
    g.append(f"<ellipse cx='{TX+170}' cy='1590' rx='26' ry='36' fill='#6e4428' stroke='{INK}' stroke-width='6'/>"
             f"<ellipse cx='{TX+170}' cy='1590' rx='10' ry='16' fill='#4a2c18'/>")
    # rama corta a la derecha
    g.append(f"<path d='M{TX+258} 1230 L{TX+360} 1180 L{TX+372} 1205 L{TX+258} 1275 Z' fill='#8b5a36' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M{TX+300} 1192 Q{TX+335} 1168 {TX+372} 1176 Q{TX+352} 1196 {TX+300} 1205 Z' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
    # agujero que va creciendo donde golpea el pico
    if hole > 0:
        rx = lerp(6, 26, hole); ry = lerp(8, 34, hole)
        g.append(f"<ellipse cx='{TX+rx*0.6:.1f}' cy='{HOLE_Y}' rx='{rx:.1f}' ry='{ry:.1f}' fill='#3a2312' stroke='{INK}' stroke-width='5'/>")
        g.append(f"<ellipse cx='{TX+rx*0.6+4:.1f}' cy='{HOLE_Y+4}' rx='{rx*0.55:.1f}' ry='{ry*0.55:.1f}' fill='#1f120a'/>")
    g.append("</g>")
    return "".join(g)


def head(p, blink, ghost=1.0):
    """Cabeza del carpintero. p = 1 cuando el pico toca el tronco, 0 echada hacia atrás."""
    dx = lerp(-34, 0, p)
    rot = lerp(-12, 4, p)
    op = f" opacity='{ghost:.2f}'" if ghost < 1 else ""
    g = [f"<g transform='translate({dx:.1f},0) rotate({rot:.1f},-80,-80)'{op}>"]
    # pico largo de cincel
    g.append(f"<path d='M-60 -142 L0 -122 L-60 -102 Z' fill='#b9bec6' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("<path d='M-56 -122 L-8 -122' stroke='#6d727a' stroke-width='4' stroke-linecap='round'/>")
    # cabeza
    g.append(f"<circle cx='-88' cy='-124' r='50' fill='#1d1d24' stroke='{INK}' stroke-width='{LW}'/>")
    # nuca roja
    g.append(f"<path d='M-136 -134 Q-138 -170 -104 -176 Q-84 -178 -80 -168 Q-104 -158 -110 -120 Q-126 -116 -136 -134 Z' fill='#e8322f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # franjas blancas de la cara
    g.append(f"<path d='M-128 -118 Q-100 -100 -62 -104 Q-70 -92 -100 -90 Q-124 -96 -134 -108 Z' fill='#f7f3ea' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    g.append(f"<path d='M-114 -142 Q-96 -150 -70 -146 Q-72 -138 -96 -136 Q-108 -136 -114 -142 Z' fill='#f7f3ea'/>")
    # ojo grande con brillo (parpadea)
    g.append(f"<circle cx='-74' cy='-128' r='17' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<g transform='translate(-70,-128) scale(1,{blink:.2f})'><circle r='10' fill='#1a1010'/>"
             "<circle cx='-3' cy='-4' r='4' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def bird(t):
    land = 1.6
    k = seg(t, 0, land)
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    if t < land:
        # vuelo en arco desde la izquierda
        x = lerp(340, TX, k)
        y = lerp(1180, BY, k) - 70 * math.sin(math.pi * k)
        flap = 55 * math.sin(t * 26)
        tilt = lerp(-8, 0, k)
    else:
        x, y = TX, BY
        flap = None
        tilt = 0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({tilt:.1f}) scale(1.3)'>"]
    # sombra suave sobre el tronco
    # cola rígida apoyada en el tronco
    g.append(f"<path d='M-62 70 L-14 196 L-2 178 L-6 204 L-30 196 L-90 86 Z' fill='#1d1d24' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<ellipse cx='-78' cy='-10' rx='60' ry='104' transform='rotate(-12,-78,-10)' fill='#1d1d24' stroke='{INK}' stroke-width='{LW}'/>")
    # pecho blanco (mirando hacia el tronco)
    g.append(f"<path d='M-56 -82 Q-18 -30 -26 40 Q-34 78 -58 88 Q-74 20 -66 -60 Z' fill='#f7f3ea' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # patas agarradas al tronco (dedos en X)
    for fy in (36, 82):
        g.append(f"<path d='M-34 {fy-6} L-4 {fy-16} M-34 {fy-6} L-2 {fy+2} M-34 {fy-6} L-10 {fy+14}' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
                 f"<path d='M-34 {fy-6} L-4 {fy-16} M-34 {fy-6} L-2 {fy+2} M-34 {fy-6} L-10 {fy+14}' stroke='#8a8f98' stroke-width='5' stroke-linecap='round'/>")
    # ala
    if flap is None:
        g.append(f"<path d='M-128 -50 Q-120 -80 -88 -62 Q-62 10 -70 88 Q-112 60 -132 0 Z' fill='#26262e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        for i, (wx, wy) in enumerate(((-112, -30), (-104, 2), (-98, 34), (-120, 12), (-90, 62))):
            g.append(f"<ellipse cx='{wx}' cy='{wy}' rx='9' ry='6' fill='#ffffff'/>")
    else:
        g.append(f"<g transform='rotate({flap:.1f},-96,-50)'>"
                 f"<path d='M-96 -50 Q-200 -150 -270 -110 Q-230 -70 -250 -40 Q-190 -40 -100 -20 Z' fill='#26262e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 + "".join(f"<ellipse cx='{wx}' cy='{wy}' rx='10' ry='6' fill='#ffffff'/>" for wx, wy in ((-150, -80), (-190, -92), (-228, -96), (-170, -50), (-215, -60)))
                 + "</g>")
    # cabeza (con picoteo)
    if t < 2.0:
        g.append(head(0.15, blink))
    elif t < REVELACION:
        ph = phase(t)
        p = (0.5 + 0.5 * math.cos(2 * math.pi * ph)) ** 1.5
        g.append(head(p, blink))
    else:
        # borrón: tres cabezas fantasma + la principal
        ph = phase(t)
        p = (0.5 + 0.5 * math.cos(2 * math.pi * ph)) ** 1.5
        for gp, op in ((0.0, 0.25), (0.45, 0.35), (1.0, 0.45)):
            g.append(head(gp, 1.0, op))
        g.append(head(p, blink))
        # líneas de velocidad detrás de la cabeza
        for i, yy in enumerate((-170, -140, -110, -80)):
            ln = 60 + 25 * math.sin(t * 30 + i)
            g.append(f"<path d='M{-150 - ln:.0f} {yy} L-150 {yy}' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='0.85'/>")
    g.append("</g>")
    return "".join(g)


def chips(t, sx):
    out = []
    for i, c in enumerate(CONTACTS):
        age = t - c
        if age < 0 or age > 0.9:
            continue
        if c >= REVELACION and i % 2:
            continue
        r = np.random.default_rng(1000 + i)
        for j in range(3 if c < REVELACION else 2):
            vx = -r.uniform(180, 520); vy = -r.uniform(150, 520)
            x = TX + sx + vx * age; y = HOLE_Y + vy * age + 900 * age * age
            a = r.uniform(0, 360) + age * 720
            op = 1 - age / 0.9
            out.append(f"<rect x='-9' y='-5' width='18' height='10' rx='3' fill='#d9a46a' stroke='{INK}' stroke-width='3' "
                       f"opacity='{op:.2f}' transform='translate({x:.1f},{y:.1f}) rotate({a:.0f})'/>")
    return "".join(out)


def burst(t):
    r = seg(t, REVELACION - 0.05, REVELACION + 0.5)
    if r <= 0:
        return ""
    fade = 1 - 0.45 * seg(t, REVELACION + 1.0, DUR)
    s = []
    s.append(f"<circle cx='{TX}' cy='{HOLE_Y}' r='{lerp(40, 420, r):.0f}' fill='url(#flash)' opacity='{fade:.2f}'/>")
    # anillos de golpe
    for k in range(3):
        rr = ((t - REVELACION) * 2.2 + k / 3) % 1
        s.append(f"<circle cx='{TX}' cy='{HOLE_Y}' r='{40 + rr * 260:.0f}' fill='none' stroke='#fff6c8' stroke-width='{10 * (1 - rr):.1f}' opacity='{(1 - rr) * fade:.2f}'/>")
    # estrella de impacto
    sc = lerp(0.2, 1.0, r) * (1 + 0.08 * math.sin(t * 25))
    pts = []
    for k in range(16):
        ang = math.pi * 2 * k / 16
        rad = 95 if k % 2 == 0 else 45
        pts.append(f"{math.cos(ang) * rad:.1f},{math.sin(ang) * rad:.1f}")
    s.append(f"<g transform='translate({TX + 55},{HOLE_Y}) scale({sc:.3f}) rotate({t * 40:.0f})' opacity='{fade:.2f}'>"
             f"<polygon points='{' '.join(pts)}' fill='#ffe14d' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<circle r='34' fill='#fff8d8'/></g>")
    return "".join(s)


def frame(t):
    top, mid, low = sky(t)
    shake = 0.0
    if t > 4.6:
        amp = lerp(1.5, 7, seg(t, 4.6, REVELACION + 0.3))
        shake = amp * math.sin(t * 70)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<radialGradient id='flash'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.95'/>"
            "<stop offset='0.35' stop-color='#ffe066' stop-opacity='0.7'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.22 * seg(t, REVELACION, REVELACION + 1.0) + 0.04 * seg(t, REVELACION + 1.0, DUR)
    sc = []
    # nubes suaves que pasan
    for cx, cy, scl, sp in CLOUDS:
        x = (cx + t * sp * 3) % 1300 - 150
        sc.append(f"<g transform='translate({x:.0f},{cy}) scale({scl})' opacity='0.9'>"
                  f"<path d='M0 50 Q10 0 70 15 Q100 -35 160 5 Q220 -10 235 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # colinas nevadas lejanas
    sc.append(f"<path d='M0 1210 Q180 1120 380 1190 T760 1160 T1080 1180 L1080 1920 L0 1920 Z' fill='#dbeefa' stroke='{INK}' stroke-width='{LW}'/>")
    for px, py, ps in PINES:
        sc.append(pine(px, py, ps, "#2f7d4f" if ps > 0.95 else "#3f9461"))
    sc.append(f"<path d='M0 1300 Q260 1250 540 1290 T1080 1280 L1080 1920 L0 1920 Z' fill='#eef8ff' stroke='{INK}' stroke-width='{LW}'/>")
    # suelo nevado delante
    sc.append(f"<path d='M0 1700 Q300 1650 620 1690 T1080 1680 L1080 1920 L0 1920 Z' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>")
    sc.append(trunk(t, shake))
    sc.append(burst(t))
    sc.append(f"<g transform='translate({shake:.1f},0)'>" + bird(t) + "</g>")
    sc.append(chips(t, shake))
    # astillas caídas en la nieve al pie del tronco
    n_floor = min(12, hits_before(t - 0.9) // 2)
    for i in range(n_floor):
        r = np.random.default_rng(500 + i)
        fx = TX - r.uniform(30, 220); fy = 1760 + r.uniform(-30, 40)
        sc.append(f"<rect x='{fx:.0f}' y='{fy:.0f}' width='16' height='8' rx='3' fill='#d9a46a' stroke='{INK}' stroke-width='3' transform='rotate({r.uniform(-40, 40):.0f},{fx:.0f},{fy:.0f})'/>")
    s.append(zoom(TX - 60, HOLE_Y + 60, z, "".join(sc)))
    # nieve cayendo (por encima de todo, suave)
    for sx, sy, sr, sp, ph in SNOW:
        y = (sy + t * sp) % (H + 40) - 20
        x = sx + 18 * math.sin(t * 1.3 + ph)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{sr:.1f}' fill='#ffffff' opacity='0.85'/>")
    from lib import svg
    return svg("".join(s), defs)
