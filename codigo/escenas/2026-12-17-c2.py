"""2026-12-17-c2 · Agua sobreenfriada: una botella sale del congelador bajo cero y sigue líquida;
con un golpecito los cristales de hielo la recorren de arriba abajo en segundos.

Composición: cocina; protagonista (botella con cara) sobre la encimera en la mitad de abajo.
Arriba solo pared de azulejos tranquila (logo y textos).
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, pulso, rebote, zoom

DUR = 10.0
REVELACION = 7.0    # el hielo recorre la botella (7,0-7,9 s)
MUSICA = 6

BX = 600            # centro de la botella
TOP_W = 1130        # nivel del agua
BOT = 1560          # base de la botella (encimera)
GOLPE = 6.8         # la cuchara toca la botella

rng = np.random.default_rng(21)
SNOW = [(rng.uniform(0, W), rng.uniform(0, 1900), rng.uniform(4, 9), rng.uniform(30, 70), rng.uniform(0, 6.28)) for _ in range(45)]
# cristales (agujas) dentro de la botella: (x, y, largo, ángulo)
CRIST = [(rng.uniform(-95, 95), rng.uniform(TOP_W + 10, BOT - 15), rng.uniform(25, 60), rng.uniform(0, 180)) for _ in range(70)]
SPARK = [(rng.uniform(0, 6.28), rng.uniform(180, 420), rng.uniform(8, 16)) for _ in range(22)]


def cuerpo_botella():
    """Silueta de botella de agua: cuello, hombros redondeados, cuerpo recto, base redonda."""
    return (f"M{BX-46} 1040 L{BX-46} 1085 C{BX-50} 1120 {BX-112} 1130 {BX-112} 1185 "
            f"L{BX-112} 1530 Q{BX-112} {BOT} {BX-80} {BOT} L{BX+80} {BOT} Q{BX+112} {BOT} {BX+112} 1530 "
            f"L{BX+112} 1185 C{BX+112} 1130 {BX+50} 1120 {BX+46} 1085 L{BX+46} 1040 Z")


def botella(t):
    frio = seg(t, 2.4, 4.0)
    hielo = seg(t, REVELACION, 7.9)               # 0 -> 1: frente de hielo de arriba abajo
    frente = lerp(TOP_W - 10, BOT + 5, hielo)
    # entrada deslizando desde la derecha (0-1,4 s) con pequeño rebote
    x_in = lerp(520, 0, ease(clamp(t / 1.4)))
    sq = 1 + 0.06 * math.sin(clamp((t - 1.4) / 0.5) * math.pi) * (t > 1.4)
    tirit = 3.5 * math.sin(t * 55) * frio * (1 - seg(t, 6.6, 6.8)) if t < 6.8 else 0
    golpe = seg(t, GOLPE, GOLPE + 0.06) * (1 - seg(t, GOLPE + 0.06, GOLPE + 0.4))
    dx = x_in + tirit + 14 * golpe
    g = [f"<g transform='translate({dx:.1f},0) translate({BX},{BOT}) scale({1/sq:.3f},{sq:.3f}) translate({-BX},{-BOT})'>"]
    g.append(f"<ellipse cx='{BX}' cy='{BOT+8}' rx='150' ry='18' fill='#000' opacity='0.2'/>")
    # interior: aire claro + agua con oleaje
    g.append(f"<path d='{cuerpo_botella()}' fill='#eef9ff'/>")
    ola = 9 * math.sin(t * 4.2) * (1 - hielo) * (1 - 0.5 * frio)
    agua = (f"M{BX-120} {TOP_W + ola:.1f} Q{BX-60} {TOP_W - 14 + ola:.1f} {BX} {TOP_W:.1f} "
            f"T{BX+120} {TOP_W - ola:.1f} L{BX+120} {BOT+10} L{BX-120} {BOT+10} Z")
    g.append(f"<path d='{agua}' fill='{mix('#6cc6f5', '#58b4ec', frio)}' clip-path='url(#bot)'/>")
    # brillos y burbujitas del agua líquida
    if hielo < 1:
        for i in range(6):
            by = BOT - 30 - ((t * 60 + i * 70) % 380)
            bx = BX - 70 + i * 28 + 6 * math.sin(t * 3 + i)
            if by > max(frente, TOP_W + 15):
                g.append(f"<circle cx='{bx:.0f}' cy='{by:.0f}' r='{5 + i % 3}' fill='#fff' opacity='0.6'/>")
    # hielo: zona blanca azulada con agujas que crece desde arriba
    if hielo > 0:
        g.append(f"<g clip-path='url(#bot)'>")
        borde = "".join(f"L{BX - 120 + k * 15} {frente + (14 if k % 2 else -6) * (1 - hielo * 0.3):.0f} " for k in range(17))
        g.append(f"<path d='M{BX-120} {TOP_W - 20} L{BX+120} {TOP_W - 20} L{BX+120} {frente:.0f} {borde} Z' fill='#f6fcff'/>")
        for cx, cy, ln, ang in CRIST:
            if cy < frente:
                a = math.radians(ang)
                x1, y1 = BX + cx - ln / 2 * math.cos(a), cy - ln / 2 * math.sin(a)
                x2, y2 = BX + cx + ln / 2 * math.cos(a), cy + ln / 2 * math.sin(a)
                g.append(f"<line x1='{x1:.0f}' y1='{y1:.0f}' x2='{x2:.0f}' y2='{y2:.0f}' stroke='#7cc0ea' stroke-width='6' stroke-linecap='round'/>")
                g.append(f"<line x1='{BX+cx:.0f}' y1='{cy-ln/4:.0f}' x2='{BX+cx:.0f}' y2='{cy+ln/4:.0f}' stroke='#a8dcf7' stroke-width='5' stroke-linecap='round'/>")
        g.append("</g>")
    # reflejo del plástico y contorno
    g.append(f"<path d='M{BX-78} 1200 L{BX-78} 1500' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.75'/>")
    g.append(f"<path d='M{BX-78} 1180 L{BX-78} 1195' stroke='#fff' stroke-width='14' stroke-linecap='round' opacity='0.75'/>")
    g.append(f"<path d='{cuerpo_botella()}' fill='none' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # aros del plástico
    for ry in (1200, 1490):
        g.append(f"<path d='M{BX-112} {ry} Q{BX} {ry+16} {BX+112} {ry}' fill='none' stroke='{INK}' stroke-width='5' opacity='0.55'/>")
    # etiqueta (sin texto): banda roja con onda azul
    g.append(f"<path d='M{BX-112} 1410 Q{BX} 1424 {BX+112} 1410 L{BX+112} 1470 Q{BX} 1484 {BX-112} 1470 Z' fill='#ff5a5f' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<path d='M{BX-90} 1446 q22 -16 44 0 t44 0 t44 0 t44 0' fill='none' stroke='#fff' stroke-width='7' stroke-linecap='round'/>")
    # tapón
    g.append(f"<rect x='{BX-58}' y='992' width='116' height='54' rx='10' fill='#2f7de1' stroke='{INK}' stroke-width='{LW}'/>")
    for k in range(-40, 50, 16):
        g.append(f"<line x1='{BX+k}' y1='1002' x2='{BX+k}' y2='1036' stroke='#1d5bb0' stroke-width='5'/>")
    g.append(f"<rect x='{BX-50}' y='1046' width='100' height='14' rx='5' fill='#5aa0f0' stroke='{INK}' stroke-width='5'/>")
    # escarcha en el tapón y hombros al congelarse
    if hielo > 0.6:
        a = seg(t, 7.5, 8.0)
        for fx, fy in ((-30, 996), (10, 992), (40, 998), (-90, 1150), (85, 1145)):
            g.append(f"<circle cx='{BX+fx}' cy='{fy}' r='{9*a:.1f}' fill='#fff' stroke='{INK}' stroke-width='3'/>")
    # cara
    ey = 1290
    sorpresa = seg(t, REVELACION, REVELACION + 0.3)
    blink = 1.0 if ((t + 0.4) % 2.7) > 0.13 else 0.12
    if t > GOLPE - 0.1:
        blink = 1.0
    mira = -16 * seg(t, 5.2, 5.8) * (1 - seg(t, 7.2, 7.8))
    er = 34 + 8 * sorpresa
    for ex in (-46, 46):
        g.append(f"<ellipse cx='{BX+ex}' cy='{ey}' rx='{er:.0f}' ry='{er*blink:.0f}' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{BX+ex+mira:.0f}' cy='{ey+4}' r='{17 - 4*sorpresa:.0f}' fill='{INK}'/>")
            g.append(f"<circle cx='{BX+ex+mira-6:.0f}' cy='{ey-4}' r='6' fill='#fff'/>")
    # cejas
    ceja = lerp(0, -10, frio) + lerp(0, -14, sorpresa)
    for ex, s in ((-46, 1), (46, -1)):
        g.append(f"<path d='M{BX+ex-24} {ey-48+ceja:.0f} Q{BX+ex} {ey-60+ceja-6*s*frio*(1-sorpresa):.0f} {BX+ex+24} {ey-48+ceja:.0f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    # boca: sonrisa -> dientes castañeando (frío) -> "O" de sorpresa
    my = 1360
    if sorpresa > 0.2:
        g.append(f"<ellipse cx='{BX}' cy='{my+4}' rx='{18+6*sorpresa:.0f}' ry='{22+8*sorpresa:.0f}' fill='#7a2230' stroke='{INK}' stroke-width='6'/>")
    elif frio > 0.3:
        ab = 6 + 4 * abs(math.sin(t * 28))
        g.append(f"<rect x='{BX-32}' y='{my-ab:.0f}' width='64' height='{2*ab:.0f}' rx='6' fill='#fff' stroke='{INK}' stroke-width='6'/>")
        g.append(f"<line x1='{BX-32}' y1='{my}' x2='{BX+32}' y2='{my}' stroke='{INK}' stroke-width='4'/>")
    else:
        g.append(f"<path d='M{BX-30} {my-6} Q{BX} {my+24} {BX+30} {my-6}' fill='#7a2230' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # mejillas
    g.append(f"<ellipse cx='{BX-82}' cy='{my-14}' rx='16' ry='9' fill='{mix('#ff9fb0', '#9fd2ff', frio)}' opacity='0.8'/>")
    g.append(f"<ellipse cx='{BX+82}' cy='{my-14}' rx='16' ry='9' fill='{mix('#ff9fb0', '#9fd2ff', frio)}' opacity='0.8'/>")
    g.append("</g>")
    return "".join(g), dx


def termometro(t):
    frio = seg(t, 2.4, 4.0)
    x, top, bulbo = 900, 1110, 1490
    nivel = lerp(1200, 1395, frio) + 4 * math.sin(t * 3)
    col = mix("#ff4d4d", "#3aa0ff", seg(t, 3.0, 3.6))
    ent = ease(clamp(t / 1.0))
    s = [f"<g transform='translate(0,{lerp(500, 0, ent):.0f})'>"]
    s.append(f"<ellipse cx='{x}' cy='{BOT+8}' rx='70' ry='12' fill='#000' opacity='0.18'/>")
    s.append(f"<rect x='{x-60}' y='{top-40}' width='120' height='{BOT-top+40}' rx='30' fill='#ffffff' stroke='{INK}' stroke-width='{LW}'/>")
    s.append(f"<rect x='{x-20}' y='{top}' width='40' height='{bulbo-top}' rx='20' fill='#eaf2f8' stroke='{INK}' stroke-width='6'/>")
    s.append(f"<rect x='{x-11}' y='{nivel:.0f}' width='22' height='{bulbo-nivel:.0f}' fill='{col}'/>")
    s.append(f"<circle cx='{x}' cy='{bulbo}' r='36' fill='{col}' stroke='{INK}' stroke-width='6'/>")
    for k, yy in enumerate(range(top + 30, bulbo - 40, 34)):
        wv = 22 if k % 2 == 0 else 12
        s.append(f"<line x1='{x+24}' y1='{yy}' x2='{x+24+wv}' y2='{yy}' stroke='{INK}' stroke-width='4'/>")
    # cero: raya gruesa y copito de nieve (debajo de esa raya está bajo cero)
    zy = 1300
    s.append(f"<line x1='{x-46}' y1='{zy}' x2='{x-24}' y2='{zy}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    s.append(f"<rect x='{x-52}' y='{zy}' width='8' height='{bulbo-40-zy}' rx='4' fill='#3aa0ff'/>")
    sx, sy = x + 2, top - 80
    s.append(f"<g transform='translate({sx},{sy}) rotate({t*30:.0f})'>")
    for a in range(0, 180, 60):
        s.append(f"<line x1='-26' y1='0' x2='26' y2='0' transform='rotate({a})' stroke='{INK}' stroke-width='13' stroke-linecap='round'/>"
                 f"<line x1='-26' y1='0' x2='26' y2='0' transform='rotate({a})' stroke='#bfe6ff' stroke-width='7' stroke-linecap='round'/>")
    s.append("</g></g>")
    return "".join(s)


def cuchara(t):
    """Cuchara de madera: entra por la izquierda (5,0-5,8), se echa atrás y da el golpecito en GOLPE."""
    if t < 4.9:
        return ""
    px, py = lerp(-260, 100, seg(t, 4.9, 5.7)), 1430
    atras = seg(t, 5.8, 6.5)
    golpe = seg(t, 6.55, GOLPE)
    vuelta = seg(t, GOLPE, GOLPE + 0.5)
    ang = -17 + lerp(0, -45, atras) + lerp(0, 45, golpe) + lerp(0, -25, vuelta) + 3 * math.sin(t * 5)
    return (f"<g transform='translate({px:.0f},{py}) rotate({ang:.1f})'>"
            f"<rect x='-20' y='-13' width='310' height='26' rx='13' fill='#d99a5b' stroke='{INK}' stroke-width='{LW}'/>"
            f"<line x1='10' y1='0' x2='260' y2='0' stroke='#b8763c' stroke-width='5' stroke-linecap='round'/>"
            f"<ellipse cx='345' cy='0' rx='62' ry='40' fill='#e0a865' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='352' cy='-4' rx='38' ry='22' fill='#c98a4c'/></g>")


def frame(t):
    frio = seg(t, 2.4, 4.0)
    rev = seg(t, REVELACION, REVELACION + 0.6)
    pared1 = mix(mix("#fde7c8", "#e3f1fb", 0.35 * frio), "#cfeafd", rev)
    pared2 = mix(mix("#f8d3a6", "#cde4f5", 0.35 * frio), "#a9d8fb", rev)
    defs = (f"<linearGradient id='pared' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{pared1}'/>"
            f"<stop offset='1' stop-color='{pared2}'/></linearGradient>"
            f"<clipPath id='bot'><path d='{cuerpo_botella()}'/></clipPath>"
            f"<radialGradient id='halo'><stop offset='0' stop-color='#ffffff' stop-opacity='{0.95*rev:.3f}'/>"
            f"<stop offset='0.4' stop-color='#bfe9ff' stop-opacity='{0.75*rev:.3f}'/>"
            f"<stop offset='1' stop-color='#6cc6f5' stop-opacity='0'/></radialGradient>")
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'><defs>{defs}</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#pared)'/>"]
    z = 1 + 0.16 * seg(t, REVELACION, 9.6)
    escena = []
    # azulejos suaves de la pared
    tile = mix("#f3c995", "#b9dcf4", max(0.35 * frio, rev))
    for yy in range(80, 1420, 120):
        escena.append(f"<line x1='0' y1='{yy}' x2='{W}' y2='{yy}' stroke='{tile}' stroke-width='4' opacity='0.7'/>")
    for row, yy in enumerate(range(80, 1420, 120)):
        off = 60 if row % 2 else 0
        for xx in range(off, W + 120, 120):
            escena.append(f"<line x1='{xx}' y1='{yy}' x2='{xx}' y2='{yy+120}' stroke='{tile}' stroke-width='4' opacity='0.7'/>")
    # estante con tarros (mitad baja, a la izquierda)
    escena.append(f"<rect x='40' y='1050' width='300' height='22' rx='6' fill='#b9773f' stroke='{INK}' stroke-width='7'/>")
    for jx, jc, jh in ((80, '#ffd23f', 90), (165, '#7ed957', 120), (255, '#ff9a5a', 80)):
        escena.append(f"<rect x='{jx}' y='{1050-jh}' width='62' height='{jh}' rx='12' fill='{jc}' stroke='{INK}' stroke-width='6'/>"
                      f"<rect x='{jx-4}' y='{1050-jh-18}' width='70' height='20' rx='6' fill='#e85d75' stroke='{INK}' stroke-width='6'/>")
    # encimera y muebles
    escena.append(f"<rect x='-20' y='{BOT}' width='{W+40}' height='60' fill='#8fd0c9' stroke='{INK}' stroke-width='{LW}'/>")
    escena.append(f"<rect x='-20' y='{BOT+60}' width='{W+40}' height='{H-BOT}' fill='#f0a05a' stroke='{INK}' stroke-width='{LW}'/>")
    for cx in (30, 380, 730):
        escena.append(f"<rect x='{cx}' y='{BOT+95}' width='320' height='260' rx='16' fill='#f6b572' stroke='{INK}' stroke-width='7'/>"
                      f"<rect x='{cx+130}' y='{BOT+120}' width='60' height='16' rx='8' fill='#8a5a3a' stroke='{INK}' stroke-width='5'/>")
    # halo de la revelación
    if rev > 0:
        escena.append(f"<circle cx='{BX}' cy='1290' r='{lerp(150, 560, rev):.0f}' fill='url(#halo)'/>")
        for i in range(14):
            a = i * math.pi / 7 + t * 0.6
            r1, r2 = 300, 300 + 240 * rev
            escena.append(f"<line x1='{BX + r1*math.cos(a):.0f}' y1='{1290 + r1*math.sin(a):.0f}' x2='{BX + r2*math.cos(a):.0f}' "
                          f"y2='{1290 + r2*math.sin(a):.0f}' stroke='#ffffff' stroke-width='14' stroke-linecap='round' opacity='{0.6*rev:.2f}'/>")
    escena.append(termometro(t))
    bot, dx = botella(t)
    # vaho frío que sube de la botella
    for i in range(5):
        ph = (t * 0.55 + i * 0.2) % 1
        vy = 1000 - ph * 220
        vx = BX + dx - 60 + i * 30 + 25 * math.sin(t * 2 + i)
        op = 0.55 * math.sin(ph * math.pi) * (0.5 + 0.5 * max(frio, rev))
        escena.append(f"<path d='M{vx:.0f} {vy:.0f} q-18 -26 0 -52 q18 -26 0 -52' fill='none' stroke='#ffffff' stroke-width='12' stroke-linecap='round' opacity='{op:.2f}'/>")
    escena.append(bot)
    escena.append(cuchara(t))
    # chispa del golpecito
    k = seg(t, GOLPE, GOLPE + 0.35)
    if 0 < k < 1:
        hx, hy = 488 + dx, 1300
        for i in range(8):
            a = i * math.pi / 4
            escena.append(f"<line x1='{hx + 30*k*math.cos(a):.0f}' y1='{hy + 30*k*math.sin(a):.0f}' x2='{hx + (40 + 70*k)*math.cos(a):.0f}' "
                          f"y2='{hy + (40 + 70*k)*math.sin(a):.0f}' stroke='#ffd23f' stroke-width='10' stroke-linecap='round' opacity='{1-k:.2f}'/>")
    # destellos de hielo tras la revelación
    if rev > 0:
        for a, r, sz in SPARK:
            rr = r * (0.6 + 0.4 * rev) + 30 * math.sin(t * 2 + a)
            x, y = BX + rr * math.cos(a + t * 0.3), 1290 + rr * math.sin(a + t * 0.3) * 1.2
            if y > 980:
                tw = sz * (0.7 + 0.3 * math.sin(t * 9 + a * 5)) * rev
                escena.append(f"<path d='M{x:.0f} {y-tw*2:.0f} L{x+tw*0.5:.0f} {y:.0f} L{x:.0f} {y+tw*2:.0f} L{x-tw*0.5:.0f} {y:.0f} Z' fill='#ffffff' stroke='#7cc8f2' stroke-width='3'/>")
    s.append(zoom(BX, 1300, z, "".join(escena)))
    # copitos flotando por toda la cocina (cada vez más al enfriarse)
    dens = 0.25 + 0.4 * frio + 0.35 * rev
    for i, (sx, sy, sr, sp, ph) in enumerate(SNOW):
        if i / len(SNOW) > dens:
            continue
        yy = (sy + t * sp) % 1950 - 20
        xx = sx + 25 * math.sin(t * 1.3 + ph)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{sr:.1f}' fill='#ffffff' opacity='0.75'/>")
    s.append("</svg>")
    return "".join(s)
