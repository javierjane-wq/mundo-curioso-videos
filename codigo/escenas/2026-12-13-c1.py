"""2026-12-13-c1 · Animales: las cuernas del wapití se caen y vuelven a crecer cada año.

Las cuernas de los ciervos son hueso: se caen cada año al final del invierno y enseguida crecen otras
nuevas, cubiertas de «terciopelo». Son el hueso que más rápido crece del mundo: las del wapití
(ciervo canadiense) crecen unos 2,5 cm (una pulgada) al día (U.S. Fish & Wildlife Service,
«Eight points about antlers»; Virginia DWR, «All about antlers»).

Composición: un wapití macho original entra caminando por un prado nevado con un bosque de pinos
detrás; sacude la cabeza y las dos cuernas caen a la nieve. La nieve se funde, llega la primavera
(hierba, flores, mariposas) y le asoman dos brotes de terciopelo; en la REVELACION las cuernas nuevas
crecen de golpe hasta ser enormes, con un halo dorado y zoom de cámara.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.6
MUSICA = 5

rng = np.random.default_rng(1213)
SNOW = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 10), rng.uniform(60, 140), rng.uniform(0, 6.28)) for _ in range(90)]
PINES = [(60, 1330, 1.05), (210, 1290, 1.25), (390, 1345, 0.9), (880, 1300, 1.2), (1030, 1340, 1.0), (640, 1320, 0.8)]
FLOWERS = [(90, 1700, "#ff6b8b"), (250, 1780, "#ffd23f"), (980, 1690, "#ffffff"), (1040, 1800, "#ff6b8b"),
           (560, 1860, "#ffd23f"), (160, 1880, "#ffffff"), (870, 1880, "#c77dff"), (420, 1760, "#c77dff")]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(120, 330), rng.uniform(5, 11), rng.uniform(0, 6.28)) for _ in range(24)]
CLOUDS = [(180, 520, 1.2), (820, 380, 1.0), (520, 760, 0.85)]

EX, EY, ES = 470, 1520, 0.85          # posición y escala del wapití
BASE_L = (262, -305)                 # base de las cuernas (coordenadas locales del wapití)
PIVOT = (235, -225)                  # giro de la cabeza


# ---------- cuernas ----------
BEAM = [(0, 0), (-20, -90), (-60, -190), (-95, -290), (-92, -380), (-62, -432)]
TINES = [((-6, -28), (72, -66), 0.15), ((-24, -100), (58, -152), 0.35), ((-62, -196), (8, -280), 0.55),
         ((-93, -292), (-28, -362), 0.75)]


def cuerna(g, velvet, dark=False):
    """Cuerna (rama principal + puntas) con la base en (0,0); g = crecimiento 0..1."""
    if g <= 0.01:
        return ""
    pts = [(x * g, y * g) for x, y in BEAM]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    for (ax, ay), (bx, by), th in TINES:
        k = clamp((g - th) / 0.25)
        if k > 0:
            sx, sy = ax * g, ay * g
            ex, ey = sx + (bx - ax) * g * k, sy + (by - ay) * g * k
            d += f" M{sx:.1f} {sy:.1f} L{ex:.1f} {ey:.1f}"
    wi = lerp(16, 34, clamp(g * 1.4))
    if velvet:
        col = "#7b4f30" if dark else "#9a6a42"; hi = "#b98a5e"
    else:
        col = "#c9b48c" if dark else "#efe0bd"; hi = "#fff7e4"
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{wi + 14:.1f}' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{wi:.1f}' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{hi}' stroke-width='{wi * 0.28:.1f}' stroke-linecap='round' stroke-linejoin='round' opacity='0.6' transform='translate(-3,-2)'/>")


def pata(hx, hy, ang, col, largo=175):
    """Pata con articulación y pezuña, girada desde la cadera."""
    return (f"<g transform='translate({hx},{hy}) rotate({ang:.1f})'>"
            f"<path d='M-26 -10 L26 -10 L18 {largo * 0.55:.0f} L14 {largo:.0f} L-14 {largo:.0f} L-20 {largo * 0.55:.0f} Z' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-17 {largo - 2:.0f} L17 {largo - 2:.0f} L20 {largo + 26:.0f} L-20 {largo + 26:.0f} Z' fill='#3a2418' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def wapiti(t):
    walk = t < 2.3
    x = lerp(60, EX, seg(t, 0, 2.2))
    ph = t * 9
    sw = (24 * math.sin(ph)) if walk else 0
    bob = (7 * abs(math.sin(ph))) if walk else 3 * math.sin(t * 2.2)
    # cabeza: asiente al andar, sacudida 2,8-3,5 s, mira arriba en la revelación
    shake = 14 * math.sin((t - 2.8) * 38) * (1 - seg(t, 3.0, 3.5)) if 2.8 < t < 3.5 else 0
    head = (3 * math.sin(ph) if walk else 0) + shake - 6 * seg(t, 6.0, 6.6) + 2 * math.sin(t * 1.7)
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    surpr = seg(t, 3.4, 3.7) * (1 - seg(t, 4.6, 5.2))
    happy = seg(t, 6.8, 7.3)
    ear = 10 * math.sin(t * 5) if (t % 3.3) < 0.5 else 0
    tail = 12 * math.sin(t * 7)
    old = t < 3.3                                   # cuernas viejas aún puestas
    grow = 0 if t < 5.0 else (lerp(0, 0.16, seg(t, 5.0, 6.5)) if t < REVELACION else lerp(0.16, 1.0, seg(t, REVELACION, 7.4)))
    g_ant = 1.0 if old else grow
    velvet = not old

    s = [f"<g transform='translate({x:.1f},{EY + bob * 0.5:.1f}) scale({ES})'>"]
    s.append("<ellipse cx='90' cy='238' rx='290' ry='30' fill='#000' opacity='0.18'/>")
    # patas del lado lejano
    s.append(pata(-140, 50, -sw, "#4a2c19"))
    s.append(pata(140, 55, sw, "#4a2c19"))
    # cola
    s.append(f"<g transform='translate(-205,-40) rotate({tail:.1f})'><ellipse cx='-12' cy='18' rx='20' ry='30' fill='#f3e2bd' stroke='{INK}' stroke-width='7'/></g>")
    # cuerpo
    s.append(f"<path d='M-215 -30 Q-220 -95 -130 -105 L120 -105 Q220 -100 225 -20 Q230 70 150 95 L-140 95 Q-225 80 -215 -30 Z' fill='#c99a62' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M-140 88 Q0 112 150 88 Q100 60 -100 64 Z' fill='#a8784a' opacity='0.8'/>")
    # grupa clara
    s.append(f"<path d='M-213 -40 Q-215 -100 -140 -103 Q-110 -40 -150 60 Q-205 50 -213 -40 Z' fill='#f1dfb8' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # patas del lado cercano
    s.append(pata(-115, 60, sw, "#5c381f"))
    s.append(pata(165, 60, -sw, "#5c381f"))
    # cuello oscuro con melena
    s.append(f"<path d='M110 -95 C150 -170 190 -240 225 -282 L300 -238 C275 -170 240 -90 210 20 L170 40 L150 10 L135 40 L115 0 Z' fill='#6e4226' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cabeza (gira desde PIVOT)
    px, py = PIVOT
    s.append(f"<g transform='translate({px},{py}) rotate({head:.1f}) translate({-px},{-py})'>")
    bx, by = BASE_L
    # cuerna del lado lejano (detrás de la cabeza)
    if g_ant > 0.01 and (old or grow > 0):
        s.append(f"<g transform='translate({bx - 26},{by + 6}) rotate(-6)'>{cuerna(g_ant, velvet, dark=True)}</g>")
    elif not old:
        s.append(f"<circle cx='{bx - 26}' cy='{by + 6}' r='13' fill='#5a3620' stroke='{INK}' stroke-width='6'/>")
    # oreja
    s.append(f"<g transform='translate(232,-292) rotate({-35 + ear:.1f})'><path d='M0 0 Q-20 -55 -8 -92 Q22 -60 18 0 Z' fill='#8a5a36' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M2 -10 Q-8 -50 -4 -74 Q12 -50 10 -10 Z' fill='#e9b9a0'/></g>")
    # cabeza
    s.append(f"<path d='M222 -300 Q270 -340 318 -300 L398 -236 Q418 -200 386 -186 L306 -184 Q242 -192 222 -246 Z' fill='#8a5a36' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M330 -268 L398 -234 Q414 -206 388 -192 L340 -190 Q356 -228 330 -268 Z' fill='#5a3620'/>")
    s.append(f"<ellipse cx='392' cy='-218' rx='13' ry='9' fill='{INK}'/>")
    s.append(f"<path d='M352 -194 Q372 -184 390 -192' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # ojo grande
    es = 1 + 0.25 * surpr
    s.append(f"<g transform='translate(282,-262) scale({es:.3f},{es * blink * (1 - 0.45 * happy):.3f})'>"
             f"<ellipse rx='26' ry='28' fill='#fff' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='7' cy='2' r='15' fill='#2b1a10'/><circle cx='12' cy='-5' r='6' fill='#fff'/></g>")
    s.append(f"<path d='M258 {-298 - 12 * surpr:.1f} Q282 {-310 - 14 * surpr:.1f} 306 {-296 - 10 * surpr:.1f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # cuerna del lado cercano
    if old or grow > 0:
        s.append(f"<g transform='translate({bx},{by})'>{cuerna(g_ant, velvet)}</g>")
    if not old:
        s.append(f"<ellipse cx='{bx}' cy='{by + 2}' rx='17' ry='10' fill='#6e4226' stroke='{INK}' stroke-width='6'/>")
    s.append("</g></g>")
    return "".join(s), x


def caida(t, lado):
    """Cuerna vieja cayendo a la nieve (en coordenadas de pantalla)."""
    k = seg(t, 3.3, 3.95)
    hx, hy = EX + BASE_L[0] * ES, EY + BASE_L[1] * ES
    if lado > 0:
        x1, y1, r1 = hx + 20, EY + 300, 80
    else:
        x1, y1, r1 = hx - 250, EY + 250, -72
        hx -= 22
    xx = lerp(hx, x1, k); yy = lerp(hy, y1, k) - 140 * math.sin(math.pi * k)
    rot = lerp(0, r1, k)
    if t > 3.95:
        rot += 3 * math.sin((t - 3.95) * 20) * math.exp(-(t - 3.95) * 6)
    return f"<g transform='translate({xx:.1f},{yy:.1f}) rotate({rot:.1f}) scale({ES})'>{cuerna(1.0, False, dark=lado < 0)}</g>"


def pino(x, y, sc, nieve):
    s = [f"<g transform='translate({x},{y}) scale({sc})'>",
         f"<rect x='-14' y='120' width='28' height='70' fill='#6b4128' stroke='{INK}' stroke-width='7'/>"]
    for i, (w_, top) in enumerate(((120, 40), (95, -40), (70, -115))):
        s.append(f"<path d='M{-w_} {top + 95} L0 {top - 40} L{w_} {top + 95} Z' fill='#2f7a4a' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>")
        if nieve > 0.02:
            s.append(f"<path d='M{-w_ * 0.45:.0f} {top + 18} L0 {top - 40} L{w_ * 0.45:.0f} {top + 18} Q{w_ * 0.2:.0f} {top + 30} 0 {top + 20} Q{-w_ * 0.2:.0f} {top + 30} {-w_ * 0.45:.0f} {top + 18} Z' fill='#ffffff' opacity='{nieve:.2f}'/>")
    s.append("</g>")
    return "".join(s)


def frame(t):
    spring = seg(t, 4.6, 6.4)
    rev = seg(t, REVELACION, 7.4)
    top = mix(mix("#8ea7c2", "#4fb3ec", spring), "#7fd0ff", 0.4 * rev)
    low = mix(mix("#dde6ef", "#c9f0ff", spring), "#fff1c4", 0.6 * rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff6c8' stop-opacity='{0.95 * rev:.3f}'/>"
            f"<stop offset='0.45' stop-color='#ffd23f' stop-opacity='{0.55 * rev:.3f}'/><stop offset='1' stop-color='#ffb000' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='sun'><stop offset='0' stop-color='#fffbe0' stop-opacity='{spring:.3f}'/><stop offset='1' stop-color='#ffe27a' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.16 * rev
    cx, cy = 650, 1180
    s.append(f"<g transform='translate({cx},{cy}) scale({z:.4f}) translate({-cx},{-cy})'>")
    # Sol de primavera
    if spring > 0.02:
        s.append(f"<circle cx='900' cy='{lerp(1050, 760, spring):.0f}' r='220' fill='url(#sun)'/>")
        s.append(f"<circle cx='900' cy='{lerp(1050, 760, spring):.0f}' r='70' fill='#ffe066' stroke='#ffb347' stroke-width='8' opacity='{spring:.2f}'/>")
    # nubes
    for i, (nx, ny, sc) in enumerate(CLOUDS):
        dx = (t * 16 * (1 + 0.3 * i)) % 1500 - 300
        col = mix("#eef3f8", "#ffffff", spring)
        s.append(f"<g transform='translate({(nx + dx) % 1500 - 250:.0f},{ny}) scale({sc})'>"
                 f"<path d='M0 60 Q10 0 70 15 Q100 -35 165 5 Q230 -10 245 60 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.92'/></g>")
    # montañas lejanas
    m1 = mix("#8b9fbf", "#6b8fc9", spring)
    s.append(f"<path d='M-20 1260 L180 1060 L330 1190 L520 1010 L720 1200 L880 1070 L1100 1250 L1100 1400 L-20 1400 Z' fill='{m1}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M180 1060 L230 1110 L200 1100 L160 1125 L130 1110 Z M520 1010 L580 1068 L540 1060 L500 1085 L470 1060 Z M880 1070 L930 1112 L895 1105 L860 1122 L835 1110 Z' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # prado lejano
    g1 = mix("#e9eff5", "#5fb04a", spring)
    s.append(f"<path d='M0 1390 Q300 1340 600 1385 T1080 1370 L1080 1920 L0 1920 Z' fill='{g1}' stroke='{INK}' stroke-width='{LW}'/>")
    for px_, py_, sc in PINES:
        s.append(pino(px_, py_, sc, 1 - spring))
    # suelo cercano
    g2 = mix("#f6f9fc", "#7cc957", spring)
    s.append(f"<path d='M0 1600 Q280 1560 560 1600 T1080 1590 L1080 1920 L0 1920 Z' fill='{g2}' stroke='{INK}' stroke-width='{LW}'/>")
    # manchas de nieve que se derriten
    for mx, my, mr in ((150, 1690, 120), (930, 1760, 140), (540, 1880, 160)):
        rr = mr * (1 - seg(t, 4.7, 6.3))
        if rr > 3:
            s.append(f"<ellipse cx='{mx}' cy='{my}' rx='{rr:.0f}' ry='{rr * 0.3:.0f}' fill='#ffffff' opacity='0.85'/>")
    # matas de hierba
    if spring > 0.05:
        for gx in range(40, 1080, 110):
            gy = 1640 + (gx * 37) % 230
            sw = 6 * math.sin(t * 3 + gx)
            s.append(f"<path d='M{gx - 18} {gy} Q{gx - 14 + sw:.0f} {gy - 34} {gx - 6 + sw:.0f} {gy - 44} M{gx} {gy} Q{gx + sw:.0f} {gy - 40} {gx + 4 + sw:.0f} {gy - 54} M{gx + 16} {gy} Q{gx + 16 + sw:.0f} {gy - 30} {gx + 22 + sw:.0f} {gy - 40}' "
                     f"fill='none' stroke='#3f8f37' stroke-width='7' stroke-linecap='round' opacity='{spring:.2f}'/>")
    # flores
    for i, (fx, fy, fc) in enumerate(FLOWERS):
        k = rebote(t, 5.3 + i * 0.14, 0.5)
        if k > 0:
            s.append(f"<g transform='translate({fx},{fy}) scale({k:.3f}) rotate({8 * math.sin(t * 2 + i):.1f})'>"
                     f"<line x1='0' y1='0' x2='0' y2='-40' stroke='#3f8f37' stroke-width='7'/>"
                     + "".join(f"<circle cx='{14 * math.cos(a):.1f}' cy='{-48 + 14 * math.sin(a):.1f}' r='11' fill='{fc}' stroke='{INK}' stroke-width='5'/>" for a in np.linspace(0, 6.28, 6, endpoint=False))
                     + f"<circle cx='0' cy='-48' r='9' fill='#ffb000' stroke='{INK}' stroke-width='5'/></g>")
    # halo de la revelación detrás del wapití
    hx, hy = EX + (BASE_L[0] - 60) * ES, EY + (BASE_L[1] - 200) * ES
    if rev > 0.01:
        s.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='{lerp(150, 430, rev):.0f}' fill='url(#halo)'/>")
        for i in range(12):
            a = i * 30 + t * 25
            s.append(f"<path d='M{hx:.0f} {hy:.0f} L{hx + 520 * math.cos(math.radians(a - 4)):.0f} {hy + 520 * math.sin(math.radians(a - 4)):.0f} "
                     f"L{hx + 520 * math.cos(math.radians(a + 4)):.0f} {hy + 520 * math.sin(math.radians(a + 4)):.0f} Z' fill='#fff2a8' opacity='{0.25 * rev:.2f}'/>")
    # cuernas caídas
    if t >= 3.3:
        s.append(caida(t, -1))
    el, ex_ = wapiti(t)
    s.append(el)
    if t >= 3.3:
        s.append(caida(t, 1))
    # vaho al respirar (invierno)
    winter = 1 - spring
    if winter > 0.05 and t > 0.3:
        nx, ny = ex_ + 395 * ES, EY + (-212) * ES
        for j in range(3):
            k = ((t * 0.9 + j / 3) % 1)
            s.append(f"<circle cx='{nx + 20 + 90 * k:.0f}' cy='{ny - 10 - 30 * k:.0f}' r='{8 + 22 * k:.0f}' fill='#ffffff' opacity='{0.75 * (1 - k) * winter:.2f}'/>")
    # chispas de la revelación
    if rev > 0.01:
        for a0, rr, sr, ph in SPARK:
            a = a0 + t * 0.8
            r_ = rr * (0.6 + 0.6 * rev)
            op = rev * (0.5 + 0.5 * math.sin(t * 6 + ph))
            sx_, sy_ = hx + r_ * math.cos(a), hy + r_ * math.sin(a) * 0.9
            s.append(f"<path d='M{sx_:.0f} {sy_ - sr * 1.8:.0f} L{sx_ + sr * 0.5:.0f} {sy_:.0f} L{sx_:.0f} {sy_ + sr * 1.8:.0f} L{sx_ - sr * 0.5:.0f} {sy_:.0f} Z' fill='#fff7c2' opacity='{op:.2f}'/>")
    # mariposas de primavera
    if spring > 0.3:
        for i, (bx0, by0) in enumerate(((180, 1450), (900, 1500))):
            bx_ = bx0 + 60 * math.sin(t * 1.3 + i * 2); by_ = by0 + 40 * math.sin(t * 2.1 + i)
            f = abs(math.sin(t * 14 + i))
            s.append(f"<g transform='translate({bx_:.0f},{by_:.0f})' opacity='{spring:.2f}'>"
                     f"<ellipse cx='-12' cy='0' rx='{16 * f + 3:.1f}' ry='14' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
                     f"<ellipse cx='12' cy='0' rx='{16 * f + 3:.1f}' ry='14' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
                     f"<rect x='-3' y='-12' width='6' height='24' rx='3' fill='{INK}'/></g>")
    # copos de nieve
    if winter > 0.03:
        for sx, sy, sr, sp, ph in SNOW:
            yy = (sy + t * sp) % H
            s.append(f"<circle cx='{sx + 18 * math.sin(t * 1.5 + ph):.0f}' cy='{yy:.0f}' r='{sr:.1f}' fill='#ffffff' opacity='{0.85 * winter:.2f}'/>")
    s.append("</g></svg>")
    return "".join(s)
