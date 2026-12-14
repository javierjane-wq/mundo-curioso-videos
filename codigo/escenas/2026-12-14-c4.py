"""2026-12-14-c4 · Récords: el árbol de Navidad cortado más alto del mundo fue un abeto de Douglas
de 64,6 m (212 ft) en el centro comercial Northgate de Seattle (EE. UU.), en 1950. Llevaba 3.600
bombillas y, en vez de estrella, dos luces rojas en la punta para avisar a los aviones
(Guinness World Records «Tallest Christmas tree» y noticia de diciembre de 2026).

Al atardecer, en una plaza nevada con casitas y el monte Rainier al fondo, un abeto gigante con
carita se levanta desde el fotograma 0 (lo enderezan) y se balancea mientras nieva. Anochece,
algunas bombillas parpadean de prueba y una avioneta se acerca... y en la REVELACION
se encienden de golpe todas las luces y en la punta brillan dos balizas rojas; la avioneta las ve,
sube y da la vuelta, y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.2    # se encienden las 3.600 luces y las balizas rojas
MUSICA = 4

BX, BY = 540, 1835          # pie del árbol
TIP = 1030                  # punta del árbol (sin balizas)

rng = np.random.default_rng(1950)
STARS = [(rng.uniform(0, W), rng.uniform(40, 1250), rng.uniform(2, 5), rng.uniform(0, 6.28)) for _ in range(75)]
SNOW = [(rng.uniform(0, W), rng.uniform(0, 1920), rng.uniform(3, 7), rng.uniform(40, 90), rng.uniform(0, 6.28)) for _ in range(90)]
COLS = ["#ff4d4d", "#ffd23f", "#4dc3ff", "#7dff6a", "#ff9a3c", "#ff6ad5"]

TIERS = []                  # (y_top, y_bot, media anchura abajo)
for i in range(8):
    yt = TIP + i * 88
    yb = yt + 150 + i * 6
    TIERS.append((yt, yb, 48 + (yb - TIP) * 0.33))


def half_w(y):
    return 20 + (y - TIP) * 0.30


BULBS = []
for i, (yt, yb, w) in enumerate(TIERS):
    n = 6 + i * 3
    for k in range(n):
        f = (k + 0.5) / n
        x = BX + lerp(-w * 0.9, w * 0.9, f)
        y = yb - 14 - 22 * abs(math.sin(f * math.pi * (3 + i // 2)))
        BULBS.append((x, y, COLS[(k + i) % len(COLS)], rng.uniform(0, 6.28), rng.uniform(5.2, 7.1)))
    for k in range(3 + i):
        y = rng.uniform(yt + 50, yb - 40)
        x = BX + rng.uniform(-0.75, 0.75) * half_w(y)
        BULBS.append((x, y, COLS[int(rng.integers(0, len(COLS)))], rng.uniform(0, 6.28), rng.uniform(5.2, 7.1)))


def tier_path(yt, yb, w):
    n = 5
    d = f"M{BX} {yt} Q{BX - w * 0.35:.1f} {lerp(yt, yb, 0.55):.1f} {BX - w:.1f} {yb:.1f} "
    for k in range(n):
        x0 = BX - w + 2 * w * k / n
        x1 = BX - w + 2 * w * (k + 1) / n
        d += f"Q{(x0 + x1) / 2:.1f} {yb - 30:.1f} {x1:.1f} {yb:.1f} "
    d += f"Q{BX + w * 0.35:.1f} {lerp(yt, yb, 0.55):.1f} {BX} {yt} Z"
    return d


def tree(t, on):
    """Abeto de Douglas: pisos de ramas colgantes, tronco, carita, bombillas y balizas en la punta."""
    up = seg(t, 0, 1.9)
    ang = lerp(38, 0, up) - 4 * math.sin(math.pi * seg(t, 1.7, 2.6))  # lo enderezan, con rebote
    ang += 1.3 * math.sin(t * 1.4) * seg(t, 2.4, 3.2)
    g = [f"<g transform='rotate({ang:.2f},{BX},{BY})'>"]
    # tronco y pie
    g.append(f"<rect x='{BX - 34}' y='{BY - 70}' width='68' height='80' rx='8' fill='#7a4a2a' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M{BX - 95} {BY + 8} L{BX - 75} {BY - 30} L{BX + 75} {BY - 30} L{BX + 95} {BY + 8} Z' fill='#c0392b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='{BX - 80}' y='{BY - 18}' width='160' height='12' fill='#ffd23f' opacity='0.85'/>")
    # pisos de ramas (de abajo arriba para que los de arriba tapen)
    dark = mix("#1f6b3a", "#2a8a4a", on * 0.6)
    lite = mix("#2f8a4c", "#3fb35f", on * 0.6)
    for i in reversed(range(len(TIERS))):
        yt, yb, w = TIERS[i]
        g.append(f"<path d='{tier_path(yt, yb, w)}' fill='{dark if i % 2 else lite}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        g.append(f"<path d='M{BX - w * 0.15:.1f} {yt + 40:.1f} Q{BX - w * 0.45:.1f} {yb - 40:.1f} {BX - w * 0.72:.1f} {yb - 18:.1f}' fill='none' stroke='#8fe0a0' stroke-width='6' stroke-linecap='round' opacity='0.55'/>")
    # nieve en las ramas
    for i, (yt, yb, w) in enumerate(TIERS):
        if i % 2 == 0:
            g.append(f"<path d='M{BX - w * 0.55:.1f} {yb - 8:.1f} q{w * 0.2:.1f} -16 {w * 0.4:.1f} 0' fill='none' stroke='#f4fbff' stroke-width='10' stroke-linecap='round'/>")
    # bombillas
    for x, y, c, ph, tt in BULBS:
        test = 1.0 if (t > tt and t < tt + 0.18 and t < REVELACION) else 0.0
        lv = max(on, test)
        tw = 0.75 + 0.25 * math.sin(t * 6 + ph)
        if lv > 0.05:
            g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{19 * lv:.1f}' fill='{c}' opacity='{0.35 * lv * tw:.2f}'/>")
        g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='8' fill='{mix('#4a4a52', c, lv)}' stroke='{INK}' stroke-width='3'/>")
        if lv > 0.05:
            g.append(f"<circle cx='{x - 2:.1f}' cy='{y - 2:.1f}' r='3' fill='#fff' opacity='{0.9 * lv:.2f}'/>")
    # carita (mira arriba a las balizas tras la revelación)
    fy = 1585
    look_y = lerp(0, -9, seg(t, REVELACION, REVELACION + 0.6))
    look_x = lerp(-6, 8, seg(t, 4.6, 6.2))
    blink = 0.12 if (t % 3.1) < 0.13 or abs(t - 6.3) < 0.07 else 1.0
    for ex in (-48, 48):
        g.append(f"<ellipse cx='{BX + ex}' cy='{fy}' rx='30' ry='{36 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{BX + ex + look_x:.1f}' cy='{fy + 6 + look_y:.1f}' r='17' fill='{INK}'/>"
                     f"<circle cx='{BX + ex + look_x - 6:.1f}' cy='{fy - 3 + look_y:.1f}' r='6' fill='#fff'/>")
    g.append(f"<ellipse cx='{BX - 88}' cy='{fy + 40}' rx='16' ry='10' fill='#ff9aa8' opacity='0.85'/>")
    g.append(f"<ellipse cx='{BX + 88}' cy='{fy + 40}' rx='16' ry='10' fill='#ff9aa8' opacity='0.85'/>")
    mo = lerp(0, 1, seg(t, REVELACION, REVELACION + 0.4))
    g.append(f"<path d='M{BX - 22} {fy + 46} Q{BX} {fy + 66 + 14 * mo:.1f} {BX + 22} {fy + 46}' fill='{'#7a2230' if mo > 0.3 else 'none'}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # balizas rojas en la punta
    g.append(f"<rect x='{BX - 5}' y='{TIP - 44}' width='10' height='50' fill='#9aa3ad' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<rect x='{BX - 46}' y='{TIP - 50}' width='92' height='10' rx='4' fill='#9aa3ad' stroke='{INK}' stroke-width='4'/>")
    for k, bx in enumerate((BX - 38, BX + 38)):
        blinkb = on * (0.55 + 0.45 * (1 if math.sin(t * 7 + k * 3.14) > 0 else 0))
        if blinkb > 0.05:
            g.append(f"<circle cx='{bx}' cy='{TIP - 66}' r='{lerp(20, 70, blinkb):.1f}' fill='url(#beacon)' opacity='{blinkb:.2f}'/>")
        g.append(f"<path d='M{bx - 16} {TIP - 50} L{bx - 16} {TIP - 68} Q{bx} {TIP - 90} {bx + 16} {TIP - 68} L{bx + 16} {TIP - 50} Z' "
                 f"fill='{mix('#6a2a2a', '#ff2a2a', blinkb)}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
        if blinkb > 0.05:
            g.append(f"<circle cx='{bx - 5}' cy='{TIP - 70}' r='4' fill='#fff' opacity='{blinkb:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def plane(t):
    """Avioneta de hélice: llega por la izquierda hacia el árbol y, al ver las balizas, sube y da la vuelta."""
    if t < 4.2:
        return ""
    R = REVELACION
    if t < R + 0.35:
        x = lerp(-120, 360, clamp((t - 4.2) / (R - 4.2)))
        y = 1150 + 6 * math.sin(t * 3)
        rot = -18 * seg(t, R, R + 0.35)
        sx = 0.75
    else:
        k = seg(t, R + 0.35, R + 1.4)
        x = 380 - 150 * (t - R - 0.35)
        y = 1140 - 110 * k + 6 * math.sin(t * 3)
        rot = lerp(-18, -8, k)
        sx = -0.75
        rot = -rot
    prop = 26 * abs(math.sin(t * 40))
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({sx},0.75)'>"
            f"<path d='M70 0 Q60 -24 10 -22 L-70 -12 L-96 -40 L-112 -40 L-100 -4 Q-100 12 -70 12 L40 18 Q70 16 70 0 Z' fill='#f2ead8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-10 -4 L30 -4 L-10 44 L-34 44 Z' fill='#ff7a45' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M18 -20 Q30 -34 48 -16 Z' fill='#8fd3ff' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='-20' cy='-4' r='6' fill='#8fd3ff' stroke='{INK}' stroke-width='3'/><circle cx='-42' cy='-3' r='6' fill='#8fd3ff' stroke='{INK}' stroke-width='3'/>"
            f"<rect x='-112' y='-6' width='42' height='8' fill='#ff7a45' stroke='{INK}' stroke-width='4'/>"
            f"<ellipse cx='76' cy='0' rx='6' ry='{prop:.1f}' fill='#d0d6de' stroke='{INK}' stroke-width='3' opacity='0.8'/>"
            f"<circle cx='72' cy='0' r='6' fill='{INK}'/></g>")


def house(x, y, w, h, roof, wall, lit):
    win = mix("#3a4660", "#ffd77a", lit)
    s = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{wall}' stroke='{INK}' stroke-width='7'/>",
         f"<path d='M{x - 14} {y + 2} L{x + w / 2:.0f} {y - h * 0.45:.0f} L{x + w + 14} {y + 2} Z' fill='{roof}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>",
         f"<path d='M{x - 6} {y - 4} L{x + w / 2:.0f} {y - h * 0.45 + 10:.0f} L{x + w + 6} {y - 4}' fill='none' stroke='#f4fbff' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>"]
    for wx in (x + w * 0.2, x + w * 0.6):
        s.append(f"<rect x='{wx:.0f}' y='{y + h * 0.25:.0f}' width='{w * 0.2:.0f}' height='{h * 0.28:.0f}' fill='{win}' stroke='{INK}' stroke-width='5'/>")
    return "".join(s)


def frame(t):
    night = seg(t, 1.5, 7.0)
    on = seg(t, REVELACION, REVELACION + 0.25)
    top = mix("#4a5fa8", "#0d1440", night)
    mid = mix("#e79ab8", "#26306e", night)
    low = mix("#ffc98a", "#4a4a8c", night)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0' stop-color='#fff1b0' stop-opacity='{0.75 * on:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffb84d' stop-opacity='{0.35 * on:.3f}'/><stop offset='1' stop-color='#ff8a3d' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='beacon'><stop offset='0' stop-color='#ffd0d0' stop-opacity='1'/>"
            "<stop offset='0.35' stop-color='#ff3030' stop-opacity='0.8'/><stop offset='1' stop-color='#ff0000' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # estrellas al anochecer
    st = seg(t, 3.5, 7.0)
    for sx, sy, sr, ph in STARS:
        a = st * (0.5 + 0.5 * math.sin(t * 2.5 + ph))
        if a > 0.03:
            s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    z = 1 + 0.16 * seg(t, REVELACION, 9.8)
    c = []
    # monte Rainier y bosque lejano
    mcol = mix("#9b8fc4", "#3a3f78", night)
    c.append(f"<path d='M520 1600 L760 1380 Q800 1340 840 1350 Q880 1335 920 1390 L1180 1600 Z' fill='{mcol}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    c.append(f"<path d='M740 1400 L760 1380 Q800 1340 840 1350 Q880 1335 920 1390 L900 1420 L870 1400 L840 1430 L805 1405 L775 1428 Z' fill='{mix('#ffffff', '#c8d4ff', night)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    c.append(f"<path d='M-20 1620 L140 1470 L300 1620 Z' fill='{mix('#8a80b8', '#343a70', night)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    fcol = mix("#3d6b6b", "#1b2a48", night)
    for i in range(16):
        fx = -20 + i * 72
        fh = 70 + (i * 37) % 50
        c.append(f"<path d='M{fx} 1660 L{fx + 36} {1660 - fh} L{fx + 72} 1660 Z' fill='{fcol}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # suelo nevado
    c.append(f"<path d='M0 1650 Q540 1620 1080 1650 L1080 1920 L0 1920 Z' fill='{mix('#eaf2ff', '#9fb0d8', night * 0.8)}' stroke='{INK}' stroke-width='{LW}'/>")
    c.append(f"<ellipse cx='{BX}' cy='{BY + 30}' rx='{260 + 120 * on:.0f}' ry='40' fill='{mix('#c8d4ee', '#ffe6a0', on)}' opacity='0.8'/>")
    # casitas a escala (2-3 plantas) para comparar
    lit = seg(t, 5.0, 6.5) * 0.6 + 0.4 * on
    c.append(house(40, 1700, 130, 110, "#c0392b", mix("#f2d7a8", "#b9a07a", night * 0.6), lit))
    c.append(house(185, 1730, 100, 85, "#2e5c9a", mix("#f7c6c6", "#b08a8a", night * 0.6), lit))
    c.append(house(800, 1690, 150, 125, "#6a3d9a", mix("#cfe8c8", "#8fa88a", night * 0.6), lit))
    c.append(house(965, 1735, 95, 80, "#c0392b", mix("#f2d7a8", "#b9a07a", night * 0.6), lit))
    # farola
    c.append(f"<rect x='726' y='1640' width='12' height='190' fill='#3b3f46' stroke='{INK}' stroke-width='4'/>")
    c.append(f"<circle cx='732' cy='1636' r='18' fill='{mix('#c9ced6', '#ffe68a', seg(t, 4.5, 5.2))}' stroke='{INK}' stroke-width='5'/>")
    # avioneta lejana (detrás del árbol)
    c.append(plane(t))
    # halo de las luces
    c.append(f"<ellipse cx='{BX}' cy='1430' rx='{lerp(200, 520, on):.0f}' ry='{lerp(300, 620, on):.0f}' fill='url(#glow)'/>")
    c.append(tree(t, on))
    # destello en la revelación
    fl = seg(t, REVELACION, REVELACION + 0.15) * (1 - seg(t, REVELACION + 0.15, REVELACION + 0.8))
    if fl > 0.01:
        c.append(f"<circle cx='{BX}' cy='1400' r='{lerp(100, 700, seg(t, REVELACION, REVELACION + 0.8)):.0f}' fill='none' stroke='#fff6c8' stroke-width='{30 * fl:.1f}' opacity='{fl:.2f}'/>")
    s.append(zoom(BX, 1200, z, "".join(c)))
    # nieve cayendo
    for sx, sy, sr, sp, ph in SNOW:
        yy = (sy + t * sp) % 1940 - 10
        xx = sx + 18 * math.sin(t * 1.2 + ph)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{sr:.1f}' fill='#fff' opacity='0.8'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")


def zoom(cx, cy, z, contenido):
    return f"<g transform='translate({cx:.1f},{cy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})'>{contenido}</g>"
