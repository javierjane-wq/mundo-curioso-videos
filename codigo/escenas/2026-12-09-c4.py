"""Fulguritas: cuando un rayo cae en la arena, la funde y deja dentro un tubo hueco de vidrio.

Vista en corte de una duna de noche con tormenta. Una lagartija del desierto (personaje original)
entra por la derecha; cae un rayo en lo alto de la duna; bajo la arena crece una raíz de arena
fundida al rojo que se enfría y, en la REVELACION, se ve como un tubo de vidrio brillante.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso, zoom

DUR = 10.0
REVELACION = 7.0    # el tubo se ilumina como vidrio: golpe musical
MUSICA = 5

rng = np.random.default_rng(12)
STARS = [(rng.uniform(0, W), rng.uniform(0, 820), rng.uniform(2, 4.5), rng.uniform(0, 6.28)) for _ in range(45)]
GRAINS = [(rng.uniform(0, W), rng.uniform(1020, 1150), rng.uniform(2.5, 5), rng.uniform(60, 160)) for _ in range(34)]
PEBBLES = [(rng.uniform(40, 1040), rng.uniform(1230, 1880), rng.uniform(8, 18)) for _ in range(40)]
PEBBLES = [p for p in PEBBLES if abs(p[0] - 540) > 190]
SPARKS = [(rng.uniform(-1, 1), rng.uniform(0.6, 1.0), rng.uniform(0, 1)) for _ in range(16)]
GLINTS = [(rng.uniform(380, 700), rng.uniform(1200, 1780), rng.uniform(0, 6.28)) for _ in range(14)]

STRIKE = 1.0        # instante del rayo
SX, SY = 540, 1160  # punto de impacto (cima de la duna)

TRUNK = "M540 1160 C 522 1250, 566 1320, 542 1420 S 512 1560, 546 1650 S 562 1740, 540 1800"
BRANCHES = [
    "M536 1275 C 490 1300, 452 1330, 398 1350",
    "M548 1380 C 600 1395, 640 1430, 694 1440",
    "M530 1520 C 478 1556, 448 1598, 426 1664",
    "M553 1610 C 606 1640, 640 1684, 662 1742",
    "M420 1345 C 400 1370, 392 1395, 380 1420",
    "M686 1440 C 706 1470, 712 1500, 718 1530",
]


def surface_y(x):
    """Altura aproximada de la superficie de la duna en x (para colocar a la lagartija)."""
    return 1160 + 26 * math.sin((x - 540) / 260) ** 2 - 4


def tubo(t):
    grow = seg(t, STRIKE + 0.25, 4.6)
    if grow <= 0:
        return ""
    hot = 1 - seg(t, 4.6, 6.6)              # 1 = al rojo; 0 = frío y apagado
    glass = seg(t, REVELACION, REVELACION + 0.7)
    col_hot = mix("#ff5a1f", "#ffd23f", 0.5 + 0.5 * pulso(t, 0.35))
    col = mix(mix("#6b3a2a", col_hot, hot), "#9fe3ff", glass)
    inner = mix(mix("#3a1e16", "#fff1a8", hot), "#e9fbff", glass)
    hole = mix(mix("#2a1410", "#ff9a3c", hot), "#3a7fb8", glass)
    clip_h = lerp(0, 680, grow)
    g = [f"<clipPath id='grow'><rect x='0' y='{SY - 20}' width='{W}' height='{clip_h:.1f}'/></clipPath>",
         "<g clip-path='url(#grow)'>"]
    paths = [TRUNK] + BRANCHES
    widths = [58] + [36] * 4 + [26] * 2
    # halo
    halo_a = 0.55 * hot + 0.6 * glass
    if halo_a > 0.02:
        hc = mix("#ff7a1a", "#7fdcff", glass)
        for p, w in zip(paths, widths):
            g.append(f"<path d='{p}' fill='none' stroke='{hc}' stroke-width='{w + 70}' stroke-linecap='round' opacity='{0.35 * halo_a:.2f}'/>")
    for p, w in zip(paths, widths):
        g.append(f"<path d='{p}' fill='none' stroke='{INK}' stroke-width='{w + 18}' stroke-linecap='round' stroke-linejoin='round'/>")
    for p, w in zip(paths, widths):
        g.append(f"<path d='{p}' fill='none' stroke='{col}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>")
    # brillo (lado izquierdo) y hueco central
    for p, w in zip(paths, widths):
        g.append(f"<path d='{p}' fill='none' stroke='{inner}' stroke-width='{w * 0.28:.0f}' stroke-linecap='round' opacity='0.75' transform='translate({-w * 0.22:.1f},0)'/>")
    g.append(f"<path d='{TRUNK}' fill='none' stroke='{hole}' stroke-width='16' stroke-linecap='round' stroke-dasharray='60 30' opacity='{0.4 + 0.6 * glass:.2f}'/>")
    g.append("</g>")
    # chispitas de vidrio en la revelación
    if glass > 0:
        for gx, gy, ph in GLINTS:
            if gy > SY - 20 + clip_h:
                continue
            a = glass * (0.5 + 0.5 * math.sin(t * 7 + ph))
            r = 10 + 8 * a
            g.append(f"<g transform='translate({gx:.0f},{gy:.0f})' opacity='{a:.2f}'>"
                     f"<path d='M0 {-r:.0f} L{r*0.25:.1f} 0 L0 {r:.0f} L{-r*0.25:.1f} 0 Z' fill='#fff'/>"
                     f"<path d='M{-r:.0f} 0 L0 {r*0.25:.1f} L{r:.0f} 0 L0 {-r*0.25:.1f} Z' fill='#fff'/></g>")
    return "".join(g)


def lagartija(t):
    """Lagartija del desierto original: cuerpo arena con manchas, cola en espiral, ojos grandes."""
    x = lerp(1180, 835, seg(t, 0, 1.6))
    walking = t < 1.7
    y = surface_y(x)
    # salto del susto con el rayo
    jump = 70 * math.sin(math.pi * clamp((t - STRIKE - 0.05) / 0.45)) if t > STRIKE + 0.05 else 0
    bob = 5 * abs(math.sin(t * 14)) if walking else 2 * math.sin(t * 2.5)
    leg = 18 * math.sin(t * 14) if walking else 0
    look = lerp(0, 1, seg(t, 2.2, 2.9))     # gira la cabeza hacia el tubo
    tail = 6 * math.sin(t * 3)
    blink = 0.12 if (t % 2.7) < 0.13 else 1.0
    wide = 1 + 0.25 * seg(t, REVELACION, REVELACION + 0.4)
    g = [f"<g transform='translate({x:.1f},{y - 40 - jump - bob:.1f})'>"]
    g.append(f"<ellipse cx='10' cy='{44 + jump + bob:.0f}' rx='120' ry='14' fill='#000' opacity='0.25'/>")
    # cola enroscada
    g.append(f"<path d='M70 6 C 150 0, 190 -40, 170 -80 C 150 -112, 112 -96, 120 -70 C 126 -52, 150 -56, 150 -72' "
             f"fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round' transform='rotate({tail:.1f} 70 6)'/>")
    g.append(f"<path d='M70 6 C 150 0, 190 -40, 170 -80 C 150 -112, 112 -96, 120 -70 C 126 -52, 150 -56, 150 -72' "
             f"fill='none' stroke='#e0a24e' stroke-width='16' stroke-linecap='round' transform='rotate({tail:.1f} 70 6)'/>")
    # patas
    for lx, ph in ((-40, 1), (45, -1)):
        a = leg * ph
        g.append(f"<path d='M{lx} 8 l{-12 + a * 0.6:.1f} 32 l-16 4' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round' stroke-linejoin='round'/>")
        g.append(f"<path d='M{lx} 8 l{-12 + a * 0.6:.1f} 32 l-16 4' fill='none' stroke='#d8913f' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<ellipse cx='0' cy='0' rx='88' ry='34' fill='#f0b45c' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-70 12 Q 0 38 70 12' fill='#fbe2a8' stroke='none'/>")
    for sx_, sy_ in ((-30, -14), (10, -18), (45, -8), (-5, 2)):
        g.append(f"<circle cx='{sx_}' cy='{sy_}' r='8' fill='#c9772f'/>")
    # cabeza (mira a la izquierda, hacia el tubo)
    hr = lerp(0, -14, look)
    g.append(f"<g transform='translate(-92,-20) rotate({hr:.1f})'>")
    g.append(f"<ellipse cx='-14' cy='0' rx='58' ry='40' fill='#f0b45c' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-62 14 Q -40 24 -18 18' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<circle cx='-62' cy='-4' r='3.5' fill='{INK}'/>")
    ey = lerp(0, 8, look)
    g.append(f"<circle cx='-10' cy='-22' r='{24 * wide:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<g transform='translate({-16:.1f},{-22 + ey * 0.6:.1f}) scale(1,{blink})'>"
             f"<circle r='{12 * wide:.1f}' fill='#1e1a2e'/><circle cx='-4' cy='-5' r='4.5' fill='#fff'/></g>")
    g.append("</g></g>")
    return "".join(g)


def rayo(t):
    k = clamp((t - STRIKE) / 0.5)
    if t < STRIKE - 0.08 or k >= 1:
        return ""
    a = 1 if t < STRIKE + 0.18 else 1 - (t - STRIKE - 0.18) / 0.32
    d = (f"M580 840 L470 980 L540 990 L440 1090 L515 1098 L{SX} {SY} L585 1080 L520 1072 L620 975 L555 965 L680 840 Z")
    return (f"<g opacity='{clamp(a):.2f}'>"
            f"<path d='{d}' fill='#fff7c2' stroke='#ffe14d' stroke-width='40' stroke-linejoin='round' opacity='0.45'/>"
            f"<path d='{d}' fill='#fffbe0' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")


def nube(cx, cy, sc, col, light):
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({sc})'>"
            f"<path d='M-150 40 Q-160 -10 -100 -20 Q-90 -80 -20 -70 Q20 -120 90 -80 Q160 -90 160 -20 Q210 0 180 40 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-130 34 L170 34' stroke='{light}' stroke-width='10' stroke-linecap='round' opacity='0.6'/></g>")


def frame(t):
    flash = clamp(1 - abs(t - STRIKE - 0.08) / 0.3)
    glass = seg(t, REVELACION, REVELACION + 0.7)
    hot = seg(t, STRIKE + 0.2, 1.8) * (1 - seg(t, 4.6, 6.6))
    top = mix("#121433", "#2a3a6e", flash * 0.8)
    mid = mix("#2b2a55", "#5a6aa8", flash * 0.8)
    low = mix("#5b4a6e", "#9a8fc0", flash * 0.8)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='heat'><stop offset='0' stop-color='#ffb347' stop-opacity='0.75'/>"
            f"<stop offset='1' stop-color='#ff5a1f' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='cyan'><stop offset='0' stop-color='#e9fbff' stop-opacity='0.85'/>"
            f"<stop offset='0.4' stop-color='#7fdcff' stop-opacity='0.5'/><stop offset='1' stop-color='#2a6fd6' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # estrellas que asoman entre las nubes
    for x, y, r, ph in STARS:
        a = 0.35 + 0.35 * math.sin(t * 2.2 + ph)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # nubes de tormenta (bajas, tras la duna)
    cl = mix("#3c3f66", "#8d93c9", flash)
    lt = mix("#5a5f90", "#fff6c8", max(flash, 0.5 + 0.5 * pulso(t, 2.9) if t < 0.6 else flash))
    for i, (cx, cy, sc) in enumerate([(160, 900, 1.25), (560, 860, 1.5), (960, 910, 1.2), (330, 980, 0.9), (800, 990, 0.95)]):
        dx = 18 * math.sin(t * 0.6 + i)
        s.append(nube(cx + dx + t * (6 + 2 * i), cy, sc, cl, lt))
    world = []
    # dunas del fondo
    world.append(f"<path d='M0 1090 Q 180 1020 380 1080 T 760 1060 T 1080 1070 L1080 1250 L0 1250 Z' fill='#8a5a52' stroke='{INK}' stroke-width='{LW}'/>")
    # corte de la duna (capas de arena)
    dark = 0.35 * glass
    layers = [("#e8b56a", 1160), ("#d99f55", 1330), ("#e3ab60", 1480), ("#c98c48", 1630), ("#b87a3c", 1780)]
    surf = f"M0 1180 Q 270 1120 {SX} {SY} T 1080 1175 L1080 1920 L0 1920 Z"
    world.append(f"<path d='{surf}' fill='{mix(layers[0][0], '#4a3a4a', dark)}' stroke='{INK}' stroke-width='{LW}'/>")
    for col, y in layers[1:]:
        world.append(f"<path d='M0 {y} Q 180 {y - 30} 360 {y} T 720 {y} T 1080 {y} L1080 1920 L0 1920 Z' "
                     f"fill='{mix(col, '#3a2e44', dark)}' stroke='{mix('#a8743a', '#2a2238', dark)}' stroke-width='6'/>")
    for px, py, pr in PEBBLES:
        world.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{pr:.0f}' ry='{pr * 0.7:.0f}' fill='{mix('#9c6a3a', '#2e2438', dark)}' stroke='{INK}' stroke-width='5'/>")
    # cactus a la izquierda
    world.append(f"<g transform='translate(170,1150) rotate({2 * math.sin(t * 1.3):.1f})'>"
                 f"<path d='M-22 10 L-22 -150 Q0 -180 22 -150 L22 10 Z' fill='#4f9a52' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M-22 -60 L-60 -60 L-60 -110 Q-48 -128 -36 -110 L-36 -78 L-22 -78' fill='#4f9a52' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M22 -90 L58 -90 L58 -140 Q46 -158 34 -140 L34 -106 L22 -106' fill='#4f9a52' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M0 -160 L0 0' stroke='#3c7a40' stroke-width='5'/></g>")
    # calor bajo la arena
    if hot > 0.02:
        world.append(f"<ellipse cx='{SX}' cy='1480' rx='{260 * hot:.0f}' ry='{420 * hot:.0f}' fill='url(#heat)' opacity='{hot * (0.8 + 0.2 * pulso(t, 0.4)):.2f}'/>")
    if glass > 0:
        world.append(f"<ellipse cx='{SX}' cy='1480' rx='{lerp(150, 420, glass):.0f}' ry='{lerp(300, 560, glass):.0f}' fill='url(#cyan)'/>")
        # rayos de luz
        for i in range(10):
            ang = i * 36 + t * 20
            world.append(f"<path d='M{SX} 1480 L{SX + 560 * math.cos(math.radians(ang - 5)):.0f} {1480 + 560 * math.sin(math.radians(ang - 5)):.0f} "
                         f"L{SX + 560 * math.cos(math.radians(ang + 5)):.0f} {1480 + 560 * math.sin(math.radians(ang + 5)):.0f} Z' fill='#bff0ff' opacity='{0.16 * glass:.2f}'/>")
    world.append(tubo(t))
    # mancha de impacto y chispas en la superficie
    if t > STRIKE:
        burn = seg(t, STRIKE, STRIKE + 0.3)
        world.append(f"<ellipse cx='{SX}' cy='{SY + 2}' rx='{70 * burn:.0f}' ry='{16 * burn:.0f}' fill='{mix('#ffd23f', '#5a3a30', seg(t, 2, 5))}' stroke='{INK}' stroke-width='5'/>")
        ks = clamp((t - STRIKE) / 1.4)
        if ks < 1:
            for dx, sp, ph in SPARKS:
                px = SX + dx * 260 * ks
                py = SY - sp * 340 * ks + 420 * ks * ks
                world.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{7 * (1 - ks) + 2:.1f}' fill='#ffe14d' stroke='{INK}' stroke-width='3'/>")
        # humito que sube
        sm = seg(t, STRIKE + 0.2, 2.2) * (1 - seg(t, 5, 6.5))
        for i in range(3):
            yy = SY - 30 - ((t * 60 + i * 70) % 210)
            world.append(f"<circle cx='{SX + 18 * math.sin(t * 2 + i):.0f}' cy='{yy:.0f}' r='{18 + i * 6}' fill='#c9c3d9' opacity='{0.45 * sm:.2f}'/>")
    world.append(lagartija(t))
    # arena que vuela con el viento
    for gx, gy, gr, sp in GRAINS:
        xx = (gx + t * sp) % (W + 40) - 20
        world.append(f"<circle cx='{xx:.0f}' cy='{gy + 8 * math.sin(t * 2 + gx):.0f}' r='{gr:.1f}' fill='#f3cf8e' opacity='0.6'/>")
    z = 1 + 0.22 * seg(t, REVELACION, 8.1)
    body = "".join(world)
    # temblor con el impacto
    sh = 10 * clamp(1 - (t - STRIKE) / 0.5) if t >= STRIKE else 0
    body = f"<g transform='translate({sh * math.sin(t * 90):.1f},{sh * math.cos(t * 77):.1f})'>{body}</g>"
    s.append(zoom(SX, 1500, z, body))
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fffbe8' opacity='{0.4 * flash:.2f}'/>")
    s.append(rayo(t))
    rf = clamp(1 - abs(t - REVELACION - 0.05) / 0.25)
    if rf > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#e9fbff' opacity='{0.4 * rf:.2f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
