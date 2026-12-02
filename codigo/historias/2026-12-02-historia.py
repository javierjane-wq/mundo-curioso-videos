"""Episodio: "Viaje por la cocina" con Pucherín, una ollita voladora con hélice (personaje original).

Datos (verificados el 02-12-2026):
- El picor del chile es un «calor falso»: la capsaicina activa TRPV1, el sensor de los nervios que detecta
  el calor que quema (a partir de unos 43 °C, «más de 110 °F»). David Julius usó la capsaicina para
  descubrirlo (1997) y ganó el Nobel de Fisiología o Medicina de 2021, compartido con Ardem Patapoutian
  (NobelPrize.org, nota de prensa del Nobel 2021; UCSF News 2021).
- La vainilla sale de una orquídea (Vanilla planifolia, de México). Fuera de México la planta crecía pero no
  daba vainas porque le faltaba su polinizador, y cada flor dura abierta más o menos un día. En 1841, en la
  isla de Reunión, Edmond Albius, un niño esclavizado de 12 años, descubrió cómo polinizarla a mano con un
  palito y el pulgar; su método se sigue usando y casi toda la vainilla se poliniza a mano (Linnean Society
  2019 «Edmond Albius»; National Geographic 2015; Wikipedia «Vanilla»).
- Los agujeros del emmental: unas bacterias (Propionibacterium) transforman el ácido láctico de la leche en
  burbujas de dióxido de carbono. En 2015 Agroscope y Empa (Suiza) descubrieron que las burbujas se forman
  alrededor de partículas microscópicas de heno que caían en los cubos al ordeñar en el establo; con las
  ordeñadoras modernas la leche está más limpia y el queso tiene menos agujeros (Swissinfo 28-05-2015;
  Popular Science).
- Cada flor de azafrán (Crocus sativus, morada) tiene solo 3 estigmas rojos, que se recogen a mano; hacen
  falta unas 75.000 flores para una libra (unas 165.000 por kilo; entre 70.000 y 200.000 según el estudio
  citado por JSTOR Daily): por eso es una especia carísima (Britannica «Why is saffron so expensive?»;
  JSTOR Daily «Saffron: the story of the world's most expensive spice»).
- El pan más antiguo conocido: restos carbonizados de pan plano de hace 14.400 años hallados en los hogares
  de piedra de Shubayqa 1 (Desierto Negro, noreste de Jordania), un poblado de cazadores-recolectores
  natufienses; hecho con cereales silvestres (cebada, escaña, avena) molidos, tamizados y amasados; es al
  menos 4.000 años anterior a la agricultura (UCL News 2018; Arranz-Otaegui et al., PNAS 2018).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-02-historia"
TITULO = "Viaje por la cocina"
VOZ = "em_alex"
VELOCIDAD = 0.96
MUSICA = 41

W, H = 1920, 1080
rng = np.random.default_rng(1202)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 600), rng.uniform(1.5, 4), rng.uniform(0, 6)) for _ in range(90)]
CAMPO = [(rng.uniform(-40, 1960), rng.uniform(640, 900), rng.uniform(0.25, 0.45), rng.uniform(0, 6)) for _ in range(46)]
CAMPO.sort(key=lambda c: c[1])
PIEDRAS = [(rng.uniform(-50, 1970), rng.uniform(700, 1080), rng.uniform(25, 70)) for _ in range(40)]
PIEDRAS.sort(key=lambda p: p[1])
AGUJ = [(rng.uniform(-850, 850), rng.uniform(-420, 420), rng.uniform(30, 110)) for _ in range(16)]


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


def nube(x, y, sc, op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.2f})' opacity='{op:.2f}'>"
            f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def vapor(x, y, t, n=4, sube=160, tam=1.0, fase=0.0, col="#ffffff", op=0.8):
    s = []
    for i in range(n):
        k = (t * 0.8 + i / n + fase) % 1
        r = (14 + 22 * k) * tam
        s.append(f"<circle cx='{x + 18 * math.sin(t * 2 + i * 2):.0f}' cy='{y - k * sube:.0f}' r='{r:.0f}' fill='{col}' opacity='{op * (1 - k):.2f}'/>")
    return "".join(s)


def llamas(x, y, s, t, fase=0.0, col1="#ff7a1a", col2="#ffd23f"):
    """Llamita de hoguera/fogón (base en x,y)."""
    a = 1 + 0.12 * math.sin(t * 13 + fase); b = 1 + 0.15 * math.sin(t * 17 + fase * 2)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-50 0 Q-60 {-60 * a:.0f} -20 {-90 * a:.0f} Q-18 {-50 * a:.0f} 0 {-130 * a:.0f} Q20 {-60 * a:.0f} 30 {-95 * a:.0f} Q60 {-50 * a:.0f} 50 0 Z' fill='{col1}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-26 0 Q-30 {-40 * b:.0f} -6 {-60 * b:.0f} Q4 {-36 * b:.0f} 10 {-75 * b:.0f} Q30 {-36 * b:.0f} 26 0 Z' fill='{col2}'/></g>")


def puchero(x, y, s, t, ang=0.0, fuego=0.0, rojo=0.0, guino=False, mira=(0, 0), boca=0.0, dirf=-1):
    """Pucherín: ollita roja voladora con tapa, hélice en el pomo, asas y ojos grandes."""
    parp = 0.12 if (t % 3.6) < 0.13 or guino else 1.0
    hel = abs(math.cos(t * 22))
    cuerpo = mix("#e8452c", "#ff1f10", rojo)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    # hélice
    g.append(f"<rect x='-6' y='-178' width='12' height='44' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='0' cy='-180' rx='{18 + 120 * hel:.0f}' ry='13' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-180' r='10' fill='#ff8a3d' stroke='{INK}' stroke-width='5'/>")
    # asas
    for sx in (-1, 1):
        g.append(f"<path d='M{sx * 128} -40 Q{sx * 190} -40 {sx * 188} 0 Q{sx * 186} 30 {sx * 128} 26' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>")
        g.append(f"<path d='M{sx * 128} -40 Q{sx * 190} -40 {sx * 188} 0 Q{sx * 186} 30 {sx * 128} 26' fill='none' stroke='#3b3f48' stroke-width='12' stroke-linecap='round'/>")
    # cuerpo
    g.append(f"<path d='M-140 -62 L140 -62 Q150 70 112 100 Q0 128 -112 100 Q-150 70 -140 -62 Z' fill='{cuerpo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-112 -40 Q-124 40 -96 80' fill='none' stroke='#ffffff' stroke-width='12' stroke-linecap='round' opacity='0.55'/>")
    for i in range(5):   # lunares blancos (esmalte)
        g.append(f"<circle cx='{-90 + i * 45}' cy='{88 - (i % 2) * 8}' r='7' fill='#fff' opacity='0.85'/>")
    # borde y tapa
    g.append(f"<path d='M-128 -70 Q0 -160 128 -70 Z' fill='{mix('#c7331f', '#ff3a1a', rojo)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-156' y='-80' width='312' height='26' rx='13' fill='#3b3f48' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<ellipse cx='0' cy='-134' rx='24' ry='13' fill='#3b3f48' stroke='{INK}' stroke-width='6'/>")
    # ojos
    mx, my = mira
    for ex in (-50, 50):
        g.append(f"<g transform='translate({ex},-8) scale(1,{parp})'><ellipse rx='30' ry='36' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{4 + mx}' cy='{4 + my}' r='15' fill='{INK}'/><circle cx='{-2 + mx}' cy='{-3 + my}' r='6' fill='#fff'/></g>")
    g.append(f"<circle cx='-92' cy='36' r='16' fill='#ff9db0' opacity='0.8'/><circle cx='92' cy='36' r='16' fill='#ff9db0' opacity='0.8'/>")
    if boca > 0.05 or fuego > 0.05:
        ab = max(boca, fuego)
        g.append(f"<ellipse cx='0' cy='50' rx='{22 + 8 * ab:.0f}' ry='{10 + 18 * ab:.0f}' fill='#5a1010' stroke='{INK}' stroke-width='6'/>")
    else:
        g.append(f"<path d='M-26 42 Q0 66 26 42' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    if fuego > 0.02:
        L = 330 * fuego
        for k, (c, w) in enumerate((("#ff5a1a", 70), ("#ff9a2e", 48), ("#ffe14d", 26))):
            fl = L * (1 - k * 0.18) * (1 + 0.08 * math.sin(t * 20 + k))
            w = w * fuego
            g.append(f"<path d='M0 {50 - w * 0.4:.0f} Q{dirf * fl * 0.5:.0f} {50 - w - 12 * math.sin(t * 15 + k):.0f} {dirf * fl:.0f} {40 + 10 * math.sin(t * 11 + k):.0f} "
                     f"Q{dirf * fl * 0.55:.0f} {50 + w + 12 * math.sin(t * 13 + k):.0f} 0 {50 + w * 0.4:.0f} Z' fill='{c}' "
                     + (f"stroke='{INK}' stroke-width='6' stroke-linejoin='round'" if k == 0 else "") + "/>")
        for i in range(3):   # gotas de sudor
            k = (t * 1.3 + i / 3) % 1
            g.append(f"<path transform='translate({-150 + i * 150 + 20 * k:.0f},{-60 + 80 * k:.0f})' d='M0 -14 Q10 0 0 10 Q-10 0 0 -14 Z' fill='#8fd8ff' stroke='{INK}' stroke-width='4' opacity='{fuego * (1 - k):.2f}'/>")
    g.append("</g>")
    if fuego > 0.02:
        g.append(vapor(x - 60 * s, y - 120 * s, t, 4, 170, s, 0.0, "#ffffff", 0.7 * fuego))
        g.append(vapor(x + 60 * s, y - 120 * s, t, 4, 170, s, 0.5, "#ffffff", 0.7 * fuego))
    return "".join(g)


def chile(x, y, s, ang=0.0, col="#e8261e"):
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M0 0 Q-6 -26 12 -42' fill='none' stroke='#2f8a3a' stroke-width='12' stroke-linecap='round'/>"
            f"<path d='M-30 10 Q-38 110 2 196 Q14 220 22 200 Q34 110 30 10 Q0 -2 -30 10 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-14 40 Q-18 100 2 150' fill='none' stroke='#fff' stroke-width='9' stroke-linecap='round' opacity='0.5'/>"
            f"<path d='M-36 14 Q-20 -12 0 4 Q20 -12 36 14 Q0 30 -36 14 Z' fill='#3fae4a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def mata_chile(x, base, s, t, fase=0.0, n=4):
    g = [f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"]
    g.append(f"<path d='M0 0 L0 -260 M0 -120 L-90 -220 M0 -160 L80 -250' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round'/>")
    g.append(f"<path d='M0 0 L0 -260 M0 -120 L-90 -220 M0 -160 L80 -250' fill='none' stroke='#3c8f3a' stroke-width='10' stroke-linecap='round'/>")
    for i, (lx, ly, a) in enumerate([(-110, -230, -30), (-60, -270, 10), (10, -300, 0), (100, -270, 30), (60, -200, 50), (-80, -160, -60), (40, -130, 60)]):
        sw = 4 * math.sin(t * 2 + i + fase)
        g.append(f"<ellipse cx='{lx}' cy='{ly}' rx='62' ry='30' transform='rotate({a + sw:.0f} {lx} {ly})' fill='#4fbf4a' stroke='{INK}' stroke-width='6'/>")
    for i, (cx, cy) in enumerate([(-80, -205), (70, -235), (-10, -250), (30, -150)][:n]):
        g.append(chile(cx, cy, 0.55, 6 * math.sin(t * 1.8 + i + fase)))
    g.append("</g>")
    return "".join(g)


def termometro(x, y, k, op, col="#e8382f", marca=None):
    alto = 300
    return (f"<g transform='translate({x},{y})' opacity='{op:.2f}'>"
            f"<rect x='-30' y='{-alto}' width='60' height='{alto + 10}' rx='30' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-14' y='{-alto * k + 10:.0f}' width='28' height='{alto * k:.0f}' fill='{col}'/>"
            f"<circle cy='40' r='54' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<line x1='30' y1='{-alto + 40 + i * 50}' x2='8' y2='{-alto + 40 + i * 50}' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + (f"<line x1='-48' y1='{-alto * marca + 10:.0f}' x2='48' y2='{-alto * marca + 10:.0f}' stroke='{INK}' stroke-width='8' stroke-dasharray='12 8'/>" if marca else "")
            + "</g>")


def cerebro(x, y, s, alarma, t):
    col = mix("#ffb3c7", "#ff3b3b", alarma * (0.6 + 0.4 * abs(math.sin(t * 9))))
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    if alarma > 0:
        for i in range(8):
            a = i / 8 * 2 * math.pi + 0.2
            r1, r2 = 150, 150 + 50 * alarma * (0.7 + 0.3 * math.sin(t * 12 + i))
            g.append(f"<line x1='{r1 * math.cos(a):.0f}' y1='{r1 * 0.8 * math.sin(a):.0f}' x2='{r2 * math.cos(a):.0f}' y2='{r2 * 0.8 * math.sin(a):.0f}' stroke='#ffd23f' stroke-width='12' stroke-linecap='round' opacity='{alarma:.2f}'/>")
    g.append(f"<path d='M-20 70 Q-10 110 -30 130 L20 130 Q10 100 20 70 Z' fill='#f59ab0' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-120 20 Q-140 -60 -70 -90 Q0 -125 70 -90 Q140 -60 120 20 Q110 80 40 78 Q0 92 -40 78 Q-110 80 -120 20 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for d in ("M0 -105 Q-10 -20 0 80", "M-80 -50 Q-50 -40 -60 -10 Q-70 20 -40 30", "M70 -60 Q40 -40 60 -10 Q80 20 50 40",
              "M-100 20 Q-80 40 -90 60", "M95 10 Q80 30 95 55", "M-30 -80 Q-40 -50 -20 -40", "M30 -80 Q20 -50 40 -35"):
        g.append(f"<path d='{d}' fill='none' stroke='{mix('#d9708a', '#a81010', alarma)}' stroke-width='7' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def medalla(x, y, s, t, op=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f}) rotate({6 * math.sin(t * 2):.1f})' opacity='{op:.2f}'>"
            f"<path d='M-60 -230 L-20 -70 L20 -70 L60 -230' fill='none' stroke='{INK}' stroke-width='40' stroke-linejoin='round'/>"
            f"<path d='M-60 -230 L-20 -70 L20 -70 L60 -230' fill='none' stroke='#3a7bd5' stroke-width='26' stroke-linejoin='round'/>"
            f"<circle r='95' fill='#ffc933' stroke='{INK}' stroke-width='{LW}'/><circle r='70' fill='none' stroke='#e09a12' stroke-width='8'/>"
            f"<path d='M-40 -30 Q-30 -50 0 -50' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.7'/>"
            f"<path d='M-30 20 Q0 -30 30 20 Q0 50 -30 20 Z' fill='#e09a12'/></g>")


def lupa(x, y, r, contenido, op=1.0, id_="lp"):
    return (f"<g opacity='{op:.2f}'><defs><clipPath id='{id_}'><circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}'/></clipPath></defs>"
            f"<line x1='{x + r * 0.7:.0f}' y1='{y + r * 0.7:.0f}' x2='{x + r * 1.25:.0f}' y2='{y + r * 1.25:.0f}' stroke='{INK}' stroke-width='46' stroke-linecap='round'/>"
            f"<line x1='{x + r * 0.75:.0f}' y1='{y + r * 0.75:.0f}' x2='{x + r * 1.22:.0f}' y2='{y + r * 1.22:.0f}' stroke='#8a5a2e' stroke-width='30' stroke-linecap='round'/>"
            f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='#fffbea'/>"
            f"<g clip-path='url(#{id_})'>{contenido}</g>"
            f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='none' stroke='{INK}' stroke-width='{LW + 6}'/>"
            f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r - 12:.0f}' fill='none' stroke='#cfd6de' stroke-width='8'/></g>")


def molecula(x, y, s, t, fase=0.0, op=1.0):
    a = (t * 60 + fase * 50) % 360
    pts = " ".join(f"{30 * math.cos(math.radians(60 * i)):.0f},{30 * math.sin(math.radians(60 * i)):.0f}" for i in range(6))
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({a:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<polygon points='{pts}' fill='#ffb13d' stroke='{INK}' stroke-width='6'/>"
            f"<line x1='30' y1='0' x2='62' y2='0' stroke='{INK}' stroke-width='6'/><circle cx='68' cy='0' r='10' fill='#ff5a3d' stroke='{INK}' stroke-width='5'/>"
            f"<line x1='-15' y1='-26' x2='-30' y2='-52' stroke='{INK}' stroke-width='6'/><circle cx='-33' cy='-58' r='9' fill='#fff' stroke='{INK}' stroke-width='5'/></g>")


# ---------- vainilla ----------
def flor_vainilla(x, y, s, ab, t, ang=0.0, caida=0.0):
    """Orquídea de vainilla: 5 tépalos verde-amarillentos y el labelo en trompeta."""
    if ab < 0.03:
        return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang + 50 * caida:.0f}) scale({s:.2f})'>"
                f"<path d='M0 0 Q-16 -40 0 -80 Q16 -40 0 0 Z' fill='{mix('#d9e27a', '#a08a4a', caida)}' stroke='{INK}' stroke-width='6'/></g>")
    g = [f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s * (0.4 + 0.6 * ab):.2f})'>"]
    for a in (-150, -90, -30, -125, -55):
        a2 = -90 + (a + 90) * ab
        g.append(f"<ellipse cx='0' cy='-58' rx='17' ry='62' transform='rotate({a2 + 90:.0f})' fill='#e3ec8c' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-28 -6 Q-36 40 0 52 Q36 40 28 -6 Q0 -22 -28 -6 Z' fill='#f6dc5a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-14 10 Q0 30 14 10' fill='none' stroke='#e0a020' stroke-width='6'/>")
    g.append(f"<rect x='-6' y='-30' width='12' height='34' rx='6' fill='#fff7d0' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def vaina(x, y, s, k_marron, crece=1.0, t=0.0):
    col = mix("#6fbf3a", "#4a2a14", k_marron)
    L = 260 * crece
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({4 * math.sin(t * 1.5 + x):.1f}) scale({s:.2f})'>"
            f"<path d='M-8 0 Q-14 {L * 0.5:.0f} -2 {L:.0f} Q4 {L + 8:.0f} 8 {L:.0f} Q14 {L * 0.5:.0f} 8 0 Z' fill='{col}' stroke='{INK}' stroke-width='6'/></g>")


def enredadera(x, base, top, t, hojas=True):
    g = [f"<rect x='{x - 16}' y='{top}' width='32' height='{base - top}' rx='8' fill='#a0703e' stroke='{INK}' stroke-width='7'/>"]
    d = f"M{x} {base} " + " ".join(f"Q{x + (60 if i % 2 == 0 else -60)} {base - (i + 0.5) * 80} {x} {base - (i + 1) * 80}" for i in range(int((base - top) / 80)))
    g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round'/>")
    g.append(f"<path d='{d}' fill='none' stroke='#4c9a32' stroke-width='10' stroke-linecap='round'/>")
    if hojas:
        for i in range(int((base - top) / 80)):
            lado = 1 if i % 2 == 0 else -1
            hx, hy = x + lado * 75, base - (i + 0.5) * 80
            a = lado * (30 + 6 * math.sin(t * 1.6 + i))
            g.append(f"<ellipse cx='{hx}' cy='{hy:.0f}' rx='52' ry='26' transform='rotate({a:.0f} {hx} {hy:.0f})' fill='#5cc24a' stroke='{INK}' stroke-width='6'/>"
                     f"<line x1='{hx - 40 * lado}' y1='{hy:.0f}' x2='{hx + 30 * lado}' y2='{hy:.0f}' transform='rotate({a:.0f} {hx} {hy:.0f})' stroke='#3f9a35' stroke-width='4'/>")
    return "".join(g)


def nino(x, y, s, t, mano=(60, -280), piel="#7a4a2e"):
    """Niño (Edmond) de pie: camisa clara, pantalón corto, un brazo levantado con un palito."""
    hx, hy = mano
    pas = 4 * math.sin(t * 3)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-22 -110 L-28 0 M22 -110 L28 0' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>"
            f"<path d='M-22 -110 L-28 0 M22 -110 L28 0' fill='none' stroke='{piel}' stroke-width='18' stroke-linecap='round'/>"
            f"<path d='M-46 -150 L46 -150 L40 -96 L-40 -96 Z' fill='#5a6b8c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-36 -250 Q-56 -240 -50 -150 L50 -150 Q56 -240 36 -250 Z' fill='#f4efe2' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-40 -235 Q-70 -180 -60 -{140 + pas:.0f}' fill='none' stroke='{INK}' stroke-width='28' stroke-linecap='round'/>"
            f"<path d='M-40 -235 Q-70 -180 -60 -{140 + pas:.0f}' fill='none' stroke='{piel}' stroke-width='16' stroke-linecap='round'/>"
            f"<path d='M36 -235 Q{(36 + hx) / 2 + 20:.0f} {(-235 + hy) / 2:.0f} {hx} {hy}' fill='none' stroke='{INK}' stroke-width='28' stroke-linecap='round'/>"
            f"<path d='M36 -235 Q{(36 + hx) / 2 + 20:.0f} {(-235 + hy) / 2:.0f} {hx} {hy}' fill='none' stroke='{piel}' stroke-width='16' stroke-linecap='round'/>"
            f"<line x1='{hx}' y1='{hy}' x2='{hx - 26}' y2='{hy - 44}' stroke='#c8a060' stroke-width='8' stroke-linecap='round'/>"
            f"<circle cx='0' cy='-300' r='50' fill='{piel}' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-50 -305 Q-48 -360 0 -356 Q48 -360 50 -305 Q30 -330 0 -328 Q-30 -330 -50 -305 Z' fill='#1e1410'/>"
            f"<circle cx='-17' cy='-298' r='6' fill='{INK}'/><circle cx='17' cy='-298' r='6' fill='{INK}'/>"
            f"<path d='M-14 -278 Q0 -266 14 -278' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")


# ---------- queso ----------
def cuna_queso(x, y, s, t):
    """Cuña de emmental: cara delantera con agujeros, tapa y corteza."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    g.append(f"<ellipse cx='0' cy='245' rx='360' ry='26' fill='#000' opacity='0.15'/>")
    g.append(f"<path d='M-330 20 L-180 -80 L-180 110 L-330 200 Z' fill='#e8a92e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-330 20 L-180 -80 L310 60 Z' fill='#ffe27a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-330 20 L310 60 L310 235 L-330 200 Z' fill='#ffd24a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for hx, hy, r in [(-230, 110, 34), (-120, 70, 22), (-60, 150, 40), (60, 100, 28), (150, 170, 36), (240, 110, 24), (-180, 175, 18), (20, 190, 16)]:
        g.append(f"<ellipse cx='{hx}' cy='{hy}' rx='{r}' ry='{r * 0.9:.0f}' fill='#e5a522' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M{hx - r * 0.7:.0f} {hy - r * 0.2:.0f} Q{hx} {hy - r * 0.9:.0f} {hx + r * 0.7:.0f} {hy - r * 0.2:.0f}' fill='none' stroke='#c7861a' stroke-width='6'/>")
    for hx, hy, r in [(-150, -10, 20), (40, 30, 16), (-250, 20, 12)]:
        g.append(f"<ellipse cx='{hx}' cy='{hy}' rx='{r}' ry='{r * 0.45:.0f}' fill='#e5a522' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def vaca(x, y, s, t):
    c = 6 * math.sin(t * 2)
    parp = 0.15 if (t % 4.3) < 0.14 else 1
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-110 -40 L-120 70 M-60 -30 L-62 75 M70 -30 L72 75 M110 -40 L118 70' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M-110 -40 L-120 70 M-60 -30 L-62 75 M70 -30 L72 75 M110 -40 L118 70' stroke='#fff' stroke-width='14' stroke-linecap='round'/>"
            f"<path d='M-150 -60 Q-170 {-10 + c:.0f} -175 {20 + c:.0f}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
            f"<rect x='-150' y='-110' width='290' height='120' rx='55' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-100 -110 Q-70 -70 -110 -40 Q-140 -60 -130 -100 Z M20 -108 Q60 -60 20 -20 Q-10 -60 20 -108 Z' fill='{INK}'/>"
            f"<ellipse cx='-10' cy='12' rx='32' ry='18' fill='#ffb3c7' stroke='{INK}' stroke-width='5'/>"
            f"<g transform='translate(170,-110)'>"
            f"<path d='M-30 -40 L-56 -56 M30 -40 L56 -56' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
            f"<ellipse cx='0' cy='0' rx='54' ry='60' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='0' cy='36' rx='46' ry='30' fill='#ffb3c7' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='-14' cy='36' r='5' fill='{INK}'/><circle cx='14' cy='36' r='5' fill='{INK}'/>"
            f"<g transform='translate(-20,-14) scale(1,{parp})'><circle r='9' fill='{INK}'/></g><g transform='translate(20,-14) scale(1,{parp})'><circle r='9' fill='{INK}'/></g>"
            f"</g></g>")


def bacteria(x, y, s, t, fase=0.0, col="#c89bff"):
    sq = 1 + 0.08 * math.sin(t * 6 + fase)
    parp = 0.15 if ((t + fase) % 3.1) < 0.12 else 1
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({15 * math.sin(t * 1.3 + fase):.0f}) scale({s * sq:.2f},{s / sq:.2f})'>"
            f"<rect x='-70' y='-30' width='140' height='60' rx='30' fill='{col}' stroke='{INK}' stroke-width='7'/>"
            f"<g transform='translate(-16,-4) scale(1,{parp})'><circle r='8' fill='{INK}'/></g><g transform='translate(18,-4) scale(1,{parp})'><circle r='8' fill='{INK}'/></g>"
            f"<path d='M-8 10 Q2 18 12 10' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")


