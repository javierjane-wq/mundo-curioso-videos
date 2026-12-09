"""Las estrellas azules son las más calientes y las rojas las más frías (al revés de lo que parece).

Dato (OpenStax Astronomy 2e, 17.2 «Colors of Stars»): las estrellas más frías son rojas
(Betelgeuse, unos 3.000 K) y las más calientes, azules (Spica, unos 25.000 K; las más calientes
superan los 40.000 K). El Sol, amarillo, unos 6.000 K.

Escena: espacio profundo. Una estrella roja grande y una azul más pequeña, con cara, flotan sobre
un asteroide; bajo cada una, un termómetro clavado en la roca. El de la roja sube un poco; el de
la azul tiembla y en la REVELACION se dispara hasta arriba entre chispas, la estrella azul brilla
enorme y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.3   # el termómetro de la azul se dispara: golpe musical
MUSICA = 8

rng = np.random.default_rng(21)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1800), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(110)]
SPARKS = [(rng.uniform(0, 6.28), rng.uniform(250, 700), rng.uniform(5, 11), rng.uniform(0, 1)) for _ in range(34)]
ROCAS = [(90, 1880, 40), (420, 1900, 26), (640, 1870, 34), (990, 1895, 44), (250, 1835, 18), (860, 1840, 20)]

RX, RY = 300, 1270   # estrella roja
BX, BY = 800, 1300   # estrella azul


def corona(cx, cy, r, n, rot, amp, t, col, ph):
    pts = []
    for i in range(n * 2):
        a = rot + i * math.pi / n
        rr = r * (1.32 + amp * math.sin(t * 7 + i * 1.7 + ph)) if i % 2 == 0 else r * 1.06
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f"<polygon points='{' '.join(pts)}' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"


def cara(cx, cy, r, t, fase, mirada=0.0, sorpresa=0.0, sonrisa=1.0):
    blink = 0.12 if ((t + fase) % 2.9) < 0.12 else 1.0
    ex = r * 0.34; ey = cy - r * 0.12; er = r * 0.2
    g = []
    for sx in (-1, 1):
        x = cx + sx * ex
        g.append(f"<g transform='translate({x:.1f},{ey:.1f}) scale(1,{blink})'>"
                 f"<ellipse rx='{er:.1f}' ry='{er * (1.15 + 0.25 * sorpresa):.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{mirada * er * 0.4:.1f}' cy='{er * 0.1:.1f}' r='{er * (0.55 - 0.15 * sorpresa):.1f}' fill='{INK}'/>"
                 f"<circle cx='{mirada * er * 0.4 - er * 0.2:.1f}' cy='{-er * 0.15:.1f}' r='{er * 0.2:.1f}' fill='#fff'/></g>")
    # mejillas
    for sx in (-1, 1):
        g.append(f"<ellipse cx='{cx + sx * r * 0.58:.1f}' cy='{cy + r * 0.2:.1f}' rx='{r * 0.13:.1f}' ry='{r * 0.08:.1f}' fill='#ff8fa3' opacity='0.7'/>")
    my = cy + r * 0.3
    if sorpresa > 0.5:
        g.append(f"<ellipse cx='{cx:.1f}' cy='{my + r * 0.05:.1f}' rx='{r * 0.1:.1f}' ry='{r * 0.14:.1f}' fill='#5a1a1a' stroke='{INK}' stroke-width='6'/>")
    else:
        w = r * 0.26; d = r * 0.16 * sonrisa
        g.append(f"<path d='M{cx - w:.1f} {my:.1f} Q{cx:.1f} {my + d:.1f} {cx + w:.1f} {my:.1f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    return "".join(g)


def termometro(x, base_y, alto, nivel, temblor, t, col):
    """Termómetro genérico clavado en la roca; nivel 0-1."""
    x += temblor * 5 * math.sin(t * 60)
    top = base_y - alto
    g = [f"<g>"]
    g.append(f"<rect x='{x - 26:.1f}' y='{top:.1f}' width='52' height='{alto:.1f}' rx='26' fill='#f4f7fb' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='{x:.1f}' cy='{base_y:.1f}' r='46' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    h = (alto - 40) * clamp(nivel, 0, 1.0)
    g.append(f"<rect x='{x - 13:.1f}' y='{base_y - 30 - h:.1f}' width='26' height='{h + 34:.1f}' rx='13' fill='{col}'/>")
    for k in range(1, 6):
        yy = base_y - 40 - k * (alto - 60) / 6
        g.append(f"<line x1='{x + 6:.1f}' y1='{yy:.1f}' x2='{x + 22:.1f}' y2='{yy:.1f}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<circle cx='{x - 14:.1f}' cy='{base_y - 14:.1f}' r='11' fill='#fff' opacity='0.7'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rev = seg(t, 7.25, 7.95)            # gran cambio
    tens = seg(t, 5.0, 7.2)             # tensión
    # cielo
    top = mix("#0b0c2a", "#0e1f4a", rev); mid = mix("#251a52", "#1b3f86", rev); low = mix("#3b2363", "#2a6fc4", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<radialGradient id='gR' cx='0.38' cy='0.35' r='0.7'><stop offset='0' stop-color='#ffd0a8'/>"
            "<stop offset='0.55' stop-color='#ff6a3d'/><stop offset='1' stop-color='#d8332a'/></radialGradient>"
            f"<radialGradient id='gB' cx='0.38' cy='0.35' r='0.7'><stop offset='0' stop-color='{mix('#e6f6ff', '#ffffff', rev)}'/>"
            f"<stop offset='0.55' stop-color='{mix('#5cb6ff', '#9fe0ff', rev)}'/><stop offset='1' stop-color='{mix('#2f6fe0', '#4aa8ff', rev)}'/></radialGradient>"
            "<radialGradient id='haloR'><stop offset='0' stop-color='#ff8a5c' stop-opacity='0.55'/><stop offset='1' stop-color='#ff5a3c' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='haloB'><stop offset='0' stop-color='#e8f8ff' stop-opacity='{0.45 + 0.5 * rev:.3f}'/>"
            f"<stop offset='0.4' stop-color='#7cc8ff' stop-opacity='{0.3 + 0.5 * rev:.3f}'/><stop offset='1' stop-color='#3d8fe0' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='neb'><stop offset='0' stop-color='#b05bd6' stop-opacity='0.35'/><stop offset='1' stop-color='#b05bd6' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    c = []
    # nebulosas suaves
    c.append(f"<ellipse cx='{220 + 20 * math.sin(t * 0.5):.0f}' cy='640' rx='420' ry='260' fill='url(#neb)'/>")
    c.append(f"<ellipse cx='{860 - 20 * math.sin(t * 0.4):.0f}' cy='980' rx='380' ry='240' fill='url(#neb)'/>")
    # estrellitas que titilan
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.45 * math.sin(t * 3.2 + ph)
        c.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # estrella fugaz
    fz = (t * 0.55) % 1.0
    if fz < 0.35:
        k = fz / 0.35; fx = lerp(1150, 150, k); fy = lerp(260, 700, k)
        c.append(f"<line x1='{fx:.0f}' y1='{fy:.0f}' x2='{fx + 160:.0f}' y2='{fy - 70:.0f}' stroke='#fff' stroke-width='5' stroke-linecap='round' opacity='{0.8 * math.sin(math.pi * k):.2f}'/>")

    # ---- estrella roja (grande) ----
    er = ease(clamp(t / 1.6))
    rx = lerp(90, RX, er) + 6 * math.sin(t * 1.3); ry = RY + 14 * math.sin(t * 1.8)
    rr = 175 * lerp(0.55, 1, er) * (1 + 0.025 * math.sin(t * 5))
    c.append(f"<circle cx='{rx:.1f}' cy='{ry:.1f}' r='{rr * 1.9:.1f}' fill='url(#haloR)'/>")
    c.append(corona(rx, ry, rr, 12, t * 0.4, 0.07, t, "#ff8a3d", 0))
    c.append(f"<circle cx='{rx:.1f}' cy='{ry:.1f}' r='{rr:.1f}' fill='url(#gR)' stroke='{INK}' stroke-width='{LW}'/>")
    for k, (dx, dy, dr) in enumerate(((-70, 60, 22), (80, -90, 16), (40, 100, 12))):
        c.append(f"<circle cx='{rx + dx:.1f}' cy='{ry + dy:.1f}' r='{dr}' fill='#e8492f' opacity='0.6'/>")
    mir_r = lerp(0, 0.9, seg(t, 5.0, 5.6))
    c.append(cara(rx, ry, rr, t, 0.0, mirada=mir_r, sorpresa=seg(t, 7.35, 7.6), sonrisa=lerp(1, 0.4, tens)))

    # ---- estrella azul (pequeña) ----
    eb = ease(clamp(t / 1.8))
    bx = lerp(990, BX, eb) - 6 * math.sin(t * 1.5); by = BY + 12 * math.sin(t * 2.1 + 1)
    shake = tens * (1 - rev) * 4 * math.sin(t * 47)
    bscale = 1 + 0.32 * rev + 0.04 * rev * math.sin(t * 8)
    br = 118 * lerp(0.55, 1, eb) * bscale * (1 + 0.03 * math.sin(t * 6))
    bx += shake
    c.append(f"<circle cx='{bx:.1f}' cy='{by:.1f}' r='{br * lerp(1.9, 3.6, rev):.1f}' fill='url(#haloB)'/>")
    # rayos de luz en la revelación
    if rev > 0.01:
        for i in range(16):
            a = t * 0.6 + i * math.pi / 8
            L = br * (1.6 + 1.4 * rev + 0.2 * math.sin(t * 5 + i))
            x1 = bx + br * 1.3 * math.cos(a); y1 = by + br * 1.3 * math.sin(a)
            x2 = bx + L * math.cos(a); y2 = by + L * math.sin(a)
            c.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#e9f8ff' stroke-width='{10 * rev:.1f}' stroke-linecap='round' opacity='{0.75 * rev:.2f}'/>")
    c.append(corona(bx, by, br, 10, -t * 0.6, 0.08 + 0.08 * rev, t, mix("#8fd3ff", "#dff4ff", rev), 1.3))
    c.append(f"<circle cx='{bx:.1f}' cy='{by:.1f}' r='{br:.1f}' fill='url(#gB)' stroke='{INK}' stroke-width='{LW}'/>")
    c.append(cara(bx, by, br, t, 1.3, mirada=lerp(0, -0.7, seg(t, 2.6, 3.2)) * (1 - seg(t, 7.2, 7.5)), sonrisa=lerp(1, 1.5, rev)))

    # chispas de la revelación alrededor de la azul
    if t > REVELACION:
        for a, dist, sr, ph in SPARKS:
            k = ((t - REVELACION) * 0.7 + ph) % 1.0
            d = br * 1.2 + dist * k
            c.append(f"<circle cx='{bx + d * math.cos(a):.0f}' cy='{by + d * math.sin(a):.0f}' r='{sr * (1 - k):.1f}' fill='#ffffff' opacity='{0.9 * (1 - k):.2f}'/>")

    # ---- asteroide (suelo) ----
    c.append(f"<path d='M-20 1790 Q260 1715 540 1760 T1100 1745 L1100 1940 L-20 1940 Z' fill='{mix('#6b5a7a', '#6f7fa6', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, r in ROCAS:
        c.append(f"<ellipse cx='{x}' cy='{y}' rx='{r}' ry='{r * 0.55:.0f}' fill='{mix('#4e4060', '#4f5f86', rev)}' stroke='{INK}' stroke-width='6'/>")
    # termómetros
    nr = lerp(0.05, 0.38, seg(t, 2.0, 4.2)) + 0.01 * math.sin(t * 4)
    c.append(termometro(RX, 1745, 240, nr, 0, t, "#ff4d3d"))
    nb = lerp(0.05, 0.35, seg(t, 5.0, 7.2)) + lerp(0, 0.65, seg(t, 7.25, 7.7)) + 0.01 * math.sin(t * 4)
    c.append(termometro(BX, 1745, 240, nb, tens * (1 - rev), t, mix("#ff4d3d", "#ff2a6a", rev)))
    # chorro de chispas al tocar el techo del termómetro
    if t > 7.6:
        for i in range(10):
            k = ((t - 7.6) * 1.4 + i / 10) % 1.0
            a = -math.pi / 2 + (i - 4.5) * 0.18
            d = 30 + 170 * k
            c.append(f"<circle cx='{BX + d * math.cos(a):.0f}' cy='{1505 + d * math.sin(a):.0f}' r='{16 * (1 - k):.1f}' fill='#ffd23f' stroke='{INK}' stroke-width='3' opacity='{1 - k:.2f}'/>")

    z = 1 + 0.16 * seg(t, 7.25, 9.6)
    s.append(zoom(BX, 1380, z, "".join(c)))
    # destello
    fl = clamp(1 - abs(t - 7.35) / 0.25)
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#eaf6ff' opacity='{0.45 * fl:.2f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
