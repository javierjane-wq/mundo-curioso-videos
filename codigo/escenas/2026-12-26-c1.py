"""2026-12-26-c1 · El vapor de agua es invisible.

Una tetera roja con carita hierve sobre el fuego de la cocina y suelta una nube blanca por la boquilla.
Una lupa se acerca a la boquilla: justo a la salida hay un hueco transparente (el vapor de verdad, que no
se ve). En la REVELACION la cocina se oscurece, la cámara se acerca, la lupa brilla sobre el hueco
(ondas casi invisibles) y la nube blanca se convierte en gotitas de agua azules.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.0    # la lupa brilla sobre el hueco y la nube se vuelve gotitas: golpe musical
MUSICA = 2

rng = np.random.default_rng(26)
# Bocanadas de vapor: hora de salida, desvío lateral, tamaño, fase
PUFFS = [(0.55 + i * 0.085, rng.uniform(-1, 1), rng.uniform(0.8, 1.25), rng.uniform(0, 6.28)) for i in range(120)]
DROPS = [(rng.uniform(0, 6.28), rng.uniform(0.15, 0.85), rng.uniform(0.7, 1.2)) for _ in range(7)]
DOTS = [(rng.uniform(0, W), rng.uniform(60, 980), rng.uniform(3, 6), rng.uniform(0, 6.28)) for _ in range(26)]

KX = 430           # centro de la tetera
TIP = (742, 1270)  # boquilla (en coordenadas de la tetera sin desplazar)
DIR = (0.45, -0.89)  # dirección del chorro
GAP = 105          # hueco transparente antes de la nube


def kettle_dx(t):
    entra = lerp(-560, 0, ease(clamp(t / 1.0)))
    shake = 5 * math.sin(t * 55) * seg(t, 4.7, 5.6) * (1 - seg(t, 7.4, 8.0))
    return entra + shake


def kettle(t, dx):
    blink = 0.12 if (t % 2.9) < 0.13 or abs(t - 6.95) < 0.07 else 1.0
    hop = abs(math.sin(t * 18)) * 10 * seg(t, 4.7, 5.4) * (1 - seg(t, 7.4, 8.0))
    surprise = seg(t, 6.9, 7.3)
    g = [f"<g transform='translate({dx:.1f},0)'>"]
    g.append(f"<ellipse cx='{KX}' cy='1560' rx='230' ry='20' fill='#000' opacity='0.25'/>")
    # asa
    g.append(f"<path d='M300 1300 C300 1110 560 1110 560 1300' fill='none' stroke='{INK}' stroke-width='38' stroke-linecap='round'/>")
    g.append(f"<path d='M300 1300 C300 1110 560 1110 560 1300' fill='none' stroke='#3b3b46' stroke-width='22' stroke-linecap='round'/>")
    g.append(f"<path d='M372 1162 Q430 1146 488 1162' fill='none' stroke='#c98a4b' stroke-width='22' stroke-linecap='round'/>")
    # boquilla
    g.append(f"<path d='M585 1475 Q655 1440 688 1320 L722 1252 L766 1282 L730 1335 Q700 1440 640 1525 Z' "
             f"fill='#d93a32' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='744' cy='1267' rx='26' ry='12' transform='rotate(34 744 1267)' fill='#5a1a16' stroke='{INK}' stroke-width='6'/>")
    # cuerpo
    g.append(f"<path d='M225 1548 Q205 1330 330 1272 Q430 1228 530 1272 Q655 1330 635 1548 Z' fill='#e8453c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M235 1500 L625 1500 L632 1548 L228 1548 Z' fill='#b92f28' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("<path d='M270 1440 Q262 1350 320 1305' fill='none' stroke='#ff9a8c' stroke-width='16' stroke-linecap='round' opacity='0.85'/>")
    # tapa (salta un poco cuando hierve fuerte)
    g.append(f"<g transform='translate(0,{-hop:.1f})'>")
    g.append(f"<ellipse cx='{KX}' cy='1262' rx='92' ry='24' fill='#f0f0f4' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='{KX}' cy='1232' r='24' fill='#3b3b46' stroke='{INK}' stroke-width='7'/>")
    g.append("</g>")
    # cara
    for ex in (365, 495):
        g.append(f"<g transform='translate({ex},1390) scale(1,{blink})'>"
                 f"<ellipse rx='{lerp(40, 46, surprise):.1f}' ry='{lerp(48, 56, surprise):.1f}' fill='#fff' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{12 + 8 * seg(t, 4.8, 5.6):.1f}' cy='{-6 - 10 * seg(t, 4.8, 5.6):.1f}' r='22' fill='{INK}'/>"
                 f"<circle cx='{4 + 8 * seg(t, 4.8, 5.6):.1f}' cy='{-14 - 10 * seg(t, 4.8, 5.6):.1f}' r='8' fill='#fff'/></g>")
    for cx in (318, 542):
        g.append(f"<ellipse cx='{cx}' cy='1448' rx='26' ry='15' fill='#ff8fa0' opacity='0.8'/>")
    if surprise > 0.5:
        g.append(f"<ellipse cx='{KX}' cy='1462' rx='22' ry='26' fill='#5a1a16' stroke='{INK}' stroke-width='6'/>")
    else:
        g.append(f"<path d='M395 1450 Q430 1485 465 1450' fill='#5a1a16' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def puff_pos(t, born, side, size, ph, dx):
    a = t - born
    life = 2.4
    if a < 0 or a > life:
        return None
    u = a / life
    dist = GAP + 175 * u ** 0.7
    x = TIP[0] + dx + DIR[0] * dist + side * 95 * u ** 0.8 + 12 * math.sin(a * 3 + ph)
    y = TIP[1] + DIR[1] * dist - 30 * u ** 1.5
    r = (18 + 95 * u ** 0.6) * size
    op = clamp(a / 0.15) * (1 - seg(a, life * 0.5, life))
    return x, y, r, op


def steam(t, dx, k):
    ps = [p for p in (puff_pos(t, *pf, dx) for pf in PUFFS) if p]
    s = []
    wa = 1 - 0.8 * k
    if wa > 0.02:
        s.append(f"<g opacity='{wa:.3f}'>")
        for x, y, r, op in ps:
            if op > 0.02:
                s.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r + 5:.1f}' fill='{INK}' opacity='{op:.3f}'/>")
        for x, y, r, op in ps:
            if op > 0.02:
                s.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='#ffffff' opacity='{min(1, op * 1.05):.3f}'/>")
        for x, y, r, op in ps:
            if op > 0.02:
                s.append(f"<circle cx='{x - r * 0.3:.1f}' cy='{y - r * 0.3:.1f}' r='{r * 0.35:.1f}' fill='#eef6ff' opacity='{op:.3f}'/>")
        s.append("</g>")
    if k > 0.01:
        for i, (x, y, r, op) in enumerate(ps):
            if op < 0.05:
                continue
            for j, (ang, rr, sz) in enumerate(DROPS):
                a2 = ang + t * 0.8 + i
                px = x + math.cos(a2) * r * rr
                py = y + math.sin(a2) * r * rr
                dr = (6 + 0.09 * r) * sz * k
                s.append(f"<g opacity='{op * k:.3f}' transform='translate({px:.1f},{py:.1f})'>"
                         f"<path d='M0 {-dr * 1.5:.1f} Q{dr:.1f} {-dr * 0.2:.1f} {dr:.1f} {dr * 0.3:.1f} A{dr:.1f} {dr:.1f} 0 0 1 {-dr:.1f} {dr * 0.3:.1f} Q{-dr:.1f} {-dr * 0.2:.1f} 0 {-dr * 1.5:.1f} Z' "
                         f"fill='#4fb6ff' stroke='{INK}' stroke-width='3'/>"
                         f"<circle cx='{-dr * 0.35:.1f}' cy='{-dr * 0.05:.1f}' r='{dr * 0.28:.1f}' fill='#fff'/></g>")
    return "".join(s)


def magnifier(t, dx, k):
    e = seg(t, 4.8, 6.6)
    if e <= 0:
        return ""
    gx = TIP[0] + dx + DIR[0] * 50
    gy = TIP[1] + DIR[1] * 50
    x = lerp(gx + 520, gx, e)
    y = lerp(gy + 420, gy, e) + 6 * math.sin(t * 2.2) * (1 - k)
    rot = lerp(25, 0, e)
    R = 84
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f})'>"]
    # mango
    g.append(f"<line x1='{R * 0.7:.0f}' y1='{R * 0.7:.0f}' x2='{R * 1.85:.0f}' y2='{R * 1.85:.0f}' stroke='{INK}' stroke-width='44' stroke-linecap='round'/>")
    g.append(f"<line x1='{R * 0.75:.0f}' y1='{R * 0.75:.0f}' x2='{R * 1.8:.0f}' y2='{R * 1.8:.0f}' stroke='#7a4a2a' stroke-width='28' stroke-linecap='round'/>")
    # cristal
    glow = k
    g.append(f"<circle r='{R + 30 * glow:.1f}' fill='#bff4ff' opacity='{0.35 * glow:.3f}'/>")
    g.append(f"<circle r='{R}' fill='{mix('#dff4ff', '#e9fdff', glow)}' opacity='{0.22 + 0.2 * glow:.3f}'/>")
    # ondas casi invisibles del vapor de verdad (se ven en la revelación)
    if glow > 0.02:
        for i in range(3):
            off = (t * 60 + i * 30) % 90 - 45
            g.append(f"<path d='M{-50 + off * 0.2:.1f} {35 - i * 28:.1f} q15 -16 30 0 t30 0 t30 0' fill='none' stroke='#ffffff' "
                     f"stroke-width='5' stroke-linecap='round' opacity='{0.75 * glow:.3f}' transform='rotate(-53)'/>")
    g.append(f"<path d='M{-R * 0.55:.0f} {-R * 0.35:.0f} A{R * 0.65:.0f} {R * 0.65:.0f} 0 0 1 {-R * 0.15:.0f} {-R * 0.62:.0f}' fill='none' stroke='#fff' stroke-width='12' stroke-linecap='round' opacity='0.8'/>")
    g.append(f"<circle r='{R}' fill='none' stroke='{INK}' stroke-width='30'/>")
    g.append(f"<circle r='{R}' fill='none' stroke='{mix('#f2b632', '#ffe46b', glow)}' stroke-width='16'/>")
    g.append("</g>")
    return "".join(g)


def flames(t):
    s = []
    for i, fx in enumerate(range(300, 581, 40)):
        h = 34 + 10 * math.sin(t * 13 + i * 1.7) + 6 * math.sin(t * 21 + i)
        s.append(f"<path d='M{fx - 13} 1590 Q{fx - 12} {1590 - h * 0.6:.1f} {fx} {1590 - h:.1f} Q{fx + 12} {1590 - h * 0.6:.1f} {fx + 13} 1590 Z' "
                 f"fill='#3d8bff' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
        s.append(f"<path d='M{fx - 6} 1590 Q{fx - 5} {1590 - h * 0.35:.1f} {fx} {1590 - h * 0.55:.1f} Q{fx + 5} {1590 - h * 0.35:.1f} {fx + 6} 1590 Z' fill='#bfe6ff'/>")
    return "".join(s)


def frame(t):
    k = seg(t, 7.0, 7.6)                       # revelación
    dim = seg(t, 6.8, 7.5)                     # la cocina se oscurece
    dx = kettle_dx(t)
    wall_top = mix("#ffe7c2", "#2d3a66", dim * 0.85)
    wall_low = mix("#ffd49a", "#3c4c80", dim * 0.85)
    tile = mix("#bfe7e0", "#5b77a8", dim * 0.8)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>",
         "<defs>",
         f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_top}'/><stop offset='1' stop-color='{wall_low}'/></linearGradient>",
         f"<radialGradient id='spot'><stop offset='0' stop-color='#fff6c8' stop-opacity='{0.55 * k:.3f}'/><stop offset='1' stop-color='#fff6c8' stop-opacity='0'/></radialGradient>",
         "</defs>",
         "<rect width='1080' height='1920' fill='url(#wall)'/>"]
    # motitas del papel pintado (arriba, tranquilas)
    for x, y, r, ph in DOTS:
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='{mix('#ffffff', '#8fa6e0', dim)}' opacity='{0.35 + 0.15 * math.sin(t * 1.5 + ph):.2f}'/>")
    z = 1 + 0.05 * seg(t, 2.4, 6.6) + 0.3 * seg(t, 6.6, 7.8)
    cx, cy = 740, 1000
    s.append(f"<g transform='translate({cx},{cy}) scale({z:.4f}) translate({-cx},{-cy})'>")
    # azulejos de la pared de la cocina
    s.append(f"<rect x='-40' y='1040' width='1160' height='540' fill='{tile}' stroke='{INK}' stroke-width='{LW}'/>")
    for yy in range(1110, 1580, 70):
        s.append(f"<line x1='-40' y1='{yy}' x2='1120' y2='{yy}' stroke='{mix('#ffffff', '#9fb4dd', dim)}' stroke-width='5' opacity='0.8'/>")
    for row, yy in enumerate(range(1040, 1580, 70)):
        for xx in range(-40 + (35 if row % 2 else 0), 1120, 70):
            s.append(f"<line x1='{xx}' y1='{yy}' x2='{xx}' y2='{min(yy + 70, 1580)}' stroke='{mix('#ffffff', '#9fb4dd', dim)}' stroke-width='5' opacity='0.8'/>")
    # repisa con tarro y planta (a la izquierda, lejos del vapor)
    s.append(f"<rect x='-20' y='1120' width='250' height='22' rx='6' fill='#c98a4b' stroke='{INK}' stroke-width='7'/>")
    sway = 4 * math.sin(t * 2)
    s.append(f"<g transform='rotate({sway:.1f} 160 1120)'>"
             f"<path d='M160 1060 Q125 1010 140 965' fill='none' stroke='#3fae5a' stroke-width='10' stroke-linecap='round'/>"
             f"<ellipse cx='135' cy='985' rx='22' ry='34' transform='rotate(-30 135 985)' fill='#5ed37a' stroke='{INK}' stroke-width='6'/>"
             f"<ellipse cx='195' cy='1000' rx='22' ry='34' transform='rotate(35 195 1000)' fill='#5ed37a' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M160 1060 Q195 1030 195 1000' fill='none' stroke='#3fae5a' stroke-width='10' stroke-linecap='round'/></g>")
    s.append(f"<path d='M115 1050 L205 1050 L192 1120 L128 1120 Z' fill='#ff8a3d' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<rect x='40' y='1060' width='44' height='60' rx='10' fill='#ffe08a' stroke='{INK}' stroke-width='6'/>")
    # encimera y muebles
    s.append(f"<rect x='-40' y='1580' width='1160' height='60' fill='#f4efe6' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-40' y='1640' width='1160' height='320' fill='#6fb7c9' stroke='{INK}' stroke-width='{LW}'/>")
    for x0 in (30, 380, 730):
        s.append(f"<rect x='{x0}' y='1675' width='320' height='280' rx='16' fill='#86c9d9' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<rect x='{x0 + 130}' y='1700' width='60' height='16' rx='8' fill='#3b3b46' stroke='{INK}' stroke-width='5'/>")
    # fogón
    s.append(f"<rect x='250' y='1585' width='360' height='18' rx='8' fill='#3b3b46' stroke='{INK}' stroke-width='6'/>")
    s.append(flames(t))
    # taza a la izquierda
    s.append(f"<path d='M70 1500 L170 1500 L160 1582 L80 1582 Z' fill='#ffd23f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M168 1515 Q205 1520 196 1548 Q190 1568 162 1565' fill='none' stroke='{INK}' stroke-width='9'/>")
    # foco de luz sobre la boquilla
    tx, ty = TIP[0] + dx, TIP[1]
    s.append(f"<circle cx='{tx + 40:.0f}' cy='{ty - 50:.0f}' r='420' fill='url(#spot)'/>")
    s.append(kettle(t, dx))
    s.append(steam(t, dx, k))
    s.append(magnifier(t, dx, k))
    s.append("</g>")
    # destello en la revelación
    fl = clamp(1 - abs(t - 7.05) / 0.3)
    if fl > 0:
        s.append(f"<rect width='1080' height='1920' fill='#ffffff' opacity='{0.45 * fl:.3f}'/>")
    s.append("</svg>")
    return "".join(s)
