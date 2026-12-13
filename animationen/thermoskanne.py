"""Der Wanderer macht im verschneiten Wald Rast und gießt sich heißen Tee ein. Ein Eichhörnchen setzt sich neben ihn und wärmt sich die Pfoten am dampfenden Becher."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "thermoskanne"
TITEL = "Rast mit Tee"
MODELL = "Opus 5.5"

EINGIESSEN, BESUCH = 50, 110
STAMM, KANNE, BECHER = (110, 70, 35), (200, 40, 40), (240, 240, 230)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(14, 11, 16, 2, STAMM)                # Baumstamm als Bank
        b.rechteck(14, 10, 16, 1, (240, 245, 255))


def extra(bild, f, leer):
    bild.rechteck(30, 8, 2, 4, KANNE)
    bild.setze(30, 7, (60, 60, 60))
    if f >= EINGIESSEN:
        bild.rechteck(33, 10, 2, 2, BECHER)
        if f % 12 < 8:
            for k in range(3):
                bild.setze(33 + (f // 4 + k) % 2, 9 - k - (f // 6) % 2, (220, 225, 235))


bilder = szene("kammer", [
    fig("wanderer", P(0, -4, **R), P(40, 22, **R), P(240, 22, **R)),
    fig("eichhoernchen", P(BESUCH - 30, 72, **L), P(BESUCH, 42, **L), P(240, 42, **L))],
    [eff("ausruf", BESUCH + 5, 15, 22, 0), eff("herz", BESUCH + 50, 50, 34, 3)],
    ende=240, hinten=hinten, extra=extra)
