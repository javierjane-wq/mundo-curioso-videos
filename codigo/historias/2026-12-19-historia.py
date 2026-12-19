"""Episodio: "Vuelta al mundo de los árboles más increíbles" con Sami, una semillita de arce que vuela
como un helicóptero (personaje original).

Datos (verificados el 19-12-2026):
- El árbol de Teneré (Níger), una acacia (Vachellia tortilis subsp. raddiana), era el árbol más solitario
  del mundo: «the only tree for 250 miles» (unos 400 km) en el Sáhara. Al cavar un pozo a su lado en
  1938-1939 se vio que sus raíces llegaban al agua a 33-36 m bajo la arena. Vivió unos 300 años y en 1973
  lo derribó un camión (según se cuenta, con un conductor borracho); su tronco seco está en el Museo
  Nacional de Níger (Niamey) y en su lugar hay una escultura de metal (Smithsonian Magazine 24-10-2013
  «The Most Isolated Tree in the World Was Killed by a (Probably Drunk) Driver»; Wikipedia «Tree of Ténéré»).
- El drago de Socotra (Dracaena cinnabari) solo crece de forma silvestre en Socotra (Yemen, mar Arábigo);
  su copa en forma de paraguas atrapa la humedad de la niebla y da sombra al suelo; de sus heridas brota una
  savia de un rojo intenso, la «sangre de dragón», usada como tinte y como medicina (Real Jardín Botánico de
  Edimburgo, RBGE Stories 2017; Wikipedia «Dracaena cinnabari»; JSTOR Daily 2020).
- Ginkgos de Hiroshima: la bomba atómica (6-08-1945) quemó sus hojas y ramas, pero a la primavera
  siguiente brotaron hojas nuevas de sus troncos; algunos siguen vivos hoy (hibakujumoku). Los ginkgos ya
  prosperaban en el Jurásico, en tiempos de los dinosaurios: su historia como especie supera los 200
  millones de años (Mental Floss 06-08-2026; Inverse 06-08-2018, Peter Crane, Yale; Sciencing 2025;
  Prefectura de Hiroshima 2022).
- El General Sherman (Parque Nacional de las Secuoyas, California) es el árbol más grande del mundo por
  volumen: 1.487 m³ (52.508 pies³), 83,8 m de alto, 11,1 m de diámetro en la base; solo su tronco pesa
  «nearly 1,400 tons» (toneladas cortas, unas 1.270 t; un elefante africano pesa unas 6 t). Cada año una
  secuoya gigante madura produce un metro cúbico de madera, como un árbol de 15 m de alto y 30 cm de grosor
  (NPS «The General Sherman Tree»; NPS «The Largest Trees in the World»).
- Thimmamma Marrimanu (Anantapur, Andhra Pradesh, India), una higuera de Bengala (baniano), tiene la copa
  más grande del mundo según el libro Guinness (desde 1989): 19.107 m² (4,72 acres), casi tres campos de
  fútbol (un campo de 105 x 68 m mide 7.140 m²). Sus ramas echan raíces que bajan al suelo y la sostienen
  como columnas: tiene casi 4.000; más de 550 años (Smithsonian Magazine, abril de 2017 «The Biggest Tree
  Canopy on the Planet Stretches Across Nearly Five Acres»; Wikipedia «Thimmamma Marrimanu»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-19-historia"
TITULO = "Vuelta al mundo de los árboles más increíbles"
VOZ = "ef_dora"
VELOCIDAD = 0.96
MUSICA = 47

W, H = 1920, 1080
rng = np.random.default_rng(1912)
HOJAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0, 6.28), rng.uniform(40, 90)) for _ in range(26)]
ARENA = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 4), rng.uniform(60, 160)) for _ in range(40)]
CENIZA = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 7), rng.uniform(10, 40)) for _ in range(60)]
CONFETI = [(rng.uniform(0, W), rng.uniform(-500, 0), rng.uniform(0, 6.28), rng.uniform(140, 260)) for _ in range(70)]
RAICES = [(rng.uniform(-1, 1), rng.uniform(0.4, 1.0), rng.uniform(0, 6.28)) for _ in range(30)]


# ================= piezas comunes =================
def cielo(id_, top, bot, y0=0, y1=H):
    return (f"<defs><linearGradient id='{id_}' gradientUnits='userSpaceOnUse' x1='0' y1='{y0}' x2='0' y2='{y1}'>"
            f"<stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{bot}'/></linearGradient></defs>"
            f"<rect x='-6000' y='-6000' width='14000' height='14000' fill='url(#{id_})'/>")


def zoom(cx, cy, z, contenido):
    return f"<g transform='translate({cx:.1f},{cy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})'>{contenido}</g>"


def destellos(cx, cy, k, n=10, r=220, col="#fff6a8"):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for i in range(n):
        a = i / n * 2 * math.pi
        d = r * (0.4 + 0.6 * k)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        e = 20 * (1 - k) + 6
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' stroke='{INK}' stroke-width='2' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def copa(circulos, col, luz=None, lw=LW):
    """Copa de árbol hecha de círculos: contorno solo por fuera."""
    g = [f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{INK}' stroke='{INK}' stroke-width='{2 * lw}'/>" for x, y, r in circulos]
    g += [f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{col}'/>" for x, y, r in circulos]
    if luz:
        g += [f"<circle cx='{x - r * 0.25:.0f}' cy='{y - r * 0.3:.0f}' r='{r * 0.45:.0f}' fill='{luz}' opacity='0.5'/>" for x, y, r in circulos[::2]]
    return "".join(g)


def nube(x, y, s, op=1.0, col="#ffffff"):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def tronco(x0, y0, x1, y1, w0, w1, col, lw=LW):
    """Rama o tronco que se estrecha de (x0,y0) ancho w0 a (x1,y1) ancho w1."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    p = (f"M{x0 + nx * w0 / 2:.0f} {y0 + ny * w0 / 2:.0f} L{x1 + nx * w1 / 2:.0f} {y1 + ny * w1 / 2:.0f} "
         f"L{x1 - nx * w1 / 2:.0f} {y1 - ny * w1 / 2:.0f} L{x0 - nx * w0 / 2:.0f} {y0 - ny * w0 / 2:.0f} Z")
    return f"<path d='{p}' fill='{col}' stroke='{INK}' stroke-width='{lw}' stroke-linejoin='round'/>"


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


