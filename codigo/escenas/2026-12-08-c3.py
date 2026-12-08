"""2026-12-08-c3 · Historia: los primeros Juegos Olímpicos registrados (Olimpia, 776 a. C.) tuvieron
una sola prueba, el estadio: una carrera a pie de unos 192 m (Britannica, Guinness World Records).

Un corredor griego (original, con túnica corta roja y cinta en el pelo) entra corriendo desde la
izquierda por la pista de arena de Olimpia; la cámara lo sigue (la pista, el público y el templo
pasan detrás). En la tensión aparece por la derecha la línea de meta de piedra; en la REVELACION la
cruza: estallido de luz dorada, cae una corona de olivo sobre su cabeza, levanta los brazos, el
público salta, llueven hojas de olivo y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 7.2    # cruza la meta: golpe musical
MUSICA = 2

V = 430.0           # velocidad de la pista (px/s)
RX = 430            # cadera del corredor (x) cuando ya ha entrado
RY = 1500           # cadera (y)
SC = 1.65           # escala del corredor

rng = np.random.default_rng(776)
CLOUDS = [(rng.uniform(0, 1400), rng.uniform(250, 820), rng.uniform(0.8, 1.4), rng.uniform(8, 18)) for _ in range(5)]
PEBBLES = [(rng.uniform(0, 1600), rng.uniform(1360, 1900), rng.uniform(5, 11)) for _ in range(34)]
FANS = [(i * 74 + rng.uniform(-10, 10), rng.uniform(0, 6.28),
         ["#e8473c", "#3d7fd9", "#f2b632", "#4bb36b", "#a45bd6", "#f07ab0", "#ffffff"][i % 7],
         ["#f1b98a", "#d99a6c", "#c4865a", "#f5c9a0"][i % 4]) for i in range(30)]
LEAVES = [(rng.uniform(-60, 1140), rng.uniform(-700, 0), rng.uniform(0.8, 1.3), rng.uniform(0, 6.28), rng.uniform(220, 380))
          for _ in range(26)]
BIRDS = [(rng.uniform(0, 1080), rng.uniform(560, 860), rng.uniform(0, 6.28)) for _ in range(3)]


def recorrido(t):
    """Distancia recorrida por la pista: constante hasta la meta, luego frena en 1 s."""
    if t <= REVELACION:
        return V * t
    tau = min(t - REVELACION, 1.0)
    return V * REVELACION + V * (tau - tau * tau / 2)


def miembro(x0, y0, a1, l1, a2, l2, col, w, extremo="pie"):
    """Brazo o pierna en dos tramos (ángulos en grados: 0 = hacia abajo, + = hacia delante)."""
    r1 = math.radians(a1); r2 = math.radians(a1 + a2)
    x1, y1 = x0 + l1 * math.sin(r1), y0 + l1 * math.cos(r1)
    x2, y2 = x1 + l2 * math.sin(r2), y1 + l2 * math.cos(r2)
    d = f"M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}"
    s = [f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{w + 2*LW*0.8:.1f}' stroke-linecap='round' stroke-linejoin='round'/>",
         f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{w:.1f}' stroke-linecap='round' stroke-linejoin='round'/>"]
    if extremo == "pie":
        # sandalia: pie hacia delante, perpendicular a la espinilla
        r3 = r2 - math.pi / 2 * 0.9
        fx, fy = x2 + 34 * math.sin(r3 + math.pi), y2 + 34 * math.cos(r3 + math.pi)
        s.append(f"<path d='M{x2:.1f} {y2:.1f} L{fx:.1f} {fy:.1f}' stroke='{INK}' stroke-width='{w + 2*LW*0.8:.1f}' stroke-linecap='round'/>")
        s.append(f"<path d='M{x2:.1f} {y2:.1f} L{fx:.1f} {fy:.1f}' stroke='#9a5b2e' stroke-width='{w:.1f}' stroke-linecap='round'/>")
    else:
        s.append(f"<circle cx='{x2:.1f}' cy='{y2:.1f}' r='{w*0.62:.1f}' fill='{col}' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def corredor(t):
    x = lerp(-40, RX, seg(t, 0, 1.6))
    fase = 2 * math.pi * 2.4 * recorrido(t) / V
    cel = seg(t, REVELACION, REVELACION + 0.5)          # celebración
    salto = cel * abs(math.sin((t - REVELACION) * 6.0)) * 26 if t > REVELACION else 0
    bob = (1 - cel) * 9 * abs(math.sin(fase)) - salto
    lean = lerp(12, 0, cel)
    piel, piel2 = "#f1b98a", "#d99668"
    g = [f"<g transform='translate({x:.1f},{RY + bob:.1f}) scale({SC})'>"]
    # sombra (no sube con el salto)
    g.append(f"<ellipse cx='10' cy='{196 - bob/SC:.1f}' rx='{110 - salto*0.8:.1f}' ry='14' fill='#000' opacity='0.18'/>")
    g.append(f"<g transform='rotate({lean:.1f})'>")
    p = fase
    # pierna y brazo de atrás (más oscuros)
    def pierna(ph, col):
        a1 = lerp(42 * math.sin(ph), 8 * math.sin(ph), cel)
        a2 = -lerp(18 + 62 * (0.5 - 0.5 * math.sin(ph + 1.1)), 12, cel)
        return miembro(0, 0, a1, 92, a2, 92, col, 24)
    def brazo(ph, col, lado):
        # corriendo: braceo; celebrando: el de delante hace el puño arriba, el de atrás se abre en V
        a1 = lerp(-48 * math.sin(ph), 90 if lado > 0 else 235, cel)
        a2 = lerp(80, 70 if lado > 0 else -5, cel)
        return miembro(14, -128, a1, 62, a2, 58, col, 20, "mano")
    g.append(pierna(p + math.pi, piel2))
    g.append(brazo(p + math.pi, piel2, -1))
    # túnica corta (quitón) roja con cinturón
    g.append(f"<path d='M-34 -150 Q8 -170 46 -146 L52 -40 Q60 10 58 36 L-44 40 Q-48 0 -40 -40 Z' fill='#e8473c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-18 -132 L4 36' stroke='#b52f27' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M-42 -42 Q8 -30 54 -44' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    g.append(f"<path d='M-42 -42 Q8 -30 54 -44' fill='none' stroke='#f2b632' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<path d='M-44 40 L-34 22 L-22 40 L-10 22 L2 40 L14 22 L26 40 L38 22 L58 36' fill='none' stroke='#fff0d6' stroke-width='5' stroke-linejoin='round'/>")
    # pierna de delante
    g.append(pierna(p, piel))
    # cuello y cabeza
    g.append(f"<rect x='8' y='-182' width='30' height='40' rx='10' fill='{piel}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<g transform='translate(34,-232)'>")
    # pelo rizado (detrás)
    for hx, hy, hr in [(-40, -14, 22), (-30, -40, 22), (-8, -54, 22), (18, -56, 20), (-46, 12, 18), (38, -46, 16)]:
        g.append(f"<circle cx='{hx}' cy='{hy}' r='{hr}' fill='#4a2a18' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='0' cy='0' r='54' fill='{piel}' stroke='{INK}' stroke-width='{LW}'/>")
    # nariz
    g.append(f"<path d='M50 -6 Q66 8 50 16' fill='{piel}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # flequillo
    for hx, hy, hr in [(-26, -38, 18), (-4, -46, 18), (18, -44, 16), (-42, -16, 15)]:
        g.append(f"<circle cx='{hx}' cy='{hy}' r='{hr}' fill='#5a321c'/>")
    # cinta azul en la frente
    g.append(f"<path d='M-52 -18 Q0 -40 46 -26' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    g.append(f"<path d='M-52 -18 Q0 -40 46 -26' fill='none' stroke='#3d7fd9' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<path d='M-52 -18 Q-72 -6 -80 {10 + 8*math.sin(t*9):.1f} M-52 -18 Q-74 -20 -86 {-10 + 8*math.sin(t*9+1):.1f}' fill='none' stroke='#3d7fd9' stroke-width='8' stroke-linecap='round'/>")
    # oreja
    g.append(f"<ellipse cx='-6' cy='6' rx='11' ry='15' fill='{piel2}' stroke='{INK}' stroke-width='5'/>")
    # ojo grande que parpadea
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    if cel > 0.6:
        g.append(f"<path d='M14 -2 Q28 -16 42 -2' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<g transform='translate(28,-4) scale(1,{blink})'><ellipse rx='15' ry='19' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='6' cy='2' r='9' fill='#2a1a14'/><circle cx='9' cy='-3' r='3.5' fill='#fff'/></g>")
    # ceja y boca
    g.append(f"<path d='M14 -30 Q28 -36 42 -28' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    if cel > 0.3:
        g.append(f"<path d='M22 22 Q38 46 52 22 Z' fill='#8a2a24' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M26 26 Q38 32 48 22' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='12' cy='18' r='9' fill='#f08a78' opacity='0.55'/>")
    # corona de olivo que cae en la revelación
    k = seg(t, REVELACION, REVELACION + 0.55)
    if t > REVELACION - 0.05:
        cy = lerp(-260, -40, k)
        g.append(f"<g transform='translate(-2,{cy:.1f})'>")
        g.append(f"<ellipse cx='0' cy='0' rx='60' ry='16' fill='none' stroke='{INK}' stroke-width='14'/>")
        g.append(f"<ellipse cx='0' cy='0' rx='60' ry='16' fill='none' stroke='#6f8f2e' stroke-width='6'/>")
        for i in range(12):
            a = 2 * math.pi * i / 12
            lx, ly = 60 * math.cos(a), 16 * math.sin(a)
            rot = math.degrees(a) + 60
            g.append(f"<ellipse cx='{lx:.1f}' cy='{ly:.1f}' rx='15' ry='7' transform='rotate({rot:.0f},{lx:.1f},{ly:.1f})' fill='#8fb33a' stroke='{INK}' stroke-width='4'/>")
        g.append("</g>")
    g.append("</g>")   # cabeza
    g.append(brazo(p, piel, 1))
    g.append("</g></g>")
    return "".join(g)


def columna(x, y, h, w=34):
    return (f"<rect x='{x - w/2:.1f}' y='{y - h:.1f}' width='{w}' height='{h}' fill='#f6ead0' stroke='{INK}' stroke-width='6'/>"
            f"<line x1='{x:.1f}' y1='{y - h + 8:.1f}' x2='{x:.1f}' y2='{y - 8:.1f}' stroke='#dcc9a2' stroke-width='5'/>"
            f"<rect x='{x - w/2 - 7:.1f}' y='{y - h - 12:.1f}' width='{w + 14}' height='14' fill='#f6ead0' stroke='{INK}' stroke-width='6'/>")


def templo(cx, base):
    """Templo griego de columnas (pequeño, al fondo)."""
    s = [f"<rect x='{cx - 190}' y='{base}' width='380' height='26' fill='#e9d9b6' stroke='{INK}' stroke-width='7'/>",
         f"<rect x='{cx - 175}' y='{base - 16}' width='350' height='18' fill='#f2e3c4' stroke='{INK}' stroke-width='6'/>"]
    for i in range(6):
        s.append(columna(cx - 140 + i * 56, base - 16, 120))
    s.append(f"<rect x='{cx - 180}' y='{base - 172}' width='360' height='26' fill='#f2e3c4' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M{cx - 192} {base - 172} L{cx} {base - 238} L{cx + 192} {base - 172} Z' fill='#e8473c' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M{cx - 150} {base - 180} L{cx} {base - 222} L{cx + 150} {base - 180} Z' fill='#f6ead0' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    return "".join(s)


def olivo(x, y, sc=1.0):
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sc})'>"
            f"<path d='M-8 0 Q-14 -50 0 -80 Q10 -50 8 0 Z' fill='#8a5a34' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-70 -90 Q-80 -150 -20 -160 Q10 -200 60 -160 Q100 -140 80 -95 Q60 -70 0 -80 Q-50 -66 -70 -90 Z' fill='#7fa34a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<circle cx='-30' cy='-120' r='6' fill='#4b6a28'/><circle cx='30' cy='-135' r='6' fill='#4b6a28'/><circle cx='50' cy='-105' r='6' fill='#4b6a28'/>"
            "</g>")


def cipres(x, y, sc=1.0):
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sc})'>"
            f"<path d='M0 -200 Q34 -110 26 -10 L-26 -10 Q-34 -110 0 -200 Z' fill='#3f7a46' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<rect x='-6' y='-12' width='12' height='16' fill='#6b4428' stroke='{INK}' stroke-width='4'/></g>")


def wrap(x, periodo, desde=-300):
    return (x - desde) % periodo + desde


def frame(t):
    d = recorrido(t)
    rev = seg(t, REVELACION, REVELACION + 0.6)
    gold = seg(t, REVELACION - 0.1, REVELACION + 0.4) * (1 - 0.35 * seg(t, REVELACION + 1.0, DUR))
    top = mix("#5fb8f0", "#ffb84d", rev * 0.55); low = mix("#cdeeff", "#fff0b8", rev * 0.7)
    s = ["<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='oro'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95*gold:.3f}'/>"
         f"<stop offset='0.35' stop-color='#ffd84a' stop-opacity='{0.75*gold:.3f}'/><stop offset='1' stop-color='#ffb020' stop-opacity='0'/></radialGradient>",
         f"<linearGradient id='arena' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#f0cf8a'/><stop offset='1' stop-color='#e2b46a'/></linearGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.22 * seg(t, REVELACION, REVELACION + 0.9)
    c = []
    # sol suave arriba a la derecha y nubes lentas
    c.append(f"<circle cx='880' cy='420' r='120' fill='#fff6c8' opacity='0.55'/>")
    c.append(f"<circle cx='880' cy='420' r='78' fill='#fff3b0' stroke='#ffd36b' stroke-width='8'/>")
    for cx, cy, sc, sp in CLOUDS:
        xx = wrap(cx - t * sp - d * 0.02, 1500)
        c.append(f"<g transform='translate({xx:.1f},{cy:.1f}) scale({sc:.2f})'>"
                 f"<path d='M0 50 Q-6 10 40 12 Q54 -26 100 -10 Q140 -34 170 4 Q214 6 206 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.95'/></g>")
    # pájaros lejanos
    for bx, by, ph in BIRDS:
        xx = wrap(bx + t * 50, 1300)
        f = 10 * math.sin(t * 9 + ph)
        c.append(f"<path d='M{xx - 22:.1f} {by + f:.1f} Q{xx - 10:.1f} {by - 8:.1f} {xx:.1f} {by:.1f} Q{xx + 10:.1f} {by - 8:.1f} {xx + 22:.1f} {by + f:.1f}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # colinas lejanas
    off = -d * 0.05
    c.append(f"<path d='M{-200 + off % 400:.1f} 1160 Q{100 + off % 400:.1f} 1000 {400 + off % 400:.1f} 1080 T{1000 + off % 400:.1f} 1060 T{1600 + off % 400:.1f} 1070 L1700 1400 L-300 1400 Z' fill='#8cc59a' stroke='{INK}' stroke-width='{LW}'/>")
    # templo y árboles (parallax lento)
    tx = wrap(780 - d * 0.12, 1600, -400)
    c.append(cipres(tx - 280, 1170, 0.8))
    c.append(templo(tx, 1160))
    c.append(cipres(tx + 260, 1170, 0.9))
    for ox in (100, 700, 1150):
        c.append(olivo(wrap(ox - d * 0.12, 1600, -400), 1185, 0.7))
    # talud de hierba con público (parallax medio)
    c.append(f"<path d='M0 1185 Q540 1160 1080 1185 L1080 1345 L0 1345 Z' fill='#6fbf5a' stroke='{INK}' stroke-width='{LW}'/>")
    for fx, ph, col, sk in FANS:
        xx = wrap(fx - d * 0.35, 30 * 74, -100)
        if xx > 1200:
            continue
        jump = 6 * abs(math.sin(t * 5 + ph)) + rev * 22 * abs(math.sin(t * 9 + ph))
        yy = 1268 - jump
        arm = lerp(0, 1, rev)
        c.append(f"<path d='M{xx - 26:.1f} {yy + 62:.1f} Q{xx - 26:.1f} {yy + 8:.1f} {xx:.1f} {yy + 8:.1f} Q{xx + 26:.1f} {yy + 8:.1f} {xx + 26:.1f} {yy + 62:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='6'/>")
        if arm > 0.05:
            ay = lerp(yy + 30, yy - 30, arm)
            c.append(f"<path d='M{xx - 20:.1f} {yy + 24:.1f} L{xx - 34:.1f} {ay:.1f} M{xx + 20:.1f} {yy + 24:.1f} L{xx + 34:.1f} {ay:.1f}' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>")
            c.append(f"<path d='M{xx - 20:.1f} {yy + 24:.1f} L{xx - 34:.1f} {ay:.1f} M{xx + 20:.1f} {yy + 24:.1f} L{xx + 34:.1f} {ay:.1f}' stroke='{sk}' stroke-width='7' stroke-linecap='round'/>")
        c.append(f"<circle cx='{xx:.1f}' cy='{yy - 8:.1f}' r='20' fill='{sk}' stroke='{INK}' stroke-width='6'/>")
        c.append(f"<path d='M{xx - 19:.1f} {yy - 12:.1f} Q{xx:.1f} {yy - 38:.1f} {xx + 19:.1f} {yy - 12:.1f} Z' fill='#3a2416'/>")
    # bordillo de piedra y pista de arena
    c.append(f"<rect x='-20' y='1335' width='1120' height='26' fill='#d8cbb0' stroke='{INK}' stroke-width='7'/>")
    for i in range(14):
        xx = wrap(i * 90 - d, 14 * 90, -90)
        c.append(f"<line x1='{xx:.1f}' y1='1338' x2='{xx:.1f}' y2='1358' stroke='{INK}' stroke-width='4'/>")
    c.append(f"<rect x='-20' y='1361' width='1120' height='600' fill='url(#arena)' stroke='{INK}' stroke-width='{LW}'/>")
    for px, py, pr in PEBBLES:
        xx = wrap(px - d, 1600, -200)
        c.append(f"<ellipse cx='{xx:.1f}' cy='{py:.1f}' rx='{pr*1.6:.1f}' ry='{pr:.1f}' fill='#c9995a' opacity='0.8'/>")
    # línea de meta de piedra con dos postes (llega por la derecha)
    fxm = RX + 70 + (V * REVELACION - d)
    if -200 < fxm < 1400:
        c.append(f"<path d='M{fxm - 14:.1f} 1361 L{fxm + 14:.1f} 1361 L{fxm + 40:.1f} 1920 L{fxm + 4:.1f} 1920 Z' fill='#fbf6ea' stroke='{INK}' stroke-width='6'/>")
        for py, ph in ((1300, 0), (1860, 1)):
            px = fxm + (8 if py == 1300 else 30)
            hgt = 150 if py == 1300 else 200
            c.append(f"<rect x='{px - 16:.1f}' y='{py - hgt:.1f}' width='32' height='{hgt}' rx='6' fill='#f6ead0' stroke='{INK}' stroke-width='7'/>")
            c.append(f"<rect x='{px - 24:.1f}' y='{py - hgt - 14:.1f}' width='48' height='16' rx='4' fill='#e8473c' stroke='{INK}' stroke-width='6'/>")
    # destello dorado detrás del corredor
    hx, hy = RX + 60, 1180
    if gold > 0.01:
        c.append(f"<circle cx='{hx}' cy='{hy}' r='{lerp(120, 620, gold):.0f}' fill='url(#oro)'/>")
        rays = []
        for i in range(14):
            a = 2 * math.pi * i / 14 + t * 0.6
            r1, r2 = 150, lerp(200, 700, gold)
            a1, a2 = a - 0.07, a + 0.07
            rays.append(f"M{hx + r1*math.cos(a):.1f} {hy + r1*math.sin(a):.1f} L{hx + r2*math.cos(a1):.1f} {hy + r2*math.sin(a1):.1f} L{hx + r2*math.cos(a2):.1f} {hy + r2*math.sin(a2):.1f} Z")
        c.append(f"<path d='{' '.join(rays)}' fill='#fff2a0' opacity='{0.55*gold:.2f}'/>")
    # polvo de los pies
    for i in range(6):
        age = (t * 2.4 + i / 6) % 1.0
        if t < REVELACION + 0.6:
            px = lerp(-40, RX, seg(t, 0, 1.6)) - 40 - age * 160
            c.append(f"<circle cx='{px:.1f}' cy='{1755 - age*40:.1f}' r='{10 + age*26:.1f}' fill='#f6e2b4' stroke='{INK}' stroke-width='4' opacity='{0.8*(1-age):.2f}'/>")
    c.append(corredor(t))
    # lluvia de hojas de olivo
    if t > REVELACION:
        for lx, ly, sc, ph, sp in LEAVES:
            yy = ly + (t - REVELACION) * sp + 900
            xx = lx + 30 * math.sin(t * 3 + ph)
            if 900 < yy < 1960:
                rot = math.degrees(t * 4 + ph)
                c.append(f"<ellipse cx='{xx:.1f}' cy='{yy:.1f}' rx='{16*sc:.1f}' ry='{7*sc:.1f}' transform='rotate({rot:.0f},{xx:.1f},{yy:.1f})' fill='#9cc24a' stroke='{INK}' stroke-width='4'/>")
    return ("<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>"
            + "".join(s) + zoom(RX + 60, 1380, z, "".join(c)) + "</svg>")
