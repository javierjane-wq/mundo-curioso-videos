"""Los primeros cepillos de dientes con cerdas (China, 1498) usaban pelos duros del cuello de un cerdo,
pegados a un mango de bambú o de hueso (Library of Congress).

0-2,5  un cepillo con mango de bambú entra desde la izquierda y frota a una muela sonriente; paisaje chino con pagoda
2,5-5  sigue cepillando: espuma y destellos, la muela se balancea feliz
5-7,2  el cepillo se para y se levanta (se ven sus cerdas oscuras); el arbusto se agita y asoman dos orejas
7,2    REVELACION: un cerdito salta del arbusto con su cresta de cerdas; rayos de luz, brillo en las cerdas y zoom
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.2
MUSICA = 7

TX, TY = 735, 1400          # centro de la muela
PX, PG = 320, 1860          # cerdito: centro x y línea del suelo

rng = np.random.default_rng(23)
FOAM = [(rng.uniform(-110, 110), rng.uniform(-40, 30), rng.uniform(10, 22), rng.uniform(0, 6.28), rng.uniform(0.8, 1.6)) for _ in range(22)]
PETALS = [(rng.uniform(0, W), rng.uniform(0, 1900), rng.uniform(6, 11), rng.uniform(0, 6.28), rng.uniform(40, 90)) for _ in range(18)]
GRASS = [(rng.uniform(0, W), rng.uniform(1520, 1900), rng.uniform(18, 34)) for _ in range(40)]

TOOTH = ("M-120 -110 Q-132 -172 -70 -172 Q-30 -172 0 -146 Q30 -172 70 -172 Q132 -172 120 -110 "
         "L110 40 Q104 152 62 160 Q34 162 28 92 Q20 62 0 62 Q-20 62 -28 92 Q-34 162 -62 160 "
         "Q-104 152 -110 40 Z")


def fondo(t, rv):
    top = mix("#8fd3f4", "#ffb648", rv); mid = mix("#c7ecfb", "#ffd98a", rv); low = mix("#fff1d6", "#fff3c9", rv)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='burst'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95*rv:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffe07a' stop-opacity='{0.55*rv:.3f}'/>"
            f"<stop offset='1' stop-color='#ffb648' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol suave a la derecha
    s.append(f"<circle cx='900' cy='820' r='{70 + 4*math.sin(t*2):.0f}' fill='#fff6c8' stroke='#ffc95a' stroke-width='8'/>")
    # nubes que pasan
    for i, (cx, cy, sc, v) in enumerate([(150, 330, 1.2, 18), (760, 560, 1.0, 12), (420, 860, 0.8, 22)]):
        x = (cx + t * v) % 1400 - 200
        s.append(f"<g transform='translate({x:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 50 Q10 0 70 10 Q100 -35 160 0 Q220 -10 240 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # montañas lejanas
    s.append(f"<path d='M-20 1250 Q120 1040 260 1180 Q380 1000 540 1170 Q700 1020 860 1160 Q980 1060 1100 1150 L1100 1500 L-20 1500 Z' "
             f"fill='{mix('#9cc9b8', '#d8b56a', rv*0.5)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # pagoda lejana
    s.append(pagoda(965, 1300, rv))
    # colinas cercanas
    s.append(f"<path d='M-20 1360 Q260 1280 540 1350 T1100 1330 L1100 1520 L-20 1520 Z' fill='{mix('#7cc36a', '#a8c45a', rv*0.4)}' stroke='{INK}' stroke-width='{LW}'/>")
    # prado
    s.append(f"<path d='M-20 1470 Q300 1440 600 1470 T1100 1460 L1100 1940 L-20 1940 Z' fill='{mix('#8ed36e', '#b4d868', rv*0.4)}' stroke='{INK}' stroke-width='{LW}'/>")
    for gx, gy, gh in GRASS:
        sw = 4 * math.sin(t * 2.5 + gx)
        s.append(f"<path d='M{gx:.0f} {gy:.0f} q{-6+sw:.1f} {-gh*0.6:.1f} {-2+sw:.1f} {-gh:.1f} M{gx:.0f} {gy:.0f} q{8+sw:.1f} {-gh*0.5:.1f} {10+sw:.1f} {-gh*0.85:.1f}' "
                 f"stroke='#4f9a45' stroke-width='5' fill='none' stroke-linecap='round'/>")
    # bambú en los bordes
    for bx, ph in ((40, 0.0), (1045, 1.3), (115, 2.1)):
        sw = 6 * math.sin(t * 1.4 + ph)
        s.append(bambu(bx, sw, ph))
    return defs, "".join(s)


def pagoda(x, y, rv):
    c = mix('#d8574a', '#e0784a', rv); roof = mix('#5c6d8a', '#7a6a8a', rv)
    s = [f"<g transform='translate({x},{y})' opacity='0.92'>"]
    for i, (w, h) in enumerate([(70, 40), (58, 36), (46, 32)]):
        yy = -i * 62
        s.append(f"<rect x='{-w*0.6:.0f}' y='{yy-36}' width='{w*1.2:.0f}' height='36' fill='{c}' stroke='{INK}' stroke-width='5'/>")
        s.append(f"<path d='M{-w-14} {yy-30} Q0 {yy-70} {w+14} {yy-30} Q{w*0.5:.0f} {yy-48} 0 {yy-52} Q{-w*0.5:.0f} {yy-48} {-w-14} {yy-30} Z' fill='{roof}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    s.append(f"<line x1='0' y1='-176' x2='0' y2='-215' stroke='{INK}' stroke-width='6'/>")
    s.append("</g>")
    return "".join(s)


def bambu(x, sw, ph):
    s = [f"<g transform='translate({x},1520) rotate({sw*0.4:.2f})'>"]
    s.append(f"<rect x='-20' y='-900' width='40' height='900' rx='12' fill='#9ccc4a' stroke='{INK}' stroke-width='7'/>")
    for k in range(1, 7):
        y = -k * 135
        s.append(f"<line x1='-20' y1='{y}' x2='20' y2='{y}' stroke='{INK}' stroke-width='6'/>")
        side = 1 if (k + int(ph * 10)) % 2 else -1
        ang = side * (35 + 8 * math.sin(ph + k))
        s.append(f"<g transform='translate({side*18},{y}) rotate({ang:.1f})'>"
                 f"<path d='M0 0 Q{side*60} -18 {side*120} 0 Q{side*60} 18 0 0 Z' fill='#5fae3c' stroke='{INK}' stroke-width='5'/></g>")
    s.append("</g>")
    return "".join(s)


def muela(t, rv):
    bob = 6 * math.sin(t * 3.2)
    tilt = 4 * math.sin(t * 2.2) if t < 4.9 else lerp(0, -8, seg(t, 5.2, 6.0))
    sorpresa = seg(t, 7.2, 7.5)
    s = [f"<g transform='translate({TX},{TY + bob:.1f}) rotate({tilt:.2f}) scale(1.15)'>"]
    s.append(f"<ellipse cx='0' cy='{166 - bob:.0f}' rx='140' ry='18' fill='#000' opacity='0.18'/>")
    s.append(f"<path d='{TOOTH}' fill='#fffdf6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append("<path d='M-85 -140 Q-95 -110 -90 -60' stroke='#ffffff' stroke-width='14' fill='none' stroke-linecap='round'/>")
    s.append("<path d='M-85 -140 Q-95 -110 -90 -60' stroke='#dfe9f2' stroke-width='5' fill='none' stroke-linecap='round' opacity='0.7'/>")
    # ojos (miran a la izquierda, al arbusto, desde 5,2 s)
    look = lerp(0, -12, seg(t, 5.2, 6.0))
    blink = 0.12 if ((t + 1.3) % 2.9) < 0.12 and sorpresa == 0 else 1.0
    er = lerp(28, 34, sorpresa)
    for ex in (-46, 46):
        s.append(f"<g transform='translate({ex},-62) scale(1,{blink})'>"
                 f"<ellipse rx='{er:.0f}' ry='{er*1.15:.0f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{look:.1f}' cy='4' r='{lerp(16, 12, sorpresa):.0f}' fill='{INK}'/>"
                 f"<circle cx='{look-5:.1f}' cy='-3' r='6' fill='#fff'/></g>")
        # cejas
        s.append(f"<path d='M{ex-22} {-112 - 14*sorpresa:.0f} Q{ex} {-124 - 16*sorpresa:.0f} {ex+22} {-112 - 14*sorpresa:.0f}' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    for cx in (-78, 78):
        s.append(f"<ellipse cx='{cx}' cy='-12' rx='18' ry='10' fill='#ff9db0' opacity='0.8'/>")
    if sorpresa > 0:
        s.append(f"<ellipse cx='0' cy='4' rx='{14 + 8*sorpresa:.0f}' ry='{10 + 16*sorpresa:.0f}' fill='#7a2a2a' stroke='{INK}' stroke-width='6'/>")
    else:
        s.append(f"<path d='M-30 -6 Q0 30 30 -6 Z' fill='#7a2a2a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M-16 10 Q0 20 16 10' stroke='#ff7f8f' stroke-width='6' fill='none'/>")
    s.append("</g>")
    return "".join(s)


def cepillo_pos(t):
    entra = seg(t, 0, 1.1)
    if t < 4.9:
        frota = 70 * math.sin(2 * math.pi * 2.0 * t) * seg(t, 0.8, 1.2)
    else:
        frota = 70 * math.sin(2 * math.pi * 2.0 * 4.9) * (1 - seg(t, 4.9, 5.4))
    hx = TX + lerp(-560, 0, entra) + frota
    lift = seg(t, 5.0, 6.0)
    hy = TY - 196 - lerp(0, 40, lift)
    rot = lerp(0, -5, lift) + 2 * math.sin(t * 3) * lift
    return hx, hy, rot


def cepillo(t, rv):
    hx, hy, rot = cepillo_pos(t)
    glow = seg(t, 7.2, 7.6) * (0.65 + 0.35 * math.sin(t * 9))
    s = [f"<g transform='translate({hx:.1f},{hy:.1f}) rotate({rot:.2f})'>"]
    # mango de bambú (hacia la izquierda)
    s.append(f"<path d='M-600 -118 L40 -118 Q70 -118 70 -96 L70 -70 Q70 -48 40 -48 L-600 -48 Q-624 -48 -624 -83 Q-624 -118 -600 -118 Z' fill='#d9c26a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append("<path d='M-596 -104 L40 -104' stroke='#f1e3a0' stroke-width='9' stroke-linecap='round'/>")
    for nx in (-470, -300, -150):
        s.append(f"<path d='M{nx} -118 Q{nx+9} -83 {nx} -48' stroke='{INK}' stroke-width='7' fill='none'/>")
        s.append(f"<path d='M{nx+11} -118 Q{nx+20} -83 {nx+11} -48' stroke='#b39a45' stroke-width='5' fill='none'/>")
    # cabeza del cepillo (más ancha) con las cerdas de cerdo, oscuras y duras, hacia la muela
    s.append(f"<rect x='-135' y='-74' width='270' height='40' rx='12' fill='#e6d07a' stroke='{INK}' stroke-width='{LW}'/>")
    if glow > 0:
        s.append(f"<rect x='-150' y='-46' width='300' height='96' rx='22' fill='#fff27a' opacity='{glow*0.85:.2f}'/>")
    for i in range(16):
        bx = -118 + i * 15.7
        wig = 3 * math.sin(t * 20 + i) if t < 4.9 else 0
        s.append(f"<path d='M{bx-6:.1f} -36 L{bx+6:.1f} -36 L{bx+3+wig:.1f} 30 L{bx-3+wig:.1f} 30 Z' fill='#3a281e' stroke='{INK}' stroke-width='3' stroke-linejoin='round'/>")
        s.append(f"<line x1='{bx:.1f}' y1='-32' x2='{bx+wig:.1f}' y2='22' stroke='#8a6a50' stroke-width='2'/>")
    s.append("</g>")
    return "".join(s)


def espuma(t):
    k = seg(t, 1.2, 2.0) * (1 - seg(t, 5.2, 6.4))
    if k <= 0:
        return ""
    s = []
    for fx, fy, fr, ph, sp in FOAM:
        r = fr * k * (0.8 + 0.25 * math.sin(t * 4 * sp + ph))
        x = TX + fx + 6 * math.sin(t * 3 + ph); y = TY - 195 + fy - 30 * ((t * sp + ph) % 1.0)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#ffffff' stroke='#9fd6f0' stroke-width='3' opacity='0.92'/>")
    # destellos de limpio
    for i, (dx, dy) in enumerate([(-170, -120), (170, -60), (150, 80), (-160, 40)]):
        a = k * clamp(0.5 + 0.5 * math.sin(t * 6 + i * 1.7))
        if a > 0.05:
            sc = 0.6 + 0.6 * a
            s.append(f"<g transform='translate({TX+dx},{TY+dy}) scale({sc:.2f})' opacity='{a:.2f}'>"
                     f"<path d='M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7 Z' fill='#fff7a8' stroke='{INK}' stroke-width='4'/></g>")
    return "".join(s)


def cerdito(t, rv):
    sc = rebote(t, 7.2, 0.55)
    if sc <= 0:
        return ""
    bob = 5 * math.sin(t * 6)
    blink = 0.12 if (t % 2.3) < 0.1 else 1.0
    glow = seg(t, 7.3, 7.7) * (0.65 + 0.35 * math.sin(t * 9))
    s = [f"<g transform='translate({PX},{PG}) scale({0.88*sc:.4f}) translate(0,{bob:.1f})'>"]
    s.append("<ellipse cx='0' cy='4' rx='190' ry='22' fill='#000' opacity='0.2'/>")
    # cola rizada
    s.append(f"<path d='M-160 -130 q-40 -10 -36 -40 q4 -26 26 -14 q16 12 -6 26' stroke='{INK}' stroke-width='14' fill='none' stroke-linecap='round'/>"
             f"<path d='M-160 -130 q-40 -10 -36 -40 q4 -26 26 -14 q16 12 -6 26' stroke='#f59bb0' stroke-width='6' fill='none' stroke-linecap='round'/>")
    # patas
    for lx in (-110, -55, 50, 105):
        s.append(f"<rect x='{lx-20}' y='-70' width='40' height='70' rx='12' fill='#f7a9bb' stroke='{INK}' stroke-width='7'/>"
                 f"<rect x='{lx-20}' y='-18' width='40' height='18' rx='6' fill='#7a4a3a' stroke='{INK}' stroke-width='6'/>")
    # cuerpo
    s.append(f"<ellipse cx='-10' cy='-150' rx='175' ry='110' fill='#ffbccb' stroke='{INK}' stroke-width='{LW}'/>")
    s.append("<ellipse cx='-60' cy='-195' rx='70' ry='28' fill='#ffd6df' opacity='0.8'/>")
    # cresta de cerdas a lo largo del cuello y el lomo
    if glow > 0:
        s.append(f"<path d='M-60 -250 Q20 -290 110 -282' stroke='#fff27a' stroke-width='90' fill='none' stroke-linecap='round' opacity='{glow*0.9:.2f}'/>")
    for i in range(13):
        u = i / 12
        bx = lerp(-60, 115, u); by = -248 - 40 * math.sin(math.pi * (u * 0.8 + 0.1)) + (12 if u > 0.85 else 0)
        ang = lerp(-35, 25, u) + 5 * math.sin(t * 8 + i)
        s.append(f"<g transform='translate({bx:.1f},{by:.1f}) rotate({ang:.1f})'>"
                 f"<path d='M-10 8 L0 -52 L10 8 Z' fill='#3a281e' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/></g>")
    # cabeza
    s.append(f"<g transform='translate(135,-185)'>")
    for ex, rot in ((-55, -20), (50, 25)):
        s.append(f"<g transform='translate({ex},-70) rotate({rot + 6*math.sin(t*5 + ex):.1f})'>"
                 f"<path d='M-30 10 L0 -55 L30 10 Z' fill='#ffb0c2' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M-14 4 L0 -30 L14 4 Z' fill='#f07f9a'/></g>")
    s.append(f"<circle cx='0' cy='0' r='100' fill='#ffbccb' stroke='{INK}' stroke-width='{LW}'/>")
    for ex in (-38, 38):
        s.append(f"<g transform='translate({ex},-28) scale(1,{blink})'><ellipse rx='17' ry='21' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='4' cy='3' r='10' fill='{INK}'/><circle cx='0' cy='-3' r='4' fill='#fff'/></g>")
    for cx in (-62, 62):
        s.append(f"<ellipse cx='{cx}' cy='18' rx='16' ry='9' fill='#ff8fa8' opacity='0.85'/>")
    s.append(f"<ellipse cx='8' cy='30' rx='48' ry='34' fill='#ff9fb5' stroke='{INK}' stroke-width='7'/>")
    for nx in (-8, 24):
        s.append(f"<ellipse cx='{nx}' cy='30' rx='8' ry='12' fill='#9a3a52'/>")
    s.append(f"<path d='M-14 72 Q8 86 30 72' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    s.append("</g></g>")
    return "".join(s)


def arbusto(t):
    shake = 0
    if 5.6 < t < 7.25:
        shake = 7 * math.sin(t * 40) * seg(t, 5.6, 6.6)
    pop = seg(t, 7.2, 7.5)
    s = [f"<g transform='translate({330 + shake - 150*pop:.1f},{PG + 40}) rotate({shake*0.3:.1f})'>"]
    for bx, by, br in ((-120, -40, 70), (-40, -80, 90), (60, -60, 80), (140, -30, 64), (10, -10, 80)):
        s.append(f"<circle cx='{bx}' cy='{by}' r='{br}' fill='#3f9b4a' stroke='{INK}' stroke-width='{LW}'/>")
    for bx, by, br in ((-120, -40, 70), (-40, -80, 90), (60, -60, 80), (140, -30, 64), (10, -10, 80)):
        s.append(f"<circle cx='{bx}' cy='{by}' r='{br-12}' fill='#4fb158'/>")
    for fx, fy in ((-70, -110), (40, -120), (120, -60), (-150, -40)):
        s.append(f"<circle cx='{fx}' cy='{fy}' r='11' fill='#ffd84a' stroke='{INK}' stroke-width='4'/>")
    s.append("</g>")
    return "".join(s)


def orejas_asomando(t):
    k = seg(t, 6.2, 6.8) * (1 - seg(t, 7.15, 7.25))
    if k <= 0:
        return ""
    y = PG - 50 - 85 * k + 6 * math.sin(t * 14)
    s = []
    for ex, rot in ((390, -20), (483, 25)):
        s.append(f"<g transform='translate({ex},{y:.1f}) rotate({rot}) scale(0.88)'>"
                 f"<path d='M-30 30 L0 -45 L30 30 Z' fill='#ffb0c2' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M-14 22 L0 -20 L14 22 Z' fill='#f07f9a'/></g>")
    return "".join(s)


def rayos(t, rv):
    if rv <= 0:
        return ""
    cx, cy = PX + 80, PG - 200
    s = [f"<circle cx='{cx}' cy='{cy}' r='{lerp(100, 620, rv):.0f}' fill='url(#burst)'/>"]
    s.append(f"<g transform='translate({cx},{cy}) rotate({t*18:.1f})' opacity='{0.55*rv:.2f}'>")
    for i in range(12):
        s.append(f"<path d='M0 0 L{-40} {-700} L{40} {-700} Z' fill='#fff3b0' transform='rotate({i*30})'/>")
    s.append("</g>")
    return "".join(s)


def petalos(t):
    s = []
    for px, py, pr, ph, sp in PETALS:
        y = (py + t * sp) % 1950 - 30
        x = px + 30 * math.sin(t * 1.3 + ph)
        s.append(f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='{pr:.1f}' ry='{pr*0.6:.1f}' fill='#ffc4d6' stroke='#e88aa8' stroke-width='2' "
                 f"transform='rotate({(t*60 + ph*57) % 360:.0f} {x:.0f} {y:.0f})' opacity='0.85'/>")
    return "".join(s)


def frame(t):
    rv = seg(t, 7.2, 7.8)
    defs, bg = fondo(t, rv)
    z = 1 + 0.06 * seg(t, 5.0, 7.0) + 0.06 * seg(t, 7.2, 8.0)
    cx = lerp(640, 540, seg(t, 7.2, 8.0)); cy = lerp(1400, 1700, seg(t, 7.2, 8.0))
    cuerpo = (bg + rayos(t, rv) + muela(t, rv) + espuma(t) + cepillo(t, rv)
              + orejas_asomando(t) + cerdito(t, rv) + arbusto(t) + petalos(t))
    contenido = f"<g transform='translate({cx:.1f},{cy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})'>{cuerpo}</g>"
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{contenido}</svg>")
