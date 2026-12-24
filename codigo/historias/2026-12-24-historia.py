"""Episodio: "Los superpoderes secretos de los renos" con Trinqui, un trineíto rojo volador con cascabel
(personaje original). Especial de Nochebuena.

Datos (verificados el 24-12-2026):
- Los renos ven la luz ultravioleta, que el cristalino de las personas y de casi todos los mamíferos no deja
  pasar. La nieve refleja hasta un 90 % del UV; el liquen (su comida en invierno), la orina y el pelo de los
  lobos lo absorben y se ven negros sobre la nieve (Hogg, Jeffery et al., Journal of Experimental Biology
  214(12), 2011, University College London; EarthSky «Reindeer see a twilight world in UV light»;
  The Nature Conservancy «Real Reindeer Are More Amazing Than You Ever Imagined» 2019).
- Al andar, los renos hacen «clic»: unos tendones de las patas resbalan sobre los huesos (huesos sesamoideos)
  del pie. Los expertos creen que ayuda a la manada a no perderse en ventiscas o niebla; cuanto más grande es
  el reno, más fuerte suena el clic (Smithsonian National Zoo «25 Days of Reindeer»; Ohio State University
  CFAES «8 Tiny Facts About Reindeer That Click»; Asociación de Pastores de Renos de Finlandia; The Nature
  Conservancy 2019).
- Pezuñas de temporada: en verano tienen almohadillas blandas como esponjas que se agarran al suelo blando;
  en invierno las almohadillas se encogen y queda al aire el borde de la pezuña, duro y afilado, que corta la
  nieve y el hielo para llegar a la comida; además les crece pelo entre los dedos (Julie Old, The Conversation
  25-12-2024; PBS NewsHour «7 things you didn't know about reindeer» 2016; Smithsonian National Zoo).
- La nariz de los renos tiene una densidad de vasos sanguíneos un 25 % mayor que la de las personas (20 frente
  a 15 mm/mm²); una cámara térmica mostró que su nariz es roja de verdad; esa circulación evita que se congele
  y ayuda a regular la temperatura del cerebro (Ince et al., BMJ 2012;345:e8311; ScienceDaily 18-12-2012).
- Machos y hembras de reno tienen astas. Los machos las pierden a finales de otoño (de finales de noviembre a
  mediados de diciembre) y en Navidad la mayoría ya no tiene; las hembras las conservan todo el invierno hasta
  que nacen sus crías en primavera: los renos con astas de Nochebuena serían, casi seguro, hembras (FDA «Fun
  Facts About Reindeer and Caribou» 2023; Old Farmer's Almanac; Live Science, con Perry Barboza, Univ. de
  Alaska Fairbanks; The Nature Conservancy 2019).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-24-historia"
TITULO = "Los superpoderes secretos de los renos"
VOZ = "em_santa"
VELOCIDAD = 0.95
MUSICA = 66

W, H = 1920, 1080
rng = np.random.default_rng(1224)
NIEVE = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 8), rng.uniform(25, 60)) for _ in range(80)]
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 560), rng.uniform(1.5, 4), rng.uniform(0, 6.28)) for _ in range(70)]
VENTISCA = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 9), rng.uniform(0.6, 1.4)) for _ in range(140)]

PAL_RENO = {"cuerpo": "#8d5b3a", "vientre": "#c9a07a", "cabeza": "#9c6a47", "patas": "#6b4429", "pezuna": "#3a2a24",
            "ruff": "#f3e8d4", "astas": "#e9d6ae", "nariz": "#3a2626", "ink": INK, "lejos": "#5e3b25"}
PAL_TERMICA = {"cuerpo": "#3b3fd6", "vientre": "#4a6cf0", "cabeza": "#4f4fe0", "patas": "#2a2aa8", "pezuna": "#2a1f8a",
               "ruff": "#3d55e8", "astas": "#2c2c9a", "nariz": "#ff3b2a", "ink": "#140c3a", "lejos": "#2424a0"}


# ================= piezas comunes =================
def cielo(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def estrellas(t, op=1.0):
    return "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fffbe0' opacity='{op * (0.55 + 0.45 * math.sin(t * 2 + f)):.2f}'/>"
                   for x, y, r, f in ESTRELLAS)


def aurora(t, op=1.0, y0=170):
    s = ["<defs><linearGradient id='aur' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#7dffb0' stop-opacity='0'/>"
         "<stop offset='0.55' stop-color='#5cffa0' stop-opacity='0.55'/><stop offset='1' stop-color='#4fd3ff' stop-opacity='0'/></linearGradient>"
         "<linearGradient id='aur2' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#d98cff' stop-opacity='0'/>"
         "<stop offset='0.6' stop-color='#c77dff' stop-opacity='0.4'/><stop offset='1' stop-color='#7dffb0' stop-opacity='0'/></linearGradient></defs>"]
    for k, (fill, dy, fase) in enumerate((("url(#aur)", 0, 0.0), ("url(#aur2)", 60, 1.7))):
        top = " ".join(f"L{x} {y0 + dy + 50 * math.sin(x / 260 + t * 0.6 + fase) + 25 * math.sin(x / 90 + t * 1.1):.0f}" for x in range(0, W + 1, 60))
        bot = " ".join(f"L{x} {y0 + dy + 200 + 40 * math.sin(x / 300 + t * 0.5 + fase):.0f}" for x in range(W, -1, -60))
        s.append(f"<path d='M0 {y0 + dy} {top} {bot} Z' fill='{fill}' opacity='{op * (0.75 + 0.25 * math.sin(t * 0.8 + k)):.2f}'/>")
    return "".join(s)


def nieve(t, op=0.9, vel=1.0, tam=1.0):
    s = []
    for x, y, r, v in NIEVE:
        yy = (y + t * v * vel) % H
        s.append(f"<circle cx='{x + 20 * math.sin(t * 0.8 + x):.0f}' cy='{yy:.0f}' r='{r * tam:.1f}' fill='#ffffff' opacity='{op:.2f}'/>")
    return "".join(s)


def ventisca(t, op=0.9):
    s = []
    for x, y, r, v in VENTISCA:
        xx = (x + t * 520 * v) % (W + 200) - 100
        yy = (y + t * 140 * v) % H
        s.append(f"<line x1='{xx:.0f}' y1='{yy:.0f}' x2='{xx - 38 * v:.0f}' y2='{yy - 10 * v:.0f}' stroke='#ffffff' stroke-width='{r:.1f}' "
                 f"stroke-linecap='round' opacity='{op:.2f}'/>")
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


def pino(x, base, s, nevado=True, col="#2f8a4e", ink=INK, nev="#ffffff"):
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>",
         f"<rect x='-14' y='-40' width='28' height='44' fill='#7a4a2a' stroke='{ink}' stroke-width='6'/>"]
    for w, y0, h in ((110, -40, 110), (88, -110, 100), (62, -175, 90)):
        g.append(f"<path d='M{-w} {y0} L0 {y0 - h} L{w} {y0} Z' fill='{col}' stroke='{ink}' stroke-width='7' stroke-linejoin='round'/>")
        if nevado:
            g.append(f"<path d='M{-w * 0.55:.0f} {y0 - h * 0.45:.0f} L0 {y0 - h} L{w * 0.55:.0f} {y0 - h * 0.45:.0f} "
                     f"Q{w * 0.3:.0f} {y0 - h * 0.35:.0f} {w * 0.1:.0f} {y0 - h * 0.45:.0f} Q{-w * 0.2:.0f} {y0 - h * 0.3:.0f} {-w * 0.55:.0f} {y0 - h * 0.45:.0f} Z' "
                     f"fill='{nev}' stroke='{ink}' stroke-width='5' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def colinas(y=780, col="#f7fbff", col2="#dcebf7", ink=INK):
    return (f"<path d='M0 {y - 40} Q300 {y - 130} 640 {y - 60} T1300 {y - 70} T1920 {y - 90} L1920 1080 L0 1080 Z' fill='{col2}' stroke='{ink}' stroke-width='7'/>"
            f"<path d='M0 {y + 20} Q360 {y - 60} 760 {y + 10} T1500 {y} T1920 {y - 20} L1920 1080 L0 1080 Z' fill='{col}' stroke='{ink}' stroke-width='{LW}'/>")


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def lupa(cx, cy, r, k, contenido, borde="#ffd23f"):
    """Círculo de aumento con su contenido recortado."""
    if k <= 0:
        return ""
    rr = r * (0.3 + 0.7 * ease(k))
    cid = f"lp{int(cx)}{int(cy)}"
    return (f"<g opacity='{min(1, k * 2):.2f}'><defs><clipPath id='{cid}'><circle cx='{cx}' cy='{cy}' r='{rr:.0f}'/></clipPath></defs>"
            f"<circle cx='{cx}' cy='{cy + 10}' r='{rr + 14:.0f}' fill='#000' opacity='0.15'/>"
            f"<g clip-path='url(#{cid})'><g transform='translate({cx},{cy}) scale({rr / r:.3f}) translate({-cx},{-cy})'>{contenido}</g></g>"
            f"<circle cx='{cx}' cy='{cy}' r='{rr:.0f}' fill='none' stroke='{INK}' stroke-width='22'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{rr:.0f}' fill='none' stroke='{borde}' stroke-width='10'/></g>")


# ================= Trinqui, el trineíto volador =================
def trinqui(x, y, s, t, ang=0.0, guino=False, mira=(1.0, 0.0), boca="sonrisa", estela=True, tiembla=0.0, posado=False):
    """Trinqui: trineo rojo de madera con patines dorados, voluta delantera, cascabel, regalito verde y ojos grandes."""
    x += tiembla * 4 * math.sin(t * 60)
    parp = 0.1 if (t % 3.6) < 0.13 or guino else 1.0
    g = []
    if estela and not posado:
        for i in range(9):
            k = ((t * 1.4 + i / 9) % 1)
            ex = x - s * (230 + k * 360); ey = y + s * (60 + 30 * math.sin(t * 3 + i)) + k * 30 * s
            e = (16 - 10 * k) * s
            g.append(f"<path d='M{ex:.0f} {ey - e:.0f} L{ex + e * 0.35:.0f} {ey:.0f} L{ex:.0f} {ey + e:.0f} L{ex - e * 0.35:.0f} {ey:.0f} Z' "
                     f"fill='#fff3a0' opacity='{0.9 * (1 - k):.2f}'/>")
    g.append(f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>")
    if not posado:
        g.append("<ellipse cx='0' cy='150' rx='150' ry='14' fill='#000' opacity='0.08'/>")
    # regalito en el asiento
    g.append(f"<rect x='-92' y='-92' width='80' height='66' rx='6' fill='#3fb56a' stroke='{INK}' stroke-width='7'/>"
             f"<rect x='-58' y='-92' width='14' height='66' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>"
             f"<path d='M-51 -94 Q-80 -128 -70 -100 Z M-51 -94 Q-22 -128 -32 -100 Z' fill='#ffd23f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # patines dorados
    g.append(f"<path d='M-185 78 L150 78 Q215 78 212 22 Q208 -8 182 2 Q170 10 182 22' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M-185 78 L150 78 Q215 78 212 22 Q208 -8 182 2 Q170 10 182 22' fill='none' stroke='#ffc83a' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/>")
    for sx in (-120, 50):
        g.append(f"<rect x='{sx - 9}' y='36' width='18' height='42' fill='#ffc83a' stroke='{INK}' stroke-width='6'/>")
    # cuerpo
    g.append(f"<path d='M-170 42 L-178 -108 Q-176 -134 -146 -132 Q-116 -128 -114 -98 L-112 -30 L60 -30 Q128 -36 148 -98 "
             f"Q158 -132 190 -126 Q214 -118 206 -94 Q192 -36 168 4 Q146 42 96 42 Z' fill='#e8453c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("<path d='M-150 -110 Q-150 -40 -146 20' fill='none' stroke='#ff8a7a' stroke-width='9' stroke-linecap='round' opacity='0.7'/>")
    g.append(f"<path d='M-168 14 L150 14' stroke='#ffc83a' stroke-width='10'/><path d='M-168 14 L150 14' stroke='{INK}' stroke-width='3' opacity='0.4'/>")
    # cascabel colgando de la voluta
    bal = 10 * math.sin(t * 5)
    g.append(f"<g transform='translate(200,-100) rotate({bal:.1f})'><line x1='0' y1='0' x2='0' y2='34' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='0' cy='50' r='19' fill='#ffd23f' stroke='{INK}' stroke-width='6'/><path d='M-10 54 L10 54' stroke='{INK}' stroke-width='4'/>"
             f"<circle cx='-6' cy='43' r='5' fill='#fff7c8'/></g>")
    # cara
    dx, dy = mira
    for ex in (8, 78):
        g.append(f"<g transform='translate({ex},-52) scale(1,{parp})'><ellipse rx='26' ry='30' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{dx * 9:.0f}' cy='{dy * 9 + 2:.0f}' r='14' fill='#1e2a38'/><circle cx='{dx * 9 - 5:.0f}' cy='{dy * 9 - 5:.0f}' r='5' fill='#fff'/></g>")
    g.append("<circle cx='-26' cy='-14' r='11' fill='#ff9aa8' opacity='0.9'/><circle cx='112' cy='-14' r='11' fill='#ff9aa8' opacity='0.9'/>")
    if boca == "o":
        g.append(f"<ellipse cx='43' cy='-10' rx='12' ry='14' fill='#7a1f1a' stroke='{INK}' stroke-width='6'/>")
    else:
        g.append(f"<path d='M24 -16 Q43 6 62 -16' fill='#7a1f1a' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


# ================= el reno =================
def _pata(hx, fx, fy, col, pez, ink, delante):
    kx = (hx + fx) / 2 + (8 if delante else -10)
    return (f"<path d='M{hx:.0f} 20 Q{kx:.0f} 112 {fx:.0f} {fy - 16:.0f}' fill='none' stroke='{ink}' stroke-width='34' stroke-linecap='round'/>"
            f"<path d='M{hx:.0f} 20 Q{kx:.0f} 112 {fx:.0f} {fy - 16:.0f}' fill='none' stroke='{col}' stroke-width='21' stroke-linecap='round'/>"
            f"<ellipse cx='{fx:.0f}' cy='{fy - 30:.0f}' rx='15' ry='8' fill='#efe6d6'/>"
            f"<path d='M{fx - 22:.0f} {fy:.0f} Q{fx - 22:.0f} {fy - 22:.0f} {fx:.0f} {fy - 22:.0f} Q{fx + 26:.0f} {fy - 22:.0f} {fx + 30:.0f} {fy:.0f} Z' "
            f"fill='{pez}' stroke='{ink}' stroke-width='6' stroke-linejoin='round'/>")


def astas(A, col, ink, lw=1.0, op=1.0):
    """Par de astas (vista lateral) con base en (0,0); A = tamaño."""
    def una(dx, c, kk):
        ramas = ["M0 0 Q-40 -90 -10 -170 Q10 -220 60 -235",
                 "M-22 -95 Q10 -110 38 -132", "M-12 -158 Q22 -168 48 -190",
                 "M60 -235 Q85 -240 100 -262", "M60 -235 Q62 -262 52 -282",
                 "M-4 -18 Q30 -30 52 -22"]
        out = []
        for r in ramas:
            out.append(f"<path d='{r}' fill='none' stroke='{ink}' stroke-width='{22 * lw:.0f}' stroke-linecap='round' stroke-linejoin='round'/>")
        for r in ramas:
            out.append(f"<path d='{r}' fill='none' stroke='{c}' stroke-width='{11 * lw:.0f}' stroke-linecap='round' stroke-linejoin='round'/>")
        return f"<g transform='translate({dx},0) scale({kk:.2f})'>" + "".join(out) + "</g>"
    return (f"<g opacity='{op:.2f}' transform='scale({A:.3f})'>" + una(22, mix(col, '#6a5040', 0.35), 0.92) + una(0, col, 1.0) + "</g>")


def reno(x, y, s, t, paso=None, A=1.0, astas_op=1.0, pal=None, dirx=1, cabeza=0.0, guino=False, hembra=False,
         nariz=0.0, ojo_brillo=0.0, boca=True, fase=0.0):
    """Reno de perfil (mira a la derecha). Origen en el centro del cuerpo; pezuñas en y=+190.
    paso = velocidad de la marcha (None = quieto); cabeza 0..1 baja la cabeza hacia el suelo."""
    p = pal or PAL_RENO
    ink = p["ink"]
    parp = 0.1 if ((t + fase) % 4.2) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>",
         f"<ellipse cx='0' cy='194' rx='190' ry='16' fill='#000' opacity='0.12'/>"]
    # patas: (cadera, desfase, delante, lejos)
    patas = [(-80, math.pi, False, True), (128, 0.0, True, True), (-112, 0.0, False, False), (100, math.pi, True, False)]
    dib_lejos, dib_cerca = [], []
    for hx, ph, delante, lejos in patas:
        if paso:
            a = t * paso + ph + fase
            fx = hx + 36 * math.sin(a); fy = 190 - 18 * max(0.0, math.cos(a))
        else:
            fx, fy = hx + (6 if delante else -4), 190
        if cabeza > 0 and delante and not lejos:   # escarba con la pata delantera
            a2 = t * 9
            fx += 40 * cabeza * (0.5 + 0.5 * math.sin(a2)); fy -= 30 * cabeza * max(0.0, math.sin(a2))
        (dib_lejos if lejos else dib_cerca).append(_pata(hx, fx, fy, p["lejos"] if lejos else p["patas"], p["pezuna"], ink, delante))
    g += dib_lejos
    # cola
    g.append(f"<path d='M-156 -44 Q-192 -40 -184 -6 Q-168 -14 -154 -24 Z' fill='{p['ruff']}' stroke='{ink}' stroke-width='6' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<path d='M-162 -8 Q-166 -72 -90 -74 Q0 -84 92 -72 Q156 -62 164 -6 Q168 52 102 64 Q0 76 -104 64 Q-168 52 -162 -8 Z' "
             f"fill='{p['cuerpo']}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-118 38 Q0 76 118 42 Q100 62 0 68 Q-104 66 -118 38 Z' fill='{p['vientre']}'/>")
    g += dib_cerca
    # cuello y cabeza (giran para bajar al suelo)
    rot = 62 * ease(cabeza)
    g.append(f"<g transform='rotate({rot:.1f} 110 -40)'>")
    g.append(f"<path d='M70 -62 Q118 -118 168 -176 L236 -150 Q206 -88 160 -6 Q120 10 92 -10 Z' fill='{p['cuerpo']}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # crin clara colgando del cuello
    g.append(f"<path d='M132 -20 Q150 30 132 76 Q160 60 168 40 Q176 66 196 40 Q206 -30 226 -120 L200 -128 Q178 -60 132 -20 Z' "
             f"fill='{p['ruff']}' stroke='{ink}' stroke-width='7' stroke-linejoin='round'/>")
    # astas (detrás de la oreja)
    if A > 0 and astas_op > 0:
        g.append(f"<g transform='translate(206,-214)'>{astas(A, p['astas'], ink, 0.85 if hembra else 1.0, astas_op)}</g>")
    # oreja
    g.append(f"<path d='M196 -200 Q160 -246 146 -220 Q160 -200 192 -186 Z' fill='{p['cabeza']}' stroke='{ink}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M186 -200 Q166 -226 158 -218' fill='none' stroke='{p['vientre']}' stroke-width='6' stroke-linecap='round'/>")
    # cabeza
    g.append(f"<path d='M176 -202 Q214 -232 254 -204 L310 -152 Q324 -128 298 -120 L246 -126 Q194 -132 178 -168 Z' "
             f"fill='{p['cabeza']}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M262 -150 Q288 -128 306 -132' fill='none' stroke='{p['vientre']}' stroke-width='9' stroke-linecap='round' opacity='0.8'/>")
    if nariz > 0:
        g.append(f"<circle cx='306' cy='-140' r='{40 + 30 * nariz:.0f}' fill='#ff5a3a' opacity='{0.35 * nariz:.2f}'/>"
                 f"<circle cx='306' cy='-140' r='{26 + 12 * nariz:.0f}' fill='#ffd23f' opacity='{0.45 * nariz:.2f}'/>")
    ncol = mix(p["nariz"], "#ff3b2a", nariz) if nariz > 0 else p["nariz"]
    g.append(f"<ellipse cx='306' cy='-140' rx='{15 + 4 * nariz:.0f}' ry='{12 + 3 * nariz:.0f}' fill='{ncol}' stroke='{ink}' stroke-width='5'/>")
    if nariz > 0.5:
        g.append(f"<circle cx='302' cy='-145' r='5' fill='#fff8d0' opacity='{nariz:.2f}'/>")
    if boca:
        g.append(f"<path d='M296 -122 Q282 -110 266 -118' fill='none' stroke='{ink}' stroke-width='5' stroke-linecap='round'/>")
    # ojo
    if ojo_brillo > 0:
        g.append(f"<circle cx='232' cy='-180' r='{34 + 10 * math.sin(t * 6):.0f}' fill='#c77dff' opacity='{0.45 * ojo_brillo:.2f}'/>")
    g.append(f"<g transform='translate(232,-180) scale(1,{parp})'><ellipse rx='15' ry='17' fill='#fff' stroke='{ink}' stroke-width='5'/>"
             f"<circle cx='4' cy='1' r='10' fill='{mix('#1e1410', '#7a3cff', ojo_brillo)}'/><circle cx='0' cy='-4' r='4' fill='#fff'/></g>")
    if hembra:
        g.append(f"<path d='M222 -196 l-6 -10 M232 -198 l-2 -11 M242 -196 l3 -10' stroke='{ink}' stroke-width='4' stroke-linecap='round'/>")
    g.append("</g></g>")
    return "".join(g)


def lobo(x, y, s, t, col="#eef2f6", panza="#dfe6ee", ink=INK, dirx=-1, op=1.0):
    """Lobo ártico de perfil, al acecho (origen en el centro del cuerpo; patas hasta y=+130)."""
    c = 6 * math.sin(t * 2)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})' opacity='{op:.2f}'>"
            f"<path d='M-112 -26 Q-196 -20 -214 52 Q-172 {40 + c:.0f} -108 4 Z' fill='{col}' stroke='{ink}' stroke-width='7' stroke-linejoin='round'/>"
            + "".join(f"<path d='M{lx} 10 L{lx + 6} 128' stroke='{ink}' stroke-width='28' stroke-linecap='round'/>"
                      f"<path d='M{lx} 10 L{lx + 6} 128' stroke='{col}' stroke-width='16' stroke-linecap='round'/>" for lx in (-80, -50, 60, 90))
            + f"<path d='M-122 -20 Q-112 -72 -20 -70 Q80 -72 112 -40 Q132 0 100 32 Q0 46 -100 32 Q-132 12 -122 -20 Z' fill='{col}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-90 24 Q0 44 90 26' fill='none' stroke='{panza}' stroke-width='14' stroke-linecap='round'/>"
            f"<path d='M120 -88 L132 -132 L152 -96 Z M146 -94 L164 -134 L176 -92 Z' fill='{col}' stroke='{ink}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M98 -58 Q118 -108 168 -98 L232 -66 Q240 -50 222 -46 L168 -38 Q120 -30 98 -40 Z' fill='{col}' stroke='{ink}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<ellipse cx='230' cy='-60' rx='9' ry='7' fill='{ink}'/>"
            f"<path d='M160 -80 l16 4' stroke='{ink}' stroke-width='6' stroke-linecap='round'/></g>")


def liquen(x, y, s, col="#c7d394", ink=INK, op=1.0):
    bolas = [(-34, 4, 18), (-14, -12, 22), (10, -4, 20), (30, 6, 16), (-2, 10, 18), (22, -18, 14)]
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            + "".join(f"<circle cx='{bx}' cy='{by}' r='{br}' fill='{col}' stroke='{ink}' stroke-width='5'/>" for bx, by, br in bolas)
            + "".join(f"<circle cx='{bx - 4}' cy='{by - 5}' r='{br * 0.35:.0f}' fill='{mix(col, '#ffffff', 0.4)}'/>" for bx, by, br in bolas[:3])
            + "</g>")


LIQUENES = [(260, 860, 0.9), (480, 900, 0.7), (820, 870, 1.0), (1040, 915, 0.75), (1180, 860, 0.85), (1660, 890, 0.9), (1820, 860, 0.7)]


# ================= capítulo 0: gancho =================
def esc_intro(t, dur, m):
    s = [cielo("ci0", "#0b1640", "#2c4f8f"), estrellas(t), aurora(t)]
    s.append(f"<circle cx='640' cy='270' r='130' fill='#fff7d6' opacity='0.15'/>"
             f"<circle cx='640' cy='270' r='80' fill='#fff3c4' stroke='{INK}' stroke-width='{LW}'/>"
             "<circle cx='615' cy='255' r='14' fill='#efe0a8'/><circle cx='665' cy='290' r='10' fill='#efe0a8'/>")
    # adelanto del final: un trineo con renos cruza la Luna
    k = seg(t, m[2] + 0.2, m[2] + 3.6)
    if 0 < k < 1:
        tx = lerp(380, 1000, k); ty = 270 + 30 * math.sin(k * 3)
        g = [f"<g transform='translate({tx:.0f},{ty:.0f}) scale(0.16)' opacity='0.95'>"]
        for i in range(3):
            g.append(reno(380 * i + 320, 0, 1.0, t, paso=10, pal=dict(PAL_RENO, cuerpo="#1a1530", vientre="#1a1530", cabeza="#1a1530",
                                                                       patas="#1a1530", lejos="#1a1530", ruff="#1a1530", astas="#1a1530",
                                                                       pezuna="#1a1530", nariz="#1a1530"), fase=i))
        g.append(trinqui(-120, 60, 1.6, t, estela=False).replace("#e8453c", "#1a1530").replace("#ffc83a", "#1a1530").replace("#3fb56a", "#1a1530"))
        g.append("</g>")
        s.append("".join(g))
    s.append(colinas(800, "#eef4ff", "#cddcf2"))
    for px, b, sc in ((120, 830, 0.85), (260, 820, 0.6), (1780, 800, 0.7), (1890, 820, 0.9)):
        s.append(pino(px, b, sc, col="#246b45"))
    # el reno con su ojo "superpoderoso"
    rx = lerp(1360, 1160, seg(t, 0, 3.0))
    s.append(reno(rx, 600, 1.0, t, paso=6.5 * (1 - seg(t, 2.6, 3.0)) if t < 3.0 else None, ojo_brillo=0.6 + 0.4 * math.sin(t * 4),
                  guino=(m[3] + 0.3 < t < m[3] + 0.7)))
    for i in range(3):   # ondas violetas que salen del ojo
        kk = ((t * 0.7 + i / 3) % 1)
        ex, ey = rx + 232, 600 - 180
        s.append(f"<circle cx='{ex:.0f}' cy='{ey:.0f}' r='{30 + kk * 160:.0f}' fill='none' stroke='#d6a8ff' stroke-width='{8 * (1 - kk) + 2:.0f}' opacity='{0.8 * (1 - kk):.2f}'/>")
    # Trinqui entra volando y al final despega
    despega = seg(t, m[3] + 1.2, dur + 0.4)
    tx = lerp(-300, 460, seg(t, 0, 2.4)) + lerp(0, 900, despega)
    ty = 520 + 18 * math.sin(t * 2.2) - lerp(0, 700, despega)
    s.append(trinqui(tx, ty, 0.9, t, ang=-4 + 5 * math.sin(t * 1.6) - 10 * despega, boca="o" if t < m[1] else "sonrisa",
                     guino=(m[3] + 0.4 < t < m[3] + 0.8)))
    s.append(nieve(t, 0.75))
    return "".join(s)


# ================= capítulo 1: ojos ultravioleta =================
def esc_uv(t, dur, m):
    uv = seg(t, m[2] + 0.4, m[2] + 1.6)
    liq = seg(t, m[3] + 1.6, m[3] + 2.6)
    lob = seg(t, m[4] - 0.1, m[4] + 0.8)
    s = [cielo("ci1", mix("#5b6fa8", "#2a0e5c", uv), mix("#f3c6c0", "#9b7bff", uv))]
    s.append(f"<circle cx='1480' cy='770' r='{200 + 40 * uv:.0f}' fill='{mix('#ffb38a', '#e8d8ff', uv)}' opacity='0.35'/>")
    s.append(colinas(790, mix("#eef3fb", "#ffffff", uv), mix("#c9d6ea", "#e8dcff", uv)))
    if uv > 0:
        s.append(f"<rect y='720' width='{W}' height='360' fill='#f4eaff' opacity='{0.45 * uv:.2f}'/>")
    for px, b, sc in ((1320, 800, 0.8), (1760, 790, 0.95), (1900, 810, 0.7)):
        s.append(pino(px, b, sc, col=mix("#3c7a5a", "#1a1030", uv)))
    # lobo ártico agazapado entre los pinos: blanco sobre blanco… hasta que se vuelve negro
    wc = mix("#eef2f6", "#141018", lob)
    s.append(lobo(1580, 760, 0.85, t, col=wc, panza=mix("#e2e8ef", "#141018", lob), ink=mix("#b9c6d4", INK, lob)))
    if lob > 0:
        s.append(destellos(1600, 700, seg(t, m[4] + 0.3, m[4] + 1.8), 10, 230, "#ffffff"))
    # líquenes: casi invisibles, luego negros como el carbón
    for i, (lx, ly, sc) in enumerate(LIQUENES):
        if 1450 < lx < 1720:
            continue
        col = mix("#dfe6cf", "#0e0b12", liq)
        s.append(liquen(lx, ly, sc, col, mix("#b8c4b0", INK, max(liq, 0.3)), 1.0))
    if liq > 0:
        for lx, ly, sc in LIQUENES[:5]:
            s.append(destellos(lx, ly, seg(t, m[3] + 2.0, m[3] + 3.4), 8, 90, "#ffffff"))
    # el reno busca comida
    s.append(reno(640, 640, 0.95, t, cabeza=0.35 + 0.1 * math.sin(t * 0.8), ojo_brillo=uv, paso=None))
    # onda que sale del ojo al pasar a la visión ultravioleta
    o = seg(t, m[2] + 0.2, m[2] + 1.8)
    if 0 < o < 1:
        s.append(f"<circle cx='880' cy='520' r='{o * 1500:.0f}' fill='none' stroke='#e0c0ff' stroke-width='{40 * (1 - o) + 4:.0f}' opacity='{1 - o:.2f}'/>")
    s.append(trinqui(1180 + 20 * math.sin(t * 0.7), 400 + 16 * math.sin(t * 1.8), 0.62, t, mira=(-1, 0.6),
                     boca="o" if t > m[4] else "sonrisa", tiembla=lob * (1 - seg(t, m[4] + 2, m[4] + 3))))
    s.append(nieve(t, 0.55, 0.6, 0.8))
    return "".join(s)


# ================= capítulo 2: el clic =================
def onda_clic(x, y, k, grande=1.0):
    if k <= 0 or k >= 1:
        return ""
    r = (30 + 170 * k) * grande
    return (f"<g opacity='{1 - k:.2f}'>"
            f"<path d='M{x - r:.0f} {y:.0f} A{r:.0f} {r:.0f} 0 0 1 {x + r:.0f} {y:.0f}' fill='none' stroke='#ffd23f' stroke-width='{14 * grande:.0f}' stroke-linecap='round'/>"
            f"<path d='M{x - r * 0.6:.0f} {y:.0f} A{r * 0.6:.0f} {r * 0.6:.0f} 0 0 1 {x + r * 0.6:.0f} {y:.0f}' fill='none' stroke='#ffffff' stroke-width='{7 * grande:.0f}' stroke-linecap='round'/></g>")


def pata_rayos(cx, cy, t, snap):
    """Interior de la pata: hueso, hueso sesamoideo y tendón que resbala por encima."""
    d = 14 * math.sin(snap * math.pi)
    return (f"<rect x='{cx - 300}' y='{cy - 300}' width='600' height='600' fill='#1b2a4a'/>"
            f"<path d='M{cx - 30} {cy - 260} L{cx - 20} {cy + 40} Q{cx - 10} {cy + 120} {cx + 90} {cy + 170}' fill='none' stroke='#e8f1ff' stroke-width='56' stroke-linecap='round'/>"
            f"<path d='M{cx - 30} {cy - 260} L{cx - 20} {cy + 40} Q{cx - 10} {cy + 120} {cx + 90} {cy + 170}' fill='none' stroke='#9fb6d8' stroke-width='12' stroke-linecap='round' opacity='0.5'/>"
            f"<path d='M{cx + 70} {cy + 150} L{cx + 190} {cy + 200} L{cx + 140} {cy + 240} Z' fill='#5a6a8a' stroke='#e8f1ff' stroke-width='8' stroke-linejoin='round'/>"
            f"<circle cx='{cx + 40}' cy='{cy + 70}' r='34' fill='#e8f1ff' stroke='#9fb6d8' stroke-width='6'/>"
            f"<path d='M{cx + 50 + d:.0f} {cy - 260} Q{cx + 60 + d:.0f} {cy - 20} {cx + 82 + d * 1.6:.0f} {cy + 66} Q{cx + 110} {cy + 150} {cx + 170} {cy + 190}' "
            f"fill='none' stroke='#ff8a3d' stroke-width='18' stroke-linecap='round'/>"
            + destellos(cx + 80, cy + 70, snap, 8, 90, "#ffd23f"))


def esc_clic(t, dur, m):
    niebla = 0.35 + 0.25 * seg(t, m[3] - 0.3, m[3] + 1.0) * (1 - seg(t, m[4], m[4] + 1.2))
    s = [cielo("ci2", "#8a97ad", "#dfe6ee"), colinas(800, "#f2f6fa", "#d4dde8")]
    for px, b, sc in ((180, 800, 0.9), (420, 790, 0.6), (1650, 790, 0.8)):
        s.append(pino(px, b, sc, col="#4f7f6a"))
    # manada de renos caminando en fila
    vel = 7.0
    manada = [(lerp(300, 760, seg(t, 0, dur)) + 0, 640, 0.62, 0.0), (lerp(-40, 420, seg(t, 0, dur)), 660, 0.58, 1.3),
              (lerp(620, 1080, seg(t, 0, dur)), 650, 0.6, 2.1)]
    grande = seg(t, m[4] - 0.3, m[4] + 1.0)
    if grande > 0:
        manada.append((lerp(-400, 1160, seg(t, m[4] - 0.3, dur + 1.0)), 690, 0.8, 0.7))
    ondas = []
    for i, (rx, ry, sc, fa) in enumerate(manada):
        s.append(reno(rx, ry, sc, t, paso=vel, fase=fa, A=1.25 if i == 3 else 0.9))
        if t > m[1] - 0.4:
            # cada vez que una pata delantera se apoya: clic
            for hx, ph in ((100, math.pi), (-112, 0.0)):
                a = (t * vel + ph + fa) % (2 * math.pi)
                k = ((a - math.pi / 2) % (2 * math.pi)) / (2 * math.pi) * 2.2
                fx = rx + sc * (hx + 36 * math.sin(t * vel + ph + fa))
                ondas.append(onda_clic(fx, ry + 180 * sc, k, 1.6 if i == 3 else 0.9))
    s.append(f"<rect width='{W}' height='{H}' fill='#eef2f8' opacity='{niebla:.2f}'/>")
    s += ondas
    # lupa con el interior de la pata (frase 2)
    lp = seg(t, m[2] - 0.2, m[2] + 0.6) * (1 - seg(t, m[3] + 0.2, m[3] + 0.9))
    snap = ((t - m[2]) * 1.1) % 1
    s.append(lupa(1380, 540, 230, lp, pata_rayos(1380, 540, t, snap)))
    s.append(ventisca(t, 0.75 * (1 - 0.5 * seg(t, m[4] + 1, dur))))
    s.append(trinqui(1740 + 18 * math.sin(t), 330 + 14 * math.sin(t * 1.7), 0.5, t, mira=(-1, 0.5), tiembla=1 - seg(t, m[1], m[1] + 1.5),
                     boca="o" if t < m[2] else "sonrisa"))
    return "".join(s)


# ================= capítulo 3: pezuñas de temporada =================
def pezuna_suela(cx, cy, inv, t):
    """Suela de la pezuña vista desde abajo: dos dedos con almohadilla (verano) o borde afilado (invierno)."""
    fondo = mix("#7fc96a", "#dfeaf6", inv)
    s = [f"<rect x='{cx - 300}' y='{cy - 300}' width='600' height='600' fill='{fondo}'/>"]
    if inv < 0.5:
        for i in range(10):
            gx = cx - 260 + i * 56
            s.append(f"<path d='M{gx} {cy + 300} q8 -40 -6 -70 M{gx + 20} {cy + 300} q-6 -30 8 -56' stroke='#4fa846' stroke-width='8' fill='none' opacity='{1 - inv * 2:.2f}'/>")
    for sg in (-1, 1):
        tx = cx + sg * 82
        s.append(f"<g transform='translate({tx},{cy}) scale({sg},1)'>"
                 f"<path d='M-10 -170 Q-96 -160 -96 -20 Q-96 120 -10 172 Q30 150 34 20 Q36 -120 -10 -170 Z' fill='#4a4048' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        pr = lerp(1.0, 0.55, inv)
        s.append(f"<g transform='translate(-30,0) scale({pr:.2f})'><path d='M8 -140 Q-64 -130 -64 -10 Q-64 104 0 140 Q22 110 24 10 Q26 -110 8 -140 Z' "
                 f"fill='#f2a1a8' stroke='{INK}' stroke-width='6'/>"
                 + "".join(f"<circle cx='{-38 + (j % 3) * 22}' cy='{-90 + (j // 3) * 42}' r='6' fill='#d97a86'/>" for j in range(15)) + "</g>")
        if inv > 0:
            s.append(f"<path d='M-10 -170 Q-96 -160 -96 -20 Q-96 120 -10 172' fill='none' stroke='#eaf4ff' stroke-width='{12 * inv:.0f}' stroke-linecap='round' opacity='{inv:.2f}'/>")
        s.append("</g>")
    if inv > 0:   # pelo entre los dedos
        for j in range(7):
            yy = cy - 120 + j * 40
            s.append(f"<path d='M{cx - 30} {yy} q30 {10 + 6 * math.sin(t * 3 + j):.0f} 60 0' fill='none' stroke='#f3ecdf' stroke-width='9' stroke-linecap='round' opacity='{inv:.2f}'/>")
        s.append(destellos(cx - 170, cy - 60, (t * 0.7) % 1, 6, 60, "#ffffff"))
        s.append(destellos(cx + 170, cy + 60, (t * 0.7 + 0.5) % 1, 6, 60, "#ffffff"))
    return "".join(s)


def esc_pezunas(t, dur, m):
    s = [cielo("ci3", "#7fc4ff", "#e6f4ff")]
    s.append(f"<circle cx='1680' cy='230' r='70' fill='#fff3b0' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(colinas(800))
    for px, b, sc in ((140, 800, 0.9), (1800, 790, 0.85)):
        s.append(pino(px, b, sc))
    esc = seg(t, m[4] - 0.2, m[4] + 0.6)
    # hoyo con liquen que aparece al escarbar
    if esc > 0:
        hoyo = seg(t, m[4] + 0.2, m[4] + 2.0)
        s.append(f"<ellipse cx='{560 + 300 * 0.9:.0f}' cy='835' rx='{110 * hoyo:.0f}' ry='{30 * hoyo:.0f}' fill='#9fb7cc' stroke='{INK}' stroke-width='6'/>")
        if hoyo > 0.5:
            s.append(liquen(830, 830, 0.8 * hoyo))
    s.append(reno(560, 640, 0.9, t, cabeza=esc * 0.75))
    if esc > 0:   # trocitos de hielo
        for i in range(10):
            k = ((t * 1.6 + i / 10) % 1)
            ix = 760 + 60 * math.sin(i * 2.3) - k * 160; iy = 820 - math.sin(k * math.pi) * 150
            s.append(f"<path d='M{ix:.0f} {iy - 12:.0f} l10 8 l-4 12 l-12 -2 l-4 -10 Z' fill='#e8f6ff' stroke='{INK}' stroke-width='4' opacity='{esc * (1 - k):.2f}'/>")
    # resalta la pezuña (frase 1)
    hl = seg(t, m[1], m[1] + 0.5) * (1 - seg(t, m[2] - 0.2, m[2] + 0.4))
    if hl > 0:
        s.append(f"<circle cx='{560 + 100 * 0.9:.0f}' cy='{640 + 180 * 0.9:.0f}' r='{60 + 10 * math.sin(t * 8):.0f}' fill='none' stroke='#ffd23f' stroke-width='10' opacity='{hl:.2f}'/>")
    # lupa con la suela: verano (frase 2) → invierno (frase 3)
    lp = seg(t, m[2] - 0.3, m[2] + 0.5) * (1 - seg(t, m[4] - 0.4, m[4] + 0.2))
    inv = seg(t, m[3] + 0.3, m[3] + 2.0)
    s.append(lupa(1300, 520, 260, lp, pezuna_suela(1300, 520, inv, t), borde=mix("#7fdc6a", "#9fd8ff", inv)))
    tx = lerp(1700, 1660, seg(t, 0, 2.5)); ty = lerp(420, 770, seg(t, 0, 2.5))
    s.append(trinqui(tx, ty + 6 * math.sin(t * 2), 0.5, t, mira=(-1, 0.3), posado=t > 2.5, estela=t < 2.5,
                     guino=(m[-1] + 1.0 < t < m[-1] + 1.4), boca="o" if m[-1] < t < m[-1] + 1.0 else "sonrisa"))
    s.append(nieve(t, 0.4, 0.5, 0.7))
    return "".join(s)


# ================= capítulo 4: la nariz roja =================
def vasos(cx, cy, k, t):
    """Red de vasos sanguíneos dentro de la nariz (más ramas cuanto mayor es k)."""
    s = [f"<rect x='{cx - 300}' y='{cy - 300}' width='600' height='600' fill='#ffd9cc'/>"]
    r = np.random.default_rng(7)
    ramas = [(cx - 260, cy + r.uniform(-200, 200), 0.0)]
    n = int(6 + 34 * k)
    segs_ = []
    for i in range(n):
        x0, y0, a = ramas[i % len(ramas)]
        a2 = a + r.uniform(-0.9, 0.9)
        L = r.uniform(60, 130)
        x1, y1 = x0 + L * math.cos(a2), y0 + L * math.sin(a2)
        segs_.append((x0, y0, x1, y1, max(4, 14 - i * 0.3)))
        ramas.append((x1, y1, a2))
        if i % 3 == 0:
            ramas.append((cx - 260, cy + r.uniform(-220, 220), r.uniform(-0.4, 0.4)))
    pul = 0.8 + 0.2 * math.sin(t * 7)
    for x0, y0, x1, y1, w in segs_:
        s.append(f"<line x1='{x0:.0f}' y1='{y0:.0f}' x2='{x1:.0f}' y2='{y1:.0f}' stroke='#8a1020' stroke-width='{w + 6:.0f}' stroke-linecap='round'/>")
        s.append(f"<line x1='{x0:.0f}' y1='{y0:.0f}' x2='{x1:.0f}' y2='{y1:.0f}' stroke='{mix('#e8322f', '#ff6a5a', pul)}' stroke-width='{w:.0f}' stroke-linecap='round'/>")
    for i in range(int(10 * k)):   # glóbulos que corren
        x0, y0, x1, y1, w = segs_[(i * 3) % len(segs_)]
        q = (t * 0.8 + i * 0.37) % 1
        s.append(f"<circle cx='{lerp(x0, x1, q):.0f}' cy='{lerp(y0, y1, q):.0f}' r='6' fill='#ffd0c8'/>")
    return "".join(s)


def esc_nariz(t, dur, m):
    th = seg(t, m[1] - 0.3, m[1] + 0.5)
    s = [cielo("ci4", mix("#1d2c5c", "#12063a", th), mix("#5d7fb8", "#2a0f6e", th))]
    s.append(estrellas(t, 1 - th))
    s.append(colinas(800, mix("#e8eef8", "#2a1a8a", th), mix("#b8c8e2", "#1e1070", th), ink=mix(INK, "#140c3a", th)))
    for px, b, sc in ((150, 800, 0.85), (1780, 790, 0.9)):
        s.append(pino(px, b, sc, col=mix("#246b45", "#1a1070", th), nev=mix("#ffffff", "#3040c0", th), ink=mix(INK, "#140c3a", th)))
    pal = {k: mix(PAL_RENO[k], PAL_TERMICA[k], th) for k in PAL_RENO}
    nz = seg(t, m[1] + 0.2, m[1] + 1.2)
    rx, ry, sc = 760, 630, 1.0
    s.append(reno(rx, ry, sc, t, pal=pal, nariz=nz * (0.85 + 0.15 * math.sin(t * 5)), boca=th < 0.5))
    if th > 0:   # aliento cálido y cabeza templada
        cab = seg(t, m[3] + 2.0, m[3] + 3.2)
        s.append(f"<circle cx='{rx + 230}' cy='{ry - 170}' r='{70 + 6 * math.sin(t * 3):.0f}' fill='#ffb040' opacity='{0.4 * cab:.2f}'/>")
        for i in range(4):
            k = ((t * 0.6 + i / 4) % 1)
            s.append(f"<circle cx='{rx + 330 + k * 120:.0f}' cy='{ry - 140 - k * 40:.0f}' r='{14 + k * 30:.0f}' fill='#ffd23f' opacity='{0.4 * (1 - k) * th:.2f}'/>")
    s.append(destellos(rx + 306, ry - 140, seg(t, m[1] + 0.4, m[1] + 2.0), 12, 160, "#fff6a8"))
    # copos que se acercan a la nariz y se derriten (frase 3)
    if t > m[3] - 0.2:
        for i in range(6):
            k = ((t - m[3]) * 0.6 + i / 6) % 1
            fx = lerp(1250, rx + 320, k) + 30 * math.sin(i * 3); fy = lerp(300 + i * 60, ry - 140, k)
            s.append(f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='{9 * (1 - k * 0.8):.0f}' fill='{mix('#ffffff', '#6ad8ff', th)}' opacity='{1 - k:.2f}'/>")
    # visor de la cámara térmica
    vis = seg(t, 0.4, 1.2)
    if vis > 0:
        c = "#ffffff"
        x0, y0, x1, y1 = 300, 230, 1180, 900
        L = 70
        s.append(f"<g opacity='{vis * 0.9:.2f}' fill='none' stroke='{c}' stroke-width='10' stroke-linecap='round'>"
                 f"<path d='M{x0} {y0 + L} L{x0} {y0} L{x0 + L} {y0} M{x1 - L} {y0} L{x1} {y0} L{x1} {y0 + L} "
                 f"M{x1} {y1 - L} L{x1} {y1} L{x1 - L} {y1} M{x0 + L} {y1} L{x0} {y1} L{x0} {y1 - L}'/></g>"
                 f"<circle cx='{x0 + 50}' cy='{y0 + 50}' r='14' fill='#ff3b2a' opacity='{vis * (0.5 + 0.5 * (math.sin(t * 6) > 0)):.2f}'/>")
        if th > 0:   # barra de colores (de frío a calor)
            cols = ["#1a1070", "#3b3fd6", "#4fd3ff", "#4fd36b", "#ffd23f", "#ff7a2a", "#ff3b2a", "#ffffff"]
            for i, cc in enumerate(cols):
                s.append(f"<rect x='{x1 + 40}' y='{y1 - 60 - i * 70}' width='40' height='70' fill='{cc}' stroke='{INK}' stroke-width='4' opacity='{th:.2f}'/>")
    # lupa con los vasos sanguíneos (frase 2)
    lp = seg(t, m[2] - 0.2, m[2] + 0.6) * (1 - seg(t, m[3] + 0.6, m[3] + 1.3))
    s.append(lupa(1580, 480, 220, lp, vasos(1580, 480, seg(t, m[2], m[2] + 2.5), t), borde="#ff7a6a"))
    s.append(trinqui(150 + 12 * math.sin(t * 0.8), 560 + 14 * math.sin(t * 1.7), 0.45, t, mira=(1, 0.4),
                     boca="o" if m[1] < t < m[1] + 2 else "sonrisa"))
    return "".join(s)


# ================= capítulo 5: el secreto del trineo =================
def esc_astas(t, dur, m):
    noche = seg(t, m[3] - 0.6, m[3] + 0.8)
    s = [cielo("ci5", mix("#6f8fd0", "#0b1640", noche), mix("#ffd9c0", "#2c4f8f", noche)), estrellas(t, noche), aurora(t, noche * 0.8, 120)]
    lx, ly = 1500, 330
    s.append(f"<circle cx='{lx}' cy='{ly}' r='170' fill='#fff7d6' opacity='{0.2 * noche:.2f}'/>"
             f"<circle cx='{lx}' cy='{ly}' r='120' fill='#fff3c4' stroke='{INK}' stroke-width='{LW}' opacity='{noche:.2f}'/>")
    # el trineo con renos con astas cruza la Luna (frase 3)
    k = seg(t, m[3] + 0.2, m[3] + 4.2)
    if 0 < k < 1:
        tx = lerp(1040, 2050, k); ty = lerp(420, 260, k) + 20 * math.sin(k * 6)
        sil = "#1a1530"
        pal = {kk: sil for kk in PAL_RENO}
        g = [f"<g transform='translate({tx:.0f},{ty:.0f}) scale(0.2)'>"]
        for i in range(3):
            g.append(reno(380 * i + 340, 0, 1.0, t, paso=10, pal=pal, fase=i, hembra=False))
        g.append(trinqui(-100, 60, 1.6, t, estela=False).replace("#e8453c", sil).replace("#ffc83a", sil).replace("#3fb56a", sil).replace("#ffd23f", sil))
        g.append("</g>")
        s.append("".join(g))
    s.append(colinas(800, mix("#fbf4ee", "#e8eef8", noche), mix("#f0dcd0", "#b8c8e2", noche)))
    for px, b, sc in ((110, 800, 0.85), (1840, 800, 0.9)):
        s.append(pino(px, b, sc))
    # astas del macho que se caen (frase 1)
    cae = seg(t, m[1] + 0.6, m[1] + 1.6)
    mx, my, ms = 520, 640, 0.95
    s.append(reno(mx, my, ms, t, A=1.25, astas_op=0 if cae > 0 else 1.0, guino=False, fase=0.5))
    if cae > 0:
        ax = lerp(mx + ms * 206, mx + 120, cae); ay = lerp(my - ms * 214, my + 165, cae ** 1.6)
        rot = 80 * cae
        s.append(f"<g transform='translate({ax:.0f},{ay:.0f}) rotate({rot:.0f}) scale({ms:.2f})'>{astas(1.25, PAL_RENO['astas'], INK)}</g>")
        if cae >= 1:
            s.append(destellos(ax, ay, seg(t, m[1] + 1.6, m[1] + 2.6), 8, 120, "#ffffff"))
    # la hembra conserva las suyas
    fx, fy, fs = 1180, 655, 0.85
    s.append(reno(fx, fy, fs, t, A=0.78, dirx=-1, hembra=True, guino=(m[3] + 2.6 < t < m[3] + 3.1), fase=1.7))
    br = seg(t, m[2], m[2] + 0.6) * (1 - seg(t, m[3] - 0.4, m[3]))
    if br > 0:
        s.append(f"<circle cx='{fx - fs * 260:.0f}' cy='{fy - fs * 360:.0f}' r='{140 + 10 * math.sin(t * 5):.0f}' fill='#fff3a0' opacity='{0.3 * br:.2f}'/>")
        s.append(destellos(fx - fs * 260, fy - fs * 360, ((t - m[2]) * 0.8) % 1, 10, 170, "#fff3a0"))
    if t > m[3] + 2.4:   # corazoncitos
        for i in range(5):
            kk = ((t - m[3] - 2.4) * 0.5 + i / 5) % 1
            hx = fx - 260 * fs + 60 * math.sin(i * 2 + t); hy = fy - 300 - kk * 260
            s.append(f"<path transform='translate({hx:.0f},{hy:.0f}) scale(1.4)' d='M0 18 C-30 -6 -22 -30 0 -16 C22 -30 30 -6 0 18 Z' "
                     f"fill='#ff5a8a' stroke='{INK}' stroke-width='5' opacity='{1 - kk:.2f}'/>")
    s.append(trinqui(250 + 20 * math.sin(t * 0.9), 360 + 14 * math.sin(t * 1.7), 0.5, t, mira=(-1 if t < m[2] else 1, 0.5),
                     boca="o" if m[1] + 1.4 < t < m[1] + 3 or t > m[3] + 2.4 else "sonrisa"))
    s.append(nieve(t, 0.5 * (0.3 + noche), 0.6, 0.8))
    return "".join(s)


# ================= despedida =================
def esc_final(t, dur, m):
    s = [cielo("cif", "#0b1640", "#3a5fa0"), estrellas(t), aurora(t, 1.0, 140)]
    s.append(colinas(790, "#eef4ff", "#cddcf2"))
    for px, b, sc in ((120, 800, 0.9), (260, 790, 0.6), (1700, 780, 0.75), (1850, 800, 0.95)):
        s.append(pino(px, b, sc, col="#246b45"))
    for i, (cx, sc, fa) in enumerate(((720, 0.42, 0.0), (980, 0.38, 1.4))):   # dos renos paseando abajo
        s.append(reno(cx + 30 * math.sin(t * 0.3 + i), 760, sc, t, paso=5, fase=fa, A=0.8, hembra=True))
    ex = lerp(-200, 420, seg(t, 0, 3)) + 20 * math.sin(t * 1.3)
    ey = lerp(260, 520, seg(t, 0, 3.2)) + 20 * math.sin(t * 2.2)
    s.append(trinqui(ex, ey, 0.8, t, ang=-4 + 6 * math.sin(t * 1.7), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=(0.8, -0.2)))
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
    {"titulo": "¿Los renos pueden ver lo invisible?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que los renos tienen superpoderes… y uno es ver lo invisible?",
                "Esta Nochebuena volamos al Ártico con Trinqui, nuestro trineíto.",
                "Y al final, ¡el gran secreto del trineo de Papá Noel!",
                "Suscríbete para no perderte ningún viaje."]},
    {"titulo": "1. Ojos que ven el ultravioleta", "escena": esc_uv, "tarjeta": "CAPÍTULO 1 · OJOS ULTRAVIOLETA",
     "frases": ["Primera parada: Laponia, en pleno invierno. Todo es blanco y casi no hay luz.",
                "Para nosotros, el liquen que comen los renos casi desaparece en la nieve.",
                "Pero los renos ven la luz ultravioleta, que para nuestros ojos es invisible.",
                "La nieve rebota casi toda esa luz, y el liquen se la traga: ¡para un reno se ve negro como el carbón!",
                "Y lo mismo pasa con el pelo blanco de los lobos. ¡No se pueden esconder!"],
     "grandes": {2: "ULTRAVIOLETA", 4: "¡TE VEO!"}},
    {"titulo": "2. El reno que hace clic", "escena": esc_clic, "tarjeta": "CAPÍTULO 2 · CLIC, CLIC, CLIC",
     "frases": ["De repente se levanta una ventisca. ¡No se ve nada!",
                "Pero escucha… clic, clic, clic.",
                "Es el sonido de los renos al andar: unos tendones de sus patas resbalan sobre los huesos y hacen clic.",
                "Los expertos creen que así la manada no se pierde, aunque haya niebla o tormenta.",
                "Y cuanto más grande es el reno… ¡más fuerte suena su clic!"],
     "grandes": {1: "¡CLIC!"}},
    {"titulo": "3. Pezuñas de verano y de invierno", "escena": esc_pezunas, "tarjeta": "CAPÍTULO 3 · ZAPATOS DE INVIERNO",
     "frases": ["La tormenta pasa, y Trinqui se posa junto a un reno.",
                "Mira sus pezuñas: son anchísimas, como raquetas de nieve, para no hundirse.",
                "En verano tienen unas almohadillas blanditas, como esponjas, que se agarran al suelo blando.",
                "Pero en invierno las almohadillas se encogen, y queda al aire un borde duro y afilado…",
                "¡que corta la nieve y el hielo para llegar a la comida!",
                "Pero el siguiente secreto solo se ve… ¡con una cámara especial!"],
     "grandes": {3: "¡AFILADAS!"}},
    {"titulo": "4. La nariz roja es de verdad", "escena": esc_nariz, "tarjeta": "CAPÍTULO 4 · LA NARIZ ROJA",
     "frases": ["Unos científicos grabaron a unos renos con una cámara térmica, que ve el calor.",
                "Y sorpresa: ¡su nariz se veía roja de verdad!",
                "Dentro tienen un veinticinco por ciento más de vasitos de sangre que nosotros.",
                "Esa sangre calentita evita que la nariz se congele, y ayuda a que su cerebro no pase ni frío ni calor.",
                "¡Es como llevar una estufita en la punta de la nariz!"],
     "grandes": {1: "¡ROJA!", 2: "+25 %"}, "extra": 0.8},
    {"titulo": "5. El secreto del trineo de Papá Noel", "escena": esc_astas, "tarjeta": "CAPÍTULO 5 · EL SECRETO DEL TRINEO",
     "frases": ["Y ahora, el secreto más grande. En los renos, tanto los machos como las hembras tienen astas.",
                "Pero los machos las pierden a finales de otoño, y en Navidad la mayoría ya no tiene.",
                "Las hembras, en cambio, las conservan todo el invierno, hasta que nacen sus crías en primavera.",
                "Así que los renos con astas que tiran del trineo en Nochebuena… ¡seguramente son chicas!"],
     "grandes": {1: "¡SIN ASTAS!", 3: "¡SON CHICAS!"}, "extra": 1.2},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje de Nochebuena con los renos.",
                "Si te ha gustado, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Cada día, una historia nueva llena de curiosidades… ¡y Trinqui ya está preparando su próximo vuelo!",
                "¡Feliz Navidad, y nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
