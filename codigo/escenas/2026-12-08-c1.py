"""2026-12-08-c1 · Inventos: antes de la goma de borrar, el lápiz se borraba con miga de pan.

Un lápiz con cara hace un garabato sobre una hoja, lo mira preocupado; entra una rebanada de pan
dando saltitos y, en la REVELACION, frota el garabato: migas volando, halo dorado, el garabato
desaparece y la cámara se acerca al pan.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.2    # el pan empieza a frotar: golpe musical
MUSICA = 2

rng = np.random.default_rng(12)
MOTAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2.5, 6), rng.uniform(10, 35), rng.uniform(0, 6.28)) for _ in range(45)]
MIGAS = [(rng.uniform(-1, 1), rng.uniform(0.6, 1.4), rng.uniform(7.25, 8.5), rng.uniform(6, 13), rng.uniform(0, 360)) for _ in range(46)]
POROS = [(rng.uniform(-80, 80), rng.uniform(-85, 115), rng.uniform(5, 11), rng.uniform(3, 7)) for _ in range(16)]
CHISPAS = [(250, 1250, 0.0), (820, 1300, 0.3), (330, 1640, 0.55), (760, 1620, 0.15), (560, 1220, 0.4), (900, 1480, 0.7)]

# garabato (la "equivocación"): un rizo que avanza de izquierda a derecha
N_PTS = 160
GARABATO = []
for i in range(N_PTS + 1):
    s = i / N_PTS
    GARABATO.append((330 + 380 * s + 46 * math.cos(s * 2 * math.pi * 6.5),
                     1460 + 62 * math.sin(s * 2 * math.pi * 6.5) + 18 * math.sin(s * 9)))


def punta_garabato(k):
    """Punto del garabato al ir dibujado una fracción k."""
    f = clamp(k) * N_PTS; i = min(int(f), N_PTS - 1); r = f - i
    (x1, y1), (x2, y2) = GARABATO[i], GARABATO[i + 1]
    return lerp(x1, x2, r), lerp(y1, y2, r)


def lapiz(t):
    """Lápiz amarillo de madera (sin goma: aún no existía), con cara."""
    dib = seg(t, 0, 2.4)
    if t < 2.5:
        tx, ty = punta_garabato(dib)
        ang = 32 + 4 * math.sin(t * 9)
    else:
        k = seg(t, 2.5, 3.2)
        x0, y0 = punta_garabato(1)
        tx, ty = lerp(x0, 235, k), lerp(y0, 1420, k) - 40 * math.sin(math.pi * k)
        ang = lerp(32, 18, k)
        # niega con la cabeza, preocupado (3,3-4,6) y luego mira al pan
        ang += 9 * math.sin((t - 3.3) * 14) * (seg(t, 3.3, 3.5) - seg(t, 4.4, 4.7))
        ang += 3 * math.sin(t * 2.5)
        # en la revelación da un saltito de alegría
        ty -= 30 * abs(math.sin(math.pi * clamp((t - 8.3) / 0.45))) * (t > 8.3) * (t < 9.2)
    L = 380
    g = [f"<g transform='translate({tx:.1f},{ty:.1f}) rotate({ang:.1f})'>"]
    g.append(f"<ellipse cx='{-20}' cy='{-L/2}' rx='18' ry='{L/2}' fill='#000' opacity='0.10' transform='translate(30,10)'/>")
    # cono de madera y mina
    g.append(f"<path d='M0 0 L-35 -95 L35 -95 Z' fill='#f4cf96' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M0 0 L-11 -30 L11 -30 Z' fill='#3a3a44' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    # cuerpo hexagonal amarillo con aristas
    g.append(f"<rect x='-35' y='{-L}' width='70' height='{L-95}' fill='#ffc928' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<rect x='-12' y='{-L+6}' width='24' height='{L-107}' fill='#ffe066'/>")
    g.append(f"<line x1='-12' y1='{-L+6}' x2='-12' y2='-100' stroke='#e0a100' stroke-width='4'/>")
    g.append(f"<line x1='12' y1='{-L+6}' x2='12' y2='-100' stroke='#e0a100' stroke-width='4'/>")
    # extremo de madera cortado (sin goma)
    g.append(f"<ellipse cx='0' cy='{-L}' rx='35' ry='12' fill='#f4cf96' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle cx='0' cy='{-L}' r='6' fill='#3a3a44'/>")
    g.append("</g>")
    # cara (siempre derecha) a 270 px de la punta
    a = math.radians(ang)
    fx, fy = tx + 235 * math.sin(a), ty - 235 * math.cos(a)
    blink = 0.12 if (t % 2.7) < 0.12 else 1.0
    triste = seg(t, 2.6, 3.1) - seg(t, 7.4, 7.9)
    mira = lerp(0, 7, seg(t, 4.6, 5.4))
    f = [f"<g transform='translate({fx:.1f},{fy:.1f}) rotate({ang*0.25:.1f})'>"]
    for ex in (-17, 17):
        f.append(f"<ellipse cx='{ex}' cy='0' rx='14' ry='{17*blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='5'/>")
        if blink > 0.5:
            f.append(f"<circle cx='{ex + mira:.1f}' cy='3' r='7' fill='{INK}'/><circle cx='{ex + mira - 3:.1f}' cy='0' r='2.5' fill='#fff'/>")
        # cejas preocupadas
        if triste > 0.02:
            s = 1 if ex < 0 else -1
            f.append(f"<line x1='{ex - 12*s:.0f}' y1='{-26 + 8*triste:.1f}' x2='{ex + 10*s:.0f}' y2='{-26 - 2*triste:.1f}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    boca = lerp(10, -8, triste)
    f.append(f"<path d='M-12 26 Q0 {26 + boca:.1f} 12 26' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>")
    f.append("</g>")
    return "".join(g) + "".join(f)


def pan(t):
    """Rebanada de pan de molde con corteza tostada y cara."""
    if t < 4.5:
        return ""
    # entra saltando desde la derecha (4,8-6,8) y espera; en la revelación salta al garabato y frota
    k = seg(t, 4.5, 6.7)
    x = lerp(1250, 840, k); y = 1430
    salto = 70 * abs(math.sin(math.pi * 3 * k)) if k < 1 else 6 * abs(math.sin(t * 4))
    rot = 6 * math.sin(math.pi * 6 * k) if k < 1 else 0
    sx = sy = 1.0
    j = seg(t, 6.85, 7.2)
    if t >= 6.85:
        x = lerp(840, 520, j); salto = 120 * math.sin(math.pi * j)
    if t >= 7.2:
        fr = clamp((t - 7.2) / 1.35)
        x = 520 + 120 * math.sin((t - 7.2) * 2 * math.pi * 3.2) * (1 - fr) ** 0.6
        rot = 10 * math.sin((t - 7.2) * 2 * math.pi * 3.2) * (1 - fr)
        salto = 0
        sq = 0.08 * abs(math.sin((t - 7.2) * 2 * math.pi * 3.2)) * (1 - fr)
        sx, sy = 1 + sq, 1 - sq
    if t > 8.55:
        # orgulloso, crece un poco y respira
        cre = 1 + 0.12 * seg(t, 8.55, 9.0) + 0.02 * math.sin(t * 5)
        sx = sy = cre
        salto = 10 * abs(math.sin((t - 8.55) * 5))
    y -= salto
    blink = 0.12 if (t % 3.1) < 0.12 else 1.0
    feliz = seg(t, 7.2, 7.6)
    body = ("M-112 140 L-112 -30 C-168 -48 -160 -150 -92 -148 C-62 -186 62 -186 92 -148 "
            "C160 -150 168 -48 112 -30 L112 140 Q112 160 92 160 L-92 160 Q-112 160 -112 140 Z")
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({sx:.3f},{sy:.3f})'>"]
    g.append(f"<ellipse cx='0' cy='{168 + salto:.0f}' rx='{120 - salto*0.3:.0f}' ry='18' fill='#000' opacity='0.16'/>")
    g.append(f"<path d='{body}' fill='#c8742f' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='{body}' fill='#fff0c8' transform='scale(0.84)'/>")
    for px, py, rx, ry in POROS:
        g.append(f"<ellipse cx='{px:.0f}' cy='{py:.0f}' rx='{rx:.1f}' ry='{ry:.1f}' fill='#ecc98a'/>")
    # cara
    for ex in (-38, 38):
        g.append(f"<ellipse cx='{ex}' cy='-30' rx='20' ry='{24*blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex - 4}' cy='-24' r='10' fill='{INK}'/><circle cx='{ex - 8}' cy='-29' r='3.5' fill='#fff'/>")
    g.append("<ellipse cx='-66' cy='12' rx='16' ry='9' fill='#ff8f8f' opacity='0.8'/><ellipse cx='66' cy='12' rx='16' ry='9' fill='#ff8f8f' opacity='0.8'/>")
    if feliz > 0.5:
        g.append(f"<path d='M-30 14 Q0 58 30 14 Z' fill='#9b2b2b' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M-14 38 Q0 30 14 38 Q0 50 -14 38 Z' fill='#ff7d7d'/>")
    else:
        g.append(f"<path d='M-22 18 Q0 36 22 18' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    # bracitos
    br = 18 * math.sin(t * 8)
    g.append(f"<path d='M-150 -40 q-30 {30 + br:.0f} -10 70' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
             f"<path d='M150 -40 q30 {30 - br:.0f} 10 70' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rev = seg(t, 7.2, 7.8)
    wall_t = mix("#ffe9c4", "#fff3d6", rev); wall_b = mix("#ffcf96", "#ffd98a", rev)
    s = ["<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920' viewBox='0 0 1080 1920'><defs>",
         f"<linearGradient id='pared' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{wall_t}'/><stop offset='1' stop-color='{wall_b}'/></linearGradient>",
         f"<radialGradient id='halo'><stop offset='0' stop-color='#fff8d0' stop-opacity='{0.95*rev:.3f}'/>"
         f"<stop offset='0.45' stop-color='#ffd54a' stop-opacity='{0.6*rev:.3f}'/><stop offset='1' stop-color='#ffb300' stop-opacity='0'/></radialGradient>",
         "<linearGradient id='rayo' x1='1' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff' stop-opacity='0.35'/><stop offset='1' stop-color='#fff' stop-opacity='0'/></linearGradient>",
         "</defs>",
         "<rect width='1080' height='1920' fill='url(#pared)'/>"]
    # papel pintado suave con rombos
    for i in range(-1, 10):
        for j in range(0, 10):
            cx = i * 130 + (65 if j % 2 else 0); cy = j * 120 + 40
            s.append(f"<path d='M{cx} {cy-16} L{cx+12} {cy} L{cx} {cy+16} L{cx-12} {cy} Z' fill='#f7b977' opacity='0.35'/>")
    # haz de luz de ventana (fuera de plano) que se mueve un poco
    dx = 30 * math.sin(t * 0.6)
    s.append(f"<path d='M{760+dx:.0f} 0 L1080 0 L1080 260 L{520+dx:.0f} 1150 L{230+dx:.0f} 1150 Z' fill='url(#rayo)'/>")

    escena = []
    # mesa de madera
    escena.append(f"<rect x='-40' y='1080' width='1160' height='900' fill='#b9733d' stroke='{INK}' stroke-width='{LW}'/>")
    escena.append(f"<rect x='-40' y='1080' width='1160' height='34' fill='#d68a4c' stroke='{INK}' stroke-width='{LW}'/>")
    for yy in (1260, 1450, 1650, 1840):
        escena.append(f"<line x1='-20' y1='{yy}' x2='1100' y2='{yy}' stroke='#8f5527' stroke-width='6'/>")
    for vx, vy in ((150, 1200), (880, 1360), (420, 1760), (980, 1700)):
        escena.append(f"<path d='M{vx-50} {vy} q50 -22 100 0' fill='none' stroke='#9c5f2e' stroke-width='5'/>")
    # halo dorado detrás del papel en la revelación
    if rev > 0:
        escena.append(f"<circle cx='520' cy='1440' r='{lerp(150, 620, rev):.0f}' fill='url(#halo)'/>")
        for i in range(14):
            a = i * 360 / 14 + t * 25
            escena.append(f"<path d='M520 1440 L{520 + 900*math.cos(math.radians(a-4)):.0f} {1440 + 900*math.sin(math.radians(a-4)):.0f} "
                          f"L{520 + 900*math.cos(math.radians(a+4)):.0f} {1440 + 900*math.sin(math.radians(a+4)):.0f} Z' fill='#fff2a8' opacity='{0.28*rev:.2f}'/>")
    # hoja de papel con renglones
    escena.append("<g transform='rotate(-4 540 1440)'>")
    escena.append(f"<rect x='140' y='1170' width='800' height='560' rx='10' fill='#000' opacity='0.15' transform='translate(14,16)'/>")
    escena.append(f"<rect x='140' y='1170' width='800' height='560' rx='10' fill='#fffdf4' stroke='{INK}' stroke-width='{LW}'/>")
    for ry in range(1240, 1720, 56):
        escena.append(f"<line x1='160' y1='{ry}' x2='920' y2='{ry}' stroke='#9ccbf0' stroke-width='4'/>")
    escena.append("<line x1='225' y1='1176' x2='225' y2='1724' stroke='#f29a9a' stroke-width='4'/>")
    escena.append("</g>")
    # dibujito bueno (un solecito ya hecho) en la esquina
    escena.append("<g opacity='0.85'><circle cx='805' cy='1270' r='34' fill='none' stroke='#4a4a55' stroke-width='7'/>"
                  + "".join(f"<line x1='{805 + 46*math.cos(a):.0f}' y1='{1270 + 46*math.sin(a):.0f}' x2='{805 + 64*math.cos(a):.0f}' y2='{1270 + 64*math.sin(a):.0f}' stroke='#4a4a55' stroke-width='6' stroke-linecap='round'/>"
                          for a in [i * math.pi / 4 for i in range(8)]) + "</g>")
    # garabato de lápiz (se dibuja 0-2,4 y se borra 7,3-8,5)
    dib = seg(t, 0, 2.4)
    borra = seg(t, 7.3, 8.5)
    n = max(2, int(dib * N_PTS) + 1)
    pts = GARABATO[:n] + [punta_garabato(dib)]
    if 1 - borra > 0.01:
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        escena.append(f"<path d='{d}' fill='none' stroke='#3c3c48' stroke-width='9' stroke-linecap='round' stroke-linejoin='round' opacity='{0.92*(1-borra):.2f}'/>")
    escena.append(lapiz(t))
    escena.append(pan(t))
    # migas que salen volando al frotar
    for vx, vy, t0, r, rot in MIGAS:
        if t0 <= t <= t0 + 1.2:
            dt = t - t0
            mx = 520 + vx * 60 + vx * 380 * dt
            my = 1560 - vy * 520 * dt + 900 * dt * dt
            op = 1 - clamp((dt - 0.8) / 0.4)
            escena.append(f"<g transform='translate({mx:.0f},{my:.0f}) rotate({rot + dt*300:.0f})' opacity='{op:.2f}'>"
                          f"<path d='M{-r} {-r*0.5:.1f} L{r*0.3:.1f} {-r} L{r} {r*0.4:.1f} L{-r*0.2:.1f} {r} Z' fill='#f6dca0' stroke='{INK}' stroke-width='3'/></g>")
    # chispitas de "¡limpio!"
    if t > 8.2:
        for cx, cy, ph in CHISPAS:
            k = clamp((t - 8.2 - ph) / 0.4)
            if k <= 0: continue
            sc = (0.6 + 0.4 * math.sin(t * 9 + cx)) * ease(k) * 34
            escena.append(f"<path d='M{cx} {cy-sc:.1f} Q{cx} {cy} {cx+sc:.1f} {cy} Q{cx} {cy} {cx} {cy+sc:.1f} Q{cx} {cy} {cx-sc:.1f} {cy} Q{cx} {cy} {cx} {cy-sc:.1f} Z' "
                          f"fill='#fff7b0' stroke='{INK}' stroke-width='4'/>")
    z = 1 + 0.16 * seg(t, 7.2, 9.4)
    s.append(zoom(540, 1450, z, "".join(escena)))
    # motas de polvo flotando en la luz
    for mx, my, r, sp, ph in MOTAS:
        yy = (my - t * sp) % H
        s.append(f"<circle cx='{mx + 18*math.sin(t*0.8 + ph):.0f}' cy='{yy:.0f}' r='{r:.1f}' fill='#fff' opacity='{0.35 + 0.25*math.sin(t*2 + ph):.2f}'/>")
    s.append("</svg>")
    return "".join(s)
