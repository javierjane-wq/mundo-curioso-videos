"""2026-12-08-c4 · Récords: el mensaje en una botella más antiguo encontrado. Lo lanzó al mar el barco
alemán Paula el 12 de junio de 1886 (experimento sobre corrientes marinas) y lo encontraron en enero de
2018 en Wedge Island (Australia Occidental), enterrado en la arena: 131 años y 223 días (Guinness).

Una botella de cristal verde con cara y una nota enrollada dentro acaba de caer al mar; un velero se
aleja por el horizonte. Pasan días y noches (Sol y Luna dan vueltas), llega a una playa y la arena la
va enterrando mientras pasa un cangrejo. En la REVELACION la arena estalla, la botella salta y se
pone de pie, salta el corcho y sale un chorro de luz dorada, con zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 7.4    # la botella sale de la arena: golpe musical
MUSICA = 7

HOR = 1150          # línea del horizonte

rng = np.random.default_rng(48)
STARS = [(rng.uniform(0, W), rng.uniform(40, 1100), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(75)]
CLOUDS = [(160, 760, 1.0, 16), (720, 640, 0.8, 11), (980, 880, 0.7, 20), (420, 960, 0.6, 14)]
SPLASH = [(rng.uniform(-1, 1), rng.uniform(0.6, 1.0), rng.uniform(7, 15)) for _ in range(12)]
BURST = [(rng.uniform(-math.pi * 0.95, -math.pi * 0.05), rng.uniform(260, 520), rng.uniform(9, 20)) for _ in range(30)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(250, 470), rng.uniform(14, 26), rng.uniform(0, 1)) for _ in range(12)]
SHELLS = [(150, 1800, 0.9, "#ffb3c1"), (870, 1850, 0.8, "#ffe0a3"), (960, 1690, 0.6, "#ffffff")]


def fase(t):
    """Ángulo del ciclo día/noche: 1 vuelta entre 2,7 y 5,0 s y 2,5 más hasta la revelación (acaba de noche)."""
    if t < 2.7: return 0.0
    if t < 5.0: return 2 * math.pi * (t - 2.7) / 2.3
    return 2 * math.pi * (1 + 2.5 * min(t - 5.0, 2.4) / 2.4)


def luz(t):
    """1 = pleno día, 0 = noche. Tras la revelación, amanecer dorado."""
    d = 0.5 + 0.5 * math.cos(fase(t))
    return lerp(d, 1.0, seg(t, 7.4, 7.9))


def estrella4(x, y, r, col="#fff7c2"):
    b = r * 0.3
    d = (f"M{x:.1f} {y-r:.1f} L{x+b:.1f} {y-b:.1f} L{x+r:.1f} {y:.1f} L{x+b:.1f} {y+b:.1f} L{x:.1f} {y+r:.1f} "
         f"L{x-b:.1f} {y+b:.1f} L{x-r:.1f} {y:.1f} L{x-b:.1f} {y-b:.1f} Z")
    return f"<path d='{d}' fill='{col}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"


def velero(x, y, s, d):
    """Velero de tres palos (original), visto de lado; d = luz del día."""
    hull = mix("#4a2a1c", "#8a4a2a", d); sail = mix("#9aa6c4", "#fffaf0", d)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"]
    g.append(f"<path d='M-150 -40 L150 -40 L120 0 L-125 0 Z' fill='{hull}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-140' y='-52' width='280' height='14' rx='4' fill='{mix('#2e1a12', '#c9a26a', d)}' stroke='{INK}' stroke-width='5'/>")
    for mx, hgt in ((-80, 170), (0, 210), (80, 160)):
        g.append(f"<line x1='{mx}' y1='-50' x2='{mx}' y2='{-50-hgt}' stroke='{INK}' stroke-width='8'/>")
        for k, (w, top) in enumerate(((46, -60 - hgt * 0.45), (36, -60 - hgt * 0.85))):
            g.append(f"<path d='M{mx-w} {top:.0f} Q{mx} {top-12:.0f} {mx+w} {top:.0f} L{mx+w*0.9:.0f} {top+hgt*0.36:.0f} "
                     f"Q{mx} {top+hgt*0.36+14:.0f} {mx-w*0.9:.0f} {top+hgt*0.36:.0f} Z' fill='{sail}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    fl = 6 * math.sin(d * 0 + x * 0.05)
    g.append(f"<path d='M0 -262 L40 {-252+fl:.1f} L0 -242 Z' fill='#e24b4b' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def botella(cx, cy, rot, s, t, abierta=1.0, corcho=0.0, brillo=0.0):
    """Botella de cristal verde con cara y una nota enrollada dentro. corcho: 0 puesto, 1 salió volando."""
    blink = 1.0 if ((t + 1.0) % 2.6) > 0.13 else 0.12
    op = abierta * blink
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({s:.3f})'>"]
    if brillo > 0:
        g.append(f"<circle cx='0' cy='-60' r='{230+30*math.sin(t*9):.0f}' fill='url(#halo)' opacity='{brillo:.2f}'/>")
    # corcho (puesto, o saltando hacia arriba)
    if corcho < 1e-3:
        g.append(f"<rect x='-24' y='-212' width='48' height='52' rx='9' fill='#c48a52' stroke='{INK}' stroke-width='6'/>"
                 f"<line x1='-14' y1='-200' x2='-14' y2='-180' stroke='#8a5a30' stroke-width='5' stroke-linecap='round'/>"
                 f"<line x1='8' y1='-196' x2='8' y2='-176' stroke='#8a5a30' stroke-width='5' stroke-linecap='round'/>")
    # nota enrollada dentro
    g.append("<g transform='rotate(6)'>"
             f"<rect x='-30' y='40' width='60' height='128' rx='16' fill='#f8ebc8' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M-30 58 Q0 70 30 58' fill='none' stroke='#d8c08e' stroke-width='5'/>"
             f"<rect x='-31' y='98' width='62' height='16' fill='#e04848' stroke='{INK}' stroke-width='4'/></g>")
    body = ("M-70 160 Q-70 192 -40 192 L40 192 Q70 192 70 160 L70 -30 Q70 -72 28 -96 L28 -152 "
            "L-28 -152 L-28 -96 Q-70 -72 -70 -30 Z")
    glass = mix("#2f9e6a", "#7ff0b6", brillo)
    g.append(f"<path d='{body}' fill='{glass}' fill-opacity='0.62' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-37' y='-170' width='74' height='22' rx='9' fill='{mix('#2a8c5d', '#7ff0b6', brillo)}' stroke='{INK}' stroke-width='6'/>")
    # brillos del cristal
    g.append("<path d='M-48 -20 L-48 140' stroke='#ffffff' stroke-width='12' stroke-linecap='round' opacity='0.7'/>"
             "<path d='M-14 -140 L-14 -104' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='0.7'/>")
    # cara
    for ex in (-26, 26):
        g.append(f"<g transform='translate({ex},-22) scale(1,{max(op, 0.1):.2f})'>"
                 f"<ellipse rx='20' ry='23' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='3' cy='3' r='11' fill='{INK}'/><circle cx='-2' cy='-3' r='4.5' fill='#fff'/></g>")
    if abierta > 0.5:
        g.append(f"<path d='M-16 16 Q0 {30 + 10*brillo:.0f} 16 16' fill='{'#7a2a2a' if brillo > 0.3 else 'none'}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-10 20 L10 20' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='-44' cy='6' rx='11' ry='7' fill='#ff8fa0' opacity='0.7'/><ellipse cx='44' cy='6' rx='11' ry='7' fill='#ff8fa0' opacity='0.7'/>")
    g.append("</g>")
    return "".join(g)


def cangrejo(x, y, t):
    leg = 8 * math.sin(t * 18)
    g = [f"<g transform='translate({x:.1f},{y:.1f})'>"]
    for i, sx in enumerate((-1, 1)):
        for k in range(3):
            dy = leg if (k + i) % 2 else -leg
            g.append(f"<path d='M{sx*30} {k*10-4} L{sx*62} {k*12+4+dy*0.4:.1f} L{sx*70} {k*14+24}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")
        g.append(f"<path d='M{sx*34} -16 L{sx*58} -44' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
                 f"<circle cx='{sx*62}' cy='-52' r='17' fill='#f0553f' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M{sx*62} -52 L{sx*80} -64' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='0' cy='0' rx='46' ry='30' fill='#f0553f' stroke='{INK}' stroke-width='6'/>")
    for ex in (-14, 14):
        g.append(f"<line x1='{ex}' y1='-24' x2='{ex}' y2='-42' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{ex}' cy='-46' r='9' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='{ex}' cy='-46' r='4' fill='{INK}'/>")
    g.append("</g>")
    return "".join(g)


def gaviota(x, y, t, s):
    a = 22 * math.sin(t * 7)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s})'>"
            f"<path d='M-46 {-a:.1f} Q-22 -18 0 0 Q22 -18 46 {-a:.1f}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/></g>")


def frame(t):
    d = luz(t)
    rev = seg(t, 7.4, 7.9)
    ph = fase(t)
    top = mix(mix("#0d1838", "#4fb8ee", d), "#63c3f5", rev)
    bot = mix(mix("#2a3a74", "#bfeaff", d), "#ffe2a0", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient>"
            "<radialGradient id='halo'><stop offset='0' stop-color='#fffbe0' stop-opacity='1'/>"
            "<stop offset='0.4' stop-color='#ffd84a' stop-opacity='0.75'/><stop offset='1' stop-color='#ffb020' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='sunglow'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.8'/><stop offset='1' stop-color='#ffd060' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # estrellas
    night = 1 - d
    for sx, sy, sr, p in STARS:
        a = night * (0.55 + 0.45 * math.sin(t * 3 + p))
        if a > 0.03: s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # Sol y Luna dando vueltas (por debajo del mar cuando se ponen)
    sxp, syp = 760 - 440 * math.sin(ph), HOR - 330 * math.cos(ph)
    mxp, myp = 760 + 440 * math.sin(ph), HOR + 330 * math.cos(ph)
    if rev > 0:
        sxp, syp = lerp(sxp, 860, rev), lerp(syp, 900, rev)
    s.append(f"<circle cx='{sxp:.0f}' cy='{syp:.0f}' r='190' fill='url(#sunglow)'/>")
    s.append(f"<circle cx='{sxp:.0f}' cy='{syp:.0f}' r='74' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    if rev < 1:
        s.append(f"<g opacity='{1-rev:.2f}'><circle cx='{mxp:.0f}' cy='{myp:.0f}' r='58' fill='#f4f1e0' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle cx='{mxp-18:.0f}' cy='{myp-12:.0f}' r='12' fill='#d8d2b8'/><circle cx='{mxp+20:.0f}' cy='{myp+16:.0f}' r='8' fill='#d8d2b8'/></g>")
    # nubes
    for cx, cy, sc, sp in CLOUDS:
        x = (cx + t * sp) % 1400 - 160
        col = mix("#56648f", "#ffffff", max(d, rev))
        s.append(f"<g transform='translate({x:.0f},{cy}) scale({sc})' opacity='0.9'>"
                 f"<path d='M-110 30 Q-120 -20 -60 -18 Q-40 -70 20 -50 Q70 -80 100 -20 Q150 -10 130 30 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    # gaviota
    if t < 6.5:
        s.append(gaviota(lerp(-80, 1180, t / 6.5), 980 + 30 * math.sin(t * 1.3), t, 0.9))

    beach = seg(t, 5.0, 6.1)
    BX, BY = 520, 1560
    cuerpo = []
    # mar
    sea_far = mix("#123063", "#2f9fd6", max(d, rev)); sea_near = mix("#0f2a58", "#2386c4", max(d, rev))
    cuerpo.append(f"<rect x='0' y='{HOR}' width='{W}' height='{H-HOR}' fill='{sea_far}'/>")
    # velero que se aleja
    if t < 5.2:
        cuerpo.append(velero(lerp(700, 1220, seg(t, 0, 5.2)), HOR + 6 + 3 * math.sin(t * 2), 0.62, d))
    cuerpo.append(f"<line x1='0' y1='{HOR}' x2='{W}' y2='{HOR}' stroke='{INK}' stroke-width='{LW}'/>")
    for i, yy in enumerate((1230, 1330, 1450, 1590, 1740)):
        off = (t * (40 + i * 18)) % 240
        pts = " ".join(f"L{x - off:.0f} {yy + 12 * math.sin((x - off) / 60 + i):.0f}" for x in range(0, 1400, 40))
        cuerpo.append(f"<path d='M{-off:.0f} {yy} {pts}' fill='none' stroke='{mix('#3a6aa8', '#bfe9ff', max(d, rev))}' stroke-width='7' stroke-linecap='round' opacity='0.8'/>")
    # botella: posición
    if t < 5.0:
        bx, by = 480 + 40 * math.sin(t * 0.9), 1500 + 16 * math.sin(t * 2.4)
        rot = 62 + 7 * math.sin(t * 1.9)
    else:
        k = beach
        bx = lerp(480 + 40 * math.sin(4.5), BX, k); by = lerp(1500 + 16 * math.sin(12), BY, k) + 10 * math.sin(t * 2.4) * (1 - k)
        rot = lerp(62 + 7 * math.sin(9.5), 74, k)
    jump = seg(t, 7.4, 7.75) - 0.25 * seg(t, 7.75, 8.1)
    if t >= 7.4:
        by = BY - 350 * jump + 6 * math.sin(t * 3) * seg(t, 8.1, 8.6)
        rot = lerp(74, 0, seg(t, 7.4, 7.85)) + 4 * math.sin(t * 4) * seg(t, 7.9, 8.4)
    abierta = 0.0 if (6.3 < t < 7.4) else 1.0
    corcho = seg(t, 7.55, 7.56)

    # playa que entra desde abajo
    if beach > 0:
        dy = lerp(560, 0, beach)
        sand = mix("#8a7350", "#f3d08a", max(d, rev)); wet = mix("#6e5a40", "#d9b06a", max(d, rev))
        cuerpo.append(f"<g transform='translate(0,{dy:.0f})'>"
                      f"<path d='M0 1480 Q200 1450 420 1500 T820 1490 T1080 1470 L1080 1920 L0 1920 Z' fill='{wet}' stroke='{INK}' stroke-width='{LW}'/>"
                      f"<path d='M640 1530 Q880 1350 1080 1380 L1080 1600 L700 1600 Z' fill='{mix('#7d6848', '#e8c27a', max(d, rev))}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                      f"<path d='M0 1520 Q240 1490 480 1530 T900 1515 T1080 1505 L1080 1920 L0 1920 Z' fill='{sand}' stroke='{INK}' stroke-width='{LW}'/>")
        for gx in (860, 960, 1030):
            sw = 6 * math.sin(t * 3 + gx)
            cuerpo.append(f"<path d='M{gx} 1420 q{-20+sw:.0f} -60 {-34+sw:.0f} -80 M{gx} 1420 q{4+sw:.0f} -70 {10+sw:.0f} -92 M{gx} 1420 q{24+sw:.0f} -50 {40+sw:.0f} -66' "
                          f"fill='none' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>"
                          f"<path d='M{gx} 1420 q{-20+sw:.0f} -60 {-34+sw:.0f} -80 M{gx} 1420 q{4+sw:.0f} -70 {10+sw:.0f} -92 M{gx} 1420 q{24+sw:.0f} -50 {40+sw:.0f} -66' "
                          f"fill='none' stroke='{mix('#2e5a2a', '#5cb85c', max(d, rev))}' stroke-width='5' stroke-linecap='round'/>")
        for sx, sy, sc, col in SHELLS:
            cuerpo.append(f"<g transform='translate({sx},{sy}) scale({sc})'><path d='M-26 10 Q0 -40 26 10 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                          f"<path d='M0 8 L0 -18 M-12 8 L-6 -12 M12 8 L6 -12' stroke='{INK}' stroke-width='3'/></g>")
        # espuma de la orilla
        fo = 10 * math.sin(t * 3)
        cuerpo.append(f"<path d='M0 {1478+fo:.0f} Q200 {1448+fo:.0f} 420 {1498+fo:.0f} T820 {1488+fo:.0f}' fill='none' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='0.85'/>")
        cuerpo.append("</g>")

    glow = seg(t, 7.45, 7.9)
    # rayos de luz en la revelación
    if glow > 0:
        rr = []
        for i in range(12):
            a = i * 30 + t * 25
            rr.append(f"<path d='M0 0 L{900*math.cos(math.radians(a-5)):.0f} {900*math.sin(math.radians(a-5)):.0f} "
                      f"L{900*math.cos(math.radians(a+5)):.0f} {900*math.sin(math.radians(a+5)):.0f} Z' fill='#fff3b0'/>")
        cuerpo.append(f"<g transform='translate({bx:.0f},{by-60:.0f})' opacity='{0.45*glow:.2f}'>{''.join(rr)}</g>")

    cuerpo.append(botella(bx, by, rot, 1.12, t, abierta, corcho, glow))
    # salpicadura al caer (fotograma 0)
    if t < 1.0:
        k = 0.25 + 0.75 * t / 1.0
        cuerpo.append(f"<ellipse cx='{bx:.0f}' cy='{by+60:.0f}' rx='{lerp(120, 330, k):.0f}' ry='{lerp(26, 60, k):.0f}' fill='none' stroke='#ffffff' stroke-width='{lerp(12, 2, k):.1f}' opacity='{1-k:.2f}'/>")
        for dx, up, r in SPLASH:
            px = bx - 40 + dx * 300 * (0.4 + k); py = by + 90 - up * 260 * k + 420 * k * k
            cuerpo.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{r*(1-k*0.5):.1f}' fill='#e8f8ff' stroke='{INK}' stroke-width='4' opacity='{1-k*0.6:.2f}'/>")
    # ola delante de la botella mientras flota
    if beach < 1:
        wy = by + 46
        pts = " ".join(f"L{x:.0f} {wy + 14 * math.sin(x / 70 + t * 3):.0f}" for x in range(0, 1120, 40))
        cuerpo.append(f"<g opacity='{1-beach:.2f}'><path d='M0 {wy} {pts} L1080 1920 L0 1920 Z' fill='{sea_near}' fill-opacity='0.72'/>"
                      f"<path d='M0 {wy} {pts}' fill='none' stroke='#e8f8ff' stroke-width='9' stroke-linecap='round'/></g>")
    # pez que salta
    if 3.3 < t < 4.6:
        k = (t - 3.3) / 1.3
        fx, fy = lerp(860, 1000, k), 1330 - 220 * math.sin(math.pi * k)
        ang = lerp(-50, 60, k)
        cuerpo.append(f"<g transform='translate({fx:.0f},{fy:.0f}) rotate({ang:.0f})'>"
                      f"<path d='M-50 0 Q0 -34 46 0 Q0 34 -50 0 Z' fill='#ff9f43' stroke='{INK}' stroke-width='6'/>"
                      f"<path d='M-46 0 L-78 -24 L-78 24 Z' fill='#ff9f43' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                      f"<circle cx='24' cy='-6' r='6' fill='{INK}'/></g>")
    # arena que entierra la botella
    hb = seg(t, 6.0, 7.3) * (1 - seg(t, 7.4, 7.55))
    if hb > 0:
        h = 170 * hb; y0 = BY + 120
        sand = mix("#8a7350", "#f3d08a", max(d, rev))
        top_curve = f"M{BX-320} {y0} Q{BX-160} {y0-h*1.1:.0f} {BX} {y0-h:.0f} Q{BX+160} {y0-h*0.9:.0f} {BX+320} {y0}"
        cuerpo.append(f"<path d='{top_curve} L{BX+320} {y0+40} L{BX-320} {y0+40} Z' fill='{sand}'/>"
                      f"<path d='{top_curve}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linecap='round' stroke-opacity='{min(1, hb*4):.2f}'/>")
        for i in range(5):
            gx = BX - 200 + i * 100; gy = y0 - h * 0.5 + 10 * (i % 2)
            cuerpo.append(f"<circle cx='{gx}' cy='{gy:.0f}' r='5' fill='{mix('#6e5a40', '#d9a85a', max(d, rev))}'/>")
    # cangrejo que pasa
    if 5.6 < t < 7.4:
        k = (t - 5.6) / 1.8
        cuerpo.append(cangrejo(lerp(1150, 760, k), 1790 + 6 * math.sin(t * 20), t))
    # estallido de arena y chispas
    if 7.4 <= t < 8.6:
        k = seg(t, 7.4, 8.6)
        for a, dist, r in BURST:
            px = BX + math.cos(a) * dist * k; py = BY + 80 + math.sin(a) * dist * k + 500 * k * k
            cuerpo.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{r*(1-0.5*k):.1f}' fill='#f3d08a' stroke='{INK}' stroke-width='4' opacity='{1-k:.2f}'/>")
    if corcho > 0:
        k = seg(t, 7.55, 8.5)
        ckx = bx + 650 * k; cky = by - 260 - 520 * k + 900 * k * k
        cuerpo.append(f"<g transform='translate({ckx:.0f},{cky:.0f}) rotate({720*k:.0f}) scale(1.12)'><rect x='-24' y='-26' width='48' height='52' rx='9' fill='#c48a52' stroke='{INK}' stroke-width='6'/></g>")
    if glow > 0:
        for a, rad, r, p in SPARK:
            aa = a + t * 0.8
            tw = 0.6 + 0.4 * math.sin(t * 8 + p * 6)
            cuerpo.append(f"<g opacity='{glow:.2f}'>" + estrella4(bx + math.cos(aa) * rad, by - 60 + math.sin(aa) * rad, r * tw) + "</g>")

    z = 1 + 0.16 * seg(t, 7.4, 8.1) + 0.05 * seg(t, 8.1, 10)
    s.append(zoom(BX, 1480, z, "".join(cuerpo)))
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>{''.join(s)}</svg>"
