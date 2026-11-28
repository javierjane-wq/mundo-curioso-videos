"""Los dedos arrugados en la bañera: no es el agua, son los nervios.

Una mano sale de la espuma de una bañera; con el rato las yemas se arrugan. En la revelación
el baño se oscurece y la mano se ve "por dentro": los nervios brillan, mandan señales y los
vasos sanguíneos se estrechan (por eso la piel de las yemas se pliega).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.4    # la mano se ve por dentro: nervios brillantes
MUSICA = 5

rng = np.random.default_rng(28)
FOAM = []
for i in range(34):
    x = 30 + i * 31 + rng.uniform(-10, 10)
    FOAM.append((x, 1440 + rng.uniform(-30, 20), rng.uniform(38, 70), rng.uniform(0, 6.28)))
FOAM_TOP = [(rng.uniform(80, 1000), rng.uniform(1385, 1420), rng.uniform(26, 46), rng.uniform(0, 6.28)) for _ in range(14)]
BUBBLES = [(rng.uniform(60, 1020), rng.uniform(10, 26), rng.uniform(40, 90), rng.uniform(0, 5)) for _ in range(22)]
SKIN = "#ffc9a3"
SKIN_D = "#e9a27c"

# dedos: (x de la base, ancho, largo, ángulo)
FINGERS = [(-92, 50, 135, -14), (-32, 56, 180, -5), (30, 58, 195, 2), (90, 56, 170, 10)]
BASE_Y = -250


def finger_ang(i, t):
    bx, w, L, a = FINGERS[i]
    return a + 2.5 * math.sin(t * 2.2 + i * 0.9) * (1 - 0.5 * seg(t, 7.3, 8))


def hand_shapes(t, extra=""):
    """Formas de la mano (sin estilo) en coordenadas locales: origen en la muñeca."""
    out = []
    for i, (bx, w, L, a) in enumerate(FINGERS):
        ang = finger_ang(i, t)
        out.append(f"<rect x='{bx - w / 2}' y='{BASE_Y - L}' width='{w}' height='{L + 60}' rx='{w / 2}' "
                   f"transform='rotate({ang:.2f} {bx} {BASE_Y})' {extra}/>")
    th = 38 + 4 * math.sin(t * 1.7)
    out.append(f"<rect x='68' y='-270' width='64' height='175' rx='32' transform='rotate({th:.2f} 100 -110)' {extra}/>")
    out.append(f"<rect x='-125' y='-290' width='245' height='250' rx='80' {extra}/>")
    out.append(f"<rect x='-88' y='-90' width='170' height='260' rx='30' {extra}/>")
    return "".join(out)


def wavy(x1, x2, y, amp, n):
    step = (x2 - x1) / n
    d = f"M{x1:.1f} {y:.1f}"
    for k in range(n):
        xa = x1 + step * (k + 0.5); xb = x1 + step * (k + 1)
        d += f" Q{xa:.1f} {y + (amp if k % 2 == 0 else -amp):.1f} {xb:.1f} {y:.1f}"
    return d


def hand(t):
    rise = seg(t, 0, 1.6)
    y0 = 1500 + lerp(300, 0, rise)
    sway = 3 * math.sin(t * 1.5)
    wr = seg(t, 2.6, 6.0)                 # arrugas
    xr = seg(t, 7.25, 7.85)               # rayos X
    vess = lerp(16, 6, seg(t, 7.5, 8.15))  # vasos que se estrechan
    g = [f"<g transform='translate(540,{y0:.1f}) rotate({sway:.2f}) scale(1.2)'>"]
    # silueta: contorno grueso debajo y relleno encima
    g.append(f"<g fill='{INK}' stroke='{INK}' stroke-width='{LW * 2}' stroke-linejoin='round'>{hand_shapes(t)}</g>")
    skin = mix(SKIN, "#f3d2c2", 0.35 * wr)
    g.append(f"<g fill='{skin}'>{hand_shapes(t)}</g>")
    # sombra suave en el canto de la palma
    g.append(f"<path d='M-120 -200 Q-130 -100 -86 -60 L-86 160 L-60 160 L-60 -60 Q-100 -110 -96 -200 Z' fill='{SKIN_D}' opacity='0.45'/>")
    # líneas de la palma
    pl = mix(SKIN_D, "#c97f5c", 0.3)
    g.append(f"<path d='M-110 -205 Q-20 -175 80 -228' fill='none' stroke='{pl}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M-112 -160 Q-10 -150 50 -120' fill='none' stroke='{pl}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M70 -170 Q10 -110 -10 -60' fill='none' stroke='{pl}' stroke-width='6' stroke-linecap='round'/>")
    # dedos: pliegues de las falanges, arrugas de las yemas
    for i, (bx, w, L, a) in enumerate(FINGERS):
        ang = finger_ang(i, t)
        tip = BASE_Y - L
        f = [f"<g transform='rotate({ang:.2f} {bx} {BASE_Y})'>"]
        for frac in (0.36, 0.68):
            yy = tip + L * frac
            f.append(f"<path d='M{bx - w * 0.32:.1f} {yy:.1f} Q{bx:.1f} {yy + 6:.1f} {bx + w * 0.32:.1f} {yy:.1f}' fill='none' "
                     f"stroke='{pl}' stroke-width='5' stroke-linecap='round'/>")
        if wr > 0.01:
            # yema más pálida y llena de arrugas
            f.append(f"<ellipse cx='{bx}' cy='{tip + L * 0.17:.1f}' rx='{w * 0.42:.1f}' ry='{L * 0.15:.1f}' fill='#f6e3dc' opacity='{0.7 * wr:.2f}'/>")
            nlin = 5
            for k in range(nlin):
                yy = tip + 16 + k * (L * 0.29 - 16) / (nlin - 1)
                half = w * 0.36 * (0.75 if k == 0 else 1)
                amp = 5 * wr
                f.append(f"<path d='{wavy(bx - half, bx + half, yy, amp, 4)}' fill='none' stroke='#b9735a' "
                         f"stroke-width='4.5' stroke-linecap='round' opacity='{wr:.2f}'/>")
        f.append("</g>")
        g.append("".join(f))
    # gotas que caen de las yemas (al salir del agua)
    for i, (bx, w, L, a) in enumerate(FINGERS):
        per = 1.4 + 0.2 * i
        tau = (t - 1.0 - i * 0.35) % per
        if 1.0 < t < 6.5 and tau < 0.9:
            ang = math.radians(finger_ang(i, t))
            tx = bx + math.sin(ang) * (L + 30); ty = BASE_Y - math.cos(ang) * (L + 30) + 40
            # nace en el lateral del dedo y cae
            dy = 0.5 * 1600 * tau * tau
            dx = tx + (w / 2 + 2) * (1 if i % 2 else -1)
            if ty + dy < 120:
                g.append(f"<path d='M{dx:.1f} {ty + dy - 14:.1f} Q{dx + 9:.1f} {ty + dy + 4:.1f} {dx:.1f} {ty + dy + 8:.1f} "
                         f"Q{dx - 9:.1f} {ty + dy + 4:.1f} {dx:.1f} {ty + dy - 14:.1f} Z' fill='#8fdcff' stroke='{INK}' stroke-width='4'/>")
    # rayos X: la mano por dentro
    if xr > 0.01:
        g.append(f"<g clip-path='url(#handclip)'>")
        g.append(f"<rect x='-400' y='-600' width='800' height='900' fill='#2a6fd6' opacity='{0.82 * xr:.2f}'/>")
        inner = []
        # palma: vasos (rojo) y nervios (amarillo) desde la muñeca hasta la base de cada dedo
        for i, (bx, w, L, a) in enumerate(FINGERS):
            inner.append(("v", f"M{-30 + i * 18} 170 Q{bx * 0.5 - 8:.1f} -120 {bx - 9} {BASE_Y + 20}"))
            inner.append(("n", f"M{-20 + i * 18} 170 Q{bx * 0.5 + 8:.1f} -120 {bx + 9} {BASE_Y + 20}"))
        inner.append(("v", "M40 170 Q70 -60 150 -170"))
        inner.append(("n", "M52 170 Q90 -40 165 -150"))
        for kind, d in inner:
            if kind == "v":
                g.append(f"<path d='{d}' fill='none' stroke='#ff4d6d' stroke-width='{vess:.1f}' stroke-linecap='round' opacity='{xr:.2f}'/>")
            else:
                g.append(f"<path d='{d}' fill='none' stroke='#fff3a0' stroke-width='18' stroke-linecap='round' opacity='{0.35 * xr:.2f}'/>"
                         f"<path d='{d}' fill='none' stroke='#ffe14d' stroke-width='7' stroke-linecap='round' opacity='{xr:.2f}'/>")
        for i, (bx, w, L, a) in enumerate(FINGERS):
            ang = finger_ang(i, t)
            tip = BASE_Y - L
            g.append(f"<g transform='rotate({ang:.2f} {bx} {BASE_Y})' opacity='{xr:.2f}'>"
                     f"<path d='M{bx - 9} {BASE_Y + 20} L{bx - 9} {tip + 26}' stroke='#ff4d6d' stroke-width='{vess:.1f}' stroke-linecap='round'/>"
                     f"<path d='M{bx + 9} {BASE_Y + 20} L{bx + 9} {tip + 22}' stroke='#fff3a0' stroke-width='18' stroke-linecap='round' opacity='0.35'/>"
                     f"<path d='M{bx + 9} {BASE_Y + 20} L{bx + 9} {tip + 22}' stroke='#ffe14d' stroke-width='7' stroke-linecap='round'/>")
            # señales que suben por el nervio
            for k in range(2):
                p = ((t - 7.3) * 1.3 + k * 0.5 + i * 0.13) % 1.0
                py = lerp(BASE_Y + 20, tip + 22, p)
                g.append(f"<circle cx='{bx + 9}' cy='{py:.1f}' r='11' fill='#ffffff' stroke='#ffe14d' stroke-width='5'/>")
            g.append("</g>")
        g.append("</g>")
    g.append("</g>")
    clip = f"<clipPath id='handclip'>{hand_shapes(t)}</clipPath>"
    return "".join(g), clip


def duck(t):
    x = 205 + 18 * math.sin(t * 0.9)
    y = 1372 + 8 * math.sin(t * 2.6)
    rot = 5 * math.sin(t * 2.6 + 0.8)
    blink = 0.15 if (t % 2.7) < 0.12 else 1.0
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f})'>"
            f"<path d='M-95 10 Q-110 -40 -80 -30 Q-40 -20 -20 -10 L60 -10 Q95 0 85 40 Q60 75 -10 75 Q-90 75 -95 10 Z' "
            f"fill='#ffd23f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-40 20 Q-5 50 35 18' fill='none' stroke='#e8a915' stroke-width='7' stroke-linecap='round'/>"
            f"<circle cx='30' cy='-50' r='52' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M74 -48 Q118 -50 112 -32 Q100 -20 74 -26 Z' fill='#ff8a3d' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<g transform='translate(46,-62) scale(1,{blink})'><circle r='12' fill='{INK}'/><circle cx='-4' cy='-4' r='4' fill='#fff'/></g>"
            f"<circle cx='22' cy='-30' r='10' fill='#ffb3a0' opacity='0.7'/></g>")


def frame(t):
    dark = seg(t, 7.25, 7.85)
    z = 1 + 0.22 * seg(t, 7.3, 8.15)
    wall1 = mix("#d8f3f6", "#1b2a55", dark); wall2 = mix("#b6e4ec", "#14204a", dark)
    grout = mix("#9fd2dc", "#2b3f78", dark)
    hand_svg, clip = hand(t)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall1}'/>"
            f"<stop offset='1' stop-color='{wall2}'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0' stop-color='#bff3ff' stop-opacity='{0.9 * dark:.2f}'/>"
            f"<stop offset='0.45' stop-color='#4fc3ff' stop-opacity='{0.55 * dark:.2f}'/>"
            f"<stop offset='1' stop-color='#1b2a55' stop-opacity='0'/></radialGradient>" + clip)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    sc = []
    # azulejos
    for yy in range(120, 1560, 120):
        sc.append(f"<line x1='0' y1='{yy}' x2='{W}' y2='{yy}' stroke='{grout}' stroke-width='5'/>")
    for xx in range(60, W, 120):
        sc.append(f"<line x1='{xx}' y1='0' x2='{xx}' y2='1560' stroke='{grout}' stroke-width='5'/>")
    # cenefa de azulejos
    sc.append(f"<rect x='0' y='1080' width='{W}' height='60' fill='{mix('#7cc9d6', '#24356b', dark)}' stroke='{INK}' stroke-width='6'/>")
    for xx in range(0, W + 60, 60):
        sc.append(f"<rect x='{xx + 18}' y='1098' width='24' height='24' rx='4' transform='rotate(45 {xx + 30} 1110)' "
                  f"fill='{mix('#fff6c9', '#3d5aa0', dark)}' stroke='{INK}' stroke-width='4'/>")
    # halo de la revelación
    if dark > 0.01:
        sc.append(f"<circle cx='540' cy='1180' r='{lerp(200, 640, dark):.0f}' fill='url(#glow)'/>")
        for k in range(12):
            a = math.radians(k * 30 + t * 20)
            r1, r2 = 300, lerp(320, 700, dark)
            sc.append(f"<line x1='{540 + r1 * math.cos(a):.0f}' y1='{1180 + r1 * math.sin(a):.0f}' x2='{540 + r2 * math.cos(a):.0f}' "
                      f"y2='{1180 + r2 * math.sin(a):.0f}' stroke='#9fe8ff' stroke-width='14' stroke-linecap='round' opacity='{0.35 * dark:.2f}'/>")
    sc.append("<g transform='translate(0,60)'>")
    # grifo a la derecha
    chrome = mix("#c9d3de", "#6f7ea8", dark)
    sc.append(f"<rect x='955' y='1235' width='125' height='42' rx='12' fill='{chrome}' stroke='{INK}' stroke-width='{LW}'/>"
              f"<path d='M960 1256 Q900 1256 900 1300 L900 1330' fill='none' stroke='{INK}' stroke-width='52' stroke-linecap='round'/>"
              f"<path d='M960 1256 Q900 1256 900 1300 L900 1330' fill='none' stroke='{chrome}' stroke-width='34' stroke-linecap='round'/>"
              f"<rect x='1000' y='1200' width='34' height='40' rx='8' fill='#ff6b6b' stroke='{INK}' stroke-width='6'/>")
    tau = t % 1.1
    if tau < 0.6:
        dy = 1350 + 0.5 * 900 * tau * tau
        sc.append(f"<ellipse cx='900' cy='{dy:.1f}' rx='9' ry='13' fill='#8fdcff' stroke='{INK}' stroke-width='4'/>")
    sc.append('</g>')
    # vapor
    for k in range(4):
        ph = (t * 0.22 + k * 0.25) % 1.0
        x0 = 170 + k * 240 + 30 * math.sin(t + k)
        y0 = lerp(1330, 950, ph)
        op = 0.35 * math.sin(math.pi * ph) * (1 - 0.6 * dark)
        sc.append(f"<path d='M{x0:.0f} {y0:.0f} q-40 -60 0 -120 q40 -60 0 -120' fill='none' stroke='#ffffff' stroke-width='22' "
                  f"stroke-linecap='round' opacity='{op:.2f}'/>")
    # mano (detrás de la espuma)
    sc.append(hand_svg)
    sc.append("<g transform='translate(0,60)'>")
    # pared delantera de la bañera
    tub = mix("#fdfcf8", "#9fb0d8", dark)
    sc.append(f"<path d='M-20 1450 L1100 1450 L1100 1940 L-20 1940 Z' fill='{tub}' stroke='{INK}' stroke-width='{LW}'/>")
    sc.append(f"<rect x='-20' y='1440' width='1120' height='54' rx='26' fill='{mix('#ffffff', '#b8c6ea', dark)}' stroke='{INK}' stroke-width='{LW}'/>")
    sc.append(f"<path d='M40 1560 L1040 1560' stroke='{mix('#e4ecf3', '#8899c8', dark)}' stroke-width='16' stroke-linecap='round'/>")
    sc.append(f"<path d='M120 1700 Q540 1760 960 1700' fill='none' stroke='{mix('#e4ecf3', '#8899c8', dark)}' stroke-width='12' stroke-linecap='round'/>")
    # espuma
    foam = mix("#ffffff", "#cfe0ff", dark); foam_s = mix("#d5eef8", "#8fa6e0", dark)
    for x, y, r, ph in FOAM + FOAM_TOP:
        rr = r * (1 + 0.05 * math.sin(t * 3 + ph))
        sc.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{rr:.1f}' fill='{foam}' stroke='{INK}' stroke-width='6'/>")
    for x, y, r, ph in FOAM + FOAM_TOP:
        rr = r * (1 + 0.05 * math.sin(t * 3 + ph))
        sc.append(f"<circle cx='{x + rr * 0.15:.0f}' cy='{y + rr * 0.2:.0f}' r='{rr * 0.75:.1f}' fill='{foam}'/>"
                  f"<circle cx='{x - rr * 0.35:.0f}' cy='{y - rr * 0.35:.0f}' r='{rr * 0.18:.1f}' fill='#ffffff' opacity='0.9'/>"
                  f"<path d='M{x - rr * 0.55:.0f} {y + rr * 0.45:.0f} Q{x:.0f} {y + rr * 0.8:.0f} {x + rr * 0.55:.0f} {y + rr * 0.45:.0f}' "
                  f"fill='none' stroke='{foam_s}' stroke-width='6' stroke-linecap='round'/>")
    sc.append(duck(t))
    sc.append('</g>')
    # burbujas sueltas
    for bx, br, sp, ph in BUBBLES:
        p = ((t + ph) * sp / 500) % 1.0
        yy = lerp(1460, 1000, p)
        xx = bx + 25 * math.sin(t * 2 + ph * 3)
        op = 1 - p
        sc.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{br:.0f}' fill='#e8fbff' fill-opacity='0.35' stroke='{mix('#5bb7d6', '#bfefff', dark)}' "
                  f"stroke-width='4' opacity='{op:.2f}'/><circle cx='{xx - br * 0.35:.0f}' cy='{yy - br * 0.35:.0f}' r='{br * 0.22:.1f}' "
                  f"fill='#fff' opacity='{op:.2f}'/>")
    s.append(zoom(540, 1150, z, "".join(sc)))
    s.append("</svg>")
    return "".join(s)
