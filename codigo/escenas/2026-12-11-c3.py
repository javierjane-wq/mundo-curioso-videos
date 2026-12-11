"""2026-12-11-c3 · En la cima del Everest hay fósiles de animales marinos (trilobites, lirios de mar):
su roca, la caliza de Qomolangma, se formó en el fondo de un mar hace unos 470 millones de años
(Montana State University «Summit limestone»; Eos, «How to build the world's highest mountain», 2025).

0-3 s     una montañera (original, traje naranja) sube por la ladera del Everest; penacho de nieve en la cima
3-5       llega a una repisa junto a la roca gris de la cumbre (caliza en capas)
5-7       tensión: golpea la roca con el piolet, saltan esquirlas y se abre una grieta
7,0       REVELACION: la roca se parte y aparece un trilobites fósil dorado; todo se vuelve un mar antiguo
          (agua turquesa, rayos de luz, burbujas, lirios de mar, trilobites vivos y peces) y zoom
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 7.0
MUSICA = 7

rng = np.random.default_rng(311)
BUBBLES = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(6, 16), rng.uniform(120, 260)) for _ in range(34)]
FLAKES = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 6), rng.uniform(40, 90)) for _ in range(40)]

SUMMIT = (540, 1040)
MOUNT = "M -100 1800 L 120 1560 L 210 1590 L 330 1380 L 390 1400 L 540 1040 L 640 1180 L 700 1165 L 830 1400 L 910 1385 L 1180 1760 L 1180 1960 L -100 1960 Z"
FX, FY = 575, 1250          # centro de la roca / fósil
LEDGE_Y = 1335
CX_FIN = 395                # posición final de la montañera


def trilobites(s, cuerpo, axial, vivo=False, t=0.0, blink=1.0):
    """Trilobites visto desde arriba (cabeza arriba): céfalon, tórax segmentado y pigidio."""
    g = []
    sw = 4 if not vivo else 6
    if vivo:  # patitas que se mueven
        for i in range(6):
            yy = -40 + i * 15
            a = 10 * math.sin(t * 14 + i)
            for sgn in (-1, 1):
                g.append(f"<line x1='{sgn*60}' y1='{yy}' x2='{sgn*(92)}' y2='{yy + a:.1f}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
        g.append(f"<path d='M -14 -122 Q -40 -170 -60 -175 M 14 -122 Q 40 -170 60 -175' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M -80 -58 L -94 -12 L -70 -50 Z M 80 -58 L 94 -12 L 70 -50 Z' fill='{cuerpo}' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'/>")
    for i in range(8):
        y = -56 + i * 13
        w = lerp(74, 54, i / 7)
        g.append(f"<rect x='{-w:.1f}' y='{y}' width='{2*w:.1f}' height='14' rx='7' fill='{cuerpo}' stroke='{INK}' stroke-width='{sw-1}'/>")
    g.append(f"<rect x='-17' y='-58' width='34' height='106' rx='14' fill='{axial}' stroke='{INK}' stroke-width='{sw-1}'/>")
    g.append(f"<path d='M -54 46 Q -52 96 0 102 Q 52 96 54 46 Z' fill='{cuerpo}' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'/>")
    g.append(f"<path d='M -14 48 Q -10 80 0 84 Q 10 80 14 48 Z' fill='{axial}' stroke='{INK}' stroke-width='3'/>")
    g.append(f"<path d='M -82 -58 Q -82 -120 0 -126 Q 82 -120 82 -58 Q 40 -48 0 -50 Q -40 -48 -82 -58 Z' fill='{cuerpo}' stroke='{INK}' stroke-width='{sw}' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='-88' rx='20' ry='30' fill='{axial}' stroke='{INK}' stroke-width='{sw-1}'/>")
    if vivo:
        for ex in (-44, 44):
            g.append(f"<circle cx='{ex}' cy='-86' r='17' fill='#fff' stroke='{INK}' stroke-width='5'/>")
            g.append(f"<g transform='translate({ex + 3},-84) scale(1,{blink})'><circle r='8' fill='{INK}'/><circle cx='-3' cy='-3' r='3' fill='#fff'/></g>")
    else:
        for ex in (-44, 44):
            g.append(f"<path d='M {ex-14} -80 Q {ex} -100 {ex+14} -80' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    return f"<g transform='scale({s:.3f})'>" + "".join(g) + "</g>"


def montanera(t):
    """Montañera original: traje de plumas naranja, capucha, mochila roja y piolet."""
    k = seg(t, 0, 3.0)
    # sube en zigzag por la ladera hasta la repisa
    pts = [(60, 1760), (250, 1640), (170, 1520), (330, 1430), (CX_FIN, LEDGE_Y)]
    n = len(pts) - 1
    u = k * n; i = min(int(u), n - 1); f = u - i
    x = lerp(pts[i][0], pts[i + 1][0], f); y = lerp(pts[i][1], pts[i + 1][1], f)
    walking = t < 3.05
    bob = -abs(math.sin(t * 9)) * 12 if walking else 0
    salto = -60 * math.sin(math.pi * clamp((t - 7.0) / 0.55)) if 7.0 <= t <= 7.55 else 0
    y += bob + salto
    face = -1 if (walking and pts[min(i + 1, n)][0] < pts[i][0]) else 1
    sorpresa = seg(t, 7.0, 7.2)
    blink = 0.12 if (t % 2.7) < 0.12 and sorpresa < 0.5 else 1.0
    # piolet: golpes a 5,2 / 5,9 / 6,6 s
    if 4.7 <= t < 6.95:
        ph = ((t - 4.85) % 0.7) / 0.7
        ang = lerp(-75, 20, ease(ph / 0.35)) if ph < 0.35 else lerp(20, -75, ease((ph - 0.35) / 0.65))
    elif t >= 6.95:
        ang = lerp(-20, -110, seg(t, 6.95, 7.3))
    else:
        ang = -30 + 6 * math.sin(t * 9)
    leg = 10 * math.sin(t * 9) if walking else 0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({face},1)'>"]
    g.append("<ellipse cx='0' cy='4' rx='58' ry='12' fill='#000' opacity='0.18'/>")
    # mochila
    g.append(f"<rect x='-62' y='-138' width='42' height='82' rx='14' fill='#d8343c' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<rect x='-58' y='-160' width='34' height='26' rx='10' fill='#6c4bd0' stroke='{INK}' stroke-width='6'/>")
    # piernas
    for lx, a in ((-18, leg), (14, -leg)):
        g.append(f"<g transform='translate({lx},-48) rotate({a:.1f})'><rect x='-13' y='0' width='26' height='40' rx='10' fill='#2b4a8a' stroke='{INK}' stroke-width='7'/>"
                 f"<rect x='-16' y='32' width='36' height='18' rx='8' fill='#3a3a3a' stroke='{INK}' stroke-width='6'/></g>")
    # cuerpo de plumas
    g.append(f"<rect x='-40' y='-132' width='80' height='92' rx='34' fill='#ff8a1f' stroke='{INK}' stroke-width='{LW}'/>")
    for yy in (-105, -80, -58):
        g.append(f"<path d='M -34 {yy} Q 0 {yy+8} 34 {yy}' fill='none' stroke='#c85f0c' stroke-width='5' stroke-linecap='round'/>")
    # brazo con piolet
    g.append(f"<g transform='translate(22,-108) rotate({ang:.1f})'>"
             f"<line x1='0' y1='0' x2='46' y2='0' stroke='{INK}' stroke-width='24' stroke-linecap='round'/>"
             f"<line x1='0' y1='0' x2='46' y2='0' stroke='#ff8a1f' stroke-width='12' stroke-linecap='round'/>"
             f"<line x1='40' y1='30' x2='54' y2='-70' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
             f"<line x1='40' y1='30' x2='54' y2='-70' stroke='#9aa3ad' stroke-width='6' stroke-linecap='round'/>"
             f"<path d='M 20 -66 Q 56 -84 92 -58 L 58 -72 Z' fill='#c9ced6' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<circle cx='46' cy='0' r='13' fill='#2b9e5a' stroke='{INK}' stroke-width='6'/></g>")
    # cabeza con capucha
    g.append(f"<circle cx='4' cy='-168' r='46' fill='#ff8a1f' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='4' cy='-168' r='46' fill='none' stroke='#fff6e8' stroke-width='10' stroke-dasharray='8 6' opacity='0.9'/>")
    g.append(f"<circle cx='8' cy='-164' r='33' fill='#f6c89f' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='-22' y='-204' width='60' height='14' rx='7' fill='#2b4a8a' stroke='{INK}' stroke-width='5'/>")  # gafas subidas
    er = lerp(10, 13, sorpresa)
    for ex in (-4, 22):
        g.append(f"<ellipse cx='{ex}' cy='-168' rx='{er:.1f}' ry='{er*1.15*blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='4'/>")
        g.append(f"<g transform='translate({ex+3},-167) scale(1,{blink})'><circle r='{er*0.55:.1f}' fill='{INK}'/><circle cx='-2' cy='-3' r='2.5' fill='#fff'/></g>")
    g.append(f"<circle cx='-14' cy='-150' r='7' fill='#ff8f8f' opacity='0.8'/><circle cx='34' cy='-150' r='7' fill='#ff8f8f' opacity='0.8'/>")
    if sorpresa > 0.5:
        g.append(f"<ellipse cx='12' cy='-145' rx='8' ry='11' fill='#7a2a1e' stroke='{INK}' stroke-width='4'/>")
    else:
        g.append(f"<path d='M 2 -148 Q 12 -140 22 -148' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def roca(t):
    """Roca gris de la cumbre que se agrieta y se parte; debajo, el fósil."""
    rev = seg(t, 7.0, 7.6)
    g = []
    # fósil (debajo de la roca)
    glow = seg(t, 7.0, 7.5)
    if glow > 0:
        pul = 1 + 0.05 * math.sin(t * 6)
        g.append(f"<circle cx='{FX}' cy='{FY}' r='{230*pul:.0f}' fill='url(#oro)' opacity='{glow:.2f}'/>")
    g.append(f"<path d='M {FX-118} {FY-20} Q {FX-110} {FY-118} {FX-10} {FY-122} Q {FX+104} {FY-120} {FX+116} {FY-30} "
             f"Q {FX+124} {FY+92} {FX+20} {FY+118} Q {FX-96} {FY+120} {FX-118} {FY-20} Z' "
             f"fill='{mix('#d9c79c', '#f3e2b0', glow)}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<g transform='translate({FX},{FY + 6})'>" + trilobites(0.86, mix('#b89a64', '#e9b949', glow), mix('#9c7f4c', '#d18f2a', glow)) + "</g>")
    # tapa de roca: dos mitades que se caen en la revelación
    crack = seg(t, 5.2, 6.9)
    lado = [
        (-1, f"M {FX-128} {FY-24} Q {FX-118} {FY-132} {FX-6} {FY-134} L {FX+18} {FY-70} L {FX-14} {FY-10} L {FX+22} {FY+50} L {FX+4} {FY+130} Q {FX-104} {FY+130} {FX-128} {FY-24} Z"),
        (1, f"M {FX-6} {FY-134} Q {FX+114} {FY-132} {FX+128} {FY-32} Q {FX+134} {FY+100} {FX+4} {FY+130} L {FX+22} {FY+50} L {FX-14} {FY-10} L {FX+18} {FY-70} Z"),
    ]
    estr = lambda c: "".join(f"<path d='M {FX-130} {FY+yy} Q {FX} {FY+yy+14} {FX+130} {FY+yy-6}' fill='none' stroke='#8a8992' stroke-width='6' clip-path='url(#{c})'/>" for yy in (-80, -30, 20, 70))
    if rev == 0:
        entera = (f"M {FX-128} {FY-24} Q {FX-118} {FY-132} {FX-6} {FY-134} Q {FX+114} {FY-132} {FX+128} {FY-32} "
                  f"Q {FX+134} {FY+100} {FX+4} {FY+130} Q {FX-104} {FY+130} {FX-128} {FY-24} Z")
        g.append(f"<path d='{entera}' fill='#a7a6ae' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>" + estr('tapa0') + estr('tapa2'))
    elif rev < 1:
        for sgn, d in lado:
            dx = sgn * 160 * rev; dy = 420 * rev * rev; rot = sgn * 40 * rev
            g.append(f"<g transform='translate({dx:.1f},{dy:.1f}) rotate({rot:.1f},{FX},{FY})' opacity='{1-rev:.2f}'>"
                     f"<path d='{d}' fill='#a7a6ae' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                     + "".join(f"<path d='M {FX-120} {FY+yy} Q {FX} {FY+yy+14} {FX+120} {FY+yy-6}' fill='none' stroke='#8a8992' stroke-width='6' clip-path='url(#tapa{sgn+1})'/>" for yy in (-80, -30, 20, 70))
                     + "</g>")
    if rev == 0 and crack > 0:
        if True:
            # grieta que crece
            pts = [(FX - 6, FY - 134), (FX + 18, FY - 70), (FX - 14, FY - 10), (FX + 22, FY + 50), (FX + 4, FY + 130)]
            n = len(pts) - 1; u = crack * n
            d = f"M {pts[0][0]} {pts[0][1]}"
            for i in range(n):
                f = clamp(u - i)
                if f <= 0: break
                d += f" L {lerp(pts[i][0], pts[i+1][0], f):.1f} {lerp(pts[i][1], pts[i+1][1], f):.1f}"
            g.append(f"<path d='{d}' fill='none' stroke='#ffe27a' stroke-width='14' stroke-linecap='round' opacity='{0.4 + 0.5*crack:.2f}'/>")
            g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")
    # esquirlas en cada golpe
    for hit in (5.2, 5.9, 6.6, 7.0):
        k = (t - hit) / 0.5
        if 0 <= k <= 1:
            for j in range(6):
                a = -2.6 + j * 0.42
                r = 30 + 120 * k
                cx = FX - 70 + r * math.cos(a); cy = FY - 30 + r * math.sin(a) + 160 * k * k
                g.append(f"<rect x='{cx-8:.1f}' y='{cy-8:.1f}' width='16' height='16' rx='3' fill='#c4c3cb' stroke='{INK}' stroke-width='4' "
                         f"transform='rotate({j*40 + k*300:.0f},{cx:.1f},{cy:.1f})' opacity='{1-k:.2f}'/>")
    return "".join(g)


def lirio(x, y, s, t, ph, col):
    """Lirio de mar (crinoideo): tallo segmentado y corona de brazos plumosos."""
    sw = 8 * math.sin(t * 2.2 + ph)
    tx = x + sw * 2
    g = [f"<g transform='translate({x},{y}) scale({s:.3f})'>"]
    g.append(f"<path d='M 0 0 Q {sw*1.5:.1f} -70 {sw*2:.1f} -140' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    g.append(f"<path d='M 0 0 Q {sw*1.5:.1f} -70 {sw*2:.1f} -140' fill='none' stroke='{col[1]}' stroke-width='8' stroke-linecap='round' stroke-dasharray='6 5'/>")
    for a in (-70, -35, 0, 35, 70):
        aa = math.radians(a - 90 + sw * 1.5)
        ex = sw * 2 + 70 * math.cos(aa); ey = -140 + 70 * math.sin(aa)
        g.append(f"<path d='M {sw*2:.1f} -140 Q {sw*2 + 40*math.cos(aa) + 14:.1f} {-140 + 40*math.sin(aa) - 10:.1f} {ex:.1f} {ey:.1f}' fill='none' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>")
        g.append(f"<path d='M {sw*2:.1f} -140 Q {sw*2 + 40*math.cos(aa) + 14:.1f} {-140 + 40*math.sin(aa) - 10:.1f} {ex:.1f} {ey:.1f}' fill='none' stroke='{col[0]}' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<circle cx='{sw*2:.1f}' cy='-140' r='16' fill='{col[0]}' stroke='{INK}' stroke-width='6'/>")
    g.append("</g>")
    return "".join(g)


def pez(x, y, s, col):
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s:.3f})'>"
            f"<path d='M -60 0 Q -10 -38 40 0 Q -10 38 -60 0 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M -56 0 L -90 -26 L -84 0 L -90 26 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<circle cx='18' cy='-6' r='7' fill='#fff' stroke='{INK}' stroke-width='3'/><circle cx='20' cy='-6' r='3' fill='{INK}'/></g>")


def frame(t):
    mar = seg(t, 7.0, 7.7)
    defs = (
        f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2f7fd6'/>"
        f"<stop offset='0.5' stop-color='#6fb6f0'/><stop offset='0.75' stop-color='#cde9fb'/></linearGradient>"
        f"<linearGradient id='agua' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3fd6e0'/>"
        f"<stop offset='0.6' stop-color='#1b9fb8'/><stop offset='1' stop-color='#0d6c8f'/></linearGradient>"
        f"<radialGradient id='oro'><stop offset='0' stop-color='#fff6c0' stop-opacity='1'/><stop offset='0.45' stop-color='#ffd34d' stop-opacity='0.75'/>"
        f"<stop offset='1' stop-color='#ffb020' stop-opacity='0'/></radialGradient>"
        f"<clipPath id='mclip'><path d='{MOUNT}'/></clipPath>"
        f"<clipPath id='tapa0'><path d='M {FX-128} {FY-24} Q {FX-118} {FY-132} {FX-6} {FY-134} L {FX+18} {FY-70} L {FX-14} {FY-10} L {FX+22} {FY+50} L {FX+4} {FY+130} Q {FX-104} {FY+130} {FX-128} {FY-24} Z'/></clipPath>"
        f"<clipPath id='tapa2'><path d='M {FX-6} {FY-134} Q {FX+114} {FY-132} {FX+128} {FY-32} Q {FX+134} {FY+100} {FX+4} {FY+130} L {FX+22} {FY+50} L {FX-14} {FY-10} L {FX+18} {FY-70} Z'/></clipPath>"
    )
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.04 * seg(t, 0, 6.9) + 0.30 * seg(t, 6.9, 7.8)
    sc = []
    # nubes tranquilas arriba
    for i, (cx, cy, k) in enumerate([(160, 560, 1.2), (760, 760, 1.0), (420, 300, 0.8)]):
        dx = (t * (16 + 6 * i)) % 1500 - 300
        sc.append(f"<g transform='translate({(cx + dx) % 1500 - 260:.0f},{cy}) scale({k})' opacity='{0.95*(1-mar):.2f}'>"
                  f"<path d='M0 40 Q10 -10 70 2 Q100 -46 160 -6 Q220 -26 240 40 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # picos lejanos
    sc.append(f"<path d='M -40 1500 L 190 1240 L 330 1420 L 520 1330 L 760 1420 L 905 1170 L 1120 1450 L 1120 1960 L -40 1960 Z' fill='#9db8d8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    sc.append(f"<path d='M 190 1240 L 150 1290 L 175 1285 L 195 1300 L 230 1286 Z M 905 1170 L 860 1230 L 890 1222 L 912 1240 L 945 1222 Z' fill='#ffffff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # penacho de nieve que el viento arrastra desde la cima
    for j in range(7):
        k = ((t * 0.55 + j / 7) % 1)
        px = SUMMIT[0] + 30 + k * 420; py = SUMMIT[1] - 10 - k * 60 + 10 * math.sin(t * 2 + j)
        sc.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{40 + 70*k:.0f}' ry='{18 + 18*k:.0f}' fill='#ffffff' opacity='{0.75*(1-k)*(1-mar):.2f}'/>")
    # montaña principal (Everest) por bandas: caliza gris de la cumbre, banda amarilla, roca oscura
    sc.append(f"<path d='{MOUNT}' fill='#6a5753'/>")
    sc.append("<g clip-path='url(#mclip)'>")
    sc.append(f"<path d='M -100 1420 L 1180 1360 L 1180 1960 L -100 1960 Z' fill='#6a5753'/>")
    sc.append(f"<path d='M -100 1000 L 1180 1000 L 1180 1360 L -100 1420 Z' fill='#b4b3bb'/>")
    for yy in range(1080, 1420, 46):
        sc.append(f"<path d='M -100 {yy + 40} L 1180 {yy - 20}' stroke='#9796a0' stroke-width='7'/>")
    sc.append(f"<path d='M -100 1420 L 1180 1360 L 1180 1425 L -100 1488 Z' fill='#d9b25a' stroke='{INK}' stroke-width='6'/>")
    # neveros
    sc.append(f"<path d='M -100 1800 L 120 1560 L 210 1590 L 300 1700 L 180 1760 L 260 1860 L -100 1900 Z' fill='#f4f8ff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    sc.append(f"<path d='M 830 1400 L 910 1385 L 1180 1760 L 1000 1800 L 960 1650 L 880 1600 L 900 1500 Z' fill='#f4f8ff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    sc.append(f"<path d='M 540 1040 L 500 1100 L 528 1092 L 548 1110 L 572 1090 L 600 1100 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    sc.append(f"<path d='M 600 1700 L 720 1620 L 820 1720 L 700 1780 Z' fill='#f4f8ff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    sc.append("</g>")
    sc.append(f"<path d='{MOUNT}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # repisa de nieve
    sc.append(f"<path d='M 290 {LEDGE_Y+4} Q 300 {LEDGE_Y-14} 380 {LEDGE_Y-10} Q 470 {LEDGE_Y-14} 486 {LEDGE_Y+2} Q 470 {LEDGE_Y+30} 380 {LEDGE_Y+26} Q 300 {LEDGE_Y+30} 290 {LEDGE_Y+4} Z' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
    # copos que vuelan (desaparecen bajo el mar)
    if mar < 1:
        for fx, fy, fr, sp in FLAKES:
            yy = (fy + t * sp) % H; xx = (fx + t * 70) % W
            sc.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{fr:.1f}' fill='#fff' opacity='{0.8*(1-mar):.2f}'/>")
    # MAR ANTIGUO en la revelación
    if mar > 0:
        sc.append(f"<rect x='-200' y='-200' width='{W+400}' height='{H+400}' fill='url(#agua)' opacity='{0.62*mar:.2f}'/>")
        for i in range(5):
            x0 = 80 + i * 230 + 30 * math.sin(t * 0.8 + i)
            sc.append(f"<path d='M {x0:.0f} -100 L {x0+90:.0f} -100 L {x0+260:.0f} 1960 L {x0+120:.0f} 1960 Z' fill='#ffffff' opacity='{0.10*mar:.2f}'/>")
        for i, (lx, ly, ls, ph, col) in enumerate([(250, 1640, 0.9, 0, ('#ff6fa8', '#c13c78')), (880, 1580, 1.0, 1.3, ('#ffb04a', '#c06a12')),
                                                    (380, 1800, 0.75, 2.2, ('#b77bff', '#6a3cc4')), (760, 1780, 0.8, 0.7, ('#ff6fa8', '#c13c78'))]):
            k = rebote(t, 7.05 + i * 0.1, 0.5)
            if k > 0: sc.append(lirio(lx, ly, ls * k, t, ph, col))
    sc.append(roca(t))
    sc.append(montanera(t))
    if mar > 0:
        # trilobites vivos que pasean por la ladera
        for i, (x0, y0, sp, sz) in enumerate([(900, 1500, -70, 0.55), (230, 1650, 60, 0.48)]):
            k = rebote(t, 7.1 + i * 0.15, 0.4)
            xx = x0 + sp * (t - 7.0)
            bl = 0.15 if ((t + i) % 2.3) < 0.12 else 1.0
            rot = 90 if sp > 0 else -90
            sc.append(f"<g transform='translate({xx:.1f},{y0}) rotate({rot}) scale({k:.3f})'>" + trilobites(sz, '#e88a4a', '#c0602a', True, t, bl) + "</g>")
        for i, (y0, sp, sz, col, ph) in enumerate([(1150, 200, 1.2, '#ffd23f', 0), (1110, -170, 1.0, '#ff7a45', 2), (1470, 150, 0.9, '#7df0c6', 4)]):
            xx = (60 if sp > 0 else W - 60) + sp * (t - 7.0) * 1.6
            yy = y0 + 18 * math.sin(t * 4 + ph)
            fl = 1 if sp > 0 else -1
            sc.append(f"<g transform='scale({fl},1)'>" + pez(xx * fl, yy, sz * mar, col) + "</g>")
        for bx, by, br, sp in BUBBLES:
            yy = 1950 - ((by * 1000 + (t - 7.0) * sp * 2.2) % 1100)
            sc.append(f"<circle cx='{bx + 12*math.sin(t*3 + bx):.0f}' cy='{yy:.0f}' r='{br:.1f}' fill='#ffffff' fill-opacity='0.25' stroke='#ffffff' stroke-width='4' opacity='{mar:.2f}'/>")
    s.append(zoom(FX, FY, z, "".join(sc)))
    # destello
    fl = clamp(1 - (t - 7.0) / 0.35) if t >= 7.0 else 0
    if fl > 0: s.append(f"<rect width='{W}' height='{H}' fill='#fffbe0' opacity='{0.7*fl:.2f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
