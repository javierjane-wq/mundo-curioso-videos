"""Episodio: "Viaje al mundo invisible" con Lupín, un robot explorador que se encoge (original).

Datos (verificados el 29-11-2026):
- Thiomargarita magnifica, la bacteria más grande conocida, vive en los manglares de la isla caribeña de
  Guadalupe: es un filamento blanco de más de 1 cm que puede llegar a unos 2 cm, del tamaño de una
  pestaña, más de 5.000 veces más grande que un microbio medio; se puede coger con unas pinzas
  (Volland et al., Science 2022; Natural History Museum de Londres, 23-06-2022; Berkeley Lab; NPR).
- Una taza de tierra puede contener tantas bacterias como personas hay en la Tierra (USDA Agricultural
  Research Service, «Soil Biology»); las bacterias descomponen la materia orgánica del suelo.
- Las diatomeas, algas microscópicas de una sola célula, viven dentro de una pared de sílice (vidrio)
  llamada frústula; son la clase de microalgas más abundante (Scientific American «Diatoms, or the
  trouble with life in glass houses»; Frontiers for Young Minds 2023).
- Un musgo recogido en la Antártida en noviembre de 1983 y guardado a -20 °C se descongeló en mayo de 2014,
  más de 30 años después: un tardígrado revivió y puso 19 huevos, de los que nacieron 14 crías
  (Tsujimoto et al., Cryobiology 2016; National Institute of Polar Research de Japón; ScienceDaily 2016).
- Los ácaros Demodex folliculorum, de unos 0,3 mm, viven en los poros y folículos de la cara (también en las
  pestañas) de casi todas las personas, comen el sebo de la piel y por la noche salen a buscar pareja
  (Universidad de Reading y Bangor, Molecular Biology and Evolution 2022; National Geographic).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-11-29-historia"
TITULO = "Viaje al mundo invisible"
VOZ = "em_alex"
VELOCIDAD = 0.97
MUSICA = 29

W, H = 1920, 1080
rng = np.random.default_rng(29)
PART = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5), rng.uniform(10, 30)) for _ in range(45)]
BACT = [(rng.uniform(260, 1800), rng.uniform(330, 840), rng.uniform(0, 360), rng.integers(0, 3), rng.uniform(0, 6)) for _ in range(70)]
LENTE = [(rng.uniform(-240, 240), rng.uniform(-240, 240), rng.uniform(0, 360), rng.integers(0, 3), rng.uniform(0, 6)) for _ in range(18)]
COPOS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 7), rng.uniform(15, 40)) for _ in range(50)]
ESTR = [(rng.uniform(0, W), rng.uniform(260, 600), rng.uniform(2, 4)) for _ in range(40)]
CELULAS = [(rng.uniform(0, W), rng.uniform(700, 1080), rng.uniform(70, 130)) for _ in range(26)]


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


def particulas(t, col="#ffffff", op=0.35):
    s = []
    for x, y, r, v in PART:
        yy = (y - t * v) % H
        s.append(f"<circle cx='{x + 14 * math.sin(t * 0.6 + x):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='{col}' opacity='{op:.2f}'/>")
    return "".join(s)


def lupin(x, y, s, t, ang=0.0, guino=False, luz=0.0, mira=(0, 0), brazo=0.0, susto=0.0):
    """Lupín: robot explorador redondo, verde azulado, con hélice en la cabeza, visera con dos ojos
    luminosos y una lupa en la mano."""
    parp = 0.12 if (t % 3.6) < 0.13 or guino else 1.0
    hel = abs(math.sin(t * 22))
    fl = 0.8 + 0.2 * math.sin(t * 30)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if luz > 0.01:
        g.append("<defs><linearGradient id='hazl' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#fffbd0' stop-opacity='0.8'/>"
                 "<stop offset='1' stop-color='#fffbd0' stop-opacity='0'/></linearGradient></defs>"
                 f"<path d='M180 -40 L760 -260 L760 220 Z' fill='url(#hazl)' opacity='{luz:.2f}'/>")
    # llamita del propulsor
    g.append(f"<path d='M-22 92 Q0 {150 * fl:.0f} 22 92 Z' fill='#ffd23f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
             f"<path d='M-10 94 Q0 {124 * fl:.0f} 10 94 Z' fill='#fff6c8'/>")
    g.append(f"<rect x='-34' y='78' width='68' height='22' rx='9' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>")
    # hélice
    g.append(f"<rect x='-6' y='-128' width='12' height='38' rx='4' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>"
             f"<ellipse cx='0' cy='-130' rx='{10 + 66 * hel:.0f}' ry='11' fill='#ff9f43' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='0' cy='-130' r='9' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    # brazo izquierdo (saluda)
    ba = -40 * brazo + 8 * math.sin(t * 3)
    g.append(f"<g transform='rotate({ba:.1f} -82 10)'><path d='M-82 10 Q-125 25 -140 -5' fill='none' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
             f"<path d='M-82 10 Q-125 25 -140 -5' fill='none' stroke='#2aa898' stroke-width='9' stroke-linecap='round'/>"
             f"<circle cx='-142' cy='-8' r='15' fill='#ff9f43' stroke='{INK}' stroke-width='5'/></g>")
    # cuerpo
    g.append(f"<circle r='95' fill='#36c5b2' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M-70 -52 A86 86 0 0 1 30 -86' fill='none' stroke='#8ff0e0' stroke-width='10' stroke-linecap='round'/>"
             f"<path d='M-80 40 Q0 105 80 40' fill='none' stroke='#25a291' stroke-width='12' stroke-linecap='round'/>"
             f"<circle cx='0' cy='58' r='13' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    # visera y ojos
    g.append(f"<rect x='-72' y='-62' width='144' height='78' rx='36' fill='#1f2d3d' stroke='{INK}' stroke-width='7'/>")
    for ex in (-32, 32):
        ry = 21 * (1 + 0.25 * susto)
        g.append(f"<g transform='translate({ex + mira[0]:.1f},{-24 + mira[1]:.1f}) scale(1,{parp})'>"
                 f"<ellipse rx='16' ry='{ry:.0f}' fill='#7ff6ff'/><ellipse rx='24' ry='{ry + 7:.0f}' fill='#7ff6ff' opacity='0.25'/>"
                 f"<circle cx='-5' cy='-8' r='5' fill='#fff'/></g>")
    if susto > 0.4:
        g.append(f"<ellipse cx='0' cy='32' rx='12' ry='14' fill='{INK}'/>")
    else:
        g.append(f"<path d='M-20 30 Q0 46 20 30' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='-60' cy='28' r='10' fill='#ff9aa8' opacity='0.75'/><circle cx='60' cy='28' r='10' fill='#ff9aa8' opacity='0.75'/>")
    # brazo derecho con lupa
    g.append(f"<path d='M82 10 Q120 20 140 -8' fill='none' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
             f"<path d='M82 10 Q120 20 140 -8' fill='none' stroke='#2aa898' stroke-width='9' stroke-linecap='round'/>"
             f"<path d='M140 -8 L158 -30' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M140 -8 L158 -30' stroke='#b5651d' stroke-width='8' stroke-linecap='round'/>"
             f"<circle cx='180' cy='-56' r='36' fill='#dff7ff' fill-opacity='{0.45 + 0.5 * luz:.2f}' stroke='{INK}' stroke-width='8'/>"
             f"<circle cx='180' cy='-56' r='28' fill='none' stroke='#ffd23f' stroke-width='5'/>"
             f"<path d='M164 -70 Q172 -80 186 -80' fill='none' stroke='#fff' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def bacilo(x, y, ang, s, col="#7ac943", t=0.0, fase=0.0, cara=False, flag=True):
    w = 18 * math.sin(t * 8 + fase)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if flag:
        g.append(f"<path d='M-46 0 q-18 {w:.0f} -36 0 t-36 0' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append(f"<rect x='-48' y='-20' width='96' height='40' rx='20' fill='{col}' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M-30 -8 L22 -8' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.45'/>")
    if cara:
        g.append(f"<circle cx='18' cy='0' r='5' fill='{INK}'/><circle cx='34' cy='0' r='5' fill='{INK}'/>")
    g.append("</g>")
    return "".join(g)


def coco(x, y, r, col="#ff7eb6", cara=False):
    return (f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='{x - r * 0.35:.1f}' cy='{y - r * 0.35:.1f}' r='{r * 0.25:.1f}' fill='#fff' opacity='0.5'/>"
            + (f"<circle cx='{x - r * 0.3:.1f}' cy='{y + 2:.1f}' r='4' fill='{INK}'/><circle cx='{x + r * 0.3:.1f}' cy='{y + 2:.1f}' r='4' fill='{INK}'/>" if cara else ""))


def cadena(x, y, ang, n, r, col="#ffb347", t=0.0):
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>"]
    for i in range(n):
        g.append(coco(i * r * 1.8 - n * r * 0.9, 8 * math.sin(t * 2 + i), r, col))
    g.append("</g>")
    return "".join(g)


def microbio(tipo, x, y, ang, s, t, fase):
    if tipo == 0:
        return bacilo(x, y, ang, s, "#7ac943", t, fase)
    if tipo == 1:
        return coco(x, y, 24 * s, "#ff7eb6")
    return cadena(x, y, ang, 4, 16 * s, "#ffb347", t)


def cronometro(cx, cy, t, k, vel=720):
    if k <= 0:
        return ""
    ang = (t * vel) % 360
    s = (0.6 + 0.4 * ease(min(1, k * 2))) * 0.85
    return (f"<g transform='translate({cx},{cy}) scale({s:.2f})' opacity='{min(1, k * 3):.2f}'>"
            f"<rect x='-18' y='-138' width='36' height='30' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
            f"<circle r='112' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle r='92' fill='none' stroke='#7fd3ff' stroke-width='10'/>"
            + "".join(f"<line x1='0' y1='-80' x2='0' y2='-66' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(0, 360, 30))
            + f"<line x1='0' y1='0' x2='0' y2='-72' stroke='#e8382f' stroke-width='9' stroke-linecap='round' transform='rotate({ang:.0f})'/>"
            f"<line x1='0' y1='0' x2='0' y2='-48' stroke='{INK}' stroke-width='9' stroke-linecap='round' transform='rotate({ang / 12:.0f})'/>"
            f"<circle r='12' fill='{INK}'/></g>")


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def anillos(cx, cy, k, col="#ffffff"):
    if k <= 0 or k >= 1:
        return ""
    return "".join(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{(40 + 260 * ((k + i / 3) % 1)):.0f}' fill='none' stroke='{col}' "
                   f"stroke-width='10' opacity='{(1 - (k + i / 3) % 1) * (1 - k) * 1.5:.2f}'/>" for i in range(3))


# ================= jardín (intro y final) =================
def jardin(t, top="#8fdcff", bot="#e8f8ff", sol=(1460, 270), solcol="#ffe066", id_="cj"):
    s = [cielo(top, bot, id_)]
    s.append(f"<circle cx='{sol[0]}' cy='{sol[1]}' r='150' fill='#fff6b0' opacity='0.35'/>"
             f"<circle cx='{sol[0]}' cy='{sol[1]}' r='72' fill='{solcol}' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (cx, cy, sc) in enumerate([(250, 250, 1.1), (900, 170, 0.9), (1750, 360, 0.8)]):
        dx = (t * 16 * (1 + i * 0.3)) % 2300
        s.append(f"<g transform='translate({(cx + dx) % 2300 - 300:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    s.append(f"<path d='M0 720 Q300 640 640 700 T1280 690 T1920 700 L1920 1080 L0 1080 Z' fill='#8fd46a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 820 Q400 770 900 810 T1920 800 L1920 1080 L0 1080 Z' fill='#5fb84a' stroke='{INK}' stroke-width='{LW}'/>")
    # flores
    for i, (fx, fy, col) in enumerate([(180, 760, "#ff6f91"), (420, 800, "#ffd23f"), (1700, 770, "#c77dff"), (1500, 830, "#ff9f43")]):
        sw = 6 * math.sin(t * 1.5 + i)
        s.append(f"<path d='M{fx} {fy + 80} Q{fx + sw:.0f} {fy + 40} {fx + sw:.0f} {fy}' fill='none' stroke='{INK}' stroke-width='13' stroke-linecap='round'/>"
                 f"<path d='M{fx} {fy + 80} Q{fx + sw:.0f} {fy + 40} {fx + sw:.0f} {fy}' fill='none' stroke='#3f9a3a' stroke-width='6' stroke-linecap='round'/>")
        for a in range(0, 360, 60):
            s.append(f"<ellipse cx='{fx + sw:.0f}' cy='{fy - 22}' rx='12' ry='22' fill='{col}' stroke='{INK}' stroke-width='5' transform='rotate({a} {fx + sw:.0f} {fy})'/>")
        s.append(f"<circle cx='{fx + sw:.0f}' cy='{fy}' r='13' fill='#ffe066' stroke='{INK}' stroke-width='5'/>")
    # hierba delante
    for i in range(34):
        gx = i * 58 + 10
        alto = 120 + (i * 53) % 90
        sw = 14 * math.sin(t * 1.6 + i * 0.7)
        s.append(f"<path d='M{gx - 14} 1080 Q{gx + sw * 0.5:.0f} {1080 - alto * 0.6:.0f} {gx + sw:.0f} {1080 - alto} Q{gx + 6 + sw * 0.5:.0f} {1080 - alto * 0.5:.0f} {gx + 16} 1080 Z' "
                 f"fill='{'#4caf3e' if i % 2 else '#3d9a33'}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    return "".join(s)


def esc_intro(t, dur, m):
    s = [jardin(t)]
    # gran lupa con microbios que nadan (desde el fotograma 0)
    LX, LY, LR = 1230, 540, 270
    s.append(f"<defs><clipPath id='lc'><circle cx='{LX}' cy='{LY}' r='{LR}'/></clipPath>"
             f"<radialGradient id='lg' cx='0.4' cy='0.35' r='0.8'><stop offset='0' stop-color='#eafff4'/><stop offset='1' stop-color='#9fe3cf'/></radialGradient></defs>")
    s.append(f"<path d='M{LX + 190} {LY + 190} L{LX + 360} {LY + 360}' stroke='{INK}' stroke-width='62' stroke-linecap='round'/>"
             f"<path d='M{LX + 190} {LY + 190} L{LX + 360} {LY + 360}' stroke='#b5651d' stroke-width='44' stroke-linecap='round'/>"
             f"<path d='M{LX + 205} {LY + 215} L{LX + 340} {LY + 350}' stroke='#d98b3a' stroke-width='12' stroke-linecap='round'/>")
    g = [f"<g clip-path='url(#lc)'><circle cx='{LX}' cy='{LY}' r='{LR}' fill='url(#lg)'/>"]
    for i, (dx, dy, a, tipo, f) in enumerate(LENTE):
        x = LX + ((dx + t * 40 * (1 + i % 3) + 300) % 600) - 300
        y = LY + dy + 18 * math.sin(t * 1.4 + f)
        g.append(microbio(tipo, x, y, a + 15 * math.sin(t + f), 0.9, t, f))
    g.append(f"<path d='M{LX - 170} {LY - 160} Q{LX - 90} {LY - 230} {LX + 10} {LY - 225}' fill='none' stroke='#fff' stroke-width='16' stroke-linecap='round' opacity='0.6'/></g>")
    s.append("".join(g))
    s.append(f"<circle cx='{LX}' cy='{LY}' r='{LR}' fill='none' stroke='{INK}' stroke-width='40'/>"
             f"<circle cx='{LX}' cy='{LY}' r='{LR}' fill='none' stroke='#ffc94a' stroke-width='24'/>"
             f"<circle cx='{LX}' cy='{LY}' r='{LR - 6}' fill='none' stroke='#ffe08a' stroke-width='6'/>")
    # Lupín: entra volando, saluda, y al final se encoge y entra en la lupa
    entra = seg(t, 0, 2.0)
    enc = seg(t, m[3] + 2.0, m[3] + 3.4)
    x = lerp(260, 560, entra) + lerp(0, LX - 560, enc)
    y = 560 + 16 * math.sin(t * 2.3) + lerp(0, LY - 560, enc)
    sc = lerp(1.05, 0.04, enc)
    if enc < 0.99:
        s.append(lupin(x, y, sc, t, ang=6 * math.sin(t * 1.7) + 25 * enc, guino=(m[2] + 1.2 < t < m[2] + 1.6),
                       brazo=seg(t, m[2], m[2] + 0.5) * (1 - seg(t, m[3] - 0.2, m[3] + 0.3)), mira=(6, 0)))
    s.append(anillos(x, y, seg(t, m[3] + 2.0, m[3] + 3.6), "#ffffff"))
    s.append(destellos(LX, LY, seg(t, m[3] + 3.1, m[3] + 4.4), 14, 320, "#ffffff"))
    # final: la cámara entra en la lupa
    z = lerp(1, 3.2, seg(t, m[3] + 3.2, dur))
    if z > 1.001:
        return f"<g transform='translate({LX},{LY}) scale({z:.3f}) translate({-LX},{-LY})'>{''.join(s)}</g>"
    return "".join(s)


# ================= capítulo 1: la bacteria gigante =================
def thiomargarita(x0, y0, largo, t, fase=0.0, ancho=30, k=1.0):
    """Filamento blanco nacarado (una sola célula alargada), anclado abajo."""
    if k <= 0:
        return ""
    pts = []
    n = 14
    for i in range(n + 1):
        u = i / n
        dx = 40 * math.sin(u * 2.4 + fase) * u + 14 * math.sin(t * 1.1 + fase + u * 3) * u
        pts.append((x0 + dx, y0 - largo * u * k))
    d = "M" + " L".join(f"{px:.0f} {py:.0f}" for px, py in pts)
    gr = "".join(f"<circle cx='{px + 5 * math.sin(i * 2.1):.0f}' cy='{py:.0f}' r='{4 + (i % 3)}' fill='#fffdf0' opacity='0.9'/>" for i, (px, py) in enumerate(pts[1:-1]))
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{ancho + 14}' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='#eef0e6' stroke-width='{ancho}' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='{ancho * 0.3:.0f}' stroke-linecap='round' opacity='0.7' transform='translate(-6,0)'/>{gr}")


def pinzas(x, y, cierra, ang=0.0):
    ab = lerp(70, 18, cierra)
    g = [f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f})'>"]
    for lado in (-1, 1):
        g.append(f"<path d='M{lado * 18} -620 L{lado * ab:.0f} -20 L{lado * (ab - 8):.0f} 0' fill='none' stroke='{INK}' stroke-width='40' stroke-linecap='round' stroke-linejoin='round'/>"
                 f"<path d='M{lado * 18} -620 L{lado * ab:.0f} -20 L{lado * (ab - 8):.0f} 0' fill='none' stroke='#c9d1d9' stroke-width='24' stroke-linecap='round' stroke-linejoin='round'/>"
                 f"<path d='M{lado * 12} -600 L{lado * (ab - 4):.0f} -40' fill='none' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.6'/>")
    g.append("</g>")
    return "".join(g)


def pestana(x, y, s, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 0 Q-30 -260 80 -520 Q20 -250 22 0 Z' fill='#3b2618' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M8 -40 Q-5 -250 60 -460' fill='none' stroke='#6b4a33' stroke-width='5' stroke-linecap='round'/></g>")


def manglar(t):
    s = [cielo("#7fc4a8", "#2c5a4c", "cm")]
    for i in range(5):
        x = 150 + i * 400 + 50 * math.sin(t * 0.4 + i)
        s.append(f"<path d='M{x - 40:.0f} 0 L{x + 60:.0f} 0 L{x + 230:.0f} {H} L{x + 60:.0f} {H} Z' fill='#ffffff' opacity='{0.10 + 0.05 * math.sin(t * 0.7 + i):.2f}'/>")
    # raíces de mangle al fondo
    for rx, ry in ((260, 0), (1680, 0)):
        for j in range(3):
            s.append(f"<path d='M{rx + j * 50} -20 Q{rx + j * 60 - 120} 400 {rx + j * 90 - 220} 900' fill='none' stroke='#1f3d33' stroke-width='{46 - j * 8}' stroke-linecap='round' opacity='0.55'/>")
    s.append(particulas(t, "#eaffe0", 0.3))
    # fondo de sedimento y hoja hundida
    s.append(f"<path d='M0 850 Q400 820 900 845 T1920 835 L1920 1080 L0 1080 Z' fill='#5a4a3a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 940 Q500 910 1000 935 T1920 930 L1920 1080 L0 1080 Z' fill='#47392c'/>")
    s.append(f"<path d='M520 880 Q900 760 1620 850 Q1000 930 520 880 Z' fill='#6f8a3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M560 878 Q1000 840 1600 852' fill='none' stroke='#4e6a26' stroke-width='8' stroke-linecap='round'/>"
             + "".join(f"<path d='M{700 + i * 180} {870 - i * 6} q60 -40 120 -50' fill='none' stroke='#4e6a26' stroke-width='5' stroke-linecap='round'/>" for i in range(5)))
    return "".join(s)


def esc_gigante(t, dur, m):
    s = [manglar(t)]
    # bacterias normales, diminutas
    peq = []
    for i in range(22):
        x, y, a, tipo, f = BACT[i]
        xx = (x + t * 30 * (1 + i % 3)) % 2000 - 40
        peq.append(bacilo(xx, y + 12 * math.sin(t * 2 + f), a, 0.32, ["#7ac943", "#5ac8ff", "#ffb347"][tipo], t, f))
    s.append("".join(peq))
    # el filamento gigante (y otros más pequeños)
    s.append(thiomargarita(1320, 860, 360, t, 1.3, 22))
    s.append(thiomargarita(1460, 855, 300, t, 2.7, 20))
    # tirón de las pinzas (frase 4)
    agarra = seg(t, m[4] + 1.0, m[4] + 1.6)
    sube = seg(t, m[4] + 1.8, m[4] + 3.4)
    fx, fy = 1100, 860 - 60 * sube
    s.append(thiomargarita(fx, fy, 560, t * (1 - agarra * 0.7), 0.4, 30))
    # pestaña para comparar (frase 3)
    pe = seg(t, m[3] + 0.4, m[3] + 1.3) * (1 - seg(t, m[4] - 0.2, m[4] + 0.4))
    if pe > 0:
        s.append(pestana(860, 870, 1.08, pe))
        s.append(destellos(900, 600, seg(t, m[3] + 0.8, m[3] + 2.4), 10, 220))
    # pinzas que bajan (frase 4)
    pz = seg(t, m[4] + 0.1, m[4] + 1.0)
    if pz > 0:
        py = lerp(-200, 330, pz) - 60 * sube
        s.append(pinzas(fx + 60 * math.sin(0.4) * 0 + 40, py, agarra, 8))
        s.append(destellos(fx + 40, py, seg(t, m[4] + 1.0, m[4] + 2.4), 12, 200, "#ffffff"))
    # Lupín: mira las bacterias pequeñas y luego se asusta con la gigante
    gran = seg(t, m[2] + 0.4, m[2] + 1.2)
    lx = 470 + 20 * math.sin(t * 0.7)
    s.append(lupin(lx, 520 + 14 * math.sin(t * 1.8), 0.85, t, ang=-8 * gran, luz=0.55, susto=gran * (1 - seg(t, m[3], m[3] + 1)),
                   mira=(lerp(-4, 8, gran), lerp(4, -6, gran))))
    # zoom: al principio la cámara está cerca de Lupín y las bacterias pequeñas; al ver la gigante se aleja
    z = lerp(1.55, 1.0, seg(t, m[2] + 0.2, m[2] + 1.6))
    if z > 1.001:
        return f"<g transform='translate(560,600) scale({z:.3f}) translate(-560,-600)'>{''.join(s)}</g>"
    return "".join(s)


# ================= capítulo 2: una taza de tierra =================
GRANOS = [(140, 360, 150, "#a8743f"), (330, 820, 170, "#8a5a2b"), (1760, 330, 170, "#b98448"), (1700, 820, 180, "#7d5230"),
          (980, 180, 120, "#9c6a38"), (980, 1000, 130, "#a8743f"), (560, 220, 90, "#c4935a"), (1380, 210, 100, "#8a5a2b"),
          (620, 930, 110, "#b98448"), (1360, 950, 120, "#9c6a38")]


def grano(x, y, r, col, f):
    pts = []
    for i in range(9):
        a = i / 9 * 2 * math.pi
        rr = r * (0.82 + 0.18 * math.sin(i * 2.3 + f))
        pts.append((x + rr * math.cos(a), y + rr * 0.85 * math.sin(a)))
    d = "M" + " ".join(f"{(pts[i][0] + pts[(i + 1) % 9][0]) / 2:.0f} {(pts[i][1] + pts[(i + 1) % 9][1]) / 2:.0f} Q{pts[(i + 1) % 9][0]:.0f} {pts[(i + 1) % 9][1]:.0f}" for i in range(9))
    d = d.replace(" Q", " Q", 1)
    # contorno suave con curvas cuadráticas
    segs = []
    for i in range(9):
        p1 = pts[(i + 1) % 9]; p2 = pts[(i + 2) % 9]
        segs.append(f"Q{p1[0]:.0f} {p1[1]:.0f} {(p1[0] + p2[0]) / 2:.0f} {(p1[1] + p2[1]) / 2:.0f}")
    st = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
    d = f"M{st[0]:.0f} {st[1]:.0f} " + " ".join(segs) + " Z"
    return (f"<path d='{d}' fill='#8fd3ff' opacity='0.35' transform='translate({x:.0f},{y:.0f}) scale(1.08) translate({-x:.0f},{-y:.0f})'/>"
            f"<path d='{d}' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<ellipse cx='{x - r * 0.3:.0f}' cy='{y - r * 0.35:.0f}' rx='{r * 0.28:.0f}' ry='{r * 0.14:.0f}' fill='#ffffff' opacity='0.25'/>"
            f"<circle cx='{x + r * 0.3:.0f}' cy='{y + r * 0.2:.0f}' r='{r * 0.1:.0f}' fill='{mix(col, '#000000', 0.25)}'/>")


def hoja_seca(x, y, s, k):
    """Trocito de hoja muerta que se va comiendo (k de 0 a 1)."""
    if k >= 1:
        return ""
    sc = s * (1 - 0.75 * k)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.3f}) rotate(-20)'>"
            f"<path d='M-160 0 Q-60 -110 150 -30 Q170 0 150 30 Q-60 110 -160 0 Z' fill='#c27a2c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-150 0 L150 0' stroke='#8a4f18' stroke-width='8'/>"
            + "".join(f"<path d='M{-90 + i * 60} 0 l40 {-40 if i % 2 else 40}' stroke='#8a4f18' stroke-width='5'/>" for i in range(4))
            + f"<circle cx='120' cy='-20' r='{20 + 30 * k:.0f}' fill='#3a2618' stroke='{INK}' stroke-width='5'/></g>")


def raiz(k, t):
    if k <= 0:
        return ""
    y1 = lerp(-40, 520, k)
    sw = 10 * math.sin(t)
    pelos = "".join(f"<path d='M{1530 + sw * (yy / 520):.0f} {yy:.0f} l{(-1) ** i * 50} 30' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
                    f"<path d='M{1530 + sw * (yy / 520):.0f} {yy:.0f} l{(-1) ** i * 50} 30' stroke='#fff6e6' stroke-width='4' stroke-linecap='round'/>"
                    for i, yy in enumerate(range(80, int(y1) - 40, 70)))
    return (f"<path d='M1530 -40 Q{1530 + sw:.0f} {y1 / 2:.0f} {1530 + sw:.0f} {y1:.0f}' fill='none' stroke='{INK}' stroke-width='52' stroke-linecap='round'/>"
            f"<path d='M1530 -40 Q{1530 + sw:.0f} {y1 / 2:.0f} {1530 + sw:.0f} {y1:.0f}' fill='none' stroke='#fff0d6' stroke-width='36' stroke-linecap='round'/>{pelos}")


def esc_tierra(t, dur, m):
    s = [cielo("#5a3b22", "#2e1d10", "ct")]
    s.append(f"<ellipse cx='960' cy='560' rx='820' ry='380' fill='#6b4a2e' opacity='0.6'/>")
    for i, (x, y, r, col) in enumerate(GRANOS):
        s.append(grano(x + 6 * math.sin(t * 0.3 + i), y, r, col, i))
    # raíz que baja (frase 4)
    s.append(raiz(seg(t, m[4] + 0.3, m[4] + 3.0), t))
    # bacterias: aparecen (frase 2) y se multiplican (frase 3)
    n = int(lerp(0, 18, seg(t, m[2] - 0.2, m[2] + 1.6)) + lerp(0, 46, seg(t, m[3] + 0.2, m[3] + 3.0)))
    bs = []
    for i in range(min(n, len(BACT))):
        x, y, a, tipo, f = BACT[i]
        nace = m[2] - 0.2 + i * 0.08 if i < 18 else m[3] + 0.2 + (i - 18) * 0.06
        sc = min(1.0, max(0.0, (t - nace) / 0.35))
        xx = x + 30 * math.sin(t * 0.8 + f)
        yy = y + 22 * math.sin(t * 1.1 + f)
        sz = (0.55 + 0.15 * (i % 3)) * (1 + 0.25 * math.sin(math.pi * sc)) * sc
        if tipo == 0:
            bs.append(bacilo(xx, yy, a + 20 * math.sin(t + f), sz, "#9be15d", t, f, cara=(i % 5 == 0)))
        elif tipo == 1:
            bs.append(coco(xx, yy, 26 * sz, "#ff7eb6", cara=(i % 4 == 1)))
        else:
            bs.append(cadena(xx, yy, a, 4, 15 * sz, "#ffc857", t))
    s.append("".join(bs))
    # hoja seca que se comen (frase 4)
    s.append(hoja_seca(1240, 760, 0.85, seg(t, m[4] + 0.5, dur - 0.5)))
    # oscuridad hasta que Lupín enciende la lupa (frase 1)
    enciende = seg(t, m[1] + 0.8, m[1] + 1.6)
    s.append(f"<rect width='{W}' height='{H}' fill='#0d0804' opacity='{0.5 * (1 - enciende):.2f}'/>")
    baja = seg(t, 0, 2.2)
    lx, ly = 520 + 15 * math.sin(t * 0.6), lerp(160, 520, baja) + 12 * math.sin(t * 1.9)
    s.append(lupin(lx, ly, 0.82, t, luz=0.75 * enciende, susto=seg(t, m[2] + 0.2, m[2] + 0.8) * (1 - seg(t, m[2] + 2.5, m[2] + 3.2))))
    s.append(destellos(lx + 150, ly - 46, seg(t, m[1] + 0.8, m[1] + 2.0), 10, 160))
    return "".join(s)


# ================= capítulo 3: casas de cristal =================
def diatomea_c(x, y, r, t, ang=0.0, brillo=0.0):
    """Diatomea céntrica: disco de vidrio con poros en filas radiales y cloroplastos dorados."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>",
         f"<circle r='{r * 1.25:.0f}' fill='#ffffff' opacity='{0.10 + 0.35 * brillo:.2f}'/>",
         f"<circle r='{r}' fill='#e9fbff' fill-opacity='0.55' stroke='{INK}' stroke-width='7'/>",
         f"<circle r='{r * 0.86:.0f}' fill='none' stroke='#7fd3e8' stroke-width='5'/>"]
    for i in range(5):
        a = i / 5 * 2 * math.pi + 0.4
        g.append(f"<ellipse cx='{r * 0.42 * math.cos(a):.0f}' cy='{r * 0.42 * math.sin(a):.0f}' rx='{r * 0.2:.0f}' ry='{r * 0.12:.0f}' fill='#c9a227' stroke='#8a6d12' stroke-width='3' transform='rotate({math.degrees(a):.0f} {r * 0.42 * math.cos(a):.0f} {r * 0.42 * math.sin(a):.0f})'/>")
    for i in range(24):
        a = i / 24 * 2 * math.pi
        for j in range(3):
            d = r * (0.3 + 0.2 * j)
            g.append(f"<circle cx='{d * math.cos(a):.1f}' cy='{d * math.sin(a):.1f}' r='{2.5 + j:.1f}' fill='#5fb0c8' opacity='0.8'/>")
    g.append(f"<circle r='{r * 0.12:.0f}' fill='#7fd3e8' stroke='#5fb0c8' stroke-width='3'/>")
    g.append(f"<path d='M{-r * 0.7:.0f} {-r * 0.4:.0f} A{r * 0.8:.0f} {r * 0.8:.0f} 0 0 1 {-r * 0.1:.0f} {-r * 0.78:.0f}' fill='none' stroke='#fff' stroke-width='9' stroke-linecap='round' opacity='0.8'/>")
    g.append("</g>")
    return "".join(g)


