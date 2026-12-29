"""2026-12-29-c3 · Espacio/historia: las moscas de la fruta, primeros animales en ir al espacio y volver.

El 20-02-1947 EE. UU. lanzó desde White Sands (Nuevo México) un cohete V-2 con moscas de la fruta;
su contenedor bajó en paracaídas y las recuperaron vivas, en perfecto estado (History.com «What was
the first animal in space?»; Wikipedia «Fruit flies in space»; Royal Museums Greenwich).
Protagonista: una mosca de la fruta original (ojos rojos grandes) que se sube a la cápsula de un
cohete en las dunas blancas, despega al espacio negro, cae y aterriza con paracaídas.
Todo en la mitad de abajo; arriba solo cielo (o espacio) tranquilo.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.4    # se abre el paracaídas: destello, rayos y zoom
MUSICA = 7

rng = np.random.default_rng(1947)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1900), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(90)]
CLOUDS = [(160, 330, 1.2), (990, 640, 1.0), (300, -300, 1.4), (850, -800, 1.1), (200, -1300, 1.3), (760, -1650, 1.0)]
SAND = [(rng.uniform(0, W), rng.uniform(1650, 1900), rng.uniform(3, 6), rng.uniform(0, 6.28)) for _ in range(26)]
RAYS = 14

FLY_BODY = "#d9a24f"; FLY_DARK = "#b9772f"; FLY_EYE = "#e0262f"; STRIPE = "#5b3a1e"


def blink_k(t, periodo=2.7, fase=0.0):
    return 0.12 if ((t + fase) % periodo) > periodo - 0.12 else 1.0


def eyes(t, look=(0, 0), wide=1.0, fase=0.0, joy=0.0):
    """Ojos compuestos rojos grandes con pupila de dibujo animado (coordenadas de la cabeza)."""
    b = blink_k(t, 2.7, fase)
    g = []
    for ex in (-24, 24):
        g.append(f"<g transform='translate({ex},-48) scale(1,{b:.2f})'>"
                 f"<ellipse rx='23' ry='27' fill='{FLY_EYE}' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='-8' cy='-12' r='6' fill='#ff8a8a' opacity='0.8'/>")
        if joy > 0.5:
            g.append(f"<path d='M-11 4 Q0 -8 11 4' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
        else:
            pr = 9 * wide
            g.append(f"<circle cx='{look[0]:.1f}' cy='{look[1]:.1f}' r='{pr:.1f}' fill='{INK}'/>"
                     f"<circle cx='{look[0] - 3:.1f}' cy='{look[1] - 3:.1f}' r='{pr * 0.35:.1f}' fill='#fff'/>")
        g.append("</g>")
    return "".join(g)


def head(t, look=(0, 0), wide=1.0, fase=0.0, joy=0.0, mouth="smile"):
    g = [f"<path d='M-12 -70 Q-22 -96 -34 -104' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>",
         f"<path d='M12 -70 Q22 -96 34 -104' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>",
         f"<circle cx='-34' cy='-104' r='5' fill='{INK}'/><circle cx='34' cy='-104' r='5' fill='{INK}'/>",
         f"<ellipse cx='0' cy='-40' rx='40' ry='34' fill='{FLY_BODY}' stroke='{INK}' stroke-width='{LW - 2}'/>"]
    g.append(eyes(t, look, wide, fase, joy))
    if mouth == "o":
        g.append(f"<ellipse cx='0' cy='-17' rx='7' ry='8' fill='{INK}'/>")
    else:
        g.append(f"<path d='M-10 -20 Q0 -11 10 -20' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    return "".join(g)


def fly(x, y, s, rot, t, look=(0, 0), fase=0.0, joy=0.0, mouth="smile"):
    """Mosca de la fruta original vista de frente: alas transparentes que zumban, 6 patas, abdomen a rayas."""
    flap = 0.35 + 0.65 * abs(math.sin(t * 55 + fase * 3))
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.3f})'>"]
    for sx in (-1, 1):
        g.append(f"<g transform='translate({sx * 22},-6) rotate({sx * -28}) scale({sx},{flap:.2f})'>"
                 f"<ellipse cx='62' cy='0' rx='62' ry='28' fill='#e6f6ff' fill-opacity='0.75' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M8 0 Q60 -8 118 2 M30 4 Q70 14 104 12' fill='none' stroke='#9cc4dc' stroke-width='3'/></g>")
    for sx in (-1, 1):
        for k, (lx, ly) in enumerate(((46, 4), (52, 30), (44, 58))):
            g.append(f"<path d='M{sx * 18} {8 + k * 10} Q{sx * (lx - 10)} {ly - 8} {sx * lx} {ly + 14}' fill='none' "
                     f"stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='0' cy='52' rx='30' ry='40' fill='{FLY_BODY}' stroke='{INK}' stroke-width='{LW - 2}'/>")
    for by in (40, 58, 74):
        w = 27 - (by - 40) * 0.28
        g.append(f"<path d='M{-w:.0f} {by} Q0 {by + 10} {w:.0f} {by}' fill='none' stroke='{STRIPE}' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='0' cy='6' rx='34' ry='27' fill='{FLY_DARK}' stroke='{INK}' stroke-width='{LW - 2}'/>")
    g.append(head(t, look, 1.0, fase, joy, mouth))
    g.append("</g>")
    return "".join(g)


def capsule(t, cx, cy, rot, face_on, look, wide, joy, mouth, cover_open):
    """Cápsula (punta del cohete) con ventanilla redonda; la mosca se asoma dentro."""
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({rot:.1f})'>",
         f"<path d='M-82 0 L-82 -64 Q-74 -196 0 -262 Q74 -196 82 -64 L82 0 Z' fill='#f6f3ea' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M-80 -40 L80 -40' stroke='#e63946' stroke-width='16'/>",
         f"<path d='M-82 -40 L82 -40' stroke='{INK}' stroke-width='3' opacity='0.4'/>",
         f"<path d='M-34 -228 Q0 -262 34 -228 Q0 -250 -34 -228 Z' fill='#e63946' stroke='{INK}' stroke-width='5'/>",
         f"<path d='M-60 -70 Q-56 -170 -10 -230' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.8'/>",
         f"<circle cx='0' cy='-118' r='54' fill='#33415c' stroke='{INK}' stroke-width='8'/>",
         f"<circle cx='0' cy='-118' r='44' fill='#a9dcff'/>"]
    if face_on > 0.01:
        g.append(f"<g clip-path='url(#port)' opacity='{face_on:.2f}'><g transform='translate(0,-86) scale(0.95)'>"
                 f"{head(t, look, wide, 0.7, joy, mouth)}</g></g>")
    g.append(f"<path d='M-26 -146 Q-6 -158 14 -152' fill='none' stroke='#fff' stroke-width='7' stroke-linecap='round' opacity='0.7'/>")
    if cover_open > 0:
        g.append(f"<circle cx='0' cy='-118' r='44' fill='#1b2238' opacity='{cover_open:.2f}'/>")
    for bx in (-60, 60):
        g.append(f"<circle cx='{bx}' cy='-14' r='6' fill='{INK}'/>")
    g.append("</g>")
    return "".join(g)


def body(t, bx, by, rot, fire):
    """Cuerpo del cohete (debajo de la cápsula) con aletas rojas y tobera; fuego si fire>0."""
    g = [f"<g transform='translate({bx:.1f},{by:.1f}) rotate({rot:.1f})'>"]
    if fire > 0:
        fl = (1 + 0.18 * math.sin(t * 47) + 0.1 * math.sin(t * 83)) * fire
        g.append(f"<path d='M-56 392 Q-70 {392 + 200 * fl:.0f} 0 {392 + 330 * fl:.0f} Q70 {392 + 200 * fl:.0f} 56 392 Z' fill='#ff7b1c' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<path d='M-34 392 Q-40 {392 + 130 * fl:.0f} 0 {392 + 210 * fl:.0f} Q40 {392 + 130 * fl:.0f} 34 392 Z' fill='#ffd23f'/>")
        g.append(f"<path d='M-14 392 Q-14 {392 + 60 * fl:.0f} 0 {392 + 100 * fl:.0f} Q14 {392 + 60 * fl:.0f} 14 392 Z' fill='#fff7d6'/>")
    g += [f"<path d='M-50 350 L-62 400 L62 400 L50 350 Z' fill='#5b6475' stroke='{INK}' stroke-width='{LW - 2}' stroke-linejoin='round'/>",
          f"<path d='M-80 240 L-150 372 L-150 400 L-80 360 Z' fill='#e63946' stroke='{INK}' stroke-width='{LW - 2}' stroke-linejoin='round'/>",
          f"<path d='M80 240 L150 372 L150 400 L80 360 Z' fill='#e63946' stroke='{INK}' stroke-width='{LW - 2}' stroke-linejoin='round'/>",
          f"<rect x='-82' y='0' width='164' height='365' rx='10' fill='#f6f3ea' stroke='{INK}' stroke-width='{LW}'/>",
          f"<rect x='-82' y='120' width='82' height='120' fill='{INK}' opacity='0.85'/>",
          f"<rect x='0' y='240' width='82' height='110' fill='{INK}' opacity='0.85'/>",
          f"<rect x='-82' y='0' width='164' height='365' rx='10' fill='none' stroke='{INK}' stroke-width='{LW}'/>",
          f"<path d='M-14 360 L-14 400 L14 400 L14 360 Z' fill='#e63946' stroke='{INK}' stroke-width='5'/>",
          f"<path d='M-58 20 L-58 330' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.6'/>",
          "</g>"]
    return "".join(g)


def parachute(cx, top_y, k, sway, squash=1.0):
    """Paracaídas rojo y blanco; k = escala de apertura."""
    if k <= 0.01:
        return ""
    cy = top_y - 220
    g = [f"<g transform='translate({cx:.1f},{top_y:.1f}) rotate({sway:.1f}) scale({k * 0.8:.3f},{k * 0.8 * squash:.3f}) translate(0,-220)'>"]
    pts = [-210, -140, -70, 0, 70, 140, 210]
    for px in pts:
        g.append(f"<line x1='{px}' y1='0' x2='0' y2='220' stroke='{INK}' stroke-width='4'/>")
    edge = "M-210 0 " + " ".join(f"Q{pts[i] + 35} -26 {pts[i + 1]} 0" for i in range(6))
    g.append(f"<path d='M-210 0 Q-214 -190 0 -200 Q214 -190 210 0 Z' fill='#e63946' stroke='{INK}' stroke-width='{LW}'/>")
    for i in (1, 3, 5):
        x0, x1 = pts[i], pts[i + 1]
        g.append(f"<path d='M{x0} 0 Q{x0 * 0.55:.0f} -150 {x0 * 0.1:.0f} -198 L{x1 * 0.1:.0f} -198 Q{x1 * 0.55:.0f} -150 {x1} 0 Z' fill='#fdf6ec' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='{edge}' fill='#fdf6ec' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-150 -120 Q-100 -175 -30 -186' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.6'/>")
    g.append("</g>")
    _ = cy
    return "".join(g)


def cloud(x, y, sc, col):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc})'>"
            f"<path d='M-120 30 Q-120 -20 -70 -18 Q-55 -70 0 -60 Q40 -95 85 -55 Q135 -55 130 0 Q150 30 110 40 L-100 40 Q-135 40 -120 30 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def frame(t):
    # altura: 0 en el suelo, 1 en el espacio
    alt = seg(t, 2.7, 4.7) * (1 - seg(t, 5.6, 7.7))
    scroll = 2200 * seg(t, 2.5, 4.8) - 2200 * seg(t, 5.5, 7.9)       # nubes y suelo pasan
    ground_dy = 1100 * seg(t, 2.6, 3.9) * (1 - seg(t, 6.9, 7.95))     # el suelo se va y vuelve
    rev = seg(t, 7.35, 7.9)
    top = mix("#4fb3f2", "#070a22", alt); low = mix("#c9ecff", "#141a45", alt)
    top = mix(top, "#7fd0ff", 0.25 * rev); low = mix(low, "#fff1c2", 0.55 * rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='burst'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95 * rev:.3f}'/>"
            f"<stop offset='0.45' stop-color='#ffe27a' stop-opacity='{0.55 * rev:.3f}'/>"
            f"<stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='atmo'><stop offset='0.93' stop-color='#7fd3ff' stop-opacity='0'/>"
            f"<stop offset='0.965' stop-color='#9be2ff' stop-opacity='0.9'/><stop offset='1' stop-color='#9be2ff' stop-opacity='0'/></radialGradient>"
            f"<clipPath id='port'><circle cx='0' cy='-118' r='44'/></clipPath>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         f"<defs>{defs}</defs>", f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.12 * seg(t, 7.35, 8.4)
    s.append(f"<g transform='translate(540,1500) scale({z:.4f}) translate(-540,-1500)'>")

    # estrellas en el espacio
    st = seg(alt, 0.45, 0.9)
    for sx, sy, sr, ph in STARS:
        a = st * (0.55 + 0.45 * math.sin(t * 4 + ph))
        if a > 0.03:
            s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # la Tierra curva abajo cuando estamos en el espacio
    ea = seg(alt, 0.55, 0.95)
    if ea > 0.02:
        ey = lerp(2600, 0, ea)
        s.append(f"<g transform='translate(0,{ey:.0f})' opacity='{ea:.2f}'>"
                 f"<circle cx='540' cy='4300' r='2560' fill='url(#atmo)'/>"
                 f"<circle cx='540' cy='4300' r='2480' fill='#2d7fd8' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M120 1880 Q260 1840 420 1860 Q520 1900 470 1950 L120 1950 Z' fill='#55b24a' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M700 1850 Q840 1830 980 1870 L1000 1950 L720 1950 Z' fill='#55b24a' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M300 1835 Q420 1815 560 1832' fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.8'/>"
                 f"</g>")
    # rayos de la revelación
    if rev > 0.01:
        s.append(f"<circle cx='540' cy='1330' r='{lerp(200, 900, rev):.0f}' fill='url(#burst)'/>")
        for i in range(RAYS):
            a = i * 360 / RAYS + t * 18
            s.append(f"<path d='M540 1330 L{540 + 1300 * math.cos(math.radians(a - 4)):.0f} {1330 + 1300 * math.sin(math.radians(a - 4)):.0f} "
                     f"L{540 + 1300 * math.cos(math.radians(a + 4)):.0f} {1330 + 1300 * math.sin(math.radians(a + 4)):.0f} Z' "
                     f"fill='#fff4b8' opacity='{0.28 * rev:.2f}'/>")
    # nubes (pasan hacia abajo al subir y hacia arriba al bajar)
    cl = 1 - seg(alt, 0.45, 0.85)
    for i, (cx, cy, sc) in enumerate(CLOUDS):
        y = cy + scroll
        x = cx + 12 * math.sin(t * 0.8 + i)
        if -200 < y < 2100 and cl > 0.02:
            s.append(f"<g opacity='{cl:.2f}'>{cloud(x, y, sc, mix('#ffffff', '#ffe9b8', 0.4 * rev))}</g>")

    # suelo: montañas, dunas blancas de yeso, plataforma
    if ground_dy < 1000:
        s.append(f"<g transform='translate(0,{ground_dy:.0f})'>")
        s.append(f"<path d='M0 1500 L120 1400 L230 1470 L380 1350 L520 1460 L660 1380 L820 1470 L950 1390 L1080 1450 L1080 1600 L0 1600 Z' fill='#8a86c4' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        s.append(f"<path d='M380 1350 L420 1385 L400 1400 L350 1378 Z' fill='#e9e6ff'/>")
        s.append(f"<path d='M0 1560 Q200 1500 430 1550 T860 1530 T1080 1550 L1080 1920 L0 1920 Z' fill='#ece6da' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<path d='M0 1680 Q260 1610 560 1670 T1080 1650 L1080 1920 L0 1920 Z' fill='#f8f5ee' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<path d='M60 1720 Q200 1690 330 1715 M720 1700 Q860 1675 990 1700' fill='none' stroke='#ddd5c4' stroke-width='8' stroke-linecap='round'/>")
        for px, py, pr, ph in SAND:
            s.append(f"<circle cx='{px + 14 * math.sin(t * 1.3 + ph):.0f}' cy='{py:.0f}' r='{pr:.1f}' fill='#e3dccb'/>")
        if t < 5.5:
            # plataforma y torre de lanzamiento
            s.append(f"<rect x='330' y='1800' width='420' height='46' rx='8' fill='#9aa1ad' stroke='{INK}' stroke-width='{LW}'/>")
            s.append(f"<rect x='770' y='1140' width='60' height='700' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
            for yy in range(1160, 1820, 70):
                s.append(f"<path d='M770 {yy} L830 {yy + 70} M830 {yy} L770 {yy + 70}' stroke='#c94b3a' stroke-width='6'/>")
            s.append(f"<rect x='770' y='1140' width='60' height='700' fill='none' stroke='#c94b3a' stroke-width='5'/>")
            lamp = 1 if (t % 0.8) < 0.4 else 0.25
            s.append(f"<circle cx='800' cy='1120' r='16' fill='#ff4d4d' stroke='{INK}' stroke-width='6' opacity='{0.4 + 0.6 * lamp:.2f}'/>")
            arm = seg(t, 2.0, 2.5)
            s.append(f"<g transform='translate(770,1360) rotate({-lerp(0, 70, arm):.1f})'><rect x='-150' y='-12' width='150' height='24' rx='6' fill='#c94b3a' stroke='{INK}' stroke-width='6'/></g>")
        # humo del despegue
        sm = seg(t, 2.3, 2.9)
        if 2.3 < t < 5.5:
            for i in range(7):
                k = clamp((t - 2.3 - i * 0.08) / 1.6)
                if k > 0:
                    dx = (i - 3) * lerp(40, 120, k)
                    r = lerp(30, 110, k)
                    s.append(f"<circle cx='{540 + dx:.0f}' cy='{1800 - 30 * k:.0f}' r='{r:.0f}' fill='#fdfdfb' stroke='{INK}' stroke-width='6' opacity='{0.95 * sm:.2f}'/>")
        s.append("</g>")

    # cohete
    shake = 4 * math.sin(t * 70) if 2.3 < t < 5.0 else 0
    lift = seg(t, 2.5, 3.3)
    base_y = lerp(1800, 1690, lift) + 10 * math.sin(t * 2.2) * seg(t, 3.3, 3.6)
    cap_x, cap_y, cap_rot = 540 + shake, base_y - 380, 0.0
    fire = seg(t, 2.35, 2.6) * (1 - seg(t, 4.9, 5.1))
    if t < 5.0:
        s.append(body(t, 540 + shake, base_y - 380 + 0, 0, fire))
    else:
        k = seg(t, 5.0, 6.6)
        s.append(body(t, 540 - 260 * k, base_y - 380 + 1000 * k ** 1.6, -30 * k, 0))
    # cápsula
    if t >= 5.0:
        fall = seg(t, 5.2, 7.35)
        cap_y = lerp(base_y - 380, 1450, fall)
        cap_rot = 9 * math.sin(t * 5.5) * (1 - seg(t, 7.3, 7.9)) * seg(t, 5.0, 5.4)
        land = seg(t, 7.4, 7.95)
        cap_y = lerp(cap_y, 1755, land)
        cap_y += 8 * math.sin(math.pi * clamp((t - 7.95) / 0.25)) if t > 7.95 else 0
    # paracaídas
    pk = rebote(t, 7.3, 0.45) * (1 - 0.15 * seg(t, 7.95, 8.6))
    if pk > 0:
        col = seg(t, 7.95, 8.35)
        sway = 4 * math.sin(t * 3) + 25 * col
        if col < 0.99:
            s.append(f"<g opacity='{1 - col:.2f}'>{parachute(cap_x, cap_y - 262, pk, sway, 1 - 0.5 * col)}</g>")
        heap = seg(t, 8.05, 8.45)
        if heap > 0:
            hx, hy = cap_x + 200, 1762
            s.append(f"<g transform='translate({hx:.0f},{hy}) scale({heap:.2f})'>"
                     f"<path d='M-110 0 Q-100 -70 -40 -60 Q-10 -95 40 -66 Q100 -70 112 0 Z' fill='#e63946' stroke='{INK}' stroke-width='{LW - 2}' stroke-linejoin='round'/>"
                     f"<path d='M-40 -60 Q-30 -30 -48 0 L-10 0 Q0 -40 40 -66 Q30 -30 22 0 L60 0 Q66 -40 40 -66' fill='#fdf6ec' stroke='{INK}' stroke-width='5'/>"
                     f"<path d='M-110 0 Q-160 -10 -190 -20' fill='none' stroke='{INK}' stroke-width='4'/></g>")
    # mosca: entra volando y se mete en la ventanilla
    if t < 2.05:
        k = seg(t, 0, 2.0)
        fx = lerp(210, 540, k) + 140 * math.sin(k * math.pi * 1.5) * (1 - k)
        fy = lerp(1180, cap_y - 118, k) - 160 * math.sin(k * math.pi) + 25 * math.sin(t * 9)
        fs = lerp(1.3, 0.45, seg(t, 1.5, 2.0))
        s.append(capsule(t, cap_x, cap_y, cap_rot, 0, (0, 0), 1, 0, "smile", 0))
        s.append(fly(fx, fy, fs, 10 * math.sin(t * 6), t, look=(3, 2)))
    else:
        face = seg(t, 1.95, 2.25) * (1 - seg(t, 8.0, 8.15))
        look = (4 * math.sin(t * 2.3), -2 + 3 * math.sin(t * 1.7))
        wide = 1.0 + 0.35 * seg(t, 5.0, 5.4) * (1 - seg(t, 7.3, 7.6))
        mouth = "o" if 5.0 < t < 7.4 else "smile"
        joy = 1.0 if t > 7.5 else 0.0
        s.append(capsule(t, cap_x, cap_y, cap_rot, face, look, wide, joy, mouth, seg(t, 7.95, 8.15)))
    # las moscas salen vivas y bailan en el aire
    if t > 8.0:
        for i, (tx, ty, fz) in enumerate(((290, 1400, 0.0), (790, 1330, 0.25), (430, 1180, 0.5))):
            k = seg(t, 8.0 + fz * 0.3, 8.6 + fz * 0.3)
            if k > 0:
                px = lerp(cap_x, tx, k) + 18 * math.sin(t * 7 + i)
                py = lerp(cap_y - 118, ty, k) + 14 * math.sin(t * 9 + i * 2)
                s.append(fly(px, py, lerp(0.3, 0.95, k), 12 * math.sin(t * 6 + i), t, look=(0, 0), fase=i * 0.9, joy=1.0))
    # estelas de velocidad en la subida y en la caída
    sp = seg(t, 2.8, 3.2) * (1 - seg(t, 4.6, 4.9)) + seg(t, 5.6, 6.0) * (1 - seg(t, 7.2, 7.4))
    if sp > 0.02:
        down = t < 5
        for i in range(8):
            lx = 140 + i * 115 + (40 if i % 2 else 0)
            ph = (t * 3 + i * 0.37) % 1
            ly = 1050 + ph * 850 if down else 1900 - ph * 850
            if abs(lx - 540) > 130:
                s.append(f"<line x1='{lx}' y1='{ly:.0f}' x2='{lx}' y2='{ly + (110 if down else -110):.0f}' stroke='#ffffff' stroke-width='7' stroke-linecap='round' opacity='{0.55 * sp:.2f}'/>")
    s.append("</g></svg>")
    return "".join(s)
