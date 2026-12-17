"""Episodio: "El viaje secreto del chocolate" con Mazorquín, una mazorca de cacao voladora (personaje original).

Datos (verificados el 17-12-2026):
- Las flores del cacao crecen pegadas al tronco y a las ramas gruesas; son diminutas (1-2 cm) y las
  polinizan sobre todo mosquitos diminutos (Ceratopogonidae, Forcipomyia), «no más grandes que la cabeza de
  un alfiler». En las plantaciones, de media, solo 3 de cada 1.000 flores se polinizan y dan mazorca
  (NPS «Pollinators – Chocolate midge»; Scientific American «Tiny cacao flowers and fickle midges…»).
- Cada mazorca tiene unos 30-60 granos (30-45 según Wikipedia) envueltos en una pulpa blanca. Los granos
  se fermentan unos 5 días (a veces 6-7) y el montón supera los 50 °C; sin fermentar, el chocolate sale
  amargo y casi sin sabor a cacao: la fermentación crea los precursores del sabor (Wikipedia «Cocoa bean
  fermentation»; Penn State Extension «From cacao to chocolate»; Scientific American).
- El rastro de cacao más antiguo: vasijas de barro con restos de cacao (almidón, teobromina y ADN antiguo)
  de hace unos 5.300-5.450 años en Santa Ana-La Florida (Amazonia de Ecuador), de la cultura Mayo-Chinchipe;
  unos 1.500 años antes que en Mesoamérica (Zarrillo et al., Nature Ecology & Evolution 2018; Science News
  29-10-2018; Guinness World Records «Earliest chocolate»).
- La manteca de cacao puede cristalizar de 6 formas (I-VI); el templado busca la forma V, la única que da
  brillo y un buen chasquido, y que se funde a unos 34 °C, cerca de la temperatura del cuerpo (37 °C)
  (Wikipedia «Tempered chocolate»; Royal Society of Chemistry).
- La tableta de chocolate más grande: 5.792,50 kg, 4 m x 4 m x 0,35 m, hecha por Thorntons en Alfreton
  (Derbyshire, Reino Unido) en 2011 (Guinness World Records «Largest chocolate bar»). Un elefante africano
  de sabana macho pesa de media unos 6.000 kg (San Diego Zoo Wildlife Alliance Library).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-17-historia"
TITULO = "El viaje secreto del chocolate"
VOZ = "em_alex"
VELOCIDAD = 0.96
MUSICA = 63

W, H = 1920, 1080
rng = np.random.default_rng(1712)
FLORES = [(rng.uniform(-58, 58), rng.uniform(330, 860), rng.uniform(0.8, 1.25), rng.uniform(0, 6.28)) for _ in range(46)]
POLVO = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5), rng.uniform(10, 30)) for _ in range(40)]
CONFETI = [(rng.uniform(0, W), rng.uniform(-400, 0), rng.uniform(0, 6.28), rng.uniform(140, 260)) for _ in range(70)]
GRANOS = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(0, 6.28)) for _ in range(120)]

CACAO = ["#f2c230", "#ef8a2a", "#c9452f", "#9bc23a"]
CHOCO = "#5b3220"
CHOCO2 = "#7a4628"


# ================= piezas comunes =================
def cielo(id_, top, bot, y0=0, y1=H):
    return (f"<defs><linearGradient id='{id_}' gradientUnits='userSpaceOnUse' x1='0' y1='{y0}' x2='0' y2='{y1}'>"
            f"<stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{bot}'/></linearGradient></defs>"
            f"<rect x='-4000' y='-3000' width='10000' height='7000' fill='url(#{id_})'/>")


def zoom(cx, cy, z, contenido):
    return f"<g transform='translate({cx:.1f},{cy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})'>{contenido}</g>"


def destellos(cx, cy, k, n=10, r=220, col="#fff6a8"):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for i in range(n):
        a = i / n * 2 * math.pi
        d = r * (0.4 + 0.6 * k)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        e = 20 * (1 - k) + 6
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' stroke='{INK}' stroke-width='2' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def copa(circulos, col, luz=None, lw=LW):
    """Copa de árbol hecha de círculos: contorno solo por fuera."""
    g = [f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{INK}' stroke='{INK}' stroke-width='{2 * lw}'/>" for x, y, r in circulos]
    g += [f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{col}'/>" for x, y, r in circulos]
    if luz:
        g += [f"<circle cx='{x - r * 0.25:.0f}' cy='{y - r * 0.3:.0f}' r='{r * 0.45:.0f}' fill='{luz}' opacity='0.5'/>" for x, y, r in circulos[::2]]
    return "".join(g)


def helecho(x, y, s, t, col="#3f8a3a", fase=0.0):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    for i, a in enumerate((-70, -40, -12, 15, 42, 72)):
        sw = 4 * math.sin(t * 1.5 + fase + i)
        g.append(f"<g transform='rotate({a + sw:.1f})'><path d='M0 0 Q-14 -70 0 -150 Q14 -70 0 0 Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M0 -6 L0 -140' stroke='{mix(col, '#000000', 0.3)}' stroke-width='3'/></g>")
    g.append("</g>")
    return "".join(g)


def selva(t, id_="cs", top="#9fe3c8", bot="#f2ffd9", sol_=True, extra=""):
    s = [cielo(id_, top, bot, 0, 800), extra]
    if sol_:
        s.append("<defs><linearGradient id='rayo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.55'/>"
                 "<stop offset='1' stop-color='#fffbe0' stop-opacity='0'/></linearGradient></defs>")
        for i in range(5):
            x = 260 + i * 360 + 40 * math.sin(t * 0.3 + i)
            s.append(f"<path d='M{x - 30:.0f} 0 L{x + 50:.0f} 0 L{x + 240:.0f} 1000 L{x + 60:.0f} 1000 Z' fill='url(#rayo)' opacity='{0.5 + 0.3 * math.sin(t * 0.6 + i * 2):.2f}'/>")
    # selva lejana
    lej = [(-60 + i * 170, 470 + 40 * math.sin(i * 1.7), 120 + 30 * math.sin(i * 2.3)) for i in range(14)]
    s.append(copa(lej, "#7cbf72", None, 6))
    for i, x in enumerate((150, 560, 1010, 1360, 1780)):
        s.append(f"<rect x='{x - 16}' y='420' width='32' height='520' fill='#7a5a3e' stroke='{INK}' stroke-width='6'/>")
    med = [(-40 + i * 240, 330 + 50 * math.sin(i * 2.1 + 1), 140 + 25 * math.sin(i * 1.3)) for i in range(10)]
    s.append(copa(med, "#4f9f4a", "#7fcf6a", 7))
    # lianas
    for i, x in enumerate((330, 1230, 1660)):
        sw = 14 * math.sin(t * 0.9 + i)
        s.append(f"<path d='M{x} -20 Q{x + 40 + sw:.0f} 220 {x + sw:.0f} 430' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                 f"<path d='M{x} -20 Q{x + 40 + sw:.0f} 220 {x + sw:.0f} 430' fill='none' stroke='#6a9a3a' stroke-width='7' stroke-linecap='round'/>")
    return "".join(s)


def suelo_selva(y, t):
    s = [f"<path d='M-200 {y} Q300 {y - 30} 700 {y - 5} T1500 {y - 10} T2200 {y} L2200 1300 L-200 1300 Z' fill='#5a8f3a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='-200' y='{y + 110}' width='2400' height='400' fill='#4a7a30'/>"]
    for i, x in enumerate((60, 420, 860, 1300, 1720)):
        s.append(helecho(x, y + 30 + (i % 2) * 40, 0.8 + 0.2 * (i % 3), t, ["#3f8a3a", "#4f9f3a", "#2f7a3a"][i % 3], i))
    return "".join(s)


# ---------- Mazorquín ----------
CUERPO = "M-165 0 Q-150 -84 0 -88 Q140 -86 172 0 Q140 86 0 88 Q-150 84 -165 0 Z"


def mazorquin(x, y, s, t, ang=0.0, guino=False, asco=0.0, feliz=0.0, mira=1.0, alas=1.0):
    """Mazorquín: mazorca de cacao naranja con surcos, dos ojazos, y dos hojas verdes que aletean como alas."""
    parp = 0.12 if (t % 3.5) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    g.append("<ellipse cx='0' cy='130' rx='120' ry='13' fill='#000' opacity='0.10'/>")
    al = 28 * math.sin(t * 13) * alas
    for k, (dx, c) in enumerate(((-30, "#3f9a4a"), (10, "#5fbf4f"))):
        a = -35 - al - k * 18
        g.append(f"<g transform='translate({dx},-70) rotate({a:.1f})'>"
                 f"<path d='M0 0 Q40 -60 0 -150 Q-40 -60 0 0 Z' fill='{c}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M0 -6 L0 -136' stroke='{mix(c, '#000000', 0.35)}' stroke-width='4'/></g>")
    # rabito (pedúnculo)
    g.append(f"<path d='M-160 -4 Q-200 -14 -214 -44' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M-160 -4 Q-200 -14 -214 -44' fill='none' stroke='#8a5a2a' stroke-width='11' stroke-linecap='round'/>")
    g.append(f"<path d='{CUERPO}' fill='#f39a2b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k in (-56, -22, 22, 56):
        g.append(f"<path d='M-150 {k * 0.25:.0f} Q0 {k * 1.5:.0f} 160 {k * 0.25:.0f}' fill='none' stroke='#d8731a' stroke-width='9' stroke-linecap='round'/>")
    g.append(f"<path d='M-110 -54 Q-40 -76 30 -70' fill='none' stroke='#ffd08a' stroke-width='12' stroke-linecap='round' opacity='0.8'/>")
    # ojos
    for ex in (62, 118):
        g.append(f"<circle cx='{ex}' cy='-20' r='27' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if asco > 0.5:
            g.append(f"<path d='M{ex - 16} -28 L{ex + 12} -18 L{ex - 16} -8' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>"
                     if ex == 62 else
                     f"<path d='M{ex + 16} -28 L{ex - 12} -18 L{ex + 16} -8' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")
        elif feliz > 0.5:
            g.append(f"<path d='M{ex - 15} -14 Q{ex} -36 {ex + 15} -14' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
        else:
            g.append(f"<g transform='translate({ex + 6 * mira:.0f},-18) scale(1,{parp})'><circle r='13' fill='{INK}'/><circle cx='-4' cy='-5' r='5' fill='#fff'/></g>")
    g.append(f"<circle cx='48' cy='26' r='13' fill='#ff7a6a' opacity='0.6'/><circle cx='142' cy='24' r='11' fill='#ff7a6a' opacity='0.6'/>")
    if asco > 0.5:
        g.append(f"<path d='M70 40 Q82 30 94 40 Q106 50 118 40' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    elif feliz > 0.5:
        g.append(f"<path d='M68 30 Q94 66 122 30 Z' fill='#7a2a2a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M72 34 Q94 52 118 34' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def mazorca(x, y, s, col, ang=0.0, op=1.0):
    """Mazorca de cacao colgando (x, y = donde se une al tronco)."""
    osc = mix(col, "#000000", 0.25)
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"
            f"<path d='M0 0 L0 22' stroke='{INK}' stroke-width='14' stroke-linecap='round'/><path d='M0 0 L0 22' stroke='#7a5a2a' stroke-width='7' stroke-linecap='round'/>"
            f"<path d='M0 18 Q46 26 48 110 Q46 190 0 214 Q-46 190 -48 110 Q-46 26 0 18 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            + "".join(f"<path d='M{k * 0.3:.0f} 26 Q{k:.0f} 110 {k * 0.3:.0f} 206' fill='none' stroke='{osc}' stroke-width='5'/>" for k in (-30, -10, 10, 30))
            + f"<path d='M-26 60 Q-30 100 -24 140' fill='none' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.4'/></g>")


def flor(x, y, s, op=1.0, giro=0.0):
    if op <= 0.01 or s <= 0.01:
        return ""
    p = "".join(f"<ellipse cx='0' cy='-11' rx='6' ry='11' fill='#fff6f2' stroke='{INK}' stroke-width='2.5' transform='rotate({a + giro:.0f})'/>" for a in range(0, 360, 72))
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.2f})' opacity='{op:.2f}'>{p}"
            f"<circle r='6' fill='#e8607a' stroke='{INK}' stroke-width='2.5'/></g>")


def mosquito(x, y, s, t, dirx=1):
    """Mosquito polinizador del cacao: cuerpecito pardo, patas largas y alas que zumban."""
    a = 0.3 + 0.7 * abs(math.sin(t * 45 + x * 0.01))
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.2f},{s:.2f})'>"
            f"<path d='M-4 6 L-12 20 M2 7 L0 22 M8 6 L14 20' stroke='{INK}' stroke-width='2.4' stroke-linecap='round'/>"
            f"<ellipse cx='-6' cy='-12' rx='16' ry='{7 * a + 2:.1f}' transform='rotate(-30 -6 -12)' fill='#eaf8ff' fill-opacity='0.75' stroke='{INK}' stroke-width='2'/>"
            f"<ellipse cx='6' cy='-12' rx='16' ry='{7 * a + 2:.1f}' transform='rotate(30 6 -12)' fill='#eaf8ff' fill-opacity='0.75' stroke='{INK}' stroke-width='2'/>"
            f"<ellipse cx='-14' cy='2' rx='13' ry='6' fill='#7a5a44' stroke='{INK}' stroke-width='2.6'/>"
            f"<ellipse cx='2' cy='0' rx='8' ry='7' fill='#5a4232' stroke='{INK}' stroke-width='2.6'/>"
            f"<circle cx='13' cy='-1' r='5.5' fill='#5a4232' stroke='{INK}' stroke-width='2.4'/>"
            f"<circle cx='15' cy='-2' r='2.4' fill='#ff6a4a'/>"
            f"<path d='M16 -5 Q24 -14 30 -12 M16 -4 Q26 -8 32 -4' fill='none' stroke='{INK}' stroke-width='1.8' stroke-linecap='round'/></g>")


def lupa(cx, cy, r, t, op, contenido):
    """Círculo de lupa que muestra 'contenido' aumentado."""
    if op <= 0:
        return ""
    return (f"<g opacity='{op:.2f}'><defs><clipPath id='cl{int(cx)}'><circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}'/></clipPath></defs>"
            f"<path d='M{cx + r * 0.7:.0f} {cy + r * 0.7:.0f} L{cx + r * 1.15:.0f} {cy + r * 1.15:.0f}' stroke='{INK}' stroke-width='40' stroke-linecap='round'/>"
            f"<path d='M{cx + r * 0.72:.0f} {cy + r * 0.72:.0f} L{cx + r * 1.13:.0f} {cy + r * 1.13:.0f}' stroke='#c0582a' stroke-width='24' stroke-linecap='round'/>"
            f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}' fill='#f0fff4'/>"
            f"<g clip-path='url(#cl{int(cx)})'>{contenido}</g>"
            f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}' fill='none' stroke='{INK}' stroke-width='16'/>"
            f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r - 8:.0f}' fill='none' stroke='#9aa3ad' stroke-width='6'/>"
            f"<path d='M{cx - r * 0.6:.0f} {cy - r * 0.35:.0f} Q{cx - r * 0.5:.0f} {cy - r * 0.62:.0f} {cx - r * 0.2:.0f} {cy - r * 0.68:.0f}' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.8'/></g>")


def arbol_cacao(x, base, t, flores=1.0, caen=0.0, crecen=0.0, pods=True, polen=0.0):
    """Árbol de cacao: tronco grueso, copa de hojas grandes y flores/mazorcas pegadas al tronco."""
    s = []
    # copa
    hojas = [(x - 330, 150, 150), (x - 120, 90, 170), (x + 120, 100, 165), (x + 330, 160, 145), (x - 220, 250, 130), (x + 230, 250, 130), (x, 200, 150)]
    s.append(f"<path d='M{x - 30} 330 L{x - 230} 200 M{x + 30} 330 L{x + 240} 210 M{x} 320 L{x} 150' stroke='{INK}' stroke-width='44' stroke-linecap='round'/>"
             f"<path d='M{x - 30} 330 L{x - 230} 200 M{x + 30} 330 L{x + 240} 210 M{x} 320 L{x} 150' stroke='#7a5236' stroke-width='28' stroke-linecap='round'/>")
    s.append(copa(hojas, "#2f8a44", "#5fbf5a"))
    for i, (hx, hy, r) in enumerate(hojas):
        sw = 6 * math.sin(t * 1.2 + i)
        s.append(f"<path d='M{hx - 40:.0f} {hy + 20 + sw:.0f} Q{hx:.0f} {hy - 30:.0f} {hx + 50:.0f} {hy + 10 - sw:.0f}' fill='none' stroke='#1f6a34' stroke-width='6' stroke-linecap='round'/>")
    # tronco
    s.append(f"<path d='M{x - 78} {base} Q{x - 64} 600 {x - 70} 300 L{x + 70} 300 Q{x + 64} 600 {x + 82} {base} Z' fill='#7a5236' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k, yy in enumerate((380, 520, 690, 820)):
        s.append(f"<path d='M{x - 50 + (k % 2) * 40} {yy} q20 -14 40 0' fill='none' stroke='#5a3a24' stroke-width='6' stroke-linecap='round'/>")
    s.append(f"<path d='M{x + 40} 320 Q{x + 50} 600 {x + 56} {base - 10}' fill='none' stroke='#946a48' stroke-width='10' stroke-linecap='round' opacity='0.7'/>")
    # mazorcas maduras
    if pods:
        for i, (dx, yy, col, a) in enumerate(((-66, 360, CACAO[1], 12), (70, 440, CACAO[0], -10), (-70, 640, CACAO[2], 8))):
            s.append(mazorca(x + dx, yy, 0.8, col, a + 3 * math.sin(t * 1.4 + i)))
    # flores en el tronco
    for i, (fx, fy, fs, fa) in enumerate(FLORES):
        if pods and fy < 470 and abs(fx) > 40:
            continue
        c = clamp(caen * 1.4 - (i % 7) * 0.05)
        queda = i in (5, 21, 37)
        if queda:
            c = 0
        if caen > 0 and not queda:
            yy = fy + c * c * (1000 - fy)
            xx = x + fx + 60 * math.sin(i + c * 4) * c
            s.append(flor(xx, yy, fs * flores, 1 - clamp((c - 0.75) * 4), c * 300))
        else:
            if queda and crecen > 0:
                s.append(mazorca(x + fx * 0.6, fy - 10, 0.15 + 0.75 * crecen, mix(CACAO[3], CACAO[(i // 16) % 3], crecen), 6 * math.sin(t * 1.4 + i)))
            else:
                s.append(flor(x + fx, fy, fs * flores * (1 + 0.06 * math.sin(t * 3 + fa)), 1, 8 * math.sin(t + fa)))
                if polen > 0 and i % 3 == 0:
                    s.append(f"<circle cx='{x + fx:.0f}' cy='{fy:.0f}' r='{4 + 3 * polen:.0f}' fill='#ffe14d' stroke='{INK}' stroke-width='2' opacity='{polen:.2f}'/>")
    return "".join(s)


def ruta_mosquito(t, cx, cy, rx=160, ry=200, v=1.0):
    return cx + rx * math.sin(t * 1.3 * v) + 30 * math.sin(t * 5.1 * v), cy + ry * math.sin(t * 0.9 * v + 1) + 20 * math.cos(t * 6.3 * v)


# ================= capítulo 0: gancho =================
def esc_intro(t, dur, m):
    s = [selva(t, "c0")]
    s.append(arbol_cacao(1380, 930, t))
    s.append(suelo_selva(910, t))
    # el mosquito zumba entre las flores, visto con lupa desde el fotograma 0
    mx, my = ruta_mosquito(t, 1380, 560, 90, 170, 1.2)
    estela = "".join(f"<circle cx='{ruta_mosquito(t - k * 0.06, 1380, 560, 90, 170, 1.2)[0]:.0f}' cy='{ruta_mosquito(t - k * 0.06, 1380, 560, 90, 170, 1.2)[1]:.0f}' r='{6 - k * 0.5:.1f}' fill='#ffe14d' opacity='{0.8 - k * 0.07:.2f}'/>" for k in range(10))
    s.append(estela)
    s.append(mosquito(mx, my, 0.9, t, 1 if math.cos(t * 1.3 * 1.2) > 0 else -1))
    lop = 1 - seg(t, m[1] + 0.5, m[1] + 1.2)
    if lop > 0:
        lx, ly = 900, 520
        dentro = (f"<rect x='{lx - 300}' y='{ly - 300}' width='600' height='600' fill='#dff5e0'/>"
                  + "".join(flor(lx - 120 + i * 120, ly + 120 + 20 * (i % 2), 2.2, 1, t * 20 + i * 30) for i in range(3))
                  + mosquito(lx + 30 * math.sin(t * 3), ly - 30 + 20 * math.sin(t * 4.2), 5.0, t))
        s.append(f"<path d='M{lx + 160} {ly + 40} L{mx:.0f} {my:.0f}' stroke='#ffffff' stroke-width='5' stroke-dasharray='14 12' opacity='{0.8 * lop:.2f}'/>")
        s.append(lupa(lx, ly, 230 * (0.7 + 0.3 * ease(seg(t, 0, 0.6))), t, lop, dentro))
    # Mazorquín: entra volando desde el fotograma 0 y al final sale
    sale = seg(t, m[3] + 1.4, dur)
    x = lerp(-200, 460, ease(seg(t, 0, 2.4))) + lerp(0, 1800, sale ** 1.4) + lerp(0, 120, seg(t, m[1], m[1] + 1.5))
    y = 640 + 24 * math.sin(t * 2.4) - lerp(0, 200, sale)
    s.append(mazorquin(x, y, 0.9, t, ang=6 * math.sin(t * 1.8) - 10 * sale, guino=(m[3] + 0.5 < t < m[3] + 0.9), feliz=float(m[2] < t < m[3])))
    for k in range(3):
        if t < 2.4:
            s.append(f"<path d='M{x - 230 - k * 40:.0f} {y - 40 + k * 40:.0f} l-90 0' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='0.7'/>")
    return "".join(s)


# ================= capítulo 1: flores en el tronco =================
def esc_flores(t, dur, m):
    cx, cy = 960, 600
    z = lerp(1.0, 1.55, seg(t, m[1] - 0.2, m[1] + 1.8))
    z = lerp(z, 1.0, seg(t, m[3] - 0.4, m[3] + 1.4))
    flores = 0.25 + 0.75 * seg(t, m[1] + 0.2, m[1] + 1.6)
    caen = seg(t, m[3] + 0.8, m[3] + 3.6)
    crecen = seg(t, m[3] + 2.4, m[3] + 4.4)
    polen = seg(t, m[2] + 1.0, m[2] + 4.0)
    w = [selva(t, "c1", "#a8e8d0", "#f4ffe0")]
    w.append(arbol_cacao(960, 940, t, flores=flores, caen=caen, crecen=crecen, pods=False, polen=polen))
    w.append(suelo_selva(930, t))
    mosq = t > m[2] - 0.3
    if mosq:
        mx, my = ruta_mosquito(t, 960, 600, 70, 210, 1.4)
        w.append(mosquito(mx, my, 0.8, t))
    # Mazorquín mira el tronco
    w.append(mazorquin(lerp(-250, 470, seg(t, 0, 2.5)), 700 + 20 * math.sin(t * 2.2), 0.75, t, ang=4 * math.sin(t * 1.6),
                       feliz=float(t > m[4]), mira=1.0))
    out = [zoom(cx, cy, z, "".join(w))]
    # lupa con el mosquito tamaño "cabeza de alfiler"
    lop = seg(t, m[2] + 0.3, m[2] + 1.0) * (1 - seg(t, m[3] - 0.4, m[3] + 0.2))
    if lop > 0:
        lx, ly = 1420, 560
        dentro = (f"<rect x='{lx - 300}' y='{ly - 300}' width='600' height='600' fill='#e8f8e4'/>"
                  f"<circle cx='{lx + 60}' cy='{ly + 40}' r='60' fill='#c9ced6' stroke='{INK}' stroke-width='8'/>"
                  f"<path d='M{lx + 60} {ly + 100} L{lx + 60} {ly + 400}' stroke='{INK}' stroke-width='26'/><path d='M{lx + 60} {ly + 100} L{lx + 60} {ly + 400}' stroke='#c9ced6' stroke-width='14'/>"
                  f"<circle cx='{lx + 40}' cy='{ly + 20}' r='14' fill='#fff' opacity='0.8'/>"
                  + mosquito(lx - 50 + 14 * math.sin(t * 3), ly - 40 + 10 * math.sin(t * 5), 3.2, t))
        out.append(lupa(lx, ly, 210, t, lop, dentro))
    out.append(destellos(960, 560, seg(t, m[3] + 3.6, m[3] + 5.2), 14, 380))
    return "".join(out)


# ================= capítulo 2: la pulpa y la fermentación =================
def grano(x, y, s, col, pulpa=0.0, ang=0.0):
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.2f})'>"]
    if pulpa > 0.02:
        g.append(f"<ellipse rx='{30 + 8 * pulpa:.0f}' ry='{21 + 7 * pulpa:.0f}' fill='#fbfaf2' stroke='{INK}' stroke-width='4' opacity='{pulpa:.2f}'/>")
    g.append(f"<ellipse rx='24' ry='15' fill='{col}' stroke='{INK}' stroke-width='4' opacity='{1 - 0.85 * pulpa:.2f}'/>"
             f"<path d='M-14 0 Q0 -4 14 0' fill='none' stroke='{mix(col, '#000000', 0.35)}' stroke-width='3' opacity='{1 - 0.85 * pulpa:.2f}'/>")
    if pulpa > 0.02:
        g.append(f"<ellipse cx='-10' cy='-10' rx='10' ry='5' fill='#ffffff' opacity='{0.9 * pulpa:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def mazorca_abierta(cx, cy, s, t, abre, saca=0.0):
    """Mazorca partida a lo largo: media cáscara abajo con los granos en pulpa blanca; la otra mitad se aparta."""
    g = [f"<g transform='translate({cx:.0f},{cy:.0f}) scale({s:.2f})'>"]
    # mitad de abajo
    g.append(f"<path d='M-300 0 Q-290 120 0 130 Q290 120 310 0 Z' fill='#ef8a2a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-270 4 Q-250 96 0 104 Q250 96 280 4 Z' fill='#fff1c8'/>")
    for i in range(5):
        for j in range(2):
            gx = -190 + i * 95; gy = 26 + j * 46
            if i == 2 and j == 0 and saca > 0:
                continue
            g.append(grano(gx, gy, 1.25, "#7a3b5e", 1.0, 3 * math.sin(i + j)))
    g.append(f"<path d='M-300 0 Q0 -14 310 0' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    # mitad de arriba, que se levanta y se va
    a = -abre * 70
    dy = -abre * 160
    if abre < 1:
        g.append(f"<g transform='translate({-abre * 120:.0f},{dy:.0f}) rotate({a:.1f} 300 0)' opacity='{1 - abre:.2f}'>"
                 f"<path d='M-300 0 Q-290 -120 0 -130 Q290 -120 310 0 Q0 -14 -300 0 Z' fill='#f39a2b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 + "".join(f"<path d='M-280 {-k * 0.2:.0f} Q0 {-k * 1.2:.0f} 290 {-k * 0.2:.0f}' fill='none' stroke='#d8731a' stroke-width='8'/>" for k in (30, 70)) + "</g>")
    g.append("</g>")
    return "".join(g)


def termometro(x, y, k, op, alto=300):
    if op <= 0:
        return ""
    return (f"<g transform='translate({x},{y})' opacity='{op:.2f}'>"
            f"<rect x='-26' y='{-alto}' width='52' height='{alto + 10}' rx='26' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-12' y='{-alto * k + 10:.0f}' width='24' height='{alto * k:.0f}' fill='#e8382f'/>"
            f"<circle cy='40' r='50' fill='#e8382f' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<line x1='26' y1='{-alto + 40 + i * 50}' x2='6' y2='{-alto + 40 + i * 50}' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + "</g>")


def vapor(x, y, t, k, n=4, ancho=300):
    if k <= 0:
        return ""
    s = []
    for i in range(n):
        f = (t * 0.5 + i / n) % 1
        vx = x - ancho / 2 + i * ancho / (n - 1)
        sw = 22 * math.sin(t * 2 + i)
        s.append(f"<path d='M{vx:.0f} {y - f * 160:.0f} q{sw:.0f} -40 0 -80 q{-sw:.0f} -40 0 -80' fill='none' stroke='#ffffff' stroke-width='12' stroke-linecap='round' opacity='{k * (1 - f) * 0.85:.2f}'/>")
    return "".join(s)


def hoja_platano(x, y, s, ang, col="#4faa3a"):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"
            f"<path d='M-260 0 Q-120 -90 260 -20 Q120 70 -260 0 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-250 0 Q0 -20 250 -18' fill='none' stroke='{mix(col, '#000000', 0.3)}' stroke-width='6'/>"
            + "".join(f"<path d='M{-160 + i * 70} {-8 - i * 1.5:.0f} l30 -36 M{-160 + i * 70} {-8 - i * 1.5:.0f} l30 30' stroke='{mix(col, '#000000', 0.2)}' stroke-width='3'/>" for i in range(6))
            + "</g>")


def esc_fermento(t, dur, m):
    s = [selva(t, "c2", "#b8ecd4", "#fff6dc")]
    s.append(suelo_selva(880, t))
    cambio = seg(t, m[3] - 0.5, m[3] + 0.3)
    # --- A: la mazorca abierta sobre una mesa de madera
    if cambio < 1:
        a = []
        a.append(f"<rect x='420' y='780' width='1080' height='60' rx='12' fill='#a8703e' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<rect x='480' y='840' width='40' height='120' fill='#8a5a2e' stroke='{INK}' stroke-width='7'/><rect x='1400' y='840' width='40' height='120' fill='#8a5a2e' stroke='{INK}' stroke-width='7'/>")
        abre = seg(t, m[0] + 1.6, m[0] + 2.6)
        if abre <= 0:
            a.append(mazorca(960, 560 + 6 * math.sin(t * 2), 1.5, "#ef8a2a", 90 + 4 * math.sin(t * 3 * (t > m[0] + 0.8))))
        else:
            saca = seg(t, m[1] + 0.8, m[1] + 2.2)
            a.append(mazorca_abierta(960, 690, 1.25, t, abre, saca))
            if saca > 0:
                pelado = seg(t, m[1] + 2.4, m[1] + 3.6)
                gx = lerp(960, 960, saca); gy = lerp(690 + 30, 470, saca)
                a.append(grano(gx, gy + 8 * math.sin(t * 3), 3.2, "#7a3b5e", 1 - pelado))
                a.append(destellos(gx, gy, seg(t, m[1] + 2.0, m[1] + 3.4), 10, 170))
        prueba = seg(t, m[2], m[2] + 0.6)
        asco = clamp(seg(t, m[2] + 1.2, m[2] + 1.5) * (1 - seg(t, m[3] - 0.8, m[3] - 0.5)) * 2)
        mx = lerp(-260, 400, seg(t, 0, 2.4)) + lerp(0, 290, prueba) * (1 - seg(t, m[3] - 1.2, m[3] - 0.5))
        my = 520 + 20 * math.sin(t * 2.2) - lerp(0, 60, prueba)
        tiembla = 6 * math.sin(t * 40) * asco
        a.append(mazorquin(mx + tiembla, my, 0.75, t, ang=4 * math.sin(t * 1.7), asco=asco))
        if asco > 0.5:
            for k in range(3):
                a.append(f"<path d='M{mx + 180 + k * 26:.0f} {my - 120 + k * 10:.0f} q12 -16 0 -32' fill='none' stroke='#5a9a3a' stroke-width='7' stroke-linecap='round'/>")
        s.append(f"<g opacity='{1 - cambio:.2f}'>{''.join(a)}</g>")
    # --- B: el montón fermentando bajo hojas de plátano
    if cambio > 0:
        b = []
        cal = seg(t, m[4] - 0.2, m[4] + 3.0)
        tapa = seg(t, m[3] + 0.6, m[3] + 2.2)
        b.append(f"<path d='M540 900 L560 640 L1360 640 L1380 900 Z' fill='#9a6a3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 + "".join(f"<path d='M{550 + i * 2} {700 + i * 70} L{1370 - i * 2} {700 + i * 70}' stroke='#7a4e2a' stroke-width='6'/>" for i in range(3)))
        col = mix("#d8c8b8", "#6b3a22", cal)
        for i, (gx, gy, ga) in enumerate(GRANOS):
            hy = 640 - 210 * (1 - abs(gx) ** 1.6) * gy
            pul = clamp(1 - cal * 1.3)
            b.append(grano(960 + gx * 380 * (0.55 + 0.45 * gy), hy + 10, 0.9, mix("#7a3b5e", "#6b3a22", cal), 0.6 * pul, ga * 30))
        # levaduras y bacterias: puntitos que bullen
        if t > m[3]:
            for i in range(16):
                f = (t * 0.7 + i / 16) % 1
                px = 700 + (i * 97) % 520; py = 610 - f * 140
                b.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{5 + 3 * (i % 3)}' fill='{['#ffe14d', '#ff9ac8', '#9af0ff'][i % 3]}' stroke='{INK}' stroke-width='2' opacity='{(1 - f) * (1 - tapa * 0.6):.2f}'/>")
        for i, (hx, ha) in enumerate(((-260, -14), (0, 6), (250, 16))):
            yy = lerp(-300, 470 + abs(hx) * 0.18, ease(clamp(tapa * 1.5 - i * 0.2)))
            b.append(hoja_platano(960 + hx, yy, 1.15, ha + 2 * math.sin(t + i)))
        b.append(vapor(960, 400, t, cal, 5, 520))
        b.append(termometro(1580, 760, lerp(0.2, 0.92, cal), seg(t, m[4] - 0.4, m[4] + 0.3)))
        b.append(destellos(1580, 470, seg(t, m[4] + 2.6, m[4] + 4.0), 10, 160))
        b.append(mazorquin(330, 560 + 18 * math.sin(t * 2), 0.7, t, ang=3 * math.sin(t * 1.5), feliz=float(t > m[4] + 2.6),
                           mira=1.0))
        # al final mira arriba: se abre un remolino (¿quién lo probó primero?)
        rem = seg(t, m[5] + 0.6, dur)
        if rem > 0:
            b.append(remolino(330, 300, t, rem * 0.5, 160))
        s.append(f"<g opacity='{cambio:.2f}'>{''.join(b)}</g>")
    return "".join(s)


# ================= capítulo 3: el chocolate más antiguo =================
def remolino(cx, cy, t, k, r=700):
    if k <= 0:
        return ""
    s = []
    for i in range(8):
        rr = r * (1 - i / 8) * (0.4 + 0.6 * k)
        a = (t * 140 * (1 + i * 0.15) + i * 40) % 360
        col = ["#7a4adf", "#2fb8c8", "#f5c542", "#e85aa8"][i % 4]
        s.append(f"<g transform='translate({cx:.0f},{cy:.0f}) rotate({a:.0f})'><path d='M{rr:.0f} 0 A{rr:.0f} {rr:.0f} 0 0 1 {-rr * 0.7:.0f} {rr * 0.7:.0f}' fill='none' stroke='{col}' stroke-width='{14 + 10 * (1 - i / 8):.0f}' stroke-linecap='round' opacity='{min(1, k * 1.5) * 0.9:.2f}'/></g>")
    return "".join(s)


def vasija(x, y, s, brillo=0.0):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    if brillo > 0:
        g.append(f"<circle cx='0' cy='-110' r='260' fill='#ffd36a' opacity='{0.35 * brillo:.2f}'/><circle cx='0' cy='-110' r='170' fill='#fff0b0' opacity='{0.35 * brillo:.2f}'/>")
    g.append(f"<path d='M-60 -250 L-56 -205 Q-150 -170 -150 -95 Q-150 -10 -70 0 L70 0 Q150 -10 150 -95 Q150 -170 56 -205 L60 -250 Z' fill='#c8743a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='-250' rx='68' ry='16' fill='#8a4a22' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-140 -120 L140 -120 M-146 -80 L146 -80' stroke='#8a4a22' stroke-width='8'/>")
    g.append("<path d='M-130 -100 " + " ".join(f"L{-130 + i * 26} {-110 if i % 2 else -90}" for i in range(11)) + f"' fill='none' stroke='#f2d2a0' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<path d='M-110 -160 Q-100 -185 -70 -192' fill='none' stroke='#f2c08a' stroke-width='10' stroke-linecap='round'/>")
    # restos de cacao dentro (manchita oscura en la boca)
    g.append(f"<ellipse cx='0' cy='-246' rx='44' ry='8' fill='{CHOCO}' opacity='{0.5 + 0.5 * brillo:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def piramide(x, y, s, col="#c9b48a"):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    for i in range(4):
        w = 160 - i * 34
        g.append(f"<rect x='{-w}' y='{-40 - i * 40}' width='{2 * w}' height='40' fill='{mix(col, '#ffffff', i * 0.06)}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='-30' y='-200' width='60' height='40' fill='{col}' stroke='{INK}' stroke-width='6'/><rect x='-14' y='-160' width='28' height='160' fill='{mix(col, '#000000', 0.2)}' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def esc_antiguo(t, dur, m):
    s = [cielo("c3", "#8fd0f0", "#fff0d0", 0, 700)]
    # montañas de los Andes con selva
    s.append(f"<path d='M-100 560 L220 250 L420 470 L700 200 L980 480 L1240 260 L1520 470 L1780 300 L2050 560 Z' fill='#7aa0b8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M200 270 L220 250 L250 280 Z M680 220 L700 200 L725 228 Z M1222 280 L1240 260 L1262 284 Z' fill='#fff'/>")
    for i in range(3):
        nx = (t * 18 + i * 700) % 2400 - 300
        s.append(f"<ellipse cx='{nx:.0f}' cy='{420 + i * 40}' rx='220' ry='26' fill='#ffffff' opacity='0.55'/>")
    s.append(copa([(-60 + i * 170, 590 + 30 * math.sin(i * 1.9), 110 + 20 * math.sin(i * 2.7)) for i in range(14)], "#4f9f4a", "#7fcf6a", 7))
    # tierra excavada
    s.append(f"<path d='M-100 700 Q400 680 960 700 T2100 690 L2100 1200 L-100 1200 Z' fill='#b07a48' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-100 800 Q500 780 960 800 T2100 795' fill='none' stroke='#8a5a32' stroke-width='14'/>"
             f"<path d='M-100 900 Q500 885 960 905 T2100 895' fill='none' stroke='#7a4a28' stroke-width='14'/>")
    s.append(f"<path d='M700 702 L740 860 L1180 860 L1220 702 Z' fill='#6a3e22' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for i, (px, py) in enumerate(((260, 760), (480, 840), (1460, 780), (1700, 860), (120, 880))):
        s.append(f"<ellipse cx='{px}' cy='{py}' rx='{16 + i * 3}' ry='10' fill='#9a8a7a' stroke='{INK}' stroke-width='4'/>")
    sube = seg(t, m[1] - 0.2, m[1] + 2.0)
    brillo = seg(t, m[2], m[2] + 0.8)
    vy = lerp(960, 850, sube)
    s.append(f"<defs><clipPath id='hoyo'><rect x='-100' y='-200' width='2200' height='1060'/></clipPath></defs>")
    s.append(f"<g clip-path='url(#hoyo)'>{vasija(960, vy, 1.25 * (1 + 0.08 * brillo), brillo)}</g>")
    # pincel que limpia
    if 0 < sube < 1 or (t > m[1] and t < m[2]):
        bx = 960 + 150 * math.sin(t * 5)
        s.append(f"<g transform='translate({bx:.0f},{vy - 360:.0f}) rotate({20 * math.sin(t * 5):.0f})'>"
                 f"<rect x='-10' y='-170' width='20' height='120' rx='8' fill='#c9853a' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='-16' y='-56' width='32' height='22' fill='#c9ced6' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M-18 -34 L-22 10 L22 10 L18 -34 Z' fill='#f2d48a' stroke='{INK}' stroke-width='5'/></g>")
        for k in range(5):
            f = (t * 2 + k / 5) % 1
            s.append(f"<circle cx='{bx + (k - 2) * 30:.0f}' cy='{vy - 340 - f * 60:.0f}' r='{6 + 4 * f:.0f}' fill='#c89a6a' opacity='{1 - f:.2f}'/>")
    # partículas de cacao que giran alrededor de la vasija
    if brillo > 0:
        for i in range(10):
            a = t * 1.5 + i * 0.628
            px = 960 + 300 * math.cos(a); py = vy - 150 + 120 * math.sin(a)
            s.append(grano(px, py, 0.8 * brillo, "#7a3b5e", 0, a * 50))
        s.append(destellos(960, vy - 160, seg(t, m[2] + 0.2, m[2] + 1.8), 14, 420))
    # línea del tiempo (frase 3): vasija antigua -> 1.500 años -> pirámide maya
    lt = seg(t, m[3] - 0.2, m[3] + 0.8)
    if lt > 0:
        flecha = seg(t, m[3] + 0.6, m[3] + 2.6)
        y0 = 330
        s.append(f"<g opacity='{lt:.2f}'>"
                 f"<rect x='300' y='{y0 - 22}' width='1320' height='44' rx='22' fill='#fff8e6' stroke='{INK}' stroke-width='7'/>"
                 f"<rect x='310' y='{y0 - 12}' width='{lerp(0, 1100, flecha):.0f}' height='24' rx='12' fill='#f39a2b'/>"
                 + vasija(330, y0 - 30, 0.42) + piramide(1580, y0 - 26, 0.62) +
                 f"<path d='M{lerp(310, 1410, flecha):.0f} {y0 - 34} l40 34 l-40 34 Z' fill='#e8382f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # Mazorquín llega por el remolino del tiempo
    rem = 1 - seg(t, 0.4, 2.6)
    gira = 360 * (1 - seg(t, 0, 2.2)) * 2
    mx = lerp(960, 330, seg(t, 0.8, 2.8)); my = lerp(420, 580, seg(t, 0.8, 2.8)) + 18 * math.sin(t * 2)
    s.append(mazorquin(mx, my, lerp(0.2, 0.7, seg(t, 0, 2.2)), t, ang=gira + 4 * math.sin(t * 1.5), feliz=float(t > m[2] + 0.5)))
    s.append(remolino(960, 470, t, rem, 900))
    return "".join(s)


# ================= capítulo 4: los seis cristales =================
def tableta(x, y, s, ang=0.0, brillo=0.0, parte=0.0, gota=0.0):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"]
    for lado in (-1, 1):
        dx = lado * 40 * parte
        rot = lado * 12 * parte
        g.append(f"<g transform='translate({dx:.0f},{-30 * parte:.0f}) rotate({rot:.1f})'>")
        x0 = -240 if lado < 0 else 0
        g.append(f"<rect x='{x0}' y='-120' width='240' height='240' fill='{CHOCO}' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(3):
            for j in range(4):
                g.append(f"<rect x='{x0 + 10 + i * 76}' y='{-110 + j * 56}' width='68' height='48' rx='6' fill='{CHOCO2}' stroke='{mix(CHOCO, '#000000', 0.3)}' stroke-width='4'/>")
        g.append("</g>")
    if brillo > 0:
        sx = lerp(-300, 300, brillo)
        g.append(f"<path d='M{sx - 40:.0f} -120 L{sx + 30:.0f} -120 L{sx - 30:.0f} 120 L{sx - 100:.0f} 120 Z' fill='#ffffff' opacity='{0.45 * math.sin(math.pi * brillo):.2f}'/>")
    g.append("</g>")
    return "".join(g)


def cristal(x, y, s, n, col, brillo=0.0, op=1.0):
    if op <= 0:
        return ""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"]
    if brillo > 0:
        g.append(f"<circle r='120' fill='#fff3a0' opacity='{0.5 * brillo:.2f}'/>")
    forma = [
        "M0 -70 L40 0 L0 70 L-40 0 Z",
        "M-50 -40 L50 -40 L50 40 L-50 40 Z",
        "M0 -70 L60 -35 L60 35 L0 70 L-60 35 L-60 -35 Z",
        "M-30 -70 L30 -70 L60 0 L30 70 L-30 70 L-60 0 Z",
        "M0 -80 L50 -30 L35 70 L-35 70 L-50 -30 Z",
        "M-20 -75 L20 -75 L55 -20 L40 70 L-40 70 L-55 -20 Z",
    ][n - 1]
    g.append(f"<path d='{forma}' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='{forma}' fill='#ffffff' opacity='0.25' transform='scale(0.5) translate(-20,-30)'/>")
    for k in range(n):
        dx = (k - (n - 1) / 2) * 20
        g.append(f"<circle cx='{dx:.0f}' cy='112' r='8' fill='{INK}'/>")
    g.append("</g>")
    return "".join(g)


def fabrica(t, id_="c4"):
    s = [f"<rect width='{W}' height='{H}' fill='#f6e2c8'/>"]
    for i in range(12):
        for j in range(9):
            s.append(f"<rect x='{i * 170 - 20 + (j % 2) * 85}' y='{j * 90}' width='160' height='80' fill='#f1d8b8' stroke='#e2c29a' stroke-width='4'/>")
    for wx in (300, 1500):
        s.append(f"<rect x='{wx - 140}' y='170' width='280' height='300' rx='20' fill='#bfe6ff' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M{wx} 170 L{wx} 470 M{wx - 140} 320 L{wx + 140} 320' stroke='{INK}' stroke-width='8'/>"
                 f"<path d='M{wx - 110} 220 L{wx - 60} 200' stroke='#ffffff' stroke-width='10' stroke-linecap='round'/>")
    s.append(f"<path d='M-20 120 L1940 120' stroke='{INK}' stroke-width='34'/><path d='M-20 120 L1940 120' stroke='#c98a4a' stroke-width='20'/>")
    s.append(f"<rect x='-20' y='860' width='1960' height='240' fill='#c99a72' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(10):
        s.append(f"<path d='M{i * 220} 860 L{i * 220 - 80} 1080' stroke='#b4845c' stroke-width='6'/>")
    return "".join(s)


def esc_cristales(t, dur, m):
    s = [fabrica(t)]
    # mesa de mármol con chocolate fundido que cae de una olla de cobre
    s.append(f"<rect x='470' y='700' width='980' height='70' rx='10' fill='#eeeeea' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M520 720 q80 20 160 -6 M900 740 q60 -14 140 6 M1200 724 q50 18 120 0' fill='none' stroke='#c9c9c2' stroke-width='5'/>"
             f"<rect x='520' y='770' width='50' height='100' fill='#8a8f96' stroke='{INK}' stroke-width='7'/><rect x='1350' y='770' width='50' height='100' fill='#8a8f96' stroke='{INK}' stroke-width='7'/>")
    cae = 1 - seg(t, m[1] + 2.5, m[1] + 3.5)
    charco = seg(t, 0.5, m[1] + 1.0)
    s.append(f"<ellipse cx='960' cy='702' rx='{lerp(60, 380, charco):.0f}' ry='{lerp(8, 20, charco):.0f}' fill='{CHOCO}' stroke='{INK}' stroke-width='6'/>")
    ola = seg(t, 0.2, 1.4)
    s.append(f"<g transform='translate(760,330) rotate({lerp(0, 38, ola) * cae + 0:.1f})'>"
             f"<path d='M-120 -100 L120 -100 L100 90 Q0 130 -100 90 Z' fill='#d9773a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<ellipse cx='0' cy='-100' rx='120' ry='26' fill='{CHOCO}' stroke='{INK}' stroke-width='7'/>"
             f"<path d='M-100 -40 L100 -40' stroke='#b85a2a' stroke-width='10'/><path d='M-90 -70 Q-80 20 -60 70' stroke='#f0a06a' stroke-width='10' stroke-linecap='round' fill='none'/></g>")
    if cae > 0.05 and ola > 0.5:
        sw = 6 * math.sin(t * 6)
        s.append(f"<path d='M860 290 Q940 330 {950 + sw:.0f} 450 L{955 + sw:.0f} 700' fill='none' stroke='{INK}' stroke-width='{36 * cae + 8:.0f}' stroke-linecap='round'/>"
                 f"<path d='M860 290 Q940 330 {950 + sw:.0f} 450 L{955 + sw:.0f} 700' fill='none' stroke='{CHOCO}' stroke-width='{36 * cae:.0f}' stroke-linecap='round'/>")
    # espátula que extiende y enfría (templado)
    esp = seg(t, m[1] + 1.8, m[1] + 2.4) * (1 - seg(t, m[2] - 0.4, m[2]))
    if esp > 0:
        ex = 960 + 280 * math.sin(t * 2.6)
        s.append(f"<g transform='translate({ex:.0f},640) rotate({-30 + 10 * math.cos(t * 2.6):.0f})' opacity='{esp:.2f}'>"
                 f"<rect x='-70' y='-10' width='140' height='70' rx='8' fill='#c9ced6' stroke='{INK}' stroke-width='7'/>"
                 f"<rect x='-16' y='-170' width='32' height='160' rx='12' fill='#a8703e' stroke='{INK}' stroke-width='7'/></g>")
    s.append(termometro(1640, 760, lerp(0.5, 0.35, seg(t, m[1] + 2, m[2])), seg(t, m[1] + 1.4, m[1] + 2.0) * (1 - seg(t, m[2] - 0.2, m[2] + 0.3))))
    # cristales (frase 2) dentro de una gran lupa
    cr = seg(t, m[2] - 0.2, m[2] + 0.6) * (1 - seg(t, m[3] + 2.6, m[3] + 3.2))
    if cr > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#2a1a14' opacity='{0.45 * cr:.2f}'/>")
        s.append(f"<g opacity='{cr:.2f}'><rect x='250' y='330' width='1420' height='480' rx='60' fill='#fff8ec' stroke='{INK}' stroke-width='{LW}'/></g>")
        cols = ["#b9d8f0", "#c8f0c0", "#f0e0a8", "#f0c0d8", "#ffd24a", "#d8c8f0"]
        v = seg(t, m[3], m[3] + 0.8)
        for i in range(6):
            ap = seg(t, m[2] + 0.4 + i * 0.35, m[2] + 0.8 + i * 0.35)
            es5 = i == 4
            sc = 1.25 * (0.6 + 0.4 * ease(ap)) * (1 + (0.35 * v if es5 else -0.12 * v))
            op = cr * ap * (1 if es5 else 1 - 0.55 * v)
            s.append(cristal(410 + i * 220, 530 + (-20 * v if es5 else 0) + 8 * math.sin(t * 2 + i), sc, i + 1, cols[i], v if es5 else 0, op))
        s.append(destellos(410 + 4 * 220, 520, seg(t, m[3] + 0.3, m[3] + 1.8), 12, 200))
    # tableta brillante que cruje (frase 3) y Mazorquín se la come (frase 4)
    tb = seg(t, m[3] + 2.8, m[3] + 3.4)
    if tb > 0:
        parte = seg(t, m[3] + 4.2, m[3] + 4.5)
        come = seg(t, m[4] - 0.2, m[4] + 1.6)
        s.append(f"<g opacity='{tb * (1 - come):.2f}'>{tableta(1150, 470, 1.05 * (0.7 + 0.3 * ease(tb)), 0, seg(t, m[3] + 3.2, m[3] + 4.2), parte)}</g>")
        if 0 < parte < 1 or (t - (m[3] + 4.2)) < 0.8:
            k = seg(t, m[3] + 4.2, m[3] + 5.0)
            if 0 < k < 1:
                s.append(f"<polygon points='" + " ".join(f"{1150 + (70 if i % 2 == 0 else 30) * (1 + k) * math.cos(i * math.pi / 6):.0f},{450 + (70 if i % 2 == 0 else 30) * (1 + k) * math.sin(i * math.pi / 6):.0f}" for i in range(12))
                         + f"' fill='#fff6a8' stroke='{INK}' stroke-width='5' opacity='{1 - k:.2f}'/>")
    come = seg(t, m[4] - 0.2, m[4] + 1.6)
    mx = lerp(-250, 300, seg(t, 0, 2.6)) + lerp(0, 520, come) - 120 * cr
    my = 520 + 20 * math.sin(t * 2.2) + 330 * cr
    if come > 0:
        # trocito que se funde
        fx, fy = lerp(1190, mx + 100, come), lerp(470, my + 30, come)
        fun = seg(t, m[4] + 1.0, m[4] + 2.4)
        if fun < 1:
            s.append(f"<rect x='{fx - 40 * (1 - fun * 0.5):.0f}' y='{fy - 30:.0f}' width='{80 * (1 - fun * 0.5):.0f}' height='{60 * (1 - fun * 0.6):.0f}' rx='{6 + 20 * fun:.0f}' fill='{CHOCO2}' stroke='{INK}' stroke-width='5'/>")
        s.append(termometro(1500, 760, 0.8, seg(t, m[4] + 1.2, m[4] + 1.8) * (1 - seg(t, m[5] - 0.4, m[5]))))
    feliz = seg(t, m[4] + 1.6, m[4] + 1.8)
    s.append(mazorquin(mx, my, 0.72, t, ang=4 * math.sin(t * 1.7), feliz=feliz))
    if feliz > 0:
        for i in range(4):
            f = ((t - m[4]) * 0.6 + i / 4) % 1
            s.append(f"<path transform='translate({mx + 90 + 50 * math.sin(i * 2 + t):.0f},{my - 120 - f * 220:.0f}) scale({1.4 + 0.3 * (i % 2):.2f})' d='M0 18 C-30 -6 -22 -30 0 -16 C22 -30 30 -6 0 18 Z' fill='#ff5a8a' stroke='{INK}' stroke-width='4' opacity='{feliz * (1 - f):.2f}'/>")
    return "".join(s)


# ================= capítulo 5: la tableta gigante =================
E_CUERPO = "M-200 -250 Q-205 -365 -80 -388 Q60 -402 150 -362 Q215 -322 210 -222 Q205 -150 140 -140 L-150 -140 Q-205 -155 -200 -250 Z"
E_CABEZA = "M120 -380 Q160 -452 240 -442 Q322 -426 326 -340 Q330 -282 300 -252 L250 -232 Q190 -230 150 -270 Z"


def elefante(x, y, s, t, anda=0.0, trompa=0.0, dirx=1):
    """Elefante africano de perfil (mira a la derecha; dirx=-1 lo gira)."""
    col, osc = "#9aa0a8", "#81878f"
    parp = 0.15 if (t % 4.4) < 0.13 else 1
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    for i, lx in enumerate((-150, 70)):
        sw = anda * 16 * math.sin(t * 5 + i * math.pi)
        g.append(f"<rect x='{lx - 30 + sw:.0f}' y='-200' width='60' height='198' rx='20' fill='{osc}' stroke='{INK}' stroke-width='7'/>")
    cw = 8 * math.sin(t * 2.6)
    g.append(f"<path d='M-198 -270 Q-226 -220 {-222 + cw:.0f} -170' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
             f"<ellipse cx='{-222 + cw:.0f}' cy='-160' rx='8' ry='14' fill='#3a3a3a'/>")
    g.append(f"<path d='{E_CUERPO}' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i, lx in enumerate((-100, 120)):
        sw = anda * 16 * math.sin(t * 5 + i * math.pi + 0.8)
        g.append(f"<rect x='{lx - 32 + sw:.0f}' y='-200' width='64' height='198' rx='22' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<path d='M{lx - 18 + sw:.0f} -10 q6 -8 12 0 M{lx + 6 + sw:.0f} -10 q6 -8 12 0' fill='none' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<path d='{E_CABEZA}' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    tx2, ty2 = lerp(330, 430, trompa), lerp(-70, -520, trompa)
    tx1, ty1 = lerp(350, 430, trompa), lerp(-180, -330, trompa)
    sw = 14 * math.sin(t * 1.8) * (1 - trompa)
    d = f"M292 -280 Q{tx1 + sw:.0f} {ty1:.0f} {tx2 + sw * 1.4:.0f} {ty2:.0f}"
    g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='66' stroke-linecap='round'/>"
             f"<path d='{d}' fill='none' stroke='{col}' stroke-width='48' stroke-linecap='round'/>")
    for k in range(5):
        f = 0.25 + k * 0.14
        px = (1 - f) ** 2 * 292 + 2 * (1 - f) * f * (tx1 + sw) + f * f * (tx2 + sw * 1.4)
        py = (1 - f) ** 2 * -280 + 2 * (1 - f) * f * ty1 + f * f * ty2
        g.append(f"<path d='M{px - 16:.0f} {py:.0f} q16 -6 32 0' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append(f"<path d='M286 -262 Q330 -220 356 -238 Q340 -256 300 -270 Z' fill='#fffbea' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    sx = 1 - 0.22 * (0.5 + 0.5 * math.sin(t * 3.2))
    g.append(f"<g transform='translate(176,-330) scale({sx:.3f},1) translate(-176,330)'>"
             f"<path d='M176 -420 Q70 -452 44 -356 Q30 -262 84 -200 Q126 -168 156 -214 Q176 -262 180 -330 Z' fill='#a9a0a6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M160 -396 Q92 -412 76 -350 Q66 -280 104 -232' fill='none' stroke='#c99aa3' stroke-width='14' stroke-linecap='round'/></g>")
    g.append(f"<g transform='translate(258,-346) scale(1,{parp})'><circle r='10' fill='{INK}'/><circle cx='-3' cy='-4' r='3.5' fill='#fff'/></g>"
             f"<path d='M240 -366 Q258 -374 274 -364' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def losa(x, y, s, t, medidas=0.0):
    """La tableta gigante vista en perspectiva: cara de arriba con onzas y canto grueso."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    top = "M-200 -60 L120 -60 L200 -150 L-120 -150 Z"
    g.append(f"<path d='M-200 -60 L120 -60 L120 0 L-200 0 Z' fill='{CHOCO}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M120 -60 L200 -150 L200 -90 L120 0 Z' fill='#4a2818' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='{top}' fill='{CHOCO2}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i in range(1, 5):
        f = i / 5
        g.append(f"<path d='M{lerp(-200, 120, f):.0f} -60 L{lerp(-120, 200, f):.0f} -150' stroke='{CHOCO}' stroke-width='6'/>")
        g.append(f"<path d='M{lerp(-200, -120, f):.0f} {lerp(-60, -150, f):.0f} L{lerp(120, 200, f):.0f} {lerp(-60, -150, f):.0f}' stroke='{CHOCO}' stroke-width='6'/>")
    g.append(f"<path d='M-150 -78 L-90 -78' stroke='#a8683e' stroke-width='8' stroke-linecap='round' opacity='0.8'/>")
    if medidas > 0:
        o = medidas
        g.append(f"<g opacity='{o:.2f}'><path d='M-200 30 L{lerp(-200, 120, o):.0f} 30' stroke='#ffe14d' stroke-width='10' stroke-linecap='round'/>"
                 f"<path d='M-200 16 L-200 44 M{lerp(-200, 120, o):.0f} 16 L{lerp(-200, 120, o):.0f} 44' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M150 10 L{lerp(150, 230, o):.0f} {lerp(10, -80, o):.0f}' stroke='#ffe14d' stroke-width='10' stroke-linecap='round'/></g>")
    g.append("</g>")
    return "".join(g)


def esc_gigante(t, dur, m):
    s = [f"<rect width='{W}' height='{H}' fill='#dfe8f0'/>"]
    for i in range(6):
        wx = 120 + i * 340
        s.append(f"<rect x='{wx}' y='150' width='220' height='330' rx='16' fill='#cfe9ff' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M{wx + 110} 150 L{wx + 110} 480 M{wx} 315 L{wx + 220} 315' stroke='{INK}' stroke-width='6'/>")
        nx = (t * 12 + i * 90) % 220
        s.append(f"<ellipse cx='{wx + nx:.0f}' cy='220' rx='40' ry='14' fill='#ffffff' opacity='0.8'/>")
    s.append(f"<rect x='-20' y='900' width='1960' height='200' fill='#b9c2cc' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(12):
        s.append(f"<path d='M{i * 180} 900 L{i * 180 - 70} 1080' stroke='#a3acb6' stroke-width='6'/>")
    # gran balanza
    elef = seg(t, m[3] - 0.4, m[3] + 2.0)
    osc = math.exp(-max(0, t - (m[3] + 2.0)) * 1.6) * math.sin(max(0, t - (m[3] + 2.0)) * 6) if t > m[3] + 2.0 else 0
    losa_ap = seg(t, m[1] - 0.3, m[1] + 1.4)
    inclina = 1.0 * losa_ap * (1 - seg(t, m[3] + 1.4, m[3] + 2.2)) + 0.25 * osc
    cx, cy = 960, 430
    a = math.radians(12 * inclina)
    L = 560
    lx, ly = cx - L * math.cos(a), cy + L * math.sin(a)
    rx, ry = cx + L * math.cos(a), cy - L * math.sin(a)
    s.append(f"<path d='M{cx - 150} 900 L{cx - 40} {cy} L{cx + 40} {cy} L{cx + 150} 900 Z' fill='#e6c24a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M{cx - 20} 520 L{cx - 20} 860' stroke='#f5dc7a' stroke-width='12' stroke-linecap='round'/>")
    s.append(f"<path d='M{lx:.0f} {ly:.0f} L{rx:.0f} {ry:.0f}' stroke='{INK}' stroke-width='40' stroke-linecap='round'/><path d='M{lx:.0f} {ly:.0f} L{rx:.0f} {ry:.0f}' stroke='#e6c24a' stroke-width='24' stroke-linecap='round'/>")
    s.append(f"<circle cx='{cx}' cy='{cy}' r='30' fill='#f5dc7a' stroke='{INK}' stroke-width='8'/>")
    # aguja
    s.append(f"<path d='M{cx} {cy} L{cx + 140 * math.sin(a):.0f} {cy + 140 * math.cos(a) * -1 + 0:.0f}' stroke='#e8382f' stroke-width='10' stroke-linecap='round'/>")
    plato_y = 300
    for px, py, cual in ((lx, ly, "losa"), (rx, ry, "elef")):
        by = py + plato_y
        s.append(f"<path d='M{px:.0f} {py:.0f} L{px - 230:.0f} {by:.0f} M{px:.0f} {py:.0f} L{px + 230:.0f} {by:.0f}' stroke='{INK}' stroke-width='7'/>")
        if cual == "losa" and losa_ap > 0:
            ox = lerp(-700, 0, ease(losa_ap))
            s.append(losa(px + ox, by - 4 - 120 * (1 - losa_ap) * 0, 1.05, t, seg(t, m[2] + 0.2, m[2] + 1.4)))
        if cual == "elef":
            ex = lerp(2400, px - 40, elef)
            s.append(elefante(ex, by - 4, 0.62, t, anda=1.0 if 0 < elef < 1 else 0.0,
                              trompa=0.9 * seg(t, m[3] + 2.6, m[3] + 3.2) * (1 - seg(t, m[4] + 2, m[4] + 3)), dirx=-1 if elef < 1 else -1))
        s.append(f"<path d='M{px - 260:.0f} {by:.0f} Q{px:.0f} {by + 60:.0f} {px + 260:.0f} {by:.0f} Z' fill='#e6c24a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(destellos(cx, cy + 120, seg(t, m[3] + 2.2, m[3] + 3.8), 14, 520))
    # Mazorquín, diminuto al lado de la tableta
    mx = lerp(-200, 600, seg(t, 0, 2.6)); my = 660 + 20 * math.sin(t * 2.4)
    mx = lerp(mx, 960, seg(t, m[1], m[1] + 1.5))
    my = lerp(my, 760, seg(t, m[1], m[1] + 1.5))
    s.append(mazorquin(mx, my, 0.5, t, ang=4 * math.sin(t * 1.8), feliz=float(t > m[3] + 2.2), mira=-1.0 if m[1] < t < m[3] else 1.0))
    # medalla de récord y confeti (frase 4)
    md = seg(t, m[4] - 0.2, m[4] + 0.6)
    if md > 0:
        for i, (fx, fy, fa, v) in enumerate(CONFETI):
            yy = fy + (t - m[4]) * v
            if yy > 1100:
                continue
            col = ["#e8382f", "#ffd23f", "#4fd36b", "#3a8dff", "#e85aa8"][i % 5]
            s.append(f"<rect x='{fx + 30 * math.sin(t * 2 + fa):.0f}' y='{yy:.0f}' width='18' height='10' fill='{col}' stroke='{INK}' stroke-width='2' transform='rotate({(t * 200 + fa * 60) % 360:.0f} {fx:.0f} {yy:.0f})'/>")
        k = 0.6 + 0.4 * ease(md)
        s.append(f"<g transform='translate(960,680) scale({k:.2f})' opacity='{md:.2f}'>"
                 f"<path d='M-50 -140 L-20 -40 L20 -40 L50 -140 Z' fill='#3a8dff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M-50 -140 L-20 -40 L0 -40 L-10 -140 Z' fill='#e8382f'/>"
                 f"<circle r='90' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/><circle r='64' fill='#ffe680' stroke='#d9a400' stroke-width='6'/>"
                 f"<path d='M0 -40 L12 -12 L42 -12 L18 6 L26 36 L0 18 L-26 36 L-18 6 L-42 -12 L-12 -12 Z' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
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
    sy = lerp(330, 380, seg(t, 0, dur))
    s = [selva(t, "c6", "#ff9a6a", "#ffe0a8", sol_=False,
               extra=f"<circle cx='1000' cy='{sy:.0f}' r='240' fill='#fff0b0' opacity='0.35'/>"
                     f"<circle cx='1000' cy='{sy:.0f}' r='120' fill='#ffc24d' stroke='{INK}' stroke-width='{LW}'/>")]
    s.append(f"<g opacity='0.9'>{arbol_cacao(260, 920, t)}</g>")
    s.append(suelo_selva(900, t))
    llega = seg(t, 0, 2.6)
    lx = lerp(-250, 560, llega) + lerp(0, -60, seg(t, m[1] - 0.5, m[1] + 1.0))
    ly = 640 + 20 * math.sin(t * 2.2)
    s.append(mazorquin(lx, ly, 0.85, t, ang=5 * math.sin(t * 1.8), guino=(m[3] + 0.4 < t < m[3] + 0.8), feliz=float(t > m[3] + 0.9)))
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
    {"titulo": "¿Sin un mosquito no habría chocolate?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que, sin un mosquito más pequeño que la cabeza de un alfiler, no habría chocolate?",
                "Hoy lo descubrimos con Mazorquín, nuestra mazorca voladora.",
                "Y al final verás una tableta que pesaba como un elefante.",
                "¡Suscríbete y despegamos!"]},
    {"titulo": "1. Flores en el tronco y un mosquito diminuto", "escena": esc_flores, "tarjeta": "CAPÍTULO 1 · EL MOSQUITO DEL CHOCOLATE",
     "frases": ["Primera parada: la selva, delante de un árbol de cacao.",
                "¡Mira qué raro! Sus flores no salen en las ramitas: brotan pegadas al tronco.",
                "Son diminutas, y las polinizan sobre todo unos mosquitos más pequeños que la cabeza de un alfiler.",
                "Por eso, en las plantaciones, de cada mil flores solo unas tres llegan a convertirse en mazorca.",
                "¡Cada tableta de chocolate empieza con el trabajo de un mosquito!"],
     "grandes": {3: "3 DE CADA 1.000"}, "extra": 1.6},
    {"titulo": "2. El grano que no sabe a chocolate", "escena": esc_fermento, "tarjeta": "CAPÍTULO 2 · EL SABOR ESCONDIDO",
     "frases": ["Las mazorcas crecen y maduran. Abrimos una y… ¡sorpresa!",
                "Dentro hay decenas de granos envueltos en una pulpa blanca y dulce.",
                "Pero si muerdes un grano recién sacado, no sabe a chocolate: ¡es amargo!",
                "Por eso los granos se amontonan bajo hojas de plátano unos cinco días, y levaduras y bacterias los fermentan.",
                "El montón se calienta a más de cincuenta grados, ¡y así empieza a nacer el sabor a chocolate!",
                "Pero… ¿quién fue el primero en probar el cacao? La respuesta está muy lejos en el tiempo."],
     "grandes": {2: "¡AMARGO!", 4: "+50 °C"}},
    {"titulo": "3. El chocolate más antiguo", "escena": esc_antiguo, "tarjeta": "CAPÍTULO 3 · VIAJE AL PASADO",
     "frases": ["Mazorquín viaja atrás en el tiempo, hasta la Amazonia de Ecuador.",
                "Allí, unos arqueólogos desenterraron vasijas de barro con restos de cacao.",
                "Tienen unos cinco mil trescientos años: ¡es el rastro de cacao más antiguo que se conoce!",
                "Es unos mil quinientos años antes de lo que se pensaba, y no en México, sino en Sudamérica."],
     "grandes": {2: "5.300 AÑOS"}, "extra": 1.6},
    {"titulo": "4. El secreto de los seis cristales", "escena": esc_cristales, "tarjeta": "CAPÍTULO 4 · SEIS CRISTALES",
     "frases": ["De vuelta al presente, entramos en una fábrica de chocolate.",
                "El chocolate fundido se enfría y se calienta con muchísimo cuidado. ¿Por qué tanto lío?",
                "Porque la manteca de cacao puede formar seis tipos de cristales distintos.",
                "Solo uno, el número cinco, da un chocolate brillante, que cruje al partirlo y que se funde a unos treinta y cuatro grados.",
                "Tu cuerpo está a unos treinta y siete: ¡por eso se derrite tan rico en la boca!",
                "Pero lo que nos espera en la última parada es todavía más gordo…"],
     "grandes": {2: "6 CRISTALES", 3: "34 °C"}},
    {"titulo": "5. La tableta que pesaba como un elefante", "escena": esc_gigante, "tarjeta": "CAPÍTULO 5 · LA TABLETA GIGANTE",
     "frases": ["Última parada: Inglaterra, en el año dos mil once.",
                "Una fábrica de chocolate preparó una tableta… ¡gigantesca!",
                "Medía cuatro metros de largo y cuatro de ancho: más que el suelo de muchos dormitorios.",
                "Y pesaba cinco mil setecientos noventa y dos kilos… ¡casi lo mismo que un elefante africano macho!",
                "Es la tableta de chocolate más grande del mundo, según el libro Guinness de los récords."],
     "grandes": {2: "4 x 4 m", 3: "5.792 kg"}, "extra": 1.5},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así, del mosquito diminuto a la tableta gigante, termina nuestro viaje de hoy.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