def diatomea_p(x, y, L, t, ang=0.0, brillo=0.0):
    """Diatomea pennada: barquita de vidrio con estrías, rafe central y dos cloroplastos."""
    a2 = L * 0.22
    d = f"M{-L} 0 Q{-L * 0.5:.0f} {-a2 * 1.4:.0f} 0 {-a2 * 1.4:.0f} Q{L * 0.5:.0f} {-a2 * 1.4:.0f} {L} 0 Q{L * 0.5:.0f} {a2 * 1.4:.0f} 0 {a2 * 1.4:.0f} Q{-L * 0.5:.0f} {a2 * 1.4:.0f} {-L} 0 Z"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>",
         f"<ellipse rx='{L * 1.15:.0f}' ry='{a2 * 1.6:.0f}' fill='#ffffff' opacity='{0.08 + 0.35 * brillo:.2f}'/>",
         f"<path d='{d}' fill='#eafdf6' fill-opacity='0.6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>",
         f"<ellipse cx='{-L * 0.4:.0f}' cy='0' rx='{L * 0.3:.0f}' ry='{a2 * 0.55:.0f}' fill='#c9a227' stroke='#8a6d12' stroke-width='3'/>",
         f"<ellipse cx='{L * 0.4:.0f}' cy='0' rx='{L * 0.3:.0f}' ry='{a2 * 0.55:.0f}' fill='#c9a227' stroke='#8a6d12' stroke-width='3'/>"]
    for i in range(-8, 9):
        xx = i * L / 9.5
        hh = a2 * 1.3 * math.sqrt(max(0.0, 1 - (xx / L) ** 2))
        g.append(f"<path d='M{xx:.0f} {-hh:.0f} L{xx:.0f} {hh:.0f}' stroke='#5fb0c8' stroke-width='3' opacity='0.75'/>")
    g.append(f"<path d='M{-L * 0.85:.0f} 0 L{-L * 0.08:.0f} 0 M{L * 0.08:.0f} 0 L{L * 0.85:.0f} 0' stroke='#3f8aa0' stroke-width='5' stroke-linecap='round'/>"
             f"<circle r='{a2 * 0.25:.0f}' fill='#7fd3e8' stroke='#3f8aa0' stroke-width='3'/>"
             f"<path d='M{-L * 0.6:.0f} {-a2 * 0.9:.0f} Q0 {-a2 * 1.35:.0f} {L * 0.5:.0f} {-a2 * 1.0:.0f}' fill='none' stroke='#fff' stroke-width='7' stroke-linecap='round' opacity='0.8'/>")
    g.append("</g>")
    return "".join(g)


