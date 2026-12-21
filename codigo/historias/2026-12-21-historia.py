"""Episodio: "Un viaje por la Navidad más sorprendente" con Bolín, una bola de Navidad voladora con un lazo
por alas (personaje original).

Datos (verificados el 21-12-2026):
- El 16-12-1965, desde la Gemini 6, Wally Schirra y Tom Stafford avisaron a la Tierra de que veían un objeto
  que iba de norte a sur, muy bajo («very low»), y a continuación tocaron «Jingle Bells» («Navidad, Navidad»)
  con una armónica diminuta y unos cascabeles; lo habían ensayado sin decírselo a los de tierra. Fue la primera
  vez que se tocaron instrumentos musicales en el espacio (Smithsonian National Air and Space Museum «Tom
  Stafford's Jingle Bells and Wally Schirra's Harmonica» 2014; Smithsonian Magazine 11-12-2025).
- Navidad de 1882, Nueva York: Edward H. Johnson, socio de Edison, adornó el árbol de su casa con 80 bombillas
  rojas, blancas y azules; el árbol giraba unas seis veces por minuto y los colores se iban alternando; fue el
  primer árbol con luces eléctricas; antes se usaban velas, un peligro de incendio (Guinness World Records
  17-12-2026; Smithsonian Magazine «Untangling the History of Christmas Lights»).
- 1955: un niño que quería hablar con Papá Noel llamó por error al centro de defensa aérea CONAD (Colorado
  Springs), donde contestó el coronel Harry Shoup (no está claro si fue un número mal impreso en un anuncio o mal
  marcado); esa Nochebuena el centro anunció que seguía el trineo y NORAD lo hace cada año: más de 1.000
  voluntarios y unas 380.000 llamadas (Military Times 24-12-2025; Smithsonian NASM «Why NORAD Tracks Santa»;
  NPR 19-12-2014).
- Isla de Navidad (Australia, océano Índico): la bautizó el capitán inglés William Mynors el 25-12-1643; viven
  allí unos 100 millones de cangrejos rojos que, con las primeras lluvias, salen de la selva hacia el mar; se
  cortan carreteras y hay un puente para cangrejos (Christmas Island National Park «Amazing facts»; Discover
  Wildlife; History Hit).
- Tregua de Navidad de 1914: en Nochebuena los alemanes pusieron farolillos y arbolitos en sus trincheras y
  cantaron villancicos («Noche de Paz»); los británicos respondieron con otro; el día de Navidad se encontraron
  en tierra de nadie, se dieron la mano, intercambiaron comida, chocolate, botones… y algunos jugaron al fútbol
  de forma improvisada; no ocurrió en todas partes; se calcula que participaron unos 100.000 soldados (Imperial
  War Museums «The real story of the Christmas truce»; Smithsonian Magazine 2011; TIME 24-12-2014).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-21-historia"
TITULO = "Un viaje por la Navidad más sorprendente"
VOZ = "em_santa"
VELOCIDAD = 0.96
MUSICA = 10

W, H = 1920, 1080
rng = np.random.default_rng(1221)
NIEVE = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 8), rng.uniform(25, 60)) for _ in range(75)]
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 760), rng.uniform(1.5, 4.5), rng.uniform(0, 6.28)) for _ in range(110)]
CANGREJOS = sorted([(rng.uniform(560, 930), rng.uniform(0, 1700), rng.uniform(250, 340), rng.uniform(0, 6.28)) for _ in range(125)])
BOMBILLAS = [((i + 0.5) / 80, i * 2.39996) for i in range(80)]
COL_LUZ = ["#ff4b3e", "#ffd23f", "#4fd36b", "#4aa8ff", "#ff7ad1"]


# ================= piezas comunes =================
def grad(id_, top, bot, x=0, y=0, w=W, h=H):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect x='{x}' y='{y}' width='{w}' height='{h}' fill='url(#{id_})'/>")


def nieve(t, op=0.9, vel=1.0):
    return "".join(f"<circle cx='{x + 20 * math.sin(t * 0.8 + x):.0f}' cy='{(y + t * v * vel) % H:.0f}' r='{r:.1f}' fill='#fff' opacity='{op:.2f}'/>"
                   for x, y, r, v in NIEVE)


def estrellas(t, op=1.0):
    if op <= 0.01:
        return ""
    return "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{op * (0.55 + 0.45 * math.sin(t * 2.5 + f)):.2f}'/>"
                   for x, y, r, f in ESTRELLAS)


def estrella5(x, y, r, col="#ffd23f", ang=0.0, lw=6):
    p = " ".join(f"{(r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5):.1f},{-(r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5):.1f}" for i in range(10))
    b = f"stroke='{INK}' stroke-width='{lw}' stroke-linejoin='round'" if lw else ""
    return f"<polygon transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})' points='{p}' fill='{col}' {b}/>"


def destellos(cx, cy, k, n=12, r=220, col="#fff6a8"):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for i in range(n):
        a = i / n * 2 * math.pi
        d = r * (0.4 + 0.6 * k)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        e = 20 * (1 - k) + 7
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def halo(x, y, r, col, op):
    """Resplandor suave (degradado radial)."""
    i = "h" + col[1:]
    return (f"<defs><radialGradient id='{i}'><stop offset='0' stop-color='{col}' stop-opacity='1'/><stop offset='0.45' stop-color='{col}' stop-opacity='0.45'/><stop offset='1' stop-color='{col}' stop-opacity='0'/></radialGradient></defs>"
            f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * 1.15:.0f}' fill='url(#{i})' opacity='{clamp(op * 1.15):.2f}'/>")


def nota(x, y, s, col="#ffd23f", doble=False, op=1.0, ang=0.0):
    if doble:
        d = ("M-22 26 L-22 -30 L26 -42 L26 14", "<ellipse cx='-34' cy='28' rx='15' ry='11' transform='rotate(-18 -34 28)'/><ellipse cx='14' cy='16' rx='15' ry='11' transform='rotate(-18 14 16)'/>")
    else:
        d = ("M6 26 L6 -36 Q14 -16 30 -12", "<ellipse cx='-7' cy='28' rx='16' ry='12' transform='rotate(-18 -7 28)'/>")
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='{d[0]}' fill='none' stroke='{INK}' stroke-width='18' stroke-linecap='round' stroke-linejoin='round'/><g fill='{INK}' stroke='{INK}' stroke-width='11'>{d[1]}</g>"
            f"<path d='{d[0]}' fill='none' stroke='{col}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/><g fill='{col}'>{d[1]}</g></g>")


def chorro_notas(t, x0, y0, dx, dy, n=6, op=1.0, vel=0.35, s=1.0, cols=("#ffd23f", "#ff7ad1", "#7fe0ff", "#9cf07a")):
    if op <= 0.01:
        return ""
    out = []
    for i in range(n):
        k = (t * vel + i / n) % 1
        out.append(nota(x0 + dx * k + 26 * math.sin(k * 9 + i), y0 + dy * k + 22 * math.cos(k * 7 + i), s * (0.6 + 0.6 * k), cols[i % len(cols)],
                        i % 2 == 0, op * min(1, k * 6) * min(1, (1 - k) * 3), 12 * math.sin(t * 3 + i)))
    return "".join(out)


def bolin(x, y, s, t, ang=0.0, mira=(0.0, 0.0), boca="sonrisa", guino=False, cierra=False, estela=0.0, cuelga=False, tiembla=0.0):
    """Bolín: bola de Navidad verde azulada con banda dorada, tapón dorado, ojos grandes y un lazo rojo por alas."""
    x += tiembla * 4 * math.sin(t * 55)
    parp = 0.1 if (t % 3.6) < 0.13 or cierra else 1.0
    ala = 16 * math.sin(t * 15) if not cuelga else 0
    g = []
    if estela > 0.01:
        for i in range(12):
            k = i / 12
            g.append(estrella5(x - (90 + 300 * k) * s, y + 34 * s * math.sin(t * 6 - k * 7), (22 - 15 * k) * s, "#ffe27a", t * 90 + i * 40, 0).replace("<polygon", f"<polygon opacity='{estela * (1 - k):.2f}'"))
    g.append(f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>")
    for sg in (-1, 1):     # gran lazo atado al tapón: sus dos lazadas aletean como alas
        g.append(f"<g transform='scale({sg},1) translate(12,-96)'>"
                 f"<path d='M0 0 Q58 {8 + ala * 0.4:.0f} 96 {62 + ala * 0.5:.0f} L112 {30 + ala * 0.5:.0f} L142 {38 + ala * 0.6:.0f} Q98 -20 0 -12 Z' fill='#c92b24' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<g transform='rotate({-6 + ala:.1f})'><path d='M0 -4 L112 -58 Q150 -66 150 -24 Q150 22 112 14 Z' fill='#e8382f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M26 -12 L108 -42 Q128 -44 128 -22' fill='none' stroke='#ff8a7a' stroke-width='9' stroke-linecap='round'/>"
                 f"<path d='M22 -2 L84 -4' fill='none' stroke='#a81f19' stroke-width='7' stroke-linecap='round'/></g></g>")
    if cuelga:
        g.append(f"<path d='M0 -132 L0 -190' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='0' cy='-128' r='19' fill='none' stroke='{INK}' stroke-width='15'/><circle cx='0' cy='-128' r='19' fill='none' stroke='#ffd23f' stroke-width='6'/>")
    g.append(f"<path d='M-31 -86 L-27 -116 L27 -116 L31 -86 Z' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             "<path d='M-12 -110 L-13 -92 M8 -110 L9 -92' stroke='#d99a1c' stroke-width='6' stroke-linecap='round'/>"
             f"<rect x='-19' y='-116' width='38' height='34' rx='13' fill='#ff5a4a' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle r='96' fill='#1fa99b'/>"
             "<path d='M-94 22 Q0 62 94 22 L84 48 Q0 90 -84 48 Z' fill='#ffd23f'/>"
             "<path d='M-80 38 l16 15 l17 -8 l16 14 l17 -9 l16 11 l17 -12 l16 7 l17 -14 l14 1' fill='none' stroke='#e8382f' stroke-width='7' stroke-linejoin='round' stroke-linecap='round'/>"
             "<path d='M-74 -36 Q-62 -66 -34 -80' fill='none' stroke='#a8f2e4' stroke-width='13' stroke-linecap='round'/>"
             f"<path d='M96 0 A96 96 0 0 1 -40 87 A110 110 0 0 0 96 0 Z' fill='#0d6f6b' opacity='0.35'/>"
             f"<circle r='96' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    dx, dy = mira
    for i, ex in enumerate((-32, 34)):
        p = 0.1 if guino and i == 1 else parp
        g.append(f"<g transform='translate({ex},-26) scale(1,{p})'><ellipse rx='25' ry='29' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{dx * 9:.0f}' cy='{dy * 9 + 2:.0f}' r='14' fill='#1e2a38'/><circle cx='{dx * 9 - 5:.0f}' cy='{dy * 9 - 5:.0f}' r='5.5' fill='#fff'/></g>")
    g.append("<circle cx='-66' cy='8' r='12' fill='#ff9aa8' opacity='0.85'/><circle cx='68' cy='8' r='12' fill='#ff9aa8' opacity='0.85'/>")
    if boca == "o":
        g.append(f"<ellipse cx='1' cy='20' rx='11' ry='14' fill='#7a1f1a' stroke='{INK}' stroke-width='6'/>")
    elif boca == "susto":
        g.append(f"<path d='M-18 20 l9 -7 l9 7 l9 -7 l9 7' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-19 9 Q1 36 21 9 Z' fill='#7a1f1a' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def brazo(x0, y0, hx, hy, col, piel, codo=26, w=32):
    mx, my = (x0 + hx) / 2, (y0 + hy) / 2 + codo
    p = f"M{x0:.0f} {y0:.0f} Q{mx:.0f} {my:.0f} {hx:.0f} {hy:.0f}"
    return (f"<path d='{p}' fill='none' stroke='{INK}' stroke-width='{w + 14}' stroke-linecap='round'/>"
            f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='21' fill='{piel}' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M{x0:.0f} {y0:.0f} Q{mx:.0f} {my:.0f} {lerp(mx, hx, 0.72):.0f} {lerp(my, hy, 0.72):.0f}' fill='none' stroke='{col}' stroke-width='{w}' stroke-linecap='round'/>")


def gorro(tipo):
    if tipo == "britanico":     # gorra de plato caqui (en 1914 aún no llevaban casco de acero)
        return (f"<path d='M-70 -404 Q-78 -452 -20 -456 Q50 -462 74 -430 Q78 -412 62 -404 Z' fill='#a88f55' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                f"<rect x='-62' y='-412' width='124' height='22' rx='8' fill='#8a7340' stroke='{INK}' stroke-width='6'/>"
                f"<path d='M20 -392 Q66 -396 88 -376 Q56 -374 22 -380 Z' fill='#5a4726' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                f"<circle cx='26' cy='-428' r='9' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    if tipo == "aleman":        # casco con punta y funda de tela gris
        return (f"<path d='M-8 -462 L4 -508 L16 -462 Z' fill='#7f8d84' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                f"<path d='M-66 -388 Q-72 -466 4 -468 Q76 -466 68 -388 Z' fill='#9aa99f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                f"<path d='M16 -392 Q64 -396 90 -374 Q56 -372 20 -380 Z' fill='#6f7d74' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                f"<path d='M-66 -390 L68 -390' stroke='{INK}' stroke-width='6'/>")
    if tipo == "coronel":
        return (f"<path d='M-84 -412 Q-86 -458 0 -462 Q86 -458 86 -412 Z' fill='#35548a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                f"<rect x='-62' y='-416' width='126' height='24' rx='8' fill='#1f3560' stroke='{INK}' stroke-width='6'/>"
                f"<path d='M-10 -392 Q60 -398 84 -374 Q40 -372 -8 -380 Z' fill='#141c2c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                + estrella5(14, -432, 17, "#ffd23f", 0, 4))
    if tipo == "chistera":
        return (f"<path d='M-46 -402 L-52 -500 Q0 -512 54 -500 L48 -402 Z' fill='#2f2f3a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                f"<rect x='-48' y='-428' width='97' height='20' fill='#8a2f2f' stroke='{INK}' stroke-width='5'/>"
                f"<rect x='-80' y='-410' width='162' height='18' rx='9' fill='#2f2f3a' stroke='{INK}' stroke-width='7'/>")
    if tipo == "navidad":
        return (f"<path d='M-62 -398 Q-44 -486 30 -480 Q-2 -462 60 -398 Z' fill='#e8382f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                f"<rect x='-70' y='-414' width='138' height='28' rx='14' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                f"<path d='M20 -480 Q74 -486 80 -440' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'/><path d='M20 -480 Q74 -486 80 -440' fill='none' stroke='#e8382f' stroke-width='17' stroke-linecap='round'/>"
                f"<circle cx='80' cy='-428' r='17' fill='#fff' stroke='{INK}' stroke-width='6'/>")
    if tipo == "cascos":        # auriculares con micro
        return (f"<path d='M-62 -366 Q-62 -442 0 -442 Q62 -442 62 -366' fill='none' stroke='{INK}' stroke-width='15'/><path d='M-62 -366 Q-62 -442 0 -442 Q62 -442 62 -366' fill='none' stroke='#c9ced6' stroke-width='5'/>"
                f"<ellipse cx='-60' cy='-356' rx='15' ry='23' fill='#3a4456' stroke='{INK}' stroke-width='6'/>"
                f"<path d='M-56 -336 Q-40 -306 4 -316' fill='none' stroke='{INK}' stroke-width='7'/><circle cx='8' cy='-318' r='8' fill='#3a4456' stroke='{INK}' stroke-width='4'/>")
    return ""


def persona(x, y, s, t, d=1, ropa="#a08a55", pant="#8a7340", piel="#f3c9a0", pelo="#6b4428", tocado=None, manos=((-64, -130), (72, -130)),
            boca="sonrisa", bufanda=None, bigote=False, paso=None, cinto=None, botas="#3a2a20", corbata=None, medallas=False, codo=26,
            corto=False, melena=False, fase=0.0, objeto="", tiembla=0.0):
    """Persona de pie (x, y = suelo entre los pies). Mira hacia la derecha si d=1. Alto ~ 430*s."""
    x += tiembla * 3 * math.sin(t * 45 + fase * 3)
    parp = 0.12 if ((t + fase) % 3.4) < 0.13 else 1
    a = 24 * math.sin(paso) if paso is not None else 0
    bot = -5 * abs(math.sin(paso)) if paso is not None else 1.5 * math.sin(t * 2.2 + fase)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * d:.3f},{s:.3f})'>"]
    for sx, an in ((-1, a), (1, -a)):
        g.append(f"<g transform='rotate({an:.1f} {sx * 20} -130)'><path d='M{sx * 22 - 20} -140 L{sx * 22 - 17} -20 L{sx * 22 + 17} -20 L{sx * 22 + 20} -140 Z' fill='{pant}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M{sx * 22 - 20} -34 L{sx * 22 - 20} 0 L{sx * 22 + 36} 0 Q{sx * 22 + 36} -20 {sx * 22 + 18} -24 L{sx * 22 + 18} -36 Z' fill='{botas}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    g.append(f"<g transform='translate(0,{bot:.1f})'>")
    g.append(brazo(-48, -274, *manos[0], mix(ropa, "#000000", 0.14), piel, codo))
    bajo = -112 if corto else -88
    g.append(f"<path d='M-58 -296 Q0 -318 58 -296 Q70 -200 {68 if not corto else 60} {bajo} L{-68 if not corto else -60} {bajo} Q-70 -200 -58 -296 Z' fill='{ropa}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    if corbata:
        g.append(f"<path d='M-20 -304 L4 -276 L28 -304 Z' fill='#fff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/><path d='M4 -282 L-6 -210 L4 -192 L14 -210 Z' fill='{corbata}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    elif not corto:
        g.append("".join(f"<circle cx='6' cy='{cy}' r='6' fill='#ffd98a' stroke='{INK}' stroke-width='3'/>" for cy in (-250, -218, -150, -122)))
    if cinto:
        g.append(f"<rect x='-68' y='-190' width='136' height='22' fill='{cinto}' stroke='{INK}' stroke-width='6'/><rect x='-8' y='-194' width='30' height='30' rx='5' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    if medallas:
        for i, c in enumerate(("#e8382f", "#ffd23f", "#4aa8ff", "#4fd36b")):
            g.append(f"<rect x='{24 + (i % 2) * 17}' y='{-262 + (i // 2) * 13}' width='17' height='12' fill='{c}' stroke='{INK}' stroke-width='3'/>")
    g.append(f"<rect x='-20' y='-322' width='40' height='30' fill='{mix(piel, '#a0522d', 0.25)}' stroke='{INK}' stroke-width='6'/>")
    if melena:
        g.append(f"<path d='M-66 -380 Q-76 -290 -52 -286 L40 -290 Q66 -330 62 -380 Z' fill='{pelo}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='-364' rx='58' ry='62' fill='{piel}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-60 -360 Q-70 -432 -4 -432 Q64 -430 58 -372 Q34 -404 -8 -404 Q-34 -396 -40 -350 Q-52 -346 -60 -360 Z' fill='{pelo}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='-46' cy='-352' rx='11' ry='16' fill='{piel}' stroke='{INK}' stroke-width='5'/>")
    for ex in (0, 38):
        g.append(f"<g transform='translate({ex},-366) scale(1,{parp})'><ellipse rx='11' ry='14' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='3' cy='1' r='7' fill='{INK}'/></g>")
    g.append(f"<path d='M20 -358 Q34 -344 20 -342' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/><circle cx='-14' cy='-338' r='9' fill='#ff8a7a' opacity='0.6'/>")
    if boca == "canta":
        ab = 7 + 6 * abs(math.sin(t * 5 + fase))
        g.append(f"<ellipse cx='18' cy='-324' rx='12' ry='{ab:.0f}' fill='#7a1f1a' stroke='{INK}' stroke-width='5'/>")
    elif boca == "o":
        g.append(f"<ellipse cx='18' cy='-324' rx='9' ry='11' fill='#7a1f1a' stroke='{INK}' stroke-width='5'/>")
    elif boca == "seria":
        g.append(f"<path d='M6 -324 L32 -325' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    elif boca != "nada":
        g.append(f"<path d='M2 -330 Q18 -308 36 -331 Z' fill='#7a1f1a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    if bigote:
        g.append(f"<path d='M20 -338 Q4 -346 -8 -330 Q8 -326 20 -334 Q34 -326 48 -331 Q38 -346 20 -338 Z' fill='{pelo}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    if bufanda:
        g.append(f"<path d='M-46 -310 Q0 -284 48 -310 L50 -288 Q0 -262 -48 -288 Z' fill='{bufanda}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M-40 -290 L-46 -220 L-18 -220 L-16 -280 Z' fill='{bufanda}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(gorro(tocado))
    g.append(brazo(50, -272, *manos[1], ropa, piel, codo))
    g.append(objeto + "</g></g>")
    return "".join(g)


def soldado(x, y, s, t, lado, d=1, **k):
    if lado == "b":
        base = dict(ropa="#b39a5e", pant="#9a834c", pelo="#8a5a2e", tocado="britanico", bufanda="#4f7a4a", cinto="#6b4a2a")
    else:
        base = dict(ropa="#9fb0a6", pant="#87988e", pelo="#d9b45a", tocado="aleman", bufanda="#b8433a", cinto="#3f3a36")
    base.update(k)
    return persona(x, y, s, t, d, **base)


def abeto(x, base, s, t, luces=0.0, nevado=False, estrella=True, velas=False):
    """Abeto (de adorno) con luces de colores que parpadean."""
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.3f})'><rect x='-17' y='-50' width='34' height='52' fill='#7a4a2a' stroke='{INK}' stroke-width='7'/>"]
    pisos = ((150, -45, 150), (122, -140, 140), (94, -228, 128), (62, -308, 108))
    for w, y0, h in pisos:
        g.append(f"<path d='M{-w} {y0} Q{-w * 0.75:.0f} {y0 + 16} {-w * 0.5:.0f} {y0} T0 {y0 + 4} T{w * 0.5:.0f} {y0} T{w} {y0} Q{w * 0.35:.0f} {y0 - h * 0.5:.0f} 0 {y0 - h} Q{-w * 0.35:.0f} {y0 - h * 0.5:.0f} {-w} {y0} Z' fill='#2c8a4c' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>")
        if nevado:
            g.append(f"<path d='M{-w * 0.5:.0f} {y0 - h * 0.38:.0f} Q{-w * 0.2:.0f} {y0 - h * 0.7:.0f} 0 {y0 - h} Q{w * 0.2:.0f} {y0 - h * 0.7:.0f} {w * 0.5:.0f} {y0 - h * 0.38:.0f} Q{w * 0.25:.0f} {y0 - h * 0.25:.0f} 0 {y0 - h * 0.4:.0f} T{-w * 0.5:.0f} {y0 - h * 0.38:.0f} Z' fill='#f7fbff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    if luces > 0:
        i = 0
        for w, y0, h in pisos:
            for fx in (-0.72, -0.36, 0.02, 0.4, 0.74):
                px, py = fx * w, y0 - 12 - (1 - abs(fx)) * 18
                br = luces * (0.55 + 0.45 * math.sin(t * 4 + i * 2.1))
                c = COL_LUZ[i % 5]
                g.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='24' fill='{c}' opacity='{0.4 * br:.2f}'/><circle cx='{px:.0f}' cy='{py:.0f}' r='10' fill='{mix(mix(c, '#30343a', 0.6), c, br)}' stroke='{INK}' stroke-width='4'/>")
                i += 1
    if estrella:
        g.append((halo(0, -424, 95, "#fff2a0", 0.75 * luces) if luces > 0 else "") + estrella5(0, -424, 36, "#ffd23f", 6 * math.sin(t * 2), 7))
    return "".join(g) + "</g>"


def casita(x, base, w, h, col, techo, t, i=0):
    luz = "#ffe58a" if (int(t * 0.5) + i) % 7 else "#ffd166"
    g = [f"<rect x='{x}' y='{base - h}' width='{w}' height='{h}' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>",
         f"<path d='M{x - 22} {base - h} L{x + w / 2} {base - h - 110} L{x + w + 22} {base - h} Z' fill='{techo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M{x - 24} {base - h + 4} L{x + w / 2} {base - h - 118} L{x + w + 24} {base - h + 4} Q{x + w * 0.85:.0f} {base - h - 4} {x + w * 0.7:.0f} {base - h - 34} Q{x + w / 2} {base - h - 66} {x + w * 0.3:.0f} {base - h - 34} Q{x + w * 0.15:.0f} {base - h - 4} {x - 24} {base - h + 4} Z' fill='#f7fbff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"]
    for wx in (0.16, 0.6):
        g.append(f"<rect x='{x + w * wx:.0f}' y='{base - h + 36}' width='{w * 0.24:.0f}' height='{w * 0.26:.0f}' rx='6' fill='{luz}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='{x + w * 0.38:.0f}' y='{base - 82}' width='{w * 0.24:.0f}' height='82' rx='8' fill='#7a4a2a' stroke='{INK}' stroke-width='6'/>")
    return "".join(g)


def fundido(t, cortes, escenas, d=0.35):
    """Pasa de una subescena a otra (cortes[i] = segundo en que empieza la escena i+1)."""
    i = sum(1 for c in cortes if t >= c)
    out = escenas[i](t)
    if i < len(cortes) and cortes[i] - t < d:
        out += f"<g opacity='{1 - (cortes[i] - t) / d:.2f}'>{escenas[i + 1](t)}</g>"
    return out


# ================= capítulo 0: gancho =================
def pueblo(t, luces=1.0, xarbol=960, s=1.55):
    g = [grad("cpu", "#142052", "#5a6fc0"), estrellas(t, 0.9)]
    g.append("<path d='M0 700 Q300 560 620 660 T1240 640 T1920 620 L1920 1080 L0 1080 Z' fill='#8fa8de' stroke='" + INK + "' stroke-width='7'/>")
    for i, (x, w, h, c, te) in enumerate(((60, 210, 170, "#d9764a", "#8a3a2a"), (330, 190, 200, "#e8c05a", "#7a4a2a"), (1370, 200, 190, "#6aa8c8", "#3a5a7a"), (1640, 210, 165, "#d98aa0", "#8a3a5a"))):
        g.append(casita(x, 800, w, h, c, te, t, i))
    g.append(f"<path d='M0 800 Q480 760 960 790 T1920 790 L1920 1080 L0 1080 Z' fill='#f4f8ff' stroke='{INK}' stroke-width='{LW}'/>")
    if xarbol:
        g.append(halo(xarbol, 560, 420, "#ffe27a", 0.22 * luces) + abeto(xarbol, 850, s, t, luces, nevado=True))
    return "".join(g)


def esc_intro(t, dur, m):
    c1, c2 = m[1] - 0.25, m[3] - 0.1

    def tregua(t):
        z = 1.0 + 0.05 * t
        k = seg(t, 0, 1.3)
        g = [grad("cin", "#0f1a45", "#4a63ad"), estrellas(t), halo(960, 250, 260, "#fff2a0", 0.5 + 0.1 * math.sin(t * 3)), estrella5(960, 250, 62, "#fff0a0", t * 12, 7)]
        g.append(f"<path d='M0 790 Q480 740 960 780 T1920 770 L1920 1080 L0 1080 Z' fill='#e6eeff' stroke='{INK}' stroke-width='{LW}'/>")
        for px, sc in ((170, 0.55), (330, 0.4), (1600, 0.4), (1770, 0.55)):
            g.append(abeto(px, 815, sc, t, 1.0, nevado=True, estrella=False))
        xb, xa = lerp(560, 838, k), lerp(1360, 1082, k)
        mano = (lerp(70, 116, k), lerp(-150, -205 + 8 * math.sin(t * 9) * k, k))
        p = t * 9 if k < 1 else None
        g.append(soldado(xb, 860, 1.12, t, "b", 1, paso=p, manos=((-64, -130), mano), codo=14))
        g.append(soldado(xa, 860, 1.12, t, "a", -1, paso=p, manos=((-64, -130), mano), codo=14, fase=1.4))
        g.append(destellos(960, 625, seg(t, 1.2, 2.8), 14, 280))
        return f"<g transform='translate(960,600) scale({z:.3f}) translate(-960,-600)'>{''.join(g)}</g>" + nieve(t, 0.8)

    def arbol(t):
        sale = seg(t, m[2] - 0.5, m[2] + 1.2)
        z = lerp(1.35, 1.0, seg(t, c1, c1 + 1.6))
        bx, by = lerp(1120, 590, sale), lerp(560, 470, sale) + 14 * math.sin(t * 2.4) * sale
        s_ = lerp(0.72, 1.55, sale)
        g = pueblo(t) + bolin(bx, by, s_, t, ang=(9 * math.sin(t * 3)) * (1 - sale) + 5 * math.sin(t * 2) * sale, cuelga=sale < 0.05,
                              mira=(0.4, 0.1), boca="sonrisa" if sale > 0.3 else "o", guino=m[2] + 1.9 < t < m[2] + 2.3) \
            + destellos(590, 470, seg(t, m[2] + 0.7, m[2] + 2.0), 14, 330)
        return f"<g transform='translate(1000,560) scale({z:.3f}) translate(-1000,-560)'>{g}</g>" + nieve(t, 0.8)

    def tunel(t):
        k = t - c2
        g = [f"<rect width='{W}' height='{H}' fill='#1b1450'/>", halo(1150, 520, 700, "#7a4ad0", 0.6)]
        for i in range(16):      # espirales de estrellas doradas
            for j in range(9):
                r = ((j / 9 + k * 0.22 + (i % 2) * 0.05) % 1) ** 1.7 * 1300
                a = i * math.pi / 8 + r * 0.0026 - k * 1.1
                g.append(estrella5(1150 + r * math.cos(a), 520 + r * 0.62 * math.sin(a), 6 + r * 0.028, COL_LUZ[(i + j) % 5] if j % 3 == 0 else "#ffe27a", k * 120 + j * 30, 0))
        g.append(halo(1150, 520, 190, "#fff6c8", 0.9))
        va = seg(t, dur - 1.4, dur)
        bx, by = lerp(520, 1150, va), lerp(590, 520, va) + 24 * math.sin(t * 4)
        g.append(bolin(bx, by, lerp(1.45, 0.15, va), t, ang=8 * math.sin(t * 3.4) + 360 * va, mira=(1, -0.2), estela=1 - va, guino=m[3] + 0.6 < t < m[3] + 1.0))
        return "".join(g)
    return fundido(t, [c1, c2], [tregua, arbol, tunel], 0.25)


# ================= capítulo 1: música en el espacio =================
def tierra_abajo(t, top=790, R=2300, id_="tc1"):
    cy = top + R
    s = [f"<defs><clipPath id='{id_}'><circle cx='960' cy='{cy}' r='{R}'/></clipPath></defs>",
         f"<circle cx='960' cy='{cy}' r='{R + 60}' fill='#8fd8ff' opacity='0.18'/><circle cx='960' cy='{cy}' r='{R + 26}' fill='#8fd8ff' opacity='0.35'/>",
         f"<circle cx='960' cy='{cy}' r='{R}' fill='#2d8fe0'/><g clip-path='url(#{id_})'>"]
    d = t * 22
    for i, (ux, uy, rx, ry) in enumerate(((0, 90, 250, 60), (720, 130, 320, 80), (1350, 70, 210, 50), (1900, 150, 340, 90), (2400, 100, 230, 70))):
        x = (ux - d) % 2600 - 300
        s.append(f"<path transform='translate({x:.0f},{top + uy}) scale({rx / 100:.2f},{ry / 60:.2f})' d='M-90 0 Q-80 -40 -30 -34 Q0 -60 40 -36 Q95 -30 88 6 Q60 40 20 28 Q-30 50 -60 26 Q-96 24 -90 0 Z' fill='#5cbf5a' stroke='{INK}' stroke-width='2.5'/>")
    for i in range(7):
        x = (i * 330 - t * 34) % 2300 - 200
        s.append(f"<ellipse cx='{x:.0f}' cy='{top + 50 + (i * 53) % 130}' rx='{110 + (i * 37) % 70}' ry='16' fill='#fff' opacity='0.85'/>")
    return "".join(s) + f"</g><circle cx='960' cy='{cy}' r='{R}' fill='none' stroke='{INK}' stroke-width='{LW}'/>"


def capsula(x, y, s, t, ang=0.0):
    """Cápsula de dos plazas de los años 60: módulo blanco detrás, cono oscuro delante y dos ventanillas."""
    f = 0.5 + 0.5 * math.sin(t * 6)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>",
         f"<path d='M-250 -128 L-60 -100 L-60 100 L-250 128 Z' fill='#f1f2ee' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M-172 -116 L-172 116 M-112 -107 L-112 107' stroke='#b9bfc8' stroke-width='7'/><rect x='-244' y='-20' width='60' height='40' rx='6' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>",
         f"<path d='M-60 -100 L128 -50 L128 50 L-60 100 Z' fill='#4a5266' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M-60 58 L128 28 L128 50 L-60 100 Z' fill='#363c4e'/>",
         f"<path d='M128 -46 L206 -40 L206 40 L128 46 Z' fill='#7a8296' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/><path d='M206 -30 Q232 0 206 30 Z' fill='#d9dde3' stroke='{INK}' stroke-width='7'/>",
         f"<path d='M-30 -56 L62 -36 Q70 -6 40 -8 L-22 -14 Q-36 -30 -30 -56 Z' fill='#ffe9a0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>",
         f"<path d='M-26 14 L42 14 Q66 14 58 38 L-22 52 Q-38 34 -26 14 Z' fill='#ffe9a0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>",
         f"<circle cx='160' cy='0' r='11' fill='{mix('#7a2a2a', '#ff5a4a', f)}' stroke='{INK}' stroke-width='4'/></g>"]
    return "".join(g)


def astro_cabina(x, y, s, t, manos, sopla=False, fase=0.0, objeto="", mira=1):
    """Astronauta sentado, de cintura para arriba, con el casco abierto."""
    parp = 0.12 if ((t + fase) % 3.2) < 0.13 else 1
    m1, m2 = manos
    traje = "#c3cad6"
    g = [f"<g transform='translate({x:.1f},{y + 6 * math.sin(t * 2 + fase):.1f}) scale({s:.3f})'>",
         f"<rect x='-150' y='-190' width='300' height='500' rx='50' fill='#5a3f3a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<path d='M-118 300 L-108 60 Q-96 0 0 0 Q96 0 108 60 L118 300 Z' fill='{traje}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M-40 4 L-30 300 M40 4 L30 300' stroke='#8a93a3' stroke-width='9'/><rect x='-30' y='110' width='60' height='44' rx='8' fill='#8a93a3' stroke='{INK}' stroke-width='6'/>",
         f"<circle cx='0' cy='-108' r='124' fill='#f4f4f0' stroke='{INK}' stroke-width='{LW}'/><path d='M-100 -172 Q0 -270 100 -172' fill='none' stroke='#9fd4f0' stroke-width='22' stroke-linecap='round'/>",
         f"<ellipse cx='0' cy='-92' rx='88' ry='92' fill='#3a4152' stroke='{INK}' stroke-width='6'/><ellipse cx='0' cy='-88' rx='72' ry='78' fill='#f3c9a0' stroke='{INK}' stroke-width='7'/>",
         f"<path d='M-70 -104 Q-66 -164 0 -164 Q66 -164 70 -104 Q30 -140 -10 -134 Q-46 -130 -70 -104 Z' fill='{'#7a4e2a' if fase else '#4a3626'}' stroke='{INK}' stroke-width='5'/>"]
    for ex in (-28, 28):
        g.append(f"<g transform='translate({ex},-92) scale(1,{parp})'><ellipse rx='14' ry='17' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='{4 * mira}' cy='1' r='8' fill='{INK}'/></g>")
    inf = 1 + 0.25 * abs(math.sin(t * 6)) if sopla else 1
    g.append(f"<circle cx='-46' cy='-58' r='{13 * inf:.0f}' fill='#ff8a7a' opacity='0.65'/><circle cx='46' cy='-58' r='{13 * inf:.0f}' fill='#ff8a7a' opacity='0.65'/>")
    if not sopla:
        g.append(f"<path d='M-26 -58 Q0 -22 26 -58 Z' fill='#7a1f1a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    if sopla:                      # armónica diminuta entre las manos
        o = 7 * math.sin(t * 7)
        g.append(f"<g transform='translate({o:.1f},0)'><rect x='-44' y='-62' width='88' height='32' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
                 + "".join(f"<rect x='{-34 + i * 18}' y='-54' width='11' height='14' fill='{INK}'/>" for i in range(4)) + "</g>")
        m1, m2 = (m1[0] + o, m1[1]), (m2[0] + o, m2[1])
    g.append(brazo(-96, 70, *m1, traje, "#e9e9e4", 60, 46) + brazo(96, 70, *m2, traje, "#e9e9e4", 60, 46))
    return "".join(g) + objeto + "</g>"


def cascabeles(x, y, t):
    a = 24 * math.sin(t * 13)
    g = [f"<g transform='translate({x:.0f},{y:.0f}) rotate({a:.1f})'><path d='M0 -8 Q34 30 0 66 Q-34 30 0 -8' fill='none' stroke='{INK}' stroke-width='16'/><path d='M0 -8 Q34 30 0 66 Q-34 30 0 -8' fill='none' stroke='#e8382f' stroke-width='8'/>"]
    for bx, by in ((22, 14), (24, 48), (0, 72), (-24, 48), (-22, 14)):
        g.append(f"<circle cx='{bx}' cy='{by}' r='17' fill='#ffd23f' stroke='{INK}' stroke-width='6'/><path d='M{bx - 9} {by + 4} L{bx + 9} {by + 4}' stroke='{INK}' stroke-width='4'/><circle cx='{bx - 5}' cy='{by - 6}' r='4' fill='#fff6c8'/>")
    return "".join(g) + "</g>"


def platillo(x, y, s, t, op):
    luces = "".join(f"<circle cx='{-78 + i * 39}' cy='{16 - abs(i - 2) * 3}' r='9' fill='{COL_LUZ[(i + int(t * 6)) % 5]}'/>" for i in range(5))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'><path d='M-56 -8 Q-50 -72 0 -72 Q50 -72 56 -8 Z' fill='#9cf0d8' stroke='#0c2a30' stroke-width='7'/>"
            f"<ellipse cx='0' cy='8' rx='120' ry='30' fill='#c9ced6' stroke='#0c2a30' stroke-width='7'/>{luces}</g>")


def esc_espacio(t, dur, m):
    def fuera(t):
        fin = t > m[4]
        g = [grad("ce1", "#070b22", "#1a2a5e"), estrellas(t), tierra_abajo(t)]
        x = lerp(-300, 900, seg(t, 0, 3.4)) + 24 * math.sin(t * 0.6) if not fin else 960
        y = 510 + 16 * math.sin(t * 0.9)
        g.append(f"<circle cx='330' cy='300' r='74' fill='#f3efdc' stroke='{INK}' stroke-width='{LW}'/><circle cx='308' cy='284' r='15' fill='#d6cfb4'/><circle cx='350' cy='320' r='21' fill='#d6cfb4'/><circle cx='352' cy='270' r='9' fill='#d6cfb4'/>" if False else "")
        g.append(capsula(x, y, 1.25, t, 4 * math.sin(t * 0.7)))
        if not fin:
            ob = seg(t, m[1] + 0.8, m[2] + 0.2)      # el «objeto extraño»: una luz que cruza muy baja
            if ob > 0:
                ox, oy = lerp(1880, 1330, ob), lerp(330, 760, ob)
                for i in range(10):
                    kk = max(0, ob - i * 0.03)
                    g.append(f"<circle cx='{lerp(1880, 1330, kk):.0f}' cy='{lerp(330, 760, kk):.0f}' r='{18 - i * 1.6:.0f}' fill='#ff9a5a' opacity='{0.6 - i * 0.055:.2f}'/>")
                g.append(halo(ox, oy, 90, "#ffd27a", 0.7) + f"<circle cx='{ox:.0f}' cy='{oy:.0f}' r='{17 + 5 * math.sin(t * 12):.0f}' fill='#fff6c8' stroke='#ff6a3a' stroke-width='6'/>")
            bk = seg(t, 1.2, 3.6)
            g.append(bolin(lerp(-200, 430, bk), 640 + 18 * math.sin(t * 1.8), 0.72, t, ang=6 * math.sin(t * 1.5), mira=(1, -0.2 + 0.6 * ob), boca="o" if ob > 0.1 else "sonrisa", estela=1 - bk))
        else:
            g.append(chorro_notas(t, 1010, 450, -760, -60, 7, 1.0, 0.3, 1.25) + chorro_notas(t + 1, 1030, 460, 760, -10, 7, 1.0, 0.3, 1.25))
            g.append(bolin(420, 640 + 40 * abs(math.sin(t * 4)), 0.95, t, ang=16 * math.sin(t * 4), mira=(0.8, -0.3)))
            g.append(f"<g transform='translate(1500,660)'>{cascabeles(0, 0, t).replace('translate(0,0)', 'scale(1.7)')}</g>")
            g.append(destellos(960, 510, seg(t, m[5] + 0.2, m[5] + 2.0), 16, 430))
        return "".join(g)

    def control(t):
        z = lerp(1.0, 1.08, seg(t, m[2] - 0.3, m[3]))
        g = [grad("ce2", "#2c3b52", "#46587a"), f"<rect x='420' y='215' width='1080' height='420' rx='26' fill='#0c2a30' stroke='{INK}' stroke-width='12'/>"]
        for i in range(1, 8):
            g.append(f"<path d='M{420 + i * 135} 221 L{420 + i * 135} 629' stroke='#1d5a5a' stroke-width='4'/>")
        for i in range(1, 4):
            g.append(f"<path d='M426 {215 + i * 105} L1494 {215 + i * 105}' stroke='#1d5a5a' stroke-width='4'/>")
        g.append("<path d='M426 600 Q960 470 1494 600 L1494 629 L426 629 Z' fill='#2f8a7a'/>")
        g.append(platillo(960 + 130 * math.sin(t * 1.1), 430 + 24 * math.sin(t * 2.3), 1.35, t, 0.65 + 0.35 * abs(math.sin(t * 5))))
        for i, (px, ro) in enumerate(((330, "#f2efe6"), (960, "#dfe9f5"), (1590, "#f2efe6"))):
            g.append(persona(px, 1120, 1.12, t, -1 if px > 960 else 1, ropa=ro, pant="#4a5266", pelo=("#4a3626", "#8a5a2e", "#2f2a28")[i], piel=("#f3c9a0", "#c98a5a", "#f0c090")[i], tocado="cascos", boca="o",
                             corbata=("#8a2f2f", "#2f4a8a", "#3a6a4a")[i], fase=i * 1.1, manos=((-80, -190), (86, -200 if i != 1 else -330)), corto=True, codo=34))
        for px in (330, 960, 1590):
            g.append(f"<rect x='{px - 260}' y='900' width='520' height='220' rx='16' fill='#8f9db3' stroke='{INK}' stroke-width='{LW}'/>"
                     + "".join(f"<circle cx='{px - 200 + i * 57}' cy='936' r='12' fill='{COL_LUZ[(i + int(t * 4) + px) % 5]}' stroke='{INK}' stroke-width='4'/>" for i in range(8)))
        return f"<g transform='translate(960,520) scale({z:.3f}) translate(-960,-520)'>{''.join(g)}</g>"

    def cabina(t):
        z = lerp(1.12, 1.0, seg(t, m[3] - 0.3, m[3] + 2.0))
        g = [grad("ce3", "#39435a", "#566380")]
        for px in (560, 1360):
            g.append(f"<path d='M{px - 190} 250 Q{px} 190 {px + 190} 250 L{px + 165} 400 L{px - 165} 400 Z' fill='#0b1030' stroke='{INK}' stroke-width='14' stroke-linejoin='round'/>"
                     + "".join(f"<circle cx='{px - 130 + (i * 53) % 260}' cy='{258 + (i * 31) % 110}' r='3.5' fill='#fff' opacity='{0.5 + 0.5 * math.sin(t * 3 + i):.2f}'/>" for i in range(10)))
        for i in range(36):
            bx, by = 800 + (i % 6) * 64, 250 + (i // 6) * 52
            if 800 <= bx <= 1130:
                g.append(f"<circle cx='{bx}' cy='{by}' r='13' fill='{COL_LUZ[(i * 7 + int(t * 3 + i * 0.7)) % 5] if (i + int(t * 2)) % 3 == 0 else '#2b3245'}' stroke='{INK}' stroke-width='5'/>")
        g.append(astro_cabina(600, 700, 1.15, t, ((-58, -22), (58, -22)), sopla=True, fase=0.0, mira=1))
        my = -70 + 26 * math.sin(t * 13)
        g.append(astro_cabina(1320, 700, 1.15, t, ((-150, 150), (168, my)), fase=1.3, objeto=cascabeles(168, my + 20, t), mira=-1))
        g.append(chorro_notas(t, 640, 600, 420, -300, 6, seg(t, m[3], m[3] + 0.5), 0.4, 1.1) + chorro_notas(t + 0.7, 1440, 560, 330, -290, 5, seg(t, m[3], m[3] + 0.5), 0.4, 1.0))
        g.append(bolin(960, 730 + 16 * math.sin(t * 5), 0.72, t, ang=14 * math.sin(t * 5), mira=(-0.8 if math.sin(t * 1.3) > 0 else 0.8, -0.3)))
        g.append(destellos(600, 640, seg(t, m[3] + 0.8, m[3] + 2.2), 14, 300))
        return f"<g transform='translate(960,560) scale({z:.3f}) translate(-960,-560)'>{''.join(g)}</g>"
    return fundido(t, [m[2] - 0.2, m[3] - 0.15, m[5] - 0.2], [fuera, control, cabina, fuera])


# ================= capítulo 2: el primer árbol eléctrico =================
def farola(x, base, t):
    return (halo(x, base - 330, 120, "#ffe27a", 0.4 + 0.05 * math.sin(t * 9 + x))
            + f"<path d='M{x} {base} L{x} {base - 290}' stroke='{INK}' stroke-width='22' stroke-linecap='round'/><path d='M{x} {base} L{x} {base - 290}' stroke='#3f4a5a' stroke-width='10' stroke-linecap='round'/>"
            f"<path d='M{x - 28} {base - 366} L{x + 28} {base - 366} L{x + 19} {base - 296} L{x - 19} {base - 296} Z' fill='#fff0a8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M{x - 36} {base - 364} L{x} {base - 396} L{x + 36} {base - 364} Z' fill='#3f4a5a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")


def arbol_1882(x, base, t, velas, luces, giro, encendidas=80):
    """Árbol sobre una caja; con velas (antes) o con 80 bombillas que giran con el árbol."""
    s = 1.42
    g = [f"<rect x='{x - 105}' y='{base - 62}' width='210' height='66' rx='8' fill='#a8683a' stroke='{INK}' stroke-width='{LW}'/><path d='M{x - 105} {base - 30} L{x + 105} {base - 30}' stroke='{INK}' stroke-width='5'/>",
         abeto(x, base - 58, s, t, 0, estrella=False)]
    top, bot = base - 58 - 400 * s, base - 58 - 58 * s
    if velas > 0:
        for i, (fx, fy) in enumerate(((-0.8, 0.96), (-0.32, 0.93), (0.3, 0.95), (0.82, 0.97), (-0.6, 0.7), (0.05, 0.68), (0.62, 0.71), (-0.42, 0.45), (0.42, 0.46), (0, 0.27))):
            px, py = x + fx * 200 * (0.22 + 0.78 * fy), lerp(top, bot, fy) - 6
            fl = 1 + 0.25 * math.sin(t * 11 + i * 2)
            g.append(f"<g opacity='{velas:.2f}'><circle cx='{px:.0f}' cy='{py - 52:.0f}' r='{34 * fl:.0f}' fill='#ffb84a' opacity='0.35'/><rect x='{px - 8:.0f}' y='{py - 34:.0f}' width='16' height='38' rx='4' fill='#fff6e0' stroke='{INK}' stroke-width='5'/>"
                     f"<path d='M{px:.0f} {py - 72 * fl ** 0.5:.0f} Q{px + 15:.0f} {py - 48:.0f} {px:.0f} {py - 37:.0f} Q{px - 15:.0f} {py - 48:.0f} {px:.0f} {py - 72 * fl ** 0.5:.0f} Z' fill='#ffd23f' stroke='#e8702a' stroke-width='5'/></g>")
    if luces > 0:
        for i, (h, f) in enumerate(BOMBILLAS):
            a = f + giro
            if math.cos(a) < -0.05 or i >= encendidas:
                continue
            fy = 0.1 + 0.88 * math.sqrt(h)
            px, py = x + math.sin(a) * 205 * (0.12 + 0.86 * fy), lerp(top, bot, fy) + 10 * math.cos(a)
            c = ("#ff4b3e", "#ffffff", "#4a9cff")[i % 3]
            br = 1.0 if giro < 0.2 else (1.0 if (i % 3) == int(giro / 0.7) % 3 else 0.45)
            g.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='30' fill='{c}' opacity='{0.42 * br * luces:.2f}'/><ellipse cx='{px:.0f}' cy='{py:.0f}' rx='11' ry='14' fill='{mix(mix(c, '#20304a', 0.45), c, br)}' stroke='{INK}' stroke-width='4'/><circle cx='{px - 3:.0f}' cy='{py - 5:.0f}' r='3' fill='#fff'/>")
    g.append(estrella5(x, top - 26, 42, "#ffd23f", 0, 8))
    return "".join(g)


def esc_luces(t, dur, m):
    def calle(t):
        g = [grad("cl1", "#2a2f6a", "#c98aa8"), estrellas(t, 0.6)]
        for i in range(7):      # casas de piedra marrón con escalinata
            x = -60 + i * 290 - t * 14
            h = 470 + (i * 37) % 70
            c = ("#a8583a", "#8f4a3a", "#b86a48")[i % 3]
            g.append(f"<rect x='{x:.0f}' y='{820 - h}' width='280' height='{h}' fill='{c}' stroke='{INK}' stroke-width='{LW}'/><rect x='{x - 8:.0f}' y='{800 - h}' width='296' height='30' rx='5' fill='#6a3428' stroke='{INK}' stroke-width='7'/>"
                     f"<path d='M{x - 8:.0f} {802 - h} Q{x + 70:.0f} {782 - h} {x + 140:.0f} {796 - h} T{x + 288:.0f} {802 - h}' fill='#f7fbff' stroke='{INK}' stroke-width='5'/>")
            for r in range(3):
                for q in range(2):
                    lit = (i + r + q) % 3 != 0
                    g.append(f"<rect x='{x + 40 + q * 118:.0f}' y='{858 - h + r * 128}' width='76' height='92' rx='8' fill='{'#ffdf7a' if lit else '#47557a'}' stroke='{INK}' stroke-width='6'/><path d='M{x + 78 + q * 118:.0f} {858 - h + r * 128} l0 92' stroke='{INK}' stroke-width='5'/>")
        g.append(f"<path d='M0 815 L1920 815 L1920 1080 L0 1080 Z' fill='#eef3ff' stroke='{INK}' stroke-width='{LW}'/>")
        for px in (250, 900, 1560):
            g.append(farola(px, 850, t))
        g.append(persona(1240 - t * 70, 890, 0.72, t, -1, ropa="#4a4a5e", pant="#33333f", tocado="chistera", bigote=True, bufanda="#b8433a", paso=t * 6))
        g.append(persona(1400 - t * 70, 890, 0.68, t, -1, ropa="#8a4a7a", pant="#6a3560", pelo="#8a5a2e", melena=True, bufanda="#f2d27a", paso=t * 6 + 1))
        k = seg(t, 0, 2.6)
        g.append(bolin(lerp(-200, 560, k), lerp(330, 500, k) + 16 * math.sin(t * 2), 0.95, t, ang=6 * math.sin(t * 1.7), mira=(0.9, 0.1), estela=1 - 0.6 * k))
        return "".join(g) + nieve(t, 0.85)

    def salon(t):
        osc = seg(t, m[3] - 0.6, m[3] + 0.2)
        g = [f"<rect width='{W}' height='{H}' fill='#3f7a6a'/>"]
        for i in range(17):
            g.append(f"<rect x='{i * 120}' y='0' width='46' height='830' fill='#4d8a78'/><path d='M{i * 120 + 83} 260 l12 18 l-12 18 l-12 -18 Z M{i * 120 + 83} 430 l12 18 l-12 18 l-12 -18 Z M{i * 120 + 83} 600 l12 18 l-12 18 l-12 -18 Z' fill='#d9c27a' opacity='0.6'/>")
        g.append(f"<rect x='0' y='790' width='{W}' height='40' fill='#f0e2c2' stroke='{INK}' stroke-width='6'/><rect x='0' y='830' width='{W}' height='250' fill='#a8683a' stroke='{INK}' stroke-width='6'/>")
        g.append("".join(f"<path d='M{i * 240 - 60} 830 L{i * 290 - 260} 1080' stroke='#7a4526' stroke-width='6'/>" for i in range(1, 9)))
        # ventana con nieve
        g.append(f"<g transform='translate(20,100)'><rect x='130' y='290' width='300' height='380' rx='10' fill='#24346e' stroke='{INK}' stroke-width='12'/>"
                 + "".join(f"<circle cx='{150 + (i * 67) % 260}' cy='{300 + (i * 97 + t * 50) % 350:.0f}' r='7' fill='#fff'/>" for i in range(14))
                 + f"<path d='M280 290 L280 670 M130 480 L430 480' stroke='{INK}' stroke-width='22'/><path d='M280 290 L280 670 M130 480 L430 480' stroke='#f0e2c2' stroke-width='11'/>"
                 f"<path d='M96 270 Q150 430 104 700 L170 700 Q200 440 250 270 Z M464 270 Q410 430 456 700 L390 700 Q360 440 310 270 Z' fill='#b8433a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/><rect x='70' y='250' width='420' height='26' rx='13' fill='#d99a1c' stroke='{INK}' stroke-width='7'/></g>")
        # regalos
        for px, w, h, c, l in ((760, 110, 80, "#4aa8ff", "#fff"), (1185, 120, 95, "#ffd23f", "#e8382f"), (1290, 80, 60, "#ff7ad1", "#fff")):
            g.append(f"<rect x='{px}' y='{890 - h}' width='{w}' height='{h}' fill='{c}' stroke='{INK}' stroke-width='7'/><rect x='{px + w / 2 - 10}' y='{890 - h}' width='20' height='{h}' fill='{l}' stroke='{INK}' stroke-width='4'/>")
        g.append(f"<rect width='{W}' height='{H}' fill='#0b1030' opacity='{0.42 * osc:.2f}'/>")
        vel = 1 - seg(t, m[3] - 0.8, m[3] - 0.2)
        n = int(80 * seg(t, m[3], m[3] + 2.2) + 0.5)
        giro = max(0.0, t - m[4]) * 2 * math.pi * 6 / 60 * 1.0 if t > m[4] else 0.0
        giro = giro + (0.7 * seg(t, m[4], m[4] + 1.5))
        k_l = seg(t, m[3] - 0.1, m[3] + 0.5)
        g.append(halo(1000, 560, 470, "#ffd9a0" if vel > 0.5 else "#cfe0ff", 0.18 + 0.2 * k_l))
        g.append(arbol_1882(1000, 890, t, vel, k_l, giro, n))
        # una rama empieza a humear (frase 1)
        hu = seg(t, m[1] + 2.0, m[1] + 3.0) * vel
        if hu > 0:
            for i in range(7):
                k = (t * 0.6 + i / 7) % 1
                g.append(f"<circle cx='{1175 + 26 * math.sin(k * 6 + i):.0f}' cy='{700 - 260 * k:.0f}' r='{16 + 34 * k:.0f}' fill='#c9ced6' stroke='{INK}' stroke-width='4' opacity='{0.85 * hu * (1 - k):.2f}'/>")
            f = 1 + 0.2 * math.sin(t * 14)
            g.append(f"<path transform='translate(1172,742) scale({1.2 * hu:.2f},{1.2 * hu * f:.2f})' d='M0 -64 Q34 -30 26 0 Q14 22 0 20 Q-20 20 -26 0 Q-26 -20 -10 -30 Q-10 -46 0 -64 Z' fill='#ff7a2a' stroke='{INK}' stroke-width='6'/><path transform='translate(1172,748) scale({hu:.2f},{hu * f:.2f})' d='M0 -34 Q16 -12 12 4 Q0 16 -12 4 Q-14 -12 0 -34 Z' fill='#ffe14d'/>")
        # Edward Johnson con su bombilla
        llega = seg(t, m[2] - 0.3, m[2] + 1.6)
        if llega > 0:
            jx = lerp(2100, 1560, llega)
            alza = seg(t, m[2] + 1.2, m[2] + 2.0)
            hx, hy = lerp(72, 104, alza), lerp(-130, -390, alza)
            b = (halo(hx, hy - 58, 120, "#fff2a0", 0.7 * alza) + f"<path d='M{hx - 13:.0f} {hy - 22:.0f} L{hx - 13:.0f} {hy - 36:.0f} Q{hx - 34:.0f} {hy - 52:.0f} {hx - 28:.0f} {hy - 76:.0f} Q{hx:.0f} {hy - 108:.0f} {hx + 28:.0f} {hy - 76:.0f} Q{hx + 34:.0f} {hy - 52:.0f} {hx + 13:.0f} {hy - 36:.0f} L{hx + 13:.0f} {hy - 22:.0f} Z' fill='{mix('#dfe9f5', '#fff2a0', alza)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M{hx - 10:.0f} {hy - 42:.0f} l6 -26 l5 16 l5 -16 l6 26' fill='none' stroke='#e8702a' stroke-width='4'/><rect x='{hx - 14:.0f}' y='{hy - 26:.0f}' width='28' height='18' rx='4' fill='#c9a23a' stroke='{INK}' stroke-width='5'/>")
            g.append(persona(jx, 900, 1.12, t, -1, ropa="#5a4a8a", pant="#3a3560", pelo="#6b4428", bigote=True, corbata="#b8433a", manos=((-74, -150), (hx, hy)), paso=t * 7 if llega < 1 else None, codo=20, objeto=b, boca="sonrisa"))
        g.append(destellos(1000, 540, seg(t, m[3] + 2.0, m[3] + 3.6), 16, 430))
        fiesta = seg(t, m[5], m[5] + 0.5)
        g.append(destellos(1000, 480, seg(t, m[5] + 0.3, m[5] + 2.2), 18, 520, "#ffffff"))
        g.append(bolin(560 + 20 * math.sin(t * 0.8), 560 + 16 * math.sin(t * 2) - 40 * fiesta * abs(math.sin(t * 5)), 0.95, t, ang=6 * math.sin(t * 1.6), mira=(1, 0.2 if hu > 0.3 else -0.1),
                       boca="susto" if hu > 0.3 else ("o" if m[3] < t < m[3] + 2.5 else "sonrisa"), tiembla=hu))
        z = 1 + 0.06 * seg(t, m[4], dur)
        return f"<g transform='translate(1000,560) scale({z:.3f}) translate(-1000,-560)'>{''.join(g)}</g>"
    return fundido(t, [m[1] - 0.2], [calle, salon])


# ================= capítulo 3: la llamada equivocada =================
def telefono(x, y, s, t, suena=0.0, descolgado=False, col="#2f3a4e"):
    a = 7 * math.sin(t * 40) * suena
    g = [f"<g transform='translate({x + 3 * math.sin(t * 50) * suena:.1f},{y:.0f}) scale({s:.2f})'>"]
    if suena > 0:
        for sg in (-1, 1):
            for i in range(3):
                g.append(f"<path d='M{sg * (120 + i * 30)} {-130 - i * 8} q{sg * 26} 44 0 {92 + i * 16}' fill='none' stroke='#ffd23f' stroke-width='11' stroke-linecap='round' opacity='{suena * (0.5 + 0.5 * math.sin(t * 18 - i)):.2f}'/>")
    g.append(f"<path d='M-86 0 Q-82 -72 -44 -92 L44 -92 Q82 -72 86 0 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<circle cx='0' cy='-42' r='34' fill='#f2efe6' stroke='{INK}' stroke-width='6'/>" + "".join(f"<circle cx='{23 * math.cos(i * 0.7):.0f}' cy='{-42 + 23 * math.sin(i * 0.7):.0f}' r='5' fill='{INK}'/>" for i in range(9)))
    if not descolgado:
        g.append(f"<g transform='rotate({a:.1f} 0 -110)'><path d='M-98 -96 Q-104 -146 -62 -140 Q0 -156 62 -140 Q104 -146 98 -96 L58 -94 Q54 -116 0 -118 Q-54 -116 -58 -94 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    return "".join(g) + "</g>"


def auricular(hx, hy, col="#2f3a4e"):
    """Auricular junto a la cara (coordenadas de persona)."""
    return (f"<g transform='translate({hx},{hy}) rotate(-84)'><path d='M-62 16 Q-68 -24 -36 -20 Q0 -30 36 -20 Q68 -24 62 16 L34 16 Q30 0 0 -2 Q-30 0 -34 16 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def mapa_radar(x, y, w, h, t, trineo=None, id_="cr"):
    cx, cy = x + w / 2, y + h / 2
    a = t * 80
    g = [f"<defs><clipPath id='{id_}'><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='26'/></clipPath></defs>",
         f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='26' fill='#0b3a34'/><g clip-path='url(#{id_})'>"]
    for r in (0.2, 0.42, 0.66, 0.92):
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{r * w / 2:.0f}' fill='none' stroke='#2f8a6a' stroke-width='5'/>")
    g.append(f"<path d='M{x} {cy} L{x + w} {cy} M{cx} {y} L{cx} {y + h}' stroke='#2f8a6a' stroke-width='4'/>")
    for dx, dy, sc in ((-0.3, -0.18, 1.0), (-0.24, 0.3, 0.75), (0.16, -0.2, 1.25), (0.3, 0.22, 0.8)):
        g.append(f"<path transform='translate({cx + dx * w:.0f},{cy + dy * h:.0f}) scale({sc * w / 900:.2f})' d='M-90 0 Q-80 -50 -30 -44 Q0 -80 46 -46 Q110 -40 92 6 Q60 60 20 38 Q-30 70 -60 36 Q-100 34 -90 0 Z' fill='#1f7a5a' stroke='#4fd3a0' stroke-width='4'/>")
    L = w * 0.62
    for i in range(14):
        aa = math.radians(a - i * 3)
        ab = math.radians(a - (i + 1) * 3.2)
        g.append(f"<path d='M{cx} {cy} L{cx + L * math.cos(aa):.0f} {cy + L * math.sin(aa):.0f} L{cx + L * math.cos(ab):.0f} {cy + L * math.sin(ab):.0f} Z' fill='#7affc0' opacity='{0.4 * (1 - i / 14):.2f}'/>")
    if trineo:
        g.append(trineo)
    return "".join(g) + f"</g><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='26' fill='none' stroke='{INK}' stroke-width='16'/><rect x='{x - 4}' y='{y - 4}' width='{w + 8}' height='{h + 8}' rx='30' fill='none' stroke='#8f9db3' stroke-width='6'/>"


def reno_vuela(x, y, s, t, fase=0.0):
    c = 16 * math.sin(t * 9 + fase)
    return (f"<g transform='translate({x:.0f},{y + 8 * math.sin(t * 5 + fase):.0f}) scale({s:.2f})'>"
            f"<path d='M-46 14 l{-26 - c:.0f} 46 M-30 18 l{-6 - c:.0f} 52 M34 18 l{26 + c:.0f} 40 M46 10 l{42 + c:.0f} 30' stroke='{INK}' stroke-width='17' stroke-linecap='round'/>"
            f"<path d='M-46 14 l{-26 - c:.0f} 46 M-30 18 l{-6 - c:.0f} 52 M34 18 l{26 + c:.0f} 40 M46 10 l{42 + c:.0f} 30' stroke='#a8683a' stroke-width='8' stroke-linecap='round'/>"
            f"<path d='M-64 0 Q-70 -28 -30 -28 L40 -30 L74 -78 L96 -66 L70 8 Q60 30 0 28 Q-56 30 -64 0 Z' fill='#a8683a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M72 -82 Q80 -108 104 -100 L134 -80 Q138 -62 118 -60 L88 -60 Z' fill='#b8784a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/><circle cx='134' cy='-76' r='8' fill='{INK}'/><circle cx='104' cy='-84' r='5' fill='{INK}'/>"
            f"<path d='M84 -104 Q70 -130 84 -156 M78 -128 L56 -142 M96 -104 Q100 -132 122 -146 M102 -126 L96 -150' fill='none' stroke='{INK}' stroke-width='13' stroke-linecap='round'/><path d='M84 -104 Q70 -130 84 -156 M78 -128 L56 -142 M96 -104 Q100 -132 122 -146 M102 -126 L96 -150' fill='none' stroke='#e8d2a0' stroke-width='5' stroke-linecap='round'/>"
            f"<path d='M46 -36 L62 10' stroke='#e8382f' stroke-width='11'/><path d='M-66 -14 q-16 -10 -12 -24' stroke='#fff' stroke-width='11' stroke-linecap='round'/></g>")


def trineo(x, y, s, t):
    """Trineo rojo con saco y un señor de gorro rojo, tirado por renos."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>", f"<path d='M120 -20 L560 -40 M120 0 L390 -22' stroke='#ffd23f' stroke-width='6'/>"]
    for i, rx in enumerate((300, 520)):
        g.append(reno_vuela(rx, -34, 0.9, t, i * 1.7))
    g.append(f"<path d='M-70 -50 Q-120 -150 -40 -156 Q30 -150 6 -50 Z' fill='#a87a4a' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/><path d='M-66 -128 Q-34 -112 -6 -130' stroke='#ffd23f' stroke-width='8' fill='none'/>")
    g.append(f"<path d='M10 -40 Q0 -128 48 -128 Q98 -128 96 -40 Z' fill='#e8382f' stroke='{INK}' stroke-width='8'/><circle cx='56' cy='-150' r='33' fill='#f3c9a0' stroke='{INK}' stroke-width='7'/>"
             f"<path d='M26 -150 Q24 -96 60 -92 Q94 -98 88 -146 Q70 -132 56 -136 Q40 -132 26 -150 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/><circle cx='68' cy='-155' r='5' fill='{INK}'/><circle cx='48' cy='-155' r='5' fill='{INK}'/>"
             f"<path d='M24 -166 Q30 -214 -8 -206 Q20 -230 60 -212 Q84 -198 88 -166 Z' fill='#e8382f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/><rect x='18' y='-186' width='76' height='19' rx='9' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='-10' cy='-202' r='12' fill='#fff' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M-128 -84 Q-116 -56 -90 -58 L70 -58 Q110 -60 128 -100 Q150 -60 126 -10 Q112 14 70 14 L-70 14 Q-124 10 -128 -84 Z' fill='#e8382f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/><path d='M-104 -20 Q0 6 116 -22' fill='none' stroke='#ffd23f' stroke-width='9'/>"
             f"<path d='M-120 48 L120 48 Q156 46 150 14 M-60 14 L-60 48 M60 14 L60 48' fill='none' stroke='{INK}' stroke-width='17' stroke-linecap='round'/><path d='M-120 48 L120 48 Q156 46 150 14 M-60 14 L-60 48 M60 14 L60 48' fill='none' stroke='#ffd23f' stroke-width='7' stroke-linecap='round'/>")
    return "".join(g) + "</g>"


