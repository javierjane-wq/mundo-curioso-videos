"""2026-12-29-c4 · Química cotidiana: el jugo de la piel de naranja puede reventar un globo.

La piel de la naranja lleva limoneno, un hidrocarburo que disuelve el caucho de los globos de látex
(«lo semejante disuelve lo semejante»): unas gotitas debilitan la goma y el globo revienta
(ACS Reactions «Popping Balloons with Style», EurekAlert 2018; ChemEd X, Tom Kuntzleman 2015;
Wikipedia «Balloon popping»). Los globos vulcanizados aguantan, por eso se dice «puede».
Protagonista: una naranja original con cara que dobla un trozo de su piel junto a un globo rojo
atado a la mesa; salen gotitas, el globo tiembla y, en la revelación, ¡PUM!
Todo en la mitad de abajo; arriba solo pared tranquila.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.4    # el globo revienta: destello, trozos de goma y zoom
MUSICA = 4

rng = np.random.default_rng(1229)
BOKEH = [(rng.uniform(0, W), rng.uniform(80, 1000), rng.uniform(18, 46), rng.uniform(0, 6.28)) for _ in range(16)]
DOTS = [(rng.uniform(-80, 80), rng.uniform(-80, 80)) for _ in range(22)]
DOTS = [(x, y) for x, y in DOTS if x * x + y * y < 85 * 85]
SHREDS = [(rng.uniform(0, 6.28), rng.uniform(380, 820), rng.uniform(-400, 400), rng.uniform(0.7, 1.3)) for _ in range(12)]
CONF = [(rng.uniform(80, 1000), rng.uniform(1050, 1250), rng.uniform(0, 6.28), ["#ffd23f", "#4fc3f7", "#7ed957", "#ff6fae"][i % 4]) for i in range(18)]
DROPS = [(rng.uniform(0, 1), rng.uniform(-50, 50), rng.uniform(8, 14)) for _ in range(60)]

BX, BY = 370, 1210          # centro del globo
OX, OY = 880, 1530          # centro de la naranja
TABLE = 1640
RAYS = 16


def balloon(t):
    """Globo rojo de látex con nudo; sube al empezar, flota y tiembla al mojarse."""
    if t >= REVELACION:
        return ""
    rise = seg(t, 0, 1.4)
    y = lerp(1330, BY, rise) + 10 * math.sin(t * 1.8)
    x = BX + 8 * math.sin(t * 1.1)
    wet = seg(t, 5.6, 7.3)
    shake = wet * 7 * math.sin(t * 55)
    sx = 1 + 0.03 * math.sin(t * 2.3) + 0.04 * seg(t, 6.8, 7.38)
    sy = 1 - 0.02 * math.sin(t * 2.3) - 0.03 * seg(t, 6.8, 7.38)
    sc = lerp(0.72, 1.0, rise)
    rx, ry = 165, 200
    d = (f"M0 {ry} C{-rx*1.35:.0f} {ry*0.55:.0f} {-rx*1.1:.0f} {-ry} 0 {-ry} "
         f"C{rx*1.1:.0f} {-ry} {rx*1.35:.0f} {ry*0.55:.0f} 0 {ry} Z")
    g = [f"<g transform='translate({x + shake:.1f},{y:.1f}) scale({sx*sc:.3f},{sy*sc:.3f})'>",
         f"<path d='{d}' fill='url(#bal)' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         # brillo
         f"<ellipse cx='-70' cy='-95' rx='34' ry='58' fill='#fff' opacity='0.55' transform='rotate(-25 -70 -95)'/>",
         f"<circle cx='-38' cy='-150' r='12' fill='#fff' opacity='0.7'/>"]
    # mancha donde caen las gotas (la goma se ablanda)
    if wet > 0:
        g.append(f"<ellipse cx='110' cy='-10' rx='{14 + 34*wet:.1f}' ry='{18 + 44*wet:.1f}' fill='#a3081b' opacity='{0.75*wet:.2f}'/>")
        g.append(f"<ellipse cx='104' cy='-24' rx='{6 + 12*wet:.1f}' ry='{8 + 16*wet:.1f}' fill='#ffb340' opacity='{0.45*wet:.2f}'/>")
    g.append(f"<path d='M0 {ry - 4} L-18 {ry + 24} L18 {ry + 24} Z' fill='#d81e2f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g), (x + shake, y + (ry + 24) * sy * sc)


def string(t, knot):
    """Cordel del globo hasta un peso en la mesa; al reventar cae flojo."""
    wx, wy = BX + 10, TABLE - 34
    if knot is None:
        k = seg(t, REVELACION, REVELACION + 0.9)
        top_y = lerp(BY + 230, TABLE - 50, k)
        top_x = lerp(BX, BX + 60, k)
        d = (f"M{top_x:.0f} {top_y:.0f} Q{lerp(BX - 40, BX + 90, k):.0f} {lerp(1500, TABLE - 20, k):.0f} {wx} {wy}")
    else:
        kx, ky = knot
        wig = 22 * math.sin(t * 3.2)
        d = f"M{kx:.0f} {ky:.0f} Q{(kx + wx) / 2 + wig:.0f} {(ky + wy) / 2:.0f} {wx} {wy}"
    g = [f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>",
         f"<path d='{d}' fill='none' stroke='#f5f0e6' stroke-width='4' stroke-linecap='round'/>",
         # peso: cajita de regalo
         f"<rect x='{wx - 38}' y='{wy}' width='76' height='34' rx='6' fill='#4fc3f7' stroke='{INK}' stroke-width='6'/>",
         f"<rect x='{wx - 7}' y='{wy}' width='14' height='34' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>"]
    return "".join(g)


def peel(t):
    """Trozo de piel de naranja que la naranja dobla; suelta gotitas hacia el globo."""
    a = rebote(t, 2.3, 0.5)
    if a <= 0:
        return "", None
    bend = seg(t, 4.2, 4.9) * (1 + 0.12 * math.sin(t * 9))
    px, py = 750, 1345 + 6 * math.sin(t * 2)
    rot = -18 + 8 * math.sin(t * 1.5)
    c = 46 * bend
    outer = f"M-70 -22 Q0 {-22 + c:.0f} 70 -22 L70 22 Q0 {22 + c:.0f} -70 22 Z"
    g = [f"<g transform='translate({px:.1f},{py:.1f}) rotate({rot:.1f}) scale({a:.3f})'>",
         f"<path d='{outer}' fill='#ff8f1c' stroke='{INK}' stroke-width='{LW - 1}' stroke-linejoin='round'/>",
         f"<path d='M-58 10 Q0 {10 + c:.0f} 58 10 L58 20 Q0 {20 + c:.0f} -58 20 Z' fill='#fff1d6'/>"]
    for i in range(6):
        xx = -50 + i * 20
        g.append(f"<circle cx='{xx}' cy='{-8 + c * (1 - (xx / 70) ** 2):.1f}' r='3.5' fill='#e06d00'/>")
    g.append("</g>")
    return "".join(g), (px - 60, py - 10 + c * 0.5)


def mist(t, src):
    """Gotitas de aceite (limoneno) que salen de la piel y vuelan hacia el globo."""
    if src is None or t < 4.5:
        return ""
    sx, sy = src
    g = []
    for i, (ph, dy, r) in enumerate(DROPS):
        start = 4.5 + ph * 2.6
        if t < start or start > REVELACION - 0.15:
            continue
        k = (t - start) / 0.55
        if k > 1:
            continue
        x = lerp(sx, BX + 165, k)
        y = sy + dy * k - 30 * math.sin(math.pi * k)
        op = 1 - 0.3 * k
        g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='#ffe066' stroke='{INK}' stroke-width='2.5' opacity='{op:.2f}'/>")
        g.append(f"<circle cx='{x - r*0.3:.1f}' cy='{y - r*0.3:.1f}' r='{r*0.35:.1f}' fill='#fff' opacity='{op:.2f}'/>")
    # nubecita de rocío junto a la piel
    a = seg(t, 4.5, 4.8) * (1 - seg(t, REVELACION - 0.2, REVELACION))
    if a > 0:
        g.append(f"<ellipse cx='{sx - 30:.0f}' cy='{sy:.0f}' rx='46' ry='28' fill='#fff7c2' opacity='{0.45*a:.2f}'/>")
    return "".join(g)


def orange(t):
    """Naranja original con cara, hojita y bracitos; entra rodando desde la derecha."""
    k = seg(t, 0, 1.8)
    x = lerp(1090, OX, k)
    roll = lerp(140, 0, k)
    hop = abs(math.sin(t * 7)) * 18 * (1 - k)
    y = OY - hop + 4 * math.sin(t * 2.6)
    boom = seg(t, REVELACION, REVELACION + 0.25)
    squash = 1 + 0.06 * math.sin(t * 2.6)
    blink = 0.12 if (t % 2.9) > 2.78 and t < REVELACION else 1.0
    g = [f"<ellipse cx='{x:.0f}' cy='{TABLE + 6}' rx='120' ry='18' fill='#000' opacity='0.2'/>"]
    # brazo que sostiene la piel (desde 2,3 s)
    arm = seg(t, 2.1, 2.6)
    if arm > 0:
        hx, hy = lerp(x - 95, 772, arm), lerp(y + 20, 1372, arm)
        g.append(f"<path d='M{x - 95:.0f} {y + 10:.0f} Q{x - 150:.0f} {y - 60:.0f} {hx:.0f} {hy:.0f}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
        g.append(f"<path d='M{x - 95:.0f} {y + 10:.0f} Q{x - 150:.0f} {y - 60:.0f} {hx:.0f} {hy:.0f}' fill='none' stroke='#3f9d3a' stroke-width='5' stroke-linecap='round'/>")
        g.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='15' fill='#5cc94f' stroke='{INK}' stroke-width='5'/>")
    # otro brazo (se levanta del susto en la revelación)
    ax2 = x + 100; ay2 = y + 10
    ex2, ey2 = lerp(x + 150, x + 160, boom), lerp(y + 70, y - 90, boom)
    g.append(f"<path d='M{ax2:.0f} {ay2:.0f} Q{x + 160:.0f} {y + 10:.0f} {ex2:.0f} {ey2:.0f}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
    g.append(f"<path d='M{ax2:.0f} {ay2:.0f} Q{x + 160:.0f} {y + 10:.0f} {ex2:.0f} {ey2:.0f}' fill='none' stroke='#3f9d3a' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<circle cx='{ex2:.0f}' cy='{ey2:.0f}' r='15' fill='#5cc94f' stroke='{INK}' stroke-width='5'/>")
    # cuerpo
    g.append(f"<g transform='translate({x:.1f},{y:.1f}) scale({1/squash:.3f},{squash:.3f})'>")
    g.append(f"<g transform='rotate({roll:.1f})'>")
    g.append(f"<circle r='110' fill='url(#nar)' stroke='{INK}' stroke-width='{LW}'/>")
    for dx, dy in DOTS:
        g.append(f"<circle cx='{dx:.0f}' cy='{dy:.0f}' r='3' fill='#e47400' opacity='0.6'/>")
    g.append(f"<ellipse cx='-50' cy='-55' rx='22' ry='34' fill='#fff' opacity='0.35' transform='rotate(35 -50 -55)'/>")
    # rabito y hoja
    leaf = 10 * math.sin(t * 3.4)
    g.append(f"<path d='M0 -108 L4 -128' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    g.append(f"<g transform='translate(4,-126) rotate({-20 + leaf:.1f})'><path d='M0 0 Q30 -38 74 -22 Q42 12 0 0 Z' fill='#5cc94f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M6 -4 Q36 -18 62 -20' fill='none' stroke='#2f7d2a' stroke-width='4'/></g>")
    g.append("</g>")
    # cara (no gira)
    look = -10 if t > 2.4 else 0
    wide = 1 + 0.35 * boom
    for ex in (-38, 34):
        g.append(f"<g transform='translate({ex},-8) scale(1,{blink})'>"
                 f"<ellipse rx='{24*wide:.1f}' ry='{29*wide:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{look:.0f}' cy='3' r='{13*(1 - 0.25*boom):.1f}' fill='{INK}'/>"
                 f"<circle cx='{look - 4:.0f}' cy='-3' r='5' fill='#fff'/></g>")
    g.append("<ellipse cx='-70' cy='34' rx='16' ry='10' fill='#ff5a5f' opacity='0.45'/>")
    g.append("<ellipse cx='66' cy='34' rx='16' ry='10' fill='#ff5a5f' opacity='0.45'/>")
    if boom > 0.3:
        g.append(f"<ellipse cx='-4' cy='50' rx='16' ry='{14 + 8*boom:.0f}' fill='#7a1f12' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-26 40 Q-4 62 20 40' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def burst(t):
    """¡PUM!: destello en estrella, anillo de aire, trozos de goma y confeti."""
    if t < REVELACION:
        return ""
    k = seg(t, REVELACION, REVELACION + 0.5)
    fade = 1 - seg(t, REVELACION + 0.35, REVELACION + 0.75)
    g = []
    # rayos
    if fade > 0:
        for i in range(RAYS):
            a = 2 * math.pi * i / RAYS + 0.1
            r1, r2 = 120 + 160 * k, 260 + 420 * k
            w = 0.09
            pts = [(BX + r1 * math.cos(a - w), BY + r1 * math.sin(a - w)), (BX + r2 * math.cos(a), BY + r2 * math.sin(a)),
                   (BX + r1 * math.cos(a + w), BY + r1 * math.sin(a + w))]
            g.append(f"<polygon points='{' '.join(f'{x:.0f},{y:.0f}' for x, y in pts)}' fill='#fff3a0' opacity='{0.85*fade:.2f}'/>")
        # estrella de destello
        n = 10; R = 60 + 230 * k; r = R * 0.5
        pts = []
        for i in range(2 * n):
            rr = R if i % 2 == 0 else r
            a = math.pi * i / n
            pts.append((BX + rr * math.cos(a), BY + rr * math.sin(a)))
        g.append(f"<polygon points='{' '.join(f'{x:.0f},{y:.0f}' for x, y in pts)}' fill='#ffe14d' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' opacity='{fade:.2f}'/>")
        g.append(f"<circle cx='{BX}' cy='{BY}' r='{40 + 120*k:.0f}' fill='#fffbe6' opacity='{fade:.2f}'/>")
        g.append(f"<circle cx='{BX}' cy='{BY}' r='{100 + 360*k:.0f}' fill='none' stroke='#fff' stroke-width='{14*fade:.1f}' opacity='{0.8*fade:.2f}'/>")
    # trozos de goma roja
    tt = t - REVELACION
    for ang, sp, spin, sc in SHREDS:
        x = BX + math.cos(ang) * sp * min(tt, 0.6) * (1.6 - min(tt, 0.6))
        y = BY + math.sin(ang) * sp * min(tt, 0.6) * (1.6 - min(tt, 0.6)) + 260 * max(0, tt - 0.4) ** 2
        y = min(y, TABLE - 12)
        rot = spin * tt
        g.append(f"<g transform='translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({sc:.2f})'>"
                 f"<path d='M-26 -10 Q-6 -24 22 -12 Q30 4 10 12 Q-12 22 -28 8 Z' fill='#e8243a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    # confeti que cae despacio
    for cx, cy, ph, col in CONF:
        y = cy + (t - REVELACION) * 110 + 30 * k
        x = cx + 30 * math.sin(t * 2 + ph)
        if y < TABLE - 10:
            g.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='22' height='12' rx='3' fill='{col}' stroke='{INK}' stroke-width='3' "
                     f"transform='rotate({(t*200 + ph*57) % 360:.0f} {x + 11:.0f} {y + 6:.0f})' opacity='{seg(t, REVELACION + 0.1, REVELACION + 0.4):.2f}'/>")
    return "".join(g)


def frame(t):
    pop = seg(t, REVELACION, REVELACION + 0.3)
    flash = clamp(1 - (t - REVELACION) / 0.35) if t >= REVELACION else 0
    wall_top = mix("#ffe9cf", "#fff2b3", pop); wall_low = mix("#ffcf9e", "#ffd46b", pop)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_top}'/>"
            f"<stop offset='1' stop-color='{wall_low}'/></linearGradient>"
            "<radialGradient id='bal' cx='0.35' cy='0.3' r='0.8'><stop offset='0' stop-color='#ff5a66'/>"
            "<stop offset='0.6' stop-color='#e8243a'/><stop offset='1' stop-color='#b5122a'/></radialGradient>"
            "<radialGradient id='nar' cx='0.35' cy='0.3' r='0.8'><stop offset='0' stop-color='#ffc04d'/>"
            "<stop offset='0.65' stop-color='#ff9a1f'/><stop offset='1' stop-color='#f07c00'/></radialGradient>"
            f"<radialGradient id='lamp'><stop offset='0' stop-color='#fffbe6' stop-opacity='0.75'/><stop offset='1' stop-color='#fffbe6' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    # rayas suaves del papel pintado
    for i in range(0, W + 1, 120):
        s.append(f"<rect x='{i}' y='0' width='50' height='{TABLE}' fill='#fff' opacity='0.18'/>")
    # luces difusas que flotan (fondo tranquilo)
    for bx, by, br, ph in BOKEH:
        yy = by + 18 * math.sin(t * 0.8 + ph)
        s.append(f"<circle cx='{bx:.0f}' cy='{yy:.0f}' r='{br:.0f}' fill='#fff' opacity='{0.16 + 0.08*math.sin(t*1.5 + ph):.2f}'/>")
    s.append(f"<ellipse cx='560' cy='1250' rx='620' ry='420' fill='url(#lamp)'/>")
    z = 1 + 0.11 * seg(t, REVELACION - 0.1, REVELACION + 0.75) - 0.03 * seg(t, REVELACION + 0.8, DUR)
    shake = 10 * flash * math.sin(t * 90)
    s.append(f"<g transform='translate({640 + shake:.1f},1400) scale({z:.4f}) translate(-640,-1400)'>")
    # zócalo y mesa
    s.append(f"<rect x='-200' y='{TABLE - 120}' width='{W + 400}' height='120' fill='#e8a56f' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-200' y='{TABLE}' width='{W + 400}' height='70' fill='#b8743f' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-200' y='{TABLE + 70}' width='{W + 400}' height='400' fill='#8f552b' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(-200, W + 200, 190):
        s.append(f"<line x1='{i}' y1='{TABLE + 70}' x2='{i + 40}' y2='{H + 60}' stroke='#6f3f1e' stroke-width='6'/>")
    s.append(f"<path d='M-200 {TABLE + 24} Q300 {TABLE + 14} 700 {TABLE + 26} T1300 {TABLE + 20}' fill='none' stroke='#d08e57' stroke-width='6'/>")
    # cuencos con más naranjas al fondo de la mesa (izquierda)
    s.append(f"<path d='M40 {TABLE - 8} Q40 {TABLE - 90} 120 {TABLE - 90} Q200 {TABLE - 90} 200 {TABLE - 8} Z' fill='#4fc3f7' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<circle cx='95' cy='{TABLE - 110}' r='42' fill='#ff9a1f' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<circle cx='150' cy='{TABLE - 100}' r='38' fill='#ffac33' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M40 {TABLE - 90} L200 {TABLE - 90}' stroke='{INK}' stroke-width='7'/>")
    b = balloon(t)
    if b:
        bal_svg, knot = b
    else:
        bal_svg, knot = "", None
    s.append(string(t, knot))
    s.append(bal_svg)
    pe, src = peel(t)
    s.append(orange(t))
    s.append(pe)
    s.append(mist(t, src))
    s.append(burst(t))
    s.append("</g>")
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff' opacity='{0.55*flash:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