def heno(x, y, s, a, brillo=0.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({a:.0f}) scale({s:.2f})'>"
            + (f"<circle r='46' fill='#fff6a8' opacity='{0.6 * brillo:.2f}'/>" if brillo > 0 else "")
            + f"<path d='M-30 -4 L30 4 M-22 8 L26 -8' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
            f"<path d='M-30 -4 L30 4 M-22 8 L26 -8' stroke='#d9b24a' stroke-width='7' stroke-linecap='round'/></g>")


def loncha(x, y, s, agujeros):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>",
         f"<path d='M-150 -100 L150 -100 L150 100 L-150 100 Z' fill='#ffd24a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"]
    for hx, hy, r in agujeros:
        g.append(f"<circle cx='{hx}' cy='{hy}' r='{r}' fill='#e5a522' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def cubo(x, y, s, t):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-80 -100 Q0 -190 80 -100' fill='none' stroke='{INK}' stroke-width='8'/>"
            f"<path d='M-90 -100 L90 -100 L70 80 L-70 80 Z' fill='#b07a45' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-84 -50 L84 -50 M-77 20 L77 20' stroke='#5a6470' stroke-width='12'/>"
            f"<ellipse cx='0' cy='-100' rx='90' ry='18' fill='#fffdf5' stroke='{INK}' stroke-width='7'/></g>")


