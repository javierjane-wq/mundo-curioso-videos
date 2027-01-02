"""Episodio "Los gigantes del mar" con Burbu, el submarino del canal (tema de océano).

Datos (verificados el 02-01-2027):
- El pez óseo más pesado medido es un pez luna cabeza de bulto (Mola alexandrini) hallado muerto
  junto a la isla de Faial (Azores) el 9-12-2021: 2.744 kg, 3,25 m de largo y 3,6 m de punta a punta
  de las aletas (Guinness World Records «Heaviest bony fish»); pesaba como un todoterreno grande y los
  peces luna comen sobre todo medusas (Smithsonian Magazine 19-10-2022).
- El kelp gigante crece hasta dos pies (unos 60 cm) al día y mide 160 pies (unos 49 m) o más
  (National Park Service «Giant Kelp»).
- El cangrejo araña japonés (Macrocheira kaempferi) es el crustáceo marino más largo: el mayor medía
  3,69 m de punta a punta de las patas y pesaba 18,6 kg; vive 50 años o más (Guinness World Records
  «Longest marine crustacean»); se adorna el caparazón con esponjas (Wikipedia «Japanese spider crab»).
- La ballena azul mide hasta 110 pies (unos 33,5 m) y pesa hasta 330.000 libras; las más grandes
  pueden comer hasta 6 toneladas de kril al día (NOAA Fisheries «Blue Whale»).
- En abril de 2020 la expedición del buque Falkor (Schmidt Ocean Institute, Nerida Wilson, Western
  Australian Museum) grabó en los cañones submarinos de Ningaloo (Australia Occidental), a unos 630 m,
  un sifonóforo (Apolemia) de unos 45-46 m extendido en espiral «como un ovni»: una colonia de zooides
  que se clonan miles de veces y que caza con tentáculos urticantes peces y pequeños crustáceos
  (Live Science «'Longest animal ever' discovered…»; EarthSky 21-04-2020). Es más largo que una
  ballena azul (33,5 m, NOAA).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2027-01-02-historia"
TITULO = "Los gigantes del mar"
VOZ = "em_santa"
VELOCIDAD = 0.95
MUSICA = 76

W, H = 1920, 1080
rng = np.random.default_rng(20270102)
NIEVE = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 4), rng.uniform(6, 18)) for _ in range(45)]
KRIL = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.6, 1.2), rng.uniform(0, 6.3)) for _ in range(170)]


# ================= piezas comunes =================
def agua(p, t, rayos=True, idg="ag"):
    """Fondo de mar tropical. p = profundidad de 0 (superficie) a 1 (abismo)."""
    top = mix(mix("#4fd6e8", "#0d6aa8", clamp(p * 2)), "#030b1c", clamp((p - 0.5) * 2))
    bot = mix(mix("#17a0c8", "#073f70", clamp(p * 2)), "#01040c", clamp((p - 0.5) * 2))
    s = [f"<defs><linearGradient id='{idg}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='1' stop-color='{bot}'/></linearGradient>"
         f"<linearGradient id='{idg}r' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff' stop-opacity='0.4'/>"
         "<stop offset='1' stop-color='#fff' stop-opacity='0'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#{idg})'/>"]
    if rayos and p < 0.6:
        a = clamp(1 - p / 0.6)
        for i in range(6):
            x = 150 + i * 330 + 60 * math.sin(t * 0.4 + i)
            s.append(f"<path d='M{x - 40:.0f} 0 L{x + 60:.0f} 0 L{x + 260:.0f} {H} L{x + 60:.0f} {H} Z' fill='url(#{idg}r)' "
                     f"opacity='{a * (0.45 + 0.3 * math.sin(t * 0.7 + i * 2)):.2f}'/>")
    for x, y, r, v in NIEVE:
        yy = (y + t * v) % H
        s.append(f"<circle cx='{x + 12 * math.sin(t * 0.5 + x):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#e8f6ff' opacity='{0.12 + 0.3 * p:.2f}'/>")
    return "".join(s)


def suelo_arena(col="#f1dca4", y0=860):
    return (f"<path d='M0 {y0} Q240 {y0 - 30} 480 {y0 - 6} T960 {y0 - 10} T1440 {y0 + 4} T1920 {y0 - 12} L1920 1080 L0 1080 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M0 {y0 + 95} Q300 {y0 + 70} 640 {y0 + 90} T1280 {y0 + 82} T1920 {y0 + 95} L1920 1080 L0 1080 Z' fill='{mix(col, '#8a6a3a', 0.25)}'/>"
            + "".join(f"<path d='M{120 + i * 260} {y0 + 40 + (i % 3) * 14} q24 -10 48 0' fill='none' stroke='{mix(col, '#8a6a3a', 0.35)}' stroke-width='6' stroke-linecap='round'/>" for i in range(7)))

def burbujas(t, x, y, n=8, sube=320, tam=1.0, fase=0.0):
    s = []
    for i in range(n):
        k = ((t * 0.9 + i / n + fase) % 1)
        bx = x + 22 * math.sin(t * 3 + i * 1.7) - i * 4
        by = y - k * sube
        r = (5 + (i % 4) * 3) * tam * (0.6 + k)
        s.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{r:.1f}' fill='#d8f3ff' fill-opacity='0.35' stroke='#ffffff' stroke-width='3' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def submarino(x, y, s, t, luz=0.0, ang=0.0, guino=False, ojos=1.0):
    """Burbu: submarino naranja con un gran ojo de buey por ojo, periscopio y hélice."""
    parp = 0.12 if (t % 3.7) < 0.13 or guino else 1.0
    helice = abs(math.sin(t * 18))
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if luz > 0.01:
        g.append("<defs><linearGradient id='haz' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.85'/>"
                 "<stop offset='1' stop-color='#fff6c8' stop-opacity='0'/></linearGradient></defs>"
                 f"<path d='M175 22 L760 -170 L760 230 Z' fill='url(#haz)' opacity='{luz:.2f}'/>")
    g.append(f"<ellipse cx='0' cy='95' rx='150' ry='14' fill='#000' opacity='0.12'/>")
    g.append(f"<path d='M-150 -10 L-215 -62 L-205 0 L-215 62 L-150 10 Z' fill='#f06a28' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-236' y='-6' width='26' height='12' rx='4' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='-240' cy='0' rx='10' ry='{8 + 42 * helice:.0f}' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M10 -78 L10 -150 L48 -150' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<path d='M10 -78 L10 -150 L48 -150' fill='none' stroke='#c9ced6' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<rect x='-70' y='-112' width='110' height='58' rx='20' fill='#ffa95e' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-170' y='-72' width='350' height='150' rx='75' fill='#ff8a3d' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-150 40 Q10 70 165 40' fill='none' stroke='#e0662a' stroke-width='14' stroke-linecap='round'/>")
    for rx in (-120, -80, -40):
        g.append(f"<circle cx='{rx}' cy='-20' r='13' fill='#cdeeff' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle cx='88' cy='-6' r='50' fill='#e9f7ff' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='88' cy='-6' r='40' fill='none' stroke='#9aa3ad' stroke-width='5'/>")
    g.append(f"<g transform='translate(98,-4) scale({ojos:.2f},{parp * ojos:.2f})'><circle r='22' fill='#1e2a38'/><circle cx='-7' cy='-8' r='8' fill='#fff'/></g>")
    g.append(f"<path d='M70 48 Q92 62 116 48' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='172' cy='22' r='15' fill='{mix('#8a8f96', '#fff3a8', luz)}' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    return "".join(g)


def pez(x, y, s, t, color, aleta=None, ojo=True, dirx=1, op=1.0):
    aleta = aleta or mix(color, "#000000", 0.25)
    c = 18 * math.sin(t * 9)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * dirx:.3f},{s:.3f})' opacity='{op:.2f}'>"
            f"<path d='M-70 0 L-120 {-40 + c:.0f} L-112 0 L-120 {40 + c:.0f} Z' fill='{aleta}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-20 -38 L5 -62 L25 -36 Z' fill='{aleta}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='0' rx='80' ry='42' fill='{color}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-10 -30 Q8 0 -10 30' fill='none' stroke='{aleta}' stroke-width='7'/>"
            + (f"<circle cx='45' cy='-10' r='13' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='49' cy='-10' r='6' fill='{INK}'/>" if ojo else "")
            + f"<path d='M62 14 Q70 18 76 12' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")


def banco(t, y, dirx=1, n=6, col="#ffd23f", vel=90, fase=0.0, s=0.35):
    out = []
    for i in range(n):
        x = ((t * vel + i * 95 + fase * 400) % 2400) - 240
        if dirx < 0:
            x = W - x
        out.append(pez(x, y + 26 * math.sin(i * 1.9 + t * 1.3), s, t + i, col, dirx=dirx))
    return "".join(out)


def destellos(cx, cy, k, n=10, r=220, col="#fff6a8"):
    if k <= 0:
        return ""
    s = []
    for i in range(n):
        a = i / n * 2 * math.pi
        d = r * (0.4 + 0.6 * k)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        e = 18 * (1 - k) + 6
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' opacity='{1 - k:.2f}'/>")
    return "".join(s)



def medusa(x, y, s, t, brillo, col="#ffa8d8"):
    b = 0.85 + 0.15 * math.sin(t * 3 + x)
    cuerpo = mix("#20304a", col, brillo)
    tent = "".join(f"<path d='M{-45 + i * 22} 10 q{12 * math.sin(t * 2 + i)} 50 0 100 q{-12 * math.sin(t * 2 + i)} 50 0 100' fill='none' stroke='{cuerpo}' stroke-width='6' stroke-linecap='round'/>" for i in range(5))
    return (f"<g transform='translate({x:.0f},{y + 14 * math.sin(t * 1.5 + x):.0f}) scale({s:.2f},{s * b:.2f})'>"
            f"<circle r='120' fill='{col}' opacity='{0.18 * brillo:.2f}'/>{tent}"
            f"<path d='M-70 10 Q-70 -80 0 -80 Q70 -80 70 10 Q35 0 0 12 Q-35 0 -70 10 Z' fill='{cuerpo}' fill-opacity='0.85' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-40 -20 Q0 -60 40 -20' fill='none' stroke='#fff' stroke-width='6' stroke-linecap='round' opacity='0.5'/></g>")


def oscuro_abismo(t, p=0.9, velo=0.3, idg="ab"):
    return agua(p, t, rayos=False, idg=idg) + f"<rect width='{W}' height='{H}' fill='#000' opacity='{velo:.2f}'/>"


# ================= capítulo 0: gancho =================
def sifonoforo(t, cx, cy, escala=1.0, k_recto=0.0, rot=0.0, aparece=1.0, ola=0.0, x0=210, largo=1500, yr=470, brillo=0.0):
    """Sifonóforo gigante: tallo finísimo con cientos de zooides y cortina de tentáculos.
    En espiral (k_recto=0) o estirado en línea (k_recto=1)."""
    if aparece <= 0:
        return ""
    N = 150
    pts = []
    for i in range(N + 1):
        u = i / N
        th = 4.2 * math.pi * u + rot
        r = (50 + 340 * u) * escala
        xs, ys = cx + r * math.cos(th), cy + 0.42 * r * math.sin(th)
        xl, yl = x0 + largo * (1 - u), yr + 12 * math.sin(u * 14 + t * 1.5)
        pts.append((lerp(xs, xl, k_recto), lerp(ys, yl, k_recto)))
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    s = [f"<g opacity='{aparece:.2f}'>"]
    # cortina de tentáculos
    for i in range(0, N, 3):
        a, b = pts[i]
        lt = (55 + 40 * math.sin(i * 1.7)) * (0.7 + 0.3 * escala)
        sw = 14 * math.sin(t * 1.6 + i * 0.4)
        s.append(f"<path d='M{a:.0f} {b:.0f} q{sw:.0f} {lt * 0.5:.0f} {sw * 0.4:.0f} {lt:.0f}' fill='none' stroke='#ffd9c0' stroke-width='2.5' opacity='0.55'/>")
    s.append(f"<path d='{d}' fill='none' stroke='#ffb38a' stroke-width='20' stroke-linecap='round' stroke-linejoin='round' opacity='0.25'/>")
    s.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='11' stroke-linecap='round' stroke-linejoin='round'/>")
    s.append(f"<path d='{d}' fill='none' stroke='#ffcaa8' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
    # zooides (bolitas de colores), con una ola de brillo que recorre la colonia
    for i in range(2, N, 2):
        a, b = pts[i]
        fl = clamp(1 - abs(((i / N) - ola) * 9)) if ola > 0 else 0
        col = ["#ff7a4a", "#ffe1c8", "#ff9e6a"][i % 3]
        r = 6 + 2 * (i % 3) + 5 * fl
        if fl > 0:
            s.append(f"<circle cx='{a:.0f}' cy='{b:.0f}' r='{r * 3:.0f}' fill='#fff2a8' opacity='{0.45 * fl:.2f}'/>")
        s.append(f"<circle cx='{a:.0f}' cy='{b:.0f}' r='{r:.1f}' fill='{mix(col, '#fff6b0', fl)}' stroke='{INK}' stroke-width='2.5'/>")
    # cabeza (campanas natatorias) en el extremo exterior
    a, b = pts[-1]
    for j in range(4):
        dx, dy = -10 + j * 12 * (1 - k_recto) - j * 18 * k_recto, -8 + (j % 2) * 16
        s.append(f"<ellipse cx='{a + dx:.0f}' cy='{b + dy:.0f}' rx='17' ry='13' fill='#ffe9dc' fill-opacity='0.8' stroke='{INK}' stroke-width='4'/>")
    if brillo > 0:
        s.append(f"<ellipse cx='{cx:.0f}' cy='{cy:.0f}' rx='{420 * escala:.0f}' ry='{190 * escala:.0f}' fill='#ffd8b0' opacity='{0.16 * brillo:.2f}'/>")
    s.append("</g>")
    return "".join(s)


def esc_intro(t, dur, m):
    cambio = seg(t, m[1] - 0.5, m[1] + 0.3)
    s = []
    s.append("<defs><linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#5fc8ff'/>"
             "<stop offset='1' stop-color='#d8f6ff'/></linearGradient>"
             "<linearGradient id='mar' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2a9fd8'/>"
             "<stop offset='1' stop-color='#0b5a9a'/></linearGradient>"
             "<radialGradient id='sol'><stop offset='0' stop-color='#fff8c8'/><stop offset='1' stop-color='#ffd85a' stop-opacity='0'/></radialGradient></defs>")
    s.append(f"<rect width='{W}' height='{H}' fill='url(#cielo)'/>")
    s.append("<circle cx='1300' cy='250' r='190' fill='url(#sol)'/>")
    s.append(f"<circle cx='1300' cy='250' r='78' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (cx, cy, sc) in enumerate([(300, 210, 1.2), (900, 160, 0.9), (1650, 330, 0.8)]):
        dx = t * 16 * (1 + i * 0.3)
        s.append(f"<g transform='translate({(cx + dx) % 2300 - 300:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # chorro de una ballena a lo lejos
    bx = 1620 - t * 8
    sopla = max(0.0, math.sin(t * 1.3))
    s.append(f"<path d='M{bx - 110:.0f} 548 Q{bx - 60:.0f} 512 {bx + 40:.0f} 520 Q{bx + 90:.0f} 530 {bx + 110:.0f} 548 Z' fill='#4f6f92' stroke='{INK}' stroke-width='6'/>")
    if sopla > 0.05:
        for j in range(5):
            s.append(f"<circle cx='{bx - 30 + (j - 2) * 14 * sopla:.0f}' cy='{515 - 70 * sopla + abs(j - 2) * 12:.0f}' r='{10 + 8 * sopla:.0f}' fill='#ffffff' opacity='{0.8 * sopla:.2f}'/>")
    entra = seg(t, m[1] - 0.4, m[1] + 2.4)
    baja = seg(t, m[2] + 1.9, dur + 0.4)
    x = lerp(-300, 820, entra) + lerp(0, 140, baja)
    y = 520 + 10 * math.sin(t * 2.2) + lerp(0, 560, baja)
    ang = 5 * math.sin(t * 1.8) + lerp(0, 18, baja)
    s.append(submarino(x, y, 0.95, t, ang=ang, guino=(m[2] + 0.2 < t < m[2] + 0.6)))
    ola = "".join(f"Q{60 + i * 120:.0f} {540 + 14 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 545 " for i in range(17))
    s.append(f"<path d='M0 545 {ola} L1920 1080 L0 1080 Z' fill='url(#mar)' fill-opacity='0.9' stroke='{INK}' stroke-width='{LW}'/>")
    # siluetas de gigantes bajo el agua
    s.append(f"<g opacity='0.35'>{ballena(1350 - t * 25, 860, 0.5, t, color='#0a3a66', vientre='#0a3a66')}</g>")
    for i in range(8):
        sx = (i * 260 + t * 40) % 2000 - 40
        s.append(f"<path d='M{sx:.0f} {640 + i * 45 % 260:.0f} q30 -12 60 0' fill='none' stroke='#d8fbff' stroke-width='6' stroke-linecap='round' opacity='0.7'/>")
    if baja > 0:
        s.append(burbujas(t, x - 100, y + 40, 10, 380, 1.3))
    dia = "".join(s)
    if cambio >= 1:
        return dia
    # gancho: la espiral gigante en la oscuridad, desde el fotograma 0
    k = seg(t, 0, 1.2)
    noche = (oscuro_abismo(t, 0.9, 0.25, "ab0")
             + f"<g opacity='0.5'>{ballena(1500 - t * 40, 330, 0.55, t, color='#0c2e52', vientre='#0c2e52')}</g>"
             + sifonoforo(t, 1150, 580, 1.0 + 0.12 * k, 0, t * 0.35, 0.5 + 0.5 * k, ola=(t * 0.25) % 1, brillo=1)
             + submarino(300 + 20 * math.sin(t * 0.7), 520, 0.55, t, luz=0.9, ojos=1.15))
    if cambio <= 0:
        return noche
    return dia + f"<g opacity='{1 - cambio:.2f}'>{noche}</g>"


# ================= capítulo 1: pez luna =================
def pez_luna(x, y, s, t, dirx=-1, boca=0.0, op=1.0):
    """Pez luna (Mola): disco plateado, aleta dorsal y anal muy altas, timón festoneado
    en lugar de cola, boca pequeña y redonda, bulto en la frente."""
    a = 16 * math.sin(t * 2.2)
    parp = 0.15 if (t % 4.3) < 0.14 else 1
    body = "#a9b6c2"; vientre = "#dfe6ec"; aleta = "#8797a6"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * -dirx:.3f},{s:.3f})' opacity='{op:.2f}'>"]
    # aletas dorsal y anal (se baten a la vez, como remos)
    g.append(f"<g transform='rotate({a:.1f} -90 -170)'><path d='M-20 -175 Q-40 -330 -120 -440 Q-175 -330 -165 -160 Z' fill='{aleta}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    g.append(f"<g transform='rotate({-a:.1f} -90 170)'><path d='M-20 175 Q-40 330 -120 440 Q-175 330 -165 160 Z' fill='{aleta}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    # timón (clavus) festoneado
    fest = "".join(f"Q{-262 - 10 * math.sin(t * 3 + j):.0f} {-150 + j * 50 + 25} -215 {-150 + (j + 1) * 50}" for j in range(6))
    g.append(f"<path d='M-200 -150 {fest} L-190 150 Z' fill='{aleta}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<path d='M-205 -150 Q-120 -215 40 -210 Q190 -200 235 -90 Q262 0 235 90 Q190 200 40 210 Q-120 215 -205 150 Z' fill='{body}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-190 110 Q0 190 220 80 Q190 190 40 205 Q-120 212 -195 140 Z' fill='{vientre}'/>")
    g.append(f"<path d='M-205 -150 Q-120 -215 40 -210 Q190 -200 235 -90 Q262 0 235 90 Q190 200 40 210 Q-120 215 -205 150 Z' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # bulto de la frente
    g.append(f"<path d='M150 -170 Q215 -175 238 -95 Q205 -120 160 -128 Z' fill='#b8c4ce' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for px, py, r in ((-90, -60, 16), (-30, 40, 12), (40, -110, 14), (-120, 50, 10), (80, 90, 11)):
        g.append(f"<circle cx='{px}' cy='{py}' r='{r}' fill='#93a2b0' opacity='0.6'/>")
    # aleta pectoral, ojo y boca
    g.append(f"<path d='M70 10 Q20 {-40 + 10 * math.sin(t * 4):.0f} -10 0 Q20 {40 + 10 * math.sin(t * 4):.0f} 70 10 Z' fill='{aleta}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<g transform='translate(165,-35) scale(1,{parp})'><circle r='26' fill='#fff' stroke='{INK}' stroke-width='6'/><circle cx='6' r='13' fill='{INK}'/><circle cx='1' cy='-5' r='5' fill='#fff'/></g>")
    g.append(f"<ellipse cx='252' cy='30' rx='{10 + 8 * boca:.0f}' ry='{12 + 10 * boca:.0f}' fill='#5a3040' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    return "".join(g)


def todoterreno(cx, cy, s, op):
    """Todoterreno grande (solo para comparar el peso), de color claro, sin marca."""
    if op <= 0:
        return ""
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<circle r='185' fill='#ffffff' fill-opacity='0.25' stroke='#ffffff' stroke-width='7'/>"
            f"<rect x='-120' y='-128' width='190' height='14' rx='6' fill='#6a6f78' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-160 44 L-160 -30 Q-158 -50 -140 -52 L-130 -52 L-120 -112 L100 -112 Q116 -112 122 -98 L142 -52 Q166 -48 166 -24 L166 44 Z' fill='#ffd23f' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
            f"<path d='M-108 -100 L-40 -100 L-40 -56 L-116 -56 Z M-26 -100 L40 -100 L40 -56 L-26 -56 Z M54 -100 L98 -100 Q106 -100 110 -90 L124 -56 L54 -56 Z' fill='#bfe9ff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<line x1='-160' y1='6' x2='166' y2='6' stroke='#e0a820' stroke-width='6'/>"
            f"<circle cx='-92' cy='46' r='40' fill='#3a3a44' stroke='{INK}' stroke-width='7'/><circle cx='-92' cy='46' r='15' fill='#c9ced6'/>"
            f"<circle cx='100' cy='46' r='40' fill='#3a3a44' stroke='{INK}' stroke-width='7'/><circle cx='100' cy='46' r='15' fill='#c9ced6'/>"
            f"<rect x='148' y='-30' width='20' height='16' rx='4' fill='#fff6a8' stroke='{INK}' stroke-width='4'/></g>")


def esc_luna(t, dur, m):
    p = lerp(0.18, 0.32, seg(t, 0, dur))
    s = [agua(p, t, idg="a1")]
    s.append(banco(t, 260, 1, 6, "#8fd3ff", 70, 0.3, 0.28))
    llega = seg(t, 0.3, m[1] + 0.6)
    lx = lerp(2250, 1350, llega) + 20 * math.sin(t * 0.6)
    ly = 600 + 22 * math.sin(t * 0.9)
    escf = lerp(0.35, 0.78, llega)
    # medusas (frase 5): la de delante se la come
    if t > m[5] - 0.6:
        k = seg(t, m[5] - 0.6, m[5] + 1.6)
        come = seg(t, m[5] + 1.8, m[5] + 2.4)
        s.append(medusa(lerp(1950, 1560, k), 330, 0.5, t, 1.0, "#c8a8ff"))
        s.append(medusa(lerp(2100, 1700, k), 760, 0.45, t + 1, 1.0))
        if come < 1:
            jx = lerp(1700, 1000, k); jy = lerp(460, ly + 20, k)
            s.append(f"<g opacity='{1 - come:.2f}'>{medusa(jx, jy, 0.5 * (1 - 0.7 * come), t, 1.0)}</g>")
        lx -= 90 * seg(t, m[5] + 0.8, m[5] + 1.8)
        s.append(destellos(1000, ly + 20, seg(t, m[5] + 2.0, m[5] + 3.4), 10, 160))
    boca = seg(t, m[5] + 1.4, m[5] + 1.8) * (1 - seg(t, m[5] + 2.0, m[5] + 2.4))
    s.append(pez_luna(lx, ly, escf, t, -1, boca))
    # el gran momento: el peso (frase 3) y el todoterreno (frase 4)
    s.append(destellos(lx, ly, seg(t, m[3] + 0.3, m[3] + 1.8), 14, 420))
    s.append(todoterreno(560, 520, 0.9 * (0.6 + 0.4 * ease(seg(t, m[4], m[4] + 0.6))),
                         seg(t, m[4], m[4] + 0.5) * (1 - seg(t, m[5] - 0.5, m[5]))))
    sx = lerp(420, 300, seg(t, m[4] - 0.4, m[4] + 0.6)) + lerp(0, 120, seg(t, m[5] - 0.3, m[5] + 0.8))
    sy = lerp(600, 780, seg(t, m[4] - 0.4, m[4] + 0.6)) - lerp(0, 200, seg(t, m[5] - 0.3, m[5] + 0.8))
    s.append(submarino(sx, sy + 12 * math.sin(t * 1.3), 0.62, t, ojos=1.0 + 0.2 * seg(t, m[1] - 0.3, m[1] + 0.3) * (1 - seg(t, m[2], m[2] + 0.5))))
    s.append(burbujas(t, sx - 150, sy, 5, 240, 0.7))
    return "".join(s)


# ================= capítulo 2: bosque de kelp =================
def kelp(x, base, alto, t, fase=0.0, col="#b58a2a"):
    """Kelp gigante: tallo ondulante con hojas alargadas y una bolita de aire en la base de cada hoja."""
    n = max(3, int(alto / 40))
    pts = []
    for k in range(n + 1):
        u = k / n
        pts.append((x + 30 * math.sin(t * 0.9 + u * 3.2 + fase) * u, base - alto * u))
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    hoja = mix(col, "#6a8a1a", 0.35)
    s = [f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round' stroke-linejoin='round'/>",
         f"<path d='{d}' fill='none' stroke='{col}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/>"]
    for k in range(1, n + 1, 1):
        a, b = pts[k]
        lado = 1 if k % 2 else -1
        sw = 10 * math.sin(t * 1.5 + k + fase)
        s.append(f"<path d='M{a:.0f} {b:.0f} q{lado * 40:.0f} {-30 + sw:.0f} {lado * 95:.0f} {-10 + sw:.0f} q{-lado * 45:.0f} {22:.0f} {-lado * 95:.0f} {10 - sw:.0f} Z' "
                 f"fill='{hoja}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
        s.append(f"<circle cx='{a + lado * 10:.0f}' cy='{b - 4:.0f}' r='8' fill='#e0b84a' stroke='{INK}' stroke-width='4'/>")
    return "".join(s)


def garibaldi(x, y, s, t, dirx=1):
    return pez(x, y, s, t, "#ff7a1a", "#e0561a", dirx=dirx)


def esc_kelp(t, dur, m):
    s = [agua(0.06, t, idg="a2")]
    # rocas del fondo
    s.append(f"<path d='M0 905 Q160 850 330 880 Q470 840 640 885 Q820 850 980 890 Q1160 845 1340 885 Q1520 850 1700 880 Q1820 860 1920 890 L1920 1080 L0 1080 Z' fill='#6b6478' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 990 Q400 960 800 985 T1920 980 L1920 1080 L0 1080 Z' fill='#554f61'/>")
    crece = seg(t, m[3] + 0.2, m[3] + 3.2)
    # bosque de fondo (más pálido) y de delante
    s.append("<g opacity='0.45'>" + "".join(kelp(x, 900, 1000, t, f, "#8a7a3a") for x, f in ((120, 0), (420, 1.1), (760, 2.0), (1500, 0.6), (1820, 1.7))) + "</g>")
    for x, f, a in ((260, 0.4, 950), (620, 1.6, 1000), (1700, 2.4, 980)):
        s.append(kelp(x, 900, a, t, f))
    # kelp protagonista que crece a toda velocidad
    alto = lerp(380, 820, crece)
    s.append(kelp(1240, 900, alto, t, 0.9, "#c79a2a"))
    if t > m[3] - 0.2:
        op = seg(t, m[3] - 0.2, m[3] + 0.3) * (1 - seg(t, m[5] - 0.3, m[5] + 0.3))
        # regla que mide lo que crece y un sol que da una vuelta (un día)
        s.append(f"<g opacity='{op:.2f}'><rect x='1330' y='{900 - alto:.0f}' width='40' height='{alto:.0f}' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>"
                 + "".join(f"<line x1='1330' y1='{900 - k * 40}' x2='{1350 if k % 2 else 1362}' y2='{900 - k * 40}' stroke='{INK}' stroke-width='4'/>" for k in range(1, int(alto / 40) + 1))
                 + f"<path d='M1300 {900 - alto:.0f} l-30 -14 l0 28 Z' fill='#e8382f' stroke='{INK}' stroke-width='4'/></g>")
        ang = 360 * crece
        s.append(f"<g opacity='{op:.2f}' transform='translate(1560,560)'>"
                 f"<circle r='80' fill='#0b3a6e' fill-opacity='0.35' stroke='#fff' stroke-width='6'/>"
                 f"<g transform='rotate({ang:.0f})'><circle cx='0' cy='-52' r='20' fill='#ffe066' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='0' cy='52' r='16' fill='#f2f0e0' stroke='{INK}' stroke-width='5'/></g></g>")
        s.append(destellos(1240, 900 - alto, seg(t, m[3] + 2.8, m[3] + 4.2), 10, 160))
    # edificio fantasma para comparar (frase 2)
    ed = seg(t, m[2] - 0.2, m[2] + 0.5) * (1 - seg(t, m[3] - 0.4, m[3] + 0.1))
    if ed > 0:
        s.append(f"<g opacity='{0.75 * ed:.2f}'><rect x='900' y='330' width='200' height='570' fill='#ffffff' fill-opacity='0.35' stroke='#fff' stroke-width='6'/>"
                 + "".join(f"<rect x='{920 + c * 60}' y='{350 + r * 37}' width='38' height='22' fill='#fff' opacity='0.6'/>" for r in range(15) for c in range(3)) + "</g>")
    s.append(garibaldi((t * 80) % 2300 - 200, 700 + 30 * math.sin(t), 0.45, t))
    s.append(garibaldi(1900 - (t * 60 + 900) % 2300, 420 + 30 * math.sin(t * 1.3), 0.38, t, -1))
    s.append(banco(t, 240, -1, 6, "#c9f0ff", 80, 0.2, 0.25))
    sx = lerp(-200, 470, seg(t, 0, 2.5)) + lerp(0, 60, seg(t, m[5], dur))
    sy = lerp(350, 560, seg(t, 0, 2.5)) + 14 * math.sin(t * 1.1) + lerp(0, 300, seg(t, m[5], dur))
    s.append(submarino(sx, sy, 0.62, t, ang=lerp(0, 18, seg(t, m[5], dur)), ojos=1.0 + 0.2 * seg(t, m[3] + 0.5, m[3] + 1.0)))
    s.append(burbujas(t, sx - 150, sy, 5, 260, 0.7))
    return "".join(s)


# ================= capítulo 3: cangrejo araña japonés =================
def cangrejo(cx, cy, s, t, rev=1.0, ext=1.0, brazos=0.0, op=1.0):
    """Cangrejo araña japonés: caparazón en forma de pera naranja con motas claras y esponjas,
    8 patas larguísimas articuladas y 2 brazos con pinzas. rev: cuántas patas se ven (0-1)."""
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    col = "#e86a2a"; claro = "#ffd2a8"
    patas = []
    for lado in (-1, 1):
        for i in range(4):
            paso = 8 * math.sin(t * 2 + i * 1.3 + (lado > 0) * 1.5)
            ax, ay = lado * (40 + i * 8), 10 + i * 18
            kx, ky = lado * (170 + i * 75) * ext, -150 + i * 35 + paso
            fx, fy = lado * (290 + i * 95) * ext + paso, 190
            patas.append((i * 2 + (lado > 0), [(ax, ay), (kx, ky), (fx, fy)]))
    patas.sort()
    n_vis = rev * 8
    for idx, (orden, (a, k, f)) in enumerate(patas):
        vis = clamp(n_vis - idx)
        if vis <= 0:
            continue
        fx, fy = lerp(k[0], f[0], vis), lerp(k[1], f[1], vis)
        d = f"M{a[0]:.0f} {a[1]:.0f} L{k[0]:.0f} {k[1]:.0f} L{fx:.0f} {fy:.0f}"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round' stroke-linejoin='round'/>"
                 f"<path d='{d}' fill='none' stroke='{col}' stroke-width='15' stroke-linecap='round' stroke-linejoin='round'/>"
                 f"<circle cx='{k[0]:.0f}' cy='{k[1]:.0f}' r='9' fill='{claro}' stroke='{INK}' stroke-width='4'/>"
                 f"<circle cx='{lerp(k[0], fx, 0.5):.0f}' cy='{lerp(k[1], fy, 0.5):.0f}' r='6' fill='{claro}'/>")
    # brazos con pinzas: de recogidos a abiertos del todo (brazos=1)
    if rev > 0.5:
        for lado in (-1, 1):
            kx, ky = lado * lerp(150, 330, brazos), lerp(-190, -230, brazos)
            tx, ty = lado * lerp(300, 690, brazos) * ext, lerp(-40, -200, brazos) + 6 * math.sin(t * 2.5 + lado)
            d = f"M{lado * 50} -30 L{kx:.0f} {ky:.0f} L{tx:.0f} {ty:.0f}"
            g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='28' stroke-linecap='round' stroke-linejoin='round'/>"
                     f"<path d='{d}' fill='none' stroke='{col}' stroke-width='17' stroke-linecap='round' stroke-linejoin='round'/>")
            ab = 10 + 8 * math.sin(t * 3 + lado)
            g.append(f"<g transform='translate({tx:.0f},{ty:.0f}) scale({lado},1)'>"
                     f"<path d='M-6 0 L34 {-ab:.0f} L40 {-ab + 6:.0f} L6 4 Z' fill='{claro}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                     f"<path d='M-6 0 L34 {ab:.0f} L40 {ab - 6:.0f} L6 -4 Z' fill='{claro}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    # caparazón
    bc = clamp((rev - 0.3) / 0.4)
    if bc > 0:
        parp = 0.15 if (t % 3.9) < 0.14 else 1
        g.append(f"<g opacity='{bc:.2f}'>"
                 f"<path d='M0 -120 Q70 -118 88 -40 Q100 40 50 80 Q0 100 -50 80 Q-100 40 -88 -40 Q-70 -118 0 -120 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 + "".join(f"<circle cx='{px}' cy='{py}' r='{r}' fill='{claro}' opacity='0.85'/>" for px, py, r in ((-40, -30, 9), (35, -50, 8), (10, 20, 10), (-20, 50, 7), (50, 20, 7)))
                 # esponjas amarillas y moradas de disfraz
                 + f"<path d='M-60 -70 q-10 -40 20 -44 q20 -20 38 4 q10 30 -10 40 q-30 14 -48 0 Z' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='-36' cy='-86' r='6' fill='#c9a020'/><circle cx='-20' cy='-74' r='5' fill='#c9a020'/>"
                 f"<path d='M28 -10 q-6 -34 22 -34 q28 4 24 30 q-4 24 -26 22 q-18 0 -20 -18 Z' fill='#b05ae0' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='50' cy='-20' r='6' fill='#7a3aa0'/>"
                 # ojos en pedúnculos
                 f"<path d='M-18 -118 L-24 -150 M18 -118 L24 -150' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
                 f"<g transform='translate(-24,-156) scale(1,{parp})'><circle r='13' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='2' cy='1' r='6' fill='{INK}'/></g>"
                 f"<g transform='translate(24,-156) scale(1,{parp})'><circle r='13' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='-2' cy='1' r='6' fill='{INK}'/></g>"
                 f"</g>")
    g.append("</g>")
    return "".join(g)


def esc_cangrejo(t, dur, m):
    s = [oscuro_abismo(t, 0.72, 0.15, "a3")]
    s.append(f"<path d='M0 880 Q260 850 520 872 T1040 866 T1560 878 T1920 862 L1920 1080 L0 1080 Z' fill='#3e3a4e' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M0 960 Q320 940 640 958 T1280 950 T1920 962 L1920 1080 L0 1080 Z' fill='#312d3e'/>")
    for x, r in ((180, 40), (1780, 55), (1480, 30), (420, 26)):
        s.append(f"<ellipse cx='{x}' cy='872' rx='{r * 1.6:.0f}' ry='{r:.0f}' fill='#4e4860' stroke='{INK}' stroke-width='6'/>")
    luz = seg(t, m[0] + 1.5, m[0] + 2.5)
    s.append(f"<rect width='{W}' height='{H}' fill='#000' opacity='{0.35 * (1 - luz):.2f}'/>")
    rev = seg(t, m[1] - 0.2, m[2] + 0.6)
    brazos = seg(t, m[3] + 0.2, m[3] + 1.6)
    abraza = seg(t, m[4] + 0.2, m[4] + 1.2) * (1 - seg(t, m[5] - 0.2, m[5] + 0.6))
    ccx = 1100 + 15 * math.sin(t * 0.7)
    s.append(cangrejo(ccx, 690, 0.95, t, rev, 1.0 + 0.04 * brazos, clamp(brazos - 0.4 * abraza)))
    if brazos > 0:
        op = brazos * (1 - seg(t, m[4] - 0.3, m[4] + 0.2))
        y = 690 + 0.95 * (-200)
        x1, x2 = ccx - 0.95 * 690 * 1.04, ccx + 0.95 * 690 * 1.04
        s.append(f"<g opacity='{op:.2f}'><line x1='{x1 + 30:.0f}' y1='{y - 60:.0f}' x2='{x2 - 30:.0f}' y2='{y - 60:.0f}' stroke='#fff6a8' stroke-width='8' stroke-dasharray='26 16'/>"
                 f"<path d='M{x1:.0f} {y - 60:.0f} l40 -22 l0 44 Z M{x2:.0f} {y - 60:.0f} l-40 -22 l0 44 Z' fill='#fff6a8' stroke='{INK}' stroke-width='5'/></g>")
        s.append(destellos(x1, y, seg(t, m[3] + 1.2, m[3] + 2.6), 8, 110))
        s.append(destellos(x2, y, seg(t, m[3] + 1.2, m[3] + 2.6), 8, 110))
    sx = lerp(330, 900, abraza) + 0 * t
    sy = lerp(470, 500, abraza) + 10 * math.sin(t * 1.2)
    s.append(submarino(sx, sy, lerp(0.55, 0.5, abraza), t, luz=0.75 * luz, ojos=1.0 + 0.2 * seg(t, m[1], m[1] + 0.4)))
    s.append(burbujas(t, sx - 140, sy, 5, 220, 0.6))
    if abraza > 0.5:
        for i in range(3):
            k = ((t - m[4]) * 0.6 + i / 3) % 1
            s.append(f"<path transform='translate({sx + 60 * math.sin(i * 2 + t):.0f},{sy - 120 - k * 200:.0f}) scale(1.3)' d='M0 18 C-30 -6 -22 -30 0 -16 C22 -30 30 -6 0 18 Z' fill='#ff5a8a' stroke='{INK}' stroke-width='5' opacity='{abraza * (1 - k):.2f}'/>")
    return "".join(s)


# ================= capítulo 4: ballena azul =================
def ballena(x, y, s, t, boca=0.0, color="#6f8fb0", vientre="#a9c0d6", op=1.0):
    """Ballena azul de perfil mirando a la izquierda: cuerpo largo y esbelto, cabeza ancha y plana,
    surcos en la garganta, aleta dorsal pequeña cerca de la cola y aleta caudal."""
    parp = 0.15 if (t % 4.7) < 0.15 else 1
    c = 10 * math.sin(t * 1.2)
    bb = 160 * boca
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    # aleta caudal
    g.append(f"<g transform='rotate({c:.1f} 640 0)'><path d='M600 -6 Q700 -90 800 -120 Q770 -40 700 0 Q770 40 800 120 Q700 90 600 6 Z' fill='{color}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    # aleta pectoral lejana
    g.append(f"<path d='M-230 60 Q-180 150 -60 190 Q-140 120 -170 60 Z' fill='{mix(color, '#000000', 0.2)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cuerpo (la garganta se hincha al tragar)
    cuerpo = (f"M-700 -8 Q-640 -80 -420 -100 L300 -72 Q500 -50 640 -10 L640 10 Q500 46 300 62 "
              f"L-150 {100 + bb * 0.2:.0f} Q-380 {118 + bb:.0f} -600 {70 + bb:.0f} Q-690 {40 + bb * 0.5:.0f} -700 14 Z")
    g.append(f"<path d='{cuerpo}' fill='{color}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # garganta clara con surcos
    g.append(f"<path d='M-680 {20 + bb * 0.3:.0f} L-420 {36 + bb * 0.2:.0f} L-150 {60:.0f} L-150 {100 + bb * 0.2:.0f} Q-380 {118 + bb:.0f} -600 {70 + bb:.0f} Q-680 {44 + bb * 0.5:.0f} -680 {20 + bb * 0.3:.0f} Z' fill='{vientre}'/>")
    for k in range(5):
        yy = 52 + k * 13
        g.append(f"<path d='M{-640 + k * 20} {yy - 20 + bb * (0.4 + k * 0.14):.0f} Q-400 {yy + bb * (0.55 + k * 0.1):.0f} -170 {yy + 14:.0f}' fill='none' stroke='{mix(vientre, '#000000', 0.25)}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<path d='{cuerpo}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # boca abierta (cuña oscura) y línea de la boca
    if boca > 0.02:
        g.append(f"<path d='M-700 8 L-420 30 L-680 {20 + bb * 0.5:.0f} Z' fill='#3a1a2a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        for k in range(9):   # barbas (láminas), no dientes
            u = k / 9
            xa, ya = lerp(-690, -440, u), lerp(9, 28, u)
            g.append(f"<line x1='{xa:.0f}' y1='{ya:.0f}' x2='{xa - 4:.0f}' y2='{ya + bb * 0.22 * (1 - u) + 6:.0f}' stroke='#2a1a14' stroke-width='5' opacity='0.8'/>")
    g.append(f"<path d='M-700 8 Q-560 20 -420 30' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # manchas, dorsal y ojo
    for px, py, r in ((-250, -60, 14), (-60, -40, 10), (120, -50, 12), (320, -30, 9), (-380, -70, 8), (40, 10, 9), (220, 20, 11)):
        g.append(f"<ellipse cx='{px}' cy='{py}' rx='{r * 1.6:.0f}' ry='{r}' fill='{mix(color, '#ffffff', 0.3)}' opacity='0.6'/>")
    g.append(f"<path d='M400 -64 Q440 -110 470 -118 Q460 -80 480 -58 Z' fill='{color}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-520 -92 q10 -10 20 0' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<g transform='translate(-400,8) scale(1,{parp})'><circle r='14' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='-3' r='7' fill='{INK}'/></g>")
    # aleta pectoral cercana
    g.append(f"<path d='M-250 70 Q-200 170 -70 230 Q-160 150 -180 74 Z' fill='{color}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' transform='rotate({6 * math.sin(t * 1.4):.1f} -220 70)'/>")
    g.append("</g>")
    return "".join(g)


def kril(t, comido_x=None, op=1.0, y0=300, y1=820):
    out = []
    for i, (u, v, sc, f) in enumerate(KRIL):
        x = (u * 2100 + t * 30 * sc + 20 * math.sin(t * 2 + f)) % 2100 - 90
        y = y0 + v * (y1 - y0) + 14 * math.sin(t * 1.7 + f)
        if comido_x is not None and x < comido_x:
            continue
        a = 30 * math.sin(t * 5 + f)
        out.append(f"<path transform='translate({x:.0f},{y:.0f}) rotate({a:.0f}) scale({sc:.2f})' d='M-12 0 Q0 -10 12 -2 Q4 4 -12 0 Z' "
                   f"fill='#ff8aa0' stroke='#b03a5a' stroke-width='2' opacity='{op:.2f}'/>")
    return "".join(out)


def esc_ballena(t, dur, m):
    s = [agua(0.22, t, idg="a4")]
    llega = seg(t, m[2] - 0.6, m[3] + 1.5)
    boca = seg(t, m[4] + 0.2, m[4] + 0.9) * (1 - seg(t, m[4] + 2.2, m[4] + 2.9))
    bx = lerp(2600, 1060, llega) - lerp(0, 260, seg(t, m[4], m[5] + 2)) - lerp(0, 600, seg(t, m[6], dur))
    by = 560 + 18 * math.sin(t * 0.7)
    comido = None
    if t > m[4] + 0.5:
        comido = bx - 0.95 * 700 + lerp(-300, 900, seg(t, m[4] + 0.5, m[4] + 2.2))
        comido = min(comido, bx + 400)
    s.append(kril(t, comido if t < m[5] + 2.5 else None, seg(t, m[0], m[0] + 1.5) * (1 if t < m[5] + 2.5 else 0.5)))
    s.append(ballena(bx, by, 0.95, t, boca))
    s.append(destellos(bx - 520, by - 60, seg(t, m[4] + 1.0, m[4] + 2.4), 12, 300, "#ffc0cc"))
    # Burbu, diminuto a su lado, para ver el tamaño
    sx = lerp(430, 360, llega) + 20 * math.sin(t * 0.8)
    sy = lerp(520, 250, llega) + 10 * math.sin(t * 1.3)
    s.append(submarino(sx, sy, lerp(0.6, 0.32, llega), t, ojos=1.0 + 0.25 * seg(t, m[2] + 0.2, m[2] + 0.6)))
    s.append(burbujas(t, sx - 90, sy, 4, 180, 0.5))
    if t > m[5]:
        k = seg(t, m[5] + 0.4, m[5] + 1.2) * (1 - seg(t, m[6] - 0.4, m[6]))
        s.append(destellos(bx - 300, by - 40, seg(t, m[5] + 0.4, m[5] + 2.0), 14, 480, "#ffb3c8"))
        s.append(f"<g opacity='{k:.2f}'>" + kril(t * 2, None, 1.0, by - 140, by + 160).replace("#ff8aa0", "#ffc0cc") + "</g>" if k > 0 else "")
    return "".join(s)


# ================= capítulo 5: sifonóforo gigante =================
def esc_sifono(t, dur, m):
    s = [oscuro_abismo(t, 0.92, 0.3, "a5")]
    ap = seg(t, m[1] - 0.2, m[1] + 1.8)
    recto = seg(t, m[3] - 0.2, m[3] + 2.2) * (1 - seg(t, m[5] - 0.3, m[5] + 1.6))
    comp = seg(t, m[3] + 1.0, m[3] + 2.0) * (1 - seg(t, m[5] - 0.6, m[5]))
    ola = ((t - m[4]) * 0.35) % 1 if m[4] - 0.2 < t < m[5] else 0.0
    # la ballena para comparar (33 m frente a 45 m)
    if comp > 0:
        L = 1500 * 33.5 / 45
        sc = L / 1500
        s.append(f"<g opacity='{comp:.2f}'>{ballena(210 + L / 2 - 50 * sc, 740, sc, t, color='#4a6a8c', vientre='#7f9ab4')}</g>")
        s.append(f"<g opacity='{comp:.2f}'><line x1='{210 + L:.0f}' y1='640' x2='{210 + L:.0f}' y2='840' stroke='#fff6a8' stroke-width='5' stroke-dasharray='14 10'/>"
                 f"<line x1='1710' y1='420' x2='1710' y2='840' stroke='#fff6a8' stroke-width='5' stroke-dasharray='14 10'/></g>")
    s.append(sifonoforo(t, 1150, 560, 1.0, recto, t * 0.25, ap, ola=ola, x0=210, largo=1500, yr=480, brillo=ap * (1 - recto)))
    if ola > 0:
        a, b = 210 + 1500 * (1 - ola), 480
        s.append(destellos(lerp(1150, a, recto), lerp(560, b, recto), (t * 1.3) % 1, 8, 90))
    # pececillo atrapado por los tentáculos (frase 5)
    if t > m[5] + 0.4:
        k = seg(t, m[5] + 0.6, m[5] + 2.6)
        fx, fy = lerp(1900, 1290, k), lerp(760, 640, k) + 6 * math.sin(t * 20) * k
        s.append(pez(fx, fy, 0.35, t, "#c8d8e8", dirx=-1))
        s.append(destellos(1290, 640, seg(t, m[5] + 2.6, m[5] + 3.8), 8, 80, "#ffd9c0"))
    sx = lerp(-150, 330, seg(t, 0, 2.5)) + lerp(0, 60, recto)
    sy = 440 + 10 * math.sin(t * 1.1) - lerp(0, 150, recto)
    s.append(submarino(sx, sy, lerp(0.55, 0.38, recto), t, luz=0.8, ojos=1.0 + 0.25 * seg(t, m[1] + 0.3, m[1] + 0.8)))
    s.append(burbujas(t, sx - 130, sy, 5, 200, 0.6))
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
    sube = seg(t, 0, 4)
    s = ["<defs><linearGradient id='atar' x1='0' y1='0' x2='0' y2='1'>"
         f"<stop offset='0' stop-color='{mix('#0b3a6e', '#ff8a6b', sube)}'/><stop offset='1' stop-color='{mix('#0d5a9c', '#ffe0a8', sube)}'/></linearGradient>"
         "<linearGradient id='mar2' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2aa7c0'/><stop offset='1' stop-color='#0b4d70'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#atar)'/>",
         f"<circle cx='760' cy='{lerp(900, 560, sube):.0f}' r='120' fill='#ffd166' stroke='{INK}' stroke-width='{LW}' opacity='{sube:.2f}'/>"]
    # isla con palmera a contraluz
    s.append(f"<path d='M40 608 Q120 540 260 545 Q360 550 420 608 Z' fill='#e8c486' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M220 560 Q205 480 240 410' fill='none' stroke='{INK}' stroke-width='24' stroke-linecap='round'/>"
             f"<path d='M220 560 Q205 480 240 410' fill='none' stroke='#a8743a' stroke-width='12' stroke-linecap='round'/>")
    for k, a in enumerate((-170, -130, -60, -20, 20)):
        r = math.radians(a + 6 * math.sin(t * 1.5 + k))
        ex, ey = 240 + 110 * math.cos(r), 410 + 110 * math.sin(r) + 36
        s.append(f"<path d='M240 410 Q{240 + 64 * math.cos(r):.0f} {410 + 64 * math.sin(r) - 28:.0f} {ex:.0f} {ey:.0f} Q{240 + 46 * math.cos(r):.0f} {410 + 46 * math.sin(r):.0f} 240 410 Z' "
                 f"fill='#3bb04a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    ola = "".join(f"Q{60 + i * 120:.0f} {600 + 12 * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} 605 " for i in range(17))
    sx = lerp(620, 560, seg(t, m[1] - 0.5, m[1] + 1.0)); sy = lerp(1000, 585, sube) + 10 * math.sin(t * 2)
    s.append(submarino(sx, sy, 0.8, t, ang=6 * math.sin(t * 1.6), guino=(m[3] + 0.4 < t < m[3] + 0.8)))
    s.append(f"<path d='M0 605 {ola} L1920 1080 L0 1080 Z' fill='url(#mar2)' fill-opacity='0.92' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(banco(t, 800, -1, 5, "#ffd23f", 60))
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
    {"titulo": "¿Un ser más largo que una ballena azul?", "escena": esc_intro, "susc": 2,
     "frases": ["¿Sabías que en el océano vive un ser más largo que una ballena azul… y que no es un solo animal?",
                "Hoy buscamos con Burbu a los gigantes del mar, ¡y el último te dejará con la boca abierta!",
                "Suscríbete para no perderte ningún viaje. ¡Vamos!"]},
    {"titulo": "1. El pez más pesado", "escena": esc_luna, "tarjeta": "CAPÍTULO 1 · EL PEZ MÁS PESADO",
     "frases": ["Empezamos a bajar por mar abierto, y algo enorme y redondo se acerca.",
                "Parece una cabeza gigante con aletas… ¡es un pez luna!",
                "Casi no tiene cola: nada moviendo una aleta arriba y otra abajo.",
                "En dos mil veintiuno apareció uno en las islas Azores que pesaba dos mil setecientos cuarenta y cuatro kilos.",
                "¡Tanto como un todoterreno grande! Es el pez óseo más pesado jamás medido.",
                "¿Y sabes qué come este gigante? Sobre todo… ¡medusas!"],
     "grandes": {3: "2.744 KG"}},
    {"titulo": "2. El bosque que crece sin parar", "escena": esc_kelp, "tarjeta": "CAPÍTULO 2 · UN BOSQUE BAJO EL MAR",
     "frases": ["Subimos hacia la luz, y entramos en un bosque… ¡debajo del mar!",
                "Estos árboles son algas: el kelp gigante, que puede medir casi cincuenta metros.",
                "¡Tan alto como un edificio de quince pisos!",
                "Y crece a toda velocidad: hasta sesenta centímetros en un solo día.",
                "Si creciera así una semana entera, ganaría más de cuatro metros.",
                "Pero más abajo, en la oscuridad, algo tiene unas patas larguísimas…"],
     "grandes": {3: "60 CM AL DÍA"}},
    {"titulo": "3. El cangrejo de patas gigantes", "escena": esc_cangrejo, "tarjeta": "CAPÍTULO 3 · PATAS DE GIGANTE",
     "frases": ["Bajamos al fondo, frente a las costas de Japón, y Burbu enciende su luz.",
                "Primero vemos una pata… luego otra… ¡y otra más!",
                "Es un cangrejo araña japonés, que se disfraza poniéndose esponjas encima.",
                "El más grande medido tenía tres metros y sesenta y nueve centímetros de punta a punta de las patas.",
                "¡Podría abrazar a nuestro submarino! Es el crustáceo marino más largo del mundo.",
                "Y algunos viven más de cincuenta años."],
     "grandes": {3: "3,69 M"}},
    {"titulo": "4. El gigante que come bichitos", "escena": esc_ballena, "tarjeta": "CAPÍTULO 4 · EL GRAN BOCADO",
     "frases": ["Salimos a mar abierto, y el agua se llena de bichitos rosas.",
                "Es kril: animalitos parecidos a gambas diminutas.",
                "Y de pronto, una sombra gigantesca… ¡una ballena azul!",
                "Mide hasta treinta y tres metros: es el animal más grande que vive hoy en la Tierra.",
                "Abre la boca y se traga una nube entera de kril de un solo bocado.",
                "Las más grandes pueden comer hasta seis toneladas de kril al día.",
                "Pero en la última parada nos espera algo todavía más largo que ella…"],
     "grandes": {3: "33 M", 5: "6 TONELADAS"}},
    {"titulo": "5. Más largo que una ballena azul", "escena": esc_sifono, "tarjeta": "CAPÍTULO 5 · EL SER MÁS LARGO",
     "frases": ["Bajamos a más de seiscientos metros, donde casi todo es oscuridad.",
                "Y a la luz de Burbu aparece una espiral enorme, como un ovni flotando.",
                "Es un sifonóforo gigante, descubierto en dos mil veinte en un cañón submarino de Australia.",
                "Medía unos cuarenta y cinco metros: ¡más largo que una ballena azul!",
                "Y no es un solo animal: son miles de pequeños clones unidos como los vagones de un tren, y cada uno tiene su trabajo.",
                "Con su cortina de tentáculos pica y atrapa pececillos y pequeños crustáceos."],
     "grandes": {3: "45 M", 4: "¡SON CLONES!"}, "extra": 1.0},
    {"titulo": "Suscríbete para más aventuras", "escena": esc_final,
     "frases": ["Y así termina nuestro viaje por los gigantes del mar.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ninguna aventura: cada día, una historia nueva llena de curiosidades.",
                "Cuéntanos en los comentarios qué gigante te ha sorprendido más.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.0},
]
