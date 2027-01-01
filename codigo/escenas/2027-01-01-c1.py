"""2027-01-01-c1 · Récords: la zanahoria más larga del mundo (6,245 m, Joe Atherton, Guinness 2016).
Un conejo original llega dando saltos a un huerto y tira de las hojas de una zanahoria; sale una
zanahoria de tamaño normal... pero no para de salir: el conejo camina hacia atrás y la cámara se aleja.
En la REVELACION la punta sale por fin del agujero (tierra que salta, brillo dorado, zoom).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso

DUR = 10.0
REVELACION = 7.1    # la punta de la zanahoria sale del agujero
MUSICA = 4

G = 1500            # línea del suelo (mundo y pantalla)
HX = 300            # agujero de la zanahoria (x del mundo)
SC = 0.9            # escala del conejo
X_END = 1750        # posición final del conejo

rng = np.random.default_rng(101)
CLOUDS = [(180, 1040, 1.0, 9), (760, 1130, 0.8, 13), (1150, 990, 0.9, 11)]
SPARK = [(rng.uniform(0, 1), rng.uniform(-260, -40), rng.uniform(0, 6.28), rng.uniform(10, 22)) for _ in range(40)]
DIRT = [(rng.uniform(-1, 1), rng.uniform(0.6, 1.0), rng.uniform(7, 15)) for _ in range(22)]
TUFTS = [(x, rng.uniform(0, 6.28)) for x in range(-900, 4200, 110)]


# ---------------- tiempos ----------------
def rabbit_x(t):
    hop = lerp(870, 430, seg(t, 0, 1.8))
    a = lerp(0, 220, seg(t, 2.4, 4.3))
    b = lerp(0, X_END - 650, ease(seg(t, 4.6, 7.1) ** 1.15))
    return hop + a + b


def lean(t):
    return lerp(0, 14, seg(t, 2.3, 3.0)) * (1 - seg(t, 7.1, 7.5)) + 3 * math.sin(t * 7) * (seg(t, 2.6, 3.0) - seg(t, 6.9, 7.1))


def camera(t):
    """(Cx, z): la cámara sigue al conejo mientras se aleja (zoom hacia fuera)."""
    p = ease(seg(t, 4.6, 7.1) ** 1.15)
    z = lerp(1.0, 0.6, p)
    xr = rabbit_x(t)
    sx = lerp(700, 968, p)
    cx = xr - (sx - 540) / z if p > 0 else 490
    # pequeño golpe de zoom en la revelación
    z *= 1 + 0.06 * math.sin(math.pi * clamp((t - 7.1) / 0.7)) if t > 7.1 else 1
    return cx, z


def paws(t):
    """Posición (mundo) de las patas delanteras del conejo."""
    xr = rabbit_x(t); a = math.radians(lean(t)); jump = rabbit_jump(t)
    px, py = -115 * SC, -190 * SC
    return xr + px * math.cos(a) - py * math.sin(a), G - jump + px * math.sin(a) + py * math.cos(a)


def rabbit_jump(t):
    if t < 1.8:
        return abs(math.sin(t * math.pi / 0.45)) * 70 * (1 - seg(t, 1.5, 1.8))
    return 60 * abs(math.sin(math.pi * clamp((t - 7.2) / 0.55))) if 7.2 < t < 7.75 else 0


def crown(t):
    hold = seg(t, 2.0, 2.4)
    px, py = paws(t)
    return lerp(HX, px - 12, hold), lerp(G - 8, py + 105, hold)


# ---------------- dibujo ----------------
def carrot(t):
    cx, cy = crown(t)
    out = t >= 7.1                       # la punta ya salió
    hy = G - 14 if out else G + 4
    x0 = HX + (25 if out else 0)
    span = max(cx - x0, 1)
    n = max(8, int(span / 12))
    pts = []
    for i in range(n + 1):
        x = lerp(x0, cx, i / n)
        f = (x - x0) / span
        yl = lerp(hy, cy, f)
        ground = G - 14 + 5 * math.sin(x / 70)
        k = ease(clamp((x - (cx - 230)) / 230))
        ys = lerp(ground, cy, k)
        ys = lerp(hy, ys, ease(clamp((x - x0) / 50)))
        pts.append((x, max(yl, ys)))
    pts.reverse()                        # desde la corona hacia la punta
    # longitud desde la corona y grosor
    u = [0.0]
    for i in range(1, len(pts)):
        u.append(u[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))

    def wid(s):
        if s < 20: return lerp(44, 62, s / 20)
        if s < 90: return 62
        if s < 300: return lerp(62, 30, (s - 90) / 210)
        return lerp(30, 15, clamp((s - 300) / 1200))
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(len(pts) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        w = wid(u[i]) / 2
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
    poly = L + R[::-1]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in poly) + " Z"
    g = [f"<path d='{d}' fill='{mix('#ff8a2a', '#ffa640', seg(t, 7.1, 7.6))}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"]
    # brillo a lo largo
    hl = " L".join(f"{x + (L[i][0] - x) * 0.45:.1f} {y + (L[i][1] - y) * 0.45:.1f}" for i, (x, y) in enumerate(pts) if u[i] < 330)
    if hl:
        g.append(f"<path d='M{hl}' fill='none' stroke='#ffc27a' stroke-width='8' stroke-linecap='round' opacity='0.8'/>")
    # estrías
    for i, (x, y) in enumerate(pts):
        if i % 4 == 2 and u[i] < u[-1] - 10:
            w = wid(u[i]) * 0.32
            ex, ey = (L[i][0] - x), (L[i][1] - y)
            ln = math.hypot(ex, ey) or 1
            g.append(f"<line x1='{x + ex / ln * w:.1f}' y1='{y + ey / ln * w:.1f}' x2='{x - ex / ln * w * 0.2:.1f}' y2='{y - ey / ln * w * 0.2:.1f}' stroke='#d2561c' stroke-width='5' stroke-linecap='round'/>")
    # punta redondeada cuando ya salió
    return "".join(g)


def leaves(t):
    cx, cy = crown(t)
    hold = seg(t, 2.0, 2.4)
    g = []
    for i, ang in enumerate((-118, -100, -82, -64)):
        sway = 6 * math.sin(t * 3 + i) * (1 - hold)
        a = math.radians(lerp(ang, -95 + (ang + 91) * 0.35, hold) + sway)
        ln = 160 + 14 * (i % 2)
        tx, ty = cx + ln * math.cos(a), cy + ln * math.sin(a)
        mx, my = cx + ln * 0.55 * math.cos(a) + 10 * math.sin(a), cy + ln * 0.55 * math.sin(a)
        path = f"M{cx:.1f} {cy:.1f} Q{mx:.1f} {my:.1f} {tx:.1f} {ty:.1f}"
        g.append(f"<path d='{path}' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>")
        g.append(f"<path d='{path}' fill='none' stroke='#3fae3a' stroke-width='9' stroke-linecap='round'/>")
        for k in (0.5, 0.72, 0.95):
            lx, ly = cx + ln * k * math.cos(a), cy + ln * k * math.sin(a)
            rot = math.degrees(a) + 90
            for sgn in (-1, 1):
                g.append(f"<ellipse cx='{lx + sgn * 16 * math.cos(a + 1.57):.1f}' cy='{ly + sgn * 16 * math.sin(a + 1.57):.1f}' rx='10' ry='20' "
                         f"transform='rotate({rot + sgn * 35:.1f} {lx + sgn * 16 * math.cos(a + 1.57):.1f} {ly + sgn * 16 * math.sin(a + 1.57):.1f})' "
                         f"fill='#56c84a' stroke='{INK}' stroke-width='5'/>")
    return "".join(g)


def rabbit(t):
    """Conejo original de perfil mirando a la izquierda: orejas largas, cola de algodón, ojos grandes."""
    xr = rabbit_x(t); jy = rabbit_jump(t); ln = lean(t)
    moving = (0.2 < t < 1.8) or (2.5 < t < 4.3) or (4.7 < t < 7.0)
    step = math.sin(t * 16) if moving else 0
    bob = 5 * abs(step)
    surpr = seg(t, 4.9, 5.4) * (1 - seg(t, 7.1, 7.3))
    happy = seg(t, 7.15, 7.4)
    blink = 0.12 if ((t + 1.0) % 2.9) < 0.12 or (1.3 < t % 4.1 < 1.42) else 1.0
    fur, fur2, belly, pink = "#d8bc98", "#c4a47c", "#fbf1e2", "#ff9fb4"
    o = [f"<g transform='translate({xr:.1f},{G:.1f})'>",
         f"<ellipse cx='0' cy='6' rx='{130 * SC:.0f}' ry='18' fill='#000' opacity='0.18'/>",
         f"<g transform='translate(0,{-jy - bob:.1f}) scale({SC}) rotate({ln:.2f})'>"]
    # orejas (detrás)
    ear = 6 * math.sin(t * 5) + 10 * surpr
    for ex, rot, col in ((10, 22 - ear * 0.5, fur2), (-40, -8 - ear, fur)):
        o.append(f"<g transform='translate({ex},-360) rotate({rot:.1f})'>"
                 f"<ellipse cx='0' cy='-95' rx='34' ry='105' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<ellipse cx='0' cy='-88' rx='16' ry='80' fill='{pink}'/></g>")
    # cola
    o.append(f"<circle cx='92' cy='-120' r='38' fill='#fffaf2' stroke='{INK}' stroke-width='{LW}'/>")
    # pata trasera (dos, alternando)
    for k, sgn in ((0, 1), (1, -1)):
        fx = 20 + 18 * step * sgn
        col = fur2 if k == 0 else fur
        o.append(f"<ellipse cx='{fx - 40:.1f}' cy='-16' rx='72' ry='24' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    # cuerpo
    o.append(f"<ellipse cx='20' cy='-140' rx='100' ry='122' fill='{fur}' stroke='{INK}' stroke-width='{LW}'/>")
    o.append(f"<ellipse cx='-22' cy='-128' rx='56' ry='84' fill='{belly}'/>")
    o.append(f"<ellipse cx='40' cy='-70' rx='62' ry='52' fill='{fur2}' stroke='{INK}' stroke-width='6'/>")   # muslo
    # cabeza
    o.append(f"<circle cx='-34' cy='-300' r='90' fill='{fur}' stroke='{INK}' stroke-width='{LW}'/>")
    o.append(f"<ellipse cx='-84' cy='-262' rx='40' ry='30' fill='{belly}'/>")
    o.append(f"<ellipse cx='-28' cy='-262' rx='20' ry='13' fill='#ffb3c1' opacity='0.8'/>")
    # ojos
    for ex, ey, r in ((-78, -318, 25), (-18, -322, 27)):
        if happy > 0.5:
            o.append(f"<path d='M{ex - r + 4} {ey + 4} Q{ex} {ey - r - 2} {ex + r - 4} {ey + 4}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
        else:
            rr = r * (1 + 0.15 * surpr)
            o.append(f"<g transform='translate({ex},{ey}) scale(1,{blink})'>"
                     f"<ellipse rx='{rr:.1f}' ry='{rr * 1.12:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                     f"<circle cx='-7' cy='3' r='{rr * 0.62:.1f}' fill='#2a1a14'/>"
                     f"<circle cx='-12' cy='-6' r='{rr * 0.25:.1f}' fill='#fff'/></g>")
    # cejas de sorpresa
    if surpr > 0.05:
        for ex in (-78, -18):
            o.append(f"<path d='M{ex - 18} {-358 - 12 * surpr:.1f} Q{ex} {-372 - 14 * surpr:.1f} {ex + 18} {-358 - 12 * surpr:.1f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' opacity='{surpr:.2f}'/>")
    # nariz, boca, dientes, bigotes
    o.append(f"<ellipse cx='-118' cy='-284' rx='14' ry='10' fill='{pink}' stroke='{INK}' stroke-width='5'/>")
    if surpr > 0.5:
        o.append(f"<ellipse cx='-104' cy='-246' rx='12' ry='15' fill='#7a2b2b' stroke='{INK}' stroke-width='5'/>")
    else:
        o.append(f"<rect x='-112' y='-262' width='20' height='22' rx='4' fill='#fff' stroke='{INK}' stroke-width='4'/>")
        o.append(f"<path d='M-126 -266 Q-114 -254 -102 -266 Q-90 -254 -80 -266' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    for wy, wr in ((-286, -8), (-276, 6)):
        o.append(f"<path d='M-110 {wy} L-178 {wy + wr}' stroke='{INK}' stroke-width='3'/>")
    # brazos hacia la zanahoria
    o.append(f"<path d='M-10 -212 Q-60 -200 -112 -190' fill='none' stroke='{INK}' stroke-width='46' stroke-linecap='round'/>")
    o.append(f"<path d='M-10 -212 Q-60 -200 -112 -190' fill='none' stroke='{fur}' stroke-width='32' stroke-linecap='round'/>")
    o.append(f"<circle cx='-116' cy='-190' r='24' fill='{belly}' stroke='{INK}' stroke-width='6'/>")
    o.append("</g></g>")
    return "".join(o)


def world(t):
    s = []
    # valla de madera (referencia de tamaño)
    for x in range(-900, 4300, 150):
        s.append(f"<rect x='{x}' y='{G - 200}' width='34' height='210' rx='6' fill='#c98b52' stroke='{INK}' stroke-width='7'/>"
                 f"<path d='M{x} {G - 200} L{x + 17} {G - 225} L{x + 34} {G - 200} Z' fill='#c98b52' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append(f"<rect x='-900' y='{G - 165}' width='5200' height='22' fill='#b77a44' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='-900' y='{G - 90}' width='5200' height='22' fill='#b77a44' stroke='{INK}' stroke-width='6'/>")
    # suelo: hierba y tierra
    s.append(f"<rect x='-900' y='{G - 20}' width='5200' height='70' fill='#5fbf45' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-900' y='{G + 50}' width='5200' height='5000' fill='#8a5a3a' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(-880, 4300, 90):
        s.append(f"<ellipse cx='{x + 30 * math.sin(x):.0f}' cy='{G + 140 + 60 * math.sin(x * 1.7):.0f}' rx='16' ry='8' fill='#6e452c'/>")
    # surcos del huerto con otras zanahorias (a la izquierda)
    for x in (-420, -250, -80, 90):
        s.append(f"<ellipse cx='{x}' cy='{G + 2}' rx='34' ry='12' fill='#6e452c' stroke='{INK}' stroke-width='5'/>")
        for i, ang in enumerate((-115, -90, -65)):
            a = math.radians(ang + 7 * math.sin(t * 2.6 + x + i))
            s.append(f"<line x1='{x}' y1='{G - 4}' x2='{x + 80 * math.cos(a):.0f}' y2='{G - 4 + 80 * math.sin(a):.0f}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                     f"<line x1='{x}' y1='{G - 4}' x2='{x + 80 * math.cos(a):.0f}' y2='{G - 4 + 80 * math.sin(a):.0f}' stroke='#3fae3a' stroke-width='6' stroke-linecap='round'/>")
        s.append(f"<path d='M{x - 22} {G + 2} Q{x} {G - 16} {x + 22} {G + 2} Z' fill='#ff8a2a' stroke='{INK}' stroke-width='5'/>")
    # matas de hierba
    for x, ph in TUFTS:
        sw = 5 * math.sin(t * 3 + ph)
        s.append(f"<path d='M{x - 14} {G - 16} L{x - 8 + sw:.1f} {G - 46} L{x} {G - 18} L{x + 8 + sw:.1f} {G - 52} L{x + 14} {G - 16} Z' fill='#4aa838' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # agujero
    s.append(f"<ellipse cx='{HX}' cy='{G + 4}' rx='46' ry='15' fill='#3e2616' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M{HX - 70} {G + 8} Q{HX - 50} {G - 24} {HX - 30} {G + 2} Z M{HX + 30} {G + 2} Q{HX + 52} {G - 22} {HX + 74} {G + 8} Z' fill='#9a6640' stroke='{INK}' stroke-width='5'/>")
    # tierra que salta al tirar
    pull = seg(t, 2.0, 2.3) - seg(t, 6.9, 7.1)
    for i, (dx, sp, r) in enumerate(DIRT):
        ph = (t * 1.6 + i / len(DIRT)) % 1.0
        burst = clamp((t - 7.1) / 0.7)
        if pull > 0.05 and i % 2 == 0:
            x = HX + dx * 70 * ph; y = G - 120 * sp * ph + 160 * ph * ph
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * 0.8:.0f}' fill='#7a4a2a' stroke='{INK}' stroke-width='3' opacity='{pull * (1 - ph):.2f}'/>")
        if 0 < burst < 1:
            x = HX + dx * 260 * burst; y = G - 330 * sp * burst + 420 * burst * burst
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r * 1.5:.0f}' fill='#7a4a2a' stroke='{INK}' stroke-width='4' opacity='{1 - burst:.2f}'/>")
    # brillo dorado detrás de la zanahoria en la revelación
    rv = seg(t, 7.1, 7.9)
    if rv > 0:
        cxr = (HX + rabbit_x(t)) / 2
        rays = []
        for k in range(16):
            a0 = math.radians(k * 22.5 + t * 12); a1 = a0 + math.radians(9)
            R = lerp(200, 950, rv)
            rays.append(f"M{cxr:.0f} {G - 80} L{cxr + R * math.cos(a0):.0f} {G - 80 + R * math.sin(a0):.0f} L{cxr + R * math.cos(a1):.0f} {G - 80 + R * math.sin(a1):.0f} Z")
        s.append(f"<path d='{' '.join(rays)}' fill='#fff3b0' opacity='{0.38 * rv:.2f}'/>")
        s.append(f"<ellipse cx='{cxr:.0f}' cy='{G - 60}' rx='{lerp(300, 1100, rv):.0f}' ry='{lerp(150, 460, rv):.0f}' fill='url(#gold)'/>")
    s.append(carrot(t))
    s.append(leaves(t))
    s.append(rabbit(t))
    # destellos a lo largo de la zanahoria
    if rv > 0:
        xr = rabbit_x(t)
        for fx, fy, ph, r in SPARK:
            a = rv * (0.5 + 0.5 * math.sin(t * 7 + ph))
            x = lerp(HX + 40, xr - 140, fx); y = G + fy * 1.6
            rr = r * 2.6 * a
            s.append(f"<path d='M{x:.0f} {y - rr:.0f} L{x + rr * 0.3:.0f} {y - rr * 0.3:.0f} L{x + rr:.0f} {y:.0f} L{x + rr * 0.3:.0f} {y + rr * 0.3:.0f} "
                     f"L{x:.0f} {y + rr:.0f} L{x - rr * 0.3:.0f} {y + rr * 0.3:.0f} L{x - rr:.0f} {y:.0f} L{x - rr * 0.3:.0f} {y - rr * 0.3:.0f} Z' fill='#fff6b0' opacity='{a:.2f}'/>")
    return "".join(s)


def frame(t):
    rv = seg(t, 7.1, 7.9)
    top = mix("#6cc4ff", "#8fd6ff", rv); low = mix("#cdeeff", "#fff4d2", rv)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         "<radialGradient id='gold'><stop offset='0' stop-color='#fff3a8' stop-opacity='0.95'/><stop offset='0.5' stop-color='#ffd25a' stop-opacity='0.55'/>"
         "<stop offset='1' stop-color='#ffb030' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='sun'><stop offset='0' stop-color='#fffbe0'/><stop offset='1' stop-color='#fff2a0' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol suave y nubes (pantalla)
    s.append(f"<circle cx='890' cy='1180' r='{170 + 8 * pulso(t, 2.2):.0f}' fill='url(#sun)'/>")
    s.append(f"<circle cx='890' cy='1180' r='70' fill='#fff3b0' stroke='#ffc94a' stroke-width='8'/>")
    for cx, cy, sc, sp in CLOUDS:
        x = (cx + t * sp) % 1500 - 200
        s.append(f"<g transform='translate({x:.0f},{cy}) scale({sc})'><path d='M0 50 Q10 0 60 14 Q90 -30 150 4 Q210 -10 225 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # colinas lejanas (pantalla, con un poco de paralaje)
    cxm, z = camera(t)
    px = -(cxm - 490) * 0.08
    s.append(f"<path d='M{-300 + px:.0f} 1500 Q{100 + px:.0f} 1270 {460 + px:.0f} 1400 T{1200 + px:.0f} 1350 T{1900 + px:.0f} 1420 L{1900 + px:.0f} 1600 L{-300 + px:.0f} 1600 Z' fill='#9fd86f' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M{-300 + px * 1.6:.0f} 1500 Q{300 + px * 1.6:.0f} 1360 {700 + px * 1.6:.0f} 1450 T{1700 + px * 1.6:.0f} 1440 L{1700 + px * 1.6:.0f} 1600 L{-300 + px * 1.6:.0f} 1600 Z' fill='#84c95a' stroke='{INK}' stroke-width='7'/>")
    # mundo con cámara: la línea del suelo queda siempre en y = G
    s.append(f"<g transform='translate(540,{G}) scale({z:.4f}) translate({-cxm:.1f},{-G})'>")
    s.append(world(t))
    s.append("</g></svg>")
    return "".join(s)
