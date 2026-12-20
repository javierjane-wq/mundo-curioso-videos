"""2026-12-20-c2 · El ADN de UNA sola célula, estirado, mide unos 2 metros (más que una persona).

Una célula simpática entra rebotando junto a una regla de alturas en la pared; su núcleo deja ver el
ADN enrollado; tira de él y la doble hélice sube y sube, más alta que la persona que mira a su lado.
Revelación: llega a los 2 m, destello, chispas y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso

DUR = 10.0
REVELACION = 7.2
MUSICA = 6

FLOOR = 1800
PX_M = 380                     # píxeles por metro
DNA_X = 700
TOP_2M = FLOOR - 2 * PX_M      # 1040
PERSON_X = 300

rng = np.random.default_rng(20)
MOTES = [(rng.uniform(0, W), rng.uniform(1000, 1780), rng.uniform(3, 7), rng.uniform(0, 6.28)) for _ in range(26)]
SPARK = [(rng.uniform(0, 6.283), rng.uniform(180, 420), rng.uniform(10, 22)) for _ in range(22)]


def estrella(cx, cy, r, col, rot=0.0):
    pts = []
    for i in range(10):
        a = math.radians(rot) + i * math.pi / 5 - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f"<polygon points='{' '.join(pts)}' fill='{col}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"


def fondo(t, rev):
    s = []
    wall_top = mix("#bfe6f2", "#ffe7b8", rev)
    wall_low = mix("#9fd3e6", "#ffd08a", rev)
    s.append(f"<rect width='{W}' height='{FLOOR}' fill='url(#wall)'/>")
    # franjas suaves del papel pintado
    for i in range(0, W + 120, 120):
        s.append(f"<rect x='{i}' y='0' width='60' height='{FLOOR}' fill='#ffffff' opacity='0.10'/>")
    # topos suaves del papel pintado (fondo tranquilo)
    for j, y in enumerate(range(140, FLOOR - 60, 160)):
        for i in range(-1, 8):
            x = i * 160 + (80 if j % 2 else 0) + 10 * math.sin(t * 0.8 + j)
            s.append(f"<circle cx='{x:.0f}' cy='{y}' r='16' fill='#ffffff' opacity='0.22'/>")
    # zócalo y suelo de madera
    s.append(f"<rect x='0' y='{FLOOR - 40}' width='{W}' height='40' fill='#f4efe6' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='0' y='{FLOOR}' width='{W}' height='{H - FLOOR}' fill='#d99a5b' stroke='{INK}' stroke-width='{LW}'/>")
    for i, y in enumerate((1840, 1885)):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#b8783f' stroke-width='5'/>")
    for x in (180, 470, 790):
        s.append(f"<line x1='{x}' y1='{FLOOR}' x2='{x}' y2='1840' stroke='#b8783f' stroke-width='5'/>")
        s.append(f"<line x1='{x + 140}' y1='1840' x2='{x + 140}' y2='1885' stroke='#b8783f' stroke-width='5'/>")
    # regla de alturas en la pared (sin números)
    rx = 860
    s.append(f"<rect x='{rx}' y='{TOP_2M - 60}' width='90' height='{FLOOR - 40 - TOP_2M + 60}' rx='10' fill='#fff6d6' stroke='{INK}' stroke-width='7'/>")
    for k in range(0, 23):
        y = FLOOR - 40 - k * (PX_M / 10) + 0  # cada 10 cm desde el zócalo
        y = FLOOR - k * (PX_M / 10)
        if y < TOP_2M - 50 or y > FLOOR - 44:
            continue
        ln = 60 if k % 10 == 0 else (40 if k % 5 == 0 else 22)
        s.append(f"<line x1='{rx}' y1='{y:.0f}' x2='{rx + ln}' y2='{y:.0f}' stroke='{INK}' stroke-width='{6 if k % 10 == 0 else 4}'/>")
    # planta en maceta a la derecha que se balancea
    sw = 4 * pulso(t, 2.6)
    s.append(f"<g transform='translate(1010,{FLOOR}) rotate({sw:.1f})'>")
    for a, l in ((-28, 150), (-8, 190), (14, 170), (32, 130)):
        s.append(f"<g transform='rotate({a})'><path d='M0 -70 Q-30 {-70 - l / 2} 0 {-70 - l} Q30 {-70 - l / 2} 0 -70 Z' fill='#4fbf6a' stroke='{INK}' stroke-width='6'/></g>")
    s.append("</g>")
    s.append(f"<path d='M955 {FLOOR} L965 {FLOOR - 80} L1055 {FLOOR - 80} L1065 {FLOOR} Z' fill='#e2683c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    return "".join(s), wall_top, wall_low


def persona(t, mira_arriba, asombro):
    """Persona adulta (~1,70 m) de pie, mirando a la doble hélice."""
    h = 1.70 * PX_M
    top = FLOOR - h               # ~1154
    x = PERSON_X
    br = 2 * pulso(t, 3.0)        # respiración
    g = [f"<g transform='translate({x},0)'>"]
    g.append(f"<ellipse cx='0' cy='{FLOOR + 6}' rx='120' ry='16' fill='#000' opacity='0.18'/>")
    # piernas
    for dx in (-34, 34):
        g.append(f"<rect x='{dx - 26}' y='{FLOOR - 300}' width='52' height='280' rx='20' fill='#3d5a99' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<path d='M{dx - 30} {FLOOR - 30} h70 q22 0 22 22 v8 h-92 Z' fill='#2b2b33' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cuerpo (camiseta)
    g.append(f"<path d='M-80 {FLOOR - 290} L-86 {top + 210 + br:.0f} Q-86 {top + 165} -40 {top + 160} L40 {top + 160} Q86 {top + 165} 86 {top + 210 + br:.0f} L80 {FLOOR - 290} Z' fill='#ff8a3d' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-30 {top + 162} Q0 {top + 195} 30 {top + 162}' fill='#ffd9b8' stroke='{INK}' stroke-width='6'/>")
    # brazos: el derecho señala hacia la hélice cuando se asombra
    arm = lerp(-8, -128, asombro)
    g.append(f"<g transform='translate(-78,{top + 190}) rotate({10 + 3 * pulso(t, 2.2):.1f})'><rect x='-24' y='0' width='44' height='230' rx='20' fill='#ff8a3d' stroke='{INK}' stroke-width='{LW}'/><circle cx='-2' cy='238' r='26' fill='#ffd0a6' stroke='{INK}' stroke-width='7'/></g>")
    g.append(f"<g transform='translate(78,{top + 190}) rotate({arm:.1f})'><rect x='-20' y='0' width='44' height='230' rx='20' fill='#ff8a3d' stroke='{INK}' stroke-width='{LW}'/><circle cx='2' cy='238' r='26' fill='#ffd0a6' stroke='{INK}' stroke-width='7'/></g>")
    # cuello y cabeza
    g.append(f"<rect x='-20' y='{top + 128}' width='40' height='40' fill='#ffd0a6' stroke='{INK}' stroke-width='6'/>")
    tilt = lerp(0, -10, mira_arriba)
    g.append(f"<g transform='translate(0,{top + 70}) rotate({tilt:.1f})'>")
    g.append(f"<ellipse cx='-78' cy='8' rx='16' ry='22' fill='#ffd0a6' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='78' cy='8' rx='16' ry='22' fill='#ffd0a6' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='0' cy='0' rx='78' ry='84' fill='#ffd0a6' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-80 -6 Q-86 -88 0 -90 Q84 -90 80 -10 Q60 -52 20 -48 Q-20 -70 -50 -40 Q-70 -30 -80 -6 Z' fill='#5a3524' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    blink = 0.12 if ((t + 1.4) % 2.9) < 0.12 else 1.0
    ly = lerp(0, -10, mira_arriba); lx = lerp(0, 8, mira_arriba)
    for ex in (-30, 30):
        g.append(f"<ellipse cx='{ex}' cy='4' rx='17' ry='{20 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + lx:.1f}' cy='{6 + ly:.1f}' r='9' fill='{INK}'/><circle cx='{ex + lx - 3:.1f}' cy='{2 + ly:.1f}' r='3' fill='#fff'/>")
        g.append(f"<path d='M{ex - 16} {-24 - 6 * asombro:.0f} q16 -10 32 0' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='-48' cy='34' rx='13' ry='8' fill='#ff9a9a' opacity='0.7'/><ellipse cx='48' cy='34' rx='13' ry='8' fill='#ff9a9a' opacity='0.7'/>")
    if asombro > 0.3:
        g.append(f"<ellipse cx='0' cy='46' rx='{12 + 6 * asombro:.0f}' ry='{14 + 8 * asombro:.0f}' fill='#7a2b2b' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-20 40 Q0 56 20 40' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g></g>")
    return "".join(g)


def celula(t, cx, cy, brillo):
    """Célula original: membrana rosada, citoplasma, núcleo morado con el ADN enrollado dentro."""
    sq = 1 + 0.04 * pulso(t, 0.9)
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) scale({sq:.3f},{2 - sq:.3f})'>"]
    g.append(f"<ellipse cx='0' cy='118' rx='130' ry='16' fill='#000' opacity='0.18'/>")
    g.append(f"<path d='M-128 10 Q-136 -96 -30 -112 Q70 -126 120 -50 Q150 20 110 80 Q60 124 -20 116 Q-118 110 -128 10 Z' fill='#ff9ec4' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-100 10 Q-104 -70 -26 -86 Q56 -96 94 -40 Q118 14 86 62 Q46 94 -18 90 Q-94 84 -100 10 Z' fill='#ffc2db' opacity='0.8'/>")
    # orgánulos
    for ox, oy, r, col in ((-78, 40, 14, '#ffd166'), (82, 30, 12, '#8be0a4'), (-60, -60, 10, '#8be0a4'), (66, -64, 9, '#ffd166')):
        g.append(f"<ellipse cx='{ox}' cy='{oy}' rx='{r * 1.6:.0f}' ry='{r}' fill='{col}' stroke='{INK}' stroke-width='4'/>")
    # núcleo
    ncol = mix("#8e5bd8", "#c08cff", brillo)
    g.append(f"<circle cx='6' cy='-18' r='{58 + 6 * brillo:.0f}' fill='{ncol}' stroke='{INK}' stroke-width='7'/>")
    # ovillo de ADN dentro del núcleo
    pts = []
    for i in range(70):
        a = i * 0.55 + t * 2.4
        r = 12 + 28 * abs(math.sin(i * 0.37))
        pts.append(f"{6 + r * math.cos(a):.1f},{-18 + r * math.sin(a) * 0.9:.1f}")
    g.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='#ffe14d' stroke-width='5' stroke-linejoin='round' opacity='{0.55 + 0.45 * brillo:.2f}'/>")
    # cara
    blink = 0.12 if (t % 3.3) < 0.13 else 1.0
    for ex in (-44, 52):
        g.append(f"<ellipse cx='{ex}' cy='52' rx='15' ry='{18 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + 2}' cy='50' r='8' fill='{INK}'/><circle cx='{ex - 1}' cy='46' r='3' fill='#fff'/>")
    g.append(f"<path d='M-10 80 Q4 94 18 80' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def helice(t, y0, y1, rev):
    """Doble hélice que sube de y0 (abajo) a y1 (arriba)."""
    if y0 - y1 < 4:
        return ""
    A = 46; P = 150; ph = t * 3.2
    ys = np.arange(y0, y1 - 0.1, -6.0)
    if ys[-1] != y1:
        ys = np.append(ys, y1)
    def x_de(y, off):
        return DNA_X + A * math.sin((y0 - y) / P * 2 * math.pi + ph + off)
    s1 = " ".join(f"{x_de(y, 0):.1f},{y:.1f}" for y in ys)
    s2 = " ".join(f"{x_de(y, math.pi):.1f},{y:.1f}" for y in ys)
    cols = ["#ff5a5f", "#3ec1ff", "#ffd23f", "#4fd67a"]
    g = []
    k = 0
    for y in np.arange(y0 - 12, y1, -19.0):
        xa, xb = x_de(y, 0), x_de(y, math.pi)
        c = cols[k % 4]
        if rev > 0:
            c = mix(c, "#ffffff", 0.25 * rev * (0.5 + 0.5 * math.sin(t * 8 + k)))
        g.append(f"<line x1='{xa:.1f}' y1='{y:.1f}' x2='{xb:.1f}' y2='{y:.1f}' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>")
        g.append(f"<line x1='{xa:.1f}' y1='{y:.1f}' x2='{xb:.1f}' y2='{y:.1f}' stroke='{c}' stroke-width='5' stroke-linecap='round'/>")
        k += 1
    sc = mix("#7a4ce0", "#a77bff", rev)
    sc2 = mix("#2f86d6", "#5fb6ff", rev)
    for pts, col in ((s2, sc2), (s1, sc)):
        g.append(f"<polyline points='{pts}' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round' stroke-linejoin='round'/>")
        g.append(f"<polyline points='{pts}' fill='none' stroke='{col}' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION - 0.15, REVELACION + 0.5)
    fondo_svg, wall_top, wall_low = fondo(t, rev)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_top}'/>"
            f"<stop offset='1' stop-color='{wall_low}'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.95'/>"
            f"<stop offset='0.5' stop-color='#ffe066' stop-opacity='0.45'/><stop offset='1' stop-color='#ffb84d' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>"]
    z = 1 + 0.08 * seg(t, REVELACION - 0.1, 9.6)
    cx0, cy0 = 560, 1440
    s.append(f"<g transform='translate({cx0},{cy0}) scale({z:.4f}) translate({-cx0},{-cy0})'>")
    s.append(fondo_svg)

    # célula: entra rebotando desde la derecha (0-2 s) y se queda bajo la regla
    ent = seg(t, 0, 2.0)
    ccx = lerp(1010, DNA_X, ent)
    hop = abs(math.sin(t * 7.5)) * 70 * (1 - ent) + 6 * abs(pulso(t, 1.2))
    ccy = FLOOR - 120 - hop
    brillo = seg(t, 2.6, 3.6) * (0.75 + 0.25 * pulso(t, 0.6))

    # doble hélice que sale del núcleo y sube hasta los 2 m
    base = ccy - 80
    sube = seg(t, 4.8, REVELACION)
    y_top = lerp(base, TOP_2M, sube)
    if rev > 0:
        s.append(f"<circle cx='{DNA_X}' cy='{TOP_2M}' r='{lerp(60, 330, rev):.0f}' fill='url(#glow)'/>")
    # línea discontinua de los 2 m y de la altura de la persona
    if t > 5.2:
        a = seg(t, 5.2, 6.0)
        s.append(f"<line x1='{PERSON_X - 110}' y1='{FLOOR - 1.70 * PX_M - 14:.0f}' x2='860' y2='{FLOOR - 1.70 * PX_M - 14:.0f}' stroke='{INK}' stroke-width='6' stroke-dasharray='18 14' opacity='{0.55 * a:.2f}'/>")
    if rev > 0:
        s.append(f"<line x1='560' y1='{TOP_2M}' x2='950' y2='{TOP_2M}' stroke='#ff3b3b' stroke-width='10' stroke-dasharray='26 14' opacity='{rev:.2f}'/>")
        s.append(f"<polygon points='960,{TOP_2M} 1010,{TOP_2M - 30} 1010,{TOP_2M + 30}' fill='#ff3b3b' stroke='{INK}' stroke-width='6' opacity='{rev:.2f}'/>")
    s.append(persona(t, seg(t, 5.0, 6.2), seg(t, REVELACION - 0.2, REVELACION + 0.3)))
    if t >= 4.8:
        s.append(helice(t, base, y_top, rev))
        # extremo que tira hacia arriba: una estrellita
        s.append(estrella(DNA_X, y_top - 8, 26 + 6 * pulso(t, 0.4), "#ffe14d", t * 120))
    s.append(celula(t, ccx, ccy, brillo))

    # chispas de la revelación
    if rev > 0:
        k = seg(t, REVELACION, REVELACION + 1.0)
        for a, d, r in SPARK:
            px = DNA_X + math.cos(a) * d * (0.3 + 0.7 * k)
            py = TOP_2M + 40 + math.sin(a) * d * 0.7 * (0.3 + 0.7 * k)
            if py < 1000:
                continue
            s.append(estrella(px, py, r * (1 - 0.3 * k) * (0.8 + 0.2 * pulso(t, 0.3, a)), "#fff3a0", a * 50 + t * 90))
    # motas de luz flotando
    for mx, my, mr, ph in MOTES:
        yy = 1000 + ((my - t * 30 - 1000) % 780)
        s.append(f"<circle cx='{mx + 14 * math.sin(t * 1.3 + ph):.0f}' cy='{yy:.0f}' r='{mr:.1f}' fill='#ffffff' opacity='{0.35 + 0.25 * math.sin(t * 2 + ph):.2f}'/>")
    s.append("</g>")
    # destello blanco de la revelación
    fl = max(0.0, 1 - abs(t - REVELACION - 0.05) / 0.25)
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.55 * fl:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
