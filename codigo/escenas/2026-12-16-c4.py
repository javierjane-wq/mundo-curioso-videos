"""Jonathan, la tortuga gigante de Santa Elena: el animal terrestre vivo más viejo (unos 194 años en 2026).

Una tortuga gigante de caparazón abombado entra andando por el prado de la isla (0-2,4 s), estira el
cuello y mordisquea una flor (2,4-4,7 s); llega rodando una tarta y sus velas se encienden una a una
(4,7-6,9 s). En la REVELACION estalla una fiesta: luz dorada, confeti, gorrito de cumpleaños y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 6.6    # fiesta de cumpleaños: golpe musical
MUSICA = 6

rng = np.random.default_rng(1832)
CONFETI = [(rng.uniform(40, 1040), rng.uniform(-60, 400), rng.uniform(0, 360), rng.uniform(-1, 1),
            ["#ff5a5f", "#ffd23f", "#3ec1d3", "#8ac926", "#ff8fd0", "#ffffff"][i % 6]) for i in range(70)]
HIERBA = [(rng.uniform(0, W), rng.uniform(1180, 1900), rng.uniform(0.7, 1.3), rng.uniform(0, 6.28)) for _ in range(55)]
NUBES = [(160, 430, 1.3, 10), (760, 300, 1.0, 14), (520, 640, 0.8, 8)]
VELAS = [-70, -35, 0, 35, 70]


def nube(x, y, s):
    return (f"<g transform='translate({x:.0f},{y}) scale({s})'><path d='M0 50 Q-10 0 50 5 Q80 -40 140 0 "
            f"Q200 -20 215 40 Q250 60 220 85 L10 85 Q-30 80 0 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' "
            f"stroke-linejoin='round'/></g>")


def pata(x, lift, col, oscura=False):
    c = mix(col, "#000000", 0.25) if oscura else col
    g = (f"<g transform='translate({x:.1f},{-lift:.1f})'>"
         f"<path d='M-50 -150 L50 -150 L58 -10 Q58 6 40 6 L-40 6 Q-58 6 -58 -10 Z' fill='{c}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for ux in (-30, 0, 30):
        g += f"<path d='M{ux-11} 6 Q{ux} -14 {ux+11} 6 Z' fill='#e9dcc0' stroke='{INK}' stroke-width='4'/>"
    g += (f"<path d='M-40 -100 Q0 -92 40 -100' fill='none' stroke='{INK}' stroke-width='4' opacity='0.5'/>"
          f"<path d='M-42 -60 Q0 -52 42 -60' fill='none' stroke='{INK}' stroke-width='4' opacity='0.5'/></g>")
    return g


def tortuga(t, fiesta):
    """Tortuga gigante original (vista de lado, mirando a la derecha)."""
    x = lerp(-260, 345, seg(t, 0, 2.4))
    andando = t < 2.4
    paso = math.sin(t * 9) if andando else 0
    bob = 5 * abs(math.sin(t * 9)) if andando else 3 * math.sin(t * 2.2)
    # cuello: estirado y bajado para comer (2,4-4,7); levanta la cabeza hacia la tarta (4,7+)
    come = seg(t, 2.5, 3.2) * (1 - seg(t, 4.5, 5.1))
    mordisco = 6 * math.sin(t * 16) if 3.2 < t < 4.5 else 0
    alza = seg(t, 5.0, 5.8)
    hx = lerp(390, 420, come) + 25 * alza
    hy = lerp(-250, -95, come) + mordisco - 35 * alza - 20 * fiesta
    rot = lerp(-6, 28, come) - 10 * alza
    parp = 0.12 if (t % 2.9) < 0.13 or abs(t - 6.0) < 0.07 else 1.0
    piel = "#a79a76"; conc = "#6f5c3e"
    g = [f"<g transform='translate({x:.1f},{1720 + bob * 0:.1f})'>"]
    g.append("<ellipse cx='20' cy='8' rx='330' ry='34' fill='#1d3a12' opacity='0.3'/>")
    # patas del lado lejano
    g.append(pata(-130 + 22 * paso, 10 * max(0, -paso), piel, True))
    g.append(pata(170 - 22 * paso, 10 * max(0, paso), piel, True))
    # cuello
    g.append(f"<g transform='translate(0,{-bob:.1f})'>")
    nx0, ny0 = 210, -175
    g.append(f"<path d='M{nx0-30} {ny0-60} Q{(nx0+hx)/2+10:.0f} {min(ny0, hy)-70:.0f} {hx-30:.0f} {hy-40:.0f} "
             f"L{hx-20:.0f} {hy+40:.0f} Q{(nx0+hx)/2:.0f} {max(ny0, hy)+10:.0f} {nx0-20} {ny0+70} Z' fill='{piel}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k in (0.35, 0.55, 0.75):
        px = lerp(nx0, hx - 25, k); py = lerp(ny0, hy, k)
        g.append(f"<path d='M{px-14:.0f} {py-34:.0f} Q{px+6:.0f} {py:.0f} {px-14:.0f} {py+34:.0f}' fill='none' stroke='{INK}' stroke-width='4' opacity='0.45'/>")
    # cabeza
    g.append(f"<g transform='translate({hx:.1f},{hy:.1f}) rotate({rot:.1f})'>")
    g.append(f"<path d='M-55 -40 Q10 -78 72 -30 Q100 -5 88 22 Q70 52 10 50 Q-50 48 -62 10 Z' fill='{piel}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M36 26 Q62 34 86 18' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='80' cy='-6' r='5' fill='{INK}'/>")
    g.append(f"<path d='M-20 -18 Q-6 -34 14 -22' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round' opacity='0.6'/>")
    g.append(f"<ellipse cx='12' cy='-4' rx='26' ry='{26*parp:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
    if parp > 0.5:
        g.append(f"<circle cx='{20 + 3*alza:.1f}' cy='-4' r='14' fill='#2a1a14'/><circle cx='{25 + 3*alza:.1f}' cy='-10' r='5' fill='#fff'/>")
    if fiesta > 0:
        s = rebote(t, REVELACION, 0.5)
        g.append(f"<g transform='translate(0,-44) rotate(-14) scale({s:.3f})'>"
                 f"<path d='M-34 0 L0 -100 L34 0 Z' fill='#ff5a5f' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M-22 -34 L22 -34 M-12 -66 L12 -66' stroke='#ffd23f' stroke-width='10'/>"
                 f"<path d='M-34 0 L0 -100 L34 0 Z' fill='none' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<circle cx='0' cy='-104' r='14' fill='#ffd23f' stroke='{INK}' stroke-width='5'/></g>")
    g.append("</g></g>")
    # caparazón
    g.append(f"<g transform='translate(0,{-bob:.1f})'>")
    concha = "M-285 -120 Q-300 -330 -110 -405 Q0 -440 110 -405 Q300 -330 285 -120 Z"
    g.append(f"<path d='{concha}' fill='{conc}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<clipPath id='cc'><path d='{concha}'/></clipPath><g clip-path='url(#cc)'>")
    # placas (escudos) hexagonales
    for (cx, cy, r) in [(0, -350, 78), (-150, -320, 72), (150, -320, 72), (-75, -210, 74), (75, -210, 74),
                        (-230, -200, 66), (230, -200, 66), (0, -440, 60)]:
        pts = " ".join(f"{cx + r*math.cos(math.radians(a)):.0f},{cy + r*0.8*math.sin(math.radians(a)):.0f}" for a in range(0, 360, 60))
        g.append(f"<polygon points='{pts}' fill='{mix(conc, '#c9b27c', 0.45)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        pts2 = " ".join(f"{cx + r*0.55*math.cos(math.radians(a)):.0f},{cy + r*0.44*math.sin(math.radians(a)):.0f}" for a in range(0, 360, 60))
        g.append(f"<polygon points='{pts2}' fill='none' stroke='{INK}' stroke-width='3' opacity='0.45'/>")
    g.append("<path d='M-200 -380 Q-60 -430 60 -415' fill='none' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.25'/>")
    g.append("</g>")
    # borde inferior del caparazón (escudos marginales)
    g.append(f"<path d='M-292 -128 Q0 -88 292 -128 L286 -98 Q0 -58 -286 -98 Z' fill='{mix(conc, '#c9b27c', 0.3)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    for mx in range(-240, 260, 60):
        g.append(f"<line x1='{mx}' y1='{-112 + abs(mx)*0.0:.0f}' x2='{mx}' y2='{-80:.0f}' stroke='{INK}' stroke-width='4'/>")
    # cola
    g.append(f"<path d='M-285 -110 L-320 -95 L-284 -88 Z' fill='{piel}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append("</g>")
    # patas del lado cercano
    g.append(pata(-175 - 22 * paso, 10 * max(0, paso), piel))
    g.append(pata(130 + 22 * paso, 10 * max(0, -paso), piel))
    g.append("</g>")
    return "".join(g)


def tarta(t, fiesta):
    x = lerp(1300, 875, seg(t, 4.6, 5.4)); y = 1745
    g = [f"<g transform='translate({x:.1f},{y})'>"]
    g.append("<ellipse cx='0' cy='4' rx='150' ry='22' fill='#1d3a12' opacity='0.3'/>")
    g.append(f"<ellipse cx='0' cy='-6' rx='145' ry='24' fill='#eef3f8' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='-115' y='-130' width='230' height='120' rx='14' fill='#f7c6a3' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-115 -80 L115 -80' stroke='#ff8fb1' stroke-width='14'/>")
    g.append(f"<path d='M-115 -130 L115 -130 L115 -112 Q100 -92 86 -112 Q70 -86 54 -112 Q36 -94 20 -112 Q2 -86 -16 -112 Q-34 -94 -50 -112 Q-68 -86 -86 -112 Q-100 -92 -115 -112 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<rect x='-115' y='-130' width='230' height='120' rx='14' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    for i, vx in enumerate(VELAS):
        g.append(f"<rect x='{vx-8}' y='-196' width='16' height='66' rx='5' fill='{['#3ec1d3', '#ffd23f', '#ff5a5f', '#8ac926', '#ff8fd0'][i]}' stroke='{INK}' stroke-width='5'/>")
        enc = seg(t, 5.3 + i * 0.22, 5.45 + i * 0.22)
        if enc > 0:
            f = enc * (1 + 0.15 * math.sin(t * 20 + i) + 0.5 * fiesta)
            g.append(f"<circle cx='{vx}' cy='-214' r='{26*f:.1f}' fill='#ffe9a6' opacity='0.45'/>"
                     f"<path d='M{vx} {-236 - 10*f:.1f} Q{vx+11*f:.1f} -212 {vx} -202 Q{vx-11*f:.1f} -212 {vx} {-236 - 10*f:.1f} Z' fill='#ffb31f' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    fiesta = seg(t, REVELACION, REVELACION + 0.6)
    top = mix("#5ec4f2", "#7fd3f7", fiesta); low = mix("#c4ecff", "#fff1c2", fiesta)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='luz'><stop offset='0' stop-color='#fff6c8' stop-opacity='{0.9*fiesta:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffd36b' stop-opacity='{0.45*fiesta:.3f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol y nubes (fondo tranquilo arriba)
    s.append(f"<circle cx='880' cy='820' r='95' fill='#fff3b0' stroke='#ffcf4a' stroke-width='10'/>")
    for cx, cy, sc, sp in NUBES:
        s.append(nube((cx + t * sp) % 1300 - 150, cy, sc))
    z = 1 + 0.10 * seg(t, REVELACION, REVELACION + 1.1)
    esc = []
    # mar al fondo y colinas de la isla
    esc.append(f"<rect x='0' y='1040' width='{W}' height='120' fill='#2f8fd1' stroke='{INK}' stroke-width='{LW}'/>")
    for i in range(6):
        ox = (i * 200 + t * 30) % 1200 - 60
        esc.append(f"<path d='M{ox:.0f} 1080 q20 -12 40 0' fill='none' stroke='#bfe6ff' stroke-width='5' stroke-linecap='round'/>")
    esc.append(f"<path d='M-20 1120 Q180 960 420 1060 Q560 1000 700 1070 Q900 990 1100 1080 L1100 1260 L-20 1260 Z' fill='#4f9a3a' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # árboles lejanos
    for ax, ay, sc in ((140, 1080, 1.0), (930, 1075, 0.9), (620, 1060, 0.75)):
        esc.append(f"<g transform='translate({ax},{ay}) scale({sc})'><rect x='-12' y='-10' width='24' height='90' fill='#7a4a2a' stroke='{INK}' stroke-width='6'/>"
                   f"<circle cx='0' cy='-40' r='70' fill='#2f7a2e' stroke='{INK}' stroke-width='7'/><circle cx='-45' cy='-5' r='45' fill='#2f7a2e' stroke='{INK}' stroke-width='7'/>"
                   f"<circle cx='48' cy='-8' r='48' fill='#2f7a2e' stroke='{INK}' stroke-width='7'/></g>")
    esc.append(f"<path d='M-20 1230 Q300 1170 620 1215 Q860 1250 1100 1200 L1100 1940 L-20 1940 Z' fill='{mix('#79c24a', '#93d04f', fiesta)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # brillo dorado de la fiesta
    if fiesta > 0:
        esc.append(f"<circle cx='560' cy='1500' r='{lerp(250, 620, fiesta):.0f}' fill='url(#luz)'/>")
        for k in range(14):
            a = math.radians(k * 360 / 14 + t * 12)
            esc.append(f"<path d='M560 1500 L{560 + 700*math.cos(a - 0.08):.0f} {1500 + 700*math.sin(a - 0.08):.0f} L{560 + 700*math.cos(a + 0.08):.0f} {1500 + 700*math.sin(a + 0.08):.0f} Z' fill='#fff3b0' opacity='{0.22*fiesta:.2f}'/>")
    # matas de hierba que se mecen
    for hx, hy, sc, ph in HIERBA:
        if hy < 1250: continue
        b = 6 * math.sin(t * 2.5 + ph)
        esc.append(f"<path d='M{hx-14:.0f} {hy:.0f} q{-4+b:.1f} -30 {-10+b:.1f} -44 M{hx:.0f} {hy:.0f} q{b:.1f} -38 {2+b:.1f} -54 M{hx+14:.0f} {hy:.0f} q{6+b:.1f} -28 {14+b:.1f} -40' "
                   f"fill='none' stroke='#3f8a2a' stroke-width='{6*sc:.1f}' stroke-linecap='round'/>")
    # flor que se come la tortuga
    comida = seg(t, 3.4, 4.3)
    if comida < 1:
        fs = 1 - comida
        esc.append(f"<g transform='translate(750,1720) scale({fs:.3f})'><path d='M0 0 Q-6 -40 4 -80' fill='none' stroke='#2e7d32' stroke-width='9'/>"
                   + "".join(f"<ellipse cx='{4 + 24*math.cos(math.radians(a)):.1f}' cy='{-92 + 24*math.sin(math.radians(a)):.1f}' rx='20' ry='13' "
                             f"transform='rotate({a} {4 + 24*math.cos(math.radians(a)):.1f} {-92 + 24*math.sin(math.radians(a)):.1f})' fill='#ff6f91' stroke='{INK}' stroke-width='5'/>" for a in range(0, 360, 72))
                   + f"<circle cx='4' cy='-92' r='13' fill='#ffd23f' stroke='{INK}' stroke-width='5'/></g>")
    esc.append(tortuga(t, fiesta))
    esc.append(tarta(t, fiesta))
    # mariposa que revolotea
    bx = 160 + 120 * math.sin(t * 0.9); by = 1330 + 40 * math.sin(t * 2.1)
    al = abs(math.sin(t * 14))
    esc.append(f"<g transform='translate({bx:.0f},{by:.0f})'><ellipse cx='-14' cy='0' rx='{18*al+3:.1f}' ry='16' fill='#ffd23f' stroke='{INK}' stroke-width='4'/>"
               f"<ellipse cx='14' cy='0' rx='{18*al+3:.1f}' ry='16' fill='#ffd23f' stroke='{INK}' stroke-width='4'/><rect x='-3' y='-14' width='6' height='28' rx='3' fill='{INK}'/></g>")
    # confeti
    if fiesta > 0:
        dt = t - REVELACION
        for cx, cy, a0, vr, col in CONFETI:
            yy = 1020 + cy + dt * 260
            if yy > 1950: continue
            xx = cx + 30 * math.sin(dt * 3 + a0)
            esc.append(f"<rect x='{xx-9:.0f}' y='{yy-5:.0f}' width='18' height='10' fill='{col}' stroke='{INK}' stroke-width='2' "
                       f"transform='rotate({a0 + vr*dt*300:.0f} {xx:.0f} {yy:.0f})'/>")
    s.append(zoom(545, 1560, z, "".join(esc)))
    s.append("</svg>")
    return "".join(s)
