"""2026-12-24-c4 · Cuerpo humano: el «hueso de la risa» del codo no es un hueso: es el nervio cubital, que pasa
justo bajo la piel del codo; al golpearlo da un calambre que llega al meñique y al anular (Cleveland Clinic
«Ulnar Nerve»: «your funny bone, which isn't a bone at all… runs underneath the first layer of skin near your elbow»).

Una niña original llega rodando en su silla de ruedas de oficina a la mesa de la cocina en Nochebuena (chocolate
caliente y galletas), baja el brazo de golpe y se da en el codo con la mesa: estrella del golpe, cara de dolor y
rayos de calambre hasta la mano. Después se queda mirando el codo… y en la REVELACION todo se oscurece en modo
rayos X: se ven los huesos del brazo y el nervio amarillo brillante que pasa por el codo hasta el meñique, con
chispas que corren por él (zoom de cámara).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.0    # modo rayos X: golpe musical
MUSICA = 5

L1, L2 = 215, 205             # brazo y antebrazo
SX0, SY = 290, 1300           # hombro (con la silla ya en su sitio)
MESA_Y = 1503                 # superficie de la mesa
GOLPE = 1.38
PIEL, PIEL_OSC = "#f6c29c", "#e39f78"
JERSEY, JERSEY_OSC = "#d8343a", "#a8222b"
ST = f"stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' stroke-linecap='round'"
ST6 = f"stroke='{INK}' stroke-width='6' stroke-linejoin='round' stroke-linecap='round'"

rng = np.random.default_rng(2424)
BOMBILLAS = [(x, ['#ff4d4d', '#ffd23f', '#4dd97a', '#4db8ff', '#ff8ad8'][i % 5], rng.uniform(0, 6.28))
             for i, x in enumerate(range(40, 1080, 80))]
MOTAS = [(rng.uniform(0, W), rng.uniform(1050, 1900), rng.uniform(3, 7), rng.uniform(0, 6.28)) for _ in range(30)]


def rot(x, y, ang):
    a = math.radians(ang)
    return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)


def parpadeo(t, tiempos):
    p = 1.0
    for tp in tiempos:
        d = abs(t - tp)
        if d < 0.1: p = min(p, max(0.08, d / 0.1))
    return p


def dx_silla(t):
    return lerp(-170, 0, ease(clamp(t / 1.25)) ** 0.7)


def angulos(t):
    """a1: brazo (0 = hacia abajo, negativo = hacia la derecha); a2: antebrazo respecto al brazo."""
    rest1, rest2 = -37.0, -53.0
    if t < 1.15:
        return -140 + 8 * math.sin(t * 9), -30 + 22 * math.sin(t * 12)
    if t < GOLPE:
        k = ((t - 1.15) / (GOLPE - 1.15)) ** 2
        u1, u2 = -140 + 8 * math.sin(1.15 * 9), -30 + 22 * math.sin(1.15 * 12)
        return lerp(u1, rest1, k), lerp(u2, rest2, k)
    tr = 0.8 * math.sin(t * 55) * (1 - seg(t, 1.5, 4.8))     # tiembla por el calambre
    return rest1 + tr * 0.5, rest2 - tr * 0.5


def cinematica(t):
    dx = dx_silla(t)
    a1, a2 = angulos(t)
    S = (SX0 + dx, SY)
    ux, uy = rot(0, L1, a1)
    E = (S[0] + ux, S[1] + uy)
    return S, E, a1, a2


def mundo_ante(E, a1, a2, x, y):
    px, py = rot(x, y, a1 + a2)
    return E[0] + px, E[1] + py


def mundo_brazo(S, a1, x, y):
    px, py = rot(x, y, a1)
    return S[0] + px, S[1] + py


def nervio_puntos(S, E, a1, a2):
    """Recorrido del nervio cubital en coordenadas del dibujo: brazo (lado de atrás), detrás del codo y antebrazo
    (lado del meñique) hasta la punta del meñique."""
    pts = [mundo_brazo(S, a1, -27, y) for y in range(30, L1 + 1, 20)]
    for ang in range(0, 91, 15):     # rodea el codo por detrás, junto al bulto del hueso
        r = 24
        cx, cy = rot(0, 0, 0)
        lx = -r * math.cos(math.radians(ang)) - 4
        ly = r * math.sin(math.radians(ang)) * 0.6
        pts.append(mundo_brazo(S, a1, lx - 6, L1 + 6 + ly))
    pts += [mundo_ante(E, a1, a2, -23, y) for y in range(26, L2 + 1, 20)]
    pts += [mundo_ante(E, a1, a2, -25, L2 + 30), mundo_ante(E, a1, a2, -28, L2 + 62), mundo_ante(E, a1, a2, -30, L2 + 84)]
    return pts


def a_lo_largo(pts, f):
    """Punto a una fracción f del recorrido."""
    ls = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    tot = sum(ls); obj = f * tot
    for i, l in enumerate(ls):
        if obj <= l:
            k = obj / l if l else 0
            return lerp(pts[i][0], pts[i + 1][0], k), lerp(pts[i][1], pts[i + 1][1], k)
        obj -= l
    return pts[-1]


def brazo(t, S, a1, a2, xr):
    """Brazo derecho: manga del jersey arremangada, antebrazo y mano. xr = modo rayos X (0-1)."""
    piel = mix(PIEL, "#3a78bf", xr); osc = mix(PIEL_OSC, "#2a5a96", xr)
    jer = mix(JERSEY, "#3a78bf", xr)
    op = 1 - 0.35 * xr
    tinta = mix(INK, "#dff3ff", xr)
    st = f"stroke='{tinta}' stroke-width='{LW}' stroke-linejoin='round' stroke-linecap='round'"
    st6 = f"stroke='{tinta}' stroke-width='6' stroke-linejoin='round' stroke-linecap='round'"
    g = [f"<g transform='translate({S[0]:.1f},{S[1]:.1f}) rotate({a1:.2f})'>"]
    # brazo con manga (hasta el codo)
    g.append(f"<path d='M-42 -20 Q-46 {L1/2} -36 {L1-6} Q0 {L1+30} 36 {L1-6} Q46 {L1/2} 42 -20 Z' fill='{jer}' fill-opacity='{op:.2f}' {st}/>")
    # antebrazo
    g.append(f"<g transform='translate(0,{L1}) rotate({a2:.2f})'>")
    g.append(f"<path d='M-31 -6 Q-33 {L2/2} -27 {L2+8} L27 {L2+8} Q33 {L2/2} 31 -6 Q0 -40 -31 -6 Z' fill='{piel}' fill-opacity='{op:.2f}' {st}/>")
    # mano (palma abajo, dedos curvados hacia la mesa)
    g.append(f"<path d='M-30 {L2+2} Q-36 {L2+40} -30 {L2+70} Q-20 {L2+96} 4 {L2+92} Q30 {L2+86} 32 {L2+56} Q36 {L2+24} 28 {L2+2} Z' "
             f"fill='{piel}' fill-opacity='{op:.2f}' {st}/>")
    for k, fy in enumerate((L2 + 40, L2 + 58, L2 + 74)):
        g.append(f"<path d='M-26 {fy} Q-8 {fy + 6} 6 {fy - 2}' fill='none' stroke='{osc}' stroke-width='5' stroke-linecap='round'/>")
    # puño de la manga en el codo (arremangada)
    g.append("</g>")
    g.append(f"<path d='M-40 {L1-30} Q0 {L1-6} 40 {L1-30}' fill='none' stroke='{mix(JERSEY_OSC, '#9fd0ff', xr)}' stroke-width='10' stroke-linecap='round' opacity='{op:.2f}'/>")
    for yy in (40, 95, 150):   # rayitas blancas del jersey navideño
        g.append(f"<path d='M-30 {yy} l12 -10 l12 10 l12 -10 l12 10 l12 -10' fill='none' stroke='#fff' stroke-width='6' stroke-linecap='round' opacity='{op * (1 - xr):.2f}'/>")
    g.append("</g>")
    if xr > 0:
        g.append(huesos(S, a1, a2, xr))
    return "".join(g)


def huesos(S, a1, a2, xr):
    """Huesos en blanco para la vista de rayos X: húmero, cúbito, radio y huesos de la mano."""
    b = "#f4fbff"; c = "#bfe0ff"
    sb = f"stroke='{c}' stroke-width='5' stroke-linejoin='round'"
    g = [f"<g opacity='{xr:.3f}'><g transform='translate({S[0]:.1f},{S[1]:.1f}) rotate({a1:.2f})'><g transform='translate(8,0)'>"]
    # húmero con su cabeza y el bulto del codo (epicóndilo medial) por detrás
    g.append(f"<path d='M-12 20 L-11 {L1-30} Q-30 {L1-14} -24 {L1+4} Q-10 {L1+18} 6 {L1+10} Q24 {L1+2} 20 {L1-22} L12 {L1-34} L12 20 Z' fill='{b}' {sb}/>")
    g.append(f"<circle cx='0' cy='8' r='22' fill='{b}' {sb}/>")
    g.append(f"</g><g transform='translate(0,{L1}) rotate({a2:.2f})'><g transform='translate(6,0)'>")
    # cúbito (lado del meñique, con el olécranon) y radio
    g.append(f"<path d='M-24 -14 Q-28 6 -18 18 L-16 {L2-4} Q-14 {L2+8} -6 {L2+2} L-4 18 Q2 2 -8 -10 Z' fill='{b}' {sb}/>")
    g.append(f"<path d='M6 8 L8 {L2-6} Q12 {L2+10} 22 {L2} L20 10 Q14 -2 6 8 Z' fill='{b}' {sb}/>")
    # carpo y huesos de los dedos
    g.append(f"<ellipse cx='0' cy='{L2+14}' rx='22' ry='12' fill='{b}' {sb}/>")
    for k, (x1, x2) in enumerate(((-16, -24), (-6, -10), (4, 4), (14, 16))):
        g.append(f"<path d='M{x1} {L2+26} L{x2} {L2+62} L{x2 - 6} {L2+80}' fill='none' stroke='{b}' stroke-width='9' stroke-linecap='round'/>")
    g.append("</g></g></g></g>")
    return "".join(g)


def nina(t, dx, xr):
    """Niña original sentada: coleta, jersey navideño. Cara según el momento."""
    dolor = seg(t, GOLPE, GOLPE + 0.1) * (1 - seg(t, 4.6, 5.2))
    asombro = seg(t, 6.9, 7.3)
    tiembla = 3 * math.sin(t * 60) * dolor
    hx, hy = 250 + dx + tiembla, 1150 + 3 * math.sin(t * 2.2)
    g = []
    # torso
    g.append(f"<path d='M{200+dx} 1280 Q{190+dx} 1420 {205+dx} 1530 L{335+dx} 1530 Q{345+dx} 1400 {325+dx} 1275 Q{262+dx} 1240 {200+dx} 1280 Z' fill='{JERSEY}' {ST}/>")
    g.append(f"<path d='M{205+dx} 1460 l20 -14 l20 14 l20 -14 l20 14 l20 -14 l20 14 l20 -14' fill='none' stroke='#fff' stroke-width='7' stroke-linecap='round'/>")
    # cuello
    g.append(f"<rect x='{232+dx+tiembla*0.5:.1f}' y='1232' width='40' height='40' rx='10' fill='{PIEL}' {ST6}/>")
    # cabeza
    g.append(f"<g transform='translate({hx:.1f},{hy:.1f})'>")
    # coleta detrás (se balancea)
    col = 10 * math.sin(t * 3.4) + 18 * dolor * math.sin(t * 30)
    g.append(f"<g transform='translate(-88,-40) rotate({col:.1f})'><path d='M0 0 Q-70 10 -78 80 Q-60 60 -40 70 Q-50 30 0 14 Z' fill='#8a4520' {ST}/>"
             f"<circle cx='-2' cy='6' r='14' fill='#2fb35a' {ST6}/></g>")
    g.append(f"<circle cx='0' cy='0' r='106' fill='{PIEL}' {ST}/>")
    # pelo: flequillo y parte de atrás
    pelo_up = 14 * dolor
    g.append(f"<path d='M-104 10 Q-118 -96 -10 -110 Q{90} {-112 - pelo_up:.0f} 104 -30 Q70 -62 30 -48 Q10 -76 -20 -50 Q-50 -70 -60 -30 Q-80 -20 -78 20 Z' fill='#8a4520' {ST}/>")
    if dolor > 0.05:   # mechones de punta del susto
        for ang in (-60, -30, 0, 30):
            px, py = rot(0, -112, ang)
            qx, qy = rot(0, -112 - 26 * dolor, ang)
            g.append(f"<line x1='{px:.0f}' y1='{py:.0f}' x2='{qx:.0f}' y2='{qy:.0f}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # oreja
    g.append(f"<ellipse cx='-62' cy='12' rx='18' ry='24' fill='{PIEL}' {ST6}/>")
    # mejillas
    mej = 0.45 + 0.4 * dolor
    g.append(f"<ellipse cx='20' cy='42' rx='22' ry='13' fill='#ff7e8a' opacity='{mej:.2f}'/>")
    g.append(f"<ellipse cx='86' cy='38' rx='13' ry='11' fill='#ff7e8a' opacity='{mej:.2f}'/>")
    # ojos
    mira_x = lerp(0, 4, seg(t, 4.8, 5.4)); mira_y = lerp(0, 7, seg(t, 4.8, 5.4))
    bl = parpadeo(t, (0.7, 5.6, 6.5, 8.6, 9.6))
    grande = 1 + 0.25 * asombro
    for ex, er in ((34, 21), (84, 16)):
        if dolor > 0.5:
            g.append(f"<path d='M{ex-14} -8 L{ex+10} 2 L{ex-14} 12' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/>")
        else:
            g.append(f"<g transform='translate({ex},2) scale({grande:.3f},{grande * bl:.3f})'>"
                     f"<ellipse cx='0' cy='0' rx='{er*0.8:.0f}' ry='{er}' fill='#fff' {ST6}/>"
                     f"<circle cx='{4+mira_x:.1f}' cy='{2+mira_y:.1f}' r='{er*0.55:.1f}' fill='#3a2418'/>"
                     f"<circle cx='{mira_x:.1f}' cy='{-3+mira_y:.1f}' r='{er*0.2:.1f}' fill='#fff'/></g>")
    # cejas
    ceja = lerp(0, -10, seg(t, 4.8, 5.4) * (1 - asombro)) - 8 * asombro
    g.append(f"<path d='M18 {-30+ceja:.0f} Q34 {-40+ceja:.0f} 50 {-32+ceja:.0f}' fill='none' stroke='#5a2a12' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<path d='M72 {-34-dolor*4:.0f} Q84 {-42:.0f} 96 {-34:.0f}' fill='none' stroke='#5a2a12' stroke-width='6' stroke-linecap='round'/>")
    # nariz
    g.append(f"<path d='M100 14 Q116 26 100 34' fill='{PIEL}' {ST6}/>")
    # boca
    if dolor > 0.5:
        g.append(f"<path d='M40 62 Q52 50 64 62 Q76 74 88 60 Q84 90 62 88 Q42 86 40 62 Z' fill='#7a1f2b' {ST6}/>")
    elif t < GOLPE:
        g.append(f"<path d='M38 58 Q64 92 92 56 Z' fill='#7a1f2b' {ST6}/><path d='M50 70 Q64 80 80 68' fill='#ff8a9a'/>")
    elif asombro > 0.3:
        g.append(f"<ellipse cx='66' cy='70' rx='{12 + 5 * asombro:.1f}' ry='{14 + 6 * asombro:.1f}' fill='#7a1f2b' {ST6}/>")
    else:
        g.append(f"<ellipse cx='68' cy='66' rx='9' ry='11' fill='#7a1f2b' {ST6}/>")
    # gotas de sudor
    if 1.6 < t < 4.9:
        for i, (gx, gy0) in enumerate(((-30, -90), (110, -60))):
            ff = ((t * 1.3 + i * 0.5) % 1)
            g.append(f"<path d='M{gx} {gy0 + 40*ff:.0f} q-12 18 0 26 q12 -8 0 -26 Z' fill='#8fdcff' opacity='{(1-ff)*0.9:.2f}' {ST6}/>")
    g.append("</g>")
    return "".join(g)


def silla(t, dx):
    rueda = -lerp(0, 560, ease(clamp(t / 1.25)) ** 0.7)
    g = [f"<rect x='{118+dx}' y='1250' width='62' height='290' rx='26' fill='#2f8fb5' {ST}/>",
         f"<rect x='{140+dx}' y='1520' width='40' height='30' fill='#555' {ST6}/>",
         f"<rect x='{228+dx}' y='1560' width='24' height='210' fill='#9aa3ad' {ST}/>",
         f"<path d='M{120+dx} 1790 L{360+dx} 1790' stroke='{INK}' stroke-width='24' stroke-linecap='round'/>",
         f"<path d='M{120+dx} 1790 L{360+dx} 1790' stroke='#6b737d' stroke-width='12' stroke-linecap='round'/>"]
    for wx in (130, 240, 350):
        g.append(f"<g transform='translate({wx+dx},1820) rotate({rueda:.0f})'><circle r='26' fill='#3b3f46' {ST6}/>"
                 f"<line x1='-14' y1='0' x2='14' y2='0' stroke='#9aa3ad' stroke-width='5'/></g>")
    g.append(f"<rect x='{140+dx}' y='1522' width='210' height='44' rx='18' fill='#38a8d6' {ST}/>")
    return "".join(g)


def piernas(dx):
    return (f"<path d='M{215+dx} 1520 L{455+dx} 1520 Q{485+dx} 1540 {475+dx} 1575 L{220+dx} 1580 Z' fill='#3d5aa8' {ST}/>"
            f"<path d='M{430+dx} 1560 L{470+dx} 1560 L{478+dx} 1800 L{432+dx} 1800 Z' fill='#3d5aa8' {ST}/>"
            f"<path d='M{420+dx} 1798 Q{424+dx} 1772 {470+dx} 1772 Q{528+dx} 1774 {530+dx} 1806 Z' fill='#e8e2d6' {ST}/>")


def mesa(t):
    g = [f"<rect x='395' y='1555' width='42' height='290' fill='#a0612f' {ST}/>",
         f"<rect x='1010' y='1555' width='42' height='290' fill='#a0612f' {ST}/>",
         f"<rect x='380' y='1540' width='720' height='34' fill='#8a5228' {ST}/>",
         f"<rect x='370' y='{MESA_Y}' width='740' height='40' rx='8' fill='#c9823f' {ST}/>",
         f"<path d='M400 {MESA_Y+14} L1080 {MESA_Y+14}' stroke='#e3a463' stroke-width='6' stroke-linecap='round'/>"]
    # plato con galletas
    g.append(f"<ellipse cx='835' cy='{MESA_Y-6}' rx='95' ry='16' fill='#f4f6fa' {ST6}/>")
    for i, (gx, gy) in enumerate(((800, MESA_Y - 30), (860, MESA_Y - 26), (830, MESA_Y - 52))):
        g.append(f"<g transform='translate({gx},{gy})'><path d='M-22 -20 L22 -20 L28 20 L-28 20 Z' fill='#c97b3a' {ST6}/>"
                 f"<circle cx='-8' cy='-4' r='4' fill='#fff'/><circle cx='8' cy='-4' r='4' fill='#fff'/>"
                 f"<path d='M-12 8 Q0 16 12 8' fill='none' stroke='#fff' stroke-width='4' stroke-linecap='round'/></g>")
    # taza de chocolate con vapor
    g.append(f"<path d='M1040 {MESA_Y-90} q40 0 40 30 q0 30 -40 28' fill='none' stroke='{INK}' stroke-width='18'/>"
             f"<path d='M1040 {MESA_Y-90} q40 0 40 30 q0 30 -40 28' fill='none' stroke='#2fb35a' stroke-width='8'/>")
    g.append(f"<path d='M945 {MESA_Y-112} L1045 {MESA_Y-112} L1035 {MESA_Y-4} Q995 {MESA_Y+6} 955 {MESA_Y-4} Z' fill='#2fb35a' {ST}/>")
    g.append(f"<ellipse cx='995' cy='{MESA_Y-112}' rx='50' ry='12' fill='#6b3a1c' {ST6}/>")
    g.append(f"<circle cx='980' cy='{MESA_Y-60}' r='14' fill='#fff' opacity='0.9'/><circle cx='1010' cy='{MESA_Y-48}' r='9' fill='#fff' opacity='0.9'/>")
    for i in range(3):
        f = (t * 0.45 + i / 3) % 1
        x0 = 970 + i * 25
        y0 = MESA_Y - 130 - 160 * f
        g.append(f"<path d='M{x0} {y0+60:.0f} q-16 -20 0 -40 q16 -20 0 -40' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='{0.75*math.sin(math.pi*f):.2f}'/>")
    return "".join(g)


def fondo(t):
    g = [f"<rect width='{W}' height='{H}' fill='url(#pared)'/>"]
    for x in range(0, W + 1, 90):
        g.append(f"<rect x='{x}' y='0' width='45' height='1760' fill='#ffe9c4' opacity='0.45'/>")
    # guirnalda de luces de Navidad
    g.append(f"<path d='M-20 960 Q270 1040 540 970 Q810 900 1100 990' fill='none' stroke='#2a6b3a' stroke-width='10'/>")
    for x, c, ph in BOMBILLAS:
        u = x / 1080
        if u < 0.5:
            k = u / 0.5; y = (1 - k) ** 2 * 960 + 2 * (1 - k) * k * 1040 + k * k * 970
        else:
            k = (u - 0.5) / 0.5; y = (1 - k) ** 2 * 970 + 2 * (1 - k) * k * 900 + k * k * 990
        br = 0.55 + 0.45 * math.sin(t * 4 + ph)
        g.append(f"<circle cx='{x}' cy='{y+22:.0f}' r='{34*br:.0f}' fill='{c}' opacity='0.25'/>")
        g.append(f"<ellipse cx='{x}' cy='{y+22:.0f}' rx='11' ry='16' fill='{mix('#ffffff', c, 0.5 + 0.5*br)}' {ST6}/>")
        g.append(f"<rect x='{x-7}' y='{y:.0f}' width='14' height='10' fill='#555' stroke='{INK}' stroke-width='4'/>")
    # zócalo y suelo de madera
    g.append(f"<rect x='0' y='1740' width='{W}' height='30' fill='#e8d2b0' {ST6}/>")
    g.append(f"<rect x='0' y='1768' width='{W}' height='160' fill='#b8743f'/>")
    for y in (1810, 1860):
        g.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#8f5428' stroke-width='5'/>")
    for i, x in enumerate(range(60, W, 220)):
        y1 = 1768 if i % 2 else 1810
        g.append(f"<line x1='{x}' y1='{y1}' x2='{x}' y2='{y1+42}' stroke='#8f5428' stroke-width='5'/>")
    return "".join(g)


def estrella_golpe(t, cx, cy):
    k = clamp((t - GOLPE) / 0.8)
    if t < GOLPE or k >= 1: return ""
    sc = (0.4 + 0.9 * math.sin(math.pi * min(1, k * 1.6) / 2)) * (1 - k ** 3)
    pts = []
    for i in range(16):
        r = 95 if i % 2 == 0 else 42
        a = math.radians(i * 22.5 + 8)
        pts.append(f"{r*math.cos(a):.0f},{r*math.sin(a):.0f}")
    pts2 = [f"{float(p.split(',')[0])*0.55:.0f},{float(p.split(',')[1])*0.55:.0f}" for p in pts]
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({sc:.3f}) rotate({k*40:.0f})'>"
            f"<polygon points='{' '.join(pts)}' fill='#ffd23f' {ST}/>"
            f"<polygon points='{' '.join(pts2)}' fill='#fff7c8'/></g>")


def rayos_calambre(t, E, a1, a2):
    """Zigzags eléctricos alrededor del antebrazo y la mano mientras duele."""
    v = seg(t, GOLPE, GOLPE + 0.15) * (1 - seg(t, 4.4, 5.0))
    if v <= 0.02: return ""
    g = []
    paso = int(t / 0.07)
    r2 = np.random.default_rng(paso)
    for lado in (1, -1):
        pts = []
        for i in range(9):
            y = 10 + i * (L2 + 80) / 8
            x = lado * (52 + r2.uniform(-12, 18))
            pts.append(mundo_ante(E, a1, a2, x, y))
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='16' stroke-linejoin='round' stroke-linecap='round' opacity='{v:.2f}'/>")
        g.append(f"<path d='{d}' fill='none' stroke='#ffe14d' stroke-width='8' stroke-linejoin='round' stroke-linecap='round' opacity='{v:.2f}'/>")
    # chispas en los dedos
    for i in range(4):
        fx, fy = mundo_ante(E, a1, a2, -20 + r2.uniform(-30, 30), L2 + 95 + r2.uniform(0, 30))
        g.append(f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='{r2.uniform(6, 11):.0f}' fill='#fff7a8' stroke='{INK}' stroke-width='4' opacity='{v:.2f}'/>")
    return "".join(g)


def nervio(t, S, E, a1, a2, xr, tension):
    pts = nervio_puntos(S, E, a1, a2)
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    g = []
    if tension > 0.01 and xr < 0.99:   # antes de la revelación: brillo que late en el codo
        cx, cy = mundo_brazo(S, a1, -10, L1 + 10)
        p = tension * (0.6 + 0.4 * math.sin(t * 12))
        g.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{40 + 50*tension:.0f}' fill='url(#chispa)' opacity='{p*(1-xr):.2f}'/>")
    if xr <= 0: return "".join(g)
    g.append(f"<path d='{d}' fill='none' stroke='#ffd23f' stroke-width='26' stroke-linecap='round' stroke-linejoin='round' opacity='{0.25*xr:.2f}'/>")
    g.append(f"<path d='{d}' fill='none' stroke='#ffe14d' stroke-width='10' stroke-linecap='round' stroke-linejoin='round' opacity='{xr:.2f}'/>")
    g.append(f"<path d='{d}' fill='none' stroke='#fffbe0' stroke-width='4' stroke-linecap='round' stroke-linejoin='round' opacity='{xr:.2f}'/>")
    # chispas que viajan por el nervio hasta el meñique
    for i in range(4):
        f = ((t - REVELACION) * 0.75 + i / 4) % 1
        x, y = a_lo_largo(pts, f)
        r = 10 + 3 * math.sin(t * 20 + i)
        g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r*2.2:.1f}' fill='url(#chispa)' opacity='{xr:.2f}'/>")
        g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r*0.6:.1f}' fill='#ffffff' opacity='{xr:.2f}'/>")
    # destello del codo
    cx, cy = mundo_brazo(S, a1, -10, L1 + 10)
    g.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{60 + 10*math.sin(t*8):.0f}' fill='url(#chispa)' opacity='{0.9*xr:.2f}'/>")
    return "".join(g)


def frame(t):
    S, E, a1, a2 = cinematica(t)
    dx = dx_silla(t)
    xr = seg(t, REVELACION, REVELACION + 0.55)
    tension = seg(t, 5.0, 6.9)
    z = 1 + 0.28 * seg(t, 6.85, 8.0) + 0.03 * seg(t, 8.0, 10)
    defs = ("<linearGradient id='pared' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ffd9a8'/>"
            "<stop offset='0.6' stop-color='#ffcf94'/><stop offset='1' stop-color='#f7bd7d'/></linearGradient>"
            "<radialGradient id='chispa'><stop offset='0' stop-color='#fffbe0' stop-opacity='1'/>"
            "<stop offset='0.4' stop-color='#ffe14d' stop-opacity='0.8'/><stop offset='1' stop-color='#ffb300' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='rx' cx='0.45' cy='0.75' r='0.7'><stop offset='0' stop-color='#1e4f8a'/><stop offset='1' stop-color='#0a1838'/></radialGradient>")
    esc = [fondo(t), silla(t, dx), piernas(dx), mesa(t)]
    # motas de luz flotando
    for mx, my, mr, ph in MOTAS:
        yy = (my - t * 25) % 900 + 1020
        esc.append(f"<circle cx='{mx + 15*math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{mr:.1f}' fill='#fff6d8' opacity='0.35'/>")
    # modo rayos X: el fondo se oscurece y la niña y su brazo quedan delante
    if xr > 0:
        esc.append(f"<rect x='-200' y='-200' width='{W+400}' height='{H+400}' fill='url(#rx)' opacity='{0.88*xr:.3f}'/>")
        for i in range(12):   # rejilla suave de "pantalla de rayos X"
            esc.append(f"<line x1='-200' y1='{900 + i*90}' x2='{W+200}' y2='{900 + i*90}' stroke='#5fb0ff' stroke-width='2' opacity='{0.18*xr:.2f}'/>")
    esc.append(nina(t, dx, xr))
    esc.append(brazo(t, S, a1, a2, xr))
    esc.append(nervio(t, S, E, a1, a2, xr, tension))
    esc.append(rayos_calambre(t, E, a1, a2))
    contacto = mundo_brazo(S, a1, 0, L1 + 34)
    esc.append(estrella_golpe(t, contacto[0] + 10, contacto[1] - 6))
    cuerpo = zoom(520, 1480, z, zoom(540, 1840, 1.1, "".join(esc)))
    flash = math.sin(math.pi * clamp((t - REVELACION) / 0.3)) if t >= REVELACION else 0
    if flash > 0:
        cuerpo += f"<rect width='{W}' height='{H}' fill='#eaf6ff' opacity='{0.55*flash:.2f}'/>"
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{cuerpo}</svg>")