def esc_norad(t, dur, m):
    def despacho(ancho_nino):
        def f(t):
            desc = seg(t, m[1] - 0.1, m[1] + 0.6)
            sorp = m[1] + 1.8 < t < m[2] + 1.6
            g = [grad("cn1", "#3c4f6e", "#566c92"), mapa_radar(270, 235, 660, 400, t, id_="crA")]
            g.append(f"<rect x='1010' y='250' width='150' height='190' rx='8' fill='#dfe9f5' stroke='{INK}' stroke-width='8'/><path d='M1030 280 h110 M1030 310 h110 M1030 340 h80 M1030 370 h100' stroke='#8f9db3' stroke-width='7'/>")
            hx, hy = (lerp(84, 86, desc), lerp(-170, -326, desc))
            g.append(persona(640, 1080, 1.22, t, 1, ropa="#35548a", pant="#2a4470", pelo="#5a4a3a", tocado="coronel", corbata="#1f2a44", medallas=True, bigote=False,
                             manos=((-86, -170), (hx, hy)), codo=64, boca="o" if sorp else ("seria" if t < m[2] + 1.6 else "sonrisa"), objeto=auricular(72, -342) if desc > 0.7 else ""))
            g.append(f"<rect x='-20' y='830' width='1500' height='46' rx='10' fill='#a8683a' stroke='{INK}' stroke-width='{LW}'/><rect x='30' y='876' width='1400' height='220' fill='#8a522c' stroke='{INK}' stroke-width='{LW}'/>")
            g.append(telefono(980, 830, 1.35, t, 1 - seg(t, m[1] - 0.2, m[1]) if t > 1.2 else 0, descolgado=desc > 0.7))
            g.append(f"<path d='M300 830 l0 -46 q0 -14 14 -14 l52 0 q14 0 14 14 l0 46 Z' fill='#f2efe6' stroke='{INK}' stroke-width='7'/><path d='M382 786 q30 4 24 26 q-6 14 -24 12' fill='none' stroke='{INK}' stroke-width='7'/>")
            nk = seg(t, m[1] + 0.6, m[1] + 1.4)
            if nk < 0.98:
                g.append(bolin(1330 + 1000 * nk, 560 + 16 * math.sin(t * 2), 1.0, t, ang=5 * math.sin(t * 1.8), mira=(-1, 0.4), boca="o" if t < m[1] else "sonrisa", estela=0))
            if nk > 0:        # panel de la casa del niño, que entra en diagonal
                ox = lerp(1000, 0, nk)
                n = [f"<g transform='translate({ox:.0f},0)'><defs><clipPath id='cpn'><path d='M1240 -20 L1960 -20 L1960 1100 L1080 1100 Z'/></clipPath></defs><g clip-path='url(#cpn)'>",
                     "<rect x='1000' y='0' width='960' height='1100' fill='#f0b07a'/>", "".join(f"<rect x='{1040 + i * 110}' y='0' width='44' height='860' fill='#f5c08e'/>" for i in range(9)),
                     f"<rect x='1000' y='850' width='960' height='250' fill='#b8433a' stroke='{INK}' stroke-width='7'/>", abeto(1760, 880, 1.25, t, 1.0),
                     persona(1420, 960, 1.05, t, 1, ropa="#4aa8ff", pant="#3a5a9a", pelo="#c97a3a", corto=True, botas="#f2efe6", manos=((-70, -160), (86, -322)), codo=64, objeto=auricular(72, -340, "#e8382f"), boca="canta", fase=0.7).replace("scale(1.050,1.050)", "scale(1.0,0.92)")]
                n.append(f"</g><path d='M1240 -20 L1080 1100' stroke='{INK}' stroke-width='24'/><path d='M1240 -20 L1080 1100' stroke='#fff' stroke-width='10'/></g>")
                g += n
                # bocadillo con lo que busca el niño (un gorro rojo)
                bk = seg(t, m[1] + 1.8, m[1] + 2.3)
                if bk > 0:
                    g.append(f"<g transform='translate(1480,370) scale({bk:.2f})'><path d='M-120 10 Q-130 -100 0 -104 Q130 -100 124 6 Q118 90 10 92 L-26 134 L-34 90 Q-116 84 -120 10 Z' fill='#fff' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/><g transform='translate(-2,392) scale(0.9)'>{gorro('navidad')}</g></g>")
            eq = seg(t, m[2] + 1.2, m[2] + 1.8)
            if eq > 0:
                g.append(bolin(1180, lerp(-200, 610, eq) + 10 * math.sin(t * 3), 0.7, t, ang=8 * math.sin(t * 3), mira=(-1, 0), boca="sonrisa"))
            return "".join(g)
        return f

    def pantalla(t):
        k = seg(t, m[3] - 0.2, m[4])
        tx = lerp(-300, 1080, k)
        g, est = [grad("cn2", "#27374f", "#3c4f6e")], []
        for i in range(14):
            kk = max(0, k - i * 0.022)
            est.append(estrella5(lerp(-300, 1080, kk) - 150, 520 + 30 * math.sin(kk * 9) + 18 * math.sin(i * 2 + t * 5), 20 - i, "#ffe27a", t * 80 + i * 30, 0))
        g.append(mapa_radar(200, 215, 1520, 590, t, "".join(est) + trineo(tx, 520 + 30 * math.sin(k * 9), 0.95, t), "crB"))
        for i, px in enumerate((330, 1590)):
            g.append(soldado(px, 1150, 1.05, t, "b", 1 if i == 0 else -1, ropa="#35548a", pant="#2a4470", tocado="cascos", bufanda=None, cinto=None, corbata="#1f2a44", boca="sonrisa" if t > m[3] + 2 else "o", manos=((-80, -180), (96, -330)), fase=i))
        g.append(f"<rect x='-20' y='905' width='1960' height='200' fill='#8f9db3' stroke='{INK}' stroke-width='{LW}'/>" + "".join(f"<circle cx='{60 + i * 72}' cy='940' r='14' fill='{COL_LUZ[(i + int(t * 4)) % 5]}' stroke='{INK}' stroke-width='5'/>" for i in range(26)))
        g.append(bolin(960 + 40 * math.sin(t), 790 + 12 * math.sin(t * 2), 0.8, t, mira=(0.2, -1), boca="o" if t < m[3] + 2.4 else "sonrisa"))
        return "".join(g)

    def voluntarios(t):
        g = [grad("cn3", "#27374f", "#4a628a"), f"<g opacity='0.9'>{mapa_radar(560, 235, 800, 270, t, id_='crC')}</g>"]
        for i in range(2):
            g.append(abeto(280 if i == 0 else 1640, 560, 0.75, t, 1.0))
        pieles = ("#f3c9a0", "#a8683a", "#f0c090", "#7a4a2e", "#e0a878", "#f3c9a0", "#c98a5a")
        pelos = ("#6b4428", "#2a1a14", "#d9b45a", "#2a1a14", "#8a3a2a", "#c9c9c9", "#3a2a20")
        ropas = ("#e8382f", "#4fa86a", "#35548a", "#d9764a", "#8a4a9a", "#4aa8ff", "#c9a23a")
        for fila, (yb, sc, n, dx) in enumerate(((930, 0.78, 7, 0), (1130, 1.0, 6, 0))):
            paso = 1920 / n
            for i in range(n):
                j = (i * 3 + fila * 2) % 7
                px = paso * (i + 0.5)
                g.append(persona(px, yb, sc, t, 1 if i % 2 else -1, ropa=ropas[j], pant="#3a4456", pelo=pelos[j], piel=pieles[j], tocado="navidad" if (i + fila) % 2 else "cascos", melena=(i + fila) % 3 == 0, corto=True,
                                 manos=((-70, -150), (84, -322)), codo=64, objeto=auricular(72, -340, ("#e8382f", "#f2efe6", "#ffd23f")[i % 3]), boca="canta" if (i + fila + int(t * 1.2)) % 3 else "sonrisa", fase=i * 0.7 + fila))
            yt = yb - 235 * sc + 20
            g.append(f"<rect x='-20' y='{yt + 60:.0f}' width='1960' height='{260 * sc:.0f}' fill='{'#6f86ad' if fila == 0 else '#8f9db3'}' stroke='{INK}' stroke-width='{LW}'/>")
            for i in range(n):
                g.append(telefono(paso * i + (26 if fila else 0) + (paso if i == 0 else 0) * 0 + 20, yt + 62, 0.52 * sc + 0.1, t + i, suena=1.0 if (i + int(t * 1.6) + fila) % 3 == 0 else 0.0, col=("#e8382f", "#f2c23f", "#4fa86a")[(i + fila) % 3]))
        bx = lerp(-200, 2150, seg(t, m[4] + 0.3, dur + 1.5))
        g.append(bolin(bx, 520 + 30 * math.sin(t * 2.4), 0.75, t, ang=8 * math.sin(t * 2), mira=(0.3, 0.6), estela=0.9))
        return "".join(g)
    return fundido(t, [m[3] - 0.2, m[4] - 0.2], [despacho(0), pantalla, voluntarios])


