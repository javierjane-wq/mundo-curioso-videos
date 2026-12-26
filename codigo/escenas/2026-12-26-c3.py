"""2026-12-26-c3 · Récord Guinness del muñeco de nieve más alto: Olympia, una muñeca de nieve de
37,21 m (122 ft 1 in) que hicieron en un mes los vecinos de Bethel (Maine, EE. UU.), terminada el
26-02-2008; sus brazos eran dos abetos de unos 9 m (30 ft) y tenía la altura de un edificio de 11 pisos.

Una muñeca de nieve original se monta bola a bola en un valle nevado; le salen dos abetos como brazos,
quitanieves diminutos le traen nieve; la cámara se aleja y aparecen casitas y abetos minúsculos a sus
pies... y en la REVELACION un edificio de 11 pisos sube a su lado hasta su altura, se encienden sus
ventanas, el cielo se vuelve dorado, halo y destellos, zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.5
MUSICA = 2

CX = 470          # eje de la muñeca
GROUND = 1820     # pie de la muñeca
B1 = (1652, 172)  # bola de abajo (cy, r)
B2 = (1392, 132)  # bola del medio
B3 = (1190, 100)  # cabeza

rng = np.random.default_rng(1226)
SNOW = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 10), rng.uniform(60, 140), rng.uniform(0, 6.28)) for _ in range(90)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(260, 470), rng.uniform(0, 1)) for _ in range(16)]
HOUSES = [(70, "#e2574c"), (150, "#4f8fd8"), (245, "#f2b33d"), (700, "#58b368"), (790, "#e2574c"), (905, "#9b6fd6"), (1000, "#4f8fd8")]
PINES = [(30, 1.0), (115, 0.8), (205, 1.1), (300, 0.9), (650, 1.0), (750, 0.85), (860, 1.05), (955, 0.8), (1050, 1.0)]


def pine(x, y, s, col="#2f8f57", dark="#1f6b40", sw=LW):
    """Abeto: tronco y tres pisos de ramas con nieve. Origen en la base del tronco."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    g.append(f"<rect x='-9' y='-30' width='18' height='32' fill='#7a4a2a' stroke='{INK}' stroke-width='{sw}'/>")
    for i, (w, top, bot) in enumerate(((62, -110, -24), (50, -160, -78), (36, -200, -126))):
        g.append(f"<path d='M0 {top} L{w} {bot} L-{w} {bot} Z' fill='{col if i % 2 == 0 else dark}' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'/>")
        g.append(f"<path d='M-{w*0.55:.0f} {bot - (bot-top)*0.45:.0f} Q0 {bot - (bot-top)*0.32:.0f} {w*0.55:.0f} {bot - (bot-top)*0.45:.0f} L{w*0.3:.0f} {top + (bot-top)*0.3:.0f} L0 {top} L-{w*0.3:.0f} {top + (bot-top)*0.3:.0f} Z' fill='#ffffff' opacity='0.9'/>")
    g.append("</g>")
    return "".join(g)


def house(x, y, col, lit):
    """Casita diminuta con tejado nevado. Origen abajo en el centro."""
    win = mix("#4a5a78", "#ffd75e", lit)
    return (f"<g transform='translate({x},{y})'>"
            f"<rect x='-26' y='-40' width='52' height='40' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-34 -38 L0 -66 L34 -38 Z' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<rect x='-16' y='-30' width='12' height='12' fill='{win}' stroke='{INK}' stroke-width='3'/>"
            f"<rect x='5' y='-22' width='12' height='22' fill='#6b3f22' stroke='{INK}' stroke-width='3'/></g>")


