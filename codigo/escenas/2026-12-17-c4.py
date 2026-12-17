"""La semilla del diente de león vuela con un paracaídas que es casi todo hueco (sus ~100 pelitos ocupan
solo un 10 % del espacio): al pasar el aire entre ellos se forma encima un anillo de aire separado
(«separated vortex ring») que la sostiene y la hace 4 veces más eficaz que un paracaídas macizo
(Cummins et al., Nature 2018, Universidad de Edimburgo; PBS NOVA 2019).

Un prado soleado. Del «reloj» blanco de un diente de león se suelta una semilla con cara (aquenio marrón,
pico fino y penacho de pelitos) que el viento lleva hasta el centro. Flota meciéndose; entre sus pelitos se
ve el cielo. Luego unas corrientes de aire suben entre los pelitos… y en la REVELACION se enciende encima
un anillo de aire azul que gira, la semilla sube de golpe, sonríe y la cámara se acerca.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso, rebote, zoom

DUR = 10.0
REVELACION = 7.3    # se enciende el anillo de aire: golpe musical
MUSICA = 7

rng = np.random.default_rng(1217)
CLOUDS = [(120, 760, 1.2, 10), (700, 640, 0.9, 14), (420, 900, 0.8, 8)]
GRASS = [(x, rng.uniform(60, 120), rng.uniform(0, 6.28)) for x in range(-10, 1100, 26)]
FLORES = [(780, 1770, 1.0), (960, 1700, 0.8), (600, 1850, 0.9), (90, 1820, 0.75), (1020, 1860, 1.1)]
# semillas pequeñas que vuelan al fondo: (x0, y0, velocidad, escala, fase)
MINI = [(rng.uniform(-200, 900), rng.uniform(1050, 1500), rng.uniform(70, 130), rng.uniform(0.18, 0.28),
         rng.uniform(0, 6.28)) for _ in range(9)]
# pelitos del penacho: ángulos desde la vertical (grados)
BRISTLES = [lerp(-84, 84, i / 40) for i in range(41)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(140, 330), rng.uniform(6, 12)) for _ in range(16)]


def nube(x, y, sc, col):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({sc})'>"
            f"<path d='M0 60 Q0 10 50 18 Q70 -30 125 -8 Q165 -40 205 0 Q260 0 255 60 Z' fill='{col}' "
            f"stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def penacho(n_br, largo, brillo, t, grosor=1.0):
    """Penacho (vilano) de pelitos que salen del extremo del pico, abiertos hacia arriba como un plato."""
    g = []
    lw_i = 6 * grosor; lw_w = 4.4 * grosor
    g.append(f"<ellipse cx='0' cy='{-largo*0.55:.1f}' rx='{largo*0.95:.1f}' ry='{largo*0.55:.1f}' fill='#ffffff' opacity='{0.28+0.3*brillo:.2f}'/>")
    for k, a in enumerate(BRISTLES[:n_br]):
        a2 = a + 2.0 * math.sin(t * 3 + k)
        r = math.radians(a2)
        # curva ligera: los pelitos se abren hacia fuera y suben
        L = largo * (0.92 + 0.08 * math.cos(k * 1.7))
        ex, ey = L * math.sin(r), -L * (0.35 + 0.65 * math.cos(r))
        cx, cy = ex * 0.45, ey * 0.75
        d = f"M0 0 Q{cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{lw_i:.1f}' stroke-linecap='round'/>")
        g.append(f"<path d='{d}' fill='none' stroke='{mix('#fbfbf6', '#ffffff', brillo)}' stroke-width='{lw_w:.1f}' stroke-linecap='round'/>")
        # pelusilla en la punta
        g.append(f"<circle cx='{ex:.1f}' cy='{ey:.1f}' r='{5*grosor:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='{2.5*grosor:.1f}'/>")
    g.append(f"<circle cx='0' cy='0' r='{11*grosor:.1f}' fill='#f3ead2' stroke='{INK}' stroke-width='{5*grosor:.1f}'/>")
    return "".join(g)


def semilla(t, x, y, s, rot, cara=True, feliz=0.0, brillo=0.0, grosor=1.0):
    """Semilla de diente de león: penacho arriba, pico fino y aquenio marrón con cara abajo."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({s:.3f})'>"]
    g.append(penacho(41 if grosor == 1.0 else 15, 190, brillo, t, grosor))
    # pico (rostro) largo y fino
    g.append(f"<line x1='0' y1='8' x2='0' y2='150' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>")
    g.append(f"<line x1='0' y1='8' x2='0' y2='150' stroke='#d9c9a0' stroke-width='5' stroke-linecap='round'/>")
    # aquenio (cuerpo) con costillas y espinitas (algo más grande para que se vea la cara)
    g.append("<g transform='translate(0,150) scale(1.35) translate(0,-150)'>")
    body = "M0 140 C34 160 40 215 30 255 C22 285 8 300 0 306 C-8 300 -22 285 -30 255 C-40 215 -34 160 0 140 Z"
    g.append(f"<path d='{body}' fill='#9a6a3c' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for xx in (-16, 0, 16):
        g.append(f"<path d='M{xx*0.4:.1f} 158 Q{xx:.1f} 225 {xx*0.5:.1f} 292' fill='none' stroke='#7a4f2a' stroke-width='4'/>")
    for yy in (162, 176):
        g.append(f"<path d='M-14 {yy} l-7 -7 M14 {yy} l7 -7' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    if cara:
        blink = 0.12 if (t % 2.9) < 0.12 or abs(t - 6.1) < 0.06 else 1.0
        look = 4 * math.sin(t * 1.3)
        for ex in (-14, 14):
            g.append(f"<ellipse cx='{ex}' cy='212' rx='12' ry='{15*blink:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='4'/>")
            if blink > 0.5:
                g.append(f"<circle cx='{ex + look*0.6:.1f}' cy='{214 - 2*feliz:.1f}' r='7' fill='{INK}'/>"
                         f"<circle cx='{ex + look*0.6 - 2.5:.1f}' cy='{210 - 2*feliz:.1f}' r='2.6' fill='#ffffff'/>")
        g.append(f"<ellipse cx='-24' cy='236' rx='7' ry='4' fill='#ff9a8a' opacity='0.75'/>"
                 f"<ellipse cx='24' cy='236' rx='7' ry='4' fill='#ff9a8a' opacity='0.75'/>")
        sm = lerp(4, 12, feliz)
        g.append(f"<path d='M-9 240 Q0 {240+sm:.1f} 9 240' fill='{'#c94a4a' if feliz > 0.5 else 'none'}' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    g.append("</g></g>")
    return "".join(g)


def reloj(t, sueltas):
    """Cabeza de semillas (reloj) del diente de león sobre su tallo."""
    hx, hy = 210 + 6 * math.sin(t * 1.6), 1360
    g = [f"<path d='M230 1930 Q250 1640 {hx:.0f} {hy+20}' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/>",
         f"<path d='M230 1930 Q250 1640 {hx:.0f} {hy+20}' fill='none' stroke='#79b84a' stroke-width='14' stroke-linecap='round'/>"]
    # hojas dentadas en la base
    for sx in (-1, 1):
        g.append(f"<path d='M230 1900 Q{230+sx*90} 1830 {230+sx*170} 1790 Q{230+sx*140} 1830 {230+sx*150} 1850 "
                 f"Q{230+sx*100} 1860 {230+sx*110} 1880 Q{230+sx*60} 1890 230 1910 Z' fill='#5fa83a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='132' fill='#ffffff' opacity='0.35'/>")
    for k in range(28):
        a = k * 360 / 28 + 4 * math.sin(t * 2 + k)
        if k in (3, 4, 5) and sueltas > 0:   # huecos de las semillas que ya se fueron
            continue
        r = math.radians(a)
        ex, ey = hx + 118 * math.sin(r), hy - 118 * math.cos(r)
        g.append(f"<line x1='{hx:.0f}' y1='{hy:.0f}' x2='{ex:.1f}' y2='{ey:.1f}' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<line x1='{hx:.0f}' y1='{hy:.0f}' x2='{ex:.1f}' y2='{ey:.1f}' stroke='#ffffff' stroke-width='3'/>")
        g.append(f"<circle cx='{ex:.1f}' cy='{ey:.1f}' r='16' fill='#ffffff' stroke='{INK}' stroke-width='4'/>")
    g.append(f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='40' fill='#c9a86a' stroke='{INK}' stroke-width='6'/>")
    for k in range(10):
        r = math.radians(k * 36)
        g.append(f"<circle cx='{hx + 22*math.sin(r):.1f}' cy='{hy + 22*math.cos(r):.1f}' r='5' fill='#8a6234'/>")
    return "".join(g)


def anillo(t, cx, cy, k, glow):
    """Anillo de aire (vórtice) visto de lado: elipse azul con remolinos que giran en sus extremos."""
    if k <= 0.01:
        return ""
    g = [f"<g opacity='{clamp(k):.2f}'>"]
    rx, ry = 200, 58
    g.append(f"<ellipse cx='{cx:.1f}' cy='{cy:.1f}' rx='{rx+60*glow:.0f}' ry='{ry+40*glow:.0f}' fill='url(#halo)'/>")
    g.append(f"<ellipse cx='{cx:.1f}' cy='{cy:.1f}' rx='{rx}' ry='{ry}' fill='none' stroke='{INK}' stroke-width='30'/>")
    g.append(f"<ellipse cx='{cx:.1f}' cy='{cy:.1f}' rx='{rx}' ry='{ry}' fill='none' stroke='{mix('#29a8f0', '#5fd0ff', glow)}' stroke-width='20'/>")
    off = -t * 260
    g.append(f"<ellipse cx='{cx:.1f}' cy='{cy:.1f}' rx='{rx}' ry='{ry}' fill='none' stroke='#ffffff' stroke-width='7' "
             f"stroke-dasharray='40 50' stroke-dashoffset='{off:.0f}' stroke-linecap='round'/>")
    # remolinos laterales (sección del anillo): giran hacia dentro por arriba
    for sx in (-1, 1):
        ox = cx + sx * rx
        rot = sx * t * 300
        g.append(f"<g transform='translate({ox:.1f},{cy:.1f}) rotate({rot:.1f})'>"
                 f"<path d='M0 -44 A44 44 0 1 1 -38 22' fill='none' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<path d='M0 -44 A44 44 0 1 1 -38 22' fill='none' stroke='#5fd0ff' stroke-width='8' stroke-linecap='round'/>"
                 f"<path d='M-38 22 l-4 -24 l22 10 Z' fill='#5fd0ff' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")
    g.append("</g>")
    return "".join(g)


def corrientes(t, cx, cy, k):
    """Hilos de aire que suben entre los pelitos y se curvan hacia el anillo."""
    if k <= 0.01:
        return ""
    g = []
    for i in range(6):
        xo = lerp(-170, 170, i / 5)
        ph = (t * 1.3 + i * 0.37) % 1.0
        y0 = cy + 420 - ph * 260
        d = (f"M{cx + xo*0.7:.1f} {y0:.1f} Q{cx + xo*0.9:.1f} {y0-140:.1f} {cx + xo:.1f} {y0-260:.1f}")
        g.append(f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='7' stroke-linecap='round' "
                 f"stroke-dasharray='30 34' opacity='{0.75*k*(1-abs(ph-0.5)*1.4):.2f}'/>")
    return "".join(g)


def frame(t):
    rev = seg(t, 7.2, 7.9)                          # revelación (termina antes de 8,2 s)
    # cielo: azul de mañana que se aclara y dora en la revelación
    top = mix("#5fb6ee", "#7fd0ff", rev); low = mix("#cdeeff", "#fff4cf", rev)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'><defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         "<radialGradient id='halo'><stop offset='0' stop-color='#ffffff' stop-opacity='0.7'/><stop offset='0.6' stop-color='#9fe2ff' stop-opacity='0.35'/>"
         "<stop offset='1' stop-color='#9fe2ff' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='sun'><stop offset='0' stop-color='#fff6c9' stop-opacity='{0.8+0.2*rev:.2f}'/><stop offset='1' stop-color='#ffe38a' stop-opacity='0'/></radialGradient>",
         "</defs>", "<rect width='1080' height='1920' fill='url(#sky)'/>"]
    # Sol en la esquina y nubes lentas
    s.append(f"<circle cx='1010' cy='170' r='{230 + 40*rev:.0f}' fill='url(#sun)'/>")
    s.append(f"<circle cx='1010' cy='170' r='95' fill='#ffe066' stroke='{INK}' stroke-width='{LW}'/>")
    for cx, cy, sc, sp in CLOUDS:
        x = (cx + t * sp) % 1400 - 250
        s.append(nube(x, cy, sc, mix("#ffffff", "#fffaf0", rev)))

    # posición del protagonista (centro del penacho)
    k_in = seg(t, 0, 2.8)
    px = lerp(250, 600, k_in) + 18 * math.sin(t * 1.4) * seg(t, 2.4, 3.2)
    py = lerp(1290, 1400, k_in) + 14 * math.sin(t * 2.1) - 70 * ease(clamp((t - 7.2) / 0.6)) - 12 * math.sin(t * 3) * rev
    sc = lerp(0.42, 1.05, k_in)
    rot = lerp(-16, 0, k_in) + 5 * math.sin(t * 1.7)
    z = 1 + 0.17 * rev
    zx, zy = 600, 1250

    world = []
    # colinas
    world.append(f"<path d='M0 1420 Q260 1330 560 1400 T1080 1380 L1080 1920 L0 1920 Z' fill='{mix('#9fd66a', '#b4e27a', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    world.append(f"<path d='M0 1610 Q300 1530 640 1600 T1080 1570 L1080 1920 L0 1920 Z' fill='{mix('#6fbf45', '#82cc52', rev)}' stroke='{INK}' stroke-width='{LW}'/>")
    # dientes de león amarillos (flores) en la hierba
    for fx, fy, fs in FLORES:
        sway = 4 * math.sin(t * 2 + fx)
        f = [f"<g transform='translate({fx},{fy}) rotate({sway:.1f}) scale({fs})'>",
             f"<path d='M0 0 L0 120' stroke='{INK}' stroke-width='14'/><path d='M0 0 L0 120' stroke='#79b84a' stroke-width='7'/>"]
        for k in range(14):
            a = k * 360 / 14
            f.append(f"<ellipse cx='0' cy='-30' rx='10' ry='30' fill='#ffd21f' stroke='{INK}' stroke-width='4' transform='rotate({a})'/>")
        f.append(f"<circle r='20' fill='#ffb000' stroke='{INK}' stroke-width='5'/></g>")
        world.append("".join(f))
    # semillitas que vuelan al fondo
    for x0, y0, sp, ms, ph in MINI:
        x = (x0 + t * sp) % 1300 - 100
        y = y0 - t * 18 + 20 * math.sin(t * 1.5 + ph)
        world.append(semilla(t, x, y, ms, 8 * math.sin(t + ph), cara=False, grosor=2.4))
    world.append(reloj(t, 1))
    # líneas de viento
    for i in range(4):
        ph = (t * 0.55 + i * 0.27) % 1.0
        x = -300 + ph * 1600
        y = 1160 + i * 120
        world.append(f"<path d='M{x:.0f} {y} q60 -26 120 0 t120 0' fill='none' stroke='#ffffff' stroke-width='8' "
                     f"stroke-linecap='round' opacity='{0.7*math.sin(math.pi*ph):.2f}'/>")
    # hierba delante (se mece)
    for gx, gh, ph in GRASS:
        b = 10 * math.sin(t * 2.2 + ph)
        world.append(f"<path d='M{gx} 1925 Q{gx+4+b/2:.1f} {1925-gh/2:.1f} {gx+8+b:.1f} {1925-gh:.1f} Q{gx+14} {1925-gh/2:.1f} {gx+20} 1925 Z' "
                     f"fill='#4f9e32' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")

    # corrientes de aire y anillo (sobre el penacho)
    world.append(corrientes(t, px, py, seg(t, 4.9, 5.8) * (1 - 0.5 * rev)))
    pre = 0.35 * seg(t, 5.6, 7.2)                   # el anillo empieza a insinuarse
    world.append(anillo(t, px, py - 215 * sc, max(pre, rev), rev))
    # brillo detrás de la semilla y chispas en la revelación
    if rev > 0:
        world.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{lerp(80, 330, rev):.0f}' fill='url(#halo)'/>")
        for a, d, r in SPARK:
            dd = d * (0.6 + 0.4 * rev) + 10 * math.sin(t * 4 + a)
            op = rev * (0.5 + 0.5 * math.sin(t * 7 + a * 3))
            xx, yy = px + dd * math.cos(a), py - 60 + dd * math.sin(a) * 0.8
            world.append(f"<path d='M{xx:.1f} {yy-r:.1f} L{xx+r*0.3:.1f} {yy-r*0.3:.1f} L{xx+r:.1f} {yy:.1f} L{xx+r*0.3:.1f} {yy+r*0.3:.1f} "
                         f"L{xx:.1f} {yy+r:.1f} L{xx-r*0.3:.1f} {yy+r*0.3:.1f} L{xx-r:.1f} {yy:.1f} L{xx-r*0.3:.1f} {yy-r*0.3:.1f} Z' "
                         f"fill='#ffffff' opacity='{clamp(op):.2f}'/>")
    world.append(semilla(t, px, py, sc, rot, cara=True, feliz=rev, brillo=rev))
    s.append(zoom(zx, zy, z, "".join(world)))
    s.append("</svg>")
    return "".join(s)
