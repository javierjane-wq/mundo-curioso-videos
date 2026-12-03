"""Rana de cristal: de noche se le ve la sangre roja; al dormir de día esconde ~89 % de sus glóbulos
rojos en el hígado y se vuelve casi transparente (Taboada, Delia et al., Science 2022).

0-2,5 s  noche en la selva: la rana llega de un salto a una hoja grande; luciérnagas, luna.
2,5-5 s  de noche su corazón late y las venas rojas se ven a través de su piel verde.
5-7,3 s  amanece: el cielo se aclara, la rana bosteza, cierra los ojos y se aplana para dormir.
7,4 s    REVELACION: las venas se vacían, la sangre se junta en el hígado y el cuerpo se vuelve
         de cristal (se ven las nervaduras de la hoja a través), destellos y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.4    # la rana se vuelve transparente: golpe musical
MUSICA = 7

rng = np.random.default_rng(31)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1000), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(60)]
FIREFLIES = [(rng.uniform(60, 1020), rng.uniform(980, 1380), rng.uniform(0, 6.28), rng.uniform(0.6, 1.3)) for _ in range(16)]
SPARKS = [(rng.uniform(-260, 260), rng.uniform(-260, 160), rng.uniform(0, 6.28), rng.uniform(10, 22)) for _ in range(14)]

FX, FY = 540, 1440   # posición final de la rana


def leaf(t, day):
    """Hoja grande de la selva (vista desde arriba) donde duerme la rana."""
    sway = 1.2 * math.sin(t * 1.3)
    base = mix("#1f5a3a", "#3fae4a", day); dark = mix("#173f2b", "#2b8a3a", day)
    vein = mix("#4b8a5c", "#b8f59a", day)
    g = [f"<g transform='translate(540,1610) rotate({-14 + sway:.2f})'>"]
    # tallo
    g.append(f"<path d='M-560 10 Q-700 80 -820 260' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>")
    g.append(f"<path d='M-560 10 Q-700 80 -820 260' fill='none' stroke='{dark}' stroke-width='16' stroke-linecap='round'/>")
    g.append(f"<path d='M-580 0 Q-380 -330 260 -230 Q560 -150 660 0 Q560 150 260 230 Q-380 330 -580 0 Z' "
             f"fill='{base}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # mitad de abajo algo más oscura
    g.append(f"<path d='M-580 0 L660 0 Q560 150 260 230 Q-380 330 -580 0 Z' fill='{dark}' opacity='0.45'/>")
    # nervaduras
    g.append(f"<path d='M-580 0 L650 0' stroke='{vein}' stroke-width='12' stroke-linecap='round'/>")
    for i in range(7):
        x0 = -440 + i * 150
        for sgn in (-1, 1):
            g.append(f"<path d='M{x0} 0 Q{x0 + 70} {sgn * 90} {x0 + 170} {sgn * (200 - i * 14)}' fill='none' "
                     f"stroke='{vein}' stroke-width='7' stroke-linecap='round'/>")
    # gotas de rocío
    for dx, dy, r in ((380, -90, 16), (-300, 140, 13), (180, 150, 11)):
        g.append(f"<circle cx='{dx}' cy='{dy}' r='{r}' fill='#cfefff' stroke='{INK}' stroke-width='4' opacity='0.9'/>"
                 f"<circle cx='{dx - r * 0.35:.1f}' cy='{dy - r * 0.35:.1f}' r='{r * 0.3:.1f}' fill='#fff'/>")
    # gota que cae de la punta
    k = (t % 2.6) / 2.6
    dy = 0 if k < 0.6 else (k - 0.6) / 0.4 * 260
    g.append(f"<ellipse cx='668' cy='{14 + dy:.0f}' rx='12' ry='{15 + 4 * min(1, k * 2):.0f}' fill='#cfefff' "
             f"stroke='{INK}' stroke-width='4' opacity='{1 - max(0, (k - 0.85) / 0.15):.2f}'/>")
    g.append("</g>")
    return "".join(g)


def frog(t, day):
    """Rana de cristal original: verde lima con puntitos amarillos, ojos dorados, discos en los dedos."""
    # salto de entrada (0-1,1 s)
    hop = seg(t, 0, 1.1)
    x = lerp(250, FX, hop)
    y = FY - 300 * math.sin(math.pi * clamp(t / 1.1)) + lerp(60, 0, hop)
    land = clamp((t - 1.1) / 0.35)
    squash = 1 - 0.16 * math.sin(math.pi * land) if t > 1.1 else 1.0
    stretch = 1 + 0.12 * math.sin(math.pi * clamp(t / 1.1))
    sleep = seg(t, 5.6, 6.8)                     # se aplana para dormir
    breathe = 0.02 * math.sin(t * 2.4)
    sy = squash * (1 - 0.1 * sleep) * (1 + breathe) / stretch ** 0.3
    sx = (1 / squash ** 0.4) * (1 + 0.05 * sleep) * stretch ** 0.1
    glass = seg(t, REVELACION, 8.0)              # 0 = sangre visible, 1 = de cristal
    reveal_pop = 1 + 0.05 * math.sin(math.pi * clamp((t - REVELACION) / 0.5)) if t > REVELACION else 1
    s = 1.3 * reveal_pop

    skin = mix("#7dcf4a", "#a8f05a", day)
    skin2 = mix("#5ea83a", "#86d84a", day)
    belly = mix("#a7d98a", "#d8ffb8", day)
    body_op = lerp(0.96, 0.16, glass)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({s * sx:.4f},{s * sy:.4f})'>"]
    g.append(f"<ellipse cx='0' cy='175' rx='{230 * (1 + 0.1 * sleep):.0f}' ry='30' fill='#000' opacity='0.22'/>")

    # patas traseras dobladas
    for sg in (-1, 1):
        g.append(f"<g transform='scale({sg},1)'>")
        g.append(f"<ellipse cx='150' cy='95' rx='95' ry='62' transform='rotate(-25 150 95)' fill='{skin2}' "
                 f"fill-opacity='{body_op:.2f}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<path d='M175 140 Q235 160 250 175' fill='none' stroke='{INK}' stroke-width='24' stroke-linecap='round'/>"
                 f"<path d='M175 140 Q235 160 250 175' fill='none' stroke='{skin2}' stroke-width='12' stroke-linecap='round'/>")
        for tx, ty in ((262, 160), (270, 186), (250, 200)):
            g.append(f"<circle cx='{tx}' cy='{ty}' r='12' fill='{mix('#c9f08a', '#e8ffb0', day)}' stroke='{INK}' stroke-width='5'/>")
        g.append("</g>")

    # cuerpo
    g.append(f"<path d='M0 -150 C150 -150 215 -40 205 60 C195 150 110 175 0 175 C-110 175 -195 150 -205 60 "
             f"C-215 -40 -150 -150 0 -150 Z' fill='{skin}' fill-opacity='{body_op:.2f}' stroke='{INK}' stroke-width='{LW}'/>")
    # vientre translúcido
    g.append(f"<ellipse cx='0' cy='70' rx='130' ry='88' fill='{belly}' fill-opacity='{lerp(0.75, 0.08, glass):.2f}'/>")

    # órganos: venas, corazón e hígado
    beat = 1 + 0.12 * max(0, math.sin(t * 2 * math.pi * 1.6)) ** 3
    vein_op = 1 - glass
    red = "#e8283c"
    if vein_op > 0.02:
        vs = []
        for d in ("M0 50 Q-80 20 -150 -30", "M0 50 Q80 20 150 -30", "M0 50 Q-90 90 -160 120",
                  "M0 50 Q90 90 160 120", "M0 50 Q-20 -40 -60 -110", "M0 50 Q20 -40 60 -110"):
            vs.append(f"<path d='{d}' fill='none' stroke='{red}' stroke-width='9' stroke-linecap='round'/>")
        flow = (t * 160) % 60
        for d in ("M0 50 Q-80 20 -150 -30", "M0 50 Q80 20 150 -30", "M0 50 Q-90 90 -160 120", "M0 50 Q90 90 160 120"):
            vs.append(f"<path d='{d}' fill='none' stroke='#ff8a95' stroke-width='4' stroke-dasharray='10 50' "
                      f"stroke-dashoffset='{-flow:.0f}' stroke-linecap='round'/>")
        g.append(f"<g opacity='{vein_op:.2f}'>{''.join(vs)}</g>")
    # hígado (crece al guardar la sangre)
    lv = 1 + 0.4 * glass
    g.append(f"<g transform='translate(38,105) scale({lv:.3f})'>"
             f"<path d='M-55 -10 Q-40 -38 0 -32 Q50 -30 58 0 Q50 30 0 30 Q-48 28 -55 -10 Z' "
             f"fill='{mix('#7a2a32', '#b0152a', glass)}' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M-30 -18 Q0 -26 30 -16' fill='none' stroke='#fff' stroke-width='5' stroke-linecap='round' "
             f"opacity='{0.3 + 0.6 * glass:.2f}'/></g>")
    # corazón
    hb = beat * (1 - 0.25 * glass)
    g.append(f"<g transform='translate(-10,48) scale({hb:.3f})'>"
             f"<path d='M0 22 C-40 -4 -32 -36 -10 -30 C-4 -28 0 -22 0 -18 C0 -22 4 -28 10 -30 C32 -36 40 -4 0 22 Z' "
             f"fill='{red}' stroke='{INK}' stroke-width='5'/></g>")

    # puntitos amarillos del lomo
    for px, py in ((-120, -60), (-60, -100), (70, -95), (130, -40), (-150, 30), (150, 40), (-30, -70), (95, -10)):
        g.append(f"<circle cx='{px}' cy='{py}' r='9' fill='#ffe45c' fill-opacity='{lerp(1, 0.3, glass):.2f}'/>")
    # brillo de cristal
    g.append(f"<path d='M-150 -80 Q-120 -130 -60 -138' fill='none' stroke='#fff' stroke-width='12' stroke-linecap='round' "
             f"opacity='{0.35 + 0.55 * glass:.2f}'/>")

    # brazos delanteros
    for sg in (-1, 1):
        g.append(f"<g transform='scale({sg},1)'>")
        g.append(f"<path d='M110 40 Q150 110 120 165' fill='none' stroke='{INK}' stroke-width='34' stroke-linecap='round'/>"
                 f"<path d='M110 40 Q150 110 120 165' fill='none' stroke='{skin}' stroke-width='20' stroke-linecap='round'/>")
        for tx, ty in ((92, 178), (118, 190), (146, 180)):
            g.append(f"<circle cx='{tx}' cy='{ty}' r='13' fill='{mix('#c9f08a', '#e8ffb0', day)}' stroke='{INK}' stroke-width='5'/>")
        g.append("</g>")

    # ojos (grandes, dorados, pupila horizontal)
    yawn = math.sin(math.pi * clamp((t - 5.2) / 0.9)) if 5.2 < t < 6.1 else 0
    closed = seg(t, 6.0, 6.5)
    blink = 0.12 if ((t + 1.2) % 2.9) < 0.13 else 1.0
    lid = max(closed, 1 - blink, 0.55 * yawn)
    look = 10 * math.sin(t * 1.4) * (1 - closed)
    for sg in (-1, 1):
        ex, ey = sg * 92, -150
        g.append(f"<circle cx='{ex}' cy='{ey}' r='56' fill='{skin}' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<circle cx='{ex}' cy='{ey - 4}' r='42' fill='#f2c94c' stroke='{INK}' stroke-width='5'/>")
        g.append(f"<ellipse cx='{ex + look:.1f}' cy='{ey - 2}' rx='26' ry='13' fill='#1d1a14'/>")
        g.append(f"<circle cx='{ex - 14 + look:.1f}' cy='{ey - 18}' r='9' fill='#fff'/>")
        # párpado
        if lid > 0.02:
            h = 92 * lid
            g.append(f"<clipPath id='ce{sg + 1}'><circle cx='{ex}' cy='{ey - 4}' r='43'/></clipPath>"
                     f"<rect x='{ex - 45}' y='{ey - 50}' width='90' height='{h:.1f}' fill='{skin2}' clip-path='url(#ce{sg + 1})'/>"
                     f"<path d='M{ex - 40} {ey - 50 + h:.1f} Q{ex} {ey - 40 + h:.1f} {ex + 40} {ey - 50 + h:.1f}' "
                     f"fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # boca y garganta
    if yawn > 0.05:
        g.append(f"<ellipse cx='0' cy='-62' rx='{60 * yawn + 10:.0f}' ry='{34 * yawn:.0f}' fill='#c23a4a' stroke='{INK}' stroke-width='6'/>")
    else:
        g.append(f"<path d='M-85 -70 Q0 {-30 + 6 * closed:.0f} 85 -70' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append(f"<circle cx='-62' cy='-90' r='5' fill='{INK}'/><circle cx='62' cy='-90' r='5' fill='{INK}'/>")
    # mejillas
    g.append(f"<ellipse cx='-140' cy='-75' rx='20' ry='11' fill='#ff9aa8' opacity='0.6'/>"
             f"<ellipse cx='140' cy='-75' rx='20' ry='11' fill='#ff9aa8' opacity='0.6'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    day = seg(t, 5.0, 7.2)                       # 0 = noche, 1 = mañana
    glass = seg(t, REVELACION, 8.0)
    top = mix("#0e1640", "#5fc3f0", day); mid = mix("#1b2a66", "#9fe0f5", day); low = mix("#2c3f7a", "#ffe6a8", day)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         "<radialGradient id='sunglow'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.9'/>"
         "<stop offset='1' stop-color='#ffd27a' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='moonglow'><stop offset='0' stop-color='#e6f0ff' stop-opacity='0.55'/>"
         "<stop offset='1' stop-color='#8fb0ff' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='magic'><stop offset='0' stop-color='#eafff4' stop-opacity='{0.85 * glass:.3f}'/>"
         f"<stop offset='0.5' stop-color='#9cf5d0' stop-opacity='{0.4 * glass:.3f}'/>"
         "<stop offset='1' stop-color='#9cf5d0' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.2 * seg(t, REVELACION, 9.6)
    s.append(f"<g transform='translate({FX},{FY - 40}) scale({z:.4f}) translate({-FX},{-(FY - 40)})'>")
    # estrellas y luna (se van al amanecer)
    night = 1 - day
    for sx, sy, sr, ph in STARS:
        a = night * (0.5 + 0.5 * math.sin(t * 3 + ph))
        if a > 0.03:
            s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    my = lerp(860, 1180, day)
    if night > 0.02:
        s.append(f"<g opacity='{night:.2f}'><circle cx='250' cy='{my:.0f}' r='170' fill='url(#moonglow)'/>"
                 f"<circle cx='250' cy='{my:.0f}' r='66' fill='#f4f1d8' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='228' cy='{my - 14:.0f}' r='12' fill='#ddd6b0'/><circle cx='272' cy='{my + 18:.0f}' r='9' fill='#ddd6b0'/></g>")
    # sol que sale
    sun_y = lerp(1250, 900, day)
    if day > 0.02:
        s.append(f"<circle cx='820' cy='{sun_y:.0f}' r='260' fill='url(#sunglow)' opacity='{day:.2f}'/>"
                 f"<circle cx='820' cy='{sun_y:.0f}' r='78' fill='#ffe37a' stroke='{INK}' stroke-width='7'/>")
    # selva lejana (copas redondeadas en capas)
    c1 = mix("#16304a", "#3f9a6a", day); c2 = mix("#13283c", "#2f8455", day); c3 = mix("#0f2131", "#23703f", day)
    for col, yb, amp, ph, rr in ((c1, 1010, 30, 0.0, 95), (c2, 1090, 36, 1.7, 110), (c3, 1190, 30, 3.1, 120)):
        d = [f"M-40 {yb + 60}"]
        x = -40
        i = 0
        while x < W + 120:
            cy = yb + amp * math.sin(i * 1.9 + ph)
            d.append(f"Q{x + rr * 0.5:.0f} {cy - rr:.0f} {x + rr:.0f} {cy:.0f}")
            x += rr; i += 1
        d.append(f"L{W + 60} {H} L-40 {H} Z")
        s.append(f"<path d='{' '.join(d)}' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # hojas grandes en los bordes (balanceo)
    for bx, by, rot, sc in ((40, 1300, 35, 1.0), (1050, 1260, -40, 0.95), (-20, 1760, 20, 1.1), (1100, 1800, -25, 1.0)):
        r = rot + 4 * math.sin(t * 1.6 + bx)
        col = mix("#1b4a33", "#3a9d48", day)
        s.append(f"<g transform='translate({bx},{by}) rotate({r:.1f}) scale({sc})'>"
                 f"<path d='M0 0 Q120 -90 300 -20 Q120 70 0 0 Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M10 0 Q150 -20 290 -20' fill='none' stroke='{mix('#2f6a48', '#7bd06a', day)}' stroke-width='5'/></g>")
    s.append(leaf(t, day))
    # halo mágico tras la rana en la revelación
    if glass > 0.01:
        s.append(f"<circle cx='{FX}' cy='{FY - 20}' r='{lerp(200, 520, glass):.0f}' fill='url(#magic)'/>")
    s.append(frog(t, day))
    # luciérnagas (de noche)
    if night > 0.02:
        for fx0, fy0, ph, sp in FIREFLIES:
            fx = fx0 + 40 * math.sin(t * sp + ph); fy = fy0 + 30 * math.sin(t * sp * 1.3 + ph * 2)
            a = night * (0.45 + 0.55 * max(0, math.sin(t * 3 * sp + ph)))
            s.append(f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='16' fill='#fff59a' opacity='{a * 0.35:.2f}'/>"
                     f"<circle cx='{fx:.0f}' cy='{fy:.0f}' r='6' fill='#fffbd0' opacity='{a:.2f}'/>")
    # destellos de cristal en la revelación
    if t > REVELACION:
        for dx, dy, ph, r in SPARKS:
            k = clamp((t - REVELACION) / 0.6)
            a = k * (0.5 + 0.5 * math.sin(t * 5 + ph))
            cx, cy = FX + dx * (0.6 + 0.4 * k), FY + dy * (0.6 + 0.4 * k)
            rr = r * (0.7 + 0.3 * math.sin(t * 4 + ph))
            s.append(f"<path d='M{cx:.0f} {cy - rr:.0f} L{cx + rr * 0.25:.0f} {cy:.0f} L{cx:.0f} {cy + rr:.0f} "
                     f"L{cx - rr * 0.25:.0f} {cy:.0f} Z M{cx - rr:.0f} {cy:.0f} L{cx:.0f} {cy - rr * 0.25:.0f} "
                     f"L{cx + rr:.0f} {cy:.0f} L{cx:.0f} {cy + rr * 0.25:.0f} Z' fill='#ffffff' opacity='{a:.2f}'/>")
    s.append("</g></svg>")
    return "".join(s)
