"""Die Meisen turnen am Meisenknödel, und er wird immer kleiner. Der Spatz schaut neidisch zu – bis ihm der Rest vor die Füße fällt."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "meisenknoedel"
TITEL = "Der Meisenknödel"
MODELL = "Opus 5.5"

MEISE = ["..bbb..", ".bwkwo.", "ggyyy..", "gyyyy..", ".yy.n.."]
PICKT = [".......", "..bbb..", ".gbwkwo", "gyyyy..", ".yy.n.."]
FARBEN = {"b": (0, 110, 255), "w": WEISS, "k": (0, 0, 0), "o": (255, 140, 0), "g": (0, 130, 80), "y": (255, 210, 0), "n": (120, 120, 130)}
AB = 178


def groesse(f):
    return 4 if f < 76 else 3 if f < 116 else 2.4 if f < 150 else 2


def meise(bild, x, y, f, links, kopfueber, an):
    z = PICKT if an and f // 14 % 3 == 0 else MEISE
    if kopfueber:
        z = z[::-1]
    bild.figur(round(x), round(y), z, FARBEN, spiegeln=links)


def hinten(bild, f, leer):
    for b in (bild, leer):                      # Ast mit Schnur
        b.rechteck(14, 1, 50, 1, (95, 48, 14))
        b.rechteck(14, 0, 50, 1, (205, 215, 240))
        b.rechteck(32, 2, 1, 2 if f < AB else 3, (150, 150, 165))


def extra(bild, f, leer):
    r = groesse(f)
    y = 7 if f < AB else min(12, 7 + (f - AB) ** 2 / 6)
    x = 32 if f < AB + 8 else max(22, 32 - (f - AB - 8))
    if f < AB:
        bild.rechteck(32, 2, 1, 4, (150, 150, 165))
    bild.kreis(x, round(y), r, (220, 150, 60))
    for dx, dy in ((-2, 0), (1, -2), (0, 2)):
        if abs(dx) < r and abs(dy) < r:
            bild.setze(x + dx, round(y) + dy, (110, 60, 15))
    flucht = max(0, f - AB - 2)
    for k, (t, zx, zy, links, kopf) in enumerate(((14, 21, 5, False, False), (28, 38, 5, True, False))):
        if f < t:
            continue
        p = zwischen(f, t, t + 16, 0, 1)
        vx, vy = (-8, 2) if not links else (66, 2)
        naeher = 4 - r
        gx = vx + (zx + (naeher if not links else -naeher) - vx) * p
        gy = vy + (zy - (naeher * 1.0 if kopf else 0) - vy) * p - 4 * p * (1 - p)
        if flucht:
            gx += flucht * (-1.6 if k == 0 else 1.6)
            gy -= flucht * 0.4
            kopf = False
        meise(bild, gx, gy, f + k * 4, links if not flucht else k == 0, (f // 48 + k) % 3 == 0 and p >= 1 and not flucht, p >= 1)


bilder = szene("schneefeld", [
    fig("spatz", P(0, 9, **R), P(60, 9, haltung="kugel", **R), P(104, 9, **R), P(AB + 4, 9, bewegung="huepfen", **R), P(AB + 14, 14, **R), P(206, 14, haltung="kugel", bewegung="huepfen", **R), P(232, 14))],
    [eff("frage", 62, 20, 16, 1), eff("frage", 118, 20, 16, 1), eff("ausruf", AB + 2, 14, 16, 1), eff("herz", 208, 26, 22, 4), eff("herz", 214, 18, 8, 2)], ende=232, hinten=hinten, extra=extra)
