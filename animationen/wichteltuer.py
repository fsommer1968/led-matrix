"""Nachts geht die winzige Wichteltür auf. Der Wichtel schleicht an der schlafenden Katze vorbei und stellt ihr ein Päckchen hin."""
from basis import GELB
from szene import L, P, R, eff, fig, schnarchen, szene

NAME = "wichteltuer"
TITEL = "Die Wichteltür"
MODELL = "Opus 5.5"


def offen(f):
    return 34 <= f < 60 or 150 <= f < 184


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(50, 3, 9, 11, (110, 55, 14))
        b.rechteck(51, 4, 7, 10, (200, 20, 30))
        b.rechteck(54, 5, 1, 9, (140, 10, 20))
        b.rechteck(52, 8, 1, 1, GELB)
        b.rechteck(52, 2, 5, 1, (110, 55, 14))
    if offen(f):
        bild.rechteck(51, 4, 7, 10, (255, 190, 70))
        bild.rechteck(58, 3, 3, 11, (200, 20, 30))
        for k in range(5):
            bild.rechteck(50 - 2 * k, 13 + (k > 2), 2, 1, (255, 190, 70))


def extra(bild, f, leer):
    if f < 78 or 104 <= f < 196:
        schnarchen(bild, f, 22, 4)


WEG = [P(38, 54, **L), P(62, 46, **L), P(76, 38, **L), P(104, 38, **L), P(122, 32, **L), P(132, 32, **L), P(134, 32, **R), P(152, 50, **R), P(172, 54, **R)]
bilder = szene("kammer", [
    fig("tiger", P(0, 11, haltung="schlaeft", **R), P(78, 11, haltung="ruht", **R), P(104, 11, haltung="schlaeft", **R), P(196, 11, haltung="ruht", **R), P(210, 11, haltung="sitzt", **L), P(254, 11)),
    fig("wichtel", *WEG),
    fig("paket", P(62, 41), P(76, 33), P(104, 33), P(122, 26), P(254, 26))],
    [eff("ausruf", 80, 18, 38, 0), eff("frage", 198, 20, 25, 2), eff("herz", 220, 28, 21, 3)], hinten=hinten, extra=extra)