# ================= capítulo 4: los cangrejos de la isla de Navidad =================
def simbolo_cangrejo(id_, t, fase):
    a = 13 * math.sin(t * 15 + fase)
    pin = 8 * math.sin(t * 6 + fase)
    g = [f"<g id='{id_}'>"]
    for sg in (-1, 1):
        for i in range(4):
            b = a * (1 if i % 2 else -1)
            g.append(f"<g transform='scale({sg},1) translate({46 - i * 5},{8 + i * 7}) rotate({b + i * 14 - 14:.1f})'><path d='M0 0 L42 -16 L66 26' fill='none' stroke='{INK}' stroke-width='15' stroke-linecap='round' stroke-linejoin='round'/><path d='M0 0 L42 -16 L66 26' fill='none' stroke='#e8453c' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/></g>")
        g.append(f"<g transform='scale({sg},1) translate(50,-14) rotate({pin:.1f})'><path d='M0 0 Q30 -8 34 -34' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round'/><path d='M0 0 Q30 -8 34 -34' fill='none' stroke='#e8382f' stroke-width='10' stroke-linecap='round'/>"
                 f"<path d='M20 -40 Q8 -72 34 -88 Q30 -66 42 -60 Q50 -70 50 -88 Q70 -64 54 -38 Q38 -24 20 -40 Z' fill='#ff5a48' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    g.append(f"<path d='M-62 4 Q-60 -44 0 -46 Q60 -44 62 4 Q50 42 0 42 Q-50 42 -62 4 Z' fill='#e8382f' stroke='{INK}' stroke-width='8'/><path d='M-40 -16 Q-20 -34 14 -34' fill='none' stroke='#ff8a7a' stroke-width='8' stroke-linecap='round'/>"
             f"<path d='M-20 22 Q0 32 20 22' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    for ex in (-19, 19):
        g.append(f"<path d='M{ex} -40 L{ex} -58' stroke='{INK}' stroke-width='9'/><circle cx='{ex}' cy='-64' r='13' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='{ex + 3}' cy='-63' r='6' fill='{INK}'/>")
    return "".join(g) + "</g>"


def usa(id_, x, y, s, ang=0.0, op=1.0):
    return f"<use href='#{id_}' xlink:href='#{id_}' transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})' opacity='{op:.2f}'/>".replace(f" xlink:href='#{id_}'", "")


def palmera(x, base, s, t, fase=0.0):
    b = 12 * math.sin(t * 1.3 + fase)
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'><path d='M-16 0 Q-6 -150 {14 + b:.0f} -290 L{36 + b:.0f} -286 Q22 -140 18 0 Z' fill='#a8784a' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"]
    for a in (200, 235, 160, 20, -20, -55, 270):
        r = math.radians(a + b * 0.4)
        ex, ey = 25 + b + 175 * math.cos(r), -290 + 120 * math.sin(r) + 46
        mx, my = 25 + b + 95 * math.cos(r), -290 + 100 * math.sin(r) - 46
        g.append(f"<path d='M{25 + b:.0f} -290 Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f} Q{mx:.0f} {my + 62:.0f} {25 + b:.0f} -290 Z' fill='#3fa85a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    return "".join(g) + f"<circle cx='{14 + b:.0f}' cy='-270' r='15' fill='#7a4a2a' stroke='{INK}' stroke-width='6'/><circle cx='{42 + b:.0f}' cy='-268' r='15' fill='#7a4a2a' stroke='{INK}' stroke-width='6'/></g>"


def helecho(x, base, s, t, col="#2f8f50", fase=0.0):
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"]
    for i, a in enumerate((-70, -40, -12, 14, 42, 72)):
        aa = a + 5 * math.sin(t * 1.6 + fase + i)
        g.append(f"<path transform='rotate({aa:.1f})' d='M0 0 Q-30 -80 0 -170 Q30 -80 0 0 Z' fill='{col if i % 2 else mix(col, '#9cf07a', 0.25)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    return "".join(g) + "</g>"


def barco(x, y, s, t):
    """Velero mercante del siglo XVII."""
    a = 3 * math.sin(t * 1.5)
    v = 10 * math.sin(t * 2)
    g = [f"<g transform='translate({x:.0f},{y + 8 * math.sin(t * 1.7):.0f}) rotate({a:.1f}) scale({s:.2f})'>"]
    for mx, h in ((-120, 330), (10, 400), (130, 310)):
        g.append(f"<path d='M{mx} -30 L{mx} {-h}' stroke='{INK}' stroke-width='18'/><path d='M{mx} -30 L{mx} {-h}' stroke='#a8683a' stroke-width='8'/>")
        for j, (y0, w) in enumerate(((-h + 30, 42), (-h + 130, 60))):
            hh = 88 if j == 0 else 120
            g.append(f"<path d='M{mx - w} {y0} L{mx + w} {y0} Q{mx + w + 26 + v:.0f} {y0 + hh * 0.55:.0f} {mx + w + 6} {y0 + hh} L{mx - w + 6} {y0 + hh} Q{mx - w + 28 + v:.0f} {y0 + hh * 0.55:.0f} {mx - w} {y0} Z' fill='#fff6e0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        g.append(f"<path d='M{mx} {-h} l{44 + v:.0f} 12 l-44 14 Z' fill='#e8382f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<path d='M-260 -96 L-170 -96 L-160 -50 L190 -50 L270 -84 Q250 30 180 60 L-190 60 Q-240 0 -260 -96 Z' fill='#9a5a30' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/><path d='M-236 -30 Q0 -4 246 -32' fill='none' stroke='#ffd23f' stroke-width='10'/>"
             + "".join(f"<rect x='{-150 + i * 72}' y='4' width='30' height='26' rx='4' fill='#4a2a18' stroke='{INK}' stroke-width='5'/>" for i in range(5)) + "</g>")
    return "".join(g)


def esc_isla(t, dur, m):
    defs = "<defs>" + "".join(simbolo_cangrejo(f"cg{i}", t, i * 2.1) for i in range(3)) + "</defs>"

    def mar(t):
        g = [grad("ci1", "#4ab8f0", "#d8f4ff"), f"<circle cx='1540' cy='330' r='110' fill='#fff3a8' opacity='0.5'/><circle cx='1540' cy='330' r='66' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>"]
        for i, (cx, cy, sc) in enumerate(((260, 300, 1.0), (1240, 250, 0.75))):
            g.append(f"<g transform='translate({cx + 26 * math.sin(t * 0.3 + i):.0f},{cy}) scale({sc})'><path d='M-150 40 Q-170 -10 -110 -20 Q-100 -80 -30 -70 Q10 -120 70 -70 Q140 -80 140 -10 Q190 0 160 40 Z' fill='#fff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
        # isla con acantilados y selva
        g.append(f"<path d='M640 760 L670 640 Q700 600 780 600 Q900 470 1040 500 Q1200 470 1290 590 Q1400 590 1420 650 L1450 760 Z' fill='#3f9a55' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        for i in range(16):
            px = 710 + i * 44
            py = 640 - 110 * math.sin(math.pi * clamp((px - 660) / 780)) + (i % 3) * 22
            g.append(f"<circle cx='{px}' cy='{py:.0f}' r='{40 + (i * 7) % 16}' fill='{('#4fb865', '#2f8f50', '#5fc870')[i % 3]}' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<path d='M630 780 L655 690 Q760 720 860 696 T1080 700 T1290 694 T1440 690 L1470 780 Z' fill='#e0cfa8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/><path d='M740 710 l-8 56 M900 706 l10 60 M1100 708 l-6 60 M1300 704 l8 60' stroke='#b8a070' stroke-width='8' stroke-linecap='round'/>")
        for px, sc in ((720, 0.45), (1380, 0.5), (1310, 0.38)):
            g.append(palmera(px, 700, sc, t, px))
        ol = " ".join(f"q30 {-16 + 6 * math.sin(t * 2 + i):.0f} 60 0 t60 0" for i in range(17))
        g.append(f"<path d='M-40 {772 + 4 * math.sin(t * 1.6):.0f} {ol} L2000 1080 L-40 1080 Z' fill='#1f9ad0' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(12):
            g.append(f"<path d='M{(i * 211 + t * 30) % 2000 - 40:.0f} {830 + (i * 47) % 200} q26 -12 52 0' fill='none' stroke='#a8e4ff' stroke-width='7' stroke-linecap='round'/>")
        bk = seg(t, m[1] - 0.5, m[1] + 4.2)
        if bk > 0:
            g.append(barco(lerp(-420, 400, bk), 830, 1.05, t))
            g.append(f"<path d='M{lerp(-420, 400, bk) - 330:.0f} 902 q60 -26 120 0 t120 0 t120 0 t120 0 t120 0 t60 0 L{lerp(-420, 400, bk) + 330:.0f} 960 L{lerp(-420, 400, bk) - 330:.0f} 960 Z' fill='#1f9ad0'/>")
        k = seg(t, 0, 2.6)
        g.append(bolin(lerp(-200, 1590, k), lerp(330, 560, k) + 18 * math.sin(t * 2), 0.95, t, ang=6 * math.sin(t * 1.6), mira=(-0.9, 0.2), estela=1 - k, guino=m[0] + 3.4 < t < m[0] + 3.8))
        return "".join(g)

    def selva(t):
        r = t - m[2]
        g = [grad("ci2", "#1f5a4a", "#4f9a6a")]
        for i in range(9):
            x = 60 + i * 230
            g.append(f"<path d='M{x - 34} 760 Q{x - 10} 400 {x - 26} 0 L{x + 34} 0 Q{x + 14} 400 {x + 44} 760 Z' fill='{('#3f6a4a', '#4a5a3a')[i % 2]}' stroke='{INK}' stroke-width='6' opacity='0.8'/>")
        for i in range(8):
            g.append(helecho(120 + i * 250, 760, 1.2, t, "#256f42", i))
        g.append(f"<path d='M0 750 Q480 720 960 745 T1920 740 L1920 1080 L0 1080 Z' fill='#7a5234' stroke='{INK}' stroke-width='{LW}'/>")
        # el suelo empieza a moverse: ojos y pinzas que asoman
        for i in range(17):
            px, py = 90 + i * 113, 800 + (i * 61) % 110
            k = seg(r, 1.6 + (i * 7 % 17) * 0.11, 2.2 + (i * 7 % 17) * 0.11)
            sh = 5 * math.sin(t * 30 + i) * seg(r, 0.9, 1.6)
            if k > 0:
                g.append(usa(f"cg{i % 3}", px, py + lerp(60, -8, k), 0.72))
            g.append(f"<g transform='translate({px + sh:.0f},{py + 26}) rotate({sh * 2:.0f})'><path d='M-86 22 Q-70 -28 -14 -12 Q10 -44 44 -14 Q92 -20 84 24 Q0 42 -86 22 Z' fill='{('#b8783a', '#d9963f', '#8f5a2e')[i % 3]}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/><path d='M-62 12 Q-10 6 40 14' fill='none' stroke='{INK}' stroke-width='4' opacity='0.6'/></g>")
        for i in range(46):      # lluvia
            x, y = (i * 173 + 60 * (i % 5)) % 1960, (i * 227 + t * 1100) % 1100
            g.append(f"<path d='M{x:.0f} {y:.0f} l-9 48' stroke='#bfe9ff' stroke-width='6' stroke-linecap='round' opacity='0.75'/>")
        g.append(bolin(960, 480 + 14 * math.sin(t * 2.2), 1.15, t, mira=(math.sin(t * 2.6), 0.9), boca="o" if r > 1.2 else "sonrisa", tiembla=seg(r, 1.4, 2.0) * 0.6))
        g.append(f"<g transform='translate(960,{330 + 14 * math.sin(t * 2.2):.0f})'><path d='M-4 40 L-4 -20' stroke='{INK}' stroke-width='14'/><path d='M-210 0 Q-170 -120 0 -126 Q170 -120 210 0 Q150 -28 104 0 Q54 -28 0 0 Q-54 -28 -104 0 Q-150 -28 -210 0 Z' fill='#5fc870' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/><path d='M0 -126 L0 0 M0 -126 Q-70 -80 -104 0 M0 -126 Q70 -80 104 0' fill='none' stroke='#2f8f50' stroke-width='7'/></g>")
        return "".join(g)

    def playa(t):
        r = t - m[3]
        g = [grad("ci3", "#4ab8f0", "#cdf0ff")]
        for i in range(10):
            g.append(f"<circle cx='{i * 95 - 20}' cy='{470 - 26 * (i % 2)}' r='92' fill='{('#3f9a55', '#2f8f50', '#4fb865')[i % 3]}' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<path d='M1180 520 L1920 500 L1920 1080 L1500 1080 Z' fill='#1f9ad0'/>")
        g.append(f"<path d='M0 520 L1240 520 Q1330 700 1560 1080 L0 1080 Z' fill='#f5dfa8' stroke='{INK}' stroke-width='7'/>")
        for i in range(3):
            o = (t * 0.35 + i / 3) % 1
            d_ = 70 * (1 - o)
            g.append(f"<path d='M{1230 + d_:.0f} 520 Q{1330 + d_:.0f} 700 {1560 + d_:.0f} 1080' fill='none' stroke='#fff' stroke-width='{16 * (1 - abs(o - 0.5)):.0f}' opacity='{0.9 * o:.2f}'/>")
        for i in range(8):
            g.append(f"<path d='M{(1480 + i * 71 + t * 20) % 420 + 1480:.0f} {560 + i * 52} q26 -12 52 0' fill='none' stroke='#a8e4ff' stroke-width='7' stroke-linecap='round'/>")
        for px, sc in ((180, 1.0), (520, 0.85), (880, 0.9)):
            g.append(palmera(px, 560, sc, t, px))
        for i, (y, o, v, f) in enumerate(CANGREJOS):
            dist = v * (r + 1.3) * 1.35 - o * 0.75
            if dist < 0:
                continue
            sc = lerp(0.4, 1.15, (y - 560) / 370)
            fin = 1230 + (y - 520) * 0.6 + 60
            x = -90 + (dist % (fin + 90))
            g.append(usa(f"cg{i % 3}", x, y + 5 * math.sin(t * 13 + f), sc, 5 * math.sin(t * 9 + f), 1 - seg(x, fin - 70, fin)))
        g.append(bolin(1500 + 20 * math.sin(t), 640 + 18 * math.sin(t * 2.1), 1.05, t, ang=6 * math.sin(t * 1.7), mira=(-1, 0.4), boca="o"))
        return "".join(g)

    def puente(t):
        g = [grad("ci4", "#7fd0f5", "#dff6ff")]
        for i in range(16):
            g.append(f"<circle cx='{i * 130 - 20}' cy='{500 - 34 * (i % 2) - (i * 17) % 40}' r='{120 + (i * 23) % 30}' fill='{('#3f9a55', '#2f8f50', '#4fb865')[i % 3]}' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<path d='M0 590 L1920 590 L1920 1080 L0 1080 Z' fill='#6abf5a' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<path d='M840 590 L1080 590 L1440 1080 L480 1080 Z' fill='#5a6272' stroke='{INK}' stroke-width='{LW}'/><path d='M956 610 l8 0 l3 50 l-14 0 Z M950 700 l20 0 l5 70 l-30 0 Z M940 830 l40 0 l10 110 l-60 0 Z' fill='#fff'/>")
        # coche que espera
        g.append(f"<g transform='translate(960,{735 + 1.5 * math.sin(t * 20):.1f})'><path d='M-78 -62 Q-70 -120 -44 -122 L44 -122 Q70 -120 78 -62 Z' fill='#bfe9ff' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/><rect x='-104' y='-66' width='208' height='74' rx='22' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/><rect x='-88' y='4' width='36' height='28' rx='8' fill='#2f3440' stroke='{INK}' stroke-width='6'/><rect x='52' y='4' width='36' height='28' rx='8' fill='#2f3440' stroke='{INK}' stroke-width='6'/><circle cx='-74' cy='-32' r='16' fill='#fff6c8' stroke='{INK}' stroke-width='6'/><circle cx='74' cy='-32' r='16' fill='#fff6c8' stroke='{INK}' stroke-width='6'/><path d='M-34 -26 L34 -26' stroke='{INK}' stroke-width='8' stroke-linecap='round'/></g>")
        # barrera
        g.append("".join(f"<rect x='{px}' y='770' width='22' height='92' fill='#8f9db3' stroke='{INK}' stroke-width='6'/>" for px in (700, 1200)) + f"<rect x='670' y='782' width='580' height='38' rx='8' fill='#fff' stroke='{INK}' stroke-width='7'/>" + "".join(f"<path d='M{690 + i * 82} 782 l34 0 l-20 38 l-34 0 Z' fill='#e8382f'/>" for i in range(7)) + f"<rect x='670' y='782' width='580' height='38' rx='8' fill='none' stroke='{INK}' stroke-width='7'/>")
        # puente para cangrejos (arco)
        fx = lambda u: 240 + 1440 * u
        fy = lambda u: 800 - 380 * 4 * u * (1 - u) * (1 - 0.25 * (2 * u - 1) ** 2)
        pts = [(fx(i / 24), fy(i / 24)) for i in range(25)]
        arriba = " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        abajo = " L".join(f"{x:.0f} {y + 46:.0f}" for x, y in reversed(pts))
        for i in range(-3, 9):      # más cangrejos a la izquierda, camino del puente
            x = 60 + ((i * 90 + t * 70) % 330) - 120
            g.append(usa(f"cg{i % 3}", x, 830 + (i * 37) % 70, 0.62, 5 * math.sin(t * 9 + i)))
        for i in range(12):
            u = (i / 12 + t * 0.05) % 1
            pend = math.degrees(math.atan2(fy(u + 0.01) - fy(u - 0.01), fx(u + 0.01) - fx(u - 0.01)))
            g.append(usa(f"cg{i % 3}", fx(u), fy(u) - 26 + 3 * math.sin(t * 14 + i), 0.78, pend))
        g.append(f"<path d='M{arriba} L{abajo} Z' fill='#8a9ab0' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        g.append("".join(f"<path d='M{pts[i][0]:.0f} {pts[i][1]:.0f} L{pts[i + 1][0]:.0f} {pts[i + 1][1] + 46:.0f}' stroke='#4a5a70' stroke-width='6'/>" for i in range(24)))
        g.append(f"<path d='M{arriba}' fill='none' stroke='{INK}' stroke-width='8'/>")
        k = seg(t, m[5] + 0.6, dur) if len(m) > 5 else 0
        g.append(bolin(lerp(1560, 2100, k), lerp(420, 260, k) + 16 * math.sin(t * 2.2), 0.9, t, ang=6 * math.sin(t * 1.7), mira=(-1, 0.4) if k < 0.05 else (1, -0.2)))
        return "".join(g)
    return defs + fundido(t, [m[2] - 0.2, m[3] - 0.2, m[4] - 0.2], [mar, selva, playa, puente])


# ================= capítulo 5: la tregua de Navidad =================
def farolillo(x, y, t, k, i=0):
    a = 8 * math.sin(t * 2 + i)
    return (halo(x, y + 26, 90, "#ffc85a", 0.75 * k) + f"<g transform='translate({x:.0f},{y:.0f}) rotate({a:.1f})'><path d='M0 -14 L0 4' stroke='{INK}' stroke-width='6'/><rect x='-19' y='2' width='38' height='48' rx='9' fill='{mix('#5a4a3a', '#ffd86a', k)}' stroke='{INK}' stroke-width='6'/><path d='M-19 14 L19 14 M-19 38 L19 38' stroke='{INK}' stroke-width='4'/><rect x='-13' y='-4' width='26' height='9' rx='3' fill='#8a3a2a' stroke='{INK}' stroke-width='5'/></g>")


def sacos(x, y, n, col="#c9ab74"):
    return "".join(f"<rect x='{x + i * 62 - (31 if f else 0):.0f}' y='{y - 40 * (f + 1)}' width='66' height='42' rx='17' fill='{mix(col, '#000000', 0.06 * ((i + f) % 3))}' stroke='{INK}' stroke-width='6'/>" for f in range(2) for i in range(n + (0 if f == 0 else 0)))


def alambrada(x0, x1, y):
    g = []
    for i in range(int((x1 - x0) / 110) + 1):
        px = x0 + i * 110
        g.append(f"<path d='M{px} {y + 12} L{px + 6} {y - 74}' stroke='{INK}' stroke-width='14' stroke-linecap='round'/><path d='M{px} {y + 10} L{px + 6} {y - 72}' stroke='#7a5a3a' stroke-width='6' stroke-linecap='round'/>")
    for dy in (-60, -30):
        d = f"M{x0} {y + dy} " + " ".join(f"q27 {(-14 if k % 2 else 14)} 55 0" for k in range(int((x1 - x0) / 55)))
        g.append(f"<path d='{d}' fill='none' stroke='#4a4f5a' stroke-width='5'/>")
    return "".join(g)


def balon(x, y, r, ang):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f})'><circle r='{r}' fill='#b8733a' stroke='{INK}' stroke-width='7'/><path d='M{-r} 0 L{r} 0 M{-r * 0.7:.0f} {-r * 0.7:.0f} Q0 {-r * 0.25:.0f} {r * 0.7:.0f} {-r * 0.7:.0f} M{-r * 0.7:.0f} {r * 0.7:.0f} Q0 {r * 0.25:.0f} {r * 0.7:.0f} {r * 0.7:.0f}' fill='none' stroke='{INK}' stroke-width='5'/></g>")


def esc_tregua(t, dur, m):
    dia = seg(t, m[4] - 0.9, m[4] + 0.8)

    def trinchera(t):
        g = [grad("ct1", mix("#0f1a45", "#8fc0ea", dia), mix("#40589c", "#fbe2c2", dia)), estrellas(t, 1 - dia)]
        g.append(f"<circle cx='960' cy='330' r='62' fill='{mix('#f6f1d8', '#fff0b0', dia)}' stroke='{INK}' stroke-width='8'/>" + halo(960, 330, 200, "#fff6d0", 0.3))
        nev, som = mix("#aebce6", "#f7fbff", dia), mix("#7f8fc4", "#d8e4f4", dia)
        tierra, hondo = mix("#4a3a42", "#8a5f42", dia), mix("#2c2230", "#5a3d2c", dia)
        g.append(f"<path d='M0 660 Q300 600 640 640 T1280 636 T1920 620 L1920 800 L0 800 Z' fill='{som}' stroke='{INK}' stroke-width='6'/>")
        for px in (560, 700, 1230, 1400):    # troncos pelados al fondo
            g.append(f"<path d='M{px} 650 L{px + 8} 520 M{px + 5} 575 l-26 -34 M{px + 6} 556 l24 -30' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>")
        g.append(alambrada(690, 1240, 700) if dia < 0.5 else "")
        # terreno y trincheras en corte
        g.append(f"<path d='M-20 720 L130 720 L150 960 L500 960 L520 720 Q960 700 1400 720 L1420 960 L1770 960 L1790 720 L1940 720 L1940 1100 L-20 1100 Z' fill='{tierra}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        for x0 in (134, 1404):
            fondo = f"<path d='M{x0} 700 L{x0 + 382} 700 L{x0 + 366} 960 L{x0 + 16} 960 Z' fill='{hondo}'/>"
            tablas = "".join(f"<path d='M{x0 + 40 + i * 76} 726 L{x0 + 40 + i * 76} 956' stroke='{INK}' stroke-width='16'/><path d='M{x0 + 40 + i * 76} 726 L{x0 + 40 + i * 76} 956' stroke='{mix('#5a4436', '#a8784a', dia)}' stroke-width='7'/>" for i in range(5))
            g.append(fondo + tablas)
        g.append(f"<path d='M-20 700 Q60 690 134 712 L130 744 Q60 730 -20 742 Z M516 712 Q960 684 1404 712 L1400 748 Q960 724 520 748 Z M1786 712 Q1860 690 1940 700 L1940 742 Q1860 730 1790 744 Z' fill='{nev}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        # soldados dentro de la trinchera
        frio = 1 - seg(t, m[2], m[2] + 0.5)
        canta_a = m[2] + 2.0 < t < m[3] + 0.2 or t > m[3] + 1.6
        canta_b = t > m[3] + 0.4
        fuera_b, fuera_a = seg(t, m[4] + 0.1, m[4] + 2.2), seg(t, m[4] + 0.1, m[4] + 2.2)
        sc = 0.93
        for i, px in enumerate((230, 390)):
            if i == 1 and dia > 0.3:
                continue
            g.append(soldado(px, 962, sc, t, "b", 1, tiembla=frio, fase=i * 1.3, pelo=("#8a5a2e", "#4a3626")[i], boca="canta" if canta_b and dia < 0.5 else ("seria" if frio > 0.5 else "sonrisa"), manos=((40, -210), (66, -222)) if frio > 0.4 else ((-64, -140), (72, -160))))
        for i, px in enumerate((1690, 1530)):
            if i == 1 and dia > 0.3:
                continue
            g.append(soldado(px, 962, sc, t, "a", -1, tiembla=frio, fase=i * 1.7 + 0.5, pelo=("#d9b45a", "#7a4e2a")[i], boca="canta" if canta_a and dia < 0.5 else ("seria" if frio > 0.5 else "sonrisa"), manos=((40, -210), (66, -222)) if frio > 0.4 else ((-64, -140), (72, -160))))
        if frio > 0.1:      # vaho
            for px, d_ in ((300, 1), (460, 1), (1620, -1), (1460, -1)):
                k = (t * 0.7 + px * 0.013) % 1
                g.append(f"<circle cx='{px + d_ * 60 * k:.0f}' cy='{655 - 26 * k:.0f}' r='{8 + 20 * k:.0f}' fill='#fff' opacity='{0.55 * (1 - k) * frio:.2f}'/>")
        g.append(sacos(520, 722, 2, mix("#7f7a92", "#d9bd86", dia)) + sacos(1330 - 62, 722, 2, mix("#7f7a92", "#d9bd86", dia)).replace("x='1", "x='1"))
        # arbolitos y farolillos del lado alemán (frase 2)
        for i, px in enumerate((1180, 1100, 1010)):
            k = seg(t, m[2] + 0.2 + i * 0.45, m[2] + 0.8 + i * 0.45)
            if k > 0:
                g.append(halo(px, 640, 150, "#ffe27a", 0.45 * k * (1 - 0.6 * dia)) + abeto(px, 722, 0.36 * (0.6 + 0.4 * k), t, k))
        for i, px in enumerate((1240, 1300, 1420, 1610, 1780)):
            k = seg(t, m[2] + 0.4 + i * 0.3, m[2] + 0.9 + i * 0.3)
            if k > 0:
                g.append(farolillo(px, (632 if px < 1400 else 610 if px == 1420 else 575 if px == 1610 else 665), t, k, i) if px in (1240, 1300) or px == 1780 else "")
        s_notas = 1 - dia
        g.append(chorro_notas(t, 1480, 600, -560, -190, 6, seg(t, m[2] + 2.0, m[2] + 2.6) * s_notas, 0.26, 1.2, ("#ffd23f", "#fff2a0")))
        g.append(chorro_notas(t + 0.5, 440, 600, 540, -190, 6, seg(t, m[3] + 0.3, m[3] + 0.9) * s_notas, 0.26, 1.2, ("#7fe0ff", "#c9f0ff")))
        # se encuentran en medio y se dan la mano (frase 4)
        if fuera_b > 0:
            regalo = seg(t, m[5] - 0.1, m[5] + 0.6)
            futbol = seg(t, m[6] - 0.3, m[6] + 0.4)
            xb, xa = lerp(560, 852, fuera_b) - 100 * futbol, lerp(1360, 1068, fuera_a) + 100 * futbol
            ap = seg(t, m[4] + 1.9, m[4] + 2.5) * (1 - futbol)
            hy = -205 + 11 * math.sin(t * 9) * (1 - regalo) * ap
            mano = (lerp(70, 112, ap), lerp(-150, hy, ap))
            paso = t * 8 if fuera_b < 1 else (t * 6 if 0.02 < futbol < 0.98 else None)
            # compañeros detrás
            for i, (px, la, d_) in enumerate(((640, "b", 1), (1290, "a", -1))):
                g.append(soldado(lerp(px - 160 * d_, px, fuera_b) - 55 * d_ * futbol, 716, 0.86, t, la, d_, fase=i + 2.0, paso=t * 8 if fuera_b < 1 else None, manos=((-64, -140), (80, -330 - 40 * abs(math.sin(t * 6 + i))) if t > m[4] + 2.4 else (72, -140))))
            pat = max(0, math.sin((t - m[6]) * 3.0)) * futbol
            chocolate = f"<rect x='{mano[0] - 6:.0f}' y='{mano[1] - 52:.0f}' width='52' height='36' rx='4' fill='#6a3a20' stroke='{INK}' stroke-width='5'/><path d='M{mano[0] + 11:.0f} {mano[1] - 50:.0f} v32 M{mano[0] + 28:.0f} {mano[1] - 50:.0f} v32' stroke='{INK}' stroke-width='3'/>" if regalo > 0.4 and futbol < 0.3 else ""
            boton = f"<circle cx='{mano[0] + 4:.0f}' cy='{mano[1] - 34:.0f}' r='17' fill='#ffd23f' stroke='{INK}' stroke-width='5'/><circle cx='{mano[0] - 1:.0f}' cy='{mano[1] - 34:.0f}' r='3' fill='{INK}'/><circle cx='{mano[0] + 9:.0f}' cy='{mano[1] - 34:.0f}' r='3' fill='{INK}'/>" if regalo > 0.4 and futbol < 0.3 else ""
            g.append(soldado(xb, 728, 0.98, t, "b", 1, manos=((-64, -140), mano), codo=14, paso=paso if paso else (0.9 * pat if futbol > 0.5 else None), objeto=boton))
            g.append(soldado(xa, 728, 0.98, t, "a", -1, manos=((-64, -140), mano), codo=14, paso=paso if paso else (0.9 * max(0, -math.sin((t - m[6]) * 3.0)) if futbol > 0.5 else None), fase=1.4, objeto=chocolate))
            g.append(destellos(960, 525, seg(t, m[4] + 2.2, m[4] + 3.8), 16, 330))
            if futbol > 0.3:
                u = (1 - math.cos((t - m[6]) * 3.0)) / 2
                g.append(balon(lerp(xb + 92, xa - 92, u), 698 - 130 * 4 * u * (1 - u), 36, u * 720))
        by = 400 + 14 * math.sin(t * 1.9)
        g.append(bolin(lerp(-150, 700, seg(t, 0, 2.6)) - 330 * dia, by, 0.75, t, ang=5 * math.sin(t * 1.5), mira=(0.9 if m[2] < t < m[3] or t < m[2] else 0.9, 0.5), boca="o" if m[2] < t < m[2] + 2.4 else "sonrisa", cierra=canta_a and dia < 0.2 and (t % 2.4) < 1.2))
        return "".join(g) + nieve(t, 0.75, 0.8)

    def campo(t):
        r = seg(t, m[8] - 0.3, m[8] + 1.5)
        k = clamp((t - m[7] + 1.0) / 3.6)
        g = [grad("ct2", mix("#7fb4e6", "#5a4a9a", r), mix("#fbe2c2", "#ffb08a", r)), estrellas(t, 0.8 * r)]
        g.append(halo(960, 290, 340, "#fff2a0", 0.2 + 0.5 * r) + (estrella5(960, 290, 40 + 60 * r, "#fff0a0", t * 14, 8) if r > 0.05 else ""))
        g.append(f"<path d='M0 560 Q480 510 960 540 T1920 530 L1920 1080 L0 1080 Z' fill='{mix('#f7fbff', '#ffe9e0', r)}' stroke='{INK}' stroke-width='{LW}'/>")
        for px, sc in ((120, 0.34), (260, 0.27), (1690, 0.3), (1830, 0.36)):
            g.append(abeto(px, 570, sc, t, 1.0, nevado=True, estrella=False))
        filas = ((600, 0.32, 15), (680, 0.42, 12), (780, 0.55, 9), (900, 0.72, 7))
        for f, (y, sc, n) in enumerate(filas):
            for i in range(n):
                ap = seg(k, 0.12 * f + 0.25 * abs(i / (n - 1) - 0.5), 0.12 * f + 0.25 * abs(i / (n - 1) - 0.5) + 0.25)
                if ap <= 0:
                    continue
                cx = 1920 * (i + 0.5 + (0.25 if f % 2 else -0.05)) / n
                d_ = 116 * sc
                salto = -26 * sc * abs(math.sin(t * 6 + i * 1.3 + f)) * r
                arr = r > 0.5 and (i + f) % 2 == 0
                h = 84 if arr else 112
                hy = -430 if arr else -205 + 10 * math.sin(t * 9 + i)
                for la, dd in (("b", 1), ("a", -1)):
                    g.append(soldado(cx - dd * d_, y + salto + 40 * (1 - ap), sc, t, la, dd, fase=i * 0.9 + f, codo=14, manos=((-64, -140), (h, hy)), pelo=("#8a5a2e", "#4a3626", "#d9b45a")[(i + f) % 3]))
        g.append(bolin(610, lerp(-200, 350, seg(t, m[8], m[8] + 1.4)) + 14 * math.sin(t * 2), 0.95, t, ang=6 * math.sin(t * 1.7), cierra=m[8] + 2.0 < t < m[8] + 3.2) if t > m[8] else "")
        g.append(destellos(960, 290, seg(t, m[8] + 0.6, m[8] + 2.6), 18, 460, "#ffffff"))
        return "".join(g) + nieve(t, 0.7, 0.7)
    return fundido(t, [m[7] - 0.2], [trinchera, campo])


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
    s = [pueblo(t, 1.0, 330, 1.25)]
    if t > m[2]:       # un trineo cruza el cielo al despedirse
        k = clamp((t - m[2]) / (m[3] + 2.5 - m[2]))
        s.append(trineo(lerp(-500, 2150, k), 590 - 50 * math.sin(math.pi * k), 0.6, t))
    ex = lerp(-200, 700, seg(t, 0, 2.6)) + 16 * math.sin(t * 1.3)
    ey = lerp(200, 620, seg(t, 0, 2.6)) + 18 * math.sin(t * 2.2) - 50 * seg(t, m[3], m[3] + 0.4) * abs(math.sin(t * 5))
    s.append(bolin(ex, ey, 1.25, t, ang=6 * math.sin(t * 1.7), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=(0.8, -0.5), estela=1 - seg(t, 1.8, 2.8)))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.9
    hecho = t > pulsa
    camp = seg(t, m[1] + 4.3, m[1] + 4.8)
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,330) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 4.3) * 16) * math.exp(-max(0, t - m[1] - 4.3) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='330' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, 330, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, 330, seg(t, m[1] + 4.3, m[1] + 5.9), 12, 190))
        if t < m[1] + 5.7:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.8, pulsa - 0.2)); cy = lerp(900, 345, seg(t, m[1] + 0.8, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 4.2)); cy = lerp(cy, 350, seg(t, pulsa + 0.6, m[1] + 4.2))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 4.3)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1180, 330, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    s.append(nieve(t, 0.75))
    return "".join(s)


