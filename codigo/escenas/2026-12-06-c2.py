"""2026-12-06-c2 · La primera webcam vigilaba una cafetera (Cambridge, 1991).

Una cafetera de goteo con cara prepara café en la cocina de un laboratorio. Llega una taza
a por café, pero la jarra se ha vaciado: la taza se va triste. Un brazo con una cámara sale
de la pared y apunta a la cafetera; en la REVELACION se enciende un monitor antiguo que
muestra la cafetera en directo, en gris y pixelada.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 6.9   # se enciende el monitor con la imagen en directo
MUSICA = 6

rng = np.random.default_rng(12)
CLOUDS = [(rng.uniform(0, 600), rng.uniform(470, 700), rng.uniform(0.6, 1.0)) for _ in range(3)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(150, 330), rng.uniform(6, 13)) for _ in range(14)]


def nivel_cafe(t):
    """Nivel del café en la jarra (0 vacía, 1 llena)."""
    if t < 2.3:
        return lerp(0.35, 0.8, seg(t, 0, 2.2))
    if t < 5.4:
        return lerp(0.8, 0.0, seg(t, 2.3, 3.4))
    return lerp(0.0, 0.85, seg(t, 5.2, 7.0))


def gotea(t):
    return t < 2.2 or 5.2 < t < 7.2


def cafetera(t, gris=False):
    """Cafetera de goteo original: columna con cara, tapa, filtro, jarra de cristal y base."""
    def c(col):
        if not gris:
            return col
        v = int(sum(int(col[i:i + 2], 16) for i in (1, 3, 5)) / 3)
        v = int(lerp(60, 230, v / 255))
        return "#%02x%02x%02x" % (v, v, v)
    lvl = nivel_cafe(t)
    vacia = seg(t, 3.2, 3.6) * (1 - seg(t, 5.6, 6.4))      # cara de preocupación
    feliz = seg(t, REVELACION, REVELACION + 0.3)
    blink = 0.12 if (t % 2.7) < 0.12 or (gris and False) else 1.0
    g = []
    # sombra
    g.append(f"<ellipse cx='375' cy='1645' rx='260' ry='18' fill='#000' opacity='0.2'/>")
    # base y placa
    g.append(f"<rect x='140' y='1580' width='470' height='62' rx='20' fill='{c('#3a3f4b')}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<ellipse cx='475' cy='1584' rx='130' ry='14' fill='{c('#22252c')}'/>")
    # columna
    g.append(f"<rect x='140' y='1060' width='200' height='545' rx='30' fill='{c('#e8453c')}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='162' y='1210' width='22' height='330' rx='11' fill='{c('#ff8a7a')}' opacity='0.7'/>")
    # botón encendido
    on = 0.6 + 0.4 * math.sin(t * 6)
    g.append(f"<circle cx='240' cy='1500' r='22' fill='{c('#3a3f4b')}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='240' cy='1500' r='11' fill='{c(mix('#ff9f1c', '#ffe08a', on))}'/>")
    # cara
    for ex in (195, 285):
        g.append(f"<ellipse cx='{ex}' cy='1290' rx='30' ry='34' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        py = 1296 + 6 * vacia
        g.append(f"<g transform='translate({ex + 4:.0f},{py:.0f}) scale(1,{blink})'><circle r='16' fill='{INK}'/>"
                 f"<circle cx='-5' cy='-6' r='6' fill='#fff'/></g>")
    # cejas preocupadas
    if vacia > 0.02:
        g.append(f"<path d='M168 {1250 + 4*vacia:.0f} L218 {1244 - 8*vacia:.0f}' stroke='{INK}' stroke-width='8' stroke-linecap='round' opacity='{vacia:.2f}'/>")
        g.append(f"<path d='M312 {1250 + 4*vacia:.0f} L262 {1244 - 8*vacia:.0f}' stroke='{INK}' stroke-width='8' stroke-linecap='round' opacity='{vacia:.2f}'/>")
    g.append(f"<ellipse cx='172' cy='1352' rx='18' ry='10' fill='{c('#ff9aa2')}' opacity='0.8'/>")
    g.append(f"<ellipse cx='308' cy='1352' rx='18' ry='10' fill='{c('#ff9aa2')}' opacity='0.8'/>")
    curva = lerp(lerp(22, -14, vacia), 34, feliz)
    g.append(f"<path d='M205 1365 Q240 {1365 + curva:.0f} 275 1365' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    # tapa (depósito)
    g.append(f"<rect x='140' y='1025' width='470' height='150' rx='34' fill='{c('#e8453c')}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='175' y='1045' width='400' height='26' rx='13' fill='{c('#c2302a')}'/>")
    # filtro
    g.append(f"<path d='M395 1170 L555 1170 L530 1228 L420 1228 Z' fill='{c('#2f3340')}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # gotas
    if gotea(t):
        for k in range(3):
            ph = (t * 1.6 + k / 3) % 1
            fin = lerp(1575, 1335, lvl)
            yy = lerp(1232, fin, ph)
            g.append(f"<ellipse cx='475' cy='{yy:.0f}' rx='7' ry='11' fill='{c('#6b3a1f')}'/>")
    # jarra de cristal
    jarra = ("M415 1285 L535 1285 L542 1318 Q592 1360 592 1440 L592 1545 Q592 1580 557 1580 "
             "L393 1580 Q358 1580 358 1545 L358 1440 Q358 1360 408 1318 Z")
    cid = "jg" if gris else "jc"
    g.append(f"<clipPath id='{cid}'><path d='{jarra}'/></clipPath>")
    g.append(f"<path d='{jarra}' fill='{c('#dff3ff')}' opacity='0.85'/>")
    ytop = lerp(1580, 1330, lvl)
    ola = 6 * math.sin(t * 5)
    g.append(f"<g clip-path='url(#{cid})'>"
             f"<path d='M340 {ytop + ola:.0f} Q420 {ytop - 10 - ola:.0f} 475 {ytop:.0f} T610 {ytop + ola:.0f} L610 1600 L340 1600 Z' fill='{c('#6b3a1f')}'/>"
             f"<path d='M340 {ytop + ola + 6:.0f} Q420 {ytop - 4 - ola:.0f} 475 {ytop + 6:.0f} T610 {ytop + ola + 6:.0f}' fill='none' stroke='{c('#a8643a')}' stroke-width='8'/></g>")
    g.append(f"<path d='{jarra}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M382 1420 Q382 1372 418 1342' fill='none' stroke='#fff' stroke-width='10' stroke-linecap='round' opacity='0.8'/>")
    # collar y asa
    g.append(f"<rect x='405' y='1270' width='140' height='34' rx='10' fill='{c('#2f3340')}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M588 1350 Q660 1350 660 1420 Q660 1490 592 1495' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>")
    g.append(f"<path d='M588 1350 Q660 1350 660 1420 Q660 1490 592 1495' fill='none' stroke='{c('#2f3340')}' stroke-width='16' stroke-linecap='round'/>")
    return "".join(g)


def vapor(t):
    s = []
    for k in range(3):
        ph = (t * 0.45 + k / 3) % 1
        x0 = 440 + k * 55
        y0 = lerp(1020, 900, ph)
        a = 0.55 * math.sin(math.pi * ph)
        s.append(f"<path d='M{x0} {y0 + 70:.0f} q -22 -18 0 -35 q 22 -18 0 -35' fill='none' stroke='#fff' stroke-width='12' "
                 f"stroke-linecap='round' opacity='{a:.2f}'/>")
    return "".join(s)


def taza(t):
    """Taza con cara: llega saltando, ve la jarra vacía y se va triste."""
    if t < 2.5 or t > 5.6:
        return ""
    x = lerp(1180, 790, seg(t, 2.5, 3.5))
    x = lerp(x, 1200, seg(t, 4.7, 5.6))
    salto = abs(math.sin((t - 2.5) * 9)) * 40 * (1 - seg(t, 3.4, 3.6) + seg(t, 4.7, 4.8))
    triste = seg(t, 3.6, 4.0)
    tilt = -10 * triste
    blink = 0.12 if (t % 2.3) < 0.12 else 1.0
    g = [f"<g transform='translate({x:.0f},{1640 - salto:.0f}) rotate({tilt:.1f})'>"]
    g.append(f"<path d='M58 -120 Q110 -120 110 -75 Q110 -32 58 -36' fill='none' stroke='{INK}' stroke-width='26'/>"
             f"<path d='M58 -120 Q110 -120 110 -75 Q110 -32 58 -36' fill='none' stroke='#f7f3ea' stroke-width='12'/>")
    g.append(f"<path d='M-70 -160 L70 -160 L62 -10 Q60 0 48 0 L-48 0 Q-60 0 -62 -10 Z' fill='#f7f3ea' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-67' y='-130' width='133' height='22' fill='#3fa7d6'/>")
    g.append(f"<ellipse cx='0' cy='-160' rx='70' ry='14' fill='#e6dfcf' stroke='{INK}' stroke-width='7'/>")
    for ex in (-26, 22):
        g.append(f"<g transform='translate({ex - 6},{-72 + 4*triste:.0f}) scale(1,{blink})'><circle r='12' fill='{INK}'/><circle cx='-4' cy='-4' r='4' fill='#fff'/></g>")
    boca = lerp(14, -12, triste)
    g.append(f"<path d='M-20 -38 Q-2 {-38 + boca:.0f} 16 -38' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    if triste > 0.3:
        g.append(f"<path d='M50 -110 q 10 18 0 26 q -10 -8 0 -26' fill='#7fd1ff' stroke='{INK}' stroke-width='4' opacity='{triste:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def camara(t):
    """Brazo de pared con cámara que sale y apunta a la cafetera."""
    k = seg(t, 4.6, 5.6)
    if k <= 0:
        return ""
    ex = lerp(1120, 820, k)              # extremo del brazo
    ang = lerp(0, -38, seg(t, 5.4, 6.2)) + 3 * math.sin(t * 7) * (1 - seg(t, 6.2, 6.7))
    g = []
    # soporte en la pared
    g.append(f"<rect x='1040' y='1080' width='60' height='110' rx='12' fill='#8a93a3' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M1050 1135 L{ex:.0f} 1135' stroke='{INK}' stroke-width='30' stroke-linecap='round'/>"
             f"<path d='M1050 1135 L{ex:.0f} 1135' stroke='#c9ced6' stroke-width='16' stroke-linecap='round'/>")
    # cono de visión
    cono = seg(t, 6.1, 6.6)
    if cono > 0:
        a = 0.28 * cono * (0.8 + 0.2 * math.sin(t * 9))
        g.append(f"<path d='M{ex - 70:.0f} 1150 L330 1300 L560 1600 Z' fill='#fff59a' opacity='{a:.2f}'/>")
    g.append(f"<g transform='translate({ex:.0f},1135) rotate({ang:.1f})'>")
    g.append(f"<rect x='-80' y='-48' width='130' height='96' rx='18' fill='#4b5563' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-118' y='-34' width='46' height='68' rx='10' fill='#2f3340' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='-118' cy='0' r='26' fill='#1b2230' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='-118' cy='0' r='12' fill='#5ec8ff'/><circle cx='-123' cy='-6' r='5' fill='#fff'/>")
    led = 1.0 if (t * 2) % 1 < 0.55 else 0.2
    g.append(f"<circle cx='26' cy='-24' r='10' fill='#ff3b3b' opacity='{led:.2f}' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    # cable hacia el monitor
    cab = seg(t, 6.3, 6.9)
    if cab > 0:
        g.append(f"<path d='M1070 1190 Q1060 1300 1010 {lerp(1200, 1420, cab):.0f}' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    return "".join(g)


def destello(t):
    """Rayos y brillo detrás del monitor (se dibujan detrás de todo lo de la encimera)."""
    on = seg(t, REVELACION + 0.1, REVELACION + 0.5)
    if on <= 0:
        return ""
    g = []
    for i in range(12):
        a = i * 30 + t * 25
        g.append(f"<path d='M855 1470 L{855 + 330*math.cos(math.radians(a - 6)):.0f} {1470 + 330*math.sin(math.radians(a - 6)):.0f} "
                 f"L{855 + 330*math.cos(math.radians(a + 6)):.0f} {1470 + 330*math.sin(math.radians(a + 6)):.0f} Z' fill='#fff7c2' opacity='{0.4*on:.2f}'/>")
    g.append(f"<circle cx='855' cy='1470' r='{lerp(150, 260, on):.0f}' fill='url(#brillo)' opacity='{on:.2f}'/>")
    return "".join(g)


def monitor(t):
    """Monitor de tubo que se enciende en la revelación con la cafetera en directo, en gris."""
    k = rebote(t, REVELACION - 0.05, 0.5)
    if k <= 0:
        return ""
    on = seg(t, REVELACION + 0.1, REVELACION + 0.5)
    g = []
    if False:
        for i in range(12):
            a = i * 30 + t * 25
            g.append(f"<path d='M855 1470 L{855 + 420*math.cos(math.radians(a - 6)):.0f} {1470 + 420*math.sin(math.radians(a - 6)):.0f} "
                     f"L{855 + 420*math.cos(math.radians(a + 6)):.0f} {1470 + 420*math.sin(math.radians(a + 6)):.0f} Z' fill='#fff7c2' opacity='{0.35*on:.2f}'/>")
        g.append(f"<circle cx='855' cy='1470' r='{lerp(150, 260, on):.0f}' fill='url(#brillo)' opacity='{on:.2f}'/>")
    g.append(f"<g transform='translate(855,1640) scale({k:.3f}) translate(-855,-1640)'>")
    g.append(f"<ellipse cx='855' cy='1645' rx='190' ry='14' fill='#000' opacity='0.2'/>")
    g.append(f"<rect x='790' y='1590' width='130' height='50' rx='10' fill='#cfc6ad' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='680' y='1330' width='350' height='270' rx='30' fill='#e8dfc6' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='710' y='1356' width='290' height='206' rx='22' fill='{mix('#1c2a24', '#2c3a34', on)}' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<circle cx='990' cy='1580' r='8' fill='{mix('#555555', '#5dff8a', on)}'/>")
    if on > 0:
        g.append("<clipPath id='pant'><rect x='716' y='1362' width='278' height='194' rx='18'/></clipPath>")
        g.append(f"<g clip-path='url(#pant)' opacity='{on:.2f}'><rect x='700' y='1350' width='320' height='220' fill='#9aa39e'/>")
        g.append(f"<g transform='translate(777,1362) scale(0.3) translate(-140,-1010)'>{cafetera(t, gris=True)}</g>")
        # píxeles y líneas de barrido
        for yy in range(1360, 1565, 9):
            g.append(f"<rect x='710' y='{yy}' width='290' height='3' fill='#000' opacity='0.18'/>")
        barra = 1360 + ((t * 160) % 210)
        g.append(f"<rect x='710' y='{barra:.0f}' width='290' height='16' fill='#fff' opacity='0.15'/>")
        rec = 1.0 if (t * 2.5) % 1 < 0.6 else 0.25
        g.append(f"<circle cx='970' cy='1385' r='10' fill='#ff3b3b' opacity='{rec:.2f}'/></g>")
    g.append("</g>")
    # chispas alrededor
    if on > 0:
        for ph, r, sz in SPARK:
            a = ph + t * 1.5
            rr = r * (0.7 + 0.3 * seg(t, REVELACION, REVELACION + 1))
            x = 855 + rr * math.cos(a); y = 1470 + rr * 0.8 * math.sin(a)
            s = sz * (0.6 + 0.4 * math.sin(t * 6 + ph))
            g.append(f"<path d='M{x:.0f} {y - s*2:.0f} L{x + s*0.5:.0f} {y - s*0.5:.0f} L{x + s*2:.0f} {y:.0f} L{x + s*0.5:.0f} {y + s*0.5:.0f} "
                     f"L{x:.0f} {y + s*2:.0f} L{x - s*0.5:.0f} {y + s*0.5:.0f} L{x - s*2:.0f} {y:.0f} L{x - s*0.5:.0f} {y - s*0.5:.0f} Z' fill='#fff59a' opacity='{on:.2f}'/>")
    return "".join(g)


def frame(t):
    rev = seg(t, REVELACION, REVELACION + 0.6)
    wall_top = mix("#cfeee3", "#9fc9cf", rev)
    wall_low = mix("#a9dcc9", "#7fb3ba", rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='pared' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_top}'/><stop offset='1' stop-color='{wall_low}'/></linearGradient>",
         f"<linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#6ec3f2'/><stop offset='1' stop-color='#cdeefd'/></linearGradient>",
         "<radialGradient id='brillo'><stop offset='0' stop-color='#ffffff' stop-opacity='0.9'/><stop offset='1' stop-color='#bdf3ff' stop-opacity='0'/></radialGradient>",
         "</defs>"]
    cuerpo = []
    cuerpo.append(f"<rect width='{W}' height='{H}' fill='url(#pared)'/>")
    # ventana con nubes
    cuerpo.append(f"<rect x='300' y='420' width='480' height='470' rx='26' fill='url(#cielo)' stroke='{INK}' stroke-width='{LW}'/>")
    cuerpo.append("<clipPath id='vent'><rect x='304' y='424' width='472' height='462' rx='22'/></clipPath><g clip-path='url(#vent)'>")
    for i, (cx, cy, sc) in enumerate(CLOUDS):
        x = (cx + t * (18 + 8 * i)) % 760 + 160
        cuerpo.append(f"<g transform='translate({x:.0f},{cy:.0f}) scale({sc:.2f})'>"
                      f"<path d='M0 40 Q10 0 55 10 Q80 -30 130 0 Q175 -5 180 40 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    cuerpo.append(f"<path d='M300 800 Q420 760 540 790 T780 780 L780 890 L300 890 Z' fill='#7cc576' stroke='{INK}' stroke-width='6'/>")
    cuerpo.append("</g>")
    cuerpo.append(f"<line x1='540' y1='420' x2='540' y2='890' stroke='{INK}' stroke-width='{LW}'/>"
                  f"<line x1='300' y1='655' x2='780' y2='655' stroke='{INK}' stroke-width='{LW}'/>")
    cuerpo.append(f"<rect x='270' y='880' width='540' height='34' rx='10' fill='#f2ead8' stroke='{INK}' stroke-width='{LW}'/>")
    # azulejos
    cuerpo.append(f"<rect x='0' y='1300' width='{W}' height='345' fill='{mix('#f4f1e8', '#c9d3d6', rev)}'/>")
    for yy in range(1300, 1645, 70):
        cuerpo.append(f"<line x1='0' y1='{yy}' x2='{W}' y2='{yy}' stroke='#cfc8b8' stroke-width='4'/>")
    for row, yy in enumerate(range(1300, 1640, 70)):
        for xx in range(-35 if row % 2 else 0, W, 70):
            cuerpo.append(f"<line x1='{xx}' y1='{yy}' x2='{xx}' y2='{yy + 70}' stroke='#cfc8b8' stroke-width='4'/>")
    cuerpo.append(f"<line x1='0' y1='1300' x2='{W}' y2='1300' stroke='{INK}' stroke-width='6'/>")
    # encimera y muebles
    cuerpo.append(f"<rect x='-20' y='1640' width='{W + 40}' height='48' fill='#d99a5b' stroke='{INK}' stroke-width='{LW}'/>")
    cuerpo.append(f"<rect x='-20' y='1688' width='{W + 40}' height='260' fill='#5aa0a8' stroke='{INK}' stroke-width='{LW}'/>")
    for x0 in (30, 380, 730):
        cuerpo.append(f"<rect x='{x0}' y='1715' width='320' height='230' rx='14' fill='#6bb4bc' stroke='{INK}' stroke-width='7'/>")
        cuerpo.append(f"<rect x='{x0 + 130}' y='1740' width='60' height='16' rx='8' fill='#f2ead8' stroke='{INK}' stroke-width='5'/>")
    cuerpo.append(vapor(t))
    cuerpo.append(destello(t))
    # entrada de la cafetera desde la izquierda con rebote
    dx = lerp(-380, 0, seg(t, 0, 1.0))
    sq = 1 + 0.06 * math.sin(clamp((t - 0.9) / 0.4) * math.pi) if 0.9 < t < 1.3 else 1.0
    bob = 6 * math.sin(t * 2.2) * (1 - seg(t, REVELACION, REVELACION + 0.1)) + (-18 * math.sin(clamp((t - REVELACION - 0.05) / 0.4) * math.pi) if REVELACION + 0.05 < t < REVELACION + 0.45 else 0)
    cuerpo.append(f"<g transform='translate({dx:.0f},{bob:.1f}) translate(375,1640) scale({1/sq:.3f},{sq:.3f}) translate(-375,-1640)'>{cafetera(t)}</g>")
    cuerpo.append(taza(t))
    cuerpo.append(monitor(t))
    cuerpo.append(camara(t))
    z = 1 + 0.16 * seg(t, REVELACION, 8.1)
    s.append(zoom(800, 1450, z, "".join(cuerpo)))
    s.append("</svg>")
    return "".join(s)
