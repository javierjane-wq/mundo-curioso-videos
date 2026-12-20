"""Episodio: "El viaje secreto de un copo de nieve" con Gorrín, un gorro de lana volador con manoplas
(personaje original).

Datos (verificados el 20-12-2026):
- Muchos copos de nieve se forman alrededor de una «semilla» (núcleo de hielo): polvo… o bacterias. Christner
  et al. (Science 319:1214, 2008) analizaron nieve recién caída de Montana, Francia, el Yukón y la Antártida y
  hallaron núcleos de hielo biológicos en todos los sitios; «in some samples as many as 85 percent of the
  nuclei were bacteria»; la más común, Pseudomonas syringae, que hace empezar la congelación a unos -2 °C
  (AP/CBS News 29-02-2008 «Forecast: Snow, With A Chance Of Bacteria»; National Geographic 29-02-2008
  «Snow-making bacteria are everywhere»).
- Un copo de nieve típico cae flotando a unas 1,5 mph (unos 2,4 km/h, más despacio que una persona andando)
  y tarda alrededor de una hora en llegar al suelo; la mayoría cae a 1-4 mph (Met Office «10 facts about snow»).
- Los copos parecen blancos, pero el hielo es transparente («they are actually totally clear»; translúcido):
  sus caras reflejan y dispersan toda la luz y la mezcla de todos los colores se ve blanca (Met Office
  «10 facts about snow»).
- Nieve de sandía: algas de la nieve como Chlamydomonas nivalis tienen un pigmento rojizo que tiñe la nieve
  de rosa o rojo; se dice que huele un poco dulce, a sandía; no conviene comerla. Ese pigmento hace que la nieve
  absorba más luz del sol: la nieve roja refleja un 13 % menos y la nieve con más algas tenía tres veces más
  probabilidades de derretirse (Smithsonian Magazine 11-07-2013 «This Pink Snow Is Not What You Think It
  Is»; Science News Explores 10-11-2017, Ganey et al., Nature Geoscience 2017; Lutz et al., Nature
  Communications 2016).
- En la temporada 1998-99 cayeron 1.140 pulgadas (95 pies, unos 29 m) de nieve en la estación de esquí del
  monte Baker (Washington, EE. UU.), la mayor nevada de una temporada medida en EE. UU., verificada por la NOAA
  (récord anterior: Paradise, monte Rainier, 1.122 pulgadas en 1971-72); la estación lo presenta como récord
  mundial (Seattle Times 03-08-1999 «Snowfall Breaks Record — Mt. Baker Topped Out At 95 Feet»;
  Mt. Baker Ski Area «Snowfall Statistics»). Un piso mide unos 3 m: 29 m ≈ un edificio de casi 10 pisos.
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-20-historia"
TITULO = "El viaje secreto de un copo de nieve"
VOZ = "em_alex"
VELOCIDAD = 0.93
MUSICA = 38

W, H = 1920, 1080
rng = np.random.default_rng(1220)
NIEVE = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 8), rng.uniform(25, 60)) for _ in range(80)]
GOTAS = [(rng.uniform(80, W - 80), rng.uniform(200, 880), rng.uniform(7, 15), rng.uniform(0, 6.28)) for _ in range(34)]
COPOS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0.5, 1.1), rng.uniform(35, 70), rng.uniform(0, 360)) for _ in range(14)]


# ================= piezas comunes =================
def cielo(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def nieve(t, op=0.9, vel=1.0, tam=1.0):
    s = []
    for x, y, r, v in NIEVE:
        yy = (y + t * v * vel) % H
        s.append(f"<circle cx='{x + 20 * math.sin(t * 0.8 + x):.0f}' cy='{yy:.0f}' r='{r * tam:.1f}' fill='#ffffff' opacity='{op:.2f}'/>")
    return "".join(s)


def esponja(cx, cy, r, n, col, lw=LW, op=1.0, bulto=1.22):
    """Forma esponjosa (nube, pompón): círculo con bultos."""
    pts = []
    for i in range(n + 1):
        a = i / n * 2 * math.pi
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f} "
    for i in range(n):
        a = (i + 0.5) / n * 2 * math.pi
        d += f"Q{cx + r * bulto * math.cos(a):.1f} {cy + r * bulto * math.sin(a):.1f} {pts[i + 1][0]:.1f} {pts[i + 1][1]:.1f} "
    return f"<path d='{d}Z' fill='{col}' stroke='{INK}' stroke-width='{lw}' stroke-linejoin='round' opacity='{op:.2f}'/>"


def nube(x, y, s, op=1.0, col="#ffffff", lw=7):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-150 40 Q-170 -10 -110 -20 Q-100 -80 -30 -70 Q10 -120 70 -70 Q140 -80 140 -10 Q190 0 160 40 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='{lw}' stroke-linejoin='round'/></g>")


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


def copito(x, y, s, ang=0.0, op=1.0, col="#ffffff"):
    """Copo pequeño de seis brazos (sin cara)."""
    br = "".join(f"<g transform='rotate({a})'><line x1='0' y1='0' x2='0' y2='-22' stroke='{col}' stroke-width='5' stroke-linecap='round'/>"
                 f"<path d='M-7 -14 L0 -8 L7 -14' fill='none' stroke='{col}' stroke-width='4' stroke-linecap='round'/></g>" for a in range(0, 360, 60))
    return f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})' opacity='{op:.2f}'>{br}</g>"


def copos_cayendo(t, op=0.9, vel=1.0):
    s = []
    for x, y, sc, v, a in COPOS:
        yy = (y + t * v * vel) % (H + 100) - 50
        s.append(copito(x + 30 * math.sin(t * 0.6 + x), yy, sc * 1.3, a + t * 30, op))
    return "".join(s)


def copo_grande(x, y, s, ang=0.0, k=1.0, col="#e9f8ff", borde=INK, op=1.0, vidrio=False):
    """Cristal de nieve dendrítico de seis brazos que crece con k (0 = placa pequeña, 1 = estrella completa)."""
    largo = 40 + 160 * ease(k)
    segs = [(0, -30, 0, -largo)]
    for d, lmax in ((80, 62), (125, 50), (165, 34)):
        lk = lmax * clamp((largo - d) / 40)
        if lk > 1:
            for sg in (-1, 1):
                segs.append((0, -d, sg * lk * 0.866, -d - lk * 0.5))
    capa1, capa2 = [], []
    for a in range(0, 360, 60):
        for x1, y1, x2, y2 in segs:
            p = f"x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.1f}' y2='{y2:.1f}' transform='rotate({a})'"
            if vidrio:
                capa1.append(f"<line {p} stroke='#7fc2ea' stroke-width='24' stroke-linecap='round' opacity='0.55'/>")
                capa2.append(f"<line {p} stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='0.55'/>")
            else:
                capa1.append(f"<line {p} stroke='{borde}' stroke-width='26' stroke-linecap='round'/>")
                capa2.append(f"<line {p} stroke='{col}' stroke-width='12' stroke-linecap='round'/>")
    hexa = " ".join(f"{46 * math.cos(math.radians(a + 30)):.1f},{46 * math.sin(math.radians(a + 30)):.1f}" for a in range(0, 360, 60))
    if vidrio:
        centro = (f"<polygon points='{hexa}' fill='#ffffff' fill-opacity='0.12' stroke='#7fc2ea' stroke-width='8' stroke-opacity='0.8'/>"
                  f"<path d='M-26 -20 L-8 -32' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.9'/>")
    else:
        centro = f"<polygon points='{hexa}' fill='{col}' stroke='{borde}' stroke-width='8' stroke-linejoin='round'/>"
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"
            + "".join(capa1) + "".join(capa2) + centro + "</g>")


def manopla(x, y, ang=0.0, col="#3a8dff"):
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>"
            f"<ellipse cx='-24' cy='-4' rx='12' ry='18' fill='{col}' stroke='{INK}' stroke-width='6' transform='rotate(-25 -24 -4)'/>"
            f"<path d='M-22 28 L-24 -12 Q-24 -38 0 -38 Q24 -38 24 -12 L22 28 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<rect x='-27' y='20' width='54' height='18' rx='7' fill='#fff3e0' stroke='{INK}' stroke-width='6'/></g>")


def gorrin(x, y, s, t, ang=0.0, guino=False, mira=(0.0, 0.0), boca="sonrisa", manos=None, tiembla=0.0,
           cierra=False, helice=True):
    """Gorrín: gorro de lana rojo con pompón y hélice, franja crema con zigzag, ojos grandes y dos manoplas azules."""
    x += tiembla * 4 * math.sin(t * 60)
    parp = 0.1 if (t % 3.8) < 0.13 or guino or cierra else 1.0
    hel = abs(math.sin(t * 17))
    if manos is None:
        manos = ((-158, 40 + 10 * math.sin(t * 2.4)), (158, 40 + 10 * math.sin(t * 2.4 + 1.3)))
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    g.append(f"<ellipse cx='0' cy='150' rx='110' ry='14' fill='#000' opacity='0.08'/>")
    if helice:
        g.append(f"<rect x='-6' y='-196' width='12' height='40' rx='5' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<ellipse cx='0' cy='-198' rx='{12 + 78 * hel:.0f}' ry='12' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<circle cx='0' cy='-198' r='8' fill='{INK}'/>")
    g.append(esponja(0, -128, 32, 11, "#fff3e0", 7, 1.0, 1.25))
    # cúpula de punto
    g.append(f"<path d='M-104 40 C-110 -62 -60 -112 0 -112 C60 -112 110 -62 104 40 Z' fill='#e8453c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for rx in (-72, -36, 36, 72):
        g.append(f"<path d='M{rx} 32 Q{rx * 1.1:.0f} -40 {rx * 0.55:.0f} -100' fill='none' stroke='#c9332b' stroke-width='6' stroke-linecap='round'/>")
    g.append("<path d='M-60 -86 Q-84 -50 -86 0' fill='none' stroke='#ff8a7a' stroke-width='10' stroke-linecap='round' opacity='0.7'/>")
    # cara
    dx, dy = mira
    for ex in (-36, 36):
        g.append(f"<g transform='translate({ex},-42) scale(1,{parp})'><ellipse rx='24' ry='28' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{dx * 9:.0f}' cy='{dy * 9 + 2:.0f}' r='13' fill='#1e2a38'/><circle cx='{dx * 9 - 5:.0f}' cy='{dy * 9 - 5:.0f}' r='5' fill='#fff'/></g>")
    g.append("<circle cx='-68' cy='-6' r='12' fill='#ff9aa8' opacity='0.85'/><circle cx='68' cy='-6' r='12' fill='#ff9aa8' opacity='0.85'/>")
    if boca == "o":
        g.append(f"<ellipse cx='0' cy='2' rx='12' ry='15' fill='#7a1f1a' stroke='{INK}' stroke-width='6'/>")
    elif boca == "tirita":
        g.append(f"<path d='M-20 2 l8 -6 l8 6 l8 -6 l8 6' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-18 -4 Q0 18 18 -4' fill='#7a1f1a' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    # franja doblada
    g.append(f"<rect x='-118' y='22' width='236' height='76' rx='26' fill='#fff3e0' stroke='{INK}' stroke-width='{LW}'/>")
    zz = "M-98 62 " + " ".join(f"l{19.6:.1f} {(-14 if i % 2 == 0 else 14)}" for i in range(10))
    g.append(f"<path d='{zz}' fill='none' stroke='#e8453c' stroke-width='8' stroke-linejoin='round' stroke-linecap='round'/>")
    for (mx, my), sg in zip(manos, (-1, 1)):
        g.append(manopla(mx, my, sg * 12 * math.sin(t * 2)))
    g.append("</g>")
    return "".join(g)


def bacteria(x, y, s, t, ang=0.0, brillo=0.0, cara=True):
    """Bacteria en forma de bastoncito verde con un flagelo."""
    w = 14 * math.sin(t * 9)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if brillo > 0.01:
        g.append(f"<circle r='110' fill='#b8ff7a' opacity='{0.35 * brillo:.2f}'/>")
    g.append(f"<path d='M-58 0 q-22 {w:.0f} -44 0 t-44 0' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<rect x='-62' y='-26' width='124' height='52' rx='26' fill='#7bd36b' stroke='{INK}' stroke-width='7'/>")
    g.append("<circle cx='-34' cy='8' r='6' fill='#4fa846'/><circle cx='-16' cy='-10' r='5' fill='#4fa846'/><circle cx='4' cy='10' r='4' fill='#4fa846'/>")
    if cara:
        parp = 0.15 if (t % 3.1) < 0.12 else 1
        g.append(f"<g transform='translate(26,-6) scale(1,{parp})'><circle r='7' fill='{INK}'/></g>"
                 f"<g transform='translate(46,-6) scale(1,{parp})'><circle r='7' fill='{INK}'/></g>"
                 f"<path d='M28 8 Q36 16 44 8' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def pino(x, base, s, nevado=True):
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>",
         f"<rect x='-14' y='-40' width='28' height='44' fill='#7a4a2a' stroke='{INK}' stroke-width='6'/>"]
    for i, (w, y0, h) in enumerate(((110, -40, 110), (88, -110, 100), (62, -175, 90))):
        g.append(f"<path d='M{-w} {y0} L0 {y0 - h} L{w} {y0} Z' fill='#2f8a4e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        if nevado:
            g.append(f"<path d='M{-w * 0.55:.0f} {y0 - h * 0.45:.0f} L0 {y0 - h} L{w * 0.55:.0f} {y0 - h * 0.45:.0f} "
                     f"Q{w * 0.3:.0f} {y0 - h * 0.35:.0f} {w * 0.1:.0f} {y0 - h * 0.45:.0f} Q{-w * 0.2:.0f} {y0 - h * 0.3:.0f} {-w * 0.55:.0f} {y0 - h * 0.45:.0f} Z' "
                     f"fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def colinas_nevadas(t, y=760, col="#f7fbff", col2="#dcebf7"):
    return (f"<path d='M0 {y - 40} Q300 {y - 130} 640 {y - 60} T1300 {y - 70} T1920 {y - 90} L1920 1080 L0 1080 Z' fill='{col2}' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M0 {y + 20} Q360 {y - 60} 760 {y + 10} T1500 {y} T1920 {y - 20} L1920 1080 L0 1080 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


# ================= capítulo 0: gancho =================
def montana(x, base, ancho, alto, col="#f4f9ff", sombra="#cfe0f0", roca="#8a8f9c"):
    px = x
    return (f"<path d='M{x - ancho} {base} L{px - ancho * 0.25:.0f} {base - alto * 0.6:.0f} L{px:.0f} {base - alto} "
            f"L{px + ancho * 0.3:.0f} {base - alto * 0.55:.0f} L{x + ancho} {base} Z' fill='{roca}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M{px - ancho * 0.3:.0f} {base - alto * 0.52:.0f} L{px:.0f} {base - alto} L{px + ancho * 0.34:.0f} {base - alto * 0.48:.0f} "
            f"L{px + ancho * 0.18:.0f} {base - alto * 0.42:.0f} L{px + ancho * 0.05:.0f} {base - alto * 0.55:.0f} L{px - ancho * 0.1:.0f} {base - alto * 0.4:.0f} Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M{px:.0f} {base - alto} L{px + ancho * 0.34:.0f} {base - alto * 0.48:.0f} L{px + ancho * 0.18:.0f} {base - alto * 0.42:.0f} Z' fill='{sombra}'/>")


def esc_intro(t, dur, m):
    s = [cielo("ci0", "#1d3b7a", "#86b6e8")]
    for i, (cx, cy, sc) in enumerate([(380, 170, 1.4), (1000, 120, 1.1), (1560, 210, 1.2)]):
        s.append(nube(cx + 30 * math.sin(t * 0.3 + i), cy, sc, 0.95, "#e8eef8"))
    sube = seg(t, m[2] - 0.3, m[2] + 1.4)
    if sube > 0:
        s.append(f"<g transform='translate(0,{lerp(520, 0, sube):.0f})'>{montana(1560, 820, 420, 520)}</g>")
    s.append(colinas_nevadas(t, 800))
    for px, sc in ((160, 0.8), (300, 0.6), (1750, 0.7), (1860, 0.55)):
        s.append(pino(px, 830 + (20 if px > 1700 else 0), sc))
    s.append(copos_cayendo(t, 0.85))
    # gran copo con una bacteria en el corazón
    z = lerp(1.7, 1.2, seg(t, 0, 2.0))
    despega = seg(t, m[3] + 1.6, dur + 0.6)
    cx, cy = 980 + 20 * math.sin(t * 0.7), 520 + 16 * math.sin(t * 1.1) + lerp(0, 120, despega)
    s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{260 * z:.0f}' fill='#bfe6ff' opacity='{0.25 + 0.08 * math.sin(t * 3):.2f}'/>")
    s.append(copo_grande(cx, cy, z, t * 14, 1.0))
    s.append(bacteria(cx, cy, 0.42 * z, t, brillo=seg(t, 0.6, 1.4) * (0.7 + 0.3 * math.sin(t * 5))))
    s.append(destellos(cx, cy, seg(t, 1.0, 2.6), 12, 330, "#ffffff"))
    # Gorrín entra volando desde la izquierda
    gx = lerp(-260, 430, seg(t, 0, 2.2)) + lerp(0, 700, despega)
    gy = 560 + 18 * math.sin(t * 2.2) - lerp(0, 520, despega)
    s.append(gorrin(gx, gy, 0.85, t, ang=6 * math.sin(t * 1.6) + 14 * despega, mira=(1, -0.1),
                    guino=(m[3] + 0.4 < t < m[3] + 0.8), boca="o" if t < m[1] else "sonrisa"))
    s.append(nieve(t, 0.7))
    return "".join(s)


# ================= capítulo 1: la bacteria en el corazón del copo =================
def esc_nube(t, dur, m):
    s = [cielo("ci1", "#7f8fb8", "#c9d6ea")]
    for i in range(7):   # bocanadas de nube que pasan
        x = (i * 330 + t * 25 * (1 + i % 3)) % 2300 - 200
        y = 180 + (i * 137) % 700
        s.append(f"<circle cx='{x:.0f}' cy='{y}' r='{150 + (i * 53) % 90}' fill='#ffffff' opacity='0.18'/>")
    for x, y, r, f in GOTAS:   # gotitas de agua flotando
        gx, gy = x + 14 * math.sin(t * 0.9 + f), y + 10 * math.sin(t * 1.3 + f)
        s.append(f"<circle cx='{gx:.0f}' cy='{gy:.0f}' r='{r:.0f}' fill='#cdeeff' stroke='#5a7aa8' stroke-width='3'/>"
                 f"<circle cx='{gx - r * 0.35:.0f}' cy='{gy - r * 0.35:.0f}' r='{r * 0.3:.0f}' fill='#ffffff'/>")
    grid = seg(t, m[4] - 0.2, m[4] + 0.8)
    cx, cy = 1200, 560
    # gota grande que espera una semilla (frase 1)
    gota = seg(t, m[1] - 0.2, m[1] + 0.8) * (1 - seg(t, m[3], m[3] + 1.2))
    if gota > 0 and grid < 1:
        r = 95 * gota * (1 + 0.04 * math.sin(t * 4))
        s.append(f"<g opacity='{1 - grid:.2f}'><circle cx='{cx}' cy='{cy}' r='{r:.0f}' fill='#cdeeff' fill-opacity='0.85' stroke='#3a5a8a' stroke-width='7'/>"
                 f"<circle cx='{cx - r * 0.38:.0f}' cy='{cy - r * 0.4:.0f}' r='{r * 0.22:.0f}' fill='#ffffff' opacity='0.9'/></g>")
    # el cristal crece alrededor de la bacteria (frase 3)
    crece = seg(t, m[3] - 0.1, m[3] + 3.0)
    if crece > 0 and grid < 1:
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{300 * crece:.0f}' fill='#e8f7ff' opacity='{0.3 * crece * (1 - grid):.2f}'/>")
        s.append(copo_grande(cx, cy, 1.25, 8 * math.sin(t * 0.6), crece, op=1 - grid))
    # la bacteria llega (frase 2)
    llega = seg(t, m[2] - 0.2, m[2] + 1.6)
    if llega > 0 and grid < 1:
        bx = lerp(2100, cx, llega) + (1 - llega) * 40 * math.sin(t * 3)
        by = lerp(380, cy, llega)
        s.append(f"<g opacity='{1 - grid:.2f}'>" + bacteria(bx, by, lerp(1.0, 0.55, crece), t, ang=lerp(-20, 0, llega),
                                                             brillo=seg(t, m[2] + 1.2, m[2] + 1.8) * (1 - crece * 0.5)) + "</g>")
    s.append(destellos(cx, cy, seg(t, m[3] + 0.6, m[3] + 2.4), 12, 360, "#ffffff"))
    # 85 de cada 100: 17 de 20 semillas son bacterias
    if grid > 0:
        s.append(f"<g opacity='{grid:.2f}'>")
        for i in range(20):
            col, fila = i % 10, i // 10
            x, y = 790 + col * 100, 500 + fila * 170 + 8 * math.sin(t * 2 + i)
            ap = seg(t, m[4] + 0.6 + i * 0.12, m[4] + 0.9 + i * 0.12)
            if ap <= 0:
                continue
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{42 * ap:.0f}' fill='#e8f7ff' stroke='{INK}' stroke-width='5'/>"
                     + "".join(f"<line x1='{x + 42 * ap * math.cos(math.radians(a)):.0f}' y1='{y + 42 * ap * math.sin(math.radians(a)):.0f}' "
                               f"x2='{x + 58 * ap * math.cos(math.radians(a)):.0f}' y2='{y + 58 * ap * math.sin(math.radians(a)):.0f}' stroke='#ffffff' stroke-width='6' stroke-linecap='round'/>"
                               for a in range(0, 360, 60)))
            if i in (6, 13, 18):   # polvo
                s.append(f"<path transform='translate({x:.0f},{y:.0f}) scale({ap * 1.4:.2f})' d='M-14 -8 L-4 -16 L12 -12 L16 4 L4 14 L-12 10 Z' fill='#9a7a5a' stroke='{INK}' stroke-width='4'/>")
            else:
                s.append(bacteria(x + 8 * ap, y, 0.4 * ap, t + i, cara=False))
        s.append("</g>")
    hx = lerp(-250, 430, seg(t, 0, 2.2)) - lerp(0, 120, grid)
    s.append(gorrin(hx, 600 + 16 * math.sin(t * 1.8), lerp(0.8, 0.65, grid), t, mira=(1, 0),
                    tiembla=1.0 - seg(t, m[1] - 0.5, m[1]), boca="tirita" if t < m[1] else ("o" if m[2] + 0.5 < t < m[3] + 2 else "sonrisa")))
    return "".join(s)


# ================= capítulo 2: una hora cayendo =================
def velocimetro(cx, cy, k, op, t):
    if op <= 0:
        return ""
    ang = lerp(-80, -62, k) + 3 * math.sin(t * 5)
    cols = ["#4fd36b", "#ffe14d", "#ff9a2e", "#e8382f"]
    arcos = []
    for i, c in enumerate(cols):
        a0, a1 = math.radians(180 + i * 45), math.radians(180 + (i + 1) * 45)
        arcos.append(f"<path d='M{150 * math.cos(a0):.1f} {150 * math.sin(a0):.1f} A150 150 0 0 1 {150 * math.cos(a1):.1f} {150 * math.sin(a1):.1f}' "
                     f"fill='none' stroke='{c}' stroke-width='34'/>")
    return (f"<g transform='translate({cx},{cy}) scale({0.6 + 0.4 * ease(op):.2f})' opacity='{op:.2f}'>"
            f"<path d='M-190 30 A190 190 0 0 1 190 30 Z' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            + "".join(arcos) +
            f"<line x1='0' y1='0' x2='0' y2='-130' stroke='{INK}' stroke-width='12' stroke-linecap='round' transform='rotate({ang:.1f})'/>"
            f"<circle r='18' fill='{INK}'/></g>")


def reloj(cx, cy, k, op):
    if op <= 0:
        return ""
    ang = 360 * k
    return (f"<g transform='translate({cx},{cy}) scale({0.6 + 0.4 * ease(op):.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 0 L0 -140 A140 140 0 {1 if ang > 180 else 0} 1 {140 * math.sin(math.radians(ang)):.1f} {-140 * math.cos(math.radians(ang)):.1f} Z' fill='#bfe6ff'/>"
            f"<circle r='150' fill='none' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle r='150' fill='#fff8e6' fill-opacity='0.35'/>"
            + "".join(f"<line x1='0' y1='-128' x2='0' y2='-108' stroke='{INK}' stroke-width='7' transform='rotate({a})'/>" for a in range(0, 360, 30))
            + f"<line x1='0' y1='0' x2='0' y2='-118' stroke='#e8382f' stroke-width='10' stroke-linecap='round' transform='rotate({ang:.1f})'/>"
            f"<line x1='0' y1='0' x2='0' y2='-70' stroke='{INK}' stroke-width='12' stroke-linecap='round' transform='rotate({30 * k:.1f})'/>"
            f"<circle r='14' fill='{INK}'/>"
            f"<rect x='-20' y='-188' width='40' height='30' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='7'/></g>")


def esc_caida(t, dur, m):
    s = [cielo("ci2", "#9db9df", "#eaf3fb")]
    for i in range(6):   # nubes que suben: estamos cayendo
        y = (220 + i * 260 - t * 70) % 1500 - 200
        x = 120 + (i * 433) % 1700
        s.append(nube(x, y, 1.0 + 0.3 * (i % 2), 0.8, "#ffffff", 6))
    s.append(nieve(t, 0.55, -0.4))
    suelo = seg(t, dur - 3.0, dur)
    if suelo > 0:
        s.append(f"<g transform='translate(0,{lerp(420, 0, suelo):.0f})'>{colinas_nevadas(t, 880)}</g>")
    # regla de altura
    s.append(f"<line x1='1700' y1='260' x2='1700' y2='860' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
             + "".join(f"<line x1='1680' y1='{260 + i * 60}' x2='1720' y2='{260 + i * 60}' stroke='{INK}' stroke-width='6'/>" for i in range(11)))
    s.append(nube(1700, 232, 0.35, 1.0, "#ffffff", 5))
    s.append(f"<path d='M1640 880 Q1700 850 1760 880 Z' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
    my = lerp(270, 850, seg(t, 0.3, dur - 0.5))
    s.append(f"<circle cx='1700' cy='{my:.0f}' r='26' fill='#5ab4e8' stroke='{INK}' stroke-width='6'/>" + copito(1700, my, 0.6, t * 40))
    # el copo cae despacito, balanceándose
    zoomk = seg(t, m[3], m[3] + 1.2)
    fx, fy = 900 + 70 * math.sin(t * 0.8), 540 + 20 * math.sin(t * 1.6)
    s.append(copo_grande(fx, fy, lerp(0.95, 1.2, zoomk), 15 * math.sin(t * 0.7)))
    vel = seg(t, m[1] - 0.2, m[1] + 0.6) * (1 - seg(t, m[2] - 0.4, m[2]))
    s.append(velocimetro(1330, 600, seg(t, m[1], m[1] + 2), vel, t))
    rk = seg(t, m[2] - 0.2, m[2] + 0.5) * (1 - seg(t, m[3] - 0.2, m[3] + 0.3))
    s.append(reloj(1330, 560, seg(t, m[2] + 0.3, m[2] + 3.6), rk))
    s.append(destellos(fx, fy, seg(t, m[3] + 0.2, m[3] + 1.8), 12, 300, "#ffffff"))
    gx = lerp(460, 520, seg(t, 0, 3)) + 30 * math.sin(t * 0.8 + 0.5)
    s.append(gorrin(gx, 600 + 18 * math.sin(t * 1.9), 0.75, t, ang=5 * math.sin(t * 1.3), mira=(1, 0),
                    cierra=(m[1] + 1.6 < t < m[1] + 2.4), boca="o" if m[2] < t < m[2] + 2.5 else "sonrisa"))
    return "".join(s)


# ================= capítulo 3: la nieve es transparente =================
def esc_blanca(t, dur, m):
    s = [cielo("ci3", "#5cb2f0", "#dff3ff")]
    sol = (1480, 250)
    s.append(f"<circle cx='{sol[0]}' cy='{sol[1]}' r='120' fill='#fff3a8' opacity='0.45'/>"
             f"<circle cx='{sol[0]}' cy='{sol[1]}' r='70' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nube(420, 230, 0.9, 1.0) + nube(900 + 20 * math.sin(t * 0.3), 300, 0.7, 1.0))
    s.append(colinas_nevadas(t, 740))
    for px, b, sc in ((140, 780, 0.9), (290, 770, 0.65), (1650, 760, 0.8), (1800, 780, 1.0)):
        s.append(pino(px, b, sc))
    # brillitos en la nieve
    for i in range(14):
        x, y = 200 + (i * 211) % 1600, 800 + (i * 67) % 150
        a = 0.5 + 0.5 * math.sin(t * 4 + i * 1.7)
        s.append(copito(x, y, 0.35, i * 20, a))
    lupa = seg(t, m[1] - 0.3, m[1] + 0.5) * (1 - seg(t, m[3] - 0.3, m[3] + 0.3))
    lx, ly, lr = 1100, 480, 200
    gx, gy = lerp(520, 700, seg(t, 0, 3)), lerp(260, 630, seg(t, 0, 2.6)) + 8 * math.sin(t * 1.5)
    manos = None
    if lupa > 0:
        hx, hy = lx - lr * 0.72, ly + lr * 0.72
        ex, ey = hx - 110, hy + 110
        manos = ((-158, 40 + 10 * math.sin(t * 2.4)), ((ex - gx) / 0.8, (ey - gy) / 0.8))
        sc = 0.4 + 0.6 * ease(lupa)
        dentro = (f"<rect x='{lx - lr}' y='{ly - lr}' width='{2 * lr}' height='{2 * lr}' fill='#a8dcff'/>"
                  f"<path d='M{lx - lr} {ly + 120} Q{lx} {ly + 40} {lx + lr} {ly + 90} L{lx + lr} {ly + lr} L{lx - lr} {ly + lr} Z' fill='#2f8a4e' opacity='0.9'/>"
                  f"<circle cx='{lx + 90}' cy='{ly - 80}' r='36' fill='#e8382f' stroke='{INK}' stroke-width='5'/>"
                  + copo_grande(lx, ly, 0.85, 10 * math.sin(t * 0.6), 1.0, vidrio=True))
        s.append(f"<g opacity='{min(1, lupa * 2):.2f}' transform='translate({lx},{ly}) scale({sc:.2f}) translate({-lx},{-ly})'>"
                 f"<defs><clipPath id='lente'><circle cx='{lx}' cy='{ly}' r='{lr}'/></clipPath></defs>"
                 f"<line x1='{hx:.0f}' y1='{hy:.0f}' x2='{ex:.0f}' y2='{ey:.0f}' stroke='{INK}' stroke-width='44' stroke-linecap='round'/>"
                 f"<line x1='{hx:.0f}' y1='{hy:.0f}' x2='{ex:.0f}' y2='{ey:.0f}' stroke='#8a5a3a' stroke-width='28' stroke-linecap='round'/>"
                 f"<g clip-path='url(#lente)'>{dentro}</g>"
                 f"<circle cx='{lx}' cy='{ly}' r='{lr}' fill='none' stroke='{INK}' stroke-width='34'/>"
                 f"<circle cx='{lx}' cy='{ly}' r='{lr}' fill='none' stroke='#c9ced6' stroke-width='18'/>"
                 f"<path d='M{lx - 120} {ly - 90} Q{lx - 80} {ly - 150} {lx - 10} {ly - 160}' fill='none' stroke='#ffffff' stroke-width='12' stroke-linecap='round' opacity='0.8'/></g>")
        s.append(destellos(lx, ly, seg(t, m[1] + 0.4, m[1] + 2.0), 12, 280, "#ffffff"))
    # la luz rebota en los cristales y sale blanca (frase 3)
    luz = seg(t, m[3] - 0.2, m[3] + 1.6)
    if luz > 0:
        P = (1180, 790)
        for i, c in enumerate(("#e8382f", "#ff9a2e", "#ffe14d", "#4fd36b", "#3a8dff", "#8a5aff")):
            sx, sy = sol[0] - 40 + i * 16, sol[1] + 60
            ex, ey = lerp(sx, P[0] - 50 + i * 20, luz), lerp(sy, P[1], luz)
            s.append(f"<line x1='{sx}' y1='{sy}' x2='{ex:.0f}' y2='{ey:.0f}' stroke='{c}' stroke-width='14' stroke-linecap='round' opacity='0.9'/>")
        sale = seg(t, m[3] + 1.4, m[3] + 3.0)
        if sale > 0:
            for i, a in enumerate((-150, -125, -100, -75, -50, -30)):
                L = 380 * sale
                ex, ey = P[0] + L * math.cos(math.radians(a)), P[1] + L * math.sin(math.radians(a))
                s.append(f"<line x1='{P[0]}' y1='{P[1]}' x2='{ex:.0f}' y2='{ey:.0f}' stroke='{INK}' stroke-width='22' stroke-linecap='round' opacity='0.25'/>"
                         f"<line x1='{P[0]}' y1='{P[1]}' x2='{ex:.0f}' y2='{ey:.0f}' stroke='#ffffff' stroke-width='14' stroke-linecap='round'/>")
        for i in range(5):
            s.append(copo_grande(P[0] - 90 + i * 45, P[1] + 10 - (i % 2) * 20, 0.18, t * 20 + i * 13, 1.0))
        s.append(destellos(P[0], P[1] - 40, seg(t, m[3] + 1.4, m[3] + 2.8), 12, 200, "#ffffff"))
    s.append(gorrin(gx, gy, 0.8, t, mira=(1, -0.3) if lupa > 0.3 else (1, 0), manos=manos,
                    boca="o" if m[1] + 0.4 < t < m[2] + 1 else "sonrisa"))
    s.append(nieve(t, 0.35, 0.5, 0.7))
    return "".join(s)


# ================= capítulo 4: nieve rosa de sandía =================
def sandia(x, y, s, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-70 0 A70 70 0 0 0 70 0 Z' fill='#2f8a4e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-58 0 A58 58 0 0 0 58 0 Z' fill='#d8f5b0'/>"
            f"<path d='M-50 0 A50 50 0 0 0 50 0 Z' fill='#ff4f6d'/>"
            + "".join(f"<ellipse cx='{dx}' cy='{dy}' rx='4' ry='7' fill='{INK}'/>" for dx, dy in ((-24, 14), (0, 26), (24, 14), (-10, 36), (12, 38)))
            + f"<path d='M-70 0 L70 0' stroke='{INK}' stroke-width='7' stroke-linecap='round'/></g>")


def esc_rosa(t, dur, m):
    s = [cielo("ci4", "#4aa6ee", "#cdeeff")]
    sol = seg(t, m[4] - 0.2, m[4] + 1.2)
    s.append(f"<circle cx='1540' cy='230' r='{90 + 60 * sol:.0f}' fill='#fff3a8' opacity='{0.4 + 0.3 * sol:.2f}'/>"
             f"<circle cx='1540' cy='230' r='66' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(montana(520, 700, 520, 430, "#f7fbff") + montana(1250, 700, 560, 380, "#f7fbff"))
    rosa = seg(t, m[1] - 0.3, m[1] + 1.5)
    derrite = seg(t, m[4] + 0.2, m[4] + 3.0)
    base = mix("#f7fbff", "#ffc2d1", rosa)
    y0 = 640 + 30 * derrite
    s.append(f"<path d='M0 {y0 + 40:.0f} Q480 {y0 - 40:.0f} 960 {y0:.0f} T1920 {y0 - 10:.0f} L1920 1080 L0 1080 Z' fill='{base}' stroke='{INK}' stroke-width='{LW}'/>")
    if rosa > 0:
        for i, (px, py, rx, ry) in enumerate(((300, 760, 200, 50), (820, 720, 240, 45), (1400, 750, 260, 55), (600, 880, 300, 60), (1200, 900, 280, 55), (1750, 840, 160, 45))):
            s.append(f"<ellipse cx='{px}' cy='{py + 20 * derrite:.0f}' rx='{rx * rosa:.0f}' ry='{ry * rosa:.0f}' fill='#ff7fa0' opacity='{0.75 * rosa:.2f}'/>")
    if derrite > 0:   # regueros de agua del deshielo
        for i in range(6):
            x = 220 + i * 290
            k = ((t * 0.8 + i * 0.3) % 1)
            s.append(f"<path d='M{x} {y0 + 30:.0f} q20 60 -10 120 q-25 50 10 110' fill='none' stroke='#5ab4e8' stroke-width='10' stroke-linecap='round' opacity='{0.8 * derrite:.2f}'/>"
                     f"<circle cx='{x + 5}' cy='{y0 + 40 + k * 220:.0f}' r='9' fill='#bfe6ff' stroke='#2a6fa8' stroke-width='3' opacity='{derrite * (1 - k):.2f}'/>")
    # algas vistas de cerca (frase 2)
    zoomk = seg(t, m[2] - 0.2, m[2] + 0.7) * (1 - seg(t, m[3] + 0.2, m[3] + 0.8))
    if zoomk > 0:
        cx, cy, r = 1260, 470, 175
        celulas = "".join(
            f"<g transform='translate({cx + dx:.0f},{cy + dy:.0f}) rotate({t * 20 + i * 40:.0f})'><circle r='{rr}' fill='#d8334a' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='{-rr * 0.3:.1f}' cy='{-rr * 0.3:.1f}' r='{rr * 0.25:.1f}' fill='#ff8a9a'/><circle cx='{rr * 0.3:.1f}' cy='{rr * 0.2:.1f}' r='{rr * 0.18:.1f}' fill='#8a1a2a'/></g>"
            for i, (dx, dy, rr) in enumerate(((-70, -60, 30), (40, -80, 26), (90, 10, 32), (-20, 20, 34), (-90, 60, 26), (30, 95, 28), (110, 100, 22), (-120, -10, 20))))
        s.append(f"<g opacity='{zoomk:.2f}' transform='translate({cx},{cy}) scale({0.5 + 0.5 * ease(zoomk):.2f}) translate({-cx},{-cy})'>"
                 f"<path d='M{cx - 60} {cy + r - 10} L1180 760 L{cx + 60} {cy + r - 10}' fill='#ffffff' fill-opacity='0.35' stroke='{INK}' stroke-width='5'/>"
                 f"<defs><clipPath id='zalg'><circle cx='{cx}' cy='{cy}' r='{r}'/></clipPath></defs>"
                 f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#ffe4ea'/>"
                 f"<g clip-path='url(#zalg)'>{celulas}</g>"
                 f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{INK}' stroke-width='{LW}'/></g>")
    # la sandía y el olfato (frase 3)
    sn = seg(t, m[3] - 0.1, m[3] + 0.6) * (1 - seg(t, m[4] - 0.6, m[4]))
    huele = m[3] + 0.4 < t < m[3] + 1.8
    niega = seg(t, m[3] + 1.8, m[3] + 2.2) * (1 - seg(t, m[4] - 0.5, m[4]))
    gx = 330 + 30 * math.sin(t * 0.7) + lerp(0, 1900, seg(t, m[5] + 0.8, dur))
    gy = 500 + 18 * math.sin(t * 1.8)
    if sn > 0:
        s.append(sandia(gx + 200, gy - 40 + 10 * math.sin(t * 2), 0.9, sn))
        for i in range(3):   # olorcito
            k = ((t * 0.7 + i / 3) % 1)
            s.append(f"<path d='M{gx + 150 - k * 60:.0f} {gy - 60 - i * 18:.0f} q-15 -12 0 -24 q15 -12 0 -24' fill='none' stroke='#ff7fa0' stroke-width='6' stroke-linecap='round' opacity='{sn * (1 - k):.2f}'/>")
    s.append(gorrin(gx, gy, 0.78, t, ang=14 * math.sin(t * 14) * niega + 8 * seg(t, m[5] + 0.8, dur),
                    mira=(1, 0.3) if rosa > 0.5 else (1, 0), cierra=huele,
                    boca="o" if (m[1] < t < m[1] + 2) or niega > 0.5 else "sonrisa"))
    return "".join(s)


# ================= capítulo 5: 29 metros de nieve =================
def edificio(x, base, w, pisos, hp, t):
    top = base - pisos * hp
    g = [f"<rect x='{x}' y='{top}' width='{w}' height='{pisos * hp}' fill='#c96f4a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='{x - 12}' y='{top - 22}' width='{w + 24}' height='24' fill='#8a4a32' stroke='{INK}' stroke-width='7'/>"]
    for p in range(pisos):
        for c in range(4):
            wx, wy = x + 22 + c * (w - 44) / 4 + 4, top + p * hp + 12
            lit = (p * 3 + c) % 4 != 0
            g.append(f"<rect x='{wx:.0f}' y='{wy}' width='{(w - 44) / 4 - 14:.0f}' height='{hp - 22}' rx='4' fill='{'#ffe58a' if lit else '#5a6a8a'}' stroke='{INK}' stroke-width='4'/>")
    return "".join(g)


def esc_baker(t, dur, m):
    s = [cielo("ci5", "#7f9cc4", "#e3edf7")]
    s.append(nube(300, 180, 1.3, 0.9, "#dfe7f2") + nube(1500 + 20 * math.sin(t * 0.3), 150, 1.1, 0.9, "#dfe7f2"))
    # monte Baker: gran volcán nevado
    s.append(f"<path d='M-80 880 L340 420 Q420 330 520 320 Q600 318 660 360 L1180 880 Z' fill='#9aa3b4' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M250 520 L340 420 Q420 330 520 320 Q600 318 660 360 L790 490 L720 470 L660 520 L580 470 L500 530 L420 480 L340 540 Z' fill='#f7fbff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M600 330 L780 480 L720 470 Z' fill='#d3e2f0'/>")
    s.append(f"<path d='M0 880 Q480 850 960 875 T1920 870 L1920 1080 L0 1080 Z' fill='#f7fbff' stroke='{INK}' stroke-width='{LW}'/>")
    # edificio de 10 pisos
    bx, base, bw, hp = 1180, 880, 300, 46
    s.append(edificio(bx, base, bw, 10, hp, t))
    # la nieve se amontona
    k = 0.12 * seg(t, m[1], m[2] - 0.2) + 0.85 * seg(t, m[2] - 0.2, m[3] + 1.2)
    alto = 10 * hp * k
    if alto > 2:
        yt = base - alto
        ola = " ".join(f"Q{bx - 30 + i * 45 + 22:.0f} {yt - 14 * (1 if i % 2 else -0.4):.0f} {bx - 30 + (i + 1) * 45:.0f} {yt:.0f}" for i in range(8))
        ab = 60 + alto * 0.45
        s.append(f"<path d='M{bx - 30 - ab:.0f} {base + 5} Q{bx - 40} {base - alto * 0.15:.0f} {bx - 30} {yt:.0f} {ola} Q{bx + bw + 40} {base - alto * 0.15:.0f} {bx + bw + 30 + ab:.0f} {base + 5} Z' "
                 f"fill='#ffffff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        s.append(f"<path d='M{bx - 60} {yt + 40:.0f} Q{bx + 150} {yt + 70:.0f} {bx + bw + 60} {yt + 40:.0f}' fill='none' stroke='#cfe0f0' stroke-width='10' stroke-linecap='round'/>")
    # regla de 0 a 30 m
    rx = 1600
    s.append(f"<line x1='{rx}' y1='{base}' x2='{rx}' y2='{base - 10 * hp}' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
             + "".join(f"<line x1='{rx - 18}' y1='{base - i * hp}' x2='{rx + 18}' y2='{base - i * hp}' stroke='{INK}' stroke-width='6'/>" for i in range(11)))
    if alto > 2:
        s.append(f"<path d='M{rx + 26} {base - alto:.0f} l30 -18 l0 36 Z' fill='#e8382f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    s.append(destellos(bx + bw / 2, base - alto, seg(t, m[3] + 0.2, m[3] + 2.0), 14, 260, "#ffffff"))
    fuerte = seg(t, m[1] - 0.5, m[1] + 0.5) * (1 - seg(t, m[4] - 0.5, m[4] + 1))
    s.append(nieve(t, 0.55 + 0.4 * fuerte, 1.0 + 2.5 * fuerte, 1.0 + 0.5 * fuerte))
    s.append(gorrin(380 + 20 * math.sin(t * 0.6), 620 + 16 * math.sin(t * 1.7), 0.75, t, mira=(1, -0.5 * k),
                    boca="o" if m[2] < t < m[4] else "sonrisa", guino=(m[4] + 1.0 < t < m[4] + 1.4),
                    tiembla=0.6 * fuerte * (1 - seg(t, m[2], m[2] + 0.2))))
    return "".join(s)


# ================= despedida =================
def esc_final(t, dur, m):
    k = seg(t, 0, 4)
    s = [cielo("cif", mix("#2a4a8a", "#ff9a7a", k), mix("#a8c8ec", "#ffe2b0", k))]
    s.append(f"<circle cx='960' cy='{lerp(560, 640, k):.0f}' r='110' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(colinas_nevadas(t, 760, "#fff6f0", "#f3dfe0"))
    for px, b, sc in ((120, 800, 0.9), (260, 790, 0.6), (1680, 780, 0.75), (1830, 800, 0.95)):
        s.append(pino(px, b, sc))
    ex = lerp(380, 520, seg(t, 0, 3)) + 20 * math.sin(t * 1.3)
    ey = lerp(-220, 520, seg(t, 0, 3.2)) + 20 * math.sin(t * 2.2)
    s.append(gorrin(ex, ey, 0.8, t, ang=6 * math.sin(t * 1.7), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=(0.8, -0.2)))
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
    s.append(copos_cayendo(t, 0.7, 0.8))
    s.append(nieve(t, 0.5))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Una bacteria dentro de un copo de nieve?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que dentro de un copo de nieve puede esconderse… una bacteria?",
                "Hoy la seguimos, desde la nube hasta el suelo, con Gorrín, nuestro gorro volador.",
                "Y la última parada… ¡una nevada capaz de tapar un edificio!",
                "Suscríbete para no perderte ningún viaje."]},
    {"titulo": "1. La bacteria que fabrica nieve", "escena": esc_nube, "tarjeta": "CAPÍTULO 1 · EL CORAZÓN DEL COPO",
     "frases": ["Primera parada: dentro de una nube, a varios kilómetros de altura. ¡Qué frío hace aquí!",
                "Las gotitas de agua no se congelan fácilmente: necesitan una semilla, una motita a la que agarrarse.",
                "Puede ser una mota de polvo… ¡o una bacteria, como esta!",
                "Con ella, el hielo empieza a crecer a solo unos dos grados bajo cero, y nace el copo.",
                "En algunas nevadas, hasta ochenta y cinco de cada cien semillas de hielo eran bacterias."],
     "grandes": {2: "¡UNA BACTERIA!", 4: "85 DE CADA 100"}},
    {"titulo": "2. Una hora cayendo", "escena": esc_caida, "tarjeta": "CAPÍTULO 2 · EL VIAJE MÁS LENTO",
     "frases": ["El copo crece, se vuelve pesado… y empieza a caer. Gorrín lo acompaña.",
                "Pero va despacito, flotando, a unos dos kilómetros y medio por hora: ¡más lento que tú andando!",
                "Por eso, desde la nube hasta el suelo, un copo puede tardar alrededor de una hora.",
                "¡Una hora entera de viaje para un trocito de hielo que cabe en la punta de tu dedo!"],
     "grandes": {1: "2,4 km/h", 2: "1 HORA"}, "extra": 0.8},
    {"titulo": "3. La nieve no es blanca", "escena": esc_blanca, "tarjeta": "CAPÍTULO 3 · EL SECRETO DEL BLANCO",
     "frases": ["¡Aterrizamos! El suelo está cubierto por un manto blanquísimo.",
                "Pero Gorrín mira un copo con su lupa… y sorpresa: ¡es transparente, como el cristal!",
                "El hielo de la nieve no es blanco.",
                "Lo que pasa es que millones de cristalitos rebotan la luz del sol en todas direcciones…",
                "y todos los colores juntos se ven blancos."],
     "grandes": {1: "¡TRANSPARENTE!"}, "extra": 0.8},
    {"titulo": "4. Nieve rosa con olor a sandía", "escena": esc_rosa, "tarjeta": "CAPÍTULO 4 · NIEVE DE SANDÍA",
     "frases": ["Volamos ahora a lo alto de las montañas, donde la nieve aguanta hasta el verano.",
                "Y aquí… ¡la nieve es rosa! Como si alguien hubiera derramado zumo de sandía.",
                "La pintan unas algas diminutas que viven en la nieve y tienen un pigmento rojo.",
                "Dicen que hasta huele un poco a sandía… ¡pero no se come!",
                "Además, la nieve rosa refleja menos sol, así que se derrite antes.",
                "Pero lo más increíble nos espera en otra montaña…"],
     "grandes": {1: "¡NIEVE ROSA!"}},
    {"titulo": "5. Una nevada de 29 metros", "escena": esc_baker, "tarjeta": "CAPÍTULO 5 · LA GRAN NEVADA",
     "frases": ["Última parada: el monte Baker, un volcán nevado de Estados Unidos.",
                "En el invierno de mil novecientos noventa y ocho a noventa y nueve cayó aquí la mayor nevada jamás medida en Estados Unidos.",
                "En total, ¡veintinueve metros de nieve!",
                "Si se apilara sin aplastarse, taparía un edificio de casi diez pisos.",
                "Y todo empezó con copos que caían despacito, uno a uno."],
     "grandes": {2: "29 METROS", 3: "¡CASI 10 PISOS!"}, "extra": 0.8},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje con los copos de nieve.",
                "Si te ha gustado, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Cada día, una historia nueva llena de curiosidades… ¡y Gorrín ya se está abrigando para la próxima!",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
