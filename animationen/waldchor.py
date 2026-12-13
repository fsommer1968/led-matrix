"""Im verschneiten Wald versammeln sich die Tiere um eine Laterne und singen ein Adventslied. Oben auf dem Laternenpfahl sitzt der Uhu und gibt den Ton an."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel
from _baum_klein import baum

NAME = "waldchor"
TITEL = "Der Waldchor"
MODELL = "Opus 5.5"

UHU, AUGE = (130, 90, 50), (255, 200, 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 13, 64, 3, (225, 232, 248))
        baum(b, 5, 4)
        baum(b, 58, 3)
        b.rechteck(32, 5, 1, 9, (60, 60, 70))           # Laternenpfahl
        b.rechteck(31, 4, 3, 1, (60, 60, 70))
    glanz = (255, 220, 120)
    bild.rechteck(31, 5, 3, 3, glanz)


def extra(bild, f, leer):
    bild.rechteck(31, 1, 3, 3, UHU)                     # Uhu auf dem Pfahl
    bild.setze(31, 0, UHU)
    bild.setze(33, 0, UHU)
    zu = f % 50 < 3
    bild.setze(31, 1, UHU if zu else AUGE)
    bild.setze(33, 1, UHU if zu else AUGE)


bilder = szene("kammer", [
    fig("hase", P(0, 14, **R), P(210, 14, **R)),
    fig("reh", P(0, 24, **R), P(210, 24, **R)),
    fig("maeuschen", P(0, 42, haltung="sitzt", **L), P(210, 42, haltung="sitzt", **L))],
    [eff("note", 20, 40, 33, 0), eff("note", 60, 30, 14, 4), eff("note", 90, 30, 24, 0), eff("note", 125, 30, 42, 4), eff("note", 160, 50, 33, 0), eff("herz", 180, 30, 30, 0)],
    ende=210, hinten=hinten, extra=extra)
