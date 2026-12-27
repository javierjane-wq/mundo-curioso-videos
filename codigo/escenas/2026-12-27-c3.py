"""2026-12-27-c3 · Tormenta de polvo que cubre TODO Marte.

Marte (planeta original con cara) flota en el espacio con una sonda dando vueltas. Aparece una
tormentita de polvo (2,6 s) que crece y crece (5-7 s) hasta tapar el planeta entero en la
REVELACION: el planeta se vuelve beis, sin rasgos, con un halo de polvo y zoom de cámara.
Dato: en 2018 una tormenta de polvo envolvió todo Marte durante semanas (NASA, Wikipedia).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.2   # el polvo cubre el planeta entero
MUSICA = 4

CX, CY, R = 540, 1420, 340

rng = np.random.default_rng(27)
STARS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(110)]
# bultos de la tormenta: ángulo, distancia relativa, radio relativo, fase
PUFFS = [(rng.uniform(0, 6.28), rng.uniform(0.0, 0.85), rng.uniform(0.35, 0.6), rng.uniform(0, 6.28)) for _ in range(26)]
MOTAS = [(rng.uniform(0, 6.28), rng.uniform(0.9, 1.5), rng.uniform(4, 9), rng.uniform(0.4, 1.2)) for _ in range(46)]
# rasgos de la superficie (x relativa en una banda que se desplaza, y, tamaño)
MANCHAS = [(-260, -60, 120, 70), (-40, 120, 150, 80), (180, -120, 110, 60), (380, 60, 130, 75), (560, -40, 120, 70)]
CRATERES = [(-200, 150, 34), (60, -170, 26), (230, 170, 40), (420, -150, 30), (-380, 40, 28), (620, 120, 32), (120, 40, 20)]


def tormenta_radio(t):
    if t < 2.6: return 0
    r = lerp(0, 45, seg(t, 2.6, 3.6)) + lerp(0, 45, seg(t, 3.6, 5.0))
    r += lerp(0, 85, seg(t, 5.0, 6.9)) + lerp(0, 300, seg(t, 6.9, REVELACION + 0.3))
    return r


def marte(t):
    cover = seg(t, 6.95, REVELACION + 0.25)          # 1 = cubierto del todo
    rot = t * 28                                    # la superficie gira despacio
    s = [f"<clipPath id='disco'><circle cx='{CX}' cy='{CY}' r='{R}'/></clipPath>"]
    # cuerpo
    s.append(f"<circle cx='{CX}' cy='{CY}' r='{R}' fill='#de6a3c'/>")
    s.append("<g clip-path='url(#disco)'>")
    for k in (-1, 0, 1):
        off = (rot % 1000) - 500 + k * 1000
        for mx, my, rx, ry in MANCHAS:
            x = CX + mx - off * 0.0 - (rot % 1000) + k * 1000
            s.append(f"<ellipse cx='{x:.0f}' cy='{CY + my}' rx='{rx}' ry='{ry}' fill='#b9482a' opacity='0.85'/>")
        for mx, my, cr in CRATERES:
            x = CX + mx - (rot % 1000) + k * 1000
            s.append(f"<circle cx='{x:.0f}' cy='{CY + my}' r='{cr}' fill='#c95633' stroke='{INK}' stroke-width='5'/>"
                     f"<circle cx='{x - cr * 0.25:.0f}' cy='{CY + my - cr * 0.25:.0f}' r='{cr * 0.45:.0f}' fill='#e88a5c'/>")
    # casquete polar
    s.append(f"<ellipse cx='{CX}' cy='{CY - R + 18}' rx='170' ry='70' fill='#fff6ee' stroke='{INK}' stroke-width='6'/>")
    # tormenta de polvo
    rt = tormenta_radio(t)
    if rt > 0:
        sx = lerp(CX + 120, CX, seg(t, 5.0, REVELACION))
        sy = lerp(CY + 150, CY, seg(t, 5.0, REVELACION))
        col = mix("#eac28c", "#e2b27a", cover)
        for a, d, pr, ph in PUFFS:
            aa = a + t * 0.6
            px = sx + math.cos(aa) * d * rt
            py = sy + math.sin(aa) * d * rt * 0.9
            rr = pr * rt * (1 + 0.08 * math.sin(t * 5 + ph))
            s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{rr:.0f}' fill='{col}' stroke='{INK}' stroke-width='6'/>")
        for a, d, pr, ph in PUFFS:
            aa = a + t * 0.6
            px = sx + math.cos(aa) * d * rt
            py = sy + math.sin(aa) * d * rt * 0.9
            rr = pr * rt * (1 + 0.08 * math.sin(t * 5 + ph)) - 6
            if rr > 2: s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{rr:.0f}' fill='{col}'/>")
        # remolinos
        for i in range(3):
            rr = rt * (0.25 + 0.2 * i)
            ang = (t * 160 + i * 120) % 360
            s.append(f"<path d='M{sx + rr:.0f} {sy:.0f} A{rr:.0f} {rr * 0.85:.0f} 0 0 1 {sx - rr * 0.5:.0f} {sy + rr * 0.74:.0f}' "
                     f"fill='none' stroke='#c08a55' stroke-width='9' stroke-linecap='round' "
                     f"transform='rotate({ang:.0f} {sx:.0f} {sy:.0f})' opacity='0.8'/>")
    # cuando ya cubre todo: velo uniforme beis
    if cover > 0:
        s.append(f"<circle cx='{CX}' cy='{CY}' r='{R}' fill='#e3b47c' opacity='{0.92 * cover:.2f}'/>")
        for i in range(4):
            yy = CY - 220 + i * 140 + 10 * math.sin(t * 3 + i)
            dx = (t * 120 * (1 if i % 2 else -1)) % 200
            s.append(f"<path d='M{CX - R - 200 + dx:.0f} {yy:.0f} q 100 -40 200 0 t 200 0 t 200 0 t 200 0 t 200 0' fill='none' "
                     f"stroke='#c99561' stroke-width='12' stroke-linecap='round' opacity='{0.7 * cover:.2f}'/>")
    # sombra (lado de noche) abajo a la izquierda
    s.append(f"<circle cx='{CX + 120}' cy='{CY - 110}' r='{R + 40}' fill='none' stroke='#5a1d10' stroke-width='150' opacity='0.28'/>")
    # brillo
    s.append(f"<ellipse cx='{CX + 150}' cy='{CY - 190}' rx='70' ry='38' fill='#fff' opacity='0.22' transform='rotate(-35 {CX + 150} {CY - 190})'/>")
    s.append("</g>")
    s.append(f"<circle cx='{CX}' cy='{CY}' r='{R}' fill='none' stroke='{INK}' stroke-width='{LW + 2}'/>")
    s.append(cara(t, cover))
    return "".join(s)


def cara(t, cover):
    worry = seg(t, 4.6, 5.6)
    blink = 0.12 if ((t + 1.3) % 2.7) < 0.12 and t < REVELACION else 1.0
    look = lerp(0, 1, seg(t, 3.0, 3.8))            # mira hacia la tormenta (abajo a la derecha)
    ey = CY - 30
    s = []
    for ex in (CX - 95, CX + 95):
        if cover < 0.6:
            s.append(f"<ellipse cx='{ex}' cy='{ey}' rx='50' ry='{56 * blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='7'/>")
            if blink > 0.5:
                px = ex + 14 * look + 4 * math.sin(t * 1.3); py = ey + 14 * look
                s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='25' fill='{INK}'/>"
                         f"<circle cx='{px - 8:.0f}' cy='{py - 9:.0f}' r='9' fill='#fff'/>")
            # cejas preocupadas
            if worry > 0:
                sgn = -1 if ex < CX else 1
                s.append(f"<path d='M{ex - 45} {ey - 70 - 14 * worry * sgn:.0f} L{ex + 45} {ey - 70 + 14 * worry * sgn:.0f}' "
                         f"stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
        else:
            # ojos apretados >  <
            d = 1 if ex < CX else -1
            s.append(f"<path d='M{ex - 34 * d} {ey - 26} L{ex + 30 * d} {ey} L{ex - 34 * d} {ey + 26}' fill='none' "
                     f"stroke='{INK}' stroke-width='11' stroke-linecap='round' stroke-linejoin='round'/>")
    # mofletes
    for ex in (CX - 160, CX + 160):
        s.append(f"<ellipse cx='{ex}' cy='{ey + 70}' rx='36' ry='20' fill='#ff8f8f' opacity='{0.6 * (1 - cover):.2f}'/>")
    # boca: sonrisa -> "o" -> tos
    my = ey + 95
    if t < 4.6:
        s.append(f"<path d='M{CX - 55} {my} Q{CX} {my + 50} {CX + 55} {my}' fill='#7a2316' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>")
    elif cover < 0.6:
        r = lerp(16, 26, worry)
        s.append(f"<ellipse cx='{CX}' cy='{my + 15}' rx='{r * 0.85:.0f}' ry='{r:.0f}' fill='#7a2316' stroke='{INK}' stroke-width='8'/>")
    else:
        cough = 0.5 + 0.5 * math.sin(t * 14)
        s.append(f"<ellipse cx='{CX}' cy='{my + 15}' rx='{34 + 6 * cough:.0f}' ry='{22 + 10 * cough:.0f}' fill='#7a2316' stroke='{INK}' stroke-width='8'/>")
    return "".join(s)


def sonda(t, delante):
    """Sonda orbital original: caja dorada, dos paneles azules y antena plato."""
    a = t * 1.25 + 0.6
    front = math.sin(a) > 0
    if front != delante: return ""
    x = CX + math.cos(a) * (R + 170)
    y = CY + math.sin(a) * 120 - 60 * math.cos(a)
    sc = 0.75 + 0.25 * math.sin(a)
    shake = 6 * math.sin(t * 40) * seg(t, REVELACION, REVELACION + 0.3) * (1 - seg(t, 8.5, 9.5))
    rot = -15 + 8 * math.sin(t * 2)
    return (f"<g transform='translate({x + shake:.0f},{y:.0f}) scale({sc:.3f}) rotate({rot:.1f})'>"
            f"<rect x='-130' y='-22' width='85' height='44' rx='6' fill='#3c7fd6' stroke='{INK}' stroke-width='6'/>"
            f"<rect x='45' y='-22' width='85' height='44' rx='6' fill='#3c7fd6' stroke='{INK}' stroke-width='6'/>"
            f"<line x1='-88' y1='-22' x2='-88' y2='22' stroke='#9cc8ff' stroke-width='4'/>"
            f"<line x1='88' y1='-22' x2='88' y2='22' stroke='#9cc8ff' stroke-width='4'/>"
            f"<rect x='-45' y='-38' width='90' height='76' rx='10' fill='#f2b632' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-30 -20 L30 20 M-30 20 L30 -20' stroke='#d08f1a' stroke-width='4'/>"
            f"<line x1='0' y1='-38' x2='0' y2='-70' stroke='{INK}' stroke-width='6'/>"
            f"<path d='M-30 -66 Q0 -96 30 -66 Z' fill='#e9eef5' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='-82' r='{6 + 3 * math.sin(t * 8):.1f}' fill='#ff5a5f'/></g>")


def frame(t):
    cover = seg(t, 6.95, REVELACION + 0.25)
    ent = seg(t, 0, 1.4)
    dy = lerp(300, 0, ent) + 8 * math.sin(t * 1.6)
    top = mix("#120d2e", "#2a1a24", cover); low = mix("#2c1c5a", "#5a3524", cover)
    defs = (f"<linearGradient id='cielo' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{low}'/></linearGradient>"
            "<radialGradient id='neb'><stop offset='0' stop-color='#8a4fd8' stop-opacity='0.35'/><stop offset='1' stop-color='#8a4fd8' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='halo'><stop offset='0.68' stop-color='#f0c48a' stop-opacity='{0.9 * cover:.2f}'/>"
            f"<stop offset='0.8' stop-color='#e0a565' stop-opacity='{0.45 * cover:.2f}'/><stop offset='1' stop-color='#e0a565' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='glowR'><stop offset='0.7' stop-color='#ff8a4a' stop-opacity='0.35'/><stop offset='1' stop-color='#ff8a4a' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#cielo)'/>",
         f"<circle cx='860' cy='520' r='420' fill='url(#neb)'/>",
         f"<circle cx='150' cy='1150' r='380' fill='url(#neb)'/>"]
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.55 * math.sin(t * 2.5 + ph)
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff' opacity='{clamp(a, 0.1, 1):.2f}'/>")
    # sol lejano arriba a la derecha (fondo tranquilo)
    s.append("<circle cx='975' cy='1010' r='30' fill='#fff2c2' stroke='#ffd36b' stroke-width='6'/>")
    z = 1 + 0.16 * seg(t, REVELACION - 0.1, DUR)
    s.append(f"<g transform='translate({CX},{CY}) scale({z:.4f}) translate({-CX},{-CY})'>")
    s.append(f"<g transform='translate(0,{dy:.1f})'>")
    # luna pequeñita (Fobos, una patata)
    pa = t * 0.5 + 2.4
    fx, fy = CX + math.cos(pa) * 470, CY - 300 + math.sin(pa) * 40
    s.append(f"<g transform='translate({fx:.0f},{fy:.0f}) rotate({t * 20:.0f})'><path d='M-34 -6 Q-30 -28 0 -26 Q34 -24 36 2 Q32 26 2 24 Q-36 22 -34 -6 Z' "
             f"fill='#9b8673' stroke='{INK}' stroke-width='6'/><circle cx='-8' cy='-6' r='7' fill='#7d6a59'/><circle cx='14' cy='8' r='5' fill='#7d6a59'/></g>")
    s.append(f"<circle cx='{CX}' cy='{CY}' r='{R * 1.25:.0f}' fill='url(#glowR)' opacity='{1 - cover:.2f}'/>")
    s.append(sonda(t, False))
    hr = R * lerp(1.0, 1.45, cover)
    if cover > 0:
        s.append(f"<circle cx='{CX}' cy='{CY}' r='{hr:.0f}' fill='url(#halo)'/>")
    s.append(marte(t))
    # motas de polvo que salen volando en la revelación
    if cover > 0:
        for a, d, pr, sp in MOTAS:
            aa = a + t * sp
            dd = R * (d + 0.15 * math.sin(t * 2 + a))
            s.append(f"<circle cx='{CX + math.cos(aa) * dd:.0f}' cy='{CY + math.sin(aa) * dd * 0.9:.0f}' r='{pr:.1f}' fill='#f0c48a' opacity='{0.85 * cover:.2f}'/>")
    s.append(sonda(t, True))
    s.append("</g></g></svg>")
    return "".join(s)
