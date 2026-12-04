"""El hígado puede volver a crecer: un hígado sano puede perder hasta dos tercios y recupera su tamaño.

Interior del cuerpo (tejido rosado, vasos sanguíneos, glóbulos rojos flotando). Un hígado simpático
(lóbulo derecho grueso a la izquierda de la pantalla, lóbulo izquierdo que se afila hacia la derecha,
vesícula verde asomando debajo) entra botando. Aparece una línea de corte, se le quitan 2/3 (se van
deslizando y queda su silueta punteada), el trocito que queda tiembla preocupado y en la REVELACION
vuelve a crecer hasta su tamaño completo con destellos, halo dorado y zoom.
(Cleveland Clinic «Hepatectomy», MD Anderson «Liver regeneration», 2023.)
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom, rebote

DUR = 10.0
REVELACION = 7.4    # el hígado vuelve a crecer: golpe musical
MUSICA = 8

CX, CY, SC = 530, 1650, 1.05 # centro y escala del hígado
CUT = -110                    # línea de corte (coordenadas locales): se queda la parte izquierda

rng = np.random.default_rng(42)
CELLS = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(16, 30), rng.uniform(0, 6.28), rng.uniform(25, 55))
         for _ in range(26)]
SPARK = [(rng.uniform(0, 6.283), rng.uniform(380, 620), rng.uniform(10, 20), rng.uniform(0, 0.4)) for _ in range(16)]

LIVER = ("M -360 -40 C -362 -170 -200 -212 -40 -192 C 120 -172 280 -152 370 -112 "
         "C 404 -96 398 -68 360 -58 C 250 -20 120 32 0 90 C -80 130 -200 172 -280 142 "
         "C -350 112 -372 40 -360 -40 Z")
HILITE = ("M -320 -70 C -318 -150 -200 -180 -60 -165 C 60 -152 180 -138 260 -112 "
          "C 150 -110 20 -120 -100 -110 C -200 -100 -280 -80 -320 -70 Z")


def blood_cell(x, y, r, rot, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale(1,0.78)' opacity='{op:.2f}'>"
            f"<circle r='{r:.1f}' fill='#e0384f' stroke='{INK}' stroke-width='4'/>"
            f"<circle r='{r*0.45:.1f}' fill='#b8243a'/></g>")


def background(t, glow):
    top = mix("#ffe6ea", "#fff3e0", glow)
    mid = mix("#ffc9d2", "#ffe0c9", glow)
    low = mix("#f7a3b3", "#f9c0a6", glow)
    s = [f"<rect width='{W}' height='{H}' fill='url(#bg)'/>"]
    defs = (f"<linearGradient id='bg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.5' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>")
    # vasos sanguíneos en los lados (solo en la mitad de abajo)
    w1 = 18 * math.sin(t * 1.3)
    for d, col, hi in ((f"M -40 1080 C 120 {1160 + w1:.0f} 60 1320 150 1420 C 230 1510 120 1650 -40 1720", "#d8435a", "#f07a8b"),
                       (f"M 1120 1020 C 960 {1120 - w1:.0f} 1030 1260 940 1360 C 860 1450 980 1580 1120 1640", "#5a6fd1", "#8fa0ee")):
        s.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='66' stroke-linecap='round'/>")
        s.append(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='48' stroke-linecap='round'/>")
        s.append(f"<path d='{d}' fill='none' stroke='{hi}' stroke-width='12' stroke-linecap='round' opacity='0.8' transform='translate(-8,-8)'/>")
    # suelo de tejido
    s.append(f"<path d='M0 1830 Q270 1780 540 1825 T1080 1810 L1080 1920 L0 1920 Z' fill='{mix('#e9879b', '#eea486', glow)}' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<path d='M0 1890 Q300 1865 600 1890 T1080 1885 L1080 1920 L0 1920 Z' fill='{mix('#d96c84', '#e08a70', glow)}' stroke='{INK}' stroke-width='7'/>")
    for bx, by in ((160, 1865), (420, 1850), (760, 1860), (960, 1845), (300, 1905), (860, 1908)):
        s.append(f"<ellipse cx='{bx}' cy='{by}' rx='26' ry='10' fill='#fff' opacity='0.25'/>")
    # glóbulos rojos flotando (lentos y suaves en la parte de arriba)
    for x0, y0, r, ph, sp in CELLS:
        yy = (y0 * 1100 - t * sp) % 1100 + 640
        xx = x0 + 24 * math.sin(t * 0.8 + ph)
        op = 0.35 if yy < 1000 else 0.9
        s.append(blood_cell(xx, yy, r, ph * 50 + t * 20, op))
    return defs, "".join(s)


def face(t, mood_worry, mood_joy):
    """Cara sobre el lóbulo grueso. mood_worry/mood_joy entre 0 y 1."""
    ex, ey = -235, -40
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    look = 6 * math.sin(t * 1.5)
    g = []
    for dx in (-48, 48):
        g.append(f"<ellipse cx='{ex + dx}' cy='{ey}' rx='34' ry='{40 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + dx + look:.1f}' cy='{ey + 6 - 6 * mood_worry:.1f}' r='19' fill='{INK}'/>")
            g.append(f"<circle cx='{ex + dx + look - 7:.1f}' cy='{ey - 2 - 6 * mood_worry:.1f}' r='7' fill='#fff'/>")
    # cejas preocupadas
    if mood_worry > 0.02:
        a = mood_worry
        for dx, sgn in ((-48, 1), (48, -1)):
            g.append(f"<path d='M {ex + dx - 26} {ey - 52 - 10 * sgn * a:.1f} L {ex + dx + 26} {ey - 52 + 10 * sgn * a:.1f}' "
                     f"stroke='{INK}' stroke-width='8' stroke-linecap='round' opacity='{a:.2f}'/>")
    # mejillas
    g.append(f"<ellipse cx='{ex - 88}' cy='{ey + 46}' rx='22' ry='13' fill='#ff8a8a' opacity='0.7'/>")
    g.append(f"<ellipse cx='{ex + 88}' cy='{ey + 46}' rx='22' ry='13' fill='#ff8a8a' opacity='0.7'/>")
    # boca: sonrisa -> boquita preocupada -> gran sonrisa abierta
    my = ey + 62
    if mood_joy > 0.01:
        w = lerp(34, 52, mood_joy); d = lerp(16, 46, mood_joy)
        g.append(f"<path d='M {ex - w:.1f} {my} Q {ex} {my + 2 * d:.1f} {ex + w:.1f} {my} Z' fill='#7a1f2b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        g.append(f"<ellipse cx='{ex}' cy='{my + d * 0.8:.1f}' rx='{w * 0.45:.1f}' ry='{d * 0.3:.1f}' fill='#ff7d8c'/>")
    elif mood_worry > 0.5:
        g.append(f"<ellipse cx='{ex}' cy='{my + 8}' rx='16' ry='20' fill='#7a1f2b' stroke='{INK}' stroke-width='6'/>")
    else:
        g.append(f"<path d='M {ex - 34} {my} Q {ex} {my + 32} {ex + 34} {my}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    # gota de sudor
    if mood_worry > 0.5:
        sy = ey - 60 + 30 * ((t * 0.9) % 1)
        g.append(f"<path d='M {ex + 110} {sy:.1f} Q {ex + 124} {sy + 26:.1f} {ex + 110} {sy + 34:.1f} Q {ex + 96} {sy + 26:.1f} {ex + 110} {sy:.1f} Z' "
                 f"fill='#8fdcff' stroke='{INK}' stroke-width='5' opacity='{mood_worry:.2f}'/>")
    return "".join(g)


def liver_shape(extra=""):
    return (f"<path d='{LIVER}' fill='#a8432f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round' {extra}/>"
            f"<path d='{HILITE}' fill='#c96248'/>"
            f"<path d='M -40 -188 C -30 -100 -10 -20 10 82' fill='none' stroke='#7e2e1f' stroke-width='7' stroke-linecap='round'/>"
            f"<circle cx='-300' cy='60' r='9' fill='#d77a60'/><circle cx='120' cy='-80' r='7' fill='#d77a60'/>"
            f"<circle cx='-150' cy='100' r='6' fill='#d77a60'/>")


def frame(t):
    glow = seg(t, REVELACION - 0.1, REVELACION + 0.7)
    defs, bg = background(t, glow)
    removal = seg(t, 3.9, 5.1)                # 2/3 se van deslizando
    grow = seg(t, REVELACION, REVELACION + 0.7)  # vuelve a crecer
    worry = seg(t, 4.6, 5.3) * (1 - seg(t, REVELACION - 0.05, REVELACION + 0.2))
    joy = seg(t, REVELACION + 0.15, REVELACION + 0.5)

    # entrada botando desde abajo, luego balanceo suave
    y = lerp(2350, CY, seg(t, 0, 1.1)) - 50 * math.sin(math.pi * clamp((t - 1.1) / 0.35)) * (t > 1.1)
    bob = 10 * math.sin(t * 3.2)
    shiver = 5 * math.sin(t * 55) * worry
    sq = 1 + 0.04 * math.sin(t * 3.2 + 1)
    pop = 1 + 0.12 * math.sin(math.pi * clamp((t - REVELACION) / 0.8)) if t > REVELACION else 1
    defs += ("<radialGradient id='halo'><stop offset='0' stop-color='#fffbe0' stop-opacity='0.95'/>"
             "<stop offset='0.45' stop-color='#ffd36b' stop-opacity='0.6'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>")
    cut_edge = lerp(CUT, 430, grow)
    defs += (f"<clipPath id='keep' clipPathUnits='userSpaceOnUse'><rect x='-420' y='-300' width='{cut_edge + 420:.1f}' height='600'/></clipPath>"
             f"<clipPath id='gone' clipPathUnits='userSpaceOnUse'><rect x='{CUT}' y='-300' width='600' height='600'/></clipPath>")

    sc = SC * pop
    L = [f"<g transform='translate({CX + shiver:.1f},{y + bob:.1f}) scale({sc * sq:.4f},{sc / sq:.4f})'>"]
    # sombra
    L.append(f"<ellipse cx='{lerp(-40, 0, grow) if t > 3.9 else 0:.0f}' cy='205' rx='{lerp(380, 220, removal) if grow < 0.01 else lerp(220, 380, grow):.0f}' ry='26' fill='#7a2236' opacity='0.25'/>")
    # vesícula biliar (verde, asomando bajo el lóbulo derecho)
    L.append(f"<path d='M -220 120 C -230 190 -150 215 -130 160 C -120 130 -150 110 -190 105 Z' fill='#7cc45a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    if t < 3.9:
        L.append(liver_shape())
        # línea de corte punteada que aparece
        lc = seg(t, 2.9, 3.6)
        if lc > 0:
            L.append(f"<line x1='{CUT}' y1='-230' x2='{CUT}' y2='{lerp(-230, 170, lc):.0f}' stroke='#ffffff' stroke-width='10' stroke-dasharray='26 18' stroke-linecap='round'/>")
    else:
        # silueta punteada de lo que se quitó (desaparece al crecer)
        ghost = seg(t, 4.6, 5.3) * (1 - grow)
        if ghost > 0.01:
            L.append(f"<g clip-path='url(#gone)' opacity='{ghost:.2f}'><path d='{LIVER}' fill='#ffffff' fill-opacity='0.35' stroke='#ffffff' "
                     f"stroke-width='8' stroke-dasharray='24 16' stroke-linejoin='round'/></g>")
        # la parte quitada se desliza fuera y se desvanece
        if removal < 1:
            L.append(f"<g transform='translate({lerp(0, 520, removal):.1f},{lerp(0, 60, removal):.1f})' opacity='{1 - removal:.2f}'>"
                     f"<g clip-path='url(#gone)'>{liver_shape()}</g></g>")
        # la parte que queda (y que vuelve a crecer)
        L.append(f"<g clip-path='url(#keep)'>{liver_shape()}</g>")
        # borde del corte mientras es un trocito
        if grow < 0.99:
            L.append(f"<line x1='{cut_edge:.1f}' y1='-200' x2='{cut_edge:.1f}' y2='150' stroke='{INK}' stroke-width='{LW}' stroke-linecap='round' opacity='{1 - grow:.2f}'/>")
        # destellos en el borde que crece
        if 0 < grow < 1:
            for i in range(5):
                yy = -160 + i * 70 + 20 * math.sin(t * 20 + i)
                r = 14 + 8 * math.sin(t * 30 + i * 2)
                L.append(f"<path d='M {cut_edge:.0f} {yy - r:.0f} L {cut_edge + r * 0.3:.0f} {yy:.0f} L {cut_edge:.0f} {yy + r:.0f} L {cut_edge - r * 0.3:.0f} {yy:.0f} Z' fill='#fff6b0' stroke='{INK}' stroke-width='4'/>")
    L.append(face(t, worry, joy))
    L.append("</g>")

    scene = [bg]
    # halo dorado detrás del hígado en la revelación
    if glow > 0:
        scene.append(f"<circle cx='{CX}' cy='{CY}' r='{lerp(200, 720, glow):.0f}' fill='url(#halo)' opacity='{glow:.2f}'/>")
        for ang in range(0, 360, 30):
            a = math.radians(ang + t * 12)
            r1, r2 = 330, lerp(340, 620, glow)
            scene.append(f"<line x1='{CX + r1 * math.cos(a):.0f}' y1='{CY + r1 * math.sin(a):.0f}' x2='{CX + r2 * math.cos(a):.0f}' "
                         f"y2='{CY + r2 * math.sin(a):.0f}' stroke='#fff3b0' stroke-width='18' stroke-linecap='round' opacity='{0.7 * glow:.2f}'/>")
    scene.append("".join(L))
    # estrellitas que salen disparadas en la revelación
    if t > REVELACION:
        for a, dist, r, dl in SPARK:
            k = clamp((t - REVELACION - dl) / 1.2)
            if k <= 0: continue
            px = CX + math.cos(a) * dist * ease(k); py = CY + math.sin(a) * dist * 0.8 * ease(k)
            op = 1 - clamp((k - 0.7) / 0.3) * 0.6
            rr = r * (0.6 + 0.4 * math.sin(t * 9 + a))
            scene.append(f"<path d='M {px:.0f} {py - 2 * rr:.0f} L {px + rr * 0.5:.0f} {py:.0f} L {px:.0f} {py + 2 * rr:.0f} L {px - rr * 0.5:.0f} {py:.0f} Z' "
                         f"fill='#ffe066' stroke='{INK}' stroke-width='4' opacity='{op:.2f}'/>")
            scene.append(f"<path d='M {px - 2 * rr:.0f} {py:.0f} L {px:.0f} {py - rr * 0.5:.0f} L {px + 2 * rr:.0f} {py:.0f} L {px:.0f} {py + rr * 0.5:.0f} Z' "
                         f"fill='#ffe066' stroke='{INK}' stroke-width='4' opacity='{op:.2f}'/>")
    z = 1 + 0.12 * seg(t, REVELACION - 0.2, 9.5)
    body = zoom(CX, CY, z, "".join(scene))
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{body}</svg>")
