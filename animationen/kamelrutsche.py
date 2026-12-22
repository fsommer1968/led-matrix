"""Das Kamel legt sich müde vor den Stall, und das Lamm klettert ihm auf den Rücken und rutscht jauchzend über beide Höcker hinunter. Erst guckt das Kamel verdutzt, dann macht es sich extra lang, damit die Rutsche noch schöner wird."""
import math

from szene import eff, szene
from _buehne import draussen, weich

NAME = "kamelrutsche"
TITEL = "Die Kamelrutsche"
MODELL = "Opus 5.6"

HIMMEL, SAND, SAND_D, STERN = (12, 16, 70), (196, 150, 80), (130, 90, 40), (255, 225, 90)
F = {"c": (214, 150, 74), "d": (150, 94, 36), "h": (240, 190, 120), "k": (16, 10, 14), "w": (255, 255, 255), "r": (220, 20, 50), "y": (255, 200, 0), "b": (60, 100, 230)}
LAMM = [[".wwwwkk.", "wwwwwkkk", "wwwwwkk.", ".wwww...", ".k..k..."], [".wwwwkk.", "wwwwwkkk", "wwwwwkk.", ".wwww...", "..kk...."]]
RUTSCHT = ["...wwkk.", "wwwwwkkk", "wwwwwkk.", ".wwwwkk."]
LF = {"w": (250, 250, 245), "k": (60, 54, 74)}
KOMMT, LEGT, GEHT, KLETTERT, OBEN, RUTSCH1, UNTEN1, GUCKT, STRECKT, WIEDER, OBEN2, RUTSCH2, UNTEN2, ENDE = 0, 26, 46, 66, 84, 90, 116, 118, 136, 154, 176, 182, 214, 250


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, SAND, SAND_D)
    for b in (bild, leer):
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0)):
            b.setze(58 + dx, 2 + dy, STERN)


def lang(f):
    """Um so viel streckt sich das Kamel zusätzlich."""
    return 7 * weich(f, STRECKT, STRECKT + 14)


def oberkante(x, f):
    """Rückenlinie des liegenden Kamels, links der Hals, dann zwei Höcker, rechts läuft der Rücken aus."""
    l = lang(f)
    h1, h2, ende = 25, 36 + 0.5 * l, 46 + l
    if x < 20 or x > ende + 6:
        return None
    y = 10
    y = min(y, 10 - 5.4 * math.exp(-((x - h1) / 3.4) ** 2), 10 - 4.4 * math.exp(-((x - h2) / 3.6) ** 2))
    if x > ende - 2:                                    # die Kruppe fällt sanft bis zum Boden ab
        y = max(y, 10 + (x - ende + 2) * 0.5)
    return min(13, y)


