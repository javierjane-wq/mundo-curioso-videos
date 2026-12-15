"""Ganímedes, la luna más grande del sistema solar, es más grande que el planeta Mercurio.

Ganímedes (gris pardo con franjas claras estriadas) entra desde la izquierda delante de Júpiter;
Mercurio (gris con cráteres) llega desde la derecha junto al resplandor del Sol. Se ponen lado a
lado sobre la misma línea, Mercurio se hincha intentando ganar… y en la REVELACION Ganímedes brilla,
aparece la guía amarilla de altura por encima de Mercurio y la cámara se acerca.
Tamaños a escala real: Ganímedes ~5.260 km (r 200 px), Mercurio ~4.880 km (r 185 px).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso, zoom

DUR = 10.0
REVELACION = 7.0    # Ganímedes brilla y gana: golpe musical
MUSICA = 5

BASE_Y = 1700                      # línea donde se apoyan las dos esferas
RG, RM = 200, 185                  # radios a escala (5.260 / 4.880 km)
GX, MX = 320, 790                  # posición final de cada uno

rng = np.random.default_rng(15)
STARS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(110)]
ROCAS = [(rng.uniform(0, W), rng.uniform(1050, 1900), rng.uniform(6, 14), rng.uniform(15, 40), rng.uniform(0, 6.28)) for _ in range(9)]
CHISPAS = [(rng.uniform(0, 6.28), rng.uniform(260, 520), rng.uniform(5, 11)) for _ in range(26)]
# cráteres de Mercurio (en coordenadas relativas al radio, -1..1)
CRAT_M = [(-0.45, -0.35, 0.20), (0.30, -0.50, 0.14), (0.45, 0.30, 0.22), (-0.30, 0.48, 0.12),
          (-0.70, 0.10, 0.11), (0.70, -0.15, 0.09), (0.15, 0.70, 0.10),
          (-0.05, -0.75, 0.09), (0.85, 0.45, 0.08), (-0.80, -0.55, 0.08), (1.05, -0.40, 0.13)]
# manchas oscuras (regiones antiguas) de Ganímedes
MANCHAS_G = [(-0.40, -0.40, 0.42, 0.30, -20), (0.45, 0.25, 0.40, 0.28, 25), (-0.25, 0.55, 0.30, 0.20, 10),
             (0.95, -0.35, 0.35, 0.25, -10), (1.35, 0.30, 0.30, 0.22, 15)]
CRAT_G = [(0.20, -0.55, 0.07), (-0.60, 0.20, 0.06), (0.60, 0.60, 0.05), (1.10, 0.05, 0.06), (-0.05, 0.20, 0.05)]


def estrellas(t, brillo):
    out = []
    for sx, sy, sr, ph in STARS:
        a = (0.45 + 0.4 * math.sin(t * 2.6 + ph)) * brillo
        out.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#ffffff' opacity='{clamp(a):.2f}'/>")
    return "".join(out)


def jupiter(t):
    """Júpiter de fondo (detrás de Ganímedes), con bandas que se deslizan y su gran mancha."""
    cx, cy, r = 150, 1020, 260
    d = (t * 18) % 240
    g = [f"<clipPath id='cj'><circle cx='{cx}' cy='{cy}' r='{r}'/></clipPath>",
         f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#e8c79a'/>",
         "<g clip-path='url(#cj)'>"]
    bandas = [(-215, 40, '#c98b5a'), (-150, 28, '#f3dcb8'), (-95, 44, '#b8714a'), (-30, 30, '#f0d2a6'),
              (25, 46, '#c4824f'), (90, 26, '#f6e2c0'), (140, 40, '#a9653f'), (200, 34, '#dcae7e')]
    for by, bh, col in bandas:
        y = cy + by
        g.append(f"<path d='M{cx - r - 260 + d:.0f} {y} q60 -10 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 "
                 f"l0 {bh} q-60 10 -120 0 t-120 0 t-120 0 t-120 0 t-120 0 t-120 0 t-120 0 Z' fill='{col}'/>")
    mx = cx + 60 + 10 * math.sin(t * 0.8)
    g.append(f"<ellipse cx='{mx:.0f}' cy='{cy + 95}' rx='62' ry='34' fill='#c0503a' stroke='{INK}' stroke-width='5'/>")
    g.append(f"<ellipse cx='{mx:.0f}' cy='{cy + 95}' rx='34' ry='16' fill='#de7a5c'/>")
    # sombra del lado de la noche
    g.append(f"<circle cx='{cx - 70}' cy='{cy}' r='{r + 40}' fill='#1a1030' opacity='0.28'/>")
    g.append("</g>")
    g.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(g)


def sol(t, k):
    """Resplandor del Sol que asoma por la derecha (Mercurio es el planeta más cercano al Sol)."""
    cx, cy = 1150, 1060
    r = 150 + 6 * pulso(t, 1.6)
    rayos = "".join(
        f"<path d='M0 {-r - 20:.0f} L18 {-r - 75:.0f} L-18 {-r - 75:.0f} Z' fill='#ffd23f' stroke='{INK}' stroke-width='5' "
        f"transform='rotate({a + t * 12:.1f})'/>" for a in range(0, 360, 30))
    return (f"<circle cx='{cx}' cy='{cy}' r='{r * 3.2:.0f}' fill='url(#solglow)'/>"
            f"<g transform='translate({cx},{cy})'>{rayos}</g>"
            f"<circle cx='{cx}' cy='{cy}' r='{r:.0f}' fill='{mix('#ffb627', '#ffe27a', k)}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{r * 0.7:.0f}' fill='#fff0a8' opacity='0.6'/>")


def cara(r, t, mira, blink_off, sorpresa=0.0, sonrisa=1.0):
    """Ojos grandes que parpadean, coloretes y boca. mira: -1 izquierda … 1 derecha."""
    per = 2.9 + blink_off
    blink = 0.12 if ((t + blink_off) % per) < 0.13 else 1.0
    ex, ey, er = 0.34 * r, -0.08 * r, 0.17 * r
    lx = mira * er * 0.35
    s = []
    for sx in (-1, 1):
        s.append(f"<ellipse cx='{sx * ex:.1f}' cy='{ey:.1f}' rx='{er:.1f}' ry='{er * 1.15 * blink:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            s.append(f"<circle cx='{sx * ex + lx:.1f}' cy='{ey + er * 0.1:.1f}' r='{er * 0.55:.1f}' fill='{INK}'/>")
            s.append(f"<circle cx='{sx * ex + lx - er * 0.2:.1f}' cy='{ey - er * 0.15:.1f}' r='{er * 0.2:.1f}' fill='#ffffff'/>")
        s.append(f"<ellipse cx='{sx * (ex + er * 0.55):.1f}' cy='{ey + er * 1.6:.1f}' rx='{er * 0.55:.1f}' ry='{er * 0.3:.1f}' fill='#ff8a8a' opacity='0.6'/>")
    my = 0.32 * r
    if sorpresa > 0.5:
        s.append(f"<ellipse cx='0' cy='{my:.1f}' rx='{r * 0.08:.1f}' ry='{r * 0.11:.1f}' fill='#5a1e1e' stroke='{INK}' stroke-width='5'/>")
    else:
        w = r * 0.2; h = r * 0.14 * sonrisa
        s.append(f"<path d='M{-w:.1f} {my:.1f} Q0 {my + h:.1f} {w:.1f} {my:.1f}' fill='{'#7a2a2a' if sonrisa > 1.2 else 'none'}' "
                 f"stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    return "".join(s)


def ganimedes(t, x, y, brillo):
    r = RG
    giro = (t * 12) % (2 * r)   # la superficie se desplaza: la luna gira
    base = mix("#8f8170", "#b7a690", brillo)
    claro = mix("#c9bfae", "#efe6d4", brillo)
    oscuro = mix("#5e5246", "#7c6b59", brillo)
    g = [f"<g transform='translate({x:.1f},{y:.1f})'>",
         f"<clipPath id='cg'><circle r='{r}'/></clipPath>",
         f"<circle r='{r}' fill='{claro}'/>",
         "<g clip-path='url(#cg)'>"]
    for rep in (0, -2 * r):
        for mx, my, rx, ry, rot in MANCHAS_G:
            cx = mx * r + giro + rep
            g.append(f"<ellipse cx='{cx:.1f}' cy='{my * r:.1f}' rx='{rx * r:.1f}' ry='{ry * r:.1f}' fill='{oscuro}' "
                     f"transform='rotate({rot} {cx:.1f} {my * r:.1f})'/>")
        # surcos claros (terreno estriado)
        for i in range(6):
            yy = -0.6 * r + i * 0.24 * r
            x0 = -1.2 * r + giro + rep + (i % 2) * 40
            g.append(f"<path d='M{x0:.0f} {yy:.0f} q{0.4 * r:.0f} -18 {0.8 * r:.0f} 0' fill='none' stroke='{base}' stroke-width='7' stroke-linecap='round'/>")
        for cx, cy, cr in CRAT_G:
            px = cx * r + giro + rep
            g.append(f"<circle cx='{px:.1f}' cy='{cy * r:.1f}' r='{cr * r * 1.8:.1f}' fill='#ffffff' opacity='0.35'/>"
                     f"<circle cx='{px:.1f}' cy='{cy * r:.1f}' r='{cr * r * 0.8:.1f}' fill='#f4eee2' opacity='0.8'/>")
    # sombreado de volumen
    g.append(f"<circle cx='{-0.35 * r:.0f}' cy='{-0.1 * r:.0f}' r='{r * 1.25:.0f}' fill='none' stroke='#2a1a3a' stroke-width='{0.5 * r:.0f}' opacity='0.18'/>")
    g.append(f"<ellipse cx='{-0.35 * r:.0f}' cy='{-0.45 * r:.0f}' rx='{0.22 * r:.0f}' ry='{0.12 * r:.0f}' fill='#ffffff' opacity='0.45'/>")
    g.append("</g>")
    g.append(f"<circle r='{r}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    mira = lerp(0.0, 1.0, seg(t, 2.6, 3.4)) - lerp(0, 1.0, seg(t, 7.0, 7.4))
    g.append(cara(r, t, mira, 0.0, sonrisa=lerp(1.0, 1.8, seg(t, 7.0, 7.4))))
    g.append("</g>")
    return "".join(g)


def mercurio(t, x, y, esc, sorpresa):
    r = RM
    giro = (t * 9) % (2 * r)
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({esc:.4f})'>",
         f"<clipPath id='cm'><circle r='{r}'/></clipPath>",
         f"<circle r='{r}' fill='#a3998f'/>",
         "<g clip-path='url(#cm)'>",
         f"<ellipse cx='{0.3 * r:.0f}' cy='{0.35 * r:.0f}' rx='{0.6 * r:.0f}' ry='{0.35 * r:.0f}' fill='#8b8178'/>"]
    for rep in (0, -2 * r):
        for cx, cy, cr in CRAT_M:
            px = cx * r - giro - rep
            g.append(f"<circle cx='{px:.1f}' cy='{cy * r:.1f}' r='{cr * r:.1f}' fill='#8d847a' stroke='#6f665e' stroke-width='3'/>"
                     f"<circle cx='{px + cr * r * 0.2:.1f}' cy='{cy * r + cr * r * 0.2:.1f}' r='{cr * r * 0.65:.1f}' fill='#968c82'/>")
    # luz del Sol por la derecha
    g.append(f"<circle cx='{-0.45 * r:.0f}' cy='{0.05 * r:.0f}' r='{r * 1.3:.0f}' fill='none' stroke='#2a1a3a' stroke-width='{0.55 * r:.0f}' opacity='0.2'/>")
    g.append(f"<ellipse cx='{0.4 * r:.0f}' cy='{-0.45 * r:.0f}' rx='{0.2 * r:.0f}' ry='{0.11 * r:.0f}' fill='#ffffff' opacity='0.4'/>")
    g.append("</g>")
    g.append(f"<circle r='{r}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    mira = -lerp(0, 1, seg(t, 4.0, 4.6))
    g.append(cara(r, t, mira, 0.9, sorpresa=sorpresa))
    g.append("</g>")
    return "".join(g)


def frame(t):
    rev = seg(t, 7.0, 7.6)
    # cielo: espacio violeta que se ilumina un poco en la revelación
    top = mix("#0b0b2a", "#1c1650", rev); mid = mix("#1d1648", "#33217a", rev); low = mix("#2a1d55", "#4a2c8c", rev)
    defs = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
            f"<stop offset='0.55' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>"
            "<radialGradient id='solglow'><stop offset='0' stop-color='#fff3b0' stop-opacity='0.85'/>"
            "<stop offset='0.4' stop-color='#ffb347' stop-opacity='0.35'/><stop offset='1' stop-color='#ff7a3c' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff6c8' stop-opacity='{0.9 * rev:.3f}'/>"
            f"<stop offset='0.45' stop-color='#ffd23f' stop-opacity='{0.55 * rev:.3f}'/>"
            f"<stop offset='1' stop-color='#ff9f1c' stop-opacity='0'/></radialGradient>"
            "<radialGradient id='neb'><stop offset='0' stop-color='#6b4bd1' stop-opacity='0.45'/>"
            "<stop offset='1' stop-color='#6b4bd1' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#sky)'/>",
         f"<ellipse cx='{300 + 30 * math.sin(t * 0.4):.0f}' cy='520' rx='520' ry='300' fill='url(#neb)'/>",
         f"<ellipse cx='{850 - 30 * math.sin(t * 0.4):.0f}' cy='780' rx='420' ry='240' fill='url(#neb)'/>",
         estrellas(t, 1.0 + 0.4 * rev)]

    # entrada de Ganímedes (izquierda) y Mercurio (derecha)
    gx = lerp(-40, GX, seg(t, 0, 2.0)) + 4 * pulso(t, 2.2)
    gy = BASE_Y - RG + (0 if t > 2.0 else -18 * math.sin(t * 6) * (1 - seg(t, 0, 2.0)))
    mx = lerp(1300, MX, seg(t, 1.9, 3.7)) + 4 * pulso(t, 2.0, 0.5)
    my = BASE_Y - RM
    # Mercurio se hincha intentando ganar (5,2-6,8) y se desinfla en la revelación
    hincha = 0.05 * seg(t, 5.2, 6.2) * (1 - seg(t, 6.7, 7.1)) + 0.012 * pulso(t, 0.35) * seg(t, 5.2, 5.6) * (1 - seg(t, 6.7, 7.0))
    esc_m = 1 + hincha
    my_c = BASE_Y - RM * esc_m

    cuerpo = [jupiter(t), sol(t, rev)]
    # rocas del espacio que pasan
    for rx, ry, rr, sp, ph in ROCAS:
        xx = (rx + t * sp) % (W + 100) - 50
        yy = ry + 10 * math.sin(t + ph)
        cuerpo.append(f"<ellipse cx='{xx:.0f}' cy='{yy:.0f}' rx='{rr:.1f}' ry='{rr * 0.75:.1f}' fill='#6e6488' stroke='{INK}' stroke-width='4' "
                      f"transform='rotate({(t * 40 + ph * 50) % 360:.0f} {xx:.0f} {yy:.0f})'/>")
    # línea de apoyo (comparación de tamaños)
    ap = seg(t, 4.6, 5.4)
    if ap > 0:
        x1, x2 = 80, lerp(80, 1000, ap)
        cuerpo.append(f"<line x1='{x1}' y1='{BASE_Y + 14}' x2='{x2:.0f}' y2='{BASE_Y + 14}' stroke='{INK}' stroke-width='16' stroke-linecap='round'/>"
                      f"<line x1='{x1}' y1='{BASE_Y + 14}' x2='{x2:.0f}' y2='{BASE_Y + 14}' stroke='#9fe3ff' stroke-width='8' stroke-linecap='round'/>")
    # sombras suaves
    cuerpo.append(f"<ellipse cx='{gx:.0f}' cy='{BASE_Y + 40}' rx='{RG * 0.9:.0f}' ry='18' fill='#000' opacity='0.25'/>")
    cuerpo.append(f"<ellipse cx='{mx:.0f}' cy='{BASE_Y + 40}' rx='{RM * 0.9:.0f}' ry='17' fill='#000' opacity='0.25'/>")
    # halo de Ganímedes en la revelación
    if rev > 0:
        cuerpo.append(f"<circle cx='{gx:.0f}' cy='{gy:.0f}' r='{RG * lerp(1.0, 1.9, rev) + 10 * pulso(t, 0.6):.0f}' fill='url(#halo)'/>")
        for ang, dist, cr in CHISPAS:
            k = seg(t, 7.0, 8.6)
            d = lerp(RG * 0.9, dist, k)
            a = ang + t * 0.5
            cuerpo.append(f"<g transform='translate({gx + d * math.cos(a):.0f},{gy + d * math.sin(a) * 0.8:.0f}) rotate({t * 90:.0f})'>"
                          f"<path d='M0 {-cr * 2:.1f} L{cr * 0.6:.1f} 0 L0 {cr * 2:.1f} L{-cr * 0.6:.1f} 0 Z' fill='#fff3a0' opacity='{clamp(1.2 - k * 0.6):.2f}'/></g>")
    cuerpo.append(ganimedes(t, gx, gy, rev))
    cuerpo.append(mercurio(t, mx, my_c, esc_m, sorpresa=1.0 if t > 7.1 else 0.0))
    # guías de altura: la de Ganímedes (amarilla) queda por encima de la de Mercurio (blanca)
    gu = seg(t, 6.0, 6.8)
    if gu > 0:
        top_m = BASE_Y - 2 * RM * esc_m
        xa, xb = MX - RM - 30, lerp(MX - RM - 30, MX + RM + 30, gu)
        cuerpo.append(f"<line x1='{xa:.0f}' y1='{top_m:.0f}' x2='{xb:.0f}' y2='{top_m:.0f}' stroke='#ffffff' stroke-width='7' stroke-dasharray='22 14' opacity='0.9'/>")
    gl = seg(t, 7.0, 7.6)
    if gl > 0:
        top_g = BASE_Y - 2 * RG
        xa, xb = GX - RG - 20, lerp(GX - RG - 20, MX + RM + 40, gl)
        cuerpo.append(f"<line x1='{xa:.0f}' y1='{top_g:.0f}' x2='{xb:.0f}' y2='{top_g:.0f}' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
                      f"<line x1='{xa:.0f}' y1='{top_g:.0f}' x2='{xb:.0f}' y2='{top_g:.0f}' stroke='#ffd23f' stroke-width='10' stroke-linecap='round'/>")
        # flecha que marca la diferencia sobre Mercurio
        ax = MX + RM + 40
        cuerpo.append(f"<g opacity='{gl:.2f}'><path d='M{ax} {top_g + 6} L{ax} {BASE_Y - 2 * RM - 6}' stroke='#ffd23f' stroke-width='8'/>"
                      f"<path d='M{ax - 16} {top_g + 26} L{ax} {top_g + 4} L{ax + 16} {top_g + 26}' fill='none' stroke='#ffd23f' stroke-width='8' stroke-linecap='round'/></g>")
    z = 1 + 0.13 * seg(t, 7.0, 9.6)
    s.append(zoom(550, 1500, z, "".join(cuerpo)))
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>{''.join(s)}</svg>"
