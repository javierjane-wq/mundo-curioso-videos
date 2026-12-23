"""Pelícano: la bolsa de su pico puede guardar unos 11 litros (3 galones) de agua.

Un pelícano blanco (original) entra nadando en un lago; mete el pico en el agua para pescar; la
bolsa de debajo del pico empieza a llenarse y a pesar; en la REVELACION la bolsa se hincha como
un globo enorme lleno de agua y peces, con destello de luz dorada y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.9   # la bolsa se hincha al máximo: golpe musical
MUSICA = 7

WL = 1500           # línea de flotación del pelícano (y en pantalla)
S = 1.2             # escala del pelícano
rng = np.random.default_rng(23)
WAVES = [(rng.uniform(0, W), rng.uniform(1270, 1900), rng.uniform(30, 70), rng.uniform(0, 6.28)) for _ in range(26)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(170, 330), rng.uniform(9, 17)) for _ in range(16)]
FISH = [(rng.uniform(0, W), y, s, sp, c) for y, s, sp, c in
        [(1640, 0.9, 70, "#ffb238"), (1730, 1.1, -55, "#ff7f50"), (1820, 0.8, 85, "#ffd447"),
         (1880, 1.0, -65, "#7ad0a6"), (1690, 0.7, 95, "#ff9bb3")]]
CLOUDS = [(160, 330, 1.2), (760, 520, 1.0), (420, 760, 0.8), (980, 240, 0.7)]


def rot(x, y, a):
    r = math.radians(a)
    return x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)


def pose(t):
    """Posición del pelícano, cabeza (local), ángulo del pico y llenado de la bolsa."""
    px = lerp(-120, 290, seg(t, 0, 2.2))
    bob = 7 * math.sin(t * 2.6)
    dip = seg(t, 2.5, 3.3) * (1 - seg(t, 4.7, 6.4))       # 1 = pico dentro del agua
    rev = seg(t, REVELACION - 0.1, REVELACION + 0.5)
    hx = lerp(170, 300, dip) + lerp(0, 10, rev)
    hy = lerp(-330, -150, dip) + lerp(0, -40, rev) + 4 * math.sin(t * 3.1)
    ang = lerp(8, 68, dip) + lerp(0, 6, rev)
    # tensión: tirones al subir con la bolsa pesada
    if 5.0 < t < REVELACION:
        ang += 4 * math.sin(t * 17) * seg(t, 5.2, 6.0)
    fill = 0.08 + 0.27 * seg(t, 3.2, 4.8) + 0.25 * seg(t, 4.9, 6.7)
    if t >= REVELACION:
        fill = 0.6 + 0.4 * min(1.06, rebote(t, REVELACION, 0.7))
    fill += 0.015 * math.sin(t * 9) * (t > REVELACION + 0.7)
    return px, WL + bob, hx, hy, ang, fill, dip, rev


def fish_shape(x, y, s, col, facing=1, wig=0.0):
    f = facing
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * f:.3f},{s:.3f})'>"
            f"<path d='M-40 0 L-62 -18 L-58 0 L-62 18 Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round' transform='rotate({wig:.1f} -40 0)'/>"
            f"<ellipse cx='0' cy='0' rx='42' ry='22' fill='{col}' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-8 -20 Q4 -34 18 -20' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='22' cy='-5' r='6' fill='#fff' stroke='{INK}' stroke-width='3'/><circle cx='24' cy='-5' r='3' fill='{INK}'/></g>")


def pelican(t):
    px, py, hx, hy, ang, fill, dip, rev = pose(t)
    blink = 0.12 if ((t + 1.0) % 2.7) < 0.12 else 1.0
    g = [f"<g transform='translate({px:.1f},{py:.1f}) scale({S})'>"]
    # patas palmeadas remando bajo el agua
    for k, ph in ((-30, 0.0), (40, 0.5)):
        sw = 22 * math.sin(t * 7 + ph * 6.28)
        g.append(f"<g transform='translate({k},40) rotate({sw:.1f})'>"
                 f"<line x1='0' y1='0' x2='0' y2='70' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
                 f"<line x1='0' y1='0' x2='0' y2='70' stroke='#f59a3c' stroke-width='8' stroke-linecap='round'/>"
                 f"<path d='M0 66 L-34 100 L0 92 L34 100 Z' fill='#f59a3c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # cuello (capa de contorno + capa blanca, sin costuras con la cabeza)
    neck = f"M110 -80 C175 -130 {hx - 40:.1f} {hy + 150:.1f} {hx - 12:.1f} {hy + 18:.1f}"
    g.append(f"<path d='{neck}' fill='none' stroke='{INK}' stroke-width='{70 + 2 * LW}' stroke-linecap='round'/>")
    g.append(f"<circle cx='{hx:.1f}' cy='{hy:.1f}' r='{58 + LW:.1f}' fill='{INK}'/>")
    # cola
    g.append(f"<path d='M-185 -60 L-262 -92 L-250 -40 L-190 -20 Z' fill='#f4f6f8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cuerpo
    body = "M-200 -40 C-190 -150 10 -185 130 -125 C205 -88 215 -20 180 0 C150 55 -150 55 -200 -40 Z"
    g.append(f"<path d='{body}' fill='#ffffff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='{neck}' fill='none' stroke='#ffffff' stroke-width='70' stroke-linecap='round'/>")
    # ala plegada con plumas negras detrás
    flap = 4 * math.sin(t * 3.3)
    g.append(f"<g transform='rotate({flap:.1f} 80 -100)'>"
             f"<path d='M-150 -78 L-250 -120 L-232 -86 L-262 -76 L-200 -52 Z' fill='#1f1f26' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M-160 -70 C-110 -150 40 -160 120 -108 C70 -62 -60 -42 -160 -70 Z' fill='#eef1f5' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M-110 -88 C-60 -112 10 -118 60 -104' fill='none' stroke='#c9d2dc' stroke-width='6' stroke-linecap='round'/>"
             f"<path d='M-150 -74 L-188 -84 M-140 -66 L-180 -66' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")
    # cabeza
    g.append(f"<circle cx='{hx:.1f}' cy='{hy:.1f}' r='58' fill='#ffffff'/>")
    g.append(f"<path d='M{hx - 40:.1f} {hy - 40:.1f} q-30 -18 -44 4 q22 -2 30 14 Z' fill='#fff7d6' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # pico y bolsa (giran con la cabeza)
    g.append(f"<g transform='translate({hx:.1f},{hy:.1f}) rotate({ang:.1f})'>")
    dep = 26 + fill * 300
    pouch = (f"M24 12 L300 12 C292 {12 + dep * 0.55:.1f} 210 {14 + dep:.1f} 130 {14 + dep:.1f} "
             f"C70 {14 + dep:.1f} 26 {12 + dep * 0.75:.1f} 24 12 Z")
    pcol = mix("#f7b267", "#f9c98a", fill)
    g.append(f"<path d='{pouch}' fill='{pcol}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    if fill > 0.2:
        a = clamp((fill - 0.2) / 0.3)
        sur = 12 + dep * 0.35 + 6 * math.sin(t * 6)
        inner = (f"M40 {sur:.1f} Q170 {sur + 8 * math.sin(t * 5):.1f} 285 {sur:.1f} C278 {12 + dep * 0.5:.1f} 205 {8 + dep:.1f} 130 {8 + dep:.1f} "
                 f"C78 {8 + dep:.1f} 42 {12 + dep * 0.65:.1f} 40 {sur:.1f} Z")
        g.append(f"<path d='{inner}' fill='#5fc3ec' opacity='{0.75 * a:.2f}'/>")
        if fill > 0.45:
            b = clamp((fill - 0.45) / 0.25)
            for i, (fx, fy, fs, fc) in enumerate(((110, 0.62, 0.75, "#ffb238"), (200, 0.55, 0.65, "#ff7f50"), (160, 0.82, 0.6, "#ffd447"))):
                xx = fx + 14 * math.sin(t * 2 + i * 2)
                g.append(f"<g opacity='{b:.2f}'>" + fish_shape(xx, 12 + dep * fy, fs, fc, 1 if i % 2 == 0 else -1, 15 * math.sin(t * 9 + i)) + "</g>")
        # brillo de la bolsa
        g.append(f"<path d='M70 {24 + dep * 0.3:.1f} Q90 {20 + dep * 0.65:.1f} 140 {8 + dep * 0.85:.1f}' fill='none' stroke='#ffffff' stroke-width='12' stroke-linecap='round' opacity='{0.55 * a:.2f}'/>")
    # mandíbula superior con gancho
    g.append(f"<path d='M14 -26 C120 -30 250 -24 318 -14 C342 -10 352 6 340 22 C334 10 326 8 314 10 L26 14 Z' fill='#f58a2a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M60 -8 L300 -4' stroke='#c9631a' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    # ojo con anillo amarillo
    ex, ey = hx + 6, hy - 14
    g.append(f"<circle cx='{ex:.1f}' cy='{ey:.1f}' r='24' fill='#ffd447' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<g transform='translate({ex:.1f},{ey:.1f}) scale(1,{blink})'><circle r='15' fill='#ffffff' stroke='{INK}' stroke-width='4'/>"
             f"<circle cx='4' cy='1' r='9' fill='{INK}'/><circle cx='1' cy='-3' r='3.5' fill='#fff'/></g>")
    g.append("</g>")
    # punta del pico en pantalla (para salpicaduras) y centro de la bolsa
    tx, ty = rot(330, 10, ang)
    cx, cy = rot(150, 14 + (26 + fill * 300) * 0.6, ang)
    return "".join(g), (px + S * (hx + tx), py + S * (hy + ty)), (px + S * (hx + cx), py + S * (hy + cy)), fill, dip, rev


def frame(t):
    pel, tip, pc, fill, dip, rev = pelican(t)
    gold = seg(t, REVELACION - 0.1, REVELACION + 0.8)
    top = mix("#6cc6f2", "#7fb8f0", gold); mid = mix("#a9e1fa", "#ffd9a0", gold); low = mix("#d9f4ff", "#fff0c8", gold)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#5cc0e6', '#6cc8e2', gold)}'/><stop offset='1' stop-color='{mix('#1d6fa8', '#2a7fae', gold)}'/></linearGradient>",
         f"<radialGradient id='burst'><stop offset='0' stop-color='#fff8d0' stop-opacity='{0.95 * gold:.3f}'/><stop offset='0.45' stop-color='#ffd86b' stop-opacity='{0.55 * gold:.3f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.2 * seg(t, REVELACION - 0.2, 9.6)
    s.append(f"<g transform='translate({pc[0]:.1f},{pc[1]:.1f}) scale({z:.4f}) translate({-pc[0]:.1f},{-pc[1]:.1f})'>")
    # sol y nubes lejanas
    s.append(f"<circle cx='880' cy='620' r='{95 + 4 * math.sin(t * 2):.1f}' fill='#fff3b0' stroke='#ffd166' stroke-width='10' opacity='0.95'/>")
    for i, (cx, cy, sc) in enumerate(CLOUDS):
        dx = (cx + t * 16 * (1 + 0.3 * i)) % 1400 - 200
        s.append(f"<g transform='translate({dx:.0f},{cy}) scale({sc})' opacity='0.9'>"
                 f"<path d='M0 40 Q10 -10 70 0 Q100 -45 160 -8 Q215 -20 230 40 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # orilla lejana
    s.append(f"<path d='M0 1210 Q140 1130 300 1185 Q460 1110 640 1180 Q820 1125 1080 1190 L1080 1290 L0 1290 Z' fill='#5fb36b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M0 1245 Q260 1215 520 1240 T1080 1235 L1080 1290 L0 1290 Z' fill='#3f9a57' stroke='{INK}' stroke-width='6'/>")
    # agua
    s.append(f"<rect x='0' y='1270' width='{W}' height='{H - 1270}' fill='url(#sea)'/>")
    s.append(f"<line x1='0' y1='1270' x2='{W}' y2='1270' stroke='{INK}' stroke-width='{LW}'/>")
    for wx, wy, wl, ph in WAVES:
        if wy > WL - 20: continue
        x = (wx + t * 25) % (W + 200) - 100
        s.append(f"<path d='M{x:.0f} {wy:.0f} q{wl / 2:.0f} {-10 - 4 * math.sin(t * 3 + ph):.1f} {wl:.0f} 0' fill='none' stroke='#e8f8ff' stroke-width='6' stroke-linecap='round' opacity='0.8'/>")
    # destello de la revelación detrás del pelícano
    if gold > 0:
        s.append(f"<circle cx='{pc[0]:.1f}' cy='{pc[1]:.1f}' r='{lerp(150, 560, gold):.0f}' fill='url(#burst)'/>")
        for k in range(12):
            a = k * 30 + t * 25
            r1, r2 = 230, lerp(240, 560, gold)
            x1, y1 = pc[0] + r1 * math.cos(math.radians(a)), pc[1] + r1 * math.sin(math.radians(a))
            x2, y2 = pc[0] + r2 * math.cos(math.radians(a)), pc[1] + r2 * math.sin(math.radians(a))
            s.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#fff3b0' stroke-width='16' stroke-linecap='round' opacity='{0.6 * gold:.2f}'/>")
    # ondas alrededor del pelícano
    px = lerp(-120, 290, seg(t, 0, 2.2))
    for k in range(3):
        ph = (t * 0.7 + k / 3) % 1
        s.append(f"<ellipse cx='{px:.0f}' cy='{WL + 8}' rx='{280 + 180 * ph:.0f}' ry='{24 + 14 * ph:.0f}' fill='none' stroke='#e8f8ff' stroke-width='6' opacity='{0.7 * (1 - ph):.2f}'/>")
    s.append(pel)
    # agua por delante (lo que está bajo la línea de flotación queda sumergido)
    s.append(f"<rect x='-200' y='{WL + 6}' width='{W + 400}' height='{H - WL + 200}' fill='#2f8cc4' opacity='0.55'/>")
    s.append(f"<path d='M-200 {WL + 6} " + " ".join(f"Q{x + 45:.0f} {WL + 6 + 10 * math.sin(t * 4 + x * 0.02):.1f} {x + 90:.0f} {WL + 6}" for x in range(-200, W + 200, 90)) +
             f"' fill='none' stroke='#e8f8ff' stroke-width='7' stroke-linecap='round' opacity='0.85'/>")
    # peces bajo el agua
    for i, (fx, fy, fs, sp, fc) in enumerate(FISH):
        x = (fx + sp * t) % (W + 240) - 120
        s.append(f"<g opacity='0.9'>" + fish_shape(x, fy + 10 * math.sin(t * 2 + i), fs, fc, 1 if sp > 0 else -1, 18 * math.sin(t * 10 + i)) + "</g>")
    for wx, wy, wl, ph in WAVES:
        if wy <= WL + 40: continue
        x = (wx - t * 18) % (W + 200) - 100
        s.append(f"<path d='M{x:.0f} {wy:.0f} q{wl / 2:.0f} -8 {wl:.0f} 0' fill='none' stroke='#9fdcf5' stroke-width='5' stroke-linecap='round' opacity='0.6'/>")
    # salpicaduras al meter el pico (3,0-4,0 s) y al sacarlo (5,4-6,4 s)
    for a0, a1 in ((2.95, 3.9),):
        k = (t - a0) / (a1 - a0)
        if 0 <= k <= 1:
            bx = tip[0]
            for j in range(9):
                ang = math.radians(-160 + j * 17.5)
                r = 40 + 170 * k
                x = bx + r * math.cos(ang); y = WL - 10 + r * math.sin(ang) * 0.9 + 260 * k * k
                s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{lerp(16, 6, k):.1f}' fill='#e8f8ff' stroke='{INK}' stroke-width='4' opacity='{1 - k * 0.6:.2f}'/>")
    # chispas en la revelación
    if t >= REVELACION:
        k = clamp((t - REVELACION) / 1.6)
        for a, r, sz in SPARK:
            rr = r * (0.4 + 0.9 * k)
            x = pc[0] + rr * math.cos(a + t * 0.6); y = pc[1] + rr * math.sin(a + t * 0.6)
            sc = sz * (1 - 0.5 * k) * (0.7 + 0.3 * math.sin(t * 10 + a * 3))
            s.append(f"<path d='M{x:.0f} {y - sc * 2:.0f} L{x + sc * 0.6:.0f} {y:.0f} L{x:.0f} {y + sc * 2:.0f} L{x - sc * 0.6:.0f} {y:.0f} Z' fill='#fff6b0' stroke='{INK}' stroke-width='3'/>")
    # juncos en primer plano que se mecen
    for bx, h, ph in ((40, 300, 0.0), (85, 230, 1.3), (1010, 280, 0.7), (1050, 210, 2.0)):
        sw = 10 * math.sin(t * 1.8 + ph)
        s.append(f"<g transform='rotate({sw:.1f} {bx} 1930)'><path d='M{bx} 1930 Q{bx + 10} {1930 - h * 0.6:.0f} {bx + 4} {1930 - h}' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
                 f"<path d='M{bx} 1930 Q{bx + 10} {1930 - h * 0.6:.0f} {bx + 4} {1930 - h}' fill='none' stroke='#6dbb4a' stroke-width='10' stroke-linecap='round'/>"
                 f"<rect x='{bx - 10}' y='{1930 - h - 70}' width='26' height='80' rx='13' fill='#8a5a33' stroke='{INK}' stroke-width='6'/></g>")
    s.append("</g></svg>")
    return "".join(s)
