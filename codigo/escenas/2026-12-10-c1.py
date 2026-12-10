"""2026-12-10-c1 · Historia: Napoleón no era bajito. Medía unos 5 pies 2 pulgadas FRANCESAS (la pulgada
francesa era de 2,71 cm y la inglesa de 2,54 cm), es decir, unos 1,67-1,70 m: la media de los franceses de
su época o algo más. La fama de «bajito» la extendieron las caricaturas británicas («Little Boney», de
James Gillray, 1803) y que su guardia de élite era más alta que la media (Britannica «Was Napoleon short?»,
History.com «Napoleon complex»).

Un Napoleón de dibujo diminuto (como en las caricaturas) entra marchando en un patio de desfile, junto a
una regla de medir de madera y un ciudadano francés de altura media. Da saltitos para parecer más alto
mientras el ciudadano lo mira desde arriba. Aparece una línea de puntos a la altura de la cabeza del
ciudadano y el cursor de la regla baja. En la REVELACION Napoleón crece de golpe hasta su altura real,
llega justo a la línea, estalla un halo dorado con rayos y destellos y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 7.2    # Napoleón crece hasta su altura real: golpe musical
MUSICA = 2

SUELO = 1790        # pies de los personajes
ALTO = 600          # altura de una persona media (pies -> coronilla) en píxeles
NX = 300            # posición final de Napoleón
CX = 800            # posición del ciudadano
RX = 545            # regla de medir

rng = np.random.default_rng(1810)
CLOUDS = [(160, 420, 1.0, 12), (720, 300, 0.8, 9), (960, 640, 0.7, 15), (430, 760, 0.6, 11)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(260, 470), rng.uniform(10, 20), rng.uniform(0, 1)) for _ in range(16)]
STONES = [(rng.uniform(0, W), rng.uniform(1560, 1900), rng.uniform(26, 48)) for _ in range(22)]
LEAVES = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(30, 55), rng.uniform(0, 6.28)) for _ in range(10)]


def fondo(t, rev):
    top = mix("#5fc4f2", "#ffb24a", rev); bot = mix("#d6f3ff", "#fff0b5", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient>"
            f"<linearGradient id='yard' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#e8cf9c', '#f2d79a', rev)}'/>"
            f"<stop offset='1' stop-color='{mix('#cfae74', '#e0b56a', rev)}'/></linearGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    for cx, cy, sc, sp in CLOUDS:
        x = (cx + t * sp) % 1400 - 200
        s.append(f"<g transform='translate({x:.0f},{cy}) scale({sc})'>"
                 f"<path d='M0 60 Q-10 10 50 15 Q70 -35 130 -5 Q170 -40 215 5 Q270 5 260 60 Z' fill='#ffffff' "
                 f"stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.95'/></g>")
    # palacio lejano (silueta sencilla, sin rótulos)
    pal = mix("#a9c3e0", "#e9b98a", rev); roof = mix("#6d86b0", "#b97f5a", rev)
    s.append(f"<g stroke='{INK}' stroke-width='6' stroke-linejoin='round'>"
             f"<rect x='120' y='1250' width='840' height='170' fill='{pal}'/>"
             f"<path d='M100 1255 L540 1150 L980 1255 Z' fill='{roof}'/>"
             f"<rect x='450' y='1190' width='180' height='230' fill='{pal}'/>"
             f"<path d='M440 1195 Q540 1080 640 1195 Z' fill='{roof}'/>"
             f"<rect x='60' y='1290' width='120' height='130' fill='{pal}'/><path d='M50 1295 L120 1240 L190 1295 Z' fill='{roof}'/>"
             f"<rect x='900' y='1290' width='120' height='130' fill='{pal}'/><path d='M890 1295 L960 1240 L1030 1295 Z' fill='{roof}'/></g>")
    win = mix("#5c7bb0", "#ffe08a", rev)
    for wx in list(range(160, 440, 70)) + list(range(670, 940, 70)):
        s.append(f"<rect x='{wx}' y='1300' width='34' height='60' rx='14' fill='{win}' stroke='{INK}' stroke-width='4'/>")
    s.append(f"<rect x='512' y='1300' width='56' height='120' rx='26' fill='{win}' stroke='{INK}' stroke-width='5'/>")
    # setos
    hed = mix("#3f9b4a", "#5f9a3a", rev)
    s.append(f"<path d='M-20 1470 L-20 1410 Q40 1370 100 1400 Q160 1360 220 1400 Q290 1365 350 1405 Q420 1370 480 1405 "
             f"Q560 1375 620 1405 Q690 1365 760 1400 Q830 1370 890 1405 Q960 1365 1030 1400 Q1080 1380 1100 1400 L1100 1470 Z' "
             f"fill='{hed}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # patio de desfile
    s.append(f"<rect x='0' y='1460' width='{W}' height='{H - 1460}' fill='url(#yard)'/>"
             f"<line x1='0' y1='1460' x2='{W}' y2='1460' stroke='{INK}' stroke-width='{LW}'/>")
    for x, y, r in STONES:
        s.append(f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='{r:.0f}' ry='{r * 0.4:.0f}' fill='{mix('#c9a46a', '#d6a75c', rev)}' opacity='0.8'/>")
    # mástil con bandera tricolor ondeando
    s.append(f"<rect x='1000' y='1040' width='16' height='430' rx='6' fill='#8a6a48' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='1008' cy='1036' r='14' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    fl = []
    for i, col in enumerate(("#2a4fb0", "#ffffff", "#e23b3b")):
        x0 = 1000 - i * 60; x1 = x0 - 60
        w0 = 10 * math.sin(t * 4 + i * 0.9); w1 = 10 * math.sin(t * 4 + (i + 1) * 0.9)
        fl.append(f"<path d='M{x0} {1055 + w0:.1f} L{x1} {1055 + w1:.1f} L{x1} {1175 + w1:.1f} L{x0} {1175 + w0:.1f} Z' fill='{col}'/>")
    w3 = 10 * math.sin(t * 4 + 2.7)
    s.append("".join(fl) + f"<path d='M1000 {1055 + 10 * math.sin(t * 4):.1f} L820 {1055 + w3:.1f} L820 {1175 + w3:.1f} L1000 {1175 + 10 * math.sin(t * 4):.1f}' "
             f"fill='none' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M820 {1055 + w3:.1f} L820 {1175 + w3:.1f}' stroke='{INK}' stroke-width='6'/>")
    # hojas que caen
    for x, ph, sp, rot in LEAVES:
        y = ((ph * 1300 + t * sp * 3) % 1300) + 600
        xx = x + 30 * math.sin(t * 1.3 + rot)
        s.append(f"<ellipse cx='{xx:.0f}' cy='{y:.0f}' rx='12' ry='6' fill='{mix('#6cc04a', '#f0a030', rev)}' stroke='{INK}' stroke-width='3' "
                 f"transform='rotate({math.degrees(rot) + t * 60:.0f} {xx:.0f} {y:.0f})'/>")
    return defs, "".join(s)


def regla(t, rev, rev_flash):
    """Regla de medir de madera, con marcas (sin números) y cursor que baja."""
    top = SUELO - 700
    s = [f"<rect x='{RX - 40}' y='{top}' width='80' height='{SUELO - top + 10}' rx='10' fill='{mix('#f0c27a', '#ffd88a', rev)}' "
         f"stroke='{INK}' stroke-width='{LW}'/>"]
    for i, y in enumerate(range(SUELO - 30, top + 10, -30)):
        ln = 44 if i % 5 == 4 else 22
        s.append(f"<line x1='{RX - 40}' y1='{y}' x2='{RX - 40 + ln}' y2='{y}' stroke='{INK}' stroke-width='{5 if ln > 30 else 3}'/>")
    # cursor (escuadra) que baja hasta la altura media
    yc = lerp(top - 20, SUELO - ALTO, seg(t, 4.9, 6.6))
    col = mix("#ff5a5f", "#ffe14a", rev_flash)
    s.append(f"<rect x='{RX - 70}' y='{yc - 14:.1f}' width='140' height='28' rx='8' fill='{col}' stroke='{INK}' stroke-width='6'/>")
    return "".join(s)


def ojo(x, y, r, t, mira=(0, 0), abre=1.0, periodo=3.3, fase=0.0):
    b = 1.0 if ((t + fase) % periodo) > 0.13 else 0.12
    k = b * abre
    return (f"<g transform='translate({x},{y}) scale(1,{k:.2f})'><ellipse rx='{r}' ry='{r * 1.2:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='{mira[0]}' cy='{mira[1]}' r='{r * 0.55:.1f}' fill='#2a1a14'/>"
            f"<circle cx='{mira[0] - r * 0.2:.1f}' cy='{mira[1] - r * 0.3:.1f}' r='{r * 0.2:.1f}' fill='#fff'/></g>")


def napoleon(t, x, sc, paso, salto, sonrisa):
    """Emperador de dibujo original: bicornio de lado, casaca azul con solapas blancas, cuello rojo,
    charreteras doradas, calzón blanco, botas altas y la mano metida en el chaleco."""
    sw = 22 * math.sin(paso) if paso else 0
    g = [f"<g transform='translate({x:.1f},{SUELO - salto:.1f}) scale({sc:.4f})'>",
         f"<ellipse cx='0' cy='{salto / max(sc, 0.01):.0f}' rx='120' ry='20' fill='#000' opacity='0.2'/>"]
    # piernas (calzón blanco + botas)
    for lx, a in ((-32, sw), (32, -sw)):
        g.append(f"<g transform='translate({lx},-300) rotate({a:.1f})'>"
                 f"<rect x='-28' y='0' width='56' height='170' rx='22' fill='#f7f4ea' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M-32 140 L32 140 L30 290 L54 290 Q66 300 54 312 L-32 312 Z' fill='#1f1b1e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
                 f"<rect x='-36' y='128' width='72' height='26' rx='8' fill='#2b2528' stroke='{INK}' stroke-width='6'/></g>")
    # faldones de la casaca
    g.append(f"<path d='M-95 -330 L-120 -205 L-40 -215 L0 -300 L40 -215 L120 -205 L95 -330 Z' fill='#24398c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # cuerpo
    g.append(f"<path d='M-100 -470 Q-115 -380 -95 -300 L95 -300 Q115 -380 100 -470 Q0 -500 -100 -470 Z' fill='#2c46a6' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-42 -478 L42 -478 L34 -300 L-34 -300 Z' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M-58 -470 L-30 -470 L-24 -330 L-48 -330 Z' fill='#f4f1e6' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M58 -470 L30 -470 L24 -330 L48 -330 Z' fill='#f4f1e6' stroke='{INK}' stroke-width='5'/>")
    for by in (-440, -400, -360):
        g.append(f"<circle cx='-44' cy='{by}' r='7' fill='#ffd23f' stroke='{INK}' stroke-width='3'/><circle cx='44' cy='{by}' r='7' fill='#ffd23f' stroke='{INK}' stroke-width='3'/>")
    g.append(f"<rect x='-100' y='-318' width='200' height='26' rx='8' fill='#f4f1e6' stroke='{INK}' stroke-width='6'/>")
    # brazo izquierdo (balanceo) y mano detrás
    g.append(f"<g transform='translate(-98,-462) rotate({8 - sw * 0.6:.1f})'><rect x='-26' y='0' width='50' height='160' rx='22' fill='#2c46a6' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect x='-28' y='130' width='54' height='22' rx='8' fill='#e23b3b' stroke='{INK}' stroke-width='5'/>"
             f"<circle cx='0' cy='172' r='24' fill='#f6cfa8' stroke='{INK}' stroke-width='6'/></g>")
    # brazo derecho doblado: mano dentro del chaleco
    g.append(f"<path d='M98 -460 Q130 -380 60 -360 L20 -372' fill='none' stroke='{INK}' stroke-width='62' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<path d='M98 -460 Q130 -380 60 -360 L20 -372' fill='none' stroke='#2c46a6' stroke-width='44' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<rect x='36' y='-388' width='24' height='48' rx='6' fill='#e23b3b' stroke='{INK}' stroke-width='5' transform='rotate(-15 48 -364)'/>")
    # charreteras doradas
    for ex in (-98, 98):
        g.append(f"<ellipse cx='{ex}' cy='-468' rx='40' ry='18' fill='#ffcf3a' stroke='{INK}' stroke-width='6'/>")
        for fx in range(-30, 34, 12):
            g.append(f"<line x1='{ex + fx}' y1='-454' x2='{ex + fx}' y2='-430' stroke='#e0a41c' stroke-width='5' stroke-linecap='round'/>")
    # cuello rojo
    g.append(f"<path d='M-48 -488 L48 -488 L42 -462 L-42 -462 Z' fill='#e23b3b' stroke='{INK}' stroke-width='6'/>")
    # cabeza
    g.append(f"<circle cx='0' cy='-528' r='72' fill='#f6cfa8' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='-72' cy='-525' rx='12' ry='18' fill='#f6cfa8' stroke='{INK}' stroke-width='6'/>"
             f"<ellipse cx='72' cy='-525' rx='12' ry='18' fill='#f6cfa8' stroke='{INK}' stroke-width='6'/>")
    # mechón de pelo oscuro en la frente
    g.append(f"<path d='M-62 -560 Q-30 -600 30 -590 Q10 -570 -6 -548 Q-20 -566 -36 -546 Q-48 -560 -62 -545 Z' fill='#3a2418' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append(ojo(-26, -526, 15, t, (3, 2), 1.0, 3.1, 0.4) + ojo(26, -526, 15, t, (3, 2), 1.0, 3.1, 0.4))
    g.append(f"<path d='M-44 -552 L-12 -548' stroke='{INK}' stroke-width='6' stroke-linecap='round'/><path d='M12 -548 L44 -552' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M0 -518 Q10 -500 -4 -496' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    smile = lerp(4, 18, sonrisa)
    g.append(f"<path d='M-20 -482 Q0 {-482 + smile:.1f} 20 -482' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='-44' cy='-494' r='10' fill='#ff9a8a' opacity='0.6'/><circle cx='44' cy='-494' r='10' fill='#ff9a8a' opacity='0.6'/>")
    # bicornio de lado con escarapela tricolor (por encima de la coronilla)
    g.append(f"<path d='M-150 -575 Q-70 -585 0 -582 Q70 -585 150 -575 Q120 -660 0 -690 Q-120 -660 -150 -575 Z' fill='#1f1b1e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-140 -582 Q0 -600 140 -582' fill='none' stroke='#ffcf3a' stroke-width='6'/>")
    g.append(f"<circle cx='78' cy='-622' r='24' fill='#e23b3b' stroke='{INK}' stroke-width='5'/><circle cx='78' cy='-622' r='15' fill='#ffffff'/><circle cx='78' cy='-622' r='7' fill='#2a4fb0'/>")
    g.append("</g>")
    return "".join(g)


def ciudadano(t, mira_abajo, asombro):
    """Ciudadano francés de altura media: gorro rojo, chaleco a rayas, pantalón y zuecos."""
    sway = 3 * math.sin(t * 2.1)
    g = [f"<g transform='translate({CX},{SUELO}) rotate({sway:.2f})'>",
         f"<ellipse cx='0' cy='0' rx='120' ry='20' fill='#000' opacity='0.2'/>"]
    for lx in (-34, 34):
        g.append(f"<rect x='{lx - 30}' y='-300' width='60' height='280' rx='22' fill='#4b6a8a' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<path d='M{lx - 38} -36 L{lx + 44} -36 Q{lx + 62} -10 {lx + 44} 6 L{lx - 38} 6 Z' fill='#9a6436' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-100 -470 Q-112 -380 -96 -280 L96 -280 Q112 -380 100 -470 Q0 -500 -100 -470 Z' fill='#f4efe1' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for i, vx in enumerate(range(-70, 80, 28)):
        g.append(f"<line x1='{vx}' y1='-470' x2='{vx}' y2='-290' stroke='{'#e23b3b' if i % 2 else '#2a4fb0'}' stroke-width='10'/>")
    g.append(f"<path d='M-100 -470 Q-112 -380 -96 -280 L96 -280 Q112 -380 100 -470 Q0 -500 -100 -470 Z' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M-30 -482 L0 -440 L30 -482' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # brazos en jarras
    for sx in (-1, 1):
        g.append(f"<path d='M{sx * 98} -460 Q{sx * 160} -390 {sx * 104} -330' fill='none' stroke='{INK}' stroke-width='56' stroke-linecap='round'/>"
                 f"<path d='M{sx * 98} -460 Q{sx * 160} -390 {sx * 104} -330' fill='none' stroke='#f4efe1' stroke-width='38' stroke-linecap='round'/>"
                 f"<circle cx='{sx * 100}' cy='-326' r='24' fill='#f2c49b' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='-528' r='72' fill='#f2c49b' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='-72' cy='-525' rx='12' ry='18' fill='#f2c49b' stroke='{INK}' stroke-width='6'/><ellipse cx='72' cy='-525' rx='12' ry='18' fill='#f2c49b' stroke='{INK}' stroke-width='6'/>")
    # bigote y pelo
    g.append(f"<path d='M-34 -494 Q-16 -508 0 -496 Q16 -508 34 -494 Q16 -484 0 -492 Q-16 -484 -34 -494 Z' fill='#6b3f22' stroke='{INK}' stroke-width='4'/>")
    my = lerp(0, 8, mira_abajo); mx = lerp(0, -8, mira_abajo)
    abre = lerp(1.0, 1.25, asombro)
    g.append(ojo(-26, -534, 14, t, (mx, my), abre, 2.7, 1.1) + ojo(26, -534, 14, t, (mx, my), abre, 2.7, 1.1))
    g.append(f"<path d='M0 -524 Q10 -508 -4 -504' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    if asombro > 0.5:
        g.append(f"<ellipse cx='0' cy='-472' rx='12' ry='14' fill='#7a2a2a' stroke='{INK}' stroke-width='5'/>")
    else:
        g.append(f"<path d='M-14 -474 Q0 -466 14 -474' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # gorro rojo caído hacia un lado (no sobresale por encima de la coronilla más que el pelo)
    g.append(f"<path d='M-74 -548 Q-70 -612 0 -604 Q60 -600 74 -560 Q40 -580 -74 -548 Z' fill='#e23b3b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-78 -556 Q0 -578 78 -556' fill='none' stroke='{INK}' stroke-width='8'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.6)
    flash = seg(t, REVELACION, REVELACION + 0.25) * (1 - seg(t, REVELACION + 0.4, REVELACION + 1.4))
    defs, fondo_svg = fondo(t, rev)
    defs += ("<radialGradient id='halo'><stop offset='0' stop-color='#fff8d0' stop-opacity='0.95'/>"
             "<stop offset='0.5' stop-color='#ffd84a' stop-opacity='0.6'/><stop offset='1' stop-color='#ffb000' stop-opacity='0'/></radialGradient>")
    s = [fondo_svg]
    # halo y rayos detrás de Napoleón en la revelación
    if rev > 0:
        hx, hy = NX, SUELO - 330
        s.append(f"<circle cx='{hx}' cy='{hy}' r='{lerp(80, 430, rev):.0f}' fill='url(#halo)'/>")
        rays = []
        for i in range(14):
            a = math.radians(i * 360 / 14 + t * 25)
            r1, r2 = 140, lerp(160, 520, rev)
            a2 = a + 0.09
            rays.append(f"<path d='M{hx + r1 * math.cos(a):.0f} {hy + r1 * math.sin(a):.0f} L{hx + r2 * math.cos(a):.0f} {hy + r2 * math.sin(a):.0f} "
                        f"L{hx + r2 * math.cos(a2):.0f} {hy + r2 * math.sin(a2):.0f} Z' fill='#fff3a0' opacity='{0.55 * rev:.2f}'/>")
        s.append("".join(rays))
    s.append(regla(t, rev, flash))
    # línea de puntos a la altura media (cabeza del ciudadano)
    ln = seg(t, 5.2, 6.4)
    if ln > 0:
        yl = SUELO - ALTO
        x2 = lerp(CX, 120, ln)
        col = mix("#ffffff", "#ffe14a", rev)
        s.append(f"<line x1='{CX - 60}' y1='{yl}' x2='{x2:.0f}' y2='{yl}' stroke='{INK}' stroke-width='14' stroke-dasharray='30 18' stroke-linecap='round'/>"
                 f"<line x1='{CX - 60}' y1='{yl}' x2='{x2:.0f}' y2='{yl}' stroke='{col}' stroke-width='7' stroke-dasharray='30 18' stroke-linecap='round'/>")
    # Napoleón: entra marchando diminuto, da saltitos y en la revelación crece
    x = lerp(30, NX, seg(t, 0, 2.3))
    paso = t * 11 if t < 2.3 else 0
    salto = 0.0
    if 2.6 < t < 4.8:
        salto = abs(math.sin((t - 2.6) * 2 * math.pi / 0.55)) * 45
    elif 5.6 < t < REVELACION - 0.1:
        salto = abs(math.sin((t - 5.6) * 2 * math.pi / 0.4)) * 25
    sc = 0.5 + 0.5 * (rebote(t, REVELACION, 0.6) if t >= REVELACION else 0)
    bob = 6 * abs(math.sin(t * 11)) if t < 2.3 else 0
    s.append(napoleon(t, x, sc, paso, salto * sc * 2 + bob, seg(t, REVELACION + 0.3, REVELACION + 0.8)))
    s.append(ciudadano(t, seg(t, 1.8, 2.6) * (1 - seg(t, REVELACION, REVELACION + 0.4)), seg(t, REVELACION + 0.1, REVELACION + 0.4)))
    # destellos
    if rev > 0:
        for a, r, sz, ph in SPARK:
            k = ((t * 0.8 + ph) % 1.0)
            rr = r + 120 * k
            px, py = NX + rr * math.cos(a + t * 0.4), SUELO - 330 + rr * math.sin(a + t * 0.4)
            o = rev * (1 - k)
            s.append(f"<path d='M{px:.0f} {py - sz:.0f} L{px + sz * 0.3:.0f} {py:.0f} L{px:.0f} {py + sz:.0f} L{px - sz * 0.3:.0f} {py:.0f} Z' "
                     f"fill='#fffbe0' stroke='{INK}' stroke-width='3' opacity='{o:.2f}'/>")
    if flash > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#fff8dc' opacity='{0.45 * flash:.2f}'/>")
    z = 1 + 0.12 * seg(t, REVELACION, 9.6)
    cuerpo = zoom(540, 1420, z, "".join(s))
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{cuerpo}</svg>")
