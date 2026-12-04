"""Las famosas «cabezas» de la isla de Pascua (los moáis de las laderas del volcán Rano Raraku) tienen
cuerpo: unas 150 estatuas están enterradas hasta los hombros por la tierra que bajó de la ladera, y
las excavaciones muestran torso, brazos y manos bajo el suelo.

Ladera verde junto al mar (cielo y mar tranquilos arriba). Una gran cabeza de piedra original, con
cejas pesadas, nariz larga, orejas alargadas y ojos que parpadean, asoma de la hierba. Una gaviota
entra volando y se posa en su cabeza; a lo lejos, otras cabezas pequeñas. El suelo tiembla y se
agrieta, la gaviota se asusta… y en la REVELACION la tierra se cae como un telón: corte del terreno
con capas, y el cuerpo entero del moái (brazos, manos largas sobre la barriga, cinturón) con halo
dorado, destellos, cielo de atardecer y zoom de cámara.
(Easter Island Statue Project / UCSB Geography «Easter Island Heads Have Great Bodies»; Snopes
«Do Easter Island Heads Have Bodies?».)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.2    # la tierra cae y aparece el cuerpo: golpe musical
MUSICA = 8

GROUND = 1398        # nivel del suelo junto al cuello
STONE, STONE_D, STONE_L = "#9a8f80", "#74695c", "#bdb2a2"

rng = np.random.default_rng(23)
SPARK = [(rng.uniform(0, 6.283), rng.uniform(300, 470), rng.uniform(10, 20), rng.uniform(0, 0.6)) for _ in range(16)]
CHUNKS = [(rng.uniform(150, 930), rng.uniform(1420, 1880), rng.uniform(-260, 260), rng.uniform(14, 34), rng.uniform(0, 360)) for _ in range(26)]
PEBBLES = [(rng.uniform(80, 1000), rng.uniform(0, 6.28)) for _ in range(12)]
TUFTS = [(x, rng.uniform(0.8, 1.3)) for x in range(-20, 1120, 70)]
STRATA_STONES = [(rng.uniform(30, 1050), rng.uniform(1470, 1900), rng.uniform(10, 26)) for _ in range(22)]


def ground_y(x):
    """Línea del suelo de la ladera (desciende suavemente hacia la derecha)."""
    return GROUND - 38 * math.cos(math.pi * clamp(x / 540, 0, 1) / 2) + 46 * (clamp((x - 540) / 540) ** 1.6)


def ground_path(y0=0):
    pts = " ".join(f"L{x} {ground_y(x) + y0:.1f}" for x in range(0, 1081, 40))
    return f"M0 {ground_y(0) + y0:.1f} {pts} L1080 1960 L0 1960 Z"


def gull(x, y, s, flap, look=1, blink=1.0, standing=False):
    """Gaviota original: cuerpo blanco, alas grises, pico amarillo con punto rojo, patas naranjas."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * look:.3f},{s:.3f})'>"]
    if standing:
        g.append(f"<path d='M-8 30 L-12 56 M10 30 L12 56' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>"
                 f"<path d='M-8 30 L-12 56 M10 30 L12 56' stroke='#ff9a3c' stroke-width='5' stroke-linecap='round'/>")
    # ala trasera
    wing = -50 * flap
    g.append(f"<path d='M-10 0 Q-40 {wing - 10:.1f} -80 {wing + 6:.1f} Q-40 {wing / 2 + 18:.1f} 6 12 Z' fill='#aeb7c2' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cola y cuerpo
    g.append(f"<path d='M-46 8 L-74 -2 L-70 20 Z' fill='#5d6670' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='10' rx='52' ry='28' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
    # cabeza
    g.append(f"<circle cx='40' cy='-16' r='24' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M60 -18 L94 -12 L60 -4 Z' fill='#ffd23f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append("<circle cx='84' cy='-11' r='4' fill='#ff4d4d'/>")
    g.append(f"<g transform='translate(46,-22) scale(1,{blink:.2f})'><circle r='7' fill='{INK}'/><circle cx='-2' cy='-3' r='2.5' fill='#fff'/></g>")
    # ala delantera
    g.append(f"<path d='M-14 6 Q-30 {wing - 2:.1f} -62 {wing + 14:.1f} Q-26 {wing / 2 + 26:.1f} 14 18 Z' fill='#c9d1da' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def moai_body(gold):
    """Cuerpo del moái (bajo tierra hasta la revelación): torso, brazos, manos largas, cinturón."""
    st = mix(STONE, "#c9b48c", gold * 0.5); sd = mix(STONE_D, "#9c8460", gold * 0.5); sl = mix(STONE_L, "#f0dcae", gold * 0.6)
    g = []
    # torso
    g.append(f"<path d='M372 1392 Q338 1400 334 1450 L326 1868 L754 1868 L746 1450 Q742 1400 708 1392 Z' fill='{st}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # pectorales / clavículas suaves
    g.append(f"<path d='M430 1470 Q470 1500 520 1480 M560 1480 Q610 1500 650 1470' fill='none' stroke='{sd}' stroke-width='8' stroke-linecap='round'/>")
    # ombligo
    g.append(f"<circle cx='540' cy='1640' r='9' fill='{sd}' stroke='{INK}' stroke-width='4'/>")
    # brazos: bajan por los lados y doblan hacia el centro
    for sgn in (-1, 1):
        x0 = 540 + sgn * 178
        arm = f"M{x0} 1440 L{540 + sgn * 186} 1660 Q{540 + sgn * 186} 1712 {540 + sgn * 140} 1716 L{540 + sgn * 70} 1716"
        g.append(f"<path d='{arm}' fill='none' stroke='{INK}' stroke-width='58' stroke-linecap='round' stroke-linejoin='round'/>")
        g.append(f"<path d='{arm}' fill='none' stroke='{sl}' stroke-width='40' stroke-linecap='round' stroke-linejoin='round'/>")
        # dedos largos hacia el centro
        for i, dy in enumerate((-14, -2, 10, 22)):
            g.append(f"<path d='M{540 + sgn * 78} {1706 + dy} L{540 + sgn * (18 + 6 * i)} {1706 + dy}' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>")
            g.append(f"<path d='M{540 + sgn * 78} {1706 + dy} L{540 + sgn * (18 + 6 * i)} {1706 + dy}' stroke='{sl}' stroke-width='6' stroke-linecap='round'/>")
    # cinturón
    g.append(f"<path d='M330 1780 Q540 1812 750 1780 L752 1812 Q540 1846 328 1812 Z' fill='{sd}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M500 1800 Q540 1760 580 1800 Q540 1840 500 1800 Z' fill='{st}' stroke='{INK}' stroke-width='6'/>")
    # textura de piedra
    for (cx, cy, r) in ((400, 1560, 10), (680, 1590, 8), (450, 1840, 7), (640, 1850, 9), (610, 1520, 6)):
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{sd}' opacity='0.7'/>")
    return "".join(g)


def moai_head(t, gold, look_down, blink):
    st = mix(STONE, "#c9b48c", gold * 0.5); sd = mix(STONE_D, "#9c8460", gold * 0.5); sl = mix(STONE_L, "#f0dcae", gold * 0.6)
    g = []
    # cuello
    g.append(f"<path d='M418 1330 L412 1410 L668 1410 L662 1330 Z' fill='{sd}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # orejas alargadas
    for sgn in (-1, 1):
        ex = 540 + sgn * 150
        g.append(f"<path d='M{ex} 1078 Q{ex + sgn * 42} 1082 {ex + sgn * 40} 1130 L{ex + sgn * 34} 1290 Q{ex + sgn * 30} 1312 {ex + sgn * 6} 1306 Z' fill='{st}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        g.append(f"<path d='M{ex + sgn * 14} 1110 L{ex + sgn * 16} 1270' stroke='{sd}' stroke-width='9' stroke-linecap='round'/>")
    # cabeza alargada
    g.append(f"<path d='M392 1066 Q392 1012 446 1008 L634 1008 Q688 1012 688 1066 L690 1300 Q690 1352 642 1356 L438 1356 Q390 1352 390 1300 Z' fill='{st}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # luz lateral
    g.append(f"<path d='M418 1060 L414 1300' stroke='{sl}' stroke-width='16' stroke-linecap='round' opacity='0.8'/>")
    # cuencas de los ojos bajo la ceja
    for ex in (478, 602):
        g.append(f"<ellipse cx='{ex}' cy='1142' rx='50' ry='30' fill='#4b4138' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<g transform='translate({ex},1142) scale(1,{blink:.2f})'>"
                 f"<ellipse rx='36' ry='20' fill='#ffffff'/>"
                 f"<circle cx='{4 * (1 - look_down):.1f}' cy='{lerp(0, 7, look_down):.1f}' r='13' fill='{INK}'/>"
                 f"<circle cx='{-1 + 4 * (1 - look_down):.1f}' cy='{lerp(-5, 2, look_down):.1f}' r='4.5' fill='#fff'/></g>")
    # ceja pesada (encima de los ojos)
    g.append(f"<path d='M406 1110 Q470 1086 540 1100 Q610 1086 674 1110 L676 1124 Q610 1108 540 1120 Q470 1108 404 1124 Z' fill='{sd}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # nariz larga y ancha
    g.append(f"<path d='M522 1116 L506 1226 Q486 1252 512 1262 Q540 1270 568 1262 Q594 1252 574 1226 L558 1116 Z' fill='{sl}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M512 1246 Q522 1236 530 1250 M550 1250 Q558 1236 568 1246' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # boca de labios finos (sonríe un poco tras la revelación)
    smile = lerp(0, 10, gold)
    g.append(f"<path d='M478 1294 Q540 {1278 + smile:.1f} 602 1294' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<path d='M490 1300 Q540 {1314 + smile:.1f} 590 1300' fill='{sd}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # barbilla saliente
    g.append(f"<path d='M470 1340 Q540 1352 610 1340' fill='none' stroke='{sd}' stroke-width='8' stroke-linecap='round'/>")
    return "".join(g)


def small_moai(x, y, s, col):
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<path d='M-30 0 L-32 -70 Q-32 -92 -12 -94 L12 -94 Q32 -92 32 -70 L30 0 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-24 -60 L24 -60' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-3 -58 L-7 -28 L7 -28 L3 -58' fill='none' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-12 -16 L12 -16' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")


def frame(t):
    rev = seg(t, 7.15, 7.8)          # caída de la tierra
    gold = seg(t, 7.2, 8.0)
    sunset = seg(t, 7.0, 8.0)
    tension = seg(t, 5.0, 7.15)
    shake = (5 * tension * math.sin(t * 61) + 3 * tension * math.sin(t * 37)) if t < 7.3 else 0
    blink = 0.12 if (t % 2.9) < 0.12 or (5.5 < t < 5.62) else 1.0
    look_down = seg(t, 5.2, 5.8) * (1 - seg(t, 7.6, 8.1))

    def mix3(a, b, c, k):
        return mix(a, b, k * 2) if k < 0.5 else mix(b, c, k * 2 - 1)
    top = mix3("#5fb4ef", "#a98af0", "#ff9a6b", sunset); mid = mix3("#9fd6f7", "#f0a6d8", "#ffc98a", sunset)
    low = mix3("#d9f1ff", "#ffd0dc", "#ffe6a8", sunset)
    sea = mix("#2f8fd0", "#3a7fc0", sunset); sea_l = mix("#6cc3f0", "#ffd38a", sunset)
    hill_far = mix("#7cc36a", "#8fb860", sunset); hill = mix("#58b04a", "#6fa848", sunset); hill_d = mix("#3f8f36", "#4f8a34", sunset)

    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.5' stop-color='{mid}'/><stop offset='0.62' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff6c8' stop-opacity='{0.95 * gold:.3f}'/>"
            f"<stop offset='0.45' stop-color='#ffd23f' stop-opacity='{0.75 * gold:.3f}'/>"
            f"<stop offset='1' stop-color='#ff9a3c' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='sun'><stop offset='0' stop-color='#fffbe6'/><stop offset='0.5' stop-color='#fff1b0' stop-opacity='0.8'/>"
            f"<stop offset='1' stop-color='#fff1b0' stop-opacity='0'/></radialGradient>")

    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol
    sy = lerp(330, 760, sunset)
    s.append(f"<circle cx='860' cy='{sy:.0f}' r='190' fill='url(#sun)'/>")
    s.append(f"<circle cx='860' cy='{sy:.0f}' r='70' fill='{mix('#fff6cf', '#ffe08a', sunset)}' stroke='{mix('#ffe08a', '#ff9a3c', sunset)}' stroke-width='8'/>")
    # nubes
    for i, (cx, cy, sc, sp) in enumerate([(160, 300, 1.3, 16), (760, 560, 1.0, 22), (420, 820, 0.9, 12), (980, 180, 0.8, 18)]):
        x = (cx + t * sp + 200) % 1500 - 250
        col = mix("#ffffff", "#ffe2c4", sunset)
        s.append(f"<g transform='translate({x:.0f},{cy}) scale({sc})' opacity='0.95'>"
                 f"<path d='M0 40 Q10 0 60 8 Q80 -30 130 -8 Q170 -26 196 12 Q240 14 236 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # gaviotas lejanas
    for i in range(3):
        bx = (t * (40 + i * 12) + i * 330) % 1300 - 100
        by = 620 + i * 90 + 14 * math.sin(t * 2 + i)
        f = 10 * math.sin(t * 7 + i)
        s.append(f"<path d='M{bx - 22:.0f} {by + f:.0f} Q{bx - 10:.0f} {by - 8:.0f} {bx:.0f} {by:.0f} Q{bx + 10:.0f} {by - 8:.0f} {bx + 22:.0f} {by + f:.0f}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")

    # ---------- mundo con cámara ----------
    w = []
    # mar
    w.append(f"<rect x='-200' y='1080' width='1480' height='300' fill='{sea}' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(6):
        wx = (t * 30 + i * 230) % 1400 - 200
        wy = 1110 + (i % 3) * 26
        w.append(f"<path d='M{wx:.0f} {wy} q20 -10 40 0 q20 10 40 0' fill='none' stroke='{sea_l}' stroke-width='6' stroke-linecap='round'/>")
    # colina lejana (ladera del volcán) con cabezas pequeñas
    w.append(f"<path d='M-200 1250 Q60 1130 300 1170 Q520 1210 700 1180 Q900 1140 1280 1230 L1280 1500 L-200 1500 Z' fill='{hill_far}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    w.append(small_moai(170, 1196, 0.8, mix("#8d8274", "#a8916e", sunset)))
    w.append(small_moai(250, 1212, 0.6, mix("#8d8274", "#a8916e", sunset)))
    w.append(small_moai(880, 1206, 0.7, mix("#8d8274", "#a8916e", sunset)))

    # corte del terreno (detrás del moái): capas de tierra con hierba arriba
    soil = ground_path()
    w.append(f"<path d='{soil}' fill='#8a5a36' stroke='{INK}' stroke-width='{LW}'/>")
    w.append(f"<path d='{ground_path(130)}' fill='#7a4c2c'/>")
    w.append(f"<path d='{ground_path(300)}' fill='#6a3f24'/>")
    for x0, y0, r in STRATA_STONES:
        if y0 > ground_y(x0) + 60:
            w.append(f"<ellipse cx='{x0:.0f}' cy='{y0:.0f}' rx='{r:.0f}' ry='{r * 0.7:.0f}' fill='#a9927a' stroke='{INK}' stroke-width='5'/>")
    # hueco excavado alrededor del cuerpo
    w.append(f"<path d='M300 {GROUND - 4} Q290 1700 300 1910 L780 1910 Q790 1700 780 {GROUND + 4} Z' fill='#c48f5c' stroke='{INK}' stroke-width='7'/>")
    w.append(f"<path d='{ground_path()}' fill='none' stroke='{hill}' stroke-width='34'/>")
    # halo y rayos dorados
    if gold > 0:
        w.append(f"<circle cx='540' cy='1500' r='{lerp(200, 560, gold):.0f}' fill='url(#halo)'/>")
        for i in range(12):
            a = i * 30 + t * 14
            ra = math.radians(a)
            x1, y1 = 540 + 300 * math.cos(ra), 1500 + 300 * math.sin(ra)
            x2, y2 = 540 + 620 * math.cos(ra), 1500 + 620 * math.sin(ra)
            w.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#fff3b0' stroke-width='20' stroke-linecap='round' opacity='{0.45 * gold:.2f}'/>")
    # moái
    w.append(f"<g transform='translate({shake * 0.6:.1f},0)'>")
    w.append(moai_body(gold))
    w.append(moai_head(t, gold, look_down, blink))
    w.append("</g>")

    # tapa de hierba (la ladera) que cae en la revelación
    if rev < 1:
        dy = lerp(0, 640, rev ** 1.4)
        op = 1 - seg(t, 7.45, 7.8)
        c = [f"<g transform='translate({shake:.1f},{dy:.1f})' opacity='{op:.2f}'>"]
        c.append(f"<path d='{ground_path()}' fill='{hill}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        c.append(f"<path d='{ground_path(90)}' fill='{hill_d}' opacity='0.35'/>")
        # flores y matas
        for i, (fx, ph) in enumerate(PEBBLES):
            fy = ground_y(fx) + 120 + (i % 4) * 110
            if 330 < fx < 750 and fy < 1500:
                continue
            c.append(f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='12' fill='{['#ffd23f', '#ff7aa8', '#ffffff'][i % 3]}' stroke='{INK}' stroke-width='5'/>")
        # grietas que crecen desde el cuello
        if tension > 0.05:
            k = tension
            for sgn in (-1, 1):
                pts = [(540 + sgn * 120, GROUND + 10)]
                for j in range(1, 6):
                    pts.append((540 + sgn * (120 + 60 * j), GROUND + 10 + 90 * j * k + (22 if j % 2 else -10)))
                d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts[:1 + int(5 * k + 0.5)])
                c.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='8' stroke-linejoin='round' stroke-linecap='round'/>")
            d = "M540 " + str(GROUND + 12) + " " + " ".join(f"L{540 + (18 if j % 2 else -18)} {GROUND + 12 + 80 * j * k:.0f}" for j in range(1, 7))
            c.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>")
        c.append("</g>")
        w.append("".join(c))
    # matas de hierba en el borde del suelo (delante del cuello)
    for x0, sc in TUFTS:
        sway = 6 * math.sin(t * 2.4 + x0 * 0.02)
        y0 = ground_y(x0) + 6
        if 300 < x0 < 780 and rev > 0.3:
            continue
        w.append(f"<path d='M{x0 - 22} {y0:.0f} Q{x0 - 18 + sway:.0f} {y0 - 34 * sc:.0f} {x0 - 6 + sway:.0f} {y0 - 44 * sc:.0f} "
                 f"Q{x0 - 4:.0f} {y0 - 20:.0f} {x0 + 2 + sway:.0f} {y0 - 54 * sc:.0f} Q{x0 + 8:.0f} {y0 - 20:.0f} {x0 + 20 + sway:.0f} {y0 - 40 * sc:.0f} "
                 f"Q{x0 + 20:.0f} {y0 - 14:.0f} {x0 + 26} {y0:.0f} Z' fill='{hill}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # piedrecitas que saltan con el temblor
    if 5.0 < t < 7.3:
        for i, (px, ph) in enumerate(PEBBLES):
            hop = abs(math.sin(t * 9 + ph)) * 26 * tension
            py = ground_y(px) - 8 - hop
            w.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='11' ry='8' fill='#b8aa96' stroke='{INK}' stroke-width='4'/>")
    # terrones que salen despedidos en la revelación
    if 7.15 < t < 8.6:
        k = clamp((t - 7.15) / 1.3)
        for x0, y0, vx, r, rot in CHUNKS:
            x = x0 + vx * k
            y = y0 + 900 * k * k - 260 * k
            if y < 1980:
                w.append(f"<g transform='translate({x:.0f},{y:.0f}) rotate({rot + 300 * k:.0f})'>"
                         f"<path d='M{-r} 0 L{-r * 0.3:.0f} {-r} L{r} {-r * 0.4:.0f} L{r * 0.6:.0f} {r * 0.8:.0f} Z' fill='#8a5a36' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    # destellos alrededor del cuerpo
    if gold > 0:
        for a0, rad, sz, ph in SPARK:
            a = a0 + t * 0.7
            x = 540 + rad * math.cos(a) * 1.0; y = 1520 + rad * math.sin(a) * 1.05
            sc = sz * gold * (0.6 + 0.4 * math.sin(t * 6 + a0 * 3))
            w.append(f"<path d='M{x:.0f} {y - sc:.0f} L{x + sc * 0.3:.0f} {y - sc * 0.3:.0f} L{x + sc:.0f} {y:.0f} L{x + sc * 0.3:.0f} {y + sc * 0.3:.0f} "
                     f"L{x:.0f} {y + sc:.0f} L{x - sc * 0.3:.0f} {y + sc * 0.3:.0f} L{x - sc:.0f} {y:.0f} L{x - sc * 0.3:.0f} {y - sc * 0.3:.0f} Z' fill='#fff8d0' stroke='#ffb52e' stroke-width='3'/>")

    # gaviota protagonista secundaria: entra volando, se posa en la cabeza, se asusta y se va
    if t < 2.3:
        k = seg(t, 0, 2.3)
        gx = lerp(-80, 560, k); gy = lerp(1150, 948, k) - 40 * math.sin(math.pi * k)
        w.append(gull(gx, gy, 1.0, math.sin(t * 16), 1))
    elif t < 5.6:
        bob = 3 * math.sin(t * 5) + (-10 * abs(math.sin(t * 8)) if 3.4 < t < 3.9 else 0)
        gblink = 0.15 if (t % 2.3) < 0.1 else 1.0
        w.append(gull(560, 952 + bob, 1.0, 0.15, 1, gblink, standing=True))
    elif t < 7.25:
        hov = seg(t, 5.6, 6.0)
        w.append(gull(560 + 6 * math.sin(t * 20), lerp(952, 925, hov), 1.0, math.sin(t * 24), 1, 1.0, standing=False))
    else:
        k = seg(t, 7.25, 8.8)
        w.append(gull(lerp(560, 1240, k), lerp(925, 1130, k), 1.0, math.sin(t * 18), 1))

    # cámara: acercada al principio, se aleja en la revelación para ver el cuerpo entero
    z = lerp(1.22, 1.08, seg(t, 0, 2.4)) + 0.02 * seg(t, 2.4, 7.1)
    z = lerp(z, 1.0, seg(t, 7.15, 7.9)) + 0.04 * seg(t, 7.9, 10)
    cy = lerp(1300, 1480, seg(t, 7.15, 7.9))
    s.append(zoom(540, cy, z, "".join(w)))
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>{''.join(s)}</svg>"
