"""Der Fuchs läuft mit dem Hasen um die Wette um die große Tanne, doch wo er auch ankommt, sitzt der Hase schon da. Bis hinter dem Stamm ein zweiter, ganz gleicher Hase hervorkommt und beide fröhlich davonhoppeln."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "hasenwette"
TITEL = "Der Wettlauf um die Tanne"
MODELL = "Opus 5.5"

TX = 32                                             # Mitte der Tanne
NADEL, SCHNEE = (0, 90, 20), (240, 245, 255)
HASE, HF = gestalt("hase", "steht")
SATZ = [gestalt("hase", "satz", k)[0] for k in range(2)]
FUCHS, FF = gestalt("fuchs", "steht")
LAUF = [gestalt("fuchs", "geht", k)[0] for k in range(2)]
TRAURIG, _ = gestalt("fuchs", "traurig")
VERSTECK = 28                                       # hinter der Tanne
# Wege (Bild, x der linken Kante): der Fuchs läuft hin und her, ein zweiter Hase wartet schon am anderen Ende
FUCHS_WEG = [(0, 9), (30, 9), (80, 40), (105, 40), (155, 9), (240, 9)]
HASE1 = [(0, 0, 0), (36, 0, 0), (39, 2, 0), (44, 0, 0), (212, 0, 0), (228, -12, 0)]  # tut nur so, als liefe er los
HASE2 = [(0, VERSTECK, 0), (36, VERSTECK, 0), (56, 56, 0), (212, 56, 0), (226, 66, 0)]  # wartet am Ziel


def tanne(b):
    for y in range(13):
        w = min(8, 2 + round(y * 0.7)) if y else 1
        b.rechteck(TX - w, y, 2 * w, 1, NADEL)
        if y in (3, 7, 11):                         # Schnee auf den Zweigen
            b.rechteck(TX - w, y, 2 * w, 1, SCHNEE)
    b.setze(TX - 1, 0, SCHNEE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
    tanne(leer)


def hase(bild, f, weg):
    x, _ = pfad(f, weg)
    vx = pfad(f + 1, weg)[0] - x
    if abs(vx) > 0.01:                              # hoppelt in kleinen Sätzen
        u = f % 8
        bild.figur(round(x) - 1, 8 - round(2 * math.sin(math.pi * u / 8)), SATZ[(f // 4) % 2], HF, spiegeln=vx < 0)
        return
    links = x > TX                                  # schaut zur Mitte
    bild.figur(round(x), 5, HASE, HF, spiegeln=links)


def fuchs(bild, f):
    x, _ = pfad(f, [(t, x, 0) for t, x in FUCHS_WEG])
    vx = pfad(f + 1, [(t, x, 0) for t, x in FUCHS_WEG])[0] - x
    if abs(vx) > 0.01:
        bild.figur(round(x), 6, LAUF[(f // 4) % 2], FF, spiegeln=vx < 0)
    elif f >= 212:
        bild.figur(round(x), 6, TRAURIG, FF)
    else:
        links = (f < 30) or (155 <= f < 176)
        bild.figur(round(x), 6, FUCHS, FF, spiegeln=links)


def extra(bild, f, leer):
    fuchs(bild, f)
    hase(bild, f, HASE1)
    hase(bild, f, HASE2)
    tanne(bild)


bilder = szene("kammer", [],
    [eff("ausruf", 14, 14, 17, 0), eff("frage", 82, 20, 47, 0), eff("ausruf", 158, 14, 17, 0),
     eff("frage", 180, 14, 17, 0), eff("ausruf", 196, 14, 17, 0)],
    ende=240, hinten=hinten, extra=extra)
