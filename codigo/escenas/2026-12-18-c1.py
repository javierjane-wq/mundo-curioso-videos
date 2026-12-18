"""2026-12-18-c1 · Historia: una armadura de batalla completa pesaba solo 20-25 kg.

Un caballero (original) entra andando por un prado con un castillo al fondo, se para, suda
("¿pesaba tanto que no podía moverse?"), se agacha y en la REVELACION da un gran salto con los
brazos arriba: rayos dorados, destellos y zoom.
Fuente: The Met, «Arms and Armor—Common Misconceptions and Frequently Asked Questions».
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 6.9    # el caballero salta: golpe musical
MUSICA = 4

rng = np.random.default_rng(18)
TUFTS = [(rng.uniform(0, W), rng.uniform(1640, 1900), rng.uniform(0.7, 1.2), rng.uniform(0, 6.28)) for _ in range(26)]
FLOWERS = [(rng.uniform(30, W - 30), rng.uniform(1420, 1880), rng.choice(["#ff6b8a", "#ffd23f", "#ffffff", "#b07cff"]),
            rng.uniform(0, 6.28)) for _ in range(22)]
SPARK = [(rng.uniform(-330, 330), rng.uniform(-760, -40), rng.uniform(0, 1), rng.uniform(14, 26)) for _ in range(16)]

STEEL, STEEL_L, STEEL_D = "#c3ced8", "#eef4f8", "#8794a2"
SKIN = "#f7c9a2"


def limb(pts, w, color):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{w + 2 * LW}' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{color}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>")


def knight(t, crouch, arms, walk, mood):
    """Caballero en coordenadas locales (pies en 0,0; hacia arriba y negativa)."""
    U = 75 * crouch                       # cuánto baja el cuerpo al agacharse
    hip = -235 + U
    g = []
    # ---- piernas ----
    legs = []
    for sx, ph in ((-1, 0.0), (1, math.pi)):
        lift = 34 * max(0.0, math.sin(walk + ph))
        foot = (sx * 52, -lift)
        knee = (sx * (50 + 48 * crouch), (hip + foot[1]) * 0.5 - 4)
        legs.append((sx, foot, knee))
        g.append(limb([(sx * 44, hip), knee, foot], 52, STEEL))
        g.append(f"<path d='M{sx * 44 - 20:.1f} {hip + 30:.1f} L{knee[0] - 18:.1f} {knee[1] - 10:.1f}' stroke='{STEEL_L}' stroke-width='9' stroke-linecap='round'/>")
    for sx, foot, knee in legs:
        # rodillera y escarpe (pie acabado en punta)
        g.append(f"<circle cx='{knee[0]:.1f}' cy='{knee[1]:.1f}' r='30' fill='{STEEL_L}' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<circle cx='{knee[0]:.1f}' cy='{knee[1]:.1f}' r='10' fill='{STEEL_D}'/>")
        fx, fy = foot
        g.append(f"<path d='M{fx - 34:.1f} {fy + 4:.1f} Q{fx - 34:.1f} {fy - 34:.1f} {fx:.1f} {fy - 36:.1f} Q{fx + 30:.1f} {fy - 32:.1f} "
                 f"{fx + sx * 4 + 48 * (1 if sx > 0 else 0.4):.1f} {fy + 6:.1f} Z' fill='{STEEL}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # ---- espada envainada (lado izquierdo) ----
    g.append(f"<g transform='translate(-112,{hip - 20:.1f}) rotate(18)'>"
             f"<rect x='-12' y='0' width='24' height='200' rx='10' fill='#7a4a2a' stroke='{INK}' stroke-width='7'/>"
             f"<rect x='-11' y='182' width='22' height='22' rx='6' fill='#e8b54a' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='-38' y='-14' width='76' height='16' rx='7' fill='#e8b54a' stroke='{INK}' stroke-width='6'/>"
             f"<rect x='-8' y='-62' width='16' height='50' rx='6' fill='#6b3d22' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='0' cy='-68' r='13' fill='#e8b54a' stroke='{INK}' stroke-width='6'/></g>")
    # ---- faldar (láminas bajo el peto) ----
    for i, (yy, ww) in enumerate(((-285, 196), (-252, 206), (-219, 214))):
        g.append(f"<rect x='{-ww / 2:.0f}' y='{yy + U:.1f}' width='{ww}' height='42' rx='16' fill='{STEEL if i % 2 == 0 else STEEL_L}' stroke='{INK}' stroke-width='7'/>")
    # ---- peto ----
    top = -485 + U; bot = -270 + U
    g.append(f"<path d='M-104 {top:.1f} L104 {top:.1f} Q138 {top + 110:.1f} 98 {bot:.1f} L-98 {bot:.1f} Q-138 {top + 110:.1f} -104 {top:.1f} Z' "
             f"fill='{STEEL}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-62 {top + 30:.1f} Q-88 {top + 110:.1f} -60 {bot - 22:.1f}' fill='none' stroke='{STEEL_L}' stroke-width='18' stroke-linecap='round'/>")
    g.append(f"<path d='M0 {top + 18:.1f} L0 {bot - 6:.1f}' stroke='{STEEL_D}' stroke-width='6' stroke-linecap='round'/>")
    # cinturón con hebilla
    g.append(f"<rect x='-104' y='{bot - 30:.1f}' width='208' height='30' rx='8' fill='#8a5530' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<rect x='-20' y='{bot - 34:.1f}' width='40' height='38' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    # gola (cuello)
    g.append(f"<rect x='-70' y='{top - 30:.1f}' width='140' height='46' rx='20' fill='{STEEL_D}' stroke='{INK}' stroke-width='7'/>")
    # ---- brazos ----
    for sx in (-1, 1):
        sh = (sx * 108, top + 42)
        th = lerp(0.22, 2.55, arms) + 0.28 * math.sin(walk + (0 if sx > 0 else math.pi)) * (1 - arms)
        bend = lerp(0.35, -0.2, arms)
        el = (sh[0] + sx * 100 * math.sin(th), sh[1] + 100 * math.cos(th))
        th2 = th - bend
        ha = (el[0] + sx * 92 * math.sin(th2), el[1] + 92 * math.cos(th2))
        g.append(limb([sh, el, ha], 44, STEEL))
        g.append(f"<circle cx='{el[0]:.1f}' cy='{el[1]:.1f}' r='22' fill='{STEEL_L}' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<circle cx='{ha[0]:.1f}' cy='{ha[1]:.1f}' r='31' fill='{STEEL_D}' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<path d='M{ha[0] - 14:.1f} {ha[1] - 8:.1f} L{ha[0] + 14:.1f} {ha[1] - 8:.1f}' stroke='{STEEL_L}' stroke-width='6' stroke-linecap='round'/>")
        # hombrera
        g.append(f"<ellipse cx='{sh[0] + sx * 6:.1f}' cy='{sh[1] - 6:.1f}' rx='60' ry='48' fill='{STEEL}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<path d='M{sh[0] - 46:.1f} {sh[1] + 10:.1f} Q{sh[0]:.1f} {sh[1] + 34:.1f} {sh[0] + 46:.1f} {sh[1] + 10:.1f}' fill='none' stroke='{STEEL_D}' stroke-width='7' stroke-linecap='round'/>")
        g.append(f"<circle cx='{sh[0] - sx * 14:.1f}' cy='{sh[1] - 22:.1f}' r='9' fill='{STEEL_L}'/>")
    # ---- cabeza (yelmo con la visera levantada) ----
    hy = -600 + U
    sway = 10 * math.sin(t * 3.2) + 14 * arms * math.sin(t * 9)
    g.append(f"<g transform='translate(0,{hy - 108:.1f}) rotate({sway:.1f})'>"
             f"<path d='M0 0 C-30 -40 -10 -110 50 -130 C30 -100 60 -70 40 -30 C70 -60 100 -50 110 -20 C70 -20 40 0 22 10 Z' "
             f"fill='#e63946' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
             f"<path d='M8 -8 C10 -50 26 -80 44 -104' fill='none' stroke='#ff8a8f' stroke-width='7' stroke-linecap='round'/>"
             f"<rect x='-16' y='-6' width='32' height='26' rx='8' fill='#e8b54a' stroke='{INK}' stroke-width='6'/></g>")
    g.append(f"<ellipse cx='0' cy='{hy:.1f}' rx='112' ry='120' fill='{STEEL}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-70 {hy - 70:.1f} Q-92 {hy - 10:.1f} -78 {hy + 50:.1f}' fill='none' stroke='{STEEL_L}' stroke-width='16' stroke-linecap='round'/>")
    # abertura de la cara
    g.append(f"<rect x='-76' y='{hy - 34:.1f}' width='152' height='104' rx='38' fill='{SKIN}' stroke='{INK}' stroke-width='7'/>")
    blink = 1.0 if ((t + 1.0) % 2.7) > 0.13 else 0.12
    look = 6 * math.sin(t * 0.9)
    for ex in (-32, 32):
        g.append(f"<g transform='translate({ex},{hy + 10:.1f}) scale(1,{blink})'>"
                 f"<ellipse rx='20' ry='24' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{look:.1f}' cy='3' r='12' fill='#2a1a14'/><circle cx='{look - 4:.1f}' cy='-3' r='4.5' fill='#fff'/></g>")
    # cejas: determinadas al agacharse
    for ex in (-32, 32):
        ang = (-1 if ex < 0 else 1) * 14 * mood[1]
        g.append(f"<path d='M{ex - 16} {hy - 22:.1f} L{ex + 16} {hy - 22:.1f}' stroke='{INK}' stroke-width='6' stroke-linecap='round' "
                 f"transform='rotate({ang:.1f} {ex} {hy - 22:.1f})'/>")
    g.append(f"<circle cx='-56' cy='{hy + 42:.1f}' r='11' fill='#ff9a9a' opacity='0.7'/><circle cx='56' cy='{hy + 42:.1f}' r='11' fill='#ff9a9a' opacity='0.7'/>")
    happy = mood[0]
    if happy > 0.5:   # boca abierta de alegría
        g.append(f"<path d='M-26 {hy + 40:.1f} Q0 {hy + 72:.1f} 26 {hy + 40:.1f} Z' fill='#7a2a2a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    else:
        curve = lerp(14, 2, mood[1])
        g.append(f"<path d='M-20 {hy + 44:.1f} Q0 {hy + 44 + curve:.1f} 20 {hy + 44:.1f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # visera levantada (banda sobre la cara) y crestón
    g.append(f"<path d='M-100 {hy - 40:.1f} Q0 {hy - 92:.1f} 100 {hy - 40:.1f} L96 {hy - 62:.1f} Q0 {hy - 116:.1f} -96 {hy - 62:.1f} Z' "
             f"fill='{STEEL_D}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for vx in (-70, -35, 35, 70):
        g.append(f"<circle cx='{vx}' cy='{hy - 62 - (24 - abs(vx) * 0.2):.1f}' r='5' fill='{STEEL_L}'/>")
    g.append(f"<circle cx='-102' cy='{hy - 28:.1f}' r='12' fill='#e8b54a' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='102' cy='{hy - 28:.1f}' r='12' fill='#e8b54a' stroke='{INK}' stroke-width='5'/>")
    return "".join(g)


def castle(t):
    s = []
    x0, y0 = 820, 1205
    def tower(x, w, h, roof):
        out = [f"<rect x='{x - w / 2}' y='{y0 - h}' width='{w}' height='{h}' fill='#b9b2c9' stroke='{INK}' stroke-width='6'/>",
               f"<path d='M{x - w / 2 - 8} {y0 - h} L{x} {y0 - h - roof} L{x + w / 2 + 8} {y0 - h} Z' fill='#d94f4f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>",
               f"<rect x='{x - 8}' y='{y0 - h + 30}' width='16' height='26' rx='8' fill='#4a3b5c'/>"]
        fx, fy = x, y0 - h - roof
        wav = 8 * math.sin(t * 5 + x)
        out.append(f"<line x1='{fx}' y1='{fy}' x2='{fx}' y2='{fy - 40}' stroke='{INK}' stroke-width='5'/>"
                   f"<path d='M{fx} {fy - 40} Q{fx + 22} {fy - 34 + wav:.1f} {fx + 44} {fy - 30 + wav * 0.5:.1f} L{fx} {fy - 22} Z' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
        return "".join(out)
    s.append(f"<rect x='{x0 - 130}' y='{y0 - 110}' width='260' height='110' fill='#c9c2d8' stroke='{INK}' stroke-width='6'/>")
    for i in range(7):
        s.append(f"<rect x='{x0 - 130 + i * 40}' y='{y0 - 130}' width='24' height='22' fill='#c9c2d8' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<path d='M{x0 - 30} {y0} L{x0 - 30} {y0 - 50} Q{x0} {y0 - 80} {x0 + 30} {y0 - 50} L{x0 + 30} {y0} Z' fill='#5b4636' stroke='{INK}' stroke-width='6'/>")
    s.append(tower(x0 - 150, 64, 170, 70))
    s.append(tower(x0 + 150, 64, 170, 70))
    s.append(tower(x0, 70, 220, 80))
    return "".join(s)


def tree(x, y, sc, t):
    sw = 3 * math.sin(t * 1.6 + x)
    return (f"<g transform='translate({x},{y}) scale({sc}) rotate({sw:.1f})'>"
            f"<rect x='-16' y='-40' width='32' height='90' rx='8' fill='#8a5530' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M0 -40 C-110 -30 -120 -150 -50 -170 C-40 -240 60 -240 70 -170 C140 -150 120 -30 0 -40 Z' fill='#3fae5a' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
            f"<path d='M-50 -130 C-40 -170 -10 -190 20 -190' fill='none' stroke='#7fdc8a' stroke-width='10' stroke-linecap='round'/></g>")


def butterfly(x, y, t, col):
    f = abs(math.sin(t * 14))
    return (f"<g transform='translate({x:.1f},{y:.1f})'>"
            f"<ellipse cx='-14' cy='0' rx='{18 * f + 3:.1f}' ry='16' fill='{col}' stroke='{INK}' stroke-width='4'/>"
            f"<ellipse cx='14' cy='0' rx='{18 * f + 3:.1f}' ry='16' fill='{col}' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='-3' y='-14' width='6' height='28' rx='3' fill='{INK}'/></g>")


def frame(t):
    rev = seg(t, 6.8, 7.5)                    # luz dorada de la revelación
    sky_top = mix("#5fb6ee", "#ffb347", rev); sky_bot = mix("#d6f0ff", "#fff1c1", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{sky_top}'/>"
            f"<stop offset='1' stop-color='{sky_bot}'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0' stop-color='#fff8d6' stop-opacity='{0.95 * rev:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffd45e' stop-opacity='{0.55 * rev:.3f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    sc = []
    # nubes lentas (mitad de arriba, tranquila)
    for i, (cx, cy, k) in enumerate(((150, 640, 1.1), (760, 820, 1.3), (420, 980, 0.9), (980, 560, 0.8))):
        dx = (cx + t * (12 + 5 * i)) % 1400 - 200
        sc.append(f"<g transform='translate({dx:.0f},{cy}) scale({k})' opacity='0.95'>"
                  f"<path d='M0 40 Q10 -10 70 0 Q100 -50 160 -10 Q220 -30 240 30 Q260 60 220 60 L20 60 Q-20 60 0 40 Z' "
                  f"fill='{mix('#ffffff', '#fff4dc', rev)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # colinas lejanas con castillo
    sc.append(f"<path d='M0 1250 Q220 1130 470 1200 T900 1170 T1080 1190 L1080 1920 L0 1920 Z' fill='{mix('#8fc7a6', '#c9c78a', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    sc.append(castle(t))
    sc.append(f"<path d='M0 1330 Q300 1250 600 1320 T1080 1300 L1080 1920 L0 1920 Z' fill='{mix('#6cc25a', '#9ccc4f', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    sc.append(tree(110, 1330, 0.95, t))
    sc.append(tree(985, 1350, 0.8, t))
    # rayos dorados detrás del caballero
    if rev > 0:
        rays = []
        for i in range(14):
            a = math.radians(i * 360 / 14 + t * 20)
            a2 = a + math.radians(9)
            rays.append(f"<path d='M540 1420 L{540 + 1400 * math.cos(a):.0f} {1420 + 1400 * math.sin(a):.0f} "
                        f"L{540 + 1400 * math.cos(a2):.0f} {1420 + 1400 * math.sin(a2):.0f} Z' fill='#fff2a8'/>")
        sc.append(f"<g opacity='{0.55 * rev:.3f}'>{''.join(rays)}</g>")
        sc.append(f"<circle cx='540' cy='1420' r='{lerp(200, 620, rev):.0f}' fill='url(#glow)'/>")
    # prado delantero y camino
    sc.append(f"<path d='M0 1560 Q280 1500 560 1550 T1080 1540 L1080 1920 L0 1920 Z' fill='{mix('#4fae47', '#86bf3e', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    sc.append(f"<path d='M-20 1720 Q540 1690 1100 1730 L1100 1830 Q540 1800 -20 1840 Z' fill='#e2c48a' stroke='{INK}' stroke-width='8'/>")
    for fx, fy, col, ph in FLOWERS:
        if 1690 < fy < 1845: continue
        sw = 6 * math.sin(t * 2.2 + ph)
        sc.append(f"<g transform='translate({fx:.0f},{fy:.0f}) rotate({sw:.1f})'><line x1='0' y1='0' x2='0' y2='-30' stroke='#2f7d32' stroke-width='5'/>"
                  f"<circle cx='0' cy='-34' r='11' fill='{col}' stroke='{INK}' stroke-width='4'/><circle cx='0' cy='-34' r='4' fill='#ff9f1c'/></g>")
    # mariposas
    for i, col in enumerate(("#ff8fb1", "#ffd23f")):
        bx = (200 + i * 520 + t * (60 - i * 110)) % 1200 - 60
        by = 1260 + i * 120 + 50 * math.sin(t * 2.3 + i * 2)
        sc.append(butterfly(bx, by, t + i, col))
    for gx, gy, k, ph in TUFTS:
        if gy >= 1690: continue
        sw = 5 * math.sin(t * 2.5 + ph)
        sc.append(f"<g transform='translate({gx:.0f},{gy:.0f}) scale({k:.2f}) rotate({sw:.1f})'>"
                  f"<path d='M-24 10 L-14 -34 L-4 6 L4 -46 L12 6 L24 -30 L28 10 Z' fill='#3d9a3c' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    # ---- caballero ----
    walk_k = seg(t, 0, 2.3)
    x = lerp(170, 540, walk_k)
    walking = t < 2.3
    walk = t * 9.0 if walking else 0.0
    crouch = seg(t, 5.0, 6.4) * (1 - seg(t, 6.65, 6.9)) + 0.45 * seg(t, 7.55, 7.68) * (1 - seg(t, 7.68, 8.0))
    arms = seg(t, 6.7, 7.1)
    jump = 0.0
    if 6.75 <= t <= 7.65:
        k = (t - 6.75) / 0.9
        jump = 190 * 4 * k * (1 - k)
    bob = (-8 * abs(math.sin(t * 9))) if walking else (-6 * abs(math.sin(t * 4)) if t > 7.9 else 0)
    wobble = 4 * math.sin(t * 5) * seg(t, 2.6, 3.0) * (1 - seg(t, 4.6, 5.0))
    mood = (1.0 if t > 6.8 else 0.0, seg(t, 5.0, 5.6) * (1 - seg(t, 6.7, 6.9)))
    sq = 1 + 0.06 * math.sin(math.pi * clamp((t - 7.65) / 0.3)) if 7.65 < t < 7.95 else 1
    # sombra
    sh_k = 1 - jump / 400
    sc.append(f"<ellipse cx='{x:.1f}' cy='1792' rx='{150 * sh_k:.1f}' ry='{22 * sh_k:.1f}' fill='#000' opacity='0.22'/>")
    S = 0.93
    sc.append(f"<g transform='translate({x:.1f},{1785 - jump + bob:.1f}) rotate({wobble:.2f}) scale({S * sq:.3f},{S / sq:.3f})'>"
              f"{knight(t, crouch, arms, walk, mood)}</g>")
    # gota de sudor (¿pesa tanto?)
    if 2.7 < t < 5.0:
        k = (t - 2.7) % 1.15 / 1.15
        dx, dy = x + 112, 1785 - 600 * S + k * 90
        sc.append(f"<path d='M{dx:.1f} {dy - 26:.1f} Q{dx + 16:.1f} {dy:.1f} {dx:.1f} {dy + 8:.1f} Q{dx - 16:.1f} {dy:.1f} {dx:.1f} {dy - 26:.1f} Z' "
                  f"fill='#8fd3ff' stroke='{INK}' stroke-width='5' opacity='{1 - k * 0.6:.2f}'/>")
    # polvo al agacharse, al despegar y al aterrizar
    for t0 in (5.2, 6.8, 7.62):
        k = clamp((t - t0) / 0.8)
        if 0 < k < 1:
            for sx in (-1, 1):
                for j in range(3):
                    px = x + sx * (90 + 120 * k + j * 30); py = 1790 - 20 * j * k - 10
                    sc.append(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='{(16 + 22 * k) * (1 - j * 0.2):.1f}' fill='#f1dcae' stroke='{INK}' stroke-width='4' opacity='{1 - k:.2f}'/>")
    # destellos de la revelación
    if t > 6.9:
        for px, py, ph, r in SPARK:
            a = clamp((t - 6.9 - ph * 0.6) / 0.3) * (0.55 + 0.45 * math.sin(t * 8 + ph * 6))
            if a <= 0.02: continue
            cx, cy = 540 + px, 1785 + py
            rr = r * (0.7 + 0.3 * math.sin(t * 6 + ph * 5))
            sc.append(f"<path d='M{cx:.1f} {cy - rr:.1f} Q{cx:.1f} {cy:.1f} {cx + rr:.1f} {cy:.1f} Q{cx:.1f} {cy:.1f} {cx:.1f} {cy + rr:.1f} "
                      f"Q{cx:.1f} {cy:.1f} {cx - rr:.1f} {cy:.1f} Q{cx:.1f} {cy:.1f} {cx:.1f} {cy - rr:.1f} Z' fill='#fff7b0' stroke='#e8a317' stroke-width='3' opacity='{a:.2f}'/>")
    # hierba delantera
    for gx, gy, k, ph in TUFTS:
        if gy < 1850: continue
        sw = 5 * math.sin(t * 2.5 + ph)
        sc.append(f"<g transform='translate({gx:.0f},{gy:.0f}) scale({k:.2f}) rotate({sw:.1f})'>"
                  f"<path d='M-24 10 L-14 -34 L-4 6 L4 -46 L12 6 L24 -30 L28 10 Z' fill='#3d9a3c' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    z = 1 + 0.12 * seg(t, 6.7, 7.7)
    s.append(zoom(540, 1500, z, "".join(sc)))
    s.append("</svg>")
    return "".join(s)
