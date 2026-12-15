"""Ein Spatz sitzt frierend auf dem verschneiten Ast und plustert sich zu einer runden Federkugel auf. Die Kugel kullert den Ast entlang, plumpst in die Schneewehe, und der Spatz schüttelt sich frei und fliegt zurück auf seinen Platz."""
from szene import P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "spatzenkugel"
TITEL = "Die Federkugel"
MODELL = "Opus 5.5"

AST, SX = 10, 14
KUGEL, ROLLT, KANTE, LANDET, RAUS, FLIEGT, ZURUECK = 50, 80, 112, 124, 164, 190, 222
HOLZ, WEISS, WEHE = (60, 30, 8), (240, 245, 255), (200, 215, 240)


def wehe(b):
    """Die Schneewehe unter dem Astende."""
    for x, oben in zip(range(40, 58), (13, 12, 11, 11, 10, 10, 10, 10, 10, 10, 10, 10, 11, 11, 12, 12, 13, 13)):
        b.rechteck(x, oben, 1, 16 - oben, WEHE)
        b.setze(x, oben, WEISS)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(0, 0, 3, 13, HOLZ)                   # Stamm und Ast
        b.rechteck(3, AST, 40, 1, HOLZ)
        b.rechteck(3, AST - 1, 40, 1, WEISS)
        wehe(b)


def extra(bild, f, leer):
    if LANDET <= f < RAUS:                              # die Kugel steckt in der Wehe
        wehe(bild)
        if f < LANDET + 10:
            for k in range(6):
                bild.setze(42 + 2 * k + (f - LANDET) % 2, 10 - (f - LANDET) // 2 - k % 2, WEISS)


bilder = szene("kammer", [
    fig("spatz", P(0, SX, y=AST - 2, **R), P(KUGEL - 25, SX, y=AST - 2, bewegung="wackeln", **R),
        P(KUGEL, SX, y=AST - 2, haltung="kugel", **R), P(ROLLT, SX, y=AST - 2, haltung="kugel", **R),
        P(KANTE, 42, y=AST - 2, haltung="kugel", bogen=1, **R), P(LANDET, 49, y=15, haltung="kugel", **R),
        P(RAUS, 49, y=15, haltung="kugel", **R), P(RAUS + 6, 49, y=11, **R),
        P(RAUS + 10, 49, y=11, bewegung="wackeln", **R), P(FLIEGT, 49, y=11, haltung="fliegt", bogen=2, **R),
        P(ZURUECK, SX, y=AST - 2, haltung="fliegt", **R), P(ZURUECK + 4, SX, y=AST - 2, **R), P(240, SX, y=AST - 2, **R))],
    [eff("ausruf", KANTE - 6, 14, 42, 0), eff("frage", LANDET + 10, 26, 56, 1), eff("note", ZURUECK + 2, 18, 22, 1)],
    ende=240, hinten=hinten, extra=extra)
