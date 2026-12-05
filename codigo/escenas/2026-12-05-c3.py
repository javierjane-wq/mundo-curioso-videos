"""2026-12-05-c3 · La piedra pómez flota en el agua.

Una laguna junto a un volcán, vista en corte (cielo arriba, agua y fondo de arena abajo).
Dos piedras con cara esperan en dos rocas de la orilla: una piedra normal (basalto, oscura y
angulosa) y una piedra pómez (clara, redondeada y llena de poros).
0-2,5 s: entran las dos.  2,5-4,5 s: el basalto salta, salpica y se hunde hasta el fondo.
5-7,4 s: salta la pómez, se zambulle y se queda abajo, nerviosa.
REVELACION: sube de golpe y FLOTA: destello, agua más clara, poros que brillan como burbujas, zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.45
MUSICA = 4

SURF = 1210          # nivel del agua
BOTTOM = 1790        # fondo de arena

rng = np.random.default_rng(12)
BUBBLES = [(rng.uniform(40, 1040), rng.uniform(0, 600), rng.uniform(5, 13), rng.uniform(40, 90)) for _ in range(26)]
PORES = [(-58, -30, 13, 9), (-20, -52, 9, 7), (30, -40, 14, 10), (70, -12, 10, 8), (-80, 18, 9, 7),
         (-36, 30, 15, 10), (14, 12, 9, 7), (52, 36, 13, 9), (-4, 56, 10, 7), (88, 30, 7, 5),
         (-62, -62, 6, 5), (40, -72, 7, 5), (-100, -10, 6, 5), (96, -40, 6, 5)]
SPARKS = [(math.cos(a) * 1.0, math.sin(a) * 1.0) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]


def blob(rx, ry, amps, n=18):
    """Contorno abultado y cerrado (curvas suaves entre puntos medios)."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        r = 1 + sum(am * math.sin(k * a + ph) for k, am, ph in amps)
        pts.append((rx * r * math.cos(a), ry * r * math.sin(a)))
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    d = f"M{mids[-1][0]:.1f} {mids[-1][1]:.1f} "
    for i in range(n):
        d += f"Q{pts[i][0]:.1f} {pts[i][1]:.1f} {mids[i][0]:.1f} {mids[i][1]:.1f} "
    return d + "Z"


PUMICE_D = blob(118, 88, [(3, 0.06, 0.4), (5, 0.04, 1.3), (7, 0.025, 2.0)])
BASALT_D = "M-95 40 L-80 -40 L-30 -78 L40 -72 L92 -30 L100 38 L60 78 L-50 80 Z"


def ojos(t, look_x, look_y, blink_off, escala=1.0, preocupado=0.0):
    blink = 1.0 if ((t + blink_off) % 2.9) > 0.13 else 0.12
    g = []
    for ex in (-34, 34):
        g.append(f"<g transform='translate({ex * escala:.1f},{-16 * escala:.1f}) scale({escala:.3f})'>"
                 f"<ellipse rx='24' ry='{29 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{look_x:.1f}' cy='{look_y + 3:.1f}' r='12' fill='{INK}'/>"
                     f"<circle cx='{look_x - 4:.1f}' cy='{look_y - 2:.1f}' r='4.5' fill='#fff'/>")
        if preocupado > 0.05:   # cejas inclinadas
            s = 1 if ex < 0 else -1
            g.append(f"<line x1='{-20 * s:.0f}' y1='{-42 + 10 * preocupado:.1f}' x2='{14 * s:.0f}' y2='{-36 - 4 * preocupado:.1f}' "
                     f"stroke='{INK}' stroke-width='6' stroke-linecap='round' opacity='{preocupado:.2f}'/>")
        g.append("</g>")
    return "".join(g)


