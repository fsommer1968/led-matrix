"""Alle Mäuse tanzen in bunten Kleidern, nur eine hat keines, da findet sie unter dem Christbaum ein goldenes Glöckchen und schlüpft hinein. Es klingt bei jedem Schritt, und alle tanzen nach ihrem Takt."""
import math

from szene import eff, szene
from _buehne import weich
from _form import mal, tannenbaum
from _pfad import pfad
from _stell import platzer, zimmer, zu

NAME = "glockenkleid"
TITEL = "Das Glockenkleid"
MODELL = "Opus 5.6"

WAND = (58, 30, 96)
NACKT = ["aa...aa", "aabbbaa", ".bkbkb.", ".bbpbb.", "..bbb..", "..bbb..", "..bbb..", "..b.b.."]
KLEID = ["aa...aa", "aabbbaa", ".bkbkb.", ".bbpbb.", "..ddd..", ".ddDdd.", "ddddddd", "..b.b.."]
GLOCKE = ["aa...aa", "aabbbaa", ".bkbkb.", ".bbpbb.", "..ggg..", ".ghggg.", ".ghggg.", "gghgggg", "ooooooo", "..b.b.."]
FARBEN = {"a": (255, 125, 165), "b": (188, 190, 212), "k": (10, 10, 20), "p": (255, 70, 110), "g": (255, 200, 40), "h": (255, 245, 170), "o": (205, 125, 20)}
KLEIDER = [((60, 140, 255), (190, 225, 255)), ((255, 70, 150), (255, 200, 225)), ((70, 210, 100), (215, 255, 200))]
PLAETZE = [36, 47, 58]
TAKT = 18
SIEHT, GEHT, HEBT, STUELPT, SITZT, KOMMT, MITTE, ENDE = 24, 34, 58, 72, 86, 92, 118, 204
WEG = [(0, 26, 13), (GEHT, 26, 13), (HEBT - 4, 16, 13), (KOMMT, 16, 13), (MITTE, 24, 13)]
GX = 14                                                 # hier liegt das Glöckchen


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (175, 105, 50), (112, 62, 30))
    for b in (bild, leer):
        tannenbaum(b, 5, 2, 13, stamm=False)
    for x, y, c in ((3, 6, (255, 70, 70)), (6, 9, (255, 215, 60))):
        bild.rechteck(x, y, 2, 2, c)


def glocke(bild, x, y):
    """Das Glöckchen allein, unterste Zeile bei y."""
    x, y = round(x), round(y)
    bild.setze(x, y - 5, FARBEN["o"])
    bild.rechteck(x - 1, y - 4, 3, 1, FARBEN["g"])
    bild.rechteck(x - 2, y - 3, 5, 2, FARBEN["g"])
    bild.rechteck(x - 1, y - 3, 1, 3, FARBEN["h"])
    bild.rechteck(x - 3, y - 1, 7, 1, FARBEN["g"])
    bild.rechteck(x - 3, y, 7, 1, FARBEN["o"])


def tanzt(f, n):
    """(dx, hoch) der Tänzerinnen: erst wiegen sie sich, dann hüpfen sie im Takt des Glöckchens."""
    if f >= MITTE + 10:
        u = (f - MITTE - 10) % TAKT
        return (1 if ((f - MITTE - 10) // TAKT + n) % 2 else -1), round(3 * math.sin(math.pi * u / TAKT))
    if f >= SITZT + 2:
        return 0, 0                                     # sie bleiben stehen und staunen
    return round(1.4 * math.sin(f * 0.17 + n * 2)), (f // 9 + n) % 2


def taenzerinnen(bild, f):
    for n, x in enumerate(PLAETZE):
        dx, hoch = tanzt(f, n)
        z = list(KLEID)
        if zu(f, 46, 8 + 11 * n) or f >= MITTE + 10 and (f // TAKT) % 2:
            z[2] = z[2].replace("k", "b")
        mal(bild, x + dx, 13 - hoch, z, {**FARBEN, "d": KLEIDER[n][0], "D": KLEIDER[n][1]})


def heldin(bild, f):
    x, y = pfad(f, WEG)
    if f < SITZT - 4:
        geht = GEHT <= f < HEBT - 4
        z = list(NACKT)
        if zu(f, 40, 4):
            z[2] = z[2].replace("k", "b")
        hoch = 1 if geht and (f // 4) % 2 else 0
        if f < STUELPT:
            mal(bild, x, 13 - hoch, z, FARBEN)
            if f < SIEHT + 10:                          # eine Träne kullert
                u = f % 20
                if u < 12:
                    bild.rechteck(round(x) + 2, 8 + u // 3, 1, 2, (110, 205, 255))
            if f < HEBT:
                glocke(bild, GX - 3, 13)
            else:                                       # sie stemmt es hoch über den Kopf
                p = weich(f, HEBT, STUELPT)
                glocke(bild, GX - 3 + 5 * p, 13 - 8 * p)
        else:                                           # und schlüpft von unten hinein
            p = weich(f, STUELPT, SITZT)
            mal(bild, x, 13, z, FARBEN)
            tief = 5 + 8 * p
            glocke(bild, x, tief)
        return
    hoch, dx = 0, 0
    if f < MITTE:
        hoch = round(3 * abs(math.sin((f - KOMMT) * math.pi / 9))) if f >= KOMMT else 0
    elif f >= MITTE + 10:
        dx, hoch = tanzt(f, 3)
    z = list(GLOCKE)
    if zu(f, 46) or f >= MITTE + 10 and (f // TAKT) % 2:
        z[2] = z[2].replace("k", "b")
    mal(bild, x + dx, 13 - hoch, z, FARBEN)
    if hoch == 0 and f >= KOMMT:                        # bim, bei jedem Schritt
        for s in (-1, 1):
            bild.rechteck(round(x) + dx + s * 6, 8, 1, 3, FARBEN["h"])


def extra(bild, f, leer):
    taenzerinnen(bild, f)
    heldin(bild, f)
    platzer(bild, f, SITZT - 4, 16, 8, FARBEN["h"], 8, 10)


NOTEN = [eff("note", MITTE + 12 + TAKT * k, 16, (30, 41, 52, 30, 41)[k], 1) for k in range(4)]
bilder = szene("kammer", [], [eff("ausruf", HEBT - 4, 10, 22, 1), eff("note", KOMMT + 4, 14, 26, 1), eff("ausruf", SITZT + 8, 16, 36, -1), eff("ausruf", SITZT + 10, 16, 47, -1), eff("ausruf", SITZT + 12, 16, 58, -1), *NOTEN], ende=ENDE, hinten=hinten, extra=extra)
