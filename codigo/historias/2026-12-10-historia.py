"""Episodio: "Viaje por los desiertos del mundo" con Pinchito, un cactus volador con hélice.

Datos (verificados el 10-12-2026):
- Dunas que cantan: cuando la arena acumulada en la cima se derrumba y resbala por la ladera de una
  duna seca, la duna entera zumba con un sonido grave (unos 70-105 Hz) que recuerda a un tambor o a una
  avioneta que vuela bajo; puede llegar a 105 decibelios y oírse hasta a 10 km; pasa en unas 30-35
  zonas del mundo, como el Sáhara atlántico de Marruecos (Live Science «Singing Sand Dunes: The Mystery
  of Desert Music»; Physics World «Physicist solves desert mystery», 2004; Science News «Sonic Sands»,
  2007; AIP 2015).
- Fénec: sus orejas miden 10-15 cm, las más grandes en proporción al cuerpo de toda la familia de los
  cánidos; le sirven para soltar calor y para oír a sus presas bajo la arena; pesa unos 0,9-1,4 kg y
  puede pasar mucho tiempo sin beber porque saca el agua de la comida (Smithsonian's National Zoo
  «Fennec fox»; PBS Nature «Fennec Fox Fact Sheet»).
- Escarabajo de la niebla del Namib (Onymacris unguicularis): las noches de niebla sube a la cresta de la
  duna, se pone cabeza abajo de cara al viento y el agua de la niebla se condensa en su espalda y baja
  hasta su boca; en una sola niebla se han medido ganancias del 30-34 % de su peso; en zonas del Namib
  llueven 0-12 mm al año (Smithsonian Magazine / Smithsonian Books 2024; Wikipedia «Onymacris
  unguicularis»; Science News 2001).
- Desierto florido de Atacama (Chile): un año normal caen unos 15 mm de lluvia; las semillas, bulbos y
  tubérculos esperan bajo la arena años, a veces décadas; tras las lluvias récord de 2026 florecieron más
  de 200 especies (rosas, amarillas, lilas y moradas): la floración mayor y más colorida en 30 años
  (NPR/OPB, 08-11-2026; Live Science/AP).
- Langosta del desierto: cada adulta come al día más o menos su propio peso, unos 2 g; un enjambre tiene
  de 40 a 80 millones por km²; un enjambre de 1 km² (unos 40 millones) come en un día lo mismo que unas
  35.000 personas; hay enjambres de cientos de km² que recorren de 5 a 130 km o más al día (FAO Locust
  Watch, «Frequently asked questions about locusts»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-10-historia"
TITULO = "Viaje por los desiertos del mundo"
VOZ = "ef_dora"
VELOCIDAD = 0.95
MUSICA = 54

W, H = 1920, 1080
rng = np.random.default_rng(1210)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 520), rng.uniform(1.5, 4), rng.uniform(0, 6)) for _ in range(70)]
GRANOS = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(2, 5), rng.uniform(0.5, 1.5)) for _ in range(60)]
FLORES = sorted([(rng.uniform(-60, 1980), rng.uniform(650, 900), int(rng.integers(0, 4)), rng.uniform(0, 1))
                 for _ in range(150)], key=lambda f: f[1])
ENJAMBRE = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 6.28), rng.uniform(0.6, 1.4)) for _ in range(260)]
GENTE = [(i % 25, i // 25) for i in range(25 * 9)]


# ================= piezas comunes =================
def cielo(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def sol(x, y, r, col="#ffe066", halo="#fff3b0"):
    return (f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * 2.2:.0f}' fill='{halo}' opacity='0.35'/>"
            f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")


def estrellas(t, op=1.0, hasta=520):
    s = []
    for x, y, r, f in ESTRELLAS:
        if y < hasta:
            a = op * (0.55 + 0.45 * math.sin(t * 2 + f))
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fffbe0' opacity='{a:.2f}'/>")
    return "".join(s)


def destellos(cx, cy, k, n=10, r=220, col="#fff6a8"):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for i in range(n):
        a = i / n * 2 * math.pi
        d = r * (0.4 + 0.6 * k)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        e = 18 * (1 - k) + 6
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def nube(x, y, sc, col="#ffffff", op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def qb(p0, p1, p2, f):
    return ((1 - f) ** 2 * p0[0] + 2 * (1 - f) * f * p1[0] + f * f * p2[0],
            (1 - f) ** 2 * p0[1] + 2 * (1 - f) * f * p1[1] + f * f * p2[1])


def duna(x0, base, ancho, alto, col, sombra, cresta=0.62, lw=LW):
    """Duna en media luna vista de lado: ladera suave a barlovento (izquierda) y cara de avalancha empinada."""
    cx, top = x0 + ancho * cresta, base - alto
    x1 = x0 + ancho
    return (f"<path d='M{x0:.0f} {base:.0f} Q{x0 + ancho * 0.36:.0f} {base - alto * 0.92:.0f} {cx:.0f} {top:.0f} "
            f"Q{cx + ancho * 0.13:.0f} {base - alto * 0.5:.0f} {x1:.0f} {base:.0f} Z' fill='{col}'/>"
            f"<path d='M{cx:.0f} {top:.0f} Q{cx + ancho * 0.13:.0f} {base - alto * 0.5:.0f} {x1:.0f} {base:.0f} "
            f"L{cx + ancho * 0.02:.0f} {base:.0f} Q{cx - ancho * 0.02:.0f} {base - alto * 0.5:.0f} {cx:.0f} {top:.0f} Z' fill='{sombra}'/>"
            f"<path d='M{x0:.0f} {base:.0f} Q{x0 + ancho * 0.36:.0f} {base - alto * 0.92:.0f} {cx:.0f} {top:.0f} "
            f"Q{cx + ancho * 0.13:.0f} {base - alto * 0.5:.0f} {x1:.0f} {base:.0f}' fill='none' stroke='{INK}' stroke-width='{lw}' stroke-linejoin='round'/>")


def cara_avalancha(x0, base, ancho, alto, cresta=0.62):
    cx, top = x0 + ancho * cresta, base - alto
    return (cx, top), (cx + ancho * 0.13, base - alto * 0.5), (x0 + ancho, base)


def avalancha(p0, p1, p2, t, k, col="#ffe2a3"):
    """Lengua de arena que baja por la cara de la duna (k de 0 a 1) con granitos."""
    if k <= 0:
        return ""
    n = 16
    pts = [qb(p0, p1, p2, k * i / n) for i in range(n + 1)]
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    s = [f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='46' stroke-linecap='round' opacity='0.9'/>",
         f"<path d='{d}' fill='none' stroke='{col}' stroke-width='34' stroke-linecap='round'/>"]
    for i in range(14):
        f = ((t * 0.8 + i / 14) % 1) * k
        x, y = qb(p0, p1, p2, f)
        s.append(f"<circle cx='{x + 18 * math.sin(i * 2.3 + t * 3):.0f}' cy='{y - 10 - 8 * math.sin(i):.0f}' r='{4 + i % 3}' fill='#fff3cf' stroke='{INK}' stroke-width='2'/>")
    return "".join(s)


def ondas(cx, cy, t, k, n=4, rmax=900, col="#ffffff", ancho=10, periodo=1.4):
    if k <= 0:
        return ""
    s = []
    for i in range(n):
        f = ((t / periodo) + i / n) % 1
        r = 40 + f * rmax
        s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}' fill='none' stroke='{col}' stroke-width='{ancho * (1 - f) + 2:.1f}' opacity='{k * (1 - f) * 0.8:.2f}'/>")
    return "".join(s)


def nota(x, y, s, op, col="#fff3b0"):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M10 -50 L10 0' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
            f"<path d='M10 -50 L10 0' stroke='{col}' stroke-width='5' stroke-linecap='round'/>"
            f"<path d='M10 -52 Q34 -40 30 -18' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
            f"<ellipse cx='0' cy='2' rx='16' ry='12' transform='rotate(-20)' fill='{col}' stroke='{INK}' stroke-width='5'/></g>")


def pinchito(x, y, s, t, ang=0.0, guino=False, susto=0.0, mira=0.0, gotas=0.0, sombra=True):
    """Pinchito: cactus redondo en su maceta, con hélice en la cabeza, una flor rosa y bracitos."""
    parp = 0.12 if (t % 3.9) < 0.13 or guino else 1.0
    hel = abs(math.cos(t * 16))
    br = 14 * math.sin(t * 5)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    # hélice
    g.append(f"<rect x='-7' y='-176' width='14' height='46' rx='5' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='0' cy='-178' rx='{12 + 98 * hel:.0f}' ry='13' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-178' r='11' fill='#e8382f' stroke='{INK}' stroke-width='5'/>")
    # bracitos
    for lado in (-1, 1):
        d = f"M{70 * lado} -20 Q{118 * lado} -26 {116 * lado} {-70 - br * lado:.0f}"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='40' stroke-linecap='round'/>")
        g.append(f"<path d='{d}' fill='none' stroke='#4fb04d' stroke-width='26' stroke-linecap='round'/>")
    # cuerpo
    g.append(f"<ellipse cx='0' cy='-38' rx='80' ry='94' fill='#5cbf5a' stroke='{INK}' stroke-width='{LW}'/>")
    for rx in (-44, 0, 44):
        g.append(f"<path d='M{rx * 0.4:.0f} -126 Q{rx * 1.25:.0f} -38 {rx * 0.4:.0f} 50' fill='none' stroke='#3f9a45' stroke-width='7' stroke-linecap='round'/>")
    for px, py in ((-60, -80), (-66, -10), (60, -86), (66, -6), (-30, 30), (32, 30), (0, -118)):
        g.append(f"<path d='M{px} {py} l-9 -8 M{px} {py} l9 -8' stroke='#fff6d8' stroke-width='4' stroke-linecap='round'/>")
    # flor
    for i in range(5):
        a = i * 72 + t * 20
        g.append(f"<ellipse cx='{48 + 15 * math.cos(math.radians(a)):.1f}' cy='{-118 + 15 * math.sin(math.radians(a)):.1f}' rx='13' ry='13' fill='#ff6fae' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<circle cx='48' cy='-118' r='9' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    # cara
    ojo_r = 1 + 0.25 * susto
    for ex in (-28, 28):
        g.append(f"<ellipse cx='{ex}' cy='-58' rx='{19 * ojo_r:.1f}' ry='{23 * ojo_r * parp:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        if parp > 0.5:
            g.append(f"<circle cx='{ex + 6 * mira:.1f}' cy='-55' r='{10 * (1 - 0.3 * susto):.1f}' fill='{INK}'/><circle cx='{ex + 6 * mira - 3:.1f}' cy='-60' r='4' fill='#fff'/>")
    g.append(f"<circle cx='-52' cy='-22' r='11' fill='#ff8fa3' opacity='0.7'/><circle cx='52' cy='-22' r='11' fill='#ff8fa3' opacity='0.7'/>")
    if susto > 0.3:
        g.append(f"<ellipse cx='0' cy='-14' rx='13' ry='{9 + 8 * susto:.0f}' fill='#7a2a2a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-20 -20 Q0 0 20 -20' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    if gotas > 0:
        for gx, gy in ((-50, -100), (10, -130), (60, -60), (-62, -40), (40, 10)):
            g.append(f"<path transform='translate({gx},{gy}) scale({gotas:.2f})' d='M0 -14 Q10 0 0 8 Q-10 0 0 -14 Z' fill='#bfe9ff' stroke='{INK}' stroke-width='3'/>")
    # maceta
    g.append(f"<path d='M-66 52 L66 52 L52 148 L-52 148 Z' fill='#d9744a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-80' y='32' width='160' height='34' rx='9' fill='#ee8a5c' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-40 100 L40 100' stroke='#b85a36' stroke-width='8' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def suelo(y, col, sombra=None):
    return (f"<path d='M-200 {y} Q300 {y - 25} 700 {y} T1500 {y - 5} T2200 {y} L2200 1300 L-200 1300 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            + (f"<path d='M-200 {y + 110} Q400 {y + 85} 900 {y + 110} T2200 {y + 105} L2200 1300 L-200 1300 Z' fill='{sombra}'/>" if sombra else ""))


def granos_viento(t, op=0.8, y0=300, y1=900, vel=900):
    s = []
    for fx, fy, r, v in GRANOS:
        x = (fx * 2200 + t * vel * v) % 2200 - 140
        y = lerp(y0, y1, fy) + 14 * math.sin(t * 3 + fx * 9)
        s.append(f"<path d='M{x:.0f} {y:.0f} l{-28 * v:.0f} 0' stroke='#fff3cf' stroke-width='{r * 0.8:.1f}' stroke-linecap='round' opacity='{op * 0.6:.2f}'/>")
    return "".join(s)


def camello(x, y, s, t, fase=0.0):
    """Dromedario visto de lado (una joroba), caminando."""
    p = 12 * math.sin(t * 4 + fase)
    col = "#c98a4b"
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"
            + "".join(f"<path d='M{lx} -10 L{lx + p * (1 if i % 2 else -1):.0f} 80' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
                      f"<path d='M{lx} -10 L{lx + p * (1 if i % 2 else -1):.0f} 80' stroke='{col}' stroke-width='12' stroke-linecap='round'/>"
                      for i, lx in enumerate((-60, -40, 40, 60)))
            + f"<path d='M-90 -10 Q-95 -60 -40 -70 Q-10 -140 30 -70 Q80 -60 90 -20 Q80 10 0 10 Q-80 10 -90 -10 Z' fill='{col}' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
            f"<path d='M80 -40 Q110 -70 112 -120 L140 -128 Q150 -110 128 -100 Q120 -60 92 -18 Z' fill='{col}' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
            f"<circle cx='128' cy='-117' r='4' fill='{INK}'/>"
            f"<path d='M-90 -20 Q-110 0 -104 30' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/></g>")


# ================= capítulo 0: gancho =================
def esc_intro(t, dur, m):
    s = [cielo("ci0", "#ffb36b", "#ffe9b0"), sol(1500, 300, 90)]
    s.append(nube((t * 25) % 2300 - 300, 160, 1.1, "#fff4e0"))
    s.append(nube((t * 18 + 1100) % 2300 - 300, 230, 0.8, "#fff4e0"))
    s.append(duna(-300, 820, 1200, 260, "#f2b86a", "#d9974e", 0.55, 6))
    s.append(duna(1400, 830, 900, 230, "#f2b86a", "#d9974e", 0.5, 6))
    # la gran duna que canta
    x0, base, an, al = 700, 900, 1250, 470
    s.append(duna(x0, base, an, al, "#ffc978", "#e09a4a"))
    p0, p1, p2 = cara_avalancha(x0, base, an, al)
    k = ((t + 1.2) % 4.5) / 3.0
    s.append(avalancha(p0, p1, p2, t, clamp(k)))
    s.append(ondas(1480, 640, t, 1.0, 4, 750, "#fff6d8", 12, 1.2))
    for i in range(4):
        f = ((t * 0.5 + i / 4) % 1)
        s.append(nota(1300 + 160 * i + 40 * math.sin(t + i), 560 - f * 260, 1.0 + 0.2 * (i % 2), (1 - f) * 0.95))
    s.append(suelo(905, "#f5c983", "#e3ad62"))
    s.append(granos_viento(t, 0.7))
    # Pinchito: ya en pantalla desde el fotograma 0, vuela hacia la duna y al final despega
    sale = seg(t, m[3], dur)
    px = lerp(260, 560, seg(t, 0, 2.8)) + lerp(0, 1500, sale)
    py = 500 + 22 * math.sin(t * 2.4) - lerp(0, 220, sale)
    s.append(pinchito(px, py, 0.95, t, ang=6 * math.sin(t * 1.8) + 12 * sale, guino=(m[2] + 1.5 < t < m[2] + 1.9),
                      mira=1.0, susto=0.6 * seg(t, 0.3, 1.0) * (1 - seg(t, 3.0, 3.6))))
    return "".join(s)


# ================= capítulo 1: las dunas que cantan =================
def esc_dunas(t, dur, m):
    s = [cielo("ci1", "#7fc8f0", "#ffe7b8"), sol(300, 210, 70)]
    z = lerp(1.0, 0.55, seg(t, m[4] - 0.2, m[4] + 2.2))
    cx_z, cy_z = 1250, 900
    mundo = []
    mundo.append(duna(-1500, 860, 1400, 300, "#f0b366", "#d4914a", 0.55, 7))
    mundo.append(duna(2050, 880, 1300, 330, "#f0b366", "#d4914a", 0.55, 7))
    # caravana lejana (se ve al alejar la cámara)
    for i in range(3):
        mundo.append(camello(-760 + i * 190, 800, 0.9, t, i))
    oye = seg(t, m[4] + 1.6, m[4] + 2.4)
    if oye > 0:
        mundo.append(destellos(-570, 640, seg(t, m[4] + 1.6, m[4] + 3.4), 10, 260, "#ffffff"))
    x0, base, an, al = 520, 900, 1300, 440
    canta = seg(t, m[2] + 0.6, m[2] + 1.6)
    jit = 3 * math.sin(t * 60) * canta
    mundo.append(f"<g transform='translate({jit:.1f},0)'>" + duna(x0, base, an, al, "#ffc978", "#e09a4a"))
    p0, p1, p2 = cara_avalancha(x0, base, an, al)
    # la arena se acumula en la cresta (frases 0-1)
    lab = seg(t, 0.5, m[1] + 1.5)
    if lab > 0:
        mundo.append(f"<path d='M{p0[0] - 60:.0f} {p0[1] + 18:.0f} Q{p0[0]:.0f} {p0[1] - 34 * lab:.0f} {p0[0] + 50:.0f} {p0[1] + 22:.0f} Z' "
                     f"fill='#ffd88f' stroke='{INK}' stroke-width='6'/>")
    ava = seg(t, m[1] + 1.6, m[2] + 1.4)
    mundo.append(avalancha(p0, p1, p2, t, ava))
    mundo.append("</g>")
    mundo.append(f"<path d='M-2200 905 Q-1200 880 -200 905 T1800 900 T3800 905 L3800 1800 L-2200 1800 Z' fill='#f5c983' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M-2200 1015 Q-800 990 600 1015 T3800 1010 L3800 1800 L-2200 1800 Z' fill='#e3ad62'/>")
    # ondas de sonido: primero pequeñas, al alejarse llegan muy lejos
    mundo.append(ondas(1450, 640, t, canta, 5, lerp(700, 2400, seg(t, m[4], m[4] + 2.0)), "#fff6d8", 14, 1.2))
    s.append(f"<g transform='translate({cx_z},{cy_z}) scale({z:.4f}) translate({-cx_z},{-cy_z})'>" + "".join(mundo) + "</g>")
    # notas musicales (frase 3: tambor / avioneta)
    nk = seg(t, m[3] - 0.3, m[3] + 0.6) * (1 - seg(t, m[4] + 0.5, m[4] + 1.5))
    for i in range(6):
        f = ((t * 0.45 + i / 6) % 1)
        s.append(nota(1050 + 140 * i + 30 * math.sin(t + i), 640 - f * 300, 1.1, nk * (1 - f)))
    # viento (frase 1)
    s.append(granos_viento(t, seg(t, 0.2, 1.2) * (1 - 0.6 * canta), 380, 860, 1000))
    if t < m[4] + 3:
        px = lerp(-200, 330, seg(t, 0, 2.4)); py = 470 + 18 * math.sin(t * 2)
        vib = 6 * math.sin(t * 50) * canta * (1 - seg(t, m[4], m[4] + 1))
        s.append(f"<g opacity='{1 - seg(t, m[4] + 0.5, m[4] + 2):.2f}'>"
                 + pinchito(px + vib, py, 0.8, t, ang=5 * math.sin(t * 1.5), susto=canta * (1 - seg(t, m[3], m[3] + 1.2)), mira=1.0) + "</g>")
    if t > m[4] + 1.2:
        a = seg(t, m[4] + 1.2, m[4] + 2.2)
        s.append(f"<g opacity='{a:.2f}'>" + pinchito(lerp(1000, 1060, a), 520 + 15 * math.sin(t * 2), 0.5, t, mira=-1.0) + "</g>")
    return "".join(s)


# ================= capítulo 2: el fénec =================
def fenec(x, y, s, t, calor=0.0, gira=0.0, salto=0.0, guino=False):
    """Fénec sentado de frente: orejas enormes, cara pequeña, cola con la punta negra."""
    parp = 0.12 if (t % 3.4) < 0.13 or guino else 1.0
    col, claro, rosa = "#efcf98", "#fbf0dc", mix("#f4a7a0", "#ff5a3a", calor)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f}) rotate({salto * 18:.1f})'>"]
    cola = 8 * math.sin(t * 2)
    g.append(f"<g transform='rotate({cola:.1f} 60 -30)'><ellipse cx='140' cy='-45' rx='110' ry='40' transform='rotate(-22 140 -45)' fill='#e2b878' stroke='{INK}' stroke-width='{LW}'/>"
             f"<ellipse cx='232' cy='-84' rx='30' ry='24' transform='rotate(-22 232 -84)' fill='#3a2a22' stroke='{INK}' stroke-width='6'/></g>")
    g.append(f"<path d='M-78 0 Q-100 -120 -46 -196 L46 -196 Q100 -120 78 0 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-40 -10 Q-52 -110 0 -180 Q52 -110 40 -10 Z' fill='{claro}'/>")
    for lx in (-44, 14):
        g.append(f"<rect x='{lx}' y='-96' width='30' height='92' rx='14' fill='{col}' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<ellipse cx='{lx + 15}' cy='-4' rx='22' ry='12' fill='{claro}' stroke='{INK}' stroke-width='6'/>")
    # orejas
    for lado in (-1, 1):
        ga = gira * 14 * lado
        g.append(f"<g transform='rotate({ga:.1f} {40 * lado} -300)'>"
                 f"<path d='M{-58 * lado} -296 L{-150 * lado} -520 L{-6 * lado} -322 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M{-56 * lado} -310 L{-132 * lado} -488 L{-22 * lado} -330 Z' fill='{rosa}'/>"
                 "</g>")
    g.append(f"<ellipse cx='0' cy='-252' rx='86' ry='70' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='0' cy='-212' rx='52' ry='34' fill='{claro}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='0' cy='-226' rx='14' ry='10' fill='{INK}'/>")
    g.append(f"<path d='M-16 -204 Q0 -192 16 -204' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    for ex in (-36, 36):
        g.append(f"<ellipse cx='{ex}' cy='-264' rx='17' ry='{20 * parp:.1f}' fill='#2a1a14'/>")
        if parp > 0.5:
            g.append(f"<circle cx='{ex - 5}' cy='-271' r='6' fill='#fff'/>")
    g.append("</g>")
    return "".join(g)


def ondas_calor(x, y, t, k):
    if k <= 0:
        return ""
    s = []
    for i in range(3):
        f = ((t * 0.7 + i / 3) % 1)
        yy = y - f * 160
        d = f"M{x - 20 + i * 20} {yy + 60:.0f} q15 -15 0 -30 q-15 -15 0 -30"
        s.append(f"<path d='{d}' fill='none' stroke='#ff6a3d' stroke-width='9' stroke-linecap='round' opacity='{k * (1 - f):.2f}'/>")
    return "".join(s)


def larva(x, y, s, t):
    w = 6 * math.sin(t * 6)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            + "".join(f"<circle cx='{-36 + i * 18}' cy='{w * math.sin(i):.0f}' r='{12 + (2 if i == 4 else 0)}' fill='#f6e8c8' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + f"<circle cx='40' cy='-3' r='3' fill='{INK}'/></g>")


def esc_fenec(t, dur, m):
    s = [cielo("ci2", "#c47ab8", "#ffc98a"), sol(1600, 560, 80, "#ffb347")]
    s.append(estrellas(t, 0.5, 260))
    s.append(duna(-200, 760, 1100, 200, "#e8a55e", "#c98448", 0.55, 6))
    s.append(duna(1000, 770, 1200, 180, "#e8a55e", "#c98448", 0.5, 6))
    fx, fb, fs = 1180, 905, 0.92
    asoma = seg(t, 0.3, m[1] - 0.2)
    salta = seg(t, m[1] + 0.2, m[1] + 1.1)
    calor = seg(t, m[3], m[3] + 1.2) * (1 - seg(t, m[4] - 0.2, m[4] + 0.6))
    oye = seg(t, m[4] + 0.2, m[4] + 1.0)
    cava = seg(t, m[4] + 2.6, m[4] + 3.2)
    if salta <= 0:   # detrás de la duna delantera
        s.append(fenec(fx, lerp(fb + 520, fb + 30, asoma) + 8 * math.sin(t * 3), fs, t))
    s.append(duna(700, 905, 1000, 190, "#f2b86a", "#d9974e", 0.5))
    s.append(suelo(905, "#f5c983", "#e3ad62"))
    if salta > 0:
        yy = lerp(fb + 30, fb, salta) - 160 * math.sin(math.pi * salta)
        s.append(fenec(fx - 60 * cava, yy + 20 * cava, fs, t, calor=calor, gira=oye * (1 - cava), salto=-0.6 * cava))
    # regla junto a la oreja (frase 2)
    rk = seg(t, m[2], m[2] + 0.6) * (1 - seg(t, m[3] - 0.2, m[3] + 0.4))
    if rk > 0:
        rx = fx + 175
        s.append(f"<g opacity='{rk:.2f}'><rect x='{rx}' y='{fb - 485}' width='44' height='210' rx='6' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
                 + "".join(f"<line x1='{rx}' y1='{fb - 470 + i * 20}' x2='{rx + (22 if i % 5 == 0 else 12)}' y2='{fb - 470 + i * 20}' stroke='{INK}' stroke-width='4'/>" for i in range(10))
                 + "</g>")
        s.append(destellos(fx + 110, fb - 400, seg(t, m[2] + 0.2, m[2] + 1.6), 10, 200))
    # calor que sale por las orejas (frase 3)
    s.append(ondas_calor(fx - 125, fb - 470, t, calor))
    s.append(ondas_calor(fx + 125, fb - 470, t + 0.4, calor))
    # presa bajo la arena (frase 4)
    corte = seg(t, m[4] - 0.3, m[4] + 0.5) * (1 - seg(t, m[5] + 0.5, m[5] + 1.2))
    if corte > 0:
        lx = 760
        s.append(f"<g opacity='{corte:.2f}'><path d='M560 925 L960 925 L940 1060 L580 1060 Z' fill='#b9814a' stroke='{INK}' stroke-width='7'/>"
                 + "".join(f"<circle cx='{600 + (i * 53) % 330}' cy='{950 + (i * 37) % 90}' r='5' fill='#8f5f34'/>" for i in range(14))
                 + larva(lx + 40 * math.sin(t), 990, 1.2, t) + "</g>")
        s.append(ondas(lx, 990, t, corte * (1 - cava), 3, 260, "#fff6d8", 8, 1.0))
    if cava > 0:
        for i in range(10):
            f = ((t * 1.6 + i / 10) % 1)
            s.append(f"<circle cx='{fx - 160 - f * 220 * (1 + i % 3 * 0.3):.0f}' cy='{fb - 40 - 180 * math.sin(math.pi * f):.0f}' r='{6 + i % 4}' fill='#ffd88f' stroke='{INK}' stroke-width='3' opacity='{cava * (1 - f):.2f}'/>")
    s.append(pinchito(330 + 20 * math.sin(t * 0.7), 470 + 16 * math.sin(t * 2), 0.62, t, mira=1.0,
                      susto=0.5 * seg(t, m[0] + 1.5, m[0] + 2.2) * (1 - seg(t, m[1] + 1, m[1] + 2))))
    return "".join(s)


# ================= capítulo 3: el escarabajo que bebe niebla =================
def escarabajo(x, y, s, t, pino=0.0, andar=0.0, gotas=0.0, bebe=0.0):
    """Escarabajo del Namib de lado: caparazón negro abombado y patas largas. pino=1: cabeza abajo."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f}) rotate({32 * pino:.1f})'>"]
    for i, bx in enumerate((-30, 10, 50)):
        p = 10 * math.sin(t * 10 + i * 2) * andar
        largo = 1 + 0.5 * pino * (1 if i == 0 else 0.4 if i == 1 else -0.2)
        kx, ky = bx - 20 + p, 30 * largo
        g.append(f"<path d='M{bx} 10 L{kx:.0f} {ky:.0f} L{kx - 18 + p:.0f} {44 * largo + 10:.0f}' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='-10' rx='62' ry='38' fill='#1d1d26' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-50 -26 Q0 -50 50 -26' fill='none' stroke='#5a5a72' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M-56 -8 Q0 -30 56 -8' fill='none' stroke='#3a3a4a' stroke-width='4'/>")
    g.append(f"<ellipse cx='66' cy='-2' rx='22' ry='20' fill='#26263a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='92' cy='4' r='15' fill='#26263a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M100 -6 Q116 -26 126 -24 M98 -8 Q106 -30 116 -34' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append(f"<circle cx='97' cy='0' r='6' fill='#fff'/><circle cx='99' cy='0' r='3' fill='{INK}'/>")
    if bebe > 0:
        g.append(f"<path d='M98 12 Q104 18 110 12' fill='none' stroke='#fff' stroke-width='3' stroke-linecap='round'/>")
    # gotitas de niebla que se forman y resbalan hacia la boca
    if gotas > 0:
        for i in range(7):
            u0 = -50 + i * 15
            f = ((t * 0.35 + i / 7) % 1)
            crece = clamp(f * 3)
            u = u0 + (110 - u0) * clamp((f - 0.35) / 0.65) if f > 0.35 else u0
            ang = math.pi * (0.5 + (u / 140))
            gx = clamp(u, -60, 110)
            gy = -10 - 38 * math.sqrt(max(0, 1 - (min(gx, 60) / 62) ** 2)) - 4 if gx < 62 else -10 + (gx - 62) * 0.5
            r = (4 + 5 * crece) * gotas
            g.append(f"<circle cx='{gx:.0f}' cy='{gy:.0f}' r='{r:.1f}' fill='#cfefff' stroke='#ffffff' stroke-width='2' opacity='{0.95 * (1 - clamp((f - 0.9) * 10)):.2f}'/>")
    g.append("</g>")
    return "".join(g)


def niebla(t, k, y0=300, n=7):
    if k <= 0:
        return ""
    s = []
    for i in range(n):
        x = (t * (60 + i * 8) + i * 420) % 2600 - 500
        y = y0 + i * 80
        s.append(f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='{320 + i * 30}' ry='{50 + i * 6}' fill='#e8f2ff' opacity='{0.22 * k:.2f}'/>")
    return "".join(s)


def tarta(x, y, r, k, op):
    if op <= 0:
        return ""
    a = 2 * math.pi * k / 3
    ex, ey = x + r * math.sin(a), y - r * math.cos(a)
    grande = 1 if a > math.pi else 0
    return (f"<g opacity='{op:.2f}'><circle cx='{x}' cy='{y}' r='{r}' fill='#2a3a5a' stroke='{INK}' stroke-width='8'/>"
            + (f"<path d='M{x} {y} L{x} {y - r} A{r} {r} 0 {grande} 1 {ex:.1f} {ey:.1f} Z' fill='#5ac8ff' stroke='{INK}' stroke-width='6'/>" if k > 0.01 else "")
            + f"<circle cx='{x}' cy='{y}' r='{r}' fill='none' stroke='{INK}' stroke-width='8'/></g>")


def esc_niebla(t, dur, m):
    s = [cielo("ci3", "#1b2550", "#5a6fa0"), estrellas(t, 0.7, 450)]
    s.append(f"<circle cx='1650' cy='180' r='60' fill='#fff7d6' stroke='{INK}' stroke-width='7'/>")
    s.append(duna(-300, 820, 1200, 230, "#a7816a", "#8a6956", 0.55, 6))
    s.append(duna(1350, 830, 900, 260, "#a7816a", "#8a6956", 0.5, 6))
    llega_niebla = seg(t, m[1], m[1] + 2.0)
    s.append(niebla(t, 0.4 + 0.6 * llega_niebla, 330))
    x0, base, an, al = 250, 905, 1400, 420
    s.append(duna(x0, base, an, al, "#c99a72", "#a87c5a"))
    s.append(suelo(905, "#d1a57c", "#b78c66"))
    # el escarabajo sube por la ladera (frase 2) y hace el pino en la cresta (frase 3)
    sube = seg(t, m[2] - 0.2, m[3] - 0.1)
    p0, p1 = (420, 870), (x0 + an * 0.62 - 30, base - al)
    bx, by = lerp(p0[0], p1[0], sube), lerp(p0[1], p1[1], ease(sube) ** 0.8) - 42
    pino = seg(t, m[3] + 0.3, m[3] + 1.4)
    gotas = seg(t, m[4] - 0.2, m[4] + 1.0)
    bebe = seg(t, m[4] + 2.0, m[4] + 2.5)
    pend = -math.degrees(math.atan2(p0[1] - p1[1], p1[0] - p0[0])) * 0.5 * (1 - pino) if sube < 1 else 0
    s.append(f"<g transform='rotate({pend:.1f} {bx:.0f} {by:.0f})'>"
             + escarabajo(bx, by, 1.7, t, pino=pino, andar=1.0 if 0 < sube < 1 else 0.0, gotas=gotas, bebe=bebe) + "</g>")
    if t < m[2] - 0.2:
        s.append(f"<g opacity='{seg(t, m[2] - 1.2, m[2] - 0.2):.2f}'>" + escarabajo(p0[0], p0[1] - 42, 1.7, t) + "</g>")
    s.append(destellos(bx, by, seg(t, m[3] + 1.2, m[3] + 2.6), 10, 220, "#ffffff"))
    # viento con niebla de cara al escarabajo
    s.append(niebla(t * 1.6, 0.5 * llega_niebla, 520, 4))
    # una tercera parte de su peso (frase 5)
    tk = seg(t, m[5], m[5] + 0.5) * (1 - seg(t, m[6] - 0.2, m[6] + 0.4))
    s.append(tarta(1500, 560, 120, seg(t, m[5] + 0.3, m[5] + 2.2), tk))
    sale = seg(t, m[6], dur)
    s.append(pinchito(lerp(300, -300, sale) + 15 * math.sin(t * 0.6), 470 + 14 * math.sin(t * 1.8) - 200 * sale, 0.6, t,
                      mira=1.0, gotas=seg(t, m[4], m[4] + 1.5)))
    return "".join(s)


# ================= capítulo 4: el desierto florido =================
def flor(x, y, s, tipo, t, k):
    if k <= 0:
        return ""
    pet = ["#e2348a", "#ffd23f", "#b48cff", "#ffffff"][tipo]
    cen = ["#ffd23f", "#e8862a", "#ffe98a", "#ffd23f"][tipo]
    sc = s * ease(k) * (1 + 0.15 * math.sin(math.pi * clamp(k * 1.3)))
    bal = 4 * math.sin(t * 2 + x * 0.01)
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.3f}) rotate({bal:.1f})'>",
         f"<path d='M0 0 L0 -46' stroke='{INK}' stroke-width='9'/><path d='M0 0 L0 -46' stroke='#4f9a3a' stroke-width='5'/>",
         f"<ellipse cx='-14' cy='-16' rx='12' ry='6' transform='rotate(-30 -14 -16)' fill='#5bb04a' stroke='{INK}' stroke-width='4'/>"]
    for i in range(5):
        a = math.radians(i * 72 - 90)
        g.append(f"<circle cx='{16 * math.cos(a):.1f}' cy='{-60 + 16 * math.sin(a):.1f}' r='14' fill='{pet}' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<circle cx='0' cy='-60' r='10' fill='{cen}' stroke='{INK}' stroke-width='4'/></g>")
    return "".join(g)


