"""2026-11-29-c1 · La joroba del dromedario no guarda agua: guarda grasa (Library of Congress, National Geographic).

Un dromedario original entra caminando por el desierto (0-2,4 s) y se para; sobre su joroba
aparecen gotas de agua (lo que todos creen, 2,3-5 s); las gotas tiemblan y se apagan mientras la
joroba empieza a brillar (5-7 s) y en la REVELACION la joroba se abre en corte y se ve por dentro
llena de GRASA amarilla, con destello, halo dorado y zoom de cámara (7,0-8,1 s).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 7.0   # la joroba se abre y aparece la grasa: golpe musical
MUSICA = 7

rng = np.random.default_rng(29)
ARENA = [(rng.uniform(0, W), rng.uniform(1250, 1900), rng.uniform(3, 7), rng.uniform(60, 160)) for _ in range(34)]
CHISPAS = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(6, 11), rng.uniform(0, 6.3)) for _ in range(20)]
# células de grasa dentro de la joroba (coordenadas locales del dromedario)
CELULAS = []
for fila, yy in enumerate(range(-250, -80, 30)):
    for xx in range(-160, 150, 34):
        CELULAS.append((xx + (17 if fila % 2 else 0) + rng.uniform(-4, 4), yy + rng.uniform(-4, 4), rng.uniform(14, 19)))
GOTAS = [(-110, -350, 2.4), (-10, -395, 2.65), (90, -350, 2.9)]

X_FIN = 360       # x del cuerpo cuando se para
Y_CUERPO = 1440


def cam_x(t):
    return lerp(-120, X_FIN, seg(t, 0, 2.4))


def pata(hx, hy, fase, andar, col, oscura):
    """Pata larga con rodilla nudosa y pie ancho de almohadilla."""
    a = 0.32 * math.sin(fase) * andar
    dobla = 0.55 * max(0.0, math.cos(fase)) * andar
    l1, l2 = 165, 160
    kx, ky = hx + l1 * math.sin(a), hy + l1 * math.cos(a)
    fx, fy = kx + l2 * math.sin(a - dobla), ky + l2 * math.cos(a - dobla)
    d = f"M{hx:.1f} {hy:.1f} L{kx:.1f} {ky:.1f} L{fx:.1f} {fy:.1f}"
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='54' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{col}' stroke-width='37' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<circle cx='{kx:.1f}' cy='{ky:.1f}' r='25' fill='{oscura}' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='{fx + 12:.1f}' cy='{fy + 10:.1f}' rx='40' ry='17' fill='{oscura}' stroke='{INK}' stroke-width='7'/>")


CUERPO = ("M-235 10 C-240 -60 -205 -95 -165 -100 C-140 -305 115 -310 140 -95 "
          "C190 -95 240 -70 250 -20 C262 50 205 112 105 116 L-140 116 C-215 112 -232 75 -235 10 Z")
JOROBA_IN = "M-146 -98 C-120 -268 100 -272 124 -94 Q-10 -76 -146 -98 Z"


def dromedario(t, rev, tension):
    x = cam_x(t)
    andar = 1 - seg(t, 2.1, 2.5)
    fase = t * 7.2
    bob = 7 * abs(math.sin(fase)) * andar + 3 * math.sin(t * 2.4) * (1 - andar)
    piel = "#dca35e"; piel2 = "#f0c98a"; oscura = "#b97f3c"; lejos = "#c48c4a"
    blink = 0.1 if (t % 3.3) < 0.14 else 1.0
    masca = 4 * math.sin(t * 9) * (1 - andar)
    cola = 14 * math.sin(t * 3.1)
    g = [f"<g transform='translate({x:.1f},{Y_CUERPO + bob:.1f})'>"]
    # sombra en la arena
    g.append(f"<ellipse cx='20' cy='{422 - bob:.0f}' rx='300' ry='30' fill='#7a4a1c' opacity='0.25'/>")
    # patas del lado lejano (más oscuras) y del lado cercano
    g.append(pata(-130, 70, fase + math.pi, andar, lejos, "#9c6a30"))
    g.append(pata(175, 70, fase, andar, lejos, "#9c6a30"))
    g.append(pata(-175, 70, fase, andar, piel, oscura))
    g.append(pata(135, 70, fase + math.pi, andar, piel, oscura))
    # cola con mechón
    g.append(f"<g transform='translate(-226,-20) rotate({cola:.1f})'>"
             f"<path d='M0 0 Q-30 60 -16 130' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
             f"<path d='M0 0 Q-30 60 -16 130' fill='none' stroke='{piel}' stroke-width='10' stroke-linecap='round'/>"
             f"<path d='M-16 112 Q-36 150 -22 176 Q-8 160 -2 126 Z' fill='#7a4a1e' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # cuello (largo, curvado hacia delante y arriba)
    cuello = "M195 -40 Q335 10 345 -130 L352 -238"
    g.append(f"<path d='{cuello}' fill='none' stroke='{INK}' stroke-width='112' stroke-linecap='round' stroke-linejoin='round'/>")
    g.append(f"<path d='{cuello}' fill='none' stroke='{piel}' stroke-width='94' stroke-linecap='round' stroke-linejoin='round'/>")
    # cuerpo con la joroba
    halo_j = 0.5 + 0.5 * math.sin(t * 10)
    borde = mix(INK, "#ff9d1a", tension * 0.7 * halo_j)
    g.append(f"<path d='{CUERPO}' fill='{piel}' stroke='{borde}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-200 80 Q-40 150 200 70 Q-40 128 -200 80 Z' fill='{piel2}' opacity='0.85'/>")
    # pelo más largo y oscuro en lo alto de la joroba y en el cuello
    g.append(f"<path d='M-80 -232 Q-35 -262 10 -258 Q55 -252 80 -226' fill='none' stroke='{oscura}' stroke-width='12' stroke-linecap='round'/>")
    g.append(f"<path d='M300 -40 Q320 -80 325 -120' fill='none' stroke='{oscura}' stroke-width='10' stroke-linecap='round'/>")
    # brillo de tensión dentro de la joroba
    if tension > 0 and rev < 1:
        g.append(f"<path d='{JOROBA_IN}' fill='#ffe58a' opacity='{0.45 * tension * (0.6 + 0.4 * halo_j) * (1 - rev):.2f}'/>")
    # corte de la joroba: grasa amarilla por dentro
    if rev > 0:
        g.append(f"<g clip-path='url(#jorobain)' opacity='{rev:.2f}'>")
        g.append(f"<path d='{JOROBA_IN}' fill='#ffc93a'/>")
        for cx, cy, cr in CELULAS:
            lat = 1 + 0.06 * math.sin(t * 6 + cx * 0.05 + cy * 0.03)
            g.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{cr * lat:.1f}' fill='#fff0a0' stroke='#e39a1a' stroke-width='4'/>")
            g.append(f"<circle cx='{cx - cr * 0.35:.1f}' cy='{cy - cr * 0.35:.1f}' r='{cr * 0.25:.1f}' fill='#ffffff' opacity='0.8'/>")
        g.append("</g>")
        g.append(f"<path d='{JOROBA_IN}' fill='none' stroke='{INK}' stroke-width='7' stroke-linejoin='round' opacity='{rev:.2f}'/>")
    # cabeza (mira a la derecha)
    g.append(f"<g transform='translate(0,{masca * 0.3:.1f})'>")
    g.append(f"<g transform='translate(318,-296) rotate({-12 + 6 * math.sin(t * 2):.1f})'>"
             f"<ellipse cx='0' cy='-14' rx='15' ry='26' fill='{piel}' stroke='{INK}' stroke-width='7'/>"
             f"<ellipse cx='0' cy='-12' rx='6' ry='14' fill='{oscura}'/></g>")
    cab = ("M306 -282 C318 -326 398 -332 430 -298 C468 -290 504 -270 506 -238 "
           "C508 -212 480 -198 446 -202 L366 -206 C322 -210 296 -244 306 -282 Z")
    g.append(f"<path d='{cab}' fill='{piel}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M440 -212 Q478 -206 500 -224' fill='none' stroke='{piel2}' stroke-width='12' stroke-linecap='round'/>")
    # labio inferior que mastica
    g.append(f"<path d='M500 {-222 + masca:.1f} Q480 {-196 + masca:.1f} 440 {-204 + masca * 0.5:.1f}' fill='{piel2}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # orificio nasal en hendidura
    g.append(f"<path d='M478 -262 Q490 -256 494 -244' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # ojo con párpado pesado y pestañas largas
    abre = blink * (1 - 0.25 * (1 - tension) * (1 - andar)) if rev < 0.5 else blink
    g.append(f"<ellipse cx='378' cy='-272' rx='24' ry='{24 * max(abre, 0.12):.1f}' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
    if abre > 0.3:
        g.append(f"<circle cx='{386 + 2 * rev:.1f}' cy='-270' r='{13 + 3 * rev:.1f}' fill='{INK}'/>")
        g.append(f"<circle cx='382' cy='-276' r='5' fill='#ffffff'/>")
    ly = -272 - 24 * max(abre, 0.12)
    g.append(f"<path d='M352 {ly + 10:.1f} Q378 {ly - 8:.1f} 404 {ly + 8:.1f}' fill='{oscura}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    for i, px in enumerate((358, 372, 388, 402)):
        g.append(f"<line x1='{px}' y1='{ly + 4 - (2 if 0 < i < 3 else 0):.1f}' x2='{px - 6 + i * 3}' y2='{ly - 14:.1f}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # mejilla
    g.append(f"<ellipse cx='420' cy='-236' rx='22' ry='12' fill='#f2a07a' opacity='0.7'/>")
    g.append("</g>")
    # gotas de agua «lo que todos creen» sobre la joroba
    for i, (gx, gy, ga) in enumerate(GOTAS):
        k = rebote(t, ga, 0.45)
        apaga = seg(t, 5.4 + i * 0.25, 6.3 + i * 0.25)
        if k <= 0 or apaga >= 1:
            continue
        tiembla = 6 * math.sin(t * 40 + i) * seg(t, 5.0, 5.4)
        yy = gy + 10 * math.sin(t * 2.6 + i * 1.7) + 60 * apaga
        esc = k * (1 - apaga)
        g.append(f"<g transform='translate({gx + tiembla:.1f},{yy:.1f}) scale({esc * 1.5:.3f})' opacity='{1 - apaga:.2f}'>"
                 f"<path d='M0 -30 Q19 -4 17 10 Q13 25 0 25 Q-13 25 -17 10 Q-19 -4 0 -30 Z' fill='#5cc4f5' stroke='{INK}' stroke-width='4'/>"
                 f"<ellipse cx='-5' cy='6' rx='4.5' ry='8' fill='#ffffff' opacity='0.85'/></g>")
    g.append("</g>")
    return "".join(g), x


def palmera(x, y, s, sw):
    hojas = "".join(
        f"<path d='M0 -150 Q{dx * 0.5:.0f} {-190 + dy * 0.4:.0f} {dx:.0f} {-150 + dy:.0f} Q{dx * 0.5:.0f} {-160 + dy * 0.3:.0f} 0 -150 Z' "
        f"fill='#3f9a48' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
        for dx, dy in ((-110 + sw, 30), (-70 + sw, -40), (100 + sw, 30), (70 + sw, -40), (0 + sw, -70)))
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<path d='M0 0 Q-12 -80 0 -150' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
            f"<path d='M0 0 Q-12 -80 0 -150' fill='none' stroke='#a8743e' stroke-width='12' stroke-linecap='round'/>"
            f"{hojas}<circle cx='-8' cy='-146' r='9' fill='#7a4a1e' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='9' cy='-142' r='9' fill='#7a4a1e' stroke='{INK}' stroke-width='4'/></g>")


def frame(t):
    tension = seg(t, 5.0, 6.8)
    rev = seg(t, 7.0, 7.45)
    halo = seg(t, 7.0, 8.0)
    flash = clamp(1 - abs(t - 7.05) / 0.25)
    top = mix("#4fb0ea", "#3e8fd8", tension); mid = mix("#a6dcf7", "#ffd9a0", tension); low = mix("#ffe9b8", "#ffc98a", tension)
    top = mix(top, "#ff9e5a", halo * 0.25); mid = mix(mid, "#ffcf7a", halo * 0.35)
    defs = (f"<linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='brillo'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.85'/>"
            f"<stop offset='1' stop-color='#ffd24a' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='aura'><stop offset='0.3' stop-color='#ffe36a' stop-opacity='{0.75 * halo:.2f}'/>"
            f"<stop offset='0.7' stop-color='#ffb02e' stop-opacity='{0.4 * halo:.2f}'/><stop offset='1' stop-color='#ff8a1e' stop-opacity='0'/></radialGradient>"
            f"<clipPath id='jorobain'><path d='{JOROBA_IN}'/></clipPath>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#cielo)'/>"]
    esc = []
    # sol y nubes tranquilas arriba
    SX, SY = 880, 900
    sr = 80 + 4 * math.sin(t * 5)
    esc.append(f"<circle cx='{SX}' cy='{SY}' r='{sr * 3:.0f}' fill='url(#brillo)'/>")
    esc.append(f"<circle cx='{SX}' cy='{SY}' r='{sr:.0f}' fill='#ffe867' stroke='#ffae22' stroke-width='9'/>")
    for a in range(0, 360, 30):
        ra = math.radians(a + t * 14)
        r1 = sr + 22; r2 = sr + 50 + 9 * math.sin(t * 5 + a)
        esc.append(f"<line x1='{SX + r1 * math.cos(ra):.0f}' y1='{SY + r1 * math.sin(ra):.0f}' x2='{SX + r2 * math.cos(ra):.0f}' y2='{SY + r2 * math.sin(ra):.0f}' stroke='#ffb020' stroke-width='9' stroke-linecap='round'/>")
    for i, (cx, cy, sc) in enumerate([(90, 960, 0.9), (520, 1040, 0.7)]):
        dx = t * (12 + 7 * i)
        esc.append(f"<g transform='translate({cx + dx:.0f},{cy}) scale({sc})' opacity='0.95'>"
                   f"<path d='M0 40 Q10 0 60 10 Q85 -30 140 0 Q190 -10 200 40 Z' fill='#fffaf0' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # dunas lejanas con palmeras de un oasis
    esc.append(f"<path d='M0 1170 Q220 1100 450 1150 T860 1130 T1080 1150 L1080 1400 L0 1400 Z' fill='#f2c77e' stroke='{INK}' stroke-width='{LW}'/>")
    for px, py, ps, ph in ((835, 1150, 0.62, 0), (930, 1160, 0.78, 1.3), (1010, 1150, 0.55, 2.1)):
        esc.append(palmera(px, py, ps, 10 * math.sin(t * 1.6 + ph)))
    esc.append(f"<path d='M0 1250 Q300 1200 600 1250 T1080 1235 L1080 1500 L0 1500 Z' fill='#eab46a' stroke='{INK}' stroke-width='{LW}'/>")
    # suelo de arena
    esc.append(f"<path d='M0 1330 Q280 1300 560 1325 T1080 1315 L1080 1920 L0 1920 Z' fill='#f4c47a' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(7):
        rx_ = 80 + i * 150; ry_ = 1560 + (i % 3) * 110
        esc.append(f"<path d='M{rx_ - 50} {ry_} Q{rx_} {ry_ - 16} {rx_ + 50} {ry_}' fill='none' stroke='#d9a256' stroke-width='7' stroke-linecap='round'/>")
    # huellas que deja al caminar
    xc = cam_x(t)
    for i in range(9):
        hx = -120 + i * 60
        if hx < xc - 200:
            esc.append(f"<ellipse cx='{hx:.0f}' cy='{1872 + (i % 2) * 18}' rx='24' ry='9' fill='#cf9446' opacity='0.8'/>")
    # ondas de calor sobre la arena
    for i in range(4):
        ox = 120 + i * 260; k = ((t * 0.7) + i * 0.27) % 1
        oy = 1360 - k * 90
        d = " ".join(f"Q{ox + (12 if j % 2 == 0 else -12)} {oy - j * 20 - 10:.0f} {ox} {oy - (j + 1) * 20:.0f}" for j in range(4))
        esc.append(f"<path d='M{ox} {oy:.0f} {d}' fill='none' stroke='#ffffff' stroke-width='6' stroke-linecap='round' opacity='{0.45 * (1 - k):.2f}'/>")
    # aura dorada detrás del dromedario en la revelación
    cam, x = dromedario(t, rev, tension)
    JX, JY = x - 10, Y_CUERPO - 175
    if halo > 0:
        esc.append(f"<circle cx='{JX:.0f}' cy='{JY}' r='{lerp(200, 420, halo) + 10 * math.sin(t * 8):.0f}' fill='url(#aura)'/>")
        for i in range(12):
            ra = math.radians(i * 30 + t * 25)
            r1 = 190; r2 = lerp(200, 330, halo) + 14 * math.sin(t * 7 + i)
            esc.append(f"<line x1='{JX + r1 * math.cos(ra):.0f}' y1='{JY + r1 * math.sin(ra):.0f}' x2='{JX + r2 * math.cos(ra):.0f}' y2='{JY + r2 * math.sin(ra):.0f}' stroke='#ffd23f' stroke-width='12' stroke-linecap='round' opacity='{0.8 * halo:.2f}'/>")
    esc.append(cam)
    # chispas doradas alrededor de la joroba
    if halo > 0:
        for cx, cy, cr, ph in CHISPAS:
            px = JX + cx * 330; py = JY + cy * 220
            a = halo * (0.5 + 0.5 * math.sin(t * 7 + ph))
            esc.append(f"<g transform='translate({px:.0f},{py:.0f}) rotate({t * 90 + ph * 50:.0f})' opacity='{a:.2f}'>"
                       f"<path d='M0 {-cr * 2} L{cr * 0.5} {-cr * 0.5} L{cr * 2} 0 L{cr * 0.5} {cr * 0.5} L0 {cr * 2} L{-cr * 0.5} {cr * 0.5} L{-cr * 2} 0 L{-cr * 0.5} {-cr * 0.5} Z' fill='#fff3a0' stroke='#e0a020' stroke-width='3'/></g>")
    # arena que vuela con el viento
    for px, py, pr, sp in ARENA:
        xx = (px + t * sp) % (W + 40) - 20
        esc.append(f"<circle cx='{xx:.0f}' cy='{py + 8 * math.sin(t * 2 + px):.0f}' r='{pr:.1f}' fill='#fff0c8' opacity='0.6'/>")
    # dunita en primer plano
    esc.append(f"<path d='M-20 1930 Q120 1850 300 1900 Q340 1915 360 1930 Z' fill='#e8ad5e' stroke='{INK}' stroke-width='7'/>")
    esc.append(f"<path d='M760 1930 Q900 1862 1100 1890 L1100 1930 Z' fill='#e8ad5e' stroke='{INK}' stroke-width='7'/>")
    z = 1 + 0.2 * seg(t, 7.0, 8.1)
    s.append(zoom(JX, JY, z, "".join(esc)))
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fffbe6' opacity='{0.7 * flash:.2f}'/>")
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>{''.join(s)}</svg>"
