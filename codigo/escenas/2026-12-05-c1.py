"""Las nutrias marinas a veces duermen agarradas de la mano (de las patas delanteras) para que la
corriente no las separe mientras flotan boca arriba.

Mar tranquilo al anochecer (cielo con luna y estrellas arriba). Dos nutrias marinas originales,
boca arriba, entran flotando desde los lados y se quedan dormidas. La corriente empieza a separarlas
(líneas de corriente, olas)… y en la REVELACION estiran la pata y se agarran de la mano: halo
dorado, reflejo de la luna que se enciende, corazones, se vuelven a juntar y zoom de cámara.
(Discover Magazine «Sea Otters Hold Hands While Sleeping, and They Even Cuddle»; Georgia Aquarium
«Southern sea otter».)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.2    # se agarran de la mano: golpe musical
MUSICA = 5

SC = 0.92            # escala de las nutrias
BASE_Y = 1345        # altura del pecho de las nutrias
PAW = (540, 1130)    # punto donde se agarran

rng = np.random.default_rng(51)
STARS = [(rng.uniform(0, W), rng.uniform(0, 900), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(60)]
BUBBLES = [(rng.uniform(40, 1040), rng.uniform(0, 1), rng.uniform(6, 14), rng.uniform(40, 90)) for _ in range(22)]
KELP = [(-10, 1.0, 0.0), (120, 0.8, 1.3), (960, 0.95, 2.1), (1080, 0.85, 0.7), (470, 0.55, 2.8), (640, 0.6, 1.9)]
HEARTS = [(rng.uniform(-90, 90), rng.uniform(0, 1.2), rng.uniform(18, 30), rng.uniform(0, 6.28)) for _ in range(8)]
SHIMMER = [(rng.uniform(-60, 60), rng.uniform(1100, 1450), rng.uniform(30, 80), rng.uniform(0, 6.28)) for _ in range(18)]


def water_y(x, t):
    return 1402 + 9 * math.sin(x / 85 + t * 2.1) + 5 * math.sin(x / 37 - t * 3.0)


def heart(x, y, s, col, op):
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s / 30:.3f})' opacity='{op:.2f}'>"
            f"<path d='M0 12 C-30 -8 -22 -34 0 -18 C22 -34 30 -8 0 12 Z' fill='{col}' stroke='{INK}' "
            f"stroke-width='6' stroke-linejoin='round'/></g>")


def otter(t, X, Y, s, ph, eyes, reach, rot):
    """Nutria marina original flotando boca arriba (cabeza hacia +x en coords locales).
    s = 1 (mira a la derecha) o -1 (espejo). eyes: 'open' / 'sleep' / 'happy'. reach 0..1 = pata estirada."""
    g = [f"<g transform='translate({X:.1f},{Y:.1f}) scale({s * SC:.3f},{SC:.3f}) rotate({rot:.2f})'>"]
    body, belly, dark = "#7b4e33", "#a7744d", "#5b3824"
    head, face = "#d8b78d", "#efdcbc"
    # cola plana
    g.append(f"<ellipse cx='-285' cy='-4' rx='78' ry='22' transform='rotate({-8 + 4 * math.sin(t * 2 + ph):.1f} -285 -4)' "
             f"fill='{dark}' stroke='{INK}' stroke-width='{LW}'/>")
    # patas traseras (aletas palmeadas que asoman)
    for fx, fy, a in ((-215, -58, -28), (-170, -70, -8)):
        wig = 6 * math.sin(t * 2.6 + ph + fx)
        g.append(f"<g transform='translate({fx},{fy}) rotate({a + wig:.1f})'>"
                 f"<path d='M-14 40 L-26 -22 Q-28 -50 0 -54 Q28 -50 26 -22 L14 40 Z' fill='{dark}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M-10 -40 L-6 -10 M8 -42 L5 -10' stroke='{INK}' stroke-width='4' stroke-linecap='round'/></g>")
    # cuerpo
    g.append(f"<ellipse cx='-55' cy='0' rx='215' ry='82' fill='{body}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='-35' cy='-22' rx='150' ry='42' fill='{belly}'/>")
    for i in range(5):
        g.append(f"<path d='M{-170 + i * 55} -30 q12 -10 24 0' stroke='{dark}' stroke-width='5' fill='none' stroke-linecap='round'/>")
    # brazo que se estira (detrás de la cabeza)
    tx = s * (PAW[0] - X) / SC; ty = (PAW[1] - Y) / SC
    rest = (70, -78)
    px, py = lerp(rest[0], tx, reach), lerp(rest[1], ty, reach)
    if reach > 0.02:
        cx_, cy_ = lerp(70, 90, reach), lerp(-90, -250, reach)
        d = f"M40 -60 Q{cx_:.1f} {cy_:.1f} {px:.1f} {py:.1f}"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='52' stroke-linecap='round'/>")
        g.append(f"<path d='{d}' fill='none' stroke='{body}' stroke-width='36' stroke-linecap='round'/>")
    # cabeza
    hx, hy = 170, -42
    g.append(f"<circle cx='{hx - 48}' cy='{hy - 64}' r='17' fill='{dark}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='{hx + 52}' cy='{hy - 62}' r='17' fill='{dark}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='{hx}' cy='{hy}' r='84' fill='{head}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='{hx}' cy='{hy + 12}' rx='62' ry='56' fill='{face}'/>")
    # ojos
    for ex in (hx - 32, hx + 32):
        ey = hy - 14
        if eyes == "open":
            bl = 1.0 if ((t + ph) % 2.7) > 0.13 else 0.12
            g.append(f"<g transform='translate({ex},{ey}) scale(1,{bl})'><circle r='14' fill='{INK}'/>"
                     f"<circle cx='-5' cy='-5' r='5' fill='#fff'/></g>")
        elif eyes == "wide":
            g.append(f"<g transform='translate({ex},{ey})'><circle r='17' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                     f"<circle cx='{4 * s:.0f}' r='10' fill='{INK}'/><circle cx='{2 * s:.0f}' cy='-4' r='3.5' fill='#fff'/></g>")
        elif eyes == "sleep":
            g.append(f"<path d='M{ex - 14} {ey} Q{ex} {ey + 12} {ex + 14} {ey}' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>")
        else:  # happy
            g.append(f"<path d='M{ex - 14} {ey + 4} Q{ex} {ey - 12} {ex + 14} {ey + 4}' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    if eyes == "happy":
        for ex in (hx - 46, hx + 46):
            g.append(f"<ellipse cx='{ex}' cy='{hy + 14}' rx='13' ry='8' fill='#ff8f9a' opacity='0.8'/>")
    # hocico, nariz, boca y bigotes
    g.append(f"<ellipse cx='{hx}' cy='{hy + 26}' rx='36' ry='24' fill='#f8ecd6' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M{hx - 13} {hy + 12} Q{hx} {hy + 6} {hx + 13} {hy + 12} Q{hx} {hy + 26} {hx - 13} {hy + 12} Z' fill='{INK}'/>")
    g.append(f"<path d='M{hx - 12} {hy + 32} q6 7 12 0 q6 7 12 0' stroke='{INK}' stroke-width='4' fill='none' stroke-linecap='round'/>")
    for side in (-1, 1):
        for k, dy in enumerate((20, 30, 40)):
            g.append(f"<path d='M{hx + side * 30} {hy + dy} q{side * 30} {-6 + k * 6} {side * 62} {-8 + k * 9}' "
                     f"stroke='{INK}' stroke-width='3' fill='none' stroke-linecap='round'/>")
    # patas delanteras
    if reach > 0.02:
        g.append(f"<ellipse cx='{px:.1f}' cy='{py:.1f}' rx='26' ry='22' fill='{body}' stroke='{INK}' stroke-width='7'/>")
    else:
        g.append(f"<ellipse cx='{rest[0]}' cy='{rest[1]}' rx='24' ry='19' fill='{body}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<ellipse cx='30' cy='-72' rx='24' ry='19' fill='{body}' stroke='{INK}' stroke-width='7'/>")
    g.append("</g>")
    return "".join(g)


def kelp(x, s, ph, t, col):
    sw = 18 * math.sin(t * 1.4 + ph)
    pts = [(x + sw * (k / 6) ** 1.5 + 10 * math.sin(k + ph), 1940 - k * 62 * s) for k in range(7)]
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    out = [f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round' stroke-linejoin='round'/>",
           f"<path d='{d}' fill='none' stroke='{col}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/>"]
    for k, (a, b) in enumerate(pts[1:], 1):
        side = 1 if k % 2 else -1
        ang = side * (35 + 8 * math.sin(t * 2 + ph + k))
        out.append(f"<ellipse cx='{a + side * 28:.1f}' cy='{b:.1f}' rx='34' ry='12' transform='rotate({ang:.1f} {a + side * 28:.1f} {b:.1f})' "
                   f"fill='{col}' stroke='{INK}' stroke-width='5'/>")
    return "".join(out)


def frame(t):
    rev = seg(t, 7.15, 7.6)               # golpe de la revelación
    glow = seg(t, 7.2, 8.4)
    drift = seg(t, 5.0, 7.1)              # la corriente las separa
    back = seg(t, 7.35, 8.6)              # se vuelven a juntar
    xa = lerp(10, 292, seg(t, 0, 2.4)) - 70 * drift + 62 * back
    xb = lerp(1070, 788, seg(t, 0, 2.4)) + 70 * drift - 62 * back
    ya = BASE_Y + 9 * math.sin(t * 2.2)
    yb = BASE_Y + 9 * math.sin(t * 2.2 + 1.7)
    reach = seg(t, 6.75, 7.3)
    if t < 2.7:
        eyes = "open"
    elif t < 5.35:
        eyes = "sleep"
    elif t < 7.45:
        eyes = "wide"
    else:
        eyes = "happy"
    eyes_b = eyes if not (2.55 < t < 2.85) else "open"

    top = mix("#1d2a5c", "#26387a", glow); mid = mix("#5b4a8e", "#7a5aa8", glow); low = mix("#e3917a", "#ffc37a", glow)
    sea1 = mix("#3d6fb0", "#4a86c4", glow); sea2 = mix("#21497f", "#2b5a95", glow)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{sea1}'/><stop offset='1' stop-color='{sea2}'/></linearGradient>"
            f"<linearGradient id='front' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#3f86c9', '#4f9ad6', glow)}'/>"
            f"<stop offset='1' stop-color='{mix('#1b3f73', '#21508a', glow)}'/></linearGradient>"
            f"<radialGradient id='moonglow'><stop offset='0' stop-color='#fff6d8' stop-opacity='{0.55 + 0.35 * glow:.2f}'/>"
            f"<stop offset='1' stop-color='#fff6d8' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff3b0' stop-opacity='{0.95 * glow:.2f}'/>"
            f"<stop offset='0.35' stop-color='#ffd25a' stop-opacity='{0.6 * glow:.2f}'/>"
            f"<stop offset='1' stop-color='#ff9f40' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # estrellas
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.45 * math.sin(t * 2.5 + ph)
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff8e0' opacity='{a:.2f}'/>")
    # luna
    mx, my = 900, 965
    s.append(f"<circle cx='{mx}' cy='{my}' r='{lerp(170, 260, glow):.0f}' fill='url(#moonglow)'/>")
    s.append(f"<circle cx='{mx}' cy='{my}' r='62' fill='#fff1c4' stroke='{INK}' stroke-width='7'/>")
    for cx, cy, cr in ((-18, -14, 12), (20, 10, 9), (-6, 24, 7)):
        s.append(f"<circle cx='{mx + cx}' cy='{my + cy}' r='{cr}' fill='#ecd9a0'/>")
    # nubes lejanas
    for i, (cx, cy, sc) in enumerate([(150, 930, 1.2), (620, 990, 0.9)]):
        dx = (t * 12 * (1 + 0.4 * i)) % 1300 - 200
        s.append(f"<g transform='translate({(cx + dx) % 1300 - 150:.0f},{cy}) scale({sc})' opacity='0.9'>"
                 f"<path d='M0 40 Q20 -6 80 8 Q115 -34 170 2 Q230 -12 250 40 Z' fill='{mix('#9a7fb8', '#c7a0c8', glow)}' "
                 f"stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # islote lejano
    s.append(f"<path d='M-20 1090 L40 1040 L90 1052 L150 1010 L215 1050 L270 1090 Z' fill='{mix('#3b3561', '#4a4070', glow)}' "
             f"stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # mar del fondo
    s.append(f"<rect x='0' y='1085' width='{W}' height='{H - 1085}' fill='url(#sea)'/>")
    s.append(f"<line x1='0' y1='1086' x2='{W}' y2='1086' stroke='{INK}' stroke-width='{LW}'/>")
    for ox, oy, ln, ph in SHIMMER:
        a = (0.35 + 0.3 * math.sin(t * 3 + ph)) * (0.7 + 0.6 * glow)
        col = mix("#fff1c4", "#ffd35a", glow)
        s.append(f"<line x1='{mx + ox - ln / 2:.0f}' y1='{oy:.0f}' x2='{mx + ox + ln / 2:.0f}' y2='{oy:.0f}' stroke='{col}' "
                 f"stroke-width='7' stroke-linecap='round' opacity='{a:.2f}'/>")
    for i in range(5):
        yy = 1150 + i * 65
        off = (t * 30 + i * 70) % 160
        s.append(f"<path d='M{-160 + off} {yy} " + " ".join(f"q40 -14 80 0" for _ in range(16)) +
                 f"' stroke='#9fd0f5' stroke-width='5' fill='none' opacity='0.45'/>")

    scene = []
    # halo de la revelación
    scene.append(f"<circle cx='{PAW[0]}' cy='{PAW[1] + 40}' r='{lerp(120, 430, glow):.0f}' fill='url(#halo)'/>")
    # nutrias
    rot_a = 3 * math.sin(t * 1.6) - 4 * drift * (1 - back)
    rot_b = 3 * math.sin(t * 1.6 + 1) - 4 * drift * (1 - back)
    scene.append(otter(t, xb, yb, -1, 1.3, eyes_b, reach, rot_b))
    scene.append(otter(t, xa, ya, 1, 0.0, eyes, reach, rot_a))
    # patas agarradas: destello
    if reach > 0.9:
        k = rev
        for i in range(8):
            a = i * math.pi / 4 + t * 0.6
            r1, r2 = 50 + 10 * k, 50 + 70 * k
            s_ = f"<line x1='{PAW[0] + r1 * math.cos(a):.0f}' y1='{PAW[1] + r1 * math.sin(a):.0f}' x2='{PAW[0] + r2 * math.cos(a):.0f}' " \
                 f"y2='{PAW[1] + r2 * math.sin(a):.0f}' stroke='#fff3b0' stroke-width='9' stroke-linecap='round' opacity='{0.9 * k:.2f}'/>"
            scene.append(s_)
    # agua delantera (tapa la mitad del cuerpo)
    pts = " ".join(f"L{x} {water_y(x, t):.1f}" for x in range(0, 1081, 20))
    scene.append(f"<path d='M0 {water_y(0, t):.1f} {pts} L1080 1960 L0 1960 Z' fill='url(#front)' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # espuma junto a las nutrias
    for X in (xa, xb):
        for dx in (-150, -40, 70):
            dxx = dx if X == xa else -dx
            fx = X + dxx * SC
            scene.append(f"<ellipse cx='{fx:.0f}' cy='{water_y(fx, t) + 4:.0f}' rx='{34 + 6 * math.sin(t * 3 + dx):.0f}' ry='9' fill='#e8f6ff' opacity='0.85'/>")
    # líneas de corriente (tensión)
    cur = seg(t, 5.0, 5.5) * (1 - seg(t, 7.3, 7.8))
    if cur > 0.01:
        for i in range(6):
            yy = 1470 + i * 60
            p = (t * 1.3 + i * 0.37) % 1.0
            for side in (-1, 1):
                x0 = 540 + side * (40 + p * 420)
                scene.append(f"<path d='M{x0:.0f} {yy} q{side * 50} -16 {side * 110} 0' stroke='#f2fbff' stroke-width='8' "
                             f"fill='none' stroke-linecap='round' opacity='{cur * (1 - p) * 0.9:.2f}'/>")
    # algas
    for kx, ks, kp in KELP:
        scene.append(kelp(kx, ks, kp, t, "#6f9a3c" if kx % 2 == 0 else "#86ad4a"))
    # burbujas
    for bx, b0, br, sp in BUBBLES:
        yy = 1930 - ((b0 * 400 + t * sp) % 420)
        scene.append(f"<circle cx='{bx + 8 * math.sin(t * 2 + bx):.0f}' cy='{yy:.0f}' r='{br:.1f}' fill='none' stroke='#d9f1ff' stroke-width='4' opacity='0.7'/>")
    # corazones tras la revelación
    if t > 7.3:
        for hx, d0, hs, ph in HEARTS:
            age = (t - 7.3 - d0 * 0.6)
            if age > 0:
                yy = PAW[1] - 40 - age * 110
                op = clamp(1.2 - age * 0.45)
                if yy > 1020 and op > 0:
                    scene.append(heart(PAW[0] + hx + 20 * math.sin(age * 3 + ph), yy, hs, "#ff6f91", op))
    z = 1 + 0.16 * seg(t, 7.2, 9.2)
    s.append(zoom(540, 1250, z, "".join(scene)))
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>{''.join(s)}</svg>"
