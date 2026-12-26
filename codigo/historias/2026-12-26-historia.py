"""Episodio: "Viaje al Sol" con Sombri, una navecita con sombrilla.

Datos (verificados el 26-12-2026):
- Las manchas solares son zonas más frías que el resto de la superficie (unos 7.000 °F, ~3.900 °C, frente
  a 10.000 °F según NOAA SWPC; unos 4.200 °C frente a 6.000 °C según UCAR); se ven oscuras solo por
  contraste: una mancha sola en el cielo nocturno brillaría como la Luna llena (UCAR Center for Science
  Education «Sunspots»). Los grupos más grandes son muchas veces más grandes que la Tierra (NOAA SWPC
  «Sunspots/Solar Cycle»).
- Cada segundo, una estrella como el Sol convierte 4 millones de toneladas de su materia en luz y calor
  por fusión nuclear (NASA StarChild «What makes the Sun shine?»); puede brillar unos 10.000 millones
  de años y lleva unos 4.500 millones (misma fuente).
- La corona supera los 2 millones de °F (más de un millón de °C) mientras la superficie está a unos
  10.000 °F (~5.500 °C): casi 200 veces más caliente; es el «problema del calentamiento de la corona»,
  una de las grandes preguntas sin resolver de la astrofísica (NASA «Parker Solar Probe and the curious
  case of the hot corona»).
- Evento Carrington: el 1-09-1859 Richard Carrington vio un destello de luz blanca en unas manchas solares;
  unas 17 horas después las auroras llegaron hasta Panamá, los telégrafos dejaron de funcionar (nadie podía
  enviar mensajes) y unos mineros de las Montañas Rocosas se levantaron a la 1 de la madrugada a hacer el
  desayuno creyendo que ya amanecía (NOAA NESDIS «What was the Carrington Event?»).
- La sonda Parker Solar Probe de la NASA pasó el 24-12-2024 a 3,8 millones de millas (~6,1 millones de
  km) de la superficie del Sol a 430.000 mph (~692.000 km/h), más rápido que ningún objeto fabricado por
  humanos; si la distancia Sol-Tierra fuera un campo de fútbol americano estaría a 4 yardas (~3,7 m) de
  la zona de anotación (unos 4 m en un campo de 100 m); su escudo de espuma de carbono debía calentarse hasta unos 1.800 °F (~980 °C)
  (NASA Science «NASA's Parker Solar Probe makes history with closest pass to Sun», 27-12-2024).
  Madrid-Nueva York (~5.770 km) a 692.000 km/h (~192 km/s): unos 30 s (cálculo propio).
"""
import math
import numpy as np
from lib import INK, LW, clamp, ease, seg, lerp, mix

ID = "2026-12-26-historia"
TITULO = "Viaje al Sol"
VOZ = "em_alex"
VELOCIDAD = 0.96
MUSICA = 35

W, H = 1920, 1080
rng = np.random.default_rng(1226)
ESTRELLAS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4.0), rng.uniform(0, 6.3)) for _ in range(110)]
RAPIDAS = [(rng.uniform(0, 1), rng.uniform(220, 960), rng.uniform(0.6, 1.4)) for _ in range(30)]
GRAN = []
while len(GRAN) < 70:
    u, v = rng.uniform(-1, 1), rng.uniform(-1, 1)
    if u * u + v * v < 0.92:
        GRAN.append((u, v, rng.uniform(0.03, 0.06), rng.uniform(0, 6.3)))
PART = [(rng.uniform(0, 1), rng.uniform(-1, 1), rng.uniform(0.6, 1.4)) for _ in range(60)]
CONFETI = [(rng.uniform(0, 6.283), rng.uniform(0.5, 1.0), rng.choice(["#ff4f8b", "#ffd23f", "#2ec4b6", "#7ad3ff", "#b388ff"])) for _ in range(26)]


# ================= piezas comunes =================
def espacio(t, top="#0b0a2e", bot="#2a1559", vel=0.0, idg="esp", nc1="#ff9a3d", nc2="#ff5ad8"):
    s = [f"<defs><linearGradient id='{idg}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='1' stop-color='{bot}'/></linearGradient>"
         f"<radialGradient id='{idg}n1'><stop offset='0' stop-color='{nc1}' stop-opacity='0.2'/>"
         f"<stop offset='1' stop-color='{nc1}' stop-opacity='0'/></radialGradient>"
         f"<radialGradient id='{idg}n2'><stop offset='0' stop-color='{nc2}' stop-opacity='0.16'/>"
         f"<stop offset='1' stop-color='{nc2}' stop-opacity='0'/></radialGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#{idg})'/>",
         f"<ellipse cx='{480 + 40 * math.cos(t * 0.25):.0f}' cy='300' rx='600' ry='260' fill='url(#{idg}n2)'/>",
         f"<ellipse cx='{1300 + 40 * math.sin(t * 0.2):.0f}' cy='820' rx='640' ry='300' fill='url(#{idg}n1)'/>"]
    for x, y, r, f in ESTRELLAS:
        a = 0.45 + 0.45 * math.sin(t * 2.2 + f * 3)
        s.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.1f}' fill='#fff' opacity='{a:.2f}'/>")
    if vel > 0.01:
        for u, y, v in RAPIDAS:
            x = W + 200 - ((u * W + t * 1400 * v * vel) % (W + 400))
            largo = 140 * vel * v
            s.append(f"<line x1='{x:.0f}' y1='{y:.0f}' x2='{x + largo:.0f}' y2='{y:.0f}' stroke='#ffe8c8' stroke-width='4' "
                     f"stroke-linecap='round' opacity='{0.7 * min(1, vel):.2f}'/>")
    return "".join(s)


def destellos(cx, cy, k, n=10, r=220, col="#fff6a8"):
    if k <= 0 or k >= 1:
        return ""
    s = []
    for i in range(n):
        a = i / n * 2 * math.pi
        d = r * (0.4 + 0.6 * k)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        e = 18 * (1 - k) + 6
        s.append(f"<path d='M{x:.0f} {y - e:.0f} L{x + e * 0.3:.0f} {y:.0f} L{x:.0f} {y + e:.0f} L{x - e * 0.3:.0f} {y:.0f} Z' fill='{col}' opacity='{1 - k:.2f}'/>")
    return "".join(s)


def sol(id_, cx, cy, r, t, corona=0.0, brillo=1.0, protub=True, gran=True):
    """El Sol: disco con degradado, granulación que hierve, protuberancias en el borde y halo."""
    s = [f"<defs><radialGradient id='{id_}g' cx='0.45' cy='0.42' r='0.62'><stop offset='0' stop-color='#fffbe0'/>"
         f"<stop offset='0.45' stop-color='#ffe066'/><stop offset='0.85' stop-color='#ffad1f'/><stop offset='1' stop-color='#ff7b1a'/></radialGradient>"
         f"<radialGradient id='{id_}h'><stop offset='0.55' stop-color='#ffcf5a' stop-opacity='{0.55 * brillo:.2f}'/>"
         f"<stop offset='1' stop-color='#ff9a3d' stop-opacity='0'/></radialGradient>"
         f"<clipPath id='{id_}c'><circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}'/></clipPath></defs>"]
    s.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r * (1.75 + 0.04 * math.sin(t * 2)):.1f}' fill='url(#{id_}h)'/>")
    if corona > 0.01:   # serpentinas de la corona
        for i in range(14):
            a = i / 14 * 2 * math.pi + 0.1 * math.sin(t * 0.6 + i)
            L = r * (0.75 + 0.35 * ((i * 7) % 5) / 4) * (0.9 + 0.1 * math.sin(t * 1.3 + i * 2))
            ex, ey = cx + (r + L) * math.cos(a), cy + (r + L) * math.sin(a)
            p1x, p1y = cx + r * 0.9 * math.cos(a - 0.16), cy + r * 0.9 * math.sin(a - 0.16)
            p2x, p2y = cx + r * 0.9 * math.cos(a + 0.16), cy + r * 0.9 * math.sin(a + 0.16)
            s.append(f"<path d='M{p1x:.0f} {p1y:.0f} Q{ex + 30 * math.sin(t + i):.0f} {ey:.0f} {ex:.0f} {ey:.0f} Q{ex:.0f} {ey:.0f} {p2x:.0f} {p2y:.0f} Z' "
                     f"fill='#fff8e8' opacity='{0.28 * corona:.2f}'/>")
    if protub:
        for i, a0 in enumerate((-0.7, 2.3, 3.9)):
            a = a0 + 0.05 * math.sin(t * 0.8 + i)
            h = r * (0.16 + 0.03 * math.sin(t * 1.5 + i * 2))
            x1, y1 = cx + r * math.cos(a - 0.09), cy + r * math.sin(a - 0.09)
            x2, y2 = cx + r * math.cos(a + 0.09), cy + r * math.sin(a + 0.09)
            qx, qy = cx + (r + h * 2) * math.cos(a), cy + (r + h * 2) * math.sin(a)
            s.append(f"<path d='M{x1:.0f} {y1:.0f} Q{qx:.0f} {qy:.0f} {x2:.0f} {y2:.0f}' fill='none' stroke='#ff5a1f' stroke-width='{max(6, r * 0.05):.0f}' stroke-linecap='round' opacity='0.9'/>"
                     f"<path d='M{x1:.0f} {y1:.0f} Q{qx:.0f} {qy:.0f} {x2:.0f} {y2:.0f}' fill='none' stroke='#ffc04a' stroke-width='{max(3, r * 0.02):.0f}' stroke-linecap='round'/>")
    s.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='url(#{id_}g)'/>")
    if gran:
        g = [f"<g clip-path='url(#{id_}c)'>"]
        for u, v, rr, f in GRAN:
            x = cx + u * r + 0.02 * r * math.sin(t * 0.7 + f)
            y = cy + v * r + 0.02 * r * math.cos(t * 0.6 + f)
            g.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{rr * r * (0.85 + 0.15 * math.sin(t * 1.8 + f)):.0f}' fill='#ffb52e' opacity='0.35'/>")
        g.append("</g>")
        s.append("".join(g))
    s.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    return "".join(s)


def mancha(x, y, s, oscuro=1.0, ang=0.0):
    """Mancha solar: penumbra con filamentos y umbra oscura."""
    pen = mix("#ffd23f", "#b95f12", oscuro)
    umb = mix("#ffe066", "#3a1a0a", oscuro)
    fil = "".join(f"<line x1='{30 * math.cos(i * 0.52):.0f}' y1='{22 * math.sin(i * 0.52):.0f}' x2='{58 * math.cos(i * 0.52):.0f}' "
                  f"y2='{42 * math.sin(i * 0.52):.0f}' stroke='{mix(pen, '#000000', 0.25)}' stroke-width='4' stroke-linecap='round'/>" for i in range(12))
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.0f}) scale({s:.3f})'>"
            f"<path d='M-62 -4 Q-58 -44 -6 -46 Q52 -50 64 -8 Q70 36 10 44 Q-56 48 -62 -4 Z' fill='{pen}' stroke='{INK}' stroke-width='5'/>{fil}"
            f"<path d='M-28 -2 Q-26 -22 0 -22 Q28 -22 30 -2 Q30 20 2 20 Q-28 20 -28 -2 Z' fill='{umb}'/></g>")