# ---------- Sami, la semillita helicóptero ----------
def sami(x, y, s, t, ang=0.0, guino=False, feliz=0.0, triste=0.0, cierra=False, giro=1.0, mira=1.0):
    """Sami: semilla de arce con ojazos y dos alas que giran sobre su cabeza como las aspas de un helicóptero."""
    parp = 0.12 if (t % 3.6) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    g.append("<ellipse cx='0' cy='128' rx='90' ry='11' fill='#000' opacity='0.10'/>")
    g.append("<ellipse cx='0' cy='-96' rx='262' ry='36' fill='#ffe2c2' opacity='0.22' stroke='#ffffff' stroke-width='3' stroke-opacity='0.5'/>")
    fase = t * 10 * giro
    alas = sorted((math.sin(fase + k * math.pi), math.cos(fase + k * math.pi)) for k in range(2))
    for sn, c in alas:
        col = mix("#f0823c", "#b4512a", 0.5 - 0.5 * sn)
        ven = mix(col, "#000000", 0.3)
        g.append(f"<g transform='translate(0,-92) scale({c:.3f},{0.85 + 0.15 * sn:.3f})'>"
                 f"<path d='M0 0 Q60 -44 150 -40 Q238 -34 252 -8 Q240 18 150 16 Q60 12 0 0 Z' fill='{col}' fill-opacity='0.93' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M12 -3 Q120 -24 242 -12 M60 -10 Q110 2 160 10 M96 -22 Q160 -12 214 2' fill='none' stroke='{ven}' stroke-width='3.5' stroke-linecap='round'/></g>")
    g.append(f"<circle cx='0' cy='-92' r='15' fill='#8a5a2a' stroke='{INK}' stroke-width='5'/>")
    # cuerpo (la semilla)
    g.append(f"<path d='M0 -82 Q80 -78 86 6 Q88 88 0 94 Q-88 88 -86 6 Q-80 -78 0 -82 Z' fill='#c99a5a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("<path d='M-56 -46 Q-30 -66 6 -66' fill='none' stroke='#f2d29a' stroke-width='12' stroke-linecap='round' opacity='0.8'/>")
    g.append("<path d='M-70 40 Q-60 70 -30 82 M70 40 Q60 70 30 82' fill='none' stroke='#a8783e' stroke-width='6' stroke-linecap='round'/>")
    for ex in (-30, 30):
        g.append(f"<circle cx='{ex}' cy='-6' r='24' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if cierra:
            g.append(f"<path d='M{ex - 15} -4 Q{ex} 6 {ex + 15} -4' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
        elif feliz > 0.5:
            g.append(f"<path d='M{ex - 14} 0 Q{ex} -20 {ex + 14} 0' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
        else:
            g.append(f"<g transform='translate({ex + 5 * mira:.0f},-3) scale(1,{parp})'><circle r='12' fill='{INK}'/><circle cx='-4' cy='-5' r='4.5' fill='#fff'/></g>")
        if triste > 0.5:
            sgn = -1 if ex < 0 else 1
            g.append(f"<path d='M{ex - 18 * sgn} -40 L{ex + 14 * sgn} -32' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("<circle cx='-50' cy='30' r='12' fill='#ff7a6a' opacity='0.55'/><circle cx='50' cy='30' r='12' fill='#ff7a6a' opacity='0.55'/>")
    if triste > 0.5:
        g.append(f"<path d='M-18 48 Q0 34 18 48' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    elif feliz > 0.5:
        g.append(f"<path d='M-22 36 Q0 70 22 36 Z' fill='#7a2a2a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-18 38 Q0 54 18 38' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def samara(x, y, s, t, fase=0.0):
    """Semillita de arce sin cara que cae girando."""
    a = (t * 400 + fase * 57) % 360
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({a:.0f}) scale({s:.2f})'>"
            f"<path d='M0 0 Q40 -30 110 -22 Q130 -6 110 8 Q50 14 0 0 Z' fill='#e8803a' stroke='{INK}' stroke-width='4'/>"
            f"<ellipse cx='0' cy='0' rx='16' ry='12' fill='#c99a5a' stroke='{INK}' stroke-width='4'/></g>")


# ---------- árboles ----------
def arce(x, base, t, s=1.0):
    """Arce de otoño: tronco y copa roja y naranja."""
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"]
    g.append(tronco(-30, 0, -10, -330, 70, 40, "#7a5236"))
    g.append(tronco(-14, -250, -150, -400, 34, 18, "#7a5236", 7))
    g.append(tronco(-10, -280, 120, -420, 32, 16, "#7a5236", 7))
    cs = [(-200, -440, 110), (-60, -520, 140), (110, -470, 125), (210, -380, 95), (-230, -330, 90), (0, -380, 120), (80, -600, 90)]
    sw = 4 * math.sin(t * 1.1)
    g.append(copa([(cx + sw, cy, r) for cx, cy, r in cs], "#e0502e", "#ff9a4a"))
    for i, (cx, cy, r) in enumerate(cs):
        g.append(f"<circle cx='{cx + sw + 30:.0f}' cy='{cy + 20:.0f}' r='{r * 0.35:.0f}' fill='#f2b632' opacity='0.55'/>")
    g.append("</g>")
    return "".join(g)


def banyan(x0, x1, base, top, t, crecen=0.0, resalta=0.0, lw=LW):
    """Higuera de Bengala (baniano): una copa enorme sostenida por muchas raíces-columna que bajan de las ramas."""
    s = []
    cx = (x0 + x1) / 2
    ancho = x1 - x0
    yr = top + 190            # parte de abajo de las ramas
    # raíces finas que cuelgan
    for i in range(int(ancho / 55)):
        x = x0 + 40 + i * 55 + 12 * math.sin(i * 2.7)
        L = 90 + 70 * (0.5 + 0.5 * math.sin(i * 1.9))
        sw = 6 * math.sin(t * 1.3 + i)
        s.append(f"<path d='M{x:.0f} {yr - 10:.0f} Q{x + sw:.0f} {yr + L / 2:.0f} {x + sw * 0.5:.0f} {yr + L:.0f}' fill='none' stroke='#6a5040' stroke-width='4' stroke-linecap='round'/>")
    # columnas (raíces que ya llegaron al suelo y engordaron)
    n = int(ancho / 120)
    for i in range(n):
        x = x0 + 70 + i * (ancho - 140) / max(1, n - 1) + 20 * math.sin(i * 3.1)
        if abs(x - cx) < 130:
            continue
        w = 18 + 14 * (0.5 + 0.5 * math.sin(i * 2.2))
        s.append(tronco(x, base + 6, x + 6 * math.sin(i), yr - 20, w * 1.3, w * 0.8, mix("#8a7464", "#6e5a4a", (i % 3) / 2), max(4, lw * 0.7)))
    # raíces que bajan y engordan (animadas)
    if crecen > 0:
        for j, fx in enumerate((-0.33, -0.12, 0.2, 0.4)):
            x = cx + fx * ancho
            k = clamp(crecen * 1.6 - j * 0.2)
            y = yr + (base - yr) * min(1, k * 1.25)
            w = 10 + 30 * clamp((k - 0.8) * 5)
            if k > 0:
                if crecen < 1:
                    s.append(f"<path d='M{x:.0f} {yr - 10:.0f} L{x:.0f} {y:.0f}' stroke='#fff36a' stroke-width='{w + 46:.0f}' stroke-linecap='round' opacity='0.55'/>")
                s.append(f"<path d='M{x:.0f} {yr - 10:.0f} L{x:.0f} {y:.0f}' stroke='{INK}' stroke-width='{w + 10:.0f}' stroke-linecap='round'/>"
                         f"<path d='M{x:.0f} {yr - 10:.0f} L{x:.0f} {y:.0f}' stroke='#d8b08a' stroke-width='{w:.0f}' stroke-linecap='round'/>")
                if k < 0.8:
                    s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='26' fill='#fff36a' opacity='0.7'/>")
                elif k < 1:
                    s.append(destellos(x, base - 10, (k - 0.8) * 5, 8, 90, "#fff36a"))
    # tronco central y ramas largas
    s.append(tronco(cx - 10, base + 8, cx, yr - 40, 230, 150, "#7a6050"))
    for sgn in (-1, 1):
        s.append(tronco(cx + sgn * 40, yr - 30, cx + sgn * ancho * 0.48, yr - 10, 60, 22, "#7a6050", max(4, lw * 0.8)))
        s.append(tronco(cx + sgn * 60, yr - 60, cx + sgn * ancho * 0.3, top + 80, 44, 18, "#7a6050", max(4, lw * 0.8)))
    s.append(f"<path d='M{cx - 60:.0f} {base - 40:.0f} Q{cx - 50:.0f} {(base + yr) / 2:.0f} {cx - 70:.0f} {yr:.0f} M{cx + 40:.0f} {base - 20:.0f} Q{cx + 60:.0f} {(base + yr) / 2:.0f} {cx + 30:.0f} {yr:.0f}' fill='none' stroke='#5e4838' stroke-width='8' stroke-linecap='round'/>")
    # copa
    cs = []
    m_ = int(ancho / 110) + 1
    for i in range(m_):
        x = x0 + i * ancho / (m_ - 1)
        cs.append((x, top + 120 + 30 * math.sin(i * 1.7), 105 + 20 * math.sin(i * 2.3)))
        cs.append((x + 55, top + 40 + 30 * math.sin(i * 2.9 + 1), 95 + 15 * math.sin(i * 1.1)))
    if resalta > 0:
        s.append("".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r + 26:.0f}' fill='#fff36a' opacity='{0.75 * resalta:.2f}'/>" for x, y, r in cs))
    sw = 3 * math.sin(t * 1.0)
    s.append(copa([(x + sw, y, r) for x, y, r in cs], "#3f8a3a", "#6fbf5a", lw))
    return "".join(s)


# ================= capítulo 0: gancho =================
def colinas(t, y=820, col="#7cc35a", col2="#5fa845"):
    return (f"<path d='M-300 {y} Q200 {y - 70} 700 {y - 20} T1600 {y - 40} T2300 {y} L2300 1400 L-300 1400 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-300 {y + 120} Q400 {y + 80} 1000 {y + 115} T2300 {y + 100} L2300 1400 L-300 1400 Z' fill='{col2}'/>")


def esc_intro(t, dur, m):
    s = [cielo("c0", "#6cc6ff", "#e6f7ff", 0, 800)]
    s.append("<circle cx='1000' cy='190' r='170' fill='#fff6c0' opacity='0.5'/>"
             f"<circle cx='1000' cy='190' r='80' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (cx, cy, sc) in enumerate([(200, 150, 1.1), (1300, 110, 0.9), (1750, 240, 0.8)]):
        s.append(nube((cx + t * 14 * (1 + i * 0.3)) % 2300 - 250, cy, sc))
    s.append(f"<path d='M-100 700 Q400 600 900 680 T2100 650 L2100 900 L-100 900 Z' fill='#a6d98a' stroke='{INK}' stroke-width='6'/>")
    # el gran baniano a lo lejos (la promesa del final)
    brillo = 0.25 + 0.25 * math.sin(t * 3) if m[1] - 0.2 < t < m[2] else 0.0
    s.append(f"<g transform='translate(1500,770) scale(0.62) translate(-1500,-770)'>{banyan(760, 2240, 770, 360, t, resalta=brillo)}</g>")
    s.append(colinas(t, 800))
    s.append(arce(500, 860, t, 0.9))
    for i in range(7):   # semillas que caen del arce
        k = ((t * 0.28 + i / 7) % 1)
        s.append(samara(330 + i * 70 + 40 * math.sin(t * 2 + i), 300 + k * 600, 0.7, t, i))
    for x, y, a, v in HOJAS[:12]:
        yy = (y + t * v) % 1100 - 20
        xx = (x * 0.4 + 30 * math.sin(t + a))
        s.append(f"<ellipse cx='{xx:.0f}' cy='{yy:.0f}' rx='12' ry='7' transform='rotate({a * 57 + t * 90:.0f} {xx:.0f} {yy:.0f})' fill='#e85a2e' stroke='{INK}' stroke-width='3'/>")
    # Sami cae girando desde el arce, se queda flotando y al final sale volando
    cae = ease(seg(t, 0, 2.6))
    sale = seg(t, m[3] + 0.3, dur)
    x = lerp(500, 820, cae) + 50 * math.sin(t * 1.6) * cae + lerp(0, 1500, sale ** 1.5)
    y = lerp(340, 520, cae) + 16 * math.sin(t * 2.2) - lerp(0, 260, sale)
    s.append(sami(x, y, 0.95, t, ang=8 * math.sin(t * 1.7) + 12 * sale, giro=1.6 - 0.6 * cae,
                  guino=(m[3] - 0.2 < t < m[3] + 0.2), feliz=float(m[2] + 1.0 < t < m[3])))
    return "".join(s)


# ================= capítulo 1: el árbol más solitario =================
def acacia(x, base, s, t, cae=0.0, op=1.0):
    """Acacia del desierto: tronco retorcido y copa plana como una mesa."""
    if op <= 0:
        return ""
    g = [f"<g transform='rotate({84 * cae:.1f} {x:.0f} {base:.0f}) translate({x:.0f},{base:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"]
    g.append(tronco(0, 0, -20, -170, 56, 38, "#7a5a3e"))
    g.append(tronco(-18, -160, -150, -290, 34, 16, "#7a5a3e", 7))
    g.append(tronco(-18, -160, 90, -300, 34, 16, "#7a5a3e", 7))
    g.append(tronco(-20, -170, -10, -310, 26, 12, "#7a5a3e", 7))
    sw = 3 * math.sin(t * 1.4) * (1 - cae)
    cs = [(-230, -300, 70), (-130, -330, 85), (0, -345, 90), (130, -330, 85), (230, -300, 70), (-70, -290, 70), (80, -290, 70)]
    g.append(copa([(cx + sw, cy, r) for cx, cy, r in cs], "#8aa83a", "#b8d05a"))
    g.append(f"<rect x='-330' y='-300' width='660' height='60' fill='#8aa83a'/>")
    g.append(f"<path d='M-300 -258 Q0 -238 300 -258' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def camion(x, y, s, t, para=False):
    rueda = 0 if para else (t * 600) % 360
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    g.append("<ellipse cx='0' cy='6' rx='240' ry='16' fill='#000' opacity='0.15'/>")
    g.append(f"<rect x='-240' y='-200' width='300' height='160' rx='10' fill='#3a8fd0' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-220 -170 L40 -170 M-220 -120 L40 -120' stroke='#2a6fa8' stroke-width='8'/>")
    g.append(f"<path d='M70 -40 L70 -170 L160 -170 Q200 -160 215 -100 L230 -90 L230 -40 Z' fill='#f2a23a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M95 -150 L150 -150 Q175 -140 188 -104 L95 -104 Z' fill='#cdeeff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<rect x='-250' y='-50' width='490' height='22' rx='8' fill='#5a5a64' stroke='{INK}' stroke-width='6'/>")
    for wx in (-170, -60, 150):
        g.append(f"<g transform='translate({wx},-14) rotate({rueda:.0f})'><circle r='40' fill='#2a2a30' stroke='{INK}' stroke-width='7'/>"
                 f"<circle r='16' fill='#b8bcc4' stroke='{INK}' stroke-width='4'/><path d='M0 -16 L0 16 M-16 0 L16 0' stroke='{INK}' stroke-width='4'/></g>")
    g.append(f"<circle cx='226' cy='-66' r='9' fill='#fff3a8' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def escultura(x, base, op):
    if op <= 0:
        return ""
    met, met2 = "#a9b0b8", "#d6dbe0"
    ramas = [(0, 0, 0, -200), (0, -200, -110, -300), (0, -200, 100, -310), (0, -200, 0, -320), (-110, -300, -170, -320), (100, -310, 170, -320)]
    g = [f"<g transform='translate({x:.0f},{base:.0f})' opacity='{op:.2f}'>"]
    for x0, y0, x1, y1 in ramas:
        g.append(f"<path d='M{x0} {y0} L{x1} {y1}' stroke='{INK}' stroke-width='26' stroke-linecap='round'/><path d='M{x0} {y0} L{x1} {y1}' stroke='{met}' stroke-width='14' stroke-linecap='round'/>")
    for px, py in ((-170, -320), (170, -320), (0, -320), (-110, -300), (100, -310)):
        g.append(f"<circle cx='{px}' cy='{py}' r='16' fill='{met2}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M-8 -10 L-8 -190' stroke='{met2}' stroke-width='5' stroke-linecap='round' opacity='0.8'/></g>")
    return "".join(g)


def esc_solitario(t, dur, m):
    GY = 600      # suelo
    s = [cielo("c1", "#ffb74a", "#fff0c2", 0, GY)]
    s.append("<circle cx='420' cy='200' r='170' fill='#fff8d0' opacity='0.5'/>"
             f"<circle cx='420' cy='200' r='85' fill='#fff3a0' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-100 {GY - 60} Q300 {GY - 140} 700 {GY - 70} T1500 {GY - 90} T2100 {GY - 60} L2100 {GY + 40} L-100 {GY + 40} Z' fill='#f0c478' stroke='{INK}' stroke-width='6'/>")
    # corte del suelo: capas de arena y agua profunda
    s.append(f"<path d='M-100 {GY} Q500 {GY - 24} 1000 {GY - 6} T2100 {GY} L2100 1200 L-100 1200 Z' fill='#e8b462' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (yy, col) in enumerate(((690, "#d9a052"), (770, "#c98f48"), (850, "#b87e40"))):
        s.append(f"<path d='M-100 {yy} Q480 {yy - 16} 960 {yy + 6} T2100 {yy} L2100 1200 L-100 1200 Z' fill='{col}'/>")
    s.append(f"<rect x='-100' y='900' width='2200' height='300' fill='#3c8fd6'/>"
             f"<path d='M-100 900 L2100 900' stroke='{INK}' stroke-width='6'/>")
    for i in range(10):
        wx = (i * 230 + t * 30) % 2200 - 100
        s.append(f"<path d='M{wx:.0f} 930 q25 -12 50 0 q25 12 50 0' fill='none' stroke='#bfe4ff' stroke-width='5' stroke-linecap='round'/>")
    # raíces que bajan hasta el agua (frase 3)
    kr = seg(t, m[3] + 0.3, m[3] + 3.2)
    if kr > 0:
        for j, (dx, prof, f) in enumerate(RAICES[:9]):
            pts = []
            for n in range(13):
                k = n / 12
                if k > kr:
                    break
                yy = GY + 10 + k * (905 - GY - 10) * (prof if j % 3 else 1.0)
                xx = 1150 + dx * 160 * k + 24 * math.sin(k * 7 + f)
                pts.append(f"{xx:.0f},{yy:.0f}")
            if len(pts) > 1:
                d = "M" + " L".join(pts)
                s.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{18 if j % 3 == 0 else 12}' stroke-linecap='round' stroke-linejoin='round'/>"
                         f"<path d='{d}' fill='none' stroke='#8a6444' stroke-width='{8 if j % 3 == 0 else 5}' stroke-linecap='round' stroke-linejoin='round'/>")
        if kr >= 1:
            s.append(f"<ellipse cx='1150' cy='905' rx='{lerp(40, 180, seg(t, m[3] + 3.0, m[3] + 4.0)):.0f}' ry='16' fill='#9fe0ff' opacity='{0.8 * (1 - seg(t, m[3] + 4.0, m[3] + 5.5)):.2f}'/>")
            s.append(destellos(1150, 900, seg(t, m[3] + 3.0, m[3] + 4.6), 10, 150, "#bfe9ff"))
    # anillo de 400 km a la redonda (frase 2)
    ka = seg(t, m[2] + 0.2, m[2] + 3.0) * (1 - seg(t, m[3] - 0.2, m[3] + 0.4))
    if ka > 0:
        for r0 in (0.0, 0.5):
            rr = 120 + 900 * ((ka + r0) % 1)
            s.append(f"<ellipse cx='1150' cy='{GY - 4}' rx='{rr:.0f}' ry='{rr * 0.16:.0f}' fill='none' stroke='#ffffff' stroke-width='8' stroke-dasharray='26 18' opacity='{0.9 * (1 - (ka + r0) % 1) * min(1, ka * 4):.2f}'/>")
    # arena que vuela
    for x, y, r, v in ARENA[:22]:
        xx = (x + t * v) % 2000 - 40
        yy = 300 + (y % 300)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fff2c8' opacity='0.6'/>")
    # el camión (frase 4) y el choque
    d4 = m[5] - m[4]
    tc = m[4] + 0.72 * d4
    cae = seg(t, tc, tc + 1.3)
    fuera = seg(t, m[5] + 0.2, m[5] + 1.2)
    temb = 10 * math.sin(t * 60) * math.exp(-max(0.0, t - tc) * 4) if t > tc else 0
    s.append(f"<g transform='translate({temb:.1f},0)'>")
    s.append(acacia(1150, GY + 4, 1.0, t, cae=cae, op=1 - fuera))
    if m[4] + 0.2 < t:
        cx = lerp(-400, 860, seg(t, m[4] + 0.2, tc) ** 0.9)
        s.append(f"<g opacity='{1 - fuera:.2f}'>{camion(cx, GY + 30, 1.0, t, para=t > tc)}</g>")
        if t < tc:
            for k in range(4):
                s.append(f"<circle cx='{cx - 260 - k * 50:.0f}' cy='{GY + 10 - k * 8:.0f}' r='{20 + k * 9}' fill='#f6dca0' stroke='{INK}' stroke-width='3' opacity='{0.7 - k * 0.15:.2f}'/>")
        if t > tc:
            kp = seg(t, tc, tc + 1.6)
            if kp < 1:
                for i in range(8):
                    a = (i / 7 - 0.5) * 2
                    s.append(f"<circle cx='{1100 + a * 260 * (0.3 + kp):.0f}' cy='{GY - 20 - 30 * kp:.0f}' r='{(30 + 20 * (1 - abs(a))) * (0.6 + kp):.0f}' fill='#f6dca0' stroke='{INK}' stroke-width='4' opacity='{0.9 * (1 - kp):.2f}'/>")
            s.append(destellos(1080, GY - 120, seg(t, tc, tc + 1.2), 12, 260, "#ffffff"))
    s.append("</g>")
    s.append(escultura(1150, GY + 4, seg(t, m[5] + 0.5, m[5] + 1.5)))
    # Sami
    llega = ease(seg(t, 0, 2.4))
    sx = lerp(-250, 560, llega) + 20 * math.sin(t * 0.8)
    sy = 330 + 18 * math.sin(t * 2.1)
    s.append(sami(sx, sy, 0.78, t, ang=5 * math.sin(t * 1.7), mira=1.0, triste=float(t > tc + 0.3 and t < m[5] + 1.5),
                  feliz=float(m[3] + 3.2 < t < m[4])))
    return "".join(s)


# ================= capítulo 2: el árbol que sangra =================
def drago(x, base, s, t, herida=0.0, savia=0.0):
    """Drago de Socotra: tronco grueso, ramas que se bifurcan y copa densa en forma de paraguas."""
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"]
    g.append("<ellipse cx='0' cy='6' rx='260' ry='26' fill='#3a2a1a' opacity='0.22'/>")
    madera = "#b8a48a"
    g.append(tronco(0, 6, 0, -230, 90, 70, madera))
    # ramas que se bifurcan: 2 -> 4 -> 8
    nivel = [(0, -230, 0)]
    for lv, (L, w0, w1) in enumerate(((110, 50, 34), (90, 32, 22), (70, 20, 14))):
        nuevo = []
        for (px, py, a) in nivel:
            for sgn in (-1, 1):
                aa = a + sgn * (34 - lv * 6)
                qx = px + L * math.sin(math.radians(aa)) * 1.25
                qy = py - L * math.cos(math.radians(aa))
                g.append(tronco(px, py, qx, qy, w0, w1, madera, 6))
                nuevo.append((qx, qy, aa))
        nivel = nuevo
    # copa paraguas
    sw = 3 * math.sin(t * 1.2)
    top, r, h = -470, 300, 150
    borde = "".join(f"L{x_:.0f} {top + 26 + (16 if i % 2 else 0):.0f} " for i, x_ in enumerate(np.linspace(r, -r, 25)))
    g.append(f"<path d='M{-r + sw:.0f} {top} Q{-r + sw:.0f} {top - h} {sw:.0f} {top - h} Q{r + sw:.0f} {top - h} {r + sw:.0f} {top} {borde} Z' fill='#3f7a3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M{-r * 0.7 + sw:.0f} {top - h * 0.55:.0f} Q{sw:.0f} {top - h * 1.02:.0f} {r * 0.5 + sw:.0f} {top - h * 0.75:.0f}' fill='none' stroke='#6aaa4a' stroke-width='16' stroke-linecap='round' opacity='0.8'/>")
    for i in range(9):
        hx = -r + 40 + i * (2 * r - 80) / 8 + sw
        g.append(f"<path d='M{hx:.0f} {top - 20:.0f} l-10 -40 M{hx:.0f} {top - 20:.0f} l12 -38' stroke='#2f6a2e' stroke-width='5' stroke-linecap='round'/>")
    # herida y savia roja
    if herida > 0:
        g.append(f"<path d='M-34 -150 Q-4 {-150 + 30 * herida:.0f} 30 {-150 + 50 * herida:.0f}' fill='none' stroke='#5a3a24' stroke-width='{8 + 6 * herida:.0f}' stroke-linecap='round'/>")
    if savia > 0:
        charco = clamp(savia * 1.5 - 0.5)
        if charco > 0:
            g.append(f"<ellipse cx='10' cy='4' rx='{20 + 70 * charco:.0f}' ry='{6 + 12 * charco:.0f}' fill='#c0101a' stroke='{INK}' stroke-width='5'/>")
        for j, (dx, v) in enumerate(((-24, 1.0), (-4, 0.75), (16, 0.9), (30, 0.6))):
            y0 = -146 + j * 10
            L = (y0 * -1 - 4) * clamp(savia * 1.3 * v - j * 0.08)
            if L > 2:
                d = f"M{dx} {y0} Q{dx + 7} {y0 + L * 0.35:.0f} {dx + 1} {y0 + L * 0.6:.0f} Q{dx - 5} {y0 + L * 0.85:.0f} {dx + 2} {y0 + L:.0f}"
                g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='17' stroke-linecap='round'/>"
                         f"<path d='{d}' fill='none' stroke='#d0141e' stroke-width='9' stroke-linecap='round'/>")
                yb = y0 + L
                g.append(f"<path d='M{dx + 2} {yb - 14:.0f} Q{dx + 15} {yb + 6:.0f} {dx + 2} {yb + 12:.0f} Q{dx - 11} {yb + 6:.0f} {dx + 2} {yb - 14:.0f} Z' fill='#d0141e' stroke='{INK}' stroke-width='4'/>"
                         f"<circle cx='{dx - 1}' cy='{yb + 1:.0f}' r='3' fill='#ff9a9a'/>")
        g.append(f"<path d='M-30 -150 Q-2 -132 28 -118' fill='none' stroke='#ff4a4a' stroke-width='10' stroke-linecap='round' opacity='{min(1, savia * 2):.2f}'/>")
    g.append("</g>")
    return "".join(g)


def esc_drago(t, dur, m):
    GY = 820
    s = [cielo("c2", "#7fd0ff", "#eaf8ff", 0, 640)]
    s.append(nube((200 + t * 16) % 2300 - 250, 120, 1.0))
    s.append(nube((1300 + t * 12) % 2300 - 250, 200, 0.8))
    # mar al fondo y meseta rocosa
    s.append(f"<rect x='-300' y='560' width='2600' height='200' fill='#3aa0d8'/>")
    for i in range(9):
        wx = (i * 240 + t * 25) % 2300 - 200
        s.append(f"<path d='M{wx:.0f} {600 + (i % 3) * 40} q30 -12 60 0' fill='none' stroke='#cdeeff' stroke-width='5' stroke-linecap='round'/>")
    s.append(f"<path d='M-300 640 L300 600 L700 650 L1100 610 L1500 640 L2300 600 L2300 720 L-300 720 Z' fill='#c4a07a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<path d='M-300 {GY} Q400 {GY - 40} 900 {GY - 10} T2300 {GY - 20} L2300 1400 L-300 1400 Z' fill='#d8b48a' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (px, py, r) in enumerate(((150, 900, 40), (520, 960, 26), (1500, 920, 34), (1800, 980, 22), (980, 1010, 30))):
        s.append(f"<path d='M{px - r} {py} Q{px - r * 0.7} {py - r} {px} {py - r * 0.9} Q{px + r} {py - r * 0.5} {px + r} {py} Z' fill='#a8865e' stroke='{INK}' stroke-width='5'/>")
    # zoom a la herida (frase 3)
    z = lerp(1.0, 1.9, seg(t, m[3] - 0.3, m[3] + 1.6))
    z = lerp(z, 1.0, seg(t, m[4] + 1.6, m[4] + 3.4))
    herida = seg(t, m[3] + 0.4, m[3] + 1.2)
    d3 = m[4] - m[3]
    savia = seg(t, m[3] + 0.55 * d3, m[3] + 0.55 * d3 + 3.0)
    mundo = [drago(420, GY + 10, 0.75, t), drago(1700, GY + 20, 0.8, t)]
    mundo.append(drago(1180, GY + 30, 1.05, t, herida, savia))
    # niebla que atrapan las copas y gotas que bajan (frase 2)
    kn = seg(t, m[2] - 0.2, m[2] + 1.0) * (1 - seg(t, m[3] - 0.5, m[3] + 0.5))
    if kn > 0:
        for i in range(7):
            nx = (i * 330 + t * 120) % 2500 - 300
            mundo.append(f"<ellipse cx='{nx:.0f}' cy='{330 + (i % 3) * 40}' rx='190' ry='42' fill='#ffffff' opacity='{0.55 * kn:.2f}'/>")
        for i, (tx, ty) in enumerate(((420, 470), (1180, 360), (1700, 460))):
            for j in range(3):
                k = ((t * 0.8 + j / 3 + i * 0.2) % 1)
                gx = tx - 120 + j * 120
                gy = ty + k * (GY - ty - 20)
                mundo.append(f"<path d='M{gx} {gy - 14:.0f} Q{gx + 9} {gy + 2:.0f} {gx} {gy + 8:.0f} Q{gx - 9} {gy + 2:.0f} {gx} {gy - 14:.0f} Z' fill='#7fd0ff' stroke='{INK}' stroke-width='3' opacity='{kn * (1 - k * 0.6):.2f}'/>")
    # vasija que se llena de savia (frase 4)
    kv = seg(t, m[4] - 0.2, m[4] + 0.6)
    if kv > 0:
        vx, vy = 1340, GY + 40
        lleno = seg(t, m[4] + 0.4, m[4] + 3.0)
        mundo.append(f"<g transform='translate({vx},{vy}) scale({0.6 + 0.4 * ease(kv):.2f})' opacity='{kv:.2f}'>"
                     f"<path d='M-60 -100 Q-90 -40 -70 0 L70 0 Q90 -40 60 -100 Z' fill='#c86a3a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                     f"<ellipse cx='0' cy='-100' rx='62' ry='16' fill='{mix('#5a2a1a', '#c0101a', lleno)}' stroke='{INK}' stroke-width='6'/>"
                     f"<path d='M-56 -56 Q0 -40 56 -56' fill='none' stroke='#9a4a2a' stroke-width='6'/></g>")
        mundo.append(f"<path d='M1220 {GY - 110} Q1300 {GY - 80} {vx - 10} {vy - 95}' fill='none' stroke='#d0141e' stroke-width='9' stroke-linecap='round' opacity='{kv * (1 - seg(t, m[4] + 3, m[4] + 3.5)):.2f}'/>")
        # tela teñida que ondea
        tk = seg(t, m[4] + 1.2, m[4] + 2.2)
        if tk > 0:
            arriba = [(1500 + i * 20, GY - 300 + 10 * math.sin(t * 4 - i * 0.6) * i / 10) for i in range(11)]
            abajo = [(x_, y_ + 90) for x_, y_ in reversed(arriba)]
            d = "M" + " L".join(f"{x_:.0f},{y_:.0f}" for x_, y_ in arriba + abajo) + " Z"
            mundo.append(f"<g opacity='{tk:.2f}'><path d='M1500 {GY} L1500 {GY - 310}' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                         f"<path d='M1500 {GY} L1500 {GY - 310}' stroke='#8a5a2a' stroke-width='7' stroke-linecap='round'/>"
                         f"<path d='{d}' fill='#c0101a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    s.append(zoom(1180, GY - 140, z, "".join(mundo)))
    if savia > 0:
        s.append(destellos(1180, GY - 140, seg(t, m[3] + 0.55 * d3 + 0.3, m[3] + 0.55 * d3 + 2.0), 12, 300, "#ffd0d0"))
    llega = ease(seg(t, 0, 2.4))
    sx = lerp(-250, 450, llega) + 20 * math.sin(t * 0.9)
    sy = 360 + 18 * math.sin(t * 2.0)
    s.append(sami(sx, sy, 0.72, t, ang=5 * math.sin(t * 1.6), mira=1.0, cierra=(m[3] + 0.55 * d3 < t < m[3] + 0.55 * d3 + 0.5),
                  feliz=float(m[4] + 0.5 < t)))
    return "".join(s)


# ================= capítulo 3: los ginkgos de Hiroshima =================
def hoja_ginkgo(x, y, s, ang, col="#8fc23a"):
    if s <= 0.01:
        return ""
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})'>"
            f"<path d='M0 0 L0 -16' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
            f"<path d='M0 -14 Q-36 -40 -30 -66 Q-14 -74 -3 -64 L0 -54 L3 -64 Q14 -74 30 -66 Q36 -40 0 -14 Z' fill='{col}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<path d='M0 -18 L-14 -60 M0 -18 L14 -60 M0 -18 L0 -50' stroke='{mix(col, '#000000', 0.25)}' stroke-width='2'/></g>")


def ginkgo(x, base, s, t, quemado=0.0, brotes=0.0, copa_k=1.0):
    """Ginkgo: tronco recto con ramas cortas; quemado = tronco negro sin hojas; brotes = hojitas nuevas."""
    madera = mix("#8a6a4a", "#2a2220", quemado)
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"]
    g.append(tronco(0, 0, 4, -380, 56, 26, madera))
    ramas = [(-2, -170, -120, -270), (2, -210, 110, -300), (3, -280, -90, -360), (4, -300, 80, -390)]
    for x0, y0, x1, y1 in ramas:
        g.append(tronco(x0, y0, x1 * (1 - 0.35 * quemado), y1 + 30 * quemado, 18, 8, madera, 6))
    if copa_k > 0.01:
        cs = [(-120, -300, 90), (0, -380, 110), (120, -310, 95), (-60, -440, 80), (70, -450, 80), (0, -280, 80)]
        sw = 3 * math.sin(t * 1.3)
        g.append(f"<g transform='translate(0,-340) scale({copa_k:.3f}) translate(0,340)'>{copa([(cx + sw, cy, r) for cx, cy, r in cs], '#9ccc3a', '#d8e86a')}"
                 + "".join(hoja_ginkgo(cx + sw + 30 * math.cos(i), cy - 20 * math.sin(i * 2), 0.7, 30 * math.sin(i * 3), "#c6e04a") for i, (cx, cy, r) in enumerate(cs)) + "</g>")
    if brotes > 0:
        pts = [(-120, -270), (110, -300), (-90, -360), (80, -390), (4, -380), (-30, -220), (30, -150), (-20, -100)]
        for i, (bx, by) in enumerate(pts):
            k = clamp(brotes * 1.6 - i * 0.08)
            sc = 0 if k <= 0 else (1 + 0.2 * math.sin(math.pi * k)) * ease(k) * 0.8
            g.append(hoja_ginkgo(bx * (1 - 0.35 * quemado), by + 30 * quemado * (bx != 0 and by < -250), sc, -40 + i * 23))
    g.append("</g>")
    return "".join(g)


def edificio(x, base, w, h, col, ruina=0.0, techo=False):
    if ruina > 0.5:
        pts = f"M{x} {base} L{x} {base - h * 0.6:.0f} L{x + w * 0.25:.0f} {base - h * 0.45:.0f} L{x + w * 0.45:.0f} {base - h * 0.7:.0f} L{x + w * 0.7:.0f} {base - h * 0.4:.0f} L{x + w} {base - h * 0.55:.0f} L{x + w} {base} Z"
        return f"<path d='{pts}' fill='#6a6060' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
    g = [f"<rect x='{x}' y='{base - h}' width='{w}' height='{h}' fill='{col}' stroke='{INK}' stroke-width='6'/>"]
    for r in range(int(h / 60)):
        for c in range(int(w / 50)):
            g.append(f"<rect x='{x + 14 + c * 50}' y='{base - h + 18 + r * 60}' width='22' height='26' fill='#cfe8ff' stroke='{INK}' stroke-width='3'/>")
    if techo:
        g.append(f"<path d='M{x - 30} {base - h} Q{x + w / 2} {base - h - 20} {x + w + 30} {base - h} L{x + w - 10} {base - h - 50} L{x + 10} {base - h - 50} Z' fill='#4a5a6a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    return "".join(g)


def dino(x, y, s, t):
    """Saurópodo (dinosaurio de cuello largo) sencillo."""
    p = 4 * math.sin(t * 2)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-120 -20 Q-200 -10 -250 30 Q-190 0 -110 10 Z' fill='#7aa86a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<rect x='-90' y='10' width='34' height='80' rx='12' fill='#6a985a' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='40' y='10' width='34' height='80' rx='12' fill='#6a985a' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='-10' cy='0' rx='130' ry='70' fill='#8ab87a' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M80 -30 Q150 -120 150 {-220 + p:.0f} L185 {-215 + p:.0f} Q190 -100 110 10 Z' fill='#8ab87a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse cx='175' cy='{-232 + p:.0f}' rx='38' ry='22' fill='#8ab87a' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='186' cy='{-238 + p:.0f}' r='5' fill='{INK}'/></g>")


def esc_ginkgo(t, dur, m):
    GY = 800
    d1 = m[2] - m[1]
    tf = m[1] + 0.7 * d1                       # destello de la bomba
    quem = seg(t, tf, tf + 0.6)
    d3 = m[4] - m[3]
    prim = seg(t, m[3] + 0.2, m[3] + 1.6)      # vuelve la primavera
    tb = m[3] + 0.55 * d3                      # brotan las hojas
    brotes = seg(t, tb, tb + 1.8)
    crece = seg(t, m[4] + 0.2, m[4] + 2.6)
    top = mix(mix("#7ecbff", "#8a7a70", quem), "#86d0ff", prim)
    bot = mix(mix("#e8f6ff", "#d0a080", quem), "#f0fbff", prim)
    s = [cielo("c3", top, bot, 0, GY)]
    if quem < 1 or prim > 0:
        s.append(f"<g opacity='{max(1 - quem, prim):.2f}'>{nube((150 + t * 14) % 2300 - 250, 130, 1.0)}{nube((1200 + t * 10) % 2300 - 250, 90, 0.8)}</g>")
    # montes, río y ciudad
    s.append(f"<path d='M-300 560 Q200 430 600 520 Q1000 420 1400 510 Q1800 440 2300 520 L2300 700 L-300 700 Z' fill='{mix(mix('#7aa8c8', '#8a7a74', quem), '#7ab8c8', prim)}' stroke='{INK}' stroke-width='6'/>")
    ruina = quem if prim < 0.5 else 1.0
    casas = [(60, 160, 200), (250, 130, 140), (1560, 150, 220), (1730, 170, 160), (1460, 90, 120)]
    for i, (x, w, h) in enumerate(casas):
        s.append(edificio(x, GY - 10, w, h, ["#e8d8c0", "#d8c8b0", "#f0e0c8"][i % 3], ruina, techo=(i == 1)))
    s.append(f"<path d='M-300 {GY} Q600 {GY - 30} 1200 {GY - 10} T2300 {GY} L2300 1400 L-300 1400 Z' fill='{mix(mix('#8ac060', '#6a5a50', quem), '#9ad070', prim)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-300 930 Q500 900 1000 940 T2300 925 L2300 1010 Q1300 990 800 1020 T-300 1010 Z' fill='#5aaee0' stroke='{INK}' stroke-width='6'/>")
    # ginkgos (zoom al brotar)
    z = lerp(1.0, 1.7, seg(t, tb - 0.6, tb + 0.8))
    z = lerp(z, 1.0, seg(t, m[4] + 0.1, m[4] + 1.6))
    copa_k = (1 - quem) if prim <= 0 else crece
    q = quem if crece <= 0 else 1 - crece
    arb = (ginkgo(760, GY + 10, 0.8, t, q, brotes * (1 - crece), copa_k)
           + ginkgo(1120, GY + 20, 1.0, t, q, brotes * (1 - crece), copa_k))
    s.append(zoom(1120, GY - 200, z, arb))
    if brotes > 0:
        s.append(zoom(1120, GY - 200, z, destellos(1120, GY - 260, seg(t, tb + 0.2, tb + 1.8), 12, 230, "#d8ff8a")))
    # ceniza (frase 2)
    if quem > 0 and prim < 1:
        for x, y, r, v in CENIZA[:40]:
            yy = (y + t * v) % 1000
            s.append(f"<circle cx='{(x + 20 * math.sin(t + y)) % W:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#9a9090' opacity='{0.6 * quem * (1 - prim):.2f}'/>")
    # burbuja con un dinosaurio junto a un ginkgo (frase 4)
    kd = seg(t, m[4] + 2.2, m[4] + 3.0)
    if kd > 0:
        bx, by, br = 1580, 430, 200
        inner = (cielo("c3d", "#ffd89a", "#fff4d8", by - br, by + br)
                 + f"<rect x='{bx - br}' y='{by + 90}' width='{2 * br}' height='200' fill='#a8c86a'/>"
                 + ginkgo(bx - 90, by + 100, 0.42, t) + dino(bx + 60, by + 60, 0.55, t))
        s.append(f"<g opacity='{kd:.2f}'><circle cx='{bx - 230}' cy='{by + 200}' r='16' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{bx - 190}' cy='{by + 160}' r='26' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<defs><clipPath id='bur3'><circle cx='{bx}' cy='{by}' r='{br}'/></clipPath></defs>"
                 f"<g transform='translate({bx},{by}) scale({0.6 + 0.4 * ease(kd):.2f}) translate({-bx},{-by})'>"
                 f"<circle cx='{bx}' cy='{by}' r='{br}' fill='#fff'/><g clip-path='url(#bur3)'>{inner}</g>"
                 f"<circle cx='{bx}' cy='{by}' r='{br}' fill='none' stroke='{INK}' stroke-width='{LW}'/></g></g>")
    # destello de la bomba
    if t > tf - 0.05:
        kf = clamp((t - tf) / 1.8)
        if kf < 1:
            s.append(f"<rect x='0' y='0' width='{W}' height='{H}' fill='#fffbe8' opacity='{(1 - kf) ** 1.5:.2f}'/>")
    llega = ease(seg(t, 0, 2.4))
    sx = lerp(-250, 450, llega) + 15 * math.sin(t * 0.9)
    sy = 330 + 16 * math.sin(t * 2.0)
    s.append(sami(sx, sy, 0.72, t, ang=5 * math.sin(t * 1.6), cierra=(tf - 0.1 < t < tf + 1.6),
                  triste=float(tf + 1.6 <= t < tb), feliz=float(tb + 0.4 < t < m[4] + 2.0)))
    return "".join(s)


# ================= capítulo 4: el gigante General Sherman =================
def secuoya(x, base, alto, w0, w1, t, col="#a8542e", lw=LW, copa_col="#3f7a3a"):
    g = []
    top = base - alto
    # copa: grupos de ramas en la mitad de arriba
    sw = 4 * math.sin(t * 0.9 + x)
    cs = []
    for i in range(9):
        yy = top + alto * (0.04 + 0.075 * i)
        ww = w1 * (1.2 + 0.25 * i)
        cs += [(x - ww * 0.8 + sw, yy, ww * 0.55), (x + ww * 0.8 + sw, yy + alto * 0.02, ww * 0.55)]
    cs.append((x + sw, top, w1 * 1.1))
    g.append(copa(cs, copa_col, mix(copa_col, "#ffffff", 0.25), lw))
    g.append(f"<path d='M{x - w0 / 2:.0f} {base:.0f} Q{x - w0 * 0.42:.0f} {base - alto * 0.15:.0f} {x - w1 / 2:.0f} {base - alto * 0.45:.0f} L{x - w1 * 0.25:.0f} {top:.0f} "
             f"L{x + w1 * 0.25:.0f} {top:.0f} L{x + w1 / 2:.0f} {base - alto * 0.45:.0f} Q{x + w0 * 0.42:.0f} {base - alto * 0.15:.0f} {x + w0 / 2:.0f} {base:.0f} Z' "
             f"fill='{col}' stroke='{INK}' stroke-width='{lw}' stroke-linejoin='round'/>")
    for k in range(-3, 4):
        fx = x + k * w0 * 0.11
        g.append(f"<path d='M{fx:.0f} {base - 10:.0f} Q{x + k * w1 * 0.12:.0f} {base - alto * 0.3:.0f} {x + k * w1 * 0.08:.0f} {base - alto * 0.55:.0f}' fill='none' stroke='{mix(col, '#000000', 0.25)}' stroke-width='{max(3, lw * 0.6):.0f}' stroke-linecap='round'/>")
    g.append(f"<path d='M{x - w0 * 0.3:.0f} {base - 20:.0f} Q{x - w0 * 0.25:.0f} {base - alto * 0.3:.0f} {x - w1 * 0.3:.0f} {base - alto * 0.5:.0f}' fill='none' stroke='{mix(col, '#ffffff', 0.25)}' stroke-width='{lw * 1.4:.0f}' stroke-linecap='round' opacity='0.7'/>")
    # ramas visibles bajo la copa
    for i in range(3):
        yy = base - alto * (0.5 + 0.06 * i)
        for sgn in (-1, 1):
            g.append(tronco(x + sgn * w1 * 0.3, yy, x + sgn * w1 * 1.4, yy - alto * 0.04, w1 * 0.18, w1 * 0.06, col, max(3, lw * 0.7)))
    return "".join(g)


def persona(x, y, s, col):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-8 0 L-6 -30 M8 0 L6 -30' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
            f"<rect x='-12' y='-62' width='24' height='36' rx='8' fill='{col}' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-74' r='11' fill='#f2c8a0' stroke='{INK}' stroke-width='4'/></g>")


def elefante(x, y, s, dirx=1):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s * dirx:.2f},{s:.2f})'>"
            f"<rect x='-60' y='-40' width='26' height='44' rx='8' fill='#8a8f9a' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='30' y='-40' width='26' height='44' rx='8' fill='#8a8f9a' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='0' cy='-70' rx='80' ry='50' fill='#9aa0aa' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M70 -90 Q110 -80 108 -40 Q106 -10 120 0' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round'/>"
            f"<path d='M70 -90 Q110 -80 108 -40 Q106 -10 120 0' fill='none' stroke='#9aa0aa' stroke-width='10' stroke-linecap='round'/>"
            f"<circle cx='78' cy='-96' r='34' fill='#9aa0aa' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M58 -116 Q30 -110 34 -80 Q44 -62 64 -76 Z' fill='#b0b6c0' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='90' cy='-102' r='5' fill='{INK}'/></g>")


def esc_sherman(t, dur, m):
    GY = 1000
    s = [cielo("c4", "#8fd4ff", "#e8f8ff", -2200, GY)]
    mundo = []
    # bosque de fondo
    for i, x in enumerate(range(-2600, 4600, 330)):
        if 500 < x < 1420:
            continue
        alto = 1500 + 500 * (0.5 + 0.5 * math.sin(i * 1.7))
        mundo.append(f"<g opacity='0.9'>{secuoya(x, GY - 40, alto, 150, 70, t, '#b8724e', 7, '#5a9a5a')}</g>")
    mundo.append(f"<rect x='-4000' y='{GY - 60}' width='9000' height='2000' fill='#7a9a4a' stroke='{INK}' stroke-width='{LW}'/>")
    # el General Sherman
    mundo.append(secuoya(960, GY + 10, 2850, 420, 190, t))
    # valla y personas diminutas
    mundo.append(f"<path d='M600 {GY + 40} L1320 {GY + 40}' stroke='{INK}' stroke-width='10'/><path d='M600 {GY + 40} L1320 {GY + 40}' stroke='#c8a070' stroke-width='5'/>")
    for px in range(610, 1330, 60):
        mundo.append(f"<path d='M{px} {GY + 20} L{px} {GY + 60}' stroke='{INK}' stroke-width='7'/>")
    for i, (px, col) in enumerate(((650, "#e8503a"), (720, "#3a8fe0"), (1240, "#f2c230"))):
        mundo.append(persona(px, GY + 50, 0.9, col))
    # elefantes (frase 3)
    ke = seg(t, m[3] - 0.1, m[3] + 3.2) * (1 - seg(t, m[4] - 0.2, m[4] + 0.6))
    if ke > 0:
        n = int(30 * ke)
        for i in range(n):
            fila, col_ = divmod(i, 10)
            ex = 100 + col_ * 190 + (fila % 2) * 95
            ey = GY + 30 + fila * 42
            sc = 0.5 + fila * 0.08
            pop = clamp((ke * 30 - i) / 1.5)
            mundo.append(f"<g opacity='{pop:.2f}'>{elefante(ex, ey, sc * (0.7 + 0.3 * pop), 1 if i % 2 else -1)}</g>")
    # árbol nuevo de 15 m que «fabrica» cada año (frase 4)
    kn = seg(t, m[4] + 0.6, m[4] + 3.0)
    if kn > 0:
        hh = 570 * ease(kn)
        mundo.append(f"<g opacity='{min(1, kn * 3):.2f}'><ellipse cx='1500' cy='{GY + 20}' rx='{60 + 80 * kn:.0f}' ry='20' fill='#fff36a' opacity='0.5'/>"
                     + tronco(1500, GY + 20, 1500, GY + 20 - hh, 30, 10, "#c87a4e", 6)
                     + copa([(1500, GY + 20 - hh * (0.55 + 0.1 * i), 40 + 16 * (3 - i)) for i in range(4)], "#6aba5a", "#a8e07a", 6) + "</g>")
        mundo.append(destellos(1500, GY - 280, seg(t, m[4] + 2.4, m[4] + 3.8), 10, 240, "#ffffff"))
    # cámara: se aleja para enseñar la altura (frase 2) y vuelve abajo (frase 3)
    z = lerp(1.0, 0.33, seg(t, m[2] - 0.4, m[2] + 2.6))
    z = lerp(z, 0.9, seg(t, m[3] - 0.6, m[3] + 1.0))
    sube = 170 * seg(t, m[3] - 0.6, m[3] + 1.0) * (1 - seg(t, m[4] + 0.2, m[4] + 1.4))
    s.append(f"<g transform='translate(0,{-sube:.1f})'>{zoom(960, 1040, z, ''.join(mundo))}</g>")
    llega = ease(seg(t, 0, 2.4))
    sx = lerp(-250, 440, llega) + 15 * math.sin(t * 0.9)
    sy = 380 + 16 * math.sin(t * 2.0)
    s.append(sami(sx, sy, 0.7, t, ang=5 * math.sin(t * 1.6), mira=1.0, feliz=float(m[2] + 2.6 < t < m[3] or t > m[4] + 3.0)))
    return "".join(s)


# ================= capítulo 5: un árbol que es un bosque =================
def campo(x, y, w, h, op):
    """Campo de fútbol visto en perspectiva (líneas blancas)."""
    if op <= 0:
        return ""
    k = 0.18
    p = f"M{x + w * k:.0f} {y:.0f} L{x + w * (1 - k):.0f} {y:.0f} L{x + w:.0f} {y + h:.0f} L{x:.0f} {y + h:.0f} Z"
    return (f"<g opacity='{op:.2f}'><path d='{p}' fill='#6ac04a' fill-opacity='0.55' stroke='#ffffff' stroke-width='7'/>"
            f"<path d='M{x + w / 2:.0f} {y:.0f} L{x + w / 2:.0f} {y + h:.0f}' stroke='#ffffff' stroke-width='6'/>"
            f"<ellipse cx='{x + w / 2:.0f}' cy='{y + h / 2:.0f}' rx='{w * 0.09:.0f}' ry='{h * 0.22:.0f}' fill='none' stroke='#ffffff' stroke-width='6'/></g>")


def esc_baniano(t, dur, m):
    GY = 930
    s = [cielo("c5", "#9fe0ff", "#fff6dc", -600, GY)]
    s.append("<circle cx='1250' cy='170' r='160' fill='#fff8d0' opacity='0.45'/>"
             f"<circle cx='1250' cy='170' r='75' fill='#ffd84a' stroke='{INK}' stroke-width='{LW}'/>")
    mundo = [f"<path d='M-1500 {GY - 120} Q0 {GY - 200} 1000 {GY - 140} T3500 {GY - 130} L3500 {GY + 40} L-1500 {GY + 40} Z' fill='#b8d890' stroke='{INK}' stroke-width='6'/>",
             f"<rect x='-2000' y='{GY - 40}' width='6000' height='1500' fill='#9ac462' stroke='{INK}' stroke-width='{LW}'/>"]
    kc = seg(t, m[3] + 0.3, m[3] + 3.0)
    for i in range(3):
        mundo.append(campo(-120 + i * 720, GY - 20, 700, 120, seg(kc, i * 0.3, i * 0.3 + 0.4) * (1 - seg(t, m[4] + 2.5, m[4] + 3.5))))
    resalta = seg(t, m[1] + 0.6, m[1] + 1.4) * (1 - seg(t, m[1] + 3.0, m[1] + 4.0))
    resalta *= 0.6 + 0.4 * math.sin(t * 8)
    crecen = seg(t, m[2] + 0.4, m[2] + 4.5)
    mundo.append(banyan(-200, 2120, GY, 330, t, crecen=crecen, resalta=resalta))
    for i, (px, col) in enumerate(((300, "#e8503a"), (380, "#3a8fe0"), (1500, "#f2c230"), (1580, "#9a5ad0"), (980, "#e85a9a"))):
        mundo.append(persona(px + 10 * math.sin(t + i), GY + 10, 0.9, col))
    # cámara: empieza dentro del "bosque" y se aleja (frase 1)
    z = lerp(1.9, 0.78, seg(t, m[1] - 0.3, m[1] + 1.6))
    s.append(zoom(960, 760, z, "".join(mundo)))
    # confeti al final (frase 4)
    kf = seg(t, m[4] + 0.2, m[4] + 0.6)
    if kf > 0:
        for i, (x, y0, a, v) in enumerate(CONFETI):
            yy = y0 + (t - m[4]) * v
            if -20 < yy < 1100:
                s.append(f"<rect x='{x + 30 * math.sin(t * 2 + a):.0f}' y='{yy:.0f}' width='16' height='26' fill='{['#ff5a5a', '#ffd23f', '#5ac8ff', '#7ae07a', '#c77dff'][i % 5]}' "
                         f"stroke='{INK}' stroke-width='3' transform='rotate({a * 57 + t * 200:.0f} {x:.0f} {yy:.0f})'/>")
        s.append(destellos(960, 420, seg(t, m[4] + 0.4, m[4] + 2.2), 14, 420, "#fff36a"))
    llega = ease(seg(t, 0, 2.4))
    sx = lerp(-250, 450, llega) + 15 * math.sin(t * 0.9)
    sy = 320 + 16 * math.sin(t * 2.0)
    s.append(sami(sx, sy, 0.7, t, ang=5 * math.sin(t * 1.6), feliz=float(t > m[1] + 0.6), giro=1.0))
    return "".join(s)


# ================= despedida =================
def esc_final(t, dur, m):
    sy = lerp(300, 380, seg(t, 0, dur))
    s = [cielo("c6", "#ff9a6a", "#ffe0a8", 0, 850),
         f"<circle cx='1000' cy='{sy:.0f}' r='240' fill='#fff0b0' opacity='0.35'/>"
         f"<circle cx='1000' cy='{sy:.0f}' r='120' fill='#ffc24d' stroke='{INK}' stroke-width='{LW}'/>"]
    s.append(f"<g transform='translate(960,850) scale(0.7) translate(-960,-850)'>{banyan(-300, 2220, 850, 380, t)}</g>")
    s.append(colinas(t, 860, "#8ac060", "#6aa848"))
    llega = seg(t, 0, 2.6)
    lx = lerp(-250, 560, llega) + lerp(0, -60, seg(t, m[1] - 0.5, m[1] + 1.0))
    ly = 600 + 20 * math.sin(t * 2.2)
    s.append(sami(lx, ly, 0.85, t, ang=5 * math.sin(t * 1.8), guino=(m[3] + 0.4 < t < m[3] + 0.8), feliz=float(t > m[3] + 0.9)))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    by = 470
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,{by}) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='{by}' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, by, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, by, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(1000, by + 15, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, by + 20, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1180, by, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Un solo árbol tan grande como un bosque?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Puede un solo árbol ser tan grande como un bosque entero?",
                "Al final de este viaje lo vas a ver… ¡y no te lo vas a creer!",
                "Nos lleva Sami, una semillita de arce que vuela como un helicóptero.",
                "¡Suscríbete y despegamos!"]},
    {"titulo": "1. El árbol más solitario del mundo", "escena": esc_solitario, "tarjeta": "CAPÍTULO 1 · EL ÁRBOL MÁS SOLITARIO",
     "frases": ["Primera parada: el desierto del Sáhara, en Níger. Arena, y más arena…",
                "Y en medio de la nada, una acacia.",
                "Era el árbol de Teneré, el más solitario del mundo: no había otro árbol en cuatrocientos kilómetros.",
                "¿Cómo sobrevivía? Sus raíces bajaban más de treinta metros bajo la arena, hasta encontrar agua.",
                "Aguantó solo unos trescientos años… hasta que, en mil novecientos setenta y tres, ¡un camión chocó contra él y lo derribó!",
                "Hoy, en su lugar, hay una escultura de metal."],
     "grandes": {2: "400 km", 3: "+30 m", 4: "1973"}},
    {"titulo": "2. El árbol que sangra", "escena": esc_drago, "tarjeta": "CAPÍTULO 2 · EL ÁRBOL QUE SANGRA",
     "frases": ["Sami vuela hasta Socotra, una isla del mar Arábigo.",
                "Aquí viven los dragos de Socotra, unos árboles con forma de paraguas que solo crecen en estas islas.",
                "Su copa atrapa la humedad de la niebla, y su sombra evita que el suelo se seque.",
                "Pero lo más raro es esto: si su corteza sufre una herida… ¡brota una savia roja como la sangre!",
                "Por eso la llaman sangre de dragón, y hace siglos se usaba como tinte y como medicina."],
     "grandes": {3: "¡ROJA!", 4: "SANGRE DE DRAGÓN"}},
    {"titulo": "3. Los árboles que sobrevivieron a la bomba", "escena": esc_ginkgo, "tarjeta": "CAPÍTULO 3 · LOS SUPERVIVIENTES",
     "frases": ["Siguiente parada: Hiroshima, en Japón.",
                "El seis de agosto de mil novecientos cuarenta y cinco, aquí estalló una bomba atómica.",
                "La explosión quemó las hojas de los árboles y les arrancó las ramas. Parecía que nada volvería a crecer.",
                "Pero a la primavera siguiente, de unos troncos quemados brotaron hojitas verdes: ¡eran ginkgos!",
                "Algunos siguen vivos hoy. Y su familia es tan antigua que ya existía en tiempos de los dinosaurios.",
                "Pero lo que nos espera ahora es gigantesco…"],
     "grandes": {3: "¡BROTARON!"}},
    {"titulo": "4. El árbol más grande del mundo", "escena": esc_sherman, "tarjeta": "CAPÍTULO 4 · EL GIGANTE",
     "frases": ["Volamos hasta California, al bosque de las secuoyas gigantes.",
                "Este es el General Sherman: el árbol más grande del mundo, si contamos toda su madera.",
                "Mide casi ochenta y cuatro metros de alto, y en la base su tronco tiene más de once metros de ancho.",
                "Solo el tronco pesa más de mil doscientas toneladas: ¡como unos doscientos elefantes!",
                "Y cada año, una secuoya adulta fabrica madera suficiente para otro árbol de quince metros."],
     "grandes": {2: "84 m", 3: "200 ELEFANTES", 4: "15 m"}},
    {"titulo": "5. Un árbol que es un bosque", "escena": esc_baniano, "tarjeta": "CAPÍTULO 5 · UN ÁRBOL QUE ES UN BOSQUE",
     "frases": ["Última parada: la India. ¿Ves ese bosque?",
                "Pues no es un bosque… ¡es un solo árbol! Es una higuera de Bengala llamada Timama Marrimanu.",
                "Sus ramas dejan caer raíces hasta el suelo, que engordan como columnas y la sostienen: tiene casi cuatro mil.",
                "Así, en más de quinientos cincuenta años, su copa ha llegado a cubrir más de diecinueve mil metros cuadrados: ¡casi tres campos de fútbol!",
                "Es la copa de árbol más grande del mundo, según el libro Guinness de los récords."],
     "grandes": {2: "4.000 RAÍCES", 3: "19.107 m²"}, "extra": 1.5},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así, del árbol más solitario al árbol que es un bosque, termina nuestro viaje de hoy.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
