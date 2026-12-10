"""Récord de altura en globo aerostático: 21.027 m, casi el doble que un avión de pasajeros.

Dato: el 26-11-2005 el indio Vijaypat Singhania subió con un globo de aire caliente (Cameron
Z-1600) sobre Mumbai hasta 21.027 m (68.986 ft), récord Guinness «Highest flight by a hot air
balloon». Los aviones de pasajeros vuelan a unos 10-12 km (unos 35.000 pies).
Fuentes: Guinness World Records; Al Jazeera (26-11-2005); Stanford WideScope / AirHelp.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.9    # el cielo se vuelve negro, aparece la curva de la Tierra: golpe musical
MUSICA = 5

rng = np.random.default_rng(42)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1500), rng.uniform(2.5, 6), rng.uniform(0, 6.28)) for _ in range(90)]
CLOUDS = []
for i in range(11):
    side = i % 2
    x = rng.uniform(-80, 260) if side == 0 else rng.uniform(780, 1120)
    if i % 4 == 3:
        x = rng.uniform(300, 760)
    CLOUDS.append((x, -300 - i * 290 - rng.uniform(0, 120), rng.uniform(0.8, 1.5)))
TREES = [(70, 1.0), (190, 0.8), (880, 1.1), (1010, 0.85), (300, 0.7)]

BX, BY, R = 540, 1215, 200   # centro y radio de la envoltura del globo


def scroll(t):
    u = max(0.0, t - 0.4)
    return 120 * u * u + 80 * u


def nube(x, y, sc, col, op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-150 40 Q-160 -20 -95 -25 Q-80 -95 -5 -80 Q40 -140 105 -85 Q170 -80 160 -10 Q200 10 170 45 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def avion(x, y, sc):
    """Avión de pasajeros genérico visto de lado, mirando a la derecha."""
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.2f})'>"
            f"<path d='M-120 -10 L-150 -70 L-118 -70 L-80 -12 Z' fill='#e85d4a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-140 -14 Q-140 -26 -110 -26 L110 -26 Q150 -26 160 0 Q150 22 110 22 L-110 22 Q-140 22 -140 -14 Z' fill='#f7f9fc' stroke='{INK}' stroke-width='8'/>"
            f"<rect x='-120' y='2' width='250' height='9' fill='#2f6fd1'/>"
            + "".join(f"<circle cx='{wx}' cy='-8' r='5' fill='#2e3d55'/>" for wx in range(-90, 110, 24))
            + f"<path d='M128 -18 Q145 -18 152 -4 L130 -4 Z' fill='#2e3d55'/>"
            f"<path d='M-20 6 L-60 52 L-30 52 L30 6 Z' fill='#d7dde8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<ellipse cx='-5' cy='36' rx='26' ry='11' fill='#9aa6b8' stroke='{INK}' stroke-width='6'/></g>")


def pajaro(x, y, t, ph):
    a = 22 * math.sin(t * 14 + ph)
    return (f"<path d='M{x - 32:.0f} {y - a:.0f} Q{x - 14:.0f} {y - 12:.0f} {x:.0f} {y:.0f} Q{x + 14:.0f} {y - 12:.0f} {x + 32:.0f} {y - a:.0f}' "
            f"fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")


def globo(t, rev):
    rise = 180 * (1 - seg(t, 0.0, 1.8))
    sway = 10 * math.sin(t * 1.7)
    tilt = 2.2 * math.sin(t * 1.7 + 0.6)
    g = [f"<g transform='translate({sway:.1f},{rise:.1f}) rotate({tilt:.2f},{BX},{BY + 380})'>"]
    cx, cy = BX, BY
    mouth_y = cy + R + 100
    env = (f"M{cx - R} {cy} A{R} {R} 0 0 1 {cx + R} {cy} C{cx + R} {cy + R * 0.62:.0f} {cx + 92} {cy + R * 0.95:.0f} {cx + 62} {mouth_y} "
           f"L{cx - 62} {mouth_y} C{cx - 92} {cy + R * 0.95:.0f} {cx - R} {cy + R * 0.62:.0f} {cx - R} {cy} Z")
    # cuerdas y cesta
    bt = mouth_y + 105
    for x1, x2 in ((cx - 58, cx - 62), (cx + 58, cx + 62), (cx - 20, cx - 22), (cx + 20, cx + 22)):
        g.append(f"<line x1='{x1}' y1='{mouth_y}' x2='{x2}' y2='{bt}' stroke='{INK}' stroke-width='5'/>")
    # llama del quemador (más grande en la revelación)
    fl = 1 + 0.18 * math.sin(t * 31) + 0.1 * math.sin(t * 17) + 1.3 * rev * (1 - seg(t, REVELACION + 0.6, REVELACION + 1.6))
    fh = 46 * fl
    g.append(f"<path d='M{cx - 20} {bt - 6} Q{cx - 26} {bt - 6 - fh * 0.6:.0f} {cx} {bt - 6 - fh:.0f} Q{cx + 26} {bt - 6 - fh * 0.6:.0f} {cx + 20} {bt - 6} Z' fill='#ff9a2e' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M{cx - 9} {bt - 6} Q{cx - 12} {bt - 6 - fh * 0.4:.0f} {cx} {bt - 6 - fh * 0.62:.0f} Q{cx + 12} {bt - 6 - fh * 0.4:.0f} {cx + 9} {bt - 6} Z' fill='#ffe45c'/>")
    g.append(f"<rect x='{cx - 26}' y='{bt - 10}' width='52' height='14' rx='5' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
    # piloto (genérico, con gorro de aviador y gafas) que saluda
    px, py = cx + 36, bt - 8
    wave = 28 * math.sin(t * 6)
    g.append(f"<g transform='translate({px},{py - 30}) rotate({-30 + wave:.1f})'><rect x='-9' y='-62' width='18' height='64' rx='9' fill='#3b7dd8' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='0' cy='-66' r='13' fill='#f2c19a' stroke='{INK}' stroke-width='5'/></g>")
    g.append(f"<circle cx='{px}' cy='{py - 30}' r='30' fill='#f2c19a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M{px - 31} {py - 34} Q{px} {py - 82} {px + 31} {py - 34} Z' fill='#8a4b2a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<rect x='{px - 24}' y='{py - 56}' width='48' height='14' rx='7' fill='#7fd0ff' stroke='{INK}' stroke-width='5'/>")
    for ex in (-10, 10):
        g.append(f"<circle cx='{px + ex}' cy='{py - 30}' r='4.5' fill='{INK}'/>")
    g.append(f"<path d='M{px - 11} {py - 18} Q{px} {py - 8} {px + 11} {py - 18}' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    # cesta de mimbre
    g.append(f"<path d='M{cx - 72} {bt} L{cx + 72} {bt} L{cx + 62} {bt + 92} L{cx - 62} {bt + 92} Z' fill='#c98a45' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='{cx - 80}' y='{bt - 8}' width='160' height='22' rx='10' fill='#a8692f' stroke='{INK}' stroke-width='7'/>")
    for k in (bt + 40, bt + 66):
        g.append(f"<line x1='{cx - 64}' y1='{k}' x2='{cx + 64}' y2='{k}' stroke='#8d5526' stroke-width='6'/>")
    for k in range(-40, 50, 26):
        g.append(f"<line x1='{cx + k}' y1='{bt + 16}' x2='{cx + k * 0.9:.0f}' y2='{bt + 88}' stroke='#8d5526' stroke-width='5'/>")
    # envoltura con gajos de colores
    g.append(f"<clipPath id='envc'><path d='{env}'/></clipPath>")
    g.append(f"<g clip-path='url(#envc)'>")
    cols = ["#e63946", "#ffcf3a", "#e63946", "#ffcf3a", "#e63946"]
    for i, f in enumerate((1.15, 0.82, 0.55, 0.3, 0.08)):
        g.append(f"<ellipse cx='{cx}' cy='{cy + 40}' rx='{R * f:.0f}' ry='{R + 160}' fill='{cols[i]}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<rect x='{cx - R}' y='{cy + 150}' width='{2 * R}' height='34' fill='#2a9d8f' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='{cx - 95}' cy='{cy - 120}' rx='38' ry='70' fill='#fff' opacity='0.35' transform='rotate(25,{cx - 95},{cy - 120})'/>")
    g.append("</g>")
    g.append(f"<path d='{env}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='{cx - 66}' y='{mouth_y - 16}' width='132' height='22' rx='8' fill='#6b4a3a' stroke='{INK}' stroke-width='6'/>")
    # cara del globo: ojos grandes que parpadean, más abiertos en la revelación
    blink = 0.12 if ((t + 1.3) % 2.9) < 0.13 and t < 6.6 else 1.0
    big = 1 + 0.25 * rev
    look = lerp(0, -10, seg(t, 4.4, 5.4)) * (1 - rev) + lerp(0, 6, rev)
    for ex in (-62, 62):
        g.append(f"<g transform='translate({cx + ex},{cy + 20}) scale({big:.3f},{big * blink:.3f})'>"
                 f"<ellipse rx='38' ry='46' fill='#fff' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{look * 0.4:.1f}' cy='{6 - look * 0.8:.1f}' r='21' fill='{INK}'/>"
                 f"<circle cx='{look * 0.4 - 8:.1f}' cy='{-2 - look * 0.8:.1f}' r='8' fill='#fff'/></g>")
    mo = 14 + 26 * rev
    g.append(f"<path d='M{cx - 40} {cy + 92} Q{cx} {cy + 92 + mo:.0f} {cx + 40} {cy + 92} Z' fill='#7a1f2b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for ex in (-112, 112):
        g.append(f"<ellipse cx='{cx + ex}' cy='{cy + 78}' rx='24' ry='13' fill='#ff8fa3' opacity='0.7'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 1.0)
    up = seg(t, 2.0, REVELACION)
    s0 = scroll(t)
    top = mix(mix("#5cb6f2", "#2c78cf", up), "#070a24", rev)
    mid = mix(mix("#8fd0fa", "#4f9ae0", up), "#152463", rev)
    low = mix(mix("#d6f0ff", "#9fd2f7", up), "#3f7fd6", rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='atm' cx='0.5' cy='0.5' r='0.5'><stop offset='0.9' stop-color='#7fd4ff' stop-opacity='0'/>"
         f"<stop offset='0.965' stop-color='#9fe2ff' stop-opacity='0.9'/><stop offset='1' stop-color='#9fe2ff' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.12 * seg(t, REVELACION, REVELACION + 1.2) + 0.02 * seg(t, 8.2, 10)
    s.append(f"<g transform='translate({BX},1020) scale({z:.4f}) translate({-BX},-1020)'>")
    # estrellas en la revelación
    for sx, sy, sr, ph in STARS:
        a = rev * (0.55 + 0.45 * math.sin(t * 3.2 + ph))
        if a > 0.02:
            s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # Tierra curva que asoma abajo en la revelación
    if rev > 0:
        ey = lerp(2300, 1720, rev)
        s.append(f"<circle cx='540' cy='{ey + 3600:.0f}' r='{3600 * 1.04:.0f}' fill='url(#atm)'/>")
        s.append(f"<circle cx='540' cy='{ey + 3600:.0f}' r='3600' fill='#2f7dd6' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<path d='M120 {ey + 70:.0f} Q260 {ey + 20:.0f} 420 {ey + 50:.0f} Q520 {ey + 120:.0f} 380 {ey + 170:.0f} Q200 {ey + 190:.0f} 120 {ey + 70:.0f} Z' fill='#4cb36a' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<path d='M700 {ey + 40:.0f} Q860 {ey + 10:.0f} 980 {ey + 60:.0f} Q940 {ey + 150:.0f} 800 {ey + 130:.0f} Q690 {ey + 100:.0f} 700 {ey + 40:.0f} Z' fill='#4cb36a' stroke='{INK}' stroke-width='7'/>")
        for cxo, cyo, sc in ((300, 120, 0.5), (860, 170, 0.45), (560, 230, 0.4)):
            s.append(nube(cxo + 12 * math.sin(t), ey + cyo, sc, "#ffffff", 0.9))
    # nubes que bajan (el globo sube)
    for x, wy, sc in CLOUDS:
        y = wy + s0
        if -200 < y < 2100:
            s.append(nube(x + 15 * math.sin(t * 0.8 + wy), y, sc, "#ffffff", 0.92))
    # suelo: colinas, árboles y campo que se quedan abajo
    hy = 1720 + s0 * 0.7
    if hy < 2000:
        s.append(f"<path d='M0 {hy:.0f} Q270 {hy - 120:.0f} 560 {hy - 40:.0f} T1080 {hy - 70:.0f} L1080 1920 L0 1920 Z' fill='#7cc46a' stroke='{INK}' stroke-width='{LW}'/>")
    gy = 1870 + s0
    if gy < 2000:
        s.append(f"<rect x='-20' y='{gy:.0f}' width='1120' height='300' fill='#5aa84a' stroke='{INK}' stroke-width='{LW}'/>")
        for tx, sc in TREES:
            s.append(f"<g transform='translate({tx},{gy + 6:.0f}) scale({sc})'><rect x='-12' y='-70' width='24' height='72' fill='#8a5a33' stroke='{INK}' stroke-width='6'/>"
                     f"<circle cx='0' cy='-110' r='58' fill='#3f9a48' stroke='{INK}' stroke-width='7'/></g>")
    # pájaros al principio
    for i, (bx0, by0) in enumerate(((1150, 1320), (1250, 1400))):
        bx = bx0 - 260 * t
        by = by0 + s0 * 0.9
        if -60 < bx < 1140 and by < 1980:
            s.append(pajaro(bx, by, t, i * 1.3))
    # avión que se queda por debajo del globo
    if 4.2 < t < 7.4:
        k = (t - 4.2) / 3.1
        s.append(avion(lerp(-300, 1380, k), lerp(1760, 1880, seg(t, 5.0, 7.4)), 1.25))
    s.append(globo(t, rev))
    # destellos en la revelación
    if rev > 0:
        for i in range(8):
            a = i * 45 + t * 30
            r0 = 300 + 60 * math.sin(t * 5 + i)
            x = BX + r0 * math.cos(math.radians(a)); y = BY + 40 + r0 * math.sin(math.radians(a)) * 0.9
            if y > 1020:
                sz = 16 * rev * (0.7 + 0.3 * math.sin(t * 7 + i))
                s.append(f"<path d='M{x:.0f} {y - sz * 2:.0f} L{x + sz * 0.5:.0f} {y - sz * 0.5:.0f} L{x + sz * 2:.0f} {y:.0f} L{x + sz * 0.5:.0f} {y + sz * 0.5:.0f} L{x:.0f} {y + sz * 2:.0f} "
                         f"L{x - sz * 0.5:.0f} {y + sz * 0.5:.0f} L{x - sz * 2:.0f} {y:.0f} L{x - sz * 0.5:.0f} {y - sz * 0.5:.0f} Z' fill='#fff6b0' opacity='{0.9 * rev:.2f}'/>")
    s.append("</g></svg>")
    return "".join(s)
