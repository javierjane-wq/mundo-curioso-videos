"""2026-12-21-c4 · Historia: antes de que los despertadores fueran baratos, en las ciudades obreras británicas se pagaba
a «knocker-ups», despertadores humanos que iban de madrugada de ventana en ventana; en el East End de Londres, hacia
1930, Mary Smith soplaba guisantes secos por un tubo contra los cristales por seis peniques a la semana (Atlas Obscura
2018, JSTOR Daily 2023, Snopes).

Una señora original llega de madrugada con un tubo, mira la ventana de un dormilón, coge aire… y en la REVELACION los
guisantes golpean el cristal: se enciende la luz, el dormilón salta de la cama y amanece.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 6.8
MUSICA = 9

rng = np.random.default_rng(2114)
STARS = [(rng.uniform(0, W), rng.uniform(0, 900), rng.uniform(2.5, 5.5), rng.uniform(0, 6.28)) for _ in range(60)]
COPOS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(3, 7), rng.uniform(40, 90), rng.uniform(0, 6.28)) for _ in range(38)]
DISPAROS = [6.52, 6.92, 7.3, 7.68, 8.02]
VUELO = 0.28
FX, FY = 285, 1836
ESC = 1.17                             # tamaño de la señora                    # pies de la señora
VX, VY, VW, VH = 690, 1010, 250, 262  # ventana
ST = f"stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' stroke-linecap='round'"


def tono(col, luz, k=0.5):
    """Color de noche (azulado) -> color de amanecer."""
    return mix(mix(col, "#1a2352", k), col, luz)


def parpadeo(t, tiempos):
    p = 1.0
    for tp in tiempos:
        d = abs(t - tp)
        if d < 0.1: p = min(p, max(0.08, d / 0.1))
    return p


def rot(x, y, cx, cy, a):
    a = math.radians(a); dx, dy = x - cx, y - cy
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


# ---------- pose de la señora ----------
def pose(t):
    k = seg(t, 4.5, 5.2) * (1 - seg(t, 8.35, 8.8))        # 1 = tubo en la boca
    aire = seg(t, 5.2, 6.35)
    puff = aire if t < DISPAROS[0] else 0.0
    for i, d in enumerate(DISPAROS):
        if t >= d:
            sig = DISPAROS[i + 1] if i + 1 < len(DISPAROS) else d + 0.4
            puff = 0.35 * (1 - seg(t, d, d + 0.1)) + (0.75 * seg(t, d + 0.16, sig) if i + 1 < len(DISPAROS) else 0)
    head = lerp(4 * seg(t, 2.3, 3.0) * -1, -9, k) - 3 * puff * k
    mx, my = rot(84, -448, 0, -400, head)
    x0, y0 = lerp(146, mx, k), lerp(-268, my, k)
    ang = lerp(86, -27, k) + (3 * math.sin(t * 9) if t < 2.1 else 0)
    ret = sum(math.exp(-(t - d) * 14) for d in DISPAROS if t >= d) * 12 * k
    a = math.radians(ang)
    return dict(k=k, puff=puff, head=head, x0=x0 - ret * math.cos(a), y0=y0 - ret * math.sin(a), ang=ang)


LARGO = 242


def andar(t):
    return lerp(-190, 0, seg(t, -0.5, 2.1))


def boca_tubo(t):
    p = pose(t); a = math.radians(p["ang"])
    return FX + andar(t) + ESC * (p["x0"] + LARGO * math.cos(a)), FY + ESC * (p["y0"] + LARGO * math.sin(a))


def brazo(sx, sy, hx, hy, ex, ey, col):
    d = f"M{sx:.1f} {sy:.1f} Q{ex:.1f} {ey:.1f} {hx:.1f} {hy:.1f}"
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='68' stroke-linecap='round'/>"
            f"<path d='{d}' fill='none' stroke='{col}' stroke-width='50' stroke-linecap='round'/>"
            f"<circle cx='{hx:.1f}' cy='{hy:.1f}' r='27' fill='#f3c49c' stroke='{INK}' stroke-width='8'/>")


def senora(t, luz):
    p = pose(t); k, puff = p["k"], p["puff"]
    c = lambda col: tono(col, luz, 0.16)
    anda = 1 - seg(t, 1.8, 2.15)
    paso = math.sin(t * 9) * anda
    bob = -9 * abs(math.cos(t * 9)) * anda + 3 * math.sin(t * 3) * (1 - anda)
    abrigo, osc, buf = c("#c8364f"), c("#97243c"), c("#2fa58c")
    g = [f"<ellipse cx='{FX + andar(t):.0f}' cy='{FY + 4}' rx='172' ry='22' fill='#0b0f2a' opacity='0.35'/>",
         f"<g transform='translate({FX + andar(t):.1f},{FY + bob:.1f}) scale({ESC * (1 + 0.02 * puff):.3f},{ESC * (1 + 0.03 * puff):.3f})'>"]
    # botas
    for x, s in ((-42, 1), (40, -1)):
        lev = max(0, s * paso) * 16
        g.append(f"<path d='M{x - 24 + s * paso * 24:.0f} {-80 - lev:.0f} L{x + 20 + s * paso * 24:.0f} {-80 - lev:.0f} L{x + 24 + s * paso * 24:.0f} {-38 - lev:.0f} Q{x + 66 + s * paso * 24:.0f} {-34 - lev:.0f} {x + 64 + s * paso * 24:.0f} {-2 - lev:.0f} L{x - 26 + s * paso * 24:.0f} {-2 - lev:.0f} Z' fill='{c('#5a3a2c')}' {ST}/>")
    # brazo de atrás (izquierdo): cuelga y luego sujeta el tubo; al final saluda
    a = math.radians(p["ang"])
    sal = seg(t, 8.5, 8.85)
    h2x, h2y = p["x0"] + 176 * math.cos(a), p["y0"] + 176 * math.sin(a)
    bx, by = lerp(-112 + 14 * paso, h2x, k), lerp(-212, h2y, k)
    detras = k > 0.5
    if detras:
        g.append(brazo(52, -352, bx, by, 150, -330, osc))
    # falda y abrigo
    bal = 7 * math.sin(t * 9) * anda + 3 * math.sin(t * 2.1)
    g.append(f"<path d='M-100 -110 L-112 -52 Q0 -30 112 -52 L100 -110 Z' fill='{c('#3d4a86')}' {ST}/>")
    g.append(f"<path d='M-66 -392 Q-92 -250 {-138 + bal:.0f} -84 Q0 -56 {138 + bal:.0f} -84 Q92 -250 66 -392 Q0 -424 -66 -392 Z' fill='{abrigo}' {ST}/>")
    g.append(f"<path d='M34 -386 Q52 -240 {58 + bal * 0.7:.0f} -72' fill='none' stroke='{osc}' stroke-width='9' stroke-linecap='round'/>")
    for i in range(4):
        g.append(f"<circle cx='{66 + i * 3 + bal * 0.15 * i:.0f}' cy='{-318 + i * 56}' r='11' fill='{c('#ffd24a')}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<path d='M-86 -196 Q-52 -180 -18 -190 L-22 -160 Q-54 -150 -92 -166 Z' fill='{osc}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # cabeza
    g.append(f"<g transform='rotate({p['head']:.2f} 0 -400)'>")
    # rizos de la nuca
    for x, y, r in ((-78, -432, 30), (-94, -474, 32), (-58, -404, 26)):
        g.append(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c('#d9dbe6')}' stroke='{INK}' stroke-width='8'/>")
    g.append(f"<path d='M-88 -486 C-92 -400 -44 -386 6 -386 C70 -386 98 -424 96 -484 C94 -560 -84 -566 -88 -486 Z' fill='{c('#f7cda8')}' {ST}/>")
    # oreja con pendiente
    g.append(f"<path d='M-52 -478 q-26 -10 -26 14 q2 26 28 18' fill='{c('#f0bd94')}' stroke='{INK}' stroke-width='6'/><circle cx='-62' cy='-432' r='7' fill='{c('#ffd24a')}' stroke='{INK}' stroke-width='4'/>")
    # mofletes
    pr = 24 + 20 * puff
    g.append(f"<circle cx='{26 + 4 * puff:.0f}' cy='-434' r='{pr:.1f}' fill='{mix('#f58f86', '#f2605c', puff)}' opacity='{0.75 + 0.2 * puff:.2f}'/>")
    if puff > 0.15:
        g.append(f"<path d='M{26 - pr:.0f} -430 A{pr:.0f} {pr:.0f} 0 0 0 {26 + pr * 0.8:.0f} {-434 + pr * 0.7:.0f}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' opacity='{min(1, puff * 1.5):.2f}'/>")
    # ojos
    bl = parpadeo(t, (0.9, 2.9, 4.4, 9.3)); apretar = clamp((puff - 0.62) * 4) if t < 6.52 else 0
    ly = -5 * seg(t, 2.3, 3.0); lx = 5
    for ex, r in ((6, 22), (62, 20)):
        if apretar > 0.5:
            g.append(f"<path d='M{ex - 16} -486 L{ex + 12} -474 L{ex - 16} -462' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>")
        else:
            g.append(f"<g transform='translate({ex},-476) scale(1,{bl:.2f})'><ellipse rx='{r}' ry='{r + 4}' fill='#fff' stroke='{INK}' stroke-width='6'/>"
                     f"<circle cx='{lx}' cy='{ly:.1f}' r='13' fill='#3a241a'/><circle cx='{lx - 4}' cy='{ly - 5:.1f}' r='5' fill='#fff'/></g>")
    # nariz y boca
    g.append(f"<path d='M84 -478 Q124 -472 112 -450 Q100 -438 80 -448' fill='{c('#f2a489')}' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/>")
    if k > 0.7:
        g.append(f"<circle cx='82' cy='-424' r='12' fill='{c('#c4574e')}' stroke='{INK}' stroke-width='6'/>")
    else:
        ab = 12 * seg(t, 8.6, 8.8)
        g.append(f"<path d='M34 -418 Q62 {-396 + ab:.0f} 86 -424 Q62 {-408 - ab * 0.2:.0f} 34 -418 Z' fill='#8c2a2e' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # sombrero de campana (cloché)
    g.append(f"<path d='M-86 -498 C-104 -624 90 -640 100 -506 Z' fill='{c('#f2b233')}' {ST}/>")
    g.append(f"<path d='M-92 -528 Q0 -568 100 -534 L104 -504 Q0 -536 -92 -496 Z' fill='{c('#7a3f9d')}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<path d='M-108 -494 Q0 -544 122 -506 Q128 -490 112 -488 Q0 -520 -100 -474 Q-116 -482 -108 -494 Z' fill='{c('#f2b233')}' {ST}/>")
    g.append(f"<g transform='translate(-34,-536) rotate({6 * math.sin(t * 3):.1f})'>" + "".join(
        f"<ellipse cx='0' cy='-17' rx='11' ry='15' fill='{c('#ff8fb1')}' stroke='{INK}' stroke-width='5' transform='rotate({q})'/>" for q in range(0, 360, 72))
        + f"<circle r='10' fill='{c('#ffe27a')}' stroke='{INK}' stroke-width='5'/></g>")
    g.append("</g>")
    # bufanda
    vien = 8 * math.sin(t * 4)
    g.append(f"<path d='M-60 -386 Q{-120 + vien:.0f} -350 {-134 + vien:.0f} -276 L{-92 + vien:.0f} -268 Q-78 -330 -30 -364 Z' fill='{buf}' {ST}/>")
    g.append(f"<path d='M{-128 + vien:.0f} -304 L{-88 + vien:.0f} -296' stroke='{c('#ffe9a8')}' stroke-width='10'/>")
    g.append(f"<path d='M-78 -402 Q0 -366 78 -404 Q92 -382 78 -364 Q0 -330 -78 -362 Q-94 -382 -78 -402 Z' fill='{buf}' {ST}/>")
    g.append(f"<path d='M-30 -386 L-34 -348 M26 -386 L30 -350' stroke='{c('#ffe9a8')}' stroke-width='10'/>")
    # tubo
    g.append(f"<g transform='translate({p['x0']:.1f},{p['y0']:.1f}) rotate({p['ang']:.1f})'><rect x='0' y='-13' width='{LARGO}' height='26' rx='8' fill='{c('#d99a4e')}' {ST}/>"
             f"<path d='M14 -4 L{LARGO - 20} -4' stroke='{c('#f7cf8e')}' stroke-width='6' stroke-linecap='round'/>"
             f"<rect x='{LARGO - 26}' y='-18' width='30' height='36' rx='8' fill='{c('#8b5a2b')}' {ST}/><rect x='78' y='-14' width='14' height='28' fill='{c('#8b5a2b')}' stroke='{INK}' stroke-width='5'/></g>")
    # brazo de delante (sujeta el tubo) y mano que saluda
    h1x, h1y = p["x0"] + (62 + 44 * k) * math.cos(a), p["y0"] + (62 + 44 * k) * math.sin(a)
    if not detras:
        ox, oy = lerp(bx, -158 + 22 * math.sin(t * 11), sal), lerp(by, -560, sal)
        g.append(brazo(-52, -350, ox, oy, lerp(-118, -200, sal), lerp(-300, -400, sal), abrigo))
        g.append(brazo(46, -346, h1x, h1y, 70, -256, abrigo))
    else:
        g.append(brazo(-34, -340, h1x, h1y - 2, 40, -262, abrigo))
    g.append("</g>")
    return "".join(g)


# ---------- casa ----------
def dormilon(t, luz):
    """Dormilón de gorro: dormido en la almohada; en la revelación salta y saluda."""
    d = seg(t, 6.86, 7.1)
    c = lambda col: tono(col, max(luz, d), 0.42)
    cx = VX + VW / 2
    y = lerp(VY + 172 + 5 * math.sin(t * 2.4), VY + 138 - 30 * math.sin(math.pi * seg(t, 6.86, 7.3)), d)
    a = lerp(-74, 4 * math.sin(t * 5), d)
    g = []
    # almohada y manta
    g.append(f"<rect x='{VX + 18}' y='{VY + 168}' width='130' height='78' rx='30' fill='{c('#ffffff')}' stroke='{INK}' stroke-width='7'/>")
    if d > 0.05:   # pijama
        g.append(f"<path d='M{cx - 78} {VY + VH + 10} Q{cx - 74} {y + 62:.0f} {cx} {y + 58:.0f} Q{cx + 74} {y + 62:.0f} {cx + 78} {VY + VH + 10} Z' fill='#7cc4f2' stroke='{INK}' stroke-width='8'/>"
                 f"<path d='M{cx - 34} {y + 72:.0f} L{cx - 40} {VY + VH} M{cx + 34} {y + 72:.0f} L{cx + 40} {VY + VH} M{cx} {y + 70:.0f} L{cx} {VY + VH}' stroke='#fff' stroke-width='9'/>")
        wx, wy = cx + 88 + 10 * math.sin(t * 13), y + 6
        g.append(f"<path d='M{cx + 56} {VY + VH - 6} Q{cx + 98} {y + 78:.0f} {wx:.0f} {wy + 18:.0f}' fill='none' stroke='{INK}' stroke-width='38' stroke-linecap='round'/>"
                 f"<path d='M{cx + 56} {VY + VH - 6} Q{cx + 98} {y + 78:.0f} {wx:.0f} {wy + 18:.0f}' fill='none' stroke='#7cc4f2' stroke-width='22' stroke-linecap='round'/>"
                 f"<circle cx='{wx:.0f}' cy='{wy:.0f}' r='18' fill='#f7cda8' stroke='{INK}' stroke-width='6'/>")
    hx = lerp(VX + 96, cx - 6, d)
    g.append(f"<g transform='translate({hx:.1f},{y:.1f}) rotate({a:.1f})'>")
    g.append(f"<circle r='58' fill='{c('#f2c096')}' stroke='{INK}' stroke-width='8'/>")
    # gorro de dormir
    ca = 10 * math.sin(t * 3)
    g.append(f"<path d='M-60 -14 Q-52 -74 6 -78 Q74 -92 {92 + ca * 0.4:.0f} {-30 + ca:.0f} Q58 -52 58 -14 Q0 -44 -60 -14 Z' fill='{c('#4f7fe0')}' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
             f"<path d='M-66 -8 Q0 -46 66 -8' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round'/><path d='M-66 -8 Q0 -46 66 -8' fill='none' stroke='{c('#ffffff')}' stroke-width='12' stroke-linecap='round'/>"
             f"<circle cx='{92 + ca * 0.4:.0f}' cy='{-24 + ca:.0f}' r='15' fill='{c('#ffffff')}' stroke='{INK}' stroke-width='6'/>")
    if d < 0.5:
        g.append(f"<path d='M-32 6 q12 12 24 0 M10 6 q12 12 24 0' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/><ellipse cx='4' cy='34' rx='9' ry='{8 + 3 * math.sin(t * 2.4):.1f}' fill='#8c2a2e' stroke='{INK}' stroke-width='5'/>")
    else:
        susto = 1 - seg(t, 7.7, 7.9); b = parpadeo(t, (8.3, 9.4))
        for ex in (-22, 22):
            g.append(f"<g transform='translate({ex},6) scale(1,{b:.2f})'><circle r='{15 + 3 * susto:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/><circle cx='-3' cy='2' r='7' fill='{INK}'/></g>")
        g.append(f"<ellipse cx='0' cy='38' rx='11' ry='13' fill='#8c2a2e' stroke='{INK}' stroke-width='5'/>" if susto > 0.5 else
                 f"<path d='M-20 30 Q0 54 20 30 Z' fill='#8c2a2e' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g.append("</g>")
    if d < 0.3:   # manta y pompa de ronquido
        g.append(f"<path d='M{VX - 5} {VY + VH + 5} L{VX - 5} {VY + 236} Q{VX + 90} {VY + 218} {VX + 140} {VY + 196 + 5 * math.sin(t * 2.4):.0f} Q{VX + 200} {VY + 170 + 7 * math.sin(t * 2.4):.0f} {VX + VW + 5} {VY + 188} L{VX + VW + 5} {VY + VH + 5} Z' fill='{c('#e2683c')}' stroke='{INK}' stroke-width='8'/>")
        r = 15 + 13 * (0.5 + 0.5 * math.sin(t * 2.4))
        g.append(f"<circle cx='{VX + 152 + r * 0.7:.1f}' cy='{VY + 150 - r * 0.5:.1f}' r='{r:.1f}' fill='#bfe6ff' fill-opacity='0.55' stroke='{INK}' stroke-width='5'/><circle cx='{VX + 148 + r * 0.7:.1f}' cy='{VY + 144 - r * 0.6:.1f}' r='4' fill='#fff'/>")
    return "".join(g)


def casa(t, luz):
    c = lambda col, k=0.5: tono(col, luz, k)
    on = seg(t, 6.84, 6.98)
    s = []
    # tejado, chimenea y humo
    for i in range(4):
        u = ((t * 0.28 + i / 4) % 1)
        s.append(f"<circle cx='{1000 + 34 * math.sin(u * 5 + i):.0f}' cy='{846 - 190 * u:.0f}' r='{14 + 30 * u:.0f}' fill='{c('#e9e4ee')}' opacity='{0.42 * (1 - u):.2f}'/>")
    s.append(f"<rect x='962' y='856' width='78' height='100' fill='{c('#a4553c')}' {ST}/><rect x='950' y='842' width='102' height='26' rx='6' fill='{c('#c27a55')}' {ST}/>")
    s.append(f"<path d='M560 966 L632 912 L1140 912 L1140 966 Z' fill='{c('#5d5f86')}' {ST}/>")
    for x in range(650, 1100, 62):
        s.append(f"<path d='M{x} 916 L{x - 18} 962' stroke='{INK}' stroke-width='5' opacity='0.45'/>")
    # fachada de ladrillo
    s.append(f"<rect x='592' y='962' width='540' height='804' fill='{c('#c96f4a')}' {ST}/>")
    for j, y in enumerate(range(1000, 1750, 46)):
        for x in range(612 + (j % 2) * 52, 1080, 156):
            if VX - 40 < x + 30 < VX + VW + 20 and VY - 40 < y < VY + VH + 60: continue
            if x + 60 > 812 and y > 1360: continue
            if x < 780 and y > 1400 and y < 1650: continue
            s.append(f"<rect x='{x}' y='{y}' width='58' height='24' rx='5' fill='{c('#b05a3a')}'/>")
    # ventana
    s.append(f"<clipPath id='cv'><rect x='{VX}' y='{VY}' width='{VW}' height='{VH}'/></clipPath>")
    if on > 0:
        s.append(f"<circle cx='{VX + VW / 2}' cy='{VY + VH / 2}' r='{330 * on * (1 + 0.03 * math.sin(t * 6)):.0f}' fill='url(#lampara)'/>")
    s.append(f"<rect x='{VX - 18}' y='{VY - 18}' width='{VW + 36}' height='{VH + 36}' rx='8' fill='{c('#fff3dc', 0.3)}' {ST}/>")
    s.append(f"<g clip-path='url(#cv)'><rect x='{VX}' y='{VY}' width='{VW}' height='{VH}' fill='{mix('#2c3b78', '#ffd763', on)}'/>")
    s.append(f"<circle cx='{VX + 190}' cy='{VY + 50}' r='34' fill='{mix('#3a4b8e', '#ffeaa0', on)}'/>")
    s.append(dormilon(t, luz))
    for sgn, x in ((1, VX), (-1, VX + VW)):   # cortinas
        o = 4 * math.sin(t * 2 + sgn)
        s.append(f"<path d='M{x} {VY} L{x + sgn * 70} {VY} Q{x + sgn * (54 + o):.0f} {VY + 70} {x} {VY + 108} Z' fill='{mix(c('#e0637c'), '#f2718a', on)}' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<path d='M{VX + 20} {VY + 120} L{VX + 66} {VY + 74} M{VX + 26} {VY + 150} L{VX + 92} {VY + 84}' stroke='#fff' stroke-width='7' stroke-linecap='round' opacity='0.3'/>")
    s.append("</g>")
    s.append(f"<rect x='{VX}' y='{VY}' width='{VW}' height='{VH}' fill='none' stroke='{INK}' stroke-width='7'/>")
    s.append(f"<path d='M{VX} {VY + 74} H{VX + VW}' stroke='{INK}' stroke-width='18'/><path d='M{VX + 3} {VY + 74} H{VX + VW - 3}' stroke='{c('#fff3dc', 0.3)}' stroke-width='8'/>")
    s.append(f"<rect x='{VX - 36}' y='{VY + VH + 10}' width='{VW + 72}' height='30' rx='8' fill='{c('#f4e3c4', 0.35)}' {ST}/>")
    s.append(f"<path d='M{VX - 32} {VY + VH + 14} Q{VX + 20} {VY + VH - 8} {VX + 80} {VY + VH + 10} Q{VX + 170} {VY + VH - 10} {VX + VW + 32} {VY + VH + 14} Z' fill='{c('#ffffff', 0.25)}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # puerta y ventanuco de abajo
    s.append(f"<rect x='822' y='1386' width='216' height='380' rx='10' fill='{c('#f4e3c4', 0.35)}' {ST}/><path d='M846 1766 V1470 Q930 1370 1014 1470 V1766 Z' fill='{c('#2e8b7a')}' {ST}/>")
    s.append(f"<rect x='874' y='1520' width='112' height='84' rx='8' fill='{c('#24705f')}' stroke='{INK}' stroke-width='6'/><rect x='874' y='1636' width='112' height='90' rx='8' fill='{c('#24705f')}' stroke='{INK}' stroke-width='6'/><circle cx='1000' cy='1622' r='11' fill='{c('#ffd24a')}' stroke='{INK}' stroke-width='5'/>")
    s.append(f"<rect x='804' y='1750' width='252' height='34' rx='8' fill='{c('#b9b3bd')}' {ST}/>")
    s.append(f"<rect x='628' y='1420' width='140' height='200' rx='8' fill='{c('#fff3dc', 0.3)}' {ST}/><rect x='644' y='1436' width='108' height='168' fill='{c('#40528f', 0.4)}' stroke='{INK}' stroke-width='6'/><path d='M698 1436 V1604 M644 1520 H752' stroke='{INK}' stroke-width='7'/>")
    return "".join(s)


def gato(t, luz):
    """Gato en el escalón: duerme hecho un ovillo y levanta la cabeza con el ruido."""
    d = seg(t, 6.9, 7.15); c = lambda col: tono(col, luz, 0.35)
    r = 3 * math.sin(t * 2.4)
    g = [f"<g transform='translate(700,1782)'><path d='M54 -14 Q{100 + 10 * math.sin(t * 2):.0f} -8 {96 + 16 * math.sin(t * 2):.0f} -62' fill='none' stroke='{INK}' stroke-width='32' stroke-linecap='round'/><path d='M54 -14 Q{100 + 10 * math.sin(t * 2):.0f} -8 {96 + 16 * math.sin(t * 2):.0f} -62' fill='none' stroke='{c('#8d8fa6')}' stroke-width='16' stroke-linecap='round'/>",
         f"<path d='M-78 0 Q-84 {-78 + r:.0f} 0 {-86 + r:.0f} Q78 {-80 + r:.0f} 76 0 Z' fill='{c('#8d8fa6')}' {ST}/>",
         f"<g transform='translate(-56,{lerp(-34, -92, d):.1f}) rotate({lerp(-12, 6 * math.sin(t * 4), d):.1f})'>",
         f"<path d='M-46 -14 L-44 -62 L-14 -40 L14 -40 L44 -62 L46 -14 Q44 34 0 34 Q-44 34 -46 -14 Z' fill='{c('#a5a7bd')}' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"]
    if d < 0.5: g.append(f"<path d='M-30 -4 q10 9 20 0 M10 -4 q10 9 20 0' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    else:
        for x in (-19, 19): g.append(f"<circle cx='{x}' cy='-4' r='13' fill='#ffe27a' stroke='{INK}' stroke-width='5'/><ellipse cx='{x + 2}' cy='-5' rx='4.5' ry='9' fill='{INK}'/>")
    g.append(f"<path d='M-6 12 L6 12 L0 19 Z' fill='#ff9aa8' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/></g></g>")
    return "".join(g)


# ---------- guisantes ----------
def guisante(x, y, r, giro=0):
    return (f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='#7ddb35' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M{x - r * 0.55:.1f} {y + r * 0.35:.1f} Q{x:.1f} {y + r * 0.85:.1f} {x + r * 0.55:.1f} {y + r * 0.35:.1f}' fill='none' stroke='#4fa51e' stroke-width='5' stroke-linecap='round'/>"
            f"<circle cx='{x - r * 0.32:.1f}' cy='{y - r * 0.36:.1f}' r='{r * 0.27:.1f}' fill='#eaffc4'/>")


def guisantes(t):
    s = []
    for i, d in enumerate(DISPAROS):
        if t < d: continue
        mx, my = boca_tubo(d + 0.001)
        tx, ty = VX + 14 + 16 * (i % 3), VY + 104 + 30 * ((i * 2) % 3)
        u = (t - d) / VUELO
        if u < 1:
            x, y = lerp(mx, tx, u), lerp(my, ty, u) - 4 * 46 * u * (1 - u)
            for j in range(1, 5):
                v = u - 0.09 * j
                if v > 0: s.append(f"<circle cx='{lerp(mx, tx, v):.1f}' cy='{lerp(my, ty, v) - 184 * v * (1 - v):.1f}' r='{18 - 3 * j}' fill='#d8ffa0' opacity='{0.6 - 0.12 * j:.2f}'/>")
            s.append(guisante(x, y, 25))
            if u < 0.5:   # soplido
                s.append("".join(f"<circle cx='{mx + 26 * j + 40 * u:.0f}' cy='{my - 14 * j + (-1) ** j * 14:.0f}' r='{12 + 16 * u:.0f}' fill='#fff' opacity='{0.7 * (1 - 2 * u):.2f}'/>" for j in range(3)))
            continue
        # rebote y caída
        tt = t - d - VUELO; x, y = tx, ty; vx, vy = -70 - 48 * ((i * 2) % 5) / 2, -330.0; suelo = 1800 + 15 * ((i * 3) % 4)
        for _ in range(int(tt * 240)):
            vy += 2100 / 240; x += vx / 240; y += vy / 240
            if y > suelo: y = suelo; vy *= -0.5; vx *= 0.72
            if abs(vy) < 30 and y >= suelo - 1: vy = 0; vx *= 0.96
        if tt < 0.22:   # estrella de golpe
            r = 34 + 210 * tt; o = 1 - tt / 0.22
            s.append(f"<g transform='translate({tx},{ty})' opacity='{o:.2f}'>" + "".join(
                f"<path d='M{r * 0.55:.0f} 0 L{r * 1.25:.0f} 0' stroke='#fff' stroke-width='11' stroke-linecap='round' transform='rotate({q})'/>" for q in range(0, 360, 45)) + "</g>")
        s.append(guisante(x, y, 25))
    return "".join(s)


# ---------- fondo ----------
def fondo(t, luz):
    c = lambda col, k=0.6: tono(col, luz, k)
    s = [f"<rect x='-60' y='-60' width='{W + 120}' height='{H + 120}' fill='url(#cielo)'/>"]
    for x, y, r, ph in STARS:
        o = (1 - luz) * (0.5 + 0.5 * math.sin(t * 2.6 + ph))
        if o > 0.03: s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{o:.2f}'/>")
    # luna y sol naciente
    s.append(f"<g opacity='{1 - luz:.2f}'><circle cx='880' cy='300' r='150' fill='#fff6d0' opacity='0.12'/><path d='M905 232 A72 72 0 1 0 948 336 A58 58 0 1 1 905 232 Z' fill='#fff2b8' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    if luz > 0.01:
        sy = lerp(1420, 1170, luz)
        s.append(f"<circle cx='455' cy='{sy:.0f}' r='520' fill='url(#sol)'/>")
        s.append(f"<circle cx='455' cy='{sy:.0f}' r='92' fill='#ffdf6b' stroke='{INK}' stroke-width='{LW}'/>")
    # nubes
    for i, (x, y, e) in enumerate(((120, 860, 1.1), (560, 800, 0.75))):
        dx = (t * 10 + i * 40)
        s.append(f"<path transform='translate({x + dx - 100:.0f},{y}) scale({e})' d='M0 50 Q-6 14 40 16 Q60 -26 108 -8 Q150 -26 168 14 Q212 14 206 50 Z' fill='{mix('#37458c', '#ffe3d0', luz)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round' opacity='0.95'/>")
    # fábrica y casas lejanas
    lej = mix("#28346f", "#b77f96", luz)
    for i in range(4):
        u = (t * 0.2 + i / 4) % 1
        s.append(f"<circle cx='{318 + 90 * u:.0f}' cy='{1098 - 150 * u:.0f}' r='{16 + 32 * u:.0f}' fill='{mix('#56629f', '#ffeadf', luz)}' opacity='{0.6 * (1 - u):.2f}'/>")
    s.append(f"<path d='M290 1430 L298 1106 L340 1106 L348 1430 Z' fill='{lej}' {ST}/>")
    s.append(f"<path d='M-30 1500 L-30 1290 L40 1226 L110 1290 L110 1262 L180 1200 L250 1262 L250 1330 L330 1266 L410 1330 L410 1300 L490 1240 L570 1300 L620 1300 L620 1780 L-30 1780 Z' fill='{lej}' {ST}/>")
    for x, y in ((24, 1330), (150, 1306), (206, 1306), (300, 1376), (366, 1376), (462, 1346), (520, 1346)):
        s.append(f"<rect x='{x}' y='{y}' width='30' height='42' rx='4' fill='{mix('#1d2757', '#ffd98a', luz)}' stroke='{INK}' stroke-width='5'/>")
    # suelo: acera y adoquines con nieve
    s.append(f"<rect x='-60' y='1758' width='1200' height='240' fill='{c('#9a93a6', 0.5)}' {ST}/>")
    s.append(f"<path d='M-60 1758 Q100 1738 260 1756 T600 1750 L600 1774 Q300 1784 -60 1776 Z' fill='{c('#ffffff', 0.3)}' stroke='{INK}' stroke-width='6'/>")
    for j, y in enumerate((1800, 1846, 1892)):
        for x in range(-30 - 45 * (j % 2), 1100, 104):
            s.append(f"<rect x='{x}' y='{y}' width='84' height='32' rx='13' fill='{c('#b4adbf', 0.5)}' stroke='{INK}' stroke-width='4' stroke-opacity='0.35'/>")
    # farola de gas
    s.append(f"<g transform='translate(66,0)'><rect x='-10' y='1220' width='20' height='580' fill='{c('#3c4560', 0.3)}' {ST}/><rect x='-28' y='1770' width='56' height='40' rx='8' fill='{c('#3c4560', 0.3)}' {ST}/>"
             f"<circle cx='0' cy='1160' r='{(230 + 8 * math.sin(t * 7)):.0f}' fill='url(#farol)' opacity='{1 - 0.75 * luz:.2f}'/>"
             f"<path d='M-32 1220 L-46 1112 L46 1112 L32 1220 Z' fill='{mix('#ffe58a', '#fff3cf', luz)}' {ST}/><path d='M-54 1114 L0 1068 L54 1114 Z' fill='{c('#3c4560', 0.3)}' {ST}/>"
             f"<path d='M0 1206 Q-16 {1180 + 3 * math.sin(t * 9):.0f} 0 {1146 + 5 * math.sin(t * 11):.0f} Q16 1180 0 1206 Z' fill='#ff9d2e'/></g>")
    return "".join(s)


def frame(t):
    luz = seg(t, 6.85, 7.7)
    top, mid, low = mix("#141b4d", "#5aa9e6", luz), mix("#26327a", "#ffb59a", luz), mix("#46509a", "#ffd98f", luz)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>",
         f"<linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.45' stop-color='{mid}'/><stop offset='0.75' stop-color='{low}'/></linearGradient>",
         "<radialGradient id='farol'><stop offset='0' stop-color='#ffe9a0' stop-opacity='0.8'/><stop offset='1' stop-color='#ffc65a' stop-opacity='0'/></radialGradient>",
         "<radialGradient id='lampara'><stop offset='0.3' stop-color='#fff0a8' stop-opacity='0.9'/><stop offset='1' stop-color='#ffd050' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='sol'><stop offset='0' stop-color='#fff2b0' stop-opacity='{0.95 * luz:.2f}'/><stop offset='1' stop-color='#ffb070' stop-opacity='0'/></radialGradient></defs>"]
    e = [fondo(t, luz), casa(t, luz), gato(t, luz), senora(t, luz), guisantes(t)]
    for x, y, r, v, ph in COPOS:
        yy = (y + t * v) % (H + 40) - 20
        e.append(f"<circle cx='{x + 18 * math.sin(t * 1.3 + ph):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fff' opacity='0.7'/>")
    z = 1 + 0.03 * seg(t, 4.6, 6.5) + 0.07 * seg(t, 6.7, 7.2) + 0.02 * seg(t, 7.2, 10)
    tem = 5 * math.sin(t * 60) * math.exp(-(t - 6.8) * 9) if t > 6.8 else 0
    s.append(f"<g transform='translate({tem:.1f},0)'>" + zoom(560, 1330, z, "".join(e)) + "</g></svg>")
    return "".join(s)
