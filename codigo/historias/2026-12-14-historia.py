"""Episodio: "Viaje del suelo al espacio" con Subidín, un ascensorcito volador turquesa con hélice.

Datos (verificados el 14-12-2026):
- El vuelo más alto registrado de un ave: un buitre moteado (Gyps rueppelli, buitre de Rüppell) chocó con un
  avión comercial a 11.300 m (37.000 pies) sobre Abiyán (Costa de Marfil) el 29-11-1973; el avión perdió un
  motor y aterrizó sin más problemas (Guinness World Records «Highest flying birds»; Discover Wildlife).
- Si todo el ozono de la atmósfera se comprimiera a la presión del nivel del mar formaría una capa de solo
  unos 3 mm (300 unidades Dobson), «como dos monedas apiladas» (NASA Ozone Watch «What is a Dobson Unit?»).
- Las nubes noctilucentes (nubes mesosféricas polares), las más altas de la Tierra, se forman a unos 80-83 km
  con cristales de hielo que crecen alrededor del «humo» de los meteoros (NASA AIM «Noctilucent clouds»;
  NASA «Meteor smoke makes strange clouds», 2012).
- La línea de Kármán, a 100 km, se usa como frontera del espacio: conduciendo hacia arriba a unos 100 km/h
  se llegaría en alrededor de una hora (Snopes «Space is an hour away», Astronomy «The Kármán line»).
- En la termosfera (de ~90 a 500-1.000 km, donde orbita la Estación Espacial) el aire puede pasar de 2.000 °C,
  pero ahí te congelarías porque hay tan pocas moléculas que no te transmiten su calor (UCAR Center for
  Science Education «The Thermosphere»; NASA Space Place «The Thermosphere»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-14-historia"
TITULO = "Viaje del suelo al espacio"
VOZ = "em_alex"
VELOCIDAD = 1.0
MUSICA = 86

W, H = 1920, 1080
rng = np.random.default_rng(1214)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, H * 0.85), rng.uniform(1.5, 3.8), rng.uniform(0, 6)) for _ in range(110)]
COPOS = [(rng.uniform(-200, 200), rng.uniform(-260, 160), rng.uniform(0, 6), rng.uniform(0.7, 1.3)) for _ in range(16)]
OZONO = [(rng.uniform(0, W), rng.uniform(-1, 1), rng.uniform(0, 6)) for _ in range(46)]
DENSO = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 6)) for _ in range(70)]
CASAS = [(80 + i * 150 + rng.uniform(-20, 20), rng.uniform(70, 130), rng.choice(["#ff8a5c", "#ffd25a", "#7fc8ff", "#f6a5c0", "#b0e07a"])) for i in range(13)]

NIVELES = [880, 760, 650, 540, 450, 380]   # altura del marcador del altímetro en cada parada


# ================= piezas comunes =================
def cielo(top, bot, nombre="cielo", mid=None):
    m = f"<stop offset='0.55' stop-color='{mid}'/>" if mid else ""
    return (f"<defs><linearGradient id='{nombre}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>{m}"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{nombre})'/>")


def sol(cx, cy, r, t, col="#ffe066", halo="#fff3b0"):
    rayos = "".join(f"<path d='M0 {-r - 25} L12 {-r - 70} L-12 {-r - 70} Z' fill='{halo}' opacity='0.6' transform='rotate({a + t * 8:.1f})'/>" for a in range(0, 360, 30))
    return (f"<g transform='translate({cx:.0f},{cy:.0f})'>{rayos}<circle r='{r * 1.8:.0f}' fill='{halo}' opacity='0.35'/>"
            f"<circle r='{r}' fill='{col}' stroke='{INK}' stroke-width='{LW}'/></g>")


def nube(x, y, s, col="#ffffff", op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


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


def estrellas(t, op):
    if op <= 0:
        return ""
    return "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{op * (0.55 + 0.45 * math.sin(t * 2 + f)):.2f}'/>"
                   for x, y, r, f in ESTRELLAS)


def copo(x, y, s, op=1.0, col="#ffffff"):
    brazos = "".join(f"<path d='M0 0 L0 -20 M0 -12 L-6 -18 M0 -12 L6 -18' stroke='{col}' stroke-width='3.5' stroke-linecap='round' transform='rotate({a})'/>" for a in range(0, 360, 60))
    return f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>{brazos}</g>"


def subidin(x, y, s, t, ang=0.0, guino=False, fuego=0.0, frio=0.0, mira=0.0):
    """Subidín: ascensorcito volador turquesa con ventanilla redonda (su cara), banda roja, aletas,
    hélice arriba y tobera con llama abajo. frio>0: tirita, escarcha y carámbanos."""
    parp = 0.12 if (t % 3.4) < 0.12 or guino else 1.0
    hel = abs(math.cos(t * 22))
    dx = 5 * math.sin(t * 70) * frio
    g = [f"<g transform='translate({x + dx:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if fuego > 0.01:
        fl = 1 + 0.18 * math.sin(t * 31) + 0.1 * math.sin(t * 17)
        L = 120 * fuego * fl
        g.append(f"<path d='M-26 112 Q-30 {112 + L * 0.55:.0f} 0 {112 + L:.0f} Q30 {112 + L * 0.55:.0f} 26 112 Z' fill='#ff8a2a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M-14 112 Q-16 {112 + L * 0.4:.0f} 0 {112 + L * 0.7:.0f} Q16 {112 + L * 0.4:.0f} 14 112 Z' fill='#ffe36a'/>")
    # hélice
    g.append(f"<rect x='-7' y='-158' width='14' height='44' rx='5' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='0' cy='-160' rx='{8 + 96 * hel:.0f}' ry='13' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-160' r='11' fill='#ff5a4a' stroke='{INK}' stroke-width='5'/>")
    # aletas y tobera
    for sx in (-1, 1):
        g.append(f"<path d='M{sx * 78} 20 L{sx * 122} 96 L{sx * 78} 92 Z' fill='#ff5a4a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-34 88 L34 88 L26 114 L-26 114 Z' fill='#8a939e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<path d='M-80 66 L-80 -48 Q-80 -118 0 -118 Q80 -118 80 -48 L80 66 Q80 92 56 92 L-56 92 Q-80 92 -80 66 Z' "
             f"fill='#3fc1c9' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-56 -88 Q-66 -40 -64 20' fill='none' stroke='#b8f2f2' stroke-width='10' stroke-linecap='round' opacity='0.8'/>")
    g.append(f"<rect x='-80' y='34' width='160' height='26' fill='#ff5a4a' stroke='{INK}' stroke-width='6'/>")
    for rx in (-58, -29, 0, 29, 58):
        g.append(f"<circle cx='{rx}' cy='47' r='4.5' fill='#ffd0c8'/>")
    # ventanilla con la cara
    g.append(f"<circle cx='0' cy='-36' r='54' fill='#e9f7ff' stroke='{INK}' stroke-width='8'/>")
    g.append(f"<circle cx='0' cy='-36' r='45' fill='none' stroke='#b8c4cf' stroke-width='5'/>")
    for sx in (-1, 1):
        g.append(f"<g transform='translate({sx * 19 + mira * 4:.1f},{-44 - mira * 6:.1f}) scale(1,{parp})'><ellipse rx='10' ry='13' fill='{INK}'/><circle cx='-3' cy='-5' r='4' fill='#fff'/></g>"
                 f"<circle cx='{sx * 34}' cy='-20' r='8' fill='#ff8fa3' opacity='0.6'/>")
    if frio > 0.3:
        g.append(f"<path d='M-14 -12 l5 -4 l5 4 l5 -4 l5 4 l5 -4' fill='none' stroke='{INK}' stroke-width='4.5' stroke-linecap='round' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-15 -16 Q0 -2 15 -16' fill='none' stroke='{INK}' stroke-width='5.5' stroke-linecap='round'/>")
    if frio > 0.01:
        g.append(f"<circle cx='0' cy='-36' r='50' fill='#ffffff' opacity='{0.35 * frio:.2f}'/>")
        g.append(f"<path d='M-80 -48 Q-80 -118 0 -118 Q80 -118 80 -48 Q60 -70 40 -60 Q20 -82 0 -66 Q-24 -84 -44 -62 Q-64 -74 -80 -48 Z' fill='#f4fbff' stroke='{INK}' stroke-width='5' opacity='{frio:.2f}'/>")
        for i, ix in enumerate((-66, -40, -14, 12, 38, 62)):
            L = (18 + (i * 7) % 16) * frio
            g.append(f"<path d='M{ix - 7} 60 L{ix + 7} 60 L{ix} {60 + L:.0f} Z' fill='#cdefff' stroke='{INK}' stroke-width='3.5' stroke-linejoin='round' opacity='{frio:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def altimetro(t, desde, hasta):
    """Barra de altura a la izquierda: un puntito turquesa (Subidín) sube de parada en parada."""
    cols = ["#9fd8ff", "#4f8fe0", "#2b4fa8", "#1d2a6e", "#0b1030"]
    s = [f"<g opacity='0.95'><rect x='58' y='{NIVELES[-1] - 30}' width='34' height='{NIVELES[0] - NIVELES[-1] + 48}' rx='17' fill='#0b1030' stroke='{INK}' stroke-width='6'/>"]
    for i, c in enumerate(cols):
        y1, y2 = NIVELES[i + 1], NIVELES[i]
        s.append(f"<rect x='64' y='{y1}' width='22' height='{y2 - y1}' fill='{c}'/>")
    s.append(f"<rect x='64' y='{NIVELES[0]}' width='22' height='12' rx='4' fill='#5cb85c'/>")
    for i, y in enumerate(NIVELES[1:]):
        s.append(f"<circle cx='75' cy='{y}' r='7' fill='{'#ffd23f' if i + 1 <= hasta else '#ffffff'}' stroke='{INK}' stroke-width='3'/>")
    y = lerp(NIVELES[desde], NIVELES[hasta], seg(t, 0.3, 2.3))
    s.append(f"<circle cx='75' cy='{y:.0f}' r='17' fill='#3fc1c9' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='70' cy='{y - 4:.0f}' r='4' fill='#fff'/></g>")
    return "".join(s)


def tierra_curva(top, R, t, noche=0.0, halo="#8fd8ff", nubes=True):
    """Curva de la Tierra vista desde lo alto (centro muy por debajo de la pantalla)."""
    cy = top + R
    s = [f"<defs><clipPath id='tc'><circle cx='960' cy='{cy:.0f}' r='{R}'/></clipPath></defs>",
         f"<circle cx='960' cy='{cy:.0f}' r='{R + 60}' fill='{halo}' opacity='0.18'/>",
         f"<circle cx='960' cy='{cy:.0f}' r='{R + 28}' fill='{halo}' opacity='0.35'/>",
         f"<circle cx='960' cy='{cy:.0f}' r='{R}' fill='#2d8fe0'/>", "<g clip-path='url(#tc)'>"]
    d = (t * 18) % 2600
    for i, (ux, uy, rx, ry) in enumerate([(0, 60, 260, 70), (700, 110, 330, 90), (1350, 40, 220, 60), (1900, 130, 360, 110), (2400, 70, 250, 80)]):
        x = (ux - d) % 2600 - 300
        s.append(f"<ellipse cx='{x:.0f}' cy='{top + uy:.0f}' rx='{rx}' ry='{ry}' fill='#5cbf5a' stroke='{INK}' stroke-width='6' transform='rotate({(i % 3 - 1) * 6} {x:.0f} {top + uy:.0f})'/>"
                 f"<ellipse cx='{x + 40:.0f}' cy='{top + uy - 10:.0f}' rx='{rx * 0.4:.0f}' ry='{ry * 0.35:.0f}' fill='#d9c27a' opacity='0.8'/>")
    if nubes:
        for i in range(7):
            x = (i * 330 - t * 30) % 2300 - 200
            s.append(f"<ellipse cx='{x:.0f}' cy='{top + 30 + (i * 53) % 120:.0f}' rx='{110 + (i * 37) % 70}' ry='18' fill='#ffffff' opacity='0.85'/>")
    if noche > 0:
        s.append(f"<rect x='0' y='{top - 10:.0f}' width='{W}' height='{H}' fill='#0a1030' opacity='{noche:.2f}'/>")
    s.append(f"<ellipse cx='700' cy='{top + 40:.0f}' rx='900' ry='60' fill='#ffffff' opacity='0.12'/></g>")
    s.append(f"<circle cx='960' cy='{cy:.0f}' r='{R}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(s)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def termometro(x, y, k, op, alto=360):
    if op <= 0:
        return ""
    col = mix("#ff9a3d", "#e8241a", k)
    return (f"<g transform='translate({x:.0f},{y:.0f})' opacity='{op:.2f}'>"
            f"<circle cy='40' r='{70 + 30 * k:.0f}' fill='#ff5a2a' opacity='{0.25 * k:.2f}'/>"
            f"<rect x='-30' y='{-alto}' width='60' height='{alto + 10}' rx='30' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-14' y='{-alto * k + 10:.0f}' width='28' height='{alto * k:.0f}' rx='10' fill='{col}'/>"
            f"<circle cy='40' r='56' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='-16' cy='24' r='12' fill='#fff' opacity='0.45'/>"
            + "".join(f"<line x1='30' y1='{-alto + 40 + i * 60}' x2='8' y2='{-alto + 40 + i * 60}' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + "</g>")


def ondas_calor(x, y, t, op):
    if op <= 0:
        return ""
    return "".join(f"<path d='M{x + dx} {y + 40 - ((t * 60 + i * 40) % 120):.0f} q14 -18 0 -36 q-14 -18 0 -36' fill='none' stroke='#ff7a3d' stroke-width='7' stroke-linecap='round' opacity='{op * 0.8:.2f}'/>"
                   for i, dx in enumerate((-110, 100, -80, 80)))


def copos_alrededor(cx, cy, t, k):
    if k <= 0:
        return ""
    s = []
    for dx, dy, f, sc in COPOS:
        yy = cy + ((dy + t * 70 + 260) % 420) - 260
        s.append(copo(cx + dx * 1.3 + 12 * math.sin(t * 2 + f), yy, sc * 1.2, k * 0.95))
    return "".join(s)


# ================= capítulo 0: gancho =================
def casas_suelo(gy):
    s = [f"<path d='M0 {gy + 40} Q320 {gy - 60} 700 {gy + 10} T1400 {gy - 20} T1920 {gy + 20} L1920 {gy + 500} L0 {gy + 500} Z' fill='#8fd46a' stroke='{INK}' stroke-width='{LW}'/>"]
    for x, h, c in CASAS:
        b = gy + 70
        s.append(f"<rect x='{x - 45:.0f}' y='{b - h:.0f}' width='90' height='{h:.0f}' fill='{c}' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M{x - 58:.0f} {b - h:.0f} L{x:.0f} {b - h - 52:.0f} L{x + 58:.0f} {b - h:.0f} Z' fill='#c8553d' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<rect x='{x - 24:.0f}' y='{b - h + 20:.0f}' width='22' height='22' fill='#fff6c8' stroke='{INK}' stroke-width='4'/>"
                 f"<rect x='{x + 6:.0f}' y='{b - h + 20:.0f}' width='22' height='22' fill='#fff6c8' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<path d='M0 {gy + 70} L1920 {gy + 70} L1920 {gy + 500} L0 {gy + 500} Z' fill='#6cbf4f' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(10):
        tx = 40 + i * 205
        s.append(f"<rect x='{tx - 8}' y='{gy + 70}' width='16' height='40' fill='#8a5a2b' stroke='{INK}' stroke-width='4'/>"
                 f"<circle cx='{tx}' cy='{gy + 62}' r='34' fill='#3f9e3c' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def esc_intro(t, dur, m):
    sube = clamp(t / dur)
    s = [cielo(mix("#3b8fe0", "#1f4fa8", sube), mix("#bfe9ff", "#7fc4f0", sube), "c0")]
    # suelo que se aleja hacia abajo desde el fotograma 0
    gy = 830 + 90 * t + 30 * t * t
    if gy < 1150:
        s.append(casas_suelo(gy))
    # nubes que bajan deprisa (estamos subiendo)
    for i in range(7):
        y = (i * 230 + t * 260) % 1500 - 260
        x = (i * 397) % 1800 + 60
        s.append(nube(x, y, 0.9 + (i % 3) * 0.3, op=0.95))
    # líneas de velocidad
    for i in range(14):
        y = (i * 113 + t * 900) % 1300 - 150
        x = 380 + (i * 173) % 1300
        s.append(f"<path d='M{x} {y:.0f} l0 120' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.45'/>")
    # estela de humo
    sx = 820 + 14 * math.sin(t * 1.4)
    sy = lerp(760, 540, seg(t, 0, 1.6)) + 14 * math.sin(t * 2.1)
    for i in range(10):
        k = ((t * 1.3 + i / 10) % 1)
        s.append(f"<circle cx='{sx + 20 * math.sin(i * 2.3 + t):.0f}' cy='{sy + 150 + k * 520:.0f}' r='{22 + k * 60:.0f}' fill='#ffffff' opacity='{0.75 * (1 - k):.2f}'/>")
    # frase 0: termómetro que arde… y luego un frío que congela a Subidín
    calor = lerp(0.3, 1.0, seg(t, 0.0, m[0] + 2.2))
    term_op = 1 - seg(t, m[1] + 0.5, m[1] + 1.3)
    frio = seg(t, m[1] - 2.0, m[1] - 1.2) * (1 - seg(t, m[2] - 0.4, m[2] + 0.4))
    s.append(ondas_calor(1430, 340, t, term_op * calor))
    s.append(termometro(1430, 720, calor, term_op))
    s.append(destellos(1430, 360, seg(t, m[0] + 1.6, m[0] + 3.2), 12, 200, "#ffb84a"))
    vuelta = seg(t, m[2] + 0.6, m[2] + 1.8)
    s.append(subidin(sx, sy - 40 * math.sin(math.pi * vuelta), 1.0, t, ang=5 * math.sin(t * 1.7) + 360 * vuelta,
                     fuego=1.0, frio=frio, guino=(m[3] + 0.5 < t < m[3] + 0.9), mira=seg(t, m[1], m[1] + 0.5) * (1 - seg(t, m[2], m[2] + 0.5))))
    s.append(copos_alrededor(sx, sy, t, frio))
    s.append(destellos(sx, sy, seg(t, m[2] + 1.4, m[2] + 2.8), 12, 260))
    s.append(altimetro(t, 0, 0))
    return "".join(s)


# ================= capítulo 1: el buitre a 11.300 m =================
def mar_de_nubes(t, y=860):
    s = []
    for fila, (yy, col, vel) in enumerate(((y, "#e8f4ff", 25), (y + 60, "#ffffff", 45))):
        d = (t * vel) % 240
        cam = f"M-300 {yy + 200} L-300 {yy} " + "".join(f"Q{-300 + i * 240 + 120 - d:.0f} {yy - 70 + 20 * (i % 2)} {-300 + (i + 1) * 240 - d:.0f} {yy} " for i in range(11)) + f"L2300 {yy + 200} Z"
        s.append(f"<path d='{cam}' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<rect x='0' y='{y + 120}' width='{W}' height='{H}' fill='#ffffff'/>")
    return "".join(s)


def avion(x, y, s):
    """Avión de pasajeros visto de lado, mirando a la izquierda."""
    v = "".join(f"<circle cx='{-260 + i * 46}' cy='-14' r='11' fill='#8fd0ff' stroke='{INK}' stroke-width='4'/>" for i in range(13))
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"
            f"<path d='M-40 30 L-150 120 L-90 128 L80 36 Z' fill='#9aa7b4' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M330 -40 L400 -200 L470 -200 L450 -40 Z' fill='#e8573c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-420 14 Q-424 -56 -330 -58 L400 -58 Q470 -50 490 -16 L470 20 Q440 58 380 58 L-330 58 Q-416 58 -420 14 Z' fill='#f6f8fb' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-410 26 L470 26' stroke='#2f7fd6' stroke-width='12'/>"
            f"<path d='M-392 -14 Q-380 -40 -350 -40 L-330 -40 L-330 -14 Z' fill='#3a5a80' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"{v}<rect x='-300' y='-40' width='26' height='62' rx='6' fill='#e3e8ee' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M380 -10 L470 -10 L520 30 L430 30 Z' fill='#e8573c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-60 34 L60 34 L210 120 L130 126 Z' fill='#b8c2cc' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<rect x='-10' y='70' width='150' height='54' rx='27' fill='#d4dbe2' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='-6' cy='97' rx='12' ry='24' fill='#4a5562' stroke='{INK}' stroke-width='5'/></g>")


def buitre(x, y, s, t, ang=0.0):
    """Buitre moteado (de Rüppell) planeando: alas anchas con 'dedos', plumaje pardo con escamas claras,
    gorguera blanca, cuello largo con plumón claro, cabeza pequeña y pico ganchudo."""
    al = 8 * math.sin(t * 1.4)
    parp = 0.15 if (t % 3.9) < 0.13 else 1
    dedos = "".join(f"<path d='M{-150 + i * 34} {-250 + abs(i - 2) * 16} q-8 -54 6 -70 q14 8 12 66 Z' fill='#3b2a1c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>" for i in range(6))
    escamas = "".join(f"<path d='M{-170 + i * 42} {-118 + (j * 34)} q20 18 40 0' fill='none' stroke='#e2cfa8' stroke-width='6' stroke-linecap='round'/>" for i in range(8) for j in range(3) if not (i > 5 and j == 0))
    cuerpo_esc = "".join(f"<path d='M{-120 + i * 36} {-6 + (i % 2) * 22} q16 14 32 0' fill='none' stroke='#e2cfa8' stroke-width='6' stroke-linecap='round'/>" for i in range(7))
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            # ala del fondo
            f"<g transform='rotate({-al * 0.6:.1f} 0 -20)'><path d='M-40 -20 Q40 -160 160 -230 L210 -200 Q150 -120 90 -20 Z' fill='#4a3524' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>"
            # cola
            f"<path d='M180 10 L300 -10 L310 40 L190 50 Z' fill='#3b2a1c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            # cuerpo
            f"<ellipse cx='40' cy='20' rx='170' ry='62' fill='#7a5a3a' stroke='{INK}' stroke-width='{LW}'/>{cuerpo_esc}"
            # ala delantera grande, con los dedos de las plumas
            f"<g transform='rotate({al:.1f} 20 -10)'>{dedos}"
            f"<path d='M-40 -10 Q-170 -120 -170 -250 Q-30 -280 120 -190 Q190 -130 150 -10 Z' fill='#5c4230' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"{escamas}</g>"
            # gorguera y cuello
            f"<ellipse cx='-118' cy='4' rx='46' ry='40' fill='#f4ecdc' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-140 -6 Q-190 -40 -236 -30' fill='none' stroke='{INK}' stroke-width='42' stroke-linecap='round'/>"
            f"<path d='M-140 -6 Q-190 -40 -236 -30' fill='none' stroke='#c9c0b2' stroke-width='28' stroke-linecap='round'/>"
            # cabeza y pico
            f"<ellipse cx='-252' cy='-34' rx='38' ry='30' fill='#c9c0b2' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-282 -42 Q-316 -46 -330 -28 Q-322 -14 -306 -18 Q-300 -24 -282 -22 Z' fill='#e8d59a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-318 -40 Q-332 -34 -330 -20' fill='none' stroke='#4a3a24' stroke-width='5' stroke-linecap='round'/>"
            f"<g transform='translate(-256,-44) scale(1,{parp})'><circle r='10' fill='#f2b134' stroke='{INK}' stroke-width='4'/><circle r='5' fill='{INK}'/></g>"
            # patas recogidas
            f"<path d='M70 70 L110 92 M100 74 L138 92' stroke='#c9c0b2' stroke-width='10' stroke-linecap='round'/></g>")


def pluma(x, y, ang, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f})' opacity='{op:.2f}'>"
            f"<path d='M0 -26 Q14 0 0 26 Q-14 0 0 -26 Z' fill='#6a4c32' stroke='{INK}' stroke-width='4'/><path d='M0 -22 L0 30' stroke='{INK}' stroke-width='3'/></g>")


def esc_buitre(t, dur, m):
    s = [cielo("#2f6fc9", "#cdeeff", "c1")]
    s.append(sol(1500, 300, 60, t))
    s.append(mar_de_nubes(t))
    # avión que pasa despacio de derecha a izquierda
    ax = lerp(2500, 1560, seg(t, 0.2, m[1])) - lerp(0, 1900, seg(t, m[4] + 0.6, dur + 2))
    ay = 790 + 10 * math.sin(t * 1.1)
    s.append(avion(ax, ay, 0.75))
    # el buitre aparece (frase 1), se ve bien (frase 2) y planea junto al avión (frase 3)
    bx = lerp(2300, 960, seg(t, m[1] + 0.6, m[2] + 0.6)) + 30 * math.sin(t * 0.6)
    bx -= lerp(0, 160, seg(t, m[3], m[3] + 2.5))
    by = 650 + 18 * math.sin(t * 0.9) - lerp(0, 40, seg(t, m[4], dur))
    if t > m[1]:
        s.append(buitre(bx, by, 0.85, t, ang=-4 + 3 * math.sin(t * 0.8)))
    # unas plumas que se desprenden al rozar el motor (frase 3)
    pk = seg(t, m[3] + 1.6, m[3] + 4.0)
    if 0 < pk < 1:
        for i in range(5):
            s.append(pluma(ax + 50 + i * 44 + pk * 260, ay + 75 + pk * (40 + i * 20), i * 70 + pk * 400, 1 - pk))
    s.append(destellos(bx - 40, by - 60, seg(t, m[3] + 0.2, m[3] + 1.8), 12, 340))
    s.append(subidin(330 + 16 * math.sin(t * 0.7), 560 + 16 * math.sin(t * 1.6), 0.82, t, ang=4 * math.sin(t * 1.3),
                     fuego=0.35, mira=seg(t, m[1], m[1] + 0.6)))
    s.append(altimetro(t, 0, 1))
    return "".join(s)


# ================= capítulo 2: la capa de ozono =================
def molecula(x, y, s, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-22 10 L0 -12 L22 10' stroke='#e8f6ff' stroke-width='6'/>"
            f"<circle cx='-22' cy='10' r='13' fill='#7fd3ff' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='22' cy='10' r='13' fill='#7fd3ff' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-12' r='13' fill='#a98bff' stroke='{INK}' stroke-width='4'/></g>")


def rayo_uv(x0, y0, x1, y1, k, rebota, op):
    if op <= 0 or k <= 0:
        return ""
    xe, ye = lerp(x0, x1, k), lerp(y0, y1, k)
    n = 8
    pts = []
    for i in range(n + 1):
        u = i / n
        px, py = lerp(x0, xe, u), lerp(y0, ye, u)
        off = 14 * (1 if i % 2 else -1) if 0 < i < n else 0
        pts.append(f"{px + off:.0f} {py:.0f}")
    s = (f"<path d='M{' L'.join(pts)}' fill='none' stroke='{INK}' stroke-width='14' stroke-linejoin='round' stroke-linecap='round' opacity='{op:.2f}'/>"
         f"<path d='M{' L'.join(pts)}' fill='none' stroke='#c46bff' stroke-width='7' stroke-linejoin='round' stroke-linecap='round' opacity='{op:.2f}'/>")
    if rebota > 0:
        s += f"<circle cx='{x1:.0f}' cy='{y1:.0f}' r='{20 + 30 * rebota:.0f}' fill='#e7c4ff' opacity='{op * (1 - rebota) * 0.8:.2f}'/>"
    return s


def moneda(x, y, rx, ry, grosor):
    return (f"<path d='M{x - rx} {y} L{x - rx} {y + grosor} A{rx} {ry} 0 0 0 {x + rx} {y + grosor} L{x + rx} {y} Z' fill='#d99a1c' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{ry}' fill='#f6c343' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='{x}' cy='{y}' rx='{rx * 0.72:.0f}' ry='{ry * 0.72:.0f}' fill='none' stroke='#d99a1c' stroke-width='5'/>")


def esc_ozono(t, dur, m):
    s = [cielo("#0e2a6e", "#6fb6f0", "c2", mid="#2f62b8")]
    s.append(estrellas(t, 0.25))
    s.append(tierra_curva(900, 2600, t))
    s.append(sol(1560, 300, 58, t, "#fff3a0", "#fffbe0"))
    # la capa de ozono: banda ancha que brilla… y luego se aprieta hasta una rayita
    apr = seg(t, m[3] + 0.2, m[3] + 2.4)
    cy, alto = 620, lerp(250, 8, apr)
    brillo = 0.5 + 0.1 * math.sin(t * 2)
    s.append(f"<defs><linearGradient id='oz' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#9fe8ff' stop-opacity='0'/>"
             f"<stop offset='0.5' stop-color='#b7a8ff' stop-opacity='{brillo:.2f}'/><stop offset='1' stop-color='#9fe8ff' stop-opacity='0'/></linearGradient></defs>")
    s.append(f"<rect x='0' y='{cy - alto / 2:.0f}' width='{W}' height='{alto:.0f}' fill='url(#oz)'/>")
    if apr > 0.5:
        s.append(f"<rect x='0' y='{cy - 4}' width='{W}' height='8' fill='#c9b8ff' stroke='{INK}' stroke-width='3' opacity='{seg(apr, 0.5, 1):.2f}'/>")
    for x, v, f in OZONO:
        xx = (x + t * 30 * (0.5 + abs(v))) % (W + 80) - 40
        yy = cy + v * alto * 0.42 + 8 * math.sin(t * 2 + f)
        s.append(molecula(xx, yy, lerp(0.9, 0.35, apr), 1 - seg(apr, 0.6, 1)))
    # rayos ultravioleta que el ozono frena (frase 1)
    for i in range(4):
        fase = (t - m[1] - i * 0.7) % 2.6
        act = seg(t, m[1] - 0.2, m[1] + 0.3) * (1 - seg(t, m[3] - 0.3, m[3] + 0.2))
        k = clamp(fase / 0.9)
        x1 = 1450 - i * 240
        s.append(rayo_uv(1530 - i * 30, 380, x1, cy - 40, k, seg(fase, 0.9, 1.6), act * (1 - seg(fase, 1.6, 2.4))))
    # lupa con dos monedas (frase 4)
    lu = seg(t, m[4] - 0.3, m[4] + 0.6)
    if lu > 0:
        lx, ly, r = 1220, 560, 190 * (0.6 + 0.4 * ease(lu))
        s.append(f"<g opacity='{min(1, lu * 1.5):.2f}'>"
                 f"<defs><clipPath id='lupa'><circle cx='{lx}' cy='{ly}' r='{r:.0f}'/></clipPath></defs>"
                 f"<path d='M{lx + r * 0.7:.0f} {ly + r * 0.7:.0f} L{lx + r * 1.3:.0f} {ly + r * 1.3:.0f}' stroke='{INK}' stroke-width='42' stroke-linecap='round'/>"
                 f"<path d='M{lx + r * 0.72:.0f} {ly + r * 0.72:.0f} L{lx + r * 1.28:.0f} {ly + r * 1.28:.0f}' stroke='#c8553d' stroke-width='26' stroke-linecap='round'/>"
                 f"<circle cx='{lx}' cy='{ly}' r='{r:.0f}' fill='#eaf6ff'/>"
                 f"<g clip-path='url(#lupa)'><rect x='{lx - r:.0f}' y='{ly + 4}' width='{2 * r:.0f}' height='44' fill='#c9b8ff' stroke='{INK}' stroke-width='5'/>"
                 + moneda(lx + 40, ly + 26, 80, 22, 22) + moneda(lx + 40, ly + 4, 80, 22, 22)
                 + f"</g><circle cx='{lx}' cy='{ly}' r='{r:.0f}' fill='none' stroke='{INK}' stroke-width='14'/>"
                 f"<circle cx='{lx - r * 0.4:.0f}' cy='{ly - r * 0.45:.0f}' r='{r * 0.16:.0f}' fill='#fff' opacity='0.7'/></g>")
        s.append(destellos(lx, ly, seg(t, m[4] + 0.3, m[4] + 1.9), 12, 300))
    s.append(subidin(420 + 20 * math.sin(t * 0.7), 400 + 18 * math.sin(t * 1.5), 0.8, t, ang=5 * math.sin(t * 1.2),
                     fuego=0.35, mira=-0.5 * seg(t, m[3], m[3] + 0.5)))
    s.append(altimetro(t, 1, 2))
    return "".join(s)


# ================= capítulo 3: nubes noctilucentes =================
def meteoro(t, t0, x0, y0, largo=520):
    k = (t - t0) / 0.9
    if k < 0 or k > 1:
        return ""
    x, y = x0 - 900 * k, y0 + 380 * k
    return (f"<path d='M{x:.0f} {y:.0f} L{x + largo * 0.92:.0f} {y - largo * 0.39:.0f}' stroke='#fff3c8' stroke-width='9' stroke-linecap='round' opacity='{0.9 * (1 - k * 0.6):.2f}'/>"
            f"<circle cx='{x:.0f}' cy='{y:.0f}' r='13' fill='#ffffff' stroke='#ffd86a' stroke-width='6'/>")


def esc_nubes(t, dur, m):
    s = [cielo("#050a24", "#ff9a5a", "c3", mid="#1a2a6b")]
    s.append(estrellas(t, 0.9))
    s.append(tierra_curva(930, 3000, t, noche=0.78, halo="#ffb070", nubes=False))
    for i in range(30):   # luces de ciudades
        x = (i * 71 - t * 18) % 2000 - 40
        s.append(f"<circle cx='{x:.0f}' cy='{975 + (i * 37) % 80:.0f}' r='4' fill='#ffd86a' opacity='0.8'/>")
    # nubes noctilucentes: ondas azul eléctrico (frase 1)
    ap = seg(t, m[1] - 0.4, m[1] + 1.4)
    if ap > 0:
        for j in range(9):
            y = 470 + j * 26
            amp = 22 + (j % 3) * 8
            d = "M-50 %.0f " % y + "".join(f"Q{-50 + i * 120 + 60} {y - amp * (1 if i % 2 else -1) + 8 * math.sin(t * 1.5 + j + i):.0f} {-50 + (i + 1) * 120} {y:.0f} " for i in range(18))
            s.append(f"<path d='{d}' fill='none' stroke='#7fe8ff' stroke-width='{26 - j % 3 * 6}' stroke-linecap='round' opacity='{ap * (0.22 + 0.12 * math.sin(t * 2 + j)):.2f}'/>")
            s.append(f"<path d='{d}' fill='none' stroke='#e6fbff' stroke-width='5' stroke-linecap='round' opacity='{ap * 0.5:.2f}'/>")
    # estrellas fugaces que dejan polvo (frase 3)
    for i, (dt, x0, y0) in enumerate(((0.2, 1900, 120), (1.3, 1750, 60), (2.4, 2050, 180), (3.3, 1650, 90), (4.5, 1980, 140))):
        s.append(meteoro(t, m[3] + dt, x0, y0))
        k = t - m[3] - dt - 0.9
        if k > 0:
            for p in range(7):
                px = x0 - 900 + p * 120 + 10 * math.sin(t + p)
                py = y0 + 380 - p * 51 + k * 22
                s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='5' fill='#d9b27a' opacity='{0.8 * clamp(1 - k / 8):.2f}'/>")
    # lupa: una motita de polvo y un cristal de hielo que crece a su alrededor (frase 4)
    lu = seg(t, m[4] - 0.2, m[4] + 0.6)
    if lu > 0:
        cx, cy, r = 1250, 560, 170 * (0.6 + 0.4 * ease(lu))
        cr = seg(t, m[4] + 0.6, m[4] + 3.2)
        s.append(f"<g opacity='{min(1, lu * 1.5):.2f}'><circle cx='{cx}' cy='{cy}' r='{r + 30:.0f}' fill='#7fe8ff' opacity='0.25'/>"
                 f"<circle cx='{cx}' cy='{cy}' r='{r:.0f}' fill='#0d1b4a' stroke='{INK}' stroke-width='12'/>"
                 f"<circle cx='{cx}' cy='{cy}' r='{r - 10:.0f}' fill='none' stroke='#e6fbff' stroke-width='5'/>"
                 + (copo(cx, cy, 0.4 + 5.2 * cr, 0.95, "#dff8ff") if cr > 0 else "")
                 + f"<circle cx='{cx}' cy='{cy}' r='15' fill='#b07a3e' stroke='{INK}' stroke-width='5'/></g>")
        s.append(destellos(cx, cy, seg(t, m[4] + 2.2, m[4] + 3.8), 12, 260, "#dff8ff"))
    s.append(subidin(360 + 20 * math.sin(t * 0.6), 640 + 16 * math.sin(t * 1.4), 0.78, t, ang=4 * math.sin(t * 1.1),
                     fuego=0.3, mira=seg(t, m[1], m[1] + 0.5)))
    s.append(altimetro(t, 2, 3))
    return "".join(s)


# ================= capítulo 4: la frontera del espacio =================
def coche(x, y, s, t):
    """Cochecito rojo visto de lado; se dibuja horizontal (luego se gira para que suba)."""
    r1 = (t * 720) % 360
    rueda = lambda wx: (f"<g transform='translate({wx},40) rotate({r1:.0f})'><circle r='28' fill='#2a2f36' stroke='{INK}' stroke-width='6'/>"
                        f"<circle r='11' fill='#c9ced6'/><path d='M-20 0 L20 0 M0 -20 L0 20' stroke='#c9ced6' stroke-width='5'/></g>")
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate(-90) scale({s:.2f})'>"
            f"<path d='M-110 30 L-110 -10 Q-100 -24 -70 -26 L-40 -64 Q-30 -72 10 -72 L50 -72 Q70 -70 84 -40 L110 -32 Q124 -26 124 0 L124 30 Z' fill='#ef3b2f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-30 -58 L-8 -58 L-8 -28 L-52 -28 Z' fill='#bfe9ff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M4 -58 L46 -58 Q58 -56 68 -30 L4 -30 Z' fill='#bfe9ff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<circle cx='116' cy='-8' r='8' fill='#fff3a0' stroke='{INK}' stroke-width='4'/>"
            + rueda(-62) + rueda(72) + "</g>")


def reloj(cx, cy, s, ang, op):
    if op <= 0:
        return ""
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<rect x='-18' y='-132' width='36' height='28' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
            f"<circle r='108' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M0 0 L0 -92 A92 92 0 {1 if ang > 180 else 0} 1 {92 * math.sin(math.radians(ang)):.1f} {-92 * math.cos(math.radians(ang)):.1f} Z' fill='#ffd23f' opacity='0.7'/>"
            + "".join(f"<line x1='0' y1='-82' x2='0' y2='-66' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(0, 360, 30))
            + f"<line x1='0' y1='0' x2='0' y2='-74' stroke='#e8382f' stroke-width='9' stroke-linecap='round' transform='rotate({ang:.0f})'/>"
            f"<circle r='12' fill='{INK}'/></g>")


def esc_karman(t, dur, m):
    osc = seg(t, 0, 2.5)
    s = [cielo(mix("#0d1b4a", "#02030c", osc), mix("#2f62b8", "#0b1440", osc), "c4")]
    s.append(estrellas(t, osc))
    s.append(tierra_curva(800, 2200, t))
    # la línea de Kármán se dibuja (frase 1)
    lk = seg(t, m[1] - 0.2, m[1] + 2.0)
    if lk > 0:
        R = 2200 + 230
        cy = 800 + 2200
        a0 = math.radians(-118); a1 = lerp(a0, math.radians(-62), lk)
        x0, y0 = 960 + R * math.cos(a0), cy + R * math.sin(a0)
        x1, y1 = 960 + R * math.cos(a1), cy + R * math.sin(a1)
        large = 0
        d = f"M{x0:.0f} {y0:.0f} A{R} {R} 0 {large} 1 {x1:.0f} {y1:.0f}"
        s.append(f"<path d='{d}' fill='none' stroke='#ffd23f' stroke-width='26' opacity='0.25'/>"
                 f"<path d='{d}' fill='none' stroke='#ffe36a' stroke-width='9' stroke-dasharray='36 22' stroke-linecap='round'/>")
        s.append(destellos(x1, y1, seg(t, m[1] + 1.6, m[1] + 3.0), 10, 120))
    # el coche que sube por una carretera hacia el cielo (frase 3)
    ck = seg(t, m[3] - 0.3, m[3] + 0.4)
    if ck > 0:
        rx = 1180
        top_line = 800 + 2200 - math.sqrt((2430) ** 2 - (rx - 960) ** 2)
        base = 800 + 2200 - math.sqrt(2200 ** 2 - (rx - 960) ** 2)
        s.append(f"<g opacity='{ck:.2f}'><path d='M{rx - 50} {base + 30:.0f} L{rx + 50} {base + 30:.0f} L{rx + 50} {top_line - 40:.0f} L{rx - 50} {top_line - 40:.0f} Z' fill='#4a4f5a' stroke='{INK}' stroke-width='7'/>"
                 + "".join(f"<rect x='{rx - 5}' y='{y}' width='10' height='26' fill='#fff' opacity='0.8'/>" for y in range(int(top_line), int(base), 60)) + "</g>")
        sube = seg(t, m[3] + 0.4, m[3] + 3.8)
        cy_ = lerp(base - 40, top_line - 20, sube)
        s.append(coche(rx, cy_, 0.9, t))
        for i in range(5):
            k = ((t * 2 + i / 5) % 1)
            s.append(f"<circle cx='{rx + 10 * math.sin(i * 3):.0f}' cy='{cy_ + 140 + k * 140:.0f}' r='{12 + 18 * k:.0f}' fill='#e3e8ee' opacity='{0.7 * (1 - k) * ck:.2f}'/>")
        s.append(reloj(1560, 560, 0.95, 360 * sube, ck))
        s.append(destellos(rx, top_line - 20, seg(t, m[3] + 3.6, m[3] + 5.0), 12, 220))
    # Subidín espera en la frontera y al final sale disparado hacia arriba (frase 4)
    va = seg(t, m[4] + 0.6, dur)
    s.append(subidin(560 + 18 * math.sin(t * 0.7), 470 + 16 * math.sin(t * 1.4) - 700 * va * va, 0.8, t, ang=4 * math.sin(t * 1.1),
                     fuego=0.35 + 0.65 * seg(t, m[4], m[4] + 0.6), mira=seg(t, m[2], m[2] + 0.5) * 0.6))
    s.append(altimetro(t, 3, 4))
    return "".join(s)


# ================= capítulo 5: la termosfera =================
def estacion(x, y, s):
    """Estación espacial: módulos blancos en cruz con cuatro pares de paneles solares."""
    paneles = ""
    for px in (-300, -210, 210, 300):
        for py in (-1, 1):
            paneles += (f"<rect x='{px - 34}' y='{(-150 if py < 0 else 26)}' width='68' height='124' fill='#2e5aa8' stroke='{INK}' stroke-width='5'/>"
                        + "".join(f"<line x1='{px - 34}' y1='{(-150 if py < 0 else 26) + k * 31}' x2='{px + 34}' y2='{(-150 if py < 0 else 26) + k * 31}' stroke='#7fb0ff' stroke-width='3'/>" for k in range(1, 4))
                        + f"<line x1='{px}' y1='{-150 if py < 0 else 26}' x2='{px}' y2='{-26 if py < 0 else 150}' stroke='#7fb0ff' stroke-width='3'/>")
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<rect x='-340' y='-12' width='680' height='24' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>{paneles}"
            f"<rect x='-110' y='-34' width='220' height='68' rx='30' fill='#f2f4f7' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='-30' y='-110' width='60' height='220' rx='26' fill='#f2f4f7' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='60' y='-58' width='70' height='40' rx='14' fill='#e3e8ee' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='-150' y='40' width='120' height='30' fill='#d9a35a' stroke='{INK}' stroke-width='5'/></g>")


def aurora(t, top):
    s = []
    for j, col in enumerate(("#5affb4", "#7dff9a", "#b98cff")):
        d = f"M-50 {top:.0f} " + "".join(f"Q{-50 + i * 160 + 80} {top - 30 * math.sin(t * 0.9 + i + j):.0f} {-50 + (i + 1) * 160} {top + 6 * math.sin(t + i):.0f} " for i in range(14))
        s.append(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{70 - j * 20}' opacity='{0.22 + 0.08 * math.sin(t * 1.3 + j):.2f}' stroke-linecap='round'/>")
    for i in range(22):
        x = (i * 95 + t * 20) % 2000 - 40
        h = 90 + 50 * math.sin(t * 1.1 + i)
        s.append(f"<path d='M{x:.0f} {top + 10:.0f} L{x:.0f} {top - h:.0f}' stroke='#7dffb0' stroke-width='16' opacity='{0.2 + 0.1 * math.sin(t * 2 + i):.2f}' stroke-linecap='round'/>")
    return "".join(s)


def particula(x, y, r, op, t, f):
    return (f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * 2.6:.0f}' fill='#ff7a2a' opacity='{op * 0.3:.2f}'/>"
            f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='#ffcf5a' stroke='#e8241a' stroke-width='4' opacity='{op:.2f}'/>")


def esc_termosfera(t, dur, m):
    s = [cielo("#01020a", "#0b1440", "c5")]
    s.append(estrellas(t, 1.0))
    s.append(tierra_curva(930, 3400, t, noche=0.45, halo="#7dffb0"))
    s.append(aurora(t, 905))
    # la estación espacial cruza (frase 0)
    ex = lerp(2300, 1000, seg(t, 0.2, m[0] + 4.5)) - lerp(0, 1500, seg(t, m[1] + 0.5, m[2] + 1.0))
    if ex > -480:
        s.append(estacion(ex, 360 + 20 * math.sin(t * 0.5), 0.55))
    # partículas ardientes, poquitas y muy separadas (frases 1-4)
    pa = seg(t, m[1] - 0.2, m[1] + 0.8)
    if pa > 0:
        for i in range(7):
            x = (i * 290 + t * (140 + i * 25)) % 2100 - 90
            y = 360 + (i * 97) % 380 + 40 * math.sin(t * 1.8 + i)
            s.append(particula(x, y, 12, pa, t, i))
    # termómetro que sube hasta arriba (frase 1)
    calor = seg(t, m[1] + 0.2, m[1] + 2.6)
    term_op = seg(t, m[1] - 0.2, m[1] + 0.4) * (1 - seg(t, m[3] - 0.4, m[3] + 0.3))
    s.append(ondas_calor(1600, 330, t, term_op * calor))
    s.append(termometro(1600, 720, calor, term_op))
    # comparación (frase 3-4): aire del suelo lleno de partículas frente a aire de aquí casi vacío
    cp = seg(t, m[3] - 0.2, m[3] + 0.7)
    if cp > 0:
        for cx_, n, col, rr in ((1150, 70, "#7fd3ff", 9), (1580, 3, "#ffcf5a", 13)):
            r = 175 * (0.6 + 0.4 * ease(cp))
            g = [f"<g opacity='{min(1, cp * 1.5):.2f}'><circle cx='{cx_}' cy='600' r='{r:.0f}' fill='{'#d7f0ff' if n > 10 else '#0b1440'}' stroke='{INK}' stroke-width='12'/>"]
            for j, (px, py, f) in enumerate(DENSO[:n]):
                vx = px + 0.12 * math.sin(t * 3 + f); vy = py + 0.12 * math.cos(t * 2.6 + f)
                if vx * vx + vy * vy < 0.8:
                    if n > 10:
                        g.append(f"<circle cx='{cx_ + vx * r:.0f}' cy='{600 + vy * r:.0f}' r='{rr}' fill='{col}' stroke='{INK}' stroke-width='3'/>")
                    else:
                        g.append(particula(cx_ + vx * r * 0.8, 600 + vy * r * 0.8, rr, 1, t, f))
            g.append("</g>")
            s.append("".join(g))
    # Subidín: primero curioso, luego congelado (frase 2) aunque fuera arda
    frio = seg(t, m[2] + 0.8, m[2] + 1.8)
    sx, sy = 500 + 18 * math.sin(t * 0.6), 600 + 16 * math.sin(t * 1.3)
    s.append(subidin(sx, sy, 0.88, t, ang=4 * math.sin(t * 1.1), fuego=0.3 * (1 - frio), frio=frio,
                     mira=seg(t, 0.4, 1.0) * (1 - seg(t, m[1], m[1] + 0.5))))
    s.append(copos_alrededor(sx, sy, t, frio))
    s.append(destellos(sx, sy, seg(t, m[2] + 1.0, m[2] + 2.6), 12, 260, "#dff8ff"))
    # una partícula ardiente choca con Subidín… y casi no pasa nada (frase 4)
    ch = seg(t, m[4] + 0.6, m[4] + 2.2)
    if 0 < ch < 1:
        px, py = lerp(1300, sx + 70, ch), lerp(320, sy - 60, ch)
        s.append(particula(px, py, 13, 1, t, 0))
    s.append(destellos(sx + 70, sy - 60, seg(t, m[4] + 2.2, m[4] + 3.0), 8, 90, "#ffcf5a"))
    s.append(altimetro(t, 4, 5))
    return "".join(s)


# ================= despedida =================
def esc_final(t, dur, m):
    k = seg(t, 0, 4)
    s = [cielo(mix("#ff9a6b", "#ff7a5c", k), mix("#ffe7a8", "#ffc98a", k), "atar")]
    s.append(f"<circle cx='960' cy='{lerp(560, 650, k):.0f}' r='130' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (cx, cy, sc) in enumerate([(200, 380, 1.1), (1300, 460, 0.8)]):
        s.append(nube((cx + t * 14 * (1 + i * 0.3)) % 2300 - 300, cy, sc, "#ffe9d6"))
    s.append(casas_suelo(800))
    ex = lerp(380, 560, seg(t, 0, 3)) + 20 * math.sin(t * 1.3)
    ey = lerp(-200, 520, seg(t, 0, 3.2)) + 22 * math.sin(t * 2.2)
    s.append(subidin(ex, ey, 0.82, t, ang=6 * math.sin(t * 1.7), fuego=0.3, guino=(m[3] + 0.4 < t < m[3] + 0.8)))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,330) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='330' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, 330, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, 330, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(900, 345, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, 350, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1180, 330, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Dónde está el aire a 2.000 grados?", "escena": esc_intro, "susc": 3,
     "frases": ["Encima de tu cabeza hay aire a dos mil grados… ¡y aun así te morirías de frío!",
                "¿Cómo es posible? Lo verás en la última parada, ¡y te va a dejar con la boca abierta!",
                "Hoy subimos hasta el espacio con Subidín, nuestro ascensorcito volador.",
                "¡Suscríbete a Mundo Curioso cinco mil y sube con nosotros!"]},
    {"titulo": "1. El ave que voló más alto", "escena": esc_buitre, "tarjeta": "CAPÍTULO 1 · EL AVE MÁS ALTA",
     "frases": ["Primera parada: once kilómetros de altura, por encima de las nubes. Aquí vuelan los aviones.",
                "Hace muchísimo frío y casi no hay aire… pero mira quién pasa por ahí.",
                "¡Es un buitre moteado, un ave enorme de África!",
                "En mil novecientos setenta y tres, uno de ellos chocó con un avión a once mil trescientos metros, sobre Costa de Marfil.",
                "El avión aterrizó sin problemas, y es el vuelo más alto de un ave que se ha registrado."],
     "grandes": {3: "11.300 m"}, "extra": 0.8},
    {"titulo": "2. El escudo de 3 milímetros", "escena": esc_ozono, "tarjeta": "CAPÍTULO 2 · EL ESCUDO INVISIBLE",
     "frases": ["Segunda parada: unos veinticinco kilómetros. El cielo ya se ve azul oscuro.",
                "Aquí está la capa de ozono, el escudo que frena gran parte de los rayos ultravioleta del sol.",
                "Parece enorme, porque ocupa muchos kilómetros de cielo.",
                "Pero si apretáramos todo ese ozono como el aire del suelo, la capa mediría solo unos tres milímetros…",
                "¡Tan fina como dos monedas, una encima de otra!"],
     "grandes": {3: "3 mm"}, "extra": 1.2},
    {"titulo": "3. Nubes con polvo de meteorito", "escena": esc_nubes, "tarjeta": "CAPÍTULO 3 · NUBES QUE BRILLAN",
     "frases": ["Tercera parada: más de ochenta kilómetros. Abajo ya es de noche, pero aquí pasa algo precioso.",
                "Unas nubes brillan con un azul eléctrico: son las nubes noctilucentes, las más altas de la Tierra.",
                "Están hechas de hielo… pero ¿cómo se forma hielo tan arriba?",
                "Gracias a las estrellas fugaces: al quemarse, dejan un polvo finísimo, como humo.",
                "Y alrededor de esas motitas, el agua se congela. ¡Son nubes con semillas de meteorito!"],
     "grandes": {1: "83 km"}, "extra": 1.5},
    {"titulo": "4. El espacio está a una hora en coche", "escena": esc_karman, "tarjeta": "CAPÍTULO 4 · LA FRONTERA",
     "frases": ["Cuarta parada: cien kilómetros. El cielo se ha vuelto negro como la noche.",
                "Esta es la línea de Kármán, la frontera que se suele usar para decir dónde empieza el espacio.",
                "Y está mucho más cerca de lo que crees.",
                "Si un coche pudiera ir hacia arriba a cien kilómetros por hora, ¡llegaría al espacio en una hora!",
                "Pero lo que nos espera más arriba es todavía más raro…"],
     "grandes": {3: "1 HORA"}, "extra": 0.8},
    {"titulo": "5. El aire a 2.000 grados que te congela", "escena": esc_termosfera, "tarjeta": "CAPÍTULO 5 · FUEGO QUE CONGELA",
     "frases": ["Última parada: la termosfera, a unos cuatrocientos kilómetros. Mira, ¡por ahí pasa la Estación Espacial!",
                "El sol calienta tanto el poquito aire que queda que puede pasar de dos mil grados.",
                "¡Más que la lava de un volcán! Y, sin embargo, si salieras ahí fuera… ¡te congelarías!",
                "¿Por qué? Porque ese aire es tan finito que casi no tiene partículas, y están muy separadas.",
                "Cada una arde, pero son tan poquitas que casi no te tocan, así que no te pueden pasar su calor."],
     "grandes": {1: "2.000 °C", 2: "¡TE CONGELARÍAS!"}, "extra": 1.5},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje del suelo al espacio. Subidín ya vuelve a casa.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
