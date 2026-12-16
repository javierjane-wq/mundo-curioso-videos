"""2026-12-16-c2 · Un estornudo puede lanzar su nube de gotitas hasta unos 8 metros
(Lydia Bourouiba, MIT, JAMA 2020: 23-27 pies, unos 7-8 m).

Un chico en un parque huele una flor; el polen le hace cosquillas, coge aire («ah… ah…»)
y en la REVELACION estornuda: una gran nube de gotitas cruza volando todo el parque mientras
una cinta métrica de 8 tramos se desenrolla por el suelo. El pajarito del banco sale volando.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 6.8    # ¡ACHÍS!: sale la nube de gotitas
MUSICA = 6

rng = np.random.default_rng(16)
POLEN = [(rng.uniform(-30, 30), rng.uniform(0, 1), rng.uniform(9, 14)) for _ in range(18)]
GOTAS = [(rng.uniform(0, 1), rng.uniform(-1, 1), rng.uniform(7, 16), rng.uniform(0, 6.28)) for _ in range(120)]
NUBE = [(rng.uniform(0, 1), rng.uniform(-1, 1), rng.uniform(50, 95)) for _ in range(40)]
FLORES = [(rng.uniform(20, 1060), rng.uniform(1420, 1900), rng.choice(["#ff6f91", "#ffd23f", "#ffffff", "#c38bff"])) for _ in range(26)]
BRIZNAS = [(rng.uniform(0, 1080), rng.uniform(1370, 1910), rng.uniform(0, 6.28)) for _ in range(60)]

NX, NY = 0, 0   # se calcula en frame


def nube_cielo(x, y, sc, col):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc})'>"
            f"<path d='M0 60 Q-10 10 45 15 Q60 -30 115 -5 Q160 -30 190 15 Q240 15 230 60 Z' fill='{col}' "
            f"stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def arbol(x, y, sc, t, fase):
    sway = 3 * math.sin(t * 1.6 + fase)
    return (f"<g transform='translate({x},{y}) scale({sc}) rotate({sway:.2f})'>"
            f"<rect x='-18' y='-40' width='36' height='150' rx='10' fill='#8a5a3b' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='0' cy='-110' r='95' fill='#3fae5a' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='-70' cy='-60' r='65' fill='#48c065' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='70' cy='-55' r='62' fill='#48c065' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='-30' cy='-140' r='22' fill='#7de08f' opacity='0.8'/></g>")


def banco(t):
    g = [f"<g transform='translate(860,1560)'>"]
    g.append(f"<ellipse cx='0' cy='120' rx='170' ry='18' fill='#000' opacity='0.15'/>")
    for lx in (-120, 120):
        g.append(f"<rect x='{lx-10}' y='20' width='20' height='100' rx='6' fill='#5b4a44' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='-160' y='-70' width='320' height='34' rx='10' fill='#e0783a' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-160' y='-20' width='320' height='34' rx='10' fill='#e0783a' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-170' y='20' width='340' height='30' rx='10' fill='#f08c4a' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("</g>")
    return "".join(g)


def pajaro(t):
    """Pajarito azul posado en el respaldo del banco; sale volando cuando llega la nube."""
    vuela = seg(t, 7.3, 9.2)
    x = 900 + 260 * vuela
    y = 1478 - 520 * vuela - 60 * math.sin(math.pi * vuela)
    salto = 0 if vuela > 0 else abs(8 * math.sin(t * 5))
    ala = 30 * math.sin(t * 40) if vuela > 0 else 0
    blink = 0.15 if (t % 2.7) < 0.12 else 1
    g = [f"<g transform='translate({x:.1f},{y - salto:.1f})'>"]
    if vuela == 0:
        g.append(f"<line x1='-8' y1='25' x2='-8' y2='40' stroke='{INK}' stroke-width='5'/><line x1='10' y1='25' x2='10' y2='40' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M-40 10 L-70 -5 L-65 20 Z' fill='#2f7fd6' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='5' rx='42' ry='32' fill='#4aa3ff' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='5' cy='15' rx='22' ry='16' fill='#cfe8ff'/>")
    g.append(f"<g transform='rotate({-ala:.1f},-5,0)'><path d='M-15 -5 Q-5 -40 25 -8 Z' fill='#2f7fd6' stroke='{INK}' stroke-width='5'/></g>")
    g.append(f"<circle cx='30' cy='-25' r='24' fill='#4aa3ff' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M50 -28 L70 -20 L50 -14 Z' fill='#ffb020' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    g.append(f"<g transform='translate(36,-30) scale(1,{blink})'><circle r='8' fill='#fff' stroke='{INK}' stroke-width='3'/><circle cx='2' r='4' fill='{INK}'/></g>")
    g.append("</g>")
    return "".join(g)


def chico(t):
    """Chico original: pelo castaño de punta, camiseta de rayas verde agua, mira a la derecha."""
    x = lerp(40, 230, seg(t, 0, 2.1))
    andando = t < 2.15
    paso = math.sin(t * 11) if andando else 0
    bob = (abs(math.sin(t * 11)) * 10) if andando else 2 * math.sin(t * 2.4)
    # coger aire (4,6-6,8): cabeza hacia atrás; estornudo (6,8): cabeza hacia delante
    aire = seg(t, 4.6, 6.7)
    achis = seg(t, 6.75, 6.95) * (1 - 0.6 * seg(t, 7.4, 8.4))
    tilt = -16 * aire * (1 - seg(t, 6.75, 6.9)) + 18 * achis
    tiembla = 3 * math.sin(t * 50) * seg(t, 6.0, 6.7) * (1 - seg(t, 6.75, 6.8))
    blink = 0.12 if ((t % 3.3) < 0.12 and t < 4.6) else 1
    ojos_cerrados = seg(t, 5.9, 6.3) * (1 - seg(t, 7.6, 7.9))
    infla = 1 + 0.06 * aire * (1 - seg(t, 6.75, 6.9))
    g = [f"<g transform='translate({x:.1f},{1700 - bob:.1f})'>"]
    g.append(f"<ellipse cx='0' cy='8' rx='120' ry='20' fill='#000' opacity='0.18'/>")
    # piernas
    for sgn, col in ((-1, '#2d5aa8'), (1, '#3567bd')):
        ang = 22 * paso * sgn
        g.append(f"<g transform='translate({sgn*28},-200) rotate({ang:.1f})'>"
                 f"<rect x='-24' y='0' width='48' height='175' rx='18' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M-30 168 Q-30 145 10 148 L50 156 Q62 172 50 186 L-30 186 Z' fill='#e8483f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    # brazo de atrás
    g.append(f"<g transform='translate(-60,-385) rotate({15 + 25*paso:.1f})'><rect x='-20' y='0' width='40' height='150' rx='18' fill='#f5c29a' stroke='{INK}' stroke-width='{LW}'/></g>")
    # cuerpo (camiseta de rayas)
    g.append(f"<g transform='scale({infla:.3f},1) translate(0,0)'>")
    g.append(f"<rect x='-90' y='-420' width='180' height='240' rx='50' fill='#1fb8a8' stroke='{INK}' stroke-width='{LW}'/>")
    for yy in (-360, -300, -240):
        g.append(f"<rect x='-86' y='{yy}' width='172' height='22' fill='#ffe66b'/>")
    g.append(f"<rect x='-90' y='-420' width='180' height='240' rx='50' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    g.append("</g>")
    # brazo de delante con la flor (sube hacia la nariz entre 2,2 y 3,2; la baja al estornudar)
    sube = seg(t, 2.2, 3.2) * (1 - seg(t, 6.75, 7.2))
    ang_b = lerp(-10 - 25 * paso, -125, sube)
    g.append(f"<g transform='translate(55,-385) rotate({ang_b:.1f})'>"
             f"<rect x='-20' y='0' width='40' height='150' rx='18' fill='#f5c29a' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='0' cy='150' r='24' fill='#f5c29a' stroke='{INK}' stroke-width='7'/>"
             f"<line x1='0' y1='150' x2='0' y2='240' stroke='#3c9a3c' stroke-width='9'/>"
             f"<g transform='translate(0,250)'>"
             + "".join(f"<ellipse cx='0' cy='-22' rx='13' ry='24' fill='#ffd23f' stroke='{INK}' stroke-width='4' transform='rotate({a})'/>" for a in range(0, 360, 45))
             + f"<circle r='16' fill='#ff8a2a' stroke='{INK}' stroke-width='5'/></g></g>")
    # cuello y cabeza
    g.append(f"<rect x='-22' y='-450' width='44' height='45' fill='#f5c29a' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<g transform='translate({tiembla:.1f},-540) rotate({tilt:.1f},0,80)'>")
    g.append(f"<ellipse cx='-95' cy='5' rx='22' ry='30' fill='#f5c29a' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='0' cy='0' r='108' fill='#f8cfa8' stroke='{INK}' stroke-width='{LW}'/>")
    # pelo
    g.append(f"<path d='M-105 -20 Q-120 -110 -40 -120 L-30 -150 L0 -118 L25 -158 L45 -112 L80 -135 L80 -90 Q115 -70 105 -30 Q60 -80 -10 -70 Q-60 -65 -105 -20 Z' fill='#7a4a2a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # mejillas (se ponen rojas al coger aire)
    rojo = 0.35 + 0.5 * aire
    g.append(f"<ellipse cx='30' cy='45' rx='26' ry='16' fill='#ff6b6b' opacity='{rojo:.2f}'/>")
    # ojos
    for ex in (20, 75):
        if ojos_cerrados > 0.5:
            g.append(f"<path d='M{ex-20} -5 L{ex} 5 L{ex-20} 15' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")
        else:
            g.append(f"<g transform='translate({ex},-5) scale(1,{blink})'><ellipse rx='20' ry='26' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                     f"<circle cx='6' cy='2' r='12' fill='#3a2a1f'/><circle cx='10' cy='-4' r='5' fill='#fff'/></g>")
    # cejas
    ceja = -40 - 10 * aire
    g.append(f"<path d='M2 {ceja:.0f} Q20 {ceja-12:.0f} 38 {ceja:.0f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<path d='M58 {ceja:.0f} Q76 {ceja-12:.0f} 94 {ceja:.0f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # nariz (se mueve con las cosquillas)
    tic = 4 * math.sin(t * 30) * seg(t, 3.2, 3.6) * (1 - seg(t, 6.7, 6.8))
    g.append(f"<g transform='rotate({tic:.1f},95,15)'><path d='M95 0 Q140 15 100 38' fill='#f8b890' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    # boca: sonrisa -> «o» de coger aire -> gran boca abierta del ¡achís!
    if t < 4.6:
        g.append(f"<path d='M45 62 Q70 82 92 60' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    elif t < 6.75:
        r = 10 + 12 * aire
        g.append(f"<ellipse cx='72' cy='68' rx='{r*0.8:.1f}' ry='{r:.1f}' fill='#7a2a2a' stroke='{INK}' stroke-width='6'/>")
    else:
        ab = 1 - 0.7 * seg(t, 7.6, 8.4)
        g.append(f"<path d='M40 55 Q75 {55+55*ab:.0f} 108 50 Z' fill='#7a2a2a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("</g></g>")
    return "".join(g), x


def frame(t):
    reve = seg(t, 6.8, 7.3)
    sale = seg(t, 6.8, 7.7)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#5cc6ff', '#7fd4ff', reve)}'/>"
         f"<stop offset='0.6' stop-color='{mix('#aee6ff', '#d6f4ff', reve)}'/><stop offset='1' stop-color='#e8fbff'/></linearGradient>",
         "<radialGradient id='flash'><stop offset='0' stop-color='#ffffff' stop-opacity='0.95'/><stop offset='0.5' stop-color='#d9f6ff' stop-opacity='0.5'/><stop offset='1' stop-color='#ffffff' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='gota'><stop offset='0' stop-color='#ffffff'/><stop offset='0.6' stop-color='#bdeeff'/><stop offset='1' stop-color='#7cc8f0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.10 * seg(t, 6.8, 8.2)
    cx, cy = 600, 1380
    s.append(f"<g transform='translate({cx},{cy}) scale({z:.4f}) translate({-cx},{-cy})'>")
    # nubes del cielo
    for i, (x0, y0, sc) in enumerate([(80, 560, 1.1), (620, 380, 0.9), (420, 820, 1.25), (880, 700, 0.8)]):
        dx = (x0 + t * (12 + 5 * i)) % 1400 - 250
        s.append(nube_cielo(dx, y0, sc, '#ffffff'))
    # colinas lejanas
    s.append(f"<path d='M0 1200 Q180 1110 380 1170 T780 1150 T1080 1170 L1080 1920 L0 1920 Z' fill='#7fcf6a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(arbol(980, 1170, 0.9, t, 0.0))
    s.append(arbol(560, 1150, 0.6, t, 1.3))
    s.append(f"<path d='M0 1330 Q300 1270 620 1320 T1080 1300 L1080 1920 L0 1920 Z' fill='#5fbf4e' stroke='{INK}' stroke-width='{LW}'/>")
    # briznas y flores
    for bx, by, ph in BRIZNAS:
        sw = 6 * math.sin(t * 2.5 + ph) + 14 * sale * (1 if bx > 250 else 0) * math.sin(t * 9 + ph)
        s.append(f"<path d='M{bx:.0f} {by:.0f} q{sw/2:.1f} -14 {sw:.1f} -28' fill='none' stroke='#3f9a3a' stroke-width='6' stroke-linecap='round'/>")
    for fx, fy, fc in FLORES:
        s.append(f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='11' fill='{fc}' stroke='{INK}' stroke-width='4'/><circle cx='{fx:.0f}' cy='{fy:.0f}' r='4' fill='#ff9f1c'/>")
    s.append(banco(t))
    s.append(pajaro(t))
    # cinta métrica: 8 tramos que se desenrollan con la nube
    x0, x1, yy = 320, 1040, 1810
    cinta = seg(t, 6.9, 7.8)
    if cinta > 0:
        xe = lerp(x0, x1, cinta)
        s.append(f"<rect x='{x0}' y='{yy-22}' width='{xe-x0:.0f}' height='44' rx='6' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>")
        paso = (x1 - x0) / 8
        for i in range(1, 9):
            px = x0 + i * paso
            if px <= xe + 1:
                s.append(f"<line x1='{px:.0f}' y1='{yy-22}' x2='{px:.0f}' y2='{yy+22}' stroke='{INK}' stroke-width='7'/>")
            for k in range(1, 5):
                qx = x0 + (i - 1) * paso + k * paso / 5
                if qx <= xe:
                    s.append(f"<line x1='{qx:.0f}' y1='{yy-22}' x2='{qx:.0f}' y2='{yy-6}' stroke='{INK}' stroke-width='4'/>")
        s.append(f"<rect x='{xe-26:.0f}' y='{yy-30}' width='34' height='60' rx='8' fill='#e8483f' stroke='{INK}' stroke-width='7'/>")
    chico_svg, xc = chico(t)
    s.append(chico_svg)
    # posición de la nariz (cabeza en xc, 1700-540)
    nx, ny = xc + 140, 1175
    # polen que sale de la flor y entra en la nariz (2,6-6,6)
    for dx, fase, r in POLEN:
        k = ((t - 2.6) * 0.45 + fase) % 1
        if 2.6 < t < 6.7:
            fxp, fyp = xc + 250, 1175
            px = lerp(fxp + dx, nx, k) + 10 * math.sin(t * 4 + fase * 9)
            py = lerp(fyp, ny + 10, k)
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{r:.1f}' fill='#ffd23f' stroke='#e0a800' stroke-width='2' opacity='{0.9*(1-k*0.6):.2f}'/>")
    # destello del estornudo
    if t >= 6.8:
        fl = 1 - seg(t, 6.85, 7.6)
        s.append(f"<circle cx='{nx:.0f}' cy='{ny+20:.0f}' r='{lerp(80, 420, seg(t, 6.8, 7.2)):.0f}' fill='url(#flash)' opacity='{fl:.2f}'/>")
        for a in range(-50, 51, 20):
            ra = math.radians(a)
            l1, l2 = lerp(60, 200, seg(t, 6.8, 7.1)), lerp(110, 330, seg(t, 6.8, 7.1))
            s.append(f"<line x1='{nx + l1*math.cos(ra):.0f}' y1='{ny + 20 + l1*math.sin(ra):.0f}' x2='{nx + l2*math.cos(ra):.0f}' y2='{ny + 20 + l2*math.sin(ra):.0f}' "
                     f"stroke='#ffffff' stroke-width='12' stroke-linecap='round' opacity='{fl:.2f}'/>")
    # nube de gotitas: avanza hacia la derecha y se ensancha
    if t >= 6.8:
        frente = lerp(0, 1, sale)
        for u, v, r in NUBE:
            if u <= frente:
                px = lerp(nx, 1060, u) + 8 * math.sin(t * 3 + v * 5)
                abre = 40 + 260 * u
                py = ny + 30 + v * abre * 0.55 + 10 * math.sin(t * 2 + u * 7)
                rr = r * (0.5 + 1.1 * u) * (0.7 + 0.3 * seg(t, 6.8, 8.5))
                s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{rr:.0f}' fill='#eefaff' opacity='0.78' stroke='#6fb8e0' stroke-width='6'/>")
        for u, v, r, ph in GOTAS:
            if u <= frente:
                px = lerp(nx, 1070, u) + 14 * math.sin(t * 5 + ph)
                abre = 30 + 300 * u
                py = ny + 30 + v * abre * 0.55 + 12 * math.cos(t * 4 + ph)
                s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{r:.1f}' fill='url(#gota)' stroke='#2f7fb8' stroke-width='3'/>")
    s.append("</g></svg>")
    return "".join(s)
