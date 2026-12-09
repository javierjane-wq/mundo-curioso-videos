"""Episodio: "Viaje por los volcanes y terremotos más alucinantes" con Pómez, una piedrecita volcánica voladora.

Datos (verificados el 09-12-2026):
- Kawah Ijen (Java, Indonesia): el «fuego azul» no es lava: son gases de azufre que salen por las grietas
  a hasta 600 °C, arden al tocar el aire con llamas de hasta 5 m y parte se condensa en azufre líquido
  que sigue ardiendo mientras baja por la ladera; solo se ve de noche (National Geographic, 30-01-2014,
  «Stunning Electric-Blue Flames Erupt From Volcanoes»; Smithsonian Magazine).
- Ol Doinyo Lengai (Tanzania): lava de natrocarbonatita a 500-600 °C, frente a 1.160 °C de la de Kilauea;
  es negra o marrón, muy fluida («como barro»), de día no brilla (solo de noche, rojo apagado) y se vuelve
  blanca al absorber agua (USGS Volcano Watch «World's coolest lava in Africa»; NASA Earth Observatory
  «Changes on Ol Doinyo Lengai», 2009).
- Surtsey (Islandia): la erupción empezó a unos 130 m bajo el mar y el 14-11-1963 surgió una isla nueva;
  creció 3 años y medio (hasta junio de 1967); solo la pisan científicos; en 2008 tenía 69 especies de
  plantas y al menos 15 especies de aves crían allí (EarthSky 2021; Britannica «Surtsey»).
- Terremoto de Japón del 11-03-2011, magnitud 9,0: según los cálculos de Richard Gross (NASA JPL) desplazó
  el eje de la Tierra unos 17 cm y acortó el día unos 1,8 microsegundos (NASA JPL, 14-03-2011).
- Krakatoa, 27-08-1883: el sonido más fuerte de la historia; se oyó en la isla Rodrigues, a unas 3.000
  millas (~4.800 km); a unos 64 km (40 millas) a más de la mitad de la tripulación del Norham Castle se le
  rompieron los tímpanos; la onda de presión dio la vuelta al mundo 3-4 veces en cada sentido y los
  barómetros la registraron hasta 5 días (Nautilus, Aatish Bhatia, 2014).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-09-historia"
TITULO = "Viaje por los volcanes y terremotos"
VOZ = "em_santa"
VELOCIDAD = 0.95
MUSICA = 88

W, H = 1920, 1080
rng = np.random.default_rng(1209)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 520), rng.uniform(1.5, 4), rng.uniform(0, 6)) for _ in range(70)]
CHISPAS = [(rng.uniform(-1, 1), rng.uniform(0.6, 1.0), rng.uniform(0, 1), rng.uniform(5, 12)) for _ in range(40)]
POROS = [(-55, -45, 8), (-20, -62, 6), (45, -55, 7), (62, 10, 6), (-70, 25, 7), (20, 55, 8), (-30, 50, 5), (75, -20, 5), (-5, 70, 5)]


# ================= piezas comunes =================
def cielo(id_, top, bot, y2=1):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='{y2}'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def estrellas(t, op=1.0, hasta=520):
    s = []
    for x, y, r, f in ESTRELLAS:
        if y > hasta:
            continue
        a = op * (0.55 + 0.45 * math.sin(t * 2.2 + f))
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


def humo(x, y, t, n=9, col1="#6b5b63", col2="#3a3038", alto=520, ancho=110, deriva=80, vel=0.3, fase=0.0, op=0.85):
    s = []
    for i in range(n):
        k = (t * vel + i / n + fase) % 1
        cx = x + 30 * math.sin(k * 5 + fase * 6) + k * deriva
        cy = y - k * alto
        r = 25 + k * ancho
        s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}' fill='{mix(col1, col2, k)}' stroke='{INK}' stroke-width='4' "
                 f"stroke-opacity='{0.35 * (1 - k):.2f}' opacity='{op * (1 - k) ** 0.8:.2f}'/>")
    return "".join(s)


def fuente_lava(x, y, t, fuerza=1.0, alto=260, cols=("#ffe14d", "#ff8a1a", "#e8382f")):
    if fuerza <= 0:
        return ""
    s = [f"<circle cx='{x}' cy='{y}' r='{90 * fuerza:.0f}' fill='#ffb347' opacity='{0.35 * fuerza:.2f}'/>"]
    for i, (vx, v, f, r) in enumerate(CHISPAS):
        k = (t * 0.9 + f) % 1
        px = x + vx * 260 * fuerza * k
        py = y - (4 * k * (1 - k)) * alto * v * fuerza
        s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{r * (1 - 0.4 * k):.1f}' fill='{cols[i % 3]}' stroke='{INK}' stroke-width='2.5'/>")
    return "".join(s)


def volcan(cx, base, ancho, alto, crater, col="#5b3a36", sombra="#3f2724", cima=None):
    top = base - alto
    s = [f"<path d='M{cx - ancho} {base} Q{cx - ancho * 0.45} {base - alto * 0.35} {cx - crater} {top} "
         f"L{cx + crater} {top} Q{cx + ancho * 0.45} {base - alto * 0.35} {cx + ancho} {base} Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M{cx + crater * 0.3} {top + 4} Q{cx + ancho * 0.35} {base - alto * 0.35} {cx + ancho * 0.92} {base} "
         f"L{cx + ancho} {base} Q{cx + ancho * 0.45} {base - alto * 0.35} {cx + crater} {top} Z' fill='{sombra}' opacity='0.8'/>"]
    if cima:
        s.append(cima)
    s.append(f"<ellipse cx='{cx}' cy='{top}' rx='{crater}' ry='{crater * 0.18:.0f}' fill='{mix(sombra, '#000000', 0.4)}' stroke='{INK}' stroke-width='7'/>")
    return "".join(s)


def pomez(x, y, s, t, ang=0.0, guino=False, susto=0.0, mira=0.0, luz=None):
    """Pómez: piedrecita de piedra pómez con poros, ojos grandes y una hélice en la cabeza."""
    parp = 0.12 if ((t % 3.9) < 0.13 or guino) else 1.0
    hel = math.cos(t * 22)
    cuerpo = "#dccaa6" if luz is None else mix("#dccaa6", luz, 0.35)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>",
         f"<ellipse cx='0' cy='118' rx='70' ry='10' fill='#000' opacity='0.12'/>",
         # hélice
         f"<rect x='-7' y='-128' width='14' height='40' rx='5' fill='#8a8f96' stroke='{INK}' stroke-width='5'/>",
         f"<ellipse cx='0' cy='-132' rx='{18 + 100 * abs(hel):.0f}' ry='11' fill='#ff5a4a' stroke='{INK}' stroke-width='6'/>",
         f"<ellipse cx='0' cy='-132' rx='105' ry='9' fill='#ff5a4a' opacity='0.18'/>",
         f"<circle cx='0' cy='-132' r='11' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>",
         # cuerpo
         f"<path d='M-98 5 Q-104 -78 -22 -95 Q62 -104 98 -42 Q118 22 72 74 Q12 104 -60 82 Q-112 52 -98 5 Z' fill='{cuerpo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M98 -30 Q112 24 72 70 Q12 100 -58 80 Q10 78 55 50 Q88 18 98 -30 Z' fill='#bda67f' opacity='0.8'/>"]
    for px, py, r in POROS:
        g.append(f"<circle cx='{px}' cy='{py}' r='{r}' fill='#a8916a'/>")
    # ojos
    e = 1 + 0.3 * susto
    for ex in (-34, 30):
        g.append(f"<ellipse cx='{ex}' cy='-12' rx='{24 * e:.1f}' ry='{27 * e:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<g transform='translate({ex + 6 * mira:.1f},-8) scale(1,{parp})'><circle r='{13 * (1 - 0.35 * susto):.1f}' fill='{INK}'/>"
                 f"<circle cx='-4' cy='-5' r='4.5' fill='#fff'/></g>")
    g.append("<ellipse cx='-66' cy='22' rx='14' ry='8' fill='#ff8fa0' opacity='0.7'/><ellipse cx='62' cy='22' rx='14' ry='8' fill='#ff8fa0' opacity='0.7'/>")
    if susto > 0.5:
        g.append(f"<ellipse cx='-2' cy='36' rx='13' ry='16' fill='#7a2a2a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-24 30 Q-2 50 22 30' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def llama(x, y, h, w, t, fase, c1="#3ad1ff", c2="#c8f6ff"):
    h = h * (1 + 0.14 * math.sin(t * 11 + fase))
    sw = w * 0.45 * math.sin(t * 7 + fase)
    return (f"<ellipse cx='{x:.0f}' cy='{y - h * 0.4:.0f}' rx='{w * 1.6:.0f}' ry='{h * 0.7:.0f}' fill='{c1}' opacity='0.18'/>"
            f"<path d='M{x - w:.0f} {y:.0f} Q{x - w * 1.15:.0f} {y - h * 0.5:.0f} {x + sw:.0f} {y - h:.0f} Q{x + w * 1.15:.0f} {y - h * 0.5:.0f} {x + w:.0f} {y:.0f} Z' "
            f"fill='{c1}' opacity='0.92' stroke='#1b5c8a' stroke-width='4'/>"
            f"<path d='M{x - w * 0.5:.0f} {y:.0f} Q{x - w * 0.55:.0f} {y - h * 0.3:.0f} {x + sw * 0.6:.0f} {y - h * 0.6:.0f} Q{x + w * 0.55:.0f} {y - h * 0.3:.0f} {x + w * 0.5:.0f} {y:.0f} Z' fill='{c2}'/>")


def termometro(x, y, k, op, col="#e8382f", alto=280):
    if op <= 0:
        return ""
    return (f"<g transform='translate({x},{y})' opacity='{op:.2f}'>"
            f"<rect x='-26' y='{-alto}' width='52' height='{alto + 10}' rx='26' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-12' y='{-alto * k + 10:.0f}' width='24' height='{alto * k:.0f}' fill='{col}'/>"
            f"<circle cy='40' r='50' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<line x1='26' y1='{-alto + 40 + i * 50}' x2='6' y2='{-alto + 40 + i * 50}' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + "</g>")


def sacudida(t, k):
    if k <= 0:
        return 0.0, 0.0
    return 14 * k * math.sin(t * 61), 10 * k * math.sin(t * 47 + 1)


def mar(t, y, top="#2a7fc0", bot="#0b3d70", id_="mar", op=1.0, amp=12):
    ola = "".join(f"Q{60 + i * 120:.0f} {y - 6 + amp * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} {y} " for i in range(17))
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{bot}'/></linearGradient></defs>"
            f"<path d='M0 {y} {ola} L1920 1080 L0 1080 Z' fill='url(#{id_})' fill-opacity='{op:.2f}' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<path d='M{(i * 260 + t * 40) % 2000 - 40:.0f} {y + 50 + (i * 53) % 280:.0f} q30 -12 60 0' fill='none' stroke='#bfe9ff' stroke-width='6' stroke-linecap='round' opacity='0.6'/>" for i in range(8)))


def tierra_globo(cx, cy, r, t, vel=0.05, id_="glo", eje=23.0):
    """Planeta Tierra con océanos, continentes (manchas verdes) que giran, nubes y sombra."""
    s = [f"<defs><clipPath id='{id_}c'><circle cx='{cx}' cy='{cy}' r='{r}'/></clipPath>"
         f"<radialGradient id='{id_}g' cx='0.35' cy='0.35' r='0.8'><stop offset='0' stop-color='#5ec2ff'/><stop offset='1' stop-color='#1a5fb0'/></radialGradient></defs>",
         f"<circle cx='{cx}' cy='{cy}' r='{r + 26}' fill='#7fd3ff' opacity='0.25'/>",
         f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='url(#{id_}g)'/>",
         f"<g clip-path='url(#{id_}c)'><g transform='rotate({eje - 23:.2f},{cx},{cy})'>"]
    masas = [(0.0, -0.35, 0.32, 0.22), (0.25, 0.25, 0.22, 0.35), (0.55, -0.2, 0.4, 0.28), (0.7, 0.35, 0.18, 0.15), (0.85, -0.05, 0.12, 0.3)]
    off = (t * vel) % 1
    for u, v, a, b in masas:
        for k in (-1, 0, 1):
            px = cx - r + ((u + off) % 1 + k) * 2.2 * r
            s.append(f"<ellipse cx='{px:.0f}' cy='{cy + v * r:.0f}' rx='{a * r:.0f}' ry='{b * r:.0f}' fill='#55c25e' stroke='#2f8a3a' stroke-width='6'/>")
    for k in (-1, 0, 1):
        px = cx - r + ((0.4 + off * 1.3) % 1 + k) * 2.2 * r
        s.append(f"<path d='M{px:.0f} {cy - r * 0.55:.0f} q{r * 0.2:.0f} -18 {r * 0.45:.0f} 0' fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.75'/>")
    s.append(f"<ellipse cx='{cx}' cy='{cy - r * 0.97:.0f}' rx='{r * 0.45:.0f}' ry='{r * 0.12:.0f}' fill='#f4fbff'/>"
             f"<ellipse cx='{cx}' cy='{cy + r * 0.97:.0f}' rx='{r * 0.5:.0f}' ry='{r * 0.13:.0f}' fill='#f4fbff'/></g>"
             f"<path d='M{cx + r * 0.25:.0f} {cy - r * 1.1:.0f} A{r} {r} 0 0 1 {cx + r * 0.25:.0f} {cy + r * 1.1:.0f} A{r * 1.25:.0f} {r * 1.25:.0f} 0 0 0 {cx + r * 0.25:.0f} {cy - r * 1.1:.0f} Z' fill='#001030' opacity='0.3'/></g>")
    s.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(s)


def espacio(t, id_="esp"):
    return cielo(id_, "#0b0a2e", "#2a1559") + estrellas(t, 1.0, 1080) + "".join(
        f"<circle cx='{x:.0f}' cy='{(y * 2.07) % 1080:.0f}' r='{r * 0.7:.1f}' fill='#fff' opacity='0.5'/>" for x, y, r, f in ESTRELLAS[:40])


# ================= capítulos =================
def esc_intro(t, dur, m):
    s = [cielo("ci0", "#2b1b4a", "#ff7a45"), estrellas(t, 0.8, 300)]
    s.append(f"<path d='M0 820 L260 640 L420 720 L640 600 L820 760 L1500 700 L1700 610 L1920 700 L1920 1080 L0 1080 Z' fill='#4a2f5a' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.9'/>")
    fuerza = 0.8 + 0.4 * seg(t, m[0] + 1.0, m[0] + 2.5)
    s.append(humo(1150, 470, t, 9, "#7a5a63", "#3a2a33", 520, 130, -260, 0.22))
    s.append(fuente_lava(1150, 520, t, fuerza, 300))
    rios = ["M1130 530 Q1080 650 1010 760 T900 1000", "M1170 530 Q1220 640 1270 720 T1400 1000", "M1150 530 Q1160 700 1120 1000"]
    s.append(volcan(1150, 1080, 720, 560, 95))
    for i, d in enumerate(rios):
        s.append(f"<path d='{d}' fill='none' stroke='#ffb347' stroke-width='34' stroke-linecap='round' opacity='0.35'/>"
                 f"<path d='{d}' fill='none' stroke='#ff7a1a' stroke-width='18' stroke-linecap='round'/>"
                 f"<path d='{d}' fill='none' stroke='#ffe14d' stroke-width='7' stroke-linecap='round' stroke-dasharray='30 40' stroke-dashoffset='{-t * 90 - i * 20:.0f}'/>")
    s.append(f"<ellipse cx='1150' cy='522' rx='95' ry='17' fill='#ff9a2e' stroke='{INK}' stroke-width='7'/>")
    azul = seg(t, m[0] + 1.0, m[0] + 1.6) * (1 - seg(t, m[1] + 1.0, m[1] + 2.0))
    if azul > 0:
        s.append(f"<g opacity='{azul:.2f}'>" + llama(1110, 530, 230 * azul, 40, t, 0) + llama(1190, 530, 190 * azul, 34, t, 2) + llama(1150, 528, 300 * azul, 50, t, 4) + "</g>")
    s.append(f"<path d='M0 960 Q300 930 560 960 T1100 950 T1920 965 L1920 1080 L0 1080 Z' fill='#2a1a1e' stroke='{INK}' stroke-width='{LW}'/>")
    entra = seg(t, 0, 2.4)
    va = seg(t, m[2] + 0.3, dur)
    x = lerp(-220, 480, entra) + lerp(0, 380, va)
    y = 470 + 18 * math.sin(t * 2.2) - lerp(0, 60, va)
    vuelta = 360 * seg(t, m[1] + 0.6, m[1] + 1.8)
    s.append(pomez(x, y, 0.95 * lerp(1, 0.7, va), t, ang=6 * math.sin(t * 1.7) + vuelta, guino=(m[1] + 2.0 < t < m[1] + 2.4),
                   mira=1.0, susto=seg(t, m[0] + 1.0, m[0] + 1.5) * (1 - seg(t, m[1], m[1] + 0.5))))
    return "".join(s)


def esc_azul(t, dur, m):
    s = [cielo("ci1", "#070b26", "#1d2050"), estrellas(t, 1.0, 420),
         f"<circle cx='1620' cy='150' r='55' fill='#fff7d6' stroke='{INK}' stroke-width='6'/><circle cx='1600' cy='140' r='10' fill='#e8dfb8'/>"]
    # ladera del volcán (de arriba a la derecha hacia abajo a la izquierda) y lago del cráter
    s.append(f"<path d='M0 780 Q500 640 900 560 Q1300 470 1500 420 L1920 400 L1920 1080 L0 1080 Z' fill='#3a3346' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<ellipse cx='1700' cy='440' rx='210' ry='34' fill='#2f8f95' stroke='{INK}' stroke-width='7'/>"
             f"<ellipse cx='1700' cy='436' rx='150' ry='18' fill='#5fd3c8' opacity='0.35'/>")
    s.append(f"<path d='M0 900 Q600 760 1100 680 Q1500 620 1920 600 L1920 1080 L0 1080 Z' fill='#2c2737' opacity='0.85'/>")
    for rx_, ry_ in ((300, 860), (720, 760), (1240, 640), (1560, 600), (980, 820), (1700, 760)):
        s.append(f"<ellipse cx='{rx_}' cy='{ry_}' rx='38' ry='16' fill='#e8d23a' stroke='{INK}' stroke-width='5'/>")
    # río de azufre ardiendo
    rio = "M1330 520 Q1200 600 1120 640 Q980 700 900 760 Q760 860 560 900 Q380 940 180 1000"
    largo = seg(t, m[1] - 0.6, m[1] + 2.2)
    brillo = 0.75 + 0.25 * seg(t, m[4], m[4] + 1) + 0.1 * math.sin(t * 5)
    if largo > 0:
        L = 1500
        s.append(f"<path d='{rio}' fill='none' stroke='#3ad1ff' stroke-width='70' stroke-linecap='round' opacity='{0.22 * brillo:.2f}' stroke-dasharray='{L * largo:.0f} {L}'/>"
                 f"<path d='{rio}' fill='none' stroke='#2bb6ff' stroke-width='30' stroke-linecap='round' stroke-dasharray='{L * largo:.0f} {L}' opacity='{brillo:.2f}'/>"
                 f"<path d='{rio}' fill='none' stroke='#d8fbff' stroke-width='10' stroke-linecap='round' stroke-dasharray='{L * largo:.0f} {L}'/>")
        for i in range(12):
            k = (t * 0.25 + i / 12) % 1
            if k < largo:
                s.append(f"<g>{llama(1330 - k * 1150, 520 + k * 480 - 10 * math.sin(k * 6), 40 + 20 * math.sin(i), 16, t, i)}</g>")
    # bocas con llamas azules: crecen en la frase 3
    gran = seg(t, m[3], m[3] + 0.8)
    for i, (vx, vy) in enumerate(((1360, 515), (1150, 600), (1500, 470))):
        base_h = 70 + 30 * seg(t, m[0], m[0] + 2)
        h = base_h + 300 * gran * (1 - 0.15 * i)
        s.append(llama(vx, vy, h, 34 + 26 * gran, t, i * 2.1))
    # gases de azufre (frase 2)
    gas = seg(t, m[2] - 0.2, m[2] + 1.0)
    if gas > 0:
        s.append(f"<g opacity='{gas:.2f}'>" + humo(1360, 500, t, 7, "#f2ea9a", "#c9c28a", 380, 90, -120, 0.35, op=0.55)
                 + humo(1150, 590, t, 7, "#f2ea9a", "#c9c28a", 380, 90, -100, 0.35, 0.4, op=0.55) + "</g>")
    s.append(termometro(1780, 900, 0.82 * seg(t, m[2] + 0.3, m[2] + 2.5), seg(t, m[2], m[2] + 0.4) * (1 - seg(t, m[3] - 0.3, m[3] + 0.2)), "#3ad1ff"))
    s.append(destellos(1360, 360, seg(t, m[3] + 0.3, m[3] + 1.9), 12, 300, "#c8f6ff"))
    px, py = 420 + 40 * math.sin(t * 0.5), 400 + 16 * math.sin(t * 1.6)
    s.append(pomez(px, py, 0.72, t, ang=5 * math.sin(t * 1.3), mira=1.0, luz="#7fdcff", susto=seg(t, m[3], m[3] + 0.4) * (1 - seg(t, m[3] + 2.5, m[3] + 3))))
    return "".join(s)


def acacia(x, y, s):
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<path d='M-8 0 L-6 -150 Q-30 -190 -70 -205 M-6 -150 Q10 -190 60 -210' fill='none' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
            f"<path d='M-8 0 L-6 -150 Q-30 -190 -70 -205 M-6 -150 Q10 -190 60 -210' fill='none' stroke='#7a5230' stroke-width='9' stroke-linecap='round'/>"
            f"<path d='M-170 -210 Q-120 -270 0 -262 Q130 -275 175 -215 Q80 -195 0 -200 Q-90 -192 -170 -210 Z' fill='#5c9e3a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def esc_blanca(t, dur, m):
    s = [cielo("ci2", "#6cc4f5", "#e6f6ff"),
         f"<circle cx='1640' cy='170' r='110' fill='#fff3a8' opacity='0.5'/><circle cx='1640' cy='170' r='70' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>"]
    for i, (cx, cy, sc) in enumerate([(200, 200, 1.1), (900, 150, 0.9)]):
        s.append(nube((cx + t * 15 * (1 + i * 0.3)) % 2300 - 300, cy, sc))
    s.append(f"<path d='M0 820 Q400 790 800 812 T1600 800 T1920 812 L1920 1080 L0 1080 Z' fill='#e0b85a' stroke='{INK}' stroke-width='{LW}'/>")
    blanco = seg(t, m[4] + 0.6, m[4] + 3.0)
    gris = mix("#8a7a6a", "#8a7a6a", 0)
    nieve = (f"<path d='M{1100 - 160} 520 Q1100 470 {1100 + 160} 520 L{1100 + 85} 365 L{1100 - 85} 365 Z' fill='#f6f3ec' opacity='{blanco:.2f}'/>")
    s.append(volcan(1100, 830, 560, 470, 85, gris, "#6e6052", cima=nieve))
    for gx in (980, 1060, 1150, 1240):
        s.append(f"<path d='M{gx} 400 Q{gx + (gx - 1100) * 0.9:.0f} 600 {gx + (gx - 1100) * 1.8:.0f} 800' fill='none' stroke='#6e6052' stroke-width='8' stroke-linecap='round' opacity='0.7'/>")
    col_lava = mix("#1e1a1a", "#f4f1ea", blanco)
    borde = mix("#000000", "#b8b2a6", blanco)
    flujos = ["M1060 372 Q1000 470 960 560 T860 790", "M1130 372 Q1170 480 1220 560 T1330 790", "M1095 372 Q1100 520 1080 650 T1060 800"]
    crece = seg(t, m[1] - 0.8, m[1] + 2.0)
    for i, d in enumerate(flujos):
        L = 520
        s.append(f"<path d='{d}' fill='none' stroke='{borde}' stroke-width='36' stroke-linecap='round' stroke-dasharray='{L * max(0.25, crece):.0f} {L}'/>"
                 f"<path d='{d}' fill='none' stroke='{col_lava}' stroke-width='24' stroke-linecap='round' stroke-dasharray='{L * max(0.25, crece):.0f} {L}'/>")
        if blanco < 0.6:
            s.append(f"<path d='{d}' fill='none' stroke='#5a4a44' stroke-width='6' stroke-linecap='round' stroke-dasharray='14 34' "
                     f"stroke-dashoffset='{-t * 60 - i * 15:.0f}' opacity='{1 - blanco / 0.6:.2f}'/>")
    s.append(f"<ellipse cx='1100' cy='360' rx='85' ry='15' fill='{col_lava}' stroke='{INK}' stroke-width='6'/>")
    # burbujitas de lava negra como barro
    for i in range(4):
        k = (t * 0.8 + i / 4) % 1
        s.append(f"<circle cx='{1070 + i * 20}' cy='{358 - k * 20:.0f}' r='{6 + 8 * k:.0f}' fill='{col_lava}' stroke='{INK}' stroke-width='3' opacity='{1 - k:.2f}'/>")
    s.append(acacia(300, 900, 1.1))
    s.append(acacia(1720, 880, 0.75))
    for i in range(3):
        bx = (t * 70 + i * 300) % 2200 - 150; by = 300 + 30 * i + 10 * math.sin(t * 3 + i); w = 16 * math.sin(t * 8 + i)
        s.append(f"<path d='M{bx - 26:.0f} {by + w:.0f} Q{bx - 13:.0f} {by - 13:.0f} {bx:.0f} {by:.0f} Q{bx + 13:.0f} {by - 13:.0f} {bx + 26:.0f} {by + w:.0f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # dos termómetros: lava normal (llena) y la de este volcán (a la mitad)
    op = seg(t, m[2] - 0.2, m[2] + 0.4) * (1 - seg(t, m[3] + 1.5, m[3] + 2.1))
    s.append(termometro(1560, 760, 0.95 * seg(t, m[2], m[2] + 1.5), op, "#ff6a1a", 300))
    s.append(termometro(1720, 760, 0.45 * seg(t, m[2] + 0.8, m[2] + 2.3), op, "#2a2424", 300))
    s.append(destellos(1100, 450, seg(t, m[4] + 1.6, m[4] + 3.2), 12, 280, "#ffffff"))
    px, py = 470 + 30 * math.sin(t * 0.6), 470 + 16 * math.sin(t * 1.5)
    s.append(pomez(px, py, 0.72, t, ang=5 * math.sin(t * 1.4), mira=1.0, susto=seg(t, m[4] + 1.0, m[4] + 1.4)))
    return "".join(s)


def pajaro_mar(x, y, s, t, ala=True):
    w = 14 * math.sin(t * 9 + x) if ala else -6
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-40 {w:.0f} Q-20 -14 0 0 Q20 -14 40 {w:.0f}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
            f"<path d='M-40 {w:.0f} Q-20 -14 0 0 Q20 -14 40 {w:.0f}' fill='none' stroke='#f6f6f2' stroke-width='6' stroke-linecap='round'/>"
            f"<ellipse cx='0' cy='4' rx='14' ry='9' fill='#f6f6f2' stroke='{INK}' stroke-width='4'/><path d='M12 2 l10 3 l-10 3 Z' fill='#ffb400'/></g>")


def esc_isla(t, dur, m):
    s = [cielo("ci3", "#8fa9bd", "#e3ebf0")]
    for i, (cx, cy, sc) in enumerate([(150, 180, 1.2), (800, 120, 1.0), (1500, 220, 1.1)]):
        s.append(nube((cx + t * 12 * (1 + i * 0.3)) % 2300 - 300, cy, sc, "#eef2f5"))
    nace = seg(t, m[2] - 0.3, m[2] + 3.2)
    erupcion = seg(t, m[1] - 0.2, m[1] + 0.8) * (1 - seg(t, m[4] - 0.5, m[4] + 0.8))
    vida = seg(t, m[4], m[4] + 3)
    aves = seg(t, m[5] - 0.3, m[5] + 2.5)
    cx, nivel = 1180, 640
    # volcán submarino que crece hasta asomar
    alto = lerp(130, 440, nace)
    pico = nivel + 300 - alto
    if erupcion > 0:
        s.append(humo(cx, min(nivel, pico) - 10, t, 12, "#f2f2f2", "#9aa0a6", 600, 190, 160, 0.28, op=0.95 * erupcion))
        for i in range(5):   # chorros negros de ceniza
            k = (t * 0.7 + i / 5) % 1
            a = (i - 2) * 0.35
            x1 = cx + math.sin(a) * 300 * k; y1 = pico - 30 - 380 * k * (1.2 - 0.4 * abs(a))
            s.append(f"<circle cx='{x1:.0f}' cy='{y1:.0f}' r='{26 + 50 * k:.0f}' fill='#2e2a2c' stroke='{INK}' stroke-width='4' opacity='{0.85 * erupcion * (1 - k):.2f}'/>")
    cono = (f"<path d='M{cx - 520} {nivel + 330} L{cx - 90} {pico + 60} L{cx + 90} {pico + 60} L{cx + 540} {nivel + 330} Z' "
            f"fill='#3b3436' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(cono)
    if pico < nivel + 40:
        s.append(f"<path d='M{cx - 400} {nivel + 30} Q{cx - 260} {pico + 20} {cx - 70} {pico} L{cx + 70} {pico} Q{cx + 280} {pico + 20} {cx + 420} {nivel + 30} Z' "
                 f"fill='#433a3c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<ellipse cx='{cx}' cy='{pico}' rx='70' ry='13' fill='#2a2224' stroke='{INK}' stroke-width='6'/>")
    if vida > 0:
        for i, (gx, gy, r) in enumerate(((cx - 250, nivel - 22, 60), (cx + 250, nivel - 22, 60), (cx - 150, pico + 60, 45), (cx + 150, pico + 65, 45))):
            if gy > pico + 20:
                s.append(f"<ellipse cx='{gx}' cy='{gy}' rx='{r * vida:.0f}' ry='{r * 0.35 * vida:.0f}' fill='#6cbf4a' stroke='{INK}' stroke-width='5'/>")
        for i in range(int(6 * vida)):
            fx = cx - 260 + i * 104; fy = nivel - 25 - (i % 3) * 18
            s.append(f"<circle cx='{fx}' cy='{fy}' r='9' fill='#fff' stroke='{INK}' stroke-width='3'/><circle cx='{fx}' cy='{fy}' r='4' fill='#ffd23f'/>")
    # mar (semitransparente: se ve el volcán bajo el agua)
    s.append(mar(t, nivel, "#3c84b8", "#0d3a66", "mar3", 0.78))
    if erupcion > 0 and nace < 0.4:
        for i in range(6):
            k = (t * 1.2 + i / 6) % 1
            s.append(f"<circle cx='{cx + 60 * math.sin(i * 2 + t):.0f}' cy='{nivel + 260 - k * 260:.0f}' r='{8 + 10 * k:.0f}' fill='#d8f3ff' fill-opacity='0.3' stroke='#fff' stroke-width='3' opacity='{1 - k:.2f}'/>")
    s.append(destellos(cx, pico - 40, seg(t, m[2] + 1.2, m[2] + 2.8), 12, 300, "#fff6a8"))
    if aves > 0:
        for i in range(5):
            tx, ty = cx - 240 + i * 120, pico + 25 + abs(i - 2) * 32
            k = seg(t, m[5] - 0.3 + i * 0.35, m[5] + 1.5 + i * 0.35)
            bx = lerp(-200 - i * 120, tx, k); by = lerp(250 + i * 30, ty, k)
            s.append(pajaro_mar(bx, by, 1.0, t, ala=k < 0.98))
    px, py = 380 + 30 * math.sin(t * 0.6), 420 + 16 * math.sin(t * 1.5)
    s.append(pomez(px, py, 0.72, t, ang=5 * math.sin(t * 1.4), mira=1.0, susto=seg(t, m[2], m[2] + 0.4) * (1 - seg(t, m[2] + 2.5, m[2] + 3))))
    return "".join(s)


def sismografo(t, amp, cx=1080, cy=620):
    s = [f"<rect x='{cx - 470}' y='{cy + 150}' width='940' height='60' rx='14' fill='#8a5a3a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='{cx - 440}' y='{cy - 150}' width='880' height='300' rx='40' fill='#fbf7ee' stroke='{INK}' stroke-width='{LW}'/>"]
    for i in range(12):
        gx = cx - 420 + ((i * 80 - t * 160) % 840)
        s.append(f"<line x1='{gx:.0f}' y1='{cy - 140}' x2='{gx:.0f}' y2='{cy + 140}' stroke='#cfe3f2' stroke-width='4'/>")
    for j in range(-2, 3):
        s.append(f"<line x1='{cx - 430}' y1='{cy + j * 55}' x2='{cx + 430}' y2='{cy + j * 55}' stroke='#cfe3f2' stroke-width='4'/>")
    pts = []
    for i in range(80):
        x = cx + 120 - i * 7
        tt = t - i * 0.045
        a = amp(tt)
        y = cy + a * 125 * math.sin(tt * 37) * math.sin(tt * 13 + 1) + 3 * math.sin(tt * 50)
        pts.append(f"{x:.0f},{y:.0f}")
    s.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='#e8382f' stroke-width='6' stroke-linejoin='round'/>")
    y0 = cy + amp(t) * 125 * math.sin(t * 37) * math.sin(t * 13 + 1)
    s.append(f"<path d='M{cx + 380} {cy - 260} L{cx + 380} {cy - 200} L{cx + 128} {y0:.0f}' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M{cx + 380} {cy - 260} L{cx + 380} {cy - 200} L{cx + 128} {y0:.0f}' fill='none' stroke='#9aa3ad' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<circle cx='{cx + 120}' cy='{y0:.0f}' r='13' fill='#e8382f' stroke='{INK}' stroke-width='5'/>"
             f"<rect x='{cx + 340}' y='{cy - 300}' width='80' height='50' rx='10' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>")
    for k in (-1, 1):
        s.append(f"<ellipse cx='{cx + k * 440}' cy='{cy}' rx='40' ry='150' fill='#e9dcc0' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(s)


def cronometro(cx, cy, t, k, vel=720):
    if k <= 0:
        return ""
    ang = (t * vel) % 360
    s = 0.6 + 0.4 * ease(min(1, k * 2))
    return (f"<g transform='translate({cx},{cy}) scale({s:.2f})' opacity='{min(1, k * 3):.2f}'>"
            f"<rect x='-18' y='-138' width='36' height='30' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
            f"<circle r='112' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle r='92' fill='none' stroke='#ffd23f' stroke-width='10'/>"
            + "".join(f"<line x1='0' y1='-80' x2='0' y2='-66' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(0, 360, 30))
            + f"<line x1='0' y1='0' x2='0' y2='-72' stroke='#e8382f' stroke-width='9' stroke-linecap='round' transform='rotate({ang:.0f})'/>"
            f"<circle r='12' fill='{INK}'/></g>")


def esc_terremoto(t, dur, m):
    cambio = seg(t, m[2] - 0.5, m[2] + 0.1)

    def amp(tt):
        return 0.08 + 0.92 * seg(tt, m[0] + 1.2, m[0] + 3.5) * (1 - 0.6 * seg(tt, m[1] + 2.5, m[1] + 4))
    s = []
    if cambio < 1:
        dx, dy = sacudida(t, amp(t) * (1 - cambio))
        s.append(cielo("ci4", "#f6e7c8", "#e9cfa0"))
        s.append(f"<rect x='0' y='870' width='1920' height='210' fill='#b07a4a' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(6):
            s.append(f"<line x1='{i * 380 - 40}' y1='870' x2='{i * 380 - 140}' y2='1080' stroke='#8a5a3a' stroke-width='6'/>")
        s.append(f"<g transform='translate(1560,250) rotate({8 * amp(t) * math.sin(t * 9):.1f})'><line x1='0' y1='-80' x2='0' y2='0' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M-60 0 L60 0 L35 60 L-35 60 Z' fill='#ffd23f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<circle cy='70' r='16' fill='#fff7c2' stroke='{INK}' stroke-width='5'/></g>")
        s.append(f"<g transform='translate({dx:.1f},{dy:.1f})'>{sismografo(t, amp)}</g>")
        px, py = 330 + dx * 1.5, 440 + 16 * math.sin(t * 1.5) + dy
        s.append(pomez(px, py, 0.72, t, ang=8 * amp(t) * math.sin(t * 13), mira=1.0, susto=seg(t, m[0] + 2, m[0] + 2.4)))
        if cambio > 0:
            s.append(f"<rect width='{W}' height='{H}' fill='#0b0a2e' opacity='{cambio:.2f}'/>")
    if cambio > 0:
        g = [espacio(t, "esp4")]
        eje = 23 + 5 * seg(t, m[3] + 0.4, m[3] + 1.8)
        rapido = seg(t, m[4] + 0.2, m[4] + 1.2)
        vel = 0.05 + 0.25 * rapido
        cx, cy, r = 1000, 600, 290
        rad0 = math.radians(23)
        if t > m[3] + 0.4:
            g.append(f"<line x1='{cx - 400 * math.sin(rad0):.0f}' y1='{cy + 400 * math.cos(rad0):.0f}' x2='{cx + 400 * math.sin(rad0):.0f}' y2='{cy - 400 * math.cos(rad0):.0f}' "
                     f"stroke='#ffffff' stroke-width='6' stroke-dasharray='18 16' opacity='0.6'/>")
        rad = math.radians(eje)
        x1, y1 = cx - 400 * math.sin(rad), cy + 400 * math.cos(rad)
        x2, y2 = cx + 400 * math.sin(rad), cy - 400 * math.cos(rad)
        g.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#ffd23f' stroke-width='7' stroke-linecap='round'/>")
        g.append(tierra_globo(cx, cy, r, t, vel, "glo4", eje))
        g.append(f"<g transform='rotate({eje:.1f},{cx},{cy})'><circle cx='{cx}' cy='{cy - 400}' r='14' fill='#ffd23f' stroke='{INK}' stroke-width='5'/></g>")
        # flechas de giro
        fl = 0.5 + 0.5 * rapido
        for k in range(2):
            a0 = (t * (90 + 400 * rapido) + k * 180) % 360
            g.append(f"<g transform='rotate({a0:.0f},{cx},{cy})' opacity='{fl:.2f}'><path d='M{cx + r + 40} {cy - 60} A{r + 40} {r + 40} 0 0 1 {cx + r + 40 - 10} {cy + 70}' fill='none' stroke='#ffffff' stroke-width='10' stroke-linecap='round'/></g>")
        g.append(cronometro(1600, 620, t, seg(t, m[4], m[4] + 0.6), 720 + 900 * rapido))
        g.append(destellos(x2, y2, seg(t, m[3] + 1.2, m[3] + 2.6), 10, 160))
        g.append(destellos(1600, 620, seg(t, m[4] + 0.6, m[4] + 2.2), 12, 220))
        px, py = 330, 440 + 16 * math.sin(t * 1.5)
        g.append(pomez(px, py, 0.72, t, ang=6 * math.sin(t * 1.2) + 360 * seg(t, m[5] + 0.2, m[5] + 1.2) if len(m) > 5 else 6 * math.sin(t * 1.2), mira=1.0,
                       susto=seg(t, m[4] + 0.4, m[4] + 0.8)))
        s.append(f"<g opacity='{cambio:.2f}'>{''.join(g)}</g>")
    return "".join(s)


def barco(x, y, s, t, mareo=0.0):
    ang = 6 * math.sin(t * 1.8) + 14 * mareo * math.sin(t * 9)
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"
            f"<line x1='0' y1='-10' x2='0' y2='-190' stroke='{INK}' stroke-width='12'/><line x1='0' y1='-10' x2='0' y2='-190' stroke='#8a5a3a' stroke-width='6'/>"
            f"<path d='M8 -180 Q90 -120 8 -40 Z' fill='#f6f0e0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-8 -170 Q-70 -110 -8 -50 Z' fill='#f6f0e0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-130 -10 L130 -10 L95 45 L-100 45 Z' fill='#8a4a2a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<line x1='-110' y1='12' x2='112' y2='12' stroke='#5a2f1a' stroke-width='6'/></g>")


def ondas(cx, cy, t, k, n=4, rmax=1400, col="#ffffff", ancho=10, periodo=1.6, aspect=1.0):
    if k <= 0:
        return ""
    s = []
    for i in range(n):
        f = ((t / periodo) + i / n) % 1
        s.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{30 + f * rmax:.0f}' ry='{(30 + f * rmax) * aspect:.0f}' fill='none' stroke='{col}' stroke-width='{ancho}' opacity='{k * (1 - f):.2f}'/>")
    return "".join(s)


def esc_krakatoa(t, dur, m):
    f1 = seg(t, m[2] - 0.5, m[2] + 0.1)
    f2 = seg(t, m[4] - 0.5, m[4] + 0.1)
    boom = m[1] + 0.6
    s = []
    if f1 < 1:
        exp = seg(t, boom, boom + 1.2)
        dx, dy = sacudida(t, exp * (1 - seg(t, boom + 1.5, boom + 3.5)))
        g = [cielo("ci5", mix("#3a2a5a", "#5a2a2a", exp), mix("#ff9a6b", "#c0603a", exp))]
        if exp > 0:
            g.append(humo(1150, 560, t, 12, "#7a6a6a", "#3a3030", 700, 260, 120, 0.25, op=exp))
            for i in range(8):
                k = (t * 0.6 + i / 8) % 1
                a = (i - 3.5) * 0.3
                g.append(f"<circle cx='{1150 + math.sin(a) * 500 * k:.0f}' cy='{560 - 480 * k * math.cos(a):.0f}' r='{40 + 90 * k:.0f}' fill='#4a3c3c' stroke='{INK}' stroke-width='5' opacity='{exp * (1 - k):.2f}'/>")
            g.append(fuente_lava(1150, 600, t, exp * 1.3, 420))
        else:
            g.append(humo(1150, 600, t, 6, "#d8d0d0", "#8a8080", 300, 70, 80, 0.3, op=0.8))
        g.append(volcan(1150, 760, 420, 170, 70, "#5b4a40", "#3f3028"))
        g.append(f"<path d='M650 770 Q900 740 1150 745 T1700 770 L1700 790 L650 790 Z' fill='#6cbf4a' stroke='{INK}' stroke-width='6'/>")
        g.append(mar(t, 760, "#3c84b8", "#0d3a66", "mar5"))
        g.append(ondas(1150, 600, t, exp * (1 - seg(t, boom + 3, m[2])), 3, 1300, "#ffffff", 14, 1.2))
        px = 360 - 120 * seg(t, boom, boom + 0.6) + 90 * seg(t, boom + 2, boom + 4)
        g.append(pomez(px, 430 + 16 * math.sin(t * 1.5), 0.72, t, ang=-20 * seg(t, boom, boom + 0.5) * (1 - seg(t, boom + 2, boom + 3)) + 5 * math.sin(t),
                       mira=1.0, susto=seg(t, boom, boom + 0.3)))
        flash = clamp(1 - (t - boom) / 0.8) if t >= boom else 0
        if flash > 0:
            g.append(f"<rect width='{W}' height='{H}' fill='#fffbe8' opacity='{0.9 * flash:.2f}'/>")
        s.append(f"<g transform='translate({dx:.1f},{dy:.1f})' opacity='{1 - f1:.2f}'>{''.join(g)}</g>")
    if f1 > 0 and f2 < 1:
        g = [cielo("oc5", "#2f86c8", "#14508a")]
        for i in range(10):
            g.append(f"<path d='M{(i * 230 + t * 30) % 2000 - 40:.0f} {250 + (i * 97) % 700} q30 -12 60 0' fill='none' stroke='#bfe9ff' stroke-width='6' stroke-linecap='round' opacity='0.5'/>")
        kx, ky, rx_, ry_ = 260, 620, 1650, 640
        viaje = seg(t, m[2] + 0.3, m[2] + 3.8)
        g.append(f"<ellipse cx='{kx}' cy='{ky}' rx='90' ry='50' fill='#5b4a40' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{kx}' cy='{ky - 10}' r='26' fill='#ff7a1a' stroke='{INK}' stroke-width='5'/>")
        g.append(humo(kx, ky - 20, t, 6, "#7a6a6a", "#3a3030", 260, 60, 60, 0.3, op=0.8))
        # ondas de sonido que cruzan el océano
        for i in range(4):
            f = ((t - m[2]) * 0.28 + i / 4) % 1 if t > m[2] else 0
            r = 40 + f * 1450
            g.append(f"<circle cx='{kx}' cy='{ky}' r='{r:.0f}' fill='none' stroke='#ffffff' stroke-width='9' stroke-dasharray='30 22' opacity='{0.8 * (1 - f) * min(1, viaje * 3):.2f}'/>")
        g.append(f"<path d='M{kx + 90} {ky} L{lerp(kx + 90, rx_ - 120, viaje):.0f} {ky + 10}' stroke='#ffd23f' stroke-width='8' stroke-dasharray='20 18' opacity='{min(1, viaje * 3):.2f}'/>")
        g.append(f"<ellipse cx='{rx_}' cy='{ry_}' rx='110' ry='55' fill='#e8d28a' stroke='{INK}' stroke-width='7'/>"
                 f"<ellipse cx='{rx_ - 10}' cy='{ry_ - 8}' rx='80' ry='35' fill='#6cbf4a'/>"
                 f"<path d='M{rx_ + 20} {ry_ - 10} Q{rx_ + 26} {ry_ - 70} {rx_ + 14} {ry_ - 120}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                 f"<path d='M{rx_ + 20} {ry_ - 10} Q{rx_ + 26} {ry_ - 70} {rx_ + 14} {ry_ - 120}' fill='none' stroke='#9a6a3a' stroke-width='6' stroke-linecap='round'/>"
                 + "".join(f"<path d='M{rx_ + 14} {ry_ - 120} q{a * 40} -20 {a * 80} 10' fill='none' stroke='#3a9a3a' stroke-width='14' stroke-linecap='round'/>" for a in (-1, 1, -0.6, 0.6)))
        llega = seg(t, m[2] + 3.6, m[2] + 4.2)
        if llega > 0:
            for i in range(6):
                a = i / 6 * 2 * math.pi
                g.append(f"<line x1='{rx_ + 150 * math.cos(a):.0f}' y1='{ry_ - 40 + 120 * math.sin(a):.0f}' x2='{rx_ + 210 * math.cos(a):.0f}' y2='{ry_ - 40 + 170 * math.sin(a):.0f}' "
                         f"stroke='#ffd23f' stroke-width='9' stroke-linecap='round' opacity='{llega * (0.6 + 0.4 * math.sin(t * 12)):.2f}'/>")
        mareo = seg(t, m[3] + 0.5, m[3] + 1.2)
        g.append(barco(560, 700, 0.6, t, mareo))
        if mareo > 0:
            for i in range(3):
                a = t * 4 + i * 2.1
                g.append(f"<circle cx='{560 + 50 * math.cos(a):.0f}' cy='{560 + 16 * math.sin(a):.0f}' r='9' fill='#ffd23f' stroke='{INK}' stroke-width='3' opacity='{mareo:.2f}'/>")
        g.append(pomez(1560 + 20 * math.sin(t), 420 + 14 * math.sin(t * 1.5), 0.6, t, mira=-1.0, susto=llega))
        s.append(f"<g opacity='{f1 * (1 - f2) if f2 > 0 else f1:.2f}'>{''.join(g)}</g>")
    if f2 > 0:
        g = [espacio(t, "esp5")]
        cx, cy, r = 960, 600, 300
        g.append(tierra_globo(cx, cy, r, t, 0.03, "glo5"))
        sx, sy = cx + 120, cy + 40
        g.append(f"<defs><clipPath id='clk5'><circle cx='{cx}' cy='{cy}' r='{r}'/></clipPath></defs>")
        pulsos = []
        for i in range(4):
            f = ((t - m[4]) * 0.45 + i / 4) % 1 if t > m[4] else 0
            rr = 20 + f * 2 * r
            pulsos.append(f"<circle cx='{sx}' cy='{sy}' r='{rr:.0f}' fill='none' stroke='#ffe14d' stroke-width='12' opacity='{0.9 * (1 - f * 0.6):.2f}'/>")
        g.append(f"<g clip-path='url(#clk5)'>{''.join(pulsos)}</g>")
        g.append(f"<circle cx='{sx}' cy='{sy}' r='14' fill='#ff5a1a' stroke='{INK}' stroke-width='5'/>")
        g.append(ondas(cx, cy, t, seg(t, m[4], m[4] + 0.6), 4, 420, "#ffe14d", 8, 2.2))
        g.append(destellos(cx, cy, seg(t, m[4] + 0.4, m[4] + 2.0), 14, 420))
        g.append(pomez(330, 440 + 16 * math.sin(t * 1.5), 0.72, t, ang=6 * math.sin(t * 1.2), mira=1.0, susto=1.0 - seg(t, m[4] + 4, m[4] + 5)))
        s.append(f"<g opacity='{f2:.2f}'>{''.join(g)}</g>")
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
    s = [cielo("ci6", "#ff8a6b", "#ffe0a8"),
         f"<circle cx='1480' cy='{lerp(820, 700, seg(t, 0, 4)):.0f}' r='110' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>"]
    s.append(f"<path d='M0 820 L260 700 L420 760 L640 680 L820 790 L1500 740 L1700 660 L1920 740 L1920 1080 L0 1080 Z' fill='#b0607a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(humo(780, 640, t, 6, "#c8b8c0", "#8a7a88", 360, 80, 120, 0.2, op=0.7))
    s.append(volcan(780, 1000, 420, 360, 60, "#7a4a46", "#5a3432"))
    s.append(f"<path d='M0 960 Q300 930 560 960 T1100 950 T1920 965 L1920 1080 L0 1080 Z' fill='#5a3a3a' stroke='{INK}' stroke-width='{LW}'/>")
    llega = seg(t, 0, 2.4)
    lx = lerp(-250, 470, llega) + lerp(0, -40, seg(t, m[1] - 0.5, m[1] + 1.0)); ly = 480 + 20 * math.sin(t * 2)
    s.append(pomez(lx, ly, 0.85, t, ang=5 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=1.0))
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
    {"titulo": "¿Un volcán que escupe fuego azul?", "escena": esc_intro, "susc": 2,
     "frases": ["¿Sabías que hay un volcán que escupe fuego azul?",
                "Hoy volamos con Pómez, una piedrecita volcánica, por los volcanes y terremotos más alucinantes… y la última parada te dejará con la boca abierta.",
                "¡Suscríbete y despegamos!"]},
    {"titulo": "1. El volcán del fuego azul", "escena": esc_azul, "tarjeta": "CAPÍTULO 1 · FUEGO AZUL",
     "frases": ["Primera parada: Indonesia, de noche, en el volcán Kawah Ijen.",
                "Y mira: por la ladera baja un río de fuego… ¡azul!",
                "Pero no es lava. Por las grietas salen gases de azufre a hasta seiscientos grados.",
                "Al tocar el aire se encienden, ¡con llamas azules de hasta cinco metros!",
                "Parte del gas se vuelve azufre líquido, que sigue ardiendo mientras baja por la montaña."],
     "grandes": {1: "¡FUEGO AZUL!", 2: "600 °C", 3: "5 METROS"}},
    {"titulo": "2. La lava negra que se vuelve blanca", "escena": esc_blanca, "tarjeta": "CAPÍTULO 2 · LAVA NEGRA",
     "frases": ["Volamos a Tanzania, en África, al volcán Ol Doinyo Lengai.",
                "Su lava es negra, y corre tan líquida que parece barro.",
                "Es la lava más fría del mundo: unos quinientos grados, cuando la de otros volcanes pasa de mil cien.",
                "Está tan «fría» que, de día, ni siquiera brilla.",
                "Y lo más raro: al absorber el agua del aire, se vuelve blanca. ¡La cima parece nevada!"],
     "grandes": {2: "500 °C", 4: "¡BLANCA!"}},
    {"titulo": "3. Una isla recién nacida", "escena": esc_isla, "tarjeta": "CAPÍTULO 3 · UNA ISLA NUEVA",
     "frases": ["Ahora, rumbo al norte, a Islandia. Es el catorce de noviembre de mil novecientos sesenta y tres.",
                "De repente, el mar empieza a echar humo.",
                "Un volcán que nació a ciento treinta metros bajo el agua asoma… ¡y nace una isla nueva: Surtsey!",
                "Siguió creciendo durante tres años y medio.",
                "Desde entonces solo pueden pisarla los científicos, que observan cómo llega la vida.",
                "En dos mil ocho ya tenía sesenta y nueve tipos de plantas, y hoy anidan allí más de quince especies de aves.",
                "Pero la Tierra no solo fabrica islas… ¡también puede cambiar la duración del día!"],
     "grandes": {2: "¡ISLA NUEVA!", 5: "69 PLANTAS"}},
    {"titulo": "4. El terremoto que acortó el día", "escena": esc_terremoto, "tarjeta": "CAPÍTULO 4 · EL GRAN TEMBLOR",
     "frases": ["Japón, once de marzo de dos mil once: la tierra tiembla con una fuerza enorme.",
                "Fue un terremoto de magnitud nueve, de los más fuertes jamás medidos.",
                "Fue tan potente que movió un poquito la forma de todo el planeta.",
                "Según los cálculos de la NASA, desplazó el eje de la Tierra unos diecisiete centímetros…",
                "y la hizo girar un pelín más deprisa: cada día se acortó casi dos millonésimas de segundo.",
                "¡Un terremoto cambió la duración del día!"],
     "grandes": {1: "MAGNITUD 9", 3: "17 cm", 4: "-1,8 µs"}},
    {"titulo": "5. El sonido más fuerte de la historia", "escena": esc_krakatoa, "tarjeta": "CAPÍTULO 5 · KRAKATOA",
     "frases": ["Última parada: Indonesia, veintisiete de agosto de mil ochocientos ochenta y tres. El volcán Krakatoa.",
                "De pronto, explota… con el sonido más fuerte de toda la historia.",
                "Se oyó en la isla Rodrigues, en medio del océano Índico, ¡a casi cinco mil kilómetros!",
                "En un barco a unos sesenta kilómetros, a más de la mitad de los marineros se les rompieron los tímpanos.",
                "Y la onda de presión dio la vuelta al planeta varias veces: ¡los barómetros de todo el mundo la notaron durante cinco días!"],
     "grandes": {2: "4.800 km", 4: "¡5 DÍAS!"}, "extra": 0.8},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y aquí termina nuestro viaje por los volcanes y terremotos. ¡Pómez ya vuelve a casa!",
                "Si te ha gustado, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
