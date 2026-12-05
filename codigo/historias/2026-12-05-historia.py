"""Episodio: "La física secreta de tu casa" con Plieguito, un avioncito de papel (personaje original).

Datos (verificados el 05-12-2026):
- Si doblas un espagueti seco por los extremos casi nunca se parte en dos: suele romperse en tres trozos o más.
  Richard Feynman pasó buena parte de una noche partiendo pasta buscando la explicación. Basile Audoly y Sébastien
  Neukirch (2005, Ig Nobel 2006) la dieron: al romperse, el «efecto rebote» lanza una onda de flexión por cada mitad
  que la vuelve a partir. En 2018, investigadores del MIT (Heisser, Patil, Stoop, Dunkel, Villermaux; PNAS
  «Controlling fracture cascades through twisting and quenching») descubrieron que si se gira primero casi una vuelta
  (unos 270° en el modelo para un espagueti de 25 cm; casi 360° en los experimentos) y luego se dobla despacio, se
  parte en dos (MIT News 13-08-2018).
- Al caminar arrastrando los pies por una alfombra el cuerpo se carga de electricidad estática; la chispa al tocar el
  pomo de una puerta puede alcanzar unos 20.000-25.000 voltios (Todd Hubing, Clemson, en Live Science «The Shocking
  Truth Behind Static Electricity»); un enchufe doméstico europeo tiene 230 V (casi cien veces menos).
  Mecanismo: dos materiales que se rozan intercambian electrones (Live Science «What causes static electricity?»).
- Que el agua del lavabo gire hacia un lado en el hemisferio norte y hacia el otro en el sur es un mito: en un
  lavabo la aceleración de Coriolis es unas diez millones de veces más débil que la gravedad («about one ten-millionth
  the acceleration of gravity», Thomas Humphrey en Scientific American); lo que decide el giro es la forma del
  lavabo y cómo se movía el agua, y el mismo lavabo puede girar hacia un lado un día y hacia el otro otro día (Live
  Science 2026 «Does water drain in different directions in the Northern and Southern hemispheres?»).
- El sonido del trueno recorre más o menos un kilómetro cada 3 segundos (unos 1.200 km/h); la luz del relámpago llega
  casi al instante, así que contando los segundos entre relámpago y trueno y dividiendo entre 3 se obtienen los km
  (NOAA JetStream «Determining distance to thunderstorm»; NWS «Thunder»).
- Una hoja de papel mide unos 0,1 mm de grosor; cada doblez duplica el grosor: 10 dobleces ≈ 10 cm, 20 ≈ 105 m,
  30 ≈ 107 km (el espacio empieza a unos 100 km) y 42 ≈ 440.000 km, más que la distancia media a la Luna (384.000 km)
  (Scientific American «How many paper folds would get you to the Moon?»). El récord real es de 12 dobleces: Britney
  Gallivan (EE. UU.), con una tira de papel de 1.219 m, 27-01-2002 (Guinness World Records «Most times to fold a
  piece of paper»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix, zoom

ID = "2026-12-05-historia"
TITULO = "La física secreta de tu casa"
VOZ = "em_alex"
VELOCIDAD = 1.0
MUSICA = 71

W, H = 1920, 1080
rng = np.random.default_rng(1205)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4), rng.uniform(0, 6)) for _ in range(90)]
LLUVIA = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.7, 1.3)) for _ in range(70)]
CARGAS = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(0, 1)) for _ in range(16)]

PAUSA_V, COLA_V = 0.45, 1.3


def pos(frases, m, dur, k, sub, extra=0.0):
    """Segundo (dentro del capítulo) en el que se dice `sub` en la frase k (aproximado por letras)."""
    f = frases[k]
    fin = m[k + 1] - PAUSA_V if k + 1 < len(m) else dur - COLA_V - extra
    i = f.find(sub)
    return m[k] + (fin - m[k]) * (max(0, i) / len(f))


# ================= protagonista =================
def plieguito(x, y, s, t, ang=0.0, guino=False, sorpresa=0.0, op=1.0, estela=0.0, alegre=0.0):
    """Plieguito: avioncito de papel de cuaderno (rayas azules y margen rojo) con ojos grandes."""
    parp = 0.12 if ((t % 3.4) < 0.13 or guino) else 1.0
    bam = 3 * math.sin(t * 5)
    sup = "M150 0 L-150 -112 L-90 6 Z"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang + bam * 0.6:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    if estela > 0:
        for i, yy in enumerate((-40, 0, 36)):
            l = 90 + 40 * math.sin(t * 9 + i)
            g.append(f"<path d='M{-170 - i * 10} {yy} l{-l:.0f} 0' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='{0.7 * estela:.2f}'/>")
    g.append(f"<path d='M150 4 L-120 72 L-80 6 Z' fill='#d9d2c0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M150 6 L-90 8 L-60 62 Z' fill='#ece5d3' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<defs><clipPath id='cpPl'><path d='{sup}'/></clipPath></defs>")
    g.append(f"<path d='{sup}' fill='#fffdf6'/>")
    g.append("<g clip-path='url(#cpPl)'>"
             + "".join(f"<line x1='-170' y1='{yy}' x2='170' y2='{yy}' stroke='#9fd0f0' stroke-width='4'/>" for yy in (-92, -72, -52, -32, -12))
             + "<line x1='-100' y1='-130' x2='-100' y2='20' stroke='#ff8a8a' stroke-width='4'/></g>")
    g.append(f"<path d='{sup}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    e = 1 + 0.35 * sorpresa
    for ex, ey, r in ((-6, -30, 16), (34, -21, 14)):
        g.append(f"<g transform='translate({ex},{ey}) scale({e:.2f},{e * parp:.2f})'>"
                 f"<circle r='{r}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='4' cy='1' r='{r * 0.5:.1f}' fill='{INK}'/><circle cx='1' cy='-3' r='{r * 0.18:.1f}' fill='#fff'/></g>")
    g.append("<ellipse cx='62' cy='-8' rx='9' ry='6' fill='#ff9db0' opacity='0.8'/>")
    if sorpresa > 0.4:
        g.append(f"<ellipse cx='42' cy='24' rx='7' ry='9' fill='{INK}'/>")
    else:
        a = 10 + 6 * alegre
        g.append(f"<path d='M28 18 Q40 {18 + a:.0f} 54 17' fill='{'#c0392b' if alegre > 0.3 else 'none'}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def hoja_cara(cx, cy, w, h, t, capas=1, op=1.0, sorpresa=0.0):
    """Hoja de cuaderno vista de frente, con la cara de Plieguito; `capas` dibuja el borde de las hojas dobladas."""
    parp = 0.12 if (t % 3.4) < 0.13 else 1.0
    s = [f"<g opacity='{op:.2f}'>"]
    n = min(6, max(0, int(math.log2(max(1, capas)))))
    for i in range(n, 0, -1):
        s.append(f"<rect x='{cx - w / 2 + i * 5:.0f}' y='{cy - h / 2 + i * 5:.0f}' width='{w:.0f}' height='{h:.0f}' fill='{mix('#fffdf6', '#d9d2c0', i / 6)}' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='{cx - w / 2:.0f}' y='{cy - h / 2:.0f}' width='{w:.0f}' height='{h:.0f}' fill='#fffdf6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    paso = max(14.0, h / 12)
    yy = cy - h / 2 + paso
    while yy < cy + h / 2 - 4:
        s.append(f"<line x1='{cx - w / 2 + 6:.0f}' y1='{yy:.0f}' x2='{cx + w / 2 - 6:.0f}' y2='{yy:.0f}' stroke='#9fd0f0' stroke-width='3'/>")
        yy += paso
    s.append(f"<line x1='{cx - w / 2 + w * 0.16:.0f}' y1='{cy - h / 2 + 5:.0f}' x2='{cx - w / 2 + w * 0.16:.0f}' y2='{cy + h / 2 - 5:.0f}' stroke='#ff8a8a' stroke-width='3'/>")
    r = min(w, h) * 0.11 * (1 + 0.3 * sorpresa)
    for ex in (-1, 1):
        s.append(f"<g transform='translate({cx + ex * r * 1.5:.1f},{cy - r * 0.6:.1f}) scale(1,{parp})'>"
                 f"<circle r='{r:.1f}' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='{r * 0.2:.1f}' r='{r * 0.5:.1f}' fill='{INK}'/>"
                 f"<circle cx='{-r * 0.1:.1f}' cy='{-r * 0.3:.1f}' r='{r * 0.18:.1f}' fill='#fff'/></g>")
    s.append(f"<path d='M{cx - r:.1f} {cy + r * 0.9:.1f} Q{cx:.1f} {cy + r * 1.8:.1f} {cx + r:.1f} {cy + r * 0.9:.1f}' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    s.append("</g>")
    return "".join(s)


# ================= piezas comunes =================
def destellos(cx, cy, k, n=10, r=220, col="#fff6a8"):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for i in range(n):
        a = i / n * 2 * math.pi
        d = r * (0.4 + 0.6 * k)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        e = 18 * (1 - k) + 6
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' stroke='{INK}' stroke-width='2' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def rebote(t, a, dur=0.5):
    k = clamp((t - a) / dur)
    return 0 if t < a else (1 + 0.12 * math.sin(math.pi * k)) * ease(k * 1.6)


def estrellas(t, op=1.0, alto=H):
    return "".join(f"<circle cx='{x:.0f}' cy='{y * alto / H:.0f}' r='{r:.1f}' fill='#fff8d8' opacity='{op * (0.55 + 0.45 * math.sin(t * 2 + f)):.2f}'/>"
                   for x, y, r, f in ESTRELLAS)


def cielo(top, bot, idg):
    return (f"<defs><linearGradient id='{idg}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{idg})'/>")


def luna(cx, cy, r, cara=0.0):
    s = [f"<circle cx='{cx}' cy='{cy}' r='{r * 1.5:.0f}' fill='#fff6d0' opacity='0.12'/>",
         f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#e9e6dc' stroke='{INK}' stroke-width='{LW}'/>"]
    for dx, dy, rr in ((-0.35, -0.3, 0.2), (0.3, 0.1, 0.26), (-0.15, 0.45, 0.14), (0.45, -0.42, 0.1), (-0.55, 0.15, 0.09)):
        s.append(f"<circle cx='{cx + dx * r:.0f}' cy='{cy + dy * r:.0f}' r='{rr * r:.0f}' fill='#cfcabd' stroke='#b3ad9e' stroke-width='4'/>")
    return "".join(s)


def tierra_globo(cx, cy, r, t, idc="cpT"):
    """La Tierra: océano azul, continentes verdes que se desplazan (gira) y nubes."""
    s = [f"<defs><clipPath id='{idc}'><circle cx='{cx}' cy='{cy}' r='{r}'/></clipPath></defs>",
         f"<circle cx='{cx}' cy='{cy}' r='{r * 1.08:.0f}' fill='#8fd3ff' opacity='0.35'/>",
         f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#2f86d6'/>", f"<g clip-path='url(#{idc})'>"]
    off = (t * 18) % (r * 4)
    for k in (-1, 0, 1):
        bx = cx - r * 2 + off + k * r * 4
        for dx, dy, w_, h_ in ((0.2, -0.45, 0.55, 0.35), (0.5, 0.15, 0.35, 0.55), (1.3, -0.2, 0.6, 0.45), (1.6, 0.45, 0.3, 0.25), (2.4, -0.55, 0.4, 0.25)):
            x0, y0 = bx + dx * r, cy + dy * r
            s.append(f"<path d='M{x0:.0f} {y0:.0f} q{w_ * r * 0.5:.0f} {-h_ * r * 0.6:.0f} {w_ * r:.0f} {-h_ * r * 0.1:.0f} "
                     f"q{w_ * r * 0.3:.0f} {h_ * r * 0.6:.0f} {-w_ * r * 0.2:.0f} {h_ * r:.0f} q{-w_ * r * 0.5:.0f} {h_ * r * 0.1:.0f} {-w_ * r * 0.8:.0f} {-h_ * r * 0.9:.0f} Z' "
                     f"fill='#5cbf4a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
        for dx, dy in ((0.8, -0.6), (1.9, 0.3), (0.1, 0.5)):
            x0, y0 = bx + dx * r + 40, cy + dy * r
            s.append(f"<path d='M{x0:.0f} {y0:.0f} q30 -24 60 0 q24 -14 40 6 q-50 14 -100 -6 Z' fill='#ffffff' opacity='0.85'/>")
    s.append("</g>")
    s.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M{cx - r * 0.7:.0f} {cy - r * 0.5:.0f} A{r} {r} 0 0 1 {cx - r * 0.2:.0f} {cy - r * 0.88:.0f}' fill='none' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='0.5'/>")
    return "".join(s)


def tira_papel(x0, y0, x1, y1, k, ancho=30):
    """Columna de papel doblado (vista de lejos): una tira blanca con rayitas azules."""
    if k <= 0:
        return ""
    xe, ye = lerp(x0, x1, k), lerp(y0, y1, k)
    return (f"<line x1='{x0:.0f}' y1='{y0:.0f}' x2='{xe:.0f}' y2='{ye:.0f}' stroke='{INK}' stroke-width='{ancho + 12}' stroke-linecap='round'/>"
            f"<line x1='{x0:.0f}' y1='{y0:.0f}' x2='{xe:.0f}' y2='{ye:.0f}' stroke='#fffdf6' stroke-width='{ancho}' stroke-linecap='round'/>"
            f"<line x1='{x0:.0f}' y1='{y0:.0f}' x2='{xe:.0f}' y2='{ye:.0f}' stroke='#9fd0f0' stroke-width='{ancho}' stroke-dasharray='4 12'/>")


def espacio(t, k, plieg=True, idp="e"):
    """Tierra abajo a la izquierda, Luna arriba a la derecha y la tira de papel que crece de una a otra."""
    s = [cielo("#050816", "#14204a", "esp" + idp), estrellas(t)]
    s.append(luna(1580, 380, 150))
    s.append(tierra_globo(300, 900, 300, t, "cpT" + idp))
    x0, y0, x1, y1 = 470, 660, 1470, 460
    s.append(tira_papel(x0, y0, x1, y1, k))
    if k >= 1:
        s.append(f"<circle cx='{x1}' cy='{y1}' r='{40 + 8 * math.sin(t * 8):.0f}' fill='#fff6a8' opacity='0.5'/>")
    if plieg:
        xe, ye = lerp(x0, x1, k), lerp(y0, y1, k)
        s.append(plieguito(xe - 40, ye - 120 + 14 * math.sin(t * 2.5), 0.62, t, ang=-10, estela=0.8))
    return "".join(s)


# ================= introducción =================
def casa_corte(t, x0=480, y0=430, w=960, h=440):
    """Casa de muñecas en corte: baño y escritorio arriba, cocina y salón abajo."""
    s = []
    mx, my = x0 + w / 2, y0 + h / 2
    s.append(f"<path d='M{x0 - 50} {y0 + 6} L{mx} {y0 - 220} L{x0 + w + 50} {y0 + 6} Z' fill='#e2574c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M{mx - 260} {y0 - 90} L{mx} {y0 - 205} L{mx + 260} {y0 - 90}' fill='none' stroke='#b8402f' stroke-width='10'/>")
    s.append(f"<rect x='{x0 + w - 200}' y='{y0 - 170}' width='60' height='120' fill='#a0522d' stroke='{INK}' stroke-width='7'/>")
    salas = [(x0, y0, "#bfe3f0"), (mx, y0, "#2c3e6b"), (x0, my, "#bfe6d8"), (mx, my, "#f6d7a7")]
    for (rx, ry, col) in salas:
        s.append(f"<rect x='{rx}' y='{ry}' width='{w / 2}' height='{h / 2}' fill='{col}'/>")
    # baño: lavabo y espejo
    bx, by = x0 + 240, y0 + h / 2
    s.append(f"<ellipse cx='{bx}' cy='{by - 140}' rx='55' ry='70' fill='#dff6ff' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M{bx - 90} {by - 70} L{bx + 90} {by - 70} Q{bx + 80} {by - 20} {bx} {by - 20} Q{bx - 80} {by - 20} {bx - 90} {by - 70} Z' fill='#fff' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='{bx - 14}' y='{by - 20}' width='28' height='20' fill='#c9ced6' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<path d='M{bx - 10} {by - 70} l0 -26 l30 0' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    # escritorio de noche con luna en la ventana
    ex, ey = mx + 60, y0 + 30
    s.append(f"<rect x='{ex + 180}' y='{ey}' width='150' height='110' fill='#0e1838' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<circle cx='{ex + 270}' cy='{ey + 45}' r='22' fill='#e9e6dc' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<rect x='{ex}' y='{y0 + h / 2 - 80}' width='300' height='20' fill='#b07a45' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M{ex + 20} {y0 + h / 2 - 60} l0 60 M{ex + 280} {y0 + h / 2 - 60} l0 60' stroke='{INK}' stroke-width='10'/>")
    s.append(f"<path d='M{ex + 60} {y0 + h / 2 - 80} l0 -70 l40 -20' fill='none' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M{ex + 85} {y0 + h / 2 - 180} l45 0 l-10 40 l-25 0 Z' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    # cocina: fogón y olla con vapor
    kx, ky = x0 + 60, y0 + h
    s.append(f"<rect x='{kx}' y='{ky - 110}' width='360' height='110' fill='#e8a25c' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='{kx}' y='{ky - 122}' width='360' height='16' fill='#c98a4f' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M{kx + 220} {ky - 122} l0 -60 l110 0 l0 60 Z' fill='#e2574c' stroke='{INK}' stroke-width='6'/>")
    for i in range(3):
        k = (t * 0.6 + i / 3) % 1
        s.append(f"<circle cx='{kx + 260 + i * 15 + 10 * math.sin(t * 3 + i):.0f}' cy='{ky - 200 - k * 60:.0f}' r='{12 + k * 12:.0f}' fill='#fff' opacity='{0.8 * (1 - k):.2f}'/>")
    # salón: sofá y puerta
    sx, sy = mx + 40, y0 + h
    s.append(f"<path d='M{sx} {sy} l0 -90 q0 -30 30 -30 l160 0 q30 0 30 30 l0 90 Z' fill='#5aa0e6' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='{sx - 10}' y='{sy - 60}' width='240' height='60' rx='14' fill='#3f85cf' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='{sx + 300}' y='{sy - 180}' width='110' height='180' fill='#a0522d' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<circle cx='{sx + 318}' cy='{sy - 90}' r='9' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    # paredes
    s.append(f"<rect x='{x0}' y='{y0}' width='{w}' height='{h}' fill='none' stroke='{INK}' stroke-width='{LW + 4}'/>")
    s.append(f"<line x1='{mx}' y1='{y0}' x2='{mx}' y2='{y0 + h}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<line x1='{x0}' y1='{my}' x2='{x0 + w}' y2='{my}' stroke='{INK}' stroke-width='{LW + 4}'/>")
    return "".join(s)


def esc_intro(t, dur, m):
    corte = m[1] - 0.2
    if t < corte + 0.5:
        k = lerp(0.08, 1.0, seg(t, 0.0, m[0] + 3.2))
        s = [espacio(t, k, idp="i")]
        s.append(destellos(1470, 460, seg(t, m[0] + 3.0, m[0] + 4.6), 12, 200))
        if t > corte - 0.3:
            s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{seg(t, corte - 0.3, corte + 0.2):.2f}'/>")
        if t < corte + 0.2:
            return "".join(s)
    s = [cielo("#7fd3ff", "#e3f7ff", "ci"), f"<circle cx='1650' cy='220' r='80' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>"]
    for i, (cx, cy, sc) in enumerate([(200, 250, 1.1), (1250, 180, 0.8)]):
        dx = (t * 15 * (1 + i * 0.4)) % 2300
        s.append(f"<g transform='translate({(cx + dx) % 2300 - 300:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    s.append(f"<rect x='0' y='870' width='{W}' height='{H - 870}' fill='#6cc24a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 930 Q480 905 960 935 T1920 930' fill='none' stroke='#4f9d35' stroke-width='12'/>")
    for x in (180, 1720):
        s.append(f"<rect x='{x - 18}' y='700' width='36' height='175' fill='#8a5a34' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{x}' cy='640' r='110' fill='#4fae4a' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle cx='{x - 40}' cy='610' r='30' fill='#6cc95e'/>")
    s.append(casa_corte(t))
    # Plieguito vuela en ocho por delante de la casa
    k = t - corte
    px = 960 + 560 * math.sin(k * 0.9)
    py = 600 + 150 * math.sin(k * 1.8)
    dx = math.cos(k * 0.9)
    s.append(plieguito(px, py, 0.7 * (1 if dx >= 0 else 1), t, ang=-20 * math.cos(k * 1.8) * (1 if dx >= 0 else -1), estela=0.6,
                       alegre=seg(t, m[3], m[3] + 0.4)).replace("scale(0.700)", "scale(0.700,0.700)" if dx >= 0 else "scale(-0.700,0.700)"))
    if t < corte + 0.5:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{1 - seg(t, corte + 0.0, corte + 0.5):.2f}'/>")
    return "".join(s)


# ================= capítulo 1: espagueti =================
def arco(cx, cy, L, th, u):
    if th < 1e-3:
        return cx + (u - 0.5) * L, cy, 0.0
    R = L / th
    ph = (u - 0.5) * th
    return cx + R * math.sin(ph), cy + R * (1 - math.cos(ph)), ph


def trozo(pts, gira=None, onda=0.0, fase=0.0):
    if onda:
        q = []
        for i, (x, y) in enumerate(pts):
            if 0 < i < len(pts) - 1:
                dxp, dyp = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
                n = math.hypot(dxp, dyp) or 1
                a = onda * math.sin(i * 1.3 - fase)
                q.append((x - dyp / n * a, y + dxp / n * a))
            else:
                q.append((x, y))
        pts = q
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    s = (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='24' stroke-linecap='round' stroke-linejoin='round'/>"
         f"<path d='{d}' fill='none' stroke='#f2c75c' stroke-width='13' stroke-linecap='round' stroke-linejoin='round'/>")
    if gira is not None:
        s += f"<path d='{d}' fill='none' stroke='#cf9a2e' stroke-width='13' stroke-dasharray='7 16' stroke-dashoffset='{gira:.1f}'/>"
    s += f"<path d='{d}' fill='none' stroke='#fff1c2' stroke-width='4' stroke-linecap='round' opacity='0.8' transform='translate(0,-3)'/>"
    return s


def puño(x, y, ang, lado):
    """Mano cerrada (lado=-1 izquierda, 1 derecha) con manga, sujetando el espagueti por (x, y)."""
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({lado},1)'>"
            f"<rect x='40' y='-48' width='700' height='96' fill='#5b7fd6' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='30' y='-56' width='40' height='112' rx='10' fill='#45679f' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-46 -40 Q-60 0 -46 40 L28 44 Q44 0 28 -44 Z' fill='#ffcf9e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-50 -20 q-14 0 -14 10 M-52 4 q-14 0 -14 10 M-50 26 q-12 0 -12 8' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
            f"<ellipse cx='-14' cy='-42' rx='34' ry='16' fill='#ffcf9e' stroke='{INK}' stroke-width='6'/></g>")


def cocina_fondo(t):
    s = [f"<rect width='{W}' height='700' fill='#bfe6d8'/>"]
    for x in range(0, W + 1, 96):
        s.append(f"<line x1='{x}' y1='0' x2='{x}' y2='700' stroke='#ffffff' stroke-width='5'/>")
    for y in range(0, 701, 96):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#ffffff' stroke-width='5'/>")
    # estante con tarros
    s.append(f"<rect x='150' y='330' width='330' height='22' fill='#c98a4f' stroke='{INK}' stroke-width='7'/>")
    for i, c in enumerate(("#e2574c", "#ffd23f", "#5aa0e6")):
        s.append(f"<rect x='{175 + i * 100}' y='250' width='70' height='80' rx='10' fill='{c}' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='{180 + i * 100}' y='238' width='60' height='18' rx='5' fill='#8a5a34' stroke='{INK}' stroke-width='5'/>")
    # bote de espaguetis
    s.append(f"<rect x='250' y='540' width='120' height='160' rx='14' fill='#dff6ff' fill-opacity='0.8' stroke='{INK}' stroke-width='7'/>")
    for i in range(7):
        s.append(f"<line x1='{268 + i * 14}' y1='{470 + (i % 3) * 8}' x2='{272 + i * 13}' y2='690' stroke='#e0b04a' stroke-width='6'/>")
    # olla con vapor
    s.append(f"<path d='M1560 700 l0 -110 l220 0 l0 110 Z' fill='#e2574c' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='1540' y='580' width='260' height='22' rx='10' fill='#c0392b' stroke='{INK}' stroke-width='7'/>")
    for i in range(4):
        k = (t * 0.5 + i / 4) % 1
        s.append(f"<circle cx='{1620 + i * 35 + 15 * math.sin(t * 2 + i):.0f}' cy='{560 - k * 200:.0f}' r='{18 + k * 26:.0f}' fill='#ffffff' opacity='{0.75 * (1 - k):.2f}'/>")
    return "".join(s)


def cocina_mueble():
    s = [f"<rect x='-10' y='700' width='{W + 20}' height='60' fill='#c98a4f' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='-10' y='760' width='{W + 20}' height='330' fill='#e8a25c' stroke='{INK}' stroke-width='{LW}'/>"]
    for x in range(40, W, 380):
        s.append(f"<rect x='{x}' y='790' width='330' height='260' rx='12' fill='#f0b06c' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='{x + 140}' y='805' width='50' height='14' rx='7' fill='#8a5a34' stroke='{INK}' stroke-width='4'/>")
    return "".join(s)


F1 = ["Primera parada: la cocina. Vamos a partir un espagueti por la mitad.",
      "Parece facilísimo: lo doblas, lo doblas… y ¡crac!",
      "Se rompe en tres trozos o más. ¡Casi nunca en dos!",
      "Hasta el físico Richard Feynman pasó una noche intrigado. El culpable: al partirse, una onda recorre cada mitad y la vuelve a romper.",
      "En dos mil dieciocho, científicos del MIT encontraron el truco: primero lo giras casi una vuelta entera…",
      "…y luego lo doblas despacio. ¡Y se parte en dos!"]


def sujeta(s, cx, cy, L, th, piezas, gira=None, onda=0.0, fase=0.0, sep=0.0):
    """Dibuja los trozos [(u0,u1)] que siguen en el arco y las dos manos en los extremos."""
    for u0, u1 in piezas:
        pts = [arco(cx, cy, L, th, lerp(u0, u1, i / 12))[:2] for i in range(13)]
        if sep:
            dirx = -1 if (u0 + u1) / 2 < 0.5 else 1
            pts = [(x + dirx * sep, y) for x, y in pts]
        s.append(trozo(pts, gira, onda, fase))
    xl, yl, pl = arco(cx, cy, L, th, 0.0)
    xr, yr, pr = arco(cx, cy, L, th, 1.0)
    s.append(puño(xl - sep, yl, math.degrees(pl), -1))
    s.append(puño(xr + sep, yr, math.degrees(pr), 1))


def vuela(s, cx, cy, L, th, u0, u1, tt, vx, vy, w):
    """Trozo que sale disparado tt segundos después de romperse."""
    pts = [arco(cx, cy, L, th, lerp(u0, u1, i / 8))[:2] for i in range(9)]
    mx_ = sum(p[0] for p in pts) / 9; my_ = sum(p[1] for p in pts) / 9
    dx, dy = vx * tt, vy * tt + 0.5 * 2600 * tt * tt
    a = math.radians(w * tt)
    q = [((x - mx_) * math.cos(a) - (y - my_) * math.sin(a) + mx_ + dx, (x - mx_) * math.sin(a) + (y - my_) * math.cos(a) + my_ + dy) for x, y in pts]
    s.append(trozo(q))


def esc_espagueti(t, dur, m):
    s = [cocina_fondo(t)]
    cx, cy, L = 960, 470, 820
    t_crac = pos(F1, m, dur, 1, "¡crac!") + 0.2
    t_r1 = pos(F1, m, dur, 3, "al partirse")
    t_gira = pos(F1, m, dur, 4, "primero")
    t_dobla = m[5] + 0.3
    t_dos = pos(F1, m, dur, 5, "¡Y se parte") + 0.3
    entra = seg(t, 0, 1.2)
    frente = []
    if t < m[3] - 0.4:
        # 1.ª ronda: se dobla y salta en 4 trozos
        if t < t_crac:
            th = 1.7 * seg(t, m[1] + 0.3, t_crac)
            sujeta(frente, cx, cy + lerp(300, 0, entra), L, th, [(0, 1)])
        else:
            tt = t - t_crac
            th = lerp(1.7, 0.25, seg(t, t_crac, t_crac + 0.4))
            vuela(s, cx, cy, L, 1.7, 0.27, 0.5, tt, -300, -1400, -500)
            vuela(s, cx, cy, L, 1.7, 0.5, 0.74, tt, 380, -1250, 620)
            sujeta(frente, cx, cy, L, th, [(0, 0.27), (0.74, 1)])
            for ux in (0.27, 0.5, 0.74):
                x_, y_, _ = arco(cx, cy, L, 1.7, ux)
                frente.append(destellos(x_, y_, seg(t, t_crac, t_crac + 0.8), 8, 90))
        sale = seg(t, m[3] - 1.2, m[3] - 0.4)
        if sale > 0:
            frente = [f"<g opacity='{1 - sale:.2f}'>"] + frente + ["</g>"]
    elif t < t_gira - 0.6:
        # 2.ª ronda a cámara lenta: se parte en el centro y la onda vuelve a romper cada mitad
        lento = seg(t, m[3] - 0.4, m[3] + 0.3) * (1 - seg(t, t_gira - 1.2, t_gira - 0.6))
        frente.append(f"<rect width='{W}' height='{H}' fill='#3a6fb0' opacity='{0.25 * lento:.2f}'/>")
        if t < t_r1:
            th = 1.6 * seg(t, m[3] + 0.2, t_r1)
            sujeta(frente, cx, cy, L, th, [(0, 1)])
        else:
            tt = t - t_r1
            t2 = 2.2
            on = 14 * seg(tt, 0.1, 0.6) * (1 - seg(tt, t2 - 0.2, t2))
            fase = tt * 9
            if tt < t2:
                sujeta(frente, cx, cy, L, 1.6, [(0, 0.5), (0.5, 1)], onda=on, fase=fase, sep=tt * 10)
            else:
                tq = tt - t2
                sujeta(frente, cx, cy, L, 1.6, [(0, 0.26), (0.76, 1)], sep=t2 * 10)
                vuela(s, cx - t2 * 10, cy, L, 1.6, 0.26, 0.5, tq * 0.6, -150, -900, -300)
                vuela(s, cx + t2 * 10, cy, L, 1.6, 0.5, 0.76, tq * 0.6, 150, -900, 300)
                for ux, sg in ((0.26, -1), (0.76, 1)):
                    x_, y_, _ = arco(cx, cy, L, 1.6, ux)
                    frente.append(destellos(x_ + sg * t2 * 10, y_, seg(t, t_r1 + t2, t_r1 + t2 + 0.9), 8, 80))
            x_, y_, _ = arco(cx, cy, L, 1.6, 0.5)
            frente.append(destellos(x_, y_, seg(t, t_r1, t_r1 + 0.8), 8, 90))
        sale = seg(t, t_gira - 1.2, t_gira - 0.6)
        if sale > 0:
            frente = [f"<g opacity='{1 - sale:.2f}'>"] + frente + ["</g>"]
    else:
        # 3.ª ronda: el truco del MIT, girar y luego doblar -> dos trozos
        ap = seg(t, t_gira - 0.6, t_gira)
        giro = seg(t, t_gira, t_dobla)
        gira = -giro * 260
        if t < t_dos:
            th = 1.5 * seg(t, t_dobla + 0.2, t_dos)
            sujeta(frente, cx, cy + lerp(250, 0, ap), L, th, [(0, 1)], gira=gira)
        else:
            th = lerp(1.5, 1.2, seg(t, t_dos, t_dos + 0.4))
            sep = 60 * seg(t, t_dos, t_dos + 0.5)
            sujeta(frente, cx, cy, L, th, [(0, 0.5), (0.5, 1)], gira=gira, sep=sep)
            x_, y_, _ = arco(cx, cy, L, 1.5, 0.5)
            frente.append(destellos(x_, y_, seg(t, t_dos, t_dos + 1.4), 14, 260))
        if 0 < giro < 1 or (t_gira < t < t_dobla + 0.3):
            for sg in (-1, 1):
                xa = cx + sg * (L / 2 + 70)
                a = (t * 400) % 360
                frente.append(f"<g transform='translate({xa:.0f},{cy})'><path d='M-50 -70 A60 80 0 1 1 -60 40' fill='none' stroke='#ffd23f' stroke-width='14' stroke-linecap='round' "
                              f"transform='rotate({a * 0.1:.0f})'/><path d='M-60 40 l-26 -8 l20 -22 Z' fill='#ffd23f' stroke='{INK}' stroke-width='4' transform='rotate({a * 0.1:.0f})'/></g>")
    s.append(cocina_mueble())
    s += frente
    # Plieguito mira desde arriba a la derecha
    sorp = max(seg(t, t_crac, t_crac + 0.2) * (1 - seg(t, t_crac + 1.2, t_crac + 1.6)),
               seg(t, t_dos, t_dos + 0.2) * (1 - seg(t, t_dos + 1.4, t_dos + 1.8)))
    px = lerp(2150, 1530, seg(t, 0, 1.8)) + 20 * math.sin(t * 0.8)
    py = 300 + 20 * math.sin(t * 1.4) - 60 * seg(t, t_dos, t_dos + 0.4) * (1 - seg(t, t_dos + 1, t_dos + 1.6))
    s.append(plieguito(px, py, 0.62, t, ang=-6, sorpresa=sorp, alegre=seg(t, t_dos + 0.3, t_dos + 0.8)).replace("scale(0.620)", "scale(-0.620,0.620)"))
    return "".join(s)


# ================= capítulo 2: chispazo =================
F2 = ["Segunda parada: el salón. Alguien arrastra los pies en calcetines por la alfombra.",
      "Al rozarse, alfombra y calcetines se intercambian electrones, partículas con carga eléctrica, y el cuerpo se va cargando.",
      "Entonces acerca la mano al pomo de la puerta… y ¡zas!",
      "Esa chispita puede llegar a unos veinte mil voltios: ¡casi cien veces un enchufe!",
      "Por suerte dura solo un instante: apenas notamos un pinchacito."]

POMO = (1440, 585)


def salon(t, carga):
    s = [f"<rect width='{W}' height='770' fill='#f6d7a7'/>"]
    for x in range(-40, W, 120):
        s.append(f"<rect x='{x}' y='0' width='48' height='770' fill='#f0c98f'/>")
    s.append(f"<rect x='-10' y='770' width='{W + 20}' height='320' fill='#c98a4f' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(0, W, 240):
        s.append(f"<line x1='{x}' y1='770' x2='{x - 120}' y2='1080' stroke='#a8703f' stroke-width='6'/>")
    s.append(f"<rect x='-10' y='740' width='{W + 20}' height='30' fill='#fff1dc' stroke='{INK}' stroke-width='7'/>")
    # cuadro y lámpara
    s.append(f"<rect x='300' y='300' width='230' height='170' fill='#bfe3f0' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M300 470 L380 380 L440 430 L480 390 L530 470 Z' fill='#6cc24a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<circle cx='470' cy='345' r='22' fill='#ffe066' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='1110' y='520' width='14' height='240' fill='#8a8f96' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M1060 520 L1080 420 L1155 420 L1175 520 Z' fill='#ffd23f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<ellipse cx='1117' cy='762' rx='45' ry='10' fill='#8a8f96' stroke='{INK}' stroke-width='5'/>")
    # puerta con pomo metálico
    s.append(f"<rect x='1400' y='250' width='300' height='520' fill='#a0522d' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='1435' y='290' width='230' height='200' rx='8' fill='#b5653a' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='1435' y='530' width='230' height='200' rx='8' fill='#b5653a' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='1385' y='235' width='330' height='22' fill='#8a4422' stroke='{INK}' stroke-width='7'/>")
    px, py = POMO
    s.append(f"<rect x='{px - 14}' y='{py - 34}' width='28' height='68' rx='10' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='{px}' cy='{py}' r='26' fill='#e6e9ee' stroke='{INK}' stroke-width='7'/><circle cx='{px - 7}' cy='{py - 8}' r='7' fill='#fff'/>")
    # alfombra
    s.append(f"<ellipse cx='700' cy='880' rx='560' ry='120' fill='#e2574c' stroke='{INK}' stroke-width='{LW}'/>"
             f"<ellipse cx='700' cy='880' rx='460' ry='88' fill='none' stroke='#ffd23f' stroke-width='12'/>"
             f"<ellipse cx='700' cy='880' rx='330' ry='58' fill='none' stroke='#f08a5d' stroke-width='12'/>")
    return "".join(s)


def pierna(xc, ytop, xp, yp, lado, t, glow):
    """Pierna con vaquero y calcetín de rayas; pie en (xp, yp) mirando a la derecha."""
    s = []
    if glow > 0:
        s.append(f"<path d='M{xc} {ytop} L{xp:.0f} {yp - 60:.0f}' stroke='#7fdcff' stroke-width='150' stroke-linecap='round' opacity='{0.35 * glow:.2f}'/>")
    s.append(f"<path d='M{xc} {ytop} L{xp:.0f} {yp - 70:.0f}' stroke='{INK}' stroke-width='112' stroke-linecap='round'/>"
             f"<path d='M{xc} {ytop} L{xp:.0f} {yp - 70:.0f}' stroke='#3f6fb5' stroke-width='96' stroke-linecap='round'/>"
             f"<path d='M{xc + 18} {ytop} L{xp + 18:.0f} {yp - 80:.0f}' stroke='#5c8bd0' stroke-width='10' stroke-linecap='round'/>")
    s.append(f"<g transform='translate({xp:.0f},{yp:.0f})'>"
             f"<path d='M-42 -70 L-42 -10 Q-46 24 0 26 L90 26 Q118 24 112 0 Q100 -24 40 -26 L40 -70 Z' fill='#ffffff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M-42 -56 L40 -56 M-42 -36 L40 -36 M-44 -14 L44 -14' stroke='#e2574c' stroke-width='10'/>"
             f"<path d='M-46 -78 L44 -78' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M-46 -78 L44 -78' stroke='#3f6fb5' stroke-width='6' stroke-linecap='round'/></g>")
    return "".join(s)


def electron(x, y, s=1.0, op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<circle r='22' fill='#7fdcff' opacity='0.35'/><circle r='14' fill='#3a8dff' stroke='{INK}' stroke-width='4'/>"
            f"<line x1='-7' y1='0' x2='7' y2='0' stroke='#fff' stroke-width='4' stroke-linecap='round'/></g>")


def rayo_chispa(x0, y0, x1, y1, t, k=1.0):
    pts = [(x0, y0)]
    n = 7
    for i in range(1, n):
        u = i / n
        off = 26 * math.sin(i * 2.3 + t * 40)
        pts.append((lerp(x0, x1, u) - off * 0.3, lerp(y0, y1, u) + off))
    pts.append((x1, y1))
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    return (f"<g opacity='{k:.2f}'><path d='{d}' fill='none' stroke='#7fdcff' stroke-width='34' stroke-linecap='round' stroke-linejoin='round' opacity='0.5'/>"
            f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<circle cx='{x1}' cy='{y1}' r='40' fill='#fff6a8' opacity='0.6'/></g>")


def mano_dedo(x, y, ang):
    """Brazo con manga que baja desde arriba y una mano con el índice estirado hacia (x, y)."""
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>"
            f"<rect x='-900' y='-50' width='780' height='100' fill='#e2574c' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-150' y='-58' width='40' height='116' rx='10' fill='#c0392b' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-120 -44 Q-60 -52 -40 -30 L-6 -24 Q10 -22 10 -10 Q10 2 -6 2 L-40 4 Q-44 40 -80 44 L-120 44 Z' fill='#ffcf9e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-70 4 q20 4 26 18 M-80 22 q20 4 24 16' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")


def esc_chispa(t, dur, m):
    t_zas = pos(F2, m, dur, 2, "¡zas!") + 0.15
    carga = seg(t, m[1], m[2])
    descarga = seg(t, t_zas, t_zas + 0.3)
    glow = carga * (1 - descarga)
    z = 1 + 0.75 * seg(t, m[3] - 0.2, m[3] + 0.8) * (1 - seg(t, m[4] - 0.2, m[4] + 0.8))
    s = [salon(t, glow)]
    # piernas que arrastran los pies
    arr = 1 - seg(t, m[2] - 0.5, m[2] + 0.3)
    f1 = 40 * math.sin(t * 4.5) * arr
    xa = lerp(-200, 0, seg(t, 0, 1.4))
    s.append(pierna(560 + xa, -60, 520 + xa + f1, 900, -1, t, glow))
    s.append(pierna(760 + xa, -60, 760 + xa - f1, 920, 1, t, glow))
    if arr > 0.1 and t < m[2]:
        for i in range(3):
            k = (t * 1.5 + i / 3) % 1
            s.append(f"<path d='M{560 + i * 120 + f1:.0f} {930 + i * 10} q20 -14 40 0' fill='none' stroke='#ffd23f' stroke-width='6' stroke-linecap='round' opacity='{(1 - k) * arr:.2f}'/>")
    # electrones que suben de la alfombra a las piernas
    if carga > 0 and descarga < 1:
        for i, (dx, hy, f) in enumerate(CARGAS):
            ki = seg(t, m[1] + f * 2.5, m[1] + f * 2.5 + 1.2)
            if ki <= 0:
                continue
            x0, y0 = 640 + dx * 380, 900
            x1, y1 = 640 + dx * 140 + 20 * math.sin(t * 3 + i), 820 - hy * 760
            x, y = lerp(x0, x1, ki), lerp(y0, y1, ki)
            if descarga > 0:
                x, y = lerp(x, POMO[0] - 40, descarga), lerp(y, POMO[1], descarga)
            s.append(electron(x, y, 0.9, 1 - descarga))
    # brazo que entra desde arriba hacia el pomo
    br = seg(t, m[2] - 0.2, t_zas - 0.1)
    retira = seg(t, t_zas + 0.3, t_zas + 1.0) * (1 - seg(t, m[4] + 0.5, m[4] + 1.5))
    hx = lerp(1250, POMO[0] - 46, br) - 120 * retira
    hy = lerp(-120, POMO[1] - 4, br) - 50 * retira + 8 * math.sin(t * 30) * retira * (1 - seg(t, m[4], m[4] + 1))
    ang = math.degrees(math.atan2(hy - (-300), hx - 1000))
    if br > 0:
        s.append(mano_dedo(hx, hy, ang))
    # la chispa: grande en el momento y repetida a cámara lenta en la frase 3
    if 0 < t - t_zas < 0.35:
        s.append(rayo_chispa(hx + 8, hy - 8, POMO[0] - 20, POMO[1], t))
    if m[3] + 0.6 < t < m[4] - 0.2:
        ph = (t - m[3] - 0.6) % 1.2
        if ph < 0.5:
            s.append(rayo_chispa(hx + 8, hy - 8, POMO[0] - 20, POMO[1], t, 1 - ph * 1.6))
    s.append(destellos(POMO[0] - 40, POMO[1], seg(t, t_zas, t_zas + 0.9), 12, 200, "#bff3ff"))
    # Plieguito, que se lleva un susto
    sorp = seg(t, t_zas, t_zas + 0.15) * (1 - seg(t, t_zas + 1.6, t_zas + 2.2))
    px = lerp(-200, 330, seg(t, 0, 2.0)) + 20 * math.sin(t * 0.9)
    py = 600 + 18 * math.sin(t * 1.6) - 90 * sorp
    s.append(plieguito(px, py, 0.6, t, ang=-8 + 14 * sorp * math.sin(t * 30), sorpresa=sorp, alegre=seg(t, m[4] + 0.5, m[4] + 1.0)))
    cuerpo = "".join(s)
    if z > 1.001:
        cuerpo = zoom(POMO[0] - 60, POMO[1], z, cuerpo)
    fl = 0.55 * (1 - seg(t, t_zas, t_zas + 0.35)) if t > t_zas else 0
    return cuerpo + (f"<rect width='{W}' height='{H}' fill='#eaffff' opacity='{fl:.2f}'/>" if fl > 0 else "")


# ================= capítulo 3: lavabo =================
F3 = ["Tercera parada: el baño. Plieguito quita el tapón y el agua empieza a girar.",
      "Dicen que en el norte del planeta gira hacia un lado y en el sur hacia el otro, por la rotación de la Tierra.",
      "¡Pues es un mito!",
      "En un lavabo, el efecto del giro de la Tierra es unos diez millones de veces más débil que la gravedad.",
      "Lo que manda es la forma del lavabo y cómo se movía el agua.",
      "¡El mismo lavabo puede girar un día hacia un lado… y otro día hacia el otro!"]

LX, LY, LRX, LRY = 960, 610, 400, 250


def flecha_giro(cx, cy, r, sentido, a0, col="#ffd23f", ry=None, w=14):
    """Arco de flecha alrededor de (cx, cy); sentido 1 = horario, -1 = antihorario (en pantalla)."""
    ry = ry or r
    a1 = a0 + sentido * 110
    p0 = (cx + r * math.cos(math.radians(a0)), cy + ry * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy + ry * math.sin(math.radians(a1)))
    sw = 1 if sentido > 0 else 0
    tg = math.radians(a1 + sentido * 90)
    hx, hy = math.cos(tg), math.sin(tg) * ry / r
    n = math.hypot(hx, hy); hx, hy = hx / n, hy / n
    px_, py_ = -hy, hx
    pun = (p1[0] + hx * 26, p1[1] + hy * 26)
    b1 = (p1[0] + px_ * 20, p1[1] + py_ * 20); b2 = (p1[0] - px_ * 20, p1[1] - py_ * 20)
    return (f"<path d='M{p0[0]:.0f} {p0[1]:.0f} A{r} {ry} 0 0 {sw} {p1[0]:.0f} {p1[1]:.0f}' fill='none' stroke='{INK}' stroke-width='{w + 8}' stroke-linecap='round'/>"
            f"<path d='M{p0[0]:.0f} {p0[1]:.0f} A{r} {ry} 0 0 {sw} {p1[0]:.0f} {p1[1]:.0f}' fill='none' stroke='{col}' stroke-width='{w}' stroke-linecap='round'/>"
            f"<path d='M{pun[0]:.0f} {pun[1]:.0f} L{b1[0]:.0f} {b1[1]:.0f} L{b2[0]:.0f} {b2[1]:.0f} Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")


def lavabo(t, giro, nivel, sentido):
    s = [f"<rect width='{W}' height='{H}' fill='#cfe3ea'/>"]
    for i in range(6):
        y0 = 100 + i * 190
        s.append(f"<path d='M-20 {y0} q300 {60 + i * 8} 640 10 t700 30 t700 -20' fill='none' stroke='#b6ccd6' stroke-width='6'/>")
    s.append(f"<rect x='-20' y='-20' width='{W + 40}' height='150' fill='#9fc5d6' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(-20, W, 120):
        s.append(f"<line x1='{x}' y1='0' x2='{x}' y2='130' stroke='#c8e2ec' stroke-width='5'/>")
    # vaso con cepillo y patito de goma
    s.append(f"<circle cx='1780' cy='230' r='62' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/><circle cx='1780' cy='230' r='42' fill='#ffe98a'/>"
             f"<rect x='1750' y='190' width='18' height='70' rx='8' fill='#5aa0e6' stroke='{INK}' stroke-width='5' transform='rotate(-25 1760 225)'/>")
    s.append(f"<g transform='translate(1760,950) scale(0.8)'><ellipse rx='80' ry='56' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='52' cy='-46' r='40' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/><path d='M84 -46 l40 6 l-38 12 Z' fill='#ff9a3d' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='62' cy='-56' r='7' fill='{INK}'/><path d='M-30 -10 q30 -34 60 0' fill='none' stroke='#e0b030' stroke-width='8'/></g>")
    # lavabo visto desde arriba
    s.append(f"<ellipse cx='{LX}' cy='{LY}' rx='{LRX + 70}' ry='{LRY + 60}' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<ellipse cx='{LX}' cy='{LY + 6}' rx='{LRX}' ry='{LRY}' fill='#e3eef3' stroke='{INK}' stroke-width='7'/>")
    rw, rh = LRX * (0.35 + 0.63 * nivel), LRY * (0.35 + 0.63 * nivel)
    s.append(f"<defs><radialGradient id='aguaL'><stop offset='0' stop-color='#1d6fb8'/><stop offset='1' stop-color='#6cc6f0'/></radialGradient></defs>")
    s.append(f"<ellipse cx='{LX}' cy='{LY + 6}' rx='{rw:.0f}' ry='{rh:.0f}' fill='url(#aguaL)' opacity='0.9'/>")
    # brazos del remolino
    for j in range(5):
        pts = []
        for i in range(16):
            u = i / 15
            r = 40 + u * (rw - 50)
            a = giro + j * 2 * math.pi / 5 + sentido * 2.6 * (1 - u)
            pts.append((LX + r * math.cos(a), LY + 6 + r * math.sin(a) * rh / rw))
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        s.append(f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='0.75'/>")
    s.append(f"<circle cx='{LX}' cy='{LY + 6}' r='48' fill='#0c3a66' opacity='0.6'/>")
    s.append(f"<circle cx='{LX}' cy='{LY + 6}' r='30' fill='#3a4a55' stroke='#c9ced6' stroke-width='8'/>")
    for k in range(4):
        a = giro * 0.3 + k * math.pi / 2
        s.append(f"<line x1='{LX}' y1='{LY + 6}' x2='{LX + 24 * math.cos(a):.0f}' y2='{LY + 6 + 24 * math.sin(a):.0f}' stroke='#c9ced6' stroke-width='5'/>")
    # grifo
    s.append(f"<rect x='{LX - 30}' y='{LY - LRY - 110}' width='60' height='150' rx='26' fill='#d6dbe2' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='{LX}' cy='{LY - LRY - 90}' r='34' fill='#e6e9ee' stroke='{INK}' stroke-width='7'/>")
    for dx, c in ((-170, "#3a8dff"), (170, "#e2574c")):
        s.append(f"<circle cx='{LX + dx}' cy='{LY - LRY - 80}' r='38' fill='#e6e9ee' stroke='{INK}' stroke-width='7'/><circle cx='{LX + dx}' cy='{LY - LRY - 80}' r='14' fill='{c}'/>")
    return "".join(s)


def globo_mito(cx, cy, t, ap, cruz):
    if ap <= 0:
        return ""
    e = rebote(ap, 0.0, 1.0) if ap < 1 else 1
    s = [f"<g transform='translate({cx},{cy}) scale({e:.3f}) translate({-cx},{-cy})'>",
         f"<circle cx='{cx}' cy='{cy}' r='205' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>",
         tierra_globo(cx, cy, 150, t, "cpG"),
         f"<line x1='{cx - 150}' y1='{cy}' x2='{cx + 150}' y2='{cy}' stroke='#ffd23f' stroke-width='7' stroke-dasharray='16 10'/>",
         flecha_giro(cx, cy - 75, 46, -1, 200, "#ffffff", w=10), flecha_giro(cx, cy + 75, 46, 1, 160, "#ffffff", w=10)]
    if cruz > 0:
        k = min(1, cruz * 1.5)
        s.append(f"<g opacity='{k:.2f}'><path d='M{cx - 170} {cy - 170} L{cx + 170} {cy + 170} M{cx + 170} {cy - 170} L{cx - 170} {cy + 170}' stroke='{INK}' stroke-width='56' stroke-linecap='round'/>"
                 f"<path d='M{cx - 170} {cy - 170} L{cx + 170} {cy + 170} M{cx + 170} {cy - 170} L{cx - 170} {cy + 170}' stroke='#e62117' stroke-width='38' stroke-linecap='round'/></g>")
    s.append("</g>")
    return "".join(s)


def comparacion(cx, cy, k, t):
    """Flecha enorme (gravedad) frente a una flechita casi invisible (efecto del giro de la Tierra) bajo una lupa."""
    if k <= 0:
        return ""
    alto = 420 * ease(k)
    s = [f"<g opacity='{min(1, k * 2):.2f}'>",
         f"<rect x='{cx - 120}' y='{cy - 250}' width='330' height='520' rx='30' fill='#ffffff' fill-opacity='0.85' stroke='{INK}' stroke-width='7'/>",
         f"<rect x='{cx - 60}' y='{cy - 210}' width='60' height='{alto:.0f}' fill='#e2574c' stroke='{INK}' stroke-width='7'/>",
         f"<path d='M{cx - 100} {cy - 210 + alto:.0f} L{cx + 40} {cy - 210 + alto:.0f} L{cx - 30} {cy - 120 + alto:.0f} Z' fill='#e2574c' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>",
         f"<circle cx='{cx + 120}' cy='{cy - 30}' r='3' fill='#3a8dff'/>",
         f"<circle cx='{cx + 120}' cy='{cy - 30}' r='{54 + 4 * math.sin(t * 4):.0f}' fill='#dff6ff' fill-opacity='0.4' stroke='{INK}' stroke-width='9'/>",
         f"<line x1='{cx + 158}' y1='{cy + 8}' x2='{cx + 195}' y2='{cy + 55}' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>",
         f"<line x1='{cx + 158}' y1='{cy + 8}' x2='{cx + 195}' y2='{cy + 55}' stroke='#8a5a34' stroke-width='9' stroke-linecap='round'/>",
         "</g>"]
    return "".join(s)


def esc_lavabo(t, dur, m):
    t_tap = pos(F3, m, dur, 0, "y el agua")
    t_cambia = pos(F3, m, dur, 5, "y otro día")
    t_mito = m[2]
    # velocidad de giro: arranca al quitar el tapón; en la frase 5 se frena y cambia de sentido
    v1 = 1.8 * seg(t, t_tap - 0.3, t_tap + 1.0)
    giro = v1 * t
    sentido = 1
    if t > t_cambia - 0.8:
        k = seg(t, t_cambia - 0.8, t_cambia + 0.6)
        t0 = t_cambia - 0.8
        base = 1.8 * t0
        vv = 1.8 * (1 - 2 * k)
        giro = base + 1.8 * (t - t0) * (1 - k) - 1.8 * (t - t0) * k
        sentido = 1 if vv >= 0 else -1
    nivel = 1 - 0.45 * seg(t, t_tap, dur)
    s = [lavabo(t, giro, nivel, sentido)]
    # flechas de giro alrededor del desagüe
    if t > t_tap + 0.6:
        op = min(1, (t - t_tap - 0.6) * 2)
        sen = 1 if t < t_cambia - 0.1 else -1
        a0 = (math.degrees(giro) * 0.5) % 360
        s.append(f"<g opacity='{op:.2f}'>" + flecha_giro(LX, LY + 6, 150, sen, a0, ry=100) + flecha_giro(LX, LY + 6, 150, sen, a0 + 180, ry=100) + "</g>")
    # mito: globo con dos giros y la cruz roja
    ap = seg(t, m[1] - 0.2, m[1] + 0.6) * (1 - seg(t, m[3] + 0.2, m[3] + 0.8))
    s.append(globo_mito(300, 560, t, ap, seg(t, t_mito, t_mito + 0.4)))
    s.append(destellos(300, 560, seg(t, t_mito, t_mito + 1.0), 12, 260, "#ffffff"))
    s.append(comparacion(1660, 590, seg(t, m[3] + 0.3, m[3] + 1.8) * (1 - seg(t, m[4] - 0.2, m[4] + 0.4)), t))
    # Plieguito: saca el tapón al principio y en la frase 5 remueve el agua al revés
    if t < m[1]:
        k = seg(t, 0.2, t_tap)
        px, py = lerp(1300, LX + 150, k) + 40 * seg(t, t_tap, t_tap + 1.2), lerp(220, LY - 120, k) - 220 * seg(t, t_tap, m[1])
        cad_x, cad_y = px - 40, py + 40
        tapx, tapy = lerp(LX, cad_x, seg(t, t_tap - 0.2, t_tap + 0.4)), lerp(LY + 6, cad_y + 70, seg(t, t_tap - 0.2, t_tap + 0.4))
        s.append(f"<path d='M{cad_x:.0f} {cad_y:.0f} L{tapx:.0f} {tapy:.0f}' stroke='#8a8f96' stroke-width='8' stroke-dasharray='10 6'/>")
        s.append(f"<circle cx='{tapx:.0f}' cy='{tapy:.0f}' r='34' fill='#2b2b33' stroke='{INK}' stroke-width='6'/><circle cx='{tapx:.0f}' cy='{tapy:.0f}' r='9' fill='#c9ced6'/>")
        s.append(plieguito(px, py, 0.6, t, ang=-10))
    elif t < m[4]:
        s.append(plieguito(1450 + 30 * math.sin(t), 270 + 20 * math.sin(t * 1.5), 0.55, t, ang=-6,
                           sorpresa=seg(t, t_mito, t_mito + 0.2) * (1 - seg(t, t_mito + 1.4, t_mito + 1.8))).replace("scale(0.550)", "scale(-0.550,0.550)"))
    else:
        k = seg(t, t_cambia - 1.4, t_cambia + 0.8)
        a = math.pi * 2 * k
        px = LX + 260 * math.cos(-a - 1.0) if 0 < k < 1 else (1450 if k == 0 else 1400)
        py = LY - 30 + 160 * math.sin(-a - 1.0) if 0 < k < 1 else (300 if k == 0 else 280)
        s.append(plieguito(px, py, 0.55, t, ang=-20 if 0 < k < 1 else -6, estela=0.6 if 0 < k < 1 else 0, alegre=seg(t, t_cambia + 0.8, t_cambia + 1.2)))
    return "".join(s)


# ================= capítulo 4: tormenta =================
F4 = ["Cuarta parada: la ventana. Fuera ha empezado una tormenta.",
      "¡Un relámpago! Su luz nos llega casi al instante.",
      "Pero el sonido del trueno va mucho más despacio: tarda unos tres segundos en recorrer cada kilómetro.",
      "Cuenta los segundos entre el relámpago y el trueno, y divide entre tres: ¡sabrás a cuántos kilómetros ha caído!",
      "¡Otro! Uno, dos, tres, cuatro, cinco, seis… ¡Bum! Seis segundos: unos dos kilómetros.",
      "Pero espera… la última parada es la más alucinante."]

VX0, VY0, VX1, VY1 = 470, 230, 1450, 790
BOLT = (1220, 330, 1150, 640)


def rayo_cielo(x0, y0, x1, y1, semilla):
    r = np.random.default_rng(semilla)
    pts = [(x0, y0)]
    for i in range(1, 7):
        u = i / 7
        pts.append((lerp(x0, x1, u) + r.uniform(-45, 45), lerp(y0, y1, u)))
    pts.append((x1, y1))
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    rama = f"M{pts[3][0]:.0f} {pts[3][1]:.0f} l60 50 l-10 40 l50 40"
    return (f"<path d='{d}' fill='none' stroke='#fff6a8' stroke-width='40' stroke-linejoin='round' opacity='0.45'/>"
            f"<path d='{d} {rama}' fill='none' stroke='{INK}' stroke-width='22' stroke-linejoin='round' stroke-linecap='round'/>"
            f"<path d='{d} {rama}' fill='none' stroke='#fffbe0' stroke-width='12' stroke-linejoin='round' stroke-linecap='round'/>")


def esc_tormenta(t, dur, m):
    t_r1 = m[1] + 0.1
    t_r2 = m[4] + 0.1
    t_cuenta = pos(F4, m, dur, 4, "Uno")
    t_bum = pos(F4, m, dur, 4, "¡Bum!")
    paso = (t_bum - t_cuenta) / 6.2
    noche = seg(t, m[5] + 0.5, dur - 0.3)
    flash = 0.0
    for tr in (t_r1, t_r2):
        if 0 < t - tr < 0.6:
            flash = max(flash, (1 - (t - tr) / 0.6) * (0.5 + 0.5 * (((t - tr) * 20) % 2 < 1)))
    tiembla = math.exp(-max(0, t - t_bum) * 4) * (t > t_bum)
    sx = 10 * math.sin(t * 70) * tiembla
    s = []
    # exterior (dentro de la ventana)
    s.append(f"<defs><clipPath id='vent'><rect x='{VX0}' y='{VY0}' width='{VX1 - VX0}' height='{VY1 - VY0}'/></clipPath>"
             f"<linearGradient id='tor' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix(mix('#2b3550', '#0b1230', noche), '#d8e4ff', flash)}'/>"
             f"<stop offset='1' stop-color='{mix(mix('#56627f', '#1d2a55', noche), '#ffffff', flash)}'/></linearGradient></defs>")
    s.append(f"<g clip-path='url(#vent)'><rect x='{VX0}' y='{VY0}' width='{VX1 - VX0}' height='{VY1 - VY0}' fill='url(#tor)'/>")
    if noche > 0:
        s.append(f"<g opacity='{noche:.2f}'>{estrellas(t, 0.8, 700)}{luna(1180, 400, 75)}</g>")
    s.append(f"<path d='M{VX0} 640 Q700 560 900 620 T1300 600 T1500 630 L1500 800 L{VX0} 800 Z' fill='{mix('#2f4a3a', '#16241e', noche)}' stroke='{INK}' stroke-width='6'/>")
    for i, (hx, hw, hh) in enumerate(((560, 70, 90), (660, 90, 130), (790, 60, 80), (1300, 80, 110), (1380, 60, 70))):
        s.append(f"<rect x='{hx}' y='{700 - hh}' width='{hw}' height='{hh + 100}' fill='{mix('#4a4f66', '#2a2f44', noche)}' stroke='{INK}' stroke-width='5'/>")
        for wy in range(700 - hh + 18, 700, 34):
            s.append(f"<rect x='{hx + 14}' y='{wy}' width='16' height='16' fill='#ffd86b' opacity='{0.6 + 0.4 * ((i + wy) % 3 == 0):.2f}'/>")
    nub = 1 - noche
    for i, (cx, cy, sc) in enumerate(((620, 300, 1.4), (980, 270, 1.6), (1320, 310, 1.3))):
        dx = 25 * math.sin(t * 0.3 + i)
        s.append(f"<g transform='translate({cx + dx:.0f},{cy}) scale({sc})' opacity='{nub:.2f}'>"
                 f"<path d='M-120 30 Q-120 -20 -60 -20 Q-40 -70 20 -60 Q80 -80 110 -20 Q160 -10 150 30 Z' fill='{mix('#3d465e', '#8a93ad', flash)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    for tr, sem in ((t_r1, 3), (t_r2, 8)):
        if 0 < t - tr < 0.45:
            s.append(rayo_cielo(*BOLT, sem))
    if nub > 0.05:
        for x, y, v in LLUVIA:
            yy = VY0 + ((y + t * 1.6 * v) % 1) * (VY1 - VY0)
            xx = VX0 + x * (VX1 - VX0)
            s.append(f"<line x1='{xx:.0f}' y1='{yy:.0f}' x2='{xx - 12:.0f}' y2='{yy + 40:.0f}' stroke='#bfe0ff' stroke-width='4' opacity='{0.6 * nub:.2f}'/>")
    # ondas de sonido que avanzan despacio desde donde cae el rayo
    for tr in (t_r1, t_r2):
        lim = t_bum if tr == t_r2 else m[2] + 4.5
        if tr < t < lim + 0.6:
            for j in range(4):
                rr = (t - tr) * 110 - j * 50
                if rr > 0:
                    s.append(f"<circle cx='{BOLT[2]}' cy='{BOLT[3]}' r='{rr:.0f}' fill='none' stroke='#ffd23f' stroke-width='10' "
                             f"stroke-dasharray='30 18' opacity='{0.8 * (1 - seg(t, lim, lim + 0.6)):.2f}'/>")
    if t_bum < t < t_bum + 1.2:
        for j in range(4):
            rr = 200 + (t - t_bum) * 900 - j * 120
            if rr > 0:
                s.append(f"<circle cx='{BOLT[2]}' cy='{BOLT[3]}' r='{rr:.0f}' fill='none' stroke='#ffffff' stroke-width='16' opacity='{1 - (t - t_bum) / 1.2:.2f}'/>")
    s.append("</g>")
    # marco y cristal
    s.append(f"<rect x='{VX0}' y='{VY0}' width='{VX1 - VX0}' height='{VY1 - VY0}' fill='#cfe8ff' opacity='0.08'/>")
    ventana = (f"<rect x='{VX0 - 26}' y='{VY0 - 26}' width='{VX1 - VX0 + 52}' height='{VY1 - VY0 + 52}' fill='none' stroke='#ffffff' stroke-width='40'/>"
               f"<rect x='{VX0 - 46}' y='{VY0 - 46}' width='{VX1 - VX0 + 92}' height='{VY1 - VY0 + 92}' fill='none' stroke='{INK}' stroke-width='{LW}'/>"
               f"<rect x='{VX0 - 6}' y='{VY0 - 6}' width='{VX1 - VX0 + 12}' height='{VY1 - VY0 + 12}' fill='none' stroke='{INK}' stroke-width='{LW}'/>"
               f"<line x1='{(VX0 + VX1) / 2}' y1='{VY0}' x2='{(VX0 + VX1) / 2}' y2='{VY1}' stroke='#ffffff' stroke-width='24'/>"
               f"<line x1='{VX0}' y1='{(VY0 + VY1) / 2}' x2='{VX1}' y2='{(VY0 + VY1) / 2}' stroke='#ffffff' stroke-width='24'/>"
               f"<path d='M{(VX0 + VX1) / 2 - 12} {VY0} l0 {VY1 - VY0} M{(VX0 + VX1) / 2 + 12} {VY0} l0 {VY1 - VY0}' stroke='{INK}' stroke-width='5'/>"
               f"<path d='M{VX0} {(VY0 + VY1) / 2 - 12} l{VX1 - VX0} 0 M{VX0} {(VY0 + VY1) / 2 + 12} l{VX1 - VX0} 0' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<g transform='translate({sx:.1f},0)'>{ventana}</g>")
    # pared con papel pintado, cortinas, alféizar y maceta
    pared = mix("#f2d9b3", "#5a5470", noche * 0.7)
    pr = [f"<path d='M0 0 L{W} 0 L{W} {H} L0 {H} Z M{VX0 - 46} {VY0 - 46} L{VX0 - 46} {VY1 + 46} L{VX1 + 46} {VY1 + 46} L{VX1 + 46} {VY0 - 46} Z' fill='{pared}' fill-rule='evenodd'/>"]
    for x in range(30, W, 140):
        if not (VX0 - 60 < x < VX1 + 60):
            pr.append(f"<path d='M{x} 80 l14 24 l-14 24 l-14 -24 Z M{x} 520 l14 24 l-14 24 l-14 -24 Z M{x} 300 l14 24 l-14 24 l-14 -24 Z' fill='{mix(pared, '#c0392b', 0.25)}'/>")
    s += pr
    on = 12 * math.sin(t * 2) + 20 * tiembla * math.sin(t * 40)
    for lado in (-1, 1):
        xb = VX0 - 80 if lado < 0 else VX1 + 80
        s.append(f"<path d='M{xb - 120 * (lado < 0)} 160 L{xb + 120 * (lado > 0)} 160 L{xb + (120 if lado > 0 else 0) + on:.0f} 900 Q{xb - 20:.0f} 930 {xb - (120 if lado < 0 else 0) - 10:.0f} 900 Z' "
                 f"fill='#e2574c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        for k in range(3):
            xx = xb - 120 * (lado < 0) + 30 + k * 35
            s.append(f"<path d='M{xx} 170 L{xx + on * 0.6:.0f} 890' stroke='#c0392b' stroke-width='8'/>")
    s.append(f"<rect x='{VX0 - 640}' y='140' width='{VX1 - VX0 + 1280}' height='26' rx='13' fill='#8a5a34' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='{VX0 - 90}' y='{VY1 + 46}' width='{VX1 - VX0 + 180}' height='40' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M1250 {VY1 + 46} l-20 -90 l120 0 l-20 90 Z' fill='#e8a25c' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for i, a in enumerate((-40, -10, 20, 45)):
        s.append(f"<ellipse cx='{1290 + 40 * math.sin(math.radians(a)):.0f}' cy='{VY1 - 90 - 40 * math.cos(math.radians(a)):.0f}' rx='22' ry='50' fill='#4fae4a' stroke='{INK}' stroke-width='5' transform='rotate({a} {1290 + 40 * math.sin(math.radians(a)):.0f} {VY1 - 90 - 40 * math.cos(math.radians(a)):.0f})'/>")
    # contador de segundos (seis círculos que se encienden)
    if t_cuenta - 0.4 < t < m[5] + 0.3:
        op = seg(t, t_cuenta - 0.4, t_cuenta) * (1 - seg(t, m[5] - 0.2, m[5] + 0.3))
        for i in range(6):
            on_ = t > t_cuenta + i * paso
            e = rebote(t, t_cuenta + i * paso, 0.35) if on_ else 1
            x = 690 + i * 110
            s.append(f"<g transform='translate({x},420) scale({max(0.01, e):.2f})' opacity='{op:.2f}'>"
                     f"<circle r='40' fill='{'#ffd23f' if on_ else '#ffffff'}' stroke='{INK}' stroke-width='8'/>"
                     + "".join(f"<circle cx='{-12 + 12 * (j % 3)}' cy='{-9 + 18 * (j // 3)}' r='6' fill='{INK}'/>" for j in range(i + 1)) + "</g>")
    # destello de luz que llega al instante (frase 1)
    sorp = max(seg(t, t_r1, t_r1 + 0.15) * (1 - seg(t, t_r1 + 1.2, t_r1 + 1.6)), seg(t, t_bum, t_bum + 0.15) * (1 - seg(t, t_bum + 1.4, t_bum + 1.8)))
    px = lerp(-200, 330, seg(t, 0, 2.0)) + 15 * math.sin(t * 0.8)
    py = 560 + 18 * math.sin(t * 1.5) - 70 * tiembla
    s.append(plieguito(px, py, 0.62, t, ang=-6 + 12 * tiembla * math.sin(t * 30), sorpresa=sorp))
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.35 * flash:.2f}'/>")
    return "".join(s)


# ================= capítulo 5: papel hasta la Luna =================
F5 = ["Última parada: el escritorio, ya de noche. Plieguito se despliega y vuelve a ser una hoja.",
      "Una hoja mide una décima de milímetro de grosor. Si la doblas por la mitad, mide el doble.",
      "Dóblala otra vez, y otra… ¡cada doblez duplica el grosor!",
      "Con diez dobleces sería gruesa como un libro. Con veinte, alta como un edificio de treinta pisos.",
      "Con treinta, llegaría al espacio… ¡y con solo cuarenta y dos dobleces llegaría hasta la Luna!",
      "En la vida real, el récord es de doce dobleces, con una tira de papel de más de un kilómetro."]


def habitacion_noche(t):
    s = [f"<rect width='{W}' height='{H}' fill='#2c3e6b'/>"]
    for x in range(0, W, 160):
        s.append(f"<rect x='{x}' y='0' width='70' height='720' fill='#33477a'/>")
    s.append(f"<rect x='180' y='230' width='420' height='330' fill='#0b1230' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<g><clipPath id='vn'><rect x='180' y='230' width='420' height='330'/></clipPath><g clip-path='url(#vn)'>{estrellas(t, 0.9, 600)}{luna(470, 340, 60)}</g></g>")
    s.append(f"<path d='M390 230 L390 560 M180 395 L600 395' stroke='#e8e2d0' stroke-width='16'/><rect x='180' y='230' width='420' height='330' fill='none' stroke='#e8e2d0' stroke-width='14'/>")
    s.append(f"<rect x='170' y='220' width='440' height='350' fill='none' stroke='{INK}' stroke-width='7'/>")
    # lámpara con cono de luz
    s.append(f"<path d='M1500 380 L1280 720 L1820 720 Z' fill='#ffe9a8' opacity='0.18'/>")
    s.append(f"<path d='M1640 720 l0 -30 l-70 -200 l-60 30' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M1450 380 l100 -60 l40 70 l-100 60 Z' fill='#ffd23f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<ellipse cx='1640' cy='722' rx='70' ry='14' fill='#5a5470' stroke='{INK}' stroke-width='6'/>")
    # mesa
    s.append(f"<rect x='-10' y='720' width='{W + 20}' height='60' fill='#b07a45' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-10' y='780' width='{W + 20}' height='310' fill='#24345c'/>")
    s.append(f"<path d='M120 780 l0 300 M1800 780 l0 300' stroke='{INK}' stroke-width='40'/><path d='M120 780 l0 300 M1800 780 l0 300' stroke='#8a5a34' stroke-width='26'/>")
    # bote de lápices
    s.append(f"<rect x='1260' y='600' width='90' height='120' rx='10' fill='#5aa0e6' stroke='{INK}' stroke-width='7'/>")
    for i, c in enumerate(("#e2574c", "#ffd23f", "#6cc24a")):
        s.append(f"<path d='M{1278 + i * 24} 600 l{-10 + i * 10} -90 l10 -20 l10 20 Z' fill='{c}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    return "".join(s)


def doblando(t, f_tiempos, cx, cy):
    """Hoja con cara que se dobla por la mitad en cada instante de f_tiempos (alternando vertical/horizontal)."""
    w, h = 420.0, 540.0
    capas = 1
    for i, tf in enumerate(f_tiempos):
        k = seg(t, tf, tf + 0.7)
        if k <= 0:
            break
        if k < 1:
            # mitad que gira sobre la otra
            vertical = i % 2 == 0
            c = math.cos(math.pi * k)
            s = [hoja_cara(cx - (w / 4 if vertical else 0), cy + (h / 4 if not vertical else 0), w / 2 if vertical else w, h if vertical else h / 2, t, capas)]
            if vertical:
                ww = w / 2 * abs(c)
                x0 = cx if c >= 0 else cx - ww
                s.append(f"<rect x='{x0:.0f}' y='{cy - h / 2:.0f}' width='{ww:.0f}' height='{h:.0f}' fill='{'#fffdf6' if c >= 0 else '#e8e2d0'}' stroke='{INK}' stroke-width='{LW}'/>")
            else:
                hh = h / 2 * abs(c)
                y0 = cy if c < 0 else cy - hh
                y0 = cy - hh if c >= 0 else cy
                s.append(f"<rect x='{cx - w / 2:.0f}' y='{(cy - hh) if c >= 0 else cy:.0f}' width='{w:.0f}' height='{hh:.0f}' fill='{'#fffdf6' if c >= 0 else '#e8e2d0'}' stroke='{INK}' stroke-width='{LW}'/>")
            return "".join(s)
        capas *= 2
        if i % 2 == 0:
            w /= 2
        else:
            h /= 2
    return hoja_cara(cx, cy, w, h, t, capas)


def torre(x, base, alto, ancho, t, ojos=True):
    s = [f"<rect x='{x - ancho / 2:.0f}' y='{base - alto:.0f}' width='{ancho:.0f}' height='{alto:.0f}' fill='#fffdf6' stroke='{INK}' stroke-width='{LW}'/>"]
    paso = max(6.0, min(18.0, alto / 20))
    yy = base - paso
    while yy > base - alto + 3:
        s.append(f"<line x1='{x - ancho / 2 + 5:.0f}' y1='{yy:.0f}' x2='{x + ancho / 2 - 5:.0f}' y2='{yy:.0f}' stroke='#9fd0f0' stroke-width='3'/>")
        yy -= paso
    if ojos and alto > 50:
        parp = 0.12 if (t % 3.4) < 0.13 else 1.0
        r = ancho * 0.12
        for ex in (-1, 1):
            s.append(f"<g transform='translate({x + ex * r * 1.6:.0f},{base - alto + r * 2.2:.0f}) scale(1,{parp})'><circle r='{r:.1f}' fill='#fff' stroke='{INK}' stroke-width='4'/>"
                     f"<circle cx='{r * 0.2:.1f}' r='{r * 0.5:.1f}' fill='{INK}'/></g>")
    return "".join(s)


def ciudad(t, alto_torre):
    s = [cielo("#0b1230", "#2c3e6b", "cdn"), estrellas(t, 0.8, 600), luna(1650, 250, 70)]
    for i, (bx, bw, bh, c) in enumerate(((60, 160, 300, "#4a4f66"), (240, 140, 420, "#3d4258"), (1180, 170, 360, "#4a4f66"), (1400, 150, 250, "#3d4258"), (1580, 200, 460, "#454a60"), (1800, 140, 320, "#3d4258"))):
        s.append(f"<rect x='{bx}' y='{900 - bh}' width='{bw}' height='{bh}' fill='{c}' stroke='{INK}' stroke-width='6'/>")
        for wy in range(900 - bh + 20, 890, 40):
            for wx in range(bx + 18, bx + bw - 20, 40):
                if (wx * 7 + wy * 3 + i) % 5:
                    s.append(f"<rect x='{wx}' y='{wy}' width='18' height='18' fill='#ffd86b' opacity='0.85'/>")
    # edificio de 30 pisos junto a la torre de papel
    bx, bw, bh = 520, 190, 600
    s.append(f"<rect x='{bx}' y='{900 - bh}' width='{bw}' height='{bh}' fill='#6b7ba6' stroke='{INK}' stroke-width='{LW}'/>")
    for p in range(30):
        y = 900 - bh + 8 + p * 19.6
        for j in range(4):
            s.append(f"<rect x='{bx + 16 + j * 43}' y='{y:.0f}' width='26' height='11' fill='{'#ffd86b' if (p + j) % 3 else '#2c3e6b'}'/>")
    s.append(f"<rect x='{bx + 85}' y='{900 - bh - 50}' width='8' height='50' fill='{INK}'/><circle cx='{bx + 89}' cy='{900 - bh - 52}' r='9' fill='#e62117' opacity='{0.5 + 0.5 * math.sin(t * 5):.2f}'/>")
    s.append(torre(900, 900, alto_torre, 130, t))
    s.append(f"<rect x='-10' y='900' width='{W + 20}' height='190' fill='#2a2f44' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 990 L{W} 990' stroke='#ffd23f' stroke-width='10' stroke-dasharray='60 40'/>")
    return "".join(s)


def al_espacio(t, k):
    """La torre sube desde la Tierra (curvada abajo), atraviesa las nubes y sale al espacio."""
    s = [cielo("#030616", "#1b3f8f", "ae"), estrellas(t, 0.9, 520)]
    s.append(f"<defs><linearGradient id='atm' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#4fb2ff' stop-opacity='0'/>"
             f"<stop offset='1' stop-color='#8fd3ff'/></linearGradient></defs>")
    s.append(f"<ellipse cx='960' cy='2350' rx='2100' ry='1650' fill='url(#atm)'/>")
    s.append(f"<ellipse cx='960' cy='2350' rx='1900' ry='1500' fill='#2f86d6' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M300 900 q120 -40 260 -10 q60 40 -40 70 q-120 20 -220 -60 Z M1300 880 q160 -30 300 10 q40 50 -80 60 q-160 0 -220 -70 Z' fill='#5cbf4a' stroke='{INK}' stroke-width='6'/>")
    alto = lerp(60, 760, ease(k))
    s.append(torre(960, 870, alto, 70, t, ojos=False))
    for i, (cx, cy) in enumerate(((760, 720), (1180, 690), (980, 760))):
        dx = (t * 40 + i * 300) % 900 - 450
        s.append(f"<path d='M{cx + dx - 90:.0f} {cy} q10 -40 60 -30 q30 -40 80 -10 q50 -10 50 40 Z' fill='#ffffff' stroke='{INK}' stroke-width='5' opacity='0.95'/>")
    s.append(f"<path d='M0 420 Q960 340 1920 420' fill='none' stroke='#ffffff' stroke-width='5' stroke-dasharray='18 14' opacity='0.6'/>")
    s.append(plieguito(1080, 870 - alto + 30 + 10 * math.sin(t * 2), 0.45, t, ang=-60, estela=0.8))
    return "".join(s)


def esc_luna(t, dur, m):
    t_abre = m[0] + 3.0
    folds = [pos(F5, m, dur, 1, "Si la doblas") + 0.3, m[2] + 0.1, pos(F5, m, dur, 2, "y otra") + 0.1, pos(F5, m, dur, 2, "¡cada") + 0.2]
    t_libro = m[3]
    t_edif = pos(F5, m, dur, 3, "Con veinte")
    t_esp = m[4]
    t_luna = pos(F5, m, dur, 4, "¡y con solo")
    t_toca = pos(F5, m, dur, 4, "Luna") + 0.3
    if t < t_libro + 0.25:
        s = [habitacion_noche(t)]
        if t < t_abre:
            llega = seg(t, 0, 2.2)
            px, py = lerp(2100, 960, llega), lerp(300, 450, llega) + 12 * math.sin(t * 2)
            op = 1 - seg(t, t_abre - 0.5, t_abre)
            s.append(plieguito(px, py, 0.9, t, ang=-6, op=op))
            if t > t_abre - 0.5:
                s.append(hoja_cara(960, 450, 420 * seg(t, t_abre - 0.5, t_abre), 540 * seg(t, t_abre - 0.5, t_abre), t, op=1 - op))
        else:
            s.append(doblando(t, folds, 960, 450))
            for tf in folds:
                s.append(destellos(960, 450, seg(t, tf + 0.6, tf + 1.4), 10, 280))
        if t > t_libro - 0.25:
            s.append(f"<rect width='{W}' height='{H}' fill='#0b1230' opacity='{seg(t, t_libro - 0.25, t_libro + 0.25):.2f}'/>")
        return "".join(s)
    if t < t_edif + 0.25:
        s = [habitacion_noche(t)]
        k = seg(t, t_libro + 0.2, t_libro + 2.0)
        s.append(f"<rect x='1000' y='560' width='70' height='160' fill='#c0392b' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<rect x='1012' y='575' width='46' height='130' fill='none' stroke='#ffd23f' stroke-width='5'/>")
        s.append(torre(860, 720, lerp(8, 160, k), 190, t))
        if t < t_libro + 0.25:
            s.append(f"<rect width='{W}' height='{H}' fill='#0b1230' opacity='{1 - seg(t, t_libro - 0.25, t_libro + 0.25):.2f}'/>")
        if t > t_edif - 0.25:
            s.append(f"<rect width='{W}' height='{H}' fill='#0b1230' opacity='{seg(t, t_edif - 0.25, t_edif + 0.25):.2f}'/>")
        return "".join(s)
    if t < t_esp + 0.25:
        k = seg(t, t_edif + 0.2, t_edif + 2.6)
        s = [ciudad(t, lerp(40, 600, k))]
        if k >= 1:
            s.append(destellos(900, 300, seg(t, t_edif + 2.6, t_edif + 3.6), 10, 160))
        if t < t_edif + 0.25:
            s.append(f"<rect width='{W}' height='{H}' fill='#0b1230' opacity='{1 - seg(t, t_edif - 0.25, t_edif + 0.25):.2f}'/>")
        if t > t_esp - 0.25:
            s.append(f"<rect width='{W}' height='{H}' fill='#0b1230' opacity='{seg(t, t_esp - 0.25, t_esp + 0.25):.2f}'/>")
        return "".join(s)
    if t < t_luna + 0.25:
        s = [al_espacio(t, seg(t, t_esp + 0.2, t_luna - 0.2))]
        if t < t_esp + 0.25:
            s.append(f"<rect width='{W}' height='{H}' fill='#0b1230' opacity='{1 - seg(t, t_esp - 0.25, t_esp + 0.25):.2f}'/>")
        if t > t_luna - 0.25:
            s.append(f"<rect width='{W}' height='{H}' fill='#030616' opacity='{seg(t, t_luna - 0.25, t_luna + 0.25):.2f}'/>")
        return "".join(s)
    k = lerp(0.02, 1.0, seg(t, t_luna + 0.1, t_toca))
    s = [espacio(t, k, plieg=t < m[5] + 0.5, idp="c")]
    s.append(destellos(1470, 460, seg(t, t_toca, t_toca + 1.4), 14, 280))
    s.append(destellos(1470, 460, seg(t, t_toca + 0.4, t_toca + 1.8), 10, 180, "#ffffff"))
    if t < t_luna + 0.25:
        s.append(f"<rect width='{W}' height='{H}' fill='#030616' opacity='{1 - seg(t, t_luna - 0.25, t_luna + 0.25):.2f}'/>")
    if t > m[5] + 0.5:
        k2 = seg(t, m[5] + 0.5, m[5] + 3.0)
        a = k2 * math.pi * 1.6
        s.append(plieguito(1580 + 260 * math.cos(a + 2.4), 380 + 200 * math.sin(a + 2.4), 0.6, t, ang=-10, estela=0.7, alegre=1))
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
    atar = seg(t, 0, 4)
    s = ["<defs><linearGradient id='atar' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{mix('#7fd3ff', '#ff8a6b', atar)}'/><stop offset='1' stop-color='{mix('#e3f7ff', '#ffe0a8', atar)}'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#atar)'/>",
         f"<circle cx='1730' cy='{lerp(260, 660, atar):.0f}' r='110' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>"]
    s.append(f"<path d='M-20 700 Q400 620 900 690 Q1400 620 1940 690 L1940 1090 L-20 1090 Z' fill='#6cc24a' stroke='{INK}' stroke-width='{LW}'/>")
    # casita con las ventanas encendidas
    hx, hy = 180, 760
    s.append(f"<rect x='{hx}' y='{hy - 260}' width='420' height='260' fill='#f6d7a7' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M{hx - 40} {hy - 250} L{hx + 210} {hy - 430} L{hx + 460} {hy - 250} Z' fill='#e2574c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for wx, wy in ((hx + 40, hy - 210), (hx + 280, hy - 210)):
        s.append(f"<rect x='{wx}' y='{wy}' width='100' height='90' fill='{mix('#bfe3f0', '#ffd86b', atar)}' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M{wx + 50} {wy} l0 90 M{wx} {wy + 45} l100 0' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='{hx + 170}' y='{hy - 130}' width='80' height='130' fill='#a0522d' stroke='{INK}' stroke-width='7'/><circle cx='{hx + 232}' cy='{hy - 65}' r='7' fill='#ffd23f' stroke='{INK}' stroke-width='3'/>")
    # Plieguito da vueltas de alegría
    a = t * 1.3
    px, py = 470 + 170 * math.cos(a), 420 + 90 * math.sin(a)
    s.append(plieguito(px, py, 0.7, t, ang=-25 * math.sin(a), estela=0.6, guino=(m[3] + 0.4 < t < m[3] + 0.8), alegre=1).replace(
        "scale(0.700)", "scale(-0.700,0.700)" if math.sin(a) > 0 else "scale(0.700)"))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,460) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='460' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, 460, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, 460, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(1000, 475, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, 480, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1180, 460, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Una hoja de papel hasta la Luna?", "escena": esc_intro, "susc": 3,
     "frases": ["Esta hoja de papel podría llegar hasta la Luna… sin cohetes y sin magia.",
                "Hoy recorremos una casa con Plieguito, nuestro avioncito de papel, para descubrir su física secreta.",
                "Y al final, verás cómo una hoja toca la Luna.",
                "¡Suscríbete, y a volar!"], "extra": -0.4},
    {"titulo": "1. El espagueti que no se parte en dos", "escena": esc_espagueti, "tarjeta": "CAPÍTULO 1 · EL ESPAGUETI REBELDE",
     "frases": F1, "grandes": {2: "¡3 TROZOS!", 5: "¡EN 2!"}},
    {"titulo": "2. El chispazo de la puerta", "escena": esc_chispa, "tarjeta": "CAPÍTULO 2 · EL CHISPAZO",
     "frases": F2, "grandes": {3: "20.000 V"}},
    {"titulo": "3. El remolino del lavabo", "escena": esc_lavabo, "tarjeta": "CAPÍTULO 3 · EL REMOLINO",
     "frases": F3, "grandes": {2: "¡MITO!"}},
    {"titulo": "4. A qué distancia cae el rayo", "escena": esc_tormenta, "tarjeta": "CAPÍTULO 4 · CUENTA HASTA EL TRUENO",
     "frases": F4, "grandes": {2: "3 s = 1 km"}},
    {"titulo": "5. Una hoja de papel hasta la Luna", "escena": esc_luna, "tarjeta": "CAPÍTULO 5 · HASTA LA LUNA",
     "frases": F5, "grandes": {1: "0,1 mm", 4: "42 DOBLECES"}, "extra": 0.8},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por la física secreta de tu casa.",
                "Si has descubierto algo nuevo, haz como Plieguito: suscríbete y activa la campanita.",
                "Cada día, una historia nueva llena de curiosidades. ¡No te pierdas ninguna!",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
