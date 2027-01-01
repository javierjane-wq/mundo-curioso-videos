"""Episodio: "Viaje con las aves más asombrosas del planeta" con Cometín, una cometa aventurera (personaje original).

Datos (verificados el 01-01-2027):
- Cuervos que no olvidan una cara: en 2006 John Marzluff y su equipo (Universidad de Washington, Seattle)
  atraparon y anillaron cuervos con una máscara de goma «peligrosa»; desde entonces los cuervos regañaban y
  acosaban a quien paseara con esa máscara (e ignoraban una máscara «neutra»). En un paseo, 47 de los 53 cuervos
  que se cruzaron gritaron a la persona enmascarada, y el porcentaje de cuervos que se unía al escándalo se
  duplicó aunque la mayoría nunca había sido atrapada (aprendizaje social); siguieron haciéndolo unos 7 años
  o más (National Wildlife Federation, «Crows Can Distinguish Faces in a Crowd», 2012; Futura-Sciences
  09-11-2026 «How long can a crow hold a grudge?»).
- El ave lira soberbia (Menura novaehollandiae, sureste de Australia) es una gran imitadora: en la naturaleza
  copia cantos, llamadas y aleteos de muchas otras aves (unas 20 especies); el macho despliega su cola sobre la
  cabeza. Chook, un ave lira del zoo de Adelaida (murió en 2011 con 32 años), imitaba martillos, taladros y
  sierras (los aprendió al construirse el recinto de los pandas) y la alarma de un coche; no hay grabaciones de
  aves lira salvajes imitando máquinas (The Conversation, Hollis Taylor, 02-02-2014 «Lyrebirds mimicking
  chainsaws: fact or lie?»; CBC The Nature of Things «World's greatest mimic»).
- Huevo de kiwi: una hembra de kiwi marrón (Nueva Zelanda) de 1,7 kg puso un huevo de 406 g, «casi una cuarta
  parte de su masa»: el huevo más grande de un ave en proporción a su cuerpo (Guinness World Records «Largest bird
  egg relative to body size»); según Audubon (citado por Snopes 09-12-2020) es como si una mujer diera a luz a
  un niño de cuatro años ya crecido.
- Wisdom, albatros de Laysan del atolón de Midway, fue anillada en 1956 por Chandler Robbins (USGS); con al menos
  74 años puso un huevo en 2024 y su polluelo nació el 30-01-2025: es el ave salvaje más vieja conocida. El USGS
  calcula que desde 1956 ha volado más de 4.800.000 km (3 millones de millas) (NPR 14-02-2025; Wikipedia
  «Wisdom (albatross)»; Guinness World Records «Oldest wild bird»). Ida y vuelta a la Luna: 2 x 384.400 km.
- Aguja colipinta (Limosa lapponica baueri), etiqueta 234684, de solo 5 meses: despegó de Alaska el 13-10-2022
  y, sin posarse ni parar a comer ni descansar, llegó a Ansons Bay (Tasmania, Australia) 11 días y 1 hora
  después: 13.560 km, la migración sin escalas más larga de un ave (Guinness World Records, récord y noticia del
  03-01-2023). En estos vuelos pueden quemar más de la mitad de su peso (GWR; Eric Woehler, BirdLife Tasmania).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2027-01-01-historia"
TITULO = "Viaje con las aves más asombrosas del planeta"
VOZ = "em_alex"
VELOCIDAD = 0.95
MUSICA = 27

W, H = 1920, 1080
rng = np.random.default_rng(20270101)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 700), rng.uniform(1.5, 4.0), rng.uniform(0, 6.3)) for _ in range(90)]
HOJAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0, 6.3), rng.uniform(30, 70)) for _ in range(18)]
CONFETI = [(rng.uniform(0, 6.283), rng.uniform(0.5, 1.0), rng.choice(["#ff4f8b", "#ffd23f", "#2ec4b6", "#7ad3ff", "#b388ff"])) for _ in range(30)]
CUERVOS_NUBE = [(rng.uniform(0, 6.283), rng.uniform(150, 330), rng.uniform(-120, 60), rng.uniform(0.7, 1.3), rng.uniform(0.55, 0.8)) for _ in range(16)]


# ================= piezas comunes =================
def grad(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def nube(x, y, s, op=1.0, col="#ffffff"):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 40 Q10 -8 62 4 Q92 -42 150 -4 Q214 -16 232 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def nubes(t, lista, vel=18, op=1.0, col="#ffffff"):
    s = []
    for i, (cx, cy, sc) in enumerate(lista):
        x = (cx + t * vel * (1 + i * 0.25)) % 2400 - 300
        s.append(nube(x, cy, sc, op, col))
    return "".join(s)


def bandada(t, x0, y0, n=5, s=1.0, vel=80, col=INK, fase=0.0):
    """Pajaritos lejanos en forma de V que cruzan el cielo."""
    out = []
    for i in range(n):
        dx = (i % 2 * 2 - 1) * ((i + 1) // 2) * 40 * s
        dy = ((i + 1) // 2) * 26 * s
        x = (x0 + t * vel - abs(dx) * 0.9) % 2300 - 200
        y = y0 + dy + 6 * math.sin(t * 2 + i)
        w = 14 * s * math.sin(t * 8 + i + fase)
        out.append(f"<path d='M{x - 22 * s:.0f} {y + w:.0f} Q{x - 10 * s:.0f} {y - 12 * s:.0f} {x:.0f} {y:.0f} "
                   f"Q{x + 10 * s:.0f} {y - 12 * s:.0f} {x + 22 * s:.0f} {y + w:.0f}' fill='none' stroke='{col}' "
                   f"stroke-width='{5 * s:.1f}' stroke-linecap='round'/>")
    return "".join(out)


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


def estrellas(t, op=1.0):
    if op <= 0.01:
        return ""
    return "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * (0.75 + 0.25 * math.sin(t * 2 + f)):.1f}' fill='#fff8d8' opacity='{op:.2f}'/>"
                   for x, y, r, f in ESTRELLAS)


def cometin(x, y, s, t, ang=0.0, guino=False, sorpresa=0.0, op=1.0):
    """Cometín: cometa romboidal de cuatro colores con varillas, ojos que parpadean y cola de lazos."""
    parp = 0.12 if (t % 3.3) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    # cola ondulante con lazos
    pts = []
    for i in range(9):
        k = i / 8
        px = -20 * k - 130 * k * k + 18 * math.sin(t * 4 - i * 0.9)
        py = 140 + 300 * k
        pts.append((px, py))
    d = f"M0 140 " + " ".join(f"L{px:.0f} {py:.0f}" for px, py in pts[1:])
    g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    for i, c in zip((2, 4, 6, 8), ("#ff4f6d", "#ffd23f", "#4fc3f7", "#7bd88f")):
        px, py = pts[i]
        a = 20 * math.sin(t * 5 + i)
        g.append(f"<g transform='translate({px:.0f},{py:.0f}) rotate({a:.0f})'>"
                 f"<path d='M0 0 L-26 -16 L-26 16 Z M0 0 L26 -16 L26 16 Z' fill='{c}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<circle r='6' fill='{c}' stroke='{INK}' stroke-width='4'/></g>")
    # rombo de cuatro triángulos
    g.append(f"<path d='M0 -130 L90 -10 L0 0 Z' fill='#ffd23f'/><path d='M90 -10 L0 140 L0 0 Z' fill='#ff8a3d'/>"
             f"<path d='M0 140 L-90 -10 L0 0 Z' fill='#ff4f6d'/><path d='M-90 -10 L0 -130 L0 0 Z' fill='#4fc3f7'/>")
    g.append(f"<path d='M0 -130 L0 140 M-90 -10 L90 -10' stroke='#8a5a2b' stroke-width='7' stroke-linecap='round' opacity='0.55'/>")
    g.append(f"<path d='M0 -130 L90 -10 L0 140 L-90 -10 Z' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cara
    for ex in (-30, 30):
        g.append(f"<ellipse cx='{ex}' cy='-22' rx='20' ry='{22 + 4 * sorpresa:.0f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        g.append(f"<g transform='translate({ex + 4},-18) scale(1,{parp})'><circle r='10' fill='{INK}'/><circle cx='-3' cy='-4' r='4' fill='#fff'/></g>")
    if sorpresa > 0.5:
        g.append(f"<ellipse cx='0' cy='38' rx='14' ry='18' fill='#8a2a2a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-24 30 Q0 54 24 30' fill='#8a2a2a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<circle cx='-52' cy='20' r='10' fill='#ff9aa8' opacity='0.7'/><circle cx='52' cy='20' r='10' fill='#ff9aa8' opacity='0.7'/>")
    g.append("</g>")
    return "".join(g)


def ondas(x, y, t, k, col="#ffffff", n=3, r0=40, dir_=1):
    """Arcos de sonido que salen de un pico."""
    if k <= 0:
        return ""
    s = []
    for i in range(n):
        f = ((t * 1.4 + i / n) % 1)
        r = r0 + f * 140
        s.append(f"<path d='M{x + dir_ * r * 0.5:.0f} {y - r * 0.8:.0f} Q{x + dir_ * r:.0f} {y:.0f} {x + dir_ * r * 0.5:.0f} {y + r * 0.8:.0f}' "
                 f"fill='none' stroke='{col}' stroke-width='9' stroke-linecap='round' opacity='{k * (1 - f):.2f}'/>")
    return "".join(s)


def gritos(x, y, k, t, dir_=1, col="#ff3b3b"):
    """Rayitas de enfado (graznidos)."""
    if k <= 0:
        return ""
    s = []
    for i, a in enumerate((-35, 0, 35)):
        r = 40 + 10 * math.sin(t * 20 + i)
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        x1, y1 = x + dir_ * ca * 25, y + sa * 25
        x2, y2 = x + dir_ * ca * (25 + r), y + sa * (25 + r)
        s.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='{col}' stroke-width='8' stroke-linecap='round' opacity='{k:.2f}'/>")
    return "".join(s)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def colinas(t, y0=800, c1="#7cc96b", c2="#5aa84f"):
    return (f"<path d='M0 {y0} Q300 {y0 - 90} 640 {y0 - 20} T1280 {y0 - 30} T1920 {y0 - 10} L1920 1080 L0 1080 Z' fill='{c1}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M0 {y0 + 110} Q400 {y0 + 40} 900 {y0 + 100} T1920 {y0 + 80} L1920 1080 L0 1080 Z' fill='{c2}' stroke='{INK}' stroke-width='{LW}'/>")


# ================= capítulo 0: gancho =================
def esc_intro(t, dur, m):
    s = [grad("gi", "#5cc2ff", "#d8f3ff")]
    s.append(f"<circle cx='1500' cy='260' r='150' fill='#fff3b0' opacity='0.5'/><circle cx='1500' cy='260' r='80' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nubes(t, [(100, 220, 1.2), (800, 150, 0.9), (1400, 380, 1.0), (1900, 260, 0.8)], 30))
    s.append(colinas(t, 860))
    s.append(arbol(1700, 930, 0.42, t))
    s.append(arbol(1380, 900, 0.32, t, '#6cc25a', '#58ab48'))
    # gran bandada que cruza desde el primer fotograma (muchas V)
    s.append(bandada(t, 200, 330, 7, 1.3, 220))
    s.append(bandada(t, 900, 480, 5, 1.0, 190, fase=1))
    s.append(bandada(t, 1500, 250, 5, 0.8, 160, fase=2))
    # aguja colipinta en miniatura que pasa veloz en el gancho (el pájaro de los 11 días)
    k = seg(t, 0.0, m[1])
    gx, gy = lerp(1700, -250, k), 420 - 120 * math.sin(k * math.pi)
    s.append(aguja(gx, gy, 0.75, t, vuela=True, dirx=-1))
    # Cometín entra zumbando y se queda
    e = seg(t, 0, 2.2)
    cx = lerp(260, 760, e) + lerp(0, 160, seg(t, m[2], m[2] + 2))
    cy = 560 + 24 * math.sin(t * 2.1) - 40 * math.sin(e * math.pi)
    ang = lerp(-30, 0, e) + 8 * math.sin(t * 1.7)
    if t > m[-1] - 0.2:   # ¡despegamos!: se va hacia arriba a la derecha
        k2 = seg(t, m[-1], dur)
        cx += lerp(0, 1300, k2); cy -= lerp(0, 380, k2); ang += 20 * k2
    s.append(cometin(cx, cy, 1.0, t, ang, guino=(m[3] + 1.0 < t < m[3] + 1.4), sorpresa=1.0 if t < m[1] else 0.0))
    return "".join(s)


# ================= capítulo 1: cuervos =================
def cuervo(x, y, s, t, dirx=1, grita=0.0, vuela=False, anilla=False, fase=0.0):
    """Cuervo negro azulado de perfil (mira a la derecha si dirx=1)."""
    parp = 0.15 if ((t + fase) % 3.1) < 0.12 else 1
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    if not vuela:
        g.append(f"<path d='M-4 36 L-10 78 M14 36 L12 78' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
                 f"<path d='M-24 80 L6 80 M0 80 L26 80' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
        if anilla:
            g.append(f"<rect x='-16' y='52' width='14' height='12' rx='3' fill='#d8dde4' stroke='{INK}' stroke-width='4'/>")
    # cola en abanico
    g.append(f"<path d='M-50 6 L-128 -6 L-132 22 L-120 40 L-46 24 Z' fill='#1b1e2b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='8' rx='66' ry='40' fill='#262a3b' stroke='{INK}' stroke-width='7'/>")
    if vuela:
        a = math.sin(t * 11 + fase)
        g.append(f"<path d='M-20 0 Q-10 {-90 * a - 20:.0f} -90 {-110 * a:.0f} Q-60 {-40 * a:.0f} 30 4 Z' fill='#1b1e2b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-46 -6 Q0 -30 40 0 Q10 30 -60 22 Z' fill='#1b1e2b' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M-50 14 l-18 8 M-40 20 l-16 10' stroke='#3c4257' stroke-width='4' stroke-linecap='round'/>")
    # cabeza y pico
    ab = 12 * grita * (0.6 + 0.4 * abs(math.sin(t * 18)))
    g.append(f"<circle cx='56' cy='-28' r='32' fill='#262a3b' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M80 -38 L132 {-28 - ab * 0.4:.0f} L82 -24 Z' fill='#2f3340' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<path d='M80 -22 L124 {-18 + ab:.0f} L78 -12 Z' fill='#2f3340' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    if grita > 0.3:
        g.append(f"<path d='M78 -36 q-14 -12 -30 -8' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<g transform='translate(62,-36) scale(1,{parp})'><circle r='10' fill='#f2efe8'/><circle cx='3' r='6' fill='#111'/><circle cx='1' cy='-3' r='2.5' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def persona_mascara(x, y, s, t, anda=1.0):
    """Persona con abrigo y una máscara de goma gruñona (verde, cejas gordas, nariz grande)."""
    p = math.sin(t * 6) * anda
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>",
         "<ellipse cx='0' cy='4' rx='80' ry='12' fill='#000' opacity='0.15'/>"]
    # piernas
    for sg, c in ((1, "#2d3a64"), (-1, "#34447a")):
        g.append(f"<path d='M0 -150 L{sg * 30 * p:.0f} -10' stroke='{INK}' stroke-width='38' stroke-linecap='round'/>"
                 f"<path d='M0 -150 L{sg * 30 * p:.0f} -10' stroke='{c}' stroke-width='26' stroke-linecap='round'/>"
                 f"<ellipse cx='{sg * 30 * p + 14:.0f}' cy='-4' rx='28' ry='12' fill='#3b2a20' stroke='{INK}' stroke-width='5'/>")
    # brazo de atrás
    g.append(f"<path d='M-10 -290 L{-40 - 20 * p:.0f} -175' stroke='{INK}' stroke-width='34' stroke-linecap='round'/>"
             f"<path d='M-10 -290 L{-40 - 20 * p:.0f} -175' stroke='#a8683a' stroke-width='22' stroke-linecap='round'/>")
    # abrigo
    g.append(f"<path d='M-62 -300 Q0 -330 62 -300 L74 -130 Q0 -112 -74 -130 Z' fill='#c8884a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M0 -310 L0 -124' stroke='#8a5a2b' stroke-width='6'/><circle cx='12' cy='-250' r='6' fill='{INK}'/><circle cx='12' cy='-200' r='6' fill='{INK}'/>")
    g.append(f"<path d='M-50 -312 Q0 -292 50 -312 L40 -288 Q0 -272 -40 -288 Z' fill='#e24a4a' stroke='{INK}' stroke-width='5'/>")
    # brazo de delante
    g.append(f"<path d='M20 -290 L{50 + 20 * p:.0f} -175' stroke='{INK}' stroke-width='34' stroke-linecap='round'/>"
             f"<path d='M20 -290 L{50 + 20 * p:.0f} -175' stroke='#c8884a' stroke-width='22' stroke-linecap='round'/>"
             f"<circle cx='{50 + 20 * p:.0f}' cy='-168' r='16' fill='#f2c4a0' stroke='{INK}' stroke-width='5'/>")
    # cabeza con máscara
    g.append(f"<path d='M-52 -350 Q-60 -440 0 -446 Q60 -440 52 -350 Q40 -312 0 -310 Q-40 -312 -52 -350 Z' fill='#86b64e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-54 -410 Q-40 -470 0 -462 Q30 -480 56 -420 Q40 -440 20 -432 Q0 -450 -20 -436 Q-40 -446 -54 -410 Z' fill='#5a3b24' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M-42 -392 L-8 -380 M42 -392 L8 -380' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
    g.append(f"<circle cx='-22' cy='-368' r='8' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='22' cy='-368' r='8' fill='#fff' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<circle cx='-20' cy='-367' r='3.5' fill='{INK}'/><circle cx='24' cy='-367' r='3.5' fill='{INK}'/>")
    g.append(f"<path d='M0 -372 Q30 -350 10 -336 Q0 -330 -10 -336' fill='#6f9c3c' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<path d='M-26 -322 Q0 -340 26 -322' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='-34' cy='-340' r='5' fill='#5f8a34'/><circle cx='36' cy='-398' r='4' fill='#5f8a34'/>")
    g.append("</g>")
    return "".join(g)


def arbol(x, base, s, t, col="#5fb14f", col2="#4a9a3f"):
    sw = 4 * math.sin(t * 0.9 + x)
    return (f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"
            f"<path d='M-26 0 L-18 -300 L18 -300 L26 0 Z' fill='#8a5a36' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-10 -200 L-120 -330 M10 -250 L130 -370' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M-10 -200 L-120 -330 M10 -250 L130 -370' stroke='#8a5a36' stroke-width='14' stroke-linecap='round'/>"
            f"<g transform='rotate({sw:.1f},0,-300)'>"
            f"<circle cx='-120' cy='-420' r='120' fill='{col2}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='120' cy='-440' r='120' fill='{col2}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='0' cy='-500' r='150' fill='{col}' stroke='{INK}' stroke-width='{LW}'/></g></g>")


def esc_cuervos(t, dur, m):
    s = [grad("gc", "#8fd3ff", "#e6f7ff")]
    s.append(nubes(t, [(200, 200, 1.0), (900, 140, 0.8), (1500, 260, 0.9)], 14))
    # edificios del campus al fondo
    for i, (bx, bw, bh, c) in enumerate([(480, 240, 260, "#d9a679"), (760, 200, 320, "#c98f62"), (1000, 260, 240, "#e0b48a")]):
        s.append(f"<rect x='{bx}' y='{820 - bh}' width='{bw}' height='{bh}' fill='{c}' stroke='{INK}' stroke-width='7'/>")
        for vy in range(820 - bh + 30, 800, 60):
            for vx in range(bx + 24, bx + bw - 30, 52):
                s.append(f"<rect x='{vx}' y='{vy}' width='28' height='34' fill='#bfe6ff' stroke='{INK}' stroke-width='4'/>")
        s.append(f"<path d='M{bx - 10} {820 - bh} L{bx + bw / 2:.0f} {820 - bh - 60} L{bx + bw + 10} {820 - bh} Z' fill='#9c4a3a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<rect x='0' y='820' width='{W}' height='260' fill='#7cc96b' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 900 Q700 870 1920 905 L1920 960 Q700 925 0 955 Z' fill='#e8d9b8' stroke='{INK}' stroke-width='6'/>")
    s.append(arbol(1600, 840, 1.0, t))
    s.append(arbol(260, 840, 0.75, t, "#6cc25a", "#58ab48"))
    # persona con la máscara: entra caminando
    anda = seg(t, 0.3, m[1] + 2.0)
    px = lerp(-180, 880, anda) + lerp(0, 160, seg(t, m[4] + 2.5, dur))
    andando = 1.0 if (0.3 < t < m[1] + 2.0 or t > m[4] + 2.5) else 0.0
    # frase 2: atrapan y anillan a un cuervo (destello plateado en el suelo)
    reconoce = seg(t, m[3] + 0.4, m[3] + 1.2)
    escandalo = seg(t, m[4] - 0.2, m[4] + 1.2)
    sw = 6 * math.sin(t * 30) * reconoce * (1 - escandalo * 0.5)   # susto
    s.append(persona_mascara(px + sw * (1 if andando == 0 else 0), 925, 0.95, t, andando))
    # cuervos posados en las ramas del árbol
    posados = [(1480, 400, 1), (1735, 380, -1), (1600, 300, 1), (1400, 520, 1), (1790, 540, -1)]
    for i, (cx, cy, d) in enumerate(posados):
        salta = 8 * abs(math.sin(t * 10 + i)) * reconoce
        mira = -1 if (reconoce > 0.5 and px < cx) else d
        g = reconoce * (0.5 + 0.5 * math.sin(t * 7 + i))
        s.append(cuervo(cx, cy - salta, 0.62, t, mira, grita=g, anilla=(i == 1), fase=i))
        s.append(gritos(cx + mira * 80 * 0.62, cy - 30, g * (1 - escandalo), t, mira))
    # frase 2: un cuervo en el suelo con su anilla nueva que brilla
    if m[2] - 0.3 < t < m[3] + 0.5:
        k = seg(t, m[2] - 0.3, m[2] + 0.5) * (1 - seg(t, m[3] - 0.2, m[3] + 0.5))
        vuela = t > m[2] + 3.2
        fx = 1160 + lerp(0, 300, seg(t, m[2] + 3.2, m[3] + 0.5)); fy = 860 - lerp(0, 420, seg(t, m[2] + 3.2, m[3] + 0.5))
        s.append(f"<g opacity='{k:.2f}'>{cuervo(fx, fy, 0.75, t, 1, anilla=True, vuela=vuela)}</g>")
        s.append(destellos(fx - 6, fy + 45, seg(t, m[2] + 1.2, m[2] + 2.6), 8, 90, "#ffffff"))
    # frase 4: ¡escándalo! una nube de cuervos rodea a la persona
    if escandalo > 0:
        for i, (a0, r, dy, v, sc) in enumerate(CUERVOS_NUBE):
            a = a0 + t * v * 1.4
            r2 = lerp(900, r, escandalo)
            cx = px + r2 * math.cos(a); cy = 560 + dy + 0.45 * r2 * math.sin(a)
            d = -1 if math.cos(a) > 0 else 1
            s.append(cuervo(cx, cy, sc, t, d, grita=0.9, vuela=True, fase=i))
            s.append(gritos(cx + d * 75 * sc, cy - 25 * sc, 0.9 * escandalo, t + i, d))
    # Cometín observa desde arriba a la izquierda
    s.append(cometin(430, 400 + 16 * math.sin(t * 1.9), 0.62, t, 6 * math.sin(t * 1.3), sorpresa=escandalo))
    return "".join(s)


# ================= capítulo 2: ave lira =================
def helecho(x, base, s, t, fase=0.0, col="#3f9a4a"):
    out = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"]
    for i, a in enumerate((-60, -30, 0, 30, 60)):
        sw = 4 * math.sin(t * 1.2 + fase + i)
        out.append(f"<g transform='rotate({a + sw:.1f})'><path d='M0 0 Q-20 -120 0 -220' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
        for j in range(6):
            yy = -30 - j * 32; ll = 50 - j * 6
            out.append(f"<path d='M{-6 + j * 1.5:.0f} {yy} q{-ll} -10 {-ll - 4} -24 M{-2 + j * 1.5:.0f} {yy} q{ll} -10 {ll + 4} -24' fill='none' stroke='{col}' stroke-width='11' stroke-linecap='round'/>")
        out.append("</g>")
    out.append("</g>")
    return "".join(out)


def eucalipto(x, s, t):
    return (f"<g transform='translate({x:.0f},0) scale({s:.2f},1)'>"
            f"<path d='M-40 1080 Q-30 500 -20 -20 L20 -20 Q30 500 40 1080 Z' fill='#e8e2d6' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-14 900 Q-4 700 -12 500 M10 700 Q18 500 8 300 M-8 250 Q0 120 -6 40' fill='none' stroke='#b9ad99' stroke-width='6' stroke-linecap='round'/></g>")


def ave_lira(x, y, s, t, abre=0.0, canta=0.0, parp_f=0.0):
    """Ave lira soberbia macho: cuerpo pardo, patas largas y cola con dos plumas en forma de lira y plumas finas."""
    parp = 0.15 if ((t + parp_f) % 3.6) < 0.13 else 1
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    # cola: dibujada hacia arriba desde el obispillo y girada (cerrada = hacia atrás, abierta = sobre la cabeza)
    ang = lerp(-58, -8, abre)
    esp = lerp(3, 30, abre)
    temb = 3 * math.sin(t * 14) * abre
    g.append(f"<g transform='translate(-70,-10) rotate({ang + temb:.1f})'>")
    for i in range(11):   # plumas finas (filoplumas) en abanico
        a = lerp(-esp * 0.9, esp * 0.9, i / 10)
        c = 20 * math.sin(t * 2 + i)
        g.append(f"<path d='M0 0 Q{-20 + c:.0f} -200 {a * 9:.0f} -420' transform='rotate({a * 0.4:.1f})' fill='none' stroke='#f3efe6' stroke-width='9' stroke-linecap='round' opacity='0.95'/>")
        g.append(f"<path d='M0 0 Q{-20 + c:.0f} -200 {a * 9:.0f} -420' transform='rotate({a * 0.4:.1f})' fill='none' stroke='#bdb3a2' stroke-width='3' stroke-linecap='round'/>")
    for sg in (-1, 1):    # las dos plumas con forma de lira
        a = sg * esp
        d = f"M0 0 C{sg * 60} -120 {sg * -40} -300 {sg * 70} -430 C{sg * 100} -470 {sg * 150} -450 {sg * 140} -410"
        g.append(f"<g transform='rotate({a * 0.7:.1f})'>"
                 f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='34' stroke-linecap='round'/>"
                 f"<path d='{d}' fill='none' stroke='#c9783a' stroke-width='22' stroke-linecap='round'/>"
                 f"<path d='{d}' fill='none' stroke='#6b3b1c' stroke-width='22' stroke-dasharray='10 18' stroke-linecap='butt'/></g>")
    g.append("</g>")
    # patas
    g.append(f"<path d='M-10 40 L-18 150 M24 40 L30 150' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
             f"<path d='M-42 152 L2 152 M8 152 L54 152' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    # cuerpo
    g.append(f"<path d='M-100 0 Q-80 -70 10 -66 Q90 -60 96 0 Q80 60 0 62 Q-80 56 -100 0 Z' fill='#8a5a36' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-70 -10 Q0 -40 60 -10' fill='none' stroke='#6e4527' stroke-width='10' stroke-linecap='round'/>")
    # cuello y cabeza
    g.append(f"<path d='M50 -40 Q80 -100 100 -130 L140 -110 Q110 -60 90 -10 Z' fill='#8a5a36' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<circle cx='120' cy='-136' r='36' fill='#8a5a36' stroke='{INK}' stroke-width='7'/>")
    ab = 14 * canta * abs(math.sin(t * 16))
    g.append(f"<path d='M150 -146 L196 {-136 - ab * 0.3:.0f} L152 -128 Z' fill='#3a3a3a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<path d='M150 -126 L188 {-124 + ab:.0f} L150 -116 Z' fill='#3a3a3a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<g transform='translate(128,-144) scale(1,{parp})'><circle r='10' fill='#f2efe8'/><circle cx='3' r='6' fill='#111'/><circle cx='1' cy='-3' r='2.5' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def pajarito_icono(x, y, s, col, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<circle r='46' fill='#ffffff' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-26 12 Q-30 -20 0 -20 Q26 -20 24 6 Q10 24 -26 12 Z' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='12' cy='-24' r='13' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M24 -26 L36 -22 L24 -18 Z' fill='#ffb020' stroke='{INK}' stroke-width='3'/>"
            f"<circle cx='15' cy='-26' r='3' fill='{INK}'/></g>")


def icono_martillo(x, y, s, op, t):
    a = 20 * math.sin(t * 12)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<circle r='62' fill='#fff' stroke='{INK}' stroke-width='6'/><g transform='rotate({a - 30:.0f})'>"
            f"<rect x='-6' y='-20' width='12' height='62' rx='4' fill='#c98f62' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='-30' y='-38' width='60' height='22' rx='4' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/></g></g>")


def icono_taladro(x, y, s, op, t):
    r = (t * 900) % 360
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<circle r='62' fill='#fff' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-34 -18 L18 -18 L18 8 L-34 8 Z' fill='#ffb020' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M-26 8 L-10 8 L-14 38 L-30 38 Z' fill='#3a3a3a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M18 -10 L44 -8 L18 -2 Z' fill='#9aa3ad' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<path d='M26 -14 l0 10 M34 -12 l0 8' stroke='{INK}' stroke-width='3' transform='rotate({r:.0f},32,-7)'/></g>")


def icono_coche(x, y, s, op, t):
    luz = "#ff3b3b" if int(t * 6) % 2 else "#ffd23f"
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<circle r='62' fill='#fff' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-40 10 L-34 -8 L-18 -24 L18 -24 L32 -8 L42 10 L42 20 L-40 20 Z' fill='#4fc3f7' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<path d='M-14 -18 L12 -18 L22 -6 L-24 -6 Z' fill='#e8f6ff' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='-22' cy='22' r='9' fill='{INK}'/><circle cx='24' cy='22' r='9' fill='{INK}'/>"
            f"<circle cx='0' cy='-32' r='8' fill='{luz}' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M-14 -40 l-8 -8 M14 -40 l8 -8' stroke='{luz}' stroke-width='5' stroke-linecap='round'/></g>")


def esc_lira(t, dur, m):
    s = [grad("gl", "#bfe8b0", "#eaf7d8")]
    # rayos de luz entre los árboles
    s.append("<defs><linearGradient id='rl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.55'/>"
             "<stop offset='1' stop-color='#fffbe0' stop-opacity='0'/></linearGradient></defs>")
    for i in range(4):
        x = 300 + i * 450 + 40 * math.sin(t * 0.3 + i)
        s.append(f"<path d='M{x:.0f} 0 L{x + 120:.0f} 0 L{x + 360:.0f} 1080 L{x + 160:.0f} 1080 Z' fill='url(#rl)' opacity='{0.6 + 0.2 * math.sin(t * 0.8 + i):.2f}'/>")
    for x, sc in ((140, 1.0), (560, 0.7), (1380, 0.8), (1820, 1.1)):
        s.append(eucalipto(x, sc, t))
    s.append(f"<path d='M0 840 Q480 800 960 830 T1920 820 L1920 1080 L0 1080 Z' fill='#7a5a3a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 930 Q600 900 1200 930 T1920 925 L1920 1080 L0 1080 Z' fill='#654a30'/>")
    for x, b, sc, f in ((60, 880, 1.0, 0), (380, 860, 0.8, 1), (1560, 870, 0.9, 2), (1850, 890, 1.1, 3)):
        s.append(helecho(x, b, sc, t, f))
    # ave lira: canta (frase 1), abre la cola (frase 2)
    canta = seg(t, m[1] - 0.2, m[1] + 0.4)
    abre = seg(t, m[2] + 0.2, m[2] + 1.8)
    lx, ly = 1000, 690
    s.append(ave_lira(lx, ly + 3 * math.sin(t * 3), 1.0, t, abre=abre, canta=canta * (0.6 + 0.4 * math.sin(t * 2))))
    bx, by = lx + 195, ly - 136
    s.append(ondas(bx, by, t, canta * (1 - seg(t, m[4] + 3.5, dur)), "#ffffff", 3, 30))
    # pajaritos imitados que salen flotando (frases 1-3)
    cols = ["#ff5a5a", "#4fc3f7", "#ffd23f", "#7bd88f", "#c77dff", "#ff9a3d"]
    if m[1] - 0.2 < t < m[4] + 0.5:
        fin = 1 - seg(t, m[4] - 0.3, m[4] + 0.4)
        for i, c in enumerate(cols):
            k = ((t - m[1]) * 0.35 + i / 6) % 1
            x = bx + 60 + k * 520 + 30 * math.sin(t * 2 + i)
            y = by + 60 - k * 420 + 40 * math.sin(i * 2.3)
            s.append(pajarito_icono(x, y, 0.9 + 0.3 * math.sin(k * math.pi), c, canta * fin * math.sin(k * math.pi)))
    # frase 4: Chook del zoo imita martillos, taladros y la alarma de un coche
    maq = seg(t, m[4] + 0.2, m[4] + 0.9) * (1 - seg(t, m[5] - 0.3, m[5] + 0.3))
    if maq > 0:
        for i, (f, ox, oy, t0) in enumerate(((icono_martillo, 1370, 420, 0.4), (icono_taladro, 1560, 560, 2.0), (icono_coche, 1400, 700, 3.8))):
            k = seg(t, m[4] + t0, m[4] + t0 + 0.5)
            sc = (0.6 + 0.6 * ease(k)) * (1 + 0.06 * math.sin(t * 9 + i))
            s.append(f(ox, oy + 8 * math.sin(t * 3 + i), sc, k * maq, t))
    # frase 5: se oscurece un poco, misterio
    osc = seg(t, m[5], m[5] + 1.5)
    if osc > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#0b1d3a' opacity='{0.45 * osc:.2f}'/>")
    cx = 420 - lerp(0, 700, seg(t, m[5] + 1.0, dur)); cy = 420 + 18 * math.sin(t * 1.7) - lerp(0, 200, seg(t, m[5] + 1.0, dur))
    s.append(cometin(cx, cy, 0.62, t, 6 * math.sin(t * 1.2), sorpresa=seg(t, m[2] + 0.5, m[2] + 1.0) * (1 - seg(t, m[3], m[3] + 0.3))))
    return "".join(s)


# ================= capítulo 3: kiwi =================
def kiwi(x, y, s, t, rayos=0.0, huevo=0.0, olfatea=1.0):
    """Kiwi marrón: cuerpo de pera peludo, sin alas visibles, pico largo y fino, patas gruesas."""
    parp = 0.15 if (t % 3.4) < 0.13 else 1
    pico = 10 * math.sin(t * 5) * olfatea
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>",
         f"<ellipse cx='0' cy='150' rx='150' ry='16' fill='#000' opacity='0.25'/>"]
    # patas
    for lx in (-40, 30):
        g.append(f"<path d='M{lx} 70 L{lx - 6} 140' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>"
                 f"<path d='M{lx} 70 L{lx - 6} 140' stroke='#c9b48a' stroke-width='18' stroke-linecap='round'/>"
                 f"<path d='M{lx - 6} 146 l-30 4 M{lx - 6} 146 l6 8 M{lx - 6} 146 l34 2' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    cuerpo = "#7a5433"
    g.append(f"<path d='M-150 20 Q-150 -100 -30 -100 Q60 -100 100 -40 Q130 10 110 60 Q80 110 -30 110 Q-150 110 -150 20 Z' "
             f"fill='{cuerpo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' fill-opacity='{1 - 0.3 * rayos:.2f}'/>")
    if rayos < 0.9:   # plumas como pelo
        for i in range(16):
            hx = -120 + (i % 8) * 30; hy = -50 + (i // 8) * 70 + (i % 3) * 8
            g.append(f"<path d='M{hx} {hy} q8 14 2 28' fill='none' stroke='#5a3b22' stroke-width='5' stroke-linecap='round' opacity='{1 - rayos:.2f}'/>")
    if rayos > 0:
        g.append(f"<ellipse cx='-25' cy='10' rx='118' ry='90' fill='#bfe9ff' opacity='{0.6 * rayos:.2f}' stroke='#ffffff' stroke-width='6' stroke-dasharray='14 10'/>")
    if huevo > 0:
        r = lerp(0.3, 1.0, ease(huevo))
        g.append(f"<ellipse cx='-30' cy='12' rx='{100 * r:.0f}' ry='{76 * r:.0f}' fill='#ffffff' opacity='{0.35 * huevo:.2f}'/>")
        g.append(f"<ellipse cx='-30' cy='12' rx='{82 * r:.0f}' ry='{62 * r:.0f}' fill='#fbf6e9' stroke='{INK}' stroke-width='7' opacity='{huevo:.2f}'/>")
        g.append(f"<ellipse cx='-55' cy='-8' rx='{22 * r:.0f}' ry='{12 * r:.0f}' fill='#fff' opacity='{huevo:.2f}'/>")
    # cabeza y pico
    g.append(f"<circle cx='100' cy='-40' r='52' fill='{cuerpo}' stroke='{INK}' stroke-width='7' fill-opacity='{1 - 0.3 * rayos:.2f}'/>")
    g.append(f"<path d='M60 -60 Q100 -40 80 10' fill='none' stroke='{cuerpo}' stroke-width='30' stroke-linecap='round'/>")
    g.append(f"<g transform='rotate({pico:.1f},142,-38)'><path d='M142 -48 Q262 -12 312 128 Q304 134 296 128 Q248 8 140 -26 Z' fill='#e9dcc0' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M146 -50 l26 -14 M148 -42 l30 -4' stroke='{INK}' stroke-width='3' stroke-linecap='round'/></g>")
    g.append(f"<g transform='translate(118,-54) scale(1,{parp})'><circle r='8' fill='#111'/><circle cx='-2' cy='-3' r='2.5' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def mama_nino(x, y, s, op, t):
    """Comparación: una mamá y, dentro de un huevo dibujado con línea discontinua, un niño de unos cuatro años."""
    if op <= 0:
        return ""
    sw = 3 * math.sin(t * 2)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            # mamá
            f"<path d='M-150 0 L-170 -60 M-110 0 L-96 -60' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
            f"<path d='M-200 -60 L-176 -260 L-100 -260 L-70 -60 Z' fill='#ff7aa8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-176 -240 L-214 -140 M-100 -240 L-66 -150' stroke='{INK}' stroke-width='20' stroke-linecap='round'/>"
            f"<path d='M-176 -240 L-214 -140 M-100 -240 L-66 -150' stroke='#f2c4a0' stroke-width='10' stroke-linecap='round'/>"
            f"<circle cx='-138' cy='-310' r='46' fill='#f2c4a0' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-186 -300 Q-190 -372 -138 -364 Q-84 -370 -90 -300 Q-100 -340 -138 -338 Q-176 -340 -186 -300 Z' fill='#5a3b24' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='-154' cy='-310' r='5' fill='{INK}'/><circle cx='-122' cy='-310' r='5' fill='{INK}'/>"
            f"<ellipse cx='-138' cy='-286' rx='10' ry='12' fill='#8a2a2a' stroke='{INK}' stroke-width='4'/>"
            # huevo con el niño dentro
            f"<g transform='rotate({sw:.1f},110,-150)'>"
            f"<ellipse cx='110' cy='-150' rx='120' ry='160' fill='#fff8e8' stroke='{INK}' stroke-width='8' stroke-dasharray='26 16'/>"
            f"<path d='M92 -40 L86 0 M126 -40 L132 0' stroke='{INK}' stroke-width='14' stroke-linecap='round' transform='translate(0,-20)'/>"
            f"<rect x='70' y='-170' width='80' height='110' rx='20' fill='#4fc3f7' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M72 -150 L40 -110 M148 -150 L180 -110' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
            f"<path d='M72 -150 L40 -110 M148 -150 L180 -110' stroke='#f2c4a0' stroke-width='8' stroke-linecap='round'/>"
            f"<circle cx='110' cy='-210' r='40' fill='#f2c4a0' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M72 -214 Q74 -262 110 -256 Q150 -262 148 -214 Q136 -238 110 -236 Q84 -238 72 -214 Z' fill='#d6a24a' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='96' cy='-210' r='5' fill='{INK}'/><circle cx='124' cy='-210' r='5' fill='{INK}'/>"
            f"<path d='M96 -190 Q110 -178 124 -190' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g></g>")


def esc_kiwi(t, dur, m):
    s = [grad("gk", "#0d1b45", "#24407a"), estrellas(t, 0.9)]
    s.append(f"<circle cx='1560' cy='250' r='130' fill='#fff7d0' opacity='0.18'/><circle cx='1560' cy='250' r='70' fill='#fff3c0' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='1540' cy='236' r='12' fill='#e9dfa8'/><circle cx='1580' cy='272' r='8' fill='#e9dfa8'/>")
    # siluetas de helechos arborescentes
    for x, sc in ((160, 1.2), (520, 0.9), (1300, 1.0), (1780, 1.3)):
        s.append(f"<path d='M{x} 1080 L{x + 6} {820 - 300 * sc:.0f}' stroke='#142a3f' stroke-width='{24 * sc:.0f}'/>")
        for i in range(7):
            a = -160 + i * 25 + 4 * math.sin(t + i + x)
            s.append(f"<path d='M{x + 6} {820 - 300 * sc:.0f} q{math.cos(math.radians(a)) * 110 * sc:.0f} {-50 * sc:.0f} {math.cos(math.radians(a)) * 220 * sc:.0f} {math.sin(math.radians(a)) * -60 * sc + 60 * sc:.0f}' fill='none' stroke='#1b3a4f' stroke-width='{16 * sc:.0f}' stroke-linecap='round'/>")
    s.append(f"<path d='M0 840 Q480 810 960 835 T1920 830 L1920 1080 L0 1080 Z' fill='#3b2e2a' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, a, l in HOJAS:
        if y > 860:
            s.append(f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='{l * 0.4:.0f}' ry='9' fill='#6b4a2a' transform='rotate({a * 20:.0f},{x:.0f},{y:.0f})'/>")
    # luciérnagas
    for i in range(10):
        fx = (i * 197 + 60 * math.sin(t * 0.7 + i)) % W; fy = 480 + (i * 83) % 330 + 20 * math.sin(t + i)
        s.append(f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='16' fill='#fff59d' opacity='{0.2 + 0.15 * math.sin(t * 3 + i):.2f}'/><circle cx='{fx:.0f}' cy='{fy:.0f}' r='5' fill='#fffde0'/>")
    # kiwi: entra olfateando (frase 1), rayos X (frase 2), huevo (frase 3)
    entra = seg(t, 0.3, m[1] + 1.5)
    rx = seg(t, m[2] + 0.6, m[2] + 1.8)
    hv = seg(t, m[3] - 0.1, m[3] + 1.2)
    compara = seg(t, m[4] - 0.2, m[4] + 0.8)
    kx = lerp(-300, 940, entra) - lerp(0, 380, compara)
    ky = 700 + (4 * abs(math.sin(t * 6)) if entra < 1 else 0)
    if rx > 0:   # halo de rayos X
        s.append(f"<circle cx='{kx - 30:.0f}' cy='{ky:.0f}' r='{260 * ease(rx):.0f}' fill='#9fe3ff' opacity='{0.18 * rx:.2f}'/>")
    s.append(kiwi(kx, ky, 1.15, t, rayos=rx, huevo=hv, olfatea=1 - hv))
    s.append(destellos(kx - 34, ky + 14, seg(t, m[3] + 0.6, m[3] + 2.4), 12, 240))
    # comparación humana (frase 4)
    s.append(mama_nino(1400, 880, 1.15 * (0.7 + 0.3 * ease(compara)), compara, t))
    s.append(cometin(400, 400 + 16 * math.sin(t * 1.8), 0.6, t, 5 * math.sin(t * 1.3), sorpresa=hv * (1 - compara)))
    return "".join(s)


# ================= capítulo 4: albatros Wisdom =================
def albatros(x, y, s, t, vuela=False, anilla=True, fase=0.0, dirx=1):
    """Albatros de Laysan: cabeza y cuerpo blancos, lomo y alas pardo-negruzcos, mancha oscura en el ojo, pico rosado."""
    parp = 0.15 if ((t + fase) % 3.9) < 0.13 else 1
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    if vuela:
        a = math.sin(t * 3 + fase) * 0.35
        g.append(f"<path d='M-20 -10 Q-200 {-120 * a - 40:.0f} -420 {-160 * a - 10:.0f} Q-250 {-20 * a + 30:.0f} -20 20 Z' fill='#3a3230' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-10 50 L-14 120 M24 50 L26 120' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                 f"<path d='M-40 124 L6 118 L-6 126 Z M-2 124 L48 118 L34 126 Z' fill='#e9a0a8' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
        if anilla:
            g.append(f"<rect x='-24' y='84' width='20' height='16' rx='4' fill='#e53935' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<path d='M-150 10 L-200 -4 L-196 22 Z' fill='#f4f1ea' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M-160 10 Q-140 -60 0 -62 Q110 -60 120 0 Q110 64 0 66 Q-130 64 -160 10 Z' fill='#f7f5ef' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    if not vuela:
        g.append(f"<path d='M-170 4 Q-80 -70 60 -46 Q50 0 -40 30 Q-120 40 -170 4 Z' fill='#3a3230' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-20 -10 Q200 {-120 * math.sin(t * 3 + fase) * 0.35 - 40:.0f} 360 {-160 * math.sin(t * 3 + fase) * 0.35 - 10:.0f} Q200 30 20 20 Z' fill='#3a3230' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M70 -30 Q110 -90 150 -100 L180 -80 Q140 -40 118 10 Z' fill='#f7f5ef' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<circle cx='168' cy='-98' r='42' fill='#f7f5ef' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M200 -106 Q250 -100 280 -84 Q284 -72 272 -70 Q240 -80 202 -84 Z' fill='#e6a9a9' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M262 -86 Q282 -80 280 -70 Q270 -70 262 -76 Z' fill='#3a3230'/>")
    g.append(f"<ellipse cx='176' cy='-106' rx='18' ry='11' fill='#5a4a44' opacity='0.8'/>")
    g.append(f"<g transform='translate(180,-106) scale(1,{parp})'><circle r='7' fill='#111'/><circle cx='-2' cy='-2' r='2.5' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def polluelo(x, y, s, t, op=1.0):
    parp = 0.15 if (t % 2.9) < 0.13 else 1
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<ellipse cx='0' cy='0' rx='70' ry='58' fill='#8e8a86' stroke='{INK}' stroke-width='7'/>"
            + "".join(f"<path d='M{-50 + i * 20} {-30 + (i % 2) * 10} q6 -14 14 0' fill='none' stroke='#b5b0aa' stroke-width='5' stroke-linecap='round'/>" for i in range(6))
            + f"<circle cx='44' cy='-50' r='32' fill='#9a9590' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M70 -56 L104 -48 L70 -40 Z' fill='#3a3230' stroke='{INK}' stroke-width='4'/>"
            f"<g transform='translate(54,-56) scale(1,{parp})'><circle r='6' fill='#111'/><circle cx='-2' cy='-2' r='2' fill='#fff'/></g></g>")


def esc_albatros(t, dur, m):
    espacio_k = seg(t, m[4] - 0.2, m[4] + 1.2)
    dia = [grad("ga", "#6fd0ff", "#dff6ff")]
    # frase 2: pasan los años (el sol sube y baja deprisa)
    anos = seg(t, m[2] + 0.5, m[2] + 3.5)
    sy = 250 + 140 * math.sin(anos * 14 * math.pi) if 0 < anos < 1 else 250
    dia.append(f"<circle cx='1520' cy='{sy:.0f}' r='75' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    dia.append(nubes(t * (1 + 12 * (0 < anos < 1)), [(200, 210, 0.9), (1000, 150, 0.8), (1700, 300, 0.7)], 16))
    ola = "".join(f"Q{60 + i * 120:.0f} {600 + 10 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 605 " for i in range(17))
    dia.append(f"<path d='M0 605 {ola} L1920 1080 L0 1080 Z' fill='#2a9fe0' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(7):
        sx = (i * 300 + t * 30) % 2000 - 40
        dia.append(f"<path d='M{sx:.0f} {660 + (i * 37) % 80:.0f} q30 -12 60 0' fill='none' stroke='#bfe9ff' stroke-width='6' stroke-linecap='round' opacity='0.7'/>")
    dia.append(f"<path d='M100 1080 Q160 760 700 740 Q1300 720 1820 800 Q1900 900 1920 1080 Z' fill='#f2dfa8' stroke='{INK}' stroke-width='{LW}'/>")
    for gx in (260, 480, 1500, 1700, 1250):
        dia.append(f"<path d='M{gx - 30} 820 q10 -50 30 -60 M{gx} 820 q0 -60 10 -74 M{gx + 30} 820 q-6 -50 -30 -62' fill='none' stroke='#5aa84f' stroke-width='9' stroke-linecap='round'/>")
    # albatros vecinos al fondo
    dia.append(albatros(450, 760, 0.55, t, fase=1.3, anilla=False))
    dia.append(albatros(1640, 770, 0.5, t, fase=2.1, anilla=False, dirx=-1))
    # nido con Wisdom
    dia.append(f"<ellipse cx='1000' cy='880' rx='230' ry='52' fill='#c9a86a' stroke='{INK}' stroke-width='{LW}'/>"
               f"<ellipse cx='1000' cy='870' rx='150' ry='26' fill='#a9864c'/>")
    wy = 770 + 4 * math.sin(t * 2)
    dia.append(albatros(900, wy, 0.95, t))
    # frase 3: el huevo se abre y sale el polluelo
    nace = seg(t, m[3] + 2.5, m[3] + 3.5)
    if nace < 1:
        tiembla = 6 * math.sin(t * 30) * seg(t, m[3] + 1.2, m[3] + 2.5)
        dia.append(f"<ellipse cx='{1120 + tiembla:.0f}' cy='852' rx='40' ry='50' fill='#fbf6e9' stroke='{INK}' stroke-width='6' opacity='{1 - nace:.2f}'/>")
    if nace > 0:
        dia.append(polluelo(1140, 830, 0.75 * (0.6 + 0.4 * ease(nace)), t, nace))
        dia.append(destellos(1140, 820, seg(t, m[3] + 2.5, m[3] + 4.0), 10, 150))
    # frase 1: lupa sobre la anilla
    lupa = seg(t, m[1] + 1.0, m[1] + 1.6) * (1 - seg(t, m[2] + 0.2, m[2] + 0.8))
    if lupa > 0:
        ax, ay = 900 - 0.95 * 14, wy + 0.95 * 92
        dia.append(f"<g opacity='{lupa:.2f}'><circle cx='{ax:.0f}' cy='{ay:.0f}' r='{70 * lupa:.0f}' fill='#ffffff' fill-opacity='0.25' stroke='{INK}' stroke-width='9'/>"
                   f"<line x1='{ax + 50:.0f}' y1='{ay + 50:.0f}' x2='{ax + 120:.0f}' y2='{ay + 120:.0f}' stroke='{INK}' stroke-width='18' stroke-linecap='round'/></g>")
        dia.append(destellos(ax, ay, seg(t, m[1] + 1.4, m[1] + 2.8), 8, 110, "#ffffff"))
    dia.append(cometin(420, 400 + 16 * math.sin(t * 1.8), 0.6, t, 5 * math.sin(t * 1.3), sorpresa=nace * (1 - seg(t, m[3] + 5, m[3] + 5.5))))
    s = []
    if espacio_k < 1:
        s.append("".join(dia))
    if espacio_k > 0:
        # frase 4: la distancia de su vida = ir a la Luna y volver más de seis veces
        e = [f"<g opacity='{espacio_k:.2f}'>", grad("gesp", "#0b0a2e", "#24185a"), estrellas(t, 1.0)]
        ex, ey, lx, ly = 480, 600, 1460, 540
        e.append(f"<circle cx='{ex}' cy='{ey}' r='150' fill='#2f8fe0' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M{ex - 110} {ey - 60} q40 -40 90 -10 q30 30 -10 60 q-40 20 -80 -20 Z M{ex + 30} {ey + 40} q50 -30 90 10 q-10 60 -60 60 q-40 -20 -30 -70 Z' fill='#4caf50' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{lx}' cy='{ly}' r='80' fill='#d9d6cf' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle cx='{lx - 25}' cy='{ly - 20}' r='16' fill='#b9b5ad'/><circle cx='{lx + 28}' cy='{ly + 22}' r='12' fill='#b9b5ad'/>")
        vueltas = clamp((t - m[4] - 0.8) / max(1.0, dur - m[4] - 2.0)) * 6
        for v in range(6):   # arcos de ida y vuelta que se van dibujando
            k = clamp(vueltas - v)
            if k <= 0:
                continue
            arriba = 170 + v * 38
            d = f"M{ex + 120} {ey - 80} Q{(ex + lx) / 2:.0f} {ey - arriba - 200:.0f} {lx - 70} {ly - 40}"
            d2 = f"M{lx - 70} {ly + 40} Q{(ex + lx) / 2:.0f} {ey + arriba - 60:.0f} {ex + 120} {ey + 80}"
            col = ["#ffd23f", "#ff8a3d", "#ff4f6d", "#c77dff", "#4fc3f7", "#7bd88f"][v]
            e.append(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='7' stroke-dasharray='6 16' stroke-linecap='round' opacity='{min(1, k * 2):.2f}'/>")
            if k > 0.5:
                e.append(f"<path d='{d2}' fill='none' stroke='{col}' stroke-width='7' stroke-dasharray='6 16' stroke-linecap='round' opacity='{min(1, (k - 0.5) * 2):.2f}'/>")
        # el albatros vuela por el arco actual
        v = min(5, int(vueltas)); k = vueltas - v
        arriba = 170 + v * 38
        if k < 0.5:
            u = k * 2
            p0, p1, p2 = (ex + 120, ey - 80), ((ex + lx) / 2, ey - arriba - 200), (lx - 70, ly - 40); dirx = 1
        else:
            u = (k - 0.5) * 2
            p0, p1, p2 = (lx - 70, ly + 40), ((ex + lx) / 2, ey + arriba - 60), (ex + 120, ey + 80); dirx = -1
        bx = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0]
        by = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]
        e.append(albatros(bx, by, 0.32, t * 2, vuela=True, anilla=False, dirx=dirx))
        e.append(destellos(lx, ly, seg(t, dur - 2.2, dur - 0.6), 12, 160))
        e.append("</g>")
        s.append("".join(e))
    return "".join(s)


# ================= capítulo 5: aguja colipinta =================
def aguja(x, y, s, t, vuela=False, dirx=1, fase=0.0, flaca=0.0):
    """Aguja colipinta: ave limícola moteada de pardo grisáceo, patas largas y pico muy largo algo curvado hacia arriba."""
    parp = 0.15 if ((t + fase) % 3.2) < 0.13 else 1
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})'>"]
    ry = 52 * (1 - 0.28 * flaca)
    if vuela:
        a = math.sin(t * 10 + fase)
        g.append(f"<path d='M-30 -6 Q-80 {-110 * a - 30:.0f} -190 {-130 * a:.0f} Q-100 {-30 * a + 10:.0f} 20 6 Z' fill='#7d6a58' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        g.append(f"<path d='M-60 20 L-150 30' stroke='{INK}' stroke-width='9' stroke-linecap='round'/><path d='M-60 20 L-150 30' stroke='#3a3a3a' stroke-width='4' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-6 40 L-14 160 M22 40 L26 160' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
                 f"<path d='M-34 162 L6 162 M6 162 L48 162' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<path d='M-110 -4 L-150 -14 L-146 14 Z' fill='#9c8872' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='0' rx='{110:.0f}' ry='{ry:.0f}' fill='#c7ab8a' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-100 -6 Q-20 -{ry + 10:.0f} 80 -12 Q20 10 -100 -6 Z' fill='#9c8872'/>")
    for i in range(9):   # moteado
        g.append(f"<path d='M{-80 + i * 18} {-20 + (i % 3) * 8} l10 -6' stroke='#5c4a3a' stroke-width='5' stroke-linecap='round'/>")
    if vuela:
        a = math.sin(t * 10 + fase)
        g.append(f"<path d='M-20 -8 Q40 {-120 * a - 30:.0f} 150 {-150 * a:.0f} Q60 {-20 * a + 14:.0f} -10 10 Z' fill='#8b7764' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<circle cx='96' cy='-40' r='34' fill='#c7ab8a' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M120 -46 Q210 -44 272 -70 Q276 -62 270 -58 Q210 -30 122 -32 Z' fill='#e89a8a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
             f"<path d='M230 -56 Q256 -64 272 -70 Q276 -62 270 -58 Q250 -50 232 -46 Z' fill='#3a3a3a'/>")
    g.append(f"<path d='M84 -52 Q104 -62 122 -52' fill='none' stroke='#f3ead9' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<g transform='translate(104,-44) scale(1,{parp})'><circle r='8' fill='#111'/><circle cx='-2' cy='-3' r='2.5' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def montanas(y0=640):
    return (f"<path d='M0 {y0} L180 {y0 - 260} L330 {y0 - 120} L520 {y0 - 330} L720 {y0 - 90} L900 {y0 - 240} L1080 {y0 - 60} L1280 {y0 - 300} L1480 {y0 - 110} L1680 {y0 - 280} L1920 {y0 - 80} L1920 {y0 + 60} L0 {y0 + 60} Z' fill='#8fa7c4' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M180 {y0 - 260} L230 {y0 - 190} L200 {y0 - 200} L160 {y0 - 180} L130 {y0 - 190} Z M520 {y0 - 330} L580 {y0 - 240} L540 {y0 - 250} L500 {y0 - 230} L460 {y0 - 250} Z M1280 {y0 - 300} L1340 {y0 - 210} L1300 {y0 - 222} L1250 {y0 - 204} L1220 {y0 - 220} Z M1680 {y0 - 280} L1730 {y0 - 200} L1690 {y0 - 212} L1650 {y0 - 196} L1620 {y0 - 210} Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def mapa(t, k, brillo=0.0):
    """Mapa del Pacífico: Alaska arriba a la derecha, Australia y Tasmania abajo a la izquierda; ruta que se dibuja."""
    s = [grad("gm", "#1565a8", "#0c3f73")]
    for i in range(14):   # olitas del mapa
        x = (i * 157 + t * 12) % 1920; y = 380 + (i * 61) % 460
        s.append(f"<path d='M{x:.0f} {y} q16 -8 32 0 q16 8 32 0' fill='none' stroke='#5aa9e6' stroke-width='5' stroke-linecap='round' opacity='0.6'/>")
    tierra, borde = "#7bc96f", INK
    s.append(f"<path d='M1240 300 Q1300 250 1420 270 Q1520 240 1620 280 L1760 300 L1780 380 Q1680 400 1600 390 Q1560 430 1480 420 Q1420 450 1360 430 Q1330 470 1270 480 Q1300 430 1260 400 Q1220 360 1240 300 Z' fill='{tierra}' stroke='{borde}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M1270 480 Q1220 500 1160 510 M1180 505 l-30 8' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    s.append(f"<path d='M380 640 Q420 580 500 590 Q540 550 600 580 Q640 560 680 600 Q740 620 760 690 Q770 760 720 800 Q660 830 600 800 Q540 820 480 790 Q400 780 380 720 Q360 680 380 640 Z' fill='#e0b070' stroke='{borde}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M650 845 Q676 836 690 852 Q684 874 660 872 Q642 862 650 845 Z' fill='#e0b070' stroke='{borde}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<path d='M900 760 Q920 740 940 770 Q930 800 910 810 Q896 790 900 760 Z M880 820 Q898 814 904 836 Q886 866 866 860 Q868 836 880 820 Z' fill='{tierra}' stroke='{borde}' stroke-width='6' stroke-linejoin='round'/>")
    # ruta
    p0, p1, p2, p3 = (1300, 460), (1250, 640), (900, 560), (668, 856)
    def bez(u):
        return tuple((1 - u) ** 3 * a + 3 * (1 - u) ** 2 * u * b + 3 * (1 - u) * u * u * c + u ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))
    n = max(2, int(60 * k))
    pts = [bez(k * i / n) for i in range(n + 1)]
    s.append(f"<polyline points='{' '.join(f'{x:.0f},{y:.0f}' for x, y in pts)}' fill='none' stroke='#ffd23f' stroke-width='10' stroke-dasharray='4 18' stroke-linecap='round'/>")
    s.append(f"<circle cx='{p0[0]}' cy='{p0[1]}' r='14' fill='#ff4f6d' stroke='{INK}' stroke-width='5'/>")
    if k >= 1:
        s.append(f"<circle cx='{p3[0]}' cy='{p3[1]}' r='{16 + 6 * brillo * abs(math.sin(t * 6)):.0f}' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    bx, by = pts[-1]
    if k < 1:
        bx2, by2 = bez(min(1, k + 0.01))
        ang = math.degrees(math.atan2(by2 - by, bx2 - bx))
        s.append(f"<g transform='translate({bx:.0f},{by:.0f}) rotate({ang + 180:.0f})'>{aguja(0, 0, 0.35, t, vuela=True, dirx=-1)}</g>")
    return "".join(s), (bx, by)


def esc_aguja(t, dur, m):
    despega = seg(t, m[2] + 0.5, m[2] + 2.5)
    oceano = seg(t, m[3] - 0.5, m[3] + 0.2)
    mapa_k = seg(t, m[4] - 0.3, m[4] + 0.5)
    s = []
    if oceano < 1:
        a = [grad("gal", "#a9d8f5", "#f0f8ff"), nubes(t, [(150, 200, 0.9), (900, 150, 0.7), (1600, 240, 0.8)], 12), montanas(640)]
        a.append(f"<path d='M0 690 Q600 660 1200 690 T1920 680 L1920 1080 L0 1080 Z' fill='#4a90c8' stroke='{INK}' stroke-width='{LW}'/>")
        a.append(f"<path d='M0 820 Q500 780 1000 810 T1920 800 L1920 1080 L0 1080 Z' fill='#8d7a62' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(8):
            a.append(f"<ellipse cx='{100 + i * 240}' cy='{880 + (i % 3) * 30}' rx='40' ry='8' fill='#a9d8f5' opacity='0.6'/>")
        # otras agujas en la playa
        for i, (ox, sc) in enumerate(((320, 0.55), (1500, 0.6), (1720, 0.5))):
            a.append(aguja(ox, 760 + 10 * (i % 2), sc, t, fase=i * 1.3, dirx=-1 if i else 1))
        gx = lerp(980, 2300, despega); gy = lerp(720, 250, despega)
        a.append(aguja(gx, gy + 3 * math.sin(t * 4), 0.95, t, vuela=despega > 0.02, fase=0.5))
        a.append(cometin(420 + lerp(0, 1800, despega * 0.9), 400 + 16 * math.sin(t * 1.8) - lerp(0, 100, despega), 0.6, t, 6 * math.sin(t * 1.4)))
        s.append(f"<g opacity='{1 - oceano:.2f}'>{''.join(a)}</g>" if oceano > 0 else "".join(a))
    if oceano > 0 and mapa_k < 1:
        # vuelo sobre el océano: días y noches que pasan (frase 3)
        fase = clamp((t - m[3]) / max(1.0, m[4] - m[3] - 0.4)) * 11
        luz = 0.5 + 0.5 * math.cos(fase * 2 * math.pi) if t > m[3] else 1.0
        o = [f"<g opacity='{oceano * (1 - mapa_k):.2f}'>", grad("go", mix("#0b1d4a", "#7fd0ff", luz), mix("#1d3a7a", "#e6f7ff", luz)), estrellas(t, 1 - luz)]
        ang = (fase % 1) * 360
        sx = 960 + 760 * math.cos(math.radians(ang + 180)); sy = 620 - 420 * abs(math.sin(math.radians(ang + 180)))
        o.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='60' fill='#ffe066' stroke='{INK}' stroke-width='{LW}' opacity='{luz:.2f}'/>")
        o.append(f"<circle cx='{1920 - sx:.0f}' cy='{sy:.0f}' r='46' fill='#fff3c0' stroke='{INK}' stroke-width='{LW}' opacity='{1 - luz:.2f}'/>")
        o.append(nubes(t * 6, [(100, 300, 0.7), (700, 420, 0.6), (1300, 340, 0.8)], 60, 0.5 + 0.5 * luz, mix("#6f7fa8", "#ffffff", luz)))
        ola = "".join(f"Q{60 + i * 120:.0f} {720 + 14 * math.sin(t * 3 + i):.0f} {120 + i * 120:.0f} 725 " for i in range(17))
        o.append(f"<path d='M0 725 {ola} L1920 1080 L0 1080 Z' fill='{mix('#0d2f5c', '#2a8fd6', luz)}' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(10):
            wx = (i * 230 - t * 420) % 2100 - 100
            o.append(f"<path d='M{wx:.0f} {790 + (i * 41) % 110:.0f} q30 -12 60 0' fill='none' stroke='#bfe9ff' stroke-width='6' stroke-linecap='round' opacity='0.6'/>")
        flaca = seg(t, m[5] + 0.3, m[5] + 2.5) if t > m[5] else 0.0
        o.append(aguja(900, 500 + 20 * math.sin(t * 2.2), 1.05, t, vuela=True, fase=0.5, flaca=flaca))
        o.append(cometin(420, 430 + 16 * math.sin(t * 1.8), 0.55, t, 10 + 6 * math.sin(t * 1.4)))
        # contador de días: 11 soles pequeños que se encienden
        if t > m[3] - 0.2:
            for i in range(11):
                enc = fase >= i + 0.5
                o.append(f"<circle cx='{660 + i * 60}' cy='880' r='20' fill='{'#ffd23f' if enc else '#ffffff'}' fill-opacity='{1 if enc else 0.3}' stroke='{INK}' stroke-width='5'/>")
        o.append("</g>")
        s.append("".join(o))
    if mapa_k > 0:
        k = seg(t, m[4] + 0.3, m[4] + 5.0)
        cuerpo, (bx, by) = mapa(t, k, brillo=seg(t, m[4] + 5.0, m[4] + 5.4))
        s.append(f"<g opacity='{mapa_k:.2f}'>{cuerpo}")
        s.append(destellos(668, 856, seg(t, m[4] + 5.0, m[4] + 6.6), 12, 190))
        # frase 5: medidor de energía (grasa) que baja a menos de la mitad
        g = seg(t, m[5] - 0.2, m[5] + 0.4)
        if g > 0:
            nivel = lerp(1.0, 0.42, seg(t, m[5] + 0.5, m[5] + 3.0))
            s.append(f"<g transform='translate(1500,700)' opacity='{g:.2f}'>"
                     f"<rect x='-70' y='-150' width='140' height='300' rx='24' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>"
                     f"<rect x='-30' y='-172' width='60' height='26' rx='8' fill='#ffffff' stroke='{INK}' stroke-width='7'/>"
                     f"<rect x='-52' y='{132 - 264 * nivel:.0f}' width='104' height='{264 * nivel:.0f}' rx='12' fill='{mix('#ff4f4f', '#7bd88f', nivel)}'/>"
                     f"<line x1='-70' y1='0' x2='70' y2='0' stroke='{INK}' stroke-width='5' stroke-dasharray='12 10'/></g>")
            s.append(aguja(1250, 720, 0.6, t, vuela=True, fase=0.5, flaca=seg(t, m[5] + 0.5, m[5] + 3.0)))
        s.append("</g>")
    return "".join(s)


# ================= despedida =================
def esc_final(t, dur, m):
    s = [grad("gf", "#ff9a6b", "#ffe2a8")]
    s.append(f"<circle cx='860' cy='{lerp(900, 790, seg(t, 0, 4)):.0f}' r='150' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nubes(t, [(100, 200, 1.0), (900, 160, 0.8), (1600, 280, 0.9)], 16, 0.95, "#fff1e0"))
    s.append(colinas(t, 820, "#6fb86a", "#4f9a4f"))
    s.append(bandada(t, 300, 300, 7, 1.0, 120, "#5a2a2a"))
    s.append(bandada(t, 1200, 420, 5, 0.8, 100, "#5a2a2a", fase=1))
    lx = lerp(-250, 470, seg(t, 0.0, 2.2)); ly = 560 + 20 * math.sin(t * 2)
    s.append(cometin(lx, ly, 1.0, t, 6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8)))
    # la aguja colipinta y el albatros saludan al pasar
    s.append(aguja(lerp(2200, -300, seg(t, 0.5, 7.5)), 720, 0.5, t, vuela=True, dirx=-1))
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
    if hecho:
        for a, v, c in CONFETI:
            k = clamp((t - pulsa) / 2.5)
            if 0 < k < 1:
                x = 1180 + math.cos(a) * 520 * v * k
                y = by + math.sin(a) * 300 * v * k + 400 * k * k
                s.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='18' height='10' fill='{c}' transform='rotate({a * 90 + t * 300:.0f},{x:.0f},{y:.0f})' opacity='{1 - k:.2f}'/>")
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Un pájaro que vuela 11 días sin parar?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que un pájaro voló once días sin posarse ni una vez?",
                "Lo verás al final, y te dejará con la boca abierta.",
                "Hoy, la cometa Cometín nos lleva a ver las aves más asombrosas.",
                "¡Suscríbete y despegamos!"]},
    {"titulo": "1. Los cuervos que nunca olvidan una cara", "escena": esc_cuervos, "tarjeta": "CAPÍTULO 1 · NUNCA OLVIDAN",
     "frases": ["Primera parada: una universidad de Estados Unidos, llena de cuervos.",
                "En dos mil seis, unos científicos se pusieron una máscara de goma muy fea.",
                "Con ella atraparon a unos cuervos, les pusieron una anilla y los soltaron sin hacerles daño.",
                "Desde entonces, cada vez que alguien paseaba con esa máscara, los cuervos lo reconocían… ¡y le montaban un escándalo!",
                "Un día, cuarenta y siete de cincuenta y tres cuervos le gritaron a la vez.",
                "Y lo más raro: casi ninguno había sido atrapado. ¡Los demás cuervos les habían enseñado quién era el malo!"],
     "grandes": {4: "47 DE 53"}},
    {"titulo": "2. El pájaro que imita cualquier sonido", "escena": esc_lira, "tarjeta": "CAPÍTULO 2 · EL GRAN IMITADOR",
     "frases": ["Volamos hasta un bosque del sureste de Australia.",
                "Entre los helechos se oye un trino, un silbido, una risa… ¡parece que haya veinte pájaros distintos!",
                "Pero es uno solo: el ave lira, que despliega su cola como un abanico.",
                "Es uno de los mejores imitadores del mundo: copia los cantos de muchísimas aves.",
                "Y un ave lira del zoo de Adelaida, llamado Chook, aprendió a imitar martillos, taladros… ¡y hasta la alarma de un coche!",
                "Pero lo que nos espera en la siguiente parada es todavía más raro…"],
     "grandes": {3: "¡IMITADOR!"}},
    {"titulo": "3. El huevo más grande para su tamaño", "escena": esc_kiwi, "tarjeta": "CAPÍTULO 3 · UN HUEVO GIGANTE",
     "frases": ["Aterrizamos de noche en un bosque de Nueva Zelanda.",
                "Algo olfatea el suelo con un pico larguísimo: es un kiwi, un pájaro que no puede volar.",
                "Y esta mamá kiwi guarda un secreto dentro de su barriga.",
                "¡Un huevo enorme! Puede pesar casi la cuarta parte de lo que pesa ella.",
                "Es como si una mamá tuviera un bebé del tamaño de un niño de cuatro años."],
     "grandes": {3: "1/4 DE SU PESO"}, "extra": 1.0},
    {"titulo": "4. Wisdom, el ave salvaje más vieja", "escena": esc_albatros, "tarjeta": "CAPÍTULO 4 · LA ABUELA DEL OCÉANO",
     "frases": ["Cruzamos el océano Pacífico hasta el atolón de Midway.",
                "Aquí vive Wisdom, una albatros de Laysan. ¿Ves la anilla de su pata?",
                "Se la pusieron en mil novecientos cincuenta y seis… ¡y sigue volviendo a su nido!",
                "Tiene al menos setenta y cuatro años, es el ave salvaje más vieja que se conoce… y a esa edad tuvo otro polluelo.",
                "Los científicos calculan que ha volado más de cuatro millones ochocientos mil kilómetros: como ir a la Luna y volver más de seis veces."],
     "grandes": {3: "74 AÑOS", 4: "4.800.000 km"}, "extra": 1.5},
    {"titulo": "5. 11 días volando sin parar", "escena": esc_aguja, "tarjeta": "CAPÍTULO 5 · EL VUELO IMPOSIBLE",
     "frases": ["Y llegamos a la última parada: la costa de Alaska. Aquí nos espera el campeón.",
                "Es una aguja colipinta, un pájaro playero de pico largo… y tiene solo cinco meses.",
                "En octubre de dos mil veintidós despegó hacia el sur… y no volvió a posarse.",
                "Voló de día y de noche sobre el océano Pacífico, sin comer y sin descansar, durante once días y una hora.",
                "Cuando por fin aterrizó en Tasmania, en Australia, había recorrido trece mil quinientos sesenta kilómetros: ¡el vuelo sin escalas más largo de un ave!",
                "En viajes así, pueden gastar más de la mitad de su peso."],
     "grandes": {3: "11 DÍAS", 4: "13.560 km"}, "extra": 1.0},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje con las aves más asombrosas del planeta.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ninguna aventura: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
