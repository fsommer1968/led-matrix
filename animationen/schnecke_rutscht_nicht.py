"""Auf dem spiegelglatten Berg steckt oben eine rote Fahne. Der Hase rennt links hinauf und rutscht wieder herunter, und er nimmt Anlauf und rutscht noch einmal herunter. Rechts kriecht die Schnecke ganz langsam Stück für Stück nach oben, denn sie klebt fest, und als er zum dritten Mal unten sitzt, ist sie schon bei der Fahne."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import anteil, mal
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu
from _wunderbeutel import seitenhase

NAME = "schnecke_rutscht_nicht"
TITEL = "Wer kommt auf den Eisberg?"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_H, EIS_D, SCHNEE = (52, 104, 196), (178, 222, 255), (255, 255, 255), (128, 184, 240), (240, 244, 255)
GIPFEL = 41
FAHNE = (255, 50, 70)
LAUF1, LAUF2, LAUF3 = 26, 84, 146                       # wann der Hase losrennt
OBEN, JUBEL, ENDE = 206, 214, 292
SCHNECKE = ["....hhhh..", "f.fhhddhh.", "b.bhdhhdh.", "bkbhdhdhh.", "bbbhhddhh.", ".bbbhhhhb.", "..bbbbbbbb"]


def hang(x):
    """Zeile der Bergoberfläche an der Spalte x."""
    d = abs(x - GIPFEL)
    return 7 if d <= 4 else min(14, 7 + (d - 4) * 0.42)


def berg(b):
    for x in range(64):
        y = round(hang(x))
        if y < 14:
            b.rechteck(x, y, 1, 14 - y, EIS)
            b.setze(x, y, EIS_H)
            b.setze(x, 13, EIS_D)
    for x, y in ((29, 12), (37, 10), (44, 11), (51, 12), (34, 13), (43, 13)):
        b.rechteck(x, y, 3, 1, EIS_H)


def schnecke(b, x, y, f):
    """Schnecke mit Kringelhaus, 10 breit und 7 hoch, schaut nach links."""
    z = list(SCHNECKE)
    if zu(f, 50, 20):
        z[3] = z[3].replace("k", "b")
    if (f // 9) % 2:
        z[6] = ".bbbbbbbb."
    mal(b, x, y, z, {"h": (255, 120, 90), "d": (190, 56, 70), "b": (255, 218, 120), "k": (24, 14, 40), "f": (150, 90, 60)})


def hase_ort(f):
    """Spalte vom Hasen: dreimal hinauf und jedes Mal wieder hinunter; liefert (x, rutscht gerade?, wie lange er schon sitzt)."""
    for t, weit in ((LAUF3, 26), (LAUF2, 26), (LAUF1, 24)):
        u = f - t
        if u >= 0:
            if u < 18:                                  # er rennt
                return 7 + (weit - 7) * u / 18, False, -1
            if u < 24:                                  # er zappelt auf der Stelle
                return weit + (u % 2), False, -2
            if u < 40:
                p = (u - 24) / 16
                return weit + (7 - weit) * p * p, True, -1
            return 7, False, u - 40
    return wegpunkt(f, ((2, -7), (20, 7))), False, -1


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        berg(b)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, (166, 186, 236))
    # die Fahne steckt oben
    bild.rechteck(GIPFEL - 3, 0, 1, 7, (255, 240, 220))
    for k in range(6):
        w = round(0.7 * math.sin(k * 0.9 - f * 0.3)) if k > 1 else 0
        bild.rechteck(GIPFEL - 4 - k, 1 + w, 1, 3, FAHNE)
    # die Schnecke kriecht rechts hinauf und klebt
    p = anteil(f, 6, OBEN)
    sx = 62 - (62 - GIPFEL - 5) * p
    sy = round(hang(sx)) - 1
    schnecke(bild, sx, sy, f)
    # der Hase
    x, rutscht, sitzt = hase_ort(f)
    y = round(hang(x)) - 1
    if x < 0:
        y = 13
    zappelt = sitzt == -2
    staunt = f >= OBEN
    seitenhase(bild, x, y - (1 if zappelt and f % 2 else 0), f, geht=f < 20 or zappelt or not rutscht and sitzt == -1)
    if rutscht:
        for k in range(3):
            bild.rechteck(round(x) + 7 + 3 * k, y - 1 - 2 * k, 3, 1, (235, 246, 255))
    if 0 <= sitzt < 14:                                 # Plumps: Schnee stiebt auf
        for s in (-1, 1):
            for k in range(3):
                bild.setze(x + s * (5 + k + sitzt * 0.3), 13 - (k + 1) * math.sin(math.pi * sitzt / 14), (255, 255, 255))
    if staunt and f < JUBEL + 34:
        ausruf(bild, 8, 0)
    if f >= JUBEL + 8:
        herzchen(bild, 57, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
