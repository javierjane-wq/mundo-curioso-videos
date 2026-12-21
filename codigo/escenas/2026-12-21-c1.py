"""2026-12-21-c1 · Animales: el fondo del ojo del reno (tapetum lucidum, el «espejo» de detrás de la retina)
refleja luz dorada en verano y azul intenso en invierno; el cambio hace sus ojos más sensibles en la larga
oscuridad del invierno ártico (Stokkan et al., Proc. R. Soc. B 2013; UCL 2022; Smithsonian Magazine 2013).

Un reno original entra caminando por la tundra dorada del verano (flores, mariposas, sol bajo) y sus pupilas
brillan doradas. Llega el invierno: anochece, nieva, el suelo se vuelve blanco, sale la aurora… y en la
REVELACION las pupilas se abren y se encienden de azul con un gran resplandor mientras la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.2
MUSICA = 5

rng = np.random.default_rng(2112)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1050), rng.uniform(2, 5), rng.uniform(0, 6.28)) for _ in range(75)]
NIEVE = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 10), rng.uniform(110, 230), rng.uniform(0, 6.28)) for _ in range(90)]
FLORES = [(rng.uniform(20, W - 20), rng.uniform(1650, 1900), rng.uniform(0.7, 1.25), i % 3) for i in range(26)]
FLORES.sort(key=lambda f: f[1])
CHISPAS = [(rng.uniform(0, 6.28), rng.uniform(100, 190), rng.uniform(5, 10)) for _ in range(12)]
ABETOS = [(60, 1330, 1.0), (185, 1300, 0.72), (905, 1290, 0.78), (1030, 1325, 1.08), (780, 1275, 0.5)]


def linea(d, w, col, borde=8):
    """Trazo grueso con contorno."""
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{w + 2 * borde}' stroke-linecap='round' stroke-linejoin='round'/>",
            f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>")


def abeto(x, y, sc, inv):
    v = mix("#4f8a4c", "#27506a", inv)
    g = [f"<g transform='translate({x},{y}) scale({sc})'>",
         f"<rect x='-11' y='-20' width='22' height='60' fill='#6b4630' stroke='{INK}' stroke-width='7'/>"]
    for yy, w in ((0, 82), (-62, 66), (-120, 48)):
        g.append(f"<path d='M{-w} {yy} L0 {yy - 105} L{w} {yy} Q0 {yy + 20} {-w} {yy} Z' fill='{v}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        if inv > 0.02:
            g.append(f"<path d='M{-w * 0.5:.0f} {yy - 52} L0 {yy - 100} L{w * 0.5:.0f} {yy - 52} Q{w * 0.2:.0f} {yy - 38} 0 {yy - 54} Q{-w * 0.25:.0f} {yy - 36} {-w * 0.5:.0f} {yy - 52} Z' fill='#f4fbff' opacity='{inv:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def cuerna(lado, inv):
    """Cuerna de reno: viga larga en C, luchadera baja hacia delante y puntas arriba."""
    col = mix("#a9764a", "#d8bd94", inv)
    ds = ["M58 -118 C100 -175 205 -170 236 -235 C258 -285 246 -335 214 -372",
          "M112 -164 C108 -205 92 -228 62 -244", "M104 -198 C128 -212 134 -232 130 -254",
          "M238 -240 C276 -250 300 -270 308 -304", "M249 -296 C278 -310 290 -332 288 -362",
          "M243 -330 C214 -326 190 -334 176 -352"]
    ws = [25, 18, 14, 17, 16, 15]
    pares = [linea(d, w, col, 7) for d, w in zip(ds, ws)]
    return (f"<g transform='translate(0,-118) scale({lado * 1.1:.2f},0.76) translate(0,118)'>" + "".join(p[0] for p in pares) + "".join(p[1] for p in pares)
            + "</g>")


def ojo(x, t, inv, azul):
    parp = 1.0
    for tp in (1.35, 3.9, 6.35):
        d = abs(t - tp)
        if d < 0.11: parp = min(parp, max(0.08, d / 0.11))
    r = 60
    oro = seg(t, 2.5, 3.1) * (1 - seg(t, 5.3, 6.6))
    fondo = mix(mix("#3a2114", "#ffc52e", 0.35 * (1 - inv) + 0.65 * oro), "#1f7bff", azul)
    claro = mix(mix("#5a3522", "#fff1a0", 0.35 * (1 - inv) + 0.65 * oro), "#a9f1ff", azul)
    rx = lerp(33, 48, max(seg(t, 5.4, 6.8) * 0.6, azul)); ry = lerp(24, 46, max(seg(t, 5.4, 6.8) * 0.6, azul))
    pul = 1 + 0.03 * math.sin(t * 6) * max(oro, azul)
    return (f"<g transform='translate({x},0) scale(1,{parp:.3f})'>"
            f"<circle r='{r}' fill='#6d3f22' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle r='{r - 9}' fill='#8a532d'/>"
            f"<ellipse rx='{rx * pul:.1f}' ry='{ry * pul:.1f}' fill='{fondo}' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse rx='{rx * 0.6 * pul:.1f}' ry='{ry * 0.6 * pul:.1f}' fill='{claro}'/>"
            f"<circle cx='-20' cy='-23' r='12' fill='#fff'/><circle cx='20' cy='22' r='6' fill='#fff' opacity='0.85'/></g>")


def reno(t, inv, azul):
    anda = 1 - seg(t, 1.6, 2.1)
    x = lerp(350, 0, seg(t, -0.5, 2.0))
    paso = t * 9
    bob = 7 * abs(math.sin(paso)) * anda + 4 * math.sin(t * 2.2) * (1 - anda)
    piel = mix("#9a6238", "#a78467", inv); osc = mix(piel, "#3a2114", 0.38)
    crema = mix("#f2dfbf", "#fbf5ea", inv)
    g = [f"<g transform='translate({x:.1f},0)'>",
         "<ellipse cx='680' cy='1812' rx='330' ry='26' fill='#10203a' opacity='0.22'/>"]

    def pata(px, fase, lejos):
        o = 30 * math.sin(paso + fase) * anda
        lev = 22 * max(0, math.cos(paso + fase)) * anda
        c = osc if lejos else piel
        py = 1795 - (14 if lejos else 0) - lev
        d = f"M{px} 1590 L{px + o * 0.35 + 6:.1f} 1695 L{px + o:.1f} {py - 26:.1f}"
        a, b = linea(d, 44, c)
        return (a + b + f"<path d='M{px + o - 34:.1f} {py + 12:.1f} Q{px + o - 36:.1f} {py - 26:.1f} {px + o:.1f} {py - 30:.1f} Q{px + o + 32:.1f} {py - 26:.1f} {px + o + 30:.1f} {py + 12:.1f} Z' "
                f"fill='#3b2a26' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                f"<path d='M{px + o - 24:.1f} {py - 36:.1f} L{px + o + 24:.1f} {py - 36:.1f}' stroke='{crema}' stroke-width='16' stroke-linecap='round'/>")
    g.append(pata(585, 0.4, True) + pata(885, 3.5, True))
    # cola
    cw = 10 * math.sin(t * 5)
    g.append(f"<g transform='rotate({cw:.1f} 965 1500)'><path d='M950 1475 Q1015 1470 1022 1530 Q1018 1572 985 1578 Q955 1550 945 1520 Z' fill='{crema}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    g.append(f"<g transform='translate(0,{-bob:.1f})'>")
    # cuerpo y cuello
    cuerpo = "M470 1330 C560 1370 610 1408 700 1402 C800 1392 930 1390 968 1470 C996 1545 962 1640 900 1660 C790 1690 640 1690 560 1660 C480 1640 420 1560 410 1470 Z"
    g.append(f"<clipPath id='cr'><path d='{cuerpo}'/></clipPath><path d='{cuerpo}' fill='{piel}'/>")
    g.append(f"<g clip-path='url(#cr)'><path d='M520 1690 C600 1610 820 1620 1000 1600 L1000 1720 L500 1720 Z' fill='{crema}'/>"
             f"<path d='M930 1380 C905 1460 925 1540 1010 1590 L1030 1380 Z' fill='{crema}'/>"
             f"<path d='M640 1440 Q760 1420 880 1450' fill='none' stroke='{osc}' stroke-width='9' stroke-linecap='round' opacity='0.5'/>"
             f"<path d='M690 1480 Q770 1466 850 1488' fill='none' stroke='{osc}' stroke-width='8' stroke-linecap='round' opacity='0.4'/></g>")
    g.append(f"<path d='{cuerpo}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("</g>")
    g.append(pata(520, 3.5, False) + pata(830, 0.4, False))
    for px in (520, 830): g.append(f"<ellipse cx='{px}' cy='1572' rx='46' ry='36' fill='{piel}'/>")
    # melena blanca del pecho
    m = 6 * math.sin(t * 2.6)
    g.append(f"<path transform='translate(0,{-bob:.1f})' d='M300 1370 C268 1450 282 1530 {318 + m:.0f} 1590 L{352 + m:.0f} 1560 L{382 + m:.0f} 1640 L{420 + m:.0f} 1590 L{455 + m:.0f} 1655 L{488 + m:.0f} 1592 L{530 + m:.0f} 1622 L{545 + m:.0f} 1545 C592 1480 580 1410 545 1350 Z' "
             f"fill='{crema}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M350 1500 Q362 1530 {366 + m:.0f} 1552 M430 1520 Q436 1550 {434 + m:.0f} 1580 M505 1492 Q506 1525 {500 + m:.0f} 1548' fill='none' stroke='#cdb693' stroke-width='7' stroke-linecap='round'/>")
    # ---- cabeza de frente: origen entre los ojos
    ang = 3 * math.sin(t * 1.5) + 4 * math.sin(paso) * anda
    g.append(f"<g transform='translate(430,{1240 - bob * 1.2:.1f}) rotate({ang * (1 - 0.7 * azul):.2f})'>")
    g.append(cuerna(1, inv) + cuerna(-1, inv))
    ear = 9 * max(0, math.sin(t * 2.7)) ** 6
    for lado in (-1, 1):
        g.append(f"<g transform='scale({lado},1) rotate({ear:.1f} 120 -60)'><path d='M112 -88 C165 -128 232 -112 262 -62 C225 -22 160 -10 120 -28 Z' fill='{piel}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M140 -68 C172 -90 208 -84 232 -62 C204 -40 168 -36 142 -46 Z' fill='{crema}'/></g>")
    cab = "M0 -142 C82 -144 142 -98 148 -20 C152 44 116 92 104 140 C98 206 62 238 0 238 C-62 238 -98 206 -104 140 C-116 92 -152 44 -148 -20 C-142 -98 -82 -144 0 -142 Z"
    g.append(f"<path d='{cab}' fill='{piel}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M0 -128 C34 -100 30 -30 22 40 L-22 40 C-30 -30 -34 -100 0 -128 Z' fill='{osc}' opacity='0.55'/>")
    # hocico claro y peludo, nariz marrón
    g.append(f"<path d='M0 62 C62 60 94 100 96 146 C92 200 58 230 0 230 C-58 230 -92 200 -96 146 C-94 100 -62 60 0 62 Z' fill='{crema}'/>")
    g.append(f"<path d='M0 88 C44 86 66 104 60 130 C52 156 24 164 0 164 C-24 164 -52 156 -60 130 C-66 104 -44 86 0 88 Z' fill='#5a3a30' stroke='{INK}' stroke-width='7'/>"
             "<ellipse cx='-20' cy='106' rx='18' ry='7' fill='#a07a6a'/>"
             f"<ellipse cx='-32' cy='134' rx='9' ry='7' fill='{INK}'/><ellipse cx='32' cy='134' rx='9' ry='7' fill='{INK}'/>")
    g.append(f"<path d='M0 164 L0 182 M-40 180 Q-20 204 0 182 Q20 204 40 180' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # flequillo
    g.append(f"<path d='M-52 -138 Q-36 -92 -20 -112 Q-8 -78 6 -110 Q26 -84 52 -138 Q0 -164 -52 -138 Z' fill='{crema}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # resplandor de los ojos
    oro = seg(t, 2.5, 3.1) * (1 - seg(t, 5.3, 6.6))
    for lado in (-1, 1):
        if oro > 0.01: g.append(f"<circle cx='{lado * 90}' cy='0' r='{150 + 6 * math.sin(t * 5):.0f}' fill='url(#goro)' opacity='{oro:.2f}'/>")
        if azul > 0.01: g.append(f"<circle cx='{lado * 90}' cy='0' r='{lerp(80, 215, azul) + 8 * math.sin(t * 5):.0f}' fill='url(#gazul)' opacity='{azul:.2f}'/>")
        g.append(ojo(lado * 90, t, inv, azul).replace("translate(", "translate(", 1))
        g.append(f"<path d='M{lado * 46} -74 Q{lado * 92} -100 {lado * 138} -66' fill='none' stroke='{osc}' stroke-width='11' stroke-linecap='round'/>")
        br = max(oro, azul)
        if br > 0.05:
            c = "#e6fbff" if azul > 0.05 else "#fff6c0"
            for i, (a, rr, sz) in enumerate(CHISPAS):
                rr2 = rr * (0.75 + 0.35 * ((t * 0.5 + i * 0.13) % 1)); o = br * (1 - ((t * 0.5 + i * 0.13) % 1))
                px, py = lado * 90 + rr2 * math.cos(a), rr2 * math.sin(a)
                g.append(f"<path d='M{px:.0f} {py - sz * 1.7:.0f} L{px + sz * 0.45:.0f} {py - sz * 0.45:.0f} L{px + sz * 1.7:.0f} {py:.0f} L{px + sz * 0.45:.0f} {py + sz * 0.45:.0f} L{px:.0f} {py + sz * 1.7:.0f} L{px - sz * 0.45:.0f} {py + sz * 0.45:.0f} L{px - sz * 1.7:.0f} {py:.0f} L{px - sz * 0.45:.0f} {py - sz * 0.45:.0f} Z' fill='{c}' opacity='{o:.2f}'/>")
    # vaho en invierno
    if inv > 0.6:
        for i in range(2):
            u = (t * 0.55 + i * 0.5) % 1
            g.append(f"<circle cx='{-80 - 95 * u:.0f}' cy='{150 - 30 * u:.0f}' r='{16 + 30 * u:.0f}' fill='#fff' opacity='{0.42 * (1 - u) * inv:.2f}'/>")
    g.append("</g></g>")
    return "".join(g)


def mariposa(x, y, col, t, f):
    a = 0.35 + 0.65 * abs(math.sin(t * 11 + f))
    s = f"<g transform='translate({x:.0f},{y:.0f}) rotate({12 * math.sin(t * 2 + f):.0f})'>"
    for l in (-1, 1):
        s += (f"<g transform='scale({l * a:.2f},1)'><path d='M0 0 C10 -38 48 -40 46 -12 C44 6 18 8 0 0 C16 6 34 14 28 28 C20 38 4 22 0 0 Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    return s + f"<line x1='0' y1='-12' x2='0' y2='18' stroke='{INK}' stroke-width='7' stroke-linecap='round'/></g>"


def frame(t):
    inv = seg(t, 4.9, 6.7)
    azul = seg(t, 7.1, 7.6)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'><defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#4fb3e0', '#0a1238', inv)}'/>"
         f"<stop offset='0.42' stop-color='{mix('#a9dcec', '#1b2a66', inv)}'/><stop offset='0.68' stop-color='{mix('#ffe2a0', '#3b4f94', inv)}'/></linearGradient>",
         "<radialGradient id='sol'><stop offset='0' stop-color='#fff4c0' stop-opacity='0.95'/><stop offset='1' stop-color='#ffd76a' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='goro'><stop offset='0.3' stop-color='#ffd23f' stop-opacity='0.85'/><stop offset='1' stop-color='#ffb300' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='gazul'><stop offset='0.15' stop-color='#6fe0ff' stop-opacity='0.95'/><stop offset='0.5' stop-color='#2f7dff' stop-opacity='0.55'/><stop offset='1' stop-color='#1b4fff' stop-opacity='0'/></radialGradient>",
         "<linearGradient id='au' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#6a5cff' stop-opacity='0'/><stop offset='0.55' stop-color='#3fe0a8' stop-opacity='0.55'/><stop offset='1' stop-color='#5effb0' stop-opacity='0'/></linearGradient>",
         "</defs>"]
    z = 1 + 0.03 * seg(t, 2.4, 3.4) * (1 - seg(t, 4.8, 5.6)) + 0.20 * seg(t, 7.1, 8.0) + 0.02 * seg(t, 8, 10)
    kk = seg(t, 7.1, 8.0)
    s.append(f"<g transform='translate({lerp(430, 540, kk):.1f},{lerp(1240, 1255, kk):.1f}) scale({z:.4f}) translate(-430,-1240)'>")
    s.append("<rect x='-300' y='-300' width='1700' height='2500' fill='url(#sky)'/>")
    # estrellas
    if inv > 0.05:
        for x, y, r, f in STARS:
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{inv * (0.5 + 0.4 * math.sin(t * 3 + f)):.2f}'/>")
        for j, (yb, h) in enumerate(((820, 420), (1000, 330))):
            pts = [(x, yb + 60 * math.sin(x / 230 + t * 0.7 + j * 2)) for x in range(-150, 1351, 75)]
            arr = "L".join(f"{x} {y - h:.0f}" for x, y in pts); ab = "L".join(f"{x} {y:.0f}" for x, y in reversed(pts))
            s.append(f"<path d='M{arr}L{ab}Z' fill='url(#au)' opacity='{0.75 * inv:.2f}'/>")
    # sol bajo de verano que se pone
    sy = lerp(1010, 1420, seg(t, 3.6, 6.2))
    s.append(f"<circle cx='800' cy='{sy:.0f}' r='300' fill='url(#sol)' opacity='{1 - inv:.2f}'/>"
             f"<circle cx='800' cy='{sy:.0f}' r='78' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}' opacity='{1 - seg(t, 5.9, 6.4):.2f}'/>")
    # nubes
    for i, (cx, cy, sc) in enumerate(((180, 930, 1.0), (860, 860, 0.8))):
        s.append(f"<g transform='translate({cx + 16 * t:.0f},{cy}) scale({sc})' opacity='{1 - 0.85 * inv:.2f}'><path d='M-120 30 Q-130 -10 -82 -14 Q-60 -62 -8 -46 Q36 -78 68 -34 Q124 -36 120 30 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # montañas
    s.append(f"<path d='M-300 1290 L-60 1130 L90 1210 L270 1080 L450 1220 L610 1120 L800 1230 L960 1100 L1130 1210 L1400 1120 L1400 1500 L-300 1500 Z' fill='{mix('#8fa7c9', '#5067a6', inv)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for x, y in ((270, 1080), (610, 1120), (960, 1100), (-60, 1130)):
        s.append(f"<path d='M{x} {y + 5} L{x - 58} {y + 47} L{x - 24} {y + 42} L{x} {y + 62} L{x + 24} {y + 40} L{x + 52} {y + 46} Z' fill='#fff'/>")
    s.append(f"<path d='M-300 1330 Q100 1250 480 1300 T1400 1270 L1400 2200 L-300 2200 Z' fill='{mix('#c9b04a', '#b9cdf0', inv)}' stroke='{INK}' stroke-width='{LW}'/>")
    for a in ABETOS: s.append(abeto(*a, inv))
    s.append(f"<path d='M-300 1600 Q200 1530 600 1580 T1400 1550 L1400 2200 L-300 2200 Z' fill='{mix('#8dbb4a', '#eaf3ff', inv)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-300 1790 Q250 1720 640 1780 T1400 1750 L1400 2200 L-300 2200 Z' fill='{mix('#79a93e', '#d3e3fb', inv)}'/>")

    def flor(x, y, sc, c):
        alto = 1 - seg(t, 4.9, 6.0)
        if alto < 0.03: return ""
        col = ("#ff7ab0", "#ffffff", "#b98cff")[c]; sw = 6 * math.sin(t * 2.4 + x)
        p = "".join(f"<circle cx='{13 * math.cos(k * 1.2566):.1f}' cy='{13 * math.sin(k * 1.2566):.1f}' r='10' fill='{col}' stroke='{INK}' stroke-width='4'/>" for k in range(5))
        return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc * alto:.2f})'><path d='M0 0 Q{sw * 0.3:.1f} -26 {sw:.1f} -50' stroke='#3f7a2c' stroke-width='8' fill='none' stroke-linecap='round'/>"
                f"<g transform='translate({sw:.1f},-56)'>{p}<circle r='8' fill='#ffd23f' stroke='{INK}' stroke-width='4'/></g></g>")
    for f in FLORES:
        if f[1] < 1790: s.append(flor(*f))
    s.append(reno(t, inv, azul))
    for f in FLORES:
        if f[1] >= 1790: s.append(flor(*f))
    if inv < 0.98:
        o = 1 - seg(t, 4.6, 5.6); up = 260 * seg(t, 4.6, 5.6)
        s.append(f"<g opacity='{o:.2f}'>" + mariposa(890 + 60 * math.sin(t * 1.1), 1240 + 40 * math.sin(t * 2.3) - up, "#ff9a3c", t, 0)
                 + mariposa(150 + 50 * math.sin(t * 1.4 + 1), 1560 + 36 * math.sin(t * 2 + 2) - up, "#fff06a", t, 2) + "</g>")
    s.append("</g>")
    # nieve por delante
    if t > 4.7:
        ns = seg(t, 4.7, 6.2)
        for x, y, r, v, f in NIEVE:
            yy = (y + v * t) % (H + 40) - 20
            s.append(f"<circle cx='{x + 26 * math.sin(t * 1.3 + f):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fff' opacity='{ns * (0.85 if yy > 1000 else 0.5):.2f}'/>")
    # destello azul de la revelación
    fl = seg(t, 7.1, 7.25) * (1 - seg(t, 7.25, 7.9))
    if fl > 0.01: s.append(f"<rect width='1080' height='1920' fill='#8fdcff' opacity='{0.5 * fl:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
