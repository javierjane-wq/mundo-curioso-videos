"""Episodio: "Los récords escondidos de la Tierra" con Taladrín, un topo mecánico perforador (personaje original).

Datos (verificados el 04-12-2026):
- La mayor cascada del mundo está bajo el mar, en el estrecho de Dinamarca (entre Groenlandia e Islandia): el agua
  helada que baja de los mares nórdicos es más densa que la del mar de Irminger, se hunde y cae por un enorme escalón
  del fondo; la caída mide unos 3,5 km (11.500 pies, 3,51 km) y lleva más de 3,5 millones de m³ de agua por segundo.
  La cascada más alta en tierra (Salto Ángel) cae 979 m (NOAA Ocean Service «What is the largest waterfall in the
  world?», act. 2026; Live Science «Denmark Strait cataract»).
- El agua más antigua conocida sale de grietas de la roca en la mina Kidd Creek (Timmins, Ontario, Canadá), a unos
  2,4 km de profundidad: lleva aislada más de mil millones de años (media de 1.600 millones en los primeros análisis
  y unos 2.000 millones en la muestra más profunda); es varias veces más salada que el mar. La geóloga Barbara
  Sherwood Lollar (Universidad de Toronto) la probó: «terriblemente salada» y amarga (Maclean's 2021; Eni Scuola
  «Earth's oldest water discovered» 2025; ExplorersWeb «The world's oldest water» 2023).
- El «hongo humongoso» (Armillaria ostoyae, hongo de miel) del Bosque Nacional Malheur (Oregón, EE. UU.) es un solo
  individuo genético que ocupa unas 2.385 acres, casi 10 km²; se estima que tiene 2.400 años y quizá hasta 8.650. Lo
  único que se ve son las setas color miel que salen en otoño al pie de los árboles; bajo tierra sus cordones
  (rizomorfos) van de raíz en raíz (Scientific American «The Largest Organism on Earth Is a Fungus»; Oregon
  Encyclopedia «Humongous Fungus»; Guinness World Records «Largest fungus»).
- Cueva de los Cristales de Naica (Chihuahua, México), a unos 300 m bajo tierra: la descubrieron dos mineros en el
  año 2000; sus cristales de yeso (selenita) miden hasta 11 m (unos 12 según otras fuentes) y pesan hasta 55 t;
  crecieron durante cientos de miles de años sumergidos en agua caliente; dentro hace unos 58 °C con humedad casi
  total y sin trajes refrigerados solo se aguantan unos minutos (National Geographic 2007; Wikipedia «Cave of the
  Crystals»).
- Hang Son Doong (Vietnam), la cueva más grande del mundo: su entrada la encontró por casualidad Ho Khanh (1990/91) y
  la exploró por primera vez en 2009 la British Cave Research Association; el techo llega a unos 200 m (casi 800 pies
  en un tramo); cabría una manzana de edificios de 40 pisos y por algunos tramos podría volar un Boeing 747; bajo dos
  dolinas donde se hundió el techo crecen dos selvas, y cerca del techo se forman nubes (National Geographic «Vietnam
  Cave», enero 2011; Live Science «Hang Son Doong»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix, zoom

ID = "2026-12-04-historia"
TITULO = "Los récords escondidos de la Tierra"
VOZ = "ef_dora"
VELOCIDAD = 1.0
MUSICA = 37

W, H = 1920, 1080
rng = np.random.default_rng(1204)
PIEDRAS = [(rng.uniform(-900, 2800), rng.uniform(0, 1), rng.uniform(10, 30), rng.uniform(0.5, 1.0)) for _ in range(90)]
ESCOMBROS = [(rng.uniform(0, 2 * math.pi), rng.uniform(200, 520), rng.uniform(8, 22), rng.uniform(0, 1)) for _ in range(18)]
BURB = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(5, 14)) for _ in range(40)]
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 600), rng.uniform(2, 4)) for _ in range(50)]


# ================= piezas comunes =================
def taladrin(x, y, s, t, ang=0.0, perfora=1.0, vuela=False, luz=0.0, guino=False, sorpresa=0.0,
             sudor=0.0, salado=0.0, dirx=1):
    """Taladrín: topo mecánico amarillo con broca giratoria, orugas, foco en la cabeza y ojos grandes."""
    parp = 0.12 if (t % 3.6) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    if luz > 0.01:
        g.append("<defs><linearGradient id='hazT' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.85'/>"
                 "<stop offset='1' stop-color='#fff6c8' stop-opacity='0'/></linearGradient></defs>"
                 f"<path d='M52 -140 L720 -360 L720 60 Z' fill='url(#hazT)' opacity='{luz:.2f}'/>")
    g.append("<ellipse cx='-20' cy='118' rx='170' ry='14' fill='#000' opacity='0.13'/>")
    # humo del tubo de escape
    for i in range(4):
        k = (t * 1.3 + i / 4) % 1
        g.append(f"<circle cx='{-205 - k * 120:.0f}' cy='{-50 - k * 60:.0f}' r='{8 + k * 22:.0f}' fill='#e8e2d8' opacity='{0.6 * (1 - k) * min(1, perfora + 0.3):.2f}'/>")
    g.append(f"<rect x='-208' y='-66' width='44' height='30' rx='8' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>")
    # hélice plegable (para volar entre paradas)
    if vuela:
        rot = abs(math.cos(t * 22))
        g.append(f"<rect x='-56' y='-152' width='14' height='56' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
        g.append(f"<ellipse cx='-49' cy='-154' rx='{14 + 120 * rot:.0f}' ry='11' fill='#5ac8ff' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<circle cx='-49' cy='-154' r='10' fill='#ff6a3d' stroke='{INK}' stroke-width='5'/>")
    # orugas
    g.append(f"<rect x='-160' y='50' width='270' height='58' rx='29' fill='#3a3f4a' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(11):
        px = -150 + ((i * 25 + t * 70 * perfora) % 250)
        g.append(f"<line x1='{px:.0f}' y1='98' x2='{px + 8:.0f}' y2='106' stroke='#6a707c' stroke-width='5'/>")
    a = t * 260 * perfora
    for wx in (-125, -68, -11, 46, 84):
        g.append(f"<g transform='translate({wx},79) rotate({a:.0f})'><circle r='19' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>"
                 f"<line x1='-13' y1='0' x2='13' y2='0' stroke='{INK}' stroke-width='5'/><line x1='0' y1='-13' x2='0' y2='13' stroke='{INK}' stroke-width='5'/></g>")
    # cuerpo
    g.append(f"<rect x='-178' y='-104' width='296' height='168' rx='80' fill='#ffb627' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-160 30 Q-30 54 100 30' fill='none' stroke='#e8902a' stroke-width='14' stroke-linecap='round'/>")
    g.append("<path d='M-140 -60 Q-100 -92 -40 -94' fill='none' stroke='#ffe08a' stroke-width='12' stroke-linecap='round'/>")
    for rx_, ry_ in ((-140, -10), (-112, -10), (-140, 18), (-112, 18)):
        g.append(f"<circle cx='{rx_}' cy='{ry_}' r='6' fill='#e8902a' stroke='{INK}' stroke-width='3'/>")
    # foco
    g.append(f"<line x1='40' y1='-100' x2='44' y2='-128' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<circle cx='46' cy='-140' r='18' fill='{mix('#c9ced6', '#fff3a8', max(luz, 0.25))}' stroke='{INK}' stroke-width='6'/>")
    # broca
    g.append(f"<rect x='108' y='-90' width='32' height='156' rx='10' fill='#ff6a3d' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M140 -80 L292 -12 L140 56 Z' fill='#c9ced6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")

    def hh(xx):
        return 68 * max(0.0, 1 - (xx - 140) / 152)
    for k in range(5):
        p = (k / 5 + t * perfora * 1.8) % 1
        xa = 144 + p * 120; xb = xa + 18
        g.append(f"<line x1='{xa:.0f}' y1='{-12 - hh(xa) + 4:.0f}' x2='{xb:.0f}' y2='{-12 + hh(xb) - 4:.0f}' stroke='#7d8590' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<path d='M140 -80 L292 -12 L140 56 Z' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cara
    if salado > 0.5:
        for ex in (-22, 44):
            g.append(f"<path d='M{ex - 18} -56 L{ex + 10} -42 L{ex - 18} -28' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>" if ex < 0 else
                     f"<path d='M{ex + 18} -56 L{ex - 10} -42 L{ex + 18} -28' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")
        g.append(f"<path d='M-6 12 q8 -10 16 0 q8 10 16 0 q8 -10 16 0' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
        g.append(f"<path d='M14 14 Q20 38 30 16' fill='#ff7a8a' stroke='{INK}' stroke-width='5'/>")
    else:
        ry = 30 * parp * (1 + 0.25 * sorpresa)
        for ex in (-22, 44):
            g.append(f"<ellipse cx='{ex}' cy='-42' rx='{25 * (1 + 0.15 * sorpresa):.1f}' ry='{max(3, ry):.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
            if parp > 0.5:
                g.append(f"<circle cx='{ex + 8}' cy='-38' r='12' fill='{INK}'/><circle cx='{ex + 4}' cy='-44' r='4' fill='#fff'/>")
        if sorpresa > 0.5:
            g.append(f"<ellipse cx='12' cy='14' rx='13' ry='16' fill='#7a2a20' stroke='{INK}' stroke-width='5'/>")
        else:
            g.append(f"<path d='M-6 6 Q12 26 32 6' fill='#7a2a20' stroke='{INK}' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append("<ellipse cx='-58' cy='0' rx='13' ry='8' fill='#ff8a7a' opacity='0.8'/><ellipse cx='80' cy='0' rx='13' ry='8' fill='#ff8a7a' opacity='0.8'/>")
    if sudor > 0:
        for i, (sx, sy) in enumerate(((-90, -120), (100, -110), (-150, -80))):
            k = (t * 0.9 + i * 0.33) % 1
            g.append(f"<path d='M{sx} {sy + k * 70:.0f} q-12 22 0 28 q12 -6 0 -28 Z' fill='#7fd6ff' stroke='{INK}' stroke-width='4' opacity='{sudor * (1 - k):.2f}'/>")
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
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' stroke='{INK}' stroke-width='2' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def rebote(t, a, dur=0.5):
    k = clamp((t - a) / dur)
    return 0 if t < a else (1 + 0.15 * math.sin(math.pi * k)) * ease(min(1, k * 1.6))


def escombros(t, x, y, t0, col="#8a5a34"):
    """Trozos de roca que saltan desde (x, y) a partir de t0 (cada ~1,2 s otra tanda)."""
    if t < t0:
        return ""
    s = []
    for a, v, r, f in ESCOMBROS:
        k = ((t - t0) * 0.9 + f) % 1
        px = x + math.cos(a) * v * k
        py = y + math.sin(a) * v * k - 200 * k + 380 * k * k
        s.append(f"<g transform='translate({px:.0f},{py:.0f}) rotate({k * 400 + a * 50:.0f})'><path d='M{-r} 0 L{-r * 0.3:.0f} {-r} L{r} {-r * 0.4:.0f} L{r * 0.6:.0f} {r * 0.8:.0f} Z' "
                 f"fill='{col}' stroke='{INK}' stroke-width='4' opacity='{1 - k:.2f}'/></g>")
    return "".join(s)


def cielo(t, top="#7fd3ff", bot="#e3f7ff", ancho=False, idg="cg"):
    x0, x1 = (-1000, 2920) if ancho else (0, W)
    s = [f"<defs><linearGradient id='{idg}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{bot}'/></linearGradient></defs>",
         f"<rect x='{x0}' y='-700' width='{x1 - x0}' height='1800' fill='url(#{idg})'/>"]
    for i, (cx, cy, sc) in enumerate([(300, 150, 1.1), (1000, 110, 0.9), (1650, 190, 1.0)]):
        dx = (t * 16 * (1 + i * 0.3))
        xx = (cx + dx) % 2300 - 300
        s.append(f"<g transform='translate({xx:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    return "".join(s)


def suelo(y0, t, cols=("#a8703f", "#8a5a34", "#714628", "#5a371f"), ancho=False, hierba="#5cbf4a"):
    """Corte de tierra con capas y piedrecitas; la superficie (hierba) en y0."""
    x0, x1 = (-1000, 2920) if ancho else (-20, 1940)
    s = []
    bh = (1100 - y0) / len(cols)
    for i, c in enumerate(cols):
        yy = y0 + i * bh
        ola = " ".join(f"Q{x0 + j * 240 + 120:.0f} {yy + 14 * math.sin(j * 1.7 + i):.0f} {x0 + (j + 1) * 240:.0f} {yy:.0f}" for j in range(int((x1 - x0) / 240) + 1))
        s.append(f"<path d='M{x0} {yy:.0f} {ola} L{x1 + 240} 1800 L{x0} 1800 Z' fill='{c}'" + (f" stroke='{INK}' stroke-width='{LW}'" if i == 0 else "") + "/>")
    for px, py, r, o in PIEDRAS:
        if x0 <= px <= x1:
            yy = y0 + 40 + py * (1060 - y0)
            s.append(f"<ellipse cx='{px:.0f}' cy='{yy:.0f}' rx='{r:.0f}' ry='{r * 0.65:.0f}' fill='{mix('#c49a6c', '#4a2c1a', py)}' stroke='{INK}' stroke-width='4' opacity='{o:.2f}'/>")
    if hierba:
        s.append(f"<path d='M{x0} {y0 - 6} " + " ".join(f"L{x:.0f} {y0 - 6 - (18 if (x // 30) % 2 else 4)}" for x in range(int(x0), int(x1) + 60, 30)) +
                 f" L{x1 + 40} {y0 + 10} L{x0} {y0 + 10} Z' fill='{hierba}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    return "".join(s)


def pino(x, base, s, col="#2f8f4e", tronco="#7a4a26", nieve=False):
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>",
         f"<rect x='-16' y='-70' width='32' height='72' fill='{tronco}' stroke='{INK}' stroke-width='6'/>"]
    for i, (w, y) in enumerate(((110, -60), (90, -140), (66, -215))):
        g.append(f"<path d='M{-w} {y} L0 {y - 120} L{w} {y} Z' fill='{mix(col, '#000000', 0.08 * i)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        if nieve:
            g.append(f"<path d='M{-w * 0.45:.0f} {y - 66} L0 {y - 120} L{w * 0.45:.0f} {y - 66} Q0 {y - 50} {-w * 0.45:.0f} {y - 66} Z' fill='#fff'/>")
    g.append("</g>")
    return "".join(g)


def reloj_arena(cx, cy, s, ang, k, op=1.0):
    """Reloj de arena (k = fracción de arena que ha caído)."""
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) rotate({ang:.1f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<rect x='-70' y='-112' width='140' height='20' rx='8' fill='#a5683a' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='-70' y='92' width='140' height='20' rx='8' fill='#a5683a' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-52 -92 L52 -92 Q50 -30 8 0 Q50 30 52 92 L-52 92 Q-50 30 -8 0 Q-50 -30 -52 -92 Z' fill='#e8f7ff' fill-opacity='0.8' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M{-44 + 34 * k:.0f} {-80 + 70 * k:.0f} L{44 - 34 * k:.0f} {-80 + 70 * k:.0f} L0 -4 Z' fill='#ffcc4d'/>"
            f"<path d='M{-46 * k:.0f} {88 - 60 * k:.0f} L{46 * k:.0f} {88 - 60 * k:.0f} L50 88 L-50 88 Z' fill='#ffcc4d'/>"
            f"<line x1='0' y1='0' x2='0' y2='86' stroke='#ffcc4d' stroke-width='4' opacity='{1 if k < 0.98 else 0}'/></g>")


def flecha_v(x, y_bajo, y_alto, k, col="#ffd23f"):
    """Flecha doble vertical que crece de abajo arriba (k de 0 a 1)."""
    if k <= 0:
        return ""
    ya = lerp(y_bajo, y_alto, k)
    return (f"<line x1='{x}' y1='{y_bajo}' x2='{x}' y2='{ya:.0f}' stroke='{INK}' stroke-width='20' stroke-linecap='round'/>"
            f"<line x1='{x}' y1='{y_bajo}' x2='{x}' y2='{ya:.0f}' stroke='{col}' stroke-width='10' stroke-linecap='round'/>"
            f"<path d='M{x - 30} {ya + 34:.0f} L{x} {ya - 6:.0f} L{x + 30} {ya + 34:.0f} Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M{x - 30} {y_bajo - 34} L{x} {y_bajo + 6} L{x + 30} {y_bajo - 34} Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


# ================= capítulo 0: gancho =================
def cueva_mini(t, k):
    """Bolsa de cueva bajo tierra que se ilumina: selva y una nube dentro."""
    s = [f"<path d='M1240 900 Q1230 700 1400 660 Q1560 620 1720 690 Q1830 760 1800 900 Q1600 960 1420 950 Q1280 945 1240 900 Z' fill='{mix('#2a1a12', '#bfe6c9', k)}' stroke='{INK}' stroke-width='{LW}'/>"]
    if k > 0:
        s.append(f"<path d='M1480 668 L1560 660 L1640 900 L1400 900 Z' fill='#fff6c8' opacity='{0.5 * k:.2f}'/>")
        for i, tx in enumerate((1330, 1420, 1520, 1620, 1720)):
            hh = 90 + (i * 37) % 60
            sw = 6 * math.sin(t * 2 + i)
            s.append(f"<g opacity='{k:.2f}'><rect x='{tx - 7}' y='{910 - hh}' width='14' height='{hh}' fill='#7a4a26' stroke='{INK}' stroke-width='4'/>"
                     f"<circle cx='{tx + sw:.0f}' cy='{910 - hh}' r='{38 + (i % 2) * 10}' fill='{['#3fae5a', '#2f8f4e', '#56c46a'][i % 3]}' stroke='{INK}' stroke-width='5'/></g>")
        cx = 1500 + 40 * math.sin(t * 0.8)
        s.append(f"<g transform='translate({cx:.0f},735) scale({0.55 * k:.2f})' opacity='{k:.2f}'><path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#fff' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/></g>")
    return "".join(s)


def esc_intro(t, dur, m):
    s = [cielo(t, idg="ci"), f"<circle cx='1500' cy='170' r='70' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>"]
    s.append(pino(260, 560, 0.9) + pino(430, 565, 0.7) + pino(1720, 560, 0.8))
    s.append(suelo(560, t))
    # tesoros escondidos bajo tierra
    s.append(f"<path d='M300 860 Q300 800 380 790 Q470 785 500 840 Q510 900 420 910 Q320 915 300 860 Z' fill='#3a8fd6' stroke='{INK}' stroke-width='7'/>"
             f"<path d='M340 830 Q380 815 420 822' fill='none' stroke='#bfe9ff' stroke-width='7' stroke-linecap='round'/>")
    for i, (cx, cy, a) in enumerate(((620, 840, -20), (650, 830, 10), (680, 845, 30))):
        s.append(f"<g transform='translate({cx},{cy}) rotate({a})'><path d='M0 30 L-14 0 L0 -50 L14 0 Z' fill='#f4f1e6' stroke='{INK}' stroke-width='5' opacity='{0.75 + 0.25 * math.sin(t * 3 + i):.2f}'/></g>")
    s.append(cueva_mini(t, seg(t, m[2] + 1.2, m[2] + 2.6)))
    s.append(destellos(1520, 780, seg(t, m[2] + 1.6, m[2] + 3.6), 12, 260))
    # Taladrín sale de la tierra desde el fotograma 0
    sale = seg(t, 0, 1.3)
    baja = seg(t, m[-1] + 0.5, dur)
    x = 920 + lerp(0, 160, baja)
    y = lerp(900, 455, sale) + (8 * math.sin(t * 3) if sale >= 1 else 0) + lerp(0, 700, baja)
    ang = lerp(-90, 0, seg(t, 0.4, 1.6)) + lerp(0, 90, seg(t, m[-1] + 0.3, m[-1] + 1.0))
    if t < 2.5:
        s.append(f"<rect x='840' y='566' width='160' height='{max(0, y + 140 - 566):.0f}' fill='#2a1a12' opacity='{1 - seg(t, 1.2, 2.4):.2f}'/>")
        s.append(f"<ellipse cx='920' cy='566' rx='{lerp(40, 190, sale):.0f}' ry='26' fill='#3a2414' stroke='{INK}' stroke-width='6'/>")
        s.append(escombros(t, 920, 560, 0.0))
    if baja > 0:
        s.append(f"<ellipse cx='1080' cy='566' rx='170' ry='26' fill='#3a2414' stroke='{INK}' stroke-width='6'/>")
        s.append(escombros(t, 1080, 560, m[-1] + 0.6))
    s.append(taladrin(x, y, 1.05, t, ang=ang, guino=(m[1] + 1.2 < t < m[1] + 1.5),
                      sorpresa=1.0 if (m[2] + 1.4 < t < m[3]) else 0.0))
    return "".join(s)


# ================= capítulo 1: la cascada bajo el mar =================
def esc_cascada(t, dur, m):
    s = ["<defs><linearGradient id='mar1' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#47b8dd'/>"
         "<stop offset='0.55' stop-color='#14629e'/><stop offset='1' stop-color='#06234a'/></linearGradient>"
         "<linearGradient id='fria' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#1f4fa8'/><stop offset='1' stop-color='#0b2a6a'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#mar1)'/>"]
    # superficie y bloques de hielo flotando
    ola = "".join(f"Q{60 + i * 120:.0f} {150 + 10 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 155 " for i in range(17))
    s.append(f"<path d='M0 0 L1920 0 L1920 155 {''.join([])}' fill='none'/>")
    s.append(f"<path d='M0 0 L0 155 {ola} L1920 0 Z' fill='#cfeeff' stroke='{INK}' stroke-width='6'/>")
    for i, (ix, w) in enumerate(((330, 120), (560, 80), (1500, 100))):
        yy = 150 + 4 * math.sin(t * 1.5 + i)
        s.append(f"<path d='M{ix - w} {yy:.0f} L{ix - w * 0.6:.0f} {yy - 40:.0f} L{ix + w * 0.5:.0f} {yy - 46:.0f} L{ix + w} {yy:.0f} L{ix + w * 0.7:.0f} {yy + 50:.0f} L{ix - w * 0.8:.0f} {yy + 46:.0f} Z' fill='#f4fbff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # fondo: plataforma alta a la izquierda, gran escalón y fondo profundo
    s.append(f"<path d='M-20 560 Q300 545 560 560 Q700 566 760 600 Q800 700 860 860 Q920 990 1100 1000 L1940 1000 L1940 1100 L-20 1100 Z' fill='#4a3f5c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append("<path d='M-20 640 Q300 630 600 640 L640 1100 L-20 1100 Z' fill='#3b3250'/>")
    # agua templada (arriba): ondas anaranjadas suaves
    for i in range(6):
        wx = (i * 330 + t * 50) % 2100 - 100
        s.append(f"<path d='M{wx:.0f} {300 + (i % 3) * 50} q30 -14 60 0 q30 14 60 0' fill='none' stroke='#ffc38a' stroke-width='6' stroke-linecap='round' opacity='0.55'/>")
    # agua helada (más pesada) que llega por la plataforma
    k1 = seg(t, m[1] - 0.3, m[1] + 2.5)
    k2 = seg(t, m[2] + 0.4, m[2] + 3.2)
    fuerza = 1 + seg(t, m[4], m[4] + 1.0)
    if k1 > 0:
        xf = lerp(-20, 770, k1)
        s.append(f"<path d='M-20 470 Q{xf * 0.5:.0f} 455 {xf:.0f} 470 L{xf:.0f} 556 Q{xf * 0.5:.0f} 552 -20 560 Z' fill='url(#fria)' opacity='0.92' stroke='{INK}' stroke-width='5'/>")
        for i in range(12):
            k = (t * 0.5 * fuerza + i / 12) % 1
            lx = -20 + k * 790
            if lx < xf - 40:
                s.append(f"<line x1='{lx:.0f}' y1='{482 + (i % 4) * 18}' x2='{lx + 50:.0f}' y2='{482 + (i % 4) * 18}' stroke='#9fd0ff' stroke-width='6' stroke-linecap='round' opacity='0.8'/>")
        for i in range(4):   # copitos de frío
            cx = (i * 190 + t * 40) % max(60, xf) - 10; cy = 512 + 18 * math.sin(t * 2 + i)
            s.append(f"<g transform='translate({cx:.0f},{cy:.0f}) rotate({t * 40 + i * 30:.0f})' opacity='0.9'>" +
                     "".join(f"<line x1='0' y1='-14' x2='0' y2='14' stroke='#ffffff' stroke-width='5' stroke-linecap='round' transform='rotate({a})'/>" for a in (0, 60, 120)) + "</g>")
    # la cascada submarina: cortina que cae por el escalón
    if k2 > 0:
        # borde exterior de la cortina (de 760,470 cae hasta 1250,1000)
        pts_out = [(lerp(770, 1380, math.sin(u * math.pi / 2) ** 0.8), lerp(470, 1000, u)) for u in [i / 10 for i in range(11)]]
        pts_in = [(lerp(760, 1060, u ** 1.5) - 10, lerp(556, 1000, u)) for u in [i / 10 for i in range(11)]]
        n = max(1, int(10 * k2))
        po = pts_out[:n + 1]; pi_ = pts_in[:n + 1]
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in po) + " L" + " L".join(f"{x:.0f} {y:.0f}" for x, y in reversed(pi_)) + " Z"
        s.append(f"<path d='{d}' fill='#2f6fd0' opacity='0.95' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        s.append(f"<path d='M{po[0][0]:.0f} {po[0][1]:.0f} " + " ".join(f"L{x - 14:.0f} {y + 6:.0f}" for x, y in po[1:]) + "' fill='none' stroke='#cfeaff' stroke-width='10' stroke-linecap='round' opacity='0.8'/>")
        for i in range(30):
            k = (t * 0.45 * fuerza + i / 30) % 1
            if k < n / 10:
                j = k * 10; a_ = int(j); b_ = min(10, a_ + 1); f = j - a_
                fr = 0.2 + 0.6 * ((i * 7) % 5) / 4
                xo = lerp(po[min(a_, len(po) - 1)][0], po[min(b_, len(po) - 1)][0], f)
                xi = lerp(pi_[min(a_, len(pi_) - 1)][0], pi_[min(b_, len(pi_) - 1)][0], f)
                yy = lerp(470, 1000, k) + (1 - fr) * 40
                xx = lerp(xi, xo, fr)
                s.append(f"<line x1='{xx:.0f}' y1='{yy:.0f}' x2='{xx + 14:.0f}' y2='{yy + 70:.0f}' stroke='#d8efff' stroke-width='7' stroke-linecap='round' opacity='0.85'/>")
        # remolinos abajo
        if k2 > 0.8:
            for i in range(16):
                k = (t * 0.8 * fuerza + i / 16) % 1
                s.append(f"<circle cx='{1060 + i * 26 + k * 140:.0f}' cy='{990 - k * 160:.0f}' r='{12 + 22 * k:.0f}' fill='#d8f3ff' fill-opacity='0.3' stroke='#fff' stroke-width='3' opacity='{1 - k:.2f}'/>")
    # comparación: la cascada más alta de tierra (pequeña) junto a la medida de la submarina
    cmp_ = seg(t, m[3] + 0.6, m[3] + 1.6) * (1 - seg(t, m[4] + 1.5, m[4] + 2.3))
    s.append(flecha_v(1440, 990, 500, seg(t, m[3] - 0.1, m[3] + 1.0) * (1 - seg(t, m[4] + 1.5, m[4] + 2.3))))
    if cmp_ > 0:
        sc = rebote(t, m[3] + 0.6) * (1 - seg(t, m[4] + 1.5, m[4] + 2.3))
        s.append(f"<g transform='translate(1640,990) scale({sc:.2f})'>"
                 "<path d='M-90 0 L-80 -100 L-20 -135 L0 -135 L0 0 Z' fill='#6aa84f' stroke='#2a1a14' stroke-width='6' stroke-linejoin='round'/>"
                 "<path d='M0 -135 L20 -135 L70 -60 L90 0 Z' fill='#8a6a4a' stroke='#2a1a14' stroke-width='6' stroke-linejoin='round'/>"
                 "<rect x='-4' y='-135' width='12' height='135' fill='#bfe9ff' stroke='#2a1a14' stroke-width='3'/></g>")
        s.append(flecha_v(1760, 990, 855, cmp_, "#ffffff"))
    s.append(destellos(1440, 520, seg(t, m[3] + 0.9, m[3] + 2.6), 12, 200))
    # Taladrín se sumerge y mira la cascada
    entra = seg(t, 0, 2.5)
    tx = lerp(1300, 1400, entra) + 20 * math.sin(t * 0.7); ty = lerp(60, 330, entra) + 12 * math.sin(t * 1.3)
    temblor = 5 * math.sin(t * 40) * seg(t, m[4], m[4] + 0.5)
    s.append(taladrin(tx + temblor, ty, 0.62, t, ang=lerp(60, 0, entra), perfora=0.4, vuela=True, dirx=-1,
                      sorpresa=1.0 if (m[3] < t < m[3] + 2.0 or t > m[4] + 0.2) else 0.0))
    for i, (bx, by, r) in enumerate(BURB[:10]):
        k = (t * 0.7 + bx) % 1
        s.append(f"<circle cx='{tx + 120 + 30 * math.sin(t * 3 + i):.0f}' cy='{ty - k * 200:.0f}' r='{r * 0.7:.0f}' fill='#d8f3ff' fill-opacity='0.35' stroke='#fff' stroke-width='3' opacity='{1 - k:.2f}'/>")
    return "".join(s)


# ================= capítulo 2: el agua más antigua =================
def torre_mina(x, base, s):
    return (f"<g transform='translate({x},{base}) scale({s})'>"
            f"<path d='M-70 0 L-40 -190 L40 -190 L70 0' fill='none' stroke='{INK}' stroke-width='16' stroke-linejoin='round'/>"
            f"<path d='M-70 0 L-40 -190 L40 -190 L70 0' fill='none' stroke='#c0392b' stroke-width='8' stroke-linejoin='round'/>"
            f"<path d='M-58 -60 L58 -60 M-48 -125 L48 -125 M-58 -60 L48 -125 M58 -60 L-48 -125' stroke='#c0392b' stroke-width='6'/>"
            f"<circle cx='0' cy='-200' r='28' fill='#9aa3ad' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='-110' y='-60' width='70' height='60' fill='#d9d4cc' stroke='{INK}' stroke-width='6'/></g>")


def fosil_dino(x, y, s, op):
    """Esqueleto fósil de un dinosaurio (saurópodo) incrustado en la roca."""
    vert = "".join(f"<circle cx='{-120 + i * 24}' cy='{-6 * math.sin(i / 3):.0f}' r='8' fill='#f3e6c4' stroke='{INK}' stroke-width='3'/>" for i in range(11))
    cost = "".join(f"<path d='M{-40 + i * 18} 0 q4 28 -6 44' fill='none' stroke='#f3e6c4' stroke-width='6' stroke-linecap='round'/>" for i in range(5))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<ellipse rx='240' ry='90' fill='#6e4a30' opacity='0.5'/>{cost}{vert}"
            f"<path d='M140 -10 Q190 -70 210 -110' fill='none' stroke='#f3e6c4' stroke-width='10' stroke-linecap='round'/>"
            f"<ellipse cx='222' cy='-118' rx='22' ry='13' fill='#f3e6c4' stroke='{INK}' stroke-width='3'/>"
            f"<path d='M-130 0 Q-200 10 -240 50' fill='none' stroke='#f3e6c4' stroke-width='8' stroke-linecap='round'/>"
            f"<path d='M-60 30 L-70 80 M40 30 L50 80' stroke='#f3e6c4' stroke-width='10' stroke-linecap='round'/></g>")


def fosil_helecho(x, y, s, op):
    hojas = "".join(f"<path d='M0 {-i * 18} q{30 - i * 2} -10 {44 - i * 3} {-4}' fill='none' stroke='#f3e6c4' stroke-width='5' stroke-linecap='round'/>"
                    f"<path d='M0 {-i * 18} q{-30 + i * 2} -10 {-44 + i * 3} {-4}' fill='none' stroke='#f3e6c4' stroke-width='5' stroke-linecap='round'/>" for i in range(7))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f}) rotate(-15)' opacity='{op:.2f}'>"
            f"<ellipse cx='0' cy='-60' rx='80' ry='100' fill='#6e4a30' opacity='0.5'/>"
            f"<path d='M0 20 L0 -130' stroke='#f3e6c4' stroke-width='6'/>{hojas}</g>")


def esc_agua(t, dur, m):
    s = [cielo(t, "#9fd4ff", "#f0f8ff", idg="c2")]
    for px in (120, 280, 1300, 1480, 1660, 1830):
        s.append(pino(px, 250, 0.55, "#2f7f4e", nieve=True))
    s.append(torre_mina(900, 250, 0.8))
    s.append(suelo(250, t, cols=("#9a8a7a", "#7d6c5e", "#5e5048", "#463a36", "#2e2629"), hierba="#f4fbff"))
    # pozo de la mina
    s.append(f"<rect x='880' y='250' width='40' height='850' fill='#1c1416' stroke='{INK}' stroke-width='5'/>")
    # fósiles (más arriba = más modernos)
    fo = seg(t, m[2] - 0.2, m[2] + 1.0)
    s.append(fosil_dino(1450, 420, 0.7, 0.35 + 0.65 * fo))
    s.append(fosil_helecho(380, 470, 0.8, 0.35 + 0.65 * fo))
    if fo > 0:
        s.append(destellos(1450, 420, seg(t, m[2], m[2] + 1.6), 10, 220) + destellos(380, 430, seg(t, m[2] + 0.3, m[2] + 1.9), 10, 160))
    # grieta y bolsa de agua antiquísima
    brillo = seg(t, m[3] - 0.2, m[3] + 0.8)
    s.append(f"<path d='M1060 700 L1100 760 L1080 800 L1140 860 L1120 920' fill='none' stroke='#120c0e' stroke-width='14' stroke-linecap='round' stroke-linejoin='round'/>")
    s.append(f"<ellipse cx='1300' cy='880' rx='{180 + 20 * brillo:.0f}' ry='70' fill='{mix('#2d5a8a', '#59c8ff', brillo)}' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<ellipse cx='1300' cy='880' rx='{260 * brillo:.0f}' ry='{120 * brillo:.0f}' fill='#7fdcff' opacity='{0.25 * brillo:.2f}'/>")
    s.append("<path d='M1180 860 Q1240 845 1300 852' fill='none' stroke='#cfefff' stroke-width='7' stroke-linecap='round' opacity='0.8'/>")
    gotea = seg(t, m[1] + 0.3, m[1] + 1.2)
    if gotea > 0:
        for i in range(3):
            k = (t * 0.8 + i / 3) % 1
            s.append(f"<path d='M{1100 + i * 12} {770 + k * 120:.0f} q-12 22 0 28 q12 -6 0 -28 Z' fill='#59c8ff' stroke='{INK}' stroke-width='4' opacity='{gotea * (1 - k):.2f}'/>")
    s.append(destellos(1300, 870, seg(t, m[3], m[3] + 1.8), 12, 280, "#bff0ff"))
    # reloj de arena gigante girando (el tiempo que lleva ahí)
    ra = seg(t, m[3] + 0.2, m[3] + 0.8) * (1 - seg(t, m[4] - 0.3, m[4] + 0.2))
    if ra > 0:
        s.append(reloj_arena(1560, 600, 0.9 * ra, (t - m[3]) * 140, (t * 0.8) % 1))
    # Taladrín baja perforando junto al pozo
    baja = seg(t, 0.3, m[1] + 0.3)
    tx = 1000 + lerp(0, 0, baja); ty = lerp(200, 700, baja)
    gira = seg(t, m[1], m[1] + 0.8)
    ang = lerp(90, 0, gira)
    if baja < 1:
        s.append(f"<path d='M1000 260 L1000 {ty:.0f}' stroke='#1c1416' stroke-width='130' opacity='0.85'/>")
        s.append(escombros(t, 1000, ty + 140, 0.5, "#7d6c5e"))
    else:
        s.append(f"<path d='M1000 260 L1000 700' stroke='#1c1416' stroke-width='130' opacity='0.6'/>")
    salado = 1.0 if t > m[4] + 3.0 else 0.0
    probeta = seg(t, m[4] + 0.6, m[4] + 1.6)
    s.append(taladrin(tx - 60 * gira, ty, 0.72, t, ang=ang, perfora=1.0 - 0.8 * gira, luz=0.5 * gira,
                      sorpresa=1.0 if (m[3] < t < m[3] + 2.2) else 0.0, salado=salado))
    if probeta > 0:   # tubo de ensayo con el agua: se lo acerca a la boca
        px = lerp(1250, 1030, probeta); py = lerp(850, 790, probeta)
        ang_p = lerp(0, -40, seg(t, m[4] + 1.8, m[4] + 2.6))
        s.append(f"<g transform='translate({px:.0f},{py:.0f}) rotate({ang_p:.0f})'><rect x='-16' y='-70' width='32' height='110' rx='14' fill='#e8f7ff' fill-opacity='0.8' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='-12' y='-10' width='24' height='46' rx='10' fill='#59c8ff'/></g>")
        if salado:
            for i in range(6):
                k = ((t - m[4] - 3.0) * 1.2 + i / 6) % 1
                s.append(f"<rect x='{940 + i * 22 - 60 * k:.0f}' y='{660 - k * 120:.0f}' width='12' height='12' fill='#fff' stroke='{INK}' stroke-width='3' transform='rotate(45 {946 + i * 22 - 60 * k:.0f} {666 - k * 120:.0f})' opacity='{1 - k:.2f}'/>")
    return "".join(s)


# ================= capítulo 3: el hongo gigante =================
def _cordones():
    r = np.random.default_rng(77)
    cs = []
    for c in range(16):
        lado = -1 if c % 2 else 1
        y0 = 720; yt = r.uniform(640, 1040)
        pts = []
        for j in range(60):
            x = 960 + lado * j * 34
            y = lerp(y0, yt, min(1, j / 12)) + 28 * math.sin(j * 0.6 + c)
            pts.append((x, y))
        ramas = []
        for j in range(3, 58, 4):
            bx, by = pts[j]
            dy = -1 if r.random() < 0.5 else 1
            ramas.append((j, [(bx + lado * q * 22, by + dy * q * 24 + 8 * math.sin(q + c)) for q in range(1, 4)]))
        cs.append((pts, ramas))
    return cs


CORDONES = _cordones()


def seta_miel(x, y, s, ang=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"
            f"<path d='M-10 0 Q-14 -50 -6 -90 L8 -90 Q14 -50 10 0 Z' fill='#f6ecd2' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-16 -60 Q0 -52 16 -60 L14 -54 Q0 -46 -14 -54 Z' fill='#e8d8a8' stroke='{INK}' stroke-width='3'/>"
            f"<path d='M-52 -88 Q-46 -130 0 -134 Q46 -130 52 -88 Q0 -78 -52 -88 Z' fill='#d9a441' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='-118' r='12' fill='#a8702a'/><circle cx='-24' cy='-104' r='4' fill='#8a5a20'/><circle cx='22' cy='-108' r='4' fill='#8a5a20'/></g>")


def grupo_setas(x, y, s):
    return (seta_miel(x - 34 * s, y, 0.8 * s, -14) + seta_miel(x + 30 * s, y, 0.7 * s, 12) + seta_miel(x, y + 4, 1.0 * s))


def esc_hongo(t, dur, m):
    zk = seg(t, m[3] - 0.2, m[3] + 2.2)
    z = lerp(1.0, 0.5, zk) * (1 + 0.0 * zk)
    # cielo que cambia de color rápido (pasan los siglos) en la frase 4
    siglos = seg(t, m[4] - 0.2, m[4] + 0.6) * (1 - seg(t, m[5] - 0.6, m[5]))
    fase = (t * 1.6) % 1 if siglos > 0 else 0
    top = mix("#7fd3ff", mix("#ff9a5a", "#1a2a5a", fase), siglos)
    bot = mix("#e3f7ff", mix("#ffe0a8", "#3a4a8a", fase), siglos)
    g = [cielo(t, top, bot, ancho=True, idg="c3")]
    xs = list(range(-900, 2900, 230))
    for i, px in enumerate(xs):
        g.append(pino(px + 40 * math.sin(i * 2.3), 560, 0.9 + 0.2 * ((i * 7) % 3) / 2, ["#2f8f4e", "#3a9a52", "#277a44"][i % 3]))
    g.append(suelo(560, t, cols=("#7a5232", "#6a4429", "#5a3922", "#4a2e1c"), ancho=True, hierba="#6cbf4a"))
    # raíces
    for i, px in enumerate(xs):
        rx = px + 40 * math.sin(i * 2.3)
        for dx in (-60, 0, 60):
            g.append(f"<path d='M{rx:.0f} 566 Q{rx + dx * 0.6:.0f} 640 {rx + dx * 1.4:.0f} 700' fill='none' stroke='#3a2414' stroke-width='9' stroke-linecap='round'/>")
    # cordones del hongo que se extienden de raíz en raíz
    rr = lerp(0, 1900, seg(t, m[2] - 0.2, m[3] + 1.0))
    brillo = seg(t, m[3] + 0.2, m[3] + 1.2)
    if rr > 0:
        for capa, (col, ancho_) in enumerate((("#ffe9a8", 26), ("#2a1a10", 11), ("#f3e6c4", 5))):
            if capa == 0 and brillo <= 0:
                continue
            for pts, ramas in CORDONES:
                vis = [p for p in pts if abs(p[0] - 960) <= rr]
                if len(vis) > 1:
                    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in vis)
                    g.append(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{ancho_}' stroke-linecap='round' stroke-linejoin='round'" +
                             (f" opacity='{0.45 * brillo:.2f}'" if capa == 0 else "") + "/>")
                for j, rp in ramas:
                    if abs(pts[j][0] - 960) <= rr - 40:
                        d = f"M{pts[j][0]:.0f} {pts[j][1]:.0f} " + " ".join(f"L{x:.0f} {y:.0f}" for x, y in rp)
                        g.append(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{ancho_ * 0.7:.0f}' stroke-linecap='round'" +
                                 (f" opacity='{0.45 * brillo:.2f}'" if capa == 0 else "") + "/>")
    # setas color miel al pie de los árboles
    for i, px in enumerate(xs):
        if i % 2 == 0:
            rx = px + 40 * math.sin(i * 2.3)
            g.append(grupo_setas(rx + 70, 566, 0.75))
    escena = "".join(g)
    s = [zoom(960, 600, z, escena)]
    s.append(destellos(960, 700, seg(t, m[3] + 0.4, m[3] + 2.4), 14, 420, "#fff3c0"))
    # Taladrín: aparece junto a unas setas, se sorprende y se mete bajo tierra
    sale = seg(t, 0.2, 1.4)
    entra = seg(t, m[2] - 0.4, m[2] + 0.6)
    if entra < 1:
        tx = 700; ty = lerp(640, 470, sale) + lerp(0, 260, entra)
        s.append(f"<g transform='translate(960,600) scale({z:.3f}) translate(-960,-600)'>"
                 f"{taladrin(tx, ty, 0.62, t, ang=lerp(0, 60, entra), perfora=0.3 + 0.7 * entra, sorpresa=1.0 if (m[1] < t < m[2] - 0.4) else 0.0)}</g>")
        s.append(f"<g transform='translate(960,600) scale({z:.3f}) translate(-960,-600)'>{grupo_setas(960, 566, 1.0)}</g>")
    else:
        avanza = seg(t, m[2] + 0.6, m[3] + 1.0)
        tx = lerp(780, 1500, avanza); ty = 760 + 20 * math.sin(t * 2)
        sale2 = seg(t, m[5] - 0.2, m[5] + 1.2)
        tx += lerp(0, 0, sale2); ty += lerp(0, 600, sale2)
        s.append(f"<g transform='translate(960,600) scale({z:.3f}) translate(-960,-600)'>"
                 f"{taladrin(tx, ty, 0.62, t, ang=lerp(0, 70, sale2), luz=0.6, sorpresa=1.0 if m[3] < t < m[3] + 2.5 else 0.0)}"
                 f"{grupo_setas(960, 566, 1.0)}</g>")
    # calor que sube desde abajo (cliffhanger)
    cal = seg(t, m[5] + 0.3, dur)
    if cal > 0:
        s.append(f"<defs><linearGradient id='calor' x1='0' y1='1' x2='0' y2='0'><stop offset='0' stop-color='#ff5a1a' stop-opacity='0.85'/><stop offset='1' stop-color='#ff5a1a' stop-opacity='0'/></linearGradient></defs>"
                 f"<rect y='{lerp(1080, 500, cal):.0f}' width='{W}' height='700' fill='url(#calor)'/>")
    return "".join(s)


# ================= capítulo 4: la cueva de los cristales =================
CRISTALES = [  # (cx, cy, largo, grosor, ángulo, aparece)
    (520, 640, 1150, 70, -28, 0.0), (1300, 600, 1250, 80, 22, 0.25), (900, 760, 1300, 90, -6, 0.5),
    (1650, 760, 700, 60, -55, 0.7), (250, 820, 650, 55, 40, 0.85), (1150, 420, 900, 50, -12, 1.0),
    (700, 420, 600, 45, 35, 1.15), (1560, 360, 520, 40, 60, 1.3),
]


def cristal(cx, cy, L, gr, ang, k, op=0.9):
    if k <= 0:
        return ""
    L = L * k
    p = gr * 0.7
    pts = f"{-L / 2:.0f},0 {-L / 2 + p:.0f},{-gr / 2:.0f} {L / 2 - p:.0f},{-gr / 2:.0f} {L / 2:.0f},0 {L / 2 - p:.0f},{gr / 2:.0f} {-L / 2 + p:.0f},{gr / 2:.0f}"
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) rotate({ang:.1f})'>"
            f"<polygon points='{pts}' fill='#f6f1e2' fill-opacity='{op:.2f}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<polygon points='{-L / 2 + p:.0f},2 {L / 2 - p:.0f},2 {L / 2:.0f},0 {L / 2 - p:.0f},{gr / 2:.0f} {-L / 2 + p:.0f},{gr / 2:.0f} {-L / 2:.0f},0' fill='#d8cdb0' fill-opacity='0.7'/>"
            f"<line x1='{-L / 2 + p + 10:.0f}' y1='{-gr / 4:.0f}' x2='{L / 2 - p - 30:.0f}' y2='{-gr / 4:.0f}' stroke='#fff' stroke-width='6' stroke-linecap='round' opacity='0.9'/>"
            f"<polygon points='{pts}' fill='none' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def explorador(x, y, s, t):
    """Persona pequeña con traje naranja y casco (para comparar tamaños)."""
    b = 4 * math.sin(t * 3)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<rect x='-22' y='-40' width='16' height='44' rx='6' fill='#e8701a' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='6' y='-40' width='16' height='44' rx='6' fill='#e8701a' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='-30' y='-110' width='60' height='76' rx='18' fill='#ff8a2a' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='-26' y='-104' width='18' height='44' rx='6' fill='#cfeeff' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M28 -96 Q50 {-120 + b:.0f} 52 {-140 + b:.0f}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
            f"<path d='M28 -96 Q50 {-120 + b:.0f} 52 {-140 + b:.0f}' fill='none' stroke='#ff8a2a' stroke-width='6' stroke-linecap='round'/>"
            f"<circle cx='0' cy='-132' r='24' fill='#f2c9a0' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-28 -136 Q-26 -166 0 -168 Q26 -166 28 -136 Z' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='-7' cy='-128' r='3' fill='{INK}'/><circle cx='9' cy='-128' r='3' fill='{INK}'/></g>")


def termometro(x, y, k, op):
    alto = 280
    return (f"<g transform='translate({x},{y})' opacity='{op:.2f}'>"
            f"<rect x='-26' y='{-alto}' width='52' height='{alto + 10}' rx='26' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-12' y='{-alto * k + 10:.0f}' width='24' height='{alto * k:.0f}' fill='#e8382f'/>"
            f"<circle cy='40' r='50' fill='#e8382f' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<line x1='26' y1='{-alto + 40 + i * 50}' x2='6' y2='{-alto + 40 + i * 50}' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + "</g>")


def esc_cristales(t, dur, m):
    s = ["<defs><radialGradient id='cv4' cx='0.5' cy='0.55' r='0.75'><stop offset='0' stop-color='#d9833a'/>"
         "<stop offset='0.6' stop-color='#8a4a22'/><stop offset='1' stop-color='#3a1a0c'/></radialGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#cv4)'/>"]
    # paredes, techo y suelo de la cueva
    s.append(f"<path d='M-20 -20 L1940 -20 L1940 180 Q1700 120 1500 200 Q1300 140 1060 190 Q800 120 560 190 Q300 130 -20 210 Z' fill='#4a2410' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-20 900 Q300 870 600 905 Q900 880 1200 900 Q1500 875 1940 900 L1940 1100 L-20 1100 Z' fill='#5a2e16' stroke='{INK}' stroke-width='{LW}'/>")
    # agua del pasado (frase 3): la cueva llena de agua caliente y los cristales creciendo
    agua = seg(t, m[3] - 0.2, m[3] + 0.6) * (1 - seg(t, m[4] - 0.8, m[4] + 0.2))
    crece = seg(t, m[3] + 0.4, m[4] - 0.8)
    for cx, cy, L, gr, ang, ap in CRISTALES:
        k = rebote(t, m[1] + 1.2 + ap) if t < m[3] else 1.0
        if agua > 0.5:
            k = lerp(0.15, 1.0, crece)
        s.append(cristal(cx, cy, L, gr, ang, k))
    if agua > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#3aa0d8' opacity='{0.42 * agua:.2f}'/>")
        for i, (bx, by, r) in enumerate(BURB):
            k = (t * 0.25 + by) % 1
            s.append(f"<circle cx='{bx * W:.0f}' cy='{1000 - k * 900:.0f}' r='{r:.0f}' fill='#d8f3ff' fill-opacity='0.3' stroke='#fff' stroke-width='3' opacity='{agua * (1 - k):.2f}'/>")
        s.append(reloj_arena(1680, 560, 0.75 * agua, 0, crece, agua))
    # persona para comparar (frase 2)
    per = seg(t, m[2] - 0.2, m[2] + 0.6) * (1 - seg(t, m[3] - 0.4, m[3]))
    if per > 0:
        s.append(f"<g opacity='{per:.2f}'>{explorador(900, 735, 0.85, t)}</g>")
        s.append(flecha_v(1560, 800, 330, seg(t, m[2] + 0.4, m[2] + 1.6) * (1 - seg(t, m[3] - 0.4, m[3])), "#ffffff"))
    # oscuridad del túnel al principio: se enciende la luz y aparece la cueva (frase 1)
    luz = seg(t, m[1] + 0.8, m[1] + 1.6)
    if luz < 1:
        s.append(f"<g opacity='{1 - luz:.2f}'><rect width='{W}' height='{H}' fill='#3a2214'/>"
                 f"<path d='M-20 -20 L1940 -20 L1940 330 Q960 250 -20 330 Z' fill='#24140a' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M-20 860 Q960 820 1940 860 L1940 1100 L-20 1100 Z' fill='#4a2a16' stroke='{INK}' stroke-width='{LW}'/>"
                 + "".join(f"<rect x='{(i * 420 - t * 0) % 2100 - 100:.0f}' y='300' width='40' height='580' fill='#8a5a2a' stroke='{INK}' stroke-width='6'/>"
                           f"<rect x='{(i * 420) % 2100 - 140:.0f}' y='290' width='120' height='36' fill='#8a5a2a' stroke='{INK}' stroke-width='6'/>" for i in range(5))
                 + f"<path d='M1700 330 Q1760 600 1700 860 L1940 860 L1940 330 Z' fill='#120804'/>"
                 + f"<rect width='{W}' height='{H}' fill='#0a0503' opacity='0.35'/></g>")
    s.append(destellos(960, 560, seg(t, m[1] + 1.0, m[1] + 3.0), 14, 520, "#fff6d8"))
    # ondas de calor y termómetro (frase 4)
    calor = seg(t, m[4] - 0.2, m[4] + 0.8)
    if calor > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ff5a1a' opacity='{0.16 * calor:.2f}'/>")
        for i in range(7):
            k = (t * 0.6 + i / 7) % 1
            x0 = 200 + i * 250
            s.append(f"<path d='M{x0} {880 - k * 500:.0f} q20 -30 0 -60 q-20 -30 0 -60' fill='none' stroke='#ffe0a0' stroke-width='7' stroke-linecap='round' opacity='{calor * 0.8 * (1 - k):.2f}'/>")
        s.append(termometro(1700, 720, seg(t, m[4], m[4] + 2.2) * 0.92, calor))
    # Taladrín entra con el foco por el túnel
    entra = seg(t, 0, m[1] + 0.8)
    tx = lerp(60, 430, entra); ty = 760 + 8 * math.sin(t * 2)
    s.append(taladrin(tx, ty, 0.62, t, perfora=1.0 - 0.7 * seg(t, m[1], m[1] + 1), luz=0.9 * (1 - luz * 0.6),
                      sorpresa=1.0 if (m[1] + 1.0 < t < m[2] + 2.5) else 0.0, sudor=calor))
    return "".join(s)


# ================= capítulo 5: Son Doong =================
def rascacielos(x, base, w, h, k, col="#7f8fa6"):
    if k <= 0:
        return ""
    hh = h * k
    ven = "".join(f"<rect x='{x + 10 + c * (w - 20) / 3:.0f}' y='{base - hh + 14 + r * 26:.0f}' width='{(w - 20) / 3 - 8:.0f}' height='14' fill='#ffe58a' opacity='0.85'/>"
                  for r in range(int((hh - 20) // 26)) for c in range(3))
    return (f"<rect x='{x}' y='{base - hh:.0f}' width='{w}' height='{hh:.0f}' fill='{col}' stroke='{INK}' stroke-width='6'/>{ven}")


def avion(x, y, s):
    """Avión de pasajeros grande genérico, de perfil mirando a la izquierda."""
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M150 -20 L230 -120 L270 -120 L250 -10 Z' fill='#5ac8ff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-230 0 Q-250 -40 -180 -48 Q-150 -70 -80 -60 L230 -40 Q270 -20 250 10 L-200 30 Q-240 26 -230 0 Z' fill='#f4f6fa' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
            f"<path d='M-20 0 L120 110 L170 110 L80 -6 Z' fill='#c9d3e0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<ellipse cx='60' cy='46' rx='34' ry='16' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='110' cy='82' rx='30' ry='14' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>"
            + "".join(f"<circle cx='{-130 + i * 30}' cy='-22' r='7' fill='#2a4a6a'/>" for i in range(11))
            + f"<path d='M-222 -10 Q-210 -34 -186 -34 L-186 -14 Z' fill='#2a4a6a'/></g>")


def arbol_selva(x, base, s, t, i):
    sw = 8 * math.sin(t * 1.5 + i)
    cols = ["#3fae5a", "#2f8f4e", "#56c46a", "#2a7f44"]
    return (f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"
            f"<path d='M-14 0 Q-10 -90 {-4 + sw / 2:.0f} -170 L{10 + sw / 2:.0f} -170 Q14 -90 14 0 Z' fill='#7a4a26' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='{-50 + sw:.0f}' cy='-180' r='60' fill='{cols[i % 4]}' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='{50 + sw:.0f}' cy='-185' r='62' fill='{cols[(i + 1) % 4]}' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='{sw:.0f}' cy='-235' r='70' fill='{cols[(i + 2) % 4]}' stroke='{INK}' stroke-width='7'/></g>")


def nube(x, y, s, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def esc_cueva(t, dur, m):
    s = ["<defs><linearGradient id='cv5' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3d4a52'/>"
         "<stop offset='1' stop-color='#1e2629'/></linearGradient>"
         "<linearGradient id='rayo5' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.85'/>"
         "<stop offset='1' stop-color='#fff6c8' stop-opacity='0.1'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#cv5)'/>"]
    # dolina: agujero del techo con cielo
    s.append(f"<path d='M1150 -20 L1650 -20 L1620 90 Q1400 140 1180 90 Z' fill='#8fd8ff' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M1190 0 Q1260 40 1300 90 M1600 0 Q1560 50 1580 95' fill='none' stroke='#3a9a52' stroke-width='14' stroke-linecap='round'/>")
    selva = seg(t, m[3] - 0.2, m[3] + 1.0)
    s.append(f"<path d='M1180 90 L1620 90 L1820 900 L960 900 Z' fill='url(#rayo5)' opacity='{0.35 + 0.5 * selva:.2f}'/>")
    # techo y paredes en forma de arco
    s.append(f"<path d='M-20 -20 L1150 -20 L1180 90 Q900 60 600 120 Q300 190 160 420 Q60 640 80 1100 L-20 1100 Z' fill='#2b3438' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M1940 -20 L1650 -20 L1620 90 Q1800 140 1860 400 Q1900 700 1870 1100 L1940 1100 Z' fill='#2b3438' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(9):   # estalactitas
        sx = 300 + i * 100 + (i * 37) % 40
        if sx < 1150:
            yy = 150 + (1100 - sx) * 0.12 if sx < 600 else 110
            s.append(f"<path d='M{sx - 22} {yy - 30:.0f} L{sx} {yy + 50 + (i % 3) * 20:.0f} L{sx + 22} {yy - 30:.0f} Z' fill='#4a565c' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # suelo
    s.append(f"<path d='M-20 900 Q300 880 600 905 Q900 885 1200 905 Q1600 880 1940 900 L1940 1100 L-20 1100 Z' fill='#4a3a2c' stroke='{INK}' stroke-width='{LW}'/>")
    # selva bajo la dolina
    for i, (px, sc) in enumerate(((1060, 0.8), (1200, 1.0), (1340, 0.85), (1480, 1.05), (1620, 0.9), (1750, 0.75))):
        s.append(f"<g opacity='{0.55 + 0.45 * selva:.2f}'>{arbol_selva(px, 905, sc, t, i)}</g>")
    if selva > 0:
        for i in range(3):   # pájaros
            bx = 1100 + ((t * 70 + i * 220) % 650); by = 330 + 30 * i + 10 * math.sin(t * 3 + i)
            w = 14 * math.sin(t * 9 + i)
            s.append(f"<path d='M{bx - 22:.0f} {by + w:.0f} Q{bx - 11:.0f} {by - 12:.0f} {bx:.0f} {by:.0f} Q{bx + 11:.0f} {by - 12:.0f} {bx + 22:.0f} {by + w:.0f}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round' opacity='{selva:.2f}'/>")
    # altura del techo (frase 1)
    s.append(flecha_v(330, 895, 260, seg(t, m[1] + 0.2, m[1] + 1.4) * (1 - seg(t, m[2] - 0.3, m[2] + 0.2)), "#ffd23f"))
    # rascacielos de 40 pisos y avión (frase 2)
    edif = seg(t, m[2] - 0.1, m[2] + 1.2) * (1 - seg(t, m[3] - 0.5, m[3] + 0.3))
    for i, (bx, bw, bh, col) in enumerate(((330, 120, 560, "#7f8fa6"), (460, 110, 500, "#8e9cb3"), (580, 130, 590, "#6f7f98"), (720, 110, 520, "#8e9cb3"), (840, 120, 560, "#7f8fa6"))):
        s.append(rascacielos(bx, 905, bw, bh, edif * clamp(1.2 - i * 0.05)))
    vuelo = seg(t, m[2] + 1.6, m[3] - 0.2)
    if 0 < vuelo < 1:
        s.append(avion(lerp(2100, -400, vuelo), 260 + 20 * math.sin(vuelo * 6), 0.75))
    # nubes junto al techo (frase 4): gran momento
    nb = seg(t, m[4] - 0.1, m[4] + 1.6)
    if nb > 0:
        for i, (nx, ny, sc) in enumerate(((240, 330, 1.6), (620, 250, 1.4), (900, 330, 1.9), (1620, 300, 1.2), (480, 430, 1.1), (1200, 420, 1.0))):
            dx = 40 * math.sin(t * 0.5 + i)
            s.append(nube(nx + dx, ny, sc * (0.5 + 0.5 * nb), nb))
        for i in range(10):   # neblina
            k = (t * 0.2 + i / 10) % 1
            s.append(f"<circle cx='{200 + i * 170:.0f}' cy='{700 - k * 400:.0f}' r='{40 + 60 * k:.0f}' fill='#eef6f8' opacity='{0.18 * nb * (1 - k):.2f}'/>")
        s.append(destellos(900, 220, seg(t, m[4] + 0.3, m[4] + 2.3), 14, 420, "#ffffff"))
    # oscuridad al llegar (frase 0) que se ilumina en la frase 1
    luz = seg(t, m[1] - 0.4, m[1] + 0.8)
    s.append(f"<rect width='{W}' height='{H}' fill='#05080a' opacity='{0.45 * (1 - luz):.2f}'/>")
    # entrada luminosa a la izquierda
    s.append(f"<ellipse cx='60' cy='800' rx='70' ry='110' fill='#bfe9ff' opacity='{0.8 * (1 - luz) + 0.2:.2f}'/>")
    # Taladrín vuela por la cueva
    entra = seg(t, 0, 2.5)
    tx = lerp(-100, 760, entra) + 30 * math.sin(t * 0.8); ty = lerp(780, 640, entra) + 18 * math.sin(t * 1.6)
    if edif > 0.3:
        tx += lerp(0, 340, edif)
    s.append(taladrin(tx, ty, 0.55, t, perfora=0.3, vuela=True, luz=0.8 * (1 - luz),
                      sorpresa=1.0 if (m[1] + 0.2 < t < m[1] + 2.2 or m[4] + 0.2 < t < m[4] + 3) else 0.0))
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


def esc_final(t, dur, m):
    atar = seg(t, 0, 4)
    s = ["<defs><linearGradient id='atar' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{mix('#7fd3ff', '#ff8a6b', atar)}'/><stop offset='1' stop-color='{mix('#e3f7ff', '#ffe0a8', atar)}'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#atar)'/>",
         f"<circle cx='960' cy='{lerp(300, 520, atar):.0f}' r='120' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>"]
    s.append(f"<path d='M-20 620 Q300 470 640 600 Q980 480 1300 590 Q1620 470 1940 600 L1940 700 L-20 700 Z' fill='#8fc26a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(pino(150, 640, 0.7) + pino(1820, 640, 0.75) + pino(1650, 650, 0.6))
    s.append(suelo(660, t))
    # tesoros del viaje bajo tierra
    for i, (cx, cy, a) in enumerate(((1460, 900, -20), (1500, 890, 10), (1540, 905, 30))):
        s.append(f"<g transform='translate({cx},{cy}) rotate({a})'><path d='M0 30 L-14 0 L0 -50 L14 0 Z' fill='#f4f1e6' stroke='{INK}' stroke-width='5' opacity='{0.75 + 0.25 * math.sin(t * 3 + i):.2f}'/></g>")
    s.append(grupo_setas(240, 666, 0.6))
    s.append(f"<path d='M1700 900 Q1700 850 1770 845 Q1850 842 1860 890 Q1860 930 1780 935 Q1710 935 1700 900 Z' fill='#3a8fd6' stroke='{INK}' stroke-width='6'/>")
    sale = seg(t, 0, 1.6)
    sx = lerp(560, 430, seg(t, m[1] - 0.5, m[1] + 1.0)); sy = lerp(900, 560, sale) + 10 * math.sin(t * 2)
    if t < 2.5:
        s.append(escombros(t, 560, 660, 0.0))
    s.append(f"<ellipse cx='{sx:.0f}' cy='668' rx='150' ry='22' fill='#3a2414' stroke='{INK}' stroke-width='6' opacity='{min(1, sale * 2):.2f}'/>")
    s.append(taladrin(sx, sy, 0.95, t, ang=lerp(-80, 0, sale) + 5 * math.sin(t * 1.6), perfora=0.4, guino=(m[3] + 0.4 < t < m[3] + 0.8)))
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
    {"titulo": "Los récords escondidos de la Tierra", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que la cascada más grande del mundo no está en ningún río… sino escondida bajo el mar?",
                "Hoy viajamos con Taladrín, nuestro topo mecánico, a cinco récords escondidos.",
                "Y la última parada es una cueva con su propia selva… ¡y hasta nubes!",
                "¡Suscríbete, y a perforar!"], "extra": -0.5},
    {"titulo": "1. La cascada más grande está bajo el mar", "escena": esc_cascada, "tarjeta": "CAPÍTULO 1 · UNA CASCADA BAJO EL MAR",
     "frases": ["Primera parada: el mar helado entre Groenlandia e Islandia. ¡Taladrín se sumerge!",
                "Aquí abajo, el agua helada que baja del norte se encuentra con un agua más templada.",
                "Y como el agua fría pesa más, se hunde… y cae por un enorme escalón del fondo del mar.",
                "¡Es una cascada submarina de unos tres kilómetros y medio! Más de tres veces la cascada más alta de tierra firme.",
                "Y cada segundo caen por ella más de tres millones y medio de metros cúbicos de agua."],
     "grandes": {3: "3.500 m"}},
    {"titulo": "2. El agua más antigua del planeta", "escena": esc_agua, "tarjeta": "CAPÍTULO 2 · EL AGUA MÁS ANTIGUA",
     "frases": ["Ahora volamos a Canadá, y bajamos por una mina hasta casi dos kilómetros y medio de profundidad.",
                "Allí, de una grieta en la roca, sale un agua muy especial.",
                "Lleva encerrada ahí desde mucho antes que los dinosaurios… ¡y que las plantas!",
                "Los científicos calculan que tiene más de mil quinientos millones de años: es el agua más antigua que se conoce.",
                "Una geóloga, Barbara Sherwood Lollar, hasta se atrevió a probarla. ¿Su opinión? ¡Terriblemente salada y amarga!"],
     "grandes": {3: "+1.500 MILLONES"}, "extra": 0.8},
    {"titulo": "3. El hongo más grande del mundo", "escena": esc_hongo, "tarjeta": "CAPÍTULO 3 · EL GIGANTE DEL BOSQUE",
     "frases": ["Tercera parada: un bosque de Oregón, en Estados Unidos. Al pie de los árboles han salido unas setas color miel.",
                "Parecen setas normales… pero son solo la puntita de algo gigantesco.",
                "Bajo tierra, unos cordones del hongo se extienden por todas partes, de raíz en raíz.",
                "¡Y todo es un mismo ser vivo! Ocupa casi diez kilómetros cuadrados: es el hongo más grande del mundo.",
                "Y podría tener más de dos mil cuatrocientos años… ¡o hasta ocho mil seiscientos!",
                "Pero la siguiente parada es todavía más extrema: una cueva donde hace un calor asfixiante."],
     "grandes": {3: "10 km²"}},
    {"titulo": "4. La cueva de los cristales gigantes", "escena": esc_cristales, "tarjeta": "CAPÍTULO 4 · CRISTALES GIGANTES",
     "frases": ["Cuarta parada: el desierto de Chihuahua, en México. Entramos en una mina, a trescientos metros bajo tierra.",
                "En el año dos mil, dos mineros abrieron un túnel… y encontraron una cueva llena de cristales gigantes.",
                "Son de yeso, blancos y brillantes. Los más grandes miden unos once metros y pesan hasta cincuenta y cinco toneladas.",
                "Crecieron poquito a poco, bajo el agua caliente, durante cientos de miles de años.",
                "Pero ahí dentro hace unos cincuenta y ocho grados, y sin un traje especial que te refresque, solo se aguanta unos minutos."],
     "grandes": {2: "11 m", 4: "58 °C"}},
    {"titulo": "5. Una cueva con selva y nubes", "escena": esc_cueva, "tarjeta": "CAPÍTULO 5 · LA CUEVA MÁS GRANDE",
     "frases": ["Última parada: las montañas de Vietnam. Un hombre de la zona, Ho Khanh, encontró aquí la entrada de una cueva.",
                "Es Son Doong, la cueva más grande del mundo. ¡Su techo llega a unos doscientos metros de altura!",
                "Dentro cabría una manzana entera de edificios de cuarenta pisos… ¡y por algunos tramos podría pasar volando un avión gigante!",
                "Donde el techo se hundió entra la luz del sol, y ahí abajo crece una selva de verdad.",
                "Y hay tanta humedad que, cerca del techo, se forman nubes. ¡Una cueva con su propia selva y sus propias nubes!"],
     "grandes": {1: "200 m", 4: "¡NUBES!"}, "extra": 1.0},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por los récords escondidos de la Tierra.",
                "Si te ha sorprendido, haz como Taladrín: suscríbete al canal y activa la campanita.",
                "Cada día, una historia nueva llena de curiosidades… ¡y no queremos que te pierdas ninguna!",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
