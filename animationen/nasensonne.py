"""Maus und Hase sitzen in der dunklen Nacht auf dem Hügel und warten auf die Sonne. Da geht dahinter etwas Rotes auf, rund und leuchtend, und sie jubeln, doch als es hell wird, ist es die Nase vom Rentier, das hinter dem Hügel steht und verlegen lacht, und daneben geht die richtige Sonne auf."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import RENKOPF, RENKOPFF, himmelsfarbe, sonnengesicht
from _raffen import gerafft
from _setzkasten import herzchen
from _spielkiste import haeschen
from _stell import mischen

NAME = "nasensonne"
TITEL = "Die falsche Sonne"
MODELL = "Opus 5.6"

NACHT = (12, 18, 70)
HIMMEL = (NACHT, (52, 44, 130), (190, 90, 130), (255, 170, 130), (120, 196, 255))
SCHNEE = ((70, 88, 170), (120, 120, 200), (230, 190, 220), (255, 230, 220), (244, 248, 255))
STERNE = ((5, 2), (24, 4), (29, 1), (34, 4), (50, 2), (59, 6))
RX = 38                                                 # Mitte des Rentiers
AUF, OBEN, JUBEL, HELL, TAG, SIEHT, SONNE, DA, ENDE = 34, 70, 74, 104, 148, 140, 152, 190, 254


def boden(x):
    """Oberste Zeile des Hügels an der Spalte x."""
    return round(13 - 3.4 * math.exp(-((x - 14) / 13.0) ** 2) - 1.2 * math.exp(-((x - 40) / 12.0) ** 2))


def hinten(bild, f, leer):
    p = (f - HELL) / (TAG - HELL)
    if f > ENDE - 32:                                   # am Ende wird es wieder Nacht
        p = (ENDE - 8 - f) / 24
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, himmelsfarbe(HIMMEL, p))
        if p < 0.4:
            for x, y in STERNE:
                b.setze(x, y, (190, 200, 250) if p < 0.2 else (120, 110, 190))


def extra(bild, f, leer):
    p = min(1, max(0, (f - HELL) / (TAG - HELL)))
    if f > ENDE - 32:
        p = min(p, max(0, (ENDE - 8 - f) / 24))
    grund = himmelsfarbe(HIMMEL, p)
    hub = weich(f, AUF, OBEN)
    weg = weich(f, ENDE - 34, ENDE - 12)
    y = 22 - 11 * hub + 12 * weg                        # unterste Zeile des Rentierkopfs
    # die richtige Sonne
    if f >= SONNE:
        sonnengesicht(bild, 56, 19 - 14 * weich(f, SONNE, DA) + 15 * weg, f, f % 60 < 4)
    # im Dunkeln sieht man nur die Nase mit ihrem Schein
    da = round(min(1, max(0, (p - 0.2) * 2)) * 5) / 5
    if p < 0.5 and hub > 0.3:
        for r, a in ((6.5, 0.14), (4.6, 0.3)):
            scheibe(bild, RX, y - 2, r + (0.4 if (f // 8) % 2 else 0), mischen(grund, (255, 60, 50), a))
    if da > 0:
        z = list(RENKOPF)
        froh = f >= SIEHT + 20 and (f // 12) % 3 == 0 or f % 60 in (20, 21, 22)
        if froh:
            z[3], z[4] = "..eebbbbbbbee..", "....llbbbll...."
        mal(bild, RX + 0.5, round(y), z, {c: mischen(grund, v, da) for c, v in RENKOPFF.items()})
    scheibe(bild, RX, round(y) - 2, 2.3, (255, 44, 50))
    bild.setze(RX - 1, round(y) - 3, (255, 200, 190))
    # der Hügel davor
    s, d = himmelsfarbe(SCHNEE, p), himmelsfarbe([mischen(c, (60, 80, 170), 0.35) for c in SCHNEE], p)
    for b in (bild, leer):
        for x in range(64):
            b.rechteck(x, boden(x), 1, 1, s)
            b.rechteck(x, boden(x) + 1, 1, 16 - boden(x), d)
    # Maus und Hase
    jubel = JUBEL <= f < HELL + 10 or f >= DA
    for n, x in enumerate((10, 19)):
        h = huepft(f, 1, 9, 4 * n) if jubel else 0
        if n == 0:
            maus(bild, x, boden(x) - 1 - h, f, zu_=jubel and (f // 9) % 2 == 0, schal=(255, 214, 60))
        else:
            haeschen(bild, x, boden(x) - 1 - h, f, froh=jubel, versatz=7)
    if SIEHT <= f < SIEHT + 16:
        ausruf(bild, 4, 1, (220, 40, 60))
    if f >= DA + 8 and f < ENDE - 32:
        herzchen(bild, 27, 2 + (f // 10) % 2, (255, 50, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