def esc_flores(t, dur, m):
    lluvia = seg(t, m[2], m[2] + 0.8) * (1 - seg(t, m[3] - 0.3, m[3] + 0.6))
    florece = seg(t, m[3] - 0.4, m[3] + 0.4)
    top = mix(mix("#8fd3f4", "#6b7a8f", lluvia), "#7fd0ff", florece)
    s = [cielo("ci4", top, mix("#ffe9c2", "#c9d3dc", lluvia)), sol(1580, 220, 75)]
    s.append(f"<path d='M-50 650 L180 480 L300 560 L470 400 L640 560 L820 450 L1000 590 L1230 430 L1420 560 L1600 470 L1800 580 L1980 500 L1980 700 L-50 700 Z' fill='#9a7fa8' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<path d='M410 455 L470 400 L530 455 L500 445 L470 462 L440 446 Z M1170 485 L1230 430 L1290 485 L1255 470 L1230 488 L1200 472 Z' fill='#ffffff' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    tierra = mix("#c8935a", "#b9925a", florece)
    s.append(f"<path d='M-100 640 Q500 620 960 640 T2100 635 L2100 1200 L-100 1200 Z' fill='{tierra}' stroke='{INK}' stroke-width='{LW}'/>")
    # grietas de tierra seca
    sec = 1 - florece
    for i in range(10):
        gx = 80 + i * 190; gy = 760 + (i * 47) % 120
        s.append(f"<path d='M{gx} {gy} l40 -14 l30 22 l46 -8 M{gx + 70} {gy + 8} l-6 34' fill='none' stroke='#8f6538' stroke-width='5' stroke-linecap='round' opacity='{0.8 * sec:.2f}'/>")
    # semillas dormidas bajo la arena (frase 1)
    sem = seg(t, m[1] + 0.8, m[1] + 1.6) * (1 - seg(t, m[3] - 0.5, m[3]))
    if sem > 0:
        s.append(f"<rect x='-20' y='840' width='1960' height='90' fill='#7a5230' opacity='{0.55 * sem:.2f}'/>")
        for i in range(18):
            sx = 60 + i * 105; sy = 885 + 14 * math.sin(i * 1.7)
            p = 1 + 0.12 * math.sin(t * 3 + i)
            s.append(f"<ellipse cx='{sx}' cy='{sy:.0f}' rx='{13 * p:.1f}' ry='{8 * p:.1f}' fill='#e0b070' stroke='{INK}' stroke-width='4' opacity='{sem:.2f}'/>")
    # nubes y lluvia (frase 2)
    nk = seg(t, m[2] - 0.6, m[2] + 0.6) * (1 - seg(t, m[3] + 0.2, m[3] + 1.6))
    if nk > 0:
        for i, (nx, ny, sc) in enumerate(((150, 140, 2.0), (700, 110, 2.3), (1250, 150, 2.0))):
            s.append(nube(nx + 20 * math.sin(t * 0.5 + i), ny + lerp(-260, 0, nk), sc, "#9aa6b8", nk))
    if lluvia > 0:
        for i in range(70):
            rx = (i * 97 + t * 160) % 2000 - 40
            ry = (i * 53 + t * 1300) % 600 + 260
            s.append(f"<path d='M{rx:.0f} {ry:.0f} l-10 34' stroke='#dff3ff' stroke-width='5' stroke-linecap='round' opacity='{0.8 * lluvia:.2f}'/>")
    # ¡flores! (frase 3): brotan desde el centro hacia fuera
    for fx, fy, tipo, u in FLORES:
        dist = abs(fx - 960) / 1100
        k = seg(t, m[3] - 0.2 + dist * 2.0 + u * 0.6, m[3] + 0.4 + dist * 2.0 + u * 0.6)
        k2 = seg(t, m[4] + u * 1.2, m[4] + 0.6 + u * 1.2)
        sc = lerp(0.6, 1.25, (fy - 650) / 250)
        s.append(flor(fx, fy, sc, tipo, t, k if u < 0.6 else k2))
    s.append(destellos(960, 600, seg(t, m[3] + 0.1, m[3] + 1.6), 16, 520, "#ffffff"))
    # mariposas
    if florece > 0:
        for i in range(4):
            bx = (t * 90 + i * 520) % 2100 - 100; by = 520 + 60 * math.sin(t * 1.5 + i * 2)
            a = 0.3 + 0.7 * abs(math.sin(t * 12 + i))
            col = ["#ff8a3d", "#5ac8ff", "#ffd23f", "#ff6fae"][i]
            s.append(f"<g transform='translate({bx:.0f},{by:.0f})' opacity='{florece:.2f}'><ellipse cx='-10' cy='0' rx='{14 * a:.1f}' ry='12' fill='{col}' stroke='{INK}' stroke-width='4'/>"
                     f"<ellipse cx='10' cy='0' rx='{14 * a:.1f}' ry='12' fill='{col}' stroke='{INK}' stroke-width='4'/><rect x='-3' y='-10' width='6' height='20' rx='3' fill='{INK}'/></g>")
    py = 450 + 16 * math.sin(t * 2)
    s.append(pinchito(400 + 30 * math.sin(t * 0.5), py, 0.7, t, mira=1.0, gotas=lluvia,
                      guino=(m[4] + 1.0 < t < m[4] + 1.4)))
    return "".join(s)


# ================= capítulo 5: la nube que come =================
def langosta(x, y, s, t, vuela=0.0, come=0.0, dirx=1):
    """Langosta del desierto de lado: cuerpo amarillo con manchas, patas traseras enormes, antenas cortas."""
    al = abs(math.sin(t * 22))
    boca = 3 * math.sin(t * 18) * come
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    if vuela > 0:
        g.append(f"<ellipse cx='-30' cy='{-30 - 30 * al:.0f}' rx='90' ry='{18 + 22 * al:.0f}' fill='#f3e6b0' fill-opacity='0.7' stroke='{INK}' stroke-width='5' opacity='{vuela:.2f}'/>")
    g.append(f"<path d='M-10 8 L-80 -46 L-120 28' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<path d='M-10 8 L-80 -46 L-120 28' fill='none' stroke='#d9a52a' stroke-width='15' stroke-linecap='round' stroke-linejoin='round'/>")
    for px in (-102, -92):
        g.append(f"<path d='M{px} {8 + (px + 102) * 2} l-10 -6' stroke='{INK}' stroke-width='4'/>")
    for lx in (20, 46):
        g.append(f"<path d='M{lx} 14 L{lx - 6} 40 L{lx - 16} 52' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<path d='M-130 0 Q-130 -18 -60 -18 L50 -22 Q70 0 50 18 L-60 16 Q-130 18 -130 0 Z' fill='#e8c23a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-110 -10 L-10 -16 M-110 6 L-10 8' stroke='#b08a22' stroke-width='5'/>")
    g.append(f"<path d='M-118 -16 Q-40 -40 40 -26 Q20 -10 -118 -4 Z' fill='#c9a24a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for i in range(4):
        g.append(f"<circle cx='{-90 + i * 30}' cy='-20' r='5' fill='#7a5a22'/>")
    g.append(f"<path d='M40 -26 Q86 -40 92 -4 Q96 22 70 {30 + boca:.0f} Q46 26 44 18 Z' fill='#f0cf48' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='74' cy='-10' rx='13' ry='16' fill='#5a3a22' stroke='{INK}' stroke-width='4'/><circle cx='70' cy='-15' r='4' fill='#fff'/>")
    g.append(f"<path d='M78 -30 Q96 -70 120 -76 M70 -32 Q80 -70 100 -86' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def mini(x, y, t, i, op):
    a = 0.4 + 0.6 * abs(math.sin(t * 20 + i))
    return (f"<g transform='translate({x:.0f},{y:.0f})' opacity='{op:.2f}'><ellipse cx='0' cy='0' rx='11' ry='4' fill='#3a2a14'/>"
            f"<ellipse cx='-2' cy='{-5 * a:.1f}' rx='9' ry='{5 * a:.1f}' fill='#5a4a2a' opacity='0.8'/></g>")


def persona(x, y, s, col):
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.2f})'><circle cx='0' cy='-30' r='9' fill='#f2c8a0' stroke='{INK}' stroke-width='3'/>"
            f"<path d='M-11 0 Q-12 -18 0 -19 Q12 -18 11 0 Z' fill='{col}' stroke='{INK}' stroke-width='3'/></g>")


