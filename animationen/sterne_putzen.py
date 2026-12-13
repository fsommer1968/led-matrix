"""Ein Engel fliegt nachts von Stern zu Stern und poliert jeden einzelnen blank. Der letzte Stern funkelt danach heller als alle anderen am Himmel."""
from szene import P, R, L, eff, fig, sternchen, szene
from _winterbild import winterhimmel

NAME = "sterne_putzen"
TITEL = "Der Engel putzt die Sterne"
MODELL = "Opus 5.5"

STERNE = [(8, 3, 30), (22, 7, 75), (38, 2, 120), (54, 5, 165)]
MATT, BLANK = (150, 140, 90), (255, 230, 120)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=14)


def extra(bild, f, leer):
    for i, (x, y, t) in enumerate(STERNE):
        fertig = f >= t + 25
        letzter = i == len(STERNE) - 1
        if fertig and letzter:
            sternchen(bild, x, y, gross=f % 10 < 6, farbe=(255, 255, 220))
            if f % 6 < 3:
                for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3)):
                    bild.setze(x + dx, y + dy, (255, 240, 160))
        else:
            sternchen(bild, x, y, gross=False, farbe=BLANK if fertig else MATT)
        if t <= f < t + 25 and f % 4 < 2:               # Polieren
            bild.setze(x + 1 + (f // 2) % 2, y + 1, (255, 255, 255))


bahn = [P(0, -6, y=12, **R)]
for x, y, t in STERNE:
    bahn += [P(t - 5, x - 5, y=y + 5, bewegung="schweben", **R), P(t + 25, x - 5, y=y + 5, bewegung="wackeln", **R)]
bilder = szene("kammer", [fig("engel", *bahn, P(220, 44, y=14, **L), P(240, 44, y=14, haltung="singt", **L))],
               [eff("herz", 200, 30, 44, 4)], ende=240, hinten=hinten, extra=extra)
