"""Der Bär will schlafen, doch seine Decke ist zu kurz: Zieht er sie an die Nase, frieren die Füße, zieht er sie an die Füße, friert die Nase. Da deckt ihn der Schnee ganz sanft von oben bis unten zu."""
import math

from szene import eff, schnarchen, szene
from _buehne import draussen, weich

NAME = "kurze_decke"
TITEL = "Die kurze Decke"
MODELL = "Opus 5.6"

HIMMEL = (14, 36, 104)
FELL, FELL_H, SCHNAUZE, NASE, FUSS = (150, 78, 26), (190, 110, 46), (226, 178, 120), (14, 8, 12), (226, 160, 110)
DECKE, PUNKT, SAUM = (225, 20, 60), (255, 200, 60), (255, 235, 235)
SCHNEE, SCHNEE_D, BLAU = (238, 243, 255), (180, 194, 235), (120, 200, 255)
BX = 8                                                  # hier liegt die Nasenspitze, die Füße sind rechts
FRIERT1, ZIEHT1, NASE1, ZIEHT2, FUSS2, ZIEHT3, SEUFZT, SCHNEIT, DECKT, WARM, ENDE = 14, 34, 54, 78, 98, 122, 142, 156, 172, 212, 250


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def decke_x(f):
    """Linke Kante der Decke: Sie reicht immer nur bis zur Nase oder bis zu den Füßen."""
    x = 20
    for t, ziel in ((ZIEHT1, 32), (ZIEHT2, 20), (ZIEHT3, 32), (SEUFZT + 4, 26)):
        x += (ziel - x) * weich(f, t, t + 10)
    return round(x)


def baer(bild, f):
    zittert = f < WARM - 14 and (f // 2) % 2
    atmet = 1 if f >= WARM and (f // 16) % 2 else 0
    # der Leib: ein großer runder Buckel
    for x in range(20, 50):
        h = round(7.6 * math.sin(math.pi * (x - 14) / 41)) + atmet * (26 < x < 44)
        bild.rechteck(x, 14 - h, 1, h, FELL)
    # der Kopf links
    frei_nase = decke_x(f) > 24 and f < DECKT + 10
    kx = BX + (zittert if frei_nase and ZIEHT1 + 10 <= f < SEUFZT else 0)
    bild.rechteck(kx + 4, 7, 11, 7, FELL)
    bild.rechteck(kx + 5, 6, 9, 1, FELL)
    bild.rechteck(kx + 5, 4, 3, 2, FELL_H)              # die Ohren
    bild.rechteck(kx + 11, 4, 3, 2, FELL_H)
    bild.rechteck(kx, 10, 7, 4, SCHNAUZE)
    friert = frei_nase and (ZIEHT1 + 10 <= f < ZIEHT2 + 4 or ZIEHT3 + 10 <= f < SEUFZT)
    bild.rechteck(kx - 1, 10, 3, 2, BLAU if friert and (f // 6) % 2 else NASE)
    if f >= DECKT + 14 or f % 59 < 3:
        for ax in (kx + 5, kx + 10):
            bild.rechteck(ax, 9, 2, 1, NASE)
    elif friert or FRIERT1 <= f < ZIEHT1 + 4 or ZIEHT2 + 10 <= f < ZIEHT3 + 4:         # brrr, zusammengekniffen
        for ax, s in ((kx + 5, 0), (kx + 9, 1)):
            for d, y in ((0, 8), (1, 9), (0, 10)):
                bild.setze(ax + (d if s == 0 else 2 - d), y, NASE)
    else:
        for ax in (kx + 5, kx + 10):
            bild.rechteck(ax, 8, 2, 2, (255, 255, 255))
            bild.rechteck(ax + (1 if f > ZIEHT3 else 0), 9 if f < SEUFZT else 8, 1, 1, NASE)
    if f >= WARM:
        bild.rechteck(kx + 3, 13, 3, 1, (150, 50, 40))
    # die Füße rechts
    frei_fuss = decke_x(f) < 26 and f < DECKT + 20
    d = zittert if frei_fuss else 0
    for fx in (49, 54):
        hoch = 5 if fx == 49 else 6
        bild.rechteck(fx + d, 14 - hoch, 4, hoch, FELL_H)
        blau = frei_fuss and f < SEUFZT and (f // 6) % 2 and not (NASE1 <= f < ZIEHT2 + 8)
        bild.rechteck(fx + 1 + d, 14 - hoch + 2, 2, 2, BLAU if blau else FUSS)
        for z in (0, 2):
            bild.setze(fx + z + d, 14 - hoch, BLAU if blau else FUSS)
    return kx


def decke(bild, f):
    x0 = decke_x(f)
    for x in range(x0, x0 + 28):
        t = min(x, 57)
        h = round(7.6 * math.sin(math.pi * (min(t, 48) - 14) / 41)) + 1
        if x > 48:
            h = max(h, 7)
        farbe = SAUM if x in (x0, x0 + 27) else DECKE
        bild.rechteck(x, 14 - h, 1, h, farbe)
        if (x - x0) % 6 == 3:
            bild.setze(x, 14 - h + 2, PUNKT)
            if h > 5:
                bild.setze(x, 14 - h + 5, PUNKT)
    if any(t <= f < t + 10 for t in (ZIEHT1, ZIEHT2, ZIEHT3)):              # sie rutscht mit einem Ruck
        for k in range(3):
            if (f // 2) % 2:
                bild.setze(x0 + 29 + 2 * k, 4 + 2 * k, (255, 255, 255))


def schnee(bild, f):
    if f >= SCHNEIT:
        dicht = 14 if f < WARM else 5
        for k in range(dicht):
            y = (f - SCHNEIT) * (0.3 + 0.05 * (k % 3)) - k * 1.7
            if y > 0:
                y %= 15
                bild.setze((k * 23 + 7) % 64 + round(math.sin(f * 0.1 + k)), min(13, y), SCHNEE)
    if f >= DECKT:                                      # die Schneedecke wächst über den ganzen Bären
        p = weich(f, DECKT, WARM)
        for x in range(BX + 4, 59):
            if x < 22:                                  # über den Ohren bleibt es eine Mütze
                hoch, tief = 10, 2
            else:
                hoch = round(7.6 * math.sin(math.pi * (x - 14) / 41)) + 1 if x < 49 else 7 if x < 54 else 6 if x < 58 else 4
                tief = hoch
            oben = 14 - hoch - math.ceil(2 * p)
            bild.rechteck(x, oben, 1, 14 - hoch + round(p * tief) - oben, SCHNEE)
            if x >= 22 and p >= 1:
                bild.setze(x, 13, SCHNEE_D)


def extra(bild, f, leer):
    baer(bild, f)
    decke(bild, f)
    schnee(bild, f)
    if f >= WARM:
        schnarchen(bild, f, 3, 4, (190, 205, 250))


bilder = szene("kammer", [], [eff("ausruf", NASE1 - 6, 10, 4, 3)], ende=ENDE, hinten=hinten, extra=extra)
