"""Opa spaltet am Hackklotz Holz für den Ofen, und die Scheite fliegen zur Seite. Der Hund hält das für ein Spiel und bringt jedes einzelne Scheit brav zurück."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "holzhacken"
TITEL = "Holz hacken"
MODELL = "Opus 5.5"

HIEBE = (30, 95, 160)
HOLZ, HELL, STIEL, AXT = (120, 75, 35), (210, 170, 110), (150, 100, 50), (170, 170, 185)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(22, 10, 5, 3, HOLZ)                  # Hackklotz


def extra(bild, f, leer):
    for t in HIEBE:
        u = f - t
        oben = -15 < u < 0
        if -15 < u < 3:
            if oben:
                bild.linie(19, 3, 22, 4, STIEL)
                bild.rechteck(22, 2, 2, 2, AXT)
            else:
                bild.linie(19, 6, 23, 8, STIEL)
                bild.rechteck(23, 8, 2, 2, AXT)
        if 0 <= u < 14:                                 # Scheit fliegt
            bild.rechteck(26 + u * 2, 9 - u // 3 + (u // 7) * 3, 2, 1, HELL)
        if 14 <= u < 30:
            bild.rechteck(54, 12, 2, 1, HELL)
        if 30 <= u < 55:                                # Hund trägt es zurück
            x = round(54 - (u - 30) * 1.0)
            bild.rechteck(x - 7, 10, 2, 1, HELL)
        if u >= 55 and u < 65:
            bild.rechteck(28, 12, 2, 1, HELL)


def hund():
    b = [P(0, 72, **L), P(25, 38, **L), P(28, 38, haltung="sitzt", **L)]
    for t in HIEBE:
        b += [P(t + 5, 38, haltung="sitzt", **R), P(t + 6, 40, **R), P(t + 28, 52, **R), P(t + 30, 52, **L), P(t + 55, 34, **L), P(t + 58, 38, haltung="sitzt", **L)]
    return b + [P(240, 38, haltung="sitzt", **L)]


bilder = szene("kammer", [fig("opa", P(0, 18, **R), P(240, 18, **R)), fig("hund", *hund())],
               [eff("frage", 120, 25, 18, 0), eff("frage", 225, 15, 18, 0), eff("herz", 90, 20, 38, 2)],
               ende=240, hinten=hinten, extra=extra)
