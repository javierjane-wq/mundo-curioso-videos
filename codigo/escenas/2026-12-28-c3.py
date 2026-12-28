"""Short 2026-12-28-c3 · Cuerpo humano: el diente de leche se cae casi sin raíz.

Corte de la encía: una muela de leche (con cara) se tambalea; debajo, dentro del hueso, duerme la
muela definitiva. Al despertar empuja hacia arriba y las raíces de la de leche se van deshaciendo;
en la REVELACION la de leche salta fuera, ya sin raíz, y la nueva asoma por la encía.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix, zoom

DUR = 10.0
REVELACION = 7.2    # la muela de leche salta fuera y asoma la nueva
MUSICA = 2

rng = np.random.default_rng(28)
BUBBLES = [(rng.uniform(0, W), rng.uniform(0, 1300), rng.uniform(10, 34), rng.uniform(25, 60), rng.uniform(0, 6.28)) for _ in range(26)]
SPARKS = [(rng.uniform(0, 6.28), rng.uniform(260, 520), rng.uniform(10, 22)) for _ in range(16)]
BONE_DOTS = [(rng.uniform(0, W), rng.uniform(1480, 1920), rng.uniform(8, 22)) for _ in range(40)]
CRUMBS = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(5, 10), rng.uniform(0, 6.28)) for _ in range(14)]

TOOTH = "#fffaf0"
TOOTH_SH = "#e9dcc4"
GUM = "#f07f93"
GUM_D = "#d9607a"
BONE = "#f3dfb6"
BONE_D = "#e2c690"


def crown_path(w, h):
    """Corona de muela (dos cúspides), centrada en x=0, cuello en y=0, hacia arriba."""
    a = w / 2
    return (f"M {-a*0.92:.1f} 0 C {-a*1.04:.1f} {-h*0.32:.1f} {-a*1.12:.1f} {-h*0.8:.1f} {-a*0.8:.1f} {-h*0.95:.1f} "
            f"C {-a*0.58:.1f} {-h*1.04:.1f} {-a*0.28:.1f} {-h*1.0:.1f} {-a*0.12:.1f} {-h*0.89:.1f} "
            f"Q 0 {-h*0.83:.1f} {a*0.12:.1f} {-h*0.89:.1f} "
            f"C {a*0.28:.1f} {-h*1.0:.1f} {a*0.58:.1f} {-h*1.04:.1f} {a*0.8:.1f} {-h*0.95:.1f} "
            f"C {a*1.12:.1f} {-h*0.8:.1f} {a*1.04:.1f} {-h*0.32:.1f} {a*0.92:.1f} 0 Z")


def face(t, cx, cy, s, mood="happy", look=(0, 0), blink_period=3.3, blink_phase=0.0):
    """Ojos grandes, mejillas y boca. mood: happy, wow, sleep, push."""
    g = []
    lx, ly = look
    bl = 1.0 if ((t + blink_phase) % blink_period) > 0.13 else 0.12
    for ex in (-1, 1):
        x = cx + ex * 44 * s
        y = cy
        if mood == "sleep":
            g.append(f"<path d='M {x-17*s:.1f} {y:.1f} Q {x:.1f} {y+13*s:.1f} {x+17*s:.1f} {y:.1f}' fill='none' stroke='{INK}' stroke-width='{6*s:.1f}' stroke-linecap='round'/>")
        else:
            ry = 24 * s * bl * (1.12 if mood == "wow" else 1.0)
            g.append(f"<ellipse cx='{x+lx:.1f}' cy='{y+ly:.1f}' rx='{17*s:.1f}' ry='{ry:.1f}' fill='{INK}'/>")
            if bl > 0.5:
                g.append(f"<circle cx='{x+lx-6*s:.1f}' cy='{y+ly-9*s:.1f}' r='{6.5*s:.1f}' fill='#fff'/>")
                g.append(f"<circle cx='{x+lx+5*s:.1f}' cy='{y+ly+8*s:.1f}' r='{3*s:.1f}' fill='#fff'/>")
            if mood == "push":   # cejas decididas
                g.append(f"<path d='M {x-20*s*ex:.1f} {y-38*s:.1f} L {x+18*s*ex:.1f} {y-28*s:.1f}' stroke='{INK}' stroke-width='{6*s:.1f}' stroke-linecap='round'/>")
        g.append(f"<ellipse cx='{cx + ex*74*s:.1f}' cy='{cy+30*s:.1f}' rx='{15*s:.1f}' ry='{9*s:.1f}' fill='#ff9db0' opacity='0.8'/>")
    my = cy + 40 * s
    if mood == "wow":
        g.append(f"<ellipse cx='{cx:.1f}' cy='{my+4*s:.1f}' rx='{13*s:.1f}' ry='{16*s:.1f}' fill='#7a2a35' stroke='{INK}' stroke-width='{5*s:.1f}'/>")
    elif mood == "push":
        g.append(f"<path d='M {cx-22*s:.1f} {my:.1f} L {cx+22*s:.1f} {my:.1f}' stroke='{INK}' stroke-width='{6*s:.1f}' stroke-linecap='round'/>")
    elif mood == "sleep":
        g.append(f"<ellipse cx='{cx:.1f}' cy='{my:.1f}' rx='{8*s:.1f}' ry='{6*s:.1f}' fill='#7a2a35' stroke='{INK}' stroke-width='{4*s:.1f}'/>")
    else:
        g.append(f"<path d='M {cx-26*s:.1f} {my-4*s:.1f} Q {cx:.1f} {my+26*s:.1f} {cx+26*s:.1f} {my-4*s:.1f} Z' fill='#7a2a35' stroke='{INK}' stroke-width='{5*s:.1f}' stroke-linejoin='round'/>")
        g.append(f"<path d='M {cx-10*s:.1f} {my+9*s:.1f} Q {cx:.1f} {my+4*s:.1f} {cx+10*s:.1f} {my+9*s:.1f}' fill='#ff8fa0'/>")
    return "".join(g)


def baby_tooth(t, x, y, rot, L, s, mood, look):
    """Muela de leche: corona de 240x190 y dos raíces de largo L (se reabsorben)."""
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({rot:.2f}) scale({s:.3f})'>"]
    if L > 3:
        for sx in (-1, 1):
            g.append(f"<path d='M {sx*112:.1f} -6 Q {sx*118:.1f} {L*0.6:.1f} {sx*80:.1f} {L:.1f} "
                     f"Q {sx*66:.1f} {L+8:.1f} {sx*56:.1f} {L-4:.1f} Q {sx*50:.1f} {L*0.45:.1f} {sx*28:.1f} -6 Z' "
                     f"fill='{TOOTH_SH}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    else:   # sin raíz: base plana, un poco gastada
        g.append(f"<path d='M -112 -6 Q -100 14 -60 10 Q -30 2 0 10 Q 30 2 60 10 Q 100 14 112 -6 Z' fill='{TOOTH_SH}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='{crown_path(240, 190)}' fill='{TOOTH}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M -78 -150 Q -92 -110 -84 -70' fill='none' stroke='#fff' stroke-width='12' stroke-linecap='round' opacity='0.95'/>")
    g.append(f"<path d='M -100 -18 Q 0 -6 100 -18' fill='none' stroke='{TOOTH_SH}' stroke-width='7' stroke-linecap='round'/>")
    g.append(face(t, 0, -100, 1.0, mood, look, 3.1, 0.4))
    g.append("</g>")
    return "".join(g)


def adult_tooth(t, x, top, s, R, mood, breathe):
    """Muela definitiva (premolar): corona 210x230 y raíz que va creciendo (R)."""
    h = 230
    g = [f"<g transform='translate({x:.1f},{top + h*s:.1f}) scale({s*(1+breathe):.4f},{s*(1-breathe):.4f})'>"]
    g.append(f"<path d='M -78 -6 Q -86 {R*0.7:.1f} -14 {R:.1f} Q 0 {R+10:.1f} 14 {R:.1f} Q 86 {R*0.7:.1f} 78 -6 Z' "
             f"fill='{TOOTH_SH}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='{crown_path(210, h)}' fill='#ffffff' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M -66 -185 Q -80 -140 -72 -90' fill='none' stroke='#eaf6ff' stroke-width='12' stroke-linecap='round'/>")
    g.append(face(t, 0, -120, 0.95, mood, (0, -3 if mood != 'sleep' else 0), 2.7, 1.1))
    g.append("</g>")
    return "".join(g)


def neighbor(x, y, flip):
    g = [f"<g transform='translate({x:.1f},{y:.1f}) scale({1.1*flip:.2f},1.1)'>"]
    for sx in (-1, 1):
        g.append(f"<path d='M {sx*112} -6 Q {sx*118} 130 {sx*80} 210 Q {sx*66} 218 {sx*56} 206 Q {sx*50} 100 {sx*28} -6 Z' fill='{TOOTH_SH}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='{crown_path(240, 190)}' fill='{TOOTH}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    g.append(f"<path d='M -78 -150 Q -92 -110 -84 -70' fill='none' stroke='#fff' stroke-width='12' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def frame(t):
    rv = seg(t, 7.15, 7.9)                 # revelación
    xray = seg(t, 2.4, 3.2)                # se ve lo que hay bajo la encía
    push = seg(t, 4.9, 7.0)                # la nueva empuja
    # cielo / fondo de arriba: tranquilo, se vuelve dorado en la revelación
    top = mix("#bfe9ff", "#fff2c2", rv); mid = mix("#d9f2ff", "#ffe6a8", rv); low = mix("#ffe3ef", "#ffd6e3", rv)
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         "<defs>",
         f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/><stop offset='0.6' stop-color='{mid}'/><stop offset='1' stop-color='{low}'/></linearGradient>",
         f"<radialGradient id='glow'><stop offset='0' stop-color='#fffbe0' stop-opacity='{0.95*rv:.3f}'/><stop offset='0.45' stop-color='#ffe27a' stop-opacity='{0.6*rv:.3f}'/><stop offset='1' stop-color='#ffd23f' stop-opacity='0'/></radialGradient>",
         f"<radialGradient id='pocket'><stop offset='0' stop-color='#ffc9d2'/><stop offset='1' stop-color='#f3a0b0'/></radialGradient>",
         "</defs>",
         f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    # burbujas de espuma subiendo despacio (fondo)
    for bx, by, br, sp, ph in BUBBLES:
        yy = (by - t * sp) % 1350 - 40
        xx = bx + 14 * math.sin(t * 1.3 + ph)
        s.append(f"<circle cx='{xx:.0f}' cy='{yy:.0f}' r='{br:.1f}' fill='#ffffff' fill-opacity='0.35' stroke='#ffffff' stroke-width='4' stroke-opacity='0.8'/>")
        s.append(f"<circle cx='{xx - br*0.35:.0f}' cy='{yy - br*0.35:.0f}' r='{br*0.22:.1f}' fill='#fff' opacity='0.9'/>")

    z = 1 + 0.10 * seg(t, 7.2, 8.2) + 0.03 * seg(t, 0, 2.2)
    body = []
    # halo de la revelación
    body.append(f"<circle cx='540' cy='1180' r='{lerp(200, 620, rv):.0f}' fill='url(#glow)'/>")
    # hueso (abajo) con poros
    body.append(f"<rect x='-60' y='1420' width='{W+120}' height='560' fill='{BONE}' stroke='{INK}' stroke-width='{LW}'/>")
    for dx, dy, dr in BONE_DOTS:
        if abs(dx - 540) > 170 or dy < 1440:
            body.append(f"<circle cx='{dx:.0f}' cy='{dy:.0f}' r='{dr:.0f}' fill='{BONE_D}'/>")
    # tejido de dentro del alvéolo (detrás de las raíces)
    body.append(f"<rect x='330' y='1296' width='420' height='140' fill='#ec8ea0'/>")
    # bolsa (cripta) donde espera la muela nueva
    a_top = lerp(1560, 1400, push)
    a_top = lerp(a_top, 1110, seg(t, 7.15, 8.0))
    pocket_op = xray * (1 - seg(t, 7.1, 7.6))
    body.append(f"<ellipse cx='540' cy='{a_top + 170:.0f}' rx='{165:.0f}' ry='{lerp(200, 230, push):.0f}' fill='url(#pocket)' stroke='{GUM_D}' stroke-width='7' opacity='{pocket_op:.2f}'/>")
    # muela definitiva
    R = lerp(40, 130, seg(t, 3.5, 8.0))
    mood_a = "sleep" if t < 4.9 else ("push" if t < 7.15 else "happy")
    breathe = 0.02 * math.sin(t * 3.0) if t < 4.9 else 0.012 * math.sin(t * 9)
    if xray > 0.01:
        body.append(f"<g opacity='{xray:.2f}'>" + adult_tooth(t, 540, a_top, 1.0, R, mood_a, breathe) + "</g>")
    # destello al aparecer la muela escondida
    if 2.4 < t < 3.6:
        k = seg(t, 2.4, 3.5)
        for i in range(8):
            ang = i * math.pi / 4
            r1 = lerp(120, 260, k); r2 = r1 + 40
            body.append(f"<line x1='{540 + r1*math.cos(ang):.0f}' y1='{1680 + r1*math.sin(ang):.0f}' x2='{540 + r2*math.cos(ang):.0f}' y2='{1680 + r2*math.sin(ang):.0f}' stroke='#fff6b0' stroke-width='10' stroke-linecap='round' opacity='{1-k:.2f}'/>")
    # vecinas (fijas)
    body.append(neighbor(40, 1300, 1))
    body.append(neighbor(1040, 1300, -1))
    # encía (franja rosa con festón alrededor de los dientes)
    gum_top = 1290
    body.append(f"<path d='M -60 {gum_top+10} Q 80 {gum_top-40} 190 {gum_top+30} Q 280 {gum_top+70} 330 {gum_top+20} "
                f"L 330 {gum_top+150} L 750 {gum_top+150} L 750 {gum_top+20} Q 800 {gum_top+70} 890 {gum_top+30} Q 1000 {gum_top-40} {W+60} {gum_top+10} "
                f"L {W+60} 1440 L -60 1440 Z' fill='{GUM}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # encía central (alrededor de la muela de leche): se abre en la revelación
    open_k = seg(t, 7.1, 7.6)
    gx = lerp(0, 40, open_k)
    body.append(f"<path d='M 320 {gum_top+20} Q 360 {gum_top-30 - 10*open_k:.0f} {420-gx:.0f} {gum_top+10:.0f} L {420-gx:.0f} 1440 L 320 1440 Z' fill='{GUM}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    body.append(f"<path d='M 760 {gum_top+20} Q 720 {gum_top-30 - 10*open_k:.0f} {660+gx:.0f} {gum_top+10:.0f} L {660+gx:.0f} 1440 L 760 1440 Z' fill='{GUM}' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>")
    # brillo de encía
    body.append(f"<path d='M 90 {gum_top+40} Q 180 {gum_top+70} 250 {gum_top+80}' fill='none' stroke='#ffb3c1' stroke-width='10' stroke-linecap='round'/>")
    body.append(f"<path d='M 990 {gum_top+40} Q 900 {gum_top+70} 830 {gum_top+80}' fill='none' stroke='#ffb3c1' stroke-width='10' stroke-linecap='round'/>")

    # muela de leche: se tambalea (suelta) y en la revelación salta fuera
    L = lerp(200, 2, seg(t, 4.9, 7.1))
    amp = 2.5 + 5.5 * push
    wob = amp * math.sin(t * 2 * math.pi * (1.6 + 0.8 * push))
    pop = seg(t, 7.1, 7.75)
    bx = lerp(540, 800, pop)
    by = lerp(1300, 1250, pop) - 70 * math.sin(math.pi * pop) + 8 * math.sin(t * 3) * seg(t, 7.8, 8.4)
    brot = wob * (1 - pop) + lerp(0, 16, pop) + 3 * math.sin(t * 2.4) * seg(t, 7.8, 8.4)
    if t < 2.4:
        mood_b, look_b = "happy", (0, 0)
    elif t < 4.9:
        mood_b, look_b = "wow", (0, 8)
    elif t < 7.15:
        mood_b, look_b = "wow", (-4, 6)
    else:
        mood_b, look_b = "happy", (-8, 2)
    # migas de raíz que se deshacen
    if 4.9 < t < 7.4:
        for cx_, cy_, cr, ph in CRUMBS:
            k = ((t * 0.9 + cy_) % 1)
            for sx in (-1, 1):
                px = 540 + sx * 75 + cx_ * 30
                py = 1300 + L * 1.1 + 10 - 70 * k
                body.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{cr*(1-k):.1f}' fill='{TOOTH_SH}' stroke='{INK}' stroke-width='3' opacity='{(1-k)*0.9:.2f}'/>")
    body.append(baby_tooth(t, bx, by, brot, L, 1.1, mood_b, look_b))
    # rayitas de "se mueve"
    if t < 7.1:
        a = 0.5 + 0.5 * math.sin(t * 8)
        for sx in (-1, 1):
            body.append(f"<path d='M {540 + sx*175:.0f} 1110 Q {540 + sx*195:.0f} 1150 {540 + sx*175:.0f} 1190' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' opacity='{a*0.7:.2f}'/>")
    # chispas de la revelación
    if t > 7.15:
        k = seg(t, 7.15, 8.6)
        for ang, dist, sr in SPARKS:
            r_ = dist * k
            px = 540 + r_ * math.cos(ang); py = 1180 + r_ * math.sin(ang) * 0.8
            tw = 0.6 + 0.4 * math.sin(t * 7 + ang * 3)
            sz = sr * tw * (1.2 - 0.5 * k)
            body.append(f"<path d='M {px:.0f} {py-sz*1.8:.0f} Q {px:.0f} {py:.0f} {px+sz*1.8:.0f} {py:.0f} Q {px:.0f} {py:.0f} {px:.0f} {py+sz*1.8:.0f} Q {px:.0f} {py:.0f} {px-sz*1.8:.0f} {py:.0f} Q {px:.0f} {py:.0f} {px:.0f} {py-sz*1.8:.0f} Z' fill='#fff3a0' stroke='{INK}' stroke-width='3'/>")
    s.append(zoom(540, 1300, z, zoom(540, 1330, 1.18, "".join(body))))
    s.append("</svg>")
    return "".join(s)