def boca(tipo, y=34, k=1.0):
    if tipo == "sonrisa":
        return (f"<path d='M-26 {y} Q0 {y + 26 * k:.1f} 26 {y}' fill='#7a2e2a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                f"<path d='M-12 {y + 9 * k:.1f} Q0 {y + 18 * k:.1f} 12 {y + 9 * k:.1f}' fill='#ff8a8a'/>")
    if tipo == "o":
        return f"<ellipse cx='0' cy='{y + 6}' rx='11' ry='15' fill='#7a2e2a' stroke='{INK}' stroke-width='6'/>"
    return f"<path d='M-20 {y + 4} Q0 {y - 6} 20 {y + 4}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"


def pomez(t, x, y, rot, look_x, look_y, humor, brillo, sq=1.0):
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({1.25 / sq:.3f},{1.25 * sq:.3f})'>"]
    g.append(f"<path d='{PUMICE_D}' fill='{mix('#e8dfcb', '#f6f1e4', brillo)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-70 -50 Q-30 -82 30 -74' fill='none' stroke='#fffaf0' stroke-width='12' stroke-linecap='round' opacity='0.8'/>")
    for px, py, rx, ry in PORES:
        if abs(px) < 60 and -50 < py < 0:   # deja sitio a los ojos
            continue
        g.append(f"<ellipse cx='{px}' cy='{py}' rx='{rx}' ry='{ry}' fill='{mix('#b9ab90', '#9fe6ff', brillo)}' stroke='{INK}' stroke-width='3.5'/>")
        if brillo > 0.05:
            g.append(f"<circle cx='{px - rx * 0.35:.1f}' cy='{py - ry * 0.35:.1f}' r='{max(2, rx * 0.3):.1f}' fill='#fff' opacity='{brillo:.2f}'/>")
    g.append(ojos(t, look_x, look_y, 0.0, 1.0, 1.0 if humor == "o" else 0.0))
    g.append(f"<ellipse cx='-62' cy='22' rx='14' ry='8' fill='#ff9d8a' opacity='0.6'/><ellipse cx='62' cy='22' rx='14' ry='8' fill='#ff9d8a' opacity='0.6'/>")
    g.append(boca(humor, 26, 1.0))
    g.append("</g>")
    return "".join(g)


def basalto(t, x, y, rot, look_x, look_y, humor):
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale(1.25)'>"]
    g.append(f"<path d='{BASALT_D}' fill='#4f5462' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-30 -66 L36 -60 L76 -28' fill='none' stroke='#7c8293' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<path d='M-70 50 L-20 64 L40 60' fill='none' stroke='#3a3e49' stroke-width='8' stroke-linecap='round'/>")
    g.append(f"<g transform='translate(0,6)'>{ojos(t, look_x, look_y, 1.3, 0.85, 1.0 if humor == 'o' else 0.0)}{boca(humor, 30, 0.8)}</g>")
    g.append("</g>")
    return "".join(g)


def salpicadura(t, x, t0, fuerza=1.0):
    k = (t - t0) / 0.9
    if k < 0 or k > 1:
        return ""
    g = []
    for i, ang in enumerate((-70, -50, -30, 30, 50, 70, -85, 85)):
        a = math.radians(ang - 90)
        v = (330 + 60 * (i % 3)) * fuerza
        dx = math.cos(a) * v * k * 0.9
        dy = math.sin(a) * v * k + 520 * k * k
        r = 13 * (1 - k * 0.6)
        g.append(f"<circle cx='{x + dx:.1f}' cy='{SURF + dy:.1f}' r='{r:.1f}' fill='#e8f8ff' stroke='{INK}' stroke-width='4' opacity='{1 - k * 0.5:.2f}'/>")
    for j in range(3):
        kk = clamp(k * 1.3 - j * 0.18)
        if 0 < kk < 1:
            g.append(f"<ellipse cx='{x:.1f}' cy='{SURF:.1f}' rx='{60 + 260 * kk:.1f}' ry='{10 + 30 * kk:.1f}' fill='none' stroke='#ffffff' stroke-width='6' opacity='{(1 - kk) * 0.9:.2f}'/>")
    return "".join(g)


def pez(x, y, col, esc, dirx, t):
    cola = 10 * math.sin(t * 9)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({esc * dirx:.2f},{esc:.2f})'>"
            f"<path d='M-40 0 L-70 {-22 + cola:.1f} L-70 {22 + cola:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse rx='48' ry='28' fill='{col}' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-6 -26 Q4 -44 18 -26' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='24' cy='-6' r='9' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='26' cy='-6' r='4.5' fill='{INK}'/></g>")


