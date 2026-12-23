"""Der kleine Zaubertopf kocht süßen Brei und hört nicht mehr auf, der Brei läuft über den Rand und durch die ganze Küche und steigt immer höher, die Maus rudert auf einem Kochlöffel, und die andere sitzt in der Schüssel. Da macht der Bär die Tür auf, strahlt und schlürft alles auf, bis er kugelrund ist, und im Topf macht es noch einmal plopp."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, ausruf
from _buehne import weich
from _form import mal, oval
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "breiflut"
TITEL = "Der süße Brei"
MODELL = "Opus 5.6"

WAND = (50, 74, 150)
BREI, BREI_H = (255, 226, 150), (255, 246, 206)
TOPF, TOPF_D, HERD = (230, 50, 60), (160, 24, 44), (120, 130, 170)
KOCHT, LAEUFT, HOCH, TUER, SCHLUERFT, LEER, PLOPP, ENDE = 10, 26, 118, 126, 144, 212, 226, 254
TX, BX = 8, 51


def spiegel(f):
    """Oberkante des Breis im Zimmer (14 = noch keiner da)."""
    y = 14 - 7 * weich(f, LAEUFT + 6, HOCH) if f < SCHLUERFT else 7 + 7 * weich(f, SCHLUERFT, LEER)
    return y


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 96, 60), dunkel=(96, 56, 40))
    if f < TUER + 8:                                    # die Tür
        breit = 15 if f < TUER else max(1, 15 - 2 * (f - TUER))
    else:
        breit = 1
    bild.rechteck(BX - 8, 0, 17, 14, (240, 200, 140))
    bild.rechteck(BX - 7, 1, 15, 13, (110, 180, 255))
    bild.rechteck(BX + 8 - breit, 1, breit, 13, (170, 100, 60))
    if breit > 6:
        bild.rechteck(BX + 8 - breit + 2, 7, 1, 2, (255, 225, 90))


def baer(b, f, p):
    """Der Bär wird immer runder; p = 0 bis 1."""
    z = list(BAER[:6])
    schluerft = SCHLUERFT <= f < LEER
    if zu(f, 50, 16) or schluerft and (f // 10) % 3 == 0 or LEER <= f < PLOPP:
        z[2] = "bbnbbbbnbb"
    if schluerft:
        z[4], z[5] = ".bbnkknbb.", ".bbkkkkbb."
    elif f >= PLOPP:
        z[1], z[2] = "bbwbbbbwbb", "bbkbbbbkbb"
    elif f >= LEER:
        z[5] = ".bbbkkbbb."
    ry = 3.4 + 0.3 * p
    rx = 5 + 4.5 * p
    x = BX
    b.rechteck(round(x - rx * 0.6) - 1, 13, 3, 1, BAERF["b"])
    b.rechteck(round(x + rx * 0.6) - 1, 13, 3, 1, BAERF["b"])
    oval(b, x, 10, rx, ry, BAERF["b"])
    oval(b, x, 10.3, rx * 0.6, ry * 0.7, BAERF["o"])
    mal(b, x, 6 if p > 0.4 else 7, z, {**BAERF, "w": (255, 255, 255)})


def extra(bild, f, leer):
    ry = spiegel(f)
    p = weich(f, SCHLUERFT, LEER)
    if f >= TUER + 6:
        baer(bild, f, p)
    # der Herd und der Topf
    bild.rechteck(TX - 5, 9, 11, 5, HERD)
    bild.rechteck(TX - 3, 11, 7, 2, (255, 150, 50) if f < SCHLUERFT and (f // 6) % 2 else (230, 110, 40))
    bild.rechteck(TX - 4, 4, 9, 5, TOPF)
    bild.rechteck(TX - 4, 8, 9, 1, TOPF_D)
    bild.rechteck(TX - 5, 5, 1, 1, (255, 220, 120))
    bild.rechteck(TX + 5, 5, 1, 1, (255, 220, 120))
    bild.rechteck(TX - 3, 6, 2, 1, (255, 150, 150))
    if KOCHT <= f < LEER - 20 or PLOPP <= f:            # es blubbert
        bild.rechteck(TX - 4, 3, 9, 1, BREI)
        h = (f // 5) % 3 if f < PLOPP else 2 if f < PLOPP + 8 else 1
        bild.rechteck(TX - 3 + (f // 15) % 4, 3 - h, 3, h, BREI_H)
    if LAEUFT <= f < SCHLUERFT + 10:                    # und läuft über
        n = min(10, (f - LAEUFT) // 2)
        for y in range(4, 4 + n):
            bild.rechteck(TX + 4, y, 3, 1, BREI if (y + f // 3) % 3 else BREI_H)
            if y < 9:
                bild.rechteck(TX - 5, y, 2, 1, BREI if (y + f // 3) % 3 else BREI_H)
    # der Brei in der Küche
    if ry < 13.6:
        for x in range(64):
            y = round(ry + 0.45 * math.sin(x * 0.45 + f * 0.12))
            for yy in range(max(0, y), 14):
                if x < TX + 6 and yy < 9 and x > TX - 5:
                    continue
                bild.setze(x, yy, BREI_H if yy == y else BREI)
    # die Mäuse schwimmen
    boden = min(13, round(ry))
    x1 = 23 + 1.2 * math.sin(f * 0.05)
    maus(bild, x1, boden - 1 if ry < 13.4 else 12, f)
    bild.rechteck(round(x1) - 6, boden if ry < 13.4 else 13, 9, 1, (190, 110, 60))
    bild.rechteck(round(x1) + 3, boden - 1 if ry < 13.4 else 12, 3, 2, (190, 110, 60))
    if ry < 13 and f < LEER:                            # sie rudert
        r = (f // 6) % 2
        bild.linie(round(x1) + 2, boden - 3, round(x1) + 4 - 5 * r, boden + 1, (255, 255, 255))
    x2 = 36.5 - 1.2 * math.sin(f * 0.04)
    maus(bild, x2, boden - 1 if ry < 13.4 else 11, f, versatz=9)
    by = boden if ry < 13.4 else 13
    bild.rechteck(round(x2) - 4, by - 1, 8, 1, (90, 210, 255))
    bild.rechteck(round(x2) - 3, by, 6, 1, (50, 150, 230))
    if TUER <= f < SCHLUERFT:
        ausruf(bild, 32, 0, (255, 110, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
