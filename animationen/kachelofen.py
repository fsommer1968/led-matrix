"""Am Kachelofen ist es so warm, dass einer nach dem anderen einnickt: die Katze, Opa, der Hund – und zuletzt auch das Feuer."""
from basis import GELB, ORANGE, ROT
from szene import L, P, R, eff, fig, gestalt, szene

NAME = "kachelofen"
TITEL = "Am Kachelofen"
MODELL = "Opus 5.5"

KACHEL, FUGE, HELL = (0, 120, 70), (0, 66, 42), (0, 165, 95)
AUS = 186


def zzz(bild, x, y, f, versatz=0):
    t = (f + versatz) // 6 % 6
    for dx, dy in ((0, 0), (1, 0), (2, 0), (3, 0), (2, 1), (1, 2), (0, 3), (1, 3), (2, 3), (3, 3)):
        yy = y - t + dy
        if yy >= 0:
            bild.setze(x + t // 2 + dx, yy, (120, 160, 255))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(24, 4, 20, 10, KACHEL)
        for x in (28, 34, 39):
            b.rechteck(x, 4, 1, 10, FUGE)
        for y in (8, 11):
            b.rechteck(24, y, 20, 1, FUGE)
        b.rechteck(23, 3, 22, 1, HELL)
        b.rechteck(12, 11, 12, 1, (170, 90, 30))  # Bank
        b.rechteck(13, 12, 1, 2, (120, 60, 20))
        b.rechteck(30, 9, 8, 4, (20, 8, 8))     # Feuerloch
    if f < AUS:
        for k in range(6):
            h = 1 + (f // 4 + k * 2) % 3
            bild.rechteck(31 + k, 13 - h, 1, h, (ORANGE, GELB, ROT)[(k + f // 4) % 3])
    else:
        for k in range(6):
            bild.setze(31 + k, 12, (200, 40, 0) if (f // 8 + k) % 3 else (110, 20, 0))


def extra(bild, f, leer):
    # die Katze oben auf dem Ofen
    bild.rechteck(36, 1, 7, 2, (255, 120, 20))
    bild.rechteck(35, 0, 3, 3, (255, 120, 20))
    bild.setze(36, 1, (120, 50, 0))
    if f >= 30:
        zzz(bild, 46, 5, f)
    if f >= 92:                                 # Opa sitzt auf der Bank
        z, farben = gestalt("opa")
        nickt = 1 if f >= 116 else 0
        bild.figur(17, 4 + nickt, z[:3], farben)
        bild.figur(17, 7, z[3:7], farben)
        bild.rechteck(14, 10, 4, 1, (90, 90, 100))
        bild.rechteck(14, 11, 1, 3, (90, 90, 100))
        if f >= 116:
            zzz(bild, 9, 6, f, 12)
    if f >= 168:
        _, farben = gestalt("hund")
        bild.rechteck(50, 11, 10, 3, farben["a"])
        bild.rechteck(48, 10, 4, 3, farben["a"])
        bild.setze(49, 11, (0, 0, 0))
        bild.rechteck(60, 12, 2, 1, farben["a"])
        zzz(bild, 53, 8, f, 20)


bilder = szene("kammer", [
    fig("opa", P(44, -6, **R), P(88, 18, **R), P(92, 18, **R)),
    fig("hund", P(128, 74, **L), P(156, 55, **L), P(168, 55, **L))],
    [eff("herz", 94, 20, 18, 0), eff("herz", 152, 18, 54, 2), eff("rauch", AUS, 24, 34, 9)], ende=250, hinten=hinten, extra=extra)
