"""Am 2. Januar ist das Fitnessstudio rappelvoll, alle laufen ihren guten Vorsätzen hinterher, und es gibt eine Schlange. Am 20. Januar trainiert dort nur noch eine – und die jubelt."""
from basis import klein_text
from szene import P, R, eff, fig, szene

NAME = "gym_januar"
TITEL = "Gute Vorsätze im Januar"
MODELL = "Opus 5.5"

UM = 120
BAENDER = [28, 40, 52]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 13, 7, (230, 230, 235))        # der Kalender
        b.rechteck(0, 0, 13, 2, (220, 30, 40))
        for x in BAENDER:                               # Laufbänder
            b.rechteck(x - 4, 12, 9, 2, (60, 60, 70))
            b.linie(x + 4, 6, x + 4, 11, (120, 120, 130))
            b.rechteck(x + 3, 5, 3, 2, (40, 40, 50))


def extra(bild, f, leer):
    tag = "2" if f < UM else "20"
    klein_text(bild, 4 if f < UM else 2, 2, tag, (30, 30, 40))
    bild.setze(10, 6, (30, 30, 40))
    for x in BAENDER:
        if f < UM or x == BAENDER[1]:
            for k in range(3):
                bild.setze(x - 4 + (k * 3 + f // 2) % 9, 13, (140, 140, 150))
            bild.setze(x + 4, 6, (0, 255, 0) if f % 8 < 4 else (0, 80, 0))


LAUF = dict(bewegung="huepfen")
bilder = szene("kammer", [
    fig("laeufer", P(0, BAENDER[0], y=12, **LAUF, **R), P(UM - 1, BAENDER[0], y=12, **LAUF, **R)),
    fig("laeuferin", P(0, BAENDER[1], y=12, **LAUF, **R), P(UM + 40, BAENDER[1], y=12, **LAUF, **R), P(UM + 44, BAENDER[1], y=12, haltung="jubelt"), P(244, BAENDER[1], y=12, haltung="jubelt")),
    fig("wanderer", P(0, BAENDER[2], y=12, **LAUF, **R), P(UM - 1, BAENDER[2], y=12, **LAUF, **R)),
    fig("opa", P(0, 16, **R), P(UM - 1, 16, bewegung="wackeln", **R)),
    fig("mama", P(0, 21, **R), P(UM - 1, 21, **R))],
    [eff("ausruf", 30, 14, 16, 0), eff("frage", 70, 24, 21, 0), eff("stern", UM + 2, 20, 6, 0), eff("herz", UM + 50, 30, 40, 0), eff("stern", UM + 70, 24, 52, 4)],
    ende=244, hinten=hinten, extra=extra)
