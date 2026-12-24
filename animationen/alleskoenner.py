"""Die Maus hat nur eine rote Schüssel. Es schneit, da stülpt sie sie um und hat ein Dach. Dann regnet es, da steckt sie die Zuckerstange darunter und hat einen Schirm. Und als das Wasser steigt, dreht sie die Schüssel wieder um und hat ein Boot, und sie segelt vergnügt davon."""
import math

from szene import szene
from _buehne import weich
from _form import mal
from _gestalten import maus
from _krimskrams import dreh, wegpunkt
from _raffen import gerafft
from _schwenk import flaeche
from _setzkasten import SCHATTEN, SCHNEE

NAME = "alleskoenner"
TITEL = "Eine Schüssel für alles"
MODELL = "Opus 5.6"

HIMMEL, WASSER, HELL = (30, 48, 124), (40, 120, 225), (150, 205, 255)
SCHUESSEL = ["rrrrrrrrrrrrr", "rwrrwrrwrrwrr", "rrrrrrrrrrrrr", ".rrwrrwrrwrr.", "..rrrrrrrrr..", "....ddddd...."]
SF = {"r": (240, 50, 70), "w": (255, 255, 255), "d": (170, 24, 50)}
SCHNEIT, DACH, REGEN, SCHIRM, FLUT, BOOT, DRIN, AB, ENDE = 14, 34, 86, 104, 132, 166, 184, 198, 256
MX = 26


def hinten(bild, f, leer):
    flaeche(leer, HIMMEL)
    flaeche(bild, HIMMEL)


def pegel(f):
    """Oberste Zeile des Wassers."""
    return round(15 - 3 * weich(f, FLUT, BOOT) - weich(f, BOOT, DRIN))


def stange(b, x, oben, unten):
    """Zuckerstange als Stiel, rot und weiß geringelt."""
    for y in range(oben, unten + 1):
        b.setze(x, y, (255, 255, 255) if (y // 2) % 2 else (255, 90, 110))


def extra(bild, f, leer):
    # Schnee am Boden, im Regen schmilzt er, dann kommt das Wasser
    if f < FLUT:
        bild.rechteck(0, 14, 64, 1, SCHNEE if f < REGEN + 26 else WASSER)
        bild.rechteck(0, 15, 64, 1, SCHATTEN if f < REGEN + 26 else (30, 92, 190))
    else:
        o = pegel(f)
        bild.rechteck(0, o, 64, 16 - o, WASSER)
        for k in range(4):
            bild.rechteck((9 + 17 * k + f // 6) % 62, min(15, o + 1 + k % 2), 3, 1, HELL)
    boot_x = MX + (0 if f < AB else 46 * ((f - AB) / (ENDE - 10 - AB)) ** 1.3)
    # Wetter: erst Flocken, dann Regen; unter dem Dach bleibt es trocken
    schuetzt = (MX - 7, MX + 7) if DACH + 8 <= f < BOOT else None
    if SCHNEIT <= f < REGEN:
        for k in range(9):
            x = (7 * k * 3 + 5) % 64
            y = (f // 3 + 7 * k) % 17 - 1
            if schuetzt and schuetzt[0] <= x <= schuetzt[1]:
                if y > 6:
                    continue
            if y < 14:
                bild.setze(x, y, (240, 246, 255))
    if REGEN <= f < AB + 6:
        for k in range(12):
            x = (5 * k * 3 + 2) % 64
            y = (f + 5 * k) % 16 - 1
            grenze = 1 if schuetzt and schuetzt[0] <= x <= schuetzt[1] else pegel(f) - 2 if f >= FLUT else 12
            if y <= grenze:
                bild.rechteck(x, y, 1, 2, (120, 185, 255))
    if f >= AB + 14:                                    # die Sonne kommt heraus
        r = 1 + 3.3 * weich(f, AB + 14, AB + 26)
        bild.kreis(10, 4, r - 1, (255, 220, 70))
        for k in range(8):
            w = k * math.pi / 4
            bild.setze(10 + (r + 1.6) * math.cos(w), 4 + (r + 1.6) * math.sin(w), (255, 190, 60))
    schal = (90, 230, 140)
    if f < DACH:                                        # sie sitzt neben der Schüssel
        x = wegpunkt(f, ((2, 8), (SCHNEIT, 16)))
        maus(bild, x, 13, f, schal=schal, zu_=SCHNEIT + 8 < f and (f // 4) % 3 == 0)
        mal(bild, MX + 8.5, 13, SCHUESSEL, SF)
    elif f < DACH + 14:                                 # und stülpt sie sich über
        p = (f - DACH) / 14
        maus(bild, 16 + 10 * p, 13, f, schal=schal)
        dreh(bild, MX + 8 - 8 * p, 10.5 - 5 * math.sin(math.pi * min(1, 0.68 * p + 0.18 * p)) - 1.5 * p, SCHUESSEL, SF, math.pi * p)
    elif f < SCHIRM:                                    # das Dach: nur das Gesicht schaut heraus
        maus(bild, MX, 13, f, schal=schal)
        mal(bild, MX + 0.5, 10, SCHUESSEL[::-1], SF)
        d = min(2, (f - DACH - 14) // 14) if f < REGEN + 6 else max(0, 2 - (f - REGEN - 6) // 4)
        if d:                                           # Schnee sammelt sich darauf
            bild.rechteck(MX - 2, 4, 5, 1, SCHNEE)
        if d > 1:
            bild.rechteck(MX - 4, 5, 2, 1, SCHNEE)
            bild.rechteck(MX + 3, 5, 2, 1, SCHNEE)
    elif f < BOOT:                                      # der Schirm: die Zuckerstange hebt die Schüssel hoch
        h = round(4 * weich(f, SCHIRM, SCHIRM + 14))
        stange(bild, MX + 4, 10 - h, 13)
        maus(bild, MX - 1, 13, f, schal=schal)
        mal(bild, MX + 0.5, 10 - h, SCHUESSEL[::-1], SF)
        if f >= FLUT:                                   # sie steht im Wasser
            o = pegel(f)
            bild.rechteck(MX - 5, o, 12, 16 - o, WASSER)
    elif f < DRIN:                                      # umgedreht ist sie ein Boot
        p = (f - BOOT) / (DRIN - BOOT)
        q = min(1, p * 1.7)
        dreh(bild, MX, 3.5 + 6 * q * q, SCHUESSEL, SF, math.pi * (1 - q))
        maus(bild, MX - 9 + 7 * p, 12 - 5 * math.sin(math.pi * 0.62 * p), f, schal=schal)
        o = pegel(f)
        bild.rechteck(0, o + 1, 64, 15 - o, WASSER)
    else:
        hub = 1 if (f // 14) % 2 else 0
        x = round(boot_x)
        maus(bild, x - 2, 9 + hub - 1, f, schal=schal, zu_=f > AB + 20 and (f // 10) % 2 == 0)
        stange(bild, x + 3, 1 + hub, 7 + hub)
        bild.rechteck(x + 4, 1 + hub, 4, 2, schal)      # der Schal ist das Segel
        bild.rechteck(x + 4, 3 + hub, 3 - (f // 5) % 2, 1, schal)
        mal(bild, x + 0.5, 12 + hub, SCHUESSEL, SF)
        o = pegel(f)
        bild.rechteck(0, o + 1, 64, 15 - o, WASSER)
        for k in range(4):
            bild.rechteck((9 + 17 * k + f // 6) % 62, min(15, o + 2 + k % 2), 3, 1, HELL)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
