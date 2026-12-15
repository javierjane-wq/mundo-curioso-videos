"""Secuoya gigante: su corteza, de hasta 46 cm de grosor, fibrosa y esponjosa, la aísla del calor del fuego.

Fuente: NPS Sequoia & Kings Canyon «Giant Sequoias» («up to 18 inches (46 cm) thick and extremely fibrous,
sequoia bark not only resists burning but also insulates the tree against fire's heat»).

Composición: tronco gigante rojo-anaranjado con cara (ojos que parpadean) y base ensanchada en la mitad de
abajo; arriba el tronco se pierde en la bruma/humo (fondo tranquilo para logo y textos).
0-2,4 la cámara baja hasta la secuoya, que abre los ojos; 2,4-4,8 llega el incendio por el suelo y huyen
los pájaros; 4,8-7 las llamas lamen el tronco y ella sigue tranquila; 7,0 REVELACION: zoom y aparece el
corte del tronco con el grueso anillo de corteza que brilla como un escudo.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.0    # aparece el corte del tronco con la corteza: golpe musical
MUSICA = 8

rng = np.random.default_rng(15)
EMBERS = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(4, 9), rng.uniform(60, 160), rng.uniform(0, 6.28))
          for _ in range(55)]
FLAMES = [(x, rng.uniform(0.7, 1.25), rng.uniform(0, 6.28)) for x in np.linspace(-20, 1100, 15)]
FIBERS = [(rng.uniform(-1, 1), rng.uniform(0, 6.28), rng.uniform(0.6, 1.0)) for _ in range(16)]
CHAR = [(-0.55, 1700, 60, 90), (0.6, 1660, 50, 110), (-0.2, 1790, 70, 40), (0.3, 1560, 30, 60)]
FERNS = [(70, 1880, 1.1), (1000, 1870, 1.2), (250, 1920, 0.9), (860, 1930, 0.9)]


def trunk_x(y):
    """Media anchura del tronco a la altura y (base ensanchada)."""
    base = clamp((y - 1350) / 550)
    return 235 + 175 * base ** 2.2 + 20 * (1 - clamp(y / 1350))


def flame(x, y, h, w, ph, t):
    """Llama de tres capas (rojo, naranja, amarillo) que parpadea."""
    if h < 4:
        return ""
    fl = 1 + 0.12 * math.sin(t * 13 + ph) + 0.06 * math.sin(t * 29 + ph * 2)
    h *= fl
    sway = 0.18 * w * math.sin(t * 7 + ph)
    out = []
    for k, col in ((1.0, "#e8452c"), (0.68, "#ff9a2e"), (0.38, "#ffe066")):
        hh, ww = h * k, w * k
        out.append(f"<path d='M{x - ww:.1f} {y:.1f} Q{x - ww * 1.05:.1f} {y - hh * 0.55:.1f} {x + sway:.1f} {y - hh:.1f} "
                   f"Q{x + ww * 1.05:.1f} {y - hh * 0.55:.1f} {x + ww:.1f} {y:.1f} Z' fill='{col}' "
                   f"stroke='{INK if k == 1.0 else 'none'}' stroke-width='6' stroke-linejoin='round'/>")
    return "".join(out)


def tree(t, fire):
    g = []
    # tronco: contorno de arriba (fuera de cuadro) a la base
    ys = list(range(-420, 1921, 40))
    left = " L".join(f"{540 - trunk_x(y):.1f} {y}" for y in ys)
    right = " L".join(f"{540 + trunk_x(y):.1f} {y}" for y in reversed(ys))
    g.append(f"<path d='M{left} L{right} Z' fill='#c4552d' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # luz lateral
    g.append(f"<path d='M{left} L{' L'.join(f'{540 - trunk_x(y) + 90:.1f} {y}' for y in reversed(ys))} Z' fill='#d9733f' opacity='0.8'/>")
    # surcos fibrosos verticales
    for u, ph, a in FIBERS:
        pts = []
        for y in range(-420, 1921, 60):
            xx = 540 + u * (trunk_x(y) - 40) + 10 * math.sin(y / 90 + ph)
            pts.append(f"{xx:.1f} {y}")
        g.append(f"<path d='M{' L'.join(pts)}' fill='none' stroke='#8a3419' stroke-width='{7 * a:.1f}' stroke-linecap='round' opacity='0.85'/>")
    # manchas negras de incendios antiguos (se oscurecen un poco con el fuego)
    for u, cy, rx, ry in CHAR:
        cx = 540 + u * trunk_x(cy)
        g.append(f"<ellipse cx='{cx:.1f}' cy='{cy}' rx='{rx}' ry='{ry}' fill='#3a2018' opacity='{0.55 + 0.3 * fire:.2f}'/>")
    # cara
    blink = 0.12 if (t % 2.9) < 0.13 or abs(t - 1.0) < 0.06 else 1.0
    wake = seg(t, 0.2, 1.0)
    blink = min(blink, lerp(0.12, 1.0, wake))
    look = 18 * seg(t, 2.6, 3.2) * (1 - seg(t, 5.2, 5.8))  # mira al fuego (izquierda) y vuelve
    look_x = -look
    for ex in (440, 640):
        g.append(f"<ellipse cx='{ex}' cy='1180' rx='50' ry='{58 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='7'/>")
        if blink > 0.3:
            g.append(f"<g transform='translate({ex + look_x:.1f},{1190 - 4 * seg(t, 7.0, 7.4):.1f})'><circle r='{26 * blink:.1f}' fill='{INK}'/>"
                     f"<circle cx='-9' cy='-10' r='9' fill='#fff'/></g>")
    # cejas: suben con la revelación (orgullosa)
    br = 10 * seg(t, 7.0, 7.4)
    worry = 8 * seg(t, 2.6, 3.2) * (1 - seg(t, 5.0, 5.6))
    g.append(f"<path d='M392 {1108 - br - worry:.1f} Q440 {1088 - br - worry:.1f} 488 {1108 - br + worry:.1f}' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<path d='M592 {1108 - br + worry:.1f} Q640 {1088 - br - worry:.1f} 688 {1108 - br - worry:.1f}' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    # boca: sonrisa; con el fuego cerca, boquita en «o» un momento; después sonrisa grande
    o = seg(t, 2.6, 3.0) * (1 - seg(t, 4.5, 4.8))
    smile = 18 + 22 * seg(t, 5.0, 5.6) + 14 * seg(t, 7.0, 7.4)
    if o > 0.5:
        g.append(f"<ellipse cx='540' cy='1268' rx='22' ry='28' fill='#5a1e12' stroke='{INK}' stroke-width='7'/>")
    else:
        g.append(f"<path d='M478 1254 Q540 {1254 + smile * 1.6:.1f} 602 1254 Z' fill='#5a1e12' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # mofletes
    for cx in (395, 685):
        g.append(f"<ellipse cx='{cx}' cy='1250' rx='34' ry='18' fill='#ff8a7a' opacity='0.6'/>")
    return "".join(g)


def corte(t):
    """Corte del tronco: anillo grueso de corteza fibrosa que brilla y madera clara con anillos."""
    k = rebote(t, REVELACION, 0.6)
    if k <= 0:
        return ""
    cx, cy, R, r = 540, 1580, 290, 175
    glow = seg(t, 7.1, 7.9)
    g = [f"<g transform='translate({cx},{cy}) scale({k:.4f})'>"]
    # halo de protección
    g.append(f"<circle r='{R + 70 + 12 * math.sin(t * 6):.1f}' fill='url(#shield)' opacity='{glow:.2f}'/>")
    g.append(f"<circle r='{R}' fill='#b9471f' stroke='{INK}' stroke-width='12'/>")
    # fibras radiales de la corteza
    for i in range(54):
        a = i * 2 * math.pi / 54 + 0.03 * math.sin(i * 7)
        r1, r2 = r + 8, R - 10
        w = 3 * math.sin(i * 1.7)
        g.append(f"<path d='M{r1 * math.cos(a):.1f} {r1 * math.sin(a):.1f} Q{(r1 + r2) / 2 * math.cos(a + 0.04) + w:.1f} "
                 f"{(r1 + r2) / 2 * math.sin(a + 0.04):.1f} {r2 * math.cos(a):.1f} {r2 * math.sin(a):.1f}' "
                 f"stroke='#7c2a12' stroke-width='5' fill='none' stroke-linecap='round'/>")
    # borde exterior caliente (por fuera la corteza se calienta)
    g.append(f"<circle r='{R - 6}' fill='none' stroke='{mix('#b9471f', '#ffcf4a', glow)}' stroke-width='14' opacity='0.9'/>")
    # madera viva por dentro: fresca
    g.append(f"<circle r='{r}' fill='#f6d9a3' stroke='{INK}' stroke-width='9'/>")
    for rr in range(30, r, 24):
        g.append(f"<circle r='{rr}' fill='none' stroke='#d7a565' stroke-width='5'/>")
    g.append("<circle r='22' fill='#c98a4a'/>")
    g.append(f"<circle r='{r - 6}' fill='url(#cool)' opacity='{0.75 * glow:.2f}'/>")
    # barra de medida sobre el grosor de la corteza (sin texto)
    m = seg(t, 7.4, 7.9)
    if m > 0:
        a = -0.75
        x1, y1 = (r + 4) * math.cos(a), (r + 4) * math.sin(a)
        x2, y2 = lerp(r + 4, R - 4, m) * math.cos(a), lerp(r + 4, R - 4, m) * math.sin(a)
        g.append(f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>")
        g.append(f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='#ffe066' stroke-width='11' stroke-linecap='round'/>")
        for (px, py) in ((x1, y1), (x2, y2)):
            g.append(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='15' fill='#ffe066' stroke='{INK}' stroke-width='6'/>")
    # destellos
    for i in range(6):
        a = i * math.pi / 3 + t * 0.8
        rr = R + 40 + 10 * math.sin(t * 5 + i)
        s = 14 * glow * (0.7 + 0.3 * math.sin(t * 8 + i))
        x, y = rr * math.cos(a), rr * math.sin(a)
        g.append(f"<path d='M{x:.1f} {y - s * 2:.1f} L{x + s * 0.5:.1f} {y - s * 0.5:.1f} L{x + s * 2:.1f} {y:.1f} L{x + s * 0.5:.1f} {y + s * 0.5:.1f} "
                 f"L{x:.1f} {y + s * 2:.1f} L{x - s * 0.5:.1f} {y + s * 0.5:.1f} L{x - s * 2:.1f} {y:.1f} L{x - s * 0.5:.1f} {y - s * 0.5:.1f} Z' fill='#fff7c2'/>")
    g.append("</g>")
    return "".join(g)


def bird(x, y, t, ph):
    f = 22 * math.sin(t * 16 + ph)
    return (f"<g transform='translate({x:.1f},{y:.1f})'><path d='M-34 {-f:.1f} Q-16 -10 0 0 Q16 -10 34 {-f:.1f}' fill='none' "
            f"stroke='{INK}' stroke-width='8' stroke-linecap='round'/><circle r='9' fill='#5b6b8a' stroke='{INK}' stroke-width='4'/></g>")


def frame(t):
    fire = seg(t, 2.4, 4.6)           # el incendio llega
    lick = seg(t, 4.8, 6.4)           # las llamas suben por el tronco
    rev = seg(t, 7.0, 7.8)
    smoke = clamp(0.9 * fire)
    top = mix(mix("#7fc4e8", "#b8875e", smoke), "#5a3d4f", rev * 0.5)
    mid = mix(mix("#bfe3ef", "#f0a35a", smoke), "#b5654a", rev * 0.4)
    low = mix(mix("#e3f2e4", "#ffcf7a", smoke), "#e08a4a", rev * 0.3)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.5' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<linearGradient id='haze' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}' stop-opacity='0.93'/>"
            f"<stop offset='0.55' stop-color='{mid}' stop-opacity='0.7'/><stop offset='1' stop-color='{mid}' stop-opacity='0'/></linearGradient>"
            "<radialGradient id='shield'><stop offset='0.6' stop-color='#ffe680' stop-opacity='0.95'/>"
            "<stop offset='0.8' stop-color='#ffb03a' stop-opacity='0.6'/><stop offset='1' stop-color='#ff7a2a' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='cool'><stop offset='0' stop-color='#bff3ff' stop-opacity='0.9'/>"
            "<stop offset='1' stop-color='#7fd6ff' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='fireglow' cx='0.5' cy='1' r='0.8'><stop offset='0' stop-color='#ff7a2a' stop-opacity='0.75'/>"
            "<stop offset='1' stop-color='#ff7a2a' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # entrada: la cámara baja hasta la secuoya (todo sube desde abajo) en 0-1,6 s
    pan = 260 * (1 - seg(t, 0, 1.6))
    z = 1 + 0.22 * rev
    w = [f"<g transform='translate(0,{pan:.1f})'>"]
    # bosque lejano: siluetas de secuoyas y abetos
    far = mix("#5f8f7a", "#8a5a48", smoke)
    for i, (bx, bw) in enumerate([(60, 70), (200, 55), (900, 75), (1030, 60), (760, 50), (330, 45)]):
        w.append(f"<rect x='{bx - bw / 2}' y='600' width='{bw}' height='1300' fill='{mix(far, '#9a5a3f', 0.65)}' stroke='{INK}' stroke-width='5' opacity='0.5'/>")
        w.append(f"<ellipse cx='{bx}' cy='{640 + 40 * (i % 3)}' rx='{bw * 1.6:.0f}' ry='160' fill='{far}' opacity='0.55'/>")
    mid_c = mix("#3f7a5a", "#6e4a3a", smoke)
    for i, bx in enumerate(range(-40, 1200, 150)):
        h = 380 + 90 * ((i * 37) % 5)
        sw = 4 * math.sin(t * 1.5 + i)
        w.append(f"<path d='M{bx - 80} 1500 L{bx + sw:.1f} {1500 - h} L{bx + 80} 1500 Z' fill='{mid_c}' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.9'/>")
    # suelo
    ground = mix("#6aa84f", "#7a5a3a", fire)
    w.append(f"<path d='M0 1700 Q270 1660 540 1690 T1080 1680 L1080 2300 L0 2300 Z' fill='{ground}' stroke='{INK}' stroke-width='{LW}'/>")
    w.append(f"<path d='M0 1790 Q300 1760 600 1800 T1080 1790 L1080 2300 L0 2300 Z' fill='{mix(ground, '#3a2a20', 0.25)}'/>")
    # brillo del fuego en el suelo
    if fire > 0:
        w.append(f"<rect x='0' y='1300' width='{W}' height='1000' fill='url(#fireglow)' opacity='{fire:.2f}'/>")
    # llamas de fondo (detrás del tronco)
    for x, sc, ph in FLAMES[::2]:
        front = clamp((fire * 1.4) - abs(x - 540) / 900 * 0.0)
        arrive = clamp(fire * 1.6 - (1 - x / 1100) * 0.6)
        w.append(flame(x, 1730, 150 * sc * arrive, 55 * sc, ph, t))
    w.append(tree(t, fire))
    # helechos
    for fx, fy, sc in FERNS:
        sw = 6 * math.sin(t * 2.2 + fx)
        burn = mix("#4f9a3c", "#6a5a2a", fire)
        for a in (-50, -25, 0, 25, 50):
            w.append(f"<g transform='translate({fx},{fy}) scale({sc}) rotate({a + sw:.1f})'><path d='M0 0 Q-18 -70 0 -150 Q18 -70 0 0 Z' fill='{burn}' stroke='{INK}' stroke-width='6'/></g>")
    # llamas delante: por el suelo y lamiendo la base del tronco
    for i, (x, sc, ph) in enumerate(FLAMES):
        arrive = clamp(fire * 1.7 - (1 - x / 1100) * 0.7)
        near = 1 - clamp(abs(x - 540) / 520)
        h = 170 * sc * arrive + 260 * lick * near * sc
        w.append(flame(x, 1880 + 15 * math.sin(i), h, 62 * sc, ph + 1, t))
    # pájaros que huyen
    if 2.5 < t < 6:
        for j, (y0, ph) in enumerate(((1050, 0), (1120, 1.3), (990, 2.1))):
            bx = lerp(-80, 1180, (t - 2.5 - j * 0.25) / 2.8)
            w.append(bird(bx, y0 - 120 * (t - 2.5) / 3 + 10 * math.sin(t * 5 + ph), t, ph))
    w.append("</g>")
    s.append(zoom(540, 1500, z, "".join(w)))
    # bruma/humo arriba: el tronco se pierde en el cielo (fondo tranquilo)
    s.append(f"<rect x='0' y='0' width='{W}' height='1080' fill='url(#haze)'/>")
    for i, (cx, cy, sc) in enumerate([(200, 380, 1.6), (820, 560, 1.3), (520, 230, 1.2), (980, 300, 1.0)]):
        dx = (t * (12 + 6 * i)) % 1500 - 300
        col = mix("#ffffff", "#7a6a6a", smoke)
        op = 0.45 + 0.3 * smoke
        s.append(f"<g transform='translate({cx + dx - 500:.0f},{cy}) scale({sc})' opacity='{op:.2f}'>"
                 f"<path d='M0 60 Q10 0 80 10 Q120 -40 190 0 Q260 -20 280 60 Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    # chispas (brasas) que suben
    if fire > 0:
        for ex, ey, er, sp, ph in EMBERS:
            yy = 1900 - ((ey * 1100 + t * sp) % 1000)
            a = fire * (0.5 + 0.5 * math.sin(t * 6 + ph))
            s.append(f"<circle cx='{ex + 25 * math.sin(t * 2 + ph):.0f}' cy='{yy:.0f}' r='{er:.1f}' fill='#ffd24a' opacity='{a:.2f}'/>")
    # revelación: se oscurece un poco alrededor y aparece el corte del tronco
    if rev > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#2a1020' opacity='{0.28 * rev:.2f}'/>")
    s.append(corte(t))
    s.append("</svg>")
    return "".join(s)
