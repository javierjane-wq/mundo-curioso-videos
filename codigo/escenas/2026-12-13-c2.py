"""2026-12-13-c2 · Espacio: en la Luna el cielo es negro aunque sea de día (sin aire que disperse la luz).

Un astronauta original llega dando saltitos por la Luna de noche; sale el Sol y el suelo se ilumina,
el astronauta mira arriba esperando el cielo azul... y en la REVELACION el Sol estalla de luz,
el suelo queda blanco, zoom de cámara, y el cielo sigue NEGRO.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.2
MUSICA = 2

rng = np.random.default_rng(12)
STARS = [(rng.uniform(0, W), rng.uniform(60, 1180), rng.uniform(2, 4.5), rng.uniform(0, 6.28)) for _ in range(55)]
DUST = [(rng.uniform(0, W), rng.uniform(1300, 1900), rng.uniform(2.5, 5.5), rng.uniform(8, 22)) for _ in range(28)]
CRATERS = [(150, 1420, 70), (760, 1460, 55), (980, 1380, 40), (300, 1820, 95), (880, 1760, 80), (590, 1370, 30)]
ROCKS = [(70, 1560, 34), (1010, 1600, 42), (650, 1880, 50), (520, 1520, 22)]
SUN_X = 830


def astronauta(t, luz, rev):
    """Astronauta original: traje blanco, mochila, casco redondo con visera transparente y cara."""
    # entrada dando saltos de baja gravedad (3 saltos en 0-2,4 s)
    k = seg(t, 0, 2.4)
    x = lerp(40, 420, clamp(t / 2.4))
    hop = abs(math.sin(math.pi * clamp(t / 2.4) * 3)) * 130 if t < 2.4 else 0
    # salto de sorpresa en la revelación
    hop += 70 * math.sin(math.pi * clamp((t - REVELACION) / 0.7)) if t > REVELACION else 0
    breathe = 4 * math.sin(t * 2.6)
    y = 1700 - hop
    mira = seg(t, 4.9, 6.0)                      # mira hacia arriba
    tilt = lerp(0, -14, mira)
    blink = 0.12 if ((t + 1.3) % 2.7) < 0.12 and t < REVELACION else 1.0
    sorpresa = seg(t, REVELACION, REVELACION + 0.3)
    suit = mix("#7d8296", "#f4f3ee", luz)
    suit2 = mix("#5f6478", "#d9dbe2", luz)
    g = [f"<g transform='translate({x:.1f},{y:.1f})'>"]
    # brazo trasero (saluda al entrar, luego se apoya)
    wave = 25 * math.sin(t * 8) if t < 2.4 else lerp(0, -60, sorpresa)
    g.append(f"<g transform='translate(70,-235) rotate({-30 + wave:.1f})'>"
             f"<rect x='-26' y='-10' width='52' height='120' rx='26' fill='{suit2}' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='0' cy='118' r='26' fill='#e8643c' stroke='{INK}' stroke-width='7'/></g>")
    # mochila
    g.append(f"<rect x='-120' y='-300' width='70' height='170' rx='22' fill='{suit2}' stroke='{INK}' stroke-width='{LW}'/>")
    # piernas y botas
    for lx in (-45, 30):
        g.append(f"<rect x='{lx - 4}' y='-120' width='58' height='100' rx='24' fill='{suit}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<rect x='{lx - 14}' y='-40' width='78' height='42' rx='18' fill='#5a5f70' stroke='{INK}' stroke-width='{LW}'/>")
    # cuerpo
    g.append(f"<rect x='-80' y='{-300 + breathe:.1f}' width='170' height='200' rx='50' fill='{suit}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-30' y='{-240 + breathe:.1f}' width='80' height='60' rx='12' fill='{mix('#8a90a8', '#c9cede', luz)}' stroke='{INK}' stroke-width='6'/>")
    for i, c in enumerate(("#ff5a5f", "#ffd23f", "#4fd1a5")):
        on = 1 if (int(t * 3) + i) % 3 else 0.35
        g.append(f"<circle cx='{-10 + i * 20}' cy='{-210 + breathe:.1f}' r='8' fill='{c}' opacity='{on}' stroke='{INK}' stroke-width='3'/>")
    g.append(f"<rect x='-82' y='{-140 + breathe:.1f}' width='174' height='22' rx='10' fill='#e8643c' stroke='{INK}' stroke-width='6'/>")
    # brazo delantero
    g.append(f"<g transform='translate(-60,-235) rotate({20 - 35 * sorpresa:.1f})'>"
             f"<rect x='-26' y='-10' width='52' height='120' rx='26' fill='{suit}' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='0' cy='118' r='26' fill='#e8643c' stroke='{INK}' stroke-width='7'/></g>")
    # casco
    g.append(f"<g transform='translate(5,{-375 + breathe:.1f}) rotate({tilt:.1f})'>")
    g.append(f"<circle r='108' fill='{suit}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='0' cy='4' rx='84' ry='74' fill='{mix('#2a3550', '#3d5a80', luz)}' stroke='{INK}' stroke-width='7'/>")
    # cara detrás de la visera
    g.append(f"<ellipse cx='0' cy='14' rx='62' ry='56' fill='{mix('#8a6a58', '#f2c3a0', luz)}'/>")
    eye_y = lerp(4, -8, mira)
    er = lerp(13, 17, sorpresa)
    for ex in (-24, 24):
        g.append(f"<g transform='translate({ex},{eye_y:.1f}) scale(1,{blink})'><ellipse rx='{er:.1f}' ry='{er * 1.2:.1f}' fill='#fff' stroke='{INK}' stroke-width='4'/>"
                 f"<circle cx='0' cy='{lerp(2, -5, mira):.1f}' r='{er * 0.6:.1f}' fill='{INK}'/><circle cx='-3' cy='{lerp(-1, -8, mira):.1f}' r='3' fill='#fff'/></g>")
    g.append(f"<circle cx='-40' cy='32' r='9' fill='#ff8a8a' opacity='0.6'/><circle cx='40' cy='32' r='9' fill='#ff8a8a' opacity='0.6'/>")
    if sorpresa > 0.5:
        g.append(f"<ellipse cx='0' cy='42' rx='12' ry='15' fill='#7a2a2a' stroke='{INK}' stroke-width='4'/>")
    else:
        g.append(f"<path d='M-16 36 Q0 50 16 36' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # brillo de la visera (el Sol se refleja en la revelación)
    g.append(f"<path d='M-60 -30 Q-50 -58 -18 -64' fill='none' stroke='#fff' stroke-width='9' stroke-linecap='round' opacity='{0.35 + 0.5 * luz:.2f}'/>")
    g.append(f"<circle cx='48' cy='-34' r='{lerp(6, 16, rev):.1f}' fill='#fffbe0' opacity='{0.3 + 0.7 * rev:.2f}'/>")
    # antena
    g.append(f"<line x1='70' y1='-80' x2='86' y2='-130' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
             f"<circle cx='86' cy='-136' r='11' fill='{'#ff5a5f' if int(t * 2) % 2 else '#ffd23f'}' stroke='{INK}' stroke-width='5'/>")
    g.append("</g></g>")
    return x, y, "".join(g)


def frame(t):
    sol = seg(t, 2.3, 5.2)                       # el Sol sale por el horizonte
    rev = seg(t, REVELACION - 0.1, REVELACION + 0.5)
    luz = clamp(0.15 + 0.6 * sol + 0.25 * rev)   # luz sobre el suelo
    sun_y = lerp(1330, 1185, sol)
    sun_r = 62 + 8 * rev
    s = ["<defs>",
         "<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#020309'/>"
         "<stop offset='0.7' stop-color='#070914'/><stop offset='1' stop-color='#0c0f1e'/></linearGradient>",
         f"<radialGradient id='glow'><stop offset='0' stop-color='#fffbe8' stop-opacity='{0.9:.2f}'/>"
         f"<stop offset='0.35' stop-color='#fff1b8' stop-opacity='{0.35 + 0.35 * rev:.2f}'/><stop offset='1' stop-color='#fff1b8' stop-opacity='0'/></radialGradient>",
         "<linearGradient id='earth' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#4fb3ff'/><stop offset='1' stop-color='#1d5fb8'/></linearGradient>",
         "<clipPath id='ec'><circle cx='170' cy='1040' r='64'/></clipPath>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.16 * seg(t, REVELACION - 0.1, 9.6)
    c = []
    # estrellas: titilan (se ven menos con el Sol fuera)
    for sx, sy, sr, ph in STARS:
        a = (0.35 + 0.35 * math.sin(t * 3.2 + ph)) * (1 - 0.45 * sol)
        c.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # la Tierra, pequeña y azul, en el cielo negro (gira despacio)
    c.append(f"<circle cx='170' cy='1040' r='64' fill='url(#earth)' stroke='{INK}' stroke-width='7'/>")
    dx = (t * 9) % 160 - 80
    c.append(f"<g clip-path='url(#ec)'><path d='M{110 + dx:.0f} 1010 q30 -25 60 0 q-10 30 -45 25 z M{170 + dx:.0f} 1060 q30 -10 45 15 q-30 15 -50 0 z M{40 + dx:.0f} 1050 q25 -15 45 5 q-20 20 -40 5 z' fill='#5fd17a' stroke='{INK}' stroke-width='4'/>"
             f"<path d='M106 1040 A64 64 0 0 0 234 1040 A64 40 0 0 1 106 1040' fill='#000' opacity='0.25'/></g>")
    # Sol: halo blanco (sin teñir el cielo), rayos de dibujo y disco
    if sun_y < 1360:
        rot = t * 25
        nr = 12
        ray_len = lerp(40, 65, rev) * (0.6 + 0.4 * sol)
        rays = "".join(f"<path d='M{-12} {-(sun_r + 18)} L0 {-(sun_r + 18 + ray_len):.0f} L12 {-(sun_r + 18)} Z' fill='#fff3b0' stroke='{INK}' stroke-width='4' transform='rotate({i * 360 / nr})'/>" for i in range(nr))
        c.append(f"<circle cx='{SUN_X}' cy='{sun_y:.0f}' r='{sun_r * lerp(2.4, 3.0, rev):.0f}' fill='url(#glow)'/>")
        c.append(f"<g transform='translate({SUN_X},{sun_y:.0f}) rotate({rot:.1f}) scale({1 + 0.12 * math.sin(t * 5) * rev:.3f})'>{rays}</g>")
        c.append(f"<circle cx='{SUN_X}' cy='{sun_y:.0f}' r='{sun_r:.0f}' fill='#fffbe6' stroke='#ffd166' stroke-width='9'/>")
    # suelo lunar: colinas lejanas y llanura
    g1 = mix("#262a3c", "#9b9ea9", luz); g2 = mix("#2f3447", "#b9bbc4", luz); g3 = mix("#3a3f55", "#d4d5db", luz)
    c.append(f"<path d='M0 1300 Q120 1230 260 1270 Q400 1200 560 1265 Q700 1225 820 1290 Q960 1240 1080 1280 L1080 1920 L0 1920 Z' fill='{g1}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    c.append(f"<path d='M0 1360 Q300 1310 560 1350 T1080 1340 L1080 1920 L0 1920 Z' fill='{g2}' stroke='{INK}' stroke-width='{LW}'/>")
    c.append(f"<path d='M0 1480 Q280 1440 560 1470 T1080 1460 L1080 1920 L0 1920 Z' fill='{g3}' stroke='{INK}' stroke-width='{LW}'/>")
    for cx, cy, r in CRATERS:
        c.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{r}' ry='{r * 0.36:.0f}' fill='{mix('#1d2030', '#8d909b', luz)}' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M{cx - r * 0.85:.0f} {cy - r * 0.05:.0f} A{r} {r * 0.36:.0f} 0 0 1 {cx + r * 0.85:.0f} {cy - r * 0.05:.0f}' fill='none' stroke='{mix('#454a60', '#f2f2f5', luz)}' stroke-width='6'/>")
    for rx, ry, rr in ROCKS:
        c.append(f"<path d='M{rx - rr} {ry} Q{rx - rr * 0.8} {ry - rr} {rx} {ry - rr * 0.9} Q{rx + rr} {ry - rr * 0.7} {rx + rr} {ry} Z' fill='{mix('#2c3042', '#a3a6b0', luz)}' stroke='{INK}' stroke-width='6'/>")
    # huellas que deja el astronauta
    for i in range(8):
        hx = 20 + i * 55
        if hx < lerp(40, 420, clamp(t / 2.4)) - 40:
            c.append(f"<ellipse cx='{hx}' cy='{1700 + (i % 2) * 18}' rx='22' ry='8' fill='{mix('#1d2030', '#9fa2ad', luz)}'/>")
    ax, ay, astro = astronauta(t, luz, rev)
    # sombra alargada hacia la izquierda (el Sol está a la derecha y bajo)
    sh_len = lerp(80, 260, 1 - 0.5 * sol) * (0.3 + 0.7 * sol)
    c.append(f"<ellipse cx='{ax - sh_len * 0.6:.0f}' cy='1705' rx='{60 + sh_len * 0.6:.0f}' ry='20' fill='#000' opacity='{0.15 + 0.3 * sol:.2f}'/>")
    # polvo de los aterrizajes
    for k in range(1, 4):
        tl = 0.8 * k
        if tl - 0.05 < t < tl + 0.9:
            p = clamp((t - tl) / 0.9)
            lx = lerp(40, 420, clamp(tl / 2.4))
            for j in (-1, 1):
                c.append(f"<circle cx='{lx + j * (40 + 90 * p):.0f}' cy='{1690 - 40 * math.sin(math.pi * p):.0f}' r='{14 + 10 * p:.0f}' fill='{mix('#555a70', '#e6e6ea', luz)}' opacity='{0.8 * (1 - p):.2f}' stroke='{INK}' stroke-width='3'/>")
    c.append(astro)
    # partículas de polvo flotando muy despacio
    for px, py, pr, sp in DUST:
        yy = 1300 + (py - 1300 - t * sp) % 620
        c.append(f"<circle cx='{px + 15 * math.sin(t * 0.8 + px):.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='{mix('#6b7088', '#ffffff', luz)}' opacity='0.5'/>")
    # destello de la revelación
    fl = clamp((t - REVELACION + 0.1) / 0.6)
    if 0 < fl < 1:
        for k, dr in enumerate((0, 90)):
            c.append(f"<circle cx='{SUN_X}' cy='{sun_y:.0f}' r='{lerp(90, 330, fl) + dr:.0f}' fill='none' stroke='#fff3b0' stroke-width='{lerp(18, 4, fl):.0f}' opacity='{0.8 * (1 - fl * 0.5):.2f}'/>")
    s.append(zoom(560, 1650, z, "".join(c)))
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>" + "".join(s) + "</svg>")
