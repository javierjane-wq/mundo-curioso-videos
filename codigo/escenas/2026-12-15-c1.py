"""2026-12-15-c1 · Animales: el camaleón pantera no cambia de color sobre todo con pigmentos, sino
reorganizando una red de nanocristales de guanina en unas células de su piel (iridóforos). Tranquilo,
los cristales están juntos y reflejan luz azul que, con el pigmento amarillo, da el verde; excitado
(ante un rival o una hembra) separa los cristales y refleja colores de onda más larga: amarillo,
naranja, rojo (Teyssier et al., Nature Communications 6:6368, 2015; Universidad de Ginebra, 2015).

En una selva luminosa, un camaleón verde original entra caminando por una rama desde el fotograma 0
moviendo sus ojos de torreta y enrollando la cola. Una burbuja de lupa muestra los cristalitos azules
de su piel, muy juntos. Llega un rival por la derecha, los cristales se separan y se vuelven naranjas…
y en la REVELACION el camaleón entero se pone naranja y amarillo con un destello; el rival recula y la
cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.2    # el camaleón se vuelve naranja
MUSICA = 6

rng = np.random.default_rng(2015)
MOTAS = [(rng.uniform(0, W), rng.uniform(0, 1920), rng.uniform(3, 7), rng.uniform(15, 45), rng.uniform(0, 6.28)) for _ in range(45)]
CHISPAS = [(rng.uniform(0, 6.28), rng.uniform(170, 330), rng.uniform(6, 13)) for _ in range(22)]


def ybr(x):
    """Borde superior de la rama en x."""
    return 1590 - 70 * (x / W) + 18 * math.sin(x / 210)


def hoja(cx, cy, ang, sc, col, osc=None):
    c2 = osc or mix(col, "#0b3d1c", 0.35)
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({sc:.3f})'>"
            f"<path d='M0 0 C40 -40 120 -45 180 0 C120 45 40 40 0 0 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M8 0 L165 0' stroke='{c2}' stroke-width='6' stroke-linecap='round'/></g>")


def camaleon(t, x, y, sc, dirx, k, look, andar, uid, base=("#5cc94a", "#2f8f3a", "#e3f57a")):
    """Camaleón original de perfil (mira a +x si dirx=1). k: 0 verde -> 1 naranja."""
    body = mix(base[0], "#ff8a2a", k)
    band = mix(base[1], "#e8402a", k)
    belly = mix(base[2], "#ffe14a", k)
    dark = mix(mix(base[0], INK, 0.35), mix("#ff8a2a", INK, 0.35), k)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({sc * dirx:.3f},{sc:.3f})'>"]
    # sombra
    g.append("<ellipse cx='0' cy='175' rx='190' ry='16' fill='#000' opacity='0.18'/>")
    # cola enrollada hacia abajo (segmentos que se estrechan)
    cx0, cy0 = -245, 95
    curl = 0.06 * math.sin(t * 2.2)
    pts = []
    n = 46
    for i in range(n + 1):
        u = i / n
        a = math.radians(-48) - u * math.radians(560) * (1 + curl)
        r = lerp(118, 14, u ** 0.85)
        pts.append((cx0 + r * math.cos(a), cy0 + r * math.sin(a), lerp(36, 9, u)))
    pts[0] = (-160, 15, 36)
    for col, extra in ((INK, 2 * LW), (body, 0)):
        for i in range(n):
            x1, y1, w1 = pts[i]; x2, y2, _ = pts[i + 1]
            g.append(f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{col}' stroke-width='{w1 + extra:.1f}' stroke-linecap='round'/>")
    for i in range(6, n - 4, 6):
        x1, y1, w1 = pts[i]
        g.append(f"<circle cx='{x1:.1f}' cy='{y1:.1f}' r='{w1 * 0.28:.1f}' fill='{band}'/>")

    def pata(px, fase, lejos):
        o = 18 * math.sin(t * 9 + fase) * andar
        lift = max(0.0, math.sin(t * 9 + fase)) * 16 * andar
        col = dark if lejos else body
        fx, fy = px + 14 + o, 152 - lift
        d = f"M{px} 30 L{px + 38 + o * 0.5:.1f} 100 L{fx:.1f} {fy:.1f}"
        s = (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{30 + 2 * 6}' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='{d}' fill='none' stroke='{col}' stroke-width='30' stroke-linecap='round' stroke-linejoin='round'/>")
        # pie en pinza agarrando la rama
        s += (f"<path d='M{fx - 26:.1f} {fy + 4:.1f} Q{fx:.1f} {fy - 18:.1f} {fx + 26:.1f} {fy + 4:.1f} L{fx + 30:.1f} {fy + 24:.1f} "
              f"Q{fx:.1f} {fy + 6:.1f} {fx - 30:.1f} {fy + 24:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        return s
    # patas del lado lejano (detrás del cuerpo)
    g.append(pata(-80, 0.0, True)); g.append(pata(115, math.pi, True))
    # cuerpo
    cuerpo = "M-175 10 C-178 -100 -40 -150 80 -112 C140 -92 172 -40 165 12 C158 72 90 98 0 98 C-100 98 -172 72 -175 10 Z"
    g.append(f"<clipPath id='cb{uid}'><path d='{cuerpo}'/></clipPath>")
    g.append(f"<path d='{cuerpo}' fill='{body}'/>")
    g.append(f"<g clip-path='url(#cb{uid})'>")
    for bx in (-130, -60, 10, 80):
        g.append(f"<path d='M{bx} -160 C{bx + 25} -60 {bx - 10} 10 {bx + 20} 110 L{bx + 48} 110 C{bx + 22} 10 {bx + 58} -60 {bx + 34} -160 Z' fill='{band}' opacity='0.85'/>")
    g.append(f"<path d='M-190 52 C-100 30 20 40 180 22 L180 50 C20 70 -100 62 -190 80 Z' fill='{belly}'/>")
    for i in range(9):
        g.append(f"<circle cx='{-140 + i * 34}' cy='{-40 + 22 * math.sin(i * 1.7):.0f}' r='7' fill='{belly}' opacity='0.75'/>")
    g.append("</g>")
    g.append(f"<path d='{cuerpo}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cresta del lomo
    cr = []
    for i in range(10):
        bx = -150 + i * 24
        by = -6 - 118 * math.sin(math.pi * (i + 0.5) / 11.5) - 10 * (i / 10)
        cr.append(f"M{bx} {by + 14:.0f} L{bx + 10} {by - 10:.0f} L{bx + 22} {by + 14:.0f}")
    g.append(f"<path d='{' '.join(cr)}' fill='{belly}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # patas del lado cercano
    g.append(pata(-110, math.pi, False)); g.append(pata(88, 0.0, False))
    # cabeza con casco
    cab = "M110 -78 Q160 -128 222 -112 Q285 -88 318 -12 Q322 20 292 36 Q220 76 128 62 Q96 0 110 -78 Z"
    g.append(f"<path d='{cab}' fill='{body}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M150 -98 Q205 -125 250 -96' fill='none' stroke='{band}' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<path d='M314 2 Q262 30 186 24' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M140 40 Q210 58 280 34' fill='none' stroke='{belly}' stroke-width='9' stroke-linecap='round'/>")
    g.append(f"<circle cx='300' cy='-18' r='4' fill='{INK}'/>")
    # ojo de torreta
    ex, ey = 222, -42
    g.append(f"<circle cx='{ex}' cy='{ey}' r='44' fill='{body}' stroke='{INK}' stroke-width='{LW}'/>")
    for rr in (34, 24):
        g.append(f"<circle cx='{ex}' cy='{ey}' r='{rr}' fill='none' stroke='{band}' stroke-width='5'/>")
    parp = 0.15 if (t + uid * 0.7) % 2.9 < 0.13 else 1.0
    lx, ly = look
    g.append(f"<g transform='translate({ex + lx:.1f},{ey + ly:.1f}) scale(1,{parp})'>"
             f"<circle r='16' fill='#fff' stroke='{INK}' stroke-width='5'/><circle r='9' fill='{INK}'/>"
             f"<circle cx='-4' cy='-5' r='4' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    k = seg(t, 6.9, 7.7)               # cambio de color
    flash = seg(t, 7.0, 7.4) * (1 - seg(t, 7.6, 9.5))
    calido = seg(t, 7.0, 8.0)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'><defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#9fe3e8', '#ffd9a0', calido * 0.5)}'/>"
         f"<stop offset='0.5' stop-color='{mix('#c8f0c8', '#ffe8b0', calido * 0.5)}'/><stop offset='1' stop-color='{mix('#7fcf86', '#e8c070', calido * 0.4)}'/></linearGradient>",
         "<radialGradient id='luz'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.9'/><stop offset='1' stop-color='#fffbe0' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#fff2a0' stop-opacity='{0.85 * flash + 0.35 * calido:.3f}'/>"
         f"<stop offset='0.5' stop-color='#ffb040' stop-opacity='{0.5 * flash + 0.2 * calido:.3f}'/><stop offset='1' stop-color='#ff8030' stop-opacity='0'/></radialGradient>",
         "</defs>",
         "<rect width='1080' height='1920' fill='url(#sky)'/>"]
    # rayos de luz suaves entre la selva
    s.append("<circle cx='820' cy='260' r='420' fill='url(#luz)'/>")
    for i, a in enumerate((-30, -16, -4, 9)):
        op = 0.10 + 0.04 * math.sin(t * 1.3 + i)
        s.append(f"<path d='M820 260 L{820 + 1900 * math.sin(math.radians(a + 180)) - 80:.0f} 1900 L{820 + 1900 * math.sin(math.radians(a + 180)) + 80:.0f} 1900 Z' fill='#fffbe0' opacity='{op:.3f}'/>")
    # selva lejana (siluetas suaves, por debajo de y=950)
    s.append(f"<path d='M0 1080 Q90 940 200 1020 Q300 900 420 1000 Q540 910 650 990 Q780 890 880 980 Q990 920 1080 990 L1080 1920 L0 1920 Z' fill='{mix('#6cbf7a', '#c9b060', calido * 0.3)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.9'/>")
    s.append(f"<path d='M0 1230 Q140 1110 280 1190 Q400 1090 560 1180 Q700 1100 830 1170 Q960 1090 1080 1160 L1080 1920 L0 1920 Z' fill='{mix('#4fa862', '#b09a50', calido * 0.3)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # lianas en los bordes
    for lx, ln, ph in ((40, 900, 0), (1040, 760, 1.3), (150, 520, 2.1)):
        sw = 14 * math.sin(t * 1.4 + ph)
        s.append(f"<path d='M{lx} -10 Q{lx + sw:.0f} {ln / 2:.0f} {lx + sw * 1.6:.0f} {ln}' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<path d='M{lx} -10 Q{lx + sw:.0f} {ln / 2:.0f} {lx + sw * 1.6:.0f} {ln}' fill='none' stroke='#3c8a3e' stroke-width='8' stroke-linecap='round'/>")
        for j in range(1, 5):
            yy = ln * j / 5
            xx = lx + sw * 1.6 * (yy / ln) ** 2
            s.append(hoja(xx, yy, 40 + 50 * (j % 2) - 90 * (lx > 540) + 8 * math.sin(t * 2 + j), 0.32, '#5cbf4e'))

    cz = 1 + 0.15 * seg(t, 7.0, 8.0)
    s.append(f"<g transform='translate(470,1430) scale({cz:.4f}) translate(-470,-1430)'>")
    s.append("<ellipse cx='480' cy='1400' rx='{0:.0f}' ry='{0:.0f}' fill='url(#halo)'/>".format(lerp(150, 520, seg(t, 7.0, 7.9))))
    # rama
    top = " ".join(f"L{x} {ybr(x):.1f}" for x in range(-60, 1141, 60))
    bot = " ".join(f"L{x} {ybr(x) + 78 + 8 * math.sin(x / 90):.1f}" for x in range(1140, -61, -60))
    s.append(f"<path d='M-60 {ybr(-60):.1f} {top} {bot} Z' fill='#8a5a34' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for x in range(30, 1080, 130):
        s.append(f"<path d='M{x} {ybr(x) + 30:.0f} q30 -6 60 4' fill='none' stroke='#5e3a1e' stroke-width='6' stroke-linecap='round'/>")
    # ramita con hojas que cuelga de la rama
    for bx, ang in ((250, 120), (700, 70), (980, 110)):
        by = ybr(bx) + 70
        s.append(hoja(bx, by, ang + 6 * math.sin(t * 1.8 + bx), 0.55, '#58b84a'))
    # rival (entra por la derecha a los 4,6 s y recula en la revelación)
    rx = lerp(1400, 1060, seg(t, 4.5, 5.9)) + lerp(0, 110, seg(t, 7.5, 9.0))
    rsc = 0.78
    if rx < 1360:
        s.append(camaleon(t, rx, ybr(rx) - 150 * rsc, rsc, -1, 0.0, (10, -2), seg(t, 4.5, 5.9) * (1 - seg(t, 5.8, 6.0)) + seg(t, 7.5, 8.6) * (1 - seg(t, 8.6, 8.8)),
                          2, base=("#4fb8a0", "#2a7f78", "#c8f0d0")))
    # protagonista: entra caminando desde la izquierda
    px = lerp(-300, 400, seg(t, 0, 2.4))
    andar = 1 - seg(t, 2.2, 2.5)
    if t < 4.6:
        look = (lerp(-6, 10, 0.5 + 0.5 * math.sin(t * 1.7)), lerp(-8, 6, 0.5 + 0.5 * math.sin(t * 1.1 + 1)))
    else:
        look = (lerp(4, 18, seg(t, 4.6, 5.2)), lerp(-4, 2, seg(t, 4.6, 5.2)))
    hinch = 1.06 + 0.06 * seg(t, 6.6, 7.4) - 0.02 * seg(t, 7.6, 8.4)
    s.append(camaleon(t, px, ybr(px) - 150 * hinch, hinch, 1, k, look, andar, 1))
    # chispas de la revelación
    if t > 7.0:
        for a, r, sz in CHISPAS:
            q = seg(t, 7.0, 8.2)
            rr = r * (0.6 + 0.7 * q)
            cx = 500 + rr * math.cos(a + t * 0.4); cy = 1400 + rr * math.sin(a + t * 0.4) * 0.8
            op = (1 - seg(t, 8.5, 10)) * min(1, (t - 7.0) * 4)
            tw = sz * (0.7 + 0.3 * math.sin(t * 8 + a * 5))
            s.append(f"<path d='M{cx:.0f} {cy - tw:.0f} L{cx + tw * 0.3:.0f} {cy:.0f} L{cx:.0f} {cy + tw:.0f} L{cx - tw * 0.3:.0f} {cy:.0f} Z' fill='#fff5b0' opacity='{op:.2f}'/>")
    s.append("</g>")
    # hojas grandes del primer plano
    for cx, cy, ang, sc, col in ((-40, 1860, -20, 1.6, '#3f9a48'), (150, 1930, -60, 1.3, '#4caf50'),
                                 (1120, 1840, 200, 1.6, '#3f9a48'), (930, 1940, 235, 1.3, '#4caf50'),
                                 (560, 1990, -95, 1.0, '#378c40')):
        s.append(hoja(cx, cy, ang + 3 * math.sin(t * 1.5 + cx), sc, col))
    # lupa con los cristales de la piel
    lupa = rebote(t, 2.5, 0.5) * (1 - seg(t, 6.75, 7.05))
    if lupa > 0.01:
        mx, my, R = 640, 1110, 150
        sep = seg(t, 5.0, 6.6)
        d = lerp(26, 40, sep)
        ccol = mix("#4fb6ff", "#ffa53a", sep)
        fondo = mix("#1c3a52", "#2a1a3a", sep)
        bodyp = (440, 1400)
        s.append(f"<g transform='translate({mx},{my}) scale({lupa:.3f}) translate({-mx},{-my})'>")
        s.append(f"<path d='M{mx - 50} {my + R - 20} L{bodyp[0]} {bodyp[1] - 60} L{mx + 10} {my + R - 5} Z' fill='#ffffff' opacity='0.55' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
        s.append(f"<clipPath id='lp'><circle cx='{mx}' cy='{my}' r='{R}'/></clipPath>")
        s.append(f"<circle cx='{mx}' cy='{my}' r='{R}' fill='{fondo}'/>")
        s.append("<g clip-path='url(#lp)'>")
        nn = int(R * 1.3 / d) + 2
        for i in range(-nn, nn + 1):
            for j in range(-nn, nn + 1):
                cx = mx + (i + 0.5 * (j % 2)) * d + 2 * math.sin(t * 5 + i * 1.3 + j)
                cy = my + j * d * 0.866 + 2 * math.cos(t * 4.6 + j * 1.7 + i)
                if (cx - mx) ** 2 + (cy - my) ** 2 < (R + 20) ** 2:
                    s.append(f"<rect x='{cx - 10:.1f}' y='{cy - 6:.1f}' width='20' height='12' rx='3' fill='{ccol}' stroke='{mix("#dff3ff", "#fff0a0", sep)}' stroke-width='2.5' transform='rotate(30 {cx:.1f} {cy:.1f})'/>")
        s.append(f"<ellipse cx='{mx - 45}' cy='{my - 60}' rx='55' ry='26' fill='#fff' opacity='0.25' transform='rotate(-30 {mx - 45} {my - 60})'/>")
        s.append("</g>")
        s.append(f"<circle cx='{mx}' cy='{my}' r='{R}' fill='none' stroke='{INK}' stroke-width='{LW + 14}'/>")
        s.append(f"<circle cx='{mx}' cy='{my}' r='{R}' fill='none' stroke='#ffd23f' stroke-width='12'/>")
        s.append("</g>")
    # motas de polen flotando
    for x0, y0, r, sp, ph in MOTAS:
        yy = (y0 - t * sp) % 1920
        xx = x0 + 18 * math.sin(t * 0.9 + ph)
        op = 0.35 + 0.3 * math.sin(t * 3 + ph)
        col = mix('#fffbd0', '#ffe080', calido)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='{col}' opacity='{op:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
