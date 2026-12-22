"""Vor der kleinen Maus stehen lauter große Bären und schauen dem Feuerwerk zu, sie hüpft und sieht nichts. Da holt sie sich Stelzen und wackelt hoch über allen Köpfen, bis sie das Gleichgewicht verliert und genau auf dem Kopf des größten Bären landet, dem besten Platz von allen."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _stell import bluete, stell, weg

NAME = "stelzenmaus"
TITEL = "Die Stelzenmaus"
MODELL = "Opus 5.6"

HIMMEL = (16, 22, 92)
# Bären von hinten: Ohren, runder Rücken, Schwänzchen
BAER = [".oo....oo..", ".obbbbbbo..", ".bbbbbbbb..", ".bbbbbbbb..", ".bbbbbbbbb.", "bbbbbbbbbbb", "bbbbssbbbbb", "bbbbssbbbbb", ".bbbbbbbbb.", ".bbb...bbb."]
FARBEN = [{"b": (150, 86, 44), "o": (196, 128, 76), "s": (205, 145, 95)}, {"b": (228, 232, 245), "o": (180, 190, 220), "s": (255, 255, 255)}, {"b": (186, 112, 50), "o": (230, 165, 95), "s": (240, 190, 125)}]
BX = [27, 41, 55]                                       # Mitte der Bären
HOLZ, HOLZ_D = (240, 190, 100), (190, 120, 50)
HUEPFT, GEHT, HOLT, LAEUFT, KIPPT, SITZT, FREUT, ENDE = 20, 54, 70, 92, 142, 158, 166, 226
FEUER = [(4, 34, 0), (26, 48, 1), (48, 34, 2), (72, 48, 3), (96, 34, 4), (120, 48, 0), (144, 57, 1), (168, 26, 2), (186, 56, 3)]
BUNT = [(255, 90, 120), (255, 225, 80), (90, 230, 255), (190, 130, 255), (110, 240, 130)]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for t, x, c in FEUER:
        bluete(bild, f, t, x, 4, BUNT[c], HIMMEL, 5)


def baeren(bild, f):
    for n, x in enumerate(BX):
        wiegt = 1 if (f // 16 + n) % 3 == 0 else 0
        z = list(BAER)
        if n == 1 and SITZT <= f < SITZT + 8:           # plumps, der mittlere duckt sich kurz
            z = z[:3] + z[4:]
            wiegt = 0
        mal(bild, x + wiegt * (0 if n == 1 and f >= KIPPT else 1), 13, z, FARBEN[n])


def maus(bild, f):
    if f < HUEPFT:
        x, laeuft, _ = weg(f, [(0, -6), (HUEPFT - 4, 13), (HUEPFT, 13)])
        stell(bild, "maeuschen", x, 13, "geht" if laeuft else "steht", f // 4)
    elif f < GEHT:                                      # hopp, hopp – zu klein
        stell(bild, "maeuschen", 13, 13 - 4 * abs(math.sin((f - HUEPFT) * math.pi / 12)), "steht")
    elif f < HOLT:                                      # hinaus …
        stell(bild, "maeuschen", 13 - 22 * weich(f, GEHT, HOLT), 13, "geht", f // 3, True)
    elif f < KIPPT:                                     # … und auf Stelzen wieder herein
        p = weich(f, HOLT, LAEUFT + 20)
        x = -8 + 25 * p
        if f >= LAEUFT + 20:                            # sie schwankt vor und zurück
            x = 17 - 1.5 * math.sin((f - LAEUFT - 20) * 0.12)
        wackelt = round(1.1 * math.sin(f * 0.3))
        stelzen(bild, x, f, wackelt)
        stell(bild, "maeuschen", x + wackelt, 6, "steht")
    elif f < SITZT:                                     # hui!
        p = (f - KIPPT) / (SITZT - KIPPT)
        x = 17 + (BX[1] - 17) * p
        y = 6 - p - 2 * p * (1 - p)
        stelzen_fallen(bild, f, p)
        stell(bild, "maeuschen", x, y, "schreck")
    else:                                               # der beste Platz von allen
        y = 5 + (1 if f < SITZT + 8 else 0)
        stell(bild, "maeuschen", BX[1], y, "steht")
        if f >= FREUT and (f // 7) % 2:                 # sie winkt mit den Pfoten
            bild.setze(BX[1] - 4, 2, (165, 165, 180))
            bild.setze(BX[1] + 3, 2, (165, 165, 180))
        stelzen_liegen(bild)


def stelzen(bild, x, f, wackelt):
    for k, dx in enumerate((-2, 1)):
        hebt = (f // 6 + k) % 2
        for q in range(7 - hebt):
            bild.setze(x + dx + wackelt * (1 - q / 6), 7 + q, HOLZ if k else HOLZ_D)
        bild.setze(x + dx + 1 + wackelt, 8, HOLZ)


def stelzen_fallen(bild, f, p):
    w = math.pi / 2 * p
    for k, dx in enumerate((-2, 1)):
        for q in range(7):
            bild.setze(17 + dx - 4 * p - q * math.sin(w), 13 - q * math.cos(w), HOLZ if k else HOLZ_D)


def stelzen_liegen(bild):
    bild.rechteck(5, 13, 8, 1, HOLZ_D)
    bild.rechteck(8, 12, 8, 1, HOLZ)


def extra(bild, f, leer):
    baeren(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("frage", HUEPFT + 26, 14, 8, 1), eff("ausruf", KIPPT, 14, 10, 1), eff("herz", FREUT + 6, 30, 32, 2)], ende=ENDE, hinten=hinten, extra=extra)
