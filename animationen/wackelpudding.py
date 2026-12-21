"""Der Kater stupst den großen grünen Wackelpudding an, der wackelt hin und her, und der Kater wackelt mit dem Kopf im Takt mit. Beim dritten Stups schwingt der Pudding weit zurück und stupst den Kater um."""
import math

from szene import eff, gestalt, szene

NAME = "wackelpudding"
TITEL = "Der Wackelpudding"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (70, 18, 60), (120, 60, 14), (70, 32, 6)
GRUEN, HELL, TIEF, GLANZ = (0, 190, 60), (110, 255, 120), (0, 110, 40), (225, 255, 225)
TELLER, KIRSCHE, STIEL = (225, 230, 250), (255, 0, 40), (110, 200, 60)
KF = dict(gestalt("tiger")[1], a=(130, 34, 0))
# der Kater von der Seite: Rumpf und Kopf getrennt, damit der Kopf mitwackeln kann (Blick nach rechts)
KOPF = ["b...b", "bbbbb", "bcbcb", "bbdbb", ".bbb."]
KOPF_ZU = ["b...b", "bbbbb", "bebeb", "bbdbb", ".bbb."]
RUMPF = ["...bbbb..", "..bbbbdd.", ".bbbbbdd.", ".babbbdb.", "abbabbdb.", "aabbbbdd."]
# umgeworfen auf dem Rücken: die Beine nach oben, der Kopf verkehrt herum rechts am Boden
BEINE = (["..dd......dd.....", "..bb......bb.....", "..bb......bb....."], ["...dd....dd......", "...bb....bb......", "...bb....bb......"])
LIEGT = ["..bbbbbbbbbb.bbb.", "..bbbbabbabbbbdbb", "a.bbbbabbabbbebeb", ".abbbbabbabbbbbbb", "..bbbbbbbbbbb...b"]
# der Pudding von oben nach unten: halbe Breite je Zeile
FORM = (3, 5, 6, 7, 7, 8, 8, 9)
PX = 41                                             # Mitte des Puddings
STUPS = (30, 84, 138)
UM, SITZT, ROLLT = 150, 186, 204                    # umgeworfen, wieder aufgesetzt, die Kirsche kommt


def schwung(f):
    """So weit neigt sich die Spitze des Puddings zur Seite."""
    s = 0
    for t, weit in zip(STUPS, (3.0, 4.2, 0)):
        u = f - t
        if 0 <= u < 50 and weit:
            s = weit * math.cos(u * 0.42 - 1.2) * (1 - u / 50) if u > 2 else u
    u = f - STUPS[2]
    if u >= 0:
        if u < 8:                                   # tief eingedrückt nach rechts
            s = 6 * u / 8
        elif u < 16:                                # und mit Schwung zurück
            s = 6 - 17 * (u - 8) / 5 if u < 13 else -11
        else:
            s = -11 * math.cos((u - 16) * 0.36) * max(0, 1 - (u - 16) / 62)
    return s


def pudding(bild, s, kirsche=True):
    n = len(FORM)
    for k, halb in enumerate(FORM):
        dx = round(s * ((n - k) / n) ** 1.3)
        y = 3 + k
        bild.rechteck(PX - halb + dx, y, 2 * halb + 1, 1, GRUEN)
        bild.rechteck(PX + halb + dx - 1, y, 2, 1, TIEF)
        bild.rechteck(PX - halb + dx, y, 1, 1, HELL)
        if k in (2, 3, 4):
            bild.rechteck(PX - halb + 2 + dx, y, 2 if k < 4 else 1, 1, GLANZ)
        if k == 0:
            bild.rechteck(PX - halb + dx + 1, y, 2 * halb - 1, 1, HELL)
    if kirsche:
        frucht(bild, PX + round(s), 1, 1 if s < 0 else 0)


def frucht(bild, x, y, dx=0):
    """Die Kirsche mit Stiel, Mitte bei x, Oberkante bei y."""
    bild.rechteck(x - 1, y, 3, 2, KIRSCHE)
    bild.setze(x + dx, y - 1, STIEL)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
        b.rechteck(PX - 12, 11, 25, 1, TELLER)
        b.rechteck(PX - 9, 12, 19, 1, (150, 160, 200))
        if b is leer:
            pudding(b, 0)


def extra(bild, f, leer):
    s = schwung(f)
    pudding(bild, s, f < ROLLT)
    if f >= ROLLT:                                  # zum Trost hüpft die Kirsche zu ihm hinüber
        p = min(1, (f - ROLLT) / 14)
        frucht(bild, round(PX - (PX - 21) * p), round(1 + 10 * p - 8 * p * (1 - p)))
    x, y = 20, 7
    if f < UM:
        stups = next((f - t for t in STUPS if -5 <= f - t < 5), None)
        kopf = round(s * 0.5) if stups is None and f < STUPS[2] else 0
        zeilen = KOPF_ZU if abs(s) < 0.4 and f % 40 < 4 else KOPF
        bild.figur(x, y, RUMPF, KF)
        bild.figur(x + 3 + kopf, 3 if stups is not None and stups < 0 else 2, zeilen, KF)
        if stups is not None:                       # die Pfote geht vor
            weit = min(6, stups + 5) if stups < 2 else 6 - stups
            if f >= STUPS[2] - 5:
                weit = min(8, stups + 5)
            weit = max(1, weit)
            bild.rechteck(x + 8, 8, weit + 1, 2, KF["b"])
            bild.rechteck(x + 8 + weit, 8, 2, 2, KF["d"])
        elif STUPS[2] + 5 <= f:
            bild.rechteck(x + 8, 8, 5, 2, KF["b"])
            bild.rechteck(x + 12, 8, 2, 2, KF["d"])
    elif f < UM + 10:                               # der Pudding wirft ihn in hohem Bogen um
        u = f - UM
        hoch = round(3 * math.sin(math.pi * u / 10))
        for k, z in enumerate(["..." + z + "." for z in KOPF] + RUMPF):    # er kippt nach hinten
            bild.figur(round(x - u * 1.2) - round((10 - k) * u * 0.09), 2 + k - hoch, [z], KF)
    elif f < SITZT:                                 # auf dem Rücken, die Pfoten strampeln
        bild.figur(2, 5, BEINE[(f // 5) % 2], KF)
        bild.figur(2, 8, LIEGT, KF)
    else:                                           # er sitzt wieder da und schüttelt sich
        u = f - SITZT
        kopf = (0, 1, 0, -1)[(f // 2) % 4] if u < 14 else round(s * 0.5)
        bild.figur(8, y, RUMPF, KF)
        bild.figur(11 + kopf, 2, KOPF_ZU if u < 14 else KOPF, KF)
    if UM + 10 <= f < SITZT + 8:                    # Sternchen um den Kopf
        for k in range(3):
            w = f * 0.2 + k * 2.1
            bild.setze((17 if f < SITZT else 13) + 5 * math.cos(w), (1 if f >= SITZT else 5) + 1.4 * math.sin(w), (255, 220, 60))


bilder = szene("kammer", [],
    [eff("frage", 10, 14, 29, 0), eff("ausruf", UM + 2, 10, 24, 0), eff("herz", ROLLT + 14, 20, 20, 4)],
    ende=240, hinten=hinten, extra=extra)
