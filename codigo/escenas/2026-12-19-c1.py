"""Cangrejos ermitaños: hacen cola por tamaños junto a una concha grande y se mudan EN CADENA.

Un cangrejo pequeño con una concha que le aprieta; llega rodando una concha enorme; aparecen dos
cangrejos más grandes y se ponen en fila de mayor a menor; en la REVELACION cada uno salta a la
concha que deja libre el de delante (el grande a la concha nueva), con destellos y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.2   # empieza la mudanza en cadena: golpe musical
MUSICA = 2

rng = np.random.default_rng(19)
GRAINS = [(rng.uniform(0, W), rng.uniform(1260, 1920), rng.uniform(3, 7)) for _ in range(90)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(80, 230), rng.uniform(8, 16)) for _ in range(14)]
PEBBLES = [(90, 1830, 26), (1000, 1860, 34), (640, 1880, 22), (420, 1790, 16), (980, 1700, 18)]

# conchas: centro x, suelo y, escala
SHELLS = {
    "E": (330, 1800, 1.50),   # concha nueva (enorme)
    "B": (610, 1680, 1.20),   # concha del grande
    "M": (815, 1575, 0.94),   # concha del mediano
    "S": (965, 1490, 0.66),   # concha del pequeño (le aprieta)
}
SHELL_COL = {"E": ("#f7e3c4", "#d9894a"), "B": ("#f3d1e0", "#c0608f"),
             "M": ("#d8ecf7", "#4f93c4"), "S": ("#fff0a8", "#d8a21e")}


def aperture(x, gy, s):
    """Punto de la boca de la concha (donde asoma el cangrejo)."""
    return x - 62 * s, gy - 50 * s


def shell(x, gy, s, key, rot=0.0):
    c1, c2 = SHELL_COL[key]
    cy = gy - 70 * s
    g = [f"<g transform='translate({x:.1f},{cy:.1f}) rotate({rot:.1f}) scale({s:.3f})'>"]
    g.append("<ellipse cx='10' cy='72' rx='110' ry='14' fill='#000' opacity='0.18'/>")
    body = "M-95 25 C-105 -45 -10 -88 55 -70 L128 -102 C120 -60 112 -25 98 8 C80 62 -45 82 -95 25 Z"
    g.append(f"<path d='{body}' fill='{c1}' stroke='{INK}' stroke-width='{LW / s * 0.8:.1f}' stroke-linejoin='round'/>")
    # vueltas de la espiral y rayas
    sw = 6 / s * 0.8
    g.append(f"<path d='M55 -70 C78 -45 92 -20 98 8' fill='none' stroke='{INK}' stroke-width='{sw:.1f}'/>")
    g.append(f"<path d='M92 -86 C104 -70 112 -52 114 -36' fill='none' stroke='{INK}' stroke-width='{sw:.1f}'/>")
    for k in (-50, -15, 20):
        g.append(f"<path d='M{k - 10} -62 C{k + 15} -30 {k + 22} 10 {k + 10} 55' fill='none' stroke='{c2}' stroke-width='{14:.0f}' stroke-linecap='round' opacity='0.85'/>")
    g.append(f"<path d='M70 -60 L84 -25' stroke='{c2}' stroke-width='10' stroke-linecap='round'/>")
    # boca
    g.append(f"<ellipse cx='-62' cy='20' rx='34' ry='44' fill='#7a3a4a' stroke='{INK}' stroke-width='{sw:.1f}'/>")
    g.append(f"<ellipse cx='-58' cy='22' rx='20' ry='30' fill='#4a1f2a'/>")
    g.append("</g>")
    return "".join(g)


def crab(ax, ay, s, gy, t, ph=0.0, walk=False, jump=0.0, look=0.0, happy=0.0, squeeze=False):
    """Cangrejo ermitaño original mirando a la izquierda; (ax, ay) = boca de su concha."""
    gl = (gy - ay) / s            # suelo en coordenadas locales
    blink = 0.12 if ((t + ph) % 2.9) < 0.12 else 1.0
    sw = 2 * math.sin((t + ph) * (16 if walk else 2.4))
    bob = (4 * abs(math.sin((t + ph) * 16)) if walk else 1.5 * math.sin((t + ph) * 3)) + happy * 8 * abs(math.sin(t * 7 + ph))
    g = [f"<g transform='translate({ax:.1f},{ay - bob:.1f}) scale({s:.3f})'>"]
    lw = LW / s * 0.85
    if jump > 0:
        # abdomen blando y enroscado (solo se ve al cambiar de concha)
        g.append(f"<path d='M-5 -18 C55 -40 92 8 62 42 C40 64 8 48 18 22 C24 8 40 14 36 26' fill='#f7b2b0' stroke='{INK}' stroke-width='{lw:.1f}' stroke-linejoin='round' stroke-linecap='round'/>")
    # patas (3 visibles)
    for i, hx in enumerate((-20, -42, -64)):
        wob = 10 * math.sin((t + ph) * 18 + i * 2.1) if walk else 0
        kx, ky = hx - 22 + wob * 0.5, min(gl * 0.35, 30) - 8
        fx, fy = hx - 30 + wob, gl if jump == 0 else gl * 0.55
        d = f"M{hx} 14 L{kx:.1f} {ky:.1f} L{fx:.1f} {fy:.1f}"
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{17:.0f}' stroke-linecap='round' stroke-linejoin='round'/>")
        g.append(f"<path d='{d}' fill='none' stroke='#e2552c' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>")
    # antenas
    for bx, ex, ey, k in ((-50, -128, -112, 0), (-40, -105, -128, 1)):
        a = 8 * math.sin((t + ph) * 3.3 + k)
        g.append(f"<path d='M{bx} -28 Q{(bx + ex) / 2 - 10:.0f} {-90 + a:.1f} {ex + a:.1f} {ey:.1f}' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    # cuerpo (cefalotórax)
    g.append(f"<ellipse cx='-32' cy='0' rx='44' ry='32' fill='#f06a3a' stroke='{INK}' stroke-width='{lw:.1f}'/>")
    g.append("<ellipse cx='-42' cy='-10' rx='16' ry='8' fill='#ffb08a' opacity='0.8'/>")
    # pinza pequeña
    g.append(f"<ellipse cx='-86' cy='-6' rx='24' ry='15' fill='#f06a3a' stroke='{INK}' stroke-width='{lw * 0.8:.1f}' transform='rotate(-15 -86 -6)'/>")
    # pinza grande morada (abre y cierra)
    op = 6 + 6 * math.sin((t + ph) * 4) + happy * 10 * abs(math.sin(t * 6))
    g.append(f"<g transform='translate(-98,26) rotate({-sw * 2:.1f})'>"
             f"<path d='M10 -22 C-30 -30 -58 -10 -56 8 C-54 26 -20 30 14 22 Z' fill='#7a4cc0' stroke='{INK}' stroke-width='{lw:.1f}' stroke-linejoin='round'/>"
             f"<path d='M-50 4 C-70 {-2 - op:.1f} -78 {-14 - op:.1f} -64 {-20 - op:.1f} C-56 {-14 - op:.1f} -50 -8 -44 -6 Z' fill='#9a6fe0' stroke='{INK}' stroke-width='{lw * 0.7:.1f}' stroke-linejoin='round'/>"
             f"<ellipse cx='-22' cy='-6' rx='10' ry='5' fill='#c6a6ff' opacity='0.7'/></g>")
    # tallos y ojos
    for bx, ex, ey in ((-50, -62, -84), (-30, -26, -88)):
        g.append(f"<path d='M{bx} -22 L{ex} {ey}' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>")
        g.append(f"<path d='M{bx} -22 L{ex} {ey}' stroke='#f3a43c' stroke-width='6' stroke-linecap='round'/>")
        g.append(f"<g transform='translate({ex},{ey}) scale(1,{blink})'>"
                 f"<circle r='17' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                 f"<circle cx='{-5 - 4 * look:.1f}' cy='1' r='9' fill='{INK}'/>"
                 f"<circle cx='{-8 - 4 * look:.1f}' cy='-3' r='3.5' fill='#fff'/></g>")
    if squeeze:
        # gotitas de sudor: le aprieta la concha
        for k, (dx, dy) in enumerate(((10, -70), (25, -50))):
            yy = dy + 30 * (((t * 1.4) + k * 0.5) % 1)
            g.append(f"<path d='M{dx} {yy:.1f} q-8 14 0 18 q8 -4 0 -18 Z' fill='#8fd8ff' stroke='{INK}' stroke-width='3'/>")
    g.append("</g>")
    return "".join(g)


def jump_pos(a, b, k, h):
    return lerp(a[0], b[0], k), lerp(a[1], b[1], k) - h * math.sin(math.pi * k)


def frame(t):
    rev = seg(t, 7.2, 8.0)
    glow = seg(t, 7.2, 7.6)
    fade = 1 - 0.4 * seg(t, 8.6, 10)
    # cielo: mediodía tropical -> dorado en la revelación
    f1, f2 = seg(t, 7.2, 7.36), seg(t, 7.36, 7.7)   # destello blanco y luego cielo dorado
    top = mix(mix("#4fb4ee", "#fff8e8", f1), "#ff8f7a", f2); low = mix(mix("#bfe9ff", "#fffdf2", f1), "#ffe9a8", f2)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='%d' height='%d' viewBox='0 0 %d %d'>" % (W, H, W, H), "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{mix('#1f8fd0', '#3a7fc0', glow)}'/><stop offset='1' stop-color='{mix('#3fd0d8', '#7fe0d0', glow)}'/></linearGradient>",
         f"<radialGradient id='burst'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95 * glow:.3f}'/><stop offset='0.5' stop-color='#ffd76a' stop-opacity='{0.45 * glow:.3f}'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>",
         "</defs>", f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # sol y nubes (arriba, tranquilo)
    s.append(f"<circle cx='860' cy='420' r='{95 + 4 * math.sin(t * 2):.0f}' fill='#fff2a8' stroke='#ffd24a' stroke-width='10' opacity='0.95'/>")
    for i, (cx, cy, sc) in enumerate(((150, 330, 1.2), (620, 610, 0.9), (980, 820, 1.0))):
        dx = (t * (10 + 5 * i)) % 1400
        x0 = (cx + dx + 200) % 1400 - 250
        s.append(f"<g transform='translate({x0:.0f},{cy}) scale({sc})'><path d='M0 50 Q10 0 70 15 Q100 -30 160 5 Q220 -10 235 50 Z' fill='#ffffff' stroke='{INK}' stroke-width='6' stroke-linejoin='round' opacity='0.95'/></g>")

    # ---------- cámara ----------
    sm_x = lerp(1230, 925, seg(t, 0, 2.2))
    k = seg(t, 2.2, 3.5)
    focus = (sm_x - 60, 1450)
    z0 = lerp(1.6, 1.0, k)
    tx, ty = lerp(560, focus[0], k), lerp(1420, focus[1], k)
    if k >= 1:
        cxr, cyr = 500, 1640
        tx, ty, focus = cxr, cyr, (cxr, cyr)
        z0 = 1 + 0.08 * seg(t, 7.2, 8.2)
    s.append(f"<g transform='translate({tx:.1f},{ty:.1f}) scale({z0:.4f}) translate({-focus[0]:.1f},{-focus[1]:.1f})'>")

    # mar con isla lejana y olas
    s.append(f"<rect x='-1500' y='1040' width='{W + 3000}' height='260' fill='url(#sea)' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M120 1042 Q190 980 260 1000 Q300 960 360 1042 Z' fill='{mix('#3aa06a', '#5a9a5a', glow)}' stroke='{INK}' stroke-width='6'/>")
    for j in range(3):
        yy = 1090 + j * 60
        off = (t * (40 + 15 * j)) % 160
        d = "M-1500 %d " % yy + " ".join(f"q40 -16 80 0 q40 16 80 0" for _ in range(26))
        s.append(f"<path d='{d}' transform='translate({off - 160:.0f},0)' fill='none' stroke='#e9fbff' stroke-width='6' opacity='0.7'/>")
    # arena
    sand = mix("#f6d98e", "#ffd98a", glow); wet = mix("#e2b866", "#e8b860", glow)
    surf = 1265 + 18 * math.sin(t * 1.6)
    s.append(f"<path d='M-1500 1250 L-400 1250 Q300 1225 700 1250 T1500 1245 L2600 1245 L2600 2300 L-1500 2300 Z' fill='{wet}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M-1500 {surf:.0f} L-400 {surf:.0f} Q200 {surf - 25:.0f} 560 {surf - 5:.0f} T1500 {surf - 10:.0f} L2600 {surf - 10:.0f}' fill='none' stroke='#ffffff' stroke-width='12' stroke-linecap='round' opacity='0.85'/>")
    s.append(f"<path d='M-1500 1330 L-400 1330 Q260 1300 640 1325 T1500 1315 L2600 1315 L2600 2300 L-1500 2300 Z' fill='{sand}' stroke='{INK}' stroke-width='{LW}'/>")
    for gx, gy, gr in GRAINS:
        s.append(f"<circle cx='{gx:.0f}' cy='{gy:.0f}' r='{gr:.1f}' fill='#d9a95a' opacity='0.55'/>")
    for px, py, pr in PEBBLES:
        s.append(f"<ellipse cx='{px}' cy='{py}' rx='{pr}' ry='{pr * 0.6:.0f}' fill='#b9a48a' stroke='{INK}' stroke-width='6'/>")
    # estrella de mar decorativa en la arena (pequeña)
    s.append(f"<g transform='translate(110,1420) rotate({8 * math.sin(t):.1f})'><path d='M0 -34 L10 -10 L34 -8 L15 8 L22 32 L0 18 L-22 32 L-15 8 L-34 -8 L-10 -10 Z' fill='#ff8a6a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/></g>")

    # estallido de luz detrás de la fila
    if glow > 0.01:
        s.append(f"<circle cx='600' cy='1640' r='{lerp(200, 800, rev):.0f}' fill='url(#burst)'/>")
        for i in range(16):
            a = i * 22.5 + t * 20
            s.append(f"<path d='M600 1640 L{600 + 900 * math.cos(math.radians(a - 4)):.0f} {1640 + 900 * math.sin(math.radians(a - 4)):.0f} "
                     f"L{600 + 900 * math.cos(math.radians(a + 4)):.0f} {1640 + 900 * math.sin(math.radians(a + 4)):.0f} Z' fill='#fff6c8' opacity='{0.22 * glow * fade:.3f}'/>")

    # ---------- conchas y cangrejos ----------
    # concha enorme: llega rodando desde la izquierda
    ex_ = lerp(-260, SHELLS["E"][0], seg(t, 2.2, 3.7)); erot = lerp(-560, 0, seg(t, 2.2, 3.7))
    e_hop = 24 * abs(math.sin(math.pi * 3 * seg(t, 2.2, 3.7))) * (1 - seg(t, 3.4, 3.7))
    # tiempos de salto (cadena)
    jb = seg(t, 7.20, 7.55); jm = seg(t, 7.38, 7.73); js = seg(t, 7.55, 7.92)
    happy = seg(t, 8.0, 8.3)
    look = seg(t, 3.0, 3.6)

    def ap(key):
        x, gy, sc = SHELLS[key]; return aperture(x, gy, sc)

    # de atrás (y pequeña) hacia delante
    # pequeño en su concha S; luego salta a M
    sx_, sgy, ss = SHELLS["S"]
    if t < 2.2:
        sx_ = sm_x
    squeeze = js == 0
    s_wob = 3 * math.sin(t * 9) if js == 0 else 0
    s.append(shell(sx_, sgy, ss, "S", rot=s_wob))
    # mediano: entra desde el fondo y luego salta a B
    mx, mgy, msc = SHELLS["M"]
    mk = seg(t, 4.6, 6.4)
    m_walk = 0.02 < mk < 0.98
    m_y = lerp(1330, mgy, mk); m_s = lerp(0.6, 1.0, mk)
    # grande
    bx, bgy, bsc = SHELLS["B"]
    bk = seg(t, 3.7, 5.6)
    b_walk = 0.02 < bk < 0.98
    b_y = lerp(1330, bgy, bk); b_s = lerp(0.6, 1.0, bk)

    if mk > 0:
        s.append(shell(mx, m_y, msc * m_s, "M"))
    if bk > 0:
        s.append(shell(bx, b_y, bsc * b_s, "B"))

    # cangrejo pequeño
    if js == 0:
        a = aperture(sx_, sgy, ss)
        s.append(crab(a[0], a[1], 0.74, sgy, t, 0.3, walk=t < 2.2, look=look, squeeze=True))
    elif js < 1:
        a, b = aperture(sx_, sgy, ss), ap("M")
        x, y = jump_pos(a, b, js, 110)
        s.append(crab(x, y, 0.74, lerp(sgy, mgy, js), t, 0.3, jump=1, look=1))
    # cangrejo mediano (en M y luego salta a B)
    if mk > 0 and jm == 0:
        a = aperture(mx, m_y, msc * m_s)
        s.append(crab(a[0], a[1], 0.94 * m_s, m_y, t, 1.1, walk=m_walk, look=1))
    elif 0 < jm < 1:
        a, b = ap("M"), ap("B")
        x, y = jump_pos(a, b, jm, 130)
        s.append(crab(x, y, 0.94, lerp(mgy, bgy, jm), t, 1.1, jump=1, look=1))
    if js >= 1:
        a = ap("M")
        s.append(crab(a[0], a[1], 0.74, mgy, t, 0.3, look=1, happy=happy))
    # cangrejo grande (en B y luego salta a E)
    if bk > 0 and jb == 0:
        a = aperture(bx, b_y, bsc * b_s)
        s.append(crab(a[0], a[1], 1.2 * b_s, b_y, t, 2.0, walk=b_walk, look=1))
    elif 0 < jb < 1:
        a, b = ap("B"), ap("E")
        x, y = jump_pos(a, b, jb, 150)
        s.append(crab(x, y, 1.2, lerp(bgy, SHELLS["E"][1], jb), t, 2.0, jump=1, look=1))
    if jm >= 1:
        a = ap("B")
        s.append(crab(a[0], a[1], 0.94, bgy, t, 1.1, look=1, happy=happy))
    # concha enorme delante
    s.append(shell(ex_, SHELLS["E"][1] - e_hop, SHELLS["E"][2], "E", rot=erot))
    if jb >= 1:
        a = ap("E")
        s.append(crab(a[0], a[1], 1.2, SHELLS["E"][1], t, 2.0, look=0, happy=happy))

    # destellos al aterrizar cada uno
    for key, t0 in (("E", 7.55), ("B", 7.73), ("M", 7.92)):
        kk = clamp((t - t0) / 0.8)
        if 0 < kk < 1:
            x, gy, sc = SHELLS[key]
            cx, cy = x, gy - 80 * sc
            for ang, dist, r in SPARK:
                px = cx + math.cos(ang) * dist * ease(kk) * sc; py = cy + math.sin(ang) * dist * ease(kk) * sc
                rr = r * (1 - kk) * 1.6
                s.append(f"<path d='M{px:.0f} {py - rr:.0f} L{px + rr * 0.3:.0f} {py:.0f} L{px:.0f} {py + rr:.0f} L{px - rr * 0.3:.0f} {py:.0f} Z' fill='#fff7b0' stroke='{INK}' stroke-width='3'/>")
    # corazoncitos flotando al final
    if happy > 0:
        for i, (hx, hy) in enumerate(((260, 1500), (560, 1430), (790, 1360))):
            yy = hy - 120 * ((t - 8.0 + i * 0.2) % 2) / 2
            a_ = clamp(1 - ((t - 8.0 + i * 0.2) % 2) / 2)
            s.append(f"<path d='M{hx} {yy:.0f} c-14 -18 -40 -2 -24 18 l24 22 l24 -22 c16 -20 -10 -36 -24 -18 Z' fill='#ff5a7a' stroke='{INK}' stroke-width='5' opacity='{a_ * happy:.2f}'/>")
    s.append("</g></svg>")
    return "".join(s)
