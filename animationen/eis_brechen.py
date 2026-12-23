"""Zwei schüchterne Bären sitzen nebeneinander, schaut der eine hinüber, so schaut der andere schnell weg, und zwischen ihnen wächst mit jedem Mal eine Wand aus Eis. Da kommt die Maus mit ihrem Hämmerchen und klopft, tick, tick, tick, das Eis zerspringt, und nun schauen sich die beiden an und werden ganz rot."""
import math

from szene import szene
from _beiwerk import BAER, BAERF
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "eis_brechen"
TITEL = "Das Eis ist gebrochen"
MODELL = "Opus 5.6"

HIMMEL = (70, 84, 190)
EIS, EIS_H, EIS_D = (120, 214, 250), (226, 248, 255), (70, 160, 226)
BLICKE = ((16, 32), (46, 62), (76, 92))                 # (links schaut hin, rechts schaut hin) je Runde
MAUS_DA, KLOPFT, SPRINGT, ROT, ENDE = 112, 128, 164, 192, 254
LINKS, RECHTS = 15, 49
AUGEN = {-1: "bkbbbbkbbb", 0: "bbkbbbbkbb", 1: "bbbkbbbbkb"}
NASE = {-1: ("bbnnnbbbbb", ".knknbbbb.", ".bnnbbbbb."), 0: ("bbbbnnbbbb", ".bbnkknbb.", ".bbbnnbbb."), 1: ("bbbbbnnnbb", ".bbbbnknk.", ".bbbbbnnb.")}


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def baer(b, x, f, blick, rot, farben, schleife, y=13):
    z = list(BAER)
    z[2] = AUGEN[blick]
    if zu(f, 60, 10 + x % 7):
        z[2] = "bbbbbbbbbb"
    if blick:
        z[3], z[4] = NASE[blick][0], NASE[blick][1].replace("knk", "nnk") if blick > 0 else NASE[blick][1].replace("knk", "knn")
        z[5] = NASE[blick][2]
    mal(b, x, y, z, {**BAERF, **farben})
    if rot:
        for dx in ((1, 5) if blick < 0 else (0, 4)):
            b.setze(x + dx + (-3 if blick >= 0 else -2) + (2 if blick > 0 else 0), y - 7, (255, 70, 90))
            b.setze(x + dx + (-4 if blick >= 0 else -3) + (2 if blick > 0 else 0), y - 7, (255, 70, 90))
    if schleife:
        mal(b, x + 2.5, y - 10, ["pp.pp", "ppypp", "p...p"], {"p": (255, 90, 170), "y": (255, 230, 110)})
    else:                                               # der andere trägt einen Schal
        b.rechteck(x - 4, y - 4, 8, 1, (60, 210, 130))
        b.rechteck(x + 1, y - 3, 2, 2, (60, 210, 130))


def extra(bild, f, leer):
    # wer schaut gerade wohin?
    a, b = 0, 0
    for t0, t1 in BLICKE:
        if t0 <= f < t1:
            a = 1
        elif t1 <= f < t1 + 12:
            a, b = -1, -1
    if f >= SPRINGT + 6:
        a, b = 1, -1
    elif f >= MAUS_DA:
        a = b = 0
    rot = f >= ROT
    huepf = huepft(f, 1, 8) if f > ROT + 16 else 0
    baer(bild, LINKS, f, a, rot, {}, False, 13 - huepf)
    baer(bild, RECHTS, f, b, rot, {"b": (214, 150, 84), "o": (250, 210, 150), "n": (255, 230, 190)}, True, 13 - huepf)
    # die Eiswand wächst
    hoch = sum(3 * weich(f, t1, t1 + 8) for _, t1 in BLICKE)
    if f < SPRINGT and hoch > 0.5:
        h = round(hoch)
        bild.rechteck(28, 14 - h, 8, h, EIS)
        bild.rechteck(28, 14 - h, 8, 1, EIS_H)
        bild.rechteck(35, 14 - h, 1, h, EIS_D)
        for k in range(1, h - 1):
            if k % 4 in (1, 2):
                bild.setze(30 - k % 4 + 1, 14 - h + k, EIS_H)
        risse = 0 if f < KLOPFT else (f - KLOPFT) // 9
        for k in range(min(4, risse) * 3):              # die Risse laufen nach unten
            bild.setze(32 + (0, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1)[k], 5 + k * 0.75 + 1, (30, 50, 130))
    u = f - SPRINGT
    if 0 <= u < 22:                                     # sie zerspringt
        for k in range(12):
            w = 0.25 + k * 0.24
            v = 1.0 + 0.45 * (k % 3)
            px, py = 31.5 + v * math.cos(w) * min(u, 8) * 0.55, 9 - v * math.sin(w) * u * 0.9 + 0.06 * u * u
            if py < 14:
                bild.rechteck(round(px), round(py), 2, 2 if k % 2 else 1, EIS_H if k % 3 == 0 else EIS)
    # die Maus auf der Wand
    if f >= MAUS_DA:
        if f < SPRINGT:
            my = 4 + 6 * (1 - weich(f, MAUS_DA, MAUS_DA + 10))
            if my < 6:
                maus(bild, 31, my, f)
                schlag = KLOPFT <= f and (f - KLOPFT) % 9 < 4
                hx, hy = (35, 3) if schlag else (35, 0)
                bild.linie(34, 3, hx, hy + 1, (236, 180, 110))
                bild.rechteck(hx, hy, 3, 2, (250, 90, 70))
                if schlag:
                    bild.setze(39, 2, (255, 235, 120))
                    bild.setze(39, 5, (255, 235, 120))
        else:
            my = min(13, 4 + 0.09 * u * u)
            froh = f > ROT
            maus(bild, 32, my - (huepft(f + 4, 1, 8) if froh else 0), f, zu_=froh and (f // 10) % 2 == 0)
    if f >= ROT + 6:
        herzen(bild, f, ROT + 6, ((31, 5),), farbe=(255, 80, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
