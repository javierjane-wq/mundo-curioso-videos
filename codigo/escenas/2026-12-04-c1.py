"""Un huevo cocido que gira muy rápido se levanta solo y gira DE PIE; el crudo se tambalea y se para.

Cocina: dos huevos sobre la encimera de madera. El crudo (moreno, izquierda) y el cocido (blanco,
centro). Ambos giran; el crudo se frena, se marea y se para; el cocido acelera, se inclina y en la
REVELACION queda de pie girando sobre su punta, con rayos de luz y zoom.
(Moffatt y Shimomura, Nature 2002; Universidad de Cambridge.)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 7.2    # el huevo cocido queda de pie: golpe musical
MUSICA = 5

FLOOR = 1500        # línea de apoyo de los huevos sobre la encimera
rng = np.random.default_rng(12)
SPARK = [(rng.uniform(0, 6.283), rng.uniform(190, 330), rng.uniform(8, 16), rng.uniform(0, 1)) for _ in range(18)]
STEAM = [(rng.uniform(-30, 30), rng.uniform(0, 3), rng.uniform(0.8, 1.3)) for _ in range(5)]


def _giro(t, vel):
    """Ángulo girado (vueltas) integrando la velocidad vel(t) en vueltas/s."""
    if t <= 0:
        return 0.0
    n = 240
    dt = t / n
    return sum(vel((i + 0.5) * dt) for i in range(n)) * dt


def vel_cocido(t):
    return 0 if t < 2.5 else lerp(0.6, 1.7, seg(t, 2.5, 3.2)) + lerp(0, 1.6, seg(t, 4.6, 6.8))


def vel_crudo(t):
    return 0 if t < 2.5 else lerp(0.5, 1.4, seg(t, 2.5, 3.0)) * (1 - seg(t, 3.0, 4.7))


_tot = _giro(10.0, vel_crudo)
CRUDO_K = max(1, round(_tot)) / _tot


def egg_path(L, B, k=0.14):
    """Contorno de huevo a lo largo del eje x (extremo ancho en +x). L: medio largo, B: medio ancho."""
    pts = []
    for i in range(48):
        u = 2 * math.pi * i / 48
        x = L * math.cos(u)
        y = B * math.sin(u) * (1 + k * math.cos(u))
        pts.append(f"{x:.1f} {y:.1f}")
    return "M" + " L".join(pts) + " Z"


def ojos(t, dx=0.0, sx=1.0, fase=0.5, estilo="normal", mira=0.0, r=24):
    """Ojos grandes con brillo y parpadeo. estilo: normal | mareo | sorpresa."""
    g = []
    blink = 0.12 if ((t + fase) % 2.9) < 0.12 else 1.0
    for ex in (-38, 38):
        x = dx + ex * sx
        if estilo == "mareo":
            g.append(f"<circle cx='{x:.1f}' cy='-14' r='{r}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
            a = t * 600
            g.append(f"<path d='M{x:.1f} -14 m-4 0 a4 4 0 1 1 8 0 a8 8 0 1 1 -16 0 a12 12 0 1 1 24 0 a16 16 0 1 1 -32 0' "
                     f"fill='none' stroke='{INK}' stroke-width='4' transform='rotate({a:.0f} {x:.1f} -14)'/>")
            continue
        rr = r * (1.18 if estilo == "sorpresa" else 1)
        g.append(f"<g transform='translate({x:.1f},-14) scale({sx:.3f},{blink})'>"
                 f"<ellipse rx='{rr:.0f}' ry='{rr*1.15:.0f}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{mira:.1f}' cy='3' r='{rr*0.55:.0f}' fill='{INK}'/>"
                 f"<circle cx='{mira-5:.1f}' cy='-4' r='{rr*0.22:.0f}' fill='#fff'/></g>")
    return "".join(g)


def boca(dx, sx, estilo):
    if estilo == "sorpresa":
        return f"<ellipse cx='{dx:.1f}' cy='34' rx='{13*sx:.1f}' ry='16' fill='#7a2a2a' stroke='{INK}' stroke-width='5'/>"
    if estilo == "mareo":
        return f"<path d='M{dx-20*sx:.1f} 36 q{10*sx:.1f} -10 {20*sx:.1f} 0 t{20*sx:.1f} 0' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
    if estilo == "feliz":
        return (f"<path d='M{dx-30*sx:.1f} 24 Q{dx:.1f} 66 {dx+30*sx:.1f} 24 Z' fill='#7a2a2a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                f"<ellipse cx='{dx:.1f}' cy='46' rx='{12*sx:.1f}' ry='6' fill='#ff8a8a'/>")
    return f"<path d='M{dx-20*sx:.1f} 28 Q{dx:.1f} 46 {dx+20*sx:.1f} 28' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"


def huevo_tumbado(t, cx, L, B, vueltas, col, sombra_col, estilo, mira=0.0, tilt=0.0, mejillas="#ffb3a7", vel=0.0):
    """Huevo tumbado que gira sobre un eje vertical (visto de frente)."""
    th = 2 * math.pi * vueltas
    c = math.cos(th); s = math.sin(th)
    Lp = math.sqrt((L * c) ** 2 + (B * s) ** 2)
    k = 0.14 * c
    cy = FLOOR - B
    g = [f"<ellipse cx='{cx:.1f}' cy='{FLOOR + 6}' rx='{Lp*0.95:.1f}' ry='18' fill='#000' opacity='0.2'/>"]
    g.append(f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({tilt:.2f} 0 {B:.0f})'>")
    g.append(f"<path d='{egg_path(Lp, B, k)}' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='{egg_path(Lp*0.82, B*0.78, k)}' fill='{sombra_col}' opacity='0.35' transform='translate({Lp*0.08:.1f},{B*0.16:.1f})'/>")
    g.append(f"<ellipse cx='{-Lp*0.35:.1f}' cy='{-B*0.5:.1f}' rx='{Lp*0.22:.1f}' ry='{B*0.14:.1f}' fill='#fff' opacity='0.75' transform='rotate(-12 {-Lp*0.35:.1f} {-B*0.5:.1f})'/>")
    # cara: gira con el huevo; con mucha velocidad se convierte en una estela borrosa
    face_a = clamp((2.6 - vel) / 0.8)
    if c > 0.15 and face_a > 0.02:
        dx = L * 0.55 * s
        sx = max(0.25, c)
        g.append(f"<g opacity='{face_a * clamp((c - 0.15) / 0.3):.2f}'>")
        g.append(ojos(t, dx, sx, estilo=estilo, mira=mira))
        g.append(boca(dx, sx, estilo))
        for mx in (-62, 62):
            g.append(f"<ellipse cx='{dx + mx*sx:.1f}' cy='22' rx='{14*sx:.1f}' ry='8' fill='{mejillas}' opacity='0.7'/>")
        g.append("</g>")
    if vel > 1.8:
        a = clamp((vel - 1.8) / 1.0) * 0.55
        for i, yy in enumerate((-30, 0, 30)):
            g.append(f"<path d='M{-Lp*0.6:.1f} {yy} L{Lp*0.6:.1f} {yy}' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='{a*(0.6+0.4*(i==1)):.2f}'/>")
    g.append("</g>")
    return "".join(g)


def remolino(cx, cy, rx, ry, t, vel, alpha, col="#ffffff"):
    """Arcos de movimiento alrededor de un objeto que gira."""
    if alpha <= 0.02 or vel <= 0.05:
        return ""
    g = []
    off = (t * vel * 360) % 360
    for i in range(3):
        a0 = math.radians(off + i * 120)
        a1 = a0 + math.radians(70)
        x0, y0 = cx + rx * math.cos(a0), cy + ry * math.sin(a0)
        x1, y1 = cx + rx * math.cos(a1), cy + ry * math.sin(a1)
        front = math.sin((a0 + a1) / 2) > 0
        g.append(f"<path d='M{x0:.1f} {y0:.1f} A{rx:.0f} {ry:.0f} 0 0 1 {x1:.1f} {y1:.1f}' fill='none' stroke='{INK}' "
                 f"stroke-width='14' stroke-linecap='round' opacity='{alpha*(1 if front else 0.35):.2f}'/>")
        g.append(f"<path d='M{x0:.1f} {y0:.1f} A{rx:.0f} {ry:.0f} 0 0 1 {x1:.1f} {y1:.1f}' fill='none' stroke='{col}' "
                 f"stroke-width='7' stroke-linecap='round' opacity='{alpha*(1 if front else 0.35):.2f}'/>")
    return "".join(g)


def cocido(t):
    """Huevo cocido (blanco): gira, acelera, se inclina y queda DE PIE girando sobre su punta."""
    L, B = 175, 130
    x_in = lerp(930, 650, seg(t, 0, 1.2))
    hop = -abs(math.sin(t * 9)) * 40 * (1 - seg(t, 0.4, 1.3))
    v = vel_cocido(t)
    rise = seg(t, 5.9, 7.2)           # 0 tumbado -> 1 de pie
    col = mix("#fbf6ec", "#fffdf6", seg(t, 7.2, 7.8))
    if rise <= 0:
        vt = _giro(t, vel_cocido)
        estilo = "feliz" if t >= 4.0 else "normal"
        s = huevo_tumbado(t, x_in, L, B, vt, col, "#d9cbb0", estilo, vel=v)
        if hop:
            s = f"<g transform='translate(0,{hop:.1f})'>{s}</g>"
        s = remolino(x_in, FLOOR - B, L + 60, 46, t, v, seg(t, 2.6, 3.2) * 0.9) + s
        return s
    # se levanta: el eje largo pasa de horizontal (0°) a vertical (90°), con un bamboleo que se calma
    phi = 90 * ease(rise)
    wob = 9 * math.sin(t * 2 * math.pi * 3.2) * (1 - seg(t, 7.0, 8.2)) * (0.4 + 0.6 * math.sin(math.pi * rise) + seg(t, 7.0, 7.3))
    ang = -(phi) + wob
    h = B * math.cos(math.radians(phi)) + L * 0.98 * math.sin(math.radians(phi))
    cx, cy = 650, FLOOR - h
    g = [f"<ellipse cx='{cx}' cy='{FLOOR + 6}' rx='{lerp(L, B*0.85, rise):.1f}' ry='{lerp(18, 14, rise):.1f}' fill='#000' opacity='0.22'/>"]
    g.append(remolino(cx, cy + lerp(0, 40, rise), lerp(L + 60, B + 80, rise), lerp(46, 40, rise), t, v + 0.5, 0.9))
    g.append(f"<g transform='translate({cx:.1f},{cy:.1f})'>")
    # cuerpo (extremo ancho abajo al ponerse de pie: rota hacia -90 => el +x mira arriba; usamos +90 para que el ancho quede abajo)
    g.append(f"<g transform='rotate({-ang:.2f})'>")
    g.append(f"<path d='{egg_path(L, B, 0.14)}' fill='{col}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append("</g>")
    # sombreado y brillo, y la cara fija al frente cuando ya está casi de pie
    up = seg(t, 6.7, 7.3)
    if up > 0:
        g.append(f"<g opacity='{up:.2f}' transform='rotate({wob:.2f})'>")
        g.append(f"<path d='M{B*0.35:.0f} {-L*0.7:.0f} Q{B*0.95:.0f} 0 {B*0.4:.0f} {L*0.85:.0f} Q{B*0.85:.0f} {L*0.2:.0f} {B*0.35:.0f} {-L*0.7:.0f} Z' fill='#d9cbb0' opacity='0.5'/>")
        g.append(f"<ellipse cx='{-B*0.45:.0f}' cy='{-L*0.45:.0f}' rx='18' ry='42' fill='#fff' opacity='0.85' transform='rotate(18 {-B*0.45:.0f} {-L*0.45:.0f})'/>")
        g.append("<g transform='translate(0,-20)'>")
        g.append(ojos(t, 0, 1, fase=0.7, mira=2 * math.sin(t * 2), r=27))
        g.append(boca(0, 1.1, "feliz"))
        for mx in (-66, 66):
            g.append(f"<ellipse cx='{mx}' cy='24' rx='16' ry='9' fill='#ffb3a7' opacity='0.75'/>")
        g.append("</g>")
        # rayitas verticales de giro sobre la cáscara
        for i in range(3):
            xx = ((t * 520 + i * 90) % 270) - 135
            hh = L * 0.9 * math.sqrt(max(0, 1 - (xx / (B * 1.05)) ** 2))
            if hh > 20:
                g.append(f"<line x1='{xx:.0f}' y1='{-hh*0.75:.0f}' x2='{xx:.0f}' y2='{hh*0.75:.0f}' stroke='#cdbf9f' stroke-width='6' stroke-linecap='round' opacity='0.45'/>")
        g.append("</g>")
    g.append("</g>")
    return "".join(g)


def crudo(t):
    """Huevo crudo (moreno): gira con torpeza, se tambalea, se frena y se marea."""
    L, B = 145, 108
    x_in = lerp(60, 255, seg(t, 0, 1.2))
    hop = -abs(math.sin(t * 9 + 1)) * 36 * (1 - seg(t, 0.5, 1.4))
    v = vel_crudo(t)
    vt = _giro(t, vel_crudo) * CRUDO_K   # escalado para que se pare mirando al frente
    tilt = 11 * math.sin(t * 2 * math.pi * 1.7) * seg(t, 2.7, 3.2) * (1 - seg(t, 4.3, 5.0))
    if t < 2.5:
        estilo, mira = "normal", 4 * math.sin(t * 1.5)
    elif t < 5.0:
        estilo, mira = "mareo", 0
    elif t < 7.0:
        estilo, mira = "normal", 10
    else:
        estilo, mira = "sorpresa", 9
    s = huevo_tumbado(t, x_in, L, B, vt, "#e3a873", "#a8693c", estilo, mira=mira, tilt=tilt, mejillas="#ff8f70", vel=v)
    if hop:
        s = f"<g transform='translate(0,{hop:.1f})'>{s}</g>"
    s = remolino(x_in, FLOOR - B, L + 50, 40, t, v, seg(t, 2.6, 3.0) * (1 - seg(t, 4.2, 4.8)) * 0.8) + s
    # estrellitas de mareo
    m = seg(t, 4.3, 4.7) * (1 - seg(t, 6.0, 6.5))
    if m > 0:
        for i in range(3):
            a = t * 4 + i * 2.094
            sx, sy = x_in + 95 * math.cos(a), FLOOR - 2 * B - 40 + 22 * math.sin(a)
            g = f"<g transform='translate({sx:.1f},{sy:.1f}) rotate({t*200:.0f}) scale({m:.2f})'>"
            pts = " ".join(f"{(20 if j % 2 == 0 else 8)*math.cos(j*math.pi/5 - math.pi/2):.1f},{(20 if j % 2 == 0 else 8)*math.sin(j*math.pi/5 - math.pi/2):.1f}" for j in range(10))
            s += g + f"<polygon points='{pts}' fill='#ffd23f' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/></g>"
    return s


def cocina(t, luz):
    s = []
    # pared con azulejos suaves
    top = mix("#bfe3e6", "#ffe9b8", luz * 0.6); low = mix("#e7f4ef", "#fff4d6", luz * 0.6)
    s.append(f"<defs><linearGradient id='pared' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
             f"<stop offset='1' stop-color='{low}'/></linearGradient>"
             f"<radialGradient id='halo'><stop offset='0' stop-color='#fff7c2' stop-opacity='{0.95*luz:.3f}'/>"
             f"<stop offset='0.45' stop-color='#ffd23f' stop-opacity='{0.55*luz:.3f}'/><stop offset='1' stop-color='#ffb020' stop-opacity='0'/></radialGradient></defs>")
    s.append(f"<rect width='{W}' height='{H}' fill='url(#pared)'/>")
    for y in range(1020, 1240, 90):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#9fcfcf' stroke-width='4' opacity='0.5'/>")
    for row, y in enumerate(range(1020, 1240, 90)):
        for x in range(-60 + (row % 2) * 60, W + 60, 120):
            s.append(f"<line x1='{x}' y1='{y}' x2='{x}' y2='{y+90}' stroke='#9fcfcf' stroke-width='4' opacity='0.5'/>")
    # estante con tarros (al fondo, sin texto)
    s.append(f"<rect x='690' y='1080' width='360' height='22' rx='6' fill='#c98b52' stroke='{INK}' stroke-width='7'/>")
    for jx, jh, jc in ((730, 70, '#ff8f70'), (800, 95, '#7cc576'), (880, 60, '#ffd23f'), (950, 85, '#6fb6ff')):
        s.append(f"<rect x='{jx}' y='{1080-jh}' width='56' height='{jh}' rx='10' fill='{jc}' stroke='{INK}' stroke-width='6'/>")
        s.append(f"<rect x='{jx-4}' y='{1080-jh-14}' width='64' height='18' rx='5' fill='#8a5a3a' stroke='{INK}' stroke-width='6'/>")
    # encimera de madera
    s.append(f"<rect x='0' y='1240' width='{W}' height='520' fill='{mix('#e2a465', '#f0b974', luz*0.5)}' stroke='{INK}' stroke-width='{LW}'/>")
    for i, y in enumerate((1300, 1380, 1580, 1680)):
        s.append(f"<path d='M{-20 + i*40} {y} Q{300 + i*60} {y-14} {620} {y+6} T{W+20} {y-4}' fill='none' stroke='#c47f45' stroke-width='5' opacity='0.6'/>")
    s.append(f"<rect x='0' y='1240' width='{W}' height='20' fill='#f6c88e' opacity='0.8'/>")
    s.append(f"<rect x='0' y='1760' width='{W}' height='160' fill='#a7653a' stroke='{INK}' stroke-width='{LW}'/>")
    for x in (40, 580):
        s.append(f"<rect x='{x}' y='1790' width='460' height='140' rx='12' fill='#b87444' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<rect x='{x+200}' y='1818' width='60' height='16' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    # cazo con vapor (al fondo a la derecha)
    s.append(f"<rect x='860' y='1180' width='180' height='110' rx='18' fill='#e2574c' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='845' y='1168' width='210' height='26' rx='10' fill='#c43f37' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='1040' y='1200' width='70' height='18' rx='8' fill='#3b3f46' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<ellipse cx='930' cy='1236' rx='24' ry='12' fill='#fff' opacity='0.5'/>")
    for ox, ph, sp in STEAM:
        k = ((t * 0.45 * sp + ph) % 1.0)
        y = 1150 - k * 230
        a = math.sin(math.pi * k) * 0.55
        x = 950 + ox + 22 * math.sin(t * 2.2 + ph * 3)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{lerp(18, 42, k):.0f}' fill='#fff' opacity='{a:.2f}'/>")
    # huevera con huevos (al fondo a la izquierda)
    s.append(f"<path d='M-20 1215 L150 1215 L140 1290 L-20 1290 Z' fill='#cdb79a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for ex, ec in ((10, '#e3a873'), (80, '#fbf6ec')):
        s.append(f"<ellipse cx='{ex}' cy='1188' rx='30' ry='38' fill='{ec}' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M-20 1215 Q15 1235 45 1215 Q80 1235 115 1215 L150 1215' fill='#bba283' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def frame(t):
    luz = seg(t, 7.0, 7.6) * (1 - 0.25 * seg(t, 8.6, 10))
    body = [cocina(t, luz)]
    # halo y rayos de la revelación detrás del huevo cocido
    if luz > 0:
        cx, cy = 650, FLOOR - 175
        body.append(f"<circle cx='{cx}' cy='{cy}' r='{lerp(150, 520, seg(t, 7.0, 7.8)):.0f}' fill='url(#halo)'/>")
        rot = t * 25
        for i in range(12):
            a = math.radians(rot + i * 30)
            r0, r1 = 230, lerp(260, 560, seg(t, 7.0, 7.7))
            a2 = a + math.radians(7)
            pts = f"{cx + r0*math.cos(a):.0f},{cy + r0*math.sin(a):.0f} {cx + r1*math.cos(a):.0f},{cy + r1*math.sin(a):.0f} {cx + r1*math.cos(a2):.0f},{cy + r1*math.sin(a2):.0f}"
            body.append(f"<polygon points='{pts}' fill='#fff3b0' opacity='{0.55*luz:.2f}'/>")
    body.append(crudo(t))
    body.append(cocido(t))
    # chispitas alrededor del huevo de pie
    sp = seg(t, 7.2, 7.6)
    if sp > 0:
        cx, cy = 650, FLOOR - 170
        for a0, r, sz, ph in SPARK:
            a = a0 + t * 1.2
            tw = 0.5 + 0.5 * math.sin(t * 7 + ph * 6)
            x, y = cx + r * 1.15 * math.cos(a), cy + r * math.sin(a)
            z = sz * sp * (0.6 + 0.6 * tw)
            body.append(f"<path d='M{x:.0f} {y-z:.0f} L{x+z*0.3:.0f} {y-z*0.3:.0f} L{x+z:.0f} {y:.0f} L{x+z*0.3:.0f} {y+z*0.3:.0f} "
                        f"L{x:.0f} {y+z:.0f} L{x-z*0.3:.0f} {y+z*0.3:.0f} L{x-z:.0f} {y:.0f} L{x-z*0.3:.0f} {y-z*0.3:.0f} Z' fill='#fff' stroke='#ffb020' stroke-width='3'/>")
    z = 1 + 0.16 * seg(t, 7.1, 9.6)
    content = zoom(650, 1380, z, "".join(body))
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>{content}</svg>"
