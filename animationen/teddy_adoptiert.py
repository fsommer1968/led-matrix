"""Kaum ist das Kind aus dem Zimmer, holt sich der Hund den neuen Teddy unter dem Baum. Er schleppt ihn in sein Körbchen und kuschelt sich an ihn – das Kind lässt ihn gewähren."""
from szene import P, R, L, eff, fig, szene
from _pfad import pfad

NAME = "teddy_adoptiert"
TITEL = "Der Hund und der Teddy"
MODELL = "Opus 5.5"

PACKT, KORB, ZURUECK = 70, 130, 175


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(3, 11, 16, 3, (150, 90, 40))         # Körbchen
        b.rechteck(4, 12, 14, 1, (200, 60, 60))
        b.rechteck(2, 10, 1, 4, (150, 90, 40))
        b.rechteck(19, 10, 1, 4, (150, 90, 40))


TEDDY = [".bb.bb.", ".bbbbb.", ".bkbkb.", ".bbnbb.", "bbhhhbb", ".bhhhb.", ".bb.bb."]
FARBEN = {"b": (150, 80, 30), "h": (215, 165, 105), "k": (0, 0, 0), "n": (60, 20, 5)}
WEG = [(PACKT, 42, 7), (KORB, 21, 6), (KORB + 6, 20, 7)]


def extra(bild, f, leer):
    x, y = pfad(f, WEG)
    bild.figur(round(x) - 3, round(y), TEDDY, FARBEN, f >= PACKT and f < KORB)


bilder = szene("stube", [
    fig("tannenbaum", P(0, 34), P(240, 34)),
    fig("kind_rot", P(0, 50, **L), P(25, 50, **L), P(45, 70, **R), P(ZURUECK, 70, **L), P(ZURUECK + 25, 30, **L), P(240, 30, **L)),
    fig("hund", P(20, -8, **R), P(PACKT - 10, 34, **R), P(PACKT, 36, **R), P(KORB, 14, **L), P(KORB + 6, 12, haltung="liegt", **L), P(240, 12, haltung="liegt", **L)),
    ],
    [eff("ausruf", PACKT - 12, 15, 34, 0), eff("frage", ZURUECK + 25, 30, 30, 0), eff("herz", 204, 28, 14, 3), eff("herz", 214, 18, 30, 0)],
    ende=232, hinten=hinten, extra=extra)
