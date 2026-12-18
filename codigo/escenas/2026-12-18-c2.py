"""2026-12-18-c2 · Inventos: el chicle de globo es rosa porque era el único colorante que había.

En 1928 Walter Diemer, contable de la fábrica Fleer (Filadelfia), dio con la receta del chicle de
globo; lo tiñó de rosa porque era el único colorante que tenía a mano en la fábrica, y por eso casi
todos los chicles de globo son rosas.
Escena: cocina de una fábrica de caramelos antigua. Un trozo de chicle color crema (personaje
original) entra dando saltitos sobre el mostrador junto a su envoltorio, mira la estantería de
botes vacíos, el único bote (rosa) da un salto, se inclina encima y le echa gotas rosas: el chicle
se vuelve rosa y en la REVELACION hincha un globo rosa enorme: halo rosa, destellos y zoom.
Fuentes: CBS News «Almanac: The inventor of bubble gum» (2017); AP/Spotlight PA 12-11-2026;
Wikipedia «Walter Diemer» y «Dubble Bubble» (Smithsonian, jul. 1990).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.4    # el chicle hincha el globo rosa: golpe musical
MUSICA = 6

rng = np.random.default_rng(1928)
DUST = [(rng.uniform(0, W), rng.uniform(1000, 1900), rng.uniform(3, 6), rng.uniform(15, 40), rng.uniform(0, 6.28)) for _ in range(26)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(260, 520), rng.uniform(14, 26), rng.uniform(0, 0.4)) for _ in range(18)]
CONF = [(rng.uniform(80, 1000), rng.uniform(-200, 300), rng.choice(["#ff6fae", "#ffd23f", "#5ec8ff", "#ffffff", "#9b7bff"]),
         rng.uniform(0, 360), rng.uniform(140, 260)) for _ in range(30)]

CREAM, CREAM_D = "#f1e2c2", "#d9c39a"
PINK, PINK_D, PINK_L = "#ff6fae", "#e04b8e", "#ffc2dc"
COUNTER_Y = 1580   # superficie del mostrador donde se apoyan las cosas


def fondo(t, glow):
    s = []
    # pared con papel pintado de rayas suaves
    top = mix("#bfe3dc", "#ffd9ea", glow); bot = mix("#e7f4ee", "#fff0f6", glow)
    s.append(f"<rect width='{W}' height='{H}' fill='url(#wall)'/>")
    for x in range(0, W + 1, 120):
        s.append(f"<rect x='{x}' y='0' width='50' height='1200' fill='#ffffff' opacity='0.18'/>")
    # cenefa
    s.append(f"<rect x='-10' y='1190' width='{W + 20}' height='36' fill='{mix('#3f9c8c', '#e05a9a', glow)}' stroke='{INK}' stroke-width='{LW}'/>")
    # azulejos bajo la cenefa
    s.append(f"<rect x='-10' y='1226' width='{W + 20}' height='340' fill='#fbf6ec' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(0, W + 1, 90):
        s.append(f"<line x1='{x}' y1='1226' x2='{x}' y2='1566' stroke='#d8cfbd' stroke-width='4'/>")
    for y in (1311, 1396, 1481):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#d8cfbd' stroke-width='4'/>")
    # estantería con botes de colorante VACÍOS (a la derecha)
    s.append(f"<rect x='620' y='1130' width='450' height='30' rx='6' fill='#b9773f' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M660 1160 L660 1200 L705 1160 Z' fill='#8f5528' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<path d='M1035 1160 L1035 1200 L990 1160 Z' fill='#8f5528' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for i, bx in enumerate((690, 800, 910, 1010)):
        h = 96 + 16 * (i % 2)
        y0 = 1130 - h
        s.append(f"<rect x='{bx - 40}' y='{y0}' width='80' height='{h}' rx='12' fill='#e9f6ff' opacity='0.85' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<rect x='{bx - 20}' y='{y0 - 20}' width='40' height='20' rx='5' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
        gl = 0.5 + 0.5 * math.sin(t * 2 + i)
        s.append(f"<rect x='{bx - 28}' y='{y0 + 12}' width='10' height='{h - 26}' rx='4' fill='#ffffff' opacity='{0.4 + 0.4 * gl:.2f}'/>")
    # mostrador de madera
    s.append(f"<path d='M-10 1560 L{W + 10} 1560 L{W + 10} 1650 L-10 1650 Z' fill='#e0a066' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-10' y='1650' width='{W + 20}' height='300' fill='#b56f3a' stroke='{INK}' stroke-width='{LW}'/>")
    for px in (40, 400, 760):
        s.append(f"<rect x='{px}' y='1690' width='300' height='210' rx='18' fill='#a5622f' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<circle cx='{px + 150}' cy='1725' r='12' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    for x in range(60, W, 170):
        s.append(f"<path d='M{x} 1580 q40 10 90 0' fill='none' stroke='#c88550' stroke-width='5' stroke-linecap='round'/>")
    return "".join(s)


def envoltorio():
    """Envoltorio de caramelo abierto (extremos retorcidos) bajo el chicle."""
    y = COUNTER_Y + 4
    return (f"<path d='M250 {y - 12} L710 {y - 12} L750 {y + 6} L710 {y + 22} L250 {y + 22} L210 {y + 6} Z' "
            f"fill='#ffe36e' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M210 {y + 6} L170 {y - 14} L178 {y + 6} L166 {y + 28} Z' fill='#ffe36e' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M750 {y + 6} L790 {y - 14} L782 {y + 6} L794 {y + 28} Z' fill='#ffe36e' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<line x1='280' y1='{y + 5}' x2='680' y2='{y + 5}' stroke='#ff8a3d' stroke-width='6' stroke-dasharray='18 14'/>")


def chicle(t, pink, blow):
    """Trozo de chicle (personaje original). Base apoyada en (cx, COUNTER_Y)."""
    # entrada a saltitos desde la derecha (0-1,5 s)
    k = seg(t, 0, 1.5)
    cx = lerp(1300, 480, k)
    hop = abs(math.sin(k * math.pi * 3)) * 110 * (1 - k) if t < 1.5 else 0
    # masticado (squash & stretch) constante
    sq = 1 + 0.05 * math.sin(t * 7.5) if t > 1.5 else 1 + 0.10 * math.sin(k * math.pi * 6)
    # pequeño saltito de alegría cuando le cae el color
    joy = 40 * math.sin(math.pi * seg(t, 6.6, 7.2)) if 6.6 < t < 7.2 else 0
    by = COUNTER_Y - hop - joy
    body = mix(CREAM, PINK, pink); dark = mix(CREAM_D, PINK_D, pink); light = mix("#fff6e2", PINK_L, pink)
    w, h = 420 / sq ** 0.5, 310 * sq
    g = [f"<ellipse cx='{cx:.1f}' cy='{COUNTER_Y + 6}' rx='{225 - hop * 0.3:.1f}' ry='20' fill='#000' opacity='0.22'/>"]
    g.append(f"<g transform='translate({cx:.1f},{by:.1f})'>")
    # cuerpo blandito: rectángulo muy redondeado con un pliegue
    g.append(f"<rect x='{-w / 2:.1f}' y='{-h:.1f}' width='{w:.1f}' height='{h:.1f}' rx='120' fill='{body}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M{-w / 2 + 30:.1f} {-h * 0.28:.1f} Q0 {-h * 0.18:.1f} {w / 2 - 30:.1f} {-h * 0.3:.1f}' fill='none' stroke='{dark}' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='{-w / 2 + 90:.1f}' cy='{-h + 66:.1f}' rx='50' ry='24' fill='{light}' opacity='0.9'/>")
    # mofletes
    g.append(f"<ellipse cx='-150' cy='{-h * 0.42:.1f}' rx='32' ry='18' fill='#ff8fb0' opacity='{0.55 - 0.3 * pink:.2f}'/>")
    # ojos (miran a la estantería entre 2,6 y 4,4 s, luego al bote)
    look_x = 14 * seg(t, 2.6, 3.0) - 14 * seg(t, 4.3, 4.7) - 10 * seg(t, 4.3, 4.7)
    look_y = -12 * seg(t, 2.6, 3.0) + 12 * seg(t, 4.3, 4.7) - 14 * seg(t, 4.8, 5.3)
    blink = 0.12 if (t % 2.7) < 0.12 or 6.95 < t < 7.08 else 1.0
    happy = seg(t, 7.0, 7.3)
    for ex in (-80, 40):
        ey = -h * 0.62
        g.append(f"<ellipse cx='{ex}' cy='{ey:.1f}' rx='40' ry='{46 * blink:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + look_x:.1f}' cy='{ey + look_y:.1f}' r='21' fill='{INK}'/>"
                     f"<circle cx='{ex + look_x - 7:.1f}' cy='{ey + look_y - 8:.1f}' r='7.5' fill='#fff'/>")
        # cejas
        g.append(f"<path d='M{ex - 30} {ey - 62 - 8 * happy:.1f} Q{ex} {ey - 76 - 10 * happy:.1f} {ex + 30} {ey - 62 - 8 * happy:.1f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # boca (a la derecha, de donde sale el globo)
    mx, my = 95, -h * 0.34
    if blow < 0.02:
        open_ = 6 + 6 * max(0, math.sin(t * 7.5))
        g.append(f"<ellipse cx='{mx}' cy='{my:.1f}' rx='26' ry='{open_ * 1.4:.1f}' fill='#7a2a3a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<circle cx='{mx}' cy='{my:.1f}' r='20' fill='{dark}' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g), (cx + mx, by + my)


def bote(t):
    """El único bote de colorante (rosa). Salta, vuela encima del chicle y se inclina para echar gotas."""
    wob = 6 * math.sin(t * 9) * seg(t, 4.2, 4.5) * (1 - seg(t, 4.7, 4.8))
    k = seg(t, 4.75, 5.55)
    back = seg(t, 6.9, 7.4)
    bx = lerp(150, 172, k); by = lerp(COUNTER_Y, 1045, k) - 80 * math.sin(math.pi * k)
    bx = lerp(bx, 150, back); by = lerp(by, COUNTER_Y, back)
    rot = wob + lerp(0, 118, seg(t, 5.3, 5.8)) * (1 - back)
    level = 1 - 0.55 * seg(t, 5.8, 7.0)
    g = []
    if k < 0.05 or back > 0.95:
        g.append(f"<ellipse cx='{bx:.1f}' cy='{COUNTER_Y + 6}' rx='105' ry='14' fill='#000' opacity='0.2'/>")
    g.append(f"<g transform='translate({bx:.1f},{by:.1f}) rotate({rot:.1f}) scale(1.35)'>")
    # cuerpo del bote (vidrio) con líquido rosa
    g.append("<clipPath id='bc'><rect x='-70' y='-210' width='140' height='210' rx='30'/></clipPath>")
    g.append(f"<rect x='-70' y='-210' width='140' height='210' rx='30' fill='#eaf7ff' stroke='none'/>")
    ly = -210 * level + 4
    g.append(f"<g clip-path='url(#bc)'><rect x='-80' y='{ly + 4 * math.sin(t * 6):.1f}' width='160' height='240' fill='{PINK}'/>"
             f"<ellipse cx='0' cy='{ly + 4 * math.sin(t * 6):.1f}' rx='80' ry='10' fill='{PINK_L}'/></g>")
    g.append(f"<rect x='-70' y='-210' width='140' height='210' rx='30' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    # cuello y tapón de corcho (fuera al echar)
    g.append(f"<rect x='-30' y='-250' width='60' height='44' rx='10' fill='#eaf7ff' stroke='{INK}' stroke-width='7'/>")
    cork = seg(t, 5.15, 5.35)
    g.append(f"<rect x='-24' y='{-286 - 120 * cork:.1f}' width='48' height='40' rx='8' fill='#c98a4e' stroke='{INK}' stroke-width='6' opacity='{1 - cork:.2f}'/>")
    # etiqueta en blanco con una gota rosa dibujada (sin texto)
    g.append(f"<rect x='-50' y='-150' width='100' height='80' rx='12' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M0 -138 C14 -118 22 -106 22 -96 A22 22 0 0 1 -22 -96 C-22 -106 -14 -118 0 -138 Z' fill='{PINK}' stroke='{INK}' stroke-width='5'/>")
    g.append("<rect x='-52' y='-196' width='14' height='120' rx='7' fill='#ffffff' opacity='0.6'/>")
    g.append("</g>")
    # punto del cuello en coordenadas del mundo (para las gotas)
    a = math.radians(rot)
    nx = bx + (0 * math.cos(a) - (-338) * math.sin(a)); ny = by + (0 * math.sin(a) + (-338) * math.cos(a))
    return "".join(g), (nx, ny)


def frame(t):
    glow = seg(t, 7.3, 7.65)
    pink = seg(t, 6.0, 7.2)
    blow = seg(t, 7.35, 7.85)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'>"
            f"<stop offset='0' stop-color='{mix('#9fd6cc', '#ffc7df', glow)}'/><stop offset='1' stop-color='{mix('#e3f4ee', '#fff0f6', glow)}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.95 * glow:.3f}'/>"
            f"<stop offset='0.35' stop-color='#ffb3d6' stop-opacity='{0.8 * glow:.3f}'/><stop offset='1' stop-color='#ff6fae' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='bub' cx='0.38' cy='0.35' r='0.7'><stop offset='0' stop-color='#ffd6e8'/><stop offset='0.55' stop-color='{PINK}'/>"
            f"<stop offset='1' stop-color='{PINK_D}'/></radialGradient>")
    z = 1 + 0.10 * seg(t, 7.35, 9.6)
    s = [fondo(t, glow)]
    # halo rosa de la revelación
    if glow > 0:
        s.append(f"<circle cx='760' cy='1440' r='{lerp(200, 760, glow):.0f}' fill='url(#halo)'/>")
        for i in range(14):
            a = i * math.pi / 7 + t * 0.4
            r1, r2 = 250, lerp(300, 720, glow)
            s.append(f"<path d='M{760 + r1 * math.cos(a - 0.05):.0f} {1440 + r1 * math.sin(a - 0.05):.0f} L{760 + r2 * math.cos(a - 0.09):.0f} {1440 + r2 * math.sin(a - 0.09):.0f} "
                     f"L{760 + r2 * math.cos(a + 0.09):.0f} {1440 + r2 * math.sin(a + 0.09):.0f} Z' fill='#ffffff' opacity='{0.28 * glow:.2f}'/>")
    s.append(envoltorio())
    cuerpo, boca = chicle(t, pink, blow)
    s.append(cuerpo)
    b_svg, neck = bote(t)
    # gotas rosas que caen del cuello del bote al chicle
    if 5.7 < t < 7.1:
        for i in range(7):
            ph = ((t - 5.7) * 1.6 + i / 7) % 1
            if t - 5.7 < i / 7 / 1.6:
                continue
            gx = neck[0] + 6 * math.sin(i * 2.1)
            gy = lerp(neck[1] + 20, 1300, ph ** 1.6)
            s.append(f"<path d='M{gx:.1f} {gy - 26:.1f} C{gx + 10:.1f} {gy - 10:.1f} {gx + 14:.1f} {gy - 2:.1f} {gx + 14:.1f} {gy + 4:.1f} "
                     f"A14 14 0 0 1 {gx - 14:.1f} {gy + 4:.1f} C{gx - 14:.1f} {gy - 2:.1f} {gx - 10:.1f} {gy - 10:.1f} {gx:.1f} {gy - 26:.1f} Z' "
                     f"fill='{PINK}' stroke='{INK}' stroke-width='4'/>")
    s.append(b_svg)
    # el globo rosa
    if blow > 0:
        r = 235 * blow + 6 * math.sin(t * 5) * blow
        bcx, bcy = boca[0] + r * 0.82, boca[1] - r * 0.05
        s.append(f"<circle cx='{bcx:.1f}' cy='{bcy:.1f}' r='{r:.1f}' fill='url(#bub)' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<ellipse cx='{bcx - r * 0.38:.1f}' cy='{bcy - r * 0.42:.1f}' rx='{r * 0.2:.1f}' ry='{r * 0.11:.1f}' fill='#ffffff' opacity='0.85' transform='rotate(-30 {bcx - r * 0.38:.1f} {bcy - r * 0.42:.1f})'/>")
        s.append(f"<circle cx='{bcx - r * 0.12:.1f}' cy='{bcy - r * 0.6:.1f}' r='{r * 0.05:.1f}' fill='#ffffff' opacity='0.8'/>")
    # destellos y confeti en la revelación
    if t > REVELACION:
        dt = t - REVELACION
        for a, rr, sz, dl in SPARK:
            k = clamp((dt - dl) / 1.2)
            if k <= 0:
                continue
            px = 760 + math.cos(a) * rr * ease(k); py = 1440 + math.sin(a) * rr * 0.8 * ease(k)
            if py < 1020:
                continue
            sc = sz * (1 - 0.5 * k) * (0.8 + 0.2 * math.sin(t * 9 + a))
            s.append(f"<path d='M{px:.0f} {py - sc:.0f} L{px + sc * 0.3:.0f} {py - sc * 0.3:.0f} L{px + sc:.0f} {py:.0f} L{px + sc * 0.3:.0f} {py + sc * 0.3:.0f} "
                     f"L{px:.0f} {py + sc:.0f} L{px - sc * 0.3:.0f} {py + sc * 0.3:.0f} L{px - sc:.0f} {py:.0f} L{px - sc * 0.3:.0f} {py - sc * 0.3:.0f} Z' fill='#fff7c2' stroke='{INK}' stroke-width='3'/>")
        for cx0, cy0, col, rot, sp in CONF:
            yy = 1040 + cy0 + dt * sp
            if yy > 1900:
                continue
            xx = cx0 + 30 * math.sin(dt * 3 + rot)
            s.append(f"<rect x='{xx - 9:.0f}' y='{yy - 5:.0f}' width='18' height='10' rx='3' fill='{col}' stroke='{INK}' stroke-width='3' "
                     f"transform='rotate({rot + dt * 200:.0f} {xx:.0f} {yy:.0f})'/>")
    # motas de azúcar flotando
    for px, py, pr, sp, ph in DUST:
        yy = (py - t * sp) % 900 + 1000
        s.append(f"<circle cx='{px + 18 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#ffffff' opacity='0.5'/>")
    cuerpo_total = "".join(s)
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>"
            f"{zoom(680, 1450, z, cuerpo_total)}</svg>")
