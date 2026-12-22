"""2026-12-22-c4 · Cuerpo humano: más de la mitad del cuerpo es agua (un hombre de 70 kg lleva unos 42 litros).

Un niño original entra andando por un parque. A los 2,6 s su cuerpo se vuelve «de cristal» y por
dentro empieza a subir el agua; en la REVELACION el agua sube de golpe hasta el pecho (60 %),
todo se ilumina de azul, salpican gotas y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 6.8
MUSICA = 5

rng = np.random.default_rng(22)
BUBBLES = [(rng.uniform(-110, 110), rng.uniform(0, 1), rng.uniform(5, 13), rng.uniform(60, 140)) for _ in range(26)]
DROPS = [(rng.uniform(-1, 1), rng.uniform(0.6, 1.0), rng.uniform(10, 18)) for _ in range(14)]
SPARK = [(rng.uniform(80, 1000), rng.uniform(1000, 1800), rng.uniform(0, 6.28)) for _ in range(22)]
FLOWERS = [(90, 1700, "#ff6b8a"), (230, 1810, "#ffd23f"), (870, 1730, "#ff8c42"), (990, 1840, "#ff6b8a"),
           (150, 1880, "#b388ff"), (760, 1880, "#ffd23f")]
TUFTS = [(60, 1640), (330, 1690), (700, 1660), (960, 1640), (420, 1900), (1040, 1780)]

Y_TOP, Y_BOT = 1062, 1838      # altura del niño (cabeza a pies)


def nivel(t):
    """Fracción del cuerpo llena de agua (0..0.6) con un rebote al llegar al 60 %."""
    base = lerp(0, 0.34, seg(t, 2.7, 5.0)) + lerp(0, 0.14, seg(t, 5.0, 6.6))
    salto = lerp(0, 0.12, seg(t, REVELACION, REVELACION + 0.45))
    osc = 0.025 * math.sin((t - REVELACION) * 9) * math.exp(-(t - REVELACION) * 2.2) if t > REVELACION else 0
    return base + salto + osc


def silueta(arm_l, arm_r, leg):
    """Formas que componen el cuerpo (para el clip y el relleno). Origen: centro del niño (540)."""
    p = [
        "<circle cx='0' cy='1172' r='108'/>",                                    # cabeza
        "<rect x='-30' y='1262' width='60' height='40'/>",                        # cuello
        "<rect x='-132' y='1290' width='264' height='290' rx='70'/>",             # tronco
        f"<rect x='-37' y='1300' width='74' height='270' rx='37' transform='rotate({arm_l:.1f},-118,1330) translate(-118,0) translate(0,0)'/>",
        f"<rect x='-37' y='1300' width='74' height='270' rx='37' transform='rotate({arm_r:.1f},118,1330) translate(118,0)'/>",
        f"<rect x='-112' y='1540' width='96' height='270' rx='40' transform='rotate({leg:.1f},-64,1560)'/>",
        f"<rect x='16' y='1540' width='96' height='270' rx='40' transform='rotate({-leg:.1f},64,1560)'/>",
        f"<ellipse cx='-78' cy='1812' rx='68' ry='30' transform='rotate({leg:.1f},-64,1560)'/>",
        f"<ellipse cx='78' cy='1812' rx='68' ry='30' transform='rotate({-leg:.1f},64,1560)'/>",
    ]
    return p


def con_estilo(formas, fill, stroke=True, extra=""):
    st = f" stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'" if stroke else ""
    return "".join(f.replace("/>", f" fill='{fill}'{st}{extra}/>", 1) for f in formas)


def nino(t):
    entra = seg(t, 0, 2.1)
    x = lerp(-520, 0, entra)
    andando = t < 2.2
    bob = -abs(math.sin(t * 7.5)) * 16 if andando else 3 * math.sin(t * 2.6)
    leg = 12 * math.sin(t * 7.5) if andando else 0
    swing = 16 * math.sin(t * 7.5) if andando else 4 * math.sin(t * 2.2)
    rev = seg(t, REVELACION, REVELACION + 0.4)
    # en la revelación levanta los brazos de alegría
    arm_l = lerp(14 + swing, 150, rev)
    arm_r = lerp(-14 - swing, -150, rev)
    vidrio = seg(t, 2.4, 3.3)
    formas = silueta(arm_l, arm_r, leg)
    g = [f"<g transform='translate({540 + x:.1f},{bob:.1f})'>"]
    g.append(f"<ellipse cx='0' cy='1848' rx='190' ry='26' fill='#1c5b2a' opacity='0.28'/>")
    # ---- cuerpo normal (piel, camiseta, pantalón) ----
    if vidrio < 1:
        op = 1 - vidrio
        g.append(f"<g opacity='{op:.3f}'>")
        piel, cami, pant, zap = "#f4c39b", "#ffcf3a", "#3d7be0", "#e2443b"
        g.append(con_estilo(formas[3:5], piel))                     # brazos
        g.append(con_estilo(formas[5:7], pant))                     # piernas
        g.append(con_estilo(formas[7:9], zap))                      # zapatillas
        g.append(con_estilo(formas[1:2], piel))                     # cuello
        g.append(con_estilo(formas[2:3], cami))                     # camiseta
        g.append(f"<path d='M-128 1480 L128 1480 L128 1515 Q128 1580 60 1580 L-60 1580 Q-128 1580 -128 1515 Z' fill='{pant}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
        g.append(f"<circle cx='0' cy='1390' r='34' fill='#ff7a45' stroke='{INK}' stroke-width='6'/>")
        g.append(con_estilo(formas[0:1], piel))                     # cabeza
        g.append("</g>")
    # ---- cuerpo de cristal con agua ----
    if vidrio > 0:
        lvl = nivel(t)
        yw = Y_BOT - lvl * (Y_BOT - Y_TOP)
        wcol = mix("#2f9bea", "#35c6ff", rev)
        wtop = mix("#7fd0ff", "#c9f3ff", rev)
        g.append(f"<g opacity='{vidrio:.3f}'>")
        g.append(f"<clipPath id='cuerpo'>{''.join(formas)}</clipPath>")
        # contorno único de toda la silueta: trazo doble por debajo y relleno sin trazo encima
        g.append("".join(f.replace("/>", f" fill='{INK}' stroke='{INK}' stroke-width='{2 * LW}' stroke-linejoin='round'/>", 1) for f in formas))
        g.append(con_estilo(formas, "#dff4ff", stroke=False))
        g.append("<g clip-path='url(#cuerpo)'>")
        if lvl > 0.003:
            pts = []
            for i in range(0, 25):
                xx = -300 + i * 25
                yy = yw + 10 * math.sin(xx / 38 + t * 6) + 5 * math.sin(xx / 17 - t * 9)
                pts.append(f"{xx},{yy:.1f}")
            path = "M-300 1900 L" + " L".join(pts) + " L300 1900 Z"
            g.append(f"<path d='{path}' fill='{wcol}'/>")
            g.append(f"<polyline points='{' '.join(pts)}' fill='none' stroke='{wtop}' stroke-width='14'/>")
            for bx, ph, br, sp in BUBBLES:
                yy = Y_BOT - ((ph * 700 + t * sp) % 700)
                if yy > yw + 18:
                    g.append(f"<circle cx='{bx + 10 * math.sin(t * 3 + ph * 9):.1f}' cy='{yy:.1f}' r='{br:.1f}' fill='#ffffff' opacity='0.55'/>")
        # brillo del cristal
        g.append(f"<path d='M-90 1110 Q-70 1080 -40 1075' fill='none' stroke='#ffffff' stroke-width='14' stroke-linecap='round' opacity='0.9'/>")
        g.append(f"<rect x='-108' y='1320' width='24' height='160' rx='12' fill='#ffffff' opacity='0.6'/>")
        g.append("</g>")
        g.append("</g>")
    # ---- pelo y cara (siempre) ----
    g.append(f"<path d='M-104 1150 Q-110 1060 -20 1058 Q30 1030 70 1062 Q115 1080 106 1150 Q80 1105 40 1108 Q10 1080 -20 1108 Q-60 1100 -104 1150 Z' fill='#7a4a2a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    blink = 0.12 if (t % 2.9) < 0.13 else 1.0
    ojo = lerp(1.0, 1.25, rev)
    look = lerp(10, 0, entra) if t < 2.2 else lerp(0, -4, seg(t, 3.2, 3.8)) * (1 - rev)
    for ex in (-40, 40):
        g.append(f"<g transform='translate({ex},1170) scale({ojo:.3f},{ojo * blink:.3f})'>"
                 f"<ellipse rx='24' ry='30' fill='#ffffff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{look:.1f}' cy='{lerp(4, -4, seg(t, 3.0, 3.6)) * (1 - rev):.1f}' r='13' fill='{INK}'/>"
                 f"<circle cx='{look - 5:.1f}' cy='-6' r='5' fill='#ffffff'/></g>")
    for cx in (-70, 70):
        g.append(f"<ellipse cx='{cx}' cy='1215' rx='18' ry='10' fill='#ff8fa3' opacity='0.8'/>")
    boca = lerp(0, 1, rev)
    if boca < 0.5:
        g.append(f"<path d='M-28 1222 Q0 1246 28 1222' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<path d='M-34 1218 Q0 1272 34 1218 Z' fill='#9b2b3a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # gotas que salpican en la revelación (desde la superficie del agua)
    if t > REVELACION:
        k = (t - REVELACION) / 1.4
        if k < 1:
            yw = Y_BOT - nivel(t) * (Y_BOT - Y_TOP)
            for dx, sp, r in DROPS:
                px = dx * 330 * k
                py = yw - 30 - sp * 520 * k + 600 * k * k
                g.append(f"<path d='M{px:.1f} {py - r * 1.6:.1f} Q{px + r:.1f} {py:.1f} {px:.1f} {py + r:.1f} Q{px - r:.1f} {py:.1f} {px:.1f} {py - r * 1.6:.1f} Z' "
                         f"fill='#5cc8ff' stroke='{INK}' stroke-width='4' opacity='{1 - k:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def nube(cx, cy, sc):
    return (f"<g transform='translate({cx:.0f},{cy:.0f}) scale({sc})'>"
            f"<path d='M0 60 Q-10 10 45 15 Q60 -30 115 -10 Q150 -40 190 0 Q245 0 240 60 Z' fill='#ffffff' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.6)
    top = mix("#5ab8f0", "#2a7fd6", rev); low = mix("#bfe8ff", "#8fe0ff", rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#e6fbff' stop-opacity='{0.95 * rev:.3f}'/>"
         f"<stop offset='0.45' stop-color='#6fd6ff' stop-opacity='{0.6 * rev:.3f}'/><stop offset='1' stop-color='#2a8fe0' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='sol'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.9'/><stop offset='1' stop-color='#ffe27a' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # Sol y nubes (arriba, fondo tranquilo)
    s.append("<circle cx='880' cy='330' r='190' fill='url(#sol)'/>")
    s.append(f"<circle cx='880' cy='330' r='78' fill='#ffe45c' stroke='{INK}' stroke-width='{LW}'/>")
    for i, (cx, cy, sc, v) in enumerate([(120, 520, 1.1, 18), (620, 700, 0.9, 12), (300, 860, 0.7, 22)]):
        x = (cx + t * v) % 1400 - 250
        s.append(nube(x, cy, sc))
    # pájaros lejanos
    for i in range(3):
        bx = (150 + i * 90 + t * 60) % 1300 - 120; by = 600 + i * 40 + 8 * math.sin(t * 4 + i)
        a = 10 * math.sin(t * 10 + i)
        s.append(f"<path d='M{bx - 22:.0f} {by + a:.0f} Q{bx - 10:.0f} {by - 8:.0f} {bx:.0f} {by:.0f} Q{bx + 10:.0f} {by - 8:.0f} {bx + 22:.0f} {by + a:.0f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    z = 1 + 0.16 * seg(t, REVELACION, 10)
    esc = []
    # colinas y árboles
    esc.append(f"<path d='M0 1250 Q250 1130 520 1220 T1080 1190 L1080 1920 L0 1920 Z' fill='#7cc96b' stroke='{INK}' stroke-width='{LW}'/>")
    for tx, ty, sc in ((130, 1230, 1.0), (930, 1200, 1.15)):
        sw = 4 * math.sin(t * 1.8 + tx)
        esc.append(f"<g transform='translate({tx},{ty}) scale({sc})'>"
                   f"<rect x='-16' y='-20' width='32' height='90' rx='8' fill='#8a5a3a' stroke='{INK}' stroke-width='7'/>"
                   f"<g transform='rotate({sw:.1f},0,0)'><circle cx='0' cy='-70' r='70' fill='#3faa55' stroke='{INK}' stroke-width='{LW}'/>"
                   f"<circle cx='-24' cy='-90' r='16' fill='#62c46f'/></g></g>")
    esc.append(f"<path d='M0 1420 Q300 1350 600 1410 T1080 1400 L1080 1920 L0 1920 Z' fill='#5db85a' stroke='{INK}' stroke-width='{LW}'/>")
    # camino
    esc.append(f"<path d='M330 1920 Q420 1600 520 1440 L600 1440 Q700 1620 780 1920 Z' fill='#e8d3a2' stroke='{INK}' stroke-width='7'/>")
    for fx, fy, fc in FLOWERS:
        sw = 5 * math.sin(t * 2.4 + fx)
        esc.append(f"<g transform='translate({fx},{fy}) rotate({sw:.1f})'><line x1='0' y1='0' x2='0' y2='-40' stroke='#2e7d32' stroke-width='6'/>"
                   + "".join(f"<circle cx='{14 * math.cos(a):.1f}' cy='{-48 + 14 * math.sin(a):.1f}' r='11' fill='{fc}' stroke='{INK}' stroke-width='4'/>" for a in np.linspace(0, 6.28, 5, endpoint=False))
                   + f"<circle cx='0' cy='-48' r='9' fill='#fff3b0' stroke='{INK}' stroke-width='4'/></g>")
    for gx, gy in TUFTS:
        sw = 6 * math.sin(t * 3 + gx)
        esc.append(f"<path d='M{gx - 20} {gy} Q{gx - 18 + sw:.1f} {gy - 30} {gx - 26 + sw:.1f} {gy - 44} M{gx} {gy} Q{gx + sw:.1f} {gy - 36} {gx + sw:.1f} {gy - 54} M{gx + 20} {gy} Q{gx + 18 + sw:.1f} {gy - 30} {gx + 26 + sw:.1f} {gy - 44}' "
                   f"fill='none' stroke='#2e7d32' stroke-width='7' stroke-linecap='round'/>")
    # halo azul de la revelación
    esc.append(f"<circle cx='540' cy='1420' r='{lerp(250, 640, rev):.0f}' fill='url(#halo)'/>")
    esc.append(nino(t))
    # destellos
    if rev > 0:
        for sx, sy, ph in SPARK:
            a = rev * (0.5 + 0.5 * math.sin(t * 7 + ph))
            r = 9 + 6 * math.sin(t * 5 + ph)
            esc.append(f"<path d='M{sx:.0f} {sy - 2 * r:.0f} L{sx + r * 0.5:.0f} {sy - r * 0.5:.0f} L{sx + 2 * r:.0f} {sy:.0f} L{sx + r * 0.5:.0f} {sy + r * 0.5:.0f} "
                       f"L{sx:.0f} {sy + 2 * r:.0f} L{sx - r * 0.5:.0f} {sy + r * 0.5:.0f} L{sx - 2 * r:.0f} {sy:.0f} L{sx - r * 0.5:.0f} {sy - r * 0.5:.0f} Z' fill='#ffffff' opacity='{a:.2f}'/>")
    s.append(zoom(540, 1420, z, "".join(esc)))
    s.append("</svg>")
    return "".join(s)
