"""Matusalén, el pino longevo de las White Mountains (California): más de 4.800 años.

Un pino retorcido con cara de abuelo sabio vive en una ladera de roca blanca. El tiempo se acelera:
el Sol y la Luna giran, llegan y se van las nevadas y, a lo lejos, se levantan las pirámides.
En la REVELACION llega un atardecer dorado con halo y rayos y la cámara se acerca al árbol.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 6.8   # halo dorado y zoom al pino: golpe musical
MUSICA = 2

rng = np.random.default_rng(29)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1150), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(80)]
SNOW = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(5, 11), rng.uniform(120, 260), rng.uniform(0, 6.28)) for _ in range(70)]
SPARK = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(0, 6.28), rng.uniform(6, 14)) for _ in range(34)]
TX, TY = 540, 1730   # pie del tronco


def tiempo(t):
    """0 -> 1 mientras el tiempo corre deprisa (2,2-6,8 s)."""
    return seg(t, 2.2, 6.8)


def sol_ang(t):
    th0, th1 = 1.25, 2 * math.pi * 3 + 2.72
    th = lerp(th0, th1, tiempo(t)) + 0.02 * t
    return th


def luz(t):
    """1 = día pleno, 0 = noche."""
    s = math.sin(sol_ang(t))
    return clamp(0.45 + s * 1.4)


def nieve(t):
    f = tiempo(t)
    return clamp((0.5 - 0.5 * math.cos(2 * math.pi * 2 * f)) * 1.3) if 0 < f < 1 else 0.0


def cielo(t, rev):
    d = luz(t)
    top = mix(mix("#141b45", "#5fb4ec", d), "#f08a4b", rev * 0.85)
    mid = mix(mix("#27336b", "#9fd6f5", d), "#f7b25e", rev * 0.85)
    low = mix(mix("#3b4a86", "#dff3fb", d), "#ffe1a0", rev * 0.85)
    s = [f"<defs><linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
         f"<radialGradient id='sunglow'><stop offset='0' stop-color='#fff6cf' stop-opacity='0.85'/><stop offset='1' stop-color='#ffd27a' stop-opacity='0'/></radialGradient>"
         f"<radialGradient id='aura'><stop offset='0' stop-color='#fff4c2' stop-opacity='{0.95*rev:.3f}'/>"
         f"<stop offset='0.45' stop-color='#ffd25a' stop-opacity='{0.6*rev:.3f}'/><stop offset='1' stop-color='#ff9a3c' stop-opacity='0'/></radialGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # estrellas de noche
    for sx, sy, sr, ph in STARS:
        a = (1 - d) * (1 - rev) * (0.6 + 0.4 * math.sin(t * 4 + ph))
        if a > 0.03:
            s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    th = sol_ang(t)
    cx, cy, R = 540, 1260, 600
    sx, sy = cx - R * math.cos(th), cy - R * math.sin(th)
    if math.sin(th) > -0.15:
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='190' fill='url(#sunglow)'/>")
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='72' fill='{mix('#fff1a8', '#ffb347', rev)}' stroke='{INK}' stroke-width='7'/>")
    mx, my = cx + R * math.cos(th), cy + R * math.sin(th)
    if -math.sin(th) > -0.15:
        s.append(f"<circle cx='{mx:.0f}' cy='{my:.0f}' r='56' fill='#f3f1e4' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{mx - 16:.0f}' cy='{my - 10:.0f}' r='11' fill='#d6d2bf'/><circle cx='{mx + 18:.0f}' cy='{my + 14:.0f}' r='8' fill='#d6d2bf'/>")
    # nubes tranquilas
    for i, (y0, sc, v) in enumerate([(430, 1.25, 26), (720, 0.95, 40), (900, 0.8, 55)]):
        x0 = (i * 430 + t * v * (1 + 2.5 * tiempo(t) * (1 - tiempo(t)) * 4)) % 1500 - 300
        col = mix(mix("#6d78a8", "#ffffff", d), "#ffd9b0", rev)
        s.append(f"<g transform='translate({x0:.0f},{y0}) scale({sc})'>"
                 f"<path d='M0 60 Q10 10 70 20 Q100 -25 160 10 Q215 -10 240 40 Q280 45 270 70 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    return "".join(s), d


def piramide(x, y, hw, h, k, d):
    if k <= 0.01:
        return ""
    top_hw = hw * (1 - k)
    yy = y - h * k
    col = mix("#8a7a66", "#efc77f", d); sombra = mix("#6d5f50", "#c99a55", d)
    if k > 0.98:
        pts = f"{x - hw:.0f},{y} {x + hw:.0f},{y} {x:.0f},{y - h:.0f}"
        sh = f"{x:.0f},{y} {x + hw:.0f},{y} {x:.0f},{y - h:.0f}"
    else:
        pts = f"{x - hw:.0f},{y} {x + hw:.0f},{y} {x + top_hw:.0f},{yy:.0f} {x - top_hw:.0f},{yy:.0f}"
        sh = f"{x:.0f},{y} {x + hw:.0f},{y} {x + top_hw:.0f},{yy:.0f} {x:.0f},{yy:.0f}"
    return (f"<polygon points='{pts}' fill='{col}'/><polygon points='{sh}' fill='{sombra}'/>"
            f"<polygon points='{pts}' fill='none' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")


def paisaje(t, d, rev):
    s = []
    k = lambda c1, c2: mix(mix(c1, c2, d), "#e9a070", rev * 0.35)
    # cordilleras lejanas
    s.append(f"<path d='M0 1330 L120 1230 L230 1280 L470 1090 L620 1210 L760 1130 L1080 1300 L1080 1500 L0 1500 Z' "
             f"fill='{k('#3a3a68', '#8c86b8')}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M470 1090 L420 1132 L452 1128 L475 1150 L500 1122 L530 1138 Z' fill='#f6f7ff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    s.append(f"<path d='M760 1130 L722 1156 L748 1156 L770 1172 L800 1152 Z' fill='#f6f7ff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # llanura de arena con pirámides (se levantan mientras pasa el tiempo)
    s.append(f"<path d='M0 1360 Q300 1330 600 1355 T1080 1345 L1080 1620 L0 1620 Z' fill='{k('#6a5a6a', '#ecd29a')}' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (px, hw, h) in enumerate([(930, 120, 140), (1060, 80, 96), (790, 60, 72)]):
        kk = seg(t, 4.5 + i * 0.4, 5.8 + i * 0.4)
        s.append(piramide(px, 1500, hw, h, kk, clamp(d + rev)))
    # ladera de roca blanca (dolomita) donde vive el pino
    w = nieve(t)
    suelo = mix(k('#8d8a9c', '#ece5d3'), "#ffffff", w * 0.7)
    s.append(f"<path d='M0 1600 Q300 1540 560 1600 T1080 1580 L1080 1920 L0 1920 Z' fill='{suelo}' stroke='{INK}' stroke-width='{LW}'/>")
    for rx, ry, rr in [(130, 1760, 52), (900, 1700, 44), (980, 1860, 66), (250, 1890, 40), (760, 1880, 30)]:
        s.append(f"<ellipse cx='{rx}' cy='{ry}' rx='{rr}' ry='{rr*0.62:.0f}' fill='{mix(k('#6f6c80', '#cfc6b2'), '#ffffff', w*0.6)}' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<path d='M{rx - rr*0.5:.0f} {ry - rr*0.2:.0f} q{rr*0.3:.0f} -{rr*0.25:.0f} {rr*0.6:.0f} 0' fill='none' stroke='{INK}' stroke-width='4' opacity='0.5'/>")
    return "".join(s)


def ramas(sway):
    """(x1,y1,cx,cy,x2,y2,grosor) en coordenadas locales (pie del tronco = 0,0)."""
    return [(-30, -420, -150, -470, -250, -560, 42),
            (40, -460, 150, -520, 230, -640, 40),
            (-10, -520, -40, -640, -70, -740, 38),
            (60, -330, 170, -340, 240, -420, 30),
            (-60, -300, -170, -310, -250, -380, 28)]


def cepillo(cx, cy, rx, ry, col, sw):
    """Racimo de agujas cortas en forma de cepillo (borde con pinchos)."""
    pts = []
    n = 34
    for i in range(n):
        a = 2 * math.pi * i / n
        r = 1.0 if i % 2 == 0 else 0.8
        pts.append(f"{cx + rx * r * math.cos(a):.1f},{cy + ry * r * math.sin(a):.1f}")
    st = f" stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'" if sw else ""
    return f"<polygon points='{' '.join(pts)}' fill='{col}'{st}/>"


def pino(t, rev):
    w = nieve(t)
    sc = 0.88 + 0.12 * min(1.0, rebote(t, 0, 0.9)) if t < 0.9 else 1.0
    sway = 2.2 * math.sin(t * 1.7) + 1.2 * math.sin(t * 3.3)
    g = [f"<g transform='translate({TX},{TY}) scale({sc:.3f}) rotate({sway * 0.25:.2f})'>"]
    g.append("<ellipse cx='0' cy='22' rx='230' ry='28' fill='#000' opacity='0.2'/>")
    # raíces
    for d_ in ("M-40 -10 Q-140 0 -200 30", "M40 -10 Q150 -4 215 28", "M-10 0 Q-60 20 -90 40"):
        g.append(f"<path d='{d_}' fill='none' stroke='{INK}' stroke-width='40' stroke-linecap='round'/>"
                 f"<path d='{d_}' fill='none' stroke='#b8874f' stroke-width='24' stroke-linecap='round'/>")
    # ramas (detrás del tronco)
    puntas = []
    for x1, y1, cx, cy, x2, y2, gr in ramas(sway):
        x2s = x2 + sway * (abs(y2) / 300)
        p = f"M{x1} {y1} Q{cx} {cy} {x2s:.1f} {y2}"
        g.append(f"<path d='{p}' fill='none' stroke='{INK}' stroke-width='{gr + 16}' stroke-linecap='round'/>"
                 f"<path d='{p}' fill='none' stroke='#cfa86a' stroke-width='{gr}' stroke-linecap='round'/>")
        puntas.append((x2s, y2, math.degrees(math.atan2(y2 - cy, x2s - cx))))
    # tronco retorcido: madera muerta plateada-dorada con una franja de corteza viva
    tronco = ("M-120 0 C-90 -80 -150 -160 -95 -260 C-50 -340 -110 -420 -60 -520 C-30 -580 20 -590 50 -540 "
              "C95 -460 40 -380 85 -290 C125 -200 70 -110 125 0 Z")
    g.append(f"<path d='{tronco}' fill='#d8b47a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("<path d='M10 0 C40 -90 -20 -170 30 -270 C70 -350 20 -430 55 -520 C80 -470 50 -400 85 -300 C120 -200 70 -110 115 0 Z' fill='#8e4a2b'/>")
    for d_ in ("M-80 -40 C-60 -120 -110 -190 -70 -270", "M-40 -300 C-80 -380 -30 -440 -40 -500",
               "M-100 -120 C-90 -160 -110 -190 -95 -220", "M60 -60 C80 -130 50 -170 70 -230"):
        g.append(f"<path d='{d_}' fill='none' stroke='#9c7646' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='{tronco}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # follaje en "cepillo": racimos cilíndricos de agujas cortas en las puntas
    for x2, y2, ang in puntas + [(-20, -580, -90)]:
        g.append(f"<g transform='translate({x2:.1f},{y2}) rotate({ang + 90:.1f})'>")
        for j, (ox, oy) in enumerate([(-50, 10), (50, 10), (0, -30)]):
            g.append(cepillo(ox, oy, 50, 82, '#2f6b3a', 7))
            g.append(cepillo(ox - 6, oy - 10, 30, 56, '#4f9a55', 0))
            if w > 0.02:
                g.append(f"<path d='M{ox - 44} {oy - 40} Q{ox} {oy - 104} {ox + 44} {oy - 40} Q{ox} {oy - 58} {ox - 44} {oy - 40} Z' fill='#ffffff' opacity='{w:.2f}' stroke='{INK}' stroke-width='4' stroke-opacity='{w:.2f}'/>")
        g.append("</g>")
    # cara de abuelo sabio
    fy = -330
    blink = 0.12 if ((t + 0.4) % 2.9) < 0.13 or (rev > 0 and 0.0 < t - REVELACION < 0.1) else 1.0
    big = 1 + 0.18 * rev
    for ex in (-48, 42):
        g.append(f"<ellipse cx='{ex}' cy='{fy}' rx='{30*big:.1f}' ry='{34*big*blink:.1f}' fill='#fffdf4' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + 5}' cy='{fy + 4}' r='{15*big:.1f}' fill='{INK}'/><circle cx='{ex}' cy='{fy - 4}' r='6' fill='#fff'/>")
    # cejas pobladas (como líquenes plateados)
    lift = 12 * rev
    g.append(f"<path d='M-88 {fy - 44 - lift:.0f} Q-50 {fy - 70 - lift:.0f} -14 {fy - 46 - lift:.0f}' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round'/>"
             f"<path d='M-88 {fy - 44 - lift:.0f} Q-50 {fy - 70 - lift:.0f} -14 {fy - 46 - lift:.0f}' fill='none' stroke='#eeeee6' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<path d='M10 {fy - 46 - lift:.0f} Q46 {fy - 70 - lift:.0f} 80 {fy - 44 - lift:.0f}' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round'/>"
             f"<path d='M10 {fy - 46 - lift:.0f} Q46 {fy - 70 - lift:.0f} 80 {fy - 44 - lift:.0f}' fill='none' stroke='#eeeee6' stroke-width='10' stroke-linecap='round'/>")
    smile = 10 + 22 * rev
    g.append(f"<path d='M-36 {fy + 56} Q-2 {fy + 56 + smile:.0f} 34 {fy + 56}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='-80' cy='{fy + 40}' rx='16' ry='9' fill='#e98a6a' opacity='0.55'/><ellipse cx='76' cy='{fy + 40}' rx='16' ry='9' fill='#e98a6a' opacity='0.55'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.7)
    fondo, d = cielo(t, rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>", fondo]
    escena = [paisaje(t, d, rev)]
    # halo dorado y rayos en la revelación
    if rev > 0:
        escena.append(f"<circle cx='{TX}' cy='{TY - 380}' r='{lerp(150, 620, rev):.0f}' fill='url(#aura)'/>")
        rot = (t - REVELACION) * 18
        rays = "".join(f"<path d='M0 0 L{560*math.cos(math.radians(a - 5)):.0f} {560*math.sin(math.radians(a - 5)):.0f} "
                       f"L{560*math.cos(math.radians(a + 5)):.0f} {560*math.sin(math.radians(a + 5)):.0f} Z' fill='#fff2b0'/>"
                       for a in range(0, 360, 30))
        escena.append(f"<g transform='translate({TX},{TY - 380}) rotate({rot:.1f})' opacity='{0.35*rev:.2f}'>{rays}</g>")
    escena.append(pino(t, rev))
    # chispas doradas
    if rev > 0:
        for ux, uy, ph, r in SPARK:
            a = rev * (0.5 + 0.5 * math.sin(t * 6 + ph))
            px = TX + ux * 380; py = TY - 120 - ((uy * 700 + (t - REVELACION) * 120) % 760)
            escena.append(f"<path d='M{px:.0f} {py - r:.0f} L{px + r*0.3:.0f} {py:.0f} L{px:.0f} {py + r:.0f} L{px - r*0.3:.0f} {py:.0f} Z' fill='#fff6b8' opacity='{a:.2f}'/>")
    z = 1 + 0.24 * seg(t, REVELACION, REVELACION + 1.1)
    s.append(zoom(TX, TY - 340, z, "".join(escena)))
    # copos de nieve en los inviernos
    w = nieve(t)
    if w > 0.02:
        for x0, y0, r, v, ph in SNOW:
            yy = (y0 + t * v) % H
            s.append(f"<circle cx='{x0 + 18*math.sin(t*2 + ph):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fff' opacity='{0.85*w:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
