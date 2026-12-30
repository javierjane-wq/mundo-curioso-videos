"""2026-12-30-c1 · Física cotidiana: el vaso de agua boca abajo tapado con una carta no se vacía.

Si tapas un vaso lleno de agua con una cartulina y le das la vuelta, el agua no cae: la presión del
aire, alrededor de 1 kg por cada cm² (1 atm ≈ 1,033 kgf/cm²), empuja la carta hacia arriba con más
fuerza que el agua hacia abajo; la tensión superficial ayuda a sellar el borde
(Science Museum Group «Gravity-defying water»; Questacon «Upside-down water»; SFU Physics Demos
«Card and Glass»; Wikipedia «Standard atmosphere (unit)»).
Protagonista: un vaso original con cara, lleno de agua, que una mano sostiene sobre un barreño; cae una
carta rosa encima, la mano lo voltea, tensión (gota temblando) y, en la revelación, flechas de aire
empujan la carta hacia arriba con un destello y zoom. Todo en la mitad de abajo; arriba pared tranquila.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.4    # flechas de aire empujan la carta: destello y zoom
MUSICA = 6

rng = np.random.default_rng(1230)
BUBBLES = [(rng.uniform(-80, 80), rng.uniform(0, 1), rng.uniform(5, 11), rng.uniform(0.25, 0.5)) for _ in range(14)]
MOTES = [(rng.uniform(0, W), rng.uniform(150, 1500), rng.uniform(3, 7), rng.uniform(0, 6.28)) for _ in range(26)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(230, 420), rng.uniform(0.6, 1.2)) for _ in range(14)]

CX, CY = 470, 1290          # centro del vaso
HALF_TOP, HALF_BOT, HH = 128, 98, 170
TABLE = 1560


def half_w(ly):
    """Media anchura del vaso a la altura local ly (-HH borde, +HH base)."""
    return lerp(HALF_TOP, HALF_BOT, (ly + HH) / (2 * HH))


def state(t):
    dx = lerp(640, 0, seg(t, 0, 1.4))
    k = seg(t, 2.8, 3.9)
    s = math.cos(math.pi * k)                     # 1 = derecho, -1 = boca abajo
    tilt = 10 * math.sin(math.pi * k)
    lift = -40 * math.sin(math.pi * seg(t, 2.5, 4.3))
    tense = seg(t, 4.8, 6.0) * (1 - seg(t, 7.35, 7.5))
    shake = tense * 3.5 * math.sin(t * 47)
    return dx + shake, lift, s, tilt, tense


def background(t, rev, tense):
    wall_top = mix(mix("#fff1cf", "#e9dcc0", tense * 0.6), "#e9fbff", rev)
    wall_bot = mix(mix("#ffd9a0", "#e6c79a", tense * 0.6), "#bdf0ff", rev)
    s = [f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    # rayas suaves del papel pintado
    for x in range(-40, W + 80, 120):
        s.append(f"<rect x='{x}' y='0' width='46' height='{TABLE}' fill='#fff' opacity='0.16'/>")
    # azulejos detrás de la mesa
    s.append(f"<rect x='0' y='1060' width='{W}' height='{TABLE - 1060}' fill='{mix('#bfe3ea', '#d9fbff', rev)}' stroke='{INK}' stroke-width='6'/>")
    for x in range(0, W + 1, 108):
        s.append(f"<line x1='{x}' y1='1060' x2='{x}' y2='{TABLE}' stroke='#9cc9d3' stroke-width='4'/>")
    for y in range(1060, TABLE, 100):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#9cc9d3' stroke-width='4'/>")
    # repisa con tarros a los lados
    s.append(f"<rect x='-20' y='1000' width='{W + 40}' height='30' rx='8' fill='#b7773d' stroke='{INK}' stroke-width='7'/>")
    for jx, jw, jh, col in ((60, 90, 120, "#ff8a65"), (170, 70, 90, "#7ed957"), (850, 80, 110, "#ffd23f"), (950, 95, 135, "#9c7cf4")):
        s.append(f"<rect x='{jx}' y='{1000 - jh}' width='{jw}' height='{jh}' rx='16' fill='{col}' stroke='{INK}' stroke-width='7'/>"
                 f"<rect x='{jx - 6}' y='{1000 - jh - 18}' width='{jw + 12}' height='24' rx='8' fill='#e0e0e0' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='{jx + 14}' y='{1000 - jh + 22}' width='12' height='{jh - 44}' rx='6' fill='#fff' opacity='0.5'/>")
    # mesa de madera
    s.append(f"<rect x='0' y='{TABLE}' width='{W}' height='{H - TABLE}' fill='#d99a5b' stroke='{INK}' stroke-width='{LW}'/>")
    for y in (1650, 1760, 1860):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#b8783f' stroke-width='6'/>")
    for x, y in ((220, 1700), (760, 1810), (930, 1690), (120, 1880)):
        s.append(f"<ellipse cx='{x}' cy='{y}' rx='40' ry='10' fill='none' stroke='#b8783f' stroke-width='5'/>")
    return "".join(s), wall_top, wall_bot


def basin(t, rev):
    bx, by = CX, 1660
    g = [f"<ellipse cx='{bx}' cy='{by + 120}' rx='270' ry='30' fill='#000' opacity='0.18'/>",
         f"<path d='M{bx - 250} {by} L{bx - 205} {by + 115} Q{bx} {by + 150} {bx + 205} {by + 115} L{bx + 250} {by} Z' fill='#3fa7e0' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<ellipse cx='{bx}' cy='{by}' rx='250' ry='40' fill='#2b86bd' stroke='{INK}' stroke-width='{LW}'/>",
         f"<ellipse cx='{bx}' cy='{by + 6}' rx='205' ry='26' fill='{mix('#7fd3ff', '#b9ecff', rev)}'/>"]
    # ondas en el agua del barreño
    for i in range(2):
        r = (t * 0.6 + i * 0.5) % 1
        g.append(f"<ellipse cx='{bx}' cy='{by + 6}' rx='{40 + 150 * r:.0f}' ry='{6 + 18 * r:.0f}' fill='none' stroke='#fff' stroke-width='4' opacity='{0.6 * (1 - r):.2f}'/>")
    g.append(f"<path d='M{bx - 230} {by + 30} L{bx - 200} {by + 100}' stroke='#8fd6ff' stroke-width='10' stroke-linecap='round'/>")
    return "".join(g)


def glass(t, ox, oy, s, rev, tense):
    """Vaso (coordenadas locales: y=-HH borde, y=+HH base) volteado con escala vertical s."""
    cx, cy = CX + ox, CY + oy
    P = lambda lx, ly: (cx + lx, cy + ly * s)
    def poly(pts):
        return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    a = abs(s)
    g = []
    outer = [P(-half_w(-HH), -HH), P(half_w(-HH), -HH), P(half_w(HH), HH), P(-half_w(HH), HH)]
    inner_t, inner_b = -HH + 6, HH - 26
    water = [P(-half_w(inner_t) + 12, inner_t), P(half_w(inner_t) - 12, inner_t),
             P(half_w(inner_b) - 12, inner_b), P(-half_w(inner_b) + 12, inner_b)]
    g.append(f"<clipPath id='wcl'><polygon points='{poly(water)}'/></clipPath>")
    # cuerpo de vidrio
    g.append(f"<polygon points='{poly(outer)}' fill='#e8fbff' fill-opacity='0.55' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # agua
    g.append(f"<polygon points='{poly(water)}' fill='{mix('#4fc3f7', '#6fe0ff', rev)}'/>")
    # brillo del agua y burbujas (suben en pantalla)
    g.append(f"<g clip-path='url(#wcl)'>")
    top_y, bot_y = min(water[0][1], water[2][1]), max(water[0][1], water[2][1])
    for bxo, ph, br, sp in BUBBLES:
        f = (ph + t * sp) % 1
        by = lerp(bot_y, top_y, f)
        g.append(f"<circle cx='{cx + bxo + 6 * math.sin(t * 3 + ph * 9):.1f}' cy='{by:.1f}' r='{br:.1f}' fill='#fff' opacity='0.6'/>")
    hx = cx - 70
    g.append(f"<rect x='{hx}' y='{top_y:.1f}' width='22' height='{bot_y - top_y:.1f}' fill='#fff' opacity='0.35'/>")
    g.append("</g>")
    # base gruesa
    b1, b2 = P(-half_w(HH) + 4, HH - 24), P(half_w(HH) - 4, HH - 24)
    g.append(f"<polygon points='{poly([b1, b2, P(half_w(HH), HH), P(-half_w(HH), HH)])}' fill='#c9f1ff' stroke='{INK}' stroke-width='6'/>")
    # aro del borde
    rim = P(0, -HH)
    g.append(f"<ellipse cx='{rim[0]:.1f}' cy='{rim[1]:.1f}' rx='{HALF_TOP + 4}' ry='{max(3, 16 * a):.1f}' fill='none' stroke='{INK}' stroke-width='7'/>")
    # reflejo del vidrio
    g.append(f"<polygon points='{poly([P(-half_w(-HH) + 26, -HH + 30), P(-half_w(-HH) + 46, -HH + 30), P(-half_w(HH) + 40, HH - 40), P(-half_w(HH) + 24, HH - 40)])}' fill='#fff' opacity='0.7'/>")
    # carta encima del borde (cae en 1,3-1,9 s)
    drop = 1 - seg(t, 1.3, 1.85)
    bounce = 10 * math.sin(math.pi * seg(t, 1.85, 2.15))
    c_off = drop * 260 + bounce
    cy0 = -HH - 4 - c_off
    tremble = tense * 2.2 * math.sin(t * 61)
    card = [P(-168, cy0), P(168, cy0), P(168, cy0 - 20), P(-168, cy0 - 20)]
    card = [(x, y + tremble) for x, y in card]
    if t >= 1.1:
        g.append(f"<polygon points='{poly(card)}' fill='#ff8fb1' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        mid = [P(-168, cy0 - 10), P(168, cy0 - 10)]
        g.append(f"<line x1='{mid[0][0]:.1f}' y1='{mid[0][1] + tremble:.1f}' x2='{mid[1][0]:.1f}' y2='{mid[1][1] + tremble:.1f}' stroke='#ffd1e0' stroke-width='4'/>")
    # gota que tiembla en el borde de la carta (tensión)
    if tense > 0.05 and s < 0:
        ex, ey = P(150, cy0 - 20)
        grow = tense * (1 + 0.15 * math.sin(t * 9))
        g.append(f"<path d='M{ex:.1f} {ey:.1f} q{-14 * grow:.1f} {22 * grow:.1f} 0 {30 * grow:.1f} q{14 * grow:.1f} {-8 * grow:.1f} 0 {-30 * grow:.1f} Z' fill='#6fd0ff' stroke='{INK}' stroke-width='5'/>")
    # cara (siempre derecha)
    fy = cy - 5
    sc = max(0.25, a)
    blink = 0.12 if (t % 2.7) < 0.12 or abs(t - 6.1) < 0.06 else 1.0
    look_y = 10 * tense - 6 * rev
    look_x = -6 * tense
    g.append(f"<g transform='translate({cx - 18:.1f},{fy:.1f}) scale(1,{sc:.3f})'>")
    for exo in (-42, 42):
        g.append(f"<circle cx='{exo}' cy='0' r='{30 + 4 * rev:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<g transform='translate({exo + look_x:.1f},{look_y:.1f}) scale(1,{blink})'><circle r='15' fill='{INK}'/>"
                 f"<circle cx='-5' cy='-6' r='5.5' fill='#fff'/></g>")
    if blink < 1:
        for exo in (-42, 42):
            g.append(f"<path d='M{exo - 30} 0 Q{exo} 12 {exo + 30} 0' fill='none' stroke='{INK}' stroke-width='6'/>")
    g.append("<circle cx='-78' cy='42' r='13' fill='#ff8fb1' opacity='0.8'/><circle cx='78' cy='42' r='13' fill='#ff8fb1' opacity='0.8'/>")
    if rev > 0.3:
        g.append(f"<path d='M-34 50 Q0 {90 + 10 * rev:.0f} 34 50 Z' fill='#d6336c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    elif tense > 0.3:
        g.append(f"<ellipse cx='0' cy='60' rx='{12 + 2 * math.sin(t * 8):.1f}' ry='16' fill='#d6336c' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<path d='M-70 -48 L-22 -40 M70 -48 L22 -40' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-26 50 Q0 74 26 50' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    if tense > 0.3:
        g.append(f"<path d='M95 -55 q-12 20 0 28 q12 -8 0 -28 Z' fill='#bdf0ff' stroke='{INK}' stroke-width='4' opacity='{tense:.2f}'/>")
    g.append("</g>")
    return "".join(g), (cx, cy)


def hand(cx, cy, s, tilt):
    """Mano (con manga) que sujeta el vaso por el lado derecho, a media altura."""
    gy = cy + 20 * s
    gx = cx + half_w(20)
    g = [f"<g transform='rotate({tilt:.1f} {cx:.1f} {cy:.1f})'>"]
    # brazo con manga
    g.append(f"<path d='M{gx + 90:.1f} {gy - 62:.1f} L{W + 60} {gy + 40:.1f} L{W + 60} {gy + 190:.1f} L{gx + 90:.1f} {gy + 70:.1f} Z' fill='#ff9f43' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k in (0.35, 0.7):
        x1 = lerp(gx + 90, W + 60, k)
        g.append(f"<line x1='{x1:.1f}' y1='{lerp(gy - 62, gy + 40, k):.1f}' x2='{x1:.1f}' y2='{lerp(gy + 70, gy + 190, k):.1f}' stroke='#e67e22' stroke-width='10'/>")
    g.append(f"<rect x='{gx + 72:.1f}' y='{gy - 70:.1f}' width='40' height='148' rx='14' fill='#fff' stroke='{INK}' stroke-width='7'/>")
    # palma
    g.append(f"<ellipse cx='{gx + 40:.1f}' cy='{gy:.1f}' rx='62' ry='74' fill='#f6c19b' stroke='{INK}' stroke-width='{LW}'/>")
    # pulgar por encima
    g.append(f"<path d='M{gx + 30:.1f} {gy - 50:.1f} Q{gx - 10:.1f} {gy - 105:.1f} {gx - 40:.1f} {gy - 92:.1f}' fill='none' stroke='{INK}' stroke-width='46' stroke-linecap='round'/>")
    g.append(f"<path d='M{gx + 30:.1f} {gy - 50:.1f} Q{gx - 10:.1f} {gy - 105:.1f} {gx - 40:.1f} {gy - 92:.1f}' fill='none' stroke='#f6c19b' stroke-width='30' stroke-linecap='round'/>")
    # cuatro dedos por delante del vaso
    for i, fy in enumerate((-38, -6, 26, 56)):
        L = (54, 62, 58, 46)[i]
        x1, x2 = gx + 30, gx + 30 - L
        g.append(f"<line x1='{x1:.1f}' y1='{gy + fy:.1f}' x2='{x2:.1f}' y2='{gy + fy:.1f}' stroke='{INK}' stroke-width='38' stroke-linecap='round'/>")
        g.append(f"<line x1='{x1:.1f}' y1='{gy + fy:.1f}' x2='{x2:.1f}' y2='{gy + fy:.1f}' stroke='#f6c19b' stroke-width='23' stroke-linecap='round'/>")
        g.append(f"<path d='M{x2 + 2:.1f} {gy + fy - 6:.1f} q-6 6 0 12' fill='none' stroke='#ffe0cc' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def arrows(t, rev):
    """Flechas de aire que empujan la carta hacia arriba (revelación)."""
    if rev <= 0:
        return ""
    g = []
    tip_y = 1548
    for i, xo in enumerate((-150, -75, 0, 75, 150)):
        k = seg(t, REVELACION + 0.06 * i, REVELACION + 0.4 + 0.06 * i)
        if k <= 0:
            continue
        bob = 10 * math.sin(t * 7 + i)
        y0 = lerp(1800, 1700, k) + bob
        y1 = lerp(1760, tip_y, k) + bob + abs(xo) * 0.15
        x = CX + xo
        g.append(f"<g opacity='{k:.2f}'>"
                 f"<path d='M{x - 16} {y0:.1f} L{x - 16} {y1 + 40:.1f} L{x - 36} {y1 + 40:.1f} L{x} {y1:.1f} L{x + 36} {y1 + 40:.1f} L{x + 16} {y1 + 40:.1f} L{x + 16} {y0:.1f} Z' "
                 f"fill='#e9fbff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M{x - 4} {y0 - 10:.1f} L{x - 4} {y1 + 48:.1f}' stroke='#6fd0ff' stroke-width='8' stroke-linecap='round'/></g>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.5)
    ox, oy, s, tilt, tense = state(t)
    bg, wt, wb = background(t, rev, tense)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wt}'/><stop offset='1' stop-color='{wb}'/></linearGradient>"
            f"<radialGradient id='burst'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.95 * rev:.3f}'/>"
            f"<stop offset='0.4' stop-color='#9ff0ff' stop-opacity='{0.6 * rev:.3f}'/><stop offset='1' stop-color='#4fc3f7' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='vig'><stop offset='0.55' stop-color='#000' stop-opacity='0'/><stop offset='1' stop-color='#000' stop-opacity='{0.18 * tense:.3f}'/></radialGradient>")
    z = 1 + 0.2 * seg(t, REVELACION, 8.1)
    zx, zy = CX, 1430
    s_out = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
             f"<g transform='translate({zx},{zy}) scale({z:.4f}) translate({-zx},{-zy})'>", bg]
    # motas de luz flotando
    for mx, my, mr, ph in MOTES:
        yy = (my - t * 25) % 1400 + 150
        s_out.append(f"<circle cx='{mx + 15 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{mr:.1f}' fill='#fff' opacity='{0.35 + 0.25 * math.sin(t * 2 + ph):.2f}'/>")
    # destello y rayos de la revelación
    if rev > 0:
        s_out.append(f"<circle cx='{CX}' cy='1430' r='{lerp(150, 620, rev):.0f}' fill='url(#burst)'/>")
        for i in range(14):
            ang = i * 2 * math.pi / 14 + t * 0.4
            r1, r2 = 300, lerp(320, 700, rev)
            s_out.append(f"<line x1='{CX + r1 * math.cos(ang):.0f}' y1='{1430 + r1 * math.sin(ang):.0f}' x2='{CX + r2 * math.cos(ang):.0f}' y2='{1430 + r2 * math.sin(ang):.0f}' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='{0.55 * rev:.2f}'/>")
    s_out.append(basin(t, rev))
    s_out.append(arrows(t, rev))
    # sombra del vaso en la pared/mesa
    s_out.append(f"<ellipse cx='{CX + ox:.0f}' cy='{TABLE + 6}' rx='{150 - abs(oy):.0f}' ry='16' fill='#000' opacity='0.12'/>")
    gl, (gcx, gcy) = glass(t, ox, oy, s, rev, tense)
    s_out.append(f"<g transform='translate({gcx:.1f},{gcy:.1f}) scale(1.15) translate({-gcx:.1f},{-gcy:.1f})'>")
    s_out.append(f"<g transform='rotate({tilt:.1f} {gcx:.1f} {gcy:.1f})'>{gl}</g>")
    s_out.append(hand(gcx, gcy, s, tilt))
    s_out.append("</g>")
    # líneas de movimiento al voltear
    k = seg(t, 2.8, 3.9)
    if 0.05 < k < 0.95:
        for i, r in enumerate((230, 260, 290)):
            a0 = -0.9 + 1.8 * k - 0.6
            s_out.append(f"<path d='M{CX - r * math.cos(a0):.0f} {CY - r * math.sin(a0) * 0.6:.0f} A{r} {r * 0.6:.0f} 0 0 0 {CX - r * math.cos(a0 + 0.7):.0f} {CY - r * math.sin(a0 + 0.7) * 0.6:.0f}' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.8'/>")
    # chispas de la revelación
    if rev > 0:
        for ang, dist, sz in SPARK:
            d = dist * seg(t, REVELACION, REVELACION + 0.9)
            x = CX + d * math.cos(ang); y = 1430 + d * math.sin(ang) * 0.8
            if y < 1050:
                continue
            r = 16 * sz * (0.7 + 0.3 * math.sin(t * 9 + ang))
            s_out.append(f"<path d='M{x:.0f} {y - r:.0f} L{x + r * 0.3:.0f} {y - r * 0.3:.0f} L{x + r:.0f} {y:.0f} L{x + r * 0.3:.0f} {y + r * 0.3:.0f} L{x:.0f} {y + r:.0f} L{x - r * 0.3:.0f} {y + r * 0.3:.0f} L{x - r:.0f} {y:.0f} L{x - r * 0.3:.0f} {y - r * 0.3:.0f} Z' fill='#ffe066' stroke='{INK}' stroke-width='4'/>")
    s_out.append("</g>")
    s_out.append(f"<rect width='{W}' height='{H}' fill='url(#vig)'/>")
    s_out.append("</svg>")
    return "".join(s_out)
