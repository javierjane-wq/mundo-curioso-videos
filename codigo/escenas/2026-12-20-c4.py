"""2026-12-20-c4 · Física: una voz sin altavoz puede romper una copa de cristal (resonancia).

Un tenor entra en el escenario junto a una mesita con una copa de cristal. Canta la nota de la copa,
las ondas de sonido llegan a ella y la copa vibra cada vez más… hasta que estalla en pedazos.
REVELACION: la copa se rompe con un destello, rayos de luz y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 6.6   # la copa estalla: golpe musical
MUSICA = 7

GX, RIM_Y = 735, 1150          # centro de la copa y altura del borde
rng = np.random.default_rng(20)
MOTES = [(rng.uniform(150, 950), rng.uniform(300, 1600), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(45)]
NOTES = [(rng.uniform(0, 3.0), rng.uniform(-40, 40), rng.integers(0, 2)) for _ in range(9)]
# esquirlas: (x0, y0, vx, vy, giro, tamaño, forma)
SHARDS = []
for i in range(30):
    a = rng.uniform(-math.pi, math.pi)
    sp = rng.uniform(160, 520)
    SHARDS.append((GX + rng.uniform(-100, 100), rng.uniform(1110, 1330), math.cos(a) * sp,
                   math.sin(a) * sp * 0.6 - 420, rng.uniform(-500, 500), rng.uniform(22, 46), rng.integers(0, 3)))


def fondo(t, rev):
    s = []
    top = mix("#1f1238", "#3a1f5c", rev); mid = mix("#3b1d52", "#6a3480", rev); low = mix("#5a2a5e", "#a0508a", rev)
    s.append(f"<rect width='{W}' height='{H}' fill='url(#pared)'/>")
    # foco desde arriba
    s.append(f"<path d='M470 -20 L650 -20 L1010 1640 L150 1640 Z' fill='url(#foco)'/>")
    # partículas de polvo en el haz de luz
    for mx, my, mr, ph in MOTES:
        yy = (my - t * 25) % 1350 + 280
        xx = mx + 18 * math.sin(t * 0.8 + ph)
        a = 0.35 + 0.3 * math.sin(t * 2 + ph)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{mr:.1f}' fill='#fff3c8' opacity='{a:.2f}'/>")
    return "".join(s), (top, mid, low)


def telon(t):
    """Telones rojos a los lados (con pliegues que se balancean) y bambalina arriba."""
    s = []
    for lado in (0, 1):
        sw = 10 * math.sin(t * 1.3 + lado)
        if lado == 0:
            d = (f"M-20 -20 L150 -20 Q{120 + sw:.0f} 700 {95 + sw:.0f} 1260 Q{120 + sw:.0f} 1500 {165 + sw:.0f} 1660 "
                 f"L-20 1660 Z")
            folds = [(35, 1500), (85, 1560)]
        else:
            d = (f"M1100 -20 L930 -20 Q{960 + sw:.0f} 700 {985 + sw:.0f} 1260 Q{960 + sw:.0f} 1500 {915 + sw:.0f} 1660 "
                 f"L1100 1660 Z")
            folds = [(1045, 1500), (995, 1560)]
        s.append(f"<path d='{d}' fill='#c0263a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        for fx, fy in folds:
            s.append(f"<path d='M{fx} 0 Q{fx + sw * 0.6:.0f} {fy * 0.5:.0f} {fx + sw:.0f} {fy}' fill='none' stroke='#8e1527' stroke-width='12' stroke-linecap='round'/>")
        # alzapaños dorados
        cx = 105 + sw if lado == 0 else 975 + sw
        s.append(f"<ellipse cx='{cx:.0f}' cy='1260' rx='34' ry='20' fill='#ffc93c' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def suelo():
    s = [f"<rect x='-20' y='1640' width='1120' height='300' fill='#a8642f' stroke='{INK}' stroke-width='{LW}'/>"]
    for i in range(1, 6):
        y = 1640 + i * 50
        s.append(f"<line x1='0' y1='{y}' x2='1080' y2='{y}' stroke='#7e4620' stroke-width='5'/>")
    for x in (180, 430, 700, 940):
        s.append(f"<line x1='{x}' y1='1640' x2='{x - 60}' y2='1920' stroke='#7e4620' stroke-width='5'/>")
    s.append(f"<rect x='-20' y='1630' width='1120' height='22' fill='#6b3a1a' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def mesa():
    return (f"<ellipse cx='{GX}' cy='1790' rx='120' ry='22' fill='#000' opacity='0.25'/>"
            f"<path d='M{GX - 95} 1785 Q{GX} 1740 {GX + 95} 1785 Z' fill='#3a2a3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<rect x='{GX - 16}' y='1520' width='32' height='250' fill='#4a3650' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='{GX}' cy='1518' rx='205' ry='30' fill='#5c3d63' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='{GX}' cy='1504' rx='205' ry='30' fill='#f4ede0' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M{GX - 150} 1500 Q{GX - 60} 1488 {GX + 20} 1492' fill='none' stroke='#fff' stroke-width='7' stroke-linecap='round'/>")


def copa(t, vib, rotas):
    """Copa de cristal con carita. vib = intensidad de la vibración (0..1). rotas: si ya estalló."""
    s = []
    # pie y tallo (no vibran tanto)
    s.append(f"<ellipse cx='{GX}' cy='1494' rx='78' ry='16' fill='#dff4ff' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M{GX - 9} 1365 L{GX - 9} 1486 L{GX + 9} 1486 L{GX + 9} 1365 Z' fill='#dff4ff' stroke='{INK}' stroke-width='7'/>")
    if rotas:
        # restos dentados del cáliz sobre el tallo
        s.append(f"<path d='M{GX - 34} 1352 L{GX - 18} 1322 L{GX - 6} 1345 L{GX + 8} 1312 L{GX + 20} 1340 L{GX + 36} 1350 "
                 f"Q{GX + 20} 1372 {GX} 1372 Q{GX - 20} 1372 {GX - 34} 1352 Z' fill='#cdeeff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        return "".join(s)
    dx = vib * 11 * math.sin(t * 70)
    sk = vib * 5 * math.sin(t * 70 + 1.2)
    sq = 1 + vib * 0.04 * math.sin(t * 55)
    s.append(f"<g transform='translate({GX + dx:.1f},1360) skewX({sk:.2f}) scale({2 - sq:.3f},{sq:.3f}) translate({-GX},-1360)'>")
    # halo de vibración
    if vib > 0.05:
        s.append(f"<circle cx='{GX}' cy='1260' r='{150 + 40 * vib:.0f}' fill='url(#vibra)' opacity='{min(1, vib * 1.2):.2f}'/>")
    bowl = (f"M{GX - 105} {RIM_Y} C{GX - 110} {RIM_Y + 140} {GX - 50} {RIM_Y + 222} {GX} {RIM_Y + 222} "
            f"C{GX + 50} {RIM_Y + 222} {GX + 110} {RIM_Y + 140} {GX + 105} {RIM_Y} Z")
    s.append(f"<path d='{bowl}' fill='#bfe8ff' fill-opacity='0.85' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<ellipse cx='{GX}' cy='{RIM_Y}' rx='105' ry='22' fill='#eefaff' stroke='{INK}' stroke-width='{LW}'/>")
    # brillos
    s.append(f"<path d='M{GX - 75} {RIM_Y + 40} Q{GX - 78} {RIM_Y + 120} {GX - 40} {RIM_Y + 175}' fill='none' stroke='#fff' stroke-width='12' stroke-linecap='round'/>")
    s.append(f"<circle cx='{GX + 62}' cy='{RIM_Y + 55}' r='9' fill='#fff'/>")
    # carita: ojos que parpadean, preocupados cuando vibra
    blink = 0.12 if ((t + 1.3) % 2.7) < 0.12 else 1.0
    er = 13 + 6 * vib
    for ex in (GX - 32, GX + 32):
        s.append(f"<g transform='translate({ex},{RIM_Y + 105}) scale(1,{blink})'>"
                 f"<ellipse rx='{er * 0.8:.1f}' ry='{er:.1f}' fill='{INK}'/><circle cx='-4' cy='-5' r='4.5' fill='#fff'/></g>")
    # cejas
    lift = 10 * vib
    s.append(f"<path d='M{GX - 48} {RIM_Y + 80 - lift:.0f} L{GX - 18} {RIM_Y + 76 - lift * 1.6:.0f}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    s.append(f"<path d='M{GX + 48} {RIM_Y + 80 - lift:.0f} L{GX + 18} {RIM_Y + 76 - lift * 1.6:.0f}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # boca: sonrisa -> línea temblorosa
    my = RIM_Y + 150
    if vib < 0.3:
        s.append(f"<path d='M{GX - 18} {my} Q{GX} {my + 14} {GX + 18} {my}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        w = 4 + 3 * math.sin(t * 40)
        s.append(f"<path d='M{GX - 22} {my + 4} q6 {-w:.1f} 11 0 t11 0 t11 0 t11 0' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    s.append("</g>")
    # líneas de vibración a los lados
    if vib > 0.1:
        for lado in (-1, 1):
            for k in range(3):
                off = 135 + k * 26
                a = vib * (0.6 + 0.4 * math.sin(t * 30 + k))
                x = GX + lado * off
                s.append(f"<path d='M{x} {1190 + k * 10} q{lado * 14} 45 0 90' fill='none' stroke='#fff6b0' stroke-width='7' stroke-linecap='round' opacity='{a:.2f}'/>")
    return "".join(s)


def tenor(t, canto, rev):
    """Tenor original: traje negro, pajarita roja, bigote; canta con la boca muy abierta."""
    x = lerp(70, 255, seg(t, 0, 1.6))
    hop = -abs(18 * math.sin(t * 7.5)) if t < 1.6 else 0
    breath = 4 * math.sin(t * 2.4)
    tilt = lerp(0, -9, canto) + 2 * math.sin(t * 5) * canto - 6 * rev
    g = [f"<g transform='translate({x:.1f},{hop:.1f})'>"]
    g.append(f"<ellipse cx='0' cy='1650' rx='170' ry='22' fill='#000' opacity='0.25'/>")
    # cuerpo (chaqué)
    g.append(f"<path d='M-160 1660 L-150 1420 Q-140 1330 -60 1318 L60 1318 Q140 1330 150 1420 L160 1660 Z' fill='#262335' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-48 1322 L0 1470 L48 1322 Z' fill='#fdfaf2' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M-60 1320 L-8 1480 L-82 1420 Z' fill='#3a3650' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M60 1320 L8 1480 L82 1420 Z' fill='#3a3650' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for by in (1500, 1560):
        g.append(f"<circle cx='0' cy='{by}' r='9' fill='#ffc93c' stroke='{INK}' stroke-width='5'/>")
    # brazo izquierdo (al pecho)
    g.append(f"<path d='M-140 1400 Q-150 1500 -40 1500' fill='none' stroke='{INK}' stroke-width='52' stroke-linecap='round'/>")
    g.append(f"<path d='M-140 1400 Q-150 1500 -40 1500' fill='none' stroke='#262335' stroke-width='36' stroke-linecap='round'/>")
    g.append(f"<circle cx='-34' cy='1498' r='26' fill='#fdfaf2' stroke='{INK}' stroke-width='7'/>")
    # brazo derecho: se levanta al cantar
    up = seg(t, 1.8, 2.6)
    hx = lerp(150, 235, up) + 6 * math.sin(t * 3) * up
    hy = lerp(1560, 1230, up) + (-25 * rev)
    g.append(f"<path d='M130 1390 Q{lerp(185, 215, up):.0f} {lerp(1470, 1330, up):.0f} {hx:.0f} {hy:.0f}' fill='none' stroke='{INK}' stroke-width='52' stroke-linecap='round'/>")
    g.append(f"<path d='M130 1390 Q{lerp(185, 215, up):.0f} {lerp(1470, 1330, up):.0f} {hx:.0f} {hy:.0f}' fill='none' stroke='#262335' stroke-width='36' stroke-linecap='round'/>")
    g.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='27' fill='#fdfaf2' stroke='{INK}' stroke-width='7'/>")
    # pajarita
    g.append(f"<path d='M0 1322 L-42 1300 L-42 1344 Z M0 1322 L42 1300 L42 1344 Z' fill='#e8334a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<circle cx='0' cy='1322' r='11' fill='#e8334a' stroke='{INK}' stroke-width='5'/>")
    # cabeza
    g.append(f"<g transform='translate(0,{1185 + breath:.1f}) rotate({tilt:.1f})'>")
    g.append(f"<circle cx='-112' cy='5' r='24' fill='#f2b98c' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='112' cy='5' r='24' fill='#f2b98c' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<ellipse cx='0' cy='0' rx='112' ry='122' fill='#f6c9a0' stroke='{INK}' stroke-width='{LW}'/>")
    # pelo
    g.append(f"<path d='M-110 -20 Q-118 -120 -20 -128 Q70 -138 108 -60 Q112 -30 104 -14 Q90 -70 30 -80 Q-40 -95 -78 -50 Q-95 -35 -110 -20 Z' fill='#4a2c1d' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # mejillas
    g.append(f"<ellipse cx='-62' cy='38' rx='22' ry='14' fill='#f08a8a' opacity='0.6'/>")
    g.append(f"<ellipse cx='62' cy='38' rx='22' ry='14' fill='#f08a8a' opacity='0.6'/>")
    # ojos: abiertos (parpadean) -> cerrados de gusto al cantar -> muy abiertos en la revelación
    cerrados = canto > 0.5 and rev < 0.5
    if cerrados:
        for ex in (-42, 42):
            g.append(f"<path d='M{ex - 20} -8 Q{ex} 8 {ex + 20} -8' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    else:
        blink = 0.12 if ((t + 1.5) % 3.1) < 0.12 and rev < 0.5 else 1.0
        er = 17 + 7 * rev
        for ex in (-42, 42):
            g.append(f"<g transform='translate({ex},-10) scale(1,{blink})'><ellipse rx='{er * 0.8:.1f}' ry='{er:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                     f"<circle cx='{4 + 3 * rev:.1f}' cy='2' r='{9 - 2 * rev:.1f}' fill='{INK}'/><circle cx='1' cy='-3' r='3' fill='#fff'/></g>")
    lift = 14 * canto + 10 * rev
    g.append(f"<path d='M-62 {-42 - lift:.0f} Q-42 {-56 - lift:.0f} -22 {-44 - lift:.0f}' fill='none' stroke='#4a2c1d' stroke-width='9' stroke-linecap='round'/>")
    g.append(f"<path d='M22 {-44 - lift:.0f} Q42 {-56 - lift:.0f} 62 {-42 - lift:.0f}' fill='none' stroke='#4a2c1d' stroke-width='9' stroke-linecap='round'/>")
    # nariz
    g.append(f"<ellipse cx='4' cy='28' rx='17' ry='14' fill='#eea67a' stroke='{INK}' stroke-width='6'/>")
    # boca: sonrisa -> "O" grande que tiembla al cantar
    open_ = canto * (0.85 + 0.15 * math.sin(t * 22)) * (1 - 0.6 * rev)
    if open_ < 0.05:
        g.append(f"<path d='M-24 70 Q2 90 28 70' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='4' cy='{74 + 8 * open_:.1f}' rx='{16 + 12 * open_:.1f}' ry='{6 + 30 * open_:.1f}' fill='#7a1f2b' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<ellipse cx='4' cy='{82 + 20 * open_:.1f}' rx='{8 + 6 * open_:.1f}' ry='{3 + 7 * open_:.1f}' fill='#ff7b8a'/>")
    # bigote
    g.append(f"<path d='M4 50 Q-20 40 -48 56 Q-62 62 -70 50 Q-60 72 -36 66 Q-14 62 4 56 Q22 62 44 66 Q68 72 78 50 Q70 62 56 56 Q28 40 4 50 Z' fill='#4a2c1d' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append("</g></g>")
    mouth = (x + 4 + 60 * math.sin(math.radians(tilt)) * -1, 1185 + 80)
    return "".join(g), mouth


def ondas(t, canto, mouth):
    """Arcos de sonido que viajan de la boca a la copa."""
    if canto <= 0.01:
        return ""
    mx, my = mouth
    tx, ty = GX, 1265
    dist = math.hypot(tx - mx, ty - my)
    ang = math.degrees(math.atan2(ty - my, tx - mx))
    s = [f"<g transform='translate({mx:.0f},{my:.0f}) rotate({ang:.1f})'>"]
    for k in range(5):
        ph = ((t * 1.3 + k / 5) % 1.0)
        r = 50 + ph * (dist - 140)
        a = canto * min(1, ph * 6) * (1 - max(0, ph - 0.85) / 0.15)
        h = 0.28 + 0.25 * ph   # mitad de la apertura del arco (radianes)
        x1, y1 = r * math.cos(-h), r * math.sin(-h)
        x2, y2 = r * math.cos(h), r * math.sin(h)
        col = "#7ee8ff" if k % 2 == 0 else "#ffe15a"
        d = f"M{x1:.0f} {y1:.0f} A{r:.0f} {r:.0f} 0 0 1 {x2:.0f} {y2:.0f}"
        s.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round' opacity='{a:.2f}'/>")
        s.append(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='11' stroke-linecap='round' opacity='{a:.2f}'/>")
    s.append("</g>")
    return "".join(s)


def nota(x, y, tipo, a, rot):
    col = "#ffe15a" if tipo == 0 else "#7ee8ff"
    if tipo == 0:
        body = (f"<ellipse cx='0' cy='0' rx='17' ry='13' transform='rotate(-20)' fill='{col}' stroke='{INK}' stroke-width='5'/>"
                f"<path d='M14 -4 L14 -62 Q30 -50 34 -34' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        body = (f"<ellipse cx='0' cy='0' rx='15' ry='11' transform='rotate(-20)' fill='{col}' stroke='{INK}' stroke-width='5'/>"
                f"<ellipse cx='44' cy='-10' rx='15' ry='11' transform='rotate(-20 44 -10)' fill='{col}' stroke='{INK}' stroke-width='5'/>"
                f"<path d='M12 -4 L12 -60 L56 -72 L56 -14' fill='none' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    return f"<g transform='translate({x:.0f},{y:.0f}) rotate({rot:.1f})' opacity='{a:.2f}'>{body}</g>"


def esquirlas(t):
    dt = t - REVELACION
    if dt < 0:
        return ""
    s = []
    for x0, y0, vx, vy, w, sz, forma in SHARDS:
        x = x0 + vx * dt * 0.9
        y = y0 + vy * dt * 0.9 + 0.5 * 1300 * dt * dt
        suelo_y = 1490 if abs(x - GX) < 190 else 1800
        if y > suelo_y and dt > 0.35:
            y = suelo_y
            x = x0 + vx * 0.9 * min(dt, 0.35 + (suelo_y - y0) / 2000)
        rot = w * dt
        if forma == 0:
            pts = f"0,{-sz} {sz * 0.7:.0f},{sz * 0.6:.0f} {-sz * 0.6:.0f},{sz * 0.4:.0f}"
        elif forma == 1:
            pts = f"0,{-sz} {sz * 0.5:.0f},0 0,{sz * 0.9:.0f} {-sz * 0.4:.0f},{sz * 0.1:.0f}"
        else:
            pts = f"{-sz * 0.8:.0f},{-sz * 0.3:.0f} {sz * 0.8:.0f},{-sz * 0.5:.0f} {sz * 0.2:.0f},{sz * 0.7:.0f}"
        s.append(f"<g transform='translate({x:.0f},{y:.0f}) rotate({rot:.0f})'><polygon points='{pts}' fill='#d6f3ff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 f"<line x1='{-sz * 0.2:.0f}' y1='{-sz * 0.3:.0f}' x2='{sz * 0.2:.0f}' y2='{-sz * 0.1:.0f}' stroke='#fff' stroke-width='4' stroke-linecap='round'/></g>")
    return "".join(s)


def rayos(t, rev):
    if rev <= 0:
        return ""
    s = [f"<g transform='translate({GX},1270) rotate({t * 12:.1f})' opacity='{0.85 * rev:.2f}'>"]
    n = 14
    L = 120 + 600 * rev
    for i in range(n):
        a = 2 * math.pi * i / n
        b = a + 0.1
        col = "#ffe15a" if i % 2 == 0 else "#ff9ad5"
        s.append(f"<path d='M0 0 L{L * math.cos(a):.0f} {L * math.sin(a):.0f} L{L * math.cos(b):.0f} {L * math.sin(b):.0f} Z' fill='{col}' opacity='0.45'/>")
    s.append("</g>")
    return "".join(s)


def destellos(t):
    dt = t - REVELACION
    if dt < 0 or dt > 3.4:
        return ""
    s = []
    for i in range(8):
        a = i * math.pi / 4 + 0.3
        r = 140 + 260 * ease(dt / 1.2)
        x, y = GX + r * math.cos(a), 1265 + r * math.sin(a) * 0.9
        k = (1 - clamp((dt - 1.6) / 1.8)) * (0.8 + 0.2 * math.sin(t * 12 + i))
        sz = 26 * k
        if sz < 2:
            continue
        s.append(f"<path d='M{x:.0f} {y - sz:.0f} Q{x:.0f} {y:.0f} {x + sz:.0f} {y:.0f} Q{x:.0f} {y:.0f} {x:.0f} {y + sz:.0f} "
                 f"Q{x:.0f} {y:.0f} {x - sz:.0f} {y:.0f} Q{x:.0f} {y:.0f} {x:.0f} {y - sz:.0f} Z' fill='#fffbe0' stroke='{INK}' stroke-width='4'/>")
    return "".join(s)


def frame(t):
    canto = seg(t, 1.9, 2.5)
    vib = seg(t, 3.6, REVELACION) ** 1.3
    rev = seg(t, REVELACION, REVELACION + 0.6)
    rotas = t >= REVELACION
    bg, (top, mid, low) = fondo(t, rev)
    defs = (f"<linearGradient id='pared' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<linearGradient id='foco' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#fff2b8', '#fff7d0', rev)}' stop-opacity='{0.10 + 0.12 * rev:.2f}'/>"
            f"<stop offset='1' stop-color='#fff2b8' stop-opacity='{0.28 + 0.2 * rev:.2f}'/></linearGradient>"
            "<radialGradient id='vibra'><stop offset='0' stop-color='#fff6b0' stop-opacity='0.55'/>"
            "<stop offset='0.7' stop-color='#7ee8ff' stop-opacity='0.25'/><stop offset='1' stop-color='#7ee8ff' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='flash'><stop offset='0' stop-color='#ffffff' stop-opacity='1'/>"
            "<stop offset='0.5' stop-color='#fff6c8' stop-opacity='0.7'/><stop offset='1' stop-color='#fff6c8' stop-opacity='0'/></radialGradient>")
    c = [bg, rayos(t, rev), telon(t), suelo(), mesa()]
    ten, mouth = tenor(t, canto, rev)
    c.append(ten)
    c.append(ondas(t, canto * (1 - rev), mouth))
    # notas musicales que salen flotando
    if canto > 0:
        for t0, dxn, tipo in NOTES:
            ph = ((t - 2.0 + t0) % 3.0) / 3.0
            a = canto * (1 - rev) * min(1, ph * 5) * (1 - ph)
            if a > 0.03:
                nx = mouth[0] + 90 + ph * 220 + dxn * 1.5
                ny = mouth[1] - 120 - ph * 170 + 20 * math.sin(t * 4 + t0)
                c.append(nota(nx, ny, tipo, a, 15 * math.sin(t * 3 + t0)))
    c.append(f"<g transform='translate({GX},1494) scale(1.22) translate({-GX},-1494)'>{copa(t, vib, rotas)}</g>")
    c.append(esquirlas(t))
    c.append(destellos(t))
    if rotas and t < REVELACION + 1.2:
        k = (t - REVELACION) / 1.2
        c.append(f"<circle cx='{GX}' cy='1265' r='{80 + 520 * ease(k):.0f}' fill='none' stroke='#fff6b0' stroke-width='{18 * (1 - k):.1f}' opacity='{1 - k:.2f}'/>")
    # destello blanco en la revelación
    fl = clamp(1 - (t - REVELACION) / 0.6) if rotas else 0
    if fl > 0:
        c.append(f"<circle cx='{GX}' cy='1265' r='{300 + 700 * (1 - fl):.0f}' fill='url(#flash)' opacity='{fl:.2f}'/>")
    z = 1 + 0.16 * seg(t, REVELACION, REVELACION + 1.0)
    cuerpo = zoom(560, 1330, z, "".join(c))
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs><rect width='{W}' height='{H}' fill='{top}'/>{cuerpo}</svg>")
