"""El lavavajillas: Josephine Cochrane lo patentó el 28 de diciembre de 1886 (patente 355.139)
porque al fregar a mano le rompían sus platos buenos. Su máquina llevaba rejillas de alambre
para cada plato en una rueda dentro de una caldera, y el agua caliente con jabón salía a
presión desde abajo y llovía sobre la vajilla.

0-2,4   Una pila de platos sucios se tambalea sobre una mesa; el de arriba cae y se rompe.
2,4-5   La mesa sale, entra la máquina (caldera de cobre con ventana) y los platos saltan a su rueda.
5-7,2   La rueda gira, chorros de agua y burbujas, la máquina tiembla y echa vapor.
7,2     REVELACIÓN: los platos salen relucientes, rayos dorados, destellos y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.2
MUSICA = 4

rng = np.random.default_rng(28)
BUBBLES = [(rng.uniform(-170, 170), rng.uniform(0, 1), rng.uniform(8, 20), rng.uniform(0.6, 1.4)) for _ in range(26)]
SPARK = [(rng.uniform(120, 960), rng.uniform(1060, 1760), rng.uniform(18, 40), rng.uniform(0, 6.28)) for _ in range(16)]
MX, MY = 540, 1430        # centro de la ventana de la máquina
NPL = 6                   # platos en la rueda


def blink(t, fase=0.0):
    return 0.12 if ((t + fase) % 3.0) < 0.13 else 1.0


def plate(x, y, r, limpio, ang=0.0, roto=False):
    """Plato de porcelana visto de frente: borde azul con motivo, centro blanco, manchas si está sucio."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>"]
    g.append(f"<circle r='{r:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle r='{r*0.86:.1f}' fill='none' stroke='#3f7fd0' stroke-width='{r*0.1:.1f}'/>")
    for k in range(8):
        a = k * 45
        g.append(f"<circle cx='0' cy='{-r*0.86:.1f}' r='{r*0.07:.1f}' fill='#ffffff' transform='rotate({a})'/>")
    g.append(f"<circle r='{r*0.6:.1f}' fill='{mix('#efe6d2', '#ffffff', limpio)}' stroke='#c9d6e8' stroke-width='4'/>")
    if limpio < 0.99:
        op = 1 - limpio
        g.append(f"<path d='M{-r*0.35:.1f} {-r*0.1:.1f} q{r*0.2:.1f} {-r*0.3:.1f} {r*0.4:.1f} {-r*0.05:.1f} q{r*0.05:.1f} {r*0.3:.1f} {-r*0.2:.1f} {r*0.3:.1f} z' fill='#a8743f' opacity='{0.8*op:.2f}'/>")
        g.append(f"<circle cx='{r*0.25:.1f}' cy='{r*0.25:.1f}' r='{r*0.12:.1f}' fill='#c0392b' opacity='{0.7*op:.2f}'/>")
        g.append(f"<circle cx='{-r*0.2:.1f}' cy='{r*0.3:.1f}' r='{r*0.08:.1f}' fill='#7a5a2e' opacity='{0.7*op:.2f}'/>")
    else:
        g.append(f"<path d='M{-r*0.4:.1f} {-r*0.15:.1f} q{r*0.1:.1f} {-r*0.3:.1f} {r*0.35:.1f} {-r*0.35:.1f}' stroke='#ffffff' stroke-width='{r*0.12:.1f}' fill='none' stroke-linecap='round' opacity='0.9'/>")
    if roto:
        g.append(f"<path d='M{-r*0.1:.1f} {-r:.1f} L{r*0.12:.1f} {-r*0.4:.1f} L{-r*0.15:.1f} 0 L{r*0.1:.1f} {r*0.45:.1f} L0 {r:.1f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def half_plate(x, y, r, lado, ang):
    """Medio plato roto (lado=-1 izquierda, 1 derecha)."""
    d = (f"M0 {-r:.1f} L{r*0.12*lado:.1f} {-r*0.4:.1f} L{-r*0.12*lado:.1f} 0 L{r*0.1*lado:.1f} {r*0.45:.1f} L0 {r:.1f} "
         f"A{r:.1f} {r:.1f} 0 0 {1 if lado < 0 else 0} 0 {-r:.1f} Z")
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>"
            f"<path d='{d}' fill='#ffffff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M0 {-r*0.86:.1f} A{r*0.86:.1f} {r*0.86:.1f} 0 0 {1 if lado < 0 else 0} 0 {r*0.86:.1f}' fill='none' stroke='#3f7fd0' stroke-width='{r*0.1:.1f}'/></g>")


