"""Episodio: "Secretos de los vikingos" con Drakki, un barquito vikingo con cabeza de dragón (original).

Datos (verificados el 27-12-2026):
- Tumba de Birka (Suecia, mediados del siglo X, excavada en los años 1880): guerrero con espada, flechas
  perforantes, dos caballos y un tablero con fichas de juego; en 2017 el ADN mostró dos cromosomas X y
  ningún Y: era una mujer, «la primera confirmación genética de una guerrera vikinga» (Universidad de
  Uppsala, nota de prensa 08-09-2017; Hedenstierna-Jonson et al., American Journal of Physical
  Anthropology 2017; National Geographic 2017).
- Barcos vikingos: el barco largo más grande hallado (Roskilde 6, unos 36 m / 119 pies) tenía un calado de
  solo unos 3 pies (~1 m) (PBS NOVA «Secrets of Viking Ships»); subían por ríos poco profundos y en las
  rutas de Rusia los llevaban por tierra para salvar rápidos y pasar de un río a otro (Hurstwic «Viking
  Ships»; World History Encyclopedia «Viking Ships», cita de W. Fitzhugh: «diseñados para ser
  arrastrados en largos porteos»; Museo del Barco Vikingo de Roskilde «Ships over land»).
- Casi todos los vikingos llevaban peine (de asta, hueso, marfil o madera); el cronista inglés John of
  Wallingford (siglo XIII) escribió que se peinaban cada día, se bañaban cada sábado y se cambiaban de
  ropa a menudo (World History Encyclopedia «Viking Hygiene, Clothing & Jewelry»). El sábado en noruego
  y danés (lørdag) viene del nórdico antiguo laugardagr, «día de lavarse, día del baño», de laug, «baño»
  (Store norske leksikon «lørdag»; Museo del Barco Vikingo «The names of the weekdays»).
- Runas en Santa Sofía (Estambul): en un parapeto del piso de arriba de la galería sur hay una
  inscripción rúnica en la que se lee el nombre Halfdan; se data entre los siglos IX y XI, se atribuye
  probablemente a miembros de la Guardia Varega del emperador bizantino y se descubrió en 1964
  (Wikipedia «Runic inscriptions in Hagia Sophia»; Atlas Obscura; History.com).
- El Buda de Helgö: figurita de bronce de 8,4 cm de un Buda sentado sobre un loto doble, hecha hacia el
  siglo VI, probablemente en el valle de Swat (actual Pakistán) o Cachemira; llegó a la isla de Helgö
  (lago Mälaren, Suecia, donde había un mercado) en época de Vendel o vikinga y apareció en una
  excavación en los años 50 (Museo de Historia de Suecia, «See real Viking objects», 2025; Wikipedia
  «Helgö Buddha»). Distancia del valle de Swat a Helgö: unos 4.700 km en línea recta (cálculo propio).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-27-historia"
TITULO = "Secretos de los vikingos"
VOZ = "em_santa"
VELOCIDAD = 0.96
MUSICA = 44

W, H = 1920, 1080
rng = np.random.default_rng(27)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, 520), rng.uniform(2, 4.5), rng.uniform(0, 6)) for _ in range(60)]
CONFETI = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.4, 1.0), c) for c in
           ["#ff5a5f", "#ffd23f", "#4fd36b", "#3a8dff", "#c77dff", "#ff8a3d"] * 6]
CHISPAS = [(rng.uniform(-1, 1), rng.uniform(0.3, 1), rng.uniform(0, 1)) for _ in range(30)]


# ================= piezas comunes =================
def cielo(id_, top, bot):
    return (f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient></defs><rect width='{W}' height='{H}' fill='url(#{id_})'/>")


def nubes(t, y0=150, col="#ffffff", op=1.0, vel=16):
    s = []
    for i, (cx, cy, sc) in enumerate([(250, y0 + 60, 1.2), (900, y0, 0.9), (1600, y0 + 110, 1.0), (1250, y0 + 200, 0.7)]):
        x = (cx + t * vel * (1 + i * 0.25)) % 2300 - 250
        s.append(f"<g transform='translate({x:.0f},{cy}) scale({sc})' opacity='{op:.2f}'>"
                 f"<path d='M0 40 Q15 -10 70 5 Q100 -40 160 0 Q220 -10 235 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    return "".join(s)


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


def olas(t, y, col1, col2, amp=14, id_="mar"):
    ola = "".join(f"Q{60 + i * 120:.0f} {y - 5 + amp * math.sin(t * 2 + i):.0f} {120 + i * 120:.0f} {y} " for i in range(17))
    s = [f"<defs><linearGradient id='{id_}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{col1}'/>"
         f"<stop offset='1' stop-color='{col2}'/></linearGradient></defs>",
         f"<path d='M0 {y} {ola} L1920 1080 L0 1080 Z' fill='url(#{id_})' stroke='{INK}' stroke-width='{LW}'/>"]
    for i in range(9):
        sx = (i * 230 + t * 45) % 2000 - 40
        s.append(f"<path d='M{sx:.0f} {y + 60 + (i * 47) % 260:.0f} q30 -12 60 0' fill='none' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.45'/>")
    return "".join(s)


def montes(pts, col, y_base=1080):
    d = f"M{pts[0][0]} {y_base} " + " ".join(f"L{x} {y}" for x, y in pts) + f" L{pts[-1][0]} {y_base} Z"
    return f"<path d='{d}' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"


def fiordo(t, k_dia=1.0, y_mar=640, id_="fj"):
    """Fiordo noruego: montañas a los lados con nieve, mar en medio."""
    s = [montes([(-20, 700), (120, 330), (260, 420), (420, 250), (620, 520), (760, 700)], mix("#2c4a5e", "#3f6e5a", k_dia)),
         f"<path d='M120 330 L170 395 L205 370 L260 420 L300 360 L380 300 L420 250 L360 300 L300 330 L240 380 L200 345 L160 370 Z' fill='#f4f8ff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>",
         montes([(1180, 700), (1330, 470), (1480, 280), (1640, 380), (1780, 230), (1940, 460), (1940, 700)], mix("#2c4a5e", "#3f6e5a", k_dia)),
         f"<path d='M1480 280 L1530 340 L1570 320 L1610 360 L1640 380 L1700 320 L1780 230 L1720 300 L1650 330 L1600 300 L1560 300 L1520 320 Z' fill='#f4f8ff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"]
    s.append(montes([(500, 700), (640, 540), (820, 470), (1000, 560), (1180, 500), (1340, 700)], mix("#3e6176", "#5a8a6c", k_dia)))
    s.append(olas(t, y_mar, mix("#1d5f8a", "#2aa7e0", k_dia), mix("#0a2f4f", "#0b5d9e", k_dia), id_=id_))
    return "".join(s)


def drakki(x, y, s, t, ang=0.0, remos=0.0, vela=1.0, vuela=0.0, guino=False, luz=0.0, mira=0.0, sonrie=0.0):
    """Drakki: barquito vikingo con cabeza de dragón verde (ojo grande que parpadea), vela a rayas y escudos."""
    parp = 0.12 if (t % 3.9) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if luz > 0.01:
        g.append(f"<circle cx='250' cy='-170' r='{150 + 10 * math.sin(t * 5):.0f}' fill='#fff3a8' opacity='{0.35 * luz:.2f}'/>")
    # alas (cuando vuela)
    if vuela > 0.01:
        a = 25 * math.sin(t * 9)
        for sx, op in ((-70, 0.85), (40, 1.0)):
            g.append(f"<g transform='translate({sx},-30) rotate({-a:.0f}) scale({vuela:.2f})' opacity='{op}'>"
                     f"<path d='M0 0 Q-30 -120 -120 -150 Q-90 -110 -100 -90 Q-60 -90 -70 -60 Q-30 -60 0 0 Z' fill='#eaf6ff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                     f"<path d='M-20 -30 Q-55 -80 -95 -110' fill='none' stroke='#9fd3f5' stroke-width='6' stroke-linecap='round'/></g>")
    # remos
    if remos > 0.01:
        for i in range(5):
            ox = -120 + i * 60
            a = 18 * math.sin(t * 4 + i * 0.3)
            g.append(f"<g transform='translate({ox},-10) rotate({a:.0f})' opacity='{remos:.2f}'>"
                     f"<line x1='0' y1='0' x2='-40' y2='120' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                     f"<line x1='0' y1='0' x2='-40' y2='120' stroke='#d9a066' stroke-width='7' stroke-linecap='round'/>"
                     f"<ellipse cx='-44' cy='126' rx='9' ry='20' fill='#d9a066' stroke='{INK}' stroke-width='5'/></g>")
    # mástil y vela
    if vela > 0.01:
        b = 12 * math.sin(t * 1.5)
        g.append(f"<line x1='0' y1='-15' x2='0' y2='-310' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<line x1='0' y1='-15' x2='0' y2='-310' stroke='#8a5a2b' stroke-width='8' stroke-linecap='round'/>")
        sy = lerp(-270, -95, vela)
        g.append(f"<defs><clipPath id='cv{int(x)}{int(y)}'><path d='M-115 -275 Q{b:.0f} -265 115 -275 Q{130 + b:.0f} {(sy - 275) / 2:.0f} 112 {sy:.0f} Q{b:.0f} {sy + 25:.0f} -112 {sy:.0f} Q{-130 + b:.0f} {(sy - 275) / 2:.0f} -115 -275 Z'/></clipPath></defs>")
        rayas = "".join(f"<rect x='{-120 + i * 48}' y='-300' width='24' height='240' fill='#d8322b'/>" for i in range(6))
        g.append(f"<path d='M-115 -275 Q{b:.0f} -265 115 -275 Q{130 + b:.0f} {(sy - 275) / 2:.0f} 112 {sy:.0f} Q{b:.0f} {sy + 25:.0f} -112 {sy:.0f} Q{-130 + b:.0f} {(sy - 275) / 2:.0f} -115 -275 Z' fill='#fff7e8'/>"
                 f"<g clip-path='url(#cv{int(x)}{int(y)})'>{rayas}</g>"
                 f"<path d='M-115 -275 Q{b:.0f} -265 115 -275 Q{130 + b:.0f} {(sy - 275) / 2:.0f} 112 {sy:.0f} Q{b:.0f} {sy + 25:.0f} -112 {sy:.0f} Q{-130 + b:.0f} {(sy - 275) / 2:.0f} -115 -275 Z' fill='none' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<line x1='-128' y1='-280' x2='128' y2='-280' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                 f"<line x1='-128' y1='-280' x2='128' y2='-280' stroke='#a0703a' stroke-width='6' stroke-linecap='round'/>")
    # cola enroscada (popa)
    g.append(f"<path d='M-195 -40 Q-250 -95 -236 -145 Q-226 -178 -198 -166 Q-188 -150 -205 -140' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>"
             f"<path d='M-195 -40 Q-250 -95 -236 -145 Q-226 -178 -198 -166 Q-188 -150 -205 -140' fill='none' stroke='#b0703a' stroke-width='17' stroke-linecap='round'/>")
    # cuello del dragón (proa)
    g.append(f"<path d='M188 -38 Q240 -80 222 -150 L258 -162 Q282 -80 212 -24 Z' fill='#b0703a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # casco
    g.append(f"<path d='M-218 -62 Q-190 55 0 60 Q190 55 218 -62 Q120 -14 0 -14 Q-120 -14 -218 -62 Z' fill='#b0703a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-196 -18 Q-110 22 0 24 Q110 22 196 -18' fill='none' stroke='#7e4a22' stroke-width='6'/>"
             f"<path d='M-160 18 Q-90 44 0 46 Q90 44 160 18' fill='none' stroke='#7e4a22' stroke-width='6'/>")
    # escudos
    cols = ["#ffd23f", "#d8322b", "#3a8dff", "#ffd23f", "#d8322b", "#3a8dff", "#ffd23f"]
    for i, c in enumerate(cols):
        ex = -150 + i * 50
        g.append(f"<circle cx='{ex}' cy='-24' r='23' fill='{c}' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{ex}' cy='-24' r='7' fill='#c9ced6' stroke='{INK}' stroke-width='4'/>")
    # cabeza del dragón
    g.append(f"<g transform='translate(250,-178) rotate({4 * math.sin(t * 1.3):.1f})'>"
             f"<path d='M-30 -28 L-22 -62 L-6 -34 L6 -70 L20 -34 L36 -58 L38 -24 Z' fill='#ffd23f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M-46 10 Q-50 -34 -4 -36 Q40 -38 62 -14 Q92 -10 96 10 Q96 32 64 34 Q20 40 -20 36 Q-44 32 -46 10 Z' fill='#3fae72' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<circle cx='84' cy='4' r='5' fill='{INK}'/>"
             f"<path d='M40 {22 - 4 * sonrie:.0f} Q66 {32 + 6 * sonrie:.0f} 92 {22 - 2 * sonrie:.0f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
             f"<circle cx='12' cy='-6' r='20' fill='#fff' stroke='{INK}' stroke-width='6'/>"
             f"<g transform='translate({14 + 5 * mira:.0f},-4) scale(1,{parp})'><circle r='10' fill='#1e2a38'/><circle cx='-3' cy='-4' r='4' fill='#fff'/></g>"
             f"<ellipse cx='30' cy='20' rx='10' ry='6' fill='#ff8fa0' opacity='0.7'/></g>")
    g.append("</g>")
    return "".join(g)


def vikingo(x, y, s, t, tunica="#3d6fb6", pelo="#d9822b", piel="#f1c27d", casco=True, mujer=False, brazo=0.0,
            flip=1, arma=None, escudo=None, sombrero=False, op=1.0, boca=0.0):
    """Persona vikinga de pie (pies en y). arma: 'hacha', 'espada', 'pala' o None."""
    parp = 0.15 if ((t + x * 0.01) % 4.3) < 0.13 else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * flip:.3f},{s:.3f})' opacity='{op:.2f}'>"]
    g.append(f"<path d='M-18 -70 L-24 -4 M18 -70 L24 -4' stroke='#6b4b2a' stroke-width='24' stroke-linecap='round'/>"
             f"<path d='M-26 -2 l-22 0 M24 -2 l24 0' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    if mujer:   # trenzas por detrás
        g.append(f"<path d='M-30 -215 Q-48 -170 -40 -120 M30 -215 Q48 -170 40 -120' stroke='{INK}' stroke-width='26' stroke-linecap='round' fill='none'/>"
                 f"<path d='M-30 -215 Q-48 -170 -40 -120 M30 -215 Q48 -170 40 -120' stroke='{pelo}' stroke-width='16' stroke-linecap='round' fill='none'/>")
    g.append(f"<path d='M-46 -172 Q-58 -110 -50 -58 L50 -58 Q58 -110 46 -172 Q0 -188 -46 -172 Z' fill='{tunica}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<rect x='-50' y='-104' width='100' height='14' fill='#5a3a1e' stroke='{INK}' stroke-width='4'/>"
             f"<rect x='-9' y='-107' width='18' height='20' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    # brazo trasero
    g.append(f"<path d='M-42 -160 Q-70 -120 -64 -86' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M-42 -160 Q-70 -120 -64 -86' fill='none' stroke='{tunica}' stroke-width='12' stroke-linecap='round'/>"
             f"<circle cx='-64' cy='-84' r='11' fill='{piel}' stroke='{INK}' stroke-width='5'/>")
    if escudo:
        g.append(f"<circle cx='-62' cy='-112' r='52' fill='{escudo}' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M-62 -164 L-62 -60 M-114 -112 L-10 -112' stroke='#ffffff' stroke-width='8' opacity='0.6'/>"
                 f"<circle cx='-62' cy='-112' r='14' fill='#c9ced6' stroke='{INK}' stroke-width='5'/>")
    # brazo delantero (brazo: 0 abajo, 1 arriba)
    hx, hy = 70 + 10 * brazo, lerp(-92, -200, brazo)
    g.append(f"<path d='M40 -160 Q66 {lerp(-125, -185, brazo):.0f} {hx:.0f} {hy:.0f}' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M40 -160 Q66 {lerp(-125, -185, brazo):.0f} {hx:.0f} {hy:.0f}' fill='none' stroke='{tunica}' stroke-width='12' stroke-linecap='round'/>")
    if arma == "hacha":
        g.append(f"<g transform='translate({hx:.0f},{hy:.0f}) rotate({lerp(10, -30, brazo):.0f})'>"
                 f"<line x1='0' y1='40' x2='0' y2='-90' stroke='{INK}' stroke-width='14' stroke-linecap='round'/><line x1='0' y1='40' x2='0' y2='-90' stroke='#a0703a' stroke-width='7' stroke-linecap='round'/>"
                 f"<path d='M0 -86 Q34 -110 44 -84 Q48 -62 40 -42 Q30 -62 0 -60 Z' fill='#c9ced6' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    elif arma == "espada":
        g.append(f"<g transform='translate({hx:.0f},{hy:.0f}) rotate({lerp(20, -10, brazo):.0f})'>"
                 f"<path d='M-6 -10 L-6 -130 L0 -146 L6 -130 L6 -10 Z' fill='#dfe6ee' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<rect x='-24' y='-12' width='48' height='10' rx='4' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>"
                 f"<rect x='-5' y='-2' width='10' height='24' fill='#6b4b2a' stroke='{INK}' stroke-width='4'/></g>")
    elif arma == "pala":
        g.append(f"<g transform='translate({hx:.0f},{hy:.0f}) rotate({lerp(30, -10, brazo):.0f})'>"
                 f"<line x1='0' y1='-60' x2='0' y2='60' stroke='{INK}' stroke-width='12' stroke-linecap='round'/><line x1='0' y1='-60' x2='0' y2='60' stroke='#a0703a' stroke-width='6' stroke-linecap='round'/>"
                 f"<path d='M-16 56 L16 56 L12 90 L0 100 L-12 90 Z' fill='#9aa3ad' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    g.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='11' fill='{piel}' stroke='{INK}' stroke-width='5'/>")
    # cabeza
    g.append(f"<circle cx='0' cy='-212' r='38' fill='{piel}' stroke='{INK}' stroke-width='7'/>")
    if not mujer and not sombrero:
        g.append(f"<path d='M-36 -206 Q-32 -146 0 -136 Q32 -146 36 -206 Q18 -190 0 -192 Q-18 -190 -36 -206 Z' fill='{pelo}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<path d='M-14 -188 Q0 -182 14 -188' fill='none' stroke='{mix(pelo, '#000000', 0.3)}' stroke-width='6' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-12 {-190 - 3 * boca:.0f} Q0 {-180 + 6 * boca:.0f} 12 {-190 - 3 * boca:.0f}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<g transform='translate(-13,-218) scale(1,{parp})'><circle r='5' fill='{INK}'/></g>"
             f"<g transform='translate(13,-218) scale(1,{parp})'><circle r='5' fill='{INK}'/></g>")
    if casco:
        g.append(f"<path d='M-41 -222 Q-42 -266 0 -268 Q42 -266 41 -222 Z' fill='#9aa3ad' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<rect x='-43' y='-230' width='86' height='12' rx='4' fill='#7a828c' stroke='{INK}' stroke-width='5'/>"
                 f"<rect x='-5' y='-226' width='10' height='30' rx='3' fill='#7a828c' stroke='{INK}' stroke-width='4'/>")
    elif sombrero:
        g.append(f"<path d='M-64 -236 L64 -236 Q50 -240 40 -244 Q34 -284 0 -284 Q-34 -284 -40 -244 Q-50 -240 -64 -236 Z' fill='#c8a96a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<rect x='-38' y='-252' width='76' height='9' fill='#6b4b2a'/>")
    else:
        g.append(f"<path d='M-38 -222 Q-40 -256 0 -258 Q40 -256 38 -222 Q20 -238 0 -236 Q-20 -238 -38 -222 Z' fill='{pelo}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def caballo(x, y, s, t, col="#8b5a2b", crin="#3a2414", op=1.0, flip=1):
    """Caballo de perfil mirando a la derecha (pezuñas en y)."""
    c = 6 * math.sin(t * 2 + x)
    parp = 0.15 if ((t + x * 0.003) % 4.7) < 0.13 else 1.0
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * flip:.3f},{s:.3f})' opacity='{op:.2f}'>"
            f"<path d='M-104 -168 Q-150 -130 -138 {-70 + c:.0f}' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M-104 -168 Q-150 -130 -138 {-70 + c:.0f}' fill='none' stroke='{crin}' stroke-width='14' stroke-linecap='round'/>"
            + "".join(f"<path d='M{lx} -120 L{lx + dx} -6' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
                      f"<path d='M{lx} -120 L{lx + dx} -6' stroke='{col}' stroke-width='14' stroke-linecap='round'/>"
                      f"<rect x='{lx + dx - 13}' y='-14' width='26' height='14' rx='3' fill='{INK}'/>"
                      for lx, dx in ((-78, -4), (-50, 6), (56, -6), (84, 4)))
            + f"<ellipse cx='0' cy='-150' rx='112' ry='54' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M62 -176 Q92 -250 130 -282 L178 -252 Q140 -210 112 -130 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M136 -290 Q176 -300 214 -250 Q226 -228 206 -220 Q170 -214 146 -244 Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M140 -290 L132 -322 L156 -298 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M70 -180 Q96 -254 134 -290' fill='none' stroke='{crin}' stroke-width='16' stroke-linecap='round'/>"
            f"<g transform='translate(166,-262) scale(1,{parp})'><circle r='7' fill='{INK}'/><circle cx='-2' cy='-2' r='2.5' fill='#fff'/></g>"
            f"<circle cx='208' cy='-232' r='4' fill='{INK}'/></g>")


def buda(x, y, s, brillo=0.0, op=1.0):
    """Figurita de bronce de un Buda sentado sobre un loto doble (base en y)."""
    br = "#b8733a"; br2 = "#8a5426"; luz = "#f2b866"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})' opacity='{op:.2f}'>"]
    if brillo > 0.01:
        g.append(f"<circle cx='0' cy='-170' r='230' fill='#ffe58a' opacity='{0.35 * brillo:.2f}'/>"
                 f"<circle cx='0' cy='-170' r='150' fill='#fff3b8' opacity='{0.4 * brillo:.2f}'/>")
    # aureola
    g.append(f"<circle cx='0' cy='-250' r='92' fill='{mix(br2, '#ffd27a', brillo * 0.6)}' stroke='{INK}' stroke-width='7'/>"
             f"<circle cx='0' cy='-250' r='72' fill='none' stroke='{luz}' stroke-width='6' opacity='0.8'/>")
    # loto doble (base)
    for fila, (yy, n, rx) in enumerate(((-18, 7, 26), (-50, 6, 28))):
        for i in range(n):
            px = (i - (n - 1) / 2) * (rx * 1.55)
            g.append(f"<ellipse cx='{px:.0f}' cy='{yy}' rx='{rx}' ry='22' fill='{mix(br, luz, 0.25 * fila)}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<rect x='-120' y='-12' width='240' height='14' rx='6' fill='{br2}' stroke='{INK}' stroke-width='5'/>")
    # piernas cruzadas
    g.append(f"<path d='M-112 -66 Q-120 -110 -60 -112 L60 -112 Q120 -110 112 -66 Q60 -54 0 -56 Q-60 -54 -112 -66 Z' fill='{br}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M-70 -84 Q-10 -96 60 -78' fill='none' stroke='{br2}' stroke-width='6' stroke-linecap='round'/>")
    # cuerpo y manos
    g.append(f"<path d='M-62 -108 Q-74 -170 -50 -200 Q0 -216 50 -200 Q74 -170 62 -108 Z' fill='{br}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M-40 -196 Q-8 -150 30 -110' fill='none' stroke='{br2}' stroke-width='5'/>"
             f"<ellipse cx='0' cy='-120' rx='32' ry='14' fill='{luz}' stroke='{INK}' stroke-width='5'/>")
    # cabeza
    g.append(f"<rect x='-16' y='-226' width='32' height='24' fill='{br}' stroke='{INK}' stroke-width='5'/>"
             f"<ellipse cx='0' cy='-262' rx='40' ry='46' fill='{br}' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M-40 -266 Q-50 -250 -42 -228 M40 -266 Q50 -250 42 -228' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
             f"<path d='M-38 -276 Q-36 -310 0 -310 Q36 -310 38 -276 Q20 -292 0 -292 Q-20 -292 -38 -276 Z' fill='{br2}' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='0' cy='-318' r='18' fill='{br2}' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M-24 -258 Q-16 -252 -8 -258 M8 -258 Q16 -252 24 -258' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
             f"<path d='M-9 -236 Q0 -230 9 -236' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>"
             f"<circle cx='0' cy='-274' r='5' fill='#ffd23f' stroke='{INK}' stroke-width='2'/>"
             f"<path d='M-26 -290 Q-10 -300 6 -294' fill='none' stroke='{luz}' stroke-width='5' stroke-linecap='round' opacity='0.8'/>")
    g.append("</g>")
    return "".join(g)


def interrog(x, y, s, op):
    if op <= 0:
        return ""
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-30 -40 Q-30 -80 0 -80 Q34 -80 34 -46 Q34 -22 8 -12 Q0 -8 0 10' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='M-30 -40 Q-30 -80 0 -80 Q34 -80 34 -46 Q34 -22 8 -12 Q0 -8 0 10' fill='none' stroke='#ffd23f' stroke-width='14' stroke-linecap='round'/>"
            f"<circle cx='0' cy='40' r='13' fill='#ffd23f' stroke='{INK}' stroke-width='6'/></g>")


def casa_larga(x, y, s, col="#8a5a2b", techo="#6aa84f"):
    """Casa larga vikinga con tejado de hierba (base en y)."""
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M-150 0 L-150 -70 L150 -70 L150 0 Z' fill='{col}' stroke='{INK}' stroke-width='7'/>"
            + "".join(f"<line x1='{px}' y1='-68' x2='{px}' y2='0' stroke='{mix(col, '#000000', 0.25)}' stroke-width='5'/>" for px in range(-120, 150, 30))
            + f"<path d='M-20 0 L-20 -46 Q0 -60 20 -46 L20 0 Z' fill='#3a2414' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-178 -62 Q-150 -150 0 -158 Q150 -150 178 -62 Q0 -84 -178 -62 Z' fill='{techo}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-120 -110 q10 -14 20 0 M40 -130 q10 -14 20 0 M100 -100 q10 -14 20 0' fill='none' stroke='{mix(techo, '#000000', 0.25)}' stroke-width='5' stroke-linecap='round'/></g>")


def pino(x, y, s, col="#2f7d4a"):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<rect x='-10' y='-30' width='20' height='34' fill='#6b4b2a' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M0 -190 L46 -110 L26 -110 L62 -30 L-62 -30 L-26 -110 L-46 -110 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def flash(k, col="#fff6d0"):
    if k <= 0 or k >= 1:
        return ""
    return f"<rect width='{W}' height='{H}' fill='{col}' opacity='{0.6 * (1 - k):.2f}'/>"


# ================= capítulos =================
def esc_intro(t, dur, m):
    s = [cielo("ci", "#ff9a6b", "#ffe2a8")]
    s.append(f"<circle cx='960' cy='{560 - 30 * seg(t, 0, dur):.0f}' r='110' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nubes(t, 130, "#fff4ec"))
    for i in range(3):   # gaviotas
        bx = (t * 70 + i * 420) % 2200 - 200; by = 250 + 50 * i + 12 * math.sin(t * 3 + i)
        w = 18 * math.sin(t * 8 + i)
        s.append(f"<path d='M{bx - 30:.0f} {by + w:.0f} Q{bx - 15:.0f} {by - 15:.0f} {bx:.0f} {by:.0f} Q{bx + 15:.0f} {by - 15:.0f} {bx + 30:.0f} {by + w:.0f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    s.append(fiordo(t, 0.6, 650, "fi"))
    # el Buda misterioso (pregunta del gancho), en una burbuja dorada
    ap = seg(t, 0.3, 1.2) * (1 - seg(t, m[2] - 0.2, m[2] + 0.5))
    if ap > 0:
        bx, by = 1450, 430 + 12 * math.sin(t * 2)
        s.append(f"<g opacity='{ap:.2f}'><circle cx='{bx}' cy='{by}' r='{170 * (0.6 + 0.4 * ease(ap)):.0f}' fill='#fff6d0' fill-opacity='0.75' stroke='{INK}' stroke-width='8'/>"
                 + buda(bx, by + 120, 0.6 * (0.6 + 0.4 * ease(ap)), brillo=0.6 + 0.3 * math.sin(t * 4))
                 + interrog(bx + 190, by - 120, 1.0, 1.0) + "</g>")
        s.append(destellos(bx, by, seg(t, 0.5, 2.0), 12, 220))
    # Drakki ya navega desde el fotograma 0
    llega = seg(t, 0, 2.8)
    x = lerp(150, 760, llega) + lerp(0, -120, seg(t, m[2] - 0.4, m[2] + 1.2))
    y = 660 + 12 * math.sin(t * 2.2)
    sx_ = 1.0 + 0.12 * seg(t, m[2] - 0.4, m[2] + 1.2)
    s.append(drakki(x, y, sx_, t, ang=4 * math.sin(t * 1.8), remos=1 - seg(t, m[1], m[1] + 1),
                    guino=(m[3] + 0.3 < t < m[3] + 0.7), sonrie=seg(t, m[2], m[2] + 0.6)))
    # espuma de proa
    for i in range(6):
        k = (t * 1.3 + i / 6) % 1
        s.append(f"<circle cx='{x + 200 * sx_ - k * 260:.0f}' cy='{y + 40 + 10 * math.sin(i):.0f}' r='{12 * (1 - k) + 4:.0f}' fill='#ffffff' opacity='{0.8 * (1 - k):.2f}'/>")
    s.append(destellos(x, y - 150, seg(t, m[3], m[3] + 1.4), 12, 300))
    return "".join(s)


def espada(x, y, s, ang=0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang}) scale({s:.2f})'>"
            f"<path d='M-150 -9 L120 -9 L150 0 L120 9 L-150 9 Z' fill='#dfe6ee' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<line x1='-140' y1='0' x2='100' y2='0' stroke='#aab4c0' stroke-width='4'/>"
            f"<rect x='-166' y='-34' width='16' height='68' rx='5' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
            f"<rect x='-226' y='-9' width='60' height='18' rx='5' fill='#6b4b2a' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='-232' cy='0' r='14' fill='#ffd23f' stroke='{INK}' stroke-width='5'/></g>")


def flechas(x, y, s, ang=0):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang}) scale({s:.2f})'>"]
    for i in range(4):
        yy = -30 + i * 20
        g.append(f"<line x1='-120' y1='{yy}' x2='110' y2='{yy}' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
                 f"<line x1='-120' y1='{yy}' x2='110' y2='{yy}' stroke='#c9a06a' stroke-width='4' stroke-linecap='round'/>"
                 f"<path d='M108 {yy - 9} L136 {yy} L108 {yy + 9} Z' fill='#9aa3ad' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
                 f"<path d='M-120 {yy} l-18 -10 l10 10 l-10 10 Z' fill='#e8382f' stroke='{INK}' stroke-width='3'/>")
    g.append("</g>")
    return "".join(g)


def tablero(x, y, s, t):
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
         f"<rect x='-90' y='-60' width='180' height='120' rx='8' fill='#c48a4a' stroke='{INK}' stroke-width='7' transform='skewX(-15)'/>"]
    for i in range(1, 6):
        g.append(f"<line x1='{-90 + i * 30}' y1='-60' x2='{-90 + i * 30}' y2='60' stroke='#8a5426' stroke-width='3' transform='skewX(-15)'/>")
    for j in range(1, 4):
        g.append(f"<line x1='-90' y1='{-60 + j * 30}' x2='90' y2='{-60 + j * 30}' stroke='#8a5426' stroke-width='3' transform='skewX(-15)'/>")
    for i, (px, py, c) in enumerate([(-50, -30, "#f6f0e6"), (-10, 0, "#2a1a14"), (30, -30, "#f6f0e6"), (40, 30, "#2a1a14"),
                                     (-40, 30, "#2a1a14"), (10, 30, "#f6f0e6"), (70, 0, "#2a1a14")]):
        g.append(f"<g transform='skewX(-15)'><ellipse cx='{px}' cy='{py + 6}' rx='11' ry='6' fill='#000' opacity='0.25'/>"
                 f"<path d='M{px - 10} {py + 4} Q{px} {py - 26} {px + 10} {py + 4} Z' fill='{c}' stroke='{INK}' stroke-width='4'/></g>")
    g.append("</g>")
    return "".join(g)


def adn(x, y, alto, t, op, col1="#ff5ad8", col2="#3a8dff"):
    if op <= 0:
        return ""
    g = [f"<g opacity='{op:.2f}'>"]
    n = 14
    for i in range(n):
        yy = y - alto / 2 + i * alto / (n - 1)
        f = t * 3 + i * 0.55
        x1, x2 = x + 60 * math.sin(f), x - 60 * math.sin(f)
        g.append(f"<line x1='{x1:.0f}' y1='{yy:.0f}' x2='{x2:.0f}' y2='{yy:.0f}' stroke='{INK}' stroke-width='8'/>"
                 f"<line x1='{x1:.0f}' y1='{yy:.0f}' x2='{x2:.0f}' y2='{yy:.0f}' stroke='#fff6a8' stroke-width='3'/>")
        g.append(f"<circle cx='{x1:.0f}' cy='{yy:.0f}' r='12' fill='{col1}' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{x2:.0f}' cy='{yy:.0f}' r='12' fill='{col2}' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def esc_birka(t, dur, m):
    s = [cielo("cb", "#7fd0ff", "#dff4ff"), nubes(t, 110)]
    # lago y ciudad de Birka al fondo
    s.append(f"<rect x='0' y='420' width='{W}' height='120' fill='#3a8fc8' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M-20 480 Q300 400 700 430 Q1100 380 1500 440 Q1800 420 1940 470 L1940 1080 L-20 1080 Z' fill='#79b84a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(casa_larga(260, 470, 0.7)); s.append(casa_larga(1640, 470, 0.6, "#9a6634"))
    s.append(pino(470, 455, 0.6)); s.append(pino(1430, 450, 0.55)); s.append(pino(1800, 470, 0.5))
    # túmulo con corte: se ve la cámara de la tumba
    s.append(f"<path d='M420 560 Q960 330 1500 560 Z' fill='#6aa84f' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='0' y='560' width='{W}' height='520' fill='#8a5a3a'/>")
    s.append(f"<path d='M0 560 L1920 560' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(12):
        s.append(f"<circle cx='{(i * 173) % 1900 + 20}' cy='{600 + (i * 97) % 330}' r='{8 + i % 4 * 4}' fill='#6e4630'/>")
    ab = seg(t, 0.5, 2.0)
    s.append(f"<rect x='300' y='590' width='1320' height='{320 * ab:.0f}' rx='10' fill='#c99a62' stroke='{INK}' stroke-width='{LW}'/>")
    if ab > 0.95:
        for px in range(350, 1620, 110):
            s.append(f"<line x1='{px}' y1='594' x2='{px}' y2='906' stroke='#a87a46' stroke-width='6'/>")
        s.append(f"<rect x='300' y='590' width='1320' height='320' rx='10' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
        # objetos de la tumba (frase 2 y 3)
        e1 = seg(t, m[2] - 0.1, m[2] + 0.5); e2 = seg(t, m[2] + 1.0, m[2] + 1.6); e3 = seg(t, m[2] + 2.0, m[2] + 2.8); e4 = seg(t, m[3], m[3] + 0.6)
        if e1 > 0:
            s.append(f"<g opacity='{e1:.2f}'>{espada(700, 650, 1.0 * (0.8 + 0.2 * e1))}</g>")
        if e2 > 0:
            s.append(f"<g opacity='{e2:.2f}'>{flechas(1300, 655, 1.0)}</g>")
        if e3 > 0:
            s.append(f"<g opacity='{e3:.2f}'>{caballo(1250, 895, 0.66, t, '#9a6634')}{caballo(1440, 895, 0.6, t, '#d8d0c0', '#8a7a6a')}</g>")
        if e4 > 0:
            s.append(f"<g opacity='{e4:.2f}'>{tablero(640, 830, 1.0, t)}</g>")
        # silueta del guerrero (frase 4), y el ADN la revela (frase 5)
        sil = seg(t, m[4] - 0.2, m[4] + 0.6)
        rev = seg(t, m[5] + 0.6, m[5] + 1.6)
        hel = seg(t, m[5] - 0.3, m[5] + 0.3) * (1 - seg(t, m[5] + 1.4, m[5] + 2.2))
        if sil > 0:
            s.append(f"<rect x='300' y='590' width='1320' height='320' rx='10' fill='#2a1a14' opacity='{0.35 * sil * (1 - rev):.2f}'/>")
            fig = vikingo(960, 900, 1.12, t, tunica="#5a4a6a", pelo="#5a4a6a", piel="#5a4a6a", casco=True, mujer=False, op=0.85 * sil * (1 - rev))
            s.append(fig)
            s.append(interrog(1090, 640, 0.9, sil * (1 - seg(t, m[5] - 0.4, m[5]))))
            if rev > 0:
                s.append(vikingo(960, 900, 1.12, t, tunica="#2e8b57", pelo="#e0a040", casco=True, mujer=True, arma="espada",
                                 escudo="#d8322b", brazo=0.6 * rev, op=rev, boca=1))
        s.append(adn(385, 750, 290, t, hel))
        s.append(destellos(960, 700, seg(t, m[5] + 0.8, m[5] + 2.6), 14, 330))
        s.append(flash(seg(t, m[5] + 0.6, m[5] + 1.2), "#ffffff"))
    # Drakki vuela sobre el túmulo con su luz
    dx = lerp(-300, 440, seg(t, 0, 2.5)); dy = 330 + 20 * math.sin(t * 1.5)
    s.append(drakki(dx, dy, 0.55, t, vuela=1.0, luz=0.6, ang=3 * math.sin(t * 2), mira=1, sonrie=seg(t, m[5] + 0.6, m[5] + 1.2)))
    return "".join(s)


def barco_largo(x, y, s, t, remos=1.0):
    """Barco largo de guerra con remeros (más largo que Drakki)."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    for i in range(9):
        a = 16 * math.sin(t * 3.5 + i * 0.25)
        g.append(f"<g transform='translate({-320 + i * 80},-6) rotate({a:.0f})' opacity='{remos:.2f}'>"
                 f"<line x1='0' y1='0' x2='-50' y2='150' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                 f"<line x1='0' y1='0' x2='-50' y2='150' stroke='#d9a066' stroke-width='6' stroke-linecap='round'/></g>")
    g.append(f"<line x1='0' y1='-20' x2='0' y2='-330' stroke='{INK}' stroke-width='16'/><line x1='0' y1='-20' x2='0' y2='-330' stroke='#8a5a2b' stroke-width='8'/>")
    g.append(f"<path d='M-170 -300 L170 -300 Q186 -200 166 -110 L-166 -110 Q-186 -200 -170 -300 Z' fill='#fff7e8' stroke='{INK}' stroke-width='7'/>")
    for i in range(7):
        g.append(f"<rect x='{-166 + i * 48}' y='-298' width='24' height='186' fill='#2f6fb5' opacity='0.9'/>")
    g.append(f"<path d='M-170 -300 L170 -300 Q186 -200 166 -110 L-166 -110 Q-186 -200 -170 -300 Z' fill='none' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-430 -70 Q-470 -150 -440 -200 Q-420 -220 -405 -200 M430 -70 Q470 -150 440 -200 Q420 -220 405 -200' fill='none' stroke='{INK}' stroke-width='28' stroke-linecap='round'/>"
             f"<path d='M-430 -70 Q-470 -150 -440 -200 Q-420 -220 -405 -200 M430 -70 Q470 -150 440 -200 Q420 -220 405 -200' fill='none' stroke='#9a6634' stroke-width='16' stroke-linecap='round'/>")
    g.append(f"<path d='M-445 -80 Q-400 40 0 46 Q400 40 445 -80 Q240 -20 0 -20 Q-240 -20 -445 -80 Z' fill='#9a6634' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-410 -40 Q-200 14 0 16 Q200 14 410 -40' fill='none' stroke='#6e4420' stroke-width='6'/>")
    for i in range(14):
        ex = -330 + i * 51
        c = ["#ffd23f", "#d8322b", "#ffffff"][i % 3]
        g.append(f"<circle cx='{ex}' cy='-28' r='22' fill='{c}' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def esc_barcos(t, dur, m):
    corte = m[4] - 0.3
    if t < corte:
        s = [cielo("cr", "#8fd6ff", "#e9f8ff"), nubes(t, 120)]
        # orillas con bosque
        s.append(f"<path d='M-20 470 Q500 430 960 455 Q1400 430 1940 465 L1940 560 L-20 560 Z' fill='#5f9e45' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(10):
            s.append(pino((i * 211 + 60) % 1940, 480 + (i % 3) * 10, 0.55 + (i % 3) * 0.08, ["#2f7d4a", "#3d8f55", "#26663c"][i % 3]))
        # río en corte: agua poco profunda y lecho
        s.append(f"<rect x='0' y='560' width='{W}' height='340' fill='#3a9ad8' opacity='0.92'/>")
        s.append(f"<path d='M0 560 L1920 560' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<path d='M-20 790 Q300 770 640 790 T1300 780 T1940 795 L1940 1080 L-20 1080 Z' fill='#c9a46a' stroke='{INK}' stroke-width='{LW}'/>")
        for i in range(14):
            s.append(f"<ellipse cx='{(i * 149) % 1900 + 20}' cy='{820 + (i * 37) % 120}' rx='{20 + i % 3 * 8}' ry='12' fill='#a88a5a' stroke='{INK}' stroke-width='4'/>")
        for i in range(6):   # ondas
            sx = (i * 330 + t * 60) % 2000 - 40
            s.append(f"<path d='M{sx:.0f} {600 + i * 23 % 80} q30 -12 60 0' fill='none' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.5'/>")
        bx = lerp(-500, 900, seg(t, 0.2, m[2] + 0.5)) + 20 * math.sin(t * 0.8)
        s.append(barco_largo(bx, 600 + 6 * math.sin(t * 1.5), 1.05, t))
        # regla de 1 metro (frase 2)
        r = seg(t, m[2] + 0.2, m[2] + 1.0) * (1 - seg(t, corte - 0.5, corte))
        if r > 0:
            xr = bx + 120
            s.append(f"<g opacity='{r:.2f}'><rect x='{xr - 22:.0f}' y='560' width='44' height='{230 * ease(r):.0f}' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>"
                     + "".join(f"<line x1='{xr - 22:.0f}' y1='{560 + k * 46}' x2='{xr:.0f}' y2='{560 + k * 46}' stroke='{INK}' stroke-width='5'/>" for k in range(1, 5) if k * 46 < 230 * ease(r))
                     + f"<path d='M{xr + 60:.0f} 575 L{xr + 60:.0f} 775 M{xr + 44:.0f} 595 L{xr + 60:.0f} 572 L{xr + 76:.0f} 595 M{xr + 44:.0f} 755 L{xr + 60:.0f} 778 L{xr + 76:.0f} 755' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/></g>")
            s.append(destellos(xr, 680, seg(t, m[2] + 0.6, m[2] + 2.2), 10, 160))
        # Drakki acompaña volando bajo
        s.append(drakki(lerp(-200, 440, seg(t, 0, 2.2)), 300 + 15 * math.sin(t * 1.6), 0.5, t, vuela=1.0, ang=4 * math.sin(t * 2), mira=1))
        # rápidos al final (frase 4)
        rp = seg(t, m[3] - 0.2, m[3] + 0.8)
        if rp > 0:
            for i in range(7):
                k = (t * 1.5 + i / 7) % 1
                s.append(f"<path d='M{1500 + i * 60} {560 - 30 * rp * math.sin(k * math.pi):.0f} q25 -30 50 0' fill='none' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='{rp:.2f}'/>")
            s.append(f"<g opacity='{rp:.2f}'>" + "".join(f"<ellipse cx='{1520 + i * 75}' cy='{565 + (i % 2) * 15}' rx='38' ry='22' fill='#8a8f96' stroke='{INK}' stroke-width='6'/>" for i in range(6)) + "</g>")
            s.append(interrog(1700, 420, 0.9, rp))
        return "".join(s)
    # por tierra: arrastran el barco sobre troncos
    k = t - corte
    s = [cielo("ct", "#8fd6ff", "#f0faff"), nubes(t, 110)]
    s.append(montes([(-20, 600), (300, 430), (620, 560), (900, 440), (1240, 580), (1560, 420), (1940, 560)], "#7bb4a0"))
    s.append(f"<path d='M-20 640 Q600 610 1200 640 Q1600 650 1940 630 L1940 1080 L-20 1080 Z' fill='#79b84a' stroke='{INK}' stroke-width='{LW}'/>")
    av = k * 60
    for i in range(8):
        px = (i * 260 - av * 0.6) % 2200 - 140
        s.append(pino(px, 650 + (i % 2) * 8, 0.75, ["#2f7d4a", "#3d8f55"][i % 2]))
    # troncos que ruedan
    for i in range(9):
        lx = (i * 170 - av) % 1800 + 60
        ang = -k * 180
        s.append(f"<g transform='translate({lx:.0f},850)'><ellipse rx='40' ry='40' fill='#b07a42' stroke='{INK}' stroke-width='7'/>"
                 f"<circle r='26' fill='none' stroke='#7e4a22' stroke-width='5'/><circle r='12' fill='none' stroke='#7e4a22' stroke-width='5'/>"
                 f"<line x1='-20' y1='0' x2='20' y2='0' stroke='#7e4a22' stroke-width='4' transform='rotate({ang:.0f})'/></g>")
    bx = 980 + 30 * math.sin(k * 1.2)
    s.append(f"<g transform='translate(0,{-3 * abs(math.sin(k * 5)):.1f})'>{barco_largo(bx, 790, 0.95, t, remos=0.0)}</g>")
    # vikingos que empujan y tiran
    for i, (vx, fl, col) in enumerate([(380, 1, "#3d6fb6"), (500, 1, "#c0392b"), (1500, -1, "#2e8b57"), (1620, -1, "#8e44ad")]):
        inc = 6 * math.sin(k * 5 + i)
        s.append(f"<g transform='rotate({inc * fl:.1f},{vx},900)'>{vikingo(vx, 905, 0.75, t, tunica=col, pelo=['#d9822b', '#f1d27a', '#8b5a2b', '#c0392b'][i], flip=fl, brazo=0.35)}</g>")
    s.append(f"<path d='M1430 690 Q1300 700 1340 760' fill='none' stroke='#c9a06a' stroke-width='8'/>")
    s.append(destellos(bx, 600, seg(k, m[5] - corte + 0.4, m[5] - corte + 2.0), 14, 380))
    s.append(drakki(440 + 20 * math.sin(t), 380 + 15 * math.sin(t * 1.6), 0.5, t, vuela=1.0, ang=4 * math.sin(t * 2), mira=1, sonrie=1))
    return "".join(s)


def esc_bano(t, dur, m):
    s = [cielo("cn", "#2a1f5c", "#7a4f9a")]
    for x, y, r, f in ESTRELLAS:
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * (0.7 + 0.3 * math.sin(t * 3 + f)):.1f}' fill='#fff8d8'/>")
    s.append(f"<circle cx='1650' cy='170' r='60' fill='#fff3c4' stroke='{INK}' stroke-width='7'/>")
    s.append(montes([(-20, 560), (260, 420), (560, 520), (900, 400), (1260, 520), (1600, 410), (1940, 540)], "#3b3f73"))
    s.append(f"<rect x='0' y='560' width='{W}' height='70' fill='#4a6fa8' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M-20 620 Q600 600 1200 625 Q1600 630 1940 615 L1940 1080 L-20 1080 Z' fill='#4f7f3a' stroke='{INK}' stroke-width='{LW}'/>")
    # tienda vikinga
    s.append(f"<path d='M180 860 L330 600 L480 860 Z' fill='#e8d8b0' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M300 860 L330 700 L360 860 Z' fill='#3a2414' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M300 600 L360 600 M330 600 L310 560 M330 600 L350 560' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
    # hoguera
    s.append(f"<path d='M560 880 L660 850 M560 850 L660 880' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
             f"<path d='M560 880 L660 850 M560 850 L660 880' stroke='#8a5a2b' stroke-width='9' stroke-linecap='round'/>")
    fl = 10 * math.sin(t * 9)
    s.append(f"<circle cx='610' cy='820' r='110' fill='#ffb347' opacity='0.22'/>"
             f"<path d='M570 860 Q560 {800 + fl:.0f} 610 {740 - fl:.0f} Q660 {800 - fl:.0f} 650 860 Z' fill='#ff8a3d' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M592 860 Q590 {820 - fl:.0f} 612 {790 + fl:.0f} Q632 {820 + fl:.0f} 628 860 Z' fill='#ffd23f'/>")
    # bañera de madera con el vikingo (vapor y burbujas)
    tx, ty = 1050, 880
    for i in range(6):
        k = (t * 0.5 + i / 6) % 1
        s.append(f"<circle cx='{tx - 60 + i * 25 + 25 * math.sin(k * 6 + i):.0f}' cy='{ty - 190 - k * 260:.0f}' r='{20 + k * 40:.0f}' fill='#ffffff' opacity='{0.35 * (1 - k):.2f}'/>")
    pein = seg(t, m[1] - 0.2, m[1] + 0.6)
    ang_brazo = 0.75 if pein > 0 else 0.2
    s.append(vikingo(tx, ty - 40, 1.15, t, tunica="#f1c27d", pelo="#e0a040", casco=False, brazo=ang_brazo, boca=1))
    if pein > 0:   # peine de asta peinando la barba
        px = tx + 90 + 10 * math.sin(t * 8); py = ty - 270 + 26 * math.sin(t * 4)
        s.append(f"<g transform='translate({px:.0f},{py:.0f}) rotate(-20) scale({0.8 + 0.4 * pein:.2f})' opacity='{pein:.2f}'>"
                 f"<path d='M-50 -16 Q0 -34 50 -16 L50 0 L-50 0 Z' fill='#f2e3c0' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 + "".join(f"<line x1='{-44 + i * 11}' y1='0' x2='{-44 + i * 11}' y2='26' stroke='{INK}' stroke-width='5'/>" for i in range(9))
                 + f"<circle cx='-20' cy='-12' r='4' fill='{INK}'/><circle cx='20' cy='-12' r='4' fill='{INK}'/></g>")
        s.append(destellos(px, py, seg(t, m[1] + 0.2, m[1] + 1.6), 10, 120))
    s.append(f"<path d='M{tx - 170} {ty - 140} L{tx + 170} {ty - 140} L{tx + 150} {ty} L{tx - 150} {ty} Z' fill='#b07a42' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M{tx - 165} {ty - 100} L{tx + 165} {ty - 100} M{tx - 158} {ty - 40} L{tx + 158} {ty - 40}' stroke='#5a3a1e' stroke-width='12'/>"
             f"<ellipse cx='{tx}' cy='{ty - 140}' rx='170' ry='22' fill='#9fd9ff' stroke='{INK}' stroke-width='7'/>")
    for i in range(10):   # espuma
        bx_ = tx - 140 + i * 31; by_ = ty - 150 - 8 * math.sin(t * 3 + i)
        s.append(f"<circle cx='{bx_:.0f}' cy='{by_:.0f}' r='{14 + (i % 3) * 5}' fill='#ffffff' stroke='{INK}' stroke-width='4'/>")
    # ropa limpia tendida (frase 2)
    rp = seg(t, m[2] + 1.0, m[2] + 1.8)
    if rp > 0:
        s.append(f"<path d='M1300 620 Q1480 660 1660 620' fill='none' stroke='{INK}' stroke-width='5'/>"
                 f"<line x1='1300' y1='620' x2='1300' y2='870' stroke='{INK}' stroke-width='12'/><line x1='1660' y1='620' x2='1660' y2='870' stroke='{INK}' stroke-width='12'/>")
        for i, c in enumerate(["#3d6fb6", "#c0392b", "#2e8b57"]):
            cx_ = 1360 + i * 110; cy_ = 640 + 12 * (1 - abs(i - 1)) + 4 * math.sin(t * 2 + i)
            s.append(f"<g opacity='{rp:.2f}' transform='translate({cx_:.0f},{cy_:.0f}) rotate({4 * math.sin(t * 2 + i):.1f})'>"
                     f"<path d='M-40 0 L40 0 L60 30 L40 40 L36 110 L-36 110 L-40 40 L-60 30 Z' fill='{c}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # los 7 días: el sábado se ilumina (frase 3)
    d = seg(t, m[3] - 0.1, m[3] + 0.6) * (1 - seg(t, m[4] + 1.0, m[4] + 1.6))
    if d > 0:
        for i in range(7):
            cx_ = 600 + i * 120; cy_ = 470
            sab = i == 5
            luz = seg(t, m[3] + 1.0, m[3] + 1.6) if sab else 0
            r = 42 * (1 + 0.35 * luz)
            s.append(f"<g opacity='{d:.2f}'><circle cx='{cx_}' cy='{cy_ - 20 * luz:.0f}' r='{r:.0f}' fill='{mix('#f6f0e6', '#5ac8ff', luz)}' stroke='{INK}' stroke-width='7'/>")
            if sab and luz > 0:
                for j in range(4):
                    k = (t * 0.8 + j / 4) % 1
                    s.append(f"<circle cx='{cx_ - 20 + j * 14:.0f}' cy='{cy_ - 20 - k * 70:.0f}' r='{6 + j % 2 * 4}' fill='#ffffff' fill-opacity='0.5' stroke='#ffffff' stroke-width='3' opacity='{luz * (1 - k):.2f}'/>")
                s.append(f"<path d='M{cx_ - 22} {cy_ - 22} Q{cx_} {cy_ - 50} {cx_ + 22} {cy_ - 22} Q{cx_} {cy_ + 4} {cx_ - 22} {cy_ - 22} Z' fill='#ffffff' opacity='{0.0}'/>")
            s.append("</g>")
        s.append(destellos(1200, 450, seg(t, m[3] + 1.0, m[3] + 2.6), 12, 150))
    # Drakki en el río, guiña al final
    s.append(drakki(1530, 600 + 8 * math.sin(t * 2), 0.42, t, vela=0.4, ang=3 * math.sin(t * 1.5),
                    guino=(m[4] + 0.4 < t < m[4] + 0.8), sonrie=seg(t, m[4], m[4] + 0.5), mira=-1))
    return "".join(s)


def santa_sofia(x, y, s, dorado=0.0):
    """Santa Sofía en época bizantina (sin minaretes): gran cúpula, semicúpulas y contrafuertes."""
    muro = mix("#e8b98a", "#ffcf8a", dorado); cup = mix("#8aa0b4", "#c8b07a", dorado * 0.5)
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"]
    g.append(f"<rect x='-460' y='-190' width='920' height='190' fill='{muro}' stroke='{INK}' stroke-width='{LW}'/>")
    for px in (-470, -330, 270, 410):
        g.append(f"<path d='M{px} 0 L{px} -260 L{px + 60} -260 L{px + 60} 0 Z' fill='{mix(muro, '#000000', 0.08)}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-300 -190 Q-300 -300 -170 -300 L-170 -190 Z M300 -190 Q300 -300 170 -300 L170 -190 Z' fill='{cup}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<rect x='-250' y='-330' width='500' height='140' fill='{muro}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-180' y='-380' width='360' height='60' fill='{muro}' stroke='{INK}' stroke-width='7'/>")
    for i in range(12):
        g.append(f"<path d='M{-165 + i * 28} -330 L{-165 + i * 28} -356 Q{-155 + i * 28} -368 {-145 + i * 28} -356 L{-145 + i * 28} -330 Z' fill='#3a4a6a' stroke='{INK}' stroke-width='3'/>")
    g.append(f"<path d='M-200 -380 Q-200 -560 0 -566 Q200 -560 200 -380 Z' fill='{cup}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for a in (-120, -60, 0, 60, 120):
        g.append(f"<path d='M{a * 1.6:.0f} -382 Q{a * 1.2:.0f} -500 0 -560' fill='none' stroke='{mix(cup, '#000000', 0.25)}' stroke-width='5'/>")
    g.append(f"<line x1='0' y1='-566' x2='0' y2='-610' stroke='{INK}' stroke-width='8'/><path d='M-18 -598 L18 -598' stroke='{INK}' stroke-width='8'/>")
    for px in range(-400, 420, 80):
        g.append(f"<path d='M{px - 18} -40 L{px - 18} -110 Q{px} -134 {px + 18} -110 L{px + 18} -40 Z' fill='#3a4a6a' stroke='{INK}' stroke-width='5'/>")
    for px in range(-210, 230, 70):
        g.append(f"<path d='M{px - 16} -220 L{px - 16} -270 Q{px} -290 {px + 16} -270 L{px + 16} -220 Z' fill='#3a4a6a' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


# runas de "Halfdan" (futhark joven): segmentos en una caja de 60x100
RUNAS = [
    [(0, 0, 0, 100), (-25, 30, 25, 70), (25, 30, -25, 70)],      # h
    [(0, 0, 0, 100), (-22, 55, 22, 35)],                          # a
    [(0, 0, 0, 100), (0, 0, 28, 30)],                             # l
    [(0, 0, 0, 100), (0, 30, 28, 8), (0, 55, 28, 33)],            # f
    [(0, 0, 0, 100), (0, 0, -24, 28), (0, 0, 24, 28)],            # t
    [(0, 0, 0, 100), (-22, 55, 22, 35)],                          # a
    [(0, 0, 0, 100), (-22, 35, 22, 60)],                          # n
]


def esc_sofia(t, dur, m):
    corte = m[2] - 0.2
    if t < corte:
        s = [cielo("cs", "#ffb36b", "#ffe9b8"), nubes(t, 100, "#fff3e0")]
        s.append(f"<circle cx='1600' cy='300' r='90' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<path d='M-20 700 Q600 670 1200 690 Q1600 700 1940 680 L1940 760 L-20 760 Z' fill='#d8b07a' stroke='{INK}' stroke-width='{LW}'/>")
        for i, (cx, w, h) in enumerate([(120, 160, 120), (330, 120, 90), (1520, 140, 110), (1760, 170, 130)]):
            s.append(f"<rect x='{cx - w / 2}' y='{700 - h}' width='{w}' height='{h}' fill='{['#f2d3a8', '#e8c090', '#f0c8a0', '#e6b88a'][i]}' stroke='{INK}' stroke-width='6'/>"
                     f"<path d='M{cx - w / 2 - 10} {700 - h} L{cx} {700 - h - 40} L{cx + w / 2 + 10} {700 - h} Z' fill='#c0563a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        sube = seg(t, 0, 2.0)
        s.append(santa_sofia(960, 700 + 40 * (1 - sube), 0.95, dorado=0.3))
        s.append(olas(t, 760, "#2a8fd0", "#0b4d86", id_="mb"))
        # guardias vikingos del emperador (frase 1)
        gd = seg(t, m[1] - 0.2, m[1] + 0.6)
        if gd > 0:
            for i, gx in enumerate((640, 1280)):
                s.append(vikingo(gx, 700, 0.7 * (0.7 + 0.3 * gd), t, tunica="#8e2a3a", pelo=["#e0a040", "#8b5a2b"][i], arma="hacha",
                                 escudo="#ffd23f", brazo=0.5, flip=1 if i == 0 else -1, op=gd))
        s.append(drakki(lerp(-300, 420, seg(t, 0, 2.6)), 820 + 10 * math.sin(t * 2), 0.6, t, ang=4 * math.sin(t * 1.8), remos=1.0, mira=1))
        return "".join(s)
    # dentro: galería con barandilla de mármol y runas
    k = t - corte
    s = [cielo("cg", "#5a3a1e", "#c8963c")]
    # arcos y mosaicos dorados al fondo
    for i in range(5):
        ax = 160 + i * 400
        s.append(f"<path d='M{ax - 150} 700 L{ax - 150} 330 Q{ax} 160 {ax + 150} 330 L{ax + 150} 700 Z' fill='#e9b949' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M{ax - 110} 700 L{ax - 110} 350 Q{ax} 220 {ax + 110} 350 L{ax + 110} 700 Z' fill='#3a2a5a' stroke='{INK}' stroke-width='7'/>")
        for j in range(5):
            s.append(f"<circle cx='{ax - 60 + j * 30}' cy='{400 + (j % 2) * 20}' r='{4 + 2 * math.sin(t * 3 + i + j):.1f}' fill='#ffd85a'/>")
    for i in range(6):
        cx = -40 + i * 400
        s.append(f"<rect x='{cx - 40}' y='240' width='80' height='470' fill='#7fae9a' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M{cx - 30} 300 Q{cx} 380 {cx + 20} 460 M{cx - 10} 520 Q{cx + 20} 600 {cx - 20} 680' fill='none' stroke='#5a8a76' stroke-width='5'/>"
                 f"<rect x='{cx - 58}' y='220' width='116' height='30' fill='#e8e2d6' stroke='{INK}' stroke-width='6'/>")
    # rayos de luz
    for i in range(4):
        x0 = 300 + i * 420
        s.append(f"<path d='M{x0} 0 L{x0 + 90} 0 L{x0 + 300} 1080 L{x0 + 150} 1080 Z' fill='#fff3c4' opacity='{0.10 + 0.05 * math.sin(t + i):.2f}'/>")
    # barandilla de mármol
    s.append(f"<rect x='-20' y='600' width='1960' height='320' fill='#ece7de' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='-20' y='580' width='1960' height='40' fill='#f8f5ef' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(8):
        s.append(f"<path d='M{i * 270 - 40} 640 Q{i * 270 + 60} 700 {i * 270 + 20} 780 Q{i * 270 - 20} 850 {i * 270 + 90} 900' fill='none' stroke='#cfc6b6' stroke-width='5'/>")
    # runas que aparecen rayadas (frase 3) y brillan (frase 4)
    n = len(RUNAS)
    brilla = seg(t, m[4] - 0.2, m[4] + 0.6)
    x0, y0 = 960 - (n - 1) * 85 / 2, 680
    pos_cuchillo = None
    for i, runa in enumerate(RUNAS):
        a = m[3] + 0.4 + i * 0.45
        e = seg(t, a, a + 0.4)
        if e <= 0:
            continue
        rx = x0 + i * 85
        for (xa, ya, xb, yb) in runa:
            xe, ye = lerp(xa, xb, e), lerp(ya, yb, e)
            col = mix("#6a6258", "#ffcc33", brilla)
            s.append(f"<line x1='{rx + xa * 1.2:.0f}' y1='{y0 + ya * 1.3:.0f}' x2='{rx + xe * 1.2:.0f}' y2='{y0 + ye * 1.3:.0f}' stroke='{col}' stroke-width='{12 + 4 * brilla:.0f}' stroke-linecap='round'/>")
        if e < 1:
            pos_cuchillo = (rx + 10, y0 + 100 * e * 1.3)
    if brilla > 0:
        s.append(f"<rect x='{x0 - 70:.0f}' y='{y0 - 30}' width='{(n - 1) * 85 + 140:.0f}' height='190' rx='30' fill='#ffe58a' opacity='{0.25 * brilla * (0.8 + 0.2 * math.sin(t * 5)):.2f}'/>")
        s.append(destellos(960, y0 + 60, seg(t, m[4] + 0.2, m[4] + 2.0), 16, 420))
    if pos_cuchillo:
        cx, cy = pos_cuchillo
        s.append(f"<g transform='translate({cx:.0f},{cy:.0f}) rotate(-35)'>"
                 f"<path d='M0 0 L-8 -70 L8 -70 Z' fill='#dfe6ee' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<rect x='-10' y='-120' width='20' height='52' rx='6' fill='#6b4b2a' stroke='{INK}' stroke-width='5'/></g>")
    # Drakki asoma por la izquierda y mira asombrado
    dx = lerp(-260, 420, seg(k, 0, 2.0)); dy = 430 + 14 * math.sin(t * 1.7)
    s.append(drakki(dx, dy, 0.5, t, vuela=1.0, ang=3 * math.sin(t * 2), mira=1, luz=0.5, sonrie=brilla))
    return "".join(s)


def arqueologo(x, y, s, t, cav=0.0, flip=1, col="#c8a96a"):
    return vikingo(x, y, s, t, tunica=col, pelo="#6b4b2a", casco=False, sombrero=True, arma="pala",
                   brazo=0.3 + 0.25 * cav, flip=flip, boca=0.5)


def esc_helgo(t, dur, m):
    fase_b = m[2] - 0.2      # primer plano del Buda
    fase_c = m[3] - 0.2      # ruta desde la India
    fase_d = m[4] + 1.2      # vuelta al Buda
    if t < fase_b:
        s = [cielo("ch", "#7fd0ff", "#e6f7ff"), nubes(t, 100)]
        s.append(f"<rect x='0' y='430' width='{W}' height='200' fill='#3a8fc8' stroke='{INK}' stroke-width='6'/>")
        for i in range(6):
            sx = (i * 330 + t * 40) % 2000 - 40
            s.append(f"<path d='M{sx:.0f} {470 + i * 21 % 100} q30 -12 60 0' fill='none' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='0.5'/>")
        s.append(f"<path d='M-20 600 Q300 470 800 500 Q1300 460 1700 520 Q1850 540 1940 600 L1940 1080 L-20 1080 Z' fill='#79b84a' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(casa_larga(1500, 545, 0.65)); s.append(casa_larga(260, 560, 0.55, "#9a6634"))
        s.append(pino(1750, 560, 0.6)); s.append(pino(520, 520, 0.5))
        # zanja de la excavación
        s.append(f"<path d='M640 760 L1280 760 L1240 900 L680 900 Z' fill='#8a5a3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M640 760 L1280 760' stroke='#c99a62' stroke-width='10'/>")
        for i in range(4):
            s.append(f"<line x1='{700 + i * 170}' y1='740' x2='{700 + i * 170}' y2='770' stroke='{INK}' stroke-width='8'/>")
        s.append(f"<path d='M700 745 L1210 745' stroke='#ffffff' stroke-width='4'/>")
        cav = abs(math.sin(t * 2.5))
        s.append(arqueologo(560, 830, 0.75, t, cav))
        s.append(arqueologo(1380, 830, 0.75, t + 1, abs(math.sin(t * 2.5 + 1)), flip=-1, col="#9ab0c8"))
        # brillo en la tierra (frase 1)
        br = seg(t, m[1] + 0.8, m[1] + 1.6)
        if br > 0:
            s.append(f"<circle cx='960' cy='840' r='{60 + 10 * math.sin(t * 6):.0f}' fill='#ffe58a' opacity='{0.5 * br:.2f}'/>")
            s.append(buda(960, 870, 0.16 * br, brillo=1.0, op=br))
            s.append(destellos(960, 830, seg(t, m[1] + 1.0, m[1] + 2.4), 10, 140))
        s.append(drakki(lerp(-260, 440, seg(t, 0, 2.4)), 330 + 14 * math.sin(t * 1.6), 0.5, t, vuela=1.0, ang=3 * math.sin(t * 2), mira=1, luz=br))
        return "".join(s)
    if t < fase_c or t >= fase_d:
        # primer plano: la figurita sobre un paño de terciopelo
        s = [cielo("cbu", "#3a2a5a", "#7a4a8a")]
        for i in range(12):
            a = i / 12 * 2 * math.pi + t * 0.2
            s.append(f"<path d='M960 560 L{960 + 1400 * math.cos(a):.0f} {560 + 1400 * math.sin(a):.0f} L{960 + 1400 * math.cos(a + 0.18):.0f} {560 + 1400 * math.sin(a + 0.18):.0f} Z' fill='#ffd85a' opacity='0.08'/>")
        s.append(f"<ellipse cx='960' cy='900' rx='520' ry='70' fill='#8e2a3a' stroke='{INK}' stroke-width='{LW}'/>")
        if t < fase_c:
            sube = seg(t, fase_b, fase_b + 1.2)
            y = lerp(1000, 880, sube)
            s.append(buda(960, y, 1.15 * (0.7 + 0.3 * ease(sube)), brillo=0.6 + 0.2 * math.sin(t * 3)))
            s.append(destellos(960, 600, seg(t, fase_b + 0.4, fase_b + 2.0), 14, 380))
            # medida: 8 cm, como un dedo (frase 2)
        else:
            k = seg(t, fase_d, fase_d + 0.8)
            s.append(buda(960, 880, 1.15, brillo=0.8 + 0.2 * math.sin(t * 4)))
            for x_, y_, f in CHISPAS:
                kk = (t * 0.4 + f) % 1
                s.append(f"<circle cx='{960 + x_ * 500:.0f}' cy='{860 - kk * 600 * y_:.0f}' r='{6 * (1 - kk) + 2:.0f}' fill='#fff3a8' opacity='{k * (1 - kk):.2f}'/>")
            s.append(destellos(960, 600, seg(t, fase_d + 0.2, fase_d + 1.8), 16, 420))
            a = (t - fase_d) * 1.4
            s.append(drakki(960 + 560 * math.cos(a), 620 + 160 * math.sin(a), 0.42, t, vuela=1.0, ang=6 * math.sin(t * 2), mira=-math.sin(a), sonrie=1))
        return "".join(s)
    # la ruta: de la India a Suecia
    k = t - fase_c
    s = [cielo("cm", "#9fdcff", "#f2faff"), nubes(t, 120, op=0.8)]
    s.append(f"<path d='M-20 760 Q500 720 960 750 Q1400 770 1940 740 L1940 1080 L-20 1080 Z' fill='#e8c98a' stroke='{INK}' stroke-width='{LW}'/>")
    # India / Swat: montañas nevadas y una estupa
    s.append(montes([(40, 780), (160, 560), (260, 640), (370, 520), (520, 780)], "#8a7a9a"))
    s.append(f"<path d='M160 560 L200 610 L230 590 L260 640 L300 590 L370 520 L320 560 L280 580 L240 570 L200 590 Z' fill='#f4f8ff' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='210' y='740' width='160' height='40' fill='#f2e3c0' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M220 740 Q220 650 290 650 Q360 650 360 740 Z' fill='#fff8ea' stroke='{INK}' stroke-width='7'/>"
             f"<rect x='278' y='620' width='24' height='30' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M290 620 L290 580' stroke='{INK}' stroke-width='6'/><path d='M276 600 L304 600 M280 588 L300 588' stroke='#ffd23f' stroke-width='7'/>")
    s.append(f"<path d='M440 780 Q450 700 470 660 M470 660 q-40 -10 -60 10 M470 660 q40 -14 60 6 M470 660 q-20 -30 -50 -30 M470 660 q20 -34 50 -30' fill='none' stroke='#2f7d4a' stroke-width='12' stroke-linecap='round'/>"
             f"<path d='M440 780 Q450 700 470 660' fill='none' stroke='#6b4b2a' stroke-width='10'/>")
    # Suecia: islita con casa larga y pino en un lago
    s.append(f"<ellipse cx='1640' cy='790' rx='280' ry='50' fill='#3a8fc8' stroke='{INK}' stroke-width='7'/>"
             f"<path d='M1460 790 Q1520 700 1660 705 Q1800 710 1830 790 Z' fill='#79b84a' stroke='{INK}' stroke-width='7'/>")
    s.append(casa_larga(1640, 760, 0.45)); s.append(pino(1780, 770, 0.45))
    # camino punteado en arco
    p0, p1, pc = (290, 560), (1640, 640), (960, 300)
    rec = seg(k, 0.3, 2.8)
    pts = []
    N = 40
    for i in range(int(N * rec) + 1):
        u = i / N
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * pc[0] + u * u * p1[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * pc[1] + u * u * p1[1]
        pts.append((x, y))
    for i, (x, y) in enumerate(pts):
        if i % 2 == 0:
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='9' fill='#e8382f' stroke='{INK}' stroke-width='3'/>")
    if pts:
        x, y = pts[-1]
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='55' fill='#fff3a8' opacity='0.5'/>")
        s.append(buda(x, y + 45, 0.22, brillo=0.8))
    # caravana de camellos y un barco de comercio por el camino
    cx_ = 560 + (k * 50) % 300
    s.append(f"<g transform='translate({cx_:.0f},770) scale(0.6)'>"
             f"<path d='M-60 -40 Q-40 -100 0 -80 Q30 -110 50 -60 L80 -60 L100 -110 L120 -100 L110 -40 Z' fill='#c9944e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M-50 -40 L-50 0 M-20 -40 L-20 0 M50 -40 L50 0 M80 -40 L80 0' stroke='{INK}' stroke-width='10'/></g>")
    s.append(drakki(1250 + 20 * math.sin(t), 690 + 8 * math.sin(t * 2), 0.38, t, vela=1.0, ang=3 * math.sin(t * 1.5), mira=-1))
    s.append(destellos(1640, 640, seg(k, 2.6, 4.0), 12, 220))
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
    s = [cielo("cf", "#ff8a6b", "#ffd9a0")]
    s.append(f"<circle cx='960' cy='{lerp(560, 640, seg(t, 0, dur)):.0f}' r='120' fill='#ffd166' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(nubes(t, 120, "#ffe9dc"))
    s.append(fiordo(t, 0.5, 680, "ff"))
    llega = seg(t, 0, 2.4)
    lx = lerp(-300, 470, llega) + lerp(0, -40, seg(t, m[1] - 0.5, m[1] + 1.0)); ly = 690 + 12 * math.sin(t * 2)
    s.append(drakki(lx, ly, 0.85, t, ang=4 * math.sin(t * 1.6), vela=1 - 0.6 * seg(t, m[0] + 1.5, m[0] + 3.0),
                    guino=(m[3] + 0.4 < t < m[3] + 0.8), sonrie=1, mira=1))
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
    if hecho:   # confeti
        for a, v, c in CONFETI:
            k = clamp((t - pulsa) / 2.5)
            if 0 < k < 1:
                x = 1180 + math.cos(a) * 520 * v * k
                y = by + math.sin(a) * 300 * v * k + 400 * k * k
                s.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='18' height='10' fill='{c}' transform='rotate({a * 90 + t * 300:.0f},{x:.0f},{y:.0f})' opacity='{1 - k:.2f}'/>")
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Un Buda en una isla vikinga?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Cómo llegó un Buda de la India hasta una isla vikinga?",
                "Lo verás en la última parada… y te dejará con la boca abierta.",
                "Hoy navegamos con Drakki, un barquito vikingo con cabeza de dragón.",
                "¡Suscríbete y zarpamos!"]},
    {"titulo": "1. La gran guerrera de Birka", "escena": esc_birka, "tarjeta": "CAPÍTULO 1 · LA GUERRERA DE BIRKA",
     "frases": ["Primera parada: Birka, una ciudad vikinga en una isla de Suecia.",
                "Aquí, hace más de mil años, enterraron a un gran guerrero.",
                "En su tumba había una espada, flechas que atravesaban armaduras… ¡y hasta dos caballos!",
                "Y también un tablero con fichas, un juego de estrategia para planear batallas.",
                "Durante más de cien años, todos pensaron que era un hombre.",
                "Pero en dos mil diecisiete, su ADN dio la sorpresa: ¡era una mujer!"],
     "grandes": {5: "¡UNA MUJER!"}},
    {"titulo": "2. Barcos que viajaban por tierra", "escena": esc_barcos, "tarjeta": "CAPÍTULO 2 · BARCOS QUE ANDABAN",
     "frases": ["Drakki se lanza río arriba, hacia el este, como hacían los vikingos.",
                "Sus barcos eran largos y rápidos, y tenían un truco: casi no se hundían en el agua.",
                "El barco vikingo más largo que se ha encontrado mide unos treinta y seis metros… y solo necesitaba un metro de agua para navegar.",
                "Así subían por ríos poco profundos y llegaban muy lejos, tierra adentro.",
                "¿Y si había rápidos, o el río se acababa?",
                "¡Sacaban el barco del agua y lo arrastraban por tierra, sobre troncos, hasta el siguiente río!"],
     "grandes": {2: "1 METRO", 5: "¡POR TIERRA!"}},
    {"titulo": "3. Los vikingos más presumidos", "escena": esc_bano, "tarjeta": "CAPÍTULO 3 · ¡A LA BAÑERA!",
     "frases": ["Al caer la noche acampamos junto al río… y aquí viene otra sorpresa.",
                "Imaginamos a los vikingos sucios y despeinados, pero casi todos llevaban su propio peine, de hueso o de asta.",
                "Un cronista inglés escribió que se peinaban cada día, se bañaban cada sábado y se cambiaban de ropa a menudo.",
                "Y en noruego y en danés, el nombre del sábado viene de una palabra vikinga que significa… ¡día del baño!",
                "¡Eran más presumidos de lo que crees!"],
     "grandes": {3: "¡DÍA DEL BAÑO!"}},
    {"titulo": "4. Un vikingo firmó en Santa Sofía", "escena": esc_sofia, "tarjeta": "CAPÍTULO 4 · UNA FIRMA DE MIL AÑOS",
     "frases": ["Bajamos por los ríos hasta el mar Negro y llegamos a Constantinopla, la actual Estambul.",
                "Muchos vikingos trabajaron aquí como guardaespaldas del emperador.",
                "Entramos en Santa Sofía, un templo gigantesco con una cúpula enorme.",
                "Y en una barandilla de mármol del piso de arriba hay algo increíble: runas, las letras de los vikingos.",
                "Alguien las rayó hace unos mil años, y todavía se lee un nombre: ¡Halfdan!",
                "Es como si hubiera escrito: «Halfdan estuvo aquí».",
                "Pero la última parada, de vuelta en casa, es todavía más asombrosa…"],
     "grandes": {4: "HALFDAN"}},
    {"titulo": "5. Un Buda en una isla vikinga", "escena": esc_helgo, "tarjeta": "CAPÍTULO 5 · EL BUDA VIKINGO",
     "frases": ["Volvemos a Suecia, a la isla de Helgö, en el mismo lago que Birka, donde los vikingos tenían un gran mercado.",
                "Hace unos setenta años, unos arqueólogos excavaban aquí y encontraron una figurita de bronce.",
                "¡Era un Buda sentado sobre una flor de loto, de solo ocho centímetros!",
                "Lo habían fabricado hacia el siglo sexto, muy lejos: en el norte de la India o el actual Pakistán, ¡a casi cinco mil kilómetros!",
                "Nadie sabe exactamente cómo llegó, pero seguramente pasó de mano en mano por las rutas del comercio.",
                "¡Los vikingos estaban conectados con medio mundo!"],
     "grandes": {2: "8 cm", 3: "CASI 5.000 km"}, "extra": 0.8},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y aquí termina nuestro viaje con los vikingos. ¡Drakki recoge su vela y vuelve al fiordo!",
                "Si te ha gustado, ayúdanos: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
