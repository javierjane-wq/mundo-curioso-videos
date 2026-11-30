"""2026-11-30-c2 · Física: una pelota de tenis encima de un balón, soltadas juntas, rebota
unas 3 o 4 veces más alto que desde donde se soltó (Universidad de Bristol, 2015; Harvard
Natural Sciences Lecture Demonstrations).

0-2,5 s  el balón entra dando saltitos con la pelota de tenis encima (pista al aire libre).
2,5-5,6  las dos suben flotando hasta la altura de soltar (bandera verde en el poste medidor)
         y tiemblan antes de caer.
5,6-6,5  caen juntas, el balón choca con el suelo y se aplasta.
REVELACION 6,55: la pelota de tenis sale disparada muy arriba (estrella dorada en el poste),
         cielo dorado con rayos, estela, chispas y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 6.55   # la pelota de tenis sale disparada
MUSICA = 8

FLOOR = 1800          # línea donde se apoyan las pelotas
RB, RT = 110, 42       # radios del balón y de la pelota de tenis
LIFT = 45            # altura a la que se sueltan (hueco bajo el balón)
X0 = 560
APEX = 1040            # centro de la pelota de tenis en lo más alto

rng = np.random.default_rng(30)
CLOUDS = [(160, 330, 1.2), (720, 520, 1.0), (430, 800, 0.8), (980, 260, 0.9)]
SPARKS = [(rng.uniform(0, 6.28), rng.uniform(60, 200), rng.uniform(5, 11)) for _ in range(22)]
LEAVES = [(rng.uniform(0, W), rng.uniform(1150, 1500), rng.uniform(0, 6.28)) for _ in range(10)]


def blink(t, off=0.0):
    return 0.12 if ((t + off) % 2.7) < 0.12 else 1.0


def estado(t):
    """Devuelve (x, centro del balón, aplastamiento balón, centro de la pelota de tenis, aplast. tenis)."""
    rest_b = FLOOR - RB
    if t < 2.4:
        k = seg(t, 0, 2.4)
        x = lerp(240, X0, k)
        hop = abs(math.sin(t * math.pi * 1.5)) * 60 * (1 - seg(t, 1.9, 2.4))
        cb = rest_b - hop
        sq = 1.0
        ct = cb - RB - RT
        return x, cb, sq, ct, 1.0
    if t < 5.6:
        up = seg(t, 2.6, 4.4)
        cb = rest_b - LIFT * up + 6 * math.sin(t * 3) * up
        if t > 4.6:
            cb += 4 * math.sin(t * 60) * seg(t, 4.6, 5.0)   # tiemblan antes de caer
        return X0, cb, 1.0, cb - RB - RT, 1.0
    top_b = rest_b - LIFT
    if t < 6.3:
        k = clamp((t - 5.6) / 0.7)
        cb = lerp(top_b, rest_b, k * k)
        return X0, cb, 1.0, cb - RB - RT, 1.0
    if t < REVELACION:
        k = (t - 6.3) / (REVELACION - 6.3)
        sq = 1 - 0.22 * math.sin(math.pi * k)
        cb = FLOOR - RB * sq
        ct = cb - RB * sq - RT * (1 - 0.15 * math.sin(math.pi * k))
        return X0, cb, sq, ct, 1 - 0.15 * math.sin(math.pi * k)
    # después: el balón da un botecito pequeño; la de tenis sale disparada
    kb = clamp((t - REVELACION) / 0.7)
    cb = rest_b - 45 * math.sin(math.pi * kb) - 8 * math.sin(math.pi * clamp((t - REVELACION - 0.7) / 0.35))
    start = FLOOR - 2 * RB - RT
    kr = clamp((t - REVELACION) / 0.95)
    ct = lerp(start, APEX, 1 - (1 - kr) ** 2.2)
    ct += 55 * ease(clamp((t - 7.6) / 2.4))          # flota y empieza a bajar despacio
    st = 1 + 0.18 * math.sin(math.pi * clamp((t - REVELACION) / 0.35))   # se estira al salir
    return X0, cb, 1.0, ct, st


def balon(x, cy, sq, t, mareo):
    sx, sy = 2 - sq, sq
    rot = 0 if t > 2.4 else lerp(-300, 0, seg(t, 0, 2.4))
    g = [f"<g transform='translate({x:.1f},{cy + RB * (1 - sq):.1f}) scale({sx:.3f},{sy:.3f})'>"]
    g.append(f"<g transform='rotate({rot:.1f})'>")
    g.append(f"<circle r='{RB}' fill='#f07f2a' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-{RB} 0 L{RB} 0 M0 -{RB} L0 {RB}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-74 -81 Q-33 0 -74 81 M74 -81 Q33 0 74 81' fill='none' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<ellipse cx='-38' cy='-46' rx='22' ry='12' fill='#ffb36e' opacity='0.8' transform='rotate(-35 -38 -46)'/>")
    g.append("</g>")
    # cara (no gira)
    b = blink(t)
    for ex in (-30, 30):
        g.append(f"<ellipse cx='{ex}' cy='12' rx='19' ry='{23 * b:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        if b > 0.5:
            if mareo > 0.5:
                g.append(f"<path d='M{ex - 9} 3 L{ex + 9} 21 M{ex + 9} 3 L{ex - 9} 21' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
            else:
                g.append(f"<circle cx='{ex + 3}' cy='16' r='9' fill='{INK}'/><circle cx='{ex + 6}' cy='11' r='3.5' fill='#fff'/>")
    mouth = "M-16 48 Q0 62 16 48" if mareo < 0.5 else "M-14 54 Q-7 46 0 54 Q7 62 14 54"
    g.append(f"<path d='{mouth}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='-55' cy='40' rx='12' ry='7' fill='#ff5f4a' opacity='0.55'/><ellipse cx='55' cy='40' rx='12' ry='7' fill='#ff5f4a' opacity='0.55'/>")
    g.append("</g>")
    return "".join(g)


def tenis(x, cy, st, t, alegria):
    g = [f"<g transform='translate({x:.1f},{cy:.1f}) scale({1 / st:.3f},{st:.3f})'>"]
    g.append(f"<circle r='{RT}' fill='#d9ef3a' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M-30 -20 Q-6 0 -30 20 M30 -20 Q6 0 30 20' fill='none' stroke='#ffffff' stroke-width='5'/>")
    b = blink(t, 1.1)
    for ex in (-12, 12):
        g.append(f"<ellipse cx='{ex}' cy='-3' rx='8' ry='{10 * b:.1f}' fill='#fff' stroke='{INK}' stroke-width='3.5'/>")
        if b > 0.5:
            g.append(f"<circle cx='{ex + 1}' cy='{-1 - 3 * alegria:.1f}' r='4' fill='{INK}'/>")
    if alegria > 0.5:
        g.append(f"<path d='M-10 12 Q0 26 10 12 Z' fill='#c0392b' stroke='{INK}' stroke-width='3.5' stroke-linejoin='round'/>")
    else:
        g.append(f"<path d='M-7 14 Q0 19 7 14' fill='none' stroke='{INK}' stroke-width='3.5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def nube(cx, cy, sc, col):
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({sc})'>"
            f"<path d='M0 50 Q-10 0 50 10 Q80 -40 140 0 Q200 -20 210 40 Q240 60 210 80 L10 80 Q-30 75 0 50 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def frame(t):
    rv = seg(t, REVELACION, REVELACION + 0.6)      # cambio de luz
    x, cb, sqb, ct, stt = estado(t)
    s = []
    top = mix("#6ec6ff", "#ffb347", rv); mid = mix("#a8e0ff", "#ffd86b", rv); low = mix("#e3f6ff", "#fff1b8", rv)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='glow'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95 * rv:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffe066' stop-opacity='{0.5 * rv:.3f}'/>"
            f"<stop offset='1' stop-color='#ffb000' stop-opacity='0'/></radialGradient>")
    s.append(f"<rect width='{W}' height='{H}' fill='url(#sky)'/>")
    sc = []
    # rayos de luz detrás de la pelota de tenis en la revelación
    if rv > 0:
        for i in range(14):
            a = i * 2 * math.pi / 14 + t * 0.4
            a2 = a + 0.13
            R = 1300
            sc.append(f"<path d='M{x:.0f} {ct:.0f} L{x + R * math.cos(a):.0f} {ct + R * math.sin(a):.0f} "
                      f"L{x + R * math.cos(a2):.0f} {ct + R * math.sin(a2):.0f} Z' fill='#fff6c8' opacity='{0.35 * rv:.2f}'/>")
        sc.append(f"<circle cx='{x:.0f}' cy='{ct:.0f}' r='{lerp(80, 330, rv):.0f}' fill='url(#glow)'/>")
    # nubes
    for i, (cx, cy, k) in enumerate(CLOUDS):
        dx = ((cx + t * (18 + 6 * i)) % 1400) - 250
        sc.append(nube(dx, cy, k, mix("#ffffff", "#fff4d6", rv)))
    # colinas y árboles del parque
    sc.append(f"<path d='M0 1330 Q180 1230 380 1300 Q600 1210 820 1290 Q960 1240 1080 1280 L1080 1620 L0 1620 Z' fill='{mix('#7fcf6a', '#a6d65a', rv)}' stroke='{INK}' stroke-width='{LW}'/>")
    for tx, ty, tr in ((300, 1300, 70), (840, 1290, 80), (1010, 1330, 55)):
        sway = 4 * math.sin(t * 2 + tx)
        sc.append(f"<rect x='{tx - 12}' y='{ty}' width='24' height='110' fill='#8a5a36' stroke='{INK}' stroke-width='6'/>")
        sc.append(f"<circle cx='{tx + sway:.0f}' cy='{ty - tr * 0.4:.0f}' r='{tr}' fill='{mix('#3f9e4a', '#62b04a', rv)}' stroke='{INK}' stroke-width='{LW}'/>")
        sc.append(f"<circle cx='{tx - tr * 0.35 + sway:.0f}' cy='{ty - tr * 0.7:.0f}' r='{tr * 0.3:.0f}' fill='#7cc96a' opacity='0.8'/>")
    # valla
    sc.append(f"<rect x='0' y='1455' width='{W}' height='18' fill='#e8e2d0' stroke='{INK}' stroke-width='5'/>")
    for fx in range(20, W, 70):
        sc.append(f"<rect x='{fx}' y='1420' width='22' height='150' rx='6' fill='#f4efe0' stroke='{INK}' stroke-width='5'/>")
    # pista
    sc.append(f"<path d='M0 1560 L1080 1560 L1080 1920 L0 1920 Z' fill='{mix('#3d8fd6', '#4d9be0', rv)}' stroke='{INK}' stroke-width='{LW}'/>")
    sc.append(f"<path d='M0 1610 L1080 1610 M0 1900 L1080 1900' stroke='#ffffff' stroke-width='10' opacity='0.85'/>")
    sc.append(f"<ellipse cx='560' cy='1860' rx='330' ry='40' fill='none' stroke='#ffffff' stroke-width='10' opacity='0.85'/>")
    # hojas que caen
    for lx, ly, ph in LEAVES:
        yy = (ly + t * 40) % 500 + 1100
        sc.append(f"<ellipse cx='{lx + 25 * math.sin(t * 1.5 + ph):.0f}' cy='{yy:.0f}' rx='10' ry='5' fill='#6fbf4e' stroke='{INK}' stroke-width='3' transform='rotate({math.degrees(t + ph) % 360:.0f} {lx:.0f} {yy:.0f})'/>")
    # poste medidor (rayas) a la izquierda
    px = 140
    sc.append(f"<rect x='{px - 18}' y='970' width='36' height='{FLOOR - 970}' rx='10' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>")
    for i, yy in enumerate(range(990, FLOOR - 20, 80)):
        if i % 2 == 0:
            sc.append(f"<rect x='{px - 14}' y='{yy}' width='28' height='40' fill='#e94b4b'/>")
    sc.append(f"<circle cx='{px}' cy='962' r='20' fill='#ffd23f' stroke='{INK}' stroke-width='6'/>")
    # bandera verde: altura desde la que se suelta la pelota de tenis
    fl = seg(t, 3.6, 4.4)
    if fl > 0:
        fy = FLOOR - RB * 2 - RT - LIFT
        sc.append(f"<line x1='{px + 18}' y1='{fy}' x2='{lerp(px + 18, x - RT - 10, fl):.0f}' y2='{fy}' stroke='#0f9e4c' stroke-width='8' stroke-dasharray='18 12' opacity='0.9'/>")
        sc.append(f"<path d='M{px + 18} {fy - 44} L{px + 18 + 100 * fl:.0f} {fy - 22} L{px + 18} {fy} Z' fill='#19d36b' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # estrella dorada: hasta donde llega
    stf = seg(t, 7.3, 7.8)
    if stf > 0:
        sy = APEX
        sc.append(f"<line x1='{px + 18}' y1='{sy}' x2='{lerp(px + 18, x - RT - 10, stf):.0f}' y2='{sy}' stroke='#ff9f1c' stroke-width='7' stroke-dasharray='18 12'/>")
        r1, r2 = 44 * (1 + 0.12 * math.sin(t * 8)) * stf, 19 * stf
        pts = " ".join(f"{px + 75 + (r1 if j % 2 == 0 else r2) * math.cos(-math.pi / 2 + j * math.pi / 5):.1f},"
                       f"{sy + (r1 if j % 2 == 0 else r2) * math.sin(-math.pi / 2 + j * math.pi / 5):.1f}" for j in range(10))
        sc.append(f"<polygon points='{pts}' fill='#ffd23f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # sombras
    hgt_b = FLOOR - RB - cb
    sc.append(f"<ellipse cx='{x:.0f}' cy='{FLOOR + 4}' rx='{lerp(95, 55, clamp(hgt_b / 200)):.0f}' ry='16' fill='#000' opacity='0.25'/>")
    # anillo de polvo/impacto
    ki = clamp((t - 6.3) / 0.6)
    if 0 < ki < 1:
        sc.append(f"<ellipse cx='{x:.0f}' cy='{FLOOR}' rx='{lerp(90, 330, ki):.0f}' ry='{lerp(14, 48, ki):.0f}' fill='none' stroke='#ffffff' stroke-width='{lerp(14, 2, ki):.1f}' opacity='{1 - ki:.2f}'/>")
        for j in range(6):
            a = math.pi + j * math.pi / 5
            rr = lerp(60, 200, ki)
            sc.append(f"<circle cx='{x + rr * math.cos(a) * 1.3:.0f}' cy='{FLOOR - 10 + rr * math.sin(a) * 0.5:.0f}' r='{lerp(14, 4, ki):.1f}' fill='#ffffff' opacity='{1 - ki:.2f}'/>")
    # líneas de caída
    if 5.7 < t < 6.3:
        for j, dx in enumerate((-60, 0, 60)):
            sc.append(f"<line x1='{x + dx}' y1='{cb - RB - 2 * RT - 30 - 20 * j:.0f}' x2='{x + dx}' y2='{cb - RB - 2 * RT - 110 - 20 * j:.0f}' stroke='#ffffff' stroke-width='8' stroke-linecap='round' opacity='0.8'/>")
    # estela de la pelota de tenis
    if t > REVELACION:
        start = FLOOR - 2 * RB - RT
        tail = clamp(1 - (t - REVELACION - 0.9) / 1.0)
        if tail > 0:
            for j, dx in enumerate((-26, 0, 26)):
                y2 = min(start, ct + 260)
                sc.append(f"<line x1='{x + dx}' y1='{ct + RT + 12:.0f}' x2='{x + dx}' y2='{y2:.0f}' stroke='{['#fff6a8', '#ffffff', '#fff6a8'][j]}' stroke-width='{12 - 2 * abs(j - 1)}' stroke-linecap='round' opacity='{0.9 * tail:.2f}'/>")
        # chispas alrededor
        for a, rr, sz in SPARKS:
            k = clamp((t - REVELACION) / 1.6)
            if k <= 0 or k >= 1:
                continue
            aa = a + t * 1.2
            sc.append(f"<circle cx='{x + (rr * k + 20) * math.cos(aa):.0f}' cy='{ct + (rr * k + 20) * math.sin(aa):.0f}' r='{sz * (1 - k):.1f}' fill='#ffe14d' stroke='{INK}' stroke-width='2'/>")
        # chispas pequeñas que titilan cerca del final
        for j in range(6):
            a = j * math.pi / 3 + 0.4
            tw = 0.5 + 0.5 * math.sin(t * 7 + j)
            if t > 7.4:
                sc.append(f"<circle cx='{x + 85 * math.cos(a):.0f}' cy='{ct + 85 * math.sin(a):.0f}' r='{4 + 4 * tw:.1f}' fill='#ffffff' opacity='{0.9 * tw:.2f}'/>")
    mareo = 1.0 if REVELACION + 0.2 < t < 8.6 else 0.0
    sc.append(balon(x, cb, sqb, t, mareo))
    sc.append(tenis(x, ct, stt, t, 1.0 if t > REVELACION else 0.0))
    z = 1 + 0.1 * seg(t, REVELACION, REVELACION + 1.4)
    s.append(zoom(540, 1500, z, "".join(sc)))
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>{''.join(s)}</svg>"
