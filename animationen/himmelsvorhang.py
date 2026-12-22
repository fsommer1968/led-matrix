"""Es ist Mitternacht, doch am Himmel rührt sich nichts, da entdeckt die Maus am Rand eine goldene Kordel und hängt sich daran. Der ganze Nachthimmel geht auf wie ein Vorhang, und dahinter tanzen die Raketen auf der großen Bühne."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen
from _gestalten import maus
from _stell import bluete, zu

NAME = "himmelsvorhang"
TITEL = "Der Himmelsvorhang"
MODELL = "Opus 5.6"

TUCH, FALTE, SAUM = (24, 36, 124), (14, 22, 84), (255, 200, 60)
BUEHNE, BRETT = (74, 20, 96), (170, 96, 50)
SCHNEE, SCHATTEN = (225, 232, 250), (120, 136, 192)
STERNE = ((5, 3), (13, 6), (21, 2), (28, 7), (37, 3), (44, 8), (51, 4), (57, 9))
KX = 59                                                 # die Kordel
WARTET, SIEHT, SPRINGT, HAENGT, AUF, OFFEN, TANZEN, LOS, ENDE = 14, 50, 78, 88, 100, 136, 138, 176, 254
FARBEN = ((240, 50, 70), (60, 150, 250), (90, 210, 90))


def spalt(f):
    """Halbe Breite der Öffnung."""
    return round(25 * weich(f, AUF, OFFEN))


def hinten(bild, f, leer):
    s = spalt(f)
    for b, halb in ((bild, s), (leer, 0)):
        b.rechteck(0, 0, 64, 14, BUEHNE)
        b.rechteck(0, 12, 64, 1, BRETT)
        b.rechteck(0, 13, 64, 1, (110, 56, 30))
        if halb and b is bild:
            buehne(bild, f)
        # der Vorhang ist der Nachthimmel: je weiter offen, desto enger die Falten
        breit = 32 - halb
        for x in range(breit):
            falte = (x * 32 // max(1, breit)) % 8 >= 6
            for xx in (x, 63 - x):
                b.rechteck(xx, 0, 1, 14, FALTE if falte else TUCH)
        if halb:
            b.rechteck(breit - 1, 0, 1, 14, SAUM)
            b.rechteck(64 - breit, 0, 1, 14, SAUM)
        for x, y in STERNE:                             # die Sterne wandern mit dem Stoff
            xx = round(x * breit / 32) if x < 32 else 63 - round((63 - x) * breit / 32)
            b.setze(xx, y, (240, 240, 200))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def rakete(bild, x, y, farbe, f, n, beine=True):
    """Kleine Rakete mit Gesicht und Beinchen, 5 breit und 9 hoch."""
    x, y = round(x), round(y)
    bild.setze(x, y - 9, farbe)                         # bunte Spitze, weißer Rumpf, bunte Flossen
    bild.rechteck(x - 1, y - 8, 3, 1, farbe)
    bild.rechteck(x - 1, y - 7, 3, 4, (255, 255, 255))
    bild.rechteck(x - 2, y - 3, 5, 1, farbe)
    bild.setze(x - 2, y - 4, farbe)
    bild.setze(x + 2, y - 4, farbe)
    for s in (-1, 1):
        bild.setze(x + s, y - 6, (30, 16, 50) if not zu(f, 40, 6 + 9 * n) else (190, 190, 220))
    if beine:
        w = (f // 5 + n) % 2
        bild.rechteck(x - 1 - w, y - 2, 1, 2, (255, 220, 180))
        bild.rechteck(x + 1 + (1 - w), y - 2, 1, 2, (255, 220, 180))


def buehne(bild, f):
    for n, c in enumerate(FARBEN):
        x = 22 + 10 * n + (3 * math.sin((f - TANZEN) * 0.15) if f > TANZEN else 0)
        t = LOS + 12 * n
        if f < t:
            rakete(bild, x, 11 - (huepft(f + 6 * n, 2, 9) if f > TANZEN else 0), c, f, n)
        else:
            x = 22 + 10 * n + 3 * math.sin((t - TANZEN) * 0.15)
            zx = (20, 32, 44)[n]
            u = f - t
            if u < 12:
                y = 11 - 0.09 * u * u
                rakete(bild, x + (zx - x) * u / 12, y, c, f, n, False)
                bild.rechteck(round(x) - 0, round(y) - 1, 1, 3, (255, 200, 60))
            bluete(bild, f, t + 12, zx, 5, c, BUEHNE, 5)
            for k in range(2):                          # Zugabe
                bluete(bild, f, t + 34 + 14 * k, zx + (6, -5, -4)[n] * (1 if k else -1) * 0.6, 4 + 3 * k, FARBEN[(n + k + 1) % 3], BUEHNE, 4)


def extra(bild, f, leer):
    zieht = weich(f, HAENGT, AUF + 6) - weich(f, OFFEN, OFFEN + 10)
    unten = 7 + round(2 * zieht)                        # die Kordel mit der Quaste
    wackelt = (f // 4) % 2 if SIEHT - 14 <= f < SIEHT + 6 else 0
    for y in range(0, unten):
        bild.setze(KX, y, (255, 210, 70) if y % 2 else (210, 140, 30))
    bild.rechteck(KX - 1 + wackelt, unten, 3, 1, (255, 120, 60))
    bild.rechteck(KX - 1 + wackelt, unten + 1, 3, 2, (255, 210, 70))
    if f < SIEHT:                                       # sie schaut sich um: nichts
        x, links = 14 + 6 * weich(f, 4, 26), 30 < f < 42
        maus(bild, x, 13, f, links)
    elif f < SPRINGT:
        maus(bild, 20 + 32 * weich(f, SIEHT, SPRINGT), 13 - (f // 3) % 2, f)
    elif f < HAENGT:
        x, y = bogen((f - SPRINGT) / (HAENGT - SPRINGT), 52, 13, KX - 3, 13, 1)
        maus(bild, x, y, f)
    elif f < OFFEN + 6:                                 # und hängt sich daran
        maus(bild, KX - 3, 12 + round(1 * zieht), f)
    else:                                               # Platz in der ersten Reihe
        x = KX - 3
        maus(bild, x, 13 - (huepft(f, 2) if f > LOS + 12 else 0), f, True)


bilder = szene("kammer", [], [eff("frage", WARTET + 10, 20, 27, 2), eff("ausruf", SIEHT - 8, 14, 25, 2), eff("note", TANZEN + 6, 20, 14, 5), eff("herz", LOS + 48, 24, 50, 9)], ende=ENDE, hinten=hinten, extra=extra)