def plow(x, y, d, t):
    """Quitanieves diminuto amarillo que empuja nieve."""
    bob = 1.5 * math.sin(t * 20 + x)
    return (f"<g transform='translate({x:.1f},{y + bob:.1f}) scale({d},1)'>"
            f"<ellipse cx='26' cy='-8' rx='16' ry='12' fill='#ffffff' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='-22' y='-26' width='38' height='18' rx='3' fill='#ffc52e' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='-16' y='-40' width='18' height='16' rx='3' fill='#ffc52e' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='-12' y='-36' width='10' height='8' fill='#9fd8ff'/>"
            f"<rect x='16' y='-28' width='6' height='22' fill='#888' stroke='{INK}' stroke-width='3'/>"
            f"<circle cx='-12' cy='-6' r='7' fill='#333' stroke='{INK}' stroke-width='3'/>"
            f"<circle cx='8' cy='-6' r='7' fill='#333' stroke='{INK}' stroke-width='3'/></g>")


def ball(cy, r, extra=""):
    return (f"<circle cx='{CX}' cy='{cy:.1f}' r='{r}' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M{CX + r*0.15:.0f} {cy + r*0.92:.0f} A{r} {r} 0 0 0 {CX + r*0.92:.0f} {cy + r*0.2:.0f} "
            f"A{r*1.1:.0f} {r*1.1:.0f} 0 0 1 {CX + r*0.15:.0f} {cy + r*0.92:.0f} Z' fill='#cfe3f5'/>" + extra)


def tire(x, y, r):
    return (f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='#2b2b33' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r*0.45:.1f}' fill='#7c8494' stroke='{INK}' stroke-width='4'/>")


