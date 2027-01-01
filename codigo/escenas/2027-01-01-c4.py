"""2027-01-01-c4 · Química cotidiana: un huevo en vinagre pierde la cáscara en unos 2 días (el ácido acético
disuelve el carbonato cálcico y suelta burbujas de CO2); queda translúcido, sujeto solo por su membrana, y
rebota si se deja caer desde poca altura (Exploratorium «Naked Egg»; Science Museum Group «Bouncy egg»;
Scientific American «The Big Eggshell Breakdown»; Science Notes «Egg in Vinegar Experiment»).
Un huevo original con carita cae en un tarro de vinagre sobre la encimera de una cocina; le salen burbujas,
por la ventana pasan dos días y dos noches y la cáscara se vuelve transparente (se ve la yema). En la
REVELACION el huevo salta fuera del tarro, aterriza en la encimera y rebota como una pelota; la cocina se
ilumina con un estallido cálido y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.0    # el huevo aterriza y rebota: golpe musical
MUSICA = 6

TOP = 1610            # altura de la encimera
JX, JW = 330, 430     # tarro: centro y ancho
JTOP, JBOT = 1050, TOP + 5
LIQ = 1175            # nivel del vinagre
F = 1.5              # escala del huevo
EGG_RX, EGG_RY = 74 * F, 96 * F
REST = (JX, JBOT - 14 - EGG_RY)   # huevo apoyado en el fondo del tarro
LAND_X = 745

rng = np.random.default_rng(404)
BUBS = [(rng.uniform(0, 6.28), rng.uniform(0.9, 6.3), rng.uniform(5, 13), rng.uniform(110, 190), rng.uniform(-14, 14)) for _ in range(90)]
STARS = [(rng.uniform(690, 985), rng.uniform(1030, 1250), rng.uniform(2.5, 5), rng.uniform(0, 6.28)) for _ in range(14)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(180, 420), rng.uniform(8, 16), rng.uniform(0.7, 1.3)) for _ in range(26)]
DRIPS = [(rng.uniform(-1, 1), rng.uniform(0.4, 1.0), rng.uniform(6, 11)) for _ in range(10)]
CONF = [(rng.uniform(60, 1020), rng.uniform(-200, 400), rng.uniform(0, 6.28), rng.choice(["#ff5a5f", "#ffd23f", "#5ec8ff", "#7ed957", "#c77dff"])) for _ in range(34)]

EGG_PATH = "M 0 -1 C 0.66 -1 1 -0.42 1 0.2 C 1 0.72 0.58 1 0 1 C -0.58 1 -1 0.72 -1 0.2 C -1 -0.42 -0.66 -1 0 -1 Z"


def egg_d(rx, ry):
    """Camino del huevo escalado (más estrecho arriba)."""
    out = []
    for tok in EGG_PATH.split():
        out.append(tok)
    nums = []
    res = []
    i = 0
    toks = EGG_PATH.split()
    k = 0
    while i < len(toks):
        tk = toks[i]
        if tk in "MCZ":
            res.append(tk); i += 1; k = 0
            continue
        v = float(tk)
        res.append(f"{v * (rx if k % 2 == 0 else ry):.1f}")
        k += 1; i += 1
    return " ".join(res)


def night(t):
    """0 = día, 1 = noche: dos días y dos noches entre 4,6 y 6,6 s."""
    if t < 4.6 or t > 6.6:
        return 0.0
    return 0.5 - 0.5 * math.cos(2 * math.pi * 2 * (t - 4.6) / 2.0)


def naked(t):
    """0 = cáscara entera, 1 = sin cáscara (translúcido)."""
    return seg(t, 2.3, 6.4)


def rev(t):
    return seg(t, REVELACION - 0.05, REVELACION + 0.4)


def egg_state(t):
    """Posición (x, y), escala x/y (aplastado) y giro del huevo."""
    x, y = REST
    sx = sy = 1.0; rot = 0.0
    if t < 1.0:                                   # cae al tarro
        k = clamp(t / 0.95)
        y = lerp(700, REST[1], k * k)
        rot = lerp(-25, 0, k)
        if t > 0.95:
            sq = math.sin(math.pi * clamp((t - 0.95) / 0.05))
            sx, sy = 1 + 0.08 * sq, 1 - 0.08 * sq
    elif t < 6.25:                               # en el tarro, se mece con las burbujas
        rot = 4 * math.sin(t * 2.4)
        y = REST[1] - 4 * abs(math.sin(t * 2.4))
        sq = 0.1 * math.exp(-(t - 1.0) * 6) * math.sin((t - 1.0) * 30)
        sx, sy = 1 + sq, 1 - sq
    elif t < 6.6:                                # se agacha para saltar
        k = seg(t, 6.25, 6.55)
        sx, sy = 1 + 0.16 * k, 1 - 0.16 * k
        y = REST[1] + 14 * k
    elif t < REVELACION:                         # vuela fuera del tarro
        k = (t - 6.6) / (REVELACION - 6.6)
        x = lerp(REST[0], LAND_X, k)
        land_y = TOP - 8 - EGG_RY
        y = lerp(REST[1], land_y, k) - 380 * 4 * k * (1 - k)
        rot = lerp(0, 360, ease(k))
        sx, sy = 0.92, 1.1
    else:                                        # rebota en la encimera y salta al cierre
        land_y = TOP - 8 - EGG_RY
        tt = t - REVELACION
        if tt < 1.1:                             # dos botes en la encimera
            hs = [(0.62, 230), (0.48, 140)]
            acc = 0.0; h = 0.0
            for dur, hh in hs:
                if tt < acc + dur:
                    ph = (tt - acc) / dur
                    h = hh * 4 * ph * (1 - ph)
                    break
                acc += dur
            y = land_y - h
            x = LAND_X - 10 * seg(t, REVELACION, 8.1)
            imp = max(0.24 * max(0, 1 - tt / 0.07), 0.16 * max(0, 1 - abs(tt - 0.62) / 0.07))
            sx, sy = 1 + imp, 1 - imp
            rot = 3 * math.sin(t * 5)
        else:                                    # salto encima del botón «¡SÍGUEME!» y botecitos
            py = pill_y(t)
            if t < 8.45:
                k = (t - 8.1) / 0.35
                y = lerp(land_y, py, k) - 160 * 4 * k * (1 - k)
                x = LAND_X - 10 - 45 * k
                sx, sy = 0.94, 1.08
                rot = lerp(0, -360, ease(k))
            else:
                t2 = t - 8.45
                hs = [(0.42, 70), (0.32, 30), (9.0, 0)]
                acc = 0.0; h = 0.0
                for dur, hh in hs:
                    if t2 < acc + dur:
                        ph = (t2 - acc) / dur
                        h = hh * 4 * ph * (1 - ph)
                        break
                    acc += dur
                y = py - h
                x = LAND_X - 55
                imp = max(0.2 * max(0, 1 - t2 / 0.07), 0.1 * max(0, 1 - abs(t2 - 0.42) / 0.07), 0.06 * max(0, 1 - abs(t2 - 0.74) / 0.07))
                sx, sy = 1 + imp, 1 - imp
                rot = 4 * math.sin(t * 6)
    return x, y, sx, sy, rot


def cam(t):
    z = 1 + 0.22 * seg(t, REVELACION - 0.1, 10)
    cx = lerp(540, LAND_X + 20, seg(t, REVELACION - 0.1, 8.5)); cy = lerp(1350, 1330, seg(t, REVELACION, 9))
    return cx, cy, z


def pill_y(t):
    """Centro del huevo (en coordenadas de la escena) para que pise el borde de arriba del botón del cierre (y≈1350 en pantalla)."""
    cx, cy, z = cam(t)
    return cy + (1346 - cy) / z - EGG_RY


def egg(t):
    x, y, sx, sy, rot = egg_state(t)
    nk = naked(t)
    rx, ry = 74, 96
    d = egg_d(rx, ry)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) translate(0,{EGG_RY:.1f}) scale({sx*F:.3f},{sy*F:.3f}) translate(0,{-ry})'>"]
    # brillo al estar desnudo y en la revelación
    if nk > 0.6:
        g.append(f"<path d='{egg_d(rx + 16, ry + 16)}' fill='#fff7c2' opacity='{0.35 * (nk - 0.6) / 0.4 + 0.3 * rev(t):.2f}'/>")
    # clara (interior) y yema
    g.append(f"<path d='{d}' fill='{mix('#fff6e0', '#fffbe9', nk)}' opacity='{lerp(1, 0.82, nk):.2f}'/>")
    g.append(f"<circle cx='0' cy='22' r='{lerp(40, 46, nk):.1f}' fill='#ffc233' opacity='{0.15 + 0.85 * nk:.2f}'/>")
    g.append(f"<circle cx='-12' cy='10' r='12' fill='#fff2a8' opacity='{0.8 * nk:.2f}'/>")
    # cáscara: beis opaco que se vuelve transparente
    g.append(f"<path d='{d}' fill='#f0d7b6' opacity='{1 - 0.88 * nk:.2f}'/>")
    for sxp, syp, sr in ((-38, -30, 5), (30, -52, 4), (44, 30, 6), (-50, 48, 4), (10, 66, 5), (-14, -70, 3.5)):
        g.append(f"<circle cx='{sxp}' cy='{syp}' r='{sr}' fill='#c99a6a' opacity='{0.7 * (1 - nk):.2f}'/>")
    g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    # reflejo
    g.append(f"<path d='M {-rx*0.55:.0f} {-ry*0.35:.0f} Q {-rx*0.5:.0f} {-ry*0.75:.0f} {-rx*0.12:.0f} {-ry*0.88:.0f}' fill='none' stroke='#fff' stroke-width='9' stroke-linecap='round' opacity='{0.55 + 0.4 * nk:.2f}'/>")
    # cara
    look_up = seg(t, 4.7, 5.0) * (1 - seg(t, 6.2, 6.4))
    ey = -10 - 6 * look_up
    blink = 0.12 if (t % 2.7) < 0.12 or (t > 6.25 and t < 6.55) else 1.0
    happy = rev(t)
    for exx in (-27, 27):
        if happy > 0.5:
            g.append(f"<path d='M {exx-15} {ey+4} Q {exx} {ey-16} {exx+15} {ey+4}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
        else:
            g.append(f"<ellipse cx='{exx}' cy='{ey}' rx='17' ry='{21 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
            if blink > 0.5:
                g.append(f"<circle cx='{exx + 3:.0f}' cy='{ey + 4 - 9 * look_up:.1f}' r='9' fill='{INK}'/>")
                g.append(f"<circle cx='{exx + 6:.0f}' cy='{ey - 1 - 9 * look_up:.1f}' r='3.5' fill='#fff'/>")
    # mejillas y boca
    for cx in (-46, 46):
        g.append(f"<ellipse cx='{cx}' cy='{ey + 26}' rx='12' ry='7' fill='#ff8fa3' opacity='0.75'/>")
    tickle = seg(t, 2.2, 2.6) * (1 - seg(t, 4.5, 4.8))
    if happy > 0.5 or tickle > 0.5:
        g.append(f"<path d='M -20 {ey+30} Q 0 {ey+58} 20 {ey+30} Z' fill='#d9434f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    elif 4.8 < t < 6.3:
        g.append(f"<ellipse cx='0' cy='{ey+38}' rx='9' ry='11' fill='#d9434f' stroke='{INK}' stroke-width='6'/>")
    else:
        g.append(f"<path d='M -16 {ey+34} Q 0 {ey+48} 16 {ey+34}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def window(t):
    n = night(t)
    x0, y0, x1, y1 = 670, 1005, 1005, 1370
    s = []
    sky_t = mix(mix("#7fd3ff", "#1b2350", n), "#ffd98a", 0.5 * rev(t))
    sky_b = mix(mix("#c9f0ff", "#3a3f7a", n), "#fff0c4", 0.5 * rev(t))
    s.append(f"<defs><linearGradient id='win' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{sky_t}'/><stop offset='1' stop-color='{sky_b}'/></linearGradient>"
             f"<clipPath id='wclip'><rect x='{x0}' y='{y0}' width='{x1-x0}' height='{y1-y0}' rx='14'/></clipPath></defs>")
    s.append(f"<rect x='{x0-22}' y='{y0-22}' width='{x1-x0+44}' height='{y1-y0+44}' rx='24' fill='#f7f1e3' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<g clip-path='url(#wclip)'><rect x='{x0}' y='{y0}' width='{x1-x0}' height='{y1-y0}' fill='url(#win)'/>")
    for sx, sy, sr, ph in STARS:
        a = n * (0.6 + 0.4 * math.sin(t * 6 + ph))
        if a > 0.03:
            s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # sol y luna recorren la ventana en cada ciclo
    if 4.6 <= t <= 6.6:
        cyc = ((t - 4.6) / 1.0) % 1.0
    else:
        cyc = 0.25
    # el sol sube por la mitad de día, la luna por la de noche
    sun_k = clamp(1 - n * 1.6); moon_k = clamp((n - 0.4) * 1.8)
    bx = lerp(x0 - 40, x1 + 40, cyc); by = y0 + 190 - 150 * math.sin(math.pi * cyc)
    if 4.6 <= t <= 6.6:
        sxp, syp = bx, by
    else:
        sxp, syp = 900, 1090
    if sun_k > 0.02:
        s.append(f"<circle cx='{sxp:.0f}' cy='{syp:.0f}' r='66' fill='#fff3b0' opacity='{0.45 * sun_k:.2f}'/>")
        s.append(f"<circle cx='{sxp:.0f}' cy='{syp:.0f}' r='42' fill='#ffd23f' stroke='{INK}' stroke-width='6' opacity='{sun_k:.2f}'/>")
    if moon_k > 0.02:
        mx, my = lerp(x1 + 40, x0 - 40, cyc), y0 + 190 - 150 * math.sin(math.pi * cyc)
        s.append(f"<g opacity='{moon_k:.2f}'><circle cx='{mx:.0f}' cy='{my:.0f}' r='36' fill='#fdf6d8' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{mx + 16:.0f}' cy='{my - 10:.0f}' r='30' fill='{mix('#7fd3ff', '#1b2350', n)}'/></g>")
    # nubes
    for i, (cy, sc, sp) in enumerate(((1130, 1.0, 38), (1250, 0.8, 26))):
        cx = (x0 - 160) + ((t * sp + i * 210) % (x1 - x0 + 320))
        col = mix("#ffffff", "#7c80b8", n)
        s.append(f"<g transform='translate({cx:.0f},{cy}) scale({sc})'><path d='M0 30 Q10 -8 52 4 Q76 -28 116 0 Q156 -8 164 30 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # tejados lejanos
    s.append(f"<path d='M{x0} 1330 L720 1290 L770 1320 L840 1275 L905 1315 L960 1285 L{x1} 1310 L{x1} {y1} L{x0} {y1} Z' fill='{mix('#8cc084', '#2d3b5a', n)}' stroke='{INK}' stroke-width='6'/>")
    s.append("</g>")
    # cruz de la ventana y alféizar
    mx = (x0 + x1) / 2; my = (y0 + y1) / 2
    s.append(f"<rect x='{mx-9:.0f}' y='{y0}' width='18' height='{y1-y0}' fill='#f7f1e3' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='{x0}' y='{my-9:.0f}' width='{x1-x0}' height='18' fill='#f7f1e3' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='{x0-40}' y='{y1+14}' width='{x1-x0+80}' height='26' rx='10' fill='#eadcc0' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(s)


def jar(t, front):
    """Tarro de cristal. front=False: fondo y vinagre; front=True: brillos y borde delantero."""
    x0 = JX - JW / 2; x1 = JX + JW / 2
    s = []
    if not front:
        s.append(f"<ellipse cx='{JX}' cy='{JBOT + 8}' rx='{JW/2 + 20}' ry='22' fill='#000' opacity='0.18'/>")
        s.append(f"<rect x='{x0}' y='{JTOP}' width='{JW}' height='{JBOT - JTOP}' rx='40' fill='#dff4ff' opacity='0.45'/>")
        wob = 5 * math.sin(t * 3.1)
        splash = math.exp(-max(0, t - 0.55) * 4) if t > 0.55 else 0
        s.append(f"<path d='M{x0 + 8} {LIQ + wob:.1f} Q{JX} {LIQ - wob - 18 * splash:.1f} {x1 - 8} {LIQ + wob:.1f} L{x1 - 8} {JBOT - 30} Q{x1 - 8} {JBOT - 8} {x1 - 40} {JBOT - 8} L{x0 + 40} {JBOT - 8} Q{x0 + 8} {JBOT - 8} {x0 + 8} {JBOT - 30} Z' "
                 f"fill='#f4dc8a' opacity='0.6'/>")
        s.append(f"<ellipse cx='{JX}' cy='{LIQ + 2}' rx='{JW/2 - 10}' ry='14' fill='#fbeeb8' opacity='0.8' stroke='#d9b85a' stroke-width='4'/>")
    else:
        # burbujas de CO2 (solo mientras el huevo está dentro)
        rate = seg(t, 0.9, 2.3)
        for ang, t0, r, sp, dx in BUBS:
            if t < t0 or t0 > 6.45 or t > 7.4:
                continue
            if rate < 0.2 and t0 > 1.5:
                continue
            life = (t - t0)
            sx = REST[0] + (EGG_RX - 6) * math.cos(ang) * 0.9 + dx * math.sin(life * 4)
            sy = REST[1] + 20 + EGG_RY * 0.8 * math.sin(ang) - life * sp
            if sy < LIQ + 8:
                continue
            s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{r:.1f}' fill='#ffffff' fill-opacity='0.55' stroke='{INK}' stroke-width='3.5'/>")
            s.append(f"<circle cx='{sx - r*0.35:.0f}' cy='{sy - r*0.35:.0f}' r='{r*0.3:.1f}' fill='#fff'/>")
        # gotas de la salpicadura
        if 0.5 < t < 1.4:
            k = (t - 0.5) / 0.9
            for i in range(7):
                a = -math.pi / 2 + (i - 3) * 0.35
                px = JX + math.cos(a) * 160 * k
                py = LIQ - 10 + math.sin(a) * 180 * k + 420 * k * k
                if py < LIQ:
                    s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{9 - 4*k:.1f}' fill='#f4dc8a' stroke='{INK}' stroke-width='4'/>")
        # tinte del vinagre por delante del huevo
        s.append(f"<rect x='{x0 + 8}' y='{LIQ + 6}' width='{JW - 16}' height='{JBOT - LIQ - 14}' rx='30' fill='#f4dc8a' opacity='0.22'/>")
        # cristal: contorno, boca y brillos
        s.append(f"<rect x='{x0}' y='{JTOP}' width='{JW}' height='{JBOT - JTOP}' rx='40' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<ellipse cx='{JX}' cy='{JTOP + 4}' rx='{JW/2 + 8}' ry='20' fill='#eefaff' fill-opacity='0.5' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<path d='M{x0 + 34} {JTOP + 60} L{x0 + 34} {JBOT - 70}' stroke='#fff' stroke-width='16' stroke-linecap='round' opacity='0.7'/>")
        s.append(f"<path d='M{x0 + 66} {JTOP + 90} L{x0 + 66} {JTOP + 220}' stroke='#fff' stroke-width='8' stroke-linecap='round' opacity='0.6'/>")
    return "".join(s)


def kitchen(t):
    rk = rev(t)
    s = []
    wall_t = mix("#bfe8dc", "#ffe7a6", 0.75 * rk); wall_b = mix("#a6dccd", "#ffd37a", 0.75 * rk)
    s.append(f"<defs><linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_t}'/><stop offset='1' stop-color='{wall_b}'/></linearGradient></defs>")
    s.append(f"<rect width='{W}' height='{H}' fill='url(#wall)'/>")
    # rayas suaves del papel pintado
    for x in range(60, W, 120):
        s.append(f"<rect x='{x}' y='0' width='44' height='1245' fill='#ffffff' opacity='0.12'/>")
    # azulejos detrás de la encimera
    s.append(f"<rect x='0' y='1245' width='{W}' height='{TOP - 1245}' fill='{mix('#f4f7f2', '#fff3d6', rk)}'/>")
    for yy in range(1245, TOP, 84):
        s.append(f"<line x1='0' y1='{yy}' x2='{W}' y2='{yy}' stroke='#c9d6cf' stroke-width='4'/>")
    for xx in range(0, W + 1, 90):
        s.append(f"<line x1='{xx}' y1='1245' x2='{xx}' y2='{TOP}' stroke='#c9d6cf' stroke-width='4'/>")
    s.append(f"<line x1='0' y1='1245' x2='{W}' y2='1245' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def counter(t):
    s = []
    s.append(f"<rect x='-20' y='{TOP}' width='{W + 40}' height='50' fill='#e0a867' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-20' y='{TOP + 50}' width='{W + 40}' height='{H - TOP}' fill='#c98a4b' stroke='{INK}' stroke-width='{LW}'/>")
    for x0 in (30, 560):
        s.append(f"<rect x='{x0}' y='{TOP + 95}' width='490' height='300' rx='18' fill='#d69a5a' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<rect x='{x0 + 215}' y='{TOP + 120}' width='60' height='16' rx='8' fill='#8a5a2e' stroke='{INK}' stroke-width='5'/>")
    # vetas de la madera
    for i, yy in enumerate((TOP + 18, TOP + 34)):
        s.append(f"<path d='M{40 + i*200} {yy} q 60 -6 120 0' fill='none' stroke='#b9793f' stroke-width='4'/>")
    return "".join(s)


def props(t):
    """Maceta con una planta que se mece."""
    s = []
    # planta
    px = 990; sw = 5 * math.sin(t * 2.2)
    s.append(f"<g transform='translate({px},{TOP}) rotate({sw:.1f})'>")
    for ang, ln in ((-38, 150), (-12, 190), (14, 170), (40, 140)):
        s.append(f"<g transform='rotate({ang})'><path d='M0 -70 Q -30 {-70 - ln*0.5:.0f} 0 {-70 - ln} Q 30 {-70 - ln*0.5:.0f} 0 -70 Z' fill='#5fbf5a' stroke='{INK}' stroke-width='6'/>"
                 f"<line x1='0' y1='-70' x2='0' y2='{-70 - ln + 20}' stroke='#3f8f3c' stroke-width='4'/></g>")
    s.append("</g>")
    s.append(f"<path d='M{px-55} {TOP-88} L{px+55} {TOP-88} L{px+42} {TOP} L{px-42} {TOP} Z' fill='#ff7a45' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<rect x='{px-62}' y='{TOP-104}' width='124' height='26' rx='8' fill='#ff9a6a' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(s)


def burst(t):
    k = rev(t)
    if k <= 0:
        return ""
    x, y = LAND_X + 25, TOP - 150
    s = []
    rot = t * 14
    rays = []
    for i in range(16):
        a0 = math.radians(rot + i * 22.5); a1 = a0 + math.radians(9)
        R = 900
        rays.append(f"M{x} {y} L{x + R*math.cos(a0):.0f} {y + R*math.sin(a0):.0f} L{x + R*math.cos(a1):.0f} {y + R*math.sin(a1):.0f} Z")
    s.append(f"<path d='{' '.join(rays)}' fill='#fff6c8' opacity='{0.45 * k:.2f}'/>")
    s.append(f"<circle cx='{x}' cy='{y}' r='{lerp(80, 330, k):.0f}' fill='#fff9dc' opacity='{0.5 * k:.2f}'/>")
    # chispas que salen del primer bote
    tt = t - REVELACION
    if 0 < tt < 1.6:
        for ang, dist, r, spd in SPARK:
            d = dist * ease(clamp(tt * spd * 1.6))
            px = x + d * math.cos(ang); py = y + 60 + d * math.sin(ang) * 0.7
            a = 1 - clamp(tt / 1.6)
            s.append(f"<path d='M{px:.0f} {py - r:.0f} L{px + r*0.3:.0f} {py - r*0.3:.0f} L{px + r:.0f} {py:.0f} L{px + r*0.3:.0f} {py + r*0.3:.0f} L{px:.0f} {py + r:.0f} L{px - r*0.3:.0f} {py + r*0.3:.0f} L{px - r:.0f} {py:.0f} L{px - r*0.3:.0f} {py - r*0.3:.0f} Z' fill='#ffd23f' stroke='{INK}' stroke-width='3' opacity='{a:.2f}'/>")
    return "".join(s)


def confetti(t):
    if t < REVELACION:
        return ""
    tt = t - REVELACION
    s = []
    for x, y0, ph, col in CONF:
        y = 1040 + abs(y0) * 0.9 + tt * 200
        if y > TOP:
            continue
        xx = x + 30 * math.sin(tt * 3 + ph)
        s.append(f"<rect x='{xx:.0f}' y='{y:.0f}' width='18' height='10' rx='3' fill='{col}' stroke='{INK}' stroke-width='3' transform='rotate({(tt*200 + ph*60) % 360:.0f} {xx:.0f} {y:.0f})'/>")
    return "".join(s)


def drips(t):
    """Gotas de vinagre que suelta el huevo al saltar."""
    if not (6.6 < t < 7.6):
        return ""
    x, y, *_ = egg_state(min(t, REVELACION - 0.01))
    s = []
    for dx, sp, r in DRIPS:
        k = t - 6.6
        px = x + dx * 60 - dx * 40 * k
        py = y + 60 + sp * 220 * k * k * 3
        if py < TOP - 10:
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{r:.1f}' fill='#f4dc8a' stroke='{INK}' stroke-width='3'/>")
    return "".join(s)


def boing(t):
    """Líneas de impacto y sombra bajo el huevo en la encimera."""
    if t < 6.6:
        return ""
    x, y, *_ = egg_state(t)
    h = (TOP - 8 - EGG_RY) - y
    s = [f"<ellipse cx='{x:.0f}' cy='{TOP + 6}' rx='{max(30, 80 - h*0.2):.0f}' ry='12' fill='#000' opacity='{0.25 * clamp(1 - h/500):.2f}'/>"]
    if REVELACION <= t < 8.1 and h < 18:
        for side in (-1, 1):
            for j in range(3):
                x0 = x + side * (EGG_RX + 20); y0 = TOP - 20 - j * 30
                s.append(f"<line x1='{x0:.0f}' y1='{y0:.0f}' x2='{x0 + side*40:.0f}' y2='{y0 - 10 + j*4:.0f}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    return "".join(s)


def frame(t):
    cx, cy, z = cam(t)
    inside = t < 6.6
    body = [kitchen(t), burst(t), f"<g transform='translate(0,95)'>{window(t)}</g>", counter(t), props(t)]
    body.append(jar(t, False))
    if inside:
        body.append(egg(t))
    body.append(jar(t, True))
    body.append(boing(t))
    if not inside:
        body.append(egg(t))
    body.append(drips(t))
    body.append(confetti(t))
    cont = "".join(body)
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            + f"<rect width='{W}' height='{H}' fill='{mix('#a6dccd', '#ffd37a', 0.75 * rev(t))}'/>"
            + f"<g transform='translate({cx:.1f},{cy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})'>{cont}</g></svg>")
