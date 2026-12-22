"""Vor dem riesigen Vollmond ziehen die Rentiere mit dem Schlitten vorbei, doch der Sitz ist leer, und gleich darauf rennt der Weihnachtsmann hinterher. Er ist schon ganz außer Atem, da kommt das ganze Gespann im Rückwärtsgang zurück und sammelt ihn ein."""
from szene import eff, gestalt, szene
from _buehne import scheibe, weich

NAME = "chef_vergessen"
TITEL = "Den Chef vergessen"
MODELL = "Opus 5.6"

NACHT, MOND, KRATER, WOLKE, WOLKE_D = (10, 16, 66), (255, 236, 170), (240, 212, 130), (200, 212, 245), (130, 148, 210)
S = {"r": (215, 20, 35), "g": (255, 190, 40), "k": (90, 90, 130), "b": (40, 110, 220), "p": (225, 60, 170), "s": (30, 150, 70)}
SCHLITTEN = ["ppp..........", "pppbbb.......", "pppbbbss....r", "rrrrrrrr...rr", "rggggggrrrrr.", ".rrrrrrrrrr..", "..k.....k...k", ".kkkkkkkkkkk."]
RENTIER = {"a": (150, 95, 40), "b": (120, 66, 30), "c": (255, 255, 255), "d": (255, 30, 40), "e": (255, 255, 255), "f": (255, 0, 0), "g": (255, 190, 0)}
LEINE = (170, 40, 50)
FAHRT1, RENNT, STEHT, KOMMT, HAELT, STEIGT, SITZT, AB, ENDE = 2, 56, 84, 96, 128, 136, 150, 158, 200


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x, y in ((3, 3), (60, 2)):
            b.setze(x, y, (240, 240, 200))
        scheibe(b, 32, 17, 21.5, MOND)
        scheibe(b, 22, 6, 1.6, KRATER)
        scheibe(b, 41, 4, 2.1, KRATER)
        b.rechteck(0, 14, 64, 1, WOLKE)
        for x, w in ((2, 8), (18, 6), (33, 9), (52, 8)):
            b.rechteck(x, 13, w, 1, WOLKE)
        b.rechteck(0, 15, 64, 1, WOLKE_D)


def gespann(bild, f, x, y, chef):
    """Zwei Rentiere vor dem Schlitten; x = hinteres Ende des Schlittens."""
    bild.figur(x, y - 7, SCHLITTEN, S)
    if chef:
        wm, c = gestalt("weihnachtsmann", "jubelt")
        bild.figur(x + 4, y - 10, wm[:8], c)
        bild.figur(x, y - 4, SCHLITTEN[3:], S)
    for k in range(2):
        z, _ = gestalt("rentier", "geht", (f // 5 + k) % 2)
        bild.figur(x + 16 + 13 * k, y - 9, z, RENTIER)
        bild.rechteck(x + 13 + 13 * k, y - 4, 4, 1, LEINE)


def chef(bild, f):
    if not RENNT <= f < SITZT:
        return
    if f < STEHT:
        x, y = -6 + 20 * (f - RENNT) / (STEHT - RENNT), 13 - (f // 3) % 2
    elif f < STEIGT:
        x, y = 14, 13
    else:                                               # hopp, in den Schlitten
        p = (f - STEIGT) / (SITZT - STEIGT)
        x, y = 14 + 16 * p, 13 - 1 * p - 10 * p * (1 - p)
    if f < STEHT:
        z, c = gestalt("weihnachtsmann", "geht", (f // 3) % 2)
    elif f < HAELT - 14 or f >= STEIGT:
        z, c = gestalt("weihnachtsmann", "steht")
    else:
        z, c = gestalt("weihnachtsmann", "jubelt", 0)
    keucht = 1 if STEHT <= f < HAELT - 14 and (f // 6) % 2 else 0
    bild.figur(round(x) - 4, round(y) - len(z) + 1 + keucht, z[:len(z) - keucht], c)
    if STEHT <= f < HAELT - 14:                         # er ist ganz außer Atem
        u = (f - STEHT) % 12
        bild.rechteck(19 + u // 2, 6 - u // 6, 2, 2, (255, 255, 255))


def extra(bild, f, leer):
    if FAHRT1 <= f < RENNT + 4:                         # der leere Schlitten fährt davon
        x = -44 + 110 * (f - FAHRT1) / (RENNT + 4 - FAHRT1)
        gespann(bild, f, round(x), 12, False)
    if f >= KOMMT:                                      # und kommt im Rückwärtsgang zurück
        x = 66 - 43 * weich(f, KOMMT, HAELT) + 46 * (max(0, f - AB) / (ENDE - 4 - AB)) ** 1.4
        gespann(bild, f if f < HAELT or f > AB else HAELT, round(x), 12, f >= SITZT)
    chef(bild, f)


bilder = szene("kammer", [], [eff("ausruf", RENNT + 8, 18, 16, 1), eff("herz", SITZT + 2, 20, 18, 4)], ende=ENDE, hinten=hinten, extra=extra)
