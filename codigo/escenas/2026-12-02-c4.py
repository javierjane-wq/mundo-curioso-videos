"""El crujido de los nudillos: una burbuja de gas dentro de la articulación.

Una mano sube y mueve los dedos delante de una pared de casa; una lupa de "rayos X" muestra por
dentro el nudillo del dedo corazón: dos huesos (con caritas) dentro de una cápsula llena de
líquido. Al estirar el dedo los huesos se separan y, en la revelación, se forma de golpe una
burbuja de gas en el líquido: ¡CRAC! (destello, estallido de cómic y zoom).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.4    # aparece la burbuja: ¡crac!
MUSICA = 4

rng = np.random.default_rng(1202)
DOTS = [(rng.uniform(0, W), rng.uniform(0, 1560), rng.uniform(8, 16), rng.uniform(0, 6.28)) for _ in range(46)]
MOTES = [(rng.uniform(0, W), rng.uniform(200, 1500), rng.uniform(3, 6), rng.uniform(15, 40), rng.uniform(0, 6.28)) for _ in range(26)]
FLUID = [(rng.uniform(-90, 90), rng.uniform(-50, 50), rng.uniform(4, 8), rng.uniform(0, 6.28)) for _ in range(16)]
SKIN = "#ffc9a3"
SKIN_D = "#e9a27c"

# mano (palma hacia nosotros): dedos (x base, ancho, largo, ángulo); el 2 es el dedo corazón
FINGERS = [(-92, 50, 135, -14), (-32, 56, 180, -5), (30, 58, 195, 2), (90, 56, 170, 10)]
BASE_Y = -250
HX, HY0, HS = 350, 1760, 1.15          # posición y escala de la mano
LX, LY, LR = 770, 1250, 228            # lupa de rayos X


def stretch(t):
    """Cuánto se estira el dedo corazón (0..1) y su retroceso tras el crac."""
    pull = seg(t, 5.0, 7.3)
    snap = seg(t, 7.4, 7.7)
    return pull * (1 - 0.6 * snap)


def finger_len(i, t):
    bx, w, L, a = FINGERS[i]
    return L + (30 * stretch(t) if i == 2 else 0)


def finger_ang(i, t):
    bx, w, L, a = FINGERS[i]
    calm = 1 - 0.8 * seg(t, 4.8, 5.4) * (1 - seg(t, 7.8, 8.6))
    wig = 4 * math.sin(t * 3.1 + i * 1.3) * calm
    if i == 2:
        wig *= 0.4
    return a + wig


def hand_shapes(t, extra=""):
    out = []
    for i, (bx, w, L, a) in enumerate(FINGERS):
        ang = finger_ang(i, t); LL = finger_len(i, t)
        out.append(f"<rect x='{bx - w / 2}' y='{BASE_Y - LL:.1f}' width='{w}' height='{LL + 60:.1f}' rx='{w / 2}' "
                   f"transform='rotate({ang:.2f} {bx} {BASE_Y})' {extra}/>")
    th = 38 + 5 * math.sin(t * 1.7)
    out.append(f"<rect x='68' y='-270' width='64' height='175' rx='32' transform='rotate({th:.2f} 100 -110)' {extra}/>")
    out.append(f"<rect x='-125' y='-290' width='245' height='250' rx='80' {extra}/>")
    out.append(f"<rect x='-88' y='-90' width='170' height='300' rx='30' {extra}/>")
    return "".join(out)


def hand_y(t):
    return HY0 + lerp(420, 0, seg(t, 0, 1.6)) + 6 * math.sin(t * 1.4)


def knuckle(t):
    """Posición en pantalla del nudillo del dedo corazón."""
    return HX + 30 * HS, hand_y(t) + BASE_Y * HS


def hand(t):
    y0 = hand_y(t)
    sway = 2.5 * math.sin(t * 1.2)
    g = [f"<g transform='translate({HX},{y0:.1f}) rotate({sway:.2f}) scale({HS})'>"]
    g.append(f"<g fill='{INK}' stroke='{INK}' stroke-width='{LW * 2}' stroke-linejoin='round'>{hand_shapes(t)}</g>")
    g.append(f"<g fill='{SKIN}'>{hand_shapes(t)}</g>")
    g.append(f"<path d='M-120 -200 Q-130 -100 -86 -60 L-86 200 L-60 200 L-60 -60 Q-100 -110 -96 -200 Z' fill='{SKIN_D}' opacity='0.45'/>")
    pl = mix(SKIN_D, "#c97f5c", 0.3)
    g.append(f"<path d='M-110 -205 Q-20 -175 80 -228' fill='none' stroke='{pl}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M-112 -160 Q-10 -150 50 -120' fill='none' stroke='{pl}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M70 -170 Q10 -110 -10 -60' fill='none' stroke='{pl}' stroke-width='6' stroke-linecap='round'/>")
    for i, (bx, w, L, a) in enumerate(FINGERS):
        ang = finger_ang(i, t); LL = finger_len(i, t)
        tip = BASE_Y - LL
        f = [f"<g transform='rotate({ang:.2f} {bx} {BASE_Y})'>"]
        for frac in (0.36, 0.68):
            yy = tip + LL * frac
            f.append(f"<path d='M{bx - w * 0.32:.1f} {yy:.1f} Q{bx:.1f} {yy + 6:.1f} {bx + w * 0.32:.1f} {yy:.1f}' fill='none' "
                     f"stroke='{pl}' stroke-width='5' stroke-linecap='round'/>")
        # uña asomando por la punta (se ve la yema)
        f.append(f"<ellipse cx='{bx}' cy='{tip + 22:.1f}' rx='{w * 0.3:.1f}' ry='12' fill='#ffd9c0' opacity='0.8'/>")
        f.append("</g>")
        g.append("".join(f))
    # manga del jersey
    g.append(f"<rect x='-120' y='150' width='234' height='140' rx='26' fill='#4f7cff' stroke='{INK}' stroke-width='{LW}'/>")
    for k in range(6):
        xx = -96 + k * 38
        g.append(f"<line x1='{xx}' y1='162' x2='{xx}' y2='196' stroke='#355ad6' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<rect x='-128' y='196' width='250' height='200' rx='20' fill='#5b8cff' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("</g>")
    return "".join(g)


def eyes(cx, cy, t, wide, ph):
    blink = 0.12 if ((t + ph) % 2.9) < 0.12 and wide < 0.5 else 1.0
    r = 11 + 6 * wide
    s = []
    for dx in (-24, 24):
        s.append(f"<ellipse cx='{cx + dx:.1f}' cy='{cy:.1f}' rx='{r:.1f}' ry='{r * blink:.1f}' fill='{INK}'/>")
        if blink > 0.5:
            s.append(f"<circle cx='{cx + dx - r * 0.3:.1f}' cy='{cy - r * 0.35:.1f}' r='{r * 0.32:.1f}' fill='#fff'/>")
    # boca: sonrisa -> "o" de sorpresa
    if wide > 0.5:
        s.append(f"<ellipse cx='{cx:.1f}' cy='{cy + 26:.1f}' rx='9' ry='12' fill='#7a2a3a' stroke='{INK}' stroke-width='4'/>")
    else:
        s.append(f"<path d='M{cx - 12:.1f} {cy + 20:.1f} Q{cx:.1f} {cy + 30:.1f} {cx + 12:.1f} {cy + 20:.1f}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    s.append(f"<circle cx='{cx - 40:.1f}' cy='{cy + 18:.1f}' r='9' fill='#ff9aa8' opacity='0.7'/>"
             f"<circle cx='{cx + 40:.1f}' cy='{cy + 18:.1f}' r='9' fill='#ff9aa8' opacity='0.7'/>")
    return "".join(s)


def joint(t):
    """Interior de la lupa: el nudillo por dentro (coordenadas con origen en el centro de la lupa)."""
    pull = stretch(t)
    bub = seg(t, 7.4, 7.6)
    gap = 18 + 46 * pull + (14 * bub if t > 7.4 else 0)
    shake = 3 * math.sin(t * 60) * seg(t, 6.0, 7.3) * (1 - seg(t, 7.4, 7.5))
    wide = seg(t, 7.35, 7.5)
    s = []
    # fondo de radiografía
    s.append(f"<rect x='-260' y='-260' width='520' height='520' fill='url(#xray)'/>")
    for k in range(-240, 260, 60):
        s.append(f"<line x1='{k}' y1='-260' x2='{k}' y2='260' stroke='#4c7fd0' stroke-width='3' opacity='0.35'/>"
                 f"<line x1='-260' y1='{k}' x2='260' y2='{k}' stroke='#4c7fd0' stroke-width='3' opacity='0.35'/>")
    # piel y carne alrededor (silueta del dedo)
    s.append(f"<rect x='-150' y='-270' width='300' height='540' rx='40' fill='#ff9f8a' opacity='0.35'/>")
    # cápsula con líquido sinovial
    ry = 74 + gap / 2
    s.append(f"<ellipse cx='0' cy='0' rx='128' ry='{ry:.1f}' fill='#9ff0ff' stroke='#ff7d9c' stroke-width='14'/>")
    s.append(f"<ellipse cx='0' cy='0' rx='128' ry='{ry:.1f}' fill='none' stroke='{INK}' stroke-width='5'/>")
    for fx, fy, fr, ph in FLUID:
        xx = fx + 8 * math.sin(t * 1.6 + ph); yy = fy * (ry / 74) + 6 * math.cos(t * 1.3 + ph)
        s.append(f"<circle cx='{xx:.1f}' cy='{yy:.1f}' r='{fr:.1f}' fill='#e6fdff' opacity='0.8'/>")
    bone = "#fff4dc"; bone_s = "#e8d3a8"
    # hueso de abajo (metacarpiano): diáfisis + cabeza redonda con cartílago
    yb = gap / 2 + shake
    s.append(f"<rect x='-44' y='{yb + 60:.1f}' width='88' height='300' fill='{bone}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='0' cy='{yb + 64:.1f}' r='66' fill='{bone}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-39' y='{yb + 80:.1f}' width='78' height='60' fill='{bone}'/>")
    s.append(f"<path d='M-52 {yb + 26:.1f} A60 60 0 0 1 52 {yb + 26:.1f}' fill='none' stroke='#bfe9ff' stroke-width='12' stroke-linecap='round'/>")
    s.append(f"<path d='M-22 {yb + 150:.1f} L-22 {yb + 230:.1f}' stroke='{bone_s}' stroke-width='10' stroke-linecap='round'/>")
    s.append(eyes(0, yb + 70, t, wide, 0.0))
    # hueso de arriba (falange): base ancha y cóncava
    yt = -gap / 2 - shake
    d = (f"M-44 {yt - 320:.1f} L-44 {yt - 70:.1f} Q-80 {yt - 32:.1f} -74 {yt:.1f} "
         f"Q0 {yt - 34:.1f} 74 {yt:.1f} Q80 {yt - 32:.1f} 44 {yt - 70:.1f} L44 {yt - 320:.1f} Z")
    s.append(f"<path d='{d}' fill='{bone}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M-62 {yt - 6:.1f} Q0 {yt - 38:.1f} 62 {yt - 6:.1f}' fill='none' stroke='#bfe9ff' stroke-width='10' stroke-linecap='round'/>")
    s.append(f"<path d='M20 {yt - 140:.1f} L20 {yt - 230:.1f}' stroke='{bone_s}' stroke-width='10' stroke-linecap='round'/>")
    s.append(eyes(0, yt - 70, t, wide, 1.3))
    # flechas de tirón
    ar = seg(t, 5.2, 5.6) * (1 - seg(t, 7.4, 7.7))
    if ar > 0.01:
        for sx in (-185, 185):
            for sgn in (-1, 1):
                y1 = sgn * 40; y2 = sgn * (110 + 20 * pull)
                s.append(f"<g opacity='{ar:.2f}'><line x1='{sx}' y1='{y1}' x2='{sx}' y2='{y2:.1f}' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
                         f"<line x1='{sx}' y1='{y1}' x2='{sx}' y2='{y2:.1f}' stroke='#ffd23f' stroke-width='11' stroke-linecap='round'/>"
                         f"<path d='M{sx - 26} {y2 - sgn * 4:.1f} L{sx} {y2 + sgn * 30:.1f} L{sx + 26} {y2 - sgn * 4:.1f} Z' fill='#ffd23f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # la burbuja de gas
    if t > 7.4:
        k = clamp((t - 7.4) / 0.22)
        r = 34 * (1 + 0.25 * math.sin(math.pi * k)) * ease(k * 1.4) + 1.5 * math.sin(t * 9)
        for j in range(3):
            q = clamp((t - 7.4 - j * 0.12) / 0.7)
            if 0 < q < 1:
                s.append(f"<circle cx='0' cy='0' r='{lerp(30, 170, q):.1f}' fill='none' stroke='#ffffff' stroke-width='{lerp(12, 2, q):.1f}' opacity='{1 - q:.2f}'/>")
        s.append(f"<circle cx='0' cy='0' r='{r:.1f}' fill='#f2fdff' fill-opacity='0.92' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{-r * 0.35:.1f}' cy='{-r * 0.35:.1f}' r='{r * 0.25:.1f}' fill='#ffffff'/>"
                 f"<path d='M{r * 0.2:.1f} {r * 0.55:.1f} Q{r * 0.55:.1f} {r * 0.45:.1f} {r * 0.6:.1f} {r * 0.15:.1f}' fill='none' stroke='#7fd6ff' stroke-width='5' stroke-linecap='round'/>")
    return "".join(s)


def burst(cx, cy, r1, r2, n, rot, fill, op):
    pts = []
    for i in range(2 * n):
        a = math.radians(rot + i * 180 / n)
        r = r2 if i % 2 == 0 else r1
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return f"<polygon points='{' '.join(pts)}' fill='{fill}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' opacity='{op:.2f}'/>"


def plant(t):
    sw = 4 * math.sin(t * 1.3)
    s = [f"<g transform='translate(120,1600)'>"]
    s.append(f"<g transform='rotate({sw:.2f} 0 0)'>")
    for a, L in ((-38, 190), (-14, 240), (12, 230), (36, 180)):
        s.append(f"<g transform='rotate({a})'><path d='M0 0 Q-36 {-L * 0.5:.0f} 0 {-L} Q36 {-L * 0.5:.0f} 0 0 Z' fill='#4cc26a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M0 -10 L0 {-L + 20}' stroke='#2f9a4c' stroke-width='5' stroke-linecap='round'/></g>")
    s.append("</g>")
    s.append(f"<path d='M-80 -10 L80 -10 L62 150 L-62 150 Z' fill='#e2774a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<rect x='-92' y='-30' width='184' height='40' rx='10' fill='#f08a5d' stroke='{INK}' stroke-width='{LW}'/>")
    s.append("</g>")
    return "".join(s)


def frame(t):
    rev = seg(t, 7.4, 7.6)
    flash = clamp(1 - (t - 7.4) / 0.5) if t >= 7.4 else 0.0
    z = 1 + 0.2 * seg(t, 7.4, 8.3)
    wall1 = mix("#ffe9c9", "#fff2a8", rev * 0.6); wall2 = mix("#ffd6a6", "#ffcf6b", rev * 0.6)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall1}'/>"
            f"<stop offset='1' stop-color='{wall2}'/></linearGradient>"
            f"<radialGradient id='xray' cx='0.5' cy='0.5' r='0.6'><stop offset='0' stop-color='#2f6fd6'/>"
            f"<stop offset='1' stop-color='#14306e'/></radialGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95 * rev:.2f}'/>"
            f"<stop offset='0.5' stop-color='#ffe066' stop-opacity='{0.6 * rev:.2f}'/>"
            f"<stop offset='1' stop-color='#ffb020' stop-opacity='0'/></radialGradient>"
            f"<clipPath id='lens'><circle cx='0' cy='0' r='{LR}'/></clipPath>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    sc = []
    # papel pintado de lunares suaves
    for x, y, r, ph in DOTS:
        yy = (y + t * 6) % 1560
        sc.append(f"<circle cx='{x:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#ffffff' opacity='{0.35 + 0.1 * math.sin(t * 2 + ph):.2f}'/>")
    # zócalo de madera
    sc.append(f"<rect x='-20' y='1560' width='{W + 40}' height='400' fill='{mix('#c98a55', '#d99a55', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    sc.append(f"<rect x='-20' y='1545' width='{W + 40}' height='34' rx='8' fill='#a86a3d' stroke='{INK}' stroke-width='{LW}'/>")
    for xx in range(90, W, 180):
        sc.append(f"<line x1='{xx}' y1='1600' x2='{xx}' y2='1920' stroke='#a86a3d' stroke-width='7'/>")
    sc.append(plant(t))
    # halo y estallido de cómic de la revelación
    if rev > 0.01:
        sc.append(f"<circle cx='{LX}' cy='{LY}' r='{lerp(220, 620, rev):.0f}' fill='url(#halo)'/>")
        for k in range(14):
            a = math.radians(k * 360 / 14 + t * 25)
            r1, r2 = LR + 20, lerp(LR + 30, LR + 210, rev)
            sc.append(f"<line x1='{LX + r1 * math.cos(a):.0f}' y1='{LY + r1 * math.sin(a):.0f}' x2='{LX + r2 * math.cos(a):.0f}' "
                      f"y2='{LY + r2 * math.sin(a):.0f}' stroke='#ffb020' stroke-width='16' stroke-linecap='round' opacity='{0.7 * rev:.2f}'/>")
    # mano
    sc.append(hand(t))
    kx, ky = knuckle(t)
    # estallido en el nudillo
    if t > 7.38:
        q = seg(t, 7.38, 7.55)
        fade = 1 - seg(t, 8.6, 9.4)
        if fade > 0.02:
            sc.append(burst(kx, ky, 26 * q + 1, 70 * q + 2, 9, t * 40, '#ffe14d', fade))
    # aparición de la lupa
    la = seg(t, 2.2, 2.9)
    if la > 0.01:
        lr = LR * (1 + 0.12 * math.sin(math.pi * clamp((t - 2.2) / 0.7))) * ease(la * 1.3)
        # cono que une el nudillo con la lupa
        ang = math.atan2(LY - ky, LX - kx)
        px, py = -math.sin(ang), math.cos(ang)
        sc.append(f"<path d='M{kx + 30 * px:.1f} {ky + 30 * py:.1f} L{LX + lr * px:.1f} {LY + lr * py:.1f} "
                  f"L{LX - lr * px:.1f} {LY - lr * py:.1f} L{kx - 30 * px:.1f} {ky - 30 * py:.1f} Z' fill='#dff4ff' opacity='{0.32 * la:.2f}'/>")
        sc.append(f"<circle cx='{kx:.1f}' cy='{ky:.1f}' r='34' fill='none' stroke='#2f6fd6' stroke-width='8' stroke-dasharray='14 9' "
                  f"transform='rotate({t * 60:.1f} {kx:.1f} {ky:.1f})' opacity='{la:.2f}'/>")
        bob = 5 * math.sin(t * 1.8)
        sc.append(f"<g transform='translate({LX},{LY + bob:.1f}) scale({lr / LR:.4f})'>")
        # mango de la lupa
        sc.append(f"<g transform='rotate(40)'><rect x='-26' y='{LR + 4}' width='52' height='150' rx='22' fill='#ff6b6b' stroke='{INK}' stroke-width='{LW}'/>"
                  f"<rect x='-30' y='{LR - 10}' width='60' height='34' rx='10' fill='#c9d3de' stroke='{INK}' stroke-width='{LW}'/></g>")
        sc.append(f"<g clip-path='url(#lens)'>{joint(t)}</g>")
        # brillo del cristal y aro
        gl = (t * 0.35) % 1.0
        sc.append(f"<path d='M{-LR * 0.75:.1f} {-LR * 0.2:.1f} A{LR * 0.78:.1f} {LR * 0.78:.1f} 0 0 1 {-LR * 0.2:.1f} {-LR * 0.75:.1f}' fill='none' "
                  f"stroke='#ffffff' stroke-width='14' stroke-linecap='round' opacity='{0.35 + 0.25 * math.sin(gl * 6.28):.2f}'/>")
        sc.append(f"<circle cx='0' cy='0' r='{LR}' fill='none' stroke='{INK}' stroke-width='34'/>"
                  f"<circle cx='0' cy='0' r='{LR}' fill='none' stroke='#ffd23f' stroke-width='18'/>")
        sc.append("</g>")
    # motas de polvo flotando
    for x, y, r, sp, ph in MOTES:
        yy = 1000 + (y - t * sp) % 900
        sc.append(f"<circle cx='{x + 15 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#ffffff' opacity='0.6'/>")
    s.append(zoom(LX - 20, LY + 40, z, "".join(sc)))
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.55 * flash:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
