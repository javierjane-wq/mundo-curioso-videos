"""Episodio: "Viaje al antiguo Egipto" con Escarabín, un escarabajo volador turquesa (como los amuletos egipcios).

Datos (verificados el 12-12-2026):
- La Gran Pirámide de Guiza (tumba del faraón Keops) medía unos 146 m y fue la construcción más alta del
  mundo durante más de 3.500 años (Guinness World Records «Tallest pyramid»/«Largest pyramid»; Britannica
  «Pyramids of Giza»: 146,6 m de altura original).
- Diario de Merer: papiros hallados en 2013 por el equipo de Pierre Tallet en Wadi al-Jarf, junto al mar Rojo;
  tienen unos 4.500 años (c. 2570 a. C.) y son los papiros escritos más antiguos que se conocen. El inspector
  Merer, con un equipo de unos 40 hombres, anotaba el transporte en barco de bloques de caliza blanca desde las
  canteras de Tura hasta Guiza para la Gran Pirámide (Guinness World Records «Oldest papyrus»; Wikipedia
  «Diary of Merer»; National Geographic «Red Sea Scrolls»).
- Arena mojada: con la cantidad justa de agua (un 2-5 % del volumen) la fuerza necesaria para arrastrar un
  trineo sobre la arena se reduce a la mitad; en la tumba de Djehutihotep (c. 1900 a. C.) una pintura muestra a
  un hombre echando agua delante del trineo de una gran estatua (Fall et al., Physical Review Letters 2014,
  Universidad de Ámsterdam; Live Science 2014).
- Los constructores de las pirámides no eran esclavos: se hallaron el cementerio de los trabajadores junto a las
  pirámides (Zahi Hawass), la panadería más antigua de Egipto y huesos de vaca, oveja y cabra suficientes para
  alimentar a varios miles de personas (Mark Lehner, Harvard Magazine «Who Built the Pyramids?» 2003; AP/phys.org 2010).
- Momificar duraba setenta días; el cerebro se sacaba metiendo unos instrumentos con gancho por la nariz, y el
  corazón se dejaba dentro porque lo creían el centro del ser y de la inteligencia (Smithsonian «Ancient Egypt:
  Mummies»; National Geographic).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-12-historia"
TITULO = "Viaje al antiguo Egipto"
VOZ = "em_santa"
VELOCIDAD = 1.0
MUSICA = 31

W, H = 1920, 1080
rng = np.random.default_rng(1212)
MOTAS = [(rng.uniform(0, W), rng.uniform(250, 1000), rng.uniform(2, 5), rng.uniform(60, 160)) for _ in range(50)]
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 500), rng.uniform(1.5, 3.5), rng.uniform(0, 6)) for _ in range(60)]
GLIFOS = [int(rng.integers(0, 7)) for _ in range(80)]
PANES = [(rng.uniform(-170, 170), rng.uniform(0, 1), int(rng.integers(0, 2))) for _ in range(22)]


# ================= piezas comunes =================
def cielo(top, bot, nombre="cielo"):
    return (f"<defs><linearGradient id='{nombre}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{nombre})'/>")


def sol(cx, cy, r, t, col="#ffe066", halo="#fff3b0"):
    rayos = "".join(f"<path d='M0 {-r - 25} L12 {-r - 70} L-12 {-r - 70} Z' fill='{halo}' opacity='0.6' transform='rotate({a + t * 8:.1f})'/>" for a in range(0, 360, 30))
    return (f"<g transform='translate({cx:.0f},{cy:.0f})'>{rayos}<circle r='{r * 1.8:.0f}' fill='{halo}' opacity='0.35'/>"
            f"<circle r='{r}' fill='{col}' stroke='{INK}' stroke-width='{LW}'/></g>")


def dunas(t, base=640, c1="#f0c27a", c2="#e2a656", suelo="#f6d494"):
    return (f"<path d='M0 {base - 40} Q260 {base - 120} 560 {base - 50} T1180 {base - 70} T1920 {base - 60} L1920 {base + 60} L0 {base + 60} Z' fill='{c1}' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M0 {base} Q400 {base - 60} 820 {base} T1920 {base - 10} L1920 1080 L0 1080 Z' fill='{suelo}' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<path d='M{x} {base + 120 + (i % 3) * 90} q40 -16 80 0' fill='none' stroke='{c2}' stroke-width='6' stroke-linecap='round'/>" for i, x in enumerate(range(80, 1900, 260))))


def motas(t, col="#fff1c9", op=0.55):
    s = []
    for x, y, r, v in MOTAS:
        xx = (x + t * v) % (W + 40) - 20
        s.append(f"<circle cx='{xx:.0f}' cy='{y + 10 * math.sin(t + x):.0f}' r='{r:.1f}' fill='{col}' opacity='{op:.2f}'/>")
    return "".join(s)


def palmera(x, base, s, t, fase=0.0):
    sw = 4 * math.sin(t * 1.3 + fase)
    hojas = "".join(f"<path d='M0 0 Q{math.cos(math.radians(a)) * 70:.0f} {math.sin(math.radians(a)) * 70 - 30:.0f} {math.cos(math.radians(a)) * 130:.0f} {math.sin(math.radians(a)) * 130 + 10:.0f}' "
                    f"fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
                    f"<path d='M0 0 Q{math.cos(math.radians(a)) * 70:.0f} {math.sin(math.radians(a)) * 70 - 30:.0f} {math.cos(math.radians(a)) * 130:.0f} {math.sin(math.radians(a)) * 130 + 10:.0f}' "
                    f"fill='none' stroke='#3fae4a' stroke-width='12' stroke-linecap='round'/>" for a in (-160, -125, -90, -55, -20, 200))
    return (f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"
            f"<path d='M-12 0 Q-6 -120 {10 + sw:.0f} -260 L{30 + sw:.0f} -260 Q16 -120 12 0 Z' fill='#9a6232' stroke='{INK}' stroke-width='7'/>"
            + "".join(f"<path d='M{-8 + i * 1.5:.0f} {-30 - i * 38} l{20 + sw * 0.1:.0f} -8' stroke='#6e4220' stroke-width='5'/>" for i in range(6))
            + f"<g transform='translate({20 + sw:.0f},-262) rotate({sw * 0.8:.1f})'>{hojas}"
            f"<circle cx='-8' cy='14' r='10' fill='#7a3d18' stroke='{INK}' stroke-width='4'/><circle cx='10' cy='16' r='10' fill='#7a3d18' stroke='{INK}' stroke-width='4'/></g></g>")


def piramide(cx, base, mitad, alto, luz="#f0cf8c", sombra="#c99b56", filas=13, op=1.0):
    fx = cx + mitad * 0.22
    ax, ay = cx, base - alto
    s = [f"<g opacity='{op:.2f}'>",
         f"<path d='M{cx - mitad:.0f} {base} L{ax:.0f} {ay:.0f} L{fx:.0f} {base} Z' fill='{luz}'/>",
         f"<path d='M{fx:.0f} {base} L{ax:.0f} {ay:.0f} L{cx + mitad:.0f} {base} Z' fill='{sombra}'/>"]
    for i in range(1, filas):
        k = i / filas
        y = base - alto * k
        xl = lerp(cx - mitad, ax, k); xf = lerp(fx, ax, k); xr = lerp(cx + mitad, ax, k)
        s.append(f"<path d='M{xl:.0f} {y:.0f} L{xf:.0f} {y:.0f} L{xr:.0f} {y:.0f}' fill='none' stroke='{mix(sombra, INK, 0.35)}' stroke-width='3' opacity='0.55'/>")
    s.append(f"<path d='M{cx - mitad:.0f} {base} L{ax:.0f} {ay:.0f} L{cx + mitad:.0f} {base} Z' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M{ax:.0f} {ay:.0f} L{fx:.0f} {base}' stroke='{INK}' stroke-width='5'/></g>")
    return "".join(s)


def escarabin(x, y, s, t, ang=0.0, guino=False):
    """Escarabín: escarabajo pelotero turquesa con borde dorado, ojos grandes, alas transparentes que zumban."""
    al = math.sin(t * 34)
    parp = 0.12 if (t % 3.3) < 0.12 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>",
         f"<ellipse cx='0' cy='150' rx='70' ry='12' fill='#000' opacity='0.0'/>"]
    for sx in (-1, 1):   # alas
        a = sx * (38 + 20 * al)
        g.append(f"<g transform='translate({sx * 26},-30) rotate({a:.1f})'><ellipse cx='0' cy='-72' rx='34' ry='80' fill='#eafcff' fill-opacity='0.7' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M0 -12 Q8 -72 0 -142' fill='none' stroke='#9fd6e6' stroke-width='4'/></g>")
    for sx in (-1, 1):   # patas
        for i, ly in enumerate((-6, 24, 54)):
            sw = 7 * math.sin(t * 5 + i + sx)
            p = f"M{sx * 48} {ly} L{sx * (86 + i * 4)} {ly + 22 + sw:.0f} L{sx * (80 + i * 7)} {ly + 60 + sw:.0f}"
            g.append(f"<path d='{p}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>"
                     f"<path d='{p}' fill='none' stroke='#0b5f59' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='30' rx='58' ry='64' fill='#0f8077' stroke='{INK}' stroke-width='{LW}'/>")
    for sx in (-1, 1):   # élitros entreabiertos
        a = sx * (12 + 3 * al)
        g.append(f"<g transform='rotate({a:.1f} {sx * 4} -16)'>"
                 f"<path d='M0 -16 Q{sx * 68} -20 {sx * 62} 42 Q{sx * 50} 94 0 98 Z' fill='#22c3b4' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
                 f"<path d='M{sx * 16} 0 Q{sx * 46} 2 {sx * 46} 44' fill='none' stroke='#8ff0e2' stroke-width='7' stroke-linecap='round'/>"
                 f"<path d='M0 -12 L0 94' stroke='#ffd23f' stroke-width='5'/></g>")
    for k in range(-2, 3):   # dientecillos de la cabeza
        g.append(f"<circle cx='{k * 14}' cy='-106' r='8' fill='#1aa99c' stroke='{INK}' stroke-width='5'/>")
    for sx in (-1, 1):   # antenas
        g.append(f"<path d='M{sx * 18} -102 Q{sx * 30} -128 {sx * 46} -138' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
                 f"<ellipse cx='{sx * 50}' cy='-142' rx='12' ry='8' fill='#ffd23f' stroke='{INK}' stroke-width='4' transform='rotate({sx * 30} {sx * 50} -142)'/>")
    g.append(f"<path d='M-34 -70 Q-40 -102 -22 -106 L22 -106 Q40 -102 34 -70 Z' fill='#1aa99c' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>")
    g.append(f"<path d='M-58 -12 Q-66 -64 -30 -74 L30 -74 Q66 -64 58 -12 Q0 6 -58 -12 Z' fill='#2fd3c3' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-54 -18 Q0 -2 54 -18' fill='none' stroke='#ffd23f' stroke-width='8' stroke-linecap='round'/>")
    for sx in (-1, 1):   # ojos
        g.append(f"<circle cx='{sx * 24}' cy='-46' r='19' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<g transform='translate({sx * 24 + 3},-44) scale(1,{parp})'><circle r='10' fill='{INK}'/><circle cx='-3' cy='-4' r='3.5' fill='#fff'/></g>"
                 f"<circle cx='{sx * 44}' cy='-26' r='7' fill='#ff8fa3' opacity='0.55'/>")
    g.append(f"<path d='M-12 -24 Q0 -15 12 -24' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def obrero(x, y, s, t, fase=0.0, dire=1, anda=0.0, inclina=0.0, brazos="cuelga", piel="#a8642e",
           ropa="#f7f1e1", gorro=False, op=1.0):
    """Trabajador egipcio de perfil (mira a +x si dire=1), con faldellín blanco. y = pies."""
    a = math.radians(26 * anda * math.sin(t * 7 + fase))
    def pierna(ang):
        fx, fy = 70 * math.sin(ang), -80 + 80 * math.cos(ang)
        p = f"M0 -82 L{fx:.0f} {fy:.0f} l{12:.0f} 0"
        return (f"<path d='{p}' fill='none' stroke='{INK}' stroke-width='19' stroke-linecap='round' stroke-linejoin='round'/>"
                f"<path d='{p}' fill='none' stroke='{piel}' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>")
    def brazo(px, py):
        p = f"M2 -158 L{px:.0f} {py:.0f}"
        return (f"<path d='{p}' fill='none' stroke='{INK}' stroke-width='17' stroke-linecap='round'/>"
                f"<path d='{p}' fill='none' stroke='{piel}' stroke-width='8' stroke-linecap='round'/>")
    sw = 18 * math.sin(t * 7 + fase) * anda
    if brazos == "tira":
        b1, b2 = (46, -128), (38, -138)
    elif brazos == "arriba":
        b1, b2 = (26 + 6 * math.sin(t * 9 + fase), -236), (-16, -230 + 6 * math.sin(t * 9 + fase))
    elif brazos == "lleva":
        b1, b2 = (40, -150), (34, -146)
    elif brazos == "echa":
        b1, b2 = (44, -168), (30, -150)
    else:
        b1, b2 = (10 + sw, -100), (-6 - sw, -100)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({inclina * dire:.1f}) scale({s * dire:.3f},{s:.3f})' opacity='{op:.2f}'>",
         brazo(*b2), pierna(-a), pierna(a),
         f"<path d='M-24 -114 L24 -114 L32 -66 L-30 -66 Z' fill='{ropa}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>",
         f"<rect x='-20' y='-170' width='40' height='62' rx='16' fill='{piel}' stroke='{INK}' stroke-width='7'/>",
         f"<circle cx='4' cy='-194' r='25' fill='{piel}' stroke='{INK}' stroke-width='7'/>",
         f"<path d='M26 -192 l8 6 l-8 3' fill='{piel}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"]
    if gorro:
        g.append(f"<path d='M-34 -206 Q4 -216 42 -206 L30 -214 Q28 -240 4 -240 Q-20 -240 -22 -214 Z' fill='#d9b77a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-21 -186 Q-28 -216 0 -220 Q24 -222 28 -204 Q10 -206 4 -196 Q-2 -184 -6 -172 Q-18 -172 -21 -186 Z' fill='#1f1712' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<circle cx='16' cy='-196' r='4.5' fill='{INK}'/><path d='M14 -180 Q20 -176 26 -180' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append(brazo(*b1))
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


def glifo(tipo, x, y, s=1.0, col="#5a3418"):
    """Signos parecidos a jeroglíficos (dibujos sencillos, no texto)."""
    d = {0: f"<circle cx='0' cy='0' r='10' fill='none' stroke='{col}' stroke-width='4'/><circle r='3' fill='{col}'/>",
         1: f"<path d='M-14 6 q7 -12 14 0 q7 12 14 0' fill='none' stroke='{col}' stroke-width='4'/>",
         2: f"<path d='M-8 12 Q-10 -6 2 -10 Q12 -12 10 -2 L14 2 L6 2 Q8 10 -8 12 Z' fill='{col}'/>",
         3: f"<path d='M0 -14 L0 14' stroke='{col}' stroke-width='5' stroke-linecap='round'/>",
         4: f"<path d='M-14 0 Q0 -12 14 0 Q0 12 -14 0 Z' fill='none' stroke='{col}' stroke-width='4'/><circle r='4' fill='{col}'/>",
         5: f"<path d='M-12 10 L0 -12 L12 10 Z' fill='none' stroke='{col}' stroke-width='4' stroke-linejoin='round'/>",
         6: f"<path d='M-14 8 Q0 18 14 8 L10 -4 L-10 -4 Z' fill='{col}'/><path d='M0 -4 L0 -16' stroke='{col}' stroke-width='3'/>"}[tipo]
    return f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>{d}</g>"


def papiro(cx, cy, ancho, alto, k, t, n_glifos=None):
    """Rollo de papiro que se desenrolla (k de 0 a 1)."""
    w = max(30, ancho * k)
    s = [f"<rect x='{cx - w / 2:.0f}' y='{cy - alto / 2:.0f}' width='{w:.0f}' height='{alto}' fill='#f2dfa6' stroke='{INK}' stroke-width='{LW}'/>"]
    for i in range(6):
        yy = cy - alto / 2 + 18 + i * (alto - 36) / 5
        s.append(f"<line x1='{cx - w / 2 + 10:.0f}' y1='{yy:.0f}' x2='{cx + w / 2 - 10:.0f}' y2='{yy:.0f}' stroke='#e2c47e' stroke-width='3'/>")
    cols = int((w - 60) / 46)
    filas = 3
    total = cols * filas if n_glifos is None else min(cols * filas, n_glifos)
    for j in range(total):
        c, f = j % cols, j // cols
        gx = cx - w / 2 + 50 + c * 46
        gy = cy - alto / 2 + alto * (f + 1) / (filas + 1)
        s.append(glifo(GLIFOS[j % len(GLIFOS)], gx, gy, 1.0))
    for sx in (-1, 1):
        x = cx + sx * w / 2
        s.append(f"<rect x='{x - 18:.0f}' y='{cy - alto / 2 - 18:.0f}' width='36' height='{alto + 36}' rx='18' fill='#e8c983' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<line x1='{x - 6:.0f}' y1='{cy - alto / 2 - 6:.0f}' x2='{x - 6:.0f}' y2='{cy + alto / 2 + 6:.0f}' stroke='#f6e3ad' stroke-width='5'/>")
    return "".join(s)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


# ================= capítulo 0: gancho =================
def sarcofago(cx, cy, s, ang=0.0):
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.2f}) scale({s:.3f})'>",
         f"<ellipse cx='0' cy='262' rx='130' ry='16' fill='#000' opacity='0.2'/>",
         f"<path d='M-72 -150 Q-112 -130 -106 -40 Q-100 70 -82 160 Q-72 230 -52 256 L52 256 Q72 230 82 160 Q100 70 106 -40 Q112 -130 72 -150 Z' fill='#f2b632' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"]
    for i, y in enumerate((40, 90, 140, 190)):
        g.append(f"<path d='M{-98 + i * 4} {y} Q0 {y + 14} {98 - i * 4} {y}' fill='none' stroke='{['#2b5fd9', '#d8402b'][i % 2]}' stroke-width='12'/>")
    g.append(f"<rect x='-20' y='30' width='40' height='220' fill='#fbe7a1' stroke='{INK}' stroke-width='5'/>")
    for i in range(5):
        g.append(glifo(GLIFOS[i + 3], 0, 56 + i * 42, 0.85, "#2b5fd9"))
    # tocado a rayas
    g.append(f"<path d='M-98 -140 Q-104 -246 0 -258 Q104 -246 98 -140 L108 -20 L70 -36 L68 -140 Q0 -122 -68 -140 L-70 -36 L-108 -20 Z' fill='#2b5fd9' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i in range(6):
        y = -200 + i * 32
        g.append(f"<path d='M-104 {y + 30} L-70 {y + 26}' stroke='#ffd23f' stroke-width='9'/><path d='M104 {y + 30} L70 {y + 26}' stroke='#ffd23f' stroke-width='9'/>")
    g.append(f"<path d='M-70 -222 Q0 -250 70 -222' fill='none' stroke='#ffd23f' stroke-width='9'/>")
    # collar
    for i, c in enumerate(("#d8402b", "#2b5fd9", "#3fae4a", "#ffd23f")):
        r = 100 - i * 0
        g.append(f"<path d='M{-96 + i * 6} {-60 + i * 22} Q0 {-10 + i * 28} {96 - i * 6} {-60 + i * 22}' fill='none' stroke='{c}' stroke-width='16'/>")
    # cara
    g.append(f"<ellipse cx='0' cy='-158' rx='54' ry='64' fill='#f7c544' stroke='{INK}' stroke-width='{LW}'/>")
    for sx in (-1, 1):
        g.append(f"<path d='M{sx * 10} -172 Q{sx * 26} -184 {sx * 42} -172 Q{sx * 26} -164 {sx * 10} -172 Z' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{sx * 26}' cy='-173' r='6' fill='{INK}'/>"
                 f"<path d='M{sx * 42} -172 l{sx * 18} 4' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
                 f"<path d='M{sx * 8} -192 Q{sx * 26} -202 {sx * 46} -192' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M0 -168 L-6 -140 L6 -140' fill='none' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
             f"<path d='M-14 -124 Q0 -118 14 -124' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
             f"<rect x='-11' y='-98' width='22' height='34' rx='6' fill='#2b5fd9' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def esc_intro(t, dur, m):
    s = [cielo("#ff9f6e", "#ffe7a8")]
    s.append(sol(1560, 300, 95, t))
    s.append(piramide(1250, 690, 230, 230, "#f3c98a", "#cf9a58", 9))
    s.append(piramide(1560, 700, 170, 170, "#f3c98a", "#cf9a58", 7))
    s.append(piramide(1780, 705, 110, 110, "#f3c98a", "#cf9a58", 5))
    s.append(dunas(t, 690))
    s.append(palmera(220, 760, 0.9, t))
    s.append(palmera(1840, 790, 0.8, t, 1.3))
    # resplandor misterioso y sarcófago que tiembla
    tiembla = 1 - seg(t, m[1] + 0.5, m[2])
    brillo = 0.45 + 0.25 * math.sin(t * 5)
    s.append(f"<circle cx='760' cy='560' r='{300 + 30 * math.sin(t * 3):.0f}' fill='#fff2a6' opacity='{brillo * (0.5 + 0.5 * tiembla):.2f}'/>")
    sale = seg(t, m[2] - 0.6, m[2] + 1.6)
    vuela = seg(t, m[3] + 1.0, dur)
    ex = lerp(760, 1060, sale) + lerp(0, 1100, vuela) + 30 * math.sin(t * 2) * sale
    ey = lerp(560, 420, sale) - lerp(0, 120, vuela) + 18 * math.sin(t * 3.1)
    if sale < 0.35:
        s.append(escarabin(ex, ey, lerp(0.4, 0.85, sale), t))
    ang = (2.2 * math.sin(t * 40) + 1.2 * math.sin(t * 23)) * tiembla
    s.append(sarcofago(760, 600 - 6 * abs(math.sin(t * 20)) * tiembla, 1.0, ang))
    if sale >= 0.35:
        s.append(escarabin(ex, ey, lerp(0.4, 0.85, sale), t, ang=8 * math.sin(t * 2) + 15 * vuela,
                           guino=(m[3] + 0.3 < t < m[3] + 0.6)))
    s.append(destellos(800, 470, seg(t, m[2] - 0.3, m[2] + 1.4), 12, 260))
    s.append(motas(t, "#fff4d0", 0.6))
    return "".join(s)


# ================= capítulo 1: la Gran Pirámide =================
def edificio(tipo, x, base, k):
    """Construcciones posteriores, todas más bajas que la pirámide (k = cuánto han crecido)."""
    if k <= 0:
        return ""
    sc = ease(k)
    g = [f"<g transform='translate({x},{base}) scale(1,{sc:.3f})'>"]
    if tipo == 0:   # templo griego
        g.append(f"<path d='M-110 -170 L0 -230 L110 -170 Z' fill='#f4f1e8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<rect x='-110' y='-170' width='220' height='20' fill='#e6e0d0' stroke='{INK}' stroke-width='7'/>"
                 + "".join(f"<rect x='{-98 + i * 44}' y='-150' width='20' height='130' fill='#f4f1e8' stroke='{INK}' stroke-width='6'/>" for i in range(5))
                 + f"<rect x='-120' y='-20' width='240' height='20' fill='#e6e0d0' stroke='{INK}' stroke-width='7'/>")
    elif tipo == 1:   # faro / torre
        g.append(f"<path d='M-50 0 L-36 -300 L36 -300 L50 0 Z' fill='#e9e2cf' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<rect x='-46' y='-330' width='92' height='30' fill='#d5ccb4' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M-26 -330 L-26 -370 L26 -370 L26 -330' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M-30 -370 L0 -400 L30 -370 Z' fill='#c96a3b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    elif tipo == 2:   # castillo
        g.append(f"<rect x='-90' y='-200' width='180' height='200' fill='#b9b1a3' stroke='{INK}' stroke-width='7'/>"
                 + "".join(f"<rect x='{-90 + i * 40}' y='-226' width='22' height='26' fill='#b9b1a3' stroke='{INK}' stroke-width='6'/>" for i in range(5))
                 + f"<path d='M-26 0 L-26 -60 Q0 -86 26 -60 L26 0 Z' fill='#5a3a22' stroke='{INK}' stroke-width='6'/>")
    else:   # catedral
        g.append(f"<rect x='-80' y='-230' width='160' height='230' fill='#d9cdb5' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M-60 -230 L0 -440 L60 -230 Z' fill='#9a8f7d' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<circle cx='0' cy='-160' r='30' fill='#7ec8ff' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M-24 0 L-24 -60 Q0 -90 24 -60 L24 0 Z' fill='#5a3a22' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    return "".join(g)


def esc_piramide(t, dur, m):
    # el tiempo pasa (frase 2): días y noches rápidos
    tiempo = seg(t, m[2] - 0.2, m[2] + 4.5)
    ciclo = math.sin(tiempo * math.pi * 6) * (1 - abs(2 * tiempo - 1) ** 6) if 0 < tiempo < 1 else 0
    noche = clamp(-ciclo)
    s = [cielo(mix("#6cc8ff", "#0d1b3e", noche), mix("#e9f8ff", "#3a3f78", noche))]
    if noche > 0.05:
        for x, y, r, f in ESTRELLAS:
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{noche * (0.6 + 0.4 * math.sin(t * 3 + f)):.2f}'/>")
    sang = tiempo * 6 * 180
    sx = 960 - 900 * math.cos(math.radians(sang)) if tiempo > 0 else 1650
    sy = 520 - 380 * abs(math.sin(math.radians(sang))) if tiempo > 0 else 200
    s.append(sol(sx, sy, 75, t))
    s.append(piramide(1560, 860, 200, 220, "#f0cf8c", "#c99b56", 8))
    s.append(piramide(1820, 865, 120, 130, "#f0cf8c", "#c99b56", 5))
    s.append(f"<path d='M0 860 L1920 860 L1920 1080 L0 1080 Z' fill='#f6d494' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 900 Q300 880 620 910 Q800 925 700 1080 L0 1080 Z' fill='#3d8fd6' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(6):
        wx = (i * 130 + t * 30) % 700
        s.append(f"<path d='M{wx:.0f} {950 + (i % 3) * 35} q25 -10 50 0' fill='none' stroke='#bfe6ff' stroke-width='6' stroke-linecap='round'/>")
    s.append(palmera(90, 880, 0.75, t))
    s.append(palmera(640, 890, 0.65, t, 2))
    # la Gran Pirámide
    cx, base, alto = 1110, 860, 440
    s.append(piramide(cx, base, 420, alto, "#f3d290", "#c89a55", 16))
    # 146 m: rascacielos de unos 40 pisos que crece a su lado (frase 1)
    rk = seg(t, m[1] + 0.2, m[1] + 2.6) * (1 - seg(t, m[2] - 0.6, m[2]))
    if rk > 0:
        hh = alto * rk
        s.append(f"<rect x='1610' y='{base - hh:.0f}' width='130' height='{hh:.0f}' fill='#8fb4d9' stroke='{INK}' stroke-width='7'/>")
        for i in range(int(40 * rk)):
            yy = base - (i + 1) * alto / 40
            s.append(f"<line x1='1618' y1='{yy:.0f}' x2='1732' y2='{yy:.0f}' stroke='#cfe6ff' stroke-width='3'/>")
    # línea de altura de la pirámide
    lk = seg(t, m[1] + 0.2, m[1] + 1.2)
    if lk > 0:
        s.append(f"<line x1='{cx}' y1='{base - alto}' x2='{lerp(cx, 1900, lk):.0f}' y2='{base - alto}' stroke='#e8382f' stroke-width='6' stroke-dasharray='22 14'/>"
                 f"<line x1='{lerp(cx, 20, lk):.0f}' y1='{base - alto}' x2='{cx}' y2='{base - alto}' stroke='#e8382f' stroke-width='6' stroke-dasharray='22 14' opacity='{seg(t, m[2], m[2] + 1):.2f}'/>")
    # construcciones posteriores, todas más bajas
    for i, (tp, x) in enumerate(((0, 260), (1, 470), (2, 1640), (3, 1800))):
        s.append(edificio(tp, x, 860 if x < 700 else 880, seg(t, m[2] + 0.6 + i * 0.8, m[2] + 1.4 + i * 0.8)))
    s.append(destellos(cx, base - alto, seg(t, m[3] + 0.2, m[3] + 1.8), 12, 200))
    s.append(destellos(cx, base - alto, seg(t, m[2] + 4.0, m[2] + 5.4), 12, 160))
    # Escarabín
    llega = seg(t, 0, 2.2)
    sale = seg(t, m[-1] + 0.8, dur)
    ex = lerp(-150, 330, llega) + lerp(0, -500, sale)
    ey = 420 + 20 * math.sin(t * 2.4) - lerp(0, 60, sale)
    s.append(escarabin(ex, ey, 0.72, t, ang=10 * math.sin(t * 1.7) - 20 * sale))
    s.append(motas(t, "#fff4d0", 0.35))
    return "".join(s)


# ================= capítulo 2: el diario de Merer =================
def barco(x, y, s, t):
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({1.5 * math.sin(t * 1.3):.2f}) scale({s:.3f})'>"]
    # remos
    for i in range(7):
        a = 18 * math.sin(t * 2.6 + i * 0.3)
        g.append(f"<g transform='translate({-200 + i * 62},-6) rotate({a:.1f})'><line x1='0' y1='0' x2='-40' y2='110' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>"
                 f"<line x1='0' y1='0' x2='-40' y2='110' stroke='#c58a4a' stroke-width='5' stroke-linecap='round'/><ellipse cx='-42' cy='112' rx='10' ry='20' fill='#c58a4a' stroke='{INK}' stroke-width='5' transform='rotate(20 -42 112)'/></g>")
    # mástil y vela
    hin = 14 * math.sin(t * 1.1)
    g.append(f"<line x1='40' y1='-10' x2='40' y2='-380' stroke='{INK}' stroke-width='16' stroke-linecap='round'/><line x1='40' y1='-10' x2='40' y2='-380' stroke='#8a5326' stroke-width='8'/>")
    g.append(f"<path d='M-90 -350 Q{40 + hin:.0f} -380 170 -350 Q{190 + hin:.0f} -240 160 -120 Q40 -100 -80 -120 Q{-110 + hin:.0f} -240 -90 -350 Z' fill='#f6ead0' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i in range(3):
        g.append(f"<path d='M-86 {-300 + i * 60} Q40 {-290 + i * 60} 168 {-300 + i * 60}' fill='none' stroke='#e2c991' stroke-width='6'/>")
    g.append(f"<line x1='-100' y1='-352' x2='180' y2='-352' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    # bloques de caliza blanca
    for i, (bx, bw, bh) in enumerate(((-210, 120, 70), (-80, 110, 80), (90, 120, 70))):
        g.append(f"<rect x='{bx}' y='{-10 - bh}' width='{bw}' height='{bh}' fill='#f6f3ea' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M{bx + 10} {-20 - bh * 0.4:.0f} l{bw * 0.4:.0f} -6' stroke='#d8d2c2' stroke-width='5'/>")
    # casco con proa y popa curvas
    g.append(f"<path d='M-330 -70 Q-300 -20 -250 -10 L250 -10 Q300 -20 330 -70 Q320 10 240 40 L-240 40 Q-320 10 -330 -70 Z' fill='#b06c2e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-280 4 L280 4' stroke='#8a4f1d' stroke-width='6'/><path d='M-250 22 L250 22' stroke='#8a4f1d' stroke-width='5'/>")
    g.append(f"<circle cx='-330' cy='-74' r='12' fill='#ffd23f' stroke='{INK}' stroke-width='5'/><circle cx='330' cy='-74' r='12' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def esc_merer(t, dur, m):
    escena2 = seg(t, m[3] - 0.4, m[3] + 0.4)
    s = []
    if escena2 < 1:
        s.append(cielo("#7fd0ff", "#eaf8ff"))
        s.append(sol(1720, 190, 60, t))
        s.append(piramide(1650, 560, 130, 130, "#f3d290", "#c89a55", 6))
        s.append(f"<path d='M0 520 Q500 500 960 530 T1920 520 L1920 580 L0 580 Z' fill='#7cc06a' stroke='{INK}' stroke-width='6'/>")
        for i, x in enumerate((120, 330, 600, 860, 1180, 1420)):
            s.append(palmera(x, 560, 0.5, t, i))
        s.append(f"<rect x='0' y='570' width='{W}' height='{H - 570}' fill='#2f86cf' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(14):
            wx = (i * 170 + t * 50) % 2100 - 90
            s.append(f"<path d='M{wx:.0f} {640 + (i * 53) % 330} q30 -12 60 0 q30 12 60 0' fill='none' stroke='#9fd6ff' stroke-width='6' stroke-linecap='round'/>")
        bx = lerp(760, 940, seg(t, 0, m[3]))
        by = 760 + 8 * math.sin(t * 1.6)
        s.append(barco(bx, by, 1.0, t))
        # marineros y Merer (en la popa, con su papiro)
        for i, ox in enumerate((-150, -20)):
            s.append(obrero(bx + ox, by - 88, 0.55, t, fase=i, brazos="tira", inclina=8 * math.sin(t * 2.6 + i)))
        mer = seg(t, m[1], m[1] + 0.8)
        s.append(f"<circle cx='{bx + 250:.0f}' cy='{by - 170:.0f}' r='{90 * mer:.0f}' fill='#fff6a8' opacity='{0.5 * mer * (1 - seg(t, m[2] + 1, m[2] + 2)):.2f}'/>")
        s.append(obrero(bx + 250, by - 88, 0.6, t, dire=-1, brazos="lleva", piel="#9a5a2a"))
        s.append(f"<rect x='{bx + 205:.0f}' y='{by - 186:.0f}' width='30' height='16' rx='6' fill='#f2dfa6' stroke='{INK}' stroke-width='4'/>")
        # el diario se desenrolla (frase 2)
        pk = seg(t, m[2] - 0.1, m[2] + 1.6)
        if pk > 0:
            s.append(f"<rect width='{W}' height='{H}' fill='#000' opacity='{0.25 * pk:.2f}'/>")
            n = int(seg(t, m[2] + 1.0, m[3] - 0.5) * 36)
            s.append(f"<g transform='translate(960,560) scale({lerp(0.6, 1, ease(pk)):.3f}) translate(-960,-560)'>{papiro(960, 560, 900, 230, pk, t, n)}</g>")
        if escena2 > 0:
            s.append(f"<rect width='{W}' height='{H}' fill='#f6e0b0' opacity='{escena2:.2f}'/>")
    if escena2 > 0:
        # excavación en Wadi al-Jarf, junto al mar Rojo (2013)
        e = [cielo("#8fd6ff", "#fff1d0", "cielo2")]
        e.append(f"<path d='M0 520 L180 380 L330 470 L520 330 L700 450 L900 360 L1100 480 L1920 480 L1920 560 L0 560 Z' fill='#c9744a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        e.append(f"<rect x='1050' y='470' width='870' height='70' fill='#2e9bd6' stroke='{INK}' stroke-width='6'/>")
        e.append(f"<path d='M0 540 Q500 520 1000 545 T1920 540 L1920 1080 L0 1080 Z' fill='#efc988' stroke='{INK}' stroke-width='{LW}'/>")
        e.append(f"<ellipse cx='900' cy='790' rx='420' ry='95' fill='#c99a5a' stroke='{INK}' stroke-width='{LW}'/>")
        e.append(f"<ellipse cx='900' cy='800' rx='360' ry='68' fill='#a87a42'/>")
        sube = seg(t, m[4] - 0.1, m[4] + 1.6)
        for i, (fx, fy, fr) in enumerate(((760, 790, -12), (900, 805, 6), (1040, 788, 15))):
            yy = fy - 230 * ease(sube) - 12 * math.sin(t * 2 + i) * sube
            e.append(f"<g transform='translate({fx},{yy:.0f}) rotate({fr + 4 * math.sin(t + i) * sube:.1f})'>"
                     f"<circle r='{90 * sube:.0f}' fill='#fff6a8' opacity='{0.45 * sube:.2f}'/>"
                     f"<path d='M-70 -40 L60 -46 L74 -10 L64 38 L-60 44 L-76 6 Z' fill='#f2dfa6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                     + "".join(glifo(GLIFOS[i * 6 + j], -40 + (j % 3) * 40, -14 + (j // 3) * 30, 0.75) for j in range(6)) + "</g>")
        e.append(obrero(520, 830, 0.95, t, dire=1, brazos="echa", gorro=True, piel="#e0a77a", ropa="#c8b07a", inclina=18))
        bx = 600 + 30 * math.sin(t * 6)
        e.append(f"<g transform='translate({bx:.0f},700) rotate({20 * math.sin(t * 6):.1f})'><rect x='-6' y='-50' width='12' height='60' fill='#9a6232' stroke='{INK}' stroke-width='4'/>"
                 f"<rect x='-16' y='8' width='32' height='26' rx='6' fill='#5a3a22' stroke='{INK}' stroke-width='4'/></g>")
        e.append(obrero(1330, 830, 0.95, t, dire=-1, brazos="arriba" if sube > 0.5 else "cuelga", gorro=True, piel="#c98a5a", ropa="#c8b07a", fase=1.0))
        e.append(destellos(900, 580, seg(t, m[4] + 0.8, m[4] + 2.6), 14, 330))
        s.append(f"<g opacity='{escena2:.2f}'>{''.join(e)}</g>")
    # Escarabín
    ex = lerp(380, 300, escena2) + 25 * math.sin(t * 1.3)
    ey = lerp(330, 360, escena2) + 18 * math.sin(t * 2.3)
    s.append(escarabin(ex, ey, 0.62, t, ang=8 * math.sin(t * 1.9)))
    return "".join(s)


# ================= capítulo 3: el truco de la arena mojada =================
def esc_arena(t, dur, m):
    s = [cielo("#79cfff", "#fff3d6")]
    s.append(sol(1700, 180, 70, t))
    s.append(piramide(1450, 600, 260, 250, "#f3d290", "#c89a55", 9, op=0.9))
    s.append(dunas(t, 600))
    agua = seg(t, m[2] + 0.4, m[2] + 2.4)
    mitad = seg(t, m[3] + 0.3, m[3] + 1.8)
    pintura = seg(t, m[4] - 0.1, m[4] + 1.0)
    # avance del trineo: lento con la arena seca, fácil con la mojada
    avance = 40 * seg(t, 0, m[2]) + 360 * seg(t, m[2] + 1.5, dur)
    jit = (1 - agua) * 4 * math.sin(t * 25)
    sx = 520 + avance + jit
    base = 840
    # rastro mojado delante del trineo
    if agua > 0:
        s.append(f"<ellipse cx='{sx + 330:.0f}' cy='{base + 6}' rx='{200 * agua + 40 * mitad:.0f}' ry='26' fill='#c58b4c' opacity='0.85'/>")
        s.append(f"<path d='M{sx - 230:.0f} {base + 6} L{sx + 200:.0f} {base + 6}' stroke='#c58b4c' stroke-width='30' opacity='{0.7 * seg(t, m[2] + 1.5, m[2] + 3):.2f}'/>")
    # montón de arena seca que se acumula delante (antes del agua)
    mont = seg(t, m[1] - 0.2, m[2]) * (1 - agua)
    if mont > 0:
        s.append(f"<path d='M{sx + 150:.0f} {base + 6} Q{sx + 230:.0f} {base - 150 * mont:.0f} {sx + 320:.0f} {base + 6} Z' fill='#e8b766' stroke='{INK}' stroke-width='7'/>")
    # trineo con un bloque gigante
    s.append(f"<g transform='translate({sx:.0f},{base})'>"
             f"<path d='M-230 -10 L170 -10 Q230 -10 240 -60 L220 -60 Q205 -32 170 -32 L-230 -32 Z' fill='#9a6232' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             + "".join(f"<rect x='{-210 + i * 90}' y='-52' width='24' height='26' fill='#7a4a24' stroke='{INK}' stroke-width='5'/>" for i in range(4))
             + f"<rect x='-220' y='-60' width='400' height='26' fill='#b0773c' stroke='{INK}' stroke-width='7'/>"
             f"<rect x='-200' y='-300' width='350' height='240' fill='#f1ece0' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M-180 -220 l120 -10 M-40 -150 l150 8 M-150 -110 l60 -4' stroke='#d8d2c2' stroke-width='6' stroke-linecap='round'/></g>")
    # el hombre que echa agua desde la parte delantera del trineo
    jarra_ang = lerp(0, 75, seg(t, m[2] - 0.2, m[2] + 0.6))
    s.append(obrero(sx + 120, base - 300, 0.62, t, brazos="echa", piel="#9a5a2a"))
    jx, jy = sx + 160, base - 404
    s.append(f"<g transform='translate({jx:.0f},{jy:.0f}) rotate({jarra_ang:.1f})'><path d='M-18 -26 Q-30 0 -16 24 L16 24 Q30 0 18 -26 Z' fill='#c96a3b' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='-12' y='-36' width='24' height='12' fill='#c96a3b' stroke='{INK}' stroke-width='5'/></g>")
    if seg(t, m[2] + 0.3, m[2] + 0.5) > 0:
        for i in range(10):
            k = ((t * 1.6 + i / 10) % 1)
            wx = jx + 40 + k * 120 + 6 * math.sin(i)
            wy = jy - 10 + k * k * 400
            s.append(f"<circle cx='{wx:.0f}' cy='{min(wy, base):.0f}' r='{9 - 4 * k:.0f}' fill='#4fb3ff' stroke='{INK}' stroke-width='3'/>")
    # cuerda y obreros que tiran
    nx = sx + 240
    for i in range(6):
        fuera = mitad if i >= 3 else 0
        ox = nx + 150 + i * 110
        if i >= 3:
            ox += 120 * fuera
        oy = base + 30 * fuera * (i - 2) / 3
        inc = lerp(22, 10, agua) if fuera < 0.5 else 0
        pose = "tira" if fuera < 0.5 else "arriba"
        s.append(obrero(ox, oy, 0.85, t, fase=i * 0.7, anda=lerp(0.25, 0.7, agua) if fuera < 0.5 else 0.0,
                        inclina=inc, brazos=pose, op=1 - 0.65 * fuera))
        if mont > 0.4 and i < 3 and math.sin(t * 4 + i) > 0.3:
            s.append(f"<path d='M{ox - 22:.0f} {base - 205} q-8 14 0 20 q8 -6 0 -20 Z' fill='#7fd0ff' stroke='{INK}' stroke-width='3'/>")
    largo = lerp(6 * 110 + 150, 3 * 110 + 120, mitad)
    s.append(f"<path d='M{nx - 10:.0f} {base - 40} L{nx + largo:.0f} {base - 115}' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
             f"<path d='M{nx - 10:.0f} {base - 40} L{nx + largo:.0f} {base - 115}' stroke='#e2b770' stroke-width='5' stroke-linecap='round'/>")
    s.append(destellos(sx + 700, base - 150, seg(t, m[3] + 0.6, m[3] + 2.2), 12, 260))
    # Escarabín
    s.append(escarabin(300 + 30 * math.sin(t * 1.2), 400 + 20 * math.sin(t * 2.1), 0.62, t, ang=8 * math.sin(t * 1.8)))
    # se convierte en la pintura de la tumba (frase 4)
    if pintura > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#d9a35a' opacity='{0.55 * pintura:.2f}'/>")
        s.append(f"<rect x='40' y='260' width='1840' height='660' fill='none' stroke='#6b3d1c' stroke-width='{int(30 * pintura) + 1}' opacity='{pintura:.2f}'/>"
                 f"<rect x='70' y='290' width='1780' height='600' fill='none' stroke='#2b5fd9' stroke-width='{int(10 * pintura) + 1}' opacity='{pintura:.2f}'/>")
        for i in range(18):
            s.append(glifo(GLIFOS[i + 20], 140 + i * 96, 940, 1.4 * pintura, "#6b3d1c"))
    return "".join(s)


# ================= capítulo 4: el pueblo de los constructores =================
def casa(x, base, w, h):
    return (f"<rect x='{x - w / 2:.0f}' y='{base - h}' width='{w}' height='{h}' fill='#cf9356' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='{x - w / 2 - 6:.0f}' y='{base - h - 12}' width='{w + 12}' height='16' fill='#b27a42' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='{x - 16:.0f}' y='{base - 60}' width='32' height='60' fill='#5a3a22' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='{x + w / 2 - 40:.0f}' y='{base - h + 20}' width='22' height='18' fill='#5a3a22'/>")


def tumba_obrero(x, base, s, brillo):
    return (f"<g transform='translate({x},{base}) scale({s})'>"
            f"<circle cx='0' cy='-60' r='{70 + 20 * brillo:.0f}' fill='#fff6a8' opacity='{0.55 * brillo:.2f}'/>"
            f"<path d='M-60 0 L-60 -50 Q-50 -110 0 -116 Q50 -110 60 -50 L60 0 Z' fill='{mix('#c08850', '#f2c27a', brillo)}' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='-16' y='-46' width='32' height='46' fill='#5a3a22' stroke='{INK}' stroke-width='5'/></g>")


def pan(x, y, s, tipo):
    if tipo == 0:   # pan cónico de molde
        return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'><path d='M-22 0 Q-26 -40 0 -58 Q26 -40 22 0 Z' fill='#d9893a' stroke='{INK}' stroke-width='6'/>"
                f"<path d='M-10 -20 Q0 -36 10 -20' fill='none' stroke='#f2b766' stroke-width='5'/></g>")
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'><ellipse cx='0' cy='-18' rx='34' ry='20' fill='#e09a48' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-14 -26 l8 10 M2 -28 l8 10' stroke='#a8642e' stroke-width='5' stroke-linecap='round'/></g>")


def esc_pueblo(t, dur, m):
    gris = seg(t, m[1] + 0.1, m[1] + 0.8) * (1 - seg(t, m[2] + 0.2, m[2] + 1.2))
    s = [cielo("#7fd0ff", "#fff0cf")]
    s.append(sol(1720, 170, 60, t))
    s.append(piramide(1300, 640, 360, 360, "#f3d290", "#c89a55", 12))
    s.append(f"<path d='M0 520 Q200 470 420 500 L560 640 L0 640 Z' fill='#e9b874' stroke='{INK}' stroke-width='7'/>")
    tb = seg(t, m[2] + 0.2, m[2] + 1.2)
    for i, (x, b, sc) in enumerate(((90, 540, 0.75), (220, 520, 0.8), (350, 545, 0.75), (180, 620, 0.9), (330, 630, 0.9))):
        s.append(tumba_obrero(x, b, sc, tb * (0.75 + 0.25 * math.sin(t * 4 + i))))
    s.append(f"<path d='M0 640 L1920 640 L1920 1080 L0 1080 Z' fill='#f2cf8e' stroke='{INK}' stroke-width='{LW}'/>")
    for x, w, h in ((700, 170, 130), (890, 150, 110), (1640, 180, 130), (1830, 150, 110)):
        s.append(casa(x, 690, w, h))
    # horno de la panadería con humo y moldes de pan
    s.append(f"<path d='M420 860 L420 760 Q500 650 580 760 L580 860 Z' fill='#b9743c' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M465 860 L465 800 Q500 760 535 800 L535 860 Z' fill='#3a1e10' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M478 860 Q500 {806 + 8 * math.sin(t * 9):.0f} 522 860 Z' fill='#ff8a2a'/>")
    for i in range(6):
        k = ((t * 0.4 + i / 6) % 1)
        s.append(f"<circle cx='{500 + 30 * math.sin(k * 6 + i):.0f}' cy='{690 - k * 300:.0f}' r='{20 + 40 * k:.0f}' fill='#f4efe6' opacity='{0.7 * (1 - k):.2f}'/>")
    for i in range(5):
        s.append(f"<path d='M{620 + i * 50} 860 L{612 + i * 50} 820 Q{635 + i * 50} 800 {658 + i * 50} 820 L{650 + i * 50} 860 Z' fill='#a95f2c' stroke='{INK}' stroke-width='5'/>")
    # trabajadores
    alegria = seg(t, m[4], m[4] + 0.6)
    comida = seg(t, m[3] + 0.2, m[3] + 2.4)
    for i, (x, d) in enumerate(((880, 1), (1080, -1), (1240, 1), (1420, -1), (1600, 1))):
        pose = "arriba" if alegria > 0.5 else ("lleva" if comida > 0.3 and i % 2 == 0 else "cuelga")
        dx = 40 * math.sin(t * 0.8 + i) * (1 - alegria)
        brinco = -30 * abs(math.sin(t * 6 + i)) * alegria
        s.append(obrero(x + dx, 880 + brinco, 0.95, t, fase=i, dire=d if alegria < 0.5 else (1 if i % 2 else -1),
                        anda=0.6 * (1 - alegria), brazos=pose, piel=["#a8642e", "#8a4f24", "#b8763e"][i % 3]))
        if pose == "lleva":
            s.append(pan(x + dx + 36 * d, 880 + brinco - 150, 0.8, i % 2))
    # montón de pan que crece (frase 3)
    if comida > 0:
        for j, (px, py, tp) in enumerate(PANES):
            k = seg(t, m[3] + 0.2 + j * 0.08, m[3] + 0.6 + j * 0.08)
            if k > 0:
                fila = j // 8
                s.append(pan(1200 + px * (1 - fila * 0.25), 900 - fila * 40 - (1 - k) * 200, 1.1 * k, tp))
    s.append(destellos(1200, 600, seg(t, m[4] + 0.2, m[4] + 2.0), 14, 330))
    if alegria > 0:
        for i in range(24):
            k = ((t - m[4]) * 0.5 + i / 24) % 1
            cx = 700 + (i * 97) % 1100
            s.append(f"<rect x='{cx + 30 * math.sin(t * 3 + i):.0f}' y='{300 + k * 600:.0f}' width='14' height='22' fill='{['#ffd23f', '#e8382f', '#2b5fd9', '#3fae4a'][i % 4]}' "
                     f"transform='rotate({t * 200 + i * 40:.0f} {cx:.0f} {300 + k * 600:.0f})' opacity='{alegria * (1 - k):.2f}'/>")
    if gris > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#5d5a66' opacity='{0.55 * gris:.2f}'/>")
    # Escarabín: vuela hacia las tumbas cuando se encuentran y, al final, hacia una tumba
    a = seg(t, m[2] + 0.2, m[2] + 1.6)
    b = seg(t, m[3], m[3] + 1.4)
    c = seg(t, m[-1] + 0.3, dur)
    ex = lerp(lerp(lerp(560, 360, a), 620, b), 160, c) + 20 * math.sin(t * 1.4)
    ey = lerp(lerp(lerp(400, 360, a), 420, b), 520, c) + 16 * math.sin(t * 2.2)
    s.append(escarabin(ex, ey, lerp(0.62, 0.4, c), t, ang=8 * math.sin(t * 1.9)))
    return "".join(s)


# ================= capítulo 5: el secreto de las momias =================
def momia(x, y, s, t, corazon=0.0):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.3f})'>"]
    # mesa de embalsamar con patas de león
    g.append(f"<rect x='-330' y='30' width='660' height='34' rx='10' fill='#c98a3c' stroke='{INK}' stroke-width='{LW}'/>")
    for lx in (-290, 270):
        g.append(f"<path d='M{lx} 60 L{lx} 170 L{lx + 40} 170 Q{lx + 36} 150 {lx + 20} 150 L{lx + 20} 60 Z' fill='#b9743c' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M330 40 Q380 20 372 -30 Q350 -10 330 0 Z' fill='#d9a14a' stroke='{INK}' stroke-width='7'/>")
    # cuerpo vendado
    g.append(f"<path d='M-300 -30 Q-310 -96 -250 -96 Q-200 -96 -196 -60 Q-100 -86 120 -76 Q260 -70 300 -40 Q320 0 290 26 L-270 30 Q-304 20 -300 -30 Z' fill='#efe4c8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i in range(13):
        x0 = -250 + i * 42
        g.append(f"<path d='M{x0} -80 L{x0 + 30} 24' stroke='#d6c7a2' stroke-width='6'/>")
    g.append(f"<path d='M-300 -30 Q-310 -96 -250 -96 Q-200 -96 -196 -60 Q-100 -86 120 -76 Q260 -70 300 -40 Q320 0 290 26 L-270 30 Q-304 20 -300 -30 Z' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    if corazon > 0:
        lat = 1 + 0.12 * math.sin(t * 9)
        g.append(f"<circle cx='-110' cy='-40' r='{110 * corazon:.0f}' fill='#ff7a8a' opacity='{0.35 * corazon:.2f}'/>"
                 f"<path transform='translate(-110,-44) scale({2.3 * corazon * lat:.2f})' d='M0 18 C-30 -6 -22 -30 0 -16 C22 -30 30 -6 0 18 Z' fill='#e8384f' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def vaso_canope(x, base, s, color, tapa):
    return (f"<g transform='translate({x},{base}) scale({s})'>"
            f"<path d='M-34 0 Q-50 -60 -36 -110 L36 -110 Q50 -60 34 0 Z' fill='#efe2c2' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-40 -50 L40 -50' stroke='{color}' stroke-width='8'/>"
            + {0: f"<circle cx='0' cy='-136' r='30' fill='{color}' stroke='{INK}' stroke-width='7'/><circle cx='10' cy='-140' r='5' fill='{INK}'/>",
               1: f"<path d='M-28 -110 Q-30 -150 0 -158 Q30 -150 28 -110 Z' fill='{color}' stroke='{INK}' stroke-width='7'/><path d='M-20 -150 L-26 -180 L-6 -156 M20 -150 L26 -180 L6 -156' fill='{color}' stroke='{INK}' stroke-width='5'/>",
               2: f"<path d='M-28 -110 Q-30 -150 0 -158 Q30 -150 28 -110 Z' fill='{color}' stroke='{INK}' stroke-width='7'/><path d='M24 -140 L54 -130 L26 -122' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>",
               3: f"<path d='M-28 -110 Q-30 -150 0 -158 Q30 -150 28 -110 Z' fill='{color}' stroke='{INK}' stroke-width='7'/><circle cx='-22' cy='-150' r='10' fill='{color}' stroke='{INK}' stroke-width='5'/><circle cx='22' cy='-150' r='10' fill='{color}' stroke='{INK}' stroke-width='5'/>"}[tapa]
            + "</g>")


def cabeza_perfil(cx, cy, s, t, cerebro, gancho, trozos):
    """Esquema de perfil de una cabeza: el cerebro sale por la nariz (cerebro = tamaño 1..0)."""
    g = [f"<g transform='translate({cx:.0f},{cy:.0f}) scale({s:.3f})'>",
         f"<circle r='230' fill='#fff7e2' stroke='{INK}' stroke-width='{LW}'/>",
         f"<path d='M-120 200 L-120 120 Q-170 40 -150 -40 Q-120 -150 -10 -160 Q100 -160 130 -60 L132 -30 L170 10 L132 22 L138 44 Q142 62 124 68 L128 88 Q118 110 88 110 L60 112 L56 200 Z' fill='#d9a26a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<circle cx='92' cy='-50' r='9' fill='{INK}'/><path d='M70 -74 Q92 -84 112 -72' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>",
         f"<ellipse cx='146' cy='16' rx='9' ry='6' fill='#7a3d18'/>"]
    if cerebro > 0.02:
        g.append(f"<g transform='translate(-10,-70) scale({cerebro:.3f})'><path d='M-96 10 Q-104 -50 -50 -62 Q-10 -84 40 -66 Q96 -56 96 0 Q100 46 50 50 L-60 50 Q-100 44 -96 10 Z' fill='#ff9fb8' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M-60 -30 q20 -20 40 0 q20 20 40 0 M-70 10 q20 -16 40 0 q20 16 50 -4' fill='none' stroke='#d9667f' stroke-width='6' stroke-linecap='round'/></g>")
    if gancho > 0:
        pts = [(60, -40), (110, -10), (146, 16), (230, 60), (330, 100)]
        k = clamp(gancho)
        tx = lerp(330, 60, k); ty = lerp(100, -40, k)
        if k > 0.55:
            tx2, ty2 = lerp(146, 60, (k - 0.55) / 0.45), lerp(16, -40, (k - 0.55) / 0.45)
            g.append(f"<path d='M330 100 L146 16 L{tx2:.0f} {ty2:.0f}' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round' stroke-linejoin='round'/>"
                     f"<path d='M330 100 L146 16 L{tx2:.0f} {ty2:.0f}' fill='none' stroke='#b8bec7' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
        else:
            px, py = lerp(330, 146, k / 0.55), lerp(100, 16, k / 0.55)
            g.append(f"<path d='M330 100 L{px:.0f} {py:.0f}' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                     f"<path d='M330 100 L{px:.0f} {py:.0f}' stroke='#b8bec7' stroke-width='6' stroke-linecap='round'/>")
        g.append(f"<path d='M150 30 Q190 90 260 100' fill='none' stroke='#e8382f' stroke-width='6' stroke-dasharray='14 10' opacity='{seg(gancho, 0.6, 1):.2f}'/>")
    for i in range(trozos):
        k = ((t * 0.9 + i / max(1, trozos)) % 1)
        if k < 0.5:
            x, y = lerp(-10, 146, k / 0.5), lerp(-60, 16, k / 0.5)
        else:
            x, y = lerp(146, 260, (k - 0.5) / 0.5), lerp(16, 120, (k - 0.5) / 0.5)
        g.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='9' fill='#ff9fb8' stroke='{INK}' stroke-width='3'/>")
    g.append("</g>")
    return "".join(g)


def esc_momia(t, dur, m):
    s = [f"<rect width='{W}' height='{H}' fill='#d9a55f'/>",
         f"<rect x='0' y='0' width='{W}' height='200' fill='#2b5fd9'/>",
         "".join(f"<path d='M{x} 200 L{x + 40} 160 L{x + 80} 200 Z' fill='#ffd23f'/>" for x in range(0, W, 80)),
         f"<rect x='0' y='200' width='{W}' height='14' fill='#d8402b'/>",
         f"<rect x='0' y='860' width='{W}' height='220' fill='#8a5a2c' stroke='{INK}' stroke-width='{LW}'/>"]
    for c in range(18):   # paredes con jeroglíficos
        for f in range(5):
            s.append(glifo(GLIFOS[(c * 5 + f) % len(GLIFOS)], 80 + c * 100, 270 + f * 110, 1.2, "#9a5f2a"))
        s.append(f"<line x1='{30 + c * 100}' y1='230' x2='{30 + c * 100}' y2='850' stroke='#c08a48' stroke-width='3'/>")
    # antorchas
    for tx in (90, 1830):
        fl = 1 + 0.15 * math.sin(t * 13 + tx)
        s.append(f"<circle cx='{tx}' cy='440' r='{150 * fl:.0f}' fill='#ffd27a' opacity='0.35'/>"
                 f"<rect x='{tx - 10}' y='450' width='20' height='120' fill='#6b3d1c' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M{tx - 28} 452 Q{tx - 30} {400 - 20 * fl:.0f} {tx} {370 - 30 * fl:.0f} Q{tx + 30} {400 - 20 * fl:.0f} {tx + 28} 452 Z' fill='#ff9a2e' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M{tx - 12} 452 Q{tx} {410 - 15 * fl:.0f} {tx + 12} 452 Z' fill='#ffe066'/>")
    s.append(f"<rect width='{W}' height='{H}' fill='#3a1a08' opacity='{0.22 + 0.04 * math.sin(t * 7):.2f}'/>")
    corazon = seg(t, m[4] + 0.3, m[4] + 1.4)
    s.append(momia(560, 700, 1.0, t, corazon))
    for i, (x, col, tp) in enumerate(((1560, "#2b5fd9", 0), (1660, "#3a3a3a", 1), (1760, "#3fae4a", 2), (1860, "#d8402b", 3))):
        s.append(vaso_canope(x - 40, 870, 0.9, col, tp))
    # 70 días: tabla de soles que se van llenando (frase 1)
    dk = seg(t, m[1] - 0.2, m[1] + 0.4) * (1 - seg(t, m[2] - 0.4, m[2]))
    if dk > 0:
        n = int(70 * seg(t, m[1] + 0.3, m[1] + 3.2))
        g = [f"<g transform='translate(1300,600) scale({dk:.2f})'><rect x='-300' y='-190' width='600' height='380' rx='30' fill='#f2dfa6' stroke='{INK}' stroke-width='{LW}'/>"]
        for i in range(70):
            cx, cy = -243 + (i % 10) * 54, -150 + (i // 10) * 50
            g.append(f"<circle cx='{cx}' cy='{cy}' r='17' fill='{'#ffb627' if i < n else '#e8d3a0'}' stroke='{INK}' stroke-width='4'/>")
        g.append("</g>")
        s.append("".join(g))
    # el cerebro sale por la nariz (frases 2 y 3)
    ck = seg(t, m[2], m[2] + 0.6) * (1 - seg(t, m[4] - 0.2, m[4] + 0.4))
    if ck > 0:
        gancho = seg(t, m[3] - 0.3, m[3] + 1.2)
        cerebro = 1 - 0.85 * seg(t, m[3] + 1.0, m[3] + 3.6)
        trozos = 6 if m[3] + 1.0 < t < m[3] + 4.2 else 0
        s.append(cabeza_perfil(1250, 560, 0.9 * ck, t, cerebro, gancho, trozos))
    s.append(destellos(450, 650, seg(t, m[4] + 0.8, m[4] + 2.6), 12, 220, "#ffd0d8"))
    # Escarabín asombrado
    asombro = seg(t, m[3] - 0.2, m[3] + 0.4) * (1 - seg(t, m[3] + 2, m[3] + 3))
    ex = lerp(-150, 780, seg(t, 0, 2.2)) + 20 * math.sin(t * 1.4)
    ey = 400 + 16 * math.sin(t * 2.3) - 30 * asombro
    s.append(escarabin(ex, ey, 0.6 + 0.08 * asombro, t, ang=8 * math.sin(t * 1.9)))
    return "".join(s)


# ================= despedida =================
def esc_final(t, dur, m):
    k = seg(t, 0, 4)
    s = [cielo(mix("#ffb26b", "#ff7a5c", k), mix("#ffe7a8", "#ffc98a", k), "atar")]
    s.append(f"<circle cx='960' cy='{lerp(560, 640, k):.0f}' r='130' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(piramide(1250, 760, 300, 250, "#e7a868", "#b8743e", 10))
    s.append(piramide(1650, 770, 220, 210, "#e7a868", "#b8743e", 8))
    s.append(piramide(330, 770, 200, 190, "#e7a868", "#b8743e", 7))
    s.append(f"<path d='M0 760 Q400 720 820 760 T1920 750 L1920 1080 L0 1080 Z' fill='#f0bf7c' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(palmera(120, 860, 0.8, t))
    s.append(palmera(1830, 870, 0.75, t, 1.2))
    ex = lerp(-150, 520, seg(t, 0, 2.5)) + 20 * math.sin(t * 1.3)
    ey = 560 + 22 * math.sin(t * 2.2)
    s.append(escarabin(ex, ey, 0.85, t, ang=8 * math.sin(t * 1.7), guino=(m[3] + 0.4 < t < m[3] + 0.8)))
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
    s.append(motas(t, "#fff4d0", 0.4))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Qué hacían con el cerebro de las momias?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabes qué hacían los egipcios con el cerebro de las momias?",
                "Lo descubrirás en la última parada… ¡y alucinarás!",
                "Hoy volamos al antiguo Egipto con Escarabín.",
                "¡Suscríbete a Mundo Curioso cinco mil y despegamos!"]},
    {"titulo": "1. La montaña de piedra más alta", "escena": esc_piramide, "tarjeta": "CAPÍTULO 1 · LA GRAN PIRÁMIDE",
     "frases": ["Primera parada: Guiza, junto al río Nilo. Es la Gran Pirámide, la tumba del faraón Keops.",
                "Cuando la terminaron medía unos ciento cuarenta y seis metros: como un rascacielos de cuarenta pisos.",
                "Y durante más de tres mil quinientos años fue la construcción más alta del mundo.",
                "Templos, faros, castillos… ¡nadie consiguió hacer nada más alto en todo ese tiempo!",
                "Pero ¿cómo llegaron hasta aquí sus piedras? Escarabín vuela hacia el río para averiguarlo."],
     "grandes": {1: "146 m", 2: "+3.500 AÑOS"}},
    {"titulo": "2. El diario más antiguo", "escena": esc_merer, "tarjeta": "CAPÍTULO 2 · EL DIARIO DE MERER",
     "frases": ["Segunda parada: un barco navega por el Nilo cargado de bloques de piedra blanca.",
                "Lo dirige un inspector llamado Merer, con un equipo de unos cuarenta hombres.",
                "Y lo sabemos porque Merer escribía un diario en papiro: los viajes, los días, los bloques que llevaban a la pirámide.",
                "En dos mil trece, unos arqueólogos encontraron ese diario junto al mar Rojo.",
                "Tiene unos cuatro mil quinientos años. ¡Son los papiros escritos más antiguos que se conocen!"],
     "grandes": {4: "4.500 AÑOS"}},
    {"titulo": "3. El truco de la arena mojada", "escena": esc_arena, "tarjeta": "CAPÍTULO 3 · EL TRUCO DE LA ARENA",
     "frases": ["Tercera parada: el desierto. Los bloques gigantes viajan sobre trineos de madera, tirados con cuerdas.",
                "Pero arrastrar algo tan pesado por la arena es agotador: el trineo se atasca y empuja un montón de arena.",
                "El truco era muy sencillo: un hombre echaba agua sobre la arena, delante del trineo.",
                "Unos físicos de Ámsterdam lo comprobaron: con la cantidad justa de agua, hace falta la mitad de fuerza.",
                "¡Y en una tumba egipcia hay una pintura que muestra justo eso!"],
     "grandes": {3: "½ FUERZA"}},
    {"titulo": "4. ¿Quién construyó las pirámides?", "escena": esc_pueblo, "tarjeta": "CAPÍTULO 4 · LOS CONSTRUCTORES",
     "frases": ["Cuarta parada: el pueblo de los constructores, al pie de la pirámide.",
                "Durante mucho tiempo se dijo que las pirámides las levantaron esclavos.",
                "Pero los arqueólogos encontraron aquí las tumbas de los trabajadores, enterrados con honores junto a su faraón.",
                "Y también grandes panaderías y huesos de vacas, ovejas y cabras: comida para miles de personas.",
                "¡No eran esclavos: eran trabajadores organizados en equipos!",
                "Pero el secreto más raro de todos nos espera dentro de una tumba…"],
     "grandes": {4: "¡NO ERAN ESCLAVOS!"}},
    {"titulo": "5. El secreto de las momias", "escena": esc_momia, "tarjeta": "CAPÍTULO 5 · EL SECRETO DE LAS MOMIAS",
     "frases": ["Última parada: una sala secreta de una tumba, donde preparan una momia.",
                "Momificar a una persona tardaba setenta días.",
                "Y lo primero era quitar el cerebro… ¿sabes por dónde lo sacaban?",
                "¡Por la nariz! Metían unos ganchos largos por los agujeros de la nariz y lo iban sacando poco a poco.",
                "Lo curioso es que el corazón lo dejaban dentro, porque creían que ahí estaban el pensamiento y la inteligencia."],
     "grandes": {1: "70 DÍAS", 3: "¡POR LA NARIZ!"}, "extra": 1.2},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así termina el viaje de Escarabín por el antiguo Egipto, mientras el sol se pone sobre las pirámides.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
