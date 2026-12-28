"""Short 2026-12-28-c4 · Récords: el fuego artificial (carcasa aérea) más grande del mundo.

Noche de invierno en un pueblo de montaña nevado. Una enorme carcasa de fuegos artificiales (bola de
papel encintado con mecha y cara simpática) entra rodando, salta sobre el mortero y se mete dentro.
Al lado, una pirotécnica saluda y da la escala (la bola mide 1,44 m). Prende la mecha, el mortero
tiembla, la bola sale disparada y en la REVELACION estalla en una gigantesca palmera de colores que
ilumina toda la nieve (zoom de cámara).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.1    # estalla la gran palmera
MUSICA = 6

rng = np.random.default_rng(1268)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1150), rng.uniform(2, 5), rng.uniform(0, 6.28)) for _ in range(60)]
SNOW = [(rng.uniform(0, W), rng.uniform(0, 1920), rng.uniform(3, 7), rng.uniform(30, 70), rng.uniform(0, 6.28)) for _ in range(46)]
RAYS = [(i * 2 * math.pi / 40 + rng.uniform(-0.04, 0.04), rng.uniform(0.85, 1.0)) for i in range(40)]
INNER = [(i * 2 * math.pi / 22 + 0.07, rng.uniform(0.9, 1.0)) for i in range(22)]
GLITTER = [(rng.uniform(0, 6.28), rng.uniform(0.2, 1.0), rng.uniform(4, 8), rng.uniform(0, 6.28)) for _ in range(70)]
COLORS = ["#ffd23f", "#ff5a8a", "#5ee0ff", "#ffffff", "#ff9f1c", "#b78cff"]
TREES = [(70, 1560, 1.15), (300, 1520, 0.8), (790, 1525, 0.85), (1010, 1555, 1.2), (930, 1600, 0.7), (150, 1610, 0.7)]

MX, RIM_Y, RIM_RX, RIM_RY = 540, 1450, 150, 38      # boca del mortero
SHELL_R = 118                                        # radio de la carcasa (1,44 m)
BX, BY = (540, 1180)                                 # punto del estallido


def tree(x, y, s, lit):
    sn = mix("#eef6ff", "#fff1c9", lit)
    g = [f"<g transform='translate({x},{y}) scale({s})'>",
         f"<rect x='-16' y='-10' width='32' height='60' fill='#6b4128' stroke='{INK}' stroke-width='7'/>"]
    for i, (w, hh, yy) in enumerate(((150, 120, 0), (120, 110, -80), (86, 100, -155))):
        g.append(f"<path d='M {-w} {yy} L 0 {yy - hh - 40} L {w} {yy} Z' fill='{mix('#1f5e4a', '#3f8a52', lit)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        g.append(f"<path d='M {-w*0.55:.0f} {yy - hh*0.55:.0f} L 0 {yy - hh - 40} L {w*0.55:.0f} {yy - hh*0.55:.0f} Q {w*0.25:.0f} {yy - hh*0.4:.0f} 0 {yy - hh*0.55:.0f} Q {-w*0.25:.0f} {yy - hh*0.4:.0f} {-w*0.55:.0f} {yy - hh*0.55:.0f} Z' fill='{sn}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def cabin(x, y, s, lit):
    win = mix("#ffcf5a", "#fff3b0", lit)
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<rect x='-90' y='-90' width='180' height='100' fill='{mix('#8a4b2e', '#b5653a', lit)}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M -115 -80 L 0 -170 L 115 -80 Z' fill='{mix('#e9f2ff', '#fff2d0', lit)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<rect x='-60' y='-62' width='46' height='42' fill='{win}' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='18' y='-62' width='46' height='42' fill='{win}' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='45' y='-205' width='28' height='60' fill='#7a3b2a' stroke='{INK}' stroke-width='6'/></g>")


def shell(t, x, y, rot, mood, s=1.0):
    """Carcasa: bola de papel kraft con cintas cruzadas, mecha arriba y cara."""
    r = SHELL_R * s
    bl = 1.0 if (t % 2.9) > 0.13 else 0.12
    g = [f"<g transform='translate({x:.1f},{y:.1f})'>"]
    g.append(f"<g transform='rotate({rot:.1f})'>")
    g.append(f"<circle r='{r:.1f}' fill='#d99a5b' stroke='{INK}' stroke-width='{LW}'/>")
    # cintas de papel engomado (bandas)
    for a in (0, 60, 120):
        g.append(f"<ellipse rx='{r*0.97:.1f}' ry='{r*0.3:.1f}' transform='rotate({a})' fill='none' stroke='#b9743c' stroke-width='{10*s:.1f}' opacity='0.85'/>")
    g.append(f"<path d='M {-r*0.62:.1f} {-r*0.55:.1f} Q {-r*0.35:.1f} {-r*0.85:.1f} {r*0.05:.1f} {-r*0.82:.1f}' fill='none' stroke='#f4c891' stroke-width='{12*s:.1f}' stroke-linecap='round'/>")
    g.append("</g>")
    # mecha (no gira con la bola)
    g.append(f"<path d='M 0 {-r+4:.1f} q 18 -40 -6 -70 q -16 -22 8 -46' fill='none' stroke='{INK}' stroke-width='{14*s:.1f}' stroke-linecap='round'/>")
    g.append(f"<path d='M 0 {-r+4:.1f} q 18 -40 -6 -70 q -16 -22 8 -46' fill='none' stroke='#3f9a55' stroke-width='{7*s:.1f}' stroke-linecap='round'/>")
    # cara
    for ex in (-1, 1):
        cx, cy = ex * 38 * s, -8 * s
        ry = 22 * s * bl * (1.15 if mood == "wow" else 1)
        g.append(f"<ellipse cx='{cx:.1f}' cy='{cy:.1f}' rx='{16*s:.1f}' ry='{ry:.1f}' fill='{INK}'/>")
        if bl > 0.5:
            g.append(f"<circle cx='{cx-5*s:.1f}' cy='{cy-8*s:.1f}' r='{6*s:.1f}' fill='#fff'/>")
        g.append(f"<ellipse cx='{ex*66*s:.1f}' cy='{22*s:.1f}' rx='{14*s:.1f}' ry='{8*s:.1f}' fill='#ff8f8f' opacity='0.75'/>")
    if mood == "wow":
        g.append(f"<ellipse cx='0' cy='{34*s:.1f}' rx='{13*s:.1f}' ry='{16*s:.1f}' fill='#7a2a35' stroke='{INK}' stroke-width='{5*s:.1f}'/>")
    else:
        g.append(f"<path d='M {-20*s:.1f} {26*s:.1f} Q 0 {46*s:.1f} {20*s:.1f} {26*s:.1f}' fill='#7a2a35' stroke='{INK}' stroke-width='{5*s:.1f}' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def person(t, lit):
    """Pirotécnica original: casco amarillo, chaqueta naranja, bufanda; saluda y luego se tapa los oídos."""
    x, fy = 190, 1790
    ears = seg(t, 5.3, 5.7)
    back = lerp(0, -40, seg(t, 5.3, 6.0))
    x += back
    bob = 3 * math.sin(t * 5)
    bl = 1.0 if ((t + 1.1) % 3.4) > 0.13 else 0.12
    jacket = mix("#ff7a2f", "#ff9a4f", lit)
    g = [f"<g transform='translate({x:.1f},{fy}) scale(0.8)'>",
         f"<ellipse cx='0' cy='4' rx='80' ry='14' fill='#000' opacity='0.18'/>"]
    # piernas y botas
    for lx in (-26, 26):
        g.append(f"<rect x='{lx-17}' y='-125' width='34' height='110' rx='12' fill='#2f3e66' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<path d='M {lx-22} -20 h 48 a 10 10 0 0 1 10 10 v 12 h -58 Z' fill='#3b2a20' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<g transform='translate(0,{bob:.1f})'>")
    # brazos
    wave = 34 * math.sin(t * 7) * (1 - ears)
    def arm(side, ang):
        return (f"<g transform='translate({side*52},-235) rotate({ang:.1f})'>"
                f"<rect x='-15' y='0' width='30' height='96' rx='14' fill='{jacket}' stroke='{INK}' stroke-width='7'/>"
                f"<circle cx='0' cy='100' r='17' fill='#ffd0a8' stroke='{INK}' stroke-width='6'/></g>")
    left = lerp(18, 150, ears)
    right = lerp(-150 + wave, -150, ears)
    g.append(arm(-1, left))
    # cuerpo
    g.append(f"<path d='M -62 -250 Q -70 -150 -60 -110 L 60 -110 Q 70 -150 62 -250 Q 0 -275 -62 -250 Z' fill='{jacket}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M -60 -170 L 60 -170' stroke='#fff36b' stroke-width='12'/>")
    g.append(f"<line x1='0' y1='-255' x2='0' y2='-112' stroke='{INK}' stroke-width='5'/>")
    # cabeza
    g.append(f"<circle cx='0' cy='-305' r='50' fill='#ffd0a8' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M -52 -262 Q 0 -238 52 -262 L 48 -244 Q 0 -222 -48 -244 Z' fill='#2fb3a0' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for ex in (-18, 18):
        g.append(f"<ellipse cx='{ex}' cy='-305' rx='7' ry='{10*bl:.1f}' fill='{INK}'/>")
    g.append(f"<ellipse cx='-32' cy='-286' rx='9' ry='5' fill='#ff9a9a' opacity='0.8'/><ellipse cx='32' cy='-286' rx='9' ry='5' fill='#ff9a9a' opacity='0.8'/>")
    if ears > 0.5:
        g.append(f"<ellipse cx='0' cy='-280' rx='8' ry='10' fill='#7a2a35' stroke='{INK}' stroke-width='4'/>")
    else:
        g.append(f"<path d='M -14 -284 Q 0 -270 14 -284' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # casco
    g.append(f"<path d='M -58 -322 Q -56 -380 0 -384 Q 56 -380 58 -322 Z' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-68' y='-330' width='136' height='16' rx='8' fill='#ffc21a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='-9' y='-382' width='18' height='54' rx='6' fill='#ffe27a' stroke='{INK}' stroke-width='5'/>")
    g.append(arm(1, right))
    g.append("</g></g>")
    return "".join(g)


def mortar_back(lit):
    return (f"<ellipse cx='{MX}' cy='{RIM_Y}' rx='{RIM_RX}' ry='{RIM_RY}' fill='{mix('#4f6b5a', '#7a9a7e', lit)}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='{MX}' cy='{RIM_Y}' rx='{RIM_RX-24}' ry='{RIM_RY-10}' fill='#14181c' stroke='{INK}' stroke-width='5'/>")


def mortar_front(t, lit):
    shake = 0
    if 5.4 < t < 6.4:
        shake = 5 * math.sin(t * 70) * seg(t, 5.4, 6.2)
    body = mix("#4a6656", "#76977b", lit)
    x0, x1 = MX - RIM_RX, MX + RIM_RX
    g = [f"<g transform='translate({shake:.1f},0)'>",
         f"<path d='M {x0} {RIM_Y} A {RIM_RX} {RIM_RY} 0 0 0 {x1} {RIM_Y} L {x1} 1720 L {x0} 1720 Z' fill='{body}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M {x0+24} {RIM_Y+30} L {x0+24} 1700' stroke='#9fc2a4' stroke-width='16' stroke-linecap='round' opacity='0.7'/>"]
    for yy in (1540, 1630):
        g.append(f"<path d='M {x0} {yy} Q {MX} {yy+RIM_RY} {x1} {yy}' fill='none' stroke='{INK}' stroke-width='12'/>")
        g.append(f"<path d='M {x0} {yy} Q {MX} {yy+RIM_RY} {x1} {yy}' fill='none' stroke='#a7b0b8' stroke-width='6'/>")
    g.append("</g>")
    # montículo de nieve que entierra la base
    g.append(f"<path d='M {x0-90} 1745 Q {x0-20} 1655 {MX} 1690 Q {x1+20} 1655 {x1+90} 1745 Z' fill='{mix('#e8f1ff', '#fff0c8', lit)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    return "".join(g)


def burst(t):
    """Gran palmera de colores con centro en BX, BY."""
    k = (t - REVELACION)
    if k < 0:
        return ""
    e = 1 - (1 - clamp(k / 0.75)) ** 3
    R = 470 * e
    fade = 1 - 0.55 * seg(t, 8.6, 10)
    drop = 60 * seg(t, 8.0, 10) ** 1.4
    g = []
    # destello
    fl = clamp(1 - k / 0.5)
    if fl > 0:
        g.append(f"<circle cx='{BX}' cy='{BY}' r='{lerp(60, 260, ease(k/0.5)):.0f}' fill='#fffbe6' opacity='{0.9*fl:.2f}'/>")
    for i, (a, f) in enumerate(RAYS):
        col = COLORS[i % 4]
        r1 = R * f
        r0 = max(0, r1 - 210 * (0.6 + 0.4 * e))
        x0, y0 = BX + r0 * math.cos(a), BY + r0 * math.sin(a) + drop * 0.5
        x1, y1 = BX + r1 * math.cos(a), BY + r1 * math.sin(a) + drop
        g.append(f"<line x1='{x0:.1f}' y1='{y0:.1f}' x2='{x1:.1f}' y2='{y1:.1f}' stroke='{col}' stroke-width='9' stroke-linecap='round' opacity='{0.85*fade:.2f}'/>")
        g.append(f"<circle cx='{x1:.1f}' cy='{y1:.1f}' r='{13 - 4*seg(t, 8.4, 10):.1f}' fill='{col}' stroke='{INK}' stroke-width='3' opacity='{fade:.2f}'/>")
    for i, (a, f) in enumerate(INNER):
        col = COLORS[(i + 1) % 2 + 4]
        r1 = R * 0.55 * f
        x1, y1 = BX + r1 * math.cos(a), BY + r1 * math.sin(a) + drop * 0.8
        x0, y0 = BX + r1 * 0.45 * math.cos(a), BY + r1 * 0.45 * math.sin(a) + drop * 0.4
        g.append(f"<line x1='{x0:.1f}' y1='{y0:.1f}' x2='{x1:.1f}' y2='{y1:.1f}' stroke='{col}' stroke-width='7' stroke-linecap='round' opacity='{0.8*fade:.2f}'/>")
        g.append(f"<circle cx='{x1:.1f}' cy='{y1:.1f}' r='9' fill='{col}' opacity='{fade:.2f}'/>")
    # purpurina que cae y titila
    gl = seg(t, 7.9, 8.6)
    for a, f, r, ph in GLITTER:
        if gl <= 0:
            break
        rr = R * f
        x = BX + rr * math.cos(a)
        y = BY + rr * math.sin(a) + 160 * seg(t, 8.0, 10) * f + drop
        op = gl * fade * (0.5 + 0.5 * math.sin(t * 14 + ph))
        g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='#fff6c2' opacity='{op:.2f}'/>")
    return "".join(g)


def frame(t):
    lit = seg(t, REVELACION, REVELACION + 0.5) * (1 - 0.35 * seg(t, 8.6, 10))   # luz del estallido
    top = mix("#0b1030", "#2a1f5e", lit); mid = mix("#1b2457", "#5b3c8c", lit); low = mix("#33407a", "#b0659a", lit)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0' stop-color='#ffe9a8' stop-opacity='{0.75*lit:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ff8fc8' stop-opacity='{0.35*lit:.3f}'/><stop offset='1' stop-color='#ff8fc8' stop-opacity='0'/></radialGradient>"
            f"<clipPath id='mouth'><rect x='0' y='0' width='{W}' height='{RIM_Y}'/></clipPath>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    c = []
    # estrellas
    for sx, sy, sr, ph in STARS:
        a = (0.5 + 0.5 * math.sin(t * 2.5 + ph)) * (1 - 0.6 * lit)
        c.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # luna creciente
    c.append(f"<circle cx='880' cy='430' r='62' fill='#fff4c9' stroke='{INK}' stroke-width='7'/>"
             f"<circle cx='908' cy='410' r='54' fill='{top}'/>")
    # halo del estallido
    c.append(f"<circle cx='{BX}' cy='{BY}' r='900' fill='url(#glow)'/>")
    # montañas lejanas
    m1 = mix("#28336a", "#6a4a8e", lit); m2 = mix("#e3ecff", "#ffe6c4", lit)
    c.append(f"<path d='M -20 1420 L 170 1210 L 300 1330 L 470 1150 L 640 1340 L 800 1230 L 1100 1440 L 1100 1920 L -20 1920 Z' fill='{m1}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for px, py, w in ((170, 1210, 60), (470, 1150, 70), (800, 1230, 55)):
        c.append(f"<path d='M {px-w} {py+w*1.1:.0f} L {px} {py} L {px+w} {py+w*1.1:.0f} L {px+w*0.4:.0f} {py+w*0.8:.0f} L {px} {py+w*1.05:.0f} L {px-w*0.4:.0f} {py+w*0.8:.0f} Z' fill='{m2}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cohete subiendo + estallido (detrás de los árboles cercanos no: va en el cielo)
    c.append(burst(t))
    # suelo nevado
    snow1 = mix("#c9d8f5", "#ffd9b8", lit); snow2 = mix("#e8f1ff", "#fff0c8", lit)
    c.append(f"<path d='M -20 1500 Q 270 1440 560 1490 T 1100 1480 L 1100 1920 L -20 1920 Z' fill='{snow1}' stroke='{INK}' stroke-width='{LW}'/>")
    c.append(cabin(905, 1520, 0.75, lit))
    c.append(cabin(330, 1505, 0.6, lit))
    for x, y, sc in TREES[:3]:
        c.append(tree(x, y, sc, lit))
    c.append(f"<path d='M -20 1640 Q 300 1590 600 1630 T 1100 1620 L 1100 1920 L -20 1920 Z' fill='{snow2}' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, sc in TREES[3:5]:
        c.append(tree(x, y, sc, lit))
    # mortero (parte de atrás)
    c.append(mortar_back(lit))
    # la carcasa: rueda (0-2,2), salta al mortero (2,4-3,6), se mete (4,4-5,2), sale disparada (6,3-7,1)
    if t < 6.3:
        roll = seg(t, 0, 2.2)
        hop = seg(t, 2.5, 3.6)
        sink = seg(t, 4.5, 5.2)
        if hop <= 0:
            x = lerp(1050, 820, roll)
            y = 1775 - SHELL_R + 10 * abs(math.sin(roll * 9)) * (1 - roll)
            rot = -lerp(0, 400, roll)
        else:
            x = lerp(820, MX, hop)
            y = lerp(1775 - SHELL_R, RIM_Y - SHELL_R + 26, hop) - 260 * math.sin(math.pi * hop)
            rot = -400 - 360 * hop
        y += lerp(0, 2 * SHELL_R + 20, sink)
        squash = 1 + 0.06 * math.sin(t * 6) if hop >= 1 and sink <= 0 else 1
        mood = "wow" if 3.4 < t < 4.0 or t > 4.6 else "happy"
        clip = " clip-path='url(#mouth)'" if sink > 0 else ""
        c.append(f"<g{clip}><g transform='translate({x:.1f},{y + SHELL_R:.1f}) scale({2 - squash:.3f},{squash:.3f}) translate({-x:.1f},{-y - SHELL_R:.1f})'>{shell(t, x, y, rot, mood)}</g></g>")
    elif t < REVELACION:
        k = seg(t, 6.3, REVELACION - 0.02)
        y = lerp(RIM_Y - 40, BY, k)
        sc = lerp(0.8, 0.45, k)
        # estela de humo y chispas
        for i in range(10):
            yy = lerp(RIM_Y - 20, y + 40, i / 9)
            c.append(f"<circle cx='{MX + 10*math.sin(i*1.7 + t*8):.1f}' cy='{yy:.1f}' r='{lerp(34, 16, i/9):.1f}' fill='#dfe6f2' opacity='0.55'/>")
        for i in range(8):
            c.append(f"<circle cx='{MX + 26*math.sin(i*2.3 + t*30):.1f}' cy='{y + 60 + i*22:.1f}' r='5' fill='#ffd23f'/>")
        c.append(f"<g clip-path='url(#mouth)'>{shell(t, MX, y, 0, 'wow', sc)}</g>")
    # chispa de la mecha en la boca del mortero
    if 5.2 < t < 6.3:
        for i in range(10):
            a = t * 20 + i * 0.63
            r = 24 + 22 * abs(math.sin(t * 9 + i))
            c.append(f"<line x1='{MX}' y1='{RIM_Y - 30}' x2='{MX + r*math.cos(a):.1f}' y2='{RIM_Y - 30 + r*math.sin(a):.1f}' stroke='{COLORS[i % 2]}' stroke-width='5' stroke-linecap='round'/>")
        c.append(f"<circle cx='{MX}' cy='{RIM_Y - 30}' r='{12 + 4*math.sin(t*25):.1f}' fill='#fff6c2' stroke='#ff9f1c' stroke-width='4'/>")
    # fogonazo del disparo
    fz = clamp(1 - abs(t - 6.4) / 0.25)
    if fz > 0:
        c.append(f"<ellipse cx='{MX}' cy='{RIM_Y - 40}' rx='{200*fz:.0f}' ry='{120*fz:.0f}' fill='#fff1a8' stroke='#ff9f1c' stroke-width='8' opacity='{fz:.2f}'/>")
    c.append(mortar_front(t, lit))
    c.append(person(t, lit))
    c.append(tree(TREES[5][0] + 900, 1830, 0.65, lit))
    # copos de nieve
    for sx, sy, sr, sp, ph in SNOW:
        yy = (sy + t * sp) % 1920
        if yy < 1000 and sr > 5:
            continue
        c.append(f"<circle cx='{sx + 18*math.sin(t*1.3 + ph):.0f}' cy='{yy:.0f}' r='{sr:.1f}' fill='#fff' opacity='0.8'/>")
    z = 1 + 0.13 * seg(t, REVELACION, 10)
    s.append(zoom(540, 1330, z, "".join(c)))
    s.append("</svg>")
    return "".join(s)
