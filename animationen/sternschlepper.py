"""Das Kamel setzt sich müde in den Sand und will keinen Schritt mehr gehen, da werfen die drei Könige ein Seil um den großen Stern. Der zieht sie samt Kamel auf dem Teppich wie einen Schlitten über die Dünen bis zum Stall."""
import math

from szene import eff, szene
from _buehne import weich
from _form import strich
from _stell import zu

NAME = "sternschlepper"
TITEL = "Der Sternschlepper"
MODELL = "Opus 5.6"

HIMMEL, SAND, SAND_D, DUENE = (14, 18, 84), (225, 175, 95), (150, 100, 45), (110, 76, 60)
STERN, SEIL = (255, 225, 80), (240, 215, 170)
KC = {"c": (228, 160, 88), "d": (165, 100, 45), "k": (15, 10, 15), "r": (230, 30, 60), "y": (255, 210, 60)}
# Kamel, Blick nach rechts; die Beine kommen dazu
KAMEL = ["..........ccc.", "..........ckcc", "...cc.....cccc", "..cccc....cc..", ".crrrrc..ccc..", "ccyyyycccccc..", "ccccccccccc...", ".ccccccccc...."]
KOENIGE = [{"r": (225, 35, 60), "h": (245, 200, 165)}, {"r": (60, 130, 255), "h": (150, 92, 54)}, {"r": (60, 200, 95), "h": (215, 155, 110)}]
KOENIG = ["y.y.y", "yyyyy", ".hhk.", ".hhh.", ".rrr.", "rrrrr", "rrrrr", "rrrrr"]
SETZT, SCHIEBT, WIRFT, FEST, ZIEHT, HAELT, FREUT, ENDE = 26, 36, 62, 74, 82, 158, 162, 198


def fahrt(f):
    """Zurückgelegter Weg in Pixeln: erst zu Fuß, dann im Schlepp."""
    zu_fuss = 0.4 * min(f, SETZT)
    p = min(1, max(0, (f - ZIEHT) / (HAELT - ZIEHT)))
    return zu_fuss + 173.6 * (p * p * (3 - 2 * p))


ENDWEG = fahrt(ENDE)


def hinten(bild, f, leer):
    for b, g in ((bild, f), (leer, 0 if f < ENDE // 2 else ENDE)):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        w = fahrt(g)
        for x0 in range(-60, 300, 46):                  # ferne Dünen ziehen vorbei
            x = round(x0 - w * 0.5)
            for k, halb in enumerate((5, 11)):
                b.rechteck(x - halb, 11 + k, 2 * halb, 1, DUENE)
        b.rechteck(0, 13, 64, 1, SAND)
        b.rechteck(0, 14, 64, 2, SAND_D)


def stall(bild, f):
    x = round(48 + ENDWEG - fahrt(f))
    if x > 66:
        return
    bild.rechteck(x, 7, 15, 6, (120, 62, 24))
    for k in range(3):
        bild.rechteck(x + 3 - 2 * k, 4 + k, 9 + 4 * k, 1, (190, 120, 55))
    bild.rechteck(x + 4, 9, 7, 4, (255, 215, 110))      # warmes Licht, darin die Krippe
    bild.rechteck(x + 5, 11, 5, 1, (150, 80, 30))
    bild.rechteck(x + 6, 10, 3, 1, (255, 255, 255))
    bild.setze(x + 5, 12, (150, 80, 30))
    bild.setze(x + 9, 12, (150, 80, 30))


def stern(bild, f):
    zieht = ZIEHT <= f < HAELT
    x, y = 55, 3 - weich(f, HAELT - 14, HAELT)          # zuletzt sitzt er auf dem Stalldach
    y = round(y)
    if FEST <= f < ZIEHT:
        x += (f // 2) % 2
    elif zieht:
        x = 55 + round(math.sin(f * 0.3))
    if zieht:                                           # er legt sich ins Zeug und zieht einen Schweif
        for k in range(3):
            bild.setze(x - 4 - 3 * k, y - 1 + (k + f // 3) % 3, (255, 190, 60))
    bild.rechteck(x - 1, y - 2, 3, 5, STERN)
    bild.rechteck(x - 2, y - 1, 5, 3, STERN)
    bild.rechteck(x - 3, y, 7, 1, STERN)
    bild.rechteck(x, y - 3, 1, 7, STERN)
    bild.setze(x - 1, y, (90, 50, 0))
    bild.setze(x + 1, y, (90, 50, 0))
    return x, y


def kamel(bild, f, x):
    steht = f < SETZT
    tief = 0 if steht else min(3, (f - SETZT) // 3)
    y = 2 + tief
    if steht and (f // 6) % 2:
        y += 0
    bild.figur(x, y, KAMEL, KC)
    if tief < 3:
        for k, bx in enumerate((1, 3, 7, 9)):
            d = (f // 5 + k) % 2 if steht else 0
            bild.rechteck(x + bx + d, y + 8, 1, 3 - tief, KC["d"] if k % 2 else KC["c"])
    if zu(f, 40) or SETZT + 6 <= f < FEST and (f // 20) % 2:
        bild.setze(x + 11, y + 1, KC["d"])


def koenige(bild, f, x):
    for n, c in enumerate(KOENIGE):
        kx, y = x + 6 * n, 12
        if f < SETZT:
            y -= (f // 5 + n) % 2
        elif SCHIEBT <= f < WIRFT - 6:                  # sie drücken und schieben, es rührt sich nicht
            kx += (f // 3) % 2
        elif ZIEHT <= f < HAELT:
            y -= (f // 4 + n) % 3 == 0
        elif f >= FREUT:
            y -= (f // 6 + n) % 2
        bild.figur(kx, y - 7, KOENIG, {**c, "y": (255, 205, 40), "k": (15, 10, 15)})


def extra(bild, f, leer):
    x0 = 3
    bild.rechteck(x0 - 1, 13, 38, 1, (215, 30, 75))     # der fliegende Teppich, der gar nicht fliegt
    for x in (x0 - 1, x0 + 35):
        bild.rechteck(x, 13, 2, 1, (255, 225, 90))
    if ZIEHT <= f < HAELT:                              # der Sand stiebt
        for k in range(4):
            u = (f + 3 * k) % 12
            if x0 - 2 - u // 3 >= 0:
                bild.setze(x0 - 2 - u // 3, 13 - u // 3, SAND)
    sx, sy = stern(bild, f)
    stall(bild, f)
    hx, hy = x0 + 16, 8                                 # die Hand des vordersten Königs
    if WIRFT <= f < FEST:
        p = weich(f, WIRFT, FEST)
        ex, ey = hx + (sx - hx) * p, hy + (sy - hy) * p - 12 * p * (1 - p)
        strich(bild, [(hx, hy), ((hx + ex) / 2, (hy + ey) / 2 - 2 * (1 - p)), (ex, ey)], SEIL)
        for dx, dy in ((-1, -1), (0, -1), (1, -1), (-1, 1), (0, 1), (1, 1), (-2, 0), (2, 0)):
            bild.setze(ex + dx, ey + dy, SEIL)
    elif FEST <= f < HAELT:
        strich(bild, [(hx, hy - 3), (sx - 3, sy + 1)], SEIL)
        bild.rechteck(sx - 2, sy + 1, 5, 1, SEIL)
    koenige(bild, f, x0)
    kamel(bild, f, x0 + 21)


bilder = szene("kammer", [], [eff("frage", SETZT + 14, 14, 13, 0), eff("ausruf", WIRFT - 14, 12, 16, 0), eff("herz", FREUT + 2, 32, 43, 3)], ende=ENDE, hinten=hinten, extra=extra)
