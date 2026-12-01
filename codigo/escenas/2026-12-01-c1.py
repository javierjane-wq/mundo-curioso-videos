"""Zorro ártico: en verano es marrón y en invierno su pelaje se vuelve BLANCO (camuflaje en la nieve).

0-2,2 s  el zorro entra trotando por la tundra de verano (hierba, flores, mariposas, cielo azul).
2,2-5 s  se para, mueve la cola y mira alrededor: verano normal.
5-7,3 s  el cielo se nubla, empieza a nevar y la tundra se cubre de blanco; el zorro mira arriba.
7,3 s    REVELACION: su pelaje pasa a blanco con destellos, cielo invernal luminoso y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.3    # el pelaje se vuelve blanco: golpe musical
MUSICA = 2

rng = np.random.default_rng(12)
FLOCOS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 11), rng.uniform(110, 230), rng.uniform(0, 6.28),
           rng.uniform(0, 1)) for _ in range(150)]
FLORES = [(rng.uniform(30, 1050), rng.uniform(1330, 1880), rng.choice(["#ff7eb6", "#ffd23f", "#ffffff", "#c08bff"]))
          for _ in range(34)]
HIERBA = [(rng.uniform(0, W), rng.uniform(1300, 1900), rng.uniform(0.7, 1.3), rng.uniform(0, 6.28)) for _ in range(40)]
ROCAS = [(130, 1600, 70), (950, 1520, 52), (880, 1850, 80), (300, 1880, 46)]


def fox(t, k):
    """Zorro ártico original visto de lado (mira a la derecha), cabeza en 3/4. k=0 verano, k=1 invierno."""
    walk = seg(t, 0, 2.2)
    x = lerp(-300, 560, walk)
    trotting = t < 2.2
    bob = 7 * abs(math.sin(t * 9)) if trotting else 2.5 * math.sin(t * 2.6)
    leg = 24 * math.sin(t * 18) if trotting else 0
    # saltito de alegría en la revelación
    hop = 70 * math.sin(math.pi * clamp((t - REVELACION) / 0.55)) if t > REVELACION else 0
    sc = 1.38 * (1 + 0.06 * math.sin(math.pi * clamp((t - REVELACION) / 0.55)))
    fur = mix("#9a6b45", "#ffffff", k)
    fur2 = mix("#7a5236", "#eef3fa", k)       # patas y patas lejanas
    cream = mix("#ecd9b4", "#ffffff", k)
    shade = mix("#86603f", "#dde8f4", k)      # pelo lejano
    inner = mix("#c98a6a", "#f6c7cf", k)
    look_up = seg(t, 5.4, 6.2) * (1 - seg(t, 7.3, 7.8))
    tilt = lerp(0, -16, look_up) + (4 * math.sin(t * 2.2) if not trotting else 0)
    tail = 10 * math.sin(t * 5) + (6 if trotting else 0)
    ear = 8 * max(0, math.sin(t * 3.1 + 1)) ** 8
    blink = 0.12 if (t % 2.7) < 0.13 else 1.0
    g = [f"<g transform='translate({x:.1f},{1640 - bob - hop:.1f}) scale({sc:.4f})'>"]
    g.append(f"<ellipse cx='0' cy='{8 + (hop / sc):.1f}' rx='{230 - hop:.0f}' ry='22' fill='#000' opacity='0.18'/>")
    # patas lejanas (más oscuras)
    for lx, a in ((-62, -leg), (92, leg)):
        g.append(f"<g transform='translate({lx},-112) rotate({a:.1f})'>"
                 f"<rect x='-16' y='0' width='32' height='112' rx='15' fill='{shade}' stroke='{INK}' stroke-width='7'/>"
                 f"<ellipse cx='6' cy='108' rx='24' ry='13' fill='{shade}' stroke='{INK}' stroke-width='6'/></g>")
    # cola tupida
    g.append(f"<g transform='translate(-110,-140) rotate({tail:.1f})'>"
             f"<path d='M10 -10 C -50 -70 -170 -90 -235 -30 C -275 10 -255 75 -195 72 C -130 68 -60 40 10 30 Z' "
             f"fill='{fur}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-235 -30 C -275 10 -255 75 -195 72 C -215 50 -225 10 -235 -30 Z' fill='{cream}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M-60 -40 Q-110 -45 -150 -20 M-80 20 Q-130 25 -170 40' fill='none' stroke='{shade}' stroke-width='6' stroke-linecap='round'/></g>")
    # cuerpo
    g.append(f"<path d='M-130 -125 C -135 -205 -30 -215 50 -205 C 135 -195 170 -150 160 -100 C 150 -62 100 -55 30 -58 "
             f"C -40 -58 -128 -50 -130 -125 Z' fill='{fur}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-80 -70 C -40 -50 50 -50 110 -70 C 90 -90 -50 -92 -80 -70 Z' fill='{cream}'/>")
    g.append(f"<path d='M-50 -172 Q-15 -162 15 -177 M-95 -142 Q-70 -132 -45 -144' fill='none' stroke='{shade}' stroke-width='6' stroke-linecap='round'/>")
    # patas cercanas
    for lx, a in ((-92, leg), (122, -leg)):
        g.append(f"<g transform='translate({lx},-112) rotate({a:.1f})'>"
                 f"<rect x='-18' y='0' width='36' height='112' rx='16' fill='{fur2}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<ellipse cx='7' cy='108' rx='27' ry='14' fill='{fur2}' stroke='{INK}' stroke-width='7'/></g>")
    # pecho esponjoso
    g.append(f"<path d='M105 -210 C 160 -195 182 -145 168 -98 C 152 -78 124 -92 114 -122 C 102 -152 90 -185 105 -210 Z' "
             f"fill='{cream}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cabeza
    g.append(f"<g transform='translate(150,-245) rotate({tilt:.1f})'>")
    g.append(f"<g transform='rotate({-ear:.1f},-40,-50)'><path d='M-76 -26 L-66 -138 L-14 -66 Z' fill='{fur}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-62 -42 L-58 -106 L-30 -66 Z' fill='{inner}'/></g>")
    g.append(f"<path d='M0 -68 L52 -140 L66 -30 Z' fill='{fur}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M16 -64 L48 -110 L54 -42 Z' fill='{inner}'/>")
    g.append(f"<path d='M-78 0 C -80 -58 -35 -80 8 -78 C 52 -76 82 -50 82 -5 C 82 34 55 60 10 62 C -38 64 -76 42 -78 0 Z' "
             f"fill='{fur}' stroke='{INK}' stroke-width='{LW}'/>")
    # mejillas claras y hocico
    g.append(f"<path d='M-62 18 C -40 60 30 66 70 30 C 40 40 -20 42 -62 18 Z' fill='{cream}'/>")
    g.append(f"<path d='M30 -8 C 70 -14 108 0 130 12 C 122 34 84 48 32 44 C 18 30 18 6 30 -8 Z' fill='{cream}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='126' cy='12' rx='14' ry='11' fill='#1e1512' stroke='{INK}' stroke-width='4'/>"
             f"<circle cx='121' cy='8' r='4' fill='#fff' opacity='0.8'/>")
    g.append(f"<path d='M92 34 Q104 42 116 32' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # ojos
    for ex, ey, r in ((-14, -14, 15), (36, -16, 16)):
        g.append(f"<g transform='translate({ex},{ey}) scale(1,{blink})'>"
                 f"<ellipse rx='{r - 2}' ry='{r + 2}' fill='#1e1512'/>"
                 f"<circle cx='-4' cy='-7' r='5.5' fill='#fff'/><circle cx='4' cy='6' r='2.5' fill='#fff' opacity='0.7'/></g>")
    g.append(f"<ellipse cx='-34' cy='22' rx='14' ry='8' fill='#ff9aa8' opacity='0.55'/>"
             f"")
    g.append("</g></g>")
    return "".join(g)


def nube(cx, cy, sc, col):
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({sc})'>"
            f"<path d='M0 40 Q10 -10 70 0 Q100 -45 160 -5 Q220 -20 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def destello(cx, cy, r, op):
    return (f"<path d='M{cx} {cy - r} L{cx + r * 0.22:.1f} {cy - r * 0.22:.1f} L{cx + r} {cy} L{cx + r * 0.22:.1f} {cy + r * 0.22:.1f} "
            f"L{cx} {cy + r} L{cx - r * 0.22:.1f} {cy + r * 0.22:.1f} L{cx - r} {cy} L{cx - r * 0.22:.1f} {cy - r * 0.22:.1f} Z' "
            f"fill='#fffbe0' stroke='{INK}' stroke-width='4' opacity='{op:.2f}'/>")


def frame(t):
    gris = seg(t, 4.8, 6.0) * (1 - seg(t, 7.1, 8.0))     # cielo nublado
    nieve = seg(t, 5.4, 7.5)                              # suelo cubierto
    inv = seg(t, 7.1, 8.0)                                # cielo de invierno luminoso
    k = seg(t, REVELACION - 0.15, REVELACION + 0.45)      # pelaje blanco
    top = mix(mix("#3fa9ef", "#7fbde8", inv), "#6e7f94", gris)
    low = mix(mix("#c4ecff", "#eef8ff", inv), "#c7d0da", gris)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'><defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='sol'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.9'/><stop offset='1' stop-color='#ffd36b' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.85 * k:.3f}'/>"
         f"<stop offset='0.5' stop-color='#bfe6ff' stop-opacity='{0.45 * k:.3f}'/><stop offset='1' stop-color='#bfe6ff' stop-opacity='0'/></radialGradient>",
         f"</defs><rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.12 * seg(t, 7.1, 8.2)
    s.append(f"<g transform='translate(540,1440) scale({z:.4f}) translate(-540,-1440)'>")
    # sol (verano) y sol pálido (invierno)
    sol_op = 1 - gris
    s.append(f"<circle cx='860' cy='760' r='230' fill='url(#sol)' opacity='{sol_op:.2f}'/>")
    s.append(f"<circle cx='860' cy='760' r='85' fill='{mix('#ffe066', '#fff7dc', inv)}' stroke='{INK}' stroke-width='7' opacity='{sol_op:.2f}'/>")
    # nubes que pasan
    for i, (cx, cy, sc) in enumerate([(150, 640, 1.3), (700, 520, 1.0), (420, 820, 0.9)]):
        dx = (t * 16 * (1 + 0.3 * i)) % 1500 - 300
        col = mix(mix("#ffffff", "#f4f9ff", inv), "#a3afbd", gris)
        s.append(nube(cx + dx - 300, cy, sc * (1 + 0.25 * gris), col))
    # montañas lejanas
    m1 = mix("#6f8fb0", "#c9dcef", nieve); cap = "#ffffff"
    s.append(f"<path d='M-20 1180 L160 960 L300 1090 L470 900 L640 1080 L800 950 L1100 1170 L1100 1300 L-20 1300 Z' fill='{m1}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    capk = 0.35 + 0.65 * nieve
    for px, py in ((160, 960), (470, 900), (800, 950)):
        w = 70 * capk; h = 80 * capk
        s.append(f"<path d='M{px - w:.0f} {py + h:.0f} L{px} {py} L{px + w:.0f} {py + h:.0f} L{px + w * 0.4:.0f} {py + h * 0.8:.0f} L{px} {py + h:.0f} L{px - w * 0.4:.0f} {py + h * 0.8:.0f} Z' fill='{cap}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # tundra: colinas
    g1 = mix("#93b54e", "#e6f0fb", nieve); g2 = mix("#7ea43f", "#f3f8ff", nieve); g3 = mix("#a3c25a", "#ffffff", nieve)
    s.append(f"<path d='M-20 1250 Q260 1170 560 1240 T1100 1220 L1100 1920 L-20 1920 Z' fill='{g1}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-20 1400 Q300 1320 620 1390 T1100 1370 L1100 1920 L-20 1920 Z' fill='{g2}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-20 1560 Q320 1490 640 1550 T1100 1530 L1100 1920 L-20 1920 Z' fill='{g3}' stroke='{INK}' stroke-width='{LW}'/>")
    # sombras azuladas de la nieve
    if nieve > 0.05:
        s.append(f"<path d='M-20 1600 Q260 1570 520 1610 T1100 1590' fill='none' stroke='#cfe0f2' stroke-width='14' opacity='{nieve:.2f}'/>")
    # hierba y flores (desaparecen con la nieve)
    fl = 1 - seg(t, 5.6, 7.2)
    if fl > 0.02:
        for hx, hy, hs, ph in HIERBA:
            sw = 8 * math.sin(t * 2.5 + ph)
            s.append(f"<g transform='translate({hx:.0f},{hy:.0f}) scale({hs:.2f})' opacity='{fl:.2f}'>"
                     f"<path d='M-10 0 Q{-14 + sw:.1f} -30 {-18 + sw:.1f} -46 M0 0 Q{sw:.1f} -36 {2 + sw:.1f} -58 M10 0 Q{14 + sw:.1f} -28 {20 + sw:.1f} -42' "
                     f"fill='none' stroke='#4f7a26' stroke-width='6' stroke-linecap='round'/></g>")
        for fx, fy, fc in FLORES:
            s.append(f"<g opacity='{fl:.2f}'><circle cx='{fx:.0f}' cy='{fy:.0f}' r='11' fill='{fc}' stroke='{INK}' stroke-width='4'/>"
                     f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='4' fill='#ff9f1c'/></g>")
    # rocas con gorro de nieve
    for rx, ry, rr in ROCAS:
        s.append(f"<ellipse cx='{rx}' cy='{ry}' rx='{rr}' ry='{rr * 0.62:.0f}' fill='{mix('#8a8f98', '#9aa6b4', nieve)}' stroke='{INK}' stroke-width='7'/>")
        if nieve > 0.02:
            s.append(f"<path d='M{rx - rr * 0.85:.0f} {ry - rr * 0.22:.0f} Q{rx} {ry - rr * (0.62 + 0.35 * nieve):.0f} {rx + rr * 0.85:.0f} {ry - rr * 0.22:.0f} "
                     f"Q{rx} {ry - rr * 0.32:.0f} {rx - rr * 0.85:.0f} {ry - rr * 0.22:.0f} Z' fill='#ffffff' stroke='{INK}' stroke-width='5' opacity='{nieve:.2f}'/>")
    # halo de la revelación
    if k > 0.01:
        s.append(f"<circle cx='550' cy='1420' r='{lerp(200, 560, k):.0f}' fill='url(#halo)'/>")
    # huellas en verano / en nieve
    tr = seg(t, 0.3, 2.2)
    if tr > 0:
        s.append(f"<path d='M80 1665 L{lerp(80, 380, tr):.0f} 1665' stroke='{mix('#6d8f35', '#c3d6ea', nieve)}' stroke-width='12' stroke-dasharray='16 22' stroke-linecap='round'/>")
    # mariposas (se van cuando se nubla)
    for i, (bx, by) in enumerate(((300, 1250), (820, 1330))):
        ida = seg(t, 4.8, 6.0)
        px = bx + 60 * math.sin(t * 1.7 + i * 2) + ida * (700 if i else -700)
        py = by + 30 * math.sin(t * 3.1 + i) - ida * 300
        fl2 = abs(math.sin(t * 14 + i))
        col = "#ffb703" if i else "#ff6fb5"
        s.append(f"<g transform='translate({px:.0f},{py:.0f})'>"
                 f"<ellipse cx='-14' cy='0' rx='{16 * fl2 + 3:.1f}' ry='20' fill='{col}' stroke='{INK}' stroke-width='4'/>"
                 f"<ellipse cx='14' cy='0' rx='{16 * fl2 + 3:.1f}' ry='20' fill='{col}' stroke='{INK}' stroke-width='4'/>"
                 f"<rect x='-4' y='-16' width='8' height='32' rx='4' fill='{INK}'/></g>")
    s.append(fox(t, k))
    # vaho del zorro en invierno
    if t > 6.0:
        ph = (t * 0.9) % 1
        s.append(f"<circle cx='{560 + 1.38 * 300 + 40 * ph:.0f}' cy='{1640 - 1.38 * 235 - 30 * ph:.0f}' r='{12 + 26 * ph:.0f}' fill='#ffffff' opacity='{0.6 * (1 - ph) * seg(t, 6.0, 6.5):.2f}'/>")
    # destellos de la revelación
    if t > REVELACION:
        a = clamp((t - REVELACION) / 0.6)
        for i in range(8):
            ang = i * math.pi / 4 + 0.3
            rr = lerp(120, 420, ease(a))
            op = 1 - seg(t, REVELACION + 1.2, REVELACION + 2.2)
            tw = 0.7 + 0.3 * math.sin(t * 9 + i)
            s.append(destello(550 + rr * math.cos(ang), 1390 + rr * 0.8 * math.sin(ang), 40 * tw, op))
    # copos de nieve
    nv = seg(t, 4.9, 6.2)
    if nv > 0.01:
        for i, (fx, fy, fr, sp, ph, u) in enumerate(FLOCOS):
            if u > nv: continue
            yy = (fy + t * sp) % (H + 40) - 20
            xx = fx + 25 * math.sin(t * 1.5 + ph)
            op = 0.95 if yy > 1000 else 0.55
            s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{fr:.1f}' fill='#ffffff' opacity='{op}' stroke='#9fb6cc' stroke-width='1.5'/>")
    s.append("</g></svg>")
    return "".join(s)
