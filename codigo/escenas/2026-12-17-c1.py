"""2026-12-17-c1 · El «cuerno» del narval es en realidad un DIENTE (canino izquierdo que atraviesa el labio).

0-2,4  el narval entra nadando bajo el hielo del Ártico
2,4-4,6 se luce con su «cuerno» larguísimo
4,6-7,0 el agua se oscurece, un foco lo ilumina (tensión)
7,0    REVELACION: vista de rayos X: cráneo y raíz del diente dentro de la mandíbula, el colmillo brilla, zoom
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.0
MUSICA = 2

rng = np.random.default_rng(1217)
BUBBLES = [(rng.uniform(0, W), rng.uniform(1100, 1920), rng.uniform(5, 14), rng.uniform(40, 110), rng.uniform(0, 6.28)) for _ in range(34)]
SNOW = [(rng.uniform(0, W), rng.uniform(0, 1050), rng.uniform(3, 6), rng.uniform(25, 60), rng.uniform(0, 6.28)) for _ in range(40)]
SPOTS = [(rng.uniform(-200, 180), rng.uniform(-80, 10), rng.uniform(6, 13)) for _ in range(26)]
FISH = [(rng.uniform(0, 1400), rng.uniform(1150, 1300), rng.uniform(0.7, 1.0)) for _ in range(7)]

BODY = ("M -250 2 C -190 -45 -80 -98 60 -98 C 165 -98 238 -62 250 -12 "
        "C 260 30 205 72 120 82 C 0 96 -150 62 -250 16 Z")
BELLY = ("M -200 30 C -120 60 0 88 120 80 C 190 72 240 40 250 5 "
         "C 230 50 170 62 110 62 C 10 66 -110 46 -200 30 Z")


def tusk(xr, glow):
    """Colmillo en espiral (sale del lado izquierdo de la mandíbula superior, atravesando el labio)."""
    L = 350
    col = mix("#f4ead0", "#fffbe6", xr)
    g = [f"<g transform='translate(238,-6) rotate(-7)'>"]
    if glow > 0.01:
        g.append(f"<ellipse cx='{L/2}' cy='0' rx='{L/2+60}' ry='70' fill='url(#tglow)' opacity='{glow:.2f}'/>")
    g.append(f"<path d='M -4 -16 L {L} -2.5 L {L} 2.5 L -4 16 Z' fill='{col}' stroke='{mix(INK, "#ffb800", xr)}' stroke-width='7' stroke-linejoin='round'/>")
    # estrías en espiral
    for i in range(1, 15):
        x = i * L / 15
        hw = lerp(16, 3, x / L)
        g.append(f"<line x1='{x - 8:.1f}' y1='{-hw:.1f}' x2='{x + 8:.1f}' y2='{hw:.1f}' stroke='{mix('#b9a576', '#e8c96a', xr)}' stroke-width='4' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def narwhal(t, xr, glow):
    cx = lerp(-40, 385, seg(t, 0, 2.6)) + 10 * math.sin(t * 1.3)
    cy = 1490 + 16 * math.sin(t * 2.1)
    tilt = 3 * math.sin(t * 2.1 + 1.2) * (1 - xr)
    swim = 1 - 0.6 * seg(t, 2.6, 3.4)
    fl = (22 * swim + 8) * math.sin(t * (8 * swim + 3))
    blink = 0.12 if (t % 2.9) < 0.13 else 1.0
    body = mix("#9fb1be", "#2d6fae", xr)
    belly = mix("#e9eef1", "#3f86c4", xr)
    edge = mix(INK, "#bfe9ff", xr)
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({tilt:.2f}) scale(1.05)'>"]
    # sombra en el agua
    g.append(f"<ellipse cx='0' cy='150' rx='300' ry='22' fill='#06283f' opacity='{0.18*(1-xr):.2f}'/>")
    # cola (aleta caudal)
    g.append(f"<g transform='translate(-248,9) rotate({fl:.1f})'>"
             f"<path d='M 6 0 C -30 -12 -70 -62 -112 -70 C -96 -34 -92 -14 -98 0 C -92 14 -96 34 -112 70 C -70 62 -30 12 6 0 Z' "
             f"fill='{body}' stroke='{edge}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    # aleta pectoral de atrás
    g.append(f"<path d='M 70 40 C 40 80 30 110 50 118 C 70 110 90 80 95 45 Z' fill='{mix('#7f939f', '#245d96', xr)}' stroke='{edge}' stroke-width='7' stroke-linejoin='round' transform='rotate({8*math.sin(t*3):.1f},80,45)'/>")
    # cuerpo
    g.append(f"<path d='{BODY}' fill='{body}' stroke='{edge}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='{BELLY}' fill='{belly}' opacity='{1 - 0.5*xr:.2f}'/>")
    # manchas moteadas del lomo
    if xr < 0.99:
        for sx, sy, sr in SPOTS:
            g.append(f"<ellipse cx='{sx:.0f}' cy='{sy:.0f}' rx='{sr:.1f}' ry='{sr*0.7:.1f}' fill='#55697a' opacity='{0.75*(1-xr):.2f}'/>")
    # rayos X: esqueleto y raíz del diente
    if xr > 0.01:
        a = xr
        g.append(f"<g opacity='{a:.2f}' fill='none' stroke='#f2fbff' stroke-linecap='round' stroke-linejoin='round'>")
        # columna
        for i in range(13):
            vx = 95 - i * 26
            vy = -28 + 0.0009 * (vx - 95) ** 2 * 0.6
            g.append(f"<rect x='{vx-9:.0f}' y='{vy-9:.0f}' width='18' height='18' rx='5' fill='#e6f6ff' stroke='none'/>")
        # costillas
        for i in range(6):
            rx_ = 70 - i * 30
            g.append(f"<path d='M {rx_} -24 Q {rx_+14} 20 {rx_-6} 58' stroke-width='6' opacity='0.8'/>")
        # cráneo y mandíbulas
        g.append("<path d='M 110 -30 C 120 -78 200 -82 228 -40 C 240 -22 246 -8 246 2 C 214 4 160 6 116 10 Z' fill='#e6f6ff' fill-opacity='0.35' stroke-width='8'/>")
        g.append("<path d='M 130 26 C 170 40 218 30 244 14' stroke-width='8'/>")
        g.append("<circle cx='176' cy='-20' r='20' stroke-width='6'/>")
        # raíz del colmillo dentro de la mandíbula superior
        g.append("<path d='M 118 -6 C 150 -16 200 -20 246 -18 L 246 6 C 200 6 150 4 118 -6 Z' fill='#fff3a8' stroke='#ffb800' stroke-width='7'/>")
        g.append("</g>")
    # aleta pectoral delantera
    g.append(f"<path d='M 95 45 C 70 90 66 122 90 128 C 110 118 124 86 122 48 Z' fill='{body}' stroke='{edge}' stroke-width='7' stroke-linejoin='round' transform='rotate({10*math.sin(t*3+0.6):.1f},110,48)'/>")
    # boca y ojo
    g.append(f"<path d='M 212 32 Q 230 34 246 22' fill='none' stroke='{edge}' stroke-width='6' stroke-linecap='round'/>")
    eo = 1 - xr
    g.append(f"<g opacity='{eo:.2f}'><circle cx='176' cy='-20' r='19' fill='#fff' stroke='{INK}' stroke-width='6'/>"
             f"<g transform='translate(181,-20) scale(1,{blink})'><circle r='11' fill='{INK}'/><circle cx='-4' cy='-5' r='4' fill='#fff'/></g>"
             f"<path d='M 158 -46 Q 176 -54 196 -46' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")
    g.append(f"<ellipse cx='150' cy='12' rx='16' ry='9' fill='#ff9aa8' opacity='{0.55*eo:.2f}'/>")
    g.append(tusk(xr, glow))
    g.append("</g>")
    return "".join(g), cx, cy


def frame(t):
    xr = seg(t, 7.0, 7.45)                      # rayos X
    dark = 0.45 * seg(t, 4.8, 6.9) + 0.35 * xr  # el agua se oscurece
    glow = seg(t, 6.0, 7.0) * 0.5 + xr * 0.6 + 0.15 * xr * math.sin(t * 9)
    z = 1 + 0.04 * seg(t, 0, 6.8) + 0.30 * seg(t, 7.0, 8.0)

    defs = (
        "<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'>"
        f"<stop offset='0' stop-color='{mix('#8fcdf5', '#4b78b5', dark)}'/><stop offset='1' stop-color='{mix('#eaf8ff', '#a9c6e8', dark)}'/></linearGradient>"
        "<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'>"
        f"<stop offset='0' stop-color='{mix('#4fc0e3', '#0d2d58', dark*1.2)}'/><stop offset='1' stop-color='{mix('#0f4f86', '#04112a', dark*1.2)}'/></linearGradient>"
        "<radialGradient id='tglow'><stop offset='0' stop-color='#fff6c4' stop-opacity='0.95'/><stop offset='0.5' stop-color='#ffd23f' stop-opacity='0.45'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>"
        "<radialGradient id='spot'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.55'/><stop offset='1' stop-color='#fffbe0' stop-opacity='0'/></radialGradient>"
    )
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # nubes suaves
    for i, (x0, y0, sc) in enumerate([(160, 330, 1.2), (760, 520, 1.0), (420, 760, 0.8)]):
        x = (x0 + t * (10 + 4 * i)) % 1400 - 200
        s.append(f"<g transform='translate({x:.0f},{y0}) scale({sc})' opacity='0.9'>"
                 f"<path d='M0 40 Q10 0 60 8 Q90 -30 140 0 Q190 -10 200 40 Z' fill='{mix('#ffffff', '#c7d6ea', dark)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # copos de nieve
    for sx, sy, sr, sp, ph in SNOW:
        y = (sy + t * sp) % 1050
        s.append(f"<circle cx='{sx + 14*math.sin(t + ph):.0f}' cy='{y:.0f}' r='{sr:.1f}' fill='#fff' opacity='0.8'/>")
    # icebergs y glaciar del horizonte
    ice = mix("#ffffff", "#b9cde6", dark); ish = mix("#bfe3f5", "#6f8fbf", dark)
    s.append(f"<path d='M -20 1060 L 60 960 L 130 990 L 210 900 L 300 980 L 360 1060 Z' fill='{ice}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M 210 900 L 240 1060 L 360 1060 L 300 980 Z' fill='{ish}'/>")
    s.append(f"<path d='M 690 1060 L 760 990 L 830 1010 L 900 940 L 980 1000 L 1100 1060 Z' fill='{ice}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M 900 940 L 930 1060 L 1100 1060 L 980 1000 Z' fill='{ish}'/>")
    # mar
    wave = " ".join(f"Q {x+45} {1058 + 10*math.sin(t*2 + x/90):.1f} {x+90} 1062" for x in range(-90, 1170, 90))
    s.append(f"<path d='M -90 1062 {wave} L 1170 1920 L -90 1920 Z' fill='url(#sea)' stroke='{INK}' stroke-width='{LW}'/>")
    # rayos de luz bajo el agua
    for i, x in enumerate((150, 420, 700, 950)):
        a = (0.10 + 0.05 * math.sin(t * 1.5 + i)) * (1 - dark)
        s.append(f"<path d='M {x-40} 1070 L {x+40} 1070 L {x+160} 1920 L {x-20} 1920 Z' fill='#e9fbff' opacity='{a:.2f}'/>")
    # témpanos flotando
    for x0, w, sp in ((520, 150, 12), (80, 110, 8)):
        x = (x0 + t * sp) % 1300 - 110
        bob = 5 * math.sin(t * 2 + x0)
        s.append(f"<path d='M {x} {1056+bob:.0f} L {x+20} {1030+bob:.0f} L {x+w-15} {1026+bob:.0f} L {x+w} {1056+bob:.0f} L {x+w-20} {1086+bob:.0f} L {x+15} {1084+bob:.0f} Z' "
                 f"fill='{ice}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # banco de peces lejano
    for fx, fy, fs in FISH:
        x = (fx - t * 60) % 1400 - 160
        s.append(f"<g transform='translate({x:.0f},{fy + 8*math.sin(t*3+fx):.0f}) scale({fs})' opacity='{0.8*(1-dark):.2f}'>"
                 f"<path d='M0 0 Q 20 -14 40 0 Q 20 14 0 0 Z M 40 0 L 54 -10 L 54 10 Z' fill='#ffcf5a' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/></g>")
    # fondo marino
    s.append(f"<path d='M -20 1860 Q 200 1820 420 1860 T 860 1850 T 1100 1860 L 1100 1940 L -20 1940 Z' fill='{mix('#2f6f78', '#0a2232', dark)}' stroke='{INK}' stroke-width='{LW}'/>")
    for rx, ry, rr in ((110, 1870, 42), (930, 1868, 52), (640, 1890, 34)):
        s.append(f"<ellipse cx='{rx}' cy='{ry}' rx='{rr}' ry='{rr*0.6:.0f}' fill='{mix('#5d7d85', '#13303e', dark)}' stroke='{INK}' stroke-width='7'/>")
    # foco desde arriba (tensión)
    sp = seg(t, 5.0, 6.6) * (1 - xr)
    if sp > 0.01:
        s.append(f"<ellipse cx='560' cy='1480' rx='520' ry='260' fill='url(#spot)' opacity='{sp:.2f}'/>")
    # rayos X: brillo de pantalla y rejilla
    if xr > 0.01:
        for gy in range(1100, 1920, 80):
            s.append(f"<line x1='0' y1='{gy}' x2='{W}' y2='{gy}' stroke='#5ec8ff' stroke-width='2' opacity='{0.18*xr:.2f}'/>")
    nw, ncx, ncy = narwhal(t, xr, glow)
    s.append(nw)
    # destellos alrededor de la base del colmillo en la revelación
    if xr > 0.01:
        bx, by = ncx + 1.05*246, ncy - 1.05*8
        for i in range(7):
            ang = -75 + i * 25 + 6 * math.sin(t * 3)
            r1, r2 = 55 + 8 * math.sin(t * 8 + i), 105 + 18 * math.sin(t * 6 + i)
            if i == 3: continue
            a = math.radians(ang)
            s.append(f"<line x1='{bx + r1*math.cos(a):.0f}' y1='{by + r1*math.sin(a):.0f}' x2='{bx + r2*math.cos(a):.0f}' y2='{by + r2*math.sin(a):.0f}' "
                     f"stroke='#ffe36b' stroke-width='9' stroke-linecap='round' opacity='{0.85*xr:.2f}'/>")
    # burbujas
    for bx_, by_, br, bs, ph in BUBBLES:
        y = 1920 - ((1920 - by_) + t * bs) % 820
        if y > 1080:
            s.append(f"<circle cx='{bx_ + 10*math.sin(t*2+ph):.0f}' cy='{y:.0f}' r='{br:.1f}' fill='#dff6ff' fill-opacity='0.25' stroke='#e9fbff' stroke-width='3' opacity='0.8'/>")
    # destello blanco al revelar
    fl = clamp(1 - abs(t - 7.0) / 0.3)
    cuerpo = "".join(s)
    fx_, fy_ = 830, 1480
    out = (f"<g transform='translate({fx_},{fy_}) scale({z:.4f}) translate({-fx_},{-fy_})'>{cuerpo}</g>"
           f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.7*fl:.2f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{out}</svg>")
