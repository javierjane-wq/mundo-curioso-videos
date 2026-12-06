"""Episodio: "Gigantes de la prehistoria (y ninguno es un dinosaurio)" con Amonín, un amonites viajero del tiempo
(personaje original).

Datos (verificados el 06-12-2026):
- Megalodón: sus dientes podían llegar a 18 cm («Megalodon teeth can reach 18 centimetres long»; el mayor diente
  hallado mide casi 18 cm) y, según los dientes, medía como máximo unos 15-18 m (un estudio de 2025 sugiere hasta
  24,3 m); vivió desde hace unos 23 millones de años hasta hace unos 3,6 millones (Natural History Museum de Londres
  «Megalodon: the truth about the largest shark that ever lived»; Florida Museum «Five facts about megalodon»:
  «grew up to 60 feet long», vivió de hace unos 20 a unos 3 millones de años).
- Titanoboa: la serpiente más grande conocida; unos 13 m y unos 1.135 kg (1,25 t), vivió hace 58-60 millones de
  años en la selva de lo que hoy es la mina de carbón del Cerrejón (Colombia); para crecer tanto, el clima debía
  tener una temperatura media anual de 30-34 °C (Queen Mary University of London, nota de prensa 04-02-2009, Head
  et al., Nature 2009; Britannica «Titanoboa»; Smithsonian Magazine «Discovering the Titanoboa»).
- Quetzalcoatlus northropi: pterosaurio de hace 68-66 millones de años con alas de unos 11 m, «the same as a small
  aeroplane»; de pie era casi tan alto como una jirafa; hasta 250 kg; los pterosaurios no son dinosaurios
  (Natural History Museum de Londres «The truth about pterosaurs»). Para despegar se agachaba y se impulsaba de
  un salto unos 2,4 m («launched itself eight feet in the air») (Smithsonian Magazine 2021, estudios del Journal of
  Vertebrate Paleontology).
- Las meganeuras (grifoflies, parientes de las libélulas) de hace unos 300 millones de años tenían alas de hasta
  71 cm; una teoría para su tamaño es que el aire tenía más oxígeno que hoy (Natural History Museum de Londres
  «Griffinflies: the earliest flying insects»; BioNumbers Harvard: unas 3 veces las mayores libélulas actuales).
- Arthropleura: milpiés gigante de hace unos 326 millones de años, de unos 2,7 m y unos 50 kg, el artrópodo más
  grande conocido, «del tamaño de un coche»; el fósil, un trozo de unos 75 cm, apareció en un bloque de arenisca
  caído de un acantilado en la playa de Howick Bay (Northumberland, Inglaterra) (Universidad de Cambridge «Giant
  millipede» 2021, Davies et al., Journal of the Geological Society; Natural History Museum de Londres «The
  world's largest arthropod was a car-sized millipede»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-06-historia"
TITULO = "Gigantes de la prehistoria"
VOZ = "em_santa"
VELOCIDAD = 0.97
MUSICA = 26

W, H = 1920, 1080
rng = np.random.default_rng(1206)
PART = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5), rng.uniform(8, 25)) for _ in range(60)]
ESTRELLAS = [(rng.uniform(0, 1), rng.uniform(0, 2 * math.pi), rng.uniform(2, 5)) for _ in range(60)]
O2 = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(8, 22), rng.uniform(0.05, 0.12)) for _ in range(40)]
FANT = "#ffffff"

PAUSA_V, COLA_V = 0.45, 1.3


def pos(frases, m, dur, k, sub, extra=0.0):
    """Segundo (dentro del capítulo) en el que se dice `sub` en la frase k (aproximado por letras)."""
    f = frases[k]
    fin = m[k + 1] - PAUSA_V if k + 1 < len(m) else dur - COLA_V - extra
    i = f.find(sub)
    return m[k] + (fin - m[k]) * (max(0, i) / len(f))


# ================= protagonista =================
def amonin(x, y, s, t, ang=0.0, guino=False, sorpresa=0.0, anillo=1.0, op=1.0, mira=1):
    """Amonín: amonites (concha en espiral con costillas) con cabecita rosa, ojos grandes y tentáculos.
    Lleva un anillo dorado del tiempo que gira a su alrededor."""
    parp = 0.12 if ((t % 3.6) < 0.13 or guino) else 1.0
    bam = 4 * math.sin(t * 2.3)
    g = [f"<g transform='translate({x:.1f},{y + bam:.1f}) rotate({ang:.1f}) scale({s * mira:.3f},{s:.3f})' opacity='{op:.2f}'>"]
    g.append("<ellipse cx='10' cy='150' rx='120' ry='14' fill='#000' opacity='0.10'/>")
    if anillo > 0:
        g.append(f"<ellipse cx='10' cy='10' rx='190' ry='46' fill='none' stroke='#ffd23f' stroke-width='9' opacity='{0.75 * anillo:.2f}' "
                 f"transform='rotate(-14)' stroke-dasharray='40 18' stroke-dashoffset='{(t * 120) % 58:.0f}'/>")
    # tentáculos
    for i in range(6):
        bx = 70 + i * 17
        w = 14 * math.sin(t * 4 + i * 0.9)
        d = f"M{bx} 60 q{w:.0f} 30 {-6 + w * 0.3:.0f} 62 q{-w:.0f} 22 {4:.0f} 44"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='19' stroke-linecap='round'/>"
                 f"<path d='{d}' fill='none' stroke='#ff9fb6' stroke-width='10' stroke-linecap='round'/>")
    # concha
    g.append(f"<circle cx='-30' cy='0' r='112' fill='#f4cf92' stroke='{INK}' stroke-width='{LW}'/>")
    for a in range(0, 360, 18):
        r = math.radians(a)
        g.append(f"<line x1='{-30 + 84 * math.cos(r):.1f}' y1='{84 * math.sin(r):.1f}' x2='{-30 + 106 * math.cos(r):.1f}' y2='{106 * math.sin(r):.1f}' "
                 f"stroke='#c4843f' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<circle cx='-26' cy='-4' r='80' fill='#f8dcaa' stroke='{INK}' stroke-width='6'/>")
    for a in range(10, 370, 26):
        r = math.radians(a)
        g.append(f"<line x1='{-26 + 56 * math.cos(r):.1f}' y1='{-4 + 56 * math.sin(r):.1f}' x2='{-26 + 75 * math.cos(r):.1f}' y2='{-4 + 75 * math.sin(r):.1f}' "
                 f"stroke='#d49655' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='-22' cy='-7' r='51' fill='#fbe6c2' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='-19' cy='-9' r='27' fill='#fdefd6' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle cx='-17' cy='-10' r='9' fill='#e8b673' stroke='{INK}' stroke-width='4'/>")
    # cabeza que sale de la boca de la concha
    g.append(f"<path d='M52 -30 Q120 -62 172 -12 Q196 38 160 76 Q108 100 58 72 Q34 20 52 -30 Z' fill='#ff9fb6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("<ellipse cx='92' cy='50' rx='14' ry='9' fill='#ff6f91' opacity='0.6'/><ellipse cx='164' cy='46' rx='10' ry='8' fill='#ff6f91' opacity='0.6'/>")
    for ex in (106, 150):
        g.append(f"<circle cx='{ex}' cy='12' r='{20 + 4 * sorpresa:.0f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<g transform='translate({ex + 4},{14}) scale(1,{parp})'><circle r='10' fill='{INK}'/><circle cx='-4' cy='-4' r='4' fill='#fff'/></g>")
    if sorpresa > 0.3:
        g.append(f"<ellipse cx='130' cy='60' rx='10' ry='{6 + 8 * sorpresa:.0f}' fill='#7a1f35' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M116 52 Q130 66 146 52' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    if anillo > 0:   # chispa que recorre el anillo por delante
        a = t * 3
        px, py = 10 + 190 * math.cos(a), 10 + 46 * math.sin(a)
        rr = math.radians(-14)
        qx, qy = px * math.cos(rr) - py * math.sin(rr), px * math.sin(rr) + py * math.cos(rr)
        if math.sin(a) > 0:
            g.append(f"<circle cx='{qx:.0f}' cy='{qy:.0f}' r='12' fill='#fff6a8' stroke='{INK}' stroke-width='4' opacity='{anillo:.2f}'/>")
    g.append("</g>")
    return "".join(g)


# ================= piezas comunes =================
def cielo(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def nube(x, y, sc, op=1.0, col="#fff"):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def nubes(t, ys=(250, 190, 330), vel=14, col="#fff", op=0.95):
    s = []
    for i, (cx, sc) in enumerate([(300, 1.2), (1000, 0.9), (1650, 1.0)]):
        x = (cx + t * vel * (1 + i * 0.3)) % 2300 - 300
        s.append(nube(x, ys[i], sc, op, col))
    return "".join(s)


def suelo(y, col, col2=None):
    col2 = col2 or mix(col, "#000000", 0.18)
    return (f"<path d='M0 {y} Q300 {y - 25} 640 {y - 5} T1280 {y - 10} T1920 {y} L1920 1080 L0 1080 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M0 {y + 90} Q320 {y + 65} 700 {y + 85} T1400 {y + 80} T1920 {y + 90} L1920 1080 L0 1080 Z' fill='{col2}'/>")


def helecho(x, y, s, t, col="#4caf50", fase=0.0, agita=0.0):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    osc = mix(col, "#000000", 0.25)
    for i, a in enumerate((-62, -35, -10, 14, 40, 64)):
        aa = a + 5 * math.sin(t * 1.3 + i + fase) + agita * 14 * math.sin(t * 17 + i)
        g.append(f"<g transform='rotate({aa:.1f})'>"
                 f"<path d='M0 0 Q-34 -110 0 -230 Q34 -110 0 0 Z' fill='{col if i % 2 else osc}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M0 -10 L0 -215' stroke='{INK}' stroke-width='4'/>"
                 + "".join(f"<path d='M0 {-40 - k * 36} l{-16 + 2 * k} -14 M0 {-40 - k * 36} l{16 - 2 * k} -14' stroke='{INK}' stroke-width='3'/>" for k in range(5))
                 + "</g>")
    g.append("</g>")
    return "".join(g)


def cica(x, y, s, t, col="#3f9a48", tronco="#8d6e4a"):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    g.append(f"<path d='M-30 0 Q-38 -150 -18 -300 L18 -300 Q38 -150 30 0 Z' fill='{tronco}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k in range(7):
        yy = -30 - k * 40
        g.append(f"<path d='M{-28 + k} {yy} Q0 {yy - 18} {28 - k} {yy}' fill='none' stroke='{INK}' stroke-width='5'/>")
    for i, a in enumerate((-80, -50, -20, 10, 40, 70, 100, 130)):
        aa = a + 4 * math.sin(t * 1.1 + i) - 25
        g.append(f"<g transform='translate(0,-300) rotate({aa:.1f})'><path d='M0 0 Q90 -40 200 10 Q100 -5 0 0 Z' fill='{col if i % 2 else mix(col, '#000000', 0.2)}' "
                 f"stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    g.append("</g>")
    return "".join(g)


def conifera(x, y, s, t, col="#2f7d4a"):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>",
         f"<rect x='-16' y='-420' width='32' height='420' fill='#7a5638' stroke='{INK}' stroke-width='{LW}'/>"]
    for k, (yy, ww) in enumerate(((-420, 90), (-350, 140), (-280, 170), (-210, 190))):
        sw = 4 * math.sin(t * 0.9 + k)
        g.append(f"<path d='M{-ww} {yy + 30 + sw:.0f} Q0 {yy - 40} {ww} {yy + 30 - sw:.0f} Q0 {yy + 10} {-ww} {yy + 30 + sw:.0f} Z' "
                 f"fill='{col if k % 2 else mix(col, '#000000', 0.15)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def lepidodendron(x, y, s, t, col="#5b7f3a"):
    """Árbol escamoso del Carbonífero: tronco alto con dibujo de rombos y copa que se bifurca."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    g.append(f"<path d='M-34 0 L-26 -560 L26 -560 L34 0 Z' fill='#7d8a4e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k in range(13):
        yy = -30 - k * 40
        off = 13 if k % 2 else 0
        for xx in (-20, 6):
            g.append(f"<path d='M{xx + off} {yy} l10 -14 l10 14 l-10 14 Z' fill='#6a7742' stroke='{INK}' stroke-width='3'/>")
    sw = 3 * math.sin(t * 0.8 + x)
    for (x0, y0, x1, y1) in ((0, -560, -90, -680), (0, -560, 90, -690), (-90, -680, -150, -760), (-90, -680, -40, -780),
                             (90, -690, 40, -790), (90, -690, 160, -770)):
        g.append(f"<path d='M{x0} {y0} L{x1 + sw:.0f} {y1}' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
                 f"<path d='M{x0} {y0} L{x1 + sw:.0f} {y1}' stroke='#7d8a4e' stroke-width='14' stroke-linecap='round'/>")
    for (cx, cy) in ((-150, -760), (-40, -780), (40, -790), (160, -770)):
        g.append(f"<ellipse cx='{cx + sw:.0f}' cy='{cy - 30}' rx='46' ry='70' fill='{col}' stroke='{INK}' stroke-width='7'/>"
                 + "".join(f"<path d='M{cx + sw - 30:.0f} {cy - 60 + k * 22} l60 0' stroke='{mix(col, '#000000', 0.3)}' stroke-width='5'/>" for k in range(4)))
    g.append("</g>")
    return "".join(g)


