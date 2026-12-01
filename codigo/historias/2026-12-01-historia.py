"""Episodio: "Cinco misterios que la ciencia resolvió" con Clic, una cámara de fotos voladora detective (original).

Datos (verificados el 01-12-2026):
- El «Bloop» (1997): unos hidrófonos de la NOAA que escuchaban volcanes submarinos en el Pacífico captaron
  un sonido potentísimo; lo registraron sensores separados por más de 3.219 km (2.000 millas). En 2005 se
  supo que era un «terremoto de hielo» (icequake): un iceberg agrietándose y separándose de un glaciar de la
  Antártida (NOAA Ocean Service «What is the Bloop?»; NOAA PMEL Acoustics «Bloop», que indica que estos
  temblores se detectan a más de 5.000 km).
- La Calzada del Gigante (Irlanda del Norte): unas 40.000 columnas de basalto, muchas casi hexagonales.
  Se formaron hace unos 50-60 millones de años, cuando un lago de lava se enfrió despacio, se contrajo y se
  agrietó (a unos 840-890 °C). La leyenda dice que la construyó el gigante Finn McCool para cruzar a
  Escocia (British Geological Survey; Smithsonian Magazine 2018, Lamur et al., Nature Communications).
- Dónde se reproducen las anguilas europeas intrigó a todos «desde Aristóteles» (siglo IV a. C.). Johannes
  Schmidt halló a principios del siglo XX las larvas más pequeñas en el mar de los Sargazos, y en 2022 se
  publicó la primera prueba directa de anguilas adultas llegando allí, seguidas con marcas por satélite
  desde las Azores; el viaje completo es de hasta 10.000 km (Wright et al., Scientific Reports 2022; Gobierno
  del Reino Unido / Environment Agency, nota de prensa 15-10-2022).
- Las mariposas monarca migran en otoño hacia el sur, algunas hasta unos 5.000 km. Su refugio de invierno
  era un misterio hasta el 2 de enero de 1975, cuando Ken y Catalina Brugger (voluntarios de Fred y Norah
  Urquhart) encontraron en los bosques de oyamel de las montañas de Michoacán (México) millones de
  mariposas, unos 60 millones (Royal Ontario Museum «A discovery of Monarchs»; University of Toronto
  Magazine; National Geographic, agosto de 1976).
- Tunguska (Siberia), 30 de junio de 1908: una explosión en el aire derribó unos 80 millones de árboles en
  unos 2.000-2.150 km², con los troncos tumbados hacia fuera. La expedición de Leonid Kulik (1927) no
  encontró cráter: un asteroide (o cometa) de unos 50-100 m estalló a 5-10 km de altura antes de tocar el
  suelo (Britannica «Tunguska event»; EarthSky «What is the Tunguska explosion?»; NASA).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-01-historia"
TITULO = "Cinco misterios que la ciencia resolvió"
VOZ = "ef_dora"
VELOCIDAD = 0.98
MUSICA = 58

W, H = 1920, 1080
rng = np.random.default_rng(58)
POLVO = [(rng.uniform(300, 1500), rng.uniform(200, 1000), rng.uniform(2, 5), rng.uniform(8, 22)) for _ in range(40)]
CORCHO = [(rng.uniform(-480, 480), rng.uniform(-260, 260), rng.uniform(2, 5)) for _ in range(140)]
BURB = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 10), rng.uniform(30, 70)) for _ in range(30)]
SARG = [(rng.uniform(-230, 230), rng.uniform(-140, 140), rng.uniform(0.6, 1.2), rng.uniform(0, 6.28)) for _ in range(22)]
LARVAS = [(rng.uniform(-170, 170), rng.uniform(-100, 100), rng.uniform(0, 6.28)) for _ in range(12)]
VUELO = [(rng.uniform(0, 1), rng.uniform(-60, 60), rng.uniform(0.5, 0.9), rng.uniform(0, 6.28)) for _ in range(34)]
NUBE_M = [(rng.uniform(150, 1800), rng.uniform(280, 820), rng.uniform(0.45, 0.85), rng.uniform(0, 6.28), rng.uniform(0.6, 1.6)) for _ in range(70)]
ARBOLES_T = sorted([(rng.uniform(-20, 1940), fila, rng.uniform(0.8, 1.15)) for fila in range(3) for _ in range(26)], key=lambda a: a[1])
ESTR = [(rng.uniform(0, W), rng.uniform(0, 700), rng.uniform(1.5, 3.5)) for _ in range(50)]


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


def anillos(cx, cy, k, col="#ffffff", r0=40, r1=300, sy=1.0):
    if k <= 0 or k >= 1:
        return ""
    return "".join(f"<ellipse cx='{cx:.0f}' cy='{cy:.0f}' rx='{(r0 + r1 * ((k + i / 3) % 1)):.0f}' ry='{(r0 + r1 * ((k + i / 3) % 1)) * sy:.0f}' fill='none' stroke='{col}' "
                   f"stroke-width='10' opacity='{min(1, (1 - (k + i / 3) % 1) * (1 - k) * 1.5):.2f}'/>" for i in range(3))


def fogonazo(t, tiempos, d=0.7):
    """Intensidad del flash de Clic (1 al disparar, 0 tras d segundos)."""
    return max([1 - (t - a) / d for a in tiempos if 0 <= t - a < d] or [0.0])


def clic(x, y, s, t, ang=0.0, flash=0.0, mira=(0, 0), guino=False, susto=0.0):
    """Clic: cámara de fotos voladora (cuerpo amarillo, banda de cuero, hélice arriba); su objetivo es su ojo."""
    parp = 0.12 if (t % 3.9) < 0.13 or guino else 1.0
    hel = abs(math.sin(t * 20))
    cuerda = 14 * math.sin(t * 2.4)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    g.append(f"<ellipse cx='0' cy='150' rx='110' ry='14' fill='#000' opacity='0.10'/>")
    # correa colgando
    g.append(f"<path d='M-100 0 Q{-30 + cuerda:.0f} 160 {20 + cuerda:.0f} 150 Q80 140 100 0' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M-100 0 Q{-30 + cuerda:.0f} 160 {20 + cuerda:.0f} 150 Q80 140 100 0' fill='none' stroke='#9a5b34' stroke-width='8' stroke-linecap='round'/>")
    # hélice
    g.append(f"<rect x='-7' y='-112' width='14' height='40' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>"
             f"<ellipse cx='0' cy='-116' rx='{12 + 78 * hel:.0f}' ry='11' fill='#e8382f' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='0' cy='-116' r='9' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    # visor, botón y flash
    g.append(f"<rect x='-98' y='-96' width='62' height='34' rx='8' fill='#4a4f5a' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='-26' y='-86' width='30' height='20' rx='5' fill='#e8382f' stroke='{INK}' stroke-width='5'/>"
             f"<rect x='34' y='-104' width='70' height='42' rx='8' fill='#e9eef5' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='42' y='-97' width='54' height='26' rx='5' fill='{mix('#fff2b0', '#ffffff', flash)}' stroke='#9aa3ad' stroke-width='3'/>")
    # cuerpo
    g.append(f"<rect x='-120' y='-72' width='240' height='152' rx='26' fill='#ffb627' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='-116' y='-26' width='232' height='62' fill='#7b4a2d'/>"
             + "".join(f"<circle cx='{-104 + i * 15}' cy='{-14 + (i % 2) * 34}' r='3' fill='#5e3720'/>" for i in range(15))
             + f"<rect x='-120' y='-72' width='240' height='152' rx='26' fill='none' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M-100 -56 Q-60 -64 -20 -60' fill='none' stroke='#ffe08a' stroke-width='8' stroke-linecap='round'/>")
    # mejillas
    g.append(f"<circle cx='-88' cy='56' r='13' fill='#ff7a8a' opacity='0.55'/><circle cx='88' cy='56' r='13' fill='#ff7a8a' opacity='0.55'/>")
    # objetivo = ojo
    po = 1 + 0.25 * susto
    g.append(f"<circle cx='0' cy='4' r='64' fill='#3a3f4a' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='0' cy='4' r='52' fill='#cfd6de' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='0' cy='4' r='42' fill='#ffffff'/>"
             f"<g transform='translate({mira[0]:.1f},{4 + mira[1]:.1f}) scale({po:.2f},{parp * po:.2f})'>"
             f"<circle r='22' fill='#1e2a38'/><circle r='12' fill='#2f6fb3' opacity='0.6'/><circle cx='-8' cy='-9' r='8' fill='#fff'/></g>"
             f"<path d='M-30 -26 Q-14 -40 4 -38' fill='none' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.7'/>")
    # boca
    if susto > 0.3:
        g.append(f"<ellipse cx='0' cy='76' rx='12' ry='9' fill='{INK}'/>")
    else:
        g.append(f"<path d='M-22 70 Q0 86 22 70' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # fogonazo
    if flash > 0:
        g.append(f"<circle cx='69' cy='-84' r='{90 + 260 * (1 - flash):.0f}' fill='#fffbe0' opacity='{0.55 * flash:.2f}'/>"
                 f"<circle cx='69' cy='-84' r='60' fill='#ffffff' opacity='{0.9 * flash:.2f}'/>"
                 + "".join(f"<path d='M69 -84 L{69 + 210 * math.cos(a):.0f} {-84 + 210 * math.sin(a):.0f}' stroke='#fff6a8' stroke-width='10' stroke-linecap='round' opacity='{flash:.2f}'/>"
                           for a in [i * math.pi / 4 for i in range(8)]))
    g.append("</g>")
    return "".join(g)


def blanco(k):
    return f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.45 * k:.2f}'/>" if k > 0 else ""


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def mariposa(x, y, s, t, fase=0.0, ang=0.0, cerrada=False):
    """Mariposa monarca: alas naranjas con venas y borde negros y puntitos blancos."""
    if cerrada:
        return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.0f}) scale({s:.2f})'>"
                f"<path d='M0 0 Q-22 -30 -6 -40 Q10 -30 0 0 Z' fill='#e8761c' stroke='{INK}' stroke-width='4'/>"
                f"<path d='M0 0 Q-14 -24 -4 -32' fill='none' stroke='{INK}' stroke-width='2.5'/></g>")
    a = 0.25 + 0.75 * abs(math.cos(t * 9 + fase))
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.0f}) scale({s:.2f})'>"
            f"<g transform='scale({a:.2f},1)'>"
            f"<path d='M0 -4 Q-30 -46 -58 -34 Q-66 -8 -40 2 Z M0 -4 Q30 -46 58 -34 Q66 -8 40 2 Z' fill='#f08a1c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M0 2 Q-36 6 -40 30 Q-20 40 0 14 Z M0 2 Q36 6 40 30 Q20 40 0 14 Z' fill='#f6a23a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-4 -6 L-44 -30 M-6 -4 L-48 -12 M4 -6 L44 -30 M6 -4 L48 -12 M-3 6 L-30 26 M3 6 L30 26' stroke='{INK}' stroke-width='3'/>"
            f"<circle cx='-52' cy='-28' r='3' fill='#fff'/><circle cx='52' cy='-28' r='3' fill='#fff'/><circle cx='-36' cy='30' r='3' fill='#fff'/><circle cx='36' cy='30' r='3' fill='#fff'/></g>"
            f"<ellipse cx='0' cy='4' rx='6' ry='22' fill='{INK}'/>"
            f"<path d='M-2 -16 Q-10 -32 -16 -36 M2 -16 Q10 -32 16 -36' fill='none' stroke='{INK}' stroke-width='3'/></g>")


# ================= tablero del detective (intro y final) =================
def oficina(t, id_="of"):
    s = [cielo("#3a2f6b", "#1d1838", id_),
         f"<defs><radialGradient id='{id_}l' cx='0.5' cy='0.5' r='0.5'><stop offset='0' stop-color='#fff3c4' stop-opacity='0.45'/>"
         f"<stop offset='1' stop-color='#fff3c4' stop-opacity='0'/></radialGradient></defs>",
         # ventana con luna a la derecha
         f"<rect x='1560' y='250' width='300' height='380' rx='10' fill='#0f1430' stroke='{INK}' stroke-width='{LW}'/>"]
    for x, y, r in ESTR[:14]:
        s.append(f"<circle cx='{1575 + (x % 270):.0f}' cy='{265 + (y % 350):.0f}' r='{r:.1f}' fill='#fff' opacity='{0.5 + 0.4 * math.sin(t * 2 + x):.2f}'/>")
    s.append(f"<circle cx='1760' cy='360' r='55' fill='#fff4c8' stroke='{INK}' stroke-width='6'/><circle cx='1740' cy='345' r='10' fill='#e8dca8'/>"
             f"<path d='M1710 250 L1710 630 M1560 440 L1860 440' stroke='#6b4a2a' stroke-width='14'/>"
             f"<rect x='1560' y='250' width='300' height='380' rx='10' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    # zócalo de madera
    s.append(f"<rect x='0' y='905' width='{W}' height='175' fill='#6b4326' stroke='{INK}' stroke-width='{LW}'/>"
             + "".join(f"<line x1='{x}' y1='905' x2='{x}' y2='1080' stroke='#4f301a' stroke-width='6'/>" for x in range(120, W, 240)))
    s.append(f"<ellipse cx='900' cy='590' rx='760' ry='520' fill='url(#{id_}l)'/>")
    for x, y, r, v in POLVO:
        yy = (y - t * v) % 900 + 120
        s.append(f"<circle cx='{x + 20 * math.sin(t * 0.6 + x):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fff3c4' opacity='0.35'/>")
    return "".join(s)


def mini(i, t):
    """Dibujo de cada foto del tablero (zona -90..90, -80..50)."""
    if i == 0:   # el Bloop: mar con ondas y un iceberg
        return (f"<rect x='-90' y='-80' width='180' height='130' fill='#2b7fd0'/><rect x='-90' y='-80' width='180' height='34' fill='#bfe6ff'/>"
                f"<path d='M-40 -46 L-20 -72 L10 -60 L24 -46 Z' fill='#fff' stroke='{INK}' stroke-width='4'/>"
                + "".join(f"<path d='M{-r} 0 A{r} {r} 0 0 0 {r} 0' transform='translate(0,-40)' fill='none' stroke='#fff' stroke-width='5' opacity='0.8'/>" for r in (30, 55, 80)))
    if i == 1:   # columnas hexagonales
        h = "".join(f"<path transform='translate({x},{y})' d='M-22 0 L-11 -12 L11 -12 L22 0 L11 12 L-11 12 Z' fill='#8a8f99' stroke='{INK}' stroke-width='3'/>"
                    for x, y in ((-50, -10), (-17, -22), (16, -10), (49, -22), (-34, 14), (0, 2), (34, 14), (66, 2)))
        return f"<rect x='-90' y='-80' width='180' height='130' fill='#9fd8ff'/><rect x='-90' y='-40' width='180' height='90' fill='#2f8fd6'/>{h}"
    if i == 2:   # anguila
        return (f"<rect x='-90' y='-80' width='180' height='130' fill='#2f8fd6'/>"
                f"<path d='M-70 -10 Q-40 -40 -10 -14 T50 -14 T80 -20' fill='none' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
                f"<path d='M-70 -10 Q-40 -40 -10 -14 T50 -14 T80 -20' fill='none' stroke='#8a9456' stroke-width='10' stroke-linecap='round'/>"
                f"<circle cx='-68' cy='-14' r='4' fill='#fff'/>")
    if i == 3:   # mariposa
        return f"<rect x='-90' y='-80' width='180' height='130' fill='#7fc47a'/>{mariposa(0, -14, 0.95, 0.3)}"
    # Tunguska: bola de fuego y árboles caídos
    return (f"<rect x='-90' y='-80' width='180' height='130' fill='#ffb36b'/><rect x='-90' y='10' width='180' height='40' fill='#4f7a3a'/>"
            f"<path d='M60 -70 L10 -30' stroke='#ffe08a' stroke-width='12' stroke-linecap='round'/>"
            f"<circle cx='4' cy='-26' r='16' fill='#ff5a1f' stroke='{INK}' stroke-width='4'/>"
            + "".join(f"<path d='M{x} 30 L{x + (-24 if x < 0 else 24)} 24' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>" for x in (-70, -45, -20, 25, 50, 75)))


FOTOS = [(-300, -120, -5), (0, -150, 3), (300, -120, 6), (-170, 125, 4), (170, 125, -4)]


def tablero(t, cx, cy, s, cuerda=1.0, bote=(0, 0, 0, 0, 0), brillo=None, resuelto=0.0):
    g = [f"<g transform='translate({cx},{cy}) scale({s:.3f})'>",
         f"<rect x='-520' y='-300' width='1040' height='600' rx='18' fill='#8a5a32' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='-492' y='-272' width='984' height='544' rx='6' fill='#d29a5e' stroke='{INK}' stroke-width='5'/>"]
    g += [f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#b57c45'/>" for x, y, r in CORCHO]
    orden = [0, 1, 2, 4, 3, 0]
    pts = [(FOTOS[k][0], FOTOS[k][1] - 82) for k in orden]
    tot = len(pts) - 1
    for k in range(tot):
        f = clamp(cuerda * tot - k)
        if f <= 0:
            break
        (x1, y1), (x2, y2) = pts[k], pts[k + 1]
        g.append(f"<path d='M{x1} {y1} Q{(x1 + x2) / 2:.0f} {(y1 + y2) / 2 + 40:.0f} {lerp(x1, x2, f):.0f} {lerp(y1, y2, f) + 40 * math.sin(math.pi * f) * 0.5:.0f}' fill='none' stroke='#d62828' stroke-width='6'/>")
    for i, (x, y, a) in enumerate(FOTOS):
        b = bote[i]
        sc = 1 + 0.18 * b
        g.append(f"<g transform='translate({x},{y}) rotate({a + 6 * b:.1f}) scale({sc:.3f})'>")
        if brillo is not None and i == 4 and brillo > 0:
            g.append(f"<rect x='-125' y='-115' width='250' height='230' rx='20' fill='#fff3a8' opacity='{0.35 + 0.25 * math.sin(t * 6):.2f}'/>")
        g.append(f"<rect x='-108' y='-96' width='216' height='196' rx='6' fill='#fbf8f0' stroke='{INK}' stroke-width='6'/>")
        g.append(mini(i, t))
        g.append(f"<rect x='-90' y='-80' width='180' height='130' fill='none' stroke='{INK}' stroke-width='4'/>")
        g.append(f"<circle cx='0' cy='-84' r='13' fill='#e8382f' stroke='{INK}' stroke-width='5'/><circle cx='-4' cy='-88' r='4' fill='#fff'/>")
        if resuelto > 0:
            k = clamp(resuelto * 5 - i)
            if k > 0:
                g.append(f"<g transform='translate(70,60) scale({0.6 + 0.4 * ease(k):.2f})' opacity='{k:.2f}'><circle r='38' fill='#3fbf5f' stroke='{INK}' stroke-width='6'/>"
                         f"<path d='M-18 0 L-5 14 L20 -14' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/></g>")
        g.append("</g>")
    g.append("</g>")
    return "".join(g)


# ================= capítulo 0: el gancho =================
def esc_intro(t, dur, m):
    s = [oficina(t)]
    bote = tuple(math.sin(math.pi * seg(t, m[1] + 0.3 + i * 0.35, m[1] + 0.75 + i * 0.35)) for i in range(5))
    brillo = seg(t, m[1] + 2.6, m[1] + 3.2)
    s.append(tablero(t, 830, 600, 1.0, cuerda=seg(t, 0, 2.6), bote=bote, brillo=brillo))
    entra = seg(t, 0, 1.3)
    x = lerp(1780, 1620, entra) + 20 * math.sin(t * 1.1)
    y = 700 + 22 * math.sin(t * 2.2)
    fl = fogonazo(t, [0.35, m[2] + 0.4, m[3] + 0.3])
    s.append(clic(x, y, 0.95, t, ang=-6 + 5 * math.sin(t * 1.7), flash=fl, mira=(-12, -2), guino=(m[2] + 1.4 < t < m[2] + 1.8)))
    s.append(blanco(fogonazo(t, [0.35], 0.5)))
    s.append(destellos(1130, 725, seg(t, m[1] + 2.6, m[1] + 4.0), 12, 220, "#fff6a8"))
    return "".join(s)


# ================= capítulo 1: el Bloop =================
def hidrofono(x, y, t, vib=0.0, sup=-140):
    dx = 10 * vib * math.sin(t * 40)
    return (f"<path d='M{x} {sup} L{x + dx:.0f} {y - 40}' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='{x}' cy='{sup - 4}' rx='26' ry='16' fill='#ff8a3d' stroke='{INK}' stroke-width='6'/>"
            f"<g transform='translate({x + dx:.1f},{y})'>"
            f"<rect x='-26' y='-44' width='52' height='92' rx='24' fill='#c9ced6' stroke='{INK}' stroke-width='7'/>"
            + "".join(f"<line x1='-16' y1='{-24 + i * 14}' x2='16' y2='{-24 + i * 14}' stroke='#7c848f' stroke-width='5' stroke-linecap='round'/>" for i in range(5))
            + f"<circle cx='0' cy='34' r='7' fill='{'#ff3b3b' if (t * 2) % 1 < 0.5 or vib > 0.1 else '#7a1d1d'}' stroke='{INK}' stroke-width='3'/></g>")


def monstruo(x, y, s, t, op):
    if op <= 0:
        return ""
    tent = "".join(f"<path d='M{-150 + i * 60} 60 q{30 * math.sin(t * 2 + i)} 120 {-20 + 40 * math.sin(t * 1.5 + i)} 240' fill='none' stroke='#0a2240' stroke-width='34' stroke-linecap='round'/>" for i in range(6))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>{tent}"
            f"<path d='M-200 70 Q-220 -180 0 -200 Q220 -180 200 70 Z' fill='#0a2240'/>"
            f"<circle cx='-70' cy='-40' r='26' fill='#ffe14d' opacity='0.9'/><circle cx='70' cy='-40' r='26' fill='#ffe14d' opacity='0.9'/>"
            f"<circle cx='-64' cy='-40' r='10' fill='#0a2240'/><circle cx='76' cy='-40' r='10' fill='#0a2240'/></g>")


def esc_bloop(t, dur, m):
    pan = seg(t, m[4] - 0.4, m[4] + 1.4)
    off = 620 * pan
    s = ["<defs><linearGradient id='bm' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2f8fd6'/><stop offset='1' stop-color='#082d5a'/></linearGradient>"
         "<linearGradient id='bc' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#9fd8ff'/><stop offset='1' stop-color='#eaf7ff'/></linearGradient></defs>",
         f"<g transform='translate(0,{off:.1f})'>",
         f"<rect x='0' y='-900' width='{W}' height='780' fill='url(#bc)'/>",
         f"<rect x='0' y='-140' width='{W}' height='1300' fill='url(#bm)'/>"]
    # glaciar de la Antártida (arriba, se ve al bajar la cámara)
    crack = seg(t, m[4] + 0.9, m[4] + 1.5)
    cae = seg(t, m[4] + 1.6, m[4] + 3.0)
    s.append(f"<path d='M1150 -140 L1150 -430 L1300 -470 L1500 -455 L1700 -490 L1920 -470 L1920 -140 Z' fill='#eaf6ff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M1220 -300 L1240 -180 M1400 -400 L1390 -260 M1600 -420 L1620 -230 M1800 -380 L1780 -200' stroke='#a9d8f2' stroke-width='12' stroke-linecap='round'/>")
    s.append(f"<g transform='rotate({-28 * cae:.1f},960,-130) translate(0,{90 * cae:.0f})'>"
             f"<path d='M960 -140 L975 -400 L1060 -445 L1150 -430 L1150 -140 Z' fill='#dff1ff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M1010 -360 L1020 -220 M1090 -400 L1085 -250' stroke='#a9d8f2' stroke-width='12' stroke-linecap='round'/></g>")
    if crack > 0 and cae < 0.3:
        pts = [(1150, -430), (1135, -380), (1160, -330), (1132, -270), (1158, -210), (1140, -150)]
        n = max(2, int(len(pts) * crack))
        s.append(f"<path d='M{' L'.join(f'{x} {y}' for x, y in pts[:n])}' fill='none' stroke='#1e4b7a' stroke-width='9' stroke-linejoin='round'/>")
    # superficie del mar
    ola = "".join(f"Q{60 + i * 120:.0f} {-140 + 12 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} -136 " for i in range(17))
    s.append(f"<path d='M0 -136 {ola}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    if cae > 0:
        for i in range(10):
            k = clamp((t - m[4] - 2.6) * 1.2 - i * 0.03)
            if 0 < k < 1:
                ang = math.pi * (0.15 + 0.07 * i)
                s.append(f"<circle cx='{1000 - 260 * k * math.cos(ang):.0f}' cy='{-150 - 300 * k * math.sin(ang) + 400 * k * k:.0f}' r='{14 - i % 3 * 3}' fill='#ffffff' stroke='{INK}' stroke-width='4'/>")
    # fondo marino con volcán
    s.append(f"<path d='M0 900 Q300 860 560 890 T1100 880 T1920 900 L1920 1300 L0 1300 Z' fill='#3b3550' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M140 900 L260 770 L330 770 L450 900 Z' fill='#4a3f3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<ellipse cx='295' cy='772' rx='36' ry='9' fill='#ff7a2a' stroke='{INK}' stroke-width='5'/>")
    for i in range(6):
        k = (t * 0.4 + i / 6) % 1
        s.append(f"<circle cx='{295 + 30 * math.sin(k * 6 + i):.0f}' cy='{760 - k * 300:.0f}' r='{14 + 40 * k:.0f}' fill='#2a2a33' opacity='{0.6 * (1 - k):.2f}'/>")
    for x, y, r, v in BURB:
        yy = (y - t * v) % 1000
        s.append(f"<circle cx='{x:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#d8f3ff' fill-opacity='0.25' stroke='#ffffff' stroke-width='2' opacity='0.6'/>")
    # el sonido: grandes ondas que cruzan el océano
    son = seg(t, m[2] + 0.2, m[2] + 4.5) * (1 - seg(t, m[4] - 0.6, m[4]))
    if son > 0:
        for i in range(5):
            r = ((t - m[2]) * 520 + i * 260) % 1700
            s.append(f"<circle cx='2200' cy='560' r='{r:.0f}' fill='none' stroke='#ffffff' stroke-width='14' opacity='{0.55 * son * (1 - r / 1700):.2f}'/>")
    vib = son
    s.append(hidrofono(330, 470, t, vib))
    s.append(hidrofono(1620, 520, t + 0.3, vib))
    # el monstruo imaginado
    mo = seg(t, m[3] + 0.6, m[3] + 1.4) * (1 - seg(t, m[4] - 0.6, m[4] - 0.1))
    s.append(monstruo(1150, 520 + 20 * math.sin(t * 1.3), 1.3 + 0.1 * mo, t, 0.75 * mo))
    # ondas del hielo al romperse
    s.append("".join(f"<path d='M{1000 - r:.0f} -120 A{r:.0f} {r * 0.8:.0f} 0 0 0 {1000 + r:.0f} -120' fill='none' stroke='#ffffff' stroke-width='12' opacity='{0.6 * (1 - r / 900):.2f}'/>"
                     for r in [((t - m[4] - 2.7) * 400 + i * 220) % 900 for i in range(4)] if t > m[4] + 2.7))
    # Clic: bajo el agua y luego sale volando
    cx_ = lerp(760, 520, pan) + 20 * math.sin(t * 0.9)
    cy_ = lerp(470, -320, pan) + 14 * math.sin(t * 1.6)
    s.append(clic(cx_, cy_, lerp(0.8, 0.75, pan), t, ang=5 * math.sin(t * 1.3), susto=mo, mira=(lerp(14, 16, pan), lerp(0, 4, pan)),
                  flash=fogonazo(t, [m[4] + 2.7])))
    s.append("</g>")
    return "".join(s)


# ================= capítulo 2: la Calzada del Gigante =================
def columnas(t):
    cols = []
    for c in range(24):
        for r in range(12):
            x = 470 + c * 67
            y = 520 + r * 40 + (c % 2) * 20
            alto = 60 + 70 * (0.5 + 0.5 * math.sin(c * 0.9 + r * 1.7)) + 120 * clamp((c - 3) / 10) - 30 * (r % 3 == 1)
            cols.append((y, x, max(30, alto), (c * 7 + r * 3) % 5))
    cols.sort()
    s = []
    for y, x, alto, v in cols:
        ty = y - alto
        top = ["#8a8f99", "#7d838e", "#949aa4", "#868b95", "#7a7f89"][v]
        s.append(f"<g transform='translate({x},{ty:.0f})'>"
                 f"<path d='M-45 0 L-22 20 L-22 {20 + alto + 400:.0f} L-45 {alto + 400:.0f} Z' fill='#4a4d55' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M-22 20 L22 20 L22 {20 + alto + 400:.0f} L-22 {20 + alto + 400:.0f} Z' fill='#5a5e67' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M22 20 L45 0 L45 {alto + 400:.0f} L22 {20 + alto + 400:.0f} Z' fill='#3b3e45' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M-45 0 L-22 -20 L22 -20 L45 0 L22 20 L-22 20 Z' fill='{top}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    return "".join(s), cols


def gigante(x, y, s, t, op):
    if op <= 0:
        return ""
    p = math.sin(t * 3)
    c = "#3d4f7a"
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-30 160 L{-60 + 50 * p:.0f} 420' stroke='{c}' stroke-width='60' stroke-linecap='round'/>"
            f"<path d='M30 160 L{60 - 50 * p:.0f} 420' stroke='{c}' stroke-width='60' stroke-linecap='round'/>"
            f"<path d='M-70 -40 L{-120 - 40 * p:.0f} 150' stroke='{c}' stroke-width='46' stroke-linecap='round'/>"
            f"<path d='M70 -40 L{120 + 40 * p:.0f} 150' stroke='{c}' stroke-width='46' stroke-linecap='round'/>"
            f"<path d='M-90 -60 Q0 -90 90 -60 L70 180 L-70 180 Z' fill='{c}'/>"
            f"<circle cx='0' cy='-120' r='62' fill='{c}'/>"
            f"<path d='M-50 -100 Q0 -10 50 -100 Q30 -40 0 -30 Q-30 -40 -50 -100 Z' fill='#2a3858'/>"
            f"<circle cx='-20' cy='-130' r='8' fill='#cfe0ff'/><circle cx='20' cy='-130' r='8' fill='#cfe0ff'/></g>")


def esc_calzada(t, dur, m):
    s = [cielo("#8fd3ff", "#e6f6ff", "cc"),
         f"<circle cx='1500' cy='240' r='75' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>"]
    for i, (cx, cy, sc) in enumerate([(300, 200, 1.1), (1000, 150, 0.9), (1750, 300, 0.8)]):
        dx = (cx + t * 14 * (1 + i * 0.3)) % 2300 - 300
        s.append(f"<g transform='translate({dx:.0f},{cy}) scale({sc})'><path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # mar al fondo y acantilado verde
    s.append(f"<rect x='0' y='420' width='{W}' height='660' fill='#2f8fd6'/>"
             f"<path d='M1250 430 Q1500 300 1920 330 L1920 700 L1250 700 Z' fill='#7a5a3a' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M1250 430 Q1500 300 1920 330 L1920 380 Q1500 350 1300 450 Z' fill='#5fb84a' stroke='{INK}' stroke-width='6'/>")
    # el gigante de la leyenda cruza el mar (frase 3)
    gi = seg(t, m[3] - 0.2, m[3] + 0.6) * (1 - seg(t, m[4] - 0.4, m[4] + 0.2))
    s.append(gigante(lerp(1250, 250, seg(t, m[3] - 0.2, m[4] + 0.2)), 180, 0.95, t, 0.7 * gi))
    for i in range(7):
        sx = (i * 300 + t * 30) % 2000 - 40
        s.append(f"<path d='M{sx:.0f} {470 + i * 37 % 200:.0f} q30 -12 60 0' fill='none' stroke='#bfe9ff' stroke-width='6' stroke-linecap='round' opacity='0.7'/>")
    cuerpo, cols = columnas(t)
    s.append(cuerpo)
    # espuma de las olas contra las columnas
    for i in range(5):
        k = (t * 0.5 + i / 5) % 1
        s.append(f"<path d='M{380 + i * 20} {700 + i * 70} q40 {-30 * k:.0f} 80 0 q40 {30 * k:.0f} 80 0' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='{1 - k:.2f}'/>")
    # la lava (frase 4) que se enfría y se agrieta (frase 5)
    lava = seg(t, m[4] + 0.2, m[4] + 1.2) * (1 - seg(t, m[5] + 3.0, m[5] + 4.2))
    if lava > 0:
        frio = seg(t, m[5] + 0.2, m[5] + 3.0)
        c1 = mix("#ff7a1a", "#5a5e67", frio); c2 = mix("#ffcf3a", "#7d838e", frio)
        s.append(f"<defs><linearGradient id='lv' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{c2}'/><stop offset='1' stop-color='{c1}'/></linearGradient></defs>"
                 f"<g opacity='{lava:.2f}'><path d='M420 {470} L1920 {470} L1920 1080 L420 1080 Z' fill='url(#lv)' stroke='{INK}' stroke-width='{LW}'/>")
        if frio < 0.6:
            for i in range(14):
                k = (t * 0.7 + i / 14) % 1
                bx = 520 + (i * 107) % 1350; by = 560 + (i * 61) % 420
                s.append(f"<circle cx='{bx}' cy='{by}' r='{8 + 22 * k:.0f}' fill='none' stroke='#ffe08a' stroke-width='6' opacity='{(1 - k) * (1 - frio):.2f}'/>")
        grieta = seg(t, m[5] + 0.3, m[5] + 2.2)
        for idx, (y, x, alto, v) in enumerate(cols):
            if idx / len(cols) < grieta:
                s.append(f"<path transform='translate({x},{y - alto:.0f})' d='M-45 0 L-22 -20 L22 -20 L45 0 L22 20 L-22 20 Z' fill='none' stroke='#2a1a14' stroke-width='5'/>")
        s.append(f"<rect x='420' y='470' width='1500' height='610' fill='#ff9a3d' opacity='{0.25 * (1 - frio) * (0.6 + 0.4 * math.sin(t * 5)):.2f}'/></g>")
    # Clic sobrevuela
    s.append(clic(1560 + 30 * math.sin(t * 0.8), 430 + 18 * math.sin(t * 1.9), 0.72, t, ang=-4 + 5 * math.sin(t * 1.4),
                  mira=(-14, 6), flash=fogonazo(t, [m[1] + 0.5, m[5] + 2.6]), susto=gi * 0.6))
    return "".join(s)


# ================= capítulo 3: las anguilas =================
def anguila(x, y, s, t, ang=0.0, marca=False, op=1.0):
    """Anguila europea: cuerpo largo y ondulante, plateado-oliva; cabeza a la izquierda."""
    pts = []
    for i in range(26):
        u = i / 25
        xx = u * 320
        yy = 22 * math.sin(u * 7.5 - t * 7) * (0.25 + 0.75 * u)
        pts.append((xx, yy))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    tx, ty = pts[-1]
    mx, my = pts[16]
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>",
         f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='40' stroke-linecap='round' stroke-linejoin='round'/>",
         f"<path d='{d}' fill='none' stroke='#8a9456' stroke-width='28' stroke-linecap='round' stroke-linejoin='round'/>",
         f"<path d='{d}' fill='none' stroke='#c9cfa0' stroke-width='8' stroke-linecap='round' transform='translate(0,6)'/>",
         f"<path d='M{tx - 6:.0f} {ty:.0f} l28 -16 l-4 16 l4 16 Z' fill='#6c7542' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>",
         f"<ellipse cx='-4' cy='0' rx='30' ry='21' fill='#8a9456' stroke='{INK}' stroke-width='6'/>",
         f"<circle cx='-12' cy='-6' r='8' fill='#fff' stroke='{INK}' stroke-width='3'/><circle cx='-14' cy='-6' r='4' fill='{INK}'/>",
         f"<path d='M-32 6 Q-22 12 -12 8' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>",
         f"<path d='M20 8 q12 14 24 4' fill='#6c7542' stroke='{INK}' stroke-width='4'/>"]
    if marca:
        g.append(f"<g transform='translate({mx:.0f},{my - 22:.0f})'><path d='M8 -10 L30 -46' stroke='{INK}' stroke-width='4'/>"
                 f"<rect x='-22' y='-12' width='48' height='22' rx='11' fill='#ff8a3d' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='30' cy='-46' r='5' fill='#ff3b3b' opacity='{0.5 + 0.5 * math.sin(t * 8):.2f}'/></g>")
    g.append("</g>")
    return "".join(g)


def larva(x, y, s, a, brillo):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({a:.0f}) scale({s:.2f})'>"
            f"<circle r='30' fill='#e8fbff' opacity='{0.25 * brillo:.2f}'/>"
            f"<path d='M-26 0 Q0 -14 26 0 Q0 14 -26 0 Z' fill='#e8fbff' fill-opacity='0.55' stroke='#ffffff' stroke-width='3'/>"
            f"<circle cx='-18' cy='-1' r='3' fill='{INK}'/></g>")


def satelite(x, y, s, t):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({8 * math.sin(t):.1f}) scale({s:.2f})'>"
            f"<rect x='-150' y='-24' width='100' height='48' fill='#3a6fd6' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='50' y='-24' width='100' height='48' fill='#3a6fd6' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-150 0 L-50 0 M-117 -24 L-117 24 M-83 -24 L-83 24 M50 0 L150 0 M83 -24 L83 24 M117 -24 L117 24' stroke='#9cc4ff' stroke-width='3'/>"
            f"<rect x='-50' y='-36' width='100' height='72' rx='10' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M0 36 L0 60' stroke='{INK}' stroke-width='6'/><path d='M-22 74 Q0 50 22 74 Z' fill='#e9eef5' stroke='{INK}' stroke-width='5'/></g>")


def esc_anguilas(t, dur, m):
    s = [cielo("#46a9e6", "#1d6fb3", "ma")]
    for i in range(16):
        x = (i * 173 + t * 12) % 2000 - 40; y = 280 + (i * 97) % 760
        s.append(f"<path d='M{x:.0f} {y} q25 -10 50 0 q25 10 50 0' fill='none' stroke='#8fd0ff' stroke-width='5' stroke-linecap='round' opacity='0.5'/>")
    # América (izquierda) y Europa-África (derecha)
    s.append(f"<path d='M0 200 L330 200 Q380 300 340 420 Q300 520 330 600 L380 640 Q400 700 360 760 L320 700 Q280 760 230 820 Q180 900 130 1080 L0 1080 Z' "
             f"fill='#8fd16a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M420 820 q40 -14 80 0 M540 860 q30 -10 60 2 M640 900 q24 -8 50 4' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
             f"<path d='M420 820 q40 -14 80 0 M540 860 q30 -10 60 2 M640 900 q24 -8 50 4' stroke='#8fd16a' stroke-width='6' stroke-linecap='round'/>")
    s.append(f"<path d='M1920 200 L1640 200 Q1560 260 1600 330 Q1540 380 1580 450 Q1560 520 1620 560 Q1560 600 1530 660 Q1480 760 1560 840 Q1620 900 1640 1080 L1920 1080 Z' "
             f"fill='#c9d97a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M1600 560 Q1700 545 1920 560' fill='none' stroke='#2f8fd6' stroke-width='16'/>")
    # las Azores
    for ax, ay, r in ((1230, 470, 14), (1270, 455, 10), (1300, 485, 12)):
        s.append(f"<circle cx='{ax}' cy='{ay}' r='{r}' fill='#8fd16a' stroke='{INK}' stroke-width='5'/>")
    # mar de los Sargazos: algas flotantes y remolino
    SX, SY = 700, 640
    s.append(f"<ellipse cx='{SX}' cy='{SY}' rx='280' ry='175' fill='#7fd0f0' opacity='0.35' stroke='#ffffff' stroke-width='5' stroke-dasharray='18 14' stroke-dashoffset='{-t * 30:.0f}'/>")
    for dx, dy, sc, f in SARG:
        x = SX + dx + 10 * math.sin(t * 0.6 + f); y = SY + dy * 0.9 + 6 * math.sin(t * 0.8 + f)
        s.append(f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.2f}) rotate({f * 50:.0f})'>"
                 f"<path d='M-26 0 Q-10 -18 0 0 Q10 18 26 0' fill='none' stroke='#b8862b' stroke-width='9' stroke-linecap='round'/>"
                 f"<path d='M-10 -10 Q0 -26 10 -10 Q0 -2 -10 -10 Z M-6 6 Q4 22 14 8' fill='#d9a53a' stroke='{INK}' stroke-width='3'/>"
                 f"<circle cx='16' cy='-6' r='5' fill='#e8b84a' stroke='{INK}' stroke-width='2'/></g>")
    # crías diminutas (frase 2)
    lv = seg(t, m[2] + 0.8, m[2] + 2.0)
    if lv > 0:
        for i, (dx, dy, f) in enumerate(LARVAS):
            s.append(larva(SX + dx + 12 * math.sin(t + f), SY + dy + 8 * math.sin(t * 1.3 + f), 0.9 * lv, f * 30, 0.6 + 0.4 * math.sin(t * 4 + f)))
        s.append(destellos(SX, SY, seg(t, m[2] + 0.8, m[2] + 2.4), 12, 260, "#ffffff"))
    # viaje de la anguila (frases 3-4) con estela de puntos
    ruta = [(1560, 420), (1400, 440), (1260, 500), (1080, 560), (900, 610), (740, 640)]
    p = seg(t, m[3] + 0.3, m[4] + 3.5)

    def en(u):
        u = clamp(u) * (len(ruta) - 1); i = min(int(u), len(ruta) - 2); f = u - i
        return lerp(ruta[i][0], ruta[i + 1][0], f), lerp(ruta[i][1], ruta[i + 1][1], f)
    for k in range(int(p * 40)):
        x, y = en(k / 40)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='7' fill='#ffffff' opacity='0.85'/>")
    ex, ey = en(p)
    ex += 10 * math.sin(t * 2)
    if t > m[3] - 0.2:
        sat = seg(t, m[3], m[3] + 0.8) * (1 - seg(t, m[4] - 0.5, m[4]))
        if sat > 0:
            s.append(f"<g opacity='{sat:.2f}'>{satelite(1120, 330, 0.75, t)}</g>")
            for i in range(3):
                k = (t * 1.2 + i / 3) % 1
                s.append(f"<path d='M{lerp(ex + 40, 1120, k):.0f} {lerp(ey - 50, 380, k):.0f} l14 -12' stroke='#ffe14d' stroke-width='8' stroke-linecap='round' opacity='{sat * (1 - k):.2f}'/>")
        s.append(anguila(ex, ey, 0.95, t, ang=-8 + 8 * math.sin(t * 0.7), marca=True))
    else:
        s.append(anguila(1480 + 40 * math.sin(t * 0.8), 410 + 20 * math.sin(t * 1.3), 0.95, t, ang=-10, marca=False))
    s.append(destellos(SX, SY, seg(t, m[4] + 3.2, m[4] + 4.6), 14, 300, "#fff6a8"))
    # Clic busca con su foco (frase 1)
    busca = seg(t, m[1] - 0.2, m[1] + 0.5) * (1 - seg(t, m[2] - 0.3, m[2] + 0.3))
    cx_, cy_ = 1080 + 40 * math.sin(t * 0.7), 820 + 16 * math.sin(t * 1.8)
    if busca > 0:
        fx = 900 + 300 * math.sin(t * 1.3)
        s.append(f"<path d='M{cx_ - 20:.0f} {cy_ - 20:.0f} L{fx - 120:.0f} 500 L{fx + 120:.0f} 520 Z' fill='#fff6c8' opacity='{0.35 * busca:.2f}'/>")
    s.append(clic(cx_, cy_, 0.62, t, ang=4 * math.sin(t * 1.5), mira=(-12 if busca > 0 else -10, -10 if busca > 0 else -4),
                  flash=fogonazo(t, [m[2] + 1.0, m[4] + 3.3])))
    return "".join(s)


# ================= capítulo 4: las mariposas monarca =================
def oyamel(x, base, s, cubre, t, sem=0):
    """Abeto oyamel: cónico, en pisos; `cubre` 0..1 = racimos de mariposas posadas."""
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>",
         f"<rect x='-16' y='-60' width='32' height='70' fill='#6b4326' stroke='{INK}' stroke-width='6'/>"]
    pisos = [(-60, 150, 120), (-150, 125, 115), (-235, 100, 105), (-315, 72, 95)]
    for j, (y, ancho, alto) in enumerate(pisos):
        col = ["#2f6b45", "#347650", "#3a8257", "#41905f"][j]
        g.append(f"<path d='M{-ancho} {y} Q0 {y - 18} {ancho} {y} L0 {y - alto} Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    if cubre > 0:
        r = np.random.default_rng(sem)
        n = int(70 * cubre)
        for i in range(n):
            j = r.integers(0, 4); y, ancho, alto = pisos[j]
            u = r.uniform(-0.8, 0.8); v = r.uniform(0.1, 0.8)
            px = u * ancho * (1 - v) * 0.95; py = y - v * alto * 0.9 + 6
            g.append(mariposa(px, py, 0.55, t, ang=r.uniform(-20, 20), cerrada=True))
    g.append("</g>")
    return "".join(g)


def excursionista(x, y, s, t, col, mochila="#3a8dff"):
    p = math.sin(t * 6)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-8 40 L{-18 + 12 * p:.0f} 90 M8 40 L{18 - 12 * p:.0f} 90' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
            f"<rect x='-30' y='-20' width='26' height='44' rx='8' fill='{mochila}' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='-16' y='-26' width='34' height='70' rx='14' fill='{col}' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='4' cy='-46' r='20' fill='#e6b48a' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-18 -52 Q4 -78 26 -52 Z' fill='#8a5a32' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M14 0 L{34 + 6 * p:.0f} 30' stroke='{INK}' stroke-width='10' stroke-linecap='round'/></g>")


def esc_mariposas(t, dur, m):
    s = [cielo("#7fc8ff", "#ffe6b8", "mm"),
         f"<circle cx='1600' cy='260' r='70' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>",
         f"<path d='M0 620 L300 380 L520 520 L800 330 L1100 540 L1380 360 L1700 520 L1920 420 L1920 1080 L0 1080 Z' fill='#7a9cc4' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M0 760 Q400 620 900 720 T1920 680 L1920 1080 L0 1080 Z' fill='#4f8a4a' stroke='{INK}' stroke-width='{LW}'/>"]
    # nube de mariposas en migración (desde el principio)
    mig = 1 - seg(t, m[2] - 0.5, m[2] + 0.5)
    if mig > 0:
        for i, (u, dy, sc, f) in enumerate(VUELO):
            k = (u + t * 0.09) % 1
            x = lerp(2050, -100, k); y = 330 + 160 * k + dy + 30 * math.sin(k * 9 + f)
            s.append(f"<g opacity='{mig:.2f}'>{mariposa(x, y, sc, t, f, ang=-20)}</g>")
    # bosque de oyameles; se cubre de mariposas (frase 3)
    cub = seg(t, m[3] - 0.2, m[3] + 2.2)
    for j, (x, b, sc) in enumerate([(240, 920, 1.0), (560, 880, 1.25), (900, 940, 1.1), (1260, 890, 1.3), (1620, 930, 1.05), (1850, 900, 0.9)]):
        s.append(oyamel(x, b + 4 * math.sin(t + j), sc, clamp(cub * 1.4 - j * 0.08), t, sem=j * 11))
    s.append(f"<path d='M0 1000 Q500 960 1000 990 T1920 980 L1920 1080 L0 1080 Z' fill='#3f7a3c' stroke='{INK}' stroke-width='{LW}'/>")
    # Ken y Catalina suben la montaña (frase 2)
    ex = seg(t, m[2] - 0.3, m[3] + 1.0) * (1 - seg(t, m[4] - 0.5, m[4]))
    if ex > 0:
        px = lerp(1500, 1160, seg(t, m[2] - 0.3, m[3] + 1.5))
        s.append(f"<g opacity='{min(1, ex * 2):.2f}'>{excursionista(px, 880, 0.9, t, '#e8382f')}{excursionista(px + 90, 890, 0.85, t + 0.4, '#3fbf8f', '#ffb627')}</g>")
    # ¡despegan millones! (frase 4)
    vu = seg(t, m[4] - 0.1, m[4] + 1.5)
    if vu > 0:
        for i, (x0, y0, sc, f, v) in enumerate(NUBE_M):
            k = clamp(vu * 1.5 - i / len(NUBE_M) * 0.5)
            if k <= 0:
                continue
            x = x0 + 60 * math.sin(t * v + f); y = lerp(900, y0, k) + 40 * math.sin(t * 1.3 * v + f)
            s.append(mariposa(x, y, sc, t, f, ang=15 * math.sin(t + f)))
    s.append(destellos(900, 600, seg(t, m[3] + 0.6, m[3] + 2.0), 14, 420, "#fff6a8"))
    s.append(clic(330 + 26 * math.sin(t * 0.9), 400 + 16 * math.sin(t * 1.7), 0.68, t, ang=5 * math.sin(t * 1.3), mira=(14, 6),
                  flash=fogonazo(t, [m[3] + 0.6, m[4] + 0.4]), guino=(m[4] + 1.6 < t < m[4] + 2.0)))
    return "".join(s)


# ================= capítulo 5: Tunguska =================
def pino(x, base, s, ang, pelado=False, caido=False):
    g = [f"<g transform='translate({x:.0f},{base:.0f}) rotate({ang:.1f}) scale({s:.2f})'>",
         f"<rect x='-9' y='-150' width='18' height='155' fill='#6b4326' stroke='{INK}' stroke-width='5'/>"]
    if caido and not pelado:
        g.append(f"<path d='M0 -70 l-24 -16 M0 -100 l22 -14 M0 -130 l-18 -12' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
                 f"<circle cx='-6' cy='-160' r='26' fill='#4f7a3a' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='14' cy='-140' r='20' fill='#5a8a44' stroke='{INK}' stroke-width='5'/>")
    elif not pelado:
        g.append(f"<path d='M-52 -40 L0 -110 L52 -40 Z M-44 -85 L0 -150 L44 -85 Z M-34 -125 L0 -185 L34 -125 Z' fill='#2f6b45' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M0 -60 l-20 -14 M0 -95 l18 -12 M0 -125 l-14 -10' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def roca(x, y, s, t, calor):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({t * 90:.0f}) scale({s:.2f})'>"
            f"<circle r='80' fill='#ff8a3d' opacity='{0.45 * calor:.2f}'/>"
            f"<path d='M-40 -20 Q-30 -48 0 -44 Q38 -42 44 -8 Q48 30 10 40 Q-30 44 -44 18 Z' fill='{mix('#8a8378', '#ff6a2a', calor)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<circle cx='-10' cy='-14' r='9' fill='{mix('#6d675e', '#c8401a', calor)}'/><circle cx='18' cy='14' r='7' fill='{mix('#6d675e', '#c8401a', calor)}'/></g>")


def esc_tunguska(t, dur, m):
    te = m[1] + 1.6     # explosión
    fl = clamp(1 - (t - te) / 1.2) if t >= te else 0.0
    temb = 14 * math.sin(t * 50) * clamp(1 - (t - te) / 1.5) if t >= te else 0
    s = [cielo(mix("#ffcf9a", "#ff9a5a", fl), mix("#fff1d6", "#ffd9a0", fl), "ct"),
         f"<circle cx='300' cy='300' r='70' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>",
         f"<g transform='translate({temb:.1f},{temb * 0.4:.1f})'>",
         f"<path d='M0 600 Q300 540 700 580 T1400 560 T1920 590 L1920 1080 L0 1080 Z' fill='#93a86a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<path d='M0 700 Q500 660 960 690 T1920 690 L1920 1080 L0 1080 Z' fill='#6e8f4c' stroke='{INK}' stroke-width='{LW}'/>"]
    # ciénaga en el centro (no hay cráter)
    s.append(f"<ellipse cx='960' cy='820' rx='170' ry='38' fill='#5a6b3a' stroke='{INK}' stroke-width='6'/>"
             f"<ellipse cx='930' cy='815' rx='60' ry='12' fill='#7fb0c9' opacity='0.8'/><ellipse cx='1010' cy='828' rx='40' ry='9' fill='#7fb0c9' opacity='0.8'/>")
    # bosque: los árboles caen hacia fuera desde el centro
    for x, fila, sc in ARBOLES_T:
        base = [640, 740, 880][fila]
        dx = x - 960
        if abs(dx) < 45 and fila == 2:
            continue
        d = abs(dx) + fila * 60
        caida = seg(t, te + 0.15 + d / 2600, te + 0.45 + d / 2600)
        ang = (88 if dx > 0 else -88) * caida
        sc2 = sc * [0.55, 0.75, 1.0][fila]
        s.append(pino(x, base, sc2, ang, pelado=(abs(dx) < 110 and caida > 0.5), caido=caida > 0.35))
    # cráter imaginado que no aparece (frase 3)
    cr = seg(t, m[3] + 0.8, m[3] + 1.4) * (1 - seg(t, m[4] - 0.3, m[4] + 0.2))
    if cr > 0:
        s.append(f"<g opacity='{cr:.2f}'><ellipse cx='960' cy='820' rx='230' ry='60' fill='none' stroke='#ffffff' stroke-width='10' stroke-dasharray='26 18'/>"
                 f"<path d='M900 770 L1020 870 M1020 770 L900 870' stroke='#e8382f' stroke-width='22' stroke-linecap='round'/></g>")
    s.append("</g>")
    # bola de fuego (frase 1) y explosión
    if m[1] - 0.2 < t < te + 0.1:
        k = seg(t, m[1] - 0.2, te)
        bx, by = lerp(2000, 960, k), lerp(60, 420, k)
        s.append(f"<path d='M{bx:.0f} {by:.0f} L{bx + 360:.0f} {by - 130:.0f}' stroke='#ffe08a' stroke-width='46' stroke-linecap='round' opacity='0.7'/>"
                 f"<path d='M{bx:.0f} {by:.0f} L{bx + 240:.0f} {by - 86:.0f}' stroke='#fff6c8' stroke-width='22' stroke-linecap='round'/>")
        s.append(roca(bx, by, 0.9, t, 1.0))
    if t >= te:
        ex = seg(t, te, te + 2.2)
        s.append(f"<circle cx='960' cy='420' r='{60 + 340 * ex:.0f}' fill='#ffb23f' opacity='{0.85 * (1 - ex):.2f}'/>"
                 f"<circle cx='960' cy='420' r='{40 + 200 * ex:.0f}' fill='#fff3b0' opacity='{0.9 * (1 - ex):.2f}'/>")
        s.append(anillos(960, 760, seg(t, te + 0.1, te + 2.0), "#ffffff", 60, 1100, 0.18))
        s.append(destellos(960, 420, seg(t, te, te + 1.4), 16, 420, "#fff6a8"))
    # repetición (frase 4): la roca estalla en el aire, a kilómetros del suelo
    rp = seg(t, m[4] - 0.2, m[4] + 2.0)
    if rp > 0 and t < m[4] + 4.5:
        if rp < 1:
            s.append(roca(lerp(1500, 960, rp), lerp(200, 430, rp), 0.7, t, rp))
        else:
            k = seg(t, m[4] + 2.0, m[4] + 3.2)
            s.append(destellos(960, 430, k, 14, 300, "#ffb23f"))
            s.append(f"<circle cx='960' cy='430' r='{40 + 140 * k:.0f}' fill='#ffd060' opacity='{0.8 * (1 - k):.2f}'/>")
        op = seg(t, m[4] + 2.0, m[4] + 2.6) * (1 - seg(t, m[4] + 3.8, m[4] + 4.5))
        s.append(f"<g opacity='{op:.2f}'><path d='M960 470 L960 780' stroke='#ffffff' stroke-width='9' stroke-dasharray='22 14'/>"
                 f"<path d='M940 495 L960 465 L980 495 M940 755 L960 785 L980 755' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round'/></g>")
    # onda expansiva (frase 5)
    s.append(anillos(960, 760, seg(t, m[5], m[5] + 2.4), "#ffffff", 60, 1100, 0.18))
    s.append(blanco(fl))
    s.append(clic(lerp(1500, 1640, seg(t, m[3], m[3] + 1.5)) + 20 * math.sin(t * 0.9), 360 + 16 * math.sin(t * 1.7), 0.7, t,
                  ang=4 * math.sin(t * 1.4) + (temb * 0.8), mira=(-14, 8 if t > m[3] else -6), susto=fl * 1.5,
                  flash=fogonazo(t, [m[2] + 0.5, m[3] + 1.0])))
    return "".join(s)


# ================= despedida =================
def esc_final(t, dur, m):
    s = [oficina(t, "fo")]
    s.append(tablero(t, 470, 600, 0.7, cuerda=1.0, resuelto=seg(t, 0.4, 3.0)))
    s.append(clic(1560 + 20 * math.sin(t * 1.1), 775 + 14 * math.sin(t * 2), 0.62, t, ang=6 * math.sin(t * 1.6),
                  guino=(m[2] + 0.4 < t < m[2] + 0.8), mira=(-10, -12), flash=fogonazo(t, [0.6, m[3] + 0.4])))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,520) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='520' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, 520, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, 520, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(1000, 535, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, 540, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic_ = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic_))
    s.append(destellos(1180, 520, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Qué rugió bajo el mar?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Qué rugió bajo el mar tan fuerte que se oyó a más de tres mil kilómetros?",
                "Hoy resolvemos cinco misterios… y el último te dejará sin palabras.",
                "Investigamos con Clic, nuestra cámara voladora detective.",
                "¡Suscríbete, y que empiece la investigación!"]},
    {"titulo": "1. El sonido del monstruo", "escena": esc_bloop, "tarjeta": "CAPÍTULO 1 · EL SONIDO DEL MONSTRUO",
     "frases": ["Primer caso: el océano Pacífico, en mil novecientos noventa y siete.",
                "Bajo el agua, unos micrófonos escuchaban los volcanes submarinos.",
                "De repente captaron un sonido enorme: lo oyeron micrófonos separados por más de tres mil kilómetros.",
                "Lo llamaron el Bloop. ¿Una ballena? ¿Un monstruo marino?",
                "Años después se resolvió el misterio: era un iceberg gigante que se rompía en la Antártida.",
                "Al romperse, el hielo hace temblar el agua: ¡un terremoto de hielo!"],
     "grandes": {2: "+3.000 km", 4: "¡UN ICEBERG!"}},
    {"titulo": "2. La calzada del gigante", "escena": esc_calzada, "tarjeta": "CAPÍTULO 2 · LA CALZADA DEL GIGANTE",
     "frases": ["Segundo caso: la costa de Irlanda del Norte.",
                "Junto al mar hay unas cuarenta mil columnas de piedra, encajadas como un panal.",
                "Muchas tienen seis lados. ¡Parecen hechas a mano!",
                "Cuenta la leyenda que las puso un gigante, para cruzar el mar hasta Escocia.",
                "Pero la verdad es aún más asombrosa: hace unos sesenta millones de años, aquí había un lago de lava.",
                "Al enfriarse, la lava se encogió y se fue agrietando en columnas, como el barro cuando se seca."],
     "grandes": {1: "40.000", 4: "¡LAVA!"}},
    {"titulo": "3. ¿Dónde nacen las anguilas?", "escena": esc_anguilas, "tarjeta": "CAPÍTULO 3 · EL SECRETO DE LAS ANGUILAS",
     "frases": ["El tercer caso tardó más de dos mil años en resolverse.",
                "En la antigua Grecia, Aristóteles ya se preguntaba dónde nacían las anguilas: nadie encontraba sus huevos.",
                "Hace unos cien años, un científico halló sus crías más diminutas muy lejos: en el mar de los Sargazos.",
                "Y en dos mil veintidós, por fin, siguieron con satélites a anguilas adultas hasta allí.",
                "Las anguilas de Europa nadan hasta diez mil kilómetros… ¡solo para poner sus huevos!",
                "Pero el siguiente caso tiene millones de alas…"],
     "grandes": {4: "10.000 km"}},
    {"titulo": "4. El escondite de las mariposas", "escena": esc_mariposas, "tarjeta": "CAPÍTULO 4 · EL ESCONDITE DE LAS MARIPOSAS",
     "frases": ["Cada otoño, millones de mariposas monarca vuelan hacia el sur desde Canadá y Estados Unidos.",
                "Algunas recorren casi cinco mil kilómetros. ¿Pero adónde iban? Durante mucho tiempo, nadie lo sabía.",
                "Hasta que en enero de mil novecientos setenta y cinco, Ken y Catalina Brugger subieron a unas montañas de México.",
                "Y allí estaban: bosques de abetos cubiertos de mariposas. ¡Los árboles se veían naranjas!",
                "Millones y millones de mariposas, juntitas para pasar el invierno.",
                "Pero el último caso es el más increíble de todos… algo cayó del cielo."],
     "grandes": {1: "5.000 km", 4: "¡MILLONES!"}},
    {"titulo": "5. La explosión de Tunguska", "escena": esc_tunguska, "tarjeta": "CAPÍTULO 5 · EL MISTERIO DE TUNGUSKA",
     "frases": ["Último caso: Siberia, el treinta de junio de mil novecientos ocho.",
                "Una bola de fuego cruzó el cielo y… ¡BUM! Una explosión enorme sacudió el bosque.",
                "Tumbó unos ochenta millones de árboles, en más de dos mil kilómetros cuadrados.",
                "Años después, los científicos llegaron buscando un cráter… pero no había ningún agujero.",
                "La solución: una roca del espacio, más grande que un edificio, estalló en el aire antes de tocar el suelo.",
                "Su onda de choque tumbó los árboles como fichas de dominó, todos hacia fuera."],
     "grandes": {2: "80 MILLONES", 3: "¡SIN CRÁTER!"}},
    {"titulo": "Suscríbete para más misterios", "escena": esc_final,
     "frases": ["Y así se cierra nuestro expediente de hoy: cinco misterios, ¡cinco casos resueltos!",
                "Si te ha gustado investigar con nosotros, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ninguna aventura: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
