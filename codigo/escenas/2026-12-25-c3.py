"""2026-12-25-c3 · Salida de la Tierra (Apolo 8, Nochebuena de 1968).

Una nave original (cápsula cónica + módulo de servicio) da vueltas a la Luna; de pronto la Tierra
asoma por el horizonte lunar y en la REVELACION un destello de cámara la ilumina con un halo azul
y la cámara se acerca. Protagonistas y acción por debajo de y = 1000; arriba solo estrellas.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.0    # la Tierra ya ha salido: destello de la foto + halo azul
MUSICA = 4

rng = np.random.default_rng(1968)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1500), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(110)]
CRATERS = [(140, 1560, 70), (420, 1520, 40), (820, 1600, 90), (980, 1500, 34), (300, 1700, 55),
           (640, 1760, 80), (60, 1820, 46), (930, 1840, 60), (500, 1880, 36), (760, 1690, 28)]
DUST = [(rng.uniform(0, W), rng.uniform(1450, 1920), rng.uniform(2, 5), rng.uniform(0, 6.28)) for _ in range(26)]

EX, EY0, EY1, ER = 720, 1680, 1215, 200     # Tierra: x, y escondida, y final, radio


def tierra(t, ey):
    """Tierra caricatura: océano azul, continentes inventados, nubes que giran, cara que aparece."""
    rot = t * 18
    g = [f"<clipPath id='ec'><circle cx='{EX}' cy='{ey:.1f}' r='{ER}'/></clipPath>"]
    g.append(f"<circle cx='{EX}' cy='{ey:.1f}' r='{ER}' fill='#2f8fe6' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<g clip-path='url(#ec)'>")
    # continentes (formas genéricas) que se desplazan: el planeta gira
    for i, (dx, dy, s) in enumerate([(-90, -60, 1.0), (40, 30, 1.25), (-20, 110, 0.8), (150, -90, 0.9)]):
        x = EX + ((dx + rot + 260) % 520) - 260
        g.append(f"<g transform='translate({x:.1f},{ey + dy:.1f}) scale({s})'>"
                 f"<path d='M-60 -10 Q-50 -55 0 -45 Q40 -70 70 -30 Q95 0 60 25 Q30 60 -10 40 Q-55 45 -60 -10 Z' "
                 f"fill='#4fbf5a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M-20 -15 Q0 -35 25 -20 Q30 0 5 5 Q-20 5 -20 -15 Z' fill='#c9a25a' opacity='0.8'/></g>")
    # nubes blancas
    for i, (dx, dy, s) in enumerate([(-120, -110, 1.0), (60, -20, 0.8), (-40, 70, 1.1), (120, 120, 0.7)]):
        x = EX + ((dx + rot * 1.6 + 300) % 600) - 300
        g.append(f"<path transform='translate({x:.1f},{ey + dy:.1f}) scale({s})' d='M-60 0 Q-55 -22 -25 -18 Q-10 -38 20 -26 Q50 -30 60 0 Z' "
                 f"fill='#ffffff' opacity='0.92'/>")
    # sombra (la Tierra se ve en fase, como en la foto)
    g.append(f"<circle cx='{EX - 150}' cy='{ey + 40:.1f}' r='{ER + 40}' fill='#0a1630' opacity='0.45'/>")
    g.append("</g>")
    # cara: aparece al asomar del todo
    face = seg(t, 6.2, 7.0)
    if face > 0:
        blink = 0.15 if (t % 2.7) < 0.13 else 1.0
        for ex in (-45, 45):
            g.append(f"<g transform='translate({EX + ex + 20},{ey - 15:.1f}) scale({face:.3f},{face * blink:.3f})'>"
                     f"<ellipse rx='20' ry='26' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                     f"<circle cx='3' cy='4' r='11' fill='{INK}'/><circle cx='-2' cy='-2' r='4' fill='#fff'/></g>")
        g.append(f"<path d='M{EX - 5} {ey + 35:.1f} Q{EX + 20} {ey + 35 + 28 * face:.1f} {EX + 45} {ey + 35:.1f}' fill='none' "
                 f"stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
        g.append(f"<ellipse cx='{EX - 40}' cy='{ey + 25:.1f}' rx='16' ry='9' fill='#ff8fb0' opacity='{0.7 * face:.2f}'/>"
                 f"<ellipse cx='{EX + 85}' cy='{ey + 25:.1f}' rx='16' ry='9' fill='#ff8fb0' opacity='{0.7 * face:.2f}'/>")
    g.append(f"<circle cx='{EX}' cy='{ey:.1f}' r='{ER}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(g)


def nave(t):
    """Nave original: cápsula cónica con dos ventanas-ojo + módulo de servicio cilíndrico y tobera."""
    x = lerp(70, 280, seg(t, 0, 3.0)) + 18 * math.sin(t * 1.3)
    y = 1080 + 22 * math.sin(t * 1.7)
    ang = -8 + 5 * math.sin(t * 1.1)
    look = seg(t, 5.0, 6.0)            # se gira a mirar a la Tierra
    flash = seg(t, 6.85, 7.0) * (1 - seg(t, 7.05, 7.6))
    blink = 0.15 if (t % 3.3) < 0.12 else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>"]
    # propulsor encendido (llama que parpadea) al entrar
    fl = 1 - seg(t, 2.6, 3.4)
    if fl > 0:
        L = (60 + 25 * math.sin(t * 40)) * fl
        g.append(f"<path d='M-205 -22 L{-205 - L:.0f} 0 L-205 22 Z' fill='#ffb347' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
        g.append(f"<path d='M-205 -10 L{-205 - L * 0.55:.0f} 0 L-205 10 Z' fill='#fff3a8'/>")
    # tobera
    g.append(f"<path d='M-150 -26 L-205 -42 L-205 42 L-150 26 Z' fill='#6c7380' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # módulo de servicio
    g.append(f"<rect x='-150' y='-62' width='150' height='124' rx='10' fill='#dfe4ea' stroke='{INK}' stroke-width='{LW}'/>")
    for px in (-118, -78, -38):
        g.append(f"<line x1='{px}' y1='-58' x2='{px}' y2='58' stroke='#aab3be' stroke-width='5'/>")
    g.append(f"<rect x='-140' y='-20' width='34' height='40' rx='5' fill='#ff7a45' stroke='{INK}' stroke-width='5'/>")
    # antena
    g.append(f"<line x1='-90' y1='62' x2='-110' y2='110' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
             f"<ellipse cx='-112' cy='116' rx='26' ry='10' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    # cápsula cónica
    g.append(f"<path d='M0 -66 L150 -20 Q168 0 150 20 L0 66 Z' fill='#f2f4f7' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-6' y='-70' width='16' height='140' rx='6' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>")
    # ventanas-ojo
    lx = lerp(0, 6, look); ly = lerp(0, 5, look)
    for ex, ey in ((52, -22), (52, 24)):
        g.append(f"<circle cx='{ex}' cy='{ey}' r='19' fill='{mix('#1e2a38', '#cfefff', flash)}' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<g transform='translate({ex + lx:.1f},{ey + ly:.1f}) scale(1,{blink})'><circle r='9' fill='#5ec8ff'/>"
                 f"<circle cx='-3' cy='-4' r='4' fill='#fff'/></g>")
    # luz de la punta
    g.append(f"<circle cx='158' cy='0' r='9' fill='{mix('#ff5a5f', '#ffffff', 0.5 + 0.5 * math.sin(t * 6))}' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rise = seg(t, 3.8, 6.9)
    ey = lerp(EY0, EY1, rise)
    reveal = seg(t, 6.9, 7.6)
    flash = seg(t, 6.9, 7.0) * (1 - seg(t, 7.0, 7.7))
    defs = ("<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'>"
            f"<stop offset='0' stop-color='#05060f'/><stop offset='0.7' stop-color='{mix('#0b1030', '#10275a', reveal)}'/>"
            f"<stop offset='1' stop-color='{mix('#141a40', '#1d3f86', reveal)}'/></linearGradient>"
            "<radialGradient id='halo'>"
            f"<stop offset='0.45' stop-color='#9fdcff' stop-opacity='{0.75 * reveal:.3f}'/>"
            f"<stop offset='0.7' stop-color='#3d8fe0' stop-opacity='{0.35 * reveal:.3f}'/>"
            "<stop offset='1' stop-color='#1d4fa8' stop-opacity='0'/></radialGradient>"
            "<linearGradient id='moon' x1='0' y1='0' x2='0' y2='1'>"
            f"<stop offset='0' stop-color='{mix('#a9a9b8', '#c9ccdc', reveal)}'/><stop offset='1' stop-color='#6e6e80'/></linearGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # estrellas (fuera del zoom para que arriba quede tranquilo)
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.45 * math.sin(t * 2.6 + ph)
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    z = 1 + 0.15 * seg(t, 6.9, 9.6)
    c = []
    # halo de la Tierra
    c.append(f"<circle cx='{EX}' cy='{ey:.1f}' r='{ER * 1.9:.0f}' fill='url(#halo)'/>")
    c.append(tierra(t, ey))
    # superficie lunar (tapa la Tierra mientras sale): horizonte curvo
    c.append(f"<path d='M-60 1440 Q540 1360 1140 1440 L1140 1980 L-60 1980 Z' fill='url(#moon)' stroke='{INK}' stroke-width='{LW}'/>")
    c.append(f"<path d='M-60 1640 Q300 1590 640 1630 T1140 1610 L1140 1980 L-60 1980 Z' fill='#7d7d90' stroke='{INK}' stroke-width='{LW}'/>")
    for cx, cy, r in CRATERS:
        c.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{r}' ry='{r * 0.38:.0f}' fill='#5d5d70' stroke='{INK}' stroke-width='6'/>"
                 f"<ellipse cx='{cx + r * 0.12:.0f}' cy='{cy + r * 0.06:.0f}' rx='{r * 0.75:.0f}' ry='{r * 0.24:.0f}' fill='#4a4a5c'/>")
    # polvo brillante flotando sobre el suelo
    for px, py, pr, ph in DUST:
        yy = py - 30 * ((t * 0.4 + ph) % 1)
        c.append(f"<circle cx='{px:.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#e6e8f5' opacity='{0.35 + 0.25 * math.sin(t * 3 + ph):.2f}'/>")
    c.append(nave(t))
    s.append(zoom(560, 1280, z, "".join(c)))
    # destello de la foto
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.85 * flash:.3f}'/>")
    s.append("</svg>")
    return "".join(s)
