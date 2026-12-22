"""Dem kleinen Engel rutscht der Heiligenschein vom Kopf und rollt wie ein Reifen davon, geradewegs auf den Hund zu, der einen Knochen stibitzt hat. Dem wachsen auf der Stelle kleine Flügel, und er schwebt verdutzt zum Engel auf die Wolke."""
import math

from szene import eff, gestalt, szene
from _buehne import draussen, weich

NAME = "heiligenschein"
TITEL = "Der verlorene Heiligenschein"
MODELL = "Opus 5.6"

HIMMEL, WOLKE, WOLKE_D, GOLD, GOLD_H = (34, 52, 140), (225, 232, 252), (150, 170, 225), (255, 205, 40), (255, 245, 170)
E = {"h": (255, 190, 60), "s": (255, 215, 180), "k": (30, 24, 60), "w": (255, 255, 255), "f": (150, 215, 255), "r": (255, 120, 130)}
ENGEL = ["..hhhhh..", ".hhhhhhh.", ".hskskhh.", "f.sssss.f", "ff.wrw.ff", "fffwwwfff", ".fwwwwwf.", "..wwwww.."]
FLUEGEL = [["ff...", ".fff.", "..fff", "...ff"], [".....", "..fff", "ffff.", ".ff.."]]
KNOCHEN = ["b...b", "bbbbb", "b...b"]
WX, WY = 2, 10                                          # die Wolke des Engels: linke Kante, Oberkante
DOG = 46
RUTSCHT, FAELLT, UNTEN, TRIFFT, SITZT, FLUEGEL_DA, HEBT, OBEN, ENDE = 26, 36, 52, 92, 104, 112, 128, 178, 244


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((29, 2), (43, 1), (59, 4)):
            b.setze(x, y, (240, 240, 200))
        b.rechteck(WX, WY, 27, 2, WOLKE)
        b.rechteck(WX + 2, WY - 1, 7, 1, WOLKE)
        b.rechteck(WX + 13, WY - 1, 10, 1, WOLKE)
        b.rechteck(WX + 2, WY + 2, 22, 1, WOLKE_D)


def ring_liegend(bild, x, y):
    """Der Heiligenschein über einem Kopf, Mitte bei (x, y)."""
    bild.rechteck(x - 2, y - 1, 5, 1, GOLD_H)
    bild.setze(x - 3, y, GOLD)
    bild.setze(x + 3, y, GOLD)
    bild.rechteck(x - 2, y + 1, 5, 1, GOLD)


def ring_rollend(bild, x, y, f):
    """Als Reifen, 7 Pixel hoch, unten bei y."""
    for dx, dy in ((-1, 0), (0, 0), (1, 0), (-2, 1), (2, 1), (-3, 2), (3, 2), (-3, 3), (3, 3), (-3, 4), (3, 4), (-2, 5), (2, 5), (-1, 6), (0, 6), (1, 6)):
        bild.setze(x + dx, y - 6 + dy, GOLD)
    w = f * 0.35
    bild.setze(x + 3 * math.cos(w), y - 3 + 3 * math.sin(w), GOLD_H)


def engel(bild, f):
    x, y = 4, WY - 8
    z = list(ENGEL)
    if (f // 6) % 2 and f > FAELLT:
        z[3], z[6] = "..sssss..", "ffwwwwwff"
    bild.figur(x, y, z, E)
    if f % 56 in (40, 41, 42):
        bild.setze(x + 3, y + 2, E["s"])
        bild.setze(x + 5, y + 2, E["s"])


def ring_ort(f):
    if f < UNTEN:                                       # er kippt über den Rand der Wolke
        p = (f - FAELLT) / (UNTEN - FAELLT)
        return 20 + 9 * p, 8 + 5 * p * p
    p = (f - UNTEN) / (TRIFFT - UNTEN)
    y = 13 - 3 * abs(math.sin(p * math.pi * 2.5)) * (1 - 0.6 * p)
    return 29 + (DOG - 9 - 29) * p, y


def hund_ort(f):
    """Mitte und Fußzeile des Hundes."""
    if f < HEBT:
        return DOG, 13
    p = weich(f, HEBT, OBEN)
    x, y = DOG + (22 - DOG) * p, 13 + (WY - 1 - 13) * p - 2.5 * math.sin(math.pi * p)
    return x, y


def hund(bild, f):
    x, y = hund_ort(f)
    x, y = round(x), round(y)
    fliegt = HEBT <= f < OBEN
    z, c = gestalt("hund", "geht", (f // 4) % 2) if fliegt else gestalt("hund", "steht")
    b = len(z[0])
    oben = y - len(z) + 1
    links = x - b // 2
    bild.figur(links, oben, z, c, spiegeln=True)
    if f >= FLUEGEL_DA:                                 # kleine Flügel auf dem Rücken
        w = FLUEGEL[(f // (3 if fliegt else 8)) % 2]
        gross = f >= FLUEGEL_DA + 6
        bild.figur(links + 5, oben - 2 if gross else oben - 1, w if gross else w[1:3], {"f": (190, 230, 255)}, spiegeln=False)
    if f >= SITZT:
        ring_liegend(bild, links + 3, max(1, oben - 3))
    return links, oben


def extra(bild, f, leer):
    engel(bild, f)
    links, oben = hund(bild, f)
    kau = (f // 8) % 2 if f < TRIFFT - 10 else 0
    bild.figur(links - 3, oben + 3 + kau, KNOCHEN, {"b": (255, 250, 230)})
    if f < FAELLT:                                      # noch sitzt er, dann rutscht er schief
        p = weich(f, RUTSCHT, FAELLT)
        ring_liegend(bild, round(8 + 11 * p), 1 + round(5 * p))
    elif f < TRIFFT:
        x, y = ring_ort(f)
        ring_rollend(bild, round(x), round(y), f)
    elif f < SITZT:                                     # hopp, auf den Kopf des Hundes
        p = (f - TRIFFT) / (SITZT - TRIFFT)
        ring_rollend(bild, round(DOG - 9 + 6 * p), round(12 - 7 * p - 4 * p * (1 - p)), f)


bilder = szene("kammer", [], [eff("ausruf", FAELLT + 4, 18, 16, 0), eff("frage", SITZT + 2, 20, 34, 2), eff("herz", OBEN + 8, 26, 33, 5), eff("herz", OBEN + 34, 24, 33, 5)], ende=ENDE, hinten=hinten, extra=extra)
