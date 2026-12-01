"""Marte es rojo porque está OXIDADO: su polvo y sus rocas tienen óxido de hierro, como un clavo viejo.

0-2,4 s  Marte (personaje original con cara) entra rodando desde abajo a la derecha; su lunita gira alrededor.
2,4-5 s  aparece flotando un clavo de hierro gris y brillante; Marte lo mira.
5-7,4 s  el clavo empieza a llenarse de manchas de óxido; Marte se fija con curiosidad.
7,4 s    REVELACION: el clavo queda rojo de óxido, Marte brilla rojo intenso con halo, nube de polvo
         oxidado y zoom de cámara.
"""
import math
import numpy as np
from lib import W, H, INK, LW, clamp, ease, seg, lerp, mix

DUR = 10.0
REVELACION = 7.4    # el óxido se revela: golpe musical
MUSICA = 6

rng = np.random.default_rng(23)
STARS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5.5), rng.uniform(0, 6.28)) for _ in range(120)]
POLVO = [(rng.uniform(0, 6.28), rng.uniform(330, 470), rng.uniform(5, 12), rng.uniform(0.3, 0.9)) for _ in range(46)]
MANCHAS = [(rng.uniform(-110, 110), rng.uniform(-14, 14), rng.uniform(10, 22), rng.uniform(0, 1)) for _ in range(16)]

MX, MY, MR = 650, 1440, 280          # Marte en su sitio final


def fondo(t, rev):
    s = []
    for sx, sy, sr, ph in STARS:
        a = 0.45 + 0.45 * math.sin(t * 2.4 + ph)
        s.append(f"<circle cx='{sx:.0f}' cy='{sy:.0f}' r='{sr:.1f}' fill='#fff8e6' opacity='{a:.2f}'/>")
    # nebulosa suave arriba a la derecha
    s.append(f"<ellipse cx='{820 + 20*math.sin(t*0.4):.0f}' cy='520' rx='330' ry='190' fill='url(#neb)' opacity='0.7'/>")
    # Sol pequeño y lejano a la izquierda (luz)
    s.append(f"<circle cx='120' cy='760' r='120' fill='url(#solglow)'/>")
    s.append(f"<circle cx='120' cy='760' r='34' fill='#fff3c4' stroke='#ffcf6a' stroke-width='6'/>")
    return "".join(s)


def luna(t, delante):
    """Fobos, lunita con forma de patata que da vueltas a Marte."""
    a = t * 0.9 + 1.2
    x = MX + 440 * math.cos(a); y = MY - 60 + 120 * math.sin(a)
    front = math.sin(a) > 0
    sc = 1.0 if front else 0.8
    return (f"<g transform='translate({x:.1f},{y:.1f}) scale({sc}) rotate({t*30:.1f})'>"
            f"<path d='M-34 -6 Q-30 -30 0 -28 Q30 -30 36 -4 Q40 24 6 26 Q-36 30 -34 -6 Z' fill='#a58c7a' stroke='{INK}' stroke-width='7'/>"
            f"<circle cx='-10' cy='-6' r='7' fill='#7e6a5c'/><circle cx='14' cy='10' r='5' fill='#7e6a5c'/></g>")


