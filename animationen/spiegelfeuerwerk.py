"""Über dem spiegelglatten Eis steigt eine Rakete auf, und dieselbe bunte Blume öffnet sich auch unten im Eis. Der Fuchs springt darauf und erwischt sie nicht, springt der nächsten hinterher und schlittert über den ganzen See, bis er endlich nach oben schaut und das echte Feuerwerk entdeckt."""
import math

from szene import szene
from _form import zeichen
from _krimskrams import wegpunkt
from _neubau import WEISS, fuchs
from _setzkasten import herzchen
from _stell import mischen

NAME = "spiegelfeuerwerk"
TITEL = "Das Feuerwerk im Eis"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_H, UFER, UFER_D = (22, 32, 110), (52, 104, 196), (120, 176, 240), (238, 242, 255), (170, 188, 240)
#        Bild, Spalte, Farbe
FEUER = ((14, 32, (255, 100, 120)), (54, 32, (255, 214, 60)), (98, 52, (120, 240, 140)), (138, 22, (255, 130, 220)), (150, 34, (255, 214, 60)), (164, 12, (110, 220, 255)), (178, 28, (255, 110, 120)))
TAPPT, SPRINGT, LANDET, STEHT, SCHAUT, ENDE = 66, 104, 114, 134, 146, 210


MUSTER = (("...", ".x.", "..."), ("..x..", ".xxx.", "xxwxx", ".xxx.", "..x.."), ("x..x..x", ".x.x.x.", "..xxx..", "xxxwxxx", "..xxx..", ".x.x.x.", "x..x..x"), ("x..x..x", ".x...x.", ".......", "xx...xx", ".......", ".x...x.", "x..x..x"), ("x..x..x", ".......", ".......", "x.....x", ".......", ".......", "x..x..x"))


def blume(b, u, x, y, farbe):
    """Feuerwerksblume, höchstens 7 breit und 7 hoch, um (x, y); u = Bilder seit dem Platzen."""
    if 0 <= u < 36:
        m = MUSTER[0 if u < 3 else 1 if u < 7 else 2 if u < 24 else 3 if u < 30 else 4]
        h = len(m) // 2
        for r, zeile in enumerate(m):
            for q, c in enumerate(zeile):
                if c != ".":
                    b.setze(x + q - h, y + r - h, farbe if c == "x" else (255, 252, 220))


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 7, HIMMEL)
        e.rechteck(0, 7, 64, 1, UFER)                   # das andere Ufer
        e.rechteck(0, 8, 64, 8, EIS)
        for x, y, n in ((26, 9, 5), (50, 14, 7), (40, 15, 4)):
            e.rechteck(x, y, n, 1, EIS_H)
        for r, n in enumerate((14, 16, 17)):            # verschneites Ufer vorn links
            e.rechteck(0, 13 + r, n, 1, UFER if r < 2 else UFER_D)
    # jede Rakete steigt am Himmel und zugleich im Eis nach unten
    for k, (t, x, c) in enumerate(FEUER):
        u = f - t + 9
        if 0 <= u < 9:
            h = round(4 * u / 9)
            bild.setze(x, 6 - h, WEISS)
            bild.setze(x, 9 + h, mischen(EIS, WEISS, 0.8))
            continue
        u -= 9
        weg = k == 1 and TAPPT + 6 <= f                 # der Fuchs springt darauf, das Spiegelbild zittert weg
        blume(bild, u, x, 3, c)
        if not weg:
            blume(bild, u, x, 12, mischen(EIS, c, 0.85))
        elif f < TAPPT + 22:
            for q in range(3):                          # nur Ringe bleiben
                r = 2 + (f - TAPPT - 6) * 0.5 - 2 * q
                if r > 0:
                    for s in (-1, 1):
                        bild.setze(x + s * r, 12, EIS_H)
                        bild.setze(x + s * r * 0.7, 13, EIS_H)
                        bild.setze(x + s * r * 0.7, 11, EIS_H)
    # der Fuchs
    if f < SPRINGT:
        if f < TAPPT - 4:                               # er duckt sich und zielt auf die Blume im Eis
            fuchs(bild, 10 - (1 if f > TAPPT - 10 else 0), 13 + (1 if f > TAPPT - 10 else 0), f)
        elif f < TAPPT + 6:
            p = (f - TAPPT + 4) / 10
            fuchs(bild, 9 + 18 * p, 14 - 5 * math.sin(math.pi * p), f)
        else:
            x = wegpunkt(f, ((TAPPT + 10, 27), (TAPPT + 18, 20), (SPRINGT - 4, 20)))
            fuchs(bild, x, 14, f, geht=TAPPT + 10 <= f < TAPPT + 18)
        zeichen(bild, f, "ausruf", 24, 18, 21, 1, (255, 236, 90))
        zeichen(bild, f, "frage", TAPPT + 16, 20, 33, 0, (255, 236, 90))
    elif f < LANDET:                                    # Satz aufs Eis
        p = (f - SPRINGT) / (LANDET - SPRINGT)
        fuchs(bild, 20 + 17 * p, 14 - 4 * math.sin(math.pi * p), f)
    elif f < STEHT:                                     # und er schlittert über den See
        x = wegpunkt(f, ((LANDET, 37), (STEHT, 53)))
        fuchs(bild, x, 14, f, links=((f - LANDET) // 5) % 2 == 1, zu_=True)
        bild.rechteck(30, 15, round(x) - 30, 1, WEISS)
        for k in range(3):                              # Schwungstriche
            bild.rechteck(round(x) - 14 - 4 * k, 6 + 3 * k, 3, 1, WEISS)
    else:
        froh = f >= SCHAUT + 14
        fuchs(bild, 53, 14, f, links=True, froh=froh)
        zeichen(bild, f, "ausruf", SCHAUT, 14, 58, 0, (255, 236, 90))
        if froh:
            herzchen(bild, 57, 0 + (f // 10) % 2)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
