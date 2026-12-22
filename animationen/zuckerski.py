"""Die Maus schnallt sich zwei Zuckerstangen als Ski an und saust das verschneite Lebkuchendach hinunter bis vor die Nase des Hundes. Der schleckt die Ski auf, die Maus steht verdutzt auf ihren eigenen Füßen und bekommt zum Dank auch einen Schlecker."""
import math

from szene import eff, gestalt, szene
from _buehne import weich

NAME = "zuckerski"
TITEL = "Die Zuckerski"
MODELL = "Opus 5.6"

WAND, TISCH, KANTE = (30, 18, 60), (180, 110, 40), (110, 60, 14)
KUCHEN, KUCHEN_D, GUSS = (176, 92, 24), (120, 56, 10), (245, 248, 255)
ROT, WEISS = (240, 20, 45), (255, 255, 255)
PERLEN = ((4, 10, (255, 60, 160)), (12, 11, (60, 200, 255)), (7, 13, (255, 210, 0)), (18, 13, (90, 230, 110)))
MAUS, MF = [gestalt("maeuschen", "geht", k)[0] for k in range(2)], {**gestalt("maeuschen")[1], "d": (255, 170, 150)}
HF = {"c": (238, 214, 170), "b": (170, 92, 34), "k": (14, 8, 16), "w": (255, 255, 255), "z": (255, 90, 130), "s": (205, 176, 128)}
# der Hund liegt rechts und schaut nach links
HUND = ["....bbccccbb..", "...bbccccccbb.", "...bbkwcckwbb.", "..cbbkkcckkbb.", ".cccccccccccb.", "kkccccccccccc.", "kkccccccccccc.", ".cccccccccccc.", "..sccccccccccc"]
HX, HY = 50, 5
STEIGT, STOESST, SAUST, BREMST, STEHT, LECK, LETZT, STAUNT, KUSS, FROH, ENDE = 12, 26, 32, 72, 84, (98, 114, 130), 144, 148, 178, 196, 242


def dach(x):
    """Höhe des Zuckergusses an der Stelle x: das Dach fällt ab, unten läuft es auf dem Tisch aus."""
    return 7 + 6.6 * weich(x, -4, 33)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        for x in range(0, 32):
            y = round(dach(x))
            b.rechteck(x, y, 1, 14 - y, KUCHEN)
            b.rechteck(x, y, 1, 2 if x < 26 else 1, GUSS)
        for x, y, farbe in PERLEN:
            b.setze(x, y, farbe)
        b.rechteck(0, 14, 64, 1, TISCH)
        b.rechteck(0, 15, 64, 1, KANTE)


def ort(f):
    """Mitte der Ski."""
    if f < SAUST:
        return 6 + (1 if STOESST <= f and (f // 2) % 2 else 0)
    p = (f - SAUST) / (STEHT - SAUST)
    return 6 + 33 * (1 - (1 - min(1, p)) ** 1.7)


def ski(bild, x, lang, luft):
    """Zwei Zuckerstangen, vorn hochgebogen; lang = so viel ist noch übrig."""
    for i in range(lang):
        px = x - 5 + i
        y = min(13, round(dach(px))) - 1 - luft
        bild.setze(px, y, ROT if (i // 2) % 2 else WEISS)
    if lang >= 11:
        y = min(13, round(dach(x + 5))) - 1 - luft
        bild.setze(x + 6, y - 1, ROT)
        bild.setze(x + 6, y - 2, WEISS)
        bild.setze(x + 5, y - 3, ROT)


def extra(bild, f, leer):
    x = round(ort(f))
    # ein kleiner Hopser über die Kante
    u = f - SAUST - 14
    luft = round(3 * math.sin(math.pi * u / 14)) if 0 <= u < 14 else 0
    n = sum(f >= t + 9 for t in LECK)
    lang = (11, 8, 4, 0)[n]
    ski(bild, x, lang, luft)
    auf = 1 if n < 3 else 0
    y = min(13, round(dach(x))) - auf - luft - 1
    if n == 3:                                          # plumps, auf die eigenen Füße
        y = 13
    z, links = MAUS[0], False
    if f < STEIGT:
        y -= round(math.sin(math.pi * f / STEIGT))
    elif STOESST <= f < SAUST:
        z = MAUS[(f // 2) % 2]
    if STAUNT <= f < KUSS + 8:
        bild.figur(x - 2, y - 5, gestalt("maeuschen", "schreck")[0], MF)
    else:
        if f >= FROH:
            y -= round(2.2 * abs(math.sin((f - FROH) * 0.28)))
        bild.figur(x - 4, y - 5, z, MF)
    if SAUST + 4 <= f < STEHT:                          # der Zucker stiebt
        for k in range(4):
            v = (f + k * 3) % 9
            px = x - 7 - v
            if px > 0:
                bild.setze(px, min(13, round(dach(px))) - 1 - (v * (9 - v)) // 8, GUSS)
    # der Hund
    wach = f >= SAUST + 10
    kau = STAUNT - 6 <= f < KUSS - 6 and (f // 4) % 2
    froh = f >= FROH
    hopp = 1 if froh and (f // 5) % 2 else 0
    bild.figur(HX, HY - hopp + kau, HUND[: 9 - kau], HF)
    if not wach or froh or kau or f % 53 < 3:           # die Augen zu
        for ex in (HX + 5, HX + 9):
            bild.rechteck(ex, HY + 2 - hopp + kau, 2, 1, HF["c"])
            bild.rechteck(ex, HY + 3 - hopp + kau, 2, 1, HF["k"])
    for t in LECK + (KUSS,):                            # schleck!
        u = f - t
        if 0 <= u < 14:
            w = round(9 * math.sin(math.pi * u / 14))
            zy = 12 if t != KUSS else 9
            h = 2 if t != KUSS else 3
            bild.rechteck(HX + 1 - w, zy, w + 1, h, HF["z"])
            if w > 2:                                   # vorn ist die Zunge rund
                bild.rechteck(HX - w, zy + (h - 1) // 2, 1, h - 1, HF["z"])
    if froh or f >= LETZT:
        bild.rechteck(HX + 2, HY + 7 - hopp + kau, 4, 1, HF["z"] if froh else HF["k"])


bilder = szene("kammer", [], [eff("ausruf", SAUST + 10, 12, 48, 1), eff("frage", STAUNT + 2, 24, 40, 1), eff("herz", FROH, 26, 45, 2)], ende=ENDE, hinten=hinten, extra=extra)
