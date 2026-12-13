"""Am Weihnachtsmorgen liegt ein Päckchen neben dem Schneemann. Das Kind packt es aus – darin ist eine neue, prächtige Möhrennase."""
from szene import P, R, L, eff, fig, szene, gestalt
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "schneemann_moehre"
TITEL = "Ein Geschenk für den Schneemann"
MODELL = "Opus 5.5"

AUF, NIMMT, NASE = 90, 110, 140
MANN = gestalt("schneemann")
KIND = [(NIMMT, 38, 0), (NASE - 8, 32, 0), (NASE, 32, 0)]
MOEHRE = (255, 130, 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        zeilen, farben = MANN
        b.figur(20, 2, zeilen, farben, False)
    bild.setze(28, 6, MOEHRE if f < NASE else (255, 255, 255))


def extra(bild, f, leer):
    if AUF <= f < NIMMT:
        bild.rechteck(34, 12, 4, 1, MOEHRE)
        bild.setze(38, 11, (0, 150, 40))
    elif NIMMT <= f < NASE:
        x, _ = pfad(f, KIND)
        bild.rechteck(round(x) - 6, 9, 4, 1, MOEHRE)
    elif f >= NASE:
        bild.rechteck(28, 6, 4, 1, MOEHRE)
        bild.setze(28, 5, MOEHRE)


bilder = szene("kammer", [
    fig("paket", P(0, 36), P(AUF, 36)),
    fig("kind_gelb", P(30, 70, **L), P(70, 40, **L), P(NIMMT, 38, **L), P(NASE - 8, 32, **L), P(NASE + 10, 34, **L), P(NASE + 30, 42, haltung="jubelt", **L), P(240, 42, haltung="jubelt", **L)),
    fig("hund", P(150, 75, **L), P(185, 52, **L), P(240, 52, **L))],
    [eff("stern", AUF, 10, 36, 9), eff("ausruf", AUF + 2, 20, 40, 0), eff("stern", NASE, 12, 31, 5), eff("herz", NASE + 20, 30, 24, 0), eff("frage", 195, 30, 52, 2)],
    ende=240, hinten=hinten, extra=extra)
