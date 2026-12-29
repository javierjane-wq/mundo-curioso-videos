"""Episodio: "Viaje al mundo invisible (II)" con Gotín, una gotita de lluvia exploradora (original).

Datos (verificados el 29-12-2026):
- Polvo de estrellas en los tejados: en los sedimentos de los canalones de tejados de París, Oslo y Berlín
  (300 kg tamizados) Matthew Genge (Imperial College London) y el aficionado Jon Larsen encontraron unos 500
  micrometeoritos de unos 0,3 mm, formados al fundirse cuando entraron en la atmósfera a unos 12 km/s
  (Imperial College London, nota de prensa 06-12-2016; Genge, Larsen et al., Geology 45(2):119, 2017;
  ScienceDaily 25-01-2017). Cada año llegan al suelo unas 5.200 toneladas de micrometeoritos (de 30 a 200
  micras), frente a menos de 10 t de meteoritos (Rojas, Duprat, Engrand et al., Earth & Planetary Science
  Letters, 15-04-2021, recogidos durante unos 20 años junto a la estación Concordia, Antártida; CNRS 08-04-2021).
- Bacterias magnetotácticas: llevan cadenas de magnetosomas, cristales de magnetita (Fe3O4) de 35 a 120 nm
  colocados en fila a lo largo de la célula, cuya suma orienta la célula como la aguja de una brújula; las
  ayuda a llegar a la zona de poco oxígeno del sedimento (zona de transición óxica-anóxica); hasta las células
  muertas se alinean como una brújula. Las describió Salvatore Bellini (1963) y las redescubrió Richard
  Blakemore (Science, 1975) (Wikipedia «Magnetotactic bacteria»; MicrobeWiki, Kenyon College).
- Acantilados blancos de Dover (Inglaterra): de tiza blanca (calcita) hecha por cocolitóforos, algas diminutas
  de una sola célula con placas de calcita en forma de platito (cocolitos), como Emiliania huxleyi; los
  acantilados llegan a 110 m (350 ft) y a lo largo de 16 km; la tiza se depositó en un mar poco profundo hace
  casi 100 millones de años (de unos 100 a 70 millones de años, Cretácico superior) (AGU, nota de prensa 2016
  «Giant algal bloom sheds light on formation of White Cliffs of Dover»; EarthDate 318; Dover Museum).
- Prochlorococcus (proclorococo): descubierto en 1988 por Sallie «Penny» Chisholm (MIT); la bacteria
  fotosintética más pequeña conocida, de menos de 1 micra (unas 0,6 micras); en un mililitro de agua de mar
  puede haber más de 100.000; en los océanos hay unos 3 × 10^27 («3 billion billion billion»); produce hasta
  el 10 % del oxígeno que genera la fotosíntesis en la Tierra cada año; el ser fotosintético más abundante
  (MIT News 11-03-2015 «Killian lecture: Chisholm»; MIT Technology Review 22-12-2015 «Understanding the ocean's
  smallest creatures»; MIT Better World «The Most Abundant Species on Earth»).
- Virus del mar: suele haber más de 10 millones de partículas de virus por mililitro de agua de mar
  (Breitbart, Thompson, Suttle y Sullivan, Oceanography 20(2), 2007); en total, unos 10^30 virus marinos
  («a nonillion»); puestos en fila llegarían a 10 millones de años luz de la Tierra, dejando atrás unas 50
  galaxias cercanas; hasta el 40 % de las bacterias del mar muere cada día por un virus (PBS NOVA, K. J. Wu,
  25-04-2019; «más allá de las 60 galaxias más cercanas», Suttle 2005, citado en Oceanography 2007).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-29-historia"
TITULO = "Viaje al mundo invisible"
VOZ = "em_alex"
VELOCIDAD = 0.98
MUSICA = 17

W, H = 1920, 1080
rng = np.random.default_rng(29)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 700), rng.uniform(1.5, 4), rng.uniform(0, 6)) for _ in range(70)]
POLVO = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(5, 11), rng.uniform(30, 70), rng.uniform(0, 6)) for _ in range(80)]
PUNTOS = [(rng.uniform(80, 1840), rng.uniform(330, 900), rng.uniform(0, 6), rng.uniform(0, 1)) for _ in range(170)]
VIRUS = [(rng.uniform(60, 1860), rng.uniform(330, 880), rng.uniform(0, 6), rng.uniform(0, 1)) for _ in range(120)]
GALAXIAS = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(0.5, 1.2), rng.uniform(0, 360),
             ["#bfa8ff", "#8fd3ff", "#ffc38a", "#ff9ed8"][i % 4]) for i in range(50)]
GRANOS = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(14, 34), rng.uniform(0, 360),
           ["#e8d3a6", "#d9bf8c", "#c9a777", "#f0e2bf"][i % 4]) for i in range(26)]
CONFETI = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.5, 1.2), ["#ffd23f", "#ff5a8a", "#5ac8ff", "#7be07b", "#ff8a3d"][i % 5]) for i in range(30)]


# ================= piezas comunes =================
def fondo(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def estrellas(t, op=1.0, ymax=700):
    return "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff8d8' opacity='{op * (0.45 + 0.55 * abs(math.sin(t * 1.3 + f))):.2f}'/>"
                   for x, y, r, f in ESTRELLAS if y < ymax)


def chispa(x, y, r, col="#fff6a8", op=1.0, rot=0.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) rotate({rot:.0f})' d='M0 {-r:.1f} L{r * 0.28:.1f} {-r * 0.28:.1f} L{r:.1f} 0 L{r * 0.28:.1f} {r * 0.28:.1f} "
            f"L0 {r:.1f} L{-r * 0.28:.1f} {r * 0.28:.1f} L{-r:.1f} 0 L{-r * 0.28:.1f} {-r * 0.28:.1f} Z' fill='{col}' opacity='{op:.2f}'/>")


def polvo_estelar(t, dens=0.5, op=1.0, tam=1.0):
    """Chispitas doradas que caen del cielo (polvo del espacio)."""
    s = []
    n = int(len(POLVO) * clamp(dens))
    for x, y, r, v, f in POLVO[:n]:
        yy = (y + t * v) % (H + 40) - 20
        s.append(chispa(x + 14 * math.sin(t * 0.8 + f), yy, tam * r * (0.7 + 0.3 * math.sin(t * 4 + f)), "#ffe27a",
                        op * (0.55 + 0.45 * math.sin(t * 3 + f)), t * 40 + f * 50))
    return "".join(s)


def meteoros(t, op=1.0, n=3, vel=0.42):
    s = []
    for i in range(n):
        k = (t * vel + i * 0.37) % 1
        if k > 0.55:
            continue
        kk = k / 0.55
        x = 1950 - kk * 1500 - i * 120
        y = 90 + i * 110 + kk * 380
        a = math.sin(math.pi * kk) * op
        s.append(f"<line x1='{x:.0f}' y1='{y:.0f}' x2='{x + 230:.0f}' y2='{y - 58:.0f}' stroke='#fff6c8' stroke-width='5' stroke-linecap='round' opacity='{0.5 * a:.2f}'/>"
                 f"<line x1='{x:.0f}' y1='{y:.0f}' x2='{x + 110:.0f}' y2='{y - 28:.0f}' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='{a:.2f}'/>"
                 f"<circle cx='{x:.0f}' cy='{y:.0f}' r='9' fill='#fffbe6' opacity='{a:.2f}'/>")
    return "".join(s)


def nubes(t, y0=150, col="#ffffff", op=1.0, vel=16):
    s = []
    for i, (cx, cy, sc) in enumerate([(420, y0 + 40, 1.2), (980, y0 - 20, 0.9), (1500, y0 + 70, 1.0)]):
        x = (cx + t * vel * (1 + i * 0.3)) % 2300 - 300
        s.append(f"<g transform='translate({x:.0f},{cy}) scale({sc})' opacity='{op:.2f}'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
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


def flash(k, col="#fff6d0", fuerza=0.55):
    if k <= 0 or k >= 1:
        return ""
    return f"<rect width='{W}' height='{H}' fill='{col}' opacity='{fuerza * math.sin(math.pi * k):.2f}'/>"


def burbujas(t, x, y, n=8, sube=320, tam=1.0, fase=0.0, col="#d8f3ff"):
    s = []
    for i in range(n):
        k = ((t * 0.9 + i / n + fase) % 1)
        bx = x + 22 * math.sin(t * 3 + i * 1.7) - i * 4
        by = y - k * sube
        r = (5 + (i % 4) * 3) * tam * (0.6 + k)
        s.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{r:.1f}' fill='{col}' fill-opacity='0.35' stroke='#ffffff' stroke-width='3' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def gotin(x, y, s, t, ang=0.0, guino=False, mira=(0.0, 0.0), sonrie=1.0, boca=0.0, op=1.0, aplasta=0.0):
    """Gotín: gotita de lluvia azul con ojos grandes que parpadean, mofletes y brillo."""
    parp = 0.12 if ((t + 1.0) % 3.4) < 0.13 else 1.0
    resp = 1 + 0.04 * math.sin(t * 3.1)
    sx, sy = s * resp * (1 + 0.22 * aplasta), s / resp * (1 - 0.22 * aplasta)
    mx, my = mira[0] * 7, mira[1] * 6
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({sx:.3f},{sy:.3f})' opacity='{op:.2f}'>",
         "<ellipse cx='0' cy='126' rx='70' ry='10' fill='#000' opacity='0.10'/>",
         f"<path d='M0 -124 C20 -90 88 -32 88 28 C88 82 48 114 0 114 C-48 114 -88 82 -88 28 C-88 -32 -20 -90 0 -124 Z' fill='#6cc6ff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         "<path d='M-70 52 C-60 92 -20 104 18 100 C55 96 76 70 80 40 C70 80 30 96 -8 92 C-40 88 -62 72 -70 52 Z' fill='#3fa4e6' opacity='0.55'/>",
         "<path d='M-56 -4 Q-52 -42 -22 -76' fill='none' stroke='#ffffff' stroke-width='13' stroke-linecap='round' opacity='0.9'/>",
         "<circle cx='-62' cy='22' r='7' fill='#ffffff' opacity='0.9'/>"]
    for ex in (-30, 30):
        if guino and ex > 0:
            g.append(f"<path d='M{ex - 16} 18 Q{ex} 6 {ex + 16} 18' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
            continue
        g.append(f"<ellipse cx='{ex}' cy='16' rx='20' ry='{24 * parp:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
        if parp > 0.5:
            g.append(f"<circle cx='{ex + mx:.1f}' cy='{18 + my:.1f}' r='11' fill='{INK}'/><circle cx='{ex + mx - 4:.1f}' cy='{13 + my:.1f}' r='4' fill='#ffffff'/>")
    g.append("<ellipse cx='-54' cy='50' rx='12' ry='7' fill='#ff9ec0' opacity='0.75'/><ellipse cx='54' cy='50' rx='12' ry='7' fill='#ff9ec0' opacity='0.75'/>")
    if boca > 0.05:
        g.append(f"<ellipse cx='0' cy='62' rx='{11 + 3 * boca:.1f}' ry='{6 + 12 * boca:.1f}' fill='#7a2a3a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-17 54 Q0 {54 + 16 * sonrie:.1f} 17 54' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def lente(cx, cy, r, k, contenido, id_, fondo_="#eef8ff"):
    """Círculo de microscopio que aparece con rebote; dentro se dibuja `contenido` (coordenadas de pantalla)."""
    if k <= 0:
        return ""
    e = (1 + 0.1 * math.sin(math.pi * clamp(k))) * ease(clamp(k * 1.4)) if k < 1 else 1.0
    e = max(0.05, e)
    rr = r * e
    return (f"<defs><clipPath id='{id_}'><circle cx='{cx}' cy='{cy}' r='{rr:.1f}'/></clipPath></defs>"
            f"<g opacity='{min(1.0, k * 3):.2f}'>"
            f"<circle cx='{cx + 14}' cy='{cy + 18}' r='{rr + 24:.1f}' fill='#000' opacity='0.18'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{rr:.1f}' fill='{fondo_}'/>"
            f"<g clip-path='url(#{id_})'><g transform='translate({cx},{cy}) scale({e:.3f}) translate({-cx},{-cy})'>{contenido}</g></g>"
            f"<circle cx='{cx}' cy='{cy}' r='{rr + 12:.1f}' fill='none' stroke='#d6dee8' stroke-width='26'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{rr + 25:.1f}' fill='none' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{rr - 1:.1f}' fill='none' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M{cx - rr * 0.62:.0f} {cy - rr * 0.45:.0f} A{rr * 0.78:.0f} {rr * 0.78:.0f} 0 0 1 {cx - rr * 0.1:.0f} {cy - rr * 0.76:.0f}' fill='none' stroke='#ffffff' stroke-width='12' stroke-linecap='round' opacity='0.55'/></g>")


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


# ---------- habitantes del mundo invisible ----------
def esferula(x, y, r, t, calor=0.0, id_="es"):
    """Micrometeorito fundido: bolita negra y brillante con rayas (cristales) por dentro."""
    base = mix("#2c2b36", "#ff8a2a", calor)
    raya = mix("#5d5c70", "#ffe07a", calor)
    rayas = "".join(f"<line x1='{x - r}' y1='{y - r + i * r / 3.2:.0f}' x2='{x + r}' y2='{y - r * 0.6 + i * r / 3.2:.0f}' stroke='{raya}' stroke-width='{max(2, r / 14):.1f}'/>" for i in range(8))
    return (f"<defs><clipPath id='{id_}'><circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}'/></clipPath></defs>"
            + (f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r * 1.6:.1f}' fill='#ffb13d' opacity='{0.45 * calor:.2f}'/>" if calor > 0.02 else "")
            + f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='{base}'/>"
            f"<g clip-path='url(#{id_})'>{rayas}</g>"
            f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='none' stroke='{INK}' stroke-width='{max(4, r / 9):.1f}'/>"
            f"<ellipse cx='{x - r * 0.35:.1f}' cy='{y - r * 0.4:.1f}' rx='{r * 0.28:.1f}' ry='{r * 0.16:.1f}' fill='#ffffff' opacity='0.85' transform='rotate(-30,{x - r * 0.35:.1f},{y - r * 0.4:.1f})'/>"
            f"<circle cx='{x + r * 0.15:.1f}' cy='{y - r * 0.55:.1f}' r='{r * 0.07:.1f}' fill='#ffffff' opacity='0.8'/>")


def bacteria(x, y, s, ang, t, col="#ff9a5a", viva=True, imanes=0.0, op=1.0, cola=True):
    """Bacteria en forma de bastoncito con flagelo y una fila de cristales de magnetita (imanes)."""
    ondul = 14 * math.sin(t * 12 + x * 0.01) if viva else 4
    cad = []
    for i in range(9):
        cx = -72 + i * 18
        brillo = imanes * (0.5 + 0.5 * math.sin(t * 6 - i * 0.7))
        if brillo > 0.02:
            cad.append(f"<rect x='{cx - 12}' y='-12' width='24' height='24' rx='5' fill='#ff4d6d' opacity='{0.45 * brillo:.2f}'/>")
        cad.append(f"<path d='M{cx} -8 L{cx + 7} 0 L{cx} 8 L{cx - 7} 0 Z' fill='#2a2a34' stroke='{INK}' stroke-width='2'/>")
    fl = (f"<path d='M-98 0 q-22 {ondul:.0f} -44 0 t-44 0 t-44 0' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>" if cola else "")
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>{fl}"
            f"<rect x='-100' y='-36' width='200' height='72' rx='36' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-84' y='-24' width='168' height='48' rx='24' fill='{mix(col, '#ffffff', 0.35)}' opacity='0.6'/>"
            + "".join(cad) + "</g>")


def cocolitoforo(x, y, r, t, rot=0.0, op=1.0, col="#f4f1e6"):
    """Alga cocolitóforo: célula redonda cubierta de platitos ovalados (cocolitos)."""
    s = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f})' opacity='{op:.2f}'>",
         f"<circle r='{r:.1f}' fill='#cfe9c8' stroke='{INK}' stroke-width='5'/>"]
    for anillo, n, d in ((0, 10, 0.78), (1, 6, 0.38)):
        for i in range(n):
            a = i / n * 360 + anillo * 30
            px, py = r * d * math.cos(math.radians(a)), r * d * math.sin(math.radians(a))
            s.append(f"<g transform='translate({px:.1f},{py:.1f}) rotate({a + 90:.0f})'>"
                     f"<ellipse rx='{r * 0.36:.1f}' ry='{r * 0.24:.1f}' fill='{col}' stroke='{INK}' stroke-width='3.5'/>"
                     f"<ellipse rx='{r * 0.15:.1f}' ry='{r * 0.08:.1f}' fill='#d9d2bd' stroke='{INK}' stroke-width='2.5'/></g>")
    s.append(f"<ellipse rx='{r * 0.36:.1f}' ry='{r * 0.24:.1f}' fill='{col}' stroke='{INK}' stroke-width='3.5'/>"
             f"<ellipse rx='{r * 0.15:.1f}' ry='{r * 0.08:.1f}' fill='#d9d2bd' stroke='{INK}' stroke-width='2.5'/></g>")
    return "".join(s)


def cocolito(x, y, r, rot, op=1.0, col="#f4f1e6"):
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f})' opacity='{op:.2f}'>"
            f"<ellipse rx='{r:.1f}' ry='{r * 0.66:.1f}' fill='{col}' stroke='{INK}' stroke-width='4'/>"
            f"<ellipse rx='{r * 0.62:.1f}' ry='{r * 0.38:.1f}' fill='none' stroke='#cfc6ad' stroke-width='3'/>"
            + "".join(f"<line x1='{r * 0.42 * math.cos(a):.1f}' y1='{r * 0.26 * math.sin(a):.1f}' x2='{r * 0.9 * math.cos(a):.1f}' y2='{r * 0.6 * math.sin(a):.1f}' stroke='#d6ccb2' stroke-width='2'/>" for a in [i * math.pi / 6 for i in range(12)])
            + f"<ellipse rx='{r * 0.3:.1f}' ry='{r * 0.16:.1f}' fill='#dcd4bd' stroke='{INK}' stroke-width='3'/></g>")


def proclo(x, y, r, t, op=1.0):
    """Proclorococo: bolita verde con membranas internas (tilacoides) en arcos."""
    return (f"<g transform='translate({x:.1f},{y:.1f})' opacity='{op:.2f}'>"
            f"<circle r='{r * 1.5:.1f}' fill='#9dff8a' opacity='{0.18 + 0.08 * math.sin(t * 3 + x):.2f}'/>"
            f"<circle r='{r:.1f}' fill='#4cc46a' stroke='{INK}' stroke-width='{max(3, r / 12):.1f}'/>"
            + "".join(f"<path d='M{-r * k:.1f} {r * 0.2:.1f} A{r * k:.1f} {r * k:.1f} 0 0 1 {r * k:.1f} {r * 0.2:.1f}' fill='none' stroke='#2f8f4a' stroke-width='{max(2, r / 16):.1f}'/>" for k in (0.82, 0.64, 0.46))
            + f"<ellipse cx='{-r * 0.35:.1f}' cy='{-r * 0.45:.1f}' rx='{r * 0.22:.1f}' ry='{r * 0.12:.1f}' fill='#ffffff' opacity='0.7'/></g>")


def fago(x, y, s, t, ang=0.0, op=1.0, col="#c58cff", patas=1.0):
    """Virus bacteriófago: cabeza de 20 caras, cola y seis patitas."""
    w = 7 * math.sin(t * 7 + x * 0.05) * patas
    hexa = " ".join(f"{34 * math.cos(math.radians(90 + 60 * i)):.1f},{-30 + 34 * math.sin(math.radians(90 + 60 * i)):.1f}" for i in range(6))
    pts = [(34 * math.cos(math.radians(90 + 60 * i)), -30 + 34 * math.sin(math.radians(90 + 60 * i))) for i in range(6)]
    caras = "".join(f"<line x1='0' y1='-30' x2='{px:.1f}' y2='{py:.1f}' stroke='{mix(col, '#000000', 0.3)}' stroke-width='3'/>" for px, py in pts[::2])
    patas_ = "".join(f"<path d='M{sx * 14} 72 L{sx * (34 + j * 8)} {84 + w * sx:.1f} L{sx * (40 + j * 12)} {108 + j * 4}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>"
                     for sx in (-1, 1) for j in range(3))
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>{patas_}"
            f"<rect x='-7' y='8' width='14' height='60' rx='3' fill='{mix(col, '#000000', 0.25)}' stroke='{INK}' stroke-width='5'/>"
            + "".join(f"<line x1='-7' y1='{16 + i * 10}' x2='7' y2='{16 + i * 10}' stroke='{INK}' stroke-width='2.5'/>" for i in range(5))
            + f"<rect x='-18' y='66' width='36' height='10' rx='3' fill='{mix(col, '#000000', 0.35)}' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='-12' y='0' width='24' height='10' rx='3' fill='{mix(col, '#000000', 0.2)}' stroke='{INK}' stroke-width='4'/>"
            f"<polygon points='{hexa}' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>{caras}"
            f"<polygon points='{hexa}' fill='none' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse cx='-12' cy='-44' rx='8' ry='5' fill='#ffffff' opacity='0.6'/></g>")


def galaxia(x, y, s, rot, col, op=1.0, luz=0.0):
    """Galaxia espiral vista un poco inclinada: núcleo brillante, disco y dos brazos."""
    brazo = "M0 0 C18 -34 62 -34 70 0 C76 30 50 52 22 50"
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.3f},{s * 0.6:.3f})' opacity='{op:.2f}'>"
            f"<ellipse rx='{95 + 20 * luz:.0f}' ry='{95 + 20 * luz:.0f}' fill='{col}' opacity='{0.16 + 0.22 * luz:.2f}'/>"
            f"<circle r='58' fill='{col}' opacity='0.35'/>"
            f"<path d='{brazo}' fill='none' stroke='{col}' stroke-width='16' stroke-linecap='round'/>"
            f"<path d='{brazo}' fill='none' stroke='{col}' stroke-width='16' stroke-linecap='round' transform='rotate(180)'/>"
            f"<path d='{brazo}' fill='none' stroke='#ffffff' stroke-width='5' stroke-linecap='round' opacity='0.75'/>"
            f"<path d='{brazo}' fill='none' stroke='#ffffff' stroke-width='5' stroke-linecap='round' opacity='0.75' transform='rotate(180)'/>"
            f"<circle r='{26 + 6 * luz:.0f}' fill='#fff6d8' opacity='0.6'/><circle r='15' fill='#fffbea'/></g>")


# ================= capítulos =================
def ciudad(t, y0=640, col="#2b2350", ventanas=True):
    s = []
    edif = [(0, 150, 240), (150, 120, 330), (270, 170, 200), (440, 130, 290), (570, 190, 230), (760, 120, 360),
            (880, 160, 250), (1040, 140, 310), (1180, 200, 220), (1380, 130, 340), (1510, 170, 260), (1680, 240, 300)]
    for i, (x, w, h) in enumerate(edif):
        top = y0 + 300 - h
        s.append(f"<rect x='{x}' y='{top}' width='{w}' height='{H - top + 10}' fill='{col}' stroke='{INK}' stroke-width='6'/>")
        if ventanas:
            for r in range(int(h / 60)):
                for c in range(int(w / 50)):
                    on = (i * 7 + r * 3 + c * 5) % 4 != 0
                    if on:
                        tw = 0.75 + 0.25 * math.sin(t * 2 + i + r * c)
                        s.append(f"<rect x='{x + 16 + c * 46}' y='{top + 22 + r * 58}' width='22' height='28' rx='3' fill='#ffd96a' opacity='{tw:.2f}'/>")
    return "".join(s)


def nube_lluvia(x, y, s, t, op=1.0):
    gotas = "".join(f"<line x1='{-110 + i * 36 + 4 * math.sin(t + i)}' y1='{70 + ((t * 420 + i * 47) % 160):.0f}' x2='{-118 + i * 36 + 4 * math.sin(t + i)}' "
                    f"y2='{96 + ((t * 420 + i * 47) % 160):.0f}' stroke='#8fd3ff' stroke-width='5' stroke-linecap='round' opacity='0.8'/>" for i in range(7))
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.2f})' opacity='{op:.2f}'>{gotas}"
            f"<path d='M-150 60 Q-170 0 -110 -10 Q-100 -70 -30 -60 Q10 -110 70 -70 Q140 -80 145 -10 Q190 10 160 60 Z' fill='#6d6f9a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-120 40 Q-60 52 0 40 Q60 52 130 40' fill='none' stroke='#5a5c86' stroke-width='10' stroke-linecap='round'/></g>")


def mini_mundo(cx, cy, t):
    """Contenido de la lente de la introducción: un vistazo a los habitantes del viaje."""
    s = [f"<rect x='{cx - 300}' y='{cy - 300}' width='600' height='600' fill='#e3f4ff'/>"]
    for x, y, f, k in PUNTOS[:30]:
        s.append(f"<circle cx='{cx - 280 + (x % 560):.0f}' cy='{cy - 280 + (y * 1.7) % 560:.0f}' r='6' fill='#7ed98a' opacity='0.7'/>")
    s.append(cocolitoforo(cx - 110, cy - 90 + 10 * math.sin(t * 1.5), 62, t, rot=t * 20))
    s.append(fago(cx + 120, cy - 120 + 12 * math.sin(t * 2), 0.95, t, ang=15 * math.sin(t)))
    s.append(bacteria(cx + 40, cy + 110 + 8 * math.sin(t * 1.8), 0.75, -12 + 6 * math.sin(t), t, imanes=0.8))
    s.append(proclo(cx - 150, cy + 120, 26, t))
    s.append(esferula(cx + 170, cy + 40, 34, t, id_="mm_es"))
    return "".join(s)


def esc_intro(t, dur, m):
    s = [fondo("fi", "#14163f", "#4a2f7a"), estrellas(t, 1.0, 640)]
    s.append(meteoros(t, 1.0, 4, 0.5))
    s.append(f"<circle cx='1640' cy='250' r='64' fill='#fff3c4' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(polvo_estelar(t, 0.6))
    s.append(ciudad(t, 660))
    # tejado en primer plano con su canalón
    s.append(f"<path d='M-20 820 L380 700 L780 820 Z' fill='#b4473a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<rect x='-20' y='815' width='820' height='300' fill='#d9c3a0' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-30' y='812' width='840' height='26' rx='13' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>")
    s.append(nube_lluvia(560, 250, 1.0, t))
    # Gotín cae de la nube desde el fotograma 0
    cae = seg(t, 0, 2.3)
    gx = lerp(560, 640, cae) + lerp(0, -120, seg(t, m[1] - 0.3, m[1] + 1.0))
    gy = lerp(360, 560, cae) + (12 * math.sin(t * 2.2) if cae >= 1 else 0)
    if cae < 1:
        for i in range(4):
            s.append(f"<line x1='{gx - 40 + i * 26}' y1='{gy - 150 - i * 12:.0f}' x2='{gx - 40 + i * 26}' y2='{gy - 210 - i * 12:.0f}' stroke='#cfeeff' stroke-width='6' stroke-linecap='round' opacity='{0.8 * (1 - cae):.2f}'/>")
    enc = seg(t, m[1] + 0.2, m[1] + 1.6)
    s.append(gotin(gx, gy, lerp(1.05, 0.9, enc), t, ang=6 * math.sin(t * 1.6), aplasta=0.0,
                   boca=0.8 * seg(t, m[1] + 2.6, m[1] + 3.2) * (1 - seg(t, m[2] - 0.4, m[2])), mira=(1, 0.2) if t > m[1] else (0, -0.5),
                   guino=(m[2] + 2.2 < t < m[2] + 2.6)))
    # la lente: un vistazo al mundo invisible (frase 1)
    ap = seg(t, m[1] + 0.3, m[1] + 1.2)
    s.append(lente(1300, 560, 270, ap, mini_mundo(1300, 560, t), "li"))
    s.append(destellos(1300, 560, seg(t, m[1] + 0.6, m[1] + 2.0), 14, 340))
    s.append(destellos(gx, gy, seg(t, m[2] + 2.2, m[2] + 3.6), 12, 220))
    return "".join(s)


def esc_polvo(t, dur, m):
    s = [fondo("fp", "#151845", "#3e2c70"), estrellas(t, 1.0, 600)]
    s.append(meteoros(t, 0.8, 3, 0.4))
    # gran meteoro al decir los 12 km/s (frase 2)
    km = seg(t, m[2] + 0.3, m[2] + 1.5)
    if 0 < km < 1:
        x = lerp(1250, 150, km); y = lerp(330, 520, km)
        s.append(f"<line x1='{x:.0f}' y1='{y:.0f}' x2='{x + 520:.0f}' y2='{y - 90:.0f}' stroke='#ffb13d' stroke-width='16' stroke-linecap='round' opacity='0.5'/>"
                 f"<line x1='{x:.0f}' y1='{y:.0f}' x2='{x + 260:.0f}' y2='{y - 45:.0f}' stroke='#fff6c8' stroke-width='12' stroke-linecap='round'/>"
                 f"<circle cx='{x:.0f}' cy='{y:.0f}' r='26' fill='#fff1b0' stroke='#ff9a2e' stroke-width='8'/>")
    dens = lerp(0.35, 1.0, seg(t, m[4] - 0.2, m[4] + 1.5))
    s.append(polvo_estelar(t, dens, 1.0, 1.0 + 0.9 * seg(t, m[4] - 0.2, m[4] + 1.0)))
    s.append(ciudad(t, 720, "#2d2552"))
    # tejado inclinado de tejas con su canalón
    s.append(f"<path d='M-40 470 L1080 650 L1080 720 L-40 720 Z' fill='#c4503f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for r in range(4):
        y1 = 520 + r * 50
        s.append(f"<path d='M-40 {y1 - 20 + r * 6} " + " ".join(f"Q{-40 + i * 80 + 40} {y1 + 10 + r * 6 + i * 6.5:.0f} {-40 + (i + 1) * 80} {y1 - 20 + r * 6 + (i + 1) * 13:.0f}" for i in range(14))
                 + f"' fill='none' stroke='#8e3328' stroke-width='6' opacity='{0.0 if r * 50 + 520 < 470 else 0.9}'/>")
    s.append(f"<rect x='-40' y='714' width='1130' height='366' fill='#e4cfa8' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(5):
        s.append(f"<rect x='{80 + i * 200}' y='800' width='90' height='120' rx='8' fill='#ffd96a' stroke='{INK}' stroke-width='6'/>"
                 f"<line x1='{125 + i * 200}' y1='800' x2='{125 + i * 200}' y2='920' stroke='{INK}' stroke-width='5'/>")
    # canalón (media caña) y bajante
    s.append(f"<path d='M-50 700 L1100 700 Q1100 760 1060 760 L-50 760 Z' fill='#9aa3ad' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<rect x='1046' y='740' width='40' height='360' fill='#9aa3ad' stroke='{INK}' stroke-width='7'/>")
    for i in range(14):   # arenilla y bolitas en el canalón
        gx = 60 + i * 72 + (i % 3) * 9
        s.append(f"<circle cx='{gx}' cy='{712 + (i % 2) * 4}' r='{5 + i % 3}' fill='{'#2c2b36' if i % 4 == 1 else '#d9bf8c'}' stroke='{INK}' stroke-width='2'/>")
        if i % 4 == 1:
            s.append(chispa(gx + 4, 708, 9, "#ffffff", 0.5 + 0.5 * math.sin(t * 5 + i), t * 60))
    # Gotín resbala por el tejado hasta el canalón (frase 0)
    k = seg(t, 0.2, m[1] - 0.3)
    gx = lerp(140, 640, k); gy = lerp(470, 640, k) + (8 * math.sin(t * 2.4) if k >= 1 else 0)
    s.append(gotin(gx, gy, 0.75, t, ang=lerp(12, 0, seg(t, m[1] - 0.8, m[1] - 0.2)), mira=(1, 0.3) if t > m[1] else (0.6, 0.6),
                   boca=0.9 * seg(t, m[2] + 0.4, m[2] + 1.0) * (1 - seg(t, m[3] - 0.5, m[3])), aplasta=0.3 * seg(t, m[1] - 0.6, m[1] - 0.3) * (1 - seg(t, m[1] - 0.3, m[1]))))
    # lente sobre el canalón (frase 1): arenilla, una hoja y el micrometeorito
    ap = seg(t, m[1] + 0.2, m[1] + 1.0)
    cx, cy = 1420, 520
    if ap > 0:
        dentro = [f"<rect x='{cx - 320}' y='{cy - 320}' width='640' height='640' fill='#cfc0a0'/>"]
        for gx_, gy_, r, rot, col in GRANOS:
            dentro.append(f"<g transform='translate({cx + gx_ * 240:.0f},{cy + gy_ * 240:.0f}) rotate({rot:.0f})'>"
                          f"<path d='M{-r} {-r * 0.3:.0f} L{-r * 0.2:.0f} {-r} L{r} {-r * 0.4:.0f} L{r * 0.7:.0f} {r * 0.8:.0f} L{-r * 0.6:.0f} {r} Z' fill='{col}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/></g>")
        dentro.append(f"<path d='M{cx - 230} {cy + 150} Q{cx - 120} {cy + 60} {cx - 20} {cy + 170} Q{cx - 120} {cy + 230} {cx - 230} {cy + 150} Z' fill='#8a6a2a' stroke='{INK}' stroke-width='5'/>")
        # el micrometeorito: al hablar de su entrada se pone al rojo y luego se enfría
        calor = math.sin(math.pi * seg(t, m[2] + 0.4, m[2] + 3.6))
        dentro.append(esferula(cx + 10, cy - 20 + 6 * math.sin(t * 1.5), 105, t, calor, "pe"))
        # muchos más micrometeoritos al contar los 500 (frase 3)
        n = int(14 * seg(t, m[3] + 0.6, m[3] + 3.0))
        for i in range(n):
            a = i * 2.4
            dentro.append(esferula(cx + 200 * math.cos(a), cy + 200 * math.sin(a), 22 + (i % 3) * 5, t, 0, f"pe{i}"))
        s.append(lente(cx, cy, 300, ap, "".join(dentro), "lp", "#cfc0a0"))
        s.append(destellos(cx + 10, cy - 20, seg(t, m[1] + 0.8, m[1] + 2.2), 12, 200, "#ffffff"))
    s.append(flash(seg(t, m[4] + 0.1, m[4] + 0.8), "#fff2b0", 0.35))
    return "".join(s)


def agua_charca(t):
    s = [fondo("fc", "#86c4a0", "#2c5a48")]
    for i in range(5):
        x = 200 + i * 380 + 50 * math.sin(t * 0.4 + i)
        s.append(f"<path d='M{x - 40:.0f} 0 L{x + 60:.0f} 0 L{x + 220:.0f} {H} L{x + 40:.0f} {H} Z' fill='#ffffff' opacity='{0.10 + 0.05 * math.sin(t * 0.7 + i * 2):.2f}'/>")
    # juncos a los lados
    for i, bx in enumerate((40, 110, 1790, 1860, 1720)):
        sw = 20 * math.sin(t * 1.1 + i)
        s.append(f"<path d='M{bx} 1080 Q{bx + sw / 2:.0f} 600 {bx + sw:.0f} 200' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
                 f"<path d='M{bx} 1080 Q{bx + sw / 2:.0f} 600 {bx + sw:.0f} 200' fill='none' stroke='#5fae4f' stroke-width='12' stroke-linecap='round'/>")
    # partículas en suspensión
    for x, y, f, k in PUNTOS[:40]:
        yy = (y + t * 12) % 700 + 200
        s.append(f"<circle cx='{x + 10 * math.sin(t + f):.0f}' cy='{yy:.0f}' r='3' fill='#e8f6d8' opacity='0.35'/>")
    # barro del fondo
    s.append(f"<path d='M0 800 Q300 770 640 795 T1280 785 T1920 800 L1920 1080 L0 1080 Z' fill='#6b4a2f' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 900 Q320 880 660 898 T1300 890 T1920 905 L1920 1080 L0 1080 Z' fill='#553a24'/>")
    for i in range(9):
        s.append(f"<ellipse cx='{120 + i * 210}' cy='{820 + (i % 3) * 30}' rx='{22 + (i % 4) * 6}' ry='12' fill='#8a6a4a' stroke='{INK}' stroke-width='4'/>")
    return "".join(s)


def lineas_campo(t, k, ang=32):
    if k <= 0:
        return ""
    s = []
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    for i in range(6):
        x0, y0 = -200 + i * 360, 160
        L = 1400
        desp = (t * 80) % 60
        s.append(f"<line x1='{x0}' y1='{y0}' x2='{x0 + dx * L:.0f}' y2='{y0 + dy * L:.0f}' stroke='#ffe36b' stroke-width='5' stroke-dasharray='30 30' stroke-dashoffset='{-desp:.0f}' opacity='{0.65 * k:.2f}'/>")
        for j in range(3):
            ax, ay = x0 + dx * (300 + j * 420), y0 + dy * (300 + j * 420)
            s.append(f"<path transform='translate({ax:.0f},{ay:.0f}) rotate({ang})' d='M0 -12 L22 0 L0 12 Z' fill='#ffe36b' opacity='{0.8 * k:.2f}'/>")
    return "".join(s)


def brujula(x, y, s, ang, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<circle r='96' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/><circle r='80' fill='none' stroke='#e0c48a' stroke-width='6'/>"
            + "".join(f"<line x1='0' y1='-80' x2='0' y2='-66' stroke='{INK}' stroke-width='5' transform='rotate({a})'/>" for a in range(0, 360, 45))
            + f"<g transform='rotate({ang:.1f})'><path d='M0 -12 L74 0 L0 12 Z' fill='#e8382f' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<path d='M0 -12 L-74 0 L0 12 Z' fill='#f2efe8' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/></g>"
            f"<circle r='10' fill='{INK}'/></g>")


BACTS = [(620, 430, 30), (980, 560, 150), (1320, 420, 250), (760, 690, 100), (1180, 700, 300), (1560, 600, 200)]


def esc_brujula(t, dur, m):
    s = [agua_charca(t)]
    ang_campo = 32
    campo = seg(t, m[3] - 0.2, m[3] + 1.0)
    s.append(lineas_campo(t, campo, ang_campo))
    alinea = seg(t, m[1] - 0.3, m[1] + 1.5)
    baja = seg(t, m[3] + 0.6, m[4] + 2.0)
    for i, (bx, by, a0) in enumerate(BACTS):
        ang = lerp(a0 + 20 * math.sin(t * 0.8 + i), ang_campo, alinea)
        avance = (t * 40) % 200 * alinea
        x = bx + math.cos(math.radians(ang)) * avance * 0.4 + lerp(0, 160, baja) * math.cos(math.radians(ang_campo))
        y = by + math.sin(math.radians(ang)) * avance * 0.4 + lerp(0, 160, baja) * math.sin(math.radians(ang_campo))
        if i in (2, 5) and seg(t, m[2], m[2] + 0.3) * (1 - seg(t, m[3] - 0.4, m[3])) > 0:
            pass
        s.append(bacteria(x, y, 0.62, ang, t + i, ["#ff9a5a", "#ffb35a", "#ff8a7a"][i % 3], imanes=0.6 * seg(t, m[2], m[2] + 0.8)))
    # bacteria muerta (gris, sin moverse) que se alinea igual (frase 4)
    muerta = seg(t, m[4] - 0.4, m[4] + 0.4)
    if muerta > 0:
        gira = seg(t, m[4] + 0.6, m[4] + 2.6)
        s.append(bacteria(1420, 380, 0.75, lerp(-70, ang_campo, gira), 0, "#a8a2a0", viva=False, imanes=0.7 * gira, op=muerta))
        s.append(brujula(1720, 400, 0.9, lerp(-120, ang_campo, ease(gira)) + 8 * math.sin((t - m[4]) * 8) * (1 - gira), muerta))
        s.append(destellos(1420, 380, seg(t, m[4] + 2.4, m[4] + 3.8), 12, 200))
    # Gotín baja a la charca desde arriba
    k = seg(t, 0, 2.6)
    gx = lerp(320, 300, k); gy = lerp(-160, 470, k) + (10 * math.sin(t * 2) if k >= 1 else 0)
    s.append(burbujas(t, gx + 60, gy + 40, 6, 260, 0.8))
    s.append(gotin(gx, gy, 0.85, t, ang=5 * math.sin(t * 1.4), mira=(1, 0.3),
                   boca=0.9 * seg(t, m[4] + 0.6, m[4] + 1.2) * (1 - seg(t, m[4] + 3.0, m[4] + 3.6))))
    # lente: dentro de la bacteria, la fila de imanes (frase 2)
    ap = seg(t, m[2] - 0.1, m[2] + 0.8) * (1 - seg(t, m[3] + 0.6, m[3] + 1.3))
    if ap > 0:
        cx, cy = 1300, 500
        dentro = (f"<rect x='{cx - 300}' y='{cy - 300}' width='600' height='600' fill='#bfe3cf'/>"
                  + bacteria(cx, cy, 1.55, 0, t, "#ff9a5a", imanes=1.0, cola=True)
                  + brujula(cx, cy + 190, 0.55, 8 * math.sin(t * 2), 1.0))
        s.append(lente(cx, cy, 280, ap, dentro, "lb", "#bfe3cf"))
        s.append(destellos(cx, cy, seg(t, m[2] + 0.4, m[2] + 1.8), 12, 260, "#ff8aa0"))
    return "".join(s)


def esc_dover(t, dur, m):
    s = [fondo("fd", "#7fd0ff", "#e8f7ff")]
    s.append(f"<circle cx='300' cy='270' r='70' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nubes(t, 210))
    # mar
    ola = "".join(f"Q{60 + i * 120:.0f} {660 + 10 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 665 " for i in range(17))
    s.append("<defs><linearGradient id='md' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2aa0d8'/><stop offset='1' stop-color='#0b4f88'/></linearGradient></defs>")
    s.append(f"<path d='M0 665 {ola} L1920 1080 L0 1080 Z' fill='url(#md)' stroke='{INK}' stroke-width='{LW}'/>")
    # acantilados blancos con hierba arriba y bandas de sílex
    perfil = "M820 1080 L840 720 L870 560 L900 420 L960 380 L1120 360 L1320 372 L1520 350 L1720 366 L1920 352 L1920 1080 Z"
    s.append(f"<path d='{perfil}' fill='#f6f3ea' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i in range(6):
        y = 470 + i * 85
        s.append(f"<path d='M{880 - i * 6} {y} " + " ".join(f"L{900 + j * 110} {y + 8 * math.sin(j * 1.7 + i)}" for j in range(10)) + "' fill='none' stroke='#c9c2b0' stroke-width='5' stroke-dasharray='14 16'/>")
    for i in range(7):
        x = 960 + i * 140
        s.append(f"<path d='M{x} 400 L{x + 18} 560 L{x - 6} 720 L{x + 14} 900' fill='none' stroke='#dcd5c3' stroke-width='6'/>")
    s.append(f"<path d='M890 420 Q900 372 960 368 L1120 348 L1320 360 L1520 338 L1720 354 L1920 340 L1920 300 L1500 296 L1100 310 L930 330 Z' fill='#6cc24a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M840 1080 L850 760 Q920 800 1000 790 L1920 800 L1920 1080 Z' fill='#ffffff' opacity='0.0'/>")
    for i in range(3):   # gaviotas
        bx = (t * 70 + i * 450) % 2200 - 200; by = 420 + 50 * i + 12 * math.sin(t * 3 + i)
        w = 18 * math.sin(t * 8 + i)
        s.append(f"<path d='M{bx - 30:.0f} {by + w:.0f} Q{bx - 15:.0f} {by - 15:.0f} {bx:.0f} {by:.0f} Q{bx + 15:.0f} {by - 15:.0f} {bx + 30:.0f} {by + w:.0f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # flecha de altura (frase 1)
    fa = seg(t, m[1], m[1] + 1.2) * (1 - seg(t, m[2] - 0.3, m[2] + 0.3))
    if fa > 0:
        top = lerp(720, 370, fa)
        s.append(f"<g opacity='{min(1, fa * 2):.2f}'><line x1='770' y1='720' x2='770' y2='{top:.0f}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<line x1='770' y1='720' x2='770' y2='{top:.0f}' stroke='#ffd23f' stroke-width='8' stroke-linecap='round'/>"
                 f"<path d='M742 {top + 10:.0f} L770 {top - 26:.0f} L798 {top + 10:.0f} Z' fill='#ffd23f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<line x1='740' y1='720' x2='800' y2='720' stroke='{INK}' stroke-width='8'/></g>")
    # Gotín llega flotando por el mar
    k = seg(t, 0, 2.6)
    bucea = seg(t, m[5] + 0.4, dur)
    gx = lerp(-200, 420, k) + lerp(0, 120, bucea); gy = 600 + 12 * math.sin(t * 2.2) + lerp(0, 520, bucea)
    s.append(gotin(gx, gy, 0.8, t, ang=6 * math.sin(t * 1.8) + 25 * bucea, mira=(1, -0.3) if t < m[2] else (1, 0),
                   boca=0.9 * seg(t, m[2] + 0.4, m[2] + 1.0) * (1 - seg(t, m[3] + 1.5, m[3] + 2.0))))
    # lente sobre la tiza (frase 2): platitos -> algas vivas (frase 3) -> capas en el fondo (frase 4)
    ap = seg(t, m[2] - 0.1, m[2] + 0.8) * (1 - seg(t, m[5] - 0.2, m[5] + 0.5))
    if ap > 0:
        cx, cy = 1300, 560
        vivas = seg(t, m[3] - 0.1, m[3] + 0.9)
        capas = seg(t, m[4] + 0.3, m[4] + 4.0)
        dentro = [f"<rect x='{cx - 320}' y='{cy - 320}' width='640' height='640' fill='{mix('#efe9d6', '#7cc8ee', vivas)}'/>"]
        if vivas < 1:
            for i, (gx_, gy_, r, rot, col) in enumerate(GRANOS):
                dentro.append(cocolito(cx + gx_ * 250, cy + gy_ * 250, 30 + r, rot + t * 6, 1 - vivas))
        if vivas > 0:
            for i in range(5):
                a = i * 1.26 + t * 0.2
                hx = cx + 170 * math.cos(a) * (i % 2 * 0.5 + 0.6)
                hy = cy - 60 + 150 * math.sin(a) * 0.8 + lerp(0, 220, capas) * (0.6 + 0.1 * i)
                dentro.append(cocolitoforo(hx, hy, 58 - i * 4, t, rot=t * 25 + i * 40, op=vivas * (1 - seg(t, m[4] + 2.6, m[4] + 3.6))))
            # capas que crecen desde el fondo
            alto = 260 * capas
            for j in range(6):
                yb = cy + 320 - alto * (j + 1) / 6
                dentro.append(f"<rect x='{cx - 320}' y='{yb:.0f}' width='640' height='{alto / 6 + 2:.0f}' fill='{['#f6f3ea', '#ece4cf'][j % 2]}' opacity='{min(1, capas * 3):.2f}'/>")
                for q in range(7):
                    dentro.append(cocolito(cx - 280 + q * 95 + (j % 2) * 40, yb + alto / 12, 18, q * 40 + j * 20, min(1, capas * 3) * 0.9))
        s.append(lente(cx, cy, 290, ap, "".join(dentro), "ld", "#efe9d6"))
        s.append(flash(seg(t, m[3] - 0.1, m[3] + 0.6), "#ffffff", 0.35))
        s.append(destellos(cx, cy, seg(t, m[3], m[3] + 1.5), 14, 330))
    return "".join(s)


def agua_mar(t, p=0.2, id_="am"):
    top = mix("#4fc3ef", "#0a2c5c", p)
    bot = mix("#136fb4", "#020a1e", p)
    s = [fondo(id_, top, bot),
         f"<defs><linearGradient id='{id_}r' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff' stop-opacity='0.35'/><stop offset='1' stop-color='#fff' stop-opacity='0'/></linearGradient></defs>"]
    a = clamp(1 - p / 0.6)
    if a > 0:
        for i in range(6):
            x = 150 + i * 330 + 60 * math.sin(t * 0.4 + i)
            s.append(f"<path d='M{x - 40:.0f} 0 L{x + 60:.0f} 0 L{x + 260:.0f} {H} L{x + 60:.0f} {H} Z' fill='url(#{id_}r)' opacity='{a * (0.5 + 0.3 * math.sin(t * 0.7 + i * 2)):.2f}'/>")
    return "".join(s)


def esc_proclo(t, dur, m):
    s = [agua_mar(t, lerp(0.05, 0.25, seg(t, 0, dur)), "ap")]
    # puntitos verdes: aparecen (frase 1) y se multiplican (frase 3)
    n = int(lerp(0, 70, seg(t, m[1] - 0.2, m[1] + 2.5)) + lerp(0, 100, seg(t, m[3], m[3] + 3.0)))
    for x, y, f, k in PUNTOS[:n]:
        px = x + 16 * math.sin(t * 0.6 + f); py = y + 12 * math.sin(t * 0.8 + f * 2)
        s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{5 + 2 * k:.1f}' fill='#7be38a' stroke='#2f8f4a' stroke-width='2' opacity='0.9'/>")
    # oxígeno: burbujitas que suben de los puntos (frase 4)
    ox = seg(t, m[4] - 0.2, m[4] + 1.0)
    if ox > 0:
        for i, (x, y, f, k) in enumerate(PUNTOS[:40]):
            kk = (t * 0.5 + k) % 1
            s.append(f"<circle cx='{x + 8 * math.sin(t * 3 + f):.0f}' cy='{y - kk * 160:.0f}' r='{4 + 6 * kk:.1f}' fill='#e8fbff' fill-opacity='0.4' stroke='#ffffff' stroke-width='2.5' opacity='{ox * (1 - kk):.2f}'/>")
    # Gotín nada en el mar abierto
    k = seg(t, 0, 2.4)
    gx = lerp(-200, 360, k) + 20 * math.sin(t * 0.7); gy = 520 + 18 * math.sin(t * 1.5)
    s.append(burbujas(t, gx - 40, gy - 60, 5, 220, 0.7))
    s.append(gotin(gx, gy, 0.8, t, ang=8 * math.sin(t * 1.2), mira=(1, 0.2),
                   boca=0.9 * seg(t, m[1] + 0.6, m[1] + 1.2) * (1 - seg(t, m[2] - 0.4, m[2])), guino=(m[4] + 3.0 < t < m[4] + 3.4)))
    # lente: el proclorococo de cerca (frases 2 y 3)
    ap = seg(t, m[2] - 0.1, m[2] + 0.8) * (1 - seg(t, m[4] - 0.4, m[4] + 0.3))
    if ap > 0:
        cx, cy = 1300, 520
        dentro = [f"<rect x='{cx - 300}' y='{cy - 300}' width='600' height='600' fill='#bfeaff'/>"]
        for i, (dx, dy, r) in enumerate([(-120, -90, 78), (110, -40, 92), (-60, 140, 70), (170, 170, 56), (-210, 60, 48)]):
            px, py = cx + dx + 10 * math.sin(t + i), cy + dy + 10 * math.cos(t * 0.8 + i)
            dentro.append(proclo(px, py, r, t))
            dentro.append(burbujas(t, px + r * 0.6, py - r * 0.6, 4, 120, 0.6, i * 0.2, "#ffffff"))
        s.append(lente(cx, cy, 270, ap, "".join(dentro), "lq", "#bfeaff"))
        s.append(destellos(cx, cy, seg(t, m[2] + 0.2, m[2] + 1.6), 12, 300))
    # 10 burbujas de oxígeno: una de cada diez se ilumina de verde (frase 4)
    fila = seg(t, m[4] + 0.2, m[4] + 1.0)
    if fila > 0:
        verde = seg(t, m[4] + 1.6, m[4] + 2.3)
        for i in range(10):
            bx, by = 1020 + i * 82, 620 + 10 * math.sin(t * 3 + i)
            e = ease(clamp(fila * 1.5 - i * 0.05))
            if i == 9:
                s.append(f"<circle cx='{bx}' cy='{by:.0f}' r='{56 * e * (1 + 0.15 * verde):.0f}' fill='#9dff8a' opacity='{0.35 * verde:.2f}'/>")
            col = mix("#e8fbff", "#7be38a", verde) if i == 9 else "#e8fbff"
            s.append(f"<circle cx='{bx}' cy='{by:.0f}' r='{34 * e * (1 + 0.15 * verde * (i == 9)):.0f}' fill='{col}' fill-opacity='0.75' stroke='{INK}' stroke-width='5'/>"
                     f"<ellipse cx='{bx - 10}' cy='{by - 12:.0f}' rx='{9 * e:.0f}' ry='{5 * e:.0f}' fill='#ffffff'/>")
        s.append(destellos(1020 + 9 * 82, 620, seg(t, m[4] + 1.8, m[4] + 3.2), 10, 140, "#b8ff7a"))
    # algo más pequeño acecha (frase 5)
    som = seg(t, m[5], m[5] + 1.5)
    if som > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#020a1e' opacity='{0.35 * som:.2f}'/>")
        for i in range(5):
            s.append(fago(1100 + i * 160 + 30 * math.sin(t + i), 450 + (i % 2) * 180, 0.45, t, op=0.5 * som, col="#6a4a9a"))
    return "".join(s)


OX, OY = 230, 880          # la Tierra, abajo a la izquierda
FX, FY = 1760, 360         # hasta dónde llega la fila (a escala de cámara 1)


def espacio(t, z, k_linea):
    """Vista del espacio: la fila de virus sale de la Tierra y deja atrás unas 50 galaxias. z = zoom hacia la Tierra."""
    s = [fondo("fe", "#05061a", "#1d1046"), estrellas(t, 0.9, 1080)]
    g = []
    dx, dy = FX - OX, FY - OY
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    tx, ty = OX + dx * k_linea, OY + dy * k_linea
    for i, (u, v, sc, rot, col) in enumerate(GALAXIAS):
        p = 0.12 + 0.86 * (i + 0.5) / len(GALAXIAS)
        gx = OX + dx * p + nx * u * 230 * (0.4 + p)
        gy = OY + dy * p + ny * u * 230 * (0.4 + p)
        luz = seg(k_linea, p - 0.02, p + 0.04)
        g.append(galaxia(gx, gy, 0.22 + 0.22 * sc, rot + t * 12 * (1 if i % 2 else -1), col, 0.45 + 0.55 * luz, luz))
    g.append(f"<circle cx='{OX + 120}' cy='{OY - 150}' r='16' fill='#d9d6cf' stroke='{INK}' stroke-width='4'/>")
    if k_linea > 0:
        g.append(f"<line x1='{OX}' y1='{OY}' x2='{tx:.0f}' y2='{ty:.0f}' stroke='#c58cff' stroke-width='14' stroke-linecap='round' opacity='0.35'/>"
                 f"<line x1='{OX}' y1='{OY}' x2='{tx:.0f}' y2='{ty:.0f}' stroke='#f0dcff' stroke-width='5' stroke-dasharray='3 9' stroke-linecap='round'/>")
    g.append(f"<circle cx='{OX}' cy='{OY}' r='62' fill='#2f7fd8' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M{OX - 46} {OY - 16} Q{OX - 24} {OY - 46} {OX} {OY - 30} Q{OX + 16} {OY - 12} {OX - 8} {OY + 8} Q{OX - 32} {OY + 16} {OX - 46} {OY - 16} Z' fill='#5fc46a' stroke='{INK}' stroke-width='3'/>"
             f"<path d='M{OX + 20} {OY + 16} Q{OX + 46} {OY + 4} {OX + 50} {OY + 28} Q{OX + 34} {OY + 46} {OX + 16} {OY + 36} Z' fill='#5fc46a' stroke='{INK}' stroke-width='3'/>")
    s.append(f"<g transform='translate({OX},{OY}) scale({z:.4f}) translate({-OX},{-OY})'>{''.join(g)}</g>")
    return "".join(s), (OX + (tx - OX) * z, OY + (ty - OY) * z)


def esc_virus(t, dur, m):
    cambio = seg(t, m[4] + 0.8, m[4] + 1.8)
    s = []
    if cambio < 1:
        s.append(agua_mar(t, 0.55, "av"))
        # muchísimos virus pequeños (frases 1 y 3)
        n = int(lerp(0, 50, seg(t, m[1] - 0.2, m[1] + 2.0)) + lerp(0, 70, seg(t, m[3], m[3] + 2.5)))
        fila = seg(t, m[4] - 0.2, m[4] + 1.4)
        for i, (x, y, f, k) in enumerate(VIRUS[:n]):
            px = x + 20 * math.sin(t * 0.7 + f); py = y + 14 * math.cos(t * 0.6 + f)
            lx, ly = 960 + (i - 60) * 4, 900 - i * 9
            px, py = lerp(px, lx, ease(fila)), lerp(py, ly, ease(fila))
            s.append(fago(px, py, 0.32 + 0.1 * k, t, ang=20 * math.sin(t + f), col=["#c58cff", "#ff8ad8", "#8fd3ff"][i % 3], patas=0.6))
        # bacteria atacada por virus (frase 2)
        if t < m[3] + 1.5:
            ataque = seg(t, m[2] - 0.2, m[2] + 1.6)
            revienta = seg(t, m[2] + 2.4, m[2] + 3.0)
            bx, by = 1330, 610
            if revienta < 1:
                s.append(bacteria(bx, by + 8 * math.sin(t * 1.6), 1.35 * (1 + 0.15 * revienta), -8, t, "#ffb35a", op=1 - revienta))
            for j in range(3):
                ax, ay = bx - 140 + j * 140, by - 70
                vx, vy = lerp(ax + 60 * (j - 1), ax, ataque), lerp(ay - 360, ay - 70, ataque)
                if revienta < 1:
                    s.append(fago(vx, vy, 0.7, t, ang=lerp(30 * (j - 1), 0, ataque), op=1 - revienta))
            if revienta > 0:
                for j in range(12):
                    a = j / 12 * 2 * math.pi
                    d = 300 * ease(revienta)
                    s.append(fago(bx + d * math.cos(a), by + d * math.sin(a) * 0.7, 0.42, t, ang=math.degrees(a) + 90, op=1 - seg(t, m[3], m[3] + 1.5)))
                s.append(destellos(bx, by, revienta if revienta < 1 else seg(t, m[2] + 3.0, m[2] + 4.0), 12, 260, "#ffd0a0"))
        # Gotín se encoge (frase 0)
        enc = seg(t, 0.4, 2.4)
        gx, gy = lerp(380, 360, enc), 480 + 14 * math.sin(t * 1.8)
        s.append(gotin(gx, gy, lerp(0.95, 0.62, enc), t, ang=6 * math.sin(t * 1.4), mira=(1, 0.1),
                       boca=0.9 * seg(t, m[1] - 0.2, m[1] + 0.4) * (1 - seg(t, m[2] - 0.3, m[2] + 0.2))))
        if enc < 1:
            s.append(destellos(gx, gy, enc, 10, 160, "#ffffff"))
        if cambio > 0:
            s.append(f"<rect width='{W}' height='{H}' fill='#05061a' opacity='{cambio:.2f}'/>")
    if cambio > 0:
        kl = seg(t, m[4] + 1.2, m[5] + 5.0)
        z = lerp(2.4, 1.0, ease(seg(t, m[4] + 1.2, m[5] + 4.0)))
        esp, (tx, ty) = espacio(t, z, kl)
        s.append(f"<g opacity='{cambio:.2f}'>{esp}</g>")
        # Gotín cabalga en la punta de la fila
        s.append(fago(tx, ty, 0.42, t, ang=60, col="#e2b8ff", op=cambio * (kl > 0)))
        s.append(gotin(tx - 46, ty + 40, 0.36, t, ang=-20, mira=(1, -1), boca=0.8 * seg(t, m[5], m[5] + 0.6), op=cambio))
        s.append(flash(seg(t, m[5] + 0.2, m[5] + 0.9), "#ffffff", 0.3))
        s.append(destellos(tx, ty, seg((t - m[5]) % 1.6, 0.0, 1.0) if t > m[5] else 0, 10, 120, "#f0dcff"))
    return "".join(s)


def esc_final(t, dur, m):
    s = [fondo("ff", "#ff8a6b", "#ffd9a0")]
    s.append(f"<circle cx='960' cy='{lerp(560, 640, seg(t, 0, dur)):.0f}' r='120' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nubes(t, 140, "#ffe9dc"))
    ola = "".join(f"Q{60 + i * 120:.0f} {680 + 12 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 685 " for i in range(17))
    s.append("<defs><linearGradient id='mfin' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2a7fc0'/><stop offset='1' stop-color='#0b3d70'/></linearGradient></defs>")
    s.append(f"<path d='M0 685 {ola} L1920 1080 L0 1080 Z' fill='url(#mfin)' stroke='{INK}' stroke-width='{LW}'/>")
    # Gotín sube del mar al cielo (se evapora) y se queda flotando junto a su nube
    sube = seg(t, 0.3, 3.2)
    lx = lerp(520, 470, sube); ly = lerp(820, 470, sube) + 14 * math.sin(t * 2)
    for i in range(4):   # ondas de calor
        k = (t * 0.8 + i / 4) % 1
        s.append(f"<path d='M{lx - 60 + i * 40:.0f} {ly + 160 - k * 120:.0f} q10 -15 0 -30 q-10 -15 0 -30' fill='none' stroke='#ffffff' stroke-width='5' stroke-linecap='round' opacity='{0.7 * (1 - k) * (1 - seg(t, 3.2, 4.2)):.2f}'/>")
    s.append(f"<g transform='translate({lx - 10:.0f},{ly - 230:.0f}) scale(1.1)' opacity='{seg(t, 2.0, 3.4):.2f}'>"
             f"<path d='M-110 40 Q-120 -10 -70 -15 Q-60 -60 0 -55 Q50 -80 90 -40 Q140 -40 135 10 Q160 35 120 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    s.append(gotin(lx, ly, 0.85, t, ang=6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=(1, 0)))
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
    {"titulo": "¿Polvo de estrellas en tu tejado?", "escena": esc_intro, "susc": 2,
     "frases": ["¿Sabías que en el tejado de tu casa puede caer polvo de estrellas?",
                "Hoy nos encogemos hasta el mundo invisible, y la última parada te dejará con la boca abierta.",
                "Nos guía Gotín, una gotita de lluvia. ¡Suscríbete y allá vamos!"]},
    {"titulo": "1. Polvo de estrellas en el canalón", "escena": esc_polvo, "tarjeta": "CAPÍTULO 1 · POLVO DE ESTRELLAS",
     "frases": ["Primera parada: Gotín cae sobre un tejado y resbala hasta el canalón.",
                "Entre la arenilla hay unas bolitas negras y brillantes, pequeñas como un granito de arena fina.",
                "Son micrometeoritos: polvo del espacio que entró en el aire a unos doce kilómetros por segundo, ¡y se fundió!",
                "Unos científicos encontraron quinientos en canalones de París, Oslo y Berlín.",
                "Y cada año caen sobre la Tierra unas cinco mil doscientas toneladas de este polvo del espacio."],
     "grandes": {2: "12 km/s", 4: "5.200 TONELADAS"}},
    {"titulo": "2. Bacterias con brújula", "escena": esc_brujula, "tarjeta": "CAPÍTULO 2 · BACTERIAS CON BRÚJULA",
     "frases": ["El agua baja por la tubería, y Gotín acaba en una charca… ¡directo al barro!",
                "Aquí viven unas bacterias que nadan todas en la misma dirección.",
                "Su secreto: llevan dentro una fila de imanes diminutos, cristales de magnetita, como la aguja de una brújula.",
                "Así siguen el campo magnético de la Tierra, que las guía hacia el barro, donde hay el poco oxígeno que les gusta.",
                "Y la fila de imanes es tan buena que hasta una bacteria muerta se gira sola, ¡igual que una brújula!"],
     "grandes": {2: "¡IMANES!", 4: "¡UNA BRÚJULA VIVA!"}, "extra": 1.0},
    {"titulo": "3. Acantilados hechos de algas", "escena": esc_dover, "tarjeta": "CAPÍTULO 3 · ACANTILADOS DE ALGAS",
     "frases": ["Un río lleva a Gotín hasta el mar, junto a unos enormes acantilados blancos.",
                "Son los acantilados de Dover, en Inglaterra, y llegan a medir ciento diez metros de alto.",
                "Pero si miramos su tiza con un microscopio… ¡está hecha de platitos diminutos!",
                "Son cocolitos: las corazas de unas algas microscópicas que vivían en un mar de hace casi cien millones de años.",
                "Al morir se hundían, capa sobre capa… hasta formar estas montañas de tiza.",
                "Pero en el mar nos espera algo aún más pequeño… y muy importante para ti."],
     "grandes": {1: "110 METROS", 3: "¡ALGAS!"}},
    {"titulo": "4. El microbio que te da aire", "escena": esc_proclo, "tarjeta": "CAPÍTULO 4 · EL MICROBIO DEL AIRE",
     "frases": ["Gotín se zambulle en el mar abierto, donde el agua es azul y clarísima.",
                "Parece vacía… pero en un solo mililitro puede haber más de cien mil de estos puntitos verdes.",
                "Es el proclorococo, el ser vivo con fotosíntesis más abundante del planeta. ¡Y no se descubrió hasta mil novecientos ochenta y ocho!",
                "Mide menos de una milésima de milímetro, y en los océanos hay un tres seguido de veintisiete ceros.",
                "Con la luz del sol fabrica ¡hasta el diez por ciento del oxígeno de toda la fotosíntesis del planeta!",
                "Pero en esta misma agua se esconde algo todavía más pequeño… y muchísimo más numeroso."],
     "grandes": {1: "+100.000 EN 1 ml", 4: "HASTA EL 10 %"}},
    {"titulo": "5. Una fila más larga que 50 galaxias", "escena": esc_virus, "tarjeta": "CAPÍTULO 5 · LO MÁS NUMEROSO",
     "frases": ["Gotín se encoge todavía más… y aparecen unas navecitas con patas, como módulos lunares.",
                "¡Son virus! En cada mililitro de agua de mar suele haber más de diez millones.",
                "Tranquilo: atacan sobre todo a bacterias, no a personas. ¡Cada día acaban con hasta el cuarenta por ciento de las del mar!",
                "En todo el océano hay un uno seguido de treinta ceros.",
                "Y si los pusiéramos en fila, uno detrás de otro…",
                "¡la fila saldría de la Tierra y llegaría a diez millones de años luz, dejando atrás unas cincuenta galaxias!"],
     "grandes": {1: "+10 MILLONES", 3: "1 Y 30 CEROS", 5: "50 GALAXIAS"}, "extra": 2.0},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina el viaje de Gotín: el sol lo calienta, sube al cielo… ¡y vuelve a ser nube!",
                "Si te ha sorprendido, ayúdanos con un gesto pequeñito: suscríbete y activa la campanita.",
                "Cada día, una historia nueva llena de curiosidades. ¡No te la pierdas!",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