def snowwoman(t, glow):
    g = []
    # bola de abajo: entra rodando desde la izquierda
    k1 = seg(t, 0, 1.0)
    x1 = lerp(-260, 0, k1)
    rot = lerp(-400, 0, k1)
    g.append(f"<g transform='translate({x1:.1f},0)'>")
    g.append(f"<ellipse cx='{CX}' cy='{GROUND - 4}' rx='200' ry='24' fill='#7f9fc4' opacity='0.45'/>")
    g.append(ball(B1[0], B1[1]))
    # botones-neumático (giran con la bola mientras rueda)
    g.append(f"<g transform='rotate({rot:.1f},{CX},{B1[0]})'>{tire(CX, B1[0] - 70, 24)}{tire(CX, B1[0] + 10, 24)}</g>")
    g.append("</g>")
    # brazos: dos abetos (aparecen con rebote 2.3-2.9) y saludan
    ka = rebote(t, 2.3, 0.6)
    wave = 6 * math.sin(t * 3.2)
    if ka > 0:
        for side in (-1, 1):
            ang = side * (48 + (wave if side == 1 else -wave * 0.5))
            g.append(f"<g transform='translate({CX + side * 118},{B2[0] - 20}) rotate({ang:.1f}) scale({ka:.3f})'>"
                     f"{pine(0, 30, 1.45)}</g>")
    # bola del medio: cae (0.35-0.95)
    k2 = seg(t, 0.35, 0.95)
    y2 = lerp(-500, 0, k2) + (-14 * math.sin(math.pi * seg(t, 0.95, 1.2)))
    if t > 0.3:
        g.append(f"<g transform='translate(0,{y2:.1f})'>")
        g.append(ball(B2[0], B2[1]))
        g.append(tire(CX, B2[0] + 20, 22) + tire(CX, B2[0] + 82, 20))
        # bufanda roja con rayas (las puntas ondean)
        fl = 10 * math.sin(t * 5)
        g.append(f"<path d='M{CX - 110} {B2[0] - 118} Q{CX} {B2[0] - 80} {CX + 110} {B2[0] - 118} L{CX + 104} {B2[0] - 82} Q{CX} {B2[0] - 44} {CX - 104} {B2[0] - 82} Z' fill='#e2453c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        g.append(f"<path d='M{CX + 50} {B2[0] - 80} L{CX + 70 + fl:.1f} {B2[0] + 10} L{CX + 118 + fl:.1f} {B2[0] - 4} L{CX + 92} {B2[0] - 92} Z' fill='#e2453c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        for i in range(3):
            yy = B2[0] - 60 + i * 24
            g.append(f"<path d='M{CX + 58 + i*7 + fl*i/3:.1f} {yy} L{CX + 100 + i*6 + fl*i/3:.1f} {yy - 10}' stroke='#ffffff' stroke-width='9'/>")
        g.append("</g>")
    # cabeza: cae (0.75-1.3)
    k3 = seg(t, 0.75, 1.3)
    y3 = lerp(-700, 0, k3) + (-12 * math.sin(math.pi * seg(t, 1.3, 1.55)))
    if t > 0.7:
        tilt = 4 * math.sin(t * 1.7)
        g.append(f"<g transform='translate(0,{y3:.1f}) rotate({tilt:.2f},{CX},{B3[0] + 60})'>")
        g.append(ball(B3[0], B3[1]))
        # mejillas
        g.append(f"<ellipse cx='{CX - 58}' cy='{B3[0] + 26}' rx='17' ry='11' fill='#ff9db0' opacity='0.8'/>"
                 f"<ellipse cx='{CX + 58}' cy='{B3[0] + 26}' rx='17' ry='11' fill='#ff9db0' opacity='0.8'/>")
        # ojos grandes que parpadean, con pestañas largas (esquís en la real)
        blink = 0.12 if (t % 2.7) < 0.12 or abs(t - 5.4) < 0.07 else 1.0
        look = lerp(0, 8, seg(t, 6.0, 6.6))
        for ex in (-36, 36):
            g.append(f"<g transform='translate({CX + ex},{B3[0] - 12}) scale(1,{blink})'>"
                     f"<ellipse rx='22' ry='27' fill='#1d2333' stroke='{INK}' stroke-width='5'/>"
                     f"<circle cx='{look - 5:.1f}' cy='-8' r='8' fill='#ffffff'/><circle cx='{look + 6:.1f}' cy='7' r='4' fill='#ffffff'/></g>")
            if blink > 0.5:
                for j, a in enumerate((-40, -10, 20)):
                    sd = 1 if ex > 0 else -1
                    ax = CX + ex + sd * (10 + j * 8)
                    g.append(f"<path d='M{ax:.0f} {B3[0] - 36} l{sd * 7 + a * 0.05 * sd:.1f} -16' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
        # nariz de zanahoria
        g.append(f"<path d='M{CX - 6} {B3[0] + 4} L{CX + 46} {B3[0] + 18} L{CX - 4} {B3[0] + 24} Z' fill='#ff8a2a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
        # boca rosa sonriente (más abierta en la revelación)
        op = 8 + 10 * glow
        g.append(f"<path d='M{CX - 30} {B3[0] + 42} Q{CX} {B3[0] + 56 + op:.1f} {CX + 30} {B3[0] + 42} Q{CX} {B3[0] + 52} {CX - 30} {B3[0] + 42} Z' fill='#e0475e' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
        # gorro de lana (cae el último, 1.2-1.7)
        kh = seg(t, 1.2, 1.7)
        yh = lerp(-500, 0, kh) + (-10 * math.sin(math.pi * seg(t, 1.7, 1.95)))
        if t > 1.15:
            pm = 3 * math.sin(t * 6)
            g.append(f"<g transform='translate(0,{yh:.1f})'>"
                     f"<path d='M{CX - 92} {B3[0] - 62} Q{CX - 80} {B3[0] - 160} {CX + pm:.1f} {B3[0] - 168} Q{CX + 80} {B3[0] - 160} {CX + 92} {B3[0] - 62} Z' fill='#3a7bd5' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                     f"<path d='M{CX - 70} {B3[0] - 120} Q{CX} {B3[0] - 136} {CX + 70} {B3[0] - 120}' fill='none' stroke='#ffffff' stroke-width='10'/>"
                     f"<rect x='{CX - 100}' y='{B3[0] - 78}' width='200' height='32' rx='14' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>"
                     f"<circle cx='{CX + pm:.1f}' cy='{B3[0] - 172}' r='22' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/></g>")
        g.append("</g>")
    return "".join(g)


def building(t, lit):
    """Edificio de 11 pisos que sube a su lado en la revelación (misma altura que la muñeca)."""
    k = seg(t, 6.35, 7.15)
    if k <= 0:
        return ""
    over = 1 + 0.05 * math.sin(math.pi * seg(t, 6.95, 7.5))
    x0, x1, base, top = 775, 975, GROUND - 6, 1010
    h = (base - top) * k * over
    floors = 11
    fh = (base - top) / floors
    g = [f"<g>"]
    g.append(f"<rect x='{x0}' y='{base - h:.1f}' width='{x1 - x0}' height='{h:.1f}' fill='#8a94b0' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='{x0 - 8}' y='{base - h - 18:.1f}' width='{x1 - x0 + 16}' height='22' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
    for f in range(floors):
        yf = base - (f + 1) * fh + 14
        if yf < base - h + 6:
            continue
        on = lit * clamp((6.9 + f * 0.05 - t) * -6 + 1) if t > 6.9 else 0
        for c in range(3):
            wx = x0 + 22 + c * 62
            col = mix("#4b5677", "#ffd75e", on if (f + c) % 4 != 1 else on * 0.6)
            g.append(f"<rect x='{wx}' y='{yf:.1f}' width='42' height='{fh - 30:.1f}' rx='4' fill='{col}' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    glow = seg(t, REVELACION, REVELACION + 0.6)
    top = mix("#7fc3f0", "#6a4fb8", glow)
    mid = mix("#bfe4fb", "#ff8fa6", glow)
    low = mix("#eaf6ff", "#ffd27a", glow)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff8d0' stop-opacity='{0.9*glow:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffd36b' stop-opacity='{0.5*glow:.3f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol de invierno bajo
    sx, sy = lerp(170, 230, seg(t, 0, 10)), lerp(900, 1010, glow)
    s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{lerp(60, 85, glow):.0f}' fill='{mix('#fff6c8', '#ffcf55', glow)}' stroke='{mix('#ffe08a', '#ff9a3c', glow)}' stroke-width='8'/>")
    # nubes que pasan
    for i, (cy, sc, sp) in enumerate(((330, 1.2, 18), (620, 0.9, 26), (860, 1.0, 14))):
        dx = (t * sp + i * 430) % 1500 - 300
        col = mix("#ffffff", "#ffe1ea", glow)
        s.append(f"<g transform='translate({dx:.0f},{cy}) scale({sc})' opacity='0.92'><path d='M0 50 Q10 0 70 14 Q100 -30 160 6 Q220 -10 240 50 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # cámara: se aleja 4.2-6.4 y vuelve a acercarse en la revelación
    z = lerp(1.13, 1.0, seg(t, 4.2, 6.4)) + 0.09 * seg(t, REVELACION, 7.8)
    zx, zy = lerp(CX, 560, seg(t, REVELACION, 7.8)), 1905
    w = []
    # montañas nevadas
    m1 = mix("#8fa8d6", "#9a7cc0", glow); m2 = mix("#a9bfe6", "#c08cc4", glow)
    w.append(f"<path d='M-60 1420 L140 1150 L260 1280 L430 1080 L600 1300 L760 1120 L920 1290 L1140 1140 L1140 1600 L-60 1600 Z' fill='{m1}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for px, py in ((140, 1150), (430, 1080), (760, 1120), (1140, 1140)):
        w.append(f"<path d='M{px - 50} {py + 68} L{px} {py} L{px + 50} {py + 68} L{px + 22} {py + 54} L{px} {py + 70} L{px - 22} {py + 54} Z' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    w.append(f"<path d='M-60 1560 Q260 1430 560 1520 T1140 1480 L1140 1700 L-60 1700 Z' fill='{m2}' stroke='{INK}' stroke-width='{LW}'/>")
    # suelo nevado
    w.append(f"<path d='M-80 1640 Q300 1590 640 1640 T1160 1625 L1160 2100 L-80 2100 Z' fill='{mix('#f4f9ff', '#fff1dc', glow)}' stroke='{INK}' stroke-width='{LW}'/>")
    w.append(f"<path d='M-80 1800 Q360 1760 700 1810 T1160 1795 L1160 2100 L-80 2100 Z' fill='{mix('#e3eefb', '#ffe6c8', glow)}'/>")
    # halo detrás de la muñeca
    if glow > 0:
        w.append(f"<circle cx='{CX}' cy='1380' r='{lerp(300, 620, glow):.0f}' fill='url(#halo)'/>")
    # abetos y casitas diminutos al fondo (escala)
    for px, sc in PINES:
        w.append(pine(px, 1668, 0.34 * sc, sw=6))
    w.append(building(t, glow))
    lit = 0.35 + 0.65 * glow
    for hx, col in HOUSES:
        w.append(house(hx, 1690 + (hx % 3) * 6, col, lit))
    # humo de chimenea
    for hx, _ in HOUSES[::2]:
        for j in range(3):
            ph = (t * 0.6 + j / 3 + hx * 0.01) % 1
            w.append(f"<circle cx='{hx + 14 + 8*math.sin(ph*6):.0f}' cy='{1625 - ph*60:.0f}' r='{4 + ph*7:.1f}' fill='#ffffff' opacity='{0.8*(1-ph):.2f}'/>")
    # quitanieves diminutos que traen nieve
    for i, (y0, sp, ph) in enumerate(((1850, 70, 0.0), (1895, 55, 0.5))):
        px = (t * sp + ph * 900 + i * 300) % 1300 - 120
        w.append(plow(px, y0, 1, t))
    w.append(snowwoman(t, glow))
    # personitas mirando
    for i, px in enumerate((640, 690, 270)):
        hop = 6 * abs(math.sin(t * 4 + i)) * glow
        w.append(f"<g transform='translate({px},{1900 - hop:.1f})'><rect x='-6' y='-26' width='12' height='22' rx='5' fill='{['#e2453c', '#3a7bd5', '#58b368'][i]}' stroke='{INK}' stroke-width='3'/>"
                 f"<circle cx='0' cy='-32' r='7' fill='#f6c39a' stroke='{INK}' stroke-width='3'/></g>")
    # destellos de la revelación
    if glow > 0:
        for ang, rad, ph in SPARK:
            a = ang + t * 0.5
            px, py = CX + rad * math.cos(a), 1380 + rad * 0.9 * math.sin(a)
            if py < 1040:
                continue
            tw = glow * (0.5 + 0.5 * math.sin(t * 7 + ph * 6))
            r = 10 + 14 * tw
            w.append(f"<path d='M{px:.0f} {py - r:.0f} L{px + r*0.3:.0f} {py - r*0.3:.0f} L{px + r:.0f} {py:.0f} L{px + r*0.3:.0f} {py + r*0.3:.0f} L{px:.0f} {py + r:.0f} L{px - r*0.3:.0f} {py + r*0.3:.0f} L{px - r:.0f} {py:.0f} L{px - r*0.3:.0f} {py - r*0.3:.0f} Z' fill='#fff6b0' stroke='{INK}' stroke-width='3' opacity='{tw:.2f}'/>")
    s.append(f"<g transform='translate({zx:.1f},{zy}) scale({z:.4f}) translate({-zx:.1f},{-zy})'>{''.join(w)}</g>")
    # nieve cayendo (delante)
    for x, y, r, sp, ph in SNOW:
        yy = (y + t * sp) % (H + 40) - 20
        xx = x + 18 * math.sin(t * 1.3 + ph)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#ffffff' opacity='0.85'/>")
    s.append("</svg>")
    return "".join(s)
