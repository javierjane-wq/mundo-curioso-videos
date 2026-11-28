"""2026-11-28-c3 · La medalla de oro olímpica es casi toda de plata.

Una medalla dorada con cara llega de un salto al podio de un estadio, brilla orgullosa entre
confeti y focos; empieza a temblar, se agrieta… y en la REVELACION su fina capa de oro se
desprende en dos cáscaras y deja ver que por dentro es de PLATA (luz fría plateada + zoom).
Dato: desde 1912 (Estocolmo, últimas de oro macizo) son de al menos 92,5 % de plata con un
baño de solo unos 6 g de oro (Guinness World Records; Wikipedia «Olympic medal»).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.4   # la capa de oro se abre: dentro hay plata
MUSICA = 8

rng = np.random.default_rng(1128)
CONF = [(rng.uniform(0, W), rng.uniform(0, 1100), rng.uniform(60, 130), rng.uniform(0, 6.28),
         ["#ff5a5f", "#ffd23f", "#4fc3f7", "#7ee07a", "#ff8fd0", "#ffffff"][i % 6]) for i in range(38)]
CROWD = [(x, y, ["#ff7a45", "#ffd23f", "#5ec8ff", "#ff8fd0", "#9be07a", "#c9a7ff"][(i * 7) % 6], rng.uniform(0, 6.28))
         for i, (x, y) in enumerate([(x, y) for y in (1185, 1255, 1325, 1395) for x in range(-10, 1120, 62)])]
STARS = [(rng.uniform(0, W), rng.uniform(80, 980), rng.uniform(2, 5), rng.uniform(0, 6.28)) for _ in range(45)]

MX, MY, R = 540, 1352, 200     # medalla: centro y radio (apoyada en el podio, base y = 1552)


def podio(rev):
    s = []
    steps = [(60, 340, 1690, "#e8505b", "#ff8a8f"), (740, 1020, 1730, "#3fbf7f", "#86e3b3"),
             (330, 750, 1552, "#3d6fd6", "#7fa6ff")]
    for x1, x2, top, col, lite in steps:
        col = mix(col, "#7d8fb0", 0.35 * rev); lite = mix(lite, "#c9d6ea", 0.35 * rev)
        s.append(f"<rect x='{x1}' y='{top}' width='{x2 - x1}' height='{H - top + 40}' rx='14' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>")
        s.append(f"<rect x='{x1 + 4}' y='{top + 4}' width='{x2 - x1 - 8}' height='34' rx='10' fill='{lite}'/>")
        s.append(f"<line x1='{x1}' y1='{top + 40}' x2='{x2}' y2='{top + 40}' stroke='{INK}' stroke-width='6'/>")
        # estrella decorativa en el frente (sin números ni texto)
        cx, cy = (x1 + x2) / 2, top + 150
        if top < 1600: cy = top + 190
        pts = " ".join(f"{cx + (34 if k % 2 == 0 else 15) * math.sin(k * math.pi / 5):.1f},{cy - (34 if k % 2 == 0 else 15) * math.cos(k * math.pi / 5):.1f}" for k in range(10))
        s.append(f"<polygon points='{pts}' fill='{lite}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    return "".join(s)


def leaf_wreath(r, col, edge):
    """Corona de laurel grabada alrededor de la cara (dos ramas)."""
    s = []
    for side in (-1, 1):
        for k in range(8):
            a = math.radians(200 + k * 17) if side < 0 else math.radians(-20 - k * 17)
            x, y = r * math.cos(a), -r * math.sin(a)
            rot = math.degrees(math.atan2(-math.cos(a), -math.sin(a))) * -1 + (30 * side)
            s.append(f"<ellipse cx='{x:.1f}' cy='{y:.1f}' rx='11' ry='22' transform='rotate({rot:.1f} {x:.1f} {y:.1f})' fill='{col}' stroke='{edge}' stroke-width='4'/>")
    return "".join(s)


def cara(t, sorpresa, tension):
    blink = 0.12 if ((t + 1.0) % 2.8) < 0.13 or abs(t - 6.1) < 0.06 else 1.0
    look_y = lerp(0, 14, tension) * (1 - sorpresa)
    s = []
    ey = -40
    for ex in (-66, 66):
        ry = lerp(40, 50, sorpresa)
        s.append(f"<g transform='translate({ex},{ey}) scale(1,{blink})'>"
                 f"<ellipse rx='{lerp(34, 40, sorpresa):.1f}' ry='{ry:.1f}' fill='#fff' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{4 * (1 if ex < 0 else -1) * (1 - sorpresa):.1f}' cy='{4 + look_y:.1f}' r='{lerp(19, 15, sorpresa):.1f}' fill='{INK}'/>"
                 f"<circle cx='{-5:.1f}' cy='{-6 + look_y:.1f}' r='7' fill='#fff'/></g>")
    # cejas
    for ex in (-66, 66):
        lift = lerp(0, -22, sorpresa) + lerp(0, 6, tension) * (1 - sorpresa)
        tilt = (8 if ex < 0 else -8) * tension * (1 - sorpresa)
        s.append(f"<line x1='{ex - 26}' y1='{-102 + lift:.1f}' x2='{ex + 26}' y2='{-102 + lift:.1f}' stroke='{INK}' stroke-width='9' stroke-linecap='round' transform='rotate({tilt:.1f} {ex} {-102 + lift:.1f})'/>")
    # mejillas
    for ex in (-108, 108):
        s.append(f"<ellipse cx='{ex}' cy='22' rx='22' ry='13' fill='#ff8a7a' opacity='0.55'/>")
    # boca
    if sorpresa > 0.5:
        s.append(f"<ellipse cx='0' cy='52' rx='{lerp(18, 30, sorpresa):.1f}' ry='{lerp(18, 38, sorpresa):.1f}' fill='#7a2230' stroke='{INK}' stroke-width='7'/>")
        s.append(f"<ellipse cx='0' cy='70' rx='16' ry='10' fill='#ff7a8a'/>")
    elif tension > 0.3:
        s.append(f"<path d='M-38 52 Q-19 40 0 52 Q19 64 38 52' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    else:
        s.append(f"<path d='M-46 34 Q0 92 46 34 Z' fill='#7a2230' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M-22 60 Q0 76 22 60 Q0 52 -22 60' fill='#ff7a8a'/>")
    return "".join(s)


def disco(colores, t, sorpresa, tension):
    rim, face, edge, leaf, shine = colores
    s = [f"<circle r='{R}' fill='{rim}' stroke='{INK}' stroke-width='{LW}'/>",
         f"<circle r='{R * 0.8:.1f}' fill='{face}' stroke='{edge}' stroke-width='7'/>",
         # muescas del canto
         "".join(f"<line x1='{(R - 6) * math.cos(a):.1f}' y1='{(R - 6) * math.sin(a):.1f}' x2='{(R - 22) * math.cos(a):.1f}' y2='{(R - 22) * math.sin(a):.1f}' stroke='{edge}' stroke-width='5' stroke-linecap='round'/>"
                 for a in [k * math.pi / 18 for k in range(36)]),
         leaf_wreath(R * 0.66, leaf, edge),
         f"<path d='M{-R * 0.62:.0f} {-R * 0.3:.0f} A{R * 0.7:.0f} {R * 0.7:.0f} 0 0 1 {-R * 0.05:.0f} {-R * 0.69:.0f}' fill='none' stroke='{shine}' stroke-width='16' stroke-linecap='round' opacity='0.75'/>",
         cara(t, sorpresa, tension)]
    return "".join(s)


GOLD = ("#f0a91a", "#ffd23f", "#b87a0a", "#e7a81c", "#fff6c4")
SILVER = ("#a9b4c4", "#e3e8ef", "#6f7b8c", "#bcc6d4", "#ffffff")


def medalla(t):
    drop = seg(t, 0, 1.0)
    y_off = lerp(-560, 0, drop * drop)
    # aplastamiento al aterrizar
    land = clamp((t - 1.0) / 0.45)
    sq = 0.13 * math.sin(math.pi * land) * (1 - land) if t >= 1.0 else 0
    tension = seg(t, 5.0, 6.0) * (1 - seg(t, 7.3, 7.5))
    rev = seg(t, REVELACION, REVELACION + 0.6)
    sorpresa = seg(t, REVELACION + 0.05, REVELACION + 0.35)
    shake = 7 * math.sin(t * 55) * tension
    rock = (4 * math.sin(t * 2.4) if t > 1.4 else 0) * (1 - tension) + 3 * math.sin(t * 1.7) * rev
    hop = -abs(math.sin((t - 2.6) * math.pi / 0.55)) * 22 if 2.6 < t < 3.7 else 0  # saltitos de orgullo
    hop += -40 * math.sin(math.pi * clamp((t - REVELACION) / 0.5)) if t > REVELACION else 0
    s = [f"<g transform='translate({MX + shake:.1f},{MY + y_off + hop:.1f})'>"]
    # sombra
    s.append(f"<ellipse cx='0' cy='{R - 4 - y_off - hop:.1f}' rx='{180 * (0.5 + 0.5 * drop):.0f}' ry='20' fill='#000' opacity='{0.25 * drop:.2f}'/>")
    s.append(f"<g transform='rotate({rock:.2f} 0 {R}) translate(0,{R}) scale({1 + sq:.3f},{1 - sq:.3f}) translate(0,{-R})'>")
    # cinta (lazo detrás de la medalla)
    rib = mix("#e8414c", "#4a7bd8", rev)
    loop = f"M-60 {-R + 25} C-190 {-R - 300} 190 {-R - 300} 60 {-R + 25}"
    s.append(f"<path d='{loop}' fill='none' stroke='{INK}' stroke-width='78' stroke-linecap='round'/>")
    s.append(f"<path d='{loop}' fill='none' stroke='{rib}' stroke-width='60' stroke-linecap='round'/>")
    s.append(f"<path d='{loop}' fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round'/>")
    s.append(f"<rect x='-58' y='{-R - 46}' width='116' height='60' rx='16' fill='{mix('#e0a419', '#9aa5b6', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    # bracitos
    arm_up = seg(t, REVELACION, REVELACION + 0.4)
    for side in (-1, 1):
        ang = lerp(25, -55, arm_up) + (10 * math.sin(t * 6) if 2.6 < t < 3.7 else 0)
        s.append(f"<g transform='translate({side * (R - 10)},40) rotate({side * ang:.1f})'>"
                 f"<path d='M0 0 Q{side * 60} 10 {side * 95} 55' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
                 f"<circle cx='{side * 98}' cy='60' r='20' fill='#fff' stroke='{INK}' stroke-width='7'/></g>")
    if t < REVELACION:
        s.append(disco(GOLD, t, 0, tension))
        # grieta que va apareciendo
        k = seg(t, 5.5, 7.3)
        if k > 0:
            crack = "M-172 98 L-130 124 L-90 96 L-44 128 L0 100 L44 130 L90 98 L132 124 L172 100"
            s.append(f"<path d='{crack}' fill='none' stroke='{INK}' stroke-width='16' stroke-linejoin='round' pathLength='100' stroke-dasharray='{100 * k:.1f} 100'/>")
            s.append(f"<path d='{crack}' fill='none' stroke='#eef3fa' stroke-width='7' stroke-linejoin='round' pathLength='100' stroke-dasharray='{100 * k:.1f} 100'/>")
    else:
        s.append(disco(SILVER, t, sorpresa, 0))
        # las dos cáscaras finas de oro se abren y salen volando
        p = seg(t, REVELACION, REVELACION + 0.75)
        for side in (-1, 1):
            dx = side * lerp(0, 330, p); dy = lerp(0, -120, p) + 260 * p * p
            rot = side * lerp(0, 50, p)
            op = 1 - seg(t, REVELACION + 0.45, REVELACION + 0.8)
            if op <= 0.01: continue
            # media luna dorada (cáscara fina)
            half = (f"M{side * 6} {-R} A{R} {R} 0 0 {0 if side < 0 else 1} {side * 6} {R} "
                    f"A{R * 0.86:.0f} {R} 0 0 {1 if side < 0 else 0} {side * 6} {-R} Z")
            s.append(f"<g transform='translate({dx:.1f},{dy:.1f}) rotate({rot:.1f})' opacity='{op:.2f}'>"
                     f"<path d='{half}' fill='#ffd23f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    s.append("</g></g>")
    return "".join(s)


def destellos(t, rev):
    s = []
    pts = [(330, 1180, 0.0), (760, 1230, 0.7), (300, 1430, 1.3), (790, 1450, 2.0), (540, 1080, 1.6)]
    for x, y, ph in pts:
        a = clamp(0.5 + 0.5 * math.sin(t * 4 + ph * 3))
        if t < 1.0: a *= 0
        sc = (0.5 + 0.7 * a) * (1 + 0.6 * rev)
        col = mix("#fff3b0", "#ffffff", rev)
        s.append(f"<g transform='translate({x},{y}) scale({sc:.2f}) rotate({t * 40 + ph * 50:.0f})'>"
                 f"<path d='M0 -40 Q6 -6 40 0 Q6 6 0 40 Q-6 6 -40 0 Q-6 -6 0 -40 Z' fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    return "".join(s)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.6)
    top = mix("#1a1d5c", "#0f1e3c", rev); mid = mix("#4a2f8f", "#2c4f80", rev); low = mix("#d9649a", "#8fb6dc", rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.5' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.9 * rev:.3f}'/>"
         f"<stop offset='0.35' stop-color='#cfe4ff' stop-opacity='{0.7 * rev:.3f}'/><stop offset='1' stop-color='#7fa8e0' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='glow'><stop offset='0' stop-color='#fff1a8' stop-opacity='{0.65 * seg(t, 0.8, 1.6) * (1 - rev):.3f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>",
         f"<linearGradient id='beam' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff' stop-opacity='0'/><stop offset='1' stop-color='#fff' stop-opacity='0.16'/></linearGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    z = 1 + 0.15 * seg(t, REVELACION, REVELACION + 1.4)
    cuerpo = []
    # estrellas del cielo nocturno
    for sx, sy, sr, ph in STARS:
        a = 0.35 + 0.35 * math.sin(t * 2.5 + ph)
        cuerpo.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # focos que barren desde las gradas
    for i, (bx, base) in enumerate([(120, -18), (960, 18)]):
        ang = base + 10 * math.sin(t * 0.9 + i * 2)
        cuerpo.append(f"<g transform='rotate({ang:.1f} {bx} 1150)'><polygon points='{bx - 18},1150 {bx + 18},1150 {bx + 170},300 {bx - 170},300' fill='url(#beam)'/></g>")
    # techo / borde del estadio y gradas con público
    stand_col = mix("#35235f", "#273a5c", rev)
    cuerpo.append(f"<path d='M-20 1120 Q540 1060 1100 1120 L1100 1560 L-20 1560 Z' fill='{stand_col}' stroke='{INK}' stroke-width='{LW}'/>")
    for k, yy in enumerate((1220, 1290, 1360, 1430)):
        cuerpo.append(f"<line x1='-20' y1='{yy}' x2='1100' y2='{yy}' stroke='{mix('#4a3480', '#38507a', rev)}' stroke-width='8'/>")
    for cx, cy, col, ph in CROWD:
        jump = -abs(math.sin(t * 5 + ph)) * (6 + 12 * rev)
        cuerpo.append(f"<circle cx='{cx}' cy='{cy + jump:.1f}' r='22' fill='{mix(col, '#c8d3e6', 0.3 * rev)}' stroke='{INK}' stroke-width='5'/>")
        arm = abs(math.sin(t * 5 + ph))
        if (int(ph * 10) % 3 == 0):
            cuerpo.append(f"<line x1='{cx + 14}' y1='{cy + jump + 6:.1f}' x2='{cx + 30}' y2='{cy + jump - 26 - 12 * arm:.1f}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    cuerpo.append(f"<rect x='-20' y='1490' width='1120' height='80' fill='{mix('#22183f', '#1d2b45', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    # suelo del escenario
    cuerpo.append(f"<rect x='-20' y='1565' width='1120' height='400' fill='{mix('#2e2a5c', '#2a3d5e', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    cuerpo.append(f"<ellipse cx='540' cy='1760' rx='520' ry='120' fill='{mix('#fff1a8', '#dfeeff', rev)}' opacity='0.16'/>")
    # halos detrás de la medalla
    cuerpo.append(f"<circle cx='{MX}' cy='{MY}' r='420' fill='url(#glow)'/>")
    cuerpo.append(f"<circle cx='{MX}' cy='{MY}' r='{lerp(250, 700, rev):.0f}' fill='url(#halo)'/>")
    # rayos de la revelación
    if rev > 0:
        for k in range(14):
            a = k * math.pi / 7 + t * 0.4
            x1, y1 = MX + 240 * math.cos(a), MY + 240 * math.sin(a)
            x2, y2 = MX + 620 * math.cos(a), MY + 620 * math.sin(a)
            cuerpo.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#ffffff' stroke-width='18' stroke-linecap='round' opacity='{0.35 * rev:.2f}'/>")
    # confeti (solo por la mitad de abajo de la pantalla)
    for cx, cy, sp, ph, col in CONF:
        yy = 930 + (cy + t * sp * (1.6 + rev)) % 1000
        xx = cx + 30 * math.sin(t * 2 + ph)
        if t < 0.1 and yy < 1000: continue
        rot = (t * 160 + ph * 60) % 360
        cuerpo.append(f"<rect x='{xx:.0f}' y='{yy:.0f}' width='16' height='26' rx='3' fill='{col}' stroke='{INK}' stroke-width='3' transform='rotate({rot:.0f} {xx:.0f} {yy:.0f})'/>")
    cuerpo.append(podio(rev))
    cuerpo.append(destellos(t, rev))
    cuerpo.append(medalla(t))
    # escamitas de oro que caen durante la tensión
    fl = seg(t, 5.6, 6.2) * (1 - seg(t, REVELACION + 0.6, REVELACION + 1.0))
    if fl > 0:
        for k in range(9):
            ph = k * 0.37
            yy = MY + 80 + ((t * 260 + k * 70) % 260)
            xx = MX - 170 + k * 42 + 10 * math.sin(t * 6 + k)
            cuerpo.append(f"<rect x='{xx:.0f}' y='{yy:.0f}' width='14' height='9' rx='2' fill='#ffd23f' stroke='{INK}' stroke-width='3' transform='rotate({t * 200 + k * 40:.0f} {xx:.0f} {yy:.0f})' opacity='{fl:.2f}'/>")
    s.append(zoom(MX, 820, z, "".join(cuerpo)))
    s.append("</svg>")
    return "".join(s)
