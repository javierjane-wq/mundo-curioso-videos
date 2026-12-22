"""2026-12-22-c2 · Química cotidiana: la barrita luminosa (glow stick).
Dentro lleva un tubito de cristal con agua oxigenada; al doblarla se rompe, los líquidos se mezclan
y dan luz por quimioluminiscencia (sin pilas ni fuego).
Protagonista: barrita luminosa con cara en un claro de bosque de noche (mitad de abajo).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso, zoom

DUR = 10.0
REVELACION = 7.1    # la barrita se enciende de verde: golpe musical
MUSICA = 6

rng = np.random.default_rng(22)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1150), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(80)]
GRASS = [(rng.uniform(-20, W + 20), rng.uniform(1560, 1900), rng.uniform(40, 75), rng.uniform(0, 6.28)) for _ in range(60)]
MOTHS = [(rng.uniform(0, 6.28), rng.uniform(250, 360), rng.uniform(0.6, 1.1)) for _ in range(5)]
SHARDS = [(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(10)]

CX, CY = 540, 1430   # centro de la barrita (punto donde se dobla)
HALF = 290           # media longitud
TW = 130             # anchura del tubo


def half_tube(sign, liquid, glow, cracked, mixing, t):
    """Media barrita (sign=-1 arriba, +1 abajo), dibujada en coordenadas locales con el pivote en 0,0."""
    y0, y1 = (0, sign * HALF)
    top, bot = min(y0, y1), max(y0, y1)
    g = []
    # tubo de plástico translúcido
    g.append(f"<rect x='{-TW/2}' y='{top}' width='{TW}' height='{bot-top}' fill='{liquid}' stroke='{INK}' stroke-width='{LW}'/>")
    # remolinos verdes al mezclarse
    if mixing > 0 and glow < 1:
        for i in range(4):
            yy = sign * (40 + i * 60 + 18 * math.sin(t * 6 + i))
            g.append(f"<ellipse cx='{14*math.sin(t*5+i*2):.1f}' cy='{yy:.1f}' rx='{38*mixing:.1f}' ry='{20*mixing:.1f}' fill='#8dff5a' opacity='{0.75*mixing*(1-glow):.2f}'/>")
    # tubito de cristal interior
    vial_top, vial_bot = (top + 70, bot) if sign < 0 else (top, bot - 70)
    vial_op = 0.9 * (1 - glow * 0.7)
    vcol = mix("#bfe9ff", "#eaffd9", glow)
    g.append(f"<rect x='-22' y='{vial_top:.0f}' width='44' height='{vial_bot-vial_top:.0f}' rx='{20 if sign<0 else 0}' fill='{vcol}' opacity='{vial_op:.2f}' stroke='#4a7d99' stroke-width='5'/>")
    g.append(f"<rect x='-12' y='{vial_top+16:.0f}' width='8' height='{max(0, vial_bot-vial_top-32):.0f}' rx='4' fill='#fff' opacity='{0.8*vial_op:.2f}'/>")
    # brillo del plástico
    g.append(f"<rect x='{-TW/2+16}' y='{top+20}' width='14' height='{bot-top-40}' rx='7' fill='#fff' opacity='0.45'/>")
    # tapón redondeado
    capy = top - 4 if sign < 0 else bot + 4
    d = (f"M{-TW/2-6} {capy} Q{-TW/2-6} {capy + sign*58} 0 {capy + sign*62} Q{TW/2+6} {capy + sign*58} {TW/2+6} {capy} Z")
    g.append(f"<path d='{d}' fill='{mix('#2bb673', '#b6ff7a', glow)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    if sign < 0:
        # anilla para colgar
        g.append(f"<circle cx='0' cy='{capy - 86}' r='24' fill='none' stroke='{INK}' stroke-width='16'/>")
        g.append(f"<circle cx='0' cy='{capy - 86}' r='24' fill='none' stroke='{mix('#2bb673', '#b6ff7a', glow)}' stroke-width='7'/>")
    return "".join(g)


def face(t, glow, worry):
    blink = 1.0 if ((t + 1.0) % 2.7) > 0.13 else 0.12
    look_down = 10 * seg(t, 2.6, 3.2) * (1 - seg(t, 4.6, 5.0))
    g = []
    for ex in (-30, 30):
        g.append(f"<ellipse cx='{ex}' cy='-190' rx='22' ry='{27*blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + 3:.1f}' cy='{-186 + look_down:.1f}' r='12' fill='{INK}'/>")
            g.append(f"<circle cx='{ex - 2:.1f}' cy='{-192 + look_down:.1f}' r='4.5' fill='#fff'/>")
    # mejillas
    for ex in (-44, 44):
        g.append(f"<ellipse cx='{ex}' cy='-150' rx='12' ry='7' fill='#ff8fa3' opacity='{0.55 + 0.4*glow:.2f}'/>")
    # boca: sonrisa -> "o" de esfuerzo -> sonrisa enorme
    if glow > 0.5:
        g.append(f"<path d='M-26 -142 Q0 -100 26 -142 Z' fill='#7a1f2b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    elif worry > 0.3:
        g.append(f"<ellipse cx='0' cy='-132' rx='11' ry='{13*worry:.1f}' fill='#7a1f2b' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-20 -140 Q0 -120 20 -140' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    return "".join(g)


def stick(t):
    x = lerp(880, CX, seg(t, 0, 1.6))
    hop = -abs(60 * math.sin(t * math.pi * 2.2)) * (1 - seg(t, 1.3, 1.7))
    bob = 6 * math.sin(t * 2.6)
    bend = 26 * seg(t, 5.0, 6.2) * (1 - seg(t, 6.6, 7.1))
    shake = (5 * math.sin(t * 70)) * seg(t, 5.0, 5.4) * (1 - seg(t, 6.1, 6.3))
    lean = 7 * math.sin(t * 2.0) * (1 - seg(t, 4.9, 5.2)) + 4 * math.sin(t * 3) * seg(t, 7.6, 8.2)
    glow = seg(t, 7.0, 7.5)
    cracked = t >= 6.2
    mixing = seg(t, 6.25, 7.0)
    liquid = mix("#e4f2dc", "#97ff63", glow)
    worry = seg(t, 4.9, 5.3) * (1 - glow)
    g = [f"<g transform='translate({x + shake:.1f},{CY + hop + bob:.1f}) rotate({lean:.2f}) scale(1.12)'>"]
    g.append(f"<ellipse cx='0' cy='{380 - hop:.0f}' rx='{150 + 60*glow:.0f}' ry='24' fill='#000' opacity='{0.3*(1-glow):.2f}'/>")
    g.append(f"<g transform='rotate({-bend:.1f})'>{half_tube(-1, liquid, glow, cracked, mixing, t)}{face(t, glow, worry)}</g>")
    g.append(f"<g transform='rotate({bend:.1f})'>{half_tube(1, liquid, glow, cracked, mixing, t)}</g>")
    # brillo pulsante alrededor del tubito de cristal (2,4-4,8 s)
    hl = seg(t, 2.4, 2.8) * (1 - seg(t, 4.6, 5.0))
    if hl > 0:
        a = hl * (0.8 + 0.2 * pulso(t, 0.6))
        g.append(f"<rect x='-56' y='-230' width='112' height='450' rx='50' fill='none' stroke='#fff27a' stroke-width='12' stroke-dasharray='26 16' opacity='{a:.2f}'/>")
    # bracitos
    arm = 14 * math.sin(t * 4) + 30 * seg(t, 7.2, 7.6)
    for s in (-1, 1):
        g.append(f"<path d='M{s*TW/2} -40 q{s*55} {-20 - arm:.0f} {s*80} {-60 - arm:.0f}' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
        g.append(f"<circle cx='{s*(TW/2+80)}' cy='{-100 - 2*arm:.0f}' r='14' fill='{mix('#2bb673', '#b6ff7a', glow)}' stroke='{INK}' stroke-width='6'/>")
    # ¡crac!: destello y esquirlas
    if cracked:
        k = clamp((t - 6.2) / 0.5)
        if k < 1:
            for i in range(10):
                ang = i * 36 + 10
                r1, r2 = 50 + 120 * k, 90 + 170 * k
                g.append(f"<line x1='{r1*math.cos(math.radians(ang)):.0f}' y1='{r1*math.sin(math.radians(ang)):.0f}' "
                         f"x2='{r2*math.cos(math.radians(ang)):.0f}' y2='{r2*math.sin(math.radians(ang)):.0f}' stroke='#fff6b0' stroke-width='10' stroke-linecap='round' opacity='{1-k:.2f}'/>")
        g.append("<path d='M-22 -14 L-6 4 L-14 14 L4 26 M22 -10 L8 6 L18 18' fill='none' stroke='#2f5d75' stroke-width='5' stroke-linecap='round' opacity='%.2f'/>" % (1 - glow * 0.8))
    g.append("</g>")
    return "".join(g)


def frame(t):
    glow = seg(t, 7.0, 7.5)
    gp = glow * (0.9 + 0.1 * pulso(t, 0.5))
    sky_top = mix("#070b24", "#0d2a2a", glow * 0.5)
    sky_low = mix("#1c2a5c", "#1f5a4a", glow * 0.6)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{sky_top}'/>"
            f"<stop offset='1' stop-color='{sky_low}'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#f4ffd8' stop-opacity='{0.95*gp:.3f}'/>"
            f"<stop offset='0.18' stop-color='#a6ff6e' stop-opacity='{0.85*gp:.3f}'/>"
            f"<stop offset='0.55' stop-color='#3fd46a' stop-opacity='{0.4*gp:.3f}'/>"
            f"<stop offset='1' stop-color='#1a8a4a' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='soft'><stop offset='0' stop-color='#9cff6a' stop-opacity='{0.35*seg(t,6.3,7.0)*(1-glow):.3f}'/>"
            f"<stop offset='1' stop-color='#9cff6a' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # estrellas que titilan (fondo tranquilo de la mitad de arriba)
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.45 * math.sin(t * 2.5 + ph)
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff8e0' opacity='{a*(1-0.4*glow):.2f}'/>")
    # luna creciente pequeña
    s.append("<g transform='translate(905,930)'><circle r='46' fill='#fff3c4' stroke='#e8c96a' stroke-width='5'/>"
             f"<circle cx='22' cy='-12' r='42' fill='{mix('#16224d', '#1a3f40', glow*0.5)}'/></g>")
    z = 1 + 0.16 * seg(t, 7.0, 8.8)
    body = []
    # montañas y bosque lejano
    m1 = mix("#18234a", "#1f5a46", glow); m2 = mix("#121a3a", "#1a4a3a", glow)
    body.append(f"<path d='M-40 1250 L150 1080 L320 1210 L520 1040 L720 1200 L900 1070 L1120 1240 L1120 1920 L-40 1920 Z' fill='{m1}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i, tx in enumerate(range(-30, 1140, 95)):
        th = 150 + 45 * ((i * 37) % 3)
        sw = 3 * math.sin(t * 1.5 + i)
        body.append(f"<path d='M{tx-58} 1340 L{tx+sw:.1f} {1340-th} L{tx+58} 1340 Z' fill='{m2}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # suelo
    g1 = mix("#1d3a35", "#3aa860", glow); g2 = mix("#173029", "#2f8a4f", glow)
    body.append(f"<path d='M-40 1360 Q300 1310 560 1350 T1120 1340 L1120 1920 L-40 1920 Z' fill='{g1}' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(f"<path d='M-40 1600 Q320 1560 620 1600 T1120 1590 L1120 1920 L-40 1920 Z' fill='{g2}' stroke='{INK}' stroke-width='{LW}'/>")
    # tienda de campaña a la izquierda
    tc = mix("#c0533a", "#d9f27a", glow * 0.6); tcd = mix("#7d2f22", "#7fb04a", glow * 0.6)
    flap = 8 * math.sin(t * 2.2)
    body.append("<g transform='translate(170,1520)'>"
                f"<path d='M-150 70 L0 -170 L150 70 Z' fill='{tc}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                f"<path d='M0 -170 L-40 70 L{40+flap:.1f} 70 Z' fill='{tcd}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                f"<line x1='0' y1='-170' x2='0' y2='-200' stroke='{INK}' stroke-width='8' stroke-linecap='round'/></g>")
    # piedras a la derecha
    rc = mix("#3a4560", "#7fbf8a", glow)
    body.append(f"<ellipse cx='930' cy='1690' rx='90' ry='52' fill='{rc}' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(f"<ellipse cx='1020' cy='1730' rx='55' ry='34' fill='{rc}' stroke='{INK}' stroke-width='7'/>")
    # brillo verde al mezclarse y gran halo al encenderse
    body.append(f"<circle cx='{CX}' cy='{CY}' r='260' fill='url(#soft)'/>")
    body.append(f"<circle cx='{CX}' cy='{CY}' r='{lerp(200, 820, glow):.0f}' fill='url(#halo)'/>")
    # hierba que se mece
    gc = mix("#3c7a52", "#6ee07a", glow)
    for gx, gy, gh, ph in GRASS:
        sw = 10 * math.sin(t * 2 + ph)
        body.append(f"<path d='M{gx-9:.0f} {gy:.0f} Q{gx+sw*0.5:.0f} {gy-gh*0.6:.0f} {gx+sw:.0f} {gy-gh:.0f} Q{gx+3:.0f} {gy-gh*0.5:.0f} {gx+9:.0f} {gy:.0f} Z' fill='{gc}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    body.append(stick(t))
    # polillas que llegan atraídas por la luz
    mt = seg(t, 7.4, 9.0)
    if mt > 0:
        for i, (ph, rad, sp) in enumerate(MOTHS):
            ang = ph + t * 2.2 * sp
            r = lerp(700, rad, mt)
            mx, my = CX + r * math.cos(ang), CY + 120 + 0.55 * r * math.sin(ang)
            fl = abs(math.sin(t * 30 + i))
            body.append(f"<g transform='translate({mx:.0f},{my:.0f}) scale(1.6)'>"
                        f"<ellipse cx='-14' cy='0' rx='16' ry='{4+10*fl:.1f}' fill='#f3ead2' stroke='{INK}' stroke-width='4'/>"
                        f"<ellipse cx='14' cy='0' rx='16' ry='{4+10*fl:.1f}' fill='#f3ead2' stroke='{INK}' stroke-width='4'/>"
                        f"<ellipse rx='5' ry='11' fill='#8a6a4a' stroke='{INK}' stroke-width='3'/></g>")
    # chispitas verdes tras encenderse
    if glow > 0:
        for i in range(14):
            a = i * 0.9 + t * 0.8
            rr = 180 + 90 * ((t * 0.7 + i * 0.37) % 1.0) * 3
            px, py = CX + rr * math.cos(a), CY + 0.8 * rr * math.sin(a)
            if py > 1060:
                s_op = glow * (1 - ((t * 0.7 + i * 0.37) % 1.0))
                body.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='7' fill='#eaffb0' opacity='{s_op:.2f}'/>")
    s.append(zoom(CX, CY, z, "".join(body)))
    s.append("</svg>")
    return "".join(s)
