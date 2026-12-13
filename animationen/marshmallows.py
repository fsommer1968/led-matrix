"""Am Lagerfeuer im Schnee halten zwei Kinder ihre Marshmallows über die Flammen. Einer fängt Feuer, wird hastig ausgepustet – und schmeckt angekokelt trotzdem am besten."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "marshmallows"
TITEL = "Marshmallows am Feuer"
MODELL = "Opus 5.5"

BRENNT, AUS, ESSEN = 100, 130, 170
STOCK, WEISS, SCHWARZ = (140, 90, 40), (250, 245, 235), (50, 40, 35)
FEUER = ((255, 80, 0), (255, 160, 0), (255, 230, 80))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.linie(27, 13, 37, 11, (110, 60, 30))          # Holzscheite
        b.linie(27, 11, 37, 13, (110, 60, 30))


def extra(bild, f, leer):
    for k in range(9):                                  # Lagerfeuer
        h = 2 + (f // 2 + k * 3) % 4
        x = 29 + k % 7
        bild.rechteck(x, 12 - h, 1, h, FEUER[(f // 3 + k) % 3])
    if f < ESSEN:                                       # linker Stock mit Marshmallow
        bild.linie(21, 8, 28, 6, STOCK)
        bild.rechteck(28, 5, 2, 2, WEISS)
    if f < ESSEN + 30:                                  # rechter Stock
        bild.linie(36, 6, 43, 8, STOCK)
        farbe = WEISS if f < BRENNT else SCHWARZ
        bild.rechteck(35, 5, 2, 2, farbe)
        if BRENNT <= f < AUS:
            bild.rechteck(35, 3 - (f // 3) % 2, 2, 2, FEUER[(f // 2) % 3])
        if AUS - 6 <= f < AUS + 2:
            bild.setze(40 - (f - AUS + 6) // 2, 5, (220, 230, 255))


bilder = szene("kammer", [
    fig("kind_gelb", P(0, 17, **R), P(ESSEN, 17, **R), P(ESSEN + 5, 17, haltung="jubelt", **R), P(240, 17, haltung="jubelt", **R)),
    fig("kind_pink", P(0, 47, **L), P(BRENNT + 2, 47, **L), P(BRENNT + 4, 47, haltung="jubelt", **L), P(AUS, 47, **L), P(ESSEN + 30, 47, **L), P(ESSEN + 35, 47, haltung="jubelt", **L), P(240, 47, haltung="jubelt", **L))],
    [eff("ausruf", BRENNT + 2, 20, 47, 0), eff("frage", AUS + 10, 25, 47, 0), eff("herz", ESSEN + 40, 40, 47, 0), eff("herz", ESSEN + 10, 30, 17, 0)],
    ende=240, hinten=hinten, extra=extra)
