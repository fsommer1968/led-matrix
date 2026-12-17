"""Zwei Huskys sind an denselben Schlitten gespannt, doch jeder zieht stur in die entgegengesetzte Richtung, und der Schlitten ruckt nur hin und her. Erst als ein Hase über sie hinweghoppelt, drehen sich beide um und sausen gemeinsam mit dem Schlitten hinter ihm her."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "huskytauziehen"
TITEL = "Tauziehen am Schlitten"
MODELL = "Opus 5.5"

SEIL = (150, 150, 165)
HASE_DA, AUF_SCHLITTEN, DREHT, WEG = 138, 160, 168, 186    # Hase landet, steht auf dem Schlitten, Husky dreht sich, alle los
# Ruckeln: (Bild, Versatz) – mal gewinnt der eine, mal der andere
RUCK = [(0, 0), (18, 0), (21, 2), (32, 2), (35, -2), (44, -2), (47, 1), (54, 1), (57, -3), (68, -3), (71, 2), (78, 2),
        (81, -1), (90, -1), (93, 3), (102, 3), (105, -2), (114, -2), (117, 1), (126, 1), (129, 0)]
# Sprünge des Hasen: (Bild, linke Kante, Fußzeile, Höhe des Satzes dorthin) der Landepunkte
HASE = [(118, -12, 12, 0), (HASE_DA, 15, 12, 7), (148, 15, 12, 0), (AUF_SCHLITTEN, 28, 8, 6), (172, 28, 8, 0),
        (194, 70, 12, 6)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def versatz(f):
    return round(pfad(f, [(t, d, 0) for t, d in RUCK])[0])


def hase(bild, f):
    if f < HASE[0][0]:
        return
    for (t0, x0, y0, _), (t1, x1, y1, bogen) in zip(HASE, HASE[1:]):
        if f < t1:
            p = (f - t0) / (t1 - t0)
            if x0 == x1:                                # kurze Pause
                zeilen = gestalt("hase", "steht")[0]
                x, y = x0, y0
            else:                                       # Satz im Bogen
                zeilen = gestalt("hase", "satz", 0 if p < 0.5 else 1)[0]
                x, y = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p - bogen * math.sin(math.pi * p)
            bild.figur(round(x), round(y) - len(zeilen) + 1, zeilen, gestalt("hase")[1])
            return


def extra(bild, f, leer):
    if f < WEG:
        d = versatz(f)
        rechts, schlitten, links = 48 + d, 26 + d, 6 + d
        zieht = f < HASE_DA
    else:                                               # beide jagen nach rechts davon, der Schlitten hinterher
        u = f - WEG
        rechts = 48 + round(u * 1.2 + u * u * 0.03)
        schlitten, links = rechts - 22, rechts - 34
        zieht = True
    k = (f // 3) % 2 if zieht else 0
    haltung = "geht" if zieht else "steht"
    bild.rechteck(links + 8, 10, schlitten - links - 8, 1, SEIL)
    bild.rechteck(schlitten + 11, 10, rechts - schlitten - 11, 1, SEIL)
    zeilen, farben = gestalt("schlitten")
    bild.figur(schlitten, 9, zeilen[2:], farben)        # ohne Rückenlehne
    bild.figur(rechts, 7, *gestalt("husky", haltung, k))
    bild.figur(links, 7, *gestalt("husky_dunkel", haltung, k), spiegeln=f < DREHT)
    hase(bild, f)


bilder = szene("kammer", [],
    [eff("ausruf", HASE_DA + 2, 14, 9, 1), eff("ausruf", AUF_SCHLITTEN, 14, 52, 1)],
    ende=240, extra=extra, hinten=hinten)
