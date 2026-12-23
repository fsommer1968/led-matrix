"""Vom Teller mit den frischen Keksen zieht eine rosa Duftfahne durch die Luft bis zur Nase des kleinen Bären, der hebt vom Boden ab und schwebt selig daran entlang, und die Maus gleich hinterher. Da setzt der Hase die Haube auf den Teller, und beide plumpsen in den Schnee, er hebt sie wieder hoch, und schon schweben sie weiter bis zum Keks."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, weich
from _figurinen import hase
from _form import mal
from _fundgrube import duftband, kleinkeks
from _gestalten import MAUS, MF
from _kramladen import benommen
from _raffen import gerafft
from _sammelsurium import baerchen
from _stell import zu

NAME = "duftfahne"
TITEL = "Immer der Nase nach"
MODELL = "Opus 5.6"

HIMMEL = (34, 60, 132)
DUFT, DA, HEBT, HAUBE, FAELLT, UNTEN, AUF, HEBT2, AM_ZIEL, ISST, ENDE = 14, 46, 52, 104, 110, 118, 146, 164, 206, 212, 254
TX = 46                                                 # hier beginnt die Fahne, am Teller


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((6, 2), (24, 1), (40, 2)):
            b.setze(x, y, (150, 170, 236))


def baerort(f):
    x = 14 + 12 * weich(f, HEBT, FAELLT - 2) + 13 * weich(f, HEBT2, AM_ZIEL)
    hoch = 3 * weich(f, HEBT, HEBT + 14) if f < FAELLT else 3 * (1 - ((f - FAELLT) / (UNTEN - FAELLT)) ** 2) if f < UNTEN else 3 * weich(f, HEBT2, HEBT2 + 14) - 3 * weich(f, AM_ZIEL - 6, AM_ZIEL)
    return x, hoch


def extra(bild, f, leer):
    x, hoch = baerort(f)
    schwebt = hoch > 0.8 and not FAELLT <= f < UNTEN
    wippt = round(0.7 * math.sin(f * 0.25)) if hoch > 2.5 else 0
    by = 13 - round(hoch) + wippt
    # die Duftfahne, sie weht hinter den beiden vorbei
    spitze = None
    if DUFT <= f < HAUBE:
        spitze, start = TX - (TX - 9) * weich(f, DUFT, DA), TX
        if f >= DA:
            spitze = x - 7
    elif HAUBE <= f < FAELLT:                           # die Quelle ist zu, der Rest verweht
        spitze, start = x + 2, TX - (TX - x - 6) * (f - HAUBE) / (FAELLT - HAUBE)
    elif AUF + 4 <= f < AM_ZIEL:
        start = TX
        spitze = TX - (TX - x + 8) * weich(f, AUF + 4, HEBT2) if f < HEBT2 else x - 8
    if spitze is not None and spitze < start:
        duftband(bild, spitze, start, 8, f)
    # Hase hinter der Theke
    hase(bild, 59, 11, f, froh=UNTEN <= f < AUF or f > ISST)
    bild.rechteck(43, 10, 21, 4, (90, 190, 200))
    bild.rechteck(43, 10, 21, 1, (220, 250, 250))
    for xx in range(44, 64, 4):
        bild.rechteck(xx, 11, 2, 3, (240, 90, 120))
    # Teller mit Keksen und die Haube
    bild.rechteck(45, 9, 9, 1, (255, 255, 255))
    for k, (kx, ky) in enumerate(((47, 7), (50, 7))):
        if not (k == 0 and f >= ISST - 4):
            kleinkeks(bild, kx, ky)
    if HAUBE - 8 <= f < AUF + 6:
        oben = 5 - round(5 * weich(f, HAUBE - 8, HAUBE) - 5 * weich(f, AUF, AUF + 6))
        for dy, (a, w) in enumerate(((48, 2), (46, 6), (45, 8), (45, 8), (44, 10))):
            bild.rechteck(a, 5 + dy - oben, w, 1, (206, 216, 240) if dy else (255, 215, 90))
        bild.rechteck(46, 7 - oben, 1, 2, (255, 255, 255))
    # der kleine Bär schwebt mit geschlossenen Augen
    benommen_ = UNTEN <= f < AUF
    baerchen(bild, x, by, f, zu_=f >= DA and not FAELLT <= f < HEBT2, geht=schwebt and (f // 5) % 2 == 0, staunt=FAELLT <= f < UNTEN + 10)
    # die Maus schwebt hinterher
    v = 7
    mx, mh = baerort(max(0, f - v) if f < FAELLT else f)
    mx = mx - 9
    my = 13 - round(mh) + (round(0.7 * math.sin((f - v) * 0.25)) if mh > 2.5 else 0)
    if f < UNTEN and f >= FAELLT:
        my = 13 - round(3 * (1 - ((f - FAELLT) / (UNTEN - FAELLT)) ** 2))
    z = list(MAUS)
    if DA + 4 <= f < FAELLT or f >= HEBT2 or zu(f, 44, 8):
        z[2] = ".bbbba"
    if mh > 0.8 and (f // 5) % 2:
        z[-1] = "a.b.b."
    mal(bild, mx, my, z, MF)
    if benommen_:
        benommen(bild, f, round(x), 4, weit=4)
    u = f - UNTEN
    if 0 <= u < 12:                                     # Schnee stiebt nur zu den Seiten weg
        for xx, weit in ((x, 5), (mx, 4)):
            for s in (-1, 1):
                for k in range(3):
                    bild.setze(xx + s * (weit + u * (0.2 + 0.12 * k)), 13 - (2 + k) * math.sin(math.pi * u / 12), (255, 255, 255))
    # am Ziel gibt es einen Keks
    if f >= ISST - 4:
        kx = 47 - 3 * weich(f, ISST - 4, ISST)
        if f < ISST + 26:
            kleinkeks(bild, kx, 7 if f < ISST else 8)
        if f >= ISST + 12:                              # ein Stückchen für die Maus
            q = weich(f, ISST + 12, ISST + 20)
            bild.rechteck(round(38 - 4 * q), 12 - round(q), 2, 2, (240, 176, 90))
        if f >= ISST + 6:
            herz(bild, 34, 2 - (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 255)
