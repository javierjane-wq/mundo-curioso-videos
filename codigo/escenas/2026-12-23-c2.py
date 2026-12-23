"""2026-12-23-c2 · Espacio: el Sol es unas 400 veces más ancho que la Luna, pero está unas 400 veces
más lejos; por eso desde la Tierra se ven del mismo tamaño y la Luna lo tapa justo en un eclipse total.

Escena: atardecer de campo con colinas; una niña con gafas de eclipse mira al cielo. La Luna (con cara)
entra desde la izquierda desde el fotograma 0 y avanza hacia el Sol (con cara). Se lo va comiendo
(eclipse parcial, el cielo se oscurece) y en la REVELACION lo tapa entero: anillo de diamante,
corona blanca, estrellas y zoom de cámara.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.2    # la Luna tapa el Sol entero: golpe musical
MUSICA = 4

SX, SY, SR = 600, 1170, 132          # Sol
MR = 134                             # Luna (un pelín mayor para taparlo entero)

rng = np.random.default_rng(23)
STARS = [(rng.uniform(0, W), rng.uniform(80, 1350), rng.uniform(2.5, 6), rng.uniform(0, 6.28)) for _ in range(80)]
TUFTS = [(rng.uniform(20, 1060), rng.uniform(1640, 1900), rng.uniform(0.7, 1.2), rng.uniform(0, 6.28)) for _ in range(26)]
FLOWERS = [(130, 1760, "#ff6b8a"), (430, 1840, "#ffd23f"), (720, 1745, "#ff8c42"), (930, 1830, "#c77dff"),
           (560, 1700, "#ffffff"), (1010, 1700, "#ff6b8a")]
CORONA = [(a, rng.uniform(0.75, 1.25)) for a in range(0, 360, 20)]


def moon_pos(t):
    k = clamp(t / REVELACION)
    k = 1 - (1 - k) ** 1.15           # avanza constante y frena un poco al llegar
    x = lerp(80, SX, k)
    y = lerp(1250, SY, k) - 40 * math.sin(math.pi * k)
    return x, y


def cobertura(t):
    mx, my = moon_pos(t)
    d = math.hypot(mx - SX, my - SY)
    return clamp(1 - d / (SR + MR))


def ojo(cx, cy, r, blink, look, iris="#2a1a14"):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) scale(1,{blink:.2f})'>"
            f"<ellipse rx='{r}' ry='{r * 1.15:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='{look:.1f}' cy='2' r='{r * 0.58:.1f}' fill='{iris}'/>"
            f"<circle cx='{look - r * 0.22:.1f}' cy='{-r * 0.25:.1f}' r='{r * 0.22:.1f}' fill='#fff'/></g>")


def sol(t, c):
    blink = 1.0 if ((t + 0.6) % 2.7) > 0.13 else 0.12
    look = lerp(-4, -12, seg(t, 1.5, 3))
    rot = t * 14
    g = []
    # halo del día
    g.append(f"<circle cx='{SX}' cy='{SY}' r='{SR * 2.6:.0f}' fill='url(#sunglow)'/>")
    # rayos que giran (se apagan al taparse)
    ra = 1 - seg(c, 0.55, 0.95)
    if ra > 0.02:
        rays = []
        for i in range(12):
            a = math.radians(rot + i * 30)
            l = SR + 38 + 16 * math.sin(t * 5 + i)
            p1 = (SX + (SR + 14) * math.cos(a - 0.12), SY + (SR + 14) * math.sin(a - 0.12))
            p2 = (SX + l * math.cos(a), SY + l * math.sin(a))
            p3 = (SX + (SR + 14) * math.cos(a + 0.12), SY + (SR + 14) * math.sin(a + 0.12))
            rays.append(f"<path d='M{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} L{p3[0]:.1f} {p3[1]:.1f} Z' "
                        f"fill='#ffb627' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        g.append(f"<g opacity='{ra:.2f}'>{''.join(rays)}</g>")
    g.append(f"<circle cx='{SX}' cy='{SY}' r='{SR}' fill='#ffd93b' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='{SX - 40}' cy='{SY - 45}' r='{SR * 0.55:.0f}' fill='#ffe98a' opacity='0.7'/>")
    # cara del Sol
    g.append(ojo(SX - 42, SY - 18, 20, blink, look))
    g.append(ojo(SX + 30, SY - 18, 20, blink, look))
    g.append(f"<circle cx='{SX - 72}' cy='{SY + 22}' r='15' fill='#ff8a5b' opacity='0.6'/>")
    g.append(f"<circle cx='{SX + 62}' cy='{SY + 22}' r='15' fill='#ff8a5b' opacity='0.6'/>")
    g.append(f"<path d='M{SX - 30} {SY + 30} Q{SX - 6} {SY + 56} {SX + 18} {SY + 30}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    return "".join(g)


def luna(t, c, tot):
    mx, my = moon_pos(t)
    blink = 1.0 if ((t + 1.1) % 3.2) > 0.13 else 0.12
    col = mix("#dfe3ee", "#2c3150", seg(c, 0.05, 0.6))
    crat = mix("#bcc3d6", "#383e62", seg(c, 0.05, 0.6))
    edge = mix(INK, "#fff6d8", tot)
    wob = 4 * math.sin(t * 2.2)
    g = [f"<g transform='translate({mx:.1f},{my:.1f}) rotate({wob:.1f})'>"]
    g.append(f"<circle r='{MR}' fill='{col}' stroke='{edge}' stroke-width='{LW}'/>")
    for cx, cy, r in ((-62, -60, 22), (58, -70, 14), (70, 52, 24), (-70, 58, 13), (8, 88, 11)):
        g.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{crat}' stroke='{mix('#9aa2b8', '#232842', seg(c, 0.05, 0.6))}' stroke-width='5'/>")
    look = lerp(10, 4, seg(t, 4, 6))
    g.append(ojo(-34, -10, 21, blink, look, iris="#2a1a14"))
    g.append(ojo(36, -10, 21, blink, look, iris="#2a1a14"))
    # boca: sonrisa que se abre en "¡oh!" en la revelación
    if tot < 0.5:
        g.append(f"<path d='M-26 38 Q2 64 30 38' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='2' cy='48' rx='16' ry='20' fill='#5a1f2a' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='-66' cy='24' r='13' fill='#ff9bb0' opacity='{0.55 * (1 - 0.6 * c):.2f}'/>")
    g.append(f"<circle cx='70' cy='24' r='13' fill='#ff9bb0' opacity='{0.55 * (1 - 0.6 * c):.2f}'/>")
    g.append("</g>")
    return "".join(g)


def nina(t, dark):
    """Niña original sentada en la colina con gafas de eclipse, mirando arriba."""
    x, y = 250, 1640
    tilt = -8 + 3 * math.sin(t * 1.6)
    swing = 10 * math.sin(t * 3)
    skin = mix("#f2c39b", "#6e5a6a", dark)
    shirt = mix("#ff5d73", "#5a3356", dark)
    pants = mix("#3d6fd6", "#25305a", dark)
    hair = mix("#6b3b22", "#2b1c22", dark)
    g = [f"<g transform='translate({x},{y})'>"]
    g.append(f"<ellipse cx='0' cy='118' rx='120' ry='18' fill='#000' opacity='0.18'/>")
    # piernas
    for dx, sw in ((-30, swing), (22, -swing)):
        g.append(f"<g transform='translate({dx},70) rotate({sw:.1f})'><rect x='-17' y='0' width='34' height='70' rx='14' fill='{pants}' stroke='{INK}' stroke-width='7'/>"
                 f"<ellipse cx='6' cy='74' rx='26' ry='15' fill='#ffffff' stroke='{INK}' stroke-width='7'/></g>")
    # cuerpo
    g.append(f"<path d='M-62 85 Q-66 -10 0 -18 Q66 -10 62 85 Z' fill='{shirt}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # brazo señalando al cielo
    arm = -150 + 8 * math.sin(t * 2.5)
    g.append(f"<g transform='translate(40,5) rotate({arm:.1f})'><rect x='-14' y='0' width='28' height='92' rx='14' fill='{shirt}' stroke='{INK}' stroke-width='7'/>"
             f"<circle cx='0' cy='100' r='18' fill='{skin}' stroke='{INK}' stroke-width='7'/></g>")
    # cabeza
    g.append(f"<g transform='translate(0,-70) rotate({tilt:.1f})'>")
    g.append(f"<circle r='66' fill='{skin}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-66 -6 Q-70 -78 0 -74 Q72 -76 66 -6 Q40 -46 -4 -40 Q-40 -44 -66 -6 Z' fill='{hair}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<circle cx='-62' cy='-30' r='20' fill='{hair}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='62' cy='-30' r='20' fill='{hair}' stroke='{INK}' stroke-width='7'/>")
    # gafas de eclipse
    g.append(f"<rect x='-54' y='-18' width='108' height='34' rx='12' fill='#1d1d2b' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<line x1='-4' y1='-14' x2='4' y2='-14' stroke='#555' stroke-width='4'/>")
    g.append(f"<rect x='-46' y='-12' width='28' height='8' rx='4' fill='#6c6c8a' opacity='0.8'/>")
    g.append(f"<path d='M-14 34 Q0 46 14 34' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g></g>")
    return "".join(g)


def frame(t):
    c = cobertura(t)
    tot = seg(t, REVELACION - 0.05, REVELACION + 0.25)
    dark = clamp(0.75 * seg(c, 0.4, 0.97) + 0.25 * tot)
    top = mix("#4fa8ff", "#070b24", dark)
    mid = mix("#8fd0ff", "#141a42", dark)
    low = mix("#ffe2b0", "#2c2758", dark)
    s = ["<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='sunglow'><stop offset='0.35' stop-color='#fff3b0' stop-opacity='{0.75 * (1 - c):.3f}'/>"
         f"<stop offset='1' stop-color='#ffd36b' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='corona'><stop offset='0.42' stop-color='#ffffff' stop-opacity='{0.95 * tot:.3f}'/>"
         f"<stop offset='0.6' stop-color='#dff0ff' stop-opacity='{0.6 * tot:.3f}'/>"
         f"<stop offset='1' stop-color='#7fb4ff' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.2 * seg(t, REVELACION, REVELACION + 1.0)
    s.append(f"<g transform='translate({SX},{SY}) scale({z:.4f}) translate({-SX},{-SY})'>")
    # estrellas al oscurecer
    st = seg(dark, 0.55, 1.0)
    for x, y, r, ph in STARS:
        a = st * (0.55 + 0.45 * math.sin(t * 3 + ph))
        if a > 0.02:
            s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # nubecitas tranquilas
    for i, (cx, cy, sc) in enumerate([(160, 820, 1.0), (760, 930, 1.25), (420, 640, 0.8)]):
        dx = (t * 10 * (1 + 0.3 * i) + cx) % 1400 - 250
        col = mix("#ffffff", "#3b3f6e", dark)
        s.append(f"<g transform='translate({dx:.0f},{cy}) scale({sc})' opacity='0.9'>"
                 f"<path d='M0 50 Q10 0 70 12 Q100 -30 160 6 Q220 -8 236 50 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # pájaros que cruzan (de día)
    for i in range(3):
        bx = -80 + t * 120 + i * 70
        by = 1010 + i * 26 + 8 * math.sin(t * 6 + i)
        f = 14 * math.sin(t * 12 + i)
        if bx < W + 50 and dark < 0.7:
            s.append(f"<path d='M{bx - 24:.0f} {by - f:.0f} Q{bx - 10:.0f} {by - 8:.0f} {bx:.0f} {by:.0f} Q{bx + 10:.0f} {by - 8:.0f} {bx + 24:.0f} {by - f:.0f}' "
                     f"fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' opacity='{1 - dark:.2f}'/>")
    # corona del eclipse (detrás de la Luna)
    if tot > 0.01:
        streams = []
        for a, k in CORONA:
            ang = math.radians(a + t * 6)
            l = MR + (90 + 70 * k) * tot
            w = 0.22
            p1 = (SX + MR * math.cos(ang - w), SY + MR * math.sin(ang - w))
            p2 = (SX + l * math.cos(ang), SY + l * math.sin(ang))
            p3 = (SX + MR * math.cos(ang + w), SY + MR * math.sin(ang + w))
            streams.append(f"<path d='M{p1[0]:.1f} {p1[1]:.1f} Q{(p1[0] + p2[0]) / 2:.1f} {(p1[1] + p2[1]) / 2:.1f} {p2[0]:.1f} {p2[1]:.1f} "
                           f"Q{(p3[0] + p2[0]) / 2:.1f} {(p3[1] + p2[1]) / 2:.1f} {p3[0]:.1f} {p3[1]:.1f} Z' fill='#eaf4ff'/>")
        s.append(f"<g opacity='{0.75 * tot:.2f}'>{''.join(streams)}</g>")
        s.append(f"<circle cx='{SX}' cy='{SY}' r='{MR + 230 * tot:.0f}' fill='url(#corona)'/>")
    s.append(sol(t, c))
    s.append(luna(t, c, tot))
    # anillo de diamante: destello justo al taparse
    dia = seg(t, REVELACION - 0.25, REVELACION) * (1 - seg(t, REVELACION + 0.1, REVELACION + 0.7))
    if dia > 0.01:
        dx, dy = SX + MR * math.cos(math.radians(-40)), SY + MR * math.sin(math.radians(-40))
        rr = 30 + 50 * dia
        s.append(f"<circle cx='{dx:.0f}' cy='{dy:.0f}' r='{rr * 1.8:.0f}' fill='#ffffff' opacity='{0.35 * dia:.2f}'/>")
        s.append(f"<path d='M{dx:.0f} {dy - rr * 1.6:.0f} L{dx + 12:.0f} {dy - 12:.0f} L{dx + rr * 1.6:.0f} {dy:.0f} L{dx + 12:.0f} {dy + 12:.0f} "
                 f"L{dx:.0f} {dy + rr * 1.6:.0f} L{dx - 12:.0f} {dy + 12:.0f} L{dx - rr * 1.6:.0f} {dy:.0f} L{dx - 12:.0f} {dy - 12:.0f} Z' fill='#ffffff' opacity='{dia:.2f}'/>")
    # colinas
    h1 = mix("#7cc96b", "#1f3a3a", dark); h2 = mix("#5fb35a", "#1a3132", dark); h3 = mix("#4a9e4c", "#152a2b", dark)
    s.append(f"<path d='M0 1440 Q240 1360 520 1430 T1080 1400 L1080 1920 L0 1920 Z' fill='{h1}' stroke='{INK}' stroke-width='{LW}'/>")
    # arbolitos lejanos
    for tx, ts in ((860, 1.0), (960, 0.8), (120, 0.85)):
        ty = 1420
        sway = 3 * math.sin(t * 2 + tx)
        s.append(f"<g transform='translate({tx},{ty}) scale({ts}) rotate({sway:.1f})'>"
                 f"<rect x='-10' y='-10' width='20' height='60' fill='{mix('#8a5a33', '#2a2026', dark)}' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='0' cy='-50' r='52' fill='{mix('#3f9b4a', '#173030', dark)}' stroke='{INK}' stroke-width='7'/></g>")
    s.append(f"<path d='M0 1560 Q300 1490 600 1550 T1080 1530 L1080 1920 L0 1920 Z' fill='{h2}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 1690 Q260 1620 560 1680 T1080 1660 L1080 1920 L0 1920 Z' fill='{h3}' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, sc, ph in TUFTS:
        sw = 6 * math.sin(t * 3 + ph)
        s.append(f"<path d='M{x - 14 * sc:.0f} {y:.0f} Q{x - 10 * sc + sw:.0f} {y - 30 * sc:.0f} {x - 4 * sc + sw * 1.5:.0f} {y - 40 * sc:.0f} "
                 f"M{x:.0f} {y:.0f} Q{x + sw:.0f} {y - 36 * sc:.0f} {x + 4 * sc + sw * 1.6:.0f} {y - 50 * sc:.0f} "
                 f"M{x + 14 * sc:.0f} {y:.0f} Q{x + 12 * sc + sw:.0f} {y - 28 * sc:.0f} {x + 18 * sc + sw * 1.4:.0f} {y - 38 * sc:.0f}' "
                 f"fill='none' stroke='{mix('#2f7a35', '#0f2020', dark)}' stroke-width='6' stroke-linecap='round'/>")
    for x, y, col in FLOWERS:
        sw = 4 * math.sin(t * 2.5 + x)
        cc = mix(col, "#3a3550", dark)
        s.append(f"<g transform='translate({x},{y}) rotate({sw:.1f})'><line x1='0' y1='0' x2='0' y2='-46' stroke='{INK}' stroke-width='6'/>"
                 + "".join(f"<circle cx='{14 * math.cos(math.radians(a)):.1f}' cy='{-52 + 14 * math.sin(math.radians(a)):.1f}' r='11' fill='{cc}' stroke='{INK}' stroke-width='4'/>" for a in range(0, 360, 72))
                 + f"<circle cx='0' cy='-52' r='9' fill='{mix('#ffd23f', '#4a4430', dark)}' stroke='{INK}' stroke-width='4'/></g>")
    s.append(nina(t, dark))
    s.append("</g>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            + "".join(s) + "</svg>")
