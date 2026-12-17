"""Mercurio, el planeta más cercano al Sol, arde de día (~430 °C) pero guarda hielo de agua en cráteres
de su polo norte que nunca ven el Sol (MESSENGER, NASA, 2012).

Mercurio (gris con cráteres y cara) sube desde abajo junto al Sol enorme de la izquierda. Su lado de día
se pone al rojo, suda y jadea entre ondas de calor. Luego la cámara se acerca a un cráter oscuro de su
polo norte (arriba), llega una sonda original con parasol… y en la REVELACION el cráter se ilumina de
azul hielo, brotan cristales y destellos, Mercurio sonríe y todo se enfría.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso, rebote, zoom

DUR = 10.0
REVELACION = 7.3    # el cráter brilla de hielo: golpe musical
MUSICA = 4

PX, PY, PR = 560, 1450, 300            # Mercurio
CX, CY = 600, 1228                     # cráter del polo norte (centro del zoom)
SX, SY, SR = -140, 1230, 330           # Sol (asoma por la izquierda)

rng = np.random.default_rng(31)
STARS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(120)]
# cráteres de Mercurio (relativos al radio)
CRAT = [(-0.80, -0.05, 0.12), (-0.56, -0.60, 0.10), (0.66, -0.50, 0.11), (0.84, 0.18, 0.09),
        (-0.70, 0.46, 0.12), (0.55, 0.68, 0.12), (-0.22, 0.86, 0.08), (0.12, 0.92, 0.06)]
HEAT = [(rng.uniform(0, 1), rng.uniform(0.4, 1.2)) for _ in range(7)]
CRIST = [(-62, 8, 26), (-30, 0, 40), (0, 6, 30), (30, -2, 44), (62, 8, 28), (-12, 12, 20), (48, 12, 18)]
CHISPAS = [(rng.uniform(0, 6.28), rng.uniform(80, 260), rng.uniform(7, 14)) for _ in range(18)]


def estrellas(t, brillo):
    out = []
    for sx, sy, sr, ph in STARS:
        a = (0.45 + 0.4 * math.sin(t * 2.4 + ph)) * brillo
        out.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#ffffff' opacity='{clamp(a):.2f}'/>")
    return "".join(out)


def sol(t, calor):
    rot = t * 12
    g = [f"<circle cx='{SX}' cy='{SY}' r='{SR * 2.3:.0f}' fill='url(#solglow)'/>",
         f"<g transform='translate({SX},{SY}) rotate({rot:.1f})'>"]
    for i in range(16):
        a = i * 22.5
        lr = SR + 70 + 25 * math.sin(t * 4 + i)
        g.append(f"<path d='M{SR - 10} -26 L{lr:.0f} 0 L{SR - 10} 26 Z' fill='#ffb52e' stroke='{INK}' stroke-width='6' "
                 f"stroke-linejoin='round' transform='rotate({a})'/>")
    g.append("</g>")
    s = 1 + 0.025 * pulso(t, 1.2)
    g.append(f"<circle cx='{SX}' cy='{SY}' r='{SR * s:.0f}' fill='url(#solcuerpo)' stroke='{INK}' stroke-width='{LW}'/>")
    for k, (dx, dy, rr) in enumerate([(150, -120, 40), (220, 60, 28), (110, 170, 34)]):
        g.append(f"<circle cx='{SX + dx}' cy='{SY + dy}' r='{rr}' fill='#ffe58a' opacity='0.7'/>")
    return "".join(g)


def ondas_calor(t, calor, y0):
    if calor < 0.02:
        return ""
    g = []
    for i, (ph, sp) in enumerate(HEAT):
        k = ((t * sp * 0.6 + ph) % 1.0)
        x = PX - PR * 0.95 + i * 42
        y = y0 - 40 - k * 260 + abs(x - PX) * 0.5
        a = calor * (1 - k) * 0.9
        g.append(f"<path d='M{x:.0f} {y:.0f} q14 -22 0 -44 t0 -44 t0 -44' fill='none' stroke='#ff8a3d' "
                 f"stroke-width='9' stroke-linecap='round' opacity='{a:.2f}'/>")
    return "".join(g)


def mercurio(t, calor, hielo):
    entra = ease(seg(t, 0, 1.6))
    y = PY + lerp(260, 0, entra) + 6 * math.sin(t * 2.2)
    dy = y - PY
    g = [f"<g transform='translate(0,{dy:.1f})'>"]
    g.append(ondas_calor(t, calor, PY - PR * 0.2))
    g.append(f"<clipPath id='cm'><circle cx='{PX}' cy='{PY}' r='{PR}'/></clipPath>")
    g.append(f"<circle cx='{PX}' cy='{PY}' r='{PR}' fill='url(#merc)'/>")
    g.append("<g clip-path='url(#cm)'>")
    # cráteres
    for cx, cy, cr in CRAT:
        x, yy, r = PX + cx * PR, PY + cy * PR, cr * PR
        g.append(f"<circle cx='{x:.0f}' cy='{yy:.0f}' r='{r:.0f}' fill='{mix('#8a8796', '#c0663a', calor * clamp(-cx + 0.3))}' "
                 f"stroke='{INK}' stroke-width='6'/>")
        g.append(f"<path d='M{x - r * 0.8:.0f} {yy - r * 0.2:.0f} A{r:.0f} {r:.0f} 0 0 1 {x + r * 0.8:.0f} {yy - r * 0.2:.0f}' "
                 f"fill='none' stroke='#5e5b6a' stroke-width='10' opacity='0.6'/>")
    # lado de noche (derecha)
    g.append(f"<circle cx='{PX + PR * 1.15:.0f}' cy='{PY}' r='{PR * 1.05:.0f}' fill='#1b1838' opacity='0.42'/>")
    g.append("</g>")
    g.append(f"<circle cx='{PX}' cy='{PY}' r='{PR}' fill='none' stroke='{INK}' stroke-width='{LW + 2}'/>")
    # cráter del polo norte (en el borde de arriba)
    cx, cy = CX, CY + 2
    g.append(f"<ellipse cx='{cx}' cy='{cy}' rx='112' ry='40' fill='#77748a' stroke='{INK}' stroke-width='7'/>")
    suelo = mix("#151428", "#a8e8ff", hielo)
    g.append(f"<ellipse cx='{cx}' cy='{cy + 4}' rx='88' ry='27' fill='{suelo}' stroke='{INK}' stroke-width='5'/>")
    if hielo > 0.01:
        g.append(f"<clipPath id='ck'><ellipse cx='{cx}' cy='{cy + 4}' rx='88' ry='27'/></clipPath>")
        g.append(f"<ellipse cx='{cx}' cy='{cy + 10}' rx='70' ry='16' fill='#e9fbff' opacity='{0.8 * hielo:.2f}' clip-path='url(#ck)'/>")
        for i, (ox, oy, hh) in enumerate(CRIST):
            k = rebote(t, REVELACION + 0.05 + i * 0.07, 0.45)
            if k <= 0:
                continue
            h = hh * k
            bx, by = cx + ox, cy + 8 + oy * 0.6
            g.append(f"<path d='M{bx - 11:.0f} {by:.0f} L{bx - 7:.0f} {by - h * 0.75:.0f} L{bx:.0f} {by - h:.0f} "
                     f"L{bx + 7:.0f} {by - h * 0.75:.0f} L{bx + 11:.0f} {by:.0f} Z' fill='#c9f3ff' stroke='{INK}' "
                     f"stroke-width='5' stroke-linejoin='round'/>")
            g.append(f"<path d='M{bx - 2:.0f} {by - 4:.0f} L{bx - 1:.0f} {by - h * 0.7:.0f}' stroke='#ffffff' stroke-width='4' "
                     f"stroke-linecap='round'/>")
    # sombra del borde sobre el cráter (antes del hielo)
    g.append(f"<path d='M{cx - 88} {cy + 4} A88 27 0 0 1 {cx + 88} {cy + 4} Z' fill='#0b0a18' opacity='{0.55 * (1 - hielo):.2f}'/>")
    # cara
    ex1, ex2, ey = PX - 90, PX + 70, PY + 10
    look = lerp(0, -10, seg(t, 1.5, 2.5)) + lerp(0, 10, seg(t, 5.0, 5.8))
    look_y = lerp(0, -16, seg(t, 5.0, 5.8))
    blink = 0.12 if ((t + 0.5) % 2.9) < 0.12 or abs(t - 6.2) < 0.06 else 1.0
    squint = 1 - 0.35 * calor * (1 - hielo)
    sorpresa = 1 + 0.25 * seg(t, REVELACION, REVELACION + 0.3) * (1 - seg(t, 8.4, 9.0))
    for ex in (ex1, ex2):
        sy = blink * squint * sorpresa
        g.append(f"<g transform='translate({ex},{ey}) scale(1,{sy:.3f})'>"
                 f"<ellipse rx='{48 * sorpresa:.0f}' ry='54' fill='#ffffff' stroke='{INK}' stroke-width='7'/>"
                 f"<circle cx='{look:.1f}' cy='{look_y:.1f}' r='25' fill='#1e1a2e'/>"
                 f"<circle cx='{look - 8:.1f}' cy='{look_y - 9:.1f}' r='9' fill='#ffffff'/></g>")
    # cejas
    ceja = lerp(0, 12, calor * (1 - hielo)) - 14 * seg(t, REVELACION, REVELACION + 0.3)
    for ex, sgn in ((ex1, 1), (ex2, -1)):
        g.append(f"<path d='M{ex - 40} {ey - 78 + ceja * sgn * 0.6:.0f} Q{ex} {ey - 96 + ceja:.0f} {ex + 40} {ey - 78 - ceja * sgn * 0.6:.0f}' "
                 f"fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    # mejillas
    mej = mix("#ff9aa2", "#ff6b3d", calor * (1 - hielo))
    g.append(f"<ellipse cx='{ex1 - 30}' cy='{ey + 72}' rx='34' ry='20' fill='{mej}' opacity='0.75'/>")
    g.append(f"<ellipse cx='{ex2 + 30}' cy='{ey + 72}' rx='34' ry='20' fill='{mej}' opacity='0.75'/>")
    # boca: sonrisa -> jadeo -> "¡oh!" -> sonrisa grande
    mx, my = PX - 10, ey + 110
    if t >= REVELACION + 0.6:
        g.append(f"<path d='M{mx - 70} {my - 8} Q{mx} {my + 70} {mx + 70} {my - 8} Z' fill='#7a1f2b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M{mx - 30} {my + 26} Q{mx} {my + 10} {mx + 30} {my + 26} Q{mx} {my + 46} {mx - 30} {my + 26} Z' fill='#ff7f8f'/>")
    elif t >= REVELACION:
        g.append(f"<ellipse cx='{mx}' cy='{my + 10}' rx='30' ry='38' fill='#7a1f2b' stroke='{INK}' stroke-width='7'/>")
    elif calor > 0.3:
        a = 18 + 10 * abs(math.sin(t * 7))
        g.append(f"<ellipse cx='{mx}' cy='{my + 6}' rx='44' ry='{a:.0f}' fill='#7a1f2b' stroke='{INK}' stroke-width='7'/>"
                 f"<ellipse cx='{mx + 8}' cy='{my + 6 + a * 0.5:.0f}' rx='22' ry='{a * 0.45:.0f}' fill='#ff7f8f'/>")
    else:
        g.append(f"<path d='M{mx - 50} {my} Q{mx} {my + 42} {mx + 50} {my}' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    # gotas de sudor
    sudor = calor * (1 - hielo)
    if sudor > 0.05:
        for i, (ox, ph) in enumerate(((-190, 0.0), (150, 0.45), (-150, 0.8))):
            k = (t * 0.9 + ph) % 1.0
            x, yy = PX + ox, PY - 110 + k * 120
            g.append(f"<path d='M{x} {yy - 26:.0f} Q{x + 16} {yy:.0f} {x} {yy + 10:.0f} Q{x - 16} {yy:.0f} {x} {yy - 26:.0f} Z' "
                     f"fill='#8fd8ff' stroke='{INK}' stroke-width='5' opacity='{sudor * (1 - k * 0.6):.2f}'/>")
    g.append("</g>")
    return "".join(g)


def sonda(t):
    """Sonda original: cuerpo dorado, parasol blanco hacia el Sol, dos paneles y luz que parpadea."""
    k = seg(t, 3.6, 6.4)
    if k <= 0:
        return ""
    x = lerp(1250, 830, k) + 8 * math.sin(t * 1.7)
    y = lerp(1060, 1010, k) + 10 * math.sin(t * 2.3)
    rot = lerp(14, -6, k) + 3 * math.sin(t * 1.3)
    luz = "#ff4f5e" if (t % 0.8) < 0.4 else "#ffd23f"
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale(0.9)'>"
            f"<rect x='40' y='-14' width='130' height='28' rx='6' fill='#2e5c9a' stroke='{INK}' stroke-width='6'/>"
            f"<line x1='83' y1='-12' x2='83' y2='12' stroke='#8fb3e8' stroke-width='4'/><line x1='126' y1='-12' x2='126' y2='12' stroke='#8fb3e8' stroke-width='4'/>"
            f"<rect x='-40' y='-38' width='80' height='70' rx='10' fill='#f2b632' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-40 -20 L40 -20 M-40 8 L40 8' stroke='#c98a1a' stroke-width='4'/>"
            f"<path d='M-62 -62 Q-80 -5 -62 52 L-48 50 Q-62 -5 -48 -60 Z' fill='#f4f1ea' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<line x1='0' y1='-38' x2='0' y2='-70' stroke='{INK}' stroke-width='6'/>"
            f"<circle cx='0' cy='-76' r='10' fill='{luz}' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='0' cy='44' r='9' fill='#cfd6df' stroke='{INK}' stroke-width='5'/></g>")


def frame(t):
    calor = seg(t, 2.2, 3.6) * (1 - seg(t, REVELACION, REVELACION + 0.6))
    hielo = seg(t, REVELACION, REVELACION + 0.5)
    frio = seg(t, REVELACION, 8.1)
    top = mix("#140d2e", "#0a1a3a", frio); bot = mix("#3a1838", "#123a66", frio)
    hot_col = mix("#a9a6b4", "#f08a4b", calor)
    defs = (f"<linearGradient id='bg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='1' stop-color='{bot}'/></linearGradient>"
            "<radialGradient id='solglow'><stop offset='0' stop-color='#fff2b0' stop-opacity='0.9'/>"
            f"<stop offset='0.45' stop-color='#ff9b3d' stop-opacity='{0.45 + 0.2 * calor:.2f}'/>"
            "<stop offset='1' stop-color='#ff5a2a' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='solcuerpo' cx='0.6' cy='0.45'><stop offset='0' stop-color='#fff6c2'/>"
            "<stop offset='0.6' stop-color='#ffd23f'/><stop offset='1' stop-color='#ff9a2e'/></radialGradient>"
            f"<linearGradient id='merc' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='{hot_col}'/>"
            f"<stop offset='0.55' stop-color='{mix('#a9a6b4', '#c99a80', calor)}'/><stop offset='1' stop-color='#8e8b9c'/></linearGradient>"
            "<radialGradient id='halo'><stop offset='0' stop-color='#eaffff' stop-opacity='0.95'/>"
            "<stop offset='0.35' stop-color='#7fdcff' stop-opacity='0.6'/><stop offset='1' stop-color='#2a7fd0' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#bg)'/>", estrellas(t, 1.0)]
    # nebulosa suave arriba (fondo tranquilo)
    s.append(f"<ellipse cx='{760 + 30 * math.sin(t * 0.4):.0f}' cy='520' rx='420' ry='160' fill='{mix('#5a2a6a', '#2a5a9a', frio)}' opacity='0.28'/>")
    s.append(f"<ellipse cx='{300 + 25 * math.sin(t * 0.5 + 1):.0f}' cy='760' rx='360' ry='120' fill='{mix('#6a2a4a', '#2a6a8a', frio)}' opacity='0.22'/>")
    z = 1 + 0.28 * seg(t, 4.8, 7.1) + 0.3 * seg(t, REVELACION, 8.1)
    escena = [sol(t, calor), mercurio(t, calor, hielo)]
    # halo de hielo y chispas en la revelación
    if hielo > 0.01:
        escena.append(f"<ellipse cx='{CX}' cy='{CY}' rx='{lerp(60, 300, hielo):.0f}' ry='{lerp(30, 170, hielo):.0f}' fill='url(#halo)' "
                      f"opacity='{0.9 * hielo * (0.85 + 0.15 * math.sin(t * 6)):.2f}'/>")
    s.append(zoom(CX, CY, z, "".join(escena)))
    # destellos de hielo (fuera del zoom para que no crezcan)
    if t >= REVELACION:
        for a, d, r in CHISPAS:
            k = clamp((t - REVELACION) / 1.4)
            dd = d * ease(k) * 1.2
            x, y = CX + math.cos(a) * dd * 1.3, CY + math.sin(a) * dd * 0.55
            if y < 1010:
                y = 1010 + (1010 - y) * 0.3
            tw = 0.6 + 0.4 * math.sin(t * 9 + a * 3)
            rr = r * tw * (1 - 0.4 * k)
            s.append(f"<path d='M{x:.0f} {y - rr * 2:.0f} L{x + rr * 0.45:.0f} {y - rr * 0.45:.0f} L{x + rr * 2:.0f} {y:.0f} "
                     f"L{x + rr * 0.45:.0f} {y + rr * 0.45:.0f} L{x:.0f} {y + rr * 2:.0f} L{x - rr * 0.45:.0f} {y + rr * 0.45:.0f} "
                     f"L{x - rr * 2:.0f} {y:.0f} L{x - rr * 0.45:.0f} {y - rr * 0.45:.0f} Z' fill='#ffffff' opacity='{0.9 * tw:.2f}'/>")
    s.append(sonda(t))
    # tinte cálido / frío de toda la escena
    s.append(f"<rect width='{W}' height='{H}' fill='#ff7a2a' opacity='{0.10 * calor * (1 - frio):.3f}'/>")
    s.append(f"<rect width='{W}' height='{H}' fill='#4fb6ff' opacity='{0.08 * frio:.3f}'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{''.join(s)}</svg>")
