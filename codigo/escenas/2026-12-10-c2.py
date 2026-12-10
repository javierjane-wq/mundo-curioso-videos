"""Con muy poca luz el ojo no ve colores: un niño en un jardín al anochecer y todo se vuelve gris.

Dato: en la oscuridad dominan los bastones de la retina, que no distinguen colores; los conos
(color) necesitan luz intensa. Por eso de noche los colores se apagan a gris
(Live Science «Why can't we see colors well in the dark?»; Cleveland Clinic «Night vision»).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.4    # el jardín pierde el color de golpe: golpe musical
MUSICA = 5

rng = np.random.default_rng(12)
STARS = [(rng.uniform(0, W), rng.uniform(60, 1250), rng.uniform(2.5, 6), rng.uniform(0, 6.28)) for _ in range(75)]
FLORES = [  # x, y base, color, altura, tipo
    (70, 1700, "#ff3b4e", 150, 0), (170, 1760, "#ffd23f", 120, 1), (650, 1690, "#4d7cff", 140, 1),
    (760, 1770, "#ff3b4e", 125, 0), (860, 1700, "#b35cff", 150, 1), (980, 1760, "#ff8a1f", 130, 0),
    (560, 1800, "#ff5fb0", 110, 1), (1040, 1680, "#ffd23f", 120, 1), (280, 1840, "#4d7cff", 95, 1),
    (900, 1860, "#ff3b4e", 95, 1), (20, 1850, "#b35cff", 100, 0),
]


def flor(x, y, col, h, tipo, t):
    sw = 6 * math.sin(t * 2.2 + x * 0.03)
    tx, ty = x + sw, y - h
    g = [f"<path d='M{x} {y} Q{x + sw * 0.4:.1f} {y - h / 2:.1f} {tx:.1f} {ty:.1f}' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>",
         f"<path d='M{x} {y} Q{x + sw * 0.4:.1f} {y - h / 2:.1f} {tx:.1f} {ty:.1f}' fill='none' stroke='#3fae4a' stroke-width='8' stroke-linecap='round'/>",
         f"<path d='M{x} {y - h * 0.35:.1f} q30 -30 52 -8 q-26 22 -52 8 Z' fill='#4cc35a' stroke='{INK}' stroke-width='5'/>"]
    if tipo == 0:   # tulipán
        g.append(f"<path d='M{tx - 34:.1f} {ty - 50:.1f} L{tx - 17:.1f} {ty - 28:.1f} L{tx:.1f} {ty - 56:.1f} L{tx + 17:.1f} {ty - 28:.1f} "
                 f"L{tx + 34:.1f} {ty - 50:.1f} Q{tx + 38:.1f} {ty + 8:.1f} {tx:.1f} {ty + 8:.1f} Q{tx - 38:.1f} {ty + 8:.1f} {tx - 34:.1f} {ty - 50:.1f} Z' "
                 f"fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    else:           # margarita de 5 pétalos
        for a in range(0, 360, 72):
            r = math.radians(a + t * 20)
            g.append(f"<circle cx='{tx + 26 * math.cos(r):.1f}' cy='{ty - 20 + 26 * math.sin(r):.1f}' r='22' fill='{col}' stroke='{INK}' stroke-width='5'/>")
        g.append(f"<circle cx='{tx:.1f}' cy='{ty - 20:.1f}' r='16' fill='#ffcf33' stroke='{INK}' stroke-width='5'/>")
    return "".join(g)


def mariposa(t, k):
    """Mariposa original que revolotea por el jardín."""
    x = (lerp(-100, 1180, ((t * 0.11 + k * 0.45) % 1.0)))
    y = 1250 + 90 * math.sin(t * 1.7 + k * 2) + k * 80
    ap = 0.25 + 0.75 * abs(math.sin(t * 11 + k))
    c1, c2 = (("#ff8a1f", "#ffd23f"), ("#2fb6ff", "#b35cff"))[k]
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({10 * math.sin(t * 3 + k):.1f})'>"
            f"<g transform='scale({ap:.3f},1)'>"
            f"<path d='M0 0 Q-50 -60 -62 -12 Q-58 14 0 0 Z' fill='{c1}' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M0 0 Q50 -60 62 -12 Q58 14 0 0 Z' fill='{c1}' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M0 4 Q-40 40 -30 8 Z' fill='{c2}' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M0 4 Q40 40 30 8 Z' fill='{c2}' stroke='{INK}' stroke-width='5'/></g>"
            f"<ellipse cx='0' cy='4' rx='6' ry='20' fill='{INK}'/></g>")


def nino(t, rev):
    """Niño original: entra caminando con un globo rojo y mira el jardín."""
    x = lerp(30, 400, seg(t, 0, 2.0))
    andando = t < 2.05
    paso = math.sin(t * 12) if andando else 0
    bob = 8 * abs(math.sin(t * 12)) if andando else 3 * math.sin(t * 2.4)
    blink = 0.12 if ((t + 1.3) % 2.7) < 0.12 and rev < 0.5 else 1.0
    ojo = 1 + 0.25 * rev              # abre mucho los ojos en la revelación
    mira = lerp(0, 8, seg(t, 2.6, 3.4)) - lerp(0, 14, seg(t, 5.2, 6.0))   # mira las flores y luego el cielo
    miray = lerp(0, -10, seg(t, 5.2, 6.0))
    g = [f"<g transform='translate({x:.1f},{1560 - bob:.1f})'>",
         f"<ellipse cx='0' cy='{262 + bob:.1f}' rx='120' ry='20' fill='#000' opacity='0.2'/>"]
    # piernas
    for lado, s in ((-1, paso), (1, -paso)):
        g.append(f"<g transform='translate({lado * 38},120) rotate({22 * s:.1f})'>"
                 f"<rect x='-24' y='0' width='48' height='118' rx='16' fill='#2f5fb3' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M-30 112 Q-32 142 0 142 L36 142 Q48 126 24 112 Z' fill='#e8423f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    # brazo izquierdo (saluda / se balancea)
    br = -20 * paso if andando else 10 * math.sin(t * 2.6) - 40 * rev
    g.append(f"<g transform='translate(-88,20) rotate({br + 18:.1f})'>"
             f"<rect x='-20' y='0' width='40' height='120' rx='18' fill='#f5c9a0' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='-22' y='-4' width='44' height='46' rx='16' fill='#34c27a' stroke='{INK}' stroke-width='7'/></g>")
    # cuerpo (camiseta)
    g.append(f"<path d='M-95 140 L-100 30 Q-100 -20 -50 -24 L50 -24 Q100 -20 100 30 L95 140 Z' fill='#34c27a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<circle cx='0' cy='55' r='26' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    # brazo derecho levantado con el cordel del globo
    g.append(f"<g transform='translate(88,10) rotate(-125)'>"
             f"<rect x='-20' y='0' width='40' height='118' rx='18' fill='#f5c9a0' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='-22' y='-4' width='44' height='46' rx='16' fill='#34c27a' stroke='{INK}' stroke-width='7'/></g>")
    # cabeza
    g.append(f"<g transform='translate(0,-135)'>")
    for ex in (-104, 104):
        g.append(f"<circle cx='{ex}' cy='10' r='26' fill='#f5c9a0' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='0' cy='0' r='108' fill='#f5c9a0' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-106 -10 Q-112 -110 0 -112 Q112 -110 106 -10 Q80 -60 30 -58 Q40 -80 10 -88 Q0 -62 -40 -60 Q-90 -58 -106 -10 Z' "
             f"fill='#6b3b1f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-6 -110 Q-20 -150 14 -146 Q4 -132 10 -112' fill='#6b3b1f' stroke='{INK}' stroke-width='7'/>")
    for ex in (-40, 40):
        g.append(f"<g transform='translate({ex},10) scale({ojo:.3f},{blink * ojo:.3f})'>"
                 f"<ellipse rx='27' ry='33' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{mira:.1f}' cy='{4 + miray:.1f}' r='16' fill='#5a3a22'/>"
                 f"<circle cx='{mira:.1f}' cy='{4 + miray:.1f}' r='8' fill='{INK}'/>"
                 f"<circle cx='{mira - 6:.1f}' cy='{-4 + miray:.1f}' r='6' fill='#fff'/></g>")
    for ex in (-70, 70):
        g.append(f"<ellipse cx='{ex}' cy='52' rx='18' ry='11' fill='#ff8f8f' opacity='0.7'/>")
    if rev < 0.5:
        g.append(f"<path d='M-30 58 Q0 86 30 58' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='0' cy='68' rx='{lerp(10, 18, rev):.1f}' ry='{lerp(12, 22, rev):.1f}' fill='#7a2a2a' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    # globo
    gx, gy = 205 + 12 * math.sin(t * 1.9), -310 + 10 * math.sin(t * 2.7)
    hx, hy = 88 + 118 * math.sin(math.radians(150)), 10 - 118 * math.cos(math.radians(150))
    hx, hy = 185, -58
    g.append(f"<path d='M{hx:.1f} {hy:.1f} Q{(hx + gx) / 2 + 30:.1f} {(hy + gy) / 2:.1f} {gx:.1f} {gy + 92:.1f}' fill='none' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='{gx:.1f}' cy='{gy:.1f}' rx='74' ry='88' fill='#ff2d3f' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M{gx - 12:.1f} {gy + 86:.1f} L{gx + 12:.1f} {gy + 86:.1f} L{gx:.1f} {gy + 102:.1f} Z' fill='#ff2d3f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='{gx - 26:.1f}' cy='{gy - 34:.1f}' rx='16' ry='26' fill='#fff' opacity='0.6' transform='rotate(-25 {gx - 26:.1f} {gy - 34:.1f})'/>")
    g.append("</g>")
    return "".join(g), x


def frame(t):
    noche = seg(t, 4.4, 7.0)             # 0 = de día, 1 = de noche
    rev = seg(t, 7.2, 7.75)              # pérdida del color
    sat = lerp(1.0, 0.75, noche) * (1 - rev)
    top = mix(mix("#4fb3ff", "#ff9a5c", seg(t, 4.6, 5.8)), "#1b2350", seg(t, 5.8, 7.0))
    low = mix(mix("#bfe8ff", "#ffd08a", seg(t, 4.6, 5.8)), "#3a4a8a", seg(t, 5.8, 7.0))
    sun_y = lerp(820, 1450, seg(t, 3.8, 6.6)); sun_x = lerp(780, 860, seg(t, 3.8, 6.6))
    moon_y = lerp(1300, 860, seg(t, 5.6, 8.0))
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='luna'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.8'/><stop offset='1' stop-color='#fffbe0' stop-opacity='0'/></radialGradient>"
            f"<filter id='sat' filterUnits='userSpaceOnUse' x='0' y='0' width='{W}' height='{H}'><feColorMatrix color-interpolation-filters='sRGB' type='saturate' values='{sat:.3f}'/></filter>")
    s = []
    s.append(f"<rect width='{W}' height='{H}' fill='url(#sky)'/>")
    # estrellas
    for sx, sy, sr, ph in STARS:
        a = seg(t, 6.0, 7.4) * (0.55 + 0.45 * math.sin(t * 3 + ph))
        if a > 0.02:
            s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # sol y luna
    if sun_y < 1440:
        s.append(f"<circle cx='{sun_x:.0f}' cy='{sun_y:.0f}' r='{150 + 10 * math.sin(t * 3):.0f}' fill='#fff3b0' opacity='0.35'/>")
        s.append(f"<circle cx='{sun_x:.0f}' cy='{sun_y:.0f}' r='80' fill='{mix('#ffe14d', '#ff7a2f', seg(t, 4.6, 6.2))}' stroke='{INK}' stroke-width='{LW}'/>")
    if moon_y < 1290:
        s.append(f"<circle cx='860' cy='{moon_y:.0f}' r='{200 + 220 * rev:.0f}' fill='url(#luna)'/>")
        s.append(f"<circle cx='860' cy='{moon_y:.0f}' r='66' fill='#fff6cf' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<circle cx='838' cy='{moon_y - 14:.0f}' r='14' fill='#e8dca6'/><circle cx='880' cy='{moon_y + 18:.0f}' r='10' fill='#e8dca6'/>")
    # nubes
    for i, (cx, cy, sc) in enumerate([(160, 700, 1.3), (760, 560, 1.0), (420, 880, 0.9)]):
        dx = (t * 18 * (1 + i * 0.4)) % 1500 - 300
        col = mix("#ffffff", "#5a6aa8", noche)
        s.append(f"<g transform='translate({cx + dx - 300:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 60 Q0 10 50 20 Q70 -30 130 -5 Q170 -35 210 10 Q260 10 260 60 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    # colinas
    s.append(f"<path d='M0 1300 Q260 1180 520 1270 T1080 1230 L1080 1920 L0 1920 Z' fill='#5fbf5a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 1420 Q300 1350 640 1400 T1080 1380 L1080 2400 L0 2400 Z' fill='#4caf50' stroke='{INK}' stroke-width='{LW}'/>")
    # árbol con manzanas
    s.append(f"<rect x='905' y='1180' width='56' height='260' rx='14' fill='#8a5a33' stroke='{INK}' stroke-width='{LW}'/>")
    sway = 4 * math.sin(t * 1.6)
    s.append(f"<g transform='rotate({sway:.1f} 933 1300)'>")
    for cx, cy, r in ((860, 1150, 95), (1000, 1140, 100), (930, 1060, 110), (880, 1230, 70), (1000, 1230, 75)):
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#2f9e44' stroke='{INK}' stroke-width='{LW}'/>")
    for cx, cy, r in ((860, 1150, 95), (1000, 1140, 100), (930, 1060, 110), (880, 1230, 70), (1000, 1230, 75)):
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{r - LW}' fill='#2f9e44'/>")
    for ax, ay in ((880, 1110), (960, 1050), (1010, 1170), (900, 1220), (1030, 1240), (940, 1140)):
        s.append(f"<circle cx='{ax}' cy='{ay}' r='20' fill='#ff2d3f' stroke='{INK}' stroke-width='6'/>")
    s.append("</g>")
    # valla blanca
    for vx in range(-10, 1100, 70):
        s.append(f"<path d='M{vx} 1530 L{vx} 1450 L{vx + 22} 1425 L{vx + 44} 1450 L{vx + 44} 1530 Z' fill='#fff7ea' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(f"<rect x='-10' y='1470' width='1100' height='18' fill='#fff7ea' stroke='{INK}' stroke-width='6'/>")
    # césped delantero
    s.append(f"<path d='M0 1560 Q300 1520 600 1555 T1080 1540 L1080 2400 L0 2400 Z' fill='#6fd36a' stroke='{INK}' stroke-width='{LW}'/>")
    for fl in FLORES:
        if fl[0] < 300 or fl[0] > 520:
            s.append(flor(*fl, t))
    ninosvg, nx = nino(t, rev)
    s.append(ninosvg)
    for fl in FLORES:
        if 300 <= fl[0] <= 520:
            s.append(flor(*fl, t))
    for k in (0, 1):
        s.append(mariposa(t, k))
    # luciérnagas al anochecer
    for i in range(14):
        a = seg(t, 6.2, 7.2) * (0.5 + 0.5 * math.sin(t * 4 + i * 1.7))
        if a > 0.05:
            fx = (i * 83 + 40 * math.sin(t * 0.8 + i)) % 1080
            fy = 1250 + (i * 57) % 500 + 30 * math.sin(t * 1.3 + i)
            s.append(f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='9' fill='#eaff6a' opacity='{a:.2f}'/>")
    # oscuridad de la noche (dentro del filtro)
    s.append(f"<rect y='-800' width='{W}' height='{H + 1600}' fill='#0a1240' opacity='{0.38 * noche:.3f}'/>")
    # cámara: acercamiento a la cara del niño en la revelación
    kz = seg(t, 7.2, 8.4)
    z = 1 + 0.15 * kz + 0.04 * seg(t, 8.4, 10)
    dy = -256 * kz
    cuerpo = (f"<g filter='url(#sat)'><g transform='translate({nx:.1f},{1420 + dy:.1f}) scale({z:.4f}) translate({-nx:.1f},-1420)'>"
              + "".join(s) + "</g></g>")
    # destello en la revelación
    fl = clamp(1 - abs(t - 7.45) / 0.3)
    if fl > 0:
        cuerpo += f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.55 * fl:.3f}'/>"
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{cuerpo}</svg>")
