"""Lágrima de Batavia (gota del príncipe Rupert): la cabeza aguanta martillazos,
pero si se rompe la cola, toda la gota estalla en polvo.

0-2,5  la gota de vidrio (con cara) entra deslizándose sobre la mesa del taller; cubo de agua fría detrás
2,5-5  un martillo la golpea dos veces en la cabeza: rebota, la gota sonríe
5-7    unos alicates de corte se acercan a la cola y la cortan (6,5); grietas corren hacia la cabeza
7,1    REVELACION: estalla en polvo brillante (destello, rayos, zoom)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.1
MUSICA = 4

HX, HY, HR = 430, 1400, 110          # cabeza de la gota
SNIP = 6.5                           # corte de la cola
CX, CY = 560, 1400                   # centro de la explosión

rng = np.random.default_rng(11)
DUST = [(rng.uniform(0, W), rng.uniform(1050, 1450), rng.uniform(2.5, 5), rng.uniform(0, 6.28)) for _ in range(26)]


def _shards():
    out = []
    for _ in range(150):
        if rng.uniform() < 0.6:
            a = rng.uniform(0, 6.28); r = HR * math.sqrt(rng.uniform())
            x0, y0 = HX + r * math.cos(a), HY + r * math.sin(a)
        else:
            u = rng.uniform(); x0 = lerp(470, 880, u); y0 = lerp(1400, 1335, u) + rng.uniform(-25, 25) * (1 - u)
        ang = math.atan2(y0 - CY, x0 - CX) + rng.uniform(-0.7, 0.7)
        if rng.uniform() < 0.5: ang = rng.uniform(-math.pi, 0)       # muchos hacia arriba
        sp = rng.uniform(350, 1300)
        out.append((x0, y0, math.cos(ang) * sp, math.sin(ang) * sp, rng.uniform(6, 17), rng.uniform(0, 360),
                    rng.uniform(1520, 1690), rng.uniform(0, 6.28), rng.choice(["#e9fbff", "#9fe6ff", "#ffffff", "#c9f3ff", "#7fd8ff"])))
    return out


SHARDS = _shards()
SPARK = [(rng.uniform(380, 760), rng.uniform(1470, 1530), rng.uniform(3, 7), rng.uniform(0, 6.28)) for _ in range(40)]

DROP_PATH = (f"M{HX} {HY - HR} C600 1290 690 1352 800 1352 C868 1352 912 1326 945 1296 "
             f"C922 1344 872 1384 800 1388 C690 1392 600 1510 {HX} {HY + HR} "
             f"A{HR} {HR} 0 0 1 {HX} {HY - HR} Z")


def wall(t, rv):
    top = mix("#7cc8ec", "#1c1f4a", rv); mid = mix("#b9e6f7", "#3a2f7a", rv); low = mix("#e6f6fb", "#5b3f95", rv)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    # zócalo de azulejos (parte baja de la pared)
    s.append(f"<rect x='0' y='1130' width='{W}' height='340' fill='{mix('#f4d8a8', '#6a4c9e', rv)}'/>")
    for x in range(0, W + 1, 120):
        s.append(f"<line x1='{x}' y1='1130' x2='{x}' y2='1470' stroke='{mix('#e2bd85', '#5a3f8a', rv)}' stroke-width='5'/>")
    for y in (1240, 1355):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='{mix('#e2bd85', '#5a3f8a', rv)}' stroke-width='5'/>")
    s.append(f"<rect x='-10' y='1112' width='{W + 20}' height='26' fill='{mix('#c98b4d', '#4a3070', rv)}' stroke='{INK}' stroke-width='7'/>")
    return defs, "".join(s)


def table(t, rv):
    top = mix("#e0a262", "#7a4f6e", rv); edge = mix("#a8683a", "#4e2f4a", rv); plank = mix("#c98a4e", "#6a4362", rv)
    s = [f"<path d='M0 1460 L{W} 1460 L{W} 1730 L0 1730 Z' fill='{top}' stroke='{INK}' stroke-width='{LW}'/>"]
    for y in (1530, 1610, 1680):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='{plank}' stroke-width='6'/>")
    for x, y in ((180, 1500), (720, 1575), (960, 1650), (330, 1655)):
        s.append(f"<ellipse cx='{x}' cy='{y}' rx='26' ry='8' fill='none' stroke='{plank}' stroke-width='5'/>")
    s.append(f"<rect x='-10' y='1730' width='{W + 20}' height='70' fill='{edge}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-10' y='1800' width='{W + 20}' height='130' fill='{mix('#5c3a2a', '#2a1a30', rv)}'/>")
    return "".join(s)


def bucket(t, rv):
    """Cubo de agua fría al fondo a la izquierda (ahí nació la gota)."""
    s = [f"<g transform='translate(150,1330)'>"]
    s.append(f"<path d='M-105 -40 L105 -40 L85 135 L-85 135 Z' fill='{mix('#b8c4d0', '#6c6a9a', rv)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M-95 20 L95 20' stroke='{mix('#93a3b3', '#55548a', rv)}' stroke-width='8'/>")
    s.append(f"<path d='M-90 85 L90 85' stroke='{mix('#93a3b3', '#55548a', rv)}' stroke-width='8'/>")
    s.append(f"<ellipse cx='0' cy='-40' rx='105' ry='26' fill='{mix('#4fb6ee', '#3a5fc0', rv)}' stroke='{INK}' stroke-width='{LW}'/>")
    for k in range(2):
        ph = ((t * 0.7 + k * 0.5) % 1.0)
        s.append(f"<ellipse cx='10' cy='-40' rx='{20 + 70 * ph:.0f}' ry='{5 + 15 * ph:.0f}' fill='none' stroke='#dff4ff' stroke-width='4' opacity='{0.8 * (1 - ph):.2f}'/>")
    s.append(f"<path d='M-105 -40 Q0 -150 105 -40' fill='none' stroke='{INK}' stroke-width='8'/>")
    s.append("</g>")
    return "".join(s)


def drop_body(t):
    """Gota de vidrio con cara (cabeza redonda + cola larga y fina)."""
    snip = t >= SNIP
    g = []
    clip = "clip-path='url(#cola)'" if snip else ""
    g.append(f"<g {clip}>")
    g.append(f"<path d='{DROP_PATH}' fill='url(#glass)' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # reflejos del vidrio
    g.append(f"<path d='M{HX - 70} {HY - 40} Q{HX - 60} {HY - 85} {HX - 15} {HY - 92}' fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.9'/>")
    g.append(f"<path d='M520 1318 Q640 1318 760 1356' fill='none' stroke='#fff' stroke-width='8' stroke-linecap='round' opacity='0.8'/>")
    g.append(f"<ellipse cx='{HX + 55}' cy='{HY + 62}' rx='22' ry='12' fill='#fff' opacity='0.45'/>")
    g.append("</g>")
    # grietas que corren de la cola a la cabeza
    if snip:
        k = seg(t, SNIP, REVELACION)
        pts = [(880, 1340), (840, 1356), (800, 1366), (750, 1366), (700, 1372), (650, 1384), (600, 1396), (550, 1405), (500, 1410), (460, 1405), (420, 1420), (380, 1400), (350, 1430)]
        n = max(2, int(round(lerp(2, len(pts), k))))
        for off in (-1, 1):
            pp = " ".join(f"{x:.0f},{y + off * (10 if i % 2 else -6) * (1 if x > 480 else 3):.0f}" for i, (x, y) in enumerate(pts[:n]))
            g.append(f"<polyline points='{pp}' fill='none' stroke='#ffffff' stroke-width='6' stroke-linejoin='round'/>")
            g.append(f"<polyline points='{pp}' fill='none' stroke='#2a6fa8' stroke-width='2.5' stroke-linejoin='round'/>")
    # cara
    blink = 1.0 if (t % 2.7) > 0.13 else 0.12
    hit = max(math.exp(-((t - 3.0) / 0.12) ** 2), math.exp(-((t - 4.0) / 0.12) ** 2))
    if 2.95 < t < 3.18 or 3.95 < t < 4.18: blink = 0.1          # cierra los ojos al recibir el golpe
    worry = seg(t, 5.2, 5.7); scared = seg(t, SNIP - 0.05, SNIP + 0.1)
    look_x = lerp(0, 10, worry); look_y = lerp(0, -6, worry)
    er = lerp(24, 30, scared)
    for ex in (-36, 36):
        g.append(f"<g transform='translate({HX + ex},{HY - 18}) scale(1,{blink:.2f})'>"
                 f"<ellipse rx='{er:.0f}' ry='{er * 1.15:.0f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{look_x:.1f}' cy='{3 + look_y:.1f}' r='{lerp(14, 10, scared):.1f}' fill='{INK}'/>"
                 f"<circle cx='{look_x - 5:.1f}' cy='{-3 + look_y:.1f}' r='5' fill='#fff'/></g>")
    for ex in (-62, 62):
        g.append(f"<ellipse cx='{HX + ex}' cy='{HY + 26}' rx='17' ry='10' fill='#ff9fb2' opacity='0.8'/>")
    if scared > 0.5:
        g.append(f"<ellipse cx='{HX}' cy='{HY + 42}' rx='16' ry='20' fill='#7a2a3a' stroke='{INK}' stroke-width='5'/>")
    elif worry > 0.5:
        g.append(f"<path d='M{HX - 22} {HY + 44} Q{HX} {HY + 32} {HX + 22} {HY + 44}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        big = 1 + 0.6 * seg(t, 3.2, 3.6)
        g.append(f"<path d='M{HX - 26} {HY + 30} Q{HX} {HY + 30 + 26 * big:.0f} {HX + 26} {HY + 30} Z' fill='#7a2a3a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    return "".join(g), hit


def hammer(t):
    if not (2.0 < t < 5.2): return ""
    enter = 1 - seg(t, 2.0, 2.6); leave = seg(t, 4.5, 5.1)
    dx = 520 * enter + 560 * leave
    # ángulo: 0 = golpe. Sube, baja en 3,0 y en 4,0
    def swing(tt):
        if tt < 2.6: return 28
        for hit_t in (3.0, 4.0):
            if hit_t - 0.4 <= tt < hit_t: return lerp(28, 0, ease((tt - (hit_t - 0.4)) / 0.4) ** 1.5)
            if hit_t <= tt < hit_t + 0.4: return lerp(0, 28, ease((tt - hit_t) / 0.4))
        return 28
    a = swing(t)
    L = 400
    s = [f"<g transform='translate({830 + dx:.0f},1200) rotate({a:.1f})'>"]
    s.append(f"<rect x='{-L + 30}' y='-17' width='{L + 40}' height='34' rx='14' fill='#c9853f' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-90' y='-21' width='110' height='42' rx='14' fill='#e24b3b' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='{-L - 48}' y='-88' width='96' height='176' rx='16' fill='#8d99a6' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='{-L - 54}' y='50' width='108' height='40' rx='10' fill='#6c7885' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='{-L - 30}' y='-70' width='16' height='100' rx='8' fill='#d6dde4'/>")
    s.append("</g>")
    return "".join(s)


def impact(t):
    s = []
    for hit_t in (3.0, 4.0):
        k = (t - hit_t) / 0.35
        if 0 <= k <= 1:
            r = lerp(40, 150, ease(k)); op = 1 - k
            pts = []
            for i in range(16):
                ang = i * math.pi / 8; rr = r if i % 2 == 0 else r * 0.45
                pts.append(f"{HX + rr * math.cos(ang):.0f},{1282 + rr * 0.7 * math.sin(ang):.0f}")
            s.append(f"<polygon points='{' '.join(pts)}' fill='#ffe14d' stroke='{INK}' stroke-width='6' opacity='{op:.2f}'/>")
            for i in range(6):
                ang = -math.pi * (0.1 + 0.16 * i)
                x1, y1 = HX + (r + 10) * math.cos(ang), 1282 + (r + 10) * 0.7 * math.sin(ang)
                x2, y2 = HX + (r + 60) * math.cos(ang), 1282 + (r + 60) * 0.7 * math.sin(ang)
                s.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#fff' stroke-width='8' stroke-linecap='round' opacity='{op:.2f}'/>")
    return "".join(s)


def pliers(t):
    if not (4.9 < t < 7.6): return ""
    enter = 1 - seg(t, 4.9, 5.7); leave = seg(t, 6.85, 7.4)
    o = 22 * seg(t, 5.4, 5.9) * (1 - seg(t, SNIP - 0.12, SNIP))
    tx = 990 + 420 * enter + 500 * leave; ty = 1230 - 200 * enter - 150 * leave
    s = [f"<g transform='translate({tx:.0f},{ty:.0f}) rotate(-35)'>"]
    for sign in (1, -1):
        s.append(f"<g transform='rotate({sign * o:.1f})'>")
        s.append(f"<path d='M-120 0 L-20 {-sign * 26} L30 {-sign * 18} L30 {sign * 8} L-20 {sign * 6} Z' fill='#9aa6b2' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        s.append(f"<path d='M30 {-sign * 4} L320 {sign * 34} L320 {sign * 74} L30 {sign * 22} Z' fill='#e2403a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        s.append("</g>")
    s.append(f"<circle r='18' fill='#c9d2db' stroke='{INK}' stroke-width='7'/>")
    s.append("</g>")
    return "".join(s)


def tail_tip(t):
    """Trocito de cola cortado que sale volando."""
    if t < SNIP: return ""
    k = t - SNIP
    x = 915 + 380 * k; y = 1318 - 520 * k + 900 * k * k; rot = 400 * k
    if y > 2000: return ""
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({rot:.0f})'>"
            f"<path d='M-35 8 C-15 4 10 -6 30 -22 C20 -2 0 16 -35 22 Z' fill='#bfefff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def explosion(t):
    s = []
    k = t - REVELACION
    if k < 0: return ""
    # destello
    if k < 0.9:
        r = lerp(80, 1100, ease(k / 0.9)); op = 1 - k / 0.9
        s.append(f"<circle cx='{CX}' cy='{CY}' r='{r:.0f}' fill='url(#flash)' opacity='{op:.2f}'/>")
    # rayos
    rays = seg(t, REVELACION, REVELACION + 0.3) * (1 - 0.45 * seg(t, REVELACION + 1.2, 10))
    for i in range(14):
        ang = i * 2 * math.pi / 14 + 0.15 * k
        a1, a2 = ang - 0.08, ang + 0.08; R = 1500
        s.append(f"<polygon points='{CX},{CY} {CX + R * math.cos(a1):.0f},{CY + R * math.sin(a1):.0f} {CX + R * math.cos(a2):.0f},{CY + R * math.sin(a2):.0f}' fill='#bdf0ff' opacity='{0.22 * rays:.2f}'/>")
    # montoncito de polvo brillante
    p = seg(t, REVELACION + 0.25, REVELACION + 1.1)
    if p > 0.02:
        s.append(f"<g opacity='{clamp(p * 2.5):.2f}'>")
        s.append(f"<ellipse cx='600' cy='1508' rx='{280 * p:.0f}' ry='{38 * p:.0f}' fill='#c9f3ff' stroke='{INK}' stroke-width='{6 * p:.1f}'/>")
        s.append(f"<path d='M{600 - 230 * p:.0f} 1508 Q600 {1508 - 110 * p:.0f} {600 + 230 * p:.0f} 1508 Z' fill='#e6fbff' stroke='{INK}' stroke-width='{6 * p:.1f}' stroke-linejoin='round'/></g>")
        for x, y, r, ph in SPARK:
            tw = 0.5 + 0.5 * math.sin(t * 9 + ph)
            xx = 600 + (x - 570) * p; yy = 1508 + (y - 1500) * p * 0.6 - 20 * p
            s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{r * p:.1f}' fill='#fff' opacity='{tw:.2f}'/>")
    # esquirlas
    for x0, y0, vx, vy, sz, rot, floor, ph, col in SHARDS:
        drag = 3.2
        f = (1 - math.exp(-drag * k)) / drag
        x = x0 + vx * f; y = y0 + vy * f + 420 * k * k
        if y > floor: y = floor
        tw = 0.6 + 0.4 * math.sin(t * 11 + ph)
        sc = sz * (1 - 0.35 * seg(k, 0.5, 2.5))
        s.append(f"<g transform='translate({x:.0f},{y:.0f}) rotate({rot + 300 * f:.0f})' opacity='{tw:.2f}'>"
                 f"<polygon points='0,{-sc:.1f} {sc * 0.8:.1f},{sc * 0.6:.1f} {-sc * 0.8:.1f},{sc * 0.6:.1f}' fill='{col}' stroke='{INK}' stroke-width='3'/></g>")
    # destellos en forma de estrella
    for i in range(9):
        ang = i * 0.7 + 0.3; rr = 180 + 70 * (i % 3) + 200 * ease(clamp(k / 0.8))
        x = CX + rr * math.cos(ang) * 1.2; y = CY - abs(rr * math.sin(ang)) * 0.9 - 40
        tw = max(0, math.sin(t * 6 + i)) * seg(t, REVELACION + 0.2, REVELACION + 0.5)
        if tw > 0.05:
            r = 26 * tw
            s.append(f"<path d='M{x:.0f} {y - r:.0f} Q{x:.0f} {y:.0f} {x + r:.0f} {y:.0f} Q{x:.0f} {y:.0f} {x:.0f} {y + r:.0f} Q{x:.0f} {y:.0f} {x - r:.0f} {y:.0f} Q{x:.0f} {y:.0f} {x:.0f} {y - r:.0f} Z' fill='#fff8c4'/>")
    return "".join(s)


def frame(t):
    rv = seg(t, REVELACION - 0.05, REVELACION + 0.5)
    wdefs, wall_s = wall(t, rv)
    defs = (wdefs +
            "<radialGradient id='glass' cx='0.35' cy='0.35' r='0.8'><stop offset='0' stop-color='#f2fdff'/>"
            "<stop offset='0.5' stop-color='#b6ecff'/><stop offset='1' stop-color='#6cc9ee'/></radialGradient>"
            "<radialGradient id='flash'><stop offset='0' stop-color='#ffffff' stop-opacity='1'/>"
            "<stop offset='0.4' stop-color='#d8f7ff' stop-opacity='0.85'/><stop offset='1' stop-color='#7fd8ff' stop-opacity='0'/></radialGradient>"
            "<clipPath id='cola'><rect x='0' y='0' width='885' height='1920'/></clipPath>")
    # temblor de cámara en los golpes y en el corte
    sh = 0.0
    for ht, amp in ((3.0, 10), (4.0, 10), (SNIP, 6), (REVELACION, 16)):
        if ht <= t < ht + 0.3: sh += amp * (1 - (t - ht) / 0.3) * math.sin((t - ht) * 90)
    z = 1 + 0.13 * seg(t, REVELACION, REVELACION + 1.0)
    body = [table(t, rv), bucket(t, rv)]
    # polvo flotante
    for px, py, pr, ph in DUST:
        yy = py - (t * 25) % 300
        body.append(f"<circle cx='{px + 15 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#fff' opacity='{0.35 + 0.25 * math.sin(t * 2 + ph):.2f}'/>")
    if t < REVELACION:
        enter = seg(t, 0, 1.6)
        dx = lerp(-760, 0, enter)
        wob = 6 * math.sin(t * 14) * (1 - enter)
        hit = max(math.exp(-((t - 3.0) / 0.1) ** 2), math.exp(-((t - 4.0) / 0.1) ** 2))
        sq = 1 - 0.08 * hit
        shake = 4 * math.sin(t * 80) * seg(t, SNIP, REVELACION)
        db, _ = drop_body(t)
        body.append(f"<ellipse cx='{620 + dx:.0f}' cy='1514' rx='330' ry='22' fill='#000' opacity='0.18'/>")
        body.append(f"<g transform='translate({dx + shake:.1f},{wob:.1f}) translate({HX},1510) scale({2 - sq:.3f},{sq:.3f}) translate({-HX},-1510)'>{db}</g>")
    body.append(tail_tip(t))
    body.append(hammer(t))
    body.append(impact(t))
    body.append(pliers(t))
    body.append(explosion(t))
    content = wall_s + "".join(body)
    scene = (f"<g transform='translate({sh:.1f},0) translate({CX},{CY}) scale({z:.4f}) translate({-CX},{-CY})'>"
             f"{content}</g>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs><rect width='{W}' height='{H}' fill='#1c1f4a'/>{scene}</svg>")
