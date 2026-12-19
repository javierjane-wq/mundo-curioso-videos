"""Cerillas de seguridad: el fósforo rojo está en el raspador de la caja, no en la cerilla.

Una cerilla con cara entra saltando en una mesa de cocina de noche. Frota la cabeza contra un
ladrillo: solo polvo, nada de fuego, se pone triste. Salta a su caja y frota la cabeza en el
raspador marrón (con motitas rojas de fósforo): chispitas cada vez más rápidas y, en la
REVELACION, ¡se enciende! Llama grande, luz cálida en toda la escena y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.3   # la cerilla se enciende: golpe musical
MUSICA = 6

rng = np.random.default_rng(1219)
MOTES = [(rng.uniform(0, W), rng.uniform(950, 1500), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28), rng.uniform(10, 30)) for _ in range(34)]
STRIKER = [(rng.uniform(706, 1030), rng.uniform(1362, 1458), rng.uniform(2.5, 5)) for _ in range(70)]
BRICK = [(rng.uniform(100, 290), rng.uniform(1075, 1475), rng.uniform(3, 7)) for _ in range(40)]
SPARKS = [(rng.uniform(0, 6.28), rng.uniform(70, 200), rng.uniform(9, 17), rng.uniform(0, 1)) for _ in range(22)]
DUST = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(8, 16)) for _ in range(10)]

L = 400          # del pie al centro de la cabeza
FOOT_Y = 1530


def pose(t):
    """Posición del pie (x), salto (y) e inclinación (grados, + = hacia la derecha)."""
    hop = 0.0
    if t < 1.5:                                         # entra saltando desde la derecha
        k = seg(t, 0, 1.5)
        x = lerp(990, 560, k)
        hop = -abs(math.sin(t * math.pi * 2.6)) * 60 * (1 - seg(t, 1.2, 1.5))
        a = 6 * math.sin(t * 9) * (1 - k)
    elif t < 2.3:                                       # se acerca al ladrillo
        k = seg(t, 1.5, 2.3)
        x = lerp(560, 500, k)
        hop = -math.sin(k * math.pi) * 50
        a = 0.0
    elif t < 4.1:                                       # frota la cabeza en el ladrillo
        x = 500
        lean = seg(t, 2.3, 2.7) * (1 - seg(t, 3.8, 4.1))
        rub = math.sin((t - 2.7) * 2 * math.pi * 3.2) * 3.5 * seg(t, 2.7, 2.8) * (1 - seg(t, 3.7, 3.8))
        a = (-17 + rub) * lean
    elif t < 5.4:                                       # triste; salta hacia la caja
        k = seg(t, 4.6, 5.4)
        x = lerp(500, 390, k)
        hop = -math.sin(k * math.pi) * 70
        a = 4 * math.sin((t - 4.1) * 10) * (1 - seg(t, 4.4, 4.6))
    elif t < REVELACION:                                # frota en el raspador, cada vez más rápido
        lean = seg(t, 5.4, 5.8)
        ph = (t - 5.8) * (4.0 + 3.5 * seg(t, 5.8, 7.2)) * math.pi if t > 5.8 else 0
        stroke = math.sin(ph) * seg(t, 5.8, 6.0)
        x = lerp(390, 470 + 85 * stroke, lean)
        a = 70 * lean
    else:                                               # ¡encendida! se pone de pie, orgullosa
        k = seg(t, REVELACION, REVELACION + 0.6)
        x = lerp(470 + 85 * math.sin((REVELACION - 5.8) * 7.4 * math.pi / 2), 540, k)
        hop = -math.sin(k * math.pi) * 90
        a = lerp(70, 0, k) + 3 * math.sin(t * 3.2) * seg(t, 8.0, 8.4)
    return x, FOOT_Y + hop, a


def head_pos(x, y, a):
    r = math.radians(a)
    return x + L * math.sin(r), y - L * math.cos(r)


def match(x, y, a, t, lit):
    """Cerilla original: palito de madera, cabeza roja con cara, bracitos y piernas."""
    blink = 0.12 if ((t + 1.0) % 2.7) < 0.13 else 1.0
    sad = seg(t, 3.85, 4.15) * (1 - seg(t, 5.2, 5.5))
    effort = seg(t, 5.5, 5.8) * (1 - lit)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({a:.2f})'>"]
    # piernas y pies
    step = math.sin(t * 14) * 10 if t < 1.5 else 0
    for sx, d in ((-14, -1), (14, 1)):
        g.append(f"<path d='M{sx * 0.6:.0f} -30 L{sx + d * 8 + step * d:.0f} 0' stroke='{INK}' stroke-width='8' stroke-linecap='round' fill='none'/>")
        g.append(f"<ellipse cx='{sx + d * 16 + step * d:.0f}' cy='2' rx='16' ry='8' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
    # palito
    g.append(f"<rect x='-17' y='{-L + 30}' width='34' height='{L - 10}' rx='10' fill='#f3c98b' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-6' y='{-L + 60}' width='7' height='{L - 120}' rx='3' fill='#e3ac64' opacity='0.8'/>")
    # bracitos (arriba de alegría tras encenderse)
    arm_up = lit
    wave = 12 * math.sin(t * 8) * arm_up
    for d in (-1, 1):
        ex = d * lerp(70, 62, arm_up)
        ey = lerp(-140, -300, arm_up) + (wave if d > 0 else -wave)
        if effort > 0 and not lit:
            ey = lerp(ey, -200, effort)
        g.append(f"<path d='M{d * 15} -220 Q{d * 50} {(-220 + ey) / 2 + 10:.0f} {ex:.0f} {ey:.0f}' stroke='{INK}' stroke-width='8' stroke-linecap='round' fill='none'/>")
        g.append(f"<circle cx='{ex:.0f}' cy='{ey:.0f}' r='11' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
    # cabeza roja (se tuesta un poco al arder)
    hc = mix("#e8383d", "#b3261e", seg(t, REVELACION + 0.4, DUR))
    g.append(f"<ellipse cx='0' cy='{-L}' rx='54' ry='66' fill='{hc}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='-20' cy='{-L - 30}' rx='14' ry='20' fill='#ff8a7a' opacity='0.8'/>")
    # cara
    look = 6 if a > 30 else (-6 if a < -8 else 0)
    for ex in (-19, 19):
        g.append(f"<ellipse cx='{ex}' cy='{-L - 6}' rx='15' ry='{17 * blink:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + look}' cy='{-L - 4 + 4 * sad:.1f}' r='8' fill='{INK}'/>"
                     f"<circle cx='{ex + look - 3}' cy='{-L - 8 + 4 * sad:.1f}' r='3' fill='#ffffff'/>")
    # cejas tristes / decididas
    if sad > 0.05:
        g.append(f"<path d='M-32 {-L - 30} L-10 {-L - 34 + 8 * sad:.1f} M32 {-L - 30} L10 {-L - 34 + 8 * sad:.1f}' stroke='{INK}' stroke-width='5' stroke-linecap='round' opacity='{sad:.2f}'/>")
    if effort > 0.05:
        g.append(f"<path d='M-32 {-L - 36} L-10 {-L - 28} M32 {-L - 36} L10 {-L - 28}' stroke='{INK}' stroke-width='5' stroke-linecap='round' opacity='{effort:.2f}'/>")
    # boca
    my = -L + 26
    if lit > 0.3:
        g.append(f"<path d='M-18 {my - 2} Q0 {my + 26} 18 {my - 2} Z' fill='#5a1414' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    elif sad > 0.5:
        g.append(f"<path d='M-14 {my + 8} Q0 {my - 6} 14 {my + 8}' stroke='{INK}' stroke-width='5' fill='none' stroke-linecap='round'/>")
    elif effort > 0.5:
        g.append(f"<path d='M-12 {my + 2} L12 {my + 2}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-14 {my} Q0 {my + 14} 14 {my}' stroke='{INK}' stroke-width='5' fill='none' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def flame(hx, hy, t, s):
    """Llama con capas (rojo, naranja, amarillo) que parpadea; s = tamaño 0..1."""
    if s <= 0.01:
        return ""
    f = 1 + 0.08 * math.sin(t * 23) + 0.05 * math.sin(t * 37)
    sw = 6 * math.sin(t * 7)
    out = [f"<g transform='translate({hx:.1f},{hy - 40:.1f}) scale({s:.3f},{s * f:.3f})'>"]
    out.append(f"<path d='M0 20 C-70 10 -62 -70 -22 -120 C-10 -150 {sw - 6:.0f} -190 {sw:.0f} -215 C14 -170 60 -130 58 -60 C58 0 40 22 0 20 Z' fill='#ff6a1a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    out.append(f"<path d='M0 12 C-42 6 -40 -50 -14 -86 C-4 -104 {sw:.0f} -130 {sw + 2:.0f} -150 C16 -110 40 -86 38 -40 C36 4 24 14 0 12 Z' fill='#ffb21f'/>")
    out.append(f"<path d='M0 6 C-20 4 -20 -26 -6 -46 C0 -56 {sw * 0.5:.0f} -70 {sw * 0.5 + 2:.0f} -80 C10 -56 20 -42 18 -18 C16 4 10 6 0 6 Z' fill='#fff3a6'/>")
    out.append("</g>")
    return "".join(out)


def frame(t):
    lit = seg(t, REVELACION, REVELACION + 0.25)
    warm = seg(t, REVELACION, REVELACION + 0.7)
    x, y, a = pose(t)
    hx, hy = head_pos(x, y, a)
    # cielo/pared: azul de noche -> cálido con la luz de la llama
    top = mix("#1b1f3f", "#4a2622", warm); mid = mix("#2b3160", "#8a4630", warm); low = mix("#38407a", "#c46d3c", warm)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='glow'><stop offset='0' stop-color='#fff1b8' stop-opacity='{0.85 * warm:.3f}'/>"
         f"<stop offset='0.3' stop-color='#ffb347' stop-opacity='{0.55 * warm:.3f}'/><stop offset='1' stop-color='#ff7a2a' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='spark'><stop offset='0' stop-color='#fffbe0'/><stop offset='1' stop-color='#ffb000' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    z = 1 + 0.12 * seg(t, REVELACION, 8.2)
    s.append(f"<g transform='translate(560,1000) scale({z:.4f}) translate(-560,-1000)'>")
    s.append("<g transform='translate(0,150)'>")   # todo el dibujo un poco más abajo: arriba, solo pared
    # papel pintado: rayas suaves y rombos tenues
    stripe = mix("#323a70", "#a65a36", warm)
    for i in range(-1, 12):
        s.append(f"<rect x='{i * 100 + 20}' y='-500' width='34' height='2000' fill='{stripe}' opacity='0.35'/>")
    dot = mix("#4c5596", "#e08a50", warm)
    for i in range(12):
        for j in range(16):
            if (i + j) % 2 == 0:
                s.append(f"<circle cx='{i * 100 + 70}' cy='{j * 110 - 200}' r='6' fill='{dot}' opacity='0.45'/>")
    # zócalo de la pared
    s.append(f"<rect x='-100' y='1330' width='1300' height='140' fill='{mix('#262a52', '#6e3524', warm)}' stroke='{INK}' stroke-width='{LW}'/>")
    # brillo de la llama (detrás de todo lo de la mesa)
    if warm > 0:
        s.append(f"<circle cx='{hx:.0f}' cy='{hy - 60:.0f}' r='{lerp(200, 900, warm):.0f}' fill='url(#glow)'/>")
    # mesa de madera
    s.append(f"<path d='M-20 1460 L1100 1460 L1100 1600 L-20 1600 Z' fill='{mix('#8a5a3c', '#e39a5a', warm)}' stroke='{INK}' stroke-width='{LW}'/>")
    for yy, x0, x1 in ((1500, 40, 300), (1545, 560, 980), (1520, 760, 1060), (1570, 120, 460)):
        s.append(f"<path d='M{x0} {yy} Q{(x0 + x1) / 2} {yy - 8} {x1} {yy}' stroke='{mix('#6e4329', '#b86d38', warm)}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    s.append(f"<rect x='-20' y='1600' width='1120' height='340' fill='{mix('#5e3a26', '#a8613a', warm)}' stroke='{INK}' stroke-width='{LW}'/>")
    for px in (170, 430, 690, 950):
        s.append(f"<line x1='{px}' y1='1600' x2='{px}' y2='1940' stroke='{INK}' stroke-width='6'/>")
    for px, py in ((300, 1700), (560, 1800), (820, 1690), (80, 1840)):
        s.append(f"<ellipse cx='{px}' cy='{py}' rx='24' ry='12' fill='none' stroke='{mix('#4a2d1c', '#8a4c2c', warm)}' stroke-width='5'/>")
    # sombras
    s.append("<ellipse cx='200' cy='1495' rx='150' ry='16' fill='#000' opacity='0.25'/>")
    s.append("<ellipse cx='870' cy='1500' rx='210' ry='18' fill='#000' opacity='0.25'/>")
    # ladrillo de pie (izquierda)
    bc = mix("#a8432f", "#e0603e", warm)
    s.append(f"<path d='M300 1060 L330 1036 L330 1466 L300 1490 Z' fill='{mix('#7e2f22', '#b84a30', warm)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M90 1060 L120 1036 L330 1036 L300 1060 Z' fill='{mix('#c25a42', '#f08a62', warm)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<rect x='90' y='1060' width='210' height='430' fill='{bc}' stroke='{INK}' stroke-width='{LW}'/>")
    for bx, by, br in BRICK:
        s.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{br:.1f}' fill='{mix('#7e2f22', '#b84a30', warm)}' opacity='0.6'/>")
    for gy in (1200, 1340):
        s.append(f"<line x1='96' y1='{gy}' x2='294' y2='{gy}' stroke='{mix('#d98a70', '#ffc09a', warm)}' stroke-width='6' opacity='0.5'/>")
    # caja de cerillas (derecha): tapa con dibujo de colores y raspador marrón en el lateral
    s.append(f"<path d='M690 1330 L740 1290 L1070 1290 L1040 1330 Z' fill='{mix('#d9a520', '#ffd34d', warm)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M1040 1330 L1070 1290 L1070 1452 L1040 1490 Z' fill='{mix('#2e5a9a', '#4f86d0', warm)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<rect x='690' y='1330' width='350' height='160' fill='{mix('#2e5a9a', '#4f86d0', warm)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='702' y='1356' width='326' height='108' rx='6' fill='{mix('#4a2a18', '#7a4424', warm)}' stroke='{INK}' stroke-width='6'/>")
    for sx, sy, sr in STRIKER:
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='{mix('#a8322a', '#e0503a', warm)}' opacity='0.85'/>")
    # dibujo de la tapa: estrella y rayas (sin letras)
    s.append(f"<path d='M820 1298 L836 1312 L860 1310 L846 1322 L790 1322 Z' fill='#e8383d' stroke='{INK}' stroke-width='4' opacity='0.9'/>")
    s.append(f"<path d='M880 1318 L1020 1318' stroke='#e8383d' stroke-width='8' stroke-linecap='round'/>")
    s.append(f"<path d='M900 1304 L1040 1304' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.8'/>")
    # cabecitas de otras cerillas asomando por el cajón
    for i, cx in enumerate((760, 800, 840)):
        s.append(f"<rect x='{cx - 8}' y='1262' width='16' height='38' fill='#f3c98b' stroke='{INK}' stroke-width='5'/>")
        s.append(f"<ellipse cx='{cx}' cy='{1258 + 3 * math.sin(t * 3 + i):.1f}' rx='15' ry='18' fill='#e8383d' stroke='{INK}' stroke-width='5'/>")
    # polvo al frotar contra el ladrillo (sin chispas)
    if 2.7 < t < 4.0:
        for dx, ph, r in DUST:
            k = ((t - 2.7) * 1.6 + ph) % 1.0
            s.append(f"<circle cx='{hx - 50 + dx * 20 + 40 * k:.0f}' cy='{hy + 30 + 120 * k:.0f}' r='{r * (1 - k * 0.5):.1f}' fill='#c9a89a' opacity='{0.7 * (1 - k):.2f}'/>")
    # la cerilla
    s.append(match(x, y, a, t, lit))
    # chispitas en el raspador, cada vez más
    if 6.2 < t < REVELACION + 0.4:
        inten = seg(t, 6.2, 7.2) * (1 - seg(t, REVELACION, REVELACION + 0.4))
        for ang, dist, r, ph in SPARKS:
            k = (t * 2.4 + ph) % 1.0
            if ph < inten:
                sx = hx + 55 + math.cos(ang) * dist * k
                sy = hy + 45 - abs(math.sin(ang)) * dist * k * 0.8 - 30 * k
                s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{r * (1 - k) + 2:.1f}' fill='#ffd84a' stroke='#ff8a00' stroke-width='3' opacity='{1 - k:.2f}'/>")
    # ¡la llama!
    fs = 0 if t < REVELACION else min(1.15, (1 + 0.25 * math.sin(math.pi * clamp((t - REVELACION) / 0.4))) * ease(clamp((t - REVELACION) / 0.25)))
    s.append(flame(hx, hy, t, fs))
    # estallido de luz en la revelación
    burst = seg(t, REVELACION, REVELACION + 0.15) * (1 - seg(t, REVELACION + 0.2, REVELACION + 0.9))
    if burst > 0:
        for i in range(12):
            an = i * math.pi / 6 + 0.2
            r0, r1 = 120 + 160 * burst, 220 + 260 * burst
            s.append(f"<line x1='{hx + r0 * math.cos(an):.0f}' y1='{hy - 60 + r0 * math.sin(an):.0f}' x2='{hx + r1 * math.cos(an):.0f}' y2='{hy - 60 + r1 * math.sin(an):.0f}' stroke='#fff3a6' stroke-width='14' stroke-linecap='round' opacity='{burst:.2f}'/>")
    # motas de polvo flotando (brillan con la llama)
    for mx, my, mr, ph, sp in MOTES:
        yy = (my - t * sp - 950) % 550 + 950
        col = mix("#8f9ad6", "#ffe39a", warm)
        s.append(f"<circle cx='{mx + 18 * math.sin(t * 0.8 + ph):.0f}' cy='{yy:.0f}' r='{mr:.1f}' fill='{col}' opacity='{0.35 + 0.3 * warm:.2f}'/>")
    s.append("</g></g></svg>")
    return "".join(s)
