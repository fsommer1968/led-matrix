"""Ein kleiner Engel sitzt in der Mondsichel wie in einer Schaukel und singt. Ein zweiter Engel kommt und schubst ihn an, bis er hoch über die Sterne schwingt."""
import math
from szene import L, P, R, eff, fig, gestalt, szene

NAME = "mondschaukel"
TITEL = "Die Mondschaukel"
MODELL = "Opus 5.5"

SCHUBS = 90
_m, MF = gestalt("mond")
MOND = ["".join(_m[c][9 - r] for c in range(10)) for r in range(10)]   # Öffnung nach oben
ENGEL, EF = gestalt("engel", "singt")
STERNE = ((3, 2), (9, 9), (15, 4), (50, 3), (57, 10), (61, 5), (45, 12), (20, 13))


def weite(f):
    return 4 if f < SCHUBS else min(11, 4 + (f - SCHUBS) / 10)


def lage(f):
    w = weite(f) * math.sin(f / 9)
    return 32 + w, 5 - abs(w) / 6


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (4, 6, 30))
    for sx, sy in STERNE:
        bild.setze(sx, sy, (200, 200, 120) if (f // 7 + sx) % 5 else (90, 90, 70))


def extra(bild, f, leer):
    if f < 8 or f > 232:
        return
    x, y = lage(f)
    x0, y0 = round(x - 5), round(y)
    for dx in (1, 8):                                   # Silberfäden zum Himmel
        bild.linie(28 if dx == 1 else 36, 0, x0 + dx, y0 + 2, (120, 130, 160))
    bild.figur(x0 + 2, y0 - 2, ENGEL, EF)
    bild.figur(x0, y0 + 2, MOND, MF)


bilder = szene("kammer", [
    fig("engel", P(SCHUBS - 40, -6, y=12), P(SCHUBS - 8, 16, y=12), P(SCHUBS + 80, 16, y=12, bewegung="schweben"), P(SCHUBS + 100, 12, y=11), P(240, 12, y=11, haltung="singt"))],
    [eff("note", t, 24, 46, 2) for t in (20, 48, 76, 150, 178, 206)] + [eff("herz", SCHUBS + 30, 30, 14, 4), eff("herz", 200, 30, 18, 4)],
    ende=240, hinten=hinten, extra=extra)
