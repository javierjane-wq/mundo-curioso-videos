"""Parícutin (México, 1943): un volcán que nació en un maizal y en 24 horas ya medía 50 metros.

Un campesino trabaja su maizal; la tierra se agrieta y echa humo, sale un montículo que crece y,
en la revelación, el cono se dispara hacia arriba escupiendo lava mientras el cielo se pone rojo.
Protagonistas abajo (y > 1000); arriba solo cielo para logo y textos.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso

DUR = 10.0
REVELACION = 7.2    # el volcán se dispara: golpe musical
MUSICA = 5

rng = np.random.default_rng(1943)
BASE_X, BASE_Y = 400, 1500          # pie del volcán en el campo
CORN_MID = [(x, 1450 + rng.uniform(-10, 10), rng.uniform(0.45, 0.55)) for x in range(40, 1080, 95)]
CORN_FRONT = [(x + rng.uniform(-15, 15), 1905, rng.uniform(0.95, 1.1)) for x in range(-20, 1100, 150)]
BOMBS = [(rng.uniform(-1, 1), rng.uniform(0.75, 1.15), rng.uniform(0, 1), rng.uniform(9, 17)) for _ in range(26)]
SMOKE = [(rng.uniform(0, 1), rng.uniform(-1, 1)) for _ in range(14)]
BIRDS = [(rng.uniform(150, 900), rng.uniform(1050, 1250), rng.uniform(0, 6)) for _ in range(5)]


def altura(t):
    """Altura del cono en px."""
    h = lerp(0, 60, seg(t, 2.4, 5.0)) + lerp(0, 120, seg(t, 5.0, 7.1)) + lerp(0, 260, seg(t, 7.1, 8.0))
    return h + 6 * math.sin(t * 9) * seg(t, 5, 7.1) * (1 - seg(t, 7.1, 7.6))


def maiz(x, y, s, t, fase):
    """Mata de maíz: tallo, hojas curvas, mazorca con hojas y penacho."""
    sw = 6 * math.sin(t * 2.2 + fase)
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f}) rotate({sw * 0.4:.1f})'>"]
    g.append(f"<path d='M0 0 Q{sw * 0.5:.1f} -150 {sw:.1f} -300' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>")
    g.append(f"<path d='M0 0 Q{sw * 0.5:.1f} -150 {sw:.1f} -300' fill='none' stroke='#6fbf3b' stroke-width='11' stroke-linecap='round'/>")
    for ly, d in ((-70, 1), (-130, -1), (-190, 1), (-240, -1)):
        tip = d * (120 + 0.3 * sw * d)
        g.append(f"<path d='M{sw * ly / -300:.1f} {ly} Q{tip * 0.6:.1f} {ly - 70} {tip:.1f} {ly + 10} Q{tip * 0.45:.1f} {ly - 35} {sw * ly / -300:.1f} {ly + 14} Z' "
                 f"fill='#58a832' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # mazorca
    g.append(f"<g transform='translate(8,-150) rotate(22)'><ellipse cx='16' cy='-30' rx='17' ry='42' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
             f"<path d='M0 10 Q-14 -30 4 -70 Q8 -30 22 10 Z' fill='#9ed36a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # penacho
    for a in (-30, -10, 10, 30):
        g.append(f"<line x1='{sw:.1f}' y1='-300' x2='{sw + 40 * math.sin(math.radians(a)):.1f}' y2='{-300 - 40 * math.cos(math.radians(a)):.1f}' "
                 f"stroke='#c9a24a' stroke-width='7' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def volcan(t, rojo):
    h = altura(t)
    if h < 2:
        return ""
    half = 1.15 * h + 60
    top = BASE_Y - h
    crater = 0.18 * half + 18
    s = []
    # resplandor del cráter
    glow = clamp(0.25 + seg(t, 4.5, 7.1) * 0.4 + rojo * 0.5)
    s.append(f"<circle cx='{BASE_X}' cy='{top:.0f}' r='{lerp(60, 260, rojo) + h * 0.2:.0f}' fill='url(#lava)' opacity='{glow:.2f}'/>")
    # cono
    s.append(f"<path d='M{BASE_X - half:.0f} {BASE_Y + 10} Q{BASE_X - half * 0.45:.0f} {BASE_Y - h * 0.35:.0f} {BASE_X - crater:.0f} {top:.0f} "
             f"L{BASE_X + crater:.0f} {top:.0f} Q{BASE_X + half * 0.45:.0f} {BASE_Y - h * 0.35:.0f} {BASE_X + half:.0f} {BASE_Y + 10} Z' "
             f"fill='{mix('#6b4a3a', '#4a2c26', rojo)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cara iluminada (lado derecho más claro) y franjas de ceniza
    s.append(f"<path d='M{BASE_X + crater * 0.2:.0f} {top + 4:.0f} L{BASE_X + crater:.0f} {top:.0f} Q{BASE_X + half * 0.45:.0f} {BASE_Y - h * 0.35:.0f} "
             f"{BASE_X + half:.0f} {BASE_Y + 10} L{BASE_X + half * 0.35:.0f} {BASE_Y + 10} Z' fill='{mix('#8a6450', '#7a3a2c', rojo)}' opacity='0.9'/>")
    # ríos de lava en la revelación
    if rojo > 0.05:
        for dx, ln in ((-0.35, 0.8), (0.15, 0.95), (0.55, 0.6)):
            x0 = BASE_X + dx * crater
            x1 = BASE_X + dx * half * 0.9
            y1 = top + h * ln * rojo
            s.append(f"<path d='M{x0:.0f} {top + 2:.0f} Q{(x0 + x1) / 2 + 20 * dx:.0f} {(top + y1) / 2:.0f} {x1:.0f} {y1:.0f}' fill='none' "
                     f"stroke='{INK}' stroke-width='26' stroke-linecap='round'/>")
            s.append(f"<path d='M{x0:.0f} {top + 2:.0f} Q{(x0 + x1) / 2 + 20 * dx:.0f} {(top + y1) / 2:.0f} {x1:.0f} {y1:.0f}' fill='none' "
                     f"stroke='#ff7a1a' stroke-width='14' stroke-linecap='round'/>")
            s.append(f"<path d='M{x0:.0f} {top + 2:.0f} Q{(x0 + x1) / 2 + 20 * dx:.0f} {(top + y1) / 2:.0f} {x1:.0f} {y1:.0f}' fill='none' "
                     f"stroke='#ffd23f' stroke-width='5' stroke-linecap='round'/>")
    # boca del cráter
    s.append(f"<ellipse cx='{BASE_X}' cy='{top:.0f}' rx='{crater:.0f}' ry='{max(5, crater * 0.28):.0f}' fill='{mix('#ff8a2a', '#ffd23f', rojo)}' stroke='{INK}' stroke-width='7'/>")
    return "".join(s)


def humo(t, rojo):
    """Penacho de humo que sale de la grieta / del cráter."""
    h = altura(t)
    top = BASE_Y - h
    k = seg(t, 0.2, 1.2)
    if k <= 0:
        return ""
    s = []
    for i, (ph, side) in enumerate(SMOKE):
        life = (t * 0.55 + ph) % 1.0
        rise = lerp(0, lerp(260, 520, rojo), life)
        r = lerp(18, lerp(70, 120, rojo), life) * k
        x = BASE_X + side * 40 * life + 30 * math.sin(t * 2 + i)
        y = top - 10 - rise
        if y < 800:
            continue
        col = mix("#d9d4cc", "#5a4a48", rojo)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{col}' stroke='{INK}' stroke-width='5' opacity='{0.9 * (1 - life * 0.6):.2f}'/>")
    return "".join(s)


def bombas(t, rojo):
    """Lava y piedras incandescentes lanzadas por el cráter (empiezan a salir antes de la revelación)."""
    a = seg(t, 5.2, 6.0)
    if a <= 0:
        return ""
    h = altura(t)
    top = BASE_Y - h
    s = []
    for vx, vy, ph, r in BOMBS:
        life = (t * 0.9 + ph) % 1.0
        fuerza = lerp(0.35, 1.0, rojo)
        x = BASE_X + vx * 330 * fuerza * life
        y = top - (vy * 900 * fuerza * life - 760 * fuerza * life * life)
        if y > BASE_Y + 20 or y < 860:
            continue
        rr = r * lerp(0.6, 1.2, rojo) * a
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{rr + 4:.0f}' fill='{INK}'/>"
                 f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{rr:.0f}' fill='{mix('#ff7a1a', '#ffd23f', (1 - life))}'/>")
    return "".join(s)


def campesino(t, rojo):
    """Campesino original con sombrero de paja y azada; se gira, se asusta y salta en la revelación."""
    x = lerp(1010, 820, seg(t, 0, 1.6))
    walking = t < 1.7
    step = math.sin(t * 14) if walking else 0
    salto = -70 * abs(math.sin((t - 7.2) * 5.5)) * seg(t, 7.2, 7.6) * (1 - seg(t, 9.2, 9.8)) if t > 7.2 else 0
    temblor = 4 * math.sin(t * 40) * seg(t, 5, 7.1) * (1 - seg(t, 7.1, 7.2))
    y = 1830 + salto + (abs(step) * -8)
    mira = seg(t, 2.6, 3.2)                     # gira la cabeza hacia el volcán
    susto = seg(t, 7.15, 7.6)
    blink = 0.15 if (t % 2.7) < 0.13 and susto < 0.5 else 1.0
    brazo = lerp(20, -150, susto)              # brazos arriba al asustarse
    g = [f"<g transform='translate({x + temblor:.1f},{y:.1f})'>"]
    g.append(f"<ellipse cx='0' cy='10' rx='110' ry='18' fill='#000' opacity='{0.25 if salto > -20 else 0.12}'/>")
    # piernas
    for lx, st in ((-28, step), (28, -step)):
        g.append(f"<g transform='rotate({st * 14:.1f},{lx},-120)'><rect x='{lx - 20}' y='-125' width='40' height='120' rx='14' fill='#e9e2d0' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<ellipse cx='{lx + 6}' cy='-4' rx='30' ry='14' fill='#7a4a2a' stroke='{INK}' stroke-width='7'/></g>")
    # azada (detrás del brazo derecho)
    az = lerp(0, 50, susto)
    g.append(f"<g transform='translate(70,-200) rotate({-20 + az:.1f})'><line x1='0' y1='-140' x2='0' y2='150' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
             f"<line x1='0' y1='-140' x2='0' y2='150' stroke='#b07a43' stroke-width='9' stroke-linecap='round'/>"
             f"<path d='M-8 140 L-70 150 L-70 185 L-8 170 Z' fill='#9aa3ad' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    # cuerpo (camisa de manta) y faja roja
    g.append(f"<path d='M-70 -300 Q0 -330 70 -300 L62 -120 L-62 -120 Z' fill='#fbf7ee' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-66' y='-160' width='132' height='30' rx='8' fill='#e84a3c' stroke='{INK}' stroke-width='7'/>")
    # brazos
    for side in (-1, 1):
        ang = side * (brazo if side < 0 else brazo * 0.9) if susto > 0 else side * 18
        g.append(f"<g transform='rotate({ang:.1f},{side * 62},-290)'><rect x='{side * 62 - 19}' y='-295' width='38' height='130' rx='16' fill='#fbf7ee' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle cx='{side * 62}' cy='-160' r='20' fill='#c98a5a' stroke='{INK}' stroke-width='7'/></g>")
    # cabeza
    g.append(f"<g transform='translate(0,-370) rotate({lerp(0, -8, mira):.1f})'>")
    g.append(f"<rect x='-16' y='30' width='32' height='30' fill='#c98a5a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='0' cy='0' rx='64' ry='70' fill='#c98a5a' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='{lerp(64, -64, mira):.0f}' cy='8' rx='12' ry='18' fill='#c98a5a' stroke='{INK}' stroke-width='6'/>")
    look = lerp(10, -16, mira)
    ojo = lerp(1, 1.35, susto)
    for ex in (-24, 22):
        g.append(f"<ellipse cx='{ex + look * 0.5:.1f}' cy='-4' rx='{15 * ojo:.1f}' ry='{19 * ojo * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + look:.1f}' cy='-2' r='{8 * lerp(1, 0.7, susto):.1f}' fill='{INK}'/><circle cx='{ex + look - 3:.1f}' cy='-6' r='3' fill='#fff'/>")
    # cejas y boca
    cej = lerp(0, -12, susto)
    g.append(f"<path d='M-38 {-30 + cej:.0f} L-12 {-34 + cej:.0f} M8 {-34 + cej:.0f} L34 {-30 + cej:.0f}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    if susto > 0.5:
        g.append(f"<ellipse cx='{look * 0.4:.0f}' cy='36' rx='16' ry='20' fill='#7a2a22' stroke='{INK}' stroke-width='6'/>")
    else:
        g.append(f"<path d='M{-16 + look * 0.4:.0f} 32 Q{look * 0.4:.0f} 44 {16 + look * 0.4:.0f} 32' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # sombrero de paja
    hat = -14 * susto
    g.append(f"<g transform='translate(0,{-52 + hat:.0f}) rotate({lerp(-4, 6, susto):.1f})'>"
             f"<ellipse cx='0' cy='0' rx='118' ry='26' fill='#f0c96a' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M-56 -2 Q-52 -70 0 -74 Q52 -70 56 -2 Z' fill='#f5d888' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-55 -14 Q0 -4 55 -14' fill='none' stroke='#b0402e' stroke-width='10'/></g>")
    g.append("</g></g>")
    return "".join(g)


def frame(t):
    rojo = seg(t, 7.1, 8.0)
    # cielo de día -> cielo rojo de erupción
    top = mix("#5cc2f2", "#3a1a2a", rojo)
    mid = mix("#9fe0fb", "#a8322a", rojo)
    low = mix("#d8f4ff", "#ff8a3a", rojo)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<radialGradient id='lava'><stop offset='0' stop-color='#fff2a8' stop-opacity='1'/>"
            "<stop offset='0.4' stop-color='#ffb02e' stop-opacity='0.8'/><stop offset='1' stop-color='#ff4a1a' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='sun'><stop offset='0' stop-color='#fff9d6'/><stop offset='1' stop-color='#ffe066' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # temblor de cámara mientras crece + zoom en la revelación
    sh = 6 * math.sin(t * 37) * seg(t, 4.8, 7.1) * (1 - seg(t, 7.1, 7.5)) + 10 * math.sin(t * 45) * seg(t, 7.1, 7.5) * (1 - seg(t, 7.8, 8.4))
    z = 1 + 0.16 * seg(t, 7.1, 10)
    s.append(f"<g transform='translate({BASE_X + sh:.1f},1250) scale({z:.4f}) translate({-BASE_X:.1f},-1250)'>")
    # sol y nubes (tranquilos arriba)
    sa = 1 - rojo
    s.append(f"<g opacity='{sa:.2f}'><circle cx='880' cy='420' r='170' fill='url(#sun)'/>"
             f"<circle cx='880' cy='420' r='78' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/></g>")
    for i, (cx, cy, sc) in enumerate(((150, 700, 1.2), (700, 860, 1.0), (380, 980, 0.8))):
        dx = (t * (16 + 6 * i)) % 1500 - 300
        col = mix("#ffffff", "#7a3a3a", rojo)
        s.append(f"<g transform='translate({cx + dx - 300:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 50 Q-10 0 50 5 Q80 -40 140 -5 Q200 -25 220 30 Q260 40 240 60 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # montañas lejanas
    s.append(f"<path d='M-20 1290 L150 1120 L300 1250 L470 1080 L640 1240 L820 1110 L1100 1290 Z' fill='{mix('#8fb8d8', '#5a2a3a', rojo)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # campo (tierra arada)
    s.append(f"<path d='M0 1270 Q540 1230 1080 1270 L1080 1920 L0 1920 Z' fill='{mix('#9ccf52', '#6a5a2a', rojo)}' stroke='{INK}' stroke-width='{LW}'/>")
    for k in range(6):
        yy = 1300 + k * 110
        s.append(f"<path d='M0 {yy} Q540 {yy - 30} 1080 {yy}' fill='none' stroke='{mix('#7fb440', '#4f421e', rojo)}' stroke-width='10'/>")
    # pájaros que huyen (tensión)
    bk = seg(t, 4.6, 7.0)
    if bk > 0:
        for bx, by, ph in BIRDS:
            xx = bx + 700 * bk + 30 * math.sin(ph)
            yy = by - 380 * bk
            fl = 18 * math.sin(t * 16 + ph)
            if xx < 1120:
                s.append(f"<path d='M{xx - 26:.0f} {yy + fl:.0f} Q{xx - 12:.0f} {yy - 10:.0f} {xx:.0f} {yy:.0f} Q{xx + 12:.0f} {yy - 10:.0f} {xx + 26:.0f} {yy + fl:.0f}' "
                         f"fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # maíz del fondo (detrás del volcán solo los alejados)
    for i, (cx, cy, sc) in enumerate(CORN_MID):
        if abs(cx - BASE_X) > 1.15 * altura(t) + 80:
            s.append(maiz(cx, cy, sc, t, i))
    # humo, volcán y bombas
    s.append(humo(t, rojo))
    # grieta en el suelo al principio
    gk = seg(t, 0.3, 2.4)
    if gk > 0 and altura(t) < 40:
        w = lerp(20, 140, gk)
        s.append(f"<path d='M{BASE_X - w:.0f} {BASE_Y} L{BASE_X - w * 0.5:.0f} {BASE_Y - 8} L{BASE_X - w * 0.2:.0f} {BASE_Y + 6} L{BASE_X + w * 0.2:.0f} {BASE_Y - 6} "
                 f"L{BASE_X + w * 0.6:.0f} {BASE_Y + 8} L{BASE_X + w:.0f} {BASE_Y}' fill='none' stroke='{INK}' stroke-width='12' stroke-linejoin='round' stroke-linecap='round'/>"
                 f"<path d='M{BASE_X - w * 0.5:.0f} {BASE_Y - 4} L{BASE_X - w * 0.2:.0f} {BASE_Y + 3} L{BASE_X + w * 0.2:.0f} {BASE_Y - 3}' fill='none' stroke='#ff8a2a' stroke-width='5'/>")
    s.append(volcan(t, rojo))
    s.append(bombas(t, rojo))
    # campesino y maíz del primer plano
    s.append(campesino(t, rojo))
    for i, (cx, cy, sc) in enumerate(CORN_FRONT):
        if not (650 < cx < 1000):
            s.append(maiz(cx, cy, sc, t, i + 3))
    # chispas flotando tras la revelación
    if rojo > 0:
        for i in range(24):
            px = (i * 97 + 40 * math.sin(t + i)) % W
            py = 1900 - ((t * 140 + i * 83) % 900)
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{4 + i % 3}' fill='#ffd23f' opacity='{0.8 * rojo:.2f}'/>")
    s.append("</g></svg>")
    return "".join(s)
