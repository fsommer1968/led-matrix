"""Auf dem Türchen steht eine große 22. Da springen die beiden Zweien ins Wasser, sie bekommen Schnäbel und sind zwei Schwäne, doch sie schauen beide in dieselbe Richtung und sehen sich nicht. Endlich dreht der vordere sich um, sie schwimmen zueinander, und zwischen ihren Hälsen steht ein Herz."""
import math

from szene import szene
from _figurinen import zittern
from _form import mal
from _fundstuecke import SCHWAN, SCHWANF, ZWEI, malfest, see
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen, nacht, tuerchen, wird
from _stell import zu

NAME = "zwei_schwaene"
TITEL = "Die Zweiundzwanzig geht baden"
MODELL = "Opus 5.6"

STERNE = ((2, 1), (32, 5), (37, 1))
UFER = 34                                               # bis hier reicht das Wasser
A0, B0 = 43, 52                                         # linke Spalten der beiden Ziffern auf dem Türchen
# linke Spalte jedes Schwans; er ist 11 breit und schaut nach links
WEGA = ((34, A0), (52, 20), (72, 20), (104, 2), (176, 2), (196, 5))
WEGB = ((74, B0), (92, 22), (112, 22), (132, 20), (176, 20), (196, 17))
UM, HERZ, ENDE = 160, 198, 250


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE, boden=13)
    for b in (bild, leer):
        see(b, 0, UFER - 1, f if b is bild else 0)


def vogel(b, f, weg, los, wandel, um=999, versatz=0):
    """Erst eine Ziffer, dann im Wasser Zeile für Zeile ein Schwan."""
    x = round(wegpunkt(f, weg))
    if f < los:
        malfest(b, x + (zittern(f) if f > los - 14 else 0), 11, ZWEI, SCHWANF)
        return
    p = min(1, (f - los) / 18)
    y = 11 + p - (2 * math.sin(math.pi * p))
    if f < wandel:
        malfest(b, x, y, ZWEI, SCHWANF)
        return
    wiegt = 1 if (f + versatz) // 16 % 2 else 0
    if f < wandel + 20:
        wird(b, x + 5.5, 12, [z.ljust(11, ".") for z in ZWEI], SCHWAN, SCHWANF, (f - wandel) / 20)
    else:
        z = list(SCHWAN)
        if zu(f, 50, 12 + versatz) or f >= HERZ and (f // 12) % 3 == 0:
            z[1] = z[1].replace("k", "w")
        mal(b, x + 5.5, 12 + (wiegt if f < UM else 0), z, SCHWANF, f >= um)


def extra(bild, f, leer):
    tuerchen(bild, 41, 63, 0, 12)
    see(bild, 0, UFER - 1, f)
    vogel(bild, f, WEGA, 34, 54, UM)
    vogel(bild, f, WEGB, 74, 94, versatz=9)
    bild.rechteck(0, 14, UFER, 2, (30, 92, 190))        # der untere Rand der Schwäne liegt im Wasser
    for k in range(3):
        bild.rechteck((5 + 12 * k + f // 8) % (UFER - 3), 14 + k % 2, 3, 1, (120, 180, 240))
    if 138 <= f < UM - 2:                               # der hintere wartet und wundert sich
        herzchen(bild, 17, 1 + (f // 8) % 2)
    if f >= HERZ:
        if f >= HERZ + 8:
            herzchen(bild, 16, 6, (255, 60, 110) if (f // 9) % 2 else (255, 120, 160))
            for k, x in enumerate((6, 26)):             # und kleine Herzen steigen auf
                u = (f - HERZ + 14 * k) % 28
                if u < 20:
                    mal(bild, x + 0.5, 5 - u // 6, ["r.r", "rrr", ".r."], {"r": (255, 120, 160)})
        else:
            mal(bild, 16.5, 8, ["r.r", "rrr", ".r."], {"r": (255, 60, 110)})


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
