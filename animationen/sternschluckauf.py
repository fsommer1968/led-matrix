"""Der Stern auf dem Christbaum hat Schluckauf, und bei jedem Hicks hüpfen alle Kugeln mit. Da erschreckt ihn die Maus mit einem lauten Buh, der Schluckauf ist weg, doch jetzt hat ihn die Maus."""
import math

from szene import eff, gestalt, szene
from _buehne import weich

NAME = "sternschluckauf"
TITEL = "Der Sternschluckauf"
MODELL = "Opus 5.6"

WAND, DIELE, FUGE = (56, 18, 40), (130, 66, 16), (76, 36, 6)
TANNE, STAMM = (0, 125, 55), (140, 80, 30)
GOLD, KERN, AUGE, WEISS, MUND = (255, 200, 0), (255, 235, 130), (40, 20, 0), (255, 255, 255), (200, 40, 50)
BUNT = ((255, 40, 60), (70, 170, 255), (255, 90, 210), (255, 140, 0), (120, 240, 120))
CX, SY = 36, 5                                          # Mitte des Baums, Mitte des Sterns
KUGELN = ((-3, 10), (3, 10), (-6, 12), (0, 12), (6, 12))
MAUS, MF = [gestalt("maeuschen", "geht", k)[0] for k in range(2)], {**gestalt("maeuschen")[1], "d": (255, 170, 150)}
HICKS = (18, 42, 66, 88)                                # der Stern
SCHLEICHT, BUH, STILL, FROH, MAUSHICKS, ENDE = 74, 106, 120, 140, (166, 190, 212), 240


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, DIELE)
        b.rechteck(0, 15, 64, 1, FUGE)


def sprung(f, zeiten, hoch):
    for t in zeiten:
        if t <= f < t + 9:
            return round(hoch * math.sin(math.pi * (f - t) / 9))
    return 0


def baum(bild, f):
    bild.rechteck(CX - 1, 13, 3, 1, STAMM)
    for y in range(8, 13):
        h = (2, 3, 5, 7, 9)[y - 8]
        bild.rechteck(CX - h, y, 2 * h + 1, 1, TANNE)
    schreck = f if BUH <= f < BUH + 8 else None
    for k, (dx, y) in enumerate(KUGELN):
        hopp = sprung(f, HICKS, 3) if not schreck else (f + k) % 2
        bild.rechteck(CX + dx - 1, y - 1 - hopp, 2, 2, BUNT[k])


def stern(bild, f):
    """Großer Stern mit Gesicht, 9 breit und 7 hoch."""
    hick = next((t for t in HICKS if t <= f < t + 9), None)
    schreck = BUH <= f < BUH + 14
    hopp = sprung(f, HICKS, 2)
    x = CX + ((f % 2) if schreck else 0)
    y = SY - hopp
    for dy, h in ((-3, 0), (-2, 1), (-1, 4), (0, 3), (1, 2), (2, 3)):
        bild.rechteck(x - h, y + dy, 2 * h + 1, 1, GOLD)
    bild.rechteck(x - 2, y - 1, 5, 2, KERN)
    froh = f >= FROH
    for ax in (x - 2, x + 1):
        if schreck:
            bild.rechteck(ax, y - 1, 2, 2, WEISS)
            bild.setze(ax + (0 if ax > x else 1), y, AUGE)
        elif hick:
            bild.rechteck(ax, y, 2, 1, AUGE)
        elif froh and f % 40 < 26:
            bild.rechteck(ax, y - 1, 2, 1, AUGE)
        else:
            bild.rechteck(ax + (1 if ax < x else 0), y - 1, 1, 2, AUGE)
    if hick or schreck:
        bild.rechteck(x, y + 1, 1, 1, MUND)
        if hick:                                        # hicks!
            u = f - hick
            for s in (-1, 1):
                bild.setze(x + s * (6 + u // 2), y - 1 - u // 3, WEISS)
                bild.setze(x + s * (6 + u // 2), y + 1, WEISS)
    elif froh:
        bild.rechteck(x - 1, y + 1, 3, 1, MUND)


def maus(bild, f):
    if f < SCHLEICHT:                                   # sie sitzt links und schaut zu
        x, y, k = 6, 13, 0
        y -= 1 if sprung(f, HICKS, 1) else 0
    elif f < BUH:
        p = weich(f, SCHLEICHT, BUH - 8)
        x, y, k = 6 + 12 * p, 13, (f // 5) % 2
    else:
        x, y, k = 18, 13, 0
        if f < BUH + 12:                                # buh!
            y -= round(5 * math.sin(math.pi * (f - BUH) / 12))
    hopp = sprung(f, MAUSHICKS, 5)
    froh = STILL <= f < MAUSHICKS[0] - 8
    if froh:
        y -= round(1.8 * abs(math.sin((f - STILL) * 0.27)))
    if any(t <= f < t + 9 for t in MAUSHICKS):
        bild.figur(20, 8 - hopp, gestalt("maeuschen", "schreck")[0], MF)
        t = next(t for t in MAUSHICKS if t <= f < t + 9)
        u = f - t
        for s in (-1, 1):
            bild.setze(22 + s * (5 + u // 2), 9 - hopp - u // 3, WEISS)
            bild.setze(22 + s * (5 + u // 2), 11 - hopp, WEISS)
        return
    bild.figur(round(x), y - 5, MAUS[k], MF)
    if BUH <= f < BUH + 12:                             # der Ruf fliegt zum Stern hinauf
        u = f - BUH
        for k in range(3):
            if u > 2 * k:
                bild.linie(26 + 2 * k, 8 - k - 2, 26 + 2 * k + 1, 8 - k + 1, (255, 240, 120))


def extra(bild, f, leer):
    baum(bild, f)
    stern(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("herz", FROH, 20, 50, 4), eff("ausruf", MAUSHICKS[0] + 1, 9, 14, 3), eff("frage", MAUSHICKS[2] + 10, 12, 14, 3)], ende=ENDE, hinten=hinten, extra=extra)
