"""Episodio: "Viaje por los cinco sentidos" con Tuerca, un robotito volador que quiere saber cómo sienten los humanos.

Datos (verificados el 11-12-2026):
- Vista: cada ojo tiene un punto ciego, la parte de la retina donde sale el nervio óptico (disco óptico,
  de unos 1,5 mm); allí no hay fotorreceptores (ni conos ni bastones) y no se detecta imagen. No lo notamos
  porque los campos de visión de los dos ojos se solapan y el cerebro rellena o ignora lo que falta
  (Britannica «Blind spot»; American Academy of Ophthalmology «Blind spot»).
- Oído: oímos nuestra voz por el aire y también por los huesos de la cabeza, que llevan el sonido
  directo a la cóclea y realzan las vibraciones graves; una grabación solo recoge el sonido que viaja por
  el aire, el que oyen los demás, y por eso nos suena extraña y más aguda (Scientific American «Why does
  my voice sound so different when it is recorded and played back?», Timothy E. Hullar; Popular Science).
- Gusto: en 1907-1908 el químico Kikunae Ikeda (Universidad Imperial de Tokio) estudió el sabor del caldo
  dashi de alga kombu, aisló el glutamato y llamó a ese sabor umami; hasta entonces se hablaba de dulce,
  salado, ácido y amargo; a principios de los 2000 se hallaron en la lengua receptores del glutamato
  (Science History Institute «The Science of Satisfaction»; Wikipedia «Kikunae Ikeda»).
- Olfato: el olor de la lluvia sobre la tierra seca se llama petricor (Isabel Joy Bear y Richard G.
  Thomas, Nature, 1964); buena parte de él es geosmina, que fabrican bacterias del suelo como Streptomyces;
  la nariz humana la detecta en cantidades diminutas (unas pocas partes por billón), y somos más sensibles
  a ella que un tiburón a la sangre (ACSH 2018; Science Notes «Petrichor and Geosmin»; NST Perfume /
  The Weather Network, John Innes Centre).
- Tacto: en un estudio del KTH (Estocolmo) las personas distinguieron con el dedo arrugas de solo 13
  nanómetros de altura; «si tu dedo fuera del tamaño de la Tierra, podrías notar la diferencia entre
  casas y coches» (Mark Rutland) (Skedung et al., Scientific Reports 2013; KTH; ScienceDaily 16-09-2013).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-11-historia"
TITULO = "Viaje por los cinco sentidos"
VOZ = "em_alex"
VELOCIDAD = 1.0
MUSICA = 19

W, H = 1920, 1080
rng = np.random.default_rng(1211)
MOTAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 12), rng.uniform(0, 6.28), int(rng.integers(0, 5))) for _ in range(46)]
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4), rng.uniform(0, 6)) for _ in range(110)]
PAPILAS = [(rng.uniform(80, 1840), rng.uniform(0, 1), rng.uniform(5, 10)) for _ in range(90)]
LLUVIA = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.8, 1.3)) for _ in range(120)]
GRIETAS = [(rng.uniform(700, 1900), rng.uniform(800, 1040), rng.uniform(40, 120), rng.uniform(-0.6, 0.6)) for _ in range(26)]
COLORES = ["#ff6b8b", "#ffd23f", "#5ad1ff", "#7be07b", "#c77dff"]

PIEL, PIEL2, PELO = "#f6c7a1", "#e3a27c", "#5a3a2a"


# ================= piezas comunes =================
def fondo(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def motas(t, op=0.5):
    s = []
    for x, y, r, f, c in MOTAS:
        yy = (y - t * 20 * (1 + r / 10)) % (H + 40) - 20
        s.append(f"<circle cx='{x + 20 * math.sin(t * 0.6 + f):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='{COLORES[c]}' opacity='{op * (0.6 + 0.4 * math.sin(t * 2 + f)):.2f}'/>")
    return "".join(s)


def estrellas(t, op=1.0):
    return "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fffbe0' opacity='{op * (0.55 + 0.45 * math.sin(t * 2 + f)):.2f}'/>"
                   for x, y, r, f in ESTRELLAS)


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


def hexa(cx, cy, r, fill):
    pts = " ".join(f"{cx + r * math.cos(math.pi / 3 * i):.1f},{cy + r * math.sin(math.pi / 3 * i):.1f}" for i in range(6))
    return (f"<polygon points='{pts}' fill='{fill}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{r * 0.4:.1f}' fill='#c9a227' stroke='{INK}' stroke-width='4'/>")


def tuerca(x, y, s, t, ang=0.0, feliz=False, guino=False, saluda=0.0, mano_luz=0.0, llama=True):
    """Tuerca: robotito con cabeza-pantalla, ojos que parpadean, tuercas por orejas, antena y propulsor."""
    parp = 0.15 if (t % 3.4) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if llama:
        f = 1 + 0.25 * math.sin(t * 31) + 0.1 * math.sin(t * 17)
        g.append(f"<path d='M-26 96 Q0 {96 + 85 * f:.0f} 26 96 Z' fill='#ffb23f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M-12 98 Q0 {98 + 45 * f:.0f} 12 98 Z' fill='#fff3a8'/>")
    g.append(f"<rect x='-30' y='80' width='60' height='22' rx='8' fill='#8f9aa6' stroke='{INK}' stroke-width='6'/>")
    # brazos
    bl = 18 * math.sin(t * 2.5)
    g.append(f"<path d='M-58 30 Q-95 40 -108 {62 + bl:.0f}' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M-58 30 Q-95 40 -108 {62 + bl:.0f}' fill='none' stroke='#8f9aa6' stroke-width='8' stroke-linecap='round'/>"
             f"<circle cx='-108' cy='{62 + bl:.0f}' r='16' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    ra = lerp(20, -70, saluda) + saluda * 22 * math.sin(t * 9)
    hx, hy = 58 + 55 * math.cos(math.radians(ra)), 30 + 55 * math.sin(math.radians(ra))
    if mano_luz > 0:
        g.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='{40 + 25 * mano_luz:.0f}' fill='#fff3a8' opacity='{0.6 * mano_luz:.2f}'/>")
    g.append(f"<path d='M58 30 L{hx:.0f} {hy:.0f}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M58 30 L{hx:.0f} {hy:.0f}' stroke='#8f9aa6' stroke-width='8' stroke-linecap='round'/>"
             f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='16' fill='{mix('#ffd23f', '#fffbe0', mano_luz)}' stroke='{INK}' stroke-width='6'/>")
    # cuerpo
    g.append(f"<rect x='-62' y='0' width='124' height='90' rx='30' fill='#3fc1c9' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='0' cy='45' r='20' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>"
             f"<line x1='0' y1='45' x2='{12 * math.cos(t * 3):.1f}' y2='{45 + 12 * math.sin(t * 3):.1f}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # antena
    luz = 0.5 + 0.5 * math.sin(t * 5)
    g.append(f"<line x1='0' y1='-126' x2='{6 * math.sin(t * 3):.1f}' y2='-172' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
             f"<circle cx='{6 * math.sin(t * 3):.1f}' cy='-178' r='22' fill='#ff5a5a' opacity='{0.3 * luz:.2f}'/>"
             f"<circle cx='{6 * math.sin(t * 3):.1f}' cy='-178' r='13' fill='{mix('#ff5a5a', '#ffd0d0', luz)}' stroke='{INK}' stroke-width='5'/>")
    # cabeza
    g.append(hexa(-90, -64, 20, "#ffd23f") + hexa(90, -64, 20, "#ffd23f"))
    g.append(f"<rect x='-84' y='-130' width='168' height='132' rx='42' fill='#e8eef2' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='-66' y='-113' width='132' height='96' rx='28' fill='#1d2b3a' stroke='{INK}' stroke-width='5'/>")
    if feliz:
        g.append("".join(f"<path d='M{ex - 14} -62 Q{ex} -84 {ex + 14} -62' fill='none' stroke='#5ff0ff' stroke-width='8' stroke-linecap='round'/>" for ex in (-28, 28)))
    else:
        g.append("".join(f"<g transform='translate({ex},-68) scale(1,{parp})'><rect x='-12' y='-17' width='24' height='34' rx='12' fill='#5ff0ff'/>"
                         f"<circle cx='-4' cy='-7' r='5' fill='#fff'/></g>" for ex in (-28, 28)))
    g.append(f"<path d='M-20 -40 Q0 {-26 if feliz else -32} 20 -40' fill='none' stroke='#5ff0ff' stroke-width='6' stroke-linecap='round'/>"
             f"<circle cx='-48' cy='-38' r='8' fill='#ff8ab0' opacity='0.7'/><circle cx='48' cy='-38' r='8' fill='#ff8ab0' opacity='0.7'/>")
    g.append("</g>")
    return "".join(g)


# --- iconos de los sentidos (centrados en 0,0; radio ~70) ---
def ic_ojo(t):
    p = 0.12 if (t % 2.9) < 0.12 else 1
    return (f"<g transform='scale(1,{p})'><path d='M-70 0 Q0 -58 70 0 Q0 58 -70 0 Z' fill='#fff' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='{6 * math.sin(t):.1f}' r='27' fill='#3a8dff' stroke='{INK}' stroke-width='5'/><circle cx='{6 * math.sin(t):.1f}' r='12' fill='{INK}'/>"
            f"<circle cx='{6 * math.sin(t) - 8:.1f}' cy='-9' r='6' fill='#fff'/></g>")


def ic_oreja(t):
    return (f"<path d='M-12 -62 Q44 -68 48 -12 Q50 26 20 42 Q4 52 8 66 Q-14 76 -26 58 Q-36 38 -22 22 Q-46 -10 -42 -36 Q-36 -60 -12 -62 Z' fill='{PIEL}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-18 -34 Q18 -46 24 -12 Q26 10 4 16 Q-8 20 -6 34' fill='none' stroke='{PIEL2}' stroke-width='8' stroke-linecap='round'/>")


def ic_nariz(t):
    return (f"<path d='M0 -62 Q-10 0 -38 28 Q-50 54 -20 54 Q-8 44 0 50 Q8 44 20 54 Q50 54 38 28 Q10 0 0 -62 Z' fill='{PIEL}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<ellipse cx='-16' cy='40' rx='9' ry='6' fill='{PIEL2}'/><ellipse cx='16' cy='40' rx='9' ry='6' fill='{PIEL2}'/>")


def ic_boca(t):
    return (f"<path d='M-70 -14 Q0 -40 70 -14 Q40 50 0 52 Q-40 50 -70 -14 Z' fill='#8a1c2e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-55 -12 Q0 -24 55 -12 L50 0 L-50 0 Z' fill='#fff' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M-32 14 Q-36 {64 + 4 * math.sin(t * 4):.0f} 0 {66 + 4 * math.sin(t * 4):.0f} Q36 {64 + 4 * math.sin(t * 4):.0f} 32 14 Z' fill='#ff7f9a' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M0 20 L0 50' stroke='#d9506e' stroke-width='5' stroke-linecap='round'/>")


def ic_mano(t):
    s = [f"<g transform='rotate({8 * math.sin(t * 2):.1f})'>"]
    for i, (fx, l) in enumerate(((-30, 62), (-10, 74), (10, 72), (30, 60))):
        s.append(f"<rect x='{fx - 9}' y='{-l}' width='18' height='{l + 10}' rx='9' fill='{PIEL}' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='-40' y='-12' width='80' height='70' rx='26' fill='{PIEL}' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='-66' y='0' width='18' height='52' rx='9' fill='{PIEL}' stroke='{INK}' stroke-width='6' transform='rotate(-35,-57,40)'/>"
             f"<rect x='-38' y='-8' width='76' height='30' fill='{PIEL}'/></g>")
    return "".join(s)


ICONOS = [ic_ojo, ic_oreja, ic_boca, ic_nariz, ic_mano]


def burbuja_icono(x, y, s, t, i, luz=0.0):
    col = COLORES[i]
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"
            f"<circle r='{118 + 30 * luz:.0f}' fill='{col}' opacity='{0.25 + 0.3 * luz:.2f}'/>"
            f"<circle r='100' fill='{mix(col, '#ffffff', 0.55)}' stroke='{INK}' stroke-width='8'/>"
            f"{ICONOS[i](t)}</g>")


def cabeza(x, y, s, t, habla=0.0, sorpresa=0.0, rayos=0.0, extra=""):
    """Perfil de un niño mirando a la derecha (para el oído y el olfato)."""
    parp = 0.12 if (t % 3.9) < 0.13 else 1.0
    boca = habla * (0.5 + 0.5 * math.sin(t * 13)) if habla > 0 else 0
    ob = max(boca * 14, sorpresa * 16)
    cejas = -12 * sorpresa
    s_ = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    s_.append(f"<path d='M-170 700 L-150 300 Q-60 250 60 270 Q200 300 240 700 Z' fill='#4f8ef0' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
              f"<path d='M-70 280 L-70 180 L60 180 L60 280 Q0 300 -70 280 Z' fill='{PIEL}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
              f"<path d='M-80 270 Q0 300 70 272' fill='none' stroke='#ffffff' stroke-width='14' stroke-linecap='round'/>")
    s_.append(f"<path d='{CABEZA_D}' fill='{PIEL}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s_.append(extra)
    if rayos > 0:   # cráneo y oído interno, como en una radiografía
        s_.append(f"<g opacity='{rayos:.2f}'><path d='{CABEZA_D}' fill='#24304a' opacity='0.55'/>"
                  f"<path d='M-200 40 Q-205 -215 0 -228 Q175 -222 205 -80 Q215 -30 228 0 Q200 40 205 90 Q190 120 120 120 Q60 125 -20 110 Q-120 100 -200 40 Z' fill='none' stroke='#f4ead2' stroke-width='22' stroke-linejoin='round'/>"
                  f"<path d='M-20 -10 m-30 0 a30 30 0 1 1 60 0 a22 22 0 1 1 -44 0 a14 14 0 1 1 28 0 a7 7 0 1 1 -14 0' fill='none' stroke='#ffd23f' stroke-width='8' stroke-linecap='round'/></g>")
    else:
        s_.append(f"<path d='M-235 -30 Q-238 -255 0 -265 Q175 -260 218 -118 Q130 -168 40 -150 Q-60 -132 -120 -62 Q-158 -20 -172 50 Q-212 30 -235 -30 Z' fill='{PELO}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        s_.append(f"<g transform='translate(150,-68) scale(1,{parp})'><ellipse rx='22' ry='{26 + 6 * sorpresa:.0f}' fill='#fff' stroke='{INK}' stroke-width='6'/><circle cx='8' r='12' fill='{INK}'/><circle cx='4' cy='-5' r='4' fill='#fff'/></g>"
                  f"<path d='M118 {-110 + cejas:.0f} Q150 {-128 + cejas:.0f} 182 {-112 + cejas:.0f}' fill='none' stroke='{PELO}' stroke-width='11' stroke-linecap='round'/>"
                  f"<circle cx='160' cy='0' r='22' fill='#ff8ab0' opacity='0.45'/>")
        if ob > 1:
            s_.append(f"<ellipse cx='236' cy='70' rx='{8 + ob * 0.4:.0f}' ry='{ob:.0f}' fill='#7a1c2a' stroke='{INK}' stroke-width='5'/>")
        else:
            s_.append(f"<path d='M222 74 Q236 82 248 72' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # oreja (siempre por encima)
    s_.append(f"<path d='M-30 -70 Q20 -80 22 -10 Q22 40 -10 52 Q-40 60 -48 30 Q-60 -40 -30 -70 Z' fill='{PIEL}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
              f"<path d='M-22 -44 Q4 -46 4 -8 Q2 18 -18 24' fill='none' stroke='{PIEL2}' stroke-width='9' stroke-linecap='round'/>")
    s_.append("</g>")
    return "".join(s_)


CABEZA_D = ("M-150 230 L-150 150 Q-250 60 -232 -60 Q-205 -252 0 -262 Q188 -256 224 -96 L230 -44 Q234 -22 262 10 "
            "Q274 26 252 34 L238 38 Q246 54 240 64 Q248 76 242 88 Q236 106 214 108 Q212 150 172 170 Q112 190 60 184 L60 230 Z")


def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


# ================= capítulos =================
def esc_intro(t, dur, m):
    s = [fondo("fi", "#5b3cc4", "#ff7eb6"), motas(t, 0.6)]
    s.append(f"<ellipse cx='960' cy='1010' rx='1100' ry='170' fill='#3a2a8a' opacity='0.35'/>")
    # órbita de los cinco sentidos alrededor de Tuerca
    cx, cy = 960, 600
    for i in range(5):
        ap = 0.35 + 0.65 * seg(t, i * 0.15, 0.5 + i * 0.15)
        a = t * 0.45 + i * 2 * math.pi / 5
        x = cx + 580 * math.cos(a); y = cy + 220 * math.sin(a)
        esc = (0.95 + 0.2 * math.sin(a)) * ap * (1 + 0.15 * seg(t, m[2] + 0.3 + i * 0.2, m[2] + 0.7 + i * 0.2) * (1 - seg(t, m[2] + 1.2 + i * 0.2, m[2] + 1.8 + i * 0.2)))
        if math.sin(a) < 0 and ap > 0:
            s.append(burbuja_icono(x, y, esc, t, i, luz=0.5 + 0.5 * math.sin(t * 3 + i)))
    llega = seg(t, 0, 1.6)
    tx = lerp(240, 960, llega); ty = lerp(760, 560, llega) + 18 * math.sin(t * 2.4)
    if llega < 1:   # estela del propulsor
        for k in range(10):
            tk = max(0, t - k * 0.06); lk = seg(tk, 0, 1.6)
            s.append(f"<circle cx='{lerp(240, 960, lk) - 10:.0f}' cy='{lerp(760, 560, lk) + 120:.0f}' r='{22 - k * 2}' fill='#fff3a8' opacity='{0.6 - k * 0.05:.2f}'/>")
    s.append(tuerca(tx, ty, 1.05, t, ang=lerp(25, 0, llega) + 4 * math.sin(t * 1.7),
                    saluda=seg(t, m[1] - 0.2, m[1] + 0.4) * (1 - seg(t, m[1] + 2.5, m[1] + 3.2)) + seg(t, m[3], m[3] + 0.4),
                    feliz=t > m[3] + 1.2, guino=(m[2] + 2.2 < t < m[2] + 2.6)))
    for i in range(5):
        ap = 0.35 + 0.65 * seg(t, i * 0.15, 0.5 + i * 0.15)
        a = t * 0.45 + i * 2 * math.pi / 5
        x = cx + 580 * math.cos(a); y = cy + 220 * math.sin(a)
        esc = (0.95 + 0.2 * math.sin(a)) * ap * (1 + 0.15 * seg(t, m[2] + 0.3 + i * 0.2, m[2] + 0.7 + i * 0.2) * (1 - seg(t, m[2] + 1.2 + i * 0.2, m[2] + 1.8 + i * 0.2)))
        if math.sin(a) >= 0 and ap > 0:
            s.append(burbuja_icono(x, y, esc, t, i, luz=0.5 + 0.5 * math.sin(t * 3 + i)))
    s.append(destellos(960, 560, seg(t, 0.4, 1.8), 12, 300))
    s.append(destellos(960, 560, seg(t, m[3] + 1.2, m[3] + 2.6), 14, 360, "#ffffff"))
    return "".join(s)


def ojo_frontal(t, mira=0.0):
    s = [fondo("fo1", "#f9d2b0", "#efb58f")]
    s.append(f"<path d='M520 330 Q960 170 1400 330' fill='none' stroke='{PELO}' stroke-width='46' stroke-linecap='round'/>")
    s.append(f"<path d='M520 600 Q960 250 1400 600 Q960 900 520 600 Z' fill='{PIEL2}' opacity='0.5'/>")
    s.append("<defs><clipPath id='almendra'><path d='M580 600 Q960 330 1340 600 Q960 860 580 600 Z'/></clipPath>"
             "<radialGradient id='iris'><stop offset='0' stop-color='#1f5fbf'/><stop offset='0.6' stop-color='#3aa0ff'/><stop offset='1' stop-color='#1a4a9a'/></radialGradient></defs>")
    s.append(f"<path d='M580 600 Q960 330 1340 600 Q960 860 580 600 Z' fill='#fffdf8'/>")
    ix = 960 + 40 * math.sin(t * 0.7) * (1 - mira); iy = 600
    rayas = "".join(f"<line x1='{ix + 70 * math.cos(a):.0f}' y1='{iy + 70 * math.sin(a):.0f}' x2='{ix + 150 * math.cos(a):.0f}' y2='{iy + 150 * math.sin(a):.0f}' stroke='#9fd4ff' stroke-width='5' opacity='0.7'/>"
                    for a in np.linspace(0, 2 * math.pi, 28, endpoint=False))
    s.append(f"<g clip-path='url(#almendra)'><circle cx='{ix:.0f}' cy='{iy}' r='165' fill='url(#iris)' stroke='{INK}' stroke-width='8'/>{rayas}"
             f"<circle cx='{ix:.0f}' cy='{iy}' r='72' fill='#0d0d14'/>"
             f"<circle cx='{ix - 50:.0f}' cy='{iy - 50}' r='28' fill='#fff' opacity='0.9'/><circle cx='{ix + 40:.0f}' cy='{iy + 40}' r='12' fill='#fff' opacity='0.8'/></g>")
    s.append(f"<path d='M580 600 Q960 330 1340 600 Q960 860 580 600 Z' fill='none' stroke='{INK}' stroke-width='12' stroke-linejoin='round'/>")
    for i in range(9):   # pestañas
        k = (i + 0.5) / 9; x = lerp(640, 1280, k); y = 600 - 4 * 270 * k * (1 - k) * 0.97 - 2
        a = lerp(-60, 60, k)
        s.append(f"<path d='M{x:.0f} {y:.0f} l{40 * math.sin(math.radians(a)):.0f} {-44 * math.cos(math.radians(a)):.0f}' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    s.append(f"<path d='M600 640 Q960 840 1320 640' fill='none' stroke='{PIEL2}' stroke-width='10' stroke-linecap='round'/>")
    return "".join(s)


def corte_ojo(t, m, cx=900, cy=600):
    """Corte del ojo de lado: la luz entra por la izquierda y llega a la retina; el nervio óptico sale por detrás."""
    R = 290
    s = []
    na = math.radians(16)
    nx, ny = cx + R * math.cos(na), cy + R * math.sin(na)
    s.append(f"<path d='M{nx - 30:.0f} {ny - 40:.0f} Q{nx + 200:.0f} {ny - 60:.0f} 2000 {ny + 60:.0f} L2000 {ny + 150:.0f} Q{nx + 200:.0f} {ny + 60:.0f} {nx - 30:.0f} {ny + 40:.0f} Z' fill='#ffd36b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k in range(4):   # señales que viajan por el nervio hacia el cerebro
        p = ((t * 0.7 + k / 4) % 1)
        s.append(f"<circle cx='{lerp(nx + 20, 1950, p):.0f}' cy='{lerp(ny, ny + 105, p ** 1.6):.0f}' r='12' fill='#fff7c8' stroke='{INK}' stroke-width='3' opacity='{1 - p:.2f}'/>")
    s.append(f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='#fff5ec' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='{cx}' cy='{cy}' r='{R - 22}' fill='#ff8f7a' />")
    s.append(f"<circle cx='{cx}' cy='{cy}' r='{R - 40}' fill='#eaf6ff'/>")
    # córnea, iris y cristalino (delante, a la izquierda)
    s.append(f"<path d='M{cx - 238} {cy - 165} Q{cx - 395} {cy} {cx - 238} {cy + 165}' fill='#d6f0ff' fill-opacity='0.7' stroke='{INK}' stroke-width='8'/>")
    s.append(f"<rect x='{cx - 262}' y='{cy - 150}' width='26' height='88' rx='10' fill='#3a8dff' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='{cx - 262}' y='{cy + 62}' width='26' height='88' rx='10' fill='#3a8dff' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<ellipse cx='{cx - 205}' cy='{cy}' rx='36' ry='92' fill='#bfe6ff' stroke='{INK}' stroke-width='7'/>")
    # rayos de luz
    luz = seg(t, m[1] - 0.2, m[1] + 0.8)
    obj = seg(t, m[2] + 0.5, m[2] + 1.6)
    fx = lerp(cx + R - 42, cx + (R - 42) * math.cos(na), obj); fy = lerp(cy, cy + (R - 42) * math.sin(na), obj)
    for dy in (-70, 0, 70):
        s.append(f"<path d='M{cx - 600} {cy + dy * 1.6:.0f} L{cx - 205} {cy + dy:.0f} L{fx:.0f} {fy:.0f}' fill='none' stroke='#fff27a' stroke-width='12' opacity='{0.85 * luz:.2f}' stroke-linecap='round'/>")
    # células de la retina (no hay en el disco óptico)
    for ad in range(-118, 120, 5):
        if abs(ad - 16) < 8:
            continue
        a = math.radians(ad)
        x, y = cx + (R - 31) * math.cos(a), cy + (R - 31) * math.sin(a)
        d = math.hypot(x - fx, y - fy)
        on = luz * clamp(1 - d / 160) * (0.7 + 0.3 * math.sin(t * 8 + ad))
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='8' fill='{mix('#c2410c', '#fff27a', on)}' stroke='{INK}' stroke-width='3'/>")
    dx, dy_ = cx + (R - 31) * math.cos(na), cy + (R - 31) * math.sin(na)
    s.append(f"<ellipse cx='{dx:.0f}' cy='{dy_:.0f}' rx='20' ry='34' transform='rotate(16,{dx:.0f},{dy_:.0f})' fill='#3a1414' stroke='{INK}' stroke-width='5'/>")
    k = seg(t, m[3], m[3] + 0.5)
    if k > 0 and t < m[4] + 1:
        r = 62 + 8 * math.sin(t * 8)
        s.append(f"<circle cx='{dx:.0f}' cy='{dy_:.0f}' r='{r:.0f}' fill='none' stroke='#ff2d2d' stroke-width='10' stroke-dasharray='22 12' opacity='{k * (1 - seg(t, m[4], m[4] + 0.8)):.2f}'/>")
        s.append(destellos(dx, dy_, seg(t, m[3], m[3] + 1.5), 12, 160, "#ff8a8a"))
    return "".join(s), (dx, dy_)


def esc_vista(t, dur, m):
    corte = seg(t, m[1] - 0.7, m[1] + 0.2)
    s = []
    if corte < 1:
        s.append(ojo_frontal(t, mira=seg(t, m[0] + 1.0, m[0] + 2.0)))
        entra = seg(t, 0, 2.2); dentro = seg(t, m[1] - 1.8, m[1] - 0.6)
        tx = lerp(1700, 1220, entra) + lerp(0, -260, dentro); ty = 470 + 16 * math.sin(t * 2) + lerp(0, 130, dentro)
        s.append(tuerca(tx, ty, lerp(0.8, 0.12, dentro), t, ang=-8 * dentro, saluda=seg(t, 1.6, 2.2) * (1 - dentro)))
        if corte > 0:
            s.append(f"<rect width='{W}' height='{H}' fill='#1a0f2e' opacity='{corte:.2f}'/>")
    if corte > 0:
        s.append(f"<g opacity='{corte:.2f}'>")
        s.append(fondo("fo2", "#2b1b4f", "#5a2a6e"))
        s.append(motas(t, 0.25))
        derecha = seg(t, m[4] - 0.3, m[4] + 0.8)
        zz = 1 + 0.25 * seg(t, m[3] - 0.2, m[3] + 0.8) * (1 - derecha)
        dib, (dx, dy) = corte_ojo(t, m)
        sx = lerp(1.0, 0.74, derecha); ox = lerp(0, -330, derecha); oy = lerp(0, 30, derecha)
        s.append(f"<g transform='translate({ox:.0f},{oy:.0f}) translate({dx:.0f},{dy:.0f}) scale({sx * zz:.3f}) translate({-dx:.0f},{-dy:.0f})'>{dib}"
                 + tuerca(lerp(980, 1030, seg(t, m[2], m[2] + 1)), 520 + 10 * math.sin(t * 2), 0.42, t, ang=10, saluda=seg(t, m[2] + 0.4, m[2] + 1)) + "</g>")
        if derecha > 0:   # lo que ve el ojo: el hueco se rellena solo
            px, py = 1290, 330
            s.append(f"<g opacity='{derecha:.2f}' transform='translate({px},{py})'>"
                     f"<rect x='0' y='0' width='520' height='420' rx='34' fill='#8fd8ff' stroke='{INK}' stroke-width='{LW}'/>"
                     f"<circle cx='410' cy='100' r='48' fill='#ffe066' stroke='{INK}' stroke-width='6'/>"
                     f"<path d='M0 300 Q140 230 280 280 T520 260 L520 386 Q520 420 486 420 L34 420 Q0 420 0 386 Z' fill='#7be07b' stroke='{INK}' stroke-width='6'/>"
                     + "".join(f"<g transform='translate({fx},{fy})'><line x1='0' y1='0' x2='0' y2='40' stroke='#3a9a3a' stroke-width='6'/>"
                               f"<circle r='16' fill='{c}' stroke='{INK}' stroke-width='4'/><circle r='6' fill='#ffe066'/></g>"
                               for fx, fy, c in ((90, 330, '#ff6b8b'), (190, 350, '#c77dff'), (360, 340, '#ff6b8b'), (450, 360, '#ffd23f')))
                     + "</g>")
            rell = seg(t, m[4] + 2.2, m[4] + 3.6)
            s.append(f"<circle cx='{px + 250}' cy='{py + 230}' r='70' fill='#0d0d14' opacity='{derecha * (1 - rell):.2f}'/>")
            for i in range(6):   # pinceladas mágicas del cerebro
                a = t * 5 + i
                s.append(f"<circle cx='{px + 250 + 55 * math.cos(a):.0f}' cy='{py + 230 + 55 * math.sin(a):.0f}' r='9' fill='#fff6a8' stroke='{INK}' stroke-width='2' "
                         f"opacity='{seg(t, m[4] + 1.6, m[4] + 2.2) * (1 - seg(t, m[4] + 3.6, m[4] + 4.2)):.2f}'/>")
            s.append(destellos(px + 250, py + 230, seg(t, m[4] + 3.2, m[4] + 4.6), 10, 150))
        s.append("</g>")
    return "".join(s)


def esc_oido(t, dur, m):
    s = [fondo("fd1", "#ffe8b8", "#ffc98a")]
    for i in range(9):
        s.append(f"<rect x='{i * 230 - 40}' y='0' width='90' height='880' fill='#ffd79c' opacity='0.6'/>")
    s.append(f"<rect x='0' y='860' width='{W}' height='220' fill='#c98a5a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 930 L{W} 930 M0 1000 L{W} 1000' stroke='#b07448' stroke-width='6'/>")
    hx, hy, hs = 700, 560, 1.0
    habla = 1.0 if (m[2] - 0.2 < t < m[5] - 0.6) else 0.0
    mx, my = hx + 245 * hs, hy + 72 * hs      # boca
    ox, oy = hx - 10 * hs, hy - 10 * hs       # oído
    aire = seg(t, m[2] + 0.2, m[2] + 0.8) * (1 - seg(t, m[5] - 0.6, m[5]))
    # ondas por el aire (detrás de la cabeza)
    if aire > 0:
        for k in range(5):
            p = (t * 0.55 + k / 5) % 1
            r = 40 + p * 900
            s.append(f"<circle cx='{mx:.0f}' cy='{my:.0f}' r='{r:.0f}' fill='none' stroke='#3a8dff' stroke-width='{12 * (1 - p) + 3:.0f}' opacity='{aire * (1 - p) * 0.9:.2f}'/>")
    rx_ = seg(t, m[3] - 0.2, m[3] + 0.6) * (1 - seg(t, m[5] - 0.4, m[5] + 0.3))
    sorpresa = seg(t, m[5] + 0.6, m[5] + 1.2)
    hueso = ""
    if rx_ > 0:
        anillos = []
        for k in range(4):
            p = (t * 0.8 + k / 4) % 1
            anillos.append(f"<circle cx='245' cy='72' r='{30 + p * 320:.0f}' fill='none' stroke='#ff8a3d' stroke-width='{14 * (1 - p) + 4:.0f}' opacity='{rx_ * (1 - p):.2f}'/>")
        hueso = ("<defs><clipPath id='cab'><path d='" + CABEZA_D + "'/></clipPath></defs>"
                 f"<g clip-path='url(#cab)'>{''.join(anillos)}</g>")
    s.append(cabeza(hx, hy, hs, t, habla=habla, sorpresa=sorpresa, rayos=rx_, extra=hueso))
    llega = aire * (0.5 + 0.5 * math.sin(t * 3.4))
    if aire > 0 or rx_ > 0:
        s.append(f"<circle cx='{ox:.0f}' cy='{oy:.0f}' r='{50 + 20 * llega:.0f}' fill='{'#ff8a3d' if rx_ > 0.5 else '#5ad1ff'}' opacity='{0.25 * max(aire, rx_):.2f}'/>")
    # Tuerca con la grabadora
    tx = lerp(2100, 1560, seg(t, m[0] + 0.5, m[1])); ty = 470 + 14 * math.sin(t * 2)
    s.append(tuerca(tx, ty, 0.8, t, ang=-5, feliz=sorpresa > 0.5, guino=(m[5] + 2.2 < t < m[5] + 2.6)))
    px, py = tx - 120, ty + 70
    graba = seg(t, m[4] + 0.4, m[4] + 1.0)
    play = seg(t, m[5] - 0.3, m[5] + 0.2)
    s.append(f"<g transform='translate({px:.0f},{py:.0f}) rotate(-12)'>"
             f"<rect x='-55' y='-95' width='110' height='190' rx='20' fill='#2b2f3a' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='-42' y='-78' width='84' height='140' rx='10' fill='{mix('#3a4660', '#bfe9ff', max(graba, play) * 0.6)}'/>"
             + "".join(f"<rect x='{-34 + i * 12}' y='{-8 - 30 * abs(math.sin(t * 7 + i)) * max(graba, play):.0f}' width='7' height='{16 + 60 * abs(math.sin(t * 7 + i)) * max(graba, play):.0f}' rx='3' fill='#3a8dff'/>" for i in range(6))
             + f"<circle cx='0' cy='78' r='9' fill='{'#ff3b3b' if graba > 0 and play < 0.5 else '#5ff0a0'}'/></g>")
    if play > 0:
        for k in range(4):
            p = (t * 0.6 + k / 4) % 1
            r = 30 + p * 650
            s.append(f"<path d='M{px - r * 0.5:.0f} {py - r * 0.87:.0f} A{r:.0f} {r:.0f} 0 0 0 {px - r * 0.5:.0f} {py + r * 0.87:.0f}' fill='none' stroke='#3a8dff' stroke-width='{10 * (1 - p) + 3:.0f}' opacity='{play * (1 - p):.2f}' stroke-linecap='round'/>")
        s.append(destellos(px, py, seg(t, m[5] + 0.2, m[5] + 1.6), 12, 200))
    if sorpresa > 0:   # gotas de sorpresa
        for i, (dx, dy) in enumerate(((140, -230), (190, -200), (225, -150))):
            s.append(f"<path transform='translate({hx + dx},{hy + dy - 8 * math.sin(t * 6 + i):.0f}) rotate({-30 + i * 25})' d='M0 -22 L6 10 L-6 10 Z' fill='#ff8a3d' stroke='{INK}' stroke-width='4' opacity='{sorpresa:.2f}'/>")
    return "".join(s)


def sabor(i, t):
    """0 dulce (terrón de azúcar), 1 salado (sal), 2 ácido (limón), 3 amargo (café), en 0,0."""
    if i == 0:
        return (f"<path d='M-36 -10 L0 -30 L36 -10 L36 30 L0 50 L-36 30 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                f"<path d='M-36 -10 L0 10 L36 -10 M0 10 L0 50' fill='none' stroke='{INK}' stroke-width='5'/><path d='M-36 -10 L0 10 L0 50 L-36 30 Z' fill='#f0e6f5'/>"
                f"<path d='M-36 -10 L0 10 L36 -10 M0 10 L0 50' fill='none' stroke='{INK}' stroke-width='5'/>")
    if i == 1:
        return "".join(f"<rect x='{x - 11}' y='{y - 11}' width='22' height='22' transform='rotate({r},{x},{y})' fill='#f4fbff' stroke='{INK}' stroke-width='4'/>"
                       for x, y, r in ((-26, 20, 10), (0, 4, 35), (24, 22, -15), (-6, 34, 50), (16, -10, 20), (-22, -6, -25)))
    if i == 2:
        return (f"<circle r='46' fill='#ffe14d' stroke='{INK}' stroke-width='7'/><circle r='34' fill='#fff3a0'/>"
                + "".join(f"<path d='M0 0 L{32 * math.cos(a):.0f} {32 * math.sin(a):.0f}' stroke='#ffe14d' stroke-width='6'/>" for a in np.linspace(0, 2 * math.pi, 8, endpoint=False))
                + f"<circle r='6' fill='#fff'/>")
    return (f"<ellipse rx='34' ry='46' fill='#6b3e22' stroke='{INK}' stroke-width='7' transform='rotate(20)'/>"
            f"<path d='M-8 -40 Q12 0 -6 40' fill='none' stroke='{INK}' stroke-width='6' transform='rotate(20)'/>")


def esc_gusto(t, dur, m):
    s = [fondo("fg1", "#4a0f1c", "#8a2236")]
    # paladar y dientes de arriba, campanilla al fondo
    s.append(f"<path d='M0 0 L{W} 0 L{W} 250 Q960 330 0 250 Z' fill='#ff9fb0' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M930 300 Q930 {440 + 8 * math.sin(t * 2):.0f} 960 {450 + 8 * math.sin(t * 2):.0f} Q990 {440 + 8 * math.sin(t * 2):.0f} 990 300 Z' fill='#ff7f9a' stroke='{INK}' stroke-width='7'/>")
    for i in range(12):
        x = 180 + i * 140; y = 250 + 0.000085 * (x - 960) ** 2 * -1 + 70
        s.append(f"<rect x='{x - 58}' y='{y - 60:.0f}' width='116' height='{120 + (25 if i in (5, 6) else 0)}' rx='34' fill='#fffdf5' stroke='{INK}' stroke-width='7'/>")
    # lengua
    s.append(f"<path d='M-20 1100 L-20 820 Q320 640 960 650 Q1600 640 1940 820 L1940 1100 Z' fill='#ff7f9a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M960 660 Q948 860 960 1090' fill='none' stroke='#d9506e' stroke-width='12' stroke-linecap='round'/>")
    oro = seg(t, m[5], m[5] + 3)
    for x, f, r in PAPILAS:
        yb = 820 - 170 * (1 - ((x - 960) / 980) ** 2)
        y = yb + 30 + f * (1080 - yb)
        on = clamp((oro * 1400 - abs(x - 960)) / 200)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{mix('#f25f80', '#ffd23f', on)}' opacity='0.9'/>")
    # los cuatro sabores caen sobre la lengua
    pos = [(380, 760), (720, 705), (1200, 705), (1540, 760)]
    col = ["#ff8ad8", "#bfe9ff", "#ffe14d", "#c08a5a"]
    flash = seg(t, m[2] - 0.6, m[2]) * (1 - seg(t, m[4] - 0.4, m[4] + 0.1))
    for i, (x, y) in enumerate(pos):
        c = seg(t, m[1] - 0.3 + i * 0.6, m[1] + 0.4 + i * 0.6)
        if c <= 0:
            continue
        yy = lerp(-120, y, c) + 6 * math.sin(t * 3 + i)
        if c >= 1:
            s.append(f"<ellipse cx='{x}' cy='{y + 30}' rx='{110 + 10 * math.sin(t * 4 + i):.0f}' ry='40' fill='{col[i]}' opacity='0.55'/>")
        s.append(f"<g transform='translate({x},{yy:.0f}) scale(1.3)'>{sabor(i, t)}</g>")
    # Tuerca
    lado = seg(t, m[2] - 0.6, m[2] + 0.4) * (1 - seg(t, m[4] - 0.6, m[4] + 0.2))
    tx = lerp(lerp(-200, 960, seg(t, 0, 2.2)), 1640, lado); ty = 520 + 14 * math.sin(t * 2.2)
    feliz = t > m[4] + 0.3
    # recuerdo: Tokio, 1908 (en tonos sepia)
    if flash > 0:
        r = 520 * ease(flash)
        s.append(f"<defs><clipPath id='rec'><circle cx='860' cy='560' r='{r:.0f}'/></clipPath></defs>")
        s.append(f"<g clip-path='url(#rec)'><rect x='300' y='0' width='1200' height='1080' fill='#f0dcb4'/>"
                 f"<rect x='300' y='0' width='1200' height='1080' fill='#e0c69a' opacity='0.5'/>"
                 f"<rect x='300' y='760' width='1200' height='400' fill='#a87a4a' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M380 300 L380 700 M380 300 L620 300 L620 700 M380 500 L620 500' stroke='#b89466' stroke-width='14' fill='none'/>")
        for k in range(4):   # vapor
            p = (t * 0.4 + k / 4) % 1
            s.append(f"<path d='M{700 + k * 40} {650 - p * 260:.0f} q20 -30 0 -60 q-20 -30 0 -60' fill='none' stroke='#fffaf0' stroke-width='12' stroke-linecap='round' opacity='{0.8 * (1 - p):.2f}'/>")
        s.append(f"<path d='M600 690 Q600 830 760 840 Q920 830 920 690 Z' fill='#5a2a1a' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<ellipse cx='760' cy='690' rx='160' ry='34' fill='#d9b56a' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M650 690 Q700 670 740 692 Q790 712 850 686' fill='none' stroke='#2f5a2a' stroke-width='18' stroke-linecap='round'/>"
                 f"<path d='M520 760 Q560 740 600 760 Q640 780 700 756 Q680 790 620 790 Q560 792 520 760 Z' fill='#2f5a2a' stroke='{INK}' stroke-width='6'/>")
        cr = seg(t, m[3] + 0.3, m[3] + 2.0)
        s.append(f"<path d='M1060 460 L1060 560 L990 720 Q980 760 1020 765 L1200 765 Q1240 760 1230 720 L1160 560 L1160 460 Z' fill='#e8f6ff' fill-opacity='0.8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<rect x='1046' y='440' width='128' height='26' rx='10' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M1000 715 L1220 715 Q1230 760 1200 762 L1020 762 Q992 760 1000 715 Z' fill='#d9b56a' opacity='0.8'/>")
        for i in range(7):
            ang = i * 51
            s.append(f"<g transform='translate({1040 + i * 26},{740 - (i % 3) * 18}) rotate({ang + t * 30:.0f}) scale({cr:.2f})'><path d='M0 -16 L10 0 L0 16 L-10 0 Z' fill='#fff6a8' stroke='{INK}' stroke-width='4'/></g>")
        s.append(destellos(1110, 700, seg(t, m[3] + 1.0, m[3] + 2.6), 10, 150))
        s.append(f"<rect x='300' y='0' width='1200' height='1080' fill='#8a5a20' opacity='0.12'/></g>")
        s.append(f"<circle cx='860' cy='560' r='{r:.0f}' fill='none' stroke='#fff3d6' stroke-width='16'/>"
                 f"<circle cx='860' cy='560' r='{r:.0f}' fill='none' stroke='{INK}' stroke-width='6'/>")
    # gota dorada de umami
    gota = seg(t, m[4] - 0.2, m[4] + 0.6)
    if gota > 0:
        if gota < 1:
            gy = lerp(380, 690, gota)
            s.append(f"<path transform='translate(960,{gy:.0f}) scale(1.4)' d='M0 -40 Q30 0 22 18 Q12 40 0 40 Q-12 40 -22 18 Q-30 0 0 -40 Z' fill='#ffc93d' stroke='{INK}' stroke-width='6'/>")
        else:
            k = seg(t, m[4] + 0.6, m[4] + 2.0)
            s.append(f"<ellipse cx='960' cy='720' rx='{140 + 360 * k:.0f}' ry='{50 + 120 * k:.0f}' fill='#ffd23f' opacity='{0.65 - 0.3 * k:.2f}'/>")
            s.append(f"<g transform='translate(960,700) scale({1 + 0.1 * math.sin(t * 5):.2f})'><circle r='70' fill='#ffd23f' stroke='{INK}' stroke-width='8'/>"
                     f"<path d='M0 -40 L11 -12 L40 -12 L17 6 L26 36 L0 18 L-26 36 L-17 6 L-40 -12 L-11 -12 Z' fill='#fff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
            s.append(destellos(960, 700, seg(t, m[4] + 0.6, m[4] + 2.2), 14, 360))
    s.append(tuerca(tx, ty, 0.8, t, ang=4 * math.sin(t * 1.6), feliz=feliz, saluda=seg(t, m[4] + 0.6, m[4] + 1.2) * (1 - seg(t, m[5], m[5] + 0.6))))
    return "".join(s)


def tiburon(x, y, s, t):
    c = 10 * math.sin(t * 4)
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-150 0 L-215 {-60 + c:.0f} L-200 0 L-215 {55 + c:.0f} Z' fill='#7c8ea3' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-40 -40 L-10 -105 L30 -42 Z' fill='#7c8ea3' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-160 0 Q-60 -60 90 -40 Q170 -25 190 5 Q150 40 60 45 Q-60 50 -160 0 Z' fill='#8fa3b8' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
            f"<path d='M-120 14 Q0 48 170 14 Q150 40 60 45 Q-60 50 -120 14 Z' fill='#eef3f7'/>"
            f"<path d='M10 30 L-20 80 L40 40 Z' fill='#7c8ea3' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<circle cx='120' cy='-10' r='9' fill='{INK}'/><circle cx='117' cy='-13' r='3' fill='#fff'/>"
            f"<path d='M70 -10 q-6 16 0 30 M55 -10 q-6 16 0 30 M40 -10 q-6 16 0 30' fill='none' stroke='{INK}' stroke-width='4'/></g>")


def esc_olfato(t, dur, m):
    nub = seg(t, 0.3, 3.0)
    s = [fondo("fl1", mix("#7fd3ff", "#7c8aa0", nub), mix("#e3f7ff", "#c9d3dc", nub))]
    s.append(f"<path d='M-50 720 Q300 600 700 690 Q1100 590 1500 680 Q1750 630 1980 700 L1980 820 L-50 820 Z' fill='#8bbf6a' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M-20 1100 L-20 790 Q500 770 960 800 Q1500 770 1940 790 L1940 1100 Z' fill='{mix('#d9a066', '#a8764a', seg(t, m[0] + 2, m[1]))}' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, l, a in GRIETAS:
        s.append(f"<path d='M{x:.0f} {y:.0f} l{l * math.cos(a):.0f} {l * math.sin(a) * 0.3:.0f} l{l * 0.4:.0f} {-l * 0.15:.0f}' fill='none' stroke='#8a5a34' stroke-width='5' stroke-linecap='round'/>")
    for i, (cx, cy, sc) in enumerate(((400, 230, 1.6), (1000, 170, 1.9), (1560, 250, 1.5))):
        dx = 40 * math.sin(t * 0.3 + i)
        s.append(f"<g transform='translate({cx + dx:.0f},{lerp(cy - 200, cy, nub):.0f}) scale({sc})' opacity='{nub:.2f}'>"
                 f"<path d='M-110 40 Q-110 -10 -60 -8 Q-50 -60 10 -52 Q50 -90 100 -40 Q150 -40 140 40 Z' fill='#d7dee6' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    llueve = seg(t, m[0] + 1.5, m[0] + 2.5)
    if llueve > 0:
        for u, v, sp in LLUVIA:
            y = (v * 1100 + t * 900 * sp) % 1100 - 100
            x = 600 + u * 1400 - (y * 0.15)
            s.append(f"<path d='M{x:.0f} {y:.0f} l-8 40' stroke='#4f7fb8' stroke-width='5' stroke-linecap='round' opacity='{0.7 * llueve:.2f}'/>")
        for i in range(12):   # salpicaduras
            p = (t * 1.3 + i / 12) % 1
            x = 700 + (i * 137) % 1200; y = 830 + (i * 53) % 180
            s.append(f"<ellipse cx='{x}' cy='{y}' rx='{8 + 30 * p:.0f}' ry='{3 + 8 * p:.0f}' fill='none' stroke='#cfe8ff' stroke-width='4' opacity='{llueve * (1 - p):.2f}'/>")
    # niño que huele
    hx, hy, hs = 430, 560, 0.85
    nx, ny = hx + 262 * hs, hy + 10 * hs
    super_ = seg(t, m[4] - 0.2, m[4] + 0.6)
    olor = seg(t, m[1] - 0.6, m[1] + 0.6)
    s.append(cabeza(hx, hy, hs, t, sorpresa=0.6 * super_))
    if olor > 0:
        for k in range(26):
            p = (t * 0.22 + k / 26) % 1
            gx = 850 + (k * 211) % 1000
            x0, y0 = gx, 840; x2, y2 = nx + 10, ny + 20
            x1, y1 = (gx + nx) / 2 + 120 * math.sin(k), 560 - 80 * (k % 3)
            x = (1 - p) ** 2 * x0 + 2 * (1 - p) * p * x1 + p * p * x2
            y = (1 - p) ** 2 * y0 + 2 * (1 - p) * p * y1 + p * p * y2
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{12 - 6 * p:.1f}' fill='#8ff0c0' stroke='#3aa07a' stroke-width='3' opacity='{olor * min(1, p * 5) * 0.85:.2f}'/>")
        s.append(f"<circle cx='{nx:.0f}' cy='{ny + 10:.0f}' r='{38 + 30 * super_ + 6 * math.sin(t * 6):.0f}' fill='#8ff0c0' opacity='{0.25 * olor + 0.3 * super_:.2f}'/>")
        s.append(destellos(nx, ny + 10, seg(t, m[4], m[4] + 1.6), 12, 170))
    # lupa con las bacterias del suelo
    lupa = seg(t, m[2] - 0.2, m[2] + 0.5) * (1 - seg(t, m[3] + 1.0, m[3] + 1.6))
    if lupa > 0:
        bx, by = 1380, 470
        s.append(f"<path d='M1300 880 L{bx - 40} {by + 160}' stroke='{INK}' stroke-width='8' stroke-dasharray='14 10' opacity='{lupa:.2f}'/>")
        s.append(f"<g opacity='{lupa:.2f}'><defs><clipPath id='lp'><circle cx='{bx}' cy='{by}' r='190'/></clipPath></defs>"
                 f"<g clip-path='url(#lp)'><rect x='{bx - 200}' y='{by - 200}' width='400' height='400' fill='#7a4e2e'/>"
                 + "".join(f"<circle cx='{bx - 180 + (i * 67) % 360}' cy='{by - 170 + (i * 113) % 340}' r='{10 + i % 4 * 6}' fill='#9a6a42'/>" for i in range(14)))
        for b in range(3):   # filamentos ramificados (Streptomyces)
            ox, oy = bx - 120 + b * 110, by + 120 - b * 60
            ram = f"M{ox} {oy} q40 -60 90 -70 M{ox + 45} {oy - 48} q10 -50 50 -80 M{ox + 20} {oy - 20} q-40 -30 -50 -80"
            mov = 4 * math.sin(t * 2 + b)
            s.append(f"<path d='{ram}' transform='translate(0,{mov:.1f})' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                     f"<path d='{ram}' transform='translate(0,{mov:.1f})' fill='none' stroke='#9be36a' stroke-width='7' stroke-linecap='round'/>")
        for k in range(8):
            p = (t * 0.5 + k / 8) % 1
            s.append(f"<circle cx='{bx - 140 + k * 40}' cy='{by + 100 - p * 280:.0f}' r='9' fill='#8ff0c0' stroke='#3aa07a' stroke-width='3' opacity='{1 - p:.2f}'/>")
        s.append(f"</g><circle cx='{bx}' cy='{by}' r='190' fill='none' stroke='{INK}' stroke-width='14'/><circle cx='{bx}' cy='{by}' r='178' fill='none' stroke='#fff' stroke-width='5' opacity='0.6'/></g>")
    # comparación con el tiburón
    tib = seg(t, m[4] - 0.3, m[4] + 0.5)
    if tib > 0:
        bx, by = 1430, 470
        s.append(f"<g opacity='{tib:.2f}' transform='translate({bx},{by}) scale({0.6 + 0.4 * ease(tib):.2f})'>"
                 f"<circle r='200' fill='#2a7fc0' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle r='200' fill='none' stroke='#fff' stroke-width='6' opacity='0.5' transform='scale(0.94)'/>"
                 + tiburon(-10, 20 + 10 * math.sin(t * 1.5), 0.75, t)
                 + f"<path transform='translate(135,-90)' d='M0 -22 Q16 0 12 10 Q6 22 0 22 Q-6 22 -12 10 Q-16 0 0 -22 Z' fill='#e8382f' stroke='{INK}' stroke-width='4'/>"
                 + "".join(f"<circle cx='{-120 + i * 50}' cy='{-110 - (t * 60 + i * 40) % 80:.0f}' r='6' fill='#cfeeff' opacity='0.7'/>" for i in range(5))
                 + f"<path d='M100 -150 Q110 -170 120 -150 M130 -160 Q140 -180 150 -160' fill='none' stroke='#fff' stroke-width='6' stroke-linecap='round'/>"
                 + "</g>")
    # Tuerca
    tx = lerp(2100, 1660, seg(t, 0.5, 2.8)) - lerp(0, 1040, seg(t, m[4] - 0.6, m[4] + 0.6)) * 0 ; ty = 620 + 14 * math.sin(t * 2)
    if tib > 0 or lupa > 0:
        tx = lerp(tx, 1780, max(tib, lupa)); ty = lerp(ty, 760, max(tib, lupa))
    s.append(tuerca(tx, ty, lerp(0.7, 0.55, max(tib, lupa)), t, ang=-6, mano_luz=seg(t, m[5] + 0.6, m[5] + 1.4), saluda=seg(t, m[5], m[5] + 0.6)))
    return "".join(s)


def dedo(x, y, w, l, t, luz=0.0):
    """Dedo índice visto por la yema, apuntando hacia abajo; la punta en (x, y)."""
    r = w / 2
    s = [f"<g transform='translate({x:.1f},{y:.1f})'>"]
    if luz > 0:
        for k in range(3):
            p = (t * 0.9 + k / 3) % 1
            s.append(f"<ellipse cx='0' cy='{-r * 0.2:.0f}' rx='{r * (0.9 + 0.9 * p):.0f}' ry='{r * (0.25 + 0.35 * p):.0f}' fill='none' stroke='#fff27a' stroke-width='{8 + r * 0.03:.0f}' opacity='{luz * (1 - p):.2f}'/>")
    s.append(f"<path d='M{-r:.0f} {-l:.0f} L{-r:.0f} {-r:.0f} A{r:.0f} {r:.0f} 0 0 0 {r:.0f} {-r:.0f} L{r:.0f} {-l:.0f} Z' fill='{PIEL}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k in range(1, 8):   # huella dactilar
        rx, ry = r * 0.12 * k, r * 0.1 * k
        s.append(f"<ellipse cx='0' cy='{-r * 0.95:.0f}' rx='{rx:.0f}' ry='{ry:.0f}' fill='none' stroke='{PIEL2}' stroke-width='{max(3, r * 0.035):.0f}'/>")
    for k in (1.9, 2.05, 3.4, 3.55):   # pliegues de los nudillos
        s.append(f"<path d='M{-r * 0.6:.0f} {-r * k:.0f} Q0 {-r * k + r * 0.12:.0f} {r * 0.6:.0f} {-r * k:.0f}' fill='none' stroke='{PIEL2}' stroke-width='{max(3, r * 0.05):.0f}' stroke-linecap='round'/>")
    s.append("</g>")
    return "".join(s)


def tierra(cx, cy, r, t):
    off = (t * 25) % 1200
    cont = ""
    for k in range(-1, 2):
        b = cx - r + k * 1200 * r / 300 - off * r / 300
        sc = r / 300
        cont += (f"<path transform='translate({b:.0f},{cy - r:.0f}) scale({sc:.3f})' d='M120 120 Q200 60 300 110 Q360 150 330 230 Q280 300 210 270 Q140 250 120 190 Z "
                 f"M420 330 Q500 290 560 350 Q600 430 540 500 Q480 540 450 470 Q400 400 420 330 Z M80 380 Q140 350 200 400 Q230 470 170 510 Q100 520 80 450 Z "
                 f"M700 140 Q820 100 900 170 Q940 260 860 300 Q760 320 720 250 Z M950 380 Q1050 360 1100 430 Q1080 520 990 520 Q930 470 950 380 Z' fill='#5fc46a' stroke='{INK}' stroke-width='{6 / sc:.1f}'/>")
    return (f"<circle cx='{cx}' cy='{cy}' r='{r * 1.08:.0f}' fill='#7fd3ff' opacity='0.35'/>"
            f"<defs><clipPath id='tierra'><circle cx='{cx}' cy='{cy}' r='{r}'/></clipPath></defs>"
            f"<g clip-path='url(#tierra)'><circle cx='{cx}' cy='{cy}' r='{r}' fill='#2a8fe0'/>{cont}"
            + "".join(f"<path d='M{cx - r + ((i * 260 + t * 40) % (2 * r + 300)) - 150:.0f} {cy - r * 0.6 + i * r * 0.35:.0f} q40 -20 80 0 q30 -15 60 0' fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.85'/>" for i in range(4))
            + f"<circle cx='{cx + r * 0.3:.0f}' cy='{cy + r * 0.3:.0f}' r='{r:.0f}' fill='#0a2a5a' opacity='0.25'/></g>"
            f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")


def esc_tacto(t, dur, m):
    espacio = seg(t, m[3] - 0.5, m[3] + 0.3)
    s = []
    if espacio < 1:
        s.append(fondo("ft1", "#d8f5ec", "#a8e3d0"))
        s.append(f"<rect x='0' y='760' width='{W}' height='320' fill='#d9a066' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M0 820 L{W} 820 M0 900 L{W} 900 M0 990 L{W} 990' stroke='#c08a50' stroke-width='6'/>")
        s.append(f"<rect x='980' y='700' width='720' height='62' rx='12' fill='#bfe9ff' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(30):
            s.append(f"<path d='M{1000 + i * 23} 712 q6 -3 12 0' stroke='#8fc8e8' stroke-width='3' fill='none'/>")
        baja = seg(t, 0, 2.0)
        fx = 1340 + 180 * math.sin(t * 1.3) * seg(t, 2.0, 3.0)
        fy = lerp(200, 700, baja)
        toca = seg(t, m[2] - 0.2, m[2] + 0.4) * (0.6 + 0.4 * math.sin(t * 8))
        s.append(dedo(fx, fy, 210, 900, t, luz=toca))
        if toca > 0:
            s.append(destellos(fx, 700, seg(t, m[2], m[2] + 1.5), 10, 180))
        lupa = seg(t, m[1] - 0.2, m[1] + 0.6)
        if lupa > 0:
            bx, by = 560, 520
            s.append(f"<path d='M{fx - 60:.0f} 700 L{bx + 150} {by + 120}' stroke='{INK}' stroke-width='8' stroke-dasharray='14 10' opacity='{lupa:.2f}'/>")
            pelo = seg(t, m[2] + 1.2, m[2] + 2.2)
            amp = 6
            ola = "".join(f"L{bx - 220 + k * 8} {by + 60 + amp * math.sin(k * 0.9 + t * 0):.1f} " for k in range(56))
            s.append(f"<g opacity='{lupa:.2f}'><defs><clipPath id='lt'><circle cx='{bx}' cy='{by}' r='210'/></clipPath></defs>"
                     f"<g clip-path='url(#lt)'><rect x='{bx - 220}' y='{by - 220}' width='440' height='440' fill='#eaf8ff'/>"
                     f"<path d='M{bx - 220} {by + 60} {ola} L{bx + 230} {by + 230} L{bx - 230} {by + 230} Z' fill='#bfe9ff' stroke='{INK}' stroke-width='6'/>"
                     f"<path d='M{bx - 230} {by - 230} L{bx + 230} {by - 230} L{bx + 230} {by - 10 + 6 * math.sin(t * 2):.0f} "
                     + "".join(f"Q{bx + 230 - k * 46 - 23} {by + 12 + 6 * math.sin(t * 2):.0f} {bx + 230 - (k + 1) * 46} {by - 10 + 6 * math.sin(t * 2):.0f} " for k in range(10))
                     + f"Z' fill='{PIEL}' stroke='{INK}' stroke-width='6'/>")
            if pelo > 0:
                s.append(f"<rect x='{lerp(bx + 260, bx + 40, pelo):.0f}' y='{by - 220}' width='400' height='440' fill='#7a4a2a' stroke='{INK}' stroke-width='8'/>"
                         f"<path d='M{lerp(bx + 260, bx + 40, pelo) + 40:.0f} {by - 220} L{lerp(bx + 260, bx + 40, pelo) + 40:.0f} {by + 220}' stroke='#9a6a42' stroke-width='14'/>")
            fl = seg(t, m[2], m[2] + 0.6)
            s.append(f"<path d='M{bx - 60} {by + 35} L{bx - 60} {by + 90} M{bx - 72} {by + 47} L{bx - 60} {by + 35} L{bx - 48} {by + 47} M{bx - 72} {by + 78} L{bx - 60} {by + 90} L{bx - 48} {by + 78}' "
                     f"fill='none' stroke='#ff2d2d' stroke-width='6' stroke-linecap='round' opacity='{fl:.2f}'/>")
            s.append(f"</g><circle cx='{bx}' cy='{by}' r='210' fill='none' stroke='{INK}' stroke-width='16'/><circle cx='{bx}' cy='{by}' r='196' fill='none' stroke='#fff' stroke-width='5' opacity='0.7'/></g>")
        tx = lerp(-200, 260, seg(t, 0.3, 2.4)); ty = 740 + 10 * math.sin(t * 2)
        s.append(tuerca(tx, ty, 0.6, t, ang=6, feliz=t > m[2] + 0.4))
        if espacio > 0:
            s.append(f"<rect width='{W}' height='{H}' fill='#0b1030' opacity='{espacio:.2f}'/>")
    if espacio > 0:
        s.append(f"<g opacity='{espacio:.2f}'>")
        s.append(fondo("ft2", "#050a24", "#1a1550"))
        s.append(estrellas(t))
        R = 290
        cx, cy = 900, 760
        s.append(tierra(cx, cy, R, t))
        baja = seg(t, m[3] + 0.2, m[4] + 0.2)
        tip = lerp(-200, cy - R + 8, baja)
        s.append(dedo(cx, tip, 2 * R, 1400, t, luz=seg(t, m[4], m[4] + 0.6)))
        zb = seg(t, m[4] + 0.3, m[4] + 1.0)
        if zb > 0:
            bx, by = 1490, 470
            s.append(f"<path d='M{cx + 60} {cy - R + 10} L{bx - 150} {by + 110}' stroke='#fff' stroke-width='8' stroke-dasharray='14 10' opacity='{zb:.2f}'/>")
            s.append(f"<g opacity='{zb:.2f}' transform='translate({bx},{by}) scale({0.6 + 0.4 * ease(zb):.2f})'>"
                     f"<defs><clipPath id='lc'><circle r='200'/></clipPath></defs><g clip-path='url(#lc)'>"
                     f"<rect x='-210' y='-210' width='420' height='420' fill='#8fd8ff'/>"
                     f"<rect x='-210' y='70' width='420' height='150' fill='#7be07b' stroke='{INK}' stroke-width='6'/>"
                     f"<rect x='-210' y='112' width='420' height='40' fill='#6b6f7a'/>"
                     f"<path d='M-170 70 L-170 -20 L-110 -70 L-50 -20 L-50 70 Z' fill='#ffb36b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                     f"<path d='M-185 -10 L-110 -82 L-35 -10' fill='none' stroke='#d9503a' stroke-width='16' stroke-linecap='round' stroke-linejoin='round'/>"
                     f"<rect x='-125' y='20' width='30' height='50' fill='#8a5a34' stroke='{INK}' stroke-width='4'/>"
                     f"<rect x='-160' y='-5' width='26' height='24' fill='#bfe9ff' stroke='{INK}' stroke-width='4'/>"
                     f"<g transform='translate({60 + 10 * math.sin(t * 1.2):.0f},128)'><path d='M-70 0 L-70 -30 Q-60 -40 -40 -40 L-20 -64 L40 -64 L60 -40 Q80 -38 80 -20 L80 0 Z' fill='#ff5a5a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                     f"<rect x='-12' y='-58' width='24' height='18' fill='#bfe9ff'/><rect x='18' y='-58' width='22' height='18' fill='#bfe9ff'/>"
                     f"<circle cx='-40' cy='2' r='15' fill='#333' stroke='{INK}' stroke-width='5'/><circle cx='50' cy='2' r='15' fill='#333' stroke='{INK}' stroke-width='5'/></g>"
                     f"<path d='M-210 -210 L210 -210 L210 {-140 + 10 * math.sin(t * 2):.0f} "
                     + "".join(f"Q{210 - k * 42 - 21} {-112 + 10 * math.sin(t * 2):.0f} {210 - (k + 1) * 42} {-140 + 10 * math.sin(t * 2):.0f} " for k in range(10))
                     + f"Z' fill='{PIEL}' stroke='{INK}' stroke-width='6'/></g>"
                     f"<circle r='200' fill='none' stroke='{INK}' stroke-width='14'/><circle r='188' fill='none' stroke='#fff' stroke-width='5' opacity='0.6'/></g>")
            s.append(destellos(bx, by, seg(t, m[4] + 0.6, m[4] + 2.2), 14, 280))
        s.append(tuerca(300, 520 + 16 * math.sin(t * 1.5), 0.62, t, ang=-10 + 6 * math.sin(t), feliz=t > m[4] + 0.8, llama=True))
        s.append("</g>")
    return "".join(s)


def esc_final(t, dur, m):
    s = [fondo("ff1", "#5b3cc4", "#ff9ec4"), motas(t, 0.6)]
    s.append(f"<ellipse cx='960' cy='1040' rx='1200' ry='190' fill='#3a2a8a' opacity='0.35'/>")
    llega = seg(t, 0, 2.0)
    lx = lerp(-250, 430, llega); ly = 560 + 18 * math.sin(t * 2)
    for i in range(5):   # los cinco sentidos alrededor de Tuerca
        a = t * 0.8 + i * 2 * math.pi / 5
        s.append(burbuja_icono(lx + 270 * math.cos(a), ly + 40 + 150 * math.sin(a), 0.42 * llega, t, i, luz=1))
    s.append(tuerca(lx, ly, 0.85, t, ang=5 * math.sin(t * 1.6), feliz=t > m[3] - 0.2, guino=(m[3] + 0.4 < t < m[3] + 0.8),
                    saluda=seg(t, m[3], m[3] + 0.4)))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    by = 480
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
    {"titulo": "¿Tus sentidos te engañan?", "escena": esc_intro, "susc": 3,
     "frases": ["Tus sentidos te engañan cada día… y uno de ellos esconde un superpoder.",
                "Viajamos con Tuerca, un robotito que quiere saber cómo sentimos.",
                "Cinco sentidos, cinco paradas… y la última te dejará con la boca abierta.",
                "¡Suscríbete a Mundo Curioso cinco mil, y arrancamos!"]},
    {"titulo": "1. El agujero que tienes en el ojo", "escena": esc_vista, "tarjeta": "CAPÍTULO 1 · EL AGUJERO DEL OJO",
     "frases": ["Primera parada: un ojo gigante. Tuerca se encoge y se cuela por la pupila.",
                "Al fondo está la retina, una pantalla llena de células que captan la luz.",
                "Pero hay un sitio donde no hay ni una: el punto por donde sale el nervio óptico hacia el cerebro.",
                "Ahí, cada ojo está ciego. Se llama punto ciego, y mide un milímetro y medio.",
                "¿Y por qué no vemos un agujero? Porque el otro ojo lo cubre… y el cerebro rellena el hueco con lo que hay alrededor."],
     "grandes": {3: "PUNTO CIEGO"}},
    {"titulo": "2. Por qué tu voz grabada suena rara", "escena": esc_oido, "tarjeta": "CAPÍTULO 2 · TU VOZ SECRETA",
     "frases": ["Segunda parada: el oído. Aquí se esconde un misterio que seguro que te ha pasado.",
                "¿Por qué tu voz suena tan rara cuando la escuchas grabada?",
                "Cuando hablas, el sonido sale por la boca y viaja por el aire hasta tus orejas.",
                "Pero también viaja por dentro, a través de los huesos de la cabeza, directo al oído interno.",
                "Ese camino por los huesos hace que te oigas la voz más grave. Y una grabación solo recoge el sonido del aire.",
                "¡Así que la voz de la grabación es la que oyen los demás!"],
     "grandes": {3: "POR LOS HUESOS", 5: "¡ASÍ SUENAS!"}},
    {"titulo": "3. El quinto sabor", "escena": esc_gusto, "tarjeta": "CAPÍTULO 3 · EL QUINTO SABOR",
     "frases": ["Tercera parada: la lengua. Tuerca prueba los sabores de siempre.",
                "Dulce, salado, ácido y amargo. Durante siglos se pensó que no había más.",
                "Pero en mil novecientos ocho, en Tokio, el químico Kikunae Ikeda se fijó en su sopa de alga kombu.",
                "Tenía un sabor sabroso que no era ninguno de los cuatro. Lo investigó y encontró su secreto: el glutamato.",
                "Lo llamó umami, que en japonés quiere decir algo así como delicioso. ¡El quinto sabor!",
                "Y a principios de este siglo se encontraron en la lengua los sensores que lo detectan."],
     "grandes": {2: "1908", 4: "UMAMI"}},
    {"titulo": "4. El olor de la lluvia", "escena": esc_olfato, "tarjeta": "CAPÍTULO 4 · EL OLOR DE LA LLUVIA",
     "frases": ["Cuarta parada: la nariz. Y empieza a llover sobre la tierra seca.",
                "¿Notas ese olor a lluvia? Tiene nombre: petricor. Se lo pusieron dos científicos australianos en mil novecientos sesenta y cuatro.",
                "Gran parte de ese olor es geosmina, una sustancia que fabrican unas bacterias que viven en el suelo.",
                "Y nuestra nariz la detecta aunque haya cantidades diminutas.",
                "¡Somos mejores oliendo la lluvia que un tiburón oliendo la sangre!",
                "Pero el superpoder más increíble lo llevas en la punta de los dedos…"],
     "grandes": {4: "SUPEROLFATO"}},
    {"titulo": "5. El superpoder de tus dedos", "escena": esc_tacto, "tarjeta": "CAPÍTULO 5 · DEDOS DE SUPERHÉROE",
     "frases": ["Última parada: la punta del dedo, con sus huellas en espiral.",
                "Unos científicos suecos pusieron a prueba el tacto con superficies llenas de arruguitas casi invisibles.",
                "Y la gente notaba arrugas de solo trece nanómetros. ¡Miles de veces más finas que un pelo!",
                "Uno de los científicos lo explicó así: si tu dedo fuera del tamaño de la Tierra…",
                "¡podrías notar la diferencia entre una casa y un coche solo con tocarlos!"],
     "grandes": {2: "13 nm"}, "extra": 1.2},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y así termina el viaje de Tuerca por los cinco sentidos. ¡Ahora ya sabe cómo sentimos!",
                "Si has descubierto algo nuevo, ayúdanos con un pequeño gesto: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
