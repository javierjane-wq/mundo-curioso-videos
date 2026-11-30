"""Episodio: "Viaje por las plantas más increíbles" con Vilano, una semillita de diente de león (original).

Datos (verificados el 30-11-2026):
- El jabillo o «árbol dinamita» (Hura crepitans, selvas tropicales de América) tiene el tronco cubierto de
  pinchos y frutos como calabacitas que, al secarse, revientan con un estallido: lanzan las semillas a hasta
  unos 70 m/s (más de 150 km/h) y a hasta unos 45 m del árbol (Ribera, Desai y Whitaker, «Putting a New Spin on
  the Flight of Jabillo Seeds», Integrative and Comparative Biology 2020, que cita a Swaine y Beer 1977 y a
  van der Pijl 1982; Discover Wildlife «Dynamite tree»).
- La welwitschia (Welwitschia mirabilis, desierto del Namib, Namibia y Angola) produce solo dos hojas en toda
  su vida, que nunca se le caen y crecen sin parar desde la base; con el tiempo se rasgan en tiras. Puede
  vivir más de 1.500 años (Guinness World Records «Longest leaf lifespan»; Cornell Conservatory; Jardín
  Botánico de la Universidad de Cambridge).
- Las tomateras emiten chasquidos ultrasónicos (40-80 kHz, inaudibles para nosotros) cuando les falta agua:
  unos 35 por hora (menos de uno por hora si están bien); suenan como palomitas y se captaron a varios metros
  (Khait et al., Cell 2023, Universidad de Tel Aviv; Natural History Museum de Londres; Smithsonian Magazine).
- La planta carnívora Nepenthes lowii (montañas de Borneo) es el «váter» de la tupaya de montaña (Tupaia
  montana): el animal lame el néctar de la tapa y hace caca dentro de la jarra; de esos excrementos la
  planta obtiene entre el 57 % y el 100 % del nitrógeno de sus hojas (Clarke et al., Biology Letters 2009;
  Live Science «Pitcher Plant Doubles as Toilet»; Clarke, Moran y Chin, Plant Signaling & Behavior 2010).
- Unos científicos rusos regeneraron plantas enteras de Silene stenophylla a partir del tejido de frutos que
  una ardilla de tierra guardó en su madriguera hace unos 32.000 años (31.800 por radiocarbono), enterrados
  a 38 m de profundidad en el suelo helado (-7 °C) junto al río Kolimá (Siberia); dieron flores blancas y
  semillas viables (Yashina et al., PNAS 2012; National Geographic 2012).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-11-30-historia"
TITULO = "Viaje por las plantas más increíbles"
VOZ = "em_santa"
VELOCIDAD = 0.96
MUSICA = 83

W, H = 1920, 1080
rng = np.random.default_rng(83)
SEMILLAS = [(rng.uniform(-0.6, 0.6), rng.uniform(0.6, 1.4), rng.uniform(0, 1), rng.uniform(0.5, 1.0)) for _ in range(16)]
POLVO = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5), rng.uniform(10, 30)) for _ in range(40)]
COPOS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 7), rng.uniform(25, 60)) for _ in range(60)]
PIEDRAS = [(rng.uniform(0, W), rng.uniform(800, 1080), rng.uniform(4, 12)) for _ in range(60)]
POPS = sorted([(rng.uniform(0, 9.0), rng.integers(0, 2), rng.uniform(0, 1)) for _ in range(26)])
GRIETAS = [(rng.uniform(80, 1840), rng.uniform(850, 1060), rng.uniform(0, 6.28)) for _ in range(16)]


# ================= piezas comunes =================
def cielo(top, bot, id_):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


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


def anillos(cx, cy, k, col="#ffffff"):
    if k <= 0 or k >= 1:
        return ""
    return "".join(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{(40 + 260 * ((k + i / 3) % 1)):.0f}' fill='none' stroke='{col}' "
                   f"stroke-width='10' opacity='{(1 - (k + i / 3) % 1) * (1 - k) * 1.5:.2f}'/>" for i in range(3))


def nubes(t, ys=((250, 250, 1.1), (900, 170, 0.9), (1750, 330, 0.8)), col="#fff", vel=16):
    s = []
    for i, (cx, cy, sc) in enumerate(ys):
        dx = (t * vel * (1 + i * 0.3)) % 2300
        s.append(f"<g transform='translate({(cx + dx) % 2300 - 300:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    return "".join(s)


def viento(t, n=7, y0=380, y1=820, op=0.7, vel=900):
    """Rachas de viento: líneas curvas blancas que cruzan la pantalla."""
    s = []
    for i in range(n):
        k = (t * vel / 2600 + i / n) % 1
        x = -400 + k * 2700
        y = y0 + (y1 - y0) * ((i * 0.37) % 1) + 20 * math.sin(t * 2 + i)
        s.append(f"<path d='M{x:.0f} {y:.0f} q80 -26 160 0 t160 0 q40 -10 50 -40' fill='none' stroke='#ffffff' stroke-width='7' "
                 f"stroke-linecap='round' opacity='{op * math.sin(math.pi * k):.2f}'/>")
    return "".join(s)


def semilla_mini(x, y, s, ang, op=1.0):
    """Semilla de diente de león pequeña (sin cara), para las que vuelan con el viento."""
    fil = "".join(f"<line x1='0' y1='-60' x2='{62 * math.cos(math.radians(a)):.1f}' y2='{-60 + 62 * math.sin(math.radians(a)):.1f}' "
                  f"stroke='#ffffff' stroke-width='4' stroke-linecap='round'/>" for a in range(-170, -5, 15))
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"
            f"<circle cx='0' cy='-70' r='58' fill='#ffffff' opacity='0.25'/>{fil}"
            f"<line x1='0' y1='-60' x2='0' y2='0' stroke='#efe8cf' stroke-width='5'/>"
            f"<ellipse cx='0' cy='14' rx='8' ry='18' fill='#a8703a' stroke='{INK}' stroke-width='4'/></g>")


def vilano(x, y, s, t, ang=0.0, guino=False, susto=0.0, mira=(0, 0), feliz=0.0):
    """Vilano: semillita de diente de león con su paraguas de pelillos blancos (el vilano), ojos y mofletes."""
    parp = 0.12 if (t % 3.4) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    g.append("<circle cx='0' cy='-150' r='150' fill='#ffffff' opacity='0.22'/>")
    cx0, cy0 = 0, -150
    for i in range(23):
        a = math.radians(-172 + i * (164 / 22) + 4 * math.sin(t * 3.1 + i * 0.9))
        L = 128 + 10 * math.sin(i * 1.7)
        ex, ey = cx0 + L * math.cos(a), cy0 + L * math.sin(a)
        g.append(f"<line x1='{cx0}' y1='{cy0}' x2='{ex:.1f}' y2='{ey:.1f}' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    for i in range(23):
        a = math.radians(-172 + i * (164 / 22) + 4 * math.sin(t * 3.1 + i * 0.9))
        L = 128 + 10 * math.sin(i * 1.7)
        ex, ey = cx0 + L * math.cos(a), cy0 + L * math.sin(a)
        g.append(f"<line x1='{cx0}' y1='{cy0}' x2='{ex:.1f}' y2='{ey:.1f}' stroke='#ffffff' stroke-width='4' stroke-linecap='round'/>")
        for d in (-28, 0, 28):   # pelillos finos de la punta
            b = a + math.radians(d)
            g.append(f"<line x1='{ex:.1f}' y1='{ey:.1f}' x2='{ex + 16 * math.cos(b):.1f}' y2='{ey + 16 * math.sin(b):.1f}' stroke='#ffffff' stroke-width='3' stroke-linecap='round'/>")
    g.append(f"<circle cx='{cx0}' cy='{cy0}' r='9' fill='#f3ecd2' stroke='{INK}' stroke-width='4'/>")
    # pico (tallito) y semilla
    g.append(f"<line x1='0' y1='-148' x2='0' y2='-30' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>"
             f"<line x1='0' y1='-148' x2='0' y2='-30' stroke='#efe8cf' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<path d='M0 -40 C52 -26 56 52 0 92 C-56 52 -52 -26 0 -40 Z' fill='#c4843f' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-18 -24 Q-30 20 -14 70 M18 -24 Q30 20 14 70' fill='none' stroke='#9a6230' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<path d='M-10 -36 l-4 -8 M10 -36 l4 -8 M0 -40 l0 -9' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    ry = 13 * (1 + 0.3 * susto)
    for ex in (-15, 15):
        g.append(f"<g transform='translate({ex + mira[0]:.1f},{6 + mira[1]:.1f}) scale(1,{parp})'>"
                 f"<ellipse rx='12' ry='{ry:.1f}' fill='#fff' stroke='{INK}' stroke-width='4'/>"
                 f"<circle cx='{mira[0] * 0.3:.1f}' cy='1' r='6.5' fill='{INK}'/><circle cx='-2.5' cy='-3' r='2.6' fill='#fff'/></g>")
    g.append("<ellipse cx='-28' cy='30' rx='9' ry='6' fill='#ff8fa3' opacity='0.75'/><ellipse cx='28' cy='30' rx='9' ry='6' fill='#ff8fa3' opacity='0.75'/>")
    if susto > 0.4:
        g.append(f"<ellipse cx='0' cy='38' rx='8' ry='10' fill='{INK}'/>")
    else:
        g.append(f"<path d='M-12 34 Q0 {46 + 6 * feliz:.0f} 12 34' fill='{'#ff7a8a' if feliz > 0.5 else 'none'}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


# ================= prado (intro y final) =================
def flor_amarilla(x, y, s, t, fase=0.0):
    sw = 5 * math.sin(t * 1.5 + fase)
    p = [f"<path d='M{x} {y + 110 * s:.0f} Q{x + sw:.0f} {y + 55 * s:.0f} {x + sw:.0f} {y}' fill='none' stroke='{INK}' stroke-width='{12 * s:.1f}' stroke-linecap='round'/>"
         f"<path d='M{x} {y + 110 * s:.0f} Q{x + sw:.0f} {y + 55 * s:.0f} {x + sw:.0f} {y}' fill='none' stroke='#5fae3e' stroke-width='{5 * s:.1f}' stroke-linecap='round'/>"]
    for a in range(0, 360, 24):
        p.append(f"<ellipse cx='{x + sw:.0f}' cy='{y - 24 * s:.0f}' rx='{7 * s:.1f}' ry='{24 * s:.1f}' fill='#ffd21f' stroke='{INK}' stroke-width='3' transform='rotate({a} {x + sw:.0f} {y})'/>")
    p.append(f"<circle cx='{x + sw:.0f}' cy='{y}' r='{14 * s:.1f}' fill='#ffb000' stroke='{INK}' stroke-width='4'/>")
    return "".join(p)


def hojas_diente(x, y, s, k=1.0):
    """Roseta de hojas dentadas del diente de león."""
    if k <= 0:
        return ""
    p = []
    for a in (-160, -125, -55, -20):
        L = 120 * s * k
        d = (f"M0 0 L{L * 0.25:.0f} -16 L{L * 0.3:.0f} -4 L{L * 0.5:.0f} -22 L{L * 0.55:.0f} -6 L{L * 0.75:.0f} -24 "
             f"L{L * 0.8:.0f} -6 L{L:.0f} -4 L{L * 0.8:.0f} 10 L{L * 0.2:.0f} 12 Z")
        p.append(f"<path transform='translate({x:.0f},{y:.0f}) rotate({a})' d='{d}' fill='#4fa83a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    return "".join(p)


def prado(t, top="#8fdcff", bot="#e8f8ff", sol=(1460, 260), solcol="#ffe066", id_="cp"):
    s = [cielo(top, bot, id_)]
    s.append(f"<circle cx='{sol[0]}' cy='{sol[1]}' r='150' fill='#fff6b0' opacity='0.35'/>"
             f"<circle cx='{sol[0]}' cy='{sol[1]}' r='72' fill='{solcol}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nubes(t))
    s.append(f"<path d='M0 700 Q300 630 640 690 T1280 680 T1920 690 L1920 1080 L0 1080 Z' fill='#9bd86e' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 820 Q400 770 900 810 T1920 800 L1920 1080 L0 1080 Z' fill='#66bb4a' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (fx, fy, sc) in enumerate([(1080, 760, 0.8), (1350, 790, 0.9), (1640, 750, 0.75), (1820, 820, 0.9), (210, 800, 0.85)]):
        s.append(flor_amarilla(fx, fy, sc, t, i))
    for i in range(34):
        gx = i * 58 + 10
        alto = 110 + (i * 53) % 90
        sw = 14 * math.sin(t * 1.6 + i * 0.7)
        s.append(f"<path d='M{gx - 14} 1080 Q{gx + sw * 0.5:.0f} {1080 - alto * 0.6:.0f} {gx + sw:.0f} {1080 - alto} Q{gx + 6 + sw * 0.5:.0f} {1080 - alto * 0.5:.0f} {gx + 16} 1080 Z' "
                 f"fill='{'#4caf3e' if i % 2 else '#3d9a33'}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    return "".join(s)


def esc_intro(t, dur, m):
    s = [prado(t)]
    # diente de león en bola (vilanos), con el tallo balanceándose; el viento le arranca semillas desde el fotograma 0
    bx, by = 640 + 14 * math.sin(t * 1.3), 470
    s.append(f"<path d='M600 960 Q620 720 {bx:.0f} {by}' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M600 960 Q620 720 {bx:.0f} {by}' fill='none' stroke='#7cc05a' stroke-width='11' stroke-linecap='round'/>")
    s.append(hojas_diente(600, 955, 1.4))
    quedan = 1 - 0.55 * seg(t, 0, dur)
    bola = [f"<circle cx='{bx:.0f}' cy='{by}' r='215' fill='#ffffff' opacity='0.3'/>"]
    for i in range(54):
        a = i * 2 * math.pi / 54
        if (i * 0.618) % 1 > quedan and not (5 <= i <= 7):
            continue
        ex, ey = bx + 150 * math.cos(a), by + 150 * math.sin(a)
        bola.append(f"<line x1='{bx:.0f}' y1='{by}' x2='{ex:.0f}' y2='{ey:.0f}' stroke='#efe8cf' stroke-width='4'/>")
        bola.append(f"<circle cx='{ex:.0f}' cy='{ey:.0f}' r='20' fill='#ffffff' stroke='#d8d2c0' stroke-width='3'/>")
    bola.append(f"<circle cx='{bx:.0f}' cy='{by}' r='26' fill='#9a7a4a' stroke='{INK}' stroke-width='6'/>")
    s.append("".join(bola))
    # semillas que vuelan con el viento
    for i, (dy, v, f, sc) in enumerate(SEMILLAS):
        k = (t * 0.16 * v + f) % 1
        x = bx + k * 1700
        y = by + dy * 300 * k - 140 * k + 30 * math.sin(t * 2 + i)
        s.append(semilla_mini(x, y, sc * 0.9, 20 * math.sin(t * 2 + i), op=clamp(k * 6) * clamp((1 - k) * 4)))
    s.append(viento(t, 6, 320, 700, 0.55))
    # Vilano: agarrado a la bola, se presenta (frase 2) y sale volando (frase 3)
    vuela = seg(t, m[3] + 0.6, dur)
    vx = lerp(bx + 70, 1560, ease(vuela)) + 10 * math.sin(t * 2)
    vy = lerp(by - 60, 520, ease(vuela)) - 120 * math.sin(math.pi * vuela) + 12 * math.sin(t * 2.3)
    s.append(vilano(vx, vy, lerp(0.62, 0.9, seg(t, m[2] - 0.5, m[2] + 0.5)), t,
                    ang=lerp(30, 0, seg(t, m[2] - 0.5, m[2] + 0.5)) + 8 * math.sin(t * 1.8) - 10 * vuela,
                    guino=(m[2] + 1.0 < t < m[2] + 1.4), feliz=seg(t, m[2], m[2] + 0.4), mira=(4, 0)))
    s.append(destellos(bx + 70, by - 120, seg(t, m[2] - 0.4, m[2] + 1.2), 12, 230, "#ffffff"))
    return "".join(s)


# ================= capítulo 1: el árbol dinamita =================
def pincho(x, y, ang, L=26):
    a = math.radians(ang)
    px, py = math.cos(a + math.pi / 2) * 9, math.sin(a + math.pi / 2) * 9
    return (f"<path d='M{x - px:.0f} {y - py:.0f} L{x + L * math.cos(a):.0f} {y + L * math.sin(a):.0f} L{x + px:.0f} {y + py:.0f} Z' "
            f"fill='#6e6458' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")


def hoja_corazon(x, y, s, ang, col="#3f9a3a"):
    return (f"<path transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})' "
            f"d='M0 0 L0 40 C-40 30 -48 80 0 120 C48 80 40 30 0 40' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})' d='M0 44 L0 112' stroke='#2f7a2e' stroke-width='4'/>")


def fruto_hura(x, y, s, seco=0.0, ang=0.0):
    """Fruto del jabillo: como una calabacita aplastada, con muchos gajos."""
    col = mix("#9fb04a", "#9a7444", seco)
    osc = mix("#6f8a2e", "#6e4e2a", seco)
    gaj = "".join(f"<path d='M{dx} -44 Q{dx * 1.25:.0f} 0 {dx} 44' fill='none' stroke='{osc}' stroke-width='5'/>" for dx in (-46, -28, -10, 10, 28, 46))
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<line x1='0' y1='-44' x2='0' y2='-90' stroke='{INK}' stroke-width='10'/><line x1='0' y1='-44' x2='0' y2='-90' stroke='#6e5a3a' stroke-width='5'/>"
            f"<ellipse rx='68' ry='46' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>{gaj}"
            f"<ellipse cx='0' cy='-40' rx='14' ry='6' fill='{osc}' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M-40 -22 Q-20 -36 6 -34' fill='none' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.45'/></g>")


def semilla_disco(x, y, s, ang):
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<ellipse rx='22' ry='19' fill='#8a6a3e' stroke='{INK}' stroke-width='5'/><ellipse cx='-5' cy='-5' rx='7' ry='5' fill='#b28d5a'/></g>")


def selva(t):
    s = [cielo("#a6e08c", "#2f6d36", "cs")]
    for i in range(6):
        x = 120 + i * 330 + 40 * math.sin(i * 2.3)
        s.append(f"<rect x='{x - 26:.0f}' y='0' width='52' height='1080' fill='#4f8f4f' opacity='0.55'/>")
        s.append(f"<circle cx='{x:.0f}' cy='{180 + 60 * (i % 2)}' r='{140 + 30 * (i % 3)}' fill='#5aa05a' opacity='0.5'/>")
    for i in range(5):   # lianas
        x = 700 + i * 280
        sw = 18 * math.sin(t * 0.8 + i)
        s.append(f"<path d='M{x} -10 Q{x + 40 + sw:.0f} {260 + 30 * i % 90} {x + sw:.0f} {420 + 60 * (i % 3)}' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                 f"<path d='M{x} -10 Q{x + 40 + sw:.0f} {260 + 30 * i % 90} {x + sw:.0f} {420 + 60 * (i % 3)}' fill='none' stroke='#6b8f3a' stroke-width='7' stroke-linecap='round'/>")
    for i in range(14):   # copas arriba
        x = i * 150 - 30
        s.append(f"<circle cx='{x}' cy='{-20 + 40 * (i % 3)}' r='{110 + 25 * (i % 2)}' fill='{'#2f7a35' if i % 2 else '#3b8f3f'}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 880 Q480 850 960 875 T1920 870 L1920 1080 L0 1080 Z' fill='#5a7a35' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 960 Q500 935 1000 955 T1920 950 L1920 1080 L0 1080 Z' fill='#4a6a2e'/>")
    for i, fx in enumerate((760, 1180, 1620, 1880)):   # helechos
        for a in (-150, -120, -60, -30):
            sw = 4 * math.sin(t * 1.4 + i + a)
            s.append(f"<path transform='translate({fx},905) rotate({a + sw:.1f})' d='M0 0 Q60 -12 130 0 Q60 12 0 0 Z' fill='#3e9a3c' stroke='{INK}' stroke-width='5'/>")
    return "".join(s)


def jabillo(t, tE, sacude=0.0):
    s = []
    # tronco con contrafuertes y pinchos cónicos
    s.append(f"<path d='M230 1080 Q300 960 300 820 L320 -20 L480 -20 L470 820 Q480 960 560 1080 Z' fill='#9d9284' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M360 100 Q350 500 372 900 M420 60 Q440 500 428 940' fill='none' stroke='#857a6d' stroke-width='7'/>")
    for j in range(13):
        y = 40 + j * 72
        s.append(pincho(303 + 0.0 * j - (8 if y > 820 else 0), y, 180 + 12 * math.sin(j)))
        s.append(pincho(472 + (8 if y > 820 else 0), y + 30, 0 + 12 * math.sin(j * 1.3)))
        s.append(pincho(345 + 40 * ((j * 0.37) % 1), y + 40, 100, 18))
        s.append(pincho(400 + 45 * ((j * 0.61) % 1), y + 10, 80, 18))
    # rama hacia la derecha
    sw = 4 * math.sin(t * 0.9) + sacude
    s.append(f"<path d='M460 380 Q900 {300 + sw:.0f} 1480 {330 + sw:.0f}' fill='none' stroke='{INK}' stroke-width='52' stroke-linecap='round'/>"
             f"<path d='M460 380 Q900 {300 + sw:.0f} 1480 {330 + sw:.0f}' fill='none' stroke='#9d9284' stroke-width='36' stroke-linecap='round'/>")
    for i in range(9):
        x = 560 + i * 110
        y = 352 - 40 * math.sin(math.pi * (x - 460) / 1200) + sw * 0.7
        s.append(pincho(x, y - 16, -90 + 20 * math.sin(i), 18))
    for i, (x, ang) in enumerate([(620, 170), (760, 200), (980, 160), (1160, 200), (1330, 150), (1440, 210), (880, 30), (1250, 20)]):
        y = 330 - 40 * math.sin(math.pi * (x - 460) / 1200) + sw * 0.7
        s.append(hoja_corazon(x, y, 0.9, ang + 6 * math.sin(t * 1.3 + i), "#3f9a3a" if i % 2 else "#4cae45"))
    return s


def esc_dinamita(t, dur, m):
    tE = m[3] - 1.2            # el fruto revienta al decir "¡explotan con un estallido!"
    dt = t - tE
    temb = 10 * math.exp(-max(0, dt) * 6) * math.sin(dt * 70) if dt > 0 else 0
    s = [selva(t)]
    s += jabillo(t, tE, sacude=temb)
    FX, FY = 1260, 470
    seco = seg(t, m[2], tE - 0.2)
    for x, y in ((820, 440), (1080, 455)):
        s.append(fruto_hura(x, y + temb * 0.5, 0.95, 0.15, 4 * math.sin(t * 1.4 + x)))
    if dt < 0:
        vib = 3 * math.sin(t * 50) * seg(t, tE - 1.0, tE)
        s.append(fruto_hura(FX + vib, FY, 1.05 + 0.05 * seg(t, tE - 1.0, tE), seco, 4 * math.sin(t * 1.4)))
    else:
        # gajos que salen despedidos y estallido
        for i in range(8):
            a = i / 8 * 2 * math.pi + 0.3
            d = 600 * (1 - math.exp(-dt * 3))
            gx, gy = FX + d * math.cos(a), FY + d * math.sin(a) * 0.7 + 260 * dt * dt
            if gy < 1150:
                s.append(f"<path transform='translate({gx:.0f},{gy:.0f}) rotate({math.degrees(a) + dt * 400:.0f})' d='M-26 -12 Q0 -30 26 -12 L10 14 L-10 14 Z' "
                         f"fill='#9a7444' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
        k = seg(t, tE, tE + 0.7)
        if k < 1:
            r1, r2 = 90 + 330 * ease(k), 40 + 150 * ease(k)
            pts = " ".join(f"{FX + (r1 if j % 2 == 0 else r2) * math.cos(j * math.pi / 8):.0f},{FY + (r1 if j % 2 == 0 else r2) * math.sin(j * math.pi / 8):.0f}" for j in range(16))
            s.append(f"<polygon points='{pts}' fill='#ffd23f' stroke='{INK}' stroke-width='8' stroke-linejoin='round' opacity='{1 - k:.2f}'/>")
            s.append(f"<circle cx='{FX}' cy='{FY}' r='{r2 * 0.8:.0f}' fill='#fff6c8' opacity='{1 - k:.2f}'/>")
        s.append(anillos(FX, FY, seg(t, tE, tE + 1.3), "#fff6c8"))
    # semillas disparadas: primero en todas direcciones, luego "a 150 km/h" cruzando la pantalla
    if dt > 0:
        for i in range(10):
            a = -0.9 + i * 0.2 + (math.pi if i % 3 == 0 else 0)
            v = 2600 + 400 * (i % 3)
            x = FX + v * dt * math.cos(a); y = FY + v * dt * math.sin(a) * 0.6 + 200 * dt * dt
            if -100 < x < 2050 and -100 < y < 1150:
                s.append(f"<line x1='{x:.0f}' y1='{y:.0f}' x2='{x - 160 * math.cos(a):.0f}' y2='{y - 100 * math.sin(a):.0f}' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='0.7'/>")
                s.append(semilla_disco(x, y, 1.0, dt * 900))
    rafaga = seg(t, m[3] - 0.2, m[3] + 0.3) * (1 - seg(t, m[4] + 2.5, m[4] + 3.0))
    if rafaga > 0:
        for i in range(4):
            k = ((t - m[3]) * 1.3 + i / 4) % 1
            x = 520 + k * 1700
            y = 470 + [0, 120, -60, 210][i] + 30 * k * k
            s.append(f"<g opacity='{rafaga:.2f}'>"
                     + "".join(f"<line x1='{x - 40:.0f}' y1='{y + dy:.0f}' x2='{x - 260:.0f}' y2='{y + dy:.0f}' stroke='#ffffff' stroke-width='7' stroke-linecap='round' opacity='0.75'/>" for dy in (-14, 0, 14))
                     + semilla_disco(x, y, 1.2, t * 900 + i * 50) + "</g>")
    # trayectoria de 45 m (frase 4): arco discontinuo hasta el suelo, lejos
    tray = seg(t, m[4], m[4] + 2.0)
    if tray > 0:
        pts = []
        for j in range(int(30 * tray) + 1):
            u = j / 30
            pts.append(f"{FX + u * 620:.0f},{FY - 200 * math.sin(math.pi * u * 0.8) + 420 * u * u:.0f}")
        s.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='#fff6c8' stroke-width='9' stroke-dasharray='22 18' stroke-linecap='round'/>")
        u = tray
        s.append(semilla_disco(FX + u * 620, FY - 200 * math.sin(math.pi * u * 0.8) + 420 * u * u, 1.3, t * 600))
        if tray >= 1:
            s.append(anillos(FX + 620, FY + 220, seg(t, m[4] + 2.0, m[4] + 3.0), "#e9d9a8"))
    # Vilano: entra con el viento, se asusta con la explosión y esquiva las semillas
    entra = seg(t, 0, 2.6)
    empuja = math.exp(-max(0, dt) * 2.5) * (1 if dt > 0 else 0)
    vx = lerp(-200, 1600, entra) + 160 * empuja * (1 if dt > 0 else 0) + 14 * math.sin(t * 1.3)
    vy = 640 + 18 * math.sin(t * 2.1) - lerp(0, 110, seg(t, m[4] + 1.4, m[4] + 1.9)) * (1 - seg(t, m[4] + 2.6, m[4] + 3.4))
    giro = 360 * seg(t, tE, tE + 0.9) if dt > 0 else 0
    s.append(vilano(vx, vy, 0.8, t, ang=10 * math.sin(t * 1.5) + giro, susto=seg(t, tE, tE + 0.2) * (1 - seg(t, tE + 2.0, tE + 2.6)) + seg(t, m[4] + 1.3, m[4] + 1.6) * (1 - seg(t, m[4] + 2.6, m[4] + 3.0)),
                    mira=(-5, -2)))
    out = "".join(s)
    if dt > 0 and dt < 0.6:
        out = f"<g transform='translate({temb:.1f},{-temb * 0.6:.1f})'>{out}</g>"
    return out


# ================= capítulo 2: la welwitschia =================
def desierto(t, noche=0.0):
    s = [cielo(mix("#8fd3f0", "#14204a", noche), mix("#ffe9c2", "#4a3a6a", noche), "cd")]
    s.append(f"<circle cx='1620' cy='210' r='130' fill='#fff2a8' opacity='{0.35 * (1 - noche):.2f}'/>"
             f"<circle cx='1620' cy='210' r='66' fill='#ffd84a' stroke='{INK}' stroke-width='{LW}' opacity='{1 - noche:.2f}'/>")
    s.append(f"<path d='M-20 640 Q260 420 520 560 Q760 380 1060 600 L-20 760 Z' fill='{mix('#e8875a', '#6a3a3a', noche)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M260 470 Q300 560 230 690 L520 660 Q480 600 520 560 Q380 520 260 470 Z' fill='{mix('#c4643c', '#4a2a2e', noche)}'/>")
    s.append(f"<path d='M820 700 Q1150 380 1460 560 Q1700 450 1960 600 L1960 780 L820 780 Z' fill='{mix('#f09a62', '#7a4040', noche)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M1150 420 Q1180 560 1080 740 L1460 740 Q1380 600 1460 560 Q1300 450 1150 420 Z' fill='{mix('#cf6e42', '#5a2e30', noche)}'/>")
    s.append(f"<path d='M0 760 Q480 730 960 755 T1920 750 L1920 1080 L0 1080 Z' fill='{mix('#e9c38e', '#5a4a5a', noche)}' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, r in PIEDRAS:
        if y > 790:
            s.append(f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='{r:.0f}' ry='{r * 0.6:.0f}' fill='{mix('#b8936a', '#3a3040', noche)}'/>")
    return "".join(s)


def cinta(cx, cy, side, j, t, junta, largo, w):
    off = [-70, -18, 34, 92][j]
    pts = []
    for q in range(16):
        u = q / 15
        L = (330 + 70 * j) * largo
        x = cx + side * (95 + u * L)
        y = cy + 18 + off * u * (1 - junta) + 22 * math.sin(u * 7 + j * 2.1 + t * 0.6) * u * (1 - 0.8 * junta) + 10 * u * j * junta
        pts.append((x, y))
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    dp = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts[11:])
    return d, dp


def welwitschia(cx, cy, t, junta=0.0, largo=1.0, brillo=0.0):
    s = []
    w = lerp(30, 64, junta)
    caminos = [cinta(cx, cy, side, j, t, junta, largo, w) for side in (-1, 1) for j in range(4)]
    if brillo > 0:
        for d, _ in caminos:
            s.append(f"<path d='{d}' fill='none' stroke='#fff27a' stroke-width='{w + 40:.0f}' stroke-linecap='round' stroke-linejoin='round' opacity='{0.55 * brillo:.2f}'/>")
    for d, _ in caminos:
        s.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{w + 12:.0f}' stroke-linecap='round' stroke-linejoin='round'/>")
    for i, (d, dp) in enumerate(caminos):
        s.append(f"<path d='{d}' fill='none' stroke='{'#6f9c48' if i % 2 else '#7fae52'}' stroke-width='{w:.0f}' stroke-linecap='round' stroke-linejoin='round'/>")
        s.append(f"<path d='{dp}' fill='none' stroke='#a47a48' stroke-width='{w:.0f}' stroke-linecap='round' stroke-linejoin='round'/>")
        s.append(f"<path d='{d}' fill='none' stroke='#4f7a33' stroke-width='3' stroke-dasharray='30 16' opacity='0.8'/>")
    # tronco leñoso, bajito y cóncavo, con conos rojizos
    s.append(f"<ellipse cx='{cx}' cy='{cy + 10}' rx='122' ry='46' fill='#6b4a2e' stroke='{INK}' stroke-width='{LW}'/>"
             f"<ellipse cx='{cx}' cy='{cy}' rx='96' ry='26' fill='#4a3220' stroke='{INK}' stroke-width='5'/>")
    for i, dx in enumerate((-60, -30, 0, 30, 60)):
        sw = 3 * math.sin(t * 2 + i)
        s.append(f"<line x1='{cx + dx}' y1='{cy - 4}' x2='{cx + dx * 1.2 + sw:.0f}' y2='{cy - 46 - 8 * (i % 2)}' stroke='{INK}' stroke-width='5'/>"
                 f"<ellipse cx='{cx + dx * 1.2 + sw:.0f}' cy='{cy - 58 - 8 * (i % 2)}' rx='12' ry='18' fill='#e0584a' stroke='{INK}' stroke-width='4'/>")
    return "".join(s)


def esc_welwitschia(t, dur, m):
    tl = seg(t, m[4] + 0.2, m[4] + 0.8) * (1 - seg(t, dur - 1.6, dur - 0.6))
    ciclo = (t - m[4]) * 1.1
    noche = 0.55 * tl * (0.5 - 0.5 * math.cos(2 * math.pi * ciclo)) if t > m[4] else 0
    s = [desierto(t, noche)]
    if tl > 0:   # sol y luna dando vueltas (pasan los siglos)
        for k, col in ((ciclo % 1, "#ffd84a"), ((ciclo + 0.5) % 1, "#f2f2ff")):
            a = math.pi * (1 - k)
            s.append(f"<circle cx='{960 + 820 * math.cos(a):.0f}' cy='{700 - 420 * math.sin(a):.0f}' r='44' fill='{col}' stroke='{INK}' stroke-width='6' opacity='{tl:.2f}'/>")
    # niebla del mar que entra al principio
    nb = seg(t, 0, 1.5) * (1 - seg(t, m[1], m[1] + 2.0))
    if nb > 0:
        for i in range(5):
            x = (t * 60 + i * 450) % 2400 - 300
            s.append(f"<ellipse cx='{x:.0f}' cy='{690 + 30 * (i % 2)}' rx='320' ry='60' fill='#ffffff' opacity='{0.45 * nb:.2f}'/>")
    junta = seg(t, m[2] + 1.2, m[2] + 2.6) * (1 - seg(t, m[3] + 1.8, m[3] + 3.2))
    brillo = seg(t, m[2] + 1.8, m[2] + 2.4) * (1 - seg(t, m[3] + 0.8, m[3] + 1.6))
    largo = 1.0 + 0.18 * seg(t, m[3] + 0.5, m[3] + 3.0) + 0.22 * tl * clamp(t - m[4])
    s.append(welwitschia(960, 800, t, junta, largo, brillo))
    if brillo > 0:
        s.append(destellos(960 - 420, 820, seg(t, m[2] + 1.9, m[2] + 3.0), 10, 200))
        s.append(destellos(960 + 420, 820, seg(t, m[2] + 1.9, m[2] + 3.0), 10, 200))
    for x, y, r, v in POLVO[:20]:   # granitos de arena al viento
        xx = (x + t * v * 8) % W
        s.append(f"<circle cx='{xx:.0f}' cy='{600 + y % 300:.0f}' r='{r * 0.7:.1f}' fill='#fff1d0' opacity='0.5'/>")
    entra = seg(t, 0, 2.5)
    vx = lerp(-150, 520, entra) + 20 * math.sin(t * 1.1)
    vy = 540 + 16 * math.sin(t * 2.0)
    s.append(vilano(vx, vy, 0.78, t, ang=8 * math.sin(t * 1.6), mira=(6, 4), susto=seg(t, m[2] + 1.2, m[2] + 1.6) * (1 - seg(t, m[2] + 3, m[2] + 3.5)),
                    feliz=seg(t, m[4] + 0.5, m[4] + 1.0)))
    return "".join(s)


# ================= capítulo 3: las tomateras que hacen ruido =================
def huerto(t, seco):
    s = [cielo("#9fdcff", "#fff2d0", "ch")]
    s.append(f"<g transform='translate(1640,200) rotate({t * 12:.1f})'>"
             + "".join(f"<path d='M0 -100 L12 -150 L-12 -150 Z' fill='#ffd84a' stroke='{INK}' stroke-width='4' transform='rotate({a})' opacity='{0.4 + 0.6 * seco:.2f}'/>" for a in range(0, 360, 30))
             + "</g>")
    s.append(f"<circle cx='1640' cy='200' r='78' fill='#ffd84a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nubes(t, ((300, 230, 0.9), (1000, 150, 0.8))))
    # valla de madera
    s.append(f"<rect x='-10' y='610' width='1940' height='26' fill='#c98b52' stroke='{INK}' stroke-width='6'/>")
    for i in range(18):
        x = 20 + i * 112
        s.append(f"<path d='M{x} 790 L{x} 560 L{x + 40} 530 L{x + 80} 560 L{x + 80} 790 Z' fill='{'#e0a565' if i % 2 else '#d69a5a'}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<rect x='-10' y='700' width='1940' height='26' fill='#c98b52' stroke='{INK}' stroke-width='6'/>")
    tierra = mix("#6b4226", "#c89a63", seco)
    s.append(f"<path d='M0 790 Q480 770 960 785 T1920 780 L1920 1080 L0 1080 Z' fill='{tierra}' stroke='{INK}' stroke-width='{LW}'/>")
    if seco > 0:
        for x, y, a in GRIETAS:
            d = f"M{x:.0f} {y:.0f} l{30 * math.cos(a):.0f} {12 * math.sin(a):.0f} l{26 * math.cos(a + 0.8):.0f} {10 * math.sin(a + 0.8):.0f} l{22 * math.cos(a - 0.6):.0f} {9 * math.sin(a - 0.6):.0f}"
            s.append(f"<path d='{d}' fill='none' stroke='#7a5530' stroke-width='5' stroke-linecap='round' opacity='{seco:.2f}'/>")
    return "".join(s)


def hoja_tomate(x, y, ang, s, col):
    p = [f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"
         f"<line x1='0' y1='0' x2='150' y2='0' stroke='{INK}' stroke-width='9' stroke-linecap='round'/><line x1='0' y1='0' x2='150' y2='0' stroke='#4f8f35' stroke-width='4'/>"]
    for u, side, r in ((50, -1, 1), (50, 1, 1), (100, -1, 1.1), (100, 1, 1.1), (160, 0, 1.25)):
        if side == 0:
            p.append(f"<path d='M140 0 Q160 -24 {140 + 40 * r:.0f} 0 Q160 24 140 0 Z' fill='{col}' stroke='{INK}' stroke-width='5'/>")
        else:
            p.append(f"<path transform='translate({u},0) rotate({side * 50})' d='M0 0 Q20 -18 {44 * r:.0f} 0 Q20 18 0 0 Z' fill='{col}' stroke='{INK}' stroke-width='5'/>")
    p.append("</g>")
    return "".join(p)


def tomatera(x, base, s, t, mustio, fase=0.0):
    col = mix("#4caf3e", "#9aa84a", mustio)
    sw = 6 * math.sin(t * 1.2 + fase) * (1 - mustio)
    top = base - 470 * s
    p = [f"<line x1='{x + 40 * s:.0f}' y1='{base + 20}' x2='{x + 40 * s:.0f}' y2='{top - 20:.0f}' stroke='{INK}' stroke-width='16'/>"
         f"<line x1='{x + 40 * s:.0f}' y1='{base + 20}' x2='{x + 40 * s:.0f}' y2='{top - 20:.0f}' stroke='#d8b56a' stroke-width='9'/>"]
    tallo = f"M{x} {base} Q{x - 20 * s:.0f} {base - 240 * s:.0f} {x + sw:.0f} {top:.0f}"
    p.append(f"<path d='{tallo}' fill='none' stroke='{INK}' stroke-width='{22 * s:.0f}' stroke-linecap='round'/>"
             f"<path d='{tallo}' fill='none' stroke='#5a9a3a' stroke-width='{12 * s:.0f}' stroke-linecap='round'/>")
    for i, (u, side) in enumerate(((0.25, -1), (0.4, 1), (0.58, -1), (0.72, 1), (0.9, -1), (0.95, 1))):
        yy = base - u * 470 * s
        xx = x - 12 * s + sw * u
        ang = (-25 if side > 0 else 205) + side * 45 * mustio + 4 * math.sin(t * 1.5 + i)
        p.append(hoja_tomate(xx, yy, ang, 0.95 * s, col))
    for (u, dx) in ((0.5, 70), (0.68, -80), (0.83, 60)):
        yy = base - u * 470 * s
        cxx = x + dx * s + sw * u
        p.append(f"<path d='M{x:.0f} {yy:.0f} Q{(x + cxx) / 2:.0f} {yy - 20:.0f} {cxx:.0f} {yy + 18:.0f}' fill='none' stroke='{INK}' stroke-width='7'/>")
        for k, (ox, oy, r) in enumerate(((0, 50, 34), (-40, 74, 28), (34, 82, 26))):
            rr = r * s * (1 - 0.08 * mustio)
            p.append(f"<circle cx='{cxx + ox * s:.0f}' cy='{yy + oy * s:.0f}' r='{rr:.0f}' fill='#e8382f' stroke='{INK}' stroke-width='6'/>"
                     f"<path d='M{cxx + ox * s - 12:.0f} {yy + oy * s - rr + 4:.0f} l12 -8 l12 8 M{cxx + ox * s:.0f} {yy + oy * s - rr - 4:.0f} l0 10' stroke='#3f8a2e' stroke-width='6' stroke-linecap='round'/>"
                     f"<circle cx='{cxx + ox * s - rr * 0.35:.0f}' cy='{yy + oy * s - rr * 0.35:.0f}' r='{rr * 0.22:.0f}' fill='#ffffff' opacity='0.55'/>")
    for (u, dx) in ((0.98, 30), (0.78, -40)):
        yy = base - u * 470 * s
        fx = x + dx * s + sw
        p.append("".join(f"<ellipse cx='{fx + 12 * math.cos(math.radians(a)):.0f}' cy='{yy + 12 * math.sin(math.radians(a)):.0f}' rx='9' ry='5' fill='#ffd21f' stroke='{INK}' stroke-width='3' transform='rotate({a} {fx + 12 * math.cos(math.radians(a)):.0f} {yy + 12 * math.sin(math.radians(a)):.0f})'/>" for a in range(0, 360, 72)))
    return "".join(p)


def microfono(x, y, k):
    if k <= 0:
        return ""
    return (f"<g transform='translate({x},{y + 300 * (1 - ease(k)):.0f})' opacity='{min(1, k * 2):.2f}'>"
            f"<path d='M0 0 L0 220 M-60 220 L60 220' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
            f"<path d='M0 0 L0 220' stroke='#9aa3ad' stroke-width='6'/>"
            f"<g transform='rotate(-28)'><rect x='-30' y='-110' width='60' height='120' rx='30' fill='#3a4250' stroke='{INK}' stroke-width='7'/>"
            + "".join(f"<line x1='-22' y1='{-90 + i * 16}' x2='22' y2='{-90 + i * 16}' stroke='#8a93a0' stroke-width='4'/>" for i in range(5))
            + f"<circle cx='0' cy='-10' r='8' fill='#ff4a4a' opacity='{0.5 + 0.5 * math.sin(k * 40):.2f}'/></g></g>")


def polilla(x, y, s, t):
    a = 30 * math.sin(t * 22)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M0 0 Q-70 {-60 - a:.0f} -100 {-10 - a * 0.5:.0f} Q-70 30 0 10 Z' fill='#c9a46a' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M0 0 Q70 {-60 - a:.0f} 100 {-10 - a * 0.5:.0f} Q70 30 0 10 Z' fill='#d8b47a' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='-50' cy='-20' r='10' fill='#8a6a3e'/><circle cx='50' cy='-20' r='10' fill='#8a6a3e'/>"
            f"<ellipse cx='0' cy='10' rx='14' ry='40' fill='#9a7a4a' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-4 -26 Q-20 -60 -40 -66 M4 -26 Q20 -60 40 -66' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
            f"<circle cx='-7' cy='-18' r='5' fill='{INK}'/><circle cx='7' cy='-18' r='5' fill='{INK}'/></g>")


def esc_tomates(t, dur, m):
    seco = seg(t, m[1] - 0.3, m[1] + 2.5)
    s = [huerto(t, seco)]
    mustio = 0.75 * seco
    plantas = [(760, 860, 1.0, 0.0), (1180, 870, 0.92, 1.3)]
    for x, b, sc, f in plantas:
        s.append(tomatera(x, b, sc, t, mustio, f))
    s.append(microfono(1440, 640, seg(t, m[2] + 0.3, m[2] + 1.3)))
    # chasquidos: estallidos y ondas de ultrasonido (frase 3 en adelante)
    if t > m[3] - 0.2:
        for (dt_, p, u) in POPS:
            tp = m[3] + 0.3 + dt_ * 0.9
            k = (t - tp) / 0.9
            if 0 <= k < 1:
                x, b, sc, _ = plantas[p]
                px, py = x - 10 + 60 * (u - 0.5), b - (0.2 + 0.7 * u) * 470 * sc
                r1, r2 = 26 + 40 * ease(min(1, k * 3)), 12 + 18 * ease(min(1, k * 3))
                pts = " ".join(f"{px + (r1 if j % 2 == 0 else r2) * math.cos(j * math.pi / 6):.0f},{py + (r1 if j % 2 == 0 else r2) * math.sin(j * math.pi / 6):.0f}" for j in range(12))
                s.append(f"<polygon points='{pts}' fill='#ffffff' stroke='{INK}' stroke-width='5' opacity='{1 - k:.2f}'/>")
                for j in range(3):
                    rr = 40 + 160 * ((k + j * 0.25) % 1)
                    s.append(f"<path d='M{px + rr * math.cos(-0.7):.0f} {py + rr * math.sin(-0.7):.0f} A{rr:.0f} {rr:.0f} 0 0 1 {px + rr * math.cos(0.7):.0f} {py + rr * math.sin(0.7):.0f}' "
                             f"fill='none' stroke='#b57dff' stroke-width='9' stroke-linecap='round' opacity='{(1 - k) * 0.9:.2f}'/>")
    # polilla que quizá los oye (frase 4)
    po = seg(t, m[4] - 0.2, m[4] + 2.2)
    if po > 0:
        s.append(polilla(lerp(2050, 1500, po) + 30 * math.sin(t * 3), 470 + 30 * math.sin(t * 2.2), 0.9, t))
    entra = seg(t, 0, 2.5)
    vx = lerp(-160, 380, entra) + 16 * math.sin(t * 1.2)
    vy = 560 + 14 * math.sin(t * 2.0)
    s.append(vilano(vx, vy, 0.78, t, ang=8 * math.sin(t * 1.5), mira=(7, 0),
                    susto=seg(t, m[3] + 0.2, m[3] + 0.6) * (1 - seg(t, m[3] + 2.6, m[3] + 3.2))))
    return "".join(s)


# ================= capítulo 4: el váter de la selva =================
def bosque_nubes(t):
    s = [cielo("#cfeee6", "#5f9f7a", "cb")]
    for i in range(7):
        x = 80 + i * 300
        s.append(f"<path d='M{x - 30} 1080 L{x - 10} 200 L{x + 14} 200 L{x + 34} 1080 Z' fill='#8fbfa6' opacity='0.6'/>"
                 f"<ellipse cx='{x}' cy='{220 + 50 * (i % 2)}' rx='150' ry='90' fill='#9fd0b4' opacity='0.6'/>")
    for i in range(4):
        x = (t * 30 + i * 600) % 2600 - 400
        s.append(f"<ellipse cx='{x:.0f}' cy='{420 + 160 * (i % 2)}' rx='380' ry='70' fill='#ffffff' opacity='0.35'/>")
    # rama musgosa abajo
    s.append(f"<path d='M-20 900 Q600 840 1100 880 T1940 860 L1940 1080 L-20 1080 Z' fill='#7a5a3a' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(22):
        x = i * 92
        s.append(f"<ellipse cx='{x}' cy='{880 - 18 * math.sin(i * 1.3):.0f}' rx='60' ry='30' fill='{'#5fae4a' if i % 2 else '#4f9a3e'}' stroke='{INK}' stroke-width='5'/>")
    return "".join(s)


def nepente(x, y, s, t, brillo=0.0, ang=0.0):
    """Jarra de Nepenthes lowii: base abombada, cintura estrecha, boca muy ancha y tapa levantada hacia atrás."""
    lid_sw = 2 * math.sin(t * 1.1)
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            # tapa (detrás), con el néctar brillante en su cara de abajo
            f"<path d='M-150 -170 Q-250 {-330 + lid_sw:.0f} -190 -470 Q-80 -500 -40 -380 Q-50 -260 -80 -175 Z' fill='#8cab3e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-140 -200 Q-200 -330 -160 -440 Q-90 -450 -70 -370 Q-80 -270 -100 -200 Z' fill='#b0c860'/>"
            + "".join(f"<circle cx='{-150 + 18 * math.sin(i * 2.1):.0f}' cy='{-230 - i * 34}' r='{6 + 2 * (i % 2)}' fill='#ffffff' opacity='{0.65 + 0.3 * math.sin(t * 3 + i):.2f}'/>" for i in range(6))
            + "".join(f"<ellipse cx='{-120 + 30 * math.sin(i * 1.7):.0f}' cy='{-260 - i * 50}' rx='12' ry='8' fill='#8a2a2e' opacity='0.7'/>" for i in range(4))
            # cuerpo de la jarra
            + f"<path d='M-150 -150 Q-60 -110 -40 -20 Q-90 40 -80 130 Q-60 230 0 240 Q60 230 80 130 Q90 40 40 -20 Q60 -110 150 -150 Z' fill='#9fbb4a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            + "".join(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{rx * 0.7:.0f}' fill='#8a2a2e' opacity='0.75'/>" for cx, cy, rx in ((-30, 120, 22), (30, 170, 16), (-10, 40, 12), (60, -90, 14), (-70, -100, 12), (20, 80, 10)))
            + f"<path d='M-30 -10 Q-60 80 -40 190' fill='none' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='0.35'/>"
            # boca ancha con el borde (peristoma) rojo
            f"<ellipse cx='0' cy='-155' rx='152' ry='44' fill='#3a1a1e' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='0' cy='-155' rx='152' ry='44' fill='none' stroke='#b0303a' stroke-width='16'/>"
            + "".join(f"<line x1='{140 * math.cos(a):.0f}' y1='{-155 + 40 * math.sin(a):.0f}' x2='{160 * math.cos(a):.0f}' y2='{-155 + 48 * math.sin(a):.0f}' stroke='#6a1a20' stroke-width='4'/>" for a in np.linspace(0, 2 * math.pi, 28))
            + (f"<ellipse cx='0' cy='40' rx='170' ry='260' fill='#c8ff7a' opacity='{0.35 * brillo:.2f}'/>" if brillo > 0 else "")
            + "</g>")


def tupaya(x, y, s, t, lame=0.0, dirx=-1, andar=0.0):
    """Tupaya de montaña: parecida a una ardilla, con el hocico largo y puntiagudo y una cola larga."""
    lengua = 18 * max(0, math.sin(t * 9)) * lame
    pata = 14 * math.sin(t * 12) * andar
    parp = 0.15 if (t % 3.1) < 0.12 else 1
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"
            f"<path d='M-70 10 Q-170 30 -190 120 Q-200 170 -160 190' fill='none' stroke='{INK}' stroke-width='36' stroke-linecap='round'/>"
            f"<path d='M-70 10 Q-170 30 -190 120 Q-200 170 -160 190' fill='none' stroke='#7a4e2c' stroke-width='24' stroke-linecap='round'/>"
            f"<path d='M-40 40 l{-10 + pata:.0f} 50 M40 40 l{10 - pata:.0f} 50' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
            f"<path d='M-40 40 l{-10 + pata:.0f} 50 M40 40 l{10 - pata:.0f} 50' stroke='#8a5a35' stroke-width='8' stroke-linecap='round'/>"
            f"<ellipse cx='0' cy='0' rx='88' ry='52' fill='#8f5d36' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-50 30 Q0 54 60 30' fill='none' stroke='#d9b48a' stroke-width='14' stroke-linecap='round'/>"
            f"<path d='M60 -30 Q110 -70 150 -40 L215 -18 Q222 -10 212 -4 L150 10 Q100 20 70 10 Z' fill='#9a663c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<circle cx='215' cy='-11' r='8' fill='{INK}'/>"
            + (f"<path d='M212 0 q{12 + lengua:.0f} 4 {18 + lengua:.0f} -10' fill='none' stroke='#ff7a9a' stroke-width='8' stroke-linecap='round'/>" if lame > 0 else "")
            + f"<ellipse cx='92' cy='-62' rx='16' ry='20' fill='#9a663c' stroke='{INK}' stroke-width='6'/><ellipse cx='92' cy='-60' rx='8' ry='11' fill='#d98b7a'/>"
            f"<g transform='translate(128,-30) scale(1,{parp})'><circle r='13' fill='{INK}'/><circle cx='-4' cy='-4' r='4' fill='#fff'/></g></g>")


def esc_nepente(t, dur, m):
    s = [bosque_nubes(t)]
    NX, NY = 1150, 610
    crece = seg(t, m[4] + 0.5, m[4] + 3.0)
    brillo = seg(t, m[4], m[4] + 0.8) * (1 - seg(t, m[5] - 0.5, m[5] + 0.5))
    # liana con hoja y zarcillo que sostiene la jarra
    s.append(f"<path d='M1940 300 Q1600 260 1500 360' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M1940 300 Q1600 260 1500 360' fill='none' stroke='#6a8a3a' stroke-width='12' stroke-linecap='round'/>"
             f"<path d='M1500 360 Q1420 420 1360 520 Q1300 560 1340 480 Q1450 330 1500 360 Z' fill='#5fae4a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M1360 520 Q1330 700 1250 840 Q1180 890 {NX + 10} {NY + 240 * 1.0:.0f}' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
             f"<path d='M1360 520 Q1330 700 1250 840 Q1180 890 {NX + 10} {NY + 240 * 1.0:.0f}' fill='none' stroke='#7a9a3a' stroke-width='6' stroke-linecap='round'/>")
    if brillo > 0:   # el nitrógeno sube por el zarcillo hasta la hoja
        for i in range(6):
            k = ((t - m[4]) * 0.6 + i / 6) % 1
            px = lerp(NX + 10, 1360, k) + 60 * math.sin(math.pi * k)
            py = lerp(NY + 240, 520, k) + 200 * math.sin(math.pi * k)
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='14' fill='#c8ff7a' stroke='#ffffff' stroke-width='4' opacity='{brillo:.2f}'/>")
    if crece > 0:   # jarra nueva que crece
        s.append(nepente(1560, 560, 0.35 * crece, t, ang=-8))
    s.append(nepente(NX, NY, 1.0, t, brillo))
    # la tupaya llega (frase 2), lame (frase 2-3) y hace caca (frase 3)
    llega = seg(t, m[2] - 0.3, m[2] + 1.8)
    tx = lerp(2150, NX + 70, llega)
    ty = lerp(800, NY - 205, llega) - 60 * math.sin(math.pi * llega)
    pellets = []
    tc = m[3] + 1.4
    for i in range(3):
        tp = tc + i * 0.35
        k = (t - tp) / 0.5
        if 0 <= k <= 1:
            pellets.append(f"<ellipse cx='{tx + 95 + 6 * i:.0f}' cy='{ty + 20 + 60 * k * k:.0f}' rx='10' ry='7' fill='#5a3a20' stroke='{INK}' stroke-width='3' opacity='{1 - 0.6 * k:.2f}'/>")
    s.append("".join(pellets))
    if t > m[2] - 0.4:
        s.append(tupaya(tx, ty, 0.85, t, lame=seg(t, m[2] + 1.8, m[2] + 2.2), dirx=-1, andar=1 - llega))
    # Vilano mirando (y, en la frase 5, se congela de frío: llega la pista de la última parada)
    frio = seg(t, m[5] + 0.3, dur)
    vx = lerp(-160, 470, seg(t, 0, 2.5)) + 16 * math.sin(t * 1.2)
    vy = 520 + 14 * math.sin(t * 2.0)
    s.append(vilano(vx, vy, 0.78, t, ang=8 * math.sin(t * 1.5), mira=(8, 2),
                    susto=seg(t, tc - 0.2, tc + 0.2) * (1 - seg(t, tc + 1.6, tc + 2.2)) + frio,
                    feliz=seg(t, m[4] + 0.5, m[4] + 1.0) * (1 - frio)))
    s.append(destellos(NX, NY - 50, seg(t, m[4] + 0.2, m[4] + 1.6), 12, 300, "#e8ffb0"))
    if frio > 0:
        s.append(f"<defs><radialGradient id='hel' cx='0.5' cy='0.5' r='0.75'><stop offset='0.55' stop-color='#dff4ff' stop-opacity='0'/>"
                 f"<stop offset='1' stop-color='#dff4ff' stop-opacity='0.95'/></radialGradient></defs>"
                 f"<rect width='{W}' height='{H}' fill='url(#hel)' opacity='{frio:.2f}'/>")
        for x, y, r, v in COPOS[:30]:
            s.append(f"<circle cx='{x + 20 * math.sin(t + x):.0f}' cy='{(y + t * v) % H:.0f}' r='{r:.1f}' fill='#ffffff' opacity='{0.9 * frio:.2f}'/>")
    return "".join(s)


# ================= capítulo 5: la flor de la época de los mamuts =================
def mamut(x, y, s, t, andar=1.0):
    p = 10 * math.sin(t * 4) * andar
    pelo = "".join(f"<path d='M{-170 + i * 26} 60 l10 34 l12 -30' fill='#5a3520' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>" for i in range(12))
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"
            f"<path d='M-120 40 l{-p:.0f} 120 M120 40 l{p:.0f} 120' stroke='{INK}' stroke-width='56' stroke-linecap='round'/>"
            f"<path d='M-120 40 l{-p:.0f} 120 M120 40 l{p:.0f} 120' stroke='#6a3e22' stroke-width='40' stroke-linecap='round'/>"
            f"<path d='M-190 40 Q-210 -60 -120 -110 Q-20 -150 80 -150 Q170 -170 210 -80 Q230 0 180 70 L-180 80 Z' fill='#7a4a2a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"{pelo}"
            f"<path d='M-80 40 l{p:.0f} 120 M70 40 l{-p:.0f} 120' stroke='{INK}' stroke-width='60' stroke-linecap='round'/>"
            f"<path d='M-80 40 l{p:.0f} 120 M70 40 l{-p:.0f} 120' stroke='#7a4a2a' stroke-width='44' stroke-linecap='round'/>"
            f"<path d='M140 -150 Q200 -230 260 -170 Q300 -110 280 -40 Q300 60 290 140 Q285 170 262 150 Q262 60 240 10 Z' fill='#7a4a2a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M250 -20 Q340 30 330 -60 Q320 -100 300 -90' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M250 -20 Q340 30 330 -60 Q320 -100 300 -90' fill='none' stroke='#f4ead2' stroke-width='16' stroke-linecap='round'/>"
            f"<ellipse cx='190' cy='-110' rx='26' ry='32' fill='#6a3e22' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='240' cy='-120' r='9' fill='{INK}'/><path d='M-185 -20 q-30 20 -22 50' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round'/></g>")


def ardilla(x, y, s, t, fruto=True):
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"
            f"<path d='M-40 10 Q-90 -10 -80 -60 Q-70 -90 -50 -80' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M-40 10 Q-90 -10 -80 -60 Q-70 -90 -50 -80' fill='none' stroke='#b08050' stroke-width='16' stroke-linecap='round'/>"
            f"<ellipse cx='0' cy='0' rx='52' ry='34' fill='#c4925e' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='50' cy='-16' r='30' fill='#c4925e' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='44' cy='-44' r='9' fill='#c4925e' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='62' cy='-22' r='6' fill='{INK}'/><circle cx='80' cy='-10' r='5' fill='{INK}'/>"
            + (f"<ellipse cx='86' cy='8' rx='12' ry='9' fill='#9a8a4a' stroke='{INK}' stroke-width='4'/>" if fruto else "")
            + "</g>")


def flor_silene(x, y, s, k, t, fase=0.0):
    """Flor de Silene: cinco pétalos blancos con una muesca en la punta y cáliz verde en tubo."""
    if k <= 0:
        return ""
    sc = s * ease(k)
    pet = "".join(f"<path transform='rotate({a + 3 * math.sin(t * 2 + fase):.1f})' d='M0 0 C-18 -20 -22 -52 -12 -66 L0 -56 L12 -66 C22 -52 18 -20 0 0 Z' fill='#ffffff' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
                  for a in range(0, 360, 72))
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sc:.3f})'>"
            f"<circle r='70' fill='#fffbe0' opacity='0.35'/>{pet}"
            f"<circle r='12' fill='#d8e86a' stroke='{INK}' stroke-width='4'/></g>")


def esc_siberia(t, dur, m):
    lab = seg(t, m[3] - 0.4, m[3] + 0.2)
    s = []
    if lab < 1:
        pasado = 1 - seg(t, m[2] - 0.2, m[2] + 1.2)
        baja = seg(t, m[2], m[2] + 3.0)
        s.append(cielo(mix("#cfe6f5", "#f0d9a8", pasado), mix("#f4fbff", "#f8ecd0", pasado), "csi"))
        s.append(f"<path d='M-20 420 Q300 330 620 390 Q980 300 1320 380 Q1640 320 1940 380 L1940 440 L-20 440 Z' fill='{mix('#e8f2fa', '#d8c89a', pasado)}' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<path d='M1300 445 Q1500 410 1940 425 L1940 445 Z' fill='#6aa8d8' stroke='{INK}' stroke-width='5'/>")   # río Kolimá
        # capas de suelo helado (bajan cuando "el hielo los enterró")
        capas = ["#b08a5e", "#a27e56", "#94724e", "#866646", "#785a3e", "#6a4e36"]
        for i, c in enumerate(capas):
            y0 = 440 + i * 110 - 110 * 2 * (1 - baja) + 0
            s.append(f"<rect x='-10' y='{max(440, y0):.0f}' width='1940' height='{1100 - max(440, y0):.0f}' fill='{mix(c, '#8aa0b8', 0.3 * (1 - pasado))}'/>")
        for i in range(14):   # lentejas de hielo y piedras
            ix = (i * 173) % 1900; iy = 520 + (i * 97) % 500
            s.append(f"<ellipse cx='{ix}' cy='{iy}' rx='{40 + i % 3 * 16}' ry='12' fill='#cfeaff' opacity='{0.25 + 0.55 * (1 - pasado):.2f}'/>")
        s.append(f"<line x1='-10' y1='442' x2='1930' y2='442' stroke='{INK}' stroke-width='{LW}'/>")
        # madriguera con la despensa de frutos
        cy = lerp(650, 860, baja)
        s.append(f"<path d='M980 442 Q1000 {(442 + cy) / 2:.0f} 1080 {cy - 20:.0f}' fill='none' stroke='#2e2218' stroke-width='{lerp(56, 30, baja):.0f}' stroke-linecap='round' opacity='{1 - 0.7 * baja:.2f}'/>")
        s.append(f"<ellipse cx='1140' cy='{cy:.0f}' rx='120' ry='62' fill='#2e2218' stroke='{INK}' stroke-width='6'/>")
        for i in range(9):
            s.append(f"<ellipse cx='{1080 + (i % 5) * 28:.0f}' cy='{cy + 30 - (i // 5) * 20:.0f}' rx='13' ry='10' fill='#b0a060' stroke='{INK}' stroke-width='4'/>")
        if baja > 0:
            s.append(f"<ellipse cx='1140' cy='{cy:.0f}' rx='140' ry='80' fill='none' stroke='#dff4ff' stroke-width='10' stroke-dasharray='14 10' opacity='{baja:.2f}'/>")
            # flecha de profundidad
            s.append(f"<g opacity='{baja:.2f}'><line x1='1380' y1='460' x2='1380' y2='{cy - 10:.0f}' stroke='#ffffff' stroke-width='10' stroke-dasharray='20 14'/>"
                     f"<path d='M1355 {cy - 30:.0f} L1405 {cy - 30:.0f} L1380 {cy + 5:.0f} Z' fill='#ffffff' stroke='{INK}' stroke-width='5'/>"
                     f"<path d='M1355 480 L1405 480 L1380 445 Z' fill='#ffffff' stroke='{INK}' stroke-width='5'/></g>")
            for x, yy, r, v in COPOS:
                s.append(f"<circle cx='{x + 20 * math.sin(t + x):.0f}' cy='{(yy + t * v) % 440:.0f}' r='{r:.1f}' fill='#ffffff' opacity='{0.9 * baja:.2f}'/>")
        if pasado > 0.02:
            s.append(f"<g opacity='{pasado:.2f}'>")
            s.append(mamut(lerp(1250, 1600, seg(t, 0, m[2] + 1.0)), 280, 0.68, t))
            ent = seg(t, m[1], m[1] + 3.0)
            ax = lerp(960, 1110, ent); ay = lerp(470, cy - 10, ent)
            s.append(ardilla(ax, ay, 0.9, t, fruto=ent < 0.95))
            s.append("</g>")
        s.append(vilano(lerp(-160, 360, seg(t, 0, 2.5)) + 16 * math.sin(t * 1.2), 330 + 12 * math.sin(t * 2), 0.62, t,
                        ang=8 * math.sin(t * 1.5), mira=(6, 6), susto=0.6 * baja))
    if lab > 0:
        g = [f"<g opacity='{lab:.2f}'>", cielo("#e6f6ff", "#bfe0f2", "cl")]
        for i in range(12):   # azulejos
            g.append(f"<line x1='{i * 170}' y1='0' x2='{i * 170}' y2='760' stroke='#a8cde2' stroke-width='4'/>")
        for j in range(5):
            g.append(f"<line x1='0' y1='{j * 170}' x2='1920' y2='{j * 170}' stroke='#a8cde2' stroke-width='4'/>")
        g.append(f"<rect x='-10' y='760' width='1940' height='40' fill='#f2f2f2' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<rect x='-10' y='800' width='1940' height='290' fill='#8a9aa8' stroke='{INK}' stroke-width='{LW}'/>")
        # microscopio y gradilla con tubos
        g.append(f"<g transform='translate(1560,760)'><rect x='-90' y='-20' width='180' height='26' rx='10' fill='#3a4250' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M40 -20 Q80 -120 20 -230' fill='none' stroke='{INK}' stroke-width='34' stroke-linecap='round'/><path d='M40 -20 Q80 -120 20 -230' fill='none' stroke='#e8e8f0' stroke-width='22' stroke-linecap='round'/>"
                 f"<rect x='-40' y='-290' width='44' height='130' rx='10' fill='#e8e8f0' stroke='{INK}' stroke-width='6' transform='rotate(-20)'/>"
                 f"<rect x='-80' y='-90' width='130' height='16' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/></g>")
        for i, col in enumerate(("#7ad0ff", "#a8f08a", "#ffb0d8", "#ffe08a")):
            g.append(f"<rect x='{1740 + i * 40}' y='610' width='26' height='130' rx='13' fill='#ffffff' stroke='{INK}' stroke-width='5'/>"
                     f"<rect x='{1743 + i * 40}' y='670' width='20' height='66' rx='10' fill='{col}'/>")
        g.append(f"<rect x='1720' y='690' width='190' height='20' fill='#c98b52' stroke='{INK}' stroke-width='5'/>")
        # placa con el tejido que brota (frase 3) y maceta con la planta que crece y florece (frase 4)
        brota = seg(t, m[3] + 0.6, m[3] + 2.5)
        g.append(f"<ellipse cx='560' cy='748' rx='120' ry='24' fill='#e8f6ff' stroke='{INK}' stroke-width='6'/><ellipse cx='560' cy='742' rx='96' ry='14' fill='#f2e6a8'/>")
        for i in range(5):
            h = 50 * brota * (0.6 + 0.4 * (i % 2))
            g.append(f"<path d='M{520 + i * 20} 742 q{6 * math.sin(t + i):.0f} {-h / 2:.0f} 0 {-h:.0f}' fill='none' stroke='#4caf3e' stroke-width='6' stroke-linecap='round'/>")
        crece = seg(t, m[4] - 0.4, m[4] + 1.6)
        flor = [seg(t, m[4] + 0.7 + i * 0.35, m[4] + 1.3 + i * 0.35) for i in range(7)]
        PX = 1000
        g.append(f"<path d='M{PX - 110} 640 L{PX + 110} 640 L{PX + 85} 760 L{PX - 85} 760 Z' fill='#d9733a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<rect x='{PX - 125}' y='620' width='250' height='36' rx='8' fill='#e8854a' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<ellipse cx='{PX}' cy='624' rx='110' ry='12' fill='#5a3a22'/>")
        if crece > 0:
            g.append(f"<circle cx='{PX}' cy='420' r='{260 * flor[0]:.0f}' fill='#fff8c0' opacity='{0.35 * flor[0]:.2f}'/>")
            tallos = [(-80, 380), (-30, 300), (40, 330), (95, 400), (0, 250), (-120, 460), (130, 470)]
            for i, (dx, hy) in enumerate(tallos):
                ty_ = 624 - (624 - hy) * crece
                sw = 6 * math.sin(t * 1.4 + i)
                g.append(f"<path d='M{PX + dx * 0.3:.0f} 624 Q{PX + dx * 0.7:.0f} {(624 + ty_) / 2:.0f} {PX + dx + sw:.0f} {ty_:.0f}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                         f"<path d='M{PX + dx * 0.3:.0f} 624 Q{PX + dx * 0.7:.0f} {(624 + ty_) / 2:.0f} {PX + dx + sw:.0f} {ty_:.0f}' fill='none' stroke='#6aa84a' stroke-width='6' stroke-linecap='round'/>")
                ly = (624 + ty_) / 2 + 30
                g.append(f"<path transform='translate({PX + dx * 0.6:.0f},{ly:.0f}) rotate({-40 if dx < 0 else 220})' d='M0 0 Q30 -9 64 0 Q30 9 0 0 Z' fill='#6aa84a' stroke='{INK}' stroke-width='4'/>")
                g.append(f"<path d='M{PX + dx + sw - 10:.0f} {ty_ + 26:.0f} L{PX + dx + sw:.0f} {ty_ - 4:.0f} L{PX + dx + sw + 10:.0f} {ty_ + 26:.0f} Z' fill='#7ab05a' stroke='{INK}' stroke-width='4'/>")
                g.append(flor_silene(PX + dx + sw, ty_ - 6, 0.85, flor[i] * crece, t, i))
        g.append(destellos(PX, 400, seg(t, m[4] + 0.8, m[4] + 2.4), 14, 330, "#fff6a8"))
        g.append(vilano(lerp(330, 380, lab) + 16 * math.sin(t * 1.2), 470 + 14 * math.sin(t * 2), 0.78, t,
                        ang=8 * math.sin(t * 1.5), mira=(8, 0), feliz=seg(t, m[4] + 1.0, m[4] + 1.5),
                        guino=(m[5] + 1.0 < t < m[5] + 1.4) if len(m) > 5 else False))
        g.append("</g>")
        s.append("".join(g))
    if 0 < lab < 1:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{math.sin(math.pi * lab) * 0.9:.2f}'/>")
    return "".join(s)


# ================= despedida =================
def esc_final(t, dur, m):
    s = [prado(t, "#ff9a76", "#ffe2b0", (1460, 300), "#ffd166", "cf")]
    # Vilano baja y se posa; brota un diente de león nuevo
    baja = seg(t, 0, 3.0)
    posa = seg(t, m[3], m[3] + 1.6)
    vx = 360 + 16 * math.sin(t * 1.2) * (1 - posa)
    vy = lerp(260, 560, baja) + 14 * math.sin(t * 2) * (1 - posa) + lerp(0, 220, posa)
    brota = seg(t, m[3] + 1.4, m[3] + 3.4)
    if brota > 0:
        s.append(hojas_diente(600, 880, 1.0, brota))
        if brota > 0.6:
            s.append(flor_amarilla(600, lerp(880, 720, seg(t, m[3] + 2.2, m[3] + 3.6)), 1.1 * seg(t, m[3] + 2.2, m[3] + 3.2), t))
    s.append(vilano(vx, vy, lerp(0.85, 0.6, posa), t, ang=6 * math.sin(t * 1.6) * (1 - posa), guino=(m[2] + 0.4 < t < m[2] + 0.8),
                    feliz=0.8, mira=(6, 0)))
    s.append(destellos(600, 800, seg(t, m[3] + 1.4, m[3] + 3.0), 12, 200, "#ffffff"))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,560) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='560' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, 560, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, 560, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(1000, 575, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, 580, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1180, 560, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    return "".join(s)


CAPITULOS = [
    {"titulo": "Plantas que no te vas a creer", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que hay un árbol que dispara sus semillas más rápido que un coche en la autopista?",
                "Hoy verás las plantas más increíbles del mundo… y la última revivió tras treinta y dos mil años.",
                "Nos lleva Vilano, una semillita de diente de león.",
                "¡Suscríbete, y que sople el viento!"]},
    {"titulo": "1. El árbol dinamita", "escena": esc_dinamita, "tarjeta": "CAPÍTULO 1 · EL ÁRBOL DINAMITA",
     "frases": ["Primera parada: la selva tropical de América.",
                "Este árbol enorme tiene el tronco lleno de pinchos. Se llama jabillo, pero muchos lo llaman árbol dinamita.",
                "Sus frutos parecen calabacitas. Pero cuando se secan… ¡explotan con un estallido!",
                "Las semillas salen disparadas a más de ciento cincuenta kilómetros por hora.",
                "Y pueden caer a cuarenta y cinco metros del árbol. ¡Cuidado, Vilano!"],
     "grandes": {3: "+150 km/h", 4: "45 m"}},
    {"titulo": "2. La planta de las dos hojas", "escena": esc_welwitschia, "tarjeta": "CAPÍTULO 2 · SOLO DOS HOJAS",
     "frases": ["El viento nos lleva ahora al desierto del Namib, en África, uno de los lugares más secos del mundo.",
                "Aquí, entre las dunas, vive una planta muy rara: la welwitschia.",
                "Parece un montón de cintas enredadas, pero en realidad son solo dos hojas.",
                "Son las únicas que tendrá en toda su vida: nunca se le caen y no paran de crecer.",
                "Y su vida es larguísima: algunas pueden vivir más de mil quinientos años."],
     "grandes": {2: "2 HOJAS", 4: "+1.500 AÑOS"}},
    {"titulo": "3. Las tomateras que hacen ruido", "escena": esc_tomates, "tarjeta": "CAPÍTULO 3 · PLANTAS QUE HACEN RUIDO",
     "frases": ["Tercera parada: un huerto lleno de tomateras.",
                "Hace días que nadie las riega, y la tierra está seca.",
                "Unos científicos de Israel pusieron micrófonos especiales al lado de plantas como estas… y las oyeron.",
                "Cuando les falta agua, sueltan chasquidos, como palomitas: ¡unos treinta y cinco cada hora!",
                "Nosotros no podemos oírlos, porque son ultrasonidos, pero algunos animales quizá sí."],
     "grandes": {3: "35 POR HORA"}},
    {"titulo": "4. El váter de la selva", "escena": esc_nepente, "tarjeta": "CAPÍTULO 4 · UN VÁTER EN LA SELVA",
     "frases": ["Ahora volamos a las montañas de Borneo, entre nubes y musgo.",
                "Esta planta carnívora tiene unas jarras enormes con tapa, y se llama nepentes.",
                "Pero mira quién llega: una tupaya, un animalito parecido a una ardilla, que viene a lamer el néctar dulce de la tapa.",
                "Y mientras come… ¡hace caca dentro de la jarra! Es su váter.",
                "Para la planta es un regalo: de esa caca saca más de la mitad del nitrógeno que necesita, y a veces todo.",
                "Pero la última parada es la más increíble de todas… y está enterrada en el hielo."],
     "grandes": {3: "¡SU VÁTER!"}},
    {"titulo": "5. La flor de la época de los mamuts", "escena": esc_siberia, "tarjeta": "CAPÍTULO 5 · 32.000 AÑOS EN EL HIELO",
     "frases": ["Última parada: Siberia, junto al río Kolimá, donde el suelo está helado todo el año.",
                "Hace unos treinta y dos mil años, en la época de los mamuts, una ardilla guardó frutos de una florecilla en su madriguera.",
                "El hielo los enterró, y allí se quedaron, a treinta y ocho metros de profundidad y a siete grados bajo cero.",
                "Unos científicos rusos sacaron células de esos frutos y las cultivaron en el laboratorio.",
                "¡Y la planta volvió a crecer! Dio flores blancas, y hasta semillas nuevas.",
                "Una flor de la época de los mamuts… ¡viva otra vez!"],
     "grandes": {1: "32.000 AÑOS", 2: "38 m", 4: "¡VIVA!"}},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por las plantas más increíbles del planeta.",
                "Si te ha sorprendido, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ninguna aventura: cada día, una historia nueva llena de curiosidades.",
                "Vilano ya ha encontrado un buen sitio para echar raíces.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
