"""Der kleine Drache frisst eine rote Paprika und speit eine rote Flamme, nach der Zitrone eine gelbe und nach der Blaubeere eine blaue. Da verschlingt er den ganzen Obstkorb auf einmal und speit ein kunterbuntes Feuerwerk."""
import math

from szene import eff, szene
from _buehne import draussen
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "drachenobst"
TITEL = "Der Obstdrache"
MODELL = "Opus 5.6"

NACHT = (16, 20, 88)
DRACHE = ["...zz.z.....", "...ggggg....", "z.gggwkgg...", "zggggkkggggg", ".zgggggggggo", "zgggg.gggggg", ".zggg.......", "zggbbbg.....", "zgbbbbgg....", "ggbbbbg.....", ".gggggg.....", ".gg..gg....."]
OFFEN = ["...zz.z.....", "...ggggg.gg.", "z.gggwkggggo", "zggggkkggg..", ".zgggggrr...", "zggggggrr...", ".zgg..ggggg.", "zggbbbg.....", "zgbbbbgg....", "ggbbbbg.....", ".gggggg.....", ".gg..gg....."]
BACKEN = ["...zz.z.....", "...ggggg....", "z.gggwkgg...", "zggggkkggggg", ".zgppgggggpo", "zggppggggppg", ".zgg.ggggg..", "zggbbbg.....", "zgbbbbgg....", "ggbbbbg.....", ".gggggg.....", ".gg..gg....."]
DF = {"g": (60, 200, 90), "b": (215, 245, 130), "z": (255, 150, 50), "w": (255, 255, 255), "k": (20, 14, 34), "o": (20, 90, 50), "r": (200, 40, 70), "p": (255, 130, 130)}
KORB, KORB_D = (215, 140, 70), (150, 90, 45)
ROT, GELB, BLAU = (255, 50, 50), (255, 225, 50), (70, 130, 255)
DX, KX = 9, 24                                          # Drache und Korb
# (Bild, in dem die Frucht losfliegt; Farbe innen; Farbe außen)
FRUCHT = ((20, ROT, (255, 150, 80)), (62, GELB, (255, 250, 190)), (104, BLAU, (150, 220, 255)))
KORB_T, SCHLUCKT, GRUMMELT, SPEIT, ENDE = 146, 160, 164, 184, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def frucht(bild, x, y, n):
    x, y = round(x), round(y)
    if n == 0:                                          # Paprika
        bild.rechteck(x - 1, y - 1, 3, 3, ROT)
        bild.setze(x, y - 2, (60, 190, 80))
    elif n == 1:                                        # Zitrone
        bild.rechteck(x - 1, y - 1, 3, 2, GELB)
        bild.setze(x - 2, y, GELB)
        bild.setze(x + 2, y - 1, GELB)
    else:                                               # Blaubeere
        bild.rechteck(x - 1, y - 1, 2, 2, BLAU)
        bild.setze(x - 1, y - 1, (190, 220, 255))


def flamme(bild, f, t, innen, aussen, x0=17):
    """Flamme aus dem Maul: wächst, flackert und verlischt."""
    u = f - t
    if not 0 <= u < 22:
        return
    lang = min(38, 4 + 4 * u) if u < 15 else max(2, 38 - (u - 14) * 5)
    dick = min(1, u / 6)
    for q in range(lang):
        p = q / 38
        h = dick * (0.6 + 3.6 * math.sin(math.pi * min(1, p * 0.95 + 0.05)) ** 1.4 * (0.4 + p))
        if (q // 3 + f // 2) % 2:
            h += 0.7
        h = min(h, 1.5 * math.sqrt(lang - q))           # vorn läuft sie rund aus
        for dy in range(-5, 6):
            if abs(dy) <= h:
                bild.setze(x0 + q, 5 + dy, innen if abs(dy) < h - 1.2 else aussen)


def extra(bild, f, leer):
    # der Korb mit Obst
    kx, ky = KX, 13
    gefressen = f >= SCHLUCKT
    if KORB_T <= f < SCHLUCKT:                          # der ganze Korb fliegt ins Maul
        p = (f - KORB_T) / (SCHLUCKT - KORB_T)
        kx, ky = bogen(p, KX, 13, DX + 8, 9, 3)
    if not gefressen:
        for n, (dx, dy) in enumerate(((-3, 0), (0, -1), (3, 0), (-1, 0), (2, 0))):
            bild.rechteck(round(kx + dx) - 1, round(ky) - 4 + dy, 2, 2, (ROT, GELB, BLAU, (90, 210, 90), (255, 150, 50))[n])
        for k in range(3):
            bild.rechteck(round(kx) - 5 + k // 2, round(ky) - 2 + k, 11 - 2 * (k // 2), 1, KORB if k != 1 else KORB_D)
    # der Drache
    z, wackelt = DRACHE, 0
    for t, innen, aussen in FRUCHT:
        if t - 2 <= f < t + 10:
            z = OFFEN
        elif t + 10 <= f < t + 18:
            z = BACKEN if (f // 2) % 2 else DRACHE      # kaut
        elif t + 18 <= f < t + 38:
            z = OFFEN
    if KORB_T - 2 <= f < SCHLUCKT:
        z = OFFEN
    elif SCHLUCKT <= f < SPEIT:
        z = BACKEN
        wackelt = (f // 2) % 2
    elif SPEIT <= f < SPEIT + 40:
        z = OFFEN
        wackelt = (f // 2) % 2 if f < SPEIT + 10 else 0
    z = list(z)
    if zu(f, 57, 14) or f > SPEIT + 44 and (f // 12) % 2:
        z[2] = z[2].replace("wk", "gg")
    farben = dict(DF)
    if GRUMMELT <= f < SPEIT:                           # im Bauch leuchtet es bunt
        farben["b"] = (ROT, GELB, BLAU, (255, 130, 220))[(f // 2) % 4]
    mal(bild, DX + wackelt, 13, z, farben)
    # Früchte fliegen ins Maul, dann kommt die Flamme in ihrer Farbe
    for n, (t, innen, aussen) in enumerate(FRUCHT):
        if t <= f < t + 10:
            x, y = bogen((f - t) / 10, KX, 8, DX + 6, 5, 3)
            frucht(bild, x, y, n)
        flamme(bild, f, t + 18, innen, aussen)
    # das kunterbunte Feuerwerk
    u = f - SPEIT
    if 0 <= u < 34:
        for q in range(3, min(44, 4 + 4 * u)):
            y = 5 + 1.6 * math.sin(q * 0.4 - f * 0.7) * min(1, q / 12)
            c = (ROT, (255, 150, 50), GELB, (90, 220, 100), BLAU, (230, 110, 255))[(q // 4 - f // 2) % 6]
            if u < 24 or q > (u - 24) * 5:
                bild.rechteck(17 + q, round(y) - (1 if q > 14 else 0), 1, 2 + (q > 14), c)
    for t, x, y, c, r in ((8, 34, 5, 0, 5), (14, 54, 5, 1, 5), (24, 44, 8, 2, 5), (32, 28, 4, 3, 4), (38, 57, 6, 0, 5), (44, 39, 5, 1, 5), (50, 50, 8, 3, 4)):
        strahlen(bild, f, SPEIT + t, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)), ((255, 130, 220), (255, 240, 200)))[c], r, NACHT, 22)


bilder = gerafft(szene("kammer", [], [eff("ausruf", 40, 12, 24, 0), eff("ausruf", SCHLUCKT + 6, 14, 24, 4)], ende=ENDE, hinten=hinten, extra=extra), 226)
