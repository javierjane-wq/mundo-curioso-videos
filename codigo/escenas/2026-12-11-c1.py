"""2026-12-11-c1 · La estrella de mar saca el estómago por la boca para comerse un mejillón.

0-2,2 s   la estrella de mar entra andando por el fondo del mar (arena, algas, burbujas, peces)
2,2-4,8   abraza el mejillón con dos brazos y tira: la concha se abre un poco
4,8-7,2   tensión: abre la boca, asoma algo rosa…
7,3       REVELACION: el estómago sale por la boca y envuelve el mejillón (halo rosa, destellos, zoom)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.3
MUSICA = 7

rng = np.random.default_rng(11)
BUBBLES = [(rng.uniform(30, 1050), rng.uniform(0, 1), rng.uniform(6, 16), rng.uniform(70, 150), rng.uniform(0, 6.28))
           for _ in range(26)]
SAND_DOTS = [(rng.uniform(0, W), rng.uniform(1600, 1900), rng.uniform(3, 7)) for _ in range(70)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(170, 300), rng.uniform(0, 1)) for _ in range(12)]

BODY_C = "#ff8a3d"
BODY_D = "#e0602a"
BUMP = "#ffd08a"
PINK = "#ff8fb8"

CX_FIN, CY = 360, 1420
MUSSEL_HINGE = (915, 1600)


def quad(p0, p1, p2, k):
    a = (1 - k) ** 2; b = 2 * (1 - k) * k; c = k * k
    return (a * p0[0] + b * p1[0] + c * p2[0], a * p0[1] + b * p1[1] + c * p2[1])


def dquad(p0, p1, p2, k):
    return (2 * (1 - k) * (p1[0] - p0[0]) + 2 * k * (p2[0] - p1[0]),
            2 * (1 - k) * (p1[1] - p0[1]) + 2 * k * (p2[1] - p1[1]))


def arm_geom(c, tip, bend, w0=118, wt=40, n=22):
    """Contorno de un brazo cónico que va de c a tip curvándose 'bend' px."""
    mx, my = (c[0] + tip[0]) / 2, (c[1] + tip[1]) / 2
    dx, dy = tip[0] - c[0], tip[1] - c[1]
    L = math.hypot(dx, dy) or 1
    ctrl = (mx - dy / L * bend, my + dx / L * bend)
    left, right, spine = [], [], []
    for i in range(n + 1):
        k = i / n
        px, py = quad(c, ctrl, tip, k)
        tx, ty = dquad(c, ctrl, tip, k)
        tl = math.hypot(tx, ty) or 1
        nx, ny = -ty / tl, tx / tl
        w = lerp(w0, wt, k ** 0.9) / 2
        left.append((px + nx * w, py + ny * w)); right.append((px - nx * w, py - ny * w))
        spine.append((px, py, w))
    tx, ty = dquad(c, ctrl, tip, 1); tl = math.hypot(tx, ty) or 1
    cap = (tip[0] + tx / tl * wt * 0.85, tip[1] + ty / tl * wt * 0.85)
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in left)
    d += f" Q{cap[0]:.1f} {cap[1]:.1f} {right[-1][0]:.1f} {right[-1][1]:.1f}"
    d += " L" + " L".join(f"{x:.1f} {y:.1f}" for x, y in reversed(right)) + " Z"
    return d, spine


def mussel(t, open_deg, glow):
    hx, hy = MUSSEL_HINGE
    g = [f"<g transform='translate({hx},{hy})'>"]
    g.append("<ellipse cx='-140' cy='40' rx='170' ry='20' fill='#000' opacity='0.18'/>")
    lower = "M0 0 L-272 4 Q-292 24 -262 42 C-190 74 -60 48 0 0 Z"
    upper = "M0 0 C-70 -58 -212 -82 -274 -28 Q-292 -8 -272 4 L0 0 Z"
    shell = mix("#2f3166", "#4a4fa0", glow)
    g.append(f"<path d='{lower}' fill='{shell}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for r in (60, 120, 190):
        g.append(f"<path d='M{-r * 0.9:.0f} {6 + r * 0.06:.0f} Q{-r * 0.6:.0f} {r * 0.17 + 10:.0f} {-r * 0.15:.0f} {r * 0.1:.0f}' "
                 f"fill='none' stroke='#7a7fd0' stroke-width='5' stroke-linecap='round' opacity='0.8'/>")
    if open_deg > 0.5:
        # interior nacarado y la carne naranja del mejillón
        a = math.radians(open_deg)
        g.append(f"<path d='M0 0 L-270 4 L{-270 * math.cos(a) + 4 * math.sin(a):.1f} {-270 * math.sin(a):.1f} Z' fill='#dfe6ff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
        g.append(f"<ellipse cx='-175' cy='{-22 * open_deg / 16:.1f}' rx='85' ry='{6 + 18 * open_deg / 16:.1f}' fill='#ff9d4d' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<g transform='rotate({open_deg:.2f})'>")
    g.append(f"<path d='{upper}' fill='{shell}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for r in (70, 140, 210):
        g.append(f"<path d='M{-r * 0.95:.0f} {-r * 0.12:.0f} Q{-r * 0.6:.0f} {-r * 0.3 - 6:.0f} {-r * 0.15:.0f} {-r * 0.12:.0f}' "
                 f"fill='none' stroke='#7a7fd0' stroke-width='5' stroke-linecap='round' opacity='0.8'/>")
    g.append("<path d='M-200 -50 Q-150 -66 -100 -58' fill='none' stroke='#fff' stroke-width='7' stroke-linecap='round' opacity='0.45'/>")
    g.append("</g></g>")
    return "".join(g)


def upper_valve_point(open_deg, lx=-245, ly=-38):
    hx, hy = MUSSEL_HINGE
    a = math.radians(open_deg)
    return (hx + lx * math.cos(a) - ly * math.sin(a), hy + lx * math.sin(a) + ly * math.cos(a))


def starfish(t, open_deg):
    walk = seg(t, 0, 2.2)
    cx = lerp(-40, CX_FIN, walk)
    walking = t < 2.25
    effort = seg(t, 3.0, 3.4) * (1 - seg(t, 7.3, 7.8))
    shake = effort * 3 * math.sin(t * 45)
    bob = (10 * abs(math.sin(t * 7)) if walking else 4 * math.sin(t * 2.4)) - shake
    cy = CY - bob
    c = (cx + shake, cy)
    tilt = 7 * math.sin(t * 7) if walking else 0
    R = 300
    grip = seg(t, 2.2, 3.1)
    tips = []
    for i, base in enumerate((-90, -162, -18, 126, 54)):
        a = base + tilt
        if walking and i in (3, 4):
            a += 9 * math.sin(t * 7 + (0 if i == 3 else math.pi))
        if i == 0:
            a += 5 * math.sin(t * 2.1)
        if i == 1:
            a += 6 * math.sin(t * 2.6 + 1)
        tip = (c[0] + R * math.cos(math.radians(a)), c[1] + R * math.sin(math.radians(a)))
        bend = 18 * math.sin(t * 3 + i)
        if i == 2:   # brazo de arriba a la derecha: agarra la valva de arriba
            tgt = upper_valve_point(open_deg)
            tip = (lerp(tip[0], tgt[0], grip), lerp(tip[1], tgt[1], grip)); bend = lerp(bend, -70, grip)
        if i == 4:   # brazo de abajo a la derecha: sujeta la valva de abajo
            tgt = (MUSSEL_HINGE[0] - 230, MUSSEL_HINGE[1] + 46)
            tip = (lerp(tip[0], tgt[0], grip), lerp(tip[1], tgt[1], grip)); bend = lerp(bend, 40, grip)
        tips.append((tip, bend))
    geo = [arm_geom(c, tp, b) for tp, b in tips]
    g = [f"<ellipse cx='{c[0] + 40:.1f}' cy='1690' rx='260' ry='24' fill='#000' opacity='0.16'/>"]
    squash = 1 + 0.04 * effort * math.sin(t * 9)
    g.append(f"<g transform='translate({c[0]:.1f},{c[1]:.1f}) scale({squash:.3f},{2 - squash:.3f}) translate({-c[0]:.1f},{-c[1]:.1f})'>")
    body = mix(BODY_C, "#ff6f61", effort * 0.5)
    for d, _ in geo:
        g.append(f"<path d='{d}' fill='{body}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for d, _ in geo:
        g.append(f"<path d='{d}' fill='{body}'/>")
    g.append(f"<circle cx='{c[0]:.1f}' cy='{c[1]:.1f}' r='70' fill='{body}'/>")
    # sombreado interior y bultitos de los brazos
    for d, spine in geo:
        for k in (6, 10, 14, 18):
            x, y, w = spine[k]
            g.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{max(7, w * 0.26):.1f}' fill='{BUMP}' stroke='{BODY_D}' stroke-width='4'/>")
    # cara
    fx, fy = c[0], c[1] - 6
    blink = 0.12 if (t % 2.9) < 0.12 or 5.6 < t < 5.72 else 1.0
    look = lerp(0, 12, grip)
    wide = 1 + 0.25 * seg(t, 7.3, 7.6)
    for ex in (-34, 34):
        g.append(f"<ellipse cx='{fx + ex:.1f}' cy='{fy - 22:.1f}' rx='{24 * wide:.1f}' ry='{30 * blink * wide:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{fx + ex + look:.1f}' cy='{fy - 18:.1f}' r='13' fill='{INK}'/>"
                     f"<circle cx='{fx + ex + look - 4:.1f}' cy='{fy - 24:.1f}' r='5' fill='#fff'/>")
    if effort > 0.5 and t < 7.3:   # cejas de esfuerzo
        for ex, s in ((-34, 1), (34, -1)):
            g.append(f"<line x1='{fx + ex - 20:.1f}' y1='{fy - 62 - 8 * s:.1f}' x2='{fx + ex + 20:.1f}' y2='{fy - 62 + 8 * s:.1f}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    for ex in (-62, 62):
        g.append(f"<ellipse cx='{fx + ex:.1f}' cy='{fy + 18:.1f}' rx='16' ry='9' fill='#ff5d7a' opacity='0.55'/>")
    mx, my = fx, fy + 34
    if t < 2.9:
        g.append(f"<path d='M{mx - 24:.1f} {my - 4:.1f} Q{mx:.1f} {my + 20:.1f} {mx + 24:.1f} {my - 4:.1f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    elif t < 5.0:
        g.append(f"<rect x='{mx - 24:.1f}' y='{my - 8:.1f}' width='48' height='18' rx='8' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<line x1='{mx - 22:.1f}' y1='{my + 1:.1f}' x2='{mx + 22:.1f}' y2='{my + 1:.1f}' stroke='{INK}' stroke-width='4'/>")
    else:
        o = lerp(10, 22, seg(t, 5.0, 6.0)) + 8 * seg(t, 7.0, 7.4)
        g.append(f"<ellipse cx='{mx:.1f}' cy='{my + 4:.1f}' rx='{o * 0.9:.1f}' ry='{o:.1f}' fill='#7a1f2e' stroke='{INK}' stroke-width='6'/>")
        pk = seg(t, 6.2, 7.3)
        if pk > 0 and t < 7.4:   # asoma algo rosa
            g.append(f"<circle cx='{mx:.1f}' cy='{my + 8:.1f}' r='{o * 0.6 * pk:.1f}' fill='{PINK}'/>")
    g.append("</g>")
    return "".join(g), (mx, my + 4)


def stomach(t, mouth, open_deg):
    k = seg(t, REVELACION, REVELACION + 0.55)
    if k <= 0:
        return ""
    k2 = seg(t, REVELACION + 0.35, REVELACION + 0.9)
    gx, gy = upper_valve_point(open_deg, -180, -10)
    ex, ey = lerp(mouth[0], gx, k), lerp(mouth[1], gy, k)
    wob = 10 * math.sin(t * 6)
    mid = ((mouth[0] + ex) / 2, (mouth[1] + ey) / 2 + 60 + wob)
    s = []
    hx, hy = MUSSEL_HINGE
    bx, by = hx - 140, hy - 10
    if k2 > 0:
        rx, ry = 190 * k2, 112 * k2
        pts = []
        for i in range(48):
            a = i / 48 * 2 * math.pi
            f = 1 + 0.07 * math.sin(7 * a + t * 5)
            pts.append((bx + rx * f * math.cos(a), by + ry * f * math.sin(a)))
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
        s.append(f"<path d='{d}' fill='{PINK}' fill-opacity='0.6' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>")
        for i in range(7):
            a = i * 0.9 + t * 0.8
            s.append(f"<path d='M{bx + 0.6 * rx * math.cos(a) - 24 * k2:.1f} {by + 0.55 * ry * math.sin(a):.1f} q{12 * k2:.1f} {-12 * k2:.1f} {24 * k2:.1f} 0 t{24 * k2:.1f} 0' "
                     f"fill='none' stroke='#d94f86' stroke-width='5' stroke-linecap='round' opacity='0.8'/>")
    n = 16
    lumps = []
    for i in range(n + 1):
        kk = i / n
        x, y = quad(mouth, mid, (ex, ey), kk)
        r = lerp(16, 34, k) * (1 + 0.22 * math.sin(i * 1.9 + t * 7)) * lerp(0.8, 1.05, kk)
        lumps.append((x, y, r))
    for x, y, r in lumps:
        s.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='{PINK}' stroke='{INK}' stroke-width='12'/>")
    for x, y, r in lumps:
        s.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='{PINK}'/>")
    for x, y, r in lumps[2::3]:
        s.append(f"<path d='M{x - r * 0.5:.1f} {y - r * 0.2:.1f} q{r * 0.5:.1f} {r * 0.5:.1f} {r:.1f} 0' fill='none' stroke='#d94f86' stroke-width='5' stroke-linecap='round'/>")
    return "".join(s)


def fish(x, y, sc, col, t, flip=1):
    tail = 12 * math.sin(t * 9)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sc * flip:.3f},{sc:.3f})'>"
            f"<path d='M40 0 L78 {-26 + tail:.1f} L74 {26 + tail:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='0' rx='52' ry='32' fill='{col}' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M8 -30 Q16 0 8 30' fill='none' stroke='#fff' stroke-width='9'/>"
            f"<circle cx='-26' cy='-6' r='9' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='-28' cy='-6' r='4' fill='{INK}'/></g>")


def kelp(x, base, h, t, ph, col):
    sw = 30 * math.sin(t * 1.6 + ph)
    d = (f"M{x - 18} {base} C{x - 30 + sw * 0.3:.1f} {base - h * 0.35:.1f} {x + 30 + sw * 0.7:.1f} {base - h * 0.65:.1f} {x + sw:.1f} {base - h} "
         f"C{x + 40 + sw * 0.7:.1f} {base - h * 0.62:.1f} {x + 10 + sw * 0.3:.1f} {base - h * 0.33:.1f} {x + 18} {base} Z")
    return f"<path d='{d}' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.6)
    open_deg = 15 * seg(t, 3.2, 5.6) + 4 * seg(t, 6.0, 7.2)
    top = mix("#57c6ee", "#7fe0f5", rev); mid = mix("#2696d4", "#3cb0e0", rev); low = mix("#1b6fae", "#2a86c0", rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#fff4fa' stop-opacity='{0.9 * rev:.3f}'/>"
         f"<stop offset='0.4' stop-color='#ff9cc6' stop-opacity='{0.55 * rev:.3f}'/><stop offset='1' stop-color='#ff7ab0' stop-opacity='0'/></radialGradient>",
         "<linearGradient id='ray' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff' stop-opacity='0.22'/><stop offset='1' stop-color='#fff' stop-opacity='0'/></linearGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sea)'/>"]
    # rayos de luz que se balancean
    for i, x0 in enumerate((150, 430, 720, 960)):
        sw = 40 * math.sin(t * 0.7 + i * 1.7)
        s.append(f"<path d='M{x0 - 40} 0 L{x0 + 50} 0 L{x0 + 190 + sw:.0f} 1500 L{x0 + 20 + sw:.0f} 1500 Z' fill='url(#ray)'/>")
    z = 1 + 0.15 * seg(t, REVELACION, REVELACION + 0.9)
    body = []
    # peces pequeños al fondo
    body.append(fish(lerp(1180, -150, (t / 10) % 1), 1150 + 14 * math.sin(t * 2), 0.7, "#ffd23f", t))
    body.append(fish(lerp(-200, 1250, ((t + 3) / 12) % 1), 1290 + 12 * math.sin(t * 2.4 + 1), 0.55, "#ff7a8a", t, -1))
    # rocas y algas del fondo
    body.append(f"<path d='M-20 1560 Q60 1380 190 1450 Q240 1520 230 1580 Z' fill='#5d6f86' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    body.append(f"<path d='M860 1560 Q930 1420 1040 1440 Q1110 1480 1100 1580 Z' fill='#56677e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    body.append(kelp(70, 1580, 430, t, 0, "#3fae5a"))
    body.append(kelp(140, 1590, 300, t, 1.3, "#58c46c"))
    body.append(kelp(990, 1580, 470, t, 2.1, "#3fae5a"))
    body.append(kelp(1050, 1590, 320, t, 0.6, "#58c46c"))
    # coral
    body.append(f"<g transform='translate(1000,1580)'><path d='M-10 0 L-10 -70 M-10 -45 L-45 -95 M-10 -60 L25 -110 M-45 -95 L-60 -130 M25 -110 L45 -140' "
                f"stroke='{INK}' stroke-width='30' stroke-linecap='round' fill='none'/>"
                f"<path d='M-10 0 L-10 -70 M-10 -45 L-45 -95 M-10 -60 L25 -110 M-45 -95 L-60 -130 M25 -110 L45 -140' "
                f"stroke='#ff6f91' stroke-width='16' stroke-linecap='round' fill='none'/></g>")
    # arena
    body.append(f"<path d='M0 1580 Q180 1545 380 1570 T760 1560 T1080 1570 L1080 1920 L0 1920 Z' fill='#f4d38f' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(f"<path d='M0 1700 Q260 1670 540 1700 T1080 1690 L1080 1920 L0 1920 Z' fill='#ecc579'/>")
    for x, y, r in SAND_DOTS:
        body.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#d9a95c' opacity='0.6'/>")
    for px, py, pr, col in ((180, 1780, 24, "#9fb3c8"), (900, 1820, 30, "#c9a6d8"), (560, 1860, 20, "#9fb3c8")):
        body.append(f"<ellipse cx='{px}' cy='{py}' rx='{pr}' ry='{pr * 0.65:.0f}' fill='{col}' stroke='{INK}' stroke-width='6'/>")
    # caracola pequeña
    body.append(f"<g transform='translate(260,1800) rotate(-15)'><path d='M0 0 Q-30 -60 0 -70 Q30 -60 0 0 Z' fill='#ffd7b0' stroke='{INK}' stroke-width='6'/>"
                f"<path d='M0 -8 L0 -62 M-10 -12 L-16 -54 M10 -12 L16 -54' stroke='#e7a77a' stroke-width='4'/></g>")
    # halo de la revelación
    hx, hy = MUSSEL_HINGE
    body.append(f"<circle cx='{hx - 140}' cy='{hy - 10}' r='{lerp(120, 420, rev):.0f}' fill='url(#halo)'/>")
    body.append(mussel(t, open_deg, rev))
    star, mouth = starfish(t, open_deg)
    body.append(star)
    body.append(stomach(t, mouth, open_deg))
    # destellos
    if rev > 0:
        for a, r, ph in SPARK:
            tw = 0.5 + 0.5 * math.sin(t * 8 + ph * 6)
            x = hx - 140 + r * math.cos(a) * 1.2; y = hy - 10 + r * math.sin(a) * 0.8
            sc = 14 * rev * (0.6 + 0.6 * tw)
            L, w = sc * 1.5, sc * 0.35
            body.append(f"<path d='M{x:.1f} {y - L:.1f} L{x + w:.1f} {y - w:.1f} L{x + L:.1f} {y:.1f} L{x + w:.1f} {y + w:.1f} L{x:.1f} {y + L:.1f} "
                        f"L{x - w:.1f} {y + w:.1f} L{x - L:.1f} {y:.1f} L{x - w:.1f} {y - w:.1f} Z' fill='#fff8c4' stroke='{INK}' stroke-width='3'/>")
    # burbujas que suben
    for bx, ph, br, sp, wph in BUBBLES:
        y = 1700 - ((t * sp + ph * 900) % 900)
        x = bx + 14 * math.sin(t * 2 + wph)
        op = clamp((y - 1000) / 200) * 0.85
        if op > 0.02:
            body.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{br:.1f}' fill='#bdf0ff' fill-opacity='0.35' stroke='#ffffff' stroke-width='3' opacity='{op:.2f}'/>"
                        f"<circle cx='{x - br * 0.35:.1f}' cy='{y - br * 0.35:.1f}' r='{br * 0.25:.1f}' fill='#fff' opacity='{op:.2f}'/>")
    s.append(zoom(650, 1530, z, "".join(body)))
    s.append("</svg>")
    return "".join(s)
