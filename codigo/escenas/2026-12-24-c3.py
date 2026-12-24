"""2026-12-24-c3 · Récords: el ataque de hipo más largo registrado lo tuvo Charles Osborne (EE. UU.): empezó en 1922
mientras levantaba un cerdo para pesarlo y no paró hasta febrero de 1990, unos 68 años, con 20-40 hipos por minuto
(Guinness World Records «Longest attack of hiccups» y noticia del 11-07-2023).

Un granjero original levanta un cerdo en su granja, lo deja en el suelo… y le entra hipo (cada hipo, un saltito y una
burbuja). Pasan los días y las noches a toda velocidad, el árbol cambia de estación y el granjero se hace viejo sin
dejar de hipar; en la REVELACION da un hipo enorme: salta, vuela el sombrero, estallan burbujas y rayos dorados.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 6.6    # hipo gigante: golpe musical
MUSICA = 8

FX, FY = 400, 1790            # pies del granjero
PIGX, PIGY = 760, 1735        # cerdo en el suelo (centro del cuerpo)
HIPOS = [2.4, 3.05, 3.7, 4.35, 4.95, 5.5, 6.05]
GRANDE = 6.6
HIPOS_FIN = [8.0, 8.85, 9.6]
ST = f"stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' stroke-linecap='round'"

rng = np.random.default_rng(2412)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1150), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(60)]
FLORES = [(rng.uniform(30, 1050), rng.uniform(1600, 1900), rng.choice(['#ffd23f', '#ff7aa8', '#ffffff'])) for _ in range(26)]
BURBUJAS = [(rng.uniform(0, 6.28), rng.uniform(260, 620), rng.uniform(22, 48), rng.uniform(-0.15, 0.15)) for _ in range(16)]


def parpadeo(t, tiempos):
    p = 1.0
    for tp in tiempos:
        d = abs(t - tp)
        if d < 0.1: p = min(p, max(0.08, d / 0.1))
    return p


def golpe(t, h, ancho=0.16):
    """Pulso del hipo: 0 -> 1 -> 0 en ~ancho s."""
    if t < h or t > h + ancho: return 0.0
    return math.sin(math.pi * (t - h) / ancho)


def hipo(t):
    j = sum(golpe(t, h) for h in HIPOS + HIPOS_FIN)
    return clamp(j)


def salto_grande(t):
    return math.sin(math.pi * clamp((t - GRANDE) / 0.55))


def dia(t):
    """1 = día. Entre 5 y 7,45 s los días y las noches pasan a toda velocidad."""
    if 4.4 < t < 6.44:
        f = (t - 4.4) / 0.68
        return 0.5 + 0.5 * math.cos(2 * math.pi * f)
    return 1.0


def edad(t):
    return seg(t, 4.4, 6.4)


# ---------- cerdo ----------
def cerdo(x, y, mira, t, patas, esc=1.0):
    """Cerdito rosa original. mira = 1 a la derecha, -1 a la izquierda."""
    bl = parpadeo(t, (1.1, 3.0, 4.4, 6.3, 8.9))
    rosa, osc = "#f7a8b8", "#e07890"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({mira * esc:.3f},{esc:.3f})'>"]
    # patas
    for px, fase in ((-62, 0), (-28, 1.6), (40, 0.8), (72, 2.4)):
        dy = patas * 10 * math.sin(t * 16 + fase)
        g.append(f"<rect x='{px - 14}' y='{30 + dy:.1f}' width='28' height='52' rx='10' fill='{rosa}' stroke='{INK}' stroke-width='7'/>"
                 f"<rect x='{px - 14}' y='{66 + dy:.1f}' width='28' height='16' rx='6' fill='#8a4b55' stroke='{INK}' stroke-width='6'/>")
    # cola rizada
    g.append(f"<path d='M-108 -12 q-30 -8 -26 -32 q6 -20 22 -8 q10 12 -8 18 q-18 4 -24 -10' fill='none' stroke='{INK}' stroke-width='13' stroke-linecap='round'/>"
             f"<path d='M-108 -12 q-30 -8 -26 -32 q6 -20 22 -8 q10 12 -8 18 q-18 4 -24 -10' fill='none' stroke='{osc}' stroke-width='6' stroke-linecap='round'/>")
    # cuerpo
    g.append(f"<ellipse cx='0' cy='0' rx='112' ry='76' fill='{rosa}' {ST}/>")
    g.append(f"<ellipse cx='-20' cy='30' rx='60' ry='26' fill='#fbc4cf' opacity='0.8'/>")
    # cabeza
    g.append(f"<circle cx='96' cy='-34' r='58' fill='{rosa}' {ST}/>")
    oreja = 6 * math.sin(t * 5)
    g.append(f"<path d='M64 -76 L58 {-128 + oreja:.0f} L100 -88 Z' fill='{osc}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M110 -88 L132 {-136 - oreja:.0f} L142 -72 Z' fill='{osc}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # hocico
    g.append(f"<ellipse cx='150' cy='-22' rx='26' ry='32' fill='#f590a6' stroke='{INK}' stroke-width='7'/>"
             f"<ellipse cx='145' cy='-34' rx='5' ry='8' fill='#8a3b4b'/><ellipse cx='147' cy='-10' rx='5' ry='8' fill='#8a3b4b'/>")
    # ojo y moflete
    g.append(f"<g transform='translate(104,-52) scale(1,{bl:.2f})'><ellipse rx='13' ry='16' fill='#fff' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='4' cy='1' r='8' fill='#2a1a14'/><circle cx='1' cy='-3' r='3' fill='#fff'/></g>")
    g.append(f"<circle cx='92' cy='-8' r='13' fill='#ff7f9a' opacity='0.7'/>")
    g.append(f"<path d='M108 4 q12 10 24 2' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def pos_cerdo(t):
    """(x, y, mira, patas, en_brazos)"""
    lev = seg(t, 0.0, 1.1)
    hy = FY - lerp(300, 425, lev) + 6 * math.sin(t * 20) * (1 - seg(t, 1.1, 1.4))
    if t < 1.6:
        return FX + 8, hy, 1, 1.0, True
    k = seg(t, 1.6, 2.15)
    x = lerp(FX + 8, PIGX, k)
    y = lerp(hy, PIGY, k) - 170 * math.sin(math.pi * k)
    if t < 2.15:
        return x, y, 1, 1.0, False
    if t < 4.0:
        return PIGX, PIGY + 3 * math.sin(t * 4), -1, 0.0, False
    ida = seg(t, 4.0, 5.2)
    return lerp(PIGX, 1320, ida), PIGY - abs(10 * math.sin(t * 16)) * (ida > 0), 1, 1.0, False


# ---------- granjero ----------
def brazo(sx, sy, hx, hy, ex, ey, col):
    d = f"M{sx:.1f} {sy:.1f} Q{ex:.1f} {ey:.1f} {hx:.1f} {hy:.1f}"
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='62' stroke-linecap='round'/>"
            f"<path d='{d}' fill='none' stroke='{col}' stroke-width='44' stroke-linecap='round'/>"
            f"<circle cx='{hx:.1f}' cy='{hy:.1f}' r='26' fill='#f3c49c' stroke='{INK}' stroke-width='8'/>")


def granjero(t, luz):
    c = lambda col: mix(mix(col, "#1d2550", 0.55), col, luz)
    a = edad(t)
    j = hipo(t)
    sg = salto_grande(t)
    esfuerzo = seg(t, 0.2, 0.6) * (1 - seg(t, 1.35, 1.6))
    dy = -26 * j - 90 * sg + 3 * math.sin(t * 3)
    sq = 1 + 0.04 * j + 0.05 * sg
    pelo = mix("#6b3d1f", "#eeeef2", a)
    g = [f"<ellipse cx='{FX}' cy='{FY + 6}' rx='{150 - 40 * sg:.0f}' ry='22' fill='#000' opacity='0.22'/>",
         f"<g transform='translate({FX},{FY + dy:.1f}) scale({1 / sq:.3f},{sq:.3f})'>"]
    # botas
    for x in (-48, 48):
        g.append(f"<path d='M{x - 34} -58 L{x + 26} -58 L{x + 30} -30 Q{x + 62} -26 {x + 58} 0 L{x - 38} 0 Z' fill='{c('#6b4426')}' {ST}/>")
    # pantalón del peto
    g.append(f"<path d='M-82 -280 L-90 -50 L-14 -50 L0 -170 L14 -50 L90 -50 L82 -280 Z' fill='{c('#3f6fc4')}' {ST}/>")
    g.append(f"<path d='M-50 -150 L-54 -60 M50 -150 L54 -60' stroke='{c('#2d559e')}' stroke-width='7' stroke-linecap='round'/>")
    # camisa de cuadros
    g.append(f"<path d='M-100 -280 L-104 -430 Q-100 -480 -40 -486 L40 -486 Q100 -480 104 -430 L100 -280 Z' fill='{c('#d8443a')}' {ST}/>")
    for yy in (-450, -400, -350, -300):
        g.append(f"<path d='M-98 {yy} L98 {yy}' stroke='{c('#a72b25')}' stroke-width='9' opacity='0.8'/>")
    for xx in (-70, -30, 30, 70):
        g.append(f"<path d='M{xx} -482 L{xx} -282' stroke='{c('#a72b25')}' stroke-width='9' opacity='0.8'/>")
    # peto
    g.append(f"<path d='M-62 -400 L62 -400 L70 -270 L-70 -270 Z' fill='{c('#3f6fc4')}' {ST}/>")
    g.append(f"<rect x='-30' y='-370' width='60' height='40' rx='8' fill='{c('#2d559e')}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-56 -398 L-78 -482 M56 -398 L78 -482' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
             f"<path d='M-56 -398 L-78 -482 M56 -398 L78 -482' stroke='{c('#3f6fc4')}' stroke-width='14' stroke-linecap='round'/>")
    for bx in (-54, 54):
        g.append(f"<circle cx='{bx}' cy='-396' r='12' fill='{c('#ffd23f')}' stroke='{INK}' stroke-width='5'/>")
    # cuello
    g.append(f"<rect x='-30' y='-520' width='60' height='46' fill='{c('#eab38a')}' stroke='{INK}' stroke-width='7'/>")
    # cabeza
    hy = -590
    g.append(f"<g transform='rotate({4 * math.sin(t * 2.2) - 6 * esfuerzo:.2f} 0 -500)'>")
    for ox in (-88, 88):
        g.append(f"<ellipse cx='{ox}' cy='{hy + 6}' rx='20' ry='28' fill='{c('#eab38a')}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<ellipse cx='0' cy='{hy}' rx='86' ry='92' fill='{c('#f3c49c')}' {ST}/>")
    # patillas (encanecen)
    for s in (-1, 1):
        g.append(f"<path d='M{s * 82} {hy - 40} Q{s * 92} {hy - 4} {s * 74} {hy + 22} L{s * 64} {hy - 36} Z' fill='{pelo}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # arrugas de la frente (con la edad)
    if a > 0.05:
        g.append(f"<path d='M-36 {hy - 58} q36 -10 72 0 M-26 {hy - 44} q26 -8 52 0' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round' opacity='{a:.2f}'/>")
    # ojos
    bl = parpadeo(t, (0.9, 3.8, 6.2, 9.2))
    susto = max(j, sg)
    for ex in (-34, 34):
        if esfuerzo > 0.5:
            d = 1 if ex < 0 else -1
            g.append(f"<path d='M{ex - 14 * d} {hy - 28} L{ex + 10 * d} {hy - 16} L{ex - 14 * d} {hy - 4}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/>")
        else:
            r = 17 + 8 * susto
            g.append(f"<g transform='translate({ex},{hy - 16}) scale(1,{bl if susto < 0.2 else 1:.2f})'><ellipse rx='{r:.1f}' ry='{r + 4:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                     f"<circle cx='0' cy='0' r='{10 - 2 * susto:.1f}' fill='#2a1a14'/><circle cx='-4' cy='-5' r='4' fill='#fff'/></g>")
    # gafas redondas al hacerse mayor
    if a > 0.55:
        op = seg(a, 0.55, 0.75)
        g.append(f"<g opacity='{op:.2f}'><circle cx='-34' cy='{hy - 16}' r='32' fill='none' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='34' cy='{hy - 16}' r='32' fill='none' stroke='{INK}' stroke-width='6'/><path d='M-2 {hy - 18} L2 {hy - 18}' stroke='{INK}' stroke-width='6'/></g>")
    # cejas
    ce = -10 * susto
    g.append(f"<path d='M-54 {hy - 50 + ce:.0f} q20 -12 40 0 M14 {hy - 50 + ce:.0f} q20 -12 40 0' fill='none' stroke='{pelo}' stroke-width='10' stroke-linecap='round'/>")
    # nariz
    g.append(f"<ellipse cx='0' cy='{hy + 14}' rx='20' ry='17' fill='{c('#ec9f7c')}' stroke='{INK}' stroke-width='7'/>")
    # mofletes
    for mx in (-52, 52):
        g.append(f"<circle cx='{mx}' cy='{hy + 24}' r='15' fill='#f58f86' opacity='0.55'/>")
    # boca: sonrisa; con el hipo, "o" redonda; con esfuerzo, dientes apretados
    if susto > 0.2:
        g.append(f"<ellipse cx='0' cy='{hy + 52}' rx='{12 + 10 * susto:.0f}' ry='{14 + 12 * susto:.0f}' fill='#7a2328' stroke='{INK}' stroke-width='7'/>")
    elif esfuerzo > 0.5:
        g.append(f"<rect x='-28' y='{hy + 40}' width='56' height='22' rx='8' fill='#fff' stroke='{INK}' stroke-width='7'/><path d='M-28 {hy + 51} L28 {hy + 51}' stroke='{INK}' stroke-width='4'/>")
    else:
        g.append(f"<path d='M-26 {hy + 44} Q0 {hy + 66} 26 {hy + 44}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    # bigote (crece y encanece con los años)
    if a > 0.15:
        b = seg(a, 0.15, 0.6)
        g.append(f"<path d='M0 {hy + 30} Q{-30 * b - 10:.0f} {hy + 24} {-52 * b - 8:.0f} {hy + 42} Q{-24 * b:.0f} {hy + 46} 0 {hy + 38} Q{24 * b:.0f} {hy + 46} {52 * b + 8:.0f} {hy + 42} Q{30 * b + 10:.0f} {hy + 24} 0 {hy + 30} Z' fill='{pelo}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # sombrero de paja (salta en el hipo gigante)
    hs = -150 * math.sin(math.pi * clamp((t - GRANDE) / 0.8))
    hr = 14 * math.sin(math.pi * clamp((t - GRANDE) / 0.8))
    g.append(f"<g transform='translate(0,{hs:.1f}) rotate({hr:.1f} 0 {hy - 70})'>")
    g.append(f"<path d='M-66 {hy - 70} Q-70 {hy - 150} 0 {hy - 154} Q70 {hy - 150} 66 {hy - 70} Z' fill='{c('#f2c45a')}' {ST}/>")
    g.append(f"<path d='M-67 {hy - 96} Q0 {hy - 110} 67 {hy - 96} L68 {hy - 74} Q0 {hy - 88} -68 {hy - 74} Z' fill='{c('#c0392b')}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='0' cy='{hy - 68}' rx='138' ry='26' fill='{c('#f2c45a')}' {ST}/>")
    g.append(f"<path d='M-110 {hy - 66} Q0 {hy - 50} 110 {hy - 66}' fill='none' stroke='{c('#c99a33')}' stroke-width='6'/>")
    g.append("</g></g></g>")
    # brazos
    px, py, _, _, en_brazos = pos_cerdo(t)
    ly = py - FY - dy
    rest = seg(t, 1.6, 2.15)
    arriba = sg
    if en_brazos:
        lh, rh = (-92, ly + 10), (112, ly + 4)
    else:
        lh = (lerp(-92, -118, rest), lerp(ly + 10, -262, rest))
        rh = (lerp(112, 118, rest), lerp(ly + 4, -262, rest))
    # con el hipo las manos van a la tripa; en el hipo gigante, arriba
    lh = (lerp(lh[0], -50, 0.6 * j), lerp(lh[1], -330, 0.6 * j))
    rh = (lerp(rh[0], 50, 0.6 * j), lerp(rh[1], -330, 0.6 * j))
    lh = (lerp(lh[0], -190, arriba), lerp(lh[1], -700, arriba))
    rh = (lerp(rh[0], 190, arriba), lerp(rh[1], -700, arriba))
    g.append(f"<g transform='translate({FX},{FY + dy:.1f}) scale({1 / sq:.3f},{sq:.3f})'>")
    g.append(brazo(-92, -452, lh[0], lh[1], -140, (lh[1] - 452) / 2 - 140, c('#d8443a')))
    g.append(brazo(92, -452, rh[0], rh[1], 140, (rh[1] - 452) / 2 - 140, c('#d8443a')))
    g.append("</g>")
    return "".join(g), dy


def boca(dy):
    return FX, FY + dy - 590 + 52


# ---------- fondo ----------
def arbol(t, luz):
    c = lambda col: mix(mix(col, "#1d2550", 0.55), col, luz)
    if 4.4 < t < 6.44:
        cic = ((t - 4.4) / 1.02) % 1.0
        est = ["#4fae4a", "#e8892e", "#f4f7fb", "#7bd06a"]
        i = int(cic * 4); f = cic * 4 - i
        copa = mix(est[i], est[(i + 1) % 4], ease(f))
    else:
        copa = "#4fae4a"
    x, y = 150, 1360
    bal = 5 * math.sin(t * 1.7)
    g = [f"<path d='M{x - 22} {y} L{x - 14} {y - 170} L{x + 14} {y - 170} L{x + 22} {y} Z' fill='{c('#8a5a34')}' {ST}/>"]
    for cx, cy, r in ((x - 70, y - 210, 80), (x + 70, y - 215, 78), (x, y - 290, 100), (x, y - 190, 84)):
        g.append(f"<circle cx='{cx + bal:.0f}' cy='{cy}' r='{r}' fill='{c(copa)}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M{x - 60 + bal:.0f} {y - 280} q20 -24 44 -10' fill='none' stroke='#fff' stroke-width='8' stroke-linecap='round' opacity='0.35'/>")
    return "".join(g)


def granero(luz):
    c = lambda col: mix(mix(col, "#1d2550", 0.55), col, luz)
    x0, x1, y0, y1 = 640, 1000, 1150, 1440
    g = [f"<path d='M{x0 - 20} {y0 + 10} L{(x0 + x1) / 2} {y0 - 140} L{x1 + 20} {y0 + 10} Z' fill='{c('#7a2a24')}' {ST}/>",
         f"<rect x='{x0}' y='{y0}' width='{x1 - x0}' height='{y1 - y0}' fill='{c('#c9473b')}' {ST}/>"]
    for xx in range(x0 + 40, x1, 40):
        g.append(f"<path d='M{xx} {y0 + 6} L{xx} {y1 - 6}' stroke='{c('#a53a30')}' stroke-width='5'/>")
    dx0, dx1, dy0 = 750, 890, 1280
    g.append(f"<rect x='{dx0}' y='{dy0}' width='{dx1 - dx0}' height='{y1 - dy0}' fill='{c('#f4efe4')}' {ST}/>")
    g.append(f"<path d='M{dx0} {dy0} L{dx1} {y1} M{dx1} {dy0} L{dx0} {y1}' stroke='{c('#f4efe4')}' stroke-width='18'/>"
             f"<path d='M{dx0} {dy0} L{dx1} {y1} M{dx1} {dy0} L{dx0} {y1}' stroke='{c('#c9473b')}' stroke-width='9'/>")
    g.append(f"<rect x='{(x0 + x1) / 2 - 40}' y='{y0 - 70}' width='80' height='70' fill='{c('#f4efe4')}' {ST}/>"
             f"<rect x='{(x0 + x1) / 2 - 28}' y='{y0 - 58}' width='56' height='50' fill='{c('#3b2a22')}' stroke='{INK}' stroke-width='6'/>")
    return "".join(g)


def valla(luz):
    c = lambda col: mix(mix(col, "#1d2550", 0.55), col, luz)
    g = []
    for y in (1488, 1538):
        g.append(f"<rect x='-20' y='{y}' width='{W + 40}' height='20' rx='6' fill='{c('#d9a05b')}' stroke='{INK}' stroke-width='7'/>")
    for x in range(30, W, 130):
        g.append(f"<rect x='{x}' y='1460' width='28' height='120' rx='6' fill='{c('#c48a48')}' stroke='{INK}' stroke-width='7'/>")
    return "".join(g)


def burbuja(x, y, r, op):
    return (f"<g opacity='{op:.2f}'><circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='#bfe8ff' fill-opacity='0.55' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M{x - r * 0.55:.1f} {y - r * 0.15:.1f} A{r * 0.6:.1f} {r * 0.6:.1f} 0 0 1 {x - r * 0.1:.1f} {y - r * 0.6:.1f}' fill='none' stroke='#fff' stroke-width='{max(4, r * 0.16):.1f}' stroke-linecap='round'/></g>")


def frame(t):
    luz = dia(t)
    rev = seg(t, GRANDE - 0.05, GRANDE + 0.35)
    top = mix(mix("#0f1640", "#5ab8f0", luz), "#ffb347", rev * 0.55)
    mid = mix(mix("#26306a", "#9bd8f7", luz), "#ffd27a", rev * 0.5)
    low = mix(mix("#3a3f7a", "#d9f1fb", luz), "#fff0b8", rev * 0.5)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.9'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    esc = []
    # estrellas de noche
    for sx, sy, sr, ph in STARS:
        a = (1 - luz) * (0.6 + 0.4 * math.sin(t * 5 + ph))
        if a > 0.05: esc.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # sol (y luna) cruzando el cielo a toda velocidad en el paso del tiempo
    if 4.4 < t < 6.44:
        f = ((t - 4.4) / 0.68) % 1.0
        ang = math.pi * (1 - (f + 0.5) % 1.0)
        sx, sy = 540 + 520 * math.cos(ang), 1120 - 420 * math.sin(ang)
        mang = math.pi * (1 - f)
        mxp, myp = 540 + 520 * math.cos(mang), 1120 - 420 * math.sin(mang)
        esc.append(f"<circle cx='{mxp:.0f}' cy='{myp:.0f}' r='52' fill='#f4f1dc' stroke='{INK}' stroke-width='7'/>"
                   f"<circle cx='{mxp + 22:.0f}' cy='{myp - 14:.0f}' r='42' fill='{mid}'/>")
    else:
        sx, sy = 985, 770 - 8 * math.sin(t * 1.3)
    esc.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='150' fill='url(#glow)'/>")
    for i in range(12):
        a = i * 30 + t * 25
        esc.append(f"<path d='M{sx + 78 * math.cos(math.radians(a)):.0f} {sy + 78 * math.sin(math.radians(a)):.0f} L{sx + 104 * math.cos(math.radians(a)):.0f} {sy + 104 * math.sin(math.radians(a)):.0f}' stroke='#ffc93c' stroke-width='10' stroke-linecap='round'/>")
    esc.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='62' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    # nubes
    for i, (cx, cy, sc, sp) in enumerate(((150, 880, 1.2, 22), (720, 980, 1.0, 30), (430, 1080, 0.8, 16))):
        dx = (cx + t * sp + 260 * clamp(t - 4.4, 0, 2.04)) % 1400 - 200
        col = mix(mix("#5a6296", "#ffffff", luz), "#fff3d6", rev * 0.5)
        esc.append(f"<g transform='translate({dx:.0f},{cy}) scale({sc})'><path d='M0 40 Q10 -6 60 4 Q90 -40 150 -6 Q200 -24 220 40 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    # rayos dorados de la revelación
    if rev > 0:
        bx, by = boca(salto_grande(t) * -90)
        rays = []
        for i in range(16):
            a0 = math.radians(i * 22.5 + t * 30)
            a1 = a0 + math.radians(9)
            R = 1500 * rev
            rays.append(f"<path d='M{bx} {by} L{bx + R * math.cos(a0):.0f} {by + R * math.sin(a0):.0f} L{bx + R * math.cos(a1):.0f} {by + R * math.sin(a1):.0f} Z' fill='#fff3b0' opacity='{0.45 * rev:.2f}'/>")
        esc.append("".join(rays))
    # colinas
    h1 = mix(mix("#2c4a3a", "#7cc860", luz), "#a9d86a", rev * 0.3)
    h2 = mix(mix("#284434", "#5fb04c", luz), "#8fcb56", rev * 0.3)
    esc.append(f"<path d='M-20 1330 Q260 1180 560 1300 T1100 1260 L1100 1920 L-20 1920 Z' fill='{h1}' stroke='{INK}' stroke-width='{LW}'/>")
    esc.append(arbol(t, luz))
    esc.append(granero(luz))
    esc.append(f"<path d='M-20 1440 Q300 1400 600 1440 T1100 1430 L1100 1920 L-20 1920 Z' fill='{h2}' stroke='{INK}' stroke-width='{LW}'/>")
    esc.append(valla(luz))
    # camino de tierra
    esc.append(f"<path d='M180 1920 Q330 1700 560 1610 Q760 1560 1100 1580 L1100 1680 Q800 1660 640 1720 Q470 1800 420 1920 Z' fill='{mix(mix('#5a4636', '#d9b27a', luz), '#e8c48a', rev * 0.3)}' stroke='{INK}' stroke-width='7'/>")
    for fx, fy, fc in FLORES:
        esc.append(f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='9' fill='{mix(mix(fc, '#1d2550', 0.55), fc, luz)}' stroke='{INK}' stroke-width='4'/>")
    # cerdo
    px, py, mira, patas, en_brazos = pos_cerdo(t)
    cuerpo, dy = granjero(t, luz)
    if en_brazos:
        # el cerdo va delante del cuerpo y detrás de los brazos
        # dibujamos cuerpo (sin brazos), cerdo y luego brazos
        idx = cuerpo.rfind(f"<g transform='translate({FX},")
        esc.append(cuerpo[:idx])
        esc.append(cerdo(px, py + dy * 0, mira, t, patas, 0.95))
        esc.append(cuerpo[idx:])
    else:
        esc.append(cerdo(px, py, mira, t, patas, 0.95))
        esc.append(cuerpo)
    # burbujas de hipo
    for h in HIPOS + HIPOS_FIN:
        if h <= t < h + 1.6:
            k = (t - h) / 1.6
            bx, by = boca(dy)
            x = FX + 40 + 120 * k + 18 * math.sin(k * 9)
            y = (FY - 540) - 520 * k
            esc.append(burbuja(x, y, 26 + 40 * k, 1 - seg(k, 0.7, 1.0)))
            if k < 0.25:
                for i in range(6):
                    a = math.radians(i * 60 - 30)
                    r0, r1 = 40 + 60 * k * 4, 60 + 80 * k * 4
                    esc.append(f"<path d='M{FX + 60 + r0 * math.cos(a):.0f} {FY - 540 + dy + r0 * math.sin(a):.0f} L{FX + 60 + r1 * math.cos(a):.0f} {FY - 540 + dy + r1 * math.sin(a):.0f}' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='{1 - k * 4:.2f}'/>")
    # hipo gigante: estallido de burbujas
    if t >= GRANDE:
        k = clamp((t - GRANDE) / 2.4)
        bx, by = FX + 10, FY - 560
        for a, dist, r, dr in BURBUJAS:
            d = 150 + dist * ease(min(1, k * 2.2))
            x = bx + d * math.cos(a + dr * k * 6)
            y = by + d * math.sin(a + dr * k * 6) * 0.8 - 160 * k
            esc.append(burbuja(x, y, r * (0.4 + 0.6 * ease(min(1, k * 3))), 1 - seg(k, 0.75, 1.0)))
    z = 1 + 0.16 * seg(t, GRANDE - 0.05, GRANDE + 0.9)
    s.append(zoom(FX + 40, FY - 560, z, "".join(esc)))
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>{''.join(s)}</svg>"
