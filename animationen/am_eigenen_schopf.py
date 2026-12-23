"""Der kleine Bär steckt bis zum Hals im tiefen Schnee, und die Maus zieht vergeblich an ihm, da packt er sich an den eigenen Ohren und zieht sich selbst heraus, Stück für Stück, und noch weiter, bis er in der Luft schwebt. Die Maus macht es ihm nach, und sie schweben nebeneinander, bis er ihr zuwinkt und dabei loslässt, und plumps, steckt er wieder im Schnee."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import mal
from _gestalten import MAUS, MF, maus
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _stell import zu
from _truhe import MAUSVORN, MVF
from _werkbank import gedreht

NAME = "am_eigenen_schopf"
TITEL = "Am eigenen Schopf herausgezogen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (46, 72, 176), (240, 246, 255), (186, 204, 246)
KOMMT, ZIEHT, PLUMPS, SITZT, IDEE, PACKT, FREI, OBEN, MAUS_PACKT, MAUS_OBEN, WINKT, FAELLT, STECKT, ENDE = 14, 20, 46, 56, 62, 72, 96, 118, 126, 148, 196, 206, 214, 254
BX, GRUND = 36, 11


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, GRUND, HIMMEL)
    for x, y in ((5, 2), (58, 4), (25, 1)):
        bild.setze(x, y, (150, 170, 240))
    for b in (bild, leer):
        b.rechteck(0, GRUND, 64, 16 - GRUND, SCHNEE)
        b.rechteck(0, 14, 64, 2, SCHATTEN)


def baer(b, x, y, f, haelt=False, winkt=False, schreck=False, froh=False):
    z = list(BAERCHEN)
    if zu(f, 50, 12) or froh and (f // 10) % 2:
        z[2] = "bobbbob"
    if schreck:
        z[4] = ".bkkkb."
    mal(b, x + 0.5, y, z, BCF)
    x, y = round(x), round(y)
    if haelt:                                           # beide Pfoten an den Ohren
        for s in (-1, 1) if not winkt else (-1,):
            b.rechteck(x + 4 * s, y - 6, 1, 5, BCF["b"])
            b.setze(x + 3 * s, y - 7, BCF["o"])
            b.setze(x + 4 * s, y - 7, BCF["o"])
    if winkt:
        h = (f // 3) % 2
        b.setze(x + 4, y - 3, BCF["b"])
        b.setze(x + 5, y - 4, BCF["b"])
        b.setze(x + 5 + h, y - 5, BCF["o"])


def extra(bild, f, leer):
    # der kleine Bär
    if f < PACKT:
        bx, by = BX, 14
        if ZIEHT <= f < PLUMPS:
            by -= 1 if (f - ZIEHT) % 9 < 4 else 0
    elif f < FAELLT:
        p = 0
        for k in range(4):                              # in vier Zügen aus dem Schnee und immer höher
            p += weich(f, PACKT + 4 + 11 * k, PACKT + 11 + 11 * k)
        by = 14 - 1.75 * p
        if f > OBEN:
            by = 7 + round(0.5 + 0.5 * math.sin((f - OBEN) * 0.18))
        bx = BX + 10 * weich(f, MAUS_OBEN, WINKT - 4)
    else:
        u = (f - FAELLT) / (STECKT - FAELLT)
        bx, by = BX + 10, 7 + 7 * min(1, u) ** 2
    haelt = PACKT <= f < FAELLT
    baer(bild, bx, by, f, haelt=haelt, winkt=WINKT <= f < FAELLT, schreck=FAELLT <= f < STECKT + 12, froh=OBEN < f < WINKT)
    # das Loch im Schnee und der Schnee davor
    loch = BX if f < FAELLT else BX + 10
    bild.rechteck(0, GRUND, 64, 16 - GRUND, SCHNEE)
    bild.rechteck(0, 14, 64, 2, SCHATTEN)
    if f >= FREI - 6:
        bild.rechteck(BX - 3, GRUND, 7, 2, (120, 146, 216))
        bild.rechteck(BX - 2, GRUND + 2, 5, 1, (120, 146, 216))
    if f < FREI - 6 or f >= STECKT:                     # Schneerand um seinen Hals
        bild.setze(loch - 4, GRUND, SCHATTEN)
        bild.setze(loch + 4, GRUND, SCHATTEN)
    for t, x in ((FREI - 6, BX), (STECKT - 1, BX + 10)):
        u = f - t
        if 0 <= u < 12:
            for k in range(8):
                w = math.pi * (k + 0.5) / 8
                bild.setze(x + (3 + 0.6 * u) * math.cos(w), GRUND - 5 * math.sin(w) * math.sin(math.pi * u / 12), (255, 255, 255))
    if FREI <= f < FREI + 30:                           # Schnee rieselt von den Füßen
        for k in range(3):
            u = (f + 5 * k) % 12
            if by + u * 0.6 < GRUND:
                bild.setze(bx - 2 + 2 * k, by + 1 + u * 0.5, (255, 255, 255))
    # die Maus
    if f < KOMMT:
        maus(bild, -6 + 34 * weich(f, 0, KOMMT), 10 - (f // 4) % 2, f)
    elif f < PLUMPS:                                    # sie zieht an seinem Ohr
        ruck = (f - ZIEHT) % 9 < 4 if f >= ZIEHT else False
        maus(bild, 28 - (1 if ruck else 0), 10, f, zu_=ruck)
        if ruck:
            bild.setze(31, 8, MF["b"])
            bild.setze(32, 7, MF["b"])
    elif f < SITZT:
        u = (f - PLUMPS) / (SITZT - PLUMPS)
        gedreht(bild, 28 - 14 * u, 7.5 - 4 * math.sin(math.pi * u), MAUS, MF, -2 * math.pi * u)
    elif f < MAUS_PACKT:
        maus(bild, 14, 10, f)
    else:
        p = sum(weich(f, MAUS_PACKT + 3 + 7 * k, MAUS_PACKT + 8 + 7 * k) for k in range(3)) / 3
        my = 10 - 4 * p
        if f > MAUS_OBEN:
            my = 6 + round(0.7 * math.sin((f - MAUS_OBEN) * 0.18 + 2))
        mx = 14 + 14 * weich(f, MAUS_OBEN, WINKT - 4)
        froh = f >= STECKT
        z = list(MAUSVORN)
        if zu(f, 44, 6) or froh and (f // 8) % 2:
            z[2] = "bbbbb"
        mal(bild, mx + 0.5, my, z, MVF)
        x, y = round(mx), round(my)
        for s in (-1, 1):                               # Pfoten an den Ohren
            bild.rechteck(x + 3 * s, y - 4, 1, 4, MVF["b"])
            bild.setze(x + 3 * s, y - 5, MVF["b"])
    if IDEE <= f < PACKT + 2:
        ausruf(bild, 42, 2)
    if FREI + 6 <= f < MAUS_PACKT - 2:
        ausruf(bild, 14, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
