"""Episodio: "Viaje a la Luna" con Lunín, un pequeño módulo lunar con ojos (personaje original).

Datos (verificados el 18-12-2026):
- El polvo lunar huele a pólvora quemada: los astronautas del Apolo lo notaban dentro del módulo lunar,
  en el polvo pegado a los trajes, al quitarse el casco; según Harrison «Jack» Schmitt (Apolo 17) la primera
  impresión de todos fue la de «pólvora gastada». La causa no está clara (Smithsonian Magazine 27-08-2014
  «The Moon Smells Like Gunpowder»; Science News «Why does moondust smell like gunpowder?»).
- Golf en la Luna: el 6-02-1971 (Apolo 14) Alan Shepard enganchó una cabeza de hierro 6 al mango de una
  herramienta de recoger muestras y golpeó dos bolas con una sola mano por la rigidez del traje; dijo que
  volaban «millas y millas». En 2021 Andy Saunders analizó las imágenes: la mejor llegó a unas 40 yardas
  (unos 37 m) (Astronomy 15-02-2021; Astronomy «Feb. 6, 1971: Teeing off on the Moon»; USGA Museum 2021).
- Un día lunar completo dura unas 4 semanas terrestres (casi dos semanas de luz y otras tantas de noche).
  Sin atmósfera que guarde el calor, el suelo supera los 120 °C de día (123 °C según la ESA) y baja de los
  -130 °C de noche (hasta -173 °C) (ESA «Moon facts: Temperature» 2021; Space.com «What's the temperature on
  the Moon?»).
- La Luna «sonó como una campana»: tras dejar el sismógrafo del Apolo 12 (noviembre de 1969), la NASA
  estrelló a propósito la etapa de ascenso del módulo lunar contra la Luna; las vibraciones crecieron durante
  unos 8 minutos y tardaron alrededor de una hora en apagarse, mucho más que un temblor equivalente en la
  Tierra, que se apaga en minutos (Popular Science «Does the Moon sound like a bell?» 2016; NASA «Apollo 12:
  The Pinpoint Mission»).
- El lugar más frío medido del sistema solar: la sonda LRO (radiómetro Diviner) midió -248 °C en el cráter
  Hermite, cerca del polo norte lunar, y menos de -238 °C en cráteres del polo sur siempre en sombra: más
  frío que la superficie de Plutón (The Planetary Society «The coldest place in the solar system»;
  Space.com 2009, David Paige/UCLA). En 2018 se confirmó hielo de agua en esos cráteres de los polos
  (instrumento M3 de la NASA en Chandrayaan-1; NASA JPL «Ice confirmed at the Moon's poles» 20-08-2018).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-18-historia"
TITULO = "Viaje a la Luna"
VOZ = "em_santa"
VELOCIDAD = 0.96
MUSICA = 95

W, H = 1920, 1080
rng = np.random.default_rng(1812)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 760), rng.uniform(1.5, 4.2), rng.uniform(0, 6.3)) for _ in range(130)]
CRATERES = [(rng.uniform(0, W), rng.uniform(0.15, 1.0), rng.uniform(40, 120)) for _ in range(16)]
PIEDRAS = [(rng.uniform(0, W), rng.uniform(0.1, 1.0), rng.uniform(10, 26)) for _ in range(22)]
CHISPAS = [(rng.uniform(0, 6.28), rng.uniform(0.5, 1.0)) for _ in range(40)]

LUNA = "#c9c6bf"
LUNA2 = "#a8a49c"
ORO = "#f2b632"


# ================= piezas comunes =================
def zoom(cx, cy, z, contenido):
    return f"<g transform='translate({cx:.1f},{cy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})'>{contenido}</g>"


def espacio(t, id_="es", top="#05081c", bot="#1b2350", brillo=1.0):
    s = [f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs>",
         f"<rect x='-3000' y='-3000' width='8000' height='7000' fill='url(#{id_})'/>"]
    for x, y, r, f in ESTRELLAS:
        a = brillo * (0.55 + 0.45 * math.sin(t * 2.3 + f * 3))
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fffbe8' opacity='{a:.2f}'/>")
    return "".join(s)


def tierra(cx, cy, r, t, id_="ti"):
    """La Tierra: océano azul, continentes verdes inventados, nubes y halo."""
    g = t * 6
    cont = "".join(f"<path transform='translate({(dx + g) % 2.4 * r - 1.2 * r:.0f},{dy * r:.0f}) scale({r / 100:.3f})' "
                   f"d='M-40 -10 Q-30 -45 10 -40 Q45 -30 40 0 Q50 30 15 38 Q-10 50 -25 25 Q-55 15 -40 -10 Z' fill='#5bbf4a' stroke='{INK}' stroke-width='4'/>"
                   for dx, dy in ((0.2, -0.35), (1.1, 0.25), (1.8, -0.1)))
    nubes = "".join(f"<path d='M{cx - r * 0.7 + ((i * 0.55 * r + t * 9) % (1.6 * r)):.0f} {cy + (i - 1.5) * r * 0.42:.0f} q{r * 0.15:.0f} -{r * 0.08:.0f} {r * 0.32:.0f} 0' "
                    f"fill='none' stroke='#ffffff' stroke-width='{max(4, r * 0.07):.0f}' stroke-linecap='round' opacity='0.85'/>" for i in range(4))
    return (f"<defs><clipPath id='{id_}'><circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}'/></clipPath></defs>"
            f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r * 1.25:.0f}' fill='#7cc8ff' opacity='0.18'/>"
            f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}' fill='#2f86dd'/>"
            f"<g clip-path='url(#{id_})'><g transform='translate({cx:.0f},{cy:.0f})'>{cont}</g>{nubes}"
            f"<circle cx='{cx + r * 0.35:.0f}' cy='{cy + r * 0.3:.0f}' r='{r:.0f}' fill='#000' opacity='0.18'/></g>"
            f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")


def crater(x, y, rx, col=LUNA, prof=0.0):
    ry = rx * 0.32
    return (f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='{rx * 1.08:.0f}' ry='{ry * 1.2:.0f}' fill='{mix(col, '#ffffff', 0.25)}' stroke='{INK}' stroke-width='5'/>"
            f"<ellipse cx='{x:.0f}' cy='{y + ry * 0.12:.0f}' rx='{rx:.0f}' ry='{ry:.0f}' fill='{mix(mix(col, '#000000', 0.28), '#0b1030', prof)}'/>"
            f"<path d='M{x - rx * 0.9:.0f} {y:.0f} Q{x:.0f} {y + ry * 1.1:.0f} {x + rx * 0.9:.0f} {y:.0f}' fill='none' stroke='{mix(col, '#ffffff', 0.4)}' stroke-width='5' opacity='0.7'/>")


def suelo_lunar(y0, t, col=LUNA, col2=LUNA2, dx=0.0, n_crat=10):
    """Suelo gris de la Luna con horizonte ondulado, cráteres y piedras."""
    ola = "".join(f"Q{(i + 0.5) * 160:.0f} {y0 - 18 - 14 * math.sin(i * 1.7):.0f} {(i + 1) * 160:.0f} {y0 + 6 * math.sin(i * 2.3):.0f} " for i in range(12))
    s = [f"<path d='M0 {y0} {ola} L1920 1100 L0 1100 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M0 {y0 + 120} Q480 {y0 + 95} 960 {y0 + 125} T1920 {y0 + 115} L1920 1100 L0 1100 Z' fill='{col2}' opacity='0.45'/>"]
    for x, k, r in CRATERES[:n_crat]:
        yy = y0 + 30 + k * (1080 - y0 - 30)
        xx = (x + dx * (0.5 + k)) % 2200 - 140
        s.append(crater(xx, yy, r * (0.5 + 0.7 * k), col))
    for x, k, r in PIEDRAS:
        yy = y0 + 25 + k * (1080 - y0 - 25)
        xx = (x + dx * (0.5 + k)) % 2100 - 90
        s.append(f"<path d='M{xx - r:.0f} {yy:.0f} Q{xx - r * 0.8:.0f} {yy - r:.0f} {xx:.0f} {yy - r * 0.9:.0f} Q{xx + r:.0f} {yy - r * 0.6:.0f} {xx + r:.0f} {yy:.0f} Z' "
                 f"fill='{col2}' stroke='{INK}' stroke-width='4'/>")
    return "".join(s)


def nube_polvo(x, y, k, ancho=260, col="#d9d6cf"):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for i in range(9):
        a = (i / 8 - 0.5) * 2
        cx = x + a * ancho * (0.3 + 0.9 * k)
        cy = y - 18 * k - abs(a) * 10 * (1 - k)
        r = (26 + 22 * (1 - abs(a))) * (0.5 + 0.9 * k)
        s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{r:.0f}' fill='{col}' stroke='{INK}' stroke-width='4' opacity='{0.9 * (1 - k):.2f}'/>")
    return "".join(s)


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


def lunin(x, y, s, t, ang=0.0, guino=False, llama=0.0, feliz=0.0, frio=0.0, calor=0.0, susto=0.0,
          mira=(0.0, 0.0), luz=0.0, tiembla=0.0):
    """Lunín: módulo lunar dorado con cabina plateada, dos ojos, antena de plato y cuatro patas.
    (x, y) es el centro del cuerpo; las patas tocan el suelo en y + 172*s."""
    parp = 0.12 if (t % 3.9) < 0.13 or guino else 1.0
    if tiembla > 0:
        x += tiembla * 9 * math.sin(t * 61)
        ang += tiembla * 3 * math.sin(t * 47)
    cuerpo = mix(mix(ORO, "#c4e6ff", frio * 0.75), "#ff8a3d", calor * 0.3)
    cabina = mix("#e9eef4", "#cfe9ff", frio * 0.6)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if luz > 0.01:
        g.append("<defs><linearGradient id='hazl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.9'/>"
                 "<stop offset='1' stop-color='#fff6c8' stop-opacity='0'/></linearGradient></defs>"
                 f"<path d='M-30 80 L30 80 L260 560 L-260 560 Z' fill='url(#hazl)' opacity='{luz:.2f}'/>")
    # patas traseras
    for a, b in ((-45, -72), (45, 72)):
        g.append(f"<path d='M{a} 60 L{b} 166' stroke='{INK}' stroke-width='15' stroke-linecap='round'/>"
                 f"<path d='M{a} 60 L{b} 166' stroke='#8d96a3' stroke-width='6' stroke-linecap='round'/>"
                 f"<ellipse cx='{b}' cy='170' rx='26' ry='8' fill='#8d96a3' stroke='{INK}' stroke-width='5'/>")
    # tobera y llama
    if llama > 0.01:
        lf = 120 * llama * (0.85 + 0.15 * math.sin(t * 40))
        g.append(f"<path d='M-34 118 Q0 {118 + lf * 1.4:.0f} 34 118 Z' fill='#ff9a2e' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M-18 118 Q0 {118 + lf * 0.9:.0f} 18 118 Z' fill='#fff2a0'/>")
    g.append(f"<path d='M-36 72 L36 72 L50 120 L-50 120 Z' fill='#8d96a3' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # patas delanteras
    for a, b in ((-104, -172), (104, 172)):
        g.append(f"<path d='M{a} 40 L{b} 166' stroke='{INK}' stroke-width='17' stroke-linecap='round'/>"
                 f"<path d='M{a} 40 L{b} 166' stroke='#b7bfc9' stroke-width='8' stroke-linecap='round'/>"
                 f"<path d='M{a * 0.55:.0f} 80 L{b * 0.86:.0f} 128' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
                 f"<ellipse cx='{b}' cy='171' rx='36' ry='11' fill='#b7bfc9' stroke='{INK}' stroke-width='6'/>")
    # cuerpo octogonal dorado
    g.append(f"<path d='M-132 -22 L-110 -62 L110 -62 L132 -22 L132 50 L110 84 L-110 84 L-132 50 Z' fill='{cuerpo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for px, py in ((-95, -30), (-40, 20), (30, -20), (85, 30), (-80, 55), (60, 62)):
        g.append(f"<path d='M{px} {py} l18 -10 l14 12 l16 -8' fill='none' stroke='{mix(cuerpo, '#ffffff', 0.45)}' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<path d='M-120 70 L120 70' stroke='{mix(cuerpo, '#000000', 0.2)}' stroke-width='6'/>")
    # antena
    g.append(f"<path d='M58 -150 L92 -208' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
             f"<g transform='translate(98,-214) rotate(-30)'><ellipse rx='30' ry='12' fill='#e9eef4' stroke='{INK}' stroke-width='6'/>"
             f"<circle cy='-4' r='5' fill='{INK}'/></g>")
    luzroja = "#ff4a3d" if (t % 1.4) < 0.7 else "#9a2a22"
    g.append(f"<path d='M-46 -160 L-46 -184' stroke='{INK}' stroke-width='7'/><circle cx='-46' cy='-190' r='10' fill='{luzroja}' stroke='{INK}' stroke-width='5'/>")
    # cabina
    g.append(f"<rect x='-98' y='-168' width='196' height='116' rx='44' fill='{cabina}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-78 -140 Q-60 -158 -30 -160' fill='none' stroke='#ffffff' stroke-width='8' stroke-linecap='round'/>")
    mx, my = mira
    for ex in (-42, 42):
        g.append(f"<circle cx='{ex}' cy='{-112 - 4 * susto:.0f}' r='{29 + 5 * susto:.0f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if ex > 0 and guino:
            g.append(f"<path d='M{ex - 20} -110 Q{ex} -124 {ex + 20} -110' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
        else:
            g.append(f"<g transform='translate({ex + 8 * mx:.1f},{-110 + 8 * my - 4 * susto:.1f}) scale(1,{parp if ex < 0 or not guino else 1})'>"
                     f"<circle r='{14 - 4 * susto:.0f}' fill='#1e2a38'/><circle cx='-5' cy='-6' r='5' fill='#fff'/></g>")
    if susto > 0.3:
        g.append(f"<ellipse cx='0' cy='-70' rx='12' ry='15' fill='#5a1e1e' stroke='{INK}' stroke-width='5'/>")
    else:
        b = 12 + 10 * feliz
        g.append(f"<path d='M-24 -76 Q0 {-76 + b:.0f} 24 -76' fill='{'#ff7a7a' if feliz > 0.5 else 'none'}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='-74' cy='-82' rx='13' ry='8' fill='#ff9aa8' opacity='{0.55 + 0.4 * calor:.2f}'/>"
             f"<ellipse cx='74' cy='-82' rx='13' ry='8' fill='#ff9aa8' opacity='{0.55 + 0.4 * calor:.2f}'/>")
    if calor > 0.05:
        for i in range(3):
            k = ((t * 0.8 + i / 3) % 1)
            g.append(f"<path transform='translate({-110 + i * 110},{-150 + k * 90:.0f}) scale({0.8 + 0.3 * (i % 2)})' d='M0 -16 Q12 4 0 10 Q-12 4 0 -16 Z' "
                     f"fill='#8fd8ff' stroke='{INK}' stroke-width='4' opacity='{calor * (1 - k):.2f}'/>")
    if frio > 0.05:
        for i, (ix, il) in enumerate(((-100, 34), (-55, 22), (-10, 40), (40, 26), (90, 36))):
            g.append(f"<path d='M{ix - 9} 84 L{ix + 9} 84 L{ix} {84 + il * frio:.0f} Z' fill='#dff4ff' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
        g.append(f"<path d='M-92 -166 Q-40 -186 10 -170 Q60 -186 94 -164' fill='none' stroke='#ffffff' stroke-width='{14 * frio:.0f}' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def astronauta(x, y, s, t, brazo=-20.0, palo=False, polvo=0.0, paso=0.0, visor=1.0):
    """Astronauta genérico con traje blanco, mochila y casco con visera dorada. (x, y) = cadera."""
    pierna = 14 * math.sin(paso)
    traje = "#f4f4f0"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    g.append(f"<rect x='-70' y='-200' width='60' height='120' rx='16' fill='#d9dad6' stroke='{INK}' stroke-width='{LW}'/>")  # mochila
    for sx, dp in ((-1, pierna), (1, -pierna)):
        g.append(f"<g transform='rotate({dp:.1f} {sx * 22} 0)'><rect x='{sx * 22 - 20}' y='-10' width='40' height='110' rx='18' fill='{traje}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<rect x='{sx * 22 - 26}' y='88' width='52' height='30' rx='12' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/></g>")
    g.append(f"<rect x='-55' y='-170' width='110' height='180' rx='42' fill='{traje}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-28' y='-120' width='56' height='36' rx='8' fill='#cfd6de' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='-12' cy='-102' r='6' fill='#e8382f'/><circle cx='10' cy='-102' r='6' fill='#3a8dff'/>")
    if polvo > 0:
        for px, py, pr in ((-35, -40, 18), (20, -10, 14), (-10, 40, 20), (30, 60, 16), (-25, 80, 12), (12, -60, 10)):
            g.append(f"<circle cx='{px}' cy='{py}' r='{pr}' fill='#8f8b85' opacity='{0.75 * polvo:.2f}'/>")
    # brazo izquierdo (fijo) y derecho (gira desde el hombro)
    g.append(f"<rect x='-80' y='-158' width='34' height='100' rx='16' fill='{traje}' stroke='{INK}' stroke-width='{LW}' transform='rotate(12 -62 -150)'/>")
    br = [f"<g transform='rotate({brazo:.1f} 58 -150)'>",
          f"<rect x='42' y='-158' width='34' height='104' rx='16' fill='{traje}' stroke='{INK}' stroke-width='{LW}'/>",
          f"<circle cx='59' cy='-50' r='18' fill='#e9e9e4' stroke='{INK}' stroke-width='6'/>"]
    if palo:
        br.append(f"<path d='M59 -50 L59 150' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                  f"<path d='M59 -50 L59 150' stroke='#b7bfc9' stroke-width='6' stroke-linecap='round'/>"
                  f"<path d='M50 140 L92 160 L88 176 L48 162 Z' fill='#d9dde3' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    br.append("</g>")
    g.append("".join(br))
    # casco
    g.append(f"<circle cx='0' cy='-222' r='64' fill='{traje}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-46 -232 Q-46 -268 0 -270 Q46 -268 46 -232 Q46 -190 0 -186 Q-46 -190 -46 -232 Z' fill='{mix('#3a4a66', '#f2b632', visor)}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-30 -246 Q-20 -262 2 -262' fill='none' stroke='#fff6c8' stroke-width='7' stroke-linecap='round' opacity='0.8'/>")
    g.append("</g>")
    return "".join(g)


def termometro(x, y, k, op, alto=300, col="#e8382f"):
    if op <= 0:
        return ""
    return (f"<g transform='translate({x},{y})' opacity='{op:.2f}'>"
            f"<rect x='-26' y='{-alto}' width='52' height='{alto + 10}' rx='26' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-12' y='{-alto * k + 10:.0f}' width='24' height='{max(0, alto * k):.0f}' fill='{col}'/>"
            f"<circle cy='40' r='50' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<line x1='26' y1='{-alto + 40 + i * 50}' x2='6' y2='{-alto + 40 + i * 50}' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + "</g>")


def sol(cx, cy, r, t, op=1.0):
    rayos = "".join(f"<path d='M0 {-r - 18} L12 {-r - 50} L-12 {-r - 50} Z' fill='#ffe066' stroke='{INK}' stroke-width='4' transform='rotate({i * 30 + t * 12:.1f})'/>" for i in range(12))
    return (f"<g transform='translate({cx:.0f},{cy:.0f})' opacity='{op:.2f}'><circle r='{r * 2.2:.0f}' fill='#fff3b0' opacity='0.25'/>{rayos}"
            f"<circle r='{r:.0f}' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/></g>")


# ================= capítulos =================
def esc_intro(t, dur, m):
    # Lunín ya vuela hacia una Luna enorme desde el fotograma 0
    s = [espacio(t, "e0")]
    s.append(tierra(1650, 300, 70, t, "ti0"))
    lx = lerp(980, 1080, seg(t, 0, dur))
    s.append(f"<circle cx='{lx:.0f}' cy='1340' r='880' fill='#fffbe0' opacity='0.12'/>")
    s.append(f"<circle cx='{lx:.0f}' cy='1340' r='800' fill='{LUNA}' stroke='{INK}' stroke-width='{LW}'/>")
    for cx_, cy_, r_ in ((-420, -560, 70), (-120, -700, 110), (260, -610, 60), (480, -430, 90), (-560, -330, 50), (60, -470, 45)):
        s.append(crater(lx + cx_, 1340 + cy_, r_, LUNA))
    # escarcha brillante cuando promete el lugar más frío
    fr = seg(t, m[2] - 0.2, m[2] + 1.0) * (1 - seg(t, m[3] - 0.2, m[3] + 0.6))
    if fr > 0:
        for i in range(10):
            a = -2.6 + i * 0.12
            px, py = lx + 790 * math.cos(a), 1340 + 790 * math.sin(a)
            s.append(destellos(px, py, ((t * 0.9 + i * 0.13) % 1), 6, 60, "#ffffff"))
    # estelas de velocidad
    for i in range(7):
        k = (t * 1.3 + i / 7) % 1
        yy = 380 + i * 55
        s.append(f"<path d='M{lerp(1900, -200, k):.0f} {yy} l160 0' stroke='#ffffff' stroke-width='5' stroke-linecap='round' opacity='{0.5 * (1 - k):.2f}'/>")
    entra = seg(t, 0, 2.2)
    x = lerp(330, 780, entra) + 40 * math.sin(t * 0.8)
    y = lerp(330, 470, entra) + 18 * math.sin(t * 2.1)
    ang = lerp(-25, 0, entra) + 4 * math.sin(t * 1.7)
    s.append(lunin(x, y, 0.95, t, ang=ang, llama=0.9, guino=(m[3] + 0.5 < t < m[3] + 0.9), feliz=float(t > m[3]), mira=(1, 0.3)))
    # chispa de "pólvora" en la primera frase
    k = seg(t, 1.0, 2.6)
    s.append(destellos(1250, 560, k, 12, 160, "#ffb84d"))
    s.append(destellos(1250, 560, seg(t, 1.5, 3.1), 10, 230, "#ff6a8a"))
    return "".join(s)


def cara_astronauta(cx, cy, s, t, olfatea=0.0, sorpresa=0.0):
    """Astronauta sin casco dentro de la nave (cabeza y hombros)."""
    parp = 0.15 if (t % 3.3) < 0.13 else 1
    nariz = 1 + 0.12 * olfatea * math.sin(t * 16)
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({s:.3f})'>"
            f"<path d='M-150 220 Q-150 90 0 90 Q150 90 150 220 Z' fill='#f4f4f0' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<circle cx='{px}' cy='{py}' r='{pr}' fill='#8f8b85' opacity='0.8'/>" for px, py, pr in ((-90, 170, 16), (60, 150, 20), (100, 200, 12), (-30, 200, 14)))
            + f"<rect x='-26' y='60' width='52' height='40' fill='#f0b98f' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='0' cy='0' rx='86' ry='96' fill='#f3c9a0' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-88 -10 Q-96 -96 0 -100 Q92 -98 88 -14 Q70 -60 30 -66 Q-20 -40 -88 -10 Z' fill='#6b4428' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse cx='-86' cy='10' rx='12' ry='20' fill='#f0b98f' stroke='{INK}' stroke-width='5'/><ellipse cx='86' cy='10' rx='12' ry='20' fill='#f0b98f' stroke='{INK}' stroke-width='5'/>"
            + "".join(f"<g transform='translate({ex},{-4 - 4 * sorpresa:.0f}) scale(1,{parp})'><circle r='{13 + 6 * sorpresa:.0f}' fill='#fff' stroke='{INK}' stroke-width='5'/><circle r='7' fill='{INK}'/></g>" for ex in (-32, 32))
            + f"<path d='M-46 {-34 - 10 * sorpresa:.0f} l26 -6 M46 {-34 - 10 * sorpresa:.0f} l-26 -6' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
            f"<g transform='translate(0,22) scale({nariz:.3f})'><path d='M0 -14 Q14 10 2 16 Q-10 16 -8 8' fill='#eeb08a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>"
            + (f"<ellipse cx='0' cy='58' rx='14' ry='{8 + 10 * sorpresa:.0f}' fill='#7a2a2a' stroke='{INK}' stroke-width='5'/>" if sorpresa > 0.3 else
               f"<path d='M-20 56 Q0 64 20 56' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
            + "</g>")


def casco_suelto(x, y, s):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<circle r='64' fill='#f4f4f0' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-46 -10 Q-46 -46 0 -48 Q46 -46 46 -10 Q46 32 0 36 Q-46 32 -46 -10 Z' fill='{ORO}' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='-60' y='54' width='120' height='18' rx='8' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/></g>")


def fuego_artificial(cx, cy, k, cols, r=170):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for i, (a, f) in enumerate(CHISPAS[:24]):
        d = r * f * ease(min(1, k * 1.6))
        x, y = cx + d * math.cos(a), cy + d * math.sin(a) + 60 * k * k
        c = cols[i % len(cols)]
        s.append(f"<path d='M{cx + d * 0.6 * math.cos(a):.0f} {cy + d * 0.6 * math.sin(a) + 40 * k * k:.0f} L{x:.0f} {y:.0f}' stroke='{c}' stroke-width='7' stroke-linecap='round' opacity='{1 - k:.2f}'/>"
                 f"<circle cx='{x:.0f}' cy='{y:.0f}' r='8' fill='{c}' stroke='{INK}' stroke-width='3' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def esc_olor(t, dur, m):
    s = [espacio(t, "e1"), tierra(1480, 230, 80, t, "ti1"), suelo_lunar(700, t)]
    # Lunín aluniza levantando polvo
    baja = seg(t, 0, m[1] - 0.6)
    lx, ly = 560, lerp(150, 690, baja)
    llama = 0.9 * (1 - seg(t, m[1] - 0.8, m[1] - 0.4))
    # astronauta que salta por el polvo (frase 1) y se ensucia
    if t > m[1] - 0.6:
        ax = lerp(1960, 1240, seg(t, m[1] - 0.6, m[2] - 0.2))
        salto = abs(math.sin((t - m[1]) * 3.2)) * 50 * (1 - seg(t, m[2] - 0.6, m[2]))
        ay = 790 - salto
        polvo = seg(t, m[1] + 0.5, m[2])
        s.append(f"<ellipse cx='{ax:.0f}' cy='905' rx='90' ry='14' fill='#000' opacity='0.15'/>")
        s.append(astronauta(ax, ay, 0.85, t, brazo=-25 + 10 * math.sin(t * 3), polvo=polvo, paso=t * 6 * (1 - seg(t, m[2] - 0.6, m[2]))))
        for i in range(4):
            k = ((t - m[1]) * 1.1 + i / 4) % 1
            s.append(f"<circle cx='{ax - 40 + i * 25 - k * 60:.0f}' cy='{895 - k * 50:.0f}' r='{8 + 14 * k:.0f}' fill='#d9d6cf' stroke='{INK}' stroke-width='3' opacity='{0.7 * (1 - k) * (1 - seg(t, m[2] - 0.5, m[2])):.2f}'/>")
    s.append(lunin(lx, ly, 0.85, t, llama=llama, mira=(1, 0.2), feliz=float(t > m[4] + 1.2)))
    s.append(nube_polvo(lx, 840, seg(t, m[1] - 1.0, m[1] + 1.2), 300))
    # dentro de la nave: el astronauta se quita el casco y huele (frases 2-3)
    burbuja = seg(t, m[2] - 0.3, m[2] + 0.6)
    if burbuja > 0:
        cx, cy, r = 1300, 600, 270 * ease(burbuja)
        olf = seg(t, m[2] + 1.2, m[2] + 1.8)
        sorp = seg(t, m[3] - 0.1, m[3] + 0.4)
        s.append(f"<defs><clipPath id='cab'><circle cx='{cx}' cy='{cy}' r='{r:.0f}'/></clipPath></defs>")
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{r + 14:.0f}' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>")
        inner = [f"<rect x='{cx - 320}' y='{cy - 320}' width='640' height='640' fill='#5b6b80'/>",
                 f"<rect x='{cx - 320}' y='{cy - 320}' width='640' height='640' fill='#3e4b5e' opacity='0.5'/>"]
        for i in range(5):
            inner.append(f"<rect x='{cx - 260 + i * 110}' y='{cy - 250}' width='80' height='60' rx='10' fill='#2c3646' stroke='{INK}' stroke-width='5'/>"
                         f"<circle cx='{cx - 240 + i * 110}' cy='{cy - 220}' r='9' fill='{['#5affb4', '#ffd23f', '#ff5a5a', '#5ac8ff', '#ffd23f'][i]}'/>")
        inner.append(cara_astronauta(cx - 30, cy + 70, 1.15, t, olf, sorp))
        quita = seg(t, m[2] + 0.2, m[2] + 1.2)
        inner.append(casco_suelto(lerp(cx - 30, cx + 185, quita), lerp(cy + 40, cy + 160, quita), 1.0))
        # ondas de olor desde el traje lleno de polvo
        if olf > 0:
            for i in range(3):
                k = ((t - m[2]) * 0.8 + i / 3) % 1
                yy = cy + 230 - k * 190
                inner.append(f"<path d='M{cx - 120 + i * 45} {yy:.0f} q16 -20 0 -40 q-16 -20 0 -40' fill='none' stroke='#6a6460' stroke-width='8' stroke-linecap='round' opacity='{olf * (1 - k):.2f}'/>")
        # gran momento: humo de pólvora y fuegos artificiales
        if sorp > 0:
            kk = (t - m[3]) / 2.2
            inner.append(fuego_artificial(cx + 150, cy - 140, clamp(kk), ["#ff5a5a", "#ffd23f", "#5ac8ff"], 160))
            inner.append(fuego_artificial(cx - 170, cy - 120, clamp(kk - 0.35), ["#c77dff", "#5affb4", "#ff8a3d"], 140))
            for i in range(6):
                k = ((t - m[3]) * 0.5 + i / 6) % 1
                inner.append(f"<circle cx='{cx - 120 + i * 50 + 30 * math.sin(t + i):.0f}' cy='{cy + 150 - k * 260:.0f}' r='{22 + 26 * k:.0f}' fill='#7d7872' opacity='{0.6 * sorp * (1 - k):.2f}'/>")
        s.append(f"<g clip-path='url(#cab)'>{''.join(inner)}</g>")
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{r:.0f}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(destellos(cx, cy, seg(t, m[3], m[3] + 1.4), 14, 360, "#ffb84d"))
    return "".join(s)


def bola_golf(x, y, r=14):
    return (f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r}' fill='#ffffff' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='{x - 4:.0f}' cy='{y - 3:.0f}' r='2.5' fill='#c9ced6'/><circle cx='{x + 4:.0f}' cy='{y + 3:.0f}' r='2.5' fill='#c9ced6'/>")


def esc_golf(t, dur, m):
    s = [espacio(t, "e2"), tierra(1600, 230, 95, t, "ti2"), suelo_lunar(680, t, n_crat=8)]
    ax, ay = 640, 760
    # el palo aparece (frase 1) y golpea (frase 3)
    golpe1 = m[2] + 1.2
    golpe2 = m[3] + 0.4
    if t < golpe1 - 0.8:
        brazo = -15 + 5 * math.sin(t * 2)
    elif t < golpe1:
        brazo = lerp(-15, 70, seg(t, golpe1 - 0.8, golpe1 - 0.2))
    elif t < golpe2 - 0.8:
        brazo = lerp(70, -80, seg(t, golpe1, golpe1 + 0.25)) if t < golpe1 + 0.6 else lerp(-80, 20, seg(t, golpe1 + 0.6, golpe2 - 1.0))
    elif t < golpe2:
        brazo = lerp(20, 75, seg(t, golpe2 - 0.8, golpe2 - 0.15))
    else:
        brazo = lerp(75, -85, seg(t, golpe2, golpe2 + 0.25))
    palo = t > m[1] + 0.3
    s.append(f"<ellipse cx='{ax}' cy='{ay + 120}' rx='95' ry='14' fill='#000' opacity='0.15'/>")
    s.append(astronauta(ax, ay, 0.9, t, brazo=brazo, palo=palo, polvo=0.4))
    if palo:
        s.append(destellos(ax + 50, ay + 140, seg(t, m[1] + 0.3, m[1] + 1.5), 10, 120))
    # bola 1: sale torcida y cae en un cráter cercano
    tee = (ax + 120, ay + 150)
    if t < golpe1:
        s.append(bola_golf(*tee))
    else:
        k = seg(t, golpe1, golpe1 + 1.6)
        bx = lerp(tee[0], tee[0] + 260, k); by = tee[1] - 120 * math.sin(math.pi * k)
        if k < 1 or t < golpe2 - 0.6:
            s.append(bola_golf(bx, by))
    if golpe1 - 0.1 < t < golpe2:
        s.append(bola_golf(tee[0] - 30, tee[1]))
    # bola 2: vuelo larguísimo y lento (gravedad baja)
    if t > golpe2:
        k = clamp((t - golpe2) / 4.2)
        x0, x1 = tee[0] - 30, 1760
        bx = lerp(x0, x1, k); by = tee[1] - 480 * math.sin(math.pi * k)
        for j in range(18):
            kj = k * j / 18
            s.append(f"<circle cx='{lerp(x0, x1, kj):.0f}' cy='{tee[1] - 480 * math.sin(math.pi * kj):.0f}' r='5' fill='#ffffff' opacity='0.7'/>")
        s.append(bola_golf(bx, by, 16))
        s.append(destellos(tee[0] - 30, tee[1], seg(t, golpe2, golpe2 + 1.0), 10, 90))
        if k >= 1:
            s.append(nube_polvo(x1, tee[1] + 10, seg(t, golpe2 + 4.2, golpe2 + 5.4), 80))
    # cinta métrica hasta donde llegó (frase 4)
    cinta = seg(t, m[4] - 0.2, m[4] + 1.2)
    if cinta > 0:
        x0, x1 = tee[0] - 30, lerp(tee[0] - 30, 1760, cinta)
        yy = tee[1] + 58
        s.append(f"<rect x='{x0:.0f}' y='{yy - 16}' width='{x1 - x0:.0f}' height='32' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
        for i in range(int((x1 - x0) / 40)):
            s.append(f"<line x1='{x0 + 20 + i * 40:.0f}' y1='{yy - 16}' x2='{x0 + 20 + i * 40:.0f}' y2='{yy - (2 if i % 2 else -4)}' stroke='{INK}' stroke-width='4'/>")
        s.append(f"<path d='M{1760} {yy - 20} L1760 {yy - 150} L1830 {yy - 125} L1760 {yy - 100}' fill='#e8382f' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='{cinta:.2f}'/>")
    # Lunín mira la bola
    mira_x = 1.0 if t > golpe2 else 0.6
    mira_y = -0.8 if golpe2 < t < golpe2 + 2.2 else 0.3
    s.append(lunin(250, 740 + 8 * math.sin(t * 1.5), 0.62, t, mira=(mira_x, mira_y), susto=seg(t, golpe2 + 0.3, golpe2 + 0.8) * (1 - seg(t, golpe2 + 3.5, golpe2 + 4.2)), feliz=float(t > golpe2 + 4.2)))
    return "".join(s)


def esc_temperatura(t, dur, m):
    noche = seg(t, m[3] - 0.6, m[3] + 1.0)
    top = mix("#06091f", "#020414", noche)
    s = [espacio(t, "e3", top, mix("#2a2350", "#0b1436", noche))]
    # sol que cruza el cielo y se pone (día de dos semanas)
    k = seg(t, m[1], m[3] + 0.6)
    sx = lerp(320, 1700, k); sy = 620 - 420 * math.sin(math.pi * lerp(0.15, 1.0, k))
    if noche < 1:
        s.append(sol(sx, sy, 75, t, 1 - noche))
    s.append(tierra(1500, 250, 70, t, "ti3") if noche > 0 else "")
    suelo = mix(mix(LUNA, "#e8b07a", seg(t, m[2] - 0.3, m[2] + 0.8)), "#8fb8e0", noche)
    s.append(suelo_lunar(700, t, suelo, mix(LUNA2, "#5e7fa8", noche), n_crat=9))
    # calor: ondas que suben del suelo
    cal = seg(t, m[2] - 0.3, m[2] + 0.8) * (1 - noche)
    for i in range(8):
        kk = ((t * 0.7 + i / 8) % 1)
        x = 120 + i * 230
        s.append(f"<path d='M{x} {880 - kk * 200:.0f} q20 -20 0 -40 q-20 -20 0 -40' fill='none' stroke='#ff8a3d' stroke-width='7' stroke-linecap='round' opacity='{0.7 * cal * (1 - kk):.2f}'/>")
    # escarcha de noche
    for i in range(14):
        x, y = 80 + i * 135, 760 + (i * 53) % 260
        s.append(destellos(x, y, ((t * 0.6 + i * 0.17) % 1), 6, 40, "#e8f6ff") if noche > 0.5 else "")
    # 28 "días": el día lunar dura casi un mes (frase 1)
    dias = seg(t, m[1] + 0.2, m[2] - 0.6) * (1 - seg(t, m[2] - 0.4, m[2]))
    if dias > 0:
        n = int(28 * seg(t, m[1] + 0.3, m[2] - 0.9))
        for i in range(28):
            x = 420 + i * 40 + 100
            col = "#ffd23f" if i < 14 else "#2a3a7a"
            on = i < n
            s.append(f"<circle cx='{x}' cy='300' r='{15 if on else 9}' fill='{col if on else '#ffffff'}' stroke='{INK}' stroke-width='4' opacity='{dias * (1 if on else 0.6):.2f}'/>")
    # termómetro
    tk = lerp(0.35, 0.98, seg(t, m[2] - 0.2, m[2] + 1.6))
    tk = lerp(tk, 0.05, noche)
    col = mix("#e8382f", "#3a8dff", noche)
    s.append(termometro(1560, 760, tk, seg(t, m[2] - 0.6, m[2]) , 300, col))
    # Lunín: suda de día, se congela de noche
    lx = 760 + 30 * math.sin(t * 0.7)
    s.append(lunin(lx, 690, 0.8, t, calor=cal, frio=noche, tiembla=0.4 * noche, susto=0.5 * seg(t, m[3], m[3] + 0.4) * (1 - seg(t, m[4], m[4] + 0.5)),
                   mira=(0.6, -0.6) if noche < 0.5 else (0.5, 0.0)))
    s.append(destellos(1560, 760, seg(t, m[3] + 0.3, m[3] + 1.6), 12, 200, "#bfe9ff"))
    s.append(destellos(1560, 480, seg(t, m[2] + 0.4, m[2] + 1.7), 12, 200, "#ffb84d"))
    return "".join(s)


def sismografo(x, base, s, brillo=0.0):
    """Sismógrafo del Apolo: cilindro plateado con faldón de lámina dorada extendido sobre el suelo."""
    return (f"<g transform='translate({x:.0f},{base:.0f}) scale({s:.2f})'>"
            f"<path d='M-170 0 L-60 -30 L60 -30 L170 0 Z' fill='{ORO}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-120 -8 l40 -10 M40 -18 l40 10' stroke='#fff2b0' stroke-width='5' stroke-linecap='round'/>"
            f"<rect x='-40' y='-120' width='80' height='96' rx='10' fill='#d9dde3' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='0' cy='-120' rx='40' ry='12' fill='#eef1f5' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='-70' r='{10 + 6 * brillo:.0f}' fill='{mix('#5a6a80', '#5affb4', brillo)}' stroke='{INK}' stroke-width='4'/></g>")


def etapa_ascenso(x, y, s, ang):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.1f}) scale({s:.2f})'>"
            f"<path d='M-70 -40 L40 -55 L80 -10 L70 40 L-60 45 L-85 5 Z' fill='#c9ced6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-40 -20 L10 -28 L14 6 L-36 10 Z' fill='#1e2a38' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-70 40 L-60 70 L60 70 L70 40' fill='{ORO}' stroke='{INK}' stroke-width='6'/></g>")


def traza(x0, y0, ancho, alto, t, t0, decae, col, k):
    """Línea de sismógrafo que se dibuja de izquierda a derecha hasta k (0-1)."""
    pts = []
    n = 120
    for i in range(int(n * k) + 1):
        u = i / n
        tt = u * 10
        amp = 0 if tt < 0.6 else math.exp(-(tt - 0.6) / decae) * min(1, (tt - 0.6) * 3)
        pts.append(f"{x0 + u * ancho:.0f},{y0 - alto * amp * math.sin(tt * 19 + 1.3 * math.sin(tt * 7)):.0f}")
    return f"<polyline points='{' '.join(pts)}' fill='none' stroke='{col}' stroke-width='6' stroke-linejoin='round'/>" if len(pts) > 1 else ""


def esc_campana(t, dur, m):
    vista = seg(t, m[3] - 0.3, m[3] + 0.9) * (1 - seg(t, m[4] + 0.3, m[4] + 1.2))   # vista de la Luna entera
    s = [espacio(t, "e4")]
    impacto = m[1] + 2.4
    vib = 0.0
    if t > impacto:
        d = t - impacto
        vib = min(1, d * 2) * math.exp(-d / 9.0)
    cerca = []
    cerca.append(tierra(1560, 230, 70, t, "ti4"))
    cerca.append(suelo_lunar(700, t, n_crat=9))
    cerca.append(sismografo(480, 860, 0.95, brillo=vib))
    # la etapa de ascenso cae a lo lejos (frase 1)
    if m[1] - 0.2 < t < impacto:
        k = seg(t, m[1] - 0.2, impacto)
        cerca.append(etapa_ascenso(lerp(2100, 1450, k), lerp(-100, 700, k), 0.9, lerp(-20, 30, k)))
        cerca.append(f"<path d='M{lerp(2100, 1450, k) + 60:.0f} {lerp(-100, 700, k) - 60:.0f} l120 -110' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='0.5'/>")
    if t > impacto:
        d = t - impacto
        cerca.append(f"<circle cx='1450' cy='705' r='{40 + 260 * seg(t, impacto, impacto + 0.6):.0f}' fill='#fff6c8' opacity='{0.9 * (1 - seg(t, impacto, impacto + 1.2)):.2f}'/>")
        cerca.append(nube_polvo(1450, 700, seg(t, impacto, impacto + 2.5), 240))
        for i in range(4):  # ondas por el suelo
            kk = ((d * 0.5 + i / 4) % 1)
            cerca.append(f"<ellipse cx='1450' cy='760' rx='{80 + kk * 1300:.0f}' ry='{20 + kk * 260:.0f}' fill='none' stroke='#ffffff' stroke-width='6' opacity='{0.5 * vib * (1 - kk):.2f}'/>")
    # pantalla del sismógrafo: la Tierra se calma enseguida, la Luna sigue (frases 2-3)
    pant = seg(t, m[2] - 0.4, m[2] + 0.4)
    if pant > 0:
        px, py, pw, ph = 900, 420, 860, 300
        cerca.append(f"<g opacity='{pant:.2f}'><rect x='{px}' y='{py}' width='{pw}' height='{ph}' rx='26' fill='#10213a' stroke='{INK}' stroke-width='{LW}'/>"
                     + "".join(f"<line x1='{px + 30}' y1='{py + 40 + i * 55}' x2='{px + pw - 30}' y2='{py + 40 + i * 55}' stroke='#22406a' stroke-width='3'/>" for i in range(5))
                     + tierra(px + 60, py + 85, 28, t, "ti4b")
                     + f"<circle cx='{px + 60}' cy='{py + 215}' r='28' fill='{LUNA}' stroke='{INK}' stroke-width='6'/><circle cx='{px + 52}' cy='{py + 208}' r='7' fill='{LUNA2}'/>"
                     + traza(px + 110, py + 85, pw - 150, 48, t, m[2], 0.8, "#5ac8ff", seg(t, m[2], m[2] + 2.5))
                     + traza(px + 110, py + 215, pw - 150, 48, t, m[3], 30.0, "#ffd23f", seg(t, m[3] - 0.3, m[3] + 4.5))
                     + "</g>")
    lun = lunin(240, 690, 0.6, t, tiembla=min(1, vib * 1.5), susto=seg(t, impacto, impacto + 0.3) * (1 - seg(t, m[2] + 1, m[2] + 2)),
                mira=(1, 0) if t < m[2] else (0.8, -0.4))
    cerca.append(lun)
    capa = "".join(cerca)
    if vib > 0:
        capa = f"<g transform='translate({6 * vib * math.sin(t * 53):.1f},{4 * vib * math.cos(t * 41):.1f})'>{capa}</g>"
    s.append(f"<g opacity='{1 - vista:.2f}'>{capa}</g>" if vista < 1 else "")
    # gran momento: la Luna entera vibra como una campana y el reloj da una vuelta (1 hora)
    if vista > 0:
        cx, cy, r = 760, 590, 260
        ond = []
        for i in range(5):
            kk = ((t * 0.6 + i / 5) % 1)
            ond.append(f"<circle cx='{cx}' cy='{cy}' r='{r + 20 + kk * 360:.0f}' fill='none' stroke='#ffd23f' stroke-width='{10 * (1 - kk) + 2:.0f}' opacity='{0.8 * (1 - kk):.2f}'/>")
        osc = 1 + 0.03 * math.sin(t * 30)
        luna_g = (f"<g transform='translate({cx},{cy}) scale({osc:.3f},{2 - osc:.3f})'>"
                  f"<circle r='{r}' fill='{LUNA}' stroke='{INK}' stroke-width='{LW}'/>"
                  + "".join(crater(px, py, pr) for px, py, pr in ((-100, -90, 70), (90, -30, 55), (-40, 90, 80), (120, 120, 40), (-160, 40, 35)))
                  + "</g>")
        ang_h = 360 * seg(t, m[3] + 0.3, m[4] - 0.2)
        reloj = (f"<g transform='translate(1400,590)'>"
                 f"<circle r='170' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M0 0 L0 -150 A150 150 0 {1 if ang_h > 180 else 0} 1 {150 * math.sin(math.radians(ang_h)):.1f} {-150 * math.cos(math.radians(ang_h)):.1f} Z' fill='#ffd23f' opacity='0.8'/>"
                 + "".join(f"<line x1='0' y1='-150' x2='0' y2='-128' stroke='{INK}' stroke-width='7' transform='rotate({a})'/>" for a in range(0, 360, 30))
                 + f"<line x1='0' y1='0' x2='0' y2='-140' stroke='#e8382f' stroke-width='11' stroke-linecap='round' transform='rotate({ang_h:.1f})'/>"
                 f"<line x1='0' y1='0' x2='0' y2='-80' stroke='{INK}' stroke-width='12' stroke-linecap='round' transform='rotate(30)'/>"
                 f"<circle r='14' fill='{INK}'/></g>")
        s.append(f"<g opacity='{vista:.2f}'>{''.join(ond)}{luna_g}{reloj}"
                 + lunin(cx + 250, cy - 230, 0.38, t, tiembla=0.7, mira=(-1, 0.6), susto=1.0) + "</g>")
    return "".join(s)


def pluton(cx, cy, r):
    return (f"<g transform='translate({cx:.0f},{cy:.0f})'><circle r='{r}' fill='#e3d2b8' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M{-r * 0.8:.0f} {r * 0.1:.0f} Q{-r * 0.4:.0f} {-r * 0.5:.0f} {r * 0.1:.0f} {-r * 0.3:.0f}' fill='none' stroke='#b89e7c' stroke-width='10' stroke-linecap='round'/>"
            f"<circle cx='{r * 0.3:.0f}' cy='{r * 0.35:.0f}' r='{r * 0.22:.0f}' fill='#c9b090'/></g>")


def esc_frio(t, dur, m):
    s = [espacio(t, "e5", "#03051a", "#121a40")]
    # sol rasante en el horizonte del polo
    s.append(sol(1820, 640, 60, t))
    s.append(f"<path d='M0 700 Q300 640 600 680 Q900 620 1200 670 Q1500 600 1920 660 L1920 1100 L0 1100 Z' fill='{LUNA}' stroke='{INK}' stroke-width='{LW}'/>")
    # sombras alargadas de las montañas
    for x in (220, 760, 1300):
        s.append(f"<path d='M{x} 690 L{x + 120} 600 L{x + 220} 690 Z' fill='{LUNA2}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M{x} 690 L{x + 220} 690 L{x - 260} 760 Z' fill='#4a5068' opacity='0.5'/>")
    # cráter enorme en sombra perpetua
    s.append(f"<ellipse cx='900' cy='880' rx='760' ry='190' fill='{mix(LUNA, '#ffffff', 0.2)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<ellipse cx='900' cy='900' rx='700' ry='160' fill='#0b1030' stroke='{INK}' stroke-width='6'/>")
    # hielo que aparece con la luz (frase 4)
    hielo = seg(t, m[4] - 0.1, m[4] + 1.2)
    luz = seg(t, m[4] - 0.5, m[4] + 0.3)
    if hielo > 0:
        for i, (hx, hy, hs) in enumerate(((620, 930, 1.0), (760, 975, 1.3), (900, 950, 0.9), (1040, 985, 1.2), (1180, 940, 0.8), (840, 1010, 0.7))):
            e = hs * 58 * ease(hielo)
            s.append(f"<path d='M{hx - e:.0f} {hy} L{hx - e * 0.4:.0f} {hy - e * 1.4:.0f} L{hx:.0f} {hy - e * 0.6:.0f} L{hx + e * 0.4:.0f} {hy - e * 1.8:.0f} L{hx + e:.0f} {hy} Z' "
                     f"fill='#bfe9ff' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
            s.append(destellos(hx, hy - e, ((t * 0.8 + i * 0.21) % 1), 8, 70, "#ffffff"))
    # Lunín baja al cráter con su foco (frases 1-2) y se congela
    baja = seg(t, m[1] - 0.4, m[2] - 0.2)
    lx = lerp(330, 900, baja) + 20 * math.sin(t * 0.9)
    ly = lerp(500, 620, baja) + 10 * math.sin(t * 1.7)
    frio = seg(t, m[2], m[2] + 1.2)
    s.append(lunin(lx, ly, 0.62, t, luz=0.9 * luz, frio=frio, tiembla=0.5 * frio * (1 - hielo), susto=0.4 * frio * (1 - hielo),
                   feliz=hielo, mira=(0, 1) if hielo > 0 else (0.5, 0.4), llama=0.4 * (1 - baja)))
    # termómetro que se desploma (frase 2)
    tk = lerp(0.6, 0.02, seg(t, m[2] - 0.1, m[2] + 1.6))
    s.append(termometro(1560, 760, tk, seg(t, m[2] - 0.5, m[2]) * (1 - seg(t, m[3] - 0.4, m[3])), 300, "#3a8dff"))
    s.append(destellos(1560, 600, seg(t, m[2] + 0.4, m[2] + 1.8), 12, 200, "#bfe9ff"))
    # comparación con Plutón (frase 3)
    pl = seg(t, m[3] - 0.3, m[3] + 0.5) * (1 - seg(t, m[4] - 0.4, m[4]))
    if pl > 0:
        s.append(f"<g opacity='{pl:.2f}'>{pluton(1450, 520, 95)}"
                 f"{termometro(1650, 720, 0.12, 1.0, 260, '#5ac8ff')}"
                 f"{termometro(1290, 760, 0.04, 1.0, 260, '#1e4fa8')}"
                 f"<path d='M1238 790 l-50 30' stroke='{INK}' stroke-width='6'/></g>")
        s.append(destellos(1290, 620, seg(t, m[3] + 0.3, m[3] + 1.6), 10, 140, "#bfe9ff"))
    # copos de escarcha
    for i in range(18):
        k = ((t * 0.12 + i / 18) % 1)
        x = (i * 113) % 1920
        s.append(f"<circle cx='{x + 20 * math.sin(t + i):.0f}' cy='{180 + k * 820:.0f}' r='4' fill='#e8f6ff' opacity='{0.6 * frio * (1 - k):.2f}'/>")
    return "".join(s)


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def esc_final(t, dur, m):
    s = [espacio(t, "e6")]
    sube = seg(t, 0, 5)
    s.append(tierra(720, lerp(820, 250, sube), 130, t, "ti6"))
    s.append(suelo_lunar(720, t, n_crat=8))
    llega = seg(t, 0, 2.6)
    lx = lerp(-250, 470, llega) + lerp(0, -40, seg(t, m[1] - 0.5, m[1] + 1.0))
    ly = 700 + lerp(-200, 0, llega) + 12 * math.sin(t * 2.2)
    s.append(lunin(lx, ly, 0.8, t, llama=0.8 * (1 - llega), ang=4 * math.sin(t * 1.8), guino=(m[3] + 0.4 < t < m[3] + 0.8),
                   feliz=float(t > m[3] + 0.9), mira=(1, -0.2)))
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
    {"titulo": "¿A qué huele la Luna?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Sabías que la Luna huele a pólvora… y que una vez sonó como una campana?",
                "Hoy vamos allí con Lunín, nuestro pequeño módulo lunar.",
                "Y al final, el lugar más frío de todo el sistema solar.",
                "¡Suscríbete y despegamos!"]},
    {"titulo": "1. La Luna huele a pólvora", "escena": esc_olor, "tarjeta": "CAPÍTULO 1 · EL OLOR DE LA LUNA",
     "frases": ["Primera parada: Lunín se posa con suavidad sobre el polvo gris de la Luna.",
                "Por aquí caminaron los astronautas del programa Apolo, y el polvo se les pegaba al traje como harina.",
                "Al volver a su nave y quitarse el casco, notaron un olor muy raro.",
                "¡Aquel polvo olía a pólvora quemada, como después de unos fuegos artificiales!",
                "Y todavía hoy, los científicos no saben del todo por qué."],
     "grandes": {3: "¡PÓLVORA!"}},
    {"titulo": "2. Golf en la Luna", "escena": esc_golf, "tarjeta": "CAPÍTULO 2 · GOLF EN LA LUNA",
     "frases": ["Segunda parada: el lugar donde aterrizó el Apolo catorce, en mil novecientos setenta y uno.",
                "Allí, el astronauta Alan Shepard sacó algo que nadie esperaba: ¡un palo de golf!",
                "Había enganchado la cabeza de un palo a una herramienta para recoger piedras.",
                "Con el traje tan rígido golpeó con una sola mano, y dijo que la bola volaba millas y millas.",
                "Cincuenta años después, unos expertos estudiaron las imágenes: la mejor llegó a unos treinta y siete metros."],
     "grandes": {1: "¡GOLF!", 4: "37 m"}},
    {"titulo": "3. De horno a congelador", "escena": esc_temperatura, "tarjeta": "CAPÍTULO 3 · DE HORNO A CONGELADOR",
     "frases": ["Lunín sigue su viaje, y el sol aprieta muchísimo.",
                "En la Luna, un día entero dura casi un mes: unas dos semanas seguidas de luz… y otras dos de noche.",
                "Al mediodía, el suelo pasa de los ciento veinte grados: ¡más caliente que el agua hirviendo!",
                "Y por la noche baja a más de ciento treinta grados bajo cero.",
                "Es así porque la Luna no tiene aire que la abrigue y le guarde el calor."],
     "grandes": {2: "+120 °C", 3: "-130 °C"}},
    {"titulo": "4. La Luna que sonó como una campana", "escena": esc_campana, "tarjeta": "CAPÍTULO 4 · LA LUNA SUENA",
     "frases": ["En mil novecientos sesenta y nueve, los astronautas del Apolo doce dejaron aquí un sismógrafo, un aparato que nota los temblores.",
                "Al marcharse, la NASA estrelló a propósito contra la Luna la parte de su nave que ya no necesitaba.",
                "En la Tierra, un temblor así se apaga en pocos minutos.",
                "Pero la Luna siguió vibrando cerca de una hora… ¡como si fuera una campana!",
                "Y lo que nos espera en la última parada es todavía más extremo…"],
     "grandes": {3: "¡1 HORA!"}, "extra": 0.8},
    {"titulo": "5. El lugar más frío del sistema solar", "escena": esc_frio, "tarjeta": "CAPÍTULO 5 · EL LUGAR MÁS FRÍO",
     "frases": ["Última parada: cerca de los polos de la Luna, donde el sol siempre está bajito, rozando el horizonte.",
                "Aquí hay cráteres tan hondos que en su fondo nunca da el sol.",
                "Una nave de la NASA midió dentro de uno de ellos doscientos cuarenta y ocho grados bajo cero.",
                "¡Es más frío que la superficie de Plutón! El lugar más frío medido en todo el sistema solar.",
                "Y en esos cráteres helados se ha confirmado que hay hielo de agua… que algún día podrían usar los astronautas."],
     "grandes": {2: "-248 °C"}, "extra": 1.2},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así, de la pólvora al hielo, termina nuestro viaje a la Luna.",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
