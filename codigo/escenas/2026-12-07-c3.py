"""Neptuno tarda unos 165 años terrestres en dar una vuelta al Sol: se descubrió en 1846 y no completó
su primera vuelta desde entonces hasta julio de 2011.

Espacio profundo (estrellas que titilan, nebulosas suaves arriba). Abajo, el Sol sonriente en el centro
con sus rayos girando; alrededor, la órbita pequeña de la Tierra (que da vueltas y vueltas a toda
velocidad, con estela) y la órbita grande de Neptuno, vista en perspectiva. Neptuno (planeta azul con
bandas, mancha oscura, nubecillas blancas y cara) sale de una estrella-marca en la parte delantera de
su órbita y avanza despacio dejando un rastro dorado. Mientras, la Tierra da muchas vueltas. En la
REVELACION Neptuno vuelve a la estrella: destello, rayos, confeti de estrellas, la órbita entera se
enciende en dorado y la cámara hace zoom hacia él.
(NASA Hubble «Neptune Completes Its First Circuit Around the Sun Since Its Discovery», julio de 2011;
NASA Science «Neptune: Facts».)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.4    # Neptuno vuelve a la estrella de salida: golpe musical
MUSICA = 2

CX, CY = 540, 1400          # Sol
NRX, NRY = 430, 300         # órbita de Neptuno
ERX, ERY = 195, 135         # órbita de la Tierra
TH0 = 90.0                  # Neptuno sale de abajo (delante)
NR = 104                     # radio de Neptuno (delante)
E_PER = 0.5                 # segundos por vuelta de la Tierra

rng = np.random.default_rng(1203)
STARS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(0, 6.28), rng.uniform(1.5, 4)) for _ in range(95)]
CONF = [(rng.uniform(0, 360), rng.uniform(260, 620), rng.uniform(10, 22), rng.choice(["#ffd23f", "#ff7a45", "#7ee0ff", "#ff6fae", "#b8ff6a"])) for _ in range(26)]


def neptune_theta(t):
    k = clamp(t / REVELACION)
    p = 0.78 * k + 0.22 * ease(k)
    return TH0 - 360 * p  # disminuye: sentido antihorario en pantalla


def orbit_pt(th, rx, ry):
    a = math.radians(th)
    return CX + rx * math.cos(a), CY + ry * math.sin(a)


def estrella(cx, cy, r, fill, rot=0, sw=6):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45
        a = math.radians(rot - 90 + i * 36)
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f"<polygon points='{' '.join(pts)}' fill='{fill}' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'/>"


def sol(t, glow):
    r = 84 + 3 * math.sin(t * 3)
    g = [f"<circle cx='{CX}' cy='{CY}' r='{r * 2.6 + 60 * glow:.0f}' fill='url(#solglow)'/>"]
    g.append(f"<g transform='translate({CX},{CY}) rotate({t * 25:.1f})'>")
    for i in range(12):
        L = 34 + 8 * math.sin(t * 4 + i)
        g.append(f"<path d='M-14 {-r - 6:.0f} L0 {-r - 6 - L:.0f} L14 {-r - 6:.0f} Z' fill='#ffb23f' stroke='{INK}' stroke-width='6' stroke-linejoin='round' transform='rotate({i * 30})'/>")
    g.append("</g>")
    g.append(f"<circle cx='{CX}' cy='{CY}' r='{r:.0f}' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='{CX - 30}' cy='{CY - 34}' r='22' fill='#fff3a8' opacity='0.8'/>")
    # cara tranquila: ojos cerrados sonrientes
    for ex in (-30, 30):
        g.append(f"<path d='M{CX + ex - 16} {CY - 4} Q{CX + ex} {CY - 20} {CX + ex + 16} {CY - 4}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<path d='M{CX - 22} {CY + 22} Q{CX} {CY + 42} {CX + 22} {CY + 22}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    for ex in (-58, 58):
        g.append(f"<ellipse cx='{CX + ex}' cy='{CY + 16}' rx='14' ry='9' fill='#ff8a5c' opacity='0.7'/>")
    return "".join(g)


def tierra(t):
    th = -360 * t / E_PER + 200
    s = []
    # estela
    for i in range(1, 9):
        x, y = orbit_pt(th + i * 13, ERX, ERY)
        s.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{24 - i * 2:.0f}' fill='#8fd3ff' opacity='{0.42 - i * 0.045:.2f}'/>")
    x, y = orbit_pt(th, ERX, ERY)
    sc = 0.85 + 0.15 * math.sin(math.radians(th))
    r = 30 * sc
    s.append(f"<g transform='translate({x:.1f},{y:.1f}) scale({sc:.3f})'>"
             f"<circle r='30' fill='#3d8fe0' stroke='{INK}' stroke-width='6'/>"
             f"<path d='M-18 -14 Q-6 -24 4 -14 Q8 -4 -4 0 Q-14 4 -18 -6 Z' fill='#5cc85a'/>"
             f"<path d='M6 6 Q18 2 20 12 Q14 22 6 18 Z' fill='#5cc85a'/>"
             f"<circle r='30' fill='none' stroke='{INK}' stroke-width='6'/></g>")
    return "".join(s), math.sin(math.radians(th)) >= 0


def neptuno(x, y, sc, t, feliz):
    blink = 0.12 if ((t + 1.3) % 2.9) < 0.13 else 1.0
    spin = (t * 40) % 200
    bob = 4 * math.sin(t * 3.2)
    g = [f"<g transform='translate({x:.1f},{y + bob:.1f}) scale({sc:.3f})'>"]
    g.append(f"<clipPath id='nclip'><circle r='{NR}'/></clipPath>")
    g.append(f"<circle r='{NR}' fill='#2f6fd6'/>")
    g.append("<g clip-path='url(#nclip)'>")
    for by, h, col in ((-62, 18, '#5b95ee'), (-20, 12, '#4a86e6'), (34, 20, '#5b95ee'), (70, 14, '#244fa8')):
        g.append(f"<rect x='-120' y='{by}' width='240' height='{h}' fill='{col}'/>")
    # mancha oscura y nubecillas que se desplazan con el giro
    dx = -spin + 100
    g.append(f"<ellipse cx='{dx:.1f}' cy='70' rx='24' ry='12' fill='#1b3a85' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<path d='M{dx - 10:.1f} 52 Q{dx + 16:.1f} 44 {dx + 40:.1f} 52' fill='none' stroke='#eaf6ff' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M{dx + 95:.1f} -40 Q{dx + 120:.1f} -48 {dx + 140:.1f} -40' fill='none' stroke='#eaf6ff' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M{dx - 110:.1f} -40 Q{dx - 85:.1f} -48 {dx - 60:.1f} -40' fill='none' stroke='#eaf6ff' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='34' cy='30' r='{NR + 20}' fill='#0d2a6b' opacity='0.22'/>")
    g.append("</g>")
    g.append(f"<circle cx='-34' cy='-44' r='16' fill='#bfe3ff' opacity='0.75'/>")
    g.append(f"<circle r='{NR}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    # cara
    for ex in (-30, 30):
        if feliz > 0.5:
            g.append(f"<path d='M{ex - 17} -2 Q{ex} -24 {ex + 17} -2' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
        else:
            g.append(f"<g transform='translate({ex},-6) scale(1,{blink})'>"
                     f"<ellipse rx='19' ry='23' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                     f"<circle cx='-4' cy='3' r='11' fill='{INK}'/><circle cx='-8' cy='-3' r='4.5' fill='#fff'/></g>")
    for ex in (-56, 56):
        g.append(f"<ellipse cx='{ex}' cy='22' rx='13' ry='8' fill='#ff8fb8' opacity='0.75'/>")
    if feliz > 0.5:
        g.append(f"<path d='M-20 24 Q0 54 20 24 Z' fill='#7a1f3a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-12 28 Q0 38 12 28' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def arco(th_a, th_b, rx, ry, n=90):
    pts = []
    for i in range(n + 1):
        th = lerp(th_a, th_b, i / n)
        x, y = orbit_pt(th, rx, ry)
        pts.append(f"{x:.1f},{y:.1f}")
    return " ".join(pts)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.5)
    flash = clamp(1 - (t - REVELACION) / 0.6) if t >= REVELACION else 0
    top = mix("#090d2b", "#1b1550", rev); mid = mix("#141a4a", "#2c2a78", rev); low = mix("#1f1d55", "#3b2f86", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<radialGradient id='solglow'><stop offset='0' stop-color='#fff1a8' stop-opacity='0.9'/>"
            "<stop offset='0.45' stop-color='#ffb347' stop-opacity='0.35'/><stop offset='1' stop-color='#ff8a3d' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='neb1'><stop offset='0' stop-color='#a45cff' stop-opacity='0.35'/><stop offset='1' stop-color='#a45cff' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='neb2'><stop offset='0' stop-color='#3fd0ff' stop-opacity='0.25'/><stop offset='1' stop-color='#3fd0ff' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='nglow'><stop offset='0' stop-color='#bff4ff' stop-opacity='0.95'/>"
            "<stop offset='0.4' stop-color='#5fd0ff' stop-opacity='0.5'/><stop offset='1' stop-color='#2f6fd6' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]

    th = neptune_theta(t)
    nx, ny = orbit_pt(th, NRX, NRY)
    nsc = 0.78 + 0.22 * math.sin(math.radians(th))
    fx, fy = orbit_pt(TH0, NRX, NRY)   # estrella de salida
    z = 1 + 0.3 * seg(t, REVELACION, REVELACION + 0.8)
    body = []
    # nebulosas que derivan despacio
    body.append(f"<ellipse cx='{260 + 30 * math.sin(t * 0.4):.0f}' cy='520' rx='380' ry='240' fill='url(#neb1)'/>")
    body.append(f"<ellipse cx='{830 - 30 * math.sin(t * 0.35):.0f}' cy='820' rx='360' ry='230' fill='url(#neb2)'/>")
    for sx, sy, sr, ph, sp in STARS:
        a = 0.45 + 0.55 * (0.5 + 0.5 * math.sin(t * sp + ph))
        body.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff8e0' opacity='{a:.2f}'/>")
    # órbitas
    gold = seg(t, REVELACION, REVELACION + 0.4)
    body.append(f"<ellipse cx='{CX}' cy='{CY}' rx='{NRX}' ry='{NRY}' fill='none' stroke='#cfe0ff' stroke-width='5' stroke-dasharray='16 16' opacity='0.45'/>")
    body.append(f"<ellipse cx='{CX}' cy='{CY}' rx='{ERX}' ry='{ERY}' fill='none' stroke='#cfe0ff' stroke-width='4' stroke-dasharray='10 12' opacity='0.4'/>")
    # rastro dorado de Neptuno (lo recorrido)
    if th < TH0 - 1:
        body.append(f"<polyline points='{arco(TH0, th, NRX, NRY)}' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round' stroke-linejoin='round' opacity='0.8'/>")
        body.append(f"<polyline points='{arco(TH0, th, NRX, NRY)}' fill='none' stroke='#ffd23f' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>")
    if gold > 0:
        pw = 9 + 5 * math.sin(t * 8) * (1 - seg(t, 8.6, 9.6))
        body.append(f"<ellipse cx='{CX}' cy='{CY}' rx='{NRX}' ry='{NRY}' fill='none' stroke='#fff1a8' stroke-width='{pw + 14:.1f}' opacity='{0.35 * gold:.2f}'/>")
        body.append(f"<ellipse cx='{CX}' cy='{CY}' rx='{NRX}' ry='{NRY}' fill='none' stroke='#ffd23f' stroke-width='{pw:.1f}' opacity='{gold:.2f}'/>")
    back = math.sin(math.radians(th)) < 0
    ter, ter_front = tierra(t)
    feliz = 1.0 if t >= REVELACION + 0.05 else 0.0
    nep = neptuno(nx, ny, nsc * (1 + 0.15 * rebote(t, REVELACION, 0.6) * (1 - seg(t, REVELACION + 0.6, REVELACION + 1.2))), t, feliz)
    if back: body.append(nep)
    if not ter_front: body.append(ter)
    body.append(sol(t, rev))
    if ter_front: body.append(ter)
    # estrella de salida (marca de 1846)
    ms = rebote(t, 0.3, 0.6) * (1 + 0.08 * math.sin(t * 5)) * (1 + 0.5 * rev)
    if ms > 0:
        body.append(f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='{70 * ms:.0f}' fill='#ffd23f' opacity='0.18'/>")
        body.append(f"<g transform='translate({fx:.0f},{fy:.0f}) scale({ms:.3f})'>{estrella(0, 0, 44, '#ffd23f', t * 30)}</g>")
    # destello de la revelación (detrás de Neptuno)
    if t >= REVELACION:
        k = t - REVELACION
        rays_a = clamp(1 - k / 2.2) * 0.85 + 0.25
        body.append(f"<circle cx='{nx:.0f}' cy='{ny:.0f}' r='{lerp(120, 330, seg(t, REVELACION, REVELACION + 0.7)):.0f}' fill='url(#nglow)' opacity='{rays_a:.2f}'/>")
        body.append(f"<g transform='translate({nx:.0f},{ny:.0f}) rotate({k * 30:.1f})' opacity='{rays_a * 0.7:.2f}'>")
        for i in range(14):
            body.append(f"<path d='M-16 -120 L0 {-260 - 30 * math.sin(k * 6 + i):.0f} L16 -120 Z' fill='#fff1a8' transform='rotate({i * 360 / 14:.1f})'/>")
        body.append("</g>")
        ring = seg(t, REVELACION, REVELACION + 0.9)
        if ring < 1:
            body.append(f"<circle cx='{nx:.0f}' cy='{ny:.0f}' r='{lerp(90, 420, ring):.0f}' fill='none' stroke='#ffffff' stroke-width='{lerp(18, 2, ring):.1f}' opacity='{1 - ring:.2f}'/>")
    if not back: body.append(nep)
    # confeti de estrellas
    if t >= REVELACION:
        k = t - REVELACION
        for ang, dist, r, col in CONF:
            d = 120 + dist * ease(clamp(k / 1.1)) + 25 * k
            a = math.radians(ang)
            cx = nx + d * math.cos(a); cy = ny + d * math.sin(a) * 0.8 + 30 * k * k
            op = clamp(1.6 - k * 0.55)
            body.append(f"<g opacity='{op:.2f}'>{estrella(cx, cy, r, col, ang + k * 200, 4)}</g>")
    s.append(zoom(fx, fy, z, "".join(body)))
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.45 * flash:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
