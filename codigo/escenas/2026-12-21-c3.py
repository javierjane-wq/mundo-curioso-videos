"""2026-12-21-c3 · Tierra y naturaleza: el muérdago (Viscum album) crece sobre las ramas de otros árboles y lo
siembran los pájaros: los zorzales se tragan enteras sus bayas blancas y sueltan la semilla, muy pegajosa, en la
caca; se queda pegada a la rama y allí brota otro muérdago (Universidad de Oxford «Plants 400: Viscum album»,
Woodland Trust «Mistletoe»).

Un zorzal original llega volando a una rama nevada con una bola de muérdago, se come una baya, la semilla viaja por
su barriga (ventanita) y en la REVELACION cae en la rama de abajo: amanece dorado y brota otro muérdago.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.5
MUSICA = 3

rng = np.random.default_rng(2113)
NIEVE = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 9), rng.uniform(70, 170), rng.uniform(0, 6.28)) for _ in range(70)]
ARBOLES = [(70, 1500, 1.0), (215, 1475, 0.7), (400, 1490, 0.85), (560, 1470, 0.6), (930, 1480, 0.8), (1060, 1505, 1.0)]
PX, PY = 612, 1314          # patas del zorzal
CX, CY = 806, 1708          # donde cae la semilla
BX, BY = 182, 1314          # muérdago grande


def _bola(semilla):
    """Hojas (x, y, ángulo, largo, tono) y bayas de una bola de muérdago de radio ~175."""
    r = np.random.default_rng(semilla); hojas, bayas, tallos = [], [], []
    for n, rad, l in ((17, 122, 58), (12, 78, 56), (7, 34, 52)):
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * (n % 2)) / n + r.uniform(-0.08, 0.08); rr = rad + r.uniform(-8, 8)
            x, y = rr * math.cos(a), rr * math.sin(a)
            tallos.append((x, y))
            for s in (-1, 1): hojas.append((x, y, math.degrees(a) + s * 31, l + r.uniform(-4, 6), r.integers(0, 3)))
            if i % 2 == 0: bayas.append((x, y, a, r.uniform(15, 18)))
    return tallos, hojas, bayas


BOLA1, BOLA2 = _bola(4), _bola(11)
VERDES = ("#7fae3a", "#93c24a", "#6b9a33")


def muerdago(x, y, k, t, bola, sinbaya=False, fase=0.0):
    if k < 0.01: return ""
    tallos, hojas, bayas = bola
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({2.2 * math.sin(t * 1.7 + fase):.2f}) scale({k:.3f})'>",
         f"<circle r='132' fill='#4c7426' stroke='{INK}' stroke-width='{LW}'/>"]
    for a, b in tallos:
        g.append(f"<line x1='0' y1='0' x2='{a:.0f}' y2='{b:.0f}' stroke='#a3b84c' stroke-width='9' stroke-linecap='round'/>")
    for hx, hy, a, l, c in hojas:
        an = a + 3 * math.sin(t * 2.6 + hx * 0.05 + fase)
        g.append(f"<g transform='translate({hx:.0f},{hy:.0f}) rotate({an:.1f})'><path d='M0 0 C{l * 0.3:.0f} -17 {l * 0.8:.0f} -19 {l:.0f} -4 C{l * 1.02:.0f} 10 {l * 0.5:.0f} 16 0 0 Z' "
                 f"fill='{VERDES[c]}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/><path d='M10 -1 L{l * 0.72:.0f} -3' stroke='#d3e88a' stroke-width='3.5' stroke-linecap='round'/></g>")
    for bx, by, a, r in bayas:
        g.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{r:.0f}' fill='#fffdf0' stroke='{INK}' stroke-width='5'/><circle cx='{bx - 5:.0f}' cy='{by - 5:.0f}' r='4.5' fill='#fff'/>"
                 f"<circle cx='{bx + 5:.0f}' cy='{by + 5:.0f}' r='3' fill='#b9b48c'/>")
    g.append("</g>")
    return "".join(g)


def baya(x, y, r=19):
    return (f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='#fffdf0' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='{x - 6:.1f}' cy='{y - 6:.1f}' r='5' fill='#fff'/><circle cx='{x + 6:.1f}' cy='{y + 6:.1f}' r='3.5' fill='#b9b48c'/>")


def ramas(luz):
    c = mix("#6d5546", "#8d6040", luz); cl = mix("#8a7060", "#b98455", luz); n = mix("#e6efff", "#fff6e2", luz)
    st = f"stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'"
    s = []
    # rama de arriba (entra por la izquierda)
    s.append("<g transform='translate(-55,52)'>")
    s.append(f"<path d='M560 1275 Q600 1330 590 1392 L606 1396 Q628 1330 604 1270 Z' fill='{c}' {st}/>")
    s.append(f"<path d='M-150 1296 Q120 1250 330 1262 Q560 1272 700 1262 Q770 1256 800 1196 L818 1204 Q808 1278 735 1294 Q560 1316 330 1316 Q120 1318 -150 1392 Z' fill='{c}' {st}/>")
    s.append(f"<path d='M40 1330 Q220 1292 420 1298 M480 1298 Q560 1300 620 1294' fill='none' stroke='{cl}' stroke-width='8' stroke-linecap='round'/>")
    s.append(f"<path d='M392 1262 Q440 1236 490 1250 Q540 1236 596 1258 Q612 1276 580 1278 Q500 1284 420 1280 Q384 1278 392 1262 Z' fill='{n}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append('</g>')
    # rama de abajo (entra por la derecha)
    s.append(f"<path d='M470 1712 Q430 1660 372 1650 L376 1634 Q452 1644 502 1704 Z' fill='{c}' {st}/>")
    s.append(f"<path d='M1230 1690 Q1040 1708 880 1702 Q640 1692 520 1702 Q400 1712 318 1770 L330 1784 Q420 1742 530 1744 Q700 1752 880 1762 Q1060 1776 1230 1800 Z' fill='{c}' {st}/>")
    s.append(f"<path d='M600 1726 Q760 1728 860 1738 M930 1742 Q1010 1746 1080 1756' fill='none' stroke='{cl}' stroke-width='8' stroke-linecap='round'/>")
    s.append(f"<path d='M548 1702 Q590 1674 640 1686 Q690 1670 742 1692 Q764 1710 730 1714 Q650 1718 574 1718 Q540 1716 548 1702 Z' fill='{n}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    return "".join(s)


CUERPO = "M-182 -240 C-196 -150 -140 -40 -30 -30 C70 -22 150 -52 205 -100 C160 -190 70 -262 -30 -318 Z"
MOTAS = [(-150, -175), (-120, -140), (-90, -178), (-118, -205), (-82, -112), (-52, -146), (-48, -84), (-14, -118), (-8, -62), (28, -90), (62, -62), (-150, -215), (-100, -78)]


def zorzal(t):
    vuelo = 1 - seg(t, 0.75, 1.0)
    llega = seg(t, -0.55, 0.95)
    dx, dy = lerp(270, 0, llega), lerp(-250, 0, llega ** 1.4)
    # dos picotazos a las bayas
    pico = max(seg(t, 2.25, 2.55) * (1 - seg(t, 2.72, 3.0)), 0)
    apuro = seg(t, 4.3, 4.8) * (1 - seg(t, 6.2, 6.4))
    feliz = seg(t, 6.6, 6.8)
    salto = -26 * abs(math.sin((t - 6.7) * 5.2)) * feliz * (1 - seg(t, 7.8, 8.2))
    ang = -22 * pico + 7 * apuro + 1.5 * math.sin(t * 2.2) * (1 - pico) + 9 * vuelo - 9 * seg(t, 3.0, 3.2) * (1 - 1) + 10 * seg(t, 2.95, 3.15) * (1 - seg(t, 3.35, 3.6))
    tiemb = 3.5 * math.sin(t * 48) * apuro
    sy = 1 - 0.07 * apuro + 0.012 * math.sin(t * 4.4); sx = 1 + 0.05 * apuro
    pardo, osc, crema = "#a98258", "#80593a", "#fff0cf"
    g = [f"<g transform='translate({PX + dx + tiemb:.1f},{PY + dy + salto:.1f}) scale(0.84)'>"]
    # patas
    enc = 40 * vuelo
    for x in (-36, 22):
        g.append(f"<path d='M{x} -52 L{x - 4 + enc * 0.6:.0f} {-4 - enc:.0f}' stroke='{INK}' stroke-width='20' stroke-linecap='round'/>"
                 f"<path d='M{x} -52 L{x - 4 + enc * 0.6:.0f} {-4 - enc:.0f}' stroke='#f0a23c' stroke-width='9' stroke-linecap='round'/>")
        if vuelo < 0.5:
            g.append(f"<path d='M{x + 20} 6 L{x - 4} -4 L{x - 34} 8 M{x - 4} -4 L{x - 10} 12' fill='none' stroke='{INK}' stroke-width='19' stroke-linecap='round' stroke-linejoin='round'/>"
                     f"<path d='M{x + 20} 6 L{x - 4} -4 L{x - 34} 8 M{x - 4} -4 L{x - 10} 12' fill='none' stroke='#f0a23c' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<g transform='rotate({ang:.2f}) scale({sx:.3f},{sy:.3f})'>")
    ala = 62 * math.sin(t * 26)
    alad = "M-50 -40 C-40 -150 20 -260 130 -310 C150 -270 150 -240 142 -222 C168 -214 172 -190 156 -168 C176 -154 170 -126 150 -112 C160 -90 140 -60 100 -40 C60 -10 -20 0 -50 -40 Z"
    if vuelo > 0.02:
        g.append(f"<g transform='translate(-10,-200) rotate({ala * 0.8 - 18:.1f}) scale({0.85 * vuelo + 0.1:.2f})'><path d='{alad}' fill='{osc}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    # cola
    cola = -20 * apuro + 5 * math.sin(t * 3.1) - 8 * max(0, math.sin(t * 6.2)) ** 8
    g.append(f"<g transform='rotate({cola:.1f} 160 -120)'><path d='M120 -160 L372 -128 L382 -96 L362 -86 L366 -66 L140 -78 Z' fill='{osc}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M190 -124 L350 -106 M190 -102 L346 -86' stroke='{INK}' stroke-width='5' stroke-linecap='round' opacity='0.6'/></g>")
    # cuerpo + cabeza
    g.append(f"<clipPath id='cz'><path d='{CUERPO}'/><circle cx='-105' cy='-288' r='92'/></clipPath>")
    g.append(f"<path d='{CUERPO}' fill='{pardo}' stroke='{INK}' stroke-width='{2 * LW}' stroke-linejoin='round'/><circle cx='-105' cy='-288' r='92' fill='{pardo}' stroke='{INK}' stroke-width='{2 * LW}'/>")
    g.append(f"<g clip-path='url(#cz)'><rect x='-260' y='-420' width='520' height='420' fill='{pardo}'/>"
             f"<path d='M-230 -262 C-160 -232 -120 -236 -84 -212 C-40 -180 60 -110 220 -108 L220 20 L-240 20 Z' fill='{crema}'/>")
    for x, y in MOTAS: g.append(f"<path d='M{x} {y - 13} Q{x + 13} {y + 9} {x} {y + 11} Q{x - 13} {y + 9} {x} {y - 13} Z' fill='#5a3d28'/>")
    g.append("</g>")
    # ala plegada
    if vuelo < 0.98:
        g.append(f"<g opacity='{1 - vuelo:.2f}'><path d='M-52 -226 C20 -262 120 -196 238 -112 C150 -76 40 -82 -20 -124 C-62 -156 -74 -200 -52 -226 Z' fill='{osc}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M-18 -192 Q50 -196 118 -148 M-14 -160 Q50 -152 112 -122' fill='none' stroke='#d9b88c' stroke-width='9' stroke-linecap='round'/></g>")
    if vuelo > 0.02:
        g.append(f"<g opacity='{min(1, vuelo * 1.6):.2f}' transform='translate(20,-190) rotate({ala:.1f}) scale({0.55 + 0.45 * vuelo:.2f})'><path d='{alad}' fill='{osc}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M20 -80 Q60 -160 118 -230 M50 -60 Q90 -120 132 -168' fill='none' stroke='#d9b88c' stroke-width='9' stroke-linecap='round'/></g>")
    # pico
    ab = max(20 * seg(t, 2.25, 2.45) * (1 - seg(t, 2.55, 2.65)), 24 * seg(t, 3.0, 3.1) * (1 - seg(t, 3.2, 3.3)), 13 * feliz * abs(math.sin(t * 6)) * (1 - seg(t, 8.0, 8.3)))
    con_baya = 2.58 < t < 3.18
    g.append(f"<g transform='rotate({-ab * 0.5:.1f} -186 -272)'><path d='M-182 -266 L-266 -262 L-192 -238 Z' fill='#d98a26' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    if con_baya:
        u = seg(t, 3.02, 3.18); g.append(baya(lerp(-262, -205, u), lerp(-268, -266, u), 20))
    g.append(f"<g transform='rotate({ab * 0.5:.1f} -186 -284)'><path d='M-184 -312 Q-240 -300 -270 -264 L-184 -262 Z' fill='#f7b53c' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/><circle cx='-208' cy='-286' r='4' fill='{INK}'/></g>")
    # ojo y colorete
    parp = 1.0
    for tp in (1.5, 3.7, 9.0):
        d = abs(t - tp)
        if d < 0.1: parp = min(parp, max(0.08, d / 0.1))
    g.append(f"<ellipse cx='-88' cy='-246' rx='24' ry='15' fill='#ff8f7a' opacity='{0.45 + 0.45 * max(apuro, feliz):.2f}'/>")
    if apuro > 0.5:
        g.append(f"<path d='M-150 -326 L-112 -300 L-150 -276' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>")
    elif feliz > 0.5 and t < 8.4:
        g.append(f"<path d='M-160 -292 Q-132 -334 -102 -292' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
    else:
        g.append(f"<g transform='translate(-130,-300) scale(1,{parp:.2f})'><circle r='38' fill='#fff' stroke='{INK}' stroke-width='8'/><circle cx='-7' cy='2' r='23' fill='{INK}'/><circle cx='-15' cy='-8' r='9' fill='#fff'/><circle cx='2' cy='11' r='4.5' fill='#fff'/></g>")
    # ventanita con la semilla viajando
    ven = seg(t, 3.3, 3.6) * (1 - seg(t, 6.05, 6.2))
    if ven > 0.02:
        pts = [(3.3, -150, -222), (4.3, -70, -130), (5.3, 40, -110), (6.1, 150, -100)]
        x, y = pts[-1][1:]
        for (a, x0, y0), (b, x1, y1) in zip(pts, pts[1:]):
            if t < b: k = clamp((t - a) / (b - a)); x, y = lerp(x0, x1, k), lerp(y0, y1, k); break
        g.append(f"<g transform='translate({x:.1f},{y + 5 * math.sin(t * 7):.1f}) scale({ven * (1 + 0.05 * math.sin(t * 9)):.3f})'><circle r='74' fill='url(#gs)'/>"
                 f"<circle r='45' fill='#ffe98f' stroke='{INK}' stroke-width='7'/><g transform='rotate({t * 90:.0f})'><path d='M-21 0 C-18 -20 14 -20 23 0 C14 19 -18 19 -21 0 Z' fill='#5fae3a' stroke='{INK}' stroke-width='6'/><circle cx='-6' cy='-5' r='4' fill='#d8f5a8'/></g></g>")
    g.append("</g>")
    # gotas de apuro
    if apuro > 0.1:
        for i, (a, b) in enumerate(((-205, -372), (-20, -402), (-120, -425))):
            u = (t * 1.6 + i * 0.37) % 1
            g.append(f"<path transform='translate({a + (a + 110) * 0.35 * u:.0f},{b - 34 * u:.0f})' d='M0 -16 Q13 5 0 11 Q-13 5 0 -16 Z' fill='#7fd4ff' stroke='{INK}' stroke-width='5' opacity='{apuro * (1 - u):.2f}'/>")
    g.append("</g>")
    return "".join(g)


def corazon(x, y, k, o, col="#ff4f6d"):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({k:.2f})' opacity='{o:.2f}'><path d='M0 34 C-52 0 -44 -40 -20 -38 C-6 -37 0 -24 0 -18 C0 -24 6 -37 20 -38 C44 -40 52 0 0 34 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            "<circle cx='-17' cy='-18' r='6' fill='#fff' opacity='0.85'/></g>")


def semilla(t):
    """La caca con la semilla: cae, se aplasta en la rama y queda pegada."""
    s = []
    if 6.15 < t < 6.5:
        u = (t - 6.15) / 0.35; y = lerp(1255, CY - 10, u * u)
        s.append(f"<path d='M{CX} {y - 100 * u:.0f} Q{CX + 5} {y - 50:.0f} {CX} {y:.0f}' stroke='#f6f3df' stroke-width='9' fill='none' stroke-linecap='round' opacity='0.8'/>"
                 f"<path d='M{CX} {y - 48:.0f} Q{CX + 34} {y - 4:.0f} {CX + 24} {y + 12:.0f} Q{CX} {y + 32:.0f} {CX - 24} {y + 12:.0f} Q{CX - 34} {y - 4:.0f} {CX} {y - 48:.0f} Z' fill='#fdfbe9' stroke='{INK}' stroke-width='7'/>"
                 f"<ellipse cx='{CX}' cy='{y + 4:.0f}' rx='12' ry='9' fill='#5fae3a' stroke='{INK}' stroke-width='5'/>")
    elif t >= 6.5:
        k = 1 + 0.5 * math.exp(-(t - 6.5) * 9) * math.cos((t - 6.5) * 26)
        s.append(f"<g transform='translate({CX},{CY}) scale({k:.2f},{2 - k:.2f})'><path d='M-84 6 Q-88 -20 -50 -20 Q-30 -40 0 -34 Q34 -42 54 -20 Q92 -20 84 8 Q80 24 66 22 L64 48 Q56 62 48 48 L46 24 L-34 24 L-36 66 Q-45 80 -54 66 L-56 22 Q-80 24 -84 6 Z' fill='#fdfbe9' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
                 f"<path d='M-20 -14 C-18 -32 14 -32 22 -14 C14 4 -18 4 -20 -14 Z' fill='#5fae3a' stroke='{INK}' stroke-width='6'/></g>")
        u = clamp((t - 6.5) / 0.55)
        if u < 1:
            for i in range(9):
                a = math.pi * (1.08 + 0.84 * i / 8); r0, r1 = 70 + 150 * ease(u), 100 + 190 * ease(u)
                s.append(f"<line x1='{CX + r0 * math.cos(a):.0f}' y1='{CY + r0 * math.sin(a):.0f}' x2='{CX + r1 * math.cos(a):.0f}' y2='{CY + r1 * math.sin(a):.0f}' stroke='#ffd23f' stroke-width='13' stroke-linecap='round' opacity='{1 - u:.2f}'/>")
    return "".join(s)


def frame(t):
    luz = seg(t, 6.4, 7.3)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'><defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#2d4a86', '#3d8fd0', luz)}'/><stop offset='0.45' stop-color='{mix('#6f8fc4', '#ffc979', luz)}'/><stop offset='0.72' stop-color='{mix('#c8d6ee', '#ffe9b0', luz)}'/></linearGradient>",
         "<radialGradient id='gs'><stop offset='0.4' stop-color='#fff3a0' stop-opacity='0.9'/><stop offset='1' stop-color='#ffe14a' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='sol'><stop offset='0' stop-color='#fff6cc' stop-opacity='0.95'/><stop offset='1' stop-color='#ffd76a' stop-opacity='0'/></radialGradient></defs>"]
    z = 1 + 0.05 * seg(t, 2.1, 3.0) * (1 - seg(t, 5.8, 6.5)) + 0.09 * seg(t, 6.45, 7.4) + 0.02 * seg(t, 7.4, 10)
    fx, fy = lerp(480, 640, seg(t, 5.6, 6.6)), lerp(1240, 1500, seg(t, 5.6, 6.6))
    s.append(f"<g transform='translate({fx:.1f},{fy:.1f}) scale({z:.4f}) translate({-fx:.1f},{-fy:.1f})'>")
    s.append("<rect x='-200' y='-200' width='1500' height='2400' fill='url(#sky)'/>")
    # sol que asoma
    sy = lerp(1560, 1330, seg(t, 6.4, 8.4))
    s.append(f"<circle cx='560' cy='{sy:.0f}' r='520' fill='url(#sol)' opacity='{luz:.2f}'/><circle cx='560' cy='{sy:.0f}' r='92' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}' opacity='{seg(t, 6.35, 6.6):.2f}'/>")
    for i, (cx, cy, sc) in enumerate(((60, 960, 0.9), (820, 900, 1.05))):
        s.append(f"<g transform='translate({cx + 15 * t:.0f},{cy}) scale({sc})' opacity='0.9'><path d='M-120 30 Q-130 -10 -82 -14 Q-60 -62 -8 -46 Q36 -78 68 -34 Q124 -36 120 30 Z' fill='{mix('#dfe8f8', '#fff4dc', luz)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # colinas nevadas
    s.append(f"<path d='M-200 1470 Q60 1370 330 1440 T800 1420 T1300 1450 L1300 2200 L-200 2200 Z' fill='{mix('#a9bfe3', '#f7d9b0', luz)}' stroke='{INK}' stroke-width='7'/>")
    for x, y, k in ARBOLES:
        v = mix("#3c6277", "#5c8a4c", luz)
        s.append(f"<g transform='translate({x},{y}) scale({k})'><rect x='-9' y='-16' width='18' height='40' fill='#6b4630' stroke='{INK}' stroke-width='6'/>" + "".join(
            f"<path d='M{-w} {yy} L0 {yy - 80} L{w} {yy} Q0 {yy + 16} {-w} {yy} Z' fill='{v}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/><path d='M{-w * 0.45:.0f} {yy - 42} L0 {yy - 76} L{w * 0.45:.0f} {yy - 42} Q0 {yy - 28} {-w * 0.45:.0f} {yy - 42} Z' fill='#f7fbff'/>"
            for yy, w in ((0, 62), (-46, 50), (-90, 36))) + "</g>")
    s.append(f"<path d='M-200 1560 Q200 1490 600 1545 T1300 1520 L1300 2200 L-200 2200 Z' fill='{mix('#cfdcf4', '#ffeccb', luz)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-200 1840 Q250 1770 640 1830 T1300 1800 L1300 2200 L-200 2200 Z' fill='{mix('#e6eefb', '#fff8e6', luz)}' stroke='{INK}' stroke-width='{LW}'/>")
    # ramas, muérdago grande
    s.append(ramas(luz))
    s.append(muerdago(BX, BY, 1.08 + 0.03 * math.exp(-max(0, t - 2.6) * 6) * math.sin(t * 40) * (t > 2.55), t, BOLA1))
    # baya que se va a comer, bien visible en el borde
    if t < 2.58:
        s.append(f"<path d='M{BX + 95} {BY - 80} L{BX + 132} {BY - 122}' stroke='{INK}' stroke-width='18' stroke-linecap='round'/><path d='M{BX + 95} {BY - 80} L{BX + 132} {BY - 122}' stroke='#a3b84c' stroke-width='8' stroke-linecap='round'/>" + baya(BX + 143, BY - 134, 23))
    # muérdago nuevo
    k = seg(t, 6.95, 7.25) * 0.28 + seg(t, 7.2, 7.95) * 0.66 + 0.10 * math.sin(math.pi * clamp((t - 7.6) / 0.5))
    if t > 6.6:
        g = seg(t, 6.6, 7.2)
        s.append(f"<circle cx='{CX}' cy='{CY - 20}' r='{270 + 10 * math.sin(t * 4):.0f}' fill='url(#gs)' opacity='{0.9 * g:.2f}'/>")
    s.append(semilla(t))
    s.append(muerdago(CX, CY - 12 - 30 * (1 - seg(t, 7.2, 7.95)), k * 0.95, t, BOLA2, fase=1.5))
    s.append(zorzal(t))
    # corazones del beso
    for i, (x, y, a) in enumerate(((320, 1105, 0.15), (130, 1100, 0.55), (225, 1060, 1.0))):
        if a < t < 2.5:
            s.append(corazon(x + 10 * math.sin(t * 4 + i), y - 28 * (t - a), 1.15 * rebote(t, a, 0.4), 1 - seg(t, 2.1, 2.5)))
    # chispas y corazones finales
    if t > 7.5:
        for i in range(8):
            a = i * 0.785 + 0.3; u = (t * 0.5 + i * 0.29) % 1; r = 190 + 60 * u; o = seg(t, 7.5, 7.9) * math.sin(math.pi * u); q = 15
            x, y = CX + r * math.cos(a), CY - 15 + r * 0.9 * math.sin(a)
            s.append(f"<path d='M{x:.0f} {y - q * 1.7:.0f} L{x + q * .4:.0f} {y - q * .4:.0f} L{x + q * 1.7:.0f} {y:.0f} L{x + q * .4:.0f} {y + q * .4:.0f} L{x:.0f} {y + q * 1.7:.0f} L{x - q * .4:.0f} {y + q * .4:.0f} L{x - q * 1.7:.0f} {y:.0f} L{x - q * .4:.0f} {y - q * .4:.0f} Z' fill='#fff' stroke='#ffb93c' stroke-width='3' opacity='{o:.2f}'/>")
    s.append("</g>")
    for x, y, r, v, f in NIEVE:
        yy = (y + v * t) % (H + 40) - 20
        s.append(f"<circle cx='{x + 24 * math.sin(t * 1.3 + f):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fff' opacity='{0.85 if yy > 1000 else 0.5}'/>")
    fl = seg(t, 6.42, 6.55) * (1 - seg(t, 6.55, 7.0))
    if fl > 0.01: s.append(f"<rect width='1080' height='1920' fill='#fff2b8' opacity='{0.35 * fl:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
