"""Opa bläst mit der Schneefräse alles zum Nachbarn hinüber. Der schippt zurück, und am Ende stecken beide bis zum Hals im Schnee."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "schneefraese"
TITEL = "Die Schneefräse"
MODELL = "Opus 5.5"

FRAESE = ["..kk....", "...k....", "k..rrr..", ".kkrrrr.", "...rrrrs", "..kk.kks"]
FF = {"k": (90, 92, 110), "r": (255, 90, 0), "s": (200, 205, 220)}


def haufen(bild, x0, x1, hoch):
    for x in range(x0, x1 + 1):
        m = (x0 + x1) / 2
        h = round(hoch * max(0.45, 1 - abs(x - m) / (x1 - x0 + 2)))
        bild.rechteck(x, 14 - h, 1, h, WEISS)
        if x % 5 == 2 and h > 4:
            bild.setze(x, 16 - h, (185, 198, 235))


def strahl(bild, f, t0, t1, xa, ya, xb, dicht=9):
    """Schnee fliegt im Bogen von (xa, ya) nach xb."""
    if not t0 <= f < t1 + 12:
        return
    for k in range(dicht):
        start = f - (f * 2 + k * 5) % 14
        p = ((f * 1 + k * 14 / dicht) % 14) / 14
        if t0 <= f - p * 14 < t1:
            x, y = xa + (xb - xa) * p, ya + (11 - ya) * p - 26 * p * (1 - p)
            bild.setze(x, y, WEISS)
            bild.setze(x + 1, y, (170, 185, 230))


def hinten(bild, f, leer):
    for b in (bild, leer):                      # Gartenzaun
        for y in (9, 11):
            b.rechteck(30, y, 5, 1, (150, 75, 18))
        for x in (30, 32, 34):
            b.rechteck(x, 8, 1, 6, (190, 100, 30))


def extra(bild, f, leer):
    # Opa links mit der Fräse
    if f < 176:
        x = round(zwischen(f, 6, 40, -14, 8))
        if 40 <= f < 176:
            x += round(zwischen(f, 40, 90, 0, 5)) + (f // 2 % 2 if f < 168 else 0)
        z, farben = gestalt("opa")
        bild.figur(x - 2, 14 - len(z), z, farben)
        bild.figur(x + 2, 8, FRAESE, FF)
        strahl(bild, f, 44, 92, x + 5, 7, 49)
        strahl(bild, f, 134, 168, x + 5, 7, 49)
    strahl(bild, f, 98, 168, 46, 8, 12, 6)
    rechts = zwischen(f, 52, 100, 0, 5) + zwischen(f, 140, 176, 0, 5)
    links = zwischen(f, 106, 176, 0, 10)
    if f >= 168:                                # beide bis zum Hals eingeschneit
        for name, x, spiegeln in (("opa", 12, False), ("wanderer", 48, True)):
            z, farben = gestalt(name)
            kopf = z[:5]
            wipp = 1 if f >= 206 and f // 5 % 2 else 0
            bild.figur(x, 1 - wipp, kopf, farben, spiegeln=spiegeln)
    if links > 0.5:
        haufen(bild, 4, 24, round(links))
    if rechts > 0.5:
        haufen(bild, 40, 60, round(rechts))


bilder = szene("schneefeld", [
    fig("wanderer", P(60, 70, **L), P(92, 50, **L), P(98, 50, haltung="beugt", bewegung="wackeln", **L), P(168, 50)),
    fig("hund", P(206, 72, **L), P(232, 36, haltung="sitzt", **L), P(250, 36))],
    [eff("rauch", 10, 160, 10, 6), eff("ausruf", 82, 16, 54, 0), eff("ausruf", 108, 16, 8, 0), eff("herz", 208, 30, 20, 2), eff("herz", 214, 30, 44, 2), eff("frage", 234, 18, 34, 0)], ende=250, hinten=hinten, extra=extra)
