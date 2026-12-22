"""Ein Luftzug bläst die kleine Kerze aus, und sie schaut traurig ihrem Rauch nach. Da beugt sich die große herüber und zündet sie wieder an, und wo sich die beiden Flammen berühren, wird daraus ein Herz."""
import math

from szene import eff, szene
from _buehne import scheibe, weich

NAME = "flammenherz"
TITEL = "Das Flammenherz"
MODELL = "Opus 5.6"

WAND, SCHEIN, TISCH, KANTE = (30, 20, 84), (58, 38, 112), (120, 55, 60), (190, 95, 90)
ROT, ROT_H, BLAU, BLAU_H = (225, 35, 50), (255, 105, 105), (40, 130, 235), (130, 200, 255)
WEISS, AUGE, MUND, DOCHT = (255, 255, 255), (20, 14, 50), (110, 10, 40), (15, 12, 40)
GELB, ORANGE, KERN = (255, 215, 50), (255, 120, 0), (255, 250, 200)
FLAMME = ["..y..", ".yyy.", ".ywy.", ".owo.", "..o.."]
HERZ = [".hh.hh.", "hpwhpph", "hpppppH", ".hpppH.", "..hpH..", "...H..."]
GROSS, KLEIN = (24, 5), (40, 7)                         # Mitte und Oberkante der beiden Kerzen
WIND, AUS, BEUGT, TRIFFT, LOEST, GERADE, ENDE = 34, 46, 84, 106, 158, 178, 238


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, KANTE)
        b.rechteck(0, 15, 64, 1, TISCH)


def neigung(f):
    """0 = gerade, 1 = die Köpfe stecken zusammen."""
    return weich(f, BEUGT, TRIFFT) - weich(f, LOEST, GERADE)


def versatz(f, wer):
    n = neigung(f)
    wiegt = 0.6 * math.sin(f * 0.14 + wer) if f < WIND - 4 or f > GERADE else 0
    boe = -1.4 * (weich(f, WIND, WIND + 6) - weich(f, WIND + 16, WIND + 26))
    return ((4, -4)[wer]) * n + wiegt + boe


def kerze(bild, f, wer):
    mitte, oben = (GROSS, KLEIN)[wer]
    farbe, hell = ((ROT, ROT_H), (BLAU, BLAU_H))[wer]
    v, h = versatz(f, wer), 14 - oben
    for y in range(oben, 14):
        p = (14 - y) / h
        x = round(mitte + v * p ** 1.5) - 4
        bild.rechteck(x, y, 8, 1, farbe)
        bild.rechteck(x, y, 1, 1, hell)
        if y == oben:
            bild.rechteck(x, y, 8, 1, hell)
    kopf = round(mitte + v)
    traurig = wer and AUS <= f < TRIFFT
    schaut = 0
    if wer == 0 and AUS + 12 <= f:
        schaut = 1
    if wer and f >= AUS:
        schaut = -1 if f >= BEUGT - 6 else 0
    ay = oben + 2
    x = round(mitte + v * ((14 - ay) / h) ** 1.5) - 4
    zu = neigung(f) > 0.95 or f % 56 in (20, 21, 22)
    for ax in (x + 1, x + 5):
        if zu:
            bild.rechteck(ax, ay + 1, 2, 1, AUGE)
        else:
            bild.rechteck(ax, ay, 2, 2, WEISS)
            bild.setze(ax + (1 if schaut > 0 else 0 if schaut < 0 else 1 - (ax - x) // 5), ay + 1, AUGE)
    my = ay + 3
    if my < 14:
        x = round(mitte + v * ((14 - my) / h) ** 1.5) - 4
        if traurig:
            bild.rechteck(x + 3, my, 2, 1, MUND)
            bild.setze(x + 2, my + 1, MUND)
            bild.setze(x + 5, my + 1, MUND)
        else:
            bild.setze(x + 2, my, MUND)
            bild.setze(x + 5, my, MUND)
            bild.rechteck(x + 3, my + 1, 2, 1, MUND)
    bild.setze(kopf - 1, oben - 1, DOCHT)
    return kopf - 1, oben - 1


def flamme(bild, f, x, y, wer, klein=False):
    schief = -1 if WIND <= f < WIND + 20 else 0
    z = FLAMME[1:] if klein or (f // 5 + wer) % 3 == 0 else FLAMME
    for k, r in enumerate(z):
        bild.figur(x - 2 + (schief if k < 2 else 0), y - len(z) + k + 1, [r], {"y": GELB, "o": ORANGE, "w": KERN})


def extra(bild, f, leer):
    n = neigung(f)
    herz = TRIFFT + 2 <= f < LOEST
    brennt = f < AUS or f >= TRIFFT
    # der warme Schein hinter den Flammen
    if herz:
        scheibe(bild, 32, 3, 9, SCHEIN)
    else:
        scheibe(bild, GROSS[0] - 1 + round(versatz(f, 0)), 3, 6, SCHEIN)
        if brennt:
            scheibe(bild, KLEIN[0] - 1 + round(versatz(f, 1)), 5, 5, SCHEIN)
    a = kerze(bild, f, 0)
    k = kerze(bild, f, 1)
    if herz:
        gross = (f // 9) % 2
        c = {"h": (255, 60, 90) if gross else (255, 90, 60), "H": (255, 60, 40), "p": (255, 150, 60), "w": KERN}
        bild.figur(29, 0 if gross else 1, HERZ, c)
    else:
        flamme(bild, f, a[0], a[1], 0)
        if brennt:
            flamme(bild, f, k[0], k[1], 1, AUS - 6 <= f < AUS)
    if AUS <= f < TRIFFT - 4:                           # der Rauch steigt auf
        for m in range(4):
            w = (f - AUS) - 7 * m
            if 0 <= w:
                w %= 28
                bild.setze(k[0] + round(math.sin(w * 0.35)), k[1] - 1 - w * 0.25, (150, 150, 190) if w < 16 else (90, 84, 140))
    if WIND - 6 <= f < WIND + 22:                       # der Luftzug
        for m, y in enumerate((2, 6, 10)):
            x = 70 - (f - WIND + 6) * 3.2 + 9 * m
            for q in range(8):
                if 0 <= x + q < 64 and bild.hole(x + q, y) in (WAND, SCHEIN):
                    bild.setze(x + q, y, (120, 150, 230))


bilder = szene("kammer", [], [eff("herz", GERADE + 6, 26, 32, 5), eff("herz", GERADE + 32, 20, 32, 5)], ende=ENDE, hinten=hinten, extra=extra)
