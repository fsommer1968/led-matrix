"""Der Wichtel schaut durch das große Fernrohr nach dem Weihnachtsstern und fällt vor Schreck um, denn vor dem Himmel steht ein riesiges Ungeheuer. Dabei sitzt nur die kleine Maus vorn vor der Linse und winkt, und zum Schluss schauen beide zusammen den Stern an."""
import math

from szene import eff, gestalt, szene
from _buehne import draussen, weich
from _stell import stell, zu

NAME = "fernrohrmaus"
TITEL = "Das Ungeheuer im Fernrohr"
MODELL = "Opus 5.6"

HIMMEL, WELT = (16, 28, 100), (4, 8, 44)
MESSING, MESSING_D, ROHR, ROHR_H, HOLZ = (255, 190, 40), (190, 120, 20), (60, 150, 170), (130, 220, 225), (150, 90, 45)
FELL, FELL_D, ROSA, WEISS, SCHWARZ, GELB = (160, 160, 178), (110, 110, 130), (255, 120, 160), (255, 255, 255), (10, 10, 20), (255, 215, 50)
CX, CY, R = 52, 7, 7.4                                  # das Bild im Fernrohr
KLETTERT, SITZT, DA, SCHRECK, WINKT, AUF, SIEHT, HOPP, OBEN, FREUT, ENDE = 24, 48, 52, 62, 80, 98, 112, 134, 148, 154, 198


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def blick(bild, f):
    """Der Kreis rechts zeigt, was das Fernrohr sieht."""
    nah = weich(f, DA, DA + 6) if f < SIEHT + 24 else 1 - weich(f, HOPP - 4, HOPP + 4)
    for y in range(16):
        for x in range(CX - 9, CX + 10):
            d = math.hypot(x - CX, y - CY)
            if d <= R + 1.1:
                bild.setze(x, y, MESSING if d > R else WELT)
    drin = lambda x, y, c: bild.setze(x, y, c) if math.hypot(round(x) - CX, round(y) - CY) <= R else None
    if nah < 0.5:                                       # der große Weihnachtsstern
        gross = 1 if f >= FREUT and (f // 8) % 2 else 0
        for k in range(-4 - gross, 5 + gross):
            drin(CX + k, CY, GELB)
            drin(CX, CY + k, GELB)
        for dx in range(-1, 2):
            for dy in range(-1, 2):
                drin(CX + dx, CY + dy, (255, 245, 170))
        for dx, dy in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
            drin(CX + dx, CY + dy, GELB)
        for dx, dy in ((-5, -3), (5, 3), (3, -5)):
            drin(CX + dx, CY + dy, (170, 190, 255))
        return
    dy = round(9 * (1 - nah)) + ((f // 4) % 2 if SCHRECK <= f < WINKT else 0)
    # ein riesiges Gesicht
    for y in range(-2, 9):
        for x in range(-7, 8):
            if y > -1 or abs(x) < 6:
                drin(CX + x, CY + y + dy, FELL)
    for s in (-1, 1):                                   # Ohren
        for y in range(-7, -2):
            for x in range(2, 7):
                drin(CX + s * x, CY + y + dy, ROSA if 3 <= x <= 5 and y > -7 else FELL)
        for y in range(-2, 2):                          # glotzende Augen
            for x in range(1, 5):
                drin(CX + s * x, CY + y + dy, WEISS)
        if zu(f, 40, 20):
            for y in range(-2, 1):
                for x in range(1, 5):
                    drin(CX + s * x, CY + y + dy, FELL_D)
        else:
            for y in (-1, 0):
                for x in (2, 3):
                    drin(CX + s * x, CY + y + dy, SCHWARZ)
    for x in (-1, 0, 1):
        drin(CX + x, CY + 2 + dy, ROSA)
    for x in range(-3, 4):
        drin(CX + x, CY + 4 + dy, (110, 20, 50))
        drin(CX + x, CY + 5 + dy, (110, 20, 50))
    for x in (-1, 1):                                   # zwei gewaltige Zähne
        drin(CX + x, CY + 4 + dy, WEISS)
        drin(CX + x, CY + 5 + dy, WEISS)


def fernrohr(bild):
    for k in range(17):
        y = 9 - round(k * 0.12)
        dick = 3 if k > 8 else 2
        for j in range(dick):
            bild.setze(11 + k, y - 1 + j, ROHR_H if j == 0 else ROHR)
    bild.rechteck(27, 5, 2, 5, MESSING)
    bild.rechteck(19, 6, 1, 4, MESSING)
    bild.rechteck(10, 8, 1, 2, MESSING)
    bild.rechteck(29, 10, 9, 1, MESSING_D)              # das Brettchen vor der Linse
    bild.rechteck(28, 9, 1, 2, MESSING_D)
    bild.linie(19, 10, 16, 13, HOLZ)
    bild.linie(20, 10, 23, 13, HOLZ)


def wichtel(bild, f):
    if f < SCHRECK:
        stell(bild, "wichtel", 7, 13)
    elif f < AUF:                                       # vor Schreck auf den Rücken gefallen
        z, c = gestalt("wichtel", "steht", 0, liegend=True)
        w = (f // 3) % 2 if f < WINKT + 12 else 0
        if f < SCHRECK + 5:
            stell(bild, "wichtel", 6, 12, "jubelt")
        else:
            bild.figur(1, 13 - len(z) + 1 - w, z, c, spiegeln=True)
    else:
        x, y, h = 7, 13, "steht"
        if SIEHT <= f < HOPP - 4:                       # er schaut am Rohr vorbei und lacht
            h = "jubelt"
            y -= (f // 5) % 2
        elif f >= FREUT:
            h = "jubelt" if (f // 12) % 2 else "steht"
        stell(bild, "wichtel", x, y, h)


def maus(bild, f):
    if f < KLETTERT:
        return
    if f < SITZT - 12:
        stell(bild, "maeuschen", 64 - 24 * weich(f, KLETTERT, SITZT - 12) + 1, 13, "geht", f // 4, True)
    elif f < SITZT:
        p = (f - SITZT + 12) / 12
        stell(bild, "maeuschen", 41 - 7 * p, 13 - 4 * p - 14 * p * (1 - p), "geht", 0, True)
    elif f < HOPP:
        w = WINKT <= f < SIEHT + 20
        stell(bild, "maeuschen", 34, 9, "steht", 0, True)
        if w:                                           # sie winkt
            bild.rechteck(30, 3 + (f // 5) % 2 * 2, 1, 2, FELL)
            bild.setze(30, 5, FELL)
    elif f < OBEN:                                      # hopp, dem Wichtel auf die Mütze
        p = (f - HOPP) / (OBEN - HOPP)
        stell(bild, "maeuschen", 34 - 27 * p, 9 - 4 * p - 12 * p * (1 - p), "geht", 0, True)
    else:
        stell(bild, "maeuschen", 8, 5, "steht", 0)


def extra(bild, f, leer):
    maus(bild, f) if f < SITZT - 12 else None
    blick(bild, f)
    fernrohr(bild)
    wichtel(bild, f)
    if f >= SITZT - 12:
        maus(bild, f)


bilder = szene("kammer", [], [eff("ausruf", SCHRECK, 16, 16, 1), eff("frage", AUF + 2, 14, 16, 1), eff("herz", FREUT + 4, 30, 24, 4)], ende=ENDE, hinten=hinten, extra=extra)
