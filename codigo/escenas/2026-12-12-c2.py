"""El girasol más alto del mundo midió 10,90 m (35 ft 9 in), tanto como para llegar al tejado de una casa
típica de tres plantas: lo cultivó Alex Babich en el jardín de su casa de Fort Wayne (Indiana, EE. UU.)
y se midió el 3 de septiembre de 2025 (Guinness World Records). El récord anterior: 9,17 m (2014).

0-2,5  en un jardín, junto a una casa de tres plantas, un girasol sonriente crece sin parar
2,5-5  supera la puerta y las ventanas de la casa; abejas, nubes, humo de la chimenea
5-7    se acerca al tejado; un pajarito en el tejado lo mira
7,0    REVELACION: sobrepasa el tejado, la flor se abre del todo con rayos de luz, el cielo se dora y zoom
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.0
MUSICA = 4

GX, GY = 290, 1790          # base del tallo (x) y línea del suelo
HX0, HX1 = 560, 1000         # paredes de la casa
FLOOR = 180                  # alto de cada planta
EAVE = GY - 3 * FLOOR        # 1250: alero
PEAK = EAVE - 150            # 1100: cumbrera

rng = np.random.default_rng(31)
GRASS = [(rng.uniform(0, W), rng.uniform(1800, 1910), rng.uniform(18, 32)) for _ in range(34)]
SPARK = [(rng.uniform(0, 6.283), rng.uniform(150, 330), rng.uniform(6, 13)) for _ in range(18)]
LEAVES = [(110, 1), (220, -1), (330, 1), (440, -1), (550, 1), (650, -1)]   # altura sobre el suelo, lado


def altura(t):
    """Alto del tallo en px: crece todo el rato y da un último estirón en la revelación."""
    h = lerp(230, 600, seg(t, 0, 6.9) * 0.55 + clamp(t / 6.9) * 0.45)
    h += 100 * seg(t, 6.9, 7.7)
    return h


def fondo(t, rv):
    top = mix("#6cc0f0", "#ff9a3c", rv); mid = mix("#a9dcf7", "#ffc658", rv); low = mix("#e6f6ff", "#fff0c4", rv * 0.85)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='burst'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95*rv:.3f}'/>"
            f"<stop offset='0.45' stop-color='#ffe27a' stop-opacity='{0.6*rv:.3f}'/>"
            f"<stop offset='1' stop-color='#ffb648' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    for cx, cy, sc, v in ((120, 300, 1.2, 16), (720, 520, 1.0, 11), (380, 800, 0.85, 20), (960, 930, 0.7, 14)):
        x = (cx + t * v) % 1400 - 200
        s.append(f"<g transform='translate({x:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 50 Q10 0 70 10 Q100 -35 160 0 Q220 -10 240 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # colinas lejanas
    s.append(f"<path d='M-20 1500 Q200 1380 420 1470 Q640 1360 860 1460 Q980 1410 1100 1450 L1100 1820 L-20 1820 Z' "
             f"fill='{mix('#8fcf8a', '#b9c96e', rv*0.5)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # árboles redondos al fondo
    for tx, ty, r in ((70, 1560, 70), (1040, 1540, 60)):
        s.append(f"<rect x='{tx-12}' y='{ty}' width='24' height='{GY-ty}' fill='#9a6a3e' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<circle cx='{tx}' cy='{ty}' r='{r}' fill='{mix('#4fae55', '#86b04a', rv*0.4)}' stroke='{INK}' stroke-width='7'/>")
    # valla
    s.append(f"<rect x='-10' y='1712' width='1100' height='14' fill='#fff7ea' stroke='{INK}' stroke-width='5'/>")
    for fx in range(10, 1080, 52):
        s.append(f"<path d='M{fx} {GY} L{fx} 1690 L{fx+14} 1672 L{fx+28} 1690 L{fx+28} {GY} Z' fill='#fffaf0' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    return defs, "".join(s)


def casa(t, rv):
    wall = "#f4d6a0"; roof = "#d9553f"
    s = []
    # chimenea y humo
    s.append(f"<rect x='860' y='{PEAK+20}' width='60' height='120' fill='#b8573f' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='850' y='{PEAK+8}' width='80' height='24' fill='#8f3f2f' stroke='{INK}' stroke-width='6'/>")
    for k in range(4):
        ph = (t * 0.45 + k * 0.25) % 1.0
        r = 16 + 26 * ph
        s.append(f"<circle cx='{890 + 40*ph + 10*math.sin(t*2+k):.0f}' cy='{PEAK - 10 - 170*ph:.0f}' r='{r:.0f}' fill='#ffffff' "
                 f"stroke='{INK}' stroke-width='4' opacity='{0.9*(1-ph):.2f}'/>")
    # paredes
    s.append(f"<rect x='{HX0}' y='{EAVE}' width='{HX1-HX0}' height='{GY-EAVE}' fill='{wall}' stroke='{INK}' stroke-width='{LW}'/>")
    for k in (1, 2):
        y = GY - k * FLOOR
        s.append(f"<rect x='{HX0}' y='{y-6}' width='{HX1-HX0}' height='12' fill='#e2b97a' stroke='{INK}' stroke-width='4'/>")
    # tejado
    s.append(f"<path d='M{HX0-40} {EAVE+10} L{(HX0+HX1)//2} {PEAK} L{HX1+40} {EAVE+10} Z' fill='{roof}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k in range(1, 4):
        yy = PEAK + k * 38
        half = (yy - PEAK) / (EAVE + 10 - PEAK) * ((HX1 - HX0) / 2 + 40)
        s.append(f"<line x1='{(HX0+HX1)/2 - half + 8:.0f}' y1='{yy}' x2='{(HX0+HX1)/2 + half - 8:.0f}' y2='{yy}' stroke='#a83a2a' stroke-width='5'/>")
    s.append(f"<circle cx='{(HX0+HX1)//2}' cy='{PEAK+75}' r='26' fill='#bfe6ff' stroke='{INK}' stroke-width='6'/>")
    # ventanas (encendidas con la revelación)
    lit = mix("#bfe6ff", "#ffe58a", rv)
    for k in range(3):
        y = GY - (k + 1) * FLOOR + 40
        for wx in ((610, 860) if k == 0 else (610, 735, 860)):
            if k == 0 and wx == 860:
                pass
            s.append(f"<rect x='{wx}' y='{y}' width='90' height='96' rx='6' fill='{lit}' stroke='{INK}' stroke-width='7'/>")
            s.append(f"<line x1='{wx+45}' y1='{y}' x2='{wx+45}' y2='{y+96}' stroke='{INK}' stroke-width='5'/>")
            s.append(f"<line x1='{wx}' y1='{y+48}' x2='{wx+90}' y2='{y+48}' stroke='{INK}' stroke-width='5'/>")
            s.append(f"<rect x='{wx-8}' y='{y+96}' width='106' height='14' rx='4' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
    # puerta
    s.append(f"<path d='M725 {GY} L725 {GY-120} Q765 {GY-160} 805 {GY-120} L805 {GY} Z' fill='#4f7fc9' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<circle cx='790' cy='{GY-60}' r='7' fill='#ffd23f' stroke='{INK}' stroke-width='3'/>")
    # pajarito en la cumbrera: salta al llegar el girasol
    hop = 40 * abs(math.sin(math.pi * clamp((t - 7.1) / 0.45))) if 7.1 < t < 7.55 else 0
    hop += 6 * abs(math.sin(t * 5)) if t < 7.0 else 0
    bx, by = (HX0 + HX1) // 2 - 70, PEAK + 34 - hop
    blink = 0.15 if (t % 2.6) < 0.12 else 1.0
    look = -6 if t > 4.5 else 4
    s.append(f"<g transform='translate({bx},{by:.0f})'>"
             f"<path d='M20 -6 L52 -18 L44 4 Z' fill='#3d7bd6' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
             f"<ellipse cx='0' cy='-12' rx='30' ry='24' fill='#5aa0f0' stroke='{INK}' stroke-width='6'/>"
             f"<ellipse cx='4' cy='-4' rx='14' ry='10' fill='#dff0ff'/>"
             f"<path d='M-26 -16 L-44 -10 L-26 -6 Z' fill='#ffb020' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
             f"<g transform='translate({-12+look*0.4:.1f},-20) scale(1,{blink})'><circle r='7' fill='#fff' stroke='{INK}' stroke-width='3'/><circle cx='{look*0.3-1:.1f}' r='3.5' fill='{INK}'/></g>"
             f"<line x1='-6' y1='10' x2='-8' y2='22' stroke='#e08a20' stroke-width='5'/><line x1='8' y1='10' x2='8' y2='22' stroke='#e08a20' stroke-width='5'/>"
             "</g>")
    return "".join(s)


def hoja(x, y, side, k, sw):
    """Hoja de girasol: acorazonada, con nervio central y peciolo."""
    if k <= 0:
        return ""
    sc = k
    rot = side * (25 + 6 * sw)
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({side*sc:.3f},{sc:.3f})'>"
            f"<path d='M0 0 Q30 -8 50 -6' stroke='#3f8f3a' stroke-width='9' fill='none' stroke-linecap='round'/>"
            f"<path d='M46 -6 Q70 -60 130 -40 Q190 -20 175 10 Q160 40 100 34 Q60 30 46 -6 Z' fill='#4fb34a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M50 -4 Q110 -6 172 8' stroke='#2f7f2f' stroke-width='5' fill='none'/>"
            f"<path d='M95 -4 L112 -28 M125 0 L145 -22 M100 0 L118 22 M135 4 L150 24' stroke='#2f7f2f' stroke-width='3' fill='none'/>"
            "</g>")


def girasol(t, rv):
    h = altura(t)
    sw = math.sin(t * 1.6)
    tipx = GX + 14 * sw
    tipy = GY - h
    cx = GX - 7 * sw
    s = []
    # sombra en el suelo
    s.append(f"<ellipse cx='{GX}' cy='{GY+8}' rx='70' ry='12' fill='#000' opacity='0.18'/>")
    # tallo (curva) con contorno
    path = f"M{GX} {GY} Q{cx:.1f} {GY - h/2:.1f} {tipx:.1f} {tipy:.1f}"
    s.append(f"<path d='{path}' stroke='{INK}' stroke-width='34' fill='none' stroke-linecap='round'/>")
    s.append(f"<path d='{path}' stroke='#5cbf4f' stroke-width='20' fill='none' stroke-linecap='round'/>")
    # hojas a lo largo del tallo
    for lh, side in LEAVES:
        k = rebote(t, -1, 0.5) if lh + 70 < 230 else 0
        appear = (h - lh - 70) / 60
        k = clamp(appear) if appear < 1 else 1
        k = ease(k)
        if lh > h - 40:
            continue
        u = lh / h
        x = (1-u)**2 * GX + 2*(1-u)*u*cx + u**2 * tipx
        y = GY - lh
        s.append(hoja(x, y, side, k * (1.0 - 0.15 * lh / 650), math.sin(t * 2.2 + lh)))
    # cabeza
    hs = lerp(0.78, 1.0, seg(t, 0, 6.8)) * (1 + 0.16 * seg(t, 7.0, 7.7)) + 0.05 * math.sin(math.pi * clamp((t - 7.0) / 0.5))
    tilt = 6 * sw
    s.append(f"<g transform='translate({tipx:.1f},{tipy - 10:.1f}) rotate({tilt:.1f}) scale({hs:.3f})'>")
    # sépalos verdes
    for i in range(16):
        a = i * 22.5 + 11
        s.append(f"<path d='M0 -70 Q16 -96 0 -118 Q-16 -96 0 -70 Z' fill='#4fb34a' stroke='{INK}' stroke-width='5' transform='rotate({a})'/>")
    # pétalos (se abren más en la revelación)
    open_ = 0.86 + 0.14 * seg(t, 7.0, 7.6)
    for layer, (n, L, col, off) in enumerate(((20, 135, "#ffb81c", 9), (20, 122, "#ffd93a", 0))):
        for i in range(n):
            a = i * 360 / n + off + 2 * math.sin(t * 3 + i)
            Lp = L * open_
            s.append(f"<path d='M0 -58 Q26 {-(58+Lp)/2 - 20:.0f} 0 {-Lp:.0f} Q-26 {-(58+Lp)/2 - 20:.0f} 0 -58 Z' fill='{col}' "
                     f"stroke='{INK}' stroke-width='6' stroke-linejoin='round' transform='rotate({a:.1f})'/>")
    # disco con semillas en espiral
    s.append(f"<circle r='72' fill='#7a4a22' stroke='{INK}' stroke-width='{LW}'/>")
    golden = 137.508
    for i in range(1, 90):
        r = 6.6 * math.sqrt(i)
        if r > 64:
            break
        a = math.radians(i * golden)
        s.append(f"<circle cx='{r*math.cos(a):.1f}' cy='{r*math.sin(a):.1f}' r='3.2' fill='#4a2a12'/>")
    # cara
    blink = 0.12 if (t % 2.9) < 0.13 else 1.0
    big = 1 + 0.25 * seg(t, 7.0, 7.4)
    for ex in (-24, 24):
        s.append(f"<g transform='translate({ex},-10) scale({big:.2f},{blink*big:.2f})'><ellipse rx='13' ry='16' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='2' cy='2' r='8' fill='{INK}'/><circle cx='-1' cy='-3' r='3' fill='#fff'/></g>")
    s.append(f"<circle cx='-44' cy='16' r='9' fill='#ff8a65' opacity='0.8'/><circle cx='44' cy='16' r='9' fill='#ff8a65' opacity='0.8'/>")
    if t < 7.0:
        s.append(f"<path d='M-20 22 Q0 40 20 22' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    else:
        s.append(f"<path d='M-24 20 Q0 54 24 20 Z' fill='#c0392b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append("</g>")
    return "".join(s), tipx, tipy


def abeja(x, y, flip):
    wing = 0.6 + 0.4 * abs(math.sin(x * 0.3 + y))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({flip},1)'>"
            f"<ellipse cx='-6' cy='-20' rx='14' ry='{18*wing:.1f}' fill='#e8f6ff' stroke='{INK}' stroke-width='4' opacity='0.9'/>"
            f"<ellipse cx='10' cy='-20' rx='12' ry='{15*wing:.1f}' fill='#e8f6ff' stroke='{INK}' stroke-width='4' opacity='0.9'/>"
            f"<ellipse rx='26' ry='18' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-8 -17 L-8 17 M6 -17 L6 17' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='20' cy='-4' r='4' fill='{INK}'/></g>")


def frame(t):
    rv = seg(t, 7.0, 7.8)
    defs, bg = fondo(t, rv)
    body = [bg]
    flor, hx, hy = girasol(t, rv)
    # rayos de luz detrás de la flor en la revelación
    if rv > 0:
        rays = []
        for i in range(14):
            a = i * 360 / 14 + t * 12
            rays.append(f"<path d='M0 0 L-38 -520 L38 -520 Z' fill='#fff3b0' opacity='{0.45*rv:.2f}' transform='rotate({a:.1f})'/>")
        body.append(f"<g transform='translate({hx:.0f},{hy:.0f})'>{''.join(rays)}</g>")
        body.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='{lerp(120, 480, rv):.0f}' fill='url(#burst)'/>")
    body.append(casa(t, rv))
    body.append(flor)
    # abejas alrededor de la flor
    for k in range(2):
        a = t * (2.0 + 0.6 * k) + k * 3.1
        bx = hx + (175 + 20 * k) * math.cos(a)
        by = hy + 60 * math.sin(a * 1.3) + (40 if k else -20)
        body.append(abeja(bx, by, 1 if math.sin(a) < 0 else -1))
    # destellos en la revelación
    if rv > 0:
        for a0, r0, sz in SPARK:
            rr = r0 * (0.6 + 0.6 * rv)
            px, py = hx + rr * math.cos(a0 + t * 0.6), hy + rr * math.sin(a0 + t * 0.6)
            tw = sz * (0.6 + 0.4 * math.sin(t * 9 + a0 * 5)) * rv
            body.append(f"<path d='M{px:.0f} {py-2*tw:.0f} L{px+tw*0.5:.0f} {py:.0f} L{px:.0f} {py+2*tw:.0f} L{px-tw*0.5:.0f} {py:.0f} Z' fill='#ffffff' stroke='#ffd23f' stroke-width='3'/>")
    # césped delante
    body.append(f"<rect x='-10' y='{GY}' width='1100' height='{H-GY+10}' fill='{mix('#6cc35a', '#9cc95a', rv*0.4)}' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(f"<path d='M600 {GY} L560 1930 L700 1930 L690 {GY} Z' fill='#e9d3a8' stroke='{INK}' stroke-width='6'/>")
    for gx, gy, gh in GRASS:
        w = 4 * math.sin(t * 2.5 + gx)
        body.append(f"<path d='M{gx:.0f} {gy:.0f} q{-6+w:.1f} {-gh*0.6:.1f} {-2+w:.1f} {-gh:.1f} M{gx:.0f} {gy:.0f} q{8+w:.1f} {-gh*0.5:.1f} {10+w:.1f} {-gh*0.85:.1f}' "
                    f"stroke='#3f8f3a' stroke-width='5' fill='none' stroke-linecap='round'/>")
    z = 1 + 0.10 * seg(t, 7.0, 10)
    contenido = "".join(body)
    out = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>"
           f"<rect width='{W}' height='{H}' fill='#6cc0f0'/>"
           f"<g transform='translate(400,1150) scale({z:.4f}) translate(-400,-1150)'>{contenido}</g></svg>")
    return out
