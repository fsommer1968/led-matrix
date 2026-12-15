"""Opa und zwei Kinder stehen mit dem Hund auf der Bank und warten auf Mitternacht. Beim ersten Feuerwerk springen alle gemeinsam ins neue Jahr, nur der Hund sitzt noch oben, schaut sich verdutzt um und hüpft dann ganz allein hinterher."""
from szene import P, R, blume, eff, fig, szene
from _winterbild import winterhimmel

NAME = "sprung_ins_neue_jahr"
TITEL = "Der Sprung ins neue Jahr"
MODELL = "Opus 5.5"

HOLZ, SITZ = (60, 26, 4), (90, 40, 6)
SPRUNG, HUND = 100, 150


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(4, 10, 46, 1, SITZ)                  # die Bank
        for x in (6, 26, 47):
            b.rechteck(x, 11, 1, 2, HOLZ)


def extra(bild, f, leer):
    for t, x, y, farbe in ((SPRUNG - 4, 54, 4, (255, 0, 160)), (SPRUNG + 14, 58, 5, (255, 220, 60)),
                           (HUND + 4, 54, 4, (0, 255, 80)), (HUND + 30, 58, 4, (0, 200, 255))):
        blume(bild, f, t, x, y, farbe, 5)


def springer(name, x, weite):
    return fig(name, P(0, x, y=9, **R), P(SPRUNG - 14, x, y=9, **R), P(SPRUNG - 6, x, y=9, bewegung="huepfen", **R),
               P(SPRUNG, x, y=9, bogen=4, **R), P(SPRUNG + 10, x + weite, y=15, **R),
               P(SPRUNG + 14, x + weite, y=15, haltung="jubelt", bewegung="huepfen", **R),
               P(240, x + weite, y=15, haltung="jubelt", **R))


bilder = szene("kammer", [
    fig("opa", P(0, 10, y=9, **R), P(SPRUNG, 10, y=9, bogen=4, **R), P(SPRUNG + 10, 14, y=15, **R), P(240, 14, y=15, **R)),
    springer("kind_rot", 18, 3), springer("kind_pink", 27, 3),
    fig("hund", P(0, 40, y=9, haltung="sitzt", **R), P(HUND, 40, y=9, haltung="sitzt", bogen=4, **R),
        P(HUND + 10, 44, y=15, **R), P(HUND + 16, 44, y=15, bewegung="huepfen", **R), P(240, 44, y=15, **R))],
    [eff("frage", SPRUNG + 18, 26, 46, 1), eff("ausruf", HUND - 8, 8, 46, 1),
     eff("herz", HUND + 20, 40, 39, 4)],
    ende=240, hinten=hinten, extra=extra)