CAPITULOS = [
    {"titulo": "La noche en que la Navidad paró una guerra", "escena": esc_intro, "susc": 3,
     "frases": ["Una vez, la Navidad consiguió parar una guerra.",
                "Es la última parada de hoy, y te va a dejar con la boca abierta.",
                "Nos lleva Bolín, una bola de Navidad que viaja en el tiempo.",
                "Suscríbete, que hay un viaje nuevo cada día… ¡y agárrate!"]},
    {"titulo": "1. El ovni de Navidad", "escena": esc_espacio, "tarjeta": "CAPÍTULO 1 · EL OVNI DE NAVIDAD",
     "frases": ["Primera parada: el espacio, en diciembre de mil novecientos sesenta y cinco.",
                "Dos astronautas avisan a la Tierra: ven un objeto extraño que vuela muy, muy bajo.",
                "En el centro de control escuchan con atención… ¿será un ovni?",
                "Y entonces, por la radio, empiezan a sonar… ¡una armónica y unos cascabeles!",
                "Era una broma. Habían ensayado en secreto «Navidad, Navidad».",
                "Fue la primera vez que alguien tocó música en el espacio… ¡y fue un villancico!"],
     "grandes": {5: "¡UN VILLANCICO!"}},
    {"titulo": "2. El primer árbol con luces", "escena": esc_luces, "tarjeta": "CAPÍTULO 2 · EL ÁRBOL ELÉCTRICO",
     "frases": ["Bajamos a Nueva York, en mil ochocientos ochenta y dos.",
                "Los árboles de Navidad se adornaban con velas encendidas. ¡Imagínate el peligro!",
                "Hasta que Edward Johnson, socio de Edison, tuvo una idea brillante.",
                "Colgó en su árbol ochenta bombillitas rojas, blancas y azules.",
                "Y encima, el árbol giraba solo, mientras las luces iban cambiando de color.",
                "Era el primer árbol de Navidad con luces eléctricas de la historia."],
     "grandes": {3: "80 BOMBILLAS"}},
    {"titulo": "3. La llamada equivocada", "escena": esc_norad, "tarjeta": "CAPÍTULO 3 · LA LLAMADA EQUIVOCADA",
     "frases": ["Saltamos a mil novecientos cincuenta y cinco. En una base militar de Estados Unidos suena un teléfono.",
                "El coronel contesta muy serio… y oye una vocecita que pregunta por Papá Noel.",
                "Era un niño… ¡que había llamado al número equivocado!",
                "Aquello hizo tanta gracia que, esa Nochebuena, los militares anunciaron que seguían el trineo con sus radares.",
                "Y todavía lo hacen: cada Nochebuena, más de mil voluntarios atienden unas trescientas ochenta mil llamadas."],
     "grandes": {4: "380.000 LLAMADAS"}},
    {"titulo": "4. La isla que se vuelve roja", "escena": esc_isla, "tarjeta": "CAPÍTULO 4 · LA ISLA DE NAVIDAD",
     "frases": ["Ahora volamos al océano Índico, a un lugar que se llama… ¡isla de Navidad!",
                "La bautizó un capitán inglés que llegó el veinticinco de diciembre de mil seiscientos cuarenta y tres.",
                "Y aquí, con las primeras lluvias, el suelo de la selva empieza a moverse…",
                "¡Son cangrejos rojos! En la isla viven unos cien millones, y salen en masa camino del mar.",
                "Se cortan carreteras, ¡y hasta tienen su propio puente!",
                "Pero lo más increíble todavía está por llegar…"],
     "grandes": {3: "100 MILLONES"}},
    {"titulo": "5. La noche que paró una guerra", "escena": esc_tregua, "tarjeta": "CAPÍTULO 5 · LA TREGUA DE NAVIDAD",
     "frases": ["Última parada: Nochebuena de mil novecientos catorce, en plena Primera Guerra Mundial.",
                "Soldados británicos y alemanes tiritan en sus trincheras, unos frente a otros.",
                "De pronto, en el lado alemán se encienden arbolitos y farolillos… y alguien canta «Noche de Paz».",
                "Y desde el otro lado… ¡les responden con otro villancico!",
                "A la mañana siguiente, salen de las trincheras y se dan la mano.",
                "Se regalan comida, chocolate y botones…",
                "¡Y algunos hasta juegan al fútbol en la nieve!",
                "No pasó en todas partes, pero se calcula que participaron unos cien mil soldados.",
                "Durante unas horas, la Navidad fue más fuerte que la guerra."],
     "grandes": {7: "100.000 SOLDADOS"}, "extra": 0.8},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por la Navidad más sorprendente.",
                "Si te ha gustado, hazle un regalo a Bolín: suscríbete al canal y activa la campanita.",
                "Es gratis, y cada día te espera una historia nueva llena de curiosidades.",
                "¡Feliz Navidad, y nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
