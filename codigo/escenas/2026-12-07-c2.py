"""Hace unos 6.000 años el Sahara era verde: lagos, praderas, hipopótamos, elefantes y jirafas
(Periodo Húmedo Africano, hace unos 11.000-5.000 años).

Desierto del Sahara hoy: dunas de arena, sol abrasador, calima y granos de arena volando. Un
dromedario original entra caminando desde la izquierda. Luego el tiempo «rebobina»: el sol corre
hacia atrás por el cielo y se suceden días y noches. Llegan nubes y lluvia, la arena empieza a
verdear… y en la REVELACION el cielo se abre, todo se vuelve verde, aparece un lago del que asoma
un hipopótamo, crece una acacia, una jirafa se asoma tras la duna, salen flores y pájaros, y la
cámara hace zoom. El dromedario lo mira con los ojos muy abiertos.
(MIT Technology Review, «A Green Sahara», 2013.)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.6    # el cielo se abre y todo se vuelve verde: golpe musical
MUSICA = 4

rng = np.random.default_rng(2026127)
SAND = [(rng.uniform(0, W), rng.uniform(1150, 1900), rng.uniform(2.5, 5.5), rng.uniform(120, 260), rng.uniform(0, 6.28)) for _ in range(46)]
RAIN = [(rng.uniform(-100, W + 100), rng.uniform(0, 1), rng.uniform(900, 1300)) for _ in range(90)]
STARS = [(rng.uniform(0, W), rng.uniform(80, 1150), rng.uniform(2, 5)) for _ in range(50)]
FLOWERS = [(rng.uniform(40, 1040), rng.uniform(1780, 1900), rng.uniform(0, 0.4), ["#ff5a7a", "#ffd23f", "#ffffff", "#ff8c42"][i % 4]) for i in range(16)]
GRASS = [(rng.uniform(20, 1060), rng.uniform(1600, 1900), rng.uniform(0.7, 1.3)) for _ in range(34)]

GROUND = 1790       # pies del dromedario
LAKE = (790, 1715, 250, 64)   # cx, cy, rx, ry


def camel(t, x, green):
    """Dromedario original (una joroba), mirando a la derecha. Origen = suelo bajo el cuerpo."""
    walking = t < 2.3
    ph = t * 9.0
    bob = 5 * abs(math.sin(ph)) if walking else 2 * math.sin(t * 2.4)
    # salto de sorpresa en la revelación
    hop = -40 * math.sin(math.pi * clamp((t - 7.65) / 0.45)) if t > 7.65 else 0
    surprise = seg(t, 7.6, 7.9)
    blink = 0.12 if ((t % 2.7) < 0.12 and surprise < 0.5) else 1.0
    head_nod = 4 * math.sin(t * 2.0) + (lerp(0, -10, surprise))
    tail = 14 * math.sin(t * 3.3)
    fur = "#d99a4e"; fur_d = "#b8783a"; fur_l = "#f0bd78"
    g = [f"<g transform='translate({x:.1f},{GROUND + hop:.1f})'>"]
    g.append(f"<ellipse cx='10' cy='8' rx='{190 - 0.2 * abs(hop):.0f}' ry='20' fill='#000' opacity='0.2'/>")

    def leg(hx, hy, ang, col):
        return (f"<g transform='translate({hx},{hy}) rotate({ang:.1f})'>"
                f"<path d='M-16 0 L16 0 L12 120 Q22 130 13 150 L10 {-hy - 22:.0f} L-10 {-hy - 22:.0f} L-14 150 Q-22 130 -12 120 Z' "
                f"fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                f"<ellipse cx='0' cy='{-hy - 14:.0f}' rx='24' ry='13' fill='{fur_d}' stroke='{INK}' stroke-width='7'/></g>")
    sw = 16 * math.sin(ph) if walking else 0
    by = -bob
    # patas traseras/delanteras del fondo (más oscuras)
    g.append(f"<g transform='translate(0,{by:.1f})'>")
    g.append(leg(-95, -235, -sw, fur_d))
    g.append(leg(95, -235, sw, fur_d))
    # cola
    g.append(f"<g transform='translate(-150,-300) rotate({tail:.1f})'><path d='M0 0 Q-25 50 -12 105' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M0 0 Q-25 50 -12 105' fill='none' stroke='{fur_d}' stroke-width='7' stroke-linecap='round'/>"
             f"<ellipse cx='-12' cy='112' rx='12' ry='20' fill='#7a4a22' stroke='{INK}' stroke-width='6'/></g>")
    # cuerpo + joroba
    g.append(f"<path d='M-165 -290 Q-175 -200 -110 -200 L120 -200 Q175 -205 170 -280 Q160 -335 95 -345 "
             f"Q60 -470 -30 -465 Q-110 -460 -125 -350 Q-165 -340 -165 -290 Z' fill='{fur}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-80 -420 Q-30 -455 30 -420' fill='none' stroke='{fur_l}' stroke-width='12' stroke-linecap='round'/>")
    # patas del frente
    g.append(leg(-75, -230, sw, fur))
    g.append(leg(115, -230, -sw, fur))
    # cuello y cabeza
    g.append(f"<g transform='translate(140,-300) rotate({head_nod:.1f})'>")
    g.append(f"<path d='M-35 40 Q25 -10 52 -150 L66 -212 L130 -202 Q134 -110 95 25 Z' fill='{fur}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M60 -60 Q85 -130 95 -185' fill='none' stroke='{fur_l}' stroke-width='9' stroke-linecap='round'/>")
    # cabeza alargada
    g.append(f"<path d='M60 -215 Q70 -265 130 -262 Q200 -258 225 -225 Q240 -195 215 -180 Q170 -170 110 -178 Q62 -182 60 -215 Z' "
             f"fill='{fur}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M200 -196 Q212 -190 222 -196' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    g.append(f"<ellipse cx='215' cy='-222' rx='6' ry='4' fill='{INK}'/>")
    # oreja
    g.append(f"<path d='M78 -250 Q62 -282 88 -280 Q98 -268 92 -250 Z' fill='{fur_d}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # ojo (se abre mucho en la revelación)
    er = 18 + 6 * surprise
    g.append(f"<circle cx='130' cy='-228' r='{er:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<g transform='translate({134 + 3 * surprise:.1f},-226) scale(1,{blink})'><circle r='{9 + 2 * surprise:.1f}' fill='{INK}'/><circle cx='-3' cy='-4' r='3.5' fill='#fff'/></g>")
    g.append(f"<path d='M108 -{252 + 8 * surprise:.0f} Q128 -{262 + 10 * surprise:.0f} 150 -{254 + 8 * surprise:.0f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    if blink < 1:
        g.append(f"<path d='M112 -228 L150 -228' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append("</g></g></g>")
    return "".join(g)


def hippo(t):
    """Hipopótamo que asoma del lago (cabeza, orejas, ojos y nariz)."""
    k = seg(t, 7.55, 8.15)
    if k <= 0:
        return ""
    cx, cy = LAKE[0] + 10, LAKE[1] + 6
    rise = lerp(120, 0, k) + 4 * math.sin(t * 3)
    blink = 0.12 if (t % 2.3) < 0.12 else 1.0
    ear = 10 * math.sin(t * 7)
    body = "#8e7fb0"; dark = "#6f5f96"; pink = "#f2a7b8"
    g = [f"<defs><clipPath id='lago'><rect x='0' y='0' width='{W}' height='{cy + 4}'/></clipPath></defs>",
         f"<g clip-path='url(#lago)'><g transform='translate({cx},{cy + rise:.1f})'>"]
    for ex, rot in ((-70, -ear), (70, ear)):
        g.append(f"<g transform='translate({ex},-150) rotate({rot:.1f})'><ellipse cx='0' cy='-18' rx='20' ry='26' fill='{body}' stroke='{INK}' stroke-width='7'/>"
                 f"<ellipse cx='0' cy='-16' rx='9' ry='14' fill='{pink}'/></g>")
    g.append(f"<path d='M-140 20 Q-150 -110 -80 -150 Q0 -185 80 -150 Q150 -110 140 20 Z' fill='{body}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for ex in (-55, 55):
        g.append(f"<circle cx='{ex}' cy='-118' r='34' fill='{body}' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<circle cx='{ex}' cy='-118' r='19' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        g.append(f"<g transform='translate({ex + 3},-116) scale(1,{blink})'><circle r='10' fill='{INK}'/><circle cx='-3' cy='-4' r='3.5' fill='#fff'/></g>")
    g.append(f"<ellipse cx='0' cy='-25' rx='105' ry='55' fill='{mix(body, '#c7b8e0', 0.4)}' stroke='{INK}' stroke-width='7'/>")
    for nx in (-34, 34):
        g.append(f"<ellipse cx='{nx}' cy='-45' rx='12' ry='8' fill='{dark}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='-80' cy='-40' rx='16' ry='9' fill='{pink}' opacity='0.8'/><ellipse cx='80' cy='-40' rx='16' ry='9' fill='{pink}' opacity='0.8'/>")
    g.append("</g></g>")
    # anillos de agua
    for i in range(2):
        r = (t * 0.9 + i * 0.5) % 1.0
        g.append(f"<ellipse cx='{cx}' cy='{cy + 4}' rx='{150 + 110 * r:.0f}' ry='{22 + 14 * r:.0f}' fill='none' stroke='#e8f7ff' stroke-width='5' opacity='{0.8 * (1 - r) * k:.2f}'/>")
    return "".join(g)


def acacia(t, x, y, s):
    k = rebote(t, 7.6, 0.6)
    if k <= 0:
        return ""
    sway = 2 * math.sin(t * 1.8)
    return (f"<g transform='translate({x},{y}) scale({s * k:.3f}) rotate({sway:.1f})'>"
            f"<path d='M-14 0 L-10 -150 L-60 -230 M-8 -150 L40 -250 M0 -120 L14 -260' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='M-14 0 L-10 -150 L-60 -230 M-8 -150 L40 -250 M0 -120 L14 -260' fill='none' stroke='#8a5a34' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='M-190 -240 Q-170 -300 -90 -300 Q-40 -335 30 -320 Q110 -335 160 -295 Q205 -270 180 -240 Q100 -220 0 -228 Q-110 -218 -190 -240 Z' "
            f"fill='#4f9e3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M-120 -280 Q-40 -305 60 -298' fill='none' stroke='#7ccc55' stroke-width='12' stroke-linecap='round'/></g>")


def giraffe(t):
    """Jirafa que asoma por detrás de la duna lejana (izquierda)."""
    k = seg(t, 7.75, 8.2)
    if k <= 0:
        return ""
    x, y = 690, 1420 + lerp(260, 0, k)
    nod = 5 * math.sin(t * 2.2)
    blink = 0.12 if (t % 3.1) < 0.12 else 1.0
    c = "#f2c14e"; sp = "#b5652b"
    g = [f"<g transform='translate({x},{y:.1f}) rotate({nod:.1f}) scale(0.72)'>"]
    g.append(f"<path d='M-30 140 L-22 -150 L22 -150 L35 140 Z' fill='{c}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for sx, sy in ((-8, -100), (8, -40), (-10, 20), (12, 80)):
        g.append(f"<ellipse cx='{sx}' cy='{sy}' rx='13' ry='16' fill='{sp}'/>")
    g.append(f"<path d='M-35 -150 Q-40 -205 10 -210 Q75 -212 92 -175 Q100 -150 70 -140 Q20 -132 -20 -140 Z' fill='{c}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for ox in (-18, 6):
        g.append(f"<line x1='{ox}' y1='-205' x2='{ox - 4}' y2='-245' stroke='{INK}' stroke-width='9' stroke-linecap='round'/><circle cx='{ox - 4}' cy='-248' r='10' fill='{sp}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-30 -190 Q-60 -200 -58 -178 Q-45 -172 -30 -178 Z' fill='{c}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='22' cy='-182' r='14' fill='#fff' stroke='{INK}' stroke-width='5'/>"
             f"<g transform='translate(25,-181) scale(1,{blink})'><circle r='7' fill='{INK}'/><circle cx='-2' cy='-3' r='2.5' fill='#fff'/></g>")
    g.append(f"<ellipse cx='82' cy='-165' rx='5' ry='3.5' fill='{INK}'/></g>")
    return "".join(g)


def frame(t):
    rew = seg(t, 2.5, 5.0)                       # rebobinado del tiempo
    storm = seg(t, 5.0, 5.8) * (1 - seg(t, 7.4, 8.0))
    green = seg(t, 5.8, 7.9)                     # la arena verdea
    reveal = seg(t, 7.5, 8.1)
    # ciclos día/noche durante el rebobinado (3 vueltas hacia atrás)
    cyc = 0.0
    night = 0.0
    if 2.5 < t < 5.0:
        cyc = (t - 2.5) / 2.5 * 3.0
        night = 0.5 * (1 - math.cos(2 * math.pi * cyc)) * 0.8
    # cielo
    top = mix("#4fa3e0", "#9fd8ff", 0.0)
    top = mix("#5aaee8", "#1b2350", night); top = mix(top, "#5d6f86", storm * 0.85); top = mix(top, "#3f9be6", reveal)
    low = mix("#fbe3a6", "#3a3a6a", night); low = mix(low, "#9aa8b5", storm * 0.85); low = mix(low, "#bfe9ff", reveal)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='sunglow'><stop offset='0' stop-color='#fff6c8' stop-opacity='0.8'/><stop offset='1' stop-color='#ffcf6a' stop-opacity='0'/></radialGradient>"
            f"<linearGradient id='water' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#5cc6f0'/><stop offset='1' stop-color='#2f8fd0'/></linearGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    sc = []   # contenido con zoom
    # estrellas en las noches del rebobinado
    if night > 0.05:
        for sx, sy, sr in STARS:
            sc.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{night:.2f}'/>")
    # sol: quieto y abrasador, luego corre hacia atrás (de derecha a izquierda... al revés)
    if t < 2.5:
        sx, sy = 820 + 6 * math.sin(t * 2), 860
        sun_a = 1.0
    elif t < 5.0:
        ang = math.pi * (cyc % 1.0)              # 0 -> pi: del oeste (izq.) al este (der.), al revés
        sx = 540 - 560 * math.cos(ang); sy = 1340 - 520 * math.sin(ang)
        sun_a = 1.0
    else:
        sx, sy = 820, 860
        sun_a = 1 - storm
    if sun_a > 0.02:
        pr = 70 + 6 * math.sin(t * 5)
        sc.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{pr * 3:.0f}' fill='url(#sunglow)' opacity='{sun_a:.2f}'/>")
        for i in range(12):
            a = math.radians(i * 30 + t * 25)
            sc.append(f"<line x1='{sx + 95 * math.cos(a):.0f}' y1='{sy + 95 * math.sin(a):.0f}' x2='{sx + 130 * math.cos(a):.0f}' y2='{sy + 130 * math.sin(a):.0f}' "
                      f"stroke='#ffd23f' stroke-width='12' stroke-linecap='round' opacity='{sun_a:.2f}'/>")
        sc.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{pr:.0f}' fill='#fff1a8' stroke='#ffb020' stroke-width='9' opacity='{sun_a:.2f}'/>")
    # arcoíris en la revelación
    rb = seg(t, 7.7, 8.2)
    if rb > 0:
        for i, col in enumerate(["#ff5a5f", "#ff9f40", "#ffd23f", "#5fd068", "#4aa8ff", "#8a6cff"]):
            r = 470 - i * 20
            sc.append(f"<path d='M{540 - r} 1400 A{r} {r * 0.9:.0f} 0 0 1 {540 + r} 1400' fill='none' stroke='{col}' stroke-width='20' opacity='{0.75 * rb:.2f}'/>")
    # nubes de tormenta
    if storm > 0.01 or t > 7.4:
        for i, (cx0, cy, scl) in enumerate([(160, 960, 1.4), (620, 920, 1.6), (980, 990, 1.2), (400, 1050, 1.0)]):
            enter = lerp(-700 if i % 2 == 0 else 700, 0, seg(t, 4.9, 5.9))
            leave = lerp(0, -900 if i % 2 == 0 else 900, seg(t, 7.5, 8.1))
            cx = cx0 + enter + leave + 12 * math.sin(t * 1.3 + i)
            col = mix("#e9eef3", "#7e8a99", storm)
            sc.append(f"<g transform='translate({cx:.0f},{cy}) scale({scl})'>"
                      f"<path d='M-150 40 Q-160 -20 -100 -25 Q-90 -85 -20 -80 Q30 -120 90 -75 Q160 -80 160 -10 Q190 30 150 45 Z' "
                      f"fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    # lluvia
    rain_a = seg(t, 5.3, 5.8) * (1 - seg(t, 7.3, 7.7))
    if rain_a > 0.01:
        for rx, ph, sp in RAIN:
            yy = 1000 + ((ph * 900 + t * sp) % 900)
            sc.append(f"<line x1='{rx:.0f}' y1='{yy:.0f}' x2='{rx - 10:.0f}' y2='{yy + 40:.0f}' stroke='#cfe8ff' stroke-width='6' stroke-linecap='round' opacity='{0.85 * rain_a:.2f}'/>")
    # dunas -> praderas
    d1 = mix("#e2a45a", "#5fae46", green); d2 = mix("#eab468", "#6fbd4e", green); d3 = mix("#f3c77c", "#85cd5a", green)
    if night > 0:
        d1 = mix(d1, "#3b3358", night * 0.7); d2 = mix(d2, "#433a62", night * 0.7); d3 = mix(d3, "#4b416b", night * 0.7)
    if storm > 0:
        d1 = mix(d1, "#8b8a80", storm * 0.25); d2 = mix(d2, "#959383", storm * 0.25); d3 = mix(d3, "#a09d8a", storm * 0.25)
    sc.append(f"<path d='M0 1390 Q220 1300 470 1370 T900 1340 T1080 1360 L1080 1920 L0 1920 Z' fill='{d1}' stroke='{INK}' stroke-width='{LW}'/>")
    sc.append(giraffe(t))
    sc.append(f"<path d='M0 1500 Q280 1420 560 1490 T1080 1470 L1080 1920 L0 1920 Z' fill='{d2}' stroke='{INK}' stroke-width='{LW}'/>")
    sc.append(acacia(t, 1000, 1560, 0.9))
    sc.append(f"<path d='M0 1630 Q320 1570 640 1620 T1080 1600 L1080 1920 L0 1920 Z' fill='{d3}' stroke='{INK}' stroke-width='{LW}'/>")
    # ondas de arena (desaparecen al verdear)
    if green < 0.95:
        for i, (wx, wy) in enumerate([(120, 1700), (420, 1850), (760, 1660), (930, 1820), (250, 1560), (700, 1530)]):
            sc.append(f"<path d='M{wx} {wy} q40 -18 80 0 t80 0' fill='none' stroke='{mix('#d39a52', '#5fae46', green)}' stroke-width='7' stroke-linecap='round' opacity='{1 - green:.2f}'/>")
    # hierba
    if green > 0.02:
        for gx, gy, gs in GRASS:
            k = clamp(green * 1.3 - (gx / W) * 0.3)
            if k <= 0:
                continue
            sw = 6 * math.sin(t * 3 + gx)
            hh = 34 * gs * k
            sc.append(f"<path d='M{gx - 10:.0f} {gy:.0f} L{gx - 14 + sw:.0f} {gy - hh:.0f} L{gx - 2:.0f} {gy - 4:.0f} L{gx + 2 + sw:.0f} {gy - hh * 1.25:.0f} "
                      f"L{gx + 6:.0f} {gy - 4:.0f} L{gx + 16 + sw:.0f} {gy - hh * 0.9:.0f} L{gx + 12:.0f} {gy:.0f} Z' fill='#3f9a3a' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    # lago
    lk = seg(t, 6.6, 8.0)
    if lk > 0:
        cx, cy, rx, ry = LAKE
        sc.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx * lk:.0f}' ry='{ry * lk:.0f}' fill='url(#water)' stroke='{INK}' stroke-width='{LW}'/>")
        sc.append(f"<path d='M{cx - 120 * lk:.0f} {cy - 15 * lk:.0f} q40 -10 80 0' fill='none' stroke='#e8f7ff' stroke-width='7' stroke-linecap='round' opacity='{lk:.2f}'/>")
        sc.append(f"<path d='M{cx + 60 * lk:.0f} {cy + 20 * lk:.0f} q30 -8 60 0' fill='none' stroke='#e8f7ff' stroke-width='6' stroke-linecap='round' opacity='{lk:.2f}'/>")
        # juncos en la orilla
        for jx in (cx - rx + 10, cx + rx - 30):
            jk = seg(t, 7.6, 8.1)
            if jk > 0:
                for d in (-14, 0, 14):
                    hh = (70 + d) * jk
                    sc.append(f"<line x1='{jx + d}' y1='{cy}' x2='{jx + d * 1.6 + 4 * math.sin(t * 2 + d):.0f}' y2='{cy - hh:.0f}' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                              f"<line x1='{jx + d}' y1='{cy}' x2='{jx + d * 1.6 + 4 * math.sin(t * 2 + d):.0f}' y2='{cy - hh:.0f}' stroke='#5aa83c' stroke-width='5' stroke-linecap='round'/>")
        sc.append(hippo(t))
    # dromedario
    cx_camel = lerp(-260, 250, seg(t, 0, 2.3))
    sc.append(camel(t, cx_camel, green))
    # flores
    for fx, fy, dl, col in FLOWERS:
        k = rebote(t, 7.6 + dl, 0.4)
        if k > 0:
            sc.append(f"<g transform='translate({fx:.0f},{fy:.0f}) scale({k:.3f})'>"
                      + "".join(f"<circle cx='{14 * math.cos(a):.1f}' cy='{14 * math.sin(a):.1f}' r='11' fill='{col}' stroke='{INK}' stroke-width='4'/>" for a in [i * 2 * math.pi / 5 for i in range(5)])
                      + f"<circle r='8' fill='#ffb020' stroke='{INK}' stroke-width='4'/></g>")
    # arena volando (calima) en el presente
    sand_a = 1 - seg(t, 4.6, 5.6)
    if sand_a > 0.01:
        for px, py, pr, sp, ph in SAND:
            xx = (px + t * sp) % (W + 100) - 50
            sc.append(f"<circle cx='{xx:.0f}' cy='{py + 14 * math.sin(t * 2 + ph):.0f}' r='{pr:.1f}' fill='#fff0c8' opacity='{0.6 * sand_a:.2f}'/>")
        # ondas de calor
        for i in range(4):
            hx = 150 + i * 260
            hy = 1300 - ((t * 60 + i * 50) % 160)
            sc.append(f"<path d='M{hx} {hy:.0f} q15 -20 0 -40 t0 -40' fill='none' stroke='#fff8e0' stroke-width='6' stroke-linecap='round' opacity='{0.45 * sand_a:.2f}'/>")
    # pájaros
    bk = seg(t, 7.8, 8.2)
    if bk > 0:
        for i, (bx0, by) in enumerate([(-80, 1120), (-200, 1070), (-300, 1150)]):
            bx = bx0 + (t - 7.8) * 260
            fl = 14 * math.sin(t * 14 + i)
            sc.append(f"<path d='M{bx - 26:.0f} {by - fl:.0f} Q{bx - 12:.0f} {by - 6:.0f} {bx:.0f} {by:.0f} Q{bx + 12:.0f} {by - 6:.0f} {bx + 26:.0f} {by - fl:.0f}' "
                      f"fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")
    # destello de la revelación
    fl = clamp(1 - abs(t - 7.62) / 0.3)
    z = 1 + 0.13 * seg(t, 7.5, 10)
    s.append(zoom(600, 1560, z, "".join(sc)))
    if fl > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fffbe0' opacity='{0.4 * fl:.2f}'/>")
    # relámpago en la tormenta
    if 6.2 < t < 6.32:
        s.append(f"<rect width='{W}' height='{H}' fill='#ffffff' opacity='0.35'/>")
    from lib import svg
    return svg("".join(s), defs)
