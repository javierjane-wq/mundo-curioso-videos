"""2026-12-16-c3 · En algunos tramos de la Gran Muralla (dinastía Ming) la argamasa que une los
ladrillos se hizo con sopa de arroz glutinoso mezclada con cal (Zhang Bingjian, Univ. de Zhejiang,
Accounts of Chemical Research 2010; NatGeo; ACerS).

La Gran Muralla serpentea por montes verdes con una torre de vigía. Una olla de arroz con cara entra
dando saltitos y humeando. Luego lanza bolas de arroz a la muralla y las juntas entre los ladrillos
se van rellenando de blanco. En la REVELACION las juntas brillan doradas, salen chispas de granos de
arroz, la olla salta feliz y la cámara se acerca a la muralla.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.2    # las juntas de arroz brillan: golpe musical
MUSICA = 2

rng = np.random.default_rng(1644)
NUBES = [(80, 520, 1.3, 0.0), (650, 330, 1.0, 1.0), (420, 760, 0.9, 2.0), (900, 640, 1.15, 3.0)]
PAJAROS = [(rng.uniform(0, 1), rng.uniform(420, 820), rng.uniform(0, 6.28)) for _ in range(4)]
FLORES = [(rng.uniform(420, 1060), rng.uniform(1640, 1900), rng.choice(["#ff6f91", "#ffd23f", "#ffffff", "#c38bff"])) for _ in range(16)]
CHISPAS = [(rng.uniform(0, 1080), rng.uniform(1260, 1560), rng.uniform(0, 6.28), rng.uniform(8, 15)) for _ in range(40)]
GRANOS = [(rng.uniform(0, 6.28), rng.uniform(120, 420), rng.uniform(0, 6.28)) for _ in range(34)]

# muralla de delante
WT, WB = 1300, 1580          # parte alta y base del muro
FILA = 56; LAD = 128; JUNTA = 12
POT_X, POT_Y = 300, 1690     # olla (centro de la boca)


def nube(x, y, sc):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc})'>"
            f"<path d='M0 60 Q-10 10 45 15 Q60 -30 115 -5 Q160 -30 190 15 Q240 15 230 60 Z' fill='#ffffff' "
            f"stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def relleno(x, t):
    """0 = junta vacía (oscura), 1 = rellena de arroz; avanza de izquierda a derecha entre 5,2 y 7,0 s."""
    a = 5.2 + 1.5 * (x / W)
    return seg(t, a, a + 0.45)


def muralla(t, brillo):
    s = []
    # cara del muro (color de junta vacía debajo)
    s.append(f"<rect x='-20' y='{WT}' width='{W + 40}' height='{WB - WT}' fill='#4a4038' stroke='{INK}' stroke-width='{LW}'/>")
    # juntas: se rellenan de arroz (blanco) y en la revelación brillan doradas
    juntas = []
    filas = list(range(WT + JUNTA // 2, WB - 10, FILA))
    for i, y in enumerate(filas):
        off = 0 if i % 2 == 0 else -LAD // 2
        x = off
        while x < W + 20:
            k = relleno(x + LAD / 2, t)
            if k > 0.01:
                col = mix(mix("#4a4038", "#fffdf5", k), "#fff1a8", brillo)
                juntas.append(f"<rect x='{x - JUNTA:.0f}' y='{y - JUNTA:.0f}' width='{LAD + JUNTA:.0f}' height='{FILA:.0f}' fill='{col}'/>")
            x += LAD
    s.extend(juntas)
    # resplandor dorado de las juntas
    if brillo > 0.01:
        s.append(f"<rect x='-20' y='{WT}' width='{W + 40}' height='{WB - WT}' fill='#ffd54a' opacity='{0.12 * brillo:.2f}'/>")
    # ladrillos
    for i, y in enumerate(filas):
        off = 0 if i % 2 == 0 else -LAD // 2
        x = off
        j = 0
        while x < W + 20:
            tono = ["#a68866", "#b09270", "#9c7f5f"][(i + j) % 3]
            s.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='{LAD - JUNTA}' height='{FILA - JUNTA}' rx='5' fill='{tono}' stroke='{INK}' stroke-width='4'/>")
            s.append(f"<rect x='{x + 8:.0f}' y='{y + 6:.0f}' width='{LAD - JUNTA - 40}' height='8' rx='4' fill='#c6ab88' opacity='0.8'/>")
            x += LAD; j += 1
    # brillo que recorre las juntas
    if brillo > 0.01:
        for y in filas:
            s.append(f"<line x1='-20' y1='{y - JUNTA / 2:.0f}' x2='{W + 20}' y2='{y - JUNTA / 2:.0f}' stroke='#fffbe0' "
                     f"stroke-width='{6 + 8 * brillo * (0.6 + 0.4 * math.sin(t * 9 + y)):.1f}' opacity='{0.9 * brillo:.2f}'/>")
    # almenas
    for mx in range(-20, W + 40, 120):
        s.append(f"<rect x='{mx}' y='{WT - 74}' width='76' height='80' rx='6' fill='#c2aa86' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<rect x='{mx + 10}' y='{WT - 64}' width='30' height='10' rx='4' fill='#d8c6a6'/>")
    s.append(f"<rect x='-20' y='{WT - 14}' width='{W + 40}' height='28' fill='#a88f6c' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(s)


def torre(t):
    """Torre de vigía sobre la muralla, a la derecha, con bandera roja ondeando."""
    x0, x1, top = 650, 960, 1040
    s = [f"<rect x='{x0}' y='{top}' width='{x1 - x0}' height='{WT - 74 - top + 6}' fill='#c7b08c' stroke='{INK}' stroke-width='{LW}'/>"]
    for yy in range(top + 50, WT - 74, 50):
        s.append(f"<line x1='{x0 + 6}' y1='{yy}' x2='{x1 - 6}' y2='{yy}' stroke='#a8916d' stroke-width='5'/>")
    for ax in (720, 850):
        s.append(f"<path d='M{ax} {WT - 80} L{ax} 1130 Q{ax + 35} 1085 {ax + 70} 1130 L{ax + 70} {WT - 80} Z' fill='#3b2e26' stroke='{INK}' stroke-width='7'/>")
    for mx in range(x0 - 10, x1, 64):
        s.append(f"<rect x='{mx}' y='{top - 46}' width='42' height='50' rx='5' fill='#c7b08c' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='{x0 - 14}' y='{top - 8}' width='{x1 - x0 + 28}' height='22' fill='#a88f6c' stroke='{INK}' stroke-width='7'/>")
    # bandera
    fx, fy = 900, top - 46
    s.append(f"<line x1='{fx}' y1='{fy}' x2='{fx}' y2='{fy - 150}' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    w1 = 14 * math.sin(t * 5); w2 = 14 * math.sin(t * 5 + 1.6)
    s.append(f"<path d='M{fx} {fy - 148} Q{fx + 45} {fy - 148 + w1} {fx + 95} {fy - 140 + w2} L{fx + 95} {fy - 92 + w2} "
             f"Q{fx + 45} {fy - 100 + w1} {fx} {fy - 96} Z' fill='#e8483f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    return "".join(s)


def olla(t, feliz):
    """Olla de barro original con arroz glutinoso, cara, humo y fuego debajo."""
    x = lerp(-110, POT_X, seg(t, 0, 1.5))
    hop = -abs(math.sin(t * 7)) * 40 if t < 1.5 else 0
    hop += -70 * math.sin(math.pi * clamp((t - 7.2) / 0.5)) - 30 * abs(math.sin((t - 7.7) * 6)) * seg(t, 7.7, 7.8)
    sq = 1 + 0.04 * math.sin(t * 3)
    blink = 0.12 if (t % 2.9) < 0.13 else 1.0
    look = lerp(0, 16, seg(t, 2.6, 3.4))
    y = POT_Y + hop
    s = []
    # fuego (no se mueve con el salto)
    s.append(f"<ellipse cx='{x:.0f}' cy='1895' rx='200' ry='22' fill='#000' opacity='0.22'/>")
    for i, fx in enumerate((-70, 0, 70)):
        fl = 1 + 0.25 * math.sin(t * 13 + i * 2)
        s.append(f"<g transform='translate({x + fx:.0f},1900) scale(1,{fl:.2f})'>"
                 f"<path d='M-34 0 Q-40 -50 0 -95 Q40 -50 34 0 Z' fill='#ff8a2a' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M-16 0 Q-18 -30 0 -55 Q18 -30 16 0 Z' fill='#ffd23f'/></g>")
    s.append(f"<g transform='translate({x:.0f},{y:.0f}) scale({sq:.3f},{2 - sq:.3f})'>")
    # cuerpo de la olla
    s.append(f"<path d='M-200 0 Q-215 150 -90 175 L90 175 Q215 150 200 0 Z' fill='#c4633a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M-160 40 Q-165 120 -100 145' fill='none' stroke='#e08a5c' stroke-width='14' stroke-linecap='round'/>")
    # asas
    for sx in (-1, 1):
        s.append(f"<path d='M{sx*195} 30 Q{sx*250} 40 {sx*235} 85 Q{sx*225} 100 {sx*192} 90' fill='none' stroke='{INK}' stroke-width='{LW + 4}' stroke-linecap='round'/>")
        s.append(f"<path d='M{sx*195} 30 Q{sx*250} 40 {sx*235} 85 Q{sx*225} 100 {sx*192} 90' fill='none' stroke='#a54e2c' stroke-width='{LW - 3}' stroke-linecap='round'/>")
    # arroz (montaña blanca) y borde
    s.append(f"<path d='M-190 0 Q-150 -70 -60 -60 Q0 -100 70 -62 Q150 -72 190 0 Z' fill='#fbf8ee' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for gx, gy in ((-110, -30), (-50, -55), (20, -70), (80, -45), (130, -25), (-10, -25), (55, -20)):
        s.append(f"<ellipse cx='{gx}' cy='{gy}' rx='13' ry='7' fill='#ffffff' stroke='#d9d2bf' stroke-width='3' transform='rotate({(gx*7)%60-30} {gx} {gy})'/>")
    s.append(f"<rect x='-222' y='-10' width='444' height='34' rx='16' fill='#a54e2c' stroke='{INK}' stroke-width='{LW}'/>")
    # cucharón de madera
    s.append(f"<g transform='rotate({-18 + 6*math.sin(t*2.4) - 40*seg(t, 5.0, 5.3) + 40*seg(t, 5.3, 5.6) - 40*seg(t, 5.8, 6.1) + 40*seg(t, 6.1, 6.4) - 40*seg(t, 6.6, 6.9) + 40*seg(t, 6.9, 7.2)} 120 -40)'>"
             f"<rect x='110' y='-230' width='24' height='200' rx='10' fill='#b98552' stroke='{INK}' stroke-width='7'/>"
             f"<ellipse cx='122' cy='-30' rx='40' ry='26' fill='#b98552' stroke='{INK}' stroke-width='7'/></g>")
    # cara
    for ex in (-70, 50):
        s.append(f"<ellipse cx='{ex}' cy='75' rx='34' ry='38' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<g transform='translate({ex + look:.1f},{78 - 6*seg(t, 2.6, 3.4):.1f}) scale(1,{blink})'><circle r='19' fill='{INK}'/>"
                 f"<circle cx='-6' cy='-7' r='7' fill='#fff'/></g>")
    boca = lerp(18, 48, feliz)
    s.append(f"<path d='M-40 125 Q-10 {125 + boca:.0f} 20 125' fill='{mix('#c4633a', '#7a2a1e', feliz)}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    for cx in (-125, 105):
        s.append(f"<ellipse cx='{cx}' cy='118' rx='22' ry='12' fill='#ff8f8f' opacity='0.7'/>")
    s.append("</g>")
    # vapor
    for i in range(3):
        ph = (t * 0.7 + i / 3) % 1
        sx = x - 60 + i * 60 + 18 * math.sin(t * 2 + i)
        sy = y - 100 - ph * 230
        s.append(f"<path d='M{sx:.0f} {sy:.0f} q 22 -30 0 -60 q -22 -30 0 -60' fill='none' stroke='#ffffff' stroke-width='14' "
                 f"stroke-linecap='round' opacity='{0.75 * (1 - ph):.2f}'/>")
    return "".join(s)


def bolas_arroz(t):
    """Bolas de arroz que vuelan de la olla a la muralla (tres lanzamientos)."""
    s = []
    for i, (t0, tx, ty) in enumerate(((5.25, 420, 1430), (5.85, 640, 1380), (6.45, 880, 1480))):
        k = clamp((t - t0) / 0.6)
        if 0 < k < 1:
            x = lerp(POT_X + 120, tx, k); y = lerp(POT_Y - 200, ty, k) - 260 * math.sin(math.pi * k)
            s.append(f"<g transform='translate({x:.0f},{y:.0f}) rotate({k*300:.0f})'>"
                     f"<circle r='34' fill='#fbf8ee' stroke='{INK}' stroke-width='6'/>"
                     f"<ellipse cx='-10' cy='-8' rx='10' ry='6' fill='#fff' stroke='#d9d2bf' stroke-width='3'/>"
                     f"<ellipse cx='12' cy='8' rx='10' ry='6' fill='#fff' stroke='#d9d2bf' stroke-width='3'/></g>")
        sp = clamp((t - t0 - 0.6) / 0.35)
        if 0 < sp < 1:
            for a in range(0, 360, 45):
                r = 20 + 60 * sp
                gx = tx + r * math.cos(math.radians(a)); gy = ty + r * math.sin(math.radians(a))
                s.append(f"<ellipse cx='{gx:.0f}' cy='{gy:.0f}' rx='11' ry='6' fill='#ffffff' stroke='{INK}' stroke-width='3' opacity='{1 - sp:.2f}'/>")
    return "".join(s)


def frame(t):
    brillo = seg(t, 7.2, 7.7) * (0.85 + 0.15 * math.sin(t * 6))
    feliz = seg(t, 7.2, 7.6)
    cielo_top = mix("#5fb4f0", "#4aa8f5", feliz); cielo_bot = mix("#c8ecff", "#fff4c8", 0.7 * feliz)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{cielo_top}'/><stop offset='1' stop-color='{cielo_bot}'/></linearGradient>",
         "<radialGradient id='sol'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.9'/><stop offset='1' stop-color='#ffd36a' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#fff7c2' stop-opacity='{0.75*brillo:.2f}'/><stop offset='1' stop-color='#ffd54a' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.16 * seg(t, 7.2, 9.6)
    s.append(f"<g transform='translate(520,1450) scale({z:.4f}) translate(-520,-1450)'>")
    # sol suave
    s.append(f"<circle cx='880' cy='880' r='220' fill='url(#sol)'/>")
    s.append(f"<circle cx='880' cy='880' r='70' fill='#fff3b0' stroke='#ffcf4a' stroke-width='8'/>")
    # nubes
    for (cx, cy, sc, ph) in NUBES:
        dx = (cx + t * 18 * (1 + ph * 0.15)) % 1400 - 250
        s.append(nube(dx, cy, sc))
    # pájaros
    for (px, py, ph) in PAJAROS:
        xx = (px * 1300 + t * 55) % 1300 - 110
        aw = 14 * math.sin(t * 9 + ph)
        s.append(f"<path d='M{xx - 26:.0f} {py + aw:.0f} Q{xx - 12:.0f} {py - 10:.0f} {xx:.0f} {py:.0f} Q{xx + 12:.0f} {py - 10:.0f} {xx + 26:.0f} {py + aw:.0f}' "
                 f"fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # montes lejanos con la muralla serpenteando por la cresta
    s.append(f"<path d='M0 1120 Q140 1000 300 1080 Q430 980 600 1060 Q760 960 900 1040 Q1000 990 1080 1030 L1080 1400 L0 1400 Z' fill='#8fc9a0' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-10 1135 Q140 1015 300 1095 Q430 995 600 1075 Q760 975 900 1055 Q1000 1005 1090 1045' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>")
    s.append(f"<path d='M-10 1135 Q140 1015 300 1095 Q430 995 600 1075 Q760 975 900 1055 Q1000 1005 1090 1045' fill='none' stroke='#cdb995' stroke-width='12' stroke-linecap='round' stroke-dasharray='14 8'/>")
    for (tx, ty) in ((140, 1035), (430, 1010), (760, 990)):
        s.append(f"<rect x='{tx - 20}' y='{ty - 40}' width='40' height='44' fill='#cdb995' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M0 1210 Q200 1130 420 1200 Q650 1120 860 1190 Q980 1150 1080 1180 L1080 1400 L0 1400 Z' fill='#5fae6e' stroke='{INK}' stroke-width='{LW}'/>")
    # torre y muralla de delante
    s.append(torre(t))
    s.append(muralla(t, brillo))
    # suelo
    s.append(f"<rect x='-20' y='{WB}' width='{W + 40}' height='{H - WB + 20}' fill='#6cc46a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-20 {WB + 40} Q300 {WB + 20} 600 {WB + 50} T1100 {WB + 35} L1100 {WB} L-20 {WB} Z' fill='#4f9f55'/>")
    for (fx, fy, col) in FLORES:
        sw = 4 * math.sin(t * 2.5 + fx)
        s.append(f"<g transform='translate({fx:.0f},{fy:.0f}) rotate({sw:.1f})'><line x1='0' y1='0' x2='0' y2='-34' stroke='#2f7a3a' stroke-width='5'/>"
                 + "".join(f"<circle cx='{9*math.cos(a):.1f}' cy='{-40 + 9*math.sin(a):.1f}' r='8' fill='{col}' stroke='{INK}' stroke-width='3'/>" for a in (0, 1.57, 3.14, 4.71))
                 + f"<circle cx='0' cy='-40' r='6' fill='#ffb020'/></g>")
    # halo dorado y chispas en la revelación
    if brillo > 0.01:
        s.append(f"<ellipse cx='600' cy='1440' rx='{lerp(200, 720, seg(t, 7.2, 8.0)):.0f}' ry='{lerp(120, 380, seg(t, 7.2, 8.0)):.0f}' fill='url(#halo)'/>")
        for (cx, cy, ph, r) in CHISPAS:
            a = brillo * (0.5 + 0.5 * math.sin(t * 8 + ph))
            if a > 0.05:
                s.append(f"<path d='M{cx:.0f} {cy - r:.0f} L{cx + r*0.3:.0f} {cy:.0f} L{cx:.0f} {cy + r:.0f} L{cx - r*0.3:.0f} {cy:.0f} Z' fill='#fffbe0' opacity='{a:.2f}'/>")
    # granos de arroz que saltan de alegría desde la olla
    gk = seg(t, 7.2, 8.4)
    if gk > 0:
        for (ang, dist, ph) in GRANOS:
            r = dist * gk
            gx = POT_X + r * math.cos(ang); gy = POT_Y - 120 + r * math.sin(ang) * 0.7 - 120 * gk
            s.append(f"<ellipse cx='{gx:.0f}' cy='{gy:.0f}' rx='12' ry='7' fill='#ffffff' stroke='{INK}' stroke-width='3' "
                     f"transform='rotate({math.degrees(ang + t*3):.0f} {gx:.0f} {gy:.0f})' opacity='{1 - 0.6*seg(t, 9.0, 10):.2f}'/>")
    s.append(olla(t, feliz))
    s.append(bolas_arroz(t))
    s.append("</g></svg>")
    return "".join(s)