def balanza(x, y, t, op, come):
    if op <= 0:
        return ""
    w = 3 * math.sin(t * 2)
    hoja = 1 - 0.85 * come
    return (f"<g transform='translate({x},{y}) scale(1.6)' opacity='{op:.2f}'>"
            f"<path d='M0 0 L0 -170' stroke='{INK}' stroke-width='16' stroke-linecap='round'/><path d='M0 0 L0 -170' stroke='#c9ced6' stroke-width='8' stroke-linecap='round'/>"
            f"<path d='M-60 0 L60 0 L40 -20 L-40 -20 Z' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>"
            f"<g transform='rotate({w:.1f} 0 -170)'>"
            f"<path d='M-230 -170 L230 -170' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
            f"<path d='M-230 -170 L-280 -80 M-230 -170 L-180 -80 M230 -170 L180 -80 M230 -170 L280 -80' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M-300 -80 Q-230 -40 -160 -80 Z' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M160 -80 Q230 -40 300 -80 Z' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>"
            + langosta(-230, -112, 0.45, t)
            + f"<g transform='translate(230,-88) scale({hoja:.2f})'><path d='M-50 0 Q-10 -70 50 -40 Q20 10 -50 0 Z' fill='#5bb04a' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-40 -4 Q0 -30 40 -36' fill='none' stroke='#3f8a35' stroke-width='4'/></g>"
            f"<circle cx='0' cy='-170' r='12' fill='#e8382f' stroke='{INK}' stroke-width='5'/></g></g>")