def kamel(bild, f):
    steht = 1 - weich(f, LEGT, LEGT + 14)
    x0 = round(30 * (1 - weich(f, KOMMT, LEGT))) if f < LEGT else 0
    hub = round(4 * steht)
    for x in range(20, 62):
        y = oberkante(x, f)
        if y is None:
            continue
        unten = 13 if not hub else 12 - hub + 2
        oben = round(y) - hub + (1 if hub > 2 and y > 10 else 0)
        if hub and x > 47:
            continue
        bild.rechteck(x + x0, oben, 1, max(1, unten - oben + 1), F["c"])
        if y < 7.6:
            bild.setze(x + x0, oben, F["d"])
    if hub:                                             # vier lange Beine
        for k, bx in enumerate((22, 26, 40, 44)):
            d = (1 if (f // 4 + k) % 2 else 0) if f < LEGT else 0
            bild.rechteck(bx + x0 + d, 14 - hub, 2, hub, F["d"] if k % 2 else F["c"])
    else:
        bild.rechteck(22, 13, 26 + round(lang(f)), 1, F["d"])
    # die bunte Decke zwischen den Höckern
    m = 30 + round(0.3 * lang(f))
    if f < KLETTERT + 200:
        y = round(oberkante(m, f)) - hub
        bild.rechteck(m + x0 - 2, y, 6, 3, F["r"])
        bild.rechteck(m + x0 - 2, y + 2, 6, 1, F["y"])
    # Hals und Kopf links
    hx, hy = x0, -hub // 2 if hub else 0
    guckt = GUCKT <= f < STRECKT + 8 or RUTSCH1 <= f < UNTEN1
    froh = f >= RUTSCH2
    for k in range(6):                                  # der geschwungene Hals
        bild.rechteck(14 + k + hx, 7 + k + hy, 4, 1, F["c"])
    bild.rechteck(11 + hx, 4 + hy, 6, 4, F["c"])
    bild.rechteck(8 + hx, 5 + hy, 4, 3, F["h"])
    bild.setze(8 + hx, 5 + hy, F["k"])
    bild.rechteck(15 + hx, 3 + hy, 2, 1, F["d"])
    if froh or f % 59 < 3 or LEGT + 8 <= f < RUTSCH1 - 6:
        bild.rechteck(12 + hx, 5 + hy, 2, 1, F["k"])
    else:
        bild.rechteck(12 + hx, 4 + hy, 2, 2, F["w"])
        bild.setze(13 + hx if guckt else 12 + hx, 5 + hy, F["k"])
    bild.rechteck(9 + hx, 7 + hy, 3, 1, F["k"] if not froh else F["r"])


def lamm(bild, f):
    """Es läuft von rechts herbei, klettert hinter dem Hals hinauf und rutscht nach rechts hinunter."""
    if f < GEHT:
        return
    l = lang(f)
    if f < KLETTERT or UNTEN1 <= f < WIEDER:
        if f < KLETTERT:
            x, links = 66 - 12 * weich(f, GEHT, KLETTERT), True
        else:
            x, links = 54 + 2 * weich(f, UNTEN1, UNTEN1 + 8), True
        hopp = round(2 * abs(math.sin((f - UNTEN1) * 0.35))) if f >= UNTEN1 else 0
        bild.figur(round(x), 9 - hopp, LAMM[(f // 4) % 2 if f < KLETTERT else 0], LF, spiegeln=links)
        return
    rutscht = next((( a, b) for a, b in ((RUTSCH1, UNTEN1), (RUTSCH2, UNTEN2)) if a <= f < b), None)
    if rutscht:
        a, b = rutscht
        p = ((f - a) / (b - a)) ** 1.25
        x = 25 + (54 + (l if a == RUTSCH2 else 0) - 25) * p
        y = oberkante(min(x, 51 + l), f) or 13
        luft = 1 if 0.42 < p < 0.55 else 0
        bild.figur(round(x) - 3, round(min(13, y)) - 4 - luft, RUTSCHT, LF)
        for k in range(3):
            bild.setze(round(x) - 6 - 2 * k, round(min(13, y)) - 2 - k % 2 - luft, (255, 240, 200))
        return
    if f < UNTEN2:                                      # hinaufklettern: in einem Bogen auf den ersten Höcker
        a, b, von = (KLETTERT, OBEN, 54) if f < RUTSCH1 else (WIEDER, OBEN2, 56)
        if f < b:
            p = weich(f, a, b)
            x = von + (25 - von) * p
            boden = oberkante(min(x, 45 + l), f) or 13
            y = max(4, min(13, boden) - 1 - round(2 * abs(math.sin(p * 4 * math.pi))))
            bild.figur(round(x) - 3, round(y) - 4, LAMM[(f // 3) % 2], LF, spiegeln=True)
        else:
            y = round(oberkante(25, f)) - 1
            bild.figur(22, y - 4, LAMM[0], LF)
        return
    hopp = round(2.4 * abs(math.sin((f - UNTEN2) * 0.28)))
    bild.figur(min(55, round(51 + l * 0.6)), 9 - hopp, LAMM[0], LF, spiegeln=True)


def extra(bild, f, leer):
    kamel(bild, f)
    lamm(bild, f)


bilder = szene("kammer", [], [eff("ausruf", GUCKT, 12, 18, 0), eff("herz", UNTEN2 + 2, 24, 4, 4)], ende=ENDE, hinten=hinten, extra=extra)
