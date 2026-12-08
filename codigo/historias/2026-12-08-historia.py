"""Episodio: "Viaje por el arrecife de coral" con Burbu, el submarino del canal.

Datos (verificados el 08-12-2026):
- Los peces loro muerden el coral con su pico y unos dientes extra de la garganta (mandíbulas faríngeas)
  muelen lo que no digieren hasta dejarlo en granitos que expulsan como arena; en el Caribe y Hawái se estima
  que hasta el 70 % de la arena de playa ha pasado por la tripa de un pez loro (Natural History Museum de
  Londres «Parrotfish and sand»; Oceana 2017).
- El pulpo mimético (Thaumoctopus mimicus), descubierto en 1998 frente a Sulawesi (Indonesia), se disfraza de
  pez león, de lenguado y de serpiente marina (entierra seis brazos y saca dos a rayas) (Norman, Finn y
  Tregenza, Proc. R. Soc. B 2001; Science News 29-08-2001; National Geographic «Mimic octopus»).
- El pez limpiador (lábrido limpiador, Labroides dimidiatus) quita parásitos a peces grandes en «estaciones de
  limpieza». Kohda y su equipo (Universidad de la Ciudad de Osaka) le marcaron la garganta con una mancha
  marrón y, solo con un espejo delante, los peces se frotaban la garganta contra el fondo; con marca
  transparente o sin espejo, no (PLOS Biology 2019; National Geographic 2019). Hay científicos que discuten
  si eso prueba que se reconoce.
- La Gran Barrera de Coral (Australia) mide unos 2.300 km, está formada por casi 3.000 arrecifes, se ve desde
  el espacio y es la mayor estructura construida por seres vivos (NOAA Ocean Service «The Great Barrier Reef
  is the largest living structure on Earth»; Guinness World Records «Largest marine animal structure»).
- Desove masivo del coral: unas noches después de la luna llena de octubre, noviembre o diciembre, los corales
  sueltan a la vez millones de paquetitos de huevos y esperma que suben como una nevada; lo sincronizan la
  temperatura del agua y la luna; ocurre una vez al año (GBRMPA «Coral spawning 101»; AIMS 06-11-2017).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-08-historia"
TITULO = "Viaje por el arrecife de coral"
VOZ = "em_alex"
VELOCIDAD = 0.95
MUSICA = 64

W, H = 1920, 1080
rng = np.random.default_rng(1208)
NIEVE = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 4), rng.uniform(6, 18)) for _ in range(45)]
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 600), rng.uniform(1.5, 3.8), rng.uniform(0, 6.3)) for _ in range(90)]
# paquetitos del desove: (x de salida, retraso, velocidad, tamaño, color, fase)
COL_DESOVE = ["#ff8fb3", "#ffb36b", "#ffd2e0", "#ff9e7a", "#ffc4d6"]
DESOVE = [(rng.uniform(60, 1860), rng.uniform(0, 14), rng.uniform(55, 120), rng.uniform(5, 11),
           COL_DESOVE[int(rng.integers(0, 5))], rng.uniform(0, 6.3)) for _ in range(330)]
GRANOS = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(2.5, 5.5)) for _ in range(70)]
ARRECIFES = [(rng.uniform(0, 1), rng.uniform(-1, 1), rng.uniform(14, 46), rng.uniform(6, 16), rng.uniform(-20, 20)) for _ in range(120)]


# ================= piezas comunes =================
def agua(p, t, rayos=True, idg="ag"):
    """Fondo de mar tropical. p = profundidad de 0 (superficie) a 1 (abismo)."""
    top = mix(mix("#4fd6e8", "#0d6aa8", clamp(p * 2)), "#030b1c", clamp((p - 0.5) * 2))
    bot = mix(mix("#17a0c8", "#073f70", clamp(p * 2)), "#01040c", clamp((p - 0.5) * 2))
    s = [f"<defs><linearGradient id='{idg}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='1' stop-color='{bot}'/></linearGradient>"
         f"<linearGradient id='{idg}r' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff' stop-opacity='0.4'/>"
         "<stop offset='1' stop-color='#fff' stop-opacity='0'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#{idg})'/>"]
    if rayos and p < 0.6:
        a = clamp(1 - p / 0.6)
        for i in range(6):
            x = 150 + i * 330 + 60 * math.sin(t * 0.4 + i)
            s.append(f"<path d='M{x - 40:.0f} 0 L{x + 60:.0f} 0 L{x + 260:.0f} {H} L{x + 60:.0f} {H} Z' fill='url(#{idg}r)' "
                     f"opacity='{a * (0.45 + 0.3 * math.sin(t * 0.7 + i * 2)):.2f}'/>")
    for x, y, r, v in NIEVE:
        yy = (y + t * v) % H
        s.append(f"<circle cx='{x + 12 * math.sin(t * 0.5 + x):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#e8f6ff' opacity='{0.12 + 0.3 * p:.2f}'/>")
    return "".join(s)


def suelo_arena(col="#f1dca4", y0=860):
    return (f"<path d='M0 {y0} Q240 {y0 - 30} 480 {y0 - 6} T960 {y0 - 10} T1440 {y0 + 4} T1920 {y0 - 12} L1920 1080 L0 1080 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M0 {y0 + 95} Q300 {y0 + 70} 640 {y0 + 90} T1280 {y0 + 82} T1920 {y0 + 95} L1920 1080 L0 1080 Z' fill='{mix(col, '#8a6a3a', 0.25)}'/>"
            + "".join(f"<path d='M{120 + i * 260} {y0 + 40 + (i % 3) * 14} q24 -10 48 0' fill='none' stroke='{mix(col, '#8a6a3a', 0.35)}' stroke-width='6' stroke-linecap='round'/>" for i in range(7)))


def rama(x, base, s, col, t, fase=0.0):
    """Coral ramificado (cuerno de ciervo): ramas gruesas con punta clara."""
    sw = 4 * math.sin(t * 0.8 + fase)
    ramas = [((0, 0), (0, -120)), ((0, -60), (-60, -150)), ((0, -60), (55, -140)), ((0, -110), (-25, -190)),
             ((0, -110), (30, -200)), ((-45, -125), (-95, -175)), ((40, -120), (90, -185))]
    out = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"]
    for capa, ancho in ((INK, 34), (col, 22)):
        for (a, b) in ramas:
            out.append(f"<line x1='{a[0] + sw * a[1] / -200:.1f}' y1='{a[1]}' x2='{b[0] + sw * b[1] / -200:.1f}' y2='{b[1]}' "
                       f"stroke='{capa}' stroke-width='{ancho}' stroke-linecap='round'/>")
    for (a, b) in ramas[1:]:
        out.append(f"<circle cx='{b[0] + sw * b[1] / -200:.1f}' cy='{b[1]}' r='7' fill='{mix(col, '#ffffff', 0.55)}'/>")
    out.append("</g>")
    return "".join(out)


def cerebro(x, base, s, col):
    """Coral cerebro: cúpula con surcos ondulados."""
    sur = mix(col, "#000000", 0.25)
    return (f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"
            f"<path d='M-130 0 Q-130 -125 0 -125 Q130 -125 130 0 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            + "".join(f"<path d='M{-105 + k * 8} {-18 - k * 22} q25 -18 50 0 t50 0 t50 0 t50 0' fill='none' stroke='{sur}' stroke-width='7' stroke-linecap='round' "
                      f"transform='scale({1 - k * 0.17:.2f},1)'/>" for k in range(5))
            + "</g>")


def abanico(x, base, s, col, t, fase=0.0):
    """Gorgonia (abanico de mar) que se balancea."""
    a = 5 * math.sin(t * 0.9 + fase)
    red = "".join(f"<path d='M0 -20 L{math.cos(math.radians(-160 + i * 20)) * 150:.0f} {-20 + math.sin(math.radians(-160 + i * 20)) * 150:.0f}' "
                  f"stroke='{mix(col, '#000000', 0.2)}' stroke-width='6'/>" for i in range(8))
    arcos = "".join(f"<path d='M{-r * 0.94:.0f} {-20 - r * 0.34:.0f} A{r} {r} 0 0 1 {r * 0.94:.0f} {-20 - r * 0.34:.0f}' fill='none' "
                    f"stroke='{mix(col, '#000000', 0.2)}' stroke-width='5'/>" for r in (60, 100, 135))
    return (f"<g transform='translate({x:.0f},{base:.0f}) rotate({a:.1f}) scale({s:.2f})'>"
            f"<path d='M-150 -60 A160 160 0 0 1 150 -60 L0 -20 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"{red}{arcos}<rect x='-9' y='-22' width='18' height='24' fill='{mix(col, '#000000', 0.3)}' stroke='{INK}' stroke-width='6'/></g>")


def esponja(x, base, s, col):
    tubos = [(-38, 150), (0, 200), (40, 130)]
    out = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"]
    for dx, h in tubos:
        out.append(f"<rect x='{dx - 22}' y='{-h}' width='44' height='{h}' rx='20' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
                   f"<ellipse cx='{dx}' cy='{-h + 10}' rx='13' ry='7' fill='{mix(col, '#000000', 0.45)}'/>")
    out.append("</g>")
    return "".join(out)


def alga(x, base, alto, t, col="#4cbf5a", fase=0.0):
    pts = []
    for k in range(9):
        u = k / 8
        pts.append((x + 22 * math.sin(t * 1.4 + u * 4 + fase) * u, base - alto * u))
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{col}' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>")


def arrecife(t, oscuro=0.0, lados_solo=False):
    """Fila de corales de colores sobre la arena (colores que se apagan de noche con `oscuro`)."""
    def c(col):
        return mix(col, "#1a2440", oscuro * 0.6)
    s = [f"<g opacity='0.55'>"
         f"<path d='M0 760 Q120 690 240 740 Q330 650 460 730 Q600 680 720 745 Q860 700 980 750 Q1120 680 1260 740 Q1400 690 1540 745 Q1680 670 1800 735 L1920 720 L1920 900 L0 900 Z' fill='{mix('#2f7fae', '#0d1d38', oscuro)}'/></g>",
         suelo_arena(mix("#f1dca4", "#2b3350", oscuro * 0.8))]
    piezas = [lambda: rama(120, 880, 1.0, c("#ff7a8a"), t, 0.3), lambda: cerebro(330, 885, 0.9, c("#c9d84a")),
              lambda: abanico(520, 885, 1.0, c("#b05ae0"), t, 1.2), lambda: esponja(1450, 885, 0.9, c("#ffb43a")),
              lambda: rama(1640, 885, 1.05, c("#4fc3f7"), t, 2.0), lambda: cerebro(1820, 885, 0.85, c("#ff9e5e")),
              lambda: alga(700, 885, 160, t, c("#4cbf5a")), lambda: alga(735, 885, 120, t, c("#3aa84a"), 1.5),
              lambda: alga(1310, 885, 150, t, c("#4cbf5a"), 0.7)]
    if not lados_solo:
        piezas += [lambda: cerebro(960, 890, 0.75, c("#f6a6c8")), lambda: rama(1120, 885, 0.8, c("#ffd23f"), t, 0.9)]
    for p in piezas:
        s.append(p())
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


def submarino(x, y, s, t, luz=0.0, ang=0.0, guino=False, ojos=1.0):
    """Burbu: submarino naranja con un gran ojo de buey por ojo, periscopio y hélice."""
    parp = 0.12 if (t % 3.7) < 0.13 or guino else 1.0
    helice = abs(math.sin(t * 18))
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if luz > 0.01:
        g.append("<defs><linearGradient id='haz' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.85'/>"
                 "<stop offset='1' stop-color='#fff6c8' stop-opacity='0'/></linearGradient></defs>"
                 f"<path d='M175 22 L760 -170 L760 230 Z' fill='url(#haz)' opacity='{luz:.2f}'/>")
    g.append(f"<ellipse cx='0' cy='95' rx='150' ry='14' fill='#000' opacity='0.12'/>")
    g.append(f"<path d='M-150 -10 L-215 -62 L-205 0 L-215 62 L-150 10 Z' fill='#f06a28' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-236' y='-6' width='26' height='12' rx='4' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='-240' cy='0' rx='10' ry='{8 + 42 * helice:.0f}' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M10 -78 L10 -150 L48 -150' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<path d='M10 -78 L10 -150 L48 -150' fill='none' stroke='#c9ced6' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<rect x='-70' y='-112' width='110' height='58' rx='20' fill='#ffa95e' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-170' y='-72' width='350' height='150' rx='75' fill='#ff8a3d' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-150 40 Q10 70 165 40' fill='none' stroke='#e0662a' stroke-width='14' stroke-linecap='round'/>")
    for rx in (-120, -80, -40):
        g.append(f"<circle cx='{rx}' cy='-20' r='13' fill='#cdeeff' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle cx='88' cy='-6' r='50' fill='#e9f7ff' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='88' cy='-6' r='40' fill='none' stroke='#9aa3ad' stroke-width='5'/>")
    g.append(f"<g transform='translate(98,-4) scale({ojos:.2f},{parp * ojos:.2f})'><circle r='22' fill='#1e2a38'/><circle cx='-7' cy='-8' r='8' fill='#fff'/></g>")
    g.append(f"<path d='M70 48 Q92 62 116 48' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='172' cy='22' r='15' fill='{mix('#8a8f96', '#fff3a8', luz)}' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    return "".join(g)


def pez(x, y, s, t, color, aleta=None, ojo=True, dirx=1, op=1.0):
    aleta = aleta or mix(color, "#000000", 0.25)
    c = 18 * math.sin(t * 9)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})' opacity='{op:.2f}'>"
            f"<path d='M-70 0 L-120 {-40 + c:.0f} L-112 0 L-120 {40 + c:.0f} Z' fill='{aleta}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-20 -38 L5 -62 L25 -36 Z' fill='{aleta}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='0' rx='80' ry='42' fill='{color}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-10 -30 Q8 0 -10 30' fill='none' stroke='{aleta}' stroke-width='7'/>"
            + (f"<circle cx='45' cy='-10' r='13' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='49' cy='-10' r='6' fill='{INK}'/>" if ojo else "")
            + f"<path d='M62 14 Q70 18 76 12' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")


def banco(t, y, dirx=1, n=6, col="#ffd23f", vel=90, fase=0.0, s=0.35):
    out = []
    for i in range(n):
        x = ((t * vel + i * 95 + fase * 400) % 2400) - 240
        if dirx < 0:
            x = W - x
        out.append(pez(x, y + 26 * math.sin(i * 1.9 + t * 1.3), s, t + i, col, dirx=dirx))
    return "".join(out)


def destellos(cx, cy, k, n=10, r=220, col="#fff6a8"):
    if k <= 0:
        return ""
    s = []
    for i in range(n):
        a = i / n * 2 * math.pi
        d = r * (0.4 + 0.6 * k)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        e = 18 * (1 - k) + 6
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def luna(cx, cy, r, brillo=1.0):
    return (f"<circle cx='{cx}' cy='{cy}' r='{r * 2.6:.0f}' fill='#fff8d8' opacity='{0.10 * brillo:.2f}'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{r * 1.6:.0f}' fill='#fff8d8' opacity='{0.16 * brillo:.2f}'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#fff6d0' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='{cx - r * 0.3:.0f}' cy='{cy - r * 0.2:.0f}' r='{r * 0.2:.0f}' fill='#ece0b4'/>"
            f"<circle cx='{cx + r * 0.35:.0f}' cy='{cy + r * 0.3:.0f}' r='{r * 0.14:.0f}' fill='#ece0b4'/>")


def desove(t, t0, k=1.0, ymin=150, nmax=330):
    """Paquetitos rosas que suben desde los corales desde el segundo t0."""
    out = []
    for i, (x, ret, v, r, col, f) in enumerate(DESOVE[:nmax]):
        ts = t0 + ret * 0.55
        if t < ts:
            continue
        y = 880 - (t - ts) * v
        if y < ymin:
            continue
        a = min(1.0, (t - ts) * 2) * k * clamp((y - ymin) / 120)
        xx = x + 18 * math.sin(t * 1.6 + f)
        out.append(f"<circle cx='{xx:.0f}' cy='{y:.0f}' r='{r * 1.9:.1f}' fill='{col}' opacity='{0.18 * a:.2f}'/>"
                   f"<circle cx='{xx:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='{col}' stroke='#fff' stroke-width='2' opacity='{a:.2f}'/>")
    return "".join(out)


# ================= capítulo 0: gancho =================
def corales_noche(t, k=1.0):
    s = [suelo_arena("#2b3350")]
    for p in (rama(160, 880, 1.0, "#c25a7a", t), cerebro(420, 885, 0.9, "#7a8a4a"), rama(700, 885, 0.9, "#a0587e", t, 1.0),
              cerebro(980, 890, 0.85, "#9a6a8a"), rama(1240, 885, 1.05, "#c0607a", t, 2.0), cerebro(1500, 885, 0.9, "#8a6a5a"),
              rama(1760, 885, 1.0, "#b0587e", t, 0.5)):
        s.append(p)
    return "".join(s)


def noche_mar(t, idg="noc"):
    return (f"<defs><linearGradient id='{idg}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#123a6e'/>"
            f"<stop offset='1' stop-color='#040c22'/></linearGradient>"
            f"<radialGradient id='{idg}l'><stop offset='0' stop-color='#cfe6ff' stop-opacity='0.35'/><stop offset='1' stop-color='#cfe6ff' stop-opacity='0'/></radialGradient></defs>"
            f"<rect width='{W}' height='{H}' fill='url(#{idg})'/>"
            f"<ellipse cx='{1250 + 30 * math.sin(t * 0.4):.0f}' cy='120' rx='520' ry='300' fill='url(#{idg}l)'/>"
            + "".join(f"<path d='M{1050 + i * 70 + 20 * math.sin(t + i):.0f} 40 l{30 + i * 10} 600' stroke='#dceaff' stroke-width='{18 - i * 2}' opacity='{0.06 + 0.03 * math.sin(t * 1.3 + i):.2f}'/>" for i in range(6)))


def esc_intro(t, dur, m):
    cambio = seg(t, m[1] - 0.5, m[1] + 0.3)
    s = []
    # cielo, sol, isla y mar (de día)
    s.append("<defs><linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#5fc8ff'/>"
             "<stop offset='1' stop-color='#d8f6ff'/></linearGradient>"
             "<linearGradient id='mar' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2fd0d8'/>"
             "<stop offset='1' stop-color='#0b78b0'/></linearGradient>"
             "<radialGradient id='sol'><stop offset='0' stop-color='#fff8c8'/><stop offset='1' stop-color='#ffd85a' stop-opacity='0'/></radialGradient></defs>")
    s.append(f"<rect width='{W}' height='{H}' fill='url(#cielo)'/>")
    s.append("<circle cx='1300' cy='250' r='190' fill='url(#sol)'/>")
    s.append(f"<circle cx='1300' cy='250' r='78' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (cx, cy, sc) in enumerate([(300, 210, 1.2), (900, 160, 0.9), (1650, 330, 0.8)]):
        dx = t * 16 * (1 + i * 0.3)
        s.append(f"<g transform='translate({(cx + dx) % 2300 - 300:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # isla con palmera
    s.append(f"<path d='M1380 548 Q1520 470 1700 478 Q1820 486 1900 548 Z' fill='#f4dc9c' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M1640 500 Q1620 410 1660 330' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
             f"<path d='M1640 500 Q1620 410 1660 330' fill='none' stroke='#a8743a' stroke-width='14' stroke-linecap='round'/>")
    for k, a in enumerate((-170, -130, -60, -20, 20)):
        sw = 6 * math.sin(t * 1.5 + k)
        r = math.radians(a + sw)
        ex, ey = 1660 + 120 * math.cos(r), 330 + 120 * math.sin(r) + 40
        s.append(f"<path d='M1660 330 Q{1660 + 70 * math.cos(r):.0f} {330 + 70 * math.sin(r) - 30:.0f} {ex:.0f} {ey:.0f} Q{1660 + 50 * math.cos(r):.0f} {330 + 50 * math.sin(r):.0f} 1660 330 Z' "
                 f"fill='#3bb04a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<circle cx='1650' cy='342' r='12' fill='#7a4a20' stroke='{INK}' stroke-width='4'/><circle cx='1672' cy='344' r='12' fill='#7a4a20' stroke='{INK}' stroke-width='4'/>")
    # Burbu: entra, flota y se sumerge con "¡Allá vamos!"
    entra = seg(t, m[1] - 0.4, m[1] + 2.4)
    baja = seg(t, m[3] + 1.0, dur + 0.4)
    x = lerp(-300, 820, entra) + lerp(0, 140, baja)
    y = 520 + 10 * math.sin(t * 2.2) + lerp(0, 560, baja)
    ang = 5 * math.sin(t * 1.8) + lerp(0, 18, baja)
    s.append(submarino(x, y, 0.95, t, ang=ang, guino=(m[2] + 1.2 < t < m[2] + 1.6)))
    ola = "".join(f"Q{60 + i * 120:.0f} {540 + 14 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 545 " for i in range(17))
    s.append(f"<path d='M0 545 {ola} L1920 1080 L0 1080 Z' fill='url(#mar)' fill-opacity='0.9' stroke='{INK}' stroke-width='{LW}'/>")
    # corales que se ven a través del agua clara
    s.append(f"<g opacity='0.45'>{rama(260, 1000, 1.0, '#ff7a8a', t)}{cerebro(560, 1010, 0.9, '#c9d84a')}"
             f"{abanico(1180, 1010, 1.0, '#b05ae0', t)}{rama(1500, 1005, 0.9, '#ffd23f', t, 1)}</g>")
    for i in range(8):
        sx = (i * 260 + t * 40) % 2000 - 40
        s.append(f"<path d='M{sx:.0f} {640 + i * 45 % 260:.0f} q30 -12 60 0' fill='none' stroke='#d8fbff' stroke-width='6' stroke-linecap='round' opacity='0.7'/>")
    if baja > 0:
        s.append(burbujas(t, x - 100, y + 40, 10, 380, 1.3))
    dia = "".join(s)
    if cambio >= 1:
        return dia
    # gancho: la noche en que el mar "nieva hacia arriba" (desde el fotograma 0)
    noche = (noche_mar(t) + luna(1250, 120, 55) + desove(t + 9, 0, 1.0, 60) + corales_noche(t)
             + submarino(330 + 20 * math.sin(t * 0.7), 520, 0.6, t, ojos=1.15))
    if cambio <= 0:
        return noche
    return dia + f"<g opacity='{1 - cambio:.2f}'>{noche}</g>"


# ================= capítulo 1: pez loro =================
def pez_loro(x, y, s, t, dirx=1, boca=0.0, op=1.0):
    """Pez loro: cuerpo verde azulado con escamas, pico blanco-turquesa, manchas rosas y cola en media luna."""
    c = 10 * math.sin(t * 6)
    parp = 0.15 if (t % 3.1) < 0.12 else 1
    esc = "".join(f"<path d='M{-80 + i * 34} {-30 + j * 30} q14 14 0 28' fill='none' stroke='#1d9c86' stroke-width='5' stroke-linecap='round'/>"
                  for i in range(5) for j in range(3))
    ab = 10 * boca
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})' opacity='{op:.2f}'>"
            f"<path d='M-140 0 Q-175 {-60 + c:.0f} -205 {-75 + c:.0f} Q-185 0 -205 {75 + c:.0f} Q-175 {60 + c:.0f} -140 0 Z' fill='#ff7eb6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-80 -62 Q-10 -110 70 -66 L60 -50 Q-10 -78 -80 -50 Z' fill='#ff7eb6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-150 0 Q-140 -78 10 -78 Q120 -76 150 -10 Q160 10 140 30 Q100 78 0 78 Q-140 78 -150 0 Z' fill='#33c9ad' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"{esc}"
            f"<path d='M60 -66 Q130 -60 150 -10 Q160 10 140 30 Q110 60 70 60 Q100 0 60 -66 Z' fill='#5fe0c4'/>"
            f"<path d='M78 -40 q20 10 40 0 M86 30 q20 -4 34 6' fill='none' stroke='#ff7eb6' stroke-width='8' stroke-linecap='round'/>"
            f"<path d='M-20 30 Q0 60 30 40' fill='#ff9ecb' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            # pico (dientes soldados)
            f"<path d='M142 -16 Q178 {-14 - ab:.0f} 182 {2 - ab:.0f} L146 {4 - ab * 0.4:.0f} Z' fill='#e6fffa' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M146 8 L182 {8 + ab:.0f} Q176 {24 + ab:.0f} 142 24 Z' fill='#c4f5ea' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<g transform='translate(104,-26) scale(1,{parp})'><circle r='17' fill='#ffd23f' stroke='{INK}' stroke-width='5'/><circle cx='3' r='9' fill='{INK}'/><circle cx='0' cy='-4' r='3' fill='#fff'/></g>"
            f"<path d='M-150 0 Q-140 -78 10 -78 Q120 -76 150 -10 Q160 10 140 30 Q100 78 0 78 Q-140 78 -150 0 Z' fill='none' stroke='{INK}' stroke-width='{LW}'/></g>")


def nube_arena(cx, cy, k, t, dirx=-1):
    out = []
    for i, (u, v, r) in enumerate(GRANOS):
        if v > k:
            continue
        e = k - v
        x = cx + dirx * (e * 200 + 60 * u) + 30 * math.sin(t * 2 + i)
        y = cy + u * 120 * e + e * e * 200
        out.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * 1.7:.1f}' fill='#fff8e6' stroke='#d9c48a' stroke-width='2' opacity='{clamp(1.4 - e):.2f}'/>")
    return "".join(out)


def esc_loro(t, dur, m):
    s = [agua(0.15, t), arrecife(t, lados_solo=True)]
    s.append(cerebro(980, 885, 1.25, "#f6a6c8"))
    s.append(rama(820, 885, 0.9, "#ffd23f", t, 0.9))
    s.append(banco(t, 300, 1, 5, "#ffd23f", 70))
    # Burbu entra por la izquierda
    bx = lerp(-300, 360, seg(t, 0, 2.6)); by = 430 + 14 * math.sin(t * 1.1)
    s.append(submarino(bx, by, 0.66, t))
    # pez loro mordisqueando el coral (frases 1-3), luego nube de arena (4) y "7 de cada 10" (5)
    sale = seg(t, m[4] - 0.4, m[4] + 1.0)
    mord = (math.sin(t * 9) * 0.5 + 0.5) * (1 - sale)
    px = lerp(1220, 1260, mord) + lerp(0, 60, sale) - lerp(0, 160, seg(t, m[5], m[5] + 2))
    py = 690 + 8 * math.sin(t * 2) - lerp(0, 230, sale)
    zz = 1 + 0.18 * seg(t, m[2], m[2] + 1.0) * (1 - seg(t, m[3] + 1.5, m[4]))
    loro = pez_loro(px, py, 1.0, t, dirx=-1, boca=mord)
    # trocitos de coral que saltan al morder
    if t > m[1] - 0.3 and sale < 1:
        for i in range(5):
            k = ((t * 1.6 + i / 5) % 1)
            s_ = f"<circle cx='{px - 190 - k * 60 * math.cos(i):.0f}' cy='{py - 10 - 50 * k * math.sin(i * 2) + 60 * k * k:.0f}' r='{6 - 3 * k:.1f}' fill='#ffd9e8' stroke='{INK}' stroke-width='2' opacity='{(1 - k) * (1 - sale):.2f}'/>"
            loro += s_
    if t > m[1] - 0.3 and sale < 1:
        fase = (t * 4.5) % 1
        if fase < 0.4:
            for i in range(4):
                a = math.radians(-60 + i * 40)
                loro += (f"<line x1='{px - 205 + 30 * math.cos(a):.0f}' y1='{py + 30 * math.sin(a):.0f}' x2='{px - 205 + 60 * math.cos(a):.0f}' "
                         f"y2='{py + 60 * math.sin(a):.0f}' stroke='#fff' stroke-width='6' stroke-linecap='round' opacity='{1 - fase / 0.4:.2f}'/>")
    s.append(f"<g transform='translate({px:.0f},{py:.0f}) scale({zz:.3f}) translate({-px:.0f},{-py:.0f})'>{loro}</g>")
    # lupa: los dientes de la garganta muelen el coral (frase 3)
    lu = seg(t, m[3] - 0.2, m[3] + 0.6) * (1 - seg(t, m[4] - 0.2, m[4] + 0.4))
    if lu > 0:
        lx, ly = 700, 430
        mv = 22 * math.sin(t * 7)
        sup = "".join(f"<path d='M{-120 + i * 40 + mv:.0f} -20 l20 30 l20 -30' fill='#fff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>" for i in range(6))
        inf = "".join(f"<path d='M{-120 + i * 40 - mv:.0f} 40 l20 -30 l20 30' fill='#fff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>" for i in range(6))
        caen = "".join(f"<circle cx='{-90 + (i * 37) % 180:.0f}' cy='{50 + ((t * 80 + i * 23) % 90):.0f}' r='4' fill='#fff8e6' stroke='#d9c48a' stroke-width='1.5'/>" for i in range(14))
        s.append(f"<line x1='{lx + 130}' y1='{ly + 60}' x2='{px - 120:.0f}' y2='{py + 10:.0f}' stroke='{INK}' stroke-width='8' opacity='{lu:.2f}'/>"
                 f"<g transform='translate({lx},{ly}) scale({0.6 + 0.4 * ease(lu):.2f})' opacity='{lu:.2f}'>"
                 f"<circle r='160' fill='#ffb3c9' stroke='{INK}' stroke-width='{LW + 3}'/>"
                 f"<rect x='-130' y='-50' width='260' height='60' rx='20' fill='#e07a9a' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='-130' y='30' width='260' height='60' rx='20' fill='#e07a9a' stroke='{INK}' stroke-width='6'/>"
                 f"{sup}{inf}<circle cx='{-30 + mv:.0f}' cy='10' r='14' fill='#ffd9e8' stroke='{INK}' stroke-width='4'/>{caen}"
                 f"<circle r='160' fill='none' stroke='#fff' stroke-width='6' opacity='0.5'/></g>")
    # nube de arena desde la cola (frase 4)
    if t > m[4] - 0.2:
        k = seg(t, m[4] - 0.2, m[4] + 3.0)
        s.append(nube_arena(px + 200, py, k * 1.3, t, dirx=1))
        s.append(destellos(px + 260, py + 60, seg(t, m[4] + 0.4, m[4] + 2.2), 10, 200, "#ffffff"))
    # 7 de cada 10 granos de arena (frase 5)
    g = seg(t, m[5] - 0.3, m[5] + 0.4)
    if g > 0:
        for i in range(10):
            a = seg(t, m[5] + i * 0.25, m[5] + i * 0.25 + 0.4)
            gx, gy = 510 + i * 100, 660
            es_loro = i < 7
            col = "#fff4d6" if es_loro else "#e8d6a8"
            borde = "#ff7eb6" if es_loro and a >= 1 else INK
            s.append(f"<g transform='translate({gx},{gy}) scale({0.4 + 0.6 * ease(a):.2f})' opacity='{a:.2f}'>"
                     + (f"<circle r='54' fill='#ff7eb6' opacity='0.35'/>" if es_loro else "")
                     + f"<path d='M-34 -20 Q-20 -40 10 -36 Q38 -28 36 4 Q30 34 0 36 Q-36 34 -38 6 Z' fill='{col}' stroke='{borde}' stroke-width='7'/>"
                     f"<circle cx='-8' cy='-8' r='6' fill='#fff'/></g>")
    return "".join(s)


# ================= capítulo 2: pulpo mimético =================
CREMA, MARRON = "#f2dcb3", "#7a4a2b"


def brazo(pts, w=20, op=1.0):
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    return (f"<g opacity='{op:.2f}'><path d='{d}' fill='none' stroke='{INK}' stroke-width='{w + 12}' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{CREMA}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{MARRON}' stroke-width='{w}' stroke-dasharray='16 16' stroke-linejoin='round'/></g>")


def ojos_pulpo(x, y, t, s=1.0, mira=0.0):
    parp = 0.15 if (t % 3.4) < 0.12 else 1
    out = []
    for dx in (-26, 26):
        out.append(f"<g transform='translate({x + dx * s:.0f},{y:.0f}) scale({s:.2f},{s * parp:.2f})'>"
                   f"<circle r='20' fill='#fff' stroke='{INK}' stroke-width='6'/><circle cx='{4 + mira * 6:.0f}' cy='2' r='10' fill='{INK}'/><circle cx='0' cy='-4' r='4' fill='#fff'/></g>")
    return "".join(out)


def cabeza_pulpo(x, y, t, s=1.0, ang=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"
            f"<path d='M-62 20 Q-80 -110 0 -130 Q80 -110 62 20 Q0 44 -62 20 Z' fill='{CREMA}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-56 -40 Q0 -20 56 -40 M-40 -90 Q0 -76 40 -90' fill='none' stroke='{MARRON}' stroke-width='14' stroke-linecap='round'/>"
            "</g>")


def pulpo(x, y, s, t, pose, op=1.0):
    """Pulpo mimético en sus poses: 'normal', 'leon' (brazos abiertos en abanico), 'serpiente', 'lenguado'."""
    if op <= 0.01:
        return ""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    if pose == "normal":
        for i in range(8):
            a = math.radians(30 + i * 120 / 7)
            pts = []
            for k in range(13):
                u = k / 12
                cur = 40 * math.sin(u * 3 + t * 2 + i) * u
                pts.append((math.cos(a) * 190 * u + cur * math.sin(a), 10 + math.sin(a) * 160 * u - cur * math.cos(a) * 0.4))
            g.append(brazo(pts, 18))
        g.append(cabeza_pulpo(0, 0, t))
        g.append(ojos_pulpo(0, 0, t))
    elif pose == "leon":
        for i in range(8):
            a = math.radians(-205 + i * 32 + 6 * math.sin(t * 2 + i))
            pts = [(math.cos(a) * 250 * k / 10 + 8 * math.sin(k + t * 3), math.sin(a) * 250 * k / 10) for k in range(11)]
            g.append(brazo(pts, 16))
        g.append(cabeza_pulpo(0, 30, t, 0.8, -90))
        g.append(ojos_pulpo(40, 18, t, 0.8))
    elif pose == "serpiente":
        for sgn in (-1, 1):
            pts = [(sgn * 26 * k, -10 - 6 * k + 26 * math.sin(k * 0.8 - t * 5 * sgn)) for k in range(14)]
            g.append(brazo(pts, 22))
        g.append(f"<ellipse cx='0' cy='4' rx='70' ry='24' fill='#3a2a1a' stroke='{INK}' stroke-width='7'/>")
        g.append(ojos_pulpo(0, -6, t, 0.7))
    elif pose == "lenguado":
        for i in range(8):
            pts = [(40 + k * 26, (i - 3.5) * 5 + 10 * math.sin(k * 0.9 - t * 7 + i * 0.3)) for k in range(10)]
            g.append(brazo(pts, 12))
        g.append(f"<ellipse cx='0' cy='0' rx='110' ry='38' fill='{CREMA}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M-70 -10 Q0 10 70 -10' fill='none' stroke='{MARRON}' stroke-width='12' stroke-linecap='round'/>")
        g.append(ojos_pulpo(-50, -24, t, 0.6, -0.5))
    g.append("</g>")
    return "".join(g)


def pez_leon(x, y, s, t, abre=1.0, op=1.0):
    """Pez león: cuerpo a rayas, largas espinas en la espalda y aletas en abanico."""
    if op <= 0.01:
        return ""
    out = [f"<g transform='translate({x:.1f},{y:.1f}) scale({-s:.3f},{s:.3f})' opacity='{op:.2f}'>",
           "<defs><clipPath id='clleon'><ellipse cx='0' cy='0' rx='120' ry='56'/></clipPath></defs>"]
    for i in range(9):   # aletas pectorales en abanico
        a = math.radians(lerp(110, 60 + i * 18, abre) + 4 * math.sin(t * 2 + i))
        ex, ey = -10 + 230 * math.cos(a) * -1, 20 + 230 * math.sin(a) * 0.9
        out.append(f"<line x1='20' y1='20' x2='{ex:.0f}' y2='{ey:.0f}' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
                   f"<line x1='20' y1='20' x2='{ex:.0f}' y2='{ey:.0f}' stroke='#fff2e6' stroke-width='9' stroke-linecap='round'/>"
                   f"<line x1='20' y1='20' x2='{ex:.0f}' y2='{ey:.0f}' stroke='#c0432c' stroke-width='9' stroke-dasharray='14 14'/>")
    for i in range(7):   # espinas dorsales
        bx = -60 + i * 22
        out.append(f"<line x1='{bx}' y1='-40' x2='{bx - 20 + 4 * math.sin(t * 3 + i):.0f}' y2='{-150 - (i % 2) * 20}' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                   f"<line x1='{bx}' y1='-40' x2='{bx - 20 + 4 * math.sin(t * 3 + i):.0f}' y2='{-150 - (i % 2) * 20}' stroke='#c0432c' stroke-width='5' stroke-dasharray='10 10'/>")
    c = 12 * math.sin(t * 6)
    out.append(f"<path d='M-110 0 L-190 {-50 + c:.0f} L-190 {50 + c:.0f} Z' fill='#f6e2c8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    out.append(f"<ellipse cx='0' cy='0' rx='120' ry='56' fill='#f6e2c8' stroke='{INK}' stroke-width='{LW}'/>")
    out.append("<g clip-path='url(#clleon)'>" + "".join(f"<rect x='{-120 + i * 34}' y='-60' width='16' height='120' fill='#c0432c' transform='rotate(12)'/>" for i in range(8)) + "</g>")
    out.append(f"<ellipse cx='0' cy='0' rx='120' ry='56' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    out.append(f"<circle cx='78' cy='-14' r='13' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='82' cy='-14' r='6' fill='{INK}'/>")
    out.append("</g>")
    return "".join(out)


def poof(cx, cy, k, r=200):
    if k <= 0 or k >= 1:
        return ""
    out = []
    for i in range(9):
        a = i / 9 * 6.283
        d = r * 0.3 + r * 0.7 * k
        out.append(f"<circle cx='{cx + d * math.cos(a):.0f}' cy='{cy + d * math.sin(a) * 0.7:.0f}' r='{60 * (1 - k) + 20:.0f}' fill='#ffffff' opacity='{0.75 * (1 - k):.2f}' stroke='{INK}' stroke-width='5'/>")
    return "".join(out)


def esc_pulpo(t, dur, m):
    s = [agua(0.22, t)]
    s.append(f"<g opacity='0.5'><path d='M0 780 Q300 730 640 770 T1280 760 T1920 770 L1920 900 L0 900 Z' fill='#2f7fae'/></g>")
    s.append(suelo_arena("#efd9a0", 840))
    for p in (alga(140, 870, 170, t), alga(180, 870, 120, t, "#3aa84a", 1), abanico(1790, 870, 0.9, "#ff7a8a", t),
              alga(1700, 870, 140, t, "#4cbf5a", 2)):
        s.append(p)
    bx = lerp(-260, 340, seg(t, 0, 2.6)); by = 420 + 14 * math.sin(t * 1.1)
    s.append(submarino(bx, by, 0.62, t, luz=0.5 * seg(t, m[1], m[1] + 1)))
    cx, cy = 1130, 600
    leon = seg(t, m[1] - 0.4, m[1] + 0.6) * (1 - seg(t, m[2] + 0.2, m[2] + 0.5))
    s.append(pez_leon(cx + 30 * math.sin(t * 0.8), cy, 1.0, t, abre=seg(t, m[1], m[1] + 1.5), op=leon))
    # ¡poof! era un pulpo (frase 2)
    p_leon = seg(t, m[2] + 0.3, m[2] + 0.6) * (1 - seg(t, m[2] + 2.2, m[2] + 2.8))
    p_norm1 = seg(t, m[2] + 2.2, m[2] + 2.8) * (1 - seg(t, m[3] - 0.2, m[3] + 0.4))
    p_serp = seg(t, m[3] - 0.2, m[3] + 0.4) * (1 - seg(t, m[4] - 0.2, m[4] + 0.3))
    p_leng = seg(t, m[4] - 0.2, m[4] + 0.3) * (1 - seg(t, m[5] - 0.2, m[5] + 0.4))
    p_norm2 = seg(t, m[5] - 0.2, m[5] + 0.4)
    s.append(pulpo(cx, cy, 1.2, t, "leon", p_leon))
    s.append(pulpo(cx, cy + 20 * math.sin(t * 1.4), 1.25, t, "normal", p_norm1))
    if p_serp > 0:
        # agujero en la arena y dos brazos a rayas
        s.append(f"<g opacity='{p_serp:.2f}'><ellipse cx='{cx}' cy='860' rx='120' ry='30' fill='#d9c08a' stroke='{INK}' stroke-width='7'/></g>")
        s.append(pulpo(cx, 846, 1.3, t, "serpiente", p_serp))
    lx = lerp(1500, 860, seg(t, m[4], m[5] + 0.5))
    s.append(pulpo(lx, 800 + 6 * math.sin(t * 3), 1.3, t, "lenguado", p_leng))
    s.append(pulpo(lx + lerp(0, 120, seg(t, m[5], m[5] + 1.5)), 640 + 20 * math.sin(t * 1.4), 1.25, t, "normal", p_norm2))
    s.append(poof(cx, cy, seg(t, m[2] + 0.1, m[2] + 1.0), 220))
    s.append(poof(cx, 830, seg(t, m[3] - 0.3, m[3] + 0.5), 160))
    s.append(poof(1500, 800, seg(t, m[4] - 0.3, m[4] + 0.5), 160))
    s.append(destellos(lx + 120, 600, seg(t, m[5] + 0.5, m[5] + 2.3), 12, 260))
    return "".join(s)


# ================= capítulo 3: pez limpiador =================
def limpiador(x, y, s, t, dirx=1, mancha=0.0, ang=0.0, op=1.0):
    """Lábrido limpiador: pez alargado azul con una franja negra que se ensancha hacia la cola."""
    c = 8 * math.sin(t * 12)
    parp = 0.15 if (t % 2.9) < 0.12 else 1
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s * dirx:.3f},{s:.3f})' opacity='{op:.2f}'>"
            f"<path d='M-80 0 L-118 {-26 + c:.0f} L-112 0 L-118 {26 + c:.0f} Z' fill='#1e2a5a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-40 -20 Q0 -34 50 -22 L40 -14 Q0 -24 -40 -14 Z' fill='#3a8dff' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-84 0 Q-60 -26 20 -26 Q78 -22 92 0 Q78 22 20 24 Q-60 26 -84 0 Z' fill='#cfeaff' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-84 0 Q-60 -26 20 -26 Q78 -22 92 0 L60 -6 Q20 -12 -84 -2 Z' fill='#3a8dff'/>"
            f"<path d='M92 0 L40 -6 Q-20 -10 -84 -14 L-84 14 Q-20 8 40 6 Z' fill='#11152a'/>"
            f"<path d='M-84 0 Q-60 -26 20 -26 Q78 -22 92 0 Q78 22 20 24 Q-60 26 -84 0 Z' fill='none' stroke='{INK}' stroke-width='7'/>"
            + (f"<ellipse cx='54' cy='15' rx='19' ry='12' fill='#7a4a1a' opacity='{mancha:.2f}'/>" if mancha > 0 else "")
            + f"<g transform='translate(64,-10) scale(1,{parp})'><circle r='9' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='2' r='4.5' fill='{INK}'/></g></g>")


def mero(x, y, s, t, boca=1.0, puntos=1.0):
    """Mero grande con la boca abierta en la estación de limpieza."""
    c = 8 * math.sin(t * 3)
    ab = 46 * boca
    pts = "".join(f"<circle cx='{-140 + (i * 53) % 250}' cy='{-40 + (i * 37) % 90}' r='9' fill='#a64a2a'/>" for i in range(14))
    bichos = "".join(f"<circle cx='{-120 + (i * 71) % 230}' cy='{-50 + (i * 29) % 100}' r='6' fill='#e8f070' stroke='{INK}' stroke-width='2' opacity='{puntos:.2f}'/>" for i in range(6))
    parp = 0.15 if (t % 4.3) < 0.14 else 1
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({-s:.3f},{s:.3f})'>"
            f"<path d='M-200 0 Q-250 {-70 + c:.0f} -280 {-80 + c:.0f} L-280 {80 + c:.0f} Q-250 {70 + c:.0f} -200 0 Z' fill='#c9643a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-120 -100 Q0 -150 120 -100 L100 -80 Q0 -110 -120 -80 Z' fill='#c9643a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-210 0 Q-190 -110 20 -110 Q170 -105 210 {-30 - ab * 0.3:.0f} L150 0 L210 {30 + ab * 0.6:.0f} Q170 110 20 110 Q-190 110 -210 0 Z' fill='#e07a4a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M210 {-30 - ab * 0.3:.0f} L150 0 L210 {30 + ab * 0.6:.0f} Z' fill='#5a1a1a'/>"
            f"{pts}{bichos}"
            f"<path d='M20 60 Q50 110 90 80' fill='#c9643a' stroke='{INK}' stroke-width='6'/>"
            f"<g transform='translate(110,-50) scale(1,{parp})'><circle r='20' fill='#fff' stroke='{INK}' stroke-width='6'/><circle cx='5' r='10' fill='{INK}'/></g></g>")


def esc_limpiador(t, dur, m):
    s = [agua(0.18, t), arrecife(t)]
    lab = seg(t, m[3] - 0.4, m[3] + 0.4)
    bx = lerp(-300, 300, seg(t, 0, 2.6)); by = 400 + 14 * math.sin(t * 1.1)
    if lab < 1:
        o = 1 - lab
        g = [f"<g opacity='{o:.2f}'>"]
        mx, my = 1150, 560 + 10 * math.sin(t * 0.9)
        limpio = seg(t, m[1] + 1.0, m[2] + 1.5)
        g.append(pez(1700 + 10 * math.sin(t), 330, 0.7, t, "#ffd23f", dirx=-1))
        g.append(pez(1760 + 10 * math.sin(t + 1), 470, 0.6, t + 1, "#7ad3ff", dirx=-1))
        g.append(mero(mx, my, 1.0, t, 0.6 + 0.4 * math.sin(t * 0.7) ** 2, 1 - limpio))
        for i in range(3):   # limpiadores que entran y salen de la boca
            k = (t * 0.35 + i / 3) % 1
            ang = k * 6.283
            cx = mx - 230 + 120 * math.cos(ang); cy = my - 20 + 70 * math.sin(ang)
            g.append(limpiador(cx, cy, 0.85 * (1 + 0.25 * seg(t, m[2], m[2] + 1) * (i == 0)), t + i, dirx=-1 if math.sin(ang) > 0 else 1))
        g.append("</g>")
        s.append("".join(g))
    if lab < 1:
        s.append(f"<g opacity='{1 - lab:.2f}'>{submarino(bx, by, 0.6, t)}</g>")
    if lab > 0:
        # el experimento: acuario con espejo en un laboratorio
        x0, y0, w, h = 520, 250, 1100, 620
        s.append(f"<g opacity='{lab:.2f}'>"
                 f"<rect x='{x0}' y='{y0}' width='{w}' height='{h}' rx='40' fill='#fff3dc' stroke='{INK}' stroke-width='{LW + 2}'/>"
                 f"<rect x='{x0 + 30}' y='{y0 + 30}' width='{w - 60}' height='{h - 140}' rx='16' fill='#e6dccb'/>"
                 f"<rect x='{x0}' y='{y0 + h - 110}' width='{w}' height='30' fill='#b88a5a' stroke='{INK}' stroke-width='7'/>"
                 f"<rect x='{x0 + 90}' y='{y0 + 90}' width='{w - 180}' height='{h - 200}' rx='12' fill='#7fd6f0' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<rect x='{x0 + 96}' y='{y0 + 96}' width='{w - 192}' height='36' fill='#bfefff' opacity='0.6'/>"
                 f"<path d='M{x0 + 96} {y0 + h - 160} Q{x0 + 400} {y0 + h - 185} {x0 + w - 96} {y0 + h - 160} L{x0 + w - 96} {y0 + h - 116} L{x0 + 96} {y0 + h - 116} Z' fill='#f1dca4' stroke='{INK}' stroke-width='6'/>")
        esp = seg(t, m[3] + 2.0, m[3] + 3.0)
        ex = lerp(x0 + w + 80, x0 + w - 230, esp)
        # el pez: nada, le pintan la mancha, se mira y se frota contra el fondo
        mancha = seg(t, m[3] + 0.8, m[3] + 1.3)
        mira = seg(t, m[4] - 0.2, m[4] + 1.0)
        frota = seg(t, m[4] + 1.6, m[4] + 2.2) * (1 - seg(t, m[5] - 0.2, m[5] + 0.4))
        fx = lerp(x0 + 380 + 60 * math.sin(t * 0.9), ex - 300, mira * (1 - frota)) + 40 * frota * math.sin(t * 9)
        fy = lerp(y0 + 300 + 20 * math.sin(t * 1.3), y0 + h - 178, frota)
        fa = -22 * frota
        s.append(limpiador(fx, fy, 1.5, t, 1, mancha, fa))
        if frota > 0.5:
            for i in range(4):
                k = (t * 2 + i / 4) % 1
                s.append(f"<circle cx='{fx + 60 + 50 * k * math.cos(i * 2):.0f}' cy='{fy + 20 - 40 * k:.0f}' r='{6 + 10 * k:.0f}' fill='#f1dca4' opacity='{0.8 * (1 - k):.2f}'/>")
        # pincel que pinta la mancha
        pin = seg(t, m[3] + 0.3, m[3] + 0.8) * (1 - seg(t, m[3] + 1.3, m[3] + 1.8))
        if pin > 0:
            s.append(f"<g transform='translate({fx + 110:.0f},{fy + 40 + 140 * (1 - pin):.0f}) rotate(-35)' opacity='{pin:.2f}'>"
                     f"<rect x='-8' y='0' width='16' height='130' rx='6' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
                     f"<path d='M-10 0 Q0 -30 10 0 Z' fill='#8a5a2a' stroke='{INK}' stroke-width='4'/></g>")
        # espejo (con el reflejo del pez)
        if esp > 0:
            s.append(f"<defs><clipPath id='clesp'><rect x='{ex - 110:.0f}' y='{y0 + 130}' width='220' height='{h - 300}' rx='10'/></clipPath></defs>"
                     f"<rect x='{ex - 120:.0f}' y='{y0 + 120}' width='240' height='{h - 280}' rx='14' fill='#9aa3ad' stroke='{INK}' stroke-width='{LW}'/>"
                     f"<rect x='{ex - 110:.0f}' y='{y0 + 130}' width='220' height='{h - 300}' rx='10' fill='#dff4ff'/>"
                     f"<g clip-path='url(#clesp)'>{limpiador(ex + 40, fy, 1.0, t, -1, mancha, -fa)}"
                     f"<path d='M{ex - 40:.0f} {y0 + 150} l50 0 l-80 160 l-30 0 Z' fill='#fff' opacity='0.45'/></g>")
        if t > m[5]:
            s.append(destellos(fx, fy - 20, seg(t, m[5] + 0.3, m[5] + 2.0), 10, 200))
        s.append("</g>")
        s.append(submarino(lerp(bx, 250, lab), lerp(by, 760, lab), lerp(0.6, 0.45, lab), t))
    return "".join(s)


# ================= capítulo 4: la Gran Barrera desde el espacio =================
def mapa(t, z, op):
    """Vista desde arriba: costa, plataforma y cientos de arrecifes turquesa en una larga franja."""
    if op <= 0:
        return ""
    out = [f"<g opacity='{op:.2f}' transform='translate(960,560) scale({z:.3f}) translate(-960,-560)'>",
           f"<rect x='-200' y='-200' width='2320' height='1480' fill='#0b4f8a'/>",
           f"<path d='M-200 -200 L760 -200 Q820 40 900 160 Q1000 330 1120 470 Q1300 650 1460 820 Q1600 960 1700 1280 L-200 1280 Z' fill='#1d86c0'/>",
           f"<path d='M-200 -200 L520 -200 Q560 60 650 220 Q760 420 900 560 Q1080 760 1220 920 Q1330 1060 1380 1280 L-200 1280 Z' fill='#8fbf5a' stroke='{INK}' stroke-width='{LW}'/>",
           f"<path d='M-200 -200 L380 -200 Q420 80 520 260 Q640 460 780 610 Q960 800 1080 980 L1160 1280 L-200 1280 Z' fill='#6fa64a'/>"]
    for u, v, rx, ry, a in ARRECIFES:
        x = lerp(780, 1640, u) + v * 70
        y = lerp(-120, 1180, u) + v * 30 + 0.0
        out.append(f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='{rx:.0f}' ry='{ry:.0f}' transform='rotate({50 + a:.0f},{x:.0f},{y:.0f})' fill='#5ff0e0' stroke='#e9fffb' stroke-width='3'/>")
    out.append("</g>")
    return "".join(out)


def espacio_tierra(t, z, op):
    if op <= 0:
        return ""
    out = [f"<g opacity='{op:.2f}'>",
           "<defs><linearGradient id='espg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#05051a'/><stop offset='1' stop-color='#16163e'/></linearGradient>"
           "<clipPath id='cltierra'><circle cx='960' cy='1640' r='1150'/></clipPath>"
           "<radialGradient id='atm'><stop offset='0.9' stop-color='#6fd3ff' stop-opacity='0.6'/><stop offset='1' stop-color='#6fd3ff' stop-opacity='0'/></radialGradient></defs>",
           f"<rect width='{W}' height='{H}' fill='url(#espg)'/>"]
    for x, y, r, f in ESTRELLAS:
        out.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{0.5 + 0.4 * math.sin(t * 2 + f):.2f}'/>")
    out.append(f"<g transform='translate(960,700) scale({z:.3f}) translate(-960,-700)'>"
               "<circle cx='960' cy='1640' r='1215' fill='url(#atm)'/>"
               f"<circle cx='960' cy='1640' r='1150' fill='#1a6fc0' stroke='{INK}' stroke-width='{LW}'/>"
               "<g clip-path='url(#cltierra)'>"
               f"<path d='M520 640 Q620 520 760 560 Q860 500 980 560 Q1080 600 1120 700 Q1200 800 1180 920 Q1150 1040 1020 1060 Q860 1100 720 1020 Q560 980 470 880 Q420 760 520 640 Z' fill='#d9a35a' stroke='{INK}' stroke-width='8'/>"
               f"<path d='M640 760 Q760 700 880 780 Q940 860 860 930 Q740 960 650 880 Z' fill='#c98a44'/>"
               f"<path d='M560 700 Q640 610 760 640 Q700 700 620 760 Z' fill='#7fb04a'/>"
               f"<path d='M1000 580 Q1090 640 1120 720 Q1160 800 1150 880 Q1110 860 1080 780 Q1050 700 1000 620 Z' fill='#7fb04a'/>")
    # la Gran Barrera: franja turquesa a lo largo de la costa este
    brillo = 0.75 + 0.25 * math.sin(t * 4)
    out.append(f"<path d='M1010 560 Q1110 620 1150 720 Q1195 820 1185 930' fill='none' stroke='#5ff0e0' stroke-width='40' stroke-linecap='round' opacity='{0.3 * brillo:.2f}'/>"
               f"<path d='M1010 560 Q1110 620 1150 720 Q1195 820 1185 930' fill='none' stroke='#7ffff0' stroke-width='18' stroke-linecap='round' stroke-dasharray='8 8' opacity='{brillo:.2f}'/>")
    for i in range(5):
        out.append(f"<path d='M{300 + i * 300 + (t * 20) % 300:.0f} {620 + (i % 3) * 140} q60 -30 140 0 q50 20 100 -6' fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.55'/>")
    out.append("</g></g>")
    # satélite
    sx, sy = 520 + 40 * math.sin(t * 0.3), 300 + 20 * math.cos(t * 0.4)
    out.append(f"<g transform='translate({sx:.0f},{sy:.0f}) rotate(-15)'>"
               f"<rect x='-140' y='-22' width='90' height='44' fill='#3a6ad8' stroke='{INK}' stroke-width='6'/>"
               f"<rect x='50' y='-22' width='90' height='44' fill='#3a6ad8' stroke='{INK}' stroke-width='6'/>"
               f"<line x1='-50' y1='0' x2='50' y2='0' stroke='{INK}' stroke-width='6'/>"
               f"<rect x='-34' y='-34' width='68' height='68' rx='10' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
               f"<circle cx='0' cy='40' r='12' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/></g>")
    out.append("</g>")
    return "".join(out)


def polipos(t, op):
    if op <= 0:
        return ""
    out = [f"<g opacity='{op:.2f}'>",
           f"<path d='M600 980 Q760 760 1020 700 Q1300 650 1560 560 Q1700 520 1920 540 L1920 1080 L600 1080 Z' fill='#e88a5a' stroke='{INK}' stroke-width='{LW}'/>"]
    for i in range(7):
        u = (i + 0.5) / 7
        x = lerp(760, 1800, u); y = lerp(800, 560, u) + 20 * math.sin(i * 2)
        sw = 14 * math.sin(t * 2 + i)
        out.append(f"<g transform='translate({x:.0f},{y:.0f}) scale(1.15)'>")
        for k in range(8):
            a = math.radians(-170 + k * 160 / 7) + math.radians(sw * 0.4)
            ex, ey = 70 * math.cos(a), 70 * math.sin(a) - 30
            out.append(f"<path d='M0 -30 Q{ex * 0.5 + sw:.0f} {ey * 0.5 - 20:.0f} {ex:.0f} {ey:.0f}' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                       f"<path d='M0 -30 Q{ex * 0.5 + sw:.0f} {ey * 0.5 - 20:.0f} {ex:.0f} {ey:.0f}' fill='none' stroke='#c8fff0' stroke-width='8' stroke-linecap='round'/>")
        out.append(f"<path d='M-26 10 L-20 -34 L20 -34 L26 10 Z' fill='#f6b08a' stroke='{INK}' stroke-width='6'/>"
                   f"<ellipse cx='0' cy='-34' rx='20' ry='8' fill='#5ff0c4' stroke='{INK}' stroke-width='5'/></g>")
    out.append("</g>")
    return "".join(out)


def esc_gran_barrera(t, dur, m):
    k_mapa = seg(t, m[1] - 0.4, m[1] + 0.8)
    k_esp = seg(t, m[3] - 0.4, m[3] + 0.6)
    k_pol = seg(t, m[4] - 0.4, m[4] + 0.5)
    atardece = seg(t, m[5] - 0.5, m[5] + 2.5)
    s = []
    if k_mapa < 1:   # superficie: Burbu sube su periscopio
        s.append("<defs><linearGradient id='cie4' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#5fc8ff'/>"
                 "<stop offset='1' stop-color='#d8f6ff'/></linearGradient></defs>"
                 f"<rect width='{W}' height='{H}' fill='url(#cie4)'/>")
        s.append(f"<circle cx='1400' cy='260' r='78' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
        sube = seg(t, 0, 2.5)
        bx, by = 900, lerp(760, 560, sube) + 10 * math.sin(t * 2)
        s.append(submarino(bx, by, 0.95, t, ang=4 * math.sin(t * 1.6)))
        per = seg(t, m[0] + 2.0, m[0] + 3.0)
        if per > 0:   # periscopio que se alarga
            s.append(f"<g transform='translate({bx + 0:.0f},{by:.0f}) scale(0.95)'>"
                     f"<rect x='2' y='{-150 - 160 * per:.0f}' width='16' height='{160 * per:.0f}' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>"
                     f"<rect x='2' y='{-176 - 160 * per:.0f}' width='52' height='26' rx='8' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>"
                     f"<circle cx='54' cy='{-163 - 160 * per:.0f}' r='11' fill='#bfe9ff' stroke='{INK}' stroke-width='5'/></g>")
        ola = "".join(f"Q{60 + i * 120:.0f} {600 + 12 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 605 " for i in range(17))
        s.append(f"<path d='M0 605 {ola} L1920 1080 L0 1080 Z' fill='#22b8d0' fill-opacity='0.92' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<g opacity='0.45'>{rama(400, 1040, 1.0, '#ff7a8a', t)}{cerebro(1400, 1050, 0.9, '#c9d84a')}</g>")
    if k_mapa > 0 and k_esp < 1:
        z = lerp(2.6, 1.0, seg(t, m[1] - 0.4, m[2] + 1.0))
        s.append(mapa(t, z, k_mapa))
        s.append(destellos(1250, 520, seg(t, m[2] + 0.2, m[2] + 1.8), 12, 260))
    if k_esp > 0 and k_pol < 1:
        s.append(espacio_tierra(t, lerp(1.5, 1.0, seg(t, m[3] - 0.4, m[3] + 2.0)), k_esp))
        s.append(destellos(1120, 720, seg(t, m[3] + 1.0, m[3] + 2.6), 12, 220, "#5ff0e0"))
    if k_pol > 0:
        s.append(f"<g opacity='{k_pol:.2f}'>{agua(0.2, t, idg='ag4')}</g>")
        s.append(polipos(t, k_pol))
        s.append(f"<g opacity='{k_pol:.2f}'>{submarino(lerp(200, 380, k_pol), 430 + 12 * math.sin(t), 0.62, t, luz=0.6)}</g>")
        s.append(f"<rect width='{W}' height='{H}' fill='#ff7a3a' opacity='{0.22 * atardece:.2f}'/>"
                 f"<rect width='{W}' height='{H}' fill='#0a1030' opacity='{0.45 * seg(t, m[5] + 1.0, dur):.2f}'/>")
    return "".join(s)


# ================= capítulo 5: la noche que nieva hacia arriba =================
def esc_desove(t, dur, m):
    s = [noche_mar(t, "noc5")]
    luz_luna = 1 + 0.6 * seg(t, m[4], m[4] + 1.5) * (1 - seg(t, m[5], m[5] + 1.5))
    s.append(luna(1250, 120, 55, luz_luna))
    if seg(t, m[4], m[4] + 1.5) > 0:
        k = seg(t, m[4], m[4] + 1.5) * (1 - seg(t, m[5], m[5] + 1.5))
        for i in range(7):
            a = math.radians(60 + i * 10)
            s.append(f"<path d='M1250 160 L{1250 + 900 * math.cos(a) - 120:.0f} {160 + 900 * math.sin(a):.0f} L{1250 + 900 * math.cos(a) + 40:.0f} {160 + 900 * math.sin(a):.0f} Z' fill='#fff6c8' opacity='{0.06 * k:.2f}'/>")
    s.append(corales_noche(t))
    s.append(desove(t, m[2] - 0.2, 1.0, 160))
    bx = lerp(-250, 330, seg(t, 0, 2.5)); by = 470 + 12 * math.sin(t * 0.9)
    s.append(submarino(bx, by, 0.62, t, luz=0.45 * (1 - seg(t, m[1], m[1] + 1.0)), ojos=1 + 0.25 * seg(t, m[2], m[2] + 1)))
    s.append(destellos(960, 520, seg(t, m[3] + 0.3, m[3] + 2.3), 14, 420, "#ffd2e0"))
    # corales bebé al final
    bebes = seg(t, m[5] + 1.5, m[5] + 3.0)
    if bebes > 0:
        for i in range(6):
            x = 300 + i * 260
            s.append(f"<g transform='translate({x},860) scale({0.5 * ease(bebes):.2f})'>"
                     f"<circle r='30' fill='#ffb3c9' stroke='{INK}' stroke-width='6'/><circle cx='-8' cy='-6' r='5' fill='{INK}'/><circle cx='8' cy='-6' r='5' fill='{INK}'/></g>")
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
    sube = seg(t, 0, 4)
    s = ["<defs><linearGradient id='atar' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{mix('#0b3a6e', '#ff8a6b', sube)}'/><stop offset='1' stop-color='{mix('#0d5a9c', '#ffe0a8', sube)}'/></linearGradient>"
         "<linearGradient id='mar2' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2aa7c0'/><stop offset='1' stop-color='#0b4d70'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#atar)'/>",
         f"<circle cx='760' cy='{lerp(900, 560, sube):.0f}' r='120' fill='#ffd166' stroke='{INK}' stroke-width='{LW}' opacity='{sube:.2f}'/>"]
    # isla con palmera a contraluz
    s.append(f"<path d='M40 608 Q120 540 260 545 Q360 550 420 608 Z' fill='#e8c486' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M220 560 Q205 480 240 410' fill='none' stroke='{INK}' stroke-width='24' stroke-linecap='round'/>"
             f"<path d='M220 560 Q205 480 240 410' fill='none' stroke='#a8743a' stroke-width='12' stroke-linecap='round'/>")
    for k, a in enumerate((-170, -130, -60, -20, 20)):
        r = math.radians(a + 6 * math.sin(t * 1.5 + k))
        ex, ey = 240 + 110 * math.cos(r), 410 + 110 * math.sin(r) + 36
        s.append(f"<path d='M240 410 Q{240 + 64 * math.cos(r):.0f} {410 + 64 * math.sin(r) - 28:.0f} {ex:.0f} {ey:.0f} Q{240 + 46 * math.cos(r):.0f} {410 + 46 * math.sin(r):.0f} 240 410 Z' "
                 f"fill='#3bb04a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    ola = "".join(f"Q{60 + i * 120:.0f} {600 + 12 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 605 " for i in range(17))
    sx = lerp(620, 560, seg(t, m[1] - 0.5, m[1] + 1.0)); sy = lerp(1000, 585, sube) + 10 * math.sin(t * 2)
    s.append(submarino(sx, sy, 0.8, t, ang=6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8)))
    s.append(f"<path d='M0 605 {ola} L1920 1080 L0 1080 Z' fill='url(#mar2)' fill-opacity='0.92' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(banco(t, 800, -1, 5, "#ffd23f", 60))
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
    {"titulo": "¿Una noche en la que el mar nieva hacia arriba?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que en el mar hay una noche al año en la que nieva… hacia arriba?",
                "Vamos a verlo con Burbu, nuestro submarino, en el arrecife de coral.",
                "¡Y la última parada te dejará con la boca abierta!",
                "Suscríbete para no perderte ningún viaje."]},
    {"titulo": "1. El pez que fabrica arena", "escena": esc_loro, "tarjeta": "CAPÍTULO 1 · LA FÁBRICA DE ARENA",
     "frases": ["Burbu se sumerge en un agua turquesa llena de corales.",
                "Y enseguida oímos: ¡cric, crac, cric!",
                "Es un pez loro, mordisqueando el coral con su pico duro.",
                "Unos dientes extra de su garganta lo muelen en granitos finísimos…",
                "¡y luego lo suelta por detrás, convertido en arena blanca!",
                "En algunas playas del Caribe y de Hawái, hasta siete de cada diez granos de arena han pasado por la tripa de un pez loro."],
     "grandes": {5: "7 DE CADA 10"}, "extra": 1.0},
    {"titulo": "2. El maestro del disfraz", "escena": esc_pulpo, "tarjeta": "CAPÍTULO 2 · EL MAESTRO DEL DISFRAZ",
     "frases": ["Seguimos hacia un fondo de arena, sin dónde esconderse.",
                "De repente, un pez león venenoso abre sus aletas… ¡pero espera!",
                "¡Es un pulpo mimético, disfrazado con sus brazos a rayas!",
                "Ahora esconde seis brazos, saca dos… ¡y parece una serpiente marina!",
                "O se aplasta y nada como un lenguado.",
                "Lo descubrieron en Indonesia en mil novecientos noventa y ocho, ¡y tiene un disfraz para cada peligro!"],
     "grandes": {2: "¡UN PULPO!"}},
    {"titulo": "3. El pez que se mira al espejo", "escena": esc_limpiador, "tarjeta": "CAPÍTULO 3 · EL PEZ DEL ESPEJO",
     "frases": ["Más allá, peces grandes hacen cola con la boca abierta.",
                "¡Es una estación de limpieza! Unos pececillos azules les quitan los bichitos de la piel, y hasta de la boca.",
                "Es el pez limpiador, y es más listo de lo que parece.",
                "Unos científicos de Japón le pintaron una manchita en la garganta y le pusieron un espejo.",
                "El pez se miró… y se frotó la garganta contra el fondo, como para quitársela.",
                "Sin espejo no lo hacía. Para muchos científicos, es señal de que se reconoce a sí mismo."],
     "grandes": {5: "¿SOY YO?"}},
    {"titulo": "4. Un arrecife que se ve desde el espacio", "escena": esc_gran_barrera, "tarjeta": "CAPÍTULO 4 · DESDE EL ESPACIO",
     "frases": ["Burbu sale a la superficie y sube su periscopio.",
                "Todos estos corales forman la Gran Barrera de Coral, en Australia.",
                "Mide dos mil trescientos kilómetros, con casi tres mil arrecifes.",
                "Se ve desde el espacio: ¡es la mayor construcción hecha por seres vivos!",
                "Y la han hecho animalitos diminutos: los pólipos de coral.",
                "Pero lo más increíble pasa cuando se esconde el sol…"],
     "grandes": {2: "2.300 KM", 3: "DESDE EL ESPACIO"}},
    {"titulo": "5. La noche que nieva hacia arriba", "escena": esc_desove, "tarjeta": "CAPÍTULO 5 · LA NOCHE MÁGICA",
     "frases": ["Es de noche, pocos días después de la luna llena.",
                "Burbu apaga su luz y espera.",
                "De pronto, todos los corales a la vez sueltan millones de bolitas rosas.",
                "Son paquetitos con huevos y esperma que suben como una nevada… ¡pero al revés!",
                "Se ponen de acuerdo gracias a la luna y a la temperatura del agua.",
                "Pasa solo una vez al año, y de esas bolitas nacerán los corales del futuro."],
     "grandes": {3: "¡AL REVÉS!"}, "extra": 1.0},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por el arrecife de coral.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ninguna aventura: cada día, una historia nueva llena de curiosidades.",
                "Y cuéntanos en los comentarios cuál ha sido tu parada favorita.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.0},
]
