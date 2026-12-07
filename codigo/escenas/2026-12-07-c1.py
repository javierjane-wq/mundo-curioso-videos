"""El calamar colosal tiene los ojos más grandes de cualquier animal vivo: unos 27 cm de diámetro,
del tamaño de un balón de fútbol.

Mar profundo (rayos de luz que se apagan arriba, nieve marina, fondo con corales que brillan).
Un calamar colosal original (manto rojizo con aletas, cabeza, 8 brazos y 2 tentáculos con maza)
entra nadando desde la derecha. Se hace de noche en el abismo; un pececillo linterna se acerca
curioso a su ojo… y en la REVELACION el ojo se enciende, la pupila se abre, salen anillos de luz,
aparece a su lado un balón del mismo tamaño y la cámara hace zoom. El pez sale disparado.
(Guinness World Records «Largest eye»; Te Papa «Eyes of the colossal squid»; National Geographic 2012.)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote, zoom

DUR = 10.0
REVELACION = 6.9    # el ojo se enciende y aparece el balón: golpe musical
MUSICA = 7

S = 0.78            # escala del calamar
EYE_L = (70, -14)   # ojo en coordenadas locales
EYE_R = 78          # radio del ojo (local)

rng = np.random.default_rng(1207)
SNOW = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(12, 35), rng.uniform(0, 6.28)) for _ in range(80)]
BUBBLES = [(rng.uniform(60, 1020), rng.uniform(0, 1), rng.uniform(5, 12), rng.uniform(50, 110)) for _ in range(16)]
GLOW = [(rng.uniform(30, 1050), rng.uniform(1050, 1700), rng.uniform(3, 7), rng.uniform(0, 6.28)) for _ in range(34)]
ROCKS = [(90, 1800, 95), (300, 1850, 70), (820, 1830, 110), (1010, 1790, 60), (560, 1880, 80)]
CORALS = [(170, 1770, 1.0, 0.0), (250, 1790, 0.7, 1.1), (900, 1760, 0.9, 2.0), (980, 1775, 0.65, 0.6), (690, 1830, 0.55, 2.7)]


def squid_pos(t):
    x = lerp(1000, 520, seg(t, 0, 2.4)) - 30 * seg(t, 2.4, 10)
    y = lerp(1395, 1215, seg(t, 4.6, 6.8)) + 12 * math.sin(t * 2.2)
    return x, y


def eye_world(t):
    x, y = squid_pos(t)
    return x + EYE_L[0] * S, y + EYE_L[1] * S


def arm(t, by, ang, L, w0, w1, ph, col, amp=26, suckers=True, club=False):
    """Brazo afilado y ondulante que sale de (150, by) hacia la derecha (local)."""
    n = 18
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    nx, ny = -dy, dx
    pts = []
    for i in range(n + 1):
        s = i / n
        off = amp * math.sin(s * 5.2 - t * 3.4 + ph) * s + 18 * s * s * math.sin(ph * 2)
        cx = 150 + dx * s * L + nx * off
        cy = by + dy * s * L + ny * off
        w = lerp(w0, w1, s)
        if club and s > 0.78:
            w = w1 + 14 * math.sin(math.pi * (s - 0.78) / 0.22)
        pts.append((cx, cy, w))
    left, right = [], []
    for i, (cx, cy, w) in enumerate(pts):
        j = min(i + 1, n); k = max(i - 1, 0)
        tx, ty = pts[j][0] - pts[k][0], pts[j][1] - pts[k][1]
        ln = math.hypot(tx, ty) or 1
        px, py = -ty / ln, tx / ln
        left.append((cx + px * w / 2, cy + py * w / 2))
        right.append((cx - px * w / 2, cy - py * w / 2))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in left)
    tip = pts[-1]
    d += f" Q{tip[0] + 10:.1f} {tip[1]:.1f} {right[-1][0]:.1f} {right[-1][1]:.1f} L" + " L".join(f"{x:.1f} {y:.1f}" for x, y in reversed(right)) + " Z"
    g = [f"<path d='{d}' fill='{col}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"]
    if suckers:
        for i in range(2, n - 2, 2):
            cx, cy, w = pts[i]
            j = i + 1
            tx, ty = pts[j][0] - cx, pts[j][1] - cy
            ln = math.hypot(tx, ty) or 1
            px, py = -ty / ln, tx / ln
            r = max(3.0, w * 0.2)
            g.append(f"<circle cx='{cx + px * w * 0.18:.1f}' cy='{cy + py * w * 0.18:.1f}' r='{r:.1f}' fill='#ffd9cf' stroke='{INK}' stroke-width='3'/>")
    return "".join(g)


def squid(t, glow, dil, look):
    x, y = squid_pos(t)
    pump = 1 + 0.05 * math.sin(t * 4.4)
    mantle, dark, light, back = "#e4573f", "#b3362c", "#ff9a7a", "#a83a30"
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({S})'>"]
    # sombra suave en el fondo
    g.append(f"<ellipse cx='60' cy='330' rx='420' ry='30' fill='#000' opacity='0.18'/>")
    # tentáculos largos y brazos de atrás
    g.append(arm(t, -40, -8, 640, 26, 10, 0.4, back, amp=34, suckers=False, club=True))
    g.append(arm(t, 40, 10, 620, 26, 10, 2.2, back, amp=34, suckers=False, club=True))
    for by, ang, L, ph in ((-70, -22, 380, 1.0), (70, 24, 370, 2.9), (-30, -6, 420, 3.7)):
        g.append(arm(t, by, ang, L, 46, 8, ph, back))
    # aletas (paleta grande al final del manto) que aletean
    flap = 1 + 0.12 * math.sin(t * 3.1)
    g.append(f"<g transform='translate(-400,0) scale(1,{flap:.3f})'>"
             f"<path d='M40 0 C10 -120 -60 -190 -120 -170 C-150 -100 -130 -30 -90 0 C-130 30 -150 100 -120 170 "
             f"C-60 190 10 120 40 0 Z' fill='{dark}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/></g>")
    # manto
    g.append(f"<g transform='scale(1,{pump:.3f})'>"
             f"<path d='M10 -128 C-150 -150 -360 -96 -500 0 C-360 96 -150 150 10 128 Z' fill='{mantle}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M-20 -95 C-150 -110 -320 -70 -430 -12' fill='none' stroke='{light}' stroke-width='16' stroke-linecap='round' opacity='0.8'/>")
    for sx, sy, sr in ((-120, 30, 22), (-230, -30, 18), (-330, 20, 14), (-60, -40, 15), (-180, 70, 12), (-280, -60, 10), (-40, 75, 11)):
        g.append(f"<ellipse cx='{sx}' cy='{sy}' rx='{sr * 1.4:.0f}' ry='{sr}' fill='{dark}' opacity='0.85'/>")
    g.append("</g>")
    # cabeza
    g.append(f"<ellipse cx='75' cy='0' rx='112' ry='122' fill='{mantle}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M10 -105 Q-6 0 10 105' fill='none' stroke='{dark}' stroke-width='7' stroke-linecap='round'/>")
    # ojo (con halo de luz en la revelación)
    ex, ey = EYE_L
    if glow > 0:
        g.append(f"<circle cx='{ex}' cy='{ey}' r='{EYE_R * (1.6 + 0.9 * glow):.0f}' fill='url(#eyehalo)'/>")
    blink = 0.12 if ((t + 1.4) % 3.3) < 0.13 and glow < 0.05 else 1.0
    g.append(f"<circle cx='{ex}' cy='{ey}' r='{EYE_R + 8}' fill='{dark}' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle cx='{ex}' cy='{ey}' r='{EYE_R - 4}' fill='{mix('#f4f1e8', '#ffffff', glow)}' stroke='{INK}' stroke-width='6'/>")
    lx, ly = look
    g.append(f"<g transform='translate({ex + lx:.1f},{ey + ly:.1f}) scale(1,{blink})'>")
    iris = EYE_R * 0.66
    g.append(f"<circle r='{iris:.1f}' fill='{mix('#2f8fd6', '#5ff2ff', glow)}' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<circle r='{iris * lerp(0.55, 0.82, dil):.1f}' fill='#0d1420'/>")
    g.append(f"<circle cx='-14' cy='-16' r='12' fill='#fff'/><circle cx='12' cy='12' r='5' fill='#fff' opacity='0.8'/>")
    g.append("</g>")
    if blink < 1:
        g.append(f"<ellipse cx='{ex}' cy='{ey}' rx='{EYE_R - 2}' ry='{EYE_R - 2}' fill='{mantle}' stroke='{INK}' stroke-width='6'/>"
                 f"<path d='M{ex - EYE_R + 10} {ey} Q{ex} {ey + 22} {ex + EYE_R - 10} {ey}' fill='none' stroke='{INK}' stroke-width='6'/>")
    # brazos de delante
    for by, ang, L, ph in ((-55, -14, 400, 0.2), (-15, -2, 430, 1.6), (25, 8, 410, 4.4), (60, 18, 360, 5.3), (90, 30, 330, 2.4)):
        g.append(arm(t, by, ang, L, 48, 8, ph, mantle))
    g.append("</g>")
    return "".join(g)


def lanternfish(x, y, s, t, flip=1):
    wag = 10 * math.sin(t * 14)
    lum = 0.6 + 0.4 * math.sin(t * 6)
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({s * flip:.3f},{s:.3f})'>"
            f"<circle cx='26' cy='6' r='22' fill='#9ff9ff' opacity='{0.35 * lum:.2f}'/>"
            f"<path d='M-44 0 L-74 {-22 + wag * 0.4:.1f} L-70 {22 + wag * 0.4:.1f} Z' fill='#4b6fa8' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<ellipse cx='0' cy='0' rx='50' ry='26' fill='#6f94cf' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-8 -24 L4 -40 L16 -22' fill='#4b6fa8' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<circle cx='26' cy='-4' r='11' fill='#fff' stroke='{INK}' stroke-width='4'/><circle cx='29' cy='-4' r='5' fill='{INK}'/>"
            f"<circle cx='26' cy='12' r='5' fill='#c8fdff' opacity='{lum:.2f}'/>"
            f"<circle cx='-10' cy='12' r='4' fill='#c8fdff' opacity='{lum:.2f}'/><circle cx='-26' cy='10' r='4' fill='#c8fdff' opacity='{lum:.2f}'/></g>")


def ball(cx, cy, r, sc):
    """Balón de fútbol genérico (pentágonos negros), radio r, escala de aparición sc."""
    if sc <= 0:
        return ""
    def pent(px, py, pr, rot):
        return " ".join(f"{px + pr * math.cos(math.radians(rot + 72 * k - 90)):.1f},{py + pr * math.sin(math.radians(rot + 72 * k - 90)):.1f}" for k in range(5))
    g = [f"<g transform='translate({cx:.1f},{cy:.1f}) scale({sc:.3f}) rotate({lerp(-40, 0, clamp(sc)):.1f})'>"]
    g.append(f"<circle r='{r * 1.9:.0f}' fill='url(#ballhalo)'/>")
    g.append(f"<clipPath id='bc'><circle r='{r:.1f}'/></clipPath>")
    g.append(f"<circle r='{r:.1f}' fill='#ffffff'/>")
    g.append("<g clip-path='url(#bc)'>")
    g.append(f"<polygon points='{pent(0, 0, r * 0.34, 0)}' fill='{INK}'/>")
    for k in range(5):
        a = math.radians(72 * k - 90 + 36)
        g.append(f"<polygon points='{pent(r * 1.0 * math.cos(a), r * 1.0 * math.sin(a), r * 0.4, 36)}' fill='{INK}'/>")
        a2 = math.radians(72 * k - 90)
        g.append(f"<line x1='{r * 0.34 * math.cos(a2):.1f}' y1='{r * 0.34 * math.sin(a2):.1f}' x2='{r * 0.62 * math.cos(a2):.1f}' y2='{r * 0.62 * math.sin(a2):.1f}' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    g.append(f"<circle r='{r:.1f}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<path d='M{-r * 0.55:.1f} {-r * 0.55:.1f} A{r * 0.78:.1f} {r * 0.78:.1f} 0 0 1 {r * 0.1:.1f} {-r * 0.78:.1f}' stroke='#fff' stroke-width='6' fill='none' opacity='0.0'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    dark = seg(t, 2.3, 5.0)
    rev = seg(t, REVELACION, REVELACION + 0.6)
    glow = rev * (0.85 + 0.15 * math.sin(t * 7)) if t >= REVELACION else 0.0
    top = mix(mix("#1b6aa6", "#0a2c55", dark), "#14588f", rev * 0.6)
    mid = mix(mix("#0e477c", "#061d3c", dark), "#0b3d6b", rev * 0.6)
    low = mix(mix("#082c52", "#03112a", dark), "#062a4d", rev * 0.6)
    defs = (f"<linearGradient id='sea' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.5' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            f"<radialGradient id='eyehalo'><stop offset='0' stop-color='#eaffff' stop-opacity='0.95'/>"
            f"<stop offset='0.35' stop-color='#7ff3ff' stop-opacity='0.7'/><stop offset='1' stop-color='#2aa8ff' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='ballhalo'><stop offset='0.45' stop-color='#fff6c8' stop-opacity='0.75'/>"
            f"<stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='ray' cx='0.5' cy='0' r='1'><stop offset='0' stop-color='#e8fbff' stop-opacity='0.5'/>"
            f"<stop offset='1' stop-color='#e8fbff' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sea)'/>"]
    ex, ey = eye_world(t)
    z = 1 + 0.6 * seg(t, REVELACION, REVELACION + 0.9)
    s.append(f"<g transform='translate({ex:.1f},{ey:.1f}) scale({z:.4f}) translate({-ex:.1f},{-ey:.1f})'>")
    # rayos de luz desde la superficie (se apagan al bajar)
    ra = 1 - 0.85 * dark
    for i, (x0, w0, sp) in enumerate(((180, 120, 0.7), (470, 90, 1.1), (760, 140, 0.9), (980, 80, 1.3))):
        sway = 30 * math.sin(t * sp + i)
        s.append(f"<polygon points='{x0 - w0 / 2 + sway:.0f},-20 {x0 + w0 / 2 + sway:.0f},-20 {x0 + w0 * 1.6 - 120:.0f},1500 {x0 - w0 * 1.4 - 160:.0f},1500' "
                 f"fill='url(#ray)' opacity='{0.55 * ra * (0.8 + 0.2 * math.sin(t * 2 + i)):.2f}'/>")
    # nieve marina
    for px, py, pr, sp, ph in SNOW:
        yy = (py + t * sp) % (H + 40) - 20
        xx = px + 14 * math.sin(t * 0.8 + ph)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{pr:.1f}' fill='#d8f1ff' opacity='0.45'/>")
    # puntitos bioluminiscentes en lo oscuro
    for gx, gy, gr, ph in GLOW:
        a = dark * (0.45 + 0.45 * math.sin(t * 2.5 + ph))
        if a > 0.03:
            s.append(f"<circle cx='{gx:.0f}' cy='{gy + 10 * math.sin(t + ph):.0f}' r='{gr:.1f}' fill='#8ffcff' opacity='{a:.2f}'/>")
    # fondo marino
    floor_c = mix("#2c5378", "#16304e", dark)
    s.append(f"<path d='M0 1740 Q180 1690 380 1735 T760 1720 T1080 1710 L1080 1920 L0 1920 Z' fill='{floor_c}' stroke='{INK}' stroke-width='{LW}'/>")
    for rx, ry, rr in ROCKS:
        s.append(f"<ellipse cx='{rx}' cy='{ry}' rx='{rr}' ry='{rr * 0.55:.0f}' fill='{mix('#3d6790', '#22405f', dark)}' stroke='{INK}' stroke-width='7'/>")
    for cx, cy, sc, ph in CORALS:
        sw = 6 * math.sin(t * 1.6 + ph)
        tipc = mix("#ff8fb1", "#8ffcff", dark)
        s.append(f"<g transform='translate({cx},{cy}) scale({sc}) rotate({sw:.1f})'>")
        for bx, bh, bw in ((-30, 120, 26), (0, 170, 30), (32, 100, 24)):
            s.append(f"<rect x='{bx - bw / 2}' y='{-bh}' width='{bw}' height='{bh + 10}' rx='{bw / 2}' fill='{mix('#e86a8f', '#7b4aa8', dark)}' stroke='{INK}' stroke-width='7'/>"
                     f"<ellipse cx='{bx}' cy='{-bh + 4}' rx='{bw / 2 - 3}' ry='7' fill='{tipc}' opacity='{0.8 + 0.2 * math.sin(t * 3 + ph):.2f}'/>")
        s.append("</g>")
    # burbujas
    for bx, b0, br, sp in BUBBLES:
        yy = 1750 - ((b0 * 900 + t * sp) % 900)
        s.append(f"<circle cx='{bx + 10 * math.sin(t * 2 + bx):.0f}' cy='{yy:.0f}' r='{br:.1f}' fill='none' stroke='#cfefff' stroke-width='3' opacity='0.6'/>")
    # pececillo linterna: cruza, se acerca al ojo y sale disparado en la revelación
    fx, fy, flip = None, None, 1
    if t < 5.0:
        k = seg(t, 1.6, 5.0)
        fx, fy = lerp(-80, 330, k), lerp(1120, 1210, k) + 14 * math.sin(t * 3)
    elif t < REVELACION:
        k = seg(t, 5.0, REVELACION)
        fx, fy = lerp(330, ex - 120, k), lerp(1210, ey - 10, k) + 8 * math.sin(t * 5)
    else:
        k = seg(t, REVELACION, REVELACION + 0.9)
        fx, fy, flip = lerp(ex - 120, -200, k), lerp(ey - 10, ey - 380, k), -1
    # anillos de luz que salen del ojo
    for k0 in (REVELACION, REVELACION + 0.45, REVELACION + 0.9):
        if t > k0:
            q = clamp((t - k0) / 1.2)
            s.append(f"<circle cx='{ex:.1f}' cy='{ey:.1f}' r='{lerp(70, 330, q):.0f}' fill='none' stroke='#9ff9ff' stroke-width='{lerp(14, 3, q):.1f}' opacity='{0.8 * (1 - q):.2f}'/>")
    dil = seg(t, 5.0, REVELACION) * 0.5 + 0.5 * rev
    look = (lerp(4, -14, seg(t, 2.0, 5.0)), lerp(0, 6, seg(t, 2.0, 5.0)))
    if t > REVELACION:
        look = (lerp(-14, 0, rev), lerp(6, 0, rev))
    s.append(squid(t, glow, dil, look))
    if fx is not None:
        s.append(lanternfish(fx, fy, 1.25, t, flip))
    # balón del mismo tamaño que el ojo, junto a él
    br = (EYE_R + 8) * S
    s.append(ball(ex + 2.4 * br, ey + 0.3 * br, br, rebote(t, REVELACION + 0.2, 0.55)))
    s.append("</g></svg>")
    return "".join(s)
