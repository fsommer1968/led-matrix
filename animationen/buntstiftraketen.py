"""Fünf spitze Buntstifte stecken in ihrer Schachtel, und einer nach dem anderen zischt um Mitternacht wie eine Rakete los und malt seinen Streifen über den Himmel, bis ein ganzer Regenbogen darauf steht. Nur der kleine gelbe Stummel bleibt zurück, doch dann nimmt er Anlauf und malt die Sonne in die Ecke, und es wird heller Tag."""
import math

from szene import szene
from _form import mal
from _gestalten import huepft
from _krimskrams import dreh, wegpunkt
from _neubau import DUNKEL, WEISS
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import mischen, zu

NAME = "buntstiftraketen"
TITEL = "Buntstiftraketen"
MODELL = "Opus 5.6"

NACHT, TAG = (22, 32, 106), (110, 184, 250)
FARBEN = ((236, 40, 60), (255, 140, 30), (40, 180, 80), (40, 120, 250), (170, 70, 230))
HOLZ, HOLZ_D, SCHACHTEL, SCHACHTEL_D = (255, 220, 170), (226, 170, 120), (250, 214, 90), (206, 150, 50)
STIFT = ["..f..", "..f..", ".hhh.", "hhhhh", "fgffd", "fgffd", "fgffd", "fgffd", "fgffd", "fgffd", "fgffd"]
KURZ = ["..f..", "..f..", ".hhh.", "hhhhh", "fffff", "fkfkf", "ffmff", "ddddd"]
ZISCHT, ABSTAND, HOCH, OBEN, MALT, BOGEN, WARTET, STUMMEL, SONNE, TAGT, ENDE = 26, 11, 82, 98, 100, 15, 176, 186, 204, 214, 262
X0 = 10


