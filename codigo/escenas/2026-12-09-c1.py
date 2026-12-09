"""2026-12-09-c1 · Animales: las ranas usan los ojos para tragar. Al tragar, hunden los ojos dentro de
la cabeza (los bajan hacia la boca) y así empujan la comida hacia la garganta; sin ese movimiento una
rana leopardo necesita casi el doble de tragos por grillo (Levine, Monroy y Brainerd, J. Exp. Biol. 2004;
Discover Magazine).

Una rana verde llega de un salto a un nenúfar de la charca, una mosca zumba alrededor y la rana la caza
con la lengua. Con la boca llena (mofletes hinchados) mastica en vano, la garganta late y la rana se
esfuerza. En la REVELACION los ojos se hunden dentro de la cabeza, una vista de rayos X muestra los
globos oculares empujando la mosca hacia la garganta, con flechas, halo dorado y zoom. Después los
ojos vuelven a salir y la rana sonríe.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 7.0    # los ojos se hunden: golpe musical
MUSICA = 4

AGUA = 1170         # línea donde empieza la charca
FX, FY = 540, 1640  # posición final de la rana (pie del cuerpo)

rng = np.random.default_rng(91)
CLOUDS = [(180, 520, 1.0, 14), (760, 380, 0.8, 10), (980, 700, 0.7, 18), (420, 820, 0.6, 12)]
PADS = [(170, 1330, 120, 0.9), (930, 1290, 95, 0.8), (880, 1830, 150, 1.0), (140, 1840, 130, 1.0), (300, 1560, 70, 0.7)]
RIPPLES = [(rng.uniform(80, 1000), rng.uniform(1250, 1900), rng.uniform(0, 3)) for _ in range(9)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(330, 560), rng.uniform(12, 24), rng.uniform(0, 1)) for _ in range(14)]
REEDS = [(40, 1.0, 0.0), (95, 0.85, 1.3), (990, 0.95, 0.7), (1045, 0.8, 2.1)]


def cielo(t, rev):
    top = mix("#59c3f0", "#ffb648", rev); bot = mix("#c9f1ff", "#fff1b8", rev)
    s = [f"<rect width='{W}' height='{AGUA + 20}' fill='url(#sky)'/>"]
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient>")
    for i, (cx, cy, sc, sp) in enumerate(CLOUDS):
        x = (cx + t * sp) % 1400 - 200
        s.append(f"<g transform='translate({x:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 60 Q-10 10 50 15 Q70 -35 130 -5 Q170 -40 215 5 Q270 5 260 60 Z' fill='#ffffff' "
                 f"stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.95'/></g>")
    # árboles y arbustos de la orilla del fondo
    s.append(f"<path d='M-20 {AGUA + 10} L-20 1060 Q40 990 120 1030 Q170 960 250 1010 Q300 975 360 1040 "
             f"Q420 1000 470 1050 Q560 1020 640 1055 Q700 985 780 1020 Q850 960 930 1015 Q1000 980 1100 1040 "
             f"L1100 {AGUA + 10} Z' fill='{mix('#3f9b4a', '#5b9a3a', rev)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M-20 {AGUA + 10} L-20 1110 Q90 1080 200 1105 Q330 1075 460 1110 Q600 1085 740 1110 "
             f"Q880 1080 1100 1105 L1100 {AGUA + 10} Z' fill='{mix('#57b85a', '#77b24a', rev)}' stroke='{INK}' stroke-width='7'/>")
    return defs, "".join(s)


def charca(t, rev):
    s = [f"<rect x='0' y='{AGUA}' width='{W}' height='{H - AGUA}' fill='url(#water)'/>",
         f"<line x1='0' y1='{AGUA}' x2='{W}' y2='{AGUA}' stroke='{INK}' stroke-width='{LW}'/>"]
    defs = (f"<linearGradient id='water' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#4fb6d6', '#59b9c4', rev)}'/>"
            f"<stop offset='1' stop-color='{mix('#24799e', '#2f8a90', rev)}'/></linearGradient>")
    # brillos del agua
    for i in range(7):
        y = AGUA + 60 + i * 105
        x = (i * 173 + t * 25 * (1 if i % 2 else -1)) % 1200 - 60
        s.append(f"<path d='M{x:.0f} {y} q30 -10 60 0 t60 0' fill='none' stroke='#bdeefc' stroke-width='6' stroke-linecap='round' opacity='0.6'/>")
    # ondas que se abren
    for rx, ry, ph in RIPPLES:
        k = ((t + ph) % 3.0) / 3.0
        s.append(f"<ellipse cx='{rx:.0f}' cy='{ry:.0f}' rx='{20 + 90 * k:.0f}' ry='{6 + 26 * k:.0f}' fill='none' "
                 f"stroke='#d8f6ff' stroke-width='5' opacity='{0.7 * (1 - k):.2f}'/>")
    # nenúfares
    for px, py, r, sc in PADS:
        bob = 4 * math.sin(t * 1.7 + px)
        s.append(nenufar(px, py + bob, r, 0.38))
    # flor de loto en un nenúfar
    s.append(f"<g transform='translate(930,{1270 + 4 * math.sin(t * 1.7 + 930):.0f})'>"
             + "".join(f"<ellipse cx='0' cy='-22' rx='16' ry='34' fill='#ff9ec4' stroke='{INK}' stroke-width='5' transform='rotate({a})'/>" for a in (-50, -25, 25, 50, 0))
             + f"<circle cx='0' cy='-8' r='12' fill='#ffd84a' stroke='{INK}' stroke-width='5'/></g>")
    return defs, "".join(s)


def nenufar(x, y, r, ry_k):
    ry = r * ry_k
    # círculo con una muesca en forma de cuña
    a1, a2 = math.radians(-70), math.radians(-110)
    p1 = (x + r * math.cos(a1), y + ry * math.sin(a1)); p2 = (x + r * math.cos(a2), y + ry * math.sin(a2))
    return (f"<path d='M{x:.0f} {y:.0f} L{p1[0]:.0f} {p1[1]:.0f} A{r} {ry:.0f} 0 1 1 {p2[0]:.0f} {p2[1]:.0f} Z' "
            f"fill='#4caf3e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M{x:.0f} {y:.0f} L{x - r * 0.6:.0f} {y + ry * 0.4:.0f} M{x:.0f} {y:.0f} L{x + r * 0.6:.0f} {y + ry * 0.4:.0f} "
            f"M{x:.0f} {y:.0f} L{x:.0f} {y + ry * 0.8:.0f}' stroke='#2f8a2c' stroke-width='5' stroke-linecap='round'/>")


def juncos(t):
    s = []
    for x, sc, ph in REEDS:
        a = 3 * math.sin(t * 1.6 + ph)
        s.append(f"<g transform='translate({x},1930) rotate({a:.2f}) scale({sc})'>"
                 f"<path d='M0 0 Q-10 -400 6 -760' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<path d='M0 0 Q-10 -400 6 -760' fill='none' stroke='#6aa83a' stroke-width='8' stroke-linecap='round'/>"
                 f"<rect x='-17' y='-930' width='38' height='170' rx='19' fill='#7a4a2a' stroke='{INK}' stroke-width='7'/>"
                 f"<line x1='2' y1='-930' x2='2' y2='-985' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
                 f"<path d='M0 -120 Q60 -330 30 -520 Q10 -330 0 -200' fill='#8cc448' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    return "".join(s)


def mosca_pos(t):
    """La mosca revolotea y a los 1,75 s la atrapa la lengua."""
    if t < 1.75:
        x = 770 + 120 * math.cos(t * 3.2) - 60 * t
        y = 1180 + 60 * math.sin(t * 5.1)
        return x, y
    return None


def mosca(x, y, t, sc=1.0):
    w = 18 * math.sin(t * 90)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sc})'>"
            f"<ellipse cx='-8' cy='-16' rx='20' ry='11' fill='#e8f7ff' stroke='{INK}' stroke-width='4' opacity='0.9' transform='rotate({-30 + w:.1f} -8 -6)'/>"
            f"<ellipse cx='8' cy='-16' rx='20' ry='11' fill='#e8f7ff' stroke='{INK}' stroke-width='4' opacity='0.9' transform='rotate({30 - w:.1f} 8 -6)'/>"
            f"<ellipse cx='0' cy='0' rx='16' ry='13' fill='#3a3f4a' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='-12' cy='-4' r='7' fill='#c0392b' stroke='{INK}' stroke-width='3'/></g>")


def ojo(cx, cy, blink, look, cerrar):
    """Ojo de rana: bulto verde, globo dorado con pupila horizontal y párpado."""
    lid = max(blink, cerrar)
    g = [f"<g transform='translate({cx:.1f},{cy:.1f})'>",
         f"<circle r='66' fill='#5fc24a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<circle r='50' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>",
         f"<ellipse cx='{look:.1f}' cy='4' rx='30' ry='13' fill='{INK}'/>",
         f"<circle cx='{look - 14:.1f}' cy='-14' r='9' fill='#fff'/>"]
    if lid > 0.02:
        h = 104 * lid
        g.append(f"<clipPath id='lid{int(cx)}'><circle r='52'/></clipPath>"
                 f"<rect x='-52' y='-52' width='104' height='{h:.1f}' fill='#4fb03c' clip-path='url(#lid{int(cx)})'/>"
                 f"<line x1='-48' y1='{-52 + h:.1f}' x2='48' y2='{-52 + h:.1f}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def cara(curva):
    g = [f"<path d='M-185 -238 Q0 {-238 + curva:.1f} 185 -238' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"]
    for sx in (-1, 1):
        g.append(f"<path d='M{sx * 185} -238 q{sx * 14} -6 {sx * 18} -20' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
        g.append(f"<ellipse cx='{sx * 32}' cy='-305' rx='8' ry='5' fill='{INK}'/>")
    return "".join(g)


def rana(t):
    # salto de entrada: de un nenúfar pequeño al grande
    k = seg(t, 0, 0.85)
    x = lerp(320, FX, k)
    y = FY - 330 * math.sin(math.pi * clamp(t / 0.85)) if t < 0.85 else FY
    land = clamp((t - 0.85) / 0.35) if t >= 0.85 else 0
    squash = 1 - 0.12 * math.sin(math.pi * land)          # aplastado al aterrizar
    stretch = 1.12 if t < 0.85 else 1.0
    lleno = seg(t, 2.15, 2.45) * (1 - seg(t, 7.0, 7.6))   # mofletes con comida
    esfuerzo = seg(t, 5.0, 6.2) * (1 - seg(t, 7.6, 8.0))  # se esfuerza por tragar
    hundir = 0.25 * seg(t, 6.0, 6.9) + 0.75 * seg(t, 6.9, 7.3)   # ojos hundidos (1 = del todo)
    hundir *= 1 - seg(t, 8.5, 8.9)
    sacude = 4 * math.sin(t * 40) * esfuerzo * (1 - seg(t, 6.9, 7.0))
    blink = 1.0 if (t % 2.7) < 0.12 and t > 1 else 0.0
    cerrar = 0.45 * esfuerzo + 0.0 * hundir
    look = 0
    mp = mosca_pos(t)
    if mp: look = clamp((mp[0] - x) / 25, -14, 14)
    sonrisa = seg(t, 8.7, 9.2)
    garg = 1 + 0.25 * (0.5 + 0.5 * math.sin(t * 7)) + 0.4 * esfuerzo
    hr = 230 + 18 * lleno

    g = [f"<g transform='translate({x + sacude:.1f},{y:.1f}) scale({1 / squash if land else 1:.3f},{squash * stretch:.3f})'>"]
    g.append(f"<ellipse cx='0' cy='12' rx='250' ry='34' fill='#000' opacity='{0.22 if t >= 0.85 else 0.1}'/>")
    # patas traseras (muslos plegados y pies palmeados)
    for sx in (-1, 1):
        g.append(f"<ellipse cx='{sx * 185}' cy='-70' rx='105' ry='78' fill='#4fb03c' stroke='{INK}' stroke-width='{LW}' transform='rotate({sx * -20} {sx * 185} -70)'/>")
        g.append(f"<path d='M{sx * 160} -10 L{sx * 300} -8 L{sx * 330} 18 L{sx * 290} 10 L{sx * 285} 26 L{sx * 250} 8 L{sx * 230} 24 L{sx * 200} 8 L{sx * 150} 12 Z' "
                 f"fill='#5fc24a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # ojos (detrás de la cabeza: al hundirse, la cabeza los tapa)
    ey = -400 + 92 * hundir
    for sx in (-1, 1):
        g.append(ojo(sx * 125, ey, blink, look, cerrar))
    # cuerpo + cabeza con contorno común (truco: trazo doble y después relleno)
    forma = (f"<ellipse cx='0' cy='-130' rx='205' ry='140'/>"
             f"<ellipse cx='0' cy='-262' rx='{hr:.1f}' ry='105'/>")
    g.append(f"<g fill='#5fc24a' stroke='{INK}' stroke-width='{2 * LW}'>{forma}</g>")
    g.append(f"<g fill='#5fc24a'>{forma}</g>")
    # manchas
    for mx, my, mr in ((-120, -170, 22), (130, -150, 18), (-60, -300, 14), (80, -320, 16), (150, -240, 12)):
        g.append(f"<ellipse cx='{mx}' cy='{my}' rx='{mr}' ry='{mr * 0.8:.0f}' fill='#3f9a34' opacity='0.8'/>")
    # barriga
    g.append(f"<ellipse cx='0' cy='-95' rx='130' ry='90' fill='#dff3a6' stroke='{INK}' stroke-width='6'/>")
    # garganta que late
    g.append(f"<ellipse cx='0' cy='-206' rx='{62 * garg:.1f}' ry='{14 * garg:.1f}' fill='#eaf8b8' stroke='{INK}' stroke-width='4'/>")
    # mofletes hinchados
    if lleno > 0.02:
        for sx in (-1, 1):
            g.append(f"<ellipse cx='{sx * (175 + 10 * lleno):.0f}' cy='-228' rx='{62 * lleno:.1f}' ry='{50 * lleno:.1f}' fill='#78d45c' stroke='{INK}' stroke-width='6'/>")
    # boca
    if t < 2.2 and t > 1.5:
        g.append(f"<ellipse cx='0' cy='-222' rx='70' ry='{28 * math.sin(math.pi * (t - 1.5) / 0.7):.1f}' fill='#b8324a' stroke='{INK}' stroke-width='6'/>")
    curva = lerp(18, 40, sonrisa) - 14 * esfuerzo
    g.append(cara(curva))
    # mejillas rosadas
    g.append(f"<ellipse cx='-150' cy='-270' rx='26' ry='14' fill='#ff8fa3' opacity='0.55'/><ellipse cx='150' cy='-270' rx='26' ry='14' fill='#ff8fa3' opacity='0.55'/>")
    # gotas de esfuerzo
    if esfuerzo > 0.05:
        for i, sx in enumerate((-1, 1)):
            k2 = ((t * 1.3 + i * 0.5) % 1.0)
            g.append(f"<path d='M{sx * (240 + 20 * k2):.0f} {-380 + 60 * k2:.0f} q-10 18 0 26 q10 -8 0 -26 Z' fill='#bfe9ff' stroke='{INK}' stroke-width='4' opacity='{esfuerzo * (1 - k2):.2f}'/>")
    # brazos delanteros
    for sx in (-1, 1):
        g.append(f"<path d='M{sx * 95} -120 Q{sx * 135} -60 {sx * 120} -8' fill='none' stroke='{INK}' stroke-width='42' stroke-linecap='round'/>")
        g.append(f"<path d='M{sx * 95} -120 Q{sx * 135} -60 {sx * 120} -8' fill='none' stroke='#5fc24a' stroke-width='26' stroke-linecap='round'/>")
        for d in (-26, 0, 26):
            g.append(f"<circle cx='{sx * 120 + d}' cy='2' r='12' fill='#78d45c' stroke='{INK}' stroke-width='5'/>")
    # vista de rayos X en la revelación
    xr = seg(t, 7.0, 7.5) * (1 - seg(t, 8.4, 8.9))
    if xr > 0.01:
        g.append(f"<clipPath id='cabeza'><ellipse cx='0' cy='-262' rx='{hr:.1f}' ry='105'/></clipPath>")
        g.append(f"<g clip-path='url(#cabeza)' opacity='{xr:.2f}'>")
        g.append(f"<rect x='-260' y='-400' width='520' height='260' fill='#c4f4ff' opacity='0.6'/>")
        # la mosca baja hacia la garganta entre los ojos
        fy = lerp(-285, -200, seg(t, 7.1, 8.1))
        g.append(f"<path d='M0 -300 L0 -160' stroke='#f7a8b8' stroke-width='60' stroke-linecap='round' opacity='0.8'/>")
        g.append(mosca(0, fy, t * 0.02, 1.3))
        # globos oculares empujando hacia abajo
        for sx in (-1, 1):
            g.append(f"<circle cx='{sx * 112}' cy='{ey + 6:.0f}' r='60' fill='#ffffff' stroke='{INK}' stroke-width='7' stroke-dasharray='14 8'/>")
            g.append(f"<circle cx='{sx * 112}' cy='{ey - 8:.0f}' r='30' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
            g.append(f"<ellipse cx='{sx * 112}' cy='{ey - 6:.0f}' rx='18' ry='8' fill='{INK}'/>")
        g.append("</g>")
        g.append(cara(curva))
    g.append("</g>")
    # flechas a los lados (fuera del grupo para que no se deformen)
    if xr > 0.01:
        for sx in (-1, 1):
            ay = FY - 560 + 30 * ((t * 1.6) % 1.0)
            ax = FX + sx * 125
            g.append(f"<g transform='translate({ax},{ay:.0f})' opacity='{xr:.2f}'>"
                     f"<path d='M-22 0 L22 0 L22 50 L46 50 L0 100 L-46 50 L-22 50 Z' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    # lengua que caza la mosca
    if 1.55 < t < 2.2:
        tip_t = 1.75
        if t <= tip_t:
            k2 = seg(t, 1.55, tip_t)
        else:
            k2 = 1 - seg(t, tip_t, 2.15)
        target = mosca_pos(tip_t - 0.001)
        mx0, my0 = x, y - 222
        tx, ty = lerp(mx0, target[0], k2), lerp(my0, target[1], k2)
        g.append(f"<path d='M{mx0:.0f} {my0:.0f} Q{(mx0 + tx) / 2:.0f} {min(my0, ty) - 40:.0f} {tx:.0f} {ty:.0f}' fill='none' stroke='{INK}' stroke-width='34' stroke-linecap='round'/>"
                 f"<path d='M{mx0:.0f} {my0:.0f} Q{(mx0 + tx) / 2:.0f} {min(my0, ty) - 40:.0f} {tx:.0f} {ty:.0f}' fill='none' stroke='#ff6f8e' stroke-width='20' stroke-linecap='round'/>"
                 f"<circle cx='{tx:.0f}' cy='{ty:.0f}' r='22' fill='#ff6f8e' stroke='{INK}' stroke-width='6'/>")
        if t > tip_t:
            g.append(mosca(tx, ty, t, 0.9))
    return "".join(g)


def frame(t):
    rev = seg(t, 7.0, 7.6)
    d1, sky = cielo(t, rev)
    d2, water = charca(t, rev)
    defs = d1 + d2 + ("<radialGradient id='halo'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.95'/>"
                      "<stop offset='0.5' stop-color='#ffd54a' stop-opacity='0.55'/><stop offset='1' stop-color='#ffb02e' stop-opacity='0'/></radialGradient>")
    s = [sky, water]
    # nenúfar grande de la rana
    s.append(nenufar(FX, FY + 4 * math.sin(t * 1.7), 330, 0.26))
    # halo y rayos en la revelación
    if rev > 0.01:
        hx, hy = FX, FY - 300
        s.append(f"<circle cx='{hx}' cy='{hy}' r='{lerp(150, 560, rev):.0f}' fill='url(#halo)'/>")
        for a, r, w, ph in SPARK:
            ang = a + t * 0.6
            rr = r * (0.7 + 0.3 * rev) + 25 * math.sin(t * 4 + ph * 6)
            sx, sy = hx + rr * math.cos(ang), hy + rr * math.sin(ang) * 0.8
            s.append(f"<g transform='translate({sx:.0f},{sy:.0f}) rotate({t * 90 + ph * 360:.0f}) scale({rev * (0.6 + 0.4 * math.sin(t * 6 + ph * 9)):.2f})'>"
                     f"<path d='M0 -{w} L{w * 0.3:.0f} 0 L0 {w} L-{w * 0.3:.0f} 0 Z' fill='#fff8d0' stroke='{INK}' stroke-width='3'/></g>")
    # salpicadura al aterrizar
    sp = clamp((t - 0.8) / 0.6)
    if 0 < sp < 1:
        for i in range(8):
            a = math.pi * (0.1 + 0.8 * i / 7)
            r = 260 + 120 * sp
            s.append(f"<circle cx='{FX - r * math.cos(a):.0f}' cy='{FY - 30 - 140 * sp * math.sin(a) + 160 * sp * sp:.0f}' r='{12 * (1 - sp) + 3:.0f}' fill='#cdf3ff' stroke='{INK}' stroke-width='4'/>")
    s.append(rana(t))
    mp = mosca_pos(t)
    if mp: s.append(mosca(mp[0], mp[1], t))
    escena = "".join(s)
    z = 1 + 0.32 * seg(t, 7.0, 7.8) - 0.12 * seg(t, 8.6, 9.6)
    cuerpo = f"<rect width='{W}' height='{H}' fill='#59c3f0'/>" + zoom(FX, FY - 330, z, escena) + juncos(t)
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{cuerpo}</svg>")
