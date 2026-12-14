"""2026-12-14-c2 · Cuerpo humano: los bebés nacen con la rótula de cartílago, no de hueso.

Un bebé gatea por su cuarto hasta el centro de la alfombra; una lupa de rayos X aparece sobre
su rodilla: se ven el fémur y la tibia blancos, pero donde debería estar la rótula de hueso
solo hay un hueco... y en la REVELACION brilla una rótula azul translúcida de cartílago
(la habitación se oscurece, la lupa crece y la cámara se acerca).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.0    # la rótula de cartílago se ilumina: golpe musical
MUSICA = 5

SKIN = "#ffcfa6"; SKIN_D = "#f0b48a"; ONESIE = "#7ec8f2"; ONESIE_D = "#5aa9d8"
rng = np.random.default_rng(14)
SPARK = [(rng.uniform(0, 6.28), rng.uniform(150, 260), rng.uniform(5, 10), rng.uniform(0, 3)) for _ in range(16)]
MOTES = [(rng.uniform(0, W), rng.uniform(1050, 1900), rng.uniform(3, 6), rng.uniform(15, 40)) for _ in range(26)]
STARS_WALL = [(90, 260), (300, 470), (980, 300), (760, 560), (180, 760), (940, 820), (520, 180), (620, 900)]

S = 1.22            # escala del bebé
KNEE = (-78, -36)   # rodilla de la pierna cercana (coordenadas locales del bebé)


def limb(x1, y1, x2, y2, w, col):
    """Extremidad redondeada con contorno grueso (dos trazos)."""
    return (f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{INK}' stroke-width='{w + 2 * LW}' stroke-linecap='round'/>"
            f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{col}' stroke-width='{w}' stroke-linecap='round'/>")


def baby_x(t):
    return lerp(-260, 470, seg(t, 0, 4.2))


def baby(t):
    crawl = 1 - seg(t, 3.6, 4.4)            # gatea al principio y luego se para
    p = t * 2 * math.pi * 1.6
    sw = 26 * math.sin(p) * crawl           # vaivén de brazos/piernas (marcha en diagonal)
    lift = lambda ph: max(0.0, math.sin(p + ph)) * 16 * crawl
    bob = 6 * math.sin(2 * p) * crawl + 3 * math.sin(t * 2.4)
    blink = 0.12 if (t % 2.7) < 0.13 else 1.0
    x = baby_x(t)
    g = [f"<g transform='translate({x:.1f},1660) scale({S})'>",
         f"<ellipse cx='0' cy='6' rx='270' ry='26' fill='#000' opacity='0.18'/>"]
    # brazo y pierna lejanos (más oscuros)
    g.append(limb(-110, -205 + bob, KNEE[0] - 30 - sw, KNEE[1] - 4, 70, SKIN_D))
    g.append(limb(KNEE[0] - 30 - sw, KNEE[1] - 4, -270 - sw, -30, 56, SKIN_D))
    g.append(f"<ellipse cx='{-290 - sw:.1f}' cy='-36' rx='34' ry='24' fill='{SKIN_D}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(limb(70, -200 + bob, 60 - sw, -22 - lift(math.pi), 52, SKIN_D))
    g.append(f"<ellipse cx='{68 - sw:.1f}' cy='{-18 - lift(math.pi):.1f}' rx='36' ry='20' fill='{SKIN_D}' stroke='{INK}' stroke-width='{LW}'/>")
    # cuerpo (pelele) con culete de pañal
    g.append(f"<g transform='translate(0,{bob:.1f})'>")
    g.append(f"<ellipse cx='-150' cy='-225' rx='82' ry='78' fill='{ONESIE}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-190 -300 Q-20 -330 120 -290 Q170 -230 120 -150 Q-20 -125 -190 -150 Z' fill='{ONESIE}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-205 -210 Q-150 -175 -95 -205' fill='none' stroke='{ONESIE_D}' stroke-width='8' stroke-linecap='round'/>")
    for bx in (-40, 20, 80):
        g.append(f"<circle cx='{bx}' cy='-232' r='11' fill='#fff' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    # pierna cercana: muslo vertical, rodilla en el suelo, pantorrilla hacia atrás
    g.append(limb(-100, -200 + bob, KNEE[0] + sw, KNEE[1], 82, SKIN))
    g.append(limb(KNEE[0] + sw, KNEE[1], -250 + sw, -32, 64, SKIN))
    g.append(f"<path d='M{-118 + sw:.1f} -128 Q{-78 + sw:.1f} -112 {-50 + sw:.1f} -138' fill='none' stroke='{ONESIE}' stroke-width='0'/>")
    g.append(f"<ellipse cx='{-276 + sw:.1f}' cy='-42' rx='38' ry='27' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}' transform='rotate(-18 {-276 + sw:.1f} -42)'/>")
    for tx in (-300, -287, -274):
        g.append(f"<circle cx='{tx + sw:.1f}' cy='-66' r='9' fill='{SKIN}' stroke='{INK}' stroke-width='5'/>")
    # manga corta del pelele sobre el muslo
    g.append(f"<path d='M-150 -230 Q-100 -150 -50 -228' fill='{ONESIE}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' transform='translate(0,{bob:.1f})'/>")
    # cabeza
    hx, hy = 205, -300 + bob * 1.2
    g.append(f"<g transform='translate({hx:.1f},{hy:.1f}) rotate({3 * math.sin(t * 1.7):.1f})'>")
    g.append(f"<circle r='122' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>")
    curl = 8 * math.sin(t * 5)
    g.append(f"<path d='M-20 -118 Q-10 {-175 + curl:.1f} 30 -160 Q55 -145 30 -128' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<path d='M-70 -98 Q-40 -125 -5 -118' fill='none' stroke='#c98b5a' stroke-width='12' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='-55' cy='5' rx='24' ry='30' fill='{SKIN}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-60 -5 Q-48 5 -60 18' fill='none' stroke='{SKIN_D}' stroke-width='6' stroke-linecap='round'/>")
    look = lerp(0, -10, seg(t, 5.0, 5.8))   # mira hacia la lupa
    g.append(f"<g transform='translate({52:.1f},-20) scale(1,{blink})'>"
             f"<ellipse cx='0' cy='0' rx='25' ry='31' fill='{INK}'/>"
             f"<circle cx='{-6 + look * 0.3:.1f}' cy='-11' r='9' fill='#fff'/><circle cx='6' cy='8' r='4' fill='#fff'/></g>")
    g.append(f"<path d='M28 -70 Q52 -82 76 -68' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<circle cx='68' cy='38' r='22' fill='#ff9aa8' opacity='0.75'/>")
    g.append(f"<path d='M118 2 Q134 14 120 26' fill='{SKIN}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    mo = 1 + 0.5 * seg(t, 7.0, 7.4)
    g.append(f"<path d='M84 56 Q104 {56 + 22 * mo:.1f} 118 52' fill='#c0392b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append("</g>")
    # brazo cercano (delante)
    g.append(limb(95, -205 + bob, 115 + sw, -22 - lift(0), 56, SKIN))
    g.append(f"<ellipse cx='{124 + sw:.1f}' cy='{-18 - lift(0):.1f}' rx='40' ry='22' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M45 -235 Q95 -170 140 -228' fill='{ONESIE}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' transform='translate(0,{bob:.1f})'/>")
    g.append("</g>")
    return "".join(g)


def lens(t, kx, ky):
    """Lupa de rayos X sobre la rodilla."""
    a = rebote(t, 4.9, 0.6)
    if a <= 0:
        return ""
    rev = seg(t, 6.8, 7.6)
    r = 165 * a + 45 * rev
    s = [f"<defs><clipPath id='lc'><circle cx='{kx:.1f}' cy='{ky:.1f}' r='{r:.1f}'/></clipPath>"
         f"<radialGradient id='cart'><stop offset='0' stop-color='#e8fbff'/><stop offset='0.55' stop-color='#7fdcff'/><stop offset='1' stop-color='#2f9be0'/></radialGradient>"
         f"<radialGradient id='cglow'><stop offset='0' stop-color='#9eeaff' stop-opacity='{0.9 * rev:.3f}'/><stop offset='1' stop-color='#3fb7ff' stop-opacity='0'/></radialGradient></defs>"]
    if rev > 0:
        s.append(f"<defs><radialGradient id='halo'><stop offset='0' stop-color='#bdf2ff' stop-opacity='{0.75 * rev:.3f}'/><stop offset='0.6' stop-color='#5cc8ff' stop-opacity='{0.35 * rev:.3f}'/><stop offset='1' stop-color='#3fa0ff' stop-opacity='0'/></radialGradient></defs>"
                 f"<circle cx='{kx:.1f}' cy='{ky:.1f}' r='{r * 2.1:.1f}' fill='url(#halo)'/>")
    # mango de la lupa
    hx, hy = kx + r * 0.72, ky + r * 0.72
    s.append(limb(hx, hy, hx + 120 * a, hy + 120 * a, 46, "#ff8a3d"))
    s.append(f"<g clip-path='url(#lc)'>")
    s.append(f"<rect x='{kx - 300:.0f}' y='{ky - 300:.0f}' width='600' height='600' fill='{mix('#10304f', '#0b2440', rev)}'/>")
    # silueta de la pierna (tejido blando)
    sc = r / 165
    def P(x, y): return kx + x * sc, ky + y * sc
    x1, y1 = P(-30, -400); x2, y2 = P(0, 0); x3, y3 = P(-400, 10)
    s.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#2e5f8a' stroke-width='{150 * sc:.0f}' stroke-linecap='round'/>")
    s.append(f"<line x1='{x2:.0f}' y1='{y2:.0f}' x2='{x3:.0f}' y2='{y3:.0f}' stroke='#2e5f8a' stroke-width='{125 * sc:.0f}' stroke-linecap='round'/>")
    # fémur (vertical) y tibia (horizontal), blancos como en una radiografía
    bone = "#f4f7fb"
    fx, fy = P(-22, -330); fx2, fy2 = P(-12, -40)
    s.append(f"<line x1='{fx:.0f}' y1='{fy:.0f}' x2='{fx2:.0f}' y2='{fy2:.0f}' stroke='{INK}' stroke-width='{58 * sc + 10:.0f}' stroke-linecap='round'/>"
             f"<line x1='{fx:.0f}' y1='{fy:.0f}' x2='{fx2:.0f}' y2='{fy2:.0f}' stroke='{bone}' stroke-width='{58 * sc:.0f}' stroke-linecap='round'/>")
    cx_, cy_ = P(-14, -38)
    s.append(f"<ellipse cx='{cx_:.0f}' cy='{cy_:.0f}' rx='{52 * sc:.0f}' ry='{40 * sc:.0f}' fill='{bone}' stroke='{INK}' stroke-width='6'/>")
    tx, ty = P(-60, 28); tx2, ty2 = P(-380, 30)
    s.append(f"<line x1='{tx:.0f}' y1='{ty:.0f}' x2='{tx2:.0f}' y2='{ty2:.0f}' stroke='{INK}' stroke-width='{50 * sc + 10:.0f}' stroke-linecap='round'/>"
             f"<line x1='{tx:.0f}' y1='{ty:.0f}' x2='{tx2:.0f}' y2='{ty2:.0f}' stroke='{bone}' stroke-width='{50 * sc:.0f}' stroke-linecap='round'/>")
    ex, ey = P(-58, 30)
    s.append(f"<ellipse cx='{ex:.0f}' cy='{ey:.0f}' rx='{42 * sc:.0f}' ry='{36 * sc:.0f}' fill='{bone}' stroke='{INK}' stroke-width='6'/>")
    # sitio de la rótula: delante de la rodilla (abajo a la derecha)
    px, py = P(52, 42)
    if rev < 1:
        pul = 0.5 + 0.5 * math.sin(t * 9)
        s.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{34 * sc:.0f}' ry='{44 * sc:.0f}' fill='none' stroke='#ffe36e' "
                 f"stroke-width='7' stroke-dasharray='14 10' opacity='{(0.45 + 0.55 * pul) * (1 - rev):.2f}' transform='rotate(-30 {px:.0f} {py:.0f})'/>")
    if rev > 0:
        s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{140 * sc:.0f}' fill='url(#cglow)'/>")
        k = 0.4 + 0.6 * rev
        s.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{36 * sc * k:.0f}' ry='{46 * sc * k:.0f}' fill='url(#cart)' "
                 f"fill-opacity='0.85' stroke='#1d6fb8' stroke-width='6' transform='rotate(-30 {px:.0f} {py:.0f})'/>")
        s.append(f"<ellipse cx='{px - 8 * sc:.0f}' cy='{py - 14 * sc:.0f}' rx='{9 * sc:.0f}' ry='{14 * sc:.0f}' fill='#fff' opacity='{0.8 * rev:.2f}' transform='rotate(-30 {px:.0f} {py:.0f})'/>")
    s.append("</g>")
    # aro de la lupa
    s.append(f"<circle cx='{kx:.1f}' cy='{ky:.1f}' r='{r + 10:.1f}' fill='none' stroke='{INK}' stroke-width='{24 + 2 * LW}'/>"
             f"<circle cx='{kx:.1f}' cy='{ky:.1f}' r='{r + 10:.1f}' fill='none' stroke='#ffb347' stroke-width='24'/>"
             f"<path d='M{kx - r * 0.62:.0f} {ky - r * 0.45:.0f} A{r * 0.78:.0f} {r * 0.78:.0f} 0 0 1 {kx - r * 0.2:.0f} {ky - r * 0.74:.0f}' fill='none' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='0.6'/>")
    # chispas de la revelación
    if rev > 0:
        for ang, dist, sr, ph in SPARK:
            d = dist * (0.6 + 0.6 * seg(t, 6.9, 8.2)) * sc
            sx, sy = px + d * math.cos(ang + t * 0.6), py + d * math.sin(ang + t * 0.6)
            tw = 0.5 + 0.5 * math.sin(t * 7 + ph)
            s.append(f"<g transform='translate({sx:.0f},{sy:.0f}) rotate({t * 90:.0f}) scale({rev * (0.7 + 0.5 * tw):.2f})'>"
                     f"<path d='M0 -{sr * 2:.0f} L{sr * 0.5:.0f} -{sr * 0.5:.0f} L{sr * 2:.0f} 0 L{sr * 0.5:.0f} {sr * 0.5:.0f} L0 {sr * 2:.0f} L-{sr * 0.5:.0f} {sr * 0.5:.0f} L-{sr * 2:.0f} 0 L-{sr * 0.5:.0f} -{sr * 0.5:.0f} Z' fill='#bff3ff' stroke='{INK}' stroke-width='3'/></g>")
    return "".join(s)


def room(t, dim):
    s = []
    wall_t = mix("#c9ecf5", "#2f3f7a", dim); wall_b = mix("#e6f6ee", "#4f6299", dim)
    s.append(f"<defs><linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_t}'/><stop offset='1' stop-color='{wall_b}'/></linearGradient></defs>")
    s.append(f"<rect width='{W}' height='{H}' fill='url(#wall)'/>")
    # estrellitas pintadas en la pared (titilan suave)
    for i, (sx, sy) in enumerate(STARS_WALL):
        a = 0.35 + 0.15 * math.sin(t * 2 + i)
        rr = 18 + 4 * math.sin(t * 1.5 + i * 2)
        pts = " ".join(f"{sx + (rr if k % 2 == 0 else rr * 0.45) * math.sin(k * math.pi / 5):.0f},{sy - (rr if k % 2 == 0 else rr * 0.45) * math.cos(k * math.pi / 5):.0f}" for k in range(10))
        s.append(f"<polygon points='{pts}' fill='{mix('#ffffff', '#ffe9a8', 0.5)}' opacity='{a:.2f}'/>")
    # nubes de pared que se deslizan
    for i, (cy, sp, sc) in enumerate([(1080, 10, 1.0), (1180, 7, 0.8)]):
        cx = (200 + i * 520 + t * sp) % 1300 - 120
        s.append(f"<g transform='translate({cx:.0f},{cy}) scale({sc})' opacity='0.9'><path d='M0 40 Q15 -5 65 8 Q95 -35 150 0 Q205 -10 215 40 Z' fill='{mix('#ffffff', '#8d9bb3', dim)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # zócalo y suelo de madera
    s.append(f"<rect x='-20' y='1290' width='{W + 40}' height='40' fill='{mix('#ffffff', '#8b93a6', dim)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-20' y='1330' width='{W + 40}' height='620' fill='{mix('#e9b47a', '#7a5f4a', dim)}' stroke='{INK}' stroke-width='{LW}'/>")
    for i, yy in enumerate((1400, 1490, 1600, 1730, 1880)):
        s.append(f"<line x1='0' y1='{yy}' x2='{W}' y2='{yy}' stroke='{mix('#c98f55', '#5e4636', dim)}' stroke-width='6'/>")
        off = 180 * (i % 2)
        for xx in range(120 + off, W, 360):
            s.append(f"<line x1='{xx}' y1='{yy - (90 if i else 70)}' x2='{xx}' y2='{yy}' stroke='{mix('#c98f55', '#5e4636', dim)}' stroke-width='5'/>")
    # alfombra redonda
    s.append(f"<ellipse cx='560' cy='1665' rx='520' ry='150' fill='{mix('#ff9fb8', '#8a5f73', dim)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<ellipse cx='560' cy='1665' rx='420' ry='112' fill='none' stroke='{mix('#ffd166', '#8d7a4a', dim)}' stroke-width='16'/>")
    s.append(f"<ellipse cx='560' cy='1665' rx='300' ry='76' fill='none' stroke='{mix('#ffffff', '#8d8d9a', dim)}' stroke-width='12' stroke-dasharray='26 18'/>")
    # torre de cubos de juguete (a la derecha) que se balancea un poco
    wob = 2.5 * math.sin(t * 2.2)
    s.append(f"<g transform='translate(940,1500) rotate({wob:.1f} 0 0)'>")
    for j, (col, dx) in enumerate([("#ff6b6b", -10), ("#4ecdc4", 6), ("#ffd166", -4)]):
        y0 = -90 * (j + 1)
        s.append(f"<rect x='{-45 + dx}' y='{y0}' width='90' height='90' rx='10' fill='{mix(col, '#6b6b80', dim)}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle cx='{dx}' cy='{y0 + 45}' r='18' fill='none' stroke='{INK}' stroke-width='6'/>")
    s.append("</g>")
    # pelota que rueda despacio por la izquierda-abajo
    bx = lerp(60, 230, seg(t, 0, 9.5)); rot = (bx - 60) / 55 * 57.3
    s.append(f"<g transform='translate({bx:.0f},1830) rotate({rot:.0f})'><circle r='55' fill='{mix('#ffffff', '#8d8d9a', dim)}' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M0 -55 A55 55 0 0 1 47 28 L0 0 Z' fill='{mix('#ff5a5f', '#7a4a55', dim)}'/>"
             f"<path d='M-47 28 A55 55 0 0 1 0 -55 L0 0 Z' fill='{mix('#3d8fe0', '#4a5f7a', dim)}'/>"
             f"<path d='M47 28 A55 55 0 0 1 -47 28 L0 0 Z' fill='{mix('#ffd23f', '#8a7a4a', dim)}'/>"
             f"<circle r='55' fill='none' stroke='{INK}' stroke-width='{LW}'/><circle r='9' fill='{INK}'/></g>")
    return "".join(s)


def frame(t):
    dim = 0.45 * seg(t, 6.6, 7.4)
    z = 1 + 0.28 * seg(t, 6.9, 8.0)
    x = baby_x(t)
    kx, ky = x + KNEE[0] * S, 1660 + KNEE[1] * S
    body = [room(t, dim), baby(t)]
    if dim > 0:
        body.append(f"<rect width='{W}' height='{H}' fill='#0b1630' opacity='{dim * 0.35:.3f}'/>")
    body.append(lens(t, kx, ky))
    # motas de polvo flotando a la luz
    for mx, my, mr, sp in MOTES:
        yy = (my - t * sp) % 900 + 1050
        body.append(f"<circle cx='{mx + 18 * math.sin(t + mx):.0f}' cy='{yy:.0f}' r='{mr:.1f}' fill='#fffbe6' opacity='0.45'/>")
    cz_x, cz_y = 520, 1560
    cont = f"<g transform='translate({cz_x:.1f},{cz_y:.1f}) scale({z:.4f}) translate({-cz_x:.1f},{-cz_y:.1f})'>" + "".join(body) + "</g>"
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<rect width='{W}' height='{H}' fill='#c9ecf5'/>{cont}</svg>")
