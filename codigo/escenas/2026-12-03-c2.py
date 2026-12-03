"""2026-12-03-c2 · La piña que solo se abre con fuego (pino contorta, Yellowstone).

Una piña de pino contorta con cara cuelga de una rama, sellada con resina. Pasan días y noches
(años) y sigue cerrada. Llega un incendio al bosque, se pone nerviosa y en la REVELACION el calor
derrite la resina: las escamas se abren de golpe y salen volando las semillas con alas.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.45   # la piña se abre y salen las semillas
MUSICA = 4

rng = np.random.default_rng(31)
STARS = [(rng.uniform(0, W), rng.uniform(80, 980), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(60)]
EMBERS = [(rng.uniform(40, 1040), rng.uniform(0, 1), rng.uniform(4, 9), rng.uniform(60, 140), rng.uniform(0, 6.28)) for _ in range(34)]
SEEDS = [(rng.uniform(-110, 110), rng.uniform(1230, 1540), rng.uniform(-1, 1), rng.uniform(0, 6.28), rng.uniform(0.75, 1.15)) for _ in range(14)]
FLAMES = [(60, 1.0), (190, 1.25), (330, 0.95), (470, 1.15), (610, 1.3), (760, 1.0), (900, 1.2), (1030, 0.95)]
CX, TOP, TIP = 545, 1180, 1610   # eje de la piña
ESC = 1.3                         # la piña se dibuja un 30 % más grande (desde el pedúnculo)


def hw(y):
    """Media anchura de la piña a la altura y (huevo con punta abajo)."""
    u = clamp((y - TOP) / (TIP - TOP))
    return 150 * math.sin(math.pi * (0.10 + 0.86 * u)) ** 0.75 * (1.05 - 0.25 * u)


def pino_fondo(x, base, alto, col, k_borde=6):
    """Abeto/pino en silueta: tres pisos triangulares y tronco."""
    a = alto; w = alto * 0.42
    p = [f"<rect x='{x - 10}' y='{base - 40}' width='20' height='42' fill='#5a3a22' stroke='{INK}' stroke-width='{k_borde}'/>"]
    for i, (yy, ww) in enumerate(((0.0, 1.0), (0.3, 0.8), (0.58, 0.58))):
        b = base - 30 - a * yy; tp = b - a * 0.46
        p.append(f"<path d='M{x - w * ww:.0f} {b:.0f} L{x} {tp:.0f} L{x + w * ww:.0f} {b:.0f} Z' fill='{col}' "
                 f"stroke='{INK}' stroke-width='{k_borde}' stroke-linejoin='round'/>")
    return "".join(p)


def llama(x, base, esc, t, ph, crece):
    """Llama de dibujos: tres capas (rojo, naranja, amarillo) que bailan."""
    if crece <= 0.01: return ""
    h = 230 * esc * crece * (1 + 0.13 * math.sin(t * 11 + ph) + 0.07 * math.sin(t * 17 + ph * 2))
    w = 70 * esc * (0.6 + 0.4 * crece)
    sway = 22 * math.sin(t * 6 + ph)
    out = []
    for col, f, sw in (("#e8392b", 1.0, LW - 2), ("#ff8c1a", 0.7, 0), ("#ffd93b", 0.42, 0)):
        hh = h * f; ww = w * f
        st = f"stroke='{INK}' stroke-width='{sw}'" if sw else ""
        out.append(f"<path d='M{x - ww:.1f} {base:.1f} C{x - ww * 1.1:.1f} {base - hh * 0.45:.1f} {x - ww * 0.3 + sway * 0.4:.1f} {base - hh * 0.6:.1f} "
                   f"{x + sway:.1f} {base - hh:.1f} C{x + ww * 0.4 + sway * 0.3:.1f} {base - hh * 0.55:.1f} {x + ww * 1.1:.1f} {base - hh * 0.4:.1f} "
                   f"{x + ww:.1f} {base:.1f} Z' fill='{col}' {st} stroke-linejoin='round'/>")
    return "".join(out)


def escama(x, y, w, h, ang, col, sombra):
    """Escama de piña colgada por arriba, punta hacia abajo, con su pincho (umbo)."""
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f})'>"
            f"<path d='M{-w/2:.1f} 0 Q{-w/2:.1f} {h*0.75:.1f} 0 {h:.1f} Q{w/2:.1f} {h*0.75:.1f} {w/2:.1f} 0 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M{-w*0.32:.1f} {h*0.18:.1f} Q0 {h*0.32:.1f} {w*0.32:.1f} {h*0.18:.1f}' fill='none' stroke='{sombra}' stroke-width='5' stroke-linecap='round'/>"
            f"<path d='M0 {h*0.52:.1f} L{w*0.13:.1f} {h*0.64:.1f} L0 {h*0.78:.1f} L{-w*0.13:.1f} {h*0.64:.1f} Z' fill='{sombra}' stroke='{INK}' stroke-width='3'/>"
            "</g>")


def semilla(x, y, ang, s):
    """Semilla de pino con su ala."""
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.2f})'>"
            f"<path d='M0 0 C18 -10 60 -14 78 -2 C70 10 30 14 0 0 Z' fill='#f3dcae' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<line x1='8' y1='-1' x2='70' y2='-3' stroke='#c9a46a' stroke-width='3'/>"
            f"<ellipse cx='0' cy='0' rx='15' ry='10' fill='#5a3a22' stroke='{INK}' stroke-width='5'/></g>")


def pina(t):
    k = seg(t, REVELACION - 0.05, REVELACION + 0.55)     # apertura
    pop = math.sin(math.pi * clamp((t - REVELACION) / 0.5)) if t > REVELACION else 0
    nerv = seg(t, 5.2, 6.0) * (1 - k)                     # tiembla con el calor
    sway = 3.2 * math.sin(t * 1.9) + nerv * 2.2 * math.sin(t * 38)
    sway += 24 * math.exp(-t * 1.6) * math.cos(t * 4.2)   # entra columpiándose
    g = [f"<g transform='rotate({sway:.2f},{CX},{TOP - 50}) translate({CX},{TOP - 50}) scale({ESC}) translate({-CX},{-(TOP - 50)}) "
         f"translate({CX},{(TOP + TIP) / 2:.0f}) scale({1 + 0.06 * pop:.3f}) translate({-CX},{-(TOP + TIP) / 2:.0f})'>"]
    # pedúnculo
    g.append(f"<path d='M{CX - 14} {TOP - 50} L{CX + 14} {TOP - 50} L{CX + 18} {TOP + 20} L{CX - 18} {TOP + 20} Z' fill='#7a4e2a' stroke='{INK}' stroke-width='{LW - 2}' stroke-linejoin='round'/>")
    # núcleo oscuro (se ve al abrirse)
    core = 0.55 + 0.45 * k
    g.append(f"<ellipse cx='{CX}' cy='{(TOP + TIP) / 2 + 10:.0f}' rx='{70 * core:.0f}' ry='{205:.0f}' fill='#3e2414' stroke='{INK}' stroke-width='{LW}'/>")
    # semillas asomando dentro
    if k > 0.05:
        for sx, sy, _, ph, s in SEEDS[:7]:
            g.append(f"<ellipse cx='{CX + sx * 0.5:.0f}' cy='{sy:.0f}' rx='12' ry='8' fill='#7a5230' opacity='{k:.2f}'/>")
    # escamas: de abajo arriba (las de arriba tapan a las de abajo)
    filas = []
    for i in range(11):
        y = TOP + 8 + i * 39
        filas.append((i, y))
    for i, y in reversed(filas):
        h = hw(y + 20)
        n = max(2, int(round(2 * h / 58)))
        off = 0.5 if i % 2 else 0.0
        u = (y - TOP) / (TIP - TOP)
        col = mix("#b9773d", "#8a5128", u)
        col = mix(col, "#e08a3a", 0.35 * seg(t, 5.6, 7.4) * (1 - k * 0.4))
        sombra = mix("#6e3d1c", "#4e2a14", u)
        for j in range(n + 1):
            fx = -1 + 2 * (j + off) / (n + 0.0)
            if abs(fx) > 1.02: continue
            x = fx * h * 0.92
            sw = 72 * (0.55 + 0.45 * math.cos(fx * 1.2)) * (0.75 + 0.25 * math.sin(math.pi * clamp(u * 1.1)))
            sh = 66 * (0.8 + 0.2 * math.sin(math.pi * clamp(u)))
            sgn = 1 if x >= 0 else -1
            ang = -sgn * k * (18 + 34 * abs(fx)) + (0 if abs(fx) > 0.15 else 0)
            dx = k * x * 0.32
            dy = k * (10 + 14 * u)
            g.append(escama(CX + x + dx, y + dy, sw * (1 + 0.1 * k), sh * (1 + 0.15 * k), ang, col, sombra))
    # gotas de resina (brillan; con el fuego se derriten y caen)
    for rx, ry, ph in ((-95, 1265, 0.0), (88, 1300, 1.7), (-60, 1470, 3.1), (70, 1500, 4.4), (-10, 1550, 2.2)):
        melt = seg(t, 6.0 + ph * 0.12, REVELACION + 0.5)
        fall = seg(t, REVELACION - 0.2 + ph * 0.05, REVELACION + 1.3)
        yy = ry + 40 * melt + 420 * fall ** 1.6
        a = 1 - seg(t, REVELACION + 0.8, REVELACION + 1.4)
        if a <= 0.02: continue
        st = 1 + 0.9 * melt
        sh = 0.5 + 0.5 * math.sin(t * 5 + ph)
        g.append(f"<g transform='translate({CX + rx:.1f},{yy:.1f}) scale(1,{st:.2f})' opacity='{a:.2f}'>"
                 f"<path d='M0 -18 C10 -4 14 4 14 10 A14 14 0 0 1 -14 10 C-14 4 -10 -4 0 -18 Z' fill='{mix('#ffb627', '#ff7b1a', melt)}' stroke='{INK}' stroke-width='4'/>"
                 f"<circle cx='-5' cy='6' r='{3 + 2 * sh:.1f}' fill='#fff6c9'/></g>")
    # cara
    fy = 1330
    blink = 0.12 if (((t + 1.0) % 2.7) < 0.12 or (5.5 < t < 5.62)) else 1.0
    wide = 1 + 0.25 * seg(t, 5.0, 5.4) + 0.2 * pop
    look = 10 * seg(t, 5.0, 5.6) * (1 - k)
    for ex in (-48, 48):
        g.append(f"<ellipse cx='{CX + ex}' cy='{fy}' rx='{31 * wide:.1f}' ry='{37 * wide * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='7'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{CX + ex + 3:.1f}' cy='{fy + 6 + look:.1f}' r='{16 - 3 * seg(t, 5.0, 5.4) * (1 - k):.1f}' fill='{INK}'/>"
                     f"<circle cx='{CX + ex - 3:.1f}' cy='{fy - 3 + look:.1f}' r='6' fill='#fff'/>")
    # cejas
    worry = seg(t, 5.0, 5.5) * (1 - k)
    for ex, s in ((-48, -1), (48, 1)):
        y1 = fy - 52 * wide - 4
        g.append(f"<line x1='{CX + ex * 0.55:.0f}' y1='{y1 - 10 * worry + 6 * (1 - worry):.0f}' x2='{CX + ex * 1.45:.0f}' y2='{y1 + 6 * worry:.0f}' "
                 f"stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # mejillas
    for ex in (-80, 80):
        g.append(f"<ellipse cx='{CX + ex}' cy='{fy + 48}' rx='20' ry='12' fill='#ff7a7a' opacity='{0.55 + 0.3 * seg(t, 5.5, 7.4):.2f}'/>")
    my = fy + 66
    if k > 0.3:   # boca abierta feliz
        g.append(f"<path d='M{CX - 34} {my - 6} Q{CX} {my - 2} {CX + 34} {my - 6} Q{CX + 30} {my + 40} {CX} {my + 42} Q{CX - 30} {my + 40} {CX - 34} {my - 6} Z' fill='#7a1f2b' stroke='{INK}' stroke-width='6'/>"
                 f"<ellipse cx='{CX}' cy='{my + 26}' rx='15' ry='9' fill='#ff7a8a'/>")
    elif worry > 0.3:   # boca ondulada nerviosa
        wv = 5 * math.sin(t * 20)
        g.append(f"<path d='M{CX - 30} {my + 8} Q{CX - 15} {my - 4 + wv:.1f} {CX} {my + 8} Q{CX + 15} {my + 20 - wv:.1f} {CX + 30} {my + 8}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:   # boca cerrada apretada, satisfecha
        g.append(f"<path d='M{CX - 26} {my} Q{CX} {my + 16} {CX + 26} {my}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # gotas de sudor
    sud = seg(t, 5.5, 6.0) * (1 - k)
    if sud > 0.02:
        for sx, ph in ((-118, 0.0), (112, 0.5)):
            yy = fy - 40 + 60 * ((t * 1.4 + ph) % 1)
            g.append(f"<path d='M{CX + sx} {yy - 16:.1f} C{CX + sx + 9} {yy - 2:.1f} {CX + sx + 11} {yy + 4:.1f} {CX + sx} {yy + 10:.1f} C{CX + sx - 11} {yy + 4:.1f} {CX + sx - 9} {yy - 2:.1f} {CX + sx} {yy - 16:.1f} Z' "
                     f"fill='#bfe8ff' stroke='{INK}' stroke-width='4' opacity='{sud:.2f}'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    noche = 0.5 - 0.5 * math.cos(2 * math.pi * (t - 2.5) / 1.25) if 2.5 < t < 5.0 else 0.0
    fuego = seg(t, 5.0, 6.6)
    rev = seg(t, REVELACION, REVELACION + 0.4)
    top = mix(mix("#6cc3f2", "#16204a", noche), "#ff7a3a", 0.85 * fuego)
    mid = mix(mix("#a9e0fb", "#2b3770", noche), "#ffae4a", 0.85 * fuego)
    low = mix(mix("#dff5ff", "#3e4c86", noche), "#ffd77a", 0.85 * fuego)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'><defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='calor'><stop offset='0' stop-color='#fff3b0' stop-opacity='{0.9 * rev:.2f}'/><stop offset='0.45' stop-color='#ffb347' stop-opacity='{0.55 * rev:.2f}'/><stop offset='1' stop-color='#ff7a3a' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='sol'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.8'/><stop offset='1' stop-color='#ffe08a' stop-opacity='0'/></radialGradient>",
         "</defs>", f"<rect width='1080' height='1920' fill='url(#sky)'/>"]
    z = 1 + 0.15 * seg(t, REVELACION, REVELACION + 0.9)
    c = []
    # estrellas y luna de noche
    for sx, sy, sr, ph in STARS:
        a = noche * (0.6 + 0.4 * math.sin(t * 4 + ph))
        if a > 0.03: c.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    # sol (de día) / luna (de noche)
    dia = (1 - noche) * (1 - fuego)
    c.append(f"<circle cx='915' cy='230' r='170' fill='url(#sol)' opacity='{dia:.2f}'/>")
    c.append(f"<circle cx='915' cy='230' r='66' fill='#ffe066' stroke='{INK}' stroke-width='{LW - 2}' opacity='{dia:.2f}'/>")
    if noche > 0.05:
        c.append(f"<g opacity='{noche:.2f}'><circle cx='915' cy='230' r='58' fill='#fdf3c8' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='893' cy='215' r='10' fill='#e6d9a3'/><circle cx='935' cy='252' r='14' fill='#e6d9a3'/></g>")
    # nubes tranquilas
    for i, (cx, cy, sc) in enumerate(((180, 860, 1.25), (760, 940, 1.0), (520, 700, 0.8))):
        dx = (t * (12 + 6 * i)) % 1500 - 250
        col = mix(mix("#ffffff", "#5b6aa0", noche), "#9a6a5a", fuego)
        c.append(f"<g transform='translate({cx + dx - 500:.0f},{cy}) scale({sc})' opacity='0.92'>"
                 f"<path d='M0 50 Q10 0 70 12 Q100 -40 170 -2 Q240 -20 260 50 Z' fill='{col}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    # humo del incendio (sube por los lados)
    for i in range(7):
        ph = i * 0.9
        prog = ((t - 5.0) * 0.35 + i / 7) % 1
        a = fuego * (1 - prog) * 0.75
        if a < 0.03: continue
        x = 90 + i * 150 + 40 * math.sin(t + ph)
        y = 1650 - prog * 760
        r = 60 + prog * 90
        c.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='#7d6a66' opacity='{a * 0.6:.2f}'/>")
    # bosque del fondo
    ver1 = mix(mix("#3f9a5a", "#1f3b4a", noche), "#7a4a2a", 0.5 * fuego)
    ver2 = mix(mix("#2f7f48", "#1a3040", noche), "#5e3a22", 0.5 * fuego)
    c.append(f"<path d='M0 1250 Q270 1190 540 1240 T1080 1220 L1080 1920 L0 1920 Z' fill='{mix(mix('#8fcf6a', '#2c4a52', noche), '#a0643a', 0.5 * fuego)}' stroke='{INK}' stroke-width='{LW}'/>")
    for x, b, a in ((150, 1300, 300), (330, 1270, 250), (790, 1280, 280), (960, 1300, 320), (640, 1260, 220)):
        c.append(pino_fondo(x, b, a, ver1))
    for x, b, a in ((60, 1480, 380), (1010, 1470, 400), (840, 1500, 300), (250, 1520, 280)):
        c.append(pino_fondo(x, b, a, ver2, 7))
    # suelo
    c.append(f"<path d='M0 1700 Q300 1660 560 1690 T1080 1680 L1080 1920 L0 1920 Z' fill='{mix(mix('#6fb34a', '#25443c', noche), '#6b4a2e', 0.6 * fuego)}' stroke='{INK}' stroke-width='{LW}'/>")
    for gx in range(30, 1080, 70):
        c.append(f"<path d='M{gx} 1745 l10 -26 l8 24 l10 -20 l6 22' fill='none' stroke='{mix('#3f7f2a', '#4a3020', fuego)}' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>")
    # tronco y rama
    c.append(f"<path d='M-20 920 L95 920 L110 1920 L-20 1920 Z' fill='#7a4e2a' stroke='{INK}' stroke-width='{LW}'/>")
    for by in (1010, 1200, 1420, 1640):
        c.append(f"<path d='M20 {by} q30 30 10 70' fill='none' stroke='#5a361c' stroke-width='6' stroke-linecap='round'/>")
    c.append(f"<path d='M90 1105 Q330 1120 640 1135 L640 1158 Q330 1150 92 1150 Z' fill='#8a5a30' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # agujas en la rama (manojos)
    for nx, ny, sc in ((200, 1110, 1.0), (330, 1118, 1.1), (450, 1124, 0.95), (620, 1133, 1.15), (720, 1120, 0.9)):
        bend = 4 * math.sin(t * 2 + nx)
        nd = "".join(f"<line x1='0' y1='0' x2='{70 * math.cos(math.radians(a + bend)):.1f}' y2='{-70 * math.sin(math.radians(a + bend)):.1f}' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>"
                     f"<line x1='0' y1='0' x2='{70 * math.cos(math.radians(a + bend)):.1f}' y2='{-70 * math.sin(math.radians(a + bend)):.1f}' stroke='{mix('#3fae5a', '#2f6a3a', noche)}' stroke-width='5' stroke-linecap='round'/>"
                     for a in (25, 50, 75, 100, 125, 150))
        c.append(f"<g transform='translate({nx},{ny}) scale({sc})'>{nd}</g>")
    # halo de calor tras la piña
    c.append(f"<circle cx='{CX}' cy='1460' r='{lerp(240, 560, rev):.0f}' fill='url(#calor)'/>")
    c.append(pina(t))
    # llamas en el suelo
    cre = seg(t, 5.0, 6.6)
    for i, (fx, esc) in enumerate(FLAMES):
        c.append(llama(fx, 1925, esc * (1.0 + 0.15 * rev), t, i * 1.3, seg(t, 5.0 + 0.12 * i, 6.4 + 0.1 * i)))
    # chispas que suben
    for ex, ph, er, sp, fa in EMBERS:
        if cre < 0.05: break
        prog = (ph + (t - 5.0) * sp / 700) % 1
        y = 1900 - prog * 820
        x = ex + 30 * math.sin(t * 3 + fa)
        a = cre * (1 - prog)
        c.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{er:.1f}' fill='{mix('#fff07a', '#ff6a1a', prog)}' opacity='{a:.2f}'/>")
    # semillas que salen volando al abrirse
    if t > REVELACION:
        for sx, sy, d, ph, sc in SEEDS:
            p = clamp((t - REVELACION - 0.05) / 2.4)
            if p <= 0: continue
            side = 1 if sx >= 0 else -1
            x = CX + sx * ESC + side * (90 + 200 * abs(d)) * (1 - (1 - p) ** 2) + 25 * math.sin(t * 5 + ph)
            y = TOP - 50 + (sy - TOP + 50) * ESC - (170 + 110 * abs(math.sin(ph))) * (1 - (1 - p) ** 2) + 60 * p * p
            ang = (t - REVELACION) * 420 * side + ph * 57
            c.append(semilla(x, y, ang, sc * 1.4))
    # destello de la revelación
    fl = math.exp(-((t - REVELACION) / 0.12) ** 2) if t > REVELACION - 0.3 else 0
    if fl > 0.02:
        c.append(f"<rect width='1080' height='1920' fill='#fff6d0' opacity='{0.55 * fl:.2f}'/>")
    s.append(zoom(CX, 1450, z, "".join(c)))
    s.append("</svg>")
    return "".join(s)
