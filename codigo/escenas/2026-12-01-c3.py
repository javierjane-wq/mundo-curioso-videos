"""Las hojas no se VUELVEN amarillas en otoño: el amarillo ya estaba ahí, escondido bajo la clorofila verde.

0-2,4 s  una rama entra desde la derecha con una gran hoja verde (personaje original con cara) que se balancea.
2,4-5 s  verano: el Sol ilumina la hoja; puntitos verdes de clorofila brillan en ella.
5-7,4 s  llega el otoño: el cielo se templa, el verde se deshace en puntitos que se encogen y asoma el amarillo.
7,4 s    REVELACION: la hoja queda amarilla y dorada, halo y rayos, chispas y zoom de cámara;
         los árboles del fondo también se doran y caen hojitas.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.4    # el verde ha desaparecido: golpe musical
MUSICA = 4

rng = np.random.default_rng(41)
# puntitos de clorofila (rejilla que cubre la hoja); cada uno se encoge con su propio retraso
DOTS = []
for gy in range(-340, 360, 46):
    for gx in range(-300, 320, 46):
        ox = gx + (23 if (gy // 46) % 2 else 0)
        d = math.hypot(ox / 290, gy / 350)
        DOTS.append((ox, gy, clamp(0.85 - 0.55 * d + rng.uniform(-0.12, 0.12), 0, 1)))
CHISPAS = [(rng.uniform(0, 6.28), rng.uniform(330, 520), rng.uniform(7, 15), rng.uniform(0.5, 1.4)) for _ in range(26)]
CAEN = [(rng.uniform(60, 1020), rng.uniform(0, 1), rng.uniform(0.6, 1.0), rng.uniform(0, 6.28)) for _ in range(9)]
ARBOLES = [(90, 1250, 95), (250, 1225, 80), (820, 1240, 90), (990, 1215, 105), (640, 1270, 70)]
HIERBA = [(rng.uniform(0, W), rng.uniform(1800, 1900), rng.uniform(0.8, 1.3), rng.uniform(0, 6.28)) for _ in range(22)]

AX, AY = 540, 1075          # punto de la rama donde cuelga la hoja (posición final)
def _contorno():
    """Hoja ovalada de borde dentado: ancha cerca del peciolo y acabada en punta."""
    der, izq = [], []
    n = 44
    for i in range(n + 1):
        u = i / n
        w = 300 * math.sin(math.pi * u) ** 0.75 * (1 - 0.3 * u) + 10
        if i in (0, n): w = 0 if i == n else 24
        y = -335 + 690 * u
        diente = 10 if (i % 2 and 0 < i < n) else 0
        der.append((w + diente, y)); izq.append((-(w + diente), y))
    pts = der + izq[::-1]
    return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z"


HOJA = _contorno()


def nube(x, y, sc, col):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc})'>"
            f"<path d='M0 60 Q-10 10 45 12 Q60 -40 125 -20 Q170 -55 215 -10 Q275 -5 265 60 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def hojita(col, sc=1.0):
    """Hoja pequeña (sin cara) para la rama y las que caen."""
    return (f"<g transform='scale({sc})'><path d='M0 0 C26 -6 40 -34 34 -64 C10 -60 -6 -30 0 0 Z' fill='{col}' "
            f"stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M2 -4 Q18 -30 30 -58' fill='none' stroke='{INK}' stroke-width='3' opacity='0.5'/></g>")


def hoja(t, otono, rev):
    """La protagonista: hoja ovalada con nervios, peciolo y cara."""
    verde_k = otono
    g = []
    # amarillo debajo (siempre presente)
    amar = mix("#ffc928", "#ffd84a", rev)
    g.append(f"<path d='{HOJA}' fill='{amar}'/>")
    # capa verde = puntitos de clorofila que se encogen
    dots = []
    for x, y, dl in DOTS:
        k = clamp((verde_k - dl * 0.6) / 0.4)
        r = 36 * (1 - ease(k))
        if r > 0.5:
            dots.append(f"<circle cx='{x}' cy='{y}' r='{r:.1f}'/>")
    if dots:
        g.append(f"<g clip-path='url(#cliphoja)' fill='#45b34a'>{''.join(dots)}</g>")
    # brillo de clorofila trabajando con el Sol (verano)
    brillo = seg(t, 2.4, 3.2) * (1 - seg(t, 4.8, 5.6))
    if brillo > 0.02:
        for i, (x, y) in enumerate([(-150, -200), (140, -150), (-180, 150), (170, 190), (0, -250), (60, 260)]):
            a = brillo * (0.5 + 0.5 * math.sin(t * 6 + i * 1.3))
            g.append(f"<g transform='translate({x},{y}) scale({0.7 + 0.4 * a:.2f})' opacity='{a:.2f}'>"
                     f"<path d='M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6 Z' fill='#d9ffb8'/></g>")
    # nervios
    nv = mix("#2f8a35", "#d99a10", otono)
    g.append(f"<path d='M0 -330 L0 -110 M0 165 L0 345' fill='none' stroke='{nv}' stroke-width='10' stroke-linecap='round'/>")
    for y, dx, dy in ((-280, 140, -30), (-200, 225, -55), (-125, 250, -60), (195, 205, -75), (270, 130, -55)):
        for sgn in (-1, 1):
            g.append(f"<path d='M0 {y} Q{sgn * dx * 0.5:.0f} {y + dy * 0.2:.0f} {sgn * dx} {y + dy}' fill='none' stroke='{nv}' "
                     f"stroke-width='8' stroke-linecap='round'/>")
    # contorno
    g.append(f"<path d='{HOJA}' fill='none' stroke='{INK}' stroke-width='{LW + 2}' stroke-linejoin='round'/>")
    # cara
    blink = 0.12 if (((t + 1.2) % 2.9) < 0.13 and not 5.8 < t < 8.6) or (5.4 < t < 5.53) else 1.0
    sorpresa = seg(t, 6.0, 6.8) * (1 - seg(t, 7.6, 8.2))
    ojo_r = 50 + 8 * sorpresa
    mira = 10 * math.sin(t * 0.9) if t < 5.5 else lerp(0, -14, seg(t, 5.5, 6.2)) * (1 - seg(t, 7.4, 8))
    for ex in (-95, 95):
        g.append(f"<ellipse cx='{ex}' cy='-30' rx='{ojo_r:.0f}' ry='{ojo_r * blink:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + mira * 0.6:.1f}' cy='{-22 + mira:.1f}' r='{24 - 4 * sorpresa:.1f}' fill='{INK}'/>"
                     f"<circle cx='{ex + mira * 0.6 - 9:.1f}' cy='{-32 + mira:.1f}' r='9' fill='#ffffff'/>")
    # mejillas
    mej = mix("#ff8a7a", "#ff7a50", otono)
    for ex in (-165, 165):
        g.append(f"<ellipse cx='{ex}' cy='55' rx='34' ry='20' fill='{mej}' opacity='0.75'/>")
    # boca: sonrisa -> "O" de sorpresa -> sonrisa enorme
    if sorpresa > 0.5:
        g.append(f"<ellipse cx='0' cy='85' rx='{26 + 6 * sorpresa:.0f}' ry='{34 + 8 * sorpresa:.0f}' fill='#8a2a1e' stroke='{INK}' stroke-width='7'/>")
    else:
        w = 70 + 40 * rev
        g.append(f"<path d='M{-w:.0f} 60 Q0 {130 + 40 * rev:.0f} {w:.0f} 60 Q0 {95 + 10 * rev:.0f} {-w:.0f} 60 Z' fill='#8a2a1e' stroke='{INK}' "
                 f"stroke-width='7' stroke-linejoin='round'/>")
    return "".join(g)


def frame(t):
    otono = seg(t, 4.9, 7.4)                 # el verde se va
    rev = seg(t, REVELACION - 0.2, REVELACION + 0.5)
    cal = seg(t, 4.8, 7.0)                   # cielo y paisaje de otoño
    top = mix(mix("#45aef0", "#8fb8d8", seg(t, 4.8, 5.6)), "#f0a35e", seg(t, 5.3, 6.8)); low = mix("#c9efff", "#ffe2b0", seg(t, 4.8, 6.4))
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'><defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         "<radialGradient id='sol'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.9'/><stop offset='1' stop-color='#ffd36b' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#fff8d0' stop-opacity='{0.95 * rev:.3f}'/>"
         f"<stop offset='0.45' stop-color='#ffd34a' stop-opacity='{0.55 * rev:.3f}'/><stop offset='1' stop-color='#ffb020' stop-opacity='0'/></radialGradient>",
         f"<clipPath id='cliphoja'><path d='{HOJA}'/></clipPath>",
         f"</defs><rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # entrada de la rama + balanceo de la hoja
    dx = lerp(430, 0, seg(t, 0, 1.6))
    ax = AX + dx
    ang = 16 * math.exp(-t * 0.9) * math.sin(t * 4.2) + 3.5 * math.sin(t * 1.6) + (2 * math.sin(t * 9) * rev * (1 - seg(t, 8.2, 9)))
    cx, cy = ax, AY + 380
    z = 1 + 0.10 * seg(t, 7.1, 8.1) + 0.04 * seg(t, 8.1, 10)
    s.append(f"<g transform='translate(540,1450) scale({z:.4f}) translate(-540,-1450)'>")
    # sol
    sx, sy = lerp(860, 840, cal), lerp(560, 760, cal)
    s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='240' fill='url(#sol)'/>")
    s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='82' fill='{mix('#ffe066', '#ffb347', cal)}' stroke='{INK}' stroke-width='7'/>")
    # nubes
    for i, (nx, ny, sc) in enumerate([(120, 640, 1.2), (720, 460, 0.9), (380, 860, 0.85)]):
        ddx = (t * 18 * (1 + 0.3 * i)) % 1500 - 300
        s.append(nube(nx + ddx - 300, ny, sc, mix("#ffffff", "#fff1dc", cal)))
    # colinas y árboles lejanos
    s.append(f"<path d='M-20 1300 Q240 1200 540 1270 T1100 1240 L1100 1920 L-20 1920 Z' fill='{mix('#7cc35a', '#c9a64a', cal)}' stroke='{INK}' stroke-width='{LW}'/>")
    copas = [mix("#4fae4a", c, cal) for c in ("#ffb627", "#ff7a2f", "#ffd23f", "#e8552c", "#ffc43d")]
    for i, (tx, ty, tr) in enumerate(ARBOLES):
        sw = 4 * math.sin(t * 1.5 + i)
        s.append(f"<rect x='{tx - 14}' y='{ty - 10}' width='28' height='{tr + 40}' rx='6' fill='#8a5a3a' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<g transform='translate({tx + sw:.1f},{ty - tr * 0.55:.0f})'>"
                 f"<circle cx='0' cy='0' r='{tr}' fill='{copas[i]}' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{-tr * 0.35:.0f}' cy='{-tr * 0.3:.0f}' r='{tr * 0.28:.0f}' fill='#ffffff' opacity='0.18'/></g>")
    s.append(f"<path d='M-20 1700 Q300 1630 620 1690 T1100 1670 L1100 1920 L-20 1920 Z' fill='{mix('#5fb04a', '#b98a3a', cal)}' stroke='{INK}' stroke-width='{LW}'/>")
    for hx, hy, hs, ph in HIERBA:
        sw = 7 * math.sin(t * 2.4 + ph)
        s.append(f"<g transform='translate({hx:.0f},{hy:.0f}) scale({hs:.2f})'>"
                 f"<path d='M-10 0 Q{-14 + sw:.1f} -26 {-18 + sw:.1f} -42 M0 0 Q{sw:.1f} -32 {2 + sw:.1f} -54 M10 0 Q{14 + sw:.1f} -24 {20 + sw:.1f} -38' "
                 f"fill='none' stroke='{mix('#3f7f2a', '#8a5a22', cal)}' stroke-width='6' stroke-linecap='round'/></g>")
    # halo y rayos de la revelación
    if rev > 0.01:
        s.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='{lerp(250, 620, rev):.0f}' fill='url(#halo)'/>")
        rays = []
        for i in range(12):
            a = math.radians(i * 30 + t * 22)
            r1, r2 = 380, lerp(400, 640, rev)
            a1, a2 = a - 0.07, a + 0.07
            rays.append(f"M{cx + r1 * math.cos(a):.0f} {cy + r1 * math.sin(a):.0f} L{cx + r2 * math.cos(a1):.0f} {cy + r2 * math.sin(a1):.0f} "
                        f"L{cx + r2 * math.cos(a2):.0f} {cy + r2 * math.sin(a2):.0f} Z")
        s.append(f"<path d='{' '.join(rays)}' fill='#fff2a8' opacity='{0.55 * rev:.2f}'/>")
    # rama (entra desde la derecha)
    rama = mix("#7a4a2a", "#6e4026", cal)
    s.append(f"<g transform='translate({dx:.1f},0)'>")
    s.append(f"<path d='M1200 1040 Q900 1050 700 1068 Q560 1078 420 1066 L418 1094 Q560 1108 700 1100 Q900 1092 1200 1100 Z' "
             f"fill='{rama}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M820 1058 Q860 1010 900 990' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M820 1058 Q860 1010 900 990' fill='none' stroke='{rama}' stroke-width='10' stroke-linecap='round'/>")
    pequenas = [(900, 992, -20), (470, 1070, 200), (760, 1080, 160), (1000, 1050, -40)]
    for i, (px, py, rot) in enumerate(pequenas):
        col = mix("#45b34a", ("#ffcc2e", "#ff9a2e", "#ffd84a", "#ff8a2a")[i], seg(t, 5.2 + 0.3 * i, 7.0 + 0.2 * i))
        s.append(f"<g transform='translate({px},{py}) rotate({rot + 6 * math.sin(t * 2 + i):.1f})'>{hojita(col, 1.15)}</g>")
    s.append("</g>")
    # hojitas de otoño que caen (solo en la mitad de abajo)
    caen = seg(t, 5.6, 6.6)
    if caen > 0.01:
        for i, (fx, ph, sc, rot) in enumerate(CAEN):
            y = 1000 + ((t - 5.6) * 150 * sc + ph * 900) % 900
            x = fx + 50 * math.sin(t * 1.8 + rot)
            col = ("#ffcc2e", "#ff9a2e", "#e8552c")[i % 3]
            s.append(f"<g transform='translate({x:.0f},{y:.0f}) rotate({rot * 57 + t * 90:.0f})' opacity='{caen:.2f}'>{hojita(col, 0.9 * sc)}</g>")
    # peciolo + hoja colgando
    s.append(f"<g transform='rotate({ang:.2f},{ax:.1f},{AY})'>")
    s.append(f"<path d='M{ax:.1f} {AY} L{ax:.1f} {AY + 60}' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M{ax:.1f} {AY} L{ax:.1f} {AY + 60}' stroke='{mix('#3f9a40', '#d99a10', otono)}' stroke-width='10' stroke-linecap='round'/>")
    bounce = 1 + 0.06 * math.sin(math.pi * clamp((t - REVELACION) / 0.5)) if t > REVELACION else 1
    s.append(f"<g transform='translate({cx:.1f},{cy:.1f}) scale({bounce:.4f})'>{hoja(t, otono, rev)}</g>")
    s.append("</g>")
    # chispas doradas alrededor tras la revelación
    if rev > 0.01:
        for a0, rr, sz, sp in CHISPAS:
            a = a0 + t * sp
            x = cx + rr * math.cos(a); y = cy + rr * 1.15 * math.sin(a)
            al = rev * (0.5 + 0.5 * math.sin(t * 7 + a0 * 3))
            s.append(f"<g transform='translate({x:.0f},{y:.0f}) scale({sz / 14:.2f})' opacity='{al:.2f}'>"
                     f"<path d='M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6 Z' fill='#fff6b0' stroke='{INK}' stroke-width='3'/></g>")
    s.append("</g></svg>")
    return "".join(s)
