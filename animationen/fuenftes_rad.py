"""Die Maus zieht den Wagen voller Geschenke durch den Schnee, und hinterher rollt ganz allein ein kleines rotes Rad, das keiner braucht, es hüpft und winkt, doch niemand schaut sich um. Da fährt der Wagen über einen Stein, ein Rad zerbricht, und alles steht schief, das kleine rote Rad springt an die leere Stelle, und stolz rollt es mit."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _kramladen import rad
from _manege import herzen
from _raffen import gerafft

NAME = "fuenftes_rad"
TITEL = "Das fünfte Rad am Wagen"
MODELL = "Opus 5.6"

HIMMEL = (96, 164, 244)
HOLZ, HOLZ_H, REIFEN = (190, 104, 50), (236, 160, 84), (150, 74, 34)
HINTEN, VORN = 26, 40                                   # die beiden Achsen
TEMPO = 0.62
KRACH = 78                                              # das hintere Rad trifft den Stein
SPRUNG, SITZT, WEITER, ENDE = 128, 142, 156, 254


def strecke(f):
    """So weit ist der Wagen gefahren."""
    a = TEMPO * min(f, KRACH)
    if f > WEITER:
        a += TEMPO * (f - WEITER) * weich(f, WEITER, WEITER + 20)
    return a


STEIN = HINTEN + 2 + strecke(KRACH)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    s = strecke(f)
    for x0, h in ((6, 7), (36, 5), (58, 8), (90, 6), (112, 7), (136, 5)):   # Tannen am Weg
        x = round(x0 - s * 0.6)
        for k in range(h):
            r = min(3, k // 2 + (k % 2))
            bild.rechteck(x - r, 14 - h + k, 2 * r + 1, 1, (226, 238, 255) if k < 2 else (60, 150, 110))


def extra(bild, f, leer):
    s = strecke(f)
    # der Stein
    x = round(STEIN - s)
    bild.rechteck(x - 1, 12, 3, 2, (120, 124, 160))
    bild.setze(x, 12, (170, 174, 206))
    # wie schief der Wagen steht
    kipp = 0.0
    if KRACH <= f < SITZT + 4:
        kipp = 0.2 * weich(f, KRACH, KRACH + 8) - 0.2 * weich(f, SITZT, SITZT + 4)
    hub = 0
    if 0 <= f - (KRACH - 23) < 5:                       # das vordere Rad holpert über den Stein
        hub = 1
    faehrt = f < KRACH or f >= WEITER
    ruckel = 1 if faehrt and (f // 6) % 4 == 0 else 0

    def tief(px):
        return round((VORN + 1 - px) * kipp) - (ruckel if f > WEITER or f < KRACH - 24 else 0) - hub
    # der Wagen mit den Geschenken
    for px in range(HINTEN - 5, VORN + 6):
        t = tief(px)
        bild.rechteck(px, 6 + t, 1, 1, HOLZ_H)
        bild.rechteck(px, 7 + t, 1, 3, HOLZ if (px - HINTEN) % 5 else REIFEN)
    for x0, b, h, c, d in ((HINTEN - 4, 6, 5, (170, 80, 230), (255, 235, 120)), (HINTEN + 3, 7, 4, (255, 90, 150), (255, 255, 255)), (HINTEN + 11, 6, 5, (110, 210, 90), (240, 40, 60))):
        for k in range(b):
            t = tief(x0 + b // 2)
            bild.rechteck(x0 + k, 6 - h + t, 1, h, d if k in (b // 2 - (1 - b % 2), b // 2) else c)
    # die Räder
    w = s * 0.5
    rad(bild, VORN, 11 - hub, w, REIFEN, HOLZ, HOLZ_H)
    if f < KRACH:
        rad(bild, HINTEN, 11, w, REIFEN, HOLZ, HOLZ_H)
    else:                                               # zerbrochen
        u = min(1, (f - KRACH) / 8)
        q = round(STEIN - s) - 2
        for dx, dy, z in ((-4 * u, 13, ["rr.", "rrr"]), (5 * u, 13, [".rr", "rrr"])):
            mal(bild, q + dx - 2, dy, z, {"r": REIFEN})
    # das kleine rote Rad
    if f < KRACH:
        rx, ry = 11 + 2 * math.sin(f * 0.07), 11 - huepft(f, 3, 9)
    elif f < SPRUNG:
        rx, ry = 11, 11 - (huepft(f, 2, 7) if f > KRACH + 26 else 0)
    elif f < SITZT:
        rx, ry = bogen((f - SPRUNG) / (SITZT - SPRUNG), 11, 11, HINTEN, 11, 1.5)
    else:
        rx, ry = HINTEN, 11
    rad(bild, rx, ry, w if f < KRACH or f > WEITER else f * 0.3 if SPRUNG <= f < SITZT else 0, (245, 40, 60), (245, 40, 60), (255, 225, 190), augen=True)
    # die Maus zieht
    mx = 56
    bild.linie(VORN + 6, 8 + tief(VORN + 5), mx - 3, 10, (255, 235, 170))
    maus(bild, mx, 13 - ((f // 4) % 2 if faehrt else 0), f, links=not faehrt and f < WEITER - 4)
    if KRACH <= f < KRACH + 16:
        ausruf(bild, 56, 1, (255, 70, 80))
    elif KRACH + 16 <= f < SPRUNG:
        frage(bild, 55, 1, (255, 240, 120))
        if f >= KRACH + 28:
            ausruf(bild, 11, 1, (255, 70, 80))
    if f >= WEITER:
        herzen(bild, f, WEITER, ((12, 3),), farbe=(255, 40, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 194)
