"""Auf dem langen verschneiten Hügel steht ein kleiner Wald aus lauter spitzen Tannen, und die Maus spaziert hindurch. Da ruckelt der Boden, der Schnee rutscht herunter, und die Tannen sind die grünen Zacken auf dem Rücken eines schlafenden Drachen, der gähnt und die Maus ein Stück mitnimmt."""
import math

from szene import szene
from _buehne import weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _zutaten import zett

NAME = "zackenwald"
TITEL = "Der Wald auf dem Rücken"
MODELL = "Opus 5.6"

HIMMEL, FERN = (70, 120, 214), (110, 156, 232)
ZACKEN, LEIB, BAUCH, KOHLE = (0, 128, 84), (96, 214, 110), (236, 240, 150), (24, 18, 50)
BAEUME = (9, 15, 21, 38, 44)                           # dazwischen eine Lichtung für die Maus
KOPF = ["...ll.......", "..llll......", "..lkwlll....", ".llllllllll.", "llllllllllnl", "llllllllllll", "lllllllllll."]
GAEHNT = ["...ll...lll.", "..llllllllnl", "..nnllllrrr.", ".lllllrrr...", "lllllrrr....", "llllllllllll", "lllllllllll."]
KF = {"l": LEIB, "k": KOHLE, "w": (255, 255, 255), "n": (30, 120, 70), "r": (230, 70, 110)}
RUCK, RUTSCHT, FREI, GAEHN, MAUL, LOS, ENDE = 92, 104, 128, 132, 158, 168, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def ruecken(x):
    """Zeile der Rückenkante, vom Schwanz links bis zum Hals rechts."""
    if x < 7:
        return 13 - max(0, x - 1) * 0.65
    if x <= 45:
        return 9
    return 9 + (x - 45) * 0.8


def baum(b, x, y, schnee):
    """Ein Zacken, 5 breit und 5 hoch; mit Schnee sieht er aus wie eine kleine Tanne."""
    mal(b, x + 0.5, y, ["..g..", ".ggg.", ".ggg.", "ggggg", "ggggg"], {"g": ZACKEN})
    if schnee:
        for dx, dy in ((0, -4), (-1, -3), (1, -2), (-2, -1), (2, 0), (0, -1)):
            b.setze(x + dx, y + dy, (255, 255, 255))


def extra(bild, f, leer):
    # ferne Hügel, damit man sieht, dass er läuft
    s = 60 * weich(f, LOS, ENDE + 40) * 1.4
    for x in range(64):
        h = 11 + 2 * math.sin((x + s * 0.5) * 0.12) + math.sin((x + s * 0.5) * 0.31)
        bild.rechteck(x, round(h), 1, 14 - round(h), FERN)
    ruck = 1 if RUCK <= f < RUTSCHT + 8 and (f // 2) % 2 else 0
    laeuft = f >= LOS
    auf = round(2 * weich(f, FREI, FREI + 14))            # er steht auf
    frei = weich(f, RUTSCHT, FREI)                      # so weit ist der Schnee gerutscht
    y0 = -auf
    # Beine
    if auf:
        for k, x in enumerate((13, 19, 36, 42)):
            dx = (1 if (f // 5 + k) % 2 else -1) if laeuft else 0
            bild.rechteck(x + dx, 12, 3, 2, (60, 170, 86))
    # Rücken: grün, darüber der Schnee, der von oben nach unten verschwindet
    for x in range(1, 48):
        o = round(ruecken(x)) + y0
        if x < 7 and laeuft:
            o += round(1.2 * math.sin(f * 0.25 + x * 0.5)) if x < 4 else 0
        for y in range(o, 14 - auf):
            c = LEIB if y < 12 - auf else BAUCH
            if x < 7:
                c = LEIB
            if frei < 1 and y - o + 1 > frei * 7:
                c = SCHNEE if y < 12 else SCHATTEN
            bild.setze(x + ruck, min(13, y), c)
    # Kopf rechts, erst ein Schneehaufen, dann schaut er auf
    kx = 51 + ruck
    if frei < 0.45:
        for y, h in ((10, 3), (11, 5), (12, 6), (13, 7)):
            bild.rechteck(kx - h, y, 2 * h + 1, 1, SCHNEE if y < 13 else SCHATTEN)
    else:
        z = list(KOPF)
        hoch = 13 - 3 * (auf > 0) - auf // 2 - (auf > 0)
        if GAEHN <= f < MAUL:
            z = list(GAEHNT)
        elif f < GAEHN or f % 50 < 4 or laeuft and (f // 14) % 4 == 0:
            z[2] = "..lnnlll...."
        mal(bild, kx + 2, hoch, z, KF)
        if auf:
            bild.rechteck(kx - 8, 7, 6, 5, LEIB)
    # Zacken über dem Rücken
    for k, x in enumerate(BAEUME):
        baum(bild, x + ruck, 8 + y0, frei < 0.12 * k + 0.1)
    if f < RUCK:
        zett(bild, f, 55, 5, (230, 240, 255))
    # Schneeklumpen fliegen beiseite
    if RUTSCHT <= f < FREI + 6:
        for k in range(9):
            u = (f - RUTSCHT) - 2 * k
            if 0 <= u < 12:
                bild.rechteck(6 + 5 * k + (u // 3) * (1 if k % 2 else -1), 9 + u // 3, 2, 1, (255, 255, 255))
    # die Maus wandert zwischen den Bäumen hindurch
    if f < RUCK:
        x = -4 + 33.5 * min(1, f / (RUCK - 6))
        y = min(13, ruecken(x) - 1)
    else:
        x, y = 29.5 + ruck, 8 + y0
    maus(bild, x, y, f, schal=(255, 90, 60))
    if f >= LOS + 14:
        herzchen(bild, 3, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
