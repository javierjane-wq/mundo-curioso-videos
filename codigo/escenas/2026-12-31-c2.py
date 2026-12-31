"""El Sol es blanco: desde la Tierra lo vemos amarillo porque el aire dispersa su luz azul,
pero desde el espacio se ve blanco (Stanford Solar Center).

0-2,5 s  el Sol (con cara) sale sobre el mar, amarillo-anaranjado.
2,5-5 s  de día sobre la playa: amarillo; nubes, olas, gaviotas.
5-7 s    un cohete sube: el mar baja y desaparece, el cielo azul se vuelve negro espacial.
7 s      REVELACION: en el espacio el Sol se vuelve BLANCO, gran halo blanco, zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso, zoom

DUR = 10.0
REVELACION = 7.0    # el Sol se vuelve blanco
MUSICA = 2

rng = np.random.default_rng(31)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1900), rng.uniform(2.5, 6), rng.uniform(0, 6.28)) for _ in range(90)]
SX, SY0, SY1, SR = 640, 1590, 1250, 150
CONT = ('M-180 0 Q-200 -70 -120 -90 Q-90 -150 -20 -120 Q40 -170 90 -110 Q170 -120 190 -40 '
        'Q230 30 150 60 Q110 120 40 80 Q-20 130 -80 70 Q-170 80 -180 0 Z')


def sol(t):
    y = lerp(SY0, SY1, seg(t, 0, 2.3))
    blanco = seg(t, REVELACION - 0.15, REVELACION + 0.55)
    naranja = 1 - seg(t, 0.3, 2.6)
    cuerpo = mix(mix("#ffd23f", "#ffa52e", naranja), "#fffdf6", blanco)
    rayo = mix(mix("#ffb21f", "#ff8a1f", naranja), "#ffffff", blanco)
    borde = mix(INK, "#c9d8ff", blanco * 0.55)
    rot = t * 14
    esc = 1 + 0.035 * pulso(t, 1.6) + 0.12 * math.sin(math.pi * clamp((t - REVELACION) / 0.6)) * (t > REVELACION)
    g = [f"<g transform='translate({SX},{y:.1f}) scale({esc:.4f})'>"]
    # halo de luz
    g.append(f"<circle r='{lerp(300, 330, (pulso(t, 2) + 1) / 2):.0f}' fill='url(#glow)'/>")
    # rayos (triángulos que giran)
    g.append(f"<g transform='rotate({rot:.1f})'>")
    for i in range(12):
        a = i * 30
        largo = 228 + 14 * math.sin(t * 5 + i)
        g.append(f"<path d='M-26 -{SR - 10} L0 -{largo:.0f} L26 -{SR - 10} Z' fill='{rayo}' stroke='{borde}' "
                 f"stroke-width='7' stroke-linejoin='round' transform='rotate({a})'/>")
    g.append("</g>")
    g.append(f"<circle r='{SR}' fill='{cuerpo}' stroke='{borde}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='-50' cy='-55' r='34' fill='#ffffff' opacity='0.45'/>")
    # cara
    sorpresa = seg(t, 5.6, 6.4) * (1 - seg(t, REVELACION + 0.5, REVELACION + 1.0))
    alegria = seg(t, REVELACION + 0.5, REVELACION + 1.0)
    parp = 0.12 if (t % 2.9) < 0.13 else 1.0
    ojo_r = 25 + 7 * sorpresa
    mirar_y = -8 * sorpresa
    for ex in (-50, 50):
        g.append(f"<g transform='translate({ex},-12) scale(1,{parp})'>"
                 f"<ellipse rx='{ojo_r * 0.85:.1f}' ry='{ojo_r:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{ex * 0.08:.1f}' cy='{3 + mirar_y:.1f}' r='{13 + 2 * sorpresa:.1f}' fill='{INK}'/>"
                 f"<circle cx='{ex * 0.08 - 5:.1f}' cy='{-3 + mirar_y:.1f}' r='5' fill='#fff'/></g>")
    for cx in (-92, 92):
        g.append(f"<ellipse cx='{cx}' cy='40' rx='24' ry='14' fill='#ff7a7a' opacity='{0.75 - 0.3 * blanco:.2f}'/>")
    if sorpresa > 0.5 and alegria < 0.5:
        g.append(f"<ellipse cx='0' cy='62' rx='20' ry='{22 * sorpresa:.1f}' fill='#7a2a1a' stroke='{INK}' stroke-width='6'/>")
    else:
        abre = 18 + 22 * alegria
        g.append(f"<path d='M-48 48 Q0 {48 + abre + 26:.0f} 48 48 Q0 {48 + abre * 0.5:.0f} -48 48 Z' fill='#7a2a1a' "
                 f"stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def nube(x, y, s, col):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s})'>"
            f"<path d='M0 60 Q-10 10 45 18 Q60 -30 115 -8 Q160 -35 190 15 Q245 15 235 60 Z' fill='{col}' "
            f"stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def gaviota(x, y, k):
    a = 18 * math.sin(k)
    return (f"<path d='M{x - 34:.0f} {y - a:.0f} Q{x - 16:.0f} {y - 18:.0f} {x:.0f} {y:.0f} "
            f"Q{x + 16:.0f} {y - 18:.0f} {x + 34:.0f} {y - a:.0f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")


def suelo(t, d):
    """Mar, olas, playa y palmera; se desplaza hacia abajo d píxeles al subir el cohete."""
    g = [f"<g transform='translate(0,{d:.1f})'>"]
    g.append(f"<rect x='0' y='1500' width='{W}' height='600' fill='#2f8fd8' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='0' y='1500' width='{W}' height='60' fill='#5fb4ee'/>")
    g.append(f"<line x1='0' y1='1500' x2='{W}' y2='1500' stroke='{INK}' stroke-width='{LW}'/>")
    # reflejo del Sol en el agua
    for i, yy in enumerate((1530, 1575, 1625, 1680)):
        w = 190 - i * 30 + 15 * math.sin(t * 3 + i)
        g.append(f"<rect x='{SX - w / 2:.0f}' y='{yy}' width='{w:.0f}' height='14' rx='7' fill='#ffe27a' opacity='0.85'/>")
    for row, yy in enumerate((1600, 1700, 1800)):
        off = (t * (40 + 15 * row)) % 160
        for i in range(-1, 9):
            x = i * 160 + off - 80 * row
            g.append(f"<path d='M{x:.0f} {yy} q30 -22 60 0' fill='none' stroke='#d6efff' stroke-width='7' stroke-linecap='round'/>")
    # playa
    g.append(f"<path d='M-20 1760 Q260 1700 560 1790 Q800 1860 1100 1830 L1100 1960 L-20 1960 Z' fill='#f5d38a' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-20 1760 Q260 1700 560 1790 Q800 1860 1100 1830' fill='none' stroke='#ffffff' stroke-width='8' opacity='0.7'/>")
    for x, y in ((180, 1830), (420, 1870), (700, 1890)):
        g.append(f"<path d='M{x} {y} q14 -26 28 0 z' fill='#ff9a8a' stroke='{INK}' stroke-width='5'/>")
    # palmera
    bal = 4 * math.sin(t * 1.8)
    g.append(f"<g transform='translate(930,1850) rotate({bal:.1f})'>"
             f"<path d='M-14 0 Q-30 -150 10 -300 L30 -296 Q-8 -150 14 0 Z' fill='#b9773e' stroke='{INK}' stroke-width='7'/>")
    for a in (-160, -120, -60, -20, 30):
        g.append(f"<path d='M20 -298 q60 -40 130 10 q-70 -10 -130 -10 z' fill='#3fb85a' stroke='{INK}' stroke-width='6' "
                 f"stroke-linejoin='round' transform='rotate({a + 90} 20 -298)'/>")
    g.append(f"<circle cx='12' cy='-292' r='16' fill='#7a4a24' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='32' cy='-286' r='15' fill='#7a4a24' stroke='{INK}' stroke-width='5'/></g>")
    g.append("</g>")
    return "".join(g)


def tierra(t, top):
    """Borde de la Tierra visto desde el espacio (con su capa de aire azul)."""
    R = 2600
    cy = top + R
    g = [f"<clipPath id='planeta'><circle cx='540' cy='{cy:.0f}' r='{R}'/></clipPath>"]
    g.append(f"<circle cx='540' cy='{cy:.0f}' r='{R + 34}' fill='#6fc8ff' opacity='0.35'/>")
    g.append(f"<circle cx='540' cy='{cy:.0f}' r='{R + 14}' fill='#9fdcff' opacity='0.5'/>")
    g.append(f"<circle cx='540' cy='{cy:.0f}' r='{R}' fill='#2a7bd4' stroke='{INK}' stroke-width='{LW}'/>")
    sx = (t * 30) % 600
    g.append("<g clip-path='url(#planeta)'>")
    for x, dy, sc in ((120, 60, 1.2), (700, 30, 0.9), (430, 150, 0.8)):
        for rep in (0, 600, 1200):
            cx = x - sx + rep - 600
            g.append(f"<g transform='translate({cx:.0f},{top + dy:.0f}) scale({sc},{sc * 0.45:.2f})'>"
                     f"<path d='{CONT}' fill='#4cb86a' stroke='{INK}' stroke-width='{6 / (sc * 0.45):.1f}' stroke-linejoin='round'/></g>")
    for x, dy in ((300, 30), (880, 90), (560, 120)):
        g.append(f"<ellipse cx='{x - sx * 1.3 + 400:.0f}' cy='{top + dy:.0f}' rx='120' ry='20' fill='#ffffff' opacity='0.8'/>")
    g.append("</g>")
    return "".join(g)


def cohete(t):
    k = seg(t, 4.4, 6.9)
    x = lerp(150, 235, k) + 6 * math.sin(t * 3)
    y = lerp(2150, 1150, k) + 10 * math.sin(t * 2.2) * seg(t, 6.9, 7.5)
    ang = lerp(12, 4, k) + 3 * math.sin(t * 2.5)
    fl = 1 + 0.25 * math.sin(t * 40)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>"]
    g.append(f"<path d='M-26 110 Q0 {110 + 120 * fl:.0f} 26 110 Z' fill='#ff8a1f' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-14 110 Q0 {110 + 70 * fl:.0f} 14 110 Z' fill='#ffe14d'/>")
    g.append(f"<path d='M-44 50 L-78 120 L-40 108 Z' fill='#e8413c' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M44 50 L78 120 L40 108 Z' fill='#e8413c' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-44 110 L-44 -40 Q-44 -110 0 -160 Q44 -110 44 -40 L44 110 Z' fill='#f4f1ea' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-34 -95 Q0 -88 34 -95 Q20 -130 0 -160 Q-20 -130 -34 -95 Z' fill='#e8413c' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-20' r='24' fill='#7fd0ff' stroke='{INK}' stroke-width='7'/>"
             f"<circle cx='-8' cy='-28' r='7' fill='#fff'/>")
    g.append(f"<rect x='-44' y='70' width='88' height='16' fill='#9aa3ad' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    sube = seg(t, 4.8, 6.8)                        # 0 = en la playa, 1 = en el espacio
    espacio = seg(t, 5.2, 6.9)
    blanco = seg(t, REVELACION - 0.15, REVELACION + 0.55)
    def dia(c0, c1, c2):  # amanecer -> luz cálida -> cielo azul (sin pasar por gris)
        return mix(mix(c0, c1, seg(t, 0.2, 1.4)), c2, seg(t, 1.2, 2.8))
    top = mix(dia("#ff9f6a", "#ffc98a", "#5cb8f0"), "#070b24", espacio)
    mid = mix(dia("#ffc58a", "#ffe2a8", "#8fd0f6"), "#0e1640", espacio)
    low = mix(dia("#ffe0a8", "#fff1c8", "#cdeefc"), "#1a2560", espacio)
    halo_c = mix("#fff0a0", "#ffffff", blanco)
    halo_o = lerp(0.55, 0.95, blanco)
    defs = (f"<linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0.4' stop-color='{halo_c}' stop-opacity='{halo_o:.2f}'/>"
            f"<stop offset='1' stop-color='{halo_c}' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='blanco'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.9 * blanco:.3f}'/>"
            f"<stop offset='0.35' stop-color='#f4f8ff' stop-opacity='{0.55 * blanco:.3f}'/>"
            f"<stop offset='1' stop-color='#dfe8ff' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#cielo)'/>"]
    c = []
    # estrellas en el espacio
    st = seg(t, 5.6, 7.0)
    for x, y, r, ph in STARS:
        a = st * (0.55 + 0.45 * math.sin(t * 3 + ph))
        if a > 0.02:
            c.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # nubes (bajan con el suelo y se van)
    d = lerp(0, 1000, sube)
    nub_op = 1 - seg(t, 5.4, 6.4)
    if nub_op > 0.02:
        col = mix("#ffe9d6", "#ffffff", seg(t, 0.2, 2.6))
        c.append(f"<g opacity='{nub_op:.2f}'>")
        for i, (cx, cy, sc, sp) in enumerate(((100, 1090, 1.3, 18), (760, 1180, 1.0, 26), (380, 820, 0.9, 12), (900, 900, 0.8, 16))):
            x = (cx + t * sp) % 1350 - 230
            c.append(nube(x, cy + d * (0.6 + 0.2 * i), sc, col))
        for i in range(3):
            gx = (180 + i * 120 + t * 70) % 1300 - 150
            c.append(gaviota(gx, 1300 + 40 * i + d, t * 9 + i))
        c.append("</g>")
    # halo blanco de la revelación
    if blanco > 0.01:
        c.append(f"<circle cx='{SX}' cy='{SY1}' r='{lerp(250, 720, blanco):.0f}' fill='url(#blanco)'/>")
    c.append(sol(t))
    # destellos alrededor del Sol blanco
    if blanco > 0.05:
        for i in range(8):
            a = i * 45 + t * 25
            rr = 300 + 30 * math.sin(t * 4 + i)
            x = SX + rr * math.cos(math.radians(a)); y = SY1 + rr * math.sin(math.radians(a))
            sz = (14 + 8 * math.sin(t * 6 + i)) * blanco
            c.append(f"<path d='M{x:.0f} {y - sz * 2:.0f} L{x + sz * 0.5:.0f} {y:.0f} L{x:.0f} {y + sz * 2:.0f} "
                     f"L{x - sz * 0.5:.0f} {y:.0f} Z' fill='#ffffff' stroke='#c9d8ff' stroke-width='3'/>")
    if sube < 0.999:
        c.append(suelo(t, d))
    # la Tierra aparece abajo al llegar al espacio
    if espacio > 0.01:
        c.append(tierra(t, lerp(2000, 1700, seg(t, 5.6, 7.2))))
    c.append(cohete(t))
    z = 1 + 0.16 * seg(t, REVELACION, 9.2)
    s.append(zoom(SX, SY1, z, "".join(c)))
    s.append("</svg>")
    return "".join(s)
