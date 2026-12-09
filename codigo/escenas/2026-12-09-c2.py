"""2026-12-09-c2 · Química cotidiana: una lata de refresco normal se hunde en el agua y una sin azúcar flota.
La normal lleva unos 39 g de azúcar disuelto, que hace su líquido más denso que el agua
(Harvard Science Demonstrations «Coke Can Buoyancy», Mental Floss, LibreTexts UC Davis).

Dos latas originales con cara (roja con franja amarilla = normal; menta con franja verde azulada =
sin azúcar) caen a un tanque de agua de cristal. Flotan un rato, la roja empieza a hundirse y en la
REVELACION toca el fondo: luz, zoom y «rayos X» que dejan ver los terrones de azúcar de dentro.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.2    # la lata roja toca el fondo y se ilumina: golpe musical
MUSICA = 6

SURF = 1150          # nivel del agua
TX0, TX1, TY0, TY1 = 50, 1030, 1010, 1880   # tanque (exterior)
FONDO = 1800         # arriba de las piedras del fondo
CW, CH = 170, 300    # tamaño de la lata

rng = np.random.default_rng(12)
BUBBLES = [(rng.uniform(110, 970), rng.uniform(0, 1), rng.uniform(6, 15), rng.uniform(60, 130), rng.uniform(0, 6.28)) for _ in range(34)]
PEBBLES = [(x, FONDO + rng.uniform(10, 45), rng.uniform(22, 40), rng.choice(['#d9c7a3', '#c9b48c', '#e6d8b8', '#b9a27a', '#a8c0c9']))
           for x in np.linspace(85, 995, 26)]
TILES = [(x, y) for x in range(0, W + 1, 135) for y in range(0, 1000, 135)]
SPARK = [(rng.uniform(-260, 260), rng.uniform(-260, 260), rng.uniform(8, 18), rng.uniform(0, 6.28)) for _ in range(16)]


def lata(cx, cy, ang, tipo, t, preocupada=0.0, xray=0.0):
    """Lata de refresco original con cara. tipo 'normal' (roja) o 'zero' (menta)."""
    if tipo == "normal":
        body, dark, band, band2 = "#e8423c", "#b92e2a", "#ffd23f", "#ff9f1c"
    else:
        body, dark, band, band2 = "#c9f0e6", "#8fd3c4", "#2fb3a6", "#1f8f86"
    hw, hh = CW / 2, CH / 2
    blink = 0.12 if ((t + (1.1 if tipo == "normal" else 2.4)) % 3.2) < 0.13 else 1.0
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.2f})'>"]
    # cuerpo
    g.append(f"<rect x='{-hw}' y='{-hh}' width='{CW}' height='{CH}' rx='22' fill='{body}' stroke='{INK}' stroke-width='{LW}'/>")
    # sombra lateral
    g.append(f"<rect x='{hw - 40}' y='{-hh + 14}' width='26' height='{CH - 28}' rx='12' fill='{dark}' opacity='0.55'/>")
    # brillo
    g.append(f"<rect x='{-hw + 18}' y='{-hh + 26}' width='16' height='{CH - 60}' rx='8' fill='#fff' opacity='0.45'/>")
    # franja de decoración
    g.append(f"<rect x='{-hw + 4}' y='60' width='{CW - 8}' height='46' fill='{band}'/>")
    g.append(f"<line x1='{-hw + 4}' y1='60' x2='{hw - 4}' y2='60' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<line x1='{-hw + 4}' y1='106' x2='{hw - 4}' y2='106' stroke='{INK}' stroke-width='5'/>")
    for i, bx in enumerate((-50, -12, 26, 58)):
        g.append(f"<circle cx='{bx}' cy='83' r='{9 if i % 2 else 6}' fill='{band2}'/>")
    # rayos X: se ven los terrones de azúcar dentro
    if xray > 0.01:
        g.append(f"<rect x='{-hw + 14}' y='30' width='{CW - 28}' height='{hh - 42}' rx='14' fill='#fff7e0' opacity='{0.92 * xray:.2f}' stroke='{INK}' stroke-width='5' stroke-opacity='{xray:.2f}'/>")
        cubes = [(-40, 112), (0, 112), (40, 112), (-40, 78), (0, 78), (40, 78), (-20, 47), (20, 47)]
        for i, (qx, qy) in enumerate(cubes):
            k = clamp((xray * 1.6) - i * 0.06)
            if k <= 0: continue
            s = 32 * (0.6 + 0.4 * k)
            g.append(f"<g transform='translate({qx},{qy}) rotate({(i * 17) % 13 - 6})' opacity='{k:.2f}'>"
                     f"<rect x='{-s/2:.1f}' y='{-s/2:.1f}' width='{s:.1f}' height='{s:.1f}' rx='5' fill='#ffffff' stroke='{INK}' stroke-width='5'/>"
                     f"<rect x='{-s/2 + 5:.1f}' y='{-s/2 + 5:.1f}' width='{s*0.3:.1f}' height='{s*0.3:.1f}' rx='2' fill='#e9eef5'/></g>")
    # tapa
    g.append(f"<path d='M{-hw + 6} {-hh + 4} Q0 {-hh - 34} {hw - 6} {-hh + 4} L{hw - 14} {-hh - 6} Q0 {-hh - 22} {-hw + 14} {-hh - 6} Z' fill='#d6dbe2' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    g.append(f"<ellipse cx='0' cy='{-hh - 6}' rx='{hw - 12}' ry='16' fill='#e9edf2' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<rect x='-10' y='{-hh - 20}' width='40' height='14' rx='7' fill='#b9c0c9' stroke='{INK}' stroke-width='4'/>")
    # base
    g.append(f"<path d='M{-hw + 8} {hh - 6} Q0 {hh + 18} {hw - 8} {hh - 6}' fill='none' stroke='#9aa3ad' stroke-width='8'/>")
    # cara (arriba del cuerpo)
    ey = -48
    for ex in (-34, 34):
        g.append(f"<ellipse cx='{ex}' cy='{ey}' rx='22' ry='{26 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            py = ey + 6 * preocupada
            g.append(f"<circle cx='{ex + 3}' cy='{py + 4:.1f}' r='11' fill='{INK}'/><circle cx='{ex + 7}' cy='{py - 1:.1f}' r='4' fill='#fff'/>")
    # cejas preocupadas
    if preocupada > 0.02:
        lift = 14 * preocupada
        g.append(f"<path d='M-54 {ey - 30 + 0:.1f} L-16 {ey - 34 - lift:.1f}' stroke='{INK}' stroke-width='7' stroke-linecap='round' opacity='{preocupada:.2f}'/>")
        g.append(f"<path d='M54 {ey - 30:.1f} L16 {ey - 34 - lift:.1f}' stroke='{INK}' stroke-width='7' stroke-linecap='round' opacity='{preocupada:.2f}'/>")
    # boca: sonrisa -> boca en «o»
    if preocupada < 0.5:
        g.append(f"<path d='M-22 2 Q0 24 22 2' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='0' cy='12' rx='12' ry='15' fill='#7a1f1f' stroke='{INK}' stroke-width='6'/>")
    # mejillas
    g.append(f"<circle cx='-56' cy='0' r='11' fill='#ff8fa3' opacity='0.6'/><circle cx='56' cy='0' r='11' fill='#ff8fa3' opacity='0.6'/>")
    g.append("</g>")
    return "".join(g)


def splash(cx, t0, t):
    k = (t - t0) / 0.9
    if k <= 0 or k >= 1: return ""
    out = []
    for i in range(9):
        a = math.radians(lerp(-160, -20, i / 8))
        v = 260 + 60 * (i % 3)
        x = cx + math.copysign(95, math.cos(a)) + math.cos(a) * v * k * 1.1
        y = SURF + math.sin(a) * v * k * 1.4 + 700 * k * k
        r = 14 * (1 - k) + 5
        if y < SURF + 10:
            out.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#bfe8ff' stroke='{INK}' stroke-width='4'/>")
    for j in range(2):
        rr = lerp(40, 260 + 80 * j, k)
        out.append(f"<ellipse cx='{cx}' cy='{SURF}' rx='{rr:.0f}' ry='{rr * 0.12:.0f}' fill='none' stroke='#ffffff' stroke-width='{6 * (1 - k):.1f}' opacity='{1 - k:.2f}'/>")
    return "".join(out)


def frame(t):
    rev = seg(t, 7.0, 7.7)                    # luz y rayos X
    zk = seg(t, 7.1, 8.2)                     # zoom de cámara
    # caída de las dos latas (0-0.8 s) y flotación
    fall = seg(t, 0, 0.85)
    y_air = lerp(800, SURF + 40, fall ** 1.6)
    bob1 = 12 * math.sin(t * 3.1) * seg(t, 0.8, 1.4)
    bob2 = 12 * math.sin(t * 3.1 + 1.7) * seg(t, 0.8, 1.4)
    # lata normal (izquierda): flota algo más baja y desde 4,9 s se hunde hasta el fondo
    sink = seg(t, 4.9, 7.1)
    n_y = lerp(y_air + 40 * seg(t, 0.8, 2.0) + bob1, FONDO - CH / 2 - 8, sink ** 1.25)
    land = clamp((t - 7.1) / 0.5)
    n_y += -10 * math.sin(math.pi * land) * (1 - land)
    n_ang = lerp(-8, 0, seg(t, 0, 1.2)) + 5 * math.sin(t * 2.3) * (1 - seg(t, 6.8, 7.3)) + 6 * math.sin(t * 9) * seg(t, 4.9, 5.5) * (1 - seg(t, 5.5, 6.2))
    n_x = 330 + 10 * math.sin(t * 1.3) * (1 - sink)
    # lata sin azúcar (derecha): flota feliz
    z_y = y_air + bob2
    z_ang = lerp(9, 0, seg(t, 0, 1.2)) + 6 * math.sin(t * 2.1 + 1)
    z_x = 750 + 12 * math.sin(t * 1.1 + 2)

    wall_top = mix("#bfe3ff", "#ffe9a8", rev); wall_bot = mix("#e6f4ff", "#fff6d6", rev)
    water_t = mix("#5ec8f2", "#7fe0ff", rev); water_b = mix("#2a86c9", "#3fa5e0", rev)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='wall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_top}'/><stop offset='1' stop-color='{wall_bot}'/></linearGradient>",
         f"<linearGradient id='water' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{water_t}'/><stop offset='1' stop-color='{water_b}'/></linearGradient>",
         f"<radialGradient id='glow'><stop offset='0' stop-color='#fff6c2' stop-opacity='{0.95 * rev:.3f}'/><stop offset='0.45' stop-color='#ffd23f' stop-opacity='{0.6 * rev:.3f}'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>",
         f"<clipPath id='tank'><rect x='{TX0 + 14}' y='{TY0}' width='{TX1 - TX0 - 28}' height='{TY1 - TY0 - 14}'/></clipPath>",
         "</defs>"]
    s.append(f"<rect width='{W}' height='{H}' fill='url(#wall)'/>")
    cxz, cyz = 330, 1500
    z = 1 + 0.2 * zk
    s.append(f"<g transform='translate({cxz},{cyz}) scale({z:.4f}) translate({-cxz},{-cyz})'>")
    # azulejos suaves
    for x, y in TILES:
        s.append(f"<rect x='{x + 6}' y='{y + 6}' width='123' height='123' rx='14' fill='#ffffff' opacity='0.22'/>")
    # mesa
    s.append(f"<rect x='0' y='1860' width='{W}' height='80' fill='#b8743f' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<line x1='0' y1='1890' x2='{W}' y2='1890' stroke='#9a5d30' stroke-width='6'/>")
    # tanque: agua
    s.append(f"<g clip-path='url(#tank)'>")
    wave = " ".join(f"L{x} {SURF + 8 * math.sin(x / 70 + t * 3):.1f}" for x in range(TX0, TX1 + 21, 20))
    s.append(f"<path d='M{TX0} {SURF} {wave} L{TX1} {TY1} L{TX0} {TY1} Z' fill='url(#water)'/>")
    # rayos de luz en el agua
    for i, lx in enumerate((200, 480, 760)):
        sway = 30 * math.sin(t * 0.9 + i)
        s.append(f"<path d='M{lx + sway:.0f} {SURF} L{lx + 70 + sway:.0f} {SURF} L{lx + 170 + sway:.0f} {FONDO} L{lx + 40 + sway:.0f} {FONDO} Z' fill='#ffffff' opacity='{0.10 + 0.08 * math.sin(t * 2 + i):.2f}'/>")
    # brillo de la revelación detrás de la lata del fondo
    if rev > 0.01:
        s.append(f"<circle cx='330' cy='{FONDO - CH / 2:.0f}' r='{lerp(120, 380, rev):.0f}' fill='url(#glow)'/>")
    # piedras del fondo
    s.append(f"<rect x='{TX0}' y='{FONDO + 20}' width='{TX1 - TX0}' height='80' fill='#d2bd92'/>")
    for px, py, pr, col in PEBBLES:
        s.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{pr:.0f}' ry='{pr * 0.62:.0f}' fill='{col}' stroke='{INK}' stroke-width='5'/>")
    # burbujas que suben
    for bx, ph, br, sp, wob in BUBBLES:
        span = FONDO - SURF - 30
        yy = FONDO - ((ph * span + t * sp) % span)
        xx = bx + 14 * math.sin(t * 2 + wob)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{br:.1f}' fill='#e8f8ff' fill-opacity='0.35' stroke='#ffffff' stroke-width='3' opacity='0.85'/>")
    # nubecita de arena al tocar fondo
    if t > 7.1:
        k = clamp((t - 7.1) / 1.4)
        for i in range(7):
            dx = (i - 3) * 50 * (0.4 + k)
            s.append(f"<circle cx='{330 + dx:.0f}' cy='{FONDO + 5 - 30 * k:.0f}' r='{22 + 26 * k:.0f}' fill='#e9dcc0' opacity='{0.75 * (1 - k):.2f}'/>")
    s.append("</g>")
    # latas
    s.append(lata(n_x, n_y, n_ang, "normal", t, preocupada=seg(t, 4.8, 5.4) * (1 - seg(t, 7.6, 8.3)), xray=rev))
    s.append(lata(z_x, z_y, z_ang, "zero", t))
    # capa de agua delante (las latas se ven sumergidas)
    s.append(f"<g clip-path='url(#tank)'><path d='M{TX0} {SURF} {wave} L{TX1} {TY1} L{TX0} {TY1} Z' fill='#3aa0e0' opacity='0.28'/>")
    s.append(f"<path d='M{TX0} {SURF} {wave}' fill='none' stroke='#ffffff' stroke-width='8' opacity='0.9'/></g>")
    s.append(splash(330, 0.8, t)); s.append(splash(750, 0.82, t))
    # destellos de la revelación
    if rev > 0.01:
        for sx, sy, sr, ph in SPARK:
            a = rev * (0.5 + 0.5 * math.sin(t * 6 + ph))
            x, y = 330 + sx, FONDO - CH / 2 + sy * 0.8
            r = sr * (0.6 + 0.4 * a)
            s.append(f"<path d='M{x:.0f} {y - r * 2:.0f} L{x + r * 0.5:.0f} {y - r * 0.5:.0f} L{x + r * 2:.0f} {y:.0f} L{x + r * 0.5:.0f} {y + r * 0.5:.0f} L{x:.0f} {y + r * 2:.0f} L{x - r * 0.5:.0f} {y + r * 0.5:.0f} L{x - r * 2:.0f} {y:.0f} L{x - r * 0.5:.0f} {y - r * 0.5:.0f} Z' fill='#fff3a0' opacity='{a:.2f}'/>")
    # cristal del tanque (marco)
    s.append(f"<rect x='{TX0}' y='{TY0}' width='{TX1 - TX0}' height='{TY1 - TY0}' rx='18' fill='none' stroke='{INK}' stroke-width='{LW + 3}'/>")
    s.append(f"<rect x='{TX0 + 10}' y='{TY0 + 10}' width='{TX1 - TX0 - 20}' height='{TY1 - TY0 - 20}' rx='12' fill='none' stroke='#ffffff' stroke-width='6' opacity='0.6'/>")
    s.append(f"<path d='M{TX0 + 40} {TY0 + 60} L{TX0 + 40} {TY0 + 300}' stroke='#ffffff' stroke-width='14' stroke-linecap='round' opacity='0.5'/>")
    s.append(f"<path d='M{TX1 - 50} {TY1 - 300} L{TX1 - 50} {TY1 - 120}' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='0.4'/>")
    s.append("</g></svg>")
    return "".join(s)
