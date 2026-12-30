"""2026-12-30-c2 · Inventos: las gafas se inventaron en Italia hacia 1290, hace más de 700 años.

Las primeras gafas se fabricaron en Italia, muy probablemente en Pisa, hacia 1290; en un sermón del
23-02-1306 el fraile dominico Giordano da Pisa dijo que «aún no hace veinte años» que se había hallado
el arte de hacer anteojos. Servían para leer de cerca (vista cansada) y no tenían patillas: dos lentes
unidas por un remache que se sujetaban en la nariz (las patillas llegaron en el siglo XVIII)
(History of Science Museum, Oxford «Spectacles: technology unknown to the ancients, c. 1290»;
Lienhard, Engines of Our Ingenuity n.º 999 «Spectacles»; All About Vision «History of glasses»).
Protagonista: un monje copista anciano original, de barba blanca y hábito marrón, ante un libro en un
atril; las letras se ven borrosas, entorna los ojos y se acerca; llegan volando unas gafas de remache
y se le posan en la nariz: en la revelación el libro se ve nítido, destello dorado y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.4    # las gafas se posan en la nariz: el libro se ve nítido
MUSICA = 2

rng = np.random.default_rng(1290)
STARS = [(rng.uniform(655, 925), rng.uniform(470, 900), rng.uniform(2.5, 5), rng.uniform(0, 6.28)) for _ in range(14)]
MOTES = [(rng.uniform(0, W), rng.uniform(1000, 1700), rng.uniform(3, 6), rng.uniform(0, 6.28)) for _ in range(22)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(180, 420), rng.uniform(0.7, 1.3)) for _ in range(16)]
# renglones del libro: (página, fila, longitud relativa)
LINES = [(p, r, rng.uniform(0.6, 1.0)) for p in (0, 1) for r in range(7)]

DESK = 1520
HX, HY = 330, 1150          # centro de la cara del monje
BOOK = (565, 1185, 1015, 1455)   # caja del libro abierto en el atril


def state(t):
    enter = seg(t, 0, 1.6)
    dx = lerp(-380, 0, enter)                           # el monje entra desde la izquierda
    squint = seg(t, 2.2, 2.8) * (1 - seg(t, 7.3, 7.5))
    # se acerca al libro y se aleja (vista cansada)
    lean = 45 * math.sin(math.pi * seg(t, 2.8, 4.6)) - 30 * math.sin(math.pi * seg(t, 4.6, 6.2)) + 18 * seg(t, 6.2, 7.0)
    lean *= (1 - seg(t, 7.3, 7.8))
    rev = seg(t, 7.3, 7.9)
    return dx, squint, lean, rev


def glasses(cx, cy, rot, sc, rev):
    """Gafas medievales de remache: dos lentes redondas unidas por arriba, sin patillas."""
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({sc:.3f})'>"]
    for lx in (-44, 44):
        g.append(f"<line x1='{lx * 0.4:.0f}' y1='-38' x2='{lx * 0.15:.0f}' y2='-62' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
        g.append(f"<line x1='{lx * 0.4:.0f}' y1='-38' x2='{lx * 0.15:.0f}' y2='-62' stroke='#a8743f' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<circle cx='0' cy='-64' r='11' fill='#e0b25a' stroke='{INK}' stroke-width='6'/>")
    for lx in (-44, 44):
        g.append(f"<circle cx='{lx}' cy='0' r='40' fill='#dff4ff' fill-opacity='{0.35 + 0.15 * rev:.2f}' stroke='{INK}' stroke-width='{LW + 7}'/>")
        g.append(f"<circle cx='{lx}' cy='0' r='40' fill='none' stroke='#a8743f' stroke-width='9'/>")
        g.append(f"<path d='M{lx - 22} -14 Q{lx - 14} -26 {lx} -28' fill='none' stroke='#fff' stroke-width='7' stroke-linecap='round' opacity='0.9'/>")
    g.append("</g>")
    return "".join(g)


def monk(t, dx, squint, lean, rev, on_nose):
    s = [f"<g transform='translate({dx:.1f},0)'>"]
    # hábito (cuerpo) detrás del escritorio
    s.append(f"<path d='M60 {DESK + 40} Q70 1320 200 1270 L460 1270 Q590 1320 600 {DESK + 40} Z' fill='#8a5532' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M330 1290 L330 {DESK}' stroke='#6e4024' stroke-width='8'/>")
    s.append(f"<path d='M190 1300 Q250 1380 330 1360 Q410 1380 470 1300' fill='none' stroke='#6e4024' stroke-width='8'/>")
    # brazo y mano sobre el libro
    s.append(f"<path d='M470 1320 Q560 1380 600 1430' fill='none' stroke='{INK}' stroke-width='64' stroke-linecap='round'/>")
    s.append(f"<path d='M470 1320 Q560 1380 600 1430' fill='none' stroke='#9a6240' stroke-width='48' stroke-linecap='round'/>")
    s.append(f"<ellipse cx='618' cy='1440' rx='34' ry='26' fill='#f2c39a' stroke='{INK}' stroke-width='7'/>")
    s.append("</g>")
    # cabeza (se inclina hacia el libro)
    bob = 3 * math.sin(t * 2.4)
    hx, hy = HX + dx + lean, HY + bob
    tilt = lean * 0.12
    s.append(f"<g transform='translate({hx:.1f},{hy:.1f}) rotate({tilt:.2f})'>")
    # capucha
    s.append(f"<path d='M-150 120 Q-190 -60 -60 -150 Q30 -195 120 -130 Q190 -60 170 120 Q60 150 -150 120 Z' fill='#9a6240' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M-115 100 Q-140 -50 -40 -110 Q40 -140 105 -90 Q150 -30 140 100 Z' fill='#5c341c'/>")
    # cara
    s.append(f"<ellipse cx='0' cy='0' rx='112' ry='120' fill='#f6cfa6' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<ellipse cx='-62' cy='34' rx='22' ry='14' fill='#f4a08a' opacity='0.7'/>")
    s.append(f"<ellipse cx='78' cy='34' rx='20' ry='13' fill='#f4a08a' opacity='0.7'/>")
    # oreja
    s.append(f"<ellipse cx='-108' cy='8' rx='20' ry='30' fill='#f2c39a' stroke='{INK}' stroke-width='7'/>")
    # barba blanca
    s.append(f"<path d='M-100 30 Q-120 150 -40 200 Q0 235 50 205 Q130 160 108 30 Q70 80 0 78 Q-60 80 -100 30 Z' fill='#f7f4ee' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M-50 120 Q-40 160 -20 180 M20 130 Q30 165 45 185' fill='none' stroke='#cfcac0' stroke-width='6' stroke-linecap='round'/>")
    # bigote y boca
    smile = rev
    my = 70
    mouth = f"M-20 {my} Q10 {my + lerp(-10, 22, smile):.0f} 42 {my}"
    s.append(f"<path d='{mouth}' fill='{mix('#f7f4ee', '#7a2e2e', smile)}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    s.append(f"<path d='M-36 58 Q-6 40 12 54 Q30 40 60 58 Q34 70 12 62 Q-12 70 -36 58 Z' fill='#ece7de' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # ojos
    blink = (t % 3.3) < 0.12 and squint < 0.5
    ey = -12
    look = lerp(6, 10, seg(t, 2.8, 4.6))
    for ex in (-30, 52):
        if on_nose:
            r = 26
            s.append(f"<ellipse cx='{ex}' cy='{ey}' rx='{r}' ry='{r * 1.1:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
            s.append(f"<circle cx='{ex + look:.1f}' cy='{ey + 2}' r='14' fill='#3a2a20'/>")
            s.append(f"<circle cx='{ex + look - 5:.1f}' cy='{ey - 4}' r='5' fill='#fff'/>")
        elif squint > 0.5 or blink:
            s.append(f"<path d='M{ex - 20} {ey} Q{ex} {ey + 8} {ex + 20} {ey}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
        else:
            s.append(f"<ellipse cx='{ex}' cy='{ey}' rx='15' ry='18' fill='#fff' stroke='{INK}' stroke-width='6'/>")
            s.append(f"<circle cx='{ex + 4}' cy='{ey + 2}' r='9' fill='#3a2a20'/>")
            s.append(f"<circle cx='{ex + 1}' cy='{ey - 2}' r='3.5' fill='#fff'/>")
    # cejas blancas pobladas (bajan al entornar los ojos)
    bd = lerp(0, 12, squint) - 10 * rev
    for ex, sgn in ((-30, -1), (52, 1)):
        s.append(f"<path d='M{ex - 26} {ey - 34 + bd * (0.4 if sgn < 0 else 1):.0f} Q{ex} {ey - 52 + bd:.0f} {ex + 26} {ey - 34 + bd * (1 if sgn < 0 else 0.4):.0f}' fill='none' stroke='{INK}' stroke-width='17' stroke-linecap='round'/>")
        s.append(f"<path d='M{ex - 26} {ey - 34 + bd * (0.4 if sgn < 0 else 1):.0f} Q{ex} {ey - 52 + bd:.0f} {ex + 26} {ey - 34 + bd * (1 if sgn < 0 else 0.4):.0f}' fill='none' stroke='#f7f4ee' stroke-width='9' stroke-linecap='round'/>")
    # nariz
    s.append(f"<path d='M28 4 Q44 40 34 50 Q18 56 6 44' fill='#f0b58c' stroke='{INK}' stroke-width='7' stroke-linejoin='round' stroke-linecap='round'/>")
    if on_nose:
        s.append(glasses(11, ey + 2, 0, 1.0, rev))
    s.append("</g>")
    return "".join(s), (hx, hy, tilt)


def book(t, rev, blur_id):
    x0, y0, x1, y1 = BOOK
    mx = (x0 + x1) / 2
    s = []
    # atril
    s.append(f"<path d='M{x0 + 30} {y1 + 10} L{x1 - 30} {y1 + 10} L{x1 - 80} {DESK} L{x0 + 80} {DESK} Z' fill='#7a4a28' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # tapas y páginas
    s.append(f"<path d='M{x0 - 14} {y0 + 16} L{mx} {y0 + 34} L{x1 + 14} {y0 + 16} L{x1 + 20} {y1 + 18} L{mx} {y1 + 34} L{x0 - 20} {y1 + 18} Z' fill='#8e2f2a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    page = mix("#f3e3b8", "#fff8df", rev)
    s.append(f"<path d='M{x0} {y0} Q{(x0 + mx) / 2} {y0 - 18} {mx} {y0 + 18} L{mx} {y1 + 18} Q{(x0 + mx) / 2} {y1 - 6} {x0} {y1} Z' fill='{page}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<path d='M{x1} {y0} Q{(x1 + mx) / 2} {y0 - 18} {mx} {y0 + 18} L{mx} {y1 + 18} Q{(x1 + mx) / 2} {y1 - 6} {x1} {y1} Z' fill='{page}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # renglones (borrosos hasta la revelación)
    s.append(f"<g filter='url(#{blur_id})'>")
    for p, r, ln in LINES:
        ax = x0 + 34 if p == 0 else mx + 26
        wid = (mx - x0 - 60) * ln
        yy = y0 + 46 + r * 33
        if p == 0 and r < 2:
            continue
        s.append(f"<line x1='{ax:.0f}' y1='{yy:.0f}' x2='{ax + wid:.0f}' y2='{yy:.0f}' stroke='#3b2a1e' stroke-width='9' stroke-linecap='round' stroke-dasharray='{18 + r * 3} 9'/>")
    # inicial miniada (solo un adorno, sin letra)
    s.append(f"<rect x='{x0 + 32}' y='{y0 + 26}' width='62' height='62' rx='8' fill='#d23c3c' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<circle cx='{x0 + 63}' cy='{y0 + 57}' r='16' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<path d='M{mx + 40} {y1 - 70} q30 -40 60 0 q30 -40 60 0' fill='none' stroke='#2f8f5b' stroke-width='8' stroke-linecap='round'/>")
    s.append("</g>")
    return "".join(s)


def candle(t, rev):
    cx, cy = 150, DESK + 10
    fl = 1 + 0.08 * math.sin(t * 17) + 0.05 * math.sin(t * 29)
    s = [f"<circle cx='{cx}' cy='{cy - 190}' r='{150 * fl:.0f}' fill='url(#flame)'/>",
         f"<ellipse cx='{cx}' cy='{cy}' rx='70' ry='18' fill='#c9a24a' stroke='{INK}' stroke-width='7'/>",
         f"<rect x='{cx - 30}' y='{cy - 150}' width='60' height='150' rx='10' fill='#fff3d6' stroke='{INK}' stroke-width='{LW}'/>",
         f"<path d='M{cx + 12} {cy - 150} q8 30 0 46' fill='none' stroke='#efdcb4' stroke-width='9' stroke-linecap='round'/>",
         f"<line x1='{cx}' y1='{cy - 150}' x2='{cx}' y2='{cy - 168}' stroke='{INK}' stroke-width='5'/>",
         f"<g transform='translate({cx},{cy - 172}) scale({0.9 * fl:.3f},{fl:.3f}) rotate({4 * math.sin(t * 6):.1f})'>"
         f"<path d='M0 -62 Q30 -18 18 6 Q0 22 -18 6 Q-30 -18 0 -62 Z' fill='#ffb52e' stroke='{INK}' stroke-width='6'/>"
         f"<path d='M0 -30 Q12 -6 6 6 Q0 12 -6 6 Q-12 -6 0 -30 Z' fill='#fff4b0'/></g>"]
    return "".join(s)


def background(t, rev, squint):
    wall = mix(mix("#c9b79a", "#b8a789", squint * 0.5), "#f3e2b8", rev)
    joint = mix("#9e8a6c", "#d6be8c", rev)
    s = [f"<rect width='{W}' height='{H}' fill='{wall}'/>",
         f"<rect width='{W}' height='{H}' fill='url(#shade)'/>"]
    # sillares de piedra
    for row, y in enumerate(range(0, DESK, 130)):
        off = 0 if row % 2 == 0 else 110
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='{joint}' stroke-width='6'/>")
        for x in range(-off, W + 220, 220):
            s.append(f"<line x1='{x}' y1='{y}' x2='{x}' y2='{y + 130}' stroke='{joint}' stroke-width='6'/>")
    # ventana en arco con cielo nocturno y luna
    wx0, wx1, wy0, wy1 = 640, 940, 440, 920
    wm = (wx0 + wx1) / 2
    arch = f"M{wx0} {wy1} L{wx0} {wy0 + 150} A150 150 0 0 1 {wx1} {wy0 + 150} L{wx1} {wy1} Z"
    s.append(f"<path d='M{wx0 - 30} {wy1 + 20} L{wx0 - 30} {wy0 + 150} A180 180 0 0 1 {wx1 + 30} {wy0 + 150} L{wx1 + 30} {wy1 + 20} Z' fill='#a8957a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='{arch}' fill='url(#night)' stroke='{INK}' stroke-width='{LW}'/>")
    for sx, sy, sr, ph in STARS:
        a = 0.5 + 0.5 * math.sin(t * 3 + ph)
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff7d0' opacity='{0.35 + 0.6 * a:.2f}'/>")
    mxm = wm + 50 + 10 * math.sin(t * 0.6)
    s.append(f"<circle cx='{mxm:.0f}' cy='{wy0 + 170}' r='52' fill='#fff3c4' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<circle cx='{mxm - 16:.0f}' cy='{wy0 + 160}' r='10' fill='#eedc9a'/>")
    s.append(f"<line x1='{wm}' y1='{wy0}' x2='{wm}' y2='{wy1}' stroke='{INK}' stroke-width='10'/>")
    s.append(f"<line x1='{wx0}' y1='{wy0 + 260}' x2='{wx1}' y2='{wy0 + 260}' stroke='{INK}' stroke-width='10'/>")
    s.append(f"<rect x='{wx0 - 50}' y='{wy1 + 10}' width='{wx1 - wx0 + 100}' height='34' rx='8' fill='#a8957a' stroke='{INK}' stroke-width='{LW}'/>")
    # estante con libros a la izquierda (debajo de la mitad)
    s.append(f"<rect x='-20' y='1040' width='300' height='26' rx='6' fill='#7a4a28' stroke='{INK}' stroke-width='7'/>")
    for i, (c, hgt) in enumerate((("#2e6fb0", 120), ("#c0392b", 100), ("#2f8f5b", 130), ("#d6a32e", 110))):
        bx = 20 + i * 58
        s.append(f"<rect x='{bx}' y='{1040 - hgt}' width='48' height='{hgt}' rx='6' fill='{c}' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def desk():
    s = [f"<rect x='-20' y='{DESK}' width='{W + 40}' height='60' fill='#9a6238' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='-20' y='{DESK + 60}' width='{W + 40}' height='{H - DESK}' fill='#7a4a28' stroke='{INK}' stroke-width='{LW}'/>"]
    for x in range(90, W, 230):
        s.append(f"<line x1='{x}' y1='{DESK + 70}' x2='{x}' y2='{H}' stroke='#5e3820' stroke-width='7'/>")
    for x, y in ((200, 1700), (620, 1780), (900, 1660), (420, 1860)):
        s.append(f"<path d='M{x} {y} q40 -14 80 0' fill='none' stroke='#5e3820' stroke-width='6' stroke-linecap='round'/>")
    # tintero y pluma
    s.append(f"<ellipse cx='1000' cy='{DESK + 6}' rx='48' ry='14' fill='#2a2a3a' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M958 {DESK + 6} L962 {DESK - 50} Q1000 {DESK - 66} 1038 {DESK - 50} L1042 {DESK + 6} Z' fill='#3a3f5a' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M1005 {DESK - 56} Q1040 {DESK - 200} 1075 {DESK - 250} Q1060 {DESK - 160} 1010 {DESK - 60} Z' fill='#fdfbf4' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def frame(t):
    dx, squint, lean, rev = state(t)
    blur = lerp(lerp(6.0, 8.0, seg(t, 2.2, 3.2)), 0, seg(t, 7.3, 7.55))
    blur += 1.2 * squint * (0.5 + 0.5 * math.sin(t * 5))
    defs = ("<linearGradient id='night' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#1d2a5a'/>"
            "<stop offset='1' stop-color='#3f4f8f'/></linearGradient>"
            f"<radialGradient id='flame'><stop offset='0' stop-color='#fff1b0' stop-opacity='{0.65 + 0.2 * rev:.2f}'/>"
            "<stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='shade' cx='0.5' cy='0.75' r='0.8'><stop offset='0.4' stop-color='#000' stop-opacity='0'/>"
            f"<stop offset='1' stop-color='#2a1a14' stop-opacity='{0.35 * (1 - rev):.2f}'/></radialGradient>"
            f"<radialGradient id='burst'><stop offset='0' stop-color='#fffbe6' stop-opacity='{0.9 * rev:.2f}'/>"
            f"<stop offset='0.4' stop-color='#ffe27a' stop-opacity='{0.55 * rev:.2f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>"
            f"<filter id='blur' x='-10%' y='-30%' width='120%' height='160%'><feGaussianBlur stdDeviation='{max(0.01, blur):.2f}'/></filter>")
    on_nose = t >= 7.35
    body, (hx, hy, tilt) = monk(t, dx, squint, lean, rev, on_nose)
    c = [background(t, rev, squint)]
    # destello de la revelación detrás de la cabeza y el libro
    if rev > 0:
        c.append(f"<circle cx='560' cy='1220' r='{lerp(200, 720, rev):.0f}' fill='url(#burst)'/>")
        for i in range(12):
            a = i * math.pi / 6 + t * 0.4
            r0, r1 = 210, lerp(240, 400, rev)
            c.append(f"<line x1='{560 + r0 * math.cos(a):.0f}' y1='{1220 + r0 * math.sin(a):.0f}' x2='{560 + r1 * math.cos(a):.0f}' y2='{1220 + r1 * math.sin(a):.0f}' "
                     f"stroke='#fff2a8' stroke-width='18' stroke-linecap='round' opacity='{0.75 * rev:.2f}'/>")
    c.append(book(t, rev, "blur"))
    c.append(body)
    # gafas volando hacia la nariz (5,0 - 7,35 s)
    if 5.0 <= t < 7.35:
        k = seg(t, 5.0, 7.3)
        tx, ty = hx + 11 * math.cos(math.radians(tilt)), hy - 10
        gx = lerp(1180, tx, k) + 60 * math.sin(math.pi * k) * math.sin(t * 3)
        gy = lerp(1180, ty, k) - 70 * math.sin(math.pi * k)
        rot = lerp(-200, tilt, ease(k))
        sc = lerp(1.25, 1.0, k)
        for j in range(5):
            tk = clamp(k - 0.05 * (j + 1))
            px = lerp(1180, tx, tk); py = lerp(1180, ty, tk) - 70 * math.sin(math.pi * tk)
            c.append(f"<circle cx='{px:.0f}' cy='{py + 30 * math.sin(t * 9 + j):.0f}' r='{10 - j * 1.5:.1f}' fill='#fff3a0' stroke='{INK}' stroke-width='3' opacity='{0.9 - j * 0.15:.2f}'/>")
        c.append(glasses(gx, gy, rot, sc, 0))
    c.append(desk())
    c.append(candle(t, rev))
    # chispas doradas en la revelación
    if rev > 0:
        for a, r, sp in SPARK:
            rr = r * (0.6 + 0.5 * seg(t, 7.35, 9.5)) + 20 * math.sin(t * 4 * sp)
            sx = 560 + rr * math.cos(a + t * 0.3 * sp); sy = 1240 + rr * math.sin(a + t * 0.3 * sp)
            sz = 14 * rev * (0.7 + 0.3 * math.sin(t * 8 + a))
            c.append(f"<path d='M{sx:.0f} {sy - sz:.0f} L{sx + sz * 0.3:.0f} {sy - sz * 0.3:.0f} L{sx + sz:.0f} {sy:.0f} L{sx + sz * 0.3:.0f} {sy + sz * 0.3:.0f} "
                     f"L{sx:.0f} {sy + sz:.0f} L{sx - sz * 0.3:.0f} {sy + sz * 0.3:.0f} L{sx - sz:.0f} {sy:.0f} L{sx - sz * 0.3:.0f} {sy - sz * 0.3:.0f} Z' fill='#ffe45c' stroke='{INK}' stroke-width='3'/>")
    # motas de polvo a la luz de la vela
    for mx, my, mr, ph in MOTES:
        yy = (my - t * 18) % 700 + 1000
        c.append(f"<circle cx='{mx + 14 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{mr:.1f}' fill='#fff1c4' opacity='{0.35 + 0.25 * math.sin(t * 2 + ph):.2f}'/>")
    z = 1 + 0.18 * seg(t, 7.3, 10)
    return ("<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>"
            f"<defs>{defs}</defs>"
            f"<g transform='translate(520,1260) scale({z:.4f}) translate(-520,-1260)'>{''.join(c)}</g></svg>")
