"""El limpiaparabrisas lo inventó una mujer: un tranvía bajo la nieve y un conductor que no ve.

Dato: Mary Anderson (Birmingham, Alabama) vio en Nueva York a un conductor de tranvía que casi no
veía por la nieve y el aguanieve del cristal (abría la ventana y lo limpiaba a mano). Inventó un
brazo con escobilla de goma que se movía con una palanca desde dentro y lo patentó en 1903
(patente de EE. UU. n.º 743.801). Fuentes: Lemelson-MIT «Mary Anderson»; History.com
«Mary Anderson patents windshield wiper» (10-11-1903).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.8    # aparece la escobilla y barre la nieve: golpe musical
MUSICA = 8

rng = np.random.default_rng(31)
SNOW = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 10), rng.uniform(60, 160), rng.uniform(0, 6.28)) for _ in range(120)]
BUILD = [(-20, 860, 230, "#3a3f6e"), (200, 960, 190, "#2f3560"), (380, 900, 150, "#363b69"),
         (720, 930, 170, "#30365f"), (880, 870, 230, "#3a3f6e")]
WIN_RNG = np.random.default_rng(5)
FROST_BLOBS = [(int(WIN_RNG.uniform(330, 750)), int(WIN_RNG.choice([1140, 1400, WIN_RNG.uniform(1150, 1390)])), int(WIN_RNG.uniform(18, 40))) for _ in range(26)]

# parabrisas (coordenadas absolutas antes de escalar el tranvía)
GX0, GY0, GX1, GY1 = 325, 1135, 755, 1405
PX, PY = 540, 1408           # eje de la escobilla
R_SWEEP = 330


def wiper_angle(t):
    if t < REVELACION:
        return -84
    if t < 7.45:
        return lerp(-84, 84, seg(t, REVELACION, 7.45))
    if t < 8.1:
        return lerp(84, -84, seg(t, 7.45, 8.1))
    return -84 * math.cos(math.pi * (t - 8.1) / 0.9)


def pt(a, r):
    ra = math.radians(a)
    return PX + r * math.sin(ra), PY - r * math.cos(ra)


def fondo(t, rev):
    s = []
    # edificios con ventanas iluminadas (lejos, tranquilos)
    for i, (x, y, w, col) in enumerate(BUILD):
        s.append(f"<rect x='{x}' y='{y}' width='{w}' height='{1300 - y}' fill='{mix(col, '#4a4f86', rev * 0.4)}' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<rect x='{x - 8}' y='{y - 14}' width='{w + 16}' height='22' rx='8' fill='#f4f8ff' stroke='{INK}' stroke-width='5'/>")
        for wx in range(x + 28, x + w - 30, 56):
            for wy in range(y + 50, 1240, 80):
                on = (wx * 7 + wy * 3 + i) % 5 != 0
                fl = 0.75 + 0.25 * math.sin(t * 2.3 + wx + wy)
                c = mix("#ffcf5a", "#fff1b0", fl) if on else "#262a4d"
                s.append(f"<rect x='{wx}' y='{wy}' width='30' height='42' rx='5' fill='{c}' stroke='{INK}' stroke-width='4'/>")
    # cable del tranvía
    s.append(f"<path d='M-20 905 Q540 935 1100 905' fill='none' stroke='{INK}' stroke-width='6'/>")
    # calle nevada
    s.append(f"<rect x='0' y='1290' width='{W}' height='{H - 1290}' fill='{mix('#cdd9ee', '#e8f0fb', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 1290 Q300 1270 540 1292 T1080 1285 L1080 1320 L0 1320 Z' fill='#f6faff'/>")
    # raíles en perspectiva
    for x0, x1 in ((330, 505), (750, 575)):
        s.append(f"<path d='M{x0} 1920 L{x1} 1295' stroke='#7c8496' stroke-width='14' stroke-linecap='round'/>")
    # farola a la izquierda
    glow = 0.55 + 0.15 * math.sin(t * 5)
    s.append(f"<circle cx='120' cy='1060' r='110' fill='url(#lamp)' opacity='{glow:.2f}'/>")
    s.append(f"<rect x='110' y='1080' width='20' height='560' rx='6' fill='#3b3f4a' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M85 1080 L155 1080 L140 1030 L100 1030 Z' fill='#ffe58a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<path d='M90 1030 L150 1030 L120 1000 Z' fill='#3b3f4a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<ellipse cx='120' cy='1640' rx='60' ry='14' fill='#f6faff' stroke='{INK}' stroke-width='5'/>")
    # montoncitos de nieve
    for x, y, r in ((960, 1700, 90), (40, 1820, 80), (1030, 1880, 70)):
        s.append(f"<ellipse cx='{x}' cy='{y}' rx='{r}' ry='{r * 0.45:.0f}' fill='#f7fbff' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def conductor(t, rev, squint):
    """Conductor original: gorra azul, bigote y ojos grandes."""
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    ey = max(0.12, lerp(1.0, 0.3, squint) * blink)
    if rev > 0.5: ey = 1.15 * blink
    bob = 3 * math.sin(t * 6)
    g = [f"<g transform='translate(0,{bob:.1f})'>"]
    # abrigo y hombros
    g.append(f"<path d='M410 1420 Q420 1350 540 1345 Q660 1350 670 1420 Z' fill='#2c4a8a' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M540 1350 L540 1420' stroke='#f2c94c' stroke-width='6' stroke-dasharray='2 18' stroke-linecap='round'/>")
    # cabeza
    g.append(f"<circle cx='540' cy='1270' r='72' fill='#f2c29b' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='470' cy='1280' r='14' fill='#f2c29b' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle cx='610' cy='1280' r='14' fill='#f2c29b' stroke='{INK}' stroke-width='5'/>")
    # gorra
    g.append(f"<path d='M466 1240 Q470 1172 540 1170 Q610 1172 614 1240 Z' fill='#2c4a8a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M458 1240 L622 1240 Q600 1262 540 1260 Q480 1262 458 1240 Z' fill='#1d2f5a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='540' cy='1205' r='9' fill='#f2c94c' stroke='{INK}' stroke-width='4'/>")
    # ojos
    for ex in (512, 568):
        g.append(f"<g transform='translate({ex},1282) scale(1,{ey:.2f})'><ellipse rx='17' ry='20' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cy='3' r='9' fill='{INK}'/><circle cx='-3' cy='-2' r='3.5' fill='#fff'/></g>")
    # cejas (fruncidas al no ver)
    tilt = lerp(0, 14, squint) * (1 - rev)
    g.append(f"<path d='M494 {1254 - tilt * 0.3:.1f} L528 {1254 + tilt * 0.5:.1f}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<path d='M586 {1254 - tilt * 0.3:.1f} L552 {1254 + tilt * 0.5:.1f}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # nariz, bigote y boca
    g.append(f"<ellipse cx='540' cy='1303' rx='12' ry='10' fill='#e8a07a' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<path d='M540 1312 Q515 1306 500 1322 Q522 1330 540 1318 Q558 1330 580 1322 Q565 1306 540 1312 Z' fill='#7a4a2a' stroke='{INK}' stroke-width='4'/>")
    mo = lerp(-6, 12, rev)
    g.append(f"<path d='M522 1330 Q540 {1330 + mo:.1f} 558 1330' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def tranvia(t, rev, frost, squint, wipe_clear):
    s = []
    # techo y pértiga
    s.append(f"<line x1='560' y1='1040' x2='640' y2='925' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>")
    s.append(f"<line x1='560' y1='1040' x2='640' y2='925' stroke='#9aa3ad' stroke-width='6' stroke-linecap='round'/>")
    s.append(f"<circle cx='640' cy='925' r='10' fill='#3b3f4a' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<rect x='300' y='1030' width='480' height='60' rx='30' fill='#8c2f26' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M310 1040 Q540 1000 770 1040' fill='none' stroke='#f7fbff' stroke-width='18' stroke-linecap='round'/>")
    # carrocería
    s.append(f"<path d='M280 1100 Q280 1065 320 1065 L760 1065 Q800 1065 800 1100 L800 1735 L280 1735 Z' fill='#d94a3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<rect x='432' y='1075' width='216' height='44' rx='10' fill='#ffe9a8' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='280' y='1450' width='520' height='70' fill='#f3e2b8' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='280' y='1520' width='520' height='215' fill='#b93a2e' stroke='{INK}' stroke-width='7'/>")
    # cristal + conductor
    s.append(f"<rect x='{GX0}' y='{GY0}' width='{GX1 - GX0}' height='{GY1 - GY0}' rx='18' fill='url(#glass)'/>")
    s.append(f"<g clip-path='url(#gclip)'>{conductor(t, rev, squint)}</g>")
    s.append(f"<path d='M{GX0 + 30} {GY0 + 30} L{GX0 + 110} {GY0 + 30} L{GX0 + 40} {GY0 + 120} Z' fill='#fff' opacity='0.35'/>")
    # escarcha / nieve sobre el cristal (con huecos que limpia la mano o la escobilla)
    if frost > 0.01:
        blobs = "".join(f"<circle cx='{bx}' cy='{by}' r='{br}' fill='#ffffff'/>" for bx, by, br in FROST_BLOBS)
        s.append(f"<g opacity='{frost:.3f}' mask='url(#wipe)' clip-path='url(#gclip)'>"
                 f"<rect x='{GX0}' y='{GY0}' width='{GX1 - GX0}' height='{GY1 - GY0}' rx='18' fill='url(#frost)'/>{blobs}</g>")
    # marco
    s.append(f"<rect x='{GX0}' y='{GY0}' width='{GX1 - GX0}' height='{GY1 - GY0}' rx='18' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='{GX0 - 8}' y='{GY1 - 6}' width='{GX1 - GX0 + 16}' height='22' rx='10' fill='#f7fbff' stroke='{INK}' stroke-width='5' opacity='{1 - rev:.2f}'/>")
    # escobilla (aparece en la revelación)
    if t >= REVELACION - 0.15:
        sc = rebote(t, REVELACION - 0.15, 0.4)
        a = wiper_angle(t)
        s.append(f"<g transform='translate({PX},{PY}) scale({sc:.3f}) rotate({a:.1f})'>"
                 f"<rect x='-7' y='-270' width='14' height='270' rx='6' fill='#5b6270' stroke='{INK}' stroke-width='5'/>"
                 f"<rect x='-13' y='-262' width='26' height='200' rx='10' fill='#1f2228' stroke='{INK}' stroke-width='4'/>"
                 f"<circle r='20' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/></g>")
    # faroles
    hl = lerp(0.55, 1.0, rev) + 0.06 * math.sin(t * 9)
    s.append(f"<circle cx='540' cy='1620' r='{lerp(120, 230, rev):.0f}' fill='url(#beam)' opacity='{hl:.2f}'/>")
    s.append(f"<circle cx='540' cy='1620' r='52' fill='{mix('#ffe58a', '#fffbe0', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='528' cy='1606' r='14' fill='#fff' opacity='0.8'/>")
    for x in (345, 735):
        s.append(f"<circle cx='{x}' cy='1485' r='22' fill='#ffb347' stroke='{INK}' stroke-width='6'/>")
    # parachoques y ruedas
    s.append(f"<rect x='292' y='1735' width='496' height='34' rx='12' fill='#4a4f5c' stroke='{INK}' stroke-width='7'/>")
    for x in (360, 720):
        s.append(f"<ellipse cx='{x}' cy='1782' rx='46' ry='22' fill='#2b2e36' stroke='{INK}' stroke-width='6'/>")
    # nieve acumulada en el techo
    s.append(f"<path d='M318 1036 Q360 1010 420 1030 Q480 1005 540 1028 Q610 1002 660 1028 Q720 1008 764 1036 Z' fill='#f7fbff' stroke='{INK}' stroke-width='5'/>")
    return "".join(s)


def frame(t):
    rev = seg(t, REVELACION, 7.6)
    # la nieve tapa el cristal poco a poco
    frost = lerp(0.3, 0.8, seg(t, 0.8, 2.6)) + lerp(0, 0.17, seg(t, 4.5, 6.3))
    squint = seg(t, 4.4, 6.0)
    # máscara: blanco = hay nieve, negro = cristal limpio
    m = [f"<rect width='{W}' height='{H}' fill='white'/>"]
    wiping = seg(t, 2.4, 2.7) * (1 - seg(t, 4.4, 4.8))
    hx = 540 + 130 * math.sin((t - 2.4) * 6.5)
    hy = 1250 + 30 * math.cos((t - 2.4) * 13)
    if wiping > 0.01:
        m.append(f"<ellipse cx='{hx:.1f}' cy='{hy:.1f}' rx='{95 * wiping:.1f}' ry='{70 * wiping:.1f}' fill='black'/>")
    if t >= REVELACION:
        a1 = wiper_angle(t) if t < 7.45 else 84
        x0, y0 = pt(-90, R_SWEEP); x1, y1 = pt(a1, R_SWEEP)
        m.append(f"<path d='M{PX} {PY} L{x0:.1f} {y0:.1f} A{R_SWEEP} {R_SWEEP} 0 0 1 {x1:.1f} {y1:.1f} Z' fill='black'/>")
    if t >= 7.45:
        frost = frost * (1 - seg(t, 7.45, 7.9))
    defs = (
        f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#1b1f44', '#2a3a7a', rev)}'/>"
        f"<stop offset='0.6' stop-color='{mix('#3b3e78', '#5a6fb8', rev)}'/><stop offset='1' stop-color='{mix('#6a6aa8', '#a9b8e8', rev)}'/></linearGradient>"
        "<linearGradient id='glass' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#bfe4ff'/><stop offset='1' stop-color='#6a9cc8'/></linearGradient>"
        "<radialGradient id='frost' cx='0.5' cy='0.5' r='0.7'><stop offset='0' stop-color='#eef5ff'/><stop offset='1' stop-color='#ffffff'/></radialGradient>"
        "<radialGradient id='lamp'><stop offset='0' stop-color='#fff2b0' stop-opacity='0.9'/><stop offset='1' stop-color='#ffcf5a' stop-opacity='0'/></radialGradient>"
        "<radialGradient id='beam'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.95'/><stop offset='0.5' stop-color='#ffd76a' stop-opacity='0.45'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>"
        f"<clipPath id='gclip'><rect x='{GX0}' y='{GY0}' width='{GX1 - GX0}' height='{GY1 - GY0}' rx='18'/></clipPath>"
        f"<mask id='wipe' maskUnits='userSpaceOnUse' x='0' y='0' width='{W}' height='{H}'>{''.join(m)}</mask>"
    )
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         f"<defs>{defs}</defs>", f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # luna tranquila arriba a la derecha
    s.append(f"<circle cx='880' cy='520' r='70' fill='#fff6d6' opacity='0.9'/><circle cx='905' cy='505' r='62' fill='{mix('#2c3066', '#3e4f94', rev)}' opacity='0.9'/>")
    z = 1 + 0.16 * seg(t, REVELACION, 8.2)
    s.append(f"<g transform='translate(540,1300) scale({z:.4f}) translate(-540,-1300)'>")
    s.append(fondo(t, rev))
    # el tranvía se acerca (escala) y traquetea
    k = seg(t, 0, 2.6)
    sc = lerp(0.62, 1.0, k)
    shake = (5 * math.sin(t * 17) if t < 2.6 else 2 * math.sin(t * 9)) + 4 * squint * math.sin(t * 31) * (1 - rev)
    s.append(f"<g transform='translate({540 + shake:.1f},1790) scale({sc:.4f}) translate(-540,-1790)'>")
    s.append(f"<ellipse cx='540' cy='1795' rx='300' ry='30' fill='#000' opacity='0.2'/>")
    s.append(tranvia(t, rev, frost, squint, rev))
    # mano con manopla que frota el cristal
    if wiping > 0.01:
        mx, my = hx + 70, hy + 55
        ax = lerp(830, mx, wiping)
        s.append(f"<path d='M840 1300 Q{(ax + 840) / 2:.1f} {my + 40:.1f} {ax:.1f} {my:.1f}' fill='none' stroke='{INK}' stroke-width='46' stroke-linecap='round'/>")
        s.append(f"<path d='M840 1300 Q{(ax + 840) / 2:.1f} {my + 40:.1f} {ax:.1f} {my:.1f}' fill='none' stroke='#2c4a8a' stroke-width='32' stroke-linecap='round'/>")
        s.append(f"<g transform='translate({mx:.1f},{my:.1f}) scale({1.3 * wiping:.2f})'>"
                 f"<path d='M-34 10 Q-40 -40 -10 -44 Q0 -60 16 -46 Q40 -40 34 10 Q0 30 -34 10 Z' fill='#3fae4a' stroke='{INK}' stroke-width='6'/>"
                 f"<ellipse cx='-36' cy='-8' rx='12' ry='20' fill='#3fae4a' stroke='{INK}' stroke-width='5'/>"
                 f"<rect x='-30' y='8' width='60' height='20' rx='8' fill='#f7fbff' stroke='{INK}' stroke-width='5'/></g>")
    # destellos en el cristal limpio
    if rev > 0:
        for i, (sx, sy) in enumerate(((390, 1170), (700, 1200), (620, 1370), (420, 1360))):
            a = clamp(math.sin((t - 7.4) * 5 + i * 1.7)) * seg(t, 7.5, 7.9)
            if a > 0.02:
                r = 26 * a
                s.append(f"<path d='M{sx} {sy - r:.1f} L{sx + r * 0.25:.1f} {sy - r * 0.25:.1f} L{sx + r:.1f} {sy} L{sx + r * 0.25:.1f} {sy + r * 0.25:.1f} "
                         f"L{sx} {sy + r:.1f} L{sx - r * 0.25:.1f} {sy + r * 0.25:.1f} L{sx - r:.1f} {sy} L{sx - r * 0.25:.1f} {sy - r * 0.25:.1f} Z' fill='#fff' stroke='#bfe4ff' stroke-width='3'/>")
    # nieve barrida que sale volando
    if REVELACION < t < 8.6:
        q = seg(t, REVELACION, 8.6)
        for i in range(10):
            ang = math.radians(-160 + i * 14)
            d = 120 + 420 * q
            bx = 540 + d * math.cos(ang) * (1 if i % 2 else 1.1)
            by = 1300 + d * math.sin(ang) * 0.5 + 300 * q * q
            s.append(f"<circle cx='{bx:.1f}' cy='{by:.1f}' r='{lerp(16, 6, q):.1f}' fill='#fff' opacity='{0.9 * (1 - q):.2f}'/>")
    s.append("</g></g>")
    # copos cayendo (más espesos en la tensión, menos tras la revelación)
    dens = 0.6 + 0.4 * seg(t, 4.2, 6.0) - 0.35 * rev
    for i, (x, y, r, sp, ph) in enumerate(SNOW):
        if i / len(SNOW) > dens:
            continue
        yy = (y + t * sp * (1 + 0.6 * squint)) % (H + 40) - 20
        xx = x + 25 * math.sin(t * 1.3 + ph)
        s.append(f"<circle cx='{xx:.1f}' cy='{yy:.1f}' r='{r:.1f}' fill='#fff' opacity='0.85'/>")
    s.append("</svg>")
    return "".join(s)
