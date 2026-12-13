"""Das Kind probiert im Garten die neuen Ski aus: Es stößt sich ab, kommt einen Meter weit und rutscht rückwärts wieder zurück. Beim dritten Versuch hilft der Hund und zieht es quer durch den Garten."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "neue_ski"
TITEL = "Die neuen Ski"
MODELL = "Opus 5.5"

ZUG = 150
KIND = [(ZUG, 12, 0), (230, 58, 0)]
HUND = [(ZUG - 20, 40, 0), (ZUG, 23, 0), (230, 69, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        for x in range(30, 64, 4):                      # Gartenzaun
            b.rechteck(x, 8, 1, 5, (150, 110, 70))
        b.rechteck(30, 9, 34, 1, (150, 110, 70))


def extra(bild, f, leer):
    if ZUG <= f < 230:                                  # Leine
        kx, _ = pfad(f, KIND)
        hx, _ = pfad(f, HUND)
        bild.linie(round(kx) + 1, 9, round(hx) - 5, 10, (220, 30, 30))


S = dict(haltung="tief", **R)
bilder = szene("kammer", [
    fig("skifahrer", P(0, 8, **R), P(20, 8, **S), P(30, 19, **R), P(45, 19, **R), P(55, 9, bewegung="wackeln", **R), P(65, 9, **R),
        P(80, 9, **S), P(90, 21, **R), P(100, 21, **R), P(110, 9, bewegung="wackeln", **R), P(120, 9, **R), P(ZUG, 12, **R), P(230, 58, **S), P(240, 58, **R)),
    fig("hund", P(0, 44, haltung="sitzt", **L), P(ZUG - 25, 44, haltung="sitzt", **L), P(ZUG - 20, 40, **L), P(ZUG, 23, **R), P(230, 69, **R))],
    [eff("frage", 66, 20, 9, 0), eff("frage", 121, 20, 9, 0), eff("ausruf", ZUG - 25, 15, 44, 2), eff("herz", 205, 30, 46, 0)],
    ende=240, hinten=hinten, extra=extra)
