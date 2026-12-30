"""Short 2026-12-30-c4 · Cuerpo humano: el «cerebro congelado» (dolor de cabeza por helado).

Un niño (personaje original) en un parque de verano se come un cucurucho de helado a mordiscos.
El frío le llena la boca (halo azul y copitos), sus vasitos del paladar laten (se encogen y se
abren) y un destello sube por un nervio desde la boca hasta la frente; en la REVELACION estalla
el dolor en la frente: fogonazo, rayos, estrellitas, ojos apretados y zoom de cámara.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.2    # estalla el dolor en la frente
MUSICA = 4

rng = np.random.default_rng(1230)
FLAKES = [(rng.uniform(-90, 90), rng.uniform(0, 1), rng.uniform(9, 16), rng.uniform(0, 6.28)) for _ in range(14)]
GRASS = [(rng.uniform(0, W), rng.uniform(1560, 1900), rng.uniform(0.7, 1.3)) for _ in range(28)]
FLOWERS = [(70, 1700, "#ff6fa3"), (210, 1830, "#ffd23f"), (980, 1690, "#ffffff"), (880, 1860, "#ff6fa3"), (40, 1880, "#ffffff")]

SKIN = "#f7c9a1"
SKIN_D = "#e7a97f"
HAIR = "#5a3420"
SHIRT = "#2bb3a3"

HX, HY = 540, 1420   # centro de la cabeza


def flake(x, y, r, rot, op):
    arms = "".join(f"<line x1='0' y1='0' x2='0' y2='{-r:.1f}' transform='rotate({a})'/>" for a in range(0, 360, 60))
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f})' opacity='{op:.2f}' stroke='#ffffff' "
            f"stroke-width='4' stroke-linecap='round'>{arms}<circle r='3' fill='#ffffff'/></g>")


def nerve_points(k):
    """Puntos del recorrido boca -> frente (dos curvas cuadráticas)."""
    curvas = [((585, 1545), (705, 1520), (718, 1420)), ((718, 1420), (728, 1305), (560, 1292))]
    pts = []
    n = 26
    for i in range(int(n * clamp(k)) + 1):
        u = i / n * 2
        j = min(1, int(u)); v = u - j
        if j == 1 and u >= 2: v = 1
        (x0, y0), (x1, y1), (x2, y2) = curvas[j]
        x = (1 - v) ** 2 * x0 + 2 * (1 - v) * v * x1 + v * v * x2
        y = (1 - v) ** 2 * y0 + 2 * (1 - v) * v * y1 + v * v * y2
        pts.append((x, y))
    return pts


def cone(t, cx, cy, scoop):
    """Cucurucho de barquillo con dos bolas (menta abajo, fresa arriba)."""
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) rotate(-14)'>"]
    # barquillo
    g.append(f"<path d='M -70 0 L 0 230 L 70 0 Z' fill='#e8a85a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for d in (-40, 0, 40):
        g.append(f"<line x1='{-60 + d + 40:.0f}' y1='8' x2='{-12 + d:.0f}' y2='150' stroke='#b9772f' stroke-width='5'/>")
        g.append(f"<line x1='{60 + d - 40:.0f}' y1='8' x2='{12 + d:.0f}' y2='150' stroke='#b9772f' stroke-width='5'/>")
    # bola de menta
    g.append(f"<circle cx='0' cy='-40' r='74' fill='#9be8c8' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M -78 -10 Q -60 18 -40 -2 Q -20 22 0 0 Q 20 22 40 -2 Q 60 18 78 -10 L 74 10 L -74 10 Z' fill='#9be8c8' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for px, py in ((-30, -60), (25, -30), (10, -80), (-45, -20)):
        g.append(f"<circle cx='{px}' cy='{py}' r='6' fill='#3a6b4f'/>")
    # bola de fresa (se va comiendo)
    r = 68 * scoop
    if r > 8:
        g.append(f"<circle cx='0' cy='{-110 - 10*scoop:.1f}' r='{r:.1f}' fill='#ff8fb8' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<ellipse cx='{-22*scoop:.1f}' cy='{-130 - 10*scoop:.1f}' rx='{18*scoop:.1f}' ry='{11*scoop:.1f}' fill='#ffd0e2'/>")
        g.append(f"<circle cx='{30*scoop:.1f}' cy='{-80:.1f}' r='{8*scoop:.1f}' fill='#ff8fb8' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def kid(t):
    cold = seg(t, 2.4, 3.6)          # boca y cara se enfrían
    pain = seg(t, 7.2, 7.45)          # estalla el dolor
    tense = seg(t, 5.0, 7.0)
    # entrada desde abajo
    rise = lerp(260, 0, seg(t, 0, 1.1))
    bob = 6 * math.sin(t * 4.2) * (1 - pain)
    shake = 9 * math.sin(t * 46) * math.exp(-max(0, t - 7.2) * 2.2) * (t > 7.2)
    s = [f"<g transform='translate({shake:.1f},{rise + bob:.1f})'>"]
    # camiseta y cuello
    s.append(f"<path d='M 130 1920 Q 140 1740 300 1700 Q 420 1672 540 1672 Q 660 1672 780 1700 Q 940 1740 950 1920 Z' fill='{SHIRT}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M 160 1830 Q 540 1800 925 1830' fill='none' stroke='#ffffff' stroke-width='22' opacity='0.85'/>")
    s.append(f"<path d='M 470 1640 L 470 1690 Q 540 1730 610 1690 L 610 1640 Z' fill='{SKIN_D}' stroke='{INK}' stroke-width='7'/>")
    # orejas
    for ex in (-1, 1):
        s.append(f"<ellipse cx='{HX + ex*238}' cy='{HY + 30}' rx='42' ry='58' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<path d='M {HX + ex*246} {HY + 8} Q {HX + ex*262} {HY + 32} {HX + ex*244} {HY + 56}' fill='none' stroke='{SKIN_D}' stroke-width='7' stroke-linecap='round'/>")
    # cabeza (se pone algo azulada con el frío; roja en la frente con el dolor)
    face_col = mix(SKIN, "#d9e4f2", 0.35 * cold * (1 - pain))
    s.append(f"<ellipse cx='{HX}' cy='{HY}' rx='235' ry='252' fill='{face_col}' stroke='{INK}' stroke-width='{LW}'/>")
    # frente roja que late con el dolor
    if pain > 0:
        throb = 0.75 + 0.25 * math.sin(t * 14)
        s.append(f"<ellipse cx='{HX}' cy='{HY - 140}' rx='150' ry='62' fill='#ff5a4a' opacity='{0.55 * pain * throb:.2f}'/>")
    # pelo
    s.append(f"<path d='M 312 1360 Q 300 1190 450 1162 Q 540 1140 640 1162 Q 790 1195 770 1360 Q 740 1260 660 1240 "
             f"Q 690 1285 640 1300 Q 600 1240 540 1236 Q 520 1280 470 1290 Q 480 1250 440 1240 Q 350 1262 312 1360 Z' "
             f"fill='{HAIR}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M 520 1150 Q 530 1095 575 1085 Q 560 1120 572 1150' fill='{HAIR}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cejas
    lift = lerp(0, -14, cold) * (1 - pain)
    for ex in (-1, 1):
        x = HX + ex * 92
        if pain > 0:
            s.append(f"<path d='M {x - ex*40:.0f} {HY - 78} L {x + ex*36:.0f} {HY - 60}' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
        else:
            tilt = 14 * tense * ex
            s.append(f"<path d='M {x - 38:.0f} {HY - 70 + lift - tilt*(-1 if ex > 0 else 1):.0f} Q {x:.0f} {HY - 92 + lift:.0f} {x + 38:.0f} {HY - 70 + lift + tilt*(-1 if ex > 0 else 1):.0f}' fill='none' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>")
    # ojos
    blink = 1.0 if ((t + 1.1) % 2.9) > 0.13 else 0.12
    look_x = lerp(14, -4, seg(t, 0.8, 1.6)) if t < 5 else lerp(-4, 0, seg(t, 5, 5.5))
    for ex in (-1, 1):
        x = HX + ex * 92; y = HY - 10
        if pain > 0:
            s.append(f"<path d='M {x - ex*34:.0f} {y - 22} L {x + ex*22:.0f} {y} L {x - ex*34:.0f} {y + 22}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>")
        else:
            big = 1 + 0.18 * cold
            s.append(f"<ellipse cx='{x}' cy='{y}' rx='{46*big:.1f}' ry='{52*big*blink:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
            if blink > 0.5:
                s.append(f"<circle cx='{x + look_x:.1f}' cy='{y + 6}' r='{24 - 4*tense:.1f}' fill='#4a2e1f'/>")
                s.append(f"<circle cx='{x + look_x - 8:.1f}' cy='{y - 4}' r='8' fill='#ffffff'/>")
    # nariz y mejillas
    s.append(f"<path d='M {HX - 6} {HY + 40} Q {HX + 26} {HY + 70} {HX - 4} {HY + 86}' fill='none' stroke='{SKIN_D}' stroke-width='9' stroke-linecap='round'/>")
    cheek = mix("#ff9db0", "#b9d3f5", cold * (1 - pain))
    for ex in (-1, 1):
        s.append(f"<ellipse cx='{HX + ex*150}' cy='{HY + 90}' rx='42' ry='24' fill='{cheek}' opacity='0.85'/>")
    # boca
    my = HY + 140
    bite = max((math.exp(-((t - b) / 0.14) ** 2) for b in (1.3, 2.3, 3.3)), default=0)
    if pain > 0:
        s.append(f"<path d='M {HX - 70} {my} Q {HX - 52} {my - 20} {HX - 35} {my} Q {HX - 17} {my + 20} {HX} {my} Q {HX + 17} {my - 20} {HX + 35} {my} Q {HX + 52} {my + 20} {HX + 70} {my}' fill='#fffaf0' stroke='{INK}' stroke-width='9' stroke-linejoin='round'/>")
        s.append(f"<rect x='{HX - 74}' y='{my - 26}' width='148' height='52' rx='24' fill='none' stroke='{INK}' stroke-width='9'/>")
    elif t > 2.4 and t < 3.0 or (t >= 3.6 and t < 7.2):
        # «uuuh» de frío: boquita redonda temblorosa
        o = 1 + 0.08 * math.sin(t * 30)
        s.append(f"<ellipse cx='{HX + 10}' cy='{my}' rx='{30*o:.1f}' ry='{36/o:.1f}' fill='#7a2a35' stroke='{INK}' stroke-width='8'/>")
        s.append(f"<ellipse cx='{HX + 10}' cy='{my + 16}' rx='16' ry='9' fill='#ff7f93'/>")
    else:
        op = clamp(bite * 1.4)
        if op > 0.15:
            s.append(f"<ellipse cx='{HX + 20}' cy='{my}' rx='{40 + 22*op:.1f}' ry='{14 + 40*op:.1f}' fill='#7a2a35' stroke='{INK}' stroke-width='8'/>")
        else:
            s.append(f"<path d='M {HX - 70} {my - 12} Q {HX} {my + 52} {HX + 80} {my - 16}' fill='#7a2a35' stroke='{INK}' stroke-width='9' stroke-linejoin='round'/>")
            s.append(f"<path d='M {HX - 52} {my - 6} Q {HX} {my + 8} {HX + 62} {my - 10}' fill='none' stroke='#ffffff' stroke-width='10' stroke-linecap='round'/>")
    s.append("</g>")
    return "".join(s), rise + bob, shake


def frame(t):
    pain = seg(t, 7.2, 7.5)
    cold = seg(t, 2.4, 3.6) * (1 - pain)
    top = mix("#5ec4f5", "#ff7a3d", pain); low = mix("#c8f0ff", "#ffd36b", pain)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='frio'><stop offset='0' stop-color='#e8f7ff' stop-opacity='0.55'/><stop offset='0.5' stop-color='#7cc8ff' stop-opacity='0.45'/><stop offset='1' stop-color='#3a8fe0' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='boom'><stop offset='0' stop-color='#fff6c8' stop-opacity='1'/><stop offset='0.45' stop-color='#ffd23f' stop-opacity='0.85'/><stop offset='1' stop-color='#ff5a2a' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.16 * seg(t, 7.2, 8.1)
    scene = []
    # sol con rayos que giran
    sx, sy = 900, 900
    rays = "".join(f"<rect x='-9' y='-150' width='18' height='46' rx='9' fill='#ffe066' transform='rotate({a + t*18:.1f})'/>" for a in range(0, 360, 30))
    scene.append(f"<g transform='translate({sx},{sy})'>{rays}<circle r='84' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/></g>")
    # nubes que pasan
    for i, (cy, sc, sp) in enumerate([(640, 1.2, 22), (820, 0.9, 30), (470, 0.8, 16)]):
        cx = (130 + i * 390 + t * sp) % 1500 - 250
        scene.append(f"<g transform='translate({cx:.0f},{cy}) scale({sc})'><path d='M -120 40 Q -130 -10 -70 -10 Q -50 -60 10 -45 Q 60 -80 100 -30 Q 150 -30 140 40 Z' "
                     f"fill='#ffffff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    # colinas y árboles
    scene.append(f"<path d='M 0 1200 Q 270 1080 560 1170 T 1080 1140 L 1080 1920 L 0 1920 Z' fill='#7fd16a' stroke='{INK}' stroke-width='{LW}'/>")
    for tx, ty, sc, ph in ((130, 1150, 1.0, 0), (960, 1120, 1.15, 1.7)):
        sway = 3 * math.sin(t * 1.6 + ph)
        scene.append(f"<g transform='translate({tx},{ty}) scale({sc})'>"
                     f"<rect x='-20' y='-40' width='40' height='130' rx='10' fill='#9a6337' stroke='{INK}' stroke-width='{LW}'/>"
                     f"<g transform='rotate({sway:.2f} 0 60)'><circle cx='0' cy='-110' r='95' fill='#3fae5a' stroke='{INK}' stroke-width='{LW}'/>"
                     f"<circle cx='-55' cy='-60' r='60' fill='#3fae5a' stroke='{INK}' stroke-width='{LW}'/>"
                     f"<circle cx='55' cy='-60' r='60' fill='#3fae5a' stroke='{INK}' stroke-width='{LW}'/>"
                     f"<circle cx='-25' cy='-140' r='22' fill='#69c97a'/></g></g>")
    scene.append(f"<path d='M 0 1480 Q 300 1400 640 1460 T 1080 1440 L 1080 1920 L 0 1920 Z' fill='#5cbf55' stroke='{INK}' stroke-width='{LW}'/>")
    for gx, gy, gs in GRASS:
        w = 4 * math.sin(t * 2.5 + gx)
        scene.append(f"<path d='M {gx-10:.0f} {gy:.0f} Q {gx+w:.0f} {gy-30*gs:.0f} {gx+4+w:.0f} {gy-44*gs:.0f} Q {gx+6:.0f} {gy-20*gs:.0f} {gx+12:.0f} {gy:.0f}' fill='#3e9a42'/>")
    for fx, fy, fc in FLOWERS:
        petals = "".join(f"<circle cx='{14*math.cos(a):.1f}' cy='{14*math.sin(a):.1f}' r='11' fill='{fc}' stroke='{INK}' stroke-width='4'/>" for a in np.linspace(0, 6.28, 6, endpoint=False))
        scene.append(f"<g transform='translate({fx},{fy}) rotate({t*20:.1f})'>{petals}<circle r='9' fill='#ffb020' stroke='{INK}' stroke-width='4'/></g>")
    # fogonazo detrás de la cabeza en la revelación
    if pain > 0:
        rr = 450 * rebote(t, 7.2, 0.5)
        spikes = []
        for i in range(28):
            a = i * 2 * math.pi / 28 + t * 0.6
            r = rr * (1.0 if i % 2 == 0 else 0.68)
            spikes.append(f"{HX + r*math.cos(a):.1f},{1260 + r*math.sin(a)*0.9:.1f}")
        scene.append(f"<polygon points='{' '.join(spikes)}' fill='#ffe14d' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' opacity='0.95'/>")
        scene.append(f"<circle cx='{HX}' cy='1260' r='{rr*0.7:.0f}' fill='url(#boom)'/>")
    # niño
    body, dy, shake = kid(t)
    scene.append(body)
    # cucurucho: entra por la derecha, va a la boca en cada mordisco y luego se queda abajo
    base_x = lerp(1250, 790, seg(t, 0, 0.9)); base_y = 1640
    bite = max(math.exp(-((t - b) / 0.22) ** 2) for b in (1.3, 2.3, 3.3))
    cx = lerp(base_x, 660, bite); cy = lerp(base_y, 1520, bite)
    drop = seg(t, 7.2, 7.8)
    cx = lerp(cx, 830, seg(t, 4.0, 4.8)); cy = lerp(cy, 1700, seg(t, 4.0, 4.8)) + 90 * drop
    scoop = 1 - 0.18 * seg(t, 1.25, 1.4) - 0.2 * seg(t, 2.25, 2.4) - 0.22 * seg(t, 3.25, 3.4)
    cy += dy if t > 0.9 else 0
    # gotas de helado derretido
    for i, ph in enumerate((0.0, 0.45)):
        if t > 5.2:
            k = ((t - 5.2) / 0.9 + ph) % 1
            scene.append(f"<ellipse cx='{cx + 20 + i*14 + shake:.1f}' cy='{cy + 60 + k*160:.1f}' rx='9' ry='13' fill='#ff8fb8' stroke='{INK}' stroke-width='4' opacity='{1 - k:.2f}'/>")
    # mano y brazo
    hx, hy = cx + 40 + shake, cy + 130
    scene.append(f"<path d='M 930 1920 Q 900 {hy + 120:.0f} {hx + 30:.0f} {hy + 30:.0f}' fill='none' stroke='{INK}' stroke-width='{78 + 2*LW}' stroke-linecap='round'/>")
    scene.append(f"<path d='M 930 1920 Q 900 {hy + 120:.0f} {hx + 30:.0f} {hy + 30:.0f}' fill='none' stroke='{SHIRT}' stroke-width='78' stroke-linecap='round'/>")
    scene.append(cone(t, cx + shake, cy, scoop))
    scene.append(f"<ellipse cx='{hx:.1f}' cy='{hy:.1f}' rx='54' ry='46' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>")
    for k in range(3):
        scene.append(f"<path d='M {hx - 44:.1f} {hy - 18 + k*18:.1f} Q {hx - 62:.1f} {hy - 10 + k*18:.1f} {hx - 44:.1f} {hy - 2 + k*18:.1f}' fill='{SKIN}' stroke='{INK}' stroke-width='6'/>")
    # frío en la boca: halo azul y copitos que suben
    my = HY + 140 + dy
    if cold > 0:
        pul = 1 + 0.12 * math.sin(t * 6)
        scene.append(f"<ellipse cx='{HX + 10 + shake:.1f}' cy='{my:.1f}' rx='{170*cold*pul:.1f}' ry='{110*cold*pul:.1f}' fill='url(#frio)'/>")
        for fx, fk, fr, fph in FLAKES:
            k = (t * 0.45 + fk) % 1
            yy = my - 20 - k * 260
            xx = HX + 10 + fx * (1 + k) + 14 * math.sin(t * 2 + fph)
            if abs(xx - HX) < 130 and yy < my - 60 and yy > HY - 120:
                continue   # no tapar los ojos
            scene.append(flake(xx + shake, yy, fr, t * 60 + fph * 50, cold * (1 - k) * (1 - pain)))
    # vasitos del paladar que se encogen y se abren (laten)
    tense = seg(t, 4.9, 5.4) * (1 - pain)
    if tense > 0:
        wv = 5 + 11 * (0.5 + 0.5 * math.sin(t * 13))
        for ex in (-1, 1):
            x0 = HX + 10 + ex * 60
            scene.append(f"<path d='M {x0 + ex*10 + shake:.1f} {my + 6:.1f} q {ex*22:.1f} -16 {ex*16:.1f} -36 q {-ex*8:.1f} -20 {ex*18:.1f} -34' fill='none' stroke='#ff3d5a' "
                         f"stroke-width='{wv:.1f}' stroke-linecap='round' opacity='{0.9*tense:.2f}'/>")
    # destello que sube por el nervio hasta la frente
    k = seg(t, 5.0, 7.15)
    if k > 0 and t < 7.6:
        pts = nerve_points(k)
        fade = 1 - seg(t, 7.2, 7.6)
        for i, (px, py) in enumerate(pts):
            on = 0.55 + 0.45 * math.sin(t * 16 - i * 0.8)
            scene.append(f"<circle cx='{px + shake:.1f}' cy='{py + dy:.1f}' r='{8 + 4*on:.1f}' fill='#ffe14d' stroke='{INK}' stroke-width='3' opacity='{fade:.2f}'/>")
        hx2, hy2 = pts[-1]
        scene.append(f"<circle cx='{hx2 + shake:.1f}' cy='{hy2 + dy:.1f}' r='{26 + 6*math.sin(t*20):.1f}' fill='#fff6a8' stroke='{INK}' stroke-width='5' opacity='{fade:.2f}'/>")
    # rayos y estrellitas de dolor en la frente
    if pain > 0:
        b = rebote(t, 7.2, 0.45)
        for ang, dist in ((-150, 260), (-30, 260), (-90, 300)):
            a = math.radians(ang)
            bx, by = HX + dist * math.cos(a) * b, 1290 + dist * math.sin(a) * b * 0.55
            rot = ang + 90 + 8 * math.sin(t * 20)
            scene.append(f"<g transform='translate({bx + shake:.1f},{by:.1f}) rotate({rot:.1f}) scale({b:.3f})'>"
                         f"<polygon points='-18,-70 24,-70 4,-14 32,-14 -22,74 -6,6 -34,6' fill='#ffe14d' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
        for i in range(5):
            a = t * 3.2 + i * 2 * math.pi / 5
            px, py = HX + 270 * math.cos(a), 1200 + 60 * math.sin(a)
            st = " ".join(f"{px + (22 if j % 2 == 0 else 9)*math.cos(j*math.pi/5 - math.pi/2):.1f},{py + (22 if j % 2 == 0 else 9)*math.sin(j*math.pi/5 - math.pi/2):.1f}" for j in range(10))
            scene.append(f"<polygon points='{st}' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round' opacity='{pain:.2f}'/>")
    s.append(zoom(HX, 1330, z, "".join(scene)))
    s.append("</svg>")
    return "".join(s)
