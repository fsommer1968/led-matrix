"""Die Gämse will auf den höchsten Felsen, rutscht beim ersten Sprung ab und kraxelt dann mühsam Stufe um Stufe hinauf. Oben angekommen schaut sie verdutzt: Auf dem Gipfel sitzt schon längst ein Spatz und piepst ihr fröhlich zu."""
from szene import P, R, L, eff, fig, szene

NAME = "gipfelplatz"
TITEL = "Der Gipfelplatz"
MODELL = "Opus 5.5"

HIMMEL, FELS, DUNKEL, WEISS = (110, 160, 220), (80, 80, 100), (45, 45, 60), (240, 245, 255)
STUFEN = ((0, 18, 15), (18, 32, 13), (32, 64, 10))     # (von, bis, Fußzeile)
SPATZ = 56


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x0, x1, y in STUFEN:
            b.rechteck(x0, y, x1 - x0, 16 - y, FELS if y < 15 else DUNKEL)
            b.rechteck(x0, y, x1 - x0, 1, WEISS)
        b.rechteck(32, 11, 1, 5, DUNKEL)               # Kanten zwischen den Stufen
        b.rechteck(18, 14, 1, 2, DUNKEL)


bilder = szene("kammer", [
    fig("spatz", P(0, SPATZ, y=9, **L), P(150, SPATZ, y=9, **L), P(156, SPATZ, y=9, bewegung="huepfen", **L),
        P(190, SPATZ, y=9, **L), P(240, SPATZ, y=9, **L)),
    fig("gaemse", P(0, 7, y=15, **R), P(24, 7, y=15, haltung="duckt", **R),
        P(32, 7, y=15, haltung="springt", bogen=3, **R), P(42, 15, y=13, haltung="springt", **R),
        P(46, 14, y=14, haltung="duckt", **R), P(54, 9, y=15, haltung="duckt", **R),
        P(74, 9, y=15, **R), P(84, 9, y=15, haltung="duckt", **R),
        P(92, 9, y=15, haltung="springt", bogen=4, **R), P(104, 24, y=13, haltung="springt", **R),
        P(108, 24, y=13, **R), P(118, 24, y=13, haltung="duckt", **R),
        P(126, 24, y=13, haltung="springt", bogen=5, **R), P(138, 40, y=10, haltung="springt", **R),
        P(142, 40, y=10, **R), P(240, 40, y=10, haltung="lauscht", **R))],
    [eff("frage", 58, 20, 14, 1), eff("ausruf", 144, 14, 48, 2), eff("note", 156, 26, 49, 4),
     eff("frage", 184, 24, 49, 2), eff("note", 210, 24, 49, 4)],
    ende=240, hinten=hinten)
