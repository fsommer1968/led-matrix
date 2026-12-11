"""Der Sack vom Weihnachtsmann hat ein Loch, und hinter ihm purzeln die Geschenke aufs Dach. Zum Glück kommt der Wichtel mit dem Kescher."""
import baukasten as bk
from basis import GELB
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "sack_loch"
TITEL = "Loch im Sack"
MODELL = "Opus 5.5"

SACK = ["...ww..", "..sss..", ".sssss.", "sssssss", "sssssss", "sssssss", ".sssss."]
LEER = ["..ww...", "..ss...", "..ss...", "..sss..", "..sss.."]
FARBEN = {"s": (150, 80, 20), "w": (230, 200, 120)}
BUNT = [(255, 0, 0), (0, 120, 255), (0, 190, 60)]
FALL = (66, 96, 126)

MANN = fig("weihnachtsmann", P(0, -8, **R), P(50, 22, **R), P(146, 38, **R), P(164, 38, **R), P(168, 38, **L), P(212, 38, haltung="jubelt", **L), P(254, 38))
HELFER = fig("wichtel", P(40, -10, **R), P(64, 0, **R), P(146, 9, **R), P(172, 9, **R), P(194, 22, **R), P(200, 22, bewegung="huepfen", **R), P(254, 22))


def paket(bild, x, y, farbe):
    bild.rechteck(x, y, 4, 4, farbe)
    bild.rechteck(x + 1, y, 1, 4, GELB)
    bild.rechteck(x, y + 1, 4, 1, GELB)


def extra(bild, f, leer):
    m, w = bk.zustand(MANN, f, 11), bk.zustand(HELFER, f, 11)
    if m:
        x = round(m[0])
        if f < 168:
            bild.figur(x - 10, 4 + f // 6 % 2 * (f < 146), SACK, FARBEN)
            if f >= 54:
                bild.setze(x - 8, 9 + f // 6 % 2 * (f < 146), (0, 0, 0))
        else:
            bild.figur(x + 4, 4, LEER, FARBEN)
            bild.setze(x + 7, 7, (0, 0, 0))
    if not w:
        return
    x, y = round(w[0]), round(w[1])
    nx = x + 3
    for dx, dy in ((2, -3), (3, -4)):           # Kescher: Stiel, Reif, Netz
        bild.setze(x + dx, y + dy, (150, 85, 25))
    da = sum(f >= t + 20 for t in FALL)
    for k in range(da):
        paket(bild, nx + 1, y - 9 - 4 * k + 1, BUNT[k])
    bild.rechteck(nx, y - 5, 6, 1, (220, 220, 235))
    for dx in range(1, 5):
        bild.setze(nx + dx, y - 4 + dx % 2, (130, 140, 170))
    for k, t in enumerate(FALL):
        if t <= f < t + 20:
            p = (f - t) / 20
            start = bk.zustand(MANN, t, 11)[0] - 10
            paket(bild, round(start + (nx + 1 - start) * p), round(7 + (-1 - 4 * k) * p - 14 * p * (1 - p)), BUNT[k])


bilder = szene("dach", [MANN, HELFER],
    [eff("frage", 170, 24, 31, 0), eff("ausruf", 200, 16, 33, 0), eff("herz", 216, 34, 31, 5)], extra=extra)
