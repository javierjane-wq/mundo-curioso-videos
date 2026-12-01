"""Récord: un avión de papel (un solo folio A4) voló 98,43 m, casi lo que mide un campo de fútbol.

0-2,3 s  un avión de papel (personaje original con cara, papel de cuaderno) entra planeando desde la izquierda
         sobre un campo de césped.
2,3-4,5 s  vuelo normal: va perdiendo altura y casi aterriza junto al primer cono (unos pocos metros).
4,5-6,8 s  una racha lo levanta y empieza a volar lejos: el campo y los conos pasan a toda velocidad.
6,8 s    REVELACION: cielo dorado, rayos y confeti, zoom de cámara; aparece la portería del otro extremo
         del campo y el avión llega hasta ella.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 6.8    # el avión llega lejísimos: golpe musical
MUSICA = 6

rng = np.random.default_rng(1225)
NUBES = [(rng.uniform(-100, 1100), rng.uniform(200, 900), rng.uniform(0.8, 1.4), rng.uniform(8, 18)) for _ in range(5)]
CONFETI = [(rng.uniform(0, W), rng.uniform(-200, 900), rng.uniform(0, 6.28), rng.uniform(140, 260),
            ["#ff5a5f", "#ffd23f", "#4fc3f7", "#7ed957", "#ff9f1c", "#c77dff"][i % 6]) for i in range(46)]
MATAS = [(rng.uniform(0, 4200), rng.uniform(1600, 1890), rng.uniform(0.8, 1.4)) for _ in range(40)]
ARBOLES = [(x, rng.uniform(0.75, 1.15)) for x in range(-100, 5200, 260)]
GOAL_X = 3605          # posición de la portería en el mundo


def camx(t):
    """Desplazamiento de la cámara (en píxeles del mundo)."""
    return 120 * seg(t, 0, 4.5) + 2400 * seg(t, 4.7, 6.8) + 175 * max(0.0, t - 6.8)


def plano(t):
    """Posición en pantalla, giro y estado del avión."""
    if t < 2.3:
        x = lerp(30, 400, ease(t / 2.3)); y = 1230 + 18 * math.sin(t * 3)
        r = -4 + 3 * math.sin(t * 2.6)
    elif t < 4.5:
        k = seg(t, 2.3, 4.5)
        x = lerp(400, 500, k); y = lerp(1236, 1505, k ** 1.6)
        r = lerp(-2, 14, k)
    elif t < 6.8:
        k = seg(t, 4.5, 5.6)
        x = lerp(500, 520, k); y = lerp(1505, 1190, k) + 10 * math.sin(t * 9) * seg(t, 5.5, 6.0)
        r = lerp(14, -10, seg(t, 4.5, 5.3)) + 4 * seg(t, 5.3, 6.1)
    else:
        k = seg(t, 6.8, 9.4)
        x = lerp(520, 470, k); y = lerp(1190, 1380, k ** 1.4) + 8 * math.sin(t * 4)
        r = lerp(-6, 9, k)
    return x, y, r


def avion(t, x, y, r):
    blink = 0.12 if (t % 2.6) > 2.45 else 1.0
    worry = seg(t, 3.2, 4.1) * (1 - seg(t, 4.7, 5.1))
    look_y = 6 * worry
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale(1.8)'>"]
    # sombra suave en el ala del fondo
    g.append(f"<path d='M160 -5 L-130 -112 L-96 -40 Z' fill='#cfd8e6' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # quilla (parte de abajo, plegada)
    g.append(f"<path d='M160 -5 L-110 18 L-86 66 Z' fill='#e4ebf5' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # ala cercana (la "cara")
    g.append(f"<path d='M160 -5 L-150 -78 L-110 18 Z' fill='#fdfdfb' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # líneas de cuaderno sobre el ala
    for i, f in enumerate((0.25, 0.45, 0.65, 0.85)):
        x1 = lerp(160, -150, f); y1 = lerp(-5, -78, f)
        x2 = lerp(160, -110, f); y2 = lerp(-5, 18, f)
        g.append(f"<line x1='{x1:.1f}' y1='{y1 + 5:.1f}' x2='{x2:.1f}' y2='{y2 - 4:.1f}' stroke='#9cc7ef' stroke-width='2.5'/>")
    g.append(f"<line x1='{lerp(160, -150, 0.12):.1f}' y1='{lerp(-5, -78, 0.12) + 4:.1f}' x2='{lerp(160, -110, 0.12):.1f}' y2='{lerp(-5, 18, 0.12) - 3:.1f}' stroke='#f29ca3' stroke-width='2.5'/>")
    # pliegue central
    g.append(f"<path d='M160 -5 L-128 -30' stroke='{INK}' stroke-width='3' opacity='0.55'/>")
    # ojos
    for ex, ey in ((-48, -28), (2, -20)):
        g.append(f"<ellipse cx='{ex}' cy='{ey}' rx='13' ry='{15 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='4'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + 4}' cy='{ey + 2 + look_y:.1f}' r='7' fill='{INK}'/>"
                     f"<circle cx='{ex + 6}' cy='{ey - 1 + look_y:.1f}' r='2.5' fill='#fff'/>")
    # mejillas y boca (sonrisa / boca de "¡oh!")
    g.append(f"<ellipse cx='-70' cy='-6' rx='9' ry='5' fill='#ff9aa8' opacity='0.8'/>")
    g.append(f"<ellipse cx='20' cy='-2' rx='8' ry='5' fill='#ff9aa8' opacity='0.8'/>")
    if worry > 0.5:
        g.append(f"<ellipse cx='-22' cy='-2' rx='7' ry='9' fill='{INK}'/>")
    else:
        g.append(f"<path d='M-34 -6 Q-22 6 -10 -4' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rev = seg(t, 6.65, 7.1)
    cx = camx(t)
    top = mix("#6cc0f0", "#ff9e4f", rev); mid = mix("#a8dcf8", "#ffc875", rev); low = mix("#dff4ff", "#ffe9b0", rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#fff8d6' stop-opacity='{0.9 * rev:.3f}'/><stop offset='0.5' stop-color='#ffd76a' stop-opacity='{0.45 * rev:.3f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    px, py, pr = plano(t)
    z = 1 + 0.14 * seg(t, 6.7, 9.0)
    s.append(f"<g transform='translate({px:.1f},{py:.1f}) scale({z:.4f}) translate({-px:.1f},{-py:.1f})'>")
    # sol
    s.append(f"<circle cx='860' cy='560' r='{lerp(80, 95, rev):.0f}' fill='{mix('#fff4b8', '#fff1c9', rev)}' stroke='{mix('#ffc94a', '#ff9a3c', rev)}' stroke-width='9'/>")
    # nubes (parallax lento)
    for nx, ny, sc, sp in NUBES:
        xx = (nx - cx * 0.08 - t * sp) % 1400 - 200
        col = mix("#ffffff", "#ffe2c2", rev)
        s.append(f"<g transform='translate({xx:.0f},{ny:.0f}) scale({sc:.2f})'>"
                 f"<path d='M0 60 Q-10 10 40 15 Q60 -30 110 0 Q160 -25 180 25 Q230 25 220 60 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # rayos de luz en la revelación (detrás del avión)
    if rev > 0.01:
        rays = []
        for i in range(14):
            a = math.radians(i * 360 / 14 + t * 18)
            a2 = a + math.radians(9)
            rays.append(f"M{px:.0f} {py:.0f} L{px + 1400 * math.cos(a):.0f} {py + 1400 * math.sin(a):.0f} L{px + 1400 * math.cos(a2):.0f} {py + 1400 * math.sin(a2):.0f} Z")
        s.append(f"<path d='{' '.join(rays)}' fill='#fff6c8' opacity='{0.35 * rev:.2f}'/>")
    # colinas lejanas con árboles (parallax medio)
    hill = mix("#7fcf6a", "#b9c25a", rev)
    s.append(f"<path d='M0 1330 Q180 1250 380 1300 T780 1280 T1080 1300 L1080 1500 L0 1500 Z' fill='{hill}' stroke='{INK}' stroke-width='{LW}'/>")
    for ax, sc in ARBOLES:
        xx = (ax - cx * 0.35) % 1560 - 240
        yy = 1310
        s.append(f"<g transform='translate({xx:.0f},{yy}) scale({sc:.2f})'>"
                 f"<rect x='-9' y='-10' width='18' height='50' fill='#8a5a3b' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='0' cy='-40' r='44' fill='{mix('#3f9e4a', '#7f9d3a', rev)}' stroke='{INK}' stroke-width='6'/></g>")
    # valla publicitaria lisa / grada baja (sin texto)
    s.append(f"<rect x='-10' y='1400' width='1100' height='60' fill='{mix('#2f6fb3', '#3a5f9a', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(-1, 12):
        bx = (i * 120 - cx) % 1440 - 120
        s.append(f"<rect x='{bx:.0f}' y='1412' width='70' height='36' rx='6' fill='{mix('#4c8fd6', '#5a7fc0', rev)}' stroke='{INK}' stroke-width='4'/>")
    # césped con franjas de cortacésped que pasan con la cámara
    s.append(f"<rect x='0' y='1460' width='{W}' height='{H - 1460}' fill='{mix('#56b947', '#6fb03f', rev)}'/>")
    for i in range(-2, 14):
        bx = (i * 220 - cx) % 3080 - 440
        if i % 2 == 0:
            s.append(f"<path d='M{bx:.0f} 1460 L{bx + 110:.0f} 1460 L{bx + 40:.0f} 1920 L{bx - 70:.0f} 1920 Z' fill='{mix('#4aa83d', '#62a036', rev)}'/>")
    s.append(f"<line x1='0' y1='1460' x2='{W}' y2='1460' stroke='{INK}' stroke-width='{LW}'/>")
    # línea de banda blanca
    s.append(f"<rect x='-10' y='1540' width='1100' height='16' fill='#f7f7f2' stroke='{INK}' stroke-width='4'/>")
    # matas de hierba
    for mx, my, sc in MATAS:
        xx = (mx - cx * 1.2) % 4200 - 300
        if -60 < xx < 1140:
            sw = 5 * math.sin(t * 3 + mx)
            s.append(f"<g transform='translate({xx:.0f},{my:.0f}) scale({sc:.2f})'><path d='M-18 0 L{-12 + sw:.0f} -34 L-4 0 L{2 + sw:.0f} -44 L8 0 L{18 + sw:.0f} -30 L22 0 Z' fill='#3e9a34' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/></g>")
    # conos de distancia (uno cada 420 px del mundo)
    for i in range(0, 12):
        wx = 760 + i * 420
        xx = wx - cx
        if -80 < xx < 1160:
            s.append(f"<g transform='translate({xx:.0f},1600)'><ellipse cx='0' cy='40' rx='48' ry='12' fill='#000' opacity='0.18'/>"
                     f"<path d='M-40 36 L-14 -50 L14 -50 L40 36 Z' fill='#ff8a1f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                     f"<path d='M-26 -6 L26 -6 L31 10 L-31 10 Z' fill='#fff'/>"
                     f"<rect x='-52' y='30' width='104' height='14' rx='5' fill='#ff8a1f' stroke='{INK}' stroke-width='5'/></g>")
    # portería del fondo del campo
    gx = GOAL_X - cx
    if gx < 1300:
        s.append(f"<g transform='translate({gx:.0f},1560)'>")
        net = []
        for k in range(0, 9):
            net.append(f"M{40 + k * 30} -300 L{-40 + k * 30 + 60} 40")
        for k in range(0, 12):
            net.append(f"M40 {-300 + k * 30} L320 {-300 + k * 30}")
        s.append(f"<path d='M40 -300 L320 -300 L320 40 L40 40 Z' fill='#ffffff' opacity='0.25'/>")
        s.append(f"<path d='{' '.join(net)}' stroke='#e9eef2' stroke-width='3' opacity='0.9'/>")
        s.append(f"<rect x='18' y='-320' width='26' height='364' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<rect x='18' y='-320' width='310' height='24' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<path d='M320 -300 L360 40' stroke='{INK}' stroke-width='7'/>")
        s.append("</g>")
    # estela punteada del vuelo
    hist = []
    for k in range(0, 40):
        tk = t - k * 0.06
        if tk < 0: break
        hx, hy, _ = plano(tk)
        hx -= (cx - camx(tk))
        hist.append((hx - 150, hy + 4))
    if len(hist) > 1:
        d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in hist)
        s.append(f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='9' stroke-dasharray='18 16' stroke-linecap='round' opacity='0.85'/>")
    # ráfaga de viento que lo levanta
    gust = seg(t, 4.3, 4.8) * (1 - seg(t, 5.7, 6.3))
    if gust > 0.01:
        for i, oy in enumerate((-60, 10, 80)):
            ox = (t * 900 + i * 220) % 1300 - 300
            s.append(f"<path d='M{ox:.0f} {py + oy:.0f} q60 -30 120 0 t120 0 q40 -40 0 -60' fill='none' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='{0.8 * gust:.2f}'/>")
    # líneas de velocidad
    spd = seg(t, 4.9, 5.4) * (1 - seg(t, 6.7, 7.6))
    if spd > 0.01:
        for i in range(8):
            ly = 1080 + i * 95
            lx = (-t * 2600 + i * 377) % 1500 - 300
            s.append(f"<line x1='{lx:.0f}' y1='{ly}' x2='{lx + 260:.0f}' y2='{ly}' stroke='#ffffff' stroke-width='7' stroke-linecap='round' opacity='{0.7 * spd:.2f}'/>")
    # halo y avión
    s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{lerp(120, 420, rev):.0f}' fill='url(#halo)'/>")
    s.append(avion(t, px, py, pr))
    s.append("</g>")
    # confeti en la revelación
    if t > 6.8:
        k = t - 6.8
        for cx0, cy0, ph, sp, col in CONFETI:
            yy = 1000 + (cy0 + 200) * 0.3 + k * sp
            xx = cx0 + 30 * math.sin(k * 3 + ph)
            if yy < H:
                s.append(f"<rect x='{xx:.0f}' y='{yy:.0f}' width='22' height='12' rx='3' fill='{col}' stroke='{INK}' stroke-width='3' transform='rotate({(k * 200 + ph * 50) % 360:.0f} {xx:.0f} {yy:.0f})'/>")
    s.append("</svg>")
    return "".join(s)