def stiftfarben(c):
    return {"f": c, "g": tuple(min(255, v + 70) for v in c), "d": tuple(v * 2 // 3 for v in c), "h": HOLZ, "k": DUNKEL, "m": (220, 60, 90)}


def feuer(b, f, x, y):
    b.rechteck(x - 1, y, 3, 2, (255, 214, 80))
    b.rechteck(x, y + 2, 1, 1 + (f // 2) % 3, (255, 130, 40))


def bogen(b, k, p, runter=0):
    """Streifen k des Regenbogens, zwei Zeilen dick, der Anteil p von links nach rechts."""
    rx, ry = 30 - 2 * k, 14 - 2 * k
    for x in range(64):
        for y in range(16):
            u, v = (x - 31.5), 16 - y
            aussen = (u / (rx + 0.5)) ** 2 + (v / (ry + 0.5)) ** 2
            innen = (u / (rx - 1.6)) ** 2 + (v / max(0.6, ry - 1.5)) ** 2
            if aussen <= 1 < innen and (x + 0.5) / 64 <= p:
                b.setze(x, y + runter, FARBEN[k])


def extra(bild, f, leer):
    c = round(wegpunkt(f, ((HOCH, 0), (OBEN, 18))))     # die Kamera folgt den Stiften nach oben
    hell = min(1, max(0, (f - SONNE - 6) / 16))
    hell = round(hell * 4) / 4
    himmel = mischen(NACHT, TAG, hell)
    for e, h in ((bild, himmel), (leer, NACHT if f < HOCH else TAG)):
        e.rechteck(0, 0, 64, 16, h)
    if hell < 0.5:
        for x, y in ((4, 2), (58, 4), (50, 1), (62, 9)):
            bild.setze(x, y, (190, 200, 250))
    # die Schachtel mit den Stiften auf dem Tisch
    if c < 16:
        bild.rechteck(0, 14 + c, 64, 2, (200, 120, 80))
        for k, farbe in enumerate(FARBEN):
            t, x = ZISCHT + ABSTAND * k, X0 + 6 * k
            u = f - t
            if u < 0:
                ruck = (f // 2) % 2 if u > -7 else 0
                mal(bild, x + 0.5 + ruck, 11 + c, STIFT, stiftfarben(farbe))
            else:
                y = 11 - 0.15 * u - 0.09 * u * u
                if y > -5:
                    mal(bild, x + 0.5, y + c, STIFT, stiftfarben(farbe))
                    feuer(bild, f, x, round(y) + 1 + c)
                bild.rechteck(x - 0, max(0, round(y) + 4) + c, 1, max(0, 9 - max(0, round(y) + 4)), farbe) if u < 26 else None
        bild.rechteck(X0 - 4, 10 + c, 33, 4, SCHACHTEL)
        bild.rechteck(X0 - 4, 10 + c, 33, 1, SCHACHTEL_D)
        for k, farbe in enumerate(FARBEN):              # bunte Punkte auf der Schachtel
            bild.rechteck(X0 - 1 + 6 * k, 12 + c, 2, 1, farbe)
    # der Regenbogen, Stift für Stift
    for k in range(5):
        t = MALT + BOGEN * k
        if f >= t:
            p = min(1, (f - t) / (BOGEN - 1))
            bogen(bild, k, p if p < 1 else 1.1)
            if p < 1:                                   # vorn am Streifen fliegt der Stift, die Spitze voraus
                rx, ry = 30 - 2 * k, 14 - 2 * k
                x = 64 * p
                u = max(-1, min(1, (x - 31.5) / rx))
                y = 16 - ry * math.sqrt(max(0, 1 - u * u))
                w = math.pi / 2 + math.atan2(ry * u, rx * math.sqrt(max(0.05, 1 - u * u)))
                dreh(bild, x + 3 * math.sin(w), y - 3 * math.cos(w), STIFT[:9], stiftfarben(FARBEN[k]), w)
    # der kleine Stummel mit Augen
    fb = stiftfarben((255, 214, 40))
    z = list(KURZ)
    if zu(f, 46, 14) or f >= TAGT and (f // 9) % 2:
        z[5] = "fffff"
    if c < 16:
        mal(bild, 50.5, 13 + c, z, fb)
    if f >= WARTET:
        if f < STUMMEL + 6:                             # er steht unter dem Regenbogen und nimmt Anlauf
            hop = huepft(f, 2, 5) if f >= STUMMEL - 4 else 0
            auf = wegpunkt(f, ((WARTET, 22), (WARTET + 6, 15)))
            mal(bild, 32.5, auf - hop, z, fb)
        elif f < SONNE:
            p = (f - STUMMEL - 6) / (SONNE - STUMMEL - 6)
            x, y = 32 - 23 * p, 14 - 7 * p - 3 * math.sin(math.pi * p)
            mal(bild, x + 0.5, y, z, fb)
            feuer(bild, f, round(x), round(y) + 1)
        else:                                           # die Sonne wird Strich für Strich größer
            r = min(4, 1 + (f - SONNE) / 5)
            for y in range(16):
                for x in range(20):
                    if math.hypot(x - 6, y - 5) <= r + 0.2:
                        bild.setze(x, y, (255, 224, 60))
            if r >= 4:
                for k in range(8):
                    w = k * math.pi / 4
                    for q in (6, 7):
                        if (f // 8 + k) % 2 or q == 6:
                            bild.setze(6 + q * math.cos(w), 5 + q * math.sin(w), (255, 190, 40))
                for s in (-1, 1):
                    bild.setze(6 + s, 4, (150, 80, 20))
                bild.rechteck(5, 6, 3, 1, (226, 80, 70))
            hop = huepft(f, 2, 8) if f >= TAGT else 0
            sx = wegpunkt(f, ((SONNE, 14), (TAGT + 6, 32)))
            sy = wegpunkt(f, ((SONNE, 9), (TAGT + 6, 15)))
            mal(bild, sx + 0.5, sy - hop, z, fb)
    if f >= TAGT + 14:
        herzchen(bild, 57, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
