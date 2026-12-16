"""El primer estetoscopio fue una hoja de papel enrollada (Laennec, París, 1816).

Fuentes: Lemelson-MIT «René Laennec» («In 1816, while working at the Hôpital Necker… First, Laennec rolled
sheets of paper into a cylinder and applied the resulting roll to a patient's chest»; versión final: cilindro
hueco de madera de unos 30 cm); Linda Hall Library «Scientist of the Day: Laennec» (el tubo de papel
«worked remarkably well, much better than direct auscultation»; pronto lo hizo de madera).

Composición: sala de hospital de 1816 (pared con papel a rayas, ventana, suelo de baldosas, vela).
Mitad de abajo: un médico original (levita azul, pañuelo blanco) a la izquierda y una paciente sentada
a la derecha con su corazón latiendo dibujado en el pecho. Arriba solo pared y ventana (logo y textos).
0-2,4 entra el médico con una hoja de papel; 2,4-4,4 la enrolla en un tubo; 4,5-5,8 se inclina y lo
apoya entre su oreja y el pecho; 5,8-7,2 ondas por el tubo; 7,2 REVELACION: el corazón se ilumina,
anillos de sonido, cara de sorpresa, el tubo se vuelve de madera (estetoscopio) y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.2    # el corazón «suena» fuerte: golpe musical
MUSICA = 4

rng = np.random.default_rng(1816)
MOTES = [(rng.uniform(560, 1080), rng.uniform(500, 1500), rng.uniform(3, 7), rng.uniform(10, 30), rng.uniform(0, 6.28))
         for _ in range(30)]

HIP = (300.0, 1560.0)
LEAN = 12.0
CHEST = (712.0, 1340.0)
HEART = (768.0, 1352.0)


def rot(p, c, ang):
    a = math.radians(ang)
    dx, dy = p[0] - c[0], p[1] - c[1]
    return (c[0] + dx * math.cos(a) - dy * math.sin(a), c[1] + dx * math.sin(a) + dy * math.cos(a))


EAR_F = rot((380.0, 1178.0), HIP, LEAN)
TUBE_C = ((EAR_F[0] + CHEST[0]) / 2, (EAR_F[1] + CHEST[1]) / 2)
TUBE_A = math.degrees(math.atan2(CHEST[1] - EAR_F[1], CHEST[0] - EAR_F[0]))
TUBE_L = math.hypot(CHEST[0] - EAR_F[0], CHEST[1] - EAR_F[1]) + 10


def heart_path(s):
    return (f"M0 {0.35*s:.1f} C{-0.1*s:.1f} {0.25*s:.1f} {-0.62*s:.1f} {-0.05*s:.1f} {-0.5*s:.1f} {-0.38*s:.1f} "
            f"C{-0.4*s:.1f} {-0.66*s:.1f} {-0.06*s:.1f} {-0.62*s:.1f} 0 {-0.32*s:.1f} "
            f"C{0.06*s:.1f} {-0.62*s:.1f} {0.4*s:.1f} {-0.66*s:.1f} {0.5*s:.1f} {-0.38*s:.1f} "
            f"C{0.62*s:.1f} {-0.05*s:.1f} {0.1*s:.1f} {0.25*s:.1f} 0 {0.35*s:.1f} Z")


def beat(t, rate=1.15):
    """Latido doble (lub-dub)."""
    ph = (t * rate) % 1.0
    return math.exp(-((ph - 0.05) / 0.05) ** 2) + 0.6 * math.exp(-((ph - 0.25) / 0.05) ** 2)


def background(t, light):
    s = []
    wall_top = mix("#f2cf86", "#ffe3a3", light); wall_low = mix("#e9b765", "#ffd07a", light)
    s.append(f"<defs><linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_top}'/>"
             f"<stop offset='1' stop-color='{wall_low}'/></linearGradient>"
             f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#7cc6f2'/><stop offset='1' stop-color='#c9ecff'/></linearGradient>"
             f"<linearGradient id='beam' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff8dc' stop-opacity='{0.45 + 0.2*light:.2f}'/>"
             f"<stop offset='1' stop-color='#fff8dc' stop-opacity='0'/></linearGradient>"
             f"<radialGradient id='hglow'><stop offset='0' stop-color='#ffe2ea' stop-opacity='1'/><stop offset='0.35' stop-color='#ff7b9c' stop-opacity='0.75'/>"
             f"<stop offset='1' stop-color='#ff3d6e' stop-opacity='0'/></radialGradient>"
             f"<radialGradient id='cglow'><stop offset='0' stop-color='#fff3b0' stop-opacity='0.8'/><stop offset='1' stop-color='#ffb84d' stop-opacity='0'/></radialGradient></defs>")
    s.append(f"<rect width='{W}' height='{H}' fill='url(#wall)'/>")
    # papel pintado a rayas suaves
    for x in range(0, W + 60, 90):
        s.append(f"<rect x='{x}' y='0' width='34' height='1420' fill='{mix('#e7b968', '#ffd98c', light)}' opacity='0.55'/>")
    # ventana con cielo y nubes
    s.append(f"<rect x='690' y='430' width='300' height='540' rx='14' fill='#8a5530' stroke='{INK}' stroke-width='{LW}'/>")
    s.append("<rect x='712' y='452' width='256' height='496' rx='6' fill='url(#sky)'/>")
    for i, (cy, sc) in enumerate([(560, 1.0), (760, 0.8)]):
        cx = 700 + ((t * (18 + 8 * i) + i * 140) % 360)
        s.append(f"<g transform='translate({cx:.0f},{cy}) scale({sc})'><path d='M0 30 Q10 -5 50 5 Q75 -25 110 5 Q140 0 145 30 Z' "
                 f"fill='#fff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    s.append(f"<rect x='690' y='430' width='300' height='540' rx='14' fill='none' stroke='#8a5530' stroke-width='22'/>")
    s.append(f"<rect x='679' y='419' width='322' height='562' rx='20' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='701' y='441' width='278' height='518' rx='6' fill='none' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<line x1='840' y1='441' x2='840' y2='959' stroke='#8a5530' stroke-width='14'/>")
    s.append(f"<line x1='701' y1='690' x2='979' y2='690' stroke='#8a5530' stroke-width='14'/>")
    s.append(f"<rect x='665' y='965' width='350' height='30' rx='8' fill='#a8693c' stroke='{INK}' stroke-width='7'/>")
    # haz de luz de la ventana
    s.append("<path d='M700 990 L990 990 L760 1720 L330 1720 Z' fill='url(#beam)'/>")
    # zócalo de madera
    s.append(f"<rect x='-20' y='1420' width='{W + 40}' height='300' fill='#9c5f36' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(20, W, 180):
        s.append(f"<rect x='{x}' y='1455' width='140' height='225' rx='10' fill='#b06e40' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='-20' y='1405' width='{W + 40}' height='26' fill='#7c4527' stroke='{INK}' stroke-width='7'/>")
    # suelo de baldosas
    s.append(f"<rect x='-20' y='1720' width='{W + 40}' height='220' fill='#e9e2d0' stroke='{INK}' stroke-width='{LW}'/>")
    rows = [(1720, 1790), (1790, 1870), (1870, 1960)]
    for r, (y0, y1) in enumerate(rows):
        tw = 120 + 20 * r
        for i in range(-1, W // tw + 2):
            if (i + r) % 2 == 0:
                x0 = i * tw - (r * tw) / 2
                s.append(f"<rect x='{x0:.0f}' y='{y0}' width='{tw}' height='{y1 - y0}' fill='#4b6a8c' opacity='0.85'/>")
        s.append(f"<line x1='-20' y1='{y1}' x2='{W + 20}' y2='{y1}' stroke='{INK}' stroke-width='4' opacity='0.5'/>")
    s.append(f"<line x1='-20' y1='1720' x2='{W + 20}' y2='1720' stroke='{INK}' stroke-width='{LW}'/>")
    # mesita con vela
    s.append(f"<rect x='950' y='1500' width='150' height='26' rx='6' fill='#8a5530' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='975' y='1520' width='18' height='240' fill='#7c4527' stroke='{INK}' stroke-width='6'/>")
    fl = 1 + 0.15 * math.sin(t * 17) + 0.07 * math.sin(t * 31)
    s.append(f"<circle cx='1010' cy='1395' r='{70 + 10*math.sin(t*9):.0f}' fill='url(#cglow)'/>")
    s.append(f"<rect x='992' y='1420' width='36' height='82' rx='6' fill='#fff7e6' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<ellipse cx='1010' cy='1502' rx='46' ry='12' fill='#d9a441' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<g transform='translate(1010,1418) scale({0.9 + 0.1*fl:.3f},{fl:.3f})'>"
             f"<path d='M0 0 Q-16 -18 0 -50 Q16 -18 0 0 Z' fill='#ff9a2e' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M0 -4 Q-8 -16 0 -32 Q8 -16 0 -4 Z' fill='#ffe066'/></g>")
    # motas de polvo en la luz
    for x, y, r, sp, ph in MOTES:
        yy = 980 + ((y - 980 + t * sp) % 740)
        xx = x - (yy - 980) * 0.45 + 15 * math.sin(t + ph)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fffbe8' opacity='{0.5 + 0.3*math.sin(t*2+ph):.2f}'/>")
    return "".join(s)


def patient(t, rv):
    s = []
    blink = 0.12 if ((t + 1.7) % 3.4) < 0.13 else 1.0
    br = 1 + 0.012 * math.sin(t * 2.4)
    # taburete
    s.append(f"<rect x='700' y='1590' width='22' height='250' fill='#7c4527' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='858' y='1590' width='22' height='250' fill='#7c4527' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<ellipse cx='790' cy='1590' rx='120' ry='26' fill='#a8693c' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<g transform='translate(790,1580) scale(1,{br:.4f}) translate(-790,-1580)'>")
    # piernas (camisón) hacia la izquierda y zapatillas
    s.append(f"<path d='M820 1570 L640 1560 Q600 1565 605 1610 L615 1840 L690 1840 L690 1625 L830 1630 Z' fill='#c497d8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<ellipse cx='640' cy='1850' rx='58' ry='22' fill='#e2506a' stroke='{INK}' stroke-width='7'/>")
    # torso
    s.append(f"<path d='M722 1250 Q790 1218 862 1250 Q900 1400 892 1585 L700 1585 Q690 1420 722 1250 Z' fill='#b07cc6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M748 1246 Q790 1290 836 1246' fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round'/>")
    s.append(f"<path d='M748 1246 Q790 1290 836 1246' fill='none' stroke='{INK}' stroke-width='5'/>")
    # brazo sobre el regazo
    s.append(f"<path d='M858 1290 Q880 1440 800 1480 L700 1530' fill='none' stroke='{INK}' stroke-width='52' stroke-linecap='round' stroke-linejoin='round'/>")
    s.append(f"<path d='M858 1290 Q880 1440 800 1480 L700 1530' fill='none' stroke='#b07cc6' stroke-width='36' stroke-linecap='round' stroke-linejoin='round'/>")
    s.append(f"<circle cx='690' cy='1534' r='24' fill='#f2c19a' stroke='{INK}' stroke-width='6'/>")
    s.append("</g>")
    # corazón en el pecho
    hx, hy = HEART
    b = beat(t, 1.15 + 0.5 * rv)
    sc = (1 + 0.14 * b) * (1 + 0.65 * rv)
    if rv > 0:
        s.append(f"<circle cx='{hx}' cy='{hy}' r='{(90 + 40*b) * (0.4 + rv):.0f}' fill='url(#hglow)' opacity='{rv:.2f}'/>")
    s.append(f"<g transform='translate({hx},{hy}) scale({sc:.3f})'><path d='{heart_path(58)}' fill='{mix('#e2365b', '#ff3d6e', rv)}' "
             f"stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<ellipse cx='-14' cy='-12' rx='8' ry='5' fill='#fff' opacity='0.8' transform='rotate(-30 -14 -12)'/></g>")
    # cuello y cabeza
    s.append(f"<rect x='772' y='1205' width='38' height='50' fill='#f2c19a' stroke='{INK}' stroke-width='7'/>")
    hdy = 3 * math.sin(t * 1.6)
    s.append(f"<g transform='translate(0,{hdy:.1f})'>")
    s.append(f"<circle cx='858' cy='1060' r='42' fill='#b5502e' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='792' cy='1145' r='84' fill='#f2c19a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M710 1140 Q700 1050 790 1056 Q880 1050 876 1150 Q860 1095 800 1092 Q740 1092 720 1150 Z' fill='#b5502e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M716 1135 Q712 1200 736 1215' fill='none' stroke='#b5502e' stroke-width='16' stroke-linecap='round'/>")
    look = -7 - 4 * rv
    for ex in (760, 818):
        s.append(f"<g transform='translate({ex},1150) scale(1,{blink})'><ellipse rx='17' ry='21' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{look:.1f}' cy='2' r='{10 + 2*rv:.1f}' fill='#3b2414'/><circle cx='{look - 3:.1f}' cy='-3' r='4' fill='#fff'/></g>")
    s.append("<circle cx='744' cy='1186' r='12' fill='#ff8fa0' opacity='0.6'/><circle cx='836' cy='1186' r='12' fill='#ff8fa0' opacity='0.6'/>")
    s.append(f"<path d='M772 1196 Q785 {1206 + 6*rv:.0f} 800 1196' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    s.append("</g>")
    return "".join(s)


def doctor(t, rv, lean, dx):
    s = []
    walk = t < 1.7
    bob = -8 * abs(math.sin(t * 7)) if walk else 0
    blink = 0.12 if ((t + 0.8) % 2.9) < 0.12 and rv < 0.3 else 1.0
    step = 18 * math.sin(t * 7) if walk else 0
    s.append(f"<g transform='translate({dx:.1f},{bob:.1f})'>")
    # piernas
    s.append(f"<path d='M262 1560 L{258 + step:.0f} 1845' stroke='{INK}' stroke-width='52' stroke-linecap='round'/>")
    s.append(f"<path d='M262 1560 L{258 + step:.0f} 1845' stroke='#3a3550' stroke-width='38' stroke-linecap='round'/>")
    s.append(f"<path d='M338 1560 L{342 - step:.0f} 1845' stroke='{INK}' stroke-width='52' stroke-linecap='round'/>")
    s.append(f"<path d='M338 1560 L{342 - step:.0f} 1845' stroke='#3a3550' stroke-width='38' stroke-linecap='round'/>")
    for fx in (268 + step, 352 - step):
        s.append(f"<ellipse cx='{fx:.0f}' cy='1858' rx='50' ry='20' fill='#1f1a24' stroke='{INK}' stroke-width='6'/>")
    # cuerpo inclinado
    s.append(f"<g transform='rotate({LEAN * lean:.2f} {HIP[0]} {HIP[1]})'>")
    # brazo de atrás
    s.append(f"<path d='M222 1310 Q200 1420 214 1510' fill='none' stroke='{INK}' stroke-width='54' stroke-linecap='round'/>")
    s.append(f"<path d='M222 1310 Q200 1420 214 1510' fill='none' stroke='#2b4483' stroke-width='38' stroke-linecap='round'/>")
    s.append(f"<circle cx='214' cy='1526' r='22' fill='#f6c9a0' stroke='{INK}' stroke-width='6'/>")
    # levita con faldones
    s.append(f"<path d='M222 1285 Q300 1262 378 1285 L392 1520 L372 1640 L330 1600 L300 1560 L270 1600 L228 1640 L208 1520 Z' "
             f"fill='#2f4a8a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M262 1278 L300 1400 L338 1278 Z' fill='#fdfaf2' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<path d='M262 1278 L300 1400 L250 1440 L238 1300 Z' fill='#243a6e' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<path d='M338 1278 L300 1400 L350 1440 L362 1300 Z' fill='#243a6e' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<path d='M300 1268 Q270 1300 300 1330 Q330 1300 300 1268 Z' fill='#fff' stroke='{INK}' stroke-width='6'/>")
    for by in (1440, 1490):
        s.append(f"<circle cx='300' cy='{by}' r='9' fill='#f2c14e' stroke='{INK}' stroke-width='4'/>")
    # cuello alto blanco
    s.append(f"<rect x='272' y='1238' width='56' height='42' rx='10' fill='#fdfaf2' stroke='{INK}' stroke-width='6'/>")
    # cabeza
    s.append(f"<circle cx='378' cy='1178' r='22' fill='#f6c9a0' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<circle cx='300' cy='1168' r='86' fill='#f6c9a0' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M216 1172 Q206 1070 300 1072 Q392 1068 386 1160 Q372 1112 330 1108 Q300 1124 262 1110 Q232 1120 226 1190 Z' "
             f"fill='#6b3e26' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M226 1180 L232 1232 L246 1230 L244 1182 Z' fill='#6b3e26' stroke='{INK}' stroke-width='5'/>")
    surprise = rv
    brow = -10 * surprise
    for ex in (272, 330):
        s.append(f"<path d='M{ex - 18} {1132 + brow:.0f} Q{ex} {1122 + brow:.0f} {ex + 18} {1132 + brow:.0f}' fill='none' stroke='#4a2a18' stroke-width='7' stroke-linecap='round'/>")
        s.append(f"<g transform='translate({ex},1162) scale({1 + 0.18*surprise:.2f},{blink * (1 + 0.18*surprise):.2f})'>"
                 f"<ellipse rx='17' ry='21' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='6' cy='2' r='10' fill='#3b2414'/><circle cx='3' cy='-3' r='4' fill='#fff'/></g>")
    s.append(f"<path d='M312 1176 Q330 1196 312 1206' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    s.append("<circle cx='252' cy='1206' r='13' fill='#ff9a8a' opacity='0.55'/><circle cx='350' cy='1206' r='13' fill='#ff9a8a' opacity='0.55'/>")
    if surprise < 0.5:
        s.append(f"<path d='M282 1226 Q302 {1232 - 6*lean:.0f} 322 1224' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        s.append(f"<path d='M276 1218 Q302 1258 330 1216 Z' fill='#8c2b2b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append("</g></g>")
    return "".join(s)


def tube(t, rv, roll, move, dx):
    p0 = (470 + dx, 1440)
    cx = lerp(p0[0], TUBE_C[0], move); cy = lerp(p0[1], TUBE_C[1], move)
    ang = lerp(90, TUBE_A, move)
    L = lerp(290, TUBE_L, move)
    w = lerp(230, 48, roll)
    wood = seg(t, REVELACION + 0.15, REVELACION + 0.8)
    body = mix("#fdf6e3", "#b5743c", wood); shade = mix("#e9dcc0", "#8a5530", wood)
    s = [f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.2f})'>"]
    r = lerp(4, w / 2, roll)
    s.append(f"<rect x='{-L/2:.1f}' y='{-w/2:.1f}' width='{L:.1f}' height='{w:.1f}' rx='{min(r, w/2):.1f}' fill='{body}' stroke='{INK}' stroke-width='{LW if roll > 0.5 else 7}'/>")
    if roll < 0.95:
        # renglones de la hoja (sin texto)
        for i in range(1, 7):
            yy = -w / 2 + w * i / 7
            s.append(f"<line x1='{-L/2 + 20:.1f}' y1='{yy:.1f}' x2='{L/2 - 20:.1f}' y2='{yy:.1f}' stroke='#9cc3e6' stroke-width='3' opacity='{1 - roll:.2f}'/>")
    if roll > 0.05:
        # borde que se enrolla
        s.append(f"<rect x='{-L/2:.1f}' y='{w/2 - w*0.35*roll:.1f}' width='{L:.1f}' height='{w*0.35*roll:.1f}' rx='{min(r, w*0.17):.1f}' fill='{shade}' opacity='0.9'/>")
    if roll > 0.6:
        k = (roll - 0.6) / 0.4
        for i in range(5):
            x = -L / 2 + L * (i + 0.6) / 5.2
            s.append(f"<path d='M{x:.1f} {-w/2:.1f} L{x + 22:.1f} {w/2:.1f}' stroke='{shade}' stroke-width='5' opacity='{k * (1 - wood):.2f}'/>")
        if wood > 0:
            for yy in (-0.2, 0.15):
                s.append(f"<path d='M{-L/2 + 18:.1f} {w*yy:.1f} Q0 {w*yy + 6:.1f} {L/2 - 18:.1f} {w*yy:.1f}' fill='none' stroke='#7a4320' stroke-width='4' opacity='{wood:.2f}'/>")
            for xx in (-L / 2 + 4, L / 2 - 4):
                s.append(f"<rect x='{xx - 9:.1f}' y='{-w/2 - 4:.1f}' width='18' height='{w + 8:.1f}' rx='6' fill='#e8b84a' stroke='{INK}' stroke-width='5' opacity='{wood:.2f}'/>")
        s.append(f"<ellipse cx='{-L/2 + 6:.1f}' cy='0' rx='{w*0.16:.1f}' ry='{w*0.42:.1f}' fill='#3a2a1e' opacity='{k:.2f}'/>")
    # ondas de sonido viajando por el tubo (del pecho a la oreja)
    on = seg(t, 5.8, 6.1) * move
    if on > 0:
        n = 3 if rv < 0.5 else 5
        sp = 0.9 if rv < 0.5 else 0.45
        for i in range(n):
            ph = ((t / sp) + i / n) % 1.0
            x = L / 2 - L * ph
            hh = w * (0.9 + 0.7 * rv)
            col = mix("#ff7a45", "#ff2f6a", rv)
            s.append(f"<path d='M{x + 10:.1f} {-hh:.1f} Q{x - 12:.1f} 0 {x + 10:.1f} {hh:.1f}' fill='none' stroke='{col}' "
                     f"stroke-width='{7 + 4*rv:.1f}' stroke-linecap='round' opacity='{on * math.sin(math.pi*ph):.2f}'/>")
    s.append("</g>")
    return "".join(s), (cx, cy), ang, L


def arm(t, lean, dx, hand, bob):
    sh = rot((368, 1305), HIP, LEAN * lean)
    sh = (sh[0] + dx, sh[1] + bob)
    el = ((sh[0] + hand[0]) / 2 - 10, max(sh[1], hand[1]) + 55)
    d = f"M{sh[0]:.1f} {sh[1]:.1f} Q{el[0]:.1f} {el[1]:.1f} {hand[0]:.1f} {hand[1]:.1f}"
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='54' stroke-linecap='round'/>"
            f"<path d='{d}' fill='none' stroke='#2f4a8a' stroke-width='38' stroke-linecap='round'/>"
            f"<circle cx='{hand[0]:.1f}' cy='{hand[1]:.1f}' r='25' fill='#f6c9a0' stroke='{INK}' stroke-width='6'/>")


def frame(t):
    rv = seg(t, REVELACION, REVELACION + 0.45)
    light = seg(t, REVELACION, REVELACION + 0.6)
    dx = lerp(-330, 0, seg(t, 0, 1.6))
    lean = seg(t, 4.5, 5.8)
    roll = seg(t, 2.4, 4.4)
    move = seg(t, 4.5, 5.8)
    bob = -8 * abs(math.sin(t * 7)) if t < 1.7 else 0
    tb, c, ang, L = tube(t, rv, roll, move, dx)
    # la mano sujeta el tubo un poco antes de su centro
    a = math.radians(ang)
    hand = (c[0] - 0.08 * L * math.cos(a) + 0 * move, c[1] - 0.08 * L * math.sin(a) + lerp(40, 0, move))
    hand = (hand[0], hand[1] + (bob if move < 0.01 else 0))
    body = [background(t, light), patient(t, rv), doctor(t, rv, lean, dx), tb, arm(t, lean, dx, hand, bob if move < 0.01 else 0)]
    # anillos de sonido desde el corazón
    if rv > 0:
        for i in range(3):
            ph = ((t - REVELACION) / 0.9 + i / 3) % 1.0
            rr = 70 + 260 * ph
            body.append(f"<circle cx='{HEART[0]}' cy='{HEART[1]}' r='{rr:.0f}' fill='none' stroke='#ff5c8a' stroke-width='{12 * (1 - ph) + 2:.1f}' opacity='{rv * (1 - ph):.2f}'/>")
        # corazoncitos que salen de la oreja del médico
        for i in range(5):
            ph = ((t - REVELACION) / 1.6 + i / 5) % 1.0
            hx = EAR_F[0] - 30 + 60 * math.sin(i * 2.1 + ph * 6)
            hy = EAR_F[1] - 40 - 220 * ph
            body.append(f"<g transform='translate({hx:.0f},{hy:.0f}) scale({0.5 + 0.4*math.sin(math.pi*ph):.2f})' opacity='{rv * math.sin(math.pi*ph):.2f}'>"
                        f"<path d='{heart_path(46)}' fill='#ff3d6e' stroke='{INK}' stroke-width='6'/></g>")
    z = 1 + 0.17 * seg(t, REVELACION - 0.1, REVELACION + 0.9)
    content = zoom(560, 1300, z, "".join(body))
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>{content}</svg>"
