"""Episodio: "Viaje al mundo de las hormigas" con Dedalín, un dedal volador dorado con hélice.

Datos (verificados el 13-12-2026):
- La hormiga mandíbula trampa (Odontomachus bauri) cierra sus mandíbulas a 35-64 m/s (hasta unos 230 km/h)
  en unos 0,13 milisegundos, "el golpe depredador autopropulsado más rápido del reino animal"; golpeando el
  suelo con ellas salta hasta 8,3 cm de alto y 39,6 cm de largo (Patek et al., PNAS 2006; nota de prensa de
  UC Berkeley 21-08-2006 «Ant jaws break speed record»).
- Las hormigas del desierto (Cataglyphis, Sáhara) miden la distancia al nido contando pasos: a las que se
  les pusieron zancos se pasaron del nido (10,55 m en vez de 10 m) y a las de patas acortadas no llegaron
  (Wittlinger, Wehner y Wolf, Science 2006, Universidad de Ulm; phys.org 2006; Scientific American «Ants on Stilts»).
- Las hormigas de fuego (Solenopsis invicta) forman en menos de 100 s (menos de dos minutos) una balsa viva e
  impermeable cuando se inunda el hormiguero; sus pelitos atrapan una capa de aire y la balsa flota días
  (Mlot, Tovey y Hu, PNAS 2011; Georgia Tech «Fire ants self-assemble into waterproof rafts to survive floods»;
  National Geographic 2011).
- Las hormigas cortadoras de hojas no se comen las hojas: con ellas alimentan el hongo que cultivan en el
  hormiguero, su único alimento; las hormigas cultivan hongos desde hace unos 50 millones de años (ASM
  «The leaf-cutter ant's 50 million years of farming» 2017; el Smithsonian sitúa el origen hace 66 millones).
- En la Tierra hay unos 20 × 10^15 (20.000 billones) de hormigas, unos 2,5 millones por persona, según 489
  estudios; su biomasa (12 megatoneladas de carbono seco) supera a la de todas las aves y mamíferos salvajes
  juntos (Schultheiss et al., PNAS 2022; NPR 21-09-2022).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-13-historia"
TITULO = "Viaje al mundo de las hormigas"
VOZ = "ef_dora"
VELOCIDAD = 1.0
MUSICA = 75

W, H = 1920, 1080
rng = np.random.default_rng(1213)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 3.5), rng.uniform(0, 6)) for _ in range(90)]
LLUVIA = [(rng.uniform(0, W + 300), rng.uniform(0, H), rng.uniform(900, 1300)) for _ in range(90)]
GUIJAS = [(rng.uniform(0, W), rng.uniform(840, 1060), rng.uniform(8, 22)) for _ in range(26)]
# balsa: posiciones iniciales (en el hormiguero) y finales (en la balsa)
BALSA = []
for i in range(46):
    a = rng.uniform(0, 2 * math.pi); r = math.sqrt(rng.uniform(0, 1))
    BALSA.append(((rng.uniform(-230, 230), rng.uniform(-150, 0)), (r * 230 * math.cos(a), r * 42 * math.sin(a)), rng.uniform(0, 6)))
PUNTOS = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 1)) for _ in range(900)]
HONGO = [(rng.uniform(-330, 330), rng.uniform(-90, 40), rng.uniform(26, 52)) for _ in range(60)]


# ================= piezas comunes =================
def cielo(top, bot, nombre="cielo"):
    return (f"<defs><linearGradient id='{nombre}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{nombre})'/>")


def sol(cx, cy, r, t, col="#ffe066", halo="#fff3b0"):
    rayos = "".join(f"<path d='M0 {-r - 25} L12 {-r - 70} L-12 {-r - 70} Z' fill='{halo}' opacity='0.6' transform='rotate({a + t * 8:.1f})'/>" for a in range(0, 360, 30))
    return (f"<g transform='translate({cx:.0f},{cy:.0f})'>{rayos}<circle r='{r * 1.8:.0f}' fill='{halo}' opacity='0.35'/>"
            f"<circle r='{r}' fill='{col}' stroke='{INK}' stroke-width='{LW}'/></g>")


def nube(x, y, s, col="#ffffff", op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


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


def brizna(x, base, alto, t, col="#4fbf4a", fase=0.0, ancho=34):
    """Hoja de hierba gigante (vista a escala de hormiga) que se mece."""
    sw = 26 * math.sin(t * 0.9 + fase)
    return (f"<path d='M{x - ancho / 2:.0f} {base} Q{x - ancho / 4 + sw * 0.4:.0f} {base - alto * 0.55:.0f} {x + sw:.0f} {base - alto:.0f} "
            f"Q{x + ancho / 4 + sw * 0.4:.0f} {base - alto * 0.5:.0f} {x + ancho / 2:.0f} {base} Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M{x:.0f} {base} Q{x + sw * 0.35:.0f} {base - alto * 0.5:.0f} {x + sw * 0.9:.0f} {base - alto * 0.92:.0f}' fill='none' stroke='{mix(col, '#ffffff', 0.35)}' stroke-width='4' stroke-linecap='round'/>")


def suelo(base, col="#b9773f", col2="#9a5f2e"):
    return (f"<path d='M0 {base} Q300 {base - 18} 640 {base} T1280 {base - 6} T1920 {base} L1920 1080 L0 1080 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<ellipse cx='{x:.0f}' cy='{max(y, base + 30):.0f}' rx='{r:.0f}' ry='{r * 0.6:.0f}' fill='{col2}' stroke='{INK}' stroke-width='4'/>" for x, y, r in GUIJAS))


def pata(p, col, gr=11):
    return (f"<path d='{p}' fill='none' stroke='{INK}' stroke-width='{gr + 7}' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{p}' fill='none' stroke='{col}' stroke-width='{gr}' stroke-linecap='round' stroke-linejoin='round'/>")


def hormiga(x, y, s, t, col="#4a2a1a", dire=1, anda=1.0, fase=0.0, abre=None, carga=None, zancos=0.0,
            ang=0.0, come=0.0, op=1.0):
    """Hormiga de perfil (mira a la derecha si dire=1): cabeza, mesosoma con 6 patas, pecíolo y gáster.
    (x, y) = centro del cuerpo; las patas tocan el suelo en y + 60*s (o 60 + 45*zancos con zancos).
    abre: None = mandíbulas normales; 0..1 = mandíbulas largas de trampa (1 = abiertas 180°).
    carga: color de un trozo de hoja que lleva en alto."""
    oscuro = mix(col, "#000000", 0.35)
    claro = mix(col, "#ffffff", 0.25)
    p = t * 9 * anda + fase
    parp = 0.12 if ((t + fase) % 3.4) < 0.12 else 1.0
    alto = 45 * zancos
    g = [f"<g transform='translate({x:.1f},{y - alto * s:.1f}) rotate({ang:.1f}) scale({s * dire:.3f},{s:.3f})' opacity='{op:.2f}'>"]
    hips = (0, 18, 36)
    rod = (30, 4, -28)
    pie = (62, 10, -58)
    legs_far, legs_near = [], []
    for lado in (0, 1):
        for i in range(3):
            sw = 13 * math.sin(p + math.pi * ((i + lado) % 2)) * (1 if anda else 0)
            lev = max(0.0, math.sin(p + math.pi * ((i + lado) % 2))) * 8 * (1 if anda else 0)
            hx = hips[i] + (6 if lado == 0 else 0)
            fx = hx + pie[i] + sw + (6 if lado == 0 else 0)
            fy = 58 - lev
            camino = f"M{hx} 6 L{hx + rod[i] + sw * 0.4:.0f} -16 L{fx:.0f} {fy:.0f}"
            trozo = pata(camino, oscuro if lado == 0 else col, 9 if lado == 0 else 10)
            if zancos > 0:
                trozo += (f"<path d='M{fx:.0f} {fy:.0f} L{fx:.0f} {fy + alto:.0f}' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                          f"<path d='M{fx:.0f} {fy:.0f} L{fx:.0f} {fy + alto:.0f}' stroke='#e8b25a' stroke-width='6' stroke-linecap='round'/>")
            (legs_far if lado == 0 else legs_near).append(trozo)
    g += legs_far
    # antena del fondo
    aw = 8 * math.sin(t * 3 + fase)
    g.append(f"<path d='M86 -40 L84 -84 L{122 + aw:.0f} {-96 + aw * 0.5:.0f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<ellipse cx='-82' cy='-4' rx='52' ry='38' fill='{col}' stroke='{INK}' stroke-width='{LW}' transform='rotate(-14 -82 -4)'/>")
    g.append(f"<path d='M-112 -24 Q-90 -36 -62 -30' fill='none' stroke='{claro}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<path d='M-118 4 Q-84 14 -44 2' fill='none' stroke='{oscuro}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<circle cx='-26' cy='-6' r='12' fill='{col}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='14' cy='-6' rx='40' ry='19' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-10 -16 Q12 -24 36 -16' fill='none' stroke='{claro}' stroke-width='5' stroke-linecap='round'/>")
    # mandíbulas
    if abre is None:
        mo = 6 * math.sin(t * 12) * come
        g.append(f"<path d='M106 -6 Q132 {-6 - mo:.0f} 140 {6 - mo:.0f} Q126 4 108 4 Z' fill='{oscuro}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M104 4 Q128 {10 + mo:.0f} 134 {20 + mo:.0f} Q118 18 104 12 Z' fill='{oscuro}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    else:
        for sgn in (-1, 1):
            a = sgn * 90 * abre
            g.append(f"<g transform='translate(108,0) rotate({a:.1f})'>"
                     f"<path d='M0 -5 L82 -5 L92 4 L82 6 L0 6 Z' fill='{oscuro}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                     f"<path d='M84 4 L90 {sgn * -14} M74 4 L78 {sgn * -10}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")
    # cabeza
    g.append(f"<ellipse cx='80' cy='-12' rx='36' ry='32' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='90' cy='-20' r='14' fill='#fff' stroke='{INK}' stroke-width='5'/>"
             f"<g transform='translate(95,-20) scale(1,{parp})'><circle r='8' fill='{INK}'/><circle cx='-2.5' cy='-3' r='3' fill='#fff'/></g>")
    g.append(f"<path d='M94 6 Q104 12 112 4' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append(f"<circle cx='72' cy='4' r='7' fill='#ff8fa3' opacity='0.45'/>")
    # antena delantera (acodada)
    g.append(f"<path d='M78 -40 L72 -88 L{116 - aw:.0f} {-104 - aw * 0.5:.0f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<circle cx='{116 - aw:.0f}' cy='{-104 - aw * 0.5:.0f}' r='6' fill='{col}' stroke='{INK}' stroke-width='4'/>")
    g += legs_near
    if carga:
        g.append(f"<g transform='translate(128,-6) rotate({-8 + 5 * math.sin(p * 0.5):.1f})'>"
                 f"<path d='M0 0 L-30 -150 Q30 -200 110 -170 Q130 -90 70 -40 Z' fill='{carga}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M0 0 Q30 -80 80 -150' fill='none' stroke='{mix(carga, '#ffffff', 0.35)}' stroke-width='5' stroke-linecap='round'/></g>")
    g.append("</g>")
    return "".join(g)


def hormiguita(x, y, s, ang, col="#3a2418", t=0.0):
    """Hormiga vista desde arriba (para la balsa y la Tierra)."""
    w = 4 * math.sin(t * 10)
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.2f})'>"
            + "".join(f"<path d='M{px} 0 L{px + 6 * k:.0f} {sg * (16 + w * sg):.0f}' stroke='{INK}' stroke-width='3.5' stroke-linecap='round'/>"
                      for px, k in ((-2, -1), (4, 0), (10, 1)) for sg in (-1, 1))
            + f"<ellipse cx='-16' cy='0' rx='11' ry='8' fill='{col}' stroke='{INK}' stroke-width='3'/>"
            f"<ellipse cx='4' cy='0' rx='8' ry='5' fill='{col}' stroke='{INK}' stroke-width='3'/>"
            f"<circle cx='18' cy='0' r='7' fill='{col}' stroke='{INK}' stroke-width='3'/>"
            f"<path d='M22 -4 L32 -10 M22 4 L32 10' stroke='{INK}' stroke-width='3' stroke-linecap='round'/></g>")


def dedalin(x, y, s, t, ang=0.0, guino=False, luz=0.0):
    """Dedalín: dedal dorado con hoyitos, ribete rojo, hélice arriba y una cara simpática."""
    parp = 0.12 if (t % 3.6) < 0.12 or guino else 1.0
    hel = abs(math.cos(t * 22))
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if luz > 0.01:
        g.append("<defs><linearGradient id='hazd' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.8'/>"
                 "<stop offset='1' stop-color='#fff6c8' stop-opacity='0'/></linearGradient></defs>"
                 f"<path d='M70 40 L620 -120 L620 260 Z' fill='url(#hazd)' opacity='{luz:.2f}'/>")
    # hélice
    g.append(f"<rect x='-7' y='-176' width='14' height='50' rx='5' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='0' cy='-178' rx='{8 + 100 * hel:.0f}' ry='13' fill='#8ee0ff' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-178' r='11' fill='#e8573c' stroke='{INK}' stroke-width='5'/>")
    # cuerpo
    cuerpo = "M-82 62 L-64 -86 Q0 -148 64 -86 L82 62 Z"
    g.append(f"<path d='{cuerpo}' fill='#f6c343' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for fila, yy in enumerate(range(-104, 52, 21)):
        semi = 64 + (yy + 86) / 148 * 18 - 14
        if yy < -100:
            semi = 30
        xx = -semi + (fila % 2) * 10
        while xx <= semi:
            if not (abs(xx) < 62 and -60 < yy < 18):
                g.append(f"<circle cx='{xx:.0f}' cy='{yy}' r='5.5' fill='#d38f1c'/>")
            xx += 21
    g.append(f"<path d='M-50 -78 Q-62 -10 -66 40' fill='none' stroke='#fff3b8' stroke-width='9' stroke-linecap='round' opacity='0.8'/>")
    g.append(f"<rect x='-94' y='52' width='188' height='32' rx='13' fill='#e8573c' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-80 62 L80 62' stroke='#ff9a7f' stroke-width='5' stroke-linecap='round'/>")
    # cara
    for sx in (-1, 1):
        g.append(f"<circle cx='{sx * 28}' cy='-30' r='21' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<g transform='translate({sx * 28 + 4},-28) scale(1,{parp})'><circle r='11' fill='{INK}'/><circle cx='-3.5' cy='-4' r='4' fill='#fff'/></g>"
                 f"<circle cx='{sx * 48}' cy='0' r='9' fill='#ff8fa3' opacity='0.55'/>")
    g.append(f"<path d='M-16 0 Q0 14 16 0' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def margarita(x, base, s, t):
    sw = 5 * math.sin(t * 0.8)
    pet = "".join(f"<ellipse cx='0' cy='-62' rx='22' ry='48' fill='#fff' stroke='{INK}' stroke-width='5' transform='rotate({a})'/>" for a in range(0, 360, 30))
    return (f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"
            f"<path d='M0 0 Q{-20 + sw:.0f} -260 {sw * 2:.0f} -520' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M0 0 Q{-20 + sw:.0f} -260 {sw * 2:.0f} -520' fill='none' stroke='#3f9e3c' stroke-width='14' stroke-linecap='round'/>"
            f"<path d='M-6 -220 Q-90 -270 -130 -230 Q-80 -200 -6 -220 Z' fill='#4fbf4a' stroke='{INK}' stroke-width='6'/>"
            f"<g transform='translate({sw * 2:.0f},-540) rotate({sw:.1f})'>{pet}<circle r='40' fill='#ffcf33' stroke='{INK}' stroke-width='6'/></g></g>")


def hormiguero(cx, base, ancho, alto, col="#c58a4c"):
    return (f"<path d='M{cx - ancho} {base} Q{cx - ancho * 0.5} {base - alto * 1.1} {cx} {base - alto} Q{cx + ancho * 0.5} {base - alto * 1.1} {cx + ancho} {base} Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            + "".join(f"<circle cx='{cx + dx}' cy='{base - alto * (0.25 + 0.5 * k)}' r='6' fill='{mix(col, '#000000', 0.25)}'/>"
                      for dx, k in ((-ancho * 0.5, 0.2), (-ancho * 0.2, 0.7), (ancho * 0.3, 0.4), (ancho * 0.6, 0.05), (ancho * 0.05, 0.3)))
            + f"<ellipse cx='{cx}' cy='{base - alto + 8}' rx='{ancho * 0.16:.0f}' ry='12' fill='#3a2010' stroke='{INK}' stroke-width='5'/>")


# ================= capítulos =================
def esc_intro(t, dur, m):
    s = [cielo("#8fd8ff", "#e9fbff")]
    s.append(sol(1520, 230, 70, t))
    for i, (cx, cy, sc) in enumerate([(200, 210, 1.2), (900, 150, 0.9), (1300, 330, 0.8)]):
        dx = t * 16 * (1 + i * 0.3)
        s.append(nube((cx + dx) % 2300 - 300, cy, sc))
    for i, x in enumerate(range(-40, 2000, 120)):
        s.append(brizna(x, 820, 380 + (i * 97) % 260, t, "#8ed46a", i * 0.7, 46))
    s.append(margarita(1720, 830, 1.0, t))
    for i, x in enumerate(range(20, 2000, 170)):
        s.append(brizna(x, 830, 230 + (i * 61) % 160, t, "#4fbf4a", i * 1.3 + 2, 40))
    # gota de rocío en una brizna
    s.append(f"<circle cx='{318 + 10 * math.sin(t * 0.9):.0f}' cy='570' r='26' fill='#c9f1ff' fill-opacity='0.8' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='{310 + 10 * math.sin(t * 0.9):.0f}' cy='562' r='7' fill='#fff'/>")
    s.append(suelo(800))
    # fila de hormigas (más hormigas tras la frase 1)
    mas = seg(t, m[1], m[1] + 1.2)
    for i in range(9):
        x = (i * 300 + t * 95) % 2700 - 400
        s.append(hormiga(x, 780, 0.75, t, "#4a2a1a", fase=i * 1.3, op=1.0 if i % 2 == 0 else mas))
    for i in range(10):
        x = (i * 230 - t * 70) % 2500 - 300
        s.append(hormiga(x, 905, 0.5, t, "#5b321c", dire=-1, fase=i * 0.9 + 3, op=mas))
    gx = lerp(120, 2300, clamp(t / 16.0))
    s.append(hormiga(gx, 845, 1.35, t, "#8a2f12", fase=0.5, carga="#58c24a"))
    # Dedalín: está a la vista desde el fotograma 0 y entra volando; en la frase 2 da una voltereta
    vx = lerp(1350, 960, seg(t, 0, 2.4))
    vuelta = seg(t, m[2] + 0.4, m[2] + 1.6)
    vy = 460 + 18 * math.sin(t * 2.2) - 60 * math.sin(math.pi * vuelta)
    s.append(dedalin(vx, vy, 0.95, t, ang=6 * math.sin(t * 1.7) + 360 * vuelta, guino=(m[3] + 0.4 < t < m[3] + 0.9)))
    s.append(destellos(vx, vy, seg(t, m[2] + 1.0, m[2] + 2.4), 12, 230))
    return "".join(s)


def hoja_caida(x, y, s, ang, col):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang}) scale({s:.2f})'>"
            f"<path d='M-120 0 Q-40 -60 120 0 Q-40 60 -120 0 Z' fill='{col}' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-110 0 L110 0' stroke='{mix(col, '#000000', 0.3)}' stroke-width='5'/>"
            + "".join(f"<path d='M{px} 0 L{px + 30} {sg * 26}' stroke='{mix(col, '#000000', 0.3)}' stroke-width='4'/>" for px in (-60, -10, 40) for sg in (-1, 1))
            + "</g>")


def colembolo(x, y, s, t, ang=0.0):
    """Colémbolo: bichito diminuto gris azulado con antenas y la 'cola' saltadora."""
    w = 6 * math.sin(t * 8)
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({-s:.2f},{s:.2f})'>"
            f"<path d='M-40 10 Q-70 30 -50 46' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
            + "".join(f"<path d='M{px} 14 L{px + w:.0f} 40' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>" for px in (-14, 6, 24))
            + f"<ellipse cx='0' cy='0' rx='46' ry='22' fill='#8fa7c4' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='42' cy='-6' r='18' fill='#a9bfd8' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='48' cy='-10' r='6' fill='{INK}'/>"
            f"<path d='M54 -18 Q70 -50 {92 + w:.0f} -52 M50 -20 Q56 -54 {72 - w:.0f} -64' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")


def esc_trampa(t, dur, m):
    zas = m[2] + 2.0
    temblor = 10 * math.sin(t * 70) * (1 - seg(t, zas, zas + 0.5)) if t > zas else 0
    s = [cielo("#3f8a4a", "#163a20"), f"<g transform='translate({temblor:.1f},0)'>"]
    for i in range(5):   # rayos de luz entre las hojas
        x = 200 + i * 380 + 40 * math.sin(t * 0.4 + i)
        s.append(f"<path d='M{x - 30:.0f} 0 L{x + 50:.0f} 0 L{x + 230:.0f} 820 L{x + 60:.0f} 820 Z' fill='#e9ffb8' opacity='{0.12 + 0.05 * math.sin(t + i):.2f}'/>")
    for i, x in enumerate((120, 520, 980, 1450, 1820)):   # helechos al fondo
        sw = 6 * math.sin(t * 0.7 + i)
        s.append(f"<g transform='translate({x},820) rotate({sw:.1f})'>"
                 f"<path d='M0 0 Q-40 -300 30 -620' fill='none' stroke='#1d4a27' stroke-width='16' stroke-linecap='round'/>"
                 + "".join(f"<path d='M{-40 * (k / 10) ** 2 * 0 + 0:.0f} {-60 * k} q{sg * 90} -30 {sg * 150} 10 q{-sg * 70} 0 {-sg * 150} -10 Z' fill='#2c6b36' stroke='#1d4a27' stroke-width='4'/>"
                           for k in range(1, 10) for sg in (-1, 1)) + "</g>")
    s.append(suelo(800, "#6b4426", "#553219"))
    for x, y, sc, a, c in ((180, 830, 1.1, 8, "#c9732e"), (760, 870, 0.9, -12, "#a85b25"), (1350, 845, 1.2, 4, "#d9a03a"),
                           (1750, 880, 1.0, -6, "#b8552a"), (480, 960, 1.0, 14, "#d98a3a"), (1150, 990, 1.1, -8, "#8a4b20")):
        s.append(hoja_caida(x, y, sc, a, c))
    # la hormiga avanza despacio con las mandíbulas abiertas; ¡zas! se cierran; en la frase 4 salta
    hx = lerp(560, 860, seg(t, 0, m[2]))
    abre = 1.0 if t < zas else lerp(0.0, 1.0, seg(t, zas + 1.4, zas + 2.4))
    salto0 = m[4] + 1.0
    k = clamp((t - salto0) / 1.5)
    if t < salto0 - 0.4:
        ang, dy = 0, 0
    elif t < salto0:
        ang, dy = lerp(0, 28, seg(t, salto0 - 0.4, salto0)), 0
        abre = 1.0
    else:
        ang = 28 - 388 * ease(k) if k < 1 else 0
        dy = -420 * 4 * k * (1 - k)
        abre = 0.0 if k < 1 else lerp(0, 1, seg(t, salto0 + 1.6, salto0 + 2.4))
    hy = 740 + dy
    andando = 1.0 if t < m[2] else 0.0
    s.append(hormiga(hx, hy, 1.55, t, "#b5541f", anda=andando * 0.6, abre=abre, ang=ang))
    if t > salto0 and k < 0.35:   # polvo al despegar
        for i in range(7):
            a = math.pi + i / 6 * math.pi
            r = 40 + 200 * k
            s.append(f"<circle cx='{hx + 140 + r * math.cos(a):.0f}' cy='{830 + r * 0.4 * math.sin(a):.0f}' r='{26 * (1 - k * 2):.0f}' fill='#c9a27a' opacity='{1 - k / 0.35:.2f}'/>")
    # el colémbolo se acerca, roza los pelitos y sale despedido
    if t < zas:
        cx = lerp(1750, 1120, seg(t, m[1] - 0.5, zas - 0.2)); cy = 790 + 6 * math.sin(t * 9); ca = 0
    else:
        kk = clamp((t - zas) / 1.4)
        cx = 1120 + 900 * kk; cy = 790 - 700 * kk + 500 * kk * kk; ca = 720 * kk
    if t < zas + 1.4:
        s.append(colembolo(cx, cy, 0.9, t, ca))
    if zas < t < zas + 0.6:
        kk = seg(t, zas, zas + 0.6)
        s.append(f"<circle cx='{hx + 260:.0f}' cy='{hy:.0f}' r='{40 + 220 * kk:.0f}' fill='none' stroke='#fff' stroke-width='{14 * (1 - kk):.1f}' opacity='{1 - kk:.2f}'/>")
        for i in range(8):
            a = i / 8 * 2 * math.pi
            s.append(f"<path d='M{hx + 260 + 90 * math.cos(a):.0f} {hy + 90 * math.sin(a):.0f} L{hx + 260 + (120 + 200 * kk) * math.cos(a):.0f} {hy + (120 + 200 * kk) * math.sin(a):.0f}' stroke='#fff6a8' stroke-width='10' stroke-linecap='round' opacity='{1 - kk:.2f}'/>")
    s.append(destellos(hx + 260, hy, seg(t, zas + 0.1, zas + 1.5), 12, 280))
    s.append(dedalin(300 + 20 * math.sin(t * 0.8), 430 + 16 * math.sin(t * 1.6), 0.62, t,
                     ang=5 * math.sin(t * 1.4) - 14 * seg(t, zas, zas + 0.3) * (1 - seg(t, zas + 1, zas + 1.6))))
    s.append("</g>")
    return "".join(s)


def esc_desierto(t, dur, m):
    s = [cielo("#ffc768", "#fff1c4"), sol(1640, 250, 95, t, "#fff2a0", "#fff8d6")]
    for i in range(4):   # calima
        y = 560 + i * 26
        s.append(f"<path d='M0 {y} " + "".join(f"Q{x + 60} {y - 8 * math.sin(t * 3 + x * 0.02 + i):.0f} {x + 120} {y} " for x in range(0, 1920, 120)) + f"' fill='none' stroke='#fff' stroke-width='3' opacity='0.35'/>")
    s.append(f"<path d='M0 620 Q300 520 640 600 T1300 590 T1920 600 L1920 700 L0 700 Z' fill='#f0bf6e' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M0 660 Q500 640 960 660 T1920 655 L1920 1080 L0 1080 Z' fill='#f6d494' stroke='{INK}' stroke-width='{LW}'/>")
    for i, x in enumerate(range(60, 1900, 230)):
        s.append(f"<path d='M{x} {900 + (i % 3) * 50} q50 -18 100 0' fill='none' stroke='#e2a656' stroke-width='6' stroke-linecap='round'/>")
    # nido y comida
    nx, ny = 380, 800
    s.append(f"<ellipse cx='{nx}' cy='{ny + 52}' rx='110' ry='28' fill='#e7b56c' stroke='{INK}' stroke-width='6'/>"
             f"<ellipse cx='{nx}' cy='{ny + 52}' rx='46' ry='13' fill='#3a2010' stroke='{INK}' stroke-width='5'/>")
    fx = 1480
    comida_vis = t < m[1] + 0.3
    if comida_vis:
        s.append(f"<path d='M{fx - 30} 850 L{fx - 10} 818 L{fx + 28} 826 L{fx + 34} 852 Z' fill='#f4e3b2' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # fase 1: sale buscando comida en zigzag
    def ida(k):
        return lerp(nx, fx, k), 800 + 60 * math.sin(k * 5 * math.pi) * math.sin(k * math.pi)
    k1 = clamp((t - 0.3) / (m[1] - 0.6))
    k2 = clamp((t - m[1] - 0.4) / (m[2] + 2.6 - m[1] - 0.4))
    vuelta3 = m[3] + 2.6
    k3 = clamp((t - vuelta3) / (m[4] + 0.6 - vuelta3))
    # rastro
    if t < m[3]:
        pts = [ida(i / 60) for i in range(int(61 * k1))]
        s.append("".join(f"<circle cx='{x:.0f}' cy='{y + 56:.0f}' r='5' fill='#c98a4a' opacity='0.8'/>" for x, y in pts[::2]))
    if m[1] < t < m[3]:   # vuelta en línea recta, contando pasos
        nps = int(22 * k2)
        for i in range(nps):
            x = lerp(fx, nx, (i + 1) / 22)
            pop = seg(t, m[1] + 0.4 + (i + 1) / 22 * (m[2] + 2.2 - m[1]), m[1] + 0.7 + (i + 1) / 22 * (m[2] + 2.2 - m[1]))
            s.append(f"<circle cx='{x:.0f}' cy='862' r='{11 * (0.4 + 0.6 * pop):.1f}' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    if t < m[1]:
        x, y = ida(k1)
        x2, _ = ida(min(1, k1 + 0.01))
        s.append(hormiga(x, y, 0.9, t, "#8a3b1a", dire=1 if x2 >= x else -1, anda=1.3 if k1 < 1 else 0))
    elif t < m[3] - 0.2:
        x = lerp(fx, nx, k2); y = 800
        op = 1 - seg(t, m[2] + 2.6, m[2] + 3.2)
        s.append(hormiga(x, y, 0.9, t, "#8a3b1a", dire=-1, anda=1.5 if k2 < 1 else 0, carga=None, op=op))
        if k2 < 1:
            s.append(f"<path d='M{x - 150:.0f} 808 L{x - 130:.0f} 784 L{x - 110:.0f} 802 Z' fill='#f4e3b2' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    else:
        # con zancos: se pasa del nido
        z = seg(t, m[3] + 1.0, m[3] + 2.0)
        x = lerp(fx, 190, k3); y = 800
        op = seg(t, m[3] - 0.2, m[3] + 0.4)
        s.append(hormiga(x, y, 0.9, t, "#8a3b1a", dire=-1, anda=1.1 if 0 < k3 < 1 else 0, zancos=z, op=op,
                         fase=0 if k3 < 1 else 2 * math.sin(t * 6)))
        s.append(destellos(fx, 760, seg(t, m[3] + 1.0, m[3] + 2.4), 10, 160))
        if k3 >= 1:   # se para, confundida: espirales de "¿dónde estoy?"
            for i in range(3):
                kk = ((t - m[4]) * 0.8 + i / 3) % 1
                s.append(f"<path d='M{x - 60 + 40 * i:.0f} {660 - kk * 120:.0f} a14 14 0 1 1 14 14' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' opacity='{1 - kk:.2f}'/>")
            # flecha que marca dónde estaba el nido
            s.append(f"<path d='M{nx} {720 + 10 * math.sin(t * 5):.0f} l0 50 m-22 -22 l22 22 l22 -22' fill='none' stroke='#e8382f' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/>")
    s.append(dedalin(980 + 30 * math.sin(t * 0.7), 420 + 16 * math.sin(t * 1.7), 0.6, t, ang=5 * math.sin(t * 1.5)))
    return "".join(s)


def esc_balsa(t, dur, m):
    osc = seg(t, 0, 2.5)
    s = [cielo(mix("#8fc7ee", "#5c7389", osc), mix("#dff1ff", "#9fb2c2", osc))]
    for i, (cx, cy, sc) in enumerate([(-100, 120, 1.6), (500, 80, 1.3), (1100, 140, 1.5), (1600, 90, 1.4)]):
        s.append(nube((cx + t * 22) % 2300 - 300, cy, sc, mix("#ffffff", "#6f7f8f", osc)))
    for x in range(-20, 2000, 150):
        s.append(brizna(x, 800, 300 + (x * 7) % 200, t * 1.6, "#5fae4a", x * 0.01, 40))
    s.append(suelo(800, "#8a5a30", "#6e4422"))
    s.append(hormiguero(960, 806, 330, 150))
    # el agua sube
    wl = lerp(1100, 720, seg(t, m[1] - 0.4, m[2] + 0.6))
    forma = seg(t, m[2] + 0.4, m[2] + 3.2)
    for i, ((sx, sy), (bx, by), fa) in enumerate(BALSA):
        if forma < 1 and i % 2 == 0 or forma > 0:
            pass
    deriva = 40 * math.sin(t * 0.5) + lerp(0, 160, seg(t, m[3], dur))
    bob = 10 * math.sin(t * 1.8)
    rx, ry = 960 + deriva, wl - 12 + bob
    # balsa: base marrón + hormigas que llegan corriendo desde el hormiguero
    if forma > 0:
        s.append(f"<ellipse cx='{rx:.0f}' cy='{ry + 8:.0f}' rx='{250 * forma:.0f}' ry='{52 * forma:.0f}' fill='#4a2614' stroke='{INK}' stroke-width='7' opacity='{forma:.2f}'/>")
    for i, ((sx, sy), (bx, by), fa) in enumerate(BALSA):
        k = clamp(forma * 1.4 - (i % 7) * 0.06)
        x = lerp(960 + sx, rx + bx, k) + (1 - k) * 8 * math.sin(t * 7 + fa)
        y = lerp(760 + sy, ry + by, k)
        s.append(hormiguita(x, y, 1.25, fa * 60 + (1 - k) * 40 * math.sin(t * 5 + fa), "#b23a1c", t + fa))
    # aire atrapado (frase 3): brillo plateado bajo la balsa
    aire = seg(t, m[3] + 0.2, m[3] + 1.4)
    if aire > 0:
        s.append(f"<ellipse cx='{rx:.0f}' cy='{ry + 30:.0f}' rx='256' ry='30' fill='none' stroke='#eaf6ff' stroke-width='{8 * aire:.1f}' opacity='{0.9 * aire:.2f}'/>")
        for i in range(9):
            a = math.pi * (0.1 + 0.8 * i / 8)
            bx2 = rx - 250 * math.cos(a); by2 = ry + 30 + 22 * math.sin(a)
            s.append(f"<circle cx='{bx2:.0f}' cy='{by2:.0f}' r='{9 + 3 * math.sin(t * 4 + i):.1f}' fill='#ffffff' stroke='#9fd6ff' stroke-width='3' opacity='{aire:.2f}'/>")
        s.append(destellos(rx, ry + 30, seg(t, m[3] + 0.4, m[3] + 2.0), 14, 300, "#ffffff"))
    # agua
    ola = "".join(f"Q{x + 60} {wl + 14 * math.sin(t * 2.2 + x * 0.01):.0f} {x + 120} {wl:.0f} " for x in range(-120, 2040, 120))
    s.append(f"<path d='M-120 {wl:.0f} {ola} L2040 1080 L-120 1080 Z' fill='#4f8fc0' fill-opacity='0.82' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(10):
        ox = (i * 230 + t * 50) % 2100 - 90
        s.append(f"<path d='M{ox:.0f} {wl + 60 + (i * 53) % 250:.0f} q30 -10 60 0' fill='none' stroke='#cfe9ff' stroke-width='6' stroke-linecap='round' opacity='0.7'/>")
    # lluvia
    lluvia = seg(t, 0.3, 2.0)
    for x, y, v in LLUVIA:
        yy = (y + t * v) % (H + 100) - 50
        xx = (x - t * v * 0.2) % (W + 300) - 150
        s.append(f"<path d='M{xx:.0f} {yy:.0f} l-10 40' stroke='#dceeff' stroke-width='4' stroke-linecap='round' opacity='{0.75 * lluvia:.2f}'/>")
    s.append(dedalin(360 + 20 * math.sin(t * 0.9), 400 + 16 * math.sin(t * 1.5), 0.6, t, ang=6 * math.sin(t * 1.3)))
    return "".join(s)


def esc_hongos(t, dur, m):
    baja = seg(t, m[2] - 0.8, m[2] + 1.4)
    off = -600 * baja
    s = [cielo("#bfe8a8", "#eaf7d6", "cie4"), f"<g transform='translate(0,{off:.1f})'>"]
    # superficie: selva con plantas
    for i, x in enumerate((140, 600, 1100, 1700)):
        sw = 4 * math.sin(t * 0.8 + i)
        s.append(f"<g transform='translate({x},660) rotate({sw:.1f})'>"
                 f"<path d='M0 0 L0 -420' stroke='{INK}' stroke-width='26' stroke-linecap='round'/><path d='M0 0 L0 -420' stroke='#3f8a3c' stroke-width='14' stroke-linecap='round'/>"
                 + "".join(f"<path d='M0 {-120 - 90 * k} Q{sg * 120} {-200 - 90 * k} {sg * 220} {-150 - 90 * k} Q{sg * 120} {-110 - 90 * k} 0 {-120 - 90 * k} Z' fill='#4fbf4a' stroke='{INK}' stroke-width='6'/>"
                           for k, sg in ((0, -1), (1, 1), (2, -1), (3, 1)) ) + "</g>")
    s.append(f"<rect x='0' y='660' width='{W}' height='1100' fill='#8b5a2b'/>")
    s.append(f"<path d='M0 660 Q400 640 800 660 T1600 655 T1920 660' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, r in GUIJAS:
        s.append(f"<ellipse cx='{x:.0f}' cy='{y + 120:.0f}' rx='{r:.0f}' ry='{r * 0.6:.0f}' fill='#734a22' stroke='{INK}' stroke-width='4'/>")
    # entrada y túnel hasta la cámara
    ex = 1500
    s.append(f"<path d='M{ex - 40} 660 Q{ex - 60} 900 1350 1040 L1300 1000 Q{ex - 120} 880 {ex - 110} 660 Z' fill='#3d2414'/>")
    s.append(f"<path d='M{ex - 160} 662 Q{ex - 75} 610 {ex + 10} 662 Z' fill='#a8743e' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<ellipse cx='{ex - 75}' cy='664' rx='42' ry='12' fill='#2a170c'/>")
    # cámara con el jardín de hongos
    cx, cy = 900, 1220
    s.append(f"<ellipse cx='{cx}' cy='{cy}' rx='560' ry='230' fill='#3d2414' stroke='{INK}' stroke-width='{LW}'/>")
    brillo = seg(t, m[2] + 1.0, m[2] + 2.2)
    for hx, hy, r in HONGO:
        r2 = r * (1 + 0.04 * math.sin(t * 2 + hx))
        s.append(f"<circle cx='{cx + hx:.0f}' cy='{cy + 80 + hy:.0f}' r='{r2:.0f}' fill='{mix('#e9e0c8', '#fff8e6', brillo)}' stroke='{INK}' stroke-width='5'/>")
    for hx, hy, r in HONGO[::3]:
        s.append(f"<circle cx='{cx + hx - r * 0.3:.0f}' cy='{cy + 80 + hy - r * 0.3:.0f}' r='{r * 0.25:.0f}' fill='#ffffff' opacity='0.8'/>")
    # hormigas en el jardín: colocan hojas y comen hongo
    for i, (px, fa) in enumerate(((-280, 0), (-60, 1.7), (170, 3.1), (330, 4.4))):
        come = seg(t, m[2] + 1.2, m[2] + 2.0) * (1 if i % 2 else 0)
        mx = cx + px + 30 * math.sin(t * 0.6 + fa)
        s.append(hormiga(mx, cy + 18 - abs(px) * 0.12, 0.42, t, "#9c3d1c", dire=1 if i % 2 else -1, anda=0.6, fase=fa,
                         carga="#58c24a" if i % 2 == 0 else None, come=come))
    # fila de cortadoras por la superficie, cada una con su trozo de hoja
    for i in range(8):
        x = (i * 230 + t * 105) % 1840 - 340
        if x < ex - 90:
            s.append(hormiga(x, 610, 0.55, t, "#9c3d1c", fase=i * 1.1, carga=["#58c24a", "#7fd35a", "#3fae4a"][i % 3]))
    s.append("</g>")
    s.append(destellos(cx, cy + 80 + off, seg(t, m[2] + 1.2, m[2] + 2.8), 14, 380))
    s.append(destellos(cx, cy + 40 + off, seg(t, m[3] + 0.3, m[3] + 1.9), 12, 330, "#ffffff"))
    dx = lerp(380, 300, baja); dy = lerp(380, 470, baja) + 14 * math.sin(t * 1.6)
    s.append(dedalin(dx, dy, 0.6, t, ang=5 * math.sin(t * 1.3), luz=0.7 * baja))
    return "".join(s)


def tierra(cx, cy, r, t, hormigas=0.0):
    s = [f"<defs><clipPath id='globo'><circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}'/></clipPath>"
         f"<radialGradient id='atm'><stop offset='0.85' stop-color='#8fd8ff' stop-opacity='0.6'/><stop offset='1' stop-color='#8fd8ff' stop-opacity='0'/></radialGradient></defs>",
         f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r * 1.12:.0f}' fill='url(#atm)'/>",
         f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}' fill='#2d8fe0'/>", "<g clip-path='url(#globo)'>"]
    gira = (t * 30) % (r * 4)
    conts = [(-0.55, -0.35, 0.42, 0.3), (-0.35, 0.3, 0.25, 0.4), (0.25, -0.3, 0.3, 0.38), (0.35, 0.25, 0.22, 0.32), (0.85, -0.1, 0.35, 0.28), (-1.2, 0.0, 0.3, 0.45)]
    for k in (-1, 0, 1):
        for i, (ux, uy, rx, ry) in enumerate(conts):
            x = cx + ux * r + gira - r * 4 * k - r * 2
            s.append(f"<ellipse cx='{x + r * 2:.0f}' cy='{cy + uy * r:.0f}' rx='{rx * r:.0f}' ry='{ry * r:.0f}' fill='#4fbf4a' stroke='{INK}' stroke-width='6' transform='rotate({i * 23} {x + r * 2:.0f} {cy + uy * r:.0f})'/>")
    if hormigas > 0:
        n = int(260 * hormigas)
        for px, py, ph in PUNTOS[:n]:
            if px * px + py * py < 0.95:
                s.append(hormiguita(cx + px * r, cy + py * r, 0.32 * r / 300, ph * 360, "#2a1a14", t + ph * 5))
    s.append(f"<circle cx='{cx - r * 0.35:.0f}' cy='{cy - r * 0.4:.0f}' r='{r * 0.9:.0f}' fill='#ffffff' opacity='0.1'/></g>")
    s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(s)


def elefante(x, y, s):
    c = "#9aa3ad"
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            + "".join(f"<rect x='{lx}' y='10' width='26' height='58' rx='8' fill='{c}' stroke='{INK}' stroke-width='6'/>" for lx in (-70, -36, 20, 50))
            + f"<path d='M-84 0 Q-100 -14 -104 10' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
            f"<ellipse cx='-10' cy='0' rx='86' ry='56' fill='{c}' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='72' cy='-24' r='40' fill='{c}' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M100 -10 Q130 30 112 70 L98 66 Q110 32 84 4 Z' fill='{c}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse cx='50' cy='-20' rx='26' ry='36' fill='#b9c1c9' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='86' cy='-34' r='6' fill='{INK}'/></g>")


def pajaro(x, y, s, t):
    al = 14 * math.sin(t * 6)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-40 0 L-70 -14 L-66 12 Z' fill='#2f7fd6' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='0' rx='44' ry='30' fill='#4aa3ff' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='38' cy='-22' r='20' fill='#4aa3ff' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M56 -24 L76 -18 L56 -12 Z' fill='#ffb52e' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='44' cy='-26' r='5' fill='{INK}'/>"
            f"<path d='M-10 -6 Q10 {-40 - al:.0f} 26 -4 Z' fill='#2f7fd6' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M-6 28 L-6 44 M10 28 L10 44' stroke='{INK}' stroke-width='5'/></g>")


def esc_tierra(t, dur, m):
    k = seg(t, 0, m[1] + 0.5)
    s = [cielo(mix("#8fd8ff", "#060b2a", k), mix("#e9fbff", "#18225a", k), "esp")]
    for x, y, r, f in ESTRELLAS:
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{k * (0.5 + 0.5 * math.sin(t * 2 + f)):.2f}'/>")
    balanza = seg(t, m[4] - 0.3, m[4] + 0.8)
    ty = lerp(1500, 600, seg(t, 0.2, m[1] + 1.0))
    tx = lerp(960, 330, balanza)
    tr = lerp(300, 140, balanza)
    ty = lerp(ty, 470, balanza)
    hz = seg(t, m[3] + 0.1, m[3] + 2.2)
    s.append(tierra(tx, ty, tr, t, hz))
    # anillo de hormigas en fila alrededor de la Tierra (frase 3)
    if hz > 0:
        for i in range(36):
            a = i / 36 * 2 * math.pi + t * 0.5
            ax = tx + tr * 1.25 * math.cos(a); ay = ty + tr * 1.25 * math.sin(a) * 0.35
            if math.sin(a) > -0.2 or True:
                s.append(f"<g opacity='{hz:.2f}'>{hormiguita(ax, ay, 0.9 * tr / 300, math.degrees(a) + 90, '#4a2a1a', t + i)}</g>")
        s.append(destellos(tx, ty, seg(t, m[3] + 0.3, m[3] + 2.0), 14, tr * 1.4))
    # estudios científicos (frase 2): hojitas que orbitan
    est = seg(t, m[2], m[2] + 0.8) * (1 - seg(t, m[3], m[3] + 0.6))
    if est > 0:
        for i in range(8):
            a = i / 8 * 2 * math.pi + t * 0.6
            px = tx + 420 * math.cos(a); py = ty + 330 * math.sin(a)
            s.append(f"<g transform='translate({px:.0f},{py:.0f}) rotate({10 * math.sin(t + i):.1f})' opacity='{est:.2f}'>"
                     f"<rect x='-34' y='-44' width='68' height='88' rx='6' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                     + "".join(f"<path d='M-20 {-26 + j * 14} L20 {-26 + j * 14}' stroke='#9aa3ad' stroke-width='5' stroke-linecap='round'/>" for j in range(4))
                     + f"<path d='M-20 30 l10 8 l18 -18' fill='none' stroke='#2bb04a' stroke-width='6' stroke-linecap='round'/></g>")
    # balanza (frase 4): montón de hormigas contra aves y mamíferos
    if balanza > 0:
        inc = 13 * seg(t, m[4] + 1.0, m[4] + 2.4) + 1.5 * math.sin(t * 2) * seg(t, m[4] + 2.4, m[4] + 3)
        px, py = 1120, 470
        g = [f"<g opacity='{balanza:.2f}'>",
             f"<path d='M{px - 70} 860 L{px + 70} 860 L{px + 20} 820 L{px - 20} 820 Z' fill='#c98a4a' stroke='{INK}' stroke-width='7'/>",
             f"<rect x='{px - 14}' y='{py}' width='28' height='320' fill='#d9a35a' stroke='{INK}' stroke-width='7'/>"]
        L = 400
        a = math.radians(-inc)
        lx, ly = px - L * math.cos(a), py - L * math.sin(a) * -1
        rx_, ry_ = px + L * math.cos(a), py + L * math.sin(a) * -1
        ly = py + L * math.sin(math.radians(inc)); ry_ = py - L * math.sin(math.radians(inc))
        g.append(f"<path d='M{lx:.0f} {ly:.0f} L{rx_:.0f} {ry_:.0f}' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
                 f"<path d='M{lx:.0f} {ly:.0f} L{rx_:.0f} {ry_:.0f}' stroke='#d9a35a' stroke-width='12' stroke-linecap='round'/>"
                 f"<circle cx='{px}' cy='{py}' r='18' fill='#e8573c' stroke='{INK}' stroke-width='6'/>")
        for (bx, by), lado in (((lx, ly), 0), ((rx_, ry_), 1)):
            g.append(f"<path d='M{bx - 170:.0f} {by + 200:.0f} L{bx:.0f} {by:.0f} L{bx + 170:.0f} {by + 200:.0f}' fill='none' stroke='{INK}' stroke-width='5'/>")
            if lado == 0:
                for j in range(22):
                    fila = 0 if j < 8 else (1 if j < 14 else (2 if j < 19 else 3))
                    ini = (0, 8, 14, 19)[fila]; nf = (8, 6, 5, 3)[fila]
                    u = ((j - ini) + 0.5) / nf - 0.5
                    g.append(hormiguita(bx + u * (300 - fila * 60), by + 180 - fila * 34, 1.5, 20 * math.sin(j * 2.1) + (180 if j % 2 else 0), "#3a2418", t + j))
            else:
                g.append(elefante(bx - 55, by + 128, 0.95))
                g.append(pajaro(bx + 120, by + 150, 0.85, t))
            g.append(f"<path d='M{bx - 190:.0f} {by + 200:.0f} L{bx + 190:.0f} {by + 200:.0f} Q{bx + 150:.0f} {by + 250:.0f} {bx:.0f} {by + 252:.0f} Q{bx - 150:.0f} {by + 250:.0f} {bx - 190:.0f} {by + 200:.0f} Z' fill='#f6c343' stroke='{INK}' stroke-width='7'/>")
        g.append("</g>")
        s.append("".join(g))
    dx = lerp(1560, 1640, k) if balanza < 0.5 else lerp(1640, 1780, balanza)
    s.append(dedalin(dx, lerp(900, 640, k) + 16 * math.sin(t * 1.5) - 330 * balanza, lerp(0.6, 0.45, balanza), t, ang=6 * math.sin(t * 1.2)))
    return "".join(s)


def esc_final(t, dur, m):
    k = seg(t, 0, 4)
    s = [cielo(mix("#ffb26b", "#ff7a5c", k), mix("#ffe7a8", "#ffc98a", k), "atar")]
    s.append(f"<circle cx='960' cy='{lerp(560, 650, k):.0f}' r='130' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    for i, x in enumerate(range(-40, 2000, 130)):
        s.append(brizna(x, 820, 300 + (i * 97) % 240, t, "#7bbf5a", i * 0.7, 44))
    s.append(margarita(1780, 830, 0.85, t))
    s.append(suelo(800, "#b9773f", "#9a5f2e"))
    s.append(hormiguero(330, 806, 260, 170))
    for i in range(6):
        x = 1500 - ((i * 240 + t * 90) % 1440)
        if x > 420:
            s.append(hormiga(x, 790, 0.5, t, "#4a2a1a", dire=-1, fase=i * 1.2, carga="#58c24a" if i % 2 else None))
    ex = lerp(-150, 560, seg(t, 0, 2.5)) + 20 * math.sin(t * 1.3)
    ey = 520 + 22 * math.sin(t * 2.2)
    s.append(dedalin(ex, ey, 0.8, t, ang=8 * math.sin(t * 1.7), guino=(m[3] + 0.4 < t < m[3] + 0.8)))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,330) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='330' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, 330, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, 330, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(900, 345, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, 350, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1180, 330, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Cuántas hormigas hay en el mundo?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Cuántas hormigas crees que hay en el mundo?",
                "La respuesta, en la última parada… ¡te va a dejar con la boca abierta!",
                "Hoy viajamos al mundo de las hormigas con Dedalín, nuestro dedal volador.",
                "¡Suscríbete a Mundo Curioso cinco mil y despegamos!"]},
    {"titulo": "1. Las mandíbulas más rápidas", "escena": esc_trampa, "tarjeta": "CAPÍTULO 1 · MANDÍBULAS RELÁMPAGO",
     "frases": ["Primera parada: el suelo de una selva tropical. Entre las hojas caídas patrulla una hormiga muy especial.",
                "Es una hormiga mandíbula trampa, y lleva sus mandíbulas abiertas del todo, como un cepo.",
                "Cuando algo le roza los pelitos sensores… ¡zas! Las cierra a hasta doscientos treinta kilómetros por hora.",
                "Es uno de los golpes más rápidos de todo el reino animal: dura menos de una milésima de segundo.",
                "Y si golpea el suelo con ellas… ¡sale disparada por los aires como un muelle!"],
     "grandes": {2: "230 km/h"}, "extra": 1.2},
    {"titulo": "2. La hormiga que cuenta pasos", "escena": esc_desierto, "tarjeta": "CAPÍTULO 2 · LA HORMIGA QUE CUENTA",
     "frases": ["Segunda parada: el desierto del Sáhara, a pleno sol. Aquí no hay caminos, solo arena que quema.",
                "Una hormiga del desierto se aleja de su nido buscando comida… y después vuelve en línea recta.",
                "¿Cómo sabe cuánto tiene que andar? ¡Cuenta sus pasos!",
                "Unos científicos le pusieron unos zancos diminutos en las patas… y al volver, ¡se pasó de largo el nido!",
                "Con las patas más largas daba pasos más largos, pero ella seguía contando los mismos."],
     "grandes": {2: "¡CUENTA PASOS!"}, "extra": 1.0},
    {"titulo": "3. Balsas vivas", "escena": esc_balsa, "tarjeta": "CAPÍTULO 3 · BALSAS VIVAS",
     "frases": ["Tercera parada: un bosque de Sudamérica… ¡y empieza a llover muchísimo!",
                "El agua inunda el hormiguero de unas hormigas de fuego. ¿Se ahogarán?",
                "¡No! En menos de dos minutos se agarran unas a otras con las patas y forman una balsa viva.",
                "Sus pelitos atrapan burbujas de aire, así que la balsa no se hunde: puede flotar durante días.",
                "Pero lo que nos espera bajo tierra es todavía más sorprendente…"],
     "grandes": {2: "¡BALSA VIVA!"}},
    {"titulo": "4. Granjeras desde hace millones de años", "escena": esc_hongos, "tarjeta": "CAPÍTULO 4 · LAS GRANJERAS",
     "frases": ["Cuarta parada: una fila de hormigas cortadoras de hojas, cada una con un trozo de hoja enorme a cuestas.",
                "Lo curioso es que no se comen las hojas.",
                "Las llevan al hormiguero y con ellas alimentan un jardín de hongos… ¡y lo que comen es el hongo!",
                "Son granjeras, y llevan cultivando hongos unos cincuenta millones de años.",
                "Los humanos empezamos a cultivar hace solo unos miles de años. ¡Nos ganaron por muchísimo!"],
     "grandes": {3: "50 MILLONES DE AÑOS"}},
    {"titulo": "5. ¿Cuántas hormigas hay?", "escena": esc_tierra, "tarjeta": "CAPÍTULO 5 · LA GRAN CUENTA",
     "frases": ["Última parada: Dedalín sube y sube, hasta ver la Tierra entera.",
                "Y ahora sí, la gran pregunta: ¿cuántas hormigas hay en el mundo?",
                "Unos científicos juntaron casi quinientos estudios de todos los continentes para calcularlo.",
                "Hay unos veinte mil billones de hormigas: ¡dos millones y medio por cada persona!",
                "Y todas juntas pesan más que todas las aves y todos los mamíferos salvajes del planeta."],
     "grandes": {3: "20.000 BILLONES"}, "extra": 1.5},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así termina el viaje de Dedalín por el mundo de las hormigas, mientras el sol se pone sobre el hormiguero.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
