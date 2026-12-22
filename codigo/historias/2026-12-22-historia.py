"""Episodio "Viaje por una noche de sueño" con Lanita, una ovejita voladora (de las que se cuentan para dormir).

Datos (verificados el 22-12-2026):
- Randy Gardner, de 17 años, estuvo despierto 264 horas (11 días) entre diciembre de 1963 y enero de 1964
  en San Diego (EE. UU.) para la feria de ciencias; a los tres días le costaba recordar cosas, estaba cada vez
  más irritable y al terminar durmió 14 horas. Guinness dejó de vigilar este récord en 1997 por lo peligroso
  que es no dormir (NPR 28-01-2024 «Lessons from sleeplessness»; Guinness World Records 17-01-2023
  «What's the limit to how long a human can stay awake?»).
- La sacudida hípnica: un tirón involuntario de los músculos justo al dormirse, a menudo con sensación de
  caída; hasta un 70 % de las personas la sienten alguna vez y es inofensiva (Sleep Foundation «Hypnic jerks»;
  Cleveland Clinic «Why do I feel like I'm falling when I'm falling asleep?»).
- Durmiendo casi no olemos: en un estudio de la Universidad Brown (Carskadon y Herz, revista Sleep, 2004)
  nadie se despertó con olor a menta y un olor muy desagradable (piridina) no despertó a nadie en el sueño más
  profundo, mientras que un pitido los despertaba casi siempre; no podemos fiarnos del olfato para notar un
  fuego (ScienceDaily 18-05-2004).
- En la fase REM los ojos se mueven rápido bajo los párpados, la actividad del cerebro se parece a la de
  estar despierto y los músculos de brazos y piernas quedan paralizados temporalmente, lo que impide
  representar los sueños (NINDS/NIH «Brain Basics: Understanding Sleep»).
- El cerebro se lava al dormir: en ratones, el espacio entre las células del cerebro aumenta al menos un 60 %
  durante el sueño y el sistema glinfático, casi 10 veces más activo, arrastra los desechos (Xie, Nedergaard
  et al., Science 2013; University of Rochester Medical Center; Science News). En 2019 se obtuvieron en
  personas dormidas las primeras imágenes de olas de líquido cefalorraquídeo entrando y saliendo del cerebro
  (Fultz, Lewis et al., Science 2019; Boston University).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-22-historia"
TITULO = "Viaje por una noche de sueño"
VOZ = "ef_dora"
VELOCIDAD = 0.95
MUSICA = 81

W, H = 1920, 1080
FUENTE = "Noto Sans CJK SC Black"
rng = np.random.default_rng(22)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 620), rng.uniform(2, 5), rng.uniform(0, 6)) for _ in range(70)]
EST_VENT = [(rng.uniform(262, 538), rng.uniform(262, 560), rng.uniform(2, 4), rng.uniform(0, 6)) for _ in range(14)]
BASURA = [(rng.uniform(300, 1750), rng.uniform(330, 840), rng.uniform(7, 15), rng.uniform(0, 1)) for _ in range(60)]

SKIN = "#f6c9a1"
PELO = "#7a4321"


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
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def estrella4(x, y, r, col, op):
    return (f"<path d='M{x:.0f} {y - r:.0f} Q{x:.0f} {y:.0f} {x + r:.0f} {y:.0f} Q{x:.0f} {y:.0f} {x:.0f} {y + r:.0f} "
            f"Q{x:.0f} {y:.0f} {x - r:.0f} {y:.0f} Q{x:.0f} {y:.0f} {x:.0f} {y - r:.0f} Z' fill='{col}' opacity='{op:.2f}'/>")


def lanita(x, y, s, t, ang=0.0, susto=0.0, nariz=0.0, guino=False, dormida=False):
    """Lanita: ovejita voladora original, cuerpo de nube, cara color galleta, gorro de dormir azul y alitas."""
    parp = 0.12 if (t % 3.3) < 0.13 or guino else 1.0
    ala = 25 * math.sin(t * 14)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    # alitas
    g.append(f"<g transform='translate(-6,-48) rotate({-35 + ala:.1f})'><ellipse cx='0' cy='-26' rx='18' ry='34' fill='#e6f3ff' stroke='{INK}' stroke-width='6'/></g>")
    g.append(f"<g transform='translate(14,-50) rotate({-5 - ala:.1f})'><ellipse cx='0' cy='-26' rx='16' ry='30' fill='#d4e9ff' stroke='{INK}' stroke-width='6'/></g>")
    # patitas
    for i, lx in enumerate((-40, -12, 20, 46)):
        sw = 5 * math.sin(t * 4 + i)
        g.append(f"<rect x='{lx - 8 + sw:.1f}' y='26' width='16' height='40' rx='8' fill='#4a3530' stroke='{INK}' stroke-width='5'/>")
    # cuerpo de lana: primera pasada con contorno, segunda sin contorno para fundir
    P = [(-48, -6, 36), (-26, -34, 34), (8, -40, 34), (40, -24, 32), (48, 8, 32), (22, 30, 34), (-12, 32, 34), (-44, 22, 30), (-80, -2, 14)]
    for px, py, r in P:
        g.append(f"<circle cx='{px}' cy='{py}' r='{r}' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>")
    for px, py, r in P:
        g.append(f"<circle cx='{px}' cy='{py}' r='{r - 4}' fill='#ffffff'/>")
    g.append("<ellipse cx='0' cy='0' rx='56' ry='40' fill='#ffffff'/>")
    g.append("<path d='M-40 4 q10 -10 20 0 M0 14 q10 -10 20 0 M-20 -18 q10 -10 20 0' fill='none' stroke='#dfe7f0' stroke-width='5' stroke-linecap='round'/>")
    # cabeza
    g.append("<g transform='translate(80,-16)'>")
    g.append(f"<ellipse cx='-30' cy='-14' rx='20' ry='10' transform='rotate(-35 -30 -14)' fill='#e9c9a6' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='30' cy='-14' rx='20' ry='10' transform='rotate(35 30 -14)' fill='#e9c9a6' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='0' cy='4' rx='34' ry='31' fill='#f6e1c6' stroke='{INK}' stroke-width='7'/>")
    for px, py, r in ((-15, -24, 12), (1, -30, 13), (16, -24, 12)):
        g.append(f"<circle cx='{px}' cy='{py}' r='{r}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
    for px, py, r in ((-15, -24, 12), (1, -30, 13), (16, -24, 12)):
        g.append(f"<circle cx='{px}' cy='{py}' r='{r - 3}' fill='#fff'/>")
    # gorro de dormir
    g.append(f"<path d='M-24 -30 Q-6 -100 54 -86 Q26 -70 24 -30 Z' fill='#3d6fd8' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("<circle cx='-4' cy='-56' r='4' fill='#ffd23f'/><circle cx='14' cy='-70' r='3.5' fill='#ffd23f'/><circle cx='8' cy='-46' r='3' fill='#ffd23f'/>")
    g.append(f"<ellipse cx='0' cy='-30' rx='27' ry='9' fill='#fff' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle cx='56' cy='-86' r='11' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    # ojos
    if dormida:
        for ex in (-12, 13):
            g.append(f"<path d='M{ex - 8} 2 Q{ex} 9 {ex + 8} 2' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    else:
        r = 9 + 4 * susto
        for ex in (-12, 13):
            g.append(f"<g transform='translate({ex},0) scale(1,{parp})'><circle r='{r:.1f}' fill='#fff' stroke='{INK}' stroke-width='3'/>"
                     f"<circle cx='2' r='{5 - 2 * susto:.1f}' fill='{INK}'/><circle cx='0' cy='-2' r='1.8' fill='#fff'/></g>")
    g.append("<circle cx='-22' cy='16' r='6' fill='#ff9eae' opacity='0.7'/><circle cx='24' cy='16' r='6' fill='#ff9eae' opacity='0.7'/>")
    if nariz > 0.05:
        g.append(f"<path d='M-8 22 q4 -4 8 0 q4 4 8 0' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
        g.append(f"<ellipse cx='{lerp(40, 2, nariz):.0f}' cy='{lerp(40, 12, nariz):.0f}' rx='12' ry='9' fill='#4a3530' stroke='{INK}' stroke-width='4'/>")
    elif susto > 0.3:
        g.append(f"<ellipse cx='1' cy='20' rx='6' ry='8' fill='{INK}'/>")
    else:
        g.append(f"<path d='M-6 17 Q1 23 8 17' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append("</g></g>")
    return "".join(g)


def reloj(cx, cy, hora, t, r=66):
    a_h = (hora % 12) * 30 + 0.5 * ((t * 2) % 60)
    a_m = (t * 12) % 360
    return (f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{r - 14}' fill='#fffaf0' stroke='{INK}' stroke-width='4'/>"
            + "".join(f"<circle cx='{cx + (r - 24) * math.sin(math.radians(a)):.1f}' cy='{cy - (r - 24) * math.cos(math.radians(a)):.1f}' r='4' fill='{INK}'/>" for a in range(0, 360, 30))
            + f"<line x1='{cx}' y1='{cy}' x2='{cx + 26 * math.sin(math.radians(a_h)):.1f}' y2='{cy - 26 * math.cos(math.radians(a_h)):.1f}' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
            f"<line x1='{cx}' y1='{cy}' x2='{cx + 40 * math.sin(math.radians(a_m)):.1f}' y2='{cy - 40 * math.cos(math.radians(a_m)):.1f}' stroke='#e8382f' stroke-width='5' stroke-linecap='round'/>"
            f"<circle cx='{cx}' cy='{cy}' r='7' fill='{INK}'/>")


def fondo_cuarto(t, hora, luz=0.0, lampara=0.0, con_reloj=True):
    """Dormitorio infantil completo: pared, ventana con cielo, cortinas, suelo, alfombra, mesilla y reloj."""
    s = ["<defs>"
         f"<linearGradient id='pared' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#1b2554', '#ffd9a8', luz)}'/>"
         f"<stop offset='1' stop-color='{mix('#2d3c7c', '#ffe9c9', luz)}'/></linearGradient>"
         f"<linearGradient id='cielov' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#070c2c', '#79c4ff', luz)}'/>"
         f"<stop offset='1' stop-color='{mix('#243072', '#ffcf8a', luz)}'/></linearGradient>"
         "<radialGradient id='halo'><stop offset='0' stop-color='#ffe9a8' stop-opacity='0.55'/><stop offset='1' stop-color='#ffe9a8' stop-opacity='0'/></radialGradient>"
         "<clipPath id='vent'><rect x='255' y='255' width='290' height='310'/></clipPath></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#pared)'/>"]
    # papel pintado de estrellitas
    for i in range(9):
        for j in range(5):
            x = 300 + i * 190 + (j % 2) * 95; y = 140 + j * 150
            s.append(estrella4(x, y, 12, mix("#ffffff", "#e8a070", luz), 0.12))
    # ventana
    s.append(f"<rect x='255' y='255' width='290' height='310' fill='url(#cielov)'/>")
    s.append("<g clip-path='url(#vent)'>")
    for x, y, r, f in EST_VENT:
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{(1 - luz) * (0.5 + 0.5 * math.sin(t * 2 + f)):.2f}'/>")
    if luz < 1:
        s.append(f"<g opacity='{1 - luz:.2f}'><circle cx='460' cy='330' r='44' fill='#fff4c8' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='478' cy='318' r='38' fill='{mix('#070c2c', '#79c4ff', luz)}'/></g>")
    if luz > 0:
        sy = lerp(620, 400, luz)
        s.append(f"<circle cx='370' cy='{sy:.0f}' r='90' fill='url(#halo)'/><circle cx='370' cy='{sy:.0f}' r='46' fill='#ffd84a' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M255 520 Q330 490 400 515 T545 505 L545 565 L255 565 Z' fill='{mix('#141a40', '#7fbf6a', luz)}'/>")
    s.append("</g>")
    for d in ("M255 255 H545 V565 H255 Z", "M400 255 V565", "M255 410 H545"):
        s.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='30' stroke-linejoin='round'/>")
        s.append(f"<path d='{d}' fill='none' stroke='#f4efe6' stroke-width='17' stroke-linejoin='round'/>")
    s.append(f"<rect x='232' y='572' width='336' height='26' rx='8' fill='#f4efe6' stroke='{INK}' stroke-width='6'/>")
    # cortinas
    cort = mix("#6a3fa0", "#b07ad8", luz)
    s.append(f"<rect x='236' y='226' width='340' height='14' rx='7' fill='#c9a46a' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<path d='M244 240 Q236 420 252 600 L300 600 Q286 420 300 240 Z' fill='{cort}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M556 240 Q568 420 552 600 L600 600 Q610 420 600 240 Z' fill='{cort}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # suelo
    s.append(f"<rect x='0' y='830' width='{W}' height='250' fill='{mix('#4a3330', '#b07f5e', luz)}' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(0, W, 240):
        s.append(f"<line x1='{x}' y1='840' x2='{x - 80}' y2='1080' stroke='{mix('#3a2725', '#94664a', luz)}' stroke-width='5'/>")
    s.append(f"<ellipse cx='1080' cy='915' rx='420' ry='58' fill='{mix('#7a3354', '#e07b9a', luz)}' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<ellipse cx='1080' cy='915' rx='340' ry='40' fill='none' stroke='{mix('#a8557a', '#ffb3c8', luz)}' stroke-width='6'/>")
    # mesilla y lámpara
    mad = mix("#6b3f22", "#c98a52", luz)
    s.append(f"<rect x='1545' y='700' width='190' height='140' rx='10' fill='{mad}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='1565' y='740' width='150' height='50' rx='8' fill='{mix(mad, '#000000', 0.15)}' stroke='{INK}' stroke-width='5'/><circle cx='1640' cy='765' r='6' fill='#ffd23f' stroke='{INK}' stroke-width='3'/>")
    if lampara > 0:
        s.append(f"<circle cx='1600' cy='600' r='200' fill='url(#halo)' opacity='{lampara:.2f}'/>")
    s.append(f"<rect x='1590' y='640' width='20' height='60' fill='#c9a46a' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<ellipse cx='1600' cy='700' rx='38' ry='9' fill='#c9a46a' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<path d='M1560 645 L1575 585 L1625 585 L1640 645 Z' fill='{mix('#f0c060', '#fff3a8', lampara)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    if con_reloj:
        s.append(reloj(1660, 430, hora, t))
    return "".join(s)


def cama_fondo(t):
    mad = "#a8592a"
    return (f"<rect x='628' y='470' width='70' height='380' rx='28' fill='{mad}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='663' cy='500' r='14' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='660' y='650' width='820' height='90' rx='20' fill='#fbf6ee' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='650' y='735' width='850' height='55' rx='14' fill='{mad}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='680' y='785' width='30' height='60' fill='{mad}' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='795' cy='640' rx='118' ry='46' fill='#fdf3e0' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M700 650 Q795 676 890 650' fill='none' stroke='#eadcc2' stroke-width='6'/>")


def cama_frente(t, resp=1.0, color="#4fa3e0", hielo=0.0):
    b = 5 * math.sin(t * 1.4) * resp
    col = mix(color, "#9fe3ff", hielo)
    s = [f"<path d='M712 668 Q760 650 850 {636 - b:.0f} Q980 {598 - b:.0f} 1110 {608 - b:.0f} Q1250 {594 - b:.0f} 1340 {618 - b:.0f} Q1420 {585 - b:.0f} 1450 640 "
         f"L1478 770 Q1100 790 720 772 Q700 720 712 668 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M712 668 Q760 650 850 {636 - b:.0f} L862 {680 - b:.0f} Q780 700 716 712 Z' fill='#fbf6ee' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"]
    for i, (x, y) in enumerate([(960, 680), (1120, 700), (1290, 672), (1400, 720), (1040, 748), (1230, 745)]):
        s.append(estrella4(x, y - b * 0.5, 16, "#ffe066", 0.9))
    s.append(f"<rect x='1455' y='590' width='52' height='255' rx='20' fill='#a8592a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='1468' y='785' width='26' height='60' fill='#a8592a' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def nino(x, y, s, t, abre=0.0, rem=0.0, tilt=-12, sorpresa=0.0):
    """Niño tumbado en la almohada (cara de frente). abre: 0 ojos cerrados, 1 abiertos; rem: ojos moviéndose."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({tilt:.1f}) scale({s:.3f})'>"]
    g.append(f"<circle cx='-66' cy='10' r='16' fill='{SKIN}' stroke='{INK}' stroke-width='6'/><circle cx='66' cy='10' r='16' fill='{SKIN}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='0' r='68' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-70 -2 Q-76 -80 0 -82 Q76 -80 70 -2 Q60 -42 32 -46 Q14 -30 -8 -48 Q-40 -44 -70 -2 Z' fill='{PELO}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append("<circle cx='-40' cy='24' r='11' fill='#ff9e9e' opacity='0.6'/><circle cx='40' cy='24' r='11' fill='#ff9e9e' opacity='0.6'/>")
    for ex in (-26, 26):
        if abre > 0.08:
            ry = 14 * abre * (1 + 0.3 * sorpresa)
            g.append(f"<ellipse cx='{ex}' cy='6' rx='{13 + 3 * sorpresa:.1f}' ry='{ry:.1f}' fill='#fff' stroke='{INK}' stroke-width='4'/>"
                     f"<circle cx='{ex + 2}' cy='7' r='{min(7, ry * 0.6):.1f}' fill='#2a1a14'/>")
        else:
            if rem > 0:
                dx = 6 * math.sin(t * 15 + ex) * rem
                g.append(f"<ellipse cx='{ex + dx:.1f}' cy='8' rx='9' ry='6' fill='#e3a77c'/>")
            g.append(f"<path d='M{ex - 13} 6 Q{ex} 17 {ex + 13} 6' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    if sorpresa > 0.3:
        g.append(f"<ellipse cx='0' cy='38' rx='9' ry='11' fill='#7a2a2a' stroke='{INK}' stroke-width='4'/>")
    else:
        g.append(f"<path d='M-10 36 Q0 42 10 36' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def respiro(t, x, y, k=1.0):
    """Burbujitas de sueño que suben (sin texto)."""
    s = []
    for i in range(3):
        f = ((t * 0.45 + i / 3) % 1)
        s.append(f"<circle cx='{x + f * 70 + 10 * math.sin(t * 2 + i):.0f}' cy='{y - f * 130:.0f}' r='{6 + f * 12:.1f}' fill='#cfe6ff' fill-opacity='0.5' stroke='#ffffff' stroke-width='3' opacity='{k * (1 - f):.2f}'/>")
    return "".join(s)


def cuarto_nino(t, hora, abre=0.0, rem=0.0, luz=0.0, lampara=0.0, salto=0.0, sorpresa=0.0, hielo=0.0, extra_tras=""):
    s = [fondo_cuarto(t, hora, luz, lampara), extra_tras, f"<g transform='translate(0,{-salto:.1f})'>", cama_fondo(t)]
    s.append(nino(795, 602, 1.0, t, abre, rem, -12 + 6 * sorpresa, sorpresa))
    s.append(cama_frente(t, 1.0 - 0.7 * hielo, hielo=hielo))
    s.append("</g>")
    return "".join(s)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


# ================= capítulo 0: gancho =================
def casa(x, base, w, h, col, techo, luces, t):
    s = [f"<rect x='{x}' y='{base - h}' width='{w}' height='{h}' fill='{col}' stroke='{INK}' stroke-width='7'/>",
         f"<path d='M{x - 20} {base - h} L{x + w / 2:.0f} {base - h - w * 0.45:.0f} L{x + w + 20} {base - h} Z' fill='{techo}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"]
    n = len(luces)
    for i, on in enumerate(luces):
        wx = x + 20 + (i % 2) * (w - 80); wy = base - h + 30 + (i // 2) * 70
        s.append(f"<rect x='{wx:.0f}' y='{wy:.0f}' width='40' height='44' rx='4' fill='{mix('#1d2450', '#ffd66b', on)}' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='{x + w / 2 - 22:.0f}' y='{base - 64}' width='44' height='64' rx='6' fill='#5a3324' stroke='{INK}' stroke-width='5'/>")
    return "".join(s)


def esc_intro(t, dur, m):
    s = ["<defs><linearGradient id='noche' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#060a26'/>"
         "<stop offset='1' stop-color='#33307a'/></linearGradient>"
         "<radialGradient id='luna'><stop offset='0' stop-color='#fff6cf' stop-opacity='0.6'/><stop offset='1' stop-color='#fff6cf' stop-opacity='0'/></radialGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#noche)'/>"]
    for x, y, r, f in ESTRELLAS:
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{0.35 + 0.65 * abs(math.sin(t * 1.5 + f)):.2f}'/>")
    # estrella fugaz desde el fotograma 0
    for k0 in (0.0, 7.0):
        k = (t - k0) / 1.4
        if 0 <= k <= 1:
            x0, y0 = lerp(700, 1500, k), lerp(130, 420, k)
            s.append(f"<line x1='{x0 - 220:.0f}' y1='{y0 - 80:.0f}' x2='{x0:.0f}' y2='{y0:.0f}' stroke='#fff6c8' stroke-width='6' stroke-linecap='round' opacity='{1 - k:.2f}'/>"
                     + estrella4(x0, y0, 22, "#fff6c8", 1 - k * 0.5))
    s.append("<circle cx='1420' cy='390' r='230' fill='url(#luna)'/>")
    s.append(f"<circle cx='1420' cy='390' r='120' fill='#fff1c1' stroke='{INK}' stroke-width='{LW}'/>")
    for cx, cy, r in ((1380, 350, 22), (1460, 420, 16), (1430, 340, 10), (1370, 430, 12)):
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#ecd9a0' stroke='#d8c084' stroke-width='3'/>")
    # colinas y casas (las luces se apagan una a una)
    s.append(f"<path d='M0 760 Q300 690 640 740 T1300 730 T1920 720 L1920 1080 L0 1080 Z' fill='#1f3d3a' stroke='{INK}' stroke-width='{LW}'/>")
    apaga = [seg(t, 2 + i * 1.3, 2.4 + i * 1.3) for i in range(12)]
    casas_ = [(120, 880, 230, 200, "#e86a5a", "#8a2f2f"), (430, 900, 200, 160, "#f2b45c", "#9a5a22"),
              (700, 890, 260, 230, "#6fb6e0", "#2f5f8a"), (1040, 905, 210, 170, "#9fd36b", "#4a7a2a"),
              (1320, 895, 240, 210, "#e889b8", "#8a3a64"), (1640, 900, 220, 180, "#c7a0ff", "#5d3f9a")]
    for i, (x, b, w, h, c, tc) in enumerate(casas_):
        luces = [1 - apaga[(i * 2 + j) % 12] for j in range(4 if h > 190 else 2)]
        s.append(casa(x, b, w, h, c, tc, luces, t))
    s.append(f"<rect x='0' y='900' width='{W}' height='180' fill='#163230'/>")
    # Lanita: entra volando desde el fotograma 0, da una voltereta y se va hacia una ventana
    lazo = seg(t, m[2] + 0.3, m[2] + 1.6)
    vete = seg(t, m[3] + 1.2, dur)
    x = lerp(240, 980, seg(t, 0, m[1] + 1)) + 60 * math.sin(t * 0.8)
    y = 480 + 40 * math.sin(t * 2.1) - 120 * math.sin(math.pi * lazo)
    x = lerp(x, 860, vete); y = lerp(y, 700, vete)
    sc = 1.25 * (1 - 0.75 * vete)
    for i in range(6):   # estela de purpurina
        k = ((t * 1.2 + i / 6) % 1)
        s.append(estrella4(x - 120 - k * 160, y + 20 + 20 * math.sin(t * 3 + i), 14 * (1 - k), "#fff3a0", 1 - k))
    s.append(lanita(x, y, sc, t, ang=360 * lazo + 6 * math.sin(t * 2), guino=(m[2] + 1.8 < t < m[2] + 2.2)))
    return "".join(s)


# ================= capítulo 1: once días sin dormir =================
def randy(x, y, s, t, cansancio, dormido=0.0):
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    g.append(f"<path d='M-100 170 Q-100 70 0 68 Q100 70 100 170 Z' fill='#4f8fd0' stroke='{INK}' stroke-width='{LW}'/>")
    for yy in (100, 128, 156):
        w = 92 if yy > 110 else 80
        g.append(f"<line x1='{-w}' y1='{yy}' x2='{w}' y2='{yy}' stroke='#e8f1fb' stroke-width='9'/>")
    g.append(f"<path d='M-100 170 Q-100 70 0 68 Q100 70 100 170' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-26 70 L0 100 L26 70' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cabeza (cae sobre el escritorio al dormirse)
    g.append(f"<g transform='translate(0,{lerp(0, 70, dormido):.1f}) rotate({lerp(4 * math.sin(t * 1.3) * cansancio, 22, dormido):.1f})'>")
    g.append(f"<circle cx='-62' cy='4' r='15' fill='{SKIN}' stroke='{INK}' stroke-width='6'/><circle cx='62' cy='4' r='15' fill='{SKIN}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='0' r='64' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-63 -10 Q-66 -72 0 -74 Q66 -72 63 -10 Q54 -48 0 -50 Q-54 -48 -63 -10 Z' fill='#b8792f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for ex in (-24, 24):
        g.append(f"<ellipse cx='{ex}' cy='22' rx='17' ry='7' fill='#8a6fa8' opacity='{0.75 * cansancio * (1 - dormido):.2f}'/>")
        if dormido > 0.5:
            g.append(f"<path d='M{ex - 12} 4 Q{ex} 14 {ex + 12} 4' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
        else:
            g.append(f"<circle cx='{ex}' cy='4' r='14' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='{ex + 2 * math.sin(t * 3):.1f}' cy='5' r='6' fill='{INK}'/>")
            caida = 14 * cansancio * (0.6 + 0.4 * math.sin(t * 1.7))
            g.append(f"<path d='M{ex - 16} -10 L{ex + 16} -10 L{ex + 16} {-10 + caida:.1f} Q{ex} {-4 + caida:.1f} {ex - 16} {-10 + caida:.1f} Z' fill='{SKIN}' stroke='{INK}' stroke-width='4'/>")
    bost = max(0.0, math.sin(t * 0.9)) ** 6 * cansancio * (1 - dormido)
    if bost > 0.2:
        g.append(f"<ellipse cx='0' cy='38' rx='12' ry='{6 + 12 * bost:.1f}' fill='#7a2a2a' stroke='{INK}' stroke-width='4'/>")
    else:
        g.append(f"<path d='M-14 38 Q0 {44 - 10 * cansancio:.0f} 14 38' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    # brazos sobre la mesa
    g.append(f"<rect x='-120' y='150' width='110' height='40' rx='20' fill='#4f8fd0' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<rect x='10' y='150' width='110' height='40' rx='20' fill='#4f8fd0' stroke='{INK}' stroke-width='7'/>")
    g.append("</g>")
    return "".join(g)


def trofeo(x, y, s, prohibe):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-60 -80 Q-110 -80 -100 -30 Q-90 10 -40 10' fill='none' stroke='{INK}' stroke-width='16'/><path d='M-60 -80 Q-110 -80 -100 -30 Q-90 10 -40 10' fill='none' stroke='#ffd23f' stroke-width='8'/>"
            f"<path d='M60 -80 Q110 -80 100 -30 Q90 10 40 10' fill='none' stroke='{INK}' stroke-width='16'/><path d='M60 -80 Q110 -80 100 -30 Q90 10 40 10' fill='none' stroke='#ffd23f' stroke-width='8'/>"
            f"<path d='M-70 -100 L70 -100 Q70 20 0 40 Q-70 20 -70 -100 Z' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-40 -80 Q-40 0 -6 20' fill='none' stroke='#fff3a8' stroke-width='10' stroke-linecap='round'/>"
            f"<rect x='-14' y='38' width='28' height='40' fill='#e0a82a' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='-60' y='76' width='120' height='34' rx='8' fill='#8a4a2a' stroke='{INK}' stroke-width='7'/>"
            f"<g opacity='{prohibe:.2f}'><circle cx='0' cy='-10' r='{130 * (0.6 + 0.4 * prohibe):.0f}' fill='none' stroke='#e8382f' stroke-width='22'/>"
            f"<line x1='-90' y1='-100' x2='90' y2='80' stroke='#e8382f' stroke-width='22' stroke-linecap='round'/></g></g>")


def esc_randy(t, dur, m):
    # el cielo de la ventana pasa del día a la noche once veces
    dias = clamp((t - m[2]) / (m[3] + 1.5 - m[2])) * 11
    fase = (dias % 1) if 0 < dias < 11 else 0.0
    luz = 0.5 + 0.5 * math.cos(2 * math.pi * fase) if dias < 11 else 0.2
    if t < m[2]:
        luz = 0.25
    s = ["<defs><linearGradient id='pap' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#f2a65a'/><stop offset='1' stop-color='#e48a42'/></linearGradient>"
         f"<linearGradient id='cv' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#0a1240', '#5ec2ff', luz)}'/><stop offset='1' stop-color='{mix('#2a2a70', '#c9ecff', luz)}'/></linearGradient>"
         "<clipPath id='v1'><rect x='300' y='270' width='300' height='280'/></clipPath></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#pap)'/>"]
    for x in range(0, W, 120):
        s.append(f"<rect x='{x}' y='0' width='40' height='{H}' fill='#ffc27a' opacity='0.35'/>")
    s.append(f"<rect width='{W}' height='{H}' fill='#0a0a30' opacity='{0.35 * (1 - luz):.2f}'/>")
    # ventana con el sol y la luna dando vueltas
    s.append("<rect x='300' y='270' width='300' height='280' fill='url(#cv)'/><g clip-path='url(#v1)'>")
    ang = 2 * math.pi * fase
    sx, sy = 450 - 170 * math.sin(ang), 560 - 230 * math.cos(ang)
    mx, my = 450 + 170 * math.sin(ang), 560 + 230 * math.cos(ang)
    s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='40' fill='#ffd84a' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<circle cx='{mx:.0f}' cy='{my:.0f}' r='34' fill='#fff4c8' stroke='{INK}' stroke-width='6'/>")
    s.append("<path d='M300 500 L360 470 L380 500 L430 450 L470 500 L520 480 L600 500 L600 550 L300 550 Z' fill='#5a6f8a'/></g>")
    for d in ("M300 270 H600 V550 H300 Z", "M450 270 V550"):
        s.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='28'/><path d='{d}' fill='none' stroke='#fff6e6' stroke-width='16'/>")
    # pizarrita con las marcas de los días (sin texto)
    s.append(f"<rect x='1420' y='330' width='330' height='220' rx='12' fill='#2f4a3a' stroke='#8a5a2b' stroke-width='14'/>"
             f"<rect x='1420' y='330' width='330' height='220' rx='12' fill='none' stroke='{INK}' stroke-width='5'/>")
    nd = int(dias) if t > m[2] else 0
    for i in range(nd):
        grupo, k = divmod(i, 5)
        gx = 1450 + grupo * 105 + k * 16; gy = 370
        if k < 4:
            s.append(f"<line x1='{gx}' y1='{gy}' x2='{gx}' y2='{gy + 70}' stroke='#f4f4f4' stroke-width='7' stroke-linecap='round'/>")
        else:
            s.append(f"<line x1='{gx - 70}' y1='{gy + 60}' x2='{gx + 6}' y2='{gy + 8}' stroke='#f4f4f4' stroke-width='7' stroke-linecap='round'/>")
    if nd >= 11:
        s.append(destellos(1585, 440, seg(t, m[3] + 1.5, m[3] + 3.2), 10, 200))
    # escritorio y Randy
    s.append(f"<rect x='0' y='840' width='{W}' height='240' fill='#7a5238' stroke='{INK}' stroke-width='{LW}'/>")
    cans = seg(t, m[2], m[4] + 1.5)
    dorm = seg(t, m[5] - 0.2, m[5] + 1.2)
    s.append(randy(1010, 520, 1.15, t, cans, dorm))
    s.append(f"<rect x='640' y='720' width='740' height='44' rx='10' fill='#9a6534' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='680' y='760' width='660' height='120' fill='#7f4f26' stroke='{INK}' stroke-width='{LW}'/>")
    # lámpara de mesa y taza con vapor
    s.append(f"<path d='M1290 720 L1290 620 L1230 560' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
             f"<path d='M1290 720 L1290 620 L1230 560' fill='none' stroke='#3aa37a' stroke-width='7' stroke-linecap='round'/>"
             f"<path d='M1180 520 L1260 580 L1210 610 Z' fill='#3aa37a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<ellipse cx='1290' cy='722' rx='40' ry='10' fill='#3aa37a' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='720' y='650' width='60' height='70' rx='8' fill='#fff' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M780 668 Q806 685 780 704' fill='none' stroke='{INK}' stroke-width='6'/>")
    for i in range(3):
        f = ((t * 0.6 + i / 3) % 1)
        s.append(f"<path d='M{740 + i * 12} {640 - f * 70:.0f} q10 -12 0 -24' fill='none' stroke='#fff' stroke-width='5' stroke-linecap='round' opacity='{1 - f:.2f}'/>")
    # mareo (frase 4)
    mareo = seg(t, m[4], m[4] + 0.6) * (1 - seg(t, m[5] - 0.4, m[5]))
    if mareo > 0:
        for i in range(3):
            a = t * 4 + i * 2.1
            s.append(estrella4(1010 + 90 * math.cos(a), 420 + 25 * math.sin(a), 16, "#fff6a8", mareo))
    if dorm > 0.5:
        s.append(respiro(t, 1080, 560, dorm))
    # Lanita bosteza a su lado
    s.append(lanita(1440 + 25 * math.sin(t * 0.7), 650 + 15 * math.sin(t * 1.8), 0.8, t, ang=-4,
                    dormida=(dorm > 0.6 and t < m[6] - 0.3), susto=0.6 * seg(t, m[3], m[3] + 0.4) * (1 - seg(t, m[3] + 2, m[3] + 2.5))))
    # Guinness ya no lo acepta (frase 6)
    pr = seg(t, m[6], m[6] + 0.7)
    if pr > 0:
        s.append(trofeo(1690, 700, 0.8 * pr, seg(t, m[6] + 1.2, m[6] + 1.8)))
    return "".join(s)


# ================= capítulo 2: la sacudida =================
def cabecita(x, y, s, t, sacude):
    b = 22 * abs(math.sin(math.pi * sacude)) if 0 < sacude < 1 else 0
    out = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>",
           f"<ellipse cx='0' cy='40' rx='62' ry='24' fill='#fdf3e0' stroke='{INK}' stroke-width='6'/>",
           f"<g transform='translate(0,{-b:.1f})'><circle r='38' fill='{SKIN}' stroke='{INK}' stroke-width='6'/>"
           f"<path d='M-40 0 Q-42 -46 0 -46 Q42 -46 40 0 Q30 -24 0 -26 Q-30 -24 -40 0 Z' fill='{PELO}' stroke='{INK}' stroke-width='5'/>"]
    if 0 < sacude < 1:
        out.append(f"<circle cx='-13' cy='4' r='7' fill='#fff' stroke='{INK}' stroke-width='3'/><circle cx='13' cy='4' r='7' fill='#fff' stroke='{INK}' stroke-width='3'/>"
                   f"<circle cx='-13' cy='4' r='3' fill='{INK}'/><circle cx='13' cy='4' r='3' fill='{INK}'/>")
    else:
        out.append(f"<path d='M-20 4 Q-13 10 -6 4 M6 4 Q13 10 20 4' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    out.append("</g>")
    out.append(f"<path d='M-60 44 Q0 30 60 44 L62 78 L-62 78 Z' fill='#4fa3e0' stroke='{INK}' stroke-width='6'/>")
    if 0 < sacude < 1:
        for i in (-1, 1):
            out.append(f"<path d='M{i * 56} -30 l{i * 18} -14 M{i * 60} -6 l{i * 22} -4' stroke='#fff6a8' stroke-width='6' stroke-linecap='round'/>")
    out.append("</g>")
    return "".join(out)


def esc_sacudida(t, dur, m):
    zas = m[2] + 1.2
    salto = 40 * math.exp(-max(0, t - zas) * 6) * abs(math.sin((t - zas) * 18)) if t > zas else 0
    abre = 1 - seg(t, m[1] + 0.3, m[2] + 0.6)
    sorp = seg(t, zas, zas + 0.1) * (1 - seg(t, zas + 1.2, zas + 1.8))
    s = [cuarto_nino(t, 23, abre=max(abre, sorp), salto=salto, sorpresa=sorp, lampara=1 - seg(t, m[1], m[1] + 1.2))]
    # sueño de caída (burbuja con un niño que resbala de un escalón)
    bu = seg(t, m[2], m[2] + 0.5) * (1 - seg(t, zas + 0.3, zas + 0.7))
    if bu > 0:
        cx, cy = 1000, 470
        s.append(f"<g opacity='{bu:.2f}'><circle cx='880' cy='560' r='10' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='915' cy='530' r='16' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<ellipse cx='{cx}' cy='{cy}' rx='150' ry='100' fill='#dff1ff' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M860 470 L990 470 L990 560 L860 560 Z' fill='#9ad06b' stroke='{INK}' stroke-width='5'/>")
        k = seg(t, m[2] + 0.3, zas)
        px, py = lerp(940, 1040, k), lerp(450, 520, k * k)
        s.append(f"<g transform='translate({px:.0f},{py:.0f}) rotate({lerp(0, 60, k):.0f})'><circle r='16' fill='{SKIN}' stroke='{INK}' stroke-width='4'/>"
                 f"<rect x='-12' y='14' width='24' height='26' rx='6' fill='#e8382f' stroke='{INK}' stroke-width='4'/>"
                 f"<path d='M-10 24 l-18 -14 M10 24 l18 -14' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g></g>")
    if t > zas and t < zas + 1.0:
        k = (t - zas) / 1.0
        for i in range(8):
            a = i / 8 * 2 * math.pi
            s.append(f"<line x1='{795 + 110 * math.cos(a):.0f}' y1='{600 + 90 * math.sin(a):.0f}' x2='{795 + (150 + 60 * k) * math.cos(a):.0f}' y2='{600 + (130 + 60 * k) * math.sin(a):.0f}' stroke='#fff6a8' stroke-width='8' stroke-linecap='round' opacity='{1 - k:.2f}'/>")
    # Lanita entra por la ventana y se lleva un susto con el respingo
    lx = lerp(420, 1150, seg(t, 0, m[1] + 0.5)) + 25 * math.sin(t * 0.8)
    ly = lerp(400, 460, seg(t, 0, m[1])) + 18 * math.sin(t * 2.2)
    su = seg(t, zas, zas + 0.15) * (1 - seg(t, zas + 1.5, zas + 2.2))
    ly -= 70 * su * abs(math.sin(math.pi * seg(t, zas, zas + 0.8)))
    s.append(lanita(lx, ly, 0.9, t, ang=-20 * su * math.sin((t - zas) * 12), susto=su))
    # siete de cada diez
    g = seg(t, m[4] - 0.2, m[4] + 0.4)
    if g > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#0a1030' opacity='{0.88 * g:.2f}'/><g opacity='{g:.2f}'>")
        for i in range(10):
            x = 330 + i * 140
            sac = 0.0
            if i in (0, 1, 3, 4, 5, 7, 9):
                k0 = m[4] + 0.8 + [0, 1, 3, 4, 5, 7, 9].index(i) * 0.35
                sac = ((t - k0) % 2.6) / 0.6 if t > k0 else 0
                sac = sac if sac < 1 else 0
            s.append(cabecita(x, 620, 1.25, t, sac))
        s.append("</g>")
    return "".join(s)


# ================= capítulo 3: la nariz se duerme =================
def taza(x, y, t, k):
    s = [f"<g transform='translate({x},{y})'>",
         f"<path d='M-30 -40 L30 -40 L24 20 Q0 30 -24 20 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>",
         f"<path d='M30 -28 Q54 -20 28 4' fill='none' stroke='{INK}' stroke-width='6'/>",
         f"<ellipse cx='-8' cy='-48' rx='12' ry='7' fill='#3fbf6a' stroke='{INK}' stroke-width='4' transform='rotate(-30 -8 -48)'/>",
         f"<ellipse cx='10' cy='-50' rx='12' ry='7' fill='#5ad67e' stroke='{INK}' stroke-width='4' transform='rotate(30 10 -50)'/></g>"]
    return "".join(s)


def frasco(x, y, s, ang=0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})'>"
            f"<path d='M-14 -60 L14 -60 L14 -36 Q36 -24 36 6 L36 40 Q36 50 26 50 L-26 50 Q-36 50 -36 40 L-36 6 Q-36 -24 -14 -36 Z' fill='#9a6a2a' fill-opacity='0.85' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-30 10 L30 10 L30 40 L-30 40 Z' fill='#c9a24a' opacity='0.8'/>"
            f"<rect x='-16' y='-76' width='32' height='18' rx='5' fill='#c98a52' stroke='{INK}' stroke-width='5'/></g>")


def olor(x0, y0, x1, y1, t, col, k, n=3):
    if k <= 0:
        return ""
    s = []
    for j in range(n):
        pts = []
        for i in range(21):
            f = i / 20 * k
            x = lerp(x0, x1, f); y = lerp(y0, y1, f) + 18 * math.sin(f * 14 - t * 5 + j * 2) + (j - 1) * 16
            pts.append(f"{x:.0f},{y:.0f}")
        s.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{col}' stroke-width='8' stroke-linecap='round' opacity='0.85'/>")
    return "".join(s)


def despertador(x, y, s, t, suena):
    sh = 10 * math.sin(t * 45) * suena
    out = [f"<g transform='translate({x:.0f},{y:.0f}) rotate({sh:.1f}) scale({s:.2f})'>",
           f"<circle cx='-26' cy='-38' r='14' fill='#ffd23f' stroke='{INK}' stroke-width='5'/><circle cx='26' cy='-38' r='14' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>",
           f"<line x1='-26' y1='34' x2='-34' y2='50' stroke='{INK}' stroke-width='7' stroke-linecap='round'/><line x1='26' y1='34' x2='34' y2='50' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>",
           f"<circle r='42' fill='#e8382f' stroke='{INK}' stroke-width='{LW}'/><circle r='30' fill='#fffaf0' stroke='{INK}' stroke-width='4'/>",
           f"<line x1='0' y1='0' x2='0' y2='-20' stroke='{INK}' stroke-width='5' stroke-linecap='round'/><line x1='0' y1='0' x2='14' y2='6' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>"]
    if suena > 0:
        for i in range(3):
            r = 60 + ((t * 2 + i / 3) % 1) * 70
            out.append(f"<path d='M{x - r * 0.7:.0f} {y - r * 0.7:.0f} A{r:.0f} {r:.0f} 0 0 0 {x - r * 0.7:.0f} {y + r * 0.5:.0f}' fill='none' stroke='#fff6a8' stroke-width='7' stroke-linecap='round' opacity='{suena * (1 - (r - 60) / 70):.2f}'/>")
    return "".join(out)


def detector(x, y, t, activo):
    led = "#ff3b3b" if (t * 2) % 1 < 0.5 or activo > 0 else "#6a1a1a"
    s = [f"<circle cx='{x}' cy='{y}' r='52' fill='#f4f4f4' stroke='{INK}' stroke-width='{LW}'/>",
         f"<circle cx='{x}' cy='{y}' r='34' fill='none' stroke='#c9ced6' stroke-width='5'/>"]
    for i in range(-2, 3):
        s.append(f"<line x1='{x + i * 10}' y1='{y - 18}' x2='{x + i * 10}' y2='{y + 18}' stroke='#b0b6be' stroke-width='4' stroke-linecap='round'/>")
    s.append(f"<circle cx='{x + 30}' cy='{y - 30}' r='7' fill='{led}' stroke='{INK}' stroke-width='3'/>")
    if activo > 0:
        for i in range(3):
            r = 70 + ((t * 1.6 + i / 3) % 1) * 90
            s.append(f"<circle cx='{x}' cy='{y}' r='{r:.0f}' fill='none' stroke='#ff6a5a' stroke-width='7' opacity='{activo * (1 - (r - 70) / 90):.2f}'/>")
    return "".join(s)


def esc_olfato(t, dur, m):
    piit = m[3] + 0.6
    desp = seg(t, piit + 0.3, piit + 0.5) * (1 - seg(t, m[4] + 1.0, m[4] + 1.6))
    s = [cuarto_nino(t, 0, abre=desp, sorpresa=desp)]
    s.append(f"<rect width='{W}' height='{H}' fill='#06103a' opacity='{0.25 * (1 - desp):.2f}'/>")
    # menta (frase 1)
    s.append(taza(1610, 682, t, 1))
    s.append(olor(1580, 620, 880, 600, t, "#5ad67e", seg(t, m[1] + 0.2, m[1] + 2.4) * (1 - seg(t, m[2] + 2, m[2] + 3))))
    # olor desagradable (frase 1, segunda mitad): Lanita trae un frasco y se tapa la nariz
    fr = seg(t, m[1] + 2.2, m[1] + 3.0) * (1 - seg(t, m[3], m[3] + 0.6))
    lx = lerp(1180, 1050, fr) + 20 * math.sin(t * 0.9); ly = 440 + 16 * math.sin(t * 2)
    if fr > 0:
        s.append(frasco(lx + 50, ly + 80, 0.9 * fr, -20))
        s.append(olor(lx + 40, ly + 30, 860, 590, t, "#c9a24a", seg(t, m[1] + 2.8, m[2] + 1.5) * fr))
    # pitido (frase 3): el despertador suena y el niño abre los ojos de golpe
    sue = seg(t, piit, piit + 0.1) * (1 - seg(t, m[4] - 0.4, m[4]))
    s.append(despertador(1690, 660, 0.85, t, sue))
    if desp > 0.5:
        s.append(f"<g opacity='{desp:.2f}'><rect x='870' y='{430 - 8 * math.sin(t * 20):.0f}' width='22' height='70' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='881' cy='{525 - 8 * math.sin(t * 20):.0f}' r='12' fill='#ffd23f' stroke='{INK}' stroke-width='5'/></g>")
    # detector de humo (frase 4)
    de = seg(t, m[4] - 0.2, m[4] + 0.4)
    if de > 0:
        s.append(f"<g opacity='{de:.2f}'>{detector(990, 330, t, seg(t, m[4] + 0.6, m[4] + 0.8))}</g>")
    # cliffhanger: el reloj corre (frase 5)
    if t > m[5]:
        k = seg(t, m[5], dur)
        s.append(f"<circle cx='1660' cy='430' r='{80 + 10 * math.sin(t * 8):.0f}' fill='none' stroke='#fff6a8' stroke-width='6' opacity='{0.7 * k:.2f}'/>")
        s.append(reloj(1660, 430, lerp(0, 3, k), t * 8))
    s.append(lanita(lx, ly, 0.85, t, ang=-6, nariz=fr if fr > 0.2 else 0.0, susto=0.5 * sue))
    return "".join(s)


# ================= capítulo 4: REM =================
def nino_corre(x, y, s, t):
    a = 35 * math.sin(t * 10)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<g transform='rotate({a:.0f})'><path d='M0 30 L0 80' stroke='{INK}' stroke-width='18' stroke-linecap='round'/><path d='M0 30 L0 80' stroke='#2f5f8a' stroke-width='10' stroke-linecap='round'/></g>"
            f"<g transform='rotate({-a:.0f})'><path d='M0 30 L0 80' stroke='{INK}' stroke-width='18' stroke-linecap='round'/><path d='M0 30 L0 80' stroke='#3f7fba' stroke-width='10' stroke-linecap='round'/></g>"
            f"<g transform='translate(0,-20) rotate({-a:.0f})'><path d='M0 0 L0 44' stroke='{INK}' stroke-width='14' stroke-linecap='round'/><path d='M0 0 L0 44' stroke='{SKIN}' stroke-width='7' stroke-linecap='round'/></g>"
            f"<rect x='-22' y='-30' width='44' height='66' rx='14' fill='#e8382f' stroke='{INK}' stroke-width='6'/>"
            f"<g transform='translate(0,-20) rotate({a:.0f})'><path d='M0 0 L0 44' stroke='{INK}' stroke-width='14' stroke-linecap='round'/><path d='M0 0 L0 44' stroke='{SKIN}' stroke-width='7' stroke-linecap='round'/></g>"
            f"<circle cx='0' cy='-60' r='28' fill='{SKIN}' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-29 -62 Q-30 -94 0 -94 Q30 -94 29 -62 Q20 -78 0 -80 Q-20 -78 -29 -62 Z' fill='{PELO}' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='10' cy='-60' r='4' fill='{INK}'/><path d='M4 -46 Q12 -40 20 -48' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/></g>")


def balon(x, y, r, ang):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f})'><circle r='{r}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M0 {-r * 0.4:.1f} L{r * 0.38:.1f} {-r * 0.12:.1f} L{r * 0.24:.1f} {r * 0.32:.1f} L{-r * 0.24:.1f} {r * 0.32:.1f} L{-r * 0.38:.1f} {-r * 0.12:.1f} Z' fill='{INK}'/></g>")


def candado(x, y, s, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-22 0 L-22 -26 Q-22 -50 0 -50 Q22 -50 22 -26 L22 0' fill='none' stroke='{INK}' stroke-width='16'/>"
            f"<path d='M-22 0 L-22 -26 Q-22 -50 0 -50 Q22 -50 22 -26 L22 0' fill='none' stroke='#b9c2cc' stroke-width='8'/>"
            f"<rect x='-38' y='-6' width='76' height='60' rx='12' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='0' cy='18' r='8' fill='{INK}'/><rect x='-3' y='20' width='6' height='18' fill='{INK}'/></g>")


def esc_rem(t, dur, m):
    zk = seg(t, 0.2, 1.6) * (1 - seg(t, m[1] - 0.2, m[1] + 0.9))
    activo = seg(t, m[1] + 0.5, m[1] + 1.2)
    para = seg(t, m[3] + 0.2, m[3] + 1.0)
    base = cuarto_nino(t, 3, rem=1.0, hielo=0.6 * para)
    if activo > 0:   # chispas de actividad sobre la cabeza
        for i in range(6):
            a = t * 2.4 + i * 1.05
            base += estrella4(795 + 120 * math.cos(a), 540 + 50 * math.sin(a), 13 + 5 * math.sin(t * 6 + i), "#fff6a8", activo * (1 - 0.6 * para))
    tx, ty, z = lerp(0, 960 - 795, zk), lerp(0, 520 - 602, zk), 1 + 1.6 * zk
    s = [f"<g transform='translate({tx:.1f},{ty:.1f}) translate(795,602) scale({z:.3f}) translate(-795,-602)'>{base}</g>"]
    # burbuja del sueño (frase 2): el niño corre y chuta un balón
    bu = seg(t, m[2] - 0.2, m[2] + 0.5)
    if bu > 0:
        cx, cy, rx, ry = 1110, 470, 240, 135
        s.append(f"<g opacity='{bu:.2f}'><defs><clipPath id='sueno'><ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}'/></clipPath></defs>"
                 f"<circle cx='880' cy='560' r='12' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='920' cy='530' r='18' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' fill='#9fdcff'/><g clip-path='url(#sueno)'>"
                 f"<rect x='{cx - rx}' y='{cy + 30}' width='{2 * rx}' height='{ry}' fill='#6cc04a'/>"
                 + "".join(f"<line x1='{cx - rx + i * 60 - (t * 120) % 60:.0f}' y1='{cy + 30}' x2='{cx - rx + i * 60 - 20 - (t * 120) % 60:.0f}' y2='{cy + ry}' stroke='#5aae3a' stroke-width='14'/>" for i in range(10))
                 + f"<path d='M{cx + 120} {cy - 70} L{cx + 210} {cy - 70} L{cx + 210} {cy + 40}' fill='none' stroke='#fff' stroke-width='9'/>")
        k = (t * 0.8) % 1
        s.append(nino_corre(cx - 60, cy + 10 - 30 * abs(math.sin(t * 5)), 0.85, t))
        s.append(balon(cx + 10 + k * 180, cy + 30 - 90 * math.sin(math.pi * k), 18, t * 400))
        s.append(f"</g><ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' fill='none' stroke='{INK}' stroke-width='7'/></g>")
    # cuerpo paralizado (frase 3): manta helada y candados
    if para > 0:
        s.append(candado(1000, 690, 0.9 * para, para))
        s.append(candado(1330, 690, 0.9 * para, para))
        s.append(destellos(1160, 690, seg(t, m[3] + 0.6, m[3] + 2.2), 12, 260, "#bff0ff"))
    # Lanita mira atenta; en la frase 4 niega con la cabeza
    nie = 10 * math.sin(t * 9) * seg(t, m[4] + 0.5, m[4] + 0.8) * (1 - seg(t, m[4] + 2.5, m[4] + 3))
    lx = 1450 + 25 * math.sin(t * 0.8)
    s.append(f"<g opacity='{1 - zk:.2f}'>")
    s.append(lanita(lx, 560 + 18 * math.sin(t * 2), 0.8, t, ang=nie, susto=0.5 * seg(t, m[3], m[3] + 0.3) * (1 - seg(t, m[3] + 2, m[3] + 2.5))))
    s.append("</g>")
    return "".join(s)


# ================= capítulo 5: el cerebro se lava =================
CELULAS = [(380 + i * 290 + (j % 2) * 145, 400 + j * 200) for j in range(3) for i in range(5)]


def neurona(x, y, r, t, i, brillo=0.0):
    col = mix("#c77dff", "#ffe066", brillo)
    s = []
    for k in range(6):
        a = k / 6 * 2 * math.pi + i
        l = r * (1.9 + 0.2 * math.sin(t * 1.5 + k + i))
        x2, y2 = x + l * math.cos(a), y + l * math.sin(a)
        xr, yr = x + l * 1.3 * math.cos(a + 0.35), y + l * 1.3 * math.sin(a + 0.35)
        d = f"M{x:.0f} {y:.0f} L{x2:.0f} {y2:.0f} L{xr:.0f} {yr:.0f} M{x2:.0f} {y2:.0f} L{x + l * 1.3 * math.cos(a - 0.35):.0f} {y + l * 1.3 * math.sin(a - 0.35):.0f}"
        s.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round' stroke-linejoin='round'/>")
        s.append(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")
    s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * 0.42:.0f}' fill='{mix('#7a3fb8', '#ff9a3d', brillo)}' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<circle cx='{x - r * 0.35:.0f}' cy='{y - r * 0.4:.0f}' r='{r * 0.15:.0f}' fill='#fff' opacity='0.7'/>")
    return "".join(s)


def raton(x, y, s, t):
    b = 3 * math.sin(t * 2)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M60 20 Q120 30 110 -20 Q100 -50 70 -40' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/><path d='M60 20 Q120 30 110 -20 Q100 -50 70 -40' fill='none' stroke='#f2a7b8' stroke-width='4' stroke-linecap='round'/>"
            f"<ellipse cx='0' cy='{10 - b:.1f}' rx='75' ry='{48 + b:.1f}' fill='#b8b4c4' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='-62' cy='-30' r='26' fill='#b8b4c4' stroke='{INK}' stroke-width='7'/><circle cx='-62' cy='-30' r='14' fill='#f2a7b8'/>"
            f"<circle cx='-30' cy='-44' r='26' fill='#b8b4c4' stroke='{INK}' stroke-width='7'/><circle cx='-30' cy='-44' r='14' fill='#f2a7b8'/>"
            f"<ellipse cx='-60' cy='6' rx='40' ry='32' fill='#c9c5d4' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-70 2 Q-62 9 -54 2' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>"
            f"<circle cx='-98' cy='12' r='8' fill='#f27a9a' stroke='{INK}' stroke-width='4'/></g>")


def esc_cerebro(t, dur, m):
    entra = seg(t, m[0] + 0.5, m[1] - 0.3)
    if t < m[1] - 0.2:   # primer plano de la cabeza: Lanita se encoge y entra por la oreja
        z = lerp(1.6, 3.0, entra)
        base = cuarto_nino(t, 5)
        s = [f"<g transform='translate({960 - 795},{520 - 602}) translate(795,602) scale({z:.3f}) translate(-795,-602)'>{base}</g>"]
        ox, oy = 960 + (725 - 795) * z, 520 + (618 - 602) * z
        lx, ly = lerp(1350, ox, entra), lerp(430, oy, entra)
        s.append(lanita(lx, ly + 15 * math.sin(t * 2) * (1 - entra), lerp(0.9, 0.08, entra), t, ang=-15 * entra))
        s.append(destellos(ox, oy, seg(t, m[1] - 0.9, m[1] - 0.2), 10, 120))
        fl = seg(t, m[1] - 0.5, m[1] - 0.2)
        s.append(f"<rect width='{W}' height='{H}' fill='#fff' opacity='{fl:.2f}'/>")
        return "".join(s)
    encoge = seg(t, m[2] + 0.5, m[2] + 2.5)
    fluye = seg(t, m[3], m[3] + 1.0)
    brillo = seg(t, m[5] + 0.3, m[5] + 1.5)
    s = ["<defs><radialGradient id='tej' cx='0.5' cy='0.5' r='0.75'>"
         f"<stop offset='0' stop-color='{mix('#ff9ec4', '#ffd0e4', brillo)}'/><stop offset='1' stop-color='{mix('#b0447a', '#ff8fbf', brillo)}'/></radialGradient>"
         "<linearGradient id='liq' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#7fdcff' stop-opacity='0.85'/><stop offset='1' stop-color='#bff0ff' stop-opacity='0.55'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#tej)'/>"]
    for i in range(14):   # vasitos de fondo
        y0 = 120 + i * 70
        s.append(f"<path d='M0 {y0} Q480 {y0 + 40 * math.sin(i)} 960 {y0} T1920 {y0}' fill='none' stroke='#e0709f' stroke-width='5' opacity='0.4'/>")
    # río de líquido limpiador entre las filas
    if fluye > 0:
        for j, yb in enumerate((500, 700)):
            ola = "".join(f"Q{60 + i * 120 - (t * 300) % 240:.0f} {yb - 40 + 16 * math.sin(t * 3 + i):.0f} {120 + i * 120 - (t * 300) % 240:.0f} {yb - 40} " for i in range(19))
            ola2 = "".join(f"Q{2100 - 60 - i * 120 - (t * 300) % 240:.0f} {yb + 40 + 16 * math.sin(t * 3 + i + 1):.0f} {2100 - 120 - i * 120 - (t * 300) % 240:.0f} {yb + 40} " for i in range(19))
            s.append(f"<path d='M{-(t * 300) % 240:.0f} {yb - 40} {ola} L2100 {yb + 40} {ola2} Z' fill='url(#liq)' opacity='{fluye:.2f}' stroke='#ffffff' stroke-width='4'/>")
        # olas (frase 4): pulsos que barren de izquierda a derecha
        if t > m[4]:
            for i in range(3):
                px = ((t - m[4]) * 500 + i * 700) % 2400 - 200
                s.append(f"<path d='M{px:.0f} 300 Q{px + 60:.0f} 600 {px:.0f} 880' fill='none' stroke='#e8fbff' stroke-width='22' stroke-linecap='round' opacity='0.6'/>")
    # neuronas (se encogen y dejan más espacio)
    for i, (x, y) in enumerate(CELULAS):
        s.append(neurona(x + 6 * math.sin(t + i), y + 5 * math.cos(t * 1.2 + i), 46 * (1 - 0.28 * encoge), t, i, brillo))
    # basurilla que se acumula y luego se la lleva el líquido
    acum = seg(t, m[1] + 0.3, m[1] + 2.5)
    for i, (x, y, r, f) in enumerate(BASURA):
        if f > acum:
            continue
        dx = 0.0; op = 1.0
        if t > m[3]:
            dx = (t - m[3]) * (380 + 200 * f)
            op = clamp(1 - (x + dx - 1500) / 400) if x + dx > 1500 else 1.0
        if op <= 0:
            continue
        xx = x + dx + 6 * math.sin(t * 2 + i); yy = y + 6 * math.cos(t * 1.7 + i)
        s.append(f"<path d='M{xx - r:.0f} {yy:.0f} Q{xx - r:.0f} {yy - r:.0f} {xx:.0f} {yy - r:.0f} Q{xx + r * 1.2:.0f} {yy - r * 0.6:.0f} {xx + r:.0f} {yy + r * 0.3:.0f} Q{xx:.0f} {yy + r * 1.1:.0f} {xx - r:.0f} {yy:.0f} Z' "
                 f"fill='#8a7a6a' stroke='{INK}' stroke-width='4' opacity='{op:.2f}'/>")
    # ratón dormido de los científicos (frase 2)
    rk = seg(t, m[2], m[2] + 0.5) * (1 - seg(t, m[3] + 0.5, m[3] + 1.0))
    if rk > 0:
        s.append(f"<g opacity='{rk:.2f}'><circle cx='420' cy='690' r='150' fill='#2b3a78' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<ellipse cx='420' cy='750' rx='120' ry='40' fill='#fdf3e0' stroke='{INK}' stroke-width='6'/>{raton(430, 700, 0.95, t)}"
                 + respiro(t, 470, 620) + "</g>")
    # flechas de "más espacio" (frase 2)
    ek = seg(t, m[2] + 1.5, m[2] + 2.2) * (1 - seg(t, m[3] - 0.2, m[3] + 0.3))
    if ek > 0:
        for (x1, y1), (x2, y2) in ((CELULAS[6], CELULAS[7]), (CELULAS[11], CELULAS[12])):
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            w = 30 + 30 * encoge
            s.append(f"<g opacity='{ek:.2f}'><path d='M{mx - w:.0f} {my:.0f} L{mx + w:.0f} {my:.0f}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                     f"<path d='M{mx - w:.0f} {my:.0f} L{mx + w:.0f} {my:.0f}' stroke='#fff' stroke-width='8' stroke-linecap='round'/>"
                     f"<path d='M{mx - w - 4:.0f} {my:.0f} l18 -16 M{mx - w - 4:.0f} {my:.0f} l18 16 M{mx + w + 4:.0f} {my:.0f} l-18 -16 M{mx + w + 4:.0f} {my:.0f} l-18 16' stroke='#fff' stroke-width='8' stroke-linecap='round'/></g>")
    # Lanita (diminuta) surfea el líquido
    lx = lerp(1500, 760, seg(t, m[1], m[1] + 2)) + (220 * math.sin((t - m[3]) * 0.7) if t > m[3] else 0)
    ly = (430 + 20 * math.sin(t * 2)) if t < m[3] else 590 + 18 * math.sin(t * 3)
    s.append(lanita(lx, ly, 0.6, t, ang=8 * math.sin(t * 2), guino=(m[5] + 1.0 < t < m[5] + 1.4)))
    s.append(destellos(960, 600, seg(t, m[5] + 0.3, m[5] + 2.0), 16, 520, "#ffffff"))
    s.append(destellos(960, 600, seg(t, m[5] + 0.9, m[5] + 2.6), 12, 380, "#fff6a8"))
    return "".join(s)


# ================= despedida =================
def nino_sentado(x, y, t, estira):
    a = lerp(20, 150, estira)
    s = [f"<g transform='translate({x:.0f},{y:.0f})'>"]
    for lado in (-1, 1):
        s.append(f"<g transform='translate({lado * 52},40) rotate({-lado * a:.0f})'><path d='M0 0 L0 90' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>"
                 f"<path d='M0 0 L0 90' stroke='#6aa8f0' stroke-width='20' stroke-linecap='round'/><circle cx='0' cy='96' r='15' fill='{SKIN}' stroke='{INK}' stroke-width='5'/></g>")
    s.append(f"<path d='M-70 170 Q-74 40 0 36 Q74 40 70 170 Z' fill='#6aa8f0' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(estrella4(-30, 90, 12, "#ffe066", 1) + estrella4(26, 120, 12, "#ffe066", 1))
    s.append(f"<g transform='rotate({4 * math.sin(t * 1.5):.1f})'><circle cx='-62' cy='-30' r='15' fill='{SKIN}' stroke='{INK}' stroke-width='6'/><circle cx='62' cy='-30' r='15' fill='{SKIN}' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='0' cy='-36' r='64' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M-66 -40 Q-72 -112 0 -114 Q72 -112 66 -40 Q56 -76 30 -80 Q12 -64 -8 -82 Q-38 -78 -66 -40 Z' fill='{PELO}' stroke='{INK}' stroke-width='7'/>"
             f"<circle cx='-24' cy='-34' r='10' fill='{INK}'/><circle cx='24' cy='-34' r='10' fill='{INK}'/><circle cx='-21' cy='-37' r='3' fill='#fff'/><circle cx='27' cy='-37' r='3' fill='#fff'/>"
             f"<circle cx='-40' cy='-14' r='10' fill='#ff9e9e' opacity='0.6'/><circle cx='40' cy='-14' r='10' fill='#ff9e9e' opacity='0.6'/>"
             f"<path d='M-20 -6 Q0 14 20 -6' fill='#7a2a2a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g></g>")
    return "".join(s)


def esc_final(t, dur, m):
    luz = seg(t, 0, 3.5)
    s = [fondo_cuarto(t, 7, luz, con_reloj=False), cama_fondo(t)]
    s.append(nino_sentado(800, 470, t, seg(t, 1.0, 2.5) * (1 - 0.3 * seg(t, m[1], m[1] + 1))))
    s.append(cama_frente(t, 0.3))
    s.append(despertador(1690, 660, 0.85, t, seg(t, 0.2, 0.4) * (1 - seg(t, 2.2, 2.6))))
    lx = lerp(1150, 520, seg(t, m[1] - 0.3, m[1] + 1.3)); ly = 480 + 18 * math.sin(t * 2)
    s.append(lanita(lx, ly, 0.85, t, ang=6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8)))
    k = m[2]
    ap = seg(t, k - 0.2, k + 0.6)
    pulsa = k + 2.4
    hecho = t > pulsa
    camp = seg(t, k + 3.6, k + 4.1)
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1240,330) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"{FUENTE}\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - k - 3.6) * 16) * math.exp(-max(0, t - k - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1600' cy='330' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1600, 330, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1600, 330, seg(t, k + 3.6, k + 5.2), 12, 190))
        if t < k + 5.0:
            cx = lerp(1900, 1220, seg(t, k + 0.4, pulsa - 0.2)); cy = lerp(900, 345, seg(t, k + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1615, seg(t, pulsa + 0.6, k + 3.5)); cy = lerp(cy, 350, seg(t, pulsa + 0.6, k + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (k + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1240, 330, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Qué le pasa a tu cuerpo cuando duermes?", "escena": esc_intro, "susc": 3,
     "frases": ["Esta noche, al dormirte, te quedarás paralizado… ¡y ni te enterarás!",
                "Y en la última parada, un secreto de tu cerebro te dejará con la boca abierta.",
                "Hoy viajamos por una noche entera con Lanita, una ovejita voladora.",
                "¡Suscríbete a Mundo Curioso cinco mil y allá vamos!"]},
    {"titulo": "1. Once días sin dormir", "escena": esc_randy, "tarjeta": "CAPÍTULO 1 · ONCE DÍAS SIN DORMIR",
     "frases": ["Antes de acostarnos, viajamos a mil novecientos sesenta y cuatro, a San Diego, en Estados Unidos.",
                "Allí, un chico de diecisiete años, Randy Gardner, se propuso un reto para la feria de ciencias: no dormir.",
                "Pasaban los días y las noches… y él seguía despierto.",
                "¡Aguantó once días seguidos! Doscientas sesenta y cuatro horas.",
                "Pero lo pasó mal: le costaba recordar las cosas y estaba cada vez más irritable.",
                "Cuando terminó, ¡durmió catorce horas seguidas!",
                "Hoy el libro Guinness ya no vigila este récord, porque no dormir es peligroso."],
     "grandes": {3: "11 DÍAS"}},
    {"titulo": "2. La sacudida al dormirte", "escena": esc_sacudida, "tarjeta": "CAPÍTULO 2 · LA SACUDIDA",
     "frases": ["Volvemos a hoy. Son las once de la noche, y Lanita entra por la ventana de una habitación.",
                "Un niño se acaba de meter en la cama y, poco a poco, se le cierran los ojos.",
                "De repente… ¡zas! Siente que se cae y da un respingo enorme.",
                "Es una sacudida hípnica: un tirón de los músculos justo cuando nos estamos quedando dormidos.",
                "Hasta siete de cada diez personas la notan alguna vez. Y tranquilo: no es peligrosa."],
     "grandes": {4: "7 DE CADA 10"}},
    {"titulo": "3. La nariz se va a dormir", "escena": esc_olfato, "tarjeta": "CAPÍTULO 3 · LA NARIZ SE DUERME",
     "frases": ["Ya es medianoche. El niño está profundamente dormido, y Lanita quiere hacer un experimento.",
                "En la Universidad Brown pusieron olores a gente dormida: menta… y otro olor muy desagradable.",
                "¿Y sabes qué pasó? Con la menta no se despertó nadie, y en el sueño más profundo, ni con el olor horrible.",
                "En cambio, con un pitido se despertaban casi siempre.",
                "Por eso no podemos fiarnos de la nariz para notar un incendio: hacen falta detectores de humo que pitan.",
                "Pero lo que pasa de madrugada es todavía más raro…"],
     "grandes": {2: "¡NADIE!"}},
    {"titulo": "4. Paralizados cada noche", "escena": esc_rem, "tarjeta": "CAPÍTULO 4 · PARALIZADOS",
     "frases": ["Son las tres de la madrugada. ¡Mira! Los ojos del niño se mueven rapidísimo bajo los párpados.",
                "Ha entrado en la fase REM, la de los sueños más vivos: su cerebro está casi tan activo como si estuviera despierto.",
                "En su sueño corre, salta y juega al fútbol…",
                "Pero su cuerpo no se mueve nada: los músculos de los brazos y las piernas se quedan paralizados.",
                "Es un truco del cerebro para que no hagamos de verdad lo que soñamos. ¡Imagínate chutando la pared!"],
     "grandes": {3: "¡PARALIZADO!"}},
    {"titulo": "5. El cerebro se lava por dentro", "escena": esc_cerebro, "tarjeta": "CAPÍTULO 5 · EL GRAN LAVADO",
     "frases": ["Y llegamos a la última parada: Lanita se encoge y entra… ¡en el cerebro del niño!",
                "Durante el día, al pensar, las neuronas van dejando restos, como basurilla.",
                "Unos científicos vieron en ratones que, al dormir, el espacio entre las células del cerebro crece un sesenta por ciento.",
                "Por ahí corre un líquido que arrastra la basura, ¡casi diez veces más que despiertos!",
                "Y en dos mil diecinueve vieron en personas dormidas olas de líquido que entraban y salían del cerebro.",
                "Sí: mientras duermes, tu cerebro se lava por dentro."],
     "grandes": {2: "+60 %", 5: "¡SE LAVA!"}, "extra": 1.0},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Suena el despertador, sale el sol, y el niño se levanta descansado y con el cerebro limpito.",
                "Y Lanita vuelve a casa… a contar ovejas, claro.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje… y que duermas bien!"],
     "extra": 1.5},
]
