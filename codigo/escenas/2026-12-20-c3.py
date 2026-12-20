"""2026-12-20-c3 · El calcetín de Navidad más grande del mundo midió 51,35 m de largo.

Un calcetín navideño simpático cae y se engancha en la repisa de la chimenea, se balancea y recibe un
regalito; luego empieza a temblar e hincharse y, en la revelación, se vuelve GIGANTE: tapa la chimenea,
suelta globos de colores, destello dorado, confeti y zoom.
(Récord Guinness: Pubblica Assistenza Carrara e Sezioni, Carrara, Italia, 5-01-2011; 51,35 m x 21,63 m.)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso

DUR = 10.0
REVELACION = 6.5
MUSICA = 2

FLOOR = 1700
HOOK_X, HOOK_Y = 760, 1238          # gancho bajo la repisa
GIANT_X, GIANT_Y, GIANT_S = 430, 1030, 2.55

rng = np.random.default_rng(1220)
SNOW = [(rng.uniform(300, 780), rng.uniform(0, 540), rng.uniform(3, 7), rng.uniform(25, 60), rng.uniform(0, 6.28)) for _ in range(34)]
BALLOONS = [(rng.uniform(-1, 1), rng.uniform(0.75, 1.0), c, rng.uniform(0, 6.28))
            for c in ("#ff5a5f", "#ffd23f", "#4cc9f0", "#7bd389", "#c77dff", "#ff9f1c", "#ff7ab8",
                      "#4cc9f0", "#ffd23f", "#ff5a5f", "#7bd389", "#c77dff")]
CONF = [(rng.uniform(0, W), rng.uniform(-400, 0), rng.uniform(60, 160), rng.uniform(0, 6.28),
         ["#ffd23f", "#ff5a5f", "#4cc9f0", "#7bd389", "#ffffff"][i % 5]) for i in range(46)]
TREE_LIGHTS = [(-60, 1290), (30, 1270), (110, 1330), (-20, 1390), (70, 1420), (-90, 1480), (150, 1500),
               (10, 1540), (-50, 1600), (100, 1610), (180, 1580)]


def estrella(cx, cy, r, col, rot=0.0, sw=4):
    pts = []
    for i in range(10):
        a = math.radians(rot) + i * math.pi / 5 - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f"<polygon points='{' '.join(pts)}' fill='{col}' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'/>"


def fondo(t, rev):
    s = []
    s.append(f"<rect width='{W}' height='{FLOOR}' fill='url(#wall)'/>")
    stripe = mix("#24675f", "#2f7f72", rev)
    for x in range(-20, W + 40, 90):
        s.append(f"<rect x='{x}' y='0' width='36' height='{FLOOR}' fill='{stripe}' opacity='0.55'/>")
    # ventana con noche nevada
    s.append(f"<rect x='282' y='272' width='516' height='576' rx='26' fill='#f4e3c3' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='310' y='300' width='460' height='520' rx='12' fill='url(#night)' stroke='{INK}' stroke-width='6'/>")
    s.append("<g clip-path='url(#win)'>")
    s.append(f"<circle cx='680' cy='400' r='46' fill='#fff6d6' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<circle cx='662' cy='390' r='9' fill='#efe2b8'/><circle cx='694' cy='420' r='6' fill='#efe2b8'/>")
    # tejados nevados lejanos
    s.append(f"<path d='M300 760 L380 700 L460 760 L520 715 L600 760 L680 690 L780 760 L780 830 L300 830 Z' fill='#2a3f78' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<path d='M300 770 Q540 735 780 772 L780 830 L300 830 Z' fill='#eaf4ff' stroke='{INK}' stroke-width='5'/>")
    for wx, wy in ((370, 730), (585, 735), (690, 722)):
        s.append(f"<rect x='{wx}' y='{wy}' width='18' height='20' fill='#ffd76a' opacity='{0.75 + 0.25*math.sin(t*3+wx):.2f}'/>")
    for sx, sy, sr, sp, ph in SNOW:
        yy = 300 + (sy + t * sp) % 540
        s.append(f"<circle cx='{sx + 10*math.sin(t*1.3+ph):.1f}' cy='{yy:.1f}' r='{sr:.1f}' fill='#ffffff' opacity='0.85'/>")
    s.append("</g>")
    s.append(f"<rect x='533' y='300' width='14' height='520' fill='#f4e3c3' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<rect x='310' y='553' width='460' height='14' fill='#f4e3c3' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<path d='M270 846 Q540 826 810 846 L816 880 L264 880 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # suelo de madera y alfombra
    s.append(f"<rect x='0' y='{FLOOR}' width='{W}' height='{H-FLOOR}' fill='#b8743f' stroke='{INK}' stroke-width='{LW}'/>")
    for y in (1760, 1830, 1900):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#8e5429' stroke-width='5'/>")
    for x, y in ((180, 1700), (520, 1760), (860, 1700), (330, 1830), (760, 1830), (90, 1900), (610, 1900)):
        s.append(f"<line x1='{x}' y1='{y}' x2='{x}' y2='{y+60}' stroke='#8e5429' stroke-width='5'/>")
    s.append(f"<ellipse cx='540' cy='1820' rx='420' ry='72' fill='#c8303c' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<ellipse cx='540' cy='1820' rx='330' ry='48' fill='none' stroke='#ffd23f' stroke-width='8' stroke-dasharray='26 18'/>")
    return "".join(s)


def arbol(t):
    s = [f"<g transform='translate(70,0)'>"]
    s.append(f"<rect x='-22' y='1620' width='44' height='80' fill='#7a4a24' stroke='{INK}' stroke-width='7'/>")
    for (yt, yb, w) in ((1180, 1380, 170), (1280, 1500, 220), (1400, 1640, 270)):
        s.append(f"<path d='M0 {yt} L{w/2:.0f} {yb} Q0 {yb+26} {-w/2:.0f} {yb} Z' fill='#2f9e5b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append("</g>")
    for i, (x, y) in enumerate(TREE_LIGHTS):
        on = 0.55 + 0.45 * math.sin(t * 5 + i * 1.7)
        col = ["#ffd23f", "#ff5a5f", "#4cc9f0", "#ffffff"][i % 4]
        s.append(f"<circle cx='{70 + x * 0.8:.0f}' cy='{y}' r='{11 + 4*on:.1f}' fill='{col}' opacity='{0.35+0.65*on:.2f}' stroke='{INK}' stroke-width='3'/>")
    s.append(estrella(70, 1170, 42 + 4 * math.sin(t * 4), "#ffd23f", rot=8 * math.sin(t * 2), sw=6))
    return "".join(s)


def chimenea(t, rev):
    s = []
    brick = "#c8643c"
    s.append(f"<rect x='200' y='1236' width='680' height='464' fill='{brick}' stroke='{INK}' stroke-width='{LW}'/>")
    for r, y in enumerate(range(1236, 1700, 58)):
        s.append(f"<line x1='205' y1='{y}' x2='875' y2='{y}' stroke='#9c4526' stroke-width='5'/>")
        off = 0 if r % 2 == 0 else 60
        for x in range(260 + off, 880, 120):
            s.append(f"<line x1='{x}' y1='{y}' x2='{x}' y2='{min(1700, y+58)}' stroke='#9c4526' stroke-width='5'/>")
    # hueco del fuego
    s.append(f"<path d='M350 1700 L350 1490 Q350 1400 440 1400 L640 1400 Q730 1400 730 1490 L730 1700 Z' fill='#2b1712' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<ellipse cx='540' cy='1640' rx='{150 + 10*math.sin(t*7):.0f}' ry='70' fill='url(#fireglow)'/>")
    # leños
    s.append(f"<rect x='420' y='1640' width='240' height='40' rx='20' fill='#7a4a24' stroke='{INK}' stroke-width='7' transform='rotate(-6 540 1660)'/>")
    s.append(f"<rect x='430' y='1650' width='230' height='38' rx='19' fill='#8f5a2e' stroke='{INK}' stroke-width='7' transform='rotate(7 540 1670)'/>")
    # llamas
    for i, (fx, fh, col) in enumerate(((490, 150, '#ff7a1a'), (590, 130, '#ff7a1a'), (540, 190, '#ff9f1c'), (540, 120, '#ffd23f'))):
        h = fh * (1 + 0.12 * math.sin(t * 9 + i * 2.1))
        sw = 12 * math.sin(t * 6 + i)
        w = fh * 0.38
        s.append(f"<path d='M{fx-w:.0f} 1650 Q{fx-w:.0f} {1650-h*0.5:.0f} {fx+sw:.0f} {1650-h:.0f} Q{fx+w:.0f} {1650-h*0.5:.0f} {fx+w:.0f} 1650 Z' "
                 f"fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # repisa y base
    s.append(f"<rect x='160' y='1180' width='760' height='62' rx='10' fill='#8b5a2b' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='180' y='1690' width='720' height='34' rx='8' fill='#9aa0a8' stroke='{INK}' stroke-width='7'/>")
    # guirnalda en la repisa
    pts = " ".join(f"{x},{1238 + 22*math.sin((x-160)/760*math.pi*4)**2:.0f}" for x in range(170, 915, 15))
    s.append(f"<polyline points='{pts}' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>")
    s.append(f"<polyline points='{pts}' fill='none' stroke='#2f9e5b' stroke-width='20' stroke-linecap='round'/>")
    for i, x in enumerate(range(215, 900, 95)):
        y = 1238 + 22 * math.sin((x - 160) / 760 * math.pi * 4) ** 2 + 16
        col = ["#ff5a5f", "#ffd23f", "#4cc9f0"][i % 3]
        s.append(f"<circle cx='{x}' cy='{y:.0f}' r='14' fill='{col}' stroke='{INK}' stroke-width='4'/>")
        s.append(f"<circle cx='{x-4}' cy='{y-5:.0f}' r='4' fill='#fff' opacity='{0.5+0.5*math.sin(t*4+i):.2f}'/>")
    # velas sobre la repisa
    for cx in (250, 830):
        s.append(f"<rect x='{cx-18}' y='1100' width='36' height='80' rx='6' fill='#fff4dc' stroke='{INK}' stroke-width='6'/>")
        fl = 1 + 0.15 * math.sin(t * 11 + cx)
        s.append(f"<circle cx='{cx}' cy='1080' r='{34*fl:.0f}' fill='url(#candle)'/>")
        s.append(f"<path d='M{cx-11} 1094 Q{cx} {1094-38*fl:.0f} {cx+11} 1094 Q{cx} 1104 {cx-11} 1094 Z' fill='#ffcf3f' stroke='{INK}' stroke-width='4'/>")
    # regalos en el suelo (derecha)
    s.append(f"<rect x='925' y='1600' width='120' height='100' fill='#4cc9f0' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='975' y='1600' width='20' height='100' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<rect x='940' y='1530' width='90' height='70' fill='#ff5a5f' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='975' y='1530' width='20' height='70' fill='#ffffff' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<path d='M985 1530 Q955 1495 970 1490 Q990 1495 985 1530 Q1010 1495 1025 1500 Q1030 1515 985 1530 Z' fill='#ffffff' stroke='{INK}' stroke-width='4'/>")
    return "".join(s)


SOCK = "M-66 62 L-66 252 Q-66 335 14 335 L122 335 Q178 335 178 285 Q178 232 120 228 L66 222 L66 62 Z"


def calcetin(t, rev, swell, joy):
    """Calcetín navideño original: puño blanco esponjoso, cuerpo rojo con franjas verdes, talón y punta blancos."""
    blink = 1.0 if (t % 2.7) > 0.12 else 0.12
    g = []
    g.append(f"<path d='{SOCK}' fill='#e63946' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("<g clip-path='url(#sockclip)'>")
    for y in (95, 255):
        g.append(f"<rect x='-80' y='{y}' width='280' height='26' fill='#2f9e5b'/>")
    g.append(f"<path d='M-70 250 Q-66 340 20 340 L20 300 Q-10 300 -20 250 Z' fill='#fff7ee'/>")
    g.append(f"<path d='M140 222 Q190 230 185 290 Q180 345 135 340 Q150 290 140 222 Z' fill='#fff7ee'/>")
    g.append("</g>")
    g.append(f"<path d='{SOCK}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(estrella(-28, 300, 20, "#ffd23f", rot=10 * math.sin(t * 3)))
    # cara
    eye_s = 1 + 0.35 * swell
    for ex in (-26, 26):
        g.append(f"<g transform='translate({ex},168) scale({eye_s:.3f},{eye_s*blink:.3f})'>"
                 f"<ellipse rx='17' ry='21' fill='#ffffff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{2 + 3*math.sin(t*1.5):.1f}' cy='3' r='10' fill='{INK}'/><circle cx='-2' cy='-3' r='4' fill='#fff'/></g>")
    g.append(f"<ellipse cx='-44' cy='202' rx='12' ry='7' fill='#ff9aa8' opacity='0.85'/><ellipse cx='44' cy='202' rx='12' ry='7' fill='#ff9aa8' opacity='0.85'/>")
    if swell > 0.3 and joy < 0.5:
        g.append(f"<ellipse cx='0' cy='212' rx='{9+5*swell:.1f}' ry='{11+6*swell:.1f}' fill='#7a1020' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-22 204 Q0 {226 + 10*joy:.0f} 22 204' fill='#7a1020' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # puño esponjoso y lazo de colgar
    g.append(f"<path d='M-12 6 Q0 -38 12 6' fill='none' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>")
    g.append(f"<path d='M-12 6 Q0 -38 12 6' fill='none' stroke='#ffd23f' stroke-width='5' stroke-linecap='round'/>")
    puff = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#ffffff' stroke='{INK}' stroke-width='6'/>"
                   for x, y, r in ((-62, 38, 26), (62, 38, 26), (-30, 24, 28), (30, 24, 28), (0, 34, 30), (-46, 62, 22), (46, 62, 22), (0, 64, 24)))
    g.append(f"<rect x='-84' y='6' width='168' height='70' rx='30' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>{puff}")
    g.append(f"<rect x='-80' y='26' width='160' height='34' fill='#ffffff'/>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.5)          # destello y cambio de luz
    grow = seg(t, REVELACION, REVELACION + 0.55)        # crece a gigante
    pop = 0 if t < REVELACION else 0.10 * math.sin(math.pi * clamp((t - REVELACION) / 0.7)) * (1 - clamp((t - REVELACION - 0.35) / 0.6))
    swell = seg(t, 4.3, 6.45) * (1 - grow)
    joy = seg(t, REVELACION + 0.4, REVELACION + 0.9)
    defs = (
        f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#1a4f4a', '#2a6b60', rev)}'/>"
        f"<stop offset='1' stop-color='{mix('#123c38', '#22594f', rev)}'/></linearGradient>"
        "<linearGradient id='night' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#14214d'/><stop offset='1' stop-color='#3a5a9e'/></linearGradient>"
        "<clipPath id='win'><rect x='310' y='300' width='460' height='520' rx='12'/></clipPath>"
        f"<clipPath id='sockclip'><path d='{SOCK}'/></clipPath>"
        "<radialGradient id='fireglow'><stop offset='0' stop-color='#ffb347' stop-opacity='0.9'/><stop offset='1' stop-color='#ff6a00' stop-opacity='0'/></radialGradient>"
        "<radialGradient id='candle'><stop offset='0' stop-color='#fff1b0' stop-opacity='0.8'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>"
        f"<radialGradient id='halo'><stop offset='0' stop-color='#fff6c8' stop-opacity='{0.95*rev:.3f}'/>"
        f"<stop offset='0.45' stop-color='#ffd23f' stop-opacity='{0.55*rev:.3f}'/><stop offset='1' stop-color='#ffb000' stop-opacity='0'/></radialGradient>"
    )
    body = [f"<rect width='{W}' height='{H}' fill='#123c38'/>"]
    z = 1 + 0.10 * seg(t, REVELACION, REVELACION + 1.6)
    inner = [fondo(t, rev), arbol(t), chimenea(t, rev)]

    # halo y rayos dorados detrás del calcetín gigante
    if rev > 0:
        cx, cy = 540, 1420
        rays = []
        for i in range(14):
            a = i * 360 / 14 + t * 18
            rays.append(f"<path d='M0 0 L-55 -900 L55 -900 Z' fill='#fff2a8' opacity='{0.28*rev:.2f}' transform='translate({cx},{cy}) rotate({a:.1f})'/>")
        inner.append("".join(rays))
        inner.append(f"<circle cx='{cx}' cy='{cy}' r='{lerp(200, 640, rev):.0f}' fill='url(#halo)'/>")

    # entrada: cae y se engancha (0-0.8 s); balanceo; regalito a los 2,6 s; tiembla e hincha 4,3-6,45 s
    drop = (1 - seg(t, 0, 0.55)) * -260 + (8 * math.sin(clamp((t - 0.55) / 0.5) * math.pi) if 0.55 < t < 1.05 else 0)
    swing = 9 * math.sin(t * 2.4) * math.exp(-0.25 * t) + 3 * math.sin(t * 1.7)
    shake = swell * 4 * math.sin(t * 38)
    gift_t = clamp((t - 2.55) / 0.55)
    squash = 0.0
    if 3.1 < t < 3.6:
        squash = 0.08 * math.sin((t - 3.1) / 0.5 * math.pi)
    # regalito cayendo dentro del calcetín (se dibuja detrás)
    if 2.55 <= t < 3.15:
        gy = lerp(940, HOOK_Y + 40, gift_t * gift_t)
        inner.append(f"<g transform='translate({HOOK_X},{gy:.0f}) rotate({gift_t*200:.0f})'>"
                     f"<rect x='-28' y='-28' width='56' height='56' fill='#7bd389' stroke='{INK}' stroke-width='6'/>"
                     f"<rect x='-7' y='-28' width='14' height='56' fill='#ffd23f'/><rect x='-28' y='-7' width='56' height='14' fill='#ffd23f'/></g>")
    # globos que salen del puño en la revelación
    balloons = []
    if t >= REVELACION + 0.2:
        for i, (dx, sp, col, ph) in enumerate(BALLOONS):
            k = ease(clamp((t - REVELACION - 0.2 - i * 0.04) / 1.1))
            if k <= 0:
                continue
            bx = GIANT_X + dx * 470 * k + 14 * math.sin(t * 2 + ph)
            by = lerp(GIANT_Y + 40, 960 + 90 * (1 - sp) * 2 + 20 * math.sin(t * 1.6 + ph), k)
            sx = GIANT_X + dx * 90
            balloons.append(f"<path d='M{sx:.0f} {GIANT_Y + 60} Q{(sx+bx)/2 + 25*math.sin(t*3+ph):.0f} {(GIANT_Y+by)/2:.0f} {bx:.0f} {by+62:.0f}' fill='none' stroke='{INK}' stroke-width='4'/>")
            balloons.append(f"<ellipse cx='{bx:.0f}' cy='{by:.0f}' rx='48' ry='58' fill='{col}' stroke='{INK}' stroke-width='7'/>")
            balloons.append(f"<path d='M{bx-9:.0f} {by+66:.0f} L{bx:.0f} {by+56:.0f} L{bx+9:.0f} {by+66:.0f} Z' fill='{col}' stroke='{INK}' stroke-width='4'/>")
            balloons.append(f"<ellipse cx='{bx-16:.0f}' cy='{by-20:.0f}' rx='10' ry='16' fill='#ffffff' opacity='0.6'/>")
    inner.append("".join(balloons))

    # calcetín: del gancho a gigante
    k = grow
    sx_ = lerp(HOOK_X, GIANT_X, k)
    sy_ = lerp(HOOK_Y + drop, GIANT_Y, k)
    base_s = lerp(1 + 0.22 * swell, GIANT_S, k) * (1 + pop)
    rot = lerp(swing + shake, 2 * math.sin(t * 1.8), k)
    sxx = base_s * (1 + 0.18 * swell + squash)
    syy = base_s * (1 - squash)
    inner.append(f"<g transform='translate({sx_:.1f},{sy_:.1f}) rotate({rot:.2f}) scale({sxx:.4f},{syy:.4f})'>{calcetin(t, rev, swell, joy)}</g>")
    # gancho dorado (solo mientras cuelga)
    if k < 0.5:
        inner.append(f"<circle cx='{HOOK_X}' cy='{HOOK_Y - 4}' r='10' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")

    # chispas al hincharse
    if 4.6 < t < REVELACION + 0.1:
        for i in range(6):
            a = t * 3 + i * 1.05
            r = 170 + 30 * math.sin(t * 6 + i)
            inner.append(estrella(HOOK_X + 20 + r * math.cos(a), HOOK_Y + 170 + r * 0.8 * math.sin(a), 14 + 6 * math.sin(t * 9 + i), "#ffd23f"))
    # confeti tras la revelación
    if t >= REVELACION:
        tt = t - REVELACION
        for cx, cy, sp, ph, col in CONF:
            y = 1000 + cy + tt * sp * 3.2
            if y < 1000 or y > H:
                continue
            x = cx + 30 * math.sin(tt * 2 + ph)
            inner.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='14' height='24' rx='3' fill='{col}' stroke='{INK}' stroke-width='3' transform='rotate({(tt*240 + ph*57) % 360:.0f} {x:.0f} {y:.0f})'/>")
    # destello
    flash = clamp(1 - abs(t - REVELACION - 0.08) / 0.3) * 0.55
    if flash > 0:
        inner.append(f"<rect width='{W}' height='{H}' fill='#fff8d8' opacity='{flash:.2f}'/>")

    body.append(f"<g transform='translate(540,1400) scale({z:.4f}) translate(-540,-1400)'>{''.join(inner)}</g>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(body)}</svg>")
