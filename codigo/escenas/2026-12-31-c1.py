"""Short 2026-12-31-c1 · Animales: la lagartija suelta la cola para escapar (autotomía).

Una lagartija verde (personaje original) llega corriendo a una roca plana de un prado soleado y
toma el sol (flexiones, lengua, parpadeo). Una garza (original) entra por la derecha y la atrapa
por la punta de la cola; tira y tira. En la REVELACION la cola se suelta por un punto débil:
fogonazo, rayos, zoom; la lagartija huye y la cola sigue retorciéndose en el pico de la garza,
que se queda pasmada. Al final la lagartija asoma a salvo en una roca lejana con una cola nueva
que empieza a crecer.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.0    # la cola se suelta
MUSICA = 6

rng = np.random.default_rng(1231)
GRASS = [(rng.uniform(0, W), rng.uniform(1640, 1910), rng.uniform(0.7, 1.3), rng.uniform(0, 6.28)) for _ in range(30)]
FLOWERS = [(60, 1700, "#ff6fa3"), (230, 1880, "#ffd23f"), (1010, 1880, "#ffffff"), (640, 1890, "#ff6fa3"),
           (430, 1760, "#ffffff"), (990, 1700, "#ffd23f")]
PEBBLES = [(150, 1800, 18), (520, 1850, 14), (760, 1800, 20), (330, 1690, 12), (930, 1870, 16)]

LZ = "#58c36a"      # verde lagartija
LZ_D = "#2f8f4a"    # manchas
LZ_B = "#e9f28a"    # vientre
TAIL_NEW = "#9be3a6"

GROUND = 1600       # suelo donde apoya la garza


def tubo(pts, ws, fill, sw=LW):
    """Tubo de grosor variable a lo largo de una línea (contorno grueso)."""
    izq, der = [], []
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[max(0, i - 1)]; x1, y1 = pts[min(n - 1, i + 1)]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = ws[i] / 2
        izq.append((pts[i][0] + nx * w, pts[i][1] + ny * w))
        der.append((pts[i][0] - nx * w, pts[i][1] - ny * w))
    poly = izq + der[::-1]
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in poly) + " Z"
    return f"<path d='{d}' fill='{fill}' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'/>"


def bez(p0, p1, p2, n):
    out = []
    for i in range(n + 1):
        u = i / n
        out.append(((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0],
                    (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]))
    return out


def tail_full_pts(t, x, y, tip):
    """Puntos de la cola entera (de la cadera a la punta)."""
    hip = (x + 135, y + 4)
    if tip is None:
        sway = 22 * math.sin(t * 3.1)
        tip = (x + 380, y + 20 + sway)
        ctrl = (x + 280, y + 60)
    else:
        ctrl = ((hip[0] + tip[0]) / 2, max(hip[1], tip[1]) + 14)
    return bez(hip, ctrl, tip, 16)


def tail_w(v):
    return lerp(58, 7, v ** 0.85)


def lizard(t, x, y, sc=1.0, tip=None, mode="full", stub=0.24, bud=0.0, run=0.0, pushup=0.0, tongue=0.0,
           strain=0.0):
    """Lagartija vista de lado, mirando a la izquierda. (x, y) = centro del cuerpo."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({sc:.3f}) translate({-x:.1f},{-y:.1f})'>"]
    by = y - pushup
    # sombra
    g.append(f"<ellipse cx='{x + 40:.1f}' cy='{y + 62:.1f}' rx='230' ry='16' fill='#000' opacity='0.18'/>")
    # patas (lejanas, más oscuras, detrás del cuerpo)
    def pata(px, fase, col, lejos):
        a = run * 38 * math.sin(t * 22 + fase) + strain * 18 * math.sin(t * 30 + fase)
        r = math.radians(a)
        kx, ky = px + 30 * math.sin(r) - 8, by + 34
        fx, fy = px + 58 * math.sin(r) - 22, y + 58 - (12 if (run > 0 and math.sin(t * 22 + fase) > 0.3) else 0)
        s = [f"<path d='M {px:.1f} {by + 10:.1f} Q {kx - 20:.1f} {ky:.1f} {fx:.1f} {fy:.1f}' fill='none' stroke='{INK}' "
             f"stroke-width='30' stroke-linecap='round'/>",
             f"<path d='M {px:.1f} {by + 10:.1f} Q {kx - 20:.1f} {ky:.1f} {fx:.1f} {fy:.1f}' fill='none' stroke='{col}' "
             f"stroke-width='16' stroke-linecap='round'/>"]
        for dx in (-26, -12, 4):
            s.append(f"<line x1='{fx:.1f}' y1='{fy:.1f}' x2='{fx + dx:.1f}' y2='{fy + 6:.1f}' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>")
            s.append(f"<line x1='{fx:.1f}' y1='{fy:.1f}' x2='{fx + dx:.1f}' y2='{fy + 6:.1f}' stroke='{col}' stroke-width='6' stroke-linecap='round'/>")
        return "".join(s)
    g.append(pata(x - 60, 1.6, LZ_D, True))
    g.append(pata(x + 120, 4.7, LZ_D, True))
    # cola
    if mode == "full":
        tp = tail_full_pts(t, x, by, tip)
        g.append(tubo(tp, [tail_w(i / (len(tp) - 1)) for i in range(len(tp))], LZ))
    else:
        tp = tail_full_pts(t, x, by, None)
        k = int(round(stub * (len(tp) - 1)))
        base = tp[:k + 1]
        if bud > 0:
            # cola nueva: sigue la línea de la cola original, más clara
            n_extra = max(1, int(bud * (len(tp) - 1 - k)))
            nueva = tp[k:k + n_extra + 1]
            wsn = [lerp(tail_w(stub), 8, i / max(1, len(nueva) - 1)) for i in range(len(nueva))]
            g.append(tubo(nueva, wsn, TAIL_NEW))
        g.append(tubo(base, [tail_w(i / (len(tp) - 1)) for i in range(len(base))], LZ))
        if bud <= 0:
            ex, ey = base[-1]
            g.append(f"<ellipse cx='{ex:.1f}' cy='{ey:.1f}' rx='10' ry='{tail_w(stub) / 2 - 3:.1f}' fill='#f3a39a' stroke='{INK}' stroke-width='5'/>")
    # cuerpo + cabeza (un solo tubo)
    body = [(x - 200, by + 6), (x - 175, by - 2), (x - 140, by - 10), (x - 100, by - 8), (x - 70, by - 2),
            (x - 20, by - 4), (x + 40, by - 4), (x + 100, by), (x + 140, by + 4)]
    ws = [16, 46, 70, 66, 56, 84, 92, 78, 60]
    g.append(tubo(body, ws, LZ))
    # vientre
    g.append(f"<path d='M {x - 60:.1f} {by + 30:.1f} Q {x + 20:.1f} {by + 52:.1f} {x + 110:.1f} {by + 32:.1f}' fill='none' "
             f"stroke='{LZ_B}' stroke-width='12' stroke-linecap='round'/>")
    # manchas
    for sx, sy, sr in ((-30, -22, 11), (10, -30, 9), (50, -24, 12), (90, -18, 9), (-110, -26, 7)):
        g.append(f"<circle cx='{x + sx:.1f}' cy='{by + sy:.1f}' r='{sr}' fill='{LZ_D}'/>")
    # patas cercanas
    g.append(pata(x - 40, 0.0, LZ, False))
    g.append(pata(x + 140, 3.1, LZ, False))
    # boca y nariz
    g.append(f"<path d='M {x - 196:.1f} {by + 10:.1f} Q {x - 160:.1f} {by + 18:.1f} {x - 120:.1f} {by + 12:.1f}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<circle cx='{x - 182:.1f}' cy='{by - 4:.1f}' r='4' fill='{INK}'/>")
    # lengua bífida
    if tongue > 0:
        L = 70 * tongue
        tx = x - 198 - L
        g.append(f"<path d='M {x - 196:.1f} {by + 10:.1f} L {tx:.1f} {by + 12:.1f} M {tx:.1f} {by + 12:.1f} l -16 -10 M {tx:.1f} {by + 12:.1f} l -16 10' "
                 f"fill='none' stroke='#e2365b' stroke-width='6' stroke-linecap='round'/>")
    # ojo
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    wide = 1 + 0.35 * strain
    ex, ey = x - 132, by - 20
    g.append(f"<circle cx='{ex:.1f}' cy='{ey:.1f}' r='{20 * wide:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<g transform='translate({ex - 4:.1f},{ey:.1f}) scale(1,{blink})'><circle r='{11 * wide:.1f}' fill='#1d1d1d'/>"
             f"<circle cx='-4' cy='-4' r='4' fill='#fff'/></g>")
    if strain > 0.05:
        # ceja de esfuerzo y gotas de sudor
        g.append(f"<path d='M {ex - 20:.1f} {ey - 30:.1f} L {ex + 18:.1f} {ey - 22:.1f}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
        for i in range(2):
            ph = (t * 1.6 + i * 0.5) % 1
            dx, dy = ex + 30 + i * 22, ey - 40 + ph * 50
            g.append(f"<path d='M {dx:.1f} {dy - 14:.1f} Q {dx + 9:.1f} {dy:.1f} {dx:.1f} {dy + 6:.1f} Q {dx - 9:.1f} {dy:.1f} {dx:.1f} {dy - 14:.1f} Z' "
                     f"fill='#8fd8ff' stroke='{INK}' stroke-width='3' opacity='{strain * (1 - ph):.2f}'/>")
    g.append("</g>")
    return "".join(g)


def heron(t, bx, head, beak_open, wide, blink_t=0.0):
    """Garza original vista de lado, mirando a la izquierda. bx = x de las patas; head = (x, y) cabeza."""
    g = []
    body = (bx + 40, GROUND - 230)
    g.append(f"<ellipse cx='{bx + 20:.1f}' cy='{GROUND + 8:.1f}' rx='110' ry='14' fill='#000' opacity='0.18'/>")
    # patas
    for dx in (-18, 22):
        g.append(f"<path d='M {body[0] + dx:.1f} {body[1] + 50:.1f} L {bx + dx + 6:.1f} {GROUND - 110:.1f} L {bx + dx:.1f} {GROUND:.1f}' fill='none' "
                 f"stroke='{INK}' stroke-width='20' stroke-linejoin='round' stroke-linecap='round'/>")
        g.append(f"<path d='M {body[0] + dx:.1f} {body[1] + 50:.1f} L {bx + dx + 6:.1f} {GROUND - 110:.1f} L {bx + dx:.1f} {GROUND:.1f}' fill='none' "
                 f"stroke='#f2b33d' stroke-width='9' stroke-linejoin='round' stroke-linecap='round'/>")
        for tx in (-34, -10, 18):
            g.append(f"<line x1='{bx + dx:.1f}' y1='{GROUND:.1f}' x2='{bx + dx + tx:.1f}' y2='{GROUND + 4:.1f}' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
            g.append(f"<line x1='{bx + dx:.1f}' y1='{GROUND:.1f}' x2='{bx + dx + tx:.1f}' y2='{GROUND + 4:.1f}' stroke='#f2b33d' stroke-width='5' stroke-linecap='round'/>")
    # cola de plumas
    g.append(f"<path d='M {body[0] + 100:.1f} {body[1] - 10:.1f} L {body[0] + 175:.1f} {body[1] + 30:.1f} L {body[0] + 110:.1f} {body[1] + 40:.1f} Z' "
             f"fill='#7f93b0' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cuerpo y ala
    g.append(f"<ellipse cx='{body[0]:.1f}' cy='{body[1]:.1f}' rx='125' ry='70' transform='rotate(-14 {body[0]:.1f} {body[1]:.1f})' "
             f"fill='#9fb2cc' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M {body[0] - 60:.1f} {body[1] - 30:.1f} Q {body[0] + 40:.1f} {body[1] - 70:.1f} {body[0] + 130:.1f} {body[1] + 10:.1f} "
             f"Q {body[0] + 40:.1f} {body[1] + 40:.1f} {body[0] - 60:.1f} {body[1] - 30:.1f} Z' fill='#6f84a3' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cuello (curva S hasta la cabeza)
    hx, hy = head
    nb = (body[0] - 95, body[1] - 20)
    c1 = (nb[0] - 10, (nb[1] + hy) / 2 - 40)
    c2 = (hx + 60, (nb[1] + hy) / 2 + 30)
    dpath = f"M {nb[0]:.1f} {nb[1]:.1f} C {c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {hx + 10:.1f} {hy:.1f}"
    g.append(f"<path d='{dpath}' fill='none' stroke='{INK}' stroke-width='46' stroke-linecap='round'/>")
    g.append(f"<path d='{dpath}' fill='none' stroke='#dfe7f2' stroke-width='28' stroke-linecap='round'/>")
    # cabeza
    g.append(f"<g transform='translate({hx:.1f},{hy:.1f})'>")
    # penacho
    sway = 6 * math.sin(t * 4)
    g.append(f"<path d='M 20 -24 Q 70 {-50 + sway:.1f} 110 {-40 + sway:.1f}' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    # pico (abre la mandíbula inferior)
    op = 14 * beak_open
    g.append(f"<path d='M -24 4 L -150 {18 + op:.1f} L -20 22 Z' fill='#e8892f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M -24 -12 L -154 14 L -24 8 Z' fill='#ffa53f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<circle r='40' fill='#eef3fa' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M -8 -38 Q 20 -46 38 -14' fill='none' stroke='#2a2f3a' stroke-width='12' stroke-linecap='round'/>")
    blink = 0.12 if ((t + blink_t) % 3.3) < 0.12 else 1.0
    er = 13 * (1 + 0.6 * wide)
    g.append(f"<circle cx='-8' cy='-6' r='{er + 3:.1f}' fill='#ffd84a' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<g transform='translate(-12,-6) scale(1,{blink})'><circle r='{7 * (1 - 0.3 * wide):.1f}' fill='#1d1d1d'/><circle cx='-2' cy='-3' r='2.5' fill='#fff'/></g>")
    g.append("</g>")
    return "".join(g)


def beak_tip(head):
    return (head[0] - 146, head[1] + 14)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.5)
    warm = seg(t, REVELACION - 0.1, REVELACION + 0.8)
    top = mix("#6cc4f0", "#ffcf6e", warm * 0.55)
    mid = mix("#a9e0f7", "#ffe39a", warm * 0.55)
    low = mix("#f6f0c2", "#fff2c4", warm * 0.4)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<radialGradient id='sun'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.95'/><stop offset='0.4' stop-color='#ffe07a' stop-opacity='0.6'/>"
            "<stop offset='1' stop-color='#ffd060' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='boom'><stop offset='0' stop-color='#ffffff' stop-opacity='1'/><stop offset='0.35' stop-color='#fff3a0' stop-opacity='0.85'/>"
            "<stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # nubes (arriba, tranquilas)
    for i, (cx, cy, sc) in enumerate([(260, 520, 1.2), (820, 760, 1.0), (560, 300, 0.8)]):
        dx = (t * (10 + 4 * i)) % 1500 - 300
        s.append(f"<g transform='translate({(cx + dx) % 1500 - 250:.0f},{cy}) scale({sc})' opacity='0.92'>"
                 f"<path d='M 0 40 Q 10 -10 70 6 Q 100 -40 160 0 Q 220 -20 240 40 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    z = 1 + 0.25 * seg(t, REVELACION, REVELACION + 1.0)
    shake = 9 * math.sin(t * 70) * (1 - seg(t, REVELACION, REVELACION + 0.45)) * (t >= REVELACION)
    cont = []
    # sol bajo detrás de las colinas
    cont.append(f"<circle cx='170' cy='1170' r='230' fill='url(#sun)'/>")
    cont.append(f"<circle cx='170' cy='1170' r='70' fill='#fff6c8' stroke='#ffc94a' stroke-width='8'/>")
    # colinas
    cont.append(f"<path d='M -20 1250 Q 200 1130 430 1220 T 860 1190 T 1100 1230 L 1100 1920 L -20 1920 Z' fill='#9fd37a' stroke='{INK}' stroke-width='{LW}'/>")
    cont.append(f"<path d='M -20 1330 Q 300 1260 600 1320 T 1100 1300 L 1100 1920 L -20 1920 Z' fill='#7cc35a' stroke='{INK}' stroke-width='{LW}'/>")
    cont.append(f"<rect x='-20' y='1440' width='1120' height='500' fill='#8fce5e'/>")
    cont.append(f"<path d='M -20 1440 Q 300 1410 560 1440 T 1100 1430' fill='none' stroke='{INK}' stroke-width='6' opacity='0.35'/>")
    # roca lejana (izquierda) donde reaparece la lagartija
    cont.append(f"<path d='M 170 1352 Q 190 1300 300 1296 Q 410 1300 430 1352 Z' fill='#b9a38a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # piedrecitas
    for px, py, pr in PEBBLES:
        cont.append(f"<ellipse cx='{px}' cy='{py}' rx='{pr}' ry='{pr * 0.6:.0f}' fill='#b8a58e' stroke='{INK}' stroke-width='5'/>")
    # roca plana grande
    cont.append(f"<path d='M 80 1700 Q 70 1600 200 1588 L 640 1580 Q 760 1590 760 1700 Z' fill='#c9b59b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    cont.append(f"<path d='M 140 1640 Q 300 1625 420 1645 M 480 1660 Q 580 1650 680 1668' fill='none' stroke='#9a8670' stroke-width='6' stroke-linecap='round'/>")
    # hierba y flores (balanceo)
    for gx, gy, gs, ph in GRASS:
        b = 8 * math.sin(t * 2.4 + ph)
        cont.append(f"<path d='M {gx - 14 * gs:.0f} {gy:.0f} Q {gx - 10 * gs + b:.0f} {gy - 30 * gs:.0f} {gx - 16 * gs + b * 1.5:.0f} {gy - 50 * gs:.0f} "
                    f"M {gx:.0f} {gy:.0f} Q {gx + b:.0f} {gy - 40 * gs:.0f} {gx + 4 + b * 1.6:.0f} {gy - 64 * gs:.0f} "
                    f"M {gx + 14 * gs:.0f} {gy:.0f} Q {gx + 12 * gs + b:.0f} {gy - 28 * gs:.0f} {gx + 20 * gs + b * 1.4:.0f} {gy - 46 * gs:.0f}' "
                    f"fill='none' stroke='#3f8f3a' stroke-width='7' stroke-linecap='round'/>")
    for fx, fy, fc in FLOWERS:
        b = 6 * math.sin(t * 2 + fx)
        cont.append(f"<line x1='{fx}' y1='{fy}' x2='{fx + b:.0f}' y2='{fy - 50}' stroke='#3f8f3a' stroke-width='6'/>")
        for a in range(0, 360, 72):
            r = math.radians(a + t * 20)
            cont.append(f"<circle cx='{fx + b + 13 * math.cos(r):.1f}' cy='{fy - 50 + 13 * math.sin(r):.1f}' r='10' fill='{fc}' stroke='{INK}' stroke-width='4'/>")
        cont.append(f"<circle cx='{fx + b:.1f}' cy='{fy - 50}' r='8' fill='#ffb627' stroke='{INK}' stroke-width='4'/>")
    # mariposa
    mx = lerp(-80, 1160, (t / 10.0)); my = 1150 + 50 * math.sin(t * 2.2)
    flap = abs(math.sin(t * 14))
    cont.append(f"<g transform='translate({mx:.1f},{my:.1f})'>"
                f"<ellipse cx='-12' cy='-8' rx='{18 * flap + 3:.1f}' ry='16' fill='#ff8c42' stroke='{INK}' stroke-width='4'/>"
                f"<ellipse cx='12' cy='-8' rx='{18 * flap + 3:.1f}' ry='16' fill='#ff8c42' stroke='{INK}' stroke-width='4'/>"
                f"<rect x='-3' y='-18' width='6' height='26' rx='3' fill='{INK}'/></g>")

    # ---------- acción ----------
    LY = 1548                     # centro del cuerpo de la lagartija sobre la roca
    # lagartija: entra desde la derecha (0-2 s), toma el sol, la pillan, tira y huye
    if t < REVELACION:
        lx = lerp(720, 300, seg(t, 0, 1.9))
        run = 1.0 if t < 1.9 else 0.0
        push = 14 * max(0, math.sin((t - 2.0) * 7)) * (2.0 < t < 3.0)
        tongue = max(0, math.sin((t - 1.95) * 9)) if 1.95 < t < 2.3 else 0
        strain = seg(t, 3.6, 4.2)
        lx -= 18 * strain + 8 * math.sin(t * 26) * strain
        run = max(run, 0.55 * strain)
    else:
        k = seg(t, REVELACION, REVELACION + 0.8)
        lx = lerp(282, -360, k)
        run = 1.4; push = 0; tongue = 0; strain = 0
    # garza: entra por la derecha (2,4-3,1 s), picotazo (3,2-3,6 s), tira
    bx = lerp(1300, 930, seg(t, 2.0, 2.9))
    walk = 10 * abs(math.sin(t * 9)) * (2.0 < t < 2.9)
    head_rest = (bx - 90, GROUND - 430 - walk)
    tail_tip_rest = (lx + 380, LY + 20 + 22 * math.sin(t * 3.1))
    tip_hold = None
    if t < 3.2:
        head = head_rest; bopen = 0.0
    elif t < REVELACION:
        strike = seg(t, 3.2, 3.55)
        pull = seg(t, 3.8, 6.9)
        target_tip = (tail_tip_rest[0] + 20 * pull + 6 * math.sin(t * 24) * pull, LY + 8 - 50 * pull)
        grab_head = (target_tip[0] + 146, target_tip[1] - 14)
        head = (lerp(head_rest[0], grab_head[0], strike), lerp(head_rest[1], grab_head[1], strike))
        bopen = math.sin(math.pi * strike) * 1.2
        if strike >= 1:
            tip_hold = target_tip; bopen = 0
    else:
        up = seg(t, REVELACION, REVELACION + 0.6)
        grab_head = (282 + 380 + 20 + 146, LY + 8 - 50 - 14)
        head = (lerp(grab_head[0], bx - 40, up), lerp(grab_head[1], GROUND - 420, up))
        bopen = 0
    wide = seg(t, REVELACION + 0.1, REVELACION + 0.5)

    # destello en la revelación (detrás de todo lo de la acción)
    if t >= REVELACION - 0.05:
        bx0, by0 = 620, 1500
        r = lerp(60, 520, rev)
        cont.append(f"<circle cx='{bx0}' cy='{by0}' r='{r:.0f}' fill='url(#boom)' opacity='{1 - 0.5 * seg(t, REVELACION + 0.6, 9.5):.2f}'/>")
        for i in range(14):
            a = i * 360 / 14 + t * 25
            r1 = lerp(80, 260, rev); r2 = r1 + lerp(40, 170, rev)
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            cont.append(f"<line x1='{bx0 + r1 * ca:.0f}' y1='{by0 + r1 * sa:.0f}' x2='{bx0 + r2 * ca:.0f}' y2='{by0 + r2 * sa:.0f}' "
                        f"stroke='#fff7c2' stroke-width='14' stroke-linecap='round' opacity='{0.9 * (1 - 0.6 * seg(t, 8, 9.8)):.2f}'/>")

    # lagartija en la roca lejana con la cola nueva creciendo (al final)
    if t > 8.0:
        appear = seg(t, 8.0, 8.5)
        bud = seg(t, 8.6, 9.9) * 0.55
        cont.append(f"<g opacity='{appear:.2f}'>" + lizard(t, 300, 1258 + 30 * (1 - appear), sc=0.42, mode="stub", stub=0.24, bud=bud) + "</g>")
        if bud > 0.02:
            for i in range(4):
                a = t * 3 + i * 1.57
                sx = 300 + 0.42 * 200 + 40 * math.cos(a); sy = 1262 + 24 * math.sin(a)
                cont.append(f"<path d='M {sx:.0f} {sy - 12:.0f} L {sx + 4:.0f} {sy - 4:.0f} L {sx + 12:.0f} {sy:.0f} L {sx + 4:.0f} {sy + 4:.0f} "
                            f"L {sx:.0f} {sy + 12:.0f} L {sx - 4:.0f} {sy + 4:.0f} L {sx - 12:.0f} {sy:.0f} L {sx - 4:.0f} {sy - 4:.0f} Z' fill='#fffbe0' stroke='{INK}' stroke-width='3'/>")

    # garza
    cont.append(heron(t, bx, head, bopen, wide))
    # lagartija
    if t < REVELACION:
        cont.append(lizard(t, lx, LY, tip=tip_hold, run=run, pushup=push, tongue=tongue, strain=strain))
    else:
        if lx > -340:
            # líneas de velocidad y polvo detrás
            for i in range(4):
                yy = LY - 30 + i * 22
                cont.append(f"<line x1='{lx + 230:.0f}' y1='{yy}' x2='{lx + 360 + 40 * i:.0f}' y2='{yy}' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='0.85'/>")
            cont.append(lizard(t, lx, LY, mode="stub", stub=0.24, run=run))
        for i in range(5):
            ph = seg(t, REVELACION + i * 0.08, REVELACION + 0.9 + i * 0.08)
            if 0 < ph < 1:
                cont.append(f"<circle cx='{420 - i * 60 + 30 * ph:.0f}' cy='{LY + 50 - 30 * ph:.0f}' r='{lerp(10, 34, ph):.0f}' fill='#f3e6cf' "
                            f"stroke='{INK}' stroke-width='4' opacity='{1 - ph:.2f}'/>")
        # la cola suelta se retuerce en el pico
        btip = beak_tip(head)
        n = 14; Lt = 330
        pts = []
        for i in range(n + 1):
            u = i / n
            amp = 46 * u * (0.7 + 0.3 * math.sin(t * 3))
            px = btip[0] - 30 * u + amp * math.sin(t * 16 - u * 6)
            py = btip[1] + Lt * u * (0.9 + 0.1 * math.sin(t * 5))
            pts.append((px, py))
        wsd = [lerp(7, tail_w(0.24) * 0.95, (i / n) ** 0.9) for i in range(n + 1)]
        cont.append(tubo(pts, wsd, LZ))
        ex, ey = pts[-1]
        cont.append(f"<ellipse cx='{ex:.1f}' cy='{ey:.1f}' rx='{tail_w(0.24) / 2 - 4:.1f}' ry='9' fill='#f3a39a' stroke='{INK}' stroke-width='5'/>")
        # marcas de movimiento a los lados de la cola
        for sgn in (-1, 1):
            mx2 = ex + sgn * 60; my2 = ey - 60
            cont.append(f"<path d='M {mx2:.0f} {my2 - 30:.0f} Q {mx2 + sgn * 18:.0f} {my2:.0f} {mx2:.0f} {my2 + 30:.0f}' fill='none' stroke='{INK}' "
                        f"stroke-width='7' stroke-linecap='round' opacity='{0.4 + 0.5 * abs(math.sin(t * 10)):.2f}'/>")
        # la garza sujeta la punta: vuelve a dibujar la mandíbula encima
        hx, hy = head
        cont.append(f"<path d='M {hx - 24:.1f} {hy - 12:.1f} L {hx - 154:.1f} {hy + 14:.1f} L {hx - 24:.1f} {hy + 8:.1f} Z' fill='#ffa53f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")

    s.append(f"<g transform='translate({shake:.1f},0)'>" + zoom(640, 1500, z, "".join(cont)) + "</g>")
    s.append("</svg>")
    return "".join(s)
