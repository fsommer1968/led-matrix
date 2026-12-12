"""Zwei Schneemänner warten auf Mitternacht. Beim Kuss fliegen die Möhrennasen davon, und ein Hase holt sie sich."""
import math

from basis import WEISS
from szene import L, P, R, blume, eff, fig, gestalt, szene, zwischen

NAME = "mitternachtskuss"
TITEL = "Der Mitternachtskuss"
MODELL = "Opus 5.5"

ZWOELF, KUSS, HASE = 96, 112, 160
UHR_X, UHR_Y = 56, 4


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        b.kreis(UHR_X, UHR_Y, 3, (200, 170, 80))


def extra(bild, f, leer):
    w = zwischen(f, 0, ZWOELF, -1.6, 0)                 # der Minutenzeiger läuft auf zwölf
    bild.linie(UHR_X, UHR_Y, round(UHR_X + 3 * math.sin(w)), round(UHR_Y - 3 * math.cos(w)), WEISS)
    bild.setze(UHR_X, UHR_Y - 1, (230, 230, 230))
    nah = round(zwischen(f, ZWOELF + 4, KUSS, 0, 9)) if f < KUSS + 40 else round(zwischen(f, KUSS + 40, KUSS + 56, 9, 3))
    nase = f < KUSS
    for links, x in ((False, 14 + nah), (True, 40 - nah)):
        z, farben = gestalt("schneemann")
        if not nase:
            z = [r.replace("o", ".") for r in z]
        if links:
            z[4] = z[4].replace("...wwww.o.", ".o.wwww...") if nase else z[4]
            z = [r[::-1] for r in z]
            z[4] = z[4].replace(".o.wwww...", "...wwww.o.") if nase else z[4]
        bild.figur(x, 2, z, farben)
    u = f - KUSS                                        # die Nasen fliegen
    for s, x0 in ((-1, 31), (1, 32)):
        if 0 <= u < 18:
            p = u / 17
            bild.rechteck(round(x0 + s * 14 * p), round(6 - 10 * p * (1 - p) * 2 + 7 * p), 2, 1, (255, 150, 0))
        elif u >= 18 and f < HASE + 30 + (0 if s < 0 else 26):
            bild.rechteck(x0 + s * 14, 13, 2, 1, (255, 150, 0))
    for t, x, y, farbe in ((ZWOELF, 10, 3, (255, 60, 60)), (ZWOELF + 8, 44, 2, (255, 210, 0)), (ZWOELF + 16, 48, 4, (60, 200, 255)), (KUSS + 30, 8, 3, (180, 80, 255)), (KUSS + 40, 46, 3, (60, 255, 120))):
        blume(bild, f, t, x, y, farbe, r=4)


bilder = szene("kammer", [fig("hase", P(HASE - 20, -8, **R), P(HASE, 16, **R), P(HASE + 4, 16, haltung="frisst", **R), P(HASE + 30, 16, haltung="frisst", **R), P(HASE + 40, 44, **R), P(HASE + 44, 46, haltung="frisst", **R), P(HASE + 60, 46, haltung="frisst", **R), P(HASE + 82, 72, **R))],
    [eff("herz", KUSS - 6, 18, 31, 0), eff("ausruf", KUSS + 2, 14, 20, 0), eff("ausruf", KUSS + 2, 14, 44, 0), eff("herz", KUSS + 30, 24, 31, 0)], ende=246, extra=extra, hinten=hinten)
