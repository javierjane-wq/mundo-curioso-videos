"""2026-12-20-c1 · El código de barras nació en la arena de una playa.

Norman Joseph Woodland, pensando en los puntos y rayas del código Morse, hundió los dedos en la arena
de Miami Beach y tiró de ellos hacia sí: los puntos y rayas se alargaron en líneas finas y gruesas.
Así nació la idea del código de barras (patente con Bernard Silver, concedida en 1952).

Escena: playa soleada; una mano (con manga azul) dibuja en la arena una fila de puntos y rayas,
un cangrejo la mira; la mano tira hacia abajo y las marcas se alargan en barras finas y gruesas;
REVELACION: la arena se vuelve una etiqueta blanca, las barras oscuras y un láser rojo las escanea.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 7.25   # etiqueta blanca + láser: golpe musical
MUSICA = 4

rng = np.random.default_rng(20)
GRANOS = [(rng.uniform(0, W), rng.uniform(1190, 1920), rng.uniform(2, 5)) for _ in range(140)]
CHISPAS = [(rng.uniform(150, 930), rng.uniform(1180, 1720), rng.uniform(0, 6.28), rng.uniform(8, 16)) for _ in range(22)]

# fila de puntos y rayas (Morse): d = punto, D = raya
PATRON = "dDddDdDDddDd"
PUNTO, RAYA, HUECO = 26, 66, 28
ANCHO = sum(PUNTO if c == "d" else RAYA for c in PATRON) + HUECO * (len(PATRON) - 1)
X0 = (W - ANCHO) / 2
FILA_Y = 1250
MARCAS = []
_x = X0
for _c in PATRON:
    _w = PUNTO if _c == "d" else RAYA
    MARCAS.append((_x, _w, _c == "D"))
    _x += _w + HUECO
SLOT0, SLOT = 0.6, 0.36
LARGO = 340   # cuánto se alargan las barras


def slot(i):
    return SLOT0 + i * SLOT


def punta_morse(t):
    """Posición de la punta del índice mientras dibuja la fila (0-5 s)."""
    if t < SLOT0:
        k = seg(t, 0, SLOT0)
        x0, w0, _ = MARCAS[0]
        return lerp(760, x0 + 6, k), lerp(1560, FILA_Y - 40, k)
    i = min(len(MARCAS) - 1, int((t - SLOT0) / SLOT))
    s = t - slot(i)
    x, w, raya = MARCAS[i]
    px, _, _ = MARCAS[i - 1] if i > 0 else (x, 0, False)
    pw = MARCAS[i - 1][1] if i > 0 else 0
    if s < 0.12:                               # va de la marca anterior a esta, levantado
        k = ease(s / 0.12)
        sx = (px + pw - 8) if i > 0 else x + 6
        return lerp(sx, x + 8, k), FILA_Y - 40 * math.sin(math.pi * k) - (40 if i == 0 else 0) * (1 - k)
    if s < 0.30:                               # apoyado: punto o arrastre de la raya
        k = ease((s - 0.12) / 0.18)
        return (lerp(x + 8, x + w - 8, k) if raya else x + w / 2), FILA_Y
    k = ease((s - 0.30) / 0.06)
    return (x + w - 8 if raya else x + w / 2), FILA_Y - 18 * k


def marca_ancho(i, t):
    x, w, raya = MARCAS[i]
    a = slot(i) + 0.12
    if t < a:
        return 0
    if raya:
        return max(PUNTO * 0.9, w * ease((t - a) / 0.18))
    return w * min(1, rebote(t, a, 0.2) if t < a + 0.2 else 1)


def mano(x, y, rot, ext, sc):
    """Mano derecha vista por el dorso, dedos hacia arriba, brazo con manga azul hacia abajo."""
    piel, sombra = "#f4c39d", "#e0a47c"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.2f}) scale({sc:.3f})'>"]
    g.append(f"<rect x='-68' y='110' width='136' height='900' rx='40' fill='{piel}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-84' y='290' width='168' height='800' rx='30' fill='#3a7bd5' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<rect x='-84' y='290' width='168' height='46' rx='16' fill='#f7f3e8' stroke='{INK}' stroke-width='7'/>")
    for yy in (390, 470, 550):
        g.append(f"<line x1='-80' y1='{yy}' x2='80' y2='{yy}' stroke='#2a5ea8' stroke-width='10'/>")
    # pulgar
    g.append(f"<g transform='translate(-78,95) rotate(-38)'><rect x='-21' y='-112' width='42' height='130' rx='21' "
             f"fill='{piel}' stroke='{INK}' stroke-width='{LW - 1}'/><ellipse cx='0' cy='-88' rx='12' ry='15' fill='#ffe4d4'/></g>")
    # dedos: (x, largo estirado, largo doblado)
    for fx, le, lc in ((-63, 150, 150), (-21, 168, 52), (21, 158, 48), (61, 128, 42)):
        L = lerp(lc, le, ext)
        g.append(f"<rect x='{fx - 19}' y='{-L:.1f}' width='38' height='{L + 40:.1f}' rx='19' fill='{piel}' stroke='{INK}' stroke-width='{LW - 2}'/>")
        if L > 70:
            g.append(f"<ellipse cx='{fx}' cy='{-L + 22:.1f}' rx='11' ry='14' fill='#ffe4d4' stroke='{sombra}' stroke-width='3'/>")
            g.append(f"<path d='M{fx - 9} {-L + 70:.1f} q9 6 18 0' fill='none' stroke='{sombra}' stroke-width='4' stroke-linecap='round'/>")
    # palma (dorso)
    g.append(f"<rect x='-86' y='-8' width='172' height='176' rx='48' fill='{piel}' stroke='{INK}' stroke-width='{LW}'/>")
    for fx in (-42, 0, 41):
        g.append(f"<path d='M{fx - 8} 26 q8 -6 16 0' fill='none' stroke='{sombra}' stroke-width='5' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def mano_en_punta(px, py, rot, ext, sc):
    """Coloca la mano para que la punta del índice quede en (px, py)."""
    a = math.radians(rot)
    lx, ly = -63 * sc, -150 * sc
    dx = lx * math.cos(a) - ly * math.sin(a)
    dy = lx * math.sin(a) + ly * math.cos(a)
    return mano(px - dx, py - dy, rot, ext, sc)


def cangrejo(x, y, t, alegre):
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    pata = 10 * math.sin(t * 16) if t < 2.1 else 3 * math.sin(t * 4)
    salto = -abs(math.sin((t - REVELACION) * 7)) * 40 * alegre
    pinza = 14 * math.sin(t * 5) + 30 * alegre * abs(math.sin(t * 9))
    g = [f"<g transform='translate({x:.1f},{y + salto:.1f})'>",
         f"<ellipse cx='0' cy='62' rx='95' ry='14' fill='#000' opacity='0.18'/>"]
    for s in (-1, 1):
        for j, dy in enumerate((0, 16, 32)):
            a = pata * (1 if j % 2 else -1)
            g.append(f"<path d='M{s * 55} {10 + dy} q{s * 35} {-10 + a:.1f} {s * 62} {28 + a:.1f}' fill='none' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>")
            g.append(f"<path d='M{s * 55} {10 + dy} q{s * 35} {-10 + a:.1f} {s * 62} {28 + a:.1f}' fill='none' stroke='#ff7b52' stroke-width='6' stroke-linecap='round'/>")
    for s in (-1, 1):
        g.append(f"<g transform='translate({s * 72},-8) rotate({-s * (20 + pinza):.1f})'>"
                 f"<line x1='0' y1='0' x2='{s * 22}' y2='-40' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                 f"<line x1='0' y1='0' x2='{s * 22}' y2='-40' stroke='#ff7b52' stroke-width='7' stroke-linecap='round'/>"
                 f"<path d='M{s * 22} -40 q{s * 30} -18 {s * 18} -52 q{-s * 10} 16 {-s * 22} 18 q{-s * 10} -12 {-s * 14} 0 Z' "
                 f"fill='#ff6b4a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    g.append(f"<ellipse cx='0' cy='10' rx='78' ry='50' fill='#ff6b4a' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M-40 -10 q40 -22 80 0' fill='none' stroke='#ffa184' stroke-width='9' stroke-linecap='round'/>")
    mira = 7 if t < REVELACION else 0
    for s in (-1, 1):
        g.append(f"<line x1='{s * 22}' y1='-30' x2='{s * 28}' y2='-72' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
        g.append(f"<g transform='translate({s * 28},-84) scale(1,{blink})'><circle r='20' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{mira}' cy='{-2}' r='9' fill='{INK}'/><circle cx='{mira - 3}' cy='-6' r='3' fill='#fff'/></g>")
    boca = "M-18 24 q18 18 36 0" if alegre > 0 else "M-14 26 q14 10 28 0"
    g.append(f"<path d='{boca}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<circle cx='-46' cy='18' r='9' fill='#ff9fa0' opacity='0.8'/><circle cx='46' cy='18' r='9' fill='#ff9fa0' opacity='0.8'/>")
    g.append("</g>")
    return "".join(g)


def gaviota(x, y, t, ph, sc):
    a = 18 * math.sin(t * 6 + ph)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sc})'>"
            f"<path d='M-40 {a * 0.6:.1f} Q-20 {-14 - a:.1f} 0 0 Q20 {-14 - a:.1f} 40 {a * 0.6:.1f}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/></g>")


def nube(x, y, sc):
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sc})'>"
            f"<path d='M0 50 Q-10 10 40 12 Q60 -30 110 -8 Q150 -36 190 8 Q240 6 236 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")


def frame(t):
    rev = seg(t, REVELACION - 0.05, REVELACION + 0.35)
    pull = seg(t, 5.45, 6.9)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         "<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#5cc4f5'/><stop offset='1' stop-color='#d6f3ff'/></linearGradient>",
         "<linearGradient id='mar' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#1b8fc9'/><stop offset='1' stop-color='#3cc8d8'/></linearGradient>",
         "<radialGradient id='sol'><stop offset='0' stop-color='#fff6c2' stop-opacity='0.9'/><stop offset='1' stop-color='#ffe066' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='brillo'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.85 * rev:.3f}'/><stop offset='0.6' stop-color='#fff2a8' stop-opacity='{0.45 * rev:.3f}'/><stop offset='1' stop-color='#ffd54a' stop-opacity='0'/></radialGradient>",
         "<linearGradient id='laser' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ff2a2a' stop-opacity='0'/><stop offset='0.5' stop-color='#ff2a2a' stop-opacity='0.55'/><stop offset='1' stop-color='#ff2a2a' stop-opacity='0'/></linearGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol y rayos (arriba a la derecha, tranquilo)
    sx, sy = 905, 330
    s.append(f"<circle cx='{sx}' cy='{sy}' r='190' fill='url(#sol)'/>")
    s.append(f"<g transform='translate({sx},{sy}) rotate({t * 12:.1f})'>" + "".join(
        f"<rect x='-9' y='-132' width='18' height='34' rx='9' fill='#ffd23f' stroke='{INK}' stroke-width='5' transform='rotate({a})'/>"
        for a in range(0, 360, 36)) + "</g>")
    s.append(f"<circle cx='{sx}' cy='{sy}' r='80' fill='#ffd23f' stroke='{INK}' stroke-width='{LW}'/>")
    # nubes y gaviotas
    for i, (cx, cy, sc, v) in enumerate(((120, 560, 1.0, 16), (640, 720, 0.8, 22), (980, 860, 0.7, 12))):
        xx = (cx + t * v) % 1400 - 220
        s.append(nube(xx, cy, sc))
    for i, (gx, gy, v, ph, sc) in enumerate(((150, 650, 40, 0, 1.0), (330, 610, 46, 1.4, 0.8), (-200, 800, 55, 2.6, 0.7))):
        s.append(gaviota((gx + t * v) % 1300 - 100, gy + 10 * math.sin(t * 2 + ph), t, ph, sc))
    z = 1 + 0.09 * seg(t, REVELACION - 0.05, 8.2)
    esc = []
    # mar
    esc.append(f"<rect x='-60' y='1000' width='{W + 120}' height='220' fill='url(#mar)'/>")
    esc.append(f"<line x1='-60' y1='1000' x2='{W + 60}' y2='1000' stroke='{INK}' stroke-width='6'/>")
    bx = lerp(780, 690, t / DUR)
    esc.append(f"<g transform='translate({bx:.1f},{1008 + 3 * math.sin(t * 2.2):.1f})'>"
               f"<path d='M-46 0 L46 0 L32 22 L-32 22 Z' fill='#e85d4a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
               f"<line x1='0' y1='0' x2='0' y2='-74' stroke='{INK}' stroke-width='6'/>"
               f"<path d='M4 -70 L40 -6 L4 -6 Z' fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/></g>")
    for j, yy in enumerate((1060, 1110)):
        off = (t * (30 + 12 * j)) % 120
        d = " ".join(f"M{x0 - off:.0f} {yy} q15 -10 30 0" for x0 in range(0, W + 160, 120))
        esc.append(f"<path d='{d}' fill='none' stroke='#bff3ff' stroke-width='6' stroke-linecap='round'/>")
    # arena (orilla mojada + espuma que va y viene)
    ola = 1168 + 14 * math.sin(t * 1.9)
    d = f"M-60 {ola:.1f} " + " ".join(f"Q{x + 45} {ola + 22 * (1 if (x // 90) % 2 else -0.4):.1f} {x + 90} {ola:.1f}" for x in range(-60, W + 90, 90))
    esc.append(f"<path d='M-60 1150 L{W + 60} 1150 L{W + 60} 1960 L-60 1960 Z' fill='#e9bd78' stroke='{INK}' stroke-width='{LW}'/>")
    esc.append(f"<path d='M-60 1190 Q300 1172 560 1196 T{W + 60} 1188 L{W + 60} 1960 L-60 1960 Z' fill='#f6d595' stroke='{INK}' stroke-width='{LW}'/>")
    esc.append(f"<path d='{d} L{W + 60} 1130 L-60 1130 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' opacity='0.95'/>")
    for gx, gy, gr in GRANOS:
        esc.append(f"<circle cx='{gx:.0f}' cy='{gy:.0f}' r='{gr:.1f}' fill='#d9a95e' opacity='0.7'/>")
    # conchas y estrella de mar
    esc.append(f"<g transform='translate(930,1840) rotate({8 * math.sin(t * 1.5):.1f})'>"
               "<path d='M0 -48 L13 -16 L47 -14 L20 8 L30 42 L0 22 L-30 42 L-20 8 L-47 -14 L-13 -16 Z' "
               f"fill='#ff9f43' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
               "<circle cx='0' cy='-24' r='4' fill='#fff4d6'/><circle cx='18' cy='-6' r='4' fill='#fff4d6'/><circle cx='-18' cy='-6' r='4' fill='#fff4d6'/></g>")
    esc.append(f"<g transform='translate(70,1300)'><path d='M-34 18 Q-36 -30 0 -34 Q36 -30 34 18 Z' fill='#ffd1dc' stroke='{INK}' stroke-width='6'/>"
               f"<path d='M0 -32 L0 16 M-18 -26 L-12 16 M18 -26 L12 16' stroke='#e89aae' stroke-width='5'/></g>")
    esc.append(f"<g transform='translate(1010,1420)'><ellipse rx='26' ry='18' fill='#fdf3e1' stroke='{INK}' stroke-width='6'/>"
               f"<path d='M-14 0 q14 -12 28 0' fill='none' stroke='#cfae86' stroke-width='4'/></g>")
    # etiqueta blanca que aparece en la revelación
    if rev > 0:
        esc.append(f"<circle cx='540' cy='1440' r='{lerp(200, 620, rev):.0f}' fill='url(#brillo)'/>")
        esc.append(f"<rect x='{X0 - 60:.0f}' y='{FILA_Y - 60}' width='{ANCHO + 120:.0f}' height='{LARGO + 140}' rx='34' "
                   f"fill='#ffffff' opacity='{rev:.3f}' stroke='{INK}' stroke-width='{LW}' stroke-opacity='{rev:.3f}'/>")
    # marcas de la arena -> barras
    col = mix("#c48543", "#1d1a2c", rev)
    borde = mix("#9a6230", "#1d1a2c", rev)
    alto = 26 + LARGO * pull
    for i, (x, w, raya) in enumerate(MARCAS):
        ww = marca_ancho(i, t)
        if ww <= 0:
            continue
        cx = x + (ww / 2 if raya else w / 2)
        xl = (x if raya else cx - ww / 2)
        esc.append(f"<rect x='{xl:.1f}' y='{FILA_Y - 13}' width='{ww:.1f}' height='{alto:.1f}' rx='{min(11, ww / 2) * (1 - rev):.1f}' "
                   f"fill='{col}' stroke='{borde}' stroke-width='4'/>")
        if rev < 1 and ww > 6:
            esc.append(f"<rect x='{xl + 3:.1f}' y='{FILA_Y - 8}' width='{max(0, ww - 6):.1f}' height='6' rx='3' fill='#8a5427' opacity='{0.6 * (1 - rev):.2f}'/>")
    # láser que escanea
    if t > REVELACION + 0.1:
        k = seg(t, REVELACION + 0.1, 8.15)
        ly = lerp(FILA_Y - 30, FILA_Y + LARGO + 30, k) if k < 1 else FILA_Y + LARGO / 2 + 120 * math.sin((t - 8.15) * 3)
        esc.append(f"<rect x='{X0 - 90:.0f}' y='{ly - 40:.1f}' width='{ANCHO + 180:.0f}' height='80' fill='url(#laser)'/>")
        esc.append(f"<line x1='{X0 - 90:.0f}' y1='{ly:.1f}' x2='{X0 + ANCHO + 90:.0f}' y2='{ly:.1f}' stroke='#ff1f1f' stroke-width='8' stroke-linecap='round'/>")
        esc.append(f"<line x1='{X0 - 80:.0f}' y1='{ly:.1f}' x2='{X0 + ANCHO + 80:.0f}' y2='{ly:.1f}' stroke='#ffd0d0' stroke-width='3' stroke-linecap='round'/>")
    # chispas de la revelación
    if rev > 0:
        for cx, cy, ph, r in CHISPAS:
            a = rev * (0.5 + 0.5 * math.sin(t * 7 + ph))
            rr = r * (0.6 + 0.4 * math.sin(t * 5 + ph))
            if cy < FILA_Y - 70 or cy > FILA_Y + LARGO + 90 or cx < X0 - 70 or cx > X0 + ANCHO + 70:
                esc.append(f"<path d='M{cx:.0f} {cy - rr:.1f} L{cx + rr * 0.3:.1f} {cy:.0f} L{cx:.0f} {cy + rr:.1f} L{cx - rr * 0.3:.1f} {cy:.0f} Z "
                           f"M{cx - rr:.1f} {cy:.0f} L{cx:.0f} {cy + rr * 0.3:.1f} L{cx + rr:.1f} {cy:.0f} L{cx:.0f} {cy - rr * 0.3:.1f} Z' fill='#fff3a0' opacity='{a:.2f}'/>")
    # cangrejo
    cxr = lerp(-20, 150, seg(t, 0, 2.1))
    esc.append(cangrejo(cxr, 1840, t, rev))
    # mano
    if t < 5.0:
        px, py = punta_morse(t)
        esc.append(mano_en_punta(px, py, -14 + 4 * math.sin(t * 2), 0.0, 1.0))
    elif t < 7.4:
        k = seg(t, 5.0, 5.45)
        p4, _ = punta_morse(4.99)
        px = lerp(p4, 540 - 63 * 1.25 * 0.6, k)
        py = lerp(FILA_Y, FILA_Y - 6, k) + LARGO * pull
        sal = seg(t, 6.95, 7.35)
        px += 420 * sal
        py += 700 * sal
        esc.append(mano_en_punta(px, py, lerp(-14, 0, k) + 3 * math.sin(t * 3), seg(t, 5.0, 5.4), lerp(1.0, 1.15, k)))
    s.append(zoom(540, 1440, z, "".join(esc)))
    s.append("</svg>")
    return "".join(s)
