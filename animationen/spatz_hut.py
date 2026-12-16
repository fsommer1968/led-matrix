"""Ein Spatz landet auf der Mütze des Wanderers und tschilpt fröhlich vor sich hin. Der Wanderer sucht ihn überall, links, rechts, am Boden und oben in der Tanne, nur nicht auf dem eigenen Kopf, und zieht schließlich mit seinem Fahrgast davon."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "spatz_hut"
TITEL = "Fahrgast"
MODELL = "Opus 5.5"

TANNE, STAMM = (0, 80, 35), (33, 11, 0)
SF = {"f": (66, 38, 9), "h": (170, 162, 148), "d": (0, 0, 0), "e": (230, 150, 0), "a": (120, 125, 140)}
SPATZ = ["...ad.", "fffhfe", ".fhh.."]
FLATTERT = ["..f...", "...ad.", "fffhfe", ".fhh.."]
STEHT, LANDET = 40, 56
LINKS, RECHTS, BODEN, ZUR_TANNE, OBEN, AUFGEBEN = 70, 96, 122, 154, 170, 204
# (Bild, linke Kante des Wanderers)
WEG = [(0, -6), (STEHT, 24), (ZUR_TANNE, 24), (OBEN, 42), (AUFGEBEN + 4, 42), (240, 12)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=14)
        for k in range(9):                          # Tanne rechts am Rand
            b.rechteck(57 - k // 2, 3 + k, 1 + k, 1, TANNE)
        b.rechteck(57, 12, 1, 2, STAMM)


def wanderer(f):
    """Haltung, gespiegelt?, x-Versatz der Mütze in der Figur."""
    if f < STEHT or ZUR_TANNE <= f < OBEN or f >= AUFGEBEN + 4:
        return "geht", f >= AUFGEBEN + 4, (f // 6) % 2
    if LINKS <= f < RECHTS:
        return "schaut", True, 0
    if RECHTS <= f < BODEN or OBEN <= f < AUFGEBEN:
        return "schaut", False, 0
    if BODEN <= f < ZUR_TANNE:
        return "beugt", (f - BODEN) // 16 % 2 == 1, 0
    return "steht", False, 0


def extra(bild, f, leer):
    pos = WEG[0][1]
    for (t0, x0), (t1, x1) in zip(WEG, WEG[1:]):
        if t0 <= f <= t1:
            pos = round(x0 + (x1 - x0) * (f - t0) / (t1 - t0))
            break
    haltung, links, k = wanderer(f)
    zeilen, farben = gestalt("wanderer", haltung, k)
    oben = 5 - (1 if haltung == "schaut" and OBEN <= f < AUFGEBEN else 0)
    bild.figur(pos, oben, zeilen, farben, spiegeln=links)
    muetze = zeilen[1].index("b") + 1                   # Mitte der Mütze
    breit = max(map(len, zeilen))
    mx = pos + (breit - 1 - muetze if links else muetze)
    if f < LANDET:                                      # Spatz flattert von rechts oben heran
        if f >= 20:
            p = (f - 20) / (LANDET - 20)
            sx = round(66 + (mx - 3 - 66) * p)
            sy = round(1 + (oben - 3) * p - 2 * math.sin(math.pi * p))
            bild.figur(sx, sy - (1 if (f // 3) % 2 else 0), FLATTERT if (f // 3) % 2 else SPATZ, SF, spiegeln=True)
    else:                                               # sitzt oben auf der Mütze und wippt mit
        hops = 1 if f % 40 < 3 else 0
        bild.figur(mx - 2 - (1 if links else 0), oben - 2 - hops, SPATZ, SF, spiegeln=links)


bilder = szene("kammer", [],
    [eff("note", LANDET + 6, 14, 30, 0), eff("frage", LINKS + 6, 18, 18, 0), eff("note", RECHTS - 6, 12, 30, 0),
     eff("frage", RECHTS + 8, 18, 33, 2), eff("frage", BODEN + 10, 20, 34, 3), eff("note", OBEN - 10, 12, 34, 0),
     eff("frage", OBEN + 10, 24, 34, 0), eff("herz", AUFGEBEN + 14, 22, 28, 0)],
    ende=240, extra=extra, hinten=hinten)
