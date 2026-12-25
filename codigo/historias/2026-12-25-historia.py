"""Episodio: "La historia secreta de los juguetes" con Peonzín, una peonza de madera viajera del tiempo
(personaje original). Especial de Navidad.

Datos (verificados el 25-12-2026):
- Osito Teddy: en noviembre de 1902, cerca de Onward (Misisipi), los ayudantes del presidente Theodore Roosevelt
  acorralaron un oso negro y lo ataron a un sauce para que él le disparara; Roosevelt se negó por parecerle
  muy antideportivo. El dibujante Clifford Berryman lo publicó en el Washington Post (16-11-1902) y Morris
  Michtom, dueño de una tienda de dulces de Brooklyn que con su mujer Rose cosía animales de peluche, hizo un
  osito; tras recibir permiso de Roosevelt para usar su nombre lo llamó «Teddy's Bear» (NPS, Theodore Roosevelt
  Birthplace «The Story of the Teddy Bear»; Smithsonian Magazine 2025).
- Mr. Potato Head: lo inventó George Lerner en 1949 y Hasbro lo lanzó en 1952; al principio eran solo piezas
  de plástico con pinchos para clavar en una patata (u otra verdura) de verdad. El 30-04-1952 fue el primer
  juguete anunciado en televisión; vendió más de un millón de cajas el primer año. En 1964 Hasbro añadió una
  cabeza y un cuerpo de plástico, entre otras cosas por las quejas de padres que encontraban verdura podrida en
  casa (PBS American Experience «Mr. Potato Head»; Wikipedia «Mr. Potato Head»).
- Masilla saltarina (Silly Putty): nació en la Segunda Guerra Mundial, cuando se buscaba un sustituto del
  caucho; químicos de General Electric y Dow Corning mezclaron aceite de silicona y ácido bórico. Rebota, se
  estira despacio como un líquido y se rompe con un tirón. En 1968 los astronautas del Apolo 8 la llevaron en
  huevos de plata a la órbita de la Luna (Science History Institute «A Successful Failure»; Wikipedia «Silly
  Putty»).
- Monopoly de la gran fuga: en la Segunda Guerra Mundial el servicio secreto británico (MI9), con el fabricante
  John Waddington Ltd., escondió en el tablero de Monopoly mapas de seda, una brújula y pequeñas limas para los
  prisioneros británicos de los campos alemanes. La seda no hace ruido al desplegarla y no se rompe ni se
  deshace con el agua tan fácilmente como el papel (ABC News 2009; Mental Floss; UCSB Geography «Monopoly, Maps,
  and the Great Escape»).
- Cubo de Rubik: lo inventó Ernő Rubik, joven profesor de diseño, en Budapest en 1974; tardó un mes entero en
  resolverlo por primera vez. Tiene más de 43 trillones de combinaciones (43.252.003.274.489.856.000): a una por
  segundo serían unos 1,37 billones de años, unas 100 veces la edad del universo, 13.800 millones de años
  (Smithsonian Magazine 2020; Quartz 2017; NASA LAMBDA «Age of the Universe»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-25-historia"
TITULO = "La historia secreta de los juguetes"
VOZ = "ef_dora"
VELOCIDAD = 0.95
MUSICA = 73

W, H = 1920, 1080
rng = np.random.default_rng(1225)
NIEVE = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 7), rng.uniform(25, 55)) for _ in range(60)]
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4), rng.uniform(0, 6.28)) for _ in range(110)]
CONFETI = [(rng.uniform(-1, 1), rng.uniform(0.6, 1.4), rng.uniform(0, 6.28), int(rng.integers(0, 6))) for _ in range(46)]
COLC = ["#e8453c", "#ffd23f", "#3b7dd8", "#3fb56a", "#ff8ad0", "#ff9a2e"]
MINI = [(rng.uniform(0, 6.28), rng.uniform(0.35, 1.0), rng.uniform(0.5, 1.2), int(rng.integers(0, 999))) for _ in range(34)]
CUBO_COL = ["#ffffff", "#ffd23f", "#e8453c", "#ff9a2e", "#3b7dd8", "#3fb56a"]


# ================= piezas comunes =================
def cielo(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def estrellas(t, op=1.0, ymax=H):
    return "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fffbe0' opacity='{op * (0.55 + 0.45 * math.sin(t * 2 + f)):.2f}'/>"
                   for x, y, r, f in ESTRELLAS if y < ymax)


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


def confeti(cx, cy, k, t, alcance=520):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for dx, v, f, c in CONFETI:
        x = cx + dx * alcance * k * v
        y = cy - 620 * v * k + 900 * k * k
        a = (t * 400 + f * 57) % 360
        s.append(f"<rect x='-9' y='-5' width='18' height='10' fill='{COLC[c]}' stroke='{INK}' stroke-width='2' "
                 f"transform='translate({x:.0f},{y:.0f}) rotate({a:.0f})' opacity='{1 - k * k:.2f}'/>")
    return "".join(s)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def lupa(cx, cy, r, k, contenido, borde="#ffd23f"):
    if k <= 0:
        return ""
    rr = r * (0.3 + 0.7 * ease(k))
    cid = f"lp{int(cx)}{int(cy)}"
    return (f"<g opacity='{min(1, k * 2):.2f}'><defs><clipPath id='{cid}'><circle cx='{cx}' cy='{cy}' r='{rr:.0f}'/></clipPath></defs>"
            f"<circle cx='{cx}' cy='{cy + 10}' r='{rr + 14:.0f}' fill='#000' opacity='0.18'/>"
            f"<g clip-path='url(#{cid})'><g transform='translate({cx},{cy}) scale({rr / r:.3f}) translate({-cx},{-cy})'>{contenido}</g></g>"
            f"<circle cx='{cx}' cy='{cy}' r='{rr:.0f}' fill='none' stroke='{INK}' stroke-width='22'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{rr:.0f}' fill='none' stroke='{borde}' stroke-width='10'/></g>")


def portal(cx, cy, k, t):
    """Remolino de viaje en el tiempo."""
    if k <= 0:
        return ""
    s = []
    for i in range(6):
        r = (60 + i * 55) * ease(k)
        s.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{r:.0f}' ry='{r * 0.85:.0f}' fill='none' stroke='{['#ffd23f', '#ff8ad0', '#7ad8ff'][i % 3]}' "
                 f"stroke-width='{14 - i:.0f}' stroke-dasharray='{60 + i * 10} 40' transform='rotate({(t * (160 - i * 18) + i * 40) % 360:.0f},{cx},{cy})' opacity='{0.85 * k:.2f}'/>")
    return "".join(s)


# ================= Peonzín, la peonza viajera =================
CUERPO = "M-120 -40 C-124 -100 -70 -118 0 -118 C70 -118 124 -100 120 -40 C114 20 60 70 14 108 L0 116 L-14 108 C-60 70 -114 20 -120 -40 Z"


def peonzin(x, y, s, t, ang=0.0, guino=False, mira=(0.0, 0.0), boca="sonrisa", giro=1.0, estela=True, sombra=False):
    """Peonzín: peonza de madera con franjas roja, azul y amarilla, botón rojo arriba, punta de metal y ojos grandes."""
    parp = 0.1 if (t % 3.4) < 0.13 or guino else 1.0
    ang += 5 * math.sin(t * 3.1)
    g = []
    if estela:
        for i in range(9):
            k = ((t * 1.3 + i / 9) % 1)
            ex = x - s * (150 + k * 300); ey = y + s * (40 + 40 * math.sin(t * 3 + i)) + k * 20 * s
            e = (15 - 9 * k) * s
            g.append(f"<path d='M{ex:.0f} {ey - e:.0f} L{ex + e * 0.35:.0f} {ey:.0f} L{ex:.0f} {ey + e:.0f} L{ex - e * 0.35:.0f} {ey:.0f} Z' "
                     f"fill='#fff3a0' opacity='{0.9 * (1 - k):.2f}'/>")
    g.append(f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>")
    if sombra:
        g.append("<ellipse cx='0' cy='160' rx='90' ry='14' fill='#000' opacity='0.18'/>")
    # remolinos alrededor de la punta
    for i in range(2):
        a0 = (t * 900 * giro + i * 180) % 360
        g.append(f"<ellipse cx='0' cy='{128 + i * 10}' rx='{56 - i * 14}' ry='10' fill='none' stroke='#ffffff' stroke-width='5' "
                 f"stroke-dasharray='70 60' stroke-dashoffset='{a0:.0f}' opacity='0.75'/>")
    g.append(f"<path d='M-15 104 L0 150 L15 104 Z' fill='#c3cad3' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # botón de arriba
    g.append(f"<rect x='-16' y='-150' width='32' height='40' rx='10' fill='#e8453c' stroke='{INK}' stroke-width='6'/>"
             f"<ellipse cx='0' cy='-150' rx='16' ry='7' fill='#ff7a6e' stroke='{INK}' stroke-width='5'/>")
    # cuerpo con franjas y rayas que giran
    g.append(f"<defs><clipPath id='pzc'><path d='{CUERPO}'/></clipPath></defs>")
    g.append(f"<g clip-path='url(#pzc)'><path d='{CUERPO}' fill='#f0b56a'/>"
             "<rect x='-130' y='-104' width='260' height='12' fill='#ffd23f'/>"
             "<rect x='-130' y='-6' width='260' height='26' fill='#e8453c'/>"
             "<rect x='-130' y='34' width='260' height='14' fill='#3b7dd8'/>"
             "<rect x='-130' y='62' width='260' height='10' fill='#3fb56a'/>")
    fase = t * 2.2 * giro
    for i in range(10):
        th = 2 * math.pi * (i / 10 + fase)
        c = math.cos(th)
        if c > 0:
            xs = 122 * math.sin(th)
            g.append(f"<path d='M{xs:.0f} -120 Q{xs * 0.95:.0f} 0 {xs * 0.12:.0f} 116' fill='none' stroke='#b36a2c' stroke-width='6' opacity='{0.45 * c:.2f}'/>")
    g.append("<path d='M-96 -70 Q-92 -100 -50 -106' fill='none' stroke='#fff5dc' stroke-width='12' stroke-linecap='round' opacity='0.7'/></g>")
    g.append(f"<path d='{CUERPO}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cara
    dx, dy = mira
    for ex in (-40, 40):
        g.append(f"<g transform='translate({ex},-62) scale(1,{parp})'><ellipse rx='24' ry='28' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{dx * 8:.0f}' cy='{dy * 8 + 2:.0f}' r='13' fill='#1e2a38'/><circle cx='{dx * 8 - 5:.0f}' cy='{dy * 8 - 4:.0f}' r='5' fill='#fff'/></g>")
    g.append("<circle cx='-78' cy='-30' r='11' fill='#ff8a8a' opacity='0.85'/><circle cx='78' cy='-30' r='11' fill='#ff8a8a' opacity='0.85'/>")
    if boca == "o":
        g.append(f"<ellipse cx='0' cy='-24' rx='11' ry='13' fill='#7a1f1a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-20 -32 Q0 -10 20 -32' fill='#7a1f1a' stroke='{INK}' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


# ================= salón de Navidad =================
def arbol_navidad(x, base, s, t):
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>",
         f"<rect x='-30' y='-70' width='60' height='74' fill='#7a4a2a' stroke='{INK}' stroke-width='7'/>",
         f"<path d='M-70 4 L70 4 L56 -40 L-56 -40 Z' fill='#e8453c' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"]
    capas = ((250, -60, 190), (205, -190, 180), (155, -310, 170), (100, -420, 160))
    for w, y0, h in capas:
        g.append(f"<path d='M{-w} {y0} Q{-w * 0.5} {y0 - 22} 0 {y0 - 6} Q{w * 0.5} {y0 - 22} {w} {y0} L0 {y0 - h} Z' fill='#2f8a4e' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>")
    for w, y0, h in capas:   # guirnaldas
        g.append(f"<path d='M{-w * 0.75:.0f} {y0 - h * 0.22:.0f} Q0 {y0 - h * 0.05:.0f} {w * 0.75:.0f} {y0 - h * 0.3:.0f}' fill='none' stroke='#ffd23f' stroke-width='9' stroke-linecap='round'/>")
    k = 0
    for w, y0, h in capas:   # luces que parpadean
        for i in range(6):
            u = (i + 0.5) / 6
            lx = lerp(-w * 0.8, w * 0.8, u); ly = y0 - 18 - 30 * math.sin(u * math.pi) * 0.3
            on = 0.5 + 0.5 * math.sin(t * 4 + k * 1.7)
            c = COLC[k % 6]
            g.append(f"<circle cx='{lx:.0f}' cy='{ly:.0f}' r='22' fill='{c}' opacity='{0.3 * on:.2f}'/>"
                     f"<circle cx='{lx:.0f}' cy='{ly:.0f}' r='10' fill='{mix(c, '#ffffff', 0.3 * on)}' stroke='{INK}' stroke-width='4'/>")
            k += 1
    g.append(f"<g transform='translate(0,-590) rotate({6 * math.sin(t * 2):.1f})'>"
             f"<circle r='60' fill='#fff3a0' opacity='{0.3 + 0.15 * math.sin(t * 3):.2f}'/>"
             f"<path d='M0 -46 L13 -14 L46 -14 L19 6 L29 40 L0 20 L-29 40 L-19 6 L-46 -14 L-13 -14 Z' fill='#ffd23f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    g.append("</g>")
    return "".join(g)


def regalo(x, y, w, h, col, cinta, tapa=0.0, ang_tapa=0.0):
    """Caja de regalo con base en (x,y) (centro abajo)."""
    g = [f"<rect x='{x - w / 2:.0f}' y='{y - h:.0f}' width='{w}' height='{h}' fill='{col}' stroke='{INK}' stroke-width='7'/>",
         f"<rect x='{x - 12:.0f}' y='{y - h:.0f}' width='24' height='{h}' fill='{cinta}' stroke='{INK}' stroke-width='4'/>"]
    ty = y - h - tapa
    g.append(f"<g transform='rotate({ang_tapa:.1f},{x:.0f},{ty:.0f})'>"
             f"<rect x='{x - w / 2 - 12:.0f}' y='{ty - 30:.0f}' width='{w + 24}' height='32' fill='{mix(col, '#ffffff', 0.15)}' stroke='{INK}' stroke-width='7'/>"
             f"<rect x='{x - 12:.0f}' y='{ty - 30:.0f}' width='24' height='32' fill='{cinta}' stroke='{INK}' stroke-width='4'/>"
             f"<path d='M{x:.0f} {ty - 30:.0f} Q{x - 50:.0f} {ty - 80:.0f} {x - 40:.0f} {ty - 34:.0f} Z M{x:.0f} {ty - 30:.0f} Q{x + 50:.0f} {ty - 80:.0f} {x + 40:.0f} {ty - 34:.0f} Z' "
             f"fill='{cinta}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    return "".join(g)


def salon(t, idg="sal", ax=1500):
    s = [cielo(idg, "#f6d39a", "#e9b877")]
    for i in range(0, W, 120):   # papel pintado
        s.append(f"<rect x='{i}' y='0' width='60' height='820' fill='#f9dfae' opacity='0.55'/>")
    # ventana con nieve
    s.append(f"<rect x='140' y='210' width='420' height='400' rx='14' fill='#1d3a72' stroke='{INK}' stroke-width='{LW}'/>")
    s.append("<defs><clipPath id='vent'><rect x='150' y='220' width='400' height='380'/></clipPath></defs><g clip-path='url(#vent)'>"
             f"<path d='M150 540 Q300 500 560 530 L560 600 L150 600 Z' fill='#eef4ff' stroke='{INK}' stroke-width='5'/>")
    for x0, y0, r, v in NIEVE[:30]:
        xx = 150 + (x0 % 400); yy = 220 + (y0 + t * v) % 380
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{r * 0.8:.1f}' fill='#ffffff'/>")
    s.append("</g>")
    s.append(f"<path d='M350 210 L350 610 M140 410 L560 410' stroke='{INK}' stroke-width='12'/><path d='M350 210 L350 610 M140 410 L560 410' stroke='#f2e6d0' stroke-width='5'/>")
    s.append(f"<rect x='120' y='600' width='460' height='26' rx='6' fill='#c98a4b' stroke='{INK}' stroke-width='6'/>")
    # suelo de madera y alfombra
    s.append(f"<rect x='0' y='820' width='{W}' height='260' fill='#b9773f' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(0, W, 210):
        s.append(f"<line x1='{i}' y1='820' x2='{i - 60}' y2='1080' stroke='#8f5a2c' stroke-width='5'/>")
    s.append(f"<ellipse cx='900' cy='930' rx='560' ry='80' fill='#c0392b' stroke='{INK}' stroke-width='7'/>"
             "<ellipse cx='900' cy='930' rx='470' ry='58' fill='none' stroke='#ffd23f' stroke-width='6' stroke-dasharray='22 14'/>")
    s.append(arbol_navidad(ax, 830, 1.0, t))
    s.append(regalo(ax - 210, 870, 130, 110, "#3b7dd8", "#ffd23f"))
    s.append(regalo(ax + 200, 880, 160, 90, "#3fb56a", "#e8453c"))
    s.append(regalo(ax + 320, 890, 100, 120, "#ff8ad0", "#ffffff"))
    return "".join(s)


# ================= capítulo 0: gancho =================
def mini_cubo(cx, cy, a, semilla=0, resuelto=False, op=1.0):
    r = np.random.default_rng(semilla)
    if resuelto:
        top, izq, der = [0] * 9, [5] * 9, [2] * 9
    else:
        top, izq, der = (list(r.integers(0, 6, 9)) for _ in range(3))
    return cubo(cx, cy, a, top, izq, der, op=op)


def cubo(cx, cy, a, top, izq, der, op=1.0):
    """Cubo de colores 3x3 en perspectiva isométrica; (cx,cy) = esquina delantera de arriba."""
    ex = (a * 0.866, a * 0.5); ez = (-a * 0.866, a * 0.5)
    B = (cx, cy - a)
    def pt(o, u, v, du, dv):
        return (o[0] + u * du[0] + v * dv[0], o[1] + u * du[1] + v * dv[1])
    caras = [(B, ex, ez, top), ((cx, cy), (-ex[0], -ex[1]), (0, a), izq), ((cx, cy), (-ez[0], -ez[1]), (0, a), der)]
    g = [f"<g opacity='{op:.2f}'>"]
    for o, du, dv, cols in caras:
        p = [pt(o, 0, 0, du, dv), pt(o, 1, 0, du, dv), pt(o, 1, 1, du, dv), pt(o, 0, 1, du, dv)]
        g.append(f"<path d='M{p[0][0]:.0f} {p[0][1]:.0f} L{p[1][0]:.0f} {p[1][1]:.0f} L{p[2][0]:.0f} {p[2][1]:.0f} L{p[3][0]:.0f} {p[3][1]:.0f} Z' "
                 f"fill='#1c1a22' stroke='{INK}' stroke-width='{max(3, a * 0.04):.0f}' stroke-linejoin='round'/>")
        sombra = 0.0 if cols is top else (0.12 if cols is izq else 0.22)
        for i in range(3):
            for j in range(3):
                e = 0.06
                q = [pt(o, (i + e) / 3, (j + e) / 3, du, dv), pt(o, (i + 1 - e) / 3, (j + e) / 3, du, dv),
                     pt(o, (i + 1 - e) / 3, (j + 1 - e) / 3, du, dv), pt(o, (i + e) / 3, (j + 1 - e) / 3, du, dv)]
                c = mix(CUBO_COL[int(cols[j * 3 + i]) % 6], "#000000", sombra)
                g.append(f"<path d='M{q[0][0]:.0f} {q[0][1]:.0f} L{q[1][0]:.0f} {q[1][1]:.0f} L{q[2][0]:.0f} {q[2][1]:.0f} L{q[3][0]:.0f} {q[3][1]:.0f} Z' fill='{c}'/>")
    g.append("</g>")
    return "".join(g)


def esc_intro(t, dur, m):
    s = [salon(t, "sal0")]
    # regalo grande que se abre de golpe en el fotograma 0
    tapa = lerp(0, 380, seg(t, 0.0, 0.7)) - lerp(0, 380, seg(t, 0.9, 1.6))
    s.append(regalo(900, 900, 300, 210, "#e8453c", "#ffd23f", tapa=max(0, tapa), ang_tapa=-25 * seg(t, 0, 0.7) * (1 - seg(t, 0.9, 1.6))))
    s.append(confeti(900, 680, seg(t, 0.05, 2.6), t, 760))
    # adelanto: el cubo de colores brilla bajo el árbol (frase 2)
    k = seg(t, m[2] - 0.2, m[2] + 0.8) * (1 - seg(t, m[3] - 0.2, m[3] + 0.4))
    if k > 0:
        cx, cy = 1450, 760
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{120 + 10 * math.sin(t * 6):.0f}' fill='#fff3a0' opacity='{0.45 * k:.2f}'/>")
        s.append(mini_cubo(cx, cy, 70 * (0.6 + 0.4 * k), int(t * 5)))
        s.append(destellos(cx, cy - 40, (t - m[2]) % 1.0, 10, 140))
    # Peonzín sale del regalo girando, saluda y al final salta al remolino
    sale = seg(t, 0.15, 1.4)
    viaje = seg(t, m[3] + 1.0, dur + 0.2)
    px = 900 + lerp(0, -330, seg(t, 1.6, 3.2)) + lerp(0, 760, viaje)
    py = lerp(820, 470, sale) + 16 * math.sin(t * 2.4) - lerp(0, 60, viaje)
    sc = lerp(0.6, 1.05, sale) * (1 - 0.8 * viaje)
    s.append(portal(1450, 420, seg(t, m[3], m[3] + 1.2), t))
    s.append(peonzin(px, py, sc, t, ang=lerp(0, 25, viaje), boca="o" if t < m[1] else "sonrisa", giro=1 + 2 * viaje,
                     guino=(m[3] + 0.2 < t < m[3] + 0.6), mira=(0.9, -0.3) if m[2] < t < m[3] else (0, 0)))
    return "".join(s)


# ================= capítulo 1: el osito del presidente =================
def arbol_otono(x, base, s, col="#e88a2e"):
    return (f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"
            f"<path d='M-18 0 L-12 -150 L12 -150 L18 0 Z' fill='#7a4a2a' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='0' cy='-200' r='90' fill='{col}' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='-60' cy='-150' r='60' fill='{col}' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='60' cy='-150' r='60' fill='{col}' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='-20' cy='-215' r='30' fill='{mix(col, '#ffffff', 0.25)}'/></g>")


def sauce(x, base, t):
    g = [f"<path d='M{x - 40} {base} Q{x - 30} {base - 200} {x - 10} {base - 380} L{x + 30} {base - 380} Q{x + 40} {base - 200} {x + 50} {base} Z' "
         f"fill='#7a4a2a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<ellipse cx='{x + 10}' cy='{base - 420}' rx='230' ry='110' fill='#9fbf4a' stroke='{INK}' stroke-width='{LW}'/>"]
    for i in range(16):   # ramas que cuelgan
        bx = x - 210 + i * 28
        sw = 10 * math.sin(t * 1.3 + i)
        largo = 170 + (i * 47) % 120
        g.append(f"<path d='M{bx} {base - 430} Q{bx + sw:.0f} {base - 430 + largo / 2:.0f} {bx + sw * 1.6:.0f} {base - 430 + largo}' fill='none' stroke='{INK}' stroke-width='13' stroke-linecap='round'/>"
                 f"<path d='M{bx} {base - 430} Q{bx + sw:.0f} {base - 430 + largo / 2:.0f} {bx + sw * 1.6:.0f} {base - 430 + largo}' fill='none' stroke='{['#c6d65a', '#b5cc48', '#d8de6a'][i % 3]}' stroke-width='7' stroke-linecap='round'/>")
    return "".join(g)


def oso_negro(x, y, s, t, triste=1.0, cabeza=0.0):
    """Oso negro americano de perfil mirando a la izquierda: cuerpo robusto, hocico claro, orejas redondas."""
    parp = 0.12 if (t % 3.9) < 0.14 else 1.0
    pc = "#2e2826"; osc = "#1f1a19"
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({-s:.3f},{s:.3f})'>",
         "<ellipse cx='0' cy='150' rx='210' ry='18' fill='#000' opacity='0.15'/>"]
    for lx in (-125, 85):   # patas de detrás (lejanas)
        g.append(f"<rect x='{lx}' y='30' width='52' height='118' rx='22' fill='{osc}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='-178' cy='-30' r='22' fill='{pc}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-190 10 Q-200 -80 -90 -95 Q20 -120 110 -90 Q190 -70 190 20 Q180 90 60 95 Q-60 100 -150 90 Q-190 70 -190 10 Z' fill='{pc}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("<path d='M-120 -70 Q-20 -100 90 -78' fill='none' stroke='#4a403c' stroke-width='12' stroke-linecap='round'/>")
    for lx in (-160, 115):   # patas de delante (cercanas)
        g.append(f"<rect x='{lx}' y='40' width='58' height='112' rx='24' fill='{pc}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M{lx + 6} 146 L{lx + 52} 146' stroke='#d8cfc4' stroke-width='5'/>")
    # cabeza
    g.append(f"<g transform='rotate({cabeza:.1f},180,-40)'>")
    for ox in (170, 222):
        g.append(f"<circle cx='{ox}' cy='-118' r='24' fill='{pc}' stroke='{INK}' stroke-width='7'/><circle cx='{ox}' cy='-116' r='11' fill='#5a4a44'/>")
    g.append(f"<path d='M140 -60 Q150 -125 215 -118 Q268 -112 275 -60 Q300 -55 320 -40 Q330 -10 300 0 Q250 20 180 10 Q130 0 140 -60 Z' fill='{pc}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M262 -62 Q300 -58 322 -40 Q332 -12 300 -2 Q268 6 252 -20 Q246 -50 262 -62 Z' fill='#b88a5e' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='318' cy='-38' rx='13' ry='10' fill='#111'/>")
    g.append(f"<path d='M285 -8 Q300 -4 312 -12' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<g transform='translate(232,-66) scale(1,{parp})'><circle r='12' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='3' cy='1' r='6' fill='#111'/></g>")
    ceja = lerp(-6, 10, triste)
    g.append(f"<path d='M216 {-86 - ceja * 0.3:.0f} L250 {-86 + ceja:.0f}' stroke='#d8cfc4' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g></g>")
    return "".join(g)


def osito(x, y, s, t, ang=0.0):
    """Osito de peluche sentado, de frente, con lazo rojo."""
    parp = 0.12 if (t % 3.1) < 0.13 else 1.0
    c = "#c98a4b"; cl = "#e9c08a"
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<ellipse cx='-55' cy='120' rx='42' ry='34' fill='{c}' stroke='{INK}' stroke-width='7'/><ellipse cx='55' cy='120' rx='42' ry='34' fill='{c}' stroke='{INK}' stroke-width='7'/>"
            f"<ellipse cx='-55' cy='124' rx='22' ry='18' fill='{cl}'/><ellipse cx='55' cy='124' rx='22' ry='18' fill='{cl}'/>"
            f"<ellipse cx='0' cy='60' rx='85' ry='80' fill='{c}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='0' cy='70' rx='45' ry='45' fill='{cl}'/>"
            f"<ellipse cx='-88' cy='40' rx='26' ry='50' fill='{c}' stroke='{INK}' stroke-width='7' transform='rotate(25,-88,40)'/>"
            f"<ellipse cx='88' cy='40' rx='26' ry='50' fill='{c}' stroke='{INK}' stroke-width='7' transform='rotate(-25,88,40)'/>"
            f"<circle cx='-62' cy='-118' r='30' fill='{c}' stroke='{INK}' stroke-width='7'/><circle cx='62' cy='-118' r='30' fill='{c}' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='-62' cy='-118' r='14' fill='{cl}'/><circle cx='62' cy='-118' r='14' fill='{cl}'/>"
            f"<circle cx='0' cy='-60' r='80' fill='{c}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='0' cy='-30' rx='36' ry='28' fill='{cl}' stroke='{INK}' stroke-width='5'/>"
            f"<ellipse cx='0' cy='-42' rx='13' ry='9' fill='#3a2626'/>"
            f"<path d='M-14 -18 Q0 -6 14 -18' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
            f"<g transform='translate(-30,-78) scale(1,{parp})'><circle r='9' fill='#1e2a38'/><circle cx='-3' cy='-3' r='3' fill='#fff'/></g>"
            f"<g transform='translate(30,-78) scale(1,{parp})'><circle r='9' fill='#1e2a38'/><circle cx='-3' cy='-3' r='3' fill='#fff'/></g>"
            f"<path d='M0 6 L-38 -12 L-38 24 Z M0 6 L38 -12 L38 24 Z' fill='#e8453c' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='6' r='9' fill='#ff6b5e' stroke='{INK}' stroke-width='4'/></g>")


def periodico(x, y, s, ang, op=1.0):
    lineas = "".join(f"<rect x='{-150 if i % 2 else -150}' y='{-60 + i * 22}' width='{120 if i < 5 else 290}' height='9' fill='#9a948a'/>" for i in range(8))
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"
            f"<rect x='-170' y='-130' width='340' height='260' fill='#f4efe2' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='-150' y='-112' width='300' height='30' fill='#3a3530'/>{lineas}"
            f"<rect x='-10' y='-62' width='150' height='112' fill='#fff' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M10 30 Q20 -10 60 -12 Q100 -14 110 10 L120 30 Z' fill='#2e2826'/><circle cx='112' cy='-8' r='16' fill='#2e2826'/>"
            f"<line x1='28' y1='-50' x2='28' y2='40' stroke='#7a4a2a' stroke-width='8'/></g>")


def escaparate(cx, cy, t, k_osito):
    """Escaparate de tienda antigua con el primer osito."""
    s = [f"<rect x='{cx - 300}' y='{cy - 300}' width='600' height='600' fill='#f7e7c6'/>",
         f"<rect x='{cx - 300}' y='{cy - 300}' width='600' height='90' fill='#3fa36a'/>"]
    for i in range(8):
        s.append(f"<path d='M{cx - 300 + i * 75} {cy - 210} l37 50 l38 -50 Z' fill='{['#ffffff', '#3fa36a'][i % 2]}' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<rect x='{cx - 300}' y='{cy + 120}' width='600' height='180' fill='#8f5a2c'/>")
    for i, c in enumerate(("#ff8ad0", "#ffd23f", "#7ad8ff")):   # frascos de caramelos
        jx = cx - 220 + i * 70
        s.append(f"<rect x='{jx - 26}' y='{cy + 40}' width='52' height='80' rx='12' fill='#e8f6ff' stroke='{INK}' stroke-width='5'/>")
        for b in range(5):
            s.append(f"<circle cx='{jx - 12 + (b % 3) * 12}' cy='{cy + 100 - (b // 3) * 18}' r='8' fill='{c}'/>")
    if k_osito > 0:
        sc = (0.2 + 0.8 * ease(k_osito)) * (1 + 0.1 * math.sin(math.pi * clamp(k_osito * 1.2)))
        s.append(f"<circle cx='{cx + 90}' cy='{cy + 10}' r='{170 * ease(k_osito):.0f}' fill='#fff3a0' opacity='0.5'/>")
        s.append(osito(cx + 90, cy + 20, 0.95 * sc, t, 4 * math.sin(t * 2)))
    return "".join(s)


def esc_teddy(t, dur, m):
    s = [cielo("ci1", "#8fd0f5", "#e8f6ff")]
    s.append(f"<path d='M0 640 Q400 560 900 620 T1920 600 L1920 1080 L0 1080 Z' fill='#9bbf5a' stroke='{INK}' stroke-width='7'/>")
    for x, b, sc, c in ((120, 650, 1.0, "#e88a2e"), (330, 640, 0.75, "#d8512e"), (1650, 640, 0.9, "#e8b02e"), (1830, 650, 1.1, "#d8512e"), (560, 630, 0.6, "#e8b02e")):
        s.append(arbol_otono(x, b, sc, c))
    s.append(f"<path d='M0 760 Q500 720 1000 750 T1920 740 L1920 1080 L0 1080 Z' fill='#7fae45' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(14):   # hojas que caen
        lx = (i * 157 + t * 30) % W; ly = (i * 97 + t * (50 + i * 4)) % 760
        s.append(f"<ellipse cx='{lx + 20 * math.sin(t * 2 + i):.0f}' cy='{ly:.0f}' rx='12' ry='7' fill='{['#e88a2e', '#d8512e', '#e8b02e'][i % 3]}' "
                 f"stroke='{INK}' stroke-width='3' transform='rotate({(t * 90 + i * 40) % 360:.0f},{lx:.0f},{ly:.0f})'/>")
    s.append(sauce(1340, 810, t))
    # el oso atado (cuerda del cuello al sauce)
    alivio = seg(t, m[3] + 0.4, m[3] + 1.6)
    ox, oy = 1030, 690
    s.append(f"<path d='M{ox - 150} {oy - 60} Q{1200} {oy - 10} 1335 {oy - 120}' fill='none' stroke='{INK}' stroke-width='13'/>"
             f"<path d='M{ox - 150} {oy - 60} Q{1200} {oy - 10} 1335 {oy - 120}' fill='none' stroke='#d8b77a' stroke-width='6'/>"
             f"<ellipse cx='1340' cy='{oy - 120}' rx='48' ry='16' fill='none' stroke='{INK}' stroke-width='13'/><ellipse cx='1340' cy='{oy - 120}' rx='48' ry='16' fill='none' stroke='#d8b77a' stroke-width='6'/>")
    s.append(oso_negro(ox + 6 * math.sin(t * 1.5) * (1 - alivio), oy, 0.82, t, triste=1 - alivio, cabeza=-6 * alivio + 3 * math.sin(t)))
    # «¡no!»: gran halo verde de alivio y corazones
    if alivio > 0:
        for i in range(4):
            k = ((t - m[3]) * 0.5 + i / 4) % 1
            hx = ox - 200 + 50 * math.sin(i * 2 + t); hy = oy - 160 - k * 240
            s.append(f"<path transform='translate({hx:.0f},{hy:.0f}) scale(1.5)' d='M0 18 C-30 -6 -22 -30 0 -16 C22 -30 30 -6 0 18 Z' fill='#ff5a8a' stroke='{INK}' stroke-width='5' opacity='{alivio * (1 - k):.2f}'/>")
        s.append(destellos(ox - 180, oy - 100, seg(t, m[3] + 0.3, m[3] + 2.0), 12, 260))
    # el periódico (frase 4) y el escaparate con el osito (frases 4-5)
    pk = seg(t, m[4] - 0.2, m[4] + 1.0) * (1 - seg(t, m[4] + 2.6, m[4] + 3.2))
    if pk > 0:
        s.append(periodico(lerp(1900, 720, pk), lerp(300, 500, pk), 1.1 * pk + 0.01, lerp(200, -6, pk)))
    vk = seg(t, m[4] + 2.6, m[4] + 3.4)
    s.append(lupa(760, 520, 300, vk, escaparate(760, 520, t, seg(t, m[5] + 0.2, m[5] + 1.2)), "#e8453c"))
    if vk > 0:
        s.append(destellos(850, 540, seg(t, m[5] + 0.4, m[5] + 2.0), 14, 300))
    # Peonzín
    llega = seg(t, 0, 2.4)
    px = lerp(-200, 330, llega) + 15 * math.sin(t * 1.2)
    py = lerp(300, 470, llega) + 18 * math.sin(t * 2.2)
    s.append(peonzin(px, py, 0.72, t, boca="o" if m[2] < t < m[3] + 0.4 else "sonrisa", mira=(1, 0.2),
                     guino=(m[5] + 1.6 < t < m[5] + 2.0)))
    return "".join(s)


# ================= capítulo 2: la patata con cara =================
def patata(x, y, s, t, pochas=0.0):
    c = mix("#c79a5b", "#7d8a3e", pochas)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.3f})'>"
            f"<path d='M-110 10 Q-130 -90 -40 -120 Q40 -140 100 -90 Q140 -40 120 40 Q100 120 0 125 Q-100 120 -110 10 Z' fill='{c}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<circle cx='-60' cy='60' r='7' fill='{mix(c, '#000000', 0.3)}'/><circle cx='70' cy='70' r='6' fill='{mix(c, '#000000', 0.3)}'/>"
            f"<circle cx='-80' cy='-40' r='5' fill='{mix(c, '#000000', 0.3)}'/><circle cx='90' cy='-60' r='6' fill='{mix(c, '#000000', 0.3)}'/>"
            f"<path d='M-70 -90 Q-40 -110 0 -110' fill='none' stroke='#e6c487' stroke-width='10' stroke-linecap='round' opacity='{0.7 * (1 - pochas):.2f}'/>"
            + "".join(f"<circle cx='{px}' cy='{py}' r='{r}' fill='#5a6a2a' opacity='{0.8 * pochas:.2f}'/>" for px, py, r in ((-40, 80, 14), (50, 20, 10), (-90, -10, 9), (20, -80, 8)))
            + "</g>")


def pieza(tipo, x, y, s=1.0, ang=0.0, t=0.0):
    g = f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})'>"
    if tipo == "ojo":
        parp = 0.12 if (t % 3.3) < 0.13 else 1.0
        g += (f"<ellipse rx='30' ry='{36 * parp:.0f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
              f"<circle cx='4' cy='{6 * parp:.0f}' r='{14 * parp:.0f}' fill='#1e2a38'/>")
    elif tipo == "nariz":
        g += f"<ellipse rx='26' ry='22' fill='#ff9a2e' stroke='{INK}' stroke-width='6'/><circle cx='-8' cy='-7' r='6' fill='#ffd8a8'/>"
    elif tipo == "boca":
        g += (f"<path d='M-48 -8 Q0 50 48 -8 Q0 14 -48 -8 Z' fill='#e8453c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
              f"<path d='M-26 4 L26 4 L20 14 L-20 14 Z' fill='#fff'/>")
    elif tipo == "oreja":
        g += f"<path d='M0 -30 Q34 -30 30 0 Q26 30 0 30 Q14 0 0 -30 Z' fill='#ff8ad0' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
    elif tipo == "sombrero":
        g += (f"<ellipse cx='0' cy='0' rx='80' ry='16' fill='#3fb56a' stroke='{INK}' stroke-width='6'/>"
              f"<path d='M-46 2 L-40 -62 Q0 -76 40 -62 L46 2 Z' fill='#3fb56a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
              f"<rect x='-44' y='-20' width='88' height='14' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    return g + "</g>"


def tele(x, y, s, t, on, contenido=""):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.3f})'>",
         f"<path d='M-20 -170 L-90 -260 M20 -170 L90 -260' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>",
         f"<circle cx='-90' cy='-260' r='10' fill='#c3cad3' stroke='{INK}' stroke-width='5'/><circle cx='90' cy='-260' r='10' fill='#c3cad3' stroke='{INK}' stroke-width='5'/>",
         f"<rect x='-90' y='130' width='22' height='60' fill='#5a3a20' stroke='{INK}' stroke-width='6'/><rect x='68' y='130' width='22' height='60' fill='#5a3a20' stroke='{INK}' stroke-width='6'/>",
         f"<rect x='-200' y='-170' width='400' height='310' rx='30' fill='#a8683a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='-170' y='-140' width='260' height='220' rx='40' fill='{mix('#3a4448', '#d8f0ff', on)}' stroke='{INK}' stroke-width='8'/>"]
    if on > 0.05:
        g.append(f"<defs><clipPath id='tvc'><rect x='-166' y='-136' width='252' height='212' rx='38'/></clipPath></defs>"
                 f"<g clip-path='url(#tvc)' opacity='{on:.2f}'>{contenido}"
                 + "".join(f"<rect x='-170' y='{-140 + i * 12 + (t * 40) % 12:.0f}' width='260' height='3' fill='#ffffff' opacity='0.25'/>" for i in range(19))
                 + "</g>")
    g.append(f"<circle cx='145' cy='-90' r='20' fill='#e9c08a' stroke='{INK}' stroke-width='6'/><circle cx='145' cy='-30' r='20' fill='#e9c08a' stroke='{INK}' stroke-width='6'/>"
             + "".join(f"<line x1='120' y1='{20 + i * 16}' x2='170' y2='{20 + i * 16}' stroke='{INK}' stroke-width='5'/>" for i in range(5)))
    g.append("</g>")
    return "".join(g)


def cocina(t):
    s = [cielo("ci2", "#bfe8d8", "#a6dcc8")]
    for i in range(0, W, 80):
        s.append(f"<line x1='{i}' y1='380' x2='{i}' y2='700' stroke='#e9f8f2' stroke-width='4'/>")
    s.append(f"<rect x='0' y='380' width='{W}' height='8' fill='#e9f8f2'/>")
    # ventana con cortinas
    s.append(f"<rect x='1280' y='160' width='380' height='300' rx='10' fill='#9ad8ff' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='1560' cy='240' r='40' fill='#ffe066' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M1470 160 L1470 460 M1280 310 L1660 310' stroke='{INK}' stroke-width='10'/>"
             f"<path d='M1260 150 Q1320 300 1280 470 L1250 470 L1250 150 Z' fill='#ff8a7a' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M1680 150 Q1620 300 1660 470 L1690 470 L1690 150 Z' fill='#ff8a7a' stroke='{INK}' stroke-width='6'/>")
    # suelo de cuadros
    s.append(f"<rect x='0' y='700' width='{W}' height='380' fill='#f4efe2' stroke='{INK}' stroke-width='{LW}'/>")
    for r in range(4):
        for c in range(-1, 26):
            if (r + c) % 2:
                y0 = 700 + r * 95
                s.append(f"<rect x='{c * 80 - r * 10}' y='{y0}' width='80' height='95' fill='#e8453c' opacity='0.85'/>")
    # mesa con mantel
    s.append(f"<rect x='420' y='690' width='26' height='240' fill='#8f5a2c' stroke='{INK}' stroke-width='6'/><rect x='1100' y='690' width='26' height='240' fill='#8f5a2c' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M360 640 L1200 640 L1220 740 L340 740 Z' fill='#ffffff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i in range(11):
        s.append(f"<rect x='{350 + i * 80}' y='700' width='40' height='40' fill='#3b7dd8' opacity='0.8'/>")
    return "".join(s)


def esc_patata(t, dur, m):
    s = [cocina(t)]
    on = seg(t, m[3] - 0.3, m[3] + 0.5)
    tv_cara = (patata(-40, -20, 0.55, t) + pieza("ojo", -66, -50, 0.5, 0, t) + pieza("ojo", -16, -50, 0.5, 0, t)
               + pieza("nariz", -40, -22, 0.5) + pieza("boca", -40, 6, 0.5) + pieza("sombrero", -40, -80, 0.5, -8))
    s.append(tele(1560, 680, 0.95, t, on, f"<rect x='-170' y='-140' width='260' height='220' fill='#d8f0ff'/>{tv_cara}"))
    if on > 0:
        s.append(destellos(1520, 620, seg(t, m[3] + 0.2, m[3] + 1.8), 12, 250))
    # caja de piezas (frase 1) y patata (frase 2)
    s.append(f"<path d='M440 640 L460 560 L640 560 L660 640 Z' fill='#ffd23f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M460 560 L430 500 L610 490 L640 560 Z' fill='#ffe680' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    pochas = seg(t, m[4] + 0.6, m[4] + 2.6)
    pk = seg(t, m[2] - 0.3, m[2] + 0.5)
    px, py = 860, 540
    if pk > 0:
        bote = 1 - abs(math.sin(math.pi * clamp((t - m[2] + 0.3) / 0.8)))
        s.append(patata(px, py - 120 * (1 - pk) * (1 - bote), 1.0, t, pochas))
    # las piezas saltan de la caja y se clavan en la patata
    destino = {"ojo1": (px - 40, py - 40), "ojo2": (px + 38, py - 44), "nariz": (px, py + 4), "boca": (px, py + 56),
               "oreja1": (px - 125, py), "oreja2": (px + 125, py), "sombrero": (px + 6, py - 104)}
    tipos = [("ojo1", "ojo"), ("ojo2", "ojo"), ("nariz", "nariz"), ("boca", "boca"), ("oreja1", "oreja"), ("oreja2", "oreja"), ("sombrero", "sombrero")]
    for i, (nom, tipo) in enumerate(tipos):
        ini = (520 + (i % 4) * 30, 560)
        asoma = seg(t, m[1] + 0.2 + i * 0.15, m[1] + 0.8 + i * 0.15)
        vuela = seg(t, m[2] + 0.9 + i * 0.3, m[2] + 1.5 + i * 0.3)
        if asoma <= 0:
            continue
        bx, by = ini[0], ini[1] - 70 * asoma - 25 * math.sin(t * 4 + i) * (1 - vuela)
        dx, dy = destino[nom]
        x = lerp(bx, dx, vuela); y = lerp(by, dy, vuela) - 160 * math.sin(math.pi * vuela)
        ang = (1 - vuela) * 25 * math.sin(t * 3 + i) + (180 if nom == "oreja1" else 0) * 1
        sc = 1.0 if tipo != "sombrero" else 0.9
        s.append(pieza(tipo, x, y, sc, ang if nom != "sombrero" else (1 - vuela) * 20 - 6 * vuela, t))
    if pk > 0:
        s.append(destellos(px, py, seg(t, m[2] + 3.0, m[2] + 4.4), 12, 220))
    # patata pocha: olor y moscas
    if pochas > 0:
        for i in range(3):
            k = ((t * 0.6 + i / 3) % 1)
            ox = px - 60 + i * 60
            s.append(f"<path d='M{ox} {py - 150 - k * 160:.0f} q20 -20 0 -40 q-20 -20 0 -40' fill='none' stroke='#7da83a' stroke-width='9' stroke-linecap='round' opacity='{pochas * (1 - k):.2f}'/>")
        for i in range(3):
            a = t * 5 + i * 2.1
            fx = px + 170 * math.cos(a); fy = py - 60 + 70 * math.sin(a * 1.3)
            w = 10 * abs(math.sin(t * 40 + i))
            s.append(f"<g opacity='{pochas:.2f}'><ellipse cx='{fx - 6:.0f}' cy='{fy - 8:.0f}' rx='9' ry='{w:.0f}' fill='#e8f6ff' stroke='{INK}' stroke-width='3'/>"
                     f"<ellipse cx='{fx + 6:.0f}' cy='{fy - 8:.0f}' rx='9' ry='{w:.0f}' fill='#e8f6ff' stroke='{INK}' stroke-width='3'/>"
                     f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='9' fill='#1e1e24'/></g>")
    # Peonzín sale del remolino
    llega = seg(t, 0, 2.0)
    s.append(portal(300, 470, (1 - seg(t, 1.2, 2.4)) * seg(t, 0, 0.3), t))
    s.append(peonzin(lerp(300, 260, llega) + 12 * math.sin(t * 1.1), 470 + 18 * math.sin(t * 2.2), lerp(0.2, 0.7, llega), t,
                     boca="o" if m[4] < t < m[4] + 3 else "sonrisa", mira=(1, 0.3), guino=(m[3] + 2.0 < t < m[3] + 2.4)))
    return "".join(s)


# ================= capítulo 3: la masa que viajó a la Luna =================
def matraz(x, base, s, col, t, fase=0.0):
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>",
         f"<path d='M-70 0 L-22 -110 L-22 -170 L22 -170 L22 -110 L70 0 Z' fill='#e8f6ff' fill-opacity='0.7' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>",
         f"<path d='M-62 -4 L-36 -64 L36 -64 L62 -4 Z' fill='{col}' stroke='{INK}' stroke-width='5'/>"]
    for i in range(4):
        k = ((t * 0.8 + i / 4 + fase) % 1)
        g.append(f"<circle cx='{-14 + i * 9 + 6 * math.sin(t * 4 + i):.0f}' cy='{-60 - k * 140:.0f}' r='{5 + 4 * k:.0f}' fill='{col}' opacity='{1 - k:.2f}' stroke='{INK}' stroke-width='2'/>")
    g.append("</g>")
    return "".join(g)


def masa(x, y, rx, ry, t, cara=True, ang=0.0):
    parp = 0.12 if (t % 2.9) < 0.13 else 1.0
    g = (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f})'>"
         f"<ellipse rx='{rx:.0f}' ry='{ry:.0f}' fill='#ff8fb8' stroke='{INK}' stroke-width='8'/>"
         f"<ellipse cx='{-rx * 0.35:.0f}' cy='{-ry * 0.4:.0f}' rx='{rx * 0.3:.0f}' ry='{ry * 0.18:.0f}' fill='#ffd0e2'/>")
    if cara:
        g += (f"<g transform='translate(-16,-6) scale(1,{parp})'><circle r='7' fill='{INK}'/></g>"
              f"<g transform='translate(16,-6) scale(1,{parp})'><circle r='7' fill='{INK}'/></g>"
              f"<path d='M-10 10 Q0 18 10 10' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    return g + "</g>"


def huevo(x, y, s, col, abierto=0.0, contenido=""):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"{contenido}"
            f"<path d='M-60 0 Q-60 70 0 72 Q60 70 60 0 Z' fill='{col}' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-40 20 Q-38 50 -10 58' fill='none' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.7'/>"
            f"<g transform='translate(-60,0) rotate({-110 * abierto:.0f})'><path d='M0 0 Q0 -90 60 -92 Q120 -90 120 0 Z' fill='{col}' stroke='{INK}' stroke-width='7'/></g></g>")


def capsula(x, y, s, ang=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-30 -150 L30 -150 L40 -120 L-40 -120 Z' fill='#9aa3ad' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-40 -120 L40 -120 L130 80 L-130 80 Z' fill='#dfe5ec' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            + "".join(f"<line x1='{-40 - i * 18}' y1='{-80 + i * 40}' x2='{40 + i * 18}' y2='{-80 + i * 40}' stroke='#b8c0c8' stroke-width='4'/>" for i in range(4))
            + f"<rect x='-26' y='-60' width='52' height='40' rx='10' fill='#2a3a5a' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-140 80 Q0 120 140 80 L130 100 Q0 140 -130 100 Z' fill='#7a5a3a' stroke='{INK}' stroke-width='7'/></g>")


def luna(cx, cy, r):
    return (f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#d9d6cc' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='{cx - r * 0.3:.0f}' cy='{cy - r * 0.25:.0f}' r='{r * 0.2:.0f}' fill='#bdb8aa' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='{cx + r * 0.35:.0f}' cy='{cy + r * 0.2:.0f}' r='{r * 0.14:.0f}' fill='#bdb8aa' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='{cx - r * 0.1:.0f}' cy='{cy + r * 0.5:.0f}' r='{r * 0.1:.0f}' fill='#bdb8aa' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='{cx + r * 0.25:.0f}' cy='{cy - r * 0.5:.0f}' r='{r * 0.08:.0f}' fill='#bdb8aa' stroke='{INK}' stroke-width='4'/>")


def tierra(cx, cy, r):
    return (f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#3b8be0' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M{cx - r * 0.6:.0f} {cy - r * 0.3:.0f} q{r * 0.3:.0f} {-r * 0.4:.0f} {r * 0.6:.0f} {-r * 0.1:.0f} q{r * 0.1:.0f} {r * 0.4:.0f} {-r * 0.3:.0f} {r * 0.5:.0f} z' fill='#4fbf6a' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M{cx + r * 0.1:.0f} {cy + r * 0.2:.0f} q{r * 0.4:.0f} {-r * 0.1:.0f} {r * 0.5:.0f} {r * 0.3:.0f} q{-r * 0.2:.0f} {r * 0.3:.0f} {-r * 0.5:.0f} {-r * 0.1:.0f} z' fill='#4fbf6a' stroke='{INK}' stroke-width='4'/>")


def esc_masa(t, dur, m):
    espacio = seg(t, m[5] - 0.3, m[5] + 0.6)
    s = []
    if espacio < 1:
        s.append(cielo("ci3", "#d6eef7", "#b8dbe8"))
        for i in range(0, W, 90):
            for j in range(0, 700, 90):
                s.append(f"<rect x='{i + 4}' y='{j + 4}' width='82' height='82' fill='#e6f6fb'/>")
        s.append(f"<rect x='0' y='690' width='{W}' height='390' fill='#6a4a32' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<rect x='0' y='690' width='{W}' height='30' fill='#2e2a2e' stroke='{INK}' stroke-width='6'/>")
        s.append(matraz(1500, 690, 1.1, "#7ad8ff", t))
        s.append(matraz(1690, 690, 0.9, "#b8ff7a", t, 0.4))
        s.append(matraz(1320, 690, 0.8, "#ffd23f", t, 0.7))
        # vaso de mezclas (frase 2)
        s.append(f"<path d='M700 690 L690 560 L870 560 L860 690 Z' fill='#e8f6ff' fill-opacity='0.7' stroke='{INK}' stroke-width='7'/>")
        nace = seg(t, m[2] + 1.0, m[2] + 2.2)
        rebota = (m[3], m[3] + (m[4] - m[3]) * 0.36)
        estira = (rebota[1], m[3] + (m[4] - m[3]) * 0.72)
        rompe = estira[1]
        ex, ey = 780, 600
        if nace > 0 and t < rebota[0] + 0.1:
            s.append(masa(ex, lerp(660, ey - 60, nace), 70 * nace + 5, 50 * nace + 5, t, nace > 0.6))
            s.append(destellos(ex, ey - 60, seg(t, m[2] + 1.8, m[2] + 3.2), 10, 170))
        elif rebota[0] <= t < rebota[1]:
            u = (t - rebota[0]) * 2.2
            h = abs(math.sin(math.pi * u))
            x = lerp(ex, 1000, clamp((t - rebota[0]) / (rebota[1] - rebota[0])))
            y = 640 - 380 * h
            squash = 1 - 0.35 * max(0, 1 - h * 6)
            s.append(masa(x, y, 58 / squash, 58 * squash, t))
        elif estira[0] <= t < rompe:
            k = seg(t, estira[0], rompe - 0.2)
            L = lerp(0, 330, k)
            s.append(f"<path d='M{1000 - L:.0f} 600 Q{1000:.0f} {620 - lerp(0, 40, k):.0f} {1000 + L:.0f} 600' fill='none' stroke='{INK}' stroke-width='{lerp(60, 26, k) + 14:.0f}' stroke-linecap='round'/>"
                     f"<path d='M{1000 - L:.0f} 600 Q{1000:.0f} {620 - lerp(0, 40, k):.0f} {1000 + L:.0f} 600' fill='none' stroke='#ff8fb8' stroke-width='{lerp(60, 26, k):.0f}' stroke-linecap='round'/>")
            s.append(masa(1000 - L - 30, 600, 50, 44, t, False))
            s.append(masa(1000 + L + 30, 600, 50, 44, t))
        elif rompe <= t < m[4] + 0.6:
            k = seg(t, rompe, rompe + 0.5)
            s.append(masa(lerp(640, 560, k), 600 + 40 * k, 56, 46, t, True, -20 * k))
            s.append(masa(lerp(1360, 1440, k), 600 + 40 * k, 56, 46, t, True, 20 * k))
            s.append(destellos(1000, 600, seg(t, rompe, rompe + 1.2), 12, 200, "#ffffff"))
        if t >= m[4] + 0.6:
            # se convierte en juguete: salta dentro de un huevo de plástico
            k = seg(t, m[4] + 0.6, m[4] + 1.6)
            cierra = seg(t, m[4] + 1.8, m[4] + 2.4)
            cont = masa(0, lerp(-180, -10, k), 46, 38, t) if cierra < 1 else ""
            s.append(huevo(1000, 620, 1.3, "#ff6b9a", 1 - cierra, cont))
            s.append(destellos(1000, 600, seg(t, m[4] + 2.4, m[4] + 3.6), 12, 200))
    if espacio > 0:
        s.append(f"<g opacity='{espacio:.2f}'>{cielo('ci3b', '#050818', '#141a3a')}{estrellas(t)}"
                 f"{tierra(260, 260, 70)}{luna(1450, 600, 300 + 10 * seg(t, m[5], dur))}"
                 f"{capsula(lerp(560, 760, seg(t, m[5], dur)), 440 + 20 * math.sin(t), 1.25, 70 + 10 * math.sin(t * 0.7))}"
                 f"{huevo(1080, 790 + 20 * math.sin(t * 1.3), 1.4, '#c9d2dc', seg(t, m[5] + 1.2, m[5] + 2.0), masa(0, -30 - 20 * seg(t, m[5] + 1.2, m[5] + 2.0), 44, 36, t))}"
                 f"{destellos(1080, 740, seg(t, m[5] + 1.6, m[5] + 3.2), 12, 220)}</g>")
    llega = seg(t, 0, 2.0)
    s.append(portal(300, 470, (1 - seg(t, 1.2, 2.4)) * seg(t, 0, 0.3), t))
    s.append(peonzin(lerp(300, 290, llega) + 12 * math.sin(t * 1.1), 450 + 18 * math.sin(t * 2.2), lerp(0.2, 0.68, llega), t,
                     boca="o" if m[3] < t < m[4] else "sonrisa", mira=(1, 0.2), guino=(m[5] + 2.6 < t < m[5] + 3.0)))
    return "".join(s)


# ================= capítulo 4: el juego de la gran fuga =================
def torre(x, base, t):
    ang = 25 * math.sin(t * 0.6)
    return (f"<defs><linearGradient id='foco' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff8c8' stop-opacity='0.55'/>"
            f"<stop offset='1' stop-color='#fff8c8' stop-opacity='0'/></linearGradient></defs>"
            f"<g transform='rotate({ang:.1f},{x},{base - 300})'><path d='M{x - 10} {base - 300} L{x - 230} {base + 160} L{x + 230} {base + 160} L{x + 10} {base - 300} Z' fill='url(#foco)'/></g>"
            f"<path d='M{x - 70} {base} L{x - 40} {base - 260} M{x + 70} {base} L{x + 40} {base - 260} M{x - 60} {base - 80} L{x + 50} {base - 180} M{x + 60} {base - 80} L{x - 50} {base - 180}' stroke='{INK}' stroke-width='14'/>"
            f"<path d='M{x - 70} {base} L{x - 40} {base - 260} M{x + 70} {base} L{x + 40} {base - 260} M{x - 60} {base - 80} L{x + 50} {base - 180} M{x + 60} {base - 80} L{x - 50} {base - 180}' stroke='#6a4a32' stroke-width='7'/>"
            f"<rect x='{x - 70}' y='{base - 330}' width='140' height='70' fill='#5a3e2a' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M{x - 90} {base - 330} L{x} {base - 390} L{x + 90} {base - 330} Z' fill='#3a2a20' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<circle cx='{x}' cy='{base - 300}' r='16' fill='#fff8c8' stroke='{INK}' stroke-width='5'/>")


def tablero(x, y, s, abre=0.0):
    """Tablero de juego cuadrado (sin letras): casillas de colores alrededor y hueco secreto debajo."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.3f})'>"]
    # hueco secreto
    g.append(f"<rect x='-260' y='-110' width='520' height='220' fill='#3a2a20' stroke='{INK}' stroke-width='7'/>"
             f"<rect x='-240' y='-90' width='480' height='180' fill='#24180f'/>")
    if abre > 0:
        g.append(f"<ellipse cx='0' cy='0' rx='230' ry='80' fill='#fff3a0' opacity='{0.35 * abre:.2f}'/>"
                 f"<rect x='-150' y='-50' width='140' height='90' fill='#cfe8ff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='90' cy='0' r='40' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    lev = ease(abre)
    g.append(f"<g transform='translate({-470 * lev:.0f},{-60 * lev:.0f}) rotate({-12 * lev:.1f}) scale({1 - 0.45 * lev:.3f})'>")
    g.append(f"<rect x='-280' y='-130' width='560' height='260' fill='#e8f2e0' stroke='{INK}' stroke-width='{LW}'/>")
    cols = ["#8a4a2a", "#7ad8ff", "#ff8ad0", "#ff9a2e", "#e8453c", "#ffd23f", "#3fb56a", "#3b5fd8"]
    for i in range(10):
        c = cols[i % 8]
        g.append(f"<rect x='{-280 + i * 56}' y='-130' width='56' height='44' fill='#f7f7f0' stroke='{INK}' stroke-width='3'/><rect x='{-280 + i * 56}' y='-130' width='56' height='14' fill='{c}'/>")
        g.append(f"<rect x='{-280 + i * 56}' y='86' width='56' height='44' fill='#f7f7f0' stroke='{INK}' stroke-width='3'/><rect x='{-280 + i * 56}' y='116' width='56' height='14' fill='{cols[(i + 4) % 8]}'/>")
    for j in range(4):
        g.append(f"<rect x='-280' y='{-86 + j * 43}' width='56' height='43' fill='#f7f7f0' stroke='{INK}' stroke-width='3'/>"
                 f"<rect x='224' y='{-86 + j * 43}' width='56' height='43' fill='#f7f7f0' stroke='{INK}' stroke-width='3'/>")
    g.append(f"<rect x='-200' y='-60' width='400' height='120' fill='#ffffff' opacity='0.4'/><rect x='-280' y='-130' width='560' height='260' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("</g></g>")
    return "".join(g)


def mapa_seda(cx, cy, k, t):
    if k <= 0:
        return ""
    w, h = 560 * ease(k), 360 * ease(k)
    ond = "".join(f" Q{cx - w / 2 + (i + 0.5) * w / 6:.0f} {cy - h / 2 + 14 * math.sin(t * 3 + i):.0f} {cx - w / 2 + (i + 1) * w / 6:.0f} {cy - h / 2:.0f}" for i in range(6))
    ond2 = "".join(f" Q{cx + w / 2 - (i + 0.5) * w / 6:.0f} {cy + h / 2 + 14 * math.sin(t * 3 + i + 1):.0f} {cx + w / 2 - (i + 1) * w / 6:.0f} {cy + h / 2:.0f}" for i in range(6))
    borde = f"M{cx - w / 2:.0f} {cy - h / 2:.0f}{ond} L{cx + w / 2:.0f} {cy + h / 2:.0f}{ond2} Z"
    g = [f"<g opacity='{min(1, k * 2):.2f}'>",
         f"<defs><clipPath id='mapc'><path d='{borde}'/></clipPath></defs>",
         f"<path d='{borde}' fill='#cfe8ff'/><g clip-path='url(#mapc)'>",
         f"<path d='M{cx - w / 2:.0f} {cy - h * 0.1:.0f} Q{cx - w * 0.2:.0f} {cy - h * 0.5:.0f} {cx + w * 0.1:.0f} {cy - h * 0.3:.0f} Q{cx + w * 0.4:.0f} {cy - h * 0.1:.0f} {cx + w * 0.3:.0f} {cy + h * 0.3:.0f} "
         f"Q{cx:.0f} {cy + h * 0.6:.0f} {cx - w * 0.3:.0f} {cy + h * 0.4:.0f} Q{cx - w * 0.6:.0f} {cy + h * 0.2:.0f} {cx - w / 2:.0f} {cy - h * 0.1:.0f} Z' fill='#b8e08a' stroke='{INK}' stroke-width='4'/>",
         f"<path d='M{cx - w * 0.25:.0f} {cy - h * 0.25:.0f} Q{cx:.0f} {cy:.0f} {cx + w * 0.05:.0f} {cy + h * 0.4:.0f}' fill='none' stroke='#3b7dd8' stroke-width='6'/>",
         f"<circle cx='{cx + w * 0.15:.0f}' cy='{cy - h * 0.1:.0f}' r='{h * 0.12:.0f}' fill='#7fbf5a' stroke='{INK}' stroke-width='3'/>",
         f"<path d='M{cx - w * 0.35:.0f} {cy + h * 0.2:.0f} Q{cx - w * 0.1:.0f} {cy - h * 0.1:.0f} {cx + w * 0.25:.0f} {cy + h * 0.15:.0f}' fill='none' stroke='#e8453c' stroke-width='7' stroke-dasharray='16 12'/>",
         f"<path d='M{cx + w * 0.25 - 16:.0f} {cy + h * 0.15 - 16:.0f} l32 32 m0 -32 l-32 32' stroke='#e8453c' stroke-width='8' stroke-linecap='round'/>",
         "</g>", f"<path d='{borde}' fill='none' stroke='{INK}' stroke-width='7'/>",
         f"<path d='{borde}' fill='#ffffff' opacity='{0.12 + 0.08 * math.sin(t * 2):.2f}'/></g>"]
    return "".join(g)


def brujula(cx, cy, s, t, k):
    if k <= 0:
        return ""
    a = 30 * math.sin(t * 2.5) + 360 * (1 - ease(k))
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({s * ease(k):.3f})'>"
            f"<circle r='80' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/><circle r='62' fill='#fff8e6' stroke='{INK}' stroke-width='5'/>"
            + "".join(f"<line x1='0' y1='-60' x2='0' y2='-48' stroke='{INK}' stroke-width='5' transform='rotate({d})'/>" for d in range(0, 360, 45))
            + f"<g transform='rotate({a:.0f})'><path d='M0 -54 L12 0 L-12 0 Z' fill='#e8453c' stroke='{INK}' stroke-width='4'/><path d='M0 54 L12 0 L-12 0 Z' fill='#dfe5ec' stroke='{INK}' stroke-width='4'/></g>"
            f"<circle r='8' fill='{INK}'/></g>")


def lima(cx, cy, ang, k):
    if k <= 0:
        return ""
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) rotate({ang:.0f}) scale({ease(k):.3f})'>"
            f"<rect x='-90' y='-12' width='140' height='24' rx='4' fill='#b8c0c8' stroke='{INK}' stroke-width='6'/>"
            + "".join(f"<line x1='{-80 + i * 12}' y1='-10' x2='{-74 + i * 12}' y2='10' stroke='#7a828a' stroke-width='3'/>" for i in range(11))
            + f"<rect x='50' y='-16' width='60' height='32' rx='10' fill='#8f5a2c' stroke='{INK}' stroke-width='6'/></g>")


