"""Las primeras montañas rusas eran toboganes de hielo en Rusia (siglos XVII-XVIII): rampas de madera
cubiertas de hielo, algunas de hasta unos 21 m (70 pies), por las que se bajaba en trineo; de ahí el
nombre «montaña rusa». Fuentes: HowStuffWorks «How Roller Coasters Work»; Wikipedia «History of the
roller coaster».

Composición: paisaje nevado de invierno con cielo tranquilo arriba (logo y textos); torre de madera
con rampa de hielo, niño en trineo y pista de nieve en la mitad de abajo. En la revelación la rampa
se convierte en una montaña rusa moderna con rizo, luces y fuegos artificiales.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.8    # la rampa de hielo se convierte en montaña rusa: golpe musical
MUSICA = 5

rng = np.random.default_rng(41)
SNOW = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 8), rng.uniform(40, 110), rng.uniform(0, 6.28)) for _ in range(80)]
STARS = [(rng.uniform(0, W), rng.uniform(120, 980), rng.uniform(2, 4.5), rng.uniform(0, 6.28)) for _ in range(40)]
CONF = [(rng.uniform(0, W), rng.uniform(1000, 1900), rng.uniform(0, 6.28), rng.choice(["#ff4d6d", "#ffd23f", "#4cc9f0", "#7bd389", "#c77dff"])) for _ in range(46)]
BULBS = ["#ff4d6d", "#ffd23f", "#4cc9f0", "#7bd389", "#ff9f1c"]

# recorrido del trineo: plataforma -> rampa (~53°) -> pista
A, B, C, D = (40, 1080), (262, 1080), (600, 1530), (1120, 1530)
PTS = [A, B, C, D]
LENS = [math.dist(PTS[i], PTS[i + 1]) for i in range(3)]
LC = LENS[0] + LENS[1]      # distancia hasta el pie de la rampa
LOOP_X, LOOP_Y, LOOP_R = 862, 1398, 126


def punto(d):
    for i in range(3):
        if d <= LENS[i] or i == 2:
            k = d / LENS[i]
            return (lerp(PTS[i][0], PTS[i + 1][0], k), lerp(PTS[i][1], PTS[i + 1][1], k))
        d -= LENS[i]


def angulo(d):
    x1, y1 = punto(max(0, d - 45)); x2, y2 = punto(d + 45)
    return math.degrees(math.atan2(y2 - y1, x2 - x1))


def distancia(t):
    if t < 1.9: return lerp(85, 200, seg(t, 0, 1.9))
    if t < 4.0: return 200 + (LC - 200) * ((t - 1.9) / 2.1) ** 2
    k = clamp((t - 4.0) / 1.6)
    return LC + 150 * (1 - (1 - k) ** 2)


def nino(t, rev):
    """Niño original con gorro de piel y orejeras, abrigo rojo y bufanda, sobre trineo (luego vagón)."""
    d = distancia(t); x, y = punto(d); a = angulo(d)
    moving = 1.9 < t < 5.6
    bob = 3 * math.sin(t * 30) if moving else 2 * math.sin(t * 4)
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    if 4.6 < t < 5.6: blink = 0.12 if (t % 0.9) < 0.1 else 1.0
    arms = seg(t, 6.9, 7.4)       # brazos arriba en la revelación
    look = -10 * seg(t, 5.6, 6.0) * (1 - seg(t, 6.5, 6.8))   # mira atrás un momento
    scarf = 12 * math.sin(t * (14 if moving else 4))
    g = [f"<g transform='translate({x:.1f},{y + bob:.1f}) rotate({a:.1f})'>"]
    # sombra
    g.append("<ellipse cx='0' cy='4' rx='95' ry='10' fill='#5a7aa0' opacity='0.25'/>")
    # trineo de madera
    so = 1 - rev
    if so > 0.01:
        g.append(f"<g opacity='{so:.2f}'>"
                 f"<path d='M-88 -6 L70 -6 Q100 -6 104 -34' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                 f"<path d='M-88 -6 L70 -6 Q100 -6 104 -34' fill='none' stroke='#c9a46a' stroke-width='6' stroke-linecap='round'/>"
                 f"<line x1='-60' y1='-6' x2='-60' y2='-26' stroke='{INK}' stroke-width='9'/>"
                 f"<line x1='40' y1='-6' x2='40' y2='-26' stroke='{INK}' stroke-width='9'/>"
                 f"<rect x='-92' y='-44' width='170' height='22' rx='8' fill='#b5651d' stroke='{INK}' stroke-width='7'/>"
                 f"<line x1='-50' y1='-42' x2='-50' y2='-24' stroke='#8a4a14' stroke-width='4'/>"
                 f"<line x1='0' y1='-42' x2='0' y2='-24' stroke='#8a4a14' stroke-width='4'/>"
                 f"<line x1='45' y1='-42' x2='45' y2='-24' stroke='#8a4a14' stroke-width='4'/></g>")
    # vagón moderno
    if rev > 0.01:
        g.append(f"<g opacity='{rev:.2f}'>"
                 f"<circle cx='-55' cy='-12' r='16' fill='#3b3f46' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='50' cy='-12' r='16' fill='#3b3f46' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M-96 -60 L84 -60 Q112 -60 108 -30 L104 -22 L-96 -22 Z' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<rect x='-80' y='-48' width='150' height='10' rx='5' fill='#ff7a45'/></g>")
    # niño (algo más erguido que el trineo)
    g.append(f"<g transform='translate(-15,-44) rotate({-0.45 * a:.1f})'>")
    # bufanda al viento
    g.append(f"<path d='M-10 -78 Q-60 {-84 + scarf:.0f} -96 {-66 + scarf * 1.4:.0f} L-90 {-50 + scarf * 1.4:.0f} Q-55 {-66 + scarf:.0f} -6 -62 Z' "
             f"fill='#3aa0ff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # piernas y botas
    g.append(f"<path d='M-20 -14 L50 -14' stroke='{INK}' stroke-width='34' stroke-linecap='round'/>"
             f"<path d='M-20 -14 L50 -14' stroke='#2e4a7d' stroke-width='22' stroke-linecap='round'/>"
             f"<ellipse cx='66' cy='-16' rx='20' ry='15' fill='#5a3220' stroke='{INK}' stroke-width='6'/>")
    # cuerpo (abrigo)
    g.append(f"<path d='M-42 -6 Q-50 -70 -18 -92 L22 -92 Q46 -70 40 -6 Z' fill='#e63946' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<line x1='0' y1='-88' x2='0' y2='-10' stroke='#b81f2c' stroke-width='5'/>"
             f"<circle cx='8' cy='-64' r='5' fill='#ffd23f'/><circle cx='8' cy='-40' r='5' fill='#ffd23f'/>")
    # brazos: agarran la cuerda / arriba al celebrar
    for s, off in ((1, 0), (-1, 0.5)):
        up = -50 if s > 0 else -130
        ang = lerp(35 + 8 * math.sin(t * 6 + off), up + 10 * math.sin(t * 9 + off), arms)
        L = lerp(56, 74, arms)
        g.append(f"<g transform='translate({lerp(10, 22, arms) * s:.0f},-74) rotate({ang:.1f})'>"
                 f"<line x1='0' y1='0' x2='{L:.0f}' y2='0' stroke='{INK}' stroke-width='28' stroke-linecap='round'/>"
                 f"<line x1='0' y1='0' x2='{L:.0f}' y2='0' stroke='#e63946' stroke-width='16' stroke-linecap='round'/>"
                 f"<circle cx='{L + 6:.0f}' cy='0' r='14' fill='#3aa0ff' stroke='{INK}' stroke-width='6'/></g>")
    # cabeza
    g.append(f"<g transform='translate(4,-132) rotate({look:.1f})'>")
    g.append(f"<circle r='46' fill='#ffd7b5' stroke='{INK}' stroke-width='{LW}'/>")
    # orejeras
    for s in (-1, 1):
        g.append(f"<ellipse cx='{40 * s}' cy='8' rx='16' ry='26' fill='#8b5a2b' stroke='{INK}' stroke-width='7'/>")
    # gorro de piel
    g.append(f"<path d='M-50 -12 Q-50 -66 0 -68 Q50 -66 50 -12 Z' fill='#8b5a2b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<rect x='-54' y='-26' width='108' height='26' rx='13' fill='#f4e9d8' stroke='{INK}' stroke-width='7'/>")
    # cara
    for ex in (-15, 20):
        g.append(f"<ellipse cx='{ex}' cy='12' rx='9' ry='{12 * blink:.1f}' fill='{INK}'/>")
        if blink > 0.5: g.append(f"<circle cx='{ex + 3}' cy='7' r='3.5' fill='#fff'/>")
    g.append("<circle cx='-30' cy='28' r='9' fill='#ff8fa3' opacity='0.8'/><circle cx='36' cy='28' r='9' fill='#ff8fa3' opacity='0.8'/>")
    mouth = lerp(10, 18, seg(t, 2.2, 2.6)) if t < 6.8 else 20
    g.append(f"<path d='M-8 30 Q3 {30 + mouth:.0f} 16 30 Z' fill='#8a2433' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append("</g></g></g>")
    return "".join(g)


def torre(rev):
    """Torre de madera con plataforma y la rampa de hielo (pasa a vías rojas en la revelación)."""
    wood, wood2 = "#a9692f", "#7d4a1e"
    g = []
    # postes y cruces de la torre
    for px in (55, 245):
        g.append(f"<rect x='{px - 11}' y='1090' width='22' height='450' fill='{wood}' stroke='{INK}' stroke-width='7'/>")
    for y0 in (1120, 1260, 1400):
        g.append(f"<line x1='55' y1='{y0}' x2='245' y2='{y0 + 130}' stroke='{INK}' stroke-width='16'/>"
                 f"<line x1='55' y1='{y0}' x2='245' y2='{y0 + 130}' stroke='{wood2}' stroke-width='8'/>"
                 f"<line x1='245' y1='{y0}' x2='55' y2='{y0 + 130}' stroke='{INK}' stroke-width='16'/>"
                 f"<line x1='245' y1='{y0}' x2='55' y2='{y0 + 130}' stroke='{wood2}' stroke-width='8'/>")
    # postes bajo la rampa
    for px in (330, 410, 490, 560):
        ty = lerp(1080, 1530, (px - 262) / 338) + 14
        g.append(f"<rect x='{px - 9}' y='{ty:.0f}' width='18' height='{1540 - ty:.0f}' fill='{wood}' stroke='{INK}' stroke-width='6'/>")
    # plataforma y barandilla
    g.append(f"<rect x='22' y='1080' width='252' height='26' rx='4' fill='{wood}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M30 1080 L30 1010 L120 1010 L120 1080 M30 1045 L120 1045' fill='none' stroke='{INK}' stroke-width='12' stroke-linejoin='round'/>"
             f"<path d='M30 1080 L30 1010 L120 1010 L120 1080 M30 1045 L120 1045' fill='none' stroke='{wood}' stroke-width='5' stroke-linejoin='round'/>")
    # base de madera de la rampa
    g.append(f"<path d='M262 1080 L600 1530 L600 1556 L250 1100 Z' fill='{wood2}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # capa de hielo
    io = 1 - rev
    if io > 0.01:
        g.append(f"<g opacity='{io:.2f}'><path d='M262 1080 L600 1530 L616 1530 L610 1512 L276 1068 Z' fill='#c8f0ff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 "<line x1='300' y1='1112' x2='420' y2='1272' stroke='#fff' stroke-width='6' stroke-linecap='round'/>"
                 "<line x1='470' y1='1340' x2='520' y2='1406' stroke='#fff' stroke-width='6' stroke-linecap='round'/></g>")
    return "".join(g)


def via(rev, t):
    """Vías rojas de montaña rusa con rizo y bombillas de colores (aparecen en la revelación)."""
    if rev <= 0.01: return ""
    g = [f"<g opacity='{min(1, rev * 1.5):.2f}'>"]
    # soportes blancos del rizo
    for px in (770, 990):
        g.append(f"<rect x='{px - 8}' y='{LOOP_Y:.0f}' width='16' height='{1540 - LOOP_Y}' fill='#f1f5f9' stroke='{INK}' stroke-width='6'/>")
    # rizo que se dibuja
    circ = 2 * math.pi * LOOP_R
    dash = circ * rev
    for col, w in ((INK, 30), ("#e5383b", 18)):
        g.append(f"<circle cx='{LOOP_X}' cy='{LOOP_Y}' r='{LOOP_R}' fill='none' stroke='{col}' stroke-width='{w}' "
                 f"stroke-dasharray='{dash:.1f} {circ:.1f}' transform='rotate(90 {LOOP_X} {LOOP_Y})'/>")
    # vía sobre la rampa y la pista
    path = "M262 1074 L600 1524 L1100 1524"
    g.append(f"<path d='{path}' fill='none' stroke='{INK}' stroke-width='26' stroke-linejoin='round'/>"
             f"<path d='{path}' fill='none' stroke='#e5383b' stroke-width='14' stroke-linejoin='round'/>"
             f"<path d='{path}' fill='none' stroke='#ffb3b3' stroke-width='3' stroke-dasharray='10 26'/>")
    # bombillas
    pts = [(lerp(262, 600, k), lerp(1060, 1510, k)) for k in np.linspace(0.05, 0.95, 7)]
    pts += [(LOOP_X + (LOOP_R + 24) * math.cos(a), LOOP_Y + (LOOP_R + 24) * math.sin(a)) for a in np.linspace(math.pi * 0.95, math.pi * 2.05, 7)]
    pts += [(px, 1000) for px in (40, 90, 140, 190, 240)]
    for i, (bx, by) in enumerate(pts):
        on = 0.55 + 0.45 * math.sin(t * 8 + i * 1.3)
        col = BULBS[i % len(BULBS)]
        g.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{22 * on:.0f}' fill='{col}' opacity='0.35'/>"
                 f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='9' fill='{col}' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def pino(x, y, s, nieve="#ffffff"):
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<rect x='-12' y='-10' width='24' height='40' fill='#6b3f1d' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M0 -230 L70 -120 L40 -120 L95 -10 L-95 -10 L-40 -120 L-70 -120 Z' fill='#2d8a4e' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
            f"<path d='M0 -230 L30 -184 Q0 -170 -30 -184 Z' fill='{nieve}'/>"
            f"<path d='M-55 -118 Q0 -100 55 -118 L40 -120 L-40 -120 Z' fill='{nieve}' opacity='0.9'/></g>")


def iglesia(x, y, rev):
    """Iglesia lejana con cúpulas de bulbo (silueta sencilla, ventanas que se encienden)."""
    win = mix("#4a5a78", "#ffd56b", rev)
    g = [f"<g transform='translate({x},{y})'>"]
    g.append(f"<rect x='-80' y='-120' width='160' height='120' fill='#e9d8c4' stroke='{INK}' stroke-width='7'/>"
             f"<rect x='-30' y='-210' width='60' height='92' fill='#efe2d0' stroke='{INK}' stroke-width='7'/>")
    for cx, cy, r, col in ((0, -232, 34, "#2a9d8f"), (-58, -142, 22, "#e76f51"), (58, -142, 22, "#e9c46a")):
        g.append(f"<path d='M{cx - r} {cy + 6} Q{cx - r} {cy - r} {cx} {cy - r * 1.9} Q{cx + r} {cy - r} {cx + r} {cy + 6} Z' "
                 f"fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<line x1='{cx}' y1='{cy - r * 1.9}' x2='{cx}' y2='{cy - r * 1.9 - 22}' stroke='{INK}' stroke-width='5'/>")
    for wx in (-50, 30):
        g.append(f"<rect x='{wx}' y='-90' width='20' height='34' rx='10' fill='{win}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<rect x='-12' y='-185' width='24' height='38' rx='12' fill='{win}' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def fuego(cx, cy, t0, t, col):
    k = clamp((t - t0) / 1.4)
    if k <= 0 or k >= 1: return ""
    r = 30 + 120 * ease(k); op = 1 - k
    g = []
    for i in range(12):
        a = i * math.pi / 6
        g.append(f"<line x1='{cx + r * 0.55 * math.cos(a):.0f}' y1='{cy + r * 0.55 * math.sin(a):.0f}' "
                 f"x2='{cx + r * math.cos(a):.0f}' y2='{cy + r * math.sin(a):.0f}' stroke='{col}' stroke-width='9' "
                 f"stroke-linecap='round' opacity='{op:.2f}'/>")
    return "".join(g)


def frame(t):
    rev = seg(t, 6.6, 7.6)
    dusk = seg(t, 6.4, 7.8)
    top = mix("#7cc4f0", "#24124a", dusk); mid = mix("#b8e2fa", "#6a2f8a", dusk); low = mix("#e8f6ff", "#f08a6a", dusk)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='glow'><stop offset='0' stop-color='#fff2b0' stop-opacity='{0.75 * rev:.3f}'/><stop offset='1' stop-color='#ff7ab0' stop-opacity='0'/></radialGradient>",
         "</defs>",
         "<rect width='1080' height='1920' fill='url(#sky)'/>"]
    z = 1 + 0.1 * seg(t, 6.6, 9.0)
    s.append(f"<g transform='translate(760,1600) scale({z:.4f}) translate(-760,-1600)'>")
    # estrellas al anochecer
    for sx, sy, sr, ph in STARS:
        a = dusk * (0.55 + 0.45 * math.sin(t * 3 + ph))
        if a > 0.02: s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # nubes
    for i, (cx, cy, sc) in enumerate([(160, 760, 1.4), (760, 620, 1.1), (520, 900, 0.9)]):
        dx = (t * 16 * (1 + i * 0.35)) % 1500 - 250
        col = mix("#ffffff", "#9b6fb8", dusk)
        s.append(f"<g transform='translate({(cx + dx) % 1500 - 250:.0f},{cy}) scale({sc})' opacity='0.9'>"
                 f"<path d='M0 40 Q15 -15 75 2 Q105 -45 170 -2 Q235 -20 255 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # primer plano (bajado y algo agrandado para llenar la mitad de abajo)
    s.append("<g transform='translate(540,1720) scale(1.06) translate(-540,-1540)'>")
    # colinas lejanas nevadas
    h1 = mix("#d9ecfa", "#8f7fb8", dusk); h2 = mix("#eef7ff", "#b49ad0", dusk)
    s.append(f"<path d='M0 1250 Q180 1150 380 1220 T760 1190 T1080 1210 L1080 1920 L0 1920 Z' fill='{h1}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(iglesia(930, 1300, rev))
    s.append(f"<path d='M0 1330 Q260 1270 560 1320 T1080 1300 L1080 1920 L0 1920 Z' fill='{h2}' stroke='{INK}' stroke-width='{LW}'/>")
    # humo de la chimenea de la iglesia no: pinos al fondo
    for px, py, sc in ((620, 1400, 0.55), (700, 1420, 0.45), (1030, 1450, 0.6)):
        s.append(pino(px, py, sc, mix("#ffffff", "#e8dcff", dusk)))
    # halo de la revelación
    if rev > 0.01:
        s.append(f"<circle cx='{LOOP_X}' cy='{LOOP_Y}' r='{lerp(150, 520, rev):.0f}' fill='url(#glow)'/>")
    # suelo nevado
    g1 = mix("#ffffff", "#e6dcff", dusk)
    s.append(f"<path d='M0 1540 Q300 1520 600 1536 T1080 1530 L1080 1920 L0 1920 Z' fill='{g1}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 1700 Q360 1660 720 1700 T1080 1690 L1080 1920 L0 1920 Z' fill='{mix('#eaf4ff', '#d6c8f5', dusk)}' stroke='{INK}' stroke-width='6' opacity='0.9'/>")
    s.append(torre(rev))
    s.append(via(rev, t))
    # surco del trineo en la pista
    d = distancia(t)
    if d > LC:
        x2, _ = punto(d)
        s.append(f"<line x1='606' y1='1544' x2='{x2 - 60:.0f}' y2='1544' stroke='#b8d4ee' stroke-width='8' stroke-dasharray='26 12' opacity='{1 - rev:.2f}'/>")
    # líneas de velocidad y nieve levantada
    if 2.6 < t < 5.4:
        x, y = punto(d); a = math.radians(angulo(d))
        for i in range(4):
            off = (i - 1.5) * 34
            bx = x - math.cos(a) * 140 + math.sin(a) * off; by = y - math.sin(a) * 140 - math.cos(a) * off - 60
            s.append(f"<line x1='{bx:.0f}' y1='{by:.0f}' x2='{bx - math.cos(a) * 110:.0f}' y2='{by - math.sin(a) * 110:.0f}' "
                     f"stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='0.85'/>")
    if 3.6 < t < 5.8:
        x, y = punto(d)
        for i in range(10):
            ph = (t * 3 + i * 0.37) % 1
            px = x - 70 - ph * 120 + 20 * math.sin(i * 2.1); py = y - 10 - 90 * ph * (1 - ph) * 2.5 - 10 * (i % 3)
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{9 * (1 - ph) + 3:.1f}' fill='#ffffff' stroke='#a9c8e8' stroke-width='3' opacity='{1 - ph:.2f}'/>")
    s.append(nino(t, rev))
    # fuegos artificiales y confeti tras la revelación
    s.append(fuego(170, 1150, 6.9, t, "#ffd23f") + fuego(640, 1100, 7.3, t, "#ff4d6d") + fuego(300, 1250, 7.9, t, "#4cc9f0")
             + fuego(760, 1180, 8.5, t, "#7bd389") + fuego(150, 1180, 9.0, t, "#c77dff"))
    if rev > 0.01:
        for cx, cy, ph, col in CONF:
            yy = 1000 + (cy - 1000 + (t - 6.8) * 160) % 920
            rot = (t * 200 + ph * 57) % 360
            s.append(f"<rect x='{cx + 25 * math.sin(t * 2 + ph):.0f}' y='{yy:.0f}' width='16' height='9' fill='{col}' "
                     f"transform='rotate({rot:.0f} {cx:.0f} {yy:.0f})' opacity='{rev:.2f}'/>")
    s.append("</g></g>")
    # nieve cayendo (fuera del zoom)
    for sx, sy, sr, sp, ph in SNOW:
        yy = (sy + t * sp) % H
        s.append(f"<circle cx='{sx + 18 * math.sin(t * 1.5 + ph):.0f}' cy='{yy:.0f}' r='{sr:.1f}' fill='#ffffff' opacity='0.8'/>")
    s.append("</svg>")
    return "".join(s)
