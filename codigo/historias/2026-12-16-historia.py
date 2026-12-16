"""Episodio: "Safari por la sabana africana" con Rodi, un pequeño todoterreno explorador.

Datos (verificados el 16-12-2026):
- Cebras y tábanos: los tábanos se acercan a las cebras tanto como a los caballos, pero al llegar casi no
  consiguen posarse (pasan de largo o chocan contra ellas); con caballos vestidos con mantas negras,
  blancas y de rayas, casi ninguno aterrizó en las de rayas (Caro, How et al., PLOS ONE, 20-02-2019;
  UC Davis News «How Zebra Stripes Disrupt Flies' Flight Patterns»; PBS NOVA 2019).
- León: en la sabana abierta su rugido se oye a más de 8 km (5 millas); se midió un rugido de 114 dB,
  casi tan fuerte como un trueno (Smithsonian's National Zoo «Do lions actually purr?», 2024).
- Jirafa: su corazón pesa unos 11 kg, como la rueda de un coche, y empuja la sangre 2 m hacia arriba hasta
  el cerebro; su presión arterial es casi el doble que la de un mamífero típico (200-250 mmHg)
  (Giraffe Conservation Foundation «How does a giraffe's heart work?»; BBC Discover Wildlife).
- Hipopótamo: no sabe nadar ni flota (es demasiado denso); camina o corre por el fondo del río, aguanta
  la respiración unos 5 minutos y, dormido, un reflejo lo hace subir a respirar sin despertarse
  (National Geographic «Hippopotamus», citando al San Diego Zoo).
- Elefantes: notan con las patas (y la trompa) las vibraciones que sus llamadas graves producen en el
  suelo; esas señales sísmicas pueden viajar unos 16-32 km (10-20 millas); al «escuchar» se inclinan
  hacia delante, levantan una pata y se quedan quietos (Stanford News 2001, O'Connell-Rodwell;
  Stanford Medicine News 2007 «Caller ID in the wild»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-16-historia"
TITULO = "Safari por la sabana africana"
VOZ = "ef_dora"
VELOCIDAD = 0.95
MUSICA = 42

W, H = 1920, 1080
rng = np.random.default_rng(1612)
HIERBAS = [(rng.uniform(-3000, 5000), rng.uniform(0, 1), rng.uniform(0.7, 1.3), rng.uniform(0, 6)) for _ in range(260)]
PIEDRAS = [(rng.uniform(0, W), rng.uniform(905, 1040), rng.uniform(10, 26)) for _ in range(40)]
BURBS = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(5, 13)) for _ in range(30)]
MOSCAS = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(0, 6.28)) for _ in range(10)]


# ================= piezas comunes =================
def cielo(id_, top, bot, y0=0, y1=H):
    return (f"<defs><linearGradient id='{id_}' gradientUnits='userSpaceOnUse' x1='0' y1='{y0}' x2='0' y2='{y1}'>"
            f"<stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{bot}'/></linearGradient></defs>"
            f"<rect x='-4000' y='-3000' width='10000' height='7000' fill='url(#{id_})'/>")


def sol(x, y, r, col="#ffe066", halo="#fff3b0"):
    return (f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * 2.0:.0f}' fill='{halo}' opacity='0.35'/>"
            f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")


def nube(x, y, sc, col="#ffffff", op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def pajaros(t, y0, n=3, vel=70, col=INK, fase=0):
    s = []
    for i in range(n):
        bx = (t * vel + i * 380 + fase) % 2300 - 200
        by = y0 + 40 * i + 12 * math.sin(t * 2.5 + i)
        w = 16 * math.sin(t * 9 + i)
        s.append(f"<path d='M{bx - 26:.0f} {by + w:.0f} Q{bx - 13:.0f} {by - 13:.0f} {bx:.0f} {by:.0f} Q{bx + 13:.0f} {by - 13:.0f} {bx + 26:.0f} {by + w:.0f}' "
                 f"fill='none' stroke='{col}' stroke-width='6' stroke-linecap='round'/>")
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


def ondas(cx, cy, t, k, n=4, rmax=900, col="#ffffff", ancho=10, periodo=1.4, ry=1.0):
    if k <= 0:
        return ""
    s = []
    for i in range(n):
        f = ((t / periodo) + i / n) % 1
        r = 40 + f * rmax
        s.append(f"<ellipse cx='{cx:.0f}' cy='{cy:.0f}' rx='{r:.0f}' ry='{r * ry:.0f}' fill='none' stroke='{col}' "
                 f"stroke-width='{ancho * (1 - f) + 2:.1f}' opacity='{k * (1 - f) * 0.85:.2f}'/>")
    return "".join(s)


def colinas(y, col, x0=-3000, x1=5000):
    pts = " ".join(f"Q{x + 200} {y - 70 - 40 * math.sin(x * 0.003)} {x + 400} {y}" for x in range(x0, x1, 400))
    return f"<path d='M{x0} {y} {pts} L{x1} 1600 L{x0} 1600 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"


def suelo(y, col, col2, x0=-3000, x1=5000):
    pts = " ".join(f"Q{x + 250} {y - 18} {x + 500} {y}" for x in range(x0, x1, 500))
    return (f"<path d='M{x0} {y} {pts} L{x1} 1700 L{x0} 1700 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='{x0}' y='{y + 150}' width='{x1 - x0}' height='1600' fill='{col2}'/>")


def hierbas(t, y0, y1, col="#c99a2e", x0=-300, x1=2200, n=None, viento=1.0):
    s = []
    for hx, fy, sc, f in HIERBAS[:n] if n else HIERBAS:
        if not (x0 <= hx <= x1):
            continue
        y = lerp(y0, y1, fy)
        sw = 10 * viento * math.sin(t * 1.8 + f)
        e = sc * (0.6 + 0.6 * fy)
        s.append(f"<path transform='translate({hx:.0f},{y:.0f}) scale({e:.2f})' d='M-14 0 Q-16 -30 {-26 + sw:.0f} -52 M0 0 Q0 -40 {sw:.0f} -70 M14 0 Q16 -30 {26 + sw:.0f} -50' "
                 f"fill='none' stroke='{col}' stroke-width='7' stroke-linecap='round'/>")
    return "".join(s)


def acacia(x, base, s=1.0, copa="#5f9e3a", tronco="#7a4a2a", sil=None):
    """Acacia de la sabana: tronco que se abre en ramas y copa plana como un paraguas."""
    h = 300 * s
    cy = base - h
    ramas = [(x, base, x, base - h * 0.5), (x, base - h * 0.5, x - 95 * s, cy + 18 * s),
             (x, base - h * 0.5, x + 80 * s, cy + 14 * s), (x, base - h * 0.55, x + 8 * s, cy)]
    g = []
    for x0, y0, x1, y1 in ramas:
        g.append(f"<path d='M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}' stroke='{sil or INK}' stroke-width='{34 * s:.0f}' stroke-linecap='round'/>")
    if not sil:
        for x0, y0, x1, y1 in ramas:
            g.append(f"<path d='M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}' stroke='{tronco}' stroke-width='{20 * s:.0f}' stroke-linecap='round'/>")
    el = [(-110, 0, 110, 34), (-30, -20, 125, 42), (85, -6, 120, 36), (160, 10, 72, 26), (-190, 10, 64, 24)]
    if not sil:
        for ex, ey, rx, ry in el:
            g.append(f"<ellipse cx='{x + ex * s:.0f}' cy='{cy + ey * s:.0f}' rx='{rx * s:.0f}' ry='{ry * s:.0f}' fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}'/>")
    for ex, ey, rx, ry in el:
        g.append(f"<ellipse cx='{x + ex * s:.0f}' cy='{cy + ey * s:.0f}' rx='{rx * s:.0f}' ry='{ry * s:.0f}' fill='{sil or copa}'/>")
    if not sil:
        for ex, ey, rx, ry in el[:3]:
            g.append(f"<ellipse cx='{x + ex * s:.0f}' cy='{cy + (ey - 10) * s:.0f}' rx='{rx * 0.6 * s:.0f}' ry='{ry * 0.35 * s:.0f}' fill='{mix(copa, '#ffffff', 0.25)}'/>")
    return "".join(g)


def polvo(x, y, t, k, n=6, lado=-1, col="#e8d2a0"):
    if k <= 0:
        return ""
    s = []
    for i in range(n):
        f = (t * 1.6 + i / n) % 1
        px = x + lado * (20 + f * 160) + 10 * math.sin(i * 3)
        py = y - 20 - f * 60 - (i % 3) * 12
        s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{14 + f * 34:.0f}' fill='{col}' stroke='{INK}' stroke-width='4' opacity='{k * (1 - f) * 0.9:.2f}'/>")
    return "".join(s)


def rodi(x, y, s, t, ang=0.0, guino=False, vel=0.0, susto=0.0, rueda=True, mira=1.0):
    """Rodi: todoterreno de safari naranja, con un faro redondo que es su ojo, antena con banderín y rueda de repuesto."""
    parp = 0.12 if (t % 3.6) < 0.13 or guino else 1.0
    giro = -t * vel * 260
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    g.append(f"<ellipse cx='0' cy='-2' rx='200' ry='14' fill='#000' opacity='0.15'/>")
    # antena con banderín
    w = 12 * math.sin(t * 7)
    g.append(f"<path d='M-150 -160 L-172 -330' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
             f"<path d='M-172 -330 Q-140 {-336 + w:.0f} -112 {-318 + w:.0f} Q-140 {-306 + w * 0.5:.0f} -170 -296 Z' fill='#e8382f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # rueda de repuesto
    if rueda:
        g.append(f"<circle cx='-188' cy='-122' r='44' fill='#2b2b2b' stroke='{INK}' stroke-width='7'/><circle cx='-188' cy='-122' r='19' fill='#c9ced6' stroke='{INK}' stroke-width='5'/>")
    # asientos y barra antivuelco
    g.append(f"<rect x='-118' y='-222' width='58' height='70' rx='14' fill='#8a4b2a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='-40' y='-212' width='52' height='60' rx='14' fill='#8a4b2a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-142 -158 L-126 -258 L22 -258 L34 -158' fill='none' stroke='{INK}' stroke-width='17' stroke-linejoin='round'/>"
             f"<path d='M-142 -158 L-126 -258 L22 -258 L34 -158' fill='none' stroke='#c9ced6' stroke-width='8' stroke-linejoin='round'/>")
    # parabrisas
    g.append(f"<path d='M40 -158 L62 -252 L88 -248 L70 -158 Z' fill='#bfe6ff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # carrocería
    g.append(f"<path d='M-180 -160 L60 -160 Q120 -164 170 -150 Q198 -140 198 -112 L198 -70 Q198 -48 176 -48 L-158 -48 Q-180 -48 -180 -70 Z' "
             f"fill='#f5a524' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-172' y='-126' width='362' height='18' fill='#3f9a5a'/>")
    g.append(f"<path d='M-36 -152 L-36 -60' stroke='#c97f14' stroke-width='6' stroke-linecap='round'/>"
             f"<rect x='-26' y='-100' width='26' height='9' rx='4' fill='#7a4a14'/>")
    # pasos de rueda y ruedas
    for wx in (-105, 112):
        g.append(f"<path d='M{wx - 66} -48 A66 66 0 0 1 {wx + 66} -48 Z' fill='#c97f14' stroke='{INK}' stroke-width='6'/>")
    for wx in (-105, 112):
        g.append(f"<g transform='translate({wx},-50) rotate({giro:.0f})'><circle r='50' fill='#2b2b2b' stroke='{INK}' stroke-width='7'/>"
                 f"<circle r='23' fill='#c9ced6' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M-21 0 L21 0 M0 -21 L0 21' stroke='{INK}' stroke-width='5'/></g>")
    # parachoques
    g.append(f"<rect x='186' y='-96' width='28' height='44' rx='9' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>")
    # ojo-faro
    ojo = 1 + 0.25 * susto
    g.append(f"<circle cx='150' cy='-118' r='{38 * ojo:.0f}' fill='#ffe9a8' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<ellipse cx='150' cy='-118' rx='{28 * ojo:.0f}' ry='{28 * ojo * parp:.1f}' fill='#ffffff'/>")
    if parp > 0.5:
        g.append(f"<circle cx='{150 + 8 * mira:.0f}' cy='-116' r='{14 * (1 - 0.3 * susto):.1f}' fill='{INK}'/><circle cx='{146 + 8 * mira:.0f}' cy='-122' r='5' fill='#fff'/>")
    ceja = -168 - 14 * susto
    g.append(f"<path d='M118 {ceja + 8:.0f} Q150 {ceja - 6:.0f} 180 {ceja + 6:.0f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<circle cx='122' cy='-84' r='11' fill='#ff8fa3' opacity='0.75'/>")
    if susto > 0.35:
        g.append(f"<ellipse cx='168' cy='-70' rx='11' ry='{8 + 6 * susto:.0f}' fill='#7a2a2a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M140 -76 Q162 -60 184 -74' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def mosca(x, y, s, t, quieta=False):
    """Tábano: cuerpo gris pardo, ojos verdes enormes y alas transparentes que zumban."""
    a = 0.35 + 0.65 * abs(math.sin(t * 40 + x)) if not quieta else 0.5
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.2f})'>"
            f"<ellipse cx='-8' cy='-14' rx='22' ry='{11 * a + 3:.1f}' transform='rotate(-25 -8 -14)' fill='#e8f6ff' fill-opacity='0.7' stroke='{INK}' stroke-width='3'/>"
            f"<ellipse cx='8' cy='-14' rx='22' ry='{11 * a + 3:.1f}' transform='rotate(25 8 -14)' fill='#e8f6ff' fill-opacity='0.7' stroke='{INK}' stroke-width='3'/>"
            f"<ellipse cx='-6' cy='0' rx='22' ry='12' fill='#6b5a48' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M-14 -8 L-14 8 M-4 -10 L-4 10' stroke='#4a3a2a' stroke-width='3'/>"
            f"<circle cx='17' cy='-2' r='11' fill='#3fae6a' stroke='{INK}' stroke-width='4'/></g>")


def boink(x, y, k):
    if k <= 0 or k >= 1:
        return ""
    r = 10 + 30 * k
    pts = " ".join(f"{x + (r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5):.0f},{y + (r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5):.0f}" for i in range(10))
    return f"<polygon points='{pts}' fill='#fff6a8' stroke='{INK}' stroke-width='4' opacity='{1 - k:.2f}'/>"


# ---------- cebra y caballo ----------
TORSO = "M-125 -160 Q-128 -222 -60 -226 L60 -226 Q128 -224 138 -168 Q140 -118 100 -112 L-96 -112 Q-126 -116 -125 -160 Z"
CUELLO = "M70 -222 L118 -318 L166 -292 L138 -172 Z"
CABEZA = "M110 -322 Q140 -350 172 -322 L224 -262 Q234 -240 212 -230 Q192 -226 176 -244 L126 -292 Z"


def equido(x, y, s, t, uid, tipo="cebra", manta=None, dirx=1, anda=0.0, baja=0.0, sil=None):
    """Cebra (o caballo) de perfil mirando a la derecha (dirx=-1 la gira). manta: 'negra', 'blanca' o 'rayas'."""
    cebra = tipo == "cebra"
    col = sil or ("#f8f6ef" if cebra else "#b0713f")
    crin = sil or (INK if cebra else "#4a2a18")
    pata_c = sil or ("#f8f6ef" if cebra else "#9a5f33")
    parp = 0.15 if (t % 4.3 + uid * 0.7) % 4.3 < 0.13 else 1
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    # patas
    for i, lx in enumerate((-92, -64, 70, 98)):
        sw = anda * 16 * math.sin(t * 7 + (i % 2) * math.pi + (i // 2) * 1.2)
        g.append(f"<path d='M{lx} -125 L{lx + sw:.0f} -12' stroke='{sil or INK}' stroke-width='28' stroke-linecap='round'/>"
                 f"<path d='M{lx} -125 L{lx + sw:.0f} -14' stroke='{pata_c}' stroke-width='16' stroke-linecap='round'/>")
        if cebra and not sil:
            for k in range(4):
                f = (k + 0.5) / 4.6
                px = lerp(lx, lx + sw, f); py = lerp(-118, -20, f)
                g.append(f"<path d='M{px - 8:.0f} {py:.0f} L{px + 8:.0f} {py + 3:.0f}' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<rect x='{lx + sw - 11:.0f}' y='-18' width='22' height='16' rx='4' fill='{sil or '#3a2a22'}' stroke='{sil or INK}' stroke-width='4'/>")
    # cola
    cw = 10 * math.sin(t * 3 + uid)
    g.append(f"<path d='M-122 -195 Q-150 -165 {-146 + cw:.0f} -118' fill='none' stroke='{sil or INK}' stroke-width='12' stroke-linecap='round'/>"
             f"<path d='M-122 -195 Q-150 -165 {-146 + cw:.0f} -118' fill='none' stroke='{col}' stroke-width='5' stroke-linecap='round'/>"
             f"<ellipse cx='{-146 + cw:.0f}' cy='-106' rx='10' ry='18' fill='{crin}'/>")
    rot = 58 * baja
    cab = f"<g transform='rotate({rot:.1f} 104 -205)'>"
    if sil:
        g.append(f"<path d='{TORSO}' fill='{sil}'/>{cab}<path d='{CUELLO}' fill='{sil}'/><path d='{CABEZA}' fill='{sil}'/>"
                 f"<path d='M122 -326 L116 -362 L140 -334 Z M140 -330 L140 -366 L156 -330 Z' fill='{sil}'/></g></g>")
        return "".join(g)
    # contorno conjunto
    g.append(f"<path d='{TORSO}' fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}' stroke-linejoin='round'/>")
    g.append(cab + f"<path d='{CUELLO}' fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}' stroke-linejoin='round'/>"
             f"<path d='{CABEZA}' fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}' stroke-linejoin='round'/>"
             f"<path d='M122 -326 L114 -366 L142 -334 Z M142 -330 L142 -368 L160 -328 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    g.append(f"<path d='{TORSO}' fill='{col}'/>")
    g.append(cab + f"<path d='{CUELLO}' fill='{col}'/><path d='{CABEZA}' fill='{col}'/></g>")
    if cebra:
        g.append(f"<defs><clipPath id='cz{uid}'><path d='{TORSO}'/></clipPath><clipPath id='cc{uid}'><path d='{CUELLO}'/><path d='{CABEZA}'/></clipPath></defs>")
        rayas = "".join(f"<path d='M{rx} -232 Q{rx + 14} -170 {rx - 4} -104' fill='none' stroke='{INK}' stroke-width='12'/>" for rx in range(-112, 140, 25))
        rayas += "".join(f"<path d='M-130 {ry} Q-112 {ry - 8} -92 {ry + 6}' fill='none' stroke='{INK}' stroke-width='10'/>" for ry in (-205, -180, -155, -130))
        g.append(f"<g clip-path='url(#cz{uid})'>{rayas}</g>")
        rc = ""
        for k in range(6):
            f = k / 5.5
            cx_, cy_ = lerp(102, 140, f), lerp(-198, -305, f)
            rc += f"<path d='M{cx_ - 48:.0f} {cy_ - 16:.0f} L{cx_ + 48:.0f} {cy_ + 16:.0f}' stroke='{INK}' stroke-width='11'/>"
        for k in range(3):
            rc += f"<path d='M{150 + k * 18} -332 L{120 + k * 22} -284' stroke='{INK}' stroke-width='7'/>"
        g.append(cab + f"<g clip-path='url(#cc{uid})'>{rc}</g></g>")
    if manta:
        g.append(f"<defs><clipPath id='cm{uid}'><path d='{TORSO}'/></clipPath></defs>")
        fondo = {"negra": "#26221f", "blanca": "#fbfaf5", "rayas": "#fbfaf5"}[manta]
        mm = f"<rect x='-108' y='-240' width='200' height='112' fill='{fondo}'/>"
        if manta == "rayas":
            mm += "".join(f"<rect x='{rx}' y='-240' width='12' height='112' fill='{INK}'/>" for rx in range(-104, 92, 24))
        g.append(f"<g clip-path='url(#cm{uid})'>{mm}</g>"
                 f"<path d='M-108 -226 L-108 -130 Q-8 -118 92 -130 L92 -226' fill='none' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M70 -226 L70 -120' stroke='#c9a227' stroke-width='9'/>")
    # crin, ojo, hocico
    if cebra:
        g.append(cab + f"<path d='M72 -226 L120 -322' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
                 f"<path d='M72 -226 L120 -322' stroke='#f8f6ef' stroke-width='14' stroke-dasharray='8 9'/>")
    else:
        g.append(cab + f"<path d='M72 -226 Q90 -280 120 -322' fill='none' stroke='{crin}' stroke-width='24' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='212' cy='-246' rx='22' ry='17' fill='{'#3a3a3a' if cebra else '#6e4426'}'/>"
             f"<circle cx='216' cy='-250' r='4' fill='#111'/>"
             f"<g transform='translate(152,-304) scale(1,{parp})'><circle r='10' fill='{INK}'/><circle cx='-3' cy='-4' r='3.5' fill='#fff'/></g>"
             f"<path d='M196 -232 Q204 -228 212 -230' fill='none' stroke='#111' stroke-width='4' stroke-linecap='round'/></g>")
    g.append("</g>")
    return "".join(g)


# ---------- león ----------
def leon(x, y, s, t, despierto=0.0, ruge=0.0, cabeza_y=0.0):
    """León tumbado mirando a la izquierda: gran melena, cara de frente y patas delanteras estiradas."""
    cola = 18 * math.sin(t * 2.2)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    g.append(f"<ellipse cx='20' cy='-4' rx='260' ry='16' fill='#000' opacity='0.15'/>")
    g.append(f"<path d='M215 -40 Q290 -20 {300 + cola * 0.4:.0f} -60 Q{305 + cola:.0f} -90 {290 + cola:.0f} -110' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M215 -40 Q290 -20 {300 + cola * 0.4:.0f} -60 Q{305 + cola:.0f} -90 {290 + cola:.0f} -110' fill='none' stroke='#e0a44a' stroke-width='7' stroke-linecap='round'/>"
             f"<ellipse cx='{290 + cola:.0f}' cy='-118' rx='14' ry='20' fill='#7a3d18' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M-110 -30 Q-125 -150 -40 -178 Q100 -195 190 -152 Q238 -112 218 -32 Q205 -4 150 -6 L-90 -6 Q-110 -10 -110 -30 Z' fill='#e0a44a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M95 -40 Q120 -125 200 -100' fill='none' stroke='#c98a36' stroke-width='9' stroke-linecap='round'/>")
    g.append(f"<path d='M-40 -20 Q40 -6 140 -20' fill='none' stroke='#f2c983' stroke-width='14' stroke-linecap='round'/>")
    # patas delanteras
    for py in (-36, -14):
        g.append(f"<rect x='-282' y='{py - 4}' width='190' height='36' rx='18' fill='#e7b05a' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<path d='M-266 {py + 2} L-266 {py + 26} M-252 {py + 2} L-252 {py + 26}' stroke='{INK}' stroke-width='4'/>")
    # cabeza con melena
    hy = -150 - 18 * despierto - 10 * ruge + cabeza_y
    g.append(f"<g transform='translate(-150,{hy:.0f}) rotate({-8 * ruge:.1f})'>")
    pts = []
    for i in range(22):
        a = i / 22 * 2 * math.pi
        r = (112 if i % 2 == 0 else 86) + 4 * math.sin(t * 3 + i)
        pts.append(f"{r * math.cos(a):.0f},{r * math.sin(a) * 1.02:.0f}")
    g.append(f"<polygon points='{' '.join(pts)}' fill='#b5652a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<circle r='80' fill='#9c5221' opacity='0.5'/>")
    for ex in (-46, 46):
        g.append(f"<circle cx='{ex}' cy='-56' r='20' fill='#e0a44a' stroke='{INK}' stroke-width='6'/><circle cx='{ex}' cy='-56' r='9' fill='#c98a36'/>")
    g.append(f"<ellipse cx='0' cy='4' rx='62' ry='70' fill='#e7b05a' stroke='{INK}' stroke-width='{LW}'/>")
    # ojos
    for ex in (-24, 24):
        if despierto > 0.5:
            parp = 0.15 if (t % 3.9) < 0.13 else 1
            g.append(f"<g transform='translate({ex},-14) scale(1,{parp})'><ellipse rx='11' ry='12' fill='#fff8d8' stroke='{INK}' stroke-width='4'/>"
                     f"<circle cx='{-3:.0f}' r='6' fill='{INK}'/></g>")
        else:
            g.append(f"<path d='M{ex - 11} -12 Q{ex} -4 {ex + 11} -12' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<path d='M-20 -32 L-8 -26 M20 -32 L8 -26' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # hocico y boca
    abre = 95 * ruge
    if abre > 2:
        g.append(f"<path d='M-34 26 Q0 {36 + abre:.0f} 34 26 Q0 34 -34 26 Z' fill='#7a1f22' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M-22 32 L-16 {48:.0f} L-10 33 M22 32 L16 48 L10 33' fill='#fff' stroke='{INK}' stroke-width='3'/>"
                 f"<path d='M-20 {30 + abre * 0.95:.0f} L-14 {14 + abre:.0f} L-8 {30 + abre * 0.98:.0f} M20 {30 + abre * 0.95:.0f} L14 {14 + abre:.0f} L8 {30 + abre * 0.98:.0f}' fill='#fff' stroke='{INK}' stroke-width='3'/>"
                 f"<ellipse cx='0' cy='{30 + abre * 0.75:.0f}' rx='14' ry='{6 + abre * 0.1:.0f}' fill='#e85a6a'/>")
    g.append(f"<ellipse cx='-16' cy='18' rx='22' ry='17' fill='#f6dcaa' stroke='{INK}' stroke-width='5'/>"
             f"<ellipse cx='16' cy='18' rx='22' ry='17' fill='#f6dcaa' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M-14 2 L14 2 L0 16 Z' fill='#5a2a1e' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    for k in (-1, 1):
        for j in range(3):
            g.append(f"<circle cx='{k * (10 + j * 9)}' cy='{20 + (j % 2) * 6}' r='2.5' fill='{INK}'/>")
    g.append("</g></g>")
    return "".join(g)


# ---------- jirafa ----------
J_CUERPO = "M-150 -330 Q-150 -400 -60 -405 L80 -415 Q150 -420 160 -350 Q165 -280 110 -270 L-110 -270 Q-150 -275 -150 -330 Z"
J_CUELLO = "M70 -400 L180 -680 L238 -662 L150 -300 Z"
J_CABEZA = "M172 -700 Q205 -740 240 -710 L300 -660 Q314 -640 296 -628 Q270 -620 250 -640 L188 -660 Z"


def jirafa(x, y, s, t, come=0.0, rayos=0.0):
    """Jirafa de perfil mirando a la derecha, con manchas, osiconos y lengua oscura."""
    parp = 0.15 if (t % 4.0) < 0.13 else 1
    col, mancha = "#f4c35a", "#b8682c"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    for i, lx in enumerate((-115, -80, 85, 120)):
        d = f"M{lx} -300 L{lx + (4 if i % 2 else -4)} -14"
        g.append(f"<path d='{d}' stroke='{INK}' stroke-width='32' stroke-linecap='round'/><path d='{d}' stroke='{col if i % 2 else '#e4ad45'}' stroke-width='19' stroke-linecap='round'/>")
        g.append(f"<rect x='{lx - 14}' y='-24' width='28' height='22' rx='5' fill='#3a2a22' stroke='{INK}' stroke-width='4'/>")
        g.append(f"<circle cx='{lx}' cy='-160' r='13' fill='{col}' stroke='{INK}' stroke-width='4'/>")
    cola = 8 * math.sin(t * 2.5)
    g.append(f"<path d='M-145 -360 Q-175 -300 {-170 + cola:.0f} -230' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
             f"<ellipse cx='{-170 + cola:.0f}' cy='-218' rx='9' ry='16' fill='#3a2a22'/>")
    cab = f"<g transform='rotate({-4 * come * math.sin(t * 4):.1f} 150 -300)'>"
    for p in (J_CUERPO,):
        g.append(f"<path d='{p}' fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}' stroke-linejoin='round'/>")
    g.append(cab + f"<path d='{J_CUELLO}' fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}' stroke-linejoin='round'/>"
             f"<path d='{J_CABEZA}' fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}' stroke-linejoin='round'/></g>")
    g.append(f"<path d='{J_CUERPO}' fill='{col}'/>")
    g.append(cab + f"<path d='{J_CUELLO}' fill='{col}'/><path d='{J_CABEZA}' fill='{col}'/></g>")
    # manchas
    g.append(f"<defs><clipPath id='jcu'><path d='{J_CUERPO}'/></clipPath><clipPath id='jce'><path d='{J_CUELLO}'/></clipPath></defs>")
    man = ""
    for i, (mx, my) in enumerate([(-120, -370), (-70, -330), (-20, -380), (30, -320), (80, -380), (130, -330), (-120, -300), (-30, -290), (70, -290), (130, -280)]):
        r = 26 + (i % 3) * 5
        man += f"<path d='M{mx - r} {my} L{mx - r * 0.4:.0f} {my - r} L{mx + r * 0.6:.0f} {my - r * 0.9:.0f} L{mx + r} {my + 4} L{mx + r * 0.3:.0f} {my + r} L{mx - r * 0.7:.0f} {my + r * 0.8:.0f} Z' fill='{mancha}'/>"
    g.append(f"<g clip-path='url(#jcu)'>{man}</g>")
    mc = ""
    for k in range(8):
        f = k / 7.6
        cx_, cy_ = lerp(130, 206, f), lerp(-330, -660, f)
        for dx in (-26, 18):
            mc += f"<path d='M{cx_ + dx - 16:.0f} {cy_:.0f} L{cx_ + dx:.0f} {cy_ - 17:.0f} L{cx_ + dx + 16:.0f} {cy_ - 2:.0f} L{cx_ + dx + 2:.0f} {cy_ + 15:.0f} Z' fill='{mancha}'/>"
    g.append(cab + f"<g clip-path='url(#jce)'>{mc}</g></g>")
    # crin, osiconos, oreja, ojo, lengua
    g.append(f"<path d='M78 -405 L186 -684' stroke='{INK}' stroke-width='18' stroke-linecap='round'/><path d='M78 -405 L186 -684' stroke='#8a4b2a' stroke-width='9' stroke-linecap='round'/>")
    g.append(f"<path d='M196 -722 L190 -768 M218 -724 L216 -770' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M196 -722 L190 -766 M218 -724 L216 -768' stroke='{col}' stroke-width='8' stroke-linecap='round'/>"
             f"<circle cx='190' cy='-772' r='11' fill='#5a3a22' stroke='{INK}' stroke-width='4'/><circle cx='216' cy='-774' r='11' fill='#5a3a22' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<path d='M178 -706 L140 -726 L170 -690 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<g transform='translate(222,-690) scale(1,{parp})'><circle r='11' fill='{INK}'/><circle cx='-3' cy='-4' r='4' fill='#fff'/></g>")
    g.append(f"<circle cx='296' cy='-648' r='4' fill='{INK}'/>")
    if come > 0:
        lg = 30 + 26 * abs(math.sin(t * 3)) * come
        g.append(f"<path d='M290 -632 Q{300 + lg * 0.6:.0f} {-640 - lg * 0.3:.0f} {296 + lg:.0f} {-662 - lg * 0.4:.0f}' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<path d='M290 -632 Q{300 + lg * 0.6:.0f} {-640 - lg * 0.3:.0f} {296 + lg:.0f} {-662 - lg * 0.4:.0f}' fill='none' stroke='#4a3a6a' stroke-width='8' stroke-linecap='round'/>")
    # corazón y sangre que sube (rayos X)
    if rayos > 0:
        late = 1 + 0.12 * max(0, math.sin(t * 7))
        g.append(f"<g opacity='{rayos:.2f}'>")
        g.append(f"<circle cx='110' cy='-345' r='{70 * late:.0f}' fill='#ff5a6a' opacity='0.3'/>")
        g.append(corazon(110, -345, 1.6 * late, 1.0))
        d = "M110 -370 L150 -420 L205 -650 L235 -690"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round' stroke-linejoin='round'/>"
                 f"<path d='{d}' fill='none' stroke='#e8382f' stroke-width='11' stroke-linecap='round' stroke-linejoin='round' stroke-dasharray='22 14' stroke-dashoffset='{t * 90:.0f}'/>")
        g.append("</g>")
    g.append("</g>")
    return "".join(g)


def corazon(x, y, s, op):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 22 C-38 -6 -28 -38 0 -20 C28 -38 38 -6 0 22 Z' "
            f"fill='#e8382f' stroke='{INK}' stroke-width='5' stroke-linejoin='round' opacity='{op:.2f}'/>")


def rueda_suelta(x, y, s, ang=0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})'><circle r='50' fill='#2b2b2b' stroke='{INK}' stroke-width='7'/>"
            f"<circle r='22' fill='#c9ced6' stroke='{INK}' stroke-width='5'/><path d='M-20 0 L20 0 M0 -20 L0 20' stroke='{INK}' stroke-width='5'/></g>")


def balanza(cx, cy, t, op, inclina, izq, der):
    """Balanza de dos platos; inclina>0 baja el plato izquierdo."""
    if op <= 0:
        return ""
    a = math.radians(16 * inclina)
    lx, ly = cx - 230 * math.cos(a), cy + 230 * math.sin(a)
    rx, ry = cx + 230 * math.cos(a), cy - 230 * math.sin(a)
    g = [f"<g opacity='{op:.2f}'>"]
    g.append(f"<path d='M{cx} {cy} L{cx} {cy + 300}' stroke='{INK}' stroke-width='26' stroke-linecap='round'/><path d='M{cx} {cy} L{cx} {cy + 300}' stroke='#c9a227' stroke-width='14' stroke-linecap='round'/>")
    g.append(f"<rect x='{cx - 90}' y='{cy + 290}' width='180' height='34' rx='12' fill='#c9a227' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M{lx:.0f} {ly:.0f} L{rx:.0f} {ry:.0f}' stroke='{INK}' stroke-width='22' stroke-linecap='round'/><path d='M{lx:.0f} {ly:.0f} L{rx:.0f} {ry:.0f}' stroke='#e6c24a' stroke-width='11' stroke-linecap='round'/>")
    g.append(f"<circle cx='{cx}' cy='{cy}' r='18' fill='#e6c24a' stroke='{INK}' stroke-width='6'/>")
    for px, py, cosa in ((lx, ly, izq), (rx, ry, der)):
        g.append(f"<path d='M{px:.0f} {py:.0f} L{px - 80:.0f} {py + 120:.0f} M{px:.0f} {py:.0f} L{px + 80:.0f} {py + 120:.0f}' stroke='{INK}' stroke-width='5'/>")
        g.append(cosa(px, py + 120))
        g.append(f"<path d='M{px - 105:.0f} {py + 120:.0f} Q{px:.0f} {py + 165:.0f} {px + 105:.0f} {py + 120:.0f} Z' fill='#e6c24a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def manometro(cx, cy, k, op, t):
    if op <= 0:
        return ""
    ang = -120 + 215 * k + (4 * math.sin(t * 20) if k > 0.9 else 0)
    g = [f"<g transform='translate({cx},{cy}) scale({0.7 + 0.3 * op:.2f})' opacity='{op:.2f}'>"]
    g.append(f"<rect x='-22' y='120' width='44' height='70' fill='#9aa3ad' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle r='140' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-99 99 A140 140 0 0 1 -99 -99' fill='none' stroke='#4fd36b' stroke-width='22' transform='scale(0.82)'/>"
             f"<path d='M-99 -99 A140 140 0 0 1 99 -99' fill='none' stroke='#ffd23f' stroke-width='22' transform='scale(0.82)'/>"
             f"<path d='M99 -99 A140 140 0 0 1 99 99' fill='none' stroke='#e8382f' stroke-width='22' transform='scale(0.82)'/>")
    g.append("".join(f"<line x1='0' y1='-96' x2='0' y2='-80' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(-120, 125, 30)))
    g.append(f"<path d='M0 12 L-9 0 L0 -100 L9 0 Z' fill='{INK}' transform='rotate({ang:.0f})'/>")
    g.append(f"<circle r='16' fill='#e8382f' stroke='{INK}' stroke-width='6'/>")
    g.append(corazon(0, 62, 1.0, 1.0))
    g.append("</g>")
    return "".join(g)


# ---------- hipopótamo ----------
def hipo(x, y, s, t, ojos=1.0, boca=0.0, anda=0.0, dirx=1):
    """Hipopótamo de perfil mirando a la derecha: cuerpo de barril, cabezota, orejitas y ojos en lo alto."""
    parp = 0.15 if (t % 3.7) < 0.13 else 1
    col, panza = "#8f7f96", "#d9a3ad"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    for i, lx in enumerate((-120, -80, 70, 110)):
        sw = anda * 22 * math.sin(t * 8 + (i % 2) * math.pi + (i // 2) * 1.5)
        g.append(f"<rect x='{lx - 26 + sw:.0f}' y='-90' width='52' height='{88 - abs(sw) * 0.4:.0f}' rx='16' fill='{mix(col, '#000000', 0.12 if i % 2 == 0 else 0)}' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<path d='M{lx - 16 + sw:.0f} -8 l8 -10 M{lx + sw:.0f} -6 l0 -12 M{lx + 16 + sw:.0f} -8 l-8 -10' stroke='{INK}' stroke-width='3'/>")
    g.append(f"<path d='M-185 -150 Q-200 -110 -215 -120' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='-20' cy='-150' rx='190' ry='105' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-160 -90 Q-20 -40 140 -95' fill='none' stroke='{panza}' stroke-width='26' stroke-linecap='round'/>")
    # cabeza
    a = 18 * boca
    g.append(f"<g transform='rotate({-a:.1f} 150 -170)'>")
    g.append(f"<path d='M120 -240 Q150 -272 210 -262 Q250 -254 262 -226 Q300 -222 312 -190 Q318 -160 296 -148 L170 -148 Q130 -150 120 -190 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for ex in (178, 222):
        g.append(f"<ellipse cx='{ex}' cy='-262' rx='18' ry='16' fill='{col}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M150 -258 L140 -290 L170 -268 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/><circle cx='152' cy='-274' r='5' fill='{panza}'/>")
    for ex in (178, 222):
        if ojos > 0.5:
            g.append(f"<g transform='translate({ex + 4},-266) scale(1,{parp})'><circle r='8' fill='{INK}'/><circle cx='-2' cy='-3' r='3' fill='#fff'/></g>")
        else:
            g.append(f"<path d='M{ex - 9} -266 Q{ex} -259 {ex + 9} -266' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='286' cy='-222' rx='7' ry='5' fill='{INK}'/><ellipse cx='304' cy='-212' rx='6' ry='4' fill='{INK}'/>")
    g.append(f"<path d='M250 -170 Q280 -165 300 -176' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<circle cx='238' cy='-196' r='12' fill='{panza}' opacity='0.8'/>")
    g.append("</g>")
    if boca > 0.05:
        g.append(f"<path d='M170 -150 L300 -150 Q300 -112 250 -110 L180 -118 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M260 -150 L264 {-150 - 30 * boca:.0f} L272 -150' fill='#fff' stroke='{INK}' stroke-width='3'/>")
    g.append("</g>")
    return "".join(g)


def cronometro(cx, cy, t, k):
    if k <= 0:
        return ""
    ang = (t * 720) % 360
    s = 0.6 + 0.4 * ease(min(1, k * 2))
    return (f"<g transform='translate({cx},{cy}) scale({s:.2f})' opacity='{min(1, k * 3):.2f}'>"
            f"<rect x='-18' y='-138' width='36' height='30' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
            f"<circle r='112' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle r='92' fill='none' stroke='#5ac8ff' stroke-width='10'/>"
            + "".join(f"<line x1='0' y1='-80' x2='0' y2='-66' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(0, 360, 30))
            + f"<line x1='0' y1='0' x2='0' y2='-72' stroke='#e8382f' stroke-width='9' stroke-linecap='round' transform='rotate({ang:.0f})'/>"
            f"<circle r='12' fill='{INK}'/></g>")


def burbujas(t, x, y, n=8, sube=320, tam=1.0, fase=0.0):
    s = []
    for i in range(n):
        k = ((t * 0.9 + i / n + fase) % 1)
        bx = x + 18 * math.sin(t * 3 + i * 1.7)
        by = y - k * sube
        r = (5 + (i % 4) * 3) * tam * (0.6 + k)
        s.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{r:.1f}' fill='#d8f3ff' fill-opacity='0.35' stroke='#ffffff' stroke-width='3' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def pez(x, y, s, t, color, dirx=1):
    c = 10 * math.sin(t * 9)
    al = mix(color, "#000000", 0.25)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"
            f"<path d='M-40 0 L-70 {-22 + c:.0f} L-66 0 L-70 {22 + c:.0f} Z' fill='{al}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<ellipse rx='46' ry='22' fill='{color}' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='24' cy='-5' r='7' fill='#fff' stroke='{INK}' stroke-width='3'/><circle cx='26' cy='-5' r='3' fill='{INK}'/></g>")


# ---------- elefante ----------
E_CUERPO = "M-200 -250 Q-205 -365 -80 -388 Q60 -402 150 -362 Q215 -322 210 -222 Q205 -150 140 -140 L-150 -140 Q-205 -155 -200 -250 Z"
E_CABEZA = "M120 -380 Q160 -452 240 -442 Q322 -426 326 -340 Q330 -282 300 -252 L250 -232 Q190 -230 150 -270 Z"


def elefante(x, y, s, t, uid, inclina=0.0, pata=0.0, orejas=1.0, trompa=0.0, sil=None, anda=0.0, brillo=0.0):
    """Elefante africano de perfil mirando a la derecha. pata: levanta la pata delantera; trompa: la alza para barritar."""
    col = sil or "#9aa0a8"
    osc = sil or "#81878f"
    ln = sil or INK
    parp = 0.15 if (t % 4.4 + uid) % 4.4 < 0.13 else 1
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    if not sil:
        g.append(f"<ellipse cx='0' cy='-4' rx='230' ry='16' fill='#000' opacity='0.15'/>")
    g.append(f"<g transform='rotate({6 * inclina:.1f} -120 0)'>")
    # patas del fondo
    for i, lx in enumerate((-150, 70)):
        sw = anda * 16 * math.sin(t * 5 + i * math.pi)
        g.append(f"<rect x='{lx - 30 + sw:.0f}' y='-200' width='60' height='{198:.0f}' rx='20' fill='{osc}' stroke='{ln}' stroke-width='7'/>")
    # cola
    cw = 8 * math.sin(t * 2.6 + uid)
    g.append(f"<path d='M-198 -270 Q-226 -220 {-222 + cw:.0f} -170' fill='none' stroke='{ln}' stroke-width='9' stroke-linecap='round'/>"
             f"<ellipse cx='{-222 + cw:.0f}' cy='-160' rx='8' ry='14' fill='{sil or '#3a3a3a'}'/>")
    # cuerpo y cabeza
    g.append(f"<path d='{E_CUERPO}' fill='{col}' stroke='{ln}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # patas de delante (la del lado cercano puede levantarse)
    for i, lx in enumerate((-100, 120)):
        sw = anda * 16 * math.sin(t * 5 + i * math.pi + 0.8)
        if i == 1 and pata > 0:
            g.append(f"<g transform='rotate({-38 * pata:.1f} {lx} -190)'>"
                     f"<rect x='{lx - 32}' y='-200' width='64' height='{198 - 40 * pata:.0f}' rx='22' fill='{col}' stroke='{ln}' stroke-width='{LW}'/>"
                     + ("" if sil else f"<rect x='{lx - 32}' y='{-200 + 198 - 40 * pata - 24:.0f}' width='64' height='24' rx='10' fill='{mix('#9aa0a8', '#ffe066', brillo)}' stroke='{ln}' stroke-width='6'/>")
                     + "</g>")
        else:
            g.append(f"<rect x='{lx - 32 + sw:.0f}' y='-200' width='64' height='198' rx='22' fill='{col}' stroke='{ln}' stroke-width='{LW}'/>")
            if not sil:
                g.append(f"<rect x='{lx - 32 + sw:.0f}' y='-26' width='64' height='24' rx='10' fill='{mix('#9aa0a8', '#ffe066', brillo)}' stroke='{ln}' stroke-width='6'/>")
                g.append(f"<path d='M{lx - 18 + sw:.0f} -10 q6 -8 12 0 M{lx + 6 + sw:.0f} -10 q6 -8 12 0' fill='none' stroke='{ln}' stroke-width='4'/>")
    g.append(f"<path d='{E_CABEZA}' fill='{col}' stroke='{ln}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # trompa
    tx2, ty2 = lerp(330, 430, trompa), lerp(-70, -520, trompa)
    tx1, ty1 = lerp(350, 430, trompa), lerp(-180, -330, trompa)
    sw = 14 * math.sin(t * 1.8 + uid) * (1 - trompa)
    d = f"M292 -280 Q{tx1 + sw:.0f} {ty1:.0f} {tx2 + sw * 1.4:.0f} {ty2:.0f}"
    g.append(f"<path d='{d}' fill='none' stroke='{ln}' stroke-width='66' stroke-linecap='round'/>"
             f"<path d='{d}' fill='none' stroke='{col}' stroke-width='48' stroke-linecap='round'/>")
    if not sil:
        for k in range(5):
            f = 0.25 + k * 0.14
            px = (1 - f) ** 2 * 292 + 2 * (1 - f) * f * (tx1 + sw) + f * f * (tx2 + sw * 1.4)
            py = (1 - f) ** 2 * -280 + 2 * (1 - f) * f * ty1 + f * f * ty2
            g.append(f"<path d='M{px - 16:.0f} {py:.0f} q16 -6 32 0' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
        g.append(f"<path d='M286 -262 Q330 -220 356 -238 Q340 -256 300 -270 Z' fill='#fffbea' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # oreja (se agita; quieta cuando escucha)
    sx = 1 - 0.22 * orejas * (0.5 + 0.5 * math.sin(t * 3.2 + uid))
    g.append(f"<g transform='translate(176,-330) scale({sx:.3f},1) translate(-176,330)'>"
             f"<path d='M176 -420 Q70 -452 44 -356 Q30 -262 84 -200 Q126 -168 156 -214 Q176 -262 180 -330 Z' fill='{sil or '#a9a0a6'}' stroke='{ln}' stroke-width='{LW}' stroke-linejoin='round'/>"
             + ("" if sil else f"<path d='M160 -396 Q92 -412 76 -350 Q66 -280 104 -232' fill='none' stroke='#c99aa3' stroke-width='14' stroke-linecap='round'/>") + "</g>")
    if not sil:
        g.append(f"<g transform='translate(258,-346) scale(1,{parp})'><circle r='10' fill='{INK}'/><circle cx='-3' cy='-4' r='3.5' fill='#fff'/></g>"
                 f"<path d='M240 -366 Q258 -374 274 -364' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
        g.append(f"<path d='M-140 -330 Q-120 -300 -140 -270 M-60 -360 Q-40 -330 -60 -300' fill='none' stroke='{osc}' stroke-width='7' stroke-linecap='round'/>")
    g.append("</g></g>")
    return "".join(g)


def charca(cx, cy, rx, ry, t):
    s = [f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' fill='#4fa3c8' stroke='{INK}' stroke-width='{LW}'/>",
         f"<ellipse cx='{cx}' cy='{cy + ry * 0.2:.0f}' rx='{rx * 0.8:.0f}' ry='{ry * 0.6:.0f}' fill='#3a86ad'/>"]
    for i in range(3):
        k = (t * 0.4 + i / 3) % 1
        s.append(f"<ellipse cx='{cx + (i - 1) * rx * 0.4:.0f}' cy='{cy:.0f}' rx='{20 + 60 * k:.0f}' ry='{6 + 18 * k:.0f}' fill='none' stroke='#cdefff' stroke-width='4' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def zoom(cx, cy, z, contenido):
    return f"<g transform='translate({cx:.1f},{cy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})'>{contenido}</g>"


# ================= capítulo 0: gancho =================
def esc_intro(t, dur, m):
    s = [cielo("ci0", "#ff9a5a", "#ffe3a3", 0, 760)]
    s.append(sol(1340, 560, 230, "#ffd166", "#fff0b0"))
    s.append(nube((t * 20) % 2400 - 300, 150, 1.2, "#ffe9d6"))
    s.append(nube((t * 14 + 1200) % 2400 - 300, 250, 0.8, "#ffe9d6"))
    s.append(pajaros(t, 230, 3, 80, "#5a2a1e"))
    s.append(colinas(720, "#d98a52"))
    s.append(acacia(260, 760, 1.25, sil="#5a2a1e"))
    s.append(acacia(1800, 750, 0.8, sil="#5a2a1e"))
    # la elefanta, a contraluz, levanta una pata y "escucha" el suelo
    s.append(suelo(770, "#e7b552", "#d39b3e"))
    k = 0.5 + 0.5 * math.sin(t * 1.3 - 1.2)
    pata = clamp(k * 1.4 - 0.2)
    s.append(ondas(1320, 790, t, 1.0, 4, 700, "#fff3c4", 10, 1.4, 0.16))
    s.append(elefante(1260, 780, 0.95, t, 0, inclina=pata, pata=pata, orejas=1 - pata, sil="#4a2418"))
    s.append(hierbas(t, 780, 1000, "#b9852a", n=120))
    # Rodi: en pantalla desde el fotograma 0, entra, se para y al final arranca
    sale = seg(t, m[3] + 1.6, dur)
    rx = lerp(60, 520, seg(t, 0, 3.0)) + lerp(0, 1700, sale ** 1.5)
    ry = 905 + 4 * math.sin(t * 9)
    mov = 1.0 - seg(t, 2.4, 3.0) + sale
    s.append(polvo(rx - 170, ry, t, clamp(mov), 7))
    s.append(rodi(rx, ry, 0.9, t, ang=-3 * sale + 2 * math.sin(t * 3) * clamp(mov), vel=1.6 * clamp(mov),
                  guino=(m[3] + 0.6 < t < m[3] + 1.0), susto=0.5 * seg(t, 0.4, 1.0) * (1 - seg(t, m[1], m[1] + 0.6))))
    return "".join(s)


# ================= capítulo 1: cebras =================
def esc_cebras(t, dur, m):
    s = [cielo("ci1", "#6fc3f0", "#d9f2ff", 0, 700), sol(1700, 170, 70)]
    s.append(nube((t * 22) % 2400 - 300, 140, 1.0))
    s.append(nube((t * 15 + 1000) % 2400 - 300, 240, 0.7))
    s.append(colinas(640, "#a9c26a"))
    s.append(acacia(1720, 660, 0.9))
    s.append(acacia(180, 650, 0.7))
    s.append(suelo(680, "#e9c25b", "#dcae48"))
    s.append(hierbas(t, 690, 760, "#c99a2e", n=80))
    exp = seg(t, m[3] - 0.3, m[3] + 0.9)       # paso al experimento de las mantas
    if exp < 1:
        o = 1 - exp
        g = [f"<g opacity='{o:.2f}'>"]
        g.append(equido(640, 760, 0.6, t, 1, baja=0.9 * (0.5 + 0.5 * math.sin(t * 0.7))))
        g.append(equido(1620, 770, 0.65, t + 1, 2, dirx=-1, baja=0.8 * (0.5 + 0.5 * math.sin(t * 0.6 + 2))))
        zx, zy, zs = 1180, 900, 1.25
        g.append(equido(zx, zy, zs, t, 3, dirx=-1))
        # tábanos: rondan (frase 1) y luego intentan posarse y rebotan (frase 2)
        ron = seg(t, m[1] - 0.2, m[1] + 0.8)
        rebota = t > m[2]
        for i, (a, b, ph, w) in enumerate(MOSCAS[:8]):
            tx, ty = zx + (-60 + 22 * i) * zs * -1, zy - (170 + 10 * (i % 3)) * zs
            if not rebota:
                ang = t * (1.4 + 0.2 * i) + w
                fx = tx + 260 * math.cos(ang) + 40 * a
                fy = ty - 120 + 110 * math.sin(ang * 1.3) + 30 * b
                g.append(mosca(lerp(2050, fx, ron), lerp(250 + i * 40, fy, ron), 1.1, t))
            else:
                f = ((t - m[2]) / 2.2 + ph) % 1
                sx_, sy_ = tx + 330 * a, ty - 220 - 120 * abs(b)
                if f < 0.55:
                    k = ease(f / 0.55)
                    fx, fy = lerp(sx_, tx, k) + 14 * math.sin(t * 9 + i), lerp(sy_, ty, k)
                else:
                    k = (f - 0.55) / 0.45
                    fx = tx + (1 if a > 0 else -1) * 300 * k + 14 * math.sin(t * 9 + i)
                    fy = ty - 260 * k + 160 * k * k
                g.append(mosca(fx, fy, 1.1, t))
                g.append(boink(tx, ty, (f - 0.55) / 0.15))
        g.append("</g>")
        s.append("".join(g))
    if exp > 0:
        g = [f"<g opacity='{exp:.2f}'>"]
        xs = [(620, "negra"), (1060, "blanca"), (1500, "rayas")]
        for j, (hx, manta) in enumerate(xs):
            g.append(equido(hx, 900, 0.95, t + j, 10 + j, tipo="caballo", manta=manta, dirx=-1))
        for j, (hx, manta) in enumerate(xs):
            for i in range(6):
                a, b, ph, w = MOSCAS[i]
                tx, ty = hx + (-70 + 28 * i) * 0.95, 900 - (175 + 18 * (i % 3)) * 0.95
                if manta != "rayas":
                    ini = m[3] + 1.0 + i * 0.45 + j * 0.2
                    k = seg(t, ini, ini + 1.4)
                    sx_, sy_ = tx + 300 * a, 380 + 60 * b
                    fx = lerp(sx_, tx, k) + 16 * math.sin(t * 8 + i) * (1 - k)
                    fy = lerp(sy_, ty, k) + 8 * math.sin(t * 2 + i) * k * 0.3
                    if t > ini - 0.5:
                        g.append(mosca(fx, fy, 0.9, t, quieta=k >= 1))
                else:
                    f = ((t - m[3] - 1.0) / 2.0 + ph) % 1
                    if t < m[3] + 1.0:
                        continue
                    sx_, sy_ = tx + 300 * a, 380 + 60 * b
                    if f < 0.55:
                        k = ease(f / 0.55)
                        fx, fy = lerp(sx_, tx, k) + 14 * math.sin(t * 9 + i), lerp(sy_, ty, k)
                    else:
                        k = (f - 0.55) / 0.45
                        fx = tx + (1 if a > 0 else -1) * 280 * k
                        fy = ty - 240 * k + 140 * k * k
                    g.append(mosca(fx, fy, 0.9, t))
                    g.append(boink(tx, ty, (f - 0.55) / 0.15))
        g.append(destellos(1500, 640, seg(t, m[5] + 0.2, m[5] + 1.8), 12, 300))
        g.append("</g>")
        s.append("".join(g))
    rx = lerp(330, 230, exp)
    s.append(rodi(rx, 960, lerp(0.75, 0.6, exp), t, ang=1.5 * math.sin(t * 2),
                  susto=0.6 * seg(t, m[1], m[1] + 0.6) * (1 - seg(t, m[2] + 1.5, m[2] + 2.2))))
    return "".join(s)


# ================= capítulo 2: el león =================
def esc_leon(t, dur, m):
    ruge = seg(t, m[2] + 1.0, m[2] + 1.4) * (1 - seg(t, m[3] + 2.5, m[3] + 3.2)) + 0.6 * seg(t, m[4] + 2.2, m[4] + 2.6)
    z = lerp(1.0, 0.45, seg(t, m[3] - 0.2, m[3] + 2.0)) * 1.0
    z = lerp(z, 1.0, seg(t, m[4] - 0.2, m[4] + 1.6))
    lx, ly = 1250, 880
    hx, hy = lx - 150 * 1.1, ly - 170 * 1.1
    w = [cielo("ci2", "#78c6ee", "#fff0c4", -900, 700), sol(300, 190, 70)]
    w.append(nube((t * 20) % 2400 - 300, 120, 1.0))
    w.append(nube((t * 13 + 1100) % 2400 - 300, 230, 0.75))
    w.append(colinas(650, "#b4b862"))
    w.append(acacia(-900, 680, 1.0))
    w.append(acacia(2900, 680, 1.1))
    w.append(suelo(690, "#e3b94f", "#d3a43f"))
    # manada lejana que levanta la cabeza al oír el rugido
    oye = seg(t, m[3] + 1.2, m[3] + 2.2)
    for i, ex in enumerate((2600, 2760, 2920)):
        w.append(equido(ex, 760, 0.42, t + i, 20 + i, dirx=-1, baja=0.9 * (1 - oye)))
    for i, ex in enumerate((-520, -380)):
        w.append(elefante(ex, 770, 0.38, t, 30 + i, sil="#7d6a8a"))
    w.append(hierbas(t, 700, 760, "#c3922c", x0=-2500, x1=4200, viento=1 + 2 * ruge))
    w.append(acacia(1400, 760, 1.45))
    # pájaros que salen volando del árbol con el rugido
    vu = seg(t, m[2] + 1.1, m[2] + 3.5)
    if 0 < vu < 1:
        for i in range(5):
            bx = 1400 + (i - 2) * 90 + vu * (300 + 120 * i) * (1 if i % 2 else -1)
            by = 300 - vu * (300 + 40 * i)
            ww = 16 * math.sin(t * 14 + i)
            w.append(f"<path d='M{bx - 24:.0f} {by + ww:.0f} Q{bx - 12:.0f} {by - 12:.0f} {bx:.0f} {by:.0f} Q{bx + 12:.0f} {by - 12:.0f} {bx + 24:.0f} {by + ww:.0f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    w.append(ondas(hx - 40, hy + 30, t, clamp(ruge * 1.5), 5, lerp(900, 2900, seg(t, m[3], m[3] + 2)), "#ffffff", 14, 1.1, 0.75))
    w.append(leon(lx, ly, 1.1, t, despierto=seg(t, m[1] + 0.8, m[1] + 1.4) + seg(t, m[2], m[2] + 0.3), ruge=ruge))
    w.append(hierbas(t, 900, 1080, "#c3922c", x0=-2500, x1=4200, n=140, viento=1 + 2 * ruge))
    # Rodi llega y frena en seco
    llega = seg(t, 0, m[0] + 2.4)
    frena = seg(t, m[0] + 2.2, m[0] + 2.5) * (1 - seg(t, m[0] + 2.7, m[0] + 3.3))
    rxp = lerp(-300, 470, 1 - (1 - llega) ** 2)
    sus = clamp(ruge * 1.4)
    w.append(polvo(rxp + 150, 960, t, frena * 1.5, 6, 1))
    w.append(rodi(rxp - 25 * sus + 6 * sus * math.sin(t * 40), 960, 0.8, t, ang=8 * frena - 4 * sus, vel=1.4 * (1 - llega),
                  susto=max(sus, 0.7 * frena)))
    s = [zoom(hx, hy, z, "".join(w))]
    return "".join(s)


# ================= capítulo 3: la jirafa =================
def esc_jirafa(t, dur, m):
    s = [cielo("ci3", "#6cc0ee", "#e6f6ff", 0, 700), sol(240, 170, 60)]
    s.append(nube((t * 18) % 2400 - 300, 150, 1.0))
    s.append(colinas(650, "#a9c26a"))
    s.append(suelo(690, "#e9c25b", "#dcae48"))
    s.append(acacia(700, 700, 0.8))
    s.append(hierbas(t, 700, 770, "#c99a2e", n=60))
    s.append(acacia(1720, 860, 1.75))
    rayos = seg(t, m[2], m[2] + 0.8) * (1 - seg(t, m[5] - 0.3, m[5] + 0.5))
    s.append(jirafa(1150, 880, 0.86, t, come=1 - seg(t, m[2] - 0.5, m[2]) + seg(t, m[5], m[5] + 0.5), rayos=rayos))
    # flecha de altura (2 m)
    fa = seg(t, m[2] + 0.4, m[2] + 1.2) * (1 - seg(t, m[3] - 0.3, m[3] + 0.3))
    if fa > 0:
        x0, y0, y1 = 1000, 880 - 345 * 0.86, 880 - 690 * 0.86
        yy = lerp(y0, y1, fa)
        s.append(f"<g opacity='{fa:.2f}'><path d='M{x0} {y0:.0f} L{x0} {yy:.0f}' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
                 f"<path d='M{x0} {y0:.0f} L{x0} {yy:.0f}' stroke='#ffffff' stroke-width='8' stroke-linecap='round'/>"
                 f"<path d='M{x0 - 26} {yy + 30:.0f} L{x0} {yy - 4:.0f} L{x0 + 26} {yy + 30:.0f}' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/></g>")
    # balanza: corazón (11 kg) contra la rueda de repuesto de Rodi
    bal = seg(t, m[3], m[3] + 0.6) * (1 - seg(t, m[4] - 0.2, m[4] + 0.4))
    vuela = seg(t, m[3] + 1.4, m[3] + 2.6)
    inclina = 1.0 - ease(seg(t, m[3] + 2.4, m[3] + 3.4)) + 0.15 * math.sin((t - m[3] - 2.4) * 9) * math.exp(-max(0, t - m[3] - 2.4) * 2) * (t > m[3] + 2.4)
    late = 1 + 0.1 * max(0, math.sin(t * 7))
    cor = lambda px, py: corazon(px, py - 48, 2.6 * late, 1.0)
    rue = (lambda px, py: rueda_suelta(px, py - 48, 0.9)) if vuela >= 1 else (lambda px, py: "")
    s.append(balanza(640, 560, t, bal, inclina, cor, rue))
    rx_, ry_ = 290, 950
    if 0 < vuela < 1 and bal > 0:
        a = math.radians(16 * inclina)
        tx, ty = 640 + 230 * math.cos(a), 560 - 230 * math.sin(a) + 120 - 48
        px = lerp(rx_ - 188 * 0.7, tx, vuela); py = lerp(ry_ - 122 * 0.7, ty, vuela) - 260 * math.sin(math.pi * vuela)
        s.append(rueda_suelta(px, py, 0.9, vuela * 540))
    s.append(destellos(640 - 230, 620, seg(t, m[3] + 0.3, m[3] + 1.6), 10, 200))
    s.append(manometro(640, 560, seg(t, m[4] + 0.6, m[4] + 2.4), seg(t, m[4], m[4] + 0.5) * (1 - seg(t, m[5] - 0.2, m[5] + 0.4)), t))
    # Rodi llega mirando hacia arriba; luego presta su rueda y al final se va
    llega = seg(t, 0, 2.6)
    sale = seg(t, m[5] + 0.6, dur)
    s.append(rodi(lerp(-250, rx_, llega) + lerp(0, 1900, sale ** 1.6), ry_, 0.7, t, ang=-4 * (1 - seg(t, 2.6, 3.4)) * llega + 2 * math.sin(t * 2),
                  vel=1.2 * ((1 - llega) + sale), rueda=vuela <= 0 or t > m[4] + 1.0,
                  susto=0.6 * seg(t, m[0] + 0.5, m[0] + 1.2) * (1 - seg(t, m[1] + 1, m[1] + 1.6))))
    s.append(hierbas(t, 960, 1080, "#c99a2e", n=90))
    return "".join(s)


# ================= capítulo 4: hipopótamos =================
def esc_hipo(t, dur, m):
    sup = 430
    s = [cielo("ci4", "#7ccaf0", "#e9f7ff", 0, sup), sol(1680, 140, 60)]
    s.append(nube((t * 18) % 2400 - 300, 110, 0.9))
    s.append(colinas(380, "#9fbf62"))
    s.append(acacia(1500, 410, 0.65))
    s.append(f"<defs><linearGradient id='rio' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#4aa3a0'/>"
             f"<stop offset='1' stop-color='#245a62'/></linearGradient></defs>")
    s.append(f"<rect x='0' y='{sup}' width='{W}' height='{H - sup}' fill='url(#rio)'/>")
    # rayos de luz bajo el agua
    for i in range(5):
        x = 300 + i * 360 + 40 * math.sin(t * 0.5 + i)
        s.append(f"<path d='M{x:.0f} {sup} L{x + 90:.0f} {sup} L{x + 230:.0f} 900 L{x + 140:.0f} 900 Z' fill='#ffffff' opacity='{0.06 + 0.04 * math.sin(t + i):.2f}'/>")
    # fondo del río
    s.append(f"<path d='M0 890 Q300 860 640 885 T1280 880 T1920 890 L1920 1080 L0 1080 Z' fill='#9c7a4a' stroke='{INK}' stroke-width='{LW}'/>")
    for px, py, r in PIEDRAS:
        s.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{r:.0f}' ry='{r * 0.6:.0f}' fill='#7d6040' stroke='{INK}' stroke-width='3'/>")
    for i, ax in enumerate((560, 640, 1700, 1790, 1860)):
        sw = 16 * math.sin(t * 1.5 + i)
        s.append(f"<path d='M{ax} 900 Q{ax + sw:.0f} 820 {ax + sw * 1.5:.0f} 740' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<path d='M{ax} 900 Q{ax + sw:.0f} 820 {ax + sw * 1.5:.0f} 740' fill='none' stroke='#4f8f3a' stroke-width='8' stroke-linecap='round'/>")
    for i in range(3):
        fx = (t * 90 * (1 + i * 0.3) + i * 700) % 2300 - 200
        s.append(pez(fx, 560 + i * 90 + 15 * math.sin(t + i), 0.7, t + i, ["#f2b84b", "#9ad0e0", "#e88a5a"][i]))
    # hipopótamo: flota con los ojos fuera, se hunde (frase 2), camina/corre por el fondo (frase 3) y duerme (frase 4)
    hs = 1.15
    hunde = seg(t, m[2] - 0.2, m[2] + 1.6)
    camina = seg(t, m[3], m[4] - 0.3)
    duerme = seg(t, m[4] - 0.2, m[4] + 0.6)
    y_flota = sup + 275 * hs - 20
    hy = lerp(y_flota, 885, hunde)
    hx = lerp(900, 1080, hunde) + lerp(0, 320, camina)
    bote = 26 * abs(math.sin(t * 4)) * (camina > 0 and camina < 1)
    ciclo = 0.0
    if duerme > 0:
        f = ((t - m[4] - 0.6) / 4.2) % 1 if t > m[4] + 0.6 else 0
        ciclo = math.sin(math.pi * clamp((f - 0.15) / 0.6)) if t > m[4] + 0.6 else 0
        hy = lerp(885, y_flota + 10, ciclo)
    hip = hipo(hx, hy - bote, hs, t, ojos=1 - duerme, anda=1.0 if 0 < camina < 1 else 0.2 * (1 - hunde))
    s.append(hip)
    if 0 < camina < 1:
        for i in range(4):
            k = (t * 1.5 + i / 4) % 1
            s.append(f"<circle cx='{hx - 150 - k * 160:.0f}' cy='{880 - k * 40:.0f}' r='{14 + 30 * k:.0f}' fill='#c9a46a' opacity='{0.7 * (1 - k):.2f}'/>")
    if hunde > 0 and hunde < 1:
        s.append(burbujas(t, hx + 200, hy - 300, 8, 300, 1.2))
    if duerme > 0:
        for i in range(3):
            k = (t * 0.5 + i / 3) % 1
            s.append(burbujas(t, hx + 280, hy - 290, 4, 200, 0.9, i * 0.3))
        if ciclo > 0.9:
            s.append(destellos(hx + 310 * hs, sup - 10, clamp((ciclo - 0.9) * 10), 8, 90, "#ffffff"))
    # agua turbia al principio (solo se ven ojos y orejas)
    turb = 0.78 * (1 - seg(t, m[1] - 0.2, m[1] + 0.8))
    s.append(f"<rect x='0' y='{sup}' width='{W}' height='{H - sup}' fill='#3d7a6e' opacity='{turb:.2f}'/>")
    if turb > 0.05:
        # lo que asoma por encima del agua se repite encima del velo turbio
        s.append(f"<defs><clipPath id='encima'><rect x='0' y='0' width='{W}' height='{sup + 6}'/></clipPath></defs>")
        s.append(f"<g clip-path='url(#encima)'>{hip}</g>")
    # superficie
    ola = "".join(f"Q{60 + i * 120:.0f} {sup - 10 + 8 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} {sup} " for i in range(17))
    s.append(f"<path d='M0 {sup} {ola}' fill='none' stroke='#dff6ff' stroke-width='10' stroke-linecap='round' opacity='0.9'/>")
    s.append(f"<path d='M0 {sup} {ola}' fill='none' stroke='{INK}' stroke-width='4' opacity='0.5'/>")
    # orilla con Rodi
    s.append(f"<path d='M-20 {sup - 20} L500 {sup - 20} Q590 {sup - 10} 640 {sup + 60} L640 {sup + 90} L-20 {sup + 90} Z' fill='#c9a05a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(hierbas(t, sup - 30, sup - 18, "#8a7a2a", x0=-20, x1=540, n=200))
    s.append(rodi(380, sup - 20, 0.55, t, ang=2 * math.sin(t * 2), mira=1.0,
                  susto=0.7 * seg(t, m[1], m[1] + 0.5) * (1 - seg(t, m[2], m[2] + 0.8)) + 0.6 * seg(t, m[3] + 0.5, m[3] + 1) * (1 - seg(t, m[4], m[4] + 0.8))))
    s.append(cronometro(330, 690, t, seg(t, m[3] + 1.5, m[3] + 2.1) * (1 - seg(t, m[4] - 0.3, m[4] + 0.2))))
    return "".join(s)


# ================= capítulo 5: elefantes =================
def esc_elefantes(t, dur, m):
    z = lerp(1.0, 0.42, seg(t, m[3] - 0.2, m[3] + 2.2))
    z = lerp(z, 1.0, seg(t, m[4] - 0.2, m[4] + 1.5))
    ex, ey = 1060, 880
    cx, cy = 1200, 700
    escucha = seg(t, m[1] + 0.6, m[1] + 2.0)
    brillo = seg(t, m[2], m[2] + 0.8) * (0.6 + 0.4 * math.sin(t * 8)) * (1 - seg(t, m[4], m[4] + 1))
    llama = seg(t, m[2] + 0.5, m[2] + 1.2)          # vibraciones en el suelo
    barrita = seg(t, m[4] + 1.6, m[4] + 2.3) * (1 - seg(t, m[4] + 3.8, m[4] + 4.4))
    w = [cielo("ci5", "#ff9e5e", "#ffe6a8", -1000, 700), sol(420, 300, 90, "#ffd166", "#fff0b0")]
    w.append(nube((t * 16) % 2400 - 300, 140, 1.0, "#ffe3c8"))
    w.append(nube((t * 11 + 1200) % 2400 - 300, 230, 0.7, "#ffe3c8"))
    w.append(pajaros(t, 220, 2, 60, "#6a3a22"))
    w.append(colinas(660, "#d6a05a"))
    w.append(acacia(-800, 690, 1.0, sil="#7a4a2e"))
    w.append(acacia(3350, 690, 1.0, sil="#7a4a2e"))
    w.append(suelo(700, "#e5b34e", "#d49e3e"))
    # manada lejana que llama
    lej = [(2350, 0.5), (2560, 0.42), (2170, 0.38)]
    for i, (lx, sc) in enumerate(lej):
        w.append(elefante(lx, 780, sc, t, 40 + i, anda=0.3, trompa=0.25 * (i == 0) * (0.5 + 0.5 * math.sin(t * 2))))
    # ondas por el suelo (de la manada lejana hacia la elefanta)
    if llama > 0:
        w.append(f"<defs><clipPath id='bajo'><rect x='-4000' y='700' width='10000' height='3000'/></clipPath></defs>")
        w.append(f"<g clip-path='url(#bajo)'>")
        for i in range(6):
            f = ((t * 0.45) + i / 6) % 1
            r = 120 + f * 2300
            w.append(f"<ellipse cx='2350' cy='770' rx='{r:.0f}' ry='{r * 0.12:.0f}' fill='none' stroke='#fffbe8' stroke-width='{22 * (1 - f) + 4:.1f}' opacity='{llama * (1 - f) * 0.9:.2f}'/>")
            w.append(f"<ellipse cx='2350' cy='770' rx='{r:.0f}' ry='{r * 0.12:.0f}' fill='none' stroke='#9a5a1e' stroke-width='5' opacity='{llama * (1 - f) * 0.6:.2f}'/>")
        w.append("</g>")
    w.append(charca(640, 905, 230, 58, t))
    w.append(hierbas(t, 710, 800, "#c08a2a", x0=-2500, x1=4200, n=150))
    # la elefanta y su cría
    w.append(elefante(ex, ey, 0.95, t, 1, inclina=escucha * (1 - barrita), pata=escucha * (1 - seg(t, m[4], m[4] + 0.8)),
                      orejas=1 - escucha + barrita, trompa=barrita * 0.95 + 0.2 * (1 - escucha) * (0.5 + 0.5 * math.sin(t)), brillo=brillo))
    if brillo > 0:
        for px in (ex - 100 * 0.95, ex + 120 * 0.95, ex - 150 * 0.95):
            w.append(ondas(px, ey - 4, t, brillo, 3, 160, "#fff3a8", 8, 1.0, 0.25))
    cria_x = lerp(1640, 1440, seg(t, m[4] + 0.8, m[4] + 2.8))
    w.append(elefante(cria_x, 890, 0.48, t * 1.3, 2, anda=0.6 * (0 < seg(t, m[4] + 0.8, m[4] + 2.8) < 1),
                      trompa=0.35 * (0.5 + 0.5 * math.sin(t * 2.4))))
    if barrita > 0:
        w.append(ondas(ex + 410 * 0.95, ey - 500 * 0.95, t, barrita, 3, 260, "#ffffff", 10, 0.9))
        w.append(destellos(ex + 410 * 0.95, ey - 500 * 0.95, seg(t, m[4] + 1.8, m[4] + 3.4), 10, 160))
    w.append(rodi(250, 985, 0.6, t, ang=1.5 * math.sin(t * 2),
                  susto=0.6 * seg(t, m[1] + 0.5, m[1] + 1.2) * (1 - seg(t, m[3], m[3] + 1))))
    w.append(hierbas(t, 960, 1080, "#c08a2a", x0=-2500, x1=4200, n=70))
    return zoom(cx, cy, z, "".join(w))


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
    s = [cielo("ci6", "#ff7a5c", "#ffd9a0", 0, 760),
         sol(960, lerp(700, 760, seg(t, 0, dur)), 150, "#ffc24d", "#ffe3a0")]
    s.append(pajaros(t, 200, 3, 60, "#5a2a1e"))
    s.append(colinas(740, "#c2704a"))
    s.append(acacia(1500, 790, 1.3, sil="#4a2418"))
    s.append(f"<g opacity='0.95'>{elefante(1780, 800, 0.38, t, 7, sil='#4a2418', anda=0.3)}</g>")
    s.append(f"<g>{equido(220, 800, 0.45, t, 8, sil='#4a2418', baja=0.6 + 0.3 * math.sin(t * 0.7))}</g>")
    s.append(suelo(800, "#d98a4e", "#c4743c"))
    s.append(hierbas(t, 810, 1080, "#a8622a", n=110))
    llega = seg(t, 0, 2.6)
    lx = lerp(-250, 470, llega) + lerp(0, -40, seg(t, m[1] - 0.5, m[1] + 1.0))
    s.append(polvo(lx - 170, 905, t, 1 - llega, 6))
    s.append(rodi(lx, 905, 0.9, t, ang=1.5 * math.sin(t * 2.2), vel=1.4 * (1 - llega), guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=1.0))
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
    {"titulo": "¿Un animal que escucha con los pies?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que hay un animal que escucha… con los pies?",
                "Vamos a descubrirlo de safari, con Rodi, nuestro todoterreno explorador.",
                "Y la última parada te va a dejar con la boca abierta.",
                "¡Suscríbete a Mundo Curioso cinco mil y arrancamos!"]},
    {"titulo": "1. Las rayas antimoscas de la cebra", "escena": esc_cebras, "tarjeta": "CAPÍTULO 1 · RAYAS ANTIMOSCAS",
     "frases": ["Primera parada: una manada de cebras pastando tranquilas.",
                "A su alrededor zumban los tábanos, unas moscas grandes que pican para chupar sangre.",
                "Se acercan… pero casi no consiguen posarse: chocan contra las rayas o pasan de largo.",
                "Para comprobarlo, unos científicos pusieron a unos caballos mantas negras, blancas y de rayas.",
                "¡En las mantas de rayas casi no aterrizó ninguna mosca!",
                "Las rayas confunden a los tábanos: ¡son un escudo antimoscas!"],
     "grandes": {5: "¡ANTIMOSCAS!"}},
    {"titulo": "2. El rugido del león", "escena": esc_leon, "tarjeta": "CAPÍTULO 2 · EL RUGIDO",
     "frases": ["Seguimos por la hierba alta y, de repente… Rodi frena en seco.",
                "Bajo una acacia descansa un león enorme, con su gran melena.",
                "Abre los ojos, abre la boca y… ¡ruge!",
                "En la sabana abierta, el rugido de un león se oye a más de ocho kilómetros.",
                "Es casi tan fuerte como un trueno, y avisa a todos: este territorio tiene dueño."],
     "grandes": {3: "8 km"}},
    {"titulo": "3. El corazón gigante de la jirafa", "escena": esc_jirafa, "tarjeta": "CAPÍTULO 3 · UN CORAZÓN GIGANTE",
     "frases": ["Más adelante, una cabeza asoma por encima de los árboles.",
                "¡Es una jirafa, comiendo las hojas más altas de una acacia!",
                "Para que la sangre llegue a su cabeza, su corazón tiene que empujarla dos metros hacia arriba.",
                "Por eso tiene un corazón gigante: pesa unos once kilos, tanto como la rueda de un coche.",
                "Y su presión de la sangre es casi el doble que la de otros mamíferos.",
                "Pero en el río nos espera un gigante con un secreto todavía más raro…"],
     "grandes": {2: "2 m", 3: "11 kg"}},
    {"titulo": "4. El gigante que no sabe nadar", "escena": esc_hipo, "tarjeta": "CAPÍTULO 4 · EL GIGANTE QUE NO NADA",
     "frases": ["Llegamos al río. En el agua solo asoman unas orejitas y unos ojos.",
                "¡Son hipopótamos! Pasan el día en el agua… y no saben nadar.",
                "Pesan tanto que ni siquiera flotan.",
                "Así que caminan, ¡e incluso corren!, por el fondo del río, aguantando la respiración unos cinco minutos.",
                "Y hasta duermen bajo el agua: sin despertarse, suben a respirar y vuelven a bajar."],
     "grandes": {1: "¡NO NADAN!", 3: "5 MIN"}, "extra": 1.0},
    {"titulo": "5. El elefante que escucha con los pies", "escena": esc_elefantes, "tarjeta": "CAPÍTULO 5 · OÍDOS EN LOS PIES",
     "frases": ["Última parada: una familia de elefantes junto a una charca.",
                "De pronto, la gran elefanta se queda quieta, se inclina hacia delante… y levanta una pata.",
                "¿Qué hace? ¡Está escuchando con los pies!",
                "Los elefantes lanzan llamadas tan graves que hacen vibrar el suelo, y esas vibraciones pueden viajar más de quince kilómetros.",
                "Las notan con las patas y la trompa, y así reciben los avisos de otras manadas."],
     "grandes": {2: "¡CON LOS PIES!", 3: "+15 km"}, "extra": 1.5},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así, con el sol escondiéndose en la sabana, termina nuestro safari de hoy.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