def tanque(x, y, s, t):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-90 -120 L-90 60 M90 -120 L90 60' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='-100' y='-130' width='200' height='190' rx='40' fill='#cfd6de' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-70 -100 L-70 30' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.7'/>"
            f"<path d='M100 -60 L160 -60 L160 -150' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
            f"<path d='M100 -60 L160 -60 L160 -150' fill='none' stroke='#9aa3ad' stroke-width='12' stroke-linecap='round'/>"
            f"<rect x='-70' y='60' width='20' height='40' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/><rect x='50' y='60' width='20' height='40' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='0' cy='-40' r='26' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/></g>")


# ---------- azafrán ----------
def crocus(x, y, s, t, brillo=0.0, fase=0.0, tallo=True, hilos=True):
    sw = 3 * math.sin(t * 1.5 + fase)
    g = [f"<g transform='translate({x:.0f},{y:.0f}) rotate({sw:.1f}) scale({s:.2f})'>"]
    if tallo:
        g.append(f"<path d='M0 0 L0 200 M-10 200 Q-40 80 -50 0 M10 200 Q40 80 52 -10' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
        g.append(f"<path d='M0 0 L0 200 M-10 200 Q-40 80 -50 0 M10 200 Q40 80 52 -10' fill='none' stroke='#4fae45' stroke-width='7' stroke-linecap='round'/>")
    for a in (-55, 0, 55):
        g.append(f"<ellipse cx='0' cy='-80' rx='40' ry='86' transform='rotate({a})' fill='#9b5de5' stroke='{INK}' stroke-width='7'/>")
    if hilos:
        if brillo > 0:
            g.append(f"<circle cx='0' cy='-150' r='{70 + 10 * math.sin(t * 6):.0f}' fill='#ff6a3d' opacity='{0.35 * brillo:.2f}'/>")
        for a in (-18, 0, 18):
            g.append(f"<path d='M0 -40 Q{a * 2.2:.0f} -110 {a * 3.6:.0f} -180' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                     f"<path d='M0 -40 Q{a * 2.2:.0f} -110 {a * 3.6:.0f} -180' fill='none' stroke='{mix('#e4261c', '#ff6040', brillo * abs(math.sin(t * 5)))}' stroke-width='8' stroke-linecap='round'/>")
    for a in (-8, 8):
        g.append(f"<path d='M0 -40 L{a * 4} -120' stroke='#ffd23f' stroke-width='9' stroke-linecap='round'/>")
    for a in (-28, 28):
        g.append(f"<ellipse cx='{a * 1.2:.0f}' cy='-50' rx='34' ry='78' transform='rotate({a} {a * 1.2:.0f} -50)' fill='#b47cf0' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-20 -10 Q0 10 20 -10' fill='none' stroke='#7a3fc0' stroke-width='6'/>")
    g.append("</g>")
    return "".join(g)


def bote(x, y, s, lleno, t, brillo=0.0):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    if brillo > 0:
        g.append(f"<circle cx='0' cy='-60' r='{120 + 10 * math.sin(t * 5):.0f}' fill='#ffd23f' opacity='{0.4 * brillo:.2f}'/>")
    g.append(f"<rect x='-55' y='-130' width='110' height='130' rx='18' fill='#dff4ff' fill-opacity='0.75' stroke='{INK}' stroke-width='7'/>")
    if lleno > 0:
        h = 110 * lleno
        g.append(f"<rect x='-44' y='{-10 - h:.0f}' width='88' height='{h:.0f}' rx='10' fill='#d8261c'/>")
        for i in range(6):
            g.append(f"<path d='M{-34 + i * 14} -14 L{-28 + i * 12} {-6 - h:.0f}' stroke='#ff7a4a' stroke-width='4' opacity='0.8'/>")
    g.append(f"<rect x='-62' y='-160' width='124' height='34' rx='10' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-36 -110 L-36 -30' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.7'/></g>")
    return "".join(g)


def balanza(cx, cy, incl, izq, der):
    """Balanza de cocina antigua; izq y der: SVG dibujados con origen en el plato."""
    a = math.radians(incl)
    lx, ly = cx - 330 * math.cos(a), cy - 330 * math.sin(a)
    rx, ry = cx + 330 * math.cos(a), cy + 330 * math.sin(a)
    g = [f"<path d='M{cx - 150} {cy + 330} L{cx + 150} {cy + 330} L{cx + 40} {cy + 270} L{cx - 40} {cy + 270} Z' fill='#c98a4b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<rect x='{cx - 22}' y='{cy}' width='44' height='280' fill='#d9a35a' stroke='{INK}' stroke-width='{LW}'/>",
         f"<line x1='{lx:.0f}' y1='{ly:.0f}' x2='{rx:.0f}' y2='{ry:.0f}' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>",
         f"<line x1='{lx:.0f}' y1='{ly:.0f}' x2='{rx:.0f}' y2='{ry:.0f}' stroke='#e8b64a' stroke-width='16' stroke-linecap='round'/>",
         f"<circle cx='{cx}' cy='{cy}' r='26' fill='#e8b64a' stroke='{INK}' stroke-width='{LW}'/>"]
    for px, py, cont in ((lx, ly, izq), (rx, ry, der)):
        g.append(f"<path d='M{px:.0f} {py:.0f} L{px - 120:.0f} {py + 150:.0f} M{px:.0f} {py:.0f} L{px + 120:.0f} {py + 150:.0f}' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<g transform='translate({px:.0f},{py + 150:.0f})'>{cont}</g>")
        g.append(f"<path d='M{px - 150:.0f} {py + 150:.0f} Q{px:.0f} {py + 220:.0f} {px + 150:.0f} {py + 150:.0f} Z' fill='#e8b64a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    return "".join(g)


# ---------- pan ----------
def pan_plano(x, y, s, tost=0.5, ang=0.0):
    col = mix("#f2d9a0", "#c98a3e", tost)
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({s:.2f})'>"
            f"<ellipse rx='110' ry='38' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<ellipse cx='{dx}' cy='{dy}' rx='14' ry='6' fill='{mix(col, '#5a3010', 0.5)}'/>" for dx, dy in ((-50, -6), (10, -12), (55, 4), (-15, 12), (30, -20)))
            + "</g>")


def trigo(x, base, s, t, fase=0.0, crece=1.0):
    if crece <= 0:
        return ""
    sw = 5 * math.sin(t * 1.8 + fase)
    g = [f"<g transform='translate({x:.0f},{base:.0f}) rotate({sw:.1f}) scale({s * crece:.2f})'>",
         f"<path d='M0 0 L0 -200' stroke='{INK}' stroke-width='14' stroke-linecap='round'/><path d='M0 0 L0 -200' stroke='#e2b84a' stroke-width='7' stroke-linecap='round'/>"]
    for i in range(5):
        yy = -200 - i * 22
        g.append(f"<ellipse cx='-12' cy='{yy}' rx='11' ry='18' transform='rotate(-25 -12 {yy})' fill='#f2c94c' stroke='{INK}' stroke-width='4'/>"
                 f"<ellipse cx='12' cy='{yy}' rx='11' ry='18' transform='rotate(25 12 {yy})' fill='#f2c94c' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<ellipse cx='0' cy='-312' rx='9' ry='16' fill='#f2c94c' stroke='{INK}' stroke-width='4'/></g>")
    return "".join(g)


def persona(x, y, s, t, piel, ropa, pelo, manos, sentado=True, barba=False):
    """Persona prehistórica sentada (o arrodillada); manos: [(x,y),(x,y)] relativas a la cadera."""
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    if sentado:
        g.append(f"<ellipse cx='20' cy='-20' rx='95' ry='38' fill='{ropa}' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<ellipse cx='100' cy='-6' rx='28' ry='18' fill='{piel}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-50 -30 L50 -30 L36 -170 L-36 -170 Z' fill='{ropa}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-44 -60 L44 -60' stroke='{mix(ropa, '#000000', 0.3)}' stroke-width='8' stroke-dasharray='14 8'/>")
    for (hx, hy), sx in zip(manos, (-30, 30)):
        g.append(f"<path d='M{sx} -150 Q{(sx + hx) / 2:.0f} {(-150 + hy) / 2 + 30:.0f} {hx:.0f} {hy:.0f}' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
                 f"<path d='M{sx} -150 Q{(sx + hx) / 2:.0f} {(-150 + hy) / 2 + 30:.0f} {hx:.0f} {hy:.0f}' fill='none' stroke='{piel}' stroke-width='14' stroke-linecap='round'/>")
    g.append(f"<circle cx='0' cy='-215' r='48' fill='{piel}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-50 -215 Q-56 -275 0 -270 Q56 -275 50 -215 Q52 -180 40 -170 Q40 -230 0 -238 Q-40 -230 -40 -170 Q-52 -180 -50 -215 Z' fill='{pelo}' stroke='{INK}' stroke-width='5'/>")
    if barba:
        g.append(f"<path d='M-34 -200 Q-30 -160 0 -156 Q30 -160 34 -200 Q20 -184 0 -184 Q-20 -184 -34 -200 Z' fill='{pelo}'/>")
    parp = 0.15 if ((t + x * 0.01) % 3.9) < 0.13 else 1
    g.append(f"<g transform='translate(-16,-218) scale(1,{parp})'><circle r='6' fill='{INK}'/></g><g transform='translate(16,-218) scale(1,{parp})'><circle r='6' fill='{INK}'/></g>")
    if not barba:
        g.append(f"<path d='M-12 -196 Q0 -186 12 -196' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def hogar(cx, base, t, fuego=1.0, migas=0.0):
    g = []
    if fuego > 0:
        g.append(f"<circle cx='{cx}' cy='{base - 60}' r='{170 + 10 * math.sin(t * 8):.0f}' fill='#ffb347' opacity='{0.25 * fuego:.2f}'/>")
        g.append(f"<path d='M{cx - 80} {base - 6} L{cx + 80} {base - 26} M{cx - 70} {base - 26} L{cx + 70} {base - 6}' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
                 f"<path d='M{cx - 80} {base - 6} L{cx + 80} {base - 26} M{cx - 70} {base - 26} L{cx + 70} {base - 6}' stroke='#7a4a2a' stroke-width='12' stroke-linecap='round'/>")
        g.append(f"<g opacity='{fuego:.2f}'>{llamas(cx - 30, base - 18, 0.9, t)}{llamas(cx + 30, base - 18, 0.75, t, 2.0)}{llamas(cx, base - 22, 1.1, t, 4.0)}</g>")
    if migas > 0:
        for i, (dx, dy) in enumerate(((-40, -10), (10, -16), (50, -6), (-10, -2), (30, -24))):
            g.append(f"<ellipse cx='{cx + dx}' cy='{base + dy}' rx='12' ry='8' fill='#2a1a10' stroke='{INK}' stroke-width='3' opacity='{migas:.2f}'/>")
    for i in range(9):   # anillo de piedras
        a = math.pi * (i / 8)
        px, py = cx + 150 * math.cos(a), base + 10 - 34 * math.sin(a) * -1
        g.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='38' ry='26' fill='{['#5a5550', '#6a645c', '#4c4844'][i % 3]}' stroke='{INK}' stroke-width='6'/>")
    return "".join(g)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def cocina(t, tarde=0.0, id_="co", vx=1260):
    """Cocina: pared, azulejos, ventana, estante con botes, utensilios colgados, encimera y fogón."""
    s = [cielo(mix("#fff1d6", "#ffd9b0", tarde), mix("#ffe2b0", "#f7bf8a", tarde), id_ + "p")]
    # ventana
    s.append(f"<defs><linearGradient id='{id_}v' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#7fd3ff', '#ff8a6b', tarde)}'/>"
             f"<stop offset='1' stop-color='{mix('#e3f7ff', '#ffd08a', tarde)}'/></linearGradient></defs>")
    s.append(f"<rect x='{vx}' y='190' width='440' height='330' fill='url(#{id_}v)' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='{vx + 300}' cy='{lerp(270, 420, tarde):.0f}' r='46' fill='{mix('#ffe066', '#ff9a3d', tarde)}' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<g transform='translate({vx},190)'>" + nube((t * 25) % 600 - 200, 70, 0.6) + "</g>")
    s.append(f"<rect x='{vx - 10}' y='{vx * 0 + 180}' width='460' height='20' fill='#b7773f' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M{vx + 220} 190 L{vx + 220} 520 M{vx} 355 L{vx + 440} 355' stroke='{INK}' stroke-width='12'/>")
    s.append(f"<path d='M{vx + 220} 190 L{vx + 220} 520 M{vx} 355 L{vx + 440} 355' stroke='#fff' stroke-width='5'/>")
    s.append(f"<rect x='{vx - 30}' y='515' width='500' height='26' rx='8' fill='#b7773f' stroke='{INK}' stroke-width='7'/>")
    # cortinas
    for sx, d in ((vx - 20, 1), (vx + 460, -1)):
        o = 10 * math.sin(t * 1.2)
        s.append(f"<path d='M{sx} 175 L{sx + d * 110} 175 Q{sx + d * (70 + o):.0f} 340 {sx + d * 40} 470 L{sx} 470 Z' fill='#ff7a8a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # estante con botes
    s.append(f"<rect x='330' y='370' width='520' height='22' rx='6' fill='#b7773f' stroke='{INK}' stroke-width='7'/>")
    for i, (c, h) in enumerate((("#ff9a3d", 90), ("#7ad36b", 70), ("#c89bff", 100), ("#ffd23f", 80), ("#5ac8ff", 66))):
        bx = 360 + i * 100
        s.append(f"<rect x='{bx}' y='{370 - h}' width='74' height='{h}' rx='14' fill='{c}' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='{bx - 4}' y='{370 - h - 16}' width='82' height='22' rx='6' fill='#e8452c' stroke='{INK}' stroke-width='5'/>")
    # barra con utensilios
    s.append(f"<line x1='920' y1='240' x2='1180' y2='240' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
    for i, tipo in enumerate(("cazo", "espatula", "batidor")):
        ux = 960 + i * 90; a = 5 * math.sin(t * 1.7 + i)
        if tipo == "cazo":
            u = f"<line x1='0' y1='0' x2='0' y2='140' stroke='{INK}' stroke-width='14' stroke-linecap='round'/><path d='M-34 140 Q0 200 34 140 Z' fill='#cfd6de' stroke='{INK}' stroke-width='6'/>"
        elif tipo == "espatula":
            u = f"<line x1='0' y1='0' x2='0' y2='130' stroke='{INK}' stroke-width='14' stroke-linecap='round'/><rect x='-28' y='120' width='56' height='70' rx='10' fill='#ff9a3d' stroke='{INK}' stroke-width='6'/>"
        else:
            u = f"<line x1='0' y1='0' x2='0' y2='110' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>" + "".join(f"<path d='M0 100 Q{d} 160 0 200 Q{-d} 160 0 100' fill='none' stroke='#9aa3ad' stroke-width='5'/>" for d in (16, 34))
        s.append(f"<g transform='translate({ux},240) rotate({a:.1f})'>{u}</g>")
    # azulejos
    s.append(f"<rect x='0' y='560' width='{W}' height='160' fill='#cdeef5'/>")
    for i in range(0, W + 80, 80):
        s.append(f"<line x1='{i}' y1='560' x2='{i}' y2='720' stroke='#9ccbd6' stroke-width='4'/>")
    s.append(f"<line x1='0' y1='640' x2='{W}' y2='640' stroke='#9ccbd6' stroke-width='4'/>")
    # encimera y muebles
    s.append(f"<rect x='-10' y='720' width='{W + 20}' height='44' fill='#c98a4b' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-10' y='764' width='{W + 20}' height='330' fill='#f0b46a' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(6):
        s.append(f"<rect x='{20 + i * 320}' y='790' width='290' height='270' rx='14' fill='#f6c483' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{150 + i * 320 + (60 if i % 2 else -60)}' cy='830' r='10' fill='#8a5a2e' stroke='{INK}' stroke-width='4'/>")
    return "".join(s)


# ================= capítulos =================
ICONOS = ["chile", "vainilla", "queso", "azafran", "pan"]


def icono(nombre, x, y, s, t):
    if nombre == "chile":
        return chile(x, y - 60 * s, 0.9 * s, 20 * math.sin(t * 2))
    if nombre == "vainilla":
        return flor_vainilla(x, y, 1.1 * s, 1.0, t, 10 * math.sin(t * 2))
    if nombre == "queso":
        return cuna_queso(x, y - 40 * s, 0.32 * s, t)
    if nombre == "azafran":
        return crocus(x, y + 60 * s, 0.6 * s, t, tallo=False)
    return pan_plano(x, y, 0.9 * s, 0.6, 10 * math.sin(t * 2))


def esc_intro(t, dur, m):
    s = [cocina(t, 0.0, "ci")]
    # fogón con olla de fondo
    s.append(f"<rect x='300' y='690' width='420' height='40' rx='10' fill='#3b3f48' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(llamas(400, 694, 0.35, t, 0, "#3a8dff", "#bfe9ff") + llamas(620, 694, 0.35, t, 2, "#3a8dff", "#bfe9ff"))
    # ingredientes que giran alrededor del protagonista
    sale = seg(t, m[3] + 0.8, dur)
    px = lerp(330, 900, seg(t, 0, 2.4)) + lerp(0, 600, sale)
    py = 560 + 26 * math.sin(t * 2.2) - lerp(0, 380, sale)
    for i, n in enumerate(ICONOS):
        a = t * 0.9 + i / 5 * 2 * math.pi
        ap = seg(t, i * 0.18, 0.4 + i * 0.18)
        ix, iy = 1000 + 520 * math.cos(a), 500 + 200 * math.sin(a)
        if ap > 0:
            s.append(f"<g opacity='{min(1, ap * 2) * (1 - sale):.2f}'>{icono(n, ix, iy, 1.15 * (0.5 + 0.5 * ap), t)}</g>")
    salta = math.exp(-max(0, t - m[3]) * 3) * abs(math.sin((t - m[3]) * 8)) if t > m[3] else 0
    s.append(puchero(px, py - 60 * salta, 0.95 * (1 - 0.5 * sale), t, ang=6 * math.sin(t * 1.8) + 20 * sale,
                     guino=(m[2] + 1.2 < t < m[2] + 1.6), boca=0.6 if m[0] < t < m[0] + 0.5 else 0))
    s.append(destellos(960, 540, seg(t, m[1] + 0.5, m[1] + 2.0), 14, 420))
    return "".join(s)


def campo_chiles(t):
    s = [cielo("#5cc8ff", "#d9f4ff", "cc"),
         f"<circle cx='1650' cy='280' r='110' fill='#fff3a0' opacity='0.5'/><circle cx='1650' cy='280' r='70' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>"]
    for i, (cx, cy, sc) in enumerate([(300, 200, 1.0), (1000, 150, 0.8)]):
        s.append(nube((cx + t * 15 * (1 + i * 0.3)) % 2300 - 300, cy, sc))
    s.append(f"<path d='M0 620 Q300 520 700 600 T1400 580 T1920 600 L1920 1080 L0 1080 Z' fill='#8fd16a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 760 Q480 730 960 750 T1920 760 L1920 1080 L0 1080 Z' fill='#a8673a' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(5):
        s.append(f"<path d='M0 {800 + i * 60} Q960 {780 + i * 60} 1920 {800 + i * 60}' fill='none' stroke='#8a5030' stroke-width='10'/>")
    return "".join(s)


def esc_chile(t, dur, m):
    s = [campo_chiles(t)]
    s.append(mata_chile(1700, 790, 0.9, t, 1.0))
    s.append(mata_chile(1200, 800, 1.2, t, 0.0))
    s.append(mata_chile(260, 800, 0.85, t, 2.0, 3))
    # Pucherín llega, muerde un chile (frase 1) y echa fuego
    muerde = m[1] + 1.4
    llega = seg(t, 0, 2.6)
    va = seg(t, m[1] - 0.2, muerde)
    vuelve = seg(t, muerde + 0.2, muerde + 1.4)
    px = lerp(-250, 760, llega) + lerp(0, 270, va) - lerp(0, 270, vuelve)
    py = 520 + 18 * math.sin(t * 2) + lerp(0, 60, va) - lerp(0, 60, vuelve)
    fuego = seg(t, muerde, muerde + 0.6) * (0.55 + 0.45 * seg(t, m[4] - 0.2, m[4] + 0.6)) * (1 - 0.8 * seg(t, m[5], m[5] + 1.5))
    rojo = seg(t, muerde, muerde + 0.8) * (1 - 0.7 * seg(t, m[5], m[5] + 1.5))
    # lupa con el chile y la capsaicina (frase 2)
    lp = seg(t, m[2] - 0.2, m[2] + 0.5) * (1 - seg(t, m[3] - 0.3, m[3] + 0.2))
    if lp > 0:
        dentro = chile(1500, 380, 1.5, -20) + "".join(molecula(1430 + 70 * math.cos(t * 1.5 + i * 2.1), 560 + 60 * math.sin(t * 1.2 + i * 2.1), 0.8, t, i) for i in range(3))
        s.append(lupa(1500, 520, 210 * (0.6 + 0.4 * lp), dentro, lp, "lc"))
    # termómetro: sube hasta la marca (frase 3) y, con el chile, se queda frío (frase 4)
    tp = seg(t, m[3] - 0.3, m[3] + 0.3) * (1 - seg(t, m[5] - 0.4, m[5] + 0.2))
    if tp > 0:
        k = lerp(0.3, 0.78, seg(t, m[3] + 0.3, m[3] + 2.2)) - lerp(0, 0.43, seg(t, m[4] + 1.0, m[4] + 2.4))
        frio = seg(t, m[4] + 1.0, m[4] + 2.4)
        s.append(termometro(1470, 760, k, tp, mix("#e8382f", "#3a8dff", frio), marca=0.78))
        if k > 0.7 and frio < 0.3:
            s.append(llamas(1550, 548, 0.4, t))
    # cerebro en alarma (frase 4): el gran momento
    cb = seg(t, m[4] - 0.3, m[4] + 0.3) * (1 - seg(t, m[5] - 0.4, m[5] + 0.2))
    if cb > 0:
        s.append(f"<g opacity='{cb:.2f}'>{cerebro(330, 350, 0.85 * (0.6 + 0.4 * cb), seg(t, m[4], m[4] + 0.6), t)}</g>")
        for i in range(3):   # rayos de aviso del cerebro a la olla
            k = (t * 2 + i / 3) % 1
            s.append(f"<circle cx='{lerp(420, px - 80, k):.0f}' cy='{lerp(420, py - 40, k):.0f}' r='14' fill='#ffd23f' stroke='{INK}' stroke-width='4' opacity='{cb * (1 - k):.2f}'/>")
    s.append(puchero(px, py, 0.9, t, ang=8 * math.sin(t * 1.5) + 14 * fuego * math.sin(t * 9), fuego=fuego, rojo=rojo, mira=(-6, 0), dirf=-1))
    if t > muerde and t < muerde + 1.0:
        s.append(destellos(px - 120, py + 40, seg(t, muerde, muerde + 1.0), 10, 160, "#ff7a1a"))
    s.append(destellos(px, py, seg(t, m[4] + 0.2, m[4] + 1.8), 14, 330, "#ffe14d"))
    # medalla del Nobel (frase 5)
    md = seg(t, m[5] - 0.2, m[5] + 1.0)
    if md > 0:
        s.append(medalla(1450, lerp(200, 560, md), 1.0, t, md))
        s.append(destellos(1450, 560, seg(t, m[5] + 1.0, m[5] + 2.6), 12, 220))
    return "".join(s)


def isla(t, sol=None):
    s = [cielo("#47c2ff", "#e8f8ff", "is")]
    sx, sy = sol if sol else (1560, 260)
    s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='110' fill='#fff3a0' opacity='0.5'/><circle cx='{sx:.0f}' cy='{sy:.0f}' r='68' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (cx, cy, sc) in enumerate([(500, 180, 0.9), (1200, 240, 0.7)]):
        s.append(nube((cx + t * 14 * (1 + i * 0.4)) % 2300 - 300, cy, sc))
    ola = "".join(f"Q{60 + i * 120:.0f} {612 + 8 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 615 " for i in range(17))
    s.append(f"<path d='M0 615 {ola} L1920 1080 L0 1080 Z' fill='#1fb3d9' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-20 700 Q500 650 960 690 T1940 690 L1940 1080 L-20 1080 Z' fill='#7ccf5a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-20 850 Q500 820 960 840 T1940 850 L1940 1080 L-20 1080 Z' fill='#5fb84a'/>")
    # palmera
    px = 200
    s.append(f"<path d='M{px} 880 Q{px + 30} 640 {px + 90} 420' fill='none' stroke='{INK}' stroke-width='44' stroke-linecap='round'/>"
             f"<path d='M{px} 880 Q{px + 30} 640 {px + 90} 420' fill='none' stroke='#b0783e' stroke-width='30' stroke-linecap='round'/>")
    for a in (-160, -120, -60, -20, 20):
        aa = a + 6 * math.sin(t * 1.5 + a)
        s.append(f"<g transform='translate({px + 90},420) rotate({aa:.0f})'><path d='M0 0 Q90 -40 200 20 Q90 0 0 0 Z' fill='#3fae4a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    return "".join(s)


FLORES_V = [(1090, 560), (1230, 420), (1080, 330), (1240, 690)]
VAINAS_V = [(1060, 600), (1260, 460), (1070, 380), (1270, 720), (1040, 500), (1250, 570), (1080, 700)]


def esc_vainilla(t, dur, m):
    # el sol cruza el cielo (frase 2): pasa un día y la flor se cierra
    dia = seg(t, m[2] + 0.5, m[2] + 4.0)
    sol = (lerp(300, 1600, dia), 330 - 160 * math.sin(math.pi * dia)) if 0 < dia < 1 else None
    s = [isla(t, sol)]
    s.append(enredadera(1160, 880, 280, t))
    abre = seg(t, m[1] - 0.2, m[1] + 1.2)
    cierra = seg(t, m[2] + 3.0, m[2] + 4.2)
    revive = seg(t, m[3] + 0.2, m[3] + 1.0)
    poli = m[3] + 3.2
    hecho = seg(t, poli, poli + 1.6)
    for i, (fx, fy) in enumerate(FLORES_V):
        if i == 0:
            ab = abre * (1 - cierra) + revive * (1 - hecho)
            if hecho > 0:
                s.append(vaina(fx, fy, 1.0, 0.0, hecho, t))
            s.append(flor_vainilla(fx, fy, 1.3 * (1 - 0.6 * hecho), max(ab, 0.04 if hecho == 0 else 0), t, -20, caida=cierra * (1 - revive)))
        else:
            ab = abre * (1 - cierra) + revive
            s.append(flor_vainilla(fx, fy, 1.15, ab, t, 20 if i % 2 else -20, caida=cierra * (1 - revive)))
    # muchas vainas que se vuelven marrones (frase 4)
    mv = seg(t, m[4] - 0.2, m[4] + 1.5)
    if mv > 0:
        for i, (vx, vy) in enumerate(VAINAS_V):
            s.append(vaina(vx, vy, 0.8, seg(t, m[4] + 1.5, m[4] + 4.0), seg(t, m[4] - 0.2 + i * 0.15, m[4] + 0.8 + i * 0.15), t))
    # una abeja de México que no está aquí (frase 2): aparece en una burbuja y se va
    ab_ = seg(t, m[2] - 0.2, m[2] + 0.4) * (1 - seg(t, m[2] + 2.6, m[2] + 3.2))
    if ab_ > 0:
        bx, by = 1620, 470
        ala = 10 * math.sin(t * 40)
        s.append(f"<g opacity='{ab_:.2f}'><circle cx='{bx}' cy='{by}' r='120' fill='#fff' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{bx - 110}' cy='{by + 130}' r='22' fill='#fff' stroke='{INK}' stroke-width='6'/><circle cx='{bx - 150}' cy='{by + 175}' r='12' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<ellipse cx='{bx - 12}' cy='{by - 36 - ala:.0f}' rx='26' ry='16' fill='#dff4ff' stroke='{INK}' stroke-width='5'/>"
                 f"<ellipse cx='{bx + 16}' cy='{by - 36 + ala:.0f}' rx='26' ry='16' fill='#dff4ff' stroke='{INK}' stroke-width='5'/>"
                 f"<ellipse cx='{bx}' cy='{by}' rx='58' ry='38' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M{bx - 18} {by - 34} L{bx - 18} {by + 34} M{bx + 10} {by - 36} L{bx + 10} {by + 36}' stroke='{INK}' stroke-width='12'/>"
                 f"<circle cx='{bx + 38}' cy='{by - 8}' r='7' fill='{INK}'/>"
                 f"<line x1='{bx - 90}' y1='{by - 90}' x2='{bx + 90}' y2='{by + 90}' stroke='#e8382f' stroke-width='16' stroke-linecap='round' opacity='{seg(t, m[2] + 1.2, m[2] + 1.6):.2f}'/></g>")
    # el niño llega y poliniza la flor (frase 3)
    nn = seg(t, m[3] - 0.3, m[3] + 1.6)
    if nn > 0 and t < m[4] + 2.5:
        nx = lerp(2050, 1310, nn) - lerp(0, 0, 0)
        brazo = seg(t, m[3] + 1.6, m[3] + 2.8)
        mano = (lerp(70, -230, brazo), lerp(-200, -360, brazo))
        o = 1 - seg(t, m[4] + 1.6, m[4] + 2.4)
        s.append(f"<g opacity='{o:.2f}'>{nino(nx, 885, 0.92, t, mano)}</g>")
    s.append(destellos(1090, 560, seg(t, poli, poli + 1.6), 12, 200))
    # Pucherín observa
    px = lerp(-250, 620, seg(t, 0, 2.6)) + 30 * math.sin(t * 0.8)
    py = 480 + 20 * math.sin(t * 1.9)
    s.append(puchero(px, py, 0.78, t, ang=6 * math.sin(t * 1.4), mira=(8, -2), guino=(m[4] + 2.6 < t < m[4] + 3.0),
                     boca=0.7 if poli < t < poli + 0.8 else 0))
    return "".join(s)


def alpes(t):
    s = [cielo("#6ccbff", "#eaf8ff", "al")]
    s.append(nube((200 + t * 16) % 2300 - 300, 170, 1.0) + nube((1100 + t * 22) % 2300 - 300, 230, 0.7))
    s.append(f"<path d='M-20 640 L260 300 L420 460 L640 220 L900 520 L1120 280 L1380 560 L1600 330 L1940 620 L1940 1080 L-20 1080 Z' fill='#8aa3c7' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for d in ("M260 300 L210 360 L250 350 L280 380 L310 340 Z", "M640 220 L580 290 L630 280 L660 310 L700 285 Z",
              "M1120 280 L1060 350 L1110 340 L1140 370 L1180 345 Z", "M1600 330 L1540 400 L1590 390 L1620 420 L1660 395 Z"):
        s.append(f"<path d='{d}' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<path d='M-20 640 Q400 580 960 620 T1940 640 L1940 1080 L-20 1080 Z' fill='#7fd36b' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(14):
        fx = (i * 157) % 1920; fy = 700 + (i * 71) % 200
        s.append(f"<circle cx='{fx}' cy='{fy}' r='9' fill='{['#fff', '#ffd23f', '#ff8ac0'][i % 3]}' stroke='{INK}' stroke-width='3'/>")
    return "".join(s)


def interior_queso(t, k_heno, entra=1.0):
    s = [f"<defs><radialGradient id='iq' cx='0.5' cy='0.5' r='0.7'><stop offset='0' stop-color='#ffe48a'/><stop offset='1' stop-color='#f2b632'/></radialGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#iq)'/>"]
    for i, (ax, ay, r) in enumerate(AGUJ):
        s.append(f"<g transform='translate({960 + ax:.0f},{540 + ay:.0f})'><circle r='{r:.0f}' fill='#e5a522' stroke='{mix('#e5a522', INK, 0.35)}' stroke-width='5'/>"
                 f"<path d='M{-r * 0.7:.0f} {-r * 0.3:.0f} Q0 {-r:.0f} {r * 0.7:.0f} {-r * 0.3:.0f}' fill='none' stroke='#c7861a' stroke-width='7'/></g>")
    return "".join(s)


HENO = [(700, 420, 20), (1150, 640, -30), (1500, 400, 50), (880, 760, 10)]


def esc_queso(t, dur, m):
    dentro = seg(t, m[1] + 1.0, m[1] + 1.8) * (1 - seg(t, m[4] - 0.5, m[4] + 0.3))
    if t < m[1] + 1.4 or t > m[4] - 0.1:
        # fuera: prado alpino con la gran cuña (o, al final, la comparación)
        if t < m[4] - 0.1:
            z = 1 + 3.5 * ease(seg(t, m[1] + 0.2, m[1] + 1.4))
            esc = alpes(t) + vaca(400, 800, 0.8, t) + cuna_queso(1140, 600, 1.1, t)
            s = [f"<g transform='translate(1080,740) scale({z:.3f}) translate(-1080,-740)'>{esc}</g>"]
            px = lerp(-250, 760, seg(t, 0, 2.6)) + lerp(0, 330, seg(t, m[1] + 0.1, m[1] + 1.3))
            py = 430 + 20 * math.sin(t * 2) + lerp(0, 300, seg(t, m[1] + 0.1, m[1] + 1.3))
            s.append(puchero(px, py, 0.8 * (1 - 0.6 * seg(t, m[1] + 0.3, m[1] + 1.3)), t, ang=6 * math.sin(t * 1.6), mira=(10, 4),
                             boca=0.7 if m[1] < t < m[1] + 0.6 else 0))
        else:
            s = [alpes(t)]
            cmp_ = seg(t, m[4] - 0.1, m[4] + 0.8)
            # antes: cubo abierto en el establo, cae heno -> queso con muchos agujeros
            s.append(f"<g opacity='{cmp_:.2f}'>")
            s.append(f"<rect x='180' y='300' width='640' height='560' rx='40' fill='#fff7e0' stroke='{INK}' stroke-width='{LW}'/>")
            s.append(f"<rect x='1100' y='300' width='640' height='560' rx='40' fill='#eef7ff' stroke='{INK}' stroke-width='{LW}'/>")
            s.append(cubo(400, 520, 0.9, t))
            for i in range(5):
                k = (t * 0.7 + i / 5) % 1
                s.append(heno(330 + i * 35, 340 + k * 100, 0.6, i * 40 + t * 90))
            s.append(loncha(620, 700, 0.75, [(-90, -40, 26), (-20, 30, 34), (60, -50, 22), (100, 40, 28), (-100, 50, 18), (20, -60, 14), (-50, -10, 12)]))
            s.append(tanque(1300, 540, 0.85, t))
            s.append(loncha(1540, 700, 0.75, [(-40, 10, 20), (70, -30, 14)]))
            s.append(f"<path d='M880 580 L1040 580' stroke='{INK}' stroke-width='26' stroke-linecap='round'/><path d='M1000 540 L1050 580 L1000 620' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round' stroke-linejoin='round'/>"
                     f"<path d='M880 580 L1040 580' stroke='#ffd23f' stroke-width='12' stroke-linecap='round'/><path d='M1000 540 L1050 580 L1000 620' fill='none' stroke='#ffd23f' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>")
            s.append("</g>")
            s.append(destellos(620, 700, seg(t, m[4] + 0.8, m[4] + 2.4), 10, 200))
            # pétalos morados que llegan volando (frase 5: la siguiente parada)
            pe = seg(t, m[5] - 0.2, dur)
            for i in range(10):
                k = (t * 0.4 + i / 10) % 1
                s.append(f"<ellipse cx='{2000 - k * 2200:.0f}' cy='{300 + (i * 97) % 500 + 40 * math.sin(t * 3 + i):.0f}' rx='26' ry='12' transform='rotate({t * 120 + i * 40:.0f} {2000 - k * 2200:.0f} {300 + (i * 97) % 500 + 40 * math.sin(t * 3 + i):.0f})' fill='#9b5de5' stroke='{INK}' stroke-width='4' opacity='{pe:.2f}'/>")
            s.append(puchero(lerp(960, 960, 0), 900 - 0 + 1000 * (1 - seg(t, m[4] + 0.6, m[4] + 1.8)) - 120 + 14 * math.sin(t * 2), 0.6, t, ang=5 * math.sin(t * 1.5), mira=(0, -8)))
        if dentro > 0:
            s.append(f"<rect width='{W}' height='{H}' fill='#ffe48a' opacity='{dentro:.2f}'/>")
        return "".join(s)
    # dentro del queso
    s = [interior_queso(t, 0)]
    # bacterias que comen y eructan burbujas (frase 2)
    bt = seg(t, m[2] - 0.3, m[2] + 0.6)
    burbujas_ = []
    for i, (bx, by) in enumerate([(560, 640), (1360, 520), (900, 360), (1600, 760)]):
        x = bx + 40 * math.sin(t * 0.8 + i); y = by + 30 * math.cos(t * 0.9 + i)
        s.append(f"<g opacity='{bt:.2f}'>{bacteria(x, y, 0.9, t, i * 1.3, ['#c89bff', '#7ad3ff', '#ff9ac0', '#9be38a'][i])}</g>")
        if bt > 0.5:
            for j in range(3):
                k = ((t - m[2]) * 0.6 + j / 3 + i * 0.2) % 1
                burbujas_.append(f"<circle cx='{x + 70 + k * 90:.0f}' cy='{y - 30 - k * 120:.0f}' r='{8 + 26 * k:.0f}' fill='#fffbe8' fill-opacity='0.5' stroke='#fff' stroke-width='4' opacity='{1 - k:.2f}'/>")
    # partículas de heno y burbujas que crecen a su alrededor (frase 3): el gran momento
    hk = seg(t, m[3] - 0.2, m[3] + 0.5)
    crece = seg(t, m[3] + 0.8, m[3] + 3.5)
    for i, (hx, hy, a) in enumerate(HENO):
        if crece > 0:
            r = 30 + 90 * crece * (0.8 + 0.2 * i % 2)
            s.append(f"<circle cx='{hx}' cy='{hy}' r='{r:.0f}' fill='#e5a522' stroke='{INK}' stroke-width='6'/>"
                     f"<path d='M{hx - r * 0.7:.0f} {hy - r * 0.3:.0f} Q{hx} {hy - r:.0f} {hx + r * 0.7:.0f} {hy - r * 0.3:.0f}' fill='none' stroke='#c7861a' stroke-width='8'/>")
        if hk > 0:
            s.append(f"<g opacity='{hk:.2f}'>{heno(hx, hy + 10 * math.sin(t * 2 + i), 1.0, a + 10 * math.sin(t + i), seg(t, m[3], m[3] + 1) * (0.6 + 0.4 * math.sin(t * 6 + i)))}</g>")
        s.append(destellos(hx, hy, seg(t, m[3] + 0.6 + i * 0.25, m[3] + 2.0 + i * 0.25), 8, 150))
    s.extend(burbujas_)
    s.append(puchero(330 + 40 * math.sin(t * 0.7), 420 + 30 * math.sin(t * 1.3), 0.6, t, ang=8 * math.sin(t * 1.2), mira=(10, 0),
                     boca=0.7 if m[3] + 0.8 < t < m[3] + 1.6 else 0))
    if dentro < 1:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffe48a' opacity='{1 - dentro:.2f}'/>")
    return "".join(s)


def amanecer(t):
    s = [cielo("#ff9ac0", "#ffe0a0", "am")]
    s.append(f"<circle cx='1500' cy='560' r='190' fill='#fff3a0' opacity='0.4'/><circle cx='1500' cy='560' r='110' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nube((300 + t * 14) % 2300 - 300, 190, 0.9) + nube((1100 + t * 18) % 2300 - 300, 260, 0.6))
    s.append(f"<path d='M-20 600 Q500 540 960 580 T1940 590 L1940 1080 L-20 1080 Z' fill='#6fbf55' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, sc, f in CAMPO:
        s.append(crocus(x, y, sc, t, fase=f))
    return "".join(s)


def esc_azafran(t, dur, m):
    s = [amanecer(t)]
    # flor grande en primer plano (frase 0-2)
    fg = 1 - seg(t, m[3] - 0.5, m[3] + 0.3)
    brillo = seg(t, m[1] - 0.2, m[1] + 0.8)
    arranca = seg(t, m[2] + 0.6, m[2] + 2.4)
    if fg > 0:
        s.append(f"<g opacity='{fg:.2f}'>{crocus(1180, 620, 1.55, t, brillo, hilos=arranca < 0.5)}</g>")
        if 0 < arranca < 1:   # los hilos vuelan al bote
            for i in range(3):
                k = clamp(arranca * 1.3 - i * 0.15)
                hx = lerp(1180 + (i - 1) * 60, 640, k); hy = lerp(380, 560, k) - 140 * math.sin(math.pi * k)
                s.append(f"<path d='M{hx - 30:.0f} {hy:.0f} Q{hx:.0f} {hy - 20:.0f} {hx + 30:.0f} {hy:.0f}' fill='none' stroke='#d8261c' stroke-width='9' stroke-linecap='round'/>")
        s.append(f"<g opacity='{fg * seg(t, m[2] - 0.2, m[2] + 0.4):.2f}'>{bote(640, 700, 0.8, 0.12 * arranca, t)}</g>")
    # balanza: montaña de flores contra un botecito (frase 3): el gran momento
    bz = seg(t, m[3] - 0.4, m[3] + 0.4)
    if bz > 0:
        monton = seg(t, m[3] + 0.2, m[3] + 3.2)
        pos = []
        for fila in range(6):
            nf = 6 - fila
            pos += [((c - (nf - 1) / 2) * 46, -6 - fila * 34) for c in range(nf)]
        n = int(2 + (len(pos) - 2) * monton)
        izq = "".join(crocus(fx, fy, 0.26, t, fase=i, tallo=False) for i, (fx, fy) in enumerate(pos[:n]))
        der = bote(0, -6, 0.55, 1.0, t, seg(t, m[4], m[4] + 1))
        incl = lerp(18, 0, monton) + 2 * math.sin(t * 2) * (1 - monton)
        s.append(f"<g opacity='{bz:.2f}'>{balanza(960, 430, incl, izq, der)}</g>")
        for i in range(8):   # flores que caen sobre el plato
            if monton < 1:
                k = (t * 1.2 + i / 8) % 1
                s.append(f"<g opacity='{bz * (1 - monton):.2f}'>{crocus(500 + (i * 37) % 180, 200 + k * 300, 0.25, t, fase=i, tallo=False)}</g>")
        s.append(destellos(1290, 520, seg(t, m[4] + 0.2, m[4] + 1.8), 12, 200, "#ffd23f"))
    # Pucherín
    gira = seg(t, m[4] + 2.0, dur)
    px = lerp(-250, 420, seg(t, 0, 2.6)) + 20 * math.sin(t * 0.9)
    py = 440 + 18 * math.sin(t * 2.1)
    if bz > 0:
        px = lerp(px, 1600, bz); py = lerp(py, 360, bz)
    s.append(puchero(px, py, 0.72, t, ang=6 * math.sin(t * 1.5) + 360 * gira * gira, mira=(-8 if bz > 0.5 else 8, 2),
                     boca=0.7 if m[3] + 2.6 < t < m[3] + 3.4 else 0))
    if gira > 0:
        for i in range(3):
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{(120 + i * 60) * gira:.0f}' fill='none' stroke='#c89bff' stroke-width='10' opacity='{(1 - gira) * 0.8:.2f}'/>")
    return "".join(s)


def tunel(t, k):
    s = [f"<rect width='{W}' height='{H}' fill='#1a0b3a'/>"]
    for i in range(12):
        r = ((t * 260 + i * 140) % 1700)
        col = ["#7a3fc0", "#3a8dff", "#ff8ac0", "#ffd23f"][i % 4]
        s.append(f"<ellipse cx='960' cy='560' rx='{r:.0f}' ry='{r * 0.6:.0f}' fill='none' stroke='{col}' stroke-width='{8 + r / 40:.0f}' opacity='{0.7 * k:.2f}' transform='rotate({t * 40 + i * 15:.0f} 960 560)'/>")
    return "".join(s)


def desierto_negro(t, noche=1.0):
    s = [cielo(mix("#8fd3ff", "#0b0f2e", noche), mix("#ffe8c0", "#3a2a5a", noche), "dn")]
    if noche > 0:
        for x, y, r, f in ESTRELLAS:
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * (0.7 + 0.3 * math.sin(t * 3 + f)):.1f}' fill='#fff8d0' opacity='{noche:.2f}'/>")
        s.append(f"<circle cx='1560' cy='270' r='58' fill='#fff4c8' stroke='{INK}' stroke-width='6' opacity='{noche:.2f}'/>")
    else:
        s.append(f"<circle cx='1560' cy='270' r='70' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-20 620 Q300 580 700 610 T1400 600 T1940 615 L1940 1080 L-20 1080 Z' fill='{mix('#c9a06a', '#4a3a3a', noche)}' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, r in PIEDRAS:
        s.append(f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='{r:.0f}' ry='{r * 0.6:.0f}' fill='{mix('#3a3532', '#1e1b1a', noche)}' stroke='{INK}' stroke-width='5'/>")
    return "".join(s)


def choza(x, base, t, noche):
    return (f"<path d='M{x - 260} {base} Q{x - 250} {base - 240} {x} {base - 300} Q{x + 250} {base - 240} {x + 260} {base} Z' fill='{mix('#9a7a50', '#4a3a2a', noche)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            + "".join(f"<path d='M{x - 220 + i * 60} {base - 120 - 60 * math.sin(math.pi * (i + 0.5) / 8):.0f} L{x - 190 + i * 60} {base - 230 - 30 * math.sin(math.pi * (i + 0.5) / 8):.0f}' stroke='{mix('#6a5030', '#2a2018', noche)}' stroke-width='8' stroke-linecap='round'/>" for i in range(8))
            + "".join(f"<ellipse cx='{x - 240 + i * 60}' cy='{base - 20}' rx='34' ry='24' fill='{mix('#6a645c', '#3a3632', noche)}' stroke='{INK}' stroke-width='5'/>" for i in range(9))
            + f"<path d='M{x - 60} {base} Q{x - 60} {base - 130} {x} {base - 130} Q{x + 60} {base - 130} {x + 60} {base} Z' fill='#140e0a' stroke='{INK}' stroke-width='6'/>")


def esc_pan(t, dur, m):
    tun = 1 - seg(t, m[1] - 1.4, m[1] - 0.4)
    linea = seg(t, m[4] - 0.4, m[4] + 0.4)
    hoy = seg(t, m[3] - 0.4, m[3] + 0.4) * (1 - linea)
    if linea < 1:
        noche = 1 - hoy
        s = [desierto_negro(t, noche), choza(560, 760, t, noche)]
        s.append(hogar(1060, 840, t, fuego=1 - hoy, migas=hoy))
        if hoy < 1:
            o = 1 - hoy
            muele = math.sin(t * 5)
            amasa = seg(t, m[2] - 0.2, m[2] + 0.6)
            # persona que muele grano sobre una piedra
            s.append(f"<g opacity='{o:.2f}'>")
            s.append(f"<ellipse cx='1470' cy='880' rx='120' ry='36' fill='#7a7068' stroke='{INK}' stroke-width='7'/>")
            s.append(f"<ellipse cx='{1470 + 50 * muele:.0f}' cy='850' rx='46' ry='22' fill='#9a9088' stroke='{INK}' stroke-width='6'/>")
            for i in range(6):
                s.append(f"<circle cx='{1400 + i * 26}' cy='{866 - (i % 2) * 6}' r='6' fill='#f2e0b0' stroke='{INK}' stroke-width='2'/>")
            s.append(persona(1610, 900, 0.95, t, "#b07a52", "#8a5a34", "#2a1a10", [(-150 + 50 * muele, -60), (-140 + 50 * muele, -40)], barba=True))
            # persona que cuece el pan plano junto al fuego (frase 2)
            pan_x = lerp(820, 960, amasa)
            s.append(persona(700, 920, 0.95, t, "#9a6a46", "#a8743e", "#3a2418", [(lerp(40, 150, amasa), lerp(-60, -90, amasa)), (lerp(80, 170, amasa), lerp(-40, -80, amasa))]))
            s.append(f"<ellipse cx='960' cy='830' rx='110' ry='22' fill='#5a5550' stroke='{INK}' stroke-width='6'/>")
            s.append(pan_plano(pan_x, 805 - 30 * math.sin(math.pi * amasa), 0.7, lerp(0.1, 0.7, seg(t, m[2] + 1.0, m[2] + 3.5))))
            if amasa > 0.9:
                s.append(vapor(960, 780, t, 3, 140, 0.8))
            s.append("</g>")
        if hoy > 0:   # hoy: una arqueóloga encuentra las migas quemadas
            s.append(f"<g opacity='{hoy:.2f}'>")
            s.append(persona(1380, 930, 0.95, t, "#f0c8a0", "#d9b26a", "#8a4a1a", [(-170 + 30 * math.sin(t * 6), -70), (-120, -40)]))
            s.append(f"<path d='M1290 760 L1340 720' stroke='{INK}' stroke-width='10'/><rect x='1310' y='690' width='70' height='26' rx='6' fill='#e8452c' stroke='{INK}' stroke-width='5' transform='rotate(-30 1345 703)'/>")
            dentro = "".join(f"<ellipse cx='{1060 + dx * 3}' cy='{560 + dy * 3}' rx='34' ry='22' fill='#2a1a10' stroke='{INK}' stroke-width='5'/>" for dx, dy in ((-40, -10), (10, -16), (50, -6), (-10, 16), (30, 26)))
            s.append(lupa(1060, 560, 160 * seg(t, m[3] + 0.4, m[3] + 1.2) + 1, dentro, seg(t, m[3] + 0.4, m[3] + 1.0), "lpn"))
            s.append(destellos(1060, 560, seg(t, m[3] + 1.4, m[3] + 3.0), 12, 220))
            s.append("</g>")
        px = 330 + 30 * math.sin(t * 0.8); py = 430 + 16 * math.sin(t * 2)
        if tun > 0:
            px = lerp(px, 960, tun); py = lerp(py, 560, tun)
        if linea > 0:
            s.append(f"<g opacity='{linea:.2f}'>{desierto_negro(t, 0)}</g>")
    else:
        s = [desierto_negro(t, 0)]
        px = py = None
    if linea > 0:
        # línea del tiempo: el pan (izquierda) y, 4.000 años después, los campos de trigo (derecha)
        avanza = seg(t, m[4] + 0.4, m[4] + 3.4)
        s.append(f"<g opacity='{linea:.2f}'>")
        s.append(f"<rect x='300' y='590' width='1320' height='26' rx='13' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<rect x='300' y='590' width='{1320 * avanza:.0f}' height='26' rx='13' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(9):
            s.append(f"<line x1='{300 + i * 165}' y1='570' x2='{300 + i * 165}' y2='636' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<circle cx='320' cy='470' r='105' fill='#fff7e0' stroke='{INK}' stroke-width='{LW}'/>" + pan_plano(320, 470, 0.75, 0.7))
        for i in range(7):
            s.append(trigo(1500 + (i - 3) * 50, 560, 0.75, t, i, seg(t, m[4] + 2.6 + i * 0.1, m[4] + 3.6 + i * 0.1)))
        s.append("</g>")
        s.append(destellos(1500, 420, seg(t, m[4] + 3.4, m[4] + 5.0), 14, 260))
        qx = lerp(440, 1620, avanza); qy = 320 + 16 * math.sin(t * 3) - 40 * math.sin(math.pi * avanza)
        s.append(puchero(qx if px is None else lerp(px, qx, linea), qy if py is None else lerp(py, qy, linea), 0.6, t,
                         ang=8 * math.sin(t * 1.8), mira=(10, 0), boca=0.7 if m[4] + 3.4 < t < m[4] + 4.4 else 0))
    else:
        s.append(puchero(px, py, lerp(0.72, 1.0, tun), t, ang=6 * math.sin(t * 1.6) + (t * 400 % 360) * (tun > 0.3), mira=(10, 4),
                         boca=0.7 if m[3] + 1.4 < t < m[3] + 2.2 else 0))
    if tun > 0:
        s.append(f"<g opacity='{tun:.2f}'>{tunel(t, 1)}</g>")
        s.append(puchero(960, 560, 1.0, t, ang=(t * 300) % 360))
    return "".join(s)


def esc_final(t, dur, m):
    s = [cocina(t, 1.0, "cf", vx=300)]
    # mesa con lo que hemos visto
    s.append(pan_plano(1180, 700, 0.8, 0.6) + cuna_queso(1530, 650, 0.3, t) + chile(1730, 600, 0.6, 70) + bote(900, 718, 0.55, 1.0, t))
    s.append(flor_vainilla(780, 690, 0.8, 1.0, t, -10))
    s.append(puchero(1180 + 30 * math.sin(t * 0.9), 500 + 16 * math.sin(t * 2), 0.8, t, ang=6 * math.sin(t * 1.6),
                     guino=(m[2] + 0.4 < t < m[2] + 0.8), mira=(-10, -8)))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    bx, by = 1180, 300
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate({bx},{by}) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='{bx + 365}' cy='{by}' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(bx + 365, by, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(bx + 365, by, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, bx - 20, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(900, by + 15, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, bx + 380, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, by + 20, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic_ = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic_))
    s.append(destellos(bx, by, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Un pan más viejo que los campos de trigo?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que existe un pan cuatro mil años más viejo que los campos de trigo?",
                "Hoy recorremos la cocina como nunca la has visto… y la última parada te dejará con la boca abierta.",
                "Nos lleva Pucherín, la ollita voladora.",
                "¡Suscríbete y a cocinar!"]},
    {"titulo": "1. El fuego falso del chile", "escena": esc_chile, "tarjeta": "CAPÍTULO 1 · EL FUEGO FALSO",
     "frases": ["Primera parada: un huerto lleno de chiles rojos.",
                "Pucherín le da un mordisquito a uno… ¡y empieza a echar fuego por la boca!",
                "Pero en ese chile no hay nada caliente. Lo que tiene es una sustancia llamada capsaicina.",
                "En la boca tenemos sensores que avisan cuando algo quema, a partir de unos cuarenta y tres grados.",
                "Y la capsaicina enciende justo esos sensores: ¡el cerebro cree que te estás quemando, aunque no sea verdad!",
                "Quien lo descubrió, David Julius, ganó el Premio Nobel en dos mil veintiuno."],
     "grandes": {3: "43 °C", 4: "¡FUEGO FALSO!"}},
    {"titulo": "2. El secreto de la vainilla", "escena": esc_vainilla, "tarjeta": "CAPÍTULO 2 · EL SECRETO DE LA VAINILLA",
     "frases": ["Segunda parada: una isla tropical, en el año mil ochocientos cuarenta y uno.",
                "Aquí trepa una planta con flores amarillentas. Es una orquídea… ¡y de ella sale la vainilla!",
                "Pero lejos de México no daba ni una vaina: allí la polinizaban unas abejas, aquí no. ¡Y cada flor dura abierta un solo día!",
                "Entonces, un niño de doce años, Edmond Albius, descubrió cómo polinizarla a mano, con un palito y el dedo.",
                "Y hoy, casi toda la vainilla del mundo se sigue polinizando así: flor a flor."],
     "grandes": {3: "12 AÑOS"}},
    {"titulo": "3. Los agujeros del queso", "escena": esc_queso, "tarjeta": "CAPÍTULO 3 · LOS AGUJEROS DEL QUESO",
     "frases": ["Volamos a los Alpes suizos, hasta un queso emmental gigante.",
                "¿De dónde salen sus agujeros? ¡Nos metemos dentro!",
                "Unas bacterias diminutas se comen el ácido de la leche y sueltan burbujas de gas, como eructos.",
                "Pero en dos mil quince, unos científicos suizos descubrieron el truco: cada burbuja nace alrededor de una motita de heno.",
                "Antes caían trocitos de heno en el cubo al ordeñar. Hoy, con máquinas, la leche está tan limpia… ¡que el queso sale con menos agujeros!",
                "Pero en la próxima parada, vamos a necesitar muchísimas flores…"],
     "grandes": {3: "¡HENO!"}},
    {"titulo": "4. El oro rojo de las flores", "escena": esc_azafran, "tarjeta": "CAPÍTULO 4 · EL ORO ROJO",
     "frases": ["Amanece sobre un campo de flores moradas: son flores de azafrán.",
                "Cada flor tiene solo tres hilitos rojos, y esos hilitos son la especia.",
                "Hay que recogerlos a mano, flor a flor.",
                "¿Cuántas flores hacen falta para un solo kilo de azafrán? ¡Más de ciento cincuenta mil!",
                "Por eso es una de las especias más caras del mundo. Pero la última parada… es la más increíble de todas."],
     "grandes": {3: "150.000 FLORES"}},
    {"titulo": "5. El pan más antiguo del mundo", "escena": esc_pan, "tarjeta": "CAPÍTULO 5 · EL PAN MÁS ANTIGUO",
     "frases": ["Última parada: Pucherín viaja atrás en el tiempo, hasta el desierto negro de Jordania.",
                "Hace catorce mil cuatrocientos años, aquí vivían cazadores y recolectores, alrededor de hogueras de piedra.",
                "Molían cereales salvajes, amasaban la harina y cocían un pan plano junto al fuego.",
                "Los arqueólogos encontraron sus migas quemadas dentro de esas hogueras: ¡es el pan más antiguo que se conoce!",
                "Y lo más alucinante: es al menos cuatro mil años más viejo que la agricultura. ¡Hubo pan antes que campos de trigo!"],
     "grandes": {1: "14.400 AÑOS", 4: "+4.000 AÑOS"}, "extra": 1.0},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por la cocina: chiles que engañan, quesos con heno y un pan de catorce mil años.",
                "Si te ha abierto el apetito de curiosidades, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ninguna aventura: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
