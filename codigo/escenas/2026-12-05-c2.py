"""2026-12-05-c2 · Espacio: Encélado, la luna helada de Saturno que esconde un océano bajo el hielo
y lanza chorros de agua (vapor y granos de hielo) al espacio (Britannica «Enceladus», NASA «The Moon with the Plume»).

0-2,4 s   Encélado (luna de hielo con cara) entra flotando delante de Saturno.
2,4-5 s   Bola de hielo brillante; estrellas, anillos y destellos de hielo.
5-7,2 s   Se abre un corte en cuña: debajo del hielo hay un océano (y un núcleo de roca); empieza a temblar.
7,2 s     REVELACIÓN: las grietas azules se encienden y salen géiseres de agua helada al espacio + zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso, rebote, zoom

DUR = 10.0
REVELACION = 7.2    # estallan los géiseres: golpe musical
MUSICA = 8

rng = np.random.default_rng(52)
STARS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(110)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(0.2, 0.95), rng.uniform(0, 3)) for _ in range(14)]
# géiseres: ángulo de salida (grados, -90 = arriba), largo máximo, retraso
JETS = [(-128, 290, 0.00), (-105, 370, 0.08), (-84, 400, 0.03), (-62, 350, 0.12), (-42, 270, 0.18)]
PART = [(rng.integers(0, len(JETS)), rng.uniform(0, 1), rng.uniform(-1, 1), rng.uniform(6, 13)) for _ in range(170)]
CRATERS = [(-150, 60, 30), (-90, 150, 22), (120, 120, 26), (170, -10, 18), (-40, 190, 16), (60, 190, 20)]

CX0, CY0, R = 470, 1520, 255


def estrellas(t):
    s = []
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.55 * (0.5 + 0.5 * math.sin(t * 2.6 + ph * 3))
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#ffffff' opacity='{a:.2f}'/>")
    return "".join(s)


def saturno(t):
    cx, cy, r = 860, 1110, 150
    tilt = -14 + 1.5 * math.sin(t * 0.6)
    s = [f"<g transform='translate({cx},{cy}) rotate({tilt:.2f})'>"]
    # anillo trasero (mitad de arriba)
    for rx, ry, col, wdt in ((330, 74, '#c9a56a', 26), (285, 62, '#e8cf98', 18)):
        s.append(f"<path d='M{-rx} 0 A{rx} {ry} 0 0 1 {rx} 0' fill='none' stroke='{INK}' stroke-width='{wdt + 12}'/>")
        s.append(f"<path d='M{-rx} 0 A{rx} {ry} 0 0 1 {rx} 0' fill='none' stroke='{col}' stroke-width='{wdt}'/>")
    # planeta con bandas
    s.append(f"<clipPath id='satc'><circle r='{r}'/></clipPath>")
    s.append(f"<circle r='{r}' fill='#f0c987' stroke='{INK}' stroke-width='{LW}'/>")
    s.append("<g clip-path='url(#satc)'>")
    for i, (yy, hh, col) in enumerate(((-110, 34, '#e3ae63'), (-45, 26, '#d99a52'), (15, 40, '#e8b874'), (80, 30, '#cf8f4c'))):
        dx = 6 * math.sin(t * 0.8 + i)
        s.append(f"<rect x='{-r - 20 + dx:.1f}' y='{yy}' width='{2 * r + 40}' height='{hh}' fill='{col}' opacity='0.85'/>")
    s.append("</g>")
    s.append(f"<circle r='{r}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    # anillo delantero (mitad de abajo)
    for rx, ry, col, wdt in ((330, 74, '#c9a56a', 26), (285, 62, '#e8cf98', 18)):
        s.append(f"<path d='M{-rx} 0 A{rx} {ry} 0 0 0 {rx} 0' fill='none' stroke='{INK}' stroke-width='{wdt + 12}'/>")
        s.append(f"<path d='M{-rx} 0 A{rx} {ry} 0 0 0 {rx} 0' fill='none' stroke='{col}' stroke-width='{wdt}'/>")
    # brillo que recorre el anillo
    k = (t * 0.25) % 1
    gx = lerp(-300, 300, k)
    s.append(f"<ellipse cx='{gx:.0f}' cy='{68 * math.sqrt(max(0, 1 - (gx / 310) ** 2)):.0f}' rx='26' ry='8' fill='#fff8e0' opacity='0.7'/>")
    s.append("</g>")
    return "".join(s)


def sector(r, a0, a1):
    a0r, a1r = math.radians(a0), math.radians(a1)
    big = 1 if (a1 - a0) > 180 else 0
    return (f"M0 0 L{r * math.cos(a0r):.1f} {r * math.sin(a0r):.1f} "
            f"A{r} {r} 0 {big} 1 {r * math.cos(a1r):.1f} {r * math.sin(a1r):.1f} Z")


def enceladus(t):
    rev = seg(t, REVELACION - 0.05, REVELACION + 0.35)
    corte = seg(t, 5.0, 5.9)
    # entrada flotando desde abajo-izquierda, luego vaivén
    ent = seg(t, 0, 2.2)
    x = lerp(150, CX0, ent) + 8 * math.sin(t * 1.3)
    y = lerp(1760, CY0, ent) + 10 * math.sin(t * 1.7)
    sc = lerp(0.75, 1.0, ent)
    # temblor antes de la revelación
    tr = seg(t, 6.3, 7.15) * (1 - seg(t, 7.6, 8.4))
    x += 7 * tr * math.sin(t * 61); y += 6 * tr * math.sin(t * 47 + 1)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({sc:.3f})'>"]
    # halo de hielo
    g.append(f"<circle r='{R + 60 + 40 * rev:.0f}' fill='url(#halo)'/>")
    # bola de hielo
    g.append(f"<circle r='{R}' fill='url(#hielo)' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<clipPath id='enc'><circle r='{R - 4}'/></clipPath><g clip-path='url(#enc)'>")
    rot = 6 * t  # la superficie gira despacio
    for i, (cx, cy, cr) in enumerate(CRATERS):
        a = math.radians(rot)
        px = cx * math.cos(a) - cy * math.sin(a) * 0.15
        g.append(f"<ellipse cx='{px:.0f}' cy='{cy}' rx='{cr}' ry='{cr * 0.75:.0f}' fill='#c7dced' stroke='#8fb0cc' stroke-width='5'/>")
    # grietas («rayas de tigre») arriba, donde saldrán los géiseres
    col = mix("#5f9fd6", "#7ff3ff", rev)
    for i, (a0, a1) in enumerate(((-140, -112), (-118, -88), (-96, -66), (-74, -46))):
        rr = R * 0.78 + i * 6
        p0 = (rr * math.cos(math.radians(a0)), rr * math.sin(math.radians(a0)))
        p1 = (rr * math.cos(math.radians(a1)), rr * math.sin(math.radians(a1)))
        g.append(f"<path d='M{p0[0]:.0f} {p0[1]:.0f} Q{(p0[0] + p1[0]) / 2 * 0.9:.0f} {(p0[1] + p1[1]) / 2 * 0.9 + 14:.0f} {p1[0]:.0f} {p1[1]:.0f}' "
                 f"fill='none' stroke='{INK}' stroke-width='{14 + 4 * rev:.0f}' stroke-linecap='round'/>")
        g.append(f"<path d='M{p0[0]:.0f} {p0[1]:.0f} Q{(p0[0] + p1[0]) / 2 * 0.9:.0f} {(p0[1] + p1[1]) / 2 * 0.9 + 14:.0f} {p1[0]:.0f} {p1[1]:.0f}' "
                 f"fill='none' stroke='{col}' stroke-width='{7 + 4 * rev:.0f}' stroke-linecap='round'/>")
    # brillo de luz de lado
    g.append(f"<ellipse cx='-95' cy='-120' rx='70' ry='40' fill='#ffffff' opacity='0.55' transform='rotate(-35 -95 -120)'/>")
    g.append("</g>")
    # corte en cuña: hielo, océano y núcleo de roca
    if corte > 0.01:
        a0, a1 = 108, 108 + 70 * corte
        g.append(f"<clipPath id='cuna'><path d='{sector(R - 3, a0, a1)}'/></clipPath><g clip-path='url(#cuna)'>")
        g.append(f"<circle r='{R}' fill='#e4f3ff'/>")
        g.append(f"<circle r='{R * 0.8:.0f}' fill='#1f6fc4' stroke='{INK}' stroke-width='6'/>")
        for k in range(3):
            rr = R * (0.52 + 0.09 * k) + 5 * math.sin(t * 5 + k)
            g.append(f"<circle r='{rr:.0f}' fill='none' stroke='#6fc3ff' stroke-width='6' stroke-dasharray='26 22' "
                     f"stroke-dashoffset='{-t * 60 * (1 + k * 0.3):.0f}' opacity='0.8'/>")
        g.append(f"<circle r='{R * 0.42:.0f}' fill='#9a6a45' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<circle cx='-40' cy='45' r='18' fill='#7c5235'/><circle cx='-70' cy='15' r='10' fill='#7c5235'/>")
        g.append("</g>")
        g.append(f"<path d='{sector(R - 3, a0, a1)}' fill='none' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>")
    # cara
    blink = 0.12 if ((t + 1.0) % 2.7) < 0.13 else 1.0
    eye_r = 36 * (1 + 0.22 * rev)
    for ex in (10, 135):
        g.append(f"<ellipse cx='{ex}' cy='-60' rx='{eye_r:.1f}' ry='{eye_r * 1.12 * blink:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
        if blink > 0.5:
            look = lerp(0, -8, seg(t, 6.3, 7.0))
            g.append(f"<circle cx='{ex + 4:.0f}' cy='{-56 + look:.0f}' r='{19 * (1 + 0.1 * rev):.1f}' fill='{INK}'/>")
            g.append(f"<circle cx='{ex - 4:.0f}' cy='{-66 + look:.0f}' r='7' fill='#ffffff'/>")
    for cx in (-25, 180):
        g.append(f"<ellipse cx='{cx}' cy='-5' rx='26' ry='14' fill='#ffb3c7' opacity='0.75'/>")
    if rev < 0.5:
        g.append(f"<path d='M55 15 Q72 {37 - 10 * tr:.0f} 95 15' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='75' cy='30' rx='{20 + 4 * math.sin(t * 6):.0f}' ry='26' fill='#5a2230' stroke='{INK}' stroke-width='7'/>")
    # destellos de hielo
    for ang, rr, ph in SPARK:
        a = clamp(math.sin(t * 2.4 + ph * 2.1)) * (1 - 0.5 * rev)
        if a > 0.05:
            px, py = R * rr * math.cos(ang) * 0.95, R * rr * math.sin(ang) * 0.95
            if 108 <= math.degrees(ang) % 360 <= 178 and corte > 0.1: continue
            sz = 12 * a
            g.append(f"<path d='M{px:.0f} {py - sz:.0f} L{px + sz * 0.3:.0f} {py:.0f} L{px:.0f} {py + sz:.0f} L{px - sz * 0.3:.0f} {py:.0f} Z' fill='#ffffff' opacity='{a:.2f}'/>")
    g.append("</g>")
    return "".join(g), x, y, sc


def geiseres(t, x, y, sc):
    if t < REVELACION - 0.1:
        return ""
    s = []
    for j, (ang, L, d) in enumerate(JETS):
        k = seg(t, REVELACION - 0.05 + d, REVELACION + 0.6 + d)
        if k <= 0: continue
        a = math.radians(ang)
        bx, by = x + R * sc * 0.86 * math.cos(a), y + R * sc * 0.86 * math.sin(a)
        ln = L * k * (1 + 0.05 * math.sin(t * 9 + j))
        ex, ey = bx + ln * math.cos(a), by + ln * math.sin(a)
        nx, ny = -math.sin(a), math.cos(a)
        w0, w1 = 12, 70 + 10 * math.sin(t * 7 + j)
        pts = [(bx + nx * w0, by + ny * w0), (ex + nx * w1, ey + ny * w1), (ex - nx * w1, ey - ny * w1), (bx - nx * w0, by - ny * w0)]
        tx, ty = ex + math.cos(a) * w1 * 1.1, ey + math.sin(a) * w1 * 1.1
        d_ = (f"M{pts[0][0]:.0f} {pts[0][1]:.0f} L{pts[1][0]:.0f} {pts[1][1]:.0f} "
              f"C{pts[1][0] + math.cos(a) * w1:.0f} {pts[1][1] + math.sin(a) * w1:.0f} {pts[2][0] + math.cos(a) * w1:.0f} {pts[2][1] + math.sin(a) * w1:.0f} {pts[2][0]:.0f} {pts[2][1]:.0f} "
              f"L{pts[3][0]:.0f} {pts[3][1]:.0f} Z")
        s.append(f"<path d='{d_}' fill='url(#chorro{j})' stroke='#9fe6ff' stroke-width='5' stroke-opacity='{0.6 * k:.2f}' opacity='{0.95 * k:.2f}'/>")
        # nubecitas de vapor a lo largo del chorro
        for q in range(4):
            f = ((t - REVELACION) * 0.7 + q / 4 + j * 0.13) % 1
            if f > k: continue
            qx, qy = bx + ln * f * math.cos(a) + nx * 18 * math.sin(t * 5 + q), by + ln * f * math.sin(a) + ny * 18 * math.sin(t * 5 + q)
            qr = 16 + 40 * f
            s.append(f"<circle cx='{qx:.0f}' cy='{qy:.0f}' r='{qr:.0f}' fill='#f2fcff' stroke='#8fdcff' stroke-width='4' opacity='{0.75 * (1 - f) * k:.2f}'/>")
        s.append(f"<defs><linearGradient id='chorro{j}' gradientUnits='userSpaceOnUse' x1='{bx:.0f}' y1='{by:.0f}' x2='{ex:.0f}' y2='{ey:.0f}'>"
                 f"<stop offset='0' stop-color='#ffffff' stop-opacity='1'/><stop offset='0.5' stop-color='#bff4ff' stop-opacity='0.75'/>"
                 f"<stop offset='1' stop-color='#9fe6ff' stop-opacity='0.3'/></linearGradient></defs>")
    # granos de hielo que salen disparados
    for jj, ph, off, rr in PART:
        ang, L, d = JETS[jj]
        if t < REVELACION + d: continue
        a = math.radians(ang)
        f = ((t - REVELACION - d) * 0.9 + ph) % 1
        bx, by = x + R * sc * 0.88 * math.cos(a), y + R * sc * 0.88 * math.sin(a)
        dist = f * L * 1.1
        spread = off * 60 * f
        px = bx + dist * math.cos(a) - math.sin(a) * spread
        py = by + dist * math.sin(a) + math.cos(a) * spread
        op = (1 - f) * seg(t, REVELACION + d, REVELACION + d + 0.3)
        s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{rr * (1 - 0.4 * f):.1f}' fill='#ffffff' stroke='#7fcfff' stroke-width='2' opacity='{op:.2f}'/>")
    return "".join(s)


def frame(t):
    rev = seg(t, REVELACION - 0.05, REVELACION + 0.35)
    flash = clamp(1 - (t - REVELACION) / 0.45) if t >= REVELACION else 0
    top = mix("#0b1030", "#0f1a44", rev); mid = mix("#1f1650", "#20306e", rev); low = mix("#311a5c", "#2b4a8a", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<radialGradient id='hielo' cx='0.38' cy='0.32' r='0.75'><stop offset='0' stop-color='#ffffff'/>"
            "<stop offset='0.6' stop-color='#e6f2fb'/><stop offset='1' stop-color='#a9c8e3'/></radialGradient>"
            f"<radialGradient id='halo'><stop offset='0.7' stop-color='#bfe9ff' stop-opacity='{0.35 + 0.4 * rev:.2f}'/>"
            "<stop offset='1' stop-color='#bfe9ff' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='neb' cx='0.5' cy='0.5' r='0.5'><stop offset='0' stop-color='#7a4fd0' stop-opacity='0.45'/>"
            "<stop offset='1' stop-color='#7a4fd0' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.13 * seg(t, REVELACION, REVELACION + 1.0)
    inner = [estrellas(t)]
    # nebulosa suave que deriva
    inner.append(f"<ellipse cx='{250 + 30 * math.sin(t * 0.4):.0f}' cy='1180' rx='420' ry='260' fill='url(#neb)'/>")
    inner.append(f"<ellipse cx='{900 - 25 * math.sin(t * 0.5):.0f}' cy='1700' rx='380' ry='240' fill='url(#neb)'/>")
    # cometa pequeño que cruza al fondo
    cxm = lerp(-120, 1250, (t / 10.0))
    inner.append(f"<path d='M{cxm - 150:.0f} {870 + cxm * 0.12 - 20:.0f} L{cxm:.0f} {870 + cxm * 0.12:.0f}' stroke='#cfe6ff' stroke-width='5' stroke-linecap='round' opacity='0.5'/>"
                 f"<circle cx='{cxm:.0f}' cy='{870 + cxm * 0.12:.0f}' r='7' fill='#ffffff' opacity='0.85'/>")
    inner.append(saturno(t))
    luna, x, y, sc = enceladus(t)
    inner.append(geiseres(t, x, y, sc))
    inner.append(luna)
    s.append(zoom(CX0, 1350, z, "".join(inner)))
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#d8f6ff' opacity='{0.55 * flash:.2f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
