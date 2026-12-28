"""Eine Ente landet schwungvoll auf dem zugefrorenen Teich, kann nicht bremsen, dreht sich im Kreis und saust quer über das Eis mitten ins Schilf. Dort sitzt sie mit Sternchen um den Kopf, doch dann gefällt es ihr, und sie rutscht gleich noch einmal, diesmal auf dem Bauch."""
import math

from szene import szene
from _form import zeichen
from _gestalten import huepft
from _krimskrams import puffchen, wegpunkt
from _neubau import ENTEF, TAG, WEISS, ente
from _setzkasten import herzchen

NAME = "ente_eis"
TITEL = "Landung auf dem Eis"
MODELL = "Opus 5.6"

EIS, EIS_H, EIS_D, KRATZ = (168, 218, 250), (232, 246, 255), (128, 184, 236), (104, 160, 226)
HALM, HALM_D, KOLBEN = (214, 196, 96), (150, 150, 70), (150, 78, 50)
LANDET, IMSCHILF, SITZT, NOCHMAL, STEHT, ENDE = 40, 96, 116, 152, 184, 210
Y = 13


def hintergrund(b):
    b.rechteck(0, 0, 64, 9, TAG)
    b.rechteck(0, 9, 64, 1, (240, 244, 255))            # verschneites Ufer hinten
    b.rechteck(0, 10, 64, 6, EIS)
    b.rechteck(0, 10, 64, 1, EIS_D)
    for x, y, n in ((4, 12, 6), (20, 11, 5), (30, 14, 8), (44, 12, 5)):
        b.rechteck(x, y, n, 1, EIS_H)


def schilf(b, f, wackelt):
    for k, x in enumerate((49, 52, 54, 57, 59, 62)):
        hoch = (9, 11, 8, 12, 10, 11)[k]
        v = round(math.sin(f * 0.9 + k) * wackelt)
        for r in range(hoch):
            b.setze(x + round(v * r / hoch), 14 - r, HALM if k % 2 else HALM_D)
        if k in (1, 3, 5):                              # dicke braune Rohrkolben
            b.rechteck(x + v - (k == 3), 14 - hoch, 2, 3, KOLBEN)


def fliegt(b, x, y, f):
    """Von der Seite mit schlagendem Flügel, die Füße streckt sie schon nach vorn."""
    ente(b, x, y, f, sitzt=True)
    x, y, a, t = round(x), round(y), ENTEF["a"], ENTEF["t"]
    if (f // 3) % 2:
        for r, (u, n) in enumerate(((-4, 4), (-5, 4), (-6, 4), (-6, 3))):
            b.rechteck(x + u, y - 5 - r, n, 1, a if r < 3 else t)
    else:
        for r, (u, n) in enumerate(((-3, 4), (-4, 4), (-5, 3))):
            b.rechteck(x + u, y - 2 + r, n, 1, a if r < 2 else t)
    b.rechteck(x + 3, y, 3, 1, ENTEF["o"])


def extra(bild, f, leer):
    hintergrund(bild)
    hintergrund(leer)
    schilf(leer, 0, 0)
    x = wegpunkt(f, ((LANDET, 13), (IMSCHILF, 54))) if f < IMSCHILF else 54
    if LANDET <= f:                                     # zwei Kratzer im Eis zeigen den langen Weg
        ende = min(48, round(x))
        bild.rechteck(13, 12, ende - 13, 1, KRATZ)
        bild.rechteck(11, 14, ende - 11, 1, KRATZ)
    if f < LANDET:
        p = max(0, (f - 10) / (LANDET - 10))
        fliegt(bild, -9 + 22 * p, 6 + 7 * p * p, f)
    elif f < IMSCHILF:
        u = f - LANDET
        sicht = "rechts" if u < 10 else ("vorn", "links", "hinten", "rechts")[((u - 10) // 5) % 4]
        if u < 10:
            fliegt(bild, x, Y, 0)
        else:
            ente(bild, x, Y, f, sicht, augen="weit")
            if sicht in ("vorn", "hinten"):             # die Flügel rudern
                for s in (-1, 1):
                    bild.rechteck(round(x) + s * 5 - (s < 0) * 1, Y - 5 + (f // 3) % 2, 2, 2, ENTEF["a"])
            for k in range(3):                          # Eissplitter spritzen weg
                bild.setze(round(x) - 7 - (f * 2 + 5 * k) % 9, 12 - (f + 3 * k) % 4, WEISS)
        zeichen(bild, f, "ausruf", LANDET + 2, 26, round(x) + 8, 0, (255, 60, 80))
    elif f < NOCHMAL:
        if f >= SITZT:
            ente(bild, 45, Y, f, "vorn", sitzt=False)
            for k in range(3):                          # Sternchen kreisen um den Kopf
                w = f * 0.3 + k * 2.1
                sx, sy = 45 + 6 * math.cos(w), 3 + 1.2 * math.sin(w)
                for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)) if math.sin(w) > -0.2 else ((0, 0),):
                    bild.setze(round(sx) + dx, round(sy) - 1 + dy, (255, 226, 60))
    else:
        bx = wegpunkt(f, ((NOCHMAL + 6, 45), (STEHT, 14)))
        if f < STEHT + 2:
            ente(bild, bx, Y + 1, f, "links", sitzt=True, froh=True)
            for k in range(3):
                if NOCHMAL + 8 < f < STEHT - 4:
                    bild.rechteck(round(bx) + 8 + 4 * k, 8 + 2 * k, 3, 1, WEISS)
        else:
            ente(bild, bx, Y - huepft(f, 2, 7), f, "links", froh=True)
            herzchen(bild, 5, 0)
    schilf(bild, f, 3 if IMSCHILF - 2 <= f < SITZT else 1.4 if SITZT <= f < SITZT + 10 else 0)
    if IMSCHILF <= f < SITZT:                           # Federn und Schilfflocken fliegen auf
        puffchen(bild, 54, 9, f - IMSCHILF, (255, 250, 240), 11, 18)
        for k in range(5):
            u = f - IMSCHILF
            bild.setze(46 + 4 * k, 6 + ((k * 3) % 5) - u // 4 % 5, ENTEF["r"] if k % 2 else WEISS)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
