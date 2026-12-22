"""2026-12-22-c3 · Inventos: el imperdible (Walter Hunt, 1849) nació retorciendo un alambre en 3 horas
para pagar una deuda de 15 dólares; luego vendió los derechos por 400 dólares.

Escena: mesa de taller de noche a la luz de una vela. Un alambre con cabecita (el futuro cierre, con
cara) entra rodando por la mesa; las monedas de la deuda saltan nerviosas; el alambre se retuerce
mientras las agujas del reloj de mesa dan 3 vueltas (3 horas) y, en la REVELACION, se cierra en un
imperdible que se vuelve dorado, con destellos y zoom.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso, zoom

DUR = 10.0
REVELACION = 7.3   # el imperdible se cierra y se vuelve dorado: golpe musical
MUSICA = 2

rng = np.random.default_rng(1849)
MOTAS = [(rng.uniform(0, W), rng.uniform(1000, 1900), rng.uniform(2.5, 5.5), rng.uniform(15, 45), rng.uniform(0, 6.28)) for _ in range(34)]
CHISPAS = [(rng.uniform(0, 6.283), rng.uniform(260, 520), rng.uniform(18, 34), rng.uniform(0, 0.25)) for _ in range(16)]
VETAS = [(rng.uniform(-50, W), rng.uniform(1330, 1900), rng.uniform(160, 420)) for _ in range(16)]

N = 260  # puntos del alambre


def _remuestrear(pts, n):
    """Reparte n puntos a la misma distancia a lo largo de la polilínea."""
    pts = np.array(pts, dtype=float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, pts[:, 0]), np.interp(s, d, pts[:, 1])]


def _forma_final():
    """Imperdible: pata de arriba (desde el cierre) -> muelle de vuelta y media -> pata de abajo -> punta."""
    p = [(285 + i * (845 - 285) / 40, lerp(1425, 1400, i / 40)) for i in range(41)]
    cx, cy = 850, 1458
    for i in range(1, 121):
        a = math.radians(-90 + 540 * i / 120)
        r = 58 - 12 * i / 120
        p.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    x1, y1 = p[-1]
    p += [(lerp(x1, 255, i / 40), lerp(y1, 1500, i / 40)) for i in range(1, 41)]
    return _remuestrear(p, N)


FINAL = _forma_final()
RECTO = _remuestrear([(250, 1470), (975, 1470)], N)


def alambre(t):
    """Puntos del alambre en el segundo t (recto y ondulando -> retorcido -> imperdible cerrado)."""
    k = seg(t, 4.9, 7.25)
    u = np.linspace(0, 1, N)
    # se dobla primero la punta y luego el resto (efecto de ir retorciendo)
    kk = np.clip((k * 1.35 - (1 - u) * 0.35), 0, 1)
    kk = kk * kk * (3 - 2 * kk)
    pts = RECTO * (1 - kk[:, None]) + FINAL * kk[:, None]
    # ondulación viva mientras es recto
    ola = (1 - k) * 10 * np.sin(u * 9 - t * 6) * u
    pts[:, 1] += ola
    # entrada: cae sobre la mesa desde arriba y rebota (0-1,8 s)
    if t < 1.8:
        caida = 230 * (1 - ease(t / 0.55)) if t < 0.55 else 90 * abs(math.sin((t - 0.55) * 5.0)) * math.exp(-(t - 0.55) * 2.6)
        pts[:, 1] -= caida
        pts[:, 0] += 40 * (1 - ease(t / 1.8))
    # tras la revelación: flota y se balancea un poco
    # tras la revelación sube flotando por encima del cierre "¡SÍGUEME!" y se balancea
    fl = seg(t, 7.35, 8.15)
    pts[:, 1] -= fl * (250 + 12 * math.sin(t * 3))
    return pts


def frame(t):
    rev = seg(t, 7.1, 7.8)          # destello de la revelación
    oro = seg(t, 7.2, 7.9)          # plata -> oro
    fondo_top = mix("#1d3550", "#3a2a5a", rev * 0.6)
    fondo_bot = mix("#2f5574", "#7a4a6a", rev * 0.5)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='%d' height='%d' viewBox='0 0 %d %d'>" % (W, H, W, H), "<defs>",
         f"<linearGradient id='pared' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{fondo_top}'/><stop offset='1' stop-color='{fondo_bot}'/></linearGradient>",
         "<linearGradient id='mesa' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#c9783c'/><stop offset='1' stop-color='#9a5426'/></linearGradient>",
         f"<radialGradient id='vela'><stop offset='0' stop-color='#ffd98a' stop-opacity='0.55'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#fff6c8' stop-opacity='{0.95 * rev:.3f}'/>"
         f"<stop offset='0.35' stop-color='#ffd23f' stop-opacity='{0.7 * rev:.3f}'/><stop offset='1' stop-color='#ff9a3c' stop-opacity='0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#pared)'/>"]
    z = 1 + 0.16 * seg(t, 7.15, 9.6)
    cuerpo = []
    # papel pintado: rombos muy suaves
    for fy in range(60, 1320, 120):
        for fx in range(0 if (fy // 120) % 2 else 60, W + 60, 120):
            cuerpo.append(f"<path d='M{fx} {fy - 26} L{fx + 18} {fy} L{fx} {fy + 26} L{fx - 18} {fy} Z' fill='#ffffff' opacity='0.05'/>")
    # zócalo de madera de la pared
    cuerpo.append(f"<rect x='-20' y='1120' width='{W + 40}' height='200' fill='#5a3a2c' stroke='{INK}' stroke-width='{LW}'/>")
    for x in range(40, W, 180):
        cuerpo.append(f"<rect x='{x}' y='1150' width='140' height='140' rx='10' fill='#674434' stroke='{INK}' stroke-width='5'/>")
    # luz de la vela
    fl = 1 + 0.06 * pulso(t, 0.37) + 0.04 * pulso(t, 0.21, 0.3)
    cuerpo.append(f"<circle cx='170' cy='1110' r='{430 * fl:.0f}' fill='url(#vela)'/>")
    # mesa
    cuerpo.append(f"<path d='M-20 1300 L{W + 20} 1300 L{W + 20} 1940 L-20 1940 Z' fill='url(#mesa)' stroke='{INK}' stroke-width='{LW}'/>")
    cuerpo.append(f"<rect x='-20' y='1300' width='{W + 40}' height='34' fill='#e0904e' stroke='{INK}' stroke-width='6'/>")
    for vx, vy, vl in VETAS:
        cuerpo.append(f"<path d='M{vx:.0f} {vy:.0f} q{vl / 2:.0f} -14 {vl:.0f} 0' fill='none' stroke='#8a4a20' stroke-width='5' stroke-linecap='round' opacity='0.6'/>")
    # vela en su palmatoria
    cuerpo.append(f"<ellipse cx='170' cy='1318' rx='92' ry='24' fill='#000' opacity='0.25'/>")
    cuerpo.append(f"<ellipse cx='170' cy='1300' rx='86' ry='26' fill='#c7a24a' stroke='{INK}' stroke-width='7'/>")
    cuerpo.append(f"<rect x='138' y='1130' width='64' height='166' rx='10' fill='#fff3dc' stroke='{INK}' stroke-width='{LW}'/>")
    cuerpo.append(f"<path d='M140 1150 q10 18 0 40' fill='none' stroke='#f2dcc0' stroke-width='10' stroke-linecap='round'/>")
    cuerpo.append(f"<line x1='170' y1='1130' x2='170' y2='1108' stroke='{INK}' stroke-width='6'/>")
    lean = 6 * pulso(t, 0.5) + 3 * pulso(t, 0.23)
    fh = 62 * fl
    cuerpo.append(f"<g transform='translate(170,1112) rotate({lean:.1f})'>"
                  f"<path d='M0 0 C-26 -10 -22 -{fh * 0.6:.0f} 0 -{fh:.0f} C22 -{fh * 0.6:.0f} 26 -10 0 0 Z' fill='#ffb22e' stroke='{INK}' stroke-width='6'/>"
                  f"<path d='M0 -4 C-12 -10 -10 -{fh * 0.4:.0f} 0 -{fh * 0.62:.0f} C10 -{fh * 0.4:.0f} 12 -10 0 -4 Z' fill='#fff1a8'/></g>")
    # reloj de mesa: las agujas dan 3 horas mientras se retuerce el alambre
    cx, cy = 885, 1190
    cuerpo.append(f"<ellipse cx='{cx}' cy='1318' rx='120' ry='22' fill='#000' opacity='0.25'/>")
    cuerpo.append(f"<path d='M{cx - 105} 1305 L{cx - 80} 1255 L{cx + 80} 1255 L{cx + 105} 1305 Z' fill='#b8862f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    cuerpo.append(f"<circle cx='{cx}' cy='{cy}' r='98' fill='#d9a53b' stroke='{INK}' stroke-width='{LW}'/>")
    cuerpo.append(f"<circle cx='{cx}' cy='{cy}' r='76' fill='#fffaf0' stroke='{INK}' stroke-width='6'/>")
    for i in range(12):
        a = math.radians(i * 30)
        r1, r2 = (58, 70) if i % 3 else (52, 70)
        cuerpo.append(f"<line x1='{cx + r1 * math.sin(a):.1f}' y1='{cy - r1 * math.cos(a):.1f}' x2='{cx + r2 * math.sin(a):.1f}' y2='{cy - r2 * math.cos(a):.1f}' stroke='{INK}' stroke-width='{6 if i % 3 == 0 else 4}' stroke-linecap='round'/>")
    gira = seg(t, 5.0, 7.25)
    minuto = 20 + 6 * t + 1080 * gira          # 3 vueltas del minutero = 3 horas
    hora = 255 + 0.5 * t + 90 * gira
    for ang, lar, gr in ((hora, 38, 10), (minuto, 60, 7)):
        a = math.radians(ang)
        cuerpo.append(f"<line x1='{cx}' y1='{cy}' x2='{cx + lar * math.sin(a):.1f}' y2='{cy - lar * math.cos(a):.1f}' stroke='{INK}' stroke-width='{gr}' stroke-linecap='round'/>")
    cuerpo.append(f"<circle cx='{cx}' cy='{cy}' r='9' fill='#ff5a3c' stroke='{INK}' stroke-width='4'/>")
    cuerpo.append(f"<circle cx='{cx}' cy='{cy - 98}' r='16' fill='#d9a53b' stroke='{INK}' stroke-width='6'/>")
    # monedas de la deuda (saltan nerviosas)
    for i, (mx, my, nm) in enumerate(((760, 1760, 5), (880, 1790, 6), (990, 1745, 4))):
        salto = max(0.0, math.sin((t - 2.3 - i * 0.18) * 7)) * 34 * seg(t, 2.3, 2.6) * (1 - seg(t, 4.9, 5.3))
        cuerpo.append(f"<ellipse cx='{mx}' cy='{my + 16}' rx='60' ry='17' fill='#000' opacity='0.25'/>")
        for j in range(nm):
            yy = my - j * 17 - salto * (1 + j * 0.15)
            cuerpo.append(f"<ellipse cx='{mx}' cy='{yy:.1f}' rx='52' ry='18' fill='#e0a43a' stroke='{INK}' stroke-width='6'/>")
        top = my - (nm - 1) * 17 - salto * (1 + (nm - 1) * 0.15)
        cuerpo.append(f"<ellipse cx='{mx}' cy='{top:.1f}' rx='52' ry='18' fill='#ffd36b' stroke='{INK}' stroke-width='6'/>")
        cuerpo.append(f"<ellipse cx='{mx}' cy='{top:.1f}' rx='30' ry='9' fill='none' stroke='#c98a22' stroke-width='4'/>")
    # alicates sobre la mesa
    ax, ay = 300, 1760
    cuerpo.append(f"<g transform='translate({ax},{ay}) rotate(-12)'>"
                  f"<path d='M-150 -14 L10 -6 L10 6 L-150 22 Z' fill='#d94a3a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                  f"<path d='M-150 30 L10 10 L14 22 L-146 58 Z' fill='#d94a3a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                  f"<circle cx='18' cy='8' r='14' fill='#9aa3ad' stroke='{INK}' stroke-width='6'/>"
                  f"<path d='M28 0 L120 -4 L118 10 L28 16 Z' fill='#9aa3ad' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")
    # halo dorado de la revelación
    pts = alambre(t)
    mx_, my_ = float(pts[:, 0].mean()), float(pts[:, 1].mean())
    if rev > 0:
        cuerpo.append(f"<circle cx='{mx_:.0f}' cy='{my_:.0f}' r='{lerp(200, 640, rev):.0f}' fill='url(#halo)'/>")
        for i in range(12):
            a = i * 30 + t * 12
            cuerpo.append(f"<g transform='translate({mx_:.0f},{my_:.0f}) rotate({a:.1f})'><path d='M0 -150 L22 -{lerp(150, 560, rev):.0f} L-22 -{lerp(150, 560, rev):.0f} Z' fill='#fff2a8' opacity='{0.28 * rev:.2f}'/></g>")
    # sombra del alambre
    sombra = " ".join(f"{x:.1f},{1560 + (y - 1460) * 0.15:.1f}" for x, y in pts[::4])
    cuerpo.append(f"<polyline points='{sombra}' fill='none' stroke='#000' stroke-width='20' stroke-linecap='round' stroke-linejoin='round' opacity='{0.18 * (1 - seg(t, 7.3, 8.2) * 0.5):.2f}'/>")
    # alambre: contorno + metal + brillo
    linea = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    metal = mix("#c9d2dc", "#ffcc3a", oro)
    brillo = mix("#ffffff", "#fff6c8", oro)
    cuerpo.append(f"<polyline points='{linea}' fill='none' stroke='{INK}' stroke-width='28' stroke-linecap='round' stroke-linejoin='round'/>")
    cuerpo.append(f"<polyline points='{linea}' fill='none' stroke='{metal}' stroke-width='14' stroke-linecap='round' stroke-linejoin='round'/>")
    cuerpo.append(f"<polyline points='{linea}' fill='none' stroke='{brillo}' stroke-width='4' stroke-linecap='round' stroke-linejoin='round' transform='translate(-2,-3)' opacity='0.85'/>")
    # punta afilada (extremo libre)
    px, py = pts[-1]; qx, qy = pts[-6]
    ang = math.degrees(math.atan2(py - qy, px - qx))
    cuerpo.append(f"<g transform='translate({px:.1f},{py:.1f}) rotate({ang:.1f})'><path d='M-6 -7 L16 0 L-6 7 Z' fill='{metal}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/></g>")
    # cabecita (el cierre del imperdible) con cara
    hx, hy = pts[0][0] - 55, pts[0][1] + 25
    rot = -4 * math.sin(t * 2.2) * (1 - seg(t, 4.9, 6))
    esc = 1 + 0.12 * math.sin(math.pi * seg(t, 7.2, 7.8))
    tapa = mix("#b9c3ce", "#f2b62c", oro)
    tapa2 = mix("#dde4ec", "#ffd860", oro)
    cuerpo.append(f"<g transform='translate({hx:.1f},{hy:.1f}) rotate({rot:.1f}) scale({esc:.3f})'>")
    cuerpo.append(f"<path d='M-70 -62 Q-70 -80 -50 -80 L52 -80 Q74 -80 74 -58 L74 58 Q74 80 52 80 L-50 80 Q-70 80 -70 62 Z' fill='{tapa}' stroke='{INK}' stroke-width='{LW}'/>")
    cuerpo.append(f"<path d='M-52 -60 L56 -60 L56 -40 L-52 -40 Z' fill='{tapa2}' opacity='0.9'/>")
    cuerpo.append(f"<path d='M74 -30 Q96 -30 96 0 Q96 30 74 30' fill='{tapa}' stroke='{INK}' stroke-width='7'/>")
    # ojos (parpadean) y cejas: preocupado con la deuda, feliz en la revelación
    parp = 0.12 if (t % 2.7) < 0.12 or 6.1 < t < 6.22 else 1.0
    preoc = seg(t, 2.3, 2.8) * (1 - seg(t, 4.8, 5.3))
    mira = lerp(0, 8, seg(t, 2.3, 2.8)) * (1 - seg(t, 4.8, 5.3)) + lerp(0, -4, seg(t, 5.2, 5.6)) * (1 - seg(t, 7.0, 7.4))
    for ex in (-28, 24):
        cuerpo.append(f"<ellipse cx='{ex}' cy='-6' rx='20' ry='{24 * parp:.1f}' fill='#ffffff' stroke='{INK}' stroke-width='5'/>")
        if parp > 0.5:
            cuerpo.append(f"<circle cx='{ex + mira:.1f}' cy='-2' r='11' fill='{INK}'/><circle cx='{ex + mira - 4:.1f}' cy='-7' r='4' fill='#fff'/>")
        inc = 14 * preoc * (1 if ex < 0 else -1)
        cuerpo.append(f"<line x1='{ex - 16}' y1='{-40 - inc * 0.5:.1f}' x2='{ex + 16}' y2='{-40 + inc * 0.5:.1f}' stroke='{INK}' stroke-width='6' stroke-linecap='round' opacity='{0.3 + 0.7 * preoc:.2f}'/>")
    if t >= 7.25:
        ab = 0.6 + 0.4 * abs(math.sin(t * 5))
        cuerpo.append(f"<path d='M-24 30 Q-2 {30 + 30 * ab:.1f} 22 30 Z' fill='#7a2a2a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    elif preoc > 0.3:
        cuerpo.append(f"<path d='M-16 40 Q-2 30 14 40' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    else:
        cuerpo.append(f"<path d='M-18 30 Q-2 44 16 30' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    cuerpo.append(f"<ellipse cx='-50' cy='26' rx='10' ry='6' fill='#ff8a8a' opacity='0.6'/><ellipse cx='48' cy='26' rx='10' ry='6' fill='#ff8a8a' opacity='0.6'/>")
    cuerpo.append("</g>")
    # chispas de la revelación (estrellitas que salen disparadas)
    for a, dist, tam, dl in CHISPAS:
        k = seg(t, 7.25 + dl, 8.4 + dl)
        if 0 < k:
            x = mx_ + math.cos(a) * dist * k
            y = my_ + math.sin(a) * dist * k * 0.8
            sz = tam * (1 - 0.4 * k) * (0.8 + 0.2 * math.sin(t * 9 + a))
            cuerpo.append(f"<path d='M{x:.0f} {y - sz:.0f} L{x + sz * 0.3:.0f} {y - sz * 0.3:.0f} L{x + sz:.0f} {y:.0f} L{x + sz * 0.3:.0f} {y + sz * 0.3:.0f} L{x:.0f} {y + sz:.0f} L{x - sz * 0.3:.0f} {y + sz * 0.3:.0f} L{x - sz:.0f} {y:.0f} L{x - sz * 0.3:.0f} {y - sz * 0.3:.0f} Z' fill='#fff3a0' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    # motas de polvo flotando a la luz de la vela
    for x0, y0, r, sp, ph in MOTAS:
        y = (y0 - t * sp) % 900 + 1000
        x = x0 + 18 * math.sin(t * 0.8 + ph)
        cuerpo.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#ffe6b0' opacity='{0.35 + 0.25 * math.sin(t * 2 + ph):.2f}'/>")
    s.append(zoom(540, 1470, z, "".join(cuerpo)))
    s.append("</svg>")
    return "".join(s)