def esc_langostas(t, dur, m):
    oscuro = seg(t, m[0] + 1.0, m[1] + 1.0)
    s = [cielo("ci5", mix("#ffd68a", "#b88a5a", oscuro), mix("#fff0c8", "#d9b48a", oscuro)),
         sol(1650, 230, 70, mix("#ffe066", "#d9b860", oscuro))]
    s.append(duna(-200, 760, 1000, 160, "#e8b06a", "#cc904c", 0.55, 6))
    s.append(duna(900, 770, 1200, 150, "#e8b06a", "#cc904c", 0.5, 6))
    s.append(suelo(770, "#f2c27a", "#e0a95e"))
    # cultivos verdes en el oasis
    for i in range(12):
        cx = 120 + i * 155; cy = 880 + 10 * math.sin(i)
        k = 1 - 0.8 * seg(t, m[4] + i * 0.15, m[4] + 1.2 + i * 0.15)
        s.append(f"<g transform='translate({cx},{cy}) scale({0.4 + 0.6 * k:.2f})'><path d='M0 0 Q-40 -50 -10 -90 Q0 -40 0 0 Z M0 0 Q40 -60 14 -100 Q2 -50 0 0 Z' fill='#5bb04a' stroke='{INK}' stroke-width='6'/></g>")
    # la nube oscura que llega del horizonte (frases 0-1)
    llega = seg(t, 0.4, m[1] + 1.5)
    cxn, cyn = lerp(1500, 960, llega), lerp(560, 520, llega)
    rx, ry = lerp(120, 1300, llega), lerp(40, 420, llega)
    junta = seg(t, m[3] - 0.2, m[3] + 0.8) * (1 - seg(t, m[5] - 0.3, m[5] + 0.5))
    cerca = seg(t, m[2] - 0.4, m[2] + 0.4) * (1 - seg(t, m[3] - 0.3, m[3] + 0.3))
    op_nube = 1 - 0.75 * cerca
    if junta > 0:   # el enjambre se agrupa a la izquierda para compararlo con la multitud
        cxn, cyn = lerp(cxn, 620, junta), lerp(cyn, 560, junta)
        rx, ry = lerp(rx, 360, junta), lerp(ry, 230, junta)
    vete = seg(t, m[5], dur)
    cxn += vete * 1600; rx = lerp(rx, 900, vete); ry = lerp(ry, 260, vete)
    s.append(f"<ellipse cx='{cxn:.0f}' cy='{cyn:.0f}' rx='{rx:.0f}' ry='{ry:.0f}' fill='#4a3820' opacity='{0.22 * op_nube:.2f}'/>")
    for i, (u, v, f, sp) in enumerate(ENJAMBRE):
        x = cxn + rx * (u + 0.08 * math.sin(t * 2 * sp + f))
        y = cyn + ry * (v * math.sqrt(max(0, 1 - u * u)) + 0.1 * math.cos(t * 3 * sp + f))
        s.append(mini(x, y, t, i, op_nube * clamp(llega * 3)))
    # una langosta de cerca come su propio peso (frase 2)
    if cerca > 0:
        s.append(balanza(960, 830, t, cerca, seg(t, m[2] + 0.8, m[3] - 0.4)))
    # un km² de enjambre (frase 3): marco cuadrado
    if junta > 0:
        k = seg(t, m[3], m[3] + 0.6)
        s.append(f"<rect x='{620 - 330}' y='{560 - 220}' width='660' height='440' rx='20' fill='none' stroke='#ffffff' stroke-width='10' stroke-dasharray='30 18' opacity='{junta * k:.2f}'/>")
        s.append(destellos(620, 560, seg(t, m[3] + 0.2, m[3] + 1.6), 12, 380, "#ffffff"))
    # la multitud: 35.000 personas (frase 4)
    gk = seg(t, m[4] - 0.2, m[4] + 0.2) * (1 - seg(t, m[5] - 0.3, m[5] + 0.4))
    if gk > 0:
        cols = ["#e8382f", "#3a8dff", "#4fd36b", "#ffd23f", "#c77dff", "#ff8a3d"]
        s.append(f"<rect x='1000' y='340' width='800' height='450' rx='24' fill='#fff6e0' stroke='{INK}' stroke-width='8' opacity='{0.85 * gk:.2f}'/>")
        for j, (cx_, cy_) in enumerate(GENTE):
            ap = seg(t, m[4] + 0.1 + (cy_ * 25 + cx_) * 0.006, m[4] + 0.4 + (cy_ * 25 + cx_) * 0.006)
            if ap > 0:
                s.append(f"<g opacity='{gk * ap:.2f}'>" + persona(1040 + cx_ * 30, 395 + cy_ * 46 + 30, 0.95, cols[(j * 7) % 6]) + "</g>")
    if cerca <= 0.01 and junta < 0.5 and gk <= 0 and t > m[1]:
        # algunas langostas grandes cruzan cerca de la cámara
        for i in range(3):
            lx = (t * 520 + i * 800) % 2600 - 300
            s.append(langosta(lx, 420 + i * 150 + 30 * math.sin(t * 3 + i), 0.75, t + i, vuela=1.0) )
    s.append(pinchito(lerp(250, 150, junta) + 10 * math.sin(t * 0.8), 520 + 12 * math.sin(t * 2), 0.6, t, mira=1.0,
                      susto=seg(t, m[0] + 1.5, m[1] + 0.5) * (1 - seg(t, m[2], m[2] + 1)) + 0.9 * seg(t, m[4], m[4] + 0.6) * (1 - seg(t, m[5], m[5] + 1))))
    return "".join(s)


