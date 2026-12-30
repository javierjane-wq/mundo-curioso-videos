"""Episodio: "Viaje a los secretos de los dinosaurios" con Cascarín, un huevo viajero del tiempo (original).

Datos (verificados el 30-12-2026):
- Terizinosaurio (Therizinosaurus, Mongolia, hace unos 70 millones de años): sus garras de las manos medían
  unos 50 cm («At 50 centimetres long, Therizinosaurus's hand claws were enormous»; más de 50 cm, unos 52 cm
  el hueso de la garra) y se cree que son las más largas de cualquier animal terrestre conocido; era herbívoro;
  hasta unos 9-10 m de largo. Los primeros restos se hallaron en 1948 (expedición mongola al desierto de Gobi)
  y Evgeny Maleev (1954) creyó que eran de un gran reptil parecido a una tortuga (Natural History Museum de
  Londres, Dino Directory «Therizinosaurus»; Wikipedia «Therizinosaurus»; IFLScience 20-10-2026).
- Oviraptor: en 1923 George Olsen (AMNH) halló el primer esqueleto encima de un nido de huevos en el desierto
  de Gobi (Mongolia); Henry F. Osborn (1924) lo llamó Oviraptor philoceratops («atrapa-huevos») porque creyó
  que robaba huevos de Protoceratops; en 1993 el equipo de Mark Norell (AMNH) encontró un embrión de
  oviraptórido dentro de uno de esos huevos (Norell et al., Science 1994) y luego adultos echados sobre su
  nido, con los brazos rodeándolo, empollando como las aves (Norell et al., Nature 1995; Clark, Norell y
  Chiappe 1999): no era un ladrón sino un progenitor que cuidaba la puesta (Embryo Project Encyclopedia,
  Arizona State University, «Oviraptor philoceratops Dinosaurs», 2015).
- Borealopelta markmitchelli: nodosaurio (dinosaurio acorazado) hallado en marzo de 2011 por el operador de
  maquinaria Shawn Funk en la mina Millennium de Suncor (arenas bituminosas, cerca de Fort McMurray, Alberta,
  Canadá); unos 110 millones de años, unos 5,5 m y 1.300 kg; se hundió boca arriba en el mar y se conservó
  en tres dimensiones con su armadura y piel, «como si estuviera vivo ayer»; conserva su última comida
  (sobre todo helechos, con algo de carbón vegetal) y pigmentos que indican un color marrón rojizo con
  contrasombreado (más oscuro por encima): camuflaje que indica que tenía depredadores pese a su tamaño
  (National Geographic 2020; Wikipedia «Borealopelta»; CBC «The Nature of Things»).
- Tyrannosaurus rex: mordisco de hasta 34.522 N (unos 35.000 newtons, unas 7.800 libras), más del doble que el
  mayor medido en un ser vivo, un cocodrilo marino (16.414 N); presiones de diente de hasta 2.974 MPa; dientes
  laterales con corona de hasta 18 cm; trituraba huesos, y sus coprolitos (cacas fosilizadas) contienen
  cientos de fragmentos de hueso (Gignac y Erickson, Scientific Reports 2017; Science News 2017; NPR 17-05-2017).
- Cola de dinosaurio en ámbar: en 2015 el paleontólogo Lida Xing (Universidad de Geociencias de China) la
  encontró en un mercado de ámbar de Myitkyina (Myanmar); el ámbar, del tamaño y forma de un orejón (albaricoque
  seco), se tomó por una inclusión vegetal y estaba destinado a joya; tiene unos 99 millones de años y guarda
  8 vértebras de la cola de un celurosaurio joven, no soldadas en pigostilo como en las aves, con plumas color
  castaño por encima y claras o blancas por debajo, y restos de hierro ferroso que quedan de la hemoglobina de
  su sangre (Xing et al., Current Biology 2016; Universidad de Bristol 08-12-2016; National Geographic 2016).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-30-historia"
TITULO = "Viaje a los secretos de los dinosaurios"
VOZ = "em_santa"
VELOCIDAD = 0.96
MUSICA = 53

W, H = 1920, 1080
rng = np.random.default_rng(30)
POLVO = [(rng.uniform(0, W), rng.uniform(250, 900), rng.uniform(3, 7), rng.uniform(20, 60)) for _ in range(30)]
ARENA = [(rng.uniform(0, W), rng.uniform(300, 900), rng.uniform(2, 5), rng.uniform(80, 200)) for _ in range(40)]
FRAG = [(rng.uniform(-1, 1), rng.uniform(0.4, 1.0), rng.uniform(12, 30), rng.uniform(0, 360)) for _ in range(16)]
CONFETI = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.5, 1.2), ["#ffd23f", "#ff5a8a", "#5ac8ff", "#7be07b", "#ff8a3d"][i % 5]) for i in range(30)]
CHISPAS = [(rng.uniform(0, 2 * math.pi), rng.uniform(60, 200), rng.uniform(0, 1)) for _ in range(24)]


def C(sil, col):
    return sil if sil else col


# ================= piezas comunes =================
def cielo(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def nube(x, y, sc, op=1.0, col="#fff"):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def nubes(t, ys=(250, 190, 330), vel=14, col="#fff"):
    s = []
    for i, (cx, sc) in enumerate([(300, 1.2), (1000, 0.9), (1650, 1.0)]):
        x = (cx + t * vel * (1 + i * 0.3)) % 2300 - 300
        s.append(nube(x, ys[i], sc, 0.95, col))
    return "".join(s)


def suelo(y, col, col2=None):
    col2 = col2 or mix(col, "#000000", 0.18)
    return (f"<path d='M0 {y} Q300 {y - 25} 640 {y - 5} T1280 {y - 10} T1920 {y} L1920 1080 L0 1080 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M0 {y + 90} Q320 {y + 65} 700 {y + 85} T1400 {y + 80} T1920 {y + 90} L1920 1080 L0 1080 Z' fill='{col2}'/>")


def colinas(y, col, t=0.0):
    return (f"<path d='M0 {y} Q200 {y - 70} 420 {y - 20} T900 {y - 30} T1400 {y - 20} T1920 {y - 40} L1920 {y + 120} L0 {y + 120} Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='6'/>")


def helecho(x, y, s, t, col="#4caf50", fase=0.0):
    """Mata de helecho: hojas largas y puntiagudas en abanico que se mecen."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    osc = mix(col, "#000000", 0.25)
    for i, a in enumerate((-62, -35, -10, 14, 40, 64)):
        aa = a + 5 * math.sin(t * 1.3 + i + fase)
        g.append(f"<g transform='rotate({aa:.1f})'>"
                 f"<path d='M0 0 Q-34 -110 0 -230 Q34 -110 0 0 Z' fill='{col if i % 2 else osc}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M0 -10 L0 -215' stroke='{INK}' stroke-width='4'/>"
                 + "".join(f"<path d='M0 {-40 - k * 36} l{-16 + 2 * k} -14 M0 {-40 - k * 36} l{16 - 2 * k} -14' stroke='{INK}' stroke-width='3'/>" for k in range(5))
                 + "</g>")
    g.append("</g>")
    return "".join(g)


