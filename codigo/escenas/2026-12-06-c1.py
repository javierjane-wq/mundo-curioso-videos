"""Vela que se vuelve a encender por el humo: el humo blanco de una vela recién apagada es cera
evaporada (gas inflamable); si le acercas una cerilla, la llama baja por el humo hasta la mecha.

Composición: vela con carita en la mitad de abajo, sobre una mesa de madera; arriba solo la pared
de la habitación de noche (logo y textos).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.2    # la llama salta por el humo hasta la mecha
MUSICA = 2

CX = 540            # centro de la vela
TOP = 1270          # parte de arriba de la cera
WICK = 1218         # punta de la mecha
BASE = 1590         # base de la vela (sobre el plato)
MATCH_Y = 1110      # altura a la que la cerilla toca el humo
JUMP_END = 7.55     # la llama llega a la mecha

rng = np.random.default_rng(12)
MOTES = [(rng.uniform(80, 1000), rng.uniform(1000, 1500), rng.uniform(3, 7), rng.uniform(0, 6.28)) for _ in range(26)]
DOTS = [(rng.uniform(0, W), rng.uniform(0, 1500), rng.uniform(0, 6.28)) for _ in range(40)]


def entrada(t):
    return lerp(260, 0, ease(t / 0.9))


def smoke_x(y, t):
    """x del hilo de humo a la altura y (sube ondulando)."""
    h = WICK - y
    amp = 0.0 if h <= 0 else min(70, 0.09 * h + 0.00012 * h * h)
    return CX + amp * math.sin(h / 55 - t * 2.6)


def flame(x, y, s, t, ph=0.0, col_out="#ff8a1f", col_in="#ffe066"):
    fl = 1 + 0.08 * math.sin(t * 19 + ph) + 0.05 * math.sin(t * 31 + ph)
    sw = 6 * math.sin(t * 7 + ph)
    hgt = 120 * s * fl
    wd = 44 * s
    d = (f"M{x:.1f} {y:.1f} C{x - wd:.1f} {y - 10 * s:.1f} {x - wd * 0.7:.1f} {y - hgt * 0.6:.1f} {x + sw * s:.1f} {y - hgt:.1f} "
         f"C{x + wd * 0.7:.1f} {y - hgt * 0.6:.1f} {x + wd:.1f} {y - 10 * s:.1f} {x:.1f} {y:.1f} Z")
    di = (f"M{x:.1f} {y - 6 * s:.1f} C{x - wd * 0.5:.1f} {y - 12 * s:.1f} {x - wd * 0.35:.1f} {y - hgt * 0.45:.1f} {x + sw * s * 0.6:.1f} {y - hgt * 0.62:.1f} "
          f"C{x + wd * 0.35:.1f} {y - hgt * 0.45:.1f} {x + wd * 0.5:.1f} {y - 12 * s:.1f} {x:.1f} {y - 6 * s:.1f} Z")
    return (f"<path d='{d}' fill='{col_out}' stroke='{INK}' stroke-width='{max(4, 7 * s):.1f}' stroke-linejoin='round'/>"
            f"<path d='{di}' fill='{col_in}'/>"
            f"<ellipse cx='{x:.1f}' cy='{y - 14 * s:.1f}' rx='{9 * s:.1f}' ry='{14 * s:.1f}' fill='#7fc8ff' opacity='0.85'/>")


def candle(t, lit, happy):
    dy = entrada(t)
    sway = 1.5 * math.sin(t * 2.2)
    g = [f"<g transform='translate(0,{dy:.1f}) rotate({sway:.2f},{CX},{BASE})'>"]
    # plato de latón
    g.append(f"<ellipse cx='{CX}' cy='{BASE + 18}' rx='175' ry='42' fill='#d99a2b' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='{CX}' cy='{BASE + 6}' rx='120' ry='24' fill='#f2c14e' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M{CX + 160} {BASE + 10} q60 -10 62 30 q-4 30 -50 26' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    g.append(f"<path d='M{CX + 160} {BASE + 10} q60 -10 62 30 q-4 30 -50 26' fill='none' stroke='#d99a2b' stroke-width='7' stroke-linecap='round'/>")
    # cuerpo de cera
    g.append(f"<path d='M{CX - 85} {TOP + 14} L{CX - 85} {BASE} Q{CX} {BASE + 22} {CX + 85} {BASE} L{CX + 85} {TOP + 14} Z' "
             f"fill='#ff6b6b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='{CX + 40}' y='{TOP + 40}' width='22' height='240' rx='11' fill='#ff9a9a' opacity='0.8'/>")
    # borde superior con gotas de cera
    drip = 6 * seg(t, 0, 10)
    g.append(f"<path d='M{CX - 85} {TOP + 14} Q{CX - 85} {TOP - 4} {CX - 60} {TOP - 6} L{CX + 60} {TOP - 6} Q{CX + 85} {TOP - 4} {CX + 85} {TOP + 14} "
             f"L{CX + 85} {TOP + 50} Q{CX + 70} {TOP + 70} {CX + 62} {TOP + 40} Q{CX + 40} {TOP + 30} {CX + 25} {TOP + 44} "
             f"Q{CX + 15} {TOP + 95 + drip:.1f} {CX} {TOP + 44} Q{CX - 30} {TOP + 30} {CX - 45} {TOP + 50} "
             f"Q{CX - 60} {TOP + 120 + drip:.1f} {CX - 70} {TOP + 40} Q{CX - 80} {TOP + 30} {CX - 85} {TOP + 40} Z' "
             f"fill='#ffd0c4' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='{CX}' cy='{TOP + 2}' rx='70' ry='13' fill='#ffe3da' stroke='{INK}' stroke-width='5'/>")
    # mecha
    wick_col = mix("#3a2a22", "#2a1a14", lit)
    g.append(f"<path d='M{CX} {TOP + 2} Q{CX - 4} {TOP - 25} {CX + 2} {WICK}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
    g.append(f"<path d='M{CX} {TOP + 2} Q{CX - 4} {TOP - 25} {CX + 2} {WICK}' fill='none' stroke='{wick_col}' stroke-width='6' stroke-linecap='round'/>")
    if lit < 0.5 and t > 1.5:
        g.append(f"<circle cx='{CX + 2}' cy='{WICK}' r='6' fill='#ff7a2a' opacity='{0.5 + 0.4 * math.sin(t * 9):.2f}'/>")
    # cara
    ey = TOP + 175
    look_up = seg(t, 1.8, 2.6) * (1 - seg(t, 4.6, 5.2))
    look_r = seg(t, 4.6, 5.2) * (1 - seg(t, 7.2, 7.5))
    lx = 9 * look_r; ly = -11 * look_up - 4 * look_r
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    er = 26 + 6 * happy
    for ex in (-38, 38):
        g.append(f"<ellipse cx='{CX + ex}' cy='{ey}' rx='{er:.1f}' ry='{er * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{CX + ex + lx:.1f}' cy='{ey + ly:.1f}' r='{13 + 3 * happy:.1f}' fill='{INK}'/>"
                     f"<circle cx='{CX + ex + lx - 5:.1f}' cy='{ey + ly - 6:.1f}' r='5' fill='#fff'/>")
    for ex in (-62, 62):
        g.append(f"<ellipse cx='{CX + ex}' cy='{ey + 48}' rx='17' ry='10' fill='#ff3d5a' opacity='0.55'/>")
    my = ey + 62
    if happy > 0.5:
        g.append(f"<path d='M{CX - 30} {my - 4} Q{CX} {my + 40} {CX + 30} {my - 4} Z' fill='#8a1f2c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<ellipse cx='{CX}' cy='{my + 16}' rx='12' ry='7' fill='#ff8fa0'/>")
    elif 1.5 < t < 4.6:
        g.append(f"<ellipse cx='{CX}' cy='{my + 6}' rx='12' ry='15' fill='#8a1f2c' stroke='{INK}' stroke-width='6'/>")
    else:
        g.append(f"<path d='M{CX - 22} {my} Q{CX} {my + 20} {CX + 22} {my}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g), dy


def smoke(t, dy):
    """Hilo de humo: nace al apagarse (1,5 s), sube y se quema en la revelación."""
    if t < 1.45 or t > 8.4:
        return ""
    top = lerp(WICK - 10, 920, seg(t, 1.45, 3.4))
    alpha = 1 - seg(t, 7.3, 8.3)
    burn = seg(t, REVELACION, JUMP_END)
    lo = WICK - 8
    hi = top
    out = []
    for width, col, op in ((34, "#d7dbe6", 0.35), (18, "#f4f6fb", 0.75), (7, "#ffffff", 0.9)):
        pts = []
        y = lo
        while y > hi:
            pts.append(f"{smoke_x(y, t):.1f},{y + dy:.1f}")
            y -= 14
        if len(pts) > 1:
            out.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{col}' stroke-width='{width}' "
                       f"stroke-linecap='round' stroke-linejoin='round' opacity='{op * alpha:.2f}'/>")
    # puntitos de cera evaporada dentro del humo
    vis = seg(t, 2.4, 3.0) * alpha * (1 - burn)
    if vis > 0.02:
        for i in range(9):
            yy = WICK - 30 - ((t * 90 + i * 52) % 420)
            if yy > hi:
                out.append(f"<circle cx='{smoke_x(yy, t) + 6 * math.sin(i * 2 + t * 3):.1f}' cy='{yy + dy:.1f}' r='7' "
                           f"fill='#fff1b8' stroke='#e0b84a' stroke-width='2.5' opacity='{vis:.2f}'/>")
    # bocanadas que se escapan arriba
    for i in range(3):
        k = ((t - 1.6) * 0.45 + i / 3) % 1
        yy = hi - 30 - 140 * k
        out.append(f"<circle cx='{smoke_x(hi, t) + 30 * math.sin(i * 2.1 + t):.1f}' cy='{yy:.1f}' r='{16 + 26 * k:.1f}' "
                   f"fill='#eef1f7' opacity='{0.45 * (1 - k) * alpha * seg(t, 2.0, 2.6):.2f}'/>")
    return "".join(out)


def match(t):
    """Cerilla que entra por la derecha y se acerca al humo, por encima de la vela."""
    k = seg(t, 4.7, 6.7)
    if k <= 0:
        return ""
    tx = lerp(1260, smoke_x(MATCH_Y, 6.7) + 22, k) + 4 * math.sin(t * 5)
    ty = lerp(1130, MATCH_Y, k) + 3 * math.sin(t * 4)
    back = seg(t, 7.7, 8.7)
    tx += 260 * back
    ty += 60 * back
    ang = -18
    g = [f"<g transform='translate({tx:.1f},{ty:.1f}) rotate({ang})'>"]
    g.append(f"<rect x='0' y='-11' width='360' height='22' rx='8' fill='#f3d29a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<line x1='60' y1='-2' x2='300' y2='-2' stroke='#e0b97a' stroke-width='4'/>")
    g.append(f"<ellipse cx='0' cy='0' rx='26' ry='20' fill='#d8323a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='-6' cy='-6' rx='8' ry='5' fill='#ff8a8a'/>")
    g.append("</g>")
    g.append(f"<circle cx='{tx - 8:.1f}' cy='{ty - 30:.1f}' r='70' fill='url(#mglow)'/>")
    g.append(flame(tx - 8, ty - 10, 0.55, t, ph=1.7))
    return "".join(g)


def jumping_fire(t, dy):
    """Bola de fuego que baja por el humo desde la cerilla hasta la mecha."""
    if not (REVELACION - 0.02 <= t <= JUMP_END + 0.05):
        return ""
    k = seg(t, REVELACION, JUMP_END)
    y = lerp(MATCH_Y, WICK, k)
    x = smoke_x(y, t)
    out = []
    # estela de fuego por el camino recorrido
    pts = []
    yy = MATCH_Y
    while yy < y:
        pts.append(f"{smoke_x(yy, t):.1f},{yy + dy:.1f}")
        yy += 12
    pts.append(f"{x:.1f},{y + dy:.1f}")
    if len(pts) > 1:
        out.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='#ff8a1f' stroke-width='30' stroke-linecap='round' opacity='0.75'/>")
        out.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='#ffe066' stroke-width='12' stroke-linecap='round' opacity='0.9'/>")
    out.append(f"<circle cx='{x:.1f}' cy='{y + dy:.1f}' r='110' fill='url(#fglow)'/>")
    out.append(f"<circle cx='{x:.1f}' cy='{y + dy:.1f}' r='34' fill='#ffb02e' stroke='{INK}' stroke-width='7'/>"
               f"<circle cx='{x:.1f}' cy='{y + dy:.1f}' r='18' fill='#fff3a6'/>")
    return "".join(out)


def frame(t):
    blow = seg(t, 1.0, 1.5)
    lit_a = 1 - blow                               # vela encendida al principio
    lit_b = seg(t, JUMP_END - 0.05, JUMP_END + 0.2)  # vuelve a encenderse
    lit = max(lit_a, lit_b)
    burst = seg(t, JUMP_END - 0.1, JUMP_END + 0.25) * (1 - 0.6 * seg(t, 8.2, 9.6))
    happy = seg(t, JUMP_END, JUMP_END + 0.1)
    # luz de la habitación
    light = max(0.55 * lit_a, 0.8 * lit_b) + 0.35 * burst
    top = mix("#141a3a", "#3a2a5a", light); mid = mix("#1f2850", "#6a4a78", light); low = mix("#2c3566", "#b4708a", light)

    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>", "<defs>",
         f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='cglow'><stop offset='0' stop-color='#fff4c2' stop-opacity='{0.85 * lit:.3f}'/>"
         f"<stop offset='0.35' stop-color='#ffb84d' stop-opacity='{0.45 * lit:.3f}'/><stop offset='1' stop-color='#ff8a1f' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='mglow'><stop offset='0' stop-color='#ffe9a0' stop-opacity='0.7'/><stop offset='1' stop-color='#ff9a2e' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='fglow'><stop offset='0' stop-color='#fff3a6' stop-opacity='0.95'/><stop offset='0.5' stop-color='#ffa22e' stop-opacity='0.6'/><stop offset='1' stop-color='#ff6a00' stop-opacity='0'/></radialGradient>",
         f"<linearGradient id='table' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#5a3a2a', '#b8743e', light)}'/><stop offset='1' stop-color='{mix('#3a241a', '#8a5230', light)}'/></linearGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    # papel pintado: puntitos suaves
    for x, y, ph in DOTS:
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='5' fill='#ffffff' opacity='{0.05 + 0.03 * math.sin(t * 1.5 + ph):.3f}'/>")

    z = 1 + 0.15 * seg(t, REVELACION, 9.0)
    s.append(f"<g transform='translate({CX},{1020}) scale({z:.4f}) translate({-CX},{-1020})'>")
    # zócalo de la pared
    s.append(f"<rect x='-20' y='1430' width='{W + 40}' height='40' fill='{mix('#2a2346', '#6a3f5a', light)}' stroke='{INK}' stroke-width='{LW}'/>")
    # mesa
    s.append(f"<path d='M-20 1610 L{W + 20} 1610 L{W + 20} 1960 L-20 1960 Z' fill='url(#table)' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-20' y='1600' width='{W + 40}' height='34' fill='{mix('#6a4632', '#d08a4a', light)}' stroke='{INK}' stroke-width='{LW}'/>")
    for yy in (1700, 1790, 1880):
        s.append(f"<path d='M-20 {yy} Q300 {yy - 12} 560 {yy + 4} T{W + 20} {yy - 6}' fill='none' stroke='{mix('#2e1c14', '#6e3e22', light)}' stroke-width='5' opacity='0.7'/>")
    # brillo de la vela (todo el grupo de la vela, más grande)
    s.append(f"<g transform='translate({CX},{BASE}) scale(1.25) translate({-CX},{-BASE})'>")
    cdy = entrada(t)
    s.append(f"<circle cx='{CX}' cy='{WICK - 50 + cdy:.0f}' r='{lerp(380, 620, burst):.0f}' fill='url(#cglow)'/>")
    # rayos en la revelación
    if burst > 0.02:
        for i in range(14):
            a = i * 360 / 14 + t * 12
            r1, r2 = 150, 150 + 330 * burst
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            s.append(f"<line x1='{CX + r1 * ca:.0f}' y1='{WICK - 60 + r1 * sa:.0f}' x2='{CX + r2 * ca:.0f}' y2='{WICK - 60 + r2 * sa:.0f}' "
                     f"stroke='#ffe58a' stroke-width='14' stroke-linecap='round' opacity='{0.55 * burst:.2f}'/>")
    body, dy = candle(t, lit, happy)
    s.append(body)
    s.append(smoke(t, dy))
    # soplido (líneas de viento desde la izquierda)
    if 0.7 < t < 1.9:
        k = seg(t, 0.7, 1.5)
        fade = 1 - seg(t, 1.5, 1.9)
        for i, oy in enumerate((-40, 0, 40)):
            x0 = lerp(-200, 300, k) - i * 30
            s.append(f"<path d='M{x0:.0f} {WICK - 40 + oy} q90 -30 180 0 t180 0' fill='none' stroke='#dff3ff' stroke-width='12' "
                     f"stroke-linecap='round' opacity='{0.85 * fade:.2f}'/>")
    # llama de la vela
    if lit > 0.02:
        sc = lit * (1 + 0.35 * burst)
        lean = -18 * seg(t, 0.9, 1.4) * (1 - seg(t, 7, 7.1))
        s.append(f"<g transform='rotate({lean:.1f},{CX},{WICK + dy:.1f})'>{flame(CX + 2, WICK + dy, sc * 1.05, t)}</g>")
    s.append(match(t))
    s.append(jumping_fire(t, dy))
    # chispitas en la revelación
    if t > JUMP_END:
        for i in range(12):
            k = ((t - JUMP_END) * 0.7 + i / 12) % 1
            a = i * 2.4
            r = 120 + 260 * k
            s.append(f"<circle cx='{CX + r * math.cos(a):.0f}' cy='{WICK - 60 + r * math.sin(a) * 0.8:.0f}' r='{9 * (1 - k) + 2:.1f}' "
                     f"fill='#ffe58a' stroke='{INK}' stroke-width='3' opacity='{(1 - k):.2f}'/>")
    s.append("</g>")
    # motas de polvo flotando en la luz
    for x, y, r, ph in MOTES:
        yy = y - (t * 18) % 200
        s.append(f"<circle cx='{x + 14 * math.sin(t * 0.8 + ph):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#ffe9b8' opacity='{0.15 + 0.35 * light:.2f}'/>")
    s.append("</g></svg>")
    return "".join(s)
