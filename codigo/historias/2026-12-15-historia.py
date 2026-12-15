"""Episodio "Viaje bajo el hielo de la Antártida" con Termín, un termo volador original.

Datos (verificados el 15-12-2026):
- Los peces de hielo (familia Channichthyidae, 16 especies, océano Antártico, agua de -1,8 a 1,5 °C) son
  los únicos vertebrados sin glóbulos rojos ni hemoglobina: su sangre es transparente; tienen el corazón
  y los vasos más grandes y mucho volumen de sangre (AMNH «Cold-blooded and Clear-blooded» 2015;
  Scientific American, F. Jabr, «How the Antarctic Icefish Lost Its Red Blood Cells But Survived Anyway»).
- El hielo de glaciar se ve azul porque el hielo absorbe la parte roja de la luz y deja pasar y dispersa
  la azul; cuanto más largo es el camino de la luz por el hielo, más azul se ve (USGS «Why is glacier ice
  blue?»; WHOI «Why is glacier ice blue?»).
- Beyond EPICA - Oldest Ice (Little Dome C, Antártida): en enero de 2025 sacaron un testigo de hielo de
  2.800 m hasta la roca, con hielo de más de 1,2 millones de años; sus burbujas guardan aire antiguo con
  gases de efecto invernadero; hasta 13.000 años en un metro (Universidad de Copenhague 09-01-2025;
  PBS NewsHour/AP 09-01-2025). Homo sapiens tiene unos 300.000 años.
- El lago Vostok está bajo unos 4 km de hielo, mide unos 240 km de largo y 50 de ancho (como el lago
  Ontario), está aislado desde hace al menos 15 millones de años y sigue líquido por la presión del hielo
  (que baja el punto de congelación) y el calor geotérmico; está a unos -3 °C; se perforó hasta él en 2012
  (Live Science «What is Lake Vostok?» y «Lake Vostok: the 15 million-year-old lake»).
- Brinicle («dedo helado de la muerte»): al formarse el hielo marino expulsa la sal; la salmuera, más
  fría y densa, se hunde y congela el agua que toca formando un tubo hueco de hielo que crece hacia el
  fondo en cuestión de horas; al llegar al fondo congela erizos y estrellas de mar; se filmó por primera
  vez en 2011 (BBC Frozen Planet) (Discover Wildlife «Discover the finger of death» 2026; IFLScience 2024).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-15-historia"
TITULO = "Viaje bajo el hielo de la Antártida"
VOZ = "em_santa"
VELOCIDAD = 0.94
MUSICA = 57

W, H = 1920, 1080
rng = np.random.default_rng(1215)
NIEVE = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 7), rng.uniform(30, 70)) for _ in range(70)]
PART = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5), rng.uniform(8, 25)) for _ in range(60)]


# ================= piezas comunes =================
def cielo(top, bot, nombre="cielo"):
    return (f"<defs><linearGradient id='{nombre}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{nombre})'/>")


def nieve(t, op=0.9, hasta=H):
    s = []
    for x, y, r, v in NIEVE:
        yy = (y + t * v) % H
        if yy > hasta:
            continue
        s.append(f"<circle cx='{x + 20 * math.sin(t * 0.8 + x):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#ffffff' opacity='{op:.2f}'/>")
    return "".join(s)


def particulas(t, op=0.35):
    """Motitas flotando en el agua."""
    s = []
    for x, y, r, v in PART:
        yy = (y + t * v) % H
        s.append(f"<circle cx='{x + 12 * math.sin(t * 0.5 + x):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#e8f6ff' opacity='{op:.2f}'/>")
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


def copo(x, y, s, op=1.0, col="#ffffff"):
    brazos = "".join(f"<g transform='rotate({a})'><line x1='0' y1='0' x2='0' y2='-22' stroke='{col}' stroke-width='5' stroke-linecap='round'/>"
                     f"<path d='M-7 -14 L0 -8 L7 -14' fill='none' stroke='{col}' stroke-width='4' stroke-linecap='round'/></g>" for a in range(0, 360, 60))
    return f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>{brazos}</g>"


def termin(x, y, s, t, ang=0.0, boca="sonrisa", mira=(0, 0), vapor=True, guino=False, tiembla=0.0, luz=0.0):
    """Termín: termo rojo volador con tapa plateada, hélice encima, asa y ojos grandes."""
    x += tiembla * 4 * math.sin(t * 60)
    parp = 0.1 if (t % 3.9) < 0.13 or guino else 1.0
    hel = abs(math.sin(t * 16))
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if luz > 0.01:
        g.append("<defs><linearGradient id='haz' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.8'/>"
                 "<stop offset='1' stop-color='#fff6c8' stop-opacity='0'/></linearGradient></defs>"
                 f"<path d='M70 70 L620 -120 L620 280 Z' fill='url(#haz)' opacity='{luz:.2f}'/>")
    if vapor:
        for i in range(3):
            k = ((t * 0.6 + i / 3) % 1)
            g.append(f"<circle cx='{-30 + 18 * math.sin(t * 2 + i * 2) - k * 40:.0f}' cy='{-150 - k * 120:.0f}' r='{10 + k * 22:.0f}' "
                     f"fill='#ffffff' opacity='{0.7 * (1 - k):.2f}'/>")
    # hélice
    g.append(f"<rect x='-7' y='-196' width='14' height='40' rx='5' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='0' cy='-198' rx='{12 + 80 * hel:.0f}' ry='13' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-198' r='9' fill='{INK}'/>")
    # asa
    g.append(f"<path d='M76 -50 Q132 -48 130 10 Q128 66 76 66' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>")
    g.append(f"<path d='M76 -50 Q132 -48 130 10 Q128 66 76 66' fill='none' stroke='#c9ced6' stroke-width='12' stroke-linecap='round'/>")
    # tapa (taza plateada)
    g.append(f"<path d='M-60 -100 L-52 -160 Q0 -170 52 -160 L60 -100 Z' fill='#d6dbe2' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for rx in (-30, -10, 10, 30):
        g.append(f"<line x1='{rx}' y1='-152' x2='{rx * 1.1:.0f}' y2='-108' stroke='#9aa3ad' stroke-width='5'/>")
    g.append(f"<rect x='-74' y='-108' width='148' height='22' rx='8' fill='#9aa3ad' stroke='{INK}' stroke-width='7'/>")
    # cuerpo
    g.append(f"<rect x='-80' y='-90' width='160' height='220' rx='44' fill='#e8453c' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-56 -70 Q-64 0 -56 100' fill='none' stroke='#ff8a7a' stroke-width='12' stroke-linecap='round' opacity='0.8'/>")
    g.append(f"<rect x='-80' y='46' width='160' height='40' fill='#fff3e0' stroke='{INK}' stroke-width='7'/>")
    g.append(copo(0, 66, 0.62, 1.0, "#5ab4e8"))
    g.append(f"<path d='M-80 104 L80 104' stroke='{INK}' stroke-width='6'/>")
    # cara
    dx, dy = mira
    for ex in (-32, 32):
        g.append(f"<g transform='translate({ex},-34) scale(1,{parp})'><ellipse rx='25' ry='29' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{dx * 9:.0f}' cy='{dy * 9 + 2:.0f}' r='13' fill='#1e2a38'/><circle cx='{dx * 9 - 5:.0f}' cy='{dy * 9 - 5:.0f}' r='5' fill='#fff'/></g>")
    g.append("<circle cx='-56' cy='4' r='12' fill='#ff9aa8' opacity='0.8'/><circle cx='56' cy='4' r='12' fill='#ff9aa8' opacity='0.8'/>")
    if boca == "o":
        g.append(f"<ellipse cx='0' cy='14' rx='13' ry='17' fill='#7a1f1a' stroke='{INK}' stroke-width='6'/>")
    elif boca == "tirita":
        g.append(f"<path d='M-20 12 l8 -6 l8 6 l8 -6 l8 6' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-20 6 Q0 28 20 6' fill='#7a1f1a' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def iceberg(x, y, s, t, fase=0.0, col="#f4fbff", sombra="#bfe3f7"):
    yy = y + 6 * math.sin(t * 1.2 + fase)
    return (f"<g transform='translate({x:.0f},{yy:.0f}) scale({s:.2f})'>"
            f"<path d='M-160 0 L-120 -90 L-60 -120 L-10 -200 L50 -130 L110 -150 L170 0 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-10 -200 L50 -130 L20 0 L-30 0 Z' fill='{sombra}' opacity='0.8'/>"
            f"<path d='M110 -150 L170 0 L120 0 Z' fill='{sombra}' opacity='0.8'/>"
            f"<path d='M-160 0 L170 0 L120 60 L-120 50 Z' fill='#8fc9ea' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.55'/></g>")


def pinguino(x, y, s, t, fase=0.0):
    b = 4 * math.sin(t * 5 + fase)
    parp = 0.1 if ((t + fase) % 3.1) < 0.12 else 1
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f}) rotate({b:.1f})'>"
            f"<ellipse cx='0' cy='-60' rx='42' ry='62' fill='#22252e' stroke='{INK}' stroke-width='7'/>"
            f"<ellipse cx='4' cy='-48' rx='28' ry='46' fill='#fdfbf4'/>"
            f"<circle cx='0' cy='-122' r='28' fill='#22252e' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M14 -132 Q30 -112 18 -96 Q6 -108 10 -126 Z' fill='#ffb020'/>"
            f"<g transform='translate(10,-128) scale(1,{parp})'><circle r='6' fill='#fff'/><circle cx='1' r='3' fill='{INK}'/></g>"
            f"<path d='M24 -120 L44 -114 L24 -110 Z' fill='#e8a030' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<path d='M-40 -80 Q-58 -40 -44 -14' fill='none' stroke='#22252e' stroke-width='16' stroke-linecap='round'/>"
            f"<ellipse cx='-14' cy='2' rx='16' ry='7' fill='#e8a030' stroke='{INK}' stroke-width='4'/>"
            f"<ellipse cx='18' cy='2' rx='16' ry='7' fill='#e8a030' stroke='{INK}' stroke-width='4'/></g>")


def estrella_mar(x, y, s, t, hielo=0.0, col="#ff7a3d"):
    c = mix(col, "#d8eef8", 0.6 * hielo)
    brazos = []
    for i in range(5):
        a = math.radians(i * 72 - 90 + (1 - hielo) * 4 * math.sin(t * 1.5 + i))
        a1, a2 = a - 0.32, a + 0.32
        brazos.append(f"L{62 * math.cos(a):.0f} {62 * math.sin(a) * 0.55:.0f} L{22 * math.cos(a2):.0f} {22 * math.sin(a2) * 0.55:.0f}")
    a0 = math.radians(-90 - 72 * 0.5)
    d = f"M{22 * math.cos(a0):.0f} {22 * math.sin(a0) * 0.55:.0f} " + " ".join(brazos) + " Z"
    s_ = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>",
          f"<path d='{d}' fill='{c}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"]
    for i in range(5):
        a = math.radians(i * 72 - 90)
        s_.append(f"<circle cx='{34 * math.cos(a):.0f}' cy='{34 * math.sin(a) * 0.55:.0f}' r='4' fill='{mix('#ffd0a8', '#ffffff', hielo)}'/>")
    if hielo > 0:
        s_.append(f"<ellipse cx='0' cy='-8' rx='80' ry='42' fill='#cfeeff' fill-opacity='{0.55 * hielo:.2f}' stroke='#ffffff' stroke-width='5' opacity='{hielo:.2f}'/>")
    s_.append("</g>")
    return "".join(s_)


def erizo(x, y, s, t, hielo=0.0):
    c = mix("#8a3fb8", "#d8eef8", 0.6 * hielo)
    sp = "".join(f"<line x1='0' y1='-10' x2='{60 * math.cos(math.radians(a)):.0f}' y2='{-10 + 60 * math.sin(math.radians(a)):.0f}' stroke='{mix('#5a1f80', '#ffffff', hielo * 0.5)}' stroke-width='5' stroke-linecap='round' "
                 f"transform='rotate({(1 - hielo) * 3 * math.sin(t * 3 + a):.1f})'/>" for a in range(-180, 1, 20))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>{sp}"
            f"<path d='M-38 0 Q-38 -46 0 -46 Q38 -46 38 0 Z' fill='{c}' stroke='{INK}' stroke-width='7'/>"
            + (f"<ellipse cx='0' cy='-22' rx='78' ry='52' fill='#cfeeff' fill-opacity='{0.5 * hielo:.2f}' stroke='#ffffff' stroke-width='5' opacity='{hielo:.2f}'/>" if hielo > 0 else "")
            + "</g>")


def brinicle(x, top, fondo, k, t, ancho=46):
    """Tubo de hielo que baja desde el hielo marino. k: 0 -> nada, 1 -> llega al fondo."""
    if k <= 0:
        return ""
    yb = lerp(top, fondo, k)
    w0, w1 = ancho * 1.5, ancho * 0.55
    ond = lambda yy, sgn: x + sgn * lerp(w0, w1, (yy - top) / max(1, fondo - top)) + 5 * math.sin(yy * 0.05 + sgn)
    izq = " ".join(f"L{ond(yy, -1):.0f} {yy:.0f}" for yy in np.linspace(top, yb, 14))
    der = " ".join(f"L{ond(yy, 1):.0f} {yy:.0f}" for yy in np.linspace(yb, top, 14))
    s = [f"<path d='M{x - w0:.0f} {top} {izq} Q{x:.0f} {yb + 26:.0f} {ond(yb, 1):.0f} {yb:.0f} {der} Z' fill='#e4f6ff' fill-opacity='0.9' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"]
    s.append(f"<path d='M{x - 8:.0f} {top} L{x - 6:.0f} {yb - 10:.0f}' stroke='#9ed6f2' stroke-width='10' stroke-linecap='round' opacity='0.9'/>")
    # salmuera bajando dentro del tubo
    for i in range(6):
        kk = (t * 0.7 + i / 6) % 1
        yy = top + kk * (yb - top)
        s.append(f"<circle cx='{x - 6 + 4 * math.sin(t * 4 + i):.0f}' cy='{yy:.0f}' r='6' fill='#ffffff' opacity='{0.9 * (1 - kk * 0.5):.2f}'/>")
    # escarcha en los bordes
    for i in range(8):
        yy = top + (i + 0.5) / 8 * (yb - top)
        sgn = -1 if i % 2 else 1
        xx = ond(yy, sgn)
        s.append(f"<path d='M{xx:.0f} {yy:.0f} l{sgn * 16} -8 M{xx:.0f} {yy:.0f} l{sgn * 18} 6' stroke='#ffffff' stroke-width='4' stroke-linecap='round'/>")
    return "".join(s)


def techo_hielo(t, y=230, col="#eaf7ff"):
    pts = " ".join(f"L{x} {y + (28 if (x // 120) % 2 else 6) + 6 * math.sin(x * 0.03):.0f}" for x in range(0, 1981, 60))
    return (f"<path d='M0 0 L1920 0 L1920 {y} {pts.replace('L0 ', 'L0 ', 1)} L0 {y} Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M0 {y - 40} L1920 {y - 40}' stroke='#bfe3f7' stroke-width='10' opacity='0.8'/>")


def suelo_fondo(y=880, col="#4a4d63"):
    return (f"<path d='M0 {y} Q240 {y - 30} 480 {y - 5} T960 {y - 10} T1440 {y + 5} T1920 {y - 8} L1920 1080 L0 1080 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M0 {y + 90} Q300 {y + 60} 640 {y + 85} T1280 {y + 75} T1920 {y + 90} L1920 1080 L0 1080 Z' fill='{mix(col, '#000000', 0.25)}'/>")


def agua_fria(t, top="#2f8fc0", bot="#0b2e55", nombre="agf"):
    return cielo(top, bot, nombre) + particulas(t)


# ================= capítulo 0: gancho =================
def esc_intro(t, dur, m):
    s = [cielo("#7fcfff", "#e6f7ff", "cielo0")]
    s.append(f"<circle cx='620' cy='300' r='150' fill='#fff8c8' opacity='0.5'/><circle cx='620' cy='300' r='70' fill='#ffe98a' stroke='{INK}' stroke-width='{LW}'/>")
    # montañas heladas al fondo
    s.append(f"<path d='M0 520 L180 330 L320 440 L520 260 L700 470 L860 380 L1000 520 Z' fill='#ffffff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M520 260 L600 520 L470 520 Z M180 330 L230 520 L150 520 Z' fill='#cbe8f8'/>")
    s.append(iceberg(1650, 515, 0.8, t, 1.0))
    # mar (corte: arriba el aire, abajo el agua)
    s.append(f"<defs><linearGradient id='mar0' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2c8fc4'/><stop offset='1' stop-color='#071f3d'/></linearGradient></defs>"
             f"<rect x='0' y='520' width='{W}' height='560' fill='url(#mar0)'/>")
    for x, y, r, v in PART[:30]:
        yy = 560 + (y + t * v) % 500
        s.append(f"<circle cx='{x:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#e8f6ff' opacity='0.3'/>")
    s.append(f"<path d='M0 520 L1920 520' stroke='{INK}' stroke-width='{LW}'/>")
    # placa de hielo marino flotando, con su parte sumergida
    s.append(f"<path d='M640 505 L1460 505 L1440 560 L660 560 Z' fill='#f4fbff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M660 560 L1440 560 L1420 610 L700 605 Z' fill='#bfe3f7' stroke='{INK}' stroke-width='7' stroke-linejoin='round' opacity='0.9'/>")
    s.append(pinguino(760, 508, 0.55, t, 0.3))
    s.append(pinguino(840, 508, 0.5, t, 1.7))
    # fondo marino con estrellas de mar y erizos
    s.append(suelo_fondo(930, "#3c4058"))
    k = 0.4 + 0.6 * clamp(t / (dur - 1.5))
    fondo = 930
    llega = clamp((k - 0.97) / 0.03)
    s.append(estrella_mar(980, 948, 0.9, t, seg(t, dur - 2.5, dur - 1.2)))
    s.append(erizo(1150, 950, 0.75, t, seg(t, dur - 2.2, dur - 0.9)))
    s.append(estrella_mar(1320, 955, 0.75, t, 0.0, "#ffb02e"))
    s.append(brinicle(1060, 606, fondo - 10, k, t, 40))
    if llega > 0:
        s.append(f"<ellipse cx='1060' cy='{fondo - 6}' rx='{220 * llega:.0f}' ry='22' fill='#e4f6ff' opacity='0.85' stroke='#ffffff' stroke-width='4'/>")
    # Termín llega volando desde el fotograma 0
    ent = seg(t, 0, 2.2)
    tx = lerp(1760, 1300, ent) + 15 * math.sin(t * 1.3)
    ty = lerp(260, 360, ent) + 14 * math.sin(t * 2.4)
    mira = (-0.6, 0.8) if t > m[0] + 1.0 else (-1, 0)
    s.append(termin(tx, ty, 0.62, t, ang=-8 * (1 - ent) + 4 * math.sin(t * 1.8), mira=mira,
                    boca="o" if t < m[1] else "sonrisa", guino=(m[2] - 0.6 < t < m[2] - 0.25)))
    s.append(nieve(t, 0.85, 520))
    return "".join(s)


# ================= capítulo 1: pez de hielo =================
def pez_hielo(x, y, s, t, ver=0.0, latido=0.0, corazon=1.0):
    """Pez de hielo antártico: cuerpo largo, pálido y casi translúcido, hocico largo y plano tipo pico de pato,
    ojo grande, dos aletas dorsales y grandes aletas pectorales. ver: se ve el corazón y la sangre transparente."""
    c = 14 * math.sin(t * 3)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    g.append(f"<path d='M-300 0 L-390 {-62 + c:.0f} Q-372 {c * 0.3:.0f} -390 {62 + c:.0f} Z' fill='#dfe9ee' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-150 -58 Q-110 -150 -40 -70 Z' fill='#c9d8e0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-30 -66 Q40 -125 150 -60 Z' fill='#c9d8e0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-230 40 Q-120 100 0 56 Z' fill='#c9d8e0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cuerpo + hocico largo y plano
    g.append(f"<path d='M-310 0 Q-260 -70 -60 -72 Q120 -74 190 -40 L390 -22 Q410 -10 392 4 L200 30 Q120 68 -60 70 Q-260 66 -310 0 Z' "
             f"fill='#eef4f6' fill-opacity='0.92' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M200 30 L392 4' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M190 -40 Q210 0 200 30' fill='none' stroke='#b9cbd4' stroke-width='7'/>")
    for i in range(6):
        g.append(f"<path d='M{-250 + i * 70} -30 q20 30 0 60' fill='none' stroke='#c5d5dd' stroke-width='5' opacity='0.8'/>")
    # interior visible: vasos y corazón (sangre transparente, casi sin color)
    if ver > 0:
        g.append(f"<g opacity='{ver:.2f}'>")
        g.append(f"<path d='M120 20 Q0 10 -120 18 Q-220 22 -290 6' fill='none' stroke='#ffffff' stroke-width='11' stroke-linecap='round'/>")
        g.append(f"<path d='M120 20 Q0 10 -120 18 Q-220 22 -290 6' fill='none' stroke='#cfe8f2' stroke-width='5' stroke-linecap='round' stroke-dasharray='10 14' stroke-dashoffset='{-t * 80:.0f}'/>")
        g.append(f"<path d='M120 20 Q160 -10 210 -20' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round'/>")
        hs = corazon * (1 + 0.12 * latido)
        g.append(f"<g transform='translate(130,26) scale({hs:.2f})'><path d='M0 22 C-40 -4 -30 -36 0 -18 C30 -36 40 -4 0 22 Z' fill='#f3d6dc' stroke='{INK}' stroke-width='5'/></g>")
        g.append("</g>")
    # aleta pectoral grande (en abanico)
    g.append(f"<path d='M90 20 Q20 {90 + c * 0.6:.0f} -60 {100 + c * 0.6:.0f} Q10 60 60 18 Z' fill='#d3e1e8' fill-opacity='0.9' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    parp = 0.12 if (t % 3.4) < 0.12 else 1
    g.append(f"<g transform='translate(232,-26) scale(1,{parp})'><circle r='26' fill='#fff' stroke='{INK}' stroke-width='6'/><circle cx='6' cy='2' r='14' fill='#1e2a38'/><circle cx='1' cy='-4' r='5' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def pez_rojo(x, y, s, t):
    c = 16 * math.sin(t * 8)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"
            f"<path d='M-70 0 L-120 {-40 + c:.0f} L-112 0 L-120 {40 + c:.0f} Z' fill='#b8322a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='0' rx='80' ry='42' fill='#e8503f' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='45' cy='-10' r='12' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='49' cy='-10' r='6' fill='{INK}'/></g>")


def tubo(x, y, col, nivel, op, globulos=0.0, t=0.0):
    """Tubo de ensayo con un líquido."""
    if op <= 0:
        return ""
    s = [f"<g transform='translate({x:.0f},{y:.0f})' opacity='{op:.2f}'>",
         f"<path d='M-40 -150 L-40 110 Q-40 150 0 150 Q40 150 40 110 L40 -150' fill='#ffffff' fill-opacity='0.35' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M-34 {150 - 260 * nivel:.0f} L-34 110 Q-34 144 0 144 Q34 144 34 110 L34 {150 - 260 * nivel:.0f} Z' fill='{col}'/>",
         f"<rect x='-54' y='-164' width='108' height='20' rx='8' fill='#ffffff' stroke='{INK}' stroke-width='7'/>",
         "<path d='M-22 -120 L-22 100' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='0.6'/>"]
    if globulos > 0:
        for i in range(9):
            gx = -16 + (i % 3) * 16 + 4 * math.sin(t * 2 + i)
            gy = 120 - (i // 3) * 40 - ((t * 10 + i * 7) % 30)
            s.append(f"<ellipse cx='{gx:.0f}' cy='{gy:.0f}' rx='9' ry='6' fill='#8f1410' opacity='{globulos:.2f}'/>")
    s.append("</g>")
    return "".join(s)


def esc_pez(t, dur, m):
    s = [agua_fria(t, "#3a9ccc", "#0a2c52", "ag1")]
    s.append(techo_hielo(t, 170))
    # Termín se sumerge desde el hielo
    baja = seg(t, 0.2, 3.0)
    tx = lerp(700, 470, baja) + 20 * math.sin(t * 0.9)
    ty = lerp(120, 560, baja) + 14 * math.sin(t * 1.3)
    # el pez llega (frase 1)
    llega = seg(t, m[1] - 0.3, m[1] + 2.6)
    fx = lerp(2400, 1240, llega) + 20 * math.sin(t * 0.7)
    fy = 560 + 16 * math.sin(t * 1.1)
    ver = seg(t, m[2] + 0.4, m[2] + 1.6)
    late = abs(math.sin(t * 4.5)) if t > m[4] - 0.3 else abs(math.sin(t * 2.2))
    grande = seg(t, m[4] - 0.2, m[4] + 1.0)
    tubos = seg(t, m[2] + 1.4, m[2] + 2.2) * (1 - seg(t, m[4] - 0.6, m[4] + 0.0))
    fsc = lerp(0.95, 0.82, tubos)
    fx2 = fx - 160 * tubos
    s.append(pez_hielo(fx2, fy - 40 * tubos, fsc, t, ver=ver, latido=late, corazon=lerp(1.0, 1.9, grande)))
    if grande > 0:
        s.append(destellos(fx2 + 130 * fsc, fy + 26 * fsc, seg(t, m[4] + 0.2, m[4] + 1.8), 10, 170, "#ffffff"))
    # comparación: tubo de sangre roja (pez normal) y tubo de sangre transparente (pez de hielo)
    if tubos > 0:
        s.append(pez_rojo(1300, 820, 0.7 * tubos, t))
        s.append(tubo(1440, 700, "#c8231b", 0.7, tubos, globulos=1.0, t=t))
        s.append(tubo(1640, 700, "#f2fbff", 0.7, tubos))
        s.append(f"<g opacity='{tubos:.2f}'>{pez_hielo(1745, 845, 0.22, t)}</g>")
        s.append(destellos(1640, 640, seg(t, m[2] + 2.0, m[2] + 3.4), 10, 150, "#ffffff"))
        # glóbulos rojos que no están: cruz roja sobre un glóbulo
        cr = seg(t, m[3] + 0.3, m[3] + 1.0)
        if cr > 0:
            s.append(f"<g transform='translate(1640,470)' opacity='{cr:.2f}'><ellipse rx='46' ry='30' fill='#c8231b' stroke='{INK}' stroke-width='7'/>"
                     f"<ellipse rx='20' ry='12' fill='#8f1410'/>"
                     f"<path d='M-62 -46 L62 46 M62 -46 L-62 46' stroke='#ffffff' stroke-width='22' stroke-linecap='round'/>"
                     f"<path d='M-62 -46 L62 46 M62 -46 L-62 46' stroke='#e62117' stroke-width='12' stroke-linecap='round'/></g>")
    s.append(termin(tx, ty, 0.6, t, ang=6 * math.sin(t * 1.1), vapor=False, mira=(1, 0),
                    boca="o" if m[2] + 0.5 < t < m[2] + 3 else "sonrisa", luz=0.5 * seg(t, 3.0, 4.0)))
    s.append(burbujas(t, tx - 40, ty - 120, 6, 260, 0.8))
    return "".join(s)


# ================= capítulo 2: hielo azul =================
def esc_azul(t, dur, m):
    s = [cielo("#8fd4ff", "#eaf8ff", "cielo2")]
    s.append(f"<circle cx='1560' cy='330' r='62' fill='#ffe98a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M300 470 L520 300 L700 420 L900 280 L1100 430 L1300 330 L1560 470 Z' fill='#ffffff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    acerca = seg(t, m[1] - 0.6, m[1] + 1.6) * (1 - seg(t, m[4] - 0.8, m[4] + 0.4))
    z = lerp(1.0, 1.55, acerca)
    cx, cy = 960, 720
    g = []
    # glaciar: gran pared de hielo con grieta en el centro
    g.append(f"<path d='M-100 500 L240 470 L420 490 L700 460 L960 480 L1220 455 L1500 485 L1760 465 L2020 490 L2020 1100 L-100 1100 Z' fill='#f4fbff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for x0 in (120, 330, 560, 1380, 1600, 1820):
        g.append(f"<path d='M{x0} 500 L{x0 + 30} 1100' stroke='#cbe8f8' stroke-width='16'/>")
    # interior de la grieta: azul cada vez más intenso hacia dentro
    azul = seg(t, m[1] - 0.2, m[1] + 1.4)
    capas = [("#e6f6ff", "#bfe6fb"), ("#bfe6fb", "#6cc4f2"), ("#9ad6f6", "#2f9be0"), ("#6cc4f2", "#1569b8"), ("#3fa6e6", "#0a4a96")]
    for i, (c0, c1) in enumerate(capas):
        e = i * 34
        col = mix(c0, c1, azul)
        g.append(f"<path d='M{780 + e} 478 L{1140 - e} 470 L{1040 - e * 0.6:.0f} {1100} L{880 + e * 0.6:.0f} 1100 Z' fill='{col}' stroke='{INK if i == 0 else col}' stroke-width='{LW if i == 0 else 2}' stroke-linejoin='round'/>")
    # brillos dentro de la grieta
    for i in range(5):
        k = (t * 0.4 + i / 5) % 1
        g.append(f"<path d='M{900 + i * 25} {560 + k * 400:.0f} l8 -24 l8 24 l-8 24 Z' fill='#ffffff' opacity='{0.8 * azul * (1 - k):.2f}'/>")
    # rayo de luz que entra: los colores rojos desaparecen primero
    rayo = seg(t, m[3] - 0.3, m[3] + 0.6) * (1 - seg(t, m[4] - 0.2, m[4] + 0.6))
    if rayo > 0:
        kk = seg(t, m[3] + 0.4, m[3] + 3.2)
        cols = ["#ff3b3b", "#ff9a2e", "#ffe14d", "#4fd36b", "#3a8dff"]
        for i, c in enumerate(cols):
            largo = lerp(560, [70, 170, 280, 420, 560][i], kk)
            x0 = 900 + i * 22
            g.append(f"<path d='M{x0} 470 L{x0 + 22} 470 L{x0 + 22 + largo * 0.05:.0f} {470 + largo:.0f} L{x0 + largo * 0.05:.0f} {470 + largo:.0f} Z' fill='{c}' opacity='{0.75 * rayo:.2f}'/>")
        g.append(f"<path d='M760 0 L880 0 L1010 470 L900 470 Z' fill='#fffbe0' opacity='{0.5 * rayo:.2f}'/>")
    s.append(f"<g transform='translate({cx},{cy}) scale({z:.3f}) translate({-cx},{-cy})'>{''.join(g)}</g>")
    # bloques de hielo: cuanto más grueso, más azul (frase 3)
    bl = seg(t, m[4] - 0.2, m[4] + 0.8)
    if bl > 0:
        for i, (bx, tam, col) in enumerate([(1200, 70, "#e3f5ff"), (1390, 120, "#8fd0f6"), (1610, 180, "#2a86d4")]):
            a = seg(t, m[4] - 0.2 + i * 0.5, m[4] + 0.6 + i * 0.5)
            yb = 860
            s.append(f"<g opacity='{a:.2f}' transform='translate({bx + tam / 2:.0f},{yb:.0f}) scale({0.6 + 0.4 * ease(a):.2f}) translate({-bx - tam / 2:.0f},{-yb:.0f})'>"
                     f"<rect x='{bx}' y='{yb - tam}' width='{tam}' height='{tam}' rx='10' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
                     f"<path d='M{bx} {yb - tam} l{tam * 0.3:.0f} -{tam * 0.25:.0f} l{tam} 0 l-{tam * 0.3:.0f} {tam * 0.25:.0f} Z' fill='{mix(col, '#ffffff', 0.45)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                     f"<path d='M{bx + tam} {yb - tam} l{tam * 0.3:.0f} -{tam * 0.25:.0f} l0 {tam} l-{tam * 0.3:.0f} {tam * 0.25:.0f} Z' fill='{mix(col, '#000000', 0.15)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                     f"<path d='M{bx + 12} {yb - tam + 14} l{tam * 0.3:.0f} 0' stroke='#ffffff' stroke-width='6' stroke-linecap='round'/></g>")
        s.append(f"<g opacity='{bl:.2f}'><path d='M1190 900 L1850 900' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                 f"<path d='M1850 900 L1820 880 L1820 920 Z' fill='{INK}'/></g>")
    # Termín aterriza en el glaciar y se asoma
    ate = seg(t, 0, 2.6)
    tx = lerp(1700, 1360, ate) + 10 * math.sin(t * 1.2) - 120 * acerca - 900 * bl
    ty = lerp(260, 470, ate) + 10 * math.sin(t * 2) + 120 * bl
    s.append(termin(tx, ty, lerp(0.62, 0.5, bl), t, ang=-10 * acerca * (1 - bl), mira=(-0.8, 0.6) if acerca > 0.3 else (-1, 0),
                    boca="o" if m[1] + 0.3 < t < m[2] else "sonrisa"))
    s.append(destellos(960, 700, seg(t, m[1] + 0.4, m[1] + 2.0), 12, 300, "#ffffff"))
    s.append(nieve(t, 0.6))
    return "".join(s)


# ================= capítulo 3: aire antiguo =================
def persona(x, y, s, t, fase=0.0):
    b = 3 * math.sin(t * 3 + fase)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f}) rotate({b:.1f})'>"
            f"<rect x='-18' y='-40' width='14' height='42' rx='6' fill='#2d3a55' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='4' y='-40' width='14' height='42' rx='6' fill='#2d3a55' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-34 -40 Q-36 -120 0 -124 Q36 -120 34 -40 Z' fill='#ff7a1a' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='-150' r='30' fill='#ff7a1a' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='-148' r='19' fill='#f2c8a0' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='-16' y='-158' width='32' height='12' rx='6' fill='#3a4a66'/>"
            f"<path d='M-8 -138 Q0 -132 8 -138' fill='none' stroke='{INK}' stroke-width='3'/></g>")


def testigo(x0, y, largo, t, brillo=0.0):
    """Cilindro de hielo con capas (más finas y antiguas hacia la izquierda)."""
    if largo <= 2:
        return ""
    s = [f"<rect x='{x0 - largo:.0f}' y='{y - 46}' width='{largo:.0f}' height='92' rx='20' fill='#eaf7ff' stroke='{INK}' stroke-width='{LW}'/>"]
    xx, paso, i = x0 - 30, 60.0, 0
    while xx > x0 - largo + 20:
        s.append(f"<line x1='{xx:.0f}' y1='{y - 40}' x2='{xx:.0f}' y2='{y + 40}' stroke='{'#a9d4ee' if i % 2 else '#cbe6f6'}' stroke-width='{max(2, paso * 0.35):.0f}'/>")
        xx -= paso; paso = max(7, paso * 0.93); i += 1
    s.append(f"<path d='M{x0 - largo + 20:.0f} {y - 26} L{x0 - 20:.0f} {y - 26}' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='0.8'/>")
    for i in range(14):
        bx = x0 - 40 - (i * 97) % max(60, largo - 80)
        by = y - 20 + (i * 37) % 44
        s.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{3 + i % 3}' fill='#ffffff' stroke='#8fc3e2' stroke-width='2'/>")
    if brillo > 0:
        s.append(f"<ellipse cx='{x0 - largo + 70:.0f}' cy='{y}' rx='120' ry='80' fill='#fff3a0' opacity='{0.4 * brillo:.2f}'/>")
    return "".join(s)


def esc_testigo(t, dur, m):
    s = [cielo("#a9dcff", "#f2fbff", "cielo3")]
    s.append(f"<circle cx='1500' cy='300' r='56' fill='#ffe98a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 600 Q480 585 960 595 T1920 590 L1920 1080 L0 1080 Z' fill='#f7fcff' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 700 Q600 680 1200 705 T1920 700' fill='none' stroke='#d6ecf8' stroke-width='14'/>")
    # torre de perforación con tienda roja
    s.append(f"<path d='M1300 600 L1360 260 L1420 600' fill='none' stroke='{INK}' stroke-width='14' stroke-linejoin='round'/>"
             f"<path d='M1300 600 L1360 260 L1420 600' fill='none' stroke='#9aa3ad' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M1322 480 L1398 480 M1336 380 L1384 380' stroke='{INK}' stroke-width='8'/>"
             f"<path d='M1180 600 L1240 500 L1480 500 L1540 600 Z' fill='#e8453c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<rect x='1330' y='540' width='60' height='60' fill='#7a1f1a' stroke='{INK}' stroke-width='6'/>"
             f"<line x1='1360' y1='260' x2='1360' y2='{lerp(540, 300, abs(math.sin(t * 0.8))):.0f}' stroke='{INK}' stroke-width='5'/>")
    s.append(persona(1590, 630, 0.9, t))
    s.append(persona(1100, 640, 0.85, t, 1.3))
    # el testigo de hielo sale y se estira hacia la izquierda (frase 1)
    sale = seg(t, m[1] - 0.2, m[1] + 2.4)
    largo = lerp(0, 1050, sale)
    brillo = seg(t, m[2], m[2] + 0.8) * (0.7 + 0.3 * math.sin(t * 5))
    s.append(testigo(1360, 780, largo, t, brillo))
    if brillo > 0:
        s.append(destellos(1360 - 1050 + 70, 780, seg(t, m[2] + 0.2, m[2] + 1.8), 12, 200))
    # lupa sobre las burbujas (frase 3)
    lu = seg(t, m[3] - 0.3, m[3] + 0.6)
    if lu > 0:
        lx, ly = 600, 560
        s.append(f"<g opacity='{lu:.2f}'>")
        s.append(f"<line x1='{lx + 120}' y1='{ly + 120}' x2='{lx + 190}' y2='{ly + 210}' stroke='{INK}' stroke-width='34' stroke-linecap='round'/>"
                 f"<line x1='{lx + 120}' y1='{ly + 120}' x2='{lx + 190}' y2='{ly + 210}' stroke='#8a5a3a' stroke-width='20' stroke-linecap='round'/>")
        s.append(f"<circle cx='{lx}' cy='{ly}' r='170' fill='#dff3ff' stroke='{INK}' stroke-width='14'/>")
        for i in range(6):
            a = i / 6 * 2 * math.pi + 0.4
            bx, by = lx + 85 * math.cos(a), ly + 85 * math.sin(a)
            r = 28 + (i % 3) * 8
            sale_aire = seg(t, m[3] + 1.2 + i * 0.35, m[3] + 2.2 + i * 0.35)
            s.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{r * (1 + 0.3 * sale_aire):.0f}' fill='#ffffff' fill-opacity='{0.6 * (1 - sale_aire):.2f}' stroke='#5ab4e8' stroke-width='5' opacity='{1 - sale_aire:.2f}'/>")
            if sale_aire > 0:
                k = sale_aire
                s.append(f"<path d='M{bx:.0f} {by - k * 120:.0f} q20 -20 0 -40 q-20 -20 0 -40' fill='none' stroke='#b6e4ff' stroke-width='6' stroke-linecap='round' opacity='{1 - k:.2f}'/>")
        s.append(f"<circle cx='{lx}' cy='{ly}' r='24' fill='#ffffff' stroke='#5ab4e8' stroke-width='5'/>")
        s.append(f"<path d='M{lx - 110} {ly - 70} Q{lx - 80} {ly - 120} {lx - 30} {ly - 135}' fill='none' stroke='#ffffff' stroke-width='12' stroke-linecap='round'/>")
        s.append("</g>")
    # Termín
    ent = seg(t, 0, 2.4)
    tx = lerp(-200, 880, ent) + 15 * math.sin(t * 1.1) + 120 * lu
    ty = 430 + 14 * math.sin(t * 2.1) - 20 * lu
    s.append(termin(tx, ty, 0.55, t, ang=5 * math.sin(t * 1.4), mira=(-0.8, 0.5) if lu > 0.5 else (0.6, 0.6),
                    boca="o" if m[2] < t < m[2] + 2.5 else "sonrisa"))
    s.append(nieve(t, 0.5))
    return "".join(s)


# ================= capítulo 4: lago escondido =================
def esc_lago(t, dur, m):
    s = [cielo("#9ad8ff", "#e6f7ff", "cielo4")]
    sup = 170
    # hielo (capas) de la superficie hasta el lago
    s.append(f"<defs><linearGradient id='hie' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#f6fcff'/><stop offset='1' stop-color='#7fc6ee'/></linearGradient>"
             "<linearGradient id='lag' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2a7fc0'/><stop offset='1' stop-color='#0b2f5c'/></linearGradient></defs>")
    s.append(f"<rect x='0' y='{sup}' width='{W}' height='{1080 - sup}' fill='url(#hie)' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(9):
        yy = sup + 50 + i * 60
        s.append(f"<path d='M0 {yy} Q480 {yy + 12 * math.sin(i)} 960 {yy} T1920 {yy}' fill='none' stroke='#cfe9f7' stroke-width='6' opacity='0.8'/>")
    # roca del fondo con calor de la Tierra
    s.append(f"<path d='M0 820 Q200 800 330 760 L420 720 Q960 690 1560 720 L1660 760 Q1780 800 1920 810 L1920 1080 L0 1080 Z' fill='#6b4a3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M0 960 Q480 930 960 950 T1920 945 L1920 1080 L0 1080 Z' fill='#e8682a' opacity='{0.55 + 0.15 * math.sin(t * 2):.2f}'/>")
    # el lago (se ilumina en la frase 1)
    ve = seg(t, m[1] - 0.3, m[1] + 1.2)
    lago = "M420 724 Q960 640 1560 724 Q1500 770 1380 790 Q960 830 560 790 Q450 770 420 724 Z"
    s.append(f"<path d='{lago}' fill='{mix('#7fc6ee', '#1b5fa0', ve)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    if ve > 0:
        s.append(f"<path d='{lago}' fill='url(#lag)' opacity='{ve:.2f}'/>")
        for i in range(7):
            wx = 520 + i * 140 + 20 * math.sin(t * 1.5 + i)
            s.append(f"<path d='M{wx:.0f} {740 + (i % 3) * 18} q25 -10 50 0' fill='none' stroke='#9ad8ff' stroke-width='5' stroke-linecap='round' opacity='{0.8 * ve:.2f}'/>")
        s.append(destellos(990, 735, seg(t, m[1] + 0.3, m[1] + 2.0), 12, 260, "#bfe9ff"))
    # estación en la superficie
    s.append(f"<g transform='translate(1000,{sup})'><rect x='-90' y='-60' width='180' height='60' fill='#e8453c' stroke='{INK}' stroke-width='7'/>"
             f"<rect x='-60' y='-44' width='34' height='24' fill='#bfe9ff' stroke='{INK}' stroke-width='5'/><rect x='26' y='-44' width='34' height='24' fill='#bfe9ff' stroke='{INK}' stroke-width='5'/>"
             f"<line x1='70' y1='-60' x2='70' y2='-110' stroke='{INK}' stroke-width='6'/><circle cx='70' cy='-114' r='8' fill='#ffd23f' stroke='{INK}' stroke-width='4'/></g>")
    # agujero de perforación
    s.append(f"<line x1='1000' y1='{sup}' x2='1000' y2='705' stroke='#4a90c0' stroke-width='10' stroke-dasharray='18 10'/>")
    # regla de profundidad
    s.append(f"<g><line x1='330' y1='{sup}' x2='330' y2='700' stroke='{INK}' stroke-width='10'/>"
             + "".join(f"<line x1='310' y1='{sup + i * (700 - sup) / 8:.0f}' x2='350' y2='{sup + i * (700 - sup) / 8:.0f}' stroke='{INK}' stroke-width='{8 if i % 4 == 0 else 5}'/>" for i in range(9))
             + f"<path d='M330 700 L310 670 L350 670 Z' fill='{INK}'/></g>")
    med = seg(t, 0.3, m[1])
    s.append(f"<rect x='318' y='{sup}' width='24' height='{(700 - sup) * med:.0f}' fill='#e62117' opacity='0.8'/>")
    # doble flecha a lo ancho del lago (frase 2)
    fl = seg(t, m[2], m[2] + 1.0) * (1 - seg(t, m[3] - 0.3, m[3] + 0.3))
    if fl > 0:
        a0, a1 = 990 - 560 * fl, 990 + 560 * fl
        s.append(f"<g opacity='{fl:.2f}'><line x1='{a0:.0f}' y1='860' x2='{a1:.0f}' y2='860' stroke='#ffd23f' stroke-width='14'/>"
                 f"<path d='M{a0:.0f} 860 l40 -26 l0 52 Z M{a1:.0f} 860 l-40 -26 l0 52 Z' fill='#ffd23f' stroke='{INK}' stroke-width='5'/></g>")
    # presión del hielo (flechas blancas) y calor de la Tierra (ondas naranjas) (frase 3)
    pr = seg(t, m[3] - 0.2, m[3] + 0.8) * (1 - seg(t, m[4] + 0.5, m[4] + 1.2))
    if pr > 0:
        for i, ax in enumerate((560, 800, 1180, 1420)):
            ay = 420 + 40 * ((t * 1.2 + i * 0.3) % 1)
            s.append(f"<g transform='translate({ax},{ay:.0f})' opacity='{pr:.2f}'><rect x='-20' y='0' width='40' height='100' fill='#ffffff' stroke='{INK}' stroke-width='7'/>"
                     f"<path d='M-50 96 L50 96 L0 160 Z' fill='#ffffff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
        for i, ax in enumerate((620, 900, 1100, 1360)):
            k = (t * 0.8 + i * 0.25) % 1
            ay = 950 - k * 120
            s.append(f"<path d='M{ax} {ay:.0f} q18 -15 0 -30 q-18 -15 0 -30' fill='none' stroke='#ffb020' stroke-width='9' stroke-linecap='round' opacity='{pr * (1 - k):.2f}'/>")
    # reloj de arena del tiempo (frase 4)
    rel = seg(t, m[4] - 0.2, m[4] + 0.6)
    if rel > 0:
        g = 360 * seg(t, m[4] + 0.6, m[4] + 1.6) + (t - m[4]) * 40
        arena = (t * 0.25) % 1
        s.append(f"<g transform='translate(1640,470) scale({0.6 + 0.4 * ease(rel):.2f}) rotate({g if t < m[4] + 1.6 else 0:.0f})' opacity='{rel:.2f}'>"
                 f"<rect x='-80' y='-130' width='160' height='22' rx='8' fill='#8a5a3a' stroke='{INK}' stroke-width='7'/>"
                 f"<rect x='-80' y='108' width='160' height='22' rx='8' fill='#8a5a3a' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M-60 -108 L60 -108 Q60 -40 8 0 Q60 40 60 108 L-60 108 Q-60 40 -8 0 Q-60 -40 -60 -108 Z' fill='#e9f7ff' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M{-50 + 40 * arena:.0f} -90 L{50 - 40 * arena:.0f} -90 L6 -6 L-6 -6 Z' fill='#ffd27a'/>"
                 f"<path d='M-52 102 L52 102 L{10 + 30 * arena:.0f} {70 - 40 * arena:.0f} L{-10 - 30 * arena:.0f} {70 - 40 * arena:.0f} Z' fill='#ffd27a'/>"
                 f"<line x1='0' y1='-4' x2='0' y2='96' stroke='#ffd27a' stroke-width='4'/></g>")
    # Termín baja por el agujero y se asoma al lago
    baja = seg(t, 0.3, m[1] + 0.3)
    tx = 1000 + 8 * math.sin(t * 2.2) + lerp(0, -260, seg(t, m[2] - 0.5, m[2] + 1.0))
    ty = lerp(260, 600, baja) + 8 * math.sin(t * 1.6)
    s.append(termin(tx, ty, 0.42, t, ang=4 * math.sin(t * 1.4), mira=(0, 1) if baja < 1 else (0.6, 0.6),
                    boca="o" if m[1] < t < m[2] + 0.5 else ("tirita" if t > m[4] else "sonrisa"), vapor=True))
    return "".join(s)


# ================= capítulo 5: el dedo helado =================
def esc_dedo(t, dur, m):
    s = [agua_fria(t, "#2a7fb4", "#06203f", "ag5")]
    s.append(techo_hielo(t, 250))
    fondo = 900
    s.append(suelo_fondo(fondo, "#3c4058"))
    # sal que sale del hielo y se hunde (frase 1)
    sal = seg(t, m[1] - 0.2, m[1] + 0.8)
    if sal > 0:
        for i in range(14):
            k = (t * 0.5 + i / 14) % 1
            sx = 900 + (i * 53) % 320
            s.append(f"<circle cx='{sx + 6 * math.sin(t * 3 + i):.0f}' cy='{270 + k * 300:.0f}' r='6' fill='#ffffff' opacity='{sal * (1 - k):.2f}'/>")
        s.append(f"<path d='M1060 270 Q1040 340 1060 420 Q1080 500 1060 560' fill='none' stroke='#cfeeff' stroke-width='18' stroke-linecap='round' opacity='{0.5 * sal * (1 - seg(t, m[2], m[2] + 1)):.2f}'/>")
    # el tubo crece (frase 2) y llega al fondo (frase 4)
    llega_t = m[4] + 0.6
    k = seg(t, m[2], llega_t) if t < llega_t else 1.0
    k = clamp((t - m[2]) / (llega_t - m[2])) if t < llega_t else 1.0
    # telaraña de hielo por el suelo
    red = seg(t, llega_t, llega_t + 3.0)
    criaturas = [(820, 920, "e", 1.0, "#ff7a3d"), (1260, 918, "u", 0.85, ""), (640, 925, "u", 0.7, ""), (1450, 925, "e", 0.9, "#ffb02e"), (950, 935, "e", 0.6, "#ff5a8a")]
    for cx, cy, tipo, sc, col in criaturas:
        dist = abs(cx - 1060)
        h = seg(t, llega_t + dist / 450, llega_t + dist / 450 + 0.6)
        s.append(estrella_mar(cx, cy, sc, t, h, col) if tipo == "e" else erizo(cx, cy, sc, t, h))
    if red > 0:
        for sgn in (-1, 1):
            x1 = 1060 + sgn * 520 * red
            s.append(f"<path d='M1060 {fondo - 10} Q{(1060 + x1) / 2:.0f} {fondo - 30} {x1:.0f} {fondo + 4}' fill='none' stroke='#e4f6ff' stroke-width='14' stroke-linecap='round' opacity='0.9'/>")
            for j in range(int(6 * red)):
                bx = 1060 + sgn * (60 + j * 80)
                s.append(f"<path d='M{bx} {fondo - 14} l{sgn * 30} -26 M{bx} {fondo - 14} l{sgn * 34} 14' stroke='#ffffff' stroke-width='6' stroke-linecap='round'/>")
    s.append(brinicle(1060, 262, fondo - 12, k, t, 50))
    s.append(destellos(1060, fondo - 20, seg(t, llega_t, llega_t + 1.6), 14, 300, "#ffffff"))
    # Termín observa (se asusta y tirita)
    ent = seg(t, 0, 2.6)
    tx = lerp(-200, 470, ent) + 12 * math.sin(t * 1.1)
    ty = 560 + 14 * math.sin(t * 1.6)
    miedo = seg(t, llega_t - 0.3, llega_t + 0.3)
    s.append(termin(tx - 60 * miedo, ty, 0.6, t, ang=5 * math.sin(t * 1.3), vapor=False, mira=(1, 0.6 * miedo),
                    boca="o" if miedo > 0.5 and t < llega_t + 2.5 else ("tirita" if t > llega_t + 2.5 else "sonrisa"),
                    tiembla=miedo, luz=0.55))
    s.append(burbujas(t, tx - 40, ty - 120, 5, 240, 0.7))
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
    k = seg(t, 0, 4)
    s = [cielo(mix("#7fbfff", "#ff9a7a", k), mix("#e6f7ff", "#ffe2b0", k), "atar")]
    s.append(f"<circle cx='960' cy='{lerp(520, 600, k):.0f}' r='120' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 640 L200 470 L360 560 L560 420 L760 640 Z' fill='#fff4ec' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M1400 640 L1560 500 L1700 580 L1860 470 L1980 640 Z' fill='#fff4ec' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    ola = "".join(f"Q{60 + i * 120:.0f} {640 + 10 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 645 " for i in range(17))
    s.append(f"<defs><linearGradient id='marf' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3a8fc8'/><stop offset='1' stop-color='#0b3d70'/></linearGradient></defs>"
             f"<path d='M0 645 {ola} L1920 1080 L0 1080 Z' fill='url(#marf)' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(iceberg(1500, 700, 0.75, t, 0.5, "#fff4ec", "#ffd2c0"))
    s.append(f"<path d='M300 690 L700 690 L680 730 L320 730 Z' fill='#f4fbff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(pinguino(420, 694, 0.6, t, 0.2))
    s.append(pinguino(520, 694, 0.55, t, 1.1))
    s.append(pinguino(610, 694, 0.5, t, 2.2))
    ex = lerp(380, 560, seg(t, 0, 3)) + 20 * math.sin(t * 1.3)
    ey = lerp(-200, 470, seg(t, 0, 3.2)) + 22 * math.sin(t * 2.2)
    s.append(termin(ex, ey, 0.72, t, ang=6 * math.sin(t * 1.7), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=(0.7, -0.2)))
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
    s.append(nieve(t, 0.6))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Un dedo de hielo que congela todo?", "escena": esc_intro, "susc": 2,
     "frases": ["¿Sabías que bajo el mar de la Antártida crece un dedo de hielo que congela todo lo que toca?",
                "Hoy lo buscamos con Termín, nuestro termo volador… ¡y esa última parada te va a dejar helado!",
                "Suscríbete para no perderte ningún viaje."]},
    {"titulo": "1. El pez de sangre transparente", "escena": esc_pez, "tarjeta": "CAPÍTULO 1 · SANGRE TRANSPARENTE",
     "frases": ["Primera parada: el océano Antártico, donde el agua está casi a dos grados bajo cero.",
                "Termín se sumerge… y un pez muy pálido, con el hocico largo, se acerca a saludar.",
                "Es un pez de hielo. Y si miramos su sangre… ¡no es roja, es transparente!",
                "No tiene glóbulos rojos: son los únicos animales con columna vertebral que viven sin ellos.",
                "Para conseguir oxígeno, su corazón es muy grande y bombea muchísima sangre."],
     "grandes": {2: "¡TRANSPARENTE!"}, "extra": 0.5},
    {"titulo": "2. El hielo que es azul", "escena": esc_azul, "tarjeta": "CAPÍTULO 2 · EL HIELO AZUL",
     "frases": ["Ahora subimos a un glaciar gigantesco. Por fuera es blanco…",
                "Pero si nos asomamos a esta grieta… ¡el hielo es azul!",
                "¡Es como asomarse a un zafiro gigante!",
                "El hielo se traga la parte roja de la luz del sol y deja pasar la azul.",
                "Por eso, cuanto más gruesa es la capa de hielo, más azul se ve."],
     "grandes": {1: "¡AZUL!"}, "extra": 0.8},
    {"titulo": "3. Aire de hace más de un millón de años", "escena": esc_testigo, "tarjeta": "CAPÍTULO 3 · AIRE ANTIQUÍSIMO",
     "frases": ["Tierra adentro, unos científicos han perforado el hielo hasta llegar a la roca.",
                "Han sacado un cilindro de hielo de dos mil ochocientos metros de largo.",
                "Abajo del todo, el hielo tiene más de un millón doscientos mil años.",
                "Y dentro hay burbujitas con aire de aquella época: ¡aire más antiguo que nuestra propia especie!"],
     "grandes": {1: "2.800 m", 2: "+1.200.000 AÑOS"}, "extra": 1.0},
    {"titulo": "4. El lago escondido bajo el hielo", "escena": esc_lago, "tarjeta": "CAPÍTULO 4 · EL LAGO ESCONDIDO",
     "frases": ["Seguimos bajando por un agujero… casi cuatro kilómetros por debajo del hielo.",
                "¡Y aquí abajo hay un lago enorme de agua líquida! Se llama lago Vostok.",
                "Mide unos doscientos cuarenta kilómetros de largo.",
                "No se congela porque el peso del hielo y el calor de la Tierra lo mantienen líquido.",
                "Lleva escondido ahí al menos quince millones de años.",
                "Pero lo más increíble nos espera de vuelta en el mar…"],
     "grandes": {0: "4 km", 2: "240 km", 4: "15 MILLONES DE AÑOS"}},
    {"titulo": "5. El dedo helado de la muerte", "escena": esc_dedo, "tarjeta": "CAPÍTULO 5 · EL DEDO HELADO",
     "frases": ["Termín vuelve al océano y se mete debajo del hielo del mar.",
                "Cuando el agua del mar se congela, suelta su sal, y esa agua saladísima y helada se hunde.",
                "Al bajar, congela el agua que toca y forma un tubo de hielo que crece hacia el fondo.",
                "Lo llaman el dedo helado de la muerte.",
                "En pocas horas llega al suelo… ¡y congela las estrellas de mar y los erizos que encuentra!",
                "Se grabó por primera vez en el año dos mil once."],
     "grandes": {3: "DEDO HELADO", 4: "¡CONGELADOS!"}, "extra": 0.5},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje bajo el hielo de la Antártida.",
                "Si te ha gustado, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Cada día, una historia nueva llena de curiosidades… ¡y Termín ya está preparando la próxima!",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
