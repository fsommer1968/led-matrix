"""Die Maus zieht den Korken aus der Flasche, heraus steigt ein blauer Geist, und sie wünscht sich einen Käse. Der ist so riesig, dass sie dahinter das Feuerwerk nicht mehr sieht, da nagt sie sich einfach ein Fenster hinein."""
import math

from szene import eff, szene
from _buehne import draussen, scheibe, weich
from _stell import bluete, platzer, stell

NAME = "kaesefenster"
TITEL = "Das Käsefenster"
MODELL = "Opus 5.6"

HIMMEL = (16, 24, 96)
GLAS, GLAS_H, KORK, ETIKETT = (150, 70, 220), (215, 170, 255), (210, 150, 90), (255, 220, 80)
GEIST, GEIST_H, TURBAN, STEIN = (80, 180, 255), (170, 225, 255), (255, 255, 255), (255, 50, 90)
KAESE, KAESE_H, LOCH = (255, 200, 40), (255, 235, 130), (215, 145, 20)
FX = 16                                                 # Mitte der Flasche
KX = 25                                                 # linke Kante des Käses
FX_, FY_ = 47, 7                                        # Mitte des Fensters im Käse
ZIEHT, PLOPP, DA, WUNSCH, ZAUBER, KAESE_DA, KNALL, SCHAUT, NAGT, INNEN, OFFEN, FREUT, ENDE = 8, 24, 40, 46, 74, 82, 90, 105, 124, 144, 164, 172, 236
BUNT = [(255, 80, 110), (255, 220, 70), (110, 235, 140), (120, 200, 255), (255, 130, 235)]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def flasche(bild, f):
    if f >= KAESE_DA + 14:
        weg = f - KAESE_DA - 14                         # der Geist nimmt sie mit
        if weg > 6:
            return
    bild.rechteck(FX - 3, 8, 7, 6, GLAS)
    bild.rechteck(FX - 2, 7, 5, 1, GLAS)
    bild.rechteck(FX - 1, 4, 3, 3, GLAS)
    bild.rechteck(FX - 2, 8, 1, 5, GLAS_H)
    bild.rechteck(FX, 9, 1, 3, ETIKETT)                 # ein goldener Stern auf dem Glas
    bild.rechteck(FX - 1, 10, 3, 1, ETIKETT)
    if f < PLOPP:
        w = (f // 2) % 2 if f >= ZIEHT else 0
        bild.rechteck(FX - 1 + w, 2, 3, 2, KORK)
    elif f < PLOPP + 12:
        u = f - PLOPP
        bild.rechteck(FX - 1 - 1 * u, round(2 - 4 * math.sin(math.pi * u / 12) + 9 * (u / 12) ** 2), 3, 2, KORK)


def geist(bild, f):
    """Steigt aus dem Flaschenhals und wird immer größer; Mitte bei x 34."""
    if not PLOPP <= f < KAESE_DA + 14:
        return
    q = weich(f, PLOPP + 2, DA)
    if f >= KAESE_DA:
        q = 1 - weich(f, KAESE_DA, KAESE_DA + 12)
    if q < 0.1:
        return
    x = round(FX + 18 * q)
    w = round(math.sin(f * 0.15))
    for k in range(18):                                 # der Schweif zur Flasche
        p = k / 17
        bild.rechteck(round(FX + (x - FX) * p), round(4 - 2 * math.sin(math.pi * p) + 7 * p), 1 + round(3 * p * q), 1 + round(2 * p), GEIST)
    if q < 0.75:
        scheibe(bild, x, 8, 4 * q, GEIST)
        return
    y = 1 + w
    bild.rechteck(x - 3, y, 7, 2, TURBAN)
    bild.rechteck(x - 2, y - 1, 5, 1, TURBAN)
    bild.setze(x, y, STEIN)
    bild.rechteck(x - 3, y + 2, 7, 4, GEIST)
    for dx in (-2, 1):
        bild.rechteck(x + dx, y + 3, 2, 1, (255, 255, 255))
        bild.setze(x + dx, y + 3, (10, 20, 60))
    bild.rechteck(x - 1, y + 5, 3, 1, (20, 50, 120))
    bild.rechteck(x - 5, y + 6, 11, 5, GEIST)
    bild.rechteck(x - 3, y + 10, 6, 2, GEIST)
    if f < ZAUBER:                                      # die Arme verschränkt
        bild.rechteck(x - 5, y + 8, 11, 1, GEIST_H)
    else:                                               # Hände hoch: Hokuspokus
        for dx in (-7, 6):
            bild.rechteck(x + dx, y + 3 - (f // 3) % 2, 2, 5, GEIST_H)


def kaeseblock(bild, f):
    if f < KAESE_DA:
        return
    for y in range(14):                                 # ein riesiges Stück, oben schräg
        links = KX + max(0, 5 - y) * 1
        bild.rechteck(links, y, 64 - links, 1, KAESE_H if y == 0 else KAESE)
    for x, y, r in ((33, 11, 1.6), (59, 3, 2), (36, 3, 1.4), (60, 11, 1.4), (55, 12, 1)):
        scheibe(bild, x, y, r, LOCH)
    # der Gang und das Fenster
    if f >= NAGT:
        t = weich(f, NAGT, INNEN)
        for x in range(KX, round(KX + (FX_ - KX) * t) + 1):
            for y in range(7, 14):
                bild.setze(x, y, LOCH)
    r = 6.2 * weich(f, INNEN, OFFEN)
    if r > 0.5:
        scheibe(bild, FX_, FY_ - 0.5, r + 0.8, LOCH)
        for y in range(16):
            for x in range(FX_ - 8, FX_ + 9):
                if math.hypot(x - FX_, y - FY_ + 0.5) <= r:
                    bild.setze(x, y, HIMMEL)


def feuerwerk(bild, f):
    if f < OFFEN - 4:                                   # nur ein Schimmer am Rand
        for n in range(6):
            t = KNALL + 13 * n
            if 0 <= f - t < 9 and t < INNEN:
                c = BUNT[n % 5]
                for k in range(3):
                    bild.setze(29 - k * 3 - (f - t) // 3, 1 + k, c)
        return
    r = 5.6

    class Fenster:                                      # nur durch das Loch zu sehen
        @staticmethod
        def setze(x, y, c):
            if math.hypot(round(x) - FX_, round(y) - FY_ + 0.5) <= r:
                bild.setze(x, y, c)

        @staticmethod
        def hole(x, y):
            return bild.hole(x, y)

    for n in range(6):
        bluete(Fenster(), f, OFFEN + 12 * n, FX_ + (-1, 2, -2, 1)[n % 4], 5, BUNT[n % 5], HIMMEL, 5)


def denkblase(bild, f):
    if WUNSCH <= f < ZAUBER:
        bild.rechteck(1, 0, 11, 6, (255, 255, 255))
        bild.setze(8, 6, (255, 255, 255))
        for k in range(4):                              # ein kleines Stück Käse
            bild.rechteck(9 - 2 * k - (1 if k == 3 else 0), 1 + k, 1 + 2 * k + (1 if k == 3 else 0), 1, KAESE)
        bild.setze(7, 3, LOCH)
        bild.setze(4, 4, LOCH)


def maus(bild, f):
    x, y, h, links = 7, 13, "steht", False
    if ZIEHT <= f < PLOPP:                              # sie zieht mit aller Kraft
        x = 9 + (f // 2) % 2
    elif PLOPP <= f < PLOPP + 12:
        h, x = "schreck", 7
    elif KAESE_DA <= f < KAESE_DA + 10:
        h = "schreck"
    elif SCHAUT <= f < NAGT:                            # sie reckt sich, sieht aber nichts
        x = 14
        y -= round(3 * abs(math.sin((f - SCHAUT) * 0.36)))
    elif NAGT <= f < INNEN:
        x = 14 + (FX_ - 4 - 14) * weich(f, NAGT, INNEN) + (f // 2) % 2
        h = "geht"
    elif INNEN <= f:
        x = FX_ - 1
        links = False
        if f < OFFEN:
            x += (f // 2) % 2
        elif f >= FREUT:
            y -= (f // 6) % 2
    stell(bild, "maeuschen", x, y, h, f // 4, links)
    if NAGT <= f < OFFEN and (f // 3) % 2:              # Krümel fliegen
        for k in range(3):
            bild.setze(x - 5 - k * 2, 12 - k, KAESE_H)


def extra(bild, f, leer):
    kaeseblock(bild, f)
    feuerwerk(bild, f)
    flasche(bild, f)
    geist(bild, f)
    denkblase(bild, f)
    platzer(bild, f, KAESE_DA + 20, FX, 9, GEIST_H, 6, 9)
    maus(bild, f)
    if ZAUBER + 4 <= f < KAESE_DA + 4:                  # Zauberfunken
        for k in range(14):
            bild.setze(24 + (k * 11 + f * 3) % 40, (k * 5 + f) % 14, (255, 255, 200))


bilder = szene("kammer", [], [eff("ausruf", KAESE_DA + 2, 14, 14, 1), eff("frage", SCHAUT + 6, 16, 18, 1), eff("herz", FREUT + 6, 28, 32, 3)], ende=ENDE, hinten=hinten, extra=extra)
