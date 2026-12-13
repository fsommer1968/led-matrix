"""Der Edelsteinschleifer hält einen rohen Kristall an die surrende Schleifscheibe, und Funken sprühen. Zum Schluss hebt er den fertigen Stein ins Licht, und er funkelt in allen Farben."""
from szene import P, R, eff, fig, szene, sternchen
import math

NAME = "edelsteinschleifer"
TITEL = "Der Edelsteinschleifer"
MODELL = "Opus 5.5"

SCHLEIFEN, FERTIG = 40, 150
FARBEN = ((255, 60, 160), (120, 200, 255), (200, 120, 255), (255, 255, 255))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(26, 12, 14, 2, (120, 70, 30))        # Werkbank
    for dy in range(-4, 5):                             # Schleifscheibe
        w = round(math.sqrt(max(0, 16.5 - dy * dy)))
        bild.rechteck(33 - w, 8 + dy, 2 * w + 1, 1, (120, 120, 135))
    w = f / 3                                           # dreht sich
    for r in range(1, 4):
        bild.setze(33 + round(r * math.cos(w)), 8 + round(r * math.sin(w)), (200, 200, 215))
    bild.setze(33, 8, (60, 60, 70))


def extra(bild, f, leer):
    if f < FERTIG:
        bild.rechteck(27, 7, 2, 2, (200, 140, 220))     # Kristall an der Scheibe
        if SCHLEIFEN <= f:
            for k in range(4):
                if (f + k) % 3:
                    bild.setze(29 + (f * 3 + k * 5) % 6 - 1, 5 + (f + k * 7) % 4, (255, 220, 120))
    else:
        bild.rechteck(22, 3, 2, 2, FARBEN[(f // 6) % 4])
        sternchen(bild, 22, 1, gross=f // 5 % 2 == 0, farbe=FARBEN[(f // 6 + 1) % 4])


bilder = szene("kammer", [
    fig("opa", P(0, -4, **R), P(SCHLEIFEN - 10, 24, **R), P(FERTIG, 24, **R), P(FERTIG + 2, 21, **R), P(240, 21, **R)),
    fig("kind_pink", P(FERTIG + 10, 70, haltung="geht"), P(FERTIG + 40, 48), P(FERTIG + 45, 48, haltung="jubelt"), P(240, 48, haltung="jubelt"))],
    [eff("herz", 215, 25, 48, 2)], ende=240, hinten=hinten, extra=extra)
