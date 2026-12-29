"""2026-12-29-c2 · Tierra y naturaleza: el eucalipto arcoíris (Eucalyptus deglupta).

Su corteza vieja se pela a tiras; debajo sale verde brillante y, al envejecer, pasa a verde
oscuro, morado, rojo y naranja: el tronco parece un arcoíris (Science Friday «Rainbow in a Tree»).
Protagonista: un eucalipto joven con cara (mitad de abajo). Arriba solo cielo tranquilo.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.0    # el tronco verde estalla en colores de arcoíris
MUSICA = 5

rng = np.random.default_rng(29)
NB = 10                                   # tiras de corteza
BX = [330 + i * 46 for i in range(NB + 1)]
ORDEN = list(rng.permutation(NB))
PEEL = {int(b): 2.3 + k * 0.42 for k, b in enumerate(ORDEN)}   # cuándo se pela cada tira (2,3-6,1 s)
ARCO = ["#f28c28", "#2f9e4f", "#8d5bc9", "#d8433f", "#4a7fd6", "#b5e23a",
        "#f28c28", "#8d5bc9", "#2f9e4f", "#d8433f"]
LEAVES = [(rng.uniform(150, 930), rng.uniform(0, 1), rng.uniform(0.8, 1.3), rng.uniform(0, 6.28)) for _ in range(9)]
MOTES = [(rng.uniform(0, W), rng.uniform(1000, 1900), rng.uniform(3, 6), rng.uniform(0, 6.28)) for _ in range(30)]
SPARK = [(rng.uniform(300, 780), rng.uniform(1150, 1750), rng.uniform(14, 28), rng.uniform(0, 6.28)) for _ in range(16)]
PILE = [(lerp(360, 720, (k + 0.5) / NB) + rng.uniform(-20, 20), rng.uniform(-14, 14)) for k in range(NB)]

TRUNK = ("M470 1160 C462 1350 440 1550 428 1690 Q410 1770 330 1808 L750 1808 "
         "Q670 1770 652 1690 C640 1550 618 1350 610 1160 Z")
Y0, Y1 = 1150, 1812


def edge(i, y):
    return BX[i] + 11 * math.sin(y / 85 + i * 1.7)


def band(i, ya, yb):
    ys = list(np.linspace(ya, yb, 12))
    pts = [(edge(i, y), y) for y in ys] + [(edge(i + 1, y), y) for y in reversed(ys)]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"


def bark_col(i):
    return ["#8c7a64", "#9a876d", "#806f5b"][i % 3]


def canopy(t, rev):
    sway = 2.2 * math.sin(t * 1.4)
    blobs = [(540, 1010, 215, 115), (370, 1075, 135, 92), (710, 1075, 135, 92),
             (455, 1115, 150, 80), (625, 1115, 150, 80), (540, 940, 120, 70)]
    g = [f"<g transform='rotate({sway:.2f} 540 1170)'>"]
    bc = mix("#7d6b55", "#c8692f", rev)
    for x2, y2 in ((395, 1065), (690, 1055), (540, 990)):
        g.append(f"<path d='M540 1180 Q{(540 + x2) / 2:.0f} {y2 + 60} {x2} {y2}' fill='none' stroke='{INK}' stroke-width='40' stroke-linecap='round'/>")
        g.append(f"<path d='M540 1180 Q{(540 + x2) / 2:.0f} {y2 + 60} {x2} {y2}' fill='none' stroke='{bc}' stroke-width='24' stroke-linecap='round'/>")
    for cx, cy, rx, ry in blobs:
        g.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' fill='{INK}' stroke='{INK}' stroke-width='{LW * 2}'/>")
    for cx, cy, rx, ry in blobs:
        g.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' fill='#3f9b3a'/>")
    for cx, cy, rx, ry in blobs:
        g.append(f"<ellipse cx='{cx - rx * 0.2:.0f}' cy='{cy - ry * 0.3:.0f}' rx='{rx * 0.55:.0f}' ry='{ry * 0.4:.0f}' fill='#62bf47'/>")
    # hojas largas de eucalipto colgando del borde
    for k, (lx, ly, a) in enumerate([(250, 1110, 20), (300, 1150, 10), (820, 1110, -20), (770, 1150, -8),
                                     (420, 1190, 6), (660, 1190, -6), (540, 1135, 0)]):
        aa = a + 6 * math.sin(t * 2.2 + k)
        g.append(f"<g transform='translate({lx},{ly}) rotate({aa:.1f})'>"
                 f"<path d='M0 0 Q16 40 0 92 Q-16 40 0 0 Z' fill='#4fae3f' stroke='{INK}' stroke-width='5'/>"
                 f"<line x1='0' y1='6' x2='0' y2='84' stroke='#2f7a2c' stroke-width='3'/></g>")
    g.append("</g>")
    return "".join(g)


def butterfly(t):
    x = 215 + 95 * math.sin(t * 0.9 + 0.6)
    y = 1420 + 120 * math.sin(t * 1.3)
    f = 0.25 + 0.75 * abs(math.sin(t * 16))
    wing = (f"<path d='M0 0 Q-60 -70 -78 -18 Q-80 20 0 6 Z' fill='#ffb627' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M0 4 Q-54 50 -30 66 Q-6 60 0 8 Z' fill='#ff7a2f' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='-46' cy='-22' r='9' fill='#fff6d8'/>")
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({12 * math.sin(t * 1.3):.1f})'>"
            f"<g transform='scale({f:.3f},1)'>{wing}</g><g transform='scale({-f:.3f},1)'>{wing}</g>"
            f"<ellipse cx='0' cy='10' rx='8' ry='30' fill='#3a2a22' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M-3 -18 Q-14 -40 -22 -44 M3 -18 Q14 -40 22 -44' stroke='{INK}' stroke-width='4' fill='none'/></g>")


def frame(t):
    rev = seg(t, REVELACION - 0.05, REVELACION + 0.6)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>", "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#6fc8f0', '#8fd6ff', rev)}'/>"
         f"<stop offset='0.6' stop-color='{mix('#bfe9fb', '#ffe9b8', rev)}'/><stop offset='1' stop-color='{mix('#e4f7ff', '#fff4d8', rev)}'/></linearGradient>",
         f"<radialGradient id='glow'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.9 * rev:.3f}'/>"
         f"<stop offset='0.5' stop-color='#ffe17a' stop-opacity='{0.45 * rev:.3f}'/><stop offset='1' stop-color='#ffd04a' stop-opacity='0'/></radialGradient>",
         f"<clipPath id='tr'><path d='{TRUNK}'/></clipPath>", "</defs>",
         "<rect width='1080' height='1920' fill='url(#sky)'/>"]
    # nubes tranquilas arriba
    for i, (cx, cy, sc) in enumerate([(260, 330, 1.3), (820, 560, 1.0), (520, 820, 0.8)]):
        dx = (t * (10 + 5 * i)) % 1500 - 300
        s.append(f"<g transform='translate({(cx + dx) % 1500 - 250:.0f},{cy}) scale({sc})' opacity='0.95'>"
                 f"<path d='M0 50 Q10 0 70 15 Q100 -30 160 5 Q220 -10 235 50 Z' fill='#ffffff' stroke='#9fd0e6' stroke-width='6' stroke-linejoin='round'/></g>")
    z = 1 + 0.025 * seg(t, 0, 7) + 0.14 * seg(t, REVELACION, REVELACION + 1.1)
    cx, cy = 540, 1470
    s.append(f"<g transform='translate({cx},{cy}) scale({z:.4f}) translate({-cx},{-cy})'>")
    # selva lejana
    s.append(f"<path d='M0 1250 Q120 1170 250 1230 Q380 1160 520 1225 Q680 1150 820 1220 Q960 1170 1080 1230 L1080 1920 L0 1920 Z' fill='#7cc58a' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M0 1380 Q160 1300 330 1370 Q520 1290 720 1365 Q900 1300 1080 1360 L1080 1920 L0 1920 Z' fill='#4f9e5c' stroke='{INK}' stroke-width='{LW}'/>")
    # árboles normales a los lados
    for tx, tw, ch in ((70, 70, 1180), (1010, 80, 1160)):
        s.append(f"<rect x='{tx - tw / 2}' y='{ch}' width='{tw}' height='700' fill='#8a7560' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<ellipse cx='{tx}' cy='{ch - 20}' rx='170' ry='110' fill='#2f7f3a' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<ellipse cx='{tx - 30}' cy='{ch - 50}' rx='90' ry='45' fill='#46a04a'/>")
    # halo y rayos de la revelación
    if rev > 0:
        s.append(f"<circle cx='540' cy='1420' r='{lerp(200, 620, rev):.0f}' fill='url(#glow)'/>")
        for k in range(12):
            a = k * 30 + t * 18
            s.append(f"<path d='M540 1420 L{540 + 900 * math.cos(math.radians(a - 4)):.0f} {1420 + 900 * math.sin(math.radians(a - 4)):.0f} "
                     f"L{540 + 900 * math.cos(math.radians(a + 4)):.0f} {1420 + 900 * math.sin(math.radians(a + 4)):.0f} Z' fill='#fff3b0' opacity='{0.28 * rev:.2f}'/>")
    # suelo
    s.append(f"<path d='M0 1740 Q270 1700 540 1745 T1080 1735 L1080 1920 L0 1920 Z' fill='#64b94a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append("<path d='M0 1840 Q300 1810 600 1850 T1080 1840 L1080 1920 L0 1920 Z' fill='#55a83f'/>")
    # helechos que se mecen
    for fx, fy, fl, sc in ((150, 1790, 1, 1.0), (930, 1790, -1, 1.1), (260, 1880, 1, 0.8), (820, 1885, -1, 0.85)):
        a = 4 * math.sin(t * 1.8 + fx)
        g = [f"<g transform='translate({fx},{fy}) scale({fl * sc},{sc}) rotate({a:.1f})'>"]
        for k, ang in enumerate((-60, -30, 0, 30, 60)):
            g.append(f"<path d='M0 0 Q{30 + ang:.0f} -120 {ang * 2.2:.0f} -190' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                     f"<path d='M0 0 Q{30 + ang:.0f} -120 {ang * 2.2:.0f} -190' fill='none' stroke='#3e9a38' stroke-width='8' stroke-linecap='round'/>")
        g.append("</g>")
        s.append("".join(g))
    # ---- protagonista: eucalipto arcoíris (crece desde el suelo al empezar) ----
    gs = 0.62 + 0.38 * ease(t / 1.1) + 0.05 * math.sin(math.pi * clamp(t / 1.3)) if t < 1.3 else 1.0
    pulse = 1 + 0.05 * math.sin(math.pi * seg(t, REVELACION, REVELACION + 0.6))
    sc = gs * pulse
    s.append(f"<g transform='translate(540,1808) scale({sc:.4f}) translate(-540,-1808)'>")
    s.append(f"<ellipse cx='540' cy='1815' rx='260' ry='26' fill='#000' opacity='0.18'/>")
    s.append(canopy(t, rev))
    s.append(f"<path d='{TRUNK}' fill='{INK}' stroke='{INK}' stroke-width='{LW * 2}' stroke-linejoin='round'/>")
    s.append("<g clip-path='url(#tr)'>")
    # capa joven: verde brillante que se vuelve arcoíris en la revelación
    for i in range(NB):
        base = "#b5e23a" if i % 2 == 0 else "#86d13c"
        k = seg(t, REVELACION - 0.05 + 0.04 * i, REVELACION + 0.55 + 0.04 * i)
        col = mix(base, ARCO[i], k)
        s.append(f"<path d='{band(i, Y0, Y1)}' fill='{col}'/>")
        xm = (BX[i] + BX[i + 1]) / 2
        s.append(f"<path d='M{xm:.0f} 1180 Q{xm + 10:.0f} 1450 {xm - 6:.0f} 1800' stroke='{mix('#d9f57a', '#ffffff', k)}' stroke-width='6' opacity='0.45' fill='none'/>")
    # capa vieja: tiras que se pelan de arriba abajo
    for i in range(NB):
        p = PEEL[i]
        k = seg(t, p, p + 0.75)
        if k >= 1:
            continue
        ya = lerp(Y0, Y1, k)
        s.append(f"<path d='{band(i, ya, Y1)}' fill='{bark_col(i)}' stroke='{INK}' stroke-width='4'/>")
        for yy in range(1230, 1780, 110):
            if yy > ya + 20:
                xx = edge(i, yy) + 22
                s.append(f"<path d='M{xx:.0f} {yy} q6 22 -2 40' stroke='#5e4e3e' stroke-width='5' fill='none'/>")
        if k > 0:
            xa, xb = edge(i, ya), edge(i + 1, ya)
            s.append(f"<ellipse cx='{(xa + xb) / 2:.1f}' cy='{ya:.1f}' rx='{(xb - xa) / 2 + 4:.1f}' ry='16' fill='#6e5c48' stroke='{INK}' stroke-width='5'/>")
            s.append(f"<ellipse cx='{(xa + xb) / 2:.1f}' cy='{ya - 4:.1f}' rx='{(xb - xa) / 2 - 8:.1f}' ry='6' fill='#a8957a'/>")
    s.append("</g>")
    s.append(f"<path d='{TRUNK}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cara
    blink = 0.12 if ((t + 1.2) % 2.9) < 0.13 else 1.0
    look_y = lerp(0, 10, seg(t, 2.4, 3.0)) * (1 - seg(t, 6.6, 7.0)) - 6 * seg(t, 6.8, 7.2)
    look_x = 4 * math.sin(t * 1.1)
    open_eye = 1 + 0.18 * rev
    for ex in (508, 572):
        s.append(f"<ellipse cx='{ex}' cy='1290' rx='{25 * open_eye:.1f}' ry='{30 * blink * open_eye:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            s.append(f"<circle cx='{ex + look_x:.1f}' cy='{1292 + look_y:.1f}' r='13' fill='{INK}'/>"
                     f"<circle cx='{ex + look_x - 4:.1f}' cy='{1286 + look_y:.1f}' r='5' fill='#fff'/>")
    s.append(f"<ellipse cx='488' cy='1338' rx='16' ry='9' fill='#ff8fa3' opacity='{0.4 + 0.5 * rev:.2f}'/>")
    s.append(f"<ellipse cx='592' cy='1338' rx='16' ry='9' fill='#ff8fa3' opacity='{0.4 + 0.5 * rev:.2f}'/>")
    if rev < 0.5:
        s.append(f"<path d='M522 1340 Q540 1356 558 1340' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        s.append(f"<ellipse cx='540' cy='1348' rx='16' ry='20' fill='#7a2a2a' stroke='{INK}' stroke-width='6'/>")
    s.append("</g>")
    # tiras caídas en el suelo (montón)
    for i in range(NB):
        p = PEEL[i] + 0.75
        if t < p - 0.45:
            continue
        k = seg(t, p - 0.45, p + 0.15)
        px, rot = PILE[i]
        x = lerp(edge(i, 1500) + 23, px, k)
        y = lerp(1560, 1828 + (i % 3) * 8, k)
        r = lerp(80, 90 + rot * 3, k)
        s.append(f"<g transform='translate({x:.1f},{y:.1f}) rotate({r:.1f})'>"
                 f"<rect x='-14' y='-40' width='28' height='80' rx='12' fill='{bark_col(i)}' stroke='{INK}' stroke-width='5'/>"
                 f"<line x1='-4' y1='-28' x2='-4' y2='28' stroke='#6a5846' stroke-width='4'/></g>")
    # hojas que caen
    for lx, ph, sp, rr in LEAVES:
        yy = 1120 + ((t * 90 * sp + ph * 700) % 720)
        xx = lx + 40 * math.sin(t * 2 * sp + rr)
        s.append(f"<g transform='translate({xx:.0f},{yy:.0f}) rotate({40 * math.sin(t * 3 + rr):.0f})'>"
                 f"<path d='M0 -22 Q10 0 0 22 Q-10 0 0 -22 Z' fill='#5cb846' stroke='{INK}' stroke-width='4'/></g>")
    s.append(butterfly(t))
    # brillos de la revelación
    if rev > 0:
        for sx, sy, sr, ph in SPARK:
            a = rev * (0.5 + 0.5 * math.sin(t * 7 + ph))
            r = sr * (0.6 + 0.4 * math.sin(t * 5 + ph))
            s.append(f"<path d='M{sx:.0f} {sy - r:.0f} Q{sx:.0f} {sy:.0f} {sx + r:.0f} {sy:.0f} Q{sx:.0f} {sy:.0f} {sx:.0f} {sy + r:.0f} "
                     f"Q{sx:.0f} {sy:.0f} {sx - r:.0f} {sy:.0f} Q{sx:.0f} {sy:.0f} {sx:.0f} {sy - r:.0f} Z' fill='#fffbe0' opacity='{a:.2f}'/>")
    for mx, my, mr, ph in MOTES:
        yy = (my - t * 25) % 900 + 1000
        s.append(f"<circle cx='{mx + 15 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{mr:.1f}' fill='#fffbe0' opacity='0.5'/>")
    s.append("</g></svg>")
    return "".join(s)
