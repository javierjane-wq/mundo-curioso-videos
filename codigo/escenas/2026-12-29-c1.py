"""2026-12-29-c1 · Animales: el pez volador sale del agua y planea con sus grandes aletas pectorales
como alas hasta unos 200 m (NWF «Flying Fish»; National Geographic «Flying fish»).

Mar abierto. Un pez volador azul nada deprisa bajo el agua perseguido por un pez grande y hambriento.
A los 2,6 s salta fuera del agua, rasea la superficie batiendo la cola y a los 4,6 s abre sus enormes
aletas pectorales como alas y planea sobre las olas, que pasan cada vez más rápido. El perseguidor
se queda atrás. En la REVELACION el cielo se dora, las alas brillan, una estela de salpicaduras se
estira hasta perderse por la izquierda y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.6    # el pez planea a toda velocidad: cielo dorado y estela larguísima
MUSICA = 2

SURF = 1360          # nivel del mar
LEAP = 2.6           # sale del agua
OPEN = 4.6           # abre las aletas

rng = np.random.default_rng(1229)
BUBBLES = [(rng.uniform(0, 1100), rng.uniform(SURF + 40, 1880), rng.uniform(5, 12), rng.uniform(30, 80)) for _ in range(24)]
CLOUDS = [(150, 560, 1.3, 1.0), (720, 400, 1.0, 0.7), (470, 860, 0.85, 1.3), (1000, 760, 1.1, 0.9)]
SPARK = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 6.28)) for _ in range(14)]


def scroll(t):
    """Desplazamiento del mar (px): despacio al nadar, muy rápido al planear."""
    a = 160 * t
    b = 520 * max(0.0, t - LEAP)
    c = 650 * max(0.0, t - OPEN)
    d = 600 * max(0.0, t - REVELACION)
    return a + b + c + d


def fish_pos(t):
    x = lerp(150, 470, seg(t, 0, LEAP))
    y_sw = 1600 + 14 * math.sin(t * 3.2)
    # salto: sube a la superficie y rasea
    up = seg(t, LEAP - 0.3, LEAP + 0.6)
    y_taxi = SURF - 70 + 6 * math.sin(t * 18)
    glide = seg(t, OPEN - 0.1, OPEN + 0.9)
    y_glide = 1185 + 14 * math.sin(t * 2.2)
    y = lerp(lerp(y_sw, y_taxi, up), y_glide, glide)
    ang = -24 * (seg(t, LEAP - 0.4, LEAP) - seg(t, LEAP + 0.3, LEAP + 0.8)) - 8 * (seg(t, OPEN - 0.1, OPEN + 0.4) - seg(t, OPEN + 0.4, OPEN + 1.1))
    return x, y, ang


def nube(cx, cy, sc, col):
    return (f"<g transform='translate({cx:.0f},{cy}) scale({sc})'>"
            f"<path d='M-110 30 Q-120 -20 -60 -20 Q-40 -70 20 -50 Q60 -85 100 -35 Q150 -30 140 30 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def ola(y, amp, fase, off, paso=60):
    pts = []
    for i in range(0, 22):
        x = i * paso - 60
        pts.append(f"{x},{y + amp * math.sin((x + off) * 0.018 + fase):.1f}")
    return "L".join(pts)


def ala(open_k, glow):
    """Aleta pectoral grande (cara cercana). open_k 0 = plegada junto al cuerpo, 1 = abierta como un ala."""
    tip_x = lerp(-70, -175, open_k); tip_y = lerp(-20, -175, open_k)
    mid_x = lerp(-40, -40, open_k); mid_y = lerp(-10, -150, open_k)
    back_x = lerp(-95, -205, open_k); back_y = lerp(5, -60, open_k)
    fill = mix("#7fd3ff", "#ffe27a", glow)
    d = (f"M40 -8 Q{mid_x:.0f} {mid_y:.0f} {tip_x:.0f} {tip_y:.0f} "
         f"Q{back_x + 10:.0f} {(tip_y + back_y) / 2:.0f} {back_x:.0f} {back_y:.0f} Q-40 10 40 8 Z")
    g = [f"<path d='{d}' fill='{fill}' fill-opacity='0.92' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"]
    for k in (0.25, 0.5, 0.75):
        ex = lerp(tip_x, back_x, k); ey = lerp(tip_y, back_y, k)
        g.append(f"<path d='M36 0 Q{(36 + ex) / 2 - 10:.0f} {(ey) / 2 - 10:.0f} {ex:.0f} {ey:.0f}' stroke='{mix('#2f8fd0', '#f0a020', glow)}' stroke-width='4' fill='none' stroke-linecap='round'/>")
    return "".join(g)


def pez_volador(t, luz):
    x, y, ang = fish_pos(t)
    open_k = seg(t, OPEN, OPEN + 0.5) * (1 + 0.06 * math.sin(max(0, t - OPEN) * 7))
    flying = t > LEAP + 0.2
    wag_speed = 26 if (t < OPEN and flying) else (14 if t < LEAP else 5)
    wag = (16 if t < OPEN else 6) * math.sin(t * wag_speed)
    blink = 0.12 if ((t + 1.3) % 2.9) < 0.12 else 1.0
    sc = 1.3 + 0.1 * luz
    body = mix("#2f7fe0", "#2a6fe6", luz)
    g = []
    if luz > 0:
        g.append(f"<circle cx='{x:.0f}' cy='{y - 40:.0f}' r='{lerp(120, 330, luz):.0f}' fill='url(#halo)'/>")
    g.append(f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({sc:.3f})'>")
    # aleta pectoral lejana (asoma por detrás)
    if open_k > 0.05:
        g.append(f"<g transform='translate(20,-6) scale(0.8)' opacity='0.85'>{ala(open_k * 0.9, luz)}</g>")
    # cola ahorquillada: lóbulo de abajo más largo
    g.append(f"<g transform='translate(-150,0) rotate({wag:.1f})'>"
             f"<path d='M10 0 L-70 -58 Q-45 -10 -55 0 Q-60 20 -110 78 Z' fill='#5fb6ff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    # aletas pélvicas y dorsal pequeñas
    g.append(f"<path d='M-60 30 Q-100 70 -120 55 Q-95 40 -85 25 Z' fill='#5fb6ff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M-70 -38 Q-105 -70 -125 -40 Z' fill='#5fb6ff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cuerpo alargado (torpedo): lomo azul, vientre plateado
    g.append(f"<path d='M-160 0 Q-120 -50 20 -52 Q150 -50 178 -4 Q150 46 20 48 Q-120 44 -160 0 Z' fill='{body}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-140 8 Q-60 44 40 44 Q140 40 168 4 Q120 18 30 18 Q-70 18 -140 8 Z' fill='#e9f3ff'/>")
    g.append(f"<path d='M-160 0 Q-120 -50 20 -52 Q150 -50 178 -4 Q150 46 20 48 Q-120 44 -160 0 Z' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # brillo del lomo
    g.append(f"<path d='M-80 -30 Q20 -44 110 -30' stroke='#9fd8ff' stroke-width='8' fill='none' stroke-linecap='round'/>")
    # opérculo (agalla)
    g.append(f"<path d='M95 -38 Q75 0 95 36' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    # aleta pectoral cercana: el «ala»
    g.append(f"<g transform='translate(70,-2)'>{ala(open_k, luz)}</g>")
    # ojo grande
    er = lerp(24, 29, luz)
    g.append(f"<circle cx='130' cy='-14' r='{er + 7:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<g transform='translate(136,-14) scale(1,{blink})'><circle r='{er * 0.58:.1f}' fill='{INK}'/><circle cx='4' cy='-6' r='{er * 0.22:.1f}' fill='#fff'/></g>")
    # boca: sonrisa, y «¡yuju!» en la revelación
    if luz < 0.5:
        g.append(f"<path d='M160 16 Q168 24 176 14' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M152 12 Q166 34 178 10 Z' fill='#c2384a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g), x, y


def perseguidor(t):
    """Pez grande y hambriento, original: lomo verde azulado, mandíbula abierta, cejas fruncidas."""
    if t < LEAP:
        x = lerp(-110, 80, seg(t, 0, LEAP))
    else:
        x = 80 + 120 * math.sin(min(t - LEAP, 0.6) * 2.6) - 620 * max(0, t - LEAP - 0.4)
    if x < -420:
        return ""
    y = 1690 + 12 * math.sin(t * 2.6 + 1)
    jaw = 10 + 12 * abs(math.sin(t * 5))
    wag = 14 * math.sin(t * 11)
    blink = 0.12 if ((t + 2) % 3.4) < 0.12 else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale(0.95)'>"]
    g.append(f"<g transform='translate(-170,0) rotate({wag:.1f})'><path d='M10 0 L-80 -70 Q-55 0 -80 70 Z' fill='#2f9e8f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    g.append(f"<path d='M-120 -50 Q-40 -120 60 -70 Z' fill='#2f9e8f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-180 0 Q-120 -78 40 -80 Q170 -70 200 -10 L120 {jaw:.0f} Q170 40 150 60 Q40 84 -120 60 Q-170 40 -180 0 Z' fill='#3fb9a3' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-150 20 Q-40 62 120 46' stroke='#bdf0e0' stroke-width='14' fill='none' stroke-linecap='round'/>")
    for dx in range(135, 200, 18):
        g.append(f"<path d='M{dx} {-8 + (dx - 135) * 0.05:.0f} l8 14 l8 -14' fill='#ffffff' stroke='{INK}' stroke-width='3'/>")
    g.append(f"<circle cx='95' cy='-38' r='22' fill='#fff7d6' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<g transform='translate(102,-36) scale(1,{blink})'><circle r='11' fill='{INK}'/><circle cx='3' cy='-4' r='4' fill='#fff'/></g>")
    g.append(f"<path d='M70 -66 L118 -54' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    g.append(f"<path d='M-20 10 Q10 40 -10 50' stroke='{INK}' stroke-width='6' fill='#2f9e8f' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def salpicadura(cx, cy, k, sc=1.0):
    """Corona de gotas que sale en el instante k (0..1)."""
    if k <= 0 or k >= 1:
        return ""
    g = []
    for i in range(9):
        a = math.radians(-160 + i * 17.5)
        r = 40 + 170 * k * sc
        dx = math.cos(a) * r
        dy = math.sin(a) * r * 1.1 + 260 * k * k * sc
        g.append(f"<circle cx='{cx + dx:.0f}' cy='{cy + dy:.0f}' r='{(15 - 9 * k) * sc:.1f}' fill='#e8fbff' stroke='{INK}' stroke-width='4' opacity='{1 - k * 0.7:.2f}'/>")
    return "".join(g)


def frame(t):
    luz = seg(t, REVELACION, REVELACION + 0.5)
    off = scroll(t)
    top = mix("#45a8f0", "#ff9a4a", luz); midc = mix("#8fd6ff", "#ffc36b", luz); low = mix("#d6f2ff", "#fff0b8", luz)
    defs = (
        f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
        f"<stop offset='0.6' stop-color='{midc}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
        f"<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#1d9ad8', '#2a9fd0', luz)}'/>"
        f"<stop offset='1' stop-color='{mix('#0a4a86', '#0d4f8a', luz)}'/></linearGradient>"
        "<radialGradient id='halo'><stop offset='0' stop-color='#fff8c8' stop-opacity='0.9'/>"
        "<stop offset='0.5' stop-color='#ffe066' stop-opacity='0.45'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>"
        f"<radialGradient id='sun'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.9:.2f}'/><stop offset='1' stop-color='#fff2a8' stop-opacity='0'/></radialGradient>"
        f"<clipPath id='agua'><rect x='-200' y='{SURF}' width='{W + 400}' height='{H}'/></clipPath>"
    )
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    fx, fy, _ = fish_pos(t)
    z = 1 + 0.17 * seg(t, REVELACION - 0.1, 8.0)
    s.append(f"<g transform='translate({fx:.1f},{fy:.1f}) scale({z:.4f}) translate({-fx:.1f},{-fy:.1f})'>")
    # sol (crece y se dora en la revelación)
    sr = lerp(80, 115, luz)
    s.append(f"<circle cx='860' cy='{lerp(700, 900, luz):.0f}' r='{sr * 2.8:.0f}' fill='url(#sun)'/>"
             f"<circle cx='860' cy='{lerp(700, 900, luz):.0f}' r='{sr:.0f}' fill='{mix('#fff4b0', '#ffe066', luz)}' stroke='{mix('#ffd04a', '#ff8a2a', luz)}' stroke-width='8'/>")
    # nubes que pasan (más deprisa al planear)
    for ccx, ccy, sc, sp in CLOUDS:
        xx = (ccx - off * 0.12 * sp) % 1500 - 220
        s.append(nube(xx, ccy, sc, mix("#ffffff", "#fff1dc", luz)))
    # islita lejana
    ix = (900 - off * 0.25) % 2400 - 300
    s.append(f"<path d='M{ix - 170:.0f} {SURF - 20} Q{ix - 60:.0f} {SURF - 120} {ix + 40:.0f} {SURF - 95} Q{ix + 120:.0f} {SURF - 140} {ix + 190:.0f} {SURF - 20} Z' fill='{mix('#6fc27a', '#c7a65a', luz * 0.4)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M{ix + 50:.0f} {SURF - 100} L{ix + 60:.0f} {SURF - 190}' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
             f"<path d='M{ix + 60:.0f} {SURF - 190} q-50 -10 -70 25 M{ix + 60:.0f} {SURF - 190} q50 -15 70 20 M{ix + 60:.0f} {SURF - 190} q-10 -40 -40 -55 M{ix + 60:.0f} {SURF - 190} q20 -40 50 -45' stroke='#2f9a4a' stroke-width='14' fill='none' stroke-linecap='round'/>")
    # gaviotas lejanas
    for i, (gx0, gy0) in enumerate(((260, 960), (430, 1010))):
        gx = (gx0 - off * 0.05) % 1300 - 100 + 20 * math.sin(t + i)
        f = 10 * math.sin(t * 5 + i)
        s.append(f"<path d='M{gx - 24:.0f} {gy0 + f:.0f} Q{gx - 11:.0f} {gy0 - 13:.0f} {gx:.0f} {gy0:.0f} Q{gx + 11:.0f} {gy0 - 13:.0f} {gx + 24:.0f} {gy0 + f:.0f}' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    # mar (las olas se desplazan con la velocidad)
    s.append(f"<path d='M-60 {SURF}L{ola(SURF, 12, 0, off)}L1200 {SURF}L1200 {H + 200} L-60 {H + 200} Z' fill='url(#sea)' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # crestas de espuma que pasan
    for i in range(7):
        cx = (i * 230 - off * 0.9) % 1610 - 150
        cy = SURF + 60 + (i % 3) * 45
        s.append(f"<path d='M{cx:.0f} {cy} q30 -18 60 0 q30 -18 60 0' stroke='#bfefff' stroke-width='7' fill='none' stroke-linecap='round' opacity='0.8'/>")
    # rayos de luz bajo el agua
    for i, lx in enumerate((160, 480, 820)):
        sh = 30 * math.sin(t * 0.9 + i)
        s.append(f"<path d='M{lx + sh:.0f} {SURF + 12} L{lx + 90 + sh:.0f} {SURF + 12} L{lx + 10 + sh:.0f} 1920 L{lx - 110 + sh:.0f} 1920 Z' fill='#ffffff' opacity='0.07'/>")
    # burbujas
    for px, py, pr, sp in BUBBLES:
        yy = (py - t * sp - SURF - 30) % (1900 - SURF - 30) + SURF + 30
        xx = (px - off * 0.6) % 1200 - 60
        s.append(f"<circle cx='{xx + 10 * math.sin(t * 2 + px):.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#e6fbff' opacity='0.45' stroke='#ffffff' stroke-width='2'/>")
    # perseguidor bajo el agua
    s.append(f"<g clip-path='url(#agua)'>{perseguidor(t)}</g>")
    # estela de toques en el agua (larguísima en la revelación)
    if t > LEAP + 0.3:
        n = 6 + int(14 * luz)
        for i in range(n):
            ex = fx - 280 - i * 110 - (off % 110)
            if ex < -120:
                continue
            op = clamp(1 - i / (n + 1)) * (0.55 + 0.45 * luz)
            col = mix("#e8fbff", "#fff3a8", luz)
            s.append(f"<ellipse cx='{ex:.0f}' cy='{SURF + 2}' rx='{lerp(30, 42, luz) - i * 0.8:.0f}' ry='{lerp(10, 14, luz):.0f}' fill='{col}' stroke='{INK}' stroke-width='4' opacity='{op:.2f}'/>")
    # salpicadura de la salida
    s.append(salpicadura(470, SURF, (t - LEAP) / 0.9))
    # el pez rasea: la cola toca el agua y deja gotitas
    if LEAP + 0.5 < t < OPEN + 0.3:
        for i in range(5):
            k = ((t * 3 + i * 0.2) % 1.0)
            dx = fx - 290 - k * 160
            dy = SURF - 20 - 60 * math.sin(math.pi * k)
            s.append(f"<circle cx='{dx:.0f}' cy='{dy:.0f}' r='{11 - 7 * k:.1f}' fill='#e8fbff' stroke='{INK}' stroke-width='3'/>")
    # líneas de velocidad al planear
    sp_k = seg(t, OPEN, OPEN + 0.6)
    if sp_k > 0:
        for i in range(6):
            ly = fy - 120 + i * 48
            ph = (t * 3.2 + i * 0.37) % 1.0
            lx = fx - 320 - ph * 500
            ln = lerp(90, 220, luz)
            s.append(f"<line x1='{lx:.0f}' y1='{ly:.0f}' x2='{lx - ln:.0f}' y2='{ly:.0f}' stroke='{mix('#ffffff', '#fff3a8', luz)}' stroke-width='8' stroke-linecap='round' opacity='{0.75 * sp_k * (1 - ph):.2f}'/>")
    # protagonista
    pv, _, _ = pez_volador(t, luz)
    s.append(pv)
    # destellos en la revelación
    if luz > 0:
        for i, (ax, ay, ph) in enumerate(SPARK):
            k = (t * 1.3 + ph) % 1.0
            sx = fx + ax * 260; sy = fy - 30 + ay * 170
            r = 10 + 12 * math.sin(math.pi * k)
            s.append(f"<path d='M{sx:.0f} {sy - r:.0f} L{sx + r * 0.3:.0f} {sy - r * 0.3:.0f} L{sx + r:.0f} {sy:.0f} L{sx + r * 0.3:.0f} {sy + r * 0.3:.0f} L{sx:.0f} {sy + r:.0f} L{sx - r * 0.3:.0f} {sy + r * 0.3:.0f} L{sx - r:.0f} {sy:.0f} L{sx - r * 0.3:.0f} {sy - r * 0.3:.0f} Z' fill='#fff7b0' opacity='{luz * math.sin(math.pi * k):.2f}'/>")
    # espuma delante
    s.append(f"<path d='M-60 {SURF + 8}L{ola(SURF + 8, 8, 1.7, off * 1.1)}' fill='none' stroke='#ffffff' stroke-width='6' opacity='0.6'/>")
    s.append("</g></svg>")
    return "".join(s)
