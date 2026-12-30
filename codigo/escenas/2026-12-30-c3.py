"""2026-12-30-c3 · Récords: el arcoíris más duradero, 8 h 58 min (Taipéi, 30-11-2017).

Récord Guinness «Longest lasting rainbow observation»: 8 horas y 58 minutos, el 30 de noviembre de
2017 en Yangmingshan (Taipéi, Taiwán), observado por profesores y alumnos del departamento de Ciencias
Atmosféricas de la Universidad de Cultura China; hay fotos desde las 06:57 hasta las 15:55. El récord
anterior: unas 6 horas, Wetherby (Yorkshire, Inglaterra), 1994 (Guinness World Records; Smithsonian
Magazine 19-03-2018).
Protagonista: un arcoíris enorme sobre los montes verdes, con dos nubecitas de lluvia con cara en sus
pies. Un reloj despertador (sin números) en la hierba gira sus agujas de las 6:57 a las 15:55 mientras
el cielo pasa del amanecer a la tarde y la sombra del árbol se mueve (el Sol queda a la espalda, como
debe ser para ver un arcoíris). En la revelación el arco brilla, salen destellos y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.9    # el reloj llega a las 15:55: el arcoíris brilla
MUSICA = 6

rng = np.random.default_rng(2017)
SPARK = [(rng.uniform(0, 6.28), rng.uniform(380, 640), rng.uniform(0.7, 1.4)) for _ in range(20)]
DROPS = [(rng.uniform(-80, 80), rng.uniform(0, 1), rng.uniform(0.6, 1.1)) for _ in range(9)]
FLOWERS = [(60, 1820, "#ff6b8b"), (380, 1880, "#ffd23f"), (520, 1790, "#ffffff"), (700, 1880, "#ff6b8b"),
           (1000, 1850, "#ffd23f"), (850, 1800, "#b98cff"), (300, 1790, "#b98cff")]
BIRDS = [(0.0, 760, 0.9), (0.35, 820, 0.7), (0.6, 735, 0.6)]

CX, CY = 560, 1600          # centro del arcoíris
R0 = 480                    # radio exterior
BANDS = ["#ff4b4b", "#ff9a2e", "#ffe14a", "#4fd36b", "#3fa9ff", "#4b5bd6", "#9a5ae0"]
BW = 27                     # ancho de cada banda

T_INI, T_FIN = 6 + 57 / 60, 15 + 55 / 60   # horas del récord


def hora(t):
    return lerp(T_INI, T_FIN, seg(t, 0.4, REVELACION))


def cielo(t):
    k1 = seg(t, 0.0, 2.6)       # amanecer -> mañana
    k2 = seg(t, 4.4, 6.9)       # mañana -> tarde
    top = mix(mix("#7b84d6", "#3f9ff0", k1), "#4a8fe0", k2)
    mid = mix(mix("#f4a9b8", "#8fd0ff", k1), "#a9d6f5", k2)
    low = mix(mix("#ffd2a0", "#d8f2ff", k1), "#ffe2a8", k2)
    return top, mid, low


def nube(x, y, s, t, fase, cara=True, col="#ffffff"):
    blink = 0.12 if ((t + fase) % 2.9) < 0.12 else 1.0
    happy = seg(t, REVELACION, REVELACION + 0.4)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    g.append(f"<path d='M-120 40 Q-150 40 -150 10 Q-150 -25 -110 -28 Q-105 -80 -50 -82 Q-20 -125 30 -105 "
             f"Q75 -120 95 -70 Q150 -70 152 -20 Q160 40 110 40 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    if cara:
        for ex in (-38, 38):
            g.append(f"<g transform='translate({ex},-25) scale(1,{blink})'><ellipse rx='15' ry='19' fill='{INK}'/>"
                     f"<circle cx='-5' cy='-7' r='6' fill='#fff'/></g>")
        g.append(f"<ellipse cx='-66' cy='2' rx='16' ry='9' fill='#ffb3c7' opacity='0.8'/>")
        g.append(f"<ellipse cx='66' cy='2' rx='16' ry='9' fill='#ffb3c7' opacity='0.8'/>")
        boca = lerp(8, 22, happy)
        g.append(f"<path d='M-20 0 Q0 {boca:.1f} 20 0' fill='{'#ff7a8a' if happy > 0.5 else 'none'}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def lluvia(x, y, t, s, fuerza):
    if fuerza <= 0.02:
        return ""
    g = []
    for dx, ph, sp in DROPS:
        k = (ph + t * 1.4 * sp) % 1.0
        yy = y + 20 + k * 230
        g.append(f"<line x1='{x + dx * s:.1f}' y1='{yy:.1f}' x2='{x + dx * s - 6:.1f}' y2='{yy + 30:.1f}' "
                 f"stroke='#6fb6ff' stroke-width='8' stroke-linecap='round' opacity='{0.8 * fuerza * (1 - k):.2f}'/>")
    return "".join(g)


def arcoiris(t):
    grow = lerp(0.12, 1.0, seg(t, 0.0, 2.0))
    glow = seg(t, REVELACION - 0.1, REVELACION + 0.5)
    pul = 0.5 + 0.5 * math.sin(t * 7)
    g = []
    r_ext, r_int = R0, R0 - BW * len(BANDS)
    largo = math.pi * R0 + 10
    dash = f"stroke-dasharray='{largo * grow:.1f} {largo * 2:.0f}'"
    # halo de la revelación
    if glow > 0:
        g.append(f"<path d='M{CX - (R0 - 95)} {CY} A{R0 - 95} {R0 - 95} 0 0 1 {CX + R0 - 95} {CY}' fill='none' "
                 f"stroke='url(#halo)' stroke-width='{lerp(190, 250, glow) + 20 * pul:.0f}' opacity='{0.55 * glow:.2f}'/>")
    # contorno exterior e interior
    for r in (r_ext + 4, r_int - 4):
        g.append(f"<path d='M{CX - r} {CY} A{r} {r} 0 0 1 {CX + r} {CY}' fill='none' stroke='{INK}' stroke-width='{LW}' {dash}/>")
    for i, c in enumerate(BANDS):
        r = R0 - BW * i - BW / 2
        col = mix(c, "#ffffff", 0.12 * glow * pul)
        # cada banda con su propio dasharray proporcional a su longitud
        lb = math.pi * r + 10
        g.append(f"<path d='M{CX - r:.1f} {CY} A{r:.1f} {r:.1f} 0 0 1 {CX + r:.1f} {CY}' fill='none' stroke='{col}' "
                 f"stroke-width='{BW + 1}' stroke-dasharray='{lb * grow:.1f} {lb * 2:.0f}'/>")
    # brillo blanco suave encima de la banda amarilla
    g.append(f"<path d='M{CX - (R0 - 70)} {CY} A{R0 - 70} {R0 - 70} 0 0 1 {CX + R0 - 70} {CY}' fill='none' "
             f"stroke='#ffffff' stroke-width='6' opacity='{0.35 + 0.4 * glow:.2f}' stroke-dasharray='{(math.pi * (R0 - 70)) * grow:.1f} 4000'/>")
    return "".join(g)


def reloj(t):
    x, y = 215, 1665
    h = hora(t)
    a_h = (h % 12) / 12 * 360
    a_m = (h * 60 % 60) / 60 * 360
    salto = 0
    if t < REVELACION:
        salto = abs(math.sin(t * 9)) * 8 * seg(t, 0.4, 1.0)
    pop = 1 + 0.10 * math.sin(math.pi * clamp((t - REVELACION) / 0.4))
    ring = seg(t, REVELACION, REVELACION + 0.15) * (1 - seg(t, 8.6, 9.2))
    tilt = 4 * math.sin(t * 9) * (1 - ring) + 9 * math.sin(t * 60) * ring
    g = [f"<g transform='translate({x},{y - salto:.1f}) rotate({tilt:.1f}) scale({pop:.3f})'>"]
    g.append(f"<ellipse cx='0' cy='150' rx='120' ry='18' fill='#000' opacity='0.18'/>")
    if ring > 0.05:
        for sx in (-1, 1):
            for k in range(3):
                ang = math.radians(-60 + k * 30)
                r1 = 140 + 6 * math.sin(t * 30 + k)
                g.append(f"<line x1='{sx * r1 * math.cos(ang):.1f}' y1='{r1 * math.sin(ang):.1f}' x2='{sx * (r1 + 40) * math.cos(ang):.1f}' "
                         f"y2='{(r1 + 40) * math.sin(ang):.1f}' stroke='{INK}' stroke-width='8' stroke-linecap='round' opacity='{ring:.2f}'/>")
    # patas
    for sx in (-1, 1):
        g.append(f"<line x1='{sx * 60}' y1='95' x2='{sx * 85}' y2='140' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    # campanas
    for sx in (-1, 1):
        g.append(f"<g transform='rotate({sx * 32})'><path d='M-42 -112 A42 42 0 0 1 42 -112 Z' transform='translate(0,-12)' "
                 f"fill='#ffcf3f' stroke='{INK}' stroke-width='7'/></g>")
    g.append(f"<rect x='-8' y='-150' width='16' height='26' rx='5' fill='#ffcf3f' stroke='{INK}' stroke-width='6'/>")
    # caja y esfera
    g.append(f"<circle r='118' fill='#ff6b5a' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle r='92' fill='#fff8e6' stroke='{INK}' stroke-width='6'/>")
    for k in range(12):
        a = math.radians(k * 30)
        r1, r2 = (70, 84) if k % 3 else (62, 84)
        g.append(f"<line x1='{r1 * math.sin(a):.1f}' y1='{-r1 * math.cos(a):.1f}' x2='{r2 * math.sin(a):.1f}' y2='{-r2 * math.cos(a):.1f}' "
                 f"stroke='{INK}' stroke-width='{7 if k % 3 == 0 else 4}' stroke-linecap='round'/>")
    g.append(f"<line x1='0' y1='0' x2='0' y2='-48' stroke='{INK}' stroke-width='12' stroke-linecap='round' transform='rotate({a_h:.1f})'/>")
    g.append(f"<line x1='0' y1='0' x2='0' y2='-74' stroke='#2f6fd6' stroke-width='7' stroke-linecap='round' transform='rotate({a_m:.1f})'/>")
    g.append(f"<circle r='9' fill='{INK}'/>")
    g.append(f"<ellipse cx='-48' cy='-50' rx='16' ry='9' fill='#fff' opacity='0.7' transform='rotate(-40 -48 -50)'/>")
    g.append("</g>")
    return "".join(g)


def arbol(t):
    x, y = 905, 1640
    k = seg(t, 0.4, REVELACION)
    # sombra que gira con el paso del día (el Sol está detrás de quien mira)
    sx = lerp(-150, 150, k)
    sway = 2.5 * math.sin(t * 1.7)
    g = [f"<ellipse cx='{x + sx:.1f}' cy='{y + 135}' rx='{lerp(170, 150, abs(k - 0.5) * 2):.0f}' ry='24' fill='#2f7a3a' opacity='0.45'/>"]
    g.append(f"<g transform='translate({x},{y}) rotate({sway:.2f} 0 140)'>")
    g.append(f"<path d='M-24 140 L-18 -10 L18 -10 L24 140 Z' fill='#9b5e34' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for cx, cy, r, c in ((-70, -60, 85, "#3fae4a"), (70, -70, 90, "#3fae4a"), (0, -140, 100, "#4cc257"), (0, -40, 80, "#46b851")):
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{c}' stroke='{INK}' stroke-width='{LW}'/>")
    for cx, cy in ((-40, -120), (50, -40), (-80, -30), (30, -170)):
        g.append(f"<circle cx='{cx}' cy='{cy}' r='13' fill='#ff5d6c' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    top, mid, low = cielo(t)
    glow = seg(t, REVELACION - 0.1, REVELACION + 0.5)
    z = 1 + 0.13 * seg(t, REVELACION - 0.1, 9.6)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<linearGradient id='halo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.9'/>"
            "<stop offset='1' stop-color='#fff4b0' stop-opacity='0.2'/></linearGradient>"
            f"<radialGradient id='luz' cx='0.5' cy='0.75' r='0.6'><stop offset='0' stop-color='#fff8d0' stop-opacity='{0.22 * glow:.2f}'/>"
            "<stop offset='1' stop-color='#fff8d0' stop-opacity='0'/></radialGradient>")
    c = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # nubes altas, muy suaves (zona del logo y los textos tranquila)
    for i, (y0, s0, v) in enumerate(((330, 1.0, 9), (640, 0.8, 13), (900, 0.7, 17))):
        xx = (i * 360 + 330 + t * v) % 1700 - 300
        c.append(f"<g opacity='0.55'>{nube(xx, y0, s0, t, i, cara=False, col='#ffffff')}</g>".replace(f"stroke='{INK}' stroke-width='{LW}'", "stroke='none'"))
    # pájaros lejanos
    for ph, by, s in BIRDS:
        bx = ((t / 10 + ph) % 1.0) * 1300 - 100
        ala = 14 * math.sin(t * 9 + ph * 10)
        c.append(f"<path d='M{bx - 22 * s:.1f} {by - ala * s:.1f} Q{bx - 10 * s:.1f} {by - 8 * s:.1f} {bx:.1f} {by:.1f} "
                 f"Q{bx + 10 * s:.1f} {by - 8 * s:.1f} {bx + 22 * s:.1f} {by - ala * s:.1f}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    w = []
    # montes lejanos (Yangmingshan)
    w.append(f"<path d='M-20 1380 Q120 1230 260 1300 Q380 1170 520 1260 Q650 1150 800 1250 Q930 1190 1100 1300 L1100 1920 L-20 1920 Z' "
             f"fill='{mix('#7aa88f', '#86c79a', seg(t, 0, 2.6))}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    w.append(f"<path d='M-20 1470 Q160 1360 330 1430 Q520 1340 700 1420 Q880 1350 1100 1440 L1100 1920 L-20 1920 Z' "
             f"fill='{mix('#5f9a6d', '#5fb873', seg(t, 0, 2.6))}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # nubes de lluvia en los pies del arco (detrás del arco)
    entra = lerp(0.8, 1.0, seg(t, 0, 1.2))
    lf = 1 - 0.6 * seg(t, 5.5, 7.5)
    w.append(lluvia(CX - R0 + 90, 1340, t, 1.0, entra * lf))
    w.append(lluvia(CX + R0 - 90, 1340, t, 1.0, entra * lf))
    w.append(arcoiris(t))
    bob = 8 * math.sin(t * 2.2)
    w.append(nube(lerp(-160, CX - R0 + 90, entra), 1340 + bob, 0.95, t, 0.0))
    w.append(nube(lerp(1240, CX + R0 - 90, entra), 1340 - bob, 0.95, t, 1.3))
    # suelo cercano
    w.append(f"<path d='M-20 1590 Q270 1520 560 1575 Q820 1620 1100 1560 L1100 1920 L-20 1920 Z' fill='#6fd36b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for x0 in range(30, 1080, 95):
        yy = 1600 + 18 * math.sin(x0)
        sw = 5 * math.sin(t * 3 + x0)
        w.append(f"<path d='M{x0} {yy + 40:.0f} q{sw:.1f} -22 {6 + sw:.1f} -40 M{x0 + 14} {yy + 40:.0f} q{-sw:.1f} -18 {-4 - sw:.1f} -30' "
                 f"stroke='#3f9a45' stroke-width='6' fill='none' stroke-linecap='round'/>")
    for fx, fy, col in FLOWERS:
        sw = 4 * math.sin(t * 2.5 + fx)
        w.append(f"<g transform='translate({fx + sw:.1f},{fy})'>" +
                 "".join(f"<circle cx='{14 * math.cos(a):.1f}' cy='{14 * math.sin(a):.1f}' r='11' fill='{col}' stroke='{INK}' stroke-width='4'/>"
                         for a in (0, 1.257, 2.513, 3.77, 5.027)) +
                 f"<circle r='9' fill='#ffb52e' stroke='{INK}' stroke-width='4'/></g>")
    w.append(arbol(t))
    w.append(reloj(t))
    # destellos de la revelación
    if t >= REVELACION:
        k = clamp((t - REVELACION) / 1.4)
        for a, r, s in SPARK:
            aa = a % math.pi + math.pi   # solo por encima del centro del arco
            rr = r + 160 * k * s
            xx, yy = CX + rr * math.cos(aa), CY + rr * math.sin(aa)
            if yy > 1020:
                tw = 0.6 + 0.4 * math.sin(t * 10 + a * 5)
                sz = 18 * s * tw
                w.append(f"<path d='M{xx:.1f} {yy - sz:.1f} L{xx + sz * 0.3:.1f} {yy - sz * 0.3:.1f} L{xx + sz:.1f} {yy:.1f} "
                         f"L{xx + sz * 0.3:.1f} {yy + sz * 0.3:.1f} L{xx:.1f} {yy + sz:.1f} L{xx - sz * 0.3:.1f} {yy + sz * 0.3:.1f} "
                         f"L{xx - sz:.1f} {yy:.1f} L{xx - sz * 0.3:.1f} {yy - sz * 0.3:.1f} Z' fill='#fffbe0' stroke='#ffcf3f' stroke-width='3' opacity='{1 - 0.5 * k:.2f}'/>")
    w.append(f"<rect width='{W}' height='{H}' fill='url(#luz)'/>")
    c.append(f"<g transform='translate({CX},1400) scale({z:.4f}) translate({-CX},-1400)'>{''.join(w)}</g>")
    return ("<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>"
            f"<defs>{defs}</defs>{''.join(c)}</svg>")
