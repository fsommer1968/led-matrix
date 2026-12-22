"""Der Goldfisch schaut durchs Glas neidisch auf den Christbaum, da pustet er bunte Blasen, die sich wie Kugeln an seine Wasserpflanze hängen. Und der kleine Seestern klettert als Spitze ganz nach oben."""
import math

from szene import eff, szene
from _buehne import weich
from _pfad import pfad

NAME = "aquariumbaum"
TITEL = "Der Aquariumbaum"
MODELL = "Opus 5.6"

WAND, WASSER, SAND, GLAS, HELL = (60, 20, 30), (0, 74, 168), (220, 180, 90), (170, 215, 255), (90, 170, 240)
TANNE, STAMM, PFLANZE = (0, 130, 50), (140, 80, 30), (0, 180, 84)
F = {"o": (255, 110, 0), "y": (255, 190, 40), "w": (255, 255, 255), "k": (10, 8, 16), "m": (190, 20, 40)}
FISCH = [".....yyy....", "o..oooooo...", "ooooooowwoo.", ".oooooowkoom", "oooooooooooo", "oo.oooooo..."]
BUNT = ((255, 40, 70), (255, 210, 0), (255, 90, 220), (120, 240, 255), (255, 140, 20), (190, 110, 255))
PX = 48                                                 # Mitte der Pflanze
ZWEIGE = ((4, 1), (5, 2), (6, 3), (7, 3), (8, 4), (9, 5), (10, 5), (11, 6), (12, 7))
KUGELN = ((-3, 7), (3, 8), (-5, 10), (0, 9), (5, 11), (-1, 12))
SCHAUT, IDEE, PUSTET, TAKT, STERN, OBEN, LEUCHTET, ENDE = 10, 40, 54, 16, 148, 180, 186, 230


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 13, 16, WAND)
        b.rechteck(12, 0, 2, 16, GLAS)                  # die Scheibe des Aquariums
        b.rechteck(14, 0, 50, 14, WASSER)
        b.rechteck(14, 0, 50, 1, HELL)
        b.rechteck(14, 14, 50, 2, SAND)
    # draußen in der Stube steht der Christbaum
    for k in range(9):
        bild.rechteck(5 - k // 2, 3 + k, 2 * (k // 2) + 1, 1, TANNE)
    bild.rechteck(4, 12, 3, 2, STAMM)
    bild.rechteck(5, 1, 1, 2, BUNT[1])
    for k, (x, y) in enumerate(((4, 7), (6, 10))):
        bild.setze(x, y, BUNT[(k + f // 12) % 4])


def pflanze(bild, f):
    for y, h in ZWEIGE:
        d = round(0.7 * math.sin(f * 0.07 + y * 0.5))
        bild.rechteck(PX - h + d, y, 2 * h + 1, 1, PFLANZE)
    bild.rechteck(PX, 3, 1, 11, PFLANZE)
    bild.rechteck(PX - 1, 13, 3, 1, PFLANZE)


def kugel(bild, x, y, farbe, blase=False):
    x, y = round(x), round(y)
    if blase:
        for a, b in ((0, -1), (-1, 0), (1, 0), (0, 1)):
            bild.setze(x + a, y + b, farbe)
    else:
        bild.rechteck(x, y, 2, 2, farbe)
        bild.setze(x, y, F["w"])


def fisch(bild, f):
    froh = f >= LEUCHTET
    x, y = pfad(f, [(0, 24, 4), (SCHAUT, 16, 4), (IDEE, 16, 4), (PUSTET - 4, 24, 5), (STERN, 24, 5), (ENDE, 24, 5)])
    links = f < IDEE + 4
    y += 0.9 * math.sin(f * 0.12)
    if froh:                                            # er dreht vor Freude Runden
        w = (f - LEUCHTET) * 0.14
        x, y = 22 + 5 * math.cos(w), 4.5 + 2.5 * math.sin(w)
        links = math.sin(w) > 0
    x, y = round(x), max(1, round(y))
    pustet = PUSTET <= f < PUSTET + 6 * TAKT and (f - PUSTET) % TAKT < 6
    bild.figur(x, y, FISCH, F, spiegeln=links)
    if pustet:                                          # spitzes Maul
        bild.setze(x + 12, y + 3, F["m"])
    if f % 57 < 3 or froh and f % 30 < 14:
        ax = x + (7 if not links else 3)
        bild.rechteck(ax, y + 2, 2, 2, F["o"])
        bild.rechteck(ax, y + 3, 2, 1, F["k"])
    return x, y


def seestern(bild, f):
    """Er sitzt im Sand, kriecht zur Pflanze und klettert an ihr hinauf."""
    x, y = pfad(f, [(0, 60, 12), (STERN, 60, 12), (STERN + 12, PX + 1, 12), (OBEN, PX, 2), (ENDE, PX, 2)])
    x, y = round(x), round(y)
    farbe = (255, 90, 60) if f < LEUCHTET else (255, 210, 0) if (f // 7) % 3 else (255, 250, 180)
    k = (f // 5) % 2 if STERN <= f < OBEN else 0
    for a, b in ((0, -1), (-1, 0), (0, 0), (1, 0), (-2, 0), (2, 0), (-1 - k, 1), (1 + k, 1)):
        bild.setze(x + a, y + b, farbe)
    if f % 50 > 3:
        bild.setze(x, y, F["k"])


def extra(bild, f, leer):
    pflanze(bild, f)
    for k, (dx, dy) in enumerate(KUGELN):
        t = PUSTET + k * TAKT + 3
        u = f - t
        if u >= 24:
            d = round(0.7 * math.sin(f * 0.07 + dy * 0.5))
            farbe = BUNT[k] if f < LEUCHTET or (f // 8 + k) % 3 else F["w"]
            kugel(bild, PX + dx + d, dy, farbe)
        elif u >= 0:                                    # die Blase schaukelt hinüber und wird bunt
            p = u / 24
            kugel(bild, 37 + (PX + dx - 37) * p, 8 + (dy - 8) * p + 1.4 * math.sin(p * 9), BUNT[k], blase=p < 0.8)
    seestern(bild, f)
    fisch(bild, f)


bilder = szene("kammer", [], [eff("ausruf", IDEE, 12, 30, 1), eff("herz", LEUCHTET + 8, 26, 38, 6)], ende=ENDE, hinten=hinten, extra=extra)
