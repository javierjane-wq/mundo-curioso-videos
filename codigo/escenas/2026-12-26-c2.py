"""2026-12-26-c2 · Reflejo fótico del estornudo: al salir de un sitio oscuro a la luz del sol,
alrededor de 1 de cada 4 personas estornuda.

Un niño original sale de un túnel oscuro a un prado; una nube se aparta y el sol le da de lleno;
entorna los ojos, le pica la nariz, echa la cabeza atrás… y en la REVELACION: ¡estornudo!
(destello, estallido de luz detrás, gotitas y ráfagas, zoom a la cara).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.6
MUSICA = 5

SKIN = "#f6c39a"
SKIN_D = "#e5a57a"
HAIR = "#5a3320"
SHIRT = "#2fb7a6"
SHORTS = "#3c5aa8"

rng = np.random.default_rng(26)
GRASS = [(rng.uniform(0, W), rng.uniform(1640, 1910), rng.uniform(0.7, 1.3), rng.uniform(0, 6.28)) for _ in range(46)]
FLOWERS = [(rng.uniform(420, W - 20), rng.uniform(1660, 1890), rng.choice(["#ff6b8b", "#ffd23f", "#ffffff", "#b07cff"])) for _ in range(16)]
DROPS = [(rng.uniform(-0.75, 0.55), rng.uniform(260, 620), rng.uniform(7, 15)) for _ in range(26)]
TICKLE = [(rng.uniform(0, 6.28), rng.uniform(40, 80)) for _ in range(5)]


def star(cx, cy, r1, r2, n, rot):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        a = math.radians(rot) + math.pi * i / n
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


def nino(t, x, light):
    """Niño original (pelo castaño con remolino, camiseta turquesa). Origen en los pies."""
    walking = t < 2.45
    ph = t * 9.0
    bob = (-10 * abs(math.sin(ph))) if walking else 3 * math.sin(t * 2.2)
    sw = math.sin(ph) if walking else 0.0
    # cabeza: atrás al coger aire (5.2-7.5), golpe adelante en el estornudo
    back = seg(t, 5.2, 7.45)
    snap = seg(t, 7.45, 7.62) * (1 - seg(t, 8.0, 8.9))
    tilt = -13 * back * (1 - seg(t, 7.45, 7.6)) + 14 * snap
    inhale = back * (1 - seg(t, 7.45, 7.6))      # pecho se hincha
    shade = lambda c: mix(mix(c, "#1c1630", 0.45), c, light)
    s = [f"<g transform='translate({x:.1f},{1720 + bob:.1f}) scale(0.85)'>"]
    s.append("<ellipse cx='0' cy='4' rx='120' ry='20' fill='#000' opacity='0.22'/>")
    # piernas y zapatillas
    for side, k in ((-1, sw), (1, -sw)):
        lift = max(0, k) * 26
        lx = side * 34
        s.append(f"<path d='M{lx} -150 L{lx + k * 8:.1f} {-34 - lift:.1f}' stroke='{INK}' stroke-width='44' stroke-linecap='round'/>")
        s.append(f"<path d='M{lx} -150 L{lx + k * 8:.1f} {-34 - lift:.1f}' stroke='{shade(SKIN)}' stroke-width='28' stroke-linecap='round'/>")
        s.append(f"<ellipse cx='{lx + k * 8 + side * 10:.1f}' cy='{-18 - lift:.1f}' rx='38' ry='22' fill='{shade('#ff5a4f')}' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<path d='M{lx + k * 8 + side * 10 - 30:.1f} {-12 - lift:.1f} h60' stroke='#fff' stroke-width='6'/>")
    # pantalón corto
    s.append(f"<path d='M-78 -215 L78 -215 L84 -135 L8 -135 L0 -160 L-8 -135 L-84 -135 Z' fill='{shade(SHORTS)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # brazos
    sc = 1 + 0.06 * inhale
    for side, k in ((-1, -sw), (1, sw)):
        hx = side * (100 + 8 * inhale) + k * 16
        hy = -205 - 14 * inhale - (30 * snap if side == 1 else 0)
        s.append(f"<path d='M{side * 62} -330 Q{side * 98} -290 {hx:.1f} {hy:.1f}' fill='none' stroke='{INK}' stroke-width='40' stroke-linecap='round'/>")
        s.append(f"<path d='M{side * 62} -330 Q{side * 98} -290 {hx:.1f} {hy:.1f}' fill='none' stroke='{shade(SKIN)}' stroke-width='24' stroke-linecap='round'/>")
        s.append(f"<path d='M{side * 62} -338 Q{side * 84} -320 {side * 92} -290' fill='none' stroke='{INK}' stroke-width='44' stroke-linecap='round'/>")
        s.append(f"<path d='M{side * 62} -338 Q{side * 84} -320 {side * 92} -290' fill='none' stroke='{shade(SHIRT)}' stroke-width='28' stroke-linecap='round'/>")
    # camiseta (se hincha al coger aire)
    s.append(f"<g transform='translate(0,-280) scale({sc:.3f},1) translate(0,280)'>")
    s.append(f"<path d='M-70 -350 Q0 -372 70 -350 Q86 -280 80 -205 L-80 -205 Q-86 -280 -70 -350 Z' fill='{shade(SHIRT)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<circle cx='0' cy='-272' r='26' fill='{shade('#ffd23f')}' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M-10 -272 L0 -286 L10 -272 L0 -258 Z' fill='{shade('#ff7a45')}'/>")
    s.append("</g>")
    # cabeza
    s.append(f"<g transform='translate(0,-372) rotate({tilt:.1f}) translate(0,-118)'>")
    s.append(f"<circle cx='-112' cy='8' r='24' fill='{shade(SKIN)}' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<circle cx='112' cy='8' r='24' fill='{shade(SKIN)}' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<circle r='116' fill='{shade(SKIN)}' stroke='{INK}' stroke-width='{LW}'/>")
    # pelo con remolino (vuela hacia atrás con el estornudo)
    fl = 18 * snap
    s.append(f"<path d='M-118 -6 Q-128 -96 -50 -118 Q10 -140 70 -112 Q126 -86 118 -6 Q96 -52 52 -60 Q20 -40 -6 -66 Q-40 -44 -78 -58 Q-104 -40 -118 -6 Z' "
             f"fill='{shade(HAIR)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M10 -128 Q{-6 - fl:.1f} -190 {-44 - fl:.1f} -178 Q{-14 - fl * 0.5:.1f} -168 18 -122' fill='{shade(HAIR)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cara (mirando un poco a la derecha)
    dx = 12
    squint = seg(t, 3.2, 3.7) * (1 - seg(t, 8.6, 9.0))
    sneeze = seg(t, 7.45, 7.55) * (1 - seg(t, 8.5, 8.7))
    blink = (t % 2.7) < 0.12 and t < 3.0 or (t > 9.0 and (t % 2.7) < 0.12)
    brow = -10 * back
    for ex in (-42, 42):
        cx = ex + dx
        if sneeze > 0.5:
            s.append(f"<path d='M{cx - 22} {-18} L{cx + (8 if ex < 0 else -8)} -2 L{cx - 22} 12' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/>"
                     if ex < 0 else
                     f"<path d='M{cx + 22} {-18} L{cx - 8} -2 L{cx + 22} 12' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/>")
        elif squint > 0.5 or blink:
            s.append(f"<path d='M{cx - 24} 0 Q{cx} {-16 if squint > 0.5 else 10} {cx + 24} 0' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
        else:
            s.append(f"<ellipse cx='{cx}' cy='-2' rx='26' ry='32' fill='#fff' stroke='{INK}' stroke-width='6'/>")
            s.append(f"<circle cx='{cx + 6}' cy='2' r='15' fill='#3a2a22'/><circle cx='{cx + 1}' cy='-5' r='6' fill='#fff'/>")
        # cejas
        s.append(f"<path d='M{cx - 22} {-48 + brow:.1f} Q{cx} {-58 + brow:.1f} {cx + 22} {-48 + brow:.1f}' fill='none' stroke='{shade(HAIR)}' stroke-width='9' stroke-linecap='round'/>")
    # mofletes
    pink = mix("#ff9aa8", "#ff6f86", sneeze)
    s.append(f"<ellipse cx='{-62 + dx}' cy='40' rx='20' ry='12' fill='{pink}' opacity='0.75'/>")
    s.append(f"<ellipse cx='{62 + dx}' cy='40' rx='20' ry='12' fill='{pink}' opacity='0.75'/>")
    # nariz: se mueve y se pone roja con el picor
    itch = seg(t, 4.9, 5.4) * (1 - seg(t, 7.5, 7.6))
    wig = itch * 4 * math.sin(t * 38)
    ncol = mix(SKIN_D, "#ff7d6e", itch + sneeze)
    s.append(f"<ellipse cx='{dx + 4 + wig:.1f}' cy='{26 - abs(wig) * 0.5:.1f}' rx='{16 + 3 * itch:.1f}' ry='{12 + 2 * itch:.1f}' fill='{shade(ncol)}' stroke='{INK}' stroke-width='6'/>")
    # boca
    ah = back * (1 - seg(t, 7.45, 7.55))
    if sneeze > 0.5:
        s.append(f"<path d='M{dx - 36} 62 Q{dx} 104 {dx + 36} 62 Z' fill='#8a2b2b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    elif ah > 0.08:
        s.append(f"<ellipse cx='{dx}' cy='70' rx='{10 + 12 * ah:.1f}' ry='{8 + 20 * ah:.1f}' fill='#8a2b2b' stroke='{INK}' stroke-width='6'/>")
    else:
        smile = 1 - 0.7 * squint if t < 8.6 else 1
        s.append(f"<path d='M{dx - 30} 62 Q{dx} {62 + 26 * smile:.1f} {dx + 30} 62' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # picor: chispitas alrededor de la nariz
    if 0 < itch and t < 7.55:
        for ph0, rr in TICKLE:
            a = ph0 + t * 3
            r = rr + 10 * math.sin(t * 6 + ph0)
            px, py = dx + 6 + r * math.cos(a), 26 + r * 0.7 * math.sin(a)
            s.append(f"<polygon points='{star(px, py, 11 * itch, 4 * itch, 4, t * 90)}' fill='#fff27a' stroke='{INK}' stroke-width='3'/>")
    s.append("</g></g>")
    return "".join(s)


def frame(t):
    light = seg(t, 2.4, 4.0)                      # la nube se aparta: luz plena
    x = lerp(220, 600, seg(t, 0, 2.45))
    rev = seg(t, 7.55, 7.75)
    # cielo
    top = mix("#7fa7c9", "#5cc3ff", light); low = mix("#b9cbe0", "#d4f2ff", light)
    top = mix(top, "#ffd56b", 0.35 * rev * (1 - seg(t, 8.6, 9.6)))
    sun_x, sun_y = 870, 860
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='glow'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95 * light:.3f}'/><stop offset='0.4' stop-color='#ffe680' stop-opacity='{0.55 * light:.3f}'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='tun'><stop offset='0' stop-color='#120d1e'/><stop offset='1' stop-color='#2b2140'/></radialGradient>",
         "<clipPath id='arco'><path d='M40 1720 L40 1300 Q40 1120 220 1120 Q400 1120 400 1300 L400 1720 Z'/></clipPath>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    cam = 1 + 0.22 * seg(t, 7.5, 8.1)
    fx, fy = x + 20, 1290
    s.append(f"<g transform='translate({fx:.1f},{fy}) scale({cam:.4f}) translate({-fx:.1f},{-fy})'>")
    # rayos del sol
    rays = light * (1 + 0.35 * rev)
    if rays > 0.01:
        for i in range(12):
            a = math.radians(i * 30 + t * 12)
            r1, r2 = 130, 130 + (90 + 25 * math.sin(t * 4 + i)) * rays
            s.append(f"<line x1='{sun_x + r1 * math.cos(a):.0f}' y1='{sun_y + r1 * math.sin(a):.0f}' x2='{sun_x + r2 * math.cos(a):.0f}' y2='{sun_y + r2 * math.sin(a):.0f}' stroke='#ffe14d' stroke-width='16' stroke-linecap='round' opacity='{0.9 * light:.2f}'/>")
    s.append(f"<circle cx='{sun_x}' cy='{sun_y}' r='{340 + 80 * rev:.0f}' fill='url(#glow)'/>")
    s.append(f"<circle cx='{sun_x}' cy='{sun_y}' r='100' fill='#ffe14d' stroke='{mix('#e0a020', '#ff9f1c', light)}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='{sun_x - 30}' cy='{sun_y - 30}' r='26' fill='#fff6b8' opacity='0.8'/>")
    # nube que tapa el sol y se aparta
    cdx = lerp(0, 520, seg(t, 2.3, 4.3)) + 10 * math.sin(t)
    s.append(f"<g transform='translate({sun_x - 190 + cdx:.0f},{sun_y - 40}) scale(1.6)'>"
             f"<path d='M0 70 Q-10 20 40 18 Q55 -25 110 -10 Q150 -40 190 0 Q245 5 235 70 Z' fill='{mix('#9aa8bb', '#ffffff', light)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # nubes lejanas
    for i, (cx, cy, scl) in enumerate([(160, 820, 1.0), (520, 960, 0.8)]):
        dx2 = (t * 18 * (1 + 0.4 * i)) % 1400 - 300
        s.append(f"<g transform='translate({(cx + dx2) % 1400 - 200:.0f},{cy}) scale({scl})'>"
                 f"<path d='M0 60 Q-5 20 35 20 Q50 -15 95 -5 Q130 -30 160 5 Q205 10 195 60 Z' fill='{mix('#c9d3e0', '#ffffff', light)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.95'/></g>")
    # colinas del fondo
    s.append(f"<path d='M0 1250 Q240 1150 520 1230 T1080 1190 L1080 1920 L0 1920 Z' fill='{mix('#5e8f5a', '#7cc66a', light)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M300 1420 Q600 1330 1080 1390 L1080 1920 L300 1920 Z' fill='{mix('#6aa35e', '#93d873', light)}' stroke='{INK}' stroke-width='{LW}'/>")
    # árbol a la derecha
    sway = 3 * math.sin(t * 1.6)
    s.append(f"<rect x='955' y='1300' width='46' height='190' rx='10' fill='{mix('#6b4a32', '#8a5a3a', light)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<g transform='rotate({sway:.1f} 978 1300)'><circle cx='978' cy='1230' r='118' fill='{mix('#3f7a45', '#4fb25a', light)}' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='925' cy='1200' r='26' fill='{mix('#5a9a5c', '#7fd57d', light)}'/></g>")
    # pájaros en el árbol que salen volando con el estornudo
    for j, (bx, by) in enumerate([(930, 1150), (1020, 1170)]):
        fly = seg(t, 7.65 + 0.1 * j, 9.6)
        px = bx + 260 * fly; py = by - 420 * fly
        flap = 14 * math.sin(t * (22 if fly > 0 else 3) + j)
        s.append(f"<g transform='translate({px:.0f},{py:.0f})'><ellipse rx='22' ry='16' fill='#ff8a3d' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M-4 -4 Q-22 {-24 - flap:.0f} -34 {-6 - flap * 0.4:.0f}' fill='#e86a2a' stroke='{INK}' stroke-width='4'/>"
                 f"<polygon points='20,-2 32,2 20,6' fill='#ffd23f' stroke='{INK}' stroke-width='3'/><circle cx='10' cy='-5' r='3.5' fill='{INK}'/></g>")
    # suelo del prado
    s.append(f"<path d='M0 1600 Q300 1560 600 1590 T1080 1580 L1080 1920 L0 1920 Z' fill='{mix('#5f9e4f', '#86d062', light)}' stroke='{INK}' stroke-width='{LW}'/>")
    for fxx, fyy, col in FLOWERS:
        s.append(f"<circle cx='{fxx:.0f}' cy='{fyy:.0f}' r='11' fill='{col}' stroke='{INK}' stroke-width='4'/><circle cx='{fxx:.0f}' cy='{fyy:.0f}' r='4' fill='#ffb400'/>")
    # montículo con el túnel (izquierda)
    s.append(f"<path d='M-40 1720 L-40 1100 Q80 1000 260 1020 Q470 1050 540 1250 Q580 1480 550 1720 Z' fill='{mix('#7a6a5a', '#a58c6f', light)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M-40 1110 Q80 1010 260 1030 Q460 1060 530 1220 Q380 1110 240 1100 Q90 1100 -40 1180 Z' fill='{mix('#4f8a48', '#6cc25c', light)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    s.append("<path d='M40 1720 L40 1300 Q40 1120 220 1120 Q400 1120 400 1300 L400 1720 Z' fill='url(#tun)'/>")
    # piedras del arco
    for k in range(9):
        a = math.pi - math.pi * k / 8
        bx, by = 220 + 182 * math.cos(a), 1300 - 182 * math.sin(a)
        s.append(f"<ellipse cx='{bx:.0f}' cy='{by:.0f}' rx='30' ry='22' transform='rotate({-math.degrees(a) + 90:.0f} {bx:.0f} {by:.0f})' fill='{mix('#8a8a96', '#b9b9c6', light)}' stroke='{INK}' stroke-width='6'/>")
    for by in (1370, 1450, 1530, 1610, 1690):
        for bx in (22, 418):
            s.append(f"<rect x='{bx - 28}' y='{by - 30}' width='56' height='56' rx='10' fill='{mix('#8a8a96', '#b9b9c6', light)}' stroke='{INK}' stroke-width='6'/>")
    # estallido de luz detrás del niño en la revelación
    if rev > 0:
        bsc = rev * (1 - 0.25 * seg(t, 8.3, 9.2)) * (1 + 0.04 * math.sin(t * 10))
        s.append(f"<g transform='translate({x + 20:.0f},1290) scale({bsc:.3f}) rotate({t * 20:.1f})'>"
                 f"<polygon points='{star(0, 0, 360, 220, 16, 0)}' fill='#fff27a' stroke='{INK}' stroke-width='8' stroke-linejoin='round' opacity='0.95'/>"
                 f"<polygon points='{star(0, 0, 250, 160, 16, 11)}' fill='#ffffff' opacity='0.9'/></g>")
    # suelo bajo el niño (sombra del túnel cuando está dentro)
    s.append(nino(t, x, 1.0))
    # el niño sigue en penumbra mientras está dentro del túnel
    s.append("<g clip-path='url(#arco)'><rect x='30' y='1100' width='380' height='640' fill='#120d1e' opacity='0.55'/></g>")
    # hierba delante
    for gx, gy, gs, ph in GRASS:
        b = 8 * math.sin(t * 2.5 + ph) + (14 * rev * (1 - seg(t, 8.2, 9.2)))
        s.append(f"<path d='M{gx:.0f} {gy:.0f} q{b * 0.5:.1f} {-20 * gs:.1f} {b:.1f} {-34 * gs:.1f}' stroke='{mix('#3e7a35', '#4f9d3c', light)}' stroke-width='6' fill='none' stroke-linecap='round'/>")
    # gotitas y ráfagas del estornudo (hacia la derecha)
    sp = seg(t, 7.55, 8.6)
    if 0 < sp < 1:
        ox, oy = x + 30, 1300
        al = 1 - seg(t, 8.2, 8.6)
        for i in range(3):
            r = 110 + 160 * i + 260 * sp
            s.append(f"<path d='M{ox + r * math.cos(-0.6):.0f} {oy + r * math.sin(-0.6):.0f} A{r:.0f} {r:.0f} 0 0 1 {ox + r * math.cos(0.5):.0f} {oy + r * math.sin(0.5):.0f}' fill='none' stroke='#ffffff' stroke-width='{14 - 3 * i}' stroke-linecap='round' opacity='{0.9 * al:.2f}'/>")
        for a, dist, r in DROPS:
            d = dist * (0.25 + 0.75 * ease(seg(t, 7.55, 8.25)))
            px, py = ox + 40 + d * math.cos(a), oy + 10 + d * math.sin(a) + 60 * sp * sp
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{r:.1f}' fill='#bfe9ff' stroke='{INK}' stroke-width='3' opacity='{al:.2f}'/>")
    s.append("</g>")
    # destello
    fl = clamp(1 - abs(t - 7.62) / 0.25)
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fffbe6' opacity='{0.45 * fl:.2f}'/>")
    # penumbra general antes de que salga el sol
    dim = 0.18 * (1 - light)
    if dim > 0.005:
        s.append(f"<rect width='{W}' height='{H}' fill='#1c1630' opacity='{dim:.3f}'/>")
    s.append("</svg>")
    return "".join(s)
