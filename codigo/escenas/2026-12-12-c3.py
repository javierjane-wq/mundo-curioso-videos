"""El «pum-pum» del corazón lo hacen sus válvulas al cerrarse: el primer ruido («lub») es el cierre de
las válvulas mitral y tricúspide, y el segundo («dub») el de las válvulas aórtica y pulmonar
(MedlinePlus «Heart sounds»: "These sounds are due to the closing of the valves of the heart";
LibreTexts Anatomy and Physiology 17.4C «Heart Sounds»).

0-2,5  un corazón simpático sube desde abajo latiendo (pum-pum) con ondas de sonido; glóbulos rojos flotan
2,5-5  sigue latiendo; mira a un lado y a otro, las ondas salen en cada latido
5-7    se ilumina por dentro, como en rayos X: algo brilla donde están las válvulas; mira hacia arriba
7,0    REVELACION: aparecen dos válvulas (puertecitas de tres hojas) que se cierran de golpe en cada
       latido con destellos amarillos; el fondo se ilumina y la cámara se acerca
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, rebote

DUR = 10.0
REVELACION = 7.0
MUSICA = 6

CX, CY = 540, 1480           # centro del corazón
PER = 0.9                    # un latido cada 0,9 s
LUB, DUB = 0.10, 0.40        # dentro de cada periodo: primer y segundo ruido

rng = np.random.default_rng(12)
CELLS = [(rng.uniform(-100, 1180), rng.uniform(1020, 1900), rng.uniform(0.7, 1.2), rng.uniform(18, 45), rng.uniform(0, 6.28))
         for _ in range(16)]
CELLS_TOP = [(rng.uniform(-100, 1180), rng.uniform(120, 980), rng.uniform(0.5, 0.8), rng.uniform(10, 22), rng.uniform(0, 6.28))
             for _ in range(9)]
SPARK = [(rng.uniform(0, 6.283), rng.uniform(70, 150)) for _ in range(10)]


def golpe(t, t0, ancho=0.07):
    """Pico breve tras el instante t0."""
    d = t - t0
    return math.exp(-(d / ancho) ** 2) if d > -0.05 else 0.0


def latido(t):
    """Escala extra del corazón: dos contracciones por periodo (pum… pum)."""
    p = t % PER
    return 0.065 * golpe(p, LUB) + 0.045 * golpe(p, DUB)


def cierre(t, fase):
    """1 = válvula cerrada, 0 = abierta. Se cierra de golpe en su ruido y se abre antes del siguiente."""
    p = (t - fase) % PER
    return seg(p, -0.0, 0.05) * (1 - seg(p, 0.42, 0.6))


def celula(x, y, sc, ang, alpha=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) rotate({ang:.0f}) scale({sc:.2f})' opacity='{alpha:.2f}'>"
            f"<ellipse rx='34' ry='22' fill='#e63a4e' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse rx='17' ry='9' fill='#b81f39'/>"
            f"<ellipse cx='-12' cy='-9' rx='8' ry='4' fill='#ff8d98'/></g>")


def fondo(t, rv):
    glow_in = mix("#ff8fa3", "#ffe08a", rv)
    glow_mid = mix("#d94a6e", "#ff9a6b", rv)
    out = mix("#5e1838", "#a8345a", rv * 0.7)
    defs = (f"<radialGradient id='bg' cx='0.5' cy='0.74' r='0.75'><stop offset='0' stop-color='{glow_in}'/>"
            f"<stop offset='0.45' stop-color='{glow_mid}'/><stop offset='1' stop-color='{out}'/></radialGradient>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#fff6c8' stop-opacity='{0.9*rv:.3f}'/>"
            f"<stop offset='0.5' stop-color='#ffd36b' stop-opacity='{0.45*rv:.3f}'/>"
            f"<stop offset='1' stop-color='#ff9a6b' stop-opacity='0'/></radialGradient>"
            f"<radialGradient id='xray'><stop offset='0' stop-color='#fff9e0' stop-opacity='1'/>"
            f"<stop offset='1' stop-color='#ffd36b' stop-opacity='0'/></radialGradient>")
    s = [f"<rect width='{W}' height='{H}' fill='url(#bg)'/>"]
    # glóbulos lejanos arriba: tranquilos y tenues
    for x0, y0, sc, v, ph in CELLS_TOP:
        x = (x0 + t * v) % 1300 - 110
        s.append(celula(x, y0 + 12 * math.sin(t * 0.8 + ph), sc, 20 * math.sin(ph + t * 0.3), 0.28))
    # paredes de tejido a los lados (ondulan con el latido)
    b = latido(t) * 120
    for lado in (-1, 1):
        x0 = 0 if lado < 0 else W
        pts = []
        for i in range(9):
            y = 1000 + i * 120
            dx = 70 + 25 * math.sin(i * 1.3 + t * 2) + b
            pts.append((x0 - lado * dx, y))
        d = f"M{x0} 980 " + " ".join(f"Q{x0 - lado * (dx + 40):.0f} {y - 60:.0f} {dx_:.0f} {y:.0f}" for (dx_, y), dx in
                                     zip(pts, [70 + 25 * math.sin(i * 1.3 + t * 2) + b for i in range(9)])) + f" L{x0} 1940 Z"
        s.append(f"<path d='{d}' fill='{mix('#c2385f', '#e56a7a', rv)}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    # suelo (diafragma)
    s.append(f"<path d='M-20 1830 Q180 {1790 - b:.0f} 380 1820 Q560 {1850 + b:.0f} 740 1815 Q920 {1785 - b:.0f} 1100 1825 L1100 1940 L-20 1940 Z' "
             f"fill='{mix('#e0577a', '#ff8f8f', rv)}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    s.append(f"<path d='M60 1880 Q260 1860 420 1878 M640 1872 Q820 1852 1000 1874' fill='none' stroke='#ffb3c0' stroke-width='8' stroke-linecap='round' opacity='0.7'/>")
    # halo de la revelación
    if rv > 0.01:
        s.append(f"<circle cx='{CX}' cy='{CY - 120}' r='{lerp(250, 760, rv):.0f}' fill='url(#halo)'/>")
    return defs, "".join(s)


def ondas(t, aparece):
    """Ondas de sonido que salen del corazón en cada latido."""
    s = []
    for k in range(-1, 12):
        for fase, fuerza in ((LUB, 1.0), (DUB, 0.75)):
            t0 = k * PER + fase
            d = t - t0
            if 0 < d < 0.85 and t0 >= 0.25:
                r = 300 + d * 380
                a = (1 - d / 0.85) * 0.75 * fuerza * aparece
                s.append(f"<path d='M{CX - r * 0.8:.0f} {CY - r * 0.55:.0f} A{r:.0f} {r:.0f} 0 0 1 {CX + r * 0.8:.0f} {CY - r * 0.55:.0f}' "
                         f"fill='none' stroke='#fff3d6' stroke-width='{10 * fuerza:.0f}' stroke-linecap='round' opacity='{a:.2f}'/>")
    return "".join(s)


def valvula(x, y, r, k, aparece, destello):
    """Válvula de tres hojas vista de frente: abierta deja un hueco; cerrada forma una «Y»."""
    if aparece <= 0.01:
        return ""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({aparece:.3f})'>"]
    # destello amarillo al cerrarse
    if destello > 0.02:
        for i in range(10):
            a = i * 0.628 + 0.3
            r1, r2 = r * 1.25, r * (1.45 + 0.7 * destello)
            g.append(f"<line x1='{r1 * math.cos(a):.1f}' y1='{r1 * math.sin(a):.1f}' x2='{r2 * math.cos(a):.1f}' y2='{r2 * math.sin(a):.1f}' "
                     f"stroke='#ffe14d' stroke-width='14' stroke-linecap='round' opacity='{destello:.2f}'/>")
        g.append(f"<circle r='{r * 1.18:.1f}' fill='#fff3a0' opacity='{0.55 * destello:.2f}'/>")
    g.append(f"<circle r='{r + 12:.1f}' fill='#c92a48' stroke='{INK}' stroke-width='{LW}'/>")
    g.append(f"<circle r='{r:.1f}' fill='#4a0c1e' stroke='{INK}' stroke-width='5'/>")
    # tres hojas con bordes curvos (como una válvula real vista desde arriba)
    def control(s_ang, abierto_hacia):
        mx, my = r * 0.5 * math.cos(s_ang), r * 0.5 * math.sin(s_ang)
        cx_ = mx + r * 0.24 * math.cos(s_ang + math.pi / 2)
        cy_ = my + r * 0.24 * math.sin(s_ang + math.pi / 2)
        ox, oy = abierto_hacia
        return lerp(ox, cx_, k), lerp(oy, cy_, k)
    for i in range(3):
        a = -math.pi / 2 + i * 2 * math.pi / 3 + math.pi / 3
        a1, a2 = a - math.pi / 3, a + math.pi / 3
        off = (1 - k) * r * 0.72
        px, py = off * math.cos(a), off * math.sin(a)
        x1, y1 = r * math.cos(a1), r * math.sin(a1)
        x2, y2 = r * math.cos(a2), r * math.sin(a2)
        o1 = ((x1 + px) / 2 + 8 * math.cos(a), (y1 + py) / 2 + 8 * math.sin(a))
        o2 = ((x2 + px) / 2 + 8 * math.cos(a), (y2 + py) / 2 + 8 * math.sin(a))
        cx1, cy1 = control(a1, o1)
        cx2, cy2 = control(a2, o2)
        g.append(f"<path d='M{x1:.1f} {y1:.1f} A{r:.1f} {r:.1f} 0 0 1 {x2:.1f} {y2:.1f} Q{cx2:.1f} {cy2:.1f} {px:.1f} {py:.1f} "
                 f"Q{cx1:.1f} {cy1:.1f} {x1:.1f} {y1:.1f} Z' fill='#ffb8c0' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
        hx, hy = r * 0.55 * math.cos(a) + (1 - k) * r * 0.2 * math.cos(a), r * 0.55 * math.sin(a) + (1 - k) * r * 0.2 * math.sin(a)
        g.append(f"<ellipse cx='{hx:.1f}' cy='{hy:.1f}' rx='9' ry='5' transform='rotate({math.degrees(a) + 90:.0f} {hx:.1f} {hy:.1f})' fill='#ffe3e6' opacity='0.8'/>")
    if k > 0.6:
        g.append(f"<circle r='7' fill='#e88a96' stroke='{INK}' stroke-width='4'/>")
    g.append("</g>")
    return "".join(g)


def corazon(t, rv):
    entra = seg(t, 0, 1.3)
    y = lerp(CY + 520, CY, entra) - (14 * math.sin(math.pi * clamp((t - 1.0) / 0.5)) if t > 1.0 else 0)
    sc = (0.92 + 0.08 * entra) * (1 + (latido(t) if t > 0.25 else 0))
    sway = 3 * math.sin(t * 1.7)
    xr = seg(t, 5.0, 6.8) * (1 - rv)          # brillo tipo rayos X antes de la revelación
    body = mix("#e23a52", "#ff5468", rv)
    g = [f"<g transform='translate({CX},{y:.1f}) rotate({sway:.2f}) scale({sc:.4f})'>"]
    g.append(f"<ellipse cx='10' cy='330' rx='230' ry='26' fill='#3a0a1c' opacity='0.25'/>")
    # vasos que salen por arriba (contorno grueso + relleno)
    vasos = [
        ("M150 -150 L160 -320", "#5f74d6"),                                   # vena cava (azul)
        ("M60 -160 Q70 -250 120 -275 Q170 -295 230 -270", "#7f6be0"),          # arteria pulmonar
        ("M-30 -170 Q-30 -330 -130 -330 Q-220 -330 -230 -240", "#e8394d"),     # aorta (cayado)
    ]
    for d, col in vasos:
        g.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='76' stroke-linecap='round'/>")
        g.append(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='58' stroke-linecap='round'/>")
        g.append(f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='10' stroke-linecap='round' opacity='0.35' transform='translate(-12,-4)'/>")
    # ramitas de la aorta
    for bx in (-70, -130, -185):
        g.append(f"<path d='M{bx} -330 L{bx + 8} -385' stroke='{INK}' stroke-width='40' stroke-linecap='round'/>"
                 f"<path d='M{bx} -330 L{bx + 8} -385' stroke='#e8394d' stroke-width='24' stroke-linecap='round'/>")
    # cuerpo del corazón (ligeramente inclinado, punta abajo a la derecha)
    d = "M0 -160 C-70 -240 -270 -225 -280 -60 C-290 90 -120 210 40 310 C180 200 300 70 280 -80 C265 -215 80 -240 0 -160 Z"
    g.append(f"<path d='{d}' fill='{body}' stroke='{INK}' stroke-width='{LW + 2}' stroke-linejoin='round'/>")
    # sombra y brillo
    g.append(f"<path d='M40 310 C180 200 300 70 280 -80 C270 30 170 170 40 290 Z' fill='#b3203d' opacity='0.55'/>")
    g.append(f"<path d='M-220 -120 Q-200 -190 -130 -195' fill='none' stroke='#ffd0d6' stroke-width='18' stroke-linecap='round'/>")
    # arterias coronarias
    g.append(f"<path d='M-20 -150 Q-40 0 10 120 Q30 200 40 280' fill='none' stroke='#ffb36b' stroke-width='9' stroke-linecap='round' opacity='0.85'/>")
    g.append(f"<path d='M-30 -40 Q-120 -20 -190 40 M10 60 Q110 60 190 0' fill='none' stroke='#ffb36b' stroke-width='7' stroke-linecap='round' opacity='0.8'/>")
    # brillo de rayos X donde están las válvulas
    if xr > 0.01:
        pul = 0.75 + 0.25 * math.sin(t * 9)
        for vx, vy in ((-110, -60), (110, -75)):
            g.append(f"<circle cx='{vx}' cy='{vy}' r='{70 * pul:.0f}' fill='url(#xray)' opacity='{xr:.2f}'/>")
    # válvulas (revelación)
    ap = rebote(t, REVELACION - 0.1, 0.45)
    for (vx, vy), fase in (((-110, -60), LUB), ((110, -75), DUB)):
        k = cierre(t, fase)
        p = (t - fase) % PER
        fl = golpe(p, 0.03, 0.12) * seg(t, REVELACION - 0.1, REVELACION + 0.2)
        g.append(valvula(vx, vy, 62, k, ap, fl))
    # cara
    blink = 0.12 if (t % 2.7) < 0.12 or 4.9 < t < 5.02 else 1.0
    look_x = 10 * math.sin(t * 1.3) if t < 5 else lerp(10 * math.sin(5 * 1.3), 0, seg(t, 5, 5.4))
    look_y = lerp(4, -14, seg(t, 5.0, 5.6))
    for ex in (-85, 85):
        g.append(f"<ellipse cx='{ex}' cy='80' rx='44' ry='{50 * blink:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='7'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + look_x:.1f}' cy='{84 + look_y:.1f}' r='22' fill='{INK}'/>"
                     f"<circle cx='{ex + look_x - 8:.1f}' cy='{76 + look_y:.1f}' r='8' fill='#ffffff'/>")
    for cx in (-150, 150):
        g.append(f"<ellipse cx='{cx}' cy='150' rx='30' ry='17' fill='#ff9aa8' opacity='0.85'/>")
    if rv < 0.5:
        g.append(f"<path d='M-45 160 Q0 {200 + 20 * latido(t) * 10:.0f} 45 160' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    else:
        g.append(f"<ellipse cx='0' cy='178' rx='30' ry='{30 + 6 * math.sin(t * 6):.1f}' fill='#7a1026' stroke='{INK}' stroke-width='8'/>"
                 f"<ellipse cx='0' cy='192' rx='16' ry='9' fill='#ff7d8e'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rv = seg(t, REVELACION, REVELACION + 0.6)
    defs, bg = fondo(t, rv)
    body = [bg]
    # glóbulos rojos de la mitad de abajo
    for x0, y0, sc, v, ph in CELLS:
        x = (x0 + t * v) % 1300 - 110
        if abs(x - CX) < 260 and 1150 < y0 < 1800:
            continue
        body.append(celula(x, y0 + 18 * math.sin(t * 1.4 + ph), sc, 25 * math.sin(ph + t * 0.6)))
    body.append(ondas(t, seg(t, 0.4, 1.0)))
    body.append(corazon(t, rv))
    # chispas de la revelación
    if rv > 0.01:
        for a, d in SPARK:
            rr = 330 + d + 40 * math.sin(t * 3 + a)
            sx, sy = CX + rr * math.cos(a + t * 0.4), CY - 100 + rr * 0.8 * math.sin(a + t * 0.4)
            if sy > 1020:
                s_ = 10 + 6 * math.sin(t * 8 + a)
                body.append(f"<path d='M{sx:.0f} {sy - s_:.0f} L{sx + s_ * 0.3:.0f} {sy - s_ * 0.3:.0f} L{sx + s_:.0f} {sy:.0f} "
                            f"L{sx + s_ * 0.3:.0f} {sy + s_ * 0.3:.0f} L{sx:.0f} {sy + s_:.0f} L{sx - s_ * 0.3:.0f} {sy + s_ * 0.3:.0f} "
                            f"L{sx - s_:.0f} {sy:.0f} L{sx - s_ * 0.3:.0f} {sy - s_ * 0.3:.0f} Z' fill='#fff3a0' opacity='{rv:.2f}'/>")
    z = 1 + 0.28 * seg(t, REVELACION, REVELACION + 0.9)
    contenido = "".join(body)
    zc = f"<g transform='translate({CX},{CY - 80}) scale({z:.4f}) translate({-CX},{-(CY - 80)})'>{contenido}</g>"
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<defs>{defs}</defs>{zc}</svg>")
