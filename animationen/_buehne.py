"""Kleine Bühnenhilfen der dreiundzwanzigsten Welle: Schneeboden, Zimmer, Raketen und weiche Übergänge."""
import math

from basis import WEISS
from szene import blume

NACHT, SCHNEE, SCHATTEN = (6, 10, 46), (225, 232, 250), (120, 136, 192)


def draussen(bild, leer, himmel=NACHT, schnee=SCHNEE, schatten=SCHATTEN, boden=14):
    """Himmel und Schneeboden auf beide Ebenen (leer = Hintergrund für Anfang und Ende)."""
    for b in (bild, leer):
        b.rechteck(0, 0, 64, boden, himmel)
        b.rechteck(0, boden, 64, 1, schnee)
        b.rechteck(0, boden + 1, 64, 15 - boden, schatten)


def weich(f, t0, t1):
    """0 bis 1 zwischen t0 und t1, sanft anlaufend und auslaufend."""
    p = min(1, max(0, (f - t0) / (t1 - t0)))
    return p * p * (3 - 2 * p)


def huepft(f, hoch=2, takt=11):
    """Zeilen über dem Boden beim Hüpfen auf der Stelle."""
    return round(hoch * abs(math.sin(f * math.pi / takt)))


def rakete(bild, f, t, x, y, farbe, r=5, steigt=12):
    """Eine kleine Rakete steigt ab t vom Boden auf und platzt bei t + steigt um (x, y)."""
    u = f - t
    if 0 <= u < steigt:
        h = round(13 - (13 - y) * u / steigt)
        for k, c in enumerate((WEISS, (255, 200, 60), (190, 100, 20))):
            if h + k < 14:
                bild.setze(x, h + k, c)
    blume(bild, f, t + steigt, x, y, farbe, r)


def scheibe(bild, cx, cy, r, farbe):
    """Gefüllter Kreis mit glattem Rand, auch für halbe Halbmesser."""
    for y in range(int(cy - r - 1), int(cy + r + 2)):
        for x in range(int(cx - r - 1), int(cx + r + 2)):
            if math.hypot(x - cx, y - cy) <= r + 0.2:
                bild.setze(x, y, farbe)
