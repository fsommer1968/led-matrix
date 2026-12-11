"""Das Hermelin schaut aus dem Schneeloch, der Fuchs springt. Doch schon winkt es aus dem nächsten."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "hermelin"
TITEL = "Das Hermelin und der Fuchs"
MODELL = "Opus 5.5"

LOECHER = (10, 32, 54)
AUF = [(26, 74, 54), (92, 136, 10), (152, 190, 32), (208, 400, 54)]     # von, bis, Loch
TIER = [["..w.w..", ".wwwww.", ".wxwxw.", ".wwnww.", "..www..", "..www..", ".wwwww.", ".wwwww."],
        ["..w.w..", ".wwwww.", ".wxwxww", ".wwnwww", "..wwww.", "..www..", ".wwwww.", ".wwwww."]]
F = {"w": WEISS, "x": (0, 0, 0), "n": (255, 60, 110)}


def extra(bild, f, leer):
    for b in (bild, leer):                      # die Löcher
        for x in LOECHER:
            b.rechteck(x - 4, 13, 9, 1, (20, 26, 60))
            b.rechteck(x - 3, 14, 7, 1, (20, 26, 60))
    for a, e, x in AUF:
        if a < f < e:
            hoch = max(1, round(min(8, (f - a) * 1.2, (e - f) * 1.6)))
            winkt = f // 6 % 2 if f - a > 14 else 0
            bild.figur(x - 3, 14 - hoch, TIER[winkt][:hoch], F)
            if f - a > 10 and hoch == 8:        # die schwarze Schwanzspitze
                bild.rechteck(x + 4, 12, 2, 1, WEISS)
                bild.setze(x + 6, 11, (90, 90, 120))


bilder = szene("schneefeld", [
    fig("fuchs", P(4, -10, **R), P(40, 26, **R), P(50, 26, haltung="lauscht", **R), P(64, 28, haltung="flug", bogen=7, **R), P(76, 54, y=15, haltung="kopfueber"), P(98, 54, y=15, haltung="kopfueber", bewegung="wackeln"), P(104, 50, **L), P(116, 46, haltung="lauscht", **L), P(124, 40, haltung="flug", bogen=7, **L), P(138, 10, y=15, haltung="kopfueber"), P(150, 10, y=15, haltung="kopfueber", bewegung="wackeln"), P(160, 12, **R), P(172, 13, haltung="lauscht", **R), P(180, 14, haltung="flug", bogen=5, **R), P(191, 32, y=15, haltung="kopfueber"), P(204, 32, y=15, haltung="kopfueber", bewegung="wackeln"), P(250, 32, y=15))],
    [eff("stern", 78, 14, 46, 2), eff("stern", 140, 14, 18, 2), eff("stern", 193, 14, 40, 2), eff("note", 222, 24, 46, 2), eff("herz", 98, 20, 18, 1)], ende=250, extra=extra)
