"""2026-12-25-c4 · Química cotidiana: el zumo de lombarda es un indicador natural.
Su pigmento (antocianina) es morado-azulado y se vuelve rosa con un ácido como el limón
(ACS «Red Cabbage Indicator»; Scientific American «Cabbage Chemistry»).

Escena: una cocina. Una lombarda simpática entra dando saltitos junto a un vaso de zumo morado;
medio limón llega flotando y suelta gotas; el morado se tiñe poco a poco y en la REVELACION todo
el zumo se vuelve rosa intenso con destello, rayos y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso

DUR = 10.0
REVELACION = 7.0    # el zumo ya es rosa: destello y golpe musical
MUSICA = 6

rng = np.random.default_rng(25)
BUBBLES = [(rng.uniform(430, 650), rng.uniform(0, 1), rng.uniform(5, 11), rng.uniform(0.6, 1.2)) for _ in range(14)]
SPARK = [(rng.uniform(120, 960), rng.uniform(1050, 1650), rng.uniform(0, 6.28), rng.uniform(14, 26)) for _ in range(16)]
DROPS = [3.0, 3.55, 4.1, 4.65, 5.2]

PURPLE = "#5a3db3"
PURPLE_HI = "#7b5fd6"
PINK = "#ff4fa6"
PINK_HI = "#ff8cc6"

# vaso (trapecio): borde superior y fondo
GX0T, GX1T, GYT = 385, 695, 1150
GX0B, GX1B, GYB = 420, 660, 1555
LIQ = 1250   # nivel del zumo


def gx(y, lado):
    k = (y - GYT) / (GYB - GYT)
    return lerp(GX0T, GX0B, k) if lado == 0 else lerp(GX1T, GX1B, k)


def cabbage(t):
    """Lombarda original: bola morada con hojas exteriores onduladas, nervios claros y cara."""
    x = lerp(-180, 210, seg(t, 0, 1.6))
    hop = abs(math.sin(t * 2 * math.pi / 0.53)) * 55 * (1 - seg(t, 1.4, 1.7))
    idle = 6 * pulso(t, 1.3)
    jump = 40 * math.sin(math.pi * clamp((t - 7.0) / 0.45))     # salto de sorpresa
    y = 1455 - hop - idle - jump
    tilt = 5 * pulso(t, 1.6) + lerp(0, 8, seg(t, 2.2, 3.0)) - lerp(0, 8, seg(t, 6.8, 7.2))
    blink = 0.12 if (t % 2.7) < 0.12 or 4.4 < t < 4.52 else 1.0
    surprise = seg(t, 6.9, 7.3)
    g = [f"<ellipse cx='{x:.1f}' cy='1548' rx='{150 - 0.4 * hop:.1f}' ry='22' fill='#000' opacity='0.2'/>",
         f"<g transform='translate({x:.1f},{y:.1f}) rotate({tilt:.1f})'>"]
    # hojas exteriores (detrás)
    g.append(f"<path d='M-150 30 Q-190 -60 -120 -110 Q-110 -170 -40 -150 Q0 -200 50 -150 Q120 -175 130 -105 "
             f"Q195 -60 155 30 Q175 110 90 135 Q0 165 -90 135 Q-175 110 -150 30 Z' fill='#7d3f9e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cabeza central
    g.append(f"<circle cx='0' cy='0' r='118' fill='#9b4fc0' stroke='{INK}' stroke-width='{LW}'/>")
    # hoja envolvente delantera
    g.append(f"<path d='M-118 10 Q-90 120 0 125 Q90 120 118 10 Q60 70 0 72 Q-60 70 -118 10 Z' fill='#8644ad' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # nervios
    for a in (-60, -25, 25, 60):
        g.append(f"<path d='M0 120 Q{a * 0.9:.0f} 70 {a * 1.6:.0f} 20' fill='none' stroke='#d9b6ee' stroke-width='5' stroke-linecap='round'/>")
    g.append("<path d='M0 125 L0 78' stroke='#d9b6ee' stroke-width='6' stroke-linecap='round'/>")
    g.append("<path d='M-70 -80 Q-40 -105 -5 -95' fill='none' stroke='#c58be3' stroke-width='6' stroke-linecap='round'/>")
    # ojos
    look = lerp(0, 10, seg(t, 2.2, 3.0))
    er = lerp(30, 36, surprise)
    for ex in (-42, 42):
        g.append(f"<g transform='translate({ex},-22) scale(1,{blink})'><ellipse rx='{er - 4:.1f}' ry='{er:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{look:.1f}' cy='3' r='15' fill='{INK}'/><circle cx='{look - 5:.1f}' cy='-4' r='6' fill='#fff'/></g>")
    # mejillas
    g.append("<ellipse cx='-74' cy='22' rx='16' ry='9' fill='#ff8fb8' opacity='0.8'/><ellipse cx='74' cy='22' rx='16' ry='9' fill='#ff8fb8' opacity='0.8'/>")
    # boca: sonrisa -> "O" de sorpresa
    if surprise < 0.5:
        g.append(f"<path d='M-26 30 Q0 54 26 30' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='0' cy='42' rx='{lerp(8, 16, surprise):.1f}' ry='{lerp(10, 20, surprise):.1f}' fill='#5a1830' stroke='{INK}' stroke-width='6'/>")
    # bracitos de hoja que saludan
    wave = 18 * pulso(t, 0.8) + 30 * surprise
    g.append(f"<g transform='translate(-112,40) rotate({-20 - wave:.1f})'><path d='M0 0 Q-60 -10 -78 -50 Q-40 -40 0 -14 Z' fill='#9b4fc0' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    g.append(f"<g transform='translate(112,40) rotate({20 + wave:.1f})'><path d='M0 0 Q60 -10 78 -50 Q40 -40 0 -14 Z' fill='#9b4fc0' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    g.append("</g>")
    return "".join(g)


def lemon(t):
    """Medio limón que llega flotando, se inclina y se exprime (se aplasta un poco con cada gota)."""
    k = seg(t, 1.8, 2.8)
    out = seg(t, 5.6, 6.6)
    x = lerp(1250, 615, k) + lerp(0, 620, out)
    y = lerp(1000, 1050, k) - lerp(0, 60, out) + 8 * pulso(t, 1.1)
    rot = lerp(0, -22, seg(t, 2.6, 3.0)) + lerp(0, 22, out)
    sq = 0.0
    for d in DROPS:
        sq = max(sq, math.sin(math.pi * clamp((t - d + 0.18) / 0.25)))
    sx, sy = 1 + 0.06 * sq, 1 - 0.1 * sq
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({sx:.3f},{sy:.3f})'>"]
    g.append(f"<path d='M-110 0 A110 92 0 0 1 110 0 Z' fill='#ffd21f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='0' rx='110' ry='26' fill='#fff6c2' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("<ellipse cx='0' cy='0' rx='92' ry='18' fill='#ffe561'/>")
    for a in range(0, 360, 45):
        r = math.radians(a)
        g.append(f"<line x1='0' y1='0' x2='{88 * math.cos(r):.1f}' y2='{17 * math.sin(r):.1f}' stroke='#fff6c2' stroke-width='5'/>")
    g.append("<ellipse cx='0' cy='0' rx='10' ry='4' fill='#fff6c2'/>")
    g.append("<path d='M-70 -30 Q-40 -62 10 -70' fill='none' stroke='#fff3a0' stroke-width='8' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g), x, y


def frame(t):
    pinkk = seg(t, 5.0, 7.0)                 # mancha rosa que crece
    rev = seg(t, 6.85, 7.25)                 # todo rosa intenso
    flash = math.exp(-max(0.0, t - 7.0) * 3.5) if t >= 7.0 else 0.0
    z = 1 + 0.15 * seg(t, 6.9, 8.0)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>", "<defs>"]
    s.append(f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#bfe8e0', '#ffe0ef', rev * 0.6)}'/>"
             f"<stop offset='1' stop-color='{mix('#e6f6ef', '#fff0f6', rev * 0.6)}'/></linearGradient>")
    s.append(f"<radialGradient id='halo'><stop offset='0' stop-color='#fff' stop-opacity='{0.6 * rev:.3f}'/>"
             f"<stop offset='0.4' stop-color='{PINK_HI}' stop-opacity='{0.6 * rev:.3f}'/><stop offset='1' stop-color='{PINK}' stop-opacity='0'/></radialGradient>")
    s.append(f"<clipPath id='liq'><path d='M{gx(LIQ, 0):.1f} {LIQ} L{gx(LIQ, 1):.1f} {LIQ} L{GX1B} {GYB} L{GX0B} {GYB} Z'/></clipPath>")
    s.append("</defs>")
    s.append(f"<rect width='{W}' height='{H}' fill='url(#wall)'/>")
    # azulejos de la pared (suaves)
    for yy in range(80, 1560, 120):
        s.append(f"<line x1='0' y1='{yy}' x2='{W}' y2='{yy}' stroke='#ffffff' stroke-width='5' opacity='0.55'/>")
    for row, yy in enumerate(range(80, 1560, 120)):
        off = 60 if row % 2 else 0
        for xx in range(-60 + off, W + 120, 120):
            s.append(f"<line x1='{xx}' y1='{yy}' x2='{xx}' y2='{yy + 120}' stroke='#ffffff' stroke-width='5' opacity='0.55'/>")
    s.append(f"<g transform='translate(540,1350) scale({z:.4f}) translate(-540,-1350)'>")
    # balda con tarros (fondo, a media altura)
    s.append(f"<rect x='760' y='1080' width='300' height='22' rx='6' fill='#c98a52' stroke='{INK}' stroke-width='7'/>")
    for jx, jh, jc in ((800, 90, '#ffb74d'), (880, 120, '#9ccc65'), (965, 80, '#ef7f7f')):
        sw = 3 * pulso(t, 2.2, jx / 300)
        s.append(f"<g transform='rotate({sw:.1f},{jx + 30},1080)'><rect x='{jx}' y='{1080 - jh}' width='60' height='{jh}' rx='12' fill='{jc}' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='{jx - 4}' y='{1080 - jh - 14}' width='68' height='18' rx='5' fill='#8d6e63' stroke='{INK}' stroke-width='5'/></g>")
    # halo de la revelación y rayos
    if rev > 0.01:
        s.append(f"<circle cx='540' cy='1360' r='{lerp(220, 560, rev):.0f}' fill='url(#halo)'/>")
        for i in range(14):
            a = math.radians(i * 360 / 14 + t * 25)
            r1, r2 = 300, lerp(320, 620, rev)
            s.append(f"<path d='M{540 + r1 * math.cos(a - 0.06):.0f} {1360 + r1 * math.sin(a - 0.06):.0f} L{540 + r2 * math.cos(a):.0f} {1360 + r2 * math.sin(a):.0f} "
                     f"L{540 + r1 * math.cos(a + 0.06):.0f} {1360 + r1 * math.sin(a + 0.06):.0f} Z' fill='#fff' opacity='{0.55 * rev:.2f}'/>")
    # encimera
    s.append(f"<rect x='-20' y='1530' width='{W + 40}' height='50' fill='#f0c58e' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-20' y='1580' width='{W + 40}' height='360' fill='#c47a45' stroke='{INK}' stroke-width='{LW}'/>")
    for dx in (0, 360, 720):
        s.append(f"<rect x='{dx + 30}' y='1620' width='300' height='260' rx='14' fill='#d68d55' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<rect x='{dx + 150}' y='1650' width='60' height='16' rx='8' fill='#8d5a33' stroke='{INK}' stroke-width='5'/>")
    # lombarda
    s.append(cabbage(t))
    # vaso: sombra, cuerpo, zumo
    s.append("<ellipse cx='540' cy='1556' rx='150' ry='18' fill='#000' opacity='0.18'/>")
    s.append(f"<path d='M{GX0T} {GYT} L{GX1T} {GYT} L{GX1B} {GYB} L{GX0B} {GYB} Z' fill='#e8f7ff' opacity='0.55'/>")
    base_col = mix(PURPLE, PINK, rev)
    s.append(f"<g clip-path='url(#liq)'>")
    s.append(f"<rect x='300' y='{LIQ - 20}' width='480' height='400' fill='{base_col}'/>")
    # mancha rosa que se extiende desde donde caen las gotas
    if pinkk > 0 and rev < 1:
        r = lerp(10, 380, pinkk)
        s.append(f"<circle cx='{560 + 30 * math.sin(t * 2):.0f}' cy='{LIQ + 30}' r='{r:.0f}' fill='{mix('#c04aa8', PINK, pinkk)}' opacity='{0.85:.2f}'/>")
        for i in range(3):
            ang = t * 1.7 + i * 2.1
            rr = r * 0.55
            s.append(f"<circle cx='{540 + rr * math.cos(ang):.0f}' cy='{LIQ + 120 + rr * 0.6 * math.sin(ang):.0f}' r='{r * 0.35:.0f}' fill='{PINK_HI}' opacity='0.5'/>")
    # remolino claro
    s.append(f"<path d='M440 {LIQ + 90} Q540 {LIQ + 60 + 20 * pulso(t, 1.5)} 640 {LIQ + 100}' fill='none' stroke='{mix(PURPLE_HI, PINK_HI, max(rev, pinkk * 0.6))}' stroke-width='10' stroke-linecap='round' opacity='0.8'/>")
    # burbujitas que suben
    for bx, ph, br, sp in BUBBLES:
        yy = GYB - 20 - ((t * sp * 120 + ph * 300) % 300)
        s.append(f"<circle cx='{bx + 8 * math.sin(t * 3 + ph * 6):.0f}' cy='{yy:.0f}' r='{br:.1f}' fill='#ffffff' opacity='0.45'/>")
    s.append("</g>")
    # superficie del zumo con ondas
    wob = sum(6 * math.exp(-(t - d) * 2.5) * math.sin((t - d) * 18) for d in DROPS if t > d)
    sc = mix(PURPLE_HI, PINK_HI, max(rev, pinkk * 0.7))
    s.append(f"<ellipse cx='540' cy='{LIQ}' rx='{(gx(LIQ, 1) - gx(LIQ, 0)) / 2:.1f}' ry='{18 + wob:.1f}' fill='{sc}' stroke='{INK}' stroke-width='5'/>")
    for d in DROPS:   # anillos de onda
        k = clamp((t - d - 0.25) / 0.7)
        if 0 < k < 1:
            s.append(f"<ellipse cx='575' cy='{LIQ}' rx='{lerp(10, 120, k):.0f}' ry='{lerp(3, 14, k):.0f}' fill='none' stroke='#fff' stroke-width='5' opacity='{1 - k:.2f}'/>")
    # contorno y brillos del vaso
    s.append(f"<path d='M{GX0T} {GYT} L{GX0B} {GYB} Q540 {GYB + 18} {GX1B} {GYB} L{GX1T} {GYT}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<ellipse cx='540' cy='{GYT}' rx='{(GX1T - GX0T) / 2}' ry='22' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M{GX0T + 30} {GYT + 50} L{GX0B + 25} {GYB - 40}' stroke='#ffffff' stroke-width='16' stroke-linecap='round' opacity='0.7'/>")
    s.append(f"<path d='M{GX0T + 62} {GYT + 60} L{GX0T + 70} {GYT + 140}' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='0.6'/>")
    # limón y gotas
    lem, lx, ly = lemon(t)
    for d in DROPS:
        k = clamp((t - d) / 0.4)
        if 0 < k < 1:
            dy = lerp(ly + 40, LIQ - 5, k * k)
            s.append(f"<path d='M575 {dy - 26:.0f} Q587 {dy - 4:.0f} 575 {dy + 6:.0f} Q563 {dy - 4:.0f} 575 {dy - 26:.0f} Z' fill='#fff59d' stroke='{INK}' stroke-width='4'/>")
    s.append(lem)
    # destellos de la revelación
    if rev > 0.01:
        for sx, sy, ph, sr in SPARK:
            a = rev * (0.5 + 0.5 * math.sin(t * 6 + ph))
            r = sr * (0.6 + 0.4 * math.sin(t * 5 + ph))
            s.append(f"<path d='M{sx} {sy - r:.1f} L{sx + r * 0.3:.1f} {sy} L{sx} {sy + r:.1f} L{sx - r * 0.3:.1f} {sy} Z M{sx - r:.1f} {sy} L{sx} {sy + r * 0.3:.1f} L{sx + r:.1f} {sy} L{sx} {sy - r * 0.3:.1f} Z' "
                     f"fill='#fff7a8' stroke='{INK}' stroke-width='3' opacity='{a:.2f}'/>")
    s.append("</g>")
    if flash > 0.01:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff' opacity='{0.7 * flash:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
