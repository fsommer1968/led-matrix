"""Im Schnee erscheinen Spuren: erst vom Hasen, dann vom Vogel, dann vom Fuchs. Der sitzt ratlos vor dem Bau – der Hase ist hinten wieder hinaus."""
from szene import L, P, R, eff, fig, gestalt, szene

NAME = "spuren"
TITEL = "Spuren im Schnee"
MODELL = "Opus 5.5"

SCHNEE, SPUR, LOCH = (75, 92, 150), (18, 24, 62), (30, 14, 6)
HASE = [(x, 12) for x in range(3, 48, 7)]
VOGEL = [(20 + 6 * k, 9) for k in range(5)]
FUCHS = [(x, 15) for x in range(2, 38, 3)]


def bau(bild, x, y):
    bild.rechteck(x - 3, y - 2, 7, 1, (200, 212, 240))
    bild.rechteck(x - 3, y - 1, 7, 2, LOCH)
    bild.rechteck(x - 2, y + 1, 5, 1, LOCH)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 8, 64, 8, SCHNEE)
        b.rechteck(0, 7, 64, 1, (205, 215, 245))
        bau(b, 55, 11)
    for k, (x, y) in enumerate(HASE):           # Hase: zwei lange hinten, zwei Punkte vorn
        if f >= 12 + 9 * k:
            bild.rechteck(x, y - 1, 2, 1, SPUR)
            bild.rechteck(x, y + 1, 2, 1, SPUR)
            bild.setze(x + 3, y, SPUR)
    for k, (x, y) in enumerate(VOGEL):          # Vogel: drei Zehen
        if f >= 72 + 6 * k:
            for dx, dy in ((0, 0), (-1, -1), (-1, 1)):
                bild.setze(x + dx, y + dy, (60, 26, 8))
    for k, (x, y) in enumerate(FUCHS):
        if f >= 104 + 4 * k:
            bild.setze(x, y, SPUR)
    if f >= 196:                                # der zweite Ausgang
        bau(bild, 10, 11)
        if f < 208:
            for k in range(6):
                bild.setze(10 + (k - 2.5) * (f - 196) / 2, 8 - (f - 196) * (12 - (f - 196)) / 9, LOCH)
    if 206 <= f < 232:
        z, farben = gestalt("hase", "maennchen")
        hoch = min(9, (f - 206) // 2 + 1)
        bild.figur(7, 11 - hoch, z[:hoch], farben, spiegeln=f >= 222)


bilder = szene("schneefeld", [
    fig("fuchs", P(132, -10, haltung="schleicht", **R), P(172, 38, haltung="sitzt", **R), P(246, 38)),
    fig("hase", P(232, 8, y=11, haltung="satz", bogen=4, **L), P(242, -10, y=11))],
    [eff("frage", 178, 20, 42, 0), eff("frage", 208, 26, 42, 0)], ende=246, hinten=hinten)
