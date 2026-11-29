"""2026-11-29-c2 · El galio, un metal que se funde en la mano: su punto de fusión es 29,76 °C
(Los Alamos National Laboratory, Royal Society of Chemistry, Live Science).

Un cubito de metal plateado con carita entra dando saltitos por la mesa de un laboratorio (0-1,6 s)
y brilla, duro y normal (2,4-5 s). Una mano entra desde la derecha, el cubo salta a la palma y la
mano lo levanta; el cubo empieza a sudar y la palma se calienta (5-7 s). En la REVELACION el cubo
se derrite en un charquito plateado sobre la palma (7,0-8,0 s), gotea por las yemas, el fondo pasa a
tonos cálidos con halo y zoom de cámara.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 7.0   # el cubo se derrite: golpe musical
MUSICA = 4

MESA = 1700        # y de la superficie de la mesa
S = 1.45           # escala de la mano y del cubo
rng = np.random.default_rng(2911)
MOTAS = [(rng.uniform(0, W), rng.uniform(150, 1000), rng.uniform(5, 14), rng.uniform(8, 22), rng.uniform(0, 6.3)) for _ in range(22)]
BURBUJAS = [(rng.uniform(-40, 40), rng.uniform(0, 1), rng.uniform(6, 12)) for _ in range(9)]
CHISPAS = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(8, 14), rng.uniform(0, 6.3)) for _ in range(16)]
GOTEOS = [7.55, 8.05, 8.6, 9.15, 9.7]

PLATA = "#cfd8e2"; PLATA_C = "#f4f8fb"; PLATA_O = "#97a6b6"
PIEL = "#f5c39c"; PIEL_O = "#dd9f78"; PIEL_C = "#ffd9bb"


# ---------- mano ----------
def mano_pos(t):
    hx = lerp(1740, 1100, seg(t, 4.5, 5.4)) - 380 * seg(t, 6.05, 6.6)
    hy = lerp(MESA - 132, 1255, seg(t, 6.05, 6.7)) + 4 * math.sin(t * 2.2) * seg(t, 5.4, 6.0)
    return hx, hy


def mano_fondo():
    """Antebrazo y dedos de detrás (local: palma arriba en y=0, muñeca a la derecha)."""
    g = []
    # antebrazo
    g.append(f"<path d='M280 -16 L900 -30 L900 112 L280 98 Z' fill='{PIEL}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # dedos de detrás (asoman las yemas)
    for dx, dy, col in ((30, 30, PIEL_O), (15, 15, mix(PIEL, PIEL_O, 0.5))):
        g.append(f"<path d='M-200 {dy} L{-280 + dx} {dy} C{-310 + dx} {dy} {-330 + dx} {dy - 18} {-342 + dx} {dy - 40} "
                 f"C{-350 + dx} {dy - 56} {-372 + dx} {dy - 48} {-368 + dx} {dy - 28} C{-362 + dx} {dy + 10} {-330 + dx} {dy + 48} {-280 + dx} {dy + 52} "
                 f"L-200 {dy + 60} Z' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    return "".join(g)


MANO = ("M150 0 L-280 0 C-310 0 -330 -18 -342 -40 C-350 -56 -372 -48 -368 -28 "
        "C-362 10 -330 48 -280 52 C-200 58 -120 62 -40 80 C60 100 200 104 300 98 "
        "L300 -14 C250 -14 200 -6 150 0 Z")
PULGAR = "M80 6 C50 -18 14 -46 22 -72 C30 -94 64 -90 78 -70 C98 -42 140 -22 186 -8 L170 10 Z"


def mano_frente(t, calor):
    g = [f"<path d='{MANO}' fill='{mix(PIEL, '#ffb08a', calor * 0.6)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"]
    # pliegues de los nudillos y de la palma
    for x in (-250, -170):
        g.append(f"<path d='M{x} {52 if x < -200 else 60} q10 -14 4 -28' fill='none' stroke='{PIEL_O}' stroke-width='6' stroke-linecap='round'/>")
    g.append(f"<path d='M-120 18 Q-20 30 90 22' fill='none' stroke='{PIEL_O}' stroke-width='6' stroke-linecap='round'/>")
    # manga del jersey con puño
    g.append(f"<path d='M470 -44 L1100 -60 L1100 140 L470 128 Q450 42 470 -44 Z' fill='#3f7fd9' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M430 -40 L500 -42 Q486 42 500 130 L430 124 Q412 42 430 -40 Z' fill='#2c5fb0' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    for k in range(5):
        y = -26 + k * 34
        g.append(f"<line x1='440' y1='{y}' x2='488' y2='{y}' stroke='#5b95e6' stroke-width='5' stroke-linecap='round'/>")
    return "".join(g)


def pulgar(t, calor):
    return (f"<path d='{PULGAR}' fill='{mix(PIEL, '#ffb08a', calor * 0.6)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
            f"<path d='M40 -78 Q52 -84 62 -76' fill='none' stroke='{PIEL_C}' stroke-width='6' stroke-linecap='round'/>")


# ---------- cubo de galio ----------
def cubo(t, cx, by, m, susto, squash=1.0):
    """Cubo plateado con carita apoyado en (cx, by). m = cuánto se ha derretido (0-1)."""
    w = lerp(200, 360, ease(m)) / math.sqrt(squash)
    h = lerp(200, 60, m ** 0.75) * squash
    d = lerp(42, 0, clamp(m * 1.6))
    rx = lerp(14, h / 2, m)
    x0 = cx - w / 2
    g = []
    # sombra
    g.append(f"<ellipse cx='{cx:.1f}' cy='{by + 6:.1f}' rx='{w * 0.55:.1f}' ry='12' fill='#000' opacity='0.18'/>")
    # caras superior y lateral (se aplanan al derretirse)
    if d > 1:
        top = f"M{x0 + rx:.1f} {by - h:.1f} L{x0 + rx + d:.1f} {by - h - d:.1f} L{x0 + w + d - rx * 0.3:.1f} {by - h - d:.1f} L{x0 + w - rx * 0.3:.1f} {by - h:.1f} Z"
        side = f"M{x0 + w - 2:.1f} {by - h + rx * 0.3:.1f} L{x0 + w + d:.1f} {by - h - d + rx * 0.3:.1f} L{x0 + w + d:.1f} {by - d - rx * 0.3:.1f} L{x0 + w - 2:.1f} {by - rx * 0.3:.1f} Z"
        g.append(f"<path d='{top}' fill='{PLATA_C}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
        g.append(f"<path d='{side}' fill='{PLATA_O}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # charco que se extiende por debajo
    if m > 0:
        pr = lerp(0, 265, ease(m)); pry = lerp(0, 30, ease(m))
        # chorretones que caen por el borde de la palma
        for dx, larg, ph in ((-190, 46, 0.0), (-95, 30, 0.7), (40, 40, 1.4), (150, 26, 2.1)):
            L = larg * seg(m, 0.25, 1.0) * (1 + 0.12 * math.sin(t * 3 + ph))
            if L > 2:
                x = cx + dx * ease(m)
                g.append(f"<path d='M{x - 13:.1f} {by - 6:.1f} L{x - 9:.1f} {by + L:.1f} Q{x:.1f} {by + L + 20:.1f} {x + 9:.1f} {by + L:.1f} L{x + 13:.1f} {by - 6:.1f} Z' "
                         f"fill='{PLATA}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        g.append(f"<ellipse cx='{cx:.1f}' cy='{by - 4:.1f}' rx='{pr:.1f}' ry='{pry:.1f}' fill='{PLATA}' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<path d='M{cx - pr * 0.7:.1f} {by - 10:.1f} Q{cx - pr * 0.4:.1f} {by - 18:.1f} {cx - pr * 0.1:.1f} {by - 12:.1f}' fill='none' stroke='#fff' stroke-width='6' stroke-linecap='round' opacity='{0.8 * m:.2f}'/>")
    # cara frontal
    g.append(f"<rect x='{x0:.1f}' y='{by - h:.1f}' width='{w:.1f}' height='{h:.1f}' rx='{rx:.1f}' fill='{PLATA}' stroke='{INK}' stroke-width='{LW}'/>")
    # brillo que recorre el metal
    sh = ((t * 0.45) % 1.0)
    bx = x0 + lerp(-0.3, 1.2, sh) * w
    g.append(f"<clipPath id='cc'><rect x='{x0:.1f}' y='{by - h:.1f}' width='{w:.1f}' height='{h:.1f}' rx='{rx:.1f}'/></clipPath>")
    g.append(f"<g clip-path='url(#cc)'><path d='M{bx:.1f} {by - h - 20:.1f} l40 0 l-60 {h + 40:.1f} l-40 0 Z' fill='#fff' opacity='0.55'/>"
             f"<path d='M{bx + 60:.1f} {by - h - 20:.1f} l16 0 l-60 {h + 40:.1f} l-16 0 Z' fill='#fff' opacity='0.4'/></g>")
    g.append(f"<path d='M{x0 + 22:.1f} {by - h + 20:.1f} L{x0 + 22:.1f} {by - h + max(24, h * 0.45):.1f}' stroke='#fff' stroke-width='9' stroke-linecap='round' opacity='0.8'/>")
    # cara
    blink = 0.12 if (t % 3.2) < 0.13 else 1.0
    er = lerp(28, 22, m)
    ey = by - lerp(h * 0.58, h * 0.8, m)
    for ex in (-46, 46):
        exx = cx + ex * lerp(1, 1.3, m)
        g.append(f"<ellipse cx='{exx:.1f}' cy='{ey:.1f}' rx='{er:.1f}' ry='{er * 1.15 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            mira = 5 * math.sin(t * 1.3)
            g.append(f"<circle cx='{exx + mira:.1f}' cy='{ey + 3:.1f}' r='{er * 0.55:.1f}' fill='{INK}'/>"
                     f"<circle cx='{exx + mira - er * 0.2:.1f}' cy='{ey - er * 0.15:.1f}' r='{er * 0.2:.1f}' fill='#fff'/>")
        # cejas de preocupación
        if susto > 0.02:
            sgn = -1 if ex < 0 else 1
            g.append(f"<path d='M{exx - 24:.1f} {ey - er - 14 + sgn * 8 * susto:.1f} L{exx + 24:.1f} {ey - er - 14 - sgn * 8 * susto:.1f}' "
                     f"stroke='{INK}' stroke-width='7' stroke-linecap='round' opacity='{min(1, susto * 2) * (1 - m):.2f}'/>")
    # boca: sonrisa -> "o" de susto -> sonrisa feliz de charco
    my = ey + er + lerp(26, 6, m)
    if m > 0.5:
        g.append(f"<path d='M{cx - 30:.1f} {my - 6:.1f} Q{cx:.1f} {my + 20:.1f} {cx + 30:.1f} {my - 6:.1f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    elif susto > 0.3:
        g.append(f"<ellipse cx='{cx:.1f}' cy='{my + 4:.1f}' rx='14' ry='{12 + 6 * susto:.1f}' fill='#7a2e3a' stroke='{INK}' stroke-width='6'/>")
    else:
        g.append(f"<path d='M{cx - 26:.1f} {my:.1f} Q{cx:.1f} {my + 22:.1f} {cx + 26:.1f} {my:.1f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # mejillas
    g.append(f"<circle cx='{cx - 76 * lerp(1, 1.5, m):.1f}' cy='{my - 4:.1f}' r='13' fill='#ff8fa3' opacity='0.55'/>"
             f"<circle cx='{cx + 76 * lerp(1, 1.5, m):.1f}' cy='{my - 4:.1f}' r='13' fill='#ff8fa3' opacity='0.55'/>")
    # gotas de sudor
    if 0.05 < susto and m < 0.6:
        for i, (sx, ph) in enumerate(((-1, 0.0), (1, 0.45))):
            k = ((t * 1.4 + ph) % 1.0)
            gx = cx + sx * (w / 2 + 14); gy = by - h * 0.8 + k * 70
            g.append(f"<path d='M{gx:.1f} {gy - 22:.1f} Q{gx + 12:.1f} {gy - 2:.1f} {gx:.1f} {gy + 6:.1f} Q{gx - 12:.1f} {gy - 2:.1f} {gx:.1f} {gy - 22:.1f} Z' "
                     f"fill='#bfe9ff' stroke='{INK}' stroke-width='5' opacity='{susto * (1 - m):.2f}'/>")
    return "".join(g)


def estrella(x, y, r, a, col="#fff"):
    if a <= 0.02: return ""
    return (f"<path d='M{x:.1f} {y - r:.1f} Q{x:.1f} {y:.1f} {x + r:.1f} {y:.1f} Q{x:.1f} {y:.1f} {x:.1f} {y + r:.1f} "
            f"Q{x:.1f} {y:.1f} {x - r:.1f} {y:.1f} Q{x:.1f} {y:.1f} {x:.1f} {y - r:.1f} Z' fill='{col}' opacity='{a:.2f}'/>")


# ---------- decorado ----------
def matraz(x, t, liq, rev):
    g = [f"<ellipse cx='{x}' cy='{MESA + 4}' rx='95' ry='14' fill='#000' opacity='0.15'/>"]
    cuerpo = f"M{x - 28} {MESA - 260} L{x - 28} {MESA - 170} L{x - 92} {MESA - 18} Q{x - 96} {MESA} {x - 74} {MESA} L{x + 74} {MESA} Q{x + 96} {MESA} {x + 92} {MESA - 18} L{x + 28} {MESA - 170} L{x + 28} {MESA - 260} Z"
    g.append(f"<path d='{cuerpo}' fill='#e8f7fb' fill-opacity='0.75' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M{x - 66} {MESA - 80} L{x + 66} {MESA - 80} L{x + 90} {MESA - 18} Q{x + 94} {MESA - 4} {x + 72} {MESA - 4} L{x - 72} {MESA - 4} Q{x - 94} {MESA - 4} {x - 90} {MESA - 18} Z' fill='{liq}' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='{x - 38}' y='{MESA - 280}' width='76' height='26' rx='8' fill='#f2ead8' stroke='{INK}' stroke-width='7'/>")
    g.append(f"<path d='M{x - 12} {MESA - 240} L{x - 12} {MESA - 180}' stroke='#fff' stroke-width='8' stroke-linecap='round' opacity='0.8'/>")
    for bx, ph, r in BURBUJAS:
        k = (t * 0.5 + ph) % 1.0
        yy = MESA - 20 - k * 230
        xx = x + bx * (1 - k * 0.6) + 5 * math.sin(t * 4 + ph * 9)
        if yy > MESA - 78:
            g.append(f"<circle cx='{xx:.1f}' cy='{yy:.1f}' r='{r * 0.7:.1f}' fill='#fff' opacity='0.7'/>")
        elif k < 0.98:
            g.append(f"<circle cx='{xx:.1f}' cy='{yy:.1f}' r='{r * 0.5:.1f}' fill='none' stroke='#fff' stroke-width='4' opacity='{0.6 * (1 - k):.2f}'/>")
    return "".join(g)


def gradilla(x, t):
    g = [f"<rect x='{x - 120}' y='{MESA - 120}' width='240' height='120' rx='10' fill='#f0a64a' stroke='{INK}' stroke-width='{LW}'/>"]
    cols = ["#ff6b8b", "#6bd18c", "#ffd23f"]
    for i, c in enumerate(cols):
        tx = x - 70 + i * 70
        nivel = 70 + 10 * math.sin(t * 1.5 + i)
        g.append(f"<rect x='{tx - 20}' y='{MESA - 300}' width='40' height='240' rx='20' fill='#e8f7fb' fill-opacity='0.8' stroke='{INK}' stroke-width='7'/>")
        g.append(f"<path d='M{tx - 16} {MESA - 60 - nivel:.1f} L{tx + 16} {MESA - 60 - nivel:.1f} L{tx + 16} {MESA - 80} Q{tx + 16} {MESA - 64} {tx} {MESA - 64} Q{tx - 16} {MESA - 64} {tx - 16} {MESA - 80} Z' fill='{c}'/>")
    g.append(f"<rect x='{x - 132}' y='{MESA - 150}' width='264' height='30' rx='10' fill='#f7bd6a' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(g)


def frame(t):
    rev = seg(t, 6.95, 8.0)                    # derretido
    calor = seg(t, 5.9, 7.0)                   # la palma calienta
    susto = seg(t, 6.2, 6.8)
    top = mix("#a9dfe8", "#ffc79a", rev); mid = mix("#d4f1f2", "#ffe0bf", rev); low = mix("#e9f8f3", "#fff0dc", rev)
    hx, hy = mano_pos(t)
    defs = (f"<linearGradient id='pared' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='calor'><stop offset='0' stop-color='#fff2c2' stop-opacity='{0.9 * calor:.3f}'/>"
            f"<stop offset='0.45' stop-color='#ffad66' stop-opacity='{0.55 * calor:.3f}'/><stop offset='1' stop-color='#ff7a45' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#pared)'/>"]
    # motas suaves que flotan (fondo tranquilo)
    for mx, my, mr, sp, ph in MOTAS:
        yy = (my - t * sp) % 900 + 120
        s.append(f"<circle cx='{mx + 14 * math.sin(t * 0.8 + ph):.1f}' cy='{yy:.1f}' r='{mr:.1f}' fill='#fff' opacity='{0.35 + 0.15 * math.sin(t * 2 + ph):.2f}'/>")
    # azulejos de la pared del laboratorio (solo la parte baja)
    azul = mix("#bfe3e6", "#ffd3ad", rev)
    s.append(f"<rect x='0' y='1060' width='{W}' height='{MESA - 1060}' fill='{azul}' opacity='0.55'/>")
    for y in range(1060, MESA, 90):
        s.append(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#ffffff' stroke-width='5' opacity='0.6'/>")
    for i, y in enumerate(range(1060, MESA, 90)):
        off = 0 if i % 2 == 0 else 90
        for x in range(off, W + 180, 180):
            s.append(f"<line x1='{x}' y1='{y}' x2='{x}' y2='{min(MESA, y + 90)}' stroke='#ffffff' stroke-width='5' opacity='0.6'/>")
    s.append(f"<rect x='0' y='1046' width='{W}' height='18' fill='{mix('#7cc3cc', '#f0a070', rev)}' stroke='{INK}' stroke-width='6'/>")

    esc = []
    esc.append(f"<circle cx='{hx - 160:.1f}' cy='{hy - 90:.1f}' r='{lerp(480, 760, rev):.0f}' fill='url(#calor)'/>")
    # mesa
    esc.append(f"<rect x='-20' y='{MESA}' width='{W + 40}' height='{H - MESA + 20}' fill='#c98a52' stroke='{INK}' stroke-width='{LW}'/>")
    esc.append(f"<rect x='-20' y='{MESA}' width='{W + 40}' height='34' fill='#e0a36b' stroke='{INK}' stroke-width='{LW}'/>")
    for y in (1720, 1800, 1870):
        esc.append(f"<path d='M-10 {y} Q300 {y - 14} 560 {y} T1090 {y}' fill='none' stroke='#a96d3d' stroke-width='6'/>")
    esc.append(gradilla(830, t))
    esc.append(matraz(1010, t, "#7be0a0", rev))

    # ---- el cubo: entra dando saltitos, salta a la palma, se derrite ----
    entra = seg(t, 0, 1.6)
    cx_mesa = lerp(-200, 330, entra)
    salto = abs(math.sin(entra * math.pi * 3)) * 90 * (1 - entra) if t < 1.6 else 0
    aterriza = clamp((t - 1.6) / 0.35)
    squash = 1 - 0.12 * math.sin(math.pi * aterriza) if 1.6 < t < 1.95 else 1.0
    orgullo = rebote(t, 2.6, 0.5)
    if 2.6 < t < 3.1:
        squash = orgullo if orgullo > 0 else 1.0
    hop = seg(t, 5.5, 6.05)
    px_mano, py_mano = hx - 110 * S, hy
    if t < 5.5:
        cx, by = cx_mesa, MESA - salto
    elif t < 6.05:
        cx = lerp(330, px_mano, hop); by = lerp(MESA, py_mano, hop) - 230 * math.sin(math.pi * hop)
    else:
        cx, by = px_mano, py_mano
    if 6.05 <= t < 6.3:
        squash = 1 - 0.1 * math.sin(math.pi * (t - 6.05) / 0.25)
    tiembla = 3 * math.sin(t * 40) * susto * (1 - rev)

    # goteo plateado desde las yemas hasta la mesa (y charquitos en la mesa)
    gotas = []
    caidas = 0
    for t0 in GOTEOS:
        dt = t - t0
        if dt < 0: continue
        gx = hx - 352 * S; gy0 = hy + 30 * S
        gy = gy0 + 1400 * dt * dt
        if gy < MESA - 10:
            r = 14
            gotas.append(f"<path d='M{gx:.1f} {gy - r * 2.2:.1f} Q{gx + r:.1f} {gy - r * 0.4:.1f} {gx:.1f} {gy + r:.1f} Q{gx - r:.1f} {gy - r * 0.4:.1f} {gx:.1f} {gy - r * 2.2:.1f} Z' fill='{PLATA}' stroke='{INK}' stroke-width='5'/>")
        else:
            caidas += 1
    if caidas:
        cr = 30 + 16 * caidas
        esc.append(f"<ellipse cx='{hx - 352 * S:.1f}' cy='{MESA + 14}' rx='{cr:.1f}' ry='{8 + 2 * caidas:.1f}' fill='{PLATA}' stroke='{INK}' stroke-width='6'/>")
    # gota que cuelga de la yema antes de caer
    for t0 in GOTEOS:
        k = clamp((t - (t0 - 0.4)) / 0.4)
        if 0 < k < 1 and rev > 0.4:
            gx = hx - 352 * S; gy = hy + 26 * S + 10 * k
            esc.append(f"<ellipse cx='{gx:.1f}' cy='{gy:.1f}' rx='{6 + 6 * k:.1f}' ry='{6 + 10 * k:.1f}' fill='{PLATA}' stroke='{INK}' stroke-width='5'/>")
            break

    mano = (f"<g transform='translate({hx:.1f},{hy:.1f}) scale({S})'>{mano_fondo()}{mano_frente(t, calor)}</g>")
    esc.append(mano)
    esc.append(f"<g transform='translate({cx + tiembla:.1f},{by:.1f}) scale({S}) translate({-cx:.1f},{-by:.1f})'>{cubo(t, cx, by, rev, susto, squash)}</g>")
    esc.append(f"<g transform='translate({hx:.1f},{hy:.1f}) scale({S})'>{pulgar(t, calor)}</g>")
    esc += gotas
    # ondas de calor sobre la palma
    if calor > 0.02:
        for i in range(3):
            k = (t * 0.8 + i / 3) % 1.0
            x = cx - 120 + i * 120
            y = hy - 300 - k * 160
            esc.append(f"<path d='M{x:.1f} {y + 80:.1f} q-18 -20 0 -40 q18 -20 0 -40' fill='none' stroke='#ff9a5a' stroke-width='8' stroke-linecap='round' opacity='{0.7 * calor * math.sin(math.pi * k):.2f}'/>")
    # chispas del metal
    for i, (ux, uy, r, ph) in enumerate(CHISPAS[:5]):
        a = max(0, math.sin(t * 3 + ph)) * (1 - rev * 0.3)
        esc.append(estrella(cx + ux * 190, by - 170 + uy * 150 * (1 - rev * 0.7), r * 1.6, a))
    # destello de la revelación
    flash = seg(t, 6.95, 7.2) * (1 - seg(t, 7.2, 8.3))
    for ux, uy, r, ph in CHISPAS:
        rr = lerp(110, 460, seg(t, 6.95, 8.4))
        esc.append(estrella(cx + ux * rr, by - 60 + uy * rr * 0.6, r * 2.2, flash * 0.95, "#fff7c2"))
    if flash > 0.01:
        esc.append(f"<circle cx='{cx:.1f}' cy='{by - 60:.1f}' r='{lerp(80, 520, seg(t, 6.95, 7.8)):.0f}' fill='none' stroke='#fff3b0' stroke-width='16' opacity='{flash * 0.8:.2f}'/>")

    z = 1 + 0.15 * seg(t, 6.9, 8.4)
    s.append(zoom(cx, hy - 20, z, "".join(esc)))
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>{''.join(s)}</svg>"