def table_scene(t):
    """Mesa de madera con la pila de platos (0-2,4 s) que luego sale por la izquierda."""
    out = seg(t, 2.3, 3.0)
    x0 = lerp(540, -700, out)
    if out >= 1: return ""
    g = [f"<g transform='translate({x0 - 540:.1f},0)'>"]
    # mesa
    g.append("<ellipse cx='540' cy='1735' rx='330' ry='24' fill='#000' opacity='0.18'/>")
    for lx in (300, 760):
        g.append(f"<rect x='{lx}' y='1440' width='34' height='290' rx='8' fill='#8a5530' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='250' y='1400' width='580' height='60' rx='14' fill='#b8743f' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("<line x1='275' y1='1420' x2='800' y2='1420' stroke='#d79a62' stroke-width='6' stroke-linecap='round'/>")
    # pila de platos de canto (vista lateral): se tambalea cada vez más
    wob = 3 * math.sin(t * 9) * (0.4 + seg(t, 0, 1.2))
    g.append(f"<g transform='rotate({wob:.1f},540,1400)'>")
    for i in range(7):
        yy = 1388 - i * 24
        g.append(f"<rect x='{430 + (i % 2) * 6}' y='{yy - 20}' width='220' height='22' rx='11' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<line x1='{445 + (i % 2) * 6}' y1='{yy - 9}' x2='{635 + (i % 2) * 6}' y2='{yy - 9}' stroke='#3f7fd0' stroke-width='5'/>")
    g.append("</g>")
    # plato que cae (1,0-1,8 s) y se rompe al tocar el suelo
    if t < 1.0:
        g.append(plate(620, 1190, 70, 0, ang=-8 + wob * 2))
    elif t < 1.75:
        k = (t - 1.0) / 0.75
        px = lerp(620, 880, k); py = lerp(1190, 1660, k * k); ang = lerp(-8, 260, k)
        g.append(plate(px, py, 70, 0, ang=ang))
    else:
        k = seg(t, 1.75, 2.2)
        g.append(half_plate(880 - 70 * k, 1665 + 20 * k, 70, -1, -20 - 40 * k))
        g.append(half_plate(900 + 70 * k, 1665 + 20 * k, 70, 1, 20 + 40 * k))
        # estallido
        if t < 2.3:
            a = 1 - seg(t, 1.75, 2.3)
            for k2 in range(8):
                ang = k2 * 45 + 20
                r1, r2 = 60 + 80 * (1 - a), 100 + 110 * (1 - a)
                c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
                g.append(f"<line x1='{890 + r1*c:.1f}' y1='{1660 + r1*s_:.1f}' x2='{890 + r2*c:.1f}' y2='{1660 + r2*s_:.1f}' "
                         f"stroke='#ffd23f' stroke-width='12' stroke-linecap='round' opacity='{a:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def machine(t):
    """Máquina lavaplatos original: caldera de cobre redonda sobre patas, ventana con la rueda de rejillas."""
    if t < 2.4: return ""
    x_in = lerp(1500, 0, seg(t, 2.4, 3.2))
    shake = 0
    if 5.0 < t < 7.2:
        shake = 5 * seg(t, 5.0, 6.8) * math.sin(t * 48)
    hop = 0
    if t > 7.2:
        hop = -40 * math.sin(math.pi * clamp((t - 7.2) / 0.45))
    clean = seg(t, 7.15, 7.45)
    g = [f"<g transform='translate({x_in + shake:.1f},{hop:.1f})'>"]
    g.append(f"<ellipse cx='{MX}' cy='1745' rx='330' ry='26' fill='#000' opacity='0.2'/>")
    # patas
    for lx in (330, 720):
        g.append(f"<path d='M{lx} 1650 L{lx - 20 if lx < 540 else lx + 20} 1740' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>")
        g.append(f"<path d='M{lx} 1650 L{lx - 20 if lx < 540 else lx + 20} 1740' stroke='#7a4a2a' stroke-width='14' stroke-linecap='round'/>")
    # cuerpo de cobre
    copper, dark, light = "#d9844a", "#a85a2c", "#f4b07a"
    g.append(f"<rect x='250' y='1130' width='580' height='540' rx='70' fill='{copper}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='250' y='1250' width='580' height='26' fill='{dark}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<rect x='250' y='1600' width='580' height='26' fill='{dark}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M285 1180 Q290 1150 330 1145' stroke='{light}' stroke-width='12' fill='none' stroke-linecap='round'/>")
    g.append(f"<rect x='280' y='1300' width='18' height='280' rx='9' fill='{light}' opacity='0.8'/>")
    for rx in (275, 805):
        for ry in (1263, 1613):
            g.append(f"<circle cx='{rx}' cy='{ry}' r='7' fill='#ffd8a8' stroke='{INK}' stroke-width='3'/>")
    # tapa en cúpula con asa
    lid = 6 * abs(math.sin(t * 24)) * seg(t, 5.5, 7.1) if t < 7.2 else 0
    g.append(f"<g transform='translate(0,{-lid:.1f})'>")
    g.append(f"<path d='M300 1140 Q540 1010 780 1140 Z' fill='{dark}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='505' y='1045' width='70' height='30' rx='14' fill='#2e2e38' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    # ojos
    look = lerp(0, -18, seg(t, 3.2, 3.8)) + lerp(0, 18, seg(t, 4.8, 5.2))
    bl = blink(t, 0.7)
    happy = seg(t, 7.2, 7.4)
    for ex in (440, 640):
        if happy > 0.5:
            g.append(f"<path d='M{ex - 34} 1208 Q{ex} 1165 {ex + 34} 1208' stroke='{INK}' stroke-width='12' fill='none' stroke-linecap='round'/>")
        else:
            g.append(f"<ellipse cx='{ex}' cy='1195' rx='40' ry='{40 * bl:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
            if bl > 0.5:
                g.append(f"<circle cx='{ex + look:.1f}' cy='1200' r='19' fill='{INK}'/><circle cx='{ex + look - 6:.1f}' cy='1192' r='7' fill='#ffffff'/>")
    g.append(f"<ellipse cx='395' cy='1236' rx='22' ry='12' fill='#ff8a8a' opacity='0.6'/><ellipse cx='685' cy='1236' rx='22' ry='12' fill='#ff8a8a' opacity='0.6'/>")
    # ventana (interior)
    g.append(f"<circle cx='{MX}' cy='{MY}' r='175' fill='{mix('#2c5d8a', '#7fd0ff', clean)}' stroke='#ffd8a8' stroke-width='26'/>")
    g.append(f"<circle cx='{MX}' cy='{MY}' r='188' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='{MX}' cy='{MY}' r='162' fill='none' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<clipPath id='win'><circle cx='{MX}' cy='{MY}' r='160'/></clipPath><g clip-path='url(#win)'>")
    # agua al fondo de la caldera
    wl = 1555 - 8 * math.sin(t * 6)
    g.append(f"<path d='M300 {wl:.1f} Q420 {wl - 14:.1f} 540 {wl:.1f} T780 {wl:.1f} L780 1700 L300 1700 Z' fill='#5fb4f0' opacity='0.85'/>")
    # rueda con rejillas de alambre
    spin = 0.0
    if t > 5.0:
        spin = 60 * (t - 5.0) + 80 * max(0, t - 6.0) ** 2
    if t > 7.2:
        spin = 60 * 2.2 + 80 * 1.2 ** 2 + 40 * (t - 7.2)
    g.append(f"<g transform='translate({MX},{MY}) rotate({spin:.1f})'>")
    g.append(f"<circle r='22' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>")
    filled = [seg(t, 3.3 + i * 0.22, 3.6 + i * 0.22) for i in range(NPL)]
    for i in range(NPL):
        a = i * 360 / NPL
        g.append(f"<g transform='rotate({a})' opacity='0.7'><line x1='0' y1='0' x2='0' y2='-100' stroke='#c9ced6' stroke-width='8'/>"
                 f"<rect x='-52' y='-152' width='104' height='104' rx='16' fill='none' stroke='#c9ced6' stroke-width='6'/>"
                 f"<line x1='-52' y1='-100' x2='52' y2='-100' stroke='#c9ced6' stroke-width='4'/>"
                 f"<line x1='0' y1='-152' x2='0' y2='-48' stroke='#c9ced6' stroke-width='4'/></g>")
    for i in range(NPL):
        if filled[i] >= 1:
            a = math.radians(i * 360 / NPL)
            g.append(plate(100 * math.sin(a), -100 * math.cos(a), 44, clean, ang=-spin))
    g.append("</g>")
    # chorros de agua jabonosa desde abajo (5-7,5 s)
    jets = seg(t, 5.0, 5.4) * (1 - seg(t, 7.3, 7.9))
    if jets > 0.01:
        for k, jx in enumerate((-80, 80)):
            hgt = (220 + 40 * math.sin(t * 20 + k)) * jets
            g.append(f"<path d='M{MX + jx} 1600 L{MX + jx * 1.4:.1f} {1600 - hgt:.1f}' stroke='#e9f7ff' stroke-width='9' stroke-linecap='round' opacity='0.6'/>")
            for d in range(4):
                yy = 1600 - ((t * 500 + d * 60 + k * 23) % hgt if hgt > 5 else 0)
                g.append(f"<circle cx='{MX + jx * 1.4 + 10 * math.sin(t * 13 + d):.1f}' cy='{yy:.1f}' r='7' fill='#ffffff' opacity='0.9'/>")
    # burbujas
    bub = seg(t, 5.2, 5.8)
    if bub > 0:
        for bx, ph, br, sp in BUBBLES:
            yy = 1600 - ((t * 160 * sp + ph * 400) % 360)
            g.append(f"<circle cx='{MX + bx:.1f}' cy='{yy:.1f}' r='{br * bub:.1f}' fill='#ffffff' fill-opacity='0.35' stroke='#ffffff' stroke-width='3'/>")
    g.append("</g>")
    # reflejo del cristal
    g.append(f"<path d='M{MX - 110} {MY - 90} Q{MX - 60} {MY - 140} {MX} {MY - 145}' stroke='#ffffff' stroke-width='14' fill='none' stroke-linecap='round' opacity='0.45'/>")
    # manómetro
    needle = lerp(-60, 60, seg(t, 5.0, 7.1)) + (4 * math.sin(t * 30) if 5 < t < 7.2 else 0)
    g.append(f"<circle cx='760' cy='1300' r='34' fill='#fff7e6' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<line x1='760' y1='1300' x2='{760 + 24 * math.sin(math.radians(needle)):.1f}' y2='{1300 - 24 * math.cos(math.radians(needle)):.1f}' stroke='#d63031' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def flying_plates(t):
    """Platos sucios que saltan desde la izquierda a la rueda (3,2-4,9 s)."""
    g = []
    for i in range(NPL):
        a0, a1 = 3.2 + i * 0.22, 3.6 + i * 0.22
        if a0 <= t < a1:
            k = (t - a0) / (a1 - a0)
            a = math.radians(i * 360 / NPL)
            tx, ty = MX + 100 * math.sin(a), MY - 100 * math.cos(a)
            sx, sy = -60, 1500
            x = lerp(sx, tx, k); y = lerp(sy, ty, k) - 260 * math.sin(math.pi * k)
            g.append(plate(x, y, 44, 0, ang=k * 360))
    return "".join(g)


def steam(t):
    a = seg(t, 5.4, 6.0)
    if a <= 0: return ""
    g = []
    for k in range(5):
        p = ((t * 0.7 + k * 0.2) % 1.0)
        x = 540 + 60 * math.sin(k * 2.1 + t * 2) + (k - 2) * 30
        y = 1040 - p * 140
        g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{26 + 36 * p:.1f}' fill='#ffffff' opacity='{0.75 * a * (1 - p):.2f}'/>")
    return "".join(g)


def star(x, y, r, col="#fff6c2"):
    return (f"<path d='M{x} {y - r} Q{x + r*0.18:.1f} {y - r*0.18:.1f} {x + r} {y} Q{x + r*0.18:.1f} {y + r*0.18:.1f} {x} {y + r} "
            f"Q{x - r*0.18:.1f} {y + r*0.18:.1f} {x - r} {y} Q{x - r*0.18:.1f} {y - r*0.18:.1f} {x} {y - r} Z' fill='{col}' stroke='{INK}' stroke-width='4'/>")


def frame(t):
    rev = seg(t, 7.15, 7.6)
    wall_top = mix("#f3dcb4", "#fff0c9", rev); wall_low = mix("#e9c48f", "#ffd98f", rev)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>",
         "<defs>",
         f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_top}'/><stop offset='1' stop-color='{wall_low}'/></linearGradient>",
         f"<radialGradient id='glow'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95*rev:.3f}'/><stop offset='0.5' stop-color='#ffd66b' stop-opacity='{0.6*rev:.3f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>",
         "</defs>",
         "<rect width='1080' height='1920' fill='url(#wall)'/>"]
    # papel pintado: rayas suaves y florecitas
    for x in range(0, 1080, 90):
        s.append(f"<rect x='{x}' y='0' width='36' height='1130' fill='#ffffff' opacity='0.18'/>")
    z = 1 + 0.13 * seg(t, 7.2, 10)
    inner = []
    # rayos dorados de la revelación
    if rev > 0:
        inner.append(f"<circle cx='{MX}' cy='{MY - 60}' r='{lerp(200, 760, rev):.0f}' fill='url(#glow)'/>")
        for k in range(14):
            a = k * 360 / 14 + t * 12
            c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
            x1, y1 = MX + 300 * c, MY - 60 + 300 * s_
            x2, y2 = MX + 900 * c, MY - 60 + 900 * s_
            inner.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#fff3b0' stroke-width='38' stroke-linecap='round' opacity='{0.45*rev:.2f}'/>")
    # zócalo de madera
    inner.append(f"<rect x='-20' y='1130' width='1120' height='600' fill='{mix('#b97a4a', '#c98a55', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(40, 1080, 200):
        inner.append(f"<rect x='{x}' y='1190' width='160' height='460' rx='14' fill='none' stroke='#8e5a32' stroke-width='8'/>")
    inner.append(f"<rect x='-20' y='1112' width='1120' height='30' fill='#8e5a32' stroke='{INK}' stroke-width='7'/>")
    # suelo de baldosas
    inner.append(f"<rect x='-20' y='1720' width='1120' height='220' fill='#e8e0d0' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(12):
        for j in range(3):
            if (i + j) % 2 == 0:
                inner.append(f"<rect x='{i * 100 - 20}' y='{1725 + j * 70}' width='100' height='70' fill='#3c4a5c' opacity='0.85'/>")
    inner.append(table_scene(t))
    inner.append(steam(t))
    inner.append(machine(t))
    inner.append(flying_plates(t))
    # destellos de limpio
    if rev > 0:
        for sx, sy, sr, ph in SPARK:
            k = 0.5 + 0.5 * math.sin(t * 7 + ph)
            inner.append(star(sx, sy, sr * rev * (0.6 + 0.6 * k)))
    s.append(zoom(MX, MY - 40, z, "".join(inner)))
    s.append("</svg>")
    return "".join(s)
