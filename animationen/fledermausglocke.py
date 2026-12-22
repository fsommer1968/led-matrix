"""Die Fledermaus schläft kopfüber mitten in der großen Glocke, und um Mitternacht fängt die Glocke an zu schwingen. Als Klöppel schlägt sie links und rechts an, dann flattert sie schwindlig davon und kommt mit Ohrenschützern zurück."""
import math

from szene import eff, schnarchen, szene
from _buehne import weich
from _pfad import pfad
from _stell import bluete, zu

NAME = "fledermausglocke"
TITEL = "Die Fledermausglocke"
MODELL = "Opus 5.6"

HIMMEL, STEIN, STEIN_H = (16, 22, 88), (84, 80, 112), (130, 128, 165)
GOLD, GOLD_H, GOLD_D, HOLZ = (255, 180, 40), (255, 235, 130), (190, 110, 20), (150, 80, 40)
C = {"v": (165, 105, 250), "d": (100, 50, 190), "w": (255, 255, 255), "k": (15, 5, 30), "r": (255, 90, 140), "p": (255, 60, 130)}
# kopfüber: oben die Füße, unten die Ohren
HAENGT = ["..d.d..", ".ddvdd.", ".dvvvd.", ".vvrvv.", ".vkvkv.", ".vwvwv.", ".v...v."]
SCHLAEFT = ["..d.d..", ".ddvdd.", ".dvvvd.", ".vvrvv.", ".vkvkv.", ".vvvvv.", ".v...v."]
FLIEGT = [["dd..v.v..dd", "dddvvvvvddd", ".ddwkvkwdd.", "..dvvrvvd..", "....vvv...."], ["....v.v....", "...vvvvv...", ".ddwkvkwdd.", "dddvvrvvddd", "dd..vvv..dd"]]
GX = 32                                                 # Aufhängung der Glocke
SCHWINGT, WEG, FORT, KOMMT, HAENGT_T, ENDE = 46, 128, 164, 178, 202, 250


def ausschlag(f):
    if f < SCHWINGT:
        return 0.0
    gross = 0.42 * weich(f, SCHWINGT, SCHWINGT + 36) * (1 - 0.55 * weich(f, KOMMT, ENDE))
    return gross * math.sin((f - SCHWINGT) * 0.21)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in (10, 51):                              # die Pfeiler der Glockenstube
            b.rechteck(x, 0, 3, 16, STEIN)
        b.rechteck(10, 0, 44, 1, STEIN_H)


BREITE = {1: 2.2, 2: 3.6, 3: 4.5, 4: 4.8, 5: 5.0, 6: 5.3, 7: 5.7, 8: 6.6, 9: 8.2}


def glocke(bild, w):
    c, s = math.cos(w), math.sin(w)
    for y in range(1, 13):
        for x in range(GX - 13, GX + 14):
            dx, dy = x - GX, y - 1.4
            v = dx * s + dy * c                         # entlang der Glocke nach unten
            u = dx * c - dy * s
            halb = BREITE.get(round(v), 0)
            if halb and abs(u) <= halb:
                bild.setze(x, y, GOLD_H if -halb * 0.75 < u < -halb * 0.35 and 2 < v < 9 else GOLD_D if round(v) == 7 else GOLD)
    bild.rechteck(GX - 6, 1, 13, 1, HOLZ)               # das Joch, an dem sie hängt
    bild.rechteck(GX - 1, 2, 3, 1, HOLZ)


def haengend(bild, x, y, z, ohren=False):
    """Mitte bei x, oberste Zeile y."""
    x, y = round(x), round(y)
    bild.figur(x - 3, y, z, C)
    if ohren:                                           # rosa Ohrenschützer und der Bügel
        bild.rechteck(x - 4, y + 3, 2, 3, C["p"])
        bild.rechteck(x + 3, y + 3, 2, 3, C["p"])
        bild.rechteck(x - 2, y + 6, 5, 1, (255, 170, 200))


BAHN = [(WEG, 32, 11), (WEG + 8, 40, 12), (WEG + 14, 45, 6), (WEG + 19, 38, 3), (WEG + 24, 33, 9), (WEG + 30, 44, 11), (FORT, 74, 3)]


def fledermaus(bild, f):
    w = ausschlag(f - 5) if f < WEG else 0.6 * ausschlag(f - 5)
    if f < WEG or f >= HAENGT_T:
        x, y = GX + 12 * math.sin(w * 1.45), 9
        if f < SCHWINGT + 8:
            z = SCHLAEFT
        else:
            z = HAENGT if not zu(f, 30) else SCHLAEFT
        haengend(bild, x, y, z, f >= HAENGT_T)
        return
    if f < FORT:                                        # schwindlig in Schleifen davon
        x, y = pfad(f, BAHN)
    elif f >= KOMMT:                                    # und mit Ohrenschützern zurück
        p = weich(f, KOMMT, HAENGT_T)
        x, y = 72 - 40 * p, 5 + 7 * p
    else:
        return
    bild.figur(round(x) - 5, round(y) - 2, FLIEGT[f // 3 % 2], C)
    if f >= KOMMT:
        bild.rechteck(round(x) - 3, round(y), 1, 2, C["p"])
        bild.rechteck(round(x) + 3, round(y), 1, 2, C["p"])
        bild.rechteck(round(x) - 2, round(y) - 2, 5, 1, (255, 170, 200))
    else:                                               # Sternchen kreisen um den Kopf
        for k in range(3):
            a = f * 0.4 + k * 2.1
            bild.setze(x + 6 * math.cos(a), y - 2 + 2 * math.sin(a), (255, 235, 90))


def klang(bild, f):
    """Bei jedem Anschlag links oder rechts ein paar Schallbögen."""
    if f < SCHWINGT + 14:
        return
    w, w0 = ausschlag(f - 5), ausschlag(f - 9)
    if abs(w) > 0.14 and abs(w) < abs(w0) and (f < WEG or f >= HAENGT_T):
        s = 1 if w > 0 else -1
        x = GX + 13 * s
        for k in range(3):
            bild.setze(x, 4 + 2 * k, GOLD_H)
            bild.setze(x + 2 * s, 3 + 3 * k, GOLD_H)


FEUER = [(SCHWINGT + 10, 4, 5, (255, 90, 120)), (SCHWINGT + 26, 59, 5, (90, 230, 255)), (SCHWINGT + 46, 4, 7, (255, 220, 70)), (SCHWINGT + 62, 59, 6, (190, 120, 255)), (FORT - 14, 4, 5, (110, 240, 130)),
         (FORT + 2, 59, 6, (255, 150, 60)), (HAENGT_T - 6, 4, 6, (90, 230, 255)), (HAENGT_T + 10, 59, 5, (255, 90, 160))]


def extra(bild, f, leer):
    for t, x, y, c in FEUER:
        bluete(bild, f, t, x, y, c, HIMMEL, 4)
    im_flug = WEG <= f < HAENGT_T
    if not im_flug:
        fledermaus(bild, f)                             # sie hängt in der Glocke, der Rand liegt davor
    glocke(bild, ausschlag(f))
    klang(bild, f)
    if im_flug:
        fledermaus(bild, f)
    if f < SCHWINGT - 6:
        schnarchen(bild, f, 41, 6, (170, 180, 255))


bilder = szene("kammer", [], [eff("ausruf", SCHWINGT + 6, 14, 45, 6), eff("herz", HAENGT_T + 10, 30, 45, 5)], ende=ENDE, hinten=hinten, extra=extra)
