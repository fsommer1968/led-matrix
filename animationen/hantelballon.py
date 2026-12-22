"""Der Bär stemmt auf der Bühne mit zitternden Beinen eine gewaltige Hantel und lässt sich feiern, da kommt die kleine Maus, hebt sie mit einer Pfote hoch und schwebt damit davon. Denn die schwarzen Kugeln sind nur Luftballons, sie platzen als Feuerwerk, und der Bär wird rot."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, ausruf, tropfen
from _buehne import huepft, scheibe, weich
from _form import mal
from _gestalten import MF, maus
from _manege import herzen
from _raffen import gerafft
from _stell import platzer, zu
from _strahlen import strahlen

NAME = "hantelballon"
TITEL = "Die leichteste Hantel der Welt"
MODELL = "Opus 5.6"

NACHT, HOLZ, HOLZ_D, VORHANG, VORHANG_D = (24, 34, 118), (206, 128, 76), (134, 80, 60), (150, 50, 190), (106, 30, 150)
KUGEL, KUGEL_H, STANGE = (46, 40, 78), (150, 146, 200), (220, 226, 250)
BX = 24
BUECKT, HEBT, OBEN, AB, UNTEN, JUBEL, MAUS_, GREIFT, SCHWEBT, PLATZT1, PLATZT2, FAELLT, ENDE = 16, 26, 52, 84, 94, 98, 118, 140, 148, 184, 190, 192, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, NACHT)
        for x in (0, 60):
            for k in range(4):
                b.rechteck(x + k, 0, 1, 13, VORHANG if k % 2 else VORHANG_D)
        b.rechteck(0, 13, 64, 1, HOLZ)
        b.rechteck(0, 14, 64, 2, HOLZ_D)
    for n in range(6):
        strahlen(bild, f, PLATZT1 + (0, 6, 22, 32, 44, 56)[n], (33, 53, 27, 47, 36, 28)[n], (5, 5, 5, 4, 6, 4)[n],
                 ((255, 250, 210), ((255, 215, 70), (255, 100, 150), (110, 200, 255), (130, 240, 140))[n % 4]), 5 if n < 2 else 4, NACHT, 30)


def hantel(b, x, y, schief=0, r=3, links=True, rechts=True):
    x, y = round(x), round(y)
    b.linie(x - 9, y + schief, x + 9, y - schief, STANGE)
    for s, da in ((-1, links), (1, rechts)):
        if da:
            ky = y - s * schief
            scheibe(b, x + s * 10, ky, r, KUGEL_H)
            scheibe(b, x + s * 10, ky, r - 0.9, KUGEL)
            b.setze(x + s * 10 - 1, ky - 1, (240, 240, 255))


def baer(b, x, y, f, arme="unten", augen="auf", maul=False, rot=False):
    z = list(BAER)
    if augen == "zu" or augen == "auf" and zu(f, 50, 16):
        z[2] = "bbnbbbbnbb"
    if augen == "weit":
        z[1], z[2] = "bbwbbbbwbb", "bbkbbbbkbb"
    if maul:
        z[5] = ".bbbkkbbb."
    if rot:                                             # knallrote Backen
        z[3], z[4] = "brrbnnbrrb", ".rrnkknrr."
    fb = {**BAERF, "w": (255, 255, 255), "r": (255, 90, 90)}
    mal(b, x, y, z, fb)
    x, y = round(x), round(y)
    if arme == "oben":
        for s in (-7, 5):
            b.rechteck(x + s, y - 11, 2, 7, BAERF["b"])
    elif arme == "tief":
        for s in (-7, 5):
            b.rechteck(x + s, y - 4, 2, 3, BAERF["b"])
    elif arme == "jubel":
        for s in (-7, 5):
            b.rechteck(x + s, y - 9, 2, 5, BAERF["b"])


def extra(bild, f, leer):
    hx, hy, schief = BX, 9, 0
    # der Bär
    if f < BUECKT:
        baer(bild, BX, 12, f)
        hy = 9
        hx = BX
    elif f < HEBT:
        baer(bild, BX, 12, f, "tief")
    elif f < OBEN:                                      # hau ruck!
        p = weich(f, HEBT, OBEN)
        zittert = (f // 2) % 2
        baer(bild, BX + (zittert - 0.5 if p > 0.2 else 0), 12, f, "tief" if p < 0.5 else "oben", "zu", True)
        hy = 9 - 6 * p
        schief = (1 if (f // 3) % 2 else 0) if p > 0.2 else 0
        tropfen(bild, f, BX + 9, 6)
    elif f < AB:                                        # mit zitternden Beinen
        zittert = (f // 2) % 2
        baer(bild, BX + zittert, 12, f, "oben", "zu" if (f // 8) % 2 else "auf", True)
        hx = BX + zittert
        hy, schief = 3, 1 if (f // 4) % 2 else -1
        tropfen(bild, f, BX + 9, 6)
        tropfen(bild, f + 4, BX - 9, 6, weit=-1)
    elif f < UNTEN:
        baer(bild, BX, 12, f, "tief", "zu")
        hy = 3 + 6 * weich(f, AB, UNTEN - 3)
    else:                                               # und nun jubeln lassen
        bx = BX - 12 * weich(f, UNTEN, UNTEN + 10)
        if f < GREIFT:
            baer(bild, bx, 12 - huepft(f, 1, 8), f, "jubel" if (f // 8) % 2 else "unten", "zu" if (f // 9) % 2 else "auf", True)
        elif f < FAELLT + 12:
            baer(bild, bx, 12, f, augen="weit", maul=True)
            if f < GREIFT + 26:
                ausruf(bild, 20, 1)
        else:
            baer(bild, bx, 12, f, augen="zu" if (f // 14) % 3 == 0 else "auf", rot=True, maul=f > FAELLT + 30 and (f // 9) % 2)
    # die Hantel
    if f < GREIFT:
        if f >= UNTEN:
            hx, hy = BX + 14 * weich(f, UNTEN + 2, UNTEN + 14), 9
        hantel(bild, hx, hy, schief)
    # die Maus
    if MAUS_ <= f < GREIFT:
        maus(bild, 68 - (68 - 38) * weich(f, MAUS_, GREIFT - 4), 12 - (f // 4) % 2, f, links=True)
    elif GREIFT <= f < FAELLT:
        q = weich(f, GREIFT, SCHWEBT)
        p = weich(f, SCHWEBT, SCHWEBT + 24)
        hx = 38 + 5 * p + (1.4 * math.sin(f * 0.13) if p > 0.5 else 0)
        hy = 9 - 3 * q - 2 * p + (0.6 * math.sin(f * 0.17) if p > 0.5 else 0)
        hantel(bild, hx, hy, 1 if p > 0.4 and (f // 14) % 2 else 0, links=f < PLATZT1, rechts=f < PLATZT2)
        z = [".aa...", ".bbbb.", ".bbkba", ".bbbb.", "ab.b.."] if (f // 5) % 2 else [".aa...", ".bbbb.", ".bbkba", ".bbbb.", ".b.b.."]
        my = min(12, round(hy) + 7)
        mal(bild, hx, my, z, MF, True)
        bild.rechteck(round(hx), round(hy) + 1, 1, max(1, my - 4 - round(hy)), MF["b"])
        if q == 1 and p < 0.4 and f < SCHWEBT + 14:
            ausruf(bild, 56, 1)
    elif f >= FAELLT:                                   # sie landet und verbeugt sich
        p = min(1, (f - FAELLT) / 10)
        y = 9 + 3 * p * p if p < 1 else 12 - (huepft(f, 2, 7) if f > FAELLT + 14 else 0)
        maus(bild, 43, y, f, links=True)
        if p < 1:
            bild.rechteck(34, round(y) - 6, 19, 1, STANGE)
        else:                                           # nur die Stange ist übrig
            bild.rechteck(30, 12, 9, 1, STANGE)
    platzer(bild, f, PLATZT1, 33, 5, KUGEL_H, 4)
    platzer(bild, f, PLATZT2, 53, 5, KUGEL_H, 4)
    if f > FAELLT + 20:
        herzen(bild, f, FAELLT + 20, ((49, 6), (24, 5)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
