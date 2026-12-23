"""Episodio "Viaje a las cuevas más increíbles del mundo" con Farolín, un farolillo explorador volador.

Datos (verificados el 23-12-2026):
- Sótano de las Golondrinas (San Luis Potosí, México): pozo a cielo abierto con 333 m de caída libre desde
  el lado más bajo de la boca (370 m desde el más alto); dentro cabría el edificio Chrysler de Nueva York
  (319 m). Viven en sus paredes vencejos de collar blanco y cotorras verdes: al amanecer salen volando en
  círculos concéntricos hasta la boca y al atardecer se lanzan en picado con las alas plegadas
  (Wikipedia «Cave of Swallows»; Atlas Obscura «Cave of Swallows»).
- Gusanos de luz de Waitomo (Nueva Zelanda): son larvas de una mosquita de los hongos (Arachnocampa
  luminosa) de 3-4 cm; cuelgan hasta 70 hilos pegajosos que en las cuevas llegan a medio metro, y su luz
  atrae a los insectos, que se quedan pegados (Te Ara, Enciclopedia de Nueva Zelanda «Glow-worms»;
  KQED Science 2016).
- Proteo u olm (Proteus anguinus): salamandra ciega y pálida de unos 30 cm que vive en cuevas inundadas de
  los Alpes Dináricos; en 1689 Valvasor contó que tras las lluvias salían de las cuevas «crías de dragón»;
  en un estudio (Balázs et al., Journal of Zoology 2020) uno se quedó en el mismo sitio 2.569 días (más de
  siete años); pueden pasar 10 años sin comer y vivir unos 100 años (Smithsonian Magazine 2020;
  Science News 2020).
- Cueva Bracken (Texas, EE. UU.): cada noche de marzo a octubre salen al anochecer unos 15-20 millones de
  murciélagos de cola libre mexicanos; la columna es tan densa que aparece en los radares meteorológicos
  como si fuera una tormenta (KUT/NWS New Braunfels 2017; National Geographic Kids).
- Cueva Movile (Mangalia, Rumanía): descubierta en 1986 durante unas obras; su aire tiene un 7-10 % de
  oxígeno (fuera, 21 %), mucho CO2 y sulfuro de hidrógeno; lleva aislada del exterior unos 5,5 millones de
  años; su cadena alimentaria se basa en bacterias que se alimentan de los gases (quimiosíntesis) y de sus
  57 especies de animales (arañas, escorpiones de agua, sanguijuelas, ciempiés…), 37 no existen en
  ningún otro lugar (Wikipedia «Movile Cave»; BBC Discover Wildlife «Movile Cave»).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-23-historia"
TITULO = "Viaje a las cuevas más increíbles del mundo"
VOZ = "em_alex"
VELOCIDAD = 0.97
MUSICA = 22

W, H = 1920, 1080
FUENTE = "Noto Sans CJK SC Black"
rng = np.random.default_rng(23)
LUCES = [(rng.uniform(0, W), rng.uniform(60, 300), rng.uniform(3, 7), rng.uniform(0, 6)) for _ in range(120)]
POLVO = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 4), rng.uniform(5, 18)) for _ in range(50)]
MURC = [(rng.uniform(0, 1), rng.uniform(0, 6.28), rng.uniform(0.6, 1.2), rng.uniform(-1, 1)) for _ in range(170)]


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


def farolin(x, y, s, t, luz=1.0, ang=0.0, guino=False, susto=0.0, llama=1.0, tos=0.0, burbuja=False):
    """Farolín: farolillo de minero volador con hélice, tejadito rojo, cristal que brilla y cara en el cristal."""
    parp = 0.12 if (t % 3.5) < 0.13 or guino else 1.0
    hel = abs(math.sin(t * 20))
    vidrio = mix("#6b5a48", "#ffe79a", luz)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if luz > 0.01:
        g.append("<defs><radialGradient id='haloF'><stop offset='0' stop-color='#fff3b0' stop-opacity='0.6'/>"
                 "<stop offset='0.5' stop-color='#ffd76a' stop-opacity='0.22'/><stop offset='1' stop-color='#ffd76a' stop-opacity='0'/></radialGradient></defs>"
                 f"<circle cx='0' cy='-20' r='{330 * (0.6 + 0.4 * llama):.0f}' fill='url(#haloF)' opacity='{luz:.2f}'/>")
    # hélice
    g.append(f"<rect x='-6' y='-212' width='12' height='60' rx='5' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='0' cy='-212' rx='{10 + 70 * hel:.0f}' ry='11' fill='#7fd0ff' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-212' r='10' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    # asa
    g.append(f"<path d='M-36 -138 Q0 -196 36 -138' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    g.append(f"<path d='M-36 -138 Q0 -196 36 -138' fill='none' stroke='#d8a640' stroke-width='7' stroke-linecap='round'/>")
    # tejadito
    g.append(f"<path d='M-74 -108 L-42 -152 L42 -152 L74 -108 Z' fill='#e0483a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-84' y='-118' width='168' height='24' rx='10' fill='#c8922f' stroke='{INK}' stroke-width='7'/>")
    # cristal (cara)
    g.append(f"<rect x='-68' y='-96' width='136' height='152' rx='26' fill='{vidrio}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-54' y='-84' width='20' height='60' rx='10' fill='#ffffff' opacity='0.45'/>")
    # llama al fondo del cristal
    fl = 26 * llama * (1 + 0.12 * math.sin(t * 13))
    if llama > 0.05:
        g.append(f"<path d='M0 {44 - fl * 1.6:.0f} Q{fl * 0.7:.0f} {44 - fl * 0.5:.0f} 0 44 Q{-fl * 0.7:.0f} {44 - fl * 0.5:.0f} 0 {44 - fl * 1.6:.0f} Z' "
                 f"fill='{mix('#9a6a3a', '#ff8a2a', luz)}' stroke='{INK}' stroke-width='4'/>"
                 f"<path d='M0 {44 - fl * 0.9:.0f} Q{fl * 0.35:.0f} {44 - fl * 0.3:.0f} 0 44 Q{-fl * 0.35:.0f} {44 - fl * 0.3:.0f} 0 {44 - fl * 0.9:.0f} Z' fill='#fff3a0'/>")
    # barrotes laterales
    for bx in (-80, 72):
        g.append(f"<rect x='{bx}' y='-94' width='8' height='148' rx='4' fill='#c8922f' stroke='{INK}' stroke-width='4'/>")
    # ojos
    r = 17 + 5 * susto
    for ex in (-27, 27):
        g.append(f"<g transform='translate({ex},-46) scale(1,{parp})'><circle r='{r:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='3' cy='1' r='{9 - 3 * susto:.1f}' fill='{INK}'/><circle cx='0' cy='-4' r='3.5' fill='#fff'/></g>")
    g.append("<circle cx='-46' cy='-14' r='9' fill='#ff8f7a' opacity='0.55'/><circle cx='46' cy='-14' r='9' fill='#ff8f7a' opacity='0.55'/>")
    if susto > 0.3:
        g.append(f"<ellipse cx='0' cy='-10' rx='11' ry='14' fill='{INK}'/>")
    elif tos > 0.3:
        g.append(f"<path d='M-16 -8 Q-8 -16 0 -8 Q8 0 16 -8' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-16 -14 Q0 2 16 -14' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # base
    g.append(f"<path d='M-80 54 L80 54 L66 92 L-66 92 Z' fill='#c8922f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-50' y='88' width='26' height='14' rx='6' fill='#8a5a24' stroke='{INK}' stroke-width='5'/>"
             f"<rect x='24' y='88' width='26' height='14' rx='6' fill='#8a5a24' stroke='{INK}' stroke-width='5'/>")
    if burbuja:
        g.append(f"<circle cx='0' cy='-50' r='190' fill='#cfefff' fill-opacity='0.16' stroke='#e8fbff' stroke-width='7' opacity='0.9'/>"
                 "<path d='M-130 -150 Q-80 -210 0 -225' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='0.7'/>")
    g.append("</g>")
    return "".join(g)


def murcielago(x, y, s, t, fase=0.0, col="#3a2c48", ojos=True):
    w = math.sin(t * 17 + fase)
    ala = (f"M-8 -4 Q-40 {-34 * w - 6:.0f} -78 {-16 * w - 4:.0f} L-66 {8 - 4 * w:.0f} L-54 0 L-44 {12 - 2 * w:.0f} L-30 2 L-18 12 Z")
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"
            f"<path d='{ala}' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='{ala}' transform='scale(-1,1)' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M-12 -14 L-16 -32 L-4 -20 L4 -20 L16 -32 L12 -14 Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='0' rx='15' ry='20' fill='{mix(col, '#ffffff', 0.15)}' stroke='{INK}' stroke-width='5'/>"
            + (f"<circle cx='-6' cy='-8' r='4' fill='#fff'/><circle cx='6' cy='-8' r='4' fill='#fff'/>"
               f"<circle cx='-6' cy='-8' r='2' fill='{INK}'/><circle cx='6' cy='-8' r='2' fill='{INK}'/>" if ojos else "")
            + "</g>")


def murci_lejos(x, y, s, t, fase, col="#1d1626"):
    w = math.sin(t * 18 + fase)
    return (f"<path d='M{x - 16 * s:.1f} {y - 8 * w * s:.1f} Q{x - 8 * s:.1f} {y - 6 * s:.1f} {x:.1f} {y:.1f} "
            f"Q{x + 8 * s:.1f} {y - 6 * s:.1f} {x + 16 * s:.1f} {y - 8 * w * s:.1f}' fill='none' stroke='{col}' "
            f"stroke-width='{4.5 * s:.1f}' stroke-linecap='round' stroke-linejoin='round'/>")


def estalactitas(xs, y0, col, alto=1.0, t=0.0):
    s = []
    for i, x in enumerate(xs):
        h = (60 + (i * 53) % 90) * alto
        w = 22 + (i * 17) % 18
        s.append(f"<path d='M{x - w} {y0 - 10} L{x + w} {y0 - 10} L{x + 3} {y0 + h:.0f} Q{x} {y0 + h + 8:.0f} {x - 3} {y0 + h:.0f} Z' "
                 f"fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        k = ((t * 0.4 + i * 0.37) % 1)
        if i % 3 == 0:
            s.append(f"<ellipse cx='{x}' cy='{y0 + h + 10 + k * 140:.0f}' rx='4' ry='7' fill='#bfe9ff' opacity='{0.8 * (1 - k):.2f}'/>")
    return "".join(s)


def estalagmitas(xs, base, col):
    s = []
    for i, x in enumerate(xs):
        h = 50 + (i * 41) % 80
        w = 26 + (i * 13) % 20
        s.append(f"<path d='M{x - w} {base + 10} L{x - 4} {base - h} Q{x} {base - h - 8} {x + 4} {base - h} L{x + w} {base + 10} Z' "
                 f"fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    return "".join(s)


def fondo_cueva(t, c1="#3a2c3e", c2="#1a1220", techo="#4a3848", suelo="#3d2f3a", oscuro=0.0):
    s = ["<defs><linearGradient id='cueva' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{mix(c1, '#050308', oscuro)}'/><stop offset='1' stop-color='{mix(c2, '#020103', oscuro)}'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#cueva)'/>"]
    # paredes de fondo (rocas)
    for i in range(7):
        x = i * 300 - 60
        s.append(f"<path d='M{x} 1080 Q{x + 40} {560 + (i * 73) % 160} {x + 160} {520 + (i * 51) % 140} Q{x + 290} {560 + (i * 37) % 120} {x + 330} 1080 Z' "
                 f"fill='{mix(mix(c1, '#000000', 0.25), '#030204', oscuro)}' opacity='0.7'/>")
    # techo
    techo_c = mix(techo, "#060408", oscuro)
    s.append(f"<path d='M0 0 L1920 0 L1920 170 Q1700 230 1500 190 Q1300 150 1100 210 Q900 260 700 200 Q480 140 300 205 Q140 250 0 190 Z' fill='{techo_c}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(estalactitas([120, 340, 560, 820, 1040, 1280, 1520, 1760], 205, techo_c, 1.0, t))
    return "".join(s)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def arbol_selva(x, base, s, t, col="#2f9a4a"):
    sw = 4 * math.sin(t * 1.2 + x)
    return (f"<g transform='translate({x},{base}) scale({s:.2f})'>"
            f"<path d='M-10 0 L-6 -120 L6 -120 L10 0 Z' fill='#7a4a2a' stroke='{INK}' stroke-width='6'/>"
            f"<g transform='rotate({sw:.1f} 0 -120)'>"
            f"<circle cx='-40' cy='-130' r='46' fill='{col}' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='40' cy='-135' r='44' fill='{col}' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='-170' r='52' fill='{mix(col, '#ffffff', 0.12)}' stroke='{INK}' stroke-width='6'/></g></g>")


# ================= capítulos =================
def paisaje(t, cielo_a="#ff9e6b", cielo_b="#ffe2a8", sol_y=330):
    s = ["<defs><linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{cielo_a}'/><stop offset='1' stop-color='{cielo_b}'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#cielo)'/>",
         f"<circle cx='1480' cy='{sol_y}' r='150' fill='#fff2b0' opacity='0.35'/>",
         f"<circle cx='1480' cy='{sol_y}' r='86' fill='#ffd84d' stroke='{INK}' stroke-width='{LW}'/>"]
    for i, (cx, cy, sc) in enumerate([(260, 200, 1.1), (900, 140, 0.9), (1650, 230, 0.8)]):
        dx = (t * 14 * (1 + i * 0.3)) % 2300
        s.append(f"<g transform='translate({(cx + dx) % 2300 - 300:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#fff7ee' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    s.append(f"<path d='M0 560 L260 360 L470 520 L700 330 L960 540 L1200 380 L1460 560 L1700 400 L1920 520 L1920 1080 L0 1080 Z' fill='#8e7aa8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M600 400 L700 330 L780 390 L740 380 L700 400 L660 385 Z M1120 430 L1200 380 L1270 430 L1230 420 L1200 435 L1170 425 Z' fill='#fff'/>")
    # colina con la boca de la cueva
    s.append(f"<path d='M0 760 Q300 600 700 640 Q1000 520 1350 560 Q1650 600 1920 700 L1920 1080 L0 1080 Z' fill='#5fae4e' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M1010 720 Q1020 590 1160 580 Q1300 590 1310 720 Q1240 700 1160 710 Q1080 700 1010 720 Z' fill='#1a1020' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M980 730 Q1000 700 1040 715 L1290 715 Q1330 705 1345 735 Q1160 760 980 730 Z' fill='#8a7a6a' stroke='{INK}' stroke-width='6'/>")
    for x, b, sc in [(120, 820, 1.0), (330, 760, 0.85), (560, 720, 0.8), (1500, 690, 0.8), (1720, 740, 0.95)]:
        s.append(arbol_selva(x, b, sc, t))
    s.append(f"<path d='M0 900 Q480 860 960 890 T1920 880 L1920 1080 L0 1080 Z' fill='#4a9a3e'/>")
    return "".join(s)


def esc_intro(t, dur, m):
    s = [paisaje(t)]
    # ojos que brillan dentro de la cueva (frase 0)
    for i, (ex, ey, f) in enumerate([(1110, 650, 0.0), (1200, 630, 1.3), (1250, 680, 2.1)]):
        a = seg(t, i * 0.3, 0.3 + i * 0.3) * (1 - seg(t, m[2], m[2] + 0.6))
        cerr = 0.15 if ((t + f) % 2.7) < 0.15 else 1
        if a > 0:
            s.append(f"<g opacity='{a:.2f}' transform='translate({ex},{ey}) scale(1,{cerr})'>"
                     f"<ellipse cx='-12' cy='0' rx='8' ry='6' fill='#e8ff7a'/><ellipse cx='12' cy='0' rx='8' ry='6' fill='#e8ff7a'/></g>")
    # murciélagos que salen
    for i in range(6):
        k = ((t * 0.22 + i / 6) % 1)
        bx = 1160 + math.sin(k * 7 + i) * 120 + k * 300 * (1 if i % 2 else -1)
        by = 660 - k * 520
        s.append(murcielago(bx, by, 0.55 + 0.4 * k, t, i * 1.3))
    # Farolín llega volando y al final entra en la cueva
    entra = seg(t, 0, 2.4)
    baja = seg(t, m[3] + 0.8, dur - 0.2)
    x = lerp(330, 640, entra) + lerp(0, 520, baja)
    y = 480 + 22 * math.sin(t * 2.2) + lerp(0, 170, baja)
    sc = lerp(1.0, 0.25, baja)
    for i in range(5):
        k = ((t * 1.4 + i / 5) % 1)
        s.append(f"<circle cx='{x - 120 - k * 200:.0f}' cy='{y - 40 + 30 * math.sin(i * 2 + t * 3):.0f}' r='{9 * (1 - k) + 2:.0f}' fill='#fff3a0' opacity='{(1 - k) * (1 - baja):.2f}'/>")
    s.append(farolin(x, y, sc, t, luz=0.8, ang=8 * math.sin(t * 1.7) + 10 * baja, guino=(m[2] + 1.2 < t < m[2] + 1.6),
                     susto=seg(t, 0.4, 1.0) * (1 - seg(t, 3.0, 3.6))))
    s.append(destellos(1160, 640, seg(t, m[1] + 0.2, m[1] + 1.8), 10, 200))
    return "".join(s)


def ave(x, y, s, t, tipo, picado=False, fase=0.0):
    """Vencejo (oscuro con collar blanco) o cotorra verde. picado = alas plegadas cayendo."""
    if tipo == 0:
        cuerpo, alac = "#3b3540", "#2a2530"
    else:
        cuerpo, alac = "#4cc35a", "#2f9a44"
    if picado:
        return (f"<g transform='translate({x:.1f},{y:.1f}) rotate(90) scale({s:.2f})'>"
                f"<path d='M-40 0 Q0 -18 34 -4 L48 0 L34 6 Q0 18 -40 0 Z' fill='{cuerpo}' stroke='{INK}' stroke-width='5'/>"
                f"<path d='M-30 -2 L-58 -12 L-50 0 L-58 12 Z' fill='{alac}' stroke='{INK}' stroke-width='4'/>"
                + (f"<path d='M20 -8 Q26 0 20 8' fill='none' stroke='#fff' stroke-width='5'/>" if tipo == 0 else "")
                + "</g>")
    w = math.sin(t * 15 + fase)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.2f})'>"
            f"<path d='M-6 0 Q-30 {-30 * w:.0f} -64 {-20 * w - 6:.0f} Q-34 {6:.0f} -6 8 Z' fill='{alac}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M6 0 Q30 {-30 * w:.0f} 64 {-20 * w - 6:.0f} Q34 6 6 8 Z' fill='{alac}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='2' rx='12' ry='22' fill='{cuerpo}' stroke='{INK}' stroke-width='5'/>"
            + (f"<path d='M-9 -8 Q0 -2 9 -8' fill='none' stroke='#fff' stroke-width='5'/>" if tipo == 0 else
               f"<path d='M-4 -20 L0 -28 L4 -20 Z' fill='#ffb23f' stroke='{INK}' stroke-width='3'/>")
            + "</g>")


def chrysler(x, base, alto, k):
    """Rascacielos de estilo art déco (corona escalonada con arcos y aguja), crece desde la base."""
    if k <= 0:
        return ""
    s = [f"<g transform='translate({x},{base}) scale(1,{k:.3f})'>"]
    w = 70
    s.append(f"<rect x='{-w}' y='{-alto * 0.62:.0f}' width='{2 * w}' height='{alto * 0.62:.0f}' fill='#b9c2cc' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='{-w - 30}' y='{-alto * 0.3:.0f}' width='{2 * w + 60}' height='{alto * 0.3:.0f}' fill='#a6b0bb' stroke='{INK}' stroke-width='6'/>")
    for i in range(10):
        yy = -alto * 0.6 + i * alto * 0.055
        s.append(f"<line x1='{-w + 14}' y1='{yy:.0f}' x2='{w - 14}' y2='{yy:.0f}' stroke='#6c7783' stroke-width='5' stroke-dasharray='10 8'/>")
    # corona: arcos escalonados
    y0 = -alto * 0.62
    for j, (rw, rh) in enumerate([(66, 60), (50, 54), (36, 48), (22, 40)]):
        yb = y0 - j * 42
        s.append(f"<path d='M{-rw} {yb:.0f} L{-rw} {yb - rh * 0.4:.0f} Q0 {yb - rh * 1.4:.0f} {rw} {yb - rh * 0.4:.0f} L{rw} {yb:.0f} Z' fill='#dfe6ee' stroke='{INK}' stroke-width='5'/>")
        for q in (-0.5, 0, 0.5):
            s.append(f"<path d='M{q * rw - 5:.0f} {yb - rh * 0.25:.0f} L{q * rw:.0f} {yb - rh * 0.6:.0f} L{q * rw + 5:.0f} {yb - rh * 0.25:.0f} Z' fill='#3e4a58'/>")
    s.append(f"<path d='M-6 {y0 - 4 * 42 - 6:.0f} L0 {-alto:.0f} L6 {y0 - 4 * 42 - 6:.0f} Z' fill='#dfe6ee' stroke='{INK}' stroke-width='5'/>")
    s.append("</g>")
    return "".join(s)


def esc_sotano(t, dur, m):
    top, fondo = 250, 900
    bx0, bx1 = 780, 1240
    s = ["<defs><linearGradient id='cieloS' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#7fd3ff'/><stop offset='1' stop-color='#dff5ff'/></linearGradient>"
         "<linearGradient id='pozo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#6a5a4c'/><stop offset='0.5' stop-color='#3b2e2a'/><stop offset='1' stop-color='#1e1614'/></linearGradient>"
         "<linearGradient id='luzP' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff8d0' stop-opacity='0.5'/><stop offset='1' stop-color='#fff8d0' stop-opacity='0'/></linearGradient></defs>",
         f"<rect width='{W}' height='{top + 40}' fill='url(#cieloS)'/>"]
    # roca en sección (estratos)
    s.append(f"<rect y='{top}' width='{W}' height='{H - top}' fill='#a5744a'/>")
    for i, c in enumerate(["#b8855a", "#99683f", "#b07b4f", "#8f5f39", "#a8764b"]):
        y = top + 60 + i * 140
        s.append(f"<path d='M0 {y} Q480 {y - 30 + i * 8} 960 {y + 10} T1920 {y - 10} L1920 {y + 70} Q1440 {y + 90} 960 {y + 60} T0 {y + 70} Z' fill='{c}'/>")
    # pozo
    pared_i = f"M{bx0} {top} Q{bx0 - 40} 420 {bx0 - 20} 560 Q{bx0 - 60} 720 {bx0 - 90} {fondo}"
    pared_d = f"L{bx1 + 90} {fondo} Q{bx1 + 50} 720 {bx1 + 30} 560 Q{bx1 + 50} 400 {bx1} {top} Z"
    s.append(f"<path d='{pared_i} {pared_d}' fill='url(#pozo)' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M{bx0 + 20} {top} L{bx1 - 20} {top} L{bx1 - 60} {fondo - 100} L{bx0 + 60} {fondo - 100} Z' fill='url(#luzP)' opacity='{0.6 + 0.15 * math.sin(t):.2f}'/>")
    # fondo del pozo: montículo con plantas
    s.append(f"<path d='M{bx0 - 90} {fondo} Q{(bx0 + bx1) / 2} {fondo - 70} {bx1 + 90} {fondo} L{bx1 + 90} {fondo + 20} L{bx0 - 90} {fondo + 20} Z' fill='#5c7a3a' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect y='{fondo + 15}' width='{W}' height='{H - fondo}' fill='#8f5f39'/>")
    # superficie de selva
    s.append(f"<path d='M0 {top} L{bx0} {top} L{bx0} {top + 24} L0 {top + 24} Z M{bx1} {top} L{W} {top} L{W} {top + 24} L{bx1} {top + 24} Z' fill='#4e9a3c' stroke='{INK}' stroke-width='6'/>")
    for x, sc in [(110, 0.8), (300, 0.95), (520, 0.8), (690, 0.7), (1330, 0.75), (1520, 0.95), (1760, 0.85)]:
        s.append(arbol_selva(x, top + 6, sc, t))
    # rascacielos dentro (frase 2)
    kc = seg(t, m[2] - 0.1, m[2] + 1.6) * (1 - seg(t, m[3] - 0.2, m[3] + 0.5))
    alto = (fondo - 40 - top) * 319 / 333
    s.append(f"<g opacity='{min(1, kc * 3):.2f}'>{chrysler((bx0 + bx1) / 2 + 40, fondo - 40, alto, ease(kc))}</g>")
    # medida (frase 1)
    km = seg(t, m[1] + 0.2, m[1] + 2.4)
    op = seg(t, m[1], m[1] + 0.4) * (1 - seg(t, m[2] + 3.5, m[2] + 4.2))
    if op > 0:
        mx = bx1 + 170
        y2 = lerp(top + 10, fondo - 30, km)
        s.append(f"<g opacity='{op:.2f}'><line x1='{mx}' y1='{top + 10}' x2='{mx}' y2='{y2:.0f}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<line x1='{mx}' y1='{top + 10}' x2='{mx}' y2='{y2:.0f}' stroke='#ffd23f' stroke-width='8' stroke-linecap='round'/>"
                 f"<path d='M{mx - 26} {top + 34} L{mx} {top + 4} L{mx + 26} {top + 34}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
                 + (f"<path d='M{mx - 26} {y2 - 24:.0f} L{mx} {y2 + 6:.0f} L{mx + 26} {y2 - 24:.0f}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>" if km > 0.95 else "")
                 + "</g>")
    # aves en espiral (frase 3) y en picado (frase 4)
    esp = seg(t, m[3] - 0.2, m[3] + 0.8) * (1 - seg(t, m[4] - 0.3, m[4] + 0.2))
    if esp > 0:
        for i in range(16):
            k = ((t - m[3]) * 0.14 + i / 16) % 1
            ang = (t - m[3]) * 2.4 + i * 1.9
            cx = (bx0 + bx1) / 2 + math.cos(ang) * lerp(150, 230, k)
            cy = lerp(fondo - 80, top - 120, k)
            s.append(f"<g opacity='{esp * min(1, (1 - k) * 4):.2f}'>{ave(cx, cy, 0.7 + 0.2 * math.sin(ang), t, i % 2, fase=i)}</g>")
    pic = seg(t, m[4] - 0.1, m[4] + 0.5)
    if pic > 0:
        for i in range(12):
            k = ((t - m[4]) * 0.45 + i / 12) % 1
            px = bx0 + 70 + (i * 97) % (bx1 - bx0 - 140)
            py = lerp(-60, fondo - 120, k)
            if k > 0.85:
                continue
            s.append(f"<g opacity='{pic:.2f}'>{ave(px, py, 0.8, t, i % 2, picado=True)}</g>")
            s.append(f"<line x1='{px:.0f}' y1='{py - 140:.0f}' x2='{px:.0f}' y2='{py - 60:.0f}' stroke='#ffffff' stroke-width='5' opacity='{0.5 * pic:.2f}' stroke-linecap='round'/>")
    # Farolín: se asoma al borde y luego baja flotando por el pozo
    cae = seg(t, m[1] + 0.2, m[1] + 2.6)
    lado = seg(t, m[2] - 0.4, m[2] + 1.2)
    fx = lerp(lerp(380, 560, seg(t, 0.2, 2.5)), 880, cae) - lerp(0, 0, lado)
    fy = lerp(top - 100, 690, cae) + 12 * math.sin(t * 2) - lerp(0, 140, seg(t, m[3], m[3] + 2))
    fx = lerp(fx, 650, seg(t, m[3], m[3] + 2))
    s.append(farolin(fx, fy, 0.62, t, luz=0.7 if cae > 0 else 0.3, ang=6 * math.sin(t * 1.8),
                     susto=seg(t, m[1] - 0.1, m[1] + 0.4) * (1 - seg(t, m[1] + 2.4, m[1] + 3.0)) + 0.8 * seg(t, m[4] + 0.2, m[4] + 0.6) * (1 - seg(t, m[4] + 2.5, m[4] + 3))))
    s.append(destellos((bx0 + bx1) / 2 + 40, top + 160, seg(t, m[2] + 1.4, m[2] + 3.0), 12, 260))
    return "".join(s)


def larva(x, y, s, t, brillo=1.0):
    """Gusano de luz: larva pálida y alargada en su tubito de seda, con la cola que brilla azul verdoso."""
    on = 0.85 + 0.15 * math.sin(t * 2.3)
    seg_ = "".join(f"<path d='M{-150 + i * 34} -18 Q{-144 + i * 34} 0 {-150 + i * 34} 18' fill='none' stroke='#c9c0a8' stroke-width='4'/>" for i in range(9))
    parp = 0.15 if (t % 3.9) < 0.14 else 1
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"
            f"<circle cx='-190' cy='4' r='130' fill='#7dfcff' opacity='{0.25 * brillo * on:.2f}'/>"
            f"<circle cx='-190' cy='4' r='60' fill='#b8fff6' opacity='{0.4 * brillo * on:.2f}'/>"
            f"<path d='M-260 -36 Q0 -60 230 -34 L230 36 Q0 56 -260 36 Z' fill='#e8f4ff' fill-opacity='0.35' stroke='#ffffff' stroke-width='4' opacity='0.8'/>"
            f"<path d='M-230 0 Q-210 -26 -150 -24 L150 -20 Q200 -18 200 0 Q200 18 150 20 L-150 24 Q-210 26 -230 0 Z' fill='#efe7cf' stroke='{INK}' stroke-width='7'/>"
            f"{seg_}"
            f"<ellipse cx='-212' cy='0' rx='26' ry='20' fill='{mix('#d8d0b8', '#c6fff8', brillo)}' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='186' cy='0' r='22' fill='#5a4a3a' stroke='{INK}' stroke-width='5'/>"
            f"<g transform='translate(190,-4) scale(1,{parp})'><circle r='6' fill='#fff'/><circle cx='1' r='3' fill='{INK}'/></g>"
            "</g>")


def hilo(x, y0, largo, t, i, brillo=1.0):
    sw = 6 * math.sin(t * 0.9 + i)
    gotas = "".join(f"<circle cx='{x + sw * (j * 34 / max(1, largo)):.1f}' cy='{y0 + j * 34:.0f}' r='{5 + (j % 2):.0f}' fill='#e8ffff' "
                    f"stroke='#7dfcff' stroke-width='2' opacity='{0.55 + 0.4 * brillo:.2f}'/>" for j in range(1, int(largo / 34) + 1))
    return (f"<path d='M{x} {y0} Q{x + sw / 2:.1f} {y0 + largo / 2:.0f} {x + sw:.1f} {y0 + largo:.0f}' fill='none' stroke='#e8ffff' stroke-width='3' opacity='0.8'/>"
            + gotas)


def mosquita(x, y, s, t, atrapada=0.0):
    w = math.sin(t * 40) * (1 - atrapada)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.2f}) rotate({20 * atrapada * math.sin(t * 12):.1f})'>"
            f"<ellipse cx='-14' cy='-22' rx='26' ry='{12 + 6 * w:.0f}' transform='rotate(-30 -14 -22)' fill='#dff6ff' fill-opacity='0.7' stroke='{INK}' stroke-width='4'/>"
            f"<ellipse cx='14' cy='-22' rx='26' ry='{12 - 6 * w:.0f}' transform='rotate(30 14 -22)' fill='#dff6ff' fill-opacity='0.7' stroke='{INK}' stroke-width='4'/>"
            f"<ellipse cx='0' cy='0' rx='12' ry='24' fill='#5a4a5a' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='0' cy='-28' r='11' fill='#5a4a5a' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-10 6 l-22 12 M10 6 l22 12 M-10 14 l-18 20 M10 14 l18 20' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='-5' cy='-30' r='3' fill='#fff'/><circle cx='5' cy='-30' r='3' fill='#fff'/></g>")


def esc_gusanos(t, dur, m):
    apaga = seg(t, m[0] + 2.4, m[0] + 3.2)
    cerca = seg(t, m[1] - 0.2, m[1] + 0.8)
    s = []
    if cerca < 1:
        g = [fondo_cueva(t, "#2a2a44", "#101626", "#3a3650", "#2a2638", oscuro=0.5 * apaga)]
        # luces en el techo y su reflejo
        for x, y, r, f in LUCES:
            yy = 80 + (y - 60) * 1.15 + 40 * math.sin(x / 260)
            a = apaga * (0.6 + 0.4 * math.sin(t * 2 + f))
            if a > 0.02:
                g.append(f"<circle cx='{x:.0f}' cy='{yy:.0f}' r='{r * 2.6:.1f}' fill='#7dfcff' opacity='{0.18 * a:.2f}'/>"
                         f"<circle cx='{x:.0f}' cy='{yy:.0f}' r='{r * 0.8:.1f}' fill='#d9fffb' opacity='{a:.2f}'/>")
                if x % 3 < 1:
                    g.append(f"<line x1='{x:.0f}' y1='{yy:.0f}' x2='{x:.0f}' y2='{yy + 40 + (f * 13) % 70:.0f}' stroke='#cffff8' stroke-width='2' opacity='{0.35 * a:.2f}'/>")
        # río
        g.append(f"<path d='M0 760 Q480 740 960 760 T1920 755 L1920 1080 L0 1080 Z' fill='{mix('#1f4d6e', '#081826', apaga)}' stroke='{INK}' stroke-width='{LW}'/>")
        for x, y, r, f in LUCES[::3]:
            a = apaga * (0.5 + 0.4 * math.sin(t * 2 + f))
            g.append(f"<ellipse cx='{x + 6 * math.sin(t + f):.0f}' cy='{800 + (y - 60) * 0.9:.0f}' rx='{r * 1.6:.1f}' ry='{r * 0.5:.1f}' fill='#7dfcff' opacity='{0.5 * a:.2f}'/>")
        for i in range(7):
            ox = (i * 290 + t * 30) % 2100 - 100
            g.append(f"<path d='M{ox:.0f} {800 + (i * 47) % 200} q30 -10 60 0' fill='none' stroke='#9fd8ff' stroke-width='5' opacity='{0.5 * (1 - apaga) + 0.15:.2f}' stroke-linecap='round'/>")
        # barca con Farolín
        bx = lerp(300, 760, seg(t, 0, 3.0)) + 20 * math.sin(t * 0.7)
        by = 770 + 6 * math.sin(t * 1.6)
        g.append(farolin(bx, by - 120, 0.62, t, luz=1 - apaga, susto=0.7 * seg(t, m[0] + 3.4, m[0] + 4) * (1 - cerca)))
        g.append(f"<path d='M{bx - 140:.0f} {by - 50:.0f} L{bx + 140:.0f} {by - 50:.0f} Q{bx + 120:.0f} {by + 20:.0f} {bx:.0f} {by + 24:.0f} Q{bx - 120:.0f} {by + 20:.0f} {bx - 140:.0f} {by - 50:.0f} Z' "
                 f"fill='{mix('#b5763e', '#4a3a30', apaga * 0.7)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        g.append(f"<path d='M{bx - 120:.0f} {by - 30:.0f} L{bx + 120:.0f} {by - 30:.0f}' stroke='{mix('#8a5426', '#33281f', apaga * 0.7)}' stroke-width='8'/>")
        s.append(f"<g opacity='{1 - cerca:.2f}'>{''.join(g)}</g>")
    if cerca > 0:
        g = [f"<rect width='{W}' height='{H}' fill='#081422'/>"]
        g.append(f"<path d='M0 0 L1920 0 L1920 390 Q1600 430 1300 400 Q1000 380 700 410 Q400 440 0 390 Z' fill='#262236' stroke='{INK}' stroke-width='{LW}'/>")
        for x in (90, 260, 1700, 1850):
            g.append(f"<circle cx='{x}' cy='{420 + (x % 7) * 6}' r='10' fill='#d9fffb' opacity='{0.7 + 0.3 * math.sin(t * 2 + x):.2f}'/>"
                     f"<circle cx='{x}' cy='{420 + (x % 7) * 6}' r='30' fill='#7dfcff' opacity='0.2'/>")
        # hilos que se alargan (frase 2)
        kl = seg(t, m[2], m[2] + 2.5)
        tirar = seg(t, m[3] + 2.6, m[3] + 4.6)
        for i, hx in enumerate(range(720, 1460, 62)):
            largo = (80 + 40 * ((i * 7) % 4)) + kl * (190 + 30 * ((i * 5) % 3))
            if i == 8:
                largo = largo * (1 - 0.55 * tirar)
            g.append(hilo(hx, 410, largo, t, i))
        g.append(larva(1060, 408, 1.35, t))
        # mosquita atraída por la luz (frase 3)
        vuela = seg(t, m[3] - 0.2, m[3] + 2.2)
        pegada = 1.0 if t > m[3] + 2.2 else 0.0
        if t > m[3] - 0.4:
            hx8 = 720 + 8 * 62
            largo8 = (80 + 40 * ((8 * 7) % 4)) + kl * (190 + 30 * ((8 * 5) % 3))
            ty = 410 + largo8 * (1 - 0.55 * tirar) - 10
            mx = lerp(1900, hx8 + 6, vuela) + (1 - vuela) * 30 * math.sin(t * 5)
            my = lerp(760, ty, vuela) + (1 - vuela) * 40 * math.sin(t * 3)
            if pegada:
                mx, my = hx8 + 6, ty
            g.append(mosquita(mx, my, 1.1, t, pegada))
            if pegada:
                g.append(destellos(mx, my, seg(t, m[3] + 2.2, m[3] + 3.4), 8, 110, "#bffcff"))
        # Farolín mira con la luz bajita
        g.append(farolin(430, 640 + 14 * math.sin(t * 1.3), 0.7, t, luz=0.12, llama=0.4,
                         susto=0.8 * seg(t, m[3] + 2.1, m[3] + 2.5) * (1 - seg(t, m[3] + 4.0, m[3] + 4.6))))
        s.append(f"<g opacity='{cerca:.2f}'>{''.join(g)}</g>")
    return "".join(s)


def proteo(x, y, s, t, nada=1.0, ang=0.0):
    """Proteo: salamandra pálida rosada, alargada, cabeza plana, branquias rojas en penacho, patitas finas, sin ojos."""
    o = nada
    p = lambda i: 14 * o * math.sin(t * 5 - i * 0.9)
    pts = [(-260 + i * 52, p(i)) for i in range(11)]
    sup = " ".join(f"L{px:.0f} {py - 26 + abs(i - 6) * 1.5:.0f}" for i, (px, py) in enumerate(pts))
    inf = " ".join(f"L{px:.0f} {py + 26 - abs(i - 6) * 1.5:.0f}" for i, (px, py) in reversed(list(enumerate(pts))))
    piel = "#f3c4c0"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    # patas
    for lx, fase, dedos in ((150, 0, 3), (-110, 1.6, 2)):
        a = 18 * o * math.sin(t * 5 + fase)
        for lado in (-1, 1):
            g.append(f"<g transform='translate({lx},{18 * lado}) rotate({(40 + a) * lado:.1f})'>"
                     f"<path d='M0 0 L0 {44 * lado}' stroke='{INK}' stroke-width='13' stroke-linecap='round'/>"
                     f"<path d='M0 0 L0 {44 * lado}' stroke='{piel}' stroke-width='6' stroke-linecap='round'/>"
                     + "".join(f"<path d='M0 {44 * lado} l{(d - (dedos - 1) / 2) * 9:.0f} {12 * lado}' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>" for d in range(dedos))
                     + "</g>")
    # cola con aleta
    tx, ty = pts[0]
    g.append(f"<path d='M{tx + 30:.0f} {ty - 22:.0f} Q-330 {ty - 30 + p(-1):.0f} -380 {p(-2):.0f} Q-330 {ty + 30 + p(-1):.0f} {tx + 30:.0f} {ty + 22:.0f} Z' fill='#f7d3cf' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<path d='M{pts[0][0]:.0f} {pts[0][1]:.0f} {sup} Q330 {pts[-1][1] - 22:.0f} 345 {pts[-1][1]:.0f} Q330 {pts[-1][1] + 22:.0f} {pts[-1][0]:.0f} {pts[-1][1] + 24:.0f} {inf} Z' fill='{piel}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    hx, hy = pts[-1]
    # branquias en penacho
    for j, (bdx, bdy) in enumerate(((-6, -40), (8, -46), (22, -40))):
        sw = 6 * math.sin(t * 3 + j)
        for lado in (-1, 1):
            g.append(f"<path d='M{hx + bdx:.0f} {hy + 18 * lado:.0f} q{-8 + sw:.0f} {bdy * lado * 0.5:.0f} {-18 + sw:.0f} {bdy * lado:.0f}' fill='none' stroke='{INK}' stroke-width='13' stroke-linecap='round'/>"
                     f"<path d='M{hx + bdx:.0f} {hy + 18 * lado:.0f} q{-8 + sw:.0f} {bdy * lado * 0.5:.0f} {-18 + sw:.0f} {bdy * lado:.0f}' fill='none' stroke='#ff4d5a' stroke-width='7' stroke-linecap='round'/>")
    # puntitos donde estarían los ojos (bajo la piel) y boca
    g.append(f"<circle cx='{hx + 40:.0f}' cy='{hy - 8:.0f}' r='4' fill='#d99a96'/><circle cx='{hx + 40:.0f}' cy='{hy + 8:.0f}' r='4' fill='#d99a96'/>")
    g.append(f"<path d='M{hx + 72:.0f} {hy - 4:.0f} Q{hx + 84:.0f} {hy:.0f} {hx + 72:.0f} {hy + 4:.0f}' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def dragoncito(x, y, s, op):
    """Ilustración antigua (sepia) de una cría de dragón: la leyenda de 1689."""
    if op <= 0:
        return ""
    L = "#6a4a2a"
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<rect x='-230' y='-150' width='460' height='300' rx='18' fill='#f3e2b8' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-210' y='-130' width='420' height='260' rx='10' fill='none' stroke='#c9a46a' stroke-width='5'/>"
            # cola enroscada
            f"<path d='M-60 40 Q-150 60 -160 0 Q-165 -40 -125 -40 Q-95 -38 -105 -10' fill='none' stroke='{L}' stroke-width='12' stroke-linecap='round'/>"
            f"<path d='M-105 -10 l-14 -4 l10 -12 Z' fill='{L}'/>"
            # patas
            f"<path d='M-30 55 l-8 50 l-16 4 M50 50 l8 52 l16 4' fill='none' stroke='{L}' stroke-width='11' stroke-linecap='round' stroke-linejoin='round'/>"
            # cuerpo
            f"<ellipse cx='10' cy='30' rx='90' ry='48' fill='#e3c48c' stroke='{L}' stroke-width='7'/>"
            # ala
            f"<path d='M-10 -5 Q-40 -110 40 -120 L30 -80 L70 -95 L58 -55 L95 -60 Q60 -10 -10 -5 Z' fill='#d9b77e' stroke='{L}' stroke-width='7' stroke-linejoin='round'/>"
            # cuello y cabeza
            f"<path d='M80 10 Q120 -30 130 -60' fill='none' stroke='{L}' stroke-width='34' stroke-linecap='round'/>"
            f"<path d='M80 10 Q120 -30 130 -60' fill='none' stroke='#e3c48c' stroke-width='20' stroke-linecap='round'/>"
            f"<ellipse cx='150' cy='-72' rx='42' ry='28' fill='#e3c48c' stroke='{L}' stroke-width='7'/>"
            f"<path d='M128 -96 l-10 -30 l20 20 M150 -98 l4 -30 l10 26' fill='#e3c48c' stroke='{L}' stroke-width='6' stroke-linejoin='round'/>"
            f"<circle cx='160' cy='-78' r='6' fill='{L}'/>"
            f"<path d='M176 -60 Q186 -62 190 -70' fill='none' stroke='{L}' stroke-width='5' stroke-linecap='round'/>"
            f"<path d='M-20 30 q10 -10 20 0 q10 -10 20 0 q10 -10 20 0' fill='none' stroke='{L}' stroke-width='4'/></g>")


def reloj_rapido(cx, cy, t, k):
    if k <= 0:
        return ""
    ang = (t * 900) % 360
    s = 0.6 + 0.4 * ease(min(1, k * 2))
    hojas = "".join(f"<g transform='translate({-150 - ((t * 1.6 + i / 4) % 1) * 120:.0f},{-60 - ((t * 1.6 + i / 4) % 1) * 160:.0f}) rotate({((t * 1.6 + i / 4) % 1) * 90 - 20:.0f})' opacity='{1 - ((t * 1.6 + i / 4) % 1):.2f}'>"
                    f"<rect x='-30' y='-36' width='60' height='72' rx='6' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                    f"<rect x='-30' y='-36' width='60' height='18' fill='#e8382f' stroke='{INK}' stroke-width='5'/></g>" for i in range(4))
    return (f"<g transform='translate({cx},{cy}) scale({s:.2f})' opacity='{min(1, k * 3):.2f}'>{hojas}"
            f"<circle r='96' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<line x1='0' y1='-74' x2='0' y2='-60' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(0, 360, 30))
            + f"<line x1='0' y1='0' x2='0' y2='-64' stroke='#e8382f' stroke-width='8' stroke-linecap='round' transform='rotate({ang:.0f})'/>"
            f"<line x1='0' y1='0' x2='0' y2='-40' stroke='{INK}' stroke-width='9' stroke-linecap='round' transform='rotate({ang / 12:.0f})'/>"
            f"<circle r='10' fill='{INK}'/></g>")


def esc_proteo(t, dur, m):
    s = ["<defs><linearGradient id='aguaP' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#1f7f8c'/><stop offset='1' stop-color='#0a2f3a'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#aguaP)'/>"]
    # arcos de roca al fondo
    for i in range(5):
        x = i * 430 - 80
        s.append(f"<path d='M{x} 1080 L{x} 520 Q{x + 200} {300 + (i % 2) * 60} {x + 400} 520 L{x + 400} 1080 Z' fill='none' stroke='#0d4450' stroke-width='60' opacity='0.6'/>")
    s.append(f"<path d='M0 0 L1920 0 L1920 150 Q1600 210 1300 170 Q1000 130 700 190 Q400 240 0 170 Z' fill='#2a4a52' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(estalactitas([150, 420, 690, 980, 1250, 1540, 1800], 190, "#2a4a52", 0.9, t))
    # rayos de luz y partículas
    for x, y, r, v in POLVO:
        yy = (y - t * v) % H
        s.append(f"<circle cx='{x + 10 * math.sin(t * 0.6 + x):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#d8fff8' opacity='0.3'/>")
    # suelo de grava
    s.append(f"<path d='M0 850 Q300 820 640 845 T1280 835 T1920 850 L1920 1080 L0 1080 Z' fill='#5d6a5e' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(26):
        gx = (i * 151) % 1920; gy = 880 + (i * 37) % 120
        s.append(f"<ellipse cx='{gx}' cy='{gy}' rx='{14 + i % 4 * 5}' ry='{9 + i % 3 * 3}' fill='{['#7a8578', '#6a7468', '#8d978a'][i % 3]}' stroke='{INK}' stroke-width='4'/>")
    # leyenda del dragón (frase 1)
    kd = seg(t, m[1] - 0.2, m[1] + 0.6) * (1 - seg(t, m[2] - 0.3, m[2] + 0.4))
    s.append(dragoncito(1240, 520, 0.9 + 0.1 * ease(kd), kd))
    # el proteo llega (frase 2), se queda quieto (frase 3)
    llega = seg(t, m[2] - 0.2, m[2] + 2.6)
    quieto = seg(t, m[3] - 0.5, m[3] + 0.3)
    px = lerp(2350, 1180, llega); py = lerp(560, 790, quieto) + (1 - quieto) * 20 * math.sin(t * 1.3)
    if llega > 0:
        s.append(proteo(px, py, 1.0, t, nada=1 - quieto, ang=lerp(-4, 0, quieto)))
        # sedimento que se posa sobre él mientras pasa el tiempo
        sed = seg(t, m[3] + 0.5, m[4])
        if sed > 0:
            for i in range(14):
                s.append(f"<circle cx='{px - 240 + i * 40:.0f}' cy='{py - 22 - (i % 3) * 3:.0f}' r='{3 + 3 * sed:.1f}' fill='#c9c3a8' opacity='{0.7 * sed:.2f}'/>")
    kr = seg(t, m[3] + 0.2, m[3] + 0.8) * (1 - seg(t, m[4] + 0.2, m[4] + 0.8))
    s.append(reloj_rapido(1520, 380, t, kr))
    # frase 4: un gusanito pasa y el proteo ni se inmuta; luego corazón de 100 años: destellos
    if t > m[4]:
        k = seg(t, m[4], m[4] + 3)
        wx = lerp(1500, 1350, k); wy = 600 + 14 * math.sin(t * 3)
        s.append(f"<path d='M{wx - 30:.0f} {wy:.0f} q15 {-14 * math.sin(t * 6):.0f} 30 0 t30 0' fill='none' stroke='{INK}' stroke-width='13' stroke-linecap='round'/>"
                 f"<path d='M{wx - 30:.0f} {wy:.0f} q15 {-14 * math.sin(t * 6):.0f} 30 0 t30 0' fill='none' stroke='#ff9a8a' stroke-width='7' stroke-linecap='round'/>")
        s.append(destellos(px + 100, py - 40, seg(t, m[4] + 1.5, m[4] + 3.2), 12, 300))
    # Farolín en su burbuja de buceo
    fy = 420 + 16 * math.sin(t * 1.1)
    fx = lerp(180, 480, seg(t, 0, 2.6))
    dormir = seg(t, m[3] + 1.0, m[3] + 2.0) * (1 - seg(t, m[4] - 0.4, m[4]))
    s.append(farolin(fx, fy, 0.62, t, luz=0.9, burbuja=True, ang=lerp(0, 18, dormir) + 5 * math.sin(t),
                     guino=dormir > 0.5, susto=0.8 * seg(t, m[1] + 0.2, m[1] + 0.6) * (1 - seg(t, m[2] - 0.4, m[2]))))
    if dormir > 0.5:
        for i in range(3):
            k = ((t * 0.6 + i / 3) % 1)
            s.append(f"<circle cx='{fx + 90 + k * 60:.0f}' cy='{fy - 160 - k * 120:.0f}' r='{8 + 10 * k:.0f}' fill='none' stroke='#e8fbff' stroke-width='4' opacity='{1 - k:.2f}'/>")
    for i in range(5):
        k = ((t * 0.5 + i / 5) % 1)
        s.append(f"<circle cx='{fx + 30 * math.sin(i * 2 + t):.0f}' cy='{fy - 160 - k * 260:.0f}' r='{6 + i % 3 * 3}' fill='#d8f3ff' fill-opacity='0.3' stroke='#fff' stroke-width='3' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def radar(cx, cy, r, t, mancha, op):
    if op <= 0:
        return ""
    ang = (t * 140) % 360
    s = [f"<g opacity='{op:.2f}'>",
         f"<rect x='{cx - r - 40}' y='{cy - r - 40}' width='{2 * r + 80}' height='{2 * r + 80}' rx='40' fill='#cfd6de' stroke='{INK}' stroke-width='{LW}'/>",
         f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#08311c' stroke='{INK}' stroke-width='8'/>"]
    for k in (0.33, 0.66):
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{r * k:.0f}' fill='none' stroke='#2fbf6a' stroke-width='3' opacity='0.6'/>")
    s.append(f"<line x1='{cx - r}' y1='{cy}' x2='{cx + r}' y2='{cy}' stroke='#2fbf6a' stroke-width='3' opacity='0.5'/>"
             f"<line x1='{cx}' y1='{cy - r}' x2='{cx}' y2='{cy + r}' stroke='#2fbf6a' stroke-width='3' opacity='0.5'/>")
    if mancha > 0:
        mx, my = cx - r * 0.3, cy + r * 0.15
        for rr, col in ((95, "#3bd16f"), (64, "#ffe14d"), (36, "#ff7a3a"), (16, "#e8382f")):
            s.append(f"<path d='M{mx - rr * mancha:.0f} {my:.0f} Q{mx - rr * mancha:.0f} {my - rr * 0.9 * mancha:.0f} {mx + rr * 0.2 * mancha:.0f} {my - rr * mancha:.0f} "
                     f"Q{mx + rr * 1.3 * mancha:.0f} {my - rr * 0.8 * mancha:.0f} {mx + rr * 1.1 * mancha:.0f} {my + rr * 0.1 * mancha:.0f} "
                     f"Q{mx + rr * 0.8 * mancha:.0f} {my + rr * 0.9 * mancha:.0f} {mx:.0f} {my + rr * 0.8 * mancha:.0f} Q{mx - rr * 1.1 * mancha:.0f} {my + rr * 0.6 * mancha:.0f} {mx - rr * mancha:.0f} {my:.0f} Z' "
                     f"fill='{col}' opacity='0.85'/>")
    a = math.radians(ang)
    s.append(f"<path d='M{cx} {cy} L{cx + r * math.cos(a):.0f} {cy + r * math.sin(a):.0f} A{r} {r} 0 0 0 {cx + r * math.cos(a - 0.6):.0f} {cy + r * math.sin(a - 0.6):.0f} Z' fill='#5affa0' opacity='0.3'/>")
    s.append(f"<line x1='{cx}' y1='{cy}' x2='{cx + r * math.cos(a):.0f}' y2='{cy + r * math.sin(a):.0f}' stroke='#9affc8' stroke-width='5'/>")
    s.append("</g>")
    return "".join(s)


def esc_bracken(t, dur, m):
    noche = seg(t, 0, dur)
    s = ["<defs><linearGradient id='atard' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{mix('#5b4a9a', '#1f1a44', noche)}'/><stop offset='0.6' stop-color='{mix('#ff8a6b', '#8a4a7a', noche)}'/>"
         f"<stop offset='1' stop-color='{mix('#ffd08a', '#c47a6a', noche)}'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#atard)'/>",
         f"<circle cx='1500' cy='{lerp(620, 760, noche):.0f}' r='90' fill='#ffb347' stroke='{INK}' stroke-width='{LW}'/>"]
    # colinas de Texas
    s.append(f"<path d='M0 640 Q400 560 800 610 Q1200 540 1600 600 Q1800 620 1920 590 L1920 1080 L0 1080 Z' fill='{mix('#8a7a5a', '#4a3f40', noche)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 760 Q500 700 900 740 Q1300 690 1920 750 L1920 1080 L0 1080 Z' fill='{mix('#b0955a', '#5a4a40', noche)}' stroke='{INK}' stroke-width='{LW}'/>")
    for x, b, sc in [(150, 760, 0.8), (380, 740, 0.65), (1350, 720, 0.7), (1650, 745, 0.85), (1840, 750, 0.6)]:
        s.append(arbol_selva(x, b, sc, t, mix("#6a8a3a", "#3a4a30", noche)))
    # boca de la cueva (hundimiento)
    cx, cy = 640, 800
    s.append(f"<ellipse cx='{cx}' cy='{cy}' rx='250' ry='80' fill='{mix('#9a7a50', '#4a3a34', noche)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M{cx - 200} {cy} Q{cx - 180} {cy - 110} {cx} {cy - 120} Q{cx + 180} {cy - 110} {cx + 200} {cy} Q{cx} {cy + 40} {cx - 200} {cy} Z' fill='#140c18' stroke='{INK}' stroke-width='{LW}'/>")
    # columna de murciélagos en remolino
    dens = seg(t, m[1] - 0.3, m[1] + 2.0)
    for i, (k0, f, sc, d) in enumerate(MURC):
        if i > 20 + 150 * dens:
            break
        k = (k0 + t * 0.12) % 1
        ang = t * 3.2 + f + k * 9
        rr = 60 + k * 260
        bx = cx + math.cos(ang) * rr + k * k * 700
        by = cy - 90 - k * 760 + math.sin(ang) * rr * 0.25
        s.append(murci_lejos(bx, by, sc * (0.8 + 0.6 * k), t, f))
    # unos pocos grandes, cerca
    for i in range(4):
        k = ((t * 0.16 + i / 4) % 1)
        s.append(murcielago(cx + 300 + k * 900 + 60 * math.sin(t * 2 + i), 700 - k * 520 + 30 * math.sin(t * 3 + i), 0.9, t, i * 1.7))
    # radar (frase 3)
    kr = seg(t, m[3] - 0.2, m[3] + 0.5) * (1 - seg(t, m[4] - 0.2, m[4] + 0.4))
    s.append(radar(1400, 520, 210, t, seg(t, m[3] + 0.8, m[3] + 2.4), kr))
    # Farolín mira, asombrado
    fx = lerp(1780, 1520, seg(t, 0, 2.5)) - lerp(0, 560, kr)
    fy = 480 + 16 * math.sin(t * 1.9) + lerp(0, 200, kr)
    s.append(farolin(fx, fy, 0.62 - 0.12 * kr, t, luz=0.3 + 0.5 * noche, ang=-8 + 5 * math.sin(t * 1.5),
                     susto=seg(t, m[1] + 0.2, m[1] + 0.8) * (1 - seg(t, m[2] + 2, m[2] + 2.6)) + 0.8 * seg(t, m[4] + 0.5, m[4] + 1)))
    if t > m[4]:
        s.append(f"<rect width='{W}' height='{H}' fill='#000' opacity='{0.4 * seg(t, m[4] + 0.5, dur):.2f}'/>")
    return "".join(s)


def arana(x, y, s, t, op=1.0):
    patas = "".join(f"<path d='M0 0 Q{lado * 50} {-30 + i * 14} {lado * (86 + 6 * math.sin(t * 4 + i))} {20 + i * 18}' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
                    f"<path d='M0 0 Q{lado * 50} {-30 + i * 14} {lado * (86 + 6 * math.sin(t * 4 + i))} {20 + i * 18}' fill='none' stroke='#f1ece0' stroke-width='4' stroke-linecap='round'/>"
                    for lado in (-1, 1) for i in range(4))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>{patas}"
            f"<ellipse cx='0' cy='26' rx='28' ry='34' fill='#f1ece0' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='-8' r='20' fill='#f1ece0' stroke='{INK}' stroke-width='6'/></g>")


def escorpion_agua(x, y, s, t, op=1.0):
    b = 6 * math.sin(t * 3)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-70 0 L-170 {-6 + b:.0f}' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
            f"<path d='M40 -10 Q80 -50 110 -30 Q90 -30 80 -14' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
            f"<path d='M40 10 Q80 50 110 30 Q90 30 80 14' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
            f"<path d='M-10 18 l-20 34 M-30 16 l-30 30 M-10 -18 l-20 -34 M-30 -16 l-30 -30' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
            f"<ellipse cx='-10' cy='0' rx='70' ry='34' fill='#e2c9a6' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-60 0 L40 0' stroke='#b89a76' stroke-width='5'/>"
            f"<ellipse cx='60' cy='0' rx='18' ry='14' fill='#e2c9a6' stroke='{INK}' stroke-width='6'/></g>")


def sanguijuela(x, y, s, t, op=1.0):
    pts = " ".join(f"L{-90 + i * 20} {12 * math.sin(t * 4 + i * 0.8):.0f}" for i in range(10))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-90 0 {pts}' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='M-90 0 {pts}' fill='none' stroke='#c9a0b0' stroke-width='19' stroke-linecap='round' stroke-linejoin='round'/></g>")


def ciempies(x, y, s, t, op=1.0):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"]
    for i in range(12):
        sx = -150 + i * 26; sy = 8 * math.sin(t * 5 + i * 0.6)
        l = 8 * math.sin(t * 12 + i)
        g.append(f"<path d='M{sx} {sy:.0f} l{l:.0f} -24 M{sx} {sy:.0f} l{-l:.0f} 24' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    for i in range(12):
        sx = -150 + i * 26; sy = 8 * math.sin(t * 5 + i * 0.6)
        g.append(f"<ellipse cx='{sx}' cy='{sy:.0f}' rx='16' ry='13' fill='#f0b874' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M150 -6 q22 -20 36 -10 M150 6 q22 20 36 10' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def reloj_arena(cx, cy, t, k):
    if k <= 0:
        return ""
    gira = 180 * ease(((t * 0.8) % 1.6) / 0.4) if ((t * 0.8) % 1.6) < 0.4 else 0
    return (f"<g transform='translate({cx},{cy}) rotate({gira:.0f}) scale({0.6 + 0.4 * ease(min(1, k * 2)):.2f})' opacity='{min(1, k * 3):.2f}'>"
            f"<rect x='-80' y='-120' width='160' height='22' rx='8' fill='#c8922f' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='-80' y='98' width='160' height='22' rx='8' fill='#c8922f' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-60 -98 L60 -98 Q60 -30 8 0 Q60 30 60 98 L-60 98 Q-60 30 -8 0 Q-60 -30 -60 -98 Z' fill='#e8f8ff' fill-opacity='0.8' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-40 -70 L40 -70 Q30 -30 0 -6 Q-30 -30 -40 -70 Z' fill='#ffd27a'/>"
            f"<path d='M-46 92 L46 92 Q30 50 0 40 Q-30 50 -46 92 Z' fill='#ffd27a'/>"
            f"<line x1='0' y1='0' x2='0' y2='40' stroke='#ffd27a' stroke-width='4'/></g>")


def esc_movile(t, dur, m):
    dentro = seg(t, m[1] - 0.6, m[1] + 0.2)
    s = []
    if dentro < 1:
        g = ["<defs><linearGradient id='cieloM' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#8fd0ff'/><stop offset='1' stop-color='#e6f6ff'/></linearGradient></defs>",
             f"<rect width='{W}' height='{H}' fill='url(#cieloM)'/>", "<g transform='translate(0,80)'>",
             f"<rect y='360' width='{W}' height='{H - 360}' fill='#8a6a4a' stroke='{INK}' stroke-width='{LW}'/>",
             f"<rect y='340' width='{W}' height='30' fill='#6fbf5a' stroke='{INK}' stroke-width='6'/>"]
        for i, c in enumerate(["#9a7a56", "#7d5e40", "#93734f"]):
            y = 470 + i * 160
            g.append(f"<path d='M0 {y} Q480 {y - 20} 960 {y + 10} T1920 {y} L1920 {y + 80} Q1440 {y + 90} 960 {y + 70} T0 {y + 80} Z' fill='{c}'/>")
        # cueva escondida
        g.append(f"<path d='M700 820 Q720 700 960 690 Q1220 700 1250 820 Q1100 870 960 860 Q820 870 700 820 Z' fill='#1a1418' stroke='{INK}' stroke-width='{LW}'/>")
        # pozo excavado que baja
        kp = seg(t, 0.8, m[0] + 3.5)
        g.append(f"<rect x='940' y='360' width='40' height='{(700 - 360) * kp:.0f}' fill='#2a2028' stroke='{INK}' stroke-width='5'/>")
        # torre de perforación
        g.append(f"<path d='M900 345 L960 150 L1020 345 M915 290 L1005 290 M928 240 L992 240 M942 195 L978 195' fill='none' stroke='{INK}' stroke-width='12' stroke-linejoin='round'/>"
                 f"<path d='M900 345 L960 150 L1020 345 M915 290 L1005 290 M928 240 L992 240 M942 195 L978 195' fill='none' stroke='#e8a23a' stroke-width='5' stroke-linejoin='round'/>")
        if kp >= 1:
            g.append(destellos(960, 770, seg(t, m[0] + 3.5, m[0] + 5), 10, 220))
        g.append("</g>")
        fx = lerp(400, 1240, seg(t, 0, 2.5)); fy = 330 + 15 * math.sin(t * 2)
        g.append(farolin(fx, fy, 0.55, t, luz=0.4, susto=0.8 * seg(t, m[0] + 3.4, m[0] + 3.8)))
        s.append(f"<g opacity='{1 - dentro:.2f}'>{''.join(g)}</g>")
    if dentro > 0:
        g = [fondo_cueva(t, "#4a4a2e", "#1e1e14", "#5a5236", "#3a3426")]
        # neblina amarillenta
        for i in range(5):
            hx = (i * 520 + t * 25) % 2400 - 300
            g.append(f"<ellipse cx='{hx:.0f}' cy='{520 + (i % 2) * 80}' rx='380' ry='90' fill='#e8e07a' opacity='0.08'/>")
        # lago sulfuroso con tapiz de bacterias
        g.append(f"<path d='M0 760 Q480 745 960 760 T1920 755 L1920 1080 L0 1080 Z' fill='#3e6a5a' stroke='{INK}' stroke-width='{LW}'/>")
        bri = seg(t, m[4], m[4] + 1.0)
        for i in range(9):
            mx = 80 + i * 220 + 20 * math.sin(t * 0.4 + i)
            g.append(f"<path d='M{mx - 90:.0f} {770 + (i % 2) * 12} Q{mx - 40:.0f} {752 + (i % 3) * 4} {mx:.0f} {764 + (i % 2) * 8} Q{mx + 50:.0f} {750} {mx + 90:.0f} {770 + (i % 2) * 10} Q{mx:.0f} {786} {mx - 90:.0f} {770 + (i % 2) * 12} Z' "
                     f"fill='{mix('#efeadc', '#fffbe0', bri)}' stroke='{INK}' stroke-width='4'/>")
            if bri > 0:
                for j in range(4):
                    g.append(f"<circle cx='{mx - 50 + j * 32:.0f}' cy='{766 + (j % 2) * 6}' r='{4 + 2 * math.sin(t * 5 + i + j):.1f}' fill='#c8ff7a' opacity='{bri * (0.6 + 0.4 * math.sin(t * 4 + j)):.2f}'/>")
        for i in range(10):
            k = ((t * 0.5 + i / 10) % 1)
            g.append(f"<circle cx='{100 + i * 190 + 10 * math.sin(t * 3 + i):.0f}' cy='{1040 - k * 270:.0f}' r='{6 + i % 3 * 3}' fill='#d8f8e8' fill-opacity='0.3' stroke='#f0fff6' stroke-width='3' opacity='{1 - k:.2f}'/>")
        # bichos (frase 3) y destello final (frase 5)
        b = [seg(t, m[3] + 0.2 + i * 0.7, m[3] + 0.8 + i * 0.7) for i in range(4)]
        fin = seg(t, m[5], m[5] + 0.6)
        g.append(arana(1500, 440 + 10 * math.sin(t), 0.9 + 0.15 * fin, t, b[0]))
        g.append(f"<line x1='1500' y1='200' x2='1500' y2='{440 + 10 * math.sin(t) - 26:.0f}' stroke='#f1ece0' stroke-width='3' opacity='{b[0]:.2f}'/>")
        g.append(escorpion_agua(1180 + 30 * math.sin(t * 0.5), 880, 0.85 + 0.15 * fin, t, b[1]))
        g.append(sanguijuela(1640 + 40 * math.sin(t * 0.7), 930, 0.9 + 0.15 * fin, t, b[2]))
        g.append(ciempies(lerp(1900, 1450, b[3]), 690, 0.8 + 0.12 * fin, t, b[3]))
        if fin > 0:
            for x, y in ((1500, 450), (1180, 880), (1640, 930), (1450, 690)):
                g.append(destellos(x, y, seg(t, m[5] + 0.1, m[5] + 1.6), 8, 150))
        # reloj de arena (frase 2)
        ka = seg(t, m[2] - 0.2, m[2] + 0.5) * (1 - seg(t, m[3] - 0.2, m[3] + 0.4))
        g.append(reloj_arena(1300, 480, t, ka))
        # Farolín: la llama baja con el poco oxígeno, tose
        poco = seg(t, m[1] + 0.3, m[1] + 1.8)
        fx = lerp(560, 520, poco); fy = 520 + 14 * math.sin(t * 1.4)
        g.append(farolin(fx, fy, 0.75, t, luz=lerp(1.0, 0.55, poco), llama=lerp(1.0, 0.4, poco), tos=poco * (1 - seg(t, m[3], m[3] + 0.5)),
                         susto=0.7 * seg(t, m[3] + 0.3, m[3] + 0.8) * (1 - seg(t, m[4] - 0.2, m[4] + 0.3)) + 0.9 * fin, ang=4 * math.sin(t * 1.2)))
        if 0 < poco and t < m[2] + 2:
            for i in range(3):
                k = ((t * 0.7 + i / 3) % 1)
                g.append(f"<path d='M{fx + 120 + i * 40:.0f} {fy + 40 - k * 200:.0f} q14 -16 0 -32 q-14 -16 0 -32' fill='none' stroke='#b6d84a' stroke-width='7' stroke-linecap='round' opacity='{(1 - k) * poco:.2f}'/>")
        s.append(f"<g opacity='{dentro:.2f}'>{''.join(g)}</g>")
    return "".join(s)


def esc_final(t, dur, m):
    s = [paisaje(t, "#7fc8ff", "#ffe9b8", sol_y=lerp(560, 300, seg(t, 0, 5)))]
    sale = seg(t, 0, 2.2)
    lx = lerp(lerp(1160, 640, sale), 520, seg(t, m[1] - 0.3, m[1] + 1.3))
    ly = lerp(660, 470, sale) + 18 * math.sin(t * 2)
    s.append(farolin(lx, ly, lerp(0.3, 0.85, sale), t, luz=0.8, ang=6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8)))
    k = m[1]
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
    {"titulo": "¿Una cueva cerrada durante millones de años?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Una cueva cerrada más de cinco millones de años… y con animales vivos dentro?",
                "Te espera en la última parada, y te dejará con la boca abierta.",
                "Hoy bajamos a cuevas increíbles con Farolín, un farolillo explorador.",
                "¡Suscríbete y allá vamos!"]},
    {"titulo": "1. Un agujero sin fondo en México", "escena": esc_sotano, "tarjeta": "CAPÍTULO 1 · EL GRAN POZO",
     "frases": ["Primera parada: México. En plena selva se abre un agujero enorme: el Sótano de las Golondrinas.",
                "Farolín se asoma… y casi no ve el fondo. ¡Trescientos treinta y tres metros de caída libre!",
                "Dentro cabría entero el rascacielos Chrysler de Nueva York.",
                "Cada mañana, bandadas de vencejos y cotorras salen volando en espiral, como un remolino.",
                "Y al atardecer vuelven… ¡lanzándose en picado al agujero, como piedras!"],
     "grandes": {1: "333 m"}},
    {"titulo": "2. Un cielo estrellado bajo tierra", "escena": esc_gusanos, "tarjeta": "CAPÍTULO 2 · ESTRELLAS BAJO TIERRA",
     "frases": ["Ahora navegamos por un río subterráneo de Nueva Zelanda. Farolín apaga su luz… y el techo se llena de estrellas.",
                "Pero no son estrellas: son gusanos de luz, larvas de una mosquita.",
                "Cada una cuelga hasta setenta hilos pegajosos, de hasta medio metro, como cañas de pescar.",
                "Su luz atrae a los insectos… que se quedan pegados. ¡Es una trampa luminosa!"],
     "grandes": {2: "70 HILOS"}},
    {"titulo": "3. El dragón que no se mueve", "escena": esc_proteo, "tarjeta": "CAPÍTULO 3 · EL DRAGÓN DE LAS CUEVAS",
     "frases": ["Bajamos a un lago escondido en las cuevas de los Balcanes, en Europa.",
                "En mil seiscientos ochenta y nueve, tras unas lluvias, salieron de aquí unos animalitos que la gente tomó por… ¡crías de dragón!",
                "Era el proteo: una salamandra pálida y ciega, con branquias rojas como plumas.",
                "Unos científicos los vigilaron, y uno se quedó en el mismo sitio dos mil quinientos sesenta y nueve días. ¡Más de siete años!",
                "Puede pasar diez años sin comer… y vivir unos cien."],
     "grandes": {3: "7 AÑOS", 4: "100 AÑOS"}},
    {"titulo": "4. Un tornado de murciélagos", "escena": esc_bracken, "tarjeta": "CAPÍTULO 4 · EL TORNADO VIVO",
     "frases": ["Subimos a Texas, en Estados Unidos. Es la cueva Bracken, y está anocheciendo.",
                "De pronto, de la entrada sale un río negro que sube al cielo girando como un tornado.",
                "¡Son murciélagos! Más de quince millones, que salen cada noche a cazar insectos.",
                "Son tantos que los radares del tiempo los ven… ¡como si fueran una tormenta!",
                "Pero lo que nos espera en la última parada es todavía más raro…"],
     "grandes": {2: "15 MILLONES"}},
    {"titulo": "5. La cueva aislada 5 millones de años", "escena": esc_movile, "tarjeta": "CAPÍTULO 5 · LA CUEVA PERDIDA",
     "frases": ["Última parada: Rumanía. En mil novecientos ochenta y seis, unos obreros encontraron bajo el suelo una cueva escondida.",
                "Su aire tiene menos de la mitad de oxígeno que el de fuera, y huele a huevo podrido.",
                "Llevaba unos cinco millones y medio de años aislada. ¡Sin un solo rayo de sol!",
                "Y aun así, está llena de vida: arañas, escorpiones de agua, sanguijuelas, ciempiés…",
                "Allí la comida no viene del sol: la fabrican bacterias que se alimentan de los gases del agua.",
                "Y treinta y siete de sus especies no existen en ningún otro lugar del mundo."],
     "grandes": {2: "5,5 MILLONES", 5: "37 ESPECIES"}, "extra": 1.0},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y Farolín vuelve a la superficie, con la cabeza llena de secretos subterráneos.",
                "Si te ha gustado, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
