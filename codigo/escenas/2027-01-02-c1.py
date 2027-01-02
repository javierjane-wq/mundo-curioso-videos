"""2027-01-02-c1 · El elefante bucea con tubo: nada sumergido y respira por la trompa como un snorkel.

Vista en corte de un río: el elefante entra por la orilla izquierda, se mete en el agua,
se hunde del todo… y en la REVELACION solo asoma la punta de la trompa (halo, ondas, zoom).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.0    # la trompa asoma como un tubo de buceo: golpe musical
MUSICA = 3

WATER = 1330        # nivel del agua
rng = np.random.default_rng(12)
BUBBLES = [(rng.uniform(380, 1060), rng.uniform(0, 1), rng.uniform(5, 13), rng.uniform(50, 110)) for _ in range(26)]
PEBBLES = [(rng.uniform(560, 1080), rng.uniform(1870, 1910), rng.uniform(12, 26)) for _ in range(14)]
SKIN = "#9aa9bd"; SKIN_D = "#7d8ca3"; EAR_IN = "#f0a9b4"


def elefante_pos(t):
    """Centro de los pies del elefante (x, y)."""
    if t < 2.6:
        k = seg(t, 0, 2.6)
        return lerp(40, 330, k), 1290
    if t < 5.0:
        k = seg(t, 2.6, 5.0)
        return lerp(330, 560, k), lerp(1290, 1560, k)
    k = seg(t, 5.0, 6.8)
    return lerp(560, 640, k), lerp(1560, 1845, k) + 6 * math.sin(t * 2.6) * seg(t, 6.5, 7.2)


def curva(p0, p1, p2, p3):
    return f"M{p0[0]:.1f} {p0[1]:.1f} C{p1[0]:.1f} {p1[1]:.1f} {p2[0]:.1f} {p2[1]:.1f} {p3[0]:.1f} {p3[1]:.1f}"


def elefante(t):
    x, y = elefante_pos(t)
    nadando = seg(t, 4.8, 5.8)
    paso = math.sin(t * 7.5) if t < 5 else math.sin(t * 9)
    amp = lerp(12, 24, nadando)
    bob = (4 * abs(math.sin(t * 7.5))) if t < 2.6 else 0
    raise_k = seg(t, 4.4, 6.2)
    blink = 0.12 if (t % 2.7) < 0.13 else 1.0
    ear = 1 + 0.1 * math.sin(t * 5)
    tail = 14 * math.sin(t * 4)
    g = [f"<g transform='translate({x:.1f},{y - bob:.1f}) scale(1.2)'>"]
    if t < 3.2:   # sombra en la orilla
        g.append(f"<ellipse cx='10' cy='4' rx='200' ry='18' fill='#000' opacity='{0.2 * (1 - seg(t, 2.6, 3.2)):.2f}'/>")
    # cola
    g.append(f"<g transform='translate(-172,-250) rotate({20 + tail:.1f})'>"
             f"<path d='M0 0 Q-14 50 -8 95' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M0 0 Q-14 50 -8 95' fill='none' stroke='{SKIN_D}' stroke-width='7' stroke-linecap='round'/>"
             f"<path d='M-8 90 l-12 30 l10 -6 l4 14 l8 -14 l10 4 z' fill='{INK}'/></g>")
    # patas traseras (lejanas, más oscuras) y delanteras
    def pata(px, fase, col):
        ang = amp * math.sin(t * (7.5 if t < 5 else 9) + fase)
        return (f"<g transform='translate({px},-150) rotate({ang:.1f})'>"
                f"<rect x='-28' y='0' width='56' height='150' rx='22' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
                f"<path d='M-18 140 h36' stroke='#e9e2d0' stroke-width='9' stroke-linecap='round'/></g>")
    g.append(pata(-95, math.pi, SKIN_D)); g.append(pata(70, 0, SKIN_D))
    # cuerpo
    g.append(f"<ellipse cx='-10' cy='-215' rx='175' ry='118' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-120 -150 Q-10 -110 100 -150' fill='none' stroke='{SKIN_D}' stroke-width='7' stroke-linecap='round'/>")
    g.append(pata(-130, 0, SKIN)); g.append(pata(40, math.pi, SKIN))
    # trompa (detrás de la cabeza la base; la dibujamos antes de la cabeza)
    B = (195, -235)
    P1 = (lerp(250, 262, raise_k), lerp(-185, -330, raise_k))
    P2 = (lerp(240, 252, raise_k), lerp(-95, -440, raise_k))
    P3 = (lerp(272, 258, raise_k), lerp(-72, -505, raise_k))
    d = curva(B, P1, P2, P3)
    g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='56' stroke-linecap='round'/>")
    g.append(f"<path d='{d}' fill='none' stroke='{SKIN}' stroke-width='38' stroke-linecap='round'/>")
    # arrugas de la trompa
    for k in (0.35, 0.5, 0.65, 0.8):
        u = 1 - k
        px = u**3*B[0] + 3*u*u*k*P1[0] + 3*u*k*k*P2[0] + k**3*P3[0]
        py = u**3*B[1] + 3*u*u*k*P1[1] + 3*u*k*k*P2[1] + k**3*P3[1]
        dx = -3*u*u*B[0] + 3*(u*u - 2*u*k)*P1[0] + 3*(2*u*k - k*k)*P2[0] + 3*k*k*P3[0]
        dy = -3*u*u*B[1] + 3*(u*u - 2*u*k)*P1[1] + 3*(2*u*k - k*k)*P2[1] + 3*k*k*P3[1]
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n * 14, dx / n * 14
        g.append(f"<line x1='{px - nx:.1f}' y1='{py - ny:.1f}' x2='{px + nx:.1f}' y2='{py + ny:.1f}' stroke='{SKIN_D}' stroke-width='5' stroke-linecap='round'/>")
    # punta de la trompa (fosas nasales)
    ang_tip = math.degrees(math.atan2(P3[1] - P2[1], P3[0] - P2[0]))
    g.append(f"<g transform='translate({P3[0]:.1f},{P3[1]:.1f}) rotate({ang_tip + 90:.1f})'>"
             f"<ellipse cx='0' cy='0' rx='24' ry='10' fill='{SKIN_D}' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='-8' cy='0' r='4' fill='{INK}'/><circle cx='8' cy='0' r='4' fill='{INK}'/></g>")
    # oreja
    g.append(f"<g transform='translate(95,-250) scale({ear:.3f},1)'>"
             f"<path d='M0 -95 Q-120 -100 -115 10 Q-110 95 -10 80 Q20 0 0 -95 Z' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-12 -70 Q-92 -70 -88 8 Q-84 62 -20 56 Q0 0 -12 -70 Z' fill='{EAR_IN}'/></g>")
    # cabeza
    g.append(f"<circle cx='150' cy='-255' r='88' fill='{SKIN}' stroke='{INK}' stroke-width='{LW}'/>")
    # colmillo
    g.append(f"<path d='M182 -200 Q220 -190 236 -215 Q214 -175 178 -186 Z' fill='#fffaf0' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # ojo grande con brillo
    g.append(f"<g transform='translate(168,-278) scale(1,{blink})'>"
             f"<ellipse rx='20' ry='24' fill='#fff' stroke='{INK}' stroke-width='6'/>"
             f"<ellipse cx='5' cy='2' rx='12' ry='15' fill='{INK}'/><circle cx='9' cy='-5' r='5' fill='#fff'/></g>")
    g.append(f"<path d='M148 -312 Q168 -322 190 -312' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='150' cy='-228' rx='16' ry='9' fill='#f4a3ae' opacity='0.8'/>")
    g.append("</g>")
    tip_abs = (x + 1.2 * P3[0], y + 1.2 * P3[1])
    return "".join(g), tip_abs


def pez(x, y, s, col, t, fl=1):
    cola = 12 * math.sin(t * 10)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * fl:.2f},{s:.2f})'>"
            f"<path d='M-30 0 L-58 {-20 + cola:.1f} L-58 {20 + cola:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse rx='38' ry='22' fill='{col}' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='18' cy='-5' r='6' fill='#fff' stroke='{INK}' stroke-width='3'/><circle cx='20' cy='-5' r='3' fill='{INK}'/></g>")


def frame(t):
    rev = seg(t, 6.9, 7.6)
    z = 1 + 0.32 * seg(t, 6.9, 7.9)
    agua_sup = mix("#3aa0d8", "#2fd3e0", rev); agua_inf = mix("#1a5f9e", "#1c8fb8", rev)
    defs = (f"<linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#6cc6f5'/>"
            f"<stop offset='0.7' stop-color='#bfe9ff'/><stop offset='1' stop-color='#fff1c9'/></linearGradient>"
            f"<linearGradient id='agua' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{agua_sup}'/>"
            f"<stop offset='1' stop-color='{agua_inf}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95 * rev:.3f}'/>"
            f"<stop offset='0.4' stop-color='#ffe680' stop-opacity='{0.6 * rev:.3f}'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='sol'><stop offset='0' stop-color='#fff8d0'/><stop offset='1' stop-color='#fff8d0' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#cielo)'/>"]
    # sol y nubes lentas (fondo tranquilo arriba)
    s.append("<circle cx='880' cy='1010' r='170' fill='url(#sol)' opacity='0.8'/>")
    s.append(f"<circle cx='880' cy='1010' r='62' fill='#ffe36b' stroke='{INK}' stroke-width='7'/>")
    for i, (cx, cy, sc) in enumerate([(150, 620, 1.2), (760, 760, 1.0), (420, 380, 0.9)]):
        dx = (t * (10 + 4 * i)) % 1500 - 250
        s.append(f"<g transform='translate({(cx + dx) % 1500 - 250:.0f},{cy}) scale({sc})' opacity='0.92'>"
                 f"<path d='M0 50 Q0 10 45 15 Q60 -25 110 -5 Q150 -20 170 20 Q215 20 210 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # selva lejana en la otra orilla
    s.append(f"<path d='M0 1250 Q120 1150 250 1215 Q380 1120 520 1200 Q660 1110 800 1190 Q930 1130 1080 1200 L1080 1340 L0 1340 Z' fill='#5fb36a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for px, ph in ((640, 0.0), (760, 1.3), (980, 2.1)):
        sw = 4 * math.sin(t * 1.5 + ph)
        s.append(f"<g transform='translate({px},1300) rotate({sw:.1f})'>"
                 f"<path d='M-9 0 Q-4 -90 6 -160 L16 -160 Q8 -90 9 0 Z' fill='#a0703f' stroke='{INK}' stroke-width='6'/>"
                 + "".join(f"<path d='M10 -160 Q{60 * math.cos(a):.0f} {-160 + 40 * math.sin(a) - 30:.0f} {100 * math.cos(a):.0f} {-160 + 60 * math.sin(a):.0f} Q{50 * math.cos(a):.0f} {-160 + 30 * math.sin(a):.0f} 10 -150 Z' fill='#3f9a4f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                           for a in (-2.6, -1.9, -1.2, -0.5, 0.2))
                 + "</g>")
    # ---------- escena con zoom ----------
    c = []
    # fondo del río (arena)
    c.append(f"<path d='M0 1860 Q300 1840 600 1865 T1080 1855 L1080 1920 L0 1920 Z' fill='#e2c07a' stroke='{INK}' stroke-width='{LW}'/>")
    for px, py, pr in PEBBLES:
        c.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{pr:.0f}' ry='{pr * 0.6:.0f}' fill='#b9986a' stroke='{INK}' stroke-width='5'/>")
    # algas que se mecen
    for ax, ah, ph in ((700, 190, 0), (760, 140, 1.1), (930, 220, 2.0), (1010, 160, 0.6), (850, 120, 1.7)):
        sw = 30 * math.sin(t * 2 + ph)
        c.append(f"<path d='M{ax} 1870 Q{ax + sw:.0f} {1870 - ah / 2:.0f} {ax + sw * 0.6:.0f} {1870 - ah}' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round'/>"
                 f"<path d='M{ax} 1870 Q{ax + sw:.0f} {1870 - ah / 2:.0f} {ax + sw * 0.6:.0f} {1870 - ah}' fill='none' stroke='#3fae5a' stroke-width='10' stroke-linecap='round'/>")
    # peces
    c.append(pez((t * 120) % 1400 - 150, 1640 + 20 * math.sin(t * 2), 1.0, "#ff8a3d", t))
    c.append(pez(1150 - (t * 90) % 1400, 1790 + 15 * math.sin(t * 2.5), 0.8, "#ffd23f", t, fl=-1))
    c.append(pez(1250 - (t * 70 + 500) % 1500, 1480 + 12 * math.sin(t * 3), 0.7, "#ff5a8a", t, fl=-1))
    ele, tip = elefante(t)
    if rev > 0:
        c.append(f"<circle cx='{tip[0]:.0f}' cy='{tip[1]:.0f}' r='{lerp(40, 200, rev):.0f}' fill='url(#halo)'/>")
    c.append(ele)
    # agua (cubre lo que está bajo la superficie, semitransparente)
    ola = " ".join(f"L{x} {WATER + 9 * math.sin(x / 55 + t * 3):.1f}" for x in range(0, 1101, 20))
    c.append(f"<path d='M0 {WATER} {ola} L1080 1920 L0 1920 Z' fill='url(#agua)' opacity='0.42'/>")
    # rayos de luz bajo el agua en la revelación
    if rev > 0:
        for i, rx in enumerate((520, 700, 880, 1040)):
            c.append(f"<path d='M{rx} {WATER} L{rx + 60} {WATER} L{rx - 20 + 80 * math.sin(t + i):.0f} 1860 L{rx - 120 + 80 * math.sin(t + i):.0f} 1860 Z' fill='#ffffff' opacity='{0.16 * rev:.2f}'/>")
    c.append(f"<path d='M0 {WATER + 9 * math.sin(t * 3):.1f} {ola}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    c.append(f"<path d='M0 {WATER + 22} " + " ".join(f"L{x} {WATER + 22 + 6 * math.sin(x / 40 - t * 4):.1f}" for x in range(0, 1101, 20))
             + "' fill='none' stroke='#d8f6ff' stroke-width='6' opacity='0.8'/>")
    # burbujas que suben
    for bx, ph, br, sp in BUBBLES:
        yy = 1860 - ((t * sp + ph * 500) % 520)
        if yy > WATER + 20:
            c.append(f"<circle cx='{bx + 10 * math.sin(t * 3 + ph * 6):.0f}' cy='{yy:.0f}' r='{br:.1f}' fill='#e8fbff' fill-opacity='0.35' stroke='#ffffff' stroke-width='3'/>")
    # salpicaduras al entrar en el agua
    sp_k = seg(t, 2.7, 3.2) * (1 - seg(t, 3.4, 4.2))
    if sp_k > 0.01:
        for i in range(7):
            a = math.pi * (0.15 + 0.7 * i / 6)
            r = 90 * seg(t, 2.7, 3.6)
            c.append(f"<circle cx='{430 + r * math.cos(a) * 1.6:.0f}' cy='{WATER - 10 - r * math.sin(a):.0f}' r='{12 * sp_k:.1f}' fill='#e8fbff' stroke='{INK}' stroke-width='4'/>")
    # ondas alrededor de la trompa y halo en la revelación
    if t > 6.0:
        for i in range(3):
            k = ((t - 6.0) * 0.8 + i / 3) % 1
            c.append(f"<ellipse cx='{tip[0]:.0f}' cy='{WATER + 4}' rx='{40 + 160 * k:.0f}' ry='{10 + 30 * k:.0f}' fill='none' stroke='#ffffff' stroke-width='{7 * (1 - k):.1f}' opacity='{(1 - k) * seg(t, 6.0, 6.6):.2f}'/>")
    if rev > 0:
        for i in range(6):
            a = t * 1.2 + i * math.pi / 3
            rr = 120 + 14 * math.sin(t * 6 + i)
            sx, sy = tip[0] + rr * math.cos(a), tip[1] - 30 + rr * 0.7 * math.sin(a)
            sc = rev * (0.7 + 0.3 * math.sin(t * 8 + i))
            c.append(f"<path transform='translate({sx:.0f},{sy:.0f}) scale({sc:.2f})' d='M0 -20 L5 -5 L20 0 L5 5 L0 20 L-5 5 L-20 0 L-5 -5 Z' fill='#fff6b0' stroke='{INK}' stroke-width='3'/>")
    # orilla izquierda (delante)
    c.append(f"<path d='M0 1290 L380 1290 Q470 1480 660 1920 L0 1920 Z' fill='#a8743f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    c.append(f"<path d='M0 1290 L380 1290 Q395 1318 405 1340 L0 1340 Z' fill='#7cc35a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for px, py, pr in ((90, 1500, 30), (230, 1640, 38), (120, 1780, 26), (330, 1800, 34)):
        c.append(f"<ellipse cx='{px}' cy='{py}' rx='{pr}' ry='{pr * 0.6:.0f}' fill='#8a5e30' stroke='{INK}' stroke-width='5'/>")
    # juncos en la orilla
    for jx, ph in ((30, 0), (70, 1), (110, 2)):
        sw = 8 * math.sin(t * 2.2 + ph)
        c.append(f"<path d='M{jx} 1300 Q{jx + sw:.0f} 1200 {jx + sw * 1.5:.0f} 1130' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                 f"<path d='M{jx} 1300 Q{jx + sw:.0f} 1200 {jx + sw * 1.5:.0f} 1130' fill='none' stroke='#5aa84a' stroke-width='6' stroke-linecap='round'/>"
                 f"<rect x='{jx + sw * 1.5 - 9:.0f}' y='1120' width='18' height='50' rx='9' fill='#8a4f2a' stroke='{INK}' stroke-width='5'/>")
    s.append(zoom(tip[0] if t > 6.9 else 800, WATER, z, "".join(c)))
    return "<svg xmlns='http://www.w3.org/2000/svg' width='%d' height='%d' viewBox='0 0 %d %d'><defs>%s</defs>%s</svg>" % (W, H, W, H, defs, "".join(s))
