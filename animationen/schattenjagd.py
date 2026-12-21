"""Der Welpe jagt im Mondschein seinen eigenen Schatten über den Schnee, doch der Schatten entwischt ihm immer. Als eine Wolke vor den Mond zieht, ist der Schatten fort, und der Welpe sucht ihn verdutzt."""
import math

from szene import eff, gestalt, szene

NAME = "schattenjagd"
TITEL = "Die Schattenjagd"
MODELL = "Opus 5.5"

HIMMEL, SCHNEE, KANTE, SCHATTEN = (4, 6, 30), (190, 205, 235), (230, 238, 255), (70, 80, 130)
MOND, WOLKE = (255, 245, 190), (90, 95, 125)
WELPE, WF = gestalt("welpe", "steht")
HECHELT = [gestalt("welpe", "hechelt", k)[0] for k in range(2)]
MX, MY = 6, 3                                       # Mond links oben: der Schatten fällt nach rechts
WOLKE_WEG = (120, 176)                              # Wolke zieht vor den Mond


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, HIMMEL)
        b.rechteck(0, 11, 64, 5, SCHNEE)
        b.rechteck(0, 11, 64, 1, KANTE)
        b.kreis(MX, MY, 2, MOND)
        for sx, sy in ((20, 2), (40, 5), (55, 1)):
            b.setze(sx, sy, (150, 150, 190))


def welpe_x(f):
    """Der Welpe hüpft dem Schatten vor ihm nach, nach rechts; nach der Wolke ein letzter Satz."""
    if f < 120:
        return 2 + 22 * f / 120
    if f < 176:
        return 24
    return 24 + min(14, (f - 176) * 0.7)


def wolke(bild, f):
    a, b = WOLKE_WEG
    if a - 30 <= f < b + 30:
        x = round(-14 + (f - a + 30) * 0.32)
        bild.rechteck(x, 2, 12, 3, WOLKE)
        bild.rechteck(x + 2, 1, 7, 1, WOLKE)
    return a <= f < b


def extra(bild, f, leer):
    verdeckt = wolke(bild, f)
    sucht = verdeckt
    x = round(welpe_x(f)) if not sucht else round(welpe_x(WOLKE_WEG[0]))
    vx = welpe_x(f + 1) - welpe_x(f)
    hoch = 0 if sucht or f >= 196 else round(2 * abs(math.sin(f / 5)))
    if not verdeckt:                                # Schatten: flach und lang nach rechts
        bild.rechteck(x + 6, 13, 9, 1, SCHATTEN)
        bild.rechteck(x + 7, 12, 5, 1, SCHATTEN)
        bild.rechteck(x + 13, 12, 2, 1, SCHATTEN)
    if sucht:
        bild.figur(x, 4, WELPE, WF, spiegeln=(f // 14) % 2 == 0)
    else:
        bild.figur(x, 4 - hoch, HECHELT[(f // 6) % 2], WF, spiegeln=vx < 0)
        if hoch and (f // 5) % 2:                  # schnappt nach dem Schatten
            bild.setze(x + 7, 8, (255, 255, 255))


bilder = szene("kammer", [],
    [eff("frage", WOLKE_WEG[0] + 8, 22, 27, 0), eff("frage", WOLKE_WEG[0] + 34, 18, 27, 0),
     eff("ausruf", WOLKE_WEG[1] + 2, 14, 27, 0), eff("herz", 200, 34, 42, 0)],
    ende=240, hinten=hinten, extra=extra)
