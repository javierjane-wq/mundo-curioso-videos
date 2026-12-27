"""Los cuervos de la Torre de Londres: la leyenda dice que si se van, caerá el reino;
por eso siempre se guardan al menos seis.

0-2,5   Un cuervo grande entra a saltitos por el césped, delante de la torre.
2,5-5   Picotea, ladea la cabeza; nubes, banderín y hierba en movimiento.
5-7,4   Tormenta: el cielo se oscurece, llueve, la torre tiembla y el cuervo abre las alas para irse.
7,4     REVELACIÓN: sale un sol dorado, el cuervo aterriza y aparecen otros 5 cuervos (6 en total), zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.4
MUSICA = 7

rng = np.random.default_rng(27)
CLOUDS = [(150, 260, 1.3), (760, 420, 1.0), (420, 640, 0.85), (980, 820, 0.7)]
RAIN = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(26, 46)) for _ in range(90)]
TUFTS = [(rng.uniform(20, 1060), rng.uniform(1640, 1910), rng.uniform(0, 6.28)) for _ in range(26)]
# cuervos que aparecen en la revelación: (x, y_pies, escala, segundo, mira_a_la_derecha)
CREW = [(120, 1452, 0.46, 7.45, True), (290, 1452, 0.46, 7.57, True), (890, 1452, 0.46, 7.69, False),
        (415, 1068, 0.34, 7.79, True), (675, 1068, 0.34, 7.87, False)]


def blink(t, fase):
    return 0.12 if ((t + fase) % 2.9) < 0.13 else 1.0


def raven(t, x, y, s, derecha, alas=0.0, cabeza=0.0, parp=1.0, fase=0.0):
    """Cuervo grande original: pico grueso, plumas de la garganta erizadas, cola en cuña."""
    fl = 1 if derecha else -1
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * fl:.3f},{s:.3f})'>"]
    g.append("<ellipse cx='-10' cy='6' rx='150' ry='18' fill='#000' opacity='0.22'/>")
    body, dark, sheen = "#1b2030", "#11141f", "#4a5c94"
    # ala de atrás (solo abierta)
    if alas > 0.02:
        a2 = alas * 115
        g.append(f"<g transform='translate(10,-175) rotate({a2:.1f})'>"
                 f"<path d='M0 0 C-60 -20 -170 -10 -250 30 L-230 45 L-255 62 L-225 72 L-245 92 L-200 95 C-140 80 -60 50 0 30 Z' "
                 f"fill='{dark}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    # patas
    for lx in (-22, 22):
        g.append(f"<path d='M{lx} -70 L{lx - 4} 0 M{lx - 4} 0 L{lx + 22} 4 M{lx - 4} 0 L{lx - 26} 6 M{lx - 4} 0 L{lx + 4} 10' "
                 f"stroke='{INK}' stroke-width='12' stroke-linecap='round' fill='none'/>")
        g.append(f"<path d='M{lx} -70 L{lx - 4} 0' stroke='#3a3f4c' stroke-width='5' stroke-linecap='round'/>")
    # cola en cuña
    g.append(f"<path d='M-95 -115 L-215 -62 L-205 -40 L-190 -48 L-182 -30 L-85 -78 Z' fill='{dark}' stroke='{INK}' "
             f"stroke-width='{LW}' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<path d='M60 -195 C120 -170 110 -80 40 -62 C-20 -48 -90 -70 -120 -110 C-140 -140 -80 -200 -10 -205 Z' "
             f"fill='{body}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M70 -150 C80 -120 60 -95 30 -85' fill='none' stroke='{sheen}' stroke-width='7' stroke-linecap='round'/>")
    # ala plegada / delantera
    a1 = alas * 95
    g.append(f"<g transform='translate(30,-178) rotate({a1:.1f})'>"
             f"<path d='M10 0 C-40 -8 -120 20 -175 85 L-150 82 L-162 100 L-130 92 C-80 75 -20 50 20 25 Z' "
             f"fill='{dark}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-30 22 L-110 70 M-10 32 L-80 72' stroke='{sheen}' stroke-width='5' stroke-linecap='round'/></g>")
    # cabeza
    g.append(f"<g transform='translate(78,-215) rotate({cabeza:.1f})'>")
    # plumas erizadas de la garganta
    g.append(f"<path d='M-30 30 L-18 62 L-6 38 L6 70 L18 40 L32 64 L40 28 Z' fill='{body}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<circle cx='0' cy='0' r='62' fill='{body}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-30 -40 C-10 -55 20 -52 36 -38' fill='none' stroke='{sheen}' stroke-width='7' stroke-linecap='round'/>")
    # pico grueso
    g.append(f"<path d='M40 -26 C80 -34 120 -24 150 2 C118 4 80 6 46 8 Z' fill='#3d4352' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M46 8 C80 6 112 6 140 6 C110 22 76 30 44 26 Z' fill='#2c313d' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M58 -20 C76 -24 92 -22 104 -16' fill='none' stroke='#6b7386' stroke-width='5' stroke-linecap='round'/>")
    # ojo grande con brillo (parpadea)
    g.append(f"<circle cx='12' cy='-14' r='25' fill='#fff' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<g transform='translate(18,-14) scale(1,{parp:.2f})'><circle r='14' fill='#1a1208'/>"
             f"<circle cx='-5' cy='-6' r='5.5' fill='#fff'/></g>")
    if parp < 0.5:
        g.append(f"<path d='M-13 -14 Q12 -2 37 -14' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g></g>")
    return "".join(g)


def nube(cx, cy, sc, col, borde):
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({sc:.2f})'>"
            f"<path d='M-150 40 Q-160 -10 -100 -15 Q-80 -70 -10 -55 Q30 -95 90 -50 Q160 -55 160 10 Q190 40 150 50 Z' "
            f"fill='{col}' stroke='{borde}' stroke-width='7' stroke-linejoin='round'/></g>")


def torre(t, tiembla, luz):
    """Torre medieval de piedra clara con cuatro torrecillas de cúpula y muralla almenada delante."""
    sx = 5 * tiembla * math.sin(t * 47)
    rot = 0.8 * tiembla * math.sin(t * 31)
    piedra = mix(mix("#e9dcbf", "#8f8aa0", seg(t, 5.0, 6.4) * (1 - luz)), "#ffe3a8", luz * 0.55)
    sombra = mix(mix("#c9b896", "#6e6982", seg(t, 5.0, 6.4) * (1 - luz)), "#e8b878", luz * 0.55)
    cupula = mix("#5d6a78", "#7a6a5a", luz * 0.4)
    g = [f"<g transform='translate({sx:.1f},0) rotate({rot:.2f} 540 1460)'>"]
    # cuerpo principal
    g.append(f"<rect x='300' y='1090' width='480' height='380' fill='{piedra}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M300 1090 L780 1090' stroke='{sombra}' stroke-width='0'/>")
    # almenas del tejado
    for mx in range(318, 770, 44):
        g.append(f"<rect x='{mx}' y='1066' width='26' height='28' fill='{piedra}' stroke='{INK}' stroke-width='6'/>")
    # contrafuertes
    for bx in (420, 540, 660):
        g.append(f"<rect x='{bx - 9}' y='1094' width='18' height='372' fill='{sombra}' stroke='{INK}' stroke-width='5'/>")
    # ventanas en arco
    vent = mix("#2a2235", "#ffcf6a", luz)
    for wy in (1160, 1260, 1360):
        for wx in (360, 480, 600, 720):
            g.append(f"<path d='M{wx - 14} {wy + 34} L{wx - 14} {wy} A14 14 0 0 1 {wx + 14} {wy} L{wx + 14} {wy + 34} Z' "
                     f"fill='{vent}' stroke='{INK}' stroke-width='5'/>")
    # torrecillas
    for tx in (300, 780):
        g.append(f"<rect x='{tx - 38}' y='1040' width='76' height='430' fill='{piedra}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<rect x='{tx - 12}' y='1120' width='24' height='40' rx='10' fill='{vent}' stroke='{INK}' stroke-width='5'/>")
        g.append(f"<path d='M{tx - 42} 1042 C{tx - 42} 1000 {tx - 8} 1000 {tx} 966 C{tx + 8} 1000 {tx + 42} 1000 {tx + 42} 1042 Z' "
                 f"fill='{cupula}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        g.append(f"<line x1='{tx}' y1='966' x2='{tx}' y2='936' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<circle cx='{tx}' cy='932' r='7' fill='#e8c25a' stroke='{INK}' stroke-width='4'/>")
    # mástil con banderín en el centro
    ola = 10 * math.sin(t * 6)
    g.append(f"<line x1='540' y1='1068' x2='540' y2='950' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<path d='M544 956 Q590 {948 + ola:.1f} 630 {966 + ola * 0.6:.1f} Q590 {980 + ola:.1f} 544 994 Z' fill='#d8323c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def muralla(t, luz):
    piedra = mix(mix("#d7c6a2", "#7b7690", seg(t, 5.0, 6.4) * (1 - luz)), "#f6cf8e", luz * 0.5)
    junta = mix("#b8a580", "#5e5a72", seg(t, 5.0, 6.4) * (1 - luz))
    g = [f"<rect x='-20' y='1470' width='1120' height='150' fill='{piedra}' stroke='{INK}' stroke-width='{LW}'/>"]
    for mx in range(-10, 1100, 90):
        g.append(f"<rect x='{mx}' y='1440' width='56' height='36' fill='{piedra}' stroke='{INK}' stroke-width='7'/>")
    for row, yy in enumerate((1515, 1565)):
        g.append(f"<line x1='0' y1='{yy}' x2='1080' y2='{yy}' stroke='{junta}' stroke-width='5'/>")
        for bx in range(40 + row * 45, 1080, 90):
            g.append(f"<line x1='{bx}' y1='{yy - 45 if row == 0 else yy - 50}' x2='{bx}' y2='{yy}' stroke='{junta}' stroke-width='5'/>")
    return "".join(g)


def frame(t):
    storm = seg(t, 5.0, 6.4) * (1 - seg(t, 7.3, 7.7))
    luz = seg(t, 7.4, 8.0)
    top = mix(mix("#5aa6e6", "#2f2a4a", storm), "#f08a4b", luz)
    mid = mix(mix("#9fd0f2", "#5b5478", storm), "#ffc070", luz)
    low = mix(mix("#d8eefa", "#8a82a3", storm), "#ffe6a6", luz)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.5' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='sol'><stop offset='0' stop-color='#fff6d0' stop-opacity='{0.95 * luz:.3f}'/>"
            f"<stop offset='0.35' stop-color='#ffd27a' stop-opacity='{0.75 * luz:.3f}'/>"
            f"<stop offset='1' stop-color='#ff9a4a' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # rayos de sol en la revelación (detrás de la torre)
    if luz > 0.01:
        rays = []
        for i in range(14):
            a = math.radians(i * 360 / 14 + t * 8)
            a2 = a + math.radians(9)
            r = 1400
            rays.append(f"M540 1060 L{540 + r * math.cos(a):.0f} {1060 + r * math.sin(a):.0f} L{540 + r * math.cos(a2):.0f} {1060 + r * math.sin(a2):.0f} Z")
        s.append(f"<path d='{' '.join(rays)}' fill='#fff3c0' opacity='{0.28 * luz:.3f}'/>")
        s.append(f"<circle cx='540' cy='1060' r='{lerp(150, 620, luz):.0f}' fill='url(#sol)'/>")
    # nubes que pasan (de día blancas, en la tormenta grises y más bajas)
    for i, (cx, cy, sc) in enumerate(CLOUDS):
        dx = (cx + t * (22 + 9 * i)) % 1500 - 210
        col = mix(mix("#ffffff", "#5c5670", storm), "#ffe9c4", luz)
        bd = mix("#9fc3dd", INK, storm)
        s.append(nube(dx, cy + 90 * storm, sc * (1 + 0.35 * storm), col, bd))
    # contenido con zoom de cámara en la revelación
    z = 1 + 0.12 * seg(t, 7.4, 8.1) + 0.015 * seg(t, 8.1, 10)
    c = [torre(t, seg(t, 5.8, 6.3) * (1 - seg(t, 7.2, 7.4)), luz), muralla(t, luz)]
    # césped
    verde = mix(mix("#62b34c", "#3f6e45", storm), "#86c656", luz)
    verde2 = mix(mix("#57a443", "#355f3c", storm), "#78b94c", luz)
    c.append(f"<rect x='-20' y='1612' width='1120' height='330' fill='{verde}' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(6):
        c.append(f"<path d='M{-40 + i * 200} 1620 L{70 + i * 200} 1620 L{20 + i * 220} 1930 L{-120 + i * 220} 1930 Z' fill='{verde2}'/>")
    for gx, gy, ph in TUFTS:
        sw = 8 * math.sin(t * 3 + ph) + 14 * storm * math.sin(t * 9 + ph)
        c.append(f"<path d='M{gx - 12:.0f} {gy:.0f} L{gx - 16 + sw:.0f} {gy - 34:.0f} M{gx:.0f} {gy:.0f} L{gx + sw:.0f} {gy - 44:.0f} "
                 f"M{gx + 12:.0f} {gy:.0f} L{gx + 18 + sw:.0f} {gy - 30:.0f}' stroke='{mix('#2f7d34', '#23462a', storm)}' stroke-width='6' stroke-linecap='round'/>")
    # cuervos que llegan en la revelación
    for i, (cx, cy, sc, a, der) in enumerate(CREW):
        k = rebote(t, a, 0.35)
        if k > 0.01:
            bob = 3 * math.sin(t * 5 + i)
            c.append(raven(t, cx, cy + bob, sc * k, der, alas=0.4 * (1 - seg(t, a, a + 0.3)),
                           cabeza=6 * math.sin(t * 2.5 + i), parp=blink(t, i * 0.7)))
    # cuervo protagonista
    ent = seg(t, 0, 1.9)
    x = lerp(1010, 600, ent)
    hop = abs(math.sin(math.pi * 3 * ent)) * 70 if t < 1.9 else 0
    peck = 18 * math.sin(math.pi * seg(t, 2.6, 3.2)) + 18 * math.sin(math.pi * seg(t, 3.3, 3.9))
    tilt = -14 * math.sin(math.pi * seg(t, 4.0, 5.0)) + peck
    abre = seg(t, 5.1, 5.6) * (1 - seg(t, 7.4, 7.9))
    aleteo = abre * (0.65 + 0.35 * math.sin(t * 16))
    sube = 110 * seg(t, 5.7, 6.9) * (1 - seg(t, 7.35, 7.75))
    orgullo = 1 + 0.08 * math.sin(math.pi * seg(t, 7.7, 8.15))
    y = 1810 - hop - sube + (6 * math.sin(t * 2.2) if t > 1.9 else 0)
    c.append(raven(t, x, y, 1.3 * orgullo, False, alas=aleteo, cabeza=tilt, parp=blink(t, 0.3)))
    s.append(zoom(560, 1560, z, "".join(c)))
    # lluvia
    if storm > 0.02:
        for rx, ry, ln in RAIN:
            yy = (ry + t * 1700) % (H + 100) - 50
            xx = (rx - t * 300) % W
            s.append(f"<line x1='{xx:.0f}' y1='{yy:.0f}' x2='{xx - 10:.0f}' y2='{yy + ln:.0f}' stroke='#cfd8ff' stroke-width='4' opacity='{0.55 * storm:.2f}' stroke-linecap='round'/>")
    # relámpagos (destello)
    fl = max(0, 1 - abs(t - 6.25) / 0.08) + max(0, 1 - abs(t - 6.85) / 0.06)
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.45 * clamp(fl):.2f}'/>")
    return "".join(["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>",
                    f"<defs>{defs}</defs>"] + s + ["</svg>"])