def destellos(cx, cy, k, n=10, r=220, col="#fff6a8"):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for i in range(n):
        a = i / n * 2 * math.pi
        d = r * (0.4 + 0.6 * k)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        e = 18 * (1 - k) + 6
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' "
                 f"fill='{col}' stroke='{INK}' stroke-width='2' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def remolino(cx, cy, k, t, r=900):
    """Espiral del tiempo (fondo de los saltos): brazos de colores que giran."""
    if k <= 0.01:
        return ""
    s = [f"<g opacity='{k:.2f}'>"]
    cols = ["#f15bb5", "#00bbf9", "#fee440", "#00f5d4", "#9b5de5", "#ff8a3d"]
    for b in range(6):
        pts = []
        for i in range(60):
            u = i / 59
            a = b * math.pi / 3 + u * 5.5 + t * 1.6
            rr = r * u ** 1.4
            pts.append(f"{cx + rr * math.cos(a):.0f},{cy + rr * math.sin(a) * 0.7:.0f}")
        s.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{cols[b]}' stroke-width='{38 * k:.0f}' stroke-linecap='round' opacity='0.8'/>")
    s.append("</g>")
    return "".join(s)


def destello_tiempo(t, a, b):
    """Fogonazo blanco con espiral al saltar de época (entre a y b)."""
    k = seg(t, a, (a + b) / 2) * (1 - seg(t, (a + b) / 2, b))
    if k <= 0:
        return ""
    return remolino(960, 540, k, t * 3) + f"<rect width='{W}' height='{H}' fill='#fff' opacity='{0.8 * k:.2f}'/>"


def fantasma(contenido, op):
    """Silueta de comparación: blanca, translúcida y con borde discontinuo."""
    if op <= 0.01:
        return ""
    return (f"<g opacity='{0.8 * op:.2f}' fill='{FANT}' fill-opacity='0.6'>{contenido}</g>")


def autobus(x, y, w):
    """Silueta de autobús (x = parte trasera, y = suelo, w = largo)."""
    h = w * 0.24
    s = [f"<rect x='{x:.0f}' y='{y - h:.0f}' width='{w:.0f}' height='{h * 0.88:.0f}' rx='18' stroke='{INK}' stroke-width='6' stroke-dasharray='22 12'/>"]
    for i in range(6):
        s.append(f"<rect x='{x + 30 + i * w * 0.14:.0f}' y='{y - h * 0.86:.0f}' width='{w * 0.1:.0f}' height='{h * 0.3:.0f}' rx='6' fill='#9fc4e8' fill-opacity='1'/>")
    for wx in (x + w * 0.18, x + w * 0.8):
        s.append(f"<circle cx='{wx:.0f}' cy='{y - h * 0.1:.0f}' r='{h * 0.16:.0f}' fill='#555' fill-opacity='1' stroke='{INK}' stroke-width='5'/>")
    return "".join(s)


def coche(x, y, w, mini=False):
    """Silueta de coche visto de lado (x = parte trasera, y = suelo, w = largo)."""
    h = w * (0.55 if mini else 0.36)
    techo = (f"M{x + w * 0.12:.0f} {y - h * 0.5:.0f} Q{x + w * 0.2:.0f} {y - h:.0f} {x + w * 0.5:.0f} {y - h:.0f} "
             f"Q{x + w * 0.72:.0f} {y - h:.0f} {x + w * 0.84:.0f} {y - h * 0.5:.0f} Z")
    s = [f"<path d='{techo}' stroke='{INK}' stroke-width='6' stroke-dasharray='20 10'/>",
         f"<rect x='{x:.0f}' y='{y - h * 0.55:.0f}' width='{w:.0f}' height='{h * 0.42:.0f}' rx='{h * 0.15:.0f}' stroke='{INK}' stroke-width='6' stroke-dasharray='20 10'/>",
         f"<path d='M{x + w * 0.2:.0f} {y - h * 0.55:.0f} Q{x + w * 0.26:.0f} {y - h * 0.9:.0f} {x + w * 0.47:.0f} {y - h * 0.9:.0f} L{x + w * 0.47:.0f} {y - h * 0.55:.0f} Z' fill='#9fc4e8' fill-opacity='1'/>",
         f"<path d='M{x + w * 0.53:.0f} {y - h * 0.55:.0f} L{x + w * 0.53:.0f} {y - h * 0.9:.0f} Q{x + w * 0.7:.0f} {y - h * 0.9:.0f} {x + w * 0.76:.0f} {y - h * 0.55:.0f} Z' fill='#9fc4e8' fill-opacity='1'/>"]
    for wx in (x + w * 0.2, x + w * 0.8):
        s.append(f"<circle cx='{wx:.0f}' cy='{y - h * 0.13:.0f}' r='{h * 0.17:.0f}' fill='#555' fill-opacity='1' stroke='{INK}' stroke-width='5'/>")
    return "".join(s)


