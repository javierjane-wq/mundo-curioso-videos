"""2026-11-30-c4 · El faro de Alejandría medía más de 100 metros.

Anochece sobre el puerto de Alejandría. Una barca con velas entra desde la izquierda con un marinero
(ojos que parpadean). En lo alto del faro (base cuadrada, cuerpo octogonal, linterna redonda) se
enciende el fuego y su haz barre el mar. En la REVELACION el fuego estalla en luz dorada, se iluminan
las ventanas, una regla amarilla mide el faro de abajo arriba y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso

DUR = 10.0
REVELACION = 7.0
MUSICA = 8

rng = np.random.default_rng(44)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1250), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(60)]
SPARKS = [(rng.uniform(-50, 50), rng.uniform(0, 1), rng.uniform(4, 8), rng.uniform(0, 6.28)) for _ in range(14)]
WAVES = [(rng.uniform(0, W), rng.uniform(1400, 1880), rng.uniform(30, 70)) for _ in range(26)]

LX = 680            # eje del faro
BASE_Y = 1700       # pie del faro
TOP_Y = 1010        # punta de la llama
HORIZON = 1390


def fire_on(t):
    return seg(t, 2.3, 3.1)


def boom(t):
    return seg(t, 6.9, 7.6)


def lighthouse(t):
    on = fire_on(t); b = boom(t)
    stone = "#f1e3c2"; side = "#d8c295"; dark = "#b9a173"
    win = mix("#2f2a4a", "#ffd65a", clamp(on * 0.35 + b))
    g = []
    # muralla / plataforma
    g.append(f"<path d='M{LX-250} {BASE_Y+10} L{LX-230} {BASE_Y-40} L{LX+230} {BASE_Y-40} L{LX+250} {BASE_Y+10} Z' fill='{side}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i in range(-5, 6):
        g.append(f"<rect x='{LX + i*42 - 14}' y='{BASE_Y-62}' width='28' height='26' fill='{stone}' stroke='{INK}' stroke-width='6'/>")
    # cuerpo 1: torre cuadrada (ligeramente cónica)
    y0, y1 = BASE_Y - 40, 1320
    g.append(f"<path d='M{LX-125} {y0} L{LX-104} {y1} L{LX+104} {y1} L{LX+125} {y0} Z' fill='{stone}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M{LX+66} {y0} L{LX+56} {y1} L{LX+104} {y1} L{LX+125} {y0} Z' fill='{side}'/>")
    g.append(f"<path d='M{LX-125} {y0} L{LX-104} {y1} L{LX+104} {y1} L{LX+125} {y0} Z' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # hiladas de piedra
    for k in range(1, 7):
        yy = lerp(y0, y1, k / 7); hw = lerp(125, 104, k / 7)
        g.append(f"<line x1='{LX-hw+6:.0f}' y1='{yy:.0f}' x2='{LX+hw-6:.0f}' y2='{yy:.0f}' stroke='{dark}' stroke-width='4'/>")
    # ventanas
    for wy in (1600, 1500, 1400):
        for wx in (-30, 30):
            g.append(f"<rect x='{LX+wx-14}' y='{wy-30}' width='28' height='50' rx='14' fill='{win}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M{LX-40} {y0} L{LX-40} {y0-70} Q{LX} {y0-110} {LX+40} {y0-70} L{LX+40} {y0} Z' fill='#5a3b2a' stroke='{INK}' stroke-width='7'/>")
    # cornisa
    g.append(f"<rect x='{LX-125}' y='{y1-22}' width='250' height='30' rx='6' fill='{side}' stroke='{INK}' stroke-width='{LW}'/>")
    # esquinas decoradas (pequeñas figuras de piedra)
    for sx in (-1, 1):
        g.append(f"<path d='M{LX+sx*118} {y1-22} q{sx*-6} -40 {sx*-24} -46 q{sx*-14} 10 {sx*-6} 46 Z' fill='{stone}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cuerpo 2: octogonal
    y2 = 1150
    g.append(f"<rect x='{LX-75}' y='{y2}' width='150' height='{y1-22-y2}' fill='{stone}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='{LX-75}' y='{y2}' width='36' height='{y1-22-y2}' fill='{side}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='{LX+39}' y='{y2}' width='36' height='{y1-22-y2}' fill='{side}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='{LX-75}' y='{y2}' width='150' height='{y1-22-y2}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='{LX-14}' y='{y2+45}' width='28' height='56' rx='14' fill='{win}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='{LX-90}' y='{y2-20}' width='180' height='26' rx='6' fill='{side}' stroke='{INK}' stroke-width='{LW}'/>")
    # cuerpo 3: linterna redonda con columnas
    y3 = 1065
    glow = clamp(on * 0.6 + b)
    g.append(f"<rect x='{LX-50}' y='{y3}' width='100' height='{y2-20-y3}' fill='{mix('#3a2f4f', '#ffb330', glow)}' stroke='{INK}' stroke-width='{LW}'/>")
    for cx in (-38, -13, 13, 38):
        g.append(f"<rect x='{LX+cx-8}' y='{y3}' width='16' height='{y2-20-y3}' fill='{stone}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M{LX-62} {y3+4} L{LX+62} {y3+4} L{LX+50} {y3-14} L{LX-50} {y3-14} Z' fill='{side}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cuenco del fuego
    g.append(f"<path d='M{LX-40} {y3-14} Q{LX} {y3+8} {LX+40} {y3-14} Z' fill='#c47a2c' stroke='{INK}' stroke-width='6'/>")
    return "".join(g)


def flame(t):
    on = fire_on(t); b = boom(t)
    if on <= 0.01:
        return ""
    s = on * (1 + 0.3 * b)
    fl = 1 + 0.08 * math.sin(t * 19) + 0.05 * math.sin(t * 31)
    g = [f"<g transform='translate({LX},1052) scale({s*0.9:.3f},{s*fl:.3f})'>"]
    g.append(f"<path d='M-44 0 Q-60 -40 -24 -70 Q-30 -40 -6 -50 Q-10 -90 18 -110 Q14 -70 38 -60 Q60 -30 44 0 Z' fill='#ff7a1a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("<path d='M-26 0 Q-34 -26 -12 -44 Q-8 -26 4 -34 Q6 -64 22 -74 Q20 -44 30 -30 Q38 -14 26 0 Z' fill='#ffd23f'/>")
    g.append("<path d='M-10 0 Q-14 -14 0 -26 Q12 -14 10 0 Z' fill='#fff6c8'/>")
    g.append("</g>")
    # chispas
    for dx, ph, r, ph2 in SPARKS:
        k = (t * 0.7 + ph) % 1
        a = on * (1 - k)
        g.append(f"<circle cx='{LX + dx + 14*math.sin(t*3+ph2):.0f}' cy='{1040 - k*120*(1+b):.0f}' r='{r*(1-k*0.5):.1f}' fill='#ffd23f' opacity='{a:.2f}'/>")
    return "".join(g)


def boat(t):
    bx = lerp(-40, 250, seg(t, 0, 2.8))
    wy = 1765 + 8 * math.sin(t * 2.4)
    tilt = 2.5 * math.sin(t * 2.4 + 0.8)
    b = boom(t)
    blink = 0.12 if (t % 2.7) < 0.13 or abs(t - 5.4) < 0.07 else 1.0
    look_y = lerp(0, -7, seg(t, 2.8, 3.4))
    look_x = lerp(3, 9, seg(t, 2.8, 3.4))
    g = [f"<g transform='translate({bx:.1f},{wy:.1f}) rotate({tilt:.2f})'>"]
    # mástil y vela
    g.append(f"<rect x='-8' y='-290' width='16' height='300' rx='6' fill='#8a5a34' stroke='{INK}' stroke-width='6'/>")
    bill = 18 + 6 * math.sin(t * 3.1)
    g.append(f"<path d='M-100 -260 Q{-100+bill:.0f} -180 -100 -100 L100 -100 Q{100+bill:.0f} -180 100 -260 Z' fill='#fff2d6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-98 -200 L102 -200 M-98 -160 L102 -160' stroke='#d9483b' stroke-width='14'/>")
    g.append(f"<path d='M-100 -260 Q{-100+bill:.0f} -180 -100 -100 L100 -100 Q{100+bill:.0f} -180 100 -260 Z' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<line x1='-112' y1='-262' x2='112' y2='-262' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
    # banderín
    fw = 10 * math.sin(t * 6)
    g.append(f"<path d='M0 -290 L0 -330 L{46:.0f} {-318+fw*0.4:.1f} Q30 {-312+fw:.1f} 0 -300 Z' fill='#2f8fd8' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # marinero
    g.append("<g transform='translate(-70,-62)'>")
    g.append(f"<path d='M-34 40 Q-34 0 0 -2 Q34 0 34 40 Z' fill='#e8f0f6' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='0' cy='-30' r='38' fill='#e9b58b' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-38 -36 Q-40 -76 0 -72 Q40 -76 38 -36 Q30 -54 0 -52 Q-30 -54 -38 -36 Z' fill='#3b2618' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for ex in (-13, 15):
        g.append(f"<ellipse cx='{ex}' cy='-30' rx='10' ry='{13*blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='4'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + look_x*0.5:.1f}' cy='{-30 + look_y:.1f}' r='5.5' fill='{INK}'/>")
    mo = 4 + 10 * b
    g.append(f"<ellipse cx='4' cy='-6' rx='{6 + 2*b:.1f}' ry='{mo/2:.1f}' fill='#7a2a20' stroke='{INK}' stroke-width='4'/>")
    g.append("<circle cx='-24' cy='-14' r='7' fill='#ef8f7a' opacity='0.6'/><circle cx='30' cy='-14' r='7' fill='#ef8f7a' opacity='0.6'/>")
    g.append("</g>")
    # casco
    g.append(f"<path d='M-170 -40 L170 -40 Q150 20 90 30 L-100 30 Q-160 20 -170 -40 Z' fill='#b5652f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M170 -40 Q196 -60 200 -92' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>")
    g.append(f"<path d='M170 -40 Q196 -60 200 -92' fill='none' stroke='#b5652f' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<path d='M-160 -16 L156 -16' stroke='#7d3f1c' stroke-width='7'/>")
    # ojo pintado en la proa
    g.append(f"<ellipse cx='118' cy='-24' rx='16' ry='9' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='120' cy='-24' r='5' fill='{INK}'/>")
    # remos
    ro = 10 * math.sin(t * 3)
    for rx in (-60, 20):
        g.append(f"<line x1='{rx}' y1='-20' x2='{rx - 50 + ro:.0f}' y2='70' stroke='#8a5a34' stroke-width='10' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def ruler(t):
    k = seg(t, 6.95, 7.65)
    if k <= 0:
        return ""
    x = 860; yb = BASE_Y - 10; yt = lerp(yb, TOP_Y + 20, k)
    g = [f"<line x1='{x}' y1='{yb}' x2='{x}' y2='{yt:.0f}' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>",
         f"<line x1='{x}' y1='{yb}' x2='{x}' y2='{yt:.0f}' stroke='#ffd23f' stroke-width='10' stroke-linecap='round'/>"]
    n = int(12 * k)
    for i in range(n + 1):
        yy = lerp(yb, TOP_Y + 20, i / 12)
        g.append(f"<line x1='{x-22}' y1='{yy:.0f}' x2='{x+22}' y2='{yy:.0f}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    for yy, d in ((yb, 1), (yt, -1)):
        g.append(f"<path d='M{x-28} {yy + d*-2:.0f} L{x} {yy + d*30:.0f} L{x+28} {yy + d*-2:.0f} Z' fill='#ffd23f' stroke='{INK}' stroke-width='6' stroke-linejoin='round' transform='scale(1,1)'/>" if False else
                 f"<path d='M{x-26} {yy - d*30:.0f} L{x} {yy:.0f} L{x+26} {yy - d*30:.0f}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/>")
    # destello en la punta
    sp = 1 + 0.2 * math.sin(t * 12)
    g.append(f"<g transform='translate({x},{yt:.0f}) scale({sp*k:.2f})'><path d='M0 -40 L10 -10 L40 0 L10 10 L0 40 L-10 10 L-40 0 L-10 -10 Z' fill='#fff6c8' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    return "".join(g)


def frame(t):
    on = fire_on(t); b = boom(t)
    night = seg(t, 0, 3.2)
    top = mix(mix("#3c4f9a", "#141a3e", night), "#2a2350", b * 0.5)
    mid = mix(mix("#c27aa8", "#2c3470", night), "#5a3a6a", b * 0.6)
    low = mix(mix("#ffb36b", "#4b4a86", night), "#e88a4a", b * 0.8)
    sea1 = mix("#2b6aa8", "#1b2f66", night); sea2 = mix("#1f5590", "#14244f", night)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{sea1}'/><stop offset='1' stop-color='{sea2}'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0' stop-color='#fff2b0' stop-opacity='{0.9*on:.2f}'/>"
            f"<stop offset='0.35' stop-color='#ffb340' stop-opacity='{0.45*on:.2f}'/><stop offset='1' stop-color='#ff8a20' stop-opacity='0'/></radialGradient>"
            f"<linearGradient id='beam' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#fff2b0' stop-opacity='0.55'/><stop offset='1' stop-color='#fff2b0' stop-opacity='0'/></linearGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.08 * seg(t, 6.9, 7.65)
    s.append(f"<g transform='translate({LX},1000) scale({z:.4f}) translate({-LX},-1000)'>")
    # estrellas
    for sx, sy, sr, ph in STARS:
        a = night * (0.5 + 0.5 * math.sin(t * 2.5 + ph)) * (1 - 0.5 * b)
        if a > 0.03:
            s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # luna creciente
    s.append(f"<g opacity='{0.3 + 0.7*night:.2f}'><circle cx='905' cy='760' r='52' fill='#fff4c9' stroke='{INK}' stroke-width='6'/>"
             f"<circle cx='928' cy='744' r='46' fill='{mix(mid, top, 0.5)}'/></g>")
    # nubes lejanas
    for i, (cx, cy, sc, sp) in enumerate([(160, 1180, 1.2, 12), (760, 1250, 0.9, 18), (420, 1080, 0.8, 9)]):
        dx = (cx + t * sp) % 1300 - 160
        col = mix(mix("#f3b4a0", "#3d4680", night), "#c98a6a", b * 0.6)
        s.append(f"<g transform='translate({dx:.0f},{cy}) scale({sc})' opacity='0.9'><path d='M0 40 Q20 -10 80 5 Q110 -40 170 0 Q230 -15 250 40 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # haz de luz que barre
    if on > 0.02:
        ang = 180 + 25 * math.sin(t * 1.3 - 3.3)
        for a0 in (ang, ang + 180):
            s.append(f"<g transform='translate({LX},1035) rotate({a0:.1f})' opacity='{on*(0.6 + 0.4*b):.2f}'><path d='M0 -14 L900 {-90 - 80*b:.0f} L900 {90 + 80*b:.0f} L0 14 Z' fill='url(#beam)'/></g>")
    # halo del fuego
    s.append(f"<circle cx='{LX}' cy='1030' r='{lerp(220, 760, b):.0f}' fill='url(#glow)'/>")
    # ciudad lejana en el horizonte
    city = mix(mix("#8d6a8a", "#2a2a55", night), "#6a4a5a", b * 0.5)
    s.append(f"<path d='M0 {HORIZON} L0 1330 L50 1330 L50 1300 L95 1300 L95 1335 L150 1335 L150 1310 L170 1290 L190 1310 L190 1340 L260 1340 L260 1318 L320 1318 L320 {HORIZON} Z' fill='{city}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # mar
    s.append(f"<rect x='0' y='{HORIZON}' width='{W}' height='{H-HORIZON}' fill='url(#sea)'/>")
    s.append(f"<line x1='0' y1='{HORIZON}' x2='{W}' y2='{HORIZON}' stroke='{INK}' stroke-width='7'/>")
    # reflejo dorado del fuego en el agua
    if on > 0.02:
        for i in range(10):
            yy = 1720 + i * 18
            w = (60 + i * 16) * (1 + 0.6 * b) * (0.7 + 0.3 * math.sin(t * 5 + i))
            s.append(f"<rect x='{LX - w/2:.0f}' y='{yy}' width='{w:.0f}' height='8' rx='4' fill='#ffd23f' opacity='{on*0.55:.2f}'/>")
    # olas lejanas
    for wx, wy, ww in WAVES:
        if wy > 1700: continue
        xx = (wx + t * 30) % (W + 100) - 50
        s.append(f"<path d='M{xx:.0f} {wy:.0f} q{ww/4:.0f} -12 {ww/2:.0f} 0 q{ww/4:.0f} -12 {ww/2:.0f} 0' fill='none' stroke='#8ec5ff' stroke-width='5' stroke-linecap='round' opacity='0.6'/>")
    # isla de rocas
    rock = mix("#8f7c6a", "#5c4c48", night * 0.6); rock2 = mix("#a8927a", "#6e5c54", night * 0.6)
    s.append(f"<path d='M{LX-330} 1790 Q{LX-310} 1700 {LX-250} 1690 L{LX+250} 1690 Q{LX+320} 1700 {LX+340} 1790 Z' fill='{rock}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M{LX-290} 1760 Q{LX-250} 1715 {LX-190} 1735 Q{LX-150} 1765 {LX-200} 1790 Z M{LX+190} 1745 Q{LX+250} 1712 {LX+300} 1760 L{LX+290} 1790 L{LX+200} 1790 Z' fill='{rock2}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    s.append(lighthouse(t))
    s.append(flame(t))
    s.append(ruler(t))
    s.append(boat(t))
    # espuma y olas delanteras
    for j, yy in enumerate((1800, 1850, 1900)):
        off = (t * (40 + j * 15)) % 120
        d = f"M{-120 + off:.0f} {yy} " + " ".join(f"q30 -22 60 0 q30 22 60 0" for _ in range(11))
        s.append(f"<path d='{d} L1200 1930 L-130 1930 Z' fill='{mix(sea2, '#0f1d42', j*0.3)}' stroke='{INK}' stroke-width='6'/>")
    for wx, wy, ww in WAVES:
        if wy <= 1700: continue
        xx = (wx - t * 45) % (W + 100) - 50
        s.append(f"<path d='M{xx:.0f} {wy+30:.0f} q{ww/4:.0f} -10 {ww/2:.0f} 0' fill='none' stroke='#cfe6ff' stroke-width='5' stroke-linecap='round' opacity='0.55'/>")
    s.append("</g>")
    # destello general en la revelación
    fl = clamp(1 - abs(t - 7.05) / 0.35) * 0.35
    if fl > 0.01:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff6d0' opacity='{fl:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
