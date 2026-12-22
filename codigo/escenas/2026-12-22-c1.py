"""2026-12-22-c1 · La manzana flota porque una cuarta parte de su volumen (~25 %) es aire.

Una manzana con cara cae a un estanque (vista en corte), se hunde un poco y vuelve a flotar;
una piedra cae al lado y se va al fondo. En la revelación la piel se vuelve transparente y se
ve por dentro llena de burbujas de aire, con rayos de luz y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.0   # la manzana se ve por dentro llena de aire
MUSICA = 4

SURF = 1250          # nivel del agua
BOTTOM = 1790        # fondo de arena
rng = np.random.default_rng(22)
CLOUDS = [(160, 380, 1.3, 9), (760, 260, 1.1, 13), (520, 640, 0.9, 7), (980, 760, 1.0, 11)]
SAND = [(rng.uniform(20, 1060), rng.uniform(1810, 1900), rng.uniform(14, 30)) for _ in range(16)]
WEEDS = [(90, 0.0), (190, 1.3), (900, 0.7), (1000, 2.1), (640, 1.7)]
# burbujas de aire dentro de la manzana (x, y, r, aparece en)
AIR = []
for i in range(80):
    a = rng.uniform(0, 2 * math.pi); d = math.sqrt(rng.uniform(0.04, 1)) * 98
    AIR.append((d * math.cos(a), d * math.sin(a) * 0.95 + 5, rng.uniform(9, 17), 7.05 + rng.uniform(0, 0.5)))
RISE = [(rng.uniform(-90, 90), rng.uniform(0, 1.2), rng.uniform(8, 16)) for _ in range(14)]

APPLE = ("M0 -95 C40 -142 142 -122 142 -20 C142 82 82 142 32 136 C16 134 -16 134 -32 136 "
         "C-82 142 -142 82 -142 -20 C-142 -122 -40 -142 0 -95 Z")


def apple_pos(t):
    """Centro de la manzana: cae, se hunde un poco, sube y flota balanceándose."""
    float_y = SURF + 70
    if t < 0.55:
        y = lerp(1000, SURF + 10, (t / 0.55) ** 2)
    elif t < 1.1:
        y = lerp(SURF + 10, SURF + 290, ease((t - 0.55) / 0.55))
    elif t < 2.0:
        y = lerp(SURF + 290, float_y - 20, ease((t - 1.1) / 0.9))
    else:
        k = t - 2.0
        y = float_y + 20 * math.exp(-k * 1.5) * math.sin(k * 6) + 6 * math.sin(t * 2.2)
    # en la revelación sube un poco con rebote (está llena de aire)
    y -= 30 * seg(t, 7.0, 7.5) - 12 * math.sin(math.pi * clamp((t - 7.5) / 0.5)) * (t > 7.5)
    rot = 8 * math.sin(t * 1.9) if t > 1.0 else lerp(-25, 0, t)
    return 540, y, rot


def apple(t):
    x, y, rot = apple_pos(t)
    rev = seg(t, 6.95, 7.45)
    tens = seg(t, 5.0, 6.9)
    wob = 4 * math.sin(t * 30) * tens * (1 - rev)
    blink = 1.0 if (t % 2.7) > 0.13 else 0.12
    if 5.6 < t < 7.0: blink = 1.0
    g = [f"<g transform='translate({x + wob:.1f},{y:.1f}) rotate({rot:.1f}) scale(1.35)'>"]
    # halo en la revelación
    if rev > 0:
        g.append(f"<circle r='{lerp(120, 250, rev):.0f}' fill='url(#halo)'/>")
    skin = mix("#e8323c", "#ff6b6b", 0.3 * tens)
    g.append(f"<path d='{APPLE}' fill='{skin}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # brillo y sombra de volumen
    g.append(f"<path d='M60 -90 C120 -80 132 10 110 70 C100 40 90 -40 60 -90 Z' fill='#b71d2a' opacity='{0.55 * (1 - rev):.2f}'/>")
    g.append(f"<ellipse cx='-78' cy='-52' rx='22' ry='38' fill='#fff' opacity='{0.75 * (1 - rev):.2f}' transform='rotate(25 -78 -52)'/>")
    # interior (corte transparente): pulpa crema llena de burbujas de aire
    if rev > 0:
        g.append(f"<g opacity='{rev:.3f}'>")
        g.append(f"<path d='{APPLE}' fill='#fff1cf' transform='scale(0.84)' stroke='#f2c66d' stroke-width='6'/>")
        for bx, by, br, ta in AIR:
            s = rebote(t, ta, 0.35)
            if s <= 0: continue
            if abs(bx) < 78 and -52 < by < 74: continue
            if abs(bx) < 45 and by < -62: continue
            r = br * s * (1 + 0.08 * math.sin(t * 6 + bx))
            g.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{r:.1f}' fill='#bfeaff' stroke='#2a6fb0' stroke-width='3.5'/>"
                     f"<circle cx='{bx - r * 0.35:.0f}' cy='{by - r * 0.35:.0f}' r='{r * 0.3:.1f}' fill='#fff'/>")
        g.append("</g>")
        # piel transparente: solo el contorno rojo
        g.append(f"<path d='{APPLE}' fill='none' stroke='#e8323c' stroke-width='14' opacity='{rev:.2f}'/>")
        g.append(f"<path d='{APPLE}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # rabito y hoja
    leaf = 10 * math.sin(t * 3.1)
    g.append(f"<path d='M0 -95 C2 -120 8 -140 18 -160' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M0 -95 C2 -120 8 -140 18 -160' fill='none' stroke='#7a4a26' stroke-width='11' stroke-linecap='round'/>")
    g.append(f"<g transform='translate(14,-140) rotate({-30 + leaf:.1f})'>"
             f"<path d='M0 0 C25 -38 80 -40 100 -18 C78 8 30 18 0 0 Z' fill='#5cc24a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M6 -2 C35 -14 65 -18 92 -18' fill='none' stroke='#2f7a2a' stroke-width='4'/></g>")
    # cara
    look = 10 * math.sin(t * 1.2) if t < 5 else 0
    eyes_up = -6 * tens
    for ex in (-46, 46):
        g.append(f"<ellipse cx='{ex}' cy='-18' rx='24' ry='{30 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + look:.1f}' cy='{-14 + eyes_up:.1f}' r='13' fill='{INK}'/>"
                     f"<circle cx='{ex + look - 4:.1f}' cy='{-20 + eyes_up:.1f}' r='5' fill='#fff'/>")
    for cx in (-80, 80):
        g.append(f"<ellipse cx='{cx}' cy='22' rx='18' ry='10' fill='#ff9aa2' opacity='0.8'/>")
    if t < 0.9:      # sorpresa al caer
        g.append(f"<ellipse cx='0' cy='42' rx='16' ry='20' fill='#7a1b22' stroke='{INK}' stroke-width='6'/>")
    elif tens > 0.2 and rev < 0.5:   # curiosidad: boca pequeña
        g.append(f"<ellipse cx='0' cy='40' rx='11' ry='12' fill='#7a1b22' stroke='{INK}' stroke-width='6'/>")
    else:
        w = lerp(32, 44, rev)
        g.append(f"<path d='M{-w} 30 Q0 {72 + 10 * rev:.0f} {w} 30 Z' fill='#7a1b22' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("</g>")
    return "".join(g)


def rock(t):
    if t < 2.9: return ""
    x = 840 + 6 * math.sin(t * 2)
    if t < 3.35:
        y = lerp(900, SURF, ((t - 2.9) / 0.45) ** 2)
    else:
        y = lerp(SURF, BOTTOM - 40, ease((t - 3.35) / 1.1))
    rot = lerp(0, 140, seg(t, 2.9, 4.5))
    s = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f})'>",
         f"<path d='M-62 10 C-70 -30 -30 -55 10 -50 C50 -46 70 -15 64 18 C58 48 15 56 -20 50 C-48 45 -58 35 -62 10 Z' "
         f"fill='#8a8f98' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>",
         f"<path d='M-30 -25 C-10 -35 15 -34 30 -25' fill='none' stroke='#c3c8cf' stroke-width='8' stroke-linecap='round'/>",
         f"<circle cx='25' cy='20' r='7' fill='#6b7079'/><circle cx='-25' cy='15' r='5' fill='#6b7079'/></g>"]
    # burbujas que suelta al hundirse
    if 3.35 < t < 5.2:
        for i in range(5):
            k = (t - 3.35 - i * 0.18)
            if k <= 0: continue
            by = lerp(SURF + 60, BOTTOM - 40, ease((3.35 + i * 0.18 - 3.35) / 1.1)) - k * 260
            if by < SURF + 10: continue
            s.append(f"<circle cx='{x + 18 * math.sin(k * 7 + i):.0f}' cy='{by:.0f}' r='{8 + i % 3 * 3}' fill='#d8f3ff' stroke='#2a6fb0' stroke-width='3' opacity='0.85'/>")
    return "".join(s)


def fish(t):
    if t < 1.2 or t > 6.8: return ""
    x = lerp(-120, 1200, (t - 1.2) / 5.8)
    y = 1580 + 25 * math.sin(t * 2.5)
    tail = 14 * math.sin(t * 14)
    blink = 1.0 if (t % 2.2) > 0.12 else 0.15
    return (f"<g transform='translate({x:.1f},{y:.1f})'>"
            f"<path d='M-50 0 L-95 {-30 + tail:.1f} L-90 {30 + tail:.1f} Z' fill='#ff9f1c' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='0' rx='62' ry='38' fill='#ffb627' stroke='{INK}' stroke-width='{LW}'/>"
            f"<path d='M-10 -36 Q10 -62 30 -32' fill='#ff9f1c' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-14 -30 Q-24 0 -14 30' fill='none' stroke='#e07a00' stroke-width='6'/>"
            f"<ellipse cx='30' cy='-8' rx='13' ry='{15 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='34' cy='-8' r='6' fill='{INK}'/>"
            f"<path d='M48 12 Q55 16 60 10' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/></g>")


def splash(t, x, t0, big=1.0):
    k = (t - t0) / 0.8
    if k < 0 or k > 1: return ""
    s = []
    for i in range(9):
        a = math.radians(-160 + i * 17.5)
        d = 190 * big * k
        px = x + math.cos(a) * d; py = SURF - 10 + math.sin(a) * d * 1.3 + 420 * k * k
        s.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{12 * big:.0f}' ry='{18 * big:.0f}' fill='#bfeaff' stroke='{INK}' stroke-width='5' opacity='{1 - k * 0.6:.2f}'/>")
    for j in range(2):
        kk = clamp(k * 1.2 - j * 0.25)
        if kk > 0:
            s.append(f"<ellipse cx='{x}' cy='{SURF + 4}' rx='{60 + 260 * kk * big:.0f}' ry='{12 + 22 * kk:.0f}' fill='none' stroke='#ffffff' stroke-width='7' opacity='{1 - kk:.2f}'/>")
    return "".join(s)


def frame(t):
    rev = seg(t, 6.95, 7.55)
    sky_top = mix("#5fb8ff", "#7fd0ff", rev); sky_low = mix("#bfe8ff", "#e6f7ff", rev)
    w_top = mix("#3aa7d8", "#42d0e8", rev); w_low = mix("#145f9c", "#1f86b8", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{sky_top}'/><stop offset='1' stop-color='{sky_low}'/></linearGradient>"
            f"<linearGradient id='wat' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{w_top}'/><stop offset='1' stop-color='{w_low}'/></linearGradient>"
            "<radialGradient id='halo'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.95'/><stop offset='0.6' stop-color='#fff3a8' stop-opacity='0.55'/>"
            "<stop offset='1' stop-color='#fff3a8' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='sun'><stop offset='0' stop-color='#fff8d0' stop-opacity='0.9'/><stop offset='1' stop-color='#fff8d0' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    ax, ay, _ = apple_pos(t)
    z = 1 + 0.38 * seg(t, 6.95, 7.8) + 0.04 * seg(t, 7.8, 10)
    body = []
    # sol y nubes (arriba, tranquilos)
    body.append("<circle cx='930' cy='560' r='190' fill='url(#sun)'/>")
    body.append(f"<circle cx='930' cy='560' r='70' fill='#fff1a8' stroke='#ffd23f' stroke-width='8'/>")
    for cx, cy, sc, sp in CLOUDS:
        dx = (cx + t * sp) % 1400 - 160
        body.append(f"<g transform='translate({dx:.0f},{cy}) scale({sc})'>"
                    f"<path d='M0 50 Q-10 0 45 5 Q65 -40 120 -15 Q170 -40 195 10 Q245 10 235 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.95'/></g>")
    # colinas lejanas y orillas
    body.append(f"<path d='M0 1170 Q180 1060 380 1140 T760 1120 T1080 1130 L1080 {SURF} L0 {SURF} Z' fill='#7cc96b' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(f"<path d='M0 1215 Q260 1160 520 1205 T1080 1200 L1080 {SURF} L0 {SURF} Z' fill='#5db352' stroke='{INK}' stroke-width='{LW}'/>")
    # rayos de luz en la revelación (detrás de la manzana, sobre el cielo/agua)
    # agua
    wave = " ".join(f"L{x} {SURF + 8 * math.sin(x / 70 + t * 3):.1f}" for x in range(0, 1081, 40))
    body.append(f"<path d='M0 {SURF} {wave} L1080 1920 L0 1920 Z' fill='url(#wat)' stroke='{INK}' stroke-width='{LW}'/>")
    # rayos de luz bajo el agua
    for i, xx in enumerate((150, 420, 700, 960)):
        o = 0.10 + 0.05 * math.sin(t * 1.5 + i)
        body.append(f"<path d='M{xx - 40} {SURF + 10} L{xx + 40} {SURF + 10} L{xx + 140} 1800 L{xx - 20} 1800 Z' fill='#ffffff' opacity='{o:.2f}'/>")
    if rev > 0:
        for i in range(14):
            a = math.radians(i * 360 / 14 + t * 20)
            x2 = ax + math.cos(a) * 700; y2 = ay + math.sin(a) * 700
            a2 = a + math.radians(9)
            x3 = ax + math.cos(a2) * 700; y3 = ay + math.sin(a2) * 700
            body.append(f"<path d='M{ax:.0f} {ay:.0f} L{x2:.0f} {y2:.0f} L{x3:.0f} {y3:.0f} Z' fill='#fff6b8' opacity='{0.28 * rev:.2f}'/>")
    # fondo de arena, piedrecitas y algas
    body.append(f"<path d='M0 {BOTTOM} Q270 {BOTTOM - 30} 540 {BOTTOM} T1080 {BOTTOM - 10} L1080 1920 L0 1920 Z' fill='#f2d38a' stroke='{INK}' stroke-width='{LW}'/>")
    for px, py, pr in SAND:
        body.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{pr:.0f}' ry='{pr * 0.6:.0f}' fill='#c9a25e' stroke='{INK}' stroke-width='5'/>")
    for wx, ph in WEEDS:
        sw = 22 * math.sin(t * 2 + ph)
        body.append(f"<path d='M{wx} {BOTTOM + 5} C{wx - 30 + sw:.0f} {BOTTOM - 80} {wx + 30 + sw:.0f} {BOTTOM - 150} {wx + sw * 1.6:.0f} {BOTTOM - 230}' "
                    f"fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
                    f"<path d='M{wx} {BOTTOM + 5} C{wx - 30 + sw:.0f} {BOTTOM - 80} {wx + 30 + sw:.0f} {BOTTOM - 150} {wx + sw * 1.6:.0f} {BOTTOM - 230}' "
                    f"fill='none' stroke='#3fae5a' stroke-width='14' stroke-linecap='round'/>")
    # juncos en las orillas
    for rx, ph in ((40, 0), (75, 1.1), (1010, 0.5), (1048, 1.8)):
        sw = 10 * math.sin(t * 1.8 + ph)
        body.append(f"<path d='M{rx} {SURF + 60} Q{rx + sw / 2:.0f} {SURF - 60} {rx + sw:.0f} {SURF - 170}' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                    f"<path d='M{rx} {SURF + 60} Q{rx + sw / 2:.0f} {SURF - 60} {rx + sw:.0f} {SURF - 170}' fill='none' stroke='#6fbf4a' stroke-width='7' stroke-linecap='round'/>"
                    f"<rect x='{rx + sw - 11:.0f}' y='{SURF - 215}' width='22' height='60' rx='11' fill='#8a5a2b' stroke='{INK}' stroke-width='5'/>")
    body.append(fish(t))
    body.append(rock(t))
    # burbujas de la manzana al hundirse
    if 0.6 < t < 2.4:
        for i in range(6):
            k = t - 0.6 - i * 0.12
            if k <= 0: continue
            by = SURF + 220 - k * 300
            if by < SURF + 15: continue
            body.append(f"<circle cx='{540 + 70 * math.sin(i * 2.1) + 10 * math.sin(k * 8):.0f}' cy='{by:.0f}' r='{9 + i % 3 * 4}' fill='#d8f3ff' stroke='#2a6fb0' stroke-width='3'/>")
    body.append(apple(t))
    # agua por encima de la parte sumergida (tinte translúcido)
    body.append(f"<path d='M0 {SURF} {wave} L1080 1920 L0 1920 Z' fill='#5ec8ff' opacity='{0.28 - 0.12 * rev:.2f}'/>")
    body.append(f"<path d='M0 {SURF} {wave}' fill='none' stroke='#ffffff' stroke-width='6' opacity='0.8'/>")
    # anillos suaves alrededor de la manzana flotando
    if t > 2.0:
        for j in range(2):
            k = ((t * 0.6 + j * 0.5) % 1)
            body.append(f"<ellipse cx='540' cy='{SURF + 6}' rx='{150 + 200 * k:.0f}' ry='{14 + 16 * k:.0f}' fill='none' stroke='#ffffff' stroke-width='5' opacity='{0.7 * (1 - k):.2f}'/>")
    # burbujas de aire subiendo de la manzana en la revelación (tras salir del agua no: suben hacia la superficie)
    if t > 7.2:
        for bx, ph, br in RISE:
            k = ((t - 7.2) * 0.9 + ph) % 1.2
            by = ay + 260 - k * 300
            if by < SURF + 30: continue
            body.append(f"<circle cx='{ax + bx * 1.6 + 8 * math.sin(t * 5 + ph * 4):.0f}' cy='{by:.0f}' r='{br:.0f}' fill='#e6f9ff' stroke='#2a6fb0' stroke-width='3'/>")
    body.append(splash(t, 540, 0.5, 1.0))
    body.append(splash(t, 840, 3.3, 0.6))
    # destellos en la revelación
    if rev > 0:
        for i in range(8):
            a = i * math.pi / 4 + t * 0.8
            d = 230 + 20 * math.sin(t * 6 + i)
            sx = ax + math.cos(a) * d; sy = ay + math.sin(a) * d * 0.9
            sc = rev * (0.7 + 0.3 * math.sin(t * 8 + i))
            body.append(f"<path d='M{sx:.0f} {sy - 26 * sc:.0f} L{sx + 7 * sc:.0f} {sy - 7 * sc:.0f} L{sx + 26 * sc:.0f} {sy:.0f} L{sx + 7 * sc:.0f} {sy + 7 * sc:.0f} "
                        f"L{sx:.0f} {sy + 26 * sc:.0f} L{sx - 7 * sc:.0f} {sy + 7 * sc:.0f} L{sx - 26 * sc:.0f} {sy:.0f} L{sx - 7 * sc:.0f} {sy - 7 * sc:.0f} Z' "
                        f"fill='#fff59d' stroke='{INK}' stroke-width='3'/>")
    s.append(zoom(540, lerp(1330, ay, seg(t, 6.95, 7.8)), z, "".join(body)))
    s.append("</svg>")
    return "".join(s)
