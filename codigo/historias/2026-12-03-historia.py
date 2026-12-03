"""Episodio: "Errores que cambiaron el mundo" con Chispa, una bombillita voladora con hélice (personaje original).

Datos (verificados el 03-12-2026):
- Rayos X: en noviembre de 1895 Wilhelm Röntgen vio que una pantalla fluorescente de su laboratorio brillaba
  aunque había tapado su tubo con cartón negro: unos rayos invisibles lo atravesaban. El 22-12-1895 radiografió
  la mano de su esposa Anna Bertha (se ven los huesos y el anillo) y ella exclamó «He visto mi muerte». En
  semanas los médicos ya los usaban para ver fracturas; en 1901 recibió el primer Nobel de Física
  (NobelPrize.org «Speed read: An illuminating accident»; PBS NewsHour «I have seen my death»).
- Malva: en la Semana Santa de 1856, William Henry Perkin, de 18 años, intentaba fabricar quinina (medicina
  contra la malaria) en el laboratorio de su casa con sustancias derivadas del alquitrán de hulla (carbón) y
  obtuvo una sustancia de un morado intenso: la malva, el primer tinte sintético que se comercializó; la
  reina Victoria adoptó un color parecido y se puso de moda (Science History Institute «William Henry Perkin»;
  Wikipedia «William Henry Perkin»).
- Teflón: el 6 de abril de 1938 Roy Plunkett (DuPont, Nueva Jersey), que buscaba nuevos gases refrigerantes,
  abrió una bombona de tetrafluoroetileno: no salía gas, pero pesaba lo mismo; al cortarla encontró un polvo
  blanco y ceroso, el PTFE (teflón). En 1954 Marc Grégoire inventó las primeras sartenes antiadherentes de PTFE
  (Science History Institute «Roy J. Plunkett»; APS News «April 6, 1938: Discovery of Teflon», 2021).
- Notas adhesivas: en 1968 Spencer Silver (3M) creó un adhesivo de baja adherencia que se pegaba y despegaba;
  durante años no se le encontró uso, hasta que su compañero Art Fry, cansado de que se le cayeran los
  marcapáginas del libro de himnos del coro de su iglesia, lo usó en ellos; se vendieron en todo EE. UU. en
  1980 (Lemelson-MIT «Art Fry & Spencer Silver»; NPR 26-07-2014 «An idea that stuck»).
- Fondo cósmico de microondas: con la gran antena de bocina de Bell Labs en Holmdel (Nueva Jersey), Arno
  Penzias y Robert Wilson captaron en los años 60 un ruido que llegaba de todas direcciones; sospecharon de las
  palomas que anidaban en la antena y limpiaron sus excrementos, pero el ruido seguía: era la radiación de
  fondo que quedó del Big Bang, a unos 3 grados sobre el cero absoluto. Nobel de Física 1978. Parte de la
  «nieve» de las teles analógicas viene de ella (APS News «Discovery of the Cosmic Microwave Background»;
  NobelPrize.org «Speed read: Tuning in to Big Bang's Echo»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-03-historia"
TITULO = "Errores que cambiaron el mundo"
VOZ = "em_santa"
VELOCIDAD = 1.0
MUSICA = 13

W, H = 1920, 1080
rng = np.random.default_rng(1203)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 760), rng.uniform(2, 4.5), rng.uniform(0, 6)) for _ in range(90)]
CHISPAS = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(3, 7), rng.uniform(0, 6)) for _ in range(40)]
MANCHAS = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(25, 70), ["#ff9a3d", "#ffd23f", "#5ac8ff", "#2f6fd6", "#ff6a3d", "#9be3ff"][i % 6]) for i in range(70)]


# ================= piezas comunes =================
def chispa(x, y, s, t, brillo=1.0, ang=0.0, guino=False, sorpresa=0.0):
    """Chispa: bombillita voladora con hélice, ojos grandes que parpadean y bracitos."""
    parp = 0.12 if (t % 3.4) < 0.13 or guino else 1.0
    rot = abs(math.cos(t * 22))
    vidrio = mix("#fff6cf", "#fff07a", brillo)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    g.append(f"<circle cx='0' cy='-40' r='{150 + 10 * math.sin(t * 5):.0f}' fill='#fff3a0' opacity='{0.10 + 0.18 * brillo:.2f}'/>")
    g.append(f"<circle cx='0' cy='-40' r='{110 + 6 * math.sin(t * 5):.0f}' fill='#fff3a0' opacity='{0.10 + 0.15 * brillo:.2f}'/>")
    # hélice
    g.append(f"<rect x='-6' y='-150' width='12' height='34' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='0' cy='-152' rx='{12 + 78 * rot:.0f}' ry='11' fill='#ff6a5a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-152' r='9' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    # bracitos
    a1 = 18 * math.sin(t * 6); a2 = 18 * math.sin(t * 6 + 2)
    g.append(f"<path d='M-70 -10 Q-100 {-20 + a1:.0f} -118 {-44 + a1:.0f}' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    g.append(f"<path d='M70 -10 Q100 {-20 + a2:.0f} 118 {-44 + a2:.0f}' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    g.append(f"<circle cx='-118' cy='{-44 + a1:.0f}' r='12' fill='#fff' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle cx='118' cy='{-44 + a2:.0f}' r='12' fill='#fff' stroke='{INK}' stroke-width='5'/>")
    # casquillo
    g.append(f"<rect x='-38' y='36' width='76' height='54' rx='8' fill='#c3cad2' stroke='{INK}' stroke-width='{LW}'/>")
    for yy in (52, 68):
        g.append(f"<path d='M-36 {yy} L36 {yy + 6}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M-22 90 Q0 116 22 90 Z' fill='#4a4f58' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cristal
    g.append(f"<path d='M-36 40 Q-40 14 -62 -6 A82 82 0 1 1 62 -6 Q40 14 36 40 Z' fill='{vidrio}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("<path d='M-50 -70 A58 58 0 0 1 -12 -108' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.9'/>")
    # filamento
    g.append(f"<path d='M-14 38 L-14 14 L-8 4 L-2 14 L4 4 L10 14 L14 4 L14 38' fill='none' stroke='{mix('#c98a2a', '#ff7a1a', brillo)}' stroke-width='5' stroke-linejoin='round'/>")
    # cara
    ry = 18 * parp * (1 + 0.25 * sorpresa)
    for ex in (-26, 26):
        g.append(f"<ellipse cx='{ex}' cy='-52' rx='{16 * (1 + 0.2 * sorpresa):.1f}' ry='{max(2.5, ry):.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        if parp > 0.5:
            g.append(f"<circle cx='{ex + 3}' cy='-50' r='8' fill='{INK}'/><circle cx='{ex}' cy='-54' r='3' fill='#fff'/>")
    g.append("<ellipse cx='-44' cy='-24' rx='11' ry='7' fill='#ff9aa8' opacity='0.8'/><ellipse cx='44' cy='-24' rx='11' ry='7' fill='#ff9aa8' opacity='0.8'/>")
    if sorpresa > 0.5:
        g.append(f"<ellipse cx='0' cy='-14' rx='12' ry='15' fill='#7a2a20' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-20 -22 Q0 -2 20 -22' fill='#7a2a20' stroke='{INK}' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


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
    return 0 if t < a else (1 + 0.15 * math.sin(math.pi * k)) * ease(min(1, k * 1.6))


def mesa(y=760, col="#a5683a"):
    return (f"<rect x='-20' y='{y}' width='1960' height='40' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-20' y='{y + 40}' width='1960' height='{H - y}' fill='{mix(col, '#000000', 0.45)}'/>"
            f"<path d='M0 {y + 14} L1920 {y + 14}' stroke='{mix(col, '#000000', 0.2)}' stroke-width='5'/>")


def cielo_noche(t, top="#0b1033", bot="#2a2a6a"):
    s = [f"<defs><linearGradient id='cn' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{bot}'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#cn)'/>"]
    for x, y, r, f in ESTRELLAS:
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff8d8' opacity='{0.45 + 0.45 * math.sin(t * 2 + f):.2f}'/>")
    return "".join(s)


# ================= capítulo 0: gancho =================
def matraz(x, y, s, col, ang=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"
            f"<path d='M-18 -70 L-18 -20 L-60 50 Q-66 64 -50 64 L50 64 Q66 64 60 50 L18 -20 L18 -70 Z' fill='#e8f7ff' fill-opacity='0.85' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-42 22 L42 22 L58 50 Q62 60 50 60 L-50 60 Q-62 60 -58 50 Z' fill='{col}'/>"
            f"<rect x='-26' y='-82' width='52' height='16' rx='6' fill='#c3cad2' stroke='{INK}' stroke-width='6'/></g>")


def engranaje(x, y, r, ang, col):
    dientes = "".join(f"<rect x='-{r * 0.18:.0f}' y='{-r - r * 0.28:.0f}' width='{r * 0.36:.0f}' height='{r * 0.4:.0f}' rx='4' fill='{col}' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(0, 360, 45))
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f})'>{dientes}"
            f"<circle r='{r}' fill='{col}' stroke='{INK}' stroke-width='7'/><circle r='{r * 0.35:.0f}' fill='#2a2a6a' stroke='{INK}' stroke-width='6'/></g>")


def paloma(x, y, s, t, aleteo=0.0, dirx=1):
    a = 30 * math.sin(t * 16) * aleteo
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s * dirx:.2f},{s:.2f})'>"
            f"<path d='M-60 0 L-100 -12 L-96 10 L-60 14 Z' fill='#6f7887' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='4' rx='62' ry='34' fill='#a9b2c0' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M22 -14 Q40 -10 42 10' fill='none' stroke='#5fbf9a' stroke-width='12' stroke-linecap='round' opacity='0.85'/>"
            f"<circle cx='50' cy='-24' r='24' fill='#8f99a8' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M70 -26 L88 -20 L70 -16 Z' fill='#e0a33a' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='56' cy='-28' r='6' fill='#ff7a2a'/><circle cx='57' cy='-28' r='3' fill='{INK}'/>"
            f"<g transform='rotate({-a:.0f} -10 -6)'><path d='M-30 -6 Q-10 -60 30 -10 Z' fill='#8f99a8' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>"
            f"<path d='M-8 36 L-12 52 M12 36 L14 52' stroke='#e07a7a' stroke-width='6' stroke-linecap='round'/></g>")


def esc_intro(t, dur, m):
    s = [cielo_noche(t, "#1a1048", "#4a2a7a")]
    # remolino de inventos alrededor de Chispa
    cx, cy = 960, 560
    objs = [("matraz", "#8e2bd1"), ("eng", "#ffd23f"), ("nota", "#ffe14d"), ("matraz", "#4fd36b"), ("eng", "#5ac8ff"), ("sarten", "")]
    for i, (tipo, col) in enumerate(objs):
        a = t * 0.7 + i * 2 * math.pi / len(objs)
        ox, oy = cx + 560 * math.cos(a), cy + 250 * math.sin(a)
        if tipo == "matraz":
            s.append(matraz(ox, oy, 1.2, col, 20 * math.sin(t + i)))
        elif tipo == "eng":
            s.append(engranaje(ox, oy, 60, t * 60 * (1 if i % 2 else -1), col))
        elif tipo == "nota":
            s.append(f"<g transform='translate({ox:.0f},{oy:.0f}) rotate({15 * math.sin(t * 2):.0f})'><rect x='-55' y='-55' width='110' height='110' fill='{col}' stroke='{INK}' stroke-width='7'/><path d='M-55 -55 L55 -55 L55 -30 L-55 -30 Z' fill='#f5c400'/></g>")
        else:
            s.append(f"<g transform='translate({ox:.0f},{oy:.0f}) rotate({-20 + 10 * math.sin(t * 2):.0f})'><rect x='50' y='-12' width='110' height='24' rx='10' fill='#6a3a1e' stroke='{INK}' stroke-width='6'/>"
                     f"<ellipse rx='80' ry='30' fill='#3a3f4a' stroke='{INK}' stroke-width='7'/><ellipse cx='-6' rx='30' ry='14' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='-6' r='10' fill='#ffc21a'/></g>")
    # paloma que cruza cuando se anuncia la última parada
    if m[2] - 0.3 < t < m[3] + 0.5:
        k = seg(t, m[2] - 0.3, m[3] + 0.5)
        s.append(paloma(lerp(2050, -150, k), 330 + 30 * math.sin(t * 3), 1.0, t, 1.0, dirx=-1))
        s.append(f"<circle cx='1500' cy='330' r='{lerp(0, 260, seg(t, m[2] + 1.6, m[2] + 3.0)):.0f}' fill='#ffd8a0' opacity='{0.35 * (1 - seg(t, m[2] + 2.6, m[3] + 0.4)):.2f}'/>")
        s.append(destellos(1500, 330, seg(t, m[2] + 1.6, m[2] + 3.4), 12, 280))
    entra = seg(t, 0, 1.6)
    x = lerp(380, cx, entra); y = cy + 18 * math.sin(t * 2.4) - lerp(0, 700, seg(t, m[-1] + 0.4, dur))
    for i, (px, py, r, f) in enumerate(CHISPAS[:14]):
        k = (t * 1.2 + px) % 1
        s.append(f"<circle cx='{x - 90 - k * 200 + 20 * math.sin(f + t):.0f}' cy='{y + 60 + (py - 0.5) * 120 + k * 60:.0f}' r='{r * (1 - k):.1f}' fill='#ffe66a' opacity='{1 - k:.2f}'/>")
    s.append(chispa(x, y, 1.25, t, 1.0, ang=lerp(-25, 0, entra) + 6 * math.sin(t * 1.8), guino=(m[1] + 1.0 < t < m[1] + 1.3),
                    sorpresa=1.0 if (m[2] + 1.6 < t < m[3]) else 0.0))
    s.append(destellos(x, y - 40, seg(t, 0.0, 1.4), 12, 260))
    return "".join(s)


# ================= capítulo 1: rayos X =================
DEDOS = [  # (x base metacarpiano, x punta metacarpiano, ángulo, longitudes de falanges)
    (-55, -105, -14, (48, 32, 24)),
    (-20, -40, -5, (62, 42, 30)),
    (15, 20, 0, (68, 46, 32)),
    (48, 80, 8, (62, 42, 30)),
]


def mano_rx(cx, cy, s, op):
    """Radiografía de una mano (palma), con huesos blancos y el anillo en el dedo anular."""
    if op <= 0:
        return ""
    segs = []   # (x1,y1,x2,y2)
    # radio y cúbito
    segs.append((-30, 330, -26, 190)); segs.append((34, 330, 30, 186))
    carpo = [(-38, 160), (-10, 150), (18, 152), (44, 160), (-28, 128), (0, 122), (28, 124), (54, 134)]
    for xb, xt, ang, fal in DEDOS:
        segs.append((xb, 110, xt, -40))
        x, y = xt, -40
        a = math.radians(ang)
        for L in fal:
            x2, y2 = x + L * 1.7 * math.sin(a), y - L * 1.7 * math.cos(a)
            segs.append((x, y, x2, y2)); x, y = x2, y2
    # pulgar
    segs.append((70, 120, 140, 20))
    x, y = 140, 20
    for L in (54, 40):
        a = math.radians(32)
        x2, y2 = x + L * 1.5 * math.sin(a), y - L * 1.5 * math.cos(a)
        segs.append((x, y, x2, y2)); x, y = x2, y2

    def acorta(x1, y1, x2, y2, d=7):
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        return x1 + ux * d, y1 + uy * d, x2 - ux * d, y2 - uy * d
    g = [f"<g transform='translate({cx:.0f},{cy:.0f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    # carne (sombra translúcida)
    g.append("<path d='M-110 120 Q-120 -40 -100 -60 L120 -60 Q150 40 120 140 L60 340 L-60 340 Z' fill='#5d86a6' opacity='0.45'/>")
    for x1, y1, x2, y2 in segs[2:]:
        g.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#5d86a6' stroke-width='62' stroke-linecap='round' opacity='0.45'/>")
    for x1, y1, x2, y2 in segs:
        a, b, c, d = acorta(x1, y1, x2, y2)
        g.append(f"<line x1='{a:.0f}' y1='{b:.0f}' x2='{c:.0f}' y2='{d:.0f}' stroke='#a8cbe2' stroke-width='28' stroke-linecap='round'/>")
        g.append(f"<line x1='{a:.0f}' y1='{b:.0f}' x2='{c:.0f}' y2='{d:.0f}' stroke='#f4fbff' stroke-width='19' stroke-linecap='round'/>")
    for x, y in carpo:
        g.append(f"<circle cx='{x}' cy='{y}' r='15' fill='#f4fbff' stroke='#a8cbe2' stroke-width='5'/>")
    # anillo en el anular (2.º dedo de la lista: índice 1 -> falange proximal)
    xb, xt, ang, fal = DEDOS[1]
    a = math.radians(ang)
    rx_, ry_ = xt + fal[0] * 0.85 * math.sin(a), -40 - fal[0] * 0.85 * math.cos(a)
    g.append(f"<ellipse cx='{rx_:.0f}' cy='{ry_:.0f}' rx='30' ry='11' fill='none' stroke='#ffffff' stroke-width='12' transform='rotate({ang} {rx_:.0f} {ry_:.0f})'/>")
    g.append(f"<ellipse cx='{rx_:.0f}' cy='{ry_:.0f}' rx='30' ry='11' fill='none' stroke='#cfe9ff' stroke-width='4' transform='rotate({ang} {rx_:.0f} {ry_:.0f})'/>")
    g.append("</g>")
    return "".join(g)


def tubo(x, y, s, t, on):
    """Tubo de vacío de cristal con dos electrodos."""
    glow = 0.5 + 0.5 * math.sin(t * 20)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<rect x='-170' y='-8' width='60' height='16' fill='#c3cad2' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='110' y='-8' width='60' height='16' fill='#c3cad2' stroke='{INK}' stroke-width='5'/>"
            f"<ellipse rx='120' ry='62' fill='{mix('#e8f7ff', '#c8ffb0', on * glow)}' fill-opacity='0.85' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-110 0 L-40 0 M40 0 L110 0' stroke='#9aa3ad' stroke-width='10'/>"
            f"<rect x='-46' y='-22' width='12' height='44' fill='#7a8088' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='40' cy='0' r='16' fill='#7a8088' stroke='{INK}' stroke-width='4'/>"
            "<path d='M-80 -36 Q-40 -54 10 -48' fill='none' stroke='#fff' stroke-width='8' stroke-linecap='round'/></g>")


def lab_oscuro(t):
    s = [f"<rect width='{W}' height='{H}' fill='#2e2a44'/>"]
    for i in range(12):
        s.append(f"<rect x='{i * 165}' y='0' width='160' height='760' fill='{'#332e4c' if i % 2 else '#2b2742'}'/>")
    # estantería con frascos
    s.append(f"<rect x='1560' y='250' width='330' height='22' fill='#6a4a32' stroke='{INK}' stroke-width='6'/>")
    for i, c in enumerate(["#5ac8ff", "#ffd23f", "#ff6a5a", "#4fd36b"]):
        s.append(f"<rect x='{1585 + i * 75}' y='{185 + (i % 2) * 15}' width='50' height='{65 - (i % 2) * 15}' rx='8' fill='{c}' opacity='0.7' stroke='{INK}' stroke-width='5'/>")
    # lámpara de gas apagada
    s.append(f"<path d='M300 0 L300 120' stroke='{INK}' stroke-width='8'/><path d='M250 160 L300 110 L350 160 Z' fill='#4a4560' stroke='{INK}' stroke-width='6'/>")
    s.append(mesa(780, "#7a4e30"))
    return "".join(s)


def esc_rayos(t, dur, m):
    s = [lab_oscuro(t)]
    tapa = seg(t, m[1] + 0.6, m[1] + 1.8)
    brilla = seg(t, m[2] + 0.6, m[2] + 1.4)
    rayos = seg(t, m[3] - 0.2, m[3] + 0.6)
    placa = seg(t, m[4] - 0.3, m[4] + 1.0)
    on = seg(t, 0.4, 1.0)
    # escena del laboratorio (se aleja cuando sale la radiografía)
    lab = []
    lab.append(tubo(560, 640, 1.1, t, on))
    # caja de cartón negro que tapa el tubo
    by = lerp(120, 548, tapa)
    lab.append(f"<rect x='405' y='{by:.0f}' width='310' height='{lerp(150, 232, tapa):.0f}' rx='8' fill='#15131c' stroke='{INK}' stroke-width='{LW}' opacity='{min(1, tapa * 3):.2f}'/>")
    # pantalla fluorescente
    lab.append(f"<rect x='1338' y='660' width='14' height='120' fill='#6a4a32' stroke='{INK}' stroke-width='5'/>")
    lab.append(f"<rect x='1280' y='760' width='130' height='20' rx='6' fill='#6a4a32' stroke='{INK}' stroke-width='5'/>")
    if brilla > 0:
        lab.append(f"<circle cx='1345' cy='560' r='{200 + 15 * math.sin(t * 6):.0f}' fill='#b6ff9a' opacity='{0.25 * brilla:.2f}'/>")
    lab.append(f"<rect x='1255' y='440' width='180' height='230' rx='10' fill='{mix('#2f4a3a', '#c8ffa8', brilla)}' stroke='{INK}' stroke-width='{LW}'/>")
    lab.append(destellos(1345, 555, seg(t, m[2] + 0.6, m[2] + 2.2), 12, 220, "#d8ffc0"))
    if rayos > 0:
        for i in range(5):
            yy = 600 + (i - 2) * 26
            off = -(t * 300) % 60
            lab.append(f"<path d='M720 {yy:.0f} L1250 {lerp(yy, 555 + (i - 2) * 40, 1):.0f}' stroke='#d8ffc0' stroke-width='7' stroke-dasharray='30 30' stroke-dashoffset='{off:.0f}' opacity='{0.9 * rayos:.2f}'/>")
    s.append(f"<g opacity='{1 - 0.75 * placa:.2f}'>{''.join(lab)}</g>")
    # Chispa observa
    chx = lerp(960, 300, placa); chy = 420 + 16 * math.sin(t * 2.2)
    s.append(chispa(chx, chy, 0.8, t, 0.7, ang=8 * math.sin(t * 1.5), sorpresa=1.0 if (m[2] + 0.8 < t < m[3] + 0.5) or (m[4] + 0.6 < t < m[5]) else 0.0))
    # radiografía de la mano
    if placa > 0:
        k = rebote(t, m[4] - 0.3, 0.9)
        s.append(f"<g transform='translate(1080,575) scale({k:.3f}) translate(-1080,-575)'>"
                 f"<rect x='800' y='250' width='560' height='650' rx='24' fill='#0e1a2a' stroke='{INK}' stroke-width='12'/>"
                 f"<rect x='826' y='276' width='508' height='598' rx='12' fill='#16283d'/>"
                 + mano_rx(1080, 590, 1.08, 1.0) + "</g>")
        s.append(destellos(1080, 575, seg(t, m[4] + 0.4, m[4] + 2.2), 14, 400, "#d8f0ff"))
    return "".join(s)


# ================= capítulo 2: el malva =================
def vestido(x, y, s, col, t):
    sw = 6 * math.sin(t * 1.5)
    oscuro = mix(col, "#000000", 0.25)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.3f})'>"
            f"<rect x='-8' y='240' width='16' height='60' fill='#6a4a32' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-70 300 L70 300' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
            f"<path d='M-44 -40 Q-60 -110 -26 -150 L26 -150 Q60 -110 44 -40 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='-176' rx='30' ry='26' fill='#e9d7c0' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-44 -46 Q{-170 + sw:.0f} 120 {-190 + sw:.0f} 240 Q0 270 {190 + sw:.0f} 240 Q{170 + sw:.0f} 120 44 -46 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            + "".join(f"<path d='M{-150 + i * 60 + sw:.0f} {150 + abs(i - 2.5) * 8:.0f} Q{-130 + i * 60 + sw:.0f} 190 {-150 + i * 60 + sw:.0f} 236' fill='none' stroke='{oscuro}' stroke-width='7' stroke-linecap='round'/>" for i in range(6))
            + f"<path d='M{-178 + sw:.0f} 205 Q0 236 {178 + sw:.0f} 205' fill='none' stroke='#f3e6ff' stroke-width='10' stroke-linecap='round'/>"
            f"<path d='M-40 -48 Q0 -30 40 -48' fill='none' stroke='#f3e6ff' stroke-width='9' stroke-linecap='round'/></g>")


def corona(x, y, s, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-60 30 L-70 -30 L-35 0 L0 -45 L35 0 L70 -30 L60 30 Z' fill='#ffd23f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='8' r='9' fill='#e8382f' stroke='{INK}' stroke-width='4'/><circle cx='-35' cy='12' r='7' fill='#5ac8ff' stroke='{INK}' stroke-width='4'/><circle cx='35' cy='12' r='7' fill='#4fd36b' stroke='{INK}' stroke-width='4'/></g>")


def esc_malva(t, dur, m):
    s = [f"<rect width='{W}' height='{H}' fill='#f0d6b0'/>"]
    # papel pintado
    for i in range(14):
        s.append(f"<path d='M{i * 145 + 40} 0 L{i * 145 + 40} 780' stroke='#e6c79c' stroke-width='18'/>")
    # ventana con tejados de Londres
    s.append(f"<rect x='150' y='170' width='420' height='380' fill='#9fd6f5' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(5):
        bx = 150 + i * 90
        s.append(f"<rect x='{bx}' y='{420 - (i % 3) * 30}' width='86' height='{130 + (i % 3) * 30}' fill='{['#b0573a', '#8a4a3a', '#a0603e'][i % 3]}'/>")
        s.append(f"<rect x='{bx + 30}' y='{380 - (i % 3) * 30}' width='22' height='44' fill='#6a3a2a'/>")
        for j in range(3):
            k = (t * 0.4 + j / 3 + i * 0.17) % 1
            s.append(f"<circle cx='{bx + 41 + k * 40 + 6 * math.sin(t + j):.0f}' cy='{370 - (i % 3) * 30 - k * 150:.0f}' r='{8 + k * 16:.0f}' fill='#c8ccd4' opacity='{0.7 * (1 - k):.2f}'/>")
    s.append(f"<path d='M360 170 L360 550 M150 360 L570 360' stroke='{INK}' stroke-width='12'/>")
    s.append(f"<rect x='150' y='170' width='420' height='380' fill='none' stroke='#7a4e30' stroke-width='18'/>")
    s.append(f"<rect x='130' y='550' width='460' height='26' fill='#7a4e30' stroke='{INK}' stroke-width='6'/>")
    s.append(mesa(790, "#9a5e36"))
    # frascos y mechero
    for i, (fx, c) in enumerate([(640, "#ffd23f"), (1180, "#4fd36b")]):
        s.append(f"<rect x='{fx}' y='690' width='60' height='100' rx='10' fill='{c}' fill-opacity='0.7' stroke='{INK}' stroke-width='6'/><rect x='{fx + 14}' y='668' width='32' height='24' fill='#a07040' stroke='{INK}' stroke-width='5'/>")
    morado = seg(t, m[3] + 0.4, m[3] + 1.4)
    liquido = mix("#4a3626", "#8e2bd1", morado)
    # soporte, llama y matraz grande
    s.append(f"<path d='M820 790 L840 690 M1020 790 L1000 690 M830 690 L1010 690' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    s.append(f"<path d='M920 {680 - 10 * abs(math.sin(t * 9)):.0f} Q900 660 912 640 Q920 620 920 {600 - 10 * math.sin(t * 7):.0f} Q940 640 930 660 Q936 672 920 680 Z' fill='#ffb13a' stroke='#e06a1a' stroke-width='4'/>")
    s.append(f"<rect x='896' y='700' width='48' height='90' rx='8' fill='#c3cad2' stroke='{INK}' stroke-width='6'/>")
    fl = f"<path d='M890 380 L890 470 Q800 500 800 570 Q800 660 920 660 Q1040 660 1040 570 Q1040 500 950 470 L950 380 Z' fill='#e8f7ff' fill-opacity='0.85' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
    s.append(fl)
    s.append(f"<path d='M808 545 Q920 {530 + 8 * math.sin(t * 4):.0f} 1032 545 Q1036 650 920 652 Q804 650 808 545 Z' fill='{liquido}'/>")
    for i in range(5):   # burbujas que suben en el matraz
        k = (t * 0.8 + i / 5) % 1
        s.append(f"<circle cx='{880 + i * 20:.0f}' cy='{640 - k * 110:.0f}' r='{6 + i % 3 * 2}' fill='#fff' opacity='{0.6 * (1 - k):.2f}'/>")
    s.append(f"<rect x='878' y='366' width='84' height='22' rx='8' fill='#c3cad2' stroke='{INK}' stroke-width='6'/>")
    # ¡explosión de color morado!
    if morado > 0:
        for i in range(4):
            k = ((t - m[3] - 0.4) * 0.5 + i / 4) % 1
            s.append(f"<circle cx='920' cy='560' r='{60 + k * 700:.0f}' fill='none' stroke='#b36be8' stroke-width='{24 * (1 - k):.0f}' opacity='{0.6 * (1 - k) * morado:.2f}'/>")
        for i in range(10):
            a = i / 10 * 2 * math.pi + 0.3
            k = seg(t, m[3] + 0.4, m[3] + 1.6)
            s.append(f"<circle cx='{920 + math.cos(a) * 260 * k:.0f}' cy='{450 + math.sin(a) * 200 * k - 120 * k:.0f}' r='{18 * (1 - 0.5 * k):.0f}' fill='#9a3ee0' stroke='{INK}' stroke-width='4' opacity='{1 - seg(t, m[3] + 1.4, m[3] + 2.2):.2f}'/>")
        s.append(destellos(920, 520, seg(t, m[3] + 0.4, m[3] + 2.0), 12, 300, "#e2b8ff"))
    # vestido malva (frase 4)
    vk = rebote(t, m[4] - 0.2, 0.8)
    if vk > 0:
        s.append(f"<circle cx='1530' cy='520' r='{260 * vk:.0f}' fill='#e2b8ff' opacity='0.35'/>")
        s.append(vestido(1530, 500, 0.95 * vk, "#a14fd9", t))
        s.append(corona(1530, lerp(250, 285, 0.5 + 0.5 * math.sin(t * 2)), 0.9 * vk, seg(t, m[4] + 2.0, m[4] + 2.8)))
    cx = lerp(1450, 1250, seg(t, m[4] - 0.6, m[4] + 0.4)) if vk > 0 else 1450
    cy = lerp(430, 260, seg(t, m[4] - 0.6, m[4] + 0.4)) + 14 * math.sin(t * 2)
    s.append(chispa(cx, cy, 0.75 if vk > 0 else 0.85, t, 1.0, ang=6 * math.sin(t * 1.7), sorpresa=1.0 if m[3] + 0.4 < t < m[4] - 0.2 else 0.0))
    return "".join(s)


# ================= capítulo 3: el teflón =================
def bombona(x, y, s, t, valvula=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<rect x='-75' y='-300' width='150' height='330' rx='60' fill='#4f86d6' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-75' y='-130' width='150' height='34' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>"
            "<path d='M-48 -250 L-48 0' stroke='#9cc2f2' stroke-width='14' stroke-linecap='round'/>"
            f"<rect x='-22' y='-344' width='44' height='48' fill='#c9a04a' stroke='{INK}' stroke-width='6'/>"
            f"<g transform='translate(0,-356) rotate({valvula * 270:.0f})'><rect x='-46' y='-10' width='92' height='20' rx='8' fill='#e8382f' stroke='{INK}' stroke-width='6'/><circle r='10' fill='#c9a04a' stroke='{INK}' stroke-width='5'/></g></g>")


def mitad_bombona(x, y, s, lado, ang):
    """Media bombona cortada a lo largo (lado -1 izquierda, 1 derecha), con el polvo blanco dentro."""
    clip = f"M0 -300 L{lado * 80} -300 L{lado * 80} 40 L0 40 Z"
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"
            f"<path d='M0 -300 L{lado * 15} -300 Q{lado * 75} -300 {lado * 75} -240 L{lado * 75} -30 Q{lado * 75} 30 {lado * 15} 30 L0 30 Z' fill='#4f86d6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M0 -290 L{lado * 12} -290 Q{lado * 62} -290 {lado * 62} -240 L{lado * 62} -30 Q{lado * 62} 18 {lado * 12} 18 L0 18 Z' fill='#2c4f86'/>"
            f"<path d='M0 18 L0 -120 Q{lado * 30} -150 {lado * 62} -120 L{lado * 62} -30 Q{lado * 62} 18 {lado * 12} 18 Z' fill='#ffffff' stroke='{INK}' stroke-width='5'/></g>")


def sarten(x, y, s, t, huevo_dx):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<rect x='200' y='-22' width='260' height='44' rx='20' fill='#6a3a1e' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='0' cy='10' rx='230' ry='80' fill='#2a2e36' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='0' cy='0' rx='200' ry='62' fill='#454b57' stroke='{INK}' stroke-width='6'/>"
            "<path d='M-150 -20 Q-60 -48 40 -44' fill='none' stroke='#6c7482' stroke-width='10' stroke-linecap='round'/>"
            f"<g transform='translate({huevo_dx:.0f},2)'><path d='M-80 0 Q-90 -36 -30 -38 Q20 -54 60 -28 Q96 -10 70 18 Q30 40 -30 32 Q-84 30 -80 0 Z' fill='#fff' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='0' cy='-6' rx='30' ry='22' fill='#ffc21a' stroke='{INK}' stroke-width='5'/><ellipse cx='-8' cy='-12' rx='9' ry='6' fill='#fff3b0'/></g></g>")


def esc_teflon(t, dur, m):
    s = [f"<rect width='{W}' height='{H}' fill='#cfe6d8'/>"]
    for i in range(0, W, 80):
        s.append(f"<path d='M{i} 0 L{i} 780' stroke='#b8d6c4' stroke-width='4'/>")
    for j in range(0, 780, 80):
        s.append(f"<path d='M0 {j} L1920 {j}' stroke='#b8d6c4' stroke-width='4'/>")
    # reloj de pared y tuberías
    s.append(f"<path d='M0 140 L1920 140' stroke='#9aa3ad' stroke-width='22'/><path d='M0 140 L1920 140' stroke='{INK}' stroke-width='3' opacity='0.4'/>")
    s.append(mesa(800, "#5f6b78"))
    corta = seg(t, m[3] - 0.2, m[3] + 1.2)
    pan = seg(t, m[4] - 0.4, m[4] + 0.6)
    # báscula con esfera
    sc = [f"<rect x='1020' y='730' width='420' height='70' rx='12' fill='#d24a3a' stroke='{INK}' stroke-width='{LW}'/>",
          f"<rect x='1040' y='710' width='380' height='24' rx='8' fill='#c3cad2' stroke='{INK}' stroke-width='6'/>",
          f"<circle cx='1560' cy='600' r='110' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>",
          f"<path d='M1460 600 A100 100 0 0 1 1660 600' fill='none' stroke='#4fd36b' stroke-width='14' opacity='0.6'/>",
          f"<rect x='1545' y='705' width='30' height='95' fill='#c3cad2' stroke='{INK}' stroke-width='6'/>"]
    sc += [f"<line x1='1560' y1='520' x2='1560' y2='536' stroke='{INK}' stroke-width='6' transform='rotate({a} 1560 600)'/>" for a in range(-80, 81, 20)]
    peso = 62 if t > 1.2 else lerp(-80, 62, seg(t, 0.4, 1.2))
    sc.append(f"<line x1='1560' y1='600' x2='1560' y2='515' stroke='#e8382f' stroke-width='10' stroke-linecap='round' transform='rotate({peso + 3 * math.sin(t * 8) * (1 - seg(t, 1.2, 2.5)):.1f} 1560 600)'/><circle cx='1560' cy='600' r='14' fill='{INK}'/>")
    if t > m[2] + 0.8 and t < m[3]:
        sc.append(f"<circle cx='1560' cy='600' r='{120 + 10 * math.sin(t * 10):.0f}' fill='none' stroke='#ffd23f' stroke-width='10'/>")
    s.append(f"<g opacity='{1 - pan:.2f}'>" + "".join(sc))
    # bombona: entera hasta que la cortan
    val = seg(t, m[2] - 0.1, m[2] + 0.8)
    if corta < 0.05:
        s.append(bombona(1230, 712, 1.0, t, val))
        if m[2] + 0.8 < t < m[3]:   # no sale nada: un hilillo que se desvanece
            for i in range(3):
                k = ((t - m[2]) * 1.2 + i / 3) % 1
                s.append(f"<circle cx='{1230 + 30 * math.sin(k * 6):.0f}' cy='{330 - k * 120:.0f}' r='{6 + 8 * k:.0f}' fill='none' stroke='#9aa3ad' stroke-width='4' stroke-dasharray='6 8' opacity='{0.6 * (1 - k):.2f}'/>")
    else:
        sep = 110 * corta
        s.append(mitad_bombona(1230 - sep, 712, 1.0, -1, -12 * corta))
        s.append(mitad_bombona(1230 + sep, 712, 1.0, 1, 12 * corta))
        # montón de polvo blanco
        mk = seg(t, m[3] + 0.4, m[3] + 1.6)
        s.append(f"<path d='M{1230 - 120 * mk:.0f} 712 Q1230 {712 - 110 * mk:.0f} {1230 + 120 * mk:.0f} 712 Z' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
        s.append(destellos(1230, 640, seg(t, m[3] + 0.6, m[3] + 2.2), 12, 230))
        if corta < 1:   # sierra
            s.append(f"<g transform='translate(1230,{lerp(260, 740, corta):.0f}) rotate({8 * math.sin(t * 30):.0f})'><rect x='-160' y='-20' width='320' height='40' fill='#c3cad2' stroke='{INK}' stroke-width='6'/>"
                     f"<rect x='160' y='-28' width='80' height='56' rx='12' fill='#6a3a1e' stroke='{INK}' stroke-width='6'/></g>")
    s.append("</g>")
    # sartén antiadherente (frase 4)
    if pan > 0:
        k = rebote(t, m[4] - 0.4, 0.8)
        dx = 110 * math.sin((t - m[4]) * 2.6)
        s.append(f"<g transform='translate(1050,600) rotate({-6 * math.sin((t - m[4]) * 2.6):.1f})'>" + sarten(0, 0, 1.25 * k, t, dx) + "</g>")
        s.append(destellos(1050 + dx * 1.25, 590, seg(t, m[4] + 0.2, m[4] + 1.8), 10, 200))
    cx = 470 + 30 * math.sin(t * 0.8); cy = 470 + 14 * math.sin(t * 2)
    s.append(chispa(cx, cy, 0.85, t, 1.0, ang=(-14 if m[2] + 0.8 < t < m[3] else 0) + 5 * math.sin(t * 1.5),
                    sorpresa=1.0 if (m[3] + 0.6 < t < m[4] - 0.5) else 0.0))
    return "".join(s)


# ================= capítulo 4: notas adhesivas =================
def libro(x, y, s, t, ang=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"
            f"<path d='M-330 -150 L0 -120 L330 -150 L330 150 L0 180 L-330 150 Z' fill='#7a2a20' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-310 -160 Q-150 -190 0 -130 L0 160 Q-150 110 -310 140 Z' fill='#fffaf0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M310 -160 Q150 -190 0 -130 L0 160 Q150 110 310 140 Z' fill='#fffaf0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            + "".join(f"<path d='M{-280 + j * 0} {-110 + i * 34} Q-150 {-130 + i * 34} -30 {-90 + i * 34}' fill='none' stroke='#c9bfae' stroke-width='6'/>"
                      f"<path d='M30 {-90 + i * 34} Q150 {-130 + i * 34} 280 {-110 + i * 34}' fill='none' stroke='#c9bfae' stroke-width='6'/>" for i in range(7) for j in (0,))
            + "".join(f"<circle cx='{-240 + i * 46}' cy='{-60 + (i % 3) * 34}' r='9' fill='{INK}'/>" for i in range(5))
            + "</g>")


def nota(x, y, s, ang, col="#ffe14d", op=1.0, despega=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-60 -60 L60 -60 L60 {60 - 50 * despega:.0f} Q{20 + 20 * despega:.0f} {60 + 10 * despega:.0f} {-60 + 10 * despega:.0f} {60 - 10 * despega:.0f} Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-60 -60 L60 -60 L60 -36 L-60 -36 Z' fill='{mix(col, '#e0a000', 0.35)}'/></g>")


def vidriera(x, y, w, h, t):
    cols = ["#e8382f", "#ffd23f", "#5ac8ff", "#4fd36b", "#a14fd9", "#ff8a3d"]
    s = [f"<path d='M{x} {y + h} L{x} {y + w / 2} A{w / 2} {w / 2} 0 0 1 {x + w} {y + w / 2} L{x + w} {y + h} Z' fill='#33284a' stroke='{INK}' stroke-width='{LW}'/>"]
    n = 0
    for j in range(int(w / 2), h, 70):
        for i in range(0, w, 60):
            c = cols[(n + int(t * 0.5)) % 6]; n += 1
            s.append(f"<rect x='{x + i + 6}' y='{y + j + 6}' width='48' height='58' fill='{c}' opacity='{0.75 + 0.2 * math.sin(t * 2 + n):.2f}'/>")
    s.append(f"<circle cx='{x + w / 2}' cy='{y + w / 2}' r='{w / 2 - 14}' fill='#ffd23f' opacity='0.8' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def esc_notas(t, dur, m):
    iglesia = seg(t, m[3] - 0.5, m[3] + 0.3)
    s = []
    if iglesia < 1:   # laboratorio de los años 60
        a = [f"<rect width='{W}' height='{H}' fill='#bfe0f2'/>"]
        for i in range(0, W, 120):
            a.append(f"<rect x='{i}' y='0' width='60' height='780' fill='#b2d6ea'/>")
        a.append(mesa(780, "#d9d2c4"))
        # tarro de pegamento con pincel
        a.append(f"<rect x='1080' y='640' width='150' height='140' rx='18' fill='#f2efe8' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<rect x='1070' y='620' width='170' height='34' rx='10' fill='#5ac8ff' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M1080 690 Q1155 676 1230 690' stroke='#ffe8a0' stroke-width='18'/>"
                 f"<g transform='rotate({-20 + 6 * math.sin(t * 3):.0f} 1180 640)'><rect x='1170' y='480' width='20' height='150' fill='#b07a3a' stroke='{INK}' stroke-width='6'/><path d='M1166 620 L1194 620 L1188 660 L1172 660 Z' fill='#ffe8a0' stroke='{INK}' stroke-width='5'/></g>")
        # tablón de corcho donde la nota se pega y se despega
        a.append(f"<rect x='1380' y='230' width='420' height='320' rx='10' fill='#d9a066' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(18):
            a.append(f"<circle cx='{1400 + (i * 97) % 380}' cy='{250 + (i * 61) % 280}' r='4' fill='#b07a3a'/>")
        if t > m[1] - 0.4:
            ciclo = ((t - m[1] + 0.4) % 2.2) / 2.2
            desp = clamp(math.sin(ciclo * math.pi) * 1.6) if ciclo < 0.6 else 0
            a.append(nota(1590, 390 - 60 * desp, 1.5, -4 + 18 * desp, despega=desp))
        # calendario que pasa hojas (frase 2)
        a.append(f"<rect x='300' y='220' width='260' height='300' rx='10' fill='#fff' stroke='{INK}' stroke-width='{LW}'/><rect x='300' y='220' width='260' height='70' rx='10' fill='#e8382f' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(4):
            for j in range(5):
                a.append(f"<rect x='{326 + j * 44}' y='{316 + i * 46}' width='30' height='30' rx='4' fill='#e8eef4'/>")
        if m[2] - 0.2 < t < m[3]:
            for i in range(4):
                k = ((t - m[2]) * 1.4 + i / 4) % 1
                a.append(f"<g transform='translate({430 + k * 260:.0f},{300 - k * 200 + 140 * k * k:.0f}) rotate({k * 160:.0f})' opacity='{1 - k:.2f}'><rect x='-90' y='-80' width='180' height='160' fill='#fff' stroke='{INK}' stroke-width='5'/><rect x='-90' y='-80' width='180' height='40' fill='#e8382f'/></g>")
        cx = 820 + 40 * math.sin(t * 0.9); cy = 430 + 14 * math.sin(t * 2)
        a.append(chispa(cx, cy, 0.85, t, 1.0, ang=(-12 if m[2] < t < m[3] else 0) + 5 * math.sin(t * 1.6)))
        s.append(f"<g opacity='{1 - iglesia:.2f}'>{''.join(a)}</g>")
    if iglesia > 0:   # coro de la iglesia
        b = [f"<rect width='{W}' height='{H}' fill='#e9cf9e'/>"]
        for i in range(0, W, 220):
            b.append(f"<rect x='{i + 180}' y='0' width='40' height='800' fill='#d8b984'/>")
        b.append(vidriera(130, 120, 240, 560, t))
        b.append(vidriera(1550, 120, 240, 560, t + 3))
        b.append(f"<rect x='0' y='800' width='{W}' height='280' fill='#7a4e30'/><path d='M0 800 L1920 800' stroke='{INK}' stroke-width='{LW}'/>")
        cae = seg(t, m[3] + 0.6, m[3] + 2.4)
        arregla = seg(t, m[4] - 0.2, m[4] + 0.8)
        temb = 4 * math.sin(t * 7)
        bx, by = 960, 600
        b.append(libro(bx, by, 1.0, t, temb))
        # marcapáginas de papel que se caen
        if arregla < 1:
            for i, (dx, ang) in enumerate([(-200, -8), (-60, 4), (120, -3), (240, 9)]):
                k = clamp(cae * 1.3 - i * 0.1)
                fy = by - 190 + k * 460 + 20 * math.sin(t * 3 + i) * k
                fx = bx + dx + 60 * math.sin(k * 6 + i) * k
                b.append(f"<g opacity='{1 - arregla:.2f}' transform='translate({fx:.0f},{fy:.0f}) rotate({ang + k * 140 * (1 if i % 2 else -1):.0f})'><rect x='-16' y='-60' width='32' height='120' fill='#fff' stroke='{INK}' stroke-width='5'/></g>")
        # notas amarillas que ya no se caen
        if arregla > 0:
            for i, (dx, ang) in enumerate([(-200, -8), (-60, 4), (120, -3), (240, 9)]):
                k = rebote(t, m[4] - 0.2 + i * 0.25, 0.5)
                if k > 0:
                    b.append(nota(bx + dx, by - 175 + temb, 0.62 * k, ang + temb, ["#ffe14d", "#ff9ac1", "#9be86a", "#7fd3ff"][i]))
            # lluvia de notas por la pared
            for i in range(12):
                k = rebote(t, m[4] + 1.6 + i * 0.25, 0.45)
                if k > 0:
                    nx = [180, 560, 1360, 1760, 120, 640, 1300, 1800, 380, 1560, 700, 1220][i]
                    ny = [260, 160, 170, 300, 520, 330, 380, 560, 700, 720, 260, 260][i]
                    b.append(nota(nx, ny, 0.6 * k, (i * 23) % 30 - 15, ["#ffe14d", "#ff9ac1", "#9be86a", "#7fd3ff"][i % 4]))
            b.append(destellos(bx, by - 170, seg(t, m[4] + 0.2, m[4] + 1.8), 12, 330))
        cx = 1500 + 20 * math.sin(t); cy = 780 + 12 * math.sin(t * 2)
        b.append(chispa(lerp(1700, 1420, iglesia), lerp(720, 380, iglesia) + 12 * math.sin(t * 2), 0.68, t, 1.0, ang=5 * math.sin(t * 1.6),
                        sorpresa=1.0 if m[3] + 0.8 < t < m[4] else 0.0))
        s.append(f"<g opacity='{iglesia:.2f}'>{''.join(b)}</g>")
    return "".join(s)


# ================= capítulo 5: el eco del Big Bang =================
def antena(t):
    """Gran antena de bocina (horn) sobre su montura, con la boca mirando al cielo."""
    s = [f"<path d='M520 860 L1320 860' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>",
         f"<path d='M560 860 L700 690 L860 860 M860 860 L1000 640 L1160 860 M1000 640 L1280 860' fill='none' stroke='#9aa3ad' stroke-width='16' stroke-linejoin='round'/>",
         f"<path d='M560 860 L700 690 L860 860 M860 860 L1000 640 L1160 860 M1000 640 L1280 860' fill='none' stroke='{INK}' stroke-width='4' stroke-linejoin='round' opacity='0.5'/>",
         f"<rect x='520' y='620' width='150' height='120' rx='8' fill='#c94a3a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='548' y='648' width='40' height='36' fill='#ffe58a' stroke='{INK}' stroke-width='5'/>",
         # bocina: estrecha junto a la caseta y abierta hacia arriba a la derecha
         f"<path d='M660 640 L670 690 L1300 560 L1240 250 Z' fill='#e6e9ee' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M1240 250 L1300 560 L1390 520 L1330 230 Z' fill='#b9c0c8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M1250 262 L1302 540 L1372 510 L1322 246 Z' fill='#3a3f4a'/>"]
    for k in (0.25, 0.5, 0.75):
        x1, y1 = lerp(660, 1240, k), lerp(640, 250, k)
        x2, y2 = lerp(670, 1300, k), lerp(690, 560, k)
        s.append(f"<path d='M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}' stroke='#aeb5bf' stroke-width='8'/>")
    return "".join(s)


def tele(x, y, s, t, nieve):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>",
         f"<path d='M-30 -150 L-90 -240 M30 -150 L90 -240' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>",
         f"<rect x='-180' y='-150' width='360' height='280' rx='30' fill='#b0703a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='-150' y='-122' width='240' height='200' rx='26' fill='#3a3f4a' stroke='{INK}' stroke-width='7'/>"]
    r = np.random.default_rng(int(t * 20))
    for _ in range(int(140 * nieve)):
        px, py = r.uniform(-140, 80), r.uniform(-112, 66)
        c = int(r.uniform(120, 255))
        g.append(f"<rect x='{px:.0f}' y='{py:.0f}' width='9' height='5' fill='rgb({c},{c},{c})'/>")
    g.append(f"<circle cx='130' cy='-60' r='18' fill='#e6e9ee' stroke='{INK}' stroke-width='6'/><circle cx='130' cy='0' r='18' fill='#e6e9ee' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='-140' y='130' width='30' height='40' fill='#6a3a1e' stroke='{INK}' stroke-width='6'/><rect x='110' y='130' width='30' height='40' fill='#6a3a1e' stroke='{INK}' stroke-width='6'/></g>")
    return "".join(g)


def esc_eco(t, dur, m):
    cosmos = seg(t, m[4] - 0.2, m[4] + 1.4)
    s = [cielo_noche(t, mix("#0b1033", "#1a0c3a", cosmos), mix("#283a7a", "#5a2a6a", cosmos))]
    # el fondo cósmico: manchitas de colores que llenan el cielo
    if cosmos > 0:
        g = [f"<g opacity='{0.75 * cosmos:.2f}'><ellipse cx='960' cy='360' rx='{900 * cosmos:.0f}' ry='{330 * cosmos:.0f}' fill='#2f6fd6' stroke='{INK}' stroke-width='8'/>"]
        for (ux, uy, r, c) in MANCHAS:
            g.append(f"<circle cx='{960 + ux * 820 * cosmos:.0f}' cy='{360 + uy * 290 * cosmos:.0f}' r='{r * cosmos * (0.9 + 0.1 * math.sin(t * 2 + r)):.0f}' fill='{c}' opacity='0.75'/>")
        g.append("</g>")
        s.append("".join(g))
        s.append(destellos(960, 360, seg(t, m[4] + 0.2, m[4] + 2.4), 16, 560, "#fff1c0"))
    # colinas
    s.append(f"<path d='M0 820 Q480 760 960 800 T1920 790 L1920 1080 L0 1080 Z' fill='#2f5a3a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(antena(t))
    # ondas de ruido que llegan de todas partes
    ruido = seg(t, m[1] - 0.2, m[1] + 1.0) * (1 - 0.6 * cosmos)
    if ruido > 0:
        for i, (ox, oy) in enumerate([(200, 200), (1750, 180), (960, 60), (100, 600), (1820, 640)]):
            for j in range(3):
                k = ((t * 0.6 + j / 3 + i * 0.13) % 1)
                px, py = lerp(ox, 1310, k), lerp(oy, 390, k)
                ang = math.degrees(math.atan2(390 - oy, 1310 - ox))
                s.append(f"<path transform='translate({px:.0f},{py:.0f}) rotate({ang:.0f})' d='M-10 -40 Q20 0 -10 40' fill='none' stroke='#9be3ff' stroke-width='9' stroke-linecap='round' opacity='{ruido * (1 - k) * 0.9:.2f}'/>")
    # palomas y su caca (frase 2) y limpieza
    pal = seg(t, m[2] - 0.3, m[2] + 1.2)
    limpia = seg(t, m[2] + 2.0, m[3] + 0.6)
    vuelan = seg(t, m[3] - 0.2, m[3] + 1.6)
    if pal > 0 and vuelan < 1:
        for i, (px, py) in enumerate([(1080, 300), (1180, 278), (1290, 238)]):
            x = lerp(px + 700, px, pal) + vuelan * 900; y = py - 36 - vuelan * 400 + 6 * math.sin(t * 3 + i)
            s.append(paloma(x, y, 0.8, t + i, 1.0 if (pal < 1 or vuelan > 0) else 0.0, dirx=-1 if pal < 1 else 1))
    if pal > 0.5:
        for i, (px, py) in enumerate([(1290, 330), (1330, 420), (1310, 480), (1350, 300), (1280, 400)]):
            vis = clamp((pal - 0.5) * 2 - i * 0.1) * (1 - clamp(limpia * 1.4 - i * 0.08))
            if vis > 0:
                s.append(f"<path transform='translate({px},{py}) scale({vis:.2f})' d='M-16 0 Q-14 -14 0 -12 Q14 -16 16 0 Q12 12 0 10 Q-14 12 -16 0 Z' fill='#f4f4ee' stroke='{INK}' stroke-width='3'/>")
        if 0 < limpia < 1:   # cepillo que frota
            bx = 1320 + 40 * math.sin(t * 14); by = lerp(300, 500, limpia)
            s.append(f"<g transform='translate({bx:.0f},{by:.0f}) rotate(-20)'><rect x='-8' y='-120' width='16' height='110' fill='#b07a3a' stroke='{INK}' stroke-width='5'/><rect x='-40' y='-14' width='80' height='28' rx='6' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
                     + "".join(f"<path d='M{-34 + i * 10} 14 L{-34 + i * 10} 32' stroke='{INK}' stroke-width='4'/>" for i in range(8)) + "</g>")
    # tele antigua con nieve (frase 5)
    tk = rebote(t, m[5] - 0.1, 0.7)
    if tk > 0:
        s.append(tele(330, 560, 0.95 * tk, t, 1.0))
        # chispitas de colores que saltan del fondo cósmico a la tele
        for i in range(6):
            k = ((t - m[5]) * 0.8 + i / 6) % 1
            s.append(f"<circle cx='{lerp(760, 320, k):.0f}' cy='{lerp(330, 530, k) - 80 * math.sin(k * math.pi):.0f}' r='8' fill='{MANCHAS[i][3]}' stroke='{INK}' stroke-width='2' opacity='{1 - k:.2f}'/>")
    cx = lerp(300, 1560, seg(t, 0, 2.0)) if tk <= 0 else lerp(1560, 1680, seg(t, m[5] - 0.4, m[5] + 0.6))
    cy = lerp(300, 650, seg(t, 0, 2.0)) + 14 * math.sin(t * 2)
    s.append(chispa(cx, cy, 0.75, t, 1.0, ang=6 * math.sin(t * 1.4), sorpresa=1.0 if (m[2] + 0.4 < t < m[2] + 2.0) or (m[4] < t < m[5] - 0.3) else 0.0))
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
    amanece = seg(t, 0, 4)
    s = ["<defs><linearGradient id='atar' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{mix('#1a1048', '#ff8a6b', amanece)}'/><stop offset='1' stop-color='{mix('#4a2a7a', '#ffe0a8', amanece)}'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#atar)'/>"]
    for x, y, r, f in ESTRELLAS[:40]:
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff8d8' opacity='{(1 - amanece) * 0.8:.2f}'/>")
    s.append(f"<circle cx='960' cy='{lerp(1000, 700, amanece):.0f}' r='150' fill='#ffd166' stroke='{INK}' stroke-width='{LW}' opacity='{amanece:.2f}'/>")
    # tejados de la ciudad
    tej = []
    for i in range(14):
        x = i * 140; h = 160 + (i * 53) % 140
        tej.append(f"<rect x='{x}' y='{820 - h}' width='130' height='{h + 300}' fill='{['#5a3a6a', '#4a2f5c', '#6a4278'][i % 3]}' stroke='{INK}' stroke-width='6'/>")
        for j in range(2):
            tej.append(f"<rect x='{x + 24 + j * 52}' y='{860 - h}' width='30' height='40' fill='#ffe58a' opacity='{0.4 + 0.6 * (1 - amanece):.2f}'/>")
    s.append("".join(tej))
    s.append(f"<rect x='0' y='900' width='{W}' height='180' fill='#3a2448'/>")
    # notas y matraces flotando
    for i in range(6):
        k = (t * 0.12 + i / 6) % 1
        x = 120 + i * 300; y = 900 - k * 760
        if i % 2:
            s.append(nota(x, y, 0.5, 20 * math.sin(t + i), ["#ffe14d", "#ff9ac1", "#9be86a"][i % 3], op=0.8 * (1 - k)))
        else:
            s.append(f"<g opacity='{0.8 * (1 - k):.2f}'>{matraz(x, y, 0.6, ['#8e2bd1', '#4fd36b', '#5ac8ff'][i % 3], 15 * math.sin(t + i))}</g>")
    sx = lerp(560, 430, seg(t, m[1] - 0.5, m[1] + 1.0)); sy = lerp(1000, 560, seg(t, 0, 2.5)) + 14 * math.sin(t * 2)
    s.append(chispa(sx, sy, 1.05, t, 1.0, ang=6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8)))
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
    {"titulo": "Errores que cambiaron el mundo", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que algunos de los mayores inventos nacieron… de un error?",
                "Hoy volamos con Chispa a cinco laboratorios donde algo salió mal.",
                "Y la última parada es un ruido que culparon a unas palomas… ¡y era el eco del nacimiento del universo!",
                "¡Suscríbete y despegamos!"]},
    {"titulo": "1. La mano fantasma: los rayos X", "escena": esc_rayos, "tarjeta": "CAPÍTULO 1 · LA MANO FANTASMA",
     "frases": ["Primera parada: Alemania, mil ochocientos noventa y cinco. Un laboratorio a oscuras.",
                "El físico Wilhelm Röntgen experimenta con un tubo de cristal, y lo tapa con cartón negro.",
                "Pero, de repente, una pantalla cercana empieza a brillar… ¡sola!",
                "Unos rayos invisibles atravesaban el cartón. Como no sabía qué eran, los llamó rayos equis.",
                "Poco después fotografió la mano de su mujer, Anna Bertha… ¡y se veían sus huesos y su anillo!",
                "Ella exclamó: «¡He visto mi muerte!». En pocas semanas, los médicos ya los usaban para ver huesos rotos."],
     "grandes": {3: "RAYOS X"}},
    {"titulo": "2. Una medicina que salió morada", "escena": esc_malva, "tarjeta": "CAPÍTULO 2 · UN ERROR DE COLOR",
     "frases": ["Ahora volamos a Londres, en mil ochocientos cincuenta y seis.",
                "William Perkin, un chico de dieciocho años, aprovecha las vacaciones de Semana Santa para experimentar en su casa.",
                "Quiere fabricar quinina, la medicina contra la malaria, con sustancias sacadas del carbón.",
                "Pero la medicina no sale. En su lugar aparece… ¡un morado intensísimo!",
                "Era el malva, el primer tinte artificial que se vendió. Hasta la reina Victoria se apuntó a ese color, y se puso de moda."],
     "grandes": {1: "18 AÑOS", 4: "MALVA"}},
    {"titulo": "3. La bombona misteriosa: el teflón", "escena": esc_teflon, "tarjeta": "CAPÍTULO 3 · LA BOMBONA MISTERIOSA",
     "frases": ["Seguimos hasta Estados Unidos, en mil novecientos treinta y ocho.",
                "El químico Roy Plunkett busca un gas nuevo para que las neveras enfríen sin peligro.",
                "Abre una bombona llena de su gas… y no sale nada. Pero la bombona pesa lo mismo que antes.",
                "Así que la cortan por la mitad… ¡y dentro hay un polvo blanco, ceroso y resbaladizo!",
                "Era el teflón. Años después cubriría las sartenes antiadherentes, donde los huevos se deslizan solos.",
                "Pero en la siguiente parada, el error fue… un pegamento que casi no pegaba."],
     "grandes": {3: "TEFLÓN"}},
    {"titulo": "4. El pegamento que no pegaba", "escena": esc_notas, "tarjeta": "CAPÍTULO 4 · EL PEGAMENTO QUE NO PEGABA",
     "frases": ["Mil novecientos sesenta y ocho. El químico Spencer Silver prepara un pegamento nuevo…",
                "…y le sale uno que pega poquito: se engancha, se despega, y se puede volver a pegar.",
                "Durante años, nadie sabe para qué sirve.",
                "Hasta que su compañero Art Fry, que canta en el coro de su iglesia, se harta de que los marcapáginas se le caigan del libro de canciones.",
                "¡Les pone ese pegamento… y ya no se caen! Así nacieron las notas adhesivas, que llegaron a las tiendas en mil novecientos ochenta."],
     "grandes": {1: "PEGA POQUITO"}},
    {"titulo": "5. El ruido que venía del Big Bang", "escena": esc_eco, "tarjeta": "CAPÍTULO 5 · EL ECO DEL BIG BANG",
     "frases": ["Última parada: Nueva Jersey, en los años sesenta. Una antena gigante con forma de cuerno.",
                "Arno Penzias y Robert Wilson oyen un siseo que no se va: llega de todas direcciones, de día y de noche.",
                "¿El culpable? Sospechan de unas palomas que anidan dentro. ¡Y limpian toda su caca!",
                "Pero el ruido sigue ahí.",
                "Porque no venía de las palomas… venía del universo: era el resplandor que quedó del Big Bang. ¡El eco del nacimiento del universo!",
                "Por ese ruido ganaron el premio Nobel. Y un poquito de la nieve de las teles antiguas… venía de ese mismo eco."],
     "grandes": {4: "¡EL BIG BANG!"}, "extra": 1.0},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por los errores más geniales de la historia.",
                "Si has aprendido algo nuevo, haz como Chispa: suscríbete al canal y activa la campanita.",
                "Cada día, una historia nueva llena de curiosidades… y no queremos que te pierdas ninguna.",
                "Recuerda: equivocarse también puede cambiar el mundo. ¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
