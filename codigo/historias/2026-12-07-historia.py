"""Episodio: "Viaje más allá del sistema solar" con Lumo, una navecita redonda original con anillo.

Datos (verificados el 07-12-2026):
- Voyager 1 (lanzada en 1977) llegó a un día luz de la Tierra el 18-11-2026 (2:16 a. m. PST): unos 25.900
  millones de km; una señal suya, que viaja a la velocidad de la luz, tarda 24 horas en llegar. Es la primera
  nave que lo consigue y el objeto humano más lejano; viaja a unos 61.000 km/h (NASA, nota de prensa
  «NASA's Voyager 1 makes history reaching one light-day from Earth», 19-11-2026; EarthSky 2026).
- HD 189733 b, a 63 años luz: planeta azul intenso cuyo color no viene de un océano sino de una atmósfera con
  partículas de silicato (vidrio) que dispersan la luz azul; de día supera los 1.000 °C (casi 2.000 °F),
  tiene vientos de unos 7.200 km/h (4.500 mph) y posiblemente llueve cristal de lado (NASA Science / Hubble
  «NASA Hubble finds a true blue planet», 11-07-2013).
- PSR J1748-2446ad (cúmulo Terzan 5), descubierto por Jason Hessels: la estrella de neutrones que más rápido
  gira de las conocidas, 716 vueltas por segundo; mide unos 30 km (20 millas) de diámetro (McGill University
  Newsroom; Hessels et al., Science 2006). Las estrellas de neutrones, restos de estrellas gigantes que
  explotaron, tienen más masa que el Sol en una esfera del tamaño de una ciudad (NASA Science «Neutron stars
  are weird»; NASA Imagine the Universe «Pulsars»).
- La galaxia de Andrómeda (M31) está a 2,5 millones de años luz y se ve a simple vista desde un cielo oscuro
  (NASA Science, Hubble Messier Catalog «Messier 31»): su luz salió hace 2,5 millones de años, mucho antes de
  que existiera el Homo sapiens (unos 300.000 años).
- La mayor y más lejana reserva de agua detectada: una nube de vapor alrededor del cuásar APM 08279+5255, a
  más de 12.000 millones de años luz, con unas 140 billones de veces el agua de todos los océanos de la
  Tierra; la alimenta un agujero negro de 20.000 millones de masas solares que emite tanta energía como mil
  billones de soles (NASA JPL, 22-07-2011, «Astronomers find largest, most distant reservoir of water»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-07-historia"
TITULO = "Viaje más allá del sistema solar"
VOZ = "ef_dora"
VELOCIDAD = 0.95
MUSICA = 49

W, H = 1920, 1080
rng = np.random.default_rng(1207)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4.2), rng.uniform(0, 6.3)) for _ in range(120)]
RAPIDAS = [(rng.uniform(0, 1), rng.uniform(220, 960), rng.uniform(0.6, 1.4)) for _ in range(30)]
CRISTAL = [(rng.uniform(0, 1), rng.uniform(80, 1000), rng.uniform(0.6, 1.5), rng.uniform(0.6, 1.3)) for _ in range(90)]
NUBES_B = [(rng.uniform(0, 1), rng.uniform(150, 950), rng.uniform(0.7, 1.6), rng.uniform(0.5, 1.2)) for _ in range(14)]
GAL_EST = [(rng.uniform(0, 6.283), rng.uniform(0.15, 1.0), rng.uniform(1.5, 3.5)) for _ in range(140)]
GOTAS = [(rng.uniform(80, 1840), rng.uniform(260, 900), rng.uniform(0.7, 1.5), rng.uniform(0, 1)) for _ in range(120)]
CONFETI = [(rng.uniform(0, 6.283), rng.uniform(0.5, 1.0), rng.choice(["#ff4f8b", "#ffd23f", "#2ec4b6", "#7ad3ff", "#b388ff"])) for _ in range(26)]


# ================= piezas comunes =================
def espacio(t, top="#0b0a2e", bot="#2a1559", vel=0.0, neb=True, idg="esp", nc1="#ff5ad8", nc2="#3ad1ff"):
    """Fondo de espacio: degradado, nebulosas suaves, estrellas que titilan y, si vel>0, estelas de velocidad."""
    s = [f"<defs><linearGradient id='{idg}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='1' stop-color='{bot}'/></linearGradient>"
         f"<radialGradient id='{idg}n1'><stop offset='0' stop-color='{nc1}' stop-opacity='0.22'/>"
         f"<stop offset='1' stop-color='{nc1}' stop-opacity='0'/></radialGradient>"
         f"<radialGradient id='{idg}n2'><stop offset='0' stop-color='{nc2}' stop-opacity='0.2'/>"
         f"<stop offset='1' stop-color='{nc2}' stop-opacity='0'/></radialGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#{idg})'/>"]
    if neb:
        s.append(f"<ellipse cx='{1500 + 40 * math.sin(t * 0.2):.0f}' cy='260' rx='560' ry='280' fill='url(#{idg}n1)'/>"
                 f"<ellipse cx='{480 + 40 * math.cos(t * 0.25):.0f}' cy='820' rx='620' ry='290' fill='url(#{idg}n2)'/>")
    for x, y, r, f in ESTRELLAS:
        a = 0.45 + 0.45 * math.sin(t * 2.2 + f * 3)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    if vel > 0.01:
        for u, y, v in RAPIDAS:
            x = W + 200 - ((u * W + t * 1400 * v * vel) % (W + 400))
            largo = 140 * vel * v
            s.append(f"<line x1='{x:.0f}' y1='{y:.0f}' x2='{x + largo:.0f}' y2='{y:.0f}' stroke='#cfe8ff' stroke-width='4' "
                     f"stroke-linecap='round' opacity='{0.7 * min(1, vel):.2f}'/>")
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


def estrellita(x, y, r, op=1.0, col="#fff176"):
    return (f"<g transform='translate({x:.0f},{y:.0f})' opacity='{op:.2f}'><circle r='{r * 2.4:.0f}' fill='{col}' opacity='0.3'/>"
            f"<path d='M0 {-r * 1.7:.0f} L{r * 0.4:.0f} {-r * 0.4:.0f} L{r * 1.7:.0f} 0 L{r * 0.4:.0f} {r * 0.4:.0f} L0 {r * 1.7:.0f} "
            f"L{-r * 0.4:.0f} {r * 0.4:.0f} L{-r * 1.7:.0f} 0 L{-r * 0.4:.0f} {-r * 0.4:.0f} Z' fill='#fffde7' stroke='{col}' stroke-width='4'/></g>")


def lumo(x, y, s, t, ang=0.0, fuego=1.0, guino=False, mira=0.0, susto=0.0, sudor=0.0, mareo=0.0, paraguas=0.0):
    """Lumo: navecita redonda amarilla con anillo turquesa de lucecitas, antena con estrella, tobera detrás
    (a la izquierda) y cara de ojos grandes. Mira hacia la derecha (+x)."""
    parp = 0.12 if ((t + 0.5) % 3.6) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if fuego > 0.01:
        fl = (70 + 24 * math.sin(t * 31)) * fuego
        g.append(f"<path d='M-126 -26 Q{-126 - fl * 1.3:.0f} {6 * math.sin(t * 23):.0f} -126 34 Z' fill='#ff7b2e' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M-126 -14 Q{-126 - fl * 0.9:.0f} 4 -126 22 Z' fill='#ffd23f'/>"
                 f"<path d='M-126 -3 Q{-126 - fl * 0.45:.0f} 4 -126 11 Z' fill='#fffbe0'/>")
    g.append(f"<path d='M-88 -26 L-130 -36 L-130 44 L-88 34 Z' fill='#9aa3ad' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # anillo (mitad de atrás)
    g.append(f"<ellipse cx='0' cy='22' rx='170' ry='38' fill='#1fa596' stroke='{INK}' stroke-width='7'/>")
    # antena
    bob = 6 * math.sin(t * 4)
    g.append(f"<path d='M18 -96 Q22 -128 {36 + bob:.0f} -150' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(estrellita(36 + bob, -158, 9, 1.0, "#ffd23f"))
    # cuerpo
    g.append(f"<circle r='100' fill='#ffd23f'/>")
    g.append(f"<path d='M-98 10 A100 100 0 0 0 98 10 Q0 52 -98 10 Z' fill='#f4ab1a'/>")
    g.append(f"<path d='M-62 -60 Q-30 -88 12 -88' fill='none' stroke='#fff6c8' stroke-width='12' stroke-linecap='round'/>")
    g.append(f"<circle r='100' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    # cara
    if mareo > 0.5:
        for ex in (14, 62):
            g.append(f"<g transform='translate({ex},-34) rotate({t * 720 % 360:.0f})'><circle r='19' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                     f"<path d='M0 0 Q6 -4 8 2 Q8 10 -2 10 Q-12 8 -12 -2 Q-10 -14 4 -14' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/></g>")
    else:
        ojo_ry = 23 * (1 + 0.25 * susto)
        for ex in (14, 62):
            g.append(f"<g transform='translate({ex},-34) scale(1,{parp})'><ellipse rx='18' ry='{ojo_ry:.0f}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                     f"<circle cx='{4 + mira * 6:.0f}' cy='3' r='{11 - 3 * susto:.0f}' fill='#1e2a38'/><circle cx='{mira * 6:.0f}' cy='-4' r='4' fill='#fff'/></g>")
    g.append(f"<circle cx='-12' cy='-4' r='10' fill='#ff9ec0' opacity='0.8'/><circle cx='88' cy='-4' r='10' fill='#ff9ec0' opacity='0.8'/>")
    if susto > 0.5 or mareo > 0.5:
        g.append(f"<ellipse cx='38' cy='0' rx='10' ry='9' fill='#7a2433' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M24 -6 Q38 8 54 -6' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # anillo (mitad de delante) con lucecitas
    g.append(f"<path d='M-170 22 A170 38 0 0 0 170 22 L140 22 A140 22 0 0 1 -140 22 Z' fill='#2ec4b6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    cols = ["#ff4f8b", "#fff176", "#7ad3ff", "#b388ff", "#ff9a3d"]
    for i in range(7):
        a = math.pi * (0.12 + 0.76 * i / 6)
        lx, ly = -155 * math.cos(a), 22 + 31 * math.sin(a)
        on = 0.5 + 0.5 * math.sin(t * 6 + i * 1.3)
        g.append(f"<circle cx='{lx:.0f}' cy='{ly:.0f}' r='8' fill='{mix('#16675e', cols[i % 5], on)}' stroke='{INK}' stroke-width='3'/>")
    if sudor > 0:
        for i, (dx, dy) in enumerate(((-40, -100), (110, -92))):
            k = ((t * 1.2 + i * 0.5) % 1)
            g.append(f"<path transform='translate({dx},{dy + 30 * k:.0f})' d='M0 -14 Q12 4 0 10 Q-12 4 0 -14 Z' fill='#8fd8ff' "
                     f"stroke='{INK}' stroke-width='4' opacity='{sudor * (1 - k):.2f}'/>")
    if paraguas > 0.01:
        # paraguas que se abre hacia la izquierda (de donde viene la lluvia de cristal)
        a = paraguas
        g.append(f"<g transform='translate(-150,-30) rotate(-90) scale({a:.2f})'>"
                 f"<line x1='0' y1='0' x2='0' y2='-170' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
                 f"<path d='M-150 -150 Q0 -320 150 -150 Q112 -170 75 -150 Q38 -170 0 -150 Q-38 -170 -75 -150 Q-112 -170 -150 -150 Z' "
                 f"fill='#ff4f8b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M0 -300 Q-30 -220 -75 -150 M0 -300 Q30 -220 75 -150' fill='none' stroke='#c2185b' stroke-width='6'/>"
                 f"<path d='M0 0 Q0 22 18 22' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/></g>")
    g.append("</g>")
    return "".join(g)


def bola(id_, cx, cy, r, base, detalles="", sombra=0.5, luz_izq=True, borde=True):
    sx = cx + (r * 0.62 if luz_izq else -r * 0.62)
    s = [f"<defs><clipPath id='{id_}'><circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}'/></clipPath></defs>",
         f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='{base}'/>",
         f"<g clip-path='url(#{id_})'>{detalles}"
         f"<circle cx='{sx:.1f}' cy='{cy - r * 0.05:.1f}' r='{r * 1.05:.1f}' fill='#0b0a2e' opacity='{sombra:.2f}' "
         f"transform='translate({(r * 0.35 if luz_izq else -r * 0.35):.1f},0)'/>"
         f"<path d='M{cx - r * 0.62:.1f} {cy - r * 0.55:.1f} Q{cx - r * 0.3:.1f} {cy - r * 0.85:.1f} {cx + r * 0.05:.1f} {cy - r * 0.84:.1f}' "
         f"fill='none' stroke='#fff' stroke-width='{max(4, r * 0.05):.0f}' stroke-linecap='round' opacity='0.35'/></g>"]
    if borde:
        s.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(s)


def tierra(id_, cx, cy, r, t, giro=0.06, sombra=0.4):
    d = []
    for i, (u, v, w, h) in enumerate([(0.0, -0.35, 0.55, 0.38), (0.9, 0.25, 0.4, 0.55), (1.8, -0.1, 0.7, 0.32),
                                      (2.6, 0.45, 0.35, 0.25), (3.5, -0.5, 0.45, 0.3), (4.4, 0.1, 0.6, 0.45), (5.3, -0.25, 0.3, 0.5)]):
        x = cx + r * (((u + t * giro) % 6.283) / 3.1416 - 1) * 1.25
        d.append(f"<ellipse cx='{x:.0f}' cy='{cy + v * r:.0f}' rx='{w * r * 0.55:.0f}' ry='{h * r * 0.5:.0f}' fill='#4caf50' "
                 f"stroke='#2e7d32' stroke-width='{max(3, r * 0.025):.0f}' transform='rotate({(i * 37) % 60 - 30},{x:.0f},{cy + v * r:.0f})'/>")
    for i in range(5):
        x = cx + r * ((((i * 1.3 + t * giro * 1.6) % 6.283) / 3.1416) - 1) * 1.25
        d.append(f"<path d='M{x - r * 0.3:.0f} {cy + (i - 2) * r * 0.33:.0f} q{r * 0.15:.0f} {-r * 0.08:.0f} {r * 0.3:.0f} 0 t{r * 0.3:.0f} 0' fill='none' stroke='#fff' "
                 f"stroke-width='{max(4, r * 0.06):.0f}' stroke-linecap='round' opacity='0.85'/>")
    return bola(id_, cx, cy, r, "#2f8fe0", "".join(d), sombra)


def mini_tierra(x, y, r, op=1.0):
    return (f"<g opacity='{op:.2f}'><circle cx='{x:.1f}' cy='{y:.1f}' r='{r * 1.6:.1f}' fill='#6fd0ff' opacity='0.25'/>"
            f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='#2f8fe0' stroke='{INK}' stroke-width='{max(2, r * 0.14):.1f}'/>"
            f"<ellipse cx='{x - r * 0.25:.1f}' cy='{y - r * 0.15:.1f}' rx='{r * 0.45:.1f}' ry='{r * 0.35:.1f}' fill='#4caf50'/>"
            f"<ellipse cx='{x + r * 0.35:.1f}' cy='{y + r * 0.35:.1f}' rx='{r * 0.25:.1f}' ry='{r * 0.2:.1f}' fill='#4caf50'/></g>")


def gota(x, y, s, op=1.0):
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 -22 Q17 2 0 14 Q-17 2 0 -22 Z' fill='#5ac8ff' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<path d='M-5 -4 Q-6 4 -1 8' fill='none' stroke='#e6f7ff' stroke-width='3' stroke-linecap='round'/></g>")


# ================= capítulo 0: gancho =================
def planeta_azul(id_, cx, cy, r, t, sombra=0.45):
    """HD 189733 b: azul cobalto con bandas de nubes que corren."""
    d = []
    for i in range(7):
        yy = cy - r + (i + 0.5) * 2 * r / 7
        col = ["#3d7bff", "#163fb0", "#5b9bff", "#1a47c4", "#4a86ff", "#12359a", "#3a74f0"][i]
        x0 = cx - r * 1.3 + ((t * (40 + i * 9) + i * 130) % (r * 0.6))
        d.append(f"<path d='M{x0 - r:.0f} {yy:.0f} q{r * 0.4:.0f} {-r * 0.06:.0f} {r * 0.8:.0f} 0 t{r * 0.8:.0f} 0 t{r * 0.8:.0f} 0 t{r * 0.8:.0f} 0' "
                 f"fill='none' stroke='{col}' stroke-width='{r * 0.16:.0f}' stroke-linecap='round' opacity='0.8'/>")
    for i in range(3):   # remolinos
        a = t * 0.5 + i * 2.1
        x, y = cx + r * 0.45 * math.cos(a + i), cy + r * (0.5 - 0.4 * i)
        d.append(f"<path d='M{x - 40:.0f} {y:.0f} q20 -26 46 -6 q14 16 -6 26 q-16 4 -18 -10' fill='none' stroke='#a9ccff' stroke-width='{r * 0.03:.0f}' stroke-linecap='round' opacity='0.7'/>")
    return (f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r * 1.12:.0f}' fill='#5ab0ff' opacity='0.18'/>"
            + bola(id_, cx, cy, r, "#2457d6", "".join(d), sombra))


def cristales(t, k, vel=1.0, clip=None, dy=0.0):
    """Lluvia de cristal de lado: esquirlas que cruzan de izquierda a derecha, un poco inclinadas hacia abajo."""
    if k <= 0.01:
        return ""
    n = int(len(CRISTAL) * k)
    s = [f"<g{f' clip-path={chr(39)}url(#{clip}){chr(39)}' if clip else ''}>"]
    for u, y, v, sz in CRISTAL[:n]:
        x = (u * (W + 300) + t * 1300 * v * vel) % (W + 300) - 150
        yy = y + dy + ((t * 120 * v) % 120)
        L = 70 * sz * (0.6 + 0.6 * vel)
        s.append(f"<g transform='translate({x:.0f},{yy:.0f}) rotate(12)'>"
                 f"<line x1='{-L * 1.6:.0f}' y1='0' x2='{-L * 0.4:.0f}' y2='0' stroke='#cfefff' stroke-width='3' opacity='0.45'/>"
                 f"<path d='M{-L * 0.5:.0f} 0 L0 {-6 * sz:.1f} L{L * 0.5:.0f} 0 L0 {6 * sz:.1f} Z' fill='#e9fbff' fill-opacity='0.85' stroke='#ffffff' stroke-width='2'/>"
                 f"<circle cx='{L * 0.15:.0f}' cy='-2' r='2.5' fill='#fff'/></g>")
    s.append("</g>")
    return "".join(s)


def esc_intro(t, dur, m):
    s = [espacio(t, "#090a30", "#251457", vel=1.2 - seg(t, 1.0, 2.6) + 1.4 * seg(t, dur - 1.8, dur - 0.6))]
    # el planeta azul (lo que se anuncia) a la derecha, que luego se aleja
    aleja = seg(t, m[1] - 0.2, m[1] + 2.4)
    pr = lerp(340, 120, aleja)
    pcx, pcy = lerp(1370, 1660, aleja), lerp(560, 330, aleja)
    s.append(planeta_azul("pa0", pcx, pcy, pr, t))
    s.append(f"<defs><clipPath id='cpa0'><circle cx='{pcx:.0f}' cy='{pcy:.0f}' r='{pr:.0f}'/></clipPath></defs>")
    s.append(cristales(t, 1 - aleja, 0.9, "cpa0"))
    # galaxia lejana que aparece al alejarnos
    if aleja > 0:
        s.append(f"<g opacity='{aleja:.2f}'>{galaxia(520, 300, 150, t, 'gi')}</g>")
    # Lumo: visible desde el fotograma 0, frena, se presenta y despega
    entra = seg(t, 0, 1.8)
    pres = seg(t, m[2] - 0.2, m[2] + 1.0)
    sale = seg(t, dur - 1.6, dur - 0.1)
    tiembla = seg(t, m[3], m[3] + 0.8) * (1 - sale)
    lx = lerp(200, 620, entra) + lerp(0, 300, pres) + lerp(0, 1900, sale ** 2) + tiembla * 7 * math.sin(t * 60)
    ly = 600 + 26 * math.sin(t * 2.1) * (1 - tiembla) - lerp(0, 60, pres)
    ls = lerp(0.8, 1.05, pres)
    for i in range(7):   # estela
        kk = ((t * 2.2 + i / 7) % 1)
        s.append(f"<circle cx='{lx - 170 * ls - kk * 300:.0f}' cy='{ly + 6 * ls + 18 * math.sin(t * 3 + i):.0f}' r='{16 * (1 - kk):.0f}' fill='#ffb36b' opacity='{0.7 * (1 - kk):.2f}'/>")
    s.append(lumo(lx, ly, ls, t, ang=lerp(-8, 0, entra) + 4 * math.sin(t * 1.7) - 6 * sale,
                  fuego=0.8 + 0.6 * tiembla + 0.8 * sale + 0.6 * (1 - entra), guino=(m[2] + 1.2 < t < m[2] + 1.6),
                  mira=0.6 * (1 - aleja), susto=seg(t, 0.2, 0.6) * (1 - seg(t, m[1] - 0.6, m[1])) ))
    s.append(destellos(lx, ly, seg(t, m[2] + 0.1, m[2] + 1.5), 12, 260))
    fl = seg(t, dur - 0.45, dur)
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff6d0' opacity='{fl:.2f}'/>")
    return "".join(s)


# ================= capítulo 1: Voyager 1 =================
def voyager(x, y, s, t, ang=0.0):
    """Sonda tipo Voyager: gran antena parabólica blanca, cuerpo de 10 lados con disco dorado y tres brazos."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    # brazos (detrás)
    g.append(f"<line x1='-20' y1='60' x2='-430' y2='300' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
             f"<line x1='-20' y1='60' x2='-430' y2='300' stroke='#cfd5dc' stroke-width='5' stroke-linecap='round'/>")
    for k in range(1, 8):
        bx, by = lerp(-20, -430, k / 8), lerp(60, 300, k / 8)
        g.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='5' fill='#cfd5dc' stroke='{INK}' stroke-width='3'/>")
    g.append(f"<line x1='30' y1='80' x2='260' y2='250' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<line x1='30' y1='80' x2='260' y2='250' stroke='#9aa3ad' stroke-width='8' stroke-linecap='round'/>")
    for k in range(3):
        cx_, cy_ = 150 + k * 44, 168 + k * 33
        g.append(f"<g transform='translate({cx_},{cy_}) rotate(37)'><rect x='-22' y='-20' width='44' height='40' rx='8' fill='#6b7280' stroke='{INK}' stroke-width='6'/>"
                 + "".join(f"<line x1='{-14 + j * 9}' y1='-20' x2='{-14 + j * 9}' y2='20' stroke='#4b5563' stroke-width='3'/>" for j in range(4)) + "</g>")
    g.append(f"<line x1='-40' y1='20' x2='-200' y2='-120' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
             f"<line x1='-40' y1='20' x2='-200' y2='-120' stroke='#9aa3ad' stroke-width='6' stroke-linecap='round'/>"
             f"<rect x='-250' y='-170' width='80' height='60' rx='8' fill='#e9b84a' stroke='{INK}' stroke-width='6' transform='rotate(-20,-210,-140)'/>"
             f"<circle cx='-196' cy='-148' r='14' fill='#1e2a38' stroke='{INK}' stroke-width='4'/>")
    # cuerpo de 10 lados
    pts = " ".join(f"{70 * math.cos(i * math.pi / 5 + 0.3):.0f},{60 + 40 * math.sin(i * math.pi / 5 + 0.3):.0f}" for i in range(10))
    g.append(f"<polygon points='{pts}' fill='#8a8f96' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<rect x='-70' y='60' width='140' height='46' fill='#7a7f86' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='-24' cy='84' r='18' fill='#f2c94c' stroke='{INK}' stroke-width='5'/><circle cx='-24' cy='84' r='9' fill='none' stroke='#b8860b' stroke-width='3'/>")
    # antena parabólica
    g.append(f"<ellipse cx='0' cy='-30' rx='170' ry='150' fill='#f4f6f8' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='0' cy='-30' rx='130' ry='112' fill='none' stroke='#d6dbe1' stroke-width='8'/>"
             f"<ellipse cx='0' cy='-30' rx='80' ry='68' fill='none' stroke='#d6dbe1' stroke-width='8'/>"
             f"<path d='M-150 -90 Q-110 -150 -40 -168' fill='none' stroke='#fff' stroke-width='12' stroke-linecap='round'/>")
    for a in (-2.2, -0.6, 1.0):
        g.append(f"<line x1='{165 * math.cos(a) * 0.95:.0f}' y1='{-30 + 145 * math.sin(a) * 0.95:.0f}' x2='0' y2='-30' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle cx='0' cy='-30' r='20' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    return "".join(g)


def reloj(cx, cy, r, t, k, giro):
    if k <= 0.01:
        return ""
    s_ = 0.6 + 0.4 * ease(min(1, k * 2))
    return (f"<g transform='translate({cx},{cy}) scale({s_:.2f})' opacity='{min(1, k * 3):.2f}'>"
            f"<circle r='{r}' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle r='{r * 0.82:.0f}' fill='none' stroke='#ffd23f' stroke-width='8'/>"
            + "".join(f"<line x1='0' y1='{-r * 0.72:.0f}' x2='0' y2='{-r * 0.6:.0f}' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(0, 360, 30))
            + f"<line x1='0' y1='0' x2='0' y2='{-r * 0.45:.0f}' stroke='{INK}' stroke-width='10' stroke-linecap='round' transform='rotate({giro * 720 / 12:.0f})'/>"
            f"<line x1='0' y1='0' x2='0' y2='{-r * 0.66:.0f}' stroke='#e8382f' stroke-width='7' stroke-linecap='round' transform='rotate({giro * 720:.0f})'/>"
            f"<circle r='9' fill='{INK}'/></g>")


def esc_voyager(t, dur, m):
    s = [espacio(t, "#05061f", "#17123f", idg="esv", nc1="#7a5cff", nc2="#2ad1c4")]
    # el Sol (estrellita) y la Tierra, muy lejos a la izquierda
    ex, ey = 300, 690
    s.append(f"<circle cx='250' cy='620' r='{40 + 4 * math.sin(t * 3):.0f}' fill='#ffd166' opacity='0.3'/>" + estrellita(250, 620, 14, 1.0, "#ffd166"))
    s.append(mini_tierra(ex, ey, 13))
    # la sonda flota a la derecha
    vx, vy = 1330 + 20 * math.sin(t * 0.4), 520 + 14 * math.sin(t * 0.7)
    s.append(voyager(vx, vy, 0.95, t, -8 + 3 * math.sin(t * 0.5)))
    # señal de la Tierra a la sonda: tarda "un día"
    sen = seg(t, m[3] + 0.3, m[3] + 4.0)
    vis = seg(t, m[3] - 0.2, m[3] + 0.4) * (1 - seg(t, m[4] + 2.5, m[4] + 3.5))
    if vis > 0:
        s.append(f"<line x1='{ex + 20}' y1='{ey}' x2='{vx - 140:.0f}' y2='{vy - 20:.0f}' stroke='#7ad3ff' stroke-width='5' stroke-dasharray='4 22' stroke-linecap='round' opacity='{0.8 * vis:.2f}'/>")
        if 0 < sen < 1:
            px, py = lerp(ex + 20, vx - 140, sen), lerp(ey, vy - 20, sen)
            ang = math.degrees(math.atan2(vy - 20 - ey, vx - 140 - ex - 20))
            s.append(f"<g transform='translate({px:.0f},{py:.0f}) rotate({ang:.1f})'>"
                     + "".join(f"<path d='M{-i * 22} -{26 - i * 4} Q{14 - i * 22} 0 {-i * 22} {26 - i * 4}' fill='none' stroke='#bff0ff' stroke-width='{7 - i}' stroke-linecap='round' opacity='{1 - i * 0.25:.2f}'/>" for i in range(4))
                     + "<circle r='14' fill='#e6fbff' stroke='#7ad3ff' stroke-width='5'/></g>")
        s.append(reloj(820, 760, 95, t, vis, sen * 2))
    s.append(destellos(vx - 140, vy - 20, seg(t, m[3] + 4.0, m[3] + 5.4), 12, 220, "#bff0ff"))
    # récord: confeti alrededor de la sonda
    cf = seg(t, m[4] + 0.2, m[4] + 3.2)
    if 0 < cf < 1:
        for a, r, col in CONFETI:
            d = 120 + 320 * ease(cf) * r
            cx_, cy_ = vx + d * math.cos(a), vy + d * math.sin(a) + 120 * cf * cf
            s.append(f"<rect x='{cx_ - 9:.0f}' y='{cy_ - 5:.0f}' width='18' height='10' rx='3' fill='{col}' stroke='{INK}' stroke-width='2' "
                     f"opacity='{1 - cf:.2f}' transform='rotate({(a * 90 + t * 300) % 360:.0f},{cx_:.0f},{cy_:.0f})'/>")
        s.append(destellos(vx, vy, cf, 14, 380))
    # Lumo llega y acompaña a la sonda
    llega = seg(t, 0, 2.6)
    lx = lerp(-250, 610, llega) + 30 * math.sin(t * 0.8)
    ly = 420 + 22 * math.sin(t * 1.6)
    s.append(lumo(lx, ly, 0.72, t, ang=4 * math.sin(t * 1.3), fuego=0.5 + 0.6 * (1 - llega), mira=1.0,
                  susto=seg(t, m[3] + 3.8, m[3] + 4.2) * (1 - seg(t, m[4] - 0.4, m[4])), guino=(m[4] + 1.2 < t < m[4] + 1.6)))
    return "".join(s)


# ================= capítulo 2: el planeta azul =================
def termometro(x, y, k, op):
    alto = 300
    return (f"<g transform='translate({x},{y})' opacity='{op:.2f}'>"
            f"<rect x='-26' y='{-alto}' width='52' height='{alto + 10}' rx='26' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-12' y='{-alto * k + 10:.0f}' width='24' height='{alto * k:.0f}' fill='#e8382f'/>"
            f"<circle cy='40' r='50' fill='#e8382f' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<line x1='26' y1='{-alto + 40 + i * 50}' x2='6' y2='{-alto + 40 + i * 50}' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + "</g>")


def esc_planeta(t, dur, m):
    tA = m[1] + 1.4
    if t < tA:
        s = [espacio(t, "#0a0b2a", "#2a1446", idg="esp2", nc1="#ff9a3d", nc2="#3ad1ff")]
        # su estrella, naranja, asomando por la izquierda
        s.append("<defs><radialGradient id='kst' cx='0.6' cy='0.5' r='0.6'><stop offset='0' stop-color='#fff1b0'/>"
                 "<stop offset='0.6' stop-color='#ffb347'/><stop offset='1' stop-color='#ff7a1a'/></radialGradient></defs>")
        s.append(f"<circle cx='-80' cy='520' r='{430 + 10 * math.sin(t * 2):.0f}' fill='#ff9a3d' opacity='0.2'/>"
                 f"<circle cx='-80' cy='520' r='340' fill='url(#kst)' stroke='{INK}' stroke-width='{LW}'/>")
        z = lerp(1, 5, seg(t, m[1] + 0.2, tA) ** 2)
        cuerpo = planeta_azul("pa2", 1250, 560, 300, t, 0.35)
        s.append(f"<g transform='translate(1250,560) scale({z:.3f}) translate(-1250,-560)'>{cuerpo}</g>")
        llega = seg(t, 0, 2.8)
        s.append(lumo(lerp(300, 760, llega) + lerp(0, 500, seg(t, m[1] + 0.2, tA)), 520 + 20 * math.sin(t * 1.8),
                      lerp(0.7, 0.5, seg(t, m[1], tA)), t, ang=3 * math.sin(t * 1.4), fuego=0.7, mira=1.0,
                      susto=seg(t, m[1] - 0.2, m[1] + 0.3)))
        fl = seg(t, tA - 0.5, tA)
        if fl > 0:
            s.append(f"<rect width='{W}' height='{H}' fill='#e8f4ff' opacity='{fl:.2f}'/>")
        return "".join(s)
    # dentro de la atmósfera
    calor = seg(t, m[2] + 0.3, m[2] + 2.5)
    viento = 0.5 + 0.8 * seg(t, m[3] - 0.2, m[3] + 1.0) + 0.5 * seg(t, m[4], m[4] + 0.8)
    s = ["<defs><linearGradient id='atm' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{mix('#0b2a8a', '#1a2a8a', calor * 0.3)}'/><stop offset='1' stop-color='{mix('#3d86f0', '#ff8a4d', calor * 0.12)}'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#atm)'/>"]
    for u, y, sc, op in NUBES_B:   # bandas de nubes que corren
        x = (u * (W + 900) + t * 520 * viento * sc) % (W + 900) - 450
        s.append(f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='{260 * sc:.0f}' ry='{34 * sc:.0f}' fill='#9cc8ff' opacity='{0.25 * op:.2f}'/>")
    for i in range(10):   # líneas de viento
        k = ((t * 1.1 * viento + i * 0.13) % 1)
        y = 140 + i * 82
        x = -300 + k * (W + 600)
        s.append(f"<path d='M{x - 260:.0f} {y:.0f} q130 -22 260 0 t260 0' fill='none' stroke='#e3f1ff' stroke-width='6' stroke-linecap='round' opacity='{0.5 * min(1, viento - 0.3):.2f}'/>")
    lluvia = 0.35 + 0.35 * seg(t, m[3], m[3] + 1.0) + 0.3 * seg(t, m[4], m[4] + 0.6)
    s.append(cristales(t, lluvia, viento))
    if calor > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ff7a2a' opacity='{0.06 * calor:.2f}'/>")
    s.append(termometro(330, 760, seg(t, m[2] + 0.3, m[2] + 3.0), seg(t, m[2], m[2] + 0.5) * (1 - seg(t, m[3] + 0.5, m[3] + 1.2))))
    par = seg(t, m[4] + 0.3, m[4] + 1.1)
    lx = 1060 + 18 * math.sin(t * 9) * min(1, viento - 0.4) * (1 - 0.7 * par)
    ly = 560 + 20 * math.sin(t * 2.3)
    s.append(lumo(lx, ly, 0.8, t, ang=8 * math.sin(t * 5) * (1 - par) + 6, fuego=0.9, sudor=calor, susto=seg(t, m[3], m[3] + 0.4) * (1 - par),
                  paraguas=par, mira=-0.6 * (1 - par)))
    s.append(destellos(lx - 150, ly - 40, seg(t, m[4] + 0.3, m[4] + 1.8), 12, 260, "#e9fbff"))
    fl = 1 - seg(t, tA, tA + 0.5)
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#e8f4ff' opacity='{fl:.2f}'/>")
    return "".join(s)


# ================= capítulo 3: la estrella de neutrones =================
def pulsar(cx, cy, r, t, giro, rapido=0.0):
    """Estrella de neutrones: bolita blanco-azulada, líneas de campo y dos haces de luz que giran como un faro."""
    s = ["<defs><linearGradient id='haz1' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#e9fbff' stop-opacity='0.95'/>"
         "<stop offset='1' stop-color='#7ad3ff' stop-opacity='0'/></linearGradient>"
         "<radialGradient id='nsg' cx='0.4' cy='0.4' r='0.6'><stop offset='0' stop-color='#ffffff'/><stop offset='1' stop-color='#9fd8ff'/></radialGradient></defs>"]
    ang = giro * 360
    if rapido > 0.05:   # disco de luz cuando gira rapidísimo
        s.append("<defs><radialGradient id='nsd'><stop offset='0' stop-color='#e9fbff' stop-opacity='0.6'/><stop offset='1' stop-color='#bfe9ff' stop-opacity='0'/></radialGradient></defs>"
                 f"<circle cx='{cx}' cy='{cy}' r='{900 * rapido:.0f}' fill='url(#nsd)' opacity='{rapido:.2f}'/>")
    for k in range(3):
        op = (1 - rapido * 0.5) * (1 if k == 0 else 0.35 * rapido)
        a = ang - k * 25
        s.append(f"<g transform='translate({cx},{cy}) rotate({a:.1f})' opacity='{op:.2f}'>"
                 f"<path d='M0 0 L900 -110 L900 110 Z' fill='url(#haz1)'/><path d='M0 0 L900 -110 L900 110 Z' fill='url(#haz1)' transform='rotate(180)'/></g>")
    for i in range(3):   # líneas de campo
        rx = r * (2.2 + i * 0.9)
        s.append(f"<g transform='translate({cx},{cy}) rotate({ang * 0.15 + 90:.1f})'>"
                 f"<ellipse cx='{rx * 0.5:.0f}' cy='0' rx='{rx * 0.5:.0f}' ry='{r * (0.9 + i * 0.4):.0f}' fill='none' stroke='#b388ff' stroke-width='5' opacity='0.55'/>"
                 f"<ellipse cx='{-rx * 0.5:.0f}' cy='0' rx='{rx * 0.5:.0f}' ry='{r * (0.9 + i * 0.4):.0f}' fill='none' stroke='#b388ff' stroke-width='5' opacity='0.55'/></g>")
    s.append(f"<circle cx='{cx}' cy='{cy}' r='{r * 1.9:.0f}' fill='#bfe9ff' opacity='{0.25 + 0.1 * math.sin(t * 9):.2f}'/>")
    s.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='url(#nsg)' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<g transform='translate({cx},{cy}) rotate({ang:.1f})'><path d='M{-r * 0.6:.0f} {-r * 0.3:.0f} Q0 {-r * 0.5:.0f} {r * 0.6:.0f} {-r * 0.3:.0f}' fill='none' stroke='#7ab8e8' stroke-width='5' stroke-linecap='round'/>"
             f"<path d='M{-r * 0.5:.0f} {r * 0.35:.0f} Q0 {r * 0.55:.0f} {r * 0.5:.0f} {r * 0.35:.0f}' fill='none' stroke='#7ab8e8' stroke-width='5' stroke-linecap='round'/></g>")
    return "".join(s)


def balanza(cx, cy, k, t, op):
    """Balancín: la estrella de neutrones (pequeña) baja y el Sol (grande) sube."""
    if op <= 0.01:
        return ""
    a = -14 * ease(k)
    L = 260
    s = [f"<g opacity='{op:.2f}'><path d='M{cx - 46} {cy + 120} L{cx} {cy} L{cx + 46} {cy + 120} Z' fill='#9aa3ad' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>",
         f"<g transform='translate({cx},{cy}) rotate({a:.1f})'>"
         f"<rect x='{-L}' y='-10' width='{2 * L}' height='20' rx='10' fill='#c9a27a' stroke='{INK}' stroke-width='7'/>"
         f"<g transform='rotate({-a:.1f},{-L + 50},-10)'><circle cx='{-L + 50}' cy='-34' r='24' fill='#e9fbff' stroke='{INK}' stroke-width='6'/>"
         f"<circle cx='{-L + 50}' cy='-34' r='40' fill='#bfe9ff' opacity='0.35'/></g>"
         f"<g transform='rotate({-a:.1f},{L - 90},-10)'><circle cx='{L - 90}' cy='-96' r='86' fill='#ffc93c' stroke='{INK}' stroke-width='7'/>"
         f"<circle cx='{L - 118}' cy='-112' r='9' fill='{INK}'/><circle cx='{L - 70}' cy='-112' r='9' fill='{INK}'/>"
         f"<ellipse cx='{L - 94}' cy='-72' rx='12' ry='10' fill='#7a2433' stroke='{INK}' stroke-width='4'/></g>"
         f"</g></g>"]
    return "".join(s)


def esc_pulsar(t, dur, m):
    s = [espacio(t, "#070417", "#1e0f3d", idg="esn", nc1="#b388ff", nc2="#3ad1ff")]
    cx, cy = 1220, 540
    # velocidad de giro: tranquila, luego a toda velocidad
    v = 0.5 + 3.0 * seg(t, m[3], m[3] + 2.0) + 20 * seg(t, m[4] - 0.2, m[4] + 1.5)
    giro = 0.5 * t + 3.0 * max(0, t - m[3] - 1.0) + 20 * max(0, t - m[4] - 0.65)
    rapido = seg(t, m[4], m[4] + 1.2) * (1 - 0.4 * seg(t, m[5] + 0.5, dur))
    # recuerdo: la estrella gigante que explotó
    gig = seg(t, m[1] - 0.2, m[1] + 0.6) * (1 - seg(t, m[1] + 1.8, m[1] + 2.2))
    exp_ = seg(t, m[1] + 1.8, m[1] + 4.0)
    if gig > 0:
        s.append(f"<g opacity='{gig:.2f}'><circle cx='{cx}' cy='{cy}' r='{330 + 10 * math.sin(t * 4):.0f}' fill='#ff6b4a' opacity='0.25'/>"
                 f"<circle cx='{cx}' cy='{cy}' r='280' fill='#ff7a4d' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle cx='{cx - 80}' cy='{cy - 60}' r='60' fill='#ff9b6b' opacity='0.7'/><circle cx='{cx + 90}' cy='{cy + 70}' r='45' fill='#e2553a' opacity='0.7'/></g>")
    if 0 < exp_ < 1:
        for i, col in enumerate(("#fff3a0", "#ff9a3d", "#ff4f8b", "#b388ff")):
            rr = 80 + 900 * ease(exp_) * (1 - i * 0.12)
            s.append(f"<circle cx='{cx}' cy='{cy}' r='{rr:.0f}' fill='none' stroke='{col}' stroke-width='{30 - i * 5}' opacity='{(1 - exp_) * 0.8:.2f}'/>")
        s.append(f"<rect width='{W}' height='{H}' fill='#fff6d0' opacity='{0.6 * (1 - seg(t, m[1] + 1.8, m[1] + 2.6)) * seg(t, m[1] + 1.7, m[1] + 1.9):.2f}'/>")
    if gig < 0.5 or t > m[1] + 2:
        s.append(pulsar(cx, cy, 64, t, giro, rapido))
    if rapido > 0:
        for i in range(3):
            k = ((t * 1.6 + i / 3) % 1)
            s.append(f"<circle cx='{cx}' cy='{cy}' r='{70 + k * 420:.0f}' fill='none' stroke='#e9fbff' stroke-width='8' opacity='{rapido * (1 - k) * 0.7:.2f}'/>")
        s.append(destellos(cx, cy, seg(t, m[4] + 0.2, m[4] + 1.8), 14, 360, "#e9fbff"))
    # tamaño de una ciudad y más masa que el Sol
    s.append(balanza(560, 640, seg(t, m[2] + 1.0, m[2] + 2.4), t, seg(t, m[2] - 0.2, m[2] + 0.4) * (1 - seg(t, m[3] + 0.6, m[3] + 1.2))))
    # Lumo
    bal = seg(t, m[2] - 0.2, m[2] + 0.4) * (1 - seg(t, m[3] + 0.6, m[3] + 1.2))
    llega = seg(t, 0, 2.4)
    sale = seg(t, m[5] + 0.6, dur)
    lx = lerp(-200, 520, llega) + lerp(0, -120, bal) + lerp(0, 220, sale)
    ly = 520 + 20 * math.sin(t * 1.7) - lerp(0, 160, bal)
    mareo = seg(t, m[4] + 0.6, m[4] + 0.7) * (1 - seg(t, m[5] + 0.3, m[5] + 0.4))
    s.append(lumo(lx, ly, 0.7 - 0.12 * bal, t, ang=(t * 360 * 1.2) % 360 * mareo + 4 * math.sin(t * 1.5) * (1 - mareo),
                  fuego=0.6, mira=1.0, mareo=mareo, susto=seg(t, m[1] + 1.8, m[1] + 2.1) * (1 - seg(t, m[1] + 3.4, m[1] + 3.8))))
    return "".join(s)


# ================= capítulo 4: Andrómeda =================
def galaxia(cx, cy, r, t, gid, brillo=1.0):
    """Galaxia espiral vista inclinada: halo, brazos azulados, polvo y núcleo amarillo; gira despacio."""
    rot = t * 3
    s = [f"<defs><radialGradient id='{gid}h'><stop offset='0' stop-color='#cfe2ff' stop-opacity='{0.55 * brillo:.2f}'/>"
         f"<stop offset='1' stop-color='#7a8cff' stop-opacity='0'/></radialGradient>"
         f"<radialGradient id='{gid}c'><stop offset='0' stop-color='#fffbe8'/><stop offset='0.5' stop-color='#ffe7a3' stop-opacity='0.9'/>"
         f"<stop offset='1' stop-color='#ffcf7a' stop-opacity='0'/></radialGradient></defs>",
         f"<g transform='translate({cx:.0f},{cy:.0f}) rotate(-28) scale(1,0.42)'>",
         f"<circle r='{r * 1.25:.0f}' fill='url(#{gid}h)'/>"]
    for brazo in range(2):
        for capa, (col, ancho, op) in enumerate((("#8fb4ff", r * 0.2, 0.55), ("#dbe7ff", r * 0.08, 0.8), ("#5a3d2e", r * 0.035, 0.6))):
            pts = []
            for i in range(40):
                a = i / 39 * 4.2 + brazo * math.pi + math.radians(rot)
                rr = r * (0.12 + 0.9 * i / 39)
                off = 0.18 if capa == 2 else 0
                pts.append(f"{rr * math.cos(a - off):.0f},{rr * math.sin(a - off):.0f}")
            s.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{col}' stroke-width='{ancho:.0f}' stroke-linecap='round' stroke-linejoin='round' opacity='{op * brillo:.2f}'/>")
    for a, d, rr in GAL_EST:
        aa = a + math.radians(rot)
        s.append(f"<circle cx='{r * d * math.cos(aa):.0f}' cy='{r * d * math.sin(aa):.0f}' r='{rr * 1.6:.1f}' fill='#ffffff' opacity='{0.75 * brillo:.2f}'/>")
    s.append(f"<circle r='{r * 0.42:.0f}' fill='url(#{gid}c)'/>")
    s.append("</g>")
    # dos galaxias satélite
    s.append(f"<ellipse cx='{cx + r * 0.55:.0f}' cy='{cy + r * 0.08:.0f}' rx='{r * 0.07:.0f}' ry='{r * 0.06:.0f}' fill='#fff3cf' opacity='{0.8 * brillo:.2f}'/>"
             f"<ellipse cx='{cx - r * 0.35:.0f}' cy='{cy - r * 0.55:.0f}' rx='{r * 0.12:.0f}' ry='{r * 0.07:.0f}' fill='#fff3cf' opacity='{0.6 * brillo:.2f}'/>")
    return "".join(s)


def nina(x, y, s, t, senala=0.0, brillo=0.0):
    """Niña de pie en la colina, de perfil, mirando al cielo (arriba a la derecha)."""
    brazo = lerp(20, -120, ease(senala))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-22 -10 L-30 0 M22 -10 L30 0' stroke='{INK}' stroke-width='8'/>"
            f"<rect x='-22' y='-80' width='18' height='72' rx='8' fill='#3a4a8a' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='4' y='-80' width='18' height='72' rx='8' fill='#3a4a8a' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-34 -80 L-26 -170 Q0 -184 26 -170 L34 -80 Z' fill='#ff6b6b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<g transform='translate(14,-160) rotate({brazo:.0f})'><rect x='-10' y='0' width='20' height='80' rx='10' fill='#ff6b6b' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='86' r='12' fill='#e8a87c' stroke='{INK}' stroke-width='5'/></g>"
            f"<g transform='rotate(-22,0,-200)'>"
            f"<circle cx='0' cy='-212' r='42' fill='#e8a87c' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-40 -220 Q-36 -262 4 -258 Q30 -256 40 -236 Q10 -240 -6 -228 Q-20 -200 -40 -196 Z' fill='#4a2c1a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<circle cx='-44' cy='-196' r='16' fill='#4a2c1a' stroke='{INK}' stroke-width='5'/>"
            f"<ellipse cx='22' cy='-214' rx='7' ry='9' fill='{INK}'/><circle cx='24' cy='-217' r='3' fill='#fff'/>"
            f"<circle cx='22' cy='-214' r='{14 * brillo:.0f}' fill='#fff6a8' opacity='{0.6 * brillo:.2f}'/>"
            f"<path d='M14 -190 Q26 -184 34 -194' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
            f"<circle cx='4' cy='-196' r='7' fill='#ff9ea0' opacity='0.7'/></g></g>")


def esc_andromeda(t, dur, m):
    s = [espacio(t, "#040620", "#141a4a", idg="esa", nc1="#7a8cff", nc2="#ff5ad8")]
    gx, gy = 1420, 470
    z = lerp(2.4, 1.0, seg(t, m[2] - 0.3, m[2] + 2.6))
    brillo = 1 + 0.0 * t
    escena = [galaxia(gx, gy, 300, t, "and", 0.9 + 0.1 * math.sin(t * 2))]
    # colina, árbol y niña (solo se ven al alejarnos)
    escena.append(f"<path d='M-200 1180 L-200 820 Q300 720 760 790 Q1200 860 2100 800 L2100 1180 Z' fill='#1b2a4a' stroke='{INK}' stroke-width='{LW}'/>"
                  f"<path d='M-200 1180 L-200 900 Q500 860 1100 900 Q1600 930 2100 890 L2100 1180 Z' fill='#142039'/>")
    sen = seg(t, m[3] + 0.2, m[3] + 1.0)
    llega_luz = seg(t, m[2] + 1.6, m[4] + 1.2)
    escena.append(nina(560, 790, 1.0, t, sen, seg(t, m[4] + 1.0, m[4] + 1.6)))
    # la luz viaja desde Andrómeda hasta el ojo de la niña
    ox, oy = 560 + 0, 790 - 214 * 1.0 - 8
    ox += 30
    if llega_luz > 0:
        escena.append(f"<line x1='{gx - 40}' y1='{gy + 20}' x2='{ox:.0f}' y2='{oy:.0f}' stroke='#fff6a8' stroke-width='4' stroke-dasharray='3 18' stroke-linecap='round' opacity='{0.6 * min(1, llega_luz * 4):.2f}'/>")
        if llega_luz < 1:
            px, py = lerp(gx - 40, ox, llega_luz), lerp(gy + 20, oy, llega_luz)
            escena.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='26' fill='#fff6a8' opacity='0.35'/>" + estrellita(px, py, 11, 1.0, "#fff6a8"))
        else:
            escena.append(f"<line x1='{gx - 40}' y1='{gy + 20}' x2='{ox:.0f}' y2='{oy:.0f}' stroke='#fff6a8' stroke-width='10' stroke-linecap='round' opacity='{0.5 * (1 - seg(t, m[5], m[5] + 1.5)):.2f}'/>")
    s.append(f"<g transform='translate({gx},{gy}) scale({z:.3f}) translate({-gx},{-gy})'>{''.join(escena)}</g>")
    s.append(destellos(ox, oy, seg(t, m[4] + 1.0, m[4] + 2.6), 12, 150))
    # estrella fugaz al final
    ef = seg(t, m[5] + 0.2, m[5] + 1.6)
    if 0 < ef < 1:
        x0, y0 = lerp(700, 1200, ef), lerp(260, 380, ef)
        s.append(f"<line x1='{x0:.0f}' y1='{y0:.0f}' x2='{x0 - 220:.0f}' y2='{y0 - 50:.0f}' stroke='#fff6a8' stroke-width='7' stroke-linecap='round' opacity='{1 - ef:.2f}'/>"
                 + estrellita(x0, y0, 10, 1 - ef))
    # Lumo: primero junto a la galaxia, luego baja junto a la niña
    baja = seg(t, m[2] - 0.3, m[2] + 2.6)
    llega = seg(t, 0, 2.4)
    lx = lerp(lerp(-200, 560, llega), 300, baja) + 20 * math.sin(t * 0.9)
    ly = lerp(560, 470, baja) + 18 * math.sin(t * 1.6)
    s.append(lumo(lx, ly, lerp(0.75, 0.55, baja), t, ang=4 * math.sin(t * 1.4), fuego=0.5, mira=1.0,
                  guino=(m[5] + 0.6 < t < m[5] + 1.0), susto=seg(t, m[4] + 1.0, m[4] + 1.3) * (1 - seg(t, m[5], m[5] + 0.3))))
    return "".join(s)


# ================= capítulo 5: el cuásar y su nube de agua =================
def cuasar(cx, cy, t, brillo, agujero=1.0):
    s = ["<defs><radialGradient id='disco' cx='0.5' cy='0.5' r='0.5'><stop offset='0.18' stop-color='#ffffff'/>"
         "<stop offset='0.4' stop-color='#ffe27a'/><stop offset='0.7' stop-color='#ff8a2a'/><stop offset='1' stop-color='#c2185b'/></radialGradient>"
         "<linearGradient id='chorro' x1='0' y1='1' x2='0' y2='0'><stop offset='0' stop-color='#e9fbff' stop-opacity='0.95'/>"
         "<stop offset='1' stop-color='#7ad3ff' stop-opacity='0'/></linearGradient>"
         "<radialGradient id='qglow'><stop offset='0' stop-color='#ffe7a3' stop-opacity='0.9'/><stop offset='0.4' stop-color='#ff9a3d' stop-opacity='0.35'/>"
         "<stop offset='1' stop-color='#ff4f8b' stop-opacity='0'/></radialGradient></defs>"]
    g = [f"<g transform='translate({cx},{cy}) rotate(-14)'>"]
    g.append(f"<circle r='{460 + 80 * brillo:.0f}' fill='url(#qglow)' opacity='{0.3 + 0.7 * brillo:.2f}'/>")
    # chorros
    for sy in (1, -1):
        g.append(f"<g transform='scale(1,{sy})'><path d='M-26 0 L-70 -560 L70 -560 L26 0 Z' fill='url(#chorro)' opacity='{0.4 + 0.5 * brillo:.2f}'/></g>")
    # disco (mitad de atrás), agujero, disco (mitad de delante)
    g.append(f"<ellipse rx='380' ry='92' fill='url(#disco)' stroke='{INK}' stroke-width='7'/>")
    for i in range(5):
        a0 = (t * 80 + i * 72) % 360
        g.append(f"<ellipse rx='{150 + i * 45}' ry='{36 + i * 11}' fill='none' stroke='#fff6c8' stroke-width='5' stroke-dasharray='60 {120 + i * 30}' "
                 f"stroke-dashoffset='{-a0 * (3 + i):.0f}' opacity='0.6'/>")
    rh = 78 * agujero
    g.append(f"<path d='M{-rh * 1.5:.0f} 0 A{rh * 1.5:.0f} {rh * 1.5:.0f} 0 0 1 {rh * 1.5:.0f} 0' fill='none' stroke='#ffe27a' stroke-width='16' opacity='0.9'/>")
    g.append(f"<circle r='{rh:.0f}' fill='#000' stroke='#ffb347' stroke-width='5'/>")
    g.append(f"<path d='M-380 0 A380 92 0 0 0 380 0 L{rh + 6:.0f} 0 A{rh + 6:.0f} {rh * 0.3:.0f} 0 0 1 {-rh - 6:.0f} 0 Z' fill='url(#disco)' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for i in range(4):
        a0 = (t * 90 + i * 90) % 360
        g.append(f"<path d='M{-300 + i * 40} 10 A{300 - i * 40} {70 - i * 10} 0 0 0 {300 - i * 40} 10' fill='none' stroke='#fffbe0' stroke-width='4' "
                 f"stroke-dasharray='50 90' stroke-dashoffset='{a0 * 2:.0f}' opacity='0.7'/>")
    g.append("</g>")
    return "".join(s + g)


def nube_agua(cx, cy, k, t):
    """Nube de vapor de agua gigante alrededor del cuásar."""
    if k <= 0.01:
        return ""
    s = [f"<g opacity='{k:.2f}'>"]
    for i in range(14):
        a = i / 14 * 2 * math.pi + t * 0.08
        rr = 560 * (0.75 + 0.25 * k) + 40 * math.sin(t + i)
        x, y = cx + rr * math.cos(a), cy + rr * 0.55 * math.sin(a)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{150 + 30 * math.sin(i * 2.3):.0f}' fill='#7ad3ff' opacity='0.22'/>")
    for i in range(18):
        a = i / 18 * 2 * math.pi + t * 0.25
        rr = 470 + 60 * math.sin(i * 1.7)
        s.append(gota(cx + rr * math.cos(a), cy + rr * 0.5 * math.sin(a), 0.9 + 0.2 * math.sin(t * 3 + i), 0.85))
    s.append("</g>")
    return "".join(s)


def esc_cuasar(t, dur, m):
    s = [espacio(t, "#04020f", "#1a0626", vel=1.0 - seg(t, 0.4, 2.2), idg="esq", nc1="#ff4f8b", nc2="#5ac8ff")]
    cx, cy = 1260, 560
    brillo = 0.25 + 0.75 * seg(t, m[1] + 0.2, m[1] + 1.4)
    s.append(nube_agua(cx, cy, seg(t, m[3] + 0.1, m[3] + 2.0), t))
    s.append(cuasar(cx, cy, t, brillo, 1.0 + 0.25 * seg(t, m[2] + 0.4, m[2] + 1.6)))
    fl = seg(t, m[1] + 0.1, m[1] + 0.5) * (1 - seg(t, m[1] + 0.5, m[1] + 1.4))
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff6d0' opacity='{0.75 * fl:.2f}'/>")
    s.append(destellos(cx, cy, seg(t, m[1] + 0.3, m[1] + 1.8), 14, 480))
    # comparación: los océanos de la Tierra (una gotita) frente a la nube
    cmp_ = seg(t, m[4] - 0.2, m[4] + 0.6)
    llena = seg(t, m[4] + 0.8, m[4] + 3.4)
    if cmp_ > 0:
        s.append(mini_tierra(330, 790, 40, cmp_) + gota(410, 760, 0.9, cmp_))
        n = int(len(GOTAS) * llena)
        for x, y, sc, f in GOTAS[:n]:
            s.append(gota(x, y + 8 * math.sin(t * 3 + f * 6), sc, 0.9))
        if llena > 0:
            s.append(f"<rect width='{W}' height='{H}' fill='#5ac8ff' opacity='{0.12 * llena:.2f}'/>")
    s.append(destellos(960, 560, seg(t, m[5], m[5] + 1.6), 16, 520, "#bff0ff"))
    # Lumo
    llega = seg(t, 0, 2.2)
    tira = seg(t, m[2], m[2] + 1.0) * (1 - seg(t, m[3] - 0.4, m[3] + 0.4))
    lx = lerp(-260, 470, llega) + 60 * tira + 6 * math.sin(t * 40) * tira
    ly = 430 + 20 * math.sin(t * 1.6) + lerp(0, -40, cmp_)
    s.append(lumo(lx, ly, 0.66, t, ang=4 * math.sin(t * 1.4) + 10 * tira, fuego=0.5 + 0.9 * tira + 0.6 * (1 - llega), mira=1.0,
                  sudor=tira, susto=max(seg(t, m[1] + 0.2, m[1] + 0.5) * (1 - seg(t, m[1] + 2.5, m[1] + 3)), seg(t, m[4] + 0.6, m[4] + 1.0))))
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
    s = [espacio(t, "#0b0a2e", "#2a1559", idg="esf")]
    sube = seg(t, 0, 3.0)
    ty = lerp(1500, 1430, sube)
    s.append(f"<circle cx='960' cy='{ty:.0f}' r='{800 + 10 * math.sin(t * 2):.0f}' fill='#6fd0ff' opacity='0.2'/>")
    s.append(tierra("tie3", 960, ty, 760, t, 0.03, 0.15))
    llega = seg(t, 0, 2.4)
    lx = lerp(-300, 470, llega) + lerp(0, -40, seg(t, m[1] - 0.5, m[1] + 1.0)); ly = 500 + 20 * math.sin(t * 2)
    s.append(destellos(lx, ly, seg(t, 1.8, 3.2), 12, 240))
    s.append(lumo(lx, ly, 0.85, t, ang=4 * math.sin(t * 1.6), fuego=0.7, guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=0.5))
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
    {"titulo": "¿Un planeta donde llueve cristal?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Y si te digo que hay un planeta donde llueve cristal… ¡de lado!?",
                "Hoy viajamos fuera del sistema solar… y la última parada te va a dejar con la boca abierta.",
                "Sube a Lumo, una navecita que salta de estrella en estrella.",
                "Suscríbete para no perderte ningún viaje… ¡y despegamos!"]},
    {"titulo": "1. A un día luz de casa", "escena": esc_voyager, "tarjeta": "CAPÍTULO 1 · A UN DÍA LUZ",
     "frases": ["Salimos del sistema solar y, en la oscuridad, nos encontramos con una vieja amiga: la sonda Voyager uno.",
                "Despegó de la Tierra en mil novecientos setenta y siete, y lleva casi cincuenta años viajando sin parar.",
                "Es el objeto fabricado por humanos que más lejos ha llegado.",
                "Está tan lejos que un mensaje enviado desde la Tierra, que viaja a la velocidad de la luz, tarda un día entero en llegar hasta ella.",
                "Lo consiguió hace solo unas semanas, el dieciocho de noviembre: ¡es la primera vez en la historia!"],
     "grandes": {3: "24 HORAS"}},
    {"titulo": "2. El planeta donde llueve cristal", "escena": esc_planeta, "tarjeta": "CAPÍTULO 2 · EL PLANETA AZUL",
     "frases": ["Damos un gran salto hasta un planeta azul precioso, a sesenta y tres años luz de casa.",
                "Desde lejos parece la Tierra… pero aquí no hay ni una gota de océano.",
                "Su azul viene de un aire lleno de partículas de cristal, y la temperatura pasa de mil grados.",
                "Y el viento sopla a más de siete mil kilómetros por hora.",
                "Por eso los científicos creen que aquí llueve cristal… ¡de lado!"],
     "grandes": {2: "+1.000 °C", 3: "7.000 km/h"}},
    {"titulo": "3. La peonza más rápida del universo", "escena": esc_pulsar, "tarjeta": "CAPÍTULO 3 · LA PEONZA CÓSMICA",
     "frases": ["Seguimos viajando, y a lo lejos vemos algo que parpadea, como un faro en el espacio.",
                "Es una estrella de neutrones: lo que queda de una estrella gigante que explotó.",
                "Es pequeña como una ciudad, pero tiene más masa que todo nuestro Sol.",
                "Y esta en concreto es la que gira más deprisa de todas las que conocemos.",
                "¡Da setecientas dieciséis vueltas… en un solo segundo!",
                "Pero lo más raro nos espera mucho, muchísimo más lejos."],
     "grandes": {4: "716 VUELTAS"}},
    {"titulo": "4. Una luz que viene del pasado", "escena": esc_andromeda, "tarjeta": "CAPÍTULO 4 · ANDRÓMEDA",
     "frases": ["Salimos de nuestra galaxia, la Vía Láctea, y nos acercamos a la vecina: la galaxia de Andrómeda.",
                "Es un remolino gigante de estrellas.",
                "Está tan lejos que su luz tarda dos millones y medio de años en llegar a la Tierra.",
                "Y, en una noche muy oscura, puedes verla a simple vista, como una manchita borrosa.",
                "Así que, cuando la miras, ves una luz que salió de allí cuando aún no existía ningún ser humano como nosotros.",
                "¡Mirar al cielo es mirar al pasado!"],
     "grandes": {2: "2,5 MILLONES"}},
    {"titulo": "5. El océano más grande del universo", "escena": esc_cuasar, "tarjeta": "CAPÍTULO 5 · EL OCÉANO DEL ESPACIO",
     "frases": ["Última parada, la más lejana de todas: a más de doce mil millones de años luz.",
                "Aquí brilla un cuásar: un agujero negro que se traga el gas de su alrededor, y ese gas brilla como mil billones de soles.",
                "El agujero negro tiene veinte mil millones de veces la masa del Sol.",
                "Y a su alrededor flota una nube enorme… de vapor de agua.",
                "¿Cuánta agua? ¡Ciento cuarenta billones de veces toda el agua de los océanos de la Tierra!",
                "Es la mayor reserva de agua que se ha descubierto en el universo."],
     "grandes": {4: "140 BILLONES"}, "extra": 0.8},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y aquí termina nuestro viaje más lejano. ¡Lumo ya vuelve a casa!",
                "Si te ha encantado, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
