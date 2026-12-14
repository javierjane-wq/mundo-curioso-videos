"""2026-12-14-c3 · Inventos: el primer ratón de ordenador (prototipo de Engelbart y Bill English, SRI,
1963-1964) era un bloque de MADERA con dos ruedas de metal perpendiculares y un solo botón.

Un ratón moderno de plástico, con ojos, entra deslizándose por la alfombrilla de un escritorio
y mueve el cursor del monitor; hace clic. Después el reloj de la pared gira hacia atrás, la
habitación se vuelve sepia y el ratón tiembla... y en la REVELACION, con un destello, se convierte
en un bloque de madera con un botón rojo y dos ruedas de metal; el monitor pasa a ser una
pantalla antigua verde, la pared se vuelve naranja años 60 y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.0    # destello: el ratón se convierte en el bloque de madera
MUSICA = 8

rng = np.random.default_rng(1964)
MOTES = [(rng.uniform(0, W), rng.uniform(0, 1900), rng.uniform(3, 6), rng.uniform(12, 30), rng.uniform(0, 6.28)) for _ in range(34)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(170, 300), rng.uniform(7, 13), rng.uniform(0, 1)) for _ in range(18)]
DOTS = [(x, y) for y in range(80, 1300, 120) for x in range(60 + (y // 120 % 2) * 60, W, 120)]

MX, MY = 400, 1560          # posición final del ratón


def mouse_pos(t):
    """Entra desde la izquierda (0-1,8 s) y luego da vueltecitas por la alfombrilla."""
    x = lerp(40, MX, seg(t, 0, 1.8))
    y = MY
    k = seg(t, 2.0, 2.5) * (1 - seg(t, 5.6, 6.2))
    x += 55 * math.sin((t - 2.0) * 2.4) * k
    y += 28 * math.sin((t - 2.0) * 4.8) * k
    return x, y


def cable(x, y, t, wood):
    """Cable-cola: sale del ratón y va ondulando hasta el monitor."""
    wig = 18 * math.sin(t * 5)
    col = "#5a4a40" if wood else "#e8ecf3"
    d = (f"M{x:.1f} {y - 150:.1f} C{x + 10 + wig:.1f} {y - 260:.1f} {x + 180 - wig:.1f} {y - 230:.1f} "
         f"{x + 240:.1f} {y - 280:.1f} S 700 1300 760 1330")
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
            f"<path d='{d}' fill='none' stroke='{col}' stroke-width='12' stroke-linecap='round'/>")


def face(t, y0, sc=1.0, look=0.0):
    blink = 0.12 if (t % 2.9) < 0.13 or abs(t - 5.4) < 0.07 else 1.0
    g = []
    for ex in (-46, 46):
        g.append(f"<ellipse cx='{ex * sc:.1f}' cy='{y0:.1f}' rx='{30 * sc:.1f}' ry='{36 * sc * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex * sc + look:.1f}' cy='{y0 + 6:.1f}' r='{17 * sc:.1f}' fill='{INK}'/>"
                     f"<circle cx='{ex * sc + look - 6:.1f}' cy='{y0 - 3:.1f}' r='{6 * sc:.1f}' fill='#fff'/>")
    g.append(f"<ellipse cx='{-82 * sc:.1f}' cy='{y0 + 42:.1f}' rx='16' ry='10' fill='#ff9aa8' opacity='0.8'/>")
    g.append(f"<ellipse cx='{82 * sc:.1f}' cy='{y0 + 42:.1f}' rx='16' ry='10' fill='#ff9aa8' opacity='0.8'/>")
    g.append(f"<path d='M{-24 * sc:.1f} {y0 + 48:.1f} Q0 {y0 + 74:.1f} {24 * sc:.1f} {y0 + 48:.1f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    return "".join(g)


def modern_mouse(t, click):
    body = "M0 -160 C95 -160 122 -60 120 30 C117 122 72 165 0 165 C-72 165 -117 122 -120 30 C-122 -60 -95 -160 0 -160 Z"
    g = [f"<ellipse cx='12' cy='178' rx='130' ry='26' fill='#000' opacity='0.22'/>",
         f"<path d='{body}' fill='#f6f8fc' stroke='{INK}' stroke-width='{LW}'/>",
         f"<path d='M120 30 C117 122 72 165 0 165 C40 140 88 100 96 20 Z' fill='#d4dbe7'/>",
         f"<path d='{body}' fill='none' stroke='{INK}' stroke-width='{LW}'/>"]
    # botón izquierdo (se oscurece al hacer clic)
    g.append(f"<path d='M0 -158 C-90 -158 -114 -80 -116 -30 Q-60 -40 0 -36 Z' fill='{mix('#f6f8fc', '#9fc4ff', click)}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M0 -158 L0 -36 M-116 -30 Q-60 -42 0 -36 Q60 -42 116 -30' fill='none' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='-13' y='-136' width='26' height='58' rx='13' fill='#5b6472' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<line x1='-13' y1='{-118 + 10 * math.sin(t * 6):.1f}' x2='13' y2='{-118 + 10 * math.sin(t * 6):.1f}' stroke='#9aa4b4' stroke-width='4'/>")
    g.append(f"<path d='M-70 -120 Q-60 -140 -40 -146' fill='none' stroke='#fff' stroke-width='9' stroke-linecap='round'/>")
    g.append(face(t, 40, 1.0, 4 * math.sin(t * 1.3)))
    return "".join(g)


def wood_mouse(t):
    g = [f"<ellipse cx='10' cy='205' rx='165' ry='28' fill='#000' opacity='0.25'/>"]
    # cara frontal (grosor del bloque) con las dos ruedas de metal asomando
    g.append(f"<path d='M-140 90 L140 90 L140 170 Q140 186 124 186 L-124 186 Q-140 186 -140 170 Z' fill='#9a5f2c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    rot = t * 160
    # rueda vista de frente (gira) y rueda vista de canto (perpendicular)
    g.append(f"<g transform='translate(-62,178)'><circle r='30' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>"
             f"<g transform='rotate({rot:.1f})'><line x1='-24' y1='0' x2='24' y2='0' stroke='{INK}' stroke-width='5'/>"
             f"<line x1='0' y1='-24' x2='0' y2='24' stroke='{INK}' stroke-width='5'/></g><circle r='7' fill='{INK}'/></g>")
    g.append(f"<g transform='translate(70,178)'><ellipse rx='9' ry='30' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>"
             f"<line x1='0' y1='-22' x2='0' y2='22' stroke='#8a929e' stroke-width='3'/></g>")
    g.append(f"<path d='M-140 140 L140 140' stroke='{INK}' stroke-width='5' opacity='0.35'/>")
    # cara de arriba (madera con vetas)
    g.append(f"<rect x='-140' y='-160' width='280' height='250' rx='26' fill='#d79a5a' stroke='{INK}' stroke-width='{LW}'/>")
    for i, yy in enumerate((-120, -70, -20, 30)):
        w = 10 * math.sin(i * 1.7)
        g.append(f"<path d='M-118 {yy + w:.1f} C-60 {yy - 16:.1f} -20 {yy + 18:.1f} 40 {yy:.1f} S 100 {yy - 12:.1f} 118 {yy + 4:.1f}' fill='none' stroke='#a8682f' stroke-width='5' stroke-linecap='round' opacity='0.8'/>")
    g.append(f"<ellipse cx='-80' cy='-30' rx='14' ry='9' fill='none' stroke='#a8682f' stroke-width='4'/>")
    # botón rojo (uno solo)
    g.append(f"<rect x='52' y='-148' width='68' height='48' rx='12' fill='#e5413b' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='62' y='-142' width='30' height='10' rx='5' fill='#ff9a8f'/>")
    g.append(face(t, 10, 1.0, 0))
    return "".join(g)


def monitor(t, cx, cy, retro):
    """Monitor sobre la mesa; el cursor sigue al ratón."""
    sx0, sy0, sw, sh = 655, 1010, 360, 250
    g = [f"<rect x='800' y='1250' width='70' height='80' fill='#7d8796' stroke='{INK}' stroke-width='{LW}'/>",
         f"<ellipse cx='835' cy='1335' rx='110' ry='22' fill='#8d97a6' stroke='{INK}' stroke-width='{LW}'/>",
         f"<rect x='{sx0 - 28}' y='{sy0 - 28}' width='{sw + 56}' height='{sh + 56}' rx='26' fill='{mix('#3b4250', '#c9b48a', retro)}' stroke='{INK}' stroke-width='{LW}'/>"]
    scr = mix("#58a9f5", "#0d2412", retro)
    g.append(f"<rect x='{sx0}' y='{sy0}' width='{sw}' height='{sh}' rx='10' fill='{scr}' stroke='{INK}' stroke-width='6'/>")
    if retro < 0.5:
        g.append(f"<path d='M{sx0} {sy0 + sh - 70} Q{sx0 + 120} {sy0 + sh - 130} {sx0 + sw} {sy0 + sh - 60} L{sx0 + sw} {sy0 + sh} L{sx0} {sy0 + sh} Z' fill='#7fd66b' opacity='0.9'/>")
        for i, c in enumerate(("#ffd23f", "#ff7a45", "#ffffff")):
            g.append(f"<rect x='{sx0 + 22}' y='{sy0 + 20 + i * 52}' width='40' height='40' rx='9' fill='{c}' stroke='{INK}' stroke-width='4'/>")
        g.append(f"<rect x='{sx0 + 150}' y='{sy0 + 40}' width='150' height='100' rx='10' fill='#ffffff' stroke='{INK}' stroke-width='4' opacity='{0.9 * seg(t, 3.0, 3.2):.2f}'/>")
    else:
        for i in range(0, sh, 12):
            g.append(f"<line x1='{sx0 + 6}' y1='{sy0 + i}' x2='{sx0 + sw - 6}' y2='{sy0 + i}' stroke='#1d4a24' stroke-width='3'/>")
        for i in range(4):
            ww = [180, 120, 220, 90][i] * seg(t, 7.2 + i * 0.25, 7.6 + i * 0.25)
            g.append(f"<rect x='{sx0 + 26}' y='{sy0 + 30 + i * 46}' width='{ww:.0f}' height='18' rx='4' fill='#5dff7a' opacity='0.85'/>")
    # cursor: posición del ratón llevada a la pantalla
    px = sx0 + clamp((cx + 240) / 900) * (sw - 40) + 10
    py = sy0 + clamp((cy - 1480) / 160) * (sh - 60) + 20
    if retro < 0.5:
        g.append(f"<path d='M{px:.1f} {py:.1f} l0 38 l10 -10 l8 18 l8 -4 l-8 -17 l14 0 Z' fill='#fff' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    else:
        g.append(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='9' fill='#a8ffb6'/>"
                 f"<circle cx='{px:.1f}' cy='{py:.1f}' r='20' fill='#5dff7a' opacity='0.35'/>")
    # brillo del cristal
    g.append(f"<path d='M{sx0 + 14} {sy0 + 14} L{sx0 + 70} {sy0 + 14} L{sx0 + 14} {sy0 + 70} Z' fill='#fff' opacity='0.18'/>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.35)
    sepia = seg(t, 5.2, 6.8) * (1 - rev)
    wall_t = mix(mix("#8ed6e6", "#d9c3a0", sepia), "#ffcf7a", rev)
    wall_b = mix(mix("#c7ecdf", "#e8d8bb", sepia), "#ff9f5a", rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_t}'/><stop offset='1' stop-color='{wall_b}'/></linearGradient>",
         "<radialGradient id='halo'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.95'/><stop offset='0.5' stop-color='#ffd76a' stop-opacity='0.55'/><stop offset='1' stop-color='#ffb03a' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    # papel pintado suave (rombos)
    dcol = mix(mix("#ffffff", "#fff4e0", sepia), "#ffe3a8", rev)
    for x, y in DOTS:
        s.append(f"<path d='M{x} {y - 14} L{x + 10} {y} L{x} {y + 14} L{x - 10} {y} Z' fill='{dcol}' opacity='0.35'/>")
    cx, cy = mouse_pos(t)
    z = 1 + 0.18 * seg(t, REVELACION, 9.6)
    body = []
    # rayos dorados en la revelación (detrás de todo lo de la mesa)
    if rev > 0:
        ang0 = t * 18
        rays = "".join(f"<path d='M0 0 L{1400 * math.cos(math.radians(a + ang0)):.0f} {1400 * math.sin(math.radians(a + ang0)):.0f} "
                       f"L{1400 * math.cos(math.radians(a + ang0 + 9)):.0f} {1400 * math.sin(math.radians(a + ang0 + 9)):.0f} Z' fill='#fff6c8'/>"
                       for a in range(0, 360, 24))
        body.append(f"<g transform='translate({cx:.0f},{cy:.0f})' opacity='{0.35 * rev:.2f}'>{rays}</g>")
    # reloj de pared (gira hacia atrás entre 5 y 7 s)
    clk_x, clk_y = 470, 1135
    back = seg(t, 5.0, 7.0)
    hm = -90 + 360 * t / 60 - 2200 * back
    hh = 60 - 300 * back
    s_clock = (f"<g transform='translate({clk_x},{clk_y})'><circle r='92' fill='{mix('#fff8ec', '#fff2d6', rev)}' stroke='{INK}' stroke-width='{LW}'/>"
               f"<circle r='74' fill='none' stroke='{mix('#e9524a', '#7a5230', rev)}' stroke-width='8'/>"
               + "".join(f"<circle cx='{58 * math.cos(math.radians(a)):.1f}' cy='{58 * math.sin(math.radians(a)):.1f}' r='6' fill='{INK}'/>" for a in range(0, 360, 30))
               + f"<line x1='0' y1='0' x2='{40 * math.cos(math.radians(hh)):.1f}' y2='{40 * math.sin(math.radians(hh)):.1f}' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
               f"<line x1='0' y1='0' x2='{60 * math.cos(math.radians(hm)):.1f}' y2='{60 * math.sin(math.radians(hm)):.1f}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
               f"<circle r='10' fill='#e9524a' stroke='{INK}' stroke-width='4'/></g>")
    body.append(s_clock)
    # mesa de madera
    top = mix(mix("#f0bf86", "#e2c49a", sepia), "#e8a865", rev)
    front = mix(mix("#c98a52", "#b99a74", sepia), "#b8743c", rev)
    body.append(f"<path d='M-20 1290 L1100 1290 L1100 1760 L-20 1760 Z' fill='{top}' stroke='{INK}' stroke-width='{LW}'/>")
    for yy in (1370, 1470, 1590, 1700):
        body.append(f"<path d='M0 {yy} Q300 {yy - 14} 540 {yy} T1080 {yy - 6}' fill='none' stroke='{front}' stroke-width='5' opacity='0.55'/>")
    body.append(f"<rect x='-20' y='1760' width='1120' height='200' fill='{front}' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(f"<rect x='300' y='1800' width='480' height='90' rx='16' fill='{mix(front, '#000000', 0.12)}' stroke='{INK}' stroke-width='7'/>")
    body.append(f"<rect x='500' y='1832' width='80' height='22' rx='11' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    # planta en maceta (se balancea)
    sway = 6 * math.sin(t * 2.2)
    body.append(f"<g transform='translate(110,1330) rotate({sway:.1f})'>"
                f"<path d='M0 -20 C-70 -90 -90 -170 -40 -230 C-20 -160 -10 -90 0 -20 Z' fill='#3fb36b' stroke='{INK}' stroke-width='7'/>"
                f"<path d='M0 -20 C60 -80 100 -150 70 -220 C30 -160 10 -100 0 -20 Z' fill='#56c97c' stroke='{INK}' stroke-width='7'/>"
                f"<path d='M0 -20 C-10 -110 10 -190 0 -260 C30 -190 20 -100 0 -20 Z' fill='#2f9e5a' stroke='{INK}' stroke-width='7'/></g>")
    body.append(f"<path d='M50 1300 L170 1300 L155 1390 L65 1390 Z' fill='{mix('#ff7a45', '#c95a2a', rev)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    body.append(f"<rect x='40' y='1288' width='140' height='28' rx='8' fill='{mix('#ff9a66', '#d96a3a', rev)}' stroke='{INK}' stroke-width='7'/>")
    # monitor
    body.append(monitor(t, cx, cy, rev))
    # alfombrilla
    body.append(f"<rect x='120' y='1340' width='560' height='390' rx='40' fill='{mix(mix('#3f6fd8', '#8a7a68', sepia), '#3f8a5a', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(f"<rect x='145' y='1365' width='510' height='340' rx='30' fill='none' stroke='#ffffff' stroke-width='4' stroke-dasharray='18 14' opacity='0.45'/>")
    # cable
    body.append(cable(cx, cy, t, rev > 0.5))
    # ondas de clic
    for tc in (3.0, 3.7, 4.4):
        k = clamp((t - tc) / 0.5)
        if 0 < k < 1:
            body.append(f"<circle cx='{cx - 50:.0f}' cy='{cy - 110:.0f}' r='{30 + 70 * k:.0f}' fill='none' stroke='#ffffff' stroke-width='{8 * (1 - k):.1f}'/>")
    click = max(max(0.0, 1 - abs(t - tc) / 0.15) for tc in (3.0, 3.7, 4.4))
    # el ratón
    shake = 10 * math.sin(t * 60) * seg(t, 6.0, 6.9) * (1 - rev)
    hop = -abs(14 * math.sin(t * 9)) * (1 - seg(t, 1.6, 1.9))
    tilt = 3 * math.sin(t * 2) + shake * 0.4
    if t < REVELACION:
        body.append(f"<g transform='translate({cx + shake:.1f},{cy + hop:.1f}) rotate({tilt:.1f})'>{modern_mouse(t, click)}</g>")
    else:
        sc = rebote(t, REVELACION, 0.55)
        body.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{lerp(120, 330, rev):.0f}' fill='url(#halo)'/>")
        body.append(f"<g transform='translate({cx:.1f},{cy + 4 * math.sin(t * 4):.1f}) scale({max(sc, 0.01):.3f})'>{wood_mouse(t)}</g>")
    # chispas que giran antes del cambio
    sp = seg(t, 5.8, 6.6) * (1 - seg(t, 7.6, 8.4))
    if sp > 0:
        for a0, r0, sz, ph in SPARK:
            a = a0 + t * 3.2
            r = r0 * (1 - 0.45 * seg(t, 6.2, 7.0)) + 60 * seg(t, 7.0, 8.0)
            x = cx + r * math.cos(a); y = cy + r * 0.8 * math.sin(a)
            s4 = sz * (0.8 + 0.4 * math.sin(t * 8 + ph * 6))
            body.append(f"<path d='M{x:.1f} {y - 2 * s4:.1f} L{x + s4 * 0.6:.1f} {y:.1f} L{x:.1f} {y + 2 * s4:.1f} L{x - s4 * 0.6:.1f} {y:.1f} Z' fill='#fff3a0' stroke='{INK}' stroke-width='3' opacity='{sp:.2f}'/>")
    # motas de polvo
    for x0, y0, r, spd, ph in MOTES:
        yy = (y0 - t * spd) % 1900
        body.append(f"<circle cx='{x0 + 18 * math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#ffffff' opacity='0.35'/>")
    s.append(f"<g transform='translate({cx:.1f},{cy:.1f}) scale({z:.4f}) translate({-cx:.1f},{-cy:.1f})'>{''.join(body)}</g>")
    # destello
    fl = 1 - seg(t, REVELACION, REVELACION + 0.45)
    if REVELACION <= t and fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fffbe8' opacity='{fl:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
