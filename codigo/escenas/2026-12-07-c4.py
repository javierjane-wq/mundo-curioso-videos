"""Las pompas de jabón salen redondas aunque el aro sea cuadrado: la película de jabón se encoge
(tensión superficial) hasta la forma que encierra el aire con la menor superficie posible, la esfera.

Prado soleado (cielo con nubes que pasan, colinas, flores que se mecen, mariposa). Una rana original
entra de un salto con un pompero de aro CUADRADO. Sopla a golpes (mofletes que se hinchan, líneas de
aire) y del aro sale una pompa con forma de cuadrado redondeado que crece y tiembla. En la REVELACION
la pompa se suelta y de golpe se vuelve una esfera perfecta e irisada: destello, halo, rayos, más
pompas redondas, la rana sonríe y la cámara hace zoom hacia la pompa.
(Exploratorium «Shape of bubbles»; Stanford Science in the City «Square Bubbles – Surface Tension».)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.3    # la pompa se suelta y se vuelve redonda: golpe musical
MUSICA = 6

GROUND = 1640               # pies de la rana
FRAME_DX, FRAME_DY = 300, -400   # centro del aro respecto a la rana
FA = 105                    # medio lado del aro
PUFFS = [(2.6, 3.4), (3.8, 4.6), (5.0, 5.8), (6.2, 7.0)]

rng = np.random.default_rng(1207)
FLOWERS = [(rng.uniform(30, 1050), rng.uniform(1700, 1890), rng.uniform(0.7, 1.2), rng.choice(["#ff6fae", "#ffd23f", "#ffffff", "#b58cff"]), rng.uniform(0, 6.28)) for _ in range(13)]
GRASS = [(rng.uniform(0, W), rng.uniform(1560, 1900), rng.uniform(26, 50), rng.uniform(0, 6.28)) for _ in range(46)]
SMALL = [(rng.uniform(-0.5, 0.5), rng.uniform(0.3, 1.0), rng.uniform(18, 40), rng.uniform(0, 6.28), rng.uniform(0, 0.6)) for _ in range(10)]


def frog_x(t):
    return lerp(-20, 240, seg(t, 0, 1.6))


def frog_hop(t):
    k = clamp(t / 1.6)
    return -110 * abs(math.sin(math.pi * 2 * k)) if t < 1.6 else 0


def blowing(t):
    """0..1 intensidad de soplido (mofletes) en cada golpe de aire."""
    for a, b in PUFFS:
        if a <= t <= b:
            return math.sin(math.pi * (t - a) / (b - a))
    return 0.0


def bubble_size(t):
    """Medio lado de la pompa mientras está pegada al aro."""
    s = 0.0
    for a, b in PUFFS:
        s += seg(t, a, b)
    return FA + 24 * s


def superelipse(cx, cy, a, b, n, wob, ph, pasos=120):
    pts = []
    for i in range(pasos):
        th = 2 * math.pi * i / pasos
        c, s = math.cos(th), math.sin(th)
        x = a * math.copysign(abs(c) ** (2 / n), c)
        y = b * math.copysign(abs(s) ** (2 / n), s)
        f = 1 + wob * math.sin(3 * th + ph)
        pts.append(f"{cx + x * f:.1f},{cy + y * f:.1f}")
    return "M" + " L".join(pts) + " Z"


def pompa(d, glow=0.0):
    g = [f"<path d='{d}' fill='url(#bub)' stroke='{INK}' stroke-width='12' stroke-linejoin='round' opacity='0.9'/>",
         f"<path d='{d}' fill='none' stroke='url(#iri)' stroke-width='8' stroke-linejoin='round'/>"]
    if glow > 0:
        g.append(f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='4' stroke-linejoin='round' opacity='{0.6 * glow:.2f}'/>")
    return "".join(g)


def brillo(cx, cy, a, b):
    return (f"<path d='M{cx - a * 0.62:.0f} {cy - b * 0.12:.0f} Q{cx - a * 0.6:.0f} {cy - b * 0.6:.0f} {cx - a * 0.12:.0f} {cy - b * 0.66:.0f}' "
            f"fill='none' stroke='#ffffff' stroke-width='14' stroke-linecap='round' opacity='0.9'/>"
            f"<circle cx='{cx + a * 0.38:.0f}' cy='{cy - b * 0.5:.0f}' r='{max(6, a * 0.07):.0f}' fill='#fff' opacity='0.9'/>")


def rana(t, x, y):
    blink = 0.12 if (t % 2.9) < 0.13 or abs(t - 8.3) < 0.07 else 1.0
    bl = blowing(t)
    feliz = seg(t, 7.4, 8.1)
    g = [f"<g transform='translate({x:.1f},{y:.1f})'>",
         f"<ellipse cx='0' cy='8' rx='170' ry='22' fill='#000' opacity='0.18'/>"]
    # patas traseras dobladas
    for sx in (-1, 1):
        g.append(f"<ellipse cx='{sx * 112}' cy='-58' rx='70' ry='58' fill='#4fb648' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<path d='M{sx * 60} -6 Q{sx * 110} -26 {sx * 172} -8 Q{sx * 182} 4 {sx * 166} 8 L{sx * 70} 8 Z' fill='#4fb648' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<ellipse cx='0' cy='-120' rx='138' ry='122' fill='#5cc85a' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='0' cy='-96' rx='88' ry='80' fill='#d6f59a' stroke='{INK}' stroke-width='6'/>")
    # brazo izquierdo apoyado
    g.append(f"<path d='M-110 -140 Q-120 -70 -70 -30' fill='none' stroke='{INK}' stroke-width='40' stroke-linecap='round'/>"
             f"<path d='M-110 -140 Q-120 -70 -70 -30' fill='none' stroke='#5cc85a' stroke-width='24' stroke-linecap='round'/>")
    # cabeza
    g.append(f"<ellipse cx='0' cy='-262' rx='142' ry='96' fill='#5cc85a' stroke='{INK}' stroke-width='{LW}'/>")
    # ojos saltones
    for sx in (-1, 1):
        ex, ey = sx * 72, -340
        g.append(f"<circle cx='{ex}' cy='{ey}' r='52' fill='#5cc85a' stroke='{INK}' stroke-width='{LW}'/>")
        g.append(f"<g transform='translate({ex},{ey}) scale(1,{blink})'><circle r='37' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='10' cy='{4 - 6 * feliz:.0f}' r='19' fill='{INK}'/><circle cx='4' cy='-4' r='7' fill='#fff'/></g>")
    # mofletes y boca
    pc = 1 + 0.55 * bl
    for sx in (-1, 1):
        g.append(f"<ellipse cx='{sx * 92}' cy='-238' rx='{26 * pc:.0f}' ry='{17 * pc:.0f}' fill='#ff8fb0' opacity='0.85'/>")
    if bl > 0.05:
        g.append(f"<ellipse cx='40' cy='-232' rx='{16 + 8 * bl:.0f}' ry='{18 + 8 * bl:.0f}' fill='#8a2b3a' stroke='{INK}' stroke-width='6'/>")
    else:
        sm = lerp(16, 36, feliz)
        g.append(f"<path d='M-46 -236 Q0 {-236 + sm:.0f} 46 -236' fill='{mix('#5cc85a', '#8a2b3a', feliz)}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def brazo_y_aro(t, x, y, film):
    fx, fy = x + FRAME_DX, y + FRAME_DY
    hx, hy = x + 150, y - 160
    g = []
    # palo del pompero
    g.append(f"<line x1='{hx:.0f}' y1='{hy:.0f}' x2='{fx - 20:.0f}' y2='{fy + FA + 14:.0f}' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>"
             f"<line x1='{hx:.0f}' y1='{hy:.0f}' x2='{fx - 20:.0f}' y2='{fy + FA + 14:.0f}' stroke='#ffb23f' stroke-width='12' stroke-linecap='round'/>")
    # película dentro del aro
    if film > 0.02:
        g.append(f"<rect x='{fx - FA:.0f}' y='{fy - FA:.0f}' width='{2 * FA}' height='{2 * FA}' rx='14' fill='url(#bub)' opacity='{film:.2f}'/>")
    # aro cuadrado
    g.append(f"<rect x='{fx - FA:.0f}' y='{fy - FA:.0f}' width='{2 * FA}' height='{2 * FA}' rx='16' fill='none' stroke='{INK}' stroke-width='30'/>"
             f"<rect x='{fx - FA:.0f}' y='{fy - FA:.0f}' width='{2 * FA}' height='{2 * FA}' rx='16' fill='none' stroke='#ff5fa2' stroke-width='15'/>")
    # brazo derecho y mano que agarra el palo
    g.append(f"<path d='M{x + 100:.0f} {y - 150:.0f} Q{x + 130:.0f} {y - 120:.0f} {hx:.0f} {hy:.0f}' fill='none' stroke='{INK}' stroke-width='40' stroke-linecap='round'/>"
             f"<path d='M{x + 100:.0f} {y - 150:.0f} Q{x + 130:.0f} {y - 120:.0f} {hx:.0f} {hy:.0f}' fill='none' stroke='#5cc85a' stroke-width='24' stroke-linecap='round'/>"
             f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='24' fill='#5cc85a' stroke='{INK}' stroke-width='7'/>")
    return "".join(g)


def flor(x, y, sc, col, ph, t):
    sw = 6 * math.sin(t * 2.2 + ph)
    g = [f"<g transform='translate({x:.0f},{y:.0f}) scale({sc:.2f}) rotate({sw:.1f})'>",
         f"<path d='M0 0 Q4 -40 0 -80' fill='none' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>",
         f"<path d='M0 0 Q4 -40 0 -80' fill='none' stroke='#3e9a3a' stroke-width='6' stroke-linecap='round'/>"]
    for i in range(5):
        g.append(f"<ellipse cx='0' cy='-104' rx='13' ry='22' fill='{col}' stroke='{INK}' stroke-width='5' transform='rotate({i * 72},0,-80)'/>")
    g.append(f"<circle cx='0' cy='-80' r='13' fill='#ffb23f' stroke='{INK}' stroke-width='5'/></g>")
    return "".join(g)


def mariposa(t):
    x = (t * 70 + 120) % 1300 - 110
    y = 1060 + 50 * math.sin(t * 1.6)
    fl = 0.35 + 0.65 * abs(math.sin(t * 11))
    return (f"<g transform='translate({x:.0f},{y:.0f})'>"
            f"<g transform='scale({fl:.2f},1)'><ellipse cx='-22' cy='-10' rx='24' ry='18' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
            f"<ellipse cx='22' cy='-10' rx='24' ry='18' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>"
            f"<ellipse cx='-16' cy='12' rx='15' ry='12' fill='#ff7a45' stroke='{INK}' stroke-width='5'/>"
            f"<ellipse cx='16' cy='12' rx='15' ry='12' fill='#ff7a45' stroke='{INK}' stroke-width='5'/></g>"
            f"<ellipse cx='0' cy='0' rx='6' ry='22' fill='{INK}'/></g>")


def nube(cx, cy, sc):
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({sc})'>"
            f"<path d='M-120 30 Q-130 -20 -70 -20 Q-50 -70 10 -55 Q60 -90 100 -40 Q150 -35 140 30 Z' fill='#ffffff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def frame(t):
    rev = seg(t, 7.15, 7.65)            # morph cuadrado -> esfera
    glow = seg(t, 7.2, 8.2)
    flash = clamp(1 - abs(t - 7.35) / 0.35) * 0.45
    x = frog_x(t)
    y = GROUND + frog_hop(t)
    fx, fy = x + FRAME_DX, y + FRAME_DY

    top = mix("#5cbcf5", "#7fd3ff", glow); low = mix("#cdeeff", "#fff4d6", glow)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='bub' cx='0.42' cy='0.38' r='0.62'><stop offset='0' stop-color='#ffffff' stop-opacity='0.08'/>"
            f"<stop offset='0.7' stop-color='#bdf0ff' stop-opacity='0.32'/><stop offset='0.9' stop-color='#ffc2ec' stop-opacity='0.45'/>"
            f"<stop offset='1' stop-color='#fff2a8' stop-opacity='0.6'/></radialGradient>"
            f"<linearGradient id='iri' x1='0' y1='0' x2='1' y2='1' gradientTransform='rotate({t * 70 % 360:.0f},0.5,0.5)'>"
            f"<stop offset='0' stop-color='#ff6fd8'/><stop offset='0.3' stop-color='#ffe066'/><stop offset='0.55' stop-color='#6ff2c8'/>"
            f"<stop offset='0.8' stop-color='#5ab8ff'/><stop offset='1' stop-color='#b28cff'/></linearGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.9 * glow:.2f}'/>"
            f"<stop offset='0.55' stop-color='#ffe08a' stop-opacity='{0.45 * glow:.2f}'/><stop offset='1' stop-color='#ffe08a' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='sol'><stop offset='0' stop-color='#fff8d0' stop-opacity='0.9'/><stop offset='1' stop-color='#fff3a0' stop-opacity='0'/></radialGradient>")

    # posición de la pompa
    a_att = bubble_size(t)
    att_cx = fx + 1.35 * (a_att - FA)
    att_cy = fy - 6 * (a_att - FA) / 80
    det = seg(t, 7.15, 9.8)
    bx = lerp(att_cx, 700, seg(t, 7.15, 8.4)) + 14 * math.sin(t * 2.3) * det
    by = lerp(att_cy, 1160, seg(t, 7.15, 8.4)) - 30 * seg(t, 8.4, 10)
    R = 195
    a = lerp(a_att, R, rev) * (1 + 0.06 * math.sin(math.pi * clamp((t - 7.65) / 0.5)) * (t > 7.65))
    b = lerp(a_att * 0.94, R, rev)
    n = lerp(9.0, 2.0, rev)
    wob = (0.025 * math.sin(t * 9) if t < 7.15 else 0.03 * (1 - seg(t, 7.65, 8.6)))
    grow_on = seg(t, 2.6, 3.0)

    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    body = []
    body.append(f"<circle cx='900' cy='300' r='230' fill='url(#sol)'/>")
    for i, (cx0, cy0, sc, sp) in enumerate([(200, 330, 1.2, 16), (760, 560, 0.9, 22), (420, 820, 1.0, 12)]):
        xx = (cx0 + t * sp) % 1400 - 160
        body.append(nube(xx, cy0, sc))
    # colinas
    body.append(f"<path d='M0 1180 Q220 1060 460 1150 T900 1120 T1080 1140 L1080 1920 L0 1920 Z' fill='#8fd66a' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(f"<path d='M0 1330 Q300 1240 620 1310 T1080 1280 L1080 1920 L0 1920 Z' fill='#6cc251' stroke='{INK}' stroke-width='{LW}'/>")
    # árbol lejano
    body.append(f"<rect x='905' y='1160' width='30' height='110' fill='#9a6038' stroke='{INK}' stroke-width='7'/>"
                f"<circle cx='920' cy='1130' r='70' fill='#3e9a3a' stroke='{INK}' stroke-width='{LW}'/>")
    body.append(f"<path d='M0 1520 Q260 1470 540 1510 T1080 1500 L1080 1920 L0 1920 Z' fill='#58b046' stroke='{INK}' stroke-width='{LW}'/>")
    for gx, gy, gh, ph in GRASS:
        sw = 8 * math.sin(t * 2.5 + ph)
        body.append(f"<path d='M{gx:.0f} {gy:.0f} q{sw / 2:.0f} {-gh / 2:.0f} {sw:.0f} {-gh:.0f}' stroke='#3c8f33' stroke-width='6' fill='none' stroke-linecap='round'/>")
    body.append(mariposa(t))
    # halo y rayos de la revelación
    if glow > 0:
        body.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{R * 2.3:.0f}' fill='url(#halo)'/>")
        body.append(f"<g transform='translate({bx:.0f},{by:.0f}) rotate({t * 18:.1f})' opacity='{0.55 * glow:.2f}'>")
        for i in range(14):
            body.append(f"<path d='M-16 {-R - 30} L0 {-R - 150} L16 {-R - 30} Z' fill='#fff6b0' transform='rotate({i * 360 / 14:.1f})'/>")
        body.append("</g>")
    # rana, palo y aro
    body.append(rana(t, x, y))
    film = 1.0 if t < 2.6 else (0.0 if t < 7.15 else seg(t, 8.2, 9.0))
    body.append(brazo_y_aro(t, x, y, film))
    # líneas de aire
    bl = blowing(t)
    if bl > 0.05:
        mx, my = x + 60, y - 232
        for i, off in enumerate((-30, 0, 30)):
            k = (t * 3 + i * 0.33) % 1
            x1 = mx + 30 + 120 * k; y1 = my + off - 60 * k
            body.append(f"<path d='M{x1:.0f} {y1:.0f} q30 -16 60 -12' fill='none' stroke='#ffffff' stroke-width='9' stroke-linecap='round' opacity='{bl * (1 - k):.2f}'/>")
    # pompa
    if t >= 2.6:
        d = superelipse(bx, by, a * (0.25 + 0.75 * grow_on) if t < 3.0 else a, b, n, wob, t * 6)
        body.append(f"<g opacity='{grow_on:.2f}'>" + pompa(d, glow) + brillo(bx, by, a, b) + "</g>")
    # pompas redondas extra tras la revelación
    if t > 7.4:
        for i, (dx, dy, r, ph, dl) in enumerate(SMALL):
            k = clamp((t - 7.4 - dl) / 2.4)
            if k <= 0: continue
            ang = math.radians(-175 + i * 17 + dx * 10)
            dist = (R + 70 + 140 * dy) * ease(k)
            px = bx + dist * math.cos(ang) + 20 * math.sin(t * 2 + ph)
            py = by + 0.8 * dist * math.sin(ang) - 60 * k
            rr = r * min(1, k * 4)
            body.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{rr:.1f}' fill='url(#bub)' stroke='{INK}' stroke-width='6'/>"
                        f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{rr:.1f}' fill='none' stroke='url(#iri)' stroke-width='4'/>"
                        f"<circle cx='{px - rr * 0.35:.0f}' cy='{py - rr * 0.35:.0f}' r='{rr * 0.18:.1f}' fill='#fff'/>")
        # destellos
        for i in range(8):
            ang = i * 45 + t * 40
            rr = R + 40 + 60 * seg(t, 7.3, 8.3)
            px = bx + rr * math.cos(math.radians(ang)); py = by + rr * math.sin(math.radians(ang))
            sz = 16 * (0.6 + 0.4 * math.sin(t * 8 + i)) * glow
            body.append(f"<path d='M{px:.0f} {py - sz * 2:.0f} L{px + sz * 0.5:.0f} {py:.0f} L{px:.0f} {py + sz * 2:.0f} L{px - sz * 0.5:.0f} {py:.0f} Z' fill='#fff7c2' stroke='{INK}' stroke-width='3'/>")
    for fxx, fyy, sc, col, ph in FLOWERS:
        body.append(flor(fxx, fyy, sc, col, ph, t))
    s.append(zoom(700, 1200, 1 + 0.16 * seg(t, 7.2, 9.6), "".join(body)))
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{flash:.2f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