def cica(x, y, s, t, col="#3f9a48", tronco="#8d6e4a"):
    """Cícada: tronco con escamas y corona de hojas."""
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
    """Araucaria: tronco alto y pisos de ramas planas."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>",
         f"<rect x='-16' y='-420' width='32' height='420' fill='#7a5638' stroke='{INK}' stroke-width='{LW}'/>"]
    for k, (yy, ww) in enumerate(((-420, 90), (-350, 140), (-280, 170), (-210, 190))):
        sw = 4 * math.sin(t * 0.9 + k)
        g.append(f"<path d='M{-ww} {yy + 30 + sw:.0f} Q0 {yy - 40} {ww} {yy + 30 - sw:.0f} Q0 {yy + 10} {-ww} {yy + 30 + sw:.0f} Z' "
                 f"fill='{col if k % 2 else mix(col, '#000000', 0.15)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def volcan(x, base, t, h=330, w=300, col="#a8745a"):
    s = [f"<path d='M{x - w} {base} L{x - 40} {base - h} L{x + 40} {base - h} L{x + w} {base} Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>",
         f"<path d='M{x - 40} {base - h} L{x + 40} {base - h} L{x + 25} {base - h + 40} L{x + 5} {base - h + 22} L{x - 20} {base - h + 48} Z' fill='#ff6b35' stroke='{INK}' stroke-width='5'/>"]
    for i in range(5):
        k = (t * 0.15 + i / 5) % 1
        s.append(f"<circle cx='{x + 70 * k + 20 * math.sin(k * 6):.0f}' cy='{base - h - 20 - k * 260:.0f}' r='{22 + k * 55:.0f}' fill='#8a7a74' opacity='{0.6 * (1 - k):.2f}'/>")
    return "".join(s)


def pterosaurio(x, y, s, t, col="#5b3f6e", fase=0.0):
    f = 26 * math.sin(t * 5 + fase)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-120 {f:.0f} Q-55 -28 0 0 Q55 -28 120 {f:.0f} Q55 -6 0 10 Q-55 -6 -120 {f:.0f} Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M0 0 L42 -6 L36 4 Z M4 -4 L-26 -22 L2 -10 Z' fill='{col}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/></g>")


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


def flash(k, col="#fff6d0", fuerza=0.7):
    if k <= 0 or k >= 1:
        return ""
    return f"<rect width='{W}' height='{H}' fill='{col}' opacity='{fuerza * math.sin(math.pi * k):.2f}'/>"


def portal(x, y, k, t, r=170):
    """Remolino del tiempo por el que viaja Cascarín (k de 0 a 1)."""
    if k <= 0.01:
        return ""
    s = [f"<g transform='translate({x:.0f},{y:.0f}) scale({k:.3f})'>"]
    s.append(f"<circle r='{r}' fill='#2b1b5c' opacity='0.85'/>")
    for i, c in enumerate(["#9b5de5", "#00bbf9", "#f15bb5", "#fee440", "#00f5d4"]):
        a = (t * 240 + i * 72) % 360
        rr = r * (1 - i * 0.17)
        s.append(f"<path transform='rotate({a:.0f})' d='M{rr:.0f} 0 A{rr:.0f} {rr:.0f} 0 0 1 {-rr * 0.5:.0f} {rr * 0.87:.0f}' fill='none' "
                 f"stroke='{c}' stroke-width='16' stroke-linecap='round'/>")
    s.append(f"<circle r='{r}' fill='none' stroke='{INK}' stroke-width='{LW}'/></g>")
    return "".join(s)


def corazon(x, y, s, op):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 18 C-30 -6 -22 -30 0 -16 C22 -30 30 -6 0 18 Z' "
            f"fill='#ff5a8a' stroke='{INK}' stroke-width='5' opacity='{op:.2f}'/>")


def lupa(x, y, r, contenido, fondo="#fff8e6", op=1.0, id_="lu"):
    """Círculo de aumento con mango; `contenido` se dibuja centrado en (0,0) y recortado al círculo."""
    if op <= 0.01:
        return ""
    return (f"<g transform='translate({x:.0f},{y:.0f})' opacity='{op:.2f}'>"
            f"<defs><clipPath id='{id_}'><circle r='{r - 6}'/></clipPath></defs>"
            f"<path d='M{r * 0.7:.0f} {r * 0.7:.0f} L{r * 1.2:.0f} {r * 1.2:.0f}' stroke='{INK}' stroke-width='34' stroke-linecap='round'/>"
            f"<path d='M{r * 0.7:.0f} {r * 0.7:.0f} L{r * 1.2:.0f} {r * 1.2:.0f}' stroke='#8d5a3b' stroke-width='20' stroke-linecap='round'/>"
            f"<circle r='{r}' fill='{fondo}'/>"
            f"<g clip-path='url(#{id_})'>{contenido}</g>"
            f"<circle r='{r}' fill='none' stroke='{INK}' stroke-width='{LW + 3}'/>"
            f"<circle r='{r - 12}' fill='none' stroke='#ffffff' stroke-width='5' opacity='0.5'/>"
            f"<path d='M{-r * 0.55:.0f} {-r * 0.3:.0f} Q{-r * 0.5:.0f} {-r * 0.6:.0f} {-r * 0.2:.0f} {-r * 0.65:.0f}' fill='none' stroke='#fff' stroke-width='9' stroke-linecap='round' opacity='0.7'/></g>")


def pensar(x, y, k, contenido, rx=230, ry=150, hacia=(0, 0)):
    """Bocadillo de pensamiento (nube blanca) con burbujitas hacia el punto `hacia`."""
    if k <= 0.01:
        return ""
    e = 0.4 + 0.6 * ease(k)
    s = [f"<g opacity='{min(1, k * 2):.2f}'>"]
    hx, hy = hacia
    for i, rr in enumerate((12, 20, 30)):
        f = (i + 1) / 4
        s.append(f"<circle cx='{lerp(hx, x, f):.0f}' cy='{lerp(hy, y + ry * 0.7, f):.0f}' r='{rr * e:.0f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<g transform='translate({x:.0f},{y:.0f}) scale({e:.3f})'>")
    for (cx, cy, r) in ((-rx * 0.55, 0, ry * 0.7), (rx * 0.55, 0, ry * 0.7), (0, -ry * 0.35, ry * 0.8), (0, ry * 0.3, ry * 0.75)):
        s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}' fill='#fff' stroke='{INK}' stroke-width='7'/>")
    for (cx, cy, r) in ((-rx * 0.55, 0, ry * 0.7), (rx * 0.55, 0, ry * 0.7), (0, -ry * 0.35, ry * 0.8), (0, ry * 0.3, ry * 0.75)):
        s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r - 6:.0f}' fill='#fff'/>")
    s.append(contenido + "</g></g>")
    return "".join(s)


# ================= Cascarín, el protagonista =================
def cascarin(x, y, s, t, ang=0.0, guino=False, mira=0.0, vuelo=1.0, sorpresa=0.0, tapa_nariz=0.0, op=1.0):
    """Cascarín: huevo de color crema con motas turquesa, cinturón dorado en zigzag (como una cáscara rajada) con un
    relojito, dos ojos grandes, alitas y una hélice en la punta. vuelo=0 saca las patitas y se posa en el suelo."""
    if op <= 0.01:
        return ""
    parp = 0.12 if (t % 3.6) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    if vuelo < 0.6:
        g.append(f"<ellipse cx='0' cy='2' rx='95' ry='13' fill='#000' opacity='{0.16 * (1 - vuelo / 0.6):.2f}'/>")
    # patitas
    py = lerp(0, -28, vuelo)
    for sx in (-1, 1):
        g.append(f"<path d='M{sx * 32} -52 L{sx * 40} {py - 8:.0f}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<path d='M{sx * 32} -52 L{sx * 40} {py - 8:.0f}' stroke='#ffb703' stroke-width='7' stroke-linecap='round'/>"
                 f"<ellipse cx='{sx * 50}' cy='{py - 6:.0f}' rx='28' ry='12' fill='#ff7a3d' stroke='{INK}' stroke-width='6'/>")
    # alitas que aletean
    al = 22 * math.sin(t * 9) * (0.4 + 0.6 * vuelo)
    for sx in (-1, 1):
        g.append(f"<g transform='translate({sx * 96},-160) rotate({sx * (-20 - al):.1f})'>"
                 f"<path d='M0 0 Q{sx * 70} -40 {sx * 80} 10 Q{sx * 40} 22 0 14 Z' fill='#7fd1c7' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # cuerpo de huevo
    g.append(f"<path d='M0 -300 C62 -300 100 -205 100 -150 C100 -80 58 -40 0 -40 C-58 -40 -100 -80 -100 -150 C-100 -205 -62 -300 0 -300 Z' "
             f"fill='#fff3d6' stroke='{INK}' stroke-width='{LW}'/>")
    for (mx, my, r) in ((-55, -238, 10), (58, -222, 8), (-74, -96, 8), (66, -90, 10), (18, -278, 6), (-30, -62, 6), (40, -60, 5)):
        g.append(f"<circle cx='{mx}' cy='{my}' r='{r}' fill='#7fd1c7'/>")
    g.append(f"<path d='M-46 -268 Q-70 -230 -74 -195' fill='none' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='0.9'/>")
    # cinturón dorado en zigzag con un relojito
    g.append(f"<path d='M-99 -132 L-75 -152 L-50 -132 L-25 -152 L0 -132 L25 -152 L50 -132 L75 -152 L99 -134 L98 -112 Q0 -96 -98 -112 Z' "
             f"fill='#ffb703' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<circle cx='0' cy='-78' r='22' fill='#fff8e6' stroke='{INK}' stroke-width='5'/>"
             f"<line x1='0' y1='-78' x2='0' y2='-94' stroke='#e63946' stroke-width='5' stroke-linecap='round' transform='rotate({(t * 300) % 360:.0f},0,-78)'/>"
             f"<line x1='0' y1='-78' x2='10' y2='-78' stroke='{INK}' stroke-width='5' stroke-linecap='round' transform='rotate({(t * 25) % 360:.0f},0,-78)'/>"
             f"<circle cx='0' cy='-78' r='4' fill='{INK}'/>")
    # cara
    for ex in (-32, 32):
        ojo = 0.25 if tapa_nariz > 0.5 else parp
        g.append(f"<g transform='translate({ex + mira * 8:.0f},-205) scale(1,{ojo:.2f})'><ellipse rx='21' ry='26' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{3 + mira * 7:.0f}' cy='3' r='12' fill='#1e2a38'/><circle cx='{mira * 7 - 1:.0f}' cy='-4' r='4.5' fill='#fff'/></g>")
    g.append("<ellipse cx='-62' cy='-176' rx='14' ry='8' fill='#ff9eb5' opacity='0.8'/><ellipse cx='62' cy='-176' rx='14' ry='8' fill='#ff9eb5' opacity='0.8'/>")
    if sorpresa > 0.5:
        g.append(f"<ellipse cx='0' cy='-170' rx='11' ry='14' fill='#7a1f2b' stroke='{INK}' stroke-width='5'/>")
    elif tapa_nariz > 0.5:
        g.append(f"<path d='M-14 -166 Q0 -176 14 -166' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-20 -174 Q0 -156 20 -174' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # hélice
    hb = abs(math.cos(t * 20))
    g.append(f"<line x1='0' y1='-300' x2='0' y2='-336' stroke='{INK}' stroke-width='9'/>"
             f"<ellipse cx='0' cy='-342' rx='{12 + 70 * hb:.0f}' ry='11' fill='#ff5a8a' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='0' cy='-342' r='10' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


# ================= dinosaurios =================
def terizino(x, y, s, t, dirx=1, brazo=0.0, come=0.0, cab=0.0):
    """Terizinosaurio de perfil (mira a la derecha): erguido, barrigón, cuello largo, cabeza pequeña con pico,
    plumón por el cuerpo y brazos largos con tres garras enormes. brazo: sube el brazo (0-1)."""
    cu, osc, ba, pl = "#c98c55", "#a86b3b", "#f0d2a6", "#8a5530"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>",
         "<ellipse cx='-20' cy='4' rx='240' ry='20' fill='#000' opacity='0.15'/>"]
    # cola corta
    g.append(f"<path d='M-100 -360 Q-220 -320 -300 -200 Q-200 -250 -90 -270 Z' fill='{cu}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # pierna del fondo
    g.append(f"<path d='M-80 -330 Q0 -350 10 -250 L0 -90 L30 -10 L90 -6 L90 6 L-30 6 L-40 -90 L-100 -240 Z' fill='{osc}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # brazo del fondo
    g.append(f"<path d='M70 -470 L150 -400 L220 -420' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M70 -470 L150 -400 L220 -420' fill='none' stroke='{osc}' stroke-width='14' stroke-linecap='round' stroke-linejoin='round'/>")
    # cuerpo barrigón
    g.append(f"<path d='M-130 -300 Q-150 -450 -40 -530 Q40 -585 115 -525 Q165 -465 145 -360 Q125 -255 20 -235 Q-110 -225 -130 -300 Z' "
             f"fill='{cu}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M40 -480 Q120 -420 95 -300 Q60 -250 0 -250 Q70 -330 40 -480 Z' fill='{ba}'/>")
    for k in range(7):   # plumón
        g.append(f"<path d='M{-120 + k * 30} {-470 + abs(k - 3) * 22} q-14 -22 4 -40' fill='none' stroke='{pl}' stroke-width='7' stroke-linecap='round'/>")
    for k in range(4):
        g.append(f"<path d='M{-90 + k * 35} -350 q10 16 -4 30' fill='none' stroke='{osc}' stroke-width='6' stroke-linecap='round'/>")
    # cuello largo y cabeza pequeña con pico
    g.append(f"<g transform='rotate({cab * 14 + come * 6 * math.sin(t * 9):.1f},80,-520)'>"
             f"<path d='M50 -540 Q80 -650 140 -712 L196 -700 Q150 -630 135 -510 Z' fill='{cu}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             + "".join(f"<path d='M{70 + k * 14} {-560 - k * 36} q-20 -6 -26 -24' fill='none' stroke='{pl}' stroke-width='6' stroke-linecap='round'/>" for k in range(4))
             + f"<path d='M140 -745 Q190 -770 228 -738 L268 -718 Q262 -700 230 -696 Q180 -688 150 -700 Q125 -720 140 -745 Z' fill='{cu}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M225 -737 L270 -718 L230 -700 Z' fill='#e8c36a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
             f"<g transform='translate(190,-728) scale(1,{0.15 if (t % 4.1) < 0.14 else 1})'><circle r='11' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='3' r='6' fill='{INK}'/></g>"
             f"<path d='M150 -748 q-6 -24 12 -30 M168 -756 q0 -22 18 -24' fill='none' stroke='{pl}' stroke-width='6' stroke-linecap='round'/></g>")
    # pierna de delante
    g.append(f"<path d='M-110 -350 Q20 -380 40 -270 L30 -100 L60 -14 L130 -8 L130 6 L-10 6 L-20 -100 L-120 -250 Z' fill='{cu}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M60 -6 l20 -18 M95 -6 l20 -16' stroke='{INK}' stroke-width='5'/>")
    # brazo de delante con las tres garras gigantes
    a = lerp(0, -95, brazo)
    g.append(f"<g transform='rotate({a:.1f},90,-470)'>")
    g.append(f"<path d='M90 -470 L170 -390 L265 -410' fill='none' stroke='{INK}' stroke-width='34' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M90 -470 L170 -390 L265 -410' fill='none' stroke='{cu}' stroke-width='22' stroke-linecap='round' stroke-linejoin='round'/>")
    for k in range(4):
        g.append(f"<path d='M{110 + k * 22} {-450 + k * 18} q-18 14 -16 34' fill='none' stroke='{pl}' stroke-width='6' stroke-linecap='round'/>")
    for k, (dx, dy) in enumerate(((0, -14), (10, 0), (-4, 14))):
        bx, by = 262 + dx, -410 + dy
        g.append(f"<path d='M{bx - 6} {by - 10} Q{bx + 110} {by + 10} {bx + 120} {by + 170} Q{bx + 70} {by + 50} {bx - 8} {by + 12} Z' "
                 f"fill='#f2ead8' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("</g></g>")
    return "".join(g)


def tortuga_garras(t):
    """Lo que imaginaron en 1954: una tortuga gigante con garras enormes (dentro del bocadillo)."""
    return (f"<g transform='translate(0,40) scale(0.9)'>"
            f"<path d='M-150 0 Q-140 -130 0 -140 Q140 -130 150 0 Z' fill='#6fae4a' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-90 -10 L-60 -100 L0 -118 L60 -100 L90 -10 M-60 -100 L-20 -20 L20 -20 L60 -100 M0 -118 L0 -40' fill='none' stroke='#3f7d2c' stroke-width='6'/>"
            f"<rect x='-160' y='-8' width='320' height='20' rx='10' fill='#c9b37a' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M140 -40 Q200 -70 230 -40 Q236 -10 200 -6 Q170 -4 145 -12 Z' fill='#9ccc65' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='205' cy='-38' r='6' fill='{INK}'/>"
            f"<path d='M90 10 Q130 20 140 50 L120 50 Q110 30 80 26 Z' fill='#9ccc65' stroke='{INK}' stroke-width='6'/>"
            + "".join(f"<path d='M{128 + k * 10} 48 q40 10 44 60 q-20 -36 -48 -46 Z' fill='#f2ead8' stroke='{INK}' stroke-width='4'/>" for k in range(3))
            + f"<path d='M-140 10 Q-170 30 -170 50 L-140 50 Q-135 30 -110 22 Z' fill='#9ccc65' stroke='{INK}' stroke-width='6'/></g>")


def regla(x, y, alto, k):
    if k <= 0.01:
        return ""
    h = alto * ease(k)
    s = [f"<g opacity='{min(1, k * 3):.2f}'><rect x='{x}' y='{y - h:.0f}' width='46' height='{h:.0f}' rx='6' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>"]
    n = int(h / 22)
    for i in range(1, n + 1):
        s.append(f"<line x1='{x}' y1='{y - i * 22:.0f}' x2='{x + (22 if i % 5 == 0 else 12)}' y2='{y - i * 22:.0f}' stroke='{INK}' stroke-width='4'/>")
    s.append("</g>")
    return "".join(s)


def oviraptor(x, y, s, t, dirx=1, alas=0.0, mascara=0.0, sil=None):
    """Oviraptor echado sobre el nido (mira a la derecha): plumas turquesa, cresta alta y redondeada naranja,
    pico corto sin dientes. alas: abre los brazos con plumas alrededor del nido. mascara: antifaz de ladrón."""
    cu, osc, ba, cr = C(sil, "#3aa3a0"), C(sil, "#2b7f7d"), C(sil, "#bfe7d8"), C(sil, "#ff7a3d")
    ink = C(sil, INK)
    cab = 6 * math.sin(t * 2.3)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    # cola con abanico de plumas
    for k in range(5):
        a = -40 + k * 14 + 4 * math.sin(t * 3 + k)
        g.append(f"<g transform='translate(-170,-190) rotate({a + 180:.0f})'><path d='M0 0 Q70 -18 130 0 Q70 18 0 0 Z' fill='{osc if k % 2 else cu}' stroke='{ink}' stroke-width='5'/></g>")
    g.append(f"<path d='M-110 -200 Q-200 -230 -230 -205 Q-200 -170 -110 -150 Z' fill='{cu}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # ala del fondo (asoma detrás)
    g.append(f"<g transform='rotate({lerp(30, -20, alas):.1f},-30,-190)'><path d='M-30 -190 Q-150 -170 -210 -70 Q-150 -100 -120 -70 Q-90 -110 -40 -100 Z' fill='{osc}' stroke='{ink}' stroke-width='6' stroke-linejoin='round'/></g>")
    # cuerpo
    g.append(f"<ellipse cx='0' cy='-140' rx='150' ry='92' fill='{cu}' stroke='{ink}' stroke-width='{LW}'/>")
    if not sil:
        g.append(f"<path d='M40 -70 Q130 -90 140 -150' fill='none' stroke='{ba}' stroke-width='18' stroke-linecap='round'/>")
        for k in range(5):
            g.append(f"<path d='M{-90 + k * 40} -205 q12 18 -4 32' fill='none' stroke='{osc}' stroke-width='6' stroke-linecap='round'/>")
    # cuello y cabeza
    g.append(f"<g transform='rotate({cab:.1f},110,-200)'>"
             f"<path d='M80 -210 Q130 -250 140 -320 L195 -315 Q185 -240 150 -170 Z' fill='{cu}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M150 -365 Q155 -445 212 -436 Q222 -400 205 -368 Z' fill='{cr}' stroke='{ink}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M130 -330 Q140 -380 190 -380 Q232 -376 242 -342 Q252 -310 226 -296 Q190 -290 150 -300 Q128 -310 130 -330 Z' fill='{cu}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M226 -352 Q266 -336 256 -304 Q242 -294 226 -298 Q234 -326 226 -352 Z' fill='{C(sil, '#ffb347')}' stroke='{ink}' stroke-width='6' stroke-linejoin='round'/>")
    if not sil:
        parp = 0.15 if (t % 3.4) < 0.13 else 1
        g.append(f"<g transform='translate(190,-345) scale(1,{parp})'><circle r='12' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='3' r='6' fill='{INK}'/><circle cx='1' cy='-3' r='2.5' fill='#fff'/></g>")
        if mascara > 0.01:
            dy = -400 * max(0, mascara - 1)    # >1: sale volando
            op = clamp(mascara) * (1 - clamp(mascara - 1))
            g.append(f"<g transform='translate(0,{dy:.0f}) rotate({-30 * max(0, mascara - 1):.0f},190,-345)' opacity='{op:.2f}'>"
                     f"<path d='M150 -360 Q190 -372 236 -356 L236 -332 Q190 -322 150 -334 Z' fill='#1e1e24' stroke='{INK}' stroke-width='4'/>"
                     f"<ellipse cx='192' cy='-345' rx='13' ry='9' fill='#fff'/><circle cx='195' cy='-345' r='5' fill='{INK}'/>"
                     f"<path d='M150 -348 Q125 -360 112 -350 M150 -342 Q128 -330 116 -334' fill='none' stroke='#1e1e24' stroke-width='7' stroke-linecap='round'/></g>")
    g.append("</g>")
    # ala de delante: plegada (alas=0) o abierta rodeando el nido (alas=1)
    g.append(f"<g transform='translate(50,-180) rotate({lerp(-55, 0, alas):.1f}) scale({lerp(0.6, 1, alas):.3f}) translate(-50,180)'>")
    g.append(f"<path d='M40 -190 Q190 -200 270 -80 Q215 -100 195 -60 Q165 -95 135 -55 Q110 -95 70 -70 Z' fill='{osc}' stroke='{ink}' stroke-width='6' stroke-linejoin='round'/>")
    if not sil:
        for k in range(4):
            g.append(f"<path d='M{90 + k * 40} -160 Q{110 + k * 40} -120 {100 + k * 42} -80' fill='none' stroke='{cu}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g></g>")
    return "".join(g)


def huevo_largo(x, y, rx, ry, ang, col="#7fb8a8", op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f})' opacity='{op:.2f}'><ellipse rx='{rx}' ry='{ry}' fill='{col}' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='{-rx * 0.3:.0f}' cy='{-ry * 0.35:.0f}' rx='{rx * 0.25:.0f}' ry='{ry * 0.18:.0f}' fill='#fff' opacity='0.55'/></g>")


def nido(x, y, t, s=1.0, frente=True):
    """Montículo de arena con una corona de huevos alargados. frente=False dibuja solo la parte de atrás."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    if not frente:
        g.append(f"<ellipse cx='0' cy='0' rx='300' ry='60' fill='#d9a45f' stroke='{INK}' stroke-width='{LW}'/>")
        for k in range(6):
            g.append(huevo_largo(-190 + k * 76, -30, 22, 46, -30 + k * 12))
    else:
        for k in range(5):
            g.append(huevo_largo(-170 + k * 85, 6, 24, 48, 40 - k * 20))
        g.append(f"<path d='M-300 0 Q-300 50 -200 62 Q0 80 200 62 Q300 50 300 0 Q260 30 0 34 Q-260 30 -300 0 Z' fill='#c98f4c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def embrion(t, k):
    """Huevo visto por dentro con una cría de oviraptor enroscada (contenido de la lupa)."""
    lat = 1 + 0.03 * math.sin(t * 4)
    return (f"<ellipse cx='0' cy='0' rx='120' ry='165' fill='#d8efe8' stroke='#7fb8a8' stroke-width='14'/>"
            f"<g transform='scale({lat:.3f}) rotate(-12)' opacity='{k:.2f}'>"
            f"<path d='M-20 120 Q-110 100 -95 10 Q-80 -60 0 -40 Q70 -25 70 50 Q60 120 -20 120 Z' fill='#f2b3a0' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-60 60 Q-40 100 10 96 Q-20 80 -30 50' fill='#e89a86' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M40 40 Q70 80 40 100 L20 96 Q44 76 26 50 Z' fill='#e89a86' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='-10' cy='-70' r='62' fill='#f2b3a0' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M38 -96 Q74 -84 70 -52 Q56 -44 42 -50 Z' fill='#ffcf8a' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-10 -86 Q4 -76 18 -86' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
            f"<circle cx='4' cy='-60' r='14' fill='#e89a86' opacity='0.6'/></g>")


def nodosaurio(x, y, s, t, dirx=1, color=1.0, come=0.0, piedra=0.0, duerme=0.0, agacha=0.0):
    """Borealopelta de perfil (mira a la derecha): cuerpo bajo y ancho acorazado con filas de placas, dos grandes
    pinchos en los hombros, cabeza pequeña, cola sin maza. color 0 = gris piedra, 1 = marrón rojizo por encima y
    claro por debajo (contrasombreado). piedra=1 lo dibuja como fósil."""
    gris, gris2 = "#9a948a", "#7e786e"
    lomo = mix(gris, "#a2513a", color)
    lomo2 = mix(gris2, "#7e3826", color)
    vientre = mix(gris, "#ecd1a6", color)
    pincho = mix("#b7b0a4", "#f0e2c4", color)
    if piedra > 0:
        lomo, lomo2, vientre, pincho = mix(lomo, "#6d6a66", piedra), mix(lomo2, "#55524e", piedra), mix(vientre, "#77736d", piedra), mix(pincho, "#8a857e", piedra)
    cab = 8 * come * abs(math.sin(t * 5)) + 4 * math.sin(t * 1.7) * (1 - piedra)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s * (1 - 0.06 * agacha):.3f})'>"]
    if piedra < 0.5:
        g.append("<ellipse cx='-20' cy='4' rx='330' ry='20' fill='#000' opacity='0.15'/>")
    # patas del fondo
    for lx in (-150, 150):
        g.append(f"<path d='M{lx - 30} -120 L{lx - 34} -4 L{lx + 30} -4 L{lx + 32} -120 Z' fill='{lomo2}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cola
    g.append(f"<path d='M-230 -170 Q-370 -130 -450 -80 Q-360 -86 -230 -100 Z' fill='{lomo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k in range(4):
        g.append(f"<path d='M{-260 - k * 45} {-150 + k * 16} l-18 -26 l-14 28 Z' fill='{pincho}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<path d='M-260 -110 Q-230 -275 0 -285 Q205 -275 255 -135 Q246 -84 200 -74 L-220 -74 Q-262 -84 -260 -110 Z' fill='{lomo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-238 -96 Q0 -62 238 -100 L232 -80 Q0 -60 -232 -80 Z' fill='{vientre}'/>")
    g.append(f"<path d='M-250 -120 Q0 -110 250 -128' fill='none' stroke='{vientre}' stroke-width='22' stroke-linecap='round' opacity='0.9'/>")
    # placas de la armadura (tres filas)
    for fila, (yy, n, r) in enumerate(((-245, 7, 22), (-200, 8, 20), (-155, 8, 18))):
        for i in range(n):
            px = -200 + i * (400 / (n - 1)) + (fila % 2) * 18
            py = yy + 0.0009 * px * px * (1 + fila * 0.3)
            g.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{r + 4}' ry='{r - 4}' fill='{lomo2}' stroke='{INK}' stroke-width='5'/>"
                     f"<ellipse cx='{px - 4:.0f}' cy='{py - 4:.0f}' rx='{r * 0.45:.0f}' ry='{r * 0.25:.0f}' fill='#ffffff' opacity='0.25'/>")
    # pinchos de los costados
    for i in range(7):
        px = -190 + i * 60
        g.append(f"<path d='M{px - 14} -92 L{px} -40 L{px + 16} -92 Z' fill='{pincho}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # cabeza pequeña
    g.append(f"<g transform='rotate({cab:.1f},230,-150)'>"
             f"<path d='M215 -185 Q300 -200 345 -150 Q352 -118 326 -106 Q270 -98 230 -116 Z' fill='{lomo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M250 -170 l18 -6 M285 -175 l16 -2' stroke='{lomo2}' stroke-width='8' stroke-linecap='round'/>")
    if duerme > 0.5 or piedra > 0.5:
        g.append(f"<path d='M272 -150 Q286 -140 300 -150' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    else:
        parp = 0.15 if (t % 3.8) < 0.13 else 1
        g.append(f"<g transform='translate(286,-150) scale(1,{parp})'><circle r='10' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='3' r='5' fill='{INK}'/></g>")
    g.append(f"<path d='M322 -116 Q336 -114 346 -122' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/></g>")
    # dos grandes pinchos de los hombros
    g.append(f"<path d='M150 -250 L250 -360 L205 -230 Z' fill='{pincho}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M100 -268 L150 -385 L150 -258 Z' fill='{pincho}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # patas de delante
    for lx in (-110, 190):
        g.append(f"<path d='M{lx - 34} -110 L{lx - 36} -4 L{lx + 32} -4 L{lx + 34} -110 Z' fill='{lomo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M{lx - 26} -6 l0 -14 M{lx} -6 l0 -14 M{lx + 24} -6 l0 -14' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def trex(x, y, s, t, dirx=1, sil=None, boca=0.0, paso=0.0, agacha=0.0):
    """Tiranosaurio de perfil (mira a la derecha): cabeza enorme, brazos diminutos, cola horizontal.
    agacha: inclina el cuerpo y la cabeza hacia delante (para morder abajo)."""
    cu, ba, osc = C(sil, "#5f9e57"), C(sil, "#d4e09b"), C(sil, "#467a3f")
    ink = C(sil, INK)
    cola = 5 * math.sin(t * 1.2)
    ang_m = boca * 28
    pz = 18 * math.sin(paso * math.pi * 2)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    if not sil:
        g.append("<ellipse cx='0' cy='4' rx='300' ry='20' fill='#000' opacity='0.15'/>")
    g.append(f"<g transform='rotate({-pz:.1f},-40,-330)'><path d='M-80 -360 Q-10 -380 20 -300 Q20 -220 0 -170 L40 -20 L90 -8 L90 4 L-10 4 L-40 -160 Q-110 -240 -80 -360 Z' fill='{osc}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    g.append(f"<g transform='rotate({agacha * 38:.1f},-40,-350)'>")
    g.append(f"<g transform='rotate({cola:.1f},-150,-380)'><path d='M-150 -440 Q-330 -420 -520 -360 Q-330 -330 -150 -330 Z' fill='{cu}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    g.append(f"<path d='M-190 -430 Q-60 -480 90 -455 Q170 -440 210 -400 Q230 -330 170 -280 Q80 -240 -40 -260 Q-170 -290 -200 -340 Q-220 -400 -190 -430 Z' "
             f"fill='{cu}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>")
    if not sil:
        g.append(f"<path d='M-150 -300 Q20 -250 180 -300' fill='none' stroke='{ba}' stroke-width='22' stroke-linecap='round'/>")
        for k in range(6):
            g.append(f"<path d='M{-160 + k * 50} -440 q12 18 0 36' fill='none' stroke='{osc}' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<path d='M160 -320 Q200 -300 205 -270 L222 -262 M205 -270 L208 -250' fill='none' stroke='{ink}' stroke-width='18' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M160 -320 Q200 -300 205 -270' fill='none' stroke='{cu}' stroke-width='9' stroke-linecap='round'/>")
    hx, hy = 170, -500
    g.append(f"<g transform='translate({hx},{hy})'>")
    g.append(f"<g transform='rotate({ang_m:.1f},20,40)'><path d='M10 40 Q140 40 250 30 Q250 62 205 78 Q100 92 20 80 Z' fill='{cu}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>"
             + ("" if sil else "".join(f"<path d='M{60 + k * 32} 38 l10 -18 l10 18' fill='#fff' stroke='{INK}' stroke-width='3'/>" for k in range(6)))
             + "</g>")
    if boca > 0.05 and not sil:
        g.append(f"<path d='M30 45 Q140 50 240 36 L230 {36 + boca * 70:.0f} Q130 {60 + boca * 70:.0f} 30 50 Z' fill='#7a1f2b'/>")
    g.append(f"<path d='M-20 10 Q0 -70 110 -75 Q220 -75 268 -30 Q275 10 262 38 Q150 46 10 50 Q-30 40 -20 10 Z' fill='{cu}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>")
    if not sil:
        g.append("".join(f"<path d='M{60 + k * 32} 46 l10 20 l10 -20' fill='#fff' stroke='{INK}' stroke-width='3'/>" for k in range(6)))
        parp = 0.15 if (t % 4.3) < 0.14 else 1
        g.append(f"<path d='M60 -52 Q95 -72 130 -52' fill='none' stroke='{osc}' stroke-width='12' stroke-linecap='round'/>"
                 f"<g transform='translate(95,-30) scale(1,{parp})'><circle r='15' fill='#ffd23f' stroke='{INK}' stroke-width='5'/><ellipse rx='4' ry='11' fill='{INK}'/></g>"
                 f"<ellipse cx='240' cy='-25' rx='9' ry='5' fill='{INK}'/>")
    g.append("</g>")
    g.append(f"<path d='M120 -440 Q160 -470 190 -470 L230 -430 Q215 -380 190 -360 Z' fill='{cu}'/>")
    g.append("</g>")
    g.append(f"<g transform='rotate({pz:.1f},-60,-330)'><path d='M-150 -380 Q-20 -420 20 -320 Q30 -240 -10 -180 L30 -20 L100 -8 L100 4 L-30 4 L-60 -170 Q-170 -250 -150 -380 Z' fill='{cu}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    g.append("</g>")
    return "".join(g)


def celurosaurio(x, y, s, t, dirx=1, corre=0.0, mira=0.0, susto=0.0):
    """Dinosaurio joven pequeño y emplumado (celurosaurio): castaño por encima y claro por debajo, cola larga con plumas."""
    cu, ba, osc = "#9a5a2e", "#f3e6d0", "#7a4220"
    pz = 24 * math.sin(t * 14) * corre
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>",
         "<ellipse cx='0' cy='4' rx='140' ry='12' fill='#000' opacity='0.15'/>"]
    g.append(f"<g transform='rotate({-pz:.1f},-10,-120)'><path d='M-20 -130 L0 -60 L-14 -6 L30 -6' fill='none' stroke='{INK}' stroke-width='18' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M-20 -130 L0 -60 L-14 -6 L30 -6' fill='none' stroke='{osc}' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/></g>")
    # cola larga con plumas (castaño arriba, claro abajo)
    cw = 6 * math.sin(t * 3)
    g.append(f"<g transform='rotate({cw:.1f},-60,-150)'>"
             f"<path d='M-50 -170 Q-180 -190 -290 -170 Q-180 -140 -50 -130 Z' fill='{cu}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             + "".join(f"<path d='M{-80 - k * 30} {-172 - k * 1.5:.0f} q-12 -24 -30 -26' fill='none' stroke='{cu}' stroke-width='8' stroke-linecap='round'/>" for k in range(7))
             + "".join(f"<path d='M{-80 - k * 30} {-140 - k * 1.5:.0f} q-12 20 -28 22' fill='none' stroke='{ba}' stroke-width='8' stroke-linecap='round'/>" for k in range(7))
             + "</g>")
    g.append(f"<path d='M-70 -150 Q-40 -205 40 -195 Q90 -185 95 -150 Q85 -105 20 -100 Q-60 -98 -70 -150 Z' fill='{cu}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-50 -112 Q20 -96 88 -132' fill='none' stroke='{ba}' stroke-width='14' stroke-linecap='round'/>")
    # cuello y cabeza grande (cría)
    g.append(f"<g transform='rotate({4 * math.sin(t * 2.5) - 10 * susto:.1f},70,-170)'>"
             f"<path d='M60 -180 Q90 -220 100 -250 L140 -246 Q125 -200 95 -150 Z' fill='{cu}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M90 -260 Q120 -300 175 -285 Q215 -272 225 -250 Q218 -232 180 -232 Q130 -226 100 -236 Q80 -245 90 -260 Z' fill='{cu}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M120 -236 Q170 -228 220 -248' fill='none' stroke='{ba}' stroke-width='9' stroke-linecap='round'/>"
             f"<g transform='translate({150 + mira * 4:.0f},-262) scale(1,{0.15 if (t % 3.3) < 0.12 else 1})'><circle r='{15 + 4 * susto:.0f}' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='3' r='8' fill='{INK}'/><circle cx='0' cy='-3' r='3' fill='#fff'/></g>"
             f"<path d='M100 -262 q-14 -20 0 -34 M118 -276 q-4 -22 14 -28' fill='none' stroke='{cu}' stroke-width='7' stroke-linecap='round'/></g>")
    # bracito
    g.append(f"<path d='M60 -150 L95 -120 L110 -128' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M60 -150 L95 -120 L110 -128' fill='none' stroke='{cu}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<g transform='rotate({pz:.1f},0,-120)'><path d='M-10 -135 Q30 -130 24 -90 L36 -50 L28 -6 L72 -6' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M-10 -135 Q30 -130 24 -90 L36 -50 L28 -6 L72 -6' fill='none' stroke='{cu}' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/></g>")
    g.append("</g>")
    return "".join(g)


# ================= objetos =================
def ambar(x, y, s, t, cola=1.0, brillo=0.0, plumas=1.0, vert=0.0, sangre=0.0, rot=0.0, id_="amb"):
    """Trozo de ámbar con la cola emplumada dentro. vert: resalta las 8 vértebras; sangre: puntitos rojizos de hierro."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.3f})'>"
         f"<defs><radialGradient id='{id_}' cx='0.42' cy='0.38' r='0.7'><stop offset='0' stop-color='#ffe08a'/>"
         f"<stop offset='0.45' stop-color='#ffad33'/><stop offset='1' stop-color='#c2620e'/></radialGradient></defs>"]
    if brillo > 0.01:
        g.append(f"<circle r='{230 + 30 * math.sin(t * 3):.0f}' fill='#ffcf5a' opacity='{0.28 * brillo:.2f}'/>"
                 f"<circle r='175' fill='#fff1b8' opacity='{0.25 * brillo:.2f}'/>")
    forma = "M-150 -40 Q-160 -120 -70 -135 Q20 -160 110 -120 Q175 -85 160 10 Q150 100 60 125 Q-40 150 -120 100 Q-170 60 -150 -40 Z"
    g.append(f"<path d='{forma}' fill='url(#{id_})' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # burbujitas e impurezas
    for (bx, by, r) in ((-90, 60, 6), (100, -70, 5), (60, 80, 4), (-40, -100, 4), (120, 40, 7)):
        g.append(f"<circle cx='{bx}' cy='{by}' r='{r}' fill='#fff2c4' opacity='0.6'/>")
    if cola > 0.01:
        g.append(f"<g opacity='{cola:.2f}'>")
        pts = [(-110 + i * 30, 20 - 18 * math.sin((i / 7) * 2.6) ) for i in range(8)]
        # plumas
        for i, (px, py) in enumerate(pts):
            for j in range(3):
                dx = j * 9 - 9
                g.append(f"<path d='M{px + dx:.0f} {py - 6:.0f} q-6 {-30 * plumas:.0f} {-22 * plumas:.0f} {-48 * plumas:.0f}' fill='none' stroke='#8a4a24' stroke-width='5' stroke-linecap='round' opacity='0.9'/>"
                         f"<path d='M{px + dx:.0f} {py + 6:.0f} q-6 {26 * plumas:.0f} {-20 * plumas:.0f} {42 * plumas:.0f}' fill='none' stroke='#fff4e2' stroke-width='5' stroke-linecap='round' opacity='0.95'/>")
        # vértebras
        for i, (px, py) in enumerate(pts):
            on = clamp(vert * 8 - i)
            col = mix("#c98a4a", "#fff6d0", on)
            g.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='14' ry='10' fill='{col}' stroke='#6b3a1a' stroke-width='4'/>")
            if on > 0.5:
                g.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='22' fill='#fff6d0' opacity='{0.35 * on:.2f}'/>")
        if sangre > 0.01:
            for i, (px, py) in enumerate(pts):
                k = 0.5 + 0.5 * math.sin(t * 6 + i)
                g.append(f"<circle cx='{px + 6:.0f}' cy='{py + 16:.0f}' r='{5 + 4 * k:.1f}' fill='#ff3b3b' opacity='{sangre * (0.6 + 0.4 * k):.2f}'/>"
                         f"<circle cx='{px + 6:.0f}' cy='{py + 16:.0f}' r='{14 + 6 * k:.1f}' fill='#ff6b6b' opacity='{0.25 * sangre:.2f}'/>")
        g.append("</g>")
    g.append(f"<path d='M-110 -80 Q-80 -118 -20 -122' fill='none' stroke='#fff8dc' stroke-width='12' stroke-linecap='round' opacity='0.8'/>"
             f"<circle cx='110' cy='-90' r='9' fill='#fff8dc' opacity='0.8'/>")
    g.append("</g>")
    return "".join(g)


def hueso(x, y, s, ang=0.0, roto=0.0, col="#f2ead8"):
    """Hueso grande. roto>0: se parte por la mitad y saltan las esquirlas."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"]
    mitad = lambda sg: (f"<g transform='translate({sg * 80 * roto:.0f},{-60 * roto:.0f}) rotate({sg * 35 * roto:.0f})'>"
                        f"<path d='M{sg * 10} -26 L{sg * 150} -26 Q{sg * 170} -70 {sg * 205} -50 Q{sg * 230} -30 {sg * 210} 0 Q{sg * 230} 30 {sg * 205} 50 Q{sg * 170} 70 {sg * 150} 26 L{sg * 10} 26 "
                        f"L{sg * 22} 10 L{sg * 4} 0 L{sg * 20} -12 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    if roto <= 0:
        g.append(f"<path d='M-150 -26 L150 -26 Q170 -70 205 -50 Q230 -30 210 0 Q230 30 205 50 Q170 70 150 26 L-150 26 Q-170 70 -205 50 Q-230 30 -210 0 Q-230 -30 -205 -50 Q-170 -70 -150 -26 Z' "
                 f"fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M-120 -8 L110 -8' stroke='#d9cdb0' stroke-width='10' stroke-linecap='round'/>")
    else:
        g.append(mitad(-1) + mitad(1))
        for (dx, v, r, a) in FRAG:
            k = clamp(roto)
            fx = dx * 330 * k
            fy = -260 * v * k + 420 * k * k
            g.append(f"<path transform='translate({fx:.0f},{fy:.0f}) rotate({a + 400 * k:.0f})' d='M0 {-r} L{r * 0.8:.0f} {r * 0.4:.0f} L{-r * 0.6:.0f} {r * 0.7:.0f} Z' "
                     f"fill='{col}' stroke='{INK}' stroke-width='4' opacity='{1 - k * 0.7:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def roca(x, y, w, h, col="#8a8f96"):
    return (f"<path d='M{x - w} {y} Q{x - w * 1.05} {y - h * 0.7} {x - w * 0.5} {y - h} Q{x} {y - h * 1.15} {x + w * 0.6} {y - h * 0.95} "
            f"Q{x + w * 1.05} {y - h * 0.6} {x + w} {y} Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M{x - w * 0.5} {y - h * 0.7} q{w * 0.3} -{h * 0.2} {w * 0.6} -{h * 0.1}' fill='none' stroke='#ffffff' stroke-width='7' stroke-linecap='round' opacity='0.35'/>")


def diente(x, y, s, op=1.0):
    """Diente de tiranosaurio: cono curvo con borde de sierra (corona) y raíz más oscura."""
    sierra = "".join(f"L{38 - k * 3} {-20 - k * 22} L{44 - k * 3} {-30 - k * 22} " for k in range(9))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-36 0 Q-40 60 -20 110 L24 110 Q40 60 36 0 Z' fill='#c9a46a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-38 0 Q-44 -120 14 -230 Q30 -150 40 -20 {sierra} L38 0 Z' fill='#f6efdd' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-20 -20 Q-20 -120 6 -190' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round'/></g>")


def platano(x, y, s, op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-10 0 Q-70 -110 -20 -230 Q-6 -236 0 -226 Q-36 -110 40 -10 Q20 8 -10 0 Z' fill='#ffd84a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-20 -226 l6 -18 l12 4 l-4 16 Z' fill='#7a5a2a' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-34 -150 Q-30 -70 10 -14' fill='none' stroke='#e8b830' stroke-width='7' stroke-linecap='round'/></g>")


def cabeza_cocodrilo(x, y, s):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-60 -30 Q-20 -60 40 -40 L170 -22 Q190 -10 170 4 L-60 30 Z' fill='#5c8a3c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-60 30 L170 4 Q180 20 160 30 L-50 46 Z' fill='#7aa857' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            + "".join(f"<path d='M{-10 + k * 30} {-2 - k * 1.5:.0f} l8 14 l8 -14' fill='#fff' stroke='{INK}' stroke-width='3'/>" for k in range(6))
            + f"<circle cx='10' cy='-48' r='13' fill='#ffd23f' stroke='{INK}' stroke-width='5'/><ellipse cx='10' cy='-48' rx='3' ry='9' fill='{INK}'/></g>")


def cabeza_trex(x, y, s):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M10 40 Q140 40 250 30 Q250 62 205 78 Q100 92 20 80 Z' fill='#5f9e57' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-20 10 Q0 -70 110 -75 Q220 -75 268 -30 Q275 10 262 38 Q150 46 10 50 Q-30 40 -20 10 Z' fill='#5f9e57' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            + "".join(f"<path d='M{60 + k * 32} 46 l10 20 l10 -20' fill='#fff' stroke='{INK}' stroke-width='3'/>" for k in range(6))
            + f"<circle cx='95' cy='-30' r='15' fill='#ffd23f' stroke='{INK}' stroke-width='5'/><ellipse cx='95' cy='-30' rx='4' ry='11' fill='{INK}'/></g>")


def coprolito(x, y, s, t, k):
    """Caca fosilizada partida por la mitad, llena de trocitos blancos de hueso, con un par de moscas."""
    if k <= 0.01:
        return ""
    e = 0.5 + 0.5 * ease(k)
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s * e:.3f})' opacity='{min(1, k * 2):.2f}'>",
         f"<path d='M-170 40 Q-190 -40 -120 -70 Q-110 -130 -30 -130 Q40 -160 100 -110 Q180 -100 180 -20 Q200 50 120 70 Q0 95 -110 80 Q-180 75 -170 40 Z' "
         f"fill='#8a6a48' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M-140 20 Q-150 -40 -90 -55 Q-60 -100 0 -95 Q60 -110 110 -70 Q160 -50 150 0 Q150 40 90 50 Q0 66 -90 56 Q-140 50 -140 20 Z' fill='#a8865e'/>"]
    for (bx, by, r, a) in ((-90, 0, 18, 20), (-30, -50, 14, -30), (30, 10, 20, 60), (90, -30, 15, 10), (-40, 30, 12, 80), (60, -70, 11, -50), (110, 20, 10, 30)):
        g.append(f"<path transform='translate({bx},{by}) rotate({a})' d='M{-r} -5 L{r} -7 L{r + 4} 4 L{-r + 2} 8 Z' fill='#fbf6e8' stroke='{INK}' stroke-width='4'/>")
    for i in range(2):
        mx = 120 * math.cos(t * 3 + i * 3)
        my = -170 + 40 * math.sin(t * 5 + i * 2)
        g.append(f"<g transform='translate({mx:.0f},{my:.0f})'><ellipse cx='-8' cy='-10' rx='12' ry='7' fill='#dff3ff' opacity='0.8' transform='rotate({30 * math.sin(t * 40):.0f})'/>"
                 f"<circle r='9' fill='{INK}'/></g>")
    g.append("</g>")
    return "".join(g)


def excavadora(x, y, s, t, brazo=0.0):
    """Excavadora amarilla de mina con orugas, cabina y brazo con cazo."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>",
         f"<rect x='-220' y='-70' width='360' height='70' rx='35' fill='#4a4a52' stroke='{INK}' stroke-width='{LW}'/>"]
    for k in range(6):
        g.append(f"<circle cx='{-185 + k * 58}' cy='-35' r='18' fill='#8a8f96' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<rect x='-200' y='-200' width='300' height='130' rx='14' fill='#ffc21a' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='-40' y='-300' width='130' height='110' rx='12' fill='#ffc21a' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='-20' y='-282' width='90' height='70' rx='8' fill='#bfe9ff' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M-160 -170 L60 -170' stroke='{INK}' stroke-width='6'/>")
    a1 = lerp(-35, -5, brazo)
    g.append(f"<g transform='translate(90,-180) rotate({a1:.1f})'>"
             f"<rect x='0' y='-22' width='280' height='44' rx='20' fill='#ffc21a' stroke='{INK}' stroke-width='{LW}'/>"
             f"<g transform='translate(270,0) rotate({lerp(70, 110, brazo):.1f})'>"
             f"<rect x='0' y='-18' width='200' height='36' rx='16' fill='#ffc21a' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M190 -30 L260 -30 Q270 30 210 50 L190 30 Z' fill='#6d6a66' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             + "".join(f"<path d='M{214 + k * 16} 44 l6 18 l6 -16' fill='#6d6a66' stroke='{INK}' stroke-width='4'/>" for k in range(3))
             + "</g></g>")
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


# ================= capítulos =================
def paisaje_prehistorico(t, id_="pp"):
    s = [cielo(id_, "#7fd3ff", "#ffe7b8"),
         f"<circle cx='1580' cy='230' r='80' fill='#fff3b0' stroke='{INK}' stroke-width='{LW}'/>",
         volcan(1250, 760, t, 320, 290), nubes(t, (200, 150, 300), 10)]
    for i in range(3):
        px = (t * 70 + i * 700) % 2400 - 240
        s.append(pterosaurio(px, 300 + 60 * i + 20 * math.sin(t * 1.5 + i), 0.55 + 0.15 * i, t, fase=i))
    s.append(colinas(720, "#8cc084"))
    s.append(suelo(820, "#8fbf5a", "#6f9d45"))
    s.append(conifera(180, 830, 1.0, t))
    s.append(cica(1760, 840, 1.1, t))
    return "".join(s)


def esc_intro(t, dur, m):
    s = [paisaje_prehistorico(t, "ci")]
    # el trozo de ámbar brilla y gira desde el fotograma 0 (es la última parada)
    va = seg(t, m[1] + 1.0, m[2] + 0.4)
    ax = lerp(960, 1720, va); ay = lerp(520, 300, va) + 16 * math.sin(t * 2)
    asc = lerp(1.35, 0.35, va) * (1 + 0.04 * math.sin(t * 5))
    s.append(ambar(ax, ay, asc, t, brillo=1.0, rot=8 * math.sin(t * 1.4), id_="amb0"))
    for a, r, f in CHISPAS[:12]:
        k = (t * 0.6 + f) % 1
        rr = (r + 120 * k) * asc
        s.append(f"<circle cx='{ax + rr * math.cos(a + t):.0f}' cy='{ay + rr * math.sin(a + t):.0f}' r='{6 * (1 - k) + 2:.1f}' fill='#fff3b0' opacity='{1 - k:.2f}'/>")
    # remolino del tiempo y Cascarín que sale de él
    kp = seg(t, m[1] - 0.2, m[1] + 0.6) * (1 - seg(t, m[2] + 1.0, m[2] + 1.8))
    s.append(portal(560, 520, kp, t))
    sale = seg(t, m[1] + 0.4, m[1] + 1.8)
    if sale > 0:
        cx = lerp(560, 860, sale); cy = lerp(520, 560, sale) + 14 * math.sin(t * 2.2)
        s.append(cascarin(cx, cy + 170, 0.85 * (0.3 + 0.7 * ease(sale)), t, ang=6 * math.sin(t * 1.8),
                          guino=(m[2] + 0.8 < t < m[2] + 1.2), mira=1 if t < m[2] else 0.6))
    s.append(helecho(380, 860, 0.8, t))
    s.append(helecho(1530, 870, 0.7, t, "#5cb85c", 1.0))
    s.append(flash(seg(t, m[1] - 0.2, m[1] + 0.5), "#e9d8ff", 0.5))
    return "".join(s)


def bosque_mongolia(t):
    s = [cielo("cb", "#9fdcff", "#f2f7d0"), nubes(t, (180, 130, 260), 9)]
    s.append(colinas(700, "#9cc98a"))
    for x, sc in ((120, 0.9), (620, 0.75), (1180, 0.8), (1700, 0.95)):
        s.append(conifera(x, 790, sc, t + x))
    s.append(suelo(830, "#a3c160", "#7f9d45"))
    return "".join(s)


def esc_teri(t, dur, m):
    s = [bosque_mongolia(t)]
    # rama con hojas arriba a la derecha (para comer al final)
    tira = seg(t, m[4] + 0.4, m[4] + 1.4)
    rx_, ry_ = 1090, 330 + 60 * tira
    s.append(f"<path d='M1920 210 Q1500 240 {rx_} {ry_:.0f}' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
             f"<path d='M1920 210 Q1500 240 {rx_} {ry_:.0f}' fill='none' stroke='#7a5638' stroke-width='14' stroke-linecap='round'/>")
    comidas = seg(t, m[4] + 1.6, dur - 0.5)
    for i in range(9):
        if i / 9 < 1 - comidas:
            lx = lerp(rx_, 1500, i / 9) + 10 * math.sin(i * 2)
            ly = lerp(ry_, 245, i / 9) + (30 if i % 2 else -10) + 6 * math.sin(t * 2 + i)
            s.append(f"<ellipse cx='{lx:.0f}' cy='{ly:.0f}' rx='44' ry='26' fill='{'#4caf50' if i % 2 else '#3a8f40'}' stroke='{INK}' stroke-width='6' transform='rotate({20 * math.sin(i)},{lx:.0f},{ly:.0f})'/>")
    # Cascarín llega volando y se posa
    ll = seg(t, 0, 2.6)
    cx = lerp(-200, 430, ll); cy = lerp(500, 830, seg(t, 1.2, 2.6)) + 8 * math.sin(t * 2) * (1 - seg(t, 1.8, 2.6))
    sorpresa = 1.0 if (m[1] + 0.5 < t < m[2] + 1.5) else 0.0
    s.append(cascarin(cx, cy, 0.7, t, vuelo=1 - seg(t, 1.6, 2.6), sorpresa=sorpresa, mira=1))
    # el terizinosaurio: primero asoman las garras (frase 1), luego entra (frase 2)
    asoma = seg(t, m[1] - 0.2, m[1] + 1.2)
    entra = seg(t, m[2] - 0.2, m[2] + 2.0)
    tx = lerp(2450, 2050, asoma) - lerp(0, 700, entra)
    brazo = 0.55 * tira * (1 - seg(t, dur - 1.6, dur))
    s.append(terizino(tx, 830, 0.82, t, dirx=-1, brazo=brazo, come=seg(t, m[4] + 1.4, m[4] + 2.0), cab=0.5 * tira))
    # regla junto a las garras (+50 cm)
    s.append(regla(1590, 650, 170, seg(t, m[1] + 1.0, m[1] + 1.6) * (1 - seg(t, m[2] - 0.4, m[2]))))
    s.append(destellos(1720, 560, seg(t, m[1] + 0.8, m[1] + 2.4), 10, 170))
    # bocadillo: pensaron que era una tortuga gigante (frase 3)
    kb = seg(t, m[3] - 0.1, m[3] + 0.6) * (1 - seg(t, m[4] - 0.3, m[4] + 0.2))
    s.append(pensar(520, 430, kb, tortuga_garras(t), 250, 150, hacia=(450, 600)))
    s.append(helecho(760, 880, 0.7, t, "#5cb85c"))
    return "".join(s)


def desierto_gobi(t):
    s = [cielo("cg", "#8fd0ff", "#ffe3b0"),
         f"<circle cx='300' cy='220' r='75' fill='#fff3b0' stroke='{INK}' stroke-width='{LW}'/>", nubes(t, (170, 120, 250), 8)]
    # acantilados rojos
    s.append(f"<path d='M0 720 L0 520 L160 500 L210 450 L420 440 L470 500 L620 510 L640 720 Z' fill='#d9653b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M1180 720 L1200 470 L1400 455 L1440 410 L1700 400 L1740 470 L1920 480 L1920 720 Z' fill='#e0723f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M30 600 L600 590 M1220 560 L1900 550 M40 660 L620 650 M1210 630 L1910 620' stroke='#b84f2c' stroke-width='8'/>")
    s.append(suelo(800, "#e9b872", "#d39f58"))
    for x, y, r, v in ARENA[:18]:
        xx = (x + t * v) % (W + 100) - 50
        s.append(f"<circle cx='{xx:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff1d0' opacity='0.5'/>")
    return "".join(s)


def esc_ovi(t, dur, m):
    s = [desierto_gobi(t)]
    # Cascarín llega con un remolino de arena
    ll = seg(t, 0, 2.4)
    cx = lerp(-180, 360, ll); cy = lerp(520, 830, seg(t, 1.0, 2.4))
    alegre = seg(t, m[4], m[4] + 0.5)
    s.append(cascarin(cx, cy - 18 * abs(math.sin(t * 5)) * alegre, 0.68, t, vuelo=1 - seg(t, 1.4, 2.4), mira=1,
                      sorpresa=1.0 if (m[3] + 0.3 < t < m[4] - 0.3) else 0.0))
    # el nido con el oviraptor encima
    ap = seg(t, m[1] - 0.3, m[1] + 0.8)
    alas = seg(t, m[4] + 0.3, m[4] + 1.6)
    masc = seg(t, m[2], m[2] + 0.6) + seg(t, m[4] - 0.2, m[4] + 0.8)
    s.append(nido(1150, 790, t, 1.0, frente=False))
    s.append(f"<g opacity='{ap:.2f}'>" + oviraptor(1170, 780, 1.05, t, dirx=-1, alas=alas, mascara=masc) + "</g>")
    s.append(nido(1150, 790, t, 1.0, frente=True))
    # lupa: dentro del huevo había una cría (frase 3)
    kl = seg(t, m[3] - 0.1, m[3] + 0.7) * (1 - seg(t, m[4] + 0.2, m[4] + 0.9))
    if kl > 0:
        s.append(f"<path d='M{lerp(1030, 760, kl):.0f} 800 L760 640' stroke='#ffffff' stroke-width='6' stroke-dasharray='14 12' opacity='{kl:.2f}'/>")
        s.append(lupa(700, 540, 210 * (0.5 + 0.5 * ease(kl)), embrion(t, seg(t, m[3] + 0.6, m[3] + 1.6)), "#fff4dc", min(1, kl * 2), "luovi"))
        s.append(destellos(700, 540, seg(t, m[3] + 1.2, m[3] + 2.6), 12, 250))
    # corazones al final
    if alas > 0:
        for i in range(5):
            k = ((t - m[4]) * 0.45 + i / 5) % 1
            s.append(corazon(1100 + 90 * math.sin(i * 2 + t), 520 - k * 260, 1.2 + 0.4 * (i % 2), alas * (1 - k)))
    return "".join(s)


def mina(t, polvo=0.0):
    s = [cielo("cm", "#a9d8ff", "#eaf4ff"), nubes(t, (160, 120, 230), 8)]
    s.append(f"<path d='M0 300 L1920 300 L1920 1080 L0 1080 Z' fill='#4b3f36'/>")
    # paredes en terrazas de arena negra
    for i, (y, col) in enumerate(((330, "#5a4b40"), (470, "#4a3d33"), (610, "#3d322a"))):
        s.append(f"<path d='M0 {y} Q480 {y - 20} 960 {y} T1920 {y - 10} L1920 {y + 150} L0 {y + 150} Z' fill='{col}' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<path d='M0 {y + 40} Q480 {y + 20} 960 {y + 45} T1920 {y + 30}' fill='none' stroke='#6b5a4c' stroke-width='5'/>")
    s.append(suelo(820, "#6b5a4c", "#54463b"))
    return "".join(s)


def costa_cretacica(t, sombra=0.0):
    s = [cielo("cc", mix("#7fd3ff", "#3b3553", sombra), mix("#fff1c9", "#7a6a7a", sombra))]
    s.append(nubes(t, (180, 130, 250), 10))
    ola = "".join(f"Q{60 + i * 120:.0f} {600 + 8 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 604 " for i in range(17))
    s.append(f"<path d='M0 604 {ola} L1920 760 L0 760 Z' fill='{mix('#2aa7e0', '#1d4d6a', sombra)}' stroke='{INK}' stroke-width='6'/>")
    s.append(suelo(800, mix("#9cc45a", "#4b5a3a", sombra), mix("#7da345", "#3b4a2e", sombra)))
    s.append(cica(1780, 820, 1.0, t, mix("#3f9a48", "#2d4a33", sombra)))
    return "".join(s)


def esc_borea(t, dur, m):
    viaje = m[3] - 0.2      # salto en el tiempo: de la mina a la costa de hace 110 millones de años
    if t < viaje:
        s = [mina(t)]
        cava = seg(t, 0.3, m[1] + 0.5)
        # el fósil aparece en la pared al cavar
        ap = seg(t, m[1] - 0.2, m[1] + 1.2)
        s.append(f"<ellipse cx='1080' cy='690' rx='{390 * ap:.0f}' ry='{150 * ap:.0f}' fill='#2e2620' stroke='{INK}' stroke-width='6' opacity='{ap:.2f}'/>")
        s.append(f"<g opacity='{ap:.2f}'>" + nodosaurio(1080, 790, 0.8, t, dirx=1, color=0.0, piedra=1.0) + "</g>")
        s.append(destellos(1080, 650, seg(t, m[2], m[2] + 1.6), 12, 380))
        s.append(excavadora(lerp(380, 420, cava), 830, 0.85, t, brazo=0.5 + 0.5 * math.sin(t * 2.2) * (1 - ap)))
        for x, y, r, v in POLVO[:14]:
            k = (t * 0.4 + x / W) % 1
            s.append(f"<circle cx='{620 + (x % 300):.0f}' cy='{780 - k * 200:.0f}' r='{r * (1 + k * 2):.1f}' fill='#8a7a6a' opacity='{0.4 * (1 - k) * (1 - ap * 0.7):.2f}'/>")
        llega = seg(t, 0, 2.2)
        s.append(cascarin(lerp(-150, 180, llega), lerp(400, 560, llega) + 12 * math.sin(t * 2), 0.6, t, mira=1,
                          sorpresa=1.0 if t > m[1] + 0.6 else 0.0))
        s.append(flash(seg(t, viaje - 0.5, viaje + 0.05), "#e9d8ff", 0.8))
        s.append(portal(180, 420, seg(t, viaje - 0.9, viaje - 0.3), t, 150))
        return "".join(s)
    # en la costa del Cretácico: el nodosaurio vivo come helechos y se colorea
    sombra = seg(t, m[5] + 0.5, m[5] + 2.0)
    s = [costa_cretacica(t, sombra)]
    col = seg(t, m[4] - 0.1, m[4] + 1.6)
    agacha = sombra
    come = seg(t, m[3] + 0.5, m[3] + 1.0) * (1 - seg(t, m[5] + 0.4, m[5] + 0.8))
    s.append(helecho(1440, 810, 0.9, t, mix("#4caf50", "#2d4a33", sombra)))
    s.append(nodosaurio(960, 800, 0.95, t, dirx=1, color=col, come=come, agacha=agacha))
    s.append(helecho(1540, 830, 0.7, t, mix("#5cb85c", "#2d4a33", sombra), 1.0))
    # lupa en la tripa con los helechos de su última comida (frase 3)
    kl = seg(t, m[3] + 1.2, m[3] + 1.9) * (1 - seg(t, m[4] - 0.4, m[4] + 0.1))
    if kl > 0:
        hojas = "".join(helecho(-40 + i * 40, 110, 0.55, t * 0.3, "#6a8f3a" if i % 2 else "#55762e", i) for i in range(3))
        s.append(lupa(560, 470, 170 * (0.5 + 0.5 * ease(kl)), hojas, "#c9b08a", min(1, kl * 2), "lub"))
        s.append(f"<path d='M700 560 L860 680' stroke='#ffffff' stroke-width='6' stroke-dasharray='14 12' opacity='{kl:.2f}'/>")
    s.append(destellos(960, 600, seg(t, m[4] + 0.4, m[4] + 2.2), 14, 420))
    # la sombra de un gran depredador pasa (cliffhanger)
    if sombra > 0:
        sx = lerp(2400, 1550, sombra)
        s.append(f"<g opacity='{0.55 * sombra:.2f}'>" + trex(sx, 820, 1.25, t, dirx=-1, sil="#1d1a2a") + "</g>")
    vuelve = seg(t, viaje, viaje + 1.2)
    s.append(cascarin(lerp(180, 330, vuelve), 560 + 12 * math.sin(t * 2), 0.6, t, mira=1, sorpresa=1.0 if sombra > 0.3 else 0.0))
    s.append(flash(seg(t, viaje - 0.05, viaje + 0.6), "#e9d8ff", 0.8))
    return "".join(s)


def hell_creek(t):
    s = [cielo("ch", "#ffd59a", "#fff3d6"),
         f"<circle cx='1500' cy='230' r='85' fill='#fff3b0' stroke='{INK}' stroke-width='{LW}'/>", nubes(t, (180, 130, 260), 9)]
    s.append(colinas(700, "#93b86a"))
    s.append(f"<path d='M0 760 Q500 730 960 760 T1920 750 L1920 800 L0 800 Z' fill='#5ab4e0' stroke='{INK}' stroke-width='6'/>")
    s.append(conifera(1780, 790, 0.95, t))
    s.append(conifera(1000, 770, 0.7, t + 2))
    s.append(suelo(820, "#a3b85a", "#829640"))
    return "".join(s)


def esc_trex(t, dur, m):
    tiembla = (seg(t, 0.3, 0.6) * (1 - seg(t, m[1], m[1] + 0.3))) * 8 * math.sin(t * 40)
    crac = m[3] + 0.9
    if t > crac:
        tiembla += 10 * math.sin(t * 50) * math.exp(-(t - crac) * 4)
    s = [f"<rect width='{W}' height='{H}' fill='#a3b85a'/>",
         f"<g transform='translate(960,540) scale(1.03) translate(-960,{-540 + tiembla:.1f})'>", hell_creek(t)]
    # roca con un hueso encima
    roto = clamp((t - crac) / 1.6) if t > crac else 0.0
    s.append(roca(1060, 830, 180, 130))
    if roto < 1:
        s.append(hueso(1060, 690, 0.75, -4, roto))
    # tiranosaurio que entra caminando
    entra = seg(t, 0.2, m[1] + 0.3)
    x = lerp(2400, 1520, entra)
    agacha = seg(t, m[3] + 0.1, crac) * (1 - seg(t, crac + 0.8, crac + 1.8))
    boca = (seg(t, m[3] + 0.1, m[3] + 0.6) * (1 - seg(t, crac - 0.15, crac))
            + 0.9 * seg(t, m[5] + 0.6, m[5] + 1.0) * (1 - seg(t, m[5] + 2.4, m[5] + 2.8)))
    s.append(trex(x, 830, 0.82, t, dirx=-1, boca=boca, paso=t * 0.9 * (1 - entra) + entra * 0, agacha=agacha))
    s.append(flash(seg(t, crac, crac + 0.4), "#ffffff", 0.6))
    s.append(destellos(1060, 690, seg(t, crac, crac + 1.4), 14, 300))
    # Cascarín escondido tras un helecho
    asoma = 0.5 + 0.5 * math.sin(t * 1.2)
    vuela = seg(t, m[5] + 1.2, dur - 0.6)
    s.append(cascarin(lerp(330, 150, vuela), 820 - 40 * asoma - lerp(0, 380, vuela), 0.62, t, vuelo=lerp(0.0, 1.0, max(vuela, 0.3)), mira=1,
                      sorpresa=1.0 if (m[3] + 0.6 < t < m[4]) else 0.0, tapa_nariz=1.0 if (m[4] + 0.3 < t < m[5]) else 0.0))
    s.append(helecho(400, 870, 0.95, t, "#4caf50"))
    s.append(portal(150, 440, seg(t, m[5] + 0.6, m[5] + 1.4), t, 150))
    # diente frente a un plátano (frase 1)
    kd = seg(t, m[1] + 0.6, m[1] + 1.3) * (1 - seg(t, m[2] - 0.3, m[2] + 0.2))
    if kd > 0:
        s.append(f"<g transform='translate(760,560) scale({0.5 + 0.5 * ease(kd):.3f})' opacity='{min(1, kd * 2):.2f}'>"
                 f"<rect x='-230' y='-230' width='460' height='380' rx='40' fill='#fffaf0' stroke='{INK}' stroke-width='{LW}'/>"
                 + diente(-80, 60, 0.95) + platano(110, 110, 1.0) + "</g>")
    # barras de fuerza: cocodrilo frente a tiranosaurio (frase 2)
    kf = seg(t, m[2] + 0.2, m[2] + 0.7) * (1 - seg(t, m[3] - 0.3, m[3] + 0.2))
    if kf > 0:
        b1 = 230 * seg(t, m[2] + 0.6, m[2] + 1.6)
        b2 = 470 * seg(t, m[2] + 1.6, m[2] + 3.0)
        s.append(f"<g opacity='{min(1, kf * 2):.2f}'><rect x='250' y='440' width='740' height='330' rx='36' fill='#fffaf0' stroke='{INK}' stroke-width='{LW}'/>"
                 + cabeza_cocodrilo(330, 540, 0.55)
                 + f"<rect x='460' y='510' width='{b1:.0f}' height='56' rx='14' fill='#7aa857' stroke='{INK}' stroke-width='6'/>"
                 + cabeza_trex(300, 685, 0.42)
                 + f"<rect x='460' y='650' width='{b2:.0f}' height='56' rx='14' fill='#e63946' stroke='{INK}' stroke-width='6'/>"
                 + (f"<path d='M{460 + b2 + 20:.0f} 678 l40 0 m-16 -16 l16 16 l-16 16' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>" if b2 > 400 else "")
                 + "</g>")
    # coprolito (frase 4)
    kc = seg(t, m[4] + 0.2, m[4] + 0.9) * (1 - seg(t, m[5] - 0.2, m[5] + 0.3))
    s.append(coprolito(700, 590, 1.0, t, kc))
    s.append("</g>")
    return "".join(s)


def mercado(t):
    s = [cielo("cmk", "#ffb36b", "#ffe3b8")]
    s.append(f"<rect x='0' y='360' width='1920' height='460' fill='#d9a066' stroke='{INK}' stroke-width='6'/>")
    for i in range(9):
        s.append(f"<rect x='{i * 220 - 20}' y='380' width='180' height='300' rx='10' fill='#c48a52' stroke='{INK}' stroke-width='5'/>")
    # toldo de rayas
    for i in range(12):
        c = "#e63946" if i % 2 else "#fff3e0"
        s.append(f"<path d='M{i * 165} 250 L{i * 165 + 165} 250 L{i * 165 + 165} 330 Q{i * 165 + 82} 370 {i * 165} 330 Z' fill='{c}' stroke='{INK}' stroke-width='6'/>")
    # mesa con tela y bandejas de ámbar
    s.append(f"<rect x='80' y='700' width='1760' height='60' rx='10' fill='#7b3fa0' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M80 760 L1840 760 L1800 1000 L120 1000 Z' fill='#9b5de5' stroke='{INK}' stroke-width='{LW}'/>")
    for i, x in enumerate((260, 560, 1360, 1660)):
        s.append(f"<ellipse cx='{x}' cy='700' rx='130' ry='34' fill='#8d5a3b' stroke='{INK}' stroke-width='6'/>")
        for j in range(5):
            bx = x - 80 + j * 40
            s.append(f"<ellipse cx='{bx}' cy='{688 - (j % 2) * 10}' rx='20' ry='15' fill='{['#ffad33', '#e8891f', '#ffc95a'][j % 3]}' stroke='{INK}' stroke-width='4'/>")
    # collar de cuentas colgando
    for i in range(14):
        a = i / 13
        s.append(f"<circle cx='{860 + a * 200:.0f}' cy='{420 + 120 * math.sin(a * math.pi):.0f}' r='14' fill='#ffad33' stroke='{INK}' stroke-width='4'/>")
    return "".join(s)


def bosque_resina(t, cae):
    s = [cielo("cr", "#8fd8a8", "#f2f7c8")]
    s.append(colinas(700, "#5aa05a"))
    for x in (200, 1650):
        s.append(conifera(x, 800, 0.9, t + x))
    s.append(suelo(820, "#6f9d45", "#567d33"))
    # gran tronco con resina
    s.append(f"<rect x='1060' y='120' width='170' height='720' fill='#8d5a3b' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M1080 300 q30 40 0 90 M1180 520 q-30 40 0 100 M1100 640 q20 30 0 70' fill='none' stroke='#6b4028' stroke-width='9' stroke-linecap='round'/>"
             f"<path d='M1060 380 Q1020 400 1030 450 Q1060 470 1062 430 Z' fill='#ffad33' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def esc_ambar(t, dur, m):
    pasado0, pasado1 = m[3] - 0.15, m[4] - 0.15
    if t < pasado0:
        s = [mercado(t)]
        llega = seg(t, 0, 2.2)
        sube = seg(t, m[1] + 0.3, m[1] + 2.0)
        zoom = seg(t, m[2] + 0.4, m[2] + 2.2)
        ax = lerp(1360, 1080, sube); ay = lerp(688, 520, sube)
        sc = lerp(0.18, 0.75, sube) + lerp(0, 0.8, zoom)
        brillo = 0.4 + 0.6 * seg(t, m[1], m[1] + 1)
        if zoom > 0:
            s.append(f"<rect width='{W}' height='{H}' fill='#1a1020' opacity='{0.45 * zoom:.2f}'/>")
        s.append(ambar(ax - 120 * zoom, ay, sc, t, cola=seg(t, m[2] + 0.8, m[2] + 2.0), brillo=brillo, rot=6 * math.sin(t), id_="amb1"))
        s.append(destellos(ax - 120 * zoom, ay, seg(t, m[2] + 1.6, m[2] + 3.4), 14, 420))
        s.append(cascarin(lerp(-150, 300, llega), lerp(420, 560, llega) + 12 * math.sin(t * 2), 0.62, t, mira=1,
                          sorpresa=1.0 if t > m[2] + 1.2 else 0.0))
        s.append(flash(seg(t, pasado0 - 0.45, pasado0 + 0.05), "#fff2c4", 0.8))
        return "".join(s)
    if t < pasado1:
        # hace 99 millones de años: una gota de resina cae sobre la cola de un dinosaurio joven
        tt = t - pasado0
        d1 = pasado1 - pasado0
        cae = seg(tt, 0.8, 2.6)
        s = [bosque_resina(t, cae)]
        gy = lerp(450, 650, cae)
        s.append(celurosaurio(1330, 820, 1.1, t, dirx=1, mira=0, susto=seg(tt, 2.6, 3.0)))
        if cae < 1:
            s.append(f"<path d='M1045 {gy - 50:.0f} Q1015 {gy:.0f} 1045 {gy + 22:.0f} Q1075 {gy:.0f} 1045 {gy - 50:.0f} Z' fill='#ffad33' stroke='{INK}' stroke-width='6'/>")
        else:
            gl = seg(tt, 2.6, 3.6)
            s.append(f"<ellipse cx='1050' cy='655' rx='{50 + 40 * gl:.0f}' ry='{28 + 20 * gl:.0f}' fill='#ffad33' fill-opacity='0.75' stroke='{INK}' stroke-width='6'/>")
        s.append(destellos(1050, 655, seg(tt, 2.6, 4.0), 12, 200))
        s.append(cascarin(420, 600 + 12 * math.sin(t * 2), 0.6, t, mira=1, sorpresa=1.0 if tt > 2.5 else 0.0))
        s.append(helecho(700, 880, 0.8, t))
        s.append(flash(seg(t, pasado0 - 0.05, pasado0 + 0.5), "#fff2c4", 0.8))
        s.append(flash(seg(t, pasado1 - 0.45, pasado1 + 0.05), "#fff2c4", 0.8))
        return "".join(s)
    # de vuelta: el ámbar enorme, con las vértebras y el hierro de su sangre
    s = [mercado(t), f"<rect width='{W}' height='{H}' fill='#1a1020' opacity='0.55'/>"]
    vert = seg(t, pasado1 + 0.6, m[4] + 3.4)
    sangre = seg(t, m[5] + 0.2, m[5] + 1.2)
    s.append(ambar(960, 560, 1.55 + 0.03 * math.sin(t * 2), t, cola=1.0, brillo=1.0, vert=vert, sangre=sangre, rot=4 * math.sin(t * 0.8), id_="amb2"))
    for a, r, f in CHISPAS:
        k = (t * 0.5 + f) % 1
        rr = 260 + 160 * k
        s.append(f"<circle cx='{960 + rr * math.cos(a + t * 0.3):.0f}' cy='{560 + rr * 0.7 * math.sin(a + t * 0.3):.0f}' r='{7 * (1 - k) + 2:.1f}' fill='#fff3b0' opacity='{1 - k:.2f}'/>")
    s.append(destellos(960, 590, seg(t, m[5] + 0.2, m[5] + 1.9), 16, 380, "#ff8a8a"))
    s.append(cascarin(260, 640 + 12 * math.sin(t * 2), 0.6, t, mira=1, sorpresa=1.0 if sangre > 0.5 else 0.0))
    s.append(flash(seg(t, pasado1 - 0.05, pasado1 + 0.5), "#fff2c4", 0.8))
    return "".join(s)


def esc_final(t, dur, m):
    s = [cielo("cf", "#ff8a6b", "#ffd9a0"),
         f"<circle cx='960' cy='{lerp(560, 640, seg(t, 0, dur)):.0f}' r='120' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>",
         nubes(t, (140, 110, 220), 10, "#ffe9dc")]
    s.append(volcan(1500, 740, t, 240, 230, "#b07a5a"))
    s.append(colinas(700, "#c9925a"))
    s.append(suelo(790, "#9cb35a", "#7f9645"))
    s.append(cica(140, 820, 0.95, t, "#5a8f40"))
    s.append(helecho(1780, 860, 0.8, t, "#5cb85c"))
    for i in range(2):
        px = (t * 60 + i * 900) % 2400 - 240
        s.append(pterosaurio(px, 250 + 80 * i, 0.5, t, "#7a4a6e", i))
    lx = lerp(-150, 470, seg(t, 0.0, 2.4)); ly = 640 + 14 * math.sin(t * 2)
    s.append(cascarin(lx, ly, 0.85, t, ang=6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=1))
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
    if hecho:
        for a, v, c in CONFETI:
            k = clamp((t - pulsa) / 2.5)
            if 0 < k < 1:
                x = 1180 + math.cos(a) * 520 * v * k
                y = by + math.sin(a) * 300 * v * k + 400 * k * k
                s.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='18' height='10' fill='{c}' transform='rotate({a * 90 + t * 300:.0f},{x:.0f},{y:.0f})' opacity='{1 - k:.2f}'/>")
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Un trozo de dinosaurio con plumas?", "escena": esc_intro, "susc": 2,
     "frases": ["¿Sabías que alguien ha tenido en la mano un trozo de dinosaurio… con plumas?",
                "Viajamos a los dinosaurios, y la última parada te dejará con la boca abierta.",
                "Nos lleva Cascarín, un huevo viajero del tiempo. ¡Suscríbete y allá vamos!"]},
    {"titulo": "1. Las garras más largas", "escena": esc_teri, "tarjeta": "CAPÍTULO 1 · LAS GARRAS MÁS LARGAS",
     "frases": ["Primera parada: Mongolia, hace setenta millones de años.",
                "Entre los árboles asoman unas garras enormes, de más de medio metro cada una.",
                "Son del terizinosaurio, y son las garras más largas de cualquier animal terrestre conocido.",
                "Cuando encontraron sus huesos, creyeron que eran de un reptil parecido a una tortuga gigante.",
                "Y aunque parezcan armas terribles… ¡era vegetariano! Comía plantas."],
     "grandes": {1: "+50 cm", 4: "¡VEGETARIANO!"}},
    {"titulo": "2. El falso ladrón de huevos", "escena": esc_ovi, "tarjeta": "CAPÍTULO 2 · ¿UN LADRÓN DE HUEVOS?",
     "frases": ["Segunda parada: el desierto de Gobi.",
                "En mil novecientos veintitrés encontraron aquí un dinosaurio con pico encima de un nido de huevos.",
                "Creyeron que los estaba robando, y lo llamaron oviraptor: el ladrón de huevos.",
                "Pero setenta años después, dentro de uno de esos huevos, apareció… ¡una cría de su misma familia!",
                "No era un ladrón: cuidaba su propio nido, sentado encima como hacen las aves."],
     "grandes": {2: "¿LADRÓN?", 4: "¡ERA SU NIDO!"}},
    {"titulo": "3. El dinosaurio que parecía dormido", "escena": esc_borea, "tarjeta": "CAPÍTULO 3 · UN TANQUE DORMIDO",
     "frases": ["Ahora Cascarín viaja a una mina de Canadá, en el año dos mil once.",
                "Un operario que excavaba con su máquina encontró un dinosaurio acorazado que parecía dormido.",
                "Tiene ciento diez millones de años, pero se conserva tan bien que aún se ven su piel y su armadura.",
                "Como se hundió en el mar, se conservó hasta su última comida: ¡helechos!",
                "Y también su color: marrón rojizo por encima y más claro por debajo, para camuflarse.",
                "Pesaba más de una tonelada… y aun así se escondía. ¿De quién? Agárrate…"],
     "grandes": {2: "110 MILLONES DE AÑOS", 4: "¡CAMUFLAJE!"}},
    {"titulo": "4. El mordisco más fuerte", "escena": esc_trex, "tarjeta": "CAPÍTULO 4 · EL MORDISCO MÁS FUERTE",
     "frases": ["El suelo tiembla… ¡es un tiranosaurio!",
                "Sus dientes más grandes medían como un plátano, unos dieciocho centímetros, sin contar la raíz.",
                "Y su mordisco llegaba a unos treinta y cuatro mil newtons: más del doble que el del cocodrilo más fuerte medido.",
                "Con esa fuerza no solo cortaba carne… ¡hacía pedazos los huesos!",
                "Lo sabemos porque en sus cacas fosilizadas aparecen cientos de trocitos de hueso.",
                "Pero la última parada es aún más sorprendente… y cabe en la palma de la mano."],
     "grandes": {2: "34.000 NEWTONS", 3: "¡CRAC!"}, "extra": 1.0},
    {"titulo": "5. Una cola de dinosaurio en ámbar", "escena": esc_ambar, "tarjeta": "CAPÍTULO 5 · ATRAPADA EN ÁMBAR",
     "frases": ["Última parada: un mercado de ámbar en Myanmar, en el año dos mil quince.",
                "Un paleontólogo chino ve un trozo de ámbar del tamaño de un orejón, que iba a acabar convertido en joya.",
                "Creían que dentro había una planta… pero al mirarlo de cerca: ¡era la cola de un dinosaurio, con sus plumas!",
                "Hace noventa y nueve millones de años, una gota de resina atrapó la cola de un dinosaurio joven.",
                "Sus huesos no estaban soldados como los de un pájaro, y sus plumas eran castañas por encima y claras por debajo.",
                "¡Y hasta quedaban restos del hierro de su sangre!"],
     "grandes": {2: "¡CON PLUMAS!", 3: "99 MILLONES DE AÑOS", 5: "¡SU SANGRE!"}, "extra": 1.5},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina el viaje de Cascarín por los secretos de los dinosaurios.",
                "Si te ha sorprendido, ayúdanos con un gesto pequeñito: suscríbete y activa la campanita.",
                "Cada día, una historia nueva llena de curiosidades. ¡No te la pierdas!",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
