"""Inventos: el ascensor de seguridad. En 1854 (Nueva York, Crystal Palace) su inventor subió a la
plataforma, mandó cortar la cuerda… y el freno de seguridad (un muelle que se abre y engancha los
dientes de las guías) la paró en seco.

0-2,6 s   el ascensor (plataforma de madera con un señor de chistera y cajas) sube entre dos guías
          dentadas dentro de un gran pabellón de exposiciones; el público mira desde abajo.
2,6-5 s   arriba, colgando de una sola cuerda que pasa por una polea y baja hasta un torno.
5-6,7 s   un ayudante con un hacha se prepara… y corta la cuerda.
6,7-7,4 s la plataforma cae un poco…
7,4 s     REVELACION: el muelle de arriba se abre, sus garras se clavan en los dientes con chispas,
          destello dorado y zoom; el inventor levanta la chistera y el público aplaude.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.4    # el freno engancha: golpe musical
MUSICA = 2

CORTE = 6.7
rng = np.random.default_rng(1854)
POLVO = [(rng.uniform(0, W), rng.uniform(0, 1900), rng.uniform(2.5, 5.5), rng.uniform(15, 40), rng.uniform(0, 6.28)) for _ in range(34)]
CHISPAS = [(rng.uniform(-math.pi, math.pi), rng.uniform(160, 420), rng.uniform(4, 9)) for _ in range(18)]
CONFETI = [(rng.uniform(0, W), rng.uniform(1000, 1500), rng.uniform(0, 6.28), rng.uniform(90, 200),
            ["#ff5a5f", "#ffd23f", "#4fc3f7", "#7ed957", "#ff9f1c"][i % 5]) for i in range(30)]
PUBLICO = [(-20, "#c0392b", "#7a4a2a", 0.0, "bombin"), (120, "#2e86de", "#2b1d14", 0.7, "nada"),
           (250, "#8e44ad", "#c98a4b", 1.4, "cofia"), (390, "#16a085", "#3a2414", 2.1, "chistera"),
           (690, "#d35400", "#5a3a22", 0.4, "nada"), (830, "#27ae60", "#2b1d14", 1.1, "bombin"),
           (960, "#f39c12", "#7a4a2a", 1.8, "cofia"), (1100, "#34495e", "#c98a4b", 2.6, "nada")]

RAIL_L, RAIL_R = 330, 750          # caras interiores de las guías
SHEAVE = (576, 950, 36)            # polea: centro y radio
TORNO = (1010, 1730)               # torno donde acaba la cuerda


def py_plataforma(t):
    """Altura (y del suelo de la plataforma)."""
    y = lerp(1830, 1480, seg(t, 0, 2.6)) + 6 * math.sin(t * 2.2) * seg(t, 2.6, 3.4)
    if t > CORTE:
        k = clamp((t - CORTE) / (REVELACION - CORTE))
        y += 105 * k * k
        if t > REVELACION:   # rebote al frenar
            y += -9 * math.exp(-(t - REVELACION) * 7) * math.sin((t - REVELACION) * 40)
    return y


def muelle(t):
    """0 = arqueado (cuerda tensa), 1 = abierto (garras en los dientes)."""
    return seg(t, CORTE + 0.05, REVELACION)


def guias(t):
    s = []
    for x0, lado in ((RAIL_L - 52, -1), (RAIL_R, 1)):
        s.append(f"<rect x='{x0}' y='900' width='52' height='900' fill='#a8683a' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<rect x='{x0 + 12}' y='900' width='10' height='900' fill='#c48550'/>")
        # dientes de sierra en la cara interior
        cara = RAIL_L if lado < 0 else RAIL_R
        d = []
        for y in range(940, 1780, 34):
            d.append(f"M{cara} {y} L{cara - 18 * lado} {y + 26} L{cara} {y + 34}")
        s.append(f"<path d='{' '.join(d)}' fill='#8d9aa6' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # viga de arriba y polea
    s.append(f"<rect x='240' y='872' width='600' height='46' rx='8' fill='#8a5530' stroke='{INK}' stroke-width='{LW}'/>")
    cx, cy, r = SHEAVE
    giro = -(py_plataforma(t) - 1830) * 1.4
    s.append(f"<rect x='{cx - 10}' y='905' width='20' height='{cy - 905}' fill='#6b7680' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<g transform='translate({cx},{cy}) rotate({giro:.1f})'><circle r='{r}' fill='#9aa6b2' stroke='{INK}' stroke-width='{LW}'/>"
             + "".join(f"<line x1='0' y1='0' x2='0' y2='-{r - 8}' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in (0, 120, 240))
             + f"<circle r='9' fill='{INK}'/></g>")
    return "".join(s)


def cuerda(t, py, top_y):
    cx, cy, r = SHEAVE
    s = []
    x_izq = cx - r
    tx, ty = TORNO
    ax, ay = cx + r * 0.8, cy + r * 0.6        # punto donde la cuerda sale de la polea hacia el torno
    # punto de corte (sobre la diagonal)
    kc = 0.62
    cxp, cyp = lerp(ax, tx, kc), lerp(ay, ty, kc)
    col = "#d9b779"
    def linea(d, w=14):
        return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{w + 8}' stroke-linecap='round' stroke-linejoin='round'/>"
                f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>")
    arco = f"M{x_izq} {top_y:.0f} L{x_izq} {cy} A{r} {r} 0 0 1 {ax:.0f} {ay:.0f}"
    vib = 4 * math.sin(t * 31) * seg(t, 5.2, 6.0) * (1 - seg(t, 6.2, 6.7))
    if t < CORTE:
        s.append(linea(f"{arco} Q{(ax + tx) / 2 + vib:.0f} {(ay + ty) / 2:.0f} {tx} {ty}"))
    else:
        # lado de la plataforma: la cuerda corre por la polea y el extremo sube y latiguea
        k = seg(t, CORTE, CORTE + 1.1)
        wob = 26 * math.sin((t - CORTE) * 9) * math.exp(-(t - CORTE) * 1.2)
        ex, ey = lerp(cxp, ax + 150, k) + wob, lerp(cyp, ay + 250, k)
        mx, my = lerp((ax + cxp) / 2, ax + 40, k) - wob * 0.5, lerp((ay + cyp) / 2, ay + 170, k)
        s.append(linea(f"{arco} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}"))
        # lado del torno: el trozo cortado cae flojo
        caida = 140 * seg(t, CORTE, CORTE + 0.8)
        s.append(linea(f"M{tx} {ty} Q{lerp(cxp, tx, 0.5) - 10:.0f} {lerp(cyp, ty, 0.5) + caida * 0.6:.0f} {cxp + 25:.0f} {cyp + caida:.0f}"))
    # torno
    s.append(f"<rect x='{tx - 50}' y='{ty - 20}' width='110' height='70' rx='10' fill='#7b4a2a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='{tx}' cy='{ty}' r='34' fill='#b07a4a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='{tx}' cy='{ty}' r='10' fill='{INK}'/>")
    return "".join(s), (cxp, cyp)


def inventor(t):
    blink = 0.12 if (t % 2.9) > 2.76 else 1.0
    susto = seg(t, CORTE - 0.1, CORTE + 0.2) * (1 - seg(t, REVELACION + 0.15, REVELACION + 0.5))
    alegria = seg(t, REVELACION + 0.1, REVELACION + 0.5)
    sombrero = seg(t, REVELACION + 0.1, REVELACION + 0.6)
    bob = 3 * math.sin(t * 3.1)
    g = [f"<g transform='translate(-60,{bob:.1f})'>"]
    # piernas y zapatos
    for lx in (-24, 24):
        g.append(f"<rect x='{lx - 15}' y='-112' width='30' height='104' fill='#3b3a4a' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<ellipse cx='{lx + 6}' cy='-6' rx='26' ry='12' fill='#1c1c22' stroke='{INK}' stroke-width='6'/>")
    # brazo izquierdo (al costado, con bastón)
    g.append(f"<path d='M-46 -196 Q-70 -150 -66 -108' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>")
    g.append(f"<path d='M-46 -196 Q-70 -150 -66 -108' fill='none' stroke='#2f4b7c' stroke-width='18' stroke-linecap='round'/>")
    g.append(f"<line x1='-66' y1='-110' x2='-78' y2='-2' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<circle cx='-66' cy='-108' r='13' fill='#f2c39b' stroke='{INK}' stroke-width='6'/>")
    # levita
    g.append(f"<path d='M-50 -205 Q0 -222 50 -205 L62 -92 L-62 -92 Z' fill='#2f4b7c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-20 -212 L0 -150 L20 -212 Z' fill='#fdf6e3' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<path d='M-16 -208 L0 -198 L16 -208 L16 -190 L0 -198 L-16 -190 Z' fill='#c0392b' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    for by in (-170, -140, -112):
        g.append(f"<circle cx='8' cy='{by}' r='5' fill='#d4a017' stroke='{INK}' stroke-width='3'/>")
    # brazo derecho: sube la chistera en la revelación
    ang = lerp(20, -140, sombrero) + 8 * math.sin(t * 6) * alegria
    g.append(f"<g transform='translate(46,-196) rotate({ang:.1f})'>"
             f"<path d='M0 0 L0 82' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>"
             f"<path d='M0 0 L0 82' stroke='#2f4b7c' stroke-width='18' stroke-linecap='round'/>"
             f"<circle cx='0' cy='90' r='13' fill='#f2c39b' stroke='{INK}' stroke-width='6'/></g>")
    # cabeza
    g.append(f"<rect x='-14' y='-232' width='28' height='26' fill='#f2c39b' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-268' r='46' fill='#f2c39b' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-44 -262 Q-56 -230 -38 -226 M44 -262 Q56 -230 38 -226' fill='#8a8f99' stroke='{INK}' stroke-width='5'/>")
    for ex in (-17, 17):
        r_ojo = 13 + 4 * susto
        g.append(f"<g transform='translate({ex},-276) scale(1,{blink})'><circle r='{r_ojo:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='0' cy='{2 - 4 * susto:.1f}' r='6' fill='{INK}'/><circle cx='-2' cy='{-1 - 4 * susto:.1f}' r='2.2' fill='#fff'/></g>")
        g.append(f"<path d='M{ex - 12} {-298 - 8 * susto:.0f} Q{ex} {-304 - 10 * susto:.0f} {ex + 12} {-298 - 8 * susto:.0f}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # bigote y boca
    g.append(f"<path d='M-26 -246 Q-14 -258 0 -250 Q14 -258 26 -246 Q14 -240 0 -246 Q-14 -240 -26 -246 Z' fill='#8a8f99' stroke='{INK}' stroke-width='4'/>")
    if susto > 0.5:
        g.append(f"<ellipse cx='0' cy='-232' rx='9' ry='{8 + 5 * susto:.1f}' fill='#7a1f1f' stroke='{INK}' stroke-width='4'/>")
    else:
        w = lerp(10, 18, alegria)
        g.append(f"<path d='M{-w:.0f} -238 Q0 {-228 + 6 * alegria:.0f} {w:.0f} -238' fill='{'#7a1f1f' if alegria > 0.3 else 'none'}' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    # chistera: en la cabeza o en la mano levantada
    th = math.radians(ang)
    hx = lerp(0, 46 - 92 * math.sin(th), sombrero)
    hy = lerp(-310, -196 + 92 * math.cos(th) - 12, sombrero)
    hr = lerp(0, -14, sombrero) + 6 * math.sin(t * 6) * alegria
    g.append(f"<g transform='translate({hx:.1f},{hy:.1f}) rotate({hr:.1f})'>"
             f"<rect x='-30' y='-66' width='60' height='66' rx='4' fill='#1f1f26' stroke='{INK}' stroke-width='7'/>"
             f"<rect x='-30' y='-22' width='60' height='12' fill='#c0392b'/>"
             f"<rect x='-48' y='-6' width='96' height='14' rx='7' fill='#1f1f26' stroke='{INK}' stroke-width='7'/></g>")
    g.append("</g>")
    return "".join(g)


def plataforma(t, py):
    m = muelle(t)
    g = [f"<g transform='translate(540,{py:.1f})'>"]
    g.append(f"<ellipse cx='0' cy='54' rx='190' ry='18' fill='#000' opacity='0.18'/>")
    # postes laterales y travesaño
    for ux in (-182, 160):
        g.append(f"<rect x='{ux}' y='-392' width='22' height='400' fill='#b3773f' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<rect x='-196' y='-404' width='392' height='30' rx='6' fill='#9c6334' stroke='{INK}' stroke-width='{LW}'/>")
    # muelle de ballesta: arqueado con la cuerda tensa, se abre al cortarla
    bow = lerp(70, 8, m)
    reach = lerp(176, 206, m)      # hasta dónde llegan las garras
    g.append(f"<path d='M{-reach:.0f} -404 Q0 {-404 - 2 * bow:.0f} {reach:.0f} -404' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>")
    g.append(f"<path d='M{-reach:.0f} -404 Q0 {-404 - 2 * bow:.0f} {reach:.0f} -404' fill='none' stroke='#c7d0d8' stroke-width='10' stroke-linecap='round'/>")
    for sx in (-1, 1):
        g.append(f"<path d='M{sx * (reach - 6):.0f} -416 L{sx * (reach + 14):.0f} -400 L{sx * (reach - 6):.0f} -390 Z' fill='#e5b84a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<circle cx='0' cy='{-404 - bow:.0f}' r='14' fill='#6b7680' stroke='{INK}' stroke-width='6'/>")
    # suelo de la plataforma
    g.append(f"<rect x='-200' y='0' width='400' height='40' rx='6' fill='#c68a4f' stroke='{INK}' stroke-width='{LW}'/>")
    for bx in range(-150, 200, 70):
        g.append(f"<line x1='{bx}' y1='4' x2='{bx}' y2='36' stroke='#8a5530' stroke-width='5'/>")
    # cajas y barril
    g.append(f"<rect x='40' y='-110' width='120' height='110' rx='6' fill='#d9a35f' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M40 -110 L160 0 M160 -110 L40 0' stroke='#a8743a' stroke-width='8'/>")
    g.append(f"<rect x='60' y='-190' width='86' height='80' rx='6' fill='#e4b46e' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<line x1='60' y1='-150' x2='146' y2='-150' stroke='#a8743a' stroke-width='8'/>")
    g.append(f"<rect x='-180' y='-96' width='62' height='96' rx='16' fill='#a0522d' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<line x1='-180' y1='-66' x2='-118' y2='-66' stroke='#5a3a22' stroke-width='7'/><line x1='-180' y1='-30' x2='-118' y2='-30' stroke='#5a3a22' stroke-width='7'/>")
    g.append(inventor(t))
    g.append("</g>")
    return "".join(g)


def ayudante(t, corte_pt):
    """Ayudante con gorra que corta la cuerda con un hacha."""
    blink = 0.12 if (t % 3.3) > 3.18 else 1.0
    x, y = 930, 1800
    resp = 2 * math.sin(t * 2.4)
    # hacha: reposo -> levantada (5,0-6,4) -> golpe (6,4-6,7)
    sube = seg(t, 5.0, 6.3)
    golpe = seg(t, 6.38, CORTE)
    ang = lerp(lerp(40, -150, sube), -40, golpe) + 3 * math.sin(t * 9) * sube * (1 - golpe)
    g = [f"<g transform='translate({x},{y + resp:.1f})'>"]
    g.append(f"<ellipse cx='0' cy='4' rx='70' ry='12' fill='#000' opacity='0.18'/>")
    for lx in (-20, 20):
        g.append(f"<rect x='{lx - 14}' y='-100' width='28' height='96' fill='#5b4636' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<ellipse cx='{lx - 4}' cy='-4' rx='22' ry='11' fill='#2b1d14' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-46 -196 Q0 -206 46 -196 L52 -96 L-52 -96 Z' fill='#e67e22' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-30 -198 L-30 -96 M30 -198 L30 -96' stroke='#8e4a12' stroke-width='8'/>")
    g.append(f"<circle cx='0' cy='-246' r='40' fill='#e0a878' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-42 -256 Q0 -306 42 -256 L56 -250 L-42 -250 Z' fill='#5d6d7e' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for ex in (-26, -4):
        g.append(f"<g transform='translate({ex},-240) scale(1,{blink})'><circle r='9' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='-3' r='4.5' fill='{INK}'/></g>")
    g.append(f"<path d='M-28 -216 Q-14 -208 -2 -216' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    # brazos + hacha (gira desde el hombro)
    g.append(f"<g transform='translate(-30,-186) rotate({ang:.1f})'>"
             f"<path d='M0 0 L0 70' stroke='{INK}' stroke-width='28' stroke-linecap='round'/>"
             f"<path d='M0 0 L0 70' stroke='#e67e22' stroke-width='16' stroke-linecap='round'/>"
             f"<line x1='0' y1='60' x2='0' y2='200' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<line x1='0' y1='60' x2='0' y2='200' stroke='#b5835a' stroke-width='8' stroke-linecap='round'/>"
             f"<path d='M-4 170 L-58 150 Q-70 190 -58 222 L-4 206 Z' fill='#c7d0d8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<circle cx='0' cy='70' r='13' fill='#e0a878' stroke='{INK}' stroke-width='6'/></g>")
    g.append("</g>")
    # destello del golpe
    k = clamp((t - CORTE) / 0.35)
    if 0 < k < 1:
        cx, cy = corte_pt
        r = lerp(20, 110, k)
        g.append(f"<g opacity='{1 - k:.2f}'>" + "".join(
            f"<line x1='{cx + r * 0.4 * math.cos(a):.0f}' y1='{cy + r * 0.4 * math.sin(a):.0f}' x2='{cx + r * math.cos(a):.0f}' y2='{cy + r * math.sin(a):.0f}' stroke='#fff3a0' stroke-width='10' stroke-linecap='round'/>"
            for a in [i * math.pi / 4 for i in range(8)]) + "</g>")
    return "".join(g)


def publico(t):
    viva = seg(t, REVELACION + 0.05, REVELACION + 0.4)
    s = []
    for i, (x, ropa, pelo, fase, gorro) in enumerate(PUBLICO):
        y = 1880 + 6 * math.sin(t * 3 + fase) - 22 * viva * abs(math.sin(t * 7 + fase))
        g = [f"<g transform='translate({x},{y:.1f})'>"]
        # brazos arriba al aplaudir
        if viva > 0.05:
            for sx in (-1, 1):
                ay = lerp(30, -150, viva)
                g.append(f"<path d='M{sx * 40} 20 L{sx * (52 + 8 * math.sin(t * 12 + fase)):.0f} {ay:.0f}' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>"
                         f"<path d='M{sx * 40} 20 L{sx * (52 + 8 * math.sin(t * 12 + fase)):.0f} {ay:.0f}' stroke='{ropa}' stroke-width='18' stroke-linecap='round'/>")
        g.append(f"<path d='M-70 120 Q-70 0 0 0 Q70 0 70 120 Z' fill='{ropa}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<circle cx='0' cy='-50' r='46' fill='{pelo}' stroke='{INK}' stroke-width='{LW}'/>")
        if gorro == "bombin":
            g.append(f"<path d='M-36 -72 Q0 -128 36 -72 Z' fill='#2b2b33' stroke='{INK}' stroke-width='7'/><rect x='-50' y='-78' width='100' height='14' rx='7' fill='#2b2b33' stroke='{INK}' stroke-width='6'/>")
        elif gorro == "chistera":
            g.append(f"<rect x='-28' y='-150' width='56' height='70' rx='4' fill='#2b2b33' stroke='{INK}' stroke-width='7'/><rect x='-46' y='-86' width='92' height='14' rx='7' fill='#2b2b33' stroke='{INK}' stroke-width='6'/>")
        elif gorro == "cofia":
            g.append(f"<path d='M-52 -46 Q-52 -112 0 -112 Q52 -112 52 -46 Q0 -80 -52 -46 Z' fill='#f6e7d8' stroke='{INK}' stroke-width='7'/>")
        g.append("</g>")
        s.append("".join(g))
    return "".join(s)


def fondo(t, rev):
    s = []
    # pabellón de cristal y hierro: cielo claro tras grandes ventanales
    s.append(f"<rect width='{W}' height='{H}' fill='url(#cielo)'/>")
    # bóveda de cristal (arcos suaves)
    for i, cx in enumerate((180, 540, 900)):
        s.append(f"<path d='M{cx - 170} 980 L{cx - 170} 560 Q{cx} 330 {cx + 170} 560 L{cx + 170} 980' fill='{mix('#d8eef7', '#fff3cf', rev)}' stroke='{mix('#9fb8c6', '#e3c27a', rev)}' stroke-width='10'/>")
        for k in (-85, 0, 85):
            s.append(f"<line x1='{cx + k}' y1='{560 - (100 if k == 0 else 60)}' x2='{cx + k}' y2='980' stroke='{mix('#b7ccd8', '#ecd49a', rev)}' stroke-width='5'/>")
        for yy in (680, 820):
            s.append(f"<line x1='{cx - 170}' y1='{yy}' x2='{cx + 170}' y2='{yy}' stroke='{mix('#b7ccd8', '#ecd49a', rev)}' stroke-width='5'/>")
    # banderines
    sway = 10 * math.sin(t * 2)
    pts = []
    for i in range(12):
        x = i * 100 - 40
        y = 1010 + 30 * math.sin(i * 1.3) * 0 + 24 * abs(math.sin((i % 3) * 1.05)) + sway * math.sin(i)
        pts.append((x, y))
    s.append(f"<path d='M{-40} 1000 " + " ".join(f"L{x} {y:.0f}" for x, y in pts) + f"' fill='none' stroke='{INK}' stroke-width='4' opacity='0.5'/>")
    cols = ["#ff5a5f", "#ffd23f", "#4fc3f7", "#7ed957"]
    for i, (x, y) in enumerate(pts[:-1]):
        nx, ny = pts[i + 1]
        mx, my = (x + nx) / 2, (y + ny) / 2
        s.append(f"<path d='M{x + 12} {y:.0f} L{nx - 12} {ny:.0f} L{mx:.0f} {my + 50:.0f} Z' fill='{cols[i % 4]}' stroke='{INK}' stroke-width='4' stroke-linejoin='round' opacity='0.9'/>")
    # pared baja y suelo de tablones
    s.append(f"<rect x='0' y='980' width='{W}' height='800' fill='{mix('#e9d3b0', '#f6dfb4', rev)}'/>")
    s.append(f"<rect x='0' y='980' width='{W}' height='26' fill='#b98c5a' stroke='{INK}' stroke-width='6'/>")
    for x in (60, 1020):
        s.append(f"<rect x='{x - 26}' y='1006' width='52' height='780' fill='#cfb08a' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='0' y='1770' width='{W}' height='150' fill='#b07a4a' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(-40, W + 80, 120):
        s.append(f"<line x1='{x}' y1='1774' x2='{x - 60}' y2='1920' stroke='#8a5a32' stroke-width='6'/>")
    return "".join(s)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.8)
    flash = clamp(1 - (t - REVELACION) / 0.6) if t >= REVELACION else 0
    py = py_plataforma(t)
    defs = (f"<linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'>"
            f"<stop offset='0' stop-color='{mix('#8fc9e8', '#ffcf6e', rev)}'/>"
            f"<stop offset='1' stop-color='{mix('#e4f3fa', '#fff1cc', rev)}'/></linearGradient>"
            f"<radialGradient id='brillo'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.95'/>"
            f"<stop offset='0.5' stop-color='#ffd23f' stop-opacity='0.45'/><stop offset='1' stop-color='#ffb020' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>"]
    z = 1 + 0.15 * seg(t, REVELACION, REVELACION + 0.8)
    zx, zy = 540, py - 300
    s.append(f"<g transform='translate({zx:.1f},{zy:.1f}) scale({z:.4f}) translate({-zx:.1f},{-zy:.1f})'>")
    s.append(fondo(t, rev))
    # rayos dorados detrás del ascensor en la revelación
    if rev > 0:
        cx, cy = 540, py - 230
        rot = t * 14
        rays = "".join(f"<path d='M0 0 L{900 * math.cos(math.radians(a - 6)):.0f} {900 * math.sin(math.radians(a - 6)):.0f} "
                       f"L{900 * math.cos(math.radians(a + 6)):.0f} {900 * math.sin(math.radians(a + 6)):.0f} Z' fill='#fff2a8'/>"
                       for a in range(0, 360, 30))
        s.append(f"<g transform='translate({cx},{cy:.0f}) rotate({rot:.1f})' opacity='{0.45 * rev:.2f}'>{rays}</g>")
        s.append(f"<circle cx='{cx}' cy='{cy:.0f}' r='{lerp(200, 520, rev):.0f}' fill='url(#brillo)' opacity='{rev:.2f}'/>")
    s.append(guias(t))
    rope, corte_pt = cuerda(t, py, py - 404 - lerp(70, 8, muelle(t)))
    s.append(rope)
    s.append(plataforma(t, py))
    # chispas en las garras al frenar
    if t > REVELACION - 0.05:
        k = clamp((t - REVELACION + 0.05) / 0.9)
        for sx in (-1, 1):
            gx, gy = 540 + sx * 214, py - 404
            for a, v, r in CHISPAS:
                d = v * k
                x = gx + sx * abs(d * math.cos(a)); y = gy + d * math.sin(a) + 300 * k * k
                s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * (1 - k) + 1:.1f}' fill='#ffd23f' stroke='#ff8a00' stroke-width='2' opacity='{1 - k:.2f}'/>")
    # confeti tras la revelación
    if t > REVELACION:
        k = t - REVELACION
        for x, y, ph, sp, c in CONFETI:
            yy = y - 500 + sp * k * 1.6
            if yy > 1000:
                s.append(f"<rect x='{x + 30 * math.sin(k * 3 + ph):.0f}' y='{yy:.0f}' width='16' height='10' fill='{c}' transform='rotate({(k * 200 + ph * 60) % 360:.0f} {x:.0f} {yy:.0f})'/>")
    s.append(ayudante(t, corte_pt))
    s.append(publico(t))
    # motas de luz flotando
    for x, y, r, sp, ph in POLVO:
        yy = (y - t * sp) % 900 + 1000
        s.append(f"<circle cx='{x + 14 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fffbe6' opacity='0.45'/>")
    s.append("</g>")
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff8dc' opacity='{0.6 * flash:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
