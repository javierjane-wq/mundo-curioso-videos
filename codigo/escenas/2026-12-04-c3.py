"""La primera máquina expendedora tiene casi 2.000 años: Herón de Alejandría (siglo I) describió una
vasija de templo que, al echar una moneda, soltaba un chorro de agua bendita.

Terraza de un templo griego junto al mar (columnas jónicas a los lados, parapeto de mármol, cielo y
mar tranquilos arriba). Sobre un pedestal, una vasija de bronce simpática con ojos y una ventana que
deja ver su mecanismo: una palanca con un platillo a un lado y una varilla con tapón al otro. Una
moneda entra volando y dando vueltas, cae por la ranura al platillo, la palanca se inclina, sube el
tapón y sale agua por el caño a una pila. La moneda resbala, el agua se corta, la luz baja… y en la
REVELACION todo se vuelve dorado (rayos, destellos, vasija brillante) con zoom.
(99% Invisible «Insert Coins for Lumps of Coal: A Brief 2,000-Year History of Vending Machines»;
MacTutor, Universidad de St Andrews, «Heron of Alexandria»; Mental Floss.)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.0    # destello dorado: golpe musical
MUSICA = 5

UX, UY = 540, 1330           # origen local de la vasija
PIV = (20, -20)              # pivote de la palanca (local)
ARM = 95

rng = np.random.default_rng(11)
SPARK = [(rng.uniform(0, 6.283), rng.uniform(300, 560), rng.uniform(10, 22), rng.uniform(0, 0.5)) for _ in range(18)]
GLINT = [(rng.uniform(160, 920), rng.uniform(1080, 1340), rng.uniform(0, 6.28)) for _ in range(14)]


def lever_k(t):
    return seg(t, 3.05, 3.4) - seg(t, 5.55, 5.95)


def coin(x, y, r, sx, gold=0.0):
    sx = max(0.12, abs(sx))
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sx:.3f},1)'>"
            f"<circle r='{r}' fill='{mix('#f5b82e', '#ffe066', gold)}' stroke='{INK}' stroke-width='6'/>"
            f"<circle r='{r*0.68:.1f}' fill='none' stroke='#c98a12' stroke-width='4'/>"
            f"<path d='M{-r*0.25:.1f} {-r*0.35:.1f} L{-r*0.25:.1f} {r*0.35:.1f} M{r*0.2:.1f} {-r*0.35:.1f} L{r*0.2:.1f} {r*0.35:.1f}' stroke='#c98a12' stroke-width='4' stroke-linecap='round'/>"
            f"<circle cx='{-r*0.4:.1f}' cy='{-r*0.45:.1f}' r='{r*0.16:.1f}' fill='#fff' opacity='0.8'/></g>")


def column(x, w, top, bot, col, sh):
    s = []
    s.append(f"<rect x='{x - 14}' y='{bot - 40}' width='{w + 28}' height='40' rx='6' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='{x}' y='{top + 40}' width='{w}' height='{bot - top - 80}' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(1, 5):
        fx = x + w * i / 5
        s.append(f"<line x1='{fx:.0f}' y1='{top + 52}' x2='{fx:.0f}' y2='{bot - 52}' stroke='{sh}' stroke-width='7' stroke-linecap='round'/>")
    # capitel jónico con volutas
    s.append(f"<rect x='{x - 26}' y='{top + 12}' width='{w + 52}' height='34' rx='10' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    for vx in (x - 22, x + w + 22):
        s.append(f"<circle cx='{vx}' cy='{top + 34}' r='22' fill='{col}' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<circle cx='{vx}' cy='{top + 34}' r='8' fill='{sh}' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<rect x='{x - 40}' y='{top - 14}' width='{w + 80}' height='28' rx='4' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(s)


def urn(t, gold):
    k = lever_k(t)
    ang = -18 * k
    bronze = mix("#cf8a3c", "#ffc93c", gold)
    bronze_d = mix("#a8652a", "#e9a21f", gold)
    bronze_l = mix("#f0b673", "#fff1a8", gold)
    # pequeño salto cuando entra la moneda
    hop = -16 * math.sin(math.pi * clamp((t - 2.45) / 0.35)) if 2.45 < t < 2.8 else 0
    sq = 1 + 0.04 * math.sin(math.pi * clamp((t - 2.45) / 0.35))
    breath = 4 * math.sin(t * 2.2)
    g = [f"<g transform='translate({UX},{UY + hop + breath:.1f}) scale({1 / sq:.3f},{sq:.3f})'>"]
    body = ("M -80 -230 C -230 -200 -240 0 -200 120 C -180 190 -120 220 0 220 "
            "C 120 220 180 190 200 120 C 240 0 230 -200 80 -230 Z")
    # caño (detrás del cuerpo)
    g.append(f"<path d='M 170 90 L 270 128 L 282 150 L 256 162 L 168 140 Z' fill='{bronze_d}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # pie
    g.append(f"<path d='M -110 200 L 110 200 L 150 262 L -150 262 Z' fill='{bronze_d}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='{body}' fill='{bronze}' stroke='{INK}' stroke-width='{LW}'/>")
    # brillo
    g.append(f"<path d='M -150 -120 C -190 -40 -190 60 -160 130' fill='none' stroke='{bronze_l}' stroke-width='16' stroke-linecap='round' opacity='0.9'/>")
    # banda decorativa (greca sencilla)
    g.append(f"<path d='M -186 175 L 186 175' stroke='{bronze_d}' stroke-width='14'/>")
    # cuello y tapa con ranura
    g.append(f"<rect x='-72' y='-282' width='144' height='60' rx='10' fill='{bronze}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='0' cy='-292' rx='100' ry='30' fill='{bronze_l}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-34' y='-300' width='68' height='14' rx='7' fill='{INK}'/>")
    # ventana del mecanismo
    g.append("<g clip-path='url(#win)'>")
    g.append("<rect x='-150' y='-105' width='300' height='255' fill='#4a2e1c'/>")
    lvl = lerp(10, 30, seg(t, 3.5, 5.6))
    wav = 5 * math.sin(t * 5)
    g.append(f"<path d='M -150 {lvl + wav:.1f} Q -75 {lvl - wav:.1f} 0 {lvl + wav:.1f} T 150 {lvl + wav:.1f} L 150 160 L -150 160 Z' fill='#45a8ee' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M -120 {lvl + 18:.1f} L -60 {lvl + 18:.1f}' stroke='#bfe6ff' stroke-width='6' stroke-linecap='round' opacity='0.8'/>")
    # tubo de salida con abertura
    g.append(f"<path d='M 100 122 L 160 122 L 160 146 L 100 146 Z' fill='#7a7f88' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<rect x='96' y='112' width='38' height='14' rx='4' fill='#7a7f88' stroke='{INK}' stroke-width='5'/>")
    # poste del pivote
    px, py = PIV
    g.append(f"<rect x='{px - 8}' y='{py}' width='16' height='170' fill='#8b6a4a' stroke='{INK}' stroke-width='5'/>")
    # palanca
    a = math.radians(ang)
    lx, ly = px - ARM * math.cos(a), py - ARM * math.sin(a)
    rx_, ry_ = px + ARM * math.cos(a), py + ARM * math.sin(a)
    g.append(f"<line x1='{lx:.1f}' y1='{ly:.1f}' x2='{rx_:.1f}' y2='{ry_:.1f}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    g.append(f"<line x1='{lx:.1f}' y1='{ly:.1f}' x2='{rx_:.1f}' y2='{ry_:.1f}' stroke='#c9ced6' stroke-width='8' stroke-linecap='round'/>")
    # varilla con tapón
    g.append(f"<line x1='{rx_:.1f}' y1='{ry_:.1f}' x2='{rx_:.1f}' y2='{ry_ + 128:.1f}' stroke='{INK}' stroke-width='9'/>")
    g.append(f"<path d='M {rx_ - 16:.1f} {ry_ + 120:.1f} L {rx_ + 16:.1f} {ry_ + 120:.1f} L {rx_ + 9:.1f} {ry_ + 138:.1f} L {rx_ - 9:.1f} {ry_ + 138:.1f} Z' fill='#e2573f' stroke='{INK}' stroke-width='5'/>")
    # platillo
    g.append(f"<line x1='{lx:.1f}' y1='{ly:.1f}' x2='{lx:.1f}' y2='{ly + 26:.1f}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M {lx - 40:.1f} {ly + 24:.1f} Q {lx:.1f} {ly + 56:.1f} {lx + 40:.1f} {ly + 24:.1f} Z' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='{px}' cy='{py}' r='10' fill='#f5d06b' stroke='{INK}' stroke-width='5'/>")
    # moneda dentro
    if 2.55 <= t < 2.95:
        f = ease((t - 2.55) / 0.4)
        g.append(coin(lerp(0, lx, f), lerp(-120, ly + 10, f * f), 20, math.cos(t * 20)))
    elif 2.95 <= t < 5.55:
        g.append(coin(lx, ly + 12, 20, 0.35))
    elif 5.55 <= t < 6.3:
        f = (t - 5.55) / 0.75
        g.append(coin(lerp(lx, -125, f), lerp(ly + 12, 140, f * f), 20, math.cos(t * 16)))
    elif t >= 6.3:
        g.append(coin(-125, 140, 20, 0.3))
    g.append("</g>")
    g.append(f"<rect x='-150' y='-105' width='300' height='255' rx='34' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M -130 -88 L -60 -88' stroke='#fff' stroke-width='8' stroke-linecap='round' opacity='0.35'/>")
    # cara: ojos que miran a la moneda y parpadean
    if t < 2.5:
        cx_, cy_ = coin_air(t)
        dx, dy = cx_ - UX, cy_ - (UY - 175)
        d = max(1, math.hypot(dx, dy)); lookx, looky = 9 * dx / d, 9 * dy / d
    elif t < 5.55:
        lookx, looky = -6, 9
    elif t < REVELACION:
        lookx, looky = 9 * math.sin(t * 3), -6
    else:
        lookx, looky = 0, -4
    blink = 0.12 if ((t + 1.3) % 2.7) < 0.12 else 1.0
    big = 1 + 0.18 * seg(t, REVELACION, REVELACION + 0.4)
    for ex in (-58, 58):
        g.append(f"<ellipse cx='{ex}' cy='-172' rx='{30 * big:.1f}' ry='{34 * big * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + lookx:.1f}' cy='{-172 + looky:.1f}' r='{15 * big:.1f}' fill='{INK}'/>")
            g.append(f"<circle cx='{ex + lookx - 5:.1f}' cy='{-178 + looky:.1f}' r='5' fill='#fff'/>")
    # boca: sonrisa, luego "o" de sorpresa en la revelación
    if t < REVELACION:
        sm = 10 + 10 * seg(t, 3.4, 3.8) - 8 * seg(t, 5.9, 6.4)
        g.append(f"<path d='M -26 -124 Q 0 {-124 + sm:.1f} 26 -124' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='0' cy='-120' rx='16' ry='{14 + 3 * math.sin(t * 8):.1f}' fill='#7a2a22' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='-104' cy='-140' rx='18' ry='10' fill='#ff8a7a' opacity='0.55'/>")
    g.append(f"<ellipse cx='104' cy='-140' rx='18' ry='10' fill='#ff8a7a' opacity='0.55'/>")
    g.append("</g>")
    return "".join(g)


def coin_air(t):
    """Trayectoria de la moneda en el aire (mundo) hasta la ranura."""
    if t < 2.1:
        f = ease(t / 2.1)
        x = lerp(-70, 540, f)
        y = lerp(1180, 990, f) - 230 * math.sin(math.pi * f) * (1 - f * 0.6)
        return x, y
    f = clamp((t - 2.1) / 0.4)
    return 540, lerp(990, 1060, f)


def water(t):
    k = lever_k(t)
    if k < 0.35:
        return ""
    sx, sy = UX + 268, UY + 158
    ex, ey = 868, 1752
    op = clamp((k - 0.35) / 0.3)
    d = f"M {sx} {sy} Q {sx + 60} {sy + 60} {ex} {ey}"
    s = [f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round' opacity='{op:.2f}'/>",
         f"<path d='{d}' fill='none' stroke='#5cc0ff' stroke-width='18' stroke-linecap='round' opacity='{op:.2f}'/>",
         f"<path d='{d}' fill='none' stroke='#e6f6ff' stroke-width='6' stroke-dasharray='18 30' stroke-dashoffset='{-t * 260:.0f}' stroke-linecap='round' opacity='{op:.2f}'/>"]
    for i in range(5):
        ph = (t * 2.5 + i / 5) % 1
        a = -2.6 + i * 0.5
        s.append(f"<circle cx='{ex + 70 * math.cos(a) * ph:.0f}' cy='{ey - 60 * math.sin(math.pi * ph) :.0f}' r='7' fill='#8fd6ff' stroke='{INK}' stroke-width='3' opacity='{op * (1 - ph):.2f}'/>")
    return "".join(s)


def frame(t):
    gold = seg(t, REVELACION, REVELACION + 0.6)
    dim = seg(t, 5.6, 6.8) * (1 - gold)
    top = mix(mix("#6fc3ef", "#4a5f9e", dim), "#ffb347", gold)
    mid = mix(mix("#a9e0f7", "#8a7fb0", dim), "#ffd36b", gold)
    low = mix(mix("#fff0c8", "#e9a98a", dim), "#fff1b8", gold)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95 * gold:.3f}'/>"
            f"<stop offset='0.45' stop-color='#ffd84a' stop-opacity='{0.6 * gold:.3f}'/>"
            f"<stop offset='1' stop-color='#ffb000' stop-opacity='0'/></radialGradient>"
            f"<clipPath id='win'><rect x='-150' y='-105' width='300' height='255' rx='34'/></clipPath>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol y nubes (fondo tranquilo arriba)
    sun_y = lerp(560, 760, seg(t, 4.5, 6.9)) - 160 * gold
    s.append(f"<circle cx='800' cy='{sun_y:.0f}' r='{90 + 30 * gold:.0f}' fill='{mix(mix('#fff3b0', '#ffb070', dim), '#fff8d0', gold)}' stroke='{mix('#ffd166', '#ff9a4a', dim)}' stroke-width='8' opacity='0.95'/>")
    for i, (cx, cy, sc) in enumerate([(160, 330, 1.2), (760, 230, 0.9), (420, 560, 1.0), (980, 700, 0.8)]):
        dx = (t * (10 + 4 * i)) % 1500 - 250
        col = mix(mix("#ffffff", "#c9c0e0", dim), "#fff3c8", gold)
        s.append(f"<g transform='translate({(cx + dx) % 1500 - 250:.0f},{cy}) scale({sc})' opacity='0.92'>"
                 f"<path d='M0 50 Q10 0 70 10 Q100 -35 160 0 Q220 -20 240 40 Q260 70 220 72 L20 72 Q-15 70 0 50 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # mar e islas lejanas
    sea = mix(mix("#2f8fd0", "#33507e", dim), "#e0a040", gold)
    s.append(f"<path d='M0 990 Q150 930 300 985 Q420 950 520 990 L0 990 Z' fill='{mix('#7fa36a', '#5a6a6a', dim)}' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M700 990 Q820 905 960 960 Q1030 940 1080 970 L1080 990 Z' fill='{mix('#8db070', '#5a6a6a', dim)}' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='0' y='988' width='{W}' height='420' fill='{sea}' stroke='{INK}' stroke-width='6'/>")
    for gx, gy, ph in GLINT:
        a = 0.35 + 0.35 * math.sin(t * 3 + ph)
        s.append(f"<path d='M{gx - 26:.0f} {gy:.0f} L{gx + 26:.0f} {gy:.0f}' stroke='#e8f6ff' stroke-width='6' stroke-linecap='round' opacity='{a:.2f}'/>")
    # contenido con zoom de cámara en la revelación
    z = 1 + 0.16 * seg(t, REVELACION, REVELACION + 0.8)
    c = []
    # rayos dorados detrás de la vasija
    if gold > 0:
        rot = t * 18
        rays = "".join(f"<path d='M0 0 L{900 * math.cos(math.radians(a - 6)):.0f} {900 * math.sin(math.radians(a - 6)):.0f} "
                       f"L{900 * math.cos(math.radians(a + 6)):.0f} {900 * math.sin(math.radians(a + 6)):.0f} Z' fill='#fff3a0'/>"
                       for a in range(0, 360, 30))
        c.append(f"<g transform='translate({UX},{UY}) rotate({rot:.1f})' opacity='{0.45 * gold:.2f}'>{rays}</g>")
        c.append(f"<circle cx='{UX}' cy='{UY}' r='{lerp(200, 640, gold):.0f}' fill='url(#halo)'/>")
    # parapeto de mármol
    marble = mix(mix("#f4efe6", "#b9b4c8", dim), "#fff0c4", gold)
    marble_s = mix(mix("#d9d0c0", "#9890aa", dim), "#f0d48a", gold)
    c.append(f"<rect x='-20' y='1400' width='1120' height='40' fill='{marble}' stroke='{INK}' stroke-width='{LW}'/>")
    c.append(f"<rect x='-20' y='1440' width='1120' height='120' fill='{marble_s}' stroke='{INK}' stroke-width='{LW}'/>")
    for bx in range(40, 1080, 90):
        c.append(f"<rect x='{bx}' y='1452' width='44' height='96' rx='18' fill='{marble}' stroke='{INK}' stroke-width='6'/>")
    # suelo de baldosas
    floor = mix(mix("#e9dcc4", "#a89ab0", dim), "#ffe2a0", gold)
    c.append(f"<rect x='-20' y='1560' width='1120' height='400' fill='{floor}' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(-6, 8):
        c.append(f"<line x1='{540 + i * 110}' y1='1560' x2='{540 + i * 260}' y2='1920' stroke='{marble_s}' stroke-width='6'/>")
    for yy in (1620, 1700, 1800):
        c.append(f"<line x1='0' y1='{yy}' x2='1080' y2='{yy}' stroke='{marble_s}' stroke-width='6'/>")
    # columnas
    c.append(column(40, 110, 1000, 1600, marble, marble_s))
    c.append(column(930, 110, 1000, 1600, marble, marble_s))
    # pedestal
    c.append(f"<rect x='380' y='1620' width='320' height='190' fill='{marble}' stroke='{INK}' stroke-width='{LW}'/>")
    c.append(f"<rect x='410' y='1650' width='260' height='130' rx='10' fill='none' stroke='{marble_s}' stroke-width='8'/>")
    c.append(f"<rect x='356' y='1590' width='368' height='36' rx='6' fill='{marble}' stroke='{INK}' stroke-width='{LW}'/>")
    c.append(f"<ellipse cx='540' cy='1822' rx='190' ry='18' fill='#000' opacity='0.15'/>")
    # pila de agua
    fill = seg(t, 3.7, 5.9)
    c.append(f"<ellipse cx='880' cy='1838' rx='130' ry='16' fill='#000' opacity='0.15'/>")
    c.append(f"<path d='M 760 1750 L 1000 1750 L 970 1820 Q 880 1845 790 1820 Z' fill='{marble}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    c.append(f"<ellipse cx='880' cy='1750' rx='120' ry='24' fill='{mix('#6b5a48', '#45a8ee', fill)}' stroke='{INK}' stroke-width='7'/>")
    # moneda volando (detrás de la vasija al entrar en la ranura)
    if t < 2.55:
        x, y = coin_air(t)
        sc = 1 - 0.4 * seg(t, 2.1, 2.5)
        if t < 2.1:
            for j in range(1, 5):
                tx, ty = coin_air(max(0, t - j * 0.06))
                c.append(f"<circle cx='{tx:.0f}' cy='{ty:.0f}' r='{10 - j * 2}' fill='#fff6b0' opacity='{0.7 - j * 0.15:.2f}'/>")
        c.append(coin(x, y, 44 * sc, math.cos(t * 11) if t < 2.1 else 0.18))
    c.append(water(t))
    c.append(urn(t, gold))
    # destellos de la revelación
    if t >= REVELACION:
        for a0, r0, sz, dl in SPARK:
            k = clamp((t - REVELACION - dl) / 1.6)
            if 0 < k < 1:
                a = a0 + t * 0.6; r = r0 * (0.5 + 0.6 * k)
                x, y = UX + r * math.cos(a), UY - 20 + r * math.sin(a) * 0.8
                sz2 = sz * (1 - abs(2 * k - 1) * 0.6)
                c.append(f"<path d='M{x:.0f} {y - sz2 * 2:.0f} L{x + sz2 * 0.5:.0f} {y - sz2 * 0.5:.0f} L{x + sz2 * 2:.0f} {y:.0f} "
                         f"L{x + sz2 * 0.5:.0f} {y + sz2 * 0.5:.0f} L{x:.0f} {y + sz2 * 2:.0f} L{x - sz2 * 0.5:.0f} {y + sz2 * 0.5:.0f} "
                         f"L{x - sz2 * 2:.0f} {y:.0f} L{x - sz2 * 0.5:.0f} {y - sz2 * 0.5:.0f} Z' fill='#fffbe0' stroke='{INK}' stroke-width='4'/>")
    s.append(zoom(UX, UY + 120, z, "".join(c)))
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
