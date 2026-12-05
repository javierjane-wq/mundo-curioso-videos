"""2026-12-05-c4 · Récords: la fresa más pesada del mundo (289 g) pesa más que un móvil.

0-2,2   una fresita con cara salta a un plato de una balanza; en el otro hay un móvil: gana el móvil.
2,2-4,4 situación normal: la balanza sigue inclinada hacia el móvil.
4,4-7,0 la fresa empieza a hincharse (destellos) y la balanza se va nivelando.
REVELACION: la fresa crece de golpe, la balanza cae hacia su lado, rayos dorados, confeti y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.0    # la fresa gigante vence al móvil: golpe musical
MUSICA = 6

rng = np.random.default_rng(12)
SEEDS = [(-62, -40), (-20, -50), (24, -48), (66, -36), (-84, 2), (-42, 8), (84, 4),
         (-58, 46), (-14, 56), (30, 52), (60, 40), (-26, 88), (14, 90), (0, 18)]
CONFETI = [(rng.uniform(80, 1000), rng.uniform(0, 500), rng.uniform(-200, 200), rng.uniform(0, 6.28),
            ["#ffd23f", "#ff5a7a", "#5ec8ff", "#7ddc5a", "#ffffff"][i % 5]) for i in range(46)]
PLANTAS = [(x, 1290 + 40 * (i % 2)) for i, x in enumerate(range(-40, 1140, 120))]
PIVOT = (540, 1185)
BRAZO = 320
CADENA = 200


def nube(x, y, sc):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc})'>"
            f"<path d='M0 40 Q-10 0 40 -5 Q60 -45 110 -25 Q150 -50 180 -10 Q230 -5 220 40 Z' "
            f"fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def fresa(cx, base_y, s, t, cara):
    """Fresa original con cara. base_y = punta de abajo. s = escala."""
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    sorpresa = cara
    g = [f"<g transform='translate({cx:.1f},{base_y - 115 * s:.1f}) scale({s:.4f})'>"]
    g.append("<ellipse cx='0' cy='118' rx='80' ry='10' fill='#000' opacity='0.18'/>")
    cuerpo = "M0 -70 C60 -98 116 -72 112 -15 C108 40 52 96 0 115 C-52 96 -108 40 -112 -15 C-116 -72 -60 -98 0 -70 Z"
    g.append(f"<path d='{cuerpo}' fill='#e8263c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("<path d='M-80 -50 C-60 -70 -30 -72 -12 -66 C-40 -55 -62 -30 -70 -8 Z' fill='#ff6b78' opacity='0.8'/>")
    for sx, sy in SEEDS:
        g.append(f"<ellipse cx='{sx}' cy='{sy}' rx='4.5' ry='7' fill='#ffe27a' stroke='#a8121f' stroke-width='2'/>")
    # cara
    er = lerp(13, 17, sorpresa)
    for ex in (-34, 34):
        g.append(f"<g transform='translate({ex},-14) scale(1,{blink})'>"
                 f"<ellipse rx='{er:.1f}' ry='{er * 1.15:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='2' cy='2' r='{er * 0.6:.1f}' fill='{INK}'/><circle cx='-2' cy='-4' r='3.5' fill='#fff'/></g>")
    g.append("<ellipse cx='-60' cy='16' rx='14' ry='8' fill='#ff9aa6' opacity='0.85'/>")
    g.append("<ellipse cx='60' cy='16' rx='14' ry='8' fill='#ff9aa6' opacity='0.85'/>")
    if sorpresa > 0.5:
        g.append(f"<path d='M-22 18 Q0 58 22 18 Z' fill='#7a1020' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                 "<path d='M-12 34 Q0 46 12 34 Q0 30 -12 34 Z' fill='#ff7f8f'/>")
    else:
        g.append(f"<path d='M-18 22 Q0 38 18 22' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # cáliz verde (sépalos) y rabito
    sway = 6 * math.sin(t * 3.2)
    g.append(f"<g transform='translate(0,-76) rotate({sway:.1f})'>")
    for a in (-75, -40, -8, 25, 58, 90):
        g.append(f"<g transform='rotate({a})'><path d='M0 -4 Q26 -18 56 4 Q26 14 0 6 Z' fill='#3fae3a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    g.append(f"<path d='M0 -2 Q4 -30 14 -44' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
             f"<path d='M0 -2 Q4 -30 14 -44' fill='none' stroke='#4c9a2a' stroke-width='7' stroke-linecap='round'/>")
    g.append("</g></g>")
    return "".join(g)


def movil(cx, base_y, t):
    """Teléfono genérico (sin marcas) de pie sobre el plato."""
    w, h = 116, 220
    x, y = cx - w / 2, base_y - h
    brillo = 0.55 + 0.25 * math.sin(t * 4)
    return (f"<g><rect x='{x:.1f}' y='{y:.1f}' width='{w}' height='{h}' rx='22' fill='#2d3240' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='{x + 12:.1f}' y='{y + 22:.1f}' width='{w - 24}' height='{h - 44}' rx='10' fill='url(#pantalla)'/>"
            f"<circle cx='{cx - 14:.1f}' cy='{y + 80:.1f}' r='16' fill='#ffd23f' opacity='{brillo:.2f}'/>"
            f"<rect x='{cx + 6:.1f}' y='{y + 120:.1f}' width='26' height='26' rx='7' fill='#7ddc5a'/>"
            f"<rect x='{cx - 32:.1f}' y='{y + 120:.1f}' width='26' height='26' rx='7' fill='#ff7a45'/>"
            f"<rect x='{cx - 14:.1f}' y='{y + 9:.1f}' width='28' height='6' rx='3' fill='#151820'/></g>")


def plato(px, py):
    return (f"<path d='M{px - 135:.1f} {py:.1f} Q{px:.1f} {py + 70:.1f} {px + 135:.1f} {py:.1f} Z' fill='#f2b632' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<rect x='{px - 140:.1f}' y='{py - 8:.1f}' width='280' height='16' rx='8' fill='#ffd45e' stroke='{INK}' stroke-width='6'/>")


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.4)
    # tamaño de la fresa: normal -> se hincha -> gigante en la revelación
    s = 0.62 + 0.25 * seg(t, 4.5, 6.9) + 0.02 * math.sin(t * 9) * seg(t, 4.5, 5.0) * (1 - seg(t, 6.9, 7.0))
    if t >= REVELACION:
        s = lerp(0.85, 1.22, ease((t - REVELACION) / 0.35)) * (1 + 0.06 * math.sin(math.pi * clamp((t - REVELACION) / 0.5)))
    # ángulo de la balanza (positivo = baja el lado derecho, el de la fresa)
    if t < REVELACION:
        ang = -12 + 1.2 * math.sin(t * 2.4) * (1 - seg(t, 4.4, 5)) + 8 * seg(t, 4.6, 6.9) + 1.5 * math.sin(t * 7) * seg(t, 5, 6.9)
        ang += 3 * math.exp(-4 * max(0, t - 1.35)) * math.sin(14 * max(0, t - 1.35)) * (t > 1.35)
    else:
        d = t - REVELACION
        ang = 14 + (-3.5 - 14) * math.exp(-5 * d) * math.cos(10 * d)
    th = math.radians(ang)
    lx, ly = PIVOT[0] - BRAZO * math.cos(th), PIVOT[1] - BRAZO * math.sin(th)
    rx, ry = PIVOT[0] + BRAZO * math.cos(th), PIVOT[1] + BRAZO * math.sin(th)
    lpy, rpy = ly + CADENA, ry + CADENA

    dia = rev
    defs = (f"<linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#5fb4f0', '#5aa8ff', dia)}'/>"
            f"<stop offset='0.6' stop-color='{mix('#a9dcff', '#ffe6a6', dia)}'/><stop offset='1' stop-color='{mix('#d8f1ff', '#fff1c9', dia)}'/></linearGradient>"
            "<linearGradient id='pantalla' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#5ec8ff'/><stop offset='1' stop-color='#8a5cff'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff6c4' stop-opacity='{0.95 * rev:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffd23f' stop-opacity='{0.55 * rev:.3f}'/><stop offset='1' stop-color='#ffb020' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='sol'><stop offset='0' stop-color='#fff8d0'/><stop offset='1' stop-color='#ffe066' stop-opacity='0'/></radialGradient>")
    s_ = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
          f"<rect width='{W}' height='{H}' fill='url(#cielo)'/>"]
    # sol y nubes (arriba, tranquilo)
    s_.append("<circle cx='975' cy='990' r='170' fill='url(#sol)' opacity='0.7'/>")
    s_.append(f"<circle cx='975' cy='990' r='70' fill='#ffe066' stroke='{INK}' stroke-width='7'/>")
    for i, (cx, cy, sc) in enumerate([(120, 420, 1.1), (560, 700, 0.9), (300, 900, 1.2), (820, 860, 0.8)]):
        dx = (t * (10 + 5 * i)) % 1300 - 150
        s_.append(nube((cx + dx) % 1350 - 200, cy, sc))

    esc = []
    # colinas y filas de fresales
    esc.append(f"<path d='M0 1150 Q270 1060 560 1130 T1080 1110 L1080 1920 L0 1920 Z' fill='#8fd16a' stroke='{INK}' stroke-width='{LW}'/>")
    esc.append(f"<path d='M0 1250 Q300 1190 620 1240 T1080 1230 L1080 1920 L0 1920 Z' fill='#6cbf4c' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (px, py) in enumerate(PLANTAS):
        sw = 4 * math.sin(t * 2 + i)
        esc.append(f"<g transform='translate({px},{py}) rotate({sw:.1f})'>"
                   f"<ellipse cx='0' cy='0' rx='62' ry='38' fill='#3f9a3a' stroke='{INK}' stroke-width='6'/>"
                   f"<ellipse cx='-26' cy='-14' rx='26' ry='16' fill='#5cbc4a'/>"
                   f"<path d='M14 10 C26 6 36 14 30 28 C26 36 18 36 14 28 C8 18 8 12 14 10 Z' fill='#e8263c' stroke='{INK}' stroke-width='4'/>"
                   f"<path d='M-30 16 C-20 12 -12 20 -16 32 C-20 40 -28 40 -32 32 C-36 24 -36 18 -30 16 Z' fill='#e8263c' stroke='{INK}' stroke-width='4'/></g>")
    # mesa de madera
    esc.append(f"<rect x='-20' y='1640' width='1120' height='300' fill='#c98a4b' stroke='{INK}' stroke-width='{LW}'/>")
    esc.append(f"<rect x='-20' y='1640' width='1120' height='34' fill='#e0a466' stroke='{INK}' stroke-width='6'/>")
    for yy in (1740, 1830):
        esc.append(f"<line x1='0' y1='{yy}' x2='1080' y2='{yy}' stroke='#9a6233' stroke-width='6'/>")
    for xx, yy in ((200, 1700), (640, 1790), (900, 1880)):
        esc.append(f"<line x1='{xx}' y1='{yy}' x2='{xx}' y2='{yy + 40}' stroke='#9a6233' stroke-width='5'/>")
    # halo y rayos de la revelación
    hx, hy = rx, rpy - 115 * s
    if rev > 0:
        esc.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='{lerp(100, 480, rev):.0f}' fill='url(#halo)'/>")
        rot = t * 25
        rays = "".join(f"<path d='M0 0 L{560 * math.cos(math.radians(a - 5)):.0f} {560 * math.sin(math.radians(a - 5)):.0f} "
                       f"L{560 * math.cos(math.radians(a + 5)):.0f} {560 * math.sin(math.radians(a + 5)):.0f} Z' fill='#fff2a8'/>"
                       for a in range(0, 360, 30))
        esc.append(f"<g transform='translate({hx:.0f},{hy:.0f}) rotate({rot:.1f})' opacity='{0.45 * rev:.2f}'>{rays}</g>")
    # balanza: base y columna
    px, py = PIVOT
    esc.append(f"<path d='M{px - 130} 1650 L{px - 80} 1585 L{px + 80} 1585 L{px + 130} 1650 Z' fill='#d9992a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    esc.append(f"<rect x='{px - 20}' y='{py}' width='40' height='405' rx='10' fill='#f2b632' stroke='{INK}' stroke-width='{LW}'/>")
    # brazo
    esc.append(f"<g transform='translate({px},{py}) rotate({ang:.2f})'>"
               f"<rect x='{-BRAZO - 18}' y='-14' width='{2 * BRAZO + 36}' height='28' rx='14' fill='#ffc93c' stroke='{INK}' stroke-width='{LW}'/>"
               f"<circle cx='{-BRAZO}' cy='0' r='14' fill='#d9992a' stroke='{INK}' stroke-width='6'/>"
               f"<circle cx='{BRAZO}' cy='0' r='14' fill='#d9992a' stroke='{INK}' stroke-width='6'/></g>")
    esc.append(f"<path d='M{px} {py - 70} L{px - 16} {py - 10} L{px + 16} {py - 10} Z' fill='#d9992a' stroke='{INK}' stroke-width='6' stroke-linejoin='round' "
               f"transform='rotate({ang:.2f},{px},{py})'/>")
    esc.append(f"<circle cx='{px}' cy='{py}' r='26' fill='#ffd45e' stroke='{INK}' stroke-width='{LW}'/>")
    # cadenas
    for ex, ey, pyy in ((lx, ly, lpy), (rx, ry, rpy)):
        for dx in (-125, 125):
            esc.append(f"<line x1='{ex:.1f}' y1='{ey:.1f}' x2='{ex + dx:.1f}' y2='{pyy:.1f}' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
                       f"<line x1='{ex:.1f}' y1='{ey:.1f}' x2='{ex + dx:.1f}' y2='{pyy:.1f}' stroke='#b8bcc4' stroke-width='4' stroke-dasharray='10 8'/>")
    # plato izquierdo con el móvil
    esc.append(movil(lx, lpy - 6, t))
    esc.append(plato(lx, lpy))
    # fresa: entra saltando desde la derecha (0-1,35 s) hasta el plato derecho
    k = seg(t, 0, 1.35)
    if t < 1.35:
        fx = lerp(1010, rx, k)
        hop = abs(math.sin(k * math.pi * 3)) * 120 * (1 - k * 0.5)
        fy = lerp(1640, rpy - 6, k) - hop
    else:
        fx, fy = rx, rpy - 6
        fy -= 6 * abs(math.sin(t * 3)) * (1 - seg(t, 4.4, 4.8))   # pequeños botecitos
    esc.append(plato(rx, rpy))
    cara = seg(t, 5.2, 5.6)
    esc.append(fresa(fx, fy, s, t, cara))
    # destellos mientras crece
    if 4.6 < t < 7.6:
        for i in range(6):
            a = t * 2.2 + i * 1.05
            rr = 140 * s + 40 + 15 * math.sin(t * 6 + i)
            sx, sy = fx + rr * math.cos(a), fy - 115 * s + rr * math.sin(a)
            sc = 0.6 + 0.4 * abs(math.sin(t * 7 + i))
            esc.append(f"<path d='M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6 Z' transform='translate({sx:.0f},{sy:.0f}) scale({sc:.2f})' "
                       f"fill='#fff6a8' stroke='{INK}' stroke-width='3'/>")
    # confeti
    if t > REVELACION:
        d = t - REVELACION
        for cx, cy, vx, ph, col in CONFETI:
            x = cx + vx * d * 0.6 + 30 * math.sin(d * 4 + ph)
            y = 1000 + cy * 0.6 + 260 * d
            if y < 1900:
                esc.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='18' height='10' rx='3' fill='{col}' stroke='{INK}' stroke-width='2' "
                           f"transform='rotate({(d * 300 + ph * 60) % 360:.0f},{x:.0f},{y:.0f})'/>")
    z = 1 + 0.16 * seg(t, REVELACION, REVELACION + 1.2) + 0.02 * seg(t, 0, REVELACION)
    s_.append(zoom(780, 1330, z, "".join(esc)))
    # destello blanco
    fl = clamp(1 - (t - REVELACION) / 0.35) if t >= REVELACION else 0
    if fl > 0:
        s_.append(f"<rect width='{W}' height='{H}' fill='#fff' opacity='{0.6 * fl:.2f}'/>")
    s_.append("</svg>")
    return "".join(s_)
