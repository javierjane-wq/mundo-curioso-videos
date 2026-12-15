"""2026-12-15-c2 · Física y química: el géiser de caramelos de menta en un refresco sin azúcar no es
una reacción química sino física. La superficie del caramelo, que parece lisa, es rugosa y está llena
de huequitos diminutos donde el gas (CO2) disuelto en el refresco forma burbujas de golpe; además su
recubrimiento baja la tensión superficial, el gas escapa de repente y sale un chorro de espuma que puede
subir hasta unos 9 m (30 pies) (Coffey, «Diet Coke and Mentos: What is really behind this physical
reaction?», American Journal of Physics 76, 551, 2008; ScienceDaily 13-06-2008).

En un picnic con cielo azul, un tubo de caramelos entra desde la derecha en el fotograma 0 y deja caer
tres caramelos blancos dentro de una botella de refresco con cara (ojos que parpadean). Los caramelos
se hunden; una lupa muestra la superficie rugosa del caramelo, con huequitos. De cada huequito empiezan
a brotar burbujas, la espuma sube por el cuello, la botella tiembla… y en la REVELACION sale disparado
un enorme géiser de espuma con destello y zoom de cámara.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.0    # sale el géiser: golpe musical
MUSICA = 2

BX, BY = 640, 1790          # centro de la base de la botella
BOCA = BY - 540             # y de la boca (1250)
LUPA = (235, 1265, 160)     # centro y radio de la lupa

rng = np.random.default_rng(1215)
FIZZ = [(rng.uniform(-115, 115), rng.uniform(0, 1), rng.uniform(3, 7), rng.uniform(60, 140)) for _ in range(34)]
DROPS = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(9, 17), rng.uniform(0, 1)) for _ in range(30)]
FLORES = [(rng.uniform(20, 1060), rng.uniform(1600, 1700), rng.choice(["#ffd23f", "#ff8fb8", "#ffffff"])) for _ in range(14)]
PITS = [(-120, 18), (-62, 6), (-8, 22), (48, 4), (102, 20), (150, 10)]

BOTELLA = ("M -140 -22 Q -140 0 -118 0 L 118 0 Q 140 0 140 -22 L 140 -330 "
           "C 140 -405 50 -440 42 -478 L 42 -540 L -42 -540 L -42 -478 C -50 -440 -140 -405 -140 -330 Z")
CARAMELOS = [(-48, -34, 1.05), (12, -30, 1.40), (60, -62, 1.75)]   # posición final (x, y) y segundo en que cae


def nube(x, y, s, col):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s})'>"
            f"<path d='M-120 30 Q-125 -20 -70 -18 Q-55 -70 5 -55 Q45 -95 90 -45 Q140 -45 130 30 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def arbol(x, y, s, t):
    sw = 3 * math.sin(t * 1.3 + x)
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<rect x='-16' y='-10' width='32' height='120' rx='8' fill='#8a5a34' stroke='{INK}' stroke-width='7'/>"
            f"<g transform='rotate({sw:.1f},0,0)'>"
            f"<circle cx='-55' cy='-40' r='70' fill='#3fa34d' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='55' cy='-45' r='66' fill='#3fa34d' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='0' cy='-95' r='78' fill='#4cb85a' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='-25' cy='-115' r='18' fill='#7fd68a'/></g></g>")


def caramelo(x, y, rot, tinte=0.0, esc=1.0):
    c = mix("#ffffff", "#a8724a", tinte); b = mix("#e6e2da", "#8a5a3a", tinte)
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({esc})'>"
            f"<ellipse rx='30' ry='15' fill='{b}' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cy='-4' rx='26' ry='9' fill='{c}'/></g>")


def pos_caramelo(t, i):
    """Posición del caramelo i (coordenadas de la botella) o None si aún no ha caído."""
    fx, fy, t0 = CARAMELOS[i]
    if t < t0:
        return None
    d = t - t0
    sx = lerp(-10, fx, seg(d, 0.3, 1.4))
    if d < 0.28:                       # cae por el aire hasta la boca y el líquido
        y = lerp(-640, -430, (d / 0.28) ** 2)
    else:                              # se hunde más despacio
        y = lerp(-430, fy, ease((d - 0.28) / 1.1))
    return sx, y, (d * 260) % 360 if d < 1.4 else 12 * (i - 1)


def botella(t):
    shake = seg(t, 5.4, 6.9) * (1 - seg(t, 7.0, 7.6))
    jx = shake * 5 * math.sin(t * 61) + 1.5 * math.sin(t * 2)
    squash = 1 + 0.06 * math.sin(math.pi * seg(t, 7.0, 7.35)) - 0.02 * shake * math.sin(t * 40)
    g = [f"<g transform='translate({BX + jx:.1f},{BY}) scale({2 - squash:.3f},{squash:.3f})'>"]
    # sombra
    g.append("<ellipse cx='0' cy='4' rx='175' ry='24' fill='#000' opacity='0.22'/>")
    g.append(f"<path d='{BOTELLA}' fill='#e6f6ff' opacity='0.55'/>")
    # líquido y espuma
    nivel = -430
    espuma = lerp(0, 112, seg(t, 5.5, 6.95)) if t < 7.0 else lerp(112, 40, seg(t, 7.0, 9.0))
    g.append("<g clip-path='url(#cBot)'>")
    g.append(f"<rect x='-150' y='{nivel}' width='300' height='440' fill='#4a2210' opacity='0.92'/>")
    g.append(f"<rect x='-150' y='{nivel}' width='60' height='440' fill='#6e3a1c' opacity='0.6'/>")
    # burbujas del refresco (siempre) y chorros de burbujas de los caramelos (cada vez más)
    for bx, ph, br, sp in FIZZ:
        yy = -((t * sp + ph * 430) % 430)
        g.append(f"<circle cx='{bx:.0f}' cy='{yy:.0f}' r='{br:.1f}' fill='#ffffff' opacity='0.35'/>")
    fuerza = seg(t, 3.0, 6.8)
    if fuerza > 0:
        for i in range(3):
            p = pos_caramelo(t, i)
            if p is None:
                continue
            n = int(4 + 14 * fuerza)
            for k in range(n):
                fase = (t * (1.2 + 2.5 * fuerza) + k / n) % 1
                yy = p[1] - 20 - fase * 420
                xx = p[0] + 16 * math.sin(k * 2.3 + t * 5) * fase
                r = 3 + 7 * fuerza * (0.5 + 0.5 * math.sin(k * 1.7))
                if yy > nivel:
                    g.append(f"<circle cx='{xx:.1f}' cy='{yy:.1f}' r='{r:.1f}' fill='#fff7e6' stroke='{INK}' stroke-width='2.5' opacity='0.9'/>")
    if espuma > 0:
        top = nivel - espuma
        g.append(f"<path d='M-150 {nivel + 25} L-150 {top:.0f} " +
                 " ".join(f"Q{x - 15:.0f} {top - 16 - 6 * math.sin(t * 9 + x):.0f} {x:.0f} {top:.0f}" for x in range(-120, 181, 30)) +
                 f" L150 {nivel + 25} Z' fill='#f3e2c4'/>")
    g.append("</g>")
    # caramelos dentro (detrás de la etiqueta)
    for i in range(3):
        p = pos_caramelo(t, i)
        if p is not None and p[1] > -560:
            tinte = 0.3 if p[1] > -430 else 0.0
            g.append(caramelo(p[0], p[1], p[2], tinte))
    # etiqueta con cara
    g.append(f"<rect x='-140' y='-300' width='280' height='132' fill='#22b3a6' stroke='{INK}' stroke-width='7'/>")
    g.append("<rect x='-140' y='-300' width='280' height='16' fill='#ffd23f'/>")
    g.append("<rect x='-140' y='-184' width='280' height='16' fill='#ffd23f'/>")
    g.append(f"<line x1='-140' y1='-300' x2='140' y2='-300' stroke='{INK}' stroke-width='7'/>"
             f"<line x1='-140' y1='-168' x2='140' y2='-168' stroke='{INK}' stroke-width='7'/>")
    # ojos: miran los caramelos, la lupa y luego se abren mucho
    abre = 1 + 0.35 * seg(t, 6.95, 7.2)
    blink = 0.12 if ((t + 1.2) % 2.8) < 0.13 and t < 6.8 else 1.0
    lx = lerp(0, -9, seg(t, 2.6, 3.2)) * (1 - seg(t, 6.6, 7.0))
    ly = lerp(-4, 8, seg(t, 1.0, 1.6)) * (1 - seg(t, 6.6, 7.0)) - 8 * seg(t, 7.0, 7.3)
    for ex in (-46, 46):
        g.append(f"<g transform='translate({ex},-246) scale({abre:.3f},{abre * blink:.3f})'>"
                 f"<ellipse rx='27' ry='30' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{lx:.1f}' cy='{ly:.1f}' r='13' fill='{INK}'/>"
                 f"<circle cx='{lx - 5:.1f}' cy='{ly - 6:.1f}' r='5' fill='#fff'/></g>")
    # boca: sonrisa -> nerviosa -> ¡O!
    if t < 5.4:
        g.append(f"<path d='M-20 -204 Q0 -190 20 -204' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    elif t < 7.0:
        g.append(f"<path d='M-24 -200 Q-12 {-208 - 4 * math.sin(t * 30):.0f} 0 -200 Q12 {-192 + 4 * math.sin(t * 30):.0f} 24 -200' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='0' cy='-198' rx='14' ry='{lerp(4, 16, seg(t, 7.0, 7.2)):.1f}' fill='#7a1f2a' stroke='{INK}' stroke-width='6'/>")
    # brillos y contorno
    g.append("<path d='M-112 -60 L-112 -150' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.7'/>")
    g.append("<path d='M-112 -330 C-112 -380 -60 -410 -40 -440' fill='none' stroke='#fff' stroke-width='12' stroke-linecap='round' opacity='0.7'/>")
    g.append(f"<path d='{BOTELLA}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-50' y='-520' width='100' height='16' rx='6' fill='#e6f6ff' stroke='{INK}' stroke-width='6'/>")
    # espuma que rebosa justo antes del géiser
    rb = seg(t, 6.55, 7.0)
    if rb > 0 and t < 7.05:
        for k, dx in enumerate((-38, 34)):
            largo = 30 + 120 * rb
            g.append(f"<path d='M{dx - 12} -540 L{dx - 12} {-540 + largo:.0f} Q{dx} {-525 + largo:.0f} {dx + 12} {-540 + largo:.0f} L{dx + 12} -540 Z' "
                     f"fill='#f3e2c4' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def tubo(t):
    """Tubo de caramelos (papel azul liso) que entra, se inclina, suelta los caramelos y se va."""
    if t > 3.6:
        return ""
    x = lerp(960, 760, seg(t, 0, 0.9)) + lerp(0, 520, seg(t, 2.4, 3.5))
    y = 1110 - lerp(0, 220, seg(t, 2.4, 3.5)) + 4 * math.sin(t * 6)
    rot = -lerp(0, 32, seg(t, 0.6, 1.0)) + lerp(0, 25, seg(t, 2.2, 2.8)) + 3 * math.sin(t * 9) * seg(t, 1.0, 2.0)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f})'>"]
    g.append(f"<rect x='-20' y='-40' width='250' height='80' rx='14' fill='#3d7fd9' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("<rect x='-20' y='-14' width='250' height='28' fill='#ffffff' opacity='0.9'/>")
    g.append(f"<rect x='200' y='-40' width='30' height='80' rx='8' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='-20' cy='0' rx='16' ry='40' fill='#f5f1e8' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<line x1='-20' y1='-40' x2='230' y2='-40' stroke='{INK}' stroke-width='{LW}'/>"
             f"<line x1='-20' y1='40' x2='230' y2='40' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("</g>")
    # caramelos cayendo por el aire (de la punta del tubo a la boca)
    for i in range(3):
        _, _, t0 = CARAMELOS[i]
        d = t - (t0 - 0.35)
        if 0 <= d < 0.35:
            yy = lerp(1135, BOCA - 90, (d / 0.35) ** 2)
            xx = lerp(756, BX - 10, d / 0.35)
            g.append(caramelo(xx, yy, d * 500))
    return "".join(g)


def lupa(t):
    s = rebote(t, 2.5, 0.5) * (1 - seg(t, 6.95, 7.35))
    if s <= 0.01:
        return ""
    cx, cy, r = LUPA
    g = []
    # cono que une la lupa con los caramelos del fondo de la botella
    g.append(f"<path d='M{cx + r * 0.55:.0f} {cy + r * 0.8:.0f} L{BX - 70} {BY - 50} L{BX - 70} {BY - 20} L{cx + r * 0.2:.0f} {cy + r * 0.98:.0f} Z' "
             f"fill='#ffffff' opacity='{0.35 * s:.2f}'/>")
    g.append(f"<g transform='translate({cx},{cy}) scale({s:.3f})'>")
    g.append("<g clip-path='url(#cLupa)'>")
    g.append(f"<rect x='-{r}' y='-{r}' width='{2 * r}' height='{2 * r}' fill='#4a2210'/>")
    # superficie rugosa del caramelo, de cerca
    borde = "M-170 200 L-170 40 " + " ".join(
        f"Q{px - 24} {py - 26 + 8 * math.sin(px):.0f} {px - 10} {py - 4} Q{px} {py + 20} {px + 10} {py - 4}" for px, py in PITS) + " L170 30 L170 200 Z"
    g.append(f"<path d='{borde}' fill='#f8f4ea' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for px, py in PITS:
        g.append(f"<ellipse cx='{px}' cy='{py + 10}' rx='13' ry='9' fill='#7a5a3c' stroke='{INK}' stroke-width='3'/>")
    for k, (qx, qy) in enumerate([(-130, 90), (-70, 120), (10, 80), (70, 130), (130, 95), (-20, 160)]):
        g.append(f"<circle cx='{qx}' cy='{qy}' r='{6 + k % 3 * 2}' fill='#e4dccb'/>")
    # burbujas que nacen en cada huequito
    fuerza = seg(t, 4.6, 6.6)
    for j, (px, py) in enumerate(PITS):
        ritmo = 0.9 + 1.6 * fuerza
        for m in range(3):
            fase = (t * ritmo + j * 0.37 + m / 3) % 1
            if t < 4.4 and m > 0:
                continue
            crece = min(1, fase * 3)
            rr = (5 + 13 * fuerza) * crece + 3
            yy = py - 4 - rr - max(0, fase - 0.33) * 300
            g.append(f"<circle cx='{px + 4 * math.sin(fase * 9 + j):.1f}' cy='{yy:.1f}' r='{rr:.1f}' fill='#fff7e6' stroke='{INK}' stroke-width='4' opacity='0.95'/>"
                     f"<circle cx='{px - rr * 0.3:.1f}' cy='{yy - rr * 0.3:.1f}' r='{rr * 0.25:.1f}' fill='#fff'/>")
    g.append("</g>")
    g.append(f"<circle r='{r}' fill='none' stroke='{INK}' stroke-width='14'/>")
    g.append(f"<circle r='{r - 9}' fill='none' stroke='#ffffff' stroke-width='5' opacity='0.8'/>")
    g.append(f"<path d='M{-r * 0.62:.0f} {-r * 0.35:.0f} A{r * 0.75:.0f} {r * 0.75:.0f} 0 0 1 {-r * 0.2:.0f} {-r * 0.7:.0f}' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.7'/>")
    g.append("</g>")
    return "".join(g)


def geiser(t):
    if t < 7.0:
        return ""
    d = t - 7.0
    alto = lerp(0, 1, ease(d / 0.3))
    top = lerp(BOCA, 1075, alto) + 14 * math.sin(t * 11) * alto
    pts = []
    hw0, hw1 = 44, 118
    # columna (borde ondulado) y penacho de espuma: primero contornos, luego relleno
    cuerpo = (f"M{BX - hw0} {BOCA + 6} C{BX - hw0 - 6} {lerp(BOCA, top, 0.4):.0f} {BX - hw1 + 10 * math.sin(t * 13):.0f} {lerp(BOCA, top, 0.7):.0f} {BX - hw1} {top + 40:.0f} "
              f"L{BX + hw1} {top + 40:.0f} C{BX + hw1 + 10 * math.sin(t * 12):.0f} {lerp(BOCA, top, 0.7):.0f} {BX + hw0 + 6} {lerp(BOCA, top, 0.4):.0f} {BX + hw0} {BOCA + 6} Z")
    blobs = []
    for k in range(9):
        a = k / 9 * 2 * math.pi
        rr = (60 + 14 * math.sin(t * 7 + k * 1.9)) * alto
        bx = BX + math.cos(a) * 125 * alto
        by = top + 20 + math.sin(a) * 45 * alto
        blobs.append((bx, by, rr))
    blobs.append((BX, top - 5, 78 * alto))
    g = [f"<path d='{cuerpo}' fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}' stroke-linejoin='round'/>"]
    g += [f"<circle cx='{bx:.1f}' cy='{by:.1f}' r='{rr + LW:.1f}' fill='{INK}'/>" for bx, by, rr in blobs]
    g.append(f"<path d='{cuerpo}' fill='#f6ead2'/>")
    g += [f"<circle cx='{bx:.1f}' cy='{by:.1f}' r='{rr:.1f}' fill='#f6ead2'/>" for bx, by, rr in blobs]
    # vetas de refresco y burbujas en la columna
    for k in range(3):
        xo = (k - 1) * 30
        g.append(f"<path d='M{BX + xo} {BOCA:.0f} Q{BX + xo + 18 * math.sin(t * 10 + k):.0f} {lerp(BOCA, top, 0.5):.0f} {BX + xo * 1.8:.0f} {top + 50:.0f}' "
                 f"fill='none' stroke='#c08a55' stroke-width='9' stroke-linecap='round' opacity='0.75'/>")
    for k in range(8):
        fy = (t * 2.2 + k / 8) % 1
        yy = lerp(BOCA - 10, top + 40, fy)
        g.append(f"<circle cx='{BX + 30 * math.sin(k * 2.1 + t * 4):.0f}' cy='{yy:.0f}' r='{6 + k % 3 * 3}' fill='#ffffff' opacity='0.85'/>")
    # gotas que salen despedidas y caen
    for ax, ph, rr, lado in DROPS:
        fase = (d * 0.9 + ph) % 1
        if d < 0.25:
            continue
        vx = ax * 420; vy = -lerp(250, 650, lado)
        tt = fase * 1.6
        x = BX + vx * tt
        y = top + 30 + vy * tt + 0.5 * 1300 * tt * tt
        if 960 < y < 1860:
            col = "#f6ead2" if ph > 0.4 else "#8a4b22"
            g.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{rr * alto:.1f}' fill='{col}' stroke='{INK}' stroke-width='4'/>")
    return "".join(g)


def charco(t):
    k = seg(t, 7.3, 9.6)
    if k <= 0:
        return ""
    rx = lerp(150, 330, k); ry = lerp(26, 60, k)
    return (f"<ellipse cx='{BX}' cy='{BY + 8}' rx='{rx:.0f}' ry='{ry:.0f}' fill='#f3e2c4' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='{BX - rx * 0.4:.0f}' cy='{BY + 2}' rx='{rx * 0.25:.0f}' ry='{ry * 0.3:.0f}' fill='#fffaf0'/>")


def frame(t):
    rev = seg(t, 7.0, 7.4)
    top = mix("#5fb8ee", "#7cd0ff", rev); low = mix("#cdeeff", "#f2fbff", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<clipPath id='cBot'><path d='{BOTELLA}'/></clipPath>"
            f"<clipPath id='cLupa'><circle r='{LUPA[2]}'/></clipPath>"
            "<clipPath id='cMantel'><path d='M150 1690 L930 1690 L1080 1920 L0 1920 Z'/></clipPath>"
            "<radialGradient id='flash'><stop offset='0' stop-color='#ffffff' stop-opacity='0.95'/>"
            "<stop offset='0.4' stop-color='#fff6c8' stop-opacity='0.6'/><stop offset='1' stop-color='#fff6c8' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.11 * seg(t, 7.0, 7.7) + 0.02 * seg(t, 0, 7.0)
    c = []
    # nubes lentas arriba
    for i, (cx, cy, sc, sp) in enumerate([(160, 620, 1.1, 9), (820, 860, 1.3, 6), (520, 330, 0.9, 12)]):
        x = (cx + t * sp + 200) % 1400 - 200
        c.append(nube(x, cy, sc, "#ffffff"))
    # colinas y árboles lejanos
    c.append(f"<path d='M0 1380 Q260 1290 520 1360 T1080 1330 L1080 1920 L0 1920 Z' fill='#9ad86e' stroke='{INK}' stroke-width='{LW}'/>")
    c.append(arbol(110, 1330, 0.85, t))
    c.append(arbol(985, 1300, 0.75, t))
    c.append(f"<path d='M0 1520 Q300 1450 620 1500 T1080 1480 L1080 1920 L0 1920 Z' fill='#6cc24a' stroke='{INK}' stroke-width='{LW}'/>")
    # hierba y flores que se mecen
    for k in range(26):
        gx = 20 + k * 42; gy = 1560 + (k % 3) * 40
        sw = 8 * math.sin(t * 2.4 + k)
        c.append(f"<path d='M{gx} {gy + 30} Q{gx + sw / 2:.1f} {gy + 10} {gx + sw:.1f} {gy - 12}' fill='none' stroke='#3f9a3a' stroke-width='6' stroke-linecap='round'/>")
    for fx, fy, col in FLORES:
        sw = 6 * math.sin(t * 2 + fx)
        c.append(f"<g transform='translate({fx + sw:.0f},{fy:.0f})'>" + "".join(
            f"<circle cx='{11 * math.cos(a):.1f}' cy='{11 * math.sin(a):.1f}' r='8' fill='{col}' stroke='{INK}' stroke-width='3'/>" for a in np.linspace(0, 2 * math.pi, 5, endpoint=False))
            + f"<circle r='7' fill='#ff9f1c' stroke='{INK}' stroke-width='3'/></g>")
    # mantel de picnic
    c.append("<path d='M150 1690 L930 1690 L1080 1920 L0 1920 Z' fill='#e94b4b'/>")
    c.append("<g clip-path='url(#cMantel)'>")
    for k in range(-1, 11):
        x0 = 150 + k * 78; x1 = 0 + k * 108
        c.append(f"<path d='M{x0} 1690 L{x0 + 39} 1690 L{x1 + 54} 1920 L{x1} 1920 Z' fill='#ffffff' opacity='0.55'/>")
    for y0, y1 in ((1690, 1722), (1765, 1805), (1855, 1900)):
        c.append(f"<rect x='0' y='{y0}' width='1080' height='{y1 - y0}' fill='#ffffff' opacity='0.45'/>")
    c.append("</g>")
    c.append(f"<path d='M150 1690 L930 1690 L1080 1920 L0 1920 Z' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # tapón tirado en el mantel
    c.append(f"<g transform='translate(860,1805) rotate(-12)'><rect x='-36' y='-26' width='72' height='44' rx='10' fill='#ff5a5f' stroke='{INK}' stroke-width='7'/>"
             + "".join(f"<line x1='{x}' y1='-20' x2='{x}' y2='12' stroke='#c23a3f' stroke-width='5'/>" for x in (-20, -6, 8, 22)) + "</g>")
    c.append(charco(t))
    c.append(botella(t))
    c.append(geiser(t))
    # destello en la revelación
    fl = math.sin(math.pi * seg(t, 6.95, 7.6))
    if fl > 0.01:
        c.append(f"<circle cx='{BX}' cy='{BOCA}' r='{lerp(120, 520, seg(t, 6.95, 7.6)):.0f}' fill='url(#flash)' opacity='{fl:.2f}'/>")
    c.append(tubo(t))
    c.append(lupa(t))
    s.append(f"<g transform='translate(540,1380) scale({z:.4f}) translate(-540,-1380)'>" + "".join(c) + "</g>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
