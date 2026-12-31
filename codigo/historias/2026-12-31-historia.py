"""Episodio: "Viaje por los secretos del tiempo" con Tic, un despertador volador (personaje original).

Datos (verificados el 31-12-2026):
- La Tierra da una vuelta al Sol cada año a unos 30 km/s (unos 107.000 km/h, 67.000 mph) y en un año recorre
  unos 940 millones de km (584 millones de millas) (Space.com «How fast is Earth moving?», que cita a Cornell).
- Reforma gregoriana: por la bula Inter gravissimas, el papa Gregorio XIII decretó que el día siguiente al
  jueves 4 de octubre de 1582 fuera el viernes 15 de octubre de 1582: del 5 al 14 de octubre nunca existieron
  (el calendario juliano se había desajustado unos 10 días respecto a las estaciones). España, Portugal,
  Francia y Polonia lo adoptaron ese mismo año. Santa Teresa de Jesús murió en Alba de Tormes en la noche del
  4 de octubre de 1582, y el día siguiente ya fue 15 de octubre (Aleteia 14-10-2018 «The time the Pope made 10
  days disappear»; EBSCO Research Starters «Death of St. Teresa of Ávila»).
- Año Nuevo: la isla de Kiritimati (Kiribati) es la primera tierra habitada que estrena el año y Niue y Samoa
  Americana las últimas; en UTC el día tarda unas 25 horas en pasar por todos los lugares habitados (National
  Geographic, 27-12-2022, Paul Eggert). Samoa (y Tokelau) se pasaron al otro lado de la línea internacional de
  cambio de fecha para acercarse a Australia y Nueva Zelanda, y para ello del jueves 29 de diciembre de 2011
  pasaron directamente al sábado 31: allí el viernes 30 de diciembre de 2011 no existió (EarthSky 30-12-2011).
- Hace 1.400 millones de años la Luna estaba más cerca y un día en la Tierra duraba algo más de 18 horas; la
  Luna se aleja hoy unos 3,82 cm al año (Meyers y Malinverno, PNAS 2018; Universidad de Wisconsin-Madison,
  04-06-2018 «Thank the moon for Earth's lengthening day»).
- El NIST comparó en 2010 dos relojes atómicos de aluminio, uno unos 33 cm más alto que el otro, y el de arriba
  marchaba más rápido (relatividad general): «approximately 90 billionths of a second over a 79-year lifetime»
  (NIST, 23-09-2010; Chou et al., Science 2010). Los relojes de los satélites GPS se adelantan unos 38
  microsegundos al día respecto a los del suelo (45 µs por la menor gravedad menos 7 µs por su velocidad) y
  por eso se ajusta su frecuencia antes del lanzamiento (Penn State, GEOG 862 «The Satellite Clock»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-31-historia"
TITULO = "Viaje por los secretos del tiempo"
VOZ = "ef_dora"
VELOCIDAD = 0.96
MUSICA = 69

W, H = 1920, 1080
rng = np.random.default_rng(1231)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4.0), rng.uniform(0, 6.3)) for _ in range(110)]
ESTR_NOCHE = [(rng.uniform(0, W), rng.uniform(0, 620), rng.uniform(1.5, 3.5), rng.uniform(0, 6.3)) for _ in range(60)]
RAPIDAS = [(rng.uniform(0, 1), rng.uniform(220, 960), rng.uniform(0.6, 1.4)) for _ in range(30)]
VENTANAS = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0, 6.3)) for _ in range(140)]
CONFETI = [(rng.uniform(0, 6.283), rng.uniform(0.5, 1.0), rng.choice(["#ff4f8b", "#ffd23f", "#2ec4b6", "#7ad3ff", "#b388ff"])) for _ in range(30)]
COLS_FUEGO = ["#ffd23f", "#ff4f8b", "#5ad1ff", "#7be07b", "#ff8a3d", "#c77dff", "#ffffff"]


# ================= piezas comunes =================
def grad(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def espacio(t, top="#0b0a2e", bot="#2a1559", vel=0.0, idg="esp", nc1="#ff9a3d", nc2="#ff5ad8"):
    s = [f"<defs><linearGradient id='{idg}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='1' stop-color='{bot}'/></linearGradient>"
         f"<radialGradient id='{idg}n1'><stop offset='0' stop-color='{nc1}' stop-opacity='0.2'/>"
         f"<stop offset='1' stop-color='{nc1}' stop-opacity='0'/></radialGradient>"
         f"<radialGradient id='{idg}n2'><stop offset='0' stop-color='{nc2}' stop-opacity='0.16'/>"
         f"<stop offset='1' stop-color='{nc2}' stop-opacity='0'/></radialGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#{idg})'/>",
         f"<ellipse cx='{480 + 40 * math.cos(t * 0.25):.0f}' cy='300' rx='600' ry='260' fill='url(#{idg}n2)'/>",
         f"<ellipse cx='{1300 + 40 * math.sin(t * 0.2):.0f}' cy='820' rx='640' ry='300' fill='url(#{idg}n1)'/>"]
    for x, y, r, f in ESTRELLAS:
        a = 0.45 + 0.45 * math.sin(t * 2.2 + f * 3)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    if vel > 0.01:
        for u, y, v in RAPIDAS:
            x = W + 200 - ((u * W + t * 1400 * v * vel) % (W + 400))
            s.append(f"<line x1='{x:.0f}' y1='{y:.0f}' x2='{x + 140 * vel * v:.0f}' y2='{y:.0f}' stroke='#ffe8c8' stroke-width='4' "
                     f"stroke-linecap='round' opacity='{0.7 * min(1, vel):.2f}'/>")
    return "".join(s)


def estrellas_noche(t, op=1.0):
    return "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{op * (0.4 + 0.4 * math.sin(t * 2 + f * 3)):.2f}'/>"
                   for x, y, r, f in ESTR_NOCHE)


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


def flash(k, col="#fff6d0"):
    return f"<rect width='{W}' height='{H}' fill='{col}' opacity='{clamp(k):.2f}'/>" if k > 0.01 else ""


def sol(id_, cx, cy, r, t, brillo=1.0):
    return (f"<defs><radialGradient id='{id_}g' cx='0.45' cy='0.42' r='0.62'><stop offset='0' stop-color='#fffbe0'/>"
            f"<stop offset='0.45' stop-color='#ffe066'/><stop offset='0.85' stop-color='#ffad1f'/><stop offset='1' stop-color='#ff7b1a'/></radialGradient>"
            f"<radialGradient id='{id_}h'><stop offset='0.55' stop-color='#ffcf5a' stop-opacity='{0.55 * brillo:.2f}'/>"
            f"<stop offset='1' stop-color='#ff9a3d' stop-opacity='0'/></radialGradient></defs>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r * (1.8 + 0.05 * math.sin(t * 2)):.1f}' fill='url(#{id_}h)'/>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='url(#{id_}g)' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<circle cx='{cx + r * 0.55 * math.cos(i * 1.3 + t * 0.2):.0f}' cy='{cy + r * 0.5 * math.sin(i * 1.9 + t * 0.15):.0f}' "
                      f"r='{r * 0.08:.0f}' fill='#ffb52e' opacity='0.45'/>" for i in range(6)))


def tierra(id_, cx, cy, r, t, giro=0.06, sombra=0.35, tierra_col="#4caf50", borde_col="#2e7d32", mar="#2f8fe0", nubes=True):
    d = []
    for i, (u, v, w, h) in enumerate([(0.0, -0.35, 0.55, 0.38), (0.9, 0.25, 0.4, 0.55), (1.8, -0.1, 0.7, 0.32),
                                      (2.6, 0.45, 0.35, 0.25), (3.5, -0.5, 0.45, 0.3), (4.4, 0.1, 0.6, 0.45), (5.3, -0.25, 0.3, 0.5)]):
        x = cx + r * (((u + t * giro) % 6.283) / 3.1416 - 1) * 1.25
        d.append(f"<ellipse cx='{x:.0f}' cy='{cy + v * r:.0f}' rx='{w * r * 0.55:.0f}' ry='{h * r * 0.5:.0f}' fill='{tierra_col}' "
                 f"stroke='{borde_col}' stroke-width='{max(3, r * 0.025):.0f}' transform='rotate({(i * 37) % 60 - 30},{x:.0f},{cy + v * r:.0f})'/>")
    if nubes:
        for i in range(5):
            x = cx + r * ((((i * 1.3 + t * giro * 1.6) % 6.283) / 3.1416) - 1) * 1.25
            d.append(f"<path d='M{x - r * 0.3:.0f} {cy + (i - 2) * r * 0.33:.0f} q{r * 0.15:.0f} {-r * 0.08:.0f} {r * 0.3:.0f} 0 t{r * 0.3:.0f} 0' fill='none' stroke='#fff' "
                     f"stroke-width='{max(3, r * 0.06):.0f}' stroke-linecap='round' opacity='0.85'/>")
    return (f"<defs><clipPath id='{id_}'><circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}'/></clipPath></defs>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r * 1.18:.1f}' fill='#6fd0ff' opacity='0.22'/>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='{mar}'/>"
            f"<g clip-path='url(#{id_})'>{''.join(d)}"
            f"<circle cx='{cx - r * 0.4:.1f}' cy='{cy:.1f}' r='{r * 1.05:.1f}' fill='#0b0a2e' opacity='{sombra:.2f}' transform='translate({-r * 0.35:.1f},0)'/></g>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='none' stroke='{INK}' stroke-width='{max(4, min(LW, r * 0.08)):.0f}'/>")


def luna(id_, cx, cy, r, t):
    cr = [(-0.35, -0.3, 0.2), (0.3, -0.1, 0.14), (-0.05, 0.4, 0.17), (0.45, 0.42, 0.1), (-0.5, 0.25, 0.1), (0.1, -0.55, 0.09)]
    return (f"<defs><clipPath id='{id_}'><circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}'/></clipPath></defs>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r * 1.15:.1f}' fill='#e8ecf5' opacity='0.15'/>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='#d9dde6'/>"
            f"<g clip-path='url(#{id_})'>"
            + "".join(f"<circle cx='{cx + u * r:.0f}' cy='{cy + v * r:.0f}' r='{w * r:.0f}' fill='#b8bdca' stroke='#a3a9b8' stroke-width='{max(2, r * 0.03):.0f}'/>" for u, v, w in cr)
            + f"<circle cx='{cx + r * 0.45:.1f}' cy='{cy:.1f}' r='{r * 1.05:.1f}' fill='#0b0a2e' opacity='0.3' transform='translate({r * 0.35:.1f},0)'/></g>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='none' stroke='{INK}' stroke-width='{max(4, min(LW, r * 0.08)):.0f}'/>")


def fuego(cx, cy, t, t0, col, r=150, subida=0.8, dura=1.9, base=1000):
    """Fuego artificial: cohete que sube (subida s) y estalla en t0 en un anillo de chispas que caen y se apagan."""
    d = t - t0
    s = []
    if -subida < d < 0:
        k = 1 + d / subida
        y = lerp(base, cy, ease(k))
        s.append(f"<line x1='{cx:.0f}' y1='{y + 60:.0f}' x2='{cx:.0f}' y2='{y:.0f}' stroke='{col}' stroke-width='5' stroke-linecap='round' opacity='0.7'/>"
                 f"<circle cx='{cx:.0f}' cy='{y:.0f}' r='7' fill='#fff'/>")
    elif 0 <= d < dura:
        k = d / dura
        rr = r * (1 - (1 - k) ** 3)
        op = 1 - k ** 2
        s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{rr * 0.9:.0f}' fill='{col}' opacity='{0.12 * op:.2f}'/>")
        for i in range(16):
            a = i / 16 * 2 * math.pi
            x2, y2 = cx + rr * math.cos(a), cy + rr * math.sin(a) + 50 * k * k
            x1, y1 = cx + rr * 0.6 * math.cos(a), cy + rr * 0.6 * math.sin(a) + 40 * k * k
            s.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='{col}' stroke-width='6' stroke-linecap='round' opacity='{op:.2f}'/>"
                     f"<circle cx='{x2:.0f}' cy='{y2:.0f}' r='6' fill='#fff' opacity='{op:.2f}'/>")
        if k < 0.25:
            s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{30 * (1 - k * 4):.0f}' fill='#fff' opacity='{0.9 * (1 - k * 4):.2f}'/>")
    return "".join(s)


def fuegos_ciclo(t, lista, base=1000):
    """lista de (x, y, periodo, fase, n.º color, radio): estallidos que se repiten."""
    s = []
    for x, y, per, fase, c, r in lista:
        loc = (t + fase) % per
        n = int((t + fase) // per)
        t0 = t - loc + 0.8
        s.append(fuego(x + 60 * math.sin(n * 2.1), y + 30 * math.cos(n * 1.7), t, t0, COLS_FUEGO[(c + n) % len(COLS_FUEGO)], r, base=base))
    return "".join(s)


def ciudad(t, y0=820, col="#1d1b3f", col2="#2a2858"):
    """Silueta de ciudad de noche con ventanas encendidas."""
    s = [f"<path d='M0 {y0 + 40} " + " ".join(f"L{x} {y0 + 40 - h} L{x + w} {y0 + 40 - h}" for x, w, h in
                                              [(0, 90, 120), (100, 70, 200), (180, 110, 150), (300, 80, 260), (390, 120, 180),
                                               (520, 90, 230), (620, 130, 140), (760, 70, 300), (840, 110, 190), (960, 90, 250),
                                               (1060, 120, 160), (1190, 80, 280), (1280, 110, 200), (1400, 90, 240), (1500, 130, 150),
                                               (1640, 80, 270), (1730, 100, 180), (1840, 80, 220)])
         + f" L1920 {y0 + 40} L1920 1080 L0 1080 Z' fill='{col2}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"]
    for u, v, f in VENTANAS:
        x = u * 1900 + 10
        y = y0 + 20 - v * 200
        if math.sin(f * 7) > -0.2:
            s.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='12' height='16' fill='#ffd86b' opacity='{0.55 + 0.35 * math.sin(t * 0.7 + f):.2f}'/>")
    s.append(f"<rect x='0' y='{y0 + 40}' width='1920' height='{1080 - y0 - 40}' fill='{col}'/>")
    return "".join(s)


def tic(x, y, s, t, ang=0.0, guino=False, mira=0.0, sorpresa=0.0, agujas=1.0, suena=0.0, gorro=False, saluda=0.0, op=1.0):
    """Tic: despertador redondo volador (cuerpo rojo coral, esfera con cara, dos campanas, hélice y patitas)."""
    parp = 0.12 if ((t % 3.9) < 0.13 or guino) else 1.0
    hel = abs(math.sin(t * 20))
    tiembla = suena * 6 * math.sin(t * 70)
    g = [f"<g transform='translate({x + tiembla:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    # patitas
    for px in (-48, 48):
        g.append(f"<line x1='{px}' y1='88' x2='{px * 1.15:.0f}' y2='132' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                 f"<ellipse cx='{px * 1.15 + (8 if px > 0 else -8):.0f}' cy='136' rx='24' ry='12' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    # hélice
    g.append(f"<line x1='0' y1='-112' x2='0' y2='-150' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
             f"<ellipse cx='0' cy='-154' rx='{12 + 70 * hel:.0f}' ry='12' fill='#7ad3ff' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='0' cy='-154' r='9' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    # campanas y martillo
    mart = 18 * math.sin(t * 40) * suena
    for sx in (-1, 1):
        g.append(f"<g transform='translate({sx * 62},-92) rotate({sx * 32})'>"
                 f"<path d='M-42 12 Q-42 -36 0 -38 Q42 -36 42 12 Z' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M-26 -14 Q-20 -28 -4 -30' fill='none' stroke='#fff6c8' stroke-width='7' stroke-linecap='round'/></g>")
    g.append(f"<g transform='translate(0,-104) rotate({mart:.1f})'><line x1='0' y1='0' x2='0' y2='-30' stroke='{INK}' stroke-width='7'/>"
             f"<circle cx='0' cy='-34' r='9' fill='#ff8a3d' stroke='{INK}' stroke-width='5'/></g>")
    # brazos
    if saluda > 0:
        aw = -40 - 50 * saluda + 20 * saluda * math.sin(t * 8)
        g.append(f"<g transform='translate(104,0) rotate({aw:.0f})'><line x1='0' y1='0' x2='60' y2='0' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                 f"<circle cx='66' cy='0' r='15' fill='#fff' stroke='{INK}' stroke-width='6'/></g>")
    g.append(f"<g transform='translate(-104,10) rotate(200)'><line x1='0' y1='0' x2='48' y2='0' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
             f"<circle cx='54' cy='0' r='14' fill='#fff' stroke='{INK}' stroke-width='6'/></g>")
    # cuerpo y esfera
    g.append(f"<circle r='112' fill='#ff5a5f' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M-80 -66 Q-40 -102 20 -104' fill='none' stroke='#ff9a9d' stroke-width='12' stroke-linecap='round'/>"
             f"<circle r='86' fill='#fffaf0' stroke='{INK}' stroke-width='7'/>")
    for i in range(12):
        a = i * 30
        L = 12 if i % 3 == 0 else 7
        g.append(f"<line x1='0' y1='-80' x2='0' y2='{-80 + L}' stroke='{INK}' stroke-width='{6 if i % 3 == 0 else 4}' transform='rotate({a})'/>")
    # cara
    ex = 8 * mira
    ojo = 1 + 0.35 * sorpresa
    for sx in (-1, 1):
        g.append(f"<g transform='translate({sx * 30},-26) scale(1,{parp:.2f})'>"
                 f"<ellipse rx='{16 * ojo:.0f}' ry='{19 * ojo:.0f}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{ex:.0f}' cy='2' r='{9 * (1 - 0.2 * sorpresa):.0f}' fill='{INK}'/><circle cx='{ex - 3:.0f}' cy='-3' r='3.5' fill='#fff'/></g>")
    g.append("<ellipse cx='-54' cy='18' rx='13' ry='8' fill='#ff9aa8' opacity='0.8'/><ellipse cx='54' cy='18' rx='13' ry='8' fill='#ff9aa8' opacity='0.8'/>")
    if sorpresa > 0.5:
        g.append(f"<ellipse cx='0' cy='54' rx='13' ry='16' fill='#7a2a2a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-20 48 Q0 66 20 48' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # agujas
    am = (t * 60 * agujas) % 360
    ah = (t * 5 * agujas) % 360
    g.append(f"<line x1='0' y1='10' x2='0' y2='-14' stroke='{INK}' stroke-width='7' stroke-linecap='round' transform='rotate({ah:.0f},0,10)'/>"
             f"<line x1='0' y1='10' x2='0' y2='-26' stroke='#e8382f' stroke-width='5' stroke-linecap='round' transform='rotate({am:.0f},0,10)'/>"
             f"<circle cx='0' cy='10' r='6' fill='{INK}'/>")
    if gorro:
        g.append(f"<g transform='translate(-60,-118) rotate(-24)'><path d='M-30 0 L0 -80 L30 0 Z' fill='#b388ff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M-16 -40 L16 -40' stroke='#ffd23f' stroke-width='8'/><circle cx='0' cy='-84' r='11' fill='#ffd23f' stroke='{INK}' stroke-width='5'/></g>")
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


# ================= capítulo 0: gancho =================
FUEGOS_INTRO = [(1300, 330, 3.1, 1.15, 0, 190), (520, 300, 3.7, 2.4, 2, 150), (1650, 440, 2.9, 0.3, 4, 130),
                (900, 250, 4.3, 3.6, 5, 170), (260, 470, 3.3, 1.7, 1, 120)]


def esc_intro(t, dur, m):
    s = [grad("g0", "#0b0a2e", "#45207a"), estrellas_noche(t)]
    s.append(fuegos_ciclo(t, FUEGOS_INTRO, 820))
    s.append(ciudad(t))
    entra = seg(t, 0, 1.6)
    sale = seg(t, dur - 1.7, dur - 0.1)
    sor = seg(t, 0.3, 0.8) * (1 - seg(t, m[1] + 0.2, m[1] + 0.8))
    x = lerp(180, 860, entra) + lerp(0, 1200, sale ** 2)
    y = 560 + 22 * math.sin(t * 2.2) - lerp(0, 360, sale)
    giro = 360 * seg(t, m[2] + 0.3, m[2] + 1.3)
    s.append(tic(x, y, 1.15, t, ang=lerp(-14, 0, entra) + 5 * math.sin(t * 1.6) + giro + lerp(0, 25, sale),
                 sorpresa=sor, agujas=1 + 6 * sor, suena=sor, guino=(m[2] + 1.6 < t < m[2] + 2.0), mira=0.4, saluda=seg(t, m[2] - 0.2, m[2] + 0.4) * (1 - seg(t, m[3], m[3] + 0.5))))
    s.append(destellos(x, y, seg(t, 0.25, 1.4), 12, 230))
    s.append(destellos(x, y, seg(t, m[1] + 0.3, m[1] + 1.6), 12, 260, "#ff8ac0"))
    return "".join(s)


# ================= capítulo 1: la vuelta al Sol =================
def uvas(x, y, s, op):
    if op <= 0.01:
        return ""
    pos = [(0, 0), (-26, -4), (26, -4), (-40, -38), (-13, -42), (13, -42), (40, -38), (-26, -76), (0, -80), (26, -76), (-13, -112), (13, -112)]
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            + "".join(f"<circle cx='{px}' cy='{-py - 40}' r='20' fill='#9be15d' stroke='{INK}' stroke-width='5'/>"
                      f"<circle cx='{px - 6}' cy='{-py - 47}' r='5' fill='#e8ffd0'/>" for px, py in pos)
            + f"<path d='M0 -196 Q6 -220 22 -232' fill='none' stroke='#6d4c2f' stroke-width='9' stroke-linecap='round'/>"
            f"<path d='M8 -214 Q40 -240 64 -214 Q38 -200 8 -214 Z' fill='#4caf50' stroke='{INK}' stroke-width='5'/></g>")


def esc_orbita(t, dur, m):
    vel = seg(t, m[2] - 0.2, m[2] + 0.8) * (1 - seg(t, m[4] - 0.4, m[4] + 0.6))
    s = [espacio(t, "#0b0a2e", "#2a1559", vel=0.5 * vel, idg="e1")]
    cx, cy, rx, ry = 960, 640, 720, 210
    fin = m[4] + 1.3
    p = clamp((t - 0.4) / (fin - 0.4))
    a0 = math.pi / 2
    ang = a0 - 2 * math.pi * p if p < 1 else a0 - 2 * math.pi - 0.25 * (t - fin)
    hecho = seg(t, fin - 0.1, fin + 0.6)
    # órbita completa (tenue) y rastro dorado recorrido
    s.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' fill='none' stroke='#9aa7ff' stroke-width='4' stroke-dasharray='6 16' opacity='0.45'/>")
    n = int(90 * min(p, 1)) + 1
    pts = " ".join(f"{cx + rx * math.cos(a0 - 2 * math.pi * min(p, 1) * i / n):.0f},{cy + ry * math.sin(a0 - 2 * math.pi * min(p, 1) * i / n):.0f}" for i in range(n + 1))
    s.append(f"<polyline points='{pts}' fill='none' stroke='#ffd23f' stroke-width='{10 + 8 * hecho:.0f}' stroke-linecap='round' opacity='0.9'/>")
    if hecho > 0:
        s.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' fill='none' stroke='#fff6c8' stroke-width='{30 * (1 - hecho) + 4:.0f}' opacity='{0.6 * (1 - 0.5 * hecho):.2f}'/>")
    ex, ey = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
    er = 58 + 16 * math.sin(ang)
    detras = math.sin(ang) < 0

    def planeta():
        out = [tierra("t1", ex, ey, er, t, giro=0.3)]
        if vel > 0.05:   # estelas de velocidad detrás de la Tierra
            tx, ty = math.sin(ang) * rx, -math.cos(ang) * ry
            L = math.hypot(tx, ty)
            tx, ty = tx / L, ty / L
            for k in (-1, 0, 1):
                ox, oy = -ty * k * er * 0.6, tx * k * er * 0.6
                out.append(f"<line x1='{ex + ox + tx * er * 1.3:.0f}' y1='{ey + oy + ty * er * 1.3:.0f}' x2='{ex + ox + tx * er * (1.3 + 2.4 * vel):.0f}' "
                           f"y2='{ey + oy + ty * er * (1.3 + 2.4 * vel):.0f}' stroke='#fff' stroke-width='7' stroke-linecap='round' opacity='{0.7 * vel:.2f}'/>")
        out.append(tic(ex + er * 1.75, ey - er * 0.7, 0.36 * er / 58, t, ang=10 * math.sin(t * 2), mira=-0.5,
                       sorpresa=seg(t, m[2], m[2] + 0.4) * (1 - seg(t, m[3] + 1.4, m[3] + 2)), agujas=1 + 4 * vel))
        return "".join(out)
    if detras:
        s.append(planeta())
    s.append(sol("s1", cx, cy, 120 + 4 * math.sin(t * 1.5), t))
    if not detras:
        s.append(planeta())
    s.append(uvas(1680, 600, 0.95, seg(t, m[1] + 0.3, m[1] + 1.0) * (1 - seg(t, m[2] + 0.5, m[2] + 1.2))))
    s.append(destellos(ex, ey, seg(t, fin - 0.1, fin + 1.5), 14, 230))
    s.append(flash(0.5 * (seg(t, fin - 0.15, fin) - seg(t, fin, fin + 0.5))))
    return "".join(s)


# ================= capítulo 2: los diez días que desaparecieron =================
def muralla(t, y0=720):
    """Muralla medieval de piedra con almenas y cubos (torres redondeadas), de noche."""
    s = []
    piedra, piedra2 = "#8a6a55", "#6f5444"
    s.append(f"<rect x='-20' y='{y0 - 170}' width='1960' height='{1080 - y0 + 170}' fill='{piedra}' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(48):
        s.append(f"<rect x='{i * 42 - 10}' y='{y0 - 205}' width='26' height='38' fill='{piedra}' stroke='{INK}' stroke-width='6'/>")
    for f in range(4):
        for i in range(25):
            x = i * 84 + (42 if f % 2 else 0) - 30
            s.append(f"<rect x='{x}' y='{y0 - 150 + f * 40}' width='80' height='36' rx='6' fill='none' stroke='{piedra2}' stroke-width='4'/>")
    for tx in (240, 720, 1200, 1680):
        s.append(f"<rect x='{tx - 80}' y='{y0 - 280}' width='160' height='{1080 - y0 + 280}' rx='30' fill='#94735c' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(4):
            s.append(f"<rect x='{tx - 80 + i * 44}' y='{y0 - 312}' width='28' height='38' fill='#94735c' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<path d='M{tx - 14} {y0 - 180} L{tx - 14} {y0 - 220} Q{tx} {y0 - 240} {tx + 14} {y0 - 220} L{tx + 14} {y0 - 180} Z' fill='#2a1d18' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='0' y='{y0 + 110}' width='1920' height='{1080 - y0 - 110}' fill='#5a6e3a' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def pagina(x, y, ang, s, op, verde=False, marca=-1):
    cab = "#3bb273" if verde else "#e8382f"
    celdas = []
    for f in range(4):
        for c in range(5):
            i = f * 5 + c
            fill = "#ffd23f" if i == marca else "#ece6da"
            celdas.append(f"<rect x='{-92 + c * 38}' y='{-30 + f * 34}' width='30' height='26' rx='4' fill='{fill}' stroke='#c9bfae' stroke-width='3'/>")
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<rect x='-110' y='-110' width='220' height='240' rx='14' fill='#fffaf0' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='-110' y='-110' width='220' height='62' rx='14' fill='{cab}' stroke='{INK}' stroke-width='7'/>"
            + "".join(celdas) + "</g>")


def calendario(x, y, t, arranca, quedan):
    """Taco de calendario de mesa: anillas, pila de hojas y las que salen volando."""
    s = [f"<rect x='{x - 150}' y='{y + 150}' width='300' height='40' rx='10' fill='#a0663a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<path d='M{x - 120} {y + 150} L{x - 100} {y - 140} L{x + 100} {y - 140} L{x + 120} {y + 150} Z' fill='#c98b52' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"]
    for k in range(3):
        s.append(f"<rect x='{x - 112 + k * 3}' y='{y - 112 + k * 5}' width='224' height='244' rx='14' fill='#f2ebdd' stroke='{INK}' stroke-width='5'/>")
    s.append(pagina(x, y + 10, 0, 1.0, 1.0, verde=quedan, marca=(14 if quedan else 3)))
    for k in range(2):
        s.append(f"<rect x='{x - 60 + k * 100}' y='{y - 120}' width='20' height='40' rx='10' fill='#c9ced6' stroke='{INK}' stroke-width='5'/>")
    for i, k in enumerate(arranca):
        if 0 < k < 1:
            sx = x + 30 + k * (520 + 60 * (i % 3)) * (1 if i % 2 else 0.85)
            sy = y + 10 - k * (520 + 40 * (i % 4)) + 200 * k * k
            s.append(pagina(sx, sy, k * (300 + 60 * i) * (1 if i % 2 else -1), 1 - 0.4 * k, 1 - k, marca=4 + i))
    return "".join(s)


def esc_calendario(t, dur, m):
    alba = seg(t, m[4] + 2.0, m[4] + 4.0)
    s = [grad("g2", mix("#142050", "#ff9f7a", alba), mix("#3a3f8a", "#ffe0a8", alba)), estrellas_noche(t, 1 - alba)]
    s.append(f"<circle cx='{lerp(1560, 1700, seg(t, 0, dur)):.0f}' cy='{lerp(250, 340, alba):.0f}' r='64' fill='#fff4c8' stroke='{INK}' stroke-width='7' opacity='{1 - alba:.2f}'/>")
    if alba > 0:
        s.append(f"<circle cx='300' cy='{lerp(760, 470, alba):.0f}' r='90' fill='#ffd166' stroke='{INK}' stroke-width='{LW}' opacity='{alba:.2f}'/>")
    s.append(muralla(t))
    arr = [seg(t, m[2] + 0.4 + i * 0.32, m[2] + 1.6 + i * 0.32) for i in range(10)]
    quedan = t > m[2] + 0.4 + 9 * 0.32 + 0.2
    cx, cy = 1180, 640
    s.append(calendario(cx, cy, t, arr, quedan))
    if quedan:
        s.append(destellos(cx, cy, seg(t, m[2] + 3.5, m[2] + 4.9), 12, 220))
    entra = seg(t, 0, 2.0)
    sor = seg(t, m[2] + 0.2, m[2] + 0.6) * (1 - seg(t, m[3] + 1.5, m[3] + 2.2))
    s.append(tic(lerp(-150, 620, entra), 560 + 18 * math.sin(t * 2), 0.95, t, ang=6 * math.sin(t * 1.4), mira=1,
                 sorpresa=sor, agujas=1 + 10 * sor, guino=(m[1] + 1.0 < t < m[1] + 1.4)))
    return "".join(s)


# ================= capítulo 3: el Pacífico y el día que no existió =================
def palmera(x, y, s, t, fase=0.0):
    b = 5 * math.sin(t * 1.3 + fase)
    hojas = "".join(f"<path d='M0 0 Q{40 * math.cos(a):.0f} {-30 + 40 * math.sin(a) * 0.4:.0f} {95 * math.cos(a):.0f} {30 + 30 * abs(math.sin(a)):.0f}' "
                    f"fill='none' stroke='#2e8b57' stroke-width='18' stroke-linecap='round'/>" for a in (0.2, 0.9, 2.2, 2.9, 1.57))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M0 0 Q-10 -90 {10 + b:.0f} -180' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M0 0 Q-10 -90 {10 + b:.0f} -180' fill='none' stroke='#b07a4a' stroke-width='16' stroke-linecap='round'/>"
            f"<g transform='translate({10 + b:.0f},-180) rotate({b:.0f})'>{hojas}"
            f"<circle cx='-8' cy='8' r='11' fill='#7a4a2a' stroke='{INK}' stroke-width='4'/><circle cx='10' cy='10' r='11' fill='#7a4a2a' stroke='{INK}' stroke-width='4'/></g></g>")


def isla(x, y, s, t, fase=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<ellipse cx='0' cy='10' rx='230' ry='34' fill='#2a6fa8' opacity='0.6'/>"
            f"<path d='M-210 10 Q-150 -60 0 -66 Q150 -60 210 10 Z' fill='#f2d48a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-120 -30 Q-40 -86 60 -60 Q120 -50 150 -20 Q40 -40 -120 -30 Z' fill='#4caf50' stroke='{INK}' stroke-width='6'/>"
            f"</g>" + palmera(x - 60 * s, y - 40 * s, 0.9 * s, t, fase) + palmera(x + 70 * s, y - 36 * s, 0.75 * s, t, fase + 1))


FUEGOS_KIRI = [(380, 360, 2.6, 0.2, 0, 120), (250, 420, 3.1, 1.4, 2, 100), (520, 400, 2.8, 2.2, 4, 110)]


def esc_samoa(t, dur, m):
    s = [grad("g3", "#0d1240", "#3b2a7a"), estrellas_noche(t)]
    # mar
    s.append(f"<rect x='0' y='640' width='1920' height='440' fill='#1f4f8f'/>")
    for i in range(12):
        wx = (i * 170 + t * 30) % 2000 - 40
        s.append(f"<path d='M{wx:.0f} {690 + (i * 53) % 340} q30 -12 60 0' fill='none' stroke='#8fd0ff' stroke-width='5' stroke-linecap='round' opacity='0.6'/>")
    # línea del cambio de fecha
    lx = 1000
    brillo = 0.5 + 0.5 * seg(t, m[3], m[3] + 0.8)
    for j in range(16):
        yy = 300 + j * 40
        s.append(f"<line x1='{lx}' y1='{yy}' x2='{lx}' y2='{yy + 22}' stroke='#ffd23f' stroke-width='{8 + 4 * brillo:.0f}' stroke-linecap='round' opacity='{0.5 + 0.4 * brillo:.2f}'/>")
    # Kiritimati con fuegos (desde la frase 1)
    if t > m[1] - 0.6:
        s.append(fuegos_ciclo(t - m[1], FUEGOS_KIRI, 640))
    s.append(isla(380, 700, 0.9, t))
    # ola de Año Nuevo que recorre el cielo (frase 2)
    k = seg(t, m[2] - 0.2, m[2] + 3.4)
    if 0 < k < 1:
        for i in range(6):
            fx = 300 + i * 300
            s.append(fuego(fx, 280 + 50 * (i % 2), t, m[2] - 0.2 + i * 0.55 + 0.8, COLS_FUEGO[i % len(COLS_FUEGO)], 110, base=640))
    # Samoa salta al otro lado de la línea (frase 4)
    salta = seg(t, m[4] + 0.4, m[4] + 1.8)
    sx = lerp(1460, 740, salta)
    sy = 720 - 170 * math.sin(math.pi * salta)
    s.append(isla(sx, sy, 0.8, t, 2.0))
    # hoja del día 30 que se arruga y desaparece al saltar
    hoja = seg(t, m[3] + 0.8, m[3] + 1.4) * (1 - seg(t, m[4] + 0.7, m[4] + 1.3))
    if hoja > 0.01:
        enc = 1 - 0.7 * seg(t, m[4] + 0.6, m[4] + 1.3)
        s.append(pagina(1460, 440, 6 * math.sin(t * 2), 0.65 * enc, hoja, marca=17))
    s.append(destellos(1460, 440, seg(t, m[4] + 0.9, m[4] + 2.2), 10, 170, "#ffffff"))
    s.append(destellos(740, 640, seg(t, m[4] + 1.6, m[4] + 3.0), 12, 240))
    s.append(flash(0.35 * (seg(t, m[4] + 1.5, m[4] + 1.7) - seg(t, m[4] + 1.7, m[4] + 2.3))))
    entra = seg(t, 0, 2.0)
    sor = seg(t, m[4] + 0.4, m[4] + 0.8) * (1 - seg(t, m[4] + 3.0, m[4] + 3.6))
    s.append(tic(lerp(2100, 1700, entra), 450 + 18 * math.sin(t * 2), 0.8, t, ang=-6 + 5 * math.sin(t * 1.5), mira=-1,
                 sorpresa=sor, suena=seg(t, m[1], m[1] + 0.3) * (1 - seg(t, m[1] + 1.5, m[1] + 1.8)), guino=(m[2] + 2.5 < t < m[2] + 2.9)))
    return "".join(s)


# ================= capítulo 4: cuando los días duraban 18 horas =================
def esc_antiguo(t, dur, m):
    s = [espacio(t, "#120a26", "#3a1a40", idg="e4", nc1="#ff7a3d", nc2="#7a5aff")]
    aleja = seg(t, m[3] + 0.2, m[3] + 4.5)
    llega = seg(t, 0, 1.6)
    giro = lerp(0.18, 1.1, seg(t, m[2] - 0.3, m[2] + 0.6)) * (1 - 0.8 * aleja)
    # la Tierra gira deprisa: integramos el giro para que no dé saltos
    fase = 0.3 * t + 1.6 * max(0.0, min(t, m[3] + 0.6) - (m[2] - 0.3))
    s.append(tierra("t4", 640, 600, 220, fase, giro=1.0, tierra_col="#b98a4a", borde_col="#7a5a2a", mar="#2a7fc0"))
    # flechas de giro alrededor de la Tierra
    if giro > 0.3:
        a = (t * 200 * giro) % 360
        for k in range(2):
            s.append(f"<g transform='rotate({a + k * 180:.0f},640,600)'><path d='M640 346 A254 254 0 0 1 860 470' fill='none' stroke='#fff6c8' stroke-width='10' stroke-linecap='round' opacity='{0.6 * min(1, giro):.2f}'/>"
                     f"<path d='M860 470 l-34 -6 l20 -26 Z' fill='#fff6c8' opacity='{0.6 * min(1, giro):.2f}'/></g>")
    # la Luna: grande y cerca, luego se aleja
    lx = lerp(lerp(1500, 1180, llega), 1650, aleja)
    ly = lerp(560, 470, aleja) + 10 * math.sin(t)
    lr = lerp(150, 60, aleja) * (1 + 0.15 * seg(t, m[1], m[1] + 0.6) * (1 - seg(t, m[1] + 2, m[1] + 3)))
    if aleja > 0:
        s.append(f"<line x1='1180' y1='560' x2='{lx:.0f}' y2='{ly:.0f}' stroke='#d9dde6' stroke-width='6' stroke-dasharray='10 18' opacity='0.6'/>")
    s.append(luna("l4", lx, ly, lr, t))
    s.append(destellos(lx, ly, seg(t, m[1] + 0.2, m[1] + 1.6), 10, lr + 90, "#ffffff"))
    sor = seg(t, m[2], m[2] + 0.4) * (1 - seg(t, m[3], m[3] + 0.6)) + seg(t, m[4] + 2.0, m[4] + 2.4)
    s.append(tic(lerp(1100, 1000, aleja), 800 + 14 * math.sin(t * 2), 0.62, t, ang=6 * math.sin(t * 1.3), mira=-1,
                 sorpresa=min(1, sor), agujas=1 + 14 * seg(t, m[2] - 0.3, m[2] + 0.6) * (1 - 0.9 * aleja)))
    return "".join(s)


# ================= capítulo 5: tu cabeza envejece más deprisa =================
def reloj_atomico(x, y, t, rapido=0.0, s=1.0):
    vel = 1 + 2.5 * rapido
    a = (t * 90 * vel) % 360
    halo = f"<circle cx='0' cy='-6' r='{120 + 10 * math.sin(t * 6):.0f}' fill='#7ad3ff' opacity='{0.25 * rapido:.2f}'/>" if rapido > 0 else ""
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>{halo}"
            f"<rect x='-120' y='-90' width='240' height='170' rx='20' fill='#c4ced9' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-104' y='-74' width='84' height='60' rx='10' fill='#14203a' stroke='{INK}' stroke-width='5'/>"
            f"<line x1='-104' y1='-44' x2='-20' y2='-44' stroke='#ff4f6d' stroke-width='4' opacity='{0.6 + 0.4 * math.sin(t * 9):.2f}'/>"
            f"<circle cx='-62' cy='-44' r='{8 + 2 * math.sin(t * 8):.1f}' fill='#7ad3ff'/><circle cx='-62' cy='-44' r='16' fill='#7ad3ff' opacity='0.3'/>"
            f"<circle cx='50' cy='-6' r='54' fill='#fffaf0' stroke='{INK}' stroke-width='6'/>"
            + "".join(f"<line x1='50' y1='-54' x2='50' y2='-46' stroke='{INK}' stroke-width='4' transform='rotate({k * 30},50,-6)'/>" for k in range(12))
            + f"<line x1='50' y1='-6' x2='50' y2='-46' stroke='#e8382f' stroke-width='5' stroke-linecap='round' transform='rotate({a:.0f},50,-6)'/>"
            f"<circle cx='50' cy='-6' r='6' fill='{INK}'/>"
            f"<rect x='-100' y='20' width='60' height='16' rx='6' fill='#3bb273' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='-20' cy='28' r='8' fill='#ffd23f' stroke='{INK}' stroke-width='4' opacity='{0.5 + 0.5 * math.sin(t * 5):.2f}'/></g>")


def nino(x, y, s, t, op=1.0):
    """Niño sencillo de pie (y = suelo)."""
    bal = 3 * math.sin(t * 1.5)
    parp = 0.1 if (t % 4.3) < 0.13 else 1
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<rect x='-46' y='-190' width='36' height='170' rx='16' fill='#3a6fc4' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='10' y='-190' width='36' height='170' rx='16' fill='#3a6fc4' stroke='{INK}' stroke-width='7'/>"
            f"<ellipse cx='-32' cy='-14' rx='34' ry='16' fill='#e8382f' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='32' cy='-14' rx='34' ry='16' fill='#e8382f' stroke='{INK}' stroke-width='6'/>"
            f"<g transform='rotate({bal:.1f},0,-200)'>"
            f"<path d='M-70 -340 Q-100 -270 -92 -210' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M-70 -340 Q-100 -270 -92 -210' fill='none' stroke='#ffd23f' stroke-width='14' stroke-linecap='round'/>"
            f"<path d='M70 -340 Q100 -270 92 -210' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M70 -340 Q100 -270 92 -210' fill='none' stroke='#ffd23f' stroke-width='14' stroke-linecap='round'/>"
            f"<circle cx='-92' cy='-204' r='16' fill='#f5c29a' stroke='{INK}' stroke-width='5'/><circle cx='92' cy='-204' r='16' fill='#f5c29a' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='-72' y='-360' width='144' height='180' rx='40' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-16' y='-384' width='32' height='30' fill='#f5c29a' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='-450' r='78' fill='#f5c29a' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-80 -462 Q-78 -540 0 -540 Q80 -540 80 -462 Q50 -500 0 -496 Q-40 -500 -80 -462 Z' fill='#6b3e26' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<g transform='translate(-28,-452) scale(1,{parp})'><ellipse rx='10' ry='13' fill='{INK}'/><circle cx='-3' cy='-4' r='4' fill='#fff'/></g>"
            f"<g transform='translate(28,-452) scale(1,{parp})'><ellipse rx='10' ry='13' fill='{INK}'/><circle cx='-3' cy='-4' r='4' fill='#fff'/></g>"
            f"<ellipse cx='-48' cy='-424' rx='12' ry='7' fill='#ff9aa8' opacity='0.8'/><ellipse cx='48' cy='-424' rx='12' ry='7' fill='#ff9aa8' opacity='0.8'/>"
            f"<path d='M-24 -416 Q0 -394 24 -416' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/></g></g>")


def relojito(x, y, t, vel, brillo=0.0, s=1.0, op=1.0):
    a = (t * 120 * vel) % 360
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            + (f"<circle r='{70 + 6 * math.sin(t * 7):.0f}' fill='#ffd23f' opacity='{0.35 * brillo:.2f}'/>" if brillo > 0 else "")
            + f"<circle r='44' fill='#fffaf0' stroke='{INK}' stroke-width='7'/>"
            + "".join(f"<line x1='0' y1='-38' x2='0' y2='-31' stroke='{INK}' stroke-width='4' transform='rotate({k * 30})'/>" for k in range(12))
            + f"<line x1='0' y1='0' x2='0' y2='-32' stroke='#e8382f' stroke-width='5' stroke-linecap='round' transform='rotate({a:.0f})'/>"
            f"<circle r='5' fill='{INK}'/></g>")


def satelite(x, y, s, t, ang=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})'>"
            f"<rect x='-150' y='-26' width='100' height='52' fill='#2a5fb0' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='50' y='-26' width='100' height='52' fill='#2a5fb0' stroke='{INK}' stroke-width='6'/>"
            + "".join(f"<line x1='{-150 + k * 25}' y1='-26' x2='{-150 + k * 25}' y2='26' stroke='#7ab0ff' stroke-width='3'/>" for k in range(1, 4))
            + "".join(f"<line x1='{50 + k * 25}' y1='-26' x2='{50 + k * 25}' y2='26' stroke='#7ab0ff' stroke-width='3'/>" for k in range(1, 4))
            + f"<rect x='-50' y='-6' width='100' height='12' fill='#9aa3ad' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='-42' y='-44' width='84' height='88' rx='12' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='0' r='24' fill='#fffaf0' stroke='{INK}' stroke-width='5'/>"
            f"<line x1='0' y1='0' x2='0' y2='-18' stroke='#e8382f' stroke-width='4' transform='rotate({(t * 300) % 360:.0f})'/>"
            f"<path d='M0 44 L0 66 M-14 72 Q0 58 14 72' fill='none' stroke='{INK}' stroke-width='5'/></g>")


def esc_relojes(t, dur, m):
    s = [grad("g5", "#dff3ff", "#b6dcf5")]
    # laboratorio: azulejos, mesa y suelo
    for i in range(13):
        s.append(f"<line x1='{i * 160}' y1='0' x2='{i * 160}' y2='860' stroke='#c7e6f7' stroke-width='4'/>")
    for j in range(6):
        s.append(f"<line x1='0' y1='{j * 160}' x2='1920' y2='{j * 160}' stroke='#c7e6f7' stroke-width='4'/>")
    s.append(f"<rect x='0' y='860' width='1920' height='220' fill='#8fa3b8' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='330' y='760' width='720' height='34' rx='8' fill='#e9eef3' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='360' y='794' width='30' height='70' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='990' y='794' width='30' height='70' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>")
    sube = seg(t, m[1] + 0.2, m[1] + 1.6)
    alto = 190 * sube
    rap = seg(t, m[2] + 0.2, m[2] + 1.0)
    burbuja = seg(t, m[4] - 0.3, m[4] + 0.5)
    lab_op = 1.0
    # bloque que eleva el segundo reloj
    if sube > 0:
        s.append(f"<rect x='740' y='{760 - alto:.0f}' width='220' height='{alto:.0f}' rx='8' fill='#ffb36b' stroke='{INK}' stroke-width='7'/>")
    s.append(reloj_atomico(520, 670, t))
    s.append(reloj_atomico(850, 670 - alto, t, rapido=rap))
    if sube > 0.3:   # cota de 33 cm
        op = seg(t, m[1] + 0.8, m[1] + 1.4)
        s.append(f"<g opacity='{op:.2f}'><line x1='1010' y1='{760 - alto:.0f}' x2='1010' y2='760' stroke='#e8382f' stroke-width='7'/>"
                 f"<line x1='990' y1='{760 - alto:.0f}' x2='1030' y2='{760 - alto:.0f}' stroke='#e8382f' stroke-width='7'/>"
                 f"<line x1='990' y1='760' x2='1030' y2='760' stroke='#e8382f' stroke-width='7'/></g>")
    if rap > 0:
        s.append(destellos(900, 664 - alto, seg(t, m[2] + 0.3, m[2] + 1.7), 12, 200))
    # el niño con un relojito en la cabeza y otro en los pies (frase 3)
    nk = seg(t, m[3] - 0.3, m[3] + 0.8) * (1 - burbuja)
    if nk > 0:
        nx = lerp(1950, 1450, nk)
        s.append(nino(nx, 860, 0.8, t, op=min(1, nk * 1.5)))
        br = seg(t, m[3] + 0.9, m[3] + 1.6)
        s.append(relojito(nx + 150, 470, t, 1 + 2 * br, br, 0.9, nk))
        s.append(relojito(nx + 150, 800, t, 1, 0, 0.9, nk))
        if br > 0:
            s.append(f"<path d='M{nx + 150:.0f} 530 L{nx + 150:.0f} 740' stroke='#e8382f' stroke-width='6' stroke-dasharray='10 12' opacity='{br:.2f}'/>")
    # burbuja con la Tierra y un satélite GPS en órbita (frase 4)
    if burbuja > 0:
        bx, by, br_ = 1430, 590, 270 * (0.4 + 0.6 * ease(burbuja))
        a = (t - m[4]) * 0.6
        sx_, sy_ = bx + 190 * math.cos(a - 2.4), by + 120 * math.sin(a - 2.4) - 30
        s.append(f"<defs><clipPath id='cb5'><circle cx='{bx}' cy='{by}' r='{br_:.0f}'/></clipPath></defs>"
                 f"<g opacity='{burbuja:.2f}'><circle cx='{bx}' cy='{by}' r='{br_ + 14:.0f}' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<g clip-path='url(#cb5)'>{espacio(t, '#0b0a2e', '#2a1559', idg='e5')}"
                 + tierra("t5", bx, by + 260, 230, t, giro=0.05, sombra=0.2)
                 + f"<ellipse cx='{bx}' cy='{by - 30}' rx='190' ry='120' fill='none' stroke='#9aa7ff' stroke-width='4' stroke-dasharray='8 14'/>"
                 + satelite(sx_, sy_, 0.55, t, 15 * math.sin(t)) + "</g>"
                 f"<circle cx='{bx}' cy='{by}' r='{br_:.0f}' fill='none' stroke='{INK}' stroke-width='{LW}'/></g>")
    sor = seg(t, m[2] + 0.2, m[2] + 0.6) * (1 - seg(t, m[3] + 2.5, m[3] + 3))
    s.append(tic(220, 560 + 16 * math.sin(t * 2), 0.75, t, ang=5 * math.sin(t * 1.5), mira=1, sorpresa=sor,
                 guino=(m[4] + 2.2 < t < m[4] + 2.6)))
    return "".join(s)


# ================= despedida =================
FUEGOS_FIN = [(300, 300, 3.0, 0.5, 1, 150), (900, 230, 3.6, 2.0, 3, 130), (1650, 260, 3.3, 1.2, 0, 140)]


def esc_final(t, dur, m):
    s = [grad("gf", "#0b0a2e", "#45207a"), estrellas_noche(t)]
    s.append(fuegos_ciclo(t, FUEGOS_FIN, 820))
    s.append(ciudad(t))
    lx = lerp(-150, 470, seg(t, 0.0, 2.2)); ly = 600 + 16 * math.sin(t * 2)
    s.append(tic(lx, ly, 1.0, t, ang=6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=1, gorro=True,
                 saluda=seg(t, m[3] - 0.3, m[3] + 0.3), suena=seg(t, m[1] + 3.6, m[1] + 3.9) * (1 - seg(t, m[1] + 4.6, m[1] + 5.0))))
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
    {"titulo": "¿Tu cabeza envejece más deprisa que tus pies?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que tu cabeza envejece más deprisa que tus pies?",
                "Es verdad. Y la última parada de este viaje te va a dejar con la boca abierta.",
                "Hoy viajamos por los secretos del tiempo con Tic, un despertador volador.",
                "Suscríbete a Mundo Curioso cinco mil y… ¡despegamos!"]},
    {"titulo": "1. El viaje que haces cada año sin moverte", "escena": esc_orbita, "tarjeta": "CAPÍTULO 1 · LA GRAN VUELTA",
     "frases": ["Primera parada: el espacio. Desde aquí vemos la Tierra dando vueltas alrededor del Sol.",
                "Una vuelta completa tarda un año. Eso es justo lo que celebramos esta noche con las uvas.",
                "Pero fíjate en la velocidad: la Tierra corre a unos treinta kilómetros por segundo.",
                "¡Más de cien mil kilómetros por hora!",
                "Así que este año, sin levantarte del sofá, has viajado unos novecientos cuarenta millones de kilómetros."],
     "grandes": {3: "107.000 km/h", 4: "940 MILLONES"}},
    {"titulo": "2. Los diez días que desaparecieron", "escena": esc_calendario, "tarjeta": "CAPÍTULO 2 · DÍAS BORRADOS",
     "frases": ["Segunda parada: España, en el año mil quinientos ochenta y dos.",
                "El calendario de entonces se había ido desajustando, y ya iba diez días descolocado con las estaciones.",
                "Así que el papa Gregorio decidió arreglarlo de golpe: ¡borrando diez días!",
                "Después del jueves cuatro de octubre llegó, directamente, el viernes quince.",
                "Esa misma noche murió Santa Teresa de Jesús… y el día siguiente ya fue quince de octubre."],
     "grandes": {2: "¡10 DÍAS FUERA!", 3: "DEL 4 AL 15"}, "extra": 1.5},
    {"titulo": "3. El país que se saltó un día", "escena": esc_samoa, "tarjeta": "CAPÍTULO 3 · EL DÍA QUE NO EXISTIÓ",
     "frases": ["Tercera parada: el océano Pacífico, donde el Año Nuevo llega antes que a ningún otro sitio.",
                "La isla de Kiritimati, en Kiribati, es el primer lugar habitado que estrena el año.",
                "Y desde allí, el Año Nuevo tarda unas veinticinco horas en llegar a todos los rincones del planeta.",
                "Muy cerca está Samoa, que en dos mil once decidió pasarse al otro lado de la línea de cambio de fecha.",
                "Para hacerlo, se saltó un día entero: allí, el treinta de diciembre de dos mil once nunca existió."],
     "grandes": {2: "25 HORAS", 4: "¡DÍA BORRADO!"}, "extra": 1.0},
    {"titulo": "4. Cuando los días duraban 18 horas", "escena": esc_antiguo, "tarjeta": "CAPÍTULO 4 · DÍAS MÁS CORTOS",
     "frases": ["Cuarta parada: viajamos hacia atrás… mil cuatrocientos millones de años.",
                "Mira la Luna: ¡está mucho más cerca de la Tierra que hoy!",
                "Y la Tierra gira tan deprisa que un día dura solo algo más de dieciocho horas.",
                "Desde entonces, la Luna frena poco a poco el giro de la Tierra con sus mareas, y se va alejando unos cuatro centímetros cada año.",
                "Por eso hoy los días duran veinticuatro horas. Pero lo que nos espera en la última parada es todavía más raro…"],
     "grandes": {2: "18 HORAS"}},
    {"titulo": "5. Tu cabeza es más vieja que tus pies", "escena": esc_relojes, "tarjeta": "CAPÍTULO 5 · EL TIEMPO SE ESTIRA",
     "frases": ["Última parada: un laboratorio con los relojes atómicos más precisos del mundo.",
                "Los científicos pusieron uno de ellos solo treinta y tres centímetros más alto que el otro.",
                "¡Y el de arriba iba más rápido! Cuanto más lejos del centro de la Tierra, más deprisa pasa el tiempo.",
                "Por eso tu cabeza envejece un poquito más deprisa que tus pies: unas noventa milmillonésimas de segundo en toda una vida.",
                "Parece nada, pero los relojes de los satélites GPS se adelantan treinta y ocho microsegundos cada día, y hay que corregirlos para que el GPS funcione."],
     "grandes": {1: "33 cm", 3: "0,00000009 s", 4: "38 µs AL DÍA"}, "extra": 1.0},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por los secretos del tiempo, justo a tiempo para las campanadas.",
                "Si has descubierto algo nuevo, regálanos un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ninguna aventura: cada día, una historia nueva llena de curiosidades.",
                "¡Feliz año nuevo, y nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
