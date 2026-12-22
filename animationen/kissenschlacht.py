"""Zwei Wolken machen am Himmel eine Kissenschlacht, bei jedem Treffer fliegen die Federn, und unten im Dorf wird daraus dicker Schnee. Das Kind hüpft vor Freude, bis die Wolken erschöpft auf ihren Kissen einschlafen."""
import math

from szene import eff, schnarchen, szene
from _buehne import weich

NAME = "kissenschlacht"
TITEL = "Die Kissenschlacht der Wolken"
MODELL = "Opus 5.6"

HIMMEL, BODEN, SCHNEE, DACH = (22, 52, 128), (30, 90, 60), (240, 244, 255), (96, 40, 30)
WOLKE, WOLKE_D, AUGE = (236, 240, 255), (168, 184, 226), (16, 16, 40)
KISSEN, FEDER = ((255, 90, 150), (255, 200, 40)), (255, 255, 255)
WAND, FENSTER = (150, 60, 36), (255, 200, 60)
KIND = [[".rrr.", ".sks.", ".jjj.", "jjjjj", ".b.b."], ["jrrrj", "jsksj", ".jjj.", ".jjj.", ".b.b."]]
KF = {"r": (255, 30, 40), "s": (240, 194, 160), "k": (20, 10, 14), "j": (0, 170, 90), "b": (90, 40, 20)}
# die Wolken: 15 breit, 7 hoch
FORM = ["....wwwww......", "..wwwwwwwww....", ".wwwwwwwwwwww..", "wwwwwwwwwwwwwww", "wwwwwwwwwwwwwww", ".wwwwwwwwwwwww.", "...ddddddddd..."]
LX, RX = 1, 48                                          # linke Kanten der beiden Wolken
SCHLAG = ((24, 0), (44, 1), (64, 0), (84, 1), (102, 0), (102, 1), (124, 0), (124, 1))      # wann wer zuhaut
ERSCHOEPFT, SCHLAFT, ENDE = 146, 160, 232


def boden(f):
    """Oberste Schneezeile: jeder Treffer lässt es dicker schneien."""
    return 13 - round(2 * weich(f, 40, ERSCHOEPFT + 10))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(0, 13, 64, 3, BODEN)
    y = boden(f)
    dick = 13 - y
    weiss = f >= 66
    if weiss:
        bild.rechteck(0, 13, 64, 3, SCHNEE)
    if dick:
        bild.rechteck(0, y, 64, dick, SCHNEE)
    for x in (19, 40):                                  # zwei kleine Häuser in der Ferne
        bild.rechteck(x, y - 2, 6, 2 + dick, WAND)
        bild.rechteck(x + 2, y - 2, 2, 2 + dick, FENSTER)          # die Tür steht offen, drinnen ist Licht
        bild.rechteck(x - 1, y - 3, 8, 1, SCHNEE if weiss else DACH)
        bild.rechteck(x + 1, y - 4, 4, 1, SCHNEE if weiss else DACH)


def schwung(f, wer):
    """0 = ausgeholt, 1 = Treffer."""
    for t, w in SCHLAG:
        if w == wer and t - 10 <= f < t + 8:
            return weich(f, t - 5, t) if f < t else 1 - weich(f, t, t + 8)
    return 0


def getroffen(f, wer):
    return any(w != wer and t <= f < t + 8 for t, w in SCHLAG)


def wolke(bild, f, wer):
    x = LX if wer == 0 else RX
    s = 1 if wer == 0 else -1
    schlaf = f >= SCHLAFT
    muede = f >= ERSCHOEPFT
    vor = round(3 * schwung(f, wer)) * s - (2 * s if getroffen(f, wer) else 0)
    y = 0 + (1 if muede else 0) + (1 if schlaf and (f // 15 + wer) % 2 else 0)
    bild.figur(x + vor, y, FORM, {"w": WOLKE, "d": WOLKE_D}, spiegeln=wer == 1)
    gx = x + vor + (7 if wer == 0 else 3)
    zu = schlaf or getroffen(f, wer) or f % 47 < 3
    for ax in (gx, gx + 4):
        if zu:
            bild.rechteck(ax, y + 3, 2, 1, AUGE)
        else:
            bild.rechteck(ax, y + 2, 1, 2, AUGE)
    if schlaf:
        bild.rechteck(gx + 2, y + 5, 2, 1, AUGE)
    else:
        bild.rechteck(gx + 1, y + 5, 3 if not muede else 2, 1, (200, 40, 60))
    # das Kissen
    if muede:                                           # zuletzt liegt der Kopf darauf
        kx, ky = x + vor + (4 if wer == 0 else 2), y + 6
        bild.rechteck(kx, ky, 9, 2, KISSEN[wer])
        return
    p = schwung(f, wer)
    kx = (x + 14 if wer == 0 else x - 6) + s * round(11 * p)
    ky = 1 + round(2 * math.sin(p * math.pi / 2)) - (1 if p == 0 and (f // 6 + wer) % 2 else 0)
    if wer == 1:
        ky = min(ky, 2)
    bild.linie(x + (13 if wer == 0 else 1) + vor, 4, kx + (0 if wer == 0 else 6), ky + 2, WOLKE)
    bild.rechteck(kx, ky, 7, 4, KISSEN[wer])


def federn(bild, f):
    for n, (t, wer) in enumerate(SCHLAG):               # sie stieben auseinander und schweben als Schnee herab
        u = f - t
        if 0 <= u < 60:
            x0 = 44 if wer == 0 else 19
            for k in range(4):
                a = k * 0.9 + n
                x = x0 + (10 * math.cos(a) + (32 - x0) * 0.5 * (k % 3) / 2) * min(1, u / 14) + 1.2 * math.sin(u * 0.2 + k)
                y = 3 + 2.5 * math.sin(a) * min(1, u / 14) + 0.004 * u * u + 0.09 * u
                if 0 <= y < 13:
                    bild.rechteck(round(x), round(y), 2 if u < 16 and k % 2 else 1, 1, FEDER)


def extra(bild, f, leer):
    federn(bild, f)
    wolke(bild, f, 0)
    wolke(bild, f, 1)
    freut = f >= 52
    hopp = round(1.4 * abs(math.sin(f * 0.27))) if freut and f < SCHLAFT + 40 else 0
    bild.figur(30, 10 - hopp, KIND[1 if freut and (f // 6) % 2 else 0], KF)
    if f >= SCHLAFT + 6:
        schnarchen(bild, f, 17, 2, (190, 205, 250))
        schnarchen(bild, f + 21, 40, 2, (190, 205, 250))


bilder = szene("kammer", [], [eff("herz", 170, 26, 32, 5)], ende=ENDE, hinten=hinten, extra=extra)
