"""La tostada cae casi siempre con la mantequilla hacia abajo: al resbalar del borde de una mesa
normal (de unos 0,7 a 1,8 m) empieza a girar y solo le da tiempo a dar media vuelta antes de
llegar al suelo; con una mesa de más de 3 m daría la vuelta entera y caería boca arriba.
Fuentes: Wikipedia «Buttered toast phenomenon» (Matthews, Eur. J. Phys. 1995; Devlin 1998);
Boing Boing 29-07-2026 «Toast really does land butter-side down, and physics explains why».

Composición: cocina con pared de azulejos y ventana con nieve (arriba, tranquilo: logo y textos);
mesa de madera con plato y taza humeante en el alféizar; la tostada con cara resbala del plato, cae girando
(vista en falso 3D) y en la revelación aterriza con la mantequilla abajo: ¡plaf!, salpicón
amarillo, destello y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.2    # la tostada toca el suelo boca abajo: golpe musical
MUSICA = 2

rng = np.random.default_rng(1224)
SNOW = [(rng.uniform(150, 470), rng.uniform(0, 1), rng.uniform(3, 7), rng.uniform(0.08, 0.16), rng.uniform(0, 6.28)) for _ in range(26)]
CRUMBS = [(rng.uniform(-60, 60), rng.uniform(0, 1), rng.uniform(5, 10)) for _ in range(10)]
SPLAT = [(rng.uniform(-1, 1), rng.uniform(0.4, 1.0), rng.uniform(10, 24)) for _ in range(16)]
STARS = [(rng.uniform(0, 6.28), rng.uniform(120, 230)) for _ in range(9)]

TABLE_Y = 1250        # superficie de la mesa
EDGE_X = 600          # borde derecho de la mesa
FLOOR_Y = 1700        # empieza el suelo
LAND_X = 760
LAND_Y = 1800         # centro de la tostada al aterrizar
PHI = math.radians(28)   # la cámara mira un poco desde arriba
TH = 34               # grosor de la tostada

# silueta de la rebanada en su plano (u: izquierda-derecha, w: fondo(-)/delante(+)), con las dos
# "orejas" del pan hacia el fondo
def _silueta():
    pts = []
    for i in range(9):  # lado delantero recto
        pts.append((lerp(-150, 150, i / 8), 135))
    pts += [(155, 60), (158, -40)]
    for i in range(25):  # parte de arriba con dos bultos
        a = i / 24
        u = lerp(158, -158, a)
        w = -95 - 70 * abs(math.sin(math.pi * a * 2)) ** 0.8
        pts.append((u, w))
    pts += [(-158, -40), (-155, 60)]
    return pts
SIL = _silueta()
BUTTER = [(55 * math.cos(a) + 6 * math.sin(3 * a), 48 * math.sin(a) + 8 * math.cos(2 * a) + 10)
          for a in np.linspace(0, 2 * math.pi, 28, endpoint=False)]


PSI = math.radians(32)   # y un poco de lado, para que nunca se vea solo de canto
SC = 1.18             # tamaño de la tostada


def proj(cx, cy, th, u, w, n):
    """Punto (u, w) de la cara situada a n píxeles sobre el plano medio, girado th y proyectado."""
    u *= SC; w *= SC
    c, s = math.cos(th), math.sin(th)
    X = u * c + n * s
    Y = u * s - n * c
    Z = w
    X2 = X * math.cos(PSI) + Z * math.sin(PSI)
    Z2 = -X * math.sin(PSI) + Z * math.cos(PSI)
    return cx + X2, cy + Y * math.cos(PHI) + Z2 * math.sin(PHI)


def arriba_visible(th):
    c, s = math.cos(th), math.sin(th)
    return c * math.sin(PHI) - s * math.sin(PSI) * math.cos(PHI) > 0


def poly(pts, fill, sw=LW, extra=""):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    return f"<path d='{d}' fill='{fill}' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round' {extra}/>"


def tostada(cx, cy, th, t, cara="normal", squash=1.0):
    """Tostada en falso 3D. th = giro (0: mantequilla arriba; pi: mantequilla abajo)."""
    out = []
    vis_top = arriba_visible(th)      # ¿se ve la cara de la mantequilla?
    sgn = 1 if vis_top else -1        # cara visible: n = +TH/2 (mantequilla) o -TH/2
    near = sgn * TH / 2
    far = -near
    # canto (corteza): capas del fondo hacia delante
    for k in range(7):
        n = lerp(far, near, k / 6)
        pts = [proj(cx, cy, th, u, w, n) for u, w in SIL]
        pts = [(cx + (x - cx), cy + (y - cy) * squash) for x, y in pts]
        out.append(poly(pts, "#a8612a" if k < 6 else "#b86d2f", sw=LW if k == 0 else 0))
    face = [proj(cx, cy, th, u, w, near) for u, w in SIL]
    face = [(x, cy + (y - cy) * squash) for x, y in face]
    out.append(poly(face, "#b86d2f"))
    inner = [proj(cx, cy, th, u * 0.84, w * 0.84 + 6, near) for u, w in SIL]
    inner = [(x, cy + (y - cy) * squash) for x, y in inner]
    out.append(poly(inner, "#f2c46d" if vis_top else "#e3a04f", sw=5))
    # poros del pan
    for u, w, r in ((-70, -40, 7), (40, -70, 6), (90, 30, 8), (-30, 60, 6), (-100, 40, 5), (10, 5, 5)):
        x, y = proj(cx, cy, th, u, w, near)
        out.append(f"<ellipse cx='{x:.1f}' cy='{cy + (y - cy) * squash:.1f}' rx='{r}' ry='{r * 0.6:.1f}' fill='#d99a48'/>")
    if vis_top:
        # mantequilla derretida y el cubito
        b = [proj(cx, cy, th, u + 10, w - 40, near + 1) for u, w in BUTTER]
        out.append(poly([(x, cy + (y - cy) * squash) for x, y in b], "#ffe066", sw=6))
        for (u, w) in ((-15, -50), (30, -15)):
            x, y = proj(cx, cy, th, u, w, near + 1)
            out.append(f"<ellipse cx='{x:.1f}' cy='{cy + (y - cy) * squash:.1f}' rx='14' ry='7' fill='#fff6b8'/>")
        cube = [(-22, -22), (22, -22), (22, 22), (-22, 22)]
        for k in range(5):
            n = near + 2 + k * 6
            pts = [proj(cx, cy, th, u + 10, w - 45, n) for u, w in cube]
            out.append(poly([(x, cy + (y - cy) * squash) for x, y in pts], "#f7d046" if k < 4 else "#fff09a",
                            sw=5 if k in (0, 4) else 0))
    # cara: en la cara visible del pan, mirando siempre a la cámara
    fx, fy = proj(cx, cy, th, 0, 78, near)
    fy = cy + (fy - cy) * squash
    ang = 0
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    g = [f"<g transform='translate({fx:.1f},{fy:.1f}) rotate({ang:.1f})'>"]
    if cara == "plaf":
        for ex in (-42, 42):
            g.append(f"<path d='M{ex - 14} -16 L{ex + 14} 8 M{ex + 14} -16 L{ex - 14} 8' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
        g.append(f"<path d='M-20 30 Q0 18 20 30' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        big = 1.25 if cara == "susto" else 1.0
        for ex in (-42, 42):
            g.append(f"<ellipse cx='{ex}' cy='-4' rx='{17 * big:.1f}' ry='{21 * big * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
            if blink > 0.5:
                g.append(f"<circle cx='{ex + 3}' cy='-2' r='{9 * big:.1f}' fill='{INK}'/><circle cx='{ex + 6}' cy='-7' r='3.5' fill='#fff'/>")
        if cara == "susto":
            g.append(f"<ellipse cx='0' cy='34' rx='13' ry='16' fill='#7a2a1a' stroke='{INK}' stroke-width='6'/>")
        else:
            g.append(f"<path d='M-18 26 Q0 42 18 26' fill='#7a2a1a' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
        g.append("<ellipse cx='-66' cy='22' rx='12' ry='7' fill='#ff8a7a' opacity='0.7'/><ellipse cx='66' cy='22' rx='12' ry='7' fill='#ff8a7a' opacity='0.7'/>")
    g.append("</g>")
    out += g
    return "".join(out)


def estado(t):
    """Posición (cx, cy), giro y cara de la tostada en el segundo t."""
    if t < 2.5:   # resbala por la mesa desde el plato
        k = seg(t, 0, 2.5)
        x = lerp(240, EDGE_X - 20, k)
        return x, TABLE_Y - TH / 2 - 4 + 3 * math.sin(t * 14), 0.0, "normal"
    if t < 3.1:   # se asoma al borde y se inclina
        k = seg(t, 2.5, 3.1)
        return lerp(EDGE_X - 20, EDGE_X + 70, k), TABLE_Y - TH / 2 - 4 + 30 * k * k, math.radians(28) * k, "susto"
    if t < REVELACION:   # cae girando
        k = (t - 3.1) / (REVELACION - 3.1)
        x = lerp(EDGE_X + 70, LAND_X, k)
        y = lerp(TABLE_Y + 26, LAND_Y, k ** 1.5)
        th = math.radians(lerp(28, 180, k))
        return x, y, th, "susto"
    return LAND_X, LAND_Y, math.pi, "plaf"


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.5)
    flash = clamp(1 - (t - REVELACION) / 0.6) if t >= REVELACION else 0
    wall_top = mix("#bfe3e8", "#ffe7a3", rev); wall_low = mix("#d8f0ee", "#fff3c9", rev)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>",
         "<defs>",
         f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_top}'/><stop offset='1' stop-color='{wall_low}'/></linearGradient>",
         "<linearGradient id='night' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2c3e7a'/><stop offset='1' stop-color='#5b74c2'/></linearGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#fff8d0' stop-opacity='{0.95 * rev:.3f}'/>"
         f"<stop offset='0.5' stop-color='#ffd23f' stop-opacity='{0.55 * rev:.3f}'/><stop offset='1' stop-color='#ffb000' stop-opacity='0'/></radialGradient>",
         "</defs>",
         "<rect width='1080' height='1920' fill='url(#wall)'/>"]
    z = 1 + 0.22 * seg(t, REVELACION, REVELACION + 1.4)
    shake = 10 * math.sin(t * 70) * clamp(1 - (t - REVELACION) / 0.4) if t >= REVELACION else 0
    pan = seg(t, REVELACION, REVELACION + 1.4)
    s.append(f"<g transform='translate({LAND_X + shake - 250 * pan:.1f},{LAND_Y - 60 - 90 * pan:.1f}) scale({z:.4f}) translate({-LAND_X:.1f},{-(LAND_Y - 60):.1f})'>")
    # azulejos suaves de la pared
    for yy in range(100, FLOOR_Y, 120):
        s.append(f"<line x1='-400' y1='{yy}' x2='1500' y2='{yy}' stroke='#ffffff' stroke-width='4' opacity='0.35'/>")
    # zócalo
    s.append(f"<rect x='-400' y='{FLOOR_Y - 60}' width='1900' height='60' fill='{mix('#7fb7b2', '#e9b85a', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    # ventana con nieve
    s.append(f"<rect x='130' y='780' width='360' height='330' rx='16' fill='url(#night)' stroke='{INK}' stroke-width='{LW}'/>")
    s.append("<clipPath id='win'><rect x='134' y='784' width='352' height='322' rx='14'/></clipPath>")
    s.append("<g clip-path='url(#win)'>")
    s.append("<path d='M130 1060 Q220 1020 310 1050 T490 1040 L490 1110 L130 1110 Z' fill='#f4f8ff'/>")
    for sx, sy, sr, sp, ph in SNOW:
        yy = 780 + ((sy + t * sp) % 1) * 330
        s.append(f"<circle cx='{sx + 10 * math.sin(t * 1.5 + ph):.1f}' cy='{yy:.1f}' r='{sr:.1f}' fill='#fff' opacity='0.9'/>")
    s.append("</g>")
    s.append(f"<line x1='310' y1='780' x2='310' y2='1110' stroke='{INK}' stroke-width='12'/><line x1='130' y1='945' x2='490' y2='945' stroke='{INK}' stroke-width='12'/>")
    s.append(f"<line x1='310' y1='780' x2='310' y2='1110' stroke='#f6efe2' stroke-width='5'/><line x1='130' y1='945' x2='490' y2='945' stroke='#f6efe2' stroke-width='5'/>")
    s.append(f"<rect x='110' y='1100' width='400' height='26' rx='8' fill='#f6efe2' stroke='{INK}' stroke-width='7'/>")
    # cortinas que se mecen
    sway = 10 * math.sin(t * 1.6)
    s.append(f"<path d='M118 760 Q170 900 {150 + sway:.1f} 1080 L110 1080 L110 760 Z' fill='#ff6b6b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M502 760 Q450 900 {470 - sway:.1f} 1080 L510 1080 L510 760 Z' fill='#ff6b6b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<rect x='96' y='748' width='428' height='22' rx='10' fill='#c98b4a' stroke='{INK}' stroke-width='7'/>")
    # suelo de baldosas
    s.append(f"<rect x='-400' y='{FLOOR_Y}' width='1900' height='400' fill='#f7f1e6' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(-3, 13):
        for j in range(4):
            if (i + j) % 2 == 0:
                s.append(f"<rect x='{-40 + i * 120}' y='{FLOOR_Y + j * 80}' width='120' height='80' fill='{mix('#e98a6b', '#f2a25c', rev)}'/>")
    s.append(f"<line x1='-400' y1='{FLOOR_Y}' x2='1500' y2='{FLOOR_Y}' stroke='{INK}' stroke-width='{LW}'/>")
    # mesa de madera
    for lx in (30, 500):
        s.append(f"<rect x='{lx}' y='{TABLE_Y + 40}' width='54' height='{FLOOR_Y + 40 - TABLE_Y - 40}' rx='8' fill='#a0622d' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-40' y='{TABLE_Y + 40}' width='600' height='50' fill='#a0622d' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-40' y='{TABLE_Y}' width='{EDGE_X + 40}' height='46' rx='10' fill='#d38b45' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<line x1='-20' y1='{TABLE_Y + 14}' x2='{EDGE_X - 30}' y2='{TABLE_Y + 14}' stroke='#e9aa66' stroke-width='6' stroke-linecap='round'/>")
    # medida de la altura de la mesa (tensión)
    hm = seg(t, 4.9, 5.6) * (1 - seg(t, 7.0, 7.3))
    if hm > 0.01:
        x0 = 455
        s.append(f"<g opacity='{hm:.2f}'><line x1='{x0}' y1='{TABLE_Y + 100}' x2='{x0}' y2='{FLOOR_Y - 8}' stroke='#e63946' stroke-width='9' stroke-dasharray='22 14'/>"
                 f"<path d='M{x0 - 22} {TABLE_Y + 128} L{x0} {TABLE_Y + 96} L{x0 + 22} {TABLE_Y + 128}' fill='none' stroke='#e63946' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>"
                 f"<path d='M{x0 - 22} {FLOOR_Y - 36} L{x0} {FLOOR_Y - 4} L{x0 + 22} {FLOOR_Y - 36}' fill='none' stroke='#e63946' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/></g>")
    # taza humeante en el alféizar
    s.append("<g transform='translate(250,-146)'>")
    s.append(f"<path d='M120 {TABLE_Y - 4} L110 {TABLE_Y - 130} L230 {TABLE_Y - 130} L220 {TABLE_Y - 4} Z' fill='#4cc9f0' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M228 {TABLE_Y - 110} Q285 {TABLE_Y - 100} 222 {TABLE_Y - 40}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linecap='round'/>")
    s.append(f"<ellipse cx='170' cy='{TABLE_Y - 128}' rx='58' ry='10' fill='#6b3b1f' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<circle cx='170' cy='{TABLE_Y - 70}' r='16' fill='#ffffff' opacity='0.85'/>")
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1
        sx = 140 + i * 30 + 14 * math.sin(t * 3 + i)
        s.append(f"<path d='M{sx:.1f} {TABLE_Y - 150 - ph * 110:.1f} q14 -25 0 -50 q-14 -25 0 -50' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='{0.75 * (1 - ph):.2f}'/>")
    s.append("</g>")
    # plato
    s.append(f"<ellipse cx='240' cy='{TABLE_Y - 6}' rx='140' ry='22' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<ellipse cx='240' cy='{TABLE_Y - 10}' rx='90' ry='11' fill='#e8eef4'/>")
    # halo de la revelación (detrás de la tostada)
    if rev > 0:
        s.append(f"<circle cx='{LAND_X}' cy='{LAND_Y}' r='{lerp(120, 520, rev):.0f}' fill='url(#halo)'/>")
    cx, cy, th, cara = estado(t)
    # sombra en el suelo mientras cae
    if t >= 2.5:
        k = clamp((cy - TABLE_Y) / (LAND_Y - TABLE_Y))
        s.append(f"<ellipse cx='{cx:.1f}' cy='{FLOOR_Y + 120}' rx='{lerp(60, 175, k):.0f}' ry='{lerp(10, 26, k):.0f}' fill='#000' opacity='{0.10 + 0.15 * k:.2f}'/>")
    # estelas de giro
    if 3.1 < t < REVELACION:
        for i in (1, 2):
            a0 = th - 0.35 * i
            s.append(f"<path d='M{cx + 190 * math.cos(a0 + 1.3):.1f} {cy + 190 * math.sin(a0 + 1.3):.1f} A190 190 0 0 1 {cx + 190 * math.cos(a0 + 2.1):.1f} {cy + 190 * math.sin(a0 + 2.1):.1f}' fill='none' stroke='#ffffff' stroke-width='{12 - 4 * i}' stroke-linecap='round' opacity='0.8'/>")
        # migas que caen
        for dx, ph, r in CRUMBS:
            k = ((t - 3.1) * 0.9 + ph) % 1
            s.append(f"<circle cx='{cx + dx:.1f}' cy='{cy - 40 + k * 260:.1f}' r='{r:.1f}' fill='#c97b36' stroke='{INK}' stroke-width='3' opacity='{1 - k:.2f}'/>")
    # salpicón de mantequilla al aterrizar
    if t >= REVELACION:
        k = seg(t, REVELACION, REVELACION + 0.45)
        for dx, dy, r in SPLAT:
            px = LAND_X + dx * lerp(100, 300, k)
            py = LAND_Y + 50 + dy * lerp(4, 40, k) - 30 * math.sin(math.pi * k) * dy
            s.append(f"<ellipse cx='{px:.1f}' cy='{py:.1f}' rx='{r * 1.4:.1f}' ry='{r * 0.6:.1f}' fill='#ffe066' stroke='{INK}' stroke-width='4'/>")
        s.append(f"<ellipse cx='{LAND_X}' cy='{LAND_Y + 52}' rx='{lerp(120, 210, k):.0f}' ry='{lerp(14, 28, k):.0f}' fill='#ffe066' stroke='{INK}' stroke-width='6'/>")
    squash = 1.0
    if t >= REVELACION:
        squash = 1 - 0.18 * math.sin(math.pi * clamp((t - REVELACION) / 0.3))
    s.append(tostada(cx, cy, th, t, cara, squash))
    # estrellitas de mareo tras el golpe
    if t >= REVELACION + 0.2:
        for a0, rr in STARS[:5]:
            a = a0 + t * 3
            sx = LAND_X + 150 * math.cos(a); sy = LAND_Y - 150 + 30 * math.sin(a)
            sc = rebote(t, REVELACION + 0.2, 0.4)
            s.append(f"<g transform='translate({sx:.1f},{sy:.1f}) scale({sc:.3f})'>"
                     f"<path d='M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6 Z' fill='#ffd23f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
        # rayitas de impacto
        for i in range(6):
            a = math.pi + i * math.pi / 5
            k = seg(t, REVELACION, REVELACION + 0.4)
            r1, r2 = 210 + 40 * k, 260 + 60 * k
            s.append(f"<line x1='{LAND_X + r1 * math.cos(a):.1f}' y1='{LAND_Y + 30 + r1 * math.sin(a) * 0.6:.1f}' x2='{LAND_X + r2 * math.cos(a):.1f}' y2='{LAND_Y + 30 + r2 * math.sin(a) * 0.6:.1f}' stroke='{INK}' stroke-width='9' stroke-linecap='round' opacity='{1 - seg(t, REVELACION + 0.8, REVELACION + 1.4):.2f}'/>")
    s.append("</g>")
    if flash > 0:
        s.append(f"<rect width='1080' height='1920' fill='#fff8dc' opacity='{0.55 * flash:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
