"""2027-01-01-c2 · Inventos: Chester Greenwood (Farmington, Maine) se hizo unas orejeras en 1873, con 15 años:
dobló un alambre y su abuela le cosió unas almohadillas (piel de castor o franela); las patentó en 1877
(patente de EE. UU. 188.292, unas orejeras mejoradas).
Un chico original patina sobre un estanque helado tapándose las orejas rojas de frío; a su lado un
alambre se dobla solo y una aguja cose dos almohadillas peludas; las orejeras vuelan hasta su cabeza.
En la REVELACION se le ajustan: estallido de calor dorado, las orejas dejan de estar rojas, sonríe,
el cielo se vuelve cálido y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.45   # las orejeras se ajustan en las orejas: golpe musical
MUSICA = 6

FEET = 1800         # y de los patines
HEAD_DY = -640      # centro de la cabeza respecto a los pies
SKIN = "#f6c9a0"
S = 1.1             # escala del chico

rng = np.random.default_rng(1873)
FLAKES = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 10), rng.uniform(40, 110), rng.uniform(0, 6.28)) for _ in range(90)]
PINES = [(70, 1330, 1.15), (210, 1300, 0.9), (900, 1310, 1.05), (1030, 1340, 1.2), (330, 1350, 0.7), (780, 1345, 0.75)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(150, 420), rng.uniform(8, 18)) for _ in range(26)]
ICE = [(rng.uniform(60, 1020), rng.uniform(1560, 1900), rng.uniform(60, 160)) for _ in range(14)]

ASM = (860, 1290)   # donde se fabrican las orejeras


def boy_x(t):
    return lerp(150, 540, seg(t, 0, 2.2)) + 22 * math.sin(max(0, t - 2.2) * 1.7) * seg(t, 2.2, 3.0)


def bob(t):
    return 6 * math.sin(t * 9) * (1 - seg(t, 2.0, 2.4)) + 3 * math.sin(t * 2.4)


def head_pos(t):
    return boy_x(t), FEET + HEAD_DY * S + bob(t)


def warm(t):
    return seg(t, REVELACION - 0.05, REVELACION + 0.45)


def shiver(t):
    """Temblor de frío (0..1): fuerte al principio y en la tensión, nada tras la revelación."""
    k = 0.8 * (1 - seg(t, 2.4, 3.0)) + 0.35 + 0.55 * seg(t, 5.0, 7.0)
    return k * (1 - warm(t))


def earmuffs(cx, cy, s, wire_k, fur_k, open_k=0.0):
    """Orejeras: diadema de alambre (se dibuja con wire_k) y dos almohadillas peludas (fur_k)."""
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) scale({s:.3f})'>"]
    d = "M-124 0 C-130 -120 -70 -190 0 -192 C70 -190 130 -120 124 0"
    L = 560
    if wire_k > 0:
        dash = f"stroke-dasharray='{L * wire_k:.1f} {L:.0f}'"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round' {dash}/>")
        g.append(f"<path d='{d}' fill='none' stroke='#c9ced6' stroke-width='12' stroke-linecap='round' {dash}/>")
        g.append(f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='4' stroke-linecap='round' opacity='0.7' {dash}/>")
    for sx in (-1, 1):
        k = fur_k if sx < 0 else clamp(fur_k * 1.0)
        sc = rebote(k * 0.6, 0, 0.6) if k < 1 else 1
        if sc <= 0:
            continue
        g.append(f"<g transform='translate({sx * 126},0) scale({sc:.3f})'>")
        # borde peludo: círculos pequeños alrededor
        for i in range(14):
            a = i / 14 * 6.283
            g.append(f"<circle cx='{52 * math.cos(a):.1f}' cy='{62 * math.sin(a):.1f}' r='17' fill='#a8703f' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<ellipse rx='54' ry='64' fill='#a8703f'/>")
        g.append(f"<ellipse rx='34' ry='42' fill='#c9925e'/>")
        g.append(f"<path d='M-14 -20 q6 -8 12 0 M4 8 q6 -8 12 0 M-18 20 q6 -8 12 0' stroke='#6b4226' stroke-width='5' fill='none' stroke-linecap='round'/>")
        g.append("</g>")
    g.append("</g>")
    return "".join(g)


def boy(t):
    x = boy_x(t); y = FEET + bob(t)
    sh = shiver(t); w = warm(t)
    jx = 5 * sh * math.sin(t * 61)          # temblor
    glide = math.sin(t * 5.2) * (1 - seg(t, 2.0, 2.5))
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    g = [f"<g transform='translate({x + jx:.1f},{y:.1f}) scale({S})'>"]
    # sombra en el hielo
    g.append("<ellipse cx='0' cy='14' rx='190' ry='24' fill='#2b6f9a' opacity='0.25'/>")
    # piernas y patines
    for sx in (-1, 1):
        lx = sx * 52 + sx * 16 * glide * sx
        g.append(f"<path d='M{sx * 40} -270 L{lx:.1f} -60' stroke='{INK}' stroke-width='78' stroke-linecap='round'/>")
        g.append(f"<path d='M{sx * 40} -270 L{lx:.1f} -60' stroke='#2f4f8f' stroke-width='60' stroke-linecap='round'/>")
        g.append(f"<path d='M{lx - 44:.1f} -20 Q{lx - 44:.1f} -86 {lx:.1f} -86 Q{lx + 40:.1f} -86 {lx + 50:.1f} -34 L{lx + 56:.1f} -12 L{lx - 44:.1f} -12 Z' fill='#f4efe6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        g.append(f"<line x1='{lx - 30:.1f}' y1='-60' x2='{lx + 22:.1f}' y2='-60' stroke='{INK}' stroke-width='5'/>")
        g.append(f"<path d='M{lx - 62:.1f} 2 L{lx + 66:.1f} 2 Q{lx + 80:.1f} -2 {lx + 74:.1f} -12' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>")
        g.append(f"<path d='M{lx - 62:.1f} 2 L{lx + 66:.1f} 2' stroke='#dfe6ee' stroke-width='6' stroke-linecap='round'/>")
    # abrigo
    g.append(f"<path d='M-105 -530 Q0 -570 105 -530 L135 -260 Q0 -228 -135 -260 Z' fill='#d8402f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<line x1='0' y1='-540' x2='0' y2='-250' stroke='{INK}' stroke-width='6'/>")
    for by in (-470, -400, -330):
        g.append(f"<circle cx='22' cy='{by}' r='11' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M-135 -262 Q0 -232 135 -262 L138 -238 Q0 -206 -138 -238 Z' fill='#f4efe6' stroke='{INK}' stroke-width='6'/>")
    # brazos: manos en las orejas (frío), abajo, luego arriba celebrando
    hx, hy = 0, HEAD_DY
    ear_hands = (1 - seg(t, 2.3, 2.8)) + seg(t, 5.2, 5.8) * (1 - seg(t, 7.0, 7.35))
    up = seg(t, REVELACION, REVELACION + 0.4)
    for sx in (-1, 1):
        shx, shy = sx * 100, -510
        down = (sx * 150, -300)
        point = (sx * 165, -430) if sx > 0 else (sx * 150, -300)
        mid = (lerp(down[0], point[0], seg(t, 2.8, 3.3) * (1 - seg(t, 4.8, 5.2))),
               lerp(down[1], point[1], seg(t, 2.8, 3.3) * (1 - seg(t, 4.8, 5.2))))
        ear = (sx * 150, HEAD_DY + 10)
        cheer = (sx * 230, -820 + 14 * math.sin(t * 8 + sx))
        px = lerp(lerp(mid[0], ear[0], clamp(ear_hands)), cheer[0], up)
        py = lerp(lerp(mid[1], ear[1], clamp(ear_hands)), cheer[1], up)
        ex, ey = (shx + px) / 2 + sx * 50, (shy + py) / 2 + 20
        g.append(f"<path d='M{shx} {shy} Q{ex:.1f} {ey:.1f} {px:.1f} {py:.1f}' fill='none' stroke='{INK}' stroke-width='62' stroke-linecap='round'/>")
        g.append(f"<path d='M{shx} {shy} Q{ex:.1f} {ey:.1f} {px:.1f} {py:.1f}' fill='none' stroke='#d8402f' stroke-width='44' stroke-linecap='round'/>")
        g.append(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='34' fill='#3a7fd0' stroke='{INK}' stroke-width='{LW}'/>")
    # bufanda
    g.append(f"<path d='M-92 -560 Q0 -515 92 -560 L96 -520 Q0 -478 -96 -520 Z' fill='#2fa36b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    tail = 18 * math.sin(t * 6)
    g.append(f"<path d='M40 -520 L{70 + tail:.1f} -400 L{110 + tail:.1f} -410 L72 -528 Z' fill='#2fa36b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for k in (0.35, 0.7):
        g.append(f"<line x1='{lerp(40, 70 + tail, k):.1f}' y1='{lerp(-520, -400, k):.1f}' x2='{lerp(72, 110 + tail, k):.1f}' y2='{lerp(-528, -410, k):.1f}' stroke='#ffd23f' stroke-width='9'/>")
    # cabeza
    g.append(f"<g transform='translate({hx},{hy})'>")
    ear_col = mix(mix("#e8504a", "#ff7a7a", 0.5 + 0.5 * math.sin(t * 7)), SKIN, w)
    for sx in (-1, 1):
        g.append(f"<ellipse cx='{sx * 112}' cy='6' rx='30' ry='40' fill='{ear_col}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<path d='M{sx * 112} -12 q{sx * 12} 18 0 34' stroke='{INK}' stroke-width='5' fill='none' opacity='0.5'/>")
    g.append(f"<circle r='116' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>")
    # pelo
    g.append(f"<path d='M-112 -30 Q-120 -120 -40 -128 Q0 -150 50 -126 Q118 -118 112 -30 Q90 -80 40 -86 Q60 -60 20 -70 Q-20 -96 -60 -70 Q-90 -80 -112 -30 Z' fill='#7a4a2a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-10 -128 Q0 -175 30 -160' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    g.append(f"<path d='M-10 -128 Q0 -175 30 -160' fill='none' stroke='#7a4a2a' stroke-width='7' stroke-linecap='round'/>")
    # ojos (miran hacia las orejeras cuando se fabrican)
    look_x = 12 * seg(t, 2.6, 3.1) * (1 - seg(t, 5.2, 6.6))
    look_y = -6 * seg(t, 5.4, 6.4) * (1 - seg(t, 7.0, 7.4))
    happy = w
    for sx in (-1, 1):
        if happy > 0.5:
            g.append(f"<path d='M{sx * 44 - 24} 0 Q{sx * 44} -30 {sx * 44 + 24} 0' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
        else:
            g.append(f"<g transform='translate({sx * 44},-6) scale(1,{blink})'><ellipse rx='24' ry='30' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                     f"<circle cx='{look_x:.1f}' cy='{look_y + 4:.1f}' r='14' fill='#2a1a14'/><circle cx='{look_x - 5:.1f}' cy='{look_y - 2:.1f}' r='5' fill='#fff'/></g>")
    # cejas preocupadas -> contentas
    for sx in (-1, 1):
        a = lerp(18, -6, w) * sx
        g.append(f"<line x1='{sx * 26}' y1='-52' x2='{sx * 62}' y2='{-52 + a * 0.6:.1f}' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    # nariz y mofletes
    g.append(f"<ellipse cx='0' cy='26' rx='16' ry='12' fill='{mix('#ff8a80', '#f0a47a', w)}' stroke='{INK}' stroke-width='5'/>")
    for sx in (-1, 1):
        g.append(f"<ellipse cx='{sx * 72}' cy='40' rx='20' ry='12' fill='#ff8f8f' opacity='0.6'/>")
    # boca: dientes castañeteando -> gran sonrisa
    if w < 0.5:
        ch = 6 + 6 * abs(math.sin(t * 24)) * sh
        g.append(f"<rect x='-30' y='{62 - ch / 2:.1f}' width='60' height='{ch + 12:.1f}' rx='8' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<line x1='-30' y1='{68:.1f}' x2='30' y2='68' stroke='{INK}' stroke-width='4'/>")
    else:
        g.append(f"<path d='M-46 52 Q0 112 46 52 Z' fill='#b5322a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        g.append(f"<path d='M-34 56 Q0 66 34 56' fill='none' stroke='#fff' stroke-width='9'/>")
    g.append("</g>")
    # líneas de frío junto a las orejas
    if sh > 0.05:
        for sx in (-1, 1):
            for i in range(2):
                ox = sx * (175 + 18 * i + 6 * math.sin(t * 12 + i))
                g.append(f"<path d='M{ox:.1f} {HEAD_DY - 40 + 50 * i} l{sx * 14} 12 l{-sx * 14} 12 l{sx * 14} 12' fill='none' stroke='#5ab8ff' stroke-width='7' stroke-linecap='round' opacity='{sh:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def breath(t):
    """Nubecitas de vaho que salen de la boca."""
    out = []
    hx, hy = head_pos(t)
    for i in range(4):
        ph = (t * 0.8 + i / 4) % 1
        a = (1 - ph) * 0.8 * (1 - 0.6 * warm(t))
        out.append(f"<circle cx='{hx + 50 + ph * 160:.1f}' cy='{hy + 70 - ph * 90:.1f}' r='{14 + ph * 34:.1f}' fill='#ffffff' opacity='{a:.2f}'/>")
    return "".join(out)


def pine(x, y, s, snow):
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<rect x='-14' y='-10' width='28' height='60' fill='#6b4226' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M0 -260 L-70 -150 L-40 -150 L-100 -40 L-55 -40 L-120 50 L120 50 L55 -40 L100 -40 L40 -150 L70 -150 Z' fill='#2f7d4f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M0 -260 L-42 -194 Q0 -180 42 -194 Z M-62 -110 Q0 -92 62 -110 L48 -134 Q0 -122 -48 -134 Z M-92 0 Q0 18 92 0 L78 -22 Q0 -8 -78 -22 Z' fill='{snow}' opacity='0.95'/>"
            "</g>")


def frame(t):
    w = warm(t)
    cold = seg(t, 5.0, 7.2) * (1 - w)
    top = mix(mix(mix("#7fb9e6", "#6a9bd0", cold), "#e89ad0", clamp(2 * w)), "#ffa866", clamp(2 * w - 1))
    mid = mix(mix(mix("#bfe0f7", "#a9cbea", cold), "#f7c0dc", clamp(2 * w)), "#ffd59a", clamp(2 * w - 1))
    low = mix("#eef8ff", "#fff1d6", w)
    hx, hy = head_pos(t)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<linearGradient id='ice' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#bfe8f7', '#ffe3c0', w * 0.6)}'/><stop offset='1' stop-color='{mix('#7ec8e8', '#f7c9a0', w * 0.5)}'/></linearGradient>",
         f"<radialGradient id='heat'><stop offset='0' stop-color='#fff6c8' stop-opacity='{0.95 * w:.3f}'/><stop offset='0.4' stop-color='#ffc24a' stop-opacity='{0.6 * w:.3f}'/><stop offset='1' stop-color='#ff8a3d' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='sun'><stop offset='0' stop-color='#fffbe0'/><stop offset='1' stop-color='#ffe08a' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.16 * seg(t, REVELACION - 0.05, REVELACION + 0.6) - 0.03 * seg(t, 8.6, 10)
    body = []
    # sol de invierno que sale cálido en la revelación
    sun_y = lerp(1150, 860, seg(t, 0, 10) * 0.4 + 0.6 * w)
    body.append(f"<circle cx='240' cy='{sun_y:.0f}' r='{lerp(120, 330, w):.0f}' fill='url(#sun)' opacity='{0.55 + 0.45 * w:.2f}'/>")
    body.append(f"<circle cx='240' cy='{sun_y:.0f}' r='62' fill='{mix('#fff6da', '#ffe27a', w)}' stroke='{mix('#ffffff', '#ffb347', w)}' stroke-width='8'/>")
    # montañas nevadas lejanas
    m1 = mix("#8fb0d6", "#d9a07a", w); m2 = mix("#a9c4e2", "#e6b48a", w)
    body.append(f"<path d='M-20 1240 L160 1010 L300 1130 L470 940 L640 1120 L800 990 L1100 1200 L1100 1300 L-20 1300 Z' fill='{m1}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    body.append(f"<path d='M160 1010 L115 1068 L150 1058 L185 1080 L215 1050 Z M470 940 L420 1000 L460 990 L495 1012 L525 985 Z M800 990 L752 1045 L790 1040 L830 1060 L860 1035 Z' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    body.append(f"<path d='M-20 1300 Q200 1200 480 1270 T1100 1250 L1100 1500 L-20 1500 Z' fill='{m2}' stroke='{INK}' stroke-width='{LW}'/>")
    # orilla nevada con pinos
    snow = mix("#ffffff", "#fff3e2", w)
    body.append(f"<path d='M-20 1380 Q260 1320 540 1370 T1100 1360 L1100 1560 L-20 1560 Z' fill='{snow}' stroke='{INK}' stroke-width='{LW}'/>")
    for px, py, ps in PINES:
        sway = 2 * math.sin(t * 1.5 + px)
        body.append(f"<g transform='rotate({sway:.2f} {px} {py + 50})'>{pine(px, py, ps, snow)}</g>")
    # estanque helado
    body.append(f"<path d='M-20 1520 Q540 1470 1100 1520 L1100 1940 L-20 1940 Z' fill='url(#ice)' stroke='{INK}' stroke-width='{LW}'/>")
    for ix, iy, il in ICE:
        body.append(f"<path d='M{ix:.0f} {iy:.0f} l{il:.0f} {-il * 0.18:.0f}' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.75'/>")
    # estelas del patín
    tr = seg(t, 0, 2.2)
    if tr > 0:
        x2 = lerp(150, 540, tr)
        body.append(f"<path d='M-60 1805 Q{(x2 - 60) / 2:.0f} 1770 {x2:.0f} 1795' fill='none' stroke='#ffffff' stroke-width='7' opacity='0.85'/>")
        body.append(f"<path d='M-60 1835 Q{(x2 - 60) / 2:.0f} 1860 {x2:.0f} 1800' fill='none' stroke='#ffffff' stroke-width='5' opacity='0.6'/>")
    # calor dorado de la revelación
    if w > 0:
        body.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='{lerp(120, 620, w):.0f}' fill='url(#heat)'/>")
        ring = clamp((t - REVELACION) / 0.7)
        if ring < 1:
            body.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='{lerp(140, 560, ring):.0f}' fill='none' stroke='#ffe27a' stroke-width='{lerp(22, 2, ring):.1f}' opacity='{1 - ring:.2f}'/>")
    body.append(breath(t))
    body.append(boy(t))
    # fabricación y vuelo de las orejeras
    wire_k = seg(t, 2.6, 3.7)
    fur_k = seg(t, 3.7, 4.7)
    fly = seg(t, 5.0, REVELACION - 0.05)
    if wire_k > 0:
        ax = lerp(ASM[0], hx, fly) + 30 * math.sin(math.pi * fly) * math.sin(t * 9)
        ay = lerp(ASM[1], hy, fly) - 180 * math.sin(math.pi * fly) + 8 * math.sin(t * 3) * (1 - fly)
        sc = lerp(0.85, 1.0, fly) * S
        rot = 10 * math.sin(t * 4) * (1 - fly)
        if fly < 1 and fur_k < 1:
            # chispas de fabricación
            for i in range(6):
                a = t * 5 + i
                body.append(f"<circle cx='{ax + 150 * math.cos(a):.0f}' cy='{ay - 70 + 110 * math.sin(a):.0f}' r='7' fill='#fff7b0' opacity='0.8'/>")
        body.append(f"<g transform='rotate({rot:.1f} {ax:.1f} {ay:.1f})'>{earmuffs(ax, ay, sc, wire_k, fur_k)}</g>")
        # aguja e hilo que cosen las almohadillas
        if 3.5 < t < 4.9:
            k = (t - 3.5) / 1.4
            side = -1 if k < 0.5 else 1
            ph = (k * 2) % 1
            nx = ax + side * 126 * sc + 70 * math.cos(ph * 6.283)
            ny = ay + 80 * math.sin(ph * 6.283)
            body.append(f"<path d='M{ax + side * 126 * sc:.0f} {ay:.0f} Q{(nx + ax) / 2:.0f} {ny - 60:.0f} {nx:.0f} {ny:.0f}' fill='none' stroke='#e8504a' stroke-width='5'/>")
            body.append(f"<g transform='translate({nx:.0f},{ny:.0f}) rotate({ph * 360:.0f})'><path d='M-40 0 L36 -5 L44 0 L36 5 Z' fill='#dfe6ee' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/><circle cx='-30' cy='0' r='4' fill='{INK}'/></g>")
    # chispas y corazones de calor
    if w > 0:
        for a, rr, sz in SPARK:
            k = clamp((t - REVELACION) / 1.4)
            r2 = rr * (0.4 + 0.9 * k)
            sx = hx + r2 * math.cos(a + t * 0.6); sy = hy + r2 * math.sin(a + t * 0.6)
            op = 0.9 * (0.6 + 0.4 * math.sin(t * 6 + a))
            body.append(f"<path d='M{sx:.0f} {sy - sz:.0f} L{sx + sz * 0.3:.0f} {sy - sz * 0.3:.0f} L{sx + sz:.0f} {sy:.0f} L{sx + sz * 0.3:.0f} {sy + sz * 0.3:.0f} L{sx:.0f} {sy + sz:.0f} L{sx - sz * 0.3:.0f} {sy + sz * 0.3:.0f} L{sx - sz:.0f} {sy:.0f} L{sx - sz * 0.3:.0f} {sy - sz * 0.3:.0f} Z' fill='#fff3a0' stroke='#ffb347' stroke-width='3' opacity='{op:.2f}'/>")
    s.append(f"<g transform='translate({hx:.1f},{hy:.1f}) scale({z:.4f}) translate({-hx:.1f},{-hy:.1f})'>{''.join(body)}</g>")
    # copos de nieve (delante, menos tras la revelación)
    for fx, fy, fr, sp, ph in FLAKES:
        yy = (fy + t * sp) % (H + 40) - 20
        xx = fx + 24 * math.sin(t * 1.3 + ph)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{fr:.1f}' fill='#ffffff' opacity='{0.85 - 0.35 * w:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
