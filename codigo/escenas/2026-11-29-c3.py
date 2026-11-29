"""2026-11-29-c3 · Una estrella fugaz no es una estrella: es una piedrecita del espacio, casi siempre del
tamaño de un grano de arena (o un guisante), que arde al entrar en la atmósfera.

Noche en el campo: colinas, pinos y una cabaña con la ventana encendida. Una piedrecita original con
cara cruza el cielo bajo dejando una estela de luz; la cámara la sigue y en la REVELACION se acerca
de golpe: es una piedrecita diminuta envuelta en llamas, con los ojos muy abiertos.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso

DUR = 10.0
REVELACION = 7.0    # zoom a la piedrecita en llamas: golpe musical
MUSICA = 6

rng = np.random.default_rng(1129)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1500), rng.uniform(2.2, 5.5), rng.uniform(0, 6.28)) for _ in range(110)]
FLIES = [(rng.uniform(40, 1040), rng.uniform(1600, 1860), rng.uniform(0, 6.28), rng.uniform(0.6, 1.3)) for _ in range(14)]
SPARKS = [(rng.uniform(0.0, 1.0), rng.uniform(-1, 1), rng.uniform(0, 6.28), rng.uniform(3, 7)) for _ in range(26)]
TREES = [(70, 1640, 1.15), (190, 1690, 0.85), (880, 1620, 1.25), (1010, 1660, 0.95), (300, 1760, 0.7)]

# trayectoria de la piedrecita (de arriba a la derecha hacia abajo a la izquierda)
P0 = (1000.0, 1085.0)
P1 = (460.0, 1290.0)
ANG = math.degrees(math.atan2(P0[1] - P1[1], P0[0] - P1[0]))   # hacia dónde apunta la estela
UX, UY = math.cos(math.radians(ANG)), math.sin(math.radians(ANG))


def pos(t):
    """Avanza deprisa al principio y frena al acercarse la cámara; después sigue a la deriva."""
    k = 1 - (1 - clamp(t / 7.2)) ** 1.6
    x = lerp(P0[0], P1[0], k) - 18 * max(0, t - 7.2)
    y = lerp(P0[1], P1[1], k) + 7 * max(0, t - 7.2)
    return x, y


def cielo(t):
    s = []
    for sx, sy, sr, ph in STARS:
        a = 0.55 + 0.45 * math.sin(t * 2.6 + ph * 3)
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff8e0' opacity='{a:.2f}'/>")
    # luna creciente arriba a la derecha (fondo tranquilo)
    s.append("<circle cx='905' cy='300' r='150' fill='url(#moonglow)'/>")
    s.append(f"<path d='M940 225 A78 78 0 1 0 940 375 A62 62 0 1 1 940 225 Z' fill='#fff1b8' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # una estrella fugaz pequeñita de fondo (3,0-3,7 s)
    k = seg(t, 3.0, 3.7)
    if 0 < k < 1:
        x = lerp(330, 90, k); y = lerp(1040, 1130, k); op = math.sin(math.pi * k)
        s.append(f"<line x1='{x:.0f}' y1='{y:.0f}' x2='{x + 150:.0f}' y2='{y - 56:.0f}' stroke='url(#mini)' "
                 f"stroke-width='6' stroke-linecap='round' opacity='{op:.2f}'/>")
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='6' fill='#fff' opacity='{op:.2f}'/>")
    return "".join(s)


def pino(x, y, sc, t, i):
    sway = 2.5 * math.sin(t * 1.4 + i)
    g = [f"<g transform='translate({x},{y}) scale({sc}) rotate({sway:.2f})'>",
         f"<rect x='-14' y='-20' width='28' height='70' rx='6' fill='#5a3a26' stroke='{INK}' stroke-width='{LW}'/>"]
    for j, (w, h, yy) in enumerate(((120, 120, -10), (100, 110, -85), (74, 100, -155))):
        g.append(f"<path d='M{-w} {yy} L0 {yy - h - 40} L{w} {yy} Q0 {yy + 22} {-w} {yy} Z' fill='{mix('#1f5a4a', '#2d7a5e', j / 2)}' "
                 f"stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def suelo(t):
    s = []
    s.append(f"<path d='M0 1560 Q180 1470 400 1520 T820 1500 T1080 1520 L1080 1920 L0 1920 Z' fill='#2c3f6e' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 1640 Q260 1570 560 1625 T1080 1600 L1080 1920 L0 1920 Z' fill='#2f5a52' stroke='{INK}' stroke-width='{LW}'/>")
    # cabaña con la ventana encendida y humo
    cx, cy = 640, 1640
    for i in range(4):
        ph = (t * 0.35 + i * 0.25) % 1
        s.append(f"<circle cx='{cx + 62 + 30 * ph + 10 * math.sin(t * 2 + i):.0f}' cy='{cy - 170 - 160 * ph:.0f}' r='{14 + 26 * ph:.0f}' "
                 f"fill='#b9c2d8' stroke='{INK}' stroke-width='5' opacity='{0.85 * (1 - ph):.2f}'/>")
    s.append(f"<rect x='{cx + 48}' y='{cy - 185}' width='34' height='70' fill='#7a4a3a' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='{cx - 95}' y='{cy - 110}' width='190' height='130' fill='#b86b45' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M{cx - 125} {cy - 105} L{cx} {cy - 205} L{cx + 125} {cy - 105} Z' fill='#7d3b3b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    lit = 0.85 + 0.15 * math.sin(t * 7)
    s.append(f"<circle cx='{cx - 35}' cy='{cy - 50}' r='70' fill='url(#warm)' opacity='{lit:.2f}'/>")
    s.append(f"<rect x='{cx - 68}' y='{cy - 80}' width='62' height='56' rx='6' fill='{mix('#ffb84a', '#ffe08a', lit)}' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<line x1='{cx - 37}' y1='{cy - 80}' x2='{cx - 37}' y2='{cy - 24}' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='{cx + 20}' y='{cy - 60}' width='48' height='80' rx='6' fill='#5a3426' stroke='{INK}' stroke-width='7'/>")
    for i, (x, y, sc) in enumerate(TREES):
        s.append(pino(x, y, sc, t, i))
    s.append(f"<path d='M0 1760 Q300 1700 620 1750 T1080 1730 L1080 1920 L0 1920 Z' fill='#3a7a58' stroke='{INK}' stroke-width='{LW}'/>")
    for gx in range(30, 1080, 90):
        sw = 6 * math.sin(t * 2.2 + gx)
        gy = 1790 + 20 * math.sin(gx * 0.05)
        s.append(f"<path d='M{gx - 16} {gy + 20} Q{gx - 10 + sw:.0f} {gy - 10} {gx - 4 + sw:.0f} {gy - 24} M{gx} {gy + 20} Q{gx + 4 + sw:.0f} {gy - 14} {gx + 12 + sw:.0f} {gy - 30} "
                 f"M{gx + 14} {gy + 20} Q{gx + 18 + sw:.0f} {gy} {gx + 28 + sw:.0f} {gy - 12}' fill='none' stroke='#2a5e44' stroke-width='7' stroke-linecap='round'/>")
    for fx, fy, ph, sp in FLIES:
        x = fx + 30 * math.sin(t * sp + ph); y = fy + 20 * math.cos(t * sp * 1.3 + ph)
        a = 0.5 + 0.5 * math.sin(t * 4 + ph * 2)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='14' fill='#fff6a0' opacity='{0.25 * a:.2f}'/>"
                 f"<circle cx='{x:.0f}' cy='{y:.0f}' r='5' fill='#fff6a0' opacity='{a:.2f}'/>")
    return "".join(s)


def meteoro(t, rev):
    x, y = pos(t)
    s = []
    L = 680 + 60 * math.sin(t * 9)
    hw = 30
    # estela: dos capas (halo ancho y núcleo) hacia arriba a la derecha
    s.append(f"<g transform='translate({x:.1f},{y:.1f}) rotate({ANG:.2f})'>")
    s.append(f"<path d='M0 {-hw * 2.2:.0f} L{L} -4 L{L} 4 L0 {hw * 2.2:.0f} Z' fill='url(#trailglow)'/>")
    s.append(f"<path d='M0 {-hw:.0f} L{L * 0.9:.0f} -2 L{L * 0.9:.0f} 2 L0 {hw:.0f} Z' fill='url(#trail)'/>")
    # llamas que se mueven detrás de la piedrecita
    fl = 1 + 0.6 * rev
    for i, (col, ln, wd) in enumerate((("#ff5a2a", 150, 46), ("#ff9a2a", 120, 36), ("#ffd84a", 90, 26), ("#fff6d0", 60, 16))):
        f = ln * fl * (1 + 0.12 * math.sin(t * 17 + i * 1.7))
        w = wd * (1 + 0.35 * rev) * (1 + 0.08 * math.sin(t * 13 + i))
        s.append(f"<path d='M-6 {-w:.1f} Q{f * 0.45:.1f} {-w * 1.1:.1f} {f:.1f} {6 * math.sin(t * 11 + i):.1f} Q{f * 0.45:.1f} {w * 1.1:.1f} -6 {w:.1f} "
                 f"Q-34 0 -6 {-w:.1f} Z' fill='{col}' stroke='{INK if i == 0 else 'none'}' stroke-width='4' stroke-linejoin='round'/>")
    # chispas que se desprenden
    for k0, off, ph, r in SPARKS:
        k = (k0 + t * 0.9) % 1
        sx = 40 + k * (200 + 140 * rev); sy = off * (20 + 70 * k) + 8 * math.sin(t * 6 + ph)
        s.append(f"<circle cx='{sx:.1f}' cy='{sy:.1f}' r='{r * (1 - k) * (1 + 0.5 * rev):.1f}' fill='#ffe27a' opacity='{0.9 * (1 - k):.2f}'/>")
    s.append("</g>")
    # halo de luz alrededor de la cabeza
    s.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{95 + 40 * rev + 6 * math.sin(t * 12):.1f}' fill='url(#headglow)'/>")
    # la piedrecita (sin rotar, para que la cara quede derecha)
    R = 30
    wob = 1.5 * math.sin(t * 8)
    rock = (f"M{-R} {-4} Q{-R + 2} {-R + 4} {-6} {-R + 1} Q{R - 6} {-R - 2} {R - 1} {-8} "
            f"Q{R + 3} {R - 8} {6} {R} Q{-R + 6} {R + 2} {-R} {-4} Z")
    hot = mix("#8f8074", "#c9805a", 0.3 + 0.5 * rev)
    s.append(f"<g transform='translate({x:.1f},{y + wob:.1f})'>")
    s.append(f"<path d='{rock}' fill='{hot}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # lado caliente (el que mira a la estela) y cráteres
    s.append(f"<path d='M{R - 4} {-10} Q{R + 1} {R - 10} {6} {R - 3} Q{R - 12} {4} {R - 4} {-10} Z' fill='#ffb05a' opacity='{0.7 + 0.3 * rev:.2f}'/>")
    s.append(f"<circle cx='-17' cy='13' r='4.5' fill='#6e6158' stroke='{INK}' stroke-width='2.5'/>")
    s.append(f"<circle cx='16' cy='-18' r='3.5' fill='#6e6158' stroke='{INK}' stroke-width='2.5'/>")
    # cara: ojos grandes que parpadean y se abren mucho en la revelación
    blink = 0.12 if (t % 2.7) < 0.12 or 4.4 < t < 4.52 else 1.0
    er = 7.5 + 3 * rev
    for ex in (-10, 7):
        s.append(f"<g transform='translate({ex},-5) scale(1,{blink})'>"
                 f"<ellipse rx='{er:.1f}' ry='{er * 1.15:.1f}' fill='#fff' stroke='{INK}' stroke-width='2.5'/>"
                 f"<circle cx='-2' cy='1' r='{er * 0.55:.1f}' fill='{INK}'/>"
                 f"<circle cx='-3.5' cy='-1.5' r='{er * 0.22:.1f}' fill='#fff'/></g>")
    # boca: sonrisa que se vuelve una "o" de sorpresa
    if rev < 0.5:
        s.append(f"<path d='M-10 12 Q-2 19 6 12' fill='none' stroke='{INK}' stroke-width='3' stroke-linecap='round'/>")
    else:
        s.append(f"<ellipse cx='-2' cy='15' rx='4' ry='5.5' fill='#6a2a22' stroke='{INK}' stroke-width='2.5'/>")
    s.append(f"<path d='M-21 -19 Q-13 -24 -5 -20 M3 -21 Q10 -26 18 -21' fill='none' stroke='{INK}' stroke-width='2.5' stroke-linecap='round'/>")
    s.append("</g>")
    return "".join(s)


def frame(t):
    rev = seg(t, 6.8, 7.5)
    # cámara: se acerca un poco en la tensión y de golpe en la revelación, siguiendo a la piedrecita
    z = 1 + 0.2 * seg(t, 4.8, 6.7) + 1.35 * seg(t, 6.7, 7.6) + 0.1 * seg(t, 7.6, 10)
    hx, hy = pos(t)
    follow = seg(t, 4.8, 7.6)
    tx = lerp(hx, 520, follow); ty = lerp(hy, 1690, follow)
    sky_t = mix("#0d1238", "#1b1450", rev * 0.5); sky_m = mix("#22307a", "#3a2a86", rev * 0.5); sky_b = mix("#4a3f8f", "#8a4a7a", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{sky_t}'/>"
            f"<stop offset='0.6' stop-color='{sky_m}'/><stop offset='1' stop-color='{sky_b}'/></linearGradient>"
            "<radialGradient id='moonglow'><stop offset='0.4' stop-color='#fff3c0' stop-opacity='0.35'/><stop offset='1' stop-color='#fff3c0' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='warm'><stop offset='0' stop-color='#ffd27a' stop-opacity='0.7'/><stop offset='1' stop-color='#ffd27a' stop-opacity='0'/></radialGradient>"
            "<linearGradient id='mini' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#fff' stop-opacity='1'/><stop offset='1' stop-color='#9fd0ff' stop-opacity='0'/></linearGradient>"
            "<linearGradient id='trail' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#fffbe6' stop-opacity='0.95'/>"
            "<stop offset='0.25' stop-color='#ffe27a' stop-opacity='0.8'/><stop offset='0.6' stop-color='#ff9a4a' stop-opacity='0.4'/>"
            "<stop offset='1' stop-color='#ff6a3a' stop-opacity='0'/></linearGradient>"
            "<linearGradient id='trailglow' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#ffd08a' stop-opacity='0.45'/>"
            "<stop offset='1' stop-color='#9a6aff' stop-opacity='0'/></linearGradient>"
            f"<radialGradient id='headglow'><stop offset='0' stop-color='#fffbe6' stop-opacity='{0.95:.2f}'/>"
            f"<stop offset='0.35' stop-color='#ffd25a' stop-opacity='{0.6 + 0.3 * rev:.2f}'/><stop offset='1' stop-color='#ff7a3a' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>",
         f"<g transform='translate({tx:.1f},{ty:.1f}) scale({z:.4f}) translate({-hx:.1f},{-hy:.1f})'>",
         cielo(t), suelo(t), f"<g transform='translate({hx:.1f},{hy:.1f}) scale(1.45) translate({-hx:.1f},{-hy:.1f})'>", meteoro(t, rev), "</g></g>"]
    # destello de la revelación
    fl = clamp(1 - abs(t - 7.0) / 0.35)
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff4d0' opacity='{0.55 * fl:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
