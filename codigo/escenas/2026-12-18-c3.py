"""2026-12-18-c3 · Cuerpo humano: un recién nacido ve mejor a 20-30 cm, la distancia hasta tu cara al darle de comer.

Un recién nacido ve mejor lo que está a unos 20-30 cm (8-12 pulgadas), más o menos la distancia
entre sus ojos y los tuyos cuando le das de comer; de lejos lo ve todo bastante borroso.
Escena: habitación de bebé vista "con sus ojos": la pared, la estantería con juguetes, la ventana
y la lámpara se ven borrosas. Un bebé original sentado en su hamaca patalea y parpadea. Una madre
(o padre) aparece al fondo, pequeña y desenfocada, y se va acercando; al llegar a unos 20-30 cm su
cara se vuelve nítida y en la REVELACION brilla un halo cálido, una línea de puntos une sus miradas,
el bebé sonríe, salen corazones y la cámara se acerca.
Fuente: American Academy of Pediatrics, HealthyChildren.org «Baby's Vision Development»
(actualizado 5-11-2024): «Your newborn can best see things that are about 8 to 12 inches (20 to 30 cm)
away. This is roughly the distance from their eyes to yours as you are nursing or feeding your baby.»
«A newborn's distance vision is pretty blurry though.»
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, pulso

DUR = 10.0
REVELACION = 7.2    # la cara se ve nítida: golpe musical
MUSICA = 3

rng = np.random.default_rng(2030)
MOTES = [(rng.uniform(0, W), rng.uniform(950, 1900), rng.uniform(4, 9), rng.uniform(15, 40), rng.uniform(0, 6.28)) for _ in range(24)]
HEARTS = [(rng.uniform(-260, 260), rng.uniform(0, 0.5), rng.uniform(0.7, 1.2), rng.choice(["#ff6f91", "#ff9ec4", "#ffd23f"])) for _ in range(9)]
STARS = [(rng.uniform(40, 1040), rng.uniform(80, 900), rng.uniform(10, 18)) for _ in range(16)]

SKIN_B, SKIN_B_D = "#f6c9a6", "#e7a882"    # bebé
SKIN_P, SKIN_P_D = "#c98b5e", "#ad6f45"    # madre


def heart(cx, cy, s, col):
    return (f"<path transform='translate({cx:.1f},{cy:.1f}) scale({s:.3f})' d='M0 18 C-30 -6 -24 -34 0 -20 C24 -34 30 -6 0 18 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")


def habitacion(t, warm):
    """Fondo (se dibuja desenfocado: así lo ve el bebé)."""
    s = []
    s.append(f"<rect width='{W}' height='{H}' fill='url(#wall)'/>")
    # estrellitas del papel pintado
    for x, y, r in STARS:
        s.append(f"<path transform='translate({x:.0f},{y:.0f})' d='M0 {-r} L{r*0.3:.1f} {-r*0.3:.1f} L{r} 0 L{r*0.3:.1f} {r*0.3:.1f} L0 {r} L{-r*0.3:.1f} {r*0.3:.1f} L{-r} 0 L{-r*0.3:.1f} {-r*0.3:.1f} Z' fill='#ffffff' opacity='0.45'/>")
    # ventana con cortinas (derecha)
    s.append(f"<rect x='700' y='760' width='300' height='330' rx='20' fill='{mix('#9fd8ff', '#ffd9a8', warm)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<circle cx='900' cy='850' r='40' fill='#fff3b0' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M720 1020 Q790 960 860 1010 T990 990 L990 1080 L720 1080 Z' fill='#7cc576' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<line x1='850' y1='760' x2='850' y2='1090' stroke='{INK}' stroke-width='8'/>")
    s.append(f"<line x1='700' y1='925' x2='1000' y2='925' stroke='{INK}' stroke-width='8'/>")
    sway = 6 * math.sin(t * 1.3)
    s.append(f"<path d='M680 740 L760 740 Q{740 + sway:.0f} 920 {770 + sway:.0f} 1110 L680 1110 Z' fill='#ff9db8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M1020 740 L940 740 Q{960 - sway:.0f} 920 {930 - sway:.0f} 1110 L1020 1110 Z' fill='#ff9db8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<rect x='660' y='722' width='380' height='24' rx='12' fill='#b9773f' stroke='{INK}' stroke-width='7'/>")
    # estantería con juguetes (izquierda)
    s.append(f"<rect x='40' y='1010' width='420' height='26' rx='8' fill='#b9773f' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='80' y='940' width='70' height='70' rx='8' fill='#ff6b6b' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='150' y='955' width='55' height='55' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<rect x='105' y='885' width='60' height='55' rx='8' fill='#5ec8ff' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<circle cx='290' cy='965' r='45' fill='#7ad17a' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M250 965 Q290 925 330 965' fill='none' stroke='#ffffff' stroke-width='9'/>")
    # cohete de juguete
    s.append(f"<path d='M400 1010 L400 930 Q420 880 440 930 L440 1010 Z' fill='#f2ead8' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<circle cx='420' cy='950' r='10' fill='#5ec8ff' stroke='{INK}' stroke-width='5'/>")
    # zócalo y suelo de madera
    s.append(f"<rect x='-10' y='1260' width='{W + 20}' height='40' fill='{mix('#ffffff', '#fff1dc', warm)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='-10' y='1300' width='{W + 20}' height='640' fill='#d9a36c' stroke='{INK}' stroke-width='{LW}'/>")
    for y in (1380, 1480, 1600, 1740):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#b98250' stroke-width='6'/>")
    # alfombra redonda
    s.append(f"<ellipse cx='540' cy='1780' rx='520' ry='120' fill='#a98bff' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<ellipse cx='540' cy='1780' rx='400' ry='86' fill='none' stroke='#ffffff' stroke-width='8' stroke-dasharray='26 18'/>")
    return "".join(s)


def bebe(t, smile):
    """Bebé original en su hamaca: pelele amarillo, rizo en la cabeza, ojos grandes."""
    bob = 6 * math.sin(t * 2.6)
    kick = math.sin(t * 7.0)
    kick2 = math.sin(t * 7.0 + 2.2)
    wave = math.sin(t * 5.0)
    blink = 0.12 if ((t + 1.5) % 2.9) < 0.13 or abs(t - 6.0) < 0.07 else 1.0
    g = [f"<g transform='translate(330,{1470 + bob:.1f})'>"]
    g.append("<ellipse cx='20' cy='275' rx='270' ry='34' fill='#000' opacity='0.2'/>")
    # armazón de la hamaca
    g.append(f"<path d='M-220 270 Q20 300 250 270' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>")
    g.append(f"<path d='M-220 270 Q20 300 250 270' fill='none' stroke='#c9ced6' stroke-width='10' stroke-linecap='round'/>")
    g.append(f"<path d='M-200 268 L-150 60 M230 268 L160 130' fill='none' stroke='{INK}' stroke-width='20' stroke-linecap='round'/>")
    g.append(f"<path d='M-200 268 L-150 60 M230 268 L160 130' fill='none' stroke='#c9ced6' stroke-width='9' stroke-linecap='round'/>")
    # tela de la hamaca (reclinada)
    g.append(f"<path d='M-190 -150 Q-230 120 -60 200 Q100 250 220 150 L190 110 Q60 170 -40 120 Q-120 60 -110 -160 Z' fill='#3fb6a8' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-170 -100 Q-190 110 -50 170' fill='none' stroke='#8fe0d4' stroke-width='10' stroke-linecap='round'/>")
    # piernas (patalean)
    for i, (k, y0) in enumerate(((kick, 70), (kick2, 100))):
        ang = 22 + 14 * k
        col = "#ffd23f" if i else "#ffc928"
        g.append(f"<g transform='translate(80,{y0}) rotate({ang:.1f})'>"
                 f"<rect x='-10' y='-32' width='150' height='64' rx='32' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<ellipse cx='150' cy='0' rx='34' ry='38' fill='{SKIN_B}' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M172 -18 q8 4 2 12 M176 2 q8 4 2 12' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/></g>")
    # cuerpo (pelele)
    g.append(f"<ellipse cx='10' cy='60' rx='125' ry='105' transform='rotate(-20 10 60)' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='-10' cy='40' r='14' fill='#ff8a3d' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle cx='30' cy='75' r='14' fill='#ff8a3d' stroke='{INK}' stroke-width='5'/>")
    # brazo trasero y delantero (se agitan)
    for i, (sx, sy, base) in enumerate(((-80, 0, -165), (70, -10, -30))):
        ang = base + (18 + 10 * smile) * (wave if i else -wave)
        g.append(f"<g transform='translate({sx},{sy}) rotate({ang:.1f})'>"
                 f"<rect x='-8' y='-26' width='120' height='52' rx='26' fill='#ffc928' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle cx='118' cy='0' r='30' fill='{SKIN_B}' stroke='{INK}' stroke-width='{LW}'/></g>")
    # cabeza
    tilt = lerp(-4, 8, seg(t, 3.5, 7.0)) + 3 * math.sin(t * 2.1)
    g.append(f"<g transform='translate(-40,-130) rotate({tilt:.1f})'>")
    g.append(f"<ellipse cx='-118' cy='10' rx='26' ry='34' fill='{SKIN_B}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='-118' cy='10' rx='12' ry='18' fill='{SKIN_B_D}'/>")
    g.append(f"<circle r='125' fill='{SKIN_B}' stroke='{INK}' stroke-width='{LW}'/>")
    # rizo
    g.append(f"<path d='M-10 -122 C-30 -170 30 -185 34 -145 C36 -120 6 -118 6 -140' fill='none' stroke='#8a5a3a' stroke-width='12' stroke-linecap='round'/>")
    g.append(f"<path d='M-40 -112 Q-30 -140 -8 -126' fill='none' stroke='#8a5a3a' stroke-width='9' stroke-linecap='round'/>")
    # mejillas
    blush = 0.45 + 0.4 * smile
    g.append(f"<ellipse cx='-70' cy='45' rx='30' ry='20' fill='#ff8fa3' opacity='{blush:.2f}'/>")
    g.append(f"<ellipse cx='80' cy='45' rx='30' ry='20' fill='#ff8fa3' opacity='{blush:.2f}'/>")
    # ojos (miran arriba a la derecha, hacia la madre)
    look = seg(t, 2.0, 6.5)
    px, py = lerp(4, 12, look), lerp(-2, -10, look)
    for ex in (-42, 48):
        g.append(f"<g transform='translate({ex},-5) scale(1,{blink})'>"
                 f"<ellipse rx='30' ry='34' fill='#ffffff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{px:.1f}' cy='{py:.1f}' r='20' fill='#3a2a22'/>"
                 f"<circle cx='{px - 7:.1f}' cy='{py - 8:.1f}' r='7' fill='#ffffff'/></g>")
    # nariz
    g.append(f"<ellipse cx='6' cy='32' rx='10' ry='7' fill='{SKIN_B_D}'/>")
    # boca: "o" curiosa -> gran sonrisa
    if smile < 0.5:
        g.append(f"<ellipse cx='6' cy='70' rx='13' ry='{12 + 3 * math.sin(t * 4):.1f}' fill='#c2455a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-34 58 Q6 {98 + 10 * smile:.0f} 46 58 Q6 74 -34 58 Z' fill='#c2455a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append("</g></g>")
    return "".join(g)


def madre(t, rev):
    """Madre original: pelo con moño, ojos grandes, jersey coral. Se dibuja con su posición fija."""
    blink = 0.12 if ((t + 1.1) % 3.3) < 0.13 else 1.0
    g = []
    # cuerpo (hombros) y brazo que saluda
    g.append(f"<path d='M-170 330 Q-180 200 -60 170 L70 170 Q190 200 200 330 L200 2300 L-170 2300 Z' fill='#ff7a5c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-60 170 Q5 215 70 170' fill='#ffb199' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<rect x='-32' y='110' width='64' height='70' fill='{SKIN_P}' stroke='{INK}' stroke-width='{LW}'/>")
    wave = 14 * math.sin(t * 6)
    g.append(f"<g transform='translate(-140,260) rotate({-150 + wave:.1f})'>"
             f"<rect x='-10' y='-30' width='190' height='60' rx='30' fill='#ff7a5c' stroke='{INK}' stroke-width='{LW}'/>"
             f"<circle cx='190' cy='0' r='38' fill='{SKIN_P}' stroke='{INK}' stroke-width='{LW}'/>"
             f"<path d='M205 -34 l12 -20 M224 -20 l20 -12 M228 4 l22 -2' stroke='{INK}' stroke-width='7' stroke-linecap='round'/></g>")
    # moño y pelo de atrás
    g.append(f"<circle cx='40' cy='-170' r='60' fill='#4a2c22' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-150 20 Q-170 -150 0 -160 Q170 -150 150 20 Z' fill='#4a2c22' stroke='{INK}' stroke-width='{LW}'/>")
    # orejas y cara
    g.append(f"<ellipse cx='-140' cy='10' rx='24' ry='32' fill='{SKIN_P}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='140' cy='10' rx='24' ry='32' fill='{SKIN_P}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='0' cy='0' rx='140' ry='150' fill='{SKIN_P}' stroke='{INK}' stroke-width='{LW}'/>")
    # flequillo
    g.append(f"<path d='M-140 -10 Q-140 -150 0 -152 Q140 -150 140 -10 Q90 -100 10 -95 Q-60 -110 -140 -10 Z' fill='#4a2c22' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # pendientes
    g.append(f"<circle cx='-140' cy='50' r='10' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<circle cx='140' cy='50' r='10' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>")
    # cejas
    g.append(f"<path d='M-85 -55 Q-55 -72 -25 -58 M25 -58 Q55 -72 85 -55' fill='none' stroke='#3a2218' stroke-width='9' stroke-linecap='round'/>")
    # ojos (miran abajo a la izquierda, al bebé)
    for ex in (-55, 55):
        g.append(f"<g transform='translate({ex},-5) scale(1,{blink})'>"
                 f"<ellipse rx='28' ry='32' fill='#ffffff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='-9' cy='8' r='17' fill='#2a1a14'/><circle cx='-15' cy='1' r='6' fill='#ffffff'/></g>")
    g.append(f"<ellipse cx='-80' cy='55' rx='26' ry='16' fill='#e66a6a' opacity='{0.35 + 0.35 * rev:.2f}'/>")
    g.append(f"<ellipse cx='80' cy='55' rx='26' ry='16' fill='#e66a6a' opacity='{0.35 + 0.35 * rev:.2f}'/>")
    g.append(f"<path d='M-6 15 Q-14 45 4 48' fill='none' stroke='{SKIN_P_D}' stroke-width='7' stroke-linecap='round'/>")
    open_ = 18 + 10 * rev
    g.append(f"<path d='M-50 75 Q0 {75 + 2 * open_:.0f} 50 75 Q0 92 -50 75 Z' fill='#9b2f3f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION - 0.15, REVELACION + 0.5)
    warm = seg(t, REVELACION - 0.2, REVELACION + 0.8)
    smile = seg(t, REVELACION - 0.1, REVELACION + 0.3)
    # la madre se acerca: de lejos (pequeña y borrosa) a 20-30 cm (grande y nítida)
    k = seg(t, 0.3, 4.6) * 0.45 + seg(t, 4.6, REVELACION) * 0.55
    mx, my = lerp(900, 790, k), lerp(1130, 1290, k)
    ms = lerp(0.38, 0.92, k)
    mblur = lerp(16, 0, seg(t, 4.8, REVELACION))
    top = mix("#c9d8ff", "#ffe0c2", warm); bot = mix("#efe6ff", "#fff3e0", warm)
    defs = (f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{bot}'/></linearGradient>"
            "<filter id='bg' x='-5%' y='-5%' width='110%' height='110%'><feGaussianBlur stdDeviation='9'/></filter>"
            f"<filter id='mb' x='-30%' y='-30%' width='160%' height='160%'><feGaussianBlur stdDeviation='{max(mblur, 0.01):.2f}'/></filter>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff7d6' stop-opacity='{0.95 * rev:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffd08a' stop-opacity='{0.55 * rev:.3f}'/><stop offset='1' stop-color='#ff9ec4' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>"]
    s.append(f"<rect width='{W}' height='{H}' fill='{bot}'/>")
    z = 1 + 0.16 * seg(t, REVELACION - 0.1, 8.6)
    c = []
    c.append(f"<g filter='url(#bg)'>{habitacion(t, warm)}</g>")
    # motas de luz
    for x, y, r, sp, ph in MOTES:
        yy = (y - t * sp) % 950 + 950
        c.append(f"<circle cx='{x + 18 * math.sin(t * 0.8 + ph):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#ffffff' opacity='{0.35 + 0.25 * math.sin(t * 2 + ph):.2f}'/>")
    # halo cálido detrás de las dos caras
    if rev > 0:
        c.append(f"<ellipse cx='560' cy='1300' rx='{lerp(250, 560, rev):.0f}' ry='{lerp(220, 470, rev):.0f}' fill='url(#halo)'/>")
    # madre
    mg = f"<g transform='translate({mx:.1f},{my:.1f}) scale({ms:.4f})'>{madre(t, rev)}</g>"
    c.append(f"<g filter='url(#mb)'>{mg}</g>" if mblur > 0.3 else mg)
    # bebé
    c.append(bebe(t, smile))
    # línea de puntos entre las miradas: la distancia mágica
    if rev > 0:
        x1, y1 = 345, 1335   # ojos del bebé
        x2, y2 = mx - 0 * ms, my - 5 * ms
        off = -t * 60
        c.append(f"<path d='M{x1} {y1} Q{(x1 + x2) / 2:.0f} {min(y1, y2) - 110:.0f} {x2 - 60 * ms:.0f} {y2:.0f}' fill='none' stroke='#ffffff' "
                 f"stroke-width='14' stroke-linecap='round' stroke-dasharray='4 30' stroke-dashoffset='{off:.0f}' opacity='{rev:.2f}'/>")
        c.append(f"<path d='M{x1} {y1} Q{(x1 + x2) / 2:.0f} {min(y1, y2) - 110:.0f} {x2 - 60 * ms:.0f} {y2:.0f}' fill='none' stroke='#ff6f91' "
                 f"stroke-width='7' stroke-linecap='round' stroke-dasharray='4 30' stroke-dashoffset='{off:.0f}' opacity='{rev:.2f}'/>")
    # destellos de la revelación
    if rev > 0:
        for i in range(10):
            a = i * 36 + t * 30
            rr = lerp(80, 330, seg(t, REVELACION, REVELACION + 0.8))
            sx = 560 + rr * math.cos(math.radians(a)); sy = 1250 + rr * 0.8 * math.sin(math.radians(a))
            sz = 14 + 6 * math.sin(t * 6 + i)
            c.append(f"<path transform='translate({sx:.0f},{sy:.0f})' d='M0 {-sz:.1f} L{sz*0.3:.1f} 0 L0 {sz:.1f} L{-sz*0.3:.1f} 0 Z M{-sz:.1f} 0 L0 {sz*0.3:.1f} L{sz:.1f} 0 L0 {-sz*0.3:.1f} Z' fill='#fff7c2' opacity='{0.9 * rev:.2f}'/>")
        for hx, dl, sp, col in HEARTS:
            k2 = clamp((t - REVELACION - dl) / 2.2)
            if k2 > 0:
                hy = 1220 - 420 * k2 * sp
                c.append(f"<g opacity='{1 - k2 ** 3:.2f}'>{heart(560 + hx + 20 * math.sin(t * 3 + hx), hy, 0.9 + 0.4 * sp, col)}</g>")
    s.append(zoom(560, 1320, z, "".join(c)))
    s.append("</svg>")
    return "".join(s)
