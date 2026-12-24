"""Die Maus pustet einen Luftballon auf und lässt ihn los, und er zischt in wilden Kringeln über den Himmel. Das will der Bär auch, er pustet und pustet, bis der Ballon riesig ist, doch er vergisst loszulassen, und nun zischt er selbst in Kringeln durch die Nacht und plumpst in den Schnee."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import scheibe, weich
from _form import mal
from _gestalten import huepft, maus
from _kramladen import benommen
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF, baerchen
from _setzkasten import nacht
from _werkbank import gedreht

NAME = "zischballon"
TITEL = "Pffffft"
MODELL = "Opus 5.6"

GRUEN, BLAU = (110, 230, 110), (70, 170, 255)
SPUR = ((255, 214, 60), (255, 130, 200), (120, 240, 150), (110, 200, 255))
MX, BX = 6, 52
PUSTET1, LOS1, SCHLAPP, PUSTET2, LOS2, PLUMPS, ENDE = 12, 46, 98, 108, 148, 206, 254


def hinten(bild, f, leer):
    nacht(bild, leer, ((3, 4), (24, 1), (36, 6), (47, 2), (61, 5)))


def bahn1(p):
    """Kringel des grünen Ballons von links nach rechts über den Himmel."""
    a = 2 * math.pi * 3 * p
    return 17 + 31 * p + 6 * math.sin(a), 6 - 3.2 * math.sin(a + 0.6) * min(1, 6 * (1 - p)) - 2 * p


def bahn2(p):
    """Der Bär zischt von rechts nach links und wieder in die Mitte."""
    a = 2 * math.pi * 3 * p
    return 46 - 19 * math.sin(p * math.pi * 0.72) + 5 * math.sin(a), 7 - 2.6 * math.sin(a * 0.98 + 0.3)


def ballon(b, x, y, r, farbe, zipfel=None):
    """Luftballon mit Glanzpunkt; zipfel = Richtung, in die sein Mundstück zeigt."""
    scheibe(b, x, y, r, farbe)
    if r > 1.6:
        b.setze(round(x) - 1, round(y - r * 0.5), (255, 255, 255))
    if zipfel is not None:
        for q in (0.9, 1.7):
            b.setze(x + (r + q) * math.cos(zipfel), y + (r + q) * math.sin(zipfel), farbe)


def spur(b, f, t0, t1, bahn, n=26):
    """Bunte Luftwölkchen bleiben kurz hinter ihm stehen."""
    for q in range(t0, min(f - 1, t1)):
        alt = f - q
        if q % 2 == 0 and alt < n:
            x, y = bahn((q - t0) / (t1 - t0))
            c = SPUR[(q // 2) % 4]
            b.setze(x, y, c if alt < n * 0.6 else tuple(v * 3 // 4 for v in c))


def extra(bild, f, leer):
    # erst die Maus: pusten, loslassen
    lacht = LOS1 + 4 <= f < SCHLAPP or f >= PLUMPS + 8
    maus(bild, MX, 13 - (huepft(f, 2, 10) if lacht else 0), f, zu_=lacht and (f // 10) % 2 == 0)
    if PUSTET1 <= f < LOS1:
        p = weich(f, PUSTET1, LOS1 - 4)
        r = 1.3 + 2.1 * p + (0.3 if (f // 6) % 2 and PUSTET1 < f < LOS1 - 6 else 0)
        ballon(bild, MX + 5 + r, 11 - r * 0.75, r, GRUEN, math.pi * 0.85)
    elif LOS1 <= f < SCHLAPP:
        p = (f - LOS1) / (SCHLAPP - LOS1)
        spur(bild, f, LOS1, SCHLAPP, bahn1)
        x, y = bahn1(p)
        x0, y0 = bahn1(max(0, p - 0.02))
        ballon(bild, x, y, 3.3 - 2.3 * p, GRUEN, math.atan2(y0 - y, x0 - x))
    # dann der Bär: er pustet einen riesigen Ballon auf und hält ihn fest
    if f < LOS2:
        pustet = PUSTET2 <= f < LOS2
        baerchen(bild, BX, 13, f, staunt=LOS1 + 6 <= f < SCHLAPP - 6 or pustet and (f // 7) % 2 == 0, froh=SCHLAPP <= f < PUSTET2)
        if SCHLAPP - 2 <= f < PUSTET2 - 2:              # der leere grüne Ballon hängt ihm auf dem Kopf
            y = min(6, 2 + (f - SCHLAPP + 2))
            mal(bild, BX + 0.5, y, ["rrr", "rr."], {"r": GRUEN})
        if f >= PUSTET2 + 2 and pustet:
            p = weich(f, PUSTET2 + 2, LOS2 - 8)
            r = 1.3 + 3.9 * p + (0.4 if (f // 7) % 2 and f < LOS2 - 10 else 0)
            ballon(bild, BX - 5 - r, 10.5 - r * 0.8, r, BLAU, math.pi * 0.2)
    elif f < PLUMPS:
        p = (f - LOS2) / (PLUMPS - LOS2)
        spur(bild, f, LOS2, PLUMPS, bahn2, 34)
        x, y = bahn2(p)
        x1, y1 = bahn2(min(1, p + 0.03))
        w = math.atan2(y1 - y, x1 - x)
        r = 3.4 - 2.4 * p
        bx, by = x + (3.6 + r) * math.cos(w), y + (3.6 + r) * math.sin(w) * 0.6
        ballon(bild, bx, min(11, max(r, by)), r, BLAU)
        gedreht(bild, x, max(4, min(9, y)), BAERCHEN[:2] + ["bwbbbwb", "bbnknbb", ".bkkkb."] + BAERCHEN[5:], {**BCF, "w": (255, 255, 255)}, ((f - LOS2) // 5) * math.pi / 2)
    else:                                               # plumps, in den Schnee
        u = f - PLUMPS
        x = bahn2(1)[0]
        y = 13 if u > 5 else 9 + u * 0.8
        baerchen(bild, x, y, f, zu_=u < 14, froh=u >= 24)
        mal(bild, x + 8, min(13, 8 + u), ["bb.", "bbb"], {"b": BLAU})        # der leere Ballon fällt daneben
        for k in range(8):
            q = u - 4 - k % 2
            if 0 <= q < 10:
                bild.setze(x + (5 + k // 2 + q * 0.5) * (1 if k % 2 else -1), 13 - q * (9 - q) / (5 + 2 * k), (255, 255, 255))
        if 6 <= u < 30:
            benommen(bild, f, round(x), 3)
        elif u >= 30:
            herz(bild, 18, 3 + (f // 10) % 2, gross=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
