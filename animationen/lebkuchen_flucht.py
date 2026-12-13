"""Ein frisch gebackener Lebkuchenmann springt vom Blech, hüpft über den schlafenden Hund und rennt davon, der Hund jagt ihn rund um den Christbaum. Am Ende versteckt sich der Lebkuchenmann mitten im Baum, und der Hund schaut sich ratlos um."""
from szene import P, R, L, eff, fig, szene

NAME = "lebkuchen_flucht"
TITEL = "Der flinke Lebkuchenmann"
MODELL = "Opus 5.5"

BAUM, SPRUNG, WACH, VERSTECK = 50, 50, 66, 176
TISCH, BLECH = (70, 26, 0), (110, 110, 125)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(1, 9, 14, 1, TISCH)                  # Tisch mit Beinen
        b.rechteck(2, 10, 1, 4, TISCH)
        b.rechteck(13, 10, 1, 4, TISCH)
        b.rechteck(3, 8, 10, 1, BLECH)                  # das Backblech


bilder = szene("kammer", [
    fig("tannenbaum", P(0, BAUM, **R), P(240, BAUM, **R)),
    fig("hund", P(0, 24, haltung="liegt", **L), P(WACH, 24, haltung="liegt", **L), P(WACH + 8, 24, haltung="steht", **R),
        P(WACH + 14, 24, **R), P(118, 74, **R), P(130, -8, **R), P(VERSTECK + 6, 56, **R), P(VERSTECK + 10, 58, haltung="steht", **R),
        P(200, 58, haltung="steht", **L), P(206, 58, haltung="steht", **R), P(212, 58, haltung="steht", **L),
        P(214, 58, haltung="liegt", **L), P(240, 58, haltung="liegt", **L)),
    fig("lebkuchenmann", P(0, 8, y=7, **R), P(28, 8, y=7, haltung="winkt", **R), P(40, 8, y=7, **R),
        P(SPRUNG, 8, y=7, bogen=8, **R), P(SPRUNG + 14, 34, y=13, **R), P(WACH + 6, 34, y=13, haltung="winkt", **R),
        P(WACH + 12, 34, y=13, **R), P(108, 72, y=13, **R), P(122, -6, y=13, **R), P(160, 42, y=13, **R),
        P(162, 44, y=13, bogen=7, **R), P(VERSTECK, BAUM, y=10, **R), P(196, BAUM, y=10, **R),
        P(216, BAUM, y=10, haltung="winkt", **L), P(240, BAUM, y=10, haltung="winkt", **L))],
    [eff("ausruf", WACH, 14, 22, 1), eff("frage", VERSTECK + 12, 30, 58, 0), eff("herz", 220, 20, 46, 0)],
    ende=240, hinten=hinten)
