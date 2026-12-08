"""2026-12-08-c2 · Cuerpo humano: el cuerpo de un adulto tiene unos 3-4 g de hierro (casi todo en la
hemoglobina de los glóbulos rojos), más o menos lo que pesa un clavo pequeño.

Dentro de un vaso sanguíneo pasan glóbulos rojos; uno con cara entra desde la izquierda. Dentro de
cada glóbulo brillan chispitas plateadas (el hierro). Las chispas salen de los glóbulos y vuelan al
centro y, en la REVELACION, se juntan en un clavo de metal brillante con destello y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 7.3    # aparece el clavo: golpe musical
MUSICA = 5

NAIL_X, NAIL_Y = 540, 1175

rng = np.random.default_rng(31)
# glóbulos que fluyen (capa delantera): x0, y, tamaño, velocidad, giro
CELLS = [(rng.uniform(0, 1500), y, s, rng.uniform(95, 140), rng.uniform(-25, 25))
         for y, s in [(1150, 0.62), (1185, 0.55), (1720, 0.7), (1690, 0.6), (1560, 0.5), (1120, 0.5),
                      (1640, 0.58), (1230, 0.48)]]
# glóbulos del fondo (más pequeños y pálidos)
BACK = [(rng.uniform(0, 1500), rng.uniform(1110, 1740), rng.uniform(0.3, 0.42), rng.uniform(50, 80)) for _ in range(14)]
# plaquetas
PLAQ = [(rng.uniform(0, 1500), rng.uniform(1120, 1730), rng.uniform(0.7, 1.2), rng.uniform(60, 110), rng.uniform(0, 6.28)) for _ in range(8)]
# burbujitas del fondo de arriba (tejido)
BOKEH = [(rng.uniform(0, W), rng.uniform(80, 960), rng.uniform(30, 90), rng.uniform(0, 6.28)) for _ in range(14)]
# chispas de hierro dentro de cada glóbulo: (dx, dy, fase)
SPARK_OFF = [(-0.45, -0.15, 0.0), (0.35, -0.25, 0.4), (0.05, 0.3, 0.8)]
FLASH = [(rng.uniform(0, 6.28), rng.uniform(260, 560), rng.uniform(8, 16)) for _ in range(26)]


def cell_pos(c, t):
    x0, y, s, v, rot = c
    x = (x0 + v * t) % 1500 - 210
    return x, y + 10 * math.sin(t * 1.7 + x0)


def globulo(x, y, s, rot, alpha=1.0, pale=0.0):
    """Glóbulo rojo: disco con el hundimiento del centro (bicóncavo) visto un poco de lado."""
    rx, ry = 150 * s, 112 * s
    c1 = mix("#e8323f", "#f08a8a", pale); c2 = mix("#b51f2e", "#e07a7c", pale); hl = mix("#ff8f8a", "#ffd0c8", pale)
    sw = max(4, LW * s)
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f})' opacity='{alpha:.2f}'>"
            f"<ellipse cx='0' cy='0' rx='{rx:.1f}' ry='{ry:.1f}' fill='{c1}' stroke='{INK}' stroke-width='{sw:.1f}'/>"
            f"<ellipse cx='{4*s:.1f}' cy='{6*s:.1f}' rx='{rx*0.55:.1f}' ry='{ry*0.5:.1f}' fill='{c2}'/>"
            f"<path d='M{-rx*0.72:.1f} {-ry*0.35:.1f} Q{-rx*0.45:.1f} {-ry*0.85:.1f} {rx*0.1:.1f} {-ry*0.78:.1f}' fill='none' stroke='{hl}' stroke-width='{10*s:.1f}' stroke-linecap='round'/>"
            "</g>")


def chispa(x, y, r, brillo=1.0):
    """Chispita de hierro: estrella de cuatro puntas plateada."""
    a, b = r, r * 0.32
    d = f"M{x:.1f} {y-a:.1f} L{x+b:.1f} {y-b:.1f} L{x+a:.1f} {y:.1f} L{x+b:.1f} {y+b:.1f} L{x:.1f} {y+a:.1f} L{x-b:.1f} {y+b:.1f} L{x-a:.1f} {y:.1f} L{x-b:.1f} {y-b:.1f} Z"
    return (f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r*1.3:.1f}' fill='#ffffff' opacity='{0.35*brillo:.2f}'/>"
            f"<path d='{d}' fill='{mix('#9aa6b4', '#f4f8ff', brillo)}' stroke='{INK}' stroke-width='3.5' stroke-linejoin='round'/>")


def heroe(t):
    """Glóbulo protagonista con cara: entra desde la izquierda y luego mira el clavo."""
    x = lerp(-180, 540, seg(t, 0, 2.2))
    y = 1460 + 10 * math.sin(t * 2.4)
    # tras la revelación se aparta abajo a la izquierda para dejar ver el clavo
    k = seg(t, 6.2, 7.6)
    x = lerp(x, 255, k); y = lerp(y, 1660, k)
    s = lerp(1.0, 0.95, k)
    rot = 4 * math.sin(t * 1.3)
    g = [globulo(x, y, s, rot)]
    blink = 0.12 if (t % 2.9) < 0.13 else 1.0
    look_x = lerp(0, 14, seg(t, 6.2, 7.2)); look_y = lerp(4, -16, seg(t, 6.2, 7.2))
    g.append(f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.3f})'>")
    for ex in (-48, 48):
        g.append(f"<ellipse cx='{ex}' cy='-18' rx='30' ry='{36*blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + look_x:.1f}' cy='{-14 + look_y:.1f}' r='15' fill='{INK}'/>"
                     f"<circle cx='{ex + look_x - 5:.1f}' cy='{-20 + look_y:.1f}' r='5.5' fill='#fff'/>")
    g.append("<ellipse cx='-88' cy='26' rx='17' ry='10' fill='#ff6f86' opacity='0.8'/><ellipse cx='88' cy='26' rx='17' ry='10' fill='#ff6f86' opacity='0.8'/>")
    wow = seg(t, 7.2, 7.6)
    if wow < 0.5:
        g.append(f"<path d='M-26 34 Q0 58 26 34' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='0' cy='44' rx='{lerp(10, 20, wow):.1f}' ry='{lerp(10, 24, wow):.1f}' fill='#7a1020' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    # chispas del héroe (siguen al cuerpo hasta que salen volando)
    return "".join(g), (x, y, s)


def clavo(t):
    k = rebote(t, REVELACION - 0.1, 0.6)
    if k <= 0:
        return ""
    wob = 3 * math.sin(t * 3)
    shine = ((t - REVELACION) * 0.9) % 1.6 - 0.3   # brillo que recorre el clavo
    sx = lerp(-250, 250, clamp(shine))
    return (f"<g transform='translate({NAIL_X},{NAIL_Y}) rotate({-14 + wob:.1f}) scale({1.1*k:.3f})'>"
            # sombra
            "<ellipse cx='10' cy='88' rx='280' ry='18' fill='#000' opacity='0.15'/>"
            # vástago
            f"<rect x='-235' y='-26' width='445' height='52' rx='6' fill='url(#metal)' stroke='{INK}' stroke-width='{LW}'/>"
            # punta
            f"<path d='M206 -26 L300 0 L206 26 Z' fill='url(#metal)' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            # estrías bajo la cabeza
            + "".join(f"<line x1='{-215 + i*16}' y1='-24' x2='{-223 + i*16}' y2='24' stroke='#7d8794' stroke-width='5'/>" for i in range(4))
            # cabeza
            + f"<rect x='-282' y='-74' width='50' height='148' rx='14' fill='url(#metal)' stroke='{INK}' stroke-width='{LW}'/>"
            # reflejos
            "<line x1='-200' y1='-12' x2='190' y2='-12' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='0.85'/>"
            "<line x1='-266' y1='-52' x2='-266' y2='40' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='0.8'/>"
            f"<ellipse cx='{sx:.1f}' cy='0' rx='34' ry='22' fill='#ffffff' opacity='0.55'/>"
            "</g>")


def frame(t):
    rev = seg(t, REVELACION - 0.15, REVELACION + 0.6)       # destello
    luz = seg(t, REVELACION - 0.2, 8.1)                       # todo se ilumina
    beat = max(0.0, math.sin(t * 2 * math.pi / 0.85)) ** 6    # latido
    top1 = mix("#ffd6cf", "#fff1e2", luz); top2 = mix("#ffb9b0", "#ffe0c4", luz)
    plasma1 = mix("#ffd9b8", "#fff0d6", luz); plasma2 = mix("#f7b79c", "#ffdcb4", luz)
    wall = mix("#d6404f", "#e85a64", luz); wall2 = mix("#b02c3d", "#c9404f", luz)
    defs = (f"<linearGradient id='tej' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top1}'/><stop offset='1' stop-color='{top2}'/></linearGradient>"
            f"<linearGradient id='plasma' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{plasma2}'/><stop offset='0.5' stop-color='{plasma1}'/><stop offset='1' stop-color='{plasma2}'/></linearGradient>"
            "<linearGradient id='metal' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#f5f8fc'/><stop offset='0.45' stop-color='#c3ccd6'/><stop offset='1' stop-color='#8893a1'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.95*rev:.3f}'/><stop offset='0.35' stop-color='#fff4c2' stop-opacity='{0.75*rev:.3f}'/><stop offset='1' stop-color='#ffd36b' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#tej)'/>"]
    z = 1 + 0.15 * seg(t, REVELACION - 0.1, 9.6)
    s.append(f"<g transform='translate({NAIL_X},{NAIL_Y}) scale({z:.4f}) translate({-NAIL_X},{-NAIL_Y})'>")
    # tejido de arriba: burbujas suaves
    for bx, by, br, ph in BOKEH:
        yy = by + 18 * math.sin(t * 0.8 + ph)
        s.append(f"<circle cx='{bx:.0f}' cy='{yy:.0f}' r='{br:.0f}' fill='#ffffff' opacity='{0.16 + 0.08*math.sin(t+ph):.2f}'/>")
    # vaso sanguíneo (pared que late un poco)
    e = 10 * beat
    s.append(f"<path d='M0 {1030 - e:.1f} Q270 {990 - e:.1f} 540 {1030 - e:.1f} T1080 {1030 - e:.1f} L1080 {1800 + e:.1f} Q810 {1840 + e:.1f} 540 {1800 + e:.1f} T0 {1800 + e:.1f} Z' fill='{wall}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 {1085 - e:.1f} Q270 {1050 - e:.1f} 540 {1085 - e:.1f} T1080 {1085 - e:.1f} L1080 {1755 + e:.1f} Q810 {1790 + e:.1f} 540 {1755 + e:.1f} T0 {1755 + e:.1f} Z' fill='url(#plasma)' stroke='{INK}' stroke-width='7'/>")
    # brillo de la pared y relleno de abajo
    s.append(f"<path d='M40 {1050 - e:.1f} Q270 {1015 - e:.1f} 500 {1048 - e:.1f}' fill='none' stroke='#ff9aa0' stroke-width='10' stroke-linecap='round' opacity='0.8'/>")
    s.append(f"<path d='M0 {1800 + e:.1f} Q270 {1840 + e:.1f} 540 {1800 + e:.1f} T1080 {1800 + e:.1f} L1080 1920 L0 1920 Z' fill='{mix('#ffb9b0', '#ffd6c4', luz)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 {1030 - e:.1f} Q270 {990 - e:.1f} 540 {1030 - e:.1f} T1080 {1030 - e:.1f}' fill='none' stroke='{wall2}' stroke-width='5' opacity='0'/>")
    # glóbulos del fondo
    for x0, y, sz, v in BACK:
        x = (x0 + v * t) % 1500 - 210
        s.append(globulo(x, y + 6 * math.sin(t + x0), sz, 10, alpha=0.75, pale=0.55))
    # plaquetas
    for x0, y, sz, v, ph in PLAQ:
        x = (x0 + v * t) % 1500 - 210
        s.append(f"<g transform='translate({x:.0f},{y:.0f}) rotate({(t*40 + ph*57) % 360:.0f}) scale({sz:.2f})'>"
                 f"<path d='M-22 -6 Q-10 -20 8 -14 Q24 -10 20 4 Q14 18 -4 14 Q-24 10 -22 -6 Z' fill='#ffe08a' stroke='{INK}' stroke-width='4'/></g>")
    # glóbulos que fluyen con sus chispas de hierro
    glint = seg(t, 2.4, 3.0)
    vuelo = []   # chispas en vuelo hacia el clavo
    for i, c in enumerate(CELLS):
        x, y = cell_pos(c, t)
        s.append(globulo(x, y, c[2], c[4]))
        for j, (dx, dy, ph) in enumerate(SPARK_OFF):
            px, py = x + dx * 150 * c[2], y + dy * 112 * c[2]
            sal = 5.0 + 0.12 * ((i * 3 + j) % 12)
            k = seg(t, sal, sal + 1.5)
            if k >= 1:
                continue
            br = glint * (0.55 + 0.45 * math.sin(t * 6 + ph * 7 + i))
            r = 19 * c[2] + 9 * glint
            if k > 0:
                vuelo.append((lerp(px, NAIL_X + (j - 1) * 120, k), lerp(py, NAIL_Y, k) - 120 * math.sin(math.pi * k) * (1 if i % 2 else -0.6), r * lerp(1, 1.4, k), 1.0, k))
            elif glint > 0:
                s.append(chispa(px, py, r, br))
    hero, (hx, hy, hs) = heroe(t)
    s.append(hero)
    for j, (dx, dy, ph) in enumerate(SPARK_OFF):
        px, py = hx + dx * 150 * hs, hy + (dy + 0.05) * 112 * hs - 40 * hs
        if j == 2:
            py = hy + 70 * hs
        sal = 5.3 + 0.25 * j
        k = seg(t, sal, sal + 1.5)
        if k >= 1:
            continue
        br = glint * (0.55 + 0.45 * math.sin(t * 6 + ph * 7))
        r = 18 + 8 * glint
        if k > 0:
            vuelo.append((lerp(px, NAIL_X, k), lerp(py, NAIL_Y, k) - 90 * math.sin(math.pi * k), r, 1.0, k))
        elif glint > 0 and j == 2:
            s.append(chispa(px, py, r, br))
    # estela y chispas volando
    for px, py, r, br, k in vuelo:
        s.append(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='{r*1.9:.1f}' fill='#fff7d6' opacity='0.35'/>")
        s.append(chispa(px, py, r, br))
    # remolino brillante donde se juntan (tensión)
    tens = seg(t, 5.6, 7.0) * (1 - seg(t, 7.3, 7.6))
    if tens > 0:
        for a in range(8):
            ang = a * 45 + t * 260
            rr = lerp(160, 60, seg(t, 5.6, 7.2))
            xx = NAIL_X + rr * math.cos(math.radians(ang)); yy = NAIL_Y + rr * 0.55 * math.sin(math.radians(ang))
            s.append(f"<circle cx='{xx:.1f}' cy='{yy:.1f}' r='{8*tens:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='3' opacity='{tens:.2f}'/>")
    # destello de la revelación
    if rev > 0:
        s.append(f"<circle cx='{NAIL_X}' cy='{NAIL_Y}' r='{lerp(150, 620, rev):.0f}' fill='url(#glow)'/>")
        rays = seg(t, REVELACION - 0.1, REVELACION + 0.5)
        for i, (ang, ln, wd) in enumerate(FLASH):
            a = ang + t * 0.25
            r0 = 170; r1 = r0 + ln * rays
            s.append(f"<line x1='{NAIL_X + r0*math.cos(a):.1f}' y1='{NAIL_Y + r0*0.8*math.sin(a):.1f}' x2='{NAIL_X + r1*math.cos(a):.1f}' y2='{NAIL_Y + r1*0.8*math.sin(a):.1f}' "
                     f"stroke='#fff3b0' stroke-width='{wd:.0f}' stroke-linecap='round' opacity='{0.75*(1 - 0.5*seg(t, 8.2, 10)):.2f}'/>")
    s.append(clavo(t))
    # brillitos alrededor del clavo al final
    if t > REVELACION + 0.3:
        for i in range(6):
            a = i * 60 + t * 50
            rr = 330 + 25 * math.sin(t * 3 + i)
            xx = NAIL_X + rr * math.cos(math.radians(a)); yy = NAIL_Y + rr * 0.42 * math.sin(math.radians(a))
            s.append(chispa(xx, yy, 14 + 5 * math.sin(t * 5 + i), 1.0))
    s.append("</g></svg>")
    return "".join(s)
