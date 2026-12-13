"""2026-12-13-c4 · Física: si un rayo cae en un coche con techo de metal, los de dentro están a salvo.
No es por las ruedas de goma: la descarga recorre la carcasa de metal (chapa) y baja al suelo
(NWS «Lightning and Cars», NOAA «Lightning myths»).

Un coche rojo original llega por una carretera bajo la lluvia, de noche, con una conductora y un niño
dentro. Relámpagos lejanos, los dos miran al cielo, la nube de encima se oscurece... y en la REVELACION
un rayo cae en el techo: destello, la corriente brilla recorriendo la chapa y baja por las ruedas al
suelo con chispas, zoom de cámara; dentro, los dos siguen tan tranquilos y sonríen.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 6.4
MUSICA = 2

SUELO = 1650          # línea donde apoyan las ruedas
CX_FIN = 520          # posición final del coche

rng = np.random.default_rng(44)
RAIN = [(rng.uniform(-200, W + 200), rng.uniform(0, H), rng.uniform(26, 48), rng.uniform(900, 1300)) for _ in range(130)]
SPLASH = [(rng.uniform(20, W - 20), rng.uniform(1700, 1900), rng.uniform(0, 1), rng.uniform(0.5, 0.9)) for _ in range(22)]
SPARKS = [(rng.uniform(-1, 1), rng.uniform(0.3, 1), rng.uniform(0, 0.4)) for _ in range(40)]
HOUSES = [(110, 1290, 1.0), (300, 1305, 0.8), (790, 1295, 0.95), (960, 1310, 0.75)]
TREES = [(40, 1330, 1.0), (205, 1335, 0.8), (430, 1320, 1.1), (680, 1325, 0.9), (880, 1335, 1.05), (1050, 1320, 0.85)]

BODY = ("M -300 -78 L -300 -165 Q -298 -200 -262 -206 L -212 -212 Q -188 -318 -118 -330 L 92 -330 "
        "Q 140 -326 176 -228 L 268 -214 Q 316 -205 318 -160 L 318 -86 Q 318 -62 292 -62 L -282 -62 "
        "Q -300 -62 -300 -78 Z")
WIN_R = "M -192 -214 Q -170 -302 -114 -312 L -28 -312 L -28 -214 Z"
WIN_F = "M 0 -312 L 86 -312 Q 124 -308 154 -222 L 0 -216 Z"


def bolt_pts(x0, y0, x1, y1, n, semilla, amp):
    r = np.random.default_rng(abs(int(semilla)))
    pts = []
    for i in range(n + 1):
        k = i / n
        dx = 0 if i in (0, n) else r.uniform(-amp, amp)
        pts.append((lerp(x0, x1, k) + dx, lerp(y0, y1, k)))
    return pts


def poly(pts):
    return " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)


def persona(cx, cy, piel, pelo, tipo, t, mira_arriba, sorpresa, sonrisa):
    """Cabeza de dibujo animado mirando hacia delante (derecha), con ojos que parpadean."""
    blink = 0.12 if ((t + (0.6 if tipo == "nino" else 0)) % 2.7) < 0.13 else 1.0
    if sorpresa > 0.5 and sonrisa < 0.5:
        blink = 1.0
    r = 46 if tipo == "mujer" else 40
    g = [f"<g transform='translate({cx:.1f},{cy:.1f})'>"]
    # cuello y hombros
    g.append(f"<path d='M -46 90 Q -40 40 0 38 Q 40 40 46 90 Z' fill='{'#3fa7d6' if tipo == 'mujer' else '#ffb627'}' stroke='{INK}' stroke-width='6'/>")
    if tipo == "mujer":
        # melena por detrás
        g.append(f"<path d='M -52 10 Q -60 -60 0 -62 Q 52 -60 50 -10 L 44 40 L -52 44 Z' fill='{pelo}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='0' r='{r}' fill='{piel}' stroke='{INK}' stroke-width='6'/>")
    if tipo == "mujer":
        g.append(f"<path d='M -48 -8 Q -46 -56 4 -54 Q 40 -50 48 -20 Q 10 -38 -20 -26 Q -34 -18 -48 -8 Z' fill='{pelo}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    else:
        for bx, by in ((-30, -30), (-6, -42), (20, -36)):
            g.append(f"<circle cx='{bx}' cy='{by}' r='17' fill='{pelo}' stroke='{INK}' stroke-width='5'/>")
        g.append(f"<path d='M -38 -18 Q 0 -40 34 -22 L 34 -30 Q 0 -50 -38 -28 Z' fill='{pelo}'/>")
    ojo = 1 + 0.3 * sorpresa
    py = lerp(0, -7, mira_arriba)
    for ex in (2, 30):
        if sonrisa > 0.5:
            g.append(f"<path d='M {ex - 10} 2 Q {ex} -10 {ex + 10} 2' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
        else:
            g.append(f"<g transform='translate({ex},-2) scale({ojo:.2f},{ojo * blink:.2f})'>"
                     f"<ellipse rx='11' ry='13' fill='#fff' stroke='{INK}' stroke-width='4'/>"
                     f"<circle cx='4' cy='{py:.1f}' r='6' fill='{INK}'/><circle cx='6' cy='{py - 3:.1f}' r='2' fill='#fff'/></g>")
    # mejilla y boca
    g.append(f"<circle cx='34' cy='18' r='7' fill='#ff8a80' opacity='0.6'/>")
    if sonrisa > 0.5:
        g.append(f"<path d='M 6 22 Q 20 36 34 22 Z' fill='#7a1f1f' stroke='{INK}' stroke-width='4'/>")
    elif sorpresa > 0.5:
        g.append(f"<ellipse cx='20' cy='26' rx='6' ry='8' fill='#7a1f1f' stroke='{INK}' stroke-width='4'/>")
    else:
        g.append(f"<path d='M 10 24 Q 20 30 30 24' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def coche(t, x, carga):
    """Coche utilitario original (vista lateral, mira a la derecha), sin cara: la cara la ponen los de dentro."""
    mov = seg(t, 0, 2.4)
    andando = t < 2.4
    bob = 4 * math.sin(t * 26) if andando else 1.2 * math.sin(t * 30)
    rot = (x - (-160)) / (2 * math.pi * 62) * 360
    mira = seg(t, 2.8, 3.4) * (1 - seg(t, REVELACION + 0.9, REVELACION + 1.3))
    sorpresa = seg(t, REVELACION, REVELACION + 0.15) * (1 - seg(t, REVELACION + 0.9, REVELACION + 1.0))
    sonrisa = seg(t, REVELACION + 0.9, REVELACION + 1.0)
    g = [f"<g transform='translate({x:.1f},{SUELO}) scale(1.12)'>"]
    g.append("<defs>"
             f"<clipPath id='cr'><path d='{WIN_R}'/></clipPath><clipPath id='cf'><path d='{WIN_F}'/></clipPath></defs>")
    g.append(f"<ellipse cx='0' cy='6' rx='330' ry='22' fill='#000' opacity='0.35'/>")
    # haz de los faros sobre la lluvia
    g.append(f"<path d='M 312 -150 L 760 -250 L 760 40 Z' fill='#fff3b0' opacity='{0.16 + 0.04 * math.sin(t * 7):.3f}'/>")
    g.append(f"<g transform='translate(0,{bob:.1f})'>")
    # antena
    g.append(f"<line x1='-150' y1='-318' x2='-176' y2='-400' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='-177' cy='-404' r='7' fill='{INK}'/>")
    # carrocería
    g.append(f"<path d='{BODY}' fill='#e8453c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M -296 -128 L 316 -128 L 316 -108 L -298 -108 Z' fill='#c22f2a'/>")
    g.append(f"<path d='M -240 -200 Q -120 -214 -40 -212' fill='none' stroke='#ff8a7a' stroke-width='10' stroke-linecap='round' opacity='0.8'/>")
    # ventanillas con los ocupantes
    for clip, path in (("cr", WIN_R), ("cf", WIN_F)):
        g.append(f"<path d='{path}' fill='#9fd8f0'/>")
    g.append(f"<g clip-path='url(#cr)'>" + persona(-108, -246, "#8d5a3c", "#1d1414", "nino", t, mira, sorpresa, sonrisa) + "</g>")
    g.append(f"<g clip-path='url(#cf)'>" + persona(58, -258, "#f4c7a1", "#6b3b1f", "mujer", t, mira, sorpresa, sonrisa) + "</g>")
    for path in (WIN_R, WIN_F):
        g.append(f"<path d='{path}' fill='#ffffff' opacity='0.14' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M 40 -300 L 70 -300 L 30 -230 L 10 -230 Z' fill='#fff' opacity='0.35'/>")
    # manillas y luces
    g.append(f"<rect x='-90' y='-186' width='44' height='12' rx='6' fill='#8f1f1c' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<rect x='50' y='-186' width='44' height='12' rx='6' fill='#8f1f1c' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<path d='M 286 -176 Q 314 -174 314 -150 L 290 -146 Z' fill='#fff7c2' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<rect x='-302' y='-182' width='18' height='38' rx='6' fill='#ff2d2d' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<rect x='-306' y='-92' width='626' height='26' rx='12' fill='#4a4e5a' stroke='{INK}' stroke-width='6'/>")
    # pasos de rueda y ruedas
    for wx in (-180, 190):
        g.append(f"<path d='M {wx - 80} -66 A 80 80 0 0 1 {wx + 80} -66 Z' fill='#2a2630' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<g transform='translate({wx},-62) rotate({rot:.1f})'>"
                 f"<circle r='62' fill='#2f3138' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle r='34' fill='#c9ced6' stroke='{INK}' stroke-width='6'/>"
                 + "".join(f"<rect x='-5' y='-32' width='10' height='22' rx='4' fill='#8a909a' transform='rotate({a})'/>" for a in range(0, 360, 72))
                 + f"<circle r='9' fill='{INK}'/></g>")
    # la corriente recorre la chapa (solo tras el rayo)
    if carga > 0.01:
        fl = -t * 900
        g.append(f"<path d='{BODY}' fill='none' stroke='#5ee7ff' stroke-width='34' opacity='{0.45 * carga:.3f}' stroke-linejoin='round'/>")
        g.append(f"<path d='{BODY}' fill='none' stroke='#fffbe0' stroke-width='12' stroke-dasharray='60 40' stroke-dashoffset='{fl:.0f}' opacity='{carga:.3f}' stroke-linejoin='round'/>")
        for wx in (-180, 190):
            for j in range(2):
                pts = bolt_pts(wx - 30 + 60 * j, -70, wx - 50 + 100 * j, 6, 5, int(t * 20) + j + wx, 16)
                g.append(f"<polyline points='{poly(pts)}' fill='none' stroke='#5ee7ff' stroke-width='14' opacity='{0.6 * carga:.2f}' stroke-linejoin='round'/>")
                g.append(f"<polyline points='{poly(pts)}' fill='none' stroke='#ffffff' stroke-width='5' opacity='{carga:.2f}' stroke-linejoin='round'/>")
    g.append("</g></g>")
    return "".join(g)


def nube(cx, cy, sc, col, ink_w=7):
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({sc})'>"
            f"<path d='M -170 40 Q -190 -10 -130 -20 Q -120 -80 -50 -70 Q -10 -120 60 -80 Q 130 -90 140 -30 Q 200 -20 180 40 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='{ink_w}' stroke-linejoin='round'/></g>")


def frame(t):
    k = clamp(t / 2.4)
    x = lerp(-160, CX_FIN, 1 - (1 - k) ** 2.2)
    golpe = clamp((t - REVELACION) / 0.08) * (1 - seg(t, REVELACION + 0.1, REVELACION + 0.7))
    carga = seg(t, REVELACION, REVELACION + 0.1) * (1 - seg(t, REVELACION + 1.5, REVELACION + 2.3))
    # relámpagos lejanos (iluminan el cielo)
    lejos = 0.0
    for tf in (3.0, 4.7, 5.6):
        d = t - tf
        if 0 <= d < 0.35:
            lejos = max(lejos, (1 - d / 0.35) * (0.6 + 0.4 * math.sin(d * 60)))
    luz = max(lejos * 0.6, golpe)
    oscuro = seg(t, 4.8, 6.3)
    top = mix(mix("#151a36", "#0d1028", oscuro), "#c9d6ff", luz)
    mid = mix(mix("#2c3566", "#1f2550", oscuro), "#e6ecff", luz)
    low = mix("#4b4f86", "#f2f4ff", luz)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>"
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
         f"<radialGradient id='hit'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.9 * golpe:.3f}'/>"
         f"<stop offset='0.4' stop-color='#9ff0ff' stop-opacity='{0.5 * max(golpe, carga * 0.5):.3f}'/>"
         f"<stop offset='1' stop-color='#5ee7ff' stop-opacity='0'/></radialGradient>"
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # temblor de cámara al caer el rayo
    sh = 10 * golpe * math.sin(t * 90)
    z = 1 + 0.17 * seg(t, REVELACION, REVELACION + 1.0)
    s.append(f"<g transform='translate({sh:.1f},0)'>")
    s.append(zoom(CX_FIN, 1450, z, escena(t, x, golpe, carga, lejos, oscuro)))
    s.append("</g>")
    # destello general
    if golpe > 0.01:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='{0.55 * golpe:.3f}'/>")
    s.append("</svg>")
    return "".join(s)


def escena(t, x, golpe, carga, lejos, oscuro):
    s = []
    # nubes altas que pasan despacio
    for i, (cx, cy, sc) in enumerate([(160, 210, 1.3), (760, 150, 1.5), (470, 360, 1.0), (1000, 380, 1.1)]):
        dx = (t * (10 + 4 * i)) % 1500 - 300
        col = mix(mix("#3a4372", "#2a3058", oscuro), "#dfe6ff", lejos * 0.5 + golpe * 0.6)
        s.append(f"<g opacity='0.75'>{nube((cx + dx) % 1500 - 200, cy, sc, col, 6)}</g>")
    # rayos lejanos en el horizonte
    for tf, bx, sem in ((3.0, 180, 3), (4.7, 900, 5), (5.6, 330, 8)):
        d = t - tf
        if 0 <= d < 0.3:
            pts = bolt_pts(bx, 1020, bx + 40, 1270, 6, sem, 26)
            s.append(f"<polyline points='{poly(pts)}' fill='none' stroke='#fff7c2' stroke-width='8' opacity='{1 - d / 0.3:.2f}' stroke-linejoin='round'/>")
    # nube de tormenta baja (encima del coche)
    for i, (cx, sc) in enumerate([(130, 1.2), (420, 1.45), (720, 1.35), (990, 1.2)]):
        cy = 980 + 8 * math.sin(t * 1.3 + i)
        col = mix(mix("#3d4470", "#262a48", oscuro), "#eef2ff", max(lejos * 0.4, golpe))
        s.append(nube(cx + 12 * math.sin(t * 0.7 + i * 2), cy, sc, col))
    # brillitos en la nube antes del rayo (tensión)
    if 5.0 < t < REVELACION:
        a = clamp(math.sin(t * 37) * 2) * seg(t, 5.0, 6.2)
        s.append(f"<ellipse cx='{CX_FIN - 10}' cy='1000' rx='170' ry='60' fill='#cfe9ff' opacity='{0.35 * a:.2f}'/>")
    # colinas, casitas y árboles
    hill = mix("#1f2b46", "#7c8cc0", max(lejos * 0.5, golpe))
    s.append(f"<path d='M 0 1260 Q 180 1180 380 1240 T 760 1225 T 1080 1235 L 1080 1460 L 0 1460 Z' fill='{hill}' stroke='{INK}' stroke-width='{LW}'/>")
    for hx, hy, sc in HOUSES:
        s.append(f"<g transform='translate({hx},{hy}) scale({sc})'>"
                 f"<rect x='-50' y='-60' width='100' height='70' fill='#5a4a6e' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M -64 -58 L 0 -110 L 64 -58 Z' fill='#7d3b4a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<rect x='-30' y='-42' width='24' height='24' fill='#ffd45e' stroke='{INK}' stroke-width='4' opacity='{0.75 + 0.25 * math.sin(t * 2 + hx):.2f}'/>"
                 f"<rect x='8' y='-42' width='24' height='24' fill='#ffd45e' stroke='{INK}' stroke-width='4'/></g>")
    for tx, ty, sc in TREES:
        sw = 4 * math.sin(t * 2.2 + tx)
        s.append(f"<g transform='translate({tx},{ty}) scale({sc}) rotate({sw:.1f},0,80)'>"
                 f"<rect x='-10' y='20' width='20' height='70' fill='#4a3426' stroke='{INK}' stroke-width='5'/>"
                 f"<ellipse cx='0' cy='0' rx='52' ry='66' fill='#2f6b4a' stroke='{INK}' stroke-width='6'/></g>")
    # hierba y carretera
    s.append(f"<rect x='-20' y='1440' width='1120' height='90' fill='#2f5f3e' stroke='{INK}' stroke-width='{LW}'/>")
    road = mix("#3c404c", "#9aa0b4", golpe * 0.6)
    s.append(f"<rect x='-20' y='1520' width='1120' height='420' fill='{road}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-20' y='1536' width='1120' height='10' fill='#e8e8e8' opacity='0.7'/>")
    for dx in range(-40, 1100, 220):
        s.append(f"<rect x='{dx}' y='1790' width='120' height='18' rx='6' fill='#f2d14b' stroke='{INK}' stroke-width='4'/>")
    # reflejo del coche en el asfalto mojado
    s.append(f"<ellipse cx='{x:.0f}' cy='1760' rx='300' ry='60' fill='#e8453c' opacity='0.18'/>")
    # salpicaduras de la lluvia en el suelo
    for sx, sy, ph, sp in SPLASH:
        k = ((t * sp + ph) % 1.0)
        s.append(f"<ellipse cx='{sx:.0f}' cy='{sy:.0f}' rx='{8 + 26 * k:.1f}' ry='{3 + 7 * k:.1f}' fill='none' stroke='#b8c6ff' stroke-width='3' opacity='{0.7 * (1 - k):.2f}'/>")
    # brillo del impacto detrás del coche
    if golpe > 0.01 or carga > 0.01:
        s.append(f"<circle cx='{x:.0f}' cy='1420' r='520' fill='url(#hit)'/>")
    s.append(coche(t, x, carga))
    # el rayo principal cae en el techo (antena)
    if REVELACION <= t < REVELACION + 0.75:
        d = t - REVELACION
        a = 1.0 if d < 0.35 else (0.0 if int(d * 30) % 2 else 1 - (d - 0.35) / 0.4)
        bx, by = x - 177 * 1.12, SUELO - 404 * 1.12
        pts = bolt_pts(x + 40, 990, bx, by, 9, int(d * 12) + 1, 60)
        s.append(f"<polyline points='{poly(pts)}' fill='none' stroke='#9ff0ff' stroke-width='46' opacity='{0.45 * a:.2f}' stroke-linejoin='round'/>")
        s.append(f"<polyline points='{poly(pts)}' fill='none' stroke='#fff7c2' stroke-width='22' opacity='{a:.2f}' stroke-linejoin='round'/>")
        s.append(f"<polyline points='{poly(pts)}' fill='none' stroke='#ffffff' stroke-width='9' opacity='{a:.2f}' stroke-linejoin='round'/>")
        rama = bolt_pts(pts[3][0], pts[3][1], pts[3][0] + 130, pts[3][1] + 150, 4, 9, 22)
        s.append(f"<polyline points='{poly(rama)}' fill='none' stroke='#fff7c2' stroke-width='8' opacity='{a:.2f}' stroke-linejoin='round'/>")
    # chispas en el suelo bajo las ruedas
    if carga > 0.01:
        for i, (vx, vy, d0) in enumerate(SPARKS):
            wx = x + 1.12 * (-180 if i % 2 else 190)
            k = ((t - REVELACION - d0) * 1.6) % 1.0
            px = wx + vx * 120 * k
            py = SUELO - vy * 140 * k + 160 * k * k
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{6 * (1 - k) + 2:.1f}' fill='#fff2a8' opacity='{carga * (1 - k):.2f}'/>")
    # lluvia por delante de todo
    for rx, ry, ln, sp in RAIN:
        yy = (ry + t * sp) % (H + 100) - 50
        xx = (rx - (ry + t * sp) * 0.25) % (W + 400) - 200
        s.append(f"<line x1='{xx:.0f}' y1='{yy:.0f}' x2='{xx - ln * 0.25:.0f}' y2='{yy + ln:.0f}' stroke='#c7d3ff' stroke-width='3' opacity='0.4' stroke-linecap='round'/>")
    return "".join(s)
