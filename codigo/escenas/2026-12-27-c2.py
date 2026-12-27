"""2026-12-27-c2 · Las olas que brillan de azul (dinoflagelados bioluminiscentes).

Playa de noche con luna. Un cangrejo original entra andando de lado por la arena; el mar está
oscuro con motitas de plancton casi invisibles. Se levanta una gran ola y, al romper
(REVELACION), la espuma se enciende de azul neón: las microalgas dan luz al agitarse el agua.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.3    # la ola rompe y la espuma se enciende de azul
MUSICA = 6

HOR = 1080          # horizonte
rng = np.random.default_rng(27)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1020), rng.uniform(2.5, 6), rng.uniform(0, 6.28)) for _ in range(80)]
SPECKS = [(rng.uniform(0, W), rng.uniform(HOR + 40, 1440), rng.uniform(3, 6), rng.uniform(0, 6.28)) for _ in range(70)]
SPARKS = [(rng.uniform(-1, 1), rng.uniform(0.3, 1), rng.uniform(5, 12), rng.uniform(0, 6.28)) for _ in range(60)]
SHELLS = [(150, 1800, 0), (930, 1740, 1), (300, 1610, 1), (1000, 1880, 0)]
NEON = "#48f0ff"


def wave_band(y, amp, k, ph, x0=-40, x1=W + 40, bottom=1920):
    """Banda de agua rellena: borde superior ondulado en y, cerrada hacia abajo."""
    pts = []
    for i in range(0, 25):
        x = x0 + (x1 - x0) * i / 24
        pts.append(f"{x:.0f} {y + amp * math.sin(k * x + ph):.1f}")
    return "M" + " L".join(pts) + f" L{x1} {bottom} L{x0} {bottom} Z"


def crab(t, glow):
    """Cangrejo original: caparazón ancho, ojos en pedúnculos, dos pinzas y 8 patas."""
    walking = t < 2.3
    x = lerp(1060, 560, seg(t, 0, 2.3))
    y = 1700 + (5 * abs(math.sin(t * 14)) if walking else 0)
    step = math.sin(t * 14) if walking else 0.15 * math.sin(t * 2)
    # se asusta un poco cuando rompe la ola: salta y levanta las pinzas
    hop = 40 * math.sin(math.pi * clamp((t - REVELACION) / 0.5)) if t > REVELACION else 0
    y -= hop
    raise_claws = seg(t, 5.2, 6.0) * 0.6 + seg(t, REVELACION, REVELACION + 0.3) * 0.4
    snap = 0.5 + 0.5 * math.sin(t * 9) if (1.0 < t < 4.8 or t > 8.4) else 0.2
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    look = lerp(0, -12, seg(t, 4.8, 5.6))          # mira hacia la ola (arriba)
    shell = mix("#ff6b3d", "#ff8a7a", glow * 0.5)
    dark = mix("#d9481f", "#c75c8a", glow * 0.5)
    g = [f"<g transform='translate({x:.1f},{y:.1f})'>"]
    g.append(f"<ellipse cx='0' cy='{95 + hop:.0f}' rx='{200 - hop * 0.8:.0f}' ry='24' fill='#000' opacity='0.25'/>")
    # patas (4 por lado), detrás del cuerpo
    for side in (-1, 1):
        for i in range(4):
            a = 0.35 * math.sin(t * 14 + i * 1.3 + (0 if side > 0 else 1.5)) * (1 if walking else 0.15)
            bx = side * (60 + i * 18); by = 20 + i * 8
            kx = side * (150 + i * 12); ky = -10 + i * 14 + 20 * a
            fx = side * (190 + i * 10); fy = 85 + 6 * a
            d = f"M{bx} {by} L{kx} {ky:.1f} L{fx} {fy:.1f}"
            g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round' stroke-linejoin='round'/>")
            g.append(f"<path d='{d}' fill='none' stroke='{dark}' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>")
    # brazos y pinzas
    for side in (-1, 1):
        lift = raise_claws * 90
        ax, ay = side * 150, -60 - lift
        d = f"M{side * 90} -10 Q{side * 150} -20 {ax} {ay:.0f}"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>")
        g.append(f"<path d='{d}' fill='none' stroke='{shell}' stroke-width='16' stroke-linecap='round'/>")
        op = 18 + 22 * snap
        g.append(f"<g transform='translate({ax},{ay:.0f}) rotate({side * -20})'>")
        g.append(f"<path d='M0 0 C{side * -50} -30 {side * -40} -100 {side * 10} -110 C{side * 30} -90 {side * 20} -60 {side * 5} -55 Z' "
                 f"fill='{shell}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' transform='rotate({side * -op})'/>")
        g.append(f"<path d='M0 0 C{side * 50} -25 {side * 60} -95 {side * 15} -112 C{side * 20} -80 {side * 10} -50 {side * 0} -40 Z' "
                 f"fill='{dark}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' transform='rotate({side * op * 0.5})'/>")
        g.append(f"<ellipse cx='0' cy='0' rx='38' ry='32' fill='{shell}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append("</g>")
    # pedúnculos y ojos
    for side in (-1, 1):
        ex, ey = side * 42, -105
        g.append(f"<line x1='{side * 30}' y1='-40' x2='{ex}' y2='{ey}' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>")
        g.append(f"<line x1='{side * 30}' y1='-40' x2='{ex}' y2='{ey}' stroke='{shell}' stroke-width='10' stroke-linecap='round'/>")
        g.append(f"<circle cx='{ex}' cy='{ey}' r='30' fill='#fff' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<g transform='translate({ex + side * 2},{ey + look:.1f}) scale(1,{blink})'>"
                 f"<circle r='15' fill='{INK}'/><circle cx='-5' cy='-6' r='5' fill='#fff'/></g>")
    # caparazón
    g.append(f"<path d='M-150 20 C-150 -70 150 -70 150 20 C150 75 -150 75 -150 20 Z' fill='{shell}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-110 -12 C-60 -48 60 -48 110 -12' fill='none' stroke='{dark}' stroke-width='10' stroke-linecap='round'/>")
    for sx in (-80, 0, 80):
        g.append(f"<circle cx='{sx}' cy='-20' r='8' fill='{dark}'/>")
    # cara
    g.append(f"<ellipse cx='-75' cy='30' rx='18' ry='11' fill='#ff9db0' opacity='0.8'/>")
    g.append(f"<ellipse cx='75' cy='30' rx='18' ry='11' fill='#ff9db0' opacity='0.8'/>")
    mo = 10 + 16 * seg(t, REVELACION, REVELACION + 0.3)   # boca abierta de asombro
    g.append(f"<path d='M-26 22 Q0 {22 + mo:.0f} 26 22' fill='{INK}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # reflejo azul en el cangrejo cuando brilla la ola
    if glow > 0.01:
        g.append(f"<path d='M-150 20 C-150 -70 150 -70 150 20' fill='none' stroke='{NEON}' stroke-width='8' opacity='{0.8 * glow:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    glow = seg(t, REVELACION, REVELACION + 0.35) * (0.85 + 0.15 * math.sin(t * 9))
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         "<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0b1033'/>"
         "<stop offset='0.6' stop-color='#1d2a6b'/><stop offset='1' stop-color='#3b3f8f'/></linearGradient>",
         "<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#14306b'/>"
         "<stop offset='1' stop-color='#0d5b7a'/></linearGradient>",
         "<radialGradient id='moonglow'><stop offset='0' stop-color='#fff6d8' stop-opacity='0.55'/>"
         "<stop offset='1' stop-color='#fff6d8' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#d8ffff' stop-opacity='{0.9 * glow:.3f}'/>"
         f"<stop offset='0.35' stop-color='{NEON}' stop-opacity='{0.6 * glow:.3f}'/>"
         f"<stop offset='1' stop-color='#1e6bff' stop-opacity='0'/></radialGradient>",
         "<filter id='blur' x='-20%' y='-50%' width='140%' height='200%'><feGaussianBlur stdDeviation='14'/></filter>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # estrellas y luna (arriba, fondo tranquilo)
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.45 * math.sin(t * 3 + ph)
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    mx, my = 935, lerp(330, 300, t / DUR)
    s.append(f"<circle cx='{mx}' cy='{my:.0f}' r='200' fill='url(#moonglow)'/>")
    s.append(f"<circle cx='{mx}' cy='{my:.0f}' r='78' fill='#fff3c8' stroke='{INK}' stroke-width='{LW}'/>")
    for cx, cy, cr in ((-30, -20, 16), (25, 25, 12), (30, -35, 9)):
        s.append(f"<circle cx='{mx + cx}' cy='{my + cy:.0f}' r='{cr}' fill='#ecdca4'/>")
    # nubecitas que pasan
    for i, (cy, sc) in enumerate([(880, 1.2), (980, 0.9)]):
        cx = (t * (18 + 10 * i) + i * 600) % 1500 - 300
        s.append(f"<g transform='translate({cx:.0f},{cy}) scale({sc})' opacity='0.9'>"
                 f"<path d='M0 40 Q20 -10 80 5 Q110 -40 170 0 Q230 -15 250 40 Z' fill='#3e4a9a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")

    z = 1 + 0.12 * seg(t, REVELACION - 0.2, DUR)
    s.append(f"<g transform='translate(560,1500) scale({z:.4f}) translate(-560,-1500)'>")
    # mar lejano
    s.append(f"<path d='{wave_band(HOR, 6, 0.012, t * 1.2)}' fill='url(#sea)' stroke='{INK}' stroke-width='{LW}'/>")
    # reflejo de la luna
    for i in range(6):
        yy = HOR + 30 + i * 40; ww = 120 - i * 12 + 15 * math.sin(t * 3 + i)
        s.append(f"<rect x='{mx - ww / 2:.0f}' y='{yy}' width='{ww:.0f}' height='10' rx='5' fill='#fff3c8' opacity='0.55'/>")
    # motitas de plancton (casi invisibles; se encienden con la ola)
    vis = 0.15 + 0.35 * seg(t, 2.5, 3.5) - 0.2 * seg(t, 5, 6)
    for px, py, pr, ph in SPECKS:
        a = clamp(vis * (0.6 + 0.4 * math.sin(t * 5 + ph)) + glow * 0.9 * (py > 1300))
        col = mix("#7fd8e0", NEON, glow)
        s.append(f"<circle cx='{px + 8 * math.sin(t + ph):.0f}' cy='{py:.0f}' r='{pr + 3 * glow:.1f}' fill='{col}' opacity='{a:.2f}'/>")
    # olas pequeñas que van y vienen
    for i, base in enumerate((1180, 1290)):
        y = base + 8 * math.sin(t * 2 + i)
        s.append(f"<path d='{wave_band(y, 10, 0.02, t * (2 + i) + i * 2, bottom=y + 18)}' fill='#1f6f9a' stroke='{INK}' stroke-width='5' opacity='0.9'/>")

    # gran ola: se forma (4,8-7,3) y avanza hacia la orilla
    rise = seg(t, 4.8, REVELACION)
    if 4.85 < t < REVELACION + 0.05:
        cy = lerp(1300, 1430, rise); hh = lerp(10, 150, rise)
        top = cy - hh
        d = (f"M-40 {cy + 40} C200 {cy + 20} 300 {top + 30:.0f} 520 {top:.0f} C700 {top - 20:.0f} 820 {top + 10:.0f} 1120 {cy:.0f} "
             f"L1120 {cy + 80} L-40 {cy + 80} Z")
        s.append(f"<path d='{d}' fill='#1a5f8f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        # cresta de espuma oscura (aún sin luz)
        fd = f"M120 {top + 50:.0f} C300 {top + 10:.0f} 420 {top - 8:.0f} 560 {top:.0f} C700 {top + 6:.0f} 800 {top + 20:.0f} 980 {top + 70:.0f}"
        s.append(f"<path d='{fd}' fill='none' stroke='{INK}' stroke-width='{30 * rise + 10:.0f}' stroke-linecap='round'/>")
        s.append(f"<path d='{fd}' fill='none' stroke='#b9c9e0' stroke-width='{30 * rise:.0f}' stroke-linecap='round'/>")

    # orilla (agua que llega a la arena)
    shore = 1470 + 12 * math.sin(t * 1.6)
    s.append(f"<path d='{wave_band(shore, 14, 0.008, 0.5)}' fill='#e7d3b0' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='{wave_band(shore + 120, 18, 0.006, 2.0)}' fill='#d8c099'/>")
    for sx, sy, kind in SHELLS:
        if kind:
            s.append(f"<path d='M{sx - 24} {sy} Q{sx} {sy - 40} {sx + 24} {sy} Z' fill='#ffd1dc' stroke='{INK}' stroke-width='6'/>")
        else:
            s.append(f"<circle cx='{sx}' cy='{sy}' r='16' fill='#f5e6c8' stroke='{INK}' stroke-width='6'/><circle cx='{sx}' cy='{sy}' r='6' fill='#c9a06a'/>")
    # huellas del cangrejo
    tr = seg(t, 0, 2.3)
    for i in range(10):
        fx = 1180 - i * 70
        if fx > lerp(1060, 560, tr) + 120:
            s.append(f"<circle cx='{fx}' cy='{1800 + 10 * (i % 2)}' r='7' fill='#bfa47a'/>")

    # rompiente luminosa (revelación)
    if t >= REVELACION:
        k = clamp((t - REVELACION) / 0.6)
        fy = shore - 10 + 40 * ease(k)
        s.append(f"<rect x='-60' y='{HOR + 120}' width='{W + 120}' height='{fy - HOR - 100:.0f}' fill='{NEON}' opacity='{0.22 * glow:.2f}'/>")
        s.append(f"<ellipse cx='540' cy='{fy:.0f}' rx='{lerp(500, 1000, ease(k)):.0f}' ry='{lerp(160, 340, ease(k)):.0f}' fill='url(#halo)'/>")
        foam = wave_band(fy, 22, 0.018, t * 4, bottom=fy + 60)
        s.append(f"<path d='{foam}' fill='{NEON}' opacity='{0.8 * glow:.2f}' filter='url(#blur)'/>")
        s.append(f"<path d='{foam}' fill='{mix('#bfefff', NEON, 0.6)}' stroke='{INK}' stroke-width='6' opacity='{0.95:.2f}'/>")
        s.append(f"<path d='{wave_band(fy + 8, 16, 0.025, t * 5 + 1, bottom=fy + 26)}' fill='#e8ffff'/>")
        # salpicaduras de luz
        for sxn, sp, sr, ph in SPARKS:
            kk = clamp((t - REVELACION) / 1.6)
            px = 540 + sxn * lerp(250, 620, kk)
            py = fy - sp * 420 * math.sin(math.pi * min(1, kk * 1.1)) + 30
            a = (1 - kk * 0.6) * (0.6 + 0.4 * math.sin(t * 8 + ph))
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{sr:.1f}' fill='{NEON}' opacity='{a:.2f}'/>")
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{sr * 0.45:.1f}' fill='#ffffff' opacity='{a:.2f}'/>")
        # agua brillante que se extiende por la arena
        s.append(f"<path d='{wave_band(fy + 40, 10, 0.02, t * 3, bottom=fy + 40 + 90 * ease(k))}' fill='{NEON}' opacity='{0.35 * glow:.2f}'/>")

    s.append(crab(t, glow))
    s.append("</g></svg>")
    return "".join(s)
