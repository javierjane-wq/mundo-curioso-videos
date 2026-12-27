"""El pulpo tiene unos 500 millones de neuronas (como un perro) y más de dos tercios están en sus brazos
(y cuerpo), no en el cerebro; sus ventosas tocan, saborean y huelen.
Fuentes: OIST «Do octopuses' arms have a mind of their own?» (29-10-2020; ScienceDaily 11-11-2020);
Discover Magazine «How Do Octopuses Experience the World?» (26-11-2020).

Composición: agua tranquila arriba (logo y textos); fondo de arena con algas, rocas y corales en la mitad de
abajo. Un pulpo original, coral, sube desde abajo y se posa moviendo sus 8 brazos. En la tensión se encienden
unas chispitas en su cabeza y bajan por los brazos; en la revelación el agua se oscurece, los 8 brazos se
iluminan llenos de neuronas brillantes y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.1    # se iluminan los brazos: ¡dos tercios de sus neuronas!
MUSICA = 4

rng = np.random.default_rng(2020)
BUBBLES = [(rng.uniform(40, 1040), rng.uniform(0, 1), rng.uniform(6, 16), rng.uniform(60, 130)) for _ in range(26)]
SPECK = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 4.5), rng.uniform(0, 6.28)) for _ in range(40)]
SAND_DOTS = [(rng.uniform(0, W), rng.uniform(1760, 1910), rng.uniform(3, 7)) for _ in range(40)]
FISH = [(0.0, 1010, 1.0, "#ffd23f"), (3.5, 960, 0.8, "#7ee081"), (6.0, 1040, 0.9, "#ffd23f")]

CX = 540                # centro del pulpo
FLOOR = 1740            # línea de la arena
# brazos: (ángulo inicial en grados desde «hacia abajo», curvatura, largo, delante?)
ARMS = [(-78, -95, 430, False), (-50, -80, 450, False), (50, 80, 450, False), (78, 95, 430, False),
        (-62, -120, 400, True), (-22, -70, 380, True), (22, 70, 380, True), (62, 120, 400, True)]
BASES = [-110, -75, 75, 110, -80, -28, 28, 80]


def pos(t):
    """Desplazamiento vertical del pulpo: sube desde abajo y luego flota suave."""
    rise = lerp(330, 0, seg(t, 0, 1.8))
    return rise + 10 * math.sin(t * 2.2)


def arm_points(i, t, oy):
    a0, curl, L, _ = ARMS[i]
    bx = CX + BASES[i]; by = 1395 + oy + (8 if ARMS[i][3] else -10)
    pts = []
    ang = math.radians(a0)
    n = 22
    x, y = bx, by
    for k in range(n + 1):
        s = k / n
        wave = 0.55 * math.sin(t * 2.6 + s * 5 + i * 1.3) * s
        a = math.radians(a0 + curl * s * s) + wave
        pts.append((x, y, s))
        x += math.sin(a) * L / n
        y += math.cos(a) * L / n
        # no atraviesan la arena
        y = min(y, FLOOR + 90)
    return pts


def arm_shape(pts, w0=40, w1=7):
    left, right = [], []
    for k, (x, y, s) in enumerate(pts):
        x2, y2, _ = pts[min(k + 1, len(pts) - 1)]
        x1, y1, _ = pts[max(k - 1, 0)]
        dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        w = lerp(w0, w1, s)
        left.append((x + nx * w, y + ny * w)); right.append((x - nx * w, y - ny * w))
    poly = left + right[::-1]
    return "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in poly) + " Z", left, right


def octopus(t, glow_head, glow_arm, reveal):
    oy = pos(t)
    body = mix("#ff7a59", "#ff8f6b", reveal)
    dark = mix("#d9533a", "#e86a4c", reveal)
    sucker = "#ffd9c2"
    g = []
    # sombra en la arena
    g.append(f"<ellipse cx='{CX}' cy='{FLOOR + 40}' rx='{lerp(160, 360, seg(t, 0.6, 1.8)):.0f}' ry='34' fill='#000' opacity='0.18'/>")
    arms = [arm_points(i, t, oy) for i in range(8)]
    order = [0, 1, 2, 3, 4, 5, 6, 7]
    for i in order:
        pts = arms[i]
        d, left, right = arm_shape(pts)
        fill = dark if not ARMS[i][3] else body
        g.append(f"<path d='{d}' fill='{fill}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        # ventosas por la cara de dentro
        side = right if ARMS[i][0] < 0 else left
        for k in range(3, len(pts) - 2, 2):
            x, y, s = pts[k]; ex, ey = side[k]
            sx, sy = lerp(x, ex, 0.55), lerp(y, ey, 0.55)
            r = lerp(13, 4, s)
            g.append(f"<circle cx='{sx:.1f}' cy='{sy:.1f}' r='{r:.1f}' fill='{sucker}' stroke='{INK}' stroke-width='4'/>")
        # neuronas: puntos brillantes a lo largo del brazo
        if glow_arm > 0:
            line = " L".join(f"{x:.1f} {y:.1f}" for x, y, s in pts[1:])
            reach = glow_arm
            vis = [(x, y, s) for x, y, s in pts[1::2] if s <= reach + 0.02]
            if len(vis) > 1:
                g.append(f"<path d='M{' L'.join(f'{x:.1f} {y:.1f}' for x, y, s in vis)}' fill='none' stroke='#fff6a8' "
                         f"stroke-width='{lerp(5, 9, reveal):.1f}' stroke-linecap='round' opacity='{0.55 + 0.4 * reveal:.2f}'/>")
            for k, (x, y, s) in enumerate(vis):
                tw = 0.75 + 0.25 * math.sin(t * 9 + k * 1.7 + i)
                r = lerp(10, 5, s) * (1 + 0.9 * reveal) * tw
                g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r * 2.6:.1f}' fill='url(#neuro)'/>")
                g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='#fffbe0'/>")
    # cabeza (manto) y cara
    br = 1 + 0.035 * math.sin(t * 3.1)          # respira
    hy = 1205 + oy
    g.append(f"<g transform='translate({CX},{hy:.1f}) scale({1 / br:.3f},{br:.3f})'>")
    g.append(f"<path d='M-150 190 C-210 120 -200 -40 -150 -120 C-100 -200 100 -200 150 -120 C200 -40 210 120 150 190 Z' "
             f"fill='{body}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # manchitas
    for sx, sy, sr in ((-80, -90, 22), (70, -120, 16), (100, -40, 26), (-110, 0, 14), (20, -150, 12)):
        g.append(f"<ellipse cx='{sx}' cy='{sy}' rx='{sr}' ry='{sr * 0.8:.1f}' fill='{dark}' opacity='0.75'/>")
    # brillo
    g.append("<path d='M-110 -110 C-90 -150 -50 -168 -10 -170' fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.55'/>")
    # cerebro: unas pocas neuronas en la cabeza
    if glow_head > 0:
        g.append(f"<ellipse cx='0' cy='-40' rx='{70 * glow_head:.0f}' ry='{50 * glow_head:.0f}' fill='url(#neuro)' opacity='{0.8 * glow_head:.2f}'/>")
        for k, (nx, ny) in enumerate(((-30, -60), (20, -70), (40, -30), (-10, -20), (-45, -25))):
            tw = 0.6 + 0.4 * math.sin(t * 8 + k * 2)
            g.append(f"<circle cx='{nx}' cy='{ny}' r='{7 * glow_head * tw:.1f}' fill='#fffbe0'/>")
    g.append("</g>")
    # sifón (tubito lateral)
    g.append(f"<path d='M{CX + 120} {hy + 120:.1f} q 60 -6 76 26 q -40 10 -70 6 z' fill='{dark}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # ojos
    ey = hy + 120
    blink = 1.0 if ((t + 1.2) % 2.7) > 0.14 else 0.12
    look = lerp(0, 14, seg(t, 7.0, 7.5))
    for ex in (-70, 70):
        g.append(f"<ellipse cx='{CX + ex}' cy='{ey:.1f}' rx='46' ry='{52 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='7'/>")
        if blink > 0.5:
            pr = lerp(22, 26, reveal)
            g.append(f"<circle cx='{CX + ex * 0.92:.1f}' cy='{ey + 8 + look:.1f}' r='{pr:.1f}' fill='{INK}'/>")
            g.append(f"<circle cx='{CX + ex * 0.92 - 8:.1f}' cy='{ey - 2 + look:.1f}' r='8' fill='#fff'/>")
        # párpado superior
        g.append(f"<path d='M{CX + ex - 50} {ey - 40:.1f} Q{CX + ex} {ey - 70:.1f} {CX + ex + 50} {ey - 40:.1f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # boca: sonrisa que se abre de sorpresa en la revelación
    my = ey + 70
    if reveal < 0.5:
        g.append(f"<path d='M{CX - 26} {my:.1f} Q{CX} {my + 22:.1f} {CX + 26} {my:.1f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='{CX}' cy='{my + 8:.1f}' rx='18' ry='22' fill='#8a2a2a' stroke='{INK}' stroke-width='7'/>")
    # mejillas
    for ex in (-118, 118):
        g.append(f"<ellipse cx='{CX + ex}' cy='{ey + 52:.1f}' rx='22' ry='12' fill='#ff4f6d' opacity='0.45'/>")
    return "".join(g)


def seaweed(x, base, h, t, ph, col):
    pts = []
    for k in range(9):
        s = k / 8
        pts.append((x + 30 * math.sin(t * 1.8 + ph + s * 3) * s, base - h * s))
    d = "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts)
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='34' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{col}' stroke-width='18' stroke-linecap='round' stroke-linejoin='round'/>")


def fish(x, y, sc, col, t):
    flap = 8 * math.sin(t * 12)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sc})'>"
            f"<path d='M-40 0 L-70 {-22 + flap:.1f} L-70 {22 + flap:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='0' rx='48' ry='28' fill='{col}' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='24' cy='-6' r='7' fill='{INK}'/><circle cx='22' cy='-8' r='2.5' fill='#fff'/></g>")


def frame(t):
    reveal = seg(t, REVELACION - 0.15, REVELACION + 0.5)
    glow_head = seg(t, 5.0, 5.8)
    glow_arm = seg(t, 5.9, REVELACION)            # las chispas bajan por los brazos
    dark = seg(t, 5.8, REVELACION + 0.3)
    top = mix("#5fd3ee", "#123a6b", dark); mid = mix("#22a6cf", "#0c2d58", dark); low = mix("#127aa8", "#081f42", dark)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>", "<defs>",
         f"<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         "<radialGradient id='neuro'><stop offset='0' stop-color='#fff7b0' stop-opacity='0.95'/><stop offset='0.4' stop-color='#ffd23f' stop-opacity='0.55'/><stop offset='1' stop-color='#ffb000' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#ffe98a' stop-opacity='{0.55 * reveal:.3f}'/><stop offset='0.5' stop-color='#46d1ff' stop-opacity='{0.25 * reveal:.3f}'/><stop offset='1' stop-color='#46d1ff' stop-opacity='0'/></radialGradient>",
         "<linearGradient id='ray' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ffffff' stop-opacity='0.35'/><stop offset='1' stop-color='#ffffff' stop-opacity='0'/></linearGradient>",
         "</defs>", "<rect width='1080' height='1920' fill='url(#sea)'/>"]
    # rayos de luz desde la superficie (se apagan al oscurecer)
    ra = 1 - 0.8 * dark
    for k, (x0, wdt) in enumerate(((120, 90), (380, 70), (640, 110), (900, 80))):
        sw = 40 * math.sin(t * 0.8 + k)
        s.append(f"<path d='M{x0} 0 L{x0 + wdt} 0 L{x0 + wdt + 160 + sw:.0f} 1700 L{x0 + 40 + sw:.0f} 1700 Z' fill='url(#ray)' opacity='{0.5 * ra:.2f}'/>")
    # motitas flotando
    for px, py, pr, ph in SPECK:
        yy = (py - t * 25) % H
        s.append(f"<circle cx='{px + 12 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#e8fbff' opacity='0.35'/>")
    z = 1 + 0.14 * seg(t, REVELACION - 0.1, 9.6)
    s.append(f"<g transform='translate(540,1420) scale({z:.4f}) translate(-540,-1420)'>")
    # rocas lejanas
    far = mix("#2f8fb0", "#123a5e", dark)
    s.append(f"<path d='M0 1640 Q120 1520 260 1600 Q360 1540 430 1620 L430 1760 L0 1760 Z' fill='{far}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M700 1620 Q820 1500 940 1580 Q1020 1540 1080 1590 L1080 1760 L700 1760 Z' fill='{far}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # peces que cruzan
    for t0, fy, sc, col in FISH:
        fx = ((t + t0) * 150) % 1500 - 200
        s.append(fish(fx, fy + 14 * math.sin(t * 2 + t0), sc, col, t))
    # algas al fondo
    s.append(seaweed(90, 1760, 380, t, 0.0, "#3fbf6a"))
    s.append(seaweed(170, 1760, 280, t, 1.3, "#5fd47f"))
    s.append(seaweed(930, 1760, 340, t, 2.1, "#3fbf6a"))
    s.append(seaweed(1010, 1760, 420, t, 0.7, "#5fd47f"))
    # arena
    sand = mix("#f6d68a", "#7a6a48", dark * 0.7)
    s.append(f"<path d='M0 1740 Q270 1700 540 1735 T1080 1725 L1080 1920 L0 1920 Z' fill='{sand}' stroke='{INK}' stroke-width='{LW}'/>")
    for dx, dy, dr in SAND_DOTS:
        s.append(f"<circle cx='{dx:.0f}' cy='{dy:.0f}' r='{dr:.1f}' fill='{mix('#d9b061', '#5e5034', dark * 0.7)}'/>")
    # coral y concha
    coral = mix("#ff5d8f", "#a83a63", dark * 0.6)
    s.append(f"<g transform='translate(240,1790)'><path d='M0 0 L0 -90 M0 -50 L-40 -110 M0 -60 L40 -120 M-40 -110 L-60 -150 M40 -120 L60 -160' "
             f"stroke='{INK}' stroke-width='30' stroke-linecap='round' fill='none'/><path d='M0 0 L0 -90 M0 -50 L-40 -110 M0 -60 L40 -120 M-40 -110 L-60 -150 M40 -120 L60 -160' "
             f"stroke='{coral}' stroke-width='16' stroke-linecap='round' fill='none'/></g>")
    s.append(f"<g transform='translate(860,1830)'><path d='M-46 0 Q-50 -60 0 -70 Q50 -60 46 0 Z' fill='#ffe0c2' stroke='{INK}' stroke-width='7'/>"
             f"<path d='M0 -66 L0 0 M-24 -58 L-14 0 M24 -58 L14 0' stroke='{INK}' stroke-width='5'/></g>")
    # halo de la revelación detrás del pulpo
    if reveal > 0:
        s.append(f"<circle cx='540' cy='1450' r='{lerp(300, 700, reveal):.0f}' fill='url(#halo)'/>")
    s.append(octopus(t, glow_head, glow_arm, reveal))
    # burbujas que suben
    for bx, ph, br, sp in BUBBLES:
        yy = 1800 - ((t * sp + ph * 900) % 900)
        s.append(f"<circle cx='{bx + 10 * math.sin(t * 2 + ph * 6):.0f}' cy='{yy:.0f}' r='{br:.1f}' fill='none' stroke='#e8fbff' stroke-width='4' opacity='0.7'/>")
    # burbujitas del sifón
    for k in range(4):
        q = (t * 0.9 + k * 0.25) % 1
        oy = pos(t)
        s.append(f"<circle cx='{CX + 200 + 30 * q:.0f}' cy='{1340 + oy - 260 * q:.0f}' r='{6 + 6 * q:.1f}' fill='none' stroke='#e8fbff' stroke-width='4' opacity='{0.9 * (1 - q):.2f}'/>")
    s.append("</g></svg>")
    return "".join(s)
