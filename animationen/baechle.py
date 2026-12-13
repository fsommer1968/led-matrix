"""Durch die Altstadt fließt ein schmales Bächle. Ein Wanderer schaut nach den Häusern statt auf den Weg, tritt hinein – und schon steigt ein Herz auf, denn wer ins Bächle tritt, heiratet hier."""
from szene import P, R, L, eff, fig, szene

NAME = "baechle"
TITEL = "Ins Bächle getreten"
MODELL = "Opus 5.5"

PLATSCH = 95
WASSER = (60, 140, 230)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 14, 64, 2, WASSER)
    for k in range(5):                                  # fließt
        bild.setze((f // 2 + k * 13) % 64, 15, (200, 230, 255))


def extra(bild, f, leer):
    u = f - PLATSCH
    if 0 <= u < 12:
        for k in range(5):
            bild.setze(30 + (k * 3) % 7 - 3, 13 - u // 3 - k % 2, (150, 200, 255))


bilder = szene("strasse", [
    fig("wanderer", P(0, -6, haltung="schaut", **R), P(PLATSCH, 30, haltung="schaut", **R), P(PLATSCH + 1, 30, y=15, haltung="beugt", **R), P(PLATSCH + 30, 30, y=15, haltung="beugt", **R), P(PLATSCH + 35, 30, **R), P(240, 30, **R)),
    fig("laeuferin", P(PLATSCH + 20, 70, **L), P(PLATSCH + 50, 38, **L), P(240, 38, **L))],
    [eff("ausruf", PLATSCH, 20, 30, 0), eff("herz", PLATSCH + 55, 40, 34, 2), eff("herz", PLATSCH + 80, 40, 34, 2), eff("herz", PLATSCH + 105, 30, 34, 2)],
    ende=240, hinten=hinten, extra=extra)
