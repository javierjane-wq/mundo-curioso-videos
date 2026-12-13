"""2026-12-13-c3 · Tierra y naturaleza: el géiser Old Faithful (Yellowstone) lanza agua hirviendo
hasta 55 m de altura, más o menos cada hora y media (NPS).

Un bisonte original llega andando a un cono de géiser que humea. Debajo del suelo (corte) el calor
del volcán calienta el agua de la cámara y el agua sube por el conducto; el suelo tiembla, salen
chorritos... y en la REVELACION el géiser estalla en una columna gigante de agua y vapor, con
destello, gotas, arcoíris en la espuma, zoom de cámara y el bisonte dando un bote.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 6.4
MUSICA = 5

VX, VY = 650, 1215          # boca del géiser
SUELO = 1318               # línea del corte (superficie)
CAM_X, CAM_Y = 610, 1560   # cámara subterránea

rng = np.random.default_rng(31)
TREES = [(x, rng.uniform(0.8, 1.25)) for x in np.arange(-20, W + 60, 62)]
DROPS = [(rng.uniform(-1, 1), rng.uniform(0.6, 1.0), rng.uniform(0, 1.6), rng.uniform(6, 13)) for _ in range(46)]
BUBBLES = [(rng.uniform(-150, 150), rng.uniform(0, 1), rng.uniform(5, 13), rng.uniform(0.6, 1.4)) for _ in range(26)]
PUFFS = [(rng.uniform(0, 1), rng.uniform(-30, 30), rng.uniform(26, 48)) for _ in range(9)]
STEAM = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(60, 120)) for _ in range(14)]

# conducto del géiser, de la cámara (abajo) a la boca (arriba)
PIPE = [(CAM_X + 10, CAM_Y - 60), (CAM_X + 40, 1480), (CAM_X - 5, 1420), (VX + 20, 1360), (VX, VY + 10)]
def _plen(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
PLEN = _plen(PIPE)
PPATH = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in PIPE)

def punto_pipe(k):
    """Punto del conducto a una fracción k (0 = cámara, 1 = boca)."""
    d = k * PLEN
    for a, b in zip(PIPE, PIPE[1:]):
        l = math.dist(a, b)
        if d <= l:
            f = d / l; return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        d -= l
    return PIPE[-1]


def bisonte(t):
    """Bisonte original de dibujos: joroba lanuda, cuernos cortos, barba, cola que se balancea."""
    walk = clamp(t / 2.3)
    x = lerp(-40, 200, ease(walk))
    andando = t < 2.3
    bob = 5 * abs(math.sin(t * 9)) if andando else 2 * math.sin(t * 2.4)
    salto = 0.0
    if t > REVELACION:
        salto = 70 * math.sin(math.pi * clamp((t - REVELACION) / 0.6))
    y = 1300 - bob - salto
    mira = seg(t, 4.2, 4.9)               # gira la mirada hacia el géiser (y arriba en la revelación)
    arriba = seg(t, REVELACION, REVELACION + 0.4)
    blink = 0.12 if ((t + 0.7) % 2.6) < 0.13 and not (REVELACION < t < REVELACION + 1.5) else 1.0
    ojo = 1 + 0.35 * arriba
    cola = 22 * math.sin(t * 5)
    pierna = 14 * math.sin(t * 9) if andando else 0
    cabeza = 4 * math.sin(t * 2) - 10 * arriba
    s = 0.78
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s})'>"]
    g.append(f"<ellipse cx='10' cy='{6 + bob + salto:.0f}' rx='{170 - salto * 0.6:.0f}' ry='20' fill='#000' opacity='0.2'/>")
    # cola
    g.append(f"<g transform='translate(-150,-130) rotate({cola:.1f})'>"
             f"<path d='M0 0 Q-22 40 -12 85' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M0 0 Q-22 40 -12 85' fill='none' stroke='#6b4228' stroke-width='7' stroke-linecap='round'/>"
             f"<ellipse cx='-12' cy='95' rx='14' ry='22' fill='#3a2216' stroke='{INK}' stroke-width='6'/></g>")
    # patas traseras/delanteras (las de atrás algo más oscuras)
    for lx, ph, col in ((-120, 0, "#4a2c1b"), (-70, math.pi, "#5c3822"), (40, math.pi, "#3a2216"), (95, 0, "#4a2c1b")):
        rot = pierna * math.sin(ph + 1.57) if andando else 0
        g.append(f"<g transform='translate({lx},-70) rotate({rot:.1f})'>"
                 f"<rect x='-18' y='0' width='36' height='72' rx='14' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<rect x='-20' y='56' width='40' height='18' rx='6' fill='#2a1a14'/></g>")
    # cuerpo trasero
    g.append(f"<ellipse cx='-60' cy='-120' rx='115' ry='78' fill='#9a6640' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-150 -150 Q-110 -175 -70 -160' fill='none' stroke='#7a4c2e' stroke-width='8' stroke-linecap='round'/>")
    # joroba lanuda
    g.append(f"<path d='M-20 -60 Q-40 -200 40 -232 Q120 -250 150 -170 Q165 -110 130 -60 Z' fill='#5e3a22' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for cx, cy in ((20, -190), (70, -215), (110, -180), (40, -140), (90, -130)):
        g.append(f"<path d='M{cx - 16} {cy} q8 -14 16 0 q8 -14 16 0' fill='none' stroke='#3f2615' stroke-width='6' stroke-linecap='round'/>")
    # cabeza
    g.append(f"<g transform='translate(150,-110) rotate({cabeza:.1f})'>")
    g.append(f"<path d='M-30 -10 Q-60 30 -10 50 Q30 60 30 30' fill='#3a2216' stroke='{INK}' stroke-width='7'/>")  # barba
    # cuernos
    g.append(f"<path d='M-30 -42 Q-62 -52 -56 -88' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M-30 -42 Q-62 -52 -56 -88' fill='none' stroke='#efe3c8' stroke-width='11' stroke-linecap='round'/>")
    g.append(f"<path d='M28 -44 Q60 -54 56 -90' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M28 -44 Q60 -54 56 -90' fill='none' stroke='#efe3c8' stroke-width='11' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='0' cy='-5' rx='58' ry='62' fill='#4a2c1b' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-40 -50 q10 -22 22 -4 q10 -22 22 -4 q10 -22 22 -4' fill='#5e3a22' stroke='{INK}' stroke-width='6'/>")  # flequillo
    g.append(f"<ellipse cx='-58' cy='-12' rx='22' ry='12' fill='#5e3a22' stroke='{INK}' stroke-width='6' transform='rotate({-20 + 10 * math.sin(t * 3):.1f} -58 -12)'/>")  # oreja
    g.append(f"<ellipse cx='18' cy='34' rx='36' ry='26' fill='#6e4a34' stroke='{INK}' stroke-width='7'/>")  # hocico
    g.append(f"<ellipse cx='8' cy='34' rx='6' ry='8' fill='{INK}'/><ellipse cx='32' cy='34' rx='6' ry='8' fill='{INK}'/>")
    lx = lerp(0, 5, mira); ly = lerp(0, 0, mira) - 6 * arriba
    for ex in (-18, 26):
        g.append(f"<g transform='translate({ex},-12) scale({ojo:.3f},{ojo * blink:.3f})'>"
                 f"<ellipse rx='15' ry='17' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{lx:.1f}' cy='{ly + 2:.1f}' r='8' fill='{INK}'/><circle cx='{lx - 3:.1f}' cy='{ly - 2:.1f}' r='3' fill='#fff'/></g>")
    g.append("</g></g>")
    return "".join(g)


def columna(t):
    """Columna del géiser: crece de golpe en la REVELACION y se queda bramando."""
    k = seg(t, REVELACION, REVELACION + 0.45)
    if k <= 0:
        return ""
    top = lerp(VY, 985, k) + 10 * math.sin(t * 13)
    h = VY - top
    g = []
    # vapor de fondo (sin contorno, translúcido)
    for sx, sp, r in STEAM:
        f = ((t - REVELACION) * 0.25 + sp) % 1
        yy = lerp(VY - 60, top + 40, f)
        xx = VX + sx * 60 + 120 * f * sx
        g.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{r * (0.6 + f) * k:.0f}' fill='#ffffff' opacity='{0.3 * (1 - f * 0.6):.2f}'/>")
    # columna con bordes ondulados
    pts_l, pts_r = [], []
    n = 14
    for i in range(n + 1):
        f = i / n
        y = VY - h * f
        wdt = lerp(36, 118, f ** 1.3)
        wob = 9 * math.sin(t * 16 + f * 9)
        pts_l.append((VX - wdt + wob, y)); pts_r.append((VX + wdt + wob * 0.7, y))
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts_l) + " L" + " L".join(f"{x:.0f} {y:.0f}" for x, y in reversed(pts_r)) + " Z"
    g.append(f"<path d='{d}' fill='url(#agua)' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>")
    # vetas de agua dentro
    for j, off in enumerate((-30, 0, 28)):
        sh = (t * 900 + j * 120) % 260
        g.append(f"<line x1='{VX + off:.0f}' y1='{VY - sh:.0f}' x2='{VX + off * 1.4:.0f}' y2='{max(top + 40, VY - sh - 140):.0f}' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='0.8'/>")
    # copa espumosa arriba
    for i, (dx, dy, r) in enumerate(((-90, 20, 60), (-40, -15, 70), (30, -25, 75), (95, 10, 62), (0, 30, 70))):
        rr = r * k * (1 + 0.07 * math.sin(t * 7 + i))
        g.append(f"<circle cx='{VX + dx:.0f}' cy='{top + dy:.0f}' r='{rr:.0f}' fill='#f4fbff' stroke='{INK}' stroke-width='7'/>")
    for i, (dx, dy, r) in enumerate(((-55, 5, 34), (40, -5, 36))):
        g.append(f"<circle cx='{VX + dx:.0f}' cy='{top + dy:.0f}' r='{r * k:.0f}' fill='#ffffff'/>")
    # gotas que salen y caen a los lados
    for sx, sp, ph, r in DROPS:
        f = ((t - REVELACION) * 0.9 + ph) % 1.6 / 1.6
        if t - REVELACION < ph * 0.3:
            continue
        x0 = VX + sx * 80
        y0 = top + 60
        xx = x0 + sx * 330 * f
        yy = y0 + (-160 * f + 620 * f * f) * sp
        if yy > SUELO - 20:
            continue
        g.append(f"<ellipse cx='{xx:.0f}' cy='{yy:.0f}' rx='{r * 0.75:.1f}' ry='{r:.1f}' fill='#bfe9ff' stroke='{INK}' stroke-width='3'/>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.4)
    calor = seg(t, 1.8, 4.6)                         # el volcán calienta el agua
    tension = seg(t, 4.3, REVELACION)
    temblor = (5 * math.sin(t * 57) * tension) * (1 - seg(t, REVELACION + 0.8, REVELACION + 1.8))
    flash = max(0.0, 1 - (t - REVELACION) / 0.5) if t >= REVELACION else 0.0

    top = mix("#4fa8ec", "#3d9be8", rev); low = mix("#bfe8ff", "#e4f6ff", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<linearGradient id='agua' x1='0' y1='1' x2='0' y2='0'><stop offset='0' stop-color='#2f9be8'/><stop offset='0.55' stop-color='#6cc8ff'/><stop offset='1' stop-color='#bfe9ff'/></linearGradient>"
            "<linearGradient id='roca' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#8a6a55'/><stop offset='1' stop-color='#4e3a35'/></linearGradient>"
            f"<radialGradient id='magma' cx='0.5' cy='1' r='0.9'><stop offset='0' stop-color='#ffe066' stop-opacity='{0.75 + 0.25 * calor:.2f}'/><stop offset='0.35' stop-color='#ff6b2c' stop-opacity='{0.6 + 0.3 * calor:.2f}'/><stop offset='1' stop-color='#ff3b1f' stop-opacity='0'/></radialGradient>"
            "<clipPath id='sub'><rect x='-200' y='1318' width='1500' height='900'/></clipPath><radialGradient id='sol'><stop offset='0' stop-color='#fff8d6'/><stop offset='1' stop-color='#fff8d6' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.09 * seg(t, REVELACION, REVELACION + 1.6) + 0.03 * (1 - seg(t, 0, 2.5))
    s.append(f"<g transform='translate({CAM_X:.1f},1150) scale({z:.4f}) translate({-CAM_X:.1f},-1150)'>")
    s.append(f"<g transform='translate({temblor:.1f},0)'>")
    # sol y nubes tranquilas
    s.append(f"<circle cx='900' cy='720' r='{170 + 40 * rev:.0f}' fill='url(#sol)' opacity='0.8'/>")
    s.append(f"<circle cx='900' cy='720' r='62' fill='#fff2a8' stroke='#ffcf4a' stroke-width='8'/>")
    for i, (cx, cy, sc) in enumerate(((150, 820, 1.2), (780, 940, 0.9), (420, 660, 0.8))):
        dx = (t * 16 * (1 + 0.3 * i)) % 1500 - 250
        s.append(f"<g transform='translate({(cx + dx) % 1500 - 250:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 -2 Q220 -12 235 40 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # montañas lejanas
    s.append(f"<path d='M-20 1120 L140 960 L260 1060 L420 900 L560 1040 L700 930 L860 1070 L980 980 L1100 1080 L1100 1200 L-20 1200 Z' fill='#9db3d6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M375 945 L420 900 L465 945 L440 940 L420 958 L400 940 Z' fill='#ffffff'/><path d='M660 965 L700 930 L740 965 L720 960 L700 975 Z' fill='#ffffff'/>")
    # bosque de pinos
    for x, sc in TREES:
        h = 120 * sc
        s.append(f"<path d='M{x:.0f} {1150 - h:.0f} L{x + 40 * sc:.0f} 1180 L{x - 40 * sc:.0f} 1180 Z' fill='#2f7a4f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # pradera
    s.append(f"<path d='M-20 1170 Q300 1150 540 1165 T1100 1160 L1100 {SUELO} L-20 {SUELO} Z' fill='#a9c85a' stroke='{INK}' stroke-width='{LW}'/>")
    # tapetes de colores (bacterias) alrededor del cono
    s.append(f"<ellipse cx='{VX}' cy='1292' rx='330' ry='34' fill='#f08a2c' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<ellipse cx='{VX}' cy='1290' rx='270' ry='26' fill='#f6c945'/>")
    # cono de geiserita
    s.append(f"<path d='M{VX - 230} 1300 Q{VX - 140} 1285 {VX - 80} {VY + 6} L{VX + 80} {VY + 6} Q{VX + 140} 1285 {VX + 230} 1300 Z' fill='#e9e3d3' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for yy, ww in ((1290, 170), (1262, 120), (1238, 95)):
        s.append(f"<path d='M{VX - ww} {yy} Q{VX} {yy - 12} {VX + ww} {yy}' fill='none' stroke='#c9bfa8' stroke-width='6' stroke-linecap='round'/>")
    s.append(f"<ellipse cx='{VX}' cy='{VY + 6}' rx='60' ry='15' fill='#3b6f8f' stroke='{INK}' stroke-width='7'/>")
    # vapor que sale antes de la erupción
    for ph, dx, r in PUFFS:
        f = (t * (0.45 + 0.5 * tension) + ph) % 1
        a = (0.75 * (1 - f)) * (1 - rev * 0.6)
        s.append(f"<circle cx='{VX + dx + 40 * f * math.sin(ph * 9):.0f}' cy='{VY - 10 - 230 * f:.0f}' r='{r * (0.6 + f):.0f}' fill='#ffffff' opacity='{a:.2f}'/>")
    # chorritos de aviso
    for at, hh in ((4.6, 70), (5.2, 110), (5.8, 160)):
        k = clamp((t - at) / 0.45)
        if 0 < k < 1:
            hy = hh * math.sin(math.pi * k)
            s.append(f"<path d='M{VX - 18} {VY + 4} Q{VX} {VY - hy * 1.4:.0f} {VX + 18} {VY + 4} Z' fill='#cfefff' stroke='{INK}' stroke-width='6'/>")
            for sgn in (-1, 1):
                s.append(f"<circle cx='{VX + sgn * 40 * k:.0f}' cy='{VY - hy * 0.8 + 60 * k * k:.0f}' r='8' fill='#cfefff' stroke='{INK}' stroke-width='3'/>")
    # bisonte (en la pradera, delante del cono)
    s.append(bisonte(t))
    # arcoíris en la espuma
    arc = seg(t, REVELACION + 0.7, REVELACION + 1.5)
    if arc > 0:
        for i, c in enumerate(("#ff5a5f", "#ffb347", "#ffe066", "#6fdc8c", "#5ec8ff", "#8a7dff")):
            r = 190 - i * 13
            s.append(f"<path d='M{VX + 250 - r} 1200 A{r} {r} 0 0 1 {VX + 250 + r} 1200' fill='none' stroke='{c}' stroke-width='13' opacity='{0.55 * arc:.2f}'/>")
    # columna del géiser
    s.append(columna(t))
    # ---- corte del subsuelo ----
    s.append("<g clip-path='url(#sub)'>")
    s.append(f"<rect x='-20' y='{SUELO}' width='1120' height='{H - SUELO + 40}' fill='url(#roca)' stroke='{INK}' stroke-width='{LW}'/>")
    for yy, col in ((1420, "#7a5a48"), (1530, "#6c4e42"), (1680, "#5c443d")):
        s.append(f"<path d='M-20 {yy} Q200 {yy - 30} 420 {yy} T860 {yy - 10} T1100 {yy}' fill='none' stroke='{col}' stroke-width='14'/>")
    for px, py, pr in ((120, 1400, 26), (930, 1470, 34), (260, 1600, 22), (880, 1650, 28), (180, 1740, 30), (1000, 1760, 22)):
        s.append(f"<ellipse cx='{px}' cy='{py}' rx='{pr}' ry='{pr * 0.7:.0f}' fill='#9a7a64' stroke='{INK}' stroke-width='5'/>")
    # magma abajo
    glow = 0.6 + 0.4 * calor + 0.1 * math.sin(t * 6)
    s.append(f"<rect x='-20' y='1700' width='1120' height='240' fill='url(#magma)' opacity='{clamp(glow):.2f}'/>")
    mg = " ".join(f"Q{x + 45:.0f} {1838 + 18 * math.sin(t * 3 + x / 70):.0f} {x + 90:.0f} {1850:.0f}" for x in range(-20, 1100, 90))
    s.append(f"<path d='M-20 1850 {mg} L1100 1940 L-20 1940 Z' fill='{mix('#e0502a', '#ff6b2c', calor)}' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(6):
        bx = (i * 190 + 60) % 1080; ph = (t * 0.8 + i * 0.37) % 1
        s.append(f"<circle cx='{bx}' cy='{1885 - 10 * math.sin(ph * math.pi):.0f}' r='{10 + 8 * math.sin(ph * math.pi):.0f}' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    # ondas de calor subiendo hacia la cámara
    for i, hx in enumerate((CAM_X - 150, CAM_X, CAM_X + 150)):
        f = (t * 0.7 + i * 0.33) % 1
        a = (0.3 + 0.6 * calor) * math.sin(math.pi * f)
        yy = lerp(1820, 1680, f)
        s.append(f"<path d='M{hx - 20} {yy:.0f} q10 -16 20 0 q10 16 20 0' fill='none' stroke='#ffb347' stroke-width='7' stroke-linecap='round' opacity='{a:.2f}'/>")
    # conducto
    s.append(f"<path d='{PPATH}' fill='none' stroke='{INK}' stroke-width='58' stroke-linejoin='round' stroke-linecap='round'/>")
    s.append(f"<path d='{PPATH}' fill='none' stroke='#3a2c2a' stroke-width='40' stroke-linejoin='round' stroke-linecap='round'/>")
    # cámara de agua
    agua = mix("#3f8fd8", "#7fc8ff", calor)
    s.append(f"<path d='M{CAM_X - 200} {CAM_Y} Q{CAM_X - 210} {CAM_Y - 85} {CAM_X - 60} {CAM_Y - 90} Q{CAM_X + 80} {CAM_Y - 110} {CAM_X + 190} {CAM_Y - 60} Q{CAM_X + 240} {CAM_Y + 30} {CAM_X + 120} {CAM_Y + 80} Q{CAM_X - 60} {CAM_Y + 110} {CAM_X - 170} {CAM_Y + 60} Z' fill='{agua}' stroke='{INK}' stroke-width='{LW}'/>")
    # agua subiendo por el conducto
    nivel = 0.25 + 0.75 * seg(t, 1.8, 5.4)
    if t >= REVELACION:
        nivel = 1.0
    s.append(f"<path d='{PPATH}' fill='none' stroke='{agua}' stroke-width='38' stroke-linejoin='round' stroke-linecap='round' stroke-dasharray='{PLEN * nivel:.0f} 4000'/>")
    # burbujas en la cámara y el conducto
    for bx, ph, r, sp in BUBBLES:
        f = (t * sp * (0.5 + 1.5 * calor) + ph) % 1
        if f * 1.4 < 1:
            yy = CAM_Y + 60 - 150 * f * 1.4
            s.append(f"<circle cx='{CAM_X + bx * (1 - f * 0.4):.0f}' cy='{yy:.0f}' r='{r * (0.5 + 0.8 * calor):.1f}' fill='#e8f7ff' stroke='{INK}' stroke-width='3' opacity='{0.4 + 0.6 * calor:.2f}'/>")
    for i in range(7):
        f = (t * (0.35 + 0.9 * calor + 1.5 * rev) + i / 7) % 1
        if f < nivel and calor > 0.05:
            px, py = punto_pipe(f)
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{6 + 5 * calor:.0f}' fill='#ffffff' stroke='{INK}' stroke-width='3'/>")
    s.append("</g>")
    # borde del corte (línea del suelo) por encima de todo lo subterráneo
    s.append(f"<line x1='-20' y1='{SUELO}' x2='1100' y2='{SUELO}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append("</g></g>")
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.55 * flash:.2f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
