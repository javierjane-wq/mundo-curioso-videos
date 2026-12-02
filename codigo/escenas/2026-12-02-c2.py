"""2026-12-02-c2 · Física cotidiana: un globo con aire explota sobre una vela; uno lleno de agua NO,
porque el agua absorbe el calor y la goma no llega a quemarse (ANU, Questacon, UCSB Physics Circus).

0-2,5 s  globo rojo (con aire) cae en el aro del soporte, sobre la vela encendida
2,5-4,6  la llama lo calienta: se asusta, tiembla y ¡PUM! (3,7 s)
4,6-7,4  cae un globo azul lleno de agua (se ve el agua moverse dentro); la llama lo toca, suda…
7,4      REVELACION: no explota; sonríe, halo azul fresco, destellos y zoom
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.4
MUSICA = 5

rng = np.random.default_rng(12)
MOTES = [(rng.uniform(0, W), rng.uniform(300, 1900), rng.uniform(3, 7), rng.uniform(15, 45), rng.uniform(0, 6.28)) for _ in range(32)]
SHREDS = [(rng.uniform(0, 6.28), rng.uniform(260, 520), rng.uniform(-200, 200), rng.uniform(18, 34)) for _ in range(14)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(230, 420), rng.uniform(0, 1)) for _ in range(12)]
BUBBLES = [(rng.uniform(-90, 90), rng.uniform(0, 1), rng.uniform(6, 13), rng.uniform(0.6, 1.2)) for _ in range(9)]

CX = 540          # centro del aro / la vela
RING_Y = 1362     # altura del aro
POP_T = 3.7
DROP2 = 4.6


def balloon_path(rx, ry, sag=0.0):
    """Globo visto de lado con el nudo arriba: casi redondo, algo más estrecho abajo (sag = peso)."""
    top = -ry
    bot = ry * (1 + 0.08 * sag)
    w2 = rx * (1 + 0.06 * sag)
    return (f"M0 {top:.1f} C{rx*0.62:.1f} {top:.1f} {w2:.1f} {-ry*0.55:.1f} {w2:.1f} {ry*0.05:.1f} "
            f"C{w2:.1f} {ry*0.55:.1f} {rx*0.55:.1f} {bot:.1f} 0 {bot:.1f} "
            f"C{-rx*0.55:.1f} {bot:.1f} {-w2:.1f} {ry*0.55:.1f} {-w2:.1f} {ry*0.05:.1f} "
            f"C{-w2:.1f} {-ry*0.55:.1f} {-rx*0.62:.1f} {top:.1f} 0 {top:.1f} Z")


def face(t, mood, look=0.0):
    """mood: 0 tranquilo, 1 asustado, 2 feliz."""
    blink = 0.12 if ((t + 1.3) % 2.7) < 0.12 else 1.0
    g = []
    r_eye = 30 if mood != 1 else 34
    for ex in (-52, 52):
        g.append(f"<ellipse cx='{ex}' cy='-30' rx='{r_eye}' ry='{r_eye*1.15*blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            pr = 15 if mood != 1 else 11
            g.append(f"<circle cx='{ex + look:.1f}' cy='{-26 + (6 if mood == 1 else 0)}' r='{pr}' fill='{INK}'/>"
                     f"<circle cx='{ex + look - 5:.1f}' cy='{-32 + (6 if mood == 1 else 0)}' r='5' fill='#fff'/>")
    if mood == 0:
        g.append(f"<path d='M-34 36 Q0 62 34 36' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    elif mood == 1:
        g.append(f"<ellipse cx='0' cy='50' rx='20' ry='26' fill='#6b1f24' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<path d='M-80 -78 L-30 -66 M80 -78 L30 -66' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-46 28 Q0 90 46 28 Z' fill='#6b1f24' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M-22 58 Q0 70 22 58 Q0 80 -22 58 Z' fill='#ff7d8a'/>")
    # mofletes
    g.append("<ellipse cx='-88' cy='18' rx='20' ry='12' fill='#ff8fa0' opacity='0.55'/>"
             "<ellipse cx='88' cy='18' rx='20' ry='12' fill='#ff8fa0' opacity='0.55'/>")
    return "".join(g)


def air_balloon(t):
    if t >= POP_T:
        return ""
    # cae al aro con rebote
    k = seg(t, 0, 0.8)
    y = lerp(560, 1240, k) + (-28 * math.sin(math.pi * clamp((t - 0.8) / 0.5)) if t > 0.8 else 0)
    heat = seg(t, 2.4, POP_T)
    shake = 9 * heat * math.sin(t * 70)
    grow = 1 + 0.06 * heat + 0.02 * math.sin(t * 2.5)
    rot = 4 * math.sin(t * 2.2) * (1 - heat)
    col = mix("#ff4d5e", "#ff7a3d", heat)
    mood = 1 if t > 2.6 else 0
    g = [f"<g transform='translate({CX + shake:.1f},{y:.1f}) rotate({rot:.1f}) scale({grow:.3f})'>"]
    g.append(f"<path d='M-14 -176 L14 -176 L22 -150 L-22 -150 Z' fill='{mix('#d8323f', '#e05c2a', heat)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='{balloon_path(160, 160)}' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-95 -95 Q-120 -40 -110 10' fill='none' stroke='#fff' stroke-width='16' stroke-linecap='round' opacity='0.55'/>")
    # zona caliente abajo
    if heat > 0:
        g.append(f"<ellipse cx='0' cy='140' rx='{60*heat:.0f}' ry='{24*heat:.0f}' fill='#ffd23f' opacity='{0.7*heat:.2f}'/>")
    g.append(face(t, mood))
    if mood == 1:
        for i, (sx, sy) in enumerate(((-140, -90), (140, -60))):
            ph = (t * 1.6 + i * 0.5) % 1
            g.append(f"<path d='M{sx} {sy + ph*40:.0f} q-12 22 0 30 q12 -8 0 -30 Z' fill='#bfe9ff' stroke='{INK}' stroke-width='4' opacity='{1-ph:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def pop(t):
    if not (POP_T <= t < POP_T + 0.9):
        return ""
    k = (t - POP_T) / 0.9
    g = []
    y0 = 1240
    a = 1 - ease(k)
    # estallido
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        r = (240 if i % 2 == 0 else 120) * (0.6 + 0.8 * ease(min(1, k * 2.5)))
        pts.append(f"{CX + r*math.cos(ang):.0f},{y0 + r*math.sin(ang):.0f}")
    g.append(f"<polygon points='{' '.join(pts)}' fill='#fff3b0' stroke='{INK}' stroke-width='8' stroke-linejoin='round' opacity='{a:.2f}'/>")
    g.append(f"<circle cx='{CX}' cy='{y0}' r='{90 + 80*k:.0f}' fill='#ffd23f' opacity='{0.8*a:.2f}'/>")
    # trocitos de goma
    for ang, dist, rot, sz in SHREDS:
        d = dist * ease(min(1, k * 1.6))
        x = CX + d * math.cos(ang); y = y0 + d * math.sin(ang) + 260 * k * k
        g.append(f"<path d='M{-sz} 0 Q0 {-sz*0.8:.0f} {sz} 0 Q0 {sz*0.4:.0f} {-sz} 0 Z' fill='#ff4d5e' stroke='{INK}' stroke-width='5' "
                 f"transform='translate({x:.0f},{y:.0f}) rotate({rot*k:.0f})' opacity='{a:.2f}'/>")
    return "".join(g)


def water_balloon(t):
    if t < DROP2:
        return ""
    k = seg(t, DROP2, DROP2 + 0.7)
    land = DROP2 + 0.7
    y = lerp(380, 1244, k)
    sq = 0.0
    if t > land:
        y += -22 * math.sin(math.pi * clamp((t - land) / 0.45))
        sq = 0.12 * math.exp(-(t - land) * 5) * math.sin((t - land) * 22)
    rev = seg(t, REVELACION, REVELACION + 0.5)
    scared = DROP2 + 1.0 < t < REVELACION
    mood = 2 if t >= REVELACION else (1 if scared else 0)
    wob = 4 * math.sin(t * 2.4)
    sx = 1 + sq + 0.05 * rebote(t, REVELACION, 0.6) * 0
    big = 1 + 0.08 * math.sin(math.pi * clamp((t - REVELACION) / 0.6))
    g = [f"<g transform='translate({CX:.1f},{y:.1f}) rotate({wob:.1f}) scale({(1+sq)*big:.3f},{(1-sq)*big:.3f})'>"]
    g.append(f"<path d='M-14 -176 L14 -176 L22 -150 L-22 -150 Z' fill='#2f7fd8' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    body = balloon_path(160, 160, sag=1.0)
    g.append(f"<clipPath id='wb'><path d='{body}'/></clipPath>")
    g.append(f"<path d='{body}' fill='#7cc6ff'/>")
    # agua dentro (ola que se mueve)
    lvl = -95 + 6 * math.sin(t * 3)
    wave = " ".join(f"L{x} {lvl + 12*math.sin(x/40 + t*5):.1f}" for x in range(-180, 181, 20))
    g.append(f"<g clip-path='url(#wb)'><path d='M-180 {lvl:.1f} {wave} L180 200 L-180 200 Z' fill='{mix('#2c8be8', '#38b6ff', rev)}'/>")
    for bx, ph, br, sp in BUBBLES:
        yy = 160 - ((t * sp * 0.5 + ph) % 1) * 230
        g.append(f"<circle cx='{bx + 8*math.sin(t*3+ph*6):.0f}' cy='{yy:.0f}' r='{br:.0f}' fill='none' stroke='#e6f6ff' stroke-width='4' opacity='0.8'/>")
    g.append("</g>")
    g.append(f"<path d='{body}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-95 -95 Q-120 -40 -110 10' fill='none' stroke='#fff' stroke-width='16' stroke-linecap='round' opacity='0.6'/>")
    g.append(face(t, mood, look=0))
    if scared:
        for i, (sx2, sy) in enumerate(((-145, -90), (145, -60))):
            ph = (t * 1.6 + i * 0.5) % 1
            g.append(f"<path d='M{sx2} {sy + ph*40:.0f} q-12 22 0 30 q12 -8 0 -30 Z' fill='#bfe9ff' stroke='{INK}' stroke-width='4' opacity='{1-ph:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def flame(t, boost=0.0):
    fl = 1 + 0.08 * math.sin(t * 17) + 0.05 * math.sin(t * 29 + 1) + boost
    sw = 5 * math.sin(t * 11)
    base = 1500
    h = 130 * fl
    g = [f"<g transform='translate({CX},{base})'>"]
    g.append(f"<circle cx='0' cy='-50' r='{110*fl:.0f}' fill='url(#fglow)'/>")
    g.append(f"<path d='M0 0 C-44 -10 -40 {-h*0.5:.0f} {sw:.1f} {-h:.0f} C40 {-h*0.5:.0f} 44 -10 0 0 Z' fill='#ff8a1f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<path d='M0 -6 C-24 -12 -20 {-h*0.4:.0f} {sw*0.6:.1f} {-h*0.72:.0f} C20 {-h*0.4:.0f} 24 -12 0 -6 Z' fill='#ffe066'/>")
    g.append("<ellipse cx='0' cy='-14' rx='9' ry='14' fill='#5fb8ff' opacity='0.8'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.7)
    wall_top = mix("#ffe2b8", "#cdeeff", rev)
    wall_bot = mix("#ffc98f", "#9fd8ff", rev)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_top}'/><stop offset='1' stop-color='{wall_bot}'/></linearGradient>"
            "<radialGradient id='fglow'><stop offset='0' stop-color='#ffd25e' stop-opacity='0.75'/><stop offset='1' stop-color='#ffb040' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='cool'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.9*rev:.3f}'/><stop offset='0.4' stop-color='#8fe0ff' stop-opacity='{0.75*rev:.3f}'/>"
            f"<stop offset='1' stop-color='#3aa0ff' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='warm'><stop offset='0' stop-color='#ffb347' stop-opacity='0.35'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#wall)'/>"]
    # papel pintado tranquilo (rayas suaves)
    for x in range(0, W + 1, 120):
        s.append(f"<rect x='{x}' y='0' width='60' height='1150' fill='#ffffff' opacity='0.13'/>")
    # zoom de cámara en la revelación
    z = 1 + 0.14 * seg(t, REVELACION, 9.8)
    shake = 10 * math.sin(t * 60) * (1 - clamp((t - POP_T) / 0.4)) if POP_T <= t < POP_T + 0.4 else 0
    s.append(f"<g transform='translate({CX + shake:.1f},{1250 - 90*seg(t, 8.0, 8.6):.1f}) scale({z:.4f}) translate({-CX:.1f},-1250)'>")
    # zócalo de madera
    s.append(f"<rect x='-20' y='1150' width='{W+40}' height='660' fill='{mix('#c9895a', '#9fb8c9', rev*0.5)}' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(40, W, 180):
        s.append(f"<rect x='{x}' y='1200' width='130' height='540' rx='14' fill='none' stroke='{mix('#a8693d', '#7f9db3', rev*0.5)}' stroke-width='8'/>")
    # halo cálido de la vela y halo fresco de la revelación
    s.append(f"<circle cx='{CX}' cy='1440' r='480' fill='url(#warm)'/>")
    s.append(f"<circle cx='{CX}' cy='1250' r='{lerp(240, 640, rev):.0f}' fill='url(#cool)'/>")
    # mesa
    s.append(f"<rect x='-20' y='1800' width='{W+40}' height='160' fill='#8a4f2c' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-20' y='1790' width='{W+40}' height='40' rx='10' fill='#b56d3f' stroke='{INK}' stroke-width='{LW}'/>")
    for y in (1870, 1905):
        s.append(f"<path d='M0 {y} Q270 {y-14} 540 {y} T1080 {y}' fill='none' stroke='#6e3b20' stroke-width='6'/>")
    s.append("<g transform='translate(540,1800) scale(1.2) translate(-540,-1700)'>")
    # soporte de laboratorio: base, varilla, brazo y aro (parte trasera)
    s.append(f"<rect x='770' y='1665' width='230' height='34' rx='10' fill='#5a6472' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='862' y='1180' width='26' height='495' rx='8' fill='#c9ced6' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='{CX + 110}' y='{RING_Y - 13}' width='{875 - CX - 110}' height='22' rx='8' fill='#c9ced6' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='846' y='{RING_Y - 26}' width='58' height='48' rx='10' fill='#5a6472' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M{CX-112} {RING_Y} A112 26 0 0 1 {CX+112} {RING_Y}' fill='none' stroke='{INK}' stroke-width='18'/>"
             f"<path d='M{CX-112} {RING_Y} A112 26 0 0 1 {CX+112} {RING_Y}' fill='none' stroke='#9aa3ad' stroke-width='8'/>")
    # vela (detrás del globo para que la llama lo toque por abajo)
    s.append(f"<rect x='{CX-48}' y='1500' width='96' height='190' rx='12' fill='#fff6e6' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M{CX-48} 1520 q20 18 30 0 q10 24 26 4 q14 16 40 -4' fill='none' stroke='#f0dcc0' stroke-width='8'/>")
    s.append(f"<ellipse cx='{CX}' cy='1692' rx='110' ry='22' fill='#e3a53c' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<line x1='{CX}' y1='1500' x2='{CX}' y2='1478' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    boost = 0.25 * math.exp(-(t - POP_T) * 6) if t >= POP_T else 0
    s.append(flame(t, boost))
    # globos
    s.append(air_balloon(t))
    s.append(water_balloon(t))
    # aro (parte delantera, por encima del globo)
    s.append(f"<path d='M{CX-112} {RING_Y} A112 26 0 0 0 {CX+112} {RING_Y}' fill='none' stroke='{INK}' stroke-width='18'/>"
             f"<path d='M{CX-112} {RING_Y} A112 26 0 0 0 {CX+112} {RING_Y}' fill='none' stroke='#c9ced6' stroke-width='8'/>")
    s.append(pop(t))
    # destellos de la revelación
    if t > REVELACION:
        for ang, dist, ph in SPARK:
            a = ang + (t - REVELACION) * 0.6
            d = dist * (0.7 + 0.3 * ease(clamp((t - REVELACION) / 0.6)))
            x = CX + d * math.cos(a); y = 1240 + d * math.sin(a) * 0.9
            sc = rev * (0.6 + 0.4 * math.sin(t * 6 + ph * 6))
            s.append(f"<path d='M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7 Z' fill='#fff7c2' stroke='{INK}' stroke-width='4' "
                     f"transform='translate({x:.0f},{y:.0f}) scale({sc:.2f})'/>")
    s.append("</g>")
    s.append("</g>")
    # motas de luz flotando
    for px, py, pr, sp, ph in MOTES:
        yy = (py - t * sp) % 1600 + 300
        s.append(f"<circle cx='{px + 18*math.sin(t + ph):.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='{mix('#fff1c9', '#e8f8ff', rev)}' opacity='0.5'/>")
    s.append("</svg>")
    return "".join(s)
