"""Titán, la luna de Saturno: gravedad de solo 1/7 de la Tierra y aire mucho más espeso.

Una astronauta original con alas caseras en los brazos llega a Titán dando saltos lentos (poca
gravedad) por una llanura de dunas naranjas junto a un lago oscuro de metano, bajo la neblina
anaranjada. Se para, mira a su alrededor y estira las alas. Luego echa a correr aleteando cada vez
más deprisa y, en la REVELACION, ¡despega! Sube planeando, la neblina se ilumina, destellos y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.3   # despega: golpe musical
MUSICA = 4

rng = np.random.default_rng(12193)
HAZE = [(rng.uniform(0, W), rng.uniform(980, 1900), rng.uniform(2.5, 6), rng.uniform(0, 6.28), rng.uniform(8, 25)) for _ in range(46)]
PEBBLES = [(rng.uniform(0, W), rng.uniform(1600, 1900), rng.uniform(12, 30)) for _ in range(11)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(150, 330), rng.uniform(8, 15), rng.uniform(0, 1)) for _ in range(20)]
DUST = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(10, 20)) for _ in range(12)]

GROUND = 1740       # y de los pies en el suelo
SKIN = "#f2b58a"


def pose(t):
    """x de los pies, altura sobre el suelo (positiva = arriba), inclinación (grados)."""
    if t < 2.3:                                   # entra a saltos lentos desde la izquierda
        k = seg(t, 0, 2.3)
        x = lerp(110, 360, k)
        lift = abs(math.sin(t * math.pi * 1.35)) * 120 * (1 - seg(t, 2.0, 2.3))
        tilt = 6
    elif t < 4.9:                                 # quieta, mira alrededor
        x = 360
        lift = 0
        tilt = 0
    elif t < REVELACION:                          # corre hacia la derecha aleteando
        k = (t - 4.9) / (REVELACION - 4.9)
        x = 360 + 230 * k ** 1.4
        lift = abs(math.sin((t - 4.9) * math.pi * 3.2)) * 22 + 40 * seg(t, 6.8, REVELACION)
        tilt = 14 * seg(t, 4.9, 5.3)
    else:                                         # ¡despega y planea!
        k = seg(t, REVELACION, 8.5)
        x = 590 - 30 * seg(t, REVELACION, 10)
        lift = 40 + 190 * k + 14 * math.sin((t - REVELACION) * 2.4) * seg(t, 8.6, 9.2)
        tilt = lerp(14, 22, k)
    return x, lift, tilt


def flap(t):
    """Ángulo de las alas (negativo = arriba)."""
    if t < 2.3:
        return 55 + 6 * math.sin(t * 6)                        # plegadas
    if t < 4.9:
        open_ = seg(t, 2.5, 3.2)
        return lerp(55, 0, open_) + 14 * math.sin((t - 3.2) * 4.2) * seg(t, 3.2, 3.5)
    if t < REVELACION:
        u = t - 4.9                                            # cada vez más rápido (1,2 -> 3,4 aleteos/s)
        ph = 2 * math.pi * (1.2 * u + 0.5 * u * u)
        return -5 + 34 * math.sin(ph)
    f = lerp(3.2, 1.1, seg(t, REVELACION, 8.6))
    return -8 + lerp(36, 18, seg(t, REVELACION, 8.6)) * math.sin(2 * math.pi * f * (t - REVELACION))


def wing(side, ang):
    """Brazo con ala casera de tela (membrana turquesa con varillas amarillas)."""
    g = [f"<g transform='scale({side},1) rotate({ang:.1f})'>"]
    edge = "M0 -14 L255 -26 Q248 40 214 78 Q190 70 172 108 Q146 98 126 140 Q98 126 72 150 Q46 118 10 120 Z"
    g.append(f"<path d='{edge}' fill='#3fc7c1' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M14 4 L240 -12 Q232 40 208 68 Q186 62 168 96 Q144 88 126 124 Q100 114 76 134 Q52 106 18 104 Z' fill='#7fe3d8' opacity='0.55'/>")
    for ex, ey in ((214, 78), (172, 108), (126, 140), (72, 150)):
        g.append(f"<line x1='6' y1='0' x2='{ex}' y2='{ey}' stroke='#ffd23f' stroke-width='9' stroke-linecap='round'/>")
        g.append(f"<line x1='6' y1='0' x2='{ex}' y2='{ey}' stroke='{INK}' stroke-width='3' stroke-linecap='round' opacity='0.5'/>")
    # manga del traje y guante
    g.append(f"<rect x='-6' y='-34' width='240' height='44' rx='22' fill='#f4f1ea' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='150' y='-34' width='22' height='44' fill='#ff8a3d' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle cx='250' cy='-12' r='30' fill='#ff8a3d' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("</g>")
    return "".join(g)


def astronaut(t):
    x, lift, tilt = pose(t)
    y = GROUND - lift
    a = flap(t)
    running = 4.9 <= t < REVELACION
    flying = t >= REVELACION
    if running:
        sw = math.sin((t - 4.9) * math.pi * 3.2) * 30
    elif flying:
        sw = 0
    elif t < 2.3:
        sw = 10 * math.sin(t * math.pi * 1.35)
    else:
        sw = 0
    blink = 0.12 if ((t + 1.2) % 2.7) < 0.13 else 1.0
    look = 10 * math.sin((t - 2.5) * 2.2) * seg(t, 2.5, 2.8) * (1 - seg(t, 4.6, 4.9)) + 8 * seg(t, 4.9, 5.2)
    joy = seg(t, REVELACION, REVELACION + 0.3)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({tilt:.1f})'>"]
    # piernas (pivotan en la cadera)
    for s, ph in ((-1, 1), (1, -1)):
        ang = sw * ph + (-18 if flying else 0) * (1 if s < 0 else 0.4)
        g.append(f"<g transform='translate({s*34},-150) rotate({ang:.1f})'>"
                 f"<rect x='-28' y='0' width='56' height='132' rx='24' fill='#f4f1ea' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<rect x='-28' y='70' width='56' height='16' fill='#ff8a3d' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M-34 122 Q-34 158 0 158 L44 158 Q56 158 52 138 L30 118 Z' fill='#5b6270' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    # mochila
    g.append(f"<rect x='-118' y='-330' width='70' height='170' rx='20' fill='#c9ced6' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-108' y='-300' width='50' height='14' rx='6' fill='#ff5a5f' stroke='{INK}' stroke-width='4'/>")
    # ala de atrás (izquierda)
    g.append(f"<g transform='translate(-58,-300)'>{wing(-1, a)}</g>")
    # cuerpo
    g.append(f"<rect x='-80' y='-340' width='160' height='210' rx='54' fill='#f4f1ea' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-40' y='-280' width='80' height='60' rx='12' fill='#dfe6ee' stroke='{INK}' stroke-width='6'/>")
    led = mix("#ffd23f", "#7dff7a", 0.5 + 0.5 * math.sin(t * 6))
    g.append(f"<circle cx='-16' cy='-250' r='10' fill='{led}' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<circle cx='16' cy='-250' r='10' fill='#ff5a5f' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<rect x='-80' y='-178' width='160' height='26' fill='#ff8a3d' stroke='{INK}' stroke-width='6'/>")
    # casco
    hy = -430
    g.append(f"<circle cx='0' cy='{hy}' r='112' fill='#f4f1ea' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='8' cy='{hy+6}' rx='84' ry='76' fill='#bfe8ff' stroke='{INK}' stroke-width='7'/>")
    # cara
    g.append(f"<ellipse cx='{8+look*0.4:.1f}' cy='{hy+14}' rx='64' ry='58' fill='{SKIN}'/>")
    g.append(f"<path d='M-52 {hy-14} Q-30 {hy-64} 20 {hy-56} Q62 {hy-50} 70 {hy-8} Q46 {hy-34} 6 {hy-30} Q-26 {hy-28} -52 {hy-14} Z' fill='#5a3524'/>")
    for ex in (-16, 34):
        g.append(f"<g transform='translate({ex+look:.1f},{hy+8}) scale(1,{blink})'>"
                 f"<ellipse rx='15' ry='19' fill='#fff' stroke='{INK}' stroke-width='4'/>"
                 f"<circle cx='3' cy='2' r='10' fill='#2a1a14'/><circle cx='-1' cy='-4' r='4' fill='#fff'/></g>")
    g.append(f"<circle cx='{-30+look:.1f}' cy='{hy+38}' r='9' fill='#ff8f8f' opacity='0.6'/>")
    g.append(f"<circle cx='{50+look:.1f}' cy='{hy+38}' r='9' fill='#ff8f8f' opacity='0.6'/>")
    mw = lerp(14, 22, joy); mh = lerp(6, 22, joy)
    mx = 10 + look
    g.append(f"<path d='M{mx-mw:.1f} {hy+44} Q{mx:.1f} {hy+44+mh*2:.1f} {mx+mw:.1f} {hy+44} Z' fill='#9b2f2f' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    # brillo del cristal
    g.append(f"<path d='M-56 {hy-30} Q-48 {hy-62} -14 {hy-68}' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.75'/>")
    # antena con luz
    g.append(f"<line x1='70' y1='{hy-84}' x2='{92+4*math.sin(t*5):.1f}' y2='{hy-150}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<circle cx='{92+4*math.sin(t*5):.1f}' cy='{hy-154}' r='13' fill='{mix('#ff5a5f', '#ffe066', 0.5+0.5*math.sin(t*7))}' stroke='{INK}' stroke-width='5'/>")
    # ala de delante (derecha)
    g.append(f"<g transform='translate(58,-300)'>{wing(1, a)}</g>")
    g.append("</g>")
    return "".join(g), x, y


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.9)
    top = mix("#c46a24", "#f0a24a", rev); mid = mix("#e99a45", "#ffc978", rev); low = mix("#f3be72", "#ffe3a8", rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<linearGradient id='lake' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#4b3a52'/><stop offset='1' stop-color='#2c2238'/></linearGradient>",
         f"<radialGradient id='glow'><stop offset='0' stop-color='#fffbe6' stop-opacity='{0.85*rev:.3f}'/><stop offset='0.45' stop-color='#ffe08a' stop-opacity='{0.45*rev:.3f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # bandas de neblina que se deslizan (arriba, tranquilas)
    for i, (by, sp, op) in enumerate(((260, 10, 0.18), (520, 16, 0.14), (780, 12, 0.16), (990, 20, 0.2))):
        dx = (t * sp) % 400
        s.append(f"<path d='M{-400+dx:.0f} {by} Q{-200+dx:.0f} {by-40} {0+dx:.0f} {by} T{400+dx:.0f} {by} T{800+dx:.0f} {by} T{1200+dx:.0f} {by} T{1600+dx:.0f} {by} L{1600+dx:.0f} {by+70} L{-400+dx:.0f} {by+70} Z' fill='#fff3d6' opacity='{op}'/>")
    pose_x, lift, _ = pose(t)
    cx, cy = pose_x + 20, GROUND - lift - 260
    z = 1 + 0.15 * seg(t, REVELACION, 9.6)
    s.append(f"<g transform='translate({cx:.1f},{cy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})'>")
    # Saturno, muy tenue tras la neblina, sobre el horizonte
    so = 0.32 + 0.12 * rev
    s.append(f"<g opacity='{so:.2f}' transform='translate(830,1150) rotate(-14)'>"
             f"<ellipse rx='210' ry='42' fill='none' stroke='#fff1cf' stroke-width='16'/>"
             f"<circle r='105' fill='#f7dca0' stroke='#fff1cf' stroke-width='6'/>"
             f"<path d='M-100 -24 Q0 -10 100 -24' stroke='#e8b870' stroke-width='12' fill='none'/>"
             f"<path d='M-96 30 Q0 44 96 30' stroke='#e8b870' stroke-width='10' fill='none'/>"
             f"<path d='M-210 0 A210 42 0 0 0 210 0' fill='none' stroke='#fff1cf' stroke-width='16'/></g>")
    # montañas de hielo lejanas
    s.append(f"<path d='M0 1300 L90 1210 L170 1260 L280 1160 L390 1250 L470 1200 L560 1270 L700 1190 L800 1250 L920 1180 L1080 1260 L1080 1400 L0 1400 Z' fill='{mix('#b8743e', '#d8975a', rev)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M280 1160 L310 1185 L290 1195 L330 1215 M700 1190 L725 1212 L705 1220 M920 1180 L948 1205 L930 1212' fill='none' stroke='#f6d6a8' stroke-width='7' stroke-linecap='round' opacity='0.8'/>")
    # lago de metano
    s.append(f"<path d='M-20 1330 Q300 1300 620 1325 Q900 1345 1100 1320 L1100 1460 Q700 1480 400 1450 Q150 1430 -20 1460 Z' fill='url(#lake)' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(6):
        rx = (120 + i * 170 + t * 30) % 1150 - 40
        ry = 1360 + (i % 3) * 28
        s.append(f"<path d='M{rx:.0f} {ry} q30 -8 60 0' fill='none' stroke='#9b86b0' stroke-width='5' stroke-linecap='round' opacity='{0.5+0.3*math.sin(t*2+i):.2f}'/>")
    s.append(f"<ellipse cx='{cx:.0f}' cy='1395' rx='{lerp(60, 160, rev):.0f}' ry='16' fill='#ffe9b0' opacity='{0.15+0.45*rev:.2f}'/>")
    # dunas
    s.append(f"<path d='M0 1500 Q240 1420 520 1480 T1080 1460 L1080 1920 L0 1920 Z' fill='{mix('#b5652c', '#cf7c3a', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 1640 Q300 1580 600 1640 T1080 1620 L1080 1920 L0 1920 Z' fill='{mix('#c97834', '#e39448', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(5):
        yy = 1700 + i * 42
        s.append(f"<path d='M{40+i*60} {yy} q120 -18 240 0 M{560+i*40} {yy+16} q110 -16 220 0' fill='none' stroke='#a85d27' stroke-width='5' stroke-linecap='round' opacity='0.6'/>")
    for px, py, pr in PEBBLES:
        s.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{pr:.0f}' ry='{pr*0.6:.0f}' fill='{mix('#8a4a22', '#a85a2a', rev)}' stroke='{INK}' stroke-width='6'/>")
    # huellas de los saltos
    for fx, ft in ((170, 0.75), (260, 1.5), (340, 2.25)):
        if t > ft:
            s.append(f"<ellipse cx='{fx}' cy='{GROUND+8}' rx='30' ry='9' fill='#8a4a22' opacity='0.5'/>")
    # sombra
    sh = clamp(1 - lift / 360, 0.25, 1)
    s.append(f"<ellipse cx='{pose_x:.0f}' cy='{GROUND+12}' rx='{150*sh:.0f}' ry='{20*sh:.0f}' fill='#000' opacity='{0.25*sh:.2f}'/>")
    # polvo al correr
    if 4.9 < t < REVELACION + 1.2:
        for dx, dl, dr in DUST:
            ph = ((t * 2.2 + dl) % 1)
            a = (1 - ph) * 0.55 * seg(t, 5.0, 5.4) * (1 - seg(t, REVELACION + 0.3, REVELACION + 1.2))
            s.append(f"<circle cx='{pose_x - 40 - ph*160 + dx*30:.0f}' cy='{GROUND - ph*60 + dx*10:.0f}' r='{dr*(0.6+ph):.1f}' fill='#e7a868' opacity='{a:.2f}'/>")
    # halo de la revelación
    if rev > 0:
        s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{lerp(250, 520, rev):.0f}' fill='url(#glow)'/>")
    body, ax, ay = astronaut(t)
    s.append(body)
    # destellos alrededor al despegar
    if t > REVELACION:
        for ang, rr, sz, ph in SPARK:
            k = ((t - REVELACION) * 0.9 + ph) % 1
            a = math.sin(k * math.pi) * rev
            px = cx + math.cos(ang) * rr * (0.7 + 0.6 * k); py = cy + math.sin(ang) * rr * (0.7 + 0.6 * k)
            if py > 1000:
                s.append(f"<path d='M{px:.0f} {py-sz*1.6:.0f} L{px+sz*0.4:.0f} {py:.0f} L{px:.0f} {py+sz*1.6:.0f} L{px-sz*0.4:.0f} {py:.0f} Z' fill='#fffbe0' stroke='{INK}' stroke-width='3' opacity='{a:.2f}'/>")
    # partículas de neblina flotando
    for hx, hy, hr, ph, sp in HAZE:
        yy = (hy - t * sp) % 940 + 980
        s.append(f"<circle cx='{hx + 18*math.sin(t*0.8 + ph):.0f}' cy='{yy:.0f}' r='{hr:.1f}' fill='#fff0cc' opacity='0.45'/>")
    s.append("</g></svg>")
    return "".join(s)
