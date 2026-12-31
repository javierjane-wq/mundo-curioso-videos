"""2026-12-31-c4 · Historia: la primera bola de Nochevieja de Times Square (31-12-1907).
Una bola de hierro y madera sube por el mástil de una torre de Nueva York de noche, nieva, la gente
espera abajo; a medianoche baja y en la REVELACION se encienden sus 100 bombillas (luz + zoom).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso, zoom

DUR = 10.0
REVELACION = 7.1    # se encienden las 100 bombillas
MUSICA = 8

rng = np.random.default_rng(31)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1100), rng.uniform(2, 5), rng.uniform(0, 6.28)) for _ in range(60)]
SNOW = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(4, 9), rng.uniform(40, 90), rng.uniform(0, 6.28)) for _ in range(70)]
CROWD = [(x, rng.uniform(0, 6.28), rng.integers(0, 4)) for x in range(-20, W + 60, 62)]
FIRE = [(160, 1060, 0.0), (920, 1000, 0.3), (250, 900, 0.7), (850, 1150, 1.0), (130, 1180, 1.3)]

BX, BR = 540, 125          # bola: centro x, radio
POLE_TOP, ROOF = 1010, 1480


def ball_y(t):
    up = seg(t, 0, 2.2)                     # la izan desde el tejado
    down = seg(t, 5.0, 7.1)                 # a medianoche baja
    return lerp(1345, 1110, up) + lerp(0, 125, down)


def ball(t, lit):
    cy = ball_y(t)
    sway = 2.5 * math.sin(t * 2.2) * (1 - lit)
    g = [f"<g transform='translate({BX},{cy:.1f}) rotate({sway:.2f})'>"]
    if lit > 0:
        g.append(f"<circle r='{BR * lerp(1.2, 3.4, lit):.0f}' fill='url(#halo)'/>")
    # esfera de madera con aros de hierro
    g.append(f"<circle r='{BR}' fill='{mix('#9a6a3c', '#ffcf6a', lit)}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-{BR - 10} -20 A{BR} {BR} 0 0 1 {BR - 10} -20' fill='none' stroke='{mix('#b98450', '#fff0b0', lit)}' stroke-width='14' opacity='0.6'/>")
    for ry in (0.35, 0.72):                 # meridianos
        g.append(f"<ellipse rx='{BR * ry:.0f}' ry='{BR}' fill='none' stroke='#4a4f58' stroke-width='7'/>")
    g.append(f"<line x1='0' y1='-{BR}' x2='0' y2='{BR}' stroke='#4a4f58' stroke-width='7'/>")
    for k in (-0.55, 0, 0.55):              # paralelos
        yy = BR * k; rx = math.sqrt(BR * BR - yy * yy)
        g.append(f"<ellipse cy='{yy:.0f}' rx='{rx:.0f}' ry='{rx * 0.18:.0f}' fill='none' stroke='#4a4f58' stroke-width='7'/>")
    # bombillas en los cruces
    pts = []
    for k in (-0.55, 0, 0.55):
        yy = BR * k; rx = math.sqrt(BR * BR - yy * yy)
        for m in (-0.72, -0.35, 0, 0.35, 0.72):
            pts.append((rx * m, yy + rx * 0.18 * math.sqrt(max(0, 1 - m * m))))
    pts += [(0, -BR * 0.92), (0, BR * 0.92), (-BR * 0.55, -BR * 0.78), (BR * 0.55, -BR * 0.78), (-BR * 0.55, BR * 0.78), (BR * 0.55, BR * 0.78)]
    for i, (px, py) in enumerate(pts):
        on = clamp(lit * 3 - (i % 5) * 0.25)
        fl = 0.85 + 0.15 * math.sin(t * 9 + i)
        if on > 0:
            g.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{16 * on:.0f}' fill='#fff6c8' opacity='{0.6 * on * fl:.2f}'/>")
        g.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='8' fill='{mix('#d8d2c4', '#fffbe0', on)}' stroke='{INK}' stroke-width='3'/>")
    # cara: ojos grandes que parpadean y boca
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    wide = 1 + 0.25 * lit
    look = 6 * math.sin(t * 0.9)
    for ex in (-42, 42):
        g.append(f"<ellipse cx='{ex}' cy='-12' rx='{25 * wide:.0f}' ry='{30 * wide * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + look:.1f}' cy='{-10 + 8 * (1 - lit):.1f}' r='{13 * wide:.0f}' fill='{INK}'/>"
                     f"<circle cx='{ex + look - 4:.1f}' cy='{-14 + 8 * (1 - lit):.1f}' r='4' fill='#fff'/>")
    mouth = lerp(8, 26, lit)
    g.append(f"<path d='M-30 44 Q0 {44 + mouth:.0f} 30 44' fill='{mix('#7a2e22', '#c8402e', lit)}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    for ex in (-74, 74):
        g.append(f"<ellipse cx='{ex}' cy='30' rx='13' ry='8' fill='#ff8a7a' opacity='{0.5 + 0.4 * lit:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def tower(t, lit):
    win_on = lerp(0.55, 1.0, lit)
    g = []
    # mástil (por detrás de la bola)
    g.append(f"<rect x='{BX - 9}' y='{POLE_TOP}' width='18' height='{ROOF - POLE_TOP}' fill='#8d939c' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='{BX}' cy='{POLE_TOP - 6}' r='16' fill='#e0b84a' stroke='{INK}' stroke-width='6'/>")
    # remate de la torre: templete con arcos y cornisa
    g.append(f"<rect x='470' y='{ROOF - 10}' width='140' height='20' rx='4' fill='#b49c74' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='450' y='{ROOF + 10}' width='180' height='70' fill='#cdb68c' stroke='{INK}' stroke-width='{LW}'/>")
    for ax in (472, 522, 572):
        g.append(f"<path d='M{ax} {ROOF + 72} L{ax} {ROOF + 40} Q{ax + 18} {ROOF + 20} {ax + 36} {ROOF + 40} L{ax + 36} {ROOF + 72} Z' fill='{mix('#4a3a2a', '#ffd76a', win_on)}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<rect x='405' y='{ROOF + 80}' width='270' height='30' rx='6' fill='#b49c74' stroke='{INK}' stroke-width='{LW}'/>")
    # cuerpo de la torre (alto y estrecho)
    g.append(f"<rect x='420' y='{ROOF + 110}' width='240' height='{H - ROOF}' fill='#d9c7a2' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<line x1='540' y1='{ROOF + 110}' x2='540' y2='{H}' stroke='#b9a47e' stroke-width='8'/>")
    for r in range(4):
        for c in range(3):
            x = 445 + c * 70 + (10 if c else 0); y = ROOF + 130 + r * 80
            k = 0.5 + 0.5 * math.sin(r * 3.1 + c * 1.7 + t * 1.5)
            col = mix('#5a4a3a', '#ffd76a', win_on * (0.7 + 0.3 * k))
            g.append(f"<rect x='{x}' y='{y}' width='40' height='54' rx='6' fill='{col}' stroke='{INK}' stroke-width='5'/>")
    return "".join(g)


def skyline(lit):
    g = []
    for x, w, h, col in ((-20, 230, 520, '#2d3566'), (190, 170, 420, '#343d74'), (720, 180, 470, '#343d74'), (880, 230, 560, '#2d3566')):
        top = H - h - 140
        g.append(f"<rect x='{x}' y='{top}' width='{w}' height='{h + 200}' fill='{mix(col, '#4a4a8a', lit * 0.5)}' stroke='{INK}' stroke-width='{LW}'/>")
        for yy in range(top + 40, H - 200, 70):
            for xx in range(x + 25, x + w - 30, 55):
                if (xx * 7 + yy * 3) % 5 < 3:
                    g.append(f"<rect x='{xx}' y='{yy}' width='24' height='32' rx='4' fill='{mix('#c9a24a', '#ffe08a', lit)}' stroke='{INK}' stroke-width='3'/>")
    return "".join(g)


def crowd(t, lit):
    g = [f"<rect x='0' y='1800' width='{W}' height='120' fill='#3a2a3a'/>"]
    cols = ['#c8463c', '#3c6ec8', '#e0a43c', '#4c9a5a']
    for i, (x, ph, ci) in enumerate(CROWD):
        jump = (10 + 26 * lit) * max(0, math.sin(t * (4 + 4 * lit) + ph))
        y = 1825 - jump
        g.append(f"<path d='M{x - 40} 1930 Q{x - 38} {y + 40:.0f} {x} {y + 38:.0f} Q{x + 38} {y + 40:.0f} {x + 40} 1930 Z' fill='{cols[ci]}' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<circle cx='{x}' cy='{y:.0f}' r='26' fill='#f1c7a0' stroke='{INK}' stroke-width='6'/>")
        if i % 2 == 0:   # bombín
            g.append(f"<ellipse cx='{x}' cy='{y - 18:.0f}' rx='36' ry='8' fill='#2a2a2a' stroke='{INK}' stroke-width='5'/>"
                     f"<path d='M{x - 22} {y - 18:.0f} Q{x - 22} {y - 50:.0f} {x} {y - 50:.0f} Q{x + 22} {y - 50:.0f} {x + 22} {y - 18:.0f} Z' fill='#2a2a2a' stroke='{INK}' stroke-width='5'/>")
        else:            # sombrero de ala con cinta
            g.append(f"<ellipse cx='{x}' cy='{y - 16:.0f}' rx='34' ry='9' fill='#e8d6a8' stroke='{INK}' stroke-width='5'/>"
                     f"<rect x='{x - 18}' y='{y - 40:.0f}' width='36' height='24' rx='5' fill='#e8d6a8' stroke='{INK}' stroke-width='5'/>"
                     f"<rect x='{x - 18}' y='{y - 24:.0f}' width='36' height='7' fill='#c8463c'/>")
        if lit > 0.3 and i % 3 == 1:   # brazos arriba
            a = 15 * math.sin(t * 8 + ph)
            g.append(f"<line x1='{x + 30}' y1='{y + 50:.0f}' x2='{x + 52 + a:.0f}' y2='{y - 10:.0f}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                     f"<line x1='{x + 30}' y1='{y + 50:.0f}' x2='{x + 52 + a:.0f}' y2='{y - 10:.0f}' stroke='#f1c7a0' stroke-width='8' stroke-linecap='round'/>")
    return "".join(g)


def fireworks(t, lit):
    g = []
    for i, (fx, fy, dl) in enumerate(FIRE):
        k = clamp((t - REVELACION - 0.1 - dl) / 1.2)
        if k <= 0 or lit <= 0:
            continue
        r = 30 + 110 * ease(k); op = (1 - k) ** 0.7
        col = ['#ffd23f', '#ff5a8a', '#5ec8ff', '#9aff6a', '#ff9a3c'][i]
        for a in range(0, 360, 30):
            ra = math.radians(a + i * 12)
            x1, y1 = fx + r * 0.55 * math.cos(ra), fy + r * 0.55 * math.sin(ra)
            x2, y2 = fx + r * math.cos(ra), fy + r * math.sin(ra) + 20 * k
            g.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='{col}' stroke-width='8' stroke-linecap='round' opacity='{op:.2f}'/>")
            g.append(f"<circle cx='{x2:.0f}' cy='{y2:.0f}' r='7' fill='#fff' opacity='{op:.2f}'/>")
    return "".join(g)


def frame(t):
    lit = seg(t, REVELACION, REVELACION + 0.6)
    top = mix("#0b1238", "#1a1f5a", lit); mid = mix("#1d2a6a", "#3a3a8a", lit); low = mix("#3a4a8a", "#8a5aa0", lit)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.95'/>"
            f"<stop offset='0.35' stop-color='#ffd24a' stop-opacity='0.6'/><stop offset='1' stop-color='#ff9a3c' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='moon'><stop offset='0' stop-color='#fff8dc' stop-opacity='0.5'/><stop offset='1' stop-color='#fff8dc' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    inner = []
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.45 * math.sin(t * 2.5 + ph)
        inner.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # luna creciente
    inner.append("<circle cx='930' cy='320' r='150' fill='url(#moon)'/>")
    inner.append(f"<circle cx='930' cy='320' r='58' fill='#fff1b8' stroke='{INK}' stroke-width='7'/>")
    inner.append(f"<circle cx='956' cy='300' r='50' fill='{mid}'/>")
    # nubes suaves
    for i, (cx, cy, sc) in enumerate([(150, 860, 1.2), (700, 960, 1.0)]):
        dx = (t * 12 * (1 + i * 0.4)) % 300
        inner.append(f"<g transform='translate({cx + dx - 100:.0f},{cy}) scale({sc})' opacity='0.8'>"
                     f"<path d='M0 40 Q20 -10 80 5 Q110 -40 170 0 Q230 -15 250 40 Z' fill='{mix('#3c4a8a', '#6a5aa8', lit)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    inner.append(fireworks(t, lit))
    inner.append(skyline(lit))
    inner.append(tower(t, lit))
    inner.append(ball(t, lit))
    inner.append(crowd(t, lit))
    # nieve
    for px, py, pr, sp, ph in SNOW:
        yy = (py + t * sp) % H
        inner.append(f"<circle cx='{px + 18 * math.sin(t * 1.3 + ph):.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#fff' opacity='0.8'/>")
    # confeti en la revelación
    if lit > 0:
        for i in range(40):
            cx = (i * 97) % W; fall = (t - REVELACION) * (180 + (i % 5) * 40)
            cy = 950 + (i * 53) % 300 + fall
            col = ['#ffd23f', '#ff5a8a', '#5ec8ff', '#9aff6a'][i % 4]
            inner.append(f"<rect x='{cx:.0f}' y='{cy:.0f}' width='16' height='26' rx='3' fill='{col}' stroke='{INK}' stroke-width='3' "
                         f"transform='rotate({(t * 300 + i * 40) % 360:.0f} {cx + 8:.0f} {cy + 13:.0f})'/>")
    z = 1 + 0.22 * seg(t, REVELACION, REVELACION + 0.8)
    s.append(zoom(BX, 1350, z, "".join(inner)))
    # destello
    fl = clamp(1 - (t - REVELACION) / 0.35) if t >= REVELACION else 0
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff8d8' opacity='{0.55 * fl:.2f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