def marte(t, rev):
    entra = seg(t, 0, 2.4)
    x = lerp(930, MX, entra); y = lerp(1700, MY, entra)
    giro = lerp(-200, 0, entra)                  # rueda al entrar
    bob = 8 * math.sin(t * 2.2) if t > 2.4 else 0
    sc = 1 + 0.07 * math.sin(math.pi * clamp((t - REVELACION) / 0.6)) if t > REVELACION else 1
    base = mix("#d2643a", "#e2421f", rev)
    osc = mix("#a8462a", "#b52a14", rev)
    claro = mix("#e88a5a", "#ff7a3d", rev)
    desliz = (t * 26) % 400                     # la superficie gira despacio
    g = [f"<g transform='translate({x:.1f},{y + bob:.1f}) scale({sc:.4f})'>"]
    g.append(f"<ellipse cx='0' cy='{MR + 40}' rx='{MR*0.8:.0f}' ry='26' fill='#000' opacity='0.0'/>")
    g.append(f"<g transform='rotate({giro:.1f})'>")
    g.append(f"<circle r='{MR}' fill='{base}'/>")
    g.append("<g clip-path='url(#clipm)'>")
    for off in (-400, 0, 400):
        dx = off + desliz - 200
        g.append(f"<g transform='translate({dx:.1f},0)'>"
                 f"<path d='M-260 -60 Q-200 -120 -120 -90 Q-60 -40 -110 10 Q-170 50 -230 20 Z' fill='{osc}'/>"
                 f"<path d='M40 120 Q120 80 190 130 Q230 190 150 220 Q70 230 40 180 Z' fill='{osc}'/>"
                 f"<path d='M-80 170 Q-30 150 0 190 Q-20 240 -90 230 Z' fill='{osc}' opacity='0.8'/>"
                 f"<circle cx='120' cy='-150' r='34' fill='{claro}' stroke='{osc}' stroke-width='6'/>"
                 f"<circle cx='-150' cy='160' r='24' fill='{claro}' stroke='{osc}' stroke-width='5'/>"
                 f"<circle cx='190' cy='20' r='18' fill='{claro}' stroke='{osc}' stroke-width='5'/>"
                 "</g>")
    # sombra del lado contrario al Sol (luz desde arriba a la izquierda)
    g.append(f"<circle cx='70' cy='60' r='{MR}' fill='none' stroke='#5a1e10' stroke-width='90' opacity='0.18'/>")
    g.append("</g>")
    # casquete polar
    g.append(f"<path d='M-110 -252 Q0 -305 110 -252 Q55 -220 0 -225 Q-55 -220 -110 -252 Z' fill='#fdf6ee' stroke='{INK}' stroke-width='6'/>")
    g.append(f"<circle r='{MR}' fill='none' stroke='{INK}' stroke-width='{LW + 2}'/>")
    g.append("</g>")
    # cara (no gira)
    mira = lerp(0, -22, seg(t, 2.6, 3.4)) * (1 - seg(t, 7.4, 7.9))
    sube = lerp(0, -8, seg(t, 2.6, 3.4)) * (1 - seg(t, 7.4, 7.9))
    sorpresa = seg(t, 7.4, 7.75)
    blink = 1.0 if ((t + 1.3) % 2.7) > 0.13 or 7.2 < t < 8.6 else 0.12
    er = 52 * (1 + 0.18 * sorpresa)
    for ex in (-95, 95):
        g.append(f"<ellipse cx='{ex}' cy='-30' rx='{er:.1f}' ry='{er*1.12*blink:.1f}' fill='#fff' stroke='{INK}' stroke-width='8'/>")
        if blink > 0.5:
            g.append(f"<circle cx='{ex + mira:.1f}' cy='{-26 + sube:.1f}' r='{27 - 5*sorpresa:.1f}' fill='#2a1a14'/>"
                     f"<circle cx='{ex + mira - 9:.1f}' cy='{-36 + sube:.1f}' r='9' fill='#fff'/>")
    # mejillas
    g.append(f"<ellipse cx='-165' cy='50' rx='34' ry='20' fill='#ff9b85' opacity='0.75'/>")
    g.append(f"<ellipse cx='165' cy='50' rx='34' ry='20' fill='#ff9b85' opacity='0.75'/>")
    # boca: sonrisa -> "¡oh!" -> sonrisa grande
    oh = sorpresa * (1 - seg(t, 8.4, 8.9))
    if oh > 0.3:
        g.append(f"<ellipse cx='0' cy='75' rx='{26 + 6*oh:.1f}' ry='{34*oh:.1f}' fill='#5a1414' stroke='{INK}' stroke-width='7'/>")
    else:
        w = 55 if t < 8.4 else 70
        g.append(f"<path d='M{-w} 55 Q0 {115 if t > 8.4 else 100} {w} 55' fill='#7a1c14' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    g.append("</g>")
    return "".join(g)


def clavo(t, oxido):
    ap = seg(t, 2.3, 3.2)
    if ap <= 0:
        return ""
    x = lerp(-180, 215, ap); y = 1190 + 14 * math.sin(t * 1.7)
    ang = 62 + 6 * math.sin(t * 1.3)
    sc = 1.3 * (1 + 0.1 * math.sin(math.pi * clamp((t - REVELACION) / 0.5))) if t > REVELACION else 1.3
    metal = mix("#b8c0c9", "#b2471f", oxido)
    metal2 = mix("#8d96a1", "#8a3214", oxido)
    brillo = 1 - oxido
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({sc:.3f})'>"]
    # cuerpo del clavo (horizontal, cabeza a la izquierda)
    g.append(f"<path d='M-120 -19 L115 -19 L165 0 L115 19 L-120 19 Z' fill='{metal}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>")
    g.append(f"<rect x='-146' y='-56' width='26' height='112' rx='9' fill='{metal2}' stroke='{INK}' stroke-width='7'/>")
    # brillo metálico
    if brillo > 0.05:
        g.append(f"<line x1='-100' y1='-5' x2='90' y2='-5' stroke='#ffffff' stroke-width='5' stroke-linecap='round' opacity='{0.85*brillo:.2f}'/>")
        g.append(f"<line x1='-136' y1='-40' x2='-136' y2='14' stroke='#ffffff' stroke-width='5' stroke-linecap='round' opacity='{0.8*brillo:.2f}'/>")
    # manchas de óxido que van apareciendo
    for mx, my, mr, d in MANCHAS:
        k = clamp((oxido * 1.6) - d * 0.8)
        if k > 0.02:
            g.append(f"<ellipse cx='{mx:.0f}' cy='{my:.0f}' rx='{mr*k:.1f}' ry='{min(12, mr*0.6)*k:.1f}' fill='#9c3a14' opacity='0.9'/>")
    g.append("</g>")
    # destellos del metal limpio
    if brillo > 0.3:
        for i in range(2):
            ph = (t * 1.3 + i * 0.5) % 1
            if ph < 0.35:
                k = math.sin(math.pi * ph / 0.35) * brillo
                sx = x + (-60 + 120 * i); sy = y - 40 + 70 * i
                g.append(f"<path d='M{sx} {sy - 22*k:.1f} L{sx + 6*k:.1f} {sy} L{sx} {sy + 22*k:.1f} L{sx - 6*k:.1f} {sy} Z' fill='#fff'/>")
    return "".join(g)


def polvo(t, rev):
    if rev <= 0:
        return ""
    s = []
    for a0, r, pr, sp in POLVO:
        a = a0 + t * sp
        rr = r * (0.75 + 0.25 * rev)
        px = MX + rr * math.cos(a); py = MY + rr * 0.85 * math.sin(a)
        s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='{pr:.1f}' fill='#ff7a3d' stroke='{INK}' stroke-width='3' opacity='{0.9*rev:.2f}'/>")
    return "".join(s)


def frame(t):
    rev = seg(t, REVELACION - 0.1, 8.0)
    oxido = seg(t, 5.0, 7.3) * 0.55 + 0.45 * seg(t, 7.3, 7.9)
    z = 1 + 0.13 * seg(t, REVELACION, 8.15)
    defs = (
        "<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'>"
        f"<stop offset='0' stop-color='#120a2e'/><stop offset='0.55' stop-color='#26145a'/><stop offset='1' stop-color='{mix('#3a1a5e', '#5a1a3a', rev)}'/></linearGradient>"
        "<radialGradient id='neb'><stop offset='0' stop-color='#7a4ad0' stop-opacity='0.55'/><stop offset='1' stop-color='#7a4ad0' stop-opacity='0'/></radialGradient>"
        "<radialGradient id='solglow'><stop offset='0' stop-color='#fff1b8' stop-opacity='0.8'/><stop offset='1' stop-color='#ffb347' stop-opacity='0'/></radialGradient>"
        f"<radialGradient id='halo'><stop offset='0.55' stop-color='#ff5a1f' stop-opacity='{0.75*rev:.3f}'/>"
        f"<stop offset='0.8' stop-color='#ff8a3d' stop-opacity='{0.35*rev:.3f}'/><stop offset='1' stop-color='#ff8a3d' stop-opacity='0'/></radialGradient>"
        f"<clipPath id='clipm'><circle r='{MR - 2}'/></clipPath>"
    )
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
         f"<defs>{defs}</defs>", f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"]
    cont = [fondo(t, rev)]
    # halo rojo en la revelación
    if rev > 0:
        cont.append(f"<circle cx='{MX}' cy='{MY}' r='{MR*1.9:.0f}' fill='url(#halo)'/>")
        for i in range(12):
            a = i * math.pi / 6 + t * 0.4
            r1 = MR + 40; r2 = MR + 40 + 130 * rev
            cont.append(f"<line x1='{MX + r1*math.cos(a):.0f}' y1='{MY + r1*math.sin(a):.0f}' x2='{MX + r2*math.cos(a):.0f}' y2='{MY + r2*math.sin(a):.0f}' "
                        f"stroke='#ffb07a' stroke-width='10' stroke-linecap='round' opacity='{0.55*rev:.2f}'/>")
    cont.append(luna(t, False))
    cont.append(marte(t, rev))
    cont.append(polvo(t, rev))
    cont.append(clavo(t, oxido))
    s.append(f"<g transform='translate({MX},{MY}) scale({z:.4f}) translate({-MX},{-MY})'>" + "".join(cont) + "</g>")
    s.append("</svg>")
    return "".join(s)
