"""2027-01-01-c3 · Cuerpo humano: en reposo, el cuerpo humano desprende unos 100 W de calor, tanto como una
bombilla de 100 W (Physics Van, Univ. de Illinois; The Conversation / Inverse; UBC C21 «Thermal radiation»).
Una niña original entra saludando en un salón de noche de invierno; a su lado, en una mesita, una bombilla
antigua brilla y suelta ondas de calor. La bombilla se apaga, el salón se queda a oscuras y la niña tirita
mirándola. En la REVELACION la escena pasa a vista de cámara térmica: todo se vuelve azul frío y la niña
brilla amarilla y naranja con un gran halo de calor, como la bombilla; la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.45   # cambio a cámara térmica: golpe musical
MUSICA = 2

FEET = 1770
S = 1.08
BULB = (815, 1130)   # centro del cristal de la bombilla

rng = np.random.default_rng(100)
FLAKES = [(rng.uniform(640, 1000), rng.uniform(600, 1020), rng.uniform(4, 8), rng.uniform(40, 90), rng.uniform(0, 6.28)) for _ in range(34)]
MOTES = [(rng.uniform(40, 1040), rng.uniform(1000, 1850), rng.uniform(3, 6), rng.uniform(15, 40), rng.uniform(0, 6.28)) for _ in range(30)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(200, 430), rng.uniform(7, 15), rng.uniform(0.6, 1.4)) for _ in range(24)]


def on_k(t):
    """1 = bombilla encendida. Parpadea y se apaga hacia 5,2 s."""
    if t < 5.05:
        return 1.0
    if t < 5.35:
        return 1.0 if int((t - 5.05) * 20) % 2 == 0 else 0.25
    return 0.0


def dark_k(t):
    return seg(t, 5.2, 5.9)


def th_k(t):
    """Vista térmica (cámara de calor)."""
    return seg(t, REVELACION - 0.15, REVELACION + 0.45)


def C(base, dark, th, t):
    return mix(mix(base, dark, dark_k(t)), th, th_k(t))


def girl_x(t):
    return lerp(130, 360, seg(t, 0, 2.0))


def shiver(t):
    return seg(t, 5.5, 6.0) * (1 - th_k(t))


def girl(t):
    th = th_k(t); dk = dark_k(t) * 0.45
    def K(base, thermal):
        return mix(mix(base, "#1a1d3a", dk), thermal, th)
    skin = K("#f3c29b", "#fff4a8"); skin2 = K("#e9a985", "#ffe066")
    hair = K("#3b2216", "#ff8c1a"); sweat = K("#2fb37a", "#ff7a1a"); stripe = K("#ffe38a", "#ffc53a")
    pants = K("#3d5ab8", "#e8265e"); shoe = K("#e8494f", "#a0208c"); cheek = K("#ff8f8f", "#ffb347")
    walking = t < 2.05
    bob = (7 * abs(math.sin(t * 7.5)) if walking else 2.5 * math.sin(t * 2.2))
    jx = 5 * math.sin(t * 61) * shiver(t)
    x = girl_x(t) + jx
    g = [f"<g transform='translate({x:.1f},{FEET - bob:.1f}) scale({S})'>"]
    # sombra
    g.append(f"<ellipse cx='0' cy='{bob + 8:.1f}' rx='150' ry='22' fill='#000' opacity='{0.22 * (1 - th):.2f}'/>")
    # piernas (paso al andar)
    step = 18 * math.sin(t * 7.5) if walking else 0
    for sx, ph in ((-34, 1), (34, -1)):
        lx = sx + step * ph
        g.append(f"<rect x='{lx - 26:.1f}' y='-215' width='52' height='200' rx='22' fill='{pants}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<ellipse cx='{lx + 8 * (1 if sx > 0 else -1):.1f}' cy='-14' rx='46' ry='24' fill='{shoe}' stroke='{INK}' stroke-width='{LW}'/>")
    # brazos (debajo del jersey solo el de la espalda no hace falta)
    wave = seg(t, 0.2, 0.5) * (1 - seg(t, 2.0, 2.5))
    hug = seg(t, 5.45, 5.9) * (1 - seg(t, REVELACION - 0.1, REVELACION + 0.3))
    cheer = seg(t, REVELACION + 0.05, REVELACION + 0.5)
    la = lerp(lerp(14, -58, hug), 150, cheer) + 3 * math.sin(t * 2)
    ra = lerp(lerp(-14, -150 + 22 * math.sin(t * 11), wave), 58, hug)
    ra = lerp(ra, -150, cheer)
    # jersey
    g.append(f"<path d='M-100 -200 L-96 -400 Q-92 -452 -40 -458 L40 -458 Q92 -452 96 -400 L100 -200 Q0 -180 -100 -200 Z' "
             f"fill='{sweat}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for yy in (-360, -300, -240):
        g.append(f"<path d='M-97 {yy} Q0 {yy + 14} 97 {yy}' fill='none' stroke='{stripe}' stroke-width='16'/>")
    g.append(f"<path d='M-100 -200 Q0 -180 100 -200' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    # cuello vuelto
    g.append(f"<path d='M-46 -458 Q0 -430 46 -458 L40 -478 Q0 -462 -40 -478 Z' fill='{stripe}' stroke='{INK}' stroke-width='6'/>")
    for sx, ang in ((-86, la), (86, ra)):
        g.append(f"<g transform='translate({sx},-420) rotate({ang:.1f})'>"
                 f"<rect x='-26' y='-10' width='52' height='190' rx='24' fill='{sweat}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M-24 150 L24 150' stroke='{stripe}' stroke-width='14'/>"
                 f"<circle cx='0' cy='196' r='30' fill='{skin}' stroke='{INK}' stroke-width='{LW}'/></g>")
    # cabeza
    hy = -590
    tilt = lerp(0, 8, seg(t, 4.4, 5.0)) * (1 - seg(t, 6.0, 6.6)) + 3 * math.sin(t * 1.8)
    g.append(f"<g transform='translate(0,{hy}) rotate({tilt:.1f})'>")
    # moños del pelo
    for bx in (-98, 98):
        g.append(f"<circle cx='{bx}' cy='-92' r='50' fill='{hair}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<path d='M{bx - 24} -100 Q{bx} -126 {bx + 24} -100' fill='none' stroke='{mix(hair, '#ffffff', 0.25)}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='-118' cy='10' rx='26' ry='32' fill='{skin2}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='118' cy='10' rx='26' ry='32' fill='{skin2}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='0' cy='0' rx='122' ry='118' fill='{skin}' stroke='{INK}' stroke-width='{LW}'/>")
    # flequillo
    g.append(f"<path d='M-122 -6 Q-128 -118 -10 -124 Q110 -128 124 -10 Q96 -70 40 -64 Q20 -40 -6 -66 Q-40 -44 -70 -70 Q-100 -50 -122 -6 Z' "
             f"fill='{hair}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # ojos
    blink = 0.12 if ((t + 1.3) % 2.9) < 0.12 or abs(t - 6.3) < 0.07 else 1.0
    look = lerp(0, 12, seg(t, 4.3, 4.9)) * (1 - th)
    big = 1 + 0.18 * th
    for ex in (-44, 44):
        g.append(f"<g transform='translate({ex},6) scale({big:.3f})'><ellipse rx='28' ry='{34 * blink:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{look:.1f}' cy='3' r='15' fill='{INK}'/><circle cx='{look - 5:.1f}' cy='-4' r='6' fill='#fff'/>")
        g.append("</g>")
    g.append(f"<ellipse cx='-78' cy='52' rx='20' ry='12' fill='{cheek}' opacity='0.8'/><ellipse cx='78' cy='52' rx='20' ry='12' fill='{cheek}' opacity='0.8'/>")
    # boca: sonrisa, temblorosa con frío, gran sonrisa abierta al final
    sv = shiver(t)
    if th > 0.5:
        g.append(f"<path d='M-36 50 Q0 104 36 50 Z' fill='#8a2a2a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M-20 74 Q0 90 20 74' fill='none' stroke='#ff7b7b' stroke-width='8' stroke-linecap='round'/>")
    elif sv > 0.3:
        w = 4 * math.sin(t * 40)
        g.append(f"<path d='M-26 64 Q-13 {56 + w:.1f} 0 64 Q13 {72 - w:.1f} 26 64' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-28 56 Q0 82 28 56' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append("</g>")
    g.append("</g>")
    return "".join(g)


def room(t):
    th = th_k(t); onv = on_k(t)
    s = []
    wall = C("#f1c98f", "#2b3160", "#25227e", t); wall2 = C("#e9bb7c", "#262b55", "#2d2b94", t)
    s.append(f"<rect width='{W}' height='1520' fill='{wall}'/>")
    for x in range(0, W + 120, 120):
        s.append(f"<rect x='{x}' y='0' width='48' height='1520' fill='{wall2}'/>")
    # ventana con luna y nieve
    fr = C("#ffffff", "#8e96c6", "#4447c8", t); sky_top = C("#1c2a6e", "#141c4c", "#100c44", t); sky_bot = C("#3c4f9e", "#22306a", "#1a1860", t)
    s.append(f"<rect x='630' y='590' width='380' height='440' rx='14' fill='url(#sky)' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<g clip-path='url(#win)'>")
    s.append(f"<circle cx='920' cy='680' r='44' fill='{C('#fff6cf', '#e8e4c0', '#3d48c8', t)}'/>")
    s.append(f"<circle cx='938' cy='668' r='40' fill='{sky_top}' opacity='0.9'/>")
    for fx, fy, fr_, sp, ph in FLAKES:
        yy = 590 + (fy - 590 + t * sp) % 440
        s.append(f"<circle cx='{fx + 10 * math.sin(t * 1.5 + ph):.0f}' cy='{yy:.0f}' r='{fr_:.1f}' fill='{C('#ffffff', '#dfe4ff', '#5a63e0', t)}' opacity='0.9'/>")
    # tejados nevados a lo lejos
    s.append(f"<path d='M630 985 L700 940 L770 985 L830 950 L900 985 L960 955 L1010 985 L1010 1030 L630 1030 Z' fill='{C('#e9eefb', '#9aa3cf', '#3436b0', t)}' stroke='{INK}' stroke-width='5'/>")
    s.append("</g>")
    s.append(f"<rect x='630' y='590' width='380' height='440' rx='14' fill='none' stroke='{fr}' stroke-width='22'/>")
    s.append(f"<rect x='630' y='590' width='380' height='440' rx='14' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<line x1='820' y1='598' x2='820' y2='1022' stroke='{fr}' stroke-width='16'/><line x1='638' y1='810' x2='1002' y2='810' stroke='{fr}' stroke-width='16'/>")
    s.append(f"<rect x='610' y='1024' width='420' height='30' rx='10' fill='{fr}' stroke='{INK}' stroke-width='7'/>")
    # cuadro con una montaña (sin texto) a la izquierda
    s.append(f"<rect x='110' y='760' width='220' height='170' rx='10' fill='{C('#a8672e', '#3a2c3a', '#3a3cb8', t)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='130' y='780' width='180' height='130' fill='{C('#bfe6ff', '#4a5a8a', '#2a2a9a', t)}' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<path d='M130 910 L190 830 L225 870 L255 820 L310 910 Z' fill='{C('#5fae5a', '#34504a', '#3340b8', t)}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # zócalo y suelo de madera
    s.append(f"<rect x='0' y='1490' width='{W}' height='40' fill='{C('#fff3df', '#5c628e', '#3a3fb4', t)}' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='0' y='1530' width='{W}' height='{H - 1530}' fill='{C('#c27f45', '#3e3450', '#1e3596', t)}'/>")
    for i, y in enumerate(range(1530, H, 78)):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='{C('#a4652f', '#30283f', '#182c84', t)}' stroke-width='6'/>")
        for x in range((i % 2) * 180 + 90, W, 360):
            s.append(f"<line x1='{x}' y1='{y}' x2='{x}' y2='{y + 78}' stroke='{C('#a4652f', '#30283f', '#182c84', t)}' stroke-width='5'/>")
    # alfombra
    s.append(f"<ellipse cx='380' cy='1790' rx='330' ry='90' fill='{C('#d9475a', '#4a2a48', '#3032b0', t)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<ellipse cx='380' cy='1790' rx='250' ry='60' fill='none' stroke='{C('#ffd36b', '#6a5460', '#4a4ed0', t)}' stroke-width='12' stroke-dasharray='30 18'/>")
    # mesita
    tab = C("#8a5a34", "#2e2636", "#2a62c8", t); tab2 = C("#6e4325", "#231d2b", "#2452b4", t)
    for lx in (700, 930):
        s.append(f"<rect x='{lx - 14}' y='1410' width='28' height='330' rx='10' fill='{tab2}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='660' y='1380' width='310' height='42' rx='14' fill='{tab}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='690' y='1560' width='250' height='26' rx='8' fill='{tab2}' stroke='{INK}' stroke-width='7'/>")
    return "".join(s)


def lamp(t):
    th = th_k(t); onv = on_k(t)
    bx, by = BULB
    s = []
    # halo de luz y calor
    if onv > 0:
        r = 330 + 18 * math.sin(t * 5)
        s.append(f"<circle cx='{bx}' cy='{by}' r='{r:.0f}' fill='url(#glow)' opacity='{onv:.2f}'/>")
        # ondas de calor que suben
        for i in range(3):
            ph = (t * 0.7 + i / 3) % 1
            yy = by - 110 - ph * 260; a = math.sin(math.pi * ph) * onv
            xx = bx - 60 + i * 60
            d = f"M{xx} {yy + 90:.0f} q 22 -22 0 -45 q -22 -22 0 -45"
            s.append(f"<path d='{d}' fill='none' stroke='#ff9a3c' stroke-width='10' stroke-linecap='round' opacity='{0.85 * a:.2f}'/>")
    # pie de la lámpara
    metal = C("#c9a24a", "#4e4a5c", "#2f5fd0", t)
    s.append(f"<ellipse cx='{bx}' cy='1372' rx='90' ry='22' fill='{metal}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='{bx - 14}' y='1232' width='28' height='140' rx='8' fill='{metal}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='{bx - 40}' y='1198' width='80' height='44' rx='10' fill='{C('#6d6f78', '#34343e', '#2848b8', t)}' stroke='{INK}' stroke-width='{LW}'/>")
    for yy in (1208, 1220, 1232):
        s.append(f"<line x1='{bx - 36}' y1='{yy}' x2='{bx + 36}' y2='{yy}' stroke='{INK}' stroke-width='4'/>")
    # interruptor de cadenita
    pull = 10 * seg(t, 5.0, 5.12) * (1 - seg(t, 5.12, 5.4))
    s.append(f"<line x1='{bx + 30}' y1='1235' x2='{bx + 30}' y2='{1300 + pull:.0f}' stroke='{INK}' stroke-width='4' stroke-dasharray='6 4'/>")
    s.append(f"<circle cx='{bx + 30}' cy='{1306 + pull:.0f}' r='9' fill='{metal}' stroke='{INK}' stroke-width='4'/>")
    # cristal (forma de pera)
    glass = mix(mix("#e6ebf2", "#fff6c2", onv), "#3e55d8", th)
    d = (f"M{bx - 30} 1200 C{bx - 34} 1180 {bx - 86} 1170 {bx - 86} {by - 6} C{bx - 86} {by - 70} {bx - 46} {by - 96} {bx} {by - 96} "
         f"C{bx + 46} {by - 96} {bx + 86} {by - 70} {bx + 86} {by - 6} C{bx + 86} 1170 {bx + 34} 1180 {bx + 30} 1200 Z")
    s.append(f"<path d='{d}' fill='{glass}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # filamento
    fil = mix(mix("#8a8f9a", "#ff8a1a", onv), "#5a70e8", th)
    s.append(f"<path d='M{bx - 14} 1196 L{bx - 14} {by + 10} M{bx + 14} 1196 L{bx + 14} {by + 10}' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<path d='M{bx - 14} {by + 10} q 7 -26 14 0 q 7 26 14 0' fill='none' stroke='{fil}' stroke-width='8' stroke-linecap='round'/>")
    s.append(f"<path d='M{bx - 52} {by - 30} Q{bx - 50} {by - 66} {bx - 20} {by - 76}' fill='none' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='0.8'/>")
    return "".join(s)


def thermal_fx(t):
    th = th_k(t)
    if th <= 0:
        return ""
    cx, cy = girl_x(t), FEET - 380
    s = [f"<ellipse cx='{cx:.0f}' cy='{cy:.0f}' rx='{lerp(120, 360, th):.0f}' ry='{lerp(200, 520, th):.0f}' fill='url(#heat)' opacity='{th:.2f}'/>"]
    # ondas de calor saliendo de la niña
    for i in range(4):
        ph = (t * 0.8 + i / 4) % 1
        yy = FEET - 760 - ph * 240; a = math.sin(math.pi * ph) * th
        xx = cx - 90 + i * 60
        s.append(f"<path d='M{xx:.0f} {yy + 90:.0f} q 24 -22 0 -45 q -24 -22 0 -45' fill='none' stroke='#ffb13c' stroke-width='12' stroke-linecap='round' opacity='{0.9 * a:.2f}'/>")
    # chispas de calor
    for ang, rr, sz, sp in SPARK:
        a2 = ang + t * 0.8 * sp
        r2 = rr * (0.7 + 0.3 * th)
        x = cx + math.cos(a2) * r2; y = cy + math.sin(a2) * r2 * 1.3
        tw = 0.5 + 0.5 * math.sin(t * 6 + ang * 3)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{sz * tw:.1f}' fill='#fff2a0' opacity='{th * 0.9:.2f}'/>")
    return "".join(s)


def frame(t):
    th = th_k(t); onv = on_k(t)
    sky_top = C("#1c2a6e", "#141c4c", "#100c44", t); sky_bot = C("#3c4f9e", "#22306a", "#1a1860", t)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{sky_top}'/><stop offset='1' stop-color='{sky_bot}'/></linearGradient>"
            "<clipPath id='win'><rect x='630' y='590' width='380' height='440' rx='14'/></clipPath>"
            "<radialGradient id='glow'><stop offset='0' stop-color='#fff8d0' stop-opacity='0.95'/><stop offset='0.3' stop-color='#ffd36b' stop-opacity='0.55'/>"
            "<stop offset='1' stop-color='#ff9a3c' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='heat'><stop offset='0' stop-color='#fff6b0' stop-opacity='0.95'/><stop offset='0.35' stop-color='#ffb21f' stop-opacity='0.85'/>"
            "<stop offset='0.65' stop-color='#ff3d3d' stop-opacity='0.6'/><stop offset='0.85' stop-color='#b01fa0' stop-opacity='0.35'/><stop offset='1' stop-color='#5020a0' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='vig'><stop offset='0.55' stop-color='#000' stop-opacity='0'/><stop offset='1' stop-color='#000' stop-opacity='0.45'/></radialGradient>")
    body = [room(t), lamp(t)]
    # motas de polvo en la luz cálida
    for mx, my, mr, sp, ph in MOTES:
        yy = 1000 + (my - 1000 - t * sp) % 850
        a = 0.5 * (1 - dark_k(t)) * (1 - th)
        if a > 0.02:
            body.append(f"<circle cx='{mx + 14 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{mr:.1f}' fill='#fff3c0' opacity='{a:.2f}'/>")
    body.append(thermal_fx(t))
    body.append(girl(t))
    # tiritones: líneas de frío junto a la niña
    sv = shiver(t)
    if sv > 0.05:
        gx = girl_x(t)
        for sx in (-1, 1):
            for j in range(2):
                off = 4 * math.sin(t * 30 + j)
                x0 = gx + sx * (170 + j * 26) + off
                body.append(f"<path d='M{x0:.0f} {1250 + j * 40} q {sx * 12} 14 0 28 q {-sx * 12} 14 0 28' fill='none' stroke='#cfe6ff' stroke-width='7' stroke-linecap='round' opacity='{sv * 0.9:.2f}'/>")
    content = "".join(body)
    z = 1 + 0.16 * seg(t, REVELACION - 0.15, 10)
    fx, fy = girl_x(t), 1400
    out = [f"<g transform='translate({fx:.1f},{fy:.1f}) scale({z:.4f}) translate({-fx:.1f},{-fy:.1f})'>{content}</g>"]
    out.append(f"<rect width='{W}' height='{H}' fill='url(#vig)'/>")
    # destello al pasar a la vista térmica
    fl = math.exp(-((t - REVELACION) / 0.12) ** 2) * 0.55
    if fl > 0.01:
        out.append(f"<rect width='{W}' height='{H}' fill='#fff4c8' opacity='{fl:.2f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(out)}</svg>")
