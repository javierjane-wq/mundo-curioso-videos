"""2026-12-11-c2 · Júpiter tiene el día más corto del sistema solar: gira sobre sí mismo en unas 10 horas (9,9 h).

0-2,3 s   Júpiter (con cara) entra desde la derecha girando despacio: bandas y Gran Mancha Roja que avanzan
2,3-5     aparece la pequeña Tierra a su lado, girando tranquila (un día = 24 h)
5-7,3     tensión: Júpiter empieza a girar cada vez más rápido (líneas de velocidad, la luna da vueltas)
7,3       REVELACION: gira a toda velocidad, halo dorado, destellos, cara de sorpresa y zoom
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.3
MUSICA = 4

rng = np.random.default_rng(23)
STARS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(110)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(380, 520), rng.uniform(0, 1)) for _ in range(14)]
ROCKS = [(rng.uniform(0, 1), rng.uniform(1780, 1880), rng.uniform(14, 26), rng.uniform(30, 60)) for _ in range(5)]

JR = 330           # radio de Júpiter
JX_FIN, JY = 640, 1440
EX, EY, ER = 175, 1165, 78


def velocidad(t):
    """Vueltas por segundo del dibujo de Júpiter (lento -> muy rápido)."""
    return 0.10 + 0.55 * seg(t, 4.9, 7.0) + 0.75 * seg(t, 7.0, 7.6)


def fase(t):
    n = 240; dt = t / n
    return sum(velocidad((i + 0.5) * dt) for i in range(n)) * dt


def jupiter_x(t):
    return lerp(1350, JX_FIN, seg(t, 0, 1.8))


def jupiter(t):
    x = jupiter_x(t)
    ph = fase(t)
    rev = seg(t, 7.2, 8.0)
    sat = 0.25 * rev
    wob = 4 * math.sin(t * 2.2)
    g = [f"<g transform='translate({x:.1f},{JY + wob:.1f})'>"]
    g.append(f"<ellipse cx='0' cy='0' rx='{JR + 14}' ry='{JR + 14}' fill='#000' opacity='0.0'/>")
    g.append(f"<circle r='{JR}' fill='{mix('#f4e4c4', '#fff0cf', sat)}'/>")
    g.append("<g clip-path='url(#jclip)'>")
    # cinturones (bandas oscuras) con bordes ondulados que corren hacia la derecha
    belts = [(-300, -250, '#c98a55', 0.0), (-205, -150, '#d49a63', 1.3), (-95, -35, '#b8703f', 2.1),
             (25, 70, '#d9a36a', 0.7), (135, 205, '#b8703f', 1.7), (245, 290, '#c98a55', 2.6)]
    for y0, y1, col, off in belts:
        c = mix(col, '#e8823a', sat)
        sh = ph * 2 * JR * 1.6 + off * 90
        top = [(xx, y0 + 7 * math.sin((xx - sh) / 38 + off)) for xx in range(-JR - 20, JR + 41, 20)]
        bot = [(xx, y1 + 7 * math.sin((xx - sh) / 45 + off * 2)) for xx in range(JR + 40, -JR - 21, -20)]
        d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in top + bot) + " Z"
        g.append(f"<path d='{d}' fill='{c}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    # remolinos blancos y Gran Mancha Roja (giran con el planeta)
    manchas = [(0.30, 200, 74, 36, '#d4462f', '#f08a5d'), (0.75, -175, 34, 15, '#fff7e8', '#ffffff'),
               (0.05, -228, 28, 12, '#fff7e8', '#ffffff'), (0.55, 268, 30, 13, '#fff7e8', '#ffffff'),
               (0.92, -125, 26, 11, '#fff7e8', '#ffffff')]
    for off, ly, rx, ry, c1, c2 in manchas:
        lon = ((ph + off) % 1.0) * 2 * math.pi - math.pi
        if math.cos(lon) <= 0.05:
            continue
        rl = math.sqrt(max(0, JR * JR - ly * ly))
        mx_ = rl * math.sin(lon)
        k = math.cos(lon)
        g.append(f"<g transform='translate({mx_:.1f},{ly}) scale({k:.3f},1)'>"
                 f"<ellipse rx='{rx}' ry='{ry}' fill='{c1}' stroke='{INK}' stroke-width='5'/>"
                 f"<ellipse rx='{rx * 0.55:.0f}' ry='{ry * 0.5:.0f}' fill='{c2}' opacity='0.8'/></g>")
    # sombra del lado contrario al Sol (luz desde la izquierda)
    g.append(f"<circle r='{JR}' fill='url(#jshade)'/>")
    g.append("</g>")
    g.append(f"<circle r='{JR}' fill='none' stroke='{INK}' stroke-width='{LW + 2}'/>")
    # brillo
    g.append(f"<path d='M{-JR * 0.72:.0f} {-JR * 0.45:.0f} Q{-JR * 0.6:.0f} {-JR * 0.78:.0f} {-JR * 0.25:.0f} {-JR * 0.86:.0f}' "
             f"fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.75'/>")
    # cara (fija, mirando a la Tierra; sorpresa en la revelación)
    blink = 0.12 if (t % 2.9) < 0.12 or 4.3 < t < 4.42 else 1.0
    look = lerp(0, -14, seg(t, 2.4, 3.0)) * (1 - seg(t, 6.6, 7.2))
    dizzy = seg(t, 5.6, 6.4) * (1 - seg(t, 7.1, 7.3))
    big = 1 + 0.22 * rev
    for ex in (-105, 105):
        g.append(f"<ellipse cx='{ex}' cy='-35' rx='{56 * big:.1f}' ry='{62 * big:.1f}' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>")
        if dizzy > 0.3:
            # ojos que dan vueltas (mareo)
            a = t * 900
            g.append(f"<g transform='translate({ex},-35) rotate({a:.0f})'>"
                     f"<path d='M0 0 m-6 0 a6 6 0 1 1 12 0 a12 12 0 1 1 -24 0 a18 18 0 1 1 36 0 a24 24 0 1 1 -48 0' "
                     f"fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/></g>")
        else:
            g.append(f"<g transform='translate({ex + look:.1f},{-30:.1f}) scale(1,{blink})'>"
                     f"<circle r='{30 * (1 - 0.15 * rev):.1f}' fill='#2b1a3d'/><circle cx='-10' cy='-11' r='10' fill='#fff'/>"
                     f"<circle cx='9' cy='9' r='4.5' fill='#fff'/></g>")
    # mejillas
    for ex in (-175, 175):
        g.append(f"<ellipse cx='{ex}' cy='45' rx='34' ry='18' fill='#ff8a7a' opacity='0.55'/>")
    # boca: sonrisa -> mueca -> "¡oh!" grande
    if rev > 0.1:
        g.append(f"<ellipse cx='0' cy='80' rx='{26 + 14 * rev:.1f}' ry='{30 + 18 * rev:.1f}' fill='#7a2230' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<ellipse cx='0' cy='{96 + 10 * rev:.1f}' rx='{14 + 6 * rev:.1f}' ry='9' fill='#ff7a8a'/>")
    elif dizzy > 0.3:
        g.append(f"<path d='M-55 75 Q-28 55 0 75 Q28 95 55 75' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-60 60 Q0 120 60 60 Q0 92 -60 60 Z' fill='#7a2230' stroke='{INK}' stroke-width='{LW - 2}' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def luna(t, delante):
    """Pequeña luna que orbita a Júpiter (cada vez más rápido)."""
    x = jupiter_x(t)
    a = fase(t) * 2 * math.pi * 0.9 + 0.6
    lx = x + 470 * math.cos(a); ly = JY + 95 * math.sin(a) - 40
    if (math.sin(a) > 0) != delante:
        return ""
    return (f"<circle cx='{lx:.1f}' cy='{ly:.1f}' r='30' fill='#f5d76e' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='{lx - 8:.1f}' cy='{ly - 6:.1f}' r='7' fill='#e0a93a'/><circle cx='{lx + 10:.1f}' cy='{ly + 9:.1f}' r='5' fill='#e0a93a'/>")


def tierra(t):
    k = seg(t, 2.1, 2.7)
    if k <= 0:
        return ""
    sc = (1 + 0.15 * math.sin(math.pi * k)) * k
    bob = 6 * math.sin(t * 2.6 + 1)
    ph = t * 0.06
    g = [f"<g transform='translate({EX},{EY + bob:.1f}) scale({sc:.3f})'>"]
    g.append(f"<circle r='{ER}' fill='#3b8fe0'/>")
    g.append("<g clip-path='url(#eclip)'>")
    for off, cy, rx, ry in ((0.0, -25, 40, 28), (0.45, 30, 34, 38), (0.75, -45, 22, 14)):
        lon = ((ph + off) % 1.0) * 2 * math.pi - math.pi
        if math.cos(lon) <= 0.05:
            continue
        cx_ = ER * 0.95 * math.sin(lon)
        g.append(f"<g transform='translate({cx_:.1f},{cy}) scale({math.cos(lon):.3f},1)'>"
                 f"<ellipse rx='{rx}' ry='{ry}' fill='#5cc45a' stroke='{INK}' stroke-width='4'/></g>")
    g.append(f"<ellipse cx='0' cy='{-ER + 8}' rx='40' ry='14' fill='#f4fbff'/>")
    g.append(f"<circle r='{ER}' fill='url(#jshade)'/>")
    g.append("</g>")
    g.append(f"<circle r='{ER}' fill='none' stroke='{INK}' stroke-width='{LW - 1}'/>")
    blink = 0.12 if ((t + 1.3) % 3.3) < 0.12 else 1.0
    look = 8 * seg(t, 2.7, 3.2)
    for ex in (-24, 24):
        g.append(f"<ellipse cx='{ex}' cy='-6' rx='17' ry='20' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<g transform='translate({ex + look:.1f},-4) scale(1,{blink})'><circle r='9' fill='#2b1a3d'/>"
                 f"<circle cx='-3' cy='-4' r='3.5' fill='#fff'/></g>")
    g.append(f"<path d='M-16 26 Q0 40 16 26' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rev = seg(t, 7.2, 8.0)
    x = jupiter_x(t)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'>"
            f"<stop offset='0' stop-color='#0b1433'/><stop offset='0.55' stop-color='{mix('#1d1a4d', '#2b1f5e', rev)}'/>"
            f"<stop offset='1' stop-color='{mix('#33205a', '#4a2a66', rev)}'/></linearGradient>"
            f"<radialGradient id='sun'><stop offset='0' stop-color='#fff6d0' stop-opacity='0.9'/>"
            f"<stop offset='0.35' stop-color='#ffd36b' stop-opacity='0.45'/><stop offset='1' stop-color='#ff9a3d' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='halo'><stop offset='0.55' stop-color='#ffe28a' stop-opacity='{0.85 * rev:.3f}'/>"
            f"<stop offset='0.75' stop-color='#ffb347' stop-opacity='{0.5 * rev:.3f}'/><stop offset='1' stop-color='#ff7a3d' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='jshade' cx='0.36' cy='0.4' r='0.72'><stop offset='0.45' stop-color='#1a0f2e' stop-opacity='0'/>"
            f"<stop offset='0.8' stop-color='#1a0f2e' stop-opacity='0.22'/><stop offset='1' stop-color='#1a0f2e' stop-opacity='0.42'/></radialGradient>"
            f"<radialGradient id='neb'><stop offset='0' stop-color='#8a5cd6' stop-opacity='0.35'/><stop offset='1' stop-color='#8a5cd6' stop-opacity='0'/></radialGradient>"
            f"<clipPath id='jclip'><circle r='{JR}'/></clipPath><clipPath id='eclip'><circle r='{ER}'/></clipPath>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         f"<defs>{defs}</defs>", f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # nebulosas suaves y estrellas que titilan (fondo tranquilo arriba)
    s.append(f"<ellipse cx='{820 + 20 * math.sin(t * 0.4):.0f}' cy='520' rx='420' ry='260' fill='url(#neb)'/>")
    s.append(f"<ellipse cx='{180 - 15 * math.sin(t * 0.3):.0f}' cy='860' rx='360' ry='200' fill='url(#neb)'/>")
    for sx, sy, sr, p in STARS:
        a = 0.55 + 0.45 * math.sin(t * 2.6 + p)
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # estrella fugaz que cruza arriba
    k = seg(t, 3.0, 3.8)
    if 0 < k < 1:
        fx, fy = lerp(120, 760, k), lerp(240, 470, k)
        s.append(f"<line x1='{fx - 140:.0f}' y1='{fy - 50:.0f}' x2='{fx:.0f}' y2='{fy:.0f}' stroke='#fff' stroke-width='5' "
                 f"stroke-linecap='round' opacity='{math.sin(math.pi * k):.2f}'/>")
    z = 1 + 0.15 * seg(t, 7.2, 8.1)
    cuerpo = []
    # resplandor del Sol que ilumina desde la izquierda
    cuerpo.append(f"<circle cx='-60' cy='1500' r='520' fill='url(#sun)'/>")
    # halo dorado de la revelación + rayos
    if rev > 0:
        cuerpo.append(f"<circle cx='{x:.0f}' cy='{JY}' r='{JR * 1.9:.0f}' fill='url(#halo)'/>")
        for i in range(14):
            a = i * 2 * math.pi / 14 + t * 0.6
            r1, r2 = JR + 40, JR + lerp(60, 210, rev) + 25 * math.sin(t * 7 + i)
            cuerpo.append(f"<line x1='{x + r1 * math.cos(a):.0f}' y1='{JY + r1 * math.sin(a):.0f}' x2='{x + r2 * math.cos(a):.0f}' "
                          f"y2='{JY + r2 * math.sin(a):.0f}' stroke='#ffe9a8' stroke-width='14' stroke-linecap='round' opacity='{0.75 * rev:.2f}'/>")
    cuerpo.append(luna(t, False))
    # líneas de velocidad (giro rápido)
    sp = seg(t, 5.2, 6.8)
    if sp > 0:
        for i, (ry, w) in enumerate(((-250, 0.55), (-120, 0.75), (40, 0.8), (190, 0.7), (290, 0.45))):
            ox = ((t * 900 + i * 230) % 500) - 250
            half = JR * math.sqrt(1 - (ry / (JR + 40)) ** 2) + 60
            cuerpo.append(f"<path d='M{x - half:.0f} {JY + ry:.0f} Q{x:.0f} {JY + ry + 30:.0f} {x + half:.0f} {JY + ry:.0f}' "
                          f"fill='none' stroke='#fff' stroke-width='9' stroke-linecap='round' stroke-dasharray='90 70' "
                          f"stroke-dashoffset='{ox:.0f}' opacity='{0.85 * sp * w:.2f}'/>")
    cuerpo.append(jupiter(t))
    cuerpo.append(luna(t, True))
    # flechas curvas de giro alrededor de Júpiter
    if sp > 0:
        for side in (-1, 1):
            a0 = t * 4.5
            cuerpo.append(f"<g transform='translate({x:.0f},{JY}) rotate({math.degrees(a0) % 360:.0f})' opacity='{0.9 * sp * (1 - 0.5 * rev):.2f}'>"
                          f"<path d='M{side * (JR + 60)} -60 A{JR + 60} {JR + 60} 0 0 1 {side * (JR + 60) * 0.85:.0f} {side * 190}' "
                          f"fill='none' stroke='#ffd23f' stroke-width='14' stroke-linecap='round'/></g>")
    cuerpo.append(tierra(t))
    # destellos de la revelación
    for a, r, d in SPARK:
        kk = seg(t, 7.3 + d * 0.5, 7.7 + d * 0.5)
        if kk > 0:
            px = x + r * 1.0 * math.cos(a + t * 0.3); py = JY + r * math.sin(a + t * 0.3)
            sz = 26 * kk * (0.7 + 0.3 * math.sin(t * 9 + a * 5))
            s4 = (f"M{px:.0f} {py - sz:.0f} Q{px:.0f} {py:.0f} {px + sz:.0f} {py:.0f} Q{px:.0f} {py:.0f} {px:.0f} {py + sz:.0f} "
                  f"Q{px:.0f} {py:.0f} {px - sz:.0f} {py:.0f} Q{px:.0f} {py:.0f} {px:.0f} {py - sz:.0f} Z")
            cuerpo.append(f"<path d='{s4}' fill='#fff6c2' stroke='{INK}' stroke-width='3'/>")
    # asteroides que pasan abajo
    for u, ry, rr, sp_ in ROCKS:
        rx = ((u * 1300 + t * sp_) % 1300) - 110
        cuerpo.append(f"<ellipse cx='{rx:.0f}' cy='{ry:.0f}' rx='{rr * 1.3:.0f}' ry='{rr:.0f}' fill='#8c7a9c' stroke='{INK}' stroke-width='6' "
                      f"transform='rotate({t * 40 + u * 300:.0f} {rx:.0f} {ry:.0f})'/>")
    s.append(zoom(x, JY, z, "".join(cuerpo)))
    s.append("</svg>")
    return "".join(s)