def sombri(x, y, s, t, ang=0.0, fuego=1.0, guino=False, sombrilla=0.0, gafas=0.0, sudor=0.0, mareo=0.0, mira=0.0, susto=0.0):
    """Sombri: navecita ovalada verde menta con ventanilla-cara, antena, tobera detrás (izquierda) y una
    sombrilla de rayas que abre hacia delante (derecha, hacia el Sol). Mira hacia +x."""
    parp = 0.12 if ((t + 0.3) % 3.4) < 0.13 or guino else 1.0
    g = [f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"]
    if fuego > 0.01:
        fl = (70 + 24 * math.sin(t * 31)) * fuego
        g.append(f"<path d='M-138 -24 Q{-138 - fl * 1.3:.0f} {6 * math.sin(t * 23):.0f} -138 30 Z' fill='#ff7b2e' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                 f"<path d='M-138 -12 Q{-138 - fl * 0.9:.0f} 3 -138 18 Z' fill='#ffd23f'/>")
    g.append(f"<path d='M-104 -26 L-142 -34 L-142 40 L-104 32 Z' fill='#9aa3ad' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # aletas
    g.append(f"<path d='M-70 60 L-104 104 L-40 86 Z' fill='#ff6f61' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
             f"<path d='M-70 -64 L-104 -104 L-40 -86 Z' fill='#ff6f61' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")
    # antena
    bob = 6 * math.sin(t * 4)
    g.append(f"<path d='M-10 -92 Q-8 -122 {6 + bob:.0f} -140' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
             f"<circle cx='{6 + bob:.0f}' cy='-146' r='12' fill='#ffd23f' stroke='{INK}' stroke-width='5'/>")
    # cuerpo
    g.append(f"<ellipse cx='0' cy='0' rx='120' ry='95' fill='#5fd3b0'/>"
             f"<path d='M-118 20 Q0 70 118 20 A120 95 0 0 1 -118 20 Z' fill='#3fb592'/>"
             f"<path d='M-116 -14 Q0 26 116 -14' fill='none' stroke='#fff' stroke-width='12' opacity='0.85'/>"
             f"<path d='M-76 -62 Q-44 -84 -6 -86' fill='none' stroke='#d9fff2' stroke-width='10' stroke-linecap='round'/>"
             f"<ellipse cx='0' cy='0' rx='120' ry='95' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    for rx in (-82, -54):
        g.append(f"<circle cx='{rx}' cy='30' r='9' fill='#fff6a8' stroke='{INK}' stroke-width='4'/>")
    # ventanilla-cara
    g.append(f"<circle cx='38' cy='-8' r='60' fill='#e9f7ff' stroke='{INK}' stroke-width='{LW}'/>")
    if mareo > 0.5:
        for ex in (16, 62):
            g.append(f"<g transform='translate({ex},-18) rotate({t * 720 % 360:.0f})'><circle r='17' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                     f"<path d='M0 0 Q6 -4 8 2 Q8 10 -2 10 Q-12 8 -12 -2 Q-10 -14 4 -14' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/></g>")
    else:
        ry = 20 * (1 + 0.25 * susto)
        for ex in (16, 62):
            g.append(f"<g transform='translate({ex},-18) scale(1,{parp})'><ellipse rx='16' ry='{ry:.0f}' fill='#fff' stroke='{INK}' stroke-width='5'/>"
                     f"<circle cx='{3 + mira * 5:.0f}' cy='3' r='{10 - 3 * susto:.0f}' fill='#1e2a38'/><circle cx='{mira * 5 - 1:.0f}' cy='-3' r='3.5' fill='#fff'/></g>")
    g.append(f"<circle cx='0' cy='12' r='9' fill='#ff9ec0' opacity='0.8'/><circle cx='80' cy='12' r='9' fill='#ff9ec0' opacity='0.8'/>")
    if susto > 0.5 or mareo > 0.5:
        g.append(f"<ellipse cx='40' cy='22' rx='9' ry='8' fill='#7a2433' stroke='{INK}' stroke-width='4'/>")
    else:
        g.append(f"<path d='M26 16 Q40 30 54 16' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
    if gafas > 0.01:   # gafas de sol que bajan
        gy = lerp(-70, 0, ease(gafas))
        g.append(f"<g transform='translate(0,{gy:.0f})' opacity='{min(1, gafas * 2):.2f}'>"
                 f"<path d='M-6 -30 L84 -30' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='-6' y='-34' width='42' height='30' rx='12' fill='#20242e' stroke='{INK}' stroke-width='5'/>"
                 f"<rect x='42' y='-34' width='42' height='30' rx='12' fill='#20242e' stroke='{INK}' stroke-width='5'/>"
                 f"<path d='M2 -26 L14 -26 M50 -26 L62 -26' stroke='#9fb4ff' stroke-width='4' stroke-linecap='round'/></g>")
    if sudor > 0:
        for i, (dx, dy) in enumerate(((-30, -100), (104, -80))):
            k = ((t * 1.2 + i * 0.5) % 1)
            g.append(f"<path transform='translate({dx},{dy + 30 * k:.0f})' d='M0 -14 Q12 4 0 10 Q-12 4 0 -14 Z' fill='#8fd8ff' "
                     f"stroke='{INK}' stroke-width='4' opacity='{sudor * (1 - k):.2f}'/>")
    if sombrilla > 0.01:
        a = sombrilla
        g.append(f"<line x1='86' y1='-30' x2='176' y2='-30' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
        g.append(f"<g transform='translate(180,-30) rotate(90) scale({lerp(0.15, 1, a):.2f},1)'>"
                 f"<path d='M-140 0 Q0 -190 140 0 Q105 -20 70 0 Q35 -20 0 0 Q-35 -20 -70 0 Q-105 -20 -140 0 Z' fill='#ff5a5f' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<path d='M-70 0 Q-60 -70 0 -95 Q-28 -50 -35 -9 Z M70 0 Q60 -70 0 -95 Q28 -50 35 -9 Z' fill='#fff6e6' opacity='0.9'/>"
                 f"<path d='M-140 0 Q0 -190 140 0 Q105 -20 70 0 Q35 -20 0 0 Q-35 -20 -70 0 Q-105 -20 -140 0 Z' fill='none' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                 f"<circle cx='0' cy='-96' r='8' fill='#ffd23f' stroke='{INK}' stroke-width='4'/></g>")
    g.append("</g>")
    return "".join(g)


def termometro(x, y, k, op, alto=300, col="#e8382f", s=1.0):
    if op <= 0.01:
        return ""
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<rect x='-26' y='{-alto}' width='52' height='{alto + 10}' rx='26' fill='#fff' stroke='{INK}' stroke-width='{LW}'/>"
            f"<rect x='-12' y='{-(alto - 20) * clamp(k) + 10:.0f}' width='24' height='{(alto - 20) * clamp(k):.0f}' fill='{col}'/>"
            f"<circle cy='40' r='50' fill='{col}' stroke='{INK}' stroke-width='{LW}'/>"
            + "".join(f"<line x1='26' y1='{-alto + 40 + i * 50}' x2='6' y2='{-alto + 40 + i * 50}' stroke='{INK}' stroke-width='5'/>" for i in range(5))
            + "</g>")


def tierra(id_, cx, cy, r, t, giro=0.06, sombra=0.35):
    d = []
    for i, (u, v, w, h) in enumerate([(0.0, -0.35, 0.55, 0.38), (0.9, 0.25, 0.4, 0.55), (1.8, -0.1, 0.7, 0.32),
                                      (2.6, 0.45, 0.35, 0.25), (3.5, -0.5, 0.45, 0.3), (4.4, 0.1, 0.6, 0.45), (5.3, -0.25, 0.3, 0.5)]):
        x = cx + r * (((u + t * giro) % 6.283) / 3.1416 - 1) * 1.25
        d.append(f"<ellipse cx='{x:.0f}' cy='{cy + v * r:.0f}' rx='{w * r * 0.55:.0f}' ry='{h * r * 0.5:.0f}' fill='#4caf50' "
                 f"stroke='#2e7d32' stroke-width='{max(3, r * 0.025):.0f}' transform='rotate({(i * 37) % 60 - 30},{x:.0f},{cy + v * r:.0f})'/>")
    for i in range(5):
        x = cx + r * ((((i * 1.3 + t * giro * 1.6) % 6.283) / 3.1416) - 1) * 1.25
        d.append(f"<path d='M{x - r * 0.3:.0f} {cy + (i - 2) * r * 0.33:.0f} q{r * 0.15:.0f} {-r * 0.08:.0f} {r * 0.3:.0f} 0 t{r * 0.3:.0f} 0' fill='none' stroke='#fff' "
                 f"stroke-width='{max(3, r * 0.06):.0f}' stroke-linecap='round' opacity='0.85'/>")
    return (f"<defs><clipPath id='{id_}'><circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}'/></clipPath></defs>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r * 1.18:.1f}' fill='#6fd0ff' opacity='0.22'/>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='#2f8fe0'/>"
            f"<g clip-path='url(#{id_})'>{''.join(d)}"
            f"<circle cx='{cx - r * 0.4:.1f}' cy='{cy:.1f}' r='{r * 1.05:.1f}' fill='#0b0a2e' opacity='{sombra:.2f}' transform='translate({-r * 0.35:.1f},0)'/></g>"
            f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='none' stroke='{INK}' stroke-width='{max(4, min(LW, r * 0.08)):.0f}'/>")


def flash(k, col="#fff6d0"):
    return f"<rect width='{W}' height='{H}' fill='{col}' opacity='{clamp(k):.2f}'/>" if k > 0.01 else ""


# ================= capítulo 0: gancho =================
def esc_intro(t, dur, m):
    s = [espacio(t, "#0d0a2e", "#3a1650", vel=1.0 - seg(t, 0.8, 2.4) + 1.4 * seg(t, dur - 1.8, dur - 0.6), idg="e0")]
    # el Sol a la derecha, con la corona que se enciende con la pregunta
    cor = seg(t, 0.6, 2.2)
    s.append(sol("s0", 1480, 560, 330 + 10 * math.sin(t * 1.5), t, corona=0.5 + 0.5 * cor))
    # algo pasa como un rayo (la nave más rápida, anunciada)
    k = seg(t, m[1] + 1.2, m[1] + 2.2)
    if 0 < k < 1:
        px = lerp(-200, 2200, k)
        s.append(f"<line x1='{px - 520:.0f}' y1='{300 + 60 * k:.0f}' x2='{px:.0f}' y2='{300 + 60 * k:.0f}' stroke='#fff6d0' stroke-width='10' stroke-linecap='round' opacity='0.8'/>"
                 f"<circle cx='{px:.0f}' cy='{300 + 60 * k:.0f}' r='22' fill='#fff' stroke='#ffd23f' stroke-width='8'/>")
    entra = seg(t, 0, 1.8)
    pres = seg(t, m[2] - 0.2, m[2] + 1.0)
    sale = seg(t, dur - 1.6, dur - 0.1)
    calor = seg(t, 0.6, 2.4) * (1 - pres)
    lx = lerp(260, 600, entra) + lerp(0, 120, pres) + lerp(0, 900, sale ** 2) + calor * 5 * math.sin(t * 50)
    ly = 600 + 24 * math.sin(t * 2.1) - lerp(0, 50, pres)
    sc = lerp(1.0, 1.15, pres) * lerp(1, 0.6, sale)
    s.append(sombri(lx, ly, sc, t, ang=lerp(-10, 0, entra) + 4 * math.sin(t * 1.7), fuego=0.8 + 0.6 * (1 - entra) + 0.8 * sale,
                    guino=(m[2] + 1.3 < t < m[2] + 1.7), sombrilla=pres, sudor=calor, susto=calor, mira=0.6))
    s.append(destellos(lx + 150, ly - 30, seg(t, m[2] + 0.1, m[2] + 1.5), 12, 260))
    s.append(flash(seg(t, dur - 0.45, dur)))
    return "".join(s)


# ================= capítulo 1: manchas solares =================
def esc_manchas(t, dur, m):
    s = [espacio(t, "#140a26", "#3a1236", idg="e1")]
    cx, cy, r = 1340, 640, 560
    s.append(sol("s1", cx, cy, r, t, corona=0.3))
    ap = seg(t, m[0] + 0.8, m[0] + 2.4)
    grupos = [(1120, 520, 1.0, 10), (1210, 560, 0.7, -20), (1050, 600, 0.55, 30), (1450, 760, 0.8, 15), (1520, 450, 0.5, -10)]
    s.append(f"<g clip-path='url(#s1c)'>")
    for i, (x, y, sc, a) in enumerate(grupos):
        if i == 0 and t > m[4] - 0.2:
            continue
        s.append(mancha(x, y, sc * ease(seg(t, m[0] + 0.8 + i * 0.25, m[0] + 1.6 + i * 0.25)) * 1.3, 1.0, a))
    s.append("</g>")
    # bucles magnéticos sobre las manchas (frase 2)
    mag = seg(t, m[2], m[2] + 1.0) * (1 - seg(t, m[4] - 0.4, m[4]))
    if mag > 0:
        for i, (x1, x2, h) in enumerate(((1040, 1250, 150), (1080, 1210, 90), (1420, 1560, 120))):
            y0 = 560 if i < 2 else 700
            hh = h * (0.9 + 0.1 * math.sin(t * 2 + i))
            s.append(f"<path d='M{x1} {y0} C{x1} {y0 - hh * 1.3:.0f} {x2} {y0 - hh * 1.3:.0f} {x2} {y0}' fill='none' stroke='#ff4f8b' stroke-width='9' "
                     f"stroke-linecap='round' opacity='{0.9 * mag:.2f}' stroke-dasharray='26 16' stroke-dashoffset='{-t * 60:.0f}'/>")
    # la Tierra al lado de un grupo de manchas, para comparar (frase 1)
    comp = seg(t, m[1] + 0.3, m[1] + 1.4) * (1 - seg(t, m[2] + 0.5, m[2] + 1.2))
    if comp > 0:
        ex = lerp(700, 1120, comp)
        s.append(f"<g opacity='{min(1, comp * 1.5):.2f}'>{tierra('t1', ex, 380, 46, t, sombra=0.2)}</g>")
        s.append(f"<path d='M{ex - 50:.0f} 450 L{ex + 50:.0f} 450' stroke='#fff' stroke-width='6' stroke-linecap='round' opacity='{comp:.2f}'/>"
                 f"<ellipse cx='1130' cy='545' rx='{150 * comp:.0f}' ry='{110 * comp:.0f}' fill='none' stroke='#fff' stroke-width='6' stroke-dasharray='18 12' opacity='{comp:.2f}'/>")
    # la mancha sola en el cielo nocturno brilla como la Luna llena (frase 4)
    lun = seg(t, m[4] - 0.2, m[4] + 1.6)
    if lun > 0:
        noche = seg(t, m[4] + 0.6, m[4] + 1.8)
        s.append(f"<g opacity='{noche:.2f}'><rect x='130' y='250' width='600' height='460' rx='40' fill='#0a1840' stroke='{INK}' stroke-width='{LW}'/>"
                 + "".join(f"<circle cx='{180 + (i * 97) % 520}' cy='{290 + (i * 53) % 220}' r='3' fill='#fff' opacity='0.8'/>" for i in range(16))
                 + f"<path d='M130 650 L280 560 L380 610 L500 530 L620 600 L730 570 L730 670 Q730 710 690 710 L170 710 Q130 710 130 670 Z' fill='#1b2b4f' stroke='{INK}' stroke-width='6'/></g>")
        mx, my = lerp(1120, 430, ease(lun)), lerp(520, 410, ease(lun)) - 60 * math.sin(math.pi * lun)
        b = seg(t, m[4] + 1.2, m[4] + 2.6)
        if b > 0:
            s.append(f"<circle cx='{mx:.0f}' cy='{my:.0f}' r='{150 + 10 * math.sin(t * 3):.0f}' fill='#fff8d8' opacity='{0.35 * b:.2f}'/>")
        s.append(mancha(mx, my, 1.3, 1 - b))
        s.append(destellos(mx, my, seg(t, m[4] + 1.3, m[4] + 2.9), 12, 200))
    s.append(sombri(330 + 20 * math.sin(t * 0.7), 830 + 12 * math.sin(t * 1.3), 0.85, t, ang=-6, fuego=0.6,
                    gafas=seg(t, 0.4, 1.4), mira=0.8, susto=seg(t, m[3], m[3] + 0.3) * (1 - seg(t, m[3] + 1.6, m[3] + 2))))
    return "".join(s)


# ================= capítulo 2: el Sol adelgaza =================
def atomo(x, y, r, col="#ff5a5f"):
    return (f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{col}' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='{x - r * 0.3:.0f}' cy='{y - r * 0.3:.0f}' r='{r * 0.3:.0f}' fill='#fff' opacity='0.6'/>")


def esc_fusion(t, dur, m):
    s = [espacio(t, "#1a0a22", "#46142e", idg="e2")]
    cx, cy = 1380, 600
    flaco = seg(t, m[3] + 0.3, m[3] + 2.5)
    r = 400 * (1 - 0.06 * flaco)
    s.append(sol("s2", cx, cy, r, t, corona=0.4))
    # núcleo brillante
    nuc = seg(t, m[1] - 0.3, m[1] + 0.6)
    s.append(f"<circle cx='{cx}' cy='{cy}' r='{90 + 8 * math.sin(t * 6):.0f}' fill='#fffbe8' opacity='{0.85 * nuc:.2f}' stroke='#fff' stroke-width='6'/>")
    # lupa con la fusión (frase 1)
    lupa = seg(t, m[1], m[1] + 0.8) * (1 - seg(t, m[3] - 0.2, m[3] + 0.4))
    if lupa > 0:
        lx, ly, lr = 640, 560, 230 * lupa
        s.append(f"<path d='M{cx - 60} {cy - 70} L{lx + 120:.0f} {ly - lr * 0.95:.0f} M{cx - 60} {cy + 70} L{lx + 120:.0f} {ly + lr * 0.95:.0f}' stroke='#fff' stroke-width='5' stroke-dasharray='14 10' opacity='{lupa:.2f}'/>")
        s.append(f"<circle cx='{lx}' cy='{ly}' r='{lr:.0f}' fill='#ffb52e' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle cx='{lx}' cy='{ly}' r='{lr * 0.9:.0f}' fill='#ffd66b'/>")
        for j in range(3):   # parejas de átomos que chocan y se unen con un destello
            ph = ((t - m[1]) * 0.7 + j / 3) % 1
            ox, oy = lx + [-70, 60, 0][j] * lupa, ly + [-80, -10, 95][j] * lupa
            if ph < 0.5:
                d = lerp(90, 0, ph / 0.5) * lupa
                s.append(atomo(ox - d, oy, 30 * lupa) + atomo(ox + d, oy, 30 * lupa, "#5ac8ff"))
            else:
                k = (ph - 0.5) / 0.5
                s.append(f"<circle cx='{ox:.0f}' cy='{oy:.0f}' r='{lerp(20, 80, k) * lupa:.0f}' fill='#fff' opacity='{0.8 * (1 - k):.2f}'/>")
                s.append(atomo(ox, oy, 40 * lupa, "#b388ff"))
        s.append(f"<circle cx='{lx}' cy='{ly}' r='{lr:.0f}' fill='none' stroke='{INK}' stroke-width='{LW}'/>")
    # cada segundo: pedacitos de Sol que salen convertidos en luz (frase 2)
    luz = seg(t, m[2], m[2] + 0.8) * (1 - seg(t, m[4], m[4] + 1))
    if luz > 0:
        for i in range(16):
            a = i / 16 * 2 * math.pi + 0.2
            k = ((t * 0.9 + i * 0.37) % 1)
            d = r * 1.02 + k * 420
            x, y = cx + d * math.cos(a), cy + d * math.sin(a)
            s.append(f"<line x1='{x:.0f}' y1='{y:.0f}' x2='{x + 70 * math.cos(a):.0f}' y2='{y + 70 * math.sin(a):.0f}' stroke='#fff3a8' stroke-width='12' "
                     f"stroke-linecap='round' opacity='{luz * (1 - k):.2f}'/>")
        pul = (t - m[2]) % 1
        s.append(f"<circle cx='{cx}' cy='{cy}' r='{r + pul * 200:.0f}' fill='none' stroke='#fff6d0' stroke-width='8' opacity='{luz * (1 - pul) * 0.7:.2f}'/>")
    # cinta métrica que se ajusta: el Sol adelgaza (frase 3)
    cin = seg(t, m[3] - 0.2, m[3] + 0.6) * (1 - seg(t, m[4] + 1.5, m[4] + 2.2))
    if cin > 0:
        s.append(f"<g opacity='{cin:.2f}'><path d='M{cx - r - 10:.0f} {cy} A{r + 10:.0f} {r * 0.26:.0f} 0 0 0 {cx + r + 10:.0f} {cy}' fill='none' stroke='{INK}' stroke-width='44' stroke-linecap='round'/>"
                 f"<path d='M{cx - r - 10:.0f} {cy} A{r + 10:.0f} {r * 0.26:.0f} 0 0 0 {cx + r + 10:.0f} {cy}' fill='none' stroke='#ffe8f0' stroke-width='32' stroke-linecap='round'/>"
                 f"<path d='M{cx - r - 10:.0f} {cy} A{r + 10:.0f} {r * 0.26:.0f} 0 0 0 {cx + r + 10:.0f} {cy}' fill='none' stroke='#e64980' stroke-width='14' stroke-dasharray='4 26'/>"
                 f"<rect x='{cx - r - 70:.0f}' y='{cy - 40}' width='80' height='80' rx='16' fill='#e64980' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{cx - r - 30:.0f}' cy='{cy}' r='16' fill='#ffe8f0' stroke='{INK}' stroke-width='4'/></g>")
        s.append(destellos(cx - r - 30, cy, seg(t, m[3] + 1.0, m[3] + 2.4), 10, 140))
    tranq = seg(t, m[4], m[4] + 0.8)
    s.append(sombri(300 + 15 * math.sin(t * 0.8), lerp(560, 820, seg(t, m[1] - 0.4, m[1] + 0.6)) + 14 * math.sin(t * 1.4), 0.82, t, ang=-5,
                    fuego=0.6, sombrilla=seg(t, m[0] + 1.4, m[0] + 2.4), gafas=1, sudor=seg(t, m[0], m[0] + 1) * (1 - tranq),
                    susto=seg(t, m[3], m[3] + 0.3) * (1 - tranq), guino=(m[4] + 1.2 < t < m[4] + 1.6), mira=0.7))
    return "".join(s)


# ================= capítulo 3: la corona =================
def interrog(x, y, s, op):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' opacity='{op:.2f}'>"
            f"<path d='M-22 -30 Q-22 -60 4 -60 Q30 -60 30 -36 Q30 -18 10 -8 Q2 -2 2 12' fill='none' stroke='{INK}' stroke-width='18' stroke-linecap='round'/>"
            f"<path d='M-22 -30 Q-22 -60 4 -60 Q30 -60 30 -36 Q30 -18 10 -8 Q2 -2 2 12' fill='none' stroke='#ffd23f' stroke-width='9' stroke-linecap='round'/>"
            f"<circle cx='2' cy='36' r='10' fill='#ffd23f' stroke='{INK}' stroke-width='5'/></g>")


def hoguera(x, y, t, s=1.0):
    fl = "".join(f"<path d='M{-30 + i * 30} 0 Q{-50 + i * 30} {-50 - 10 * math.sin(t * 9 + i):.0f} {-30 + i * 30 + 6 * math.sin(t * 7 + i):.0f} {-95 - 15 * math.sin(t * 11 + i * 2):.0f} "
                 f"Q{-10 + i * 30} -50 {-30 + i * 30 + 22} 0 Z' fill='{['#ff7b2e', '#ffd23f', '#ff5a1f'][i]}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>" for i in range(3))
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<circle cx='0' cy='-40' r='110' fill='#ffb347' opacity='{0.22 + 0.05 * math.sin(t * 8):.2f}'/>{fl}"
            f"<rect x='-70' y='-6' width='140' height='22' rx='10' fill='#8b5a2b' stroke='{INK}' stroke-width='6' transform='rotate(8)'/>"
            f"<rect x='-70' y='-6' width='140' height='22' rx='10' fill='#a0522d' stroke='{INK}' stroke-width='6' transform='rotate(-8)'/></g>")


def esc_corona(t, dur, m):
    ecl = seg(t, m[1] - 0.2, m[1] + 1.2) * (1 - seg(t, m[2] - 0.3, m[2] + 0.5))
    s = [espacio(t, mix("#160a2a", "#05040f", ecl), mix("#3a1650", "#0b0a1e", ecl), idg="e3")]
    cx, cy, r = 1380, 590, 250
    s.append(sol("s3", cx, cy, r, t, corona=lerp(0.9, 2.2, ecl), brillo=1 - 0.5 * ecl))
    if ecl > 0:   # la Luna tapa el Sol: solo se ve la corona
        lx = lerp(cx + 700, cx, ecl)
        s.append(f"<circle cx='{lx:.0f}' cy='{cy}' r='{r + 6}' fill='#14121e' stroke='{INK}' stroke-width='{LW}'/>"
                 f"<circle cx='{lx - 60:.0f}' cy='{cy - 70}' r='34' fill='#1f1c2c'/><circle cx='{lx + 80:.0f}' cy='{cy + 40}' r='24' fill='#1f1c2c'/>")
    # dos termómetros: en la superficie (frase 2) y en la corona, más lejos (frase 3)
    t1 = seg(t, m[2], m[2] + 0.5) * (1 - seg(t, m[4] - 0.3, m[4] + 0.2))
    s.append(termometro(cx - r - 70, cy + 150, 0.35 * seg(t, m[2] + 0.3, m[2] + 1.8), t1, 260, "#ff9a3d", 0.9))
    t2 = seg(t, m[3], m[3] + 0.5) * (1 - seg(t, m[4] - 0.3, m[4] + 0.2))
    k2 = seg(t, m[3] + 0.3, m[3] + 2.2)
    tx2 = cx - r - 330
    s.append(termometro(tx2, cy + 60, k2, t2, 380, "#e8382f", 0.9))
    if k2 >= 1 and t2 > 0:
        s.append(destellos(tx2, cy - 280, seg(t, m[3] + 2.2, m[3] + 3.4), 12, 140, "#ff5a5f"))
        s.append(f"<circle cx='{tx2}' cy='{cy - 286}' r='{30 + 10 * math.sin(t * 20):.0f}' fill='#ff5a5f' opacity='{0.6 * t2:.2f}'/>")
    if t2 > 0:
        s.append(f"<path d='M{tx2 + 40} {cy - 120} L{cx - r - 110} {cy - 120}' stroke='#fff' stroke-width='6' stroke-dasharray='16 12' opacity='{0.7 * t2:.2f}'/>"
                 f"<path d='M{tx2 + 40} {cy - 120} l26 -18 l0 36 Z' fill='#fff' opacity='{0.7 * t2:.2f}'/>")
    # hoguera: al alejarse, más calor (frase 4)
    hog = seg(t, m[4] - 0.2, m[4] + 0.5) * (1 - seg(t, m[5] + 0.5, m[5] + 1.2))
    sx, sy = 420, 520
    if hog > 0:
        s.append(f"<g opacity='{hog:.2f}'>{hoguera(780, 820, t, 1.1)}</g>")
        aleja = seg(t, m[4] + 0.2, m[4] + 2.0)
        sx, sy = lerp(600, 380, aleja), 540 - 20 * aleja
    sud = seg(t, m[3] + 0.5, m[3] + 1.5) + seg(t, m[4] + 1.0, m[4] + 2.0)
    duda = seg(t, m[5], m[5] + 0.6)
    s.append(sombri(sx + 12 * math.sin(t * 0.9), sy + 16 * math.sin(t * 1.3), 0.82, t, ang=-4, fuego=0.6,
                    sombrilla=1 - 0.3 * ecl, gafas=1 - ecl, sudor=min(1, sud) * (1 - duda), susto=seg(t, m[4] + 1.0, m[4] + 1.4) * (1 - duda), mira=0.7))
    if duda > 0:
        for i in range(3):
            s.append(interrog(sx - 60 + i * 90, sy - 170 - 18 * math.sin(t * 3 + i), 1.0 + 0.2 * (i % 2), duda))
    return "".join(s)


# ================= capítulo 4: la gran tormenta solar =================
def telescopio(x, y, s=1.0):
    return (f"<g transform='translate({x:.0f},{y:.0f}) scale({s:.2f})'>"
            f"<path d='M0 0 L-60 140 M0 0 L60 140 M0 0 L0 150' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
            f"<g transform='rotate(-28)'><rect x='-110' y='-30' width='250' height='54' rx='14' fill='#c9932e' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='130' y='-38' width='36' height='70' rx='10' fill='#e0b04a' stroke='{INK}' stroke-width='7'/>"
            f"<rect x='-140' y='-20' width='34' height='34' rx='8' fill='#8a6020' stroke='{INK}' stroke-width='6'/></g></g>")


def minero(x, y, t, alza=0.0):
    sart = 6 * math.sin(t * 3)
    return (f"<g transform='translate({x:.0f},{y:.0f})'>"
            f"<path d='M-22 60 L-28 130 M22 60 L26 130' stroke='#3d4a6b' stroke-width='22' stroke-linecap='round'/>"
            f"<path d='M-28 132 l-22 0 M26 132 l22 0' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>"
            f"<path d='M-40 -30 Q-46 30 -36 70 L38 70 Q46 30 40 -30 Q0 -46 -40 -30 Z' fill='#c0392b' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<path d='M-20 -36 L-20 66 M20 -36 L20 66' stroke='#6b4b2a' stroke-width='8'/>"
            f"<path d='M36 -10 Q80 {-4 - alza * 20:.0f} 104 {6 + sart - alza * 20:.0f}' fill='none' stroke='{INK}' stroke-width='22' stroke-linecap='round'/>"
            f"<path d='M36 -10 Q80 {-4 - alza * 20:.0f} 104 {6 + sart - alza * 20:.0f}' fill='none' stroke='#c0392b' stroke-width='12' stroke-linecap='round'/>"
            f"<g transform='translate(104,{6 + sart - alza * 20:.0f})'><line x1='0' y1='0' x2='40' y2='0' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
            f"<ellipse cx='88' cy='2' rx='52' ry='14' fill='#3a3a44' stroke='{INK}' stroke-width='6'/>"
            f"<ellipse cx='72' cy='-6' rx='16' ry='8' fill='#fff'/><circle cx='72' cy='-7' r='6' fill='#ffc21a'/>"
            f"<ellipse cx='104' cy='-6' rx='16' ry='8' fill='#fff'/><circle cx='104' cy='-7' r='6' fill='#ffc21a'/></g>"
            f"<circle cx='0' cy='-70' r='36' fill='#f1c27d' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-30 -60 Q-30 -20 0 -18 Q30 -20 30 -60 Q16 -48 0 -50 Q-16 -48 -30 -60 Z' fill='#8b5a2b' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='-12' cy='-76' r='5' fill='{INK}'/><circle cx='14' cy='-76' r='5' fill='{INK}'/>"
            f"<path d='M-60 -96 L60 -96 Q46 -100 36 -104 Q30 -140 0 -140 Q-30 -140 -36 -104 Q-46 -100 -60 -96 Z' fill='#a0703a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/></g>")


def esc_tormenta(t, dur, m):
    corte = m[3] - 0.4
    if t < corte:
        s = [espacio(t, "#120a2a", "#341650", idg="e4")]
        cx, cy, r = 1560, 560, 300
        s.append(sol("s4", cx, cy, r, t, corona=0.6))
        # fogonazos (frase 0 y frase 1)
        for f0 in (0.9, m[1] + 1.4):
            k = seg(t, f0, f0 + 0.25) * (1 - seg(t, f0 + 0.35, f0 + 1.6))
            if k > 0:
                s.append(f"<circle cx='{cx - 160}' cy='{cy - 60}' r='{60 + 160 * k:.0f}' fill='#ffffff' opacity='{0.9 * k:.2f}'/>")
                s.append(destellos(cx - 160, cy - 60, seg(t, f0, f0 + 1.4), 12, 260, "#ffffff"))
        # nube de partículas que viaja hacia la Tierra
        nube = seg(t, 1.2, m[2] + 1.6)
        ex, ey = 260, 600
        s.append(tierra("t4", ex, ey, 110, t, sombra=0.3))
        if nube > 0:
            nx = lerp(cx - 300, ex + 120, nube)
            rr = lerp(80, 300, nube)
            s.append(f"<ellipse cx='{nx:.0f}' cy='{cy + 20:.0f}' rx='{rr * 0.55:.0f}' ry='{rr:.0f}' fill='#ff7ab8' opacity='{0.28 * (1 - 0.5 * seg(t, m[2] + 1.2, corte)):.2f}' stroke='#ff4f8b' stroke-width='8'/>")
            for u, v, sp in PART[:36]:
                px = nx + 60 * (u - 0.5) - ((t * 260 * sp) % 120)
                py = cy + 20 + v * rr * 0.9
                s.append(f"<circle cx='{px:.0f}' cy='{py:.0f}' r='6' fill='#ffd6ea'/>")
        # escudo magnético y auroras en la Tierra
        llega = seg(t, m[2] + 1.0, m[2] + 2.0)
        if llega > 0:
            for k in range(3):
                s.append(f"<ellipse cx='{ex + 20}' cy='{ey}' rx='{170 + k * 50}' ry='{140 + k * 34}' fill='none' stroke='#7affc8' stroke-width='6' opacity='{0.6 * llega * (1 - k * 0.25):.2f}'/>")
            s.append(f"<ellipse cx='{ex}' cy='{ey - 104}' rx='54' ry='14' fill='none' stroke='#5affb4' stroke-width='10' opacity='{llega:.2f}'/>"
                     f"<ellipse cx='{ex}' cy='{ey + 104}' rx='54' ry='14' fill='none' stroke='#5affb4' stroke-width='10' opacity='{llega:.2f}'/>")
        s.append(f"<g opacity='{seg(t, m[1] - 0.3, m[1] + 0.5):.2f}'>{telescopio(760, 790, 0.9)}</g>")
        s.append(sombri(820 + 20 * math.sin(t * 0.8), 360 + 14 * math.sin(t * 1.4), 0.75, t, ang=-4, fuego=0.6, sombrilla=1, mira=0.8,
                        susto=seg(t, 0.9, 1.2) * (1 - seg(t, 2.6, 3.0)), sudor=0.4))
        s.append(flash(seg(t, corte - 0.35, corte)))
        return "".join(s)
    # noche en las Montañas Rocosas, con auroras
    s = ["<defs><linearGradient id='n4' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#050a24'/><stop offset='1' stop-color='#123064'/></linearGradient></defs>",
         f"<rect width='{W}' height='{H}' fill='url(#n4)'/>"]
    for x, y, rr, f in ESTRELLAS[:70]:
        s.append(f"<circle cx='{x:.0f}' cy='{y * 0.6:.0f}' r='{rr * 0.8:.1f}' fill='#fff' opacity='{0.4 + 0.4 * math.sin(t * 2 + f * 3):.2f}'/>")
    au = seg(t, m[4] - 0.4, m[4] + 1.2)
    au = max(au, 0.35)
    for i in range(84):   # cortinas de aurora: rayos verticales que ondulan
        x = i * 23 + 10
        y1 = 210 + 70 * math.sin(x * 0.006 + t * 0.9) + 25 * math.sin(x * 0.017 - t * 1.4)
        L = 200 + 60 * math.sin(x * 0.011 + t * 1.1)
        op = au * (0.25 + 0.2 * math.sin(x * 0.05 + t * 3))
        s.append(f"<line x1='{x}' y1='{y1:.0f}' x2='{x}' y2='{y1 + L:.0f}' stroke='#5affb4' stroke-width='20' stroke-linecap='round' opacity='{op:.2f}'/>"
                 f"<line x1='{x}' y1='{y1 - 70:.0f}' x2='{x}' y2='{y1 + 10:.0f}' stroke='#ff5aa8' stroke-width='16' stroke-linecap='round' opacity='{0.7 * op:.2f}'/>")
    # luz de aurora en el suelo
    s.append(f"<path d='M0 700 L240 470 L380 590 L560 420 L760 620 L960 450 L1180 640 L1380 470 L1600 610 L1760 500 L1920 600 L1920 1080 L0 1080 Z' fill='#2c3f6e' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M240 470 L290 515 L250 530 L200 508 Z M560 420 L620 478 L560 492 L510 466 Z M960 450 L1020 505 L960 520 L906 498 Z M1380 470 L1430 512 L1380 528 L1335 507 Z' fill='#eaf6ff'/>"
             f"<path d='M0 820 Q480 780 960 810 T1920 800 L1920 1080 L0 1080 Z' fill='#1d6b4f' stroke='{INK}' stroke-width='{LW}'/>"
             f"<rect width='{W}' height='{H}' fill='#5affb4' opacity='{0.06 * au:.2f}'/>")
    # postes de telégrafo con chispas (frase 3)
    s.append(f"<path d='M-20 640 Q200 680 420 640 Q640 680 860 640' fill='none' stroke='{INK}' stroke-width='5'/>")
    for px in (200, 640):
        s.append(f"<rect x='{px - 10}' y='620' width='20' height='240' fill='#7a5230' stroke='{INK}' stroke-width='6'/>"
                 f"<rect x='{px - 60}' y='620' width='120' height='18' rx='4' fill='#7a5230' stroke='{INK}' stroke-width='6'/>"
                 f"<circle cx='{px - 44}' cy='614' r='9' fill='#7fd3ff' stroke='{INK}' stroke-width='4'/><circle cx='{px + 44}' cy='614' r='9' fill='#7fd3ff' stroke='{INK}' stroke-width='4'/>")
    ch = seg(t, m[3], m[3] + 0.3) * (1 - seg(t, m[4] + 0.5, m[4] + 1.2))
    if ch > 0:
        for i, (px, py) in enumerate(((156, 614), (684, 614), (420, 645))):
            for j in range(3):   # rayitos eléctricos alrededor del aislador
                a = t * 5 + i * 2 + j * 2.1
                if (t * 7 + j * 0.3 + i * 0.5) % 1 < 0.7:
                    bx, by = px + 18 * math.cos(a), py + 18 * math.sin(a)
                    ux, uy = math.cos(a), math.sin(a)
                    vx, vy = -uy, ux
                    pts = [(bx, by), (bx + 18 * ux + 9 * vx, by + 18 * uy + 9 * vy), (bx + 26 * ux - 9 * vx, by + 26 * uy - 9 * vy), (bx + 46 * ux + 4 * vx, by + 46 * uy + 4 * vy)]
                    d = "M" + " L".join(f"{qx:.0f} {qy:.0f}" for qx, qy in pts)
                    s.append(f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='11' stroke-linecap='round' stroke-linejoin='round' opacity='{ch:.2f}'/>"
                             f"<path d='{d}' fill='none' stroke='#ffe94d' stroke-width='6' stroke-linecap='round' stroke-linejoin='round' opacity='{ch:.2f}'/>")
            s.append(f"<circle cx='{px}' cy='{py}' r='{26 + 8 * math.sin(t * 30 + i):.0f}' fill='#fff6a8' opacity='{0.6 * ch:.2f}'/>")
    # cabaña, hoguera y minero que hace el desayuno (frase 5)
    s.append(f"<path d='M1430 860 L1430 720 L1540 650 L1650 720 L1650 860 Z' fill='#8b5a2b' stroke='{INK}' stroke-width='{LW}' stroke-linejoin='round'/>"
             f"<path d='M1410 728 L1540 640 L1670 728' fill='none' stroke='#5a3a1a' stroke-width='22' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<rect x='1470' y='740' width='60' height='50' fill='#ffd66b' stroke='{INK}' stroke-width='6'/><rect x='1570' y='770' width='52' height='90' fill='#5a3a1a' stroke='{INK}' stroke-width='6'/>")
    des = seg(t, m[5] - 0.3, m[5] + 0.6)
    if des > 0:
        s.append(f"<g opacity='{des:.2f}'>{hoguera(1320, 880, t, 0.8)}{minero(1150, 730, t, 0)}</g>")
        for i in range(3):   # olor/humo de la sartén
            k = ((t * 0.6 + i / 3) % 1)
            s.append(f"<path d='M{1340 + 12 * i} {720 - k * 120:.0f} q14 -16 0 -32 q-14 -16 0 -32' fill='none' stroke='#fff' stroke-width='6' stroke-linecap='round' opacity='{0.6 * des * (1 - k):.2f}'/>")
    cli = seg(t, m[6], m[6] + 0.6)
    s.append(sombri(lerp(980, 900, cli) + 20 * math.sin(t * 0.8), 470 + 16 * math.sin(t * 1.3), 0.75, t, ang=-5, fuego=0.6, mira=-0.2 if t < m[6] else 0.8,
                    susto=ch, guino=(m[5] + 2.0 < t < m[5] + 2.4)))
    s.append(flash(1 - seg(t, corte, corte + 0.5)))
    return "".join(s)


# ================= capítulo 5: la nave más rápida =================
def sonda(x, y, s, t, calor=0.0, ang=0.0):
    """Sonda solar genérica: escudo térmico redondo delante (derecha), cuerpo hexagonal y paneles."""
    esc = mix("#e8e4dc", "#ff7a1a", calor)
    return (f"<g transform='translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-40 -14 L-170 -60 L-176 -30 L-40 6 Z M-40 14 L-170 60 L-176 30 L-40 -6 Z' fill='#2c4a8a' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
            f"<path d='M-150 -52 L-148 -26 M-110 -38 L-108 -14 M-150 52 L-148 26 M-110 38 L-108 14' stroke='#7fb2ff' stroke-width='4'/>"
            f"<path d='M-70 -50 L10 -50 L36 0 L10 50 L-70 50 L-96 0 Z' fill='#c9ced6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
            f"<rect x='-60' y='-22' width='50' height='44' rx='6' fill='#ffc94a' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M-96 0 L-130 0' stroke='{INK}' stroke-width='6'/><circle cx='-136' cy='0' r='10' fill='#fff' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M36 -20 L64 -20 M36 20 L64 20' stroke='{INK}' stroke-width='7'/>"
            f"<ellipse cx='80' cy='0' rx='{30 + 0 * calor}' ry='130' fill='{esc}' stroke='{INK}' stroke-width='{LW}'/>"
            f"<ellipse cx='98' cy='0' rx='14' ry='108' fill='{mix('#ffffff', '#ffd23f', calor)}' opacity='0.8'/>"
            f"<ellipse cx='90' cy='0' rx='{60 * calor:.0f}' ry='{150 * calor:.0f}' fill='#ff9a3d' opacity='{0.25 * calor:.2f}'/></g>")


def cronometro(cx, cy, t, k, vel=720):
    if k <= 0:
        return ""
    ang = (t * vel) % 360
    s = 0.6 + 0.4 * ease(min(1, k * 2))
    return (f"<g transform='translate({cx},{cy}) scale({s:.2f})' opacity='{min(1, k * 3):.2f}'>"
            f"<rect x='-18' y='-138' width='36' height='30' rx='8' fill='#ffd23f' stroke='{INK}' stroke-width='7'/>"
            f"<circle r='112' fill='#fff8e6' stroke='{INK}' stroke-width='{LW}'/>"
            f"<circle r='92' fill='none' stroke='#ffd23f' stroke-width='10'/>"
            + "".join(f"<line x1='0' y1='-80' x2='0' y2='-66' stroke='{INK}' stroke-width='6' transform='rotate({a})'/>" for a in range(0, 360, 30))
            + f"<path d='M0 0 L0 -88 A88 88 0 0 1 0 88 Z' fill='#ff9a3d' opacity='0.35'/>"
            + f"<line x1='0' y1='0' x2='0' y2='-72' stroke='#e8382f' stroke-width='9' stroke-linecap='round' transform='rotate({ang:.0f})'/>"
            f"<circle r='12' fill='{INK}'/></g>")


def campo(t, k):
    """Campo de fútbol visto desde arriba: la Tierra en una portería, el Sol en la otra y la sonda casi pegada al Sol."""
    if k <= 0.01:
        return ""
    s = [f"<g opacity='{k:.2f}'>",
         f"<rect x='110' y='330' width='1700' height='500' rx='30' fill='#3fae4f' stroke='{INK}' stroke-width='{LW}'/>"]
    for i in range(10):
        s.append(f"<rect x='{160 + i * 160}' y='350' width='80' height='460' fill='#4bbf5c'/>")
    s.append(f"<rect x='160' y='360' width='1600' height='440' fill='none' stroke='#fff' stroke-width='7'/>"
             f"<line x1='960' y1='360' x2='960' y2='800' stroke='#fff' stroke-width='7'/><circle cx='960' cy='580' r='70' fill='none' stroke='#fff' stroke-width='7'/>"
             f"<rect x='160' y='480' width='100' height='200' fill='none' stroke='#fff' stroke-width='7'/><rect x='1660' y='480' width='100' height='200' fill='none' stroke='#fff' stroke-width='7'/>")
    s.append(tierra("tc", 160, 580, 40, t, sombra=0.15))
    s.append(sol("sc", 1760, 580, 52, t, protub=False, gran=False))
    k2 = seg(t, 0, 1)
    px = 1700 + 4 * math.sin(t * 6)
    s.append(f"<circle cx='{px:.0f}' cy='580' r='{22 + 4 * math.sin(t * 8):.0f}' fill='#fff' opacity='0.5'/>"
             f"<circle cx='{px:.0f}' cy='580' r='11' fill='#fff' stroke='{INK}' stroke-width='5'/>"
             f"<path d='M{px:.0f} 640 L1760 640' stroke='#ffd23f' stroke-width='8' stroke-linecap='round'/>"
             f"<path d='M{px:.0f} 625 L{px:.0f} 655 M1760 625 L1760 655' stroke='#ffd23f' stroke-width='8' stroke-linecap='round'/>")
    s.append("</g>")
    return "".join(s)


def esc_parker(t, dur, m):
    vel = seg(t, m[4], m[4] + 0.6)
    s = [espacio(t, "#1d0a1e", "#4a1a20", vel=0.4 + 1.6 * vel, idg="e5")]
    s.append(sol("s5", 1800, 560, 620, t, corona=0.8))
    # la sonda llega como un rayo (frase 0), se calienta (frase 3) y acelera (frases 4-5)
    llega = seg(t, 0.3, 1.8)
    calor = seg(t, m[3], m[3] + 1.5)
    sale = seg(t, m[5] + 1.2, m[5] + 2.2)
    px = lerp(-300, 900, llega) + 8 * math.sin(t * 9) * vel + lerp(0, 1400, sale ** 2)
    py = 560 + 18 * math.sin(t * 1.3)
    if llega < 1:
        s.append(f"<line x1='{px - 600:.0f}' y1='{py:.0f}' x2='{px - 150:.0f}' y2='{py:.0f}' stroke='#fff6d0' stroke-width='16' stroke-linecap='round' opacity='{0.7 * (1 - llega):.2f}'/>")
    if vel > 0:
        for i in range(6):
            yy = py - 120 + i * 48
            L = 300 + 120 * math.sin(t * 7 + i)
            s.append(f"<line x1='{px - 200 - L:.0f}' y1='{yy:.0f}' x2='{px - 200:.0f}' y2='{yy:.0f}' stroke='#fff' stroke-width='8' stroke-linecap='round' opacity='{0.6 * vel:.2f}'/>")
    s.append(sonda(px, py, 1.3, t, calor))
    s.append(destellos(px + 100, py, seg(t, m[4] + 0.2, m[4] + 1.6), 14, 300))
    # Sombri: se esconde detrás del escudo (frase 3) y luego se marea al intentar seguirla
    esc = seg(t, m[3] - 0.2, m[3] + 1.0) * (1 - seg(t, m[4], m[4] + 0.6))
    mareo = seg(t, m[4] + 0.6, m[4] + 0.7)
    sx = lerp(380, px - 280, esc) - 40 * mareo
    sy = lerp(330, py - 10, esc) + 18 * math.sin(t * 1.5)
    cam = seg(t, m[2] - 0.2, m[2] + 0.6) * (1 - seg(t, m[3] - 0.5, m[3]))
    s.append(f"<g opacity='{1 - cam:.2f}'>")
    s.append(sombri(sx + 12 * math.sin(t), sy, 0.68, t, ang=-4 + (360 * ((t * 0.8) % 1) * mareo if t < m[5] + 0.8 else 0), fuego=0.6 + vel,
                    sombrilla=1 - esc, gafas=1, sudor=0.5 * (1 - esc), mareo=mareo if t < m[5] + 1.5 else 0, mira=0.8,
                    susto=seg(t, 0.4, 0.8) * (1 - seg(t, m[1], m[1] + 0.5))))
    s.append("</g>")
    # campo de fútbol (frase 2)
    cam = seg(t, m[2] - 0.2, m[2] + 0.6) * (1 - seg(t, m[3] - 0.5, m[3]))
    if cam > 0:
        s.append(f"<rect width='{W}' height='{H}' fill='#0a0a1e' opacity='{0.6 * cam:.2f}'/>")
        s.append(campo(t - m[2], cam))
    s.append(cronometro(520, 760, t - m[5], seg(t, m[5] + 0.2, m[5] + 0.8) * (1 - seg(t, dur - 0.8, dur - 0.3)), 360))
    return "".join(s)


# ================= despedida =================
def cursor(x, y, s=1.0):
    return (f"<path transform='translate({x:.0f},{y:.0f}) scale({s:.2f})' d='M0 0 L0 80 L20 62 L34 94 L48 88 L34 56 L60 56 Z' "
            f"fill='#fff' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>")


def campana_grande(cx, cy, s, ang):
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({ang:.1f}) scale({s:.3f})'>"
            f"<path d='M-20 14 Q-20 -18 0 -20 Q20 -18 20 14 L26 20 L-26 20 Z' fill='#e62117' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<circle cx='0' cy='26' r='6' fill='#e62117' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='0' cy='-23' r='4' fill='#e62117' stroke='{INK}' stroke-width='3'/></g>")


def esc_final(t, dur, m):
    s = [espacio(t, "#0b0a2e", "#2a1559", idg="ef")]
    s.append(sol("sf", 760, 200, 95, t, protub=False))
    sube = seg(t, 0, 3.0)
    ty = lerp(1500, 1430, sube)
    s.append(tierra("tf", 960, ty, 760, t, 0.03, 0.12))
    llega = seg(t, 0, 2.4)
    lx = lerp(-300, 470, llega) + lerp(0, -40, seg(t, m[1] - 0.5, m[1] + 1.0)); ly = 520 + 20 * math.sin(t * 2)
    s.append(destellos(lx, ly, seg(t, 1.8, 3.2), 12, 240))
    s.append(sombri(lx, ly, 0.85, t, ang=4 * math.sin(t * 1.6), fuego=0.7, guino=(m[3] + 0.4 < t < m[3] + 0.8), mira=0.5,
                    sombrilla=1 - seg(t, m[0] + 1.6, m[0] + 2.8), gafas=1 - seg(t, m[0] + 2.6, m[0] + 3.4)))
    ap = seg(t, m[1] - 0.2, m[1] + 0.6)
    pulsa = m[1] + 2.4
    hecho = t > pulsa
    camp = seg(t, m[1] + 3.6, m[1] + 4.1)
    by = 470
    if ap > 0:
        late = 1 + 0.05 * math.sin(t * 6) if not hecho else 1 + 0.12 * math.exp(-(t - pulsa) * 5) * math.sin((t - pulsa) * 30)
        esc_ = (0.5 + 0.5 * ease(ap)) * late
        col = "#e62117" if not hecho else "#8a8f96"
        txt = "SUSCRÍBETE" if not hecho else "SUSCRITO"
        s.append(f"<g transform='translate(1180,{by}) scale({esc_:.3f})' opacity='{min(1, ap * 2):.2f}'>"
                 f"<rect x='-330' y='-80' width='560' height='160' rx='80' fill='{col}' stroke='{INK}' stroke-width='10'/>"
                 f"<text x='-50' y='28' text-anchor='middle' font-family=\"Noto Sans CJK SC Black\" font-weight='900' font-size='74' fill='#fff'>{txt}</text></g>")
        ang = 25 * math.sin((t - m[1] - 3.6) * 16) * math.exp(-max(0, t - m[1] - 3.6) * 1.2) if camp > 0 else 0
        s.append(f"<g opacity='{min(1, ap * 2):.2f}'>"
                 f"<circle cx='1545' cy='{by}' r='{90 * (0.6 + 0.4 * ease(ap)):.0f}' fill='{'#ffd23f' if camp > 0 else '#fff'}' stroke='{INK}' stroke-width='9'/>"
                 + campana_grande(1545, by, 2.4 * (0.6 + 0.4 * ease(ap)), ang) + "</g>")
        if camp > 0:
            s.append(destellos(1545, by, seg(t, m[1] + 3.6, m[1] + 5.2), 12, 190))
        if t < m[1] + 5.0:
            cx = lerp(1900, 1160, seg(t, m[1] + 0.4, pulsa - 0.2)); cy = lerp(1000, by + 15, seg(t, m[1] + 0.4, pulsa - 0.2))
            cx = lerp(cx, 1560, seg(t, pulsa + 0.6, m[1] + 3.5)); cy = lerp(cy, by + 20, seg(t, pulsa + 0.6, m[1] + 3.5))
            clic = 0.85 if (abs(t - pulsa) < 0.12 or abs(t - (m[1] + 3.6)) < 0.12) else 1.0
            s.append(cursor(cx, cy, 1.3 * clic))
    s.append(destellos(1180, by, seg(t, pulsa, pulsa + 1.4), 14, 330, "#ffffff"))
    if hecho:   # confeti
        for a, v, c in CONFETI:
            k = clamp((t - pulsa) / 2.5)
            if 0 < k < 1:
                x = 1180 + math.cos(a) * 520 * v * k
                y = by + math.sin(a) * 300 * v * k + 400 * k * k
                s.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='18' height='10' fill='{c}' transform='rotate({a * 90 + t * 300:.0f},{x:.0f},{y:.0f})' opacity='{1 - k:.2f}'/>")
    return "".join(s)


CAPITULOS = [
    {"titulo": "¿Más calor lejos del Sol?", "escena": esc_intro, "susc": 3,
     "frases": ["¿Y si te digo que, cuanto más te alejas del Sol… más calor hace?",
                "Hoy viajamos al Sol… y al final verás la nave más rápida de la historia.",
                "Nos lleva Sombri, una navecita con sombrilla.",
                "¡Suscríbete y despegamos!"]},
    {"titulo": "1. Las pecas gigantes del Sol", "escena": esc_manchas, "tarjeta": "CAPÍTULO 1 · PECAS GIGANTES",
     "frases": ["Nos acercamos al Sol con gafas especiales y vemos algo raro: manchas oscuras.",
                "Son las manchas solares, y algunos grupos son varias veces más grandes que la Tierra.",
                "Parecen negras, pero son zonas más frías, donde el magnetismo frena el calor.",
                "¿Frías? ¡Están a unos cuatro mil grados!",
                "Pero una mancha sola, en el cielo de noche, ¡brillaría como la Luna llena!"],
     "grandes": {3: "4.000 °C"}},
    {"titulo": "2. El Sol que adelgaza", "escena": esc_fusion, "tarjeta": "CAPÍTULO 2 · EL SOL ADELGAZA",
     "frases": ["El calor aprieta. ¡Sombrilla abierta!",
                "En el corazón del Sol, los átomos chocan y se unen, y así nace su luz.",
                "Pero esa luz sale del propio Sol: cada segundo, convierte cuatro millones de toneladas de su materia en luz y calor.",
                "¡El Sol adelgaza sin parar!",
                "Tranquilo: tiene combustible para miles de millones de años más."],
     "grandes": {2: "4.000.000 t"}},
    {"titulo": "3. El misterio de la corona", "escena": esc_corona, "tarjeta": "CAPÍTULO 3 · EL MISTERIO DE LA CORONA",
     "frases": ["Nos alejamos hasta la capa de gas que rodea al Sol: la corona.",
                "Solo la vemos en un eclipse total, como un halo blanco.",
                "La superficie del Sol está a unos cinco mil quinientos grados.",
                "Pero la corona, más lejos, supera el millón de grados: ¡casi doscientas veces más!",
                "Es como alejarte de una hoguera… y quemarte más.",
                "Los científicos aún investigan por qué. ¡Es uno de los grandes misterios del Sol!"],
     "grandes": {2: "5.500 °C", 3: "1 MILLÓN °C"}},
    {"titulo": "4. La gran tormenta solar de 1859", "escena": esc_tormenta, "tarjeta": "CAPÍTULO 4 · LA GRAN TORMENTA SOLAR",
     "frases": ["De repente, ¡un fogonazo! El Sol lanza una explosión enorme.",
                "Algo así vio el astrónomo Richard Carrington en mil ochocientos cincuenta y nueve.",
                "Horas después, la tormenta solar llegó a la Tierra.",
                "Los telégrafos se volvieron locos y nadie podía enviar mensajes.",
                "Hubo auroras de colores hasta en Panamá, muy cerca del ecuador.",
                "Y en las Montañas Rocosas, unos mineros se levantaron a la una de la madrugada a hacer el desayuno: ¡creían que ya era de día!",
                "Pero lo que nos espera al final es aún más increíble…"],
     "grandes": {1: "1859", 5: "¡LA 1:00!"}},
    {"titulo": "5. La nave más rápida de la historia", "escena": esc_parker, "tarjeta": "CAPÍTULO 5 · LA NAVE MÁS RÁPIDA",
     "frases": ["¡Mira! Algo pasa como un rayo: es una sonda de verdad, la Parker, de la NASA.",
                "En Nochebuena de dos mil veinticuatro pasó a solo seis millones de kilómetros de la superficie del Sol, más cerca que ninguna nave.",
                "Si el Sol y la Tierra estuvieran en las porterías de un campo de fútbol, la sonda estaría a solo unos cuatro metros del Sol.",
                "Su escudo aguanta casi mil grados y protege todo lo que lleva detrás.",
                "Y volaba a seiscientos noventa y dos mil kilómetros por hora.",
                "¡Iría de Madrid a Nueva York en unos treinta segundos! Es lo más rápido que ha construido nunca el ser humano."],
     "grandes": {4: "692.000 km/h", 5: "30 SEGUNDOS"}, "extra": 0.8},
    {"titulo": "Suscríbete para más viajes", "escena": esc_final,
     "frases": ["Y aquí termina nuestro viaje al Sol. ¡Sombri cierra su sombrilla y vuelve a casa!",
                "Si te ha gustado, ayúdanos: suscríbete al canal y activa la campanita.",
                "Así no te perderás ningún viaje: cada día, una historia nueva llena de curiosidades.",
                "¡Nos vemos en el próximo viaje!"],
     "extra": 1.5},
]