def frame(t):
    rev = seg(t, REVELACION - 0.05, REVELACION + 0.45)   # destello y color
    luz = seg(t, REVELACION, REVELACION + 0.7)
    s = []
    defs = (f"<linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'>"
            f"<stop offset='0' stop-color='{mix('#5fb8f2', '#4fb0f5', luz)}'/><stop offset='0.7' stop-color='{mix('#a9e0ff', '#c8f0ff', luz)}'/>"
            f"<stop offset='1' stop-color='{mix('#fff0c8', '#fff8dc', luz)}'/></linearGradient>"
            f"<linearGradient id='agua' x1='0' y1='0' x2='0' y2='1'>"
            f"<stop offset='0' stop-color='{mix('#3aa8d8', '#4fd0f0', luz)}'/><stop offset='1' stop-color='{mix('#14588f', '#1f7fb5', luz)}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95 * luz:.3f}'/>"
            f"<stop offset='0.4' stop-color='#ffe680' stop-opacity='{0.55 * luz:.3f}'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='sol'><stop offset='0' stop-color='#fff7d0' stop-opacity='0.9'/><stop offset='1' stop-color='#ffd86b' stop-opacity='0'/></radialGradient>")
    s.append(f"<rect width='{W}' height='{H}' fill='url(#cielo)'/>")

    # --- posiciones de los personajes ---
    # pómez: entra a saltitos desde la izquierda, salta en 5,0 s, se hunde, sube y flota en la revelación
    if t < 1.4:
        k = seg(t, 0, 1.4)
        px = lerp(20, 150, k); py = 1060 - abs(math.sin(k * math.pi * 3)) * 70 * (1 - k * 0.5); prot = -10 + 10 * k
    elif t < 5.0:
        px = 150; py = 1060 - 4 * abs(math.sin(t * 2.4)); prot = 3 * math.sin(t * 1.7)
    elif t < 5.7:
        k = (t - 5.0) / 0.7
        px = lerp(150, 470, k); py = lerp(1060, SURF, k) - 260 * math.sin(math.pi * k) * (1 - 0.35 * k); prot = 40 * k
    elif t < 7.0:
        k = seg(t, 5.7, 6.5)
        px = 470 + 8 * math.sin(t * 7) * seg(t, 6.3, 6.6); py = lerp(SURF, 1440, k) + 8 * math.sin(t * 9) * seg(t, 6.4, 6.6)
        prot = lerp(40, 0, k) + 6 * math.sin(t * 8) * seg(t, 6.4, 6.7)
    else:
        k = seg(t, 7.0, REVELACION)
        over = math.sin(clamp((t - REVELACION) / 0.6) * math.pi) * 40 if t >= REVELACION else 0
        bob = 8 * math.sin((t - REVELACION) * 3.2) * seg(t, REVELACION + 0.4, REVELACION + 0.8)
        px = 470; py = lerp(1440, SURF - 22, k * k) - over + bob; prot = 5 * math.sin(t * 2)
    # basalto: entra por la derecha, salta en 2,5 s y se hunde hasta el fondo
    if t < 1.2:
        k = seg(t, 0, 1.2)
        bx = lerp(1070, 935, k); by = 1066 - abs(math.sin(k * math.pi * 2)) * 50 * (1 - k * 0.5); brot = 8 - 8 * k
    elif t < 2.5:
        bx = 935; by = 1066; brot = 2 * math.sin(t * 3)
    elif t < 3.0:
        k = (t - 2.5) / 0.5
        bx = lerp(935, 730, k); by = lerp(1066, SURF, k) - 200 * math.sin(math.pi * k); brot = -50 * k
    else:
        k = seg(t, 3.0, 4.4)
        bx = 730; by = lerp(SURF, BOTTOM - 92, k); brot = lerp(-50, -20, k)
        if t > 4.4:
            brot = -20 + 2 * math.sin(t * 2)

    # --- cámara ---
    z = 1 + 0.2 * seg(t, REVELACION - 0.05, REVELACION + 0.8)
    cuerpo = []
    # sol
    cuerpo.append(f"<circle cx='860' cy='420' r='{230 + 60 * luz:.0f}' fill='url(#sol)'/>")
    cuerpo.append(f"<circle cx='860' cy='420' r='70' fill='#fff2b0' stroke='#ffc94a' stroke-width='8'/>")
    # nubes
    for i, (cx, cy, sc) in enumerate([(160, 380, 1.1), (720, 640, 0.9), (420, 260, 0.8)]):
        dx = (t * (16 + 6 * i)) % 1500 - 300
        cuerpo.append(f"<g transform='translate({(cx + dx) % 1500 - 250:.0f},{cy}) scale({sc})'>"
                      f"<path d='M0 40 Q10 -10 70 0 Q100 -50 160 -10 Q220 -30 240 30 Q260 60 220 60 L20 60 Q-20 60 0 40 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # volcán lejano con humo
    for i in range(4):
        ph = (t * 0.35 + i / 4) % 1
        cuerpo.append(f"<circle cx='{600 + 60 * ph + 15 * math.sin(i):.0f}' cy='{930 - 260 * ph:.0f}' r='{22 + 40 * ph:.0f}' fill='#c9c4c9' stroke='{INK}' stroke-width='5' opacity='{0.9 * (1 - ph):.2f}'/>")
    cuerpo.append(f"<path d='M300 {SURF} L540 950 Q600 925 660 950 L900 {SURF} Z' fill='#9b6b55' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    cuerpo.append(f"<path d='M540 950 Q600 925 660 950 L640 990 L610 970 L580 995 L560 970 Z' fill='#e2683c' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    cuerpo.append(f"<path d='M180 {SURF} Q300 1120 420 {SURF} Z' fill='#6fae5c' stroke='{INK}' stroke-width='7'/>")
    cuerpo.append(f"<path d='M760 {SURF} Q880 1130 980 {SURF} Z' fill='#5f9f50' stroke='{INK}' stroke-width='7'/>")
    # agua (cuerpo)
    cuerpo.append(f"<rect x='-200' y='{SURF}' width='{W + 400}' height='{H - SURF + 200}' fill='url(#agua)'/>")
    # rayos de luz bajo el agua
    for i, lx in enumerate((160, 420, 700, 960)):
        sw = 25 * math.sin(t * 0.8 + i)
        cuerpo.append(f"<path d='M{lx - 40 + sw:.0f} {SURF} L{lx + 40 + sw:.0f} {SURF} L{lx + 120:.0f} {BOTTOM} L{lx - 20:.0f} {BOTTOM} Z' fill='#ffffff' opacity='{0.07 + 0.08 * luz:.2f}'/>")
    # fondo de arena
    cuerpo.append(f"<path d='M-200 {BOTTOM} Q200 {BOTTOM - 30} 540 {BOTTOM} T1280 {BOTTOM} L1280 2120 L-200 2120 Z' fill='#f1cf86' stroke='{INK}' stroke-width='{LW}'/>")
    for sx, sy in ((90, 1850), (380, 1880), (640, 1840), (980, 1870)):
        cuerpo.append(f"<ellipse cx='{sx}' cy='{sy}' rx='22' ry='9' fill='#d9b26a'/>")
    # algas
    for i, (ax, alto, col) in enumerate(((330, 230, '#3fa34d'), (590, 170, '#58b85a'), (1010, 260, '#2f8f45'), (60, 200, '#58b85a'))):
        sw = 22 * math.sin(t * 1.6 + i)
        cuerpo.append(f"<path d='M{ax} {BOTTOM + 10} Q{ax + sw:.0f} {BOTTOM - alto / 2:.0f} {ax - sw * 0.5:.0f} {BOTTOM - alto}' fill='none' stroke='{INK}' stroke-width='24' stroke-linecap='round'/>"
                      f"<path d='M{ax} {BOTTOM + 10} Q{ax + sw:.0f} {BOTTOM - alto / 2:.0f} {ax - sw * 0.5:.0f} {BOTTOM - alto}' fill='none' stroke='{col}' stroke-width='12' stroke-linecap='round'/>")
    # peces
    f1 = (t * 120) % 1500 - 200
    cuerpo.append(pez(f1, 1600 + 10 * math.sin(t * 2), '#ff9a3c', 0.9, 1, t))
    f2 = 1250 - (t * 90) % 1500
    cuerpo.append(pez(f2, 1690 + 8 * math.sin(t * 2.5 + 1), '#ffd23f', 0.7, -1, t))
    # burbujas que suben
    for bx0, off, br, sp in BUBBLES:
        yy = BOTTOM - ((off + t * sp) % (BOTTOM - SURF - 20))
        cuerpo.append(f"<circle cx='{bx0 + 10 * math.sin(t * 2 + bx0):.0f}' cy='{yy:.0f}' r='{br:.1f}' fill='none' stroke='#e6f7ff' stroke-width='3' opacity='0.7'/>")
    # rocas de la orilla (izquierda y derecha)
    cuerpo.append(f"<path d='M-20 1165 L250 1165 Q295 1170 292 1215 L280 1330 Q230 1500 220 {BOTTOM + 20} L-20 {BOTTOM + 20} Z' fill='#8a6a55' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    cuerpo.append(f"<path d='M-20 1165 L250 1165 Q295 1170 292 1215 L40 1215 Z' fill='#a8826a'/>")
    cuerpo.append(f"<path d='M1100 1165 L850 1165 Q810 1172 818 1215 L840 1350 Q880 1550 900 {BOTTOM + 20} L1100 {BOTTOM + 20} Z' fill='#8a6a55' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    cuerpo.append(f"<path d='M1100 1165 L850 1165 Q810 1172 818 1215 L1080 1215 Z' fill='#a8826a'/>")
    for cx, cy in ((90, 1420), (150, 1600), (960, 1450), (1010, 1640)):
        cuerpo.append(f"<path d='M{cx - 30} {cy} L{cx + 30} {cy + 12}' stroke='#6b4f3e' stroke-width='8' stroke-linecap='round'/>")
    # halo de la revelación detrás de la pómez
    if luz > 0:
        cuerpo.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{lerp(120, 460, luz):.0f}' fill='url(#halo)'/>")
        for i in range(12):
            a = i * math.pi / 6 + t * 0.4
            r1, r2 = 185, lerp(185, 420, luz)
            cuerpo.append(f"<line x1='{px + r1 * math.cos(a):.0f}' y1='{py + r1 * math.sin(a):.0f}' x2='{px + r2 * math.cos(a):.0f}' y2='{py + r2 * math.sin(a):.0f}' "
                          f"stroke='#fff3a8' stroke-width='14' stroke-linecap='round' opacity='{0.7 * luz:.2f}'/>")
    # personajes
    look_b = (8, -6) if t < 2.5 else ((-8, 0) if t < 3.0 else (0, -10))
    hum_b = "sonrisa" if t < 2.5 else "o"
    if t > 2.95:   # burbujas del basalto al hundirse
        for i in range(6):
            ph = (t * 1.6 + i / 6) % 1
            if t < 4.6 or ph < 0.5:
                cuerpo.append(f"<circle cx='{bx + 30 * math.sin(i * 2.1 + t):.0f}' cy='{by - 110 - ph * 220:.0f}' r='{6 + 5 * (i % 3)}' fill='none' stroke='#e6f7ff' stroke-width='4' opacity='{1 - ph:.2f}'/>")
    if t > 4.3:   # polvo de arena al tocar fondo
        k = clamp((t - 4.3) / 0.8)
        for d in (-1, 1):
            cuerpo.append(f"<ellipse cx='{bx + d * (60 + 90 * k):.0f}' cy='{BOTTOM - 15:.0f}' rx='{30 + 30 * k:.0f}' ry='{14 + 8 * k:.0f}' fill='#f6e0ae' opacity='{0.8 * (1 - k):.2f}'/>")
    cuerpo.append(basalto(t, bx, by, brot, *look_b, hum_b))

    if t < 2.5:
        look_p = (6, -6); hum_p = "sonrisa"
    elif t < 5.0:
        look_p = (10, 6); hum_p = "o" if t > 3.2 else "sonrisa"
    elif t < 5.7:
        look_p = (8, 4); hum_p = "sonrisa"
    elif t < REVELACION:
        look_p = (6 * math.sin(t * 5), -10); hum_p = "o"
    else:
        look_p = (0, -4); hum_p = "sonrisa"
    sq = 1.0
    if t >= REVELACION:
        sq = 1 - 0.12 * math.sin(clamp((t - REVELACION) / 0.35) * math.pi)
    cuerpo.append(pomez(t, px, py, prot, look_p[0], look_p[1], hum_p, rev, sq))
    # chispas de la revelación
    if REVELACION <= t < REVELACION + 1.4:
        k = (t - REVELACION) / 1.4
        for i, (cx, cy) in enumerate(SPARKS):
            r = 200 + 260 * ease(k)
            sx, sy = px + cx * r, py + cy * r * 0.8
            sz = 18 * (1 - k)
            cuerpo.append(f"<path d='M{sx:.0f} {sy - sz * 1.6:.0f} L{sx + sz * 0.4:.0f} {sy - sz * 0.4:.0f} L{sx + sz * 1.6:.0f} {sy:.0f} L{sx + sz * 0.4:.0f} {sy + sz * 0.4:.0f} "
                          f"L{sx:.0f} {sy + sz * 1.6:.0f} L{sx - sz * 0.4:.0f} {sy + sz * 0.4:.0f} L{sx - sz * 1.6:.0f} {sy:.0f} L{sx - sz * 0.4:.0f} {sy - sz * 0.4:.0f} Z' "
                          f"fill='#fff59a' stroke='{INK}' stroke-width='3'/>")
    # velo de agua por delante (tiñe lo sumergido) y línea de la superficie con olas
    wave = " ".join(f"L{x} {SURF + 9 * math.sin(x / 70 + t * 3):.1f}" for x in range(-200, W + 240, 40))
    cuerpo.append(f"<path d='M-200 {SURF} {wave} L{W + 240} {H + 200} L-200 {H + 200} Z' fill='#2f9bd0' opacity='0.28'/>")
    cuerpo.append(f"<path d='M-200 {SURF} {wave}' fill='none' stroke='#ffffff' stroke-width='8' opacity='0.85'/>")
    # anillos donde flota la pómez
    if t >= REVELACION:
        for j in range(2):
            kk = ((t - REVELACION) * 0.7 + j * 0.5) % 1
            cuerpo.append(f"<ellipse cx='{px:.0f}' cy='{SURF + 6}' rx='{160 + 140 * kk:.0f}' ry='{16 + 14 * kk:.0f}' fill='none' stroke='#ffffff' stroke-width='6' opacity='{0.9 * (1 - kk):.2f}'/>")
    cuerpo.append(salpicadura(t, 730, 2.95, 1.0))
    cuerpo.append(salpicadura(t, 470, 5.65, 0.8))

    s.append(zoom(470, SURF - 40, z, "".join(cuerpo)))
    # destello blanco breve en la revelación
    fl = clamp(1 - abs(t - REVELACION - 0.05) / 0.18)
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.45 * fl:.2f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
