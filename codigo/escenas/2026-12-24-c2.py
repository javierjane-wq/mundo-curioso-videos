"""2026-12-24-c2 · La primera postal de Navidad (Londres, 1843).

Henry Cole (personaje original, caballero victoriano con patillas) no da abasto contestando
cartas: los sobres llegan volando y la pila crece sin parar. Se le ocurre una tarjeta impresa,
la levanta y en la REVELACION salen disparadas cientos de postales con un destello dorado.
Protagonista y acción en la mitad de abajo; arriba solo la pared con una ventana nevada.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.2    # estallido de postales: golpe musical
MUSICA = 5

rng = np.random.default_rng(1843)
SNOW = [(rng.uniform(675, 945), rng.uniform(0, 1), rng.uniform(3, 6), rng.uniform(25, 55), rng.uniform(0, 6.28)) for _ in range(34)]
ENV_COL = ["#fbf3df", "#e9f1fb", "#fde6d2", "#f6efe0", "#e7f4e8"]

# pila de sobres: los 3 primeros ya están; el resto llega volando
BASE_Y, GROSOR, PILA_X = 1440, 24, 790
PILA = []
tt, paso = 0.15, 0.48
for i in range(16):
    llegada = -1.0 if i < 3 else tt
    if i >= 3:
        tt += paso; paso = max(0.2, paso * 0.9)
    PILA.append(dict(t=llegada, dx=rng.uniform(-20, 20), rot=rng.uniform(-4, 4),
                     col=ENV_COL[i % len(ENV_COL)], sello=rng.random() < 0.45, y0=rng.uniform(1040, 1180)))

BURST = []
for i in range(40):
    ang = rng.uniform(-165, -20) if i % 5 else rng.uniform(-10, 35)
    a = math.radians(ang)
    BURST.append(dict(a=a, r=rng.uniform(460, 620) if ang < -130 else rng.uniform(240, 600), s=rng.uniform(0.32, 0.55), d=i * 0.014,
                      spin=rng.uniform(-260, 260), col=["#c8283a", "#1f7a4a", "#2a5fa8", "#c8283a"][i % 4],
                      ph=rng.uniform(0, 6.28)))
SPARK = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(10, 22), rng.uniform(0, 6.28)) for _ in range(22)]


def sobre(x, y, w, h, col, rot=0.0, sello=False):
    s = (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f})'>"
         f"<rect x='{-w/2:.1f}' y='{-h/2:.1f}' width='{w:.1f}' height='{h:.1f}' rx='4' fill='{col}' stroke='{INK}' stroke-width='5'/>"
         f"<path d='M{-w/2+4:.1f} {-h/2+3:.1f} L0 {h*0.15:.1f} L{w/2-4:.1f} {-h/2+3:.1f}' fill='none' stroke='{INK}' stroke-width='3.5' stroke-linejoin='round'/>")
    if sello:
        s += f"<circle cx='0' cy='{h*0.12:.1f}' r='{h*0.28:.1f}' fill='#c8283a' stroke='{INK}' stroke-width='3'/>"
    return s + "</g>"


def postal(x, y, sc, rot, col="#c8283a"):
    """Tarjeta navideña original: color liso, marco dorado, ramita de acebo y copos."""
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({sc:.3f})'>"
            f"<rect x='-80' y='-105' width='160' height='210' rx='10' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-62' y='-87' width='124' height='174' rx='6' fill='none' stroke='#ffd35a' stroke-width='7'/>"
            f"<path d='M-8 -10 Q-46 -40 -58 -6 Q-40 -12 -36 12 Q-22 -6 -8 -10 Z' fill='#2fa35a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M8 -10 Q46 -40 58 -6 Q40 -12 36 12 Q22 -6 8 -10 Z' fill='#2fa35a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<circle cx='-10' cy='4' r='11' fill='#ff3b4a' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='10' cy='4' r='11' fill='#ff3b4a' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-12' r='11' fill='#ff3b4a' stroke='{INK}' stroke-width='4'/>"
            + "".join(f"<circle cx='{cx}' cy='{cy}' r='5' fill='#fff'/>" for cx, cy in ((-36, -62), (30, -58), (-30, 52), (34, 60), (0, 46), (4, -66)))
            + "</g>")


def caballero(t, idea, feliz):
    """Henry Cole como personaje original: levita azul, corbatín rojo, patillas castañas."""
    busy = 1 - idea
    g = []
    # cuerpo (levita)
    g.append(f"<path d='M240 1450 Q250 1300 300 1268 Q400 1236 500 1268 Q550 1300 560 1450 Z' fill='#2f3f66' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M352 1262 L400 1372 L448 1262 Z' fill='#fdfaf2' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M330 1270 L400 1400 L380 1450' fill='none' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M470 1270 L400 1400 L420 1450' fill='none' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M400 1290 L362 1270 L362 1312 Z M400 1290 L438 1270 L438 1312 Z' fill='#d0283a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
             f"<circle cx='400' cy='1291' r='9' fill='#a81e2e' stroke='{INK}' stroke-width='4'/>")
    # cuello
    g.append(f"<rect x='372' y='1215' width='56' height='50' fill='#f2c49a' stroke='{INK}' stroke-width='6'/>")
    # cabeza (leve balanceo mientras escribe)
    bob = busy * 4 * math.sin(t * 14) + 2 * math.sin(t * 2)
    tilt = busy * -5 + idea * 4
    g.append(f"<g transform='translate(0,{bob:.1f}) rotate({tilt:.1f} 400 1150)'>")
    g.append(f"<circle cx='306' cy='1150' r='20' fill='#f2c49a' stroke='{INK}' stroke-width='6'/><circle cx='494' cy='1150' r='20' fill='#f2c49a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='400' cy='1140' rx='94' ry='104' fill='#f7cfa6' stroke='{INK}' stroke-width='{LW}'/>")
    # pelo y patillas
    g.append(f"<path d='M308 1120 Q300 1036 400 1030 Q500 1036 492 1120 Q470 1072 430 1078 Q400 1060 360 1080 Q330 1080 308 1120 Z' fill='#7a4524' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M310 1118 Q300 1190 330 1222 Q350 1200 340 1150 Z' fill='#7a4524' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M490 1118 Q500 1190 470 1222 Q450 1200 460 1150 Z' fill='#7a4524' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # ojos: miran el papel (abajo-dcha) al escribir y arriba a la tarjeta con la idea
    blink = 0.12 if ((t + 1.3) % 2.7) < 0.12 else 1.0
    big = 1 + 0.25 * idea
    lx = lerp(7, 6, idea); ly = lerp(9, -8, idea)
    for ex in (362, 438):
        g.append(f"<g transform='translate({ex},1130) scale(1,{blink})'>"
                 f"<ellipse rx='{21*big:.1f}' ry='{25*big:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{lx:.1f}' cy='{ly:.1f}' r='11' fill='{INK}'/><circle cx='{lx-4:.1f}' cy='{ly-5:.1f}' r='4' fill='#fff'/></g>")
    # cejas: preocupadas -> alzadas
    wor = busy * seg(t, 1.8, 3.0)
    for s_ in (-1, 1):
        x1, x2 = 400 + s_ * 18, 400 + s_ * 62
        y1 = 1090 - 10 * wor - 18 * idea; y2 = 1094 + 8 * wor - 14 * idea
        g.append(f"<path d='M{x1} {y1:.1f} L{x2} {y2:.1f}' stroke='#5a3018' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='400' cy='1168' rx='15' ry='12' fill='#eea886' stroke='{INK}' stroke-width='5'/>")
    # bigote
    g.append(f"<path d='M400 1190 Q372 1180 350 1196 Q372 1206 400 1196 Q428 1206 450 1196 Q428 1180 400 1190 Z' fill='#7a4524' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # boca: apretada -> "¡oh!" -> sonrisa
    if feliz > 0.05:
        w_ = lerp(18, 40, feliz)
        g.append(f"<path d='M{400-w_:.1f} 1212 Q400 {1212+lerp(14,44,feliz):.1f} {400+w_:.1f} 1212 Z' fill='#9b2b2b' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    elif idea > 0.2:
        g.append(f"<ellipse cx='400' cy='1220' rx='{9+5*idea:.1f}' ry='{10+7*idea:.1f}' fill='#9b2b2b' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M384 1222 Q400 1214 416 1222' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # gotas de sudor
    sw = busy * seg(t, 2.4, 3.0)
    if sw > 0.02:
        for k, (sx, ph) in enumerate(((300, 0.0), (500, 0.5))):
            yy = 1080 + ((t + ph) % 1.0) * 70
            g.append(f"<path d='M{sx} {yy:.1f} q-10 18 0 26 q10 -8 0 -26 Z' fill='#7fd0ff' stroke='{INK}' stroke-width='4' opacity='{sw:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def brazo(t, idea):
    """Brazo derecho: garabatea con la pluma y luego levanta la tarjeta."""
    sx, sy = 512, 1300
    hx = lerp(560 + 34 * math.sin(t * 17) + 10 * math.sin(t * 31), 640, idea)
    hy = lerp(1432 + 6 * math.sin(t * 23), 1190, idea)
    ex = lerp(590, 640, idea); ey = lerp(1400, 1290, idea)
    d = f"M{sx} {sy} Q{ex:.1f} {ey:.1f} {hx:.1f} {hy:.1f}"
    g = [f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='62' stroke-linecap='round'/>",
         f"<path d='{d}' fill='none' stroke='#2f3f66' stroke-width='46' stroke-linecap='round'/>",
         f"<circle cx='{hx:.1f}' cy='{hy+4:.1f}' r='15' fill='#fdfaf2' stroke='{INK}' stroke-width='5'/>"]
    pen = 1 - seg(t, 4.95, 5.25)
    if pen > 0.02:
        g.append(f"<g transform='translate({hx:.1f},{hy-8:.1f}) rotate({30 + 8*math.sin(t*17):.1f})' opacity='{pen:.2f}'>"
                 f"<path d='M0 0 L4 -40 Q20 -110 8 -170 Q-28 -110 -6 -40 Z' fill='#fdfdfd' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M0 0 L4 -150' stroke='{INK}' stroke-width='3'/></g>")
    g.append(f"<circle cx='{hx:.1f}' cy='{hy:.1f}' r='26' fill='#f7cfa6' stroke='{INK}' stroke-width='6'/>")
    return "".join(g), hx, hy


def frame(t):
    idea = seg(t, 5.0, 5.7)
    rev = seg(t, 7.2, 7.8)
    feliz = seg(t, 7.15, 7.6)
    warm = seg(t, 7.1, 7.9)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>", "<defs>",
         f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#173a30', '#3f6b45', warm)}'/>"
         f"<stop offset='1' stop-color='{mix('#2c5a47', '#6f8f4a', warm)}'/></linearGradient>",
         "<linearGradient id='night' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#14204a'/><stop offset='1' stop-color='#3a5aa0'/></linearGradient>",
         f"<radialGradient id='vela'><stop offset='0' stop-color='#ffe9a8' stop-opacity='{0.55 - 0.25*warm:.2f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='oro'><stop offset='0' stop-color='#fff6c8' stop-opacity='{0.95*warm:.2f}'/>"
         f"<stop offset='0.4' stop-color='#ffd35a' stop-opacity='{0.6*warm:.2f}'/><stop offset='1' stop-color='#ffb000' stop-opacity='0'/></radialGradient>",
         "</defs>"]
    s.append(f"<rect width='{W}' height='{H}' fill='url(#wall)'/>")
    z = 1 + 0.03 * seg(t, 0, 7.0) + 0.11 * rev
    s.append(f"<g transform='translate(560,1250) scale({z:.4f}) translate(-560,-1250)'>")
    # papel pintado: rombos dorados suaves
    for yy in range(80, 1000, 120):
        for xx in range(60 + (yy // 120 % 2) * 60, 1080, 120):
            s.append(f"<path d='M{xx} {yy-16} L{xx+11} {yy} L{xx} {yy+16} L{xx-11} {yy} Z' fill='{mix('#3d7058', '#9fbf6a', warm)}' opacity='0.55'/>")
    # ventana nevada
    s.append(f"<rect x='660' y='560' width='300' height='390' rx='14' fill='url(#night)' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='890' cy='640' r='34' fill='#fff8d8' opacity='0.9'/>")
    for x0, f0, r_, sp, ph in SNOW:
        yy = 570 + ((f0 * 380 + t * sp) % 375)
        s.append(f"<circle cx='{x0 + 8*math.sin(t*1.5 + ph):.1f}' cy='{yy:.1f}' r='{r_:.1f}' fill='#fff' opacity='0.85'/>")
    s.append(f"<path d='M660 905 Q735 880 810 900 Q885 878 960 902 L960 950 L660 950 Z' fill='#f4f8ff' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<path d='M810 560 L810 950 M660 755 L960 755' stroke='#8a5a32' stroke-width='16'/>"
             f"<path d='M810 560 L810 950 M660 755 L960 755' stroke='{INK}' stroke-width='4' opacity='0.5'/>")
    s.append(f"<rect x='660' y='560' width='300' height='390' rx='14' fill='none' stroke='#8a5a32' stroke-width='14'/>"
             f"<rect x='648' y='548' width='324' height='414' rx='18' fill='none' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='636' y='950' width='348' height='26' rx='8' fill='#a8703e' stroke='{INK}' stroke-width='6'/>")
    # friso de madera
    s.append(f"<rect x='-20' y='1000' width='1120' height='460' fill='{mix('#6e4126', '#8e5a32', warm)}' stroke='{INK}' stroke-width='{LW}'/>")
    for px in range(20, 1080, 270):
        s.append(f"<rect x='{px+18}' y='1050' width='230' height='330' rx='10' fill='none' stroke='{mix('#4f2c18', '#6e4126', warm)}' stroke-width='8'/>")
    # guirnalda de acebo con lucecitas
    s.append(f"<path d='M-10 1000 Q135 1050 270 1004 Q405 1054 540 1004 Q675 1054 810 1004 Q945 1054 1090 1004' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>"
             f"<path d='M-10 1000 Q135 1050 270 1004 Q405 1054 540 1004 Q675 1054 810 1004 Q945 1054 1090 1004' fill='none' stroke='#2f8f4e' stroke-width='20' stroke-linecap='round'/>")
    for i in range(12):
        lx = 45 + i * 90
        ly = 1004 + 40 * abs(math.sin(math.pi * (lx + 10) / 270)) + 8
        on = 0.5 + 0.5 * math.sin(t * 5 + i * 1.7)
        col = ["#ff4d5a", "#ffd35a", "#6fd3ff"][i % 3]
        s.append(f"<circle cx='{lx}' cy='{ly:.1f}' r='{20+6*on:.1f}' fill='{col}' opacity='{0.25*on:.2f}'/>"
                 f"<circle cx='{lx}' cy='{ly:.1f}' r='10' fill='{mix('#8a6a4a', col, 0.35 + 0.65*on)}' stroke='{INK}' stroke-width='4'/>")
    # brillo dorado de la revelación (detrás del personaje)
    s.append(f"<circle cx='600' cy='1200' r='{lerp(150, 720, warm):.0f}' fill='url(#oro)'/>")
    # caballero detrás del escritorio
    s.append(caballero(t, idea, feliz))
    # escritorio
    s.append(f"<path d='M-20 1430 L1100 1430 L1100 1510 L-20 1510 Z' fill='#b06a34' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-20' y='1510' width='1120' height='430' fill='#8a4f24' stroke='{INK}' stroke-width='{LW}'/>")
    for dx in (60, 580):
        s.append(f"<rect x='{dx}' y='1560' width='440' height='150' rx='12' fill='#9c5a2a' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{dx+220}' cy='1635' r='16' fill='#ffd35a' stroke='{INK}' stroke-width='5'/>")
        s.append(f"<rect x='{dx}' y='1745' width='440' height='150' rx='12' fill='#9c5a2a' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{dx+220}' cy='1820' r='16' fill='#ffd35a' stroke='{INK}' stroke-width='5'/>")
    # vela con llama que tiembla
    fl = 1 + 0.12 * math.sin(t * 19) + 0.06 * math.sin(t * 7)
    s.append(f"<circle cx='120' cy='1290' r='170' fill='url(#vela)'/>")
    s.append(f"<ellipse cx='120' cy='1440' rx='62' ry='16' fill='#d9a441' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='94' y='1320' width='52' height='118' rx='6' fill='#fff4dc' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M120 1322 L120 1306' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<g transform='translate(120,1304) scale({1/fl:.3f},{fl:.3f})'><path d='M0 0 Q-20 -24 0 -62 Q20 -24 0 0 Z' fill='#ffcf3f' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M0 -6 Q-8 -20 0 -38 Q8 -20 0 -6 Z' fill='#fff3b0'/></g>")
    # tintero
    s.append(f"<path d='M196 1438 L206 1392 L262 1392 L272 1438 Z' fill='#2a3550' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<rect x='214' y='1376' width='40' height='18' rx='4' fill='#c9a050' stroke='{INK}' stroke-width='5'/>")
    # papel con garabatos que se van escribiendo
    s.append(f"<path d='M470 1446 L650 1438 L660 1476 L462 1484 Z' fill='#fffdf4' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    lines = int(clamp(t / 5.0) * 4 * 3) % 4 + 1 if t < 5 else 4
    for k in range(lines):
        s.append(f"<path d='M482 {1452+k*7} q10 -4 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0' fill='none' stroke='#2a3550' stroke-width='2.5'/>")
    # pila de sobres (crece; se balancea al ser alta)
    n_pila = sum(1 for e in PILA if t >= e["t"])
    alto = n_pila * GROSOR
    sway = clamp((alto - 200) / 250) * 2.2 * math.sin(t * 3.2)
    pile = [f"<g transform='rotate({sway:.2f} {PILA_X} {BASE_Y})'>"]
    for i, e in enumerate(PILA):
        if t >= e["t"]:
            yy = BASE_Y - GROSOR * (i + 0.5)
            squash = 1 + 0.25 * (1 - seg(t, e["t"], e["t"] + 0.15)) if e["t"] > 0 else 1
            pile.append(sobre(PILA_X + e["dx"], yy, 250 * squash, GROSOR - 2, e["col"], e["rot"], e["sello"]))
    pile.append("</g>")
    s.append("".join(pile))
    # sobres en vuelo (llegan desde la derecha)
    for i, e in enumerate(PILA):
        if e["t"] > 0 and e["t"] - 0.55 <= t < e["t"]:
            k = (t - (e["t"] - 0.55)) / 0.55
            ex_ = PILA_X + e["dx"]; ey_ = BASE_Y - GROSOR * (i + 0.5)
            x = lerp(1200, ex_, k); y = lerp(e["y0"], ey_, k) - 170 * math.sin(math.pi * k)
            s.append(sobre(x, y, 200, 120, e["col"], lerp(-160, e["rot"], k), e["sello"]))
    # brazo y tarjeta
    arm, hx, hy = brazo(t, idea)
    card_in = seg(t, 5.1, 5.6)
    if card_in > 0:
        sc = 0.9 * card_in + 0.08 * math.sin(t * 6) * seg(t, 5.6, 6.0) * (1 - rev)
        s.append(postal(hx + 30, hy - 80, sc * (1 + 0.15 * rev), -8 + 4 * math.sin(t * 2.5)))
    s.append(arm)
    # estallido de postales
    if t >= 7.1:
        cx, cy = hx + 30, hy - 80
        for b in BURST:
            k = ease(clamp((t - 7.18 - b["d"]) / 0.6))
            if k <= 0: continue
            x = cx + math.cos(b["a"]) * b["r"] * k + 10 * math.sin(t * 2 + b["ph"]) * k
            y = cy + math.sin(b["a"]) * b["r"] * 0.5 * k + 18 * (t - 8.0) * (t > 8.0) + 6 * math.sin(t * 2.4 + b["ph"])
            s.append(postal(x, y, b["s"] * (0.3 + 0.7 * k), b["spin"] * k + 8 * math.sin(t * 3 + b["ph"]), b["col"]))
        for sx_, sy_, sr, ph in SPARK:
            a = warm * (0.5 + 0.5 * math.sin(t * 7 + ph))
            px, py = cx + sx_ * 480, cy + sy_ * 260
            s.append(f"<path d='M{px:.0f} {py-sr:.0f} L{px+sr*0.3:.0f} {py-sr*0.3:.0f} L{px+sr:.0f} {py:.0f} L{px+sr*0.3:.0f} {py+sr*0.3:.0f} "
                     f"L{px:.0f} {py+sr:.0f} L{px-sr*0.3:.0f} {py+sr*0.3:.0f} L{px-sr:.0f} {py:.0f} L{px-sr*0.3:.0f} {py-sr*0.3:.0f} Z' fill='#fff3a0' opacity='{a:.2f}'/>")
    s.append("</g></svg>")
    return "".join(s)