# ================= despedida =================
def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def cactus_sil(x, y, s, col):
    return (f"<g transform='translate({x},{y}) scale({s})'><path d='M-18 0 L-18 -160 Q0 -180 18 -160 L18 0 Z M-18 -70 L-50 -70 L-50 -120 Q-36 -132 -26 -120 L-26 -88 L-18 -88 Z "
            f"M18 -90 L48 -90 L48 -140 Q36 -152 26 -140 L26 -106 L18 -106 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def esc_final(t, dur, m):
    s = [cielo("ci6", "#ff8a6b", "#ffe0a8"),
         f"<circle cx='1480' cy='{lerp(820, 700, seg(t, 0, 4)):.0f}' r='110' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>"]
    s.append(duna(-200, 840, 1200, 240, "#d9885e", "#b86e4a", 0.55, 6))
    s.append(duna(1000, 850, 1100, 220, "#d9885e", "#b86e4a", 0.5, 6))
    s.append(cactus_sil(1720, 880, 1.2, "#7a4a46"))
    s.append(cactus_sil(160, 880, 0.9, "#7a4a46"))
    s.append(f"<path d='M-100 900 Q300 870 700 900 T1500 895 T2100 900 L2100 1200 L-100 1200 Z' fill='#c97a52' stroke='{INK}' stroke-width='{LW}'/>")
    llega = seg(t, 0, 2.4)
    lx = lerp(-250, 470, llega) + lerp(0, -40, seg(t, m[1] - 0.5, m[1] + 1.0)); ly = 520 + 20 * math.sin(t * 2)
    s.append(pinchito(lx, ly, 0.85, t, ang=5 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=1.0))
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
    {"titulo": "¿Dunas que cantan?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que en el desierto hay dunas que cantan… y que se oyen a diez kilómetros?",
                "Hoy cruzamos los desiertos con Pinchito, un cactus volador.",
                "Y no te pierdas la última parada: ¡una nube que se come la comida de miles de personas!",
                "¡Suscríbete y despegamos!"]},
    {"titulo": "1. Las dunas que cantan", "escena": esc_dunas, "tarjeta": "CAPÍTULO 1 · LAS DUNAS QUE CANTAN",
     "frases": ["Primera parada: el desierto del Sáhara, en Marruecos, entre dunas enormes con forma de media luna.",
                "El viento amontona arena en la cima, hasta que… ¡se derrumba!",
                "La arena resbala ladera abajo y, de repente, la duna entera empieza a zumbar.",
                "Suena como un tambor gigante, o como una avioneta que pasa volando bajito.",
                "Ese canto puede llegar a ciento cinco decibelios… ¡y oírse a diez kilómetros de distancia!",
                "Y solo pasa en unos pocos lugares del mundo."],
     "grandes": {4: "10 km"}},
    {"titulo": "2. El zorro de las orejas gigantes", "escena": esc_fenec, "tarjeta": "CAPÍTULO 2 · OREJAS GIGANTES",
     "frases": ["Cae la tarde y, detrás de una duna, asoman dos orejas enormes.",
                "Es un fénec, un zorrito del desierto que pesa poco más de un kilo.",
                "Sus orejas miden hasta quince centímetros: en proporción a su cuerpo, son las más grandes de toda la familia de los perros y los lobos.",
                "Y no son solo para presumir: por ellas se escapa el calor, como por un radiador.",
                "Además, con ellas oye a sus presas moviéndose bajo la arena… ¡y a cavar!",
                "Y casi no necesita beber: saca el agua de lo que come."],
     "grandes": {2: "15 cm"}},
    {"titulo": "3. El escarabajo que bebe niebla", "escena": esc_niebla, "tarjeta": "CAPÍTULO 3 · BEBER NIEBLA",
     "frases": ["Volamos al sur de África, al desierto del Namib.",
                "En algunas zonas casi nunca llueve, pero a veces llega desde el mar una niebla espesa.",
                "Entonces, de noche, un escarabajo negro sube a lo alto de la duna…",
                "y se pone cabeza abajo, de cara al viento. ¡Hace el pino!",
                "Las gotitas de niebla se pegan a su espalda, se juntan y resbalan hasta su boca.",
                "Así, en una sola noche de niebla, puede beber casi un tercio de su peso en agua.",
                "Pero lo que nos espera en el desierto de Atacama es todavía más sorprendente…"],
     "grandes": {3: "¡CABEZA ABAJO!", 5: "1/3 DE SU PESO"}},
    {"titulo": "4. El desierto que se llena de flores", "escena": esc_flores, "tarjeta": "CAPÍTULO 4 · EL DESIERTO FLORIDO",
     "frases": ["Chile, desierto de Atacama. Aquí, un año normal, solo caen unos quince litros de lluvia por metro cuadrado.",
                "Todo parece muerto. Pero bajo la arena esperan millones de semillas y bulbos dormidos, a veces durante años.",
                "Y en dos mil veintiséis llegaron unas lluvias enormes…",
                "¡El desierto se cubrió de flores rosas, amarillas, lilas y moradas!",
                "Florecieron más de doscientas especies: la floración más grande en unos treinta años."],
     "grandes": {3: "¡FLORES!", 4: "+200 ESPECIES"}},
    {"titulo": "5. La nube que se lo come todo", "escena": esc_langostas, "tarjeta": "CAPÍTULO 5 · LA NUBE QUE COME",
     "frases": ["Última parada: los desiertos del norte de África. En el horizonte aparece una nube oscura… ¡que zumba!",
                "No es una tormenta: son langostas del desierto. Millones y millones.",
                "Cada langosta come al día más o menos lo que pesa: unos dos gramos.",
                "Parece poco, pero en un solo kilómetro cuadrado de enjambre puede haber cuarenta millones.",
                "¡Y en un día se comen la misma comida que unas treinta y cinco mil personas!",
                "Hay enjambres de cientos de kilómetros cuadrados, que pueden volar más de cien kilómetros en un día."],
     "grandes": {2: "2 GRAMOS", 3: "40 MILLONES", 4: "35.000 PERSONAS"}, "extra": 0.8},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y aquí termina nuestro viaje por los desiertos. ¡Pinchito ya vuelve a casa!",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