def diatomea_t(x, y, r, t, ang=0.0, brillo=0.0):
    """Diatomea triangular con esquinas redondeadas y poros."""
    pts = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in (-90, 30, 150)]
    d = (f"M{pts[0][0]:.0f} {pts[0][1]:.0f} Q0 0 {pts[0][0]:.0f} {pts[0][1]:.0f} ")
    d = (f"M{pts[0][0] * 0.9:.0f} {pts[0][1] * 0.9:.0f} Q{pts[0][0]:.0f} {pts[0][1]:.0f} {pts[0][0] * 0.9 + (pts[1][0] - pts[0][0]) * 0.1:.0f} {pts[0][1] * 0.9 + (pts[1][1] - pts[0][1]) * 0.1:.0f} "
         f"Q{(pts[0][0] + pts[1][0]) * 0.62:.0f} {(pts[0][1] + pts[1][1]) * 0.62:.0f} {pts[1][0] * 0.9:.0f} {pts[1][1] * 0.9:.0f} "
         f"Q{pts[1][0]:.0f} {pts[1][1]:.0f} {pts[1][0] * 0.85:.0f} {pts[1][1] * 0.9 + 12:.0f} "
         f"Q{(pts[1][0] + pts[2][0]) * 0.62:.0f} {(pts[1][1] + pts[2][1]) * 0.62:.0f} {pts[2][0] * 0.9:.0f} {pts[2][1] * 0.9:.0f} "
         f"Q{pts[2][0]:.0f} {pts[2][1]:.0f} {pts[2][0] * 0.9 + 10:.0f} {pts[2][1] * 0.9 - 14:.0f} "
         f"Q{(pts[2][0] + pts[0][0]) * 0.62:.0f} {(pts[2][1] + pts[0][1]) * 0.62:.0f} {pts[0][0] * 0.9:.0f} {pts[0][1] * 0.9:.0f} Z")
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>",
         f"<circle r='{r * 1.1:.0f}' fill='#ffffff' opacity='{0.08 + 0.35 * brillo:.2f}'/>",
         f"<path d='{d}' fill='#f2fff0' fill-opacity='0.6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>",
         f"<circle r='{r * 0.25:.0f}' fill='#c9a227' stroke='#8a6d12' stroke-width='3'/>"]
    for px, py in pts:
        g.append(f"<circle cx='{px * 0.55:.0f}' cy='{py * 0.55:.0f}' r='{r * 0.14:.0f}' fill='#c9a227' stroke='#8a6d12' stroke-width='3'/>")
    for i in range(18):
        a = i / 18 * 2 * math.pi
        g.append(f"<circle cx='{r * 0.38 * math.cos(a):.0f}' cy='{r * 0.38 * math.sin(a):.0f}' r='3' fill='#5fb0c8'/>")
    g.append("</g>")
    return "".join(g)


