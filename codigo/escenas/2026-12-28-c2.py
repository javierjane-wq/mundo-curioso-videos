"""2026-12-28-c2 · Física cotidiana: el sonido viaja unas 4 veces más rápido en el agua que en el aire.

Una barca con una campana en el mar. A la derecha, una gaviota en un poste (escucha por el aire)
y un pez bajo el agua (escucha por el agua). La campana suena a los 4,8 s: dos ondas salen a la vez;
la del agua corre ~4 veces más deprisa y llega al pez en la REVELACION, mientras la del aire
apenas ha avanzado y la gaviota sigue esperando.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.5    # la onda del agua llega al pez
MUSICA = 7

SURF = 1290          # nivel del mar
RING = 4.8           # la campana suena
BX, BY = 408, SURF   # centro de la campana (a ras de agua)
FX, FY = 690, 1610   # pez
GX, GY = 905, 1150   # gaviota
DIST_PEZ = math.hypot(FX - BX, FY - BY)
V_AGUA = DIST_PEZ / (REVELACION - RING)
V_AIRE = V_AGUA / 4.3

rng = np.random.default_rng(28)
BUBBLES = [(rng.uniform(40, 1040), rng.uniform(1320, 1880), rng.uniform(5, 13), rng.uniform(25, 70)) for _ in range(26)]
WEEDS = [(70, 1.0, 0.0), (150, 0.8, 1.3), (610, 1.1, 2.1), (690, 0.75, 0.7), (1010, 0.95, 1.8)]
CLOUDS = [(160, 560, 1.4, 9), (760, 380, 1.1, 6), (520, 820, 0.9, 12)]


def ola(y, amp, fase, t):
    pts = []
    for i in range(0, 23):
        x = i * 50 - 25
        pts.append(f"{x},{y + amp * math.sin(i * 0.9 + t * 2.2 + fase):.1f}")
    return "L".join(pts)


def nube(cx, cy, sc):
    return (f"<g transform='translate({cx:.0f},{cy}) scale({sc})'>"
            f"<path d='M-110 30 Q-120 -20 -60 -20 Q-40 -70 20 -50 Q60 -85 100 -35 Q150 -30 140 30 Z' "
            f"fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def barca(t):
    x = lerp(-40, 230, seg(t, 0, 1.9))
    bob = 7 * math.sin(t * 2.6)
    rot = 3 * math.sin(t * 2.6 + 0.8)
    g = [f"<g transform='translate({x:.1f},{SURF + bob:.1f}) rotate({rot:.2f})'>"]
    # mástil y brazo (pescante) que sostiene la campana sobre la borda derecha
    g.append(f"<rect x='-18' y='-230' width='20' height='240' rx='6' fill='#b9824f' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-8 -215 L180 -215' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M-8 -215 L180 -215' stroke='#b9824f' stroke-width='10' stroke-linecap='round'/>")
    # banderín
    fl = 10 * math.sin(t * 6)
    g.append(f"<path d='M2 -228 Q40 {-238 + fl:.1f} 70 {-222 + fl:.1f} Q40 {-210 + fl * 0.5:.1f} 2 -200 Z' fill='#ff5a5f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # casco
    g.append(f"<path d='M-150 -40 L150 -40 Q135 40 90 55 L-95 55 Q-140 40 -150 -40 Z' fill='#e8483f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-146 -40 L146 -40 L142 -18 L-143 -18 Z' fill='#fff3dc' stroke='{INK}' stroke-width='6'/>")
    for px in (-90, -30, 30, 90):
        g.append(f"<circle cx='{px}' cy='10' r='11' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    g.append("</g>")
    return "".join(g), x, bob, rot


def campana(t, bx, by):
    # balanceo suave; golpe fuerte cuando suena
    k = t - RING
    if k < 0:
        ang = 6 * math.sin(t * 3.1)
    else:
        ang = 26 * math.exp(-k * 1.6) * math.sin(k * 11) + 4 * math.sin(t * 3.1)
    g = [f"<g transform='translate({bx:.1f},{by - 78:.1f}) rotate({ang:.2f})'>"]
    g.append(f"<line x1='0' y1='-137' x2='0' y2='-5' stroke='{INK}' stroke-width='8'/>")
    g.append(f"<path d='M-34 -5 Q-38 -46 0 -48 Q38 -46 34 -5 L46 60 Q50 74 0 74 Q-50 74 -46 60 Z' fill='#ffc93c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-20 -20 Q-22 20 -30 52' stroke='#fff2b0' stroke-width='9' fill='none' stroke-linecap='round'/>")
    g.append(f"<rect x='-52' y='58' width='104' height='16' rx='8' fill='#f0a92a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='{8 * math.sin(ang / 8):.1f}' cy='86' r='13' fill='#9c6a2c' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    # destello al sonar
    fl = clamp(1 - (t - RING) / 0.6) if t >= RING else 0
    if fl > 0:
        cy = by - 40
        g.append(f"<circle cx='{bx:.0f}' cy='{cy:.0f}' r='{lerp(60, 160, 1 - fl):.0f}' fill='#fff7c2' opacity='{0.7 * fl:.2f}'/>")
        for a in range(0, 360, 45):
            r1, r2 = 95, 95 + 70 * (1 - fl) + 20
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            g.append(f"<line x1='{bx + r1 * ca:.0f}' y1='{cy + r1 * sa:.0f}' x2='{bx + r2 * ca:.0f}' y2='{cy + r2 * sa:.0f}' "
                     f"stroke='#fff3a0' stroke-width='10' stroke-linecap='round' opacity='{fl:.2f}'/>")
    return "".join(g)


def ondas(t, bx):
    """Frentes de onda: en el aire (arriba) despacio, en el agua (abajo) ~4 veces más rápido."""
    if t < RING:
        return ""
    k = t - RING
    g = []
    for v, clip, col in ((V_AIRE, "aire", "#ffffff"), (V_AGUA, "agua", "#c9f6ff")):
        g.append(f"<g clip-path='url(#{clip})'>")
        for j in range(4):
            r = v * k - j * 34
            if r <= 10:
                continue
            op = clamp(1 - j * 0.24) * clamp(1.35 - r / 1500)
            g.append(f"<circle cx='{bx:.0f}' cy='{SURF}' r='{r:.1f}' fill='none' stroke='{INK}' stroke-width='{18 - j * 3}' opacity='{0.45 * op:.2f}'/>")
            g.append(f"<circle cx='{bx:.0f}' cy='{SURF}' r='{r:.1f}' fill='none' stroke='{col}' stroke-width='{11 - j * 2}' opacity='{op:.2f}'/>")
        g.append("</g>")
    return "".join(g)


def gaviota(t):
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    tilt = 8 * math.sin(t * 1.7) if t < REVELACION else lerp(0, 18, seg(t, REVELACION, REVELACION + 0.6))
    bob = 3 * math.sin(t * 3.3)
    g = [f"<g transform='translate({GX},{GY + bob:.1f})'>"]
    # patas
    g.append(f"<path d='M-14 40 L-16 72 M14 40 L16 72' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
             f"<path d='M-14 40 L-16 72 M14 40 L16 72' stroke='#ffa33a' stroke-width='7' stroke-linecap='round'/>")
    # cola y cuerpo
    g.append(f"<path d='M50 0 L105 22 L60 32 Z' fill='#5b6670' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='5' rx='72' ry='48' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>")
    # ala gris
    flap = 6 * math.sin(t * 2.2)
    g.append(f"<path d='M-20 -10 Q30 {-30 + flap:.1f} 80 5 Q40 38 -10 25 Z' fill='#8d99a6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cabeza
    g.append(f"<g transform='translate(-48,-48) rotate({tilt:.1f})'>")
    g.append(f"<circle r='40' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-34 -2 L-86 8 L-34 16 Z' fill='#ffc531' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<circle cx='-66' cy='10' r='4' fill='#e8483f'/>")
    g.append(f"<g transform='translate(-8,-8) scale(1,{blink})'><circle r='12' fill='{INK}'/><circle cx='-4' cy='-4' r='4' fill='#fff'/></g>")
    g.append("</g></g>")
    return "".join(g)


def pez(t):
    x = lerp(980, FX, seg(t, 0, 3.0))
    swim = t < 3.3
    y = FY + 10 * math.sin(t * 2.4)
    wag = (22 if swim else 12) * math.sin(t * (14 if swim else 7))
    luz = seg(t, REVELACION, REVELACION + 0.35)
    sc = 1 + 0.18 * luz + 0.05 * math.sin(max(0, t - REVELACION) * 9) * luz
    blink = 0.12 if (t % 3.3) < 0.12 and luz < 0.5 else 1.0
    body = mix("#b46cf0", "#ffcf3a", luz)
    g = []
    if luz > 0:
        g.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{lerp(80, 250, luz):.0f}' fill='url(#halo)'/>")
    g.append(f"<g transform='translate({x:.1f},{y:.1f}) scale({sc:.3f})'>")
    # cola (a la derecha: mira hacia la campana)
    g.append(f"<g transform='translate(95,0) rotate({wag:.1f})'><path d='M0 0 L75 -55 Q60 0 75 55 Z' fill='{mix('#ff5fa8', '#ff9a2e', luz)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    # aletas
    g.append(f"<path d='M-10 -62 Q30 -115 70 -55 Z' fill='#ff5fa8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M10 58 Q40 95 70 50 Z' fill='#ff5fa8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='0' rx='112' ry='74' fill='{body}' stroke='{INK}' stroke-width='{LW}'/>")
    # rayas
    for dx, dy, dr in ((10, -30, 14), (50, 8, 11), (20, 34, 12), (75, -24, 9), (-15, 40, 8)):
        g.append(f"<circle cx='{dx}' cy='{dy}' r='{dr}' fill='#ffe76a' stroke='{INK}' stroke-width='4'/>")
    # aleta lateral que se mueve
    fin = 12 * math.sin(t * 6)
    g.append(f"<path d='M-10 18 Q20 {40 + fin:.1f} 40 {14 + fin * 0.5:.1f}' stroke='{INK}' stroke-width='7' fill='#ffb8e0' stroke-linejoin='round'/>")
    # ojo grande (se abre más en la revelación)
    er = lerp(26, 33, luz)
    g.append(f"<circle cx='-55' cy='-15' r='{er + 6:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<g transform='translate(-62,-15) scale(1,{blink})'><circle r='{er * 0.55:.1f}' fill='{INK}'/><circle cx='-5' cy='-6' r='{er * 0.2:.1f}' fill='#fff'/></g>")
    # boca: pequeña y luego "¡oh!"
    if luz < 0.5:
        g.append(f"<path d='M-100 20 Q-88 30 -76 22' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='-92' cy='24' rx='11' ry='15' fill='#8a2b2b' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    # notas musicales que salen del pez en la revelación
    if luz > 0:
        for i in range(5):
            k = clamp((t - REVELACION - i * 0.28) / 1.6)
            if k <= 0:
                continue
            nx = x - 60 + (i - 2) * 70 + 25 * math.sin(t * 3 + i)
            ny = y - 90 - 220 * k
            op = clamp(1.4 - k) * 0.95
            g.append(f"<g transform='translate({nx:.0f},{ny:.0f}) scale({0.8 + 0.3 * (i % 2)})' opacity='{op:.2f}'>"
                     f"<ellipse cx='0' cy='0' rx='16' ry='12' fill='#ffe14a' stroke='{INK}' stroke-width='5' transform='rotate(-20)'/>"
                     f"<path d='M13 -4 L13 -52 L36 -42' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round' stroke-linejoin='round'/></g>")
    return "".join(g)


def frame(t):
    luz = seg(t, REVELACION, REVELACION + 0.5)
    b = barca(t)
    hull, bxx, bob, rot = b
    bx = bxx + 178
    defs = (
        "<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#4fb3f0'/>"
        "<stop offset='0.7' stop-color='#9fdcff'/><stop offset='1' stop-color='#d9f3ff'/></linearGradient>"
        f"<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#1f9bd6', '#36c3ef', luz)}'/>"
        f"<stop offset='1' stop-color='{mix('#0b4d86', '#1666a6', luz)}'/></linearGradient>"
        "<radialGradient id='halo'><stop offset='0' stop-color='#fff8c8' stop-opacity='0.95'/>"
        "<stop offset='0.5' stop-color='#ffe066' stop-opacity='0.55'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>"
        "<radialGradient id='sun'><stop offset='0' stop-color='#fffbe0'/><stop offset='1' stop-color='#fff2a8' stop-opacity='0'/></radialGradient>"
        f"<clipPath id='aire'><rect x='0' y='0' width='{W}' height='{SURF}'/></clipPath>"
        f"<clipPath id='agua'><rect x='0' y='{SURF}' width='{W}' height='{H - SURF}'/></clipPath>"
    )
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.16 * seg(t, REVELACION - 0.1, 8.0)
    cx, cy = 720, 1500
    s.append(f"<g transform='translate({cx},{cy}) scale({z:.4f}) translate({-cx},{-cy})'>")
    # sol y nubes (fondo tranquilo)
    s.append(f"<circle cx='880' cy='640' r='190' fill='url(#sun)'/>"
             f"<circle cx='880' cy='640' r='78' fill='#fff4b0' stroke='#ffd04a' stroke-width='8'/>")
    for ccx, ccy, sc, sp in CLOUDS:
        xx = (ccx + t * sp * 3) % 1400 - 160
        s.append(nube(xx, ccy, sc))
    # costa lejana
    s.append(f"<path d='M-20 {SURF + 5} Q120 1190 300 1215 Q420 1170 560 1225 L560 {SURF + 5} Z' fill='#7cc57a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # gaviotas lejanas
    for i, (gx0, gy0) in enumerate(((140, 900), (330, 960))):
        gx = gx0 + 30 * math.sin(t * 0.8 + i)
        f = 10 * math.sin(t * 5 + i)
        s.append(f"<path d='M{gx - 26:.0f} {gy0 + f:.0f} Q{gx - 12:.0f} {gy0 - 14:.0f} {gx:.0f} {gy0:.0f} Q{gx + 12:.0f} {gy0 - 14:.0f} {gx + 26:.0f} {gy0 + f:.0f}' stroke='{INK}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    # mar
    s.append(f"<path d='M-25 {SURF}L{ola(SURF, 8, 0, t)}L1125 {SURF}L1125 {H} L-25 {H} Z' fill='url(#sea)' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # rayos de luz bajo el agua
    for i, lx in enumerate((180, 470, 760)):
        sh = 30 * math.sin(t * 0.9 + i)
        s.append(f"<path d='M{lx + sh:.0f} {SURF + 10} L{lx + 90 + sh:.0f} {SURF + 10} L{lx + 10 + sh:.0f} 1880 L{lx - 110 + sh:.0f} 1880 Z' fill='#ffffff' opacity='{0.07 + 0.06 * luz:.2f}'/>")
    # fondo de arena, rocas y algas
    s.append(f"<path d='M-20 1850 Q200 1815 420 1845 T860 1835 T1100 1845 L1100 1940 L-20 1940 Z' fill='#f2d38c' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<ellipse cx='300' cy='1850' rx='70' ry='40' fill='#8a8f9c' stroke='{INK}' stroke-width='7'/>"
             f"<ellipse cx='960' cy='1858' rx='56' ry='32' fill='#7a7f8c' stroke='{INK}' stroke-width='7'/>")
    for wx, sc, ph in WEEDS:
        sw = 18 * math.sin(t * 1.8 + ph)
        hgt = 190 * sc
        s.append(f"<path d='M{wx} 1855 Q{wx - 30 + sw:.0f} {1855 - hgt * 0.5:.0f} {wx + sw * 1.6:.0f} {1855 - hgt:.0f} Q{wx + 30 + sw:.0f} {1855 - hgt * 0.5:.0f} {wx + 22} 1855 Z' "
                 f"fill='#3fbf6a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # burbujas
    for px, py, pr, sp in BUBBLES:
        yy = (py - t * sp - SURF - 30) % (1850 - SURF - 30) + SURF + 30
        s.append(f"<circle cx='{px + 12 * math.sin(t * 2 + px):.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#e6fbff' opacity='0.5' stroke='#ffffff' stroke-width='2'/>")
    # poste de madera con la gaviota
    s.append(f"<rect x='{GX - 34}' y='{GY + 66}' width='68' height='{1700 - GY}' rx='10' fill='#9a6a3e' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M{GX - 20} {GY + 110} L{GX - 20} {GY + 260} M{GX + 12} {GY + 150} L{GX + 12} {GY + 300}' stroke='#7a4f2a' stroke-width='6'/>")
    s.append(f"<rect x='{GX - 40}' y='{GY + 60}' width='80' height='18' rx='8' fill='#b9824f' stroke='{INK}' stroke-width='7'/>")
    # ondas (detrás de los personajes)
    s.append(ondas(t, bx))
    s.append(pez(t))
    s.append(gaviota(t))
    # barca y campana (la campana cuelga del pescante)
    by = SURF + bob
    s.append(hull)
    s.append(campana(t, bx, by))
    # línea de espuma delante
    s.append(f"<path d='M-25 {SURF + 6}L{ola(SURF + 6, 6, 1.7, t)}' fill='none' stroke='#ffffff' stroke-width='6' opacity='0.65'/>")
    s.append("</g></svg>")
    return "".join(s)
