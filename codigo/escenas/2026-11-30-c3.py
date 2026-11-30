"""2026-11-30-c3 · Las venas parecen azules, pero la sangre siempre es roja.

Un antebrazo entra sobre una mesa con las venas azuladas de la muñeca a la vista. Llega una lupa,
se ve la vena azul aumentada y, en la REVELACION, la lupa muestra el interior: sangre roja con
glóbulos rojos (con ojitos que parpadean) circulando. Zoom de cámara y halo rojo.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso

DUR = 10.0
REVELACION = 7.5
MUSICA = 5

SKIN = "#f2b48e"; SKIN_D = "#d98f6a"; VEIN = "#5f7fd8"
rng = np.random.default_rng(30)
MOTES = [(rng.uniform(0, W), rng.uniform(0, 1300), rng.uniform(3, 7), rng.uniform(15, 40), rng.uniform(0, 6.28)) for _ in range(26)]
CELLS = [(rng.uniform(0, 1), rng.uniform(-110, 110), rng.uniform(0.8, 1.15), rng.uniform(0, 6.28)) for _ in range(9)]

ARM_Y = 1700
LENS_R = 165
LENS_T = (380, 1683)   # lupa sobre las venas del antebrazo


def arm_x(t):
    return lerp(-150, 640, seg(t, 0, 1.6))


def arm(t, flex=True):
    """Antebrazo y mano (palma hacia arriba), muñeca en el origen local, brazo hacia la izquierda."""
    ax = arm_x(t)
    bob = 3 * math.sin(t * 2.2)
    g = [f"<g transform='translate({ax:.1f},{ARM_Y + bob:.1f}) rotate(-3) scale(1.2)'>"]
    # sombra
    g.append("<ellipse cx='-200' cy='110' rx='620' ry='30' fill='#000' opacity='0.15'/>")
    # dedos (debajo de la palma)
    fingers = [(-70, 150, -10), (-24, 172, -3), (24, 162, 4), (68, 124, 12)]
    for i, (fy, ln, ang) in enumerate(fingers):
        wig = (5 * math.sin(t * 3.2 + i * 0.9)) if flex else 0
        g.append(f"<g transform='translate(195,{fy}) rotate({ang + wig:.1f})'>"
                 f"<rect x='-30' y='-23' width='{ln + 30}' height='46' rx='23' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M{ln*0.45:.0f} -12 q6 12 0 24 M{ln*0.75:.0f} -11 q5 11 0 22' fill='none' stroke='{SKIN_D}' stroke-width='5' stroke-linecap='round'/></g>")
    # pulgar
    tw = 4 * math.sin(t * 2.6 + 1)
    g.append(f"<g transform='translate(60,-82) rotate({-58 + tw:.1f})'>"
             f"<rect x='-30' y='-27' width='160' height='54' rx='27' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M78 -14 q7 14 0 28' fill='none' stroke='{SKIN_D}' stroke-width='5' stroke-linecap='round'/></g>")
    # antebrazo
    g.append(f"<path d='M-900 -92 Q-420 -100 0 -66 L0 66 Q-420 102 -900 100 Z' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # palma
    g.append(f"<path d='M-14 -68 Q40 -102 150 -100 Q218 -97 218 -40 L218 50 Q214 102 150 102 Q50 104 -14 68 Z' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-14 -66 L-14 66' stroke='{SKIN}' stroke-width='14'/>")
    # líneas de la palma
    g.append(f"<path d='M40 60 Q110 10 200 -30 M60 -60 Q120 -20 205 10 M70 85 Q120 40 150 -95' fill='none' stroke='{SKIN_D}' stroke-width='6' stroke-linecap='round' opacity='0.8'/>")
    # pliegues de la muñeca
    g.append(f"<path d='M-20 -40 Q-12 0 -20 40 M-42 -46 Q-34 0 -42 46' fill='none' stroke='{SKIN_D}' stroke-width='6' stroke-linecap='round'/>")
    # venas azuladas bajo la piel
    v = (f"M-880 -18 Q-700 -40 -520 -18 T-200 -14 Q-110 -12 -40 -24 "
         f"M-520 -18 Q-420 30 -300 34 T-60 20 "
         f"M-820 46 Q-680 60 -560 40 Q-470 22 -420 30 "
         f"M-300 34 Q-250 60 -160 58")
    g.append(f"<path d='{v}' fill='none' stroke='{mix(SKIN, VEIN, 0.7)}' stroke-width='17' stroke-linecap='round'/>")
    g.append(f"<path d='{v}' fill='none' stroke='{VEIN}' stroke-width='9' stroke-linecap='round' opacity='0.85'/>")
    # brillo de la piel
    g.append("<path d='M-700 -70 Q-400 -80 -120 -52' fill='none' stroke='#ffd9c2' stroke-width='10' stroke-linecap='round' opacity='0.7'/>")
    g.append("</g>")
    return "".join(g)


def blood_cell(x, y, s, rot, eyes=False, t=0.0, ph=0.0):
    c = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.3f})'>",
         f"<ellipse rx='58' ry='48' fill='#e8323c' stroke='{INK}' stroke-width='7'/>",
         "<ellipse rx='30' ry='23' fill='#b51e2b'/>",
         "<path d='M-38 -26 Q-18 -40 10 -38' fill='none' stroke='#ff8a8a' stroke-width='7' stroke-linecap='round'/>"]
    if eyes:
        bl = 1.0 if ((t + ph) % 2.3) > 0.13 else 0.12
        for ex in (-17, 17):
            c.append(f"<g transform='translate({ex},-4) scale(1,{bl})'><ellipse rx='11' ry='14' fill='#fff' stroke='{INK}' stroke-width='4'/>"
                     f"<circle cx='2' cy='2' r='6' fill='{INK}'/><circle cx='4' cy='-1' r='2.2' fill='#fff'/></g>")
        c.append(f"<path d='M-10 20 Q0 28 10 20' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    c.append("</g>")
    return "".join(c)


def lens_pos(t):
    k = seg(t, 4.2, 6.2)
    x = lerp(1350, LENS_T[0], k) + (1 - k) * 0 + 6 * math.sin(t * 2.0) * k
    y = lerp(2050, LENS_T[1], k) + 5 * math.sin(t * 2.7 + 1) * k
    return x, y


def lens(t, rev):
    lx, ly = lens_pos(t)
    r = LENS_R
    g = []
    # mango (hacia abajo a la derecha)
    hx0, hy0 = lx + r * 0.72, ly + r * 0.72
    hx1, hy1 = lx + r * 2.15, ly + r * 2.15
    g.append(f"<line x1='{hx0:.0f}' y1='{hy0:.0f}' x2='{hx1:.0f}' y2='{hy1:.0f}' stroke='{INK}' stroke-width='62' stroke-linecap='round'/>")
    g.append(f"<line x1='{hx0:.0f}' y1='{hy0:.0f}' x2='{hx1:.0f}' y2='{hy1:.0f}' stroke='#c2452d' stroke-width='44' stroke-linecap='round'/>")
    g.append(f"<line x1='{hx0 + 18:.0f}' y1='{hy0 + 4:.0f}' x2='{hx1 - 8:.0f}' y2='{hy1 - 22:.0f}' stroke='#ef7a5a' stroke-width='10' stroke-linecap='round'/>")
    # interior de la lupa
    g.append(f"<g clip-path='url(#lensclip)'>")
    # 1) vista aumentada de la piel con la vena azul
    zin = 2.3
    g.append(f"<rect x='{lx - r:.0f}' y='{ly - r:.0f}' width='{2*r}' height='{2*r}' fill='{SKIN}'/>")
    g.append(f"<g transform='translate({lx:.1f},{ly:.1f}) scale({zin}) translate({-lx:.1f},{-ly:.1f})'>{arm(t, flex=False)}</g>")
    # poros de la piel
    for i in range(10):
        px = lx + 120 * math.cos(i * 2.1 + 0.4); py = ly + 110 * math.sin(i * 1.7 + 1.0)
        g.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='3' fill='{SKIN_D}' opacity='0.6'/>")
    # 2) revelación: dentro de la vena, sangre roja
    if rev > 0:
        g.append(f"<g opacity='{rev:.3f}'>")
        g.append(f"<rect x='{lx - r:.0f}' y='{ly - r:.0f}' width='{2*r}' height='{2*r}' fill='url(#bloodbg)'/>")
        # paredes del vaso
        g.append(f"<path d='M{lx - r:.0f} {ly - 120:.0f} Q{lx:.0f} {ly - 150:.0f} {lx + r:.0f} {ly - 118:.0f} L{lx + r:.0f} {ly - r:.0f} L{lx - r:.0f} {ly - r:.0f} Z' fill='#f19a9a' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<path d='M{lx - r:.0f} {ly + 122:.0f} Q{lx:.0f} {ly + 150:.0f} {lx + r:.0f} {ly + 118:.0f} L{lx + r:.0f} {ly + r:.0f} L{lx - r:.0f} {ly + r:.0f} Z' fill='#f19a9a' stroke='{INK}' stroke-width='6'/>")
        # glóbulos rojos que fluyen
        for i, (u, yy, s, ph) in enumerate(CELLS):
            xx = lx - r - 80 + ((u * 480 + t * 160) % 480)
            g.append(blood_cell(xx, ly + yy * 0.85, 0.62 * s, 25 * math.sin(t * 2 + ph)))
        # dos glóbulos protagonistas con ojitos
        g.append(blood_cell(lx - 58 + 10 * math.sin(t * 1.7), ly - 10 + 8 * math.sin(t * 2.3), 1.0, 6 * math.sin(t * 2), True, t, 0.0))
        g.append(blood_cell(lx + 72 + 8 * math.sin(t * 1.9 + 1), ly + 48 + 7 * math.sin(t * 2.1), 0.8, -8 + 6 * math.sin(t * 2.4), True, t, 1.1))
        g.append("</g>")
    # reflejo del cristal
    g.append(f"<path d='M{lx - r*0.62:.0f} {ly - r*0.2:.0f} A{r*0.66:.0f} {r*0.66:.0f} 0 0 1 {lx - r*0.1:.0f} {ly - r*0.66:.0f}' fill='none' stroke='#fff' stroke-width='16' stroke-linecap='round' opacity='0.55'/>")
    g.append(f"<circle cx='{lx + r*0.45:.0f}' cy='{ly - r*0.45:.0f}' r='10' fill='#fff' opacity='0.6'/>")
    g.append("</g>")
    # aro
    g.append(f"<circle cx='{lx:.1f}' cy='{ly:.1f}' r='{r}' fill='none' stroke='{INK}' stroke-width='34'/>")
    g.append(f"<circle cx='{lx:.1f}' cy='{ly:.1f}' r='{r}' fill='none' stroke='#f4b942' stroke-width='20'/>")
    g.append(f"<circle cx='{lx:.1f}' cy='{ly:.1f}' r='{r - 4}' fill='none' stroke='#ffe08a' stroke-width='5' stroke-dasharray='60 400'/>")
    return "".join(g), lx, ly


def plant(t):
    sw = 4 * math.sin(t * 1.6)
    g = [f"<g transform='translate(150,1330)'>"]
    for ang, ln in ((-38, 150), (-12, 190), (14, 170), (40, 140)):
        a = ang + sw
        g.append(f"<g transform='rotate({a:.1f})'><path d='M0 -60 Q-34 {-60 - ln*0.5:.0f} 0 {-60 - ln:.0f} Q34 {-60 - ln*0.5:.0f} 0 -60 Z' fill='#4fb35a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M0 -64 L0 {-56 - ln:.0f}' stroke='#2f7d3a' stroke-width='5'/></g>")
    g.append(f"<path d='M-70 -70 L70 -70 L52 20 L-52 20 Z' fill='#e27a4e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-80' y='-90' width='160' height='30' rx='8' fill='#f0915f' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("</g>")
    return "".join(g)


def mug(t):
    g = [f"<g transform='translate(930,1318)'>"]
    for i in range(3):
        k = ((t * 0.45 + i / 3) % 1)
        op = 0.55 * math.sin(math.pi * k)
        dx = (i - 1) * 26 + 12 * math.sin(t * 2 + i)
        g.append(f"<path d='M{dx:.0f} {-80 - 90*k:.0f} q-16 -22 0 -44 q16 -22 0 -44' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='{op:.2f}'/>")
    g.append(f"<path d='M58 -55 q46 0 46 30 q0 30 -46 30' fill='none' stroke='{INK}' stroke-width='22'/>")
    g.append(f"<path d='M58 -55 q46 0 46 30 q0 30 -46 30' fill='none' stroke='#5aa0e6' stroke-width='10'/>")
    g.append(f"<path d='M-62 -80 L62 -80 L56 18 Q0 34 -56 18 Z' fill='#5aa0e6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='-80' rx='62' ry='16' fill='#7a4a2a' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='-14' cy='-30' r='14' fill='#ffffff' opacity='0.85'/><circle cx='20' cy='-24' r='10' fill='#ffffff' opacity='0.85'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rev = seg(t, 7.2, 7.8)
    warm = seg(t, 7.2, 8.1)
    wall_a = mix("#c9ece6", "#ffe1d6", warm); wall_b = mix("#a6dbd4", "#ffc2b0", warm)
    lx, ly = lens_pos(t)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_a}'/><stop offset='1' stop-color='{wall_b}'/></linearGradient>"
            f"<clipPath id='lensclip'><circle cx='{lx:.1f}' cy='{ly:.1f}' r='{LENS_R - 2}'/></clipPath>"
            f"<radialGradient id='bloodbg'><stop offset='0' stop-color='#d8414a'/><stop offset='1' stop-color='#8e1622'/></radialGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#ff6b6b' stop-opacity='{0.8*warm:.3f}'/><stop offset='0.55' stop-color='#ff9f80' stop-opacity='{0.35*warm:.3f}'/><stop offset='1' stop-color='#ffd0b0' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    # rayas suaves del papel pintado
    for x in range(-20, W + 90, 120):
        s.append(f"<rect x='{x}' y='0' width='44' height='1340' fill='#ffffff' opacity='0.16'/>")
    # motas de luz flotando
    for mx, my, mr, sp, ph in MOTES:
        yy = (my - t * sp) % 1300
        s.append(f"<circle cx='{mx + 14*math.sin(t*0.8 + ph):.0f}' cy='{yy:.0f}' r='{mr:.1f}' fill='#ffffff' opacity='{0.35 + 0.25*math.sin(t*2 + ph):.2f}'/>")
    z = 1 + 0.4 * seg(t, 7.2, 8.1)
    s.append(f"<g transform='translate({LENS_T[0]},{LENS_T[1]}) scale({z:.4f}) translate({-LENS_T[0]},{-LENS_T[1]})'>")
    # zócalo
    s.append(f"<rect x='-20' y='1010' width='{W + 40}' height='330' fill='{mix('#7cc1b9', '#f0a28c', warm)}' stroke='{INK}' stroke-width='{LW}'/>")
    for px in (40, 400, 760):
        s.append(f"<rect x='{px}' y='1050' width='290' height='230' rx='14' fill='none' stroke='{mix('#5fa69e', '#d9826d', warm)}' stroke-width='8'/>")
    s.append(plant(t))
    s.append(mug(t))
    # mesa de madera
    s.append(f"<rect x='-20' y='1330' width='{W + 40}' height='620' fill='#dc9e62' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-20' y='1330' width='{W + 40}' height='26' fill='#c4844a' stroke='{INK}' stroke-width='6'/>")
    for y in (1470, 1640, 1800):
        s.append(f"<path d='M-20 {y} L{W + 20} {y}' stroke='#b9773f' stroke-width='6'/>")
    for x, y in ((180, 1420), (720, 1700), (420, 1870), (900, 1520)):
        s.append(f"<ellipse cx='{x}' cy='{y}' rx='34' ry='10' fill='none' stroke='#b9773f' stroke-width='5'/>")
    s.append(arm(t))
    # halo rojo de la revelación
    if warm > 0:
        s.append(f"<circle cx='{lx:.0f}' cy='{ly:.0f}' r='{lerp(170, 420, warm):.0f}' fill='url(#halo)'/>")
    lz, _, _ = lens(t, rev)
    s.append(lz)
    # chispas alrededor de la lupa en la revelación
    if t > 7.3:
        k = seg(t, 7.3, 9.6)
        for i in range(10):
            a = i * 0.628 + t * 0.6
            rr = LENS_R + 40 + 60 * k + 10 * math.sin(t * 5 + i)
            sx, sy = lx + rr * math.cos(a), ly + rr * math.sin(a)
            sz = 13 * (0.6 + 0.4 * math.sin(t * 6 + i))
            s.append(f"<path d='M{sx:.0f} {sy - sz:.0f} L{sx + sz*0.3:.0f} {sy - sz*0.3:.0f} L{sx + sz:.0f} {sy:.0f} L{sx + sz*0.3:.0f} {sy + sz*0.3:.0f} L{sx:.0f} {sy + sz:.0f} L{sx - sz*0.3:.0f} {sy + sz*0.3:.0f} L{sx - sz:.0f} {sy:.0f} L{sx - sz*0.3:.0f} {sy - sz*0.3:.0f} Z' fill='#fff3a8' stroke='{INK}' stroke-width='3'/>")
    s.append("</g>")
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>{''.join(s)}</svg>"