def esc_fuga(t, dur, m):
    s = [cielo("ci4", "#0b1640", "#2a3f78"), estrellas(t, 0.8, 520)]
    s.append(f"<circle cx='1700' cy='180' r='60' fill='#fff3c4' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='0' y='600' width='{W}' height='480' fill='#3d4a3a' stroke='{INK}' stroke-width='{LW}'/>")
    for i, x in enumerate((180, 760, 1280)):   # barracones
        s.append(f"<rect x='{x}' y='480' width='420' height='130' fill='#6a5240' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M{x - 20} 485 L{x + 210} 420 L{x + 440} 485 Z' fill='#4a3a2e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 + "".join(f"<rect x='{x + 40 + j * 95}' y='520' width='50' height='40' fill='{'#ffd98a' if (j + i) % 2 else '#2a2a3a'}' stroke='{INK}' stroke-width='5'/>" for j in range(4)))
    s.append(torre(1720, 620, t))
    for i in range(0, W + 1, 160):   # alambrada
        s.append(f"<rect x='{i - 7}' y='560' width='14' height='160' fill='#5a4a3a' stroke='{INK}' stroke-width='5'/>")
    for yy in (580, 625, 670, 710):
        s.append(f"<path d='M0 {yy} L{W} {yy + 4}' stroke='#9aa3ad' stroke-width='4'/>")
        for i in range(30, W, 70):
            s.append(f"<path d='M{i - 7} {yy - 7} l14 14 m0 -14 l-14 14' stroke='#9aa3ad' stroke-width='3'/>")
    # mesa delante con el paquete y el juego
    s.append(f"<rect x='520' y='760' width='880' height='40' fill='#8f5a2c' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='560' y='800' width='30' height='200' fill='#7a4a2a' stroke='{INK}' stroke-width='6'/><rect x='1330' y='800' width='30' height='200' fill='#7a4a2a' stroke='{INK}' stroke-width='6'/>")
    llega = seg(t, m[1] - 0.2, m[1] + 1.0)
    if llega > 0:
        s.append(f"<g transform='translate(0,{-300 * (1 - llega):.0f})'>"
                 f"<rect x='1180' y='{660}' width='160' height='100' fill='#c9a36a' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M1180 710 L1340 710 M1260 660 L1260 760' stroke='#8f5a2c' stroke-width='6'/></g>")
    abre = seg(t, m[2] + 1.0, m[2] + 2.2)
    if llega > 0:
        s.append(tablero(900, 640 - 30 * (1 - llega), 0.85 * llega + 0.01, abre))
    # aparecen el mapa de seda, la brújula y las limas (frase 3)
    k = seg(t, m[3] - 0.1, m[3] + 1.0)
    s.append(lima(520, 470, -20, seg(t, m[3] + 0.9, m[3] + 1.5)))
    s.append(lima(1400, 480, 200, seg(t, m[3] + 1.1, m[3] + 1.7)))
    s.append(mapa_seda(960, 470 - 20 * math.sin(t), k, t))
    s.append(brujula(1300, 650, 0.9, t, seg(t, m[3] + 0.6, m[3] + 1.3)))
    s.append(destellos(960, 470, seg(t, m[3] + 0.2, m[3] + 1.8), 14, 330))
    # gotas de agua que resbalan por la seda (frase 4)
    if t > m[4] + 1.6:
        for i in range(6):
            kk = ((t * 0.9 + i / 6) % 1)
            gx = 760 + i * 80; gy = 240 + kk * 400
            s.append(f"<path d='M{gx} {gy - 18:.0f} Q{gx + 12} {gy:.0f} {gx} {gy + 10:.0f} Q{gx - 12} {gy:.0f} {gx} {gy - 18:.0f} Z' fill='#7ad8ff' stroke='{INK}' stroke-width='3' opacity='{(1 - kk) * seg(t, m[4] + 1.6, m[4] + 2.2):.2f}'/>")
    llp = seg(t, 0, 2.0)
    s.append(portal(300, 470, (1 - seg(t, 1.2, 2.4)) * seg(t, 0, 0.3), t))
    s.append(peonzin(lerp(300, 250, llp) + 12 * math.sin(t * 1.1), 440 + 18 * math.sin(t * 2.2), lerp(0.2, 0.62, llp), t,
                     boca="o" if m[3] < t < m[3] + 2 or t > m[5] else "sonrisa", mira=(1, 0.3), guino=(m[4] + 0.2 < t < m[4] + 0.6)))
    return "".join(s)


# ================= capítulo 5: el cubo imposible =================
def galaxia(cx, cy, r, t, col, fase=0.0, op=1.0):
    g = [f"<g transform='translate({cx},{cy}) rotate({(t * 12 + fase * 50) % 360:.0f}) scale(1,0.55)' opacity='{op:.2f}'>",
         f"<circle r='{r * 1.1:.0f}' fill='{col}' opacity='0.12'/>"]
    for i in range(3):
        g.append(f"<path d='M0 0 Q{r * 0.6:.0f} {-r * 0.2:.0f} {r:.0f} {r * 0.3:.0f}' fill='none' stroke='{col}' stroke-width='{r * 0.16:.0f}' stroke-linecap='round' opacity='0.7' transform='rotate({i * 120})'/>")
    g.append(f"<circle r='{r * 0.22:.0f}' fill='#fff8e0'/></g>")
    return "".join(g)


def reloj(cx, cy, t, k, vel):
    if k <= 0:
        return ""
    a1 = (t * vel) % 360; a2 = (t * vel / 12) % 360
    return (f"<g transform='translate({cx},{cy}) scale({0.4 + 0.6 * ease(k):.2f})' opacity='{min(1, k * 2):.2f}'>"
            f"<circle r='100' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<line x1='0' y1='-80' x2='0' y2='-66' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(0, 360, 30))
            + f"<line x1='0' y1='0' x2='0' y2='-50' stroke='{INK}' stroke-width='10' stroke-linecap='round' transform='rotate({a2:.0f})'/>"
            f"<line x1='0' y1='0' x2='0' y2='-76' stroke='#e8453c' stroke-width='7' stroke-linecap='round' transform='rotate({a1:.0f})'/>"
            f"<circle r='10' fill='{INK}'/></g>")


def calendario(x, y, t, k_pasa):
    """Calendario de pared; las hojas pasan volando mientras k_pasa va de 0 a 1 (unas 30 hojas)."""
    hoja = int(k_pasa * 30)
    frac = (k_pasa * 30) % 1 if 0 < k_pasa < 1 else 0
    g = [f"<rect x='{x - 110}' y='{y - 120}' width='220' height='250' fill='#ffffff' stroke='{INK}' stroke-width='7'/>",
         f"<rect x='{x - 110}' y='{y - 120}' width='220' height='56' fill='#e8453c' stroke='{INK}' stroke-width='7'/>"]
    for i in range(5):
        for j in range(5):
            dia = i * 5 + j
            g.append(f"<rect x='{x - 90 + j * 38}' y='{y - 50 + i * 34}' width='28' height='24' fill='{'#ffd23f' if dia == (hoja % 25) else '#e2e6ea'}'/>")
    if frac > 0:
        g.append(f"<g transform='translate(0,{y - 64}) scale(1,{1 - frac:.2f}) translate(0,{-(y - 64)})'>"
                 f"<rect x='{x - 110}' y='{y - 64}' width='220' height='194' fill='#f4f4ee' stroke='{INK}' stroke-width='5'/></g>")
    g.append(f"<circle cx='{x - 60}' cy='{y - 120}' r='9' fill='{INK}'/><circle cx='{x + 60}' cy='{y - 120}' r='9' fill='{INK}'/>")
    return "".join(g)


def esc_cubo(t, dur, m):
    espacio = seg(t, m[4] - 0.4, m[4] + 0.8)
    s = []
    if espacio < 1:
        s.append(cielo("ci5", "#e9a35a", "#d4823e"))
        for i in range(0, W, 140):
            for j in range(0, 720, 140):
                s.append(f"<circle cx='{i + 70}' cy='{j + 70}' r='40' fill='none' stroke='#f2bd78' stroke-width='14'/>")
        # ventana: Budapest al atardecer, con el río y un gran edificio con cúpula
        s.append(f"<rect x='1300' y='150' width='460' height='380' rx='10' fill='#ff9a6b' stroke='{INK}' stroke-width='{LW}'/>"
                 "<defs><clipPath id='vbud'><rect x='1310' y='160' width='440' height='360'/></clipPath></defs><g clip-path='url(#vbud)'>"
                 f"<rect x='1310' y='160' width='440' height='200' fill='#ffb27a'/><circle cx='1640' cy='270' r='45' fill='#ffe066' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M1310 420 L1340 420 L1340 380 L1400 380 L1410 340 L1420 380 L1470 380 Q1490 300 1530 300 Q1570 300 1590 380 L1640 380 L1650 340 L1660 380 L1720 380 L1720 420 L1750 420 L1750 440 L1310 440 Z' fill='#7a3e4a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M1530 300 L1530 270' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='1310' y='440' width='440' height='80' fill='#3b7dd8'/>"
                 + "".join(f"<path d='M{1330 + i * 70 + (t * 20) % 70:.0f} {470 + (i % 2) * 20} q15 -8 30 0' fill='none' stroke='#bfe9ff' stroke-width='4'/>" for i in range(6))
                 + "</g>"
                 f"<path d='M1530 150 L1530 530 M1300 340 L1760 340' stroke='{INK}' stroke-width='10'/>")
        s.append(calendario(600, 360, t, seg(t, m[2] + 1.6, m[2] + 4.6)))
        # mesa
        s.append(f"<rect x='0' y='760' width='{W}' height='320' fill='#7a4a2a' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<rect x='0' y='760' width='{W}' height='24' fill='#a8683a' stroke='{INK}' stroke-width='6'/>")
        for i, (bx, c) in enumerate(((560, "#e9c08a"), (640, "#d8a868"), (1350, "#e9c08a"))):   # bloques de madera
            s.append(f"<rect x='{bx}' y='{700 - (i % 2) * 0}' width='60' height='60' fill='{c}' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<path d='M1500 760 L1540 600 L1620 560' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                 f"<path d='M1590 520 L1700 560 L1650 620 Z' fill='#3fb56a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<ellipse cx='1500' cy='762' rx='60' ry='14' fill='#3fb56a' stroke='{INK}' stroke-width='6'/>")
    if espacio > 0:
        s.append(f"<g opacity='{espacio:.2f}'>{cielo('ci5b', '#050818', '#1a1440')}{estrellas(t)}"
                 + galaxia(1550, 260, 160, t, "#c77dff", 0.0, seg(t, m[5] - 0.2, m[5] + 0.8))
                 + galaxia(380, 280, 120, t, "#7ad8ff", 1.0, seg(t, m[5] + 0.2, m[5] + 1.2))
                 + galaxia(1650, 760, 110, t, "#ff8ad0", 2.0, seg(t, m[5] + 0.5, m[5] + 1.5))
                 + galaxia(260, 760, 90, t, "#ffd23f", 3.0, seg(t, m[5] + 0.8, m[5] + 1.8))
                 + "</g>")
    # el cubo: aparece (frase 1), se desordena (frase 2), se ordena tras un mes y brilla
    ap = seg(t, m[1] + 0.2, m[1] + 1.2)
    if ap > 0:
        desorden = m[2] <= t < m[2] + 4.6
        resuelto = not desorden
        a = 200 * ap
        cx, cy = 960, 640 - 40 * espacio + 14 * math.sin(t * 1.5)
        if t > m[1] + 1.2 and desorden:
            semilla = int(t * 6)
        else:
            semilla = 0
        halo = seg(t, m[2] + 4.6, m[2] + 5.2) * (1 - seg(t, m[3] - 0.2, m[3] + 0.4)) + 0.6 * espacio
        if halo > 0:
            s.append(f"<circle cx='{cx}' cy='{cy - a * 0.5:.0f}' r='{a * 1.5:.0f}' fill='#fff3a0' opacity='{0.35 * min(1, halo):.2f}'/>")
        # mini cubos: todas las combinaciones (frase 3)
        k = seg(t, m[3] + 0.3, m[3] + 2.5)
        if k > 0:
            for ang, d, sc, sem in MINI:
                rr = d * 760 * k
                x = cx + rr * math.cos(ang + t * 0.4); y = cy - a * 0.5 + rr * 0.55 * math.sin(ang + t * 0.4)
                s.append(mini_cubo(x, y, 44 * sc * min(1, k * 3), sem + int(t * 3), op=min(1, k * 4) * (0.5 + 0.5 * d)))
        s.append(mini_cubo(cx, cy, a, semilla, resuelto))
        s.append(destellos(cx, cy - a * 0.5, seg(t, m[2] + 4.6, m[2] + 6.0), 14, 280))
        s.append(destellos(cx, cy - a * 0.5, seg(t, m[5] + 0.2, m[5] + 1.8), 16, 380))
    s.append(reloj(1500, 600, t, seg(t, m[4] + 0.4, m[4] + 1.2) * (1 - seg(t, m[5] - 0.2, m[5] + 0.4)), 2400))
    llp = seg(t, 0, 2.0)
    s.append(portal(300, 470, (1 - seg(t, 1.2, 2.4)) * seg(t, 0, 0.3), t))
    s.append(peonzin(lerp(300, 300, llp) + 12 * math.sin(t * 1.1), 470 + 18 * math.sin(t * 2.2), lerp(0.2, 0.66, llp), t,
                     boca="o" if t > m[3] else "sonrisa", mira=(1, 0.3), guino=(m[1] + 1.4 < t < m[1] + 1.8)))
    return "".join(s)


# ================= despedida =================
def esc_final(t, dur, m):
    s = [salon(t, "salf", 1760)]
    s.append(mini_cubo(1380, 760, 60, 0, True))
    s.append(osito(1220, 810, 0.42, t, 4 * math.sin(t)))
    llega = seg(t, 0, 2.6)
    s.append(portal(420, 480, (1 - seg(t, 1.4, 2.6)) * seg(t, 0, 0.3), t))
    ex = lerp(420, 400, llega) + 20 * math.sin(t * 1.3)
    ey = 520 + 20 * math.sin(t * 2.2)
    s.append(peonzin(ex, ey, lerp(0.2, 0.85, llega), t, guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=(0.8, -0.3)))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1000,400) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1365' cy='400' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1365, 400, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1365, 400, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 980, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(950, 415, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1380, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, 420, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1000, 400, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    s.append(confeti(1000, 400, seg(t, pulsa, pulsa + 2.4), t, 700))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Un juguete que viajó a la Luna?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que un juguete viajó hasta la Luna… y otro ayudó a escapar a unos prisioneros?",
                "Hoy, Peonzín, nuestra peonza viajera, nos lleva a descubrir sus secretos.",
                "¡Y la última parada te dejará con la boca abierta!",
                "Suscríbete para no perderte ningún viaje."]},
    {"titulo": "1. El osito del presidente", "escena": esc_teddy, "tarjeta": "CAPÍTULO 1 · EL OSITO DEL PRESIDENTE",
     "frases": ["Primera parada: un bosque de Misisipi, en el año mil novecientos dos.",
                "El presidente de Estados Unidos, Theodore Roosevelt, ha venido a cazar osos.",
                "Sus ayudantes atrapan a un oso negro y lo atan a un árbol para que él le dispare.",
                "Pero Roosevelt se niega: le parece injusto disparar a un oso atado.",
                "Un dibujante lo cuenta en el periódico, y en Nueva York, el dueño de una tienda de dulces y su mujer cosen un osito.",
                "Le piden permiso al presidente para usar su apodo, Teddy… ¡y así nació el osito Teddy!"],
     "grandes": {0: "1902", 3: "¡NO!", 5: "TEDDY"}},
    {"titulo": "2. La patata con cara", "escena": esc_patata, "tarjeta": "CAPÍTULO 2 · LA PATATA CON CARA",
     "frases": ["Peonzín gira y gira… y aparecemos en una cocina del año mil novecientos cincuenta y dos.",
                "Sobre la mesa hay una caja con ojos, narices, bocas y sombreros de plástico… ¡pero no hay cabeza!",
                "Es el primer Mister Potato Head, y la cabeza la ponías tú: ¡una patata de verdad!",
                "Fue el primer juguete anunciado en la televisión, y vendió más de un millón de cajas en un año.",
                "Años después le pusieron un cuerpo de plástico… ¡porque aparecían patatas olvidadas, pochas y malolientes!"],
     "grandes": {2: "¡DE VERDAD!", 3: "+1 MILLÓN"}},
    {"titulo": "3. La masa que viajó a la Luna", "escena": esc_masa, "tarjeta": "CAPÍTULO 3 · LA MASA SALTARINA",
     "frases": ["Ahora viajamos a un laboratorio, en plena Segunda Guerra Mundial.",
                "Faltaba caucho, y unos químicos intentaban fabricar uno artificial.",
                "Mezclaron aceite de silicona con ácido bórico… y salió una masa muy rara.",
                "Si la tiras, rebota como una pelota; si la estiras despacio, se alarga como un chicle; y si das un tirón, ¡se rompe!",
                "No servía como caucho, pero se convirtió en un juguete famosísimo.",
                "Y en mil novecientos sesenta y ocho, los astronautas del Apolo ocho se la llevaron… ¡hasta la órbita de la Luna!"],
     "grandes": {3: "¡REBOTA!", 5: "¡A LA LUNA!"}, "extra": 0.8},
    {"titulo": "4. El juego de la gran fuga", "escena": esc_fuga, "tarjeta": "CAPÍTULO 4 · EL JUEGO DE LA GRAN FUGA",
     "frases": ["Seguimos en la guerra. Peonzín aterriza en un campo de prisioneros, rodeado de alambradas.",
                "Allí llegan paquetes con regalos… y uno trae un juego de mesa: el Monopoly.",
                "Parece un juego normal, pero el servicio secreto británico había escondido cosas dentro del tablero.",
                "¡Un mapa de seda, una brújula y pequeñas limas para escapar!",
                "El mapa era de seda porque no hace ruido, y no se estropea con el agua como el papel.",
                "Pero la última parada guarda un secreto todavía más alucinante…"],
     "grandes": {3: "¡MAPA SECRETO!"}},
    {"titulo": "5. El cubo imposible", "escena": esc_cubo, "tarjeta": "CAPÍTULO 5 · EL CUBO IMPOSIBLE",
     "frases": ["Última parada: Budapest, en mil novecientos setenta y cuatro.",
                "Un joven profesor húngaro, Erno Rubik, inventa un cubo de colores que gira por todas partes.",
                "Lo desordena… y tarda un mes entero en volver a ordenarlo.",
                "Y no es raro: este cubito tiene más de cuarenta y tres trillones de combinaciones.",
                "Si probaras una por segundo, sin parar, tardarías más de un billón de años…",
                "¡unas cien veces la edad de todo el universo!"],
     "grandes": {2: "1 MES", 3: "43 TRILLONES", 5: "×100 UNIVERSO"}, "extra": 1.0},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y Peonzín vuelve a casa, justo a tiempo para la mañana de Navidad.",
                "Si te ha gustado, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Cada día, una historia nueva llena de curiosidades… ¡y Peonzín ya está girando hacia la próxima!",
                "¡Feliz Navidad, y nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