def regla(x0, x1, y, k, t):
    """Cinta métrica amarilla que se despliega de x0 a x1 (k de 0 a 1)."""
    if k <= 0:
        return ""
    xe = lerp(x0, x1, k)
    s = [f"<rect x='{x0:.0f}' y='{y - 22:.0f}' width='{xe - x0:.0f}' height='44' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>"]
    n = int((xe - x0) / 25)
    for i in range(1, n + 1):
        xx = x0 + i * 25
        s.append(f"<line x1='{xx:.0f}' y1='{y - 22:.0f}' x2='{xx:.0f}' y2='{y - (2 if i % 4 == 0 else 10):.0f}' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<rect x='{xe - 20:.0f}' y='{y - 34:.0f}' width='40' height='68' rx='10' fill='#e8382f' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def agua(p, t, idg="ag", rayos=True):
    top = mix(mix("#5cc9f0", "#0d5a9c", clamp(p * 2)), "#030b1c", clamp((p - 0.5) * 2))
    bot = mix(mix("#1e8fd0", "#073766", clamp(p * 2)), "#01040c", clamp((p - 0.5) * 2))
    s = [f"<defs><linearGradient id='{idg}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='1' stop-color='{bot}'/></linearGradient>"
         "<linearGradient id='ray' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff' stop-opacity='0.35'/>"
         "<stop offset='1' stop-color='#fff' stop-opacity='0'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#{idg})'/>"]
    if rayos:
        for i in range(6):
            x = 150 + i * 330 + 60 * math.sin(t * 0.4 + i)
            s.append(f"<path d='M{x - 40:.0f} 0 L{x + 60:.0f} 0 L{x + 260:.0f} {H} L{x + 60:.0f} {H} Z' fill='url(#ray)' opacity='{0.5 + 0.3 * math.sin(t * 0.7 + i * 2):.2f}'/>")
    for x, y, r, v in PART:
        yy = (y + t * v) % H
        s.append(f"<circle cx='{x + 12 * math.sin(t * 0.5 + x):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#e8f6ff' opacity='0.3'/>")
    return "".join(s)


def burbujas(t, x, y, n=8, sube=320, tam=1.0, fase=0.0):
    s = []
    for i in range(n):
        k = ((t * 0.9 + i / n + fase) % 1)
        bx = x + 22 * math.sin(t * 3 + i * 1.7) - i * 4
        by = y - k * sube
        r = (5 + (i % 4) * 3) * tam * (0.6 + k)
        s.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{r:.1f}' fill='#d8f3ff' fill-opacity='0.35' stroke='#ffffff' stroke-width='3' opacity='{1 - k:.2f}'/>")
    return "".join(s)


# ================= los gigantes =================
def megalodon(x, y, s, t, boca=0.0, dirx=-1, sil=None):
    """Tiburón enorme: hocico cónico, aleta dorsal triangular, cola en media luna, branquias y vientre claro."""
    c = 14 * math.sin(t * 3)
    cu = sil or "#7d8fa3"; cl = sil or "#e9eef2"; os_ = sil or "#5f7185"
    bo = 50 * boca
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    g.append(f"<path d='M-280 0 L-430 {-175 + c:.0f} L-385 {-5 + c * 0.3:.0f} L-420 {140 + c:.0f} Z' fill='{os_}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-40 -92 L30 -240 L110 -88 Z' fill='{os_}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-230 -40 L-250 -95 L-200 -50 Z M-220 45 L-240 90 L-190 50 Z' fill='{os_}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    cuerpo = (f"M-300 0 Q-160 -110 110 -100 Q290 -90 350 -20 Q360 0 345 15 L{290 - bo * 0.2:.0f} {35 + bo * 0.3:.0f} "
              f"Q{250:.0f} {70 + bo:.0f} 150 {78 + bo * 0.6:.0f} Q-120 95 -300 0 Z")
    if boca > 0.05 and not sil:
        g.append(f"<path d='M345 15 L300 {34 + bo * 0.2:.0f} Q240 {78 + bo:.0f} 150 {80 + bo * 0.6:.0f} L180 40 Q280 20 345 15 Z' fill='#5a1d26' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='{cuerpo}' fill='{cu}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    if not sil:
        g.append("<path d='M-250 25 Q-40 75 330 18 Q290 50 200 72 Q-60 95 -250 25 Z' fill='#e9eef2'/>")
        g.append(f"<path d='{cuerpo}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        for i in range(5):
            gx = 140 + i * 22
            g.append(f"<path d='M{gx} -30 Q{gx - 12} 5 {gx} 40' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
        if boca > 0.05:
            for i in range(6):
                tx = 210 + i * 22
                g.append(f"<path d='M{tx} {28 - i * 2} l9 {14 + 8 * boca:.0f} l9 {-14 - 8 * boca:.0f} Z' fill='#fff' stroke='{INK}' stroke-width='3'/>")
        g.append(f"<circle cx='262' cy='-28' r='13' fill='{INK}'/><circle cx='258' cy='-32' r='4' fill='#fff'/>")
    g.append(f"<path d='M60 60 L0 {175 + c * 0.4:.0f} L140 70 Z' fill='{os_}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def diente(cx, cy, h):
    """Diente de megalodón: corona triangular aserrada y raíz oscura (alto h)."""
    k = h / 360
    s = [f"<g transform='translate({cx:.0f},{cy:.0f}) scale({k:.3f})'>"]
    s.append(f"<path d='M-150 -170 Q0 -215 150 -170 L135 -120 L-135 -120 Z' fill='#7a5a3e' stroke='{INK}' stroke-width='9' stroke-linejoin='round'/>")
    borde_i = " ".join(f"L{-135 + i * 13.5 + (4 if i % 2 else -4):.0f} {-120 + i * 31:.0f}" for i in range(1, 10))
    borde_d = " ".join(f"L{i * 13.5 + (4 if i % 2 else -4):.0f} {190 - i * 31:.0f}" for i in range(1, 10))
    s.append(f"<path d='M-135 -120 {borde_i} L0 190 {borde_d} L135 -120 Z' fill='#eae3d2' stroke='{INK}' stroke-width='9' stroke-linejoin='round'/>")
    s.append(f"<path d='M-40 -90 Q-20 40 0 150' fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.8'/>")
    s.append("</g>")
    return "".join(s)


def mano(cx, cy, h):
    """Mano abierta (alto h de la muñeca a la punta del dedo corazón)."""
    k = h / 360
    piel = "#f6c9a0"
    s = [f"<g transform='translate({cx:.0f},{cy:.0f}) scale({k:.3f})'>"]
    for (fx, fy, fh, ang) in ((-62, -40, 140, -8), (-20, -60, 168, -2), (22, -55, 158, 3), (62, -35, 128, 9)):
        s.append(f"<rect x='{fx - 18}' y='{fy - fh}' width='36' height='{fh + 40}' rx='18' fill='{piel}' stroke='{INK}' stroke-width='9' transform='rotate({ang},{fx},{fy})'/>")
    s.append(f"<rect x='-115' y='-40' width='40' height='120' rx='20' fill='{piel}' stroke='{INK}' stroke-width='9' transform='rotate(-38,-95,60)'/>")
    s.append(f"<path d='M-85 -45 L85 -45 Q95 60 70 120 L60 175 L-60 175 L-70 120 Q-95 60 -85 -45 Z' fill='{piel}' stroke='{INK}' stroke-width='9' stroke-linejoin='round'/>")
    s.append(f"<path d='M-50 30 Q0 60 50 20' fill='none' stroke='#d9a37a' stroke-width='6' stroke-linecap='round'/>")
    s.append("</g>")
    return "".join(s)


def serpiente_pts(hx, hy, largo, amp, t, n=40, fase=0.0):
    pts = []
    for i in range(n):
        u = i / (n - 1)
        x = hx + u * largo
        y = hy + amp * math.sin(u * 9 - t * 2.4 + fase) * min(1, u * 4)
        pts.append((x, y))
    return pts


def titanoboa(pts, t, ancho=62, lengua=0.0, sorpresa=0.0):
    """Serpiente gigante (cabeza en pts[0], mirando a la izquierda)."""
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    s = [f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{ancho + 18}' stroke-linecap='round' stroke-linejoin='round'/>",
         f"<path d='{d}' fill='none' stroke='#6b8f3a' stroke-width='{ancho}' stroke-linecap='round' stroke-linejoin='round'/>",
         f"<path d='{' '.join(('M' if i == 0 else 'L') + f'{x:.0f} {y + ancho * 0.22:.0f}' for i, (x, y) in enumerate(pts))}' fill='none' stroke='#c9c27a' stroke-width='{ancho * 0.35:.0f}' stroke-linecap='round'/>"]
    for i in range(2, len(pts) - 1, 2):
        x, y = pts[i]
        s.append(f"<ellipse cx='{x:.0f}' cy='{y - ancho * 0.12:.0f}' rx='{ancho * 0.36:.0f}' ry='{ancho * 0.22:.0f}' fill='#3d5a22' stroke='{INK}' stroke-width='4'/>")
    hx, hy = pts[0]
    x2, y2 = pts[1]
    ang = math.degrees(math.atan2(hy - y2, hx - x2))
    lg = 30 * lengua * abs(math.sin(t * 12))
    s.append(f"<g transform='translate({hx:.0f},{hy:.0f}) rotate({ang + 180:.1f}) scale(-1,1)'>"
             + (f"<path d='M-95 8 L{-95 - lg - 20:.0f} 8 l-14 -10 M{-95 - lg - 20:.0f} 8 l-14 10' stroke='#e8382f' stroke-width='6' fill='none' stroke-linecap='round'/>" if lengua > 0 else "")
             + f"<path d='M40 -40 Q-60 -55 -100 -5 Q-95 25 -60 38 Q20 45 40 40 Z' fill='#6b8f3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-95 10 Q-40 20 30 18' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
             f"<circle cx='-40' cy='-18' r='{15 + 5 * sorpresa:.0f}' fill='#ffe066' stroke='{INK}' stroke-width='5'/>"
             f"<ellipse cx='-40' cy='-18' rx='4' ry='12' fill='{INK}'/>"
             f"<circle cx='-86' cy='-12' r='4' fill='{INK}'/></g>")
    return "".join(s)


def quetzal_vuelo(x, y, s, t, aleteo=1.0, sil=None):
    """Quetzalcoatlus volando (visto de frente y desde abajo): alas enormes de piel, cuello largo y pico gigante."""
    cu = sil or "#d9874a"; ala = sil or "#f0b07a"; osc = sil or "#a85a2e"
    f = aleteo * 70 * math.sin(t * 2.2)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    for lado in (-1, 1):
        L = lado
        punta = (L * 640, -40 + f)
        codo = (L * 230, -60 + f * 0.35)
        d = (f"M{L * 40} -40 L{codo[0]:.0f} {codo[1]:.0f} L{punta[0]:.0f} {punta[1]:.0f} "
             f"Q{L * 470:.0f} {40 + f * 0.6:.0f} {L * 300} {70 + f * 0.25:.0f} Q{L * 160} 90 {L * 40} 60 Z")
        g.append(f"<path d='{d}' fill='{ala}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        g.append(f"<path d='M{L * 40} -40 L{codo[0]:.0f} {codo[1]:.0f} L{punta[0]:.0f} {punta[1]:.0f}' fill='none' stroke='{osc}' stroke-width='16' stroke-linecap='round' stroke-linejoin='round'/>")
        if not sil:
            for k in (0.35, 0.6, 0.82):
                g.append(f"<path d='M{lerp(codo[0], punta[0], k):.0f} {lerp(codo[1], punta[1], k):.0f} Q{L * (150 + 300 * k):.0f} {40 + f * 0.3:.0f} {L * (120 + 150 * k):.0f} {75:.0f}' "
                         f"fill='none' stroke='#d99060' stroke-width='5'/>")
            g.append(f"<path d='M{codo[0] - L * 6:.0f} {codo[1] - 4:.0f} l{L * 14} -26 M{codo[0]:.0f} {codo[1] - 2:.0f} l{L * 2} -30 M{codo[0] + L * 6:.0f} {codo[1]:.0f} l{-L * 10} -26' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='0' cy='10' rx='58' ry='80' fill='{cu}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-30 80 L-50 140 M30 80 L50 140' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    # cuello y cabeza (de perfil, mirando a la derecha)
    g.append(f"<path d='M10 -50 Q40 -150 110 -190' fill='none' stroke='{INK}' stroke-width='46' stroke-linecap='round'/>"
             f"<path d='M10 -50 Q40 -150 110 -190' fill='none' stroke='{cu}' stroke-width='30' stroke-linecap='round'/>")
    g.append(f"<g transform='translate(110,-195) rotate(12)'>"
             f"<path d='M-30 -20 L-90 -120 L-10 -40 Z' fill='{sil or '#e8382f'}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M-40 -25 Q0 -45 40 -20 L330 10 L40 22 Q0 30 -40 15 Z' fill='{sil or '#f3d38a'}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M40 4 L300 10' stroke='{INK}' stroke-width='4'/>"
             + ("" if sil else f"<circle cx='5' cy='-8' r='11' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='8' cy='-8' r='5' fill='{INK}'/>")
             + "</g>")
    g.append("</g>")
    return "".join(g)


def quetzal_pie(x, y, s, t, agacha=0.0, mira=0.0):
    """Quetzalcoatlus de pie a cuatro patas, con las alas plegadas como bastones, cuello muy largo hacia arriba.
    (x, y) = suelo bajo el cuerpo. Altura total ~540 a s=1."""
    a = agacha
    yb = -180 + 70 * a
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    # patas traseras
    g.append(f"<path d='M-70 {yb + 20:.0f} L-90 {-60 + 30 * a:.0f} L-70 0 M-30 {yb + 30:.0f} L-40 {-60 + 30 * a:.0f} L-20 0' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M-70 {yb + 20:.0f} L-90 {-60 + 30 * a:.0f} L-70 0 M-30 {yb + 30:.0f} L-40 {-60 + 30 * a:.0f} L-20 0' fill='none' stroke='#c2733a' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/>")
    # brazos-ala plegados (delante)
    for dx in (0, 34):
        g.append(f"<path d='M{60 + dx} {yb - 10:.0f} L{120 + dx} {-150 + 60 * a:.0f} L{100 + dx} 0' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round' stroke-linejoin='round'/>"
                 f"<path d='M{60 + dx} {yb - 10:.0f} L{120 + dx} {-150 + 60 * a:.0f} L{100 + dx} 0' fill='none' stroke='#a85a2e' stroke-width='16' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<path d='M{60} {yb - 10:.0f} L120 {-150 + 60 * a:.0f} L{20} {yb + 40:.0f} Z' fill='#f0b07a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<ellipse cx='0' cy='{yb:.0f}' rx='100' ry='62' fill='#d9874a' stroke='{INK}' stroke-width='{LW}' transform='rotate(-18,0,{yb:.0f})'/>")
    # cuello y cabeza
    nx, ny = 70 + 20 * a + 30 * mira, -470 + 160 * a
    g.append(f"<path d='M60 {yb - 30:.0f} Q90 {yb - 160:.0f} {nx:.0f} {ny:.0f}' fill='none' stroke='{INK}' stroke-width='48' stroke-linecap='round'/>"
             f"<path d='M60 {yb - 30:.0f} Q90 {yb - 160:.0f} {nx:.0f} {ny:.0f}' fill='none' stroke='#d9874a' stroke-width='32' stroke-linecap='round'/>")
    g.append(f"<g transform='translate({nx:.0f},{ny:.0f}) rotate({30 + 20 * a:.0f})'>"
             f"<path d='M-30 -20 L-100 -110 L-10 -40 Z' fill='#e8382f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M-40 -25 Q0 -45 40 -20 L300 10 L40 22 Q0 30 -40 15 Z' fill='#f3d38a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M40 4 L270 10' stroke='{INK}' stroke-width='4'/>"
             f"<circle cx='5' cy='-8' r='12' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='9' cy='-8' r='6' fill='{INK}'/></g>")
    g.append("</g>")
    return "".join(g)


def jirafa(x, y, h):
    """Silueta de jirafa (x = patas, y = suelo, h = altura hasta los cuernos)."""
    k = h / 540
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({k:.3f})'>"
            f"<rect x='-110' y='-250' width='26' height='250' rx='10'/><rect x='-70' y='-250' width='26' height='250' rx='10'/>"
            f"<rect x='60' y='-260' width='26' height='260' rx='10'/><rect x='100' y='-260' width='26' height='260' rx='10'/>"
            f"<path d='M-130 -230 Q-140 -330 -20 -330 L120 -345 Q150 -300 130 -230 Z'/>"
            f"<path d='M80 -330 L150 -500 L190 -490 L130 -300 Z'/>"
            f"<path d='M140 -500 Q170 -540 230 -500 Q240 -470 210 -468 Q170 -470 140 -480 Z'/>"
            f"<rect x='150' y='-540' width='10' height='36'/><rect x='172' y='-542' width='10' height='38'/>"
            f"<path d='M-128 -300 Q-170 -260 -160 -200' stroke='#fff' stroke-width='10' fill='none'/></g>")


def avioneta(cx, cy, env):
    """Silueta de avioneta vista desde arriba, morro hacia arriba; env = envergadura."""
    k = env / 1280
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({k:.3f})'>"
            f"<rect x='-640' y='-60' width='1280' height='110' rx='40'/>"
            f"<path d='M-55 -260 Q0 -320 55 -260 L45 420 L-45 420 Z'/>"
            f"<rect x='-230' y='360' width='460' height='70' rx='25'/>"
            f"<rect x='-160' y='-300' width='320' height='16' rx='8'/></g>")


def dinosilueta(x, y, s, t, col="#3d2a52"):
    paso = 12 * math.sin(t * 4)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-200 -150 Q-60 -200 40 -170 Q90 -230 150 -220 Q190 -205 170 -180 Q130 -170 110 -150 Q80 -100 40 -90 "
            f"L{30 + paso:.0f} 0 L{0 + paso:.0f} 0 L0 -90 L-40 -95 L{-50 - paso:.0f} 0 L{-80 - paso:.0f} 0 L-80 -100 Q-140 -110 -200 -150 Z' fill='{col}'/></g>")


def meganeura(x, y, s, t, ang=0.0, alas=1.0, dirx=1):
    """Grifo-libélula gigante: abdomen largo segmentado, tórax, ojos compuestos y 4 alas transparentes con venas."""
    ab = 0.35 + 0.65 * abs(math.sin(t * 22)) if alas else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    for (ox, ya, lado) in ((-10, -1, 1), (20, -1, 1), (-10, 1, -1), (20, 1, -1)):
        if ya < 0:
            sy = ab
        else:
            sy = ab * 0.85
        g.append(f"<g transform='translate({ox},0) scale(1,{ya * sy:.3f})'>"
                 f"<path d='M0 0 Q-40 -120 -30 -330 Q10 -350 40 -320 Q50 -120 18 0 Z' fill='#d6f1ff' fill-opacity='0.55' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M8 -10 L0 -320 M14 -40 L30 -300 M4 -100 L-20 -250' stroke='#6aa8c8' stroke-width='3' fill='none'/>"
                 + "".join(f"<path d='M{-24 + i} {-60 - i * 50} L{34 - i // 2} {-60 - i * 50}' stroke='#6aa8c8' stroke-width='2'/>" for i in range(5))
                 + "</g>")
    # abdomen
    g.append(f"<path d='M-20 0 Q-200 6 -420 14' fill='none' stroke='{INK}' stroke-width='42' stroke-linecap='round'/>"
             f"<path d='M-20 0 Q-200 6 -420 14' fill='none' stroke='#2f8f8f' stroke-width='28' stroke-linecap='round'/>")
    for i in range(9):
        xx = -60 - i * 40
        g.append(f"<path d='M{xx} {-10 + i * 0.5:.0f} l0 24' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='20' cy='0' rx='60' ry='36' fill='#3aa6a0' stroke='{INK}' stroke-width='{LW}'/>")
    # patas
    for i in range(3):
        g.append(f"<path d='M{i * 22} 25 l{-14 + i * 8} 40 l-10 14' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='96' cy='0' r='40' fill='#2f8f8f' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='108' cy='-16' r='22' fill='#7a3f9e' stroke='{INK}' stroke-width='5'/><circle cx='112' cy='18' r='20' fill='#7a3f9e' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='112' cy='-22' r='6' fill='#fff'/><circle cx='116' cy='12' r='5' fill='#fff'/>")
    g.append("</g>")
    return "".join(g)


def arthropleura(x, y, s, t, n=26, anda=1.0, sorpresa=0.0, ver=None):
    """Milpiés gigante visto de lado-arriba: placas anchas, patas en ola, antenas. Cabeza en (x, y), mira a la izquierda.
    Largo a s=1: ~1000 px. ver = cuántos segmentos se ven (los demás quedan fuera / tapados)."""
    ver = n if ver is None else ver
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    paso = 40
    segs = []
    for i in range(int(ver)):
        sx = 70 + i * paso
        sy = 8 * math.sin(i * 0.5 - t * 3 * anda)
        segs.append((sx, sy))
    for i, (sx, sy) in enumerate(reversed(segs)):
        j = len(segs) - 1 - i
        ancho = 60 if j < n - 3 else 60 - (j - (n - 4)) * 12
        fa = t * 9 * anda + j * 0.7
        for lado, dl in ((1, 0), (-1, 0.5)):
            lx = sx + 10 + 12 * math.sin(fa + dl * math.pi) * anda
            col = "#6b3d1f" if lado > 0 else "#4e2c16"
            g.append(f"<path d='M{sx + 4:.0f} {sy + 20:.0f} L{lx + 6:.0f} {sy + 62:.0f} L{lx - 4:.0f} {sy + 92:.0f}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>"
                     f"<path d='M{sx + 4:.0f} {sy + 20:.0f} L{lx + 6:.0f} {sy + 62:.0f} L{lx - 4:.0f} {sy + 92:.0f}' fill='none' stroke='{col}' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>")
        g.append(f"<path d='M{sx - 24:.0f} {sy - ancho:.0f} Q{sx + 4:.0f} {sy - ancho - 14:.0f} {sx + 30:.0f} {sy - ancho:.0f} L{sx + 30:.0f} {sy + 26:.0f} Q{sx + 4:.0f} {sy + 34:.0f} {sx - 24:.0f} {sy + 26:.0f} Z' "
                 f"fill='{'#8a5a33' if j % 2 else '#9b6a3e'}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        g.append(f"<path d='M{sx - 18:.0f} {sy - ancho + 12:.0f} Q{sx + 4:.0f} {sy - ancho + 2:.0f} {sx + 24:.0f} {sy - ancho + 12:.0f}' fill='none' stroke='#c99a62' stroke-width='6' stroke-linecap='round'/>"
                 f"<circle cx='{sx + 3:.0f}' cy='{sy - ancho * 0.35:.0f}' r='6' fill='#5d3a1e'/>")
    # cabeza
    hy = 8 * math.sin(-t * 3 * anda)
    ant = 12 * math.sin(t * 5)
    g.append(f"<path d='M30 {hy - 20:.0f} Q-20 {hy - 90 + ant:.0f} -80 {hy - 110 + ant:.0f} M40 {hy - 30:.0f} Q10 {hy - 120 - ant:.0f} -30 {hy - 150 - ant:.0f}' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    g.append(f"<path d='M70 {hy - 58:.0f} Q0 {hy - 60:.0f} -10 {hy - 10:.0f} Q0 {hy + 34:.0f} 70 {hy + 28:.0f} Z' fill='#7a4a28' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<circle cx='22' cy='{hy - 24:.0f}' r='{13 + 5 * sorpresa:.0f}' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='18' cy='{hy - 24:.0f}' r='6' fill='{INK}'/>")
    g.append(f"<path d='M-8 {hy + 6:.0f} q14 10 28 2' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def persona(x, y, s, col="#ff6b9a"):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-30 0 L-22 -70 M30 0 L22 -70' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
            f"<path d='M-40 -60 Q-45 -140 0 -145 Q45 -140 40 -60 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='-180' r='36' fill='#f6c9a0' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-36 -190 Q-30 -225 0 -222 Q34 -225 36 -190 Q20 -205 -36 -190 Z' fill='#5a3a22' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='-12' cy='-178' r='4' fill='{INK}'/><circle cx='12' cy='-178' r='4' fill='{INK}'/>"
            f"<ellipse cx='0' cy='-158' rx='7' ry='9' fill='#7a1f35'/></g>")


# ================= capítulos =================
def esc_intro(t, dur, m):
    """Espiral del tiempo; el milpiés gigante cruza desde el fotograma 0 y luego salen girando los demás gigantes."""
    s = ["<defs><radialGradient id='tun' cx='0.5' cy='0.5' r='0.75'><stop offset='0' stop-color='#fff6c8'/>"
         "<stop offset='0.12' stop-color='#ffb347'/><stop offset='0.45' stop-color='#7b2ff7'/><stop offset='1' stop-color='#170a33'/></radialGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#tun)'/>"]
    vel = 1 + 2.0 * seg(t, m[3] + 0.8, dur)
    s.append(remolino(960, 520, 0.55, t * 0.5 * vel, 1100))
    for k0, a, w in ESTRELLAS:
        k = (k0 + t * 0.35 * vel) % 1
        d1, d2 = 60 + k ** 2 * 1300, 60 + (k ** 2) * 1300 + 30 + 160 * k
        s.append(f"<line x1='{960 + d1 * math.cos(a):.0f}' y1='{520 + d1 * math.sin(a) * 0.62:.0f}' x2='{960 + d2 * math.cos(a):.0f}' "
                 f"y2='{520 + d2 * math.sin(a) * 0.62:.0f}' stroke='#fff' stroke-width='{w:.1f}' stroke-linecap='round' opacity='{min(1, k * 2):.2f}'/>")
    # frase 0: el milpiés gigante cruza sobre una "roca" y aparece la silueta de un coche a su lado
    sale = seg(t, m[1] - 0.2, m[1] + 0.8)
    if sale < 1:
        mx = lerp(1250, 520, seg(t, 0, m[1] + 0.5))
        my = 760 + 220 * sale
        s.append(f"<path d='M-40 {980 + 200 * sale:.0f} Q480 {820 + 200 * sale:.0f} 960 {840 + 200 * sale:.0f} T1960 {860 + 200 * sale:.0f} L1960 1200 L-40 1200 Z' fill='#5b4a3a' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(fantasma(coche(mx + 20, my + 85, 960, mini=True), seg(t, m[0] + 1.6, m[0] + 2.4) * (1 - sale)))
        s.append(arthropleura(mx, my, 0.92, t, n=24))
    # frase 1: Amonín llega desde el centro de la espiral
    ap = seg(t, m[1] - 0.4, m[1] + 1.0)
    # frase 2: los gigantes salen girando del remolino
    for (ini, f) in ((m[2] - 0.3, "tiburon"), (m[2] + 0.5, "serpiente"), (m[2] + 1.3, "quetzal"), (m[2] + 2.1, "libelula")):
        k = (t - ini) / 2.6
        if 0 <= k <= 1:
            esc = 0.12 + 0.9 * k ** 1.5
            lado = -1 if f in ("tiburon", "quetzal") else 1
            x = 960 + lado * 1000 * k ** 1.4
            y = 520 - 300 * k ** 1.2 + (260 * k if f in ("serpiente",) else 0)
            sil = "#2a1458"
            if f == "tiburon":
                d = megalodon(0, 0, 0.8, t, dirx=-1, sil=sil)
            elif f == "serpiente":
                d = titanoboa(serpiente_pts(-300, 0, 650, 30, t, 24), t, 50).replace("#6b8f3a", sil).replace("#c9c27a", sil).replace("#3d5a22", sil).replace("#ffe066", sil)
            elif f == "quetzal":
                d = quetzal_vuelo(0, 0, 0.6, t, sil=sil)
            else:
                d = meganeura(0, 0, 0.8, t).replace("#2f8f8f", sil).replace("#3aa6a0", sil).replace("#7a3f9e", sil).replace("#d6f1ff", "#8f7fc4")
            s.append(f"<g transform='translate({x:.0f},{y:.0f}) rotate({lado * 30 * k:.0f}) scale({esc:.3f})' opacity='{min(1, k * 5) * min(1, (1 - k) * 4):.2f}'>{d}</g>")
    if ap > 0:
        z = 1 - 0.75 * seg(t, dur - 1.3, dur)
        ax = 960 + 40 * math.sin(t * 1.2)
        ay = lerp(520, 560, ap) - seg(t, dur - 1.3, dur) * 40
        s.append(amonin(ax, ay, 0.95 * ap * z, t * 1.0, ang=lerp(-180, 0, ap) + 6 * math.sin(t * 1.5) + 360 * seg(t, dur - 1.3, dur),
                        guino=(m[3] + 0.3 < t < m[3] + 0.7), sorpresa=seg(t, m[2] - 0.3, m[2]) * (1 - seg(t, m[3] - 0.5, m[3]))))
    fl = seg(t, dur - 0.5, dur)
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff' opacity='{fl:.2f}'/>")
    return "".join(s)


F1 = ["Primera parada: el océano, hace unos cinco millones de años.",
      "Amonín se siente como en casa… hasta que pasa una sombra gigantesca.",
      "¡Es el megalodón, el tiburón más grande que ha existido!",
      "Uno solo de sus dientes podía medir dieciocho centímetros: tan largo como tu mano.",
      "Y su cuerpo llegaba a medir unos quince metros o más: ¡más largo que un autobús!"]


def esc_megalodon(t, dur, m):
    s = [agua(0.28, t, "agM")]
    # bancos de peces pequeños
    for i in range(14):
        fx = (1700 - (t * 70 + i * 140) % 2200) + 200
        fy = 330 + 40 * math.sin(i * 1.7) + 15 * math.sin(t * 2 + i) + (i % 3) * 40
        hu = seg(t, m[2] - 1.0, m[2]) * 600
        s.append(f"<g transform='translate({fx:.0f},{fy - hu * (i % 2):.0f}) scale(-0.5,0.5)'><ellipse rx='40' ry='16' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M-38 0 L-62 -16 L-62 16 Z' fill='#ffb000' stroke='{INK}' stroke-width='5'/><circle cx='22' cy='-4' r='4' fill='{INK}'/></g>")
    # sombra lejana (frase 1)
    k = seg(t, m[1] + 0.8, m[2] + 0.2)
    if 0 < k < 1:
        s.append(f"<g opacity='{0.45 * math.sin(math.pi * k):.2f}'>{megalodon(lerp(-500, 2400, k), 330, 0.7, t, dirx=1, sil='#0a2f55')}</g>")
    # el megalodón llega (frase 2) y se queda; en la frase 4 se coloca para compararlo con el autobús
    llega = seg(t, m[2] - 0.3, m[2] + 2.2)
    comp = seg(t, m[4] - 0.3, m[4] + 1.0)
    if t > m[2] - 0.4:
        sx = lerp(2500, 1120, llega) + lerp(0, -40, comp) + 20 * math.sin(t * 0.7)
        sy = lerp(560, 500, llega) + 14 * math.sin(t * 1.1) - lerp(0, 20, comp)
        boca = seg(t, m[2] + 0.4, m[2] + 1.2) * (1 - seg(t, m[2] + 2.4, m[2] + 3.4))
        sc = lerp(1.05, 0.95, comp)
        if comp > 0:
            largo = 780 * sc   # de la cola (-430) al hocico (350)
            s.append(fantasma(autobus(sx - 350 * sc + 2, 880, largo * 12 / 15.5), comp))
        s.append(megalodon(sx, sy, sc, t, boca=boca, dirx=-1))
        s.append(burbujas(t, sx + 380 * sc, sy - 20, 5, 220, 0.9))
    # Amonín (se asusta)
    sus = seg(t, m[2] - 0.2, m[2] + 0.4)
    ax = lerp(-200, 420, seg(t, 0, 2.5)) - lerp(0, 120, sus)
    ay = 560 + 20 * math.sin(t * 1.3) - lerp(0, 120, sus)
    s.append(amonin(ax, ay, 0.62, t, ang=8 * math.sin(t), sorpresa=sus, anillo=0.6))
    s.append(burbujas(t, ax - 40, ay - 60, 5, 200, 0.7, 0.3))
    # tarjeta del diente junto a una mano (frase 3)
    tj = seg(t, m[3] - 0.2, m[3] + 0.5) * (1 - seg(t, m[4] - 0.5, m[4]))
    if tj > 0:
        sc = 0.7 + 0.3 * ease(tj)
        s.append(f"<rect width='{W}' height='{H}' fill='#001a33' opacity='{0.45 * tj:.2f}'/>")
        s.append(f"<g opacity='{tj:.2f}' transform='translate(960,640) scale({sc:.3f}) translate(-960,-640)'>"
                 f"<rect x='610' y='420' width='700' height='450' rx='40' fill='#fdf6e3' stroke='{INK}' stroke-width='{LW}'/>"
                 + diente(800, 645, 340) + mano(1120, 650, 340)
                 + f"<path d='M940 470 L940 820' stroke='#e0c9a0' stroke-width='6' stroke-dasharray='16 12'/></g>")
        s.append(destellos(800, 640, seg(t, m[3] + 0.3, m[3] + 1.6), 10, 230))
    return "".join(s)


F2 = ["Seguimos hacia atrás: hace sesenta millones de años, en una selva de lo que hoy es Colombia.",
      "Hace muchísimo calor, y en el río algo enorme se desliza bajo el agua.",
      "¡Es la titanoboa, la serpiente más grande que se conoce!",
      "Medía unos trece metros y pesaba más de una tonelada: ¡tanto como un coche!",
      "Los científicos creen que pudo crecer tanto gracias al calor: aquella selva estaba a más de treinta grados todo el año."]


def selva_rio(t, calor=0.0):
    s = [cielo("cs", mix("#7fd3ff", "#ffb36b", calor), mix("#dff6ff", "#fff0c2", calor))]
    sr = 110 + 50 * calor
    s.append(f"<circle cx='1500' cy='210' r='{sr + 60:.0f}' fill='#fff3b0' opacity='{0.35 + 0.2 * calor:.2f}'/>"
             f"<circle cx='1500' cy='210' r='{sr:.0f}' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nubes(t, (170, 120, 230), 10))
    for x, sc in ((90, 1.15), (330, 0.95), (1750, 1.1), (1560, 0.85)):
        s.append(cica(x, 680, sc, t, "#2f9a4a"))
    s.append(f"<path d='M0 600 Q500 560 960 590 T1920 580 L1920 700 L0 700 Z' fill='#3f8f3a' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(40, 1920, 150):
        s.append(helecho(x, 660, 0.5, t, "#4caf50", x * 0.01))
    # río
    s.append(f"<path d='M0 690 Q480 670 960 690 T1920 690 L1920 900 L0 900 Z' fill='#3d8fb0' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(10):
        wx = (i * 230 + t * 50) % 2100 - 100
        s.append(f"<path d='M{wx:.0f} {730 + (i * 47) % 140} q30 -10 60 0' fill='none' stroke='#bfe9ff' stroke-width='6' stroke-linecap='round' opacity='0.7'/>")
    s.append(f"<path d='M0 890 Q500 870 960 890 T1920 885 L1920 1080 L0 1080 Z' fill='#6b4f2e' stroke='{INK}' stroke-width='{LW}'/>")
    if calor > 0:
        for i in range(6):
            hx = 200 + i * 300
            yy = 560 - ((t * 80 + i * 60) % 200)
            s.append(f"<path d='M{hx} {yy:.0f} q20 -25 0 -50 q-20 -25 0 -50' fill='none' stroke='#fff' stroke-width='6' stroke-linecap='round' opacity='{0.6 * calor:.2f}'/>")
    return "".join(s)


def termometro(x, y, k, op):
    alto = 280
    return (f"<g transform='translate({x},{y})' opacity='{op:.2f}'>"
            f"<rect x='-26' y='{-alto}' width='52' height='{alto + 10}' rx='26' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-12' y='{-alto * k + 10:.0f}' width='24' height='{alto * k:.0f}' fill='#e8382f'/>"
            f"<circle cy='40' r='50' fill='#e8382f' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<line x1='26' y1='{-alto + 40 + i * 50}' x2='6' y2='{-alto + 40 + i * 50}' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + "</g>")


def esc_titanoboa(t, dur, m):
    calor = seg(t, m[4] - 0.2, m[4] + 1.5)
    s = [selva_rio(t, calor)]
    # frase 1: lomos que asoman en el agua
    lomo = seg(t, m[1] + 1.0, m[1] + 2.0) * (1 - seg(t, m[2] - 0.6, m[2]))
    if lomo > 0:
        for i in range(4):
            bx = 1500 - i * 170 - (t - m[1]) * 40
            s.append(f"<path d='M{bx - 70:.0f} 790 Q{bx:.0f} {790 - 60 * lomo:.0f} {bx + 70:.0f} 790 Z' fill='#6b8f3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                     f"<ellipse cx='{bx:.0f}' cy='{790 - 30 * lomo:.0f}' rx='20' ry='10' fill='#3d5a22'/>")
    # frase 2: sale la serpiente; frase 3: se estira para medirla
    sale = seg(t, m[2] - 0.5, m[2] + 1.6)
    estira = seg(t, m[3] - 0.3, m[3] + 1.6)
    if sale > 0:
        hx = lerp(1700, 330, sale) + lerp(0, 10, estira)
        hy = lerp(800, 690, sale) - lerp(0, 0, estira) + 8 * math.sin(t * 2)
        largo = lerp(600, 1340, sale)
        amp = lerp(60, 14, estira)
        pts = serpiente_pts(hx, hy + 60 * (1 - estira) * 0 , largo, amp, t, 44)
        pts[0] = (pts[0][0], pts[0][1] - 40 * (1 - estira) * sale)
        s.append(titanoboa(pts, t, 66, lengua=1.0, sorpresa=0.0))
        s.append(regla(hx - 40, hx + largo + 40, 835, seg(t, m[3] - 0.1, m[3] + 1.4) * (1 - seg(t, m[4] - 0.3, m[4] + 0.3)), t))
        car = seg(t, pos(F2, m, dur, 3, "tonelada") - 0.3, pos(F2, m, dur, 3, "tonelada") + 0.4) * (1 - seg(t, m[4] - 0.4, m[4] + 0.2))
        s.append(fantasma(coche(1200, 560, 420), car))
    # Amonín
    ax = lerp(-200, 330, seg(t, 0, 2.5)) + lerp(0, 0, sale)
    ay = 420 + 18 * math.sin(t * 1.4) - lerp(0, 60, sale)
    s.append(amonin(ax, ay, 0.55, t, ang=6 * math.sin(t), sorpresa=seg(t, m[2] - 0.4, m[2]) * (1 - seg(t, m[3], m[3] + 0.5))))
    s.append(termometro(1700, 560, lerp(0.3, 0.95, seg(t, m[4] + 0.2, m[4] + 2.5)), calor))
    s.append(destellos(700, 760, seg(t, m[3] + 1.0, m[3] + 2.4), 12, 420))
    return "".join(s)


F3 = ["Un poco más atrás, hace sesenta y ocho millones de años, una sombra cubre el cielo.",
      "Sobre nosotros vuela el quetzalcoatlus, con unas alas de once metros: ¡como las de una avioneta!",
      "Y cuando se posaba en el suelo, era casi tan alto como una jirafa.",
      "Ojo: aunque vivió junto a los dinosaurios, no era un dinosaurio, sino un pterosaurio, un reptil volador.",
      "Para despegar, se agachaba y daba un gran salto… ¡y a volar!"]


def llanura(t, sombra=0.0):
    s = [cielo("cq", "#8fd0ff", "#fff1d0")]
    s.append(nubes(t, (200, 150, 260), 12))
    s.append(f"<path d='M0 640 L260 470 L420 560 L640 420 L900 600 L1200 460 L1480 590 L1700 450 L1920 560 L1920 720 L0 720 Z' fill='#9fb8d6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(suelo(820, "#a7c957"))
    for x, sc in ((120, 0.9), (1780, 1.0), (1620, 0.7)):
        s.append(conifera(x, 840, sc, t))
    for x in (380, 1350, 1500):
        s.append(helecho(x, 870, 0.55, t, "#5cbf60"))
    if sombra > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#1a1030' opacity='{0.35 * sombra:.2f}'/>")
    return "".join(s)


def esc_quetzal(t, dur, m):
    sombra = seg(t, m[0] + 1.5, m[0] + 2.5) * (1 - seg(t, m[1] + 0.5, m[1] + 1.5))
    s = [llanura(t, sombra)]
    # dinosaurios lejanos (frase 3)
    din = seg(t, m[3] - 0.3, m[3] + 0.6)
    if din > 0:
        for i, (dx, sc) in enumerate(((560, 0.45), (760, 0.35))):
            s.append(f"<g opacity='{din:.2f}'>{dinosilueta(dx + (t - m[3]) * 25, 780, sc, t + i)}</g>")
    vuela1 = seg(t, m[1] - 1.0, m[1] + 1.0)      # entra volando
    aterriza = seg(t, m[2] - 0.1, m[2] + 0.9)     # se posa
    salta = pos(F3, m, dur, 4, "salto")
    despega = seg(t, salta - 0.1, salta + 0.9)
    if aterriza < 1 or despega > 0:
        if despega > 0:
            qx, qy, qs = lerp(1150, 1500, despega), lerp(600, -300, despega ** 1.4), lerp(0.55, 0.9, despega)
            s.append(quetzal_vuelo(qx, qy, qs, t * 1.8))
        else:
            qx = lerp(2400, 960, vuela1) + 30 * math.sin(t * 0.6) + lerp(0, 190, aterriza)
            qy = lerp(200, 440, vuela1) + 20 * math.sin(t * 1.3) + lerp(0, 280, aterriza)
            qs = lerp(0.6, 1.0, vuela1) * lerp(1, 0.55, aterriza)
            av = seg(t, pos(F3, m, dur, 1, "avioneta") - 1.3, pos(F3, m, dur, 1, "avioneta") - 0.6) * (1 - seg(t, m[2] - 0.4, m[2]))
            s.append(quetzal_vuelo(qx, qy, qs, t, aleteo=1 - 0.6 * seg(t, m[1] + 1.5, m[1] + 2.5) + aterriza * 0.6))
            if av > 0:
                s.append(fantasma(avioneta(qx, qy - 40, 1280 * qs), av * 0.8))
    if aterriza >= 1 and despega <= 0:
        ag = seg(t, m[4] + 0.2, salta - 0.1)
        jir = seg(t, m[2] + 0.9, m[2] + 1.6) * (1 - seg(t, m[3] - 0.5, m[3]))
        s.append(fantasma(jirafa(1540, 860, 540), jir))
        s.append(quetzal_pie(1150, 860, 1.0, t, agacha=ag, mira=0.3 * math.sin(t)))
    # Amonín
    ax = lerp(-200, 330, seg(t, 0, 2.5))
    ay = 470 + 18 * math.sin(t * 1.4)
    s.append(amonin(ax, ay, 0.55, t, ang=6 * math.sin(t), sorpresa=seg(t, m[1] - 0.4, m[1]) * (1 - seg(t, m[2], m[2] + 0.5))))
    s.append(destellos(1150, 500, seg(t, m[3] + 0.4, m[3] + 1.8), 12, 330))
    return "".join(s)


F4 = ["Ahora damos un salto enorme: trescientos millones de años atrás, mucho antes de los dinosaurios.",
      "Estamos en un bosque húmedo de árboles escamosos… y algo zumba sobre nuestras cabezas.",
      "Es una meganeura, una prima de las libélulas con alas de hasta setenta centímetros.",
      "Una de las explicaciones de su tamaño es que entonces el aire tenía más oxígeno que hoy.",
      "Pero lo que se arrastra por el suelo de este bosque es todavía más increíble…"]


def bosque_carbonifero(t, oscuro=0.0):
    s = [cielo("cc", mix("#b8e0c8", "#5f7f6a", oscuro), mix("#eef7d8", "#a9b98a", oscuro))]
    for x, sc in ((260, 0.75), (720, 0.6), (1150, 0.7), (1640, 0.8)):
        s.append(f"<g opacity='0.55'>{lepidodendron(x, 760, sc, t, '#7fa860')}</g>")
    s.append(f"<rect y='300' width='{W}' height='500' fill='#e6f2d0' opacity='0.25'/>")
    for x, sc in ((90, 1.05), (520, 0.95), (1400, 1.0), (1830, 1.1)):
        s.append(lepidodendron(x, 860, sc, t))
    s.append(f"<path d='M0 820 Q480 790 960 815 T1920 810 L1920 1080 L0 1080 Z' fill='#4b5e2c' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M300 900 Q700 880 1100 905 Q900 950 400 940 Z' fill='#3f7f8f' stroke='{INK}' stroke-width='6' opacity='0.85'/>")
    if oscuro > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#10200f' opacity='{0.25 * oscuro:.2f}'/>")
    return "".join(s)


def esc_meganeura(t, dur, m):
    s = [bosque_carbonifero(t)]
    # oxígeno (frase 3): burbujitas de aire que brillan
    ox = seg(t, m[3] - 0.2, m[3] + 0.8) * (1 - seg(t, m[4] - 0.4, m[4] + 0.4))
    if ox > 0:
        for x0, y0, r, v in O2:
            yy = H - ((y0 + t * v) % 1) * H
            s.append(f"<circle cx='{x0 + 15 * math.sin(t + x0):.0f}' cy='{yy:.0f}' r='{r:.0f}' fill='#bff3ff' fill-opacity='0.35' stroke='#ffffff' stroke-width='4' opacity='{0.9 * ox:.2f}'/>")
    # la meganeura: entra dando vueltas (frase 1) y se acerca (frase 2)
    entra = seg(t, m[1] + 0.8, m[2] - 0.2)
    cerca = seg(t, m[2] - 0.3, m[2] + 1.2)
    if t > m[1] + 0.6:
        a = t * 0.9
        mx = lerp(2300, 1250 + 260 * math.cos(a), entra)
        my = lerp(250, 420 + 90 * math.sin(a * 1.3), entra)
        mx = lerp(mx, 1120 + 40 * math.sin(t * 0.8), cerca)
        my = lerp(my, 540 + 25 * math.sin(t * 1.6), cerca)
        sc = lerp(0.6, 0.95, cerca)
        dirx = -1 if (cerca > 0.5 or math.sin(a) < 0) else 1
        s.append(meganeura(mx, my, sc, t, ang=5 * math.sin(t * 2), dirx=dirx))
        # libélula de hoy, diminuta, a su lado (frase 2)
        lib = seg(t, pos(F4, m, dur, 2, "alas") - 0.4, pos(F4, m, dur, 2, "alas") + 0.3) * (1 - seg(t, m[3] - 0.4, m[3] + 0.2))
        if lib > 0:
            s.append(f"<g opacity='{lib:.2f}'>{meganeura(mx - 520 + 20 * math.sin(t * 3), my + 120 + 15 * math.cos(t * 4), 0.3, t * 1.3, dirx=-1).replace('#2f8f8f', '#3a6fd8').replace('#3aa6a0', '#4f86f0')}</g>")
            s.append(destellos(mx, my, seg(t, pos(F4, m, dur, 2, "alas"), pos(F4, m, dur, 2, "alas") + 1.4), 12, 380))
    # helechos del suelo (frase 4: se agitan y asoman antenas)
    ag = seg(t, m[4] - 0.2, m[4] + 0.5)
    for x, sc in ((200, 0.8), (700, 0.7), (1500, 0.9), (1760, 0.85)):
        s.append(helecho(x, 900, sc, t, "#3f9a48", x * 0.01, agita=ag if x > 1400 else 0))
    if ag > 0:
        an = 14 * math.sin(t * 6)
        s.append(f"<path d='M1630 860 Q1600 {760 + an:.0f} 1540 {730 + an:.0f} M1650 860 Q1640 {740 - an:.0f} 1600 {700 - an:.0f}' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round' opacity='{ag:.2f}'/>")
    # Amonín
    ax = lerp(-200, 340, seg(t, 0, 2.5))
    ay = 480 + 18 * math.sin(t * 1.4)
    mira = -1 if ag > 0.5 else 1
    s.append(amonin(ax + (280 if mira < 0 else 0), ay, 0.55, t, ang=6 * math.sin(t), mira=mira,
                    sorpresa=max(seg(t, m[2] - 0.4, m[2]) * (1 - seg(t, m[3], m[3] + 0.5)), ag)))
    return "".join(s)


F5 = ["Última parada: hace unos trescientos veintiséis millones de años.",
      "Los helechos se mueven, el suelo cruje… y aparece él.",
      "Es la artropleura, un milpiés gigante de unos dos metros y setenta centímetros de largo.",
      "Pesaba unos cincuenta kilos: ¡es el artrópodo más grande que se conoce, más que cualquier insecto, araña o cangrejo!",
      "Y su fósil apareció por casualidad en una playa de Inglaterra, dentro de una roca caída de un acantilado."]


def playa(t, k):
    s = [cielo("cp", "#9ad8ff", "#e9f8ff"),
         f"<circle cx='1600' cy='200' r='80' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>",
         nubes(t, (180, 140, 240), 12)]
    s.append(f"<path d='M0 560 Q480 540 960 560 T1920 555 L1920 760 L0 760 Z' fill='#2f8fd0' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(8):
        wx = (i * 260 + t * 40) % 2100 - 100
        s.append(f"<path d='M{wx:.0f} {610 + (i * 37) % 120} q30 -10 60 0' fill='none' stroke='#d6f3ff' stroke-width='6' stroke-linecap='round'/>")
    s.append(f"<path d='M0 740 Q480 720 960 745 T1920 735 L1920 1080 L0 1080 Z' fill='#f2d49b' stroke='{INK}' stroke-width='{LW}'/>")
    # acantilado de arenisca a la izquierda
    s.append(f"<path d='M-20 1080 L-20 260 L260 250 L340 420 L320 600 L420 800 L380 1080 Z' fill='#c98b55' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for yy in (330, 420, 520, 640, 760):
        s.append(f"<path d='M0 {yy} Q160 {yy - 10} {300 + (yy % 7) * 5} {yy + 6}' fill='none' stroke='#a86d3c' stroke-width='6'/>")
    # roca caída con el fósil
    s.append(f"<path d='M860 860 L900 740 L1200 720 L1290 800 L1260 900 L900 910 Z' fill='#d29a62' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    fo = seg(k, 0.3, 1)
    s.append(f"<g opacity='{fo:.2f}'><path d='M940 860 Q1080 760 1220 800' fill='none' stroke='#8a5a33' stroke-width='70' stroke-linecap='round' opacity='0.6'/>"
             + "".join(f"<path d='M{960 + i * 26} {840 - i * 6 + (i * i) // 4} l-6 -36' stroke='#6b4426' stroke-width='6'/>" for i in range(10))
             + "</g>")
    s.append(persona(1390, 900, 0.85, "#3a86ff"))
    return "".join(s)


def esc_artro(t, dur, m):
    playa_k = seg(t, m[4] - 0.2, m[4] + 0.8)
    s = [bosque_carbonifero(t, 0.4)]
    ag = 1 - seg(t, m[2], m[2] + 1)
    for x, sc in ((150, 0.8), (620, 0.7)):
        s.append(helecho(x, 900, sc, t, "#3f9a48", x * 0.01))
    # sale de entre los helechos (frase 1) y cruza (frase 2)
    asoma = seg(t, m[1] + 1.2, m[2] - 0.2)
    cruza = seg(t, m[2] - 0.4, m[2] + 3.5)
    hx = lerp(1800, 1500, asoma) - lerp(0, 1150, cruza)
    hy = 830
    car = seg(t, pos(F5, m, dur, 2, "milpiés") - 0.2, pos(F5, m, dur, 2, "milpiés") + 0.5) * (1 - seg(t, m[3] + 1.5, m[3] + 2.2))
    if asoma > 0:
        L = 1000 * 0.95
        s.append(fantasma(coche(hx + 10, hy + 110, L * 1.02, mini=True), car))
        s.append(arthropleura(hx, hy, 0.95, t, n=26, anda=1.0 if cruza < 1 else 0.3, sorpresa=0))
        s.append(regla(hx, hx + L, 690, seg(t, m[2] + 3.3, m[2] + 4.3) * (1 - seg(t, m[3] + 1.5, m[3] + 2.2)), t))
    # helechos de delante (tapan la cola mientras asoma)
    for x, sc in ((1560, 0.95), (1800, 1.0)):
        s.append(helecho(x, 960, sc, t, "#2f8a3e", x * 0.01, agita=seg(t, m[1], m[1] + 0.6) * ag))
    s.append(destellos(hx + 480, 760, seg(t, m[3] + 0.2, m[3] + 1.6), 14, 520))
    # Amonín, alucinado, arriba
    ax = lerp(-200, 330, seg(t, 0, 2.5)) + lerp(0, 300, seg(t, m[2], m[2] + 3))
    ay = 400 + 18 * math.sin(t * 1.4) - 40 * abs(math.sin(t * 5)) * seg(t, m[3], m[3] + 0.3) * (1 - seg(t, m[3] + 2, m[3] + 2.3))
    s.append(amonin(ax, ay, 0.55, t, ang=6 * math.sin(t), sorpresa=seg(t, m[1] + 1.0, m[1] + 1.5)))
    if playa_k > 0:
        s.append(f"<g opacity='{playa_k:.2f}'>{playa(t, seg(t, m[4] + 0.6, m[4] + 2.0))}"
                 f"{amonin(1640, 430, 0.5, t, mira=-1, ang=-6 * math.sin(t), sorpresa=0.5)}</g>")
        s.append(destellos(1080, 820, seg(t, m[4] + 1.6, m[4] + 3.0), 10, 230))
    s.append(destello_tiempo(t, m[4] - 0.5, m[4] + 0.8))
    return "".join(s)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def esc_final(t, dur, m):
    atar = seg(t, 0, 4)
    s = ["<defs><linearGradient id='atar' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{mix('#9ad8ff', '#ff8a6b', atar)}'/><stop offset='1' stop-color='{mix('#e9f8ff', '#ffe0a8', atar)}'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#atar)'/>",
         f"<circle cx='960' cy='{lerp(300, 600, atar):.0f}' r='110' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>"]
    s.append(f"<path d='M0 600 Q480 580 960 600 T1920 595 L1920 780 L0 780 Z' fill='{mix('#2f8fd0', '#3a6fa8', atar)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 770 Q480 750 960 775 T1920 765 L1920 1080 L0 1080 Z' fill='#f2d49b' stroke='{INK}' stroke-width='{LW}'/>")
    # Amonín da vueltas de alegría
    a = t * 1.3
    px, py = 470 + 170 * math.cos(a), 470 + 90 * math.sin(a)
    s.append(amonin(px, py, 0.62, t, ang=15 * math.sin(a), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=-1 if math.sin(a) > 0 else 1))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,460) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='460' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, 460, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, 460, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(1000, 475, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, 480, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1180, 460, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Un milpiés tan grande como un coche?", "escena": esc_intro, "susc": 3,
     "frases": ["Hace trescientos millones de años, un milpiés tan grande como un coche caminaba por la Tierra.",
                "Hoy viajamos al pasado con Amonín, nuestro amonites del tiempo, para conocer a cinco gigantes.",
                "Ninguno es un dinosaurio… y el último te dejará con la boca abierta.",
                "¡Suscríbete, y allá vamos!"], "extra": -0.4},
    {"titulo": "1. El tiburón más grande de la historia", "escena": esc_megalodon, "tarjeta": "CAPÍTULO 1 · EL MEGALODÓN",
     "frases": F1, "grandes": {3: "18 cm", 4: "15 METROS"}},
    {"titulo": "2. La serpiente gigante", "escena": esc_titanoboa, "tarjeta": "CAPÍTULO 2 · LA TITANOBOA",
     "frases": F2, "grandes": {3: "13 METROS"}},
    {"titulo": "3. Alas como una avioneta", "escena": esc_quetzal, "tarjeta": "CAPÍTULO 3 · EL GIGANTE DEL CIELO",
     "frases": F3, "grandes": {1: "11 METROS", 3: "PTEROSAURIO"}},
    {"titulo": "4. La libélula gigante", "escena": esc_meganeura, "tarjeta": "CAPÍTULO 4 · LA MEGANEURA",
     "frases": F4, "grandes": {2: "70 cm"}},
    {"titulo": "5. El milpiés más grande de la historia", "escena": esc_artro, "tarjeta": "CAPÍTULO 5 · EL MILPIÉS GIGANTE",
     "frases": F5, "grandes": {2: "2,7 METROS", 3: "50 kg"}, "extra": 1.0},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por los gigantes de la prehistoria.",
                "Si has alucinado con ellos, haz como Amonín: suscríbete y activa la campanita.",
                "Cada día, una historia nueva llena de curiosidades. ¡No te pierdas ninguna!",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
