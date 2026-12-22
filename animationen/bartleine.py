"""Der Weihnachtsmann schläft im Sitzen, die Maus spannt seinen langen Bart quer durch die Stube und hängt bunte Socken daran zum Trocknen. Da wacht er auf, muss lachen, und alle Socken hüpfen mit."""
import math

from szene import eff, gestalt, schnarchen, szene
from _buehne import weich

NAME = "bartleine"
TITEL = "Die Bartleine"
MODELL = "Opus 5.6"

WAND, DIELE, FUGE = (24, 18, 58), (120, 60, 14), (70, 32, 6)
SESSEL, HAKEN, KLAMMER = (0, 96, 80), (255, 190, 40), (255, 170, 60)
F = {"r": (225, 15, 30), "w": (250, 250, 255), "h": (240, 194, 160), "k": (16, 10, 14), "n": (255, 130, 110), "g": (255, 200, 0), "d": (150, 8, 24), "m": (120, 10, 30), "c": (255, 150, 130)}
# der Weihnachtsmann sitzt links im Sessel, Blick nach rechts
KOPF = {"zu": [".....rrrr....", "...rrrrrrr...", "w.rrrrrrrrr..", "wwwwwwwwwwww.", "..whhhhhhhh..", "..whhkkhkkh..", "..wwhhhhnnh..", "..wwwwwwwwww.", "..wwwwwwwwwww"],
        "auf": [".....rrrr....", "...rrrrrrr...", "w.rrrrrrrrr..", "wwwwwwwwwwww.", "..whwkhwkhh..", "..whwkhwkhh..", "..wwhhhhnnh..", "..wwwwwwwwww.", "..wwwwwwwwwww"],
        "lacht": [".....rrrr....", "...rrrrrrr...", "w.rrrrrrrrr..", "wwwwwwwwwwww.", "..whhkhhhkh..", "..whkhkhkhk..", "..wwchhhnnc..", "..wwwwwwwwww.", "..wwwmmmmwwww"]}
MAUS, MF = [gestalt("maeuschen", "geht", k)[0] for k in range(2)], {**gestalt("maeuschen")[1], "d": (255, 170, 150)}
SOCKE = ["sss", "ccc", "cccc", ".ccc"]
SOCKEN = ((24, (255, 210, 0)), (33, (40, 150, 255)), (42, (255, 60, 160)), (51, (60, 220, 90)))
BX, BY, HX = 13, 7, 61                                  # hier beginnt der Bart, dort steckt der Haken
FASST, ZIEHT, FEST, HAENGT, WACHT, LACHT, ENDE = 22, 32, 70, (82, 97, 112, 127), 146, 158, 226


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, DIELE)
        b.rechteck(0, 15, 64, 1, FUGE)
        b.rechteck(0, 3, 3, 11, SESSEL)
        b.rechteck(HX + 1, 3, 1, 3, HAKEN)


def bartende(f):
    """Spitze des Bartes: erst hängt er herunter, dann zieht ihn die Maus nach rechts."""
    if f < ZIEHT:
        return BX + 4, 12
    p = weich(f, ZIEHT, FEST - 8)
    return BX + 4 + (HX - BX - 4) * p, 12 - 8 * weich(f, FEST - 12, FEST)


def leine(x, f):
    """Höhe des Bartes an der Stelle x; beim Lachen hüpft er."""
    ex, ey = bartende(f)
    p = min(1, max(0, (x - BX) / max(1, ex - BX)))
    y = BY + (ey - BY) * p
    if f >= FEST:
        n = sum(f >= t for t in HAENGT)
        y += 0.4 * n * math.sin(math.pi * p)
    if f >= LACHT:
        y += 1.2 * math.sin((f - LACHT) * 0.55) * math.sin(math.pi * p)
    return y


def bart(bild, f):
    ex, ey = bartende(f)
    if f < ZIEHT:
        bild.figur(BX - 4, BY + 1, ["...wwwww.", "....wwww.", "....wwww.", ".....www.", "......w.."], F)
        return
    for x in range(BX, round(ex) + 1):
        bild.rechteck(x, round(leine(x, f)), 1, 2, F["w"])
    if f < FEST - 8:
        bild.figur(BX - 4, BY + 1, ["....www", "....ww.", "....w.."], F)


def socken(bild, f):
    for (x, farbe), t in zip(SOCKEN, HAENGT):
        if f >= t:
            y = round(leine(x + 1, f)) + 1
            z = 0
            if f >= LACHT:                              # und die Socken tanzen
                z = round(0.9 * math.sin(f * 0.55 + x))
            bild.rechteck(x + 1, y - 1, 1, 2, KLAMMER)
            for k, reihe in enumerate(SOCKE):
                for dx, c in enumerate(reihe):
                    if c != ".":
                        bild.setze(x + dx + (z if k > 1 else 0), y + 1 + k, F["w"] if c == "s" else farbe)


def maeuse(bild, f):
    if f < WACHT + 6:                                   # sie zieht den Bart zum Haken
        ex, ey = bartende(f)
        if f < FASST:
            x, k = 40 - 19 * weich(f, 0, FASST), (f // 3) % 2
            bild.figur(round(x), 8, MAUS[k], MF, spiegeln=True)
        elif f < FEST:
            hopp = round(3 * math.sin(math.pi * weich(f, FEST - 14, FEST)))
            bild.figur(min(56, round(ex) - 1), 8 - hopp, MAUS[(f // 2) % 2 if f >= ZIEHT else 0], MF, spiegeln=False)
        elif f < FEST + 8:
            bild.figur(56, 8, MAUS[0], MF, spiegeln=True)
    # dann hängt sie die Socken auf
    if FEST + 8 <= f < WACHT + 6:
        n = min(3, sum(f >= t + 6 for t in HAENGT))
        ziel, t = SOCKEN[n][0] + 4, HAENGT[n]
        von = 56 if n == 0 else SOCKEN[n - 1][0] + 4
        start = FEST + 8 if n == 0 else HAENGT[n - 1] + 6
        if f < HAENGT[3] + 6:
            x = von + (ziel - von) * weich(f, start, t - 3)
            bild.figur(round(x), 7 if t - 3 <= f < t + 3 else 8, MAUS[(f // 2) % 2], MF, spiegeln=x > ziel or f >= t - 3)
            if f < t:
                y = 8 if f < t - 3 else 7
                bild.rechteck(round(x) - 1, y - 1, 3, 3, SOCKEN[n][1])


def weihnachtsmann(bild, f):
    lacht = f >= LACHT
    hopp = 1 if lacht and (f // 3) % 2 else 0
    atmet = 1 if f < WACHT and (f // 16) % 2 else 0
    bild.rechteck(2, 9, 12, 5, F["r"])
    bild.rechteck(2, 12, 12, 1, F["k"])
    bild.rechteck(7, 12, 2, 1, F["g"])
    bild.rechteck(12, 12, 6, 2, F["r"])                 # die Beine mit den Stiefeln
    bild.rechteck(17, 11, 2, 3, F["k"])
    bild.figur(2, 0 + (atmet if not lacht else hopp), KOPF["lacht" if lacht else "auf" if f >= WACHT else "zu"], F)


def extra(bild, f, leer):
    weihnachtsmann(bild, f)
    bart(bild, f)
    socken(bild, f)
    maeuse(bild, f)
    if f < WACHT - 4:
        schnarchen(bild, f, 17, 3)


bilder = szene("kammer", [], [eff("ausruf", WACHT, 12, 18, 0), eff("herz", LACHT + 10, 24, 22, 3)], ende=ENDE, hinten=hinten, extra=extra)
