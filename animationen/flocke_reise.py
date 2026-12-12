"""Eine einzelne Schneeflocke löst sich aus der Wolke und tanzt durch das Dorf, wird vom warmen Rauch des Schornsteins noch einmal hochgetragen. Am Ende landet sie genau auf der Nase eines Kindes."""
import math

from basis import WEISS
from szene import L, P, eff, fig, szene

NAME = "flocke_reise"
TITEL = "Die Reise einer Schneeflocke"
MODELL = "Opus 5.5"

LANDUNG = 190


def weg(f):
    p = min(1.0, f / LANDUNG)
    x = 4 + 48 * p + 3 * math.sin(f / 11)
    y = 1 + 8 * p + 1.5 * math.sin(f / 7)
    if 70 <= f < 110:                                   # der warme Rauch trägt sie hoch
        y -= 5 * math.sin((f - 70) / 40 * math.pi)
    if f >= LANDUNG:
        x, y = 53, 6
    return round(x), round(y)


def extra(bild, f, leer):
    if f < 14:
        return
    x, y = weg(f)
    if f < LANDUNG + 50:
        bild.setze(x, y, WEISS)
        if (f // 6) % 2 or f >= LANDUNG:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(x + dx, y + dy, (200, 220, 255))
    if f < 30:                                          # die Wolke
        bild.rechteck(0, 0, 10, 2, (90, 90, 110))


bilder = szene("dorf", [
    fig("kind_rot", P(0, 54, **L), P(LANDUNG - 20, 54, **L), P(LANDUNG, 54, bewegung="wackeln", **L), P(LANDUNG + 20, 54, **L), P(LANDUNG + 24, 54, haltung="jubelt"), P(244, 54, haltung="jubelt"))],
    [eff("rauch", 60, 60, 32, 4), eff("ausruf", LANDUNG + 2, 14, 54, 0), eff("herz", LANDUNG + 30, 30, 54, 0)],
    ende=244, extra=extra)
