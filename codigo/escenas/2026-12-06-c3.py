"""2026-12-06-c3 · El Coliseo de Roma tenía un toldo gigante (velarium) para dar sombra.

El Coliseo, visto un poco desde arriba, se llena de espectadores bajo un sol abrasador (ondas de
calor, gente abanicándose). Dos marineros en lo alto del muro tiran de las cuerdas de los mástiles
y un enorme toldo de rayas se despliega desde el borde hacia el centro, dejando un hueco abierto
sobre la arena. En la REVELACION el toldo queda extendido: el calor desaparece, destello y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.0   # el toldo queda desplegado del todo
MUSICA = 2

CX, CY, RX, RY = 540, 1330, 490, 165   # borde superior (elipse) del Coliseo
HF = 330                               # altura de la fachada
S_FIN = 0.56                           # hasta dónde llega el toldo (hueco central abierto)

rng = np.random.default_rng(21)
TUNICAS = ["#e74c3c", "#3498db", "#f1c40f", "#2ecc71", "#9b59b6", "#ffffff", "#e67e22", "#ff7eb6"]
PIELES = ["#f1c08f", "#d9a066", "#a86b3c", "#f6d2b0"]
GENTE = []
for i in range(230):
    s = rng.uniform(0.5, 0.9)
    f = rng.uniform(0, 2 * math.pi)
    GENTE.append((s, f, TUNICAS[i % len(TUNICAS)], PIELES[int(rng.integers(0, 4))],
                  rng.uniform(0, 6.28), rng.uniform(0, 1)))
GENTE.sort(key=lambda g: CY + (1 - g[0]) * 50 + RY * g[0] * math.sin(g[1]))
CALOR = [(rng.uniform(140, 940), rng.uniform(0, 1), rng.uniform(0, 6.28)) for _ in range(9)]
PINOS = [(70, 1215, 1.0), (215, 1235, 0.8), (880, 1225, 0.9), (1010, 1205, 1.1)]
CHISPAS = [(rng.uniform(0, 6.28), rng.uniform(0.6, 1.15), rng.uniform(6, 12)) for _ in range(18)]
K = 32   # gajos del toldo (y mástiles)


def cy_s(s):
    """Centro vertical de cada anillo de gradas (los de abajo se ven algo más abajo)."""
    return CY + (1 - s) * 50


def pt(s, f, dy=0.0):
    return CX + RX * s * math.cos(f), cy_s(s) + RY * s * math.sin(f) + dy


def elipse_s(s, **kw):
    attrs = " ".join(f"{k.replace('_', '-')}='{v}'" for k, v in kw.items())
    return f"<ellipse cx='{CX}' cy='{cy_s(s):.1f}' rx='{RX * s:.1f}' ry='{RY * s:.1f}' {attrs}/>"


def fondo(t, cool):
    s = []
    # sol con rayos que giran
    sx, sy = 905, 1000
    rot = t * 25
    rayos = "".join(f"<path d='M-14 -100 L0 -150 L14 -100 Z' transform='rotate({a + rot:.1f})' fill='#ffd23f' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
                    for a in range(0, 360, 30))
    late = 1 + 0.06 * math.sin(t * 7) * (1 - cool)
    s.append(f"<circle cx='{sx}' cy='{sy}' r='{170 * late:.0f}' fill='url(#solglow)'/>")
    s.append(f"<g transform='translate({sx},{sy}) scale({late:.3f})'>{rayos}"
             f"<circle r='78' fill='#ffe14d' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='-24' cy='-24' r='18' fill='#fff6b0'/></g>")
    # colinas de Roma
    s.append(f"<path d='M0 1205 Q160 1120 330 1180 T700 1170 T1080 1150 L1080 1400 L0 1400 Z' fill='#8cc56a' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 1260 Q250 1205 520 1250 T1080 1240 L1080 1400 L0 1400 Z' fill='#76b357' stroke='{INK}' stroke-width='7'/>")
    # casitas romanas
    for hx, hy, hw in ((300, 1225, 90), (640, 1215, 80), (760, 1228, 70)):
        s.append(f"<rect x='{hx}' y='{hy}' width='{hw}' height='48' fill='#f3e2c0' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M{hx - 10} {hy} L{hx + hw / 2} {hy - 30} L{hx + hw + 10} {hy} Z' fill='#d9653b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # pinos piñoneros (copa plana)
    for px, py, sc in PINOS:
        sw = 3 * math.sin(t * 1.6 + px)
        s.append(f"<g transform='translate({px},{py}) scale({sc}) rotate({sw:.2f})'>"
                 f"<path d='M-6 0 L-4 -70 L4 -70 L8 0 Z' fill='#7a4a2a' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M-75 -70 Q-70 -120 -20 -118 Q10 -140 45 -120 Q85 -118 78 -72 Z' fill='#3f8f4a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # suelo (plaza)
    s.append(f"<rect x='0' y='1300' width='{W}' height='{H - 1300}' fill='#e9d3a2'/>")
    s.append(f"<path d='M0 1300 L{W} 1300' stroke='{INK}' stroke-width='7'/>")
    for i in range(7):
        yy = 1340 + i * 90
        s.append(f"<path d='M0 {yy} L{W} {yy}' stroke='#d6bb85' stroke-width='5'/>")
    # pájaros
    for i, (bx, by, sp) in enumerate(((-100, 1085, 120), (-220, 1120, 105), (-160, 1060, 112))):
        x = (bx + t * sp) % 1300 - 100
        a = 14 * math.sin(t * 10 + i)
        s.append(f"<path d='M{x - 22:.0f} {by - a:.0f} Q{x - 10:.0f} {by - 6:.0f} {x:.0f} {by:.0f} Q{x + 10:.0f} {by - 6:.0f} {x + 22:.0f} {by - a:.0f}' "
                 f"fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    return "".join(s)


def mastil(f, t, delante):
    x, y = pt(1.0, f, -4)
    if (math.sin(f) > 0) != delante:
        return ""
    ola = 10 * math.sin(t * 8 + f * 3)
    return (f"<line x1='{x:.1f}' y1='{y:.1f}' x2='{x:.1f}' y2='{y - 78:.1f}' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
            f"<line x1='{x:.1f}' y1='{y:.1f}' x2='{x:.1f}' y2='{y - 78:.1f}' stroke='#a8743f' stroke-width='5' stroke-linecap='round'/>"
            f"<path d='M{x:.1f} {y - 80:.1f} L{x + 26:.1f} {y - 72 + ola * 0.3:.1f} L{x:.1f} {y - 62:.1f} Z' fill='#e63b2e' stroke='{INK}' stroke-width='3' stroke-linejoin='round'/>")


def gradas(t, cool):
    s = []
    # borde superior del muro y gradas
    s.append(elipse_s(1.0, fill="#efd29a", stroke=INK, stroke_width=LW))
    s.append(elipse_s(0.94, fill="#d9b47a", stroke=INK, stroke_width=6))
    for k in range(9):
        sk = 0.9 - k * 0.045
        s.append(elipse_s(sk, fill="none", stroke="#b98d56", stroke_width=4))
    # muro del podio y arena
    s.append(elipse_s(0.49, fill="#9c6b3f", stroke=INK, stroke_width=6))
    s.append(f"<ellipse cx='{CX}' cy='{cy_s(0.46) + 8:.1f}' rx='{RX * 0.45:.1f}' ry='{RY * 0.45:.1f}' fill='#f3d9a0' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<ellipse cx='{CX}' cy='{cy_s(0.46) + 8:.1f}' rx='{RX * 0.25:.1f}' ry='{RY * 0.25:.1f}' fill='none' stroke='#e2c286' stroke-width='5'/>")
    # espectadores (van llegando en 0-2,4 s)
    hot = 1 - cool
    salto = rebote(t, REVELACION + 0.1, 0.6)
    for i, (sg, f, tun, piel, ph, orden) in enumerate(GENTE):
        if t < 0.1 + orden * 2.3:
            continue
        x, y = pt(sg, f)
        y -= 3 * hot * abs(math.sin(t * 7 + ph)) + 6 * salto * (1 if (i % 2) else 0.5)
        sc = 0.75 + 0.35 * sg
        cara = mix(piel, "#ff8a6a", 0.45 * hot * seg(t, 1.5, 3.5))
        s.append(f"<g transform='translate({x:.1f},{y:.1f}) scale({sc:.2f})'>"
                 f"<ellipse cx='0' cy='9' rx='10' ry='9' fill='{tun}' stroke='{INK}' stroke-width='2.5'/>"
                 f"<circle cx='0' cy='-4' r='7.5' fill='{cara}' stroke='{INK}' stroke-width='2.5'/></g>")
    return "".join(s)


def toldo(t, p):
    if p <= 0.001:
        return ""
    s = []
    sin_ = lerp(1.0, S_FIN, p)
    gajos = []
    for k in range(K):
        fa, fb = 2 * math.pi * k / K, 2 * math.pi * (k + 1) / K
        wa = 0.012 * math.sin(t * 6 + k * 0.9)
        wb = 0.012 * math.sin(t * 6 + (k + 1) * 0.9)
        ra, rb = pt(0.985, fa, -10), pt(0.985, fb, -10)
        ia, ib = pt(sin_ + wa, fa, -10 - 8 * p), pt(sin_ + wb, fb, -10 - 8 * p)
        col = "#d9483b" if k % 2 == 0 else "#f6e7c8"
        if math.sin((fa + fb) / 2) < 0:   # mitad del fondo, un poco más oscura
            col = mix(col, "#7a4a3a", 0.12)
        gajos.append((math.sin((fa + fb) / 2),
                      f"<path d='M{ra[0]:.1f} {ra[1]:.1f} L{rb[0]:.1f} {rb[1]:.1f} L{ib[0]:.1f} {ib[1]:.1f} L{ia[0]:.1f} {ia[1]:.1f} Z' "
                      f"fill='{col}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"))
    for _, g in sorted(gajos):
        s.append(g)
    # sombra que el toldo echa en el hueco central
    s.append(f"<ellipse cx='{CX}' cy='{cy_s(sin_) - 10:.1f}' rx='{RX * sin_:.1f}' ry='{RY * sin_:.1f}' fill='none' "
             f"stroke='#3a2a40' stroke-opacity='0.22' stroke-width='{26 * p:.1f}'/>")
    # cuerdas desde los mástiles al borde interior
    for k in range(0, K, 2):
        f = 2 * math.pi * k / K
        mx, my = pt(1.0, f, -82)
        ix, iy = pt(sin_, f, -10 - 8 * p)
        s.append(f"<line x1='{mx:.1f}' y1='{my:.1f}' x2='{ix:.1f}' y2='{iy:.1f}' stroke='{INK}' stroke-width='2.5' opacity='0.8'/>")
    return "".join(s)


def fachada():
    s = []
    n = 48
    top = [(CX + RX * math.cos(math.pi * i / n), CY + RY * math.sin(math.pi * i / n)) for i in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in top)
    d += " L" + " L".join(f"{x:.1f} {y + HF:.1f}" for x, y in reversed(top)) + " Z"
    s.append(f"<path d='{d}' fill='#e9c98f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # sombreado a los lados (volumen)
    for lado in (0, 1):
        pts = top[:9] if lado == 0 else top[-9:]
        dd = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        dd += " L" + " L".join(f"{x:.1f} {y + HF:.1f}" for x, y in reversed(pts)) + " Z"
        s.append(f"<path d='{dd}' fill='#b98a52' opacity='0.35'/>")
    # cornisas
    for o in (68, 152, 240):
        s.append("<path d='M" + " L".join(f"{x:.1f} {y + o:.1f}" for x, y in top) + f"' fill='none' stroke='{INK}' stroke-width='6'/>")
        s.append("<path d='M" + " L".join(f"{x:.1f} {y + o + 7:.1f}" for x, y in top) + "' fill='none' stroke='#c99f62' stroke-width='5'/>")
    # arcos (3 pisos) y ventanitas del ático
    N = 22
    for i in range(N):
        f = math.pi * (i + 0.5) / N
        sf = math.sin(f)
        if sf < 0.16:
            continue
        x = CX + RX * math.cos(f)
        y0 = CY + RY * sf
        w = 0.62 * RX * sf * math.pi / N
        for a, b in ((82, 152), (166, 240), (254, 330)):
            yt, yb = y0 + a, y0 + b - 4
            r = w / 2
            s.append(f"<path d='M{x - r:.1f} {yb:.1f} L{x - r:.1f} {yt + r:.1f} A{r:.1f} {r:.1f} 0 0 1 {x + r:.1f} {yt + r:.1f} L{x + r:.1f} {yb:.1f} Z' "
                     f"fill='#6b4226' stroke='{INK}' stroke-width='4'/>")
        if i % 2 == 0:
            s.append(f"<rect x='{x - w * 0.22:.1f}' y='{y0 + 22:.1f}' width='{w * 0.44:.1f}' height='26' rx='3' fill='#6b4226' stroke='{INK}' stroke-width='3'/>")
        # pilastras entre arcos
        fb = math.pi * (i + 1) / N
        xb = CX + RX * math.cos(fb)
        yb0 = CY + RY * math.sin(fb)
        if math.sin(fb) > 0.16 and i < N - 1:
            s.append(f"<line x1='{xb:.1f}' y1='{yb0 + 75:.1f}' x2='{xb:.1f}' y2='{yb0 + HF - 6:.1f}' stroke='#c99f62' stroke-width='5'/>")
    return "".join(s)


def marinero(x, y, lado, t, mx, my):
    """Marinero romano: túnica a rayas, gorro rojo, ojos grandes que parpadean. Tira de la cuerda."""
    tira = seg(t, 4.9, 5.1) * (1 - seg(t, REVELACION - 0.1, REVELACION + 0.1))
    ciclo = math.sin(t * 9) * tira
    incl = lado * (-8 - 10 * tira - 5 * ciclo)
    salto = 26 * rebote(t, REVELACION + 0.05, 0.5) * (1 - seg(t, 8.4, 9.0)) + 10 * abs(math.sin(t * 5)) * seg(t, 7.6, 7.8)
    blink = 0.12 if (t + lado * 0.7) % 2.6 < 0.12 else 1.0
    feliz = seg(t, REVELACION, REVELACION + 0.3)
    hx, hy = lado * -22 + lado * 6 * ciclo, -96 + 4 * ciclo   # manos (locales)
    g = [f"<g transform='translate({x:.1f},{y - salto:.1f})'>"]
    # cuerda: de las manos a lo alto del mástil (en coordenadas globales se dibuja aparte)
    g.append(f"<g transform='rotate({incl:.1f})'>")
    g.append(f"<path d='M-9 -40 L-12 0 M9 -40 L12 0' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
             f"<path d='M-9 -40 L-12 0 M9 -40 L12 0' stroke='#d9a066' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M-26 -38 L26 -38 L19 -82 L-19 -82 Z' fill='#f7f7f2' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    for yy in (-48, -60, -72):
        g.append(f"<line x1='-22' y1='{yy}' x2='22' y2='{yy}' stroke='#2f6fd0' stroke-width='6'/>")
    if feliz > 0.5:   # brazos arriba celebrando
        g.append(f"<path d='M-17 -78 L-34 -120 M17 -78 L34 -120' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>"
                 f"<path d='M-17 -78 L-34 -120 M17 -78 L34 -120' stroke='#f1c08f' stroke-width='5' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-17 -78 L{hx:.1f} {hy:.1f} M17 -78 L{hx + lado * 8:.1f} {hy - 6:.1f}' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>"
                 f"<path d='M-17 -78 L{hx:.1f} {hy:.1f} M17 -78 L{hx + lado * 8:.1f} {hy - 6:.1f}' stroke='#f1c08f' stroke-width='5' stroke-linecap='round'/>")
    # cabeza
    g.append(f"<circle cx='0' cy='-104' r='24' fill='#f1c08f' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-24 -110 Q0 -150 24 -110 Z' fill='#e63b2e' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    for ex in (-9, 9):
        g.append(f"<g transform='translate({ex},-102) scale(1,{blink})'><ellipse rx='7' ry='8' fill='#fff' stroke='{INK}' stroke-width='2.5'/>"
                 f"<circle cx='{-lado * 1.5:.1f}' cy='1' r='3.8' fill='{INK}'/></g>")
    boca = lerp(2, 8, feliz)
    g.append(f"<path d='M-7 -91 Q0 {-91 + boca:.1f} 7 -91' fill='none' stroke='{INK}' stroke-width='3.5' stroke-linecap='round'/>")
    if feliz < 0.5 and t > 2:   # gota de sudor
        g.append(f"<path d='M{lado * -26} -118 q-5 9 0 12 q5 -3 0 -12 Z' fill='#7fd0ff' stroke='{INK}' stroke-width='2'/>")
    g.append("</g></g>")
    cuerda = ""
    if feliz < 0.5:
        rad = math.radians(incl)
        gx = x + hx * math.cos(rad) - hy * math.sin(rad)
        gy = y - salto + hx * math.sin(rad) + hy * math.cos(rad)
        cuerda = f"<line x1='{gx:.1f}' y1='{gy:.1f}' x2='{mx:.1f}' y2='{my:.1f}' stroke='#8a5a2b' stroke-width='5'/>"
    return cuerda + "".join(g)


def frame(t):
    cool = seg(t, REVELACION, REVELACION + 0.6)
    p = seg(t, 5.0, REVELACION)
    ent = seg(t, 0, 1.8)
    defs = ("<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'>"
            f"<stop offset='0' stop-color='{mix('#4aa6f0', '#58b4ff', cool)}'/>"
            f"<stop offset='0.6' stop-color='{mix('#bfe3ff', '#c8ecff', cool)}'/>"
            f"<stop offset='1' stop-color='{mix('#ffe2a0', '#f3f0d0', cool)}'/></linearGradient>"
            "<radialGradient id='solglow'><stop offset='0' stop-color='#fff3a0' stop-opacity='0.9'/>"
            "<stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # nubes tranquilas
    for i, (cx, cy, sc) in enumerate(((150, 1000, 1.0), (620, 930, 0.8))):
        dx = (t * (10 + 4 * i)) % 60
        s.append(f"<g transform='translate({cx + dx:.0f},{cy}) scale({sc})' opacity='0.9'>"
                 f"<path d='M0 40 Q10 -5 60 5 Q90 -35 140 0 Q190 -10 200 40 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    z = 1 + 0.10 * seg(t, REVELACION, REVELACION + 0.7) + 0.03 * seg(t, REVELACION + 0.7, 10)
    dy = (1 - ent) * 160
    sc0 = lerp(0.9, 1.0, ent)
    esc = []
    # sombra del Coliseo
    esc.append(f"<ellipse cx='{CX + 30}' cy='{CY + HF + 120}' rx='{RX + 40}' ry='70' fill='#000' opacity='0.18'/>")
    esc.append("".join(mastil(2 * math.pi * k / K, t, False) for k in range(K)))
    esc.append(gradas(t, cool))
    esc.append(toldo(t, p))
    esc.append(fachada())
    esc.append("".join(mastil(2 * math.pi * k / K, t, True) for k in range(K)))
    # marineros en lo alto del muro, junto a un mástil
    fL, fR = 2 * math.pi * 12 / K, 2 * math.pi * 4 / K
    for f, lado in ((fL, -1), (fR, 1)):
        mx, my = pt(1.0, f, -80)
        bx, by = pt(1.0, f + lado * -0.22, 2)
        esc.append(marinero(bx, by, lado, t, mx, my))
    # ondas de calor (desaparecen con el toldo)
    hot = 1 - cool
    if hot > 0.02:
        for x0, ph, fase in CALOR:
            k = (t * 0.45 + ph) % 1
            yb = 1290 - k * 230
            op = 0.75 * hot * math.sin(math.pi * k) * seg(t, 0.8, 2.0)
            d = f"M{x0:.0f} {yb:.0f} " + " ".join(f"Q{x0 + (14 if j % 2 == 0 else -14):.0f} {yb - 20 - j * 40:.0f} {x0:.0f} {yb - 40 - j * 40:.0f}" for j in range(3))
            s_ = f"<path d='{d}' fill='none' stroke='#fff1b8' stroke-width='7' stroke-linecap='round' opacity='{op:.2f}'/>"
            esc.append(s_)
    # chispas de la revelación
    ch = seg(t, REVELACION, REVELACION + 0.4) * (1 - seg(t, REVELACION + 1.4, REVELACION + 2.2))
    if ch > 0.01:
        for a, rr, rad in CHISPAS:
            k = seg(t, REVELACION, REVELACION + 1.2)
            x, y = pt(lerp(0.7, rr * 1.15, k), a, -30)
            esc.append(f"<g transform='translate({x:.0f},{y:.0f}) rotate({t * 120 + a * 50:.0f})' opacity='{ch:.2f}'>"
                       f"<path d='M0 {-rad * 2} L{rad * 0.5} {-rad * 0.5} L{rad * 2} 0 L{rad * 0.5} {rad * 0.5} L0 {rad * 2} L{-rad * 0.5} {rad * 0.5} L{-rad * 2} 0 L{-rad * 0.5} {-rad * 0.5} Z' fill='#fff6a0' stroke='{INK}' stroke-width='3'/></g>")
    cuerpo = "".join(esc)
    cuerpo = f"<g transform='translate(0,{dy:.1f}) translate({CX},{CY + 200}) scale({sc0:.4f}) translate({-CX},{-CY - 200})'>{cuerpo}</g>"
    s.append(zoom(CX, 1380, z, fondo(t, cool) + cuerpo))
    # calor general (tono anaranjado) que se va con la sombra
    s.append(f"<rect width='{W}' height='{H}' fill='#ff8a30' opacity='{0.10 * hot * seg(t, 1.0, 3.0):.3f}'/>")
    fl = seg(t, REVELACION, REVELACION + 0.08) * (1 - seg(t, REVELACION + 0.08, REVELACION + 0.5))
    if fl > 0.01:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff' opacity='{0.5 * fl:.2f}'/>")
    s.append("</svg>")
    return "".join(s)
