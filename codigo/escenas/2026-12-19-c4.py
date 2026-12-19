"""2026-12-19-c4 · La ola de la bahía Lituya (Alaska, 1958): la más alta jamás documentada (524 m de altura en la ladera).

0-2,2 s  un barquito pesquero (ojos en las ventanas de la cabina) entra en la bahía tranquila.
2,2-4,3  terremoto: todo tiembla, caen piedrecitas, las gaviotas salen volando.
4,3-6,6  un trozo de montaña se desprende y cae al agua: gran salpicón y una ola que cruza la bahía
         y levanta al barco.
6,6      REVELACION: la ola trepa por la ladera de enfrente casi hasta la cima (destello + zoom).
7,5-10   el agua baja y deja la ladera pelada, sin árboles, hasta la "línea" a la que llegó.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 6.6   # la ola trepa por la montaña: golpe musical
MUSICA = 7

rng = np.random.default_rng(1958)
WATER = 1440

# ladera derecha (la que sube la ola)
RM = [(540, WATER), (640, 1300), (740, 1190), (840, 1105), (930, 1045), (1005, 1012), (1080, 1000), (1080, WATER)]
RM_PATH = "M" + " L".join(f"{x} {y}" for x, y in RM) + " Z"


def slope_y(x):
    pts = RM[:-1]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        if x1 <= x <= x2:
            return lerp(y1, y2, (x - x1) / (x2 - x1))
    return pts[-1][1]


TREES = []
for row in range(4):
    for x in range(600 + row * 17, 1080, 44):
        top = slope_y(x)
        base = top + 30 + row * 78 + rng.uniform(-10, 10)
        if base < WATER - 25:
            TREES.append((x + rng.uniform(-8, 8), base, rng.uniform(0.8, 1.15)))
TREES.sort(key=lambda p: p[1])

CLOUDS = [(150, 330, 1.1), (760, 560, 1.4), (420, 780, 0.9), (980, 250, 0.8)]
PEBBLES = [(rng.uniform(120, 380), rng.uniform(2.3, 4.6), rng.uniform(7, 14)) for _ in range(14)]
PEBBLES += [(rng.uniform(700, 1050), rng.uniform(2.4, 4.6), rng.uniform(6, 12)) for _ in range(10)]
DROPS = [(rng.uniform(-1, 1), rng.uniform(0.5, 1.0), rng.uniform(9, 20)) for _ in range(26)]


def runup(t):
    """Nivel (y) al que llega el agua en la ladera derecha."""
    up = seg(t, 6.45, 7.25)
    down = seg(t, 7.6, 8.9)
    return lerp(WATER, 1075, up) if t < 7.6 else lerp(1075, WATER, down)


def trim(t):
    """Línea más alta a la que ha llegado el agua (por debajo, sin árboles)."""
    return lerp(WATER + 20, 1075, seg(t, 6.45, 7.25))


def surface(x, t):
    """Altura de la superficie del agua en x."""
    calm = 5 * math.sin(x / 55 + t * 2.4)
    chop = (14 * seg(t, 2.4, 3.0) * (1 - seg(t, 4.0, 4.6)) + 16 * seg(t, 7.0, 7.6)) * math.sin(x / 38 - t * 7)
    xc = lerp(330, 760, seg(t, 5.45, 6.6))
    A = 290 * seg(t, 5.3, 5.8) * (1 - seg(t, 6.5, 7.1))
    hump = A * math.exp(-((x - xc) / 150) ** 2)
    return WATER + calm + chop - hump


def boat(t):
    """Barco pesquero original: casco rojo, cabina blanca con ventanas-ojo, mástil y varas de pesca."""
    bx = lerp(-180, 470, seg(t, 0, 2.2)) + lerp(0, 60, seg(t, 6.4, 8.5))
    by = surface(bx, t)
    d = (surface(bx + 40, t) - surface(bx - 40, t)) / 80
    ang = math.degrees(math.atan(d)) * 0.7 + 3 * math.sin(t * 2.2)
    fear = max(seg(t, 2.3, 2.6) * (1 - seg(t, 4.2, 4.6)), seg(t, 4.6, 5.0))
    eye = 1 + 0.35 * fear
    blink = 0.12 if (t % 2.7) < 0.13 and fear < 0.5 else 1.0
    look = lerp(0, -10, seg(t, 4.4, 5.0)) + lerp(0, 20, seg(t, 6.6, 7.4))
    g = [f"<g transform='translate({bx:.1f},{by - 6:.1f}) rotate({ang:.1f}) scale(1.25)'>"]
    g.append("<ellipse cx='0' cy='22' rx='170' ry='16' fill='#0d3b66' opacity='0.35'/>")
    # mástil y varas
    g.append(f"<line x1='-40' y1='-60' x2='-40' y2='-250' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
    g.append(f"<line x1='-40' y1='-60' x2='-40' y2='-250' stroke='#b9824a' stroke-width='5' stroke-linecap='round'/>")
    for sx in (-1, 1):
        g.append(f"<line x1='-40' y1='-210' x2='{-40 + sx * 150}' y2='-120' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M-40 -245 L5 -232 L-40 -219 Z' fill='#ffd23f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # cabina
    g.append(f"<rect x='-5' y='-130' width='120' height='100' rx='14' fill='#f7f3e8' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-15' y='-148' width='140' height='26' rx='8' fill='#2f7fc1' stroke='{INK}' stroke-width='7'/>")
    for ex in (25, 82):
        g.append(f"<circle cx='{ex}' cy='-80' r='{20 * eye:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<g transform='translate({ex + look * 0.4:.1f},-80) scale(1,{blink})'><circle r='{10 * (1 - 0.25 * fear):.1f}' fill='{INK}'/>"
                 f"<circle cx='-3' cy='-4' r='3.5' fill='#fff'/></g>")
    # casco
    g.append(f"<path d='M-160 -35 L170 -35 Q160 10 120 30 L-125 30 Q-150 5 -160 -35 Z' fill='#e63946' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-152 -14 L163 -14' stroke='#fff' stroke-width='9'/>")
    g.append(f"<path d='M-160 -35 L170 -35' stroke='{INK}' stroke-width='{LW}' stroke-linecap='round'/>")
    g.append(f"<circle cx='-100' cy='-60' r='18' fill='#ff9f1c' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    return "".join(g)


def tree(x, y, s, col):
    h = 70 * s; w = 30 * s
    return (f"<rect x='{x - 4 * s:.1f}' y='{y - 10:.1f}' width='{8 * s:.1f}' height='14' fill='#6b4226' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M{x:.1f} {y - h:.1f} L{x + w:.1f} {y - 8:.1f} L{x - w:.1f} {y - 8:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M{x:.1f} {y - h - 18 * s:.1f} L{x + w * 0.7:.1f} {y - h * 0.45:.1f} L{x - w * 0.7:.1f} {y - h * 0.45:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")


def frame(t):
    flash = seg(t, 6.55, 6.7) * (1 - seg(t, 6.75, 7.6))
    top = mix("#4f74bd", "#7fa6e0", flash); mid = mix("#9cc2e8", "#d8ecff", flash); low = mix("#f7d2a6", "#fff2dc", flash)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         "<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2f8fc4'/><stop offset='1' stop-color='#14507f'/></linearGradient>",
         "<linearGradient id='foam' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ffffff'/><stop offset='0.35' stop-color='#bfe6fb'/><stop offset='1' stop-color='#3b9fd6'/></linearGradient>",
         f"<clipPath id='rmc'><path d='{RM_PATH}'/></clipPath>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # nubes (fondo tranquilo)
    for i, (cx, cy, sc) in enumerate(CLOUDS):
        dx = (t * (8 + 3 * i)) % 1400 - 150
        s.append(f"<g transform='translate({(cx + dx) % 1350 - 200:.0f},{cy}) scale({sc})' opacity='0.9'>"
                 f"<path d='M0 40 Q15 0 60 10 Q85 -25 130 5 Q175 -10 190 40 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # cámara: temblor + zoom en la revelación
    amp = 11 * seg(t, 2.2, 2.5) * (1 - seg(t, 4.1, 4.5)) + 6 * seg(t, 4.3, 4.5) * (1 - seg(t, 5.6, 6.0)) + 18 * seg(t, 6.5, 6.65) * (1 - seg(t, 6.7, 7.6))
    dx = amp * math.sin(t * 53); dy = amp * 0.6 * math.cos(t * 61)
    z = 1 + 0.10 * seg(t, 6.5, 7.6)
    cx, cy = 760, 1300
    s.append(f"<g transform='translate({dx:.1f},{dy:.1f}) translate({cx},{cy}) scale({z:.4f}) translate({-cx},{-cy})'>")
    # montañas nevadas lejanas
    s.append(f"<path d='M-60 1200 L130 1010 L260 1110 L420 930 L560 1080 L690 960 L860 1100 L1000 1000 L1160 1150 L1160 1300 L-60 1300 Z' fill='#8fa9c9' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M372 985 L420 930 L470 990 L445 975 L420 995 L398 975 Z' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    s.append(f"<path d='M652 1000 L690 960 L735 1005 L712 995 L690 1012 L670 995 Z' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # acantilado izquierdo (de donde se desprende la roca)
    s.append(f"<path d='M-20 1010 L110 975 L215 1005 L320 1110 L380 1260 L430 1370 L470 {WATER + 10} L-20 {WATER + 10} Z' fill='#7d6a5c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M-20 1010 L110 975 L215 1005 L170 1030 L110 1010 L40 1040 L-20 1035 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for px, py in ((60, 1200), (150, 1290), (300, 1300), (90, 1110), (60, 1400), (250, 1410), (380, 1390)):
        s.append(f"{tree(px, py, 0.8, '#2d6a4f')}")
    # cicatriz que deja la roca al caer
    sc_k = seg(t, 4.3, 4.8)
    if sc_k > 0:
        s.append(f"<path d='M200 1010 L300 1095 L345 1180 L265 1165 L215 1080 Z' fill='#a5876c' opacity='{sc_k:.2f}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # el trozo de montaña
    fall = seg(t, 4.3, 5.5) ** 1.6 if t < 5.5 else 1.0
    wob = 3 * math.sin(t * 40) * seg(t, 2.4, 2.8) * (1 - seg(t, 4.2, 4.3))
    if t < 5.75:
        sx = lerp(0, 40, fall); sy = lerp(0, 460, fall); rot = lerp(0, 38, fall) + wob
        s.append(f"<g transform='translate({270 + sx:.1f},{1100 + sy:.1f}) rotate({rot:.1f})'>"
                 f"<path d='M-70 -95 L30 -10 L75 80 L-5 70 L-60 -10 Z' fill='#9a8676' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M-70 -95 L-20 -52 L-45 -40 L-62 -60 Z' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M-30 0 L25 40' stroke='{INK}' stroke-width='5'/></g>")
    # ladera derecha: hierba, tierra pelada bajo la línea, árboles, agua que trepa
    tr = trim(t)
    s.append(f"<path d='{RM_PATH}' fill='#5fa35a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<g clip-path='url(#rmc)'>")
    if tr < WATER:
        s.append(f"<rect x='540' y='{tr:.1f}' width='560' height='{WATER - tr + 20:.1f}' fill='#a7835a'/>")
        s.append(f"<path d='M540 {tr:.1f} L1100 {tr:.1f}' stroke='{INK}' stroke-width='5' stroke-dasharray='18 10'/>")
        for i in range(9):
            rx = 620 + i * 52; ry = tr + 40 + (i * 37) % 140
            if ry < WATER - 20 and ry > slope_y(rx) + 10:
                s.append(f"<ellipse cx='{rx}' cy='{ry:.0f}' rx='14' ry='8' fill='#8a6a48' stroke='{INK}' stroke-width='4'/>")
    for x, y, k in TREES:
        if y < tr:
            sway = 2 * math.sin(t * 2 + x)
            s.append(f"<g transform='rotate({sway:.1f} {x:.0f} {y:.0f})'>{tree(x, y, k, '#1f7a4d')}</g>")
    ry = runup(t)
    if ry < WATER - 2:
        s.append(f"<rect x='540' y='{ry:.1f}' width='560' height='{WATER - ry + 30:.1f}' fill='url(#foam)'/>")
        for i in range(16):
            fx = 560 + i * 34
            fy = ry + 6 * math.sin(i * 1.7 + t * 9)
            s.append(f"<circle cx='{fx}' cy='{fy:.1f}' r='{16 + 6 * math.sin(i + t * 7):.1f}' fill='#ffffff' stroke='{INK}' stroke-width='4'/>")
    s.append("</g>")
    s.append(f"<path d='{RM_PATH}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # piedrecitas que caen durante el terremoto
    for px, t0, pr in PEBBLES:
        k = (t - t0) / 0.9
        if 0 <= k <= 1:
            yy = (slope_y(px) if px > 600 else 1040) + 330 * k * k
            if yy < WATER:
                s.append(f"<circle cx='{px:.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#6c5a4e' stroke='{INK}' stroke-width='3'/>")
    # agua de la bahía
    xs = list(range(-40, 1121, 20))
    pts = " L".join(f"{x} {surface(x, t):.1f}" for x in xs)
    s.append(f"<path d='M-40 {H + 40} L{pts} L1120 {H + 40} Z' fill='url(#sea)' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i in range(7):
        wx = (i * 170 + t * 40) % 1200 - 60; wy = 1560 + (i * 67) % 330
        s.append(f"<path d='M{wx:.0f} {wy} q25 -14 50 0 q25 14 50 0' fill='none' stroke='#8fd0f2' stroke-width='6' stroke-linecap='round' opacity='0.8'/>")
    # cresta espumosa de la ola que cruza la bahía
    A = seg(t, 5.3, 5.8) * (1 - seg(t, 6.5, 7.1))
    if A > 0.05:
        xc = lerp(330, 760, seg(t, 5.45, 6.6))
        for i in range(7):
            fx = xc - 90 + i * 30
            fy = surface(fx, t) + 4
            s.append(f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='{14 * A + 4:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='4'/>")
    # salpicón al caer la roca
    sp = seg(t, 5.25, 5.6) * (1 - seg(t, 6.0, 6.8))
    if sp > 0.02:
        k = seg(t, 5.25, 6.3)
        for j, r in enumerate((70, 95, 80, 60)):
            ox = (-60, 0, 60, 10)[j]; oy = (-60, -170, -80, -260)[j] * k
            s.append(f"<circle cx='{300 + ox}' cy='{WATER + oy:.0f}' r='{r * sp:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
        for ux, uy, ur in DROPS:
            px = 300 + ux * 260 * k; py = WATER - uy * 420 * k + 300 * k * k
            if py < WATER:
                s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{ur * sp:.1f}' fill='#e8f7ff' stroke='{INK}' stroke-width='3'/>")
    # rocío en la revelación
    rv = seg(t, 6.5, 6.8) * (1 - seg(t, 7.4, 8.4))
    if rv > 0.02:
        for ux, uy, ur in DROPS:
            px = 820 + ux * 230; py = runup(t) - 40 - uy * 80 * seg(t, 6.5, 7.4)
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{ur * rv:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='3' opacity='0.95'/>")
    s.append(boat(t))
    # gaviotas: vuelan tranquilas y escapan con el terremoto
    for i, (gx, gy) in enumerate(((180, 1150), (330, 1090), (900, 1180))):
        esc = seg(t, 2.4 + i * 0.2, 4.2)
        x = gx + 40 * math.sin(t * 0.8 + i) + esc * (300 if i < 2 else 250) * (1 if i % 2 else -1)
        y = gy + 10 * math.sin(t * 1.3 + i) - esc * 260
        f = 14 * math.sin(t * (9 + 6 * esc) + i)
        s.append(f"<path d='M{x - 28:.0f} {y + f:.0f} Q{x - 12:.0f} {y - 14:.0f} {x:.0f} {y:.0f} Q{x + 12:.0f} {y - 14:.0f} {x + 28:.0f} {y + f:.0f}' "
                 f"fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")
    s.append("</g>")
    if flash > 0.01:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.45 * flash:.3f}'/>")
    s.append("</svg>")
    return "".join(s)