def estrella_diat(x, y, L, t, ang=0.0, brillo=0.0):
    """Colonia en estrella de diatomeas alargadas (como Asterionella)."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>",
         f"<circle r='{L * 1.1:.0f}' fill='#ffffff' opacity='{0.06 + 0.3 * brillo:.2f}'/>"]
    for i in range(8):
        g.append(f"<g transform='rotate({i * 45})'><rect x='8' y='-9' width='{L}' height='18' rx='9' fill='#eafdf6' fill-opacity='0.7' stroke='{INK}' stroke-width='5'/>"
                 f"<rect x='{L * 0.35:.0f}' y='-5' width='{L * 0.35:.0f}' height='10' rx='5' fill='#c9a227'/></g>")
    g.append("</g>")
    return "".join(g)


def esc_diatomeas(t, dur, m):
    s = [cielo("#c8fbe9", "#3fae9c", "cd")]
    # cáusticas de luz
    for i in range(7):
        x = 120 + i * 300 + 40 * math.sin(t * 0.5 + i)
        s.append(f"<path d='M{x:.0f} 0 Q{x + 80 * math.sin(t * 0.7 + i):.0f} 540 {x - 40:.0f} {H}' fill='none' stroke='#ffffff' stroke-width='40' opacity='0.12'/>")
    s.append(particulas(t, "#ffffff", 0.35))
    for i in range(10):   # burbujitas
        k = (t * 0.12 + i / 10) % 1
        bx = 200 + i * 170 + 20 * math.sin(t + i)
        s.append(f"<circle cx='{bx:.0f}' cy='{1080 - k * 1200:.0f}' r='{8 + i % 3 * 4}' fill='#ffffff' fill-opacity='0.25' stroke='#ffffff' stroke-width='3'/>")
    entra = seg(t, m[1] - 0.6, m[1] + 2.2)
    cristal = seg(t, m[3] - 0.1, m[3] + 0.8)
    var = seg(t, m[4] - 0.2, m[4] + 1.2)
    rot = t * 6
    # diatomeas de fondo (aparecen con la variedad de diseños, frase 4)
    if True:
        s.append(f"<g opacity='{0.45 + 0.55 * var:.2f}'>"
                 + diatomea_t(1770 + 20 * math.sin(t * 0.4), 660, 95, t, rot * 0.5, 0.3)
                 + estrella_diat(1650, 400 + 20 * math.sin(t * 0.5), 110, t, -rot, 0.3)
                 + diatomea_c(300, 820 + 15 * math.sin(t * 0.7), 70, t, rot, 0.3)
                 + diatomea_p(800, 840 + 15 * math.sin(t * 0.6), 120, t, 15 + 5 * math.sin(t), 0.3) + "</g>")
    # protagonistas: una céntrica grande y una pennada
    cx = lerp(2200, 1200, entra) + 20 * math.sin(t * 0.6)
    cy = 560 + 18 * math.sin(t * 0.9)
    escala = 1 + 0.12 * seg(t, m[3] - 0.1, m[3] + 0.8) * (1 - seg(t, m[4] - 0.4, m[4] + 0.4))
    s.append(diatomea_c(cx, cy, 190 * escala, t, rot, cristal * (1 - var * 0.6)))
    px = lerp(-300, 1500, entra) if entra < 1 else 1500
    s.append(diatomea_p(lerp(2300, 1540, entra), 870 - 40 * math.sin(t * 0.5), 150, t, -12 + 6 * math.sin(t * 0.8), cristal * 0.5) if var < 0.5 else "")
    # brillo de vidrio que barre la diatomea grande (frase 3)
    if 0 < cristal:
        k = seg(t, m[3] + 0.2, m[3] + 1.6)
        bx = cx - 260 + 520 * k
        s.append(f"<defs><clipPath id='dcl'><circle cx='{cx:.0f}' cy='{cy:.0f}' r='{190 * escala:.0f}'/></clipPath></defs>"
                 f"<g clip-path='url(#dcl)'><path d='M{bx - 40:.0f} {cy - 260:.0f} L{bx + 30:.0f} {cy - 260:.0f} L{bx - 60:.0f} {cy + 260:.0f} L{bx - 130:.0f} {cy + 260:.0f} Z' fill='#ffffff' opacity='{0.7 * (1 - k) + 0.05:.2f}'/></g>")
        s.append(destellos(cx, cy, seg(t, m[3] + 0.3, m[3] + 1.9), 12, 280, "#ffffff"))
    # Lupín da golpecitos al cristal (frase 3)
    tap = abs(math.sin((t - m[3]) * 9)) * seg(t, m[3], m[3] + 0.3) * (1 - seg(t, m[3] + 1.6, m[3] + 1.9))
    lx = lerp(470, 700, seg(t, m[2] + 0.5, m[3])) * (1 - var) + 430 * var
    s.append(lupin(lx + 30 * tap, 520 + 14 * math.sin(t * 1.6), 0.8, t, luz=0.3, mira=(8, 0), guino=(m[4] + 1.5 < t < m[4] + 1.9)))
    return "".join(s)


# ================= capítulo 4: el tardígrado congelado =================
def tardigrado(x, y, s, t, despierto=1.0, frio=0.0, andar=0.0, ang=0.0):
    """Tardígrado (oso de agua): cuerpo regordete en segmentos, 4 pares de patas cortas con uñas,
    boca en forma de tubo y dos ojitos. despierto=0: encogido como un barrilito (tun)."""
    k = despierto
    sx = lerp(0.72, 1.0, k)
    col = mix("#d9e8f2", "#f0c9a0", k * (1 - frio))
    col2 = mix("#b9d0e0", "#d9a77a", k * (1 - frio))
    parp = 0.15 if (t % 3.4) < 0.13 else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s * sx:.3f},{s:.3f})'>"]
    # patas (salen al despertar)
    if k > 0.05:
        for i, px in enumerate((-120, -45, 35, 110)):
            ph = math.sin(t * 7 * andar + i * 1.6) * 18 * andar
            ly = 60 + 50 * k
            g.append(f"<g transform='translate({px + ph:.0f},0)'>"
                     f"<path d='M-22 40 L-24 {ly:.0f} Q0 {ly + 16:.0f} 24 {ly:.0f} L22 40 Z' fill='{col2}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                     f"<path d='M-16 {ly + 6:.0f} q-14 6 -12 24 M-4 {ly + 10:.0f} q-6 10 -2 24 M6 {ly + 10:.0f} q6 10 2 24 M16 {ly + 6:.0f} q14 6 12 24' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/></g>")
    # cuerpo segmentado
    g.append(f"<path d='M-190 30 Q-200 -80 -60 -95 Q60 -110 170 -60 Q215 -20 200 30 Q160 85 0 82 Q-180 85 -190 30 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for px in (-110, -30, 50, 125):
        g.append(f"<path d='M{px} -88 Q{px + 14} 0 {px} 78' fill='none' stroke='{col2}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<path d='M-150 -50 Q-60 -82 60 -76' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='0.5'/>")
    # cabeza con boca de tubo
    g.append(f"<circle cx='212' cy='18' r='11' fill='{col2}' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='214' cy='18' r='4' fill='{INK}'/>")
    if k > 0.5:
        g.append(f"<g transform='translate(170,-28) scale(1,{parp})'><circle r='12' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='3' r='6' fill='{INK}'/></g>")
    else:
        g.append(f"<path d='M158 -28 Q170 -20 182 -28' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    if frio > 0.05:
        g.append(f"<path d='M-190 30 Q-200 -80 -60 -95 Q60 -110 170 -60 Q215 -20 200 30 Q160 85 0 82 Q-180 85 -190 30 Z' fill='#e8f8ff' opacity='{0.55 * frio:.2f}'/>")
        for i in range(6):
            g.append(f"<path d='M{-150 + i * 60} {-70 + (i % 2) * 40} l10 -10 l10 10 l-10 10 Z' fill='#ffffff' opacity='{frio:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def huevo(x, y, s, abre):
    if abre >= 1:
        return ""
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s * (1 - 0.3 * abre):.2f})' opacity='{1 - abre:.2f}'>"
            f"<ellipse rx='22' ry='26' fill='#fff2d6' stroke='{INK}' stroke-width='5'/>"
            + "".join(f"<circle cx='{8 * math.cos(a):.0f}' cy='{8 * math.sin(a):.0f}' r='3' fill='#e3c58f'/>" for a in (0, 2, 4))
            + "</g>")


def musgo(x, base, alto, t, frio, fase):
    sw = 12 * math.sin(t * 0.8 + fase) * (1 - frio)
    col = mix("#4caf50", "#bfe3ea", frio * 0.8)
    s = [f"<path d='M{x} {base} Q{x + sw / 2:.0f} {base - alto / 2} {x + sw:.0f} {base - alto}' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
         f"<path d='M{x} {base} Q{x + sw / 2:.0f} {base - alto / 2} {x + sw:.0f} {base - alto}' fill='none' stroke='{mix('#6b8e23', '#cfe9f0', frio)}' stroke-width='11' stroke-linecap='round'/>"]
    for i in range(7):
        u = (i + 1) / 8
        px = x + sw * u * u; py = base - alto * u
        for lado in (-1, 1):
            s.append(f"<path d='M{px:.0f} {py:.0f} Q{px + lado * 50:.0f} {py - 30:.0f} {px + lado * 70:.0f} {py - 70:.0f} Q{px + lado * 30:.0f} {py - 40:.0f} {px:.0f} {py:.0f} Z' "
                     f"fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    return "".join(s)


def esc_tardigrado(t, dur, m):
    deshiela = seg(t, m[3], m[3] + 2.5)
    frio = 1 - deshiela
    s = [cielo(mix("#cfefff", "#bff0d8", deshiela), mix("#5aa8d8", "#3f9a6a", deshiela), "cg")]
    # copos cayendo (solo mientras está helado)
    if frio > 0.05:
        for x, y, r, v in COPOS:
            yy = (y + t * v) % H
            s.append(f"<circle cx='{x + 10 * math.sin(t + x):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#ffffff' opacity='{0.8 * frio:.2f}'/>")
    for i, (x, alto) in enumerate(((140, 720), (420, 560), (1500, 640), (1800, 760), (980, 380))):
        s.append(musgo(x, 1100, alto, t, frio, i))
    # suelo helado / mojado
    s.append(f"<path d='M0 880 Q480 850 960 875 T1920 870 L1920 1080 L0 1080 Z' fill='{mix('#e8f6ff', '#6b8e23', deshiela)}' stroke='{INK}' stroke-width='{LW}'/>")
    if frio > 0.05:   # cristales de hielo
        for i in range(9):
            x = 120 + i * 210
            s.append(f"<path d='M{x} 880 l20 -60 l20 60 Z' fill='#ffffff' stroke='#9fd4ee' stroke-width='4' opacity='{frio:.2f}'/>")
    # gotas al descongelarse
    if 0 < deshiela < 1:
        for i in range(8):
            k = ((t - m[3]) * 0.8 + i / 8) % 1
            s.append(f"<path transform='translate({300 + i * 190},{300 + k * 560:.0f})' d='M0 -16 Q12 4 0 12 Q-12 4 0 -16 Z' fill='#7fd3ff' stroke='{INK}' stroke-width='4' opacity='{1 - k:.2f}'/>")
    # tardígrado: dormido como un barrilito, despierta (frase 3) y camina
    desp = seg(t, m[3] + 1.0, m[3] + 2.4)
    anda = seg(t, m[3] + 2.2, m[3] + 2.8)
    tx = 980 + lerp(0, -140, seg(t, m[3] + 2.2, m[4] + 1.0))
    ty = 760 + (1 - desp) * 40 + 6 * math.sin(t * 7) * anda
    if frio > 0.02:
        s.append(f"<ellipse cx='{tx:.0f}' cy='{ty:.0f}' rx='{300:.0f}' ry='190' fill='#e8f8ff' fill-opacity='{0.45 * frio:.2f}' stroke='#9fd4ee' stroke-width='8' stroke-opacity='{frio:.2f}'/>")
    s.append(tardigrado(tx, ty, 1.1, t, desp, frio * 0.9, anda))
    s.append(destellos(tx, ty - 60, seg(t, m[3] + 1.6, m[3] + 3.0), 12, 300))
    # huevos (frase 4) que se abren y salen crías
    hv = seg(t, m[4] + 0.3, m[4] + 1.6)
    crias = []
    if hv > 0:
        nh = int(19 * hv)
        for i in range(nh):
            hx = 1260 + (i % 7) * 52 + (i // 7) * 24
            hy = 800 - (i // 7) * 46
            abre = seg(t, m[4] + 2.6 + (i % 14) * 0.12, m[4] + 3.0 + (i % 14) * 0.12) if i < 14 else 0
            s.append(huevo(hx, hy, 1.0, abre))
            if abre > 0:
                bx = lerp(hx, 1180 + (i % 7) * 92 + (i // 7) * 46, abre) + 8 * math.sin(t * 2 + i)
                by = lerp(hy, 838 + (i // 7) * 42, abre)
                crias.append(tardigrado(bx, by, 0.17 * abre, t, 1.0, 0.0, 1.0))
    s.append("".join(sorted(crias, key=lambda c: 0)))
    # reloj de los años (frase 2)
    cr = seg(t, m[2] + 0.2, m[2] + 0.7) * (1 - seg(t, m[3] - 0.3, m[3] + 0.2))
    s.append(cronometro(1500, 520, t, cr, vel=2200))
    # final: se oscurece un poco (cliffhanger, frase 5)
    if len(m) > 5:
        s.append(f"<rect width='{W}' height='{H}' fill='#1a0f2a' opacity='{0.35 * seg(t, m[5], m[5] + 1.2):.2f}'/>")
    s.append(lupin(360 + 15 * math.sin(t * 0.7), 470 + 12 * math.sin(t * 1.7), 0.75, t, luz=0.2,
                   ang=-6 + 6 * math.sin(t * 40) * frio * 0.3, mira=(8, 4), susto=seg(t, m[5], m[5] + 0.5) if len(m) > 5 else 0))
    return "".join(s)


# ================= capítulo 5: vecinos en tu cara =================
def acaro(x, y, s, t, ang=0.0, andar=1.0, fase=0.0, op=1.0):
    """Ácaro Demodex: cuerpo alargado y anillado como un gusanito, con 4 pares de patitas cortas
    delante y una cabecita pequeña (con ojitos de dibujo)."""
    parp = 0.15 if ((t + fase) % 3.0) < 0.12 else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    for i, px in enumerate((70, 30, -10, -50)):
        ph = 14 * math.sin(t * 9 * andar + i * 1.7 + fase) * andar
        for lado in (-1, 1):
            g.append(f"<path d='M{px} {lado * 30} L{px + ph * lado + 10:.0f} {lado * 62} L{px + ph * lado + 24:.0f} {lado * 66}' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round' stroke-linejoin='round'/>"
                     f"<path d='M{px} {lado * 30} L{px + ph * lado + 10:.0f} {lado * 62} L{px + ph * lado + 24:.0f} {lado * 66}' fill='none' stroke='#e9d8b0' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    ond = 8 * math.sin(t * 4 + fase)
    g.append(f"<path d='M110 0 Q100 -40 40 -40 Q-80 -36 -200 -22 Q-300 {-10 + ond:.0f} -330 {ond:.0f} Q-300 {14 + ond:.0f} -200 22 Q-80 36 40 40 Q100 40 110 0 Z' fill='#f5ead0' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i in range(9):
        px = -90 - i * 25
        hh = 33 - i * 2.4
        g.append(f"<path d='M{px} {-hh:.0f} Q{px - 8} 0 {px} {hh:.0f}' fill='none' stroke='#d8c49a' stroke-width='5'/>")
    g.append(f"<path d='M100 -10 Q130 -8 140 0 Q130 8 100 10 Z' fill='#e3cfa2' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
             f"<path d='M40 -28 Q-40 -34 -140 -22' fill='none' stroke='#ffffff' stroke-width='7' stroke-linecap='round' opacity='0.6'/>")
    for ey in (-14, 14):
        g.append(f"<g transform='translate(86,{ey}) scale(1,{parp})'><circle r='8' fill='#fff' stroke='{INK}' stroke-width='3'/><circle cx='2' r='4' fill='{INK}'/></g>")
    g.append("</g>")
    return "".join(g)


def corazon(x, y, s, op):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 18 C-30 -6 -22 -30 0 -16 C22 -30 30 -6 0 18 Z' "
            f"fill='#ff5a8a' stroke='{INK}' stroke-width='5' opacity='{op:.2f}'/>")


def poro(x, y, r):
    return (f"<ellipse cx='{x}' cy='{y}' rx='{r}' ry='{r * 0.38:.0f}' fill='#7a3b2e' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='{x}' cy='{y + r * 0.08:.0f}' rx='{r * 0.75:.0f}' ry='{r * 0.25:.0f}' fill='#3d1a14'/>")


def pelo(x, y, alto, ancho, t, fase, col="#4a2e1e"):
    sw = 10 * math.sin(t * 0.6 + fase)
    d = f"M{x - ancho / 2:.0f} {y} L{x - ancho / 2 + sw:.0f} {y - alto} L{x + ancho / 2 + sw:.0f} {y - alto} L{x + ancho / 2:.0f} {y} Z"
    esc = "".join(f"<path d='M{x - ancho / 2 + sw * (k / alto):.0f} {y - k} q{ancho / 2:.0f} -14 {ancho:.0f} 0' fill='none' stroke='{mix(col, '#000000', 0.3)}' stroke-width='4'/>" for k in range(40, int(alto), 60))
    return (f"<path d='{d}' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>{esc}"
            f"<path d='M{x - ancho / 4:.0f} {y} L{x - ancho / 4 + sw:.0f} {y - alto}' stroke='#ffffff' stroke-width='6' opacity='0.18'/>")


def esc_cara(t, dur, m):
    noche = seg(t, m[4] - 0.2, m[4] + 1.2) * (1 - seg(t, dur - 2.2, dur - 0.8)) if len(m) > 5 else seg(t, m[4] - 0.2, m[4] + 1.2)
    s = [cielo(mix("#ffd9c4", "#1b2350", noche), mix("#f7b49a", "#3a2f5a", noche), "cc")]
    if noche > 0:
        for x, y, r in ESTR:
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * (0.7 + 0.3 * math.sin(t * 3 + x)):.1f}' fill='#fff8d0' opacity='{noche:.2f}'/>")
    # piel (suelo) con celulitas (escamas)
    piel = mix("#f2b99c", "#8a6a8a", noche * 0.7)
    s.append(f"<path d='M0 640 Q480 610 960 630 T1920 625 L1920 1080 L0 1080 Z' fill='{piel}' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, r in CELULAS:
        s.append(f"<path d='M{x - r:.0f} {y:.0f} L{x - r * 0.5:.0f} {y - r * 0.3:.0f} L{x + r * 0.5:.0f} {y - r * 0.3:.0f} L{x + r:.0f} {y:.0f} L{x + r * 0.5:.0f} {y + r * 0.3:.0f} L{x - r * 0.5:.0f} {y + r * 0.3:.0f} Z' "
                 f"fill='none' stroke='{mix(piel, '#000000', 0.18)}' stroke-width='4' opacity='0.6'/>")
    # pelos y poros
    s.append(poro(330, 690, 90) + pelo(330, 690, 700, 70, t, 0.5))
    s.append(poro(1700, 700, 100) + pelo(1700, 700, 720, 80, t, 1.9))
    s.append(poro(1150, 720, 110))
    # ácaro que sale del poro (frase 1)
    sale = seg(t, m[1] + 0.6, m[1] + 2.6)
    afuera = seg(t, m[1] + 2.6, m[1] + 3.6)
    escon = seg(t, m[3] - 0.2, m[3] + 0.6) * (1 - seg(t, m[4] - 0.2, m[4] + 0.6))  # de día se esconde a medias
    if sale > 0:
        ax = 1150 + lerp(0, -40, afuera) - 80 * afuera
        ay = 720 - lerp(-260, 60, sale) * (1 - afuera) - 60 * afuera + 120 * escon * afuera * 0
        ang = lerp(-90, -170, afuera)
        cuerpo = acaro(ax, ay + 40 * escon, 1.3, t, ang, andar=0.6 + 0.4 * afuera, fase=0.0)
        # recorte para que parezca que sale del poro
        s.append(f"<defs><clipPath id='pc'><path d='M0 0 L1920 0 L1920 720 L1260 720 A110 42 0 0 1 1040 720 L0 720 Z'/></clipPath></defs>")
        if afuera < 0.3:
            s.append(f"<g clip-path='url(#pc)'>{cuerpo}</g>")
        else:
            s.append(cuerpo)
        s.append(destellos(1150, 560, seg(t, m[1] + 1.8, m[1] + 3.2), 10, 240))
    # de noche: otro ácaro sale del poro de la derecha y se encuentran
    if noche > 0:
        k = seg(t, m[4] + 0.6, m[4] + 3.6)
        s.append(acaro(lerp(-350, 600, k), 655, 1.15, t, 0, 1.0 - 0.8 * seg(t, m[4] + 3.4, m[4] + 3.8), 1.3, op=min(1, noche * 2)))
        if k > 0.9:
            for i in range(4):
                kk = ((t - m[4] - 3.4) * 0.5 + i / 4) % 1
                s.append(corazon(790 + 50 * math.sin(i * 2 + t), 600 - kk * 200, 1.3, (1 - kk) * min(1, (k - 0.9) * 10)))
    # luna (de noche)
    if noche > 0:
        s.append(f"<g opacity='{noche:.2f}'><circle cx='1440' cy='400' r='62' fill='#fff3b0' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle cx='1468' cy='382' r='54' fill='{mix('#ffd9c4', '#1b2350', noche)}'/></g>")
    lx = 700 + 15 * math.sin(t * 0.6)
    s.append(lupin(lx, 470 + 14 * math.sin(t * 1.8), 0.78, t, luz=0.4 * (1 - noche) + 0.2, mira=(8, 6),
                   susto=seg(t, m[1] + 1.6, m[1] + 2.2) * (1 - seg(t, m[2] + 1.5, m[2] + 2.2)),
                   brazo=seg(t, m[5], m[5] + 0.6) if len(m) > 5 else 0))
    return "".join(s)


# ================= despedida =================
def esc_final(t, dur, m):
    s = [jardin(t, "#ff9a76", "#ffe2b0", (1460, 300), "#ffd166", "cf")]
    crece = seg(t, 0.2, 2.2)
    sx = lerp(900, 430, seg(t, m[1] - 0.5, m[1] + 1.0)); sy = 540 + 14 * math.sin(t * 2)
    s.append(lupin(sx, sy, lerp(0.05, 1.0, crece), t, ang=6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8),
                   brazo=seg(t, m[4] - 0.2, m[4] + 0.4) if len(m) > 4 else 0))
    s.append(anillos(sx, sy, seg(t, 0.2, 2.0)))
    s.append(destellos(sx, sy, seg(t, 1.6, 3.2), 12, 240, "#ffffff"))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,560) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='560' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, 560, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, 560, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(1000, 575, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, 580, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1180, 560, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    return "".join(s)


CAPITULOS = [
    {"titulo": "El mundo que nunca has visto", "escena": esc_intro, "susc": 3,
     "frases": ["A tu alrededor hay un mundo que nunca has visto, lleno de criaturas increíbles.",
                "Y la última parada está más cerca de lo que crees: ¡en tu propia cara!",
                "Nos guía Lupín, un robot que puede encogerse.",
                "Suscríbete para no perderte ningún viaje. ¡A encoger!"]},
    {"titulo": "1. La bacteria gigante", "escena": esc_gigante, "tarjeta": "CAPÍTULO 1 · LA BACTERIA GIGANTE",
     "frases": ["Primera parada: un manglar de la isla de Guadalupe, en el mar Caribe.",
                "Lupín busca bacterias, unos seres tan pequeños que normalmente solo se ven con microscopio.",
                "Pero aquí, sobre una hoja hundida, hay una con forma de hilo blanco… ¡y es enorme!",
                "Se llama Tiomargarita magnífica, y puede medir hasta dos centímetros, como una pestaña.",
                "Es más de cinco mil veces más grande que una bacteria normal. ¡Se puede coger con unas pinzas!"],
     "grandes": {3: "2 cm", 4: "×5.000"}},
    {"titulo": "2. Una taza de tierra llena de vida", "escena": esc_tierra, "tarjeta": "CAPÍTULO 2 · UNA TAZA DE TIERRA",
     "frases": ["Seguimos el viaje y aterrizamos entre los granos de tierra de un jardín.",
                "Parece que aquí no vive nadie… hasta que Lupín enciende su lupa.",
                "¡Hay bacterias por todas partes! Unas redondas, otras alargadas, otras en cadena.",
                "En una sola taza de tierra puede haber tantas bacterias como personas en el planeta: ¡unos ocho mil millones!",
                "Y son muy útiles: descomponen las hojas muertas y convierten la tierra en alimento para las plantas."],
     "grandes": {3: "8.000 MILLONES"}},
    {"titulo": "3. Algas en casas de cristal", "escena": esc_diatomeas, "tarjeta": "CAPÍTULO 3 · CASAS DE CRISTAL",
     "frases": ["Ahora saltamos dentro de una gota de agua de un estanque.",
                "Flotando a nuestro lado aparecen unas joyas transparentes con dibujos perfectos.",
                "Son diatomeas, unas algas diminutas formadas por una sola célula.",
                "Y lo más sorprendente: viven dentro de una cajita de cristal, hecha de sílice, el mismo material del vidrio.",
                "Cada especie tiene su propio diseño, y son las algas microscópicas más abundantes."],
     "grandes": {3: "¡DE CRISTAL!"}},
    {"titulo": "4. El oso de agua que volvió a la vida", "escena": esc_tardigrado, "tarjeta": "CAPÍTULO 4 · 30 AÑOS CONGELADO",
     "frases": ["Siguiente parada: un trocito de musgo traído de la Antártida.",
                "Aquí duerme un animal con ocho patitas regordetas: un tardígrado, también llamado oso de agua.",
                "Este musgo se recogió en mil novecientos ochenta y tres y pasó más de treinta años congelado, a veinte grados bajo cero.",
                "En dos mil catorce, unos científicos japoneses lo descongelaron… ¡y el tardígrado volvió a moverse!",
                "Y no solo eso: después puso diecinueve huevos, y de catorce nacieron crías.",
                "Pero la última parada es todavía más rara… porque la llevas siempre encima."],
     "grandes": {2: "30 AÑOS", 4: "19 HUEVOS"}},
    {"titulo": "5. Vecinos en tu cara", "escena": esc_cara, "tarjeta": "CAPÍTULO 5 · VECINOS EN TU CARA",
     "frases": ["Última parada: la piel de una cara humana. ¡Como la tuya!",
                "Lupín se asoma a un poro… y de dentro sale un bichito alargado con ocho patas.",
                "Es un ácaro llamado Démodex. Mide unas tres décimas de milímetro y vive en casi todas las personas.",
                "Pasa el día escondido en los poros y en las pestañas, comiendo la grasa que fabrica la piel.",
                "Y por la noche, mientras duermes, sale a pasear por tu cara para buscar pareja.",
                "Tranquilo: en casi todas las personas no causan ningún problema."],
     "grandes": {2: "0,3 mm", 4: "¡DE NOCHE!"}},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por el mundo invisible que nos rodea.",
                "Si te ha sorprendido, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ninguna aventura: cada día, una historia nueva llena de curiosidades.",
                "Lupín ya está recargando las pilas para la próxima aventura.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
