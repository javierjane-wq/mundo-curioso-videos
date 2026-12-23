"""Flor de Pascua: lo rojo no son pétalos sino hojas (brácteas); la flor de verdad son los botoncitos
amarillos del centro (ciatios). Fuentes: Clemson HGIC «My, What Beautiful Bracts You Have»;
University of Missouri Extension «Poinsettia: America's most popular flower».

Composición: salón de noche con ventana nevada arriba (fondo tranquilo para logo y textos);
la planta en su maceta con cara sobre una mesa, en la mitad de abajo.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 6.9    # foco y zoom sobre las florecitas amarillas del centro: golpe musical
MUSICA = 2

CX, CY = 540, 1230          # centro de la planta
rng = np.random.default_rng(23)
SNOW = [(rng.uniform(300, 780), rng.uniform(310, 890), rng.uniform(4, 9), rng.uniform(25, 60), rng.uniform(0, 6.28)) for _ in range(34)]
STARS = [(rng.uniform(320, 760), rng.uniform(330, 560), rng.uniform(2, 4), rng.uniform(0, 6.28)) for _ in range(12)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(120, 300), rng.uniform(8, 15)) for _ in range(26)]
CYA = [(0, 0)] + [(30 * math.cos(a), 30 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 7)[:-1] + 0.3]


def hoja(L, w):
    """Hoja apuntada a lo largo de +x desde el origen."""
    return (f"M0 0 C{L*0.25:.0f} {-w:.0f} {L*0.72:.0f} {-w*0.75:.0f} {L:.0f} 0 "
            f"C{L*0.72:.0f} {w*0.75:.0f} {L*0.25:.0f} {w:.0f} 0 0 Z")


def venas(L, w, col, grosor):
    v = [f"<line x1='6' y1='0' x2='{L*0.9:.0f}' y2='0' stroke='{col}' stroke-width='{grosor:.1f}' stroke-linecap='round'/>"]
    for f in (0.28, 0.5, 0.7):
        x0 = L * f; dy = w * (0.62 - f * 0.4)
        for s in (-1, 1):
            v.append(f"<path d='M{x0:.0f} 0 Q{x0 + L*0.1:.0f} {s*dy*0.5:.0f} {x0 + L*0.16:.0f} {s*dy:.0f}' fill='none' "
                     f"stroke='{col}' stroke-width='{grosor*0.75:.1f}' stroke-linecap='round'/>")
    return "".join(v)


def planta(t, rev):
    unfold = lambda i: ease(clamp((t - 0.15 - i * 0.08) / 1.3))
    tint = 0.0                                                    # (sin teñir: rojo+verde da marrón)
    vg = seg(t, 4.8, 5.6) * (1 - 0.6 * seg(t, 6.8, 7.4))         # venas resaltadas
    wig = 3.5 * math.sin(t * 9) * seg(t, 4.9, 5.4) * (1 - seg(t, 6.4, 6.9))
    g = []
    # hojas verdes de debajo
    for i, a in enumerate((198, 160, 122, 58, 20, -18, -62, -118)):
        k = unfold(i * 0.5)
        a2 = a + 3 * math.sin(t * 2.1 + i) + wig * 0.6
        g.append(f"<g transform='translate({CX},{CY}) rotate({a2:.1f}) scale({0.35 + 0.65*k:.3f})'>"
                 f"<path d='{hoja(262, 92)}' fill='#2f9a4a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"{venas(262, 92, mix('#1f6e34', '#b6f07a', vg), 6 + 3*vg)}</g>")
    # brácteas rojas exteriores e interiores
    rojo = mix(mix("#d7192b", "#4fae4a", tint), "#ff2a3a", rev * 0.5)
    rojo2 = mix(mix("#ee2b3a", "#6cc256", tint), "#ff4a55", rev * 0.5)
    vena = mix(mix("#a00f1e", "#2f7a35", tint), "#ffd0d4", vg)
    for i in range(7):
        a = -90 + i * 360 / 7 + 4 * math.sin(t * 1.7 + i * 0.9) + wig
        k = unfold(2 + i)
        g.append(f"<g transform='translate({CX},{CY}) rotate({a:.1f}) scale({0.2 + 0.8*k:.3f})'>"
                 f"<path d='{hoja(212, 80)}' fill='{rojo}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<path d='M30 -18 Q90 -46 150 -30' fill='none' stroke='#ff8a90' stroke-width='7' stroke-linecap='round' opacity='0.55'/>"
                 f"{venas(212, 80, vena, 5 + 3*vg)}</g>")
    for i in range(6):
        a = -90 + 30 + i * 60 + 5 * math.sin(t * 2.0 + i) - wig
        k = unfold(6 + i)
        g.append(f"<g transform='translate({CX},{CY}) rotate({a:.1f}) scale({0.2 + 0.8*k:.3f})'>"
                 f"<path d='{hoja(138, 56)}' fill='{rojo2}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"{venas(138, 56, vena, 4 + 2*vg)}</g>")
    # halo de luz detrás de las florecitas
    if rev > 0:
        g.append(f"<circle cx='{CX}' cy='{CY}' r='{lerp(30, 100, rev) * (1 + 0.06*math.sin(t*7)):.0f}' fill='url(#halo)'/>")
    # florecitas de verdad (ciatios)
    pop = 1 + 0.55 * rev + (0.12 * math.sin(math.pi * clamp((t - REVELACION) / 0.45)) if t > REVELACION else 0)
    g.append(f"<g transform='translate({CX},{CY}) scale({pop * ease(clamp((t - 0.6) / 1.0)):.3f})'>")
    for j, (x, y) in enumerate(CYA):
        b = 1 + 0.08 * math.sin(t * 5 + j)
        g.append(f"<g transform='translate({x:.1f},{y:.1f}) scale({b:.3f})'>"
                 f"<ellipse cx='0' cy='3' rx='15' ry='14' fill='{mix('#a6c93a', '#f2d531', rev)}' stroke='{INK}' stroke-width='5'/>"
                 f"<ellipse cx='0' cy='-4' rx='10' ry='6' fill='{mix('#ffd23f', '#fff27a', rev)}' stroke='{INK}' stroke-width='3.5'/>"
                 f"<circle cx='0' cy='-5' r='3' fill='#e0412f'/></g>")
    g.append("</g>")
    # destellos al revelar
    if t > REVELACION:
        k = clamp((t - REVELACION) / 1.4)
        for a, d, r in SPARK:
            rr = d * (0.3 + k) ; op = (1 - k) * 0.95 + 0.25 * (0.5 + 0.5 * math.sin(t * 6 + a)) * k
            x = CX + rr * math.cos(a); y = CY + rr * math.sin(a)
            g.append(f"<path d='M{x:.0f} {y - r*1.8:.0f} L{x + r*0.5:.0f} {y:.0f} L{x:.0f} {y + r*1.8:.0f} L{x - r*0.5:.0f} {y:.0f} Z' "
                     f"fill='#fff6b0' opacity='{op:.2f}'/>")
    return "".join(g)


def tallos(t):
    g = []
    # tallos que suben de la tierra
    for dx in (-60, 0, 55):
        g.append(f"<path d='M{CX+dx} 1418 Q{CX+dx*0.6} 1330 {CX + dx*0.15:.0f} {CY+40}' fill='none' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
                 f"<path d='M{CX+dx} 1418 Q{CX+dx*0.6} 1330 {CX + dx*0.15:.0f} {CY+40}' fill='none' stroke='#3e8f3c' stroke-width='9' stroke-linecap='round'/>")
    return "".join(g)


def maceta(t, rev):
    blink = 0.12 if (t % 3.3) < 0.13 or abs(t - 5.4) < 0.07 else 1.0
    look_y = lerp(0, -9, seg(t, 6.6, 7.2))
    g = [f"<ellipse cx='{CX}' cy='1652' rx='190' ry='22' fill='#000' opacity='0.25'/>",
         f"<path d='M{CX-150} 1450 L{CX+150} 1450 L{CX+118} 1645 Q{CX} 1660 {CX-118} 1645 Z' fill='#f6efe2' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M{CX-143} 1500 L{CX+143} 1500 L{CX+139} 1526 L{CX-139} 1526 Z' fill='#e7b83c' stroke='{INK}' stroke-width='5'/>",
         f"<rect x='{CX-172}' y='1408' width='344' height='58' rx='18' fill='#fbf6ec' stroke='{INK}' stroke-width='{LW}'/>",
         f"<path d='M{CX-150} 1420 Q{CX} 1432 {CX+150} 1420' fill='none' stroke='#5a3a26' stroke-width='10' stroke-linecap='round'/>"]
    # cara
    for ex in (-52, 52):
        g.append(f"<ellipse cx='{CX+ex}' cy='1572' rx='26' ry='{30*blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{CX+ex+3}' cy='{1576+look_y:.1f}' r='14' fill='{INK}'/><circle cx='{CX+ex-2}' cy='{1569+look_y:.1f}' r='5' fill='#fff'/>")
    for ex in (-92, 92):
        g.append(f"<ellipse cx='{CX+ex}' cy='1606' rx='18' ry='10' fill='#ff9aa2' opacity='0.85'/>")
    if rev > 0.3:   # boca de sorpresa
        g.append(f"<ellipse cx='{CX}' cy='1614' rx='{11 + 3*rev:.0f}' ry='{13 + 4*rev:.0f}' fill='#8a2a2a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M{CX-24} 1606 Q{CX} 1628 {CX+24} 1606' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    return "".join(g)


def fondo(t, rev):
    s = []
    # pared
    s.append(f"<rect width='{W}' height='{H}' fill='url(#pared)'/>")
    for x in range(-40, W + 80, 120):
        s.append(f"<rect x='{x}' y='0' width='46' height='1640' fill='#ffffff' opacity='0.035'/>")
    # ventana de noche con nieve
    s.append(f"<rect x='270' y='280' width='540' height='640' rx='26' fill='#f3e6cf' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='300' y='310' width='480' height='580' rx='12' fill='url(#noche)' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<circle cx='690' cy='400' r='38' fill='#fff7d6' stroke='#e9dcae' stroke-width='5'/>")
    for x, y, r, ph in STARS:
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{0.5 + 0.45*math.sin(t*3 + ph):.2f}'/>")
    s.append(f"<path d='M300 800 Q420 760 540 790 T780 770 L780 890 L300 890 Z' fill='#eef4fb' stroke='{INK}' stroke-width='5'/>")
    for x, y, r, sp, ph in SNOW:
        yy = 310 + (y - 310 + t * sp) % 580
        xx = x + 10 * math.sin(t * 1.5 + ph)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fff' opacity='0.9'/>")
    s.append(f"<rect x='533' y='310' width='14' height='580' fill='#f3e6cf' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='300' y='593' width='480' height='14' fill='#f3e6cf' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='240' y='912' width='600' height='34' rx='10' fill='#e8d6b6' stroke='{INK}' stroke-width='{LW}'/>")
    # mesa
    s.append(f"<rect x='-20' y='1636' width='{W+40}' height='60' rx='12' fill='#b9763e' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-20' y='1690' width='{W+40}' height='260' fill='#8f5426' stroke='{INK}' stroke-width='{LW}'/>")
    for y in (1760, 1840):
        s.append(f"<path d='M0 {y} Q300 {y-14} 600 {y} T1080 {y}' fill='none' stroke='#6e3e1a' stroke-width='6' opacity='0.7'/>")
    # bolas de Navidad sobre la mesa (izquierda)
    for bx, col, r in ((150, '#d42a3a', 46), (240, '#f0b92c', 36)):
        by = 1640 - r + 4
        s.append(f"<circle cx='{bx}' cy='{by}' r='{r}' fill='{col}' stroke='{INK}' stroke-width='7'/>"
                 f"<rect x='{bx-11}' y='{by-r-14}' width='22' height='18' rx='4' fill='#c9ced6' stroke='{INK}' stroke-width='5'/>"
                 f"<ellipse cx='{bx-r*0.35:.0f}' cy='{by-r*0.35:.0f}' rx='{r*0.22:.0f}' ry='{r*0.14:.0f}' fill='#fff' opacity='0.7'/>")
    # vela (derecha) con llama que tiembla
    fl = 1 + 0.12 * math.sin(t * 17) + 0.06 * math.sin(t * 29)
    s.append(f"<circle cx='880' cy='1488' r='{70*fl:.0f}' fill='url(#vela)'/>")
    s.append(f"<rect x='842' y='1510' width='76' height='132' rx='12' fill='#fff3dc' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M856 1514 Q860 1546 866 1556' fill='none' stroke='#f1dcb6' stroke-width='9' stroke-linecap='round'/>")
    s.append(f"<line x1='880' y1='1510' x2='880' y2='1494' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<g transform='translate(880,1494) scale({1/fl:.3f},{fl:.3f}) rotate({4*math.sin(t*11):.1f})'>"
             f"<path d='M0 0 Q-16 -18 0 -50 Q16 -18 0 0 Z' fill='#ffb52e' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M0 -4 Q-7 -14 0 -30 Q7 -14 0 -4 Z' fill='#fff2a8'/></g>")
    return "".join(s)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.6)
    z = 1 + 0.06 * seg(t, 4.8, REVELACION) + 0.29 * seg(t, REVELACION, REVELACION + 1.0)
    ty = CY + 35 * seg(t, REVELACION, REVELACION + 1.0)
    rise = 260 * (1 - ease(clamp(t / 1.3))) - 14 * math.sin(math.pi * clamp((t - 1.0) / 0.5))
    sway = 2.2 * math.sin(t * 1.6) * (1 - 0.6 * rev)
    defs = ("<linearGradient id='pared' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#17485a'/>"
            "<stop offset='1' stop-color='#2a7080'/></linearGradient>"
            "<linearGradient id='noche' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0f1d48'/>"
            "<stop offset='1' stop-color='#355a9c'/></linearGradient>"
            "<radialGradient id='vela'><stop offset='0' stop-color='#ffe9a8' stop-opacity='0.75'/>"
            "<stop offset='1' stop-color='#ffb04a' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='halo'><stop offset='0' stop-color='#fff6c0' stop-opacity='0.85'/>"
            "<stop offset='0.55' stop-color='#ffe36a' stop-opacity='0.35'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='foco' cx='{CX/W:.3f}' cy='{(CY+35)/H:.3f}' r='0.62'>"
            "<stop offset='0' stop-color='#000' stop-opacity='0'/><stop offset='0.32' stop-color='#000' stop-opacity='0'/>"
            "<stop offset='1' stop-color='#05040f' stop-opacity='1'/></radialGradient>")
    escena = (fondo(t, rev)
              + f"<g transform='translate(0,{rise:.1f}) rotate({sway:.2f},{CX},1640)'>"
              + tallos(t) + planta(t, rev) + maceta(t, rev) + "</g>")
    cuerpo = (f"<g transform='translate({CX},{ty:.1f}) scale({z:.4f}) translate({-CX},{-CY})'>{escena}</g>"
              f"<rect width='{W}' height='{H}' fill='url(#foco)' opacity='{0.5*rev:.3f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{cuerpo}</svg>")
