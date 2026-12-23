"""Die Tanne ist oben ganz stumpf, und der Stern kullert immer wieder herunter. Da kippt der kleine Bär sie um und steckt sie in einen riesigen roten Bleistiftspitzer, er dreht, und grüne Locken kringeln heraus, und als sie wieder steht, ist sie spitz, und der Stern sitzt genau obendrauf."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import NACHT, draussen, weich
from _figurinen import bogen, stern
from _form import mal
from _gestalten import huepft
from _manege import funkeln
from _raffen import gerafft
from _sammelkiste import um_fuss
from _sammelsurium import baerchen

NAME = "anspitzer"
TITEL = "Der Anspitzer"
MODELL = "Opus 5.6"

TX, SX = 20, 36
KIPPT, LIEGT, DRIN, FERTIG, RAUS, STEHT, OBEN, ENDE = 96, 114, 128, 172, 186, 202, 218, 254
STUMPF = [".ggggggg.", "ggggggggg", "ggggggggg", "hgggggggh", "ggggggggg", "ggggggggg", "hgggggggh", "ggggggggg", "hgggggggh", "...sss..."]
SPITZ = ["....g....", "...ggg...", "...ggg...", "..ggggg..", "..hgggh..", ".ggggggg.", ".hgggggh.", "ggggggggg", "hgggggggh", "...sss..."]
TF = {"g": (0, 150, 62), "h": (70, 210, 110), "s": (214, 140, 80), "w": (120, 235, 150)}
SPITZER = ["rrrrr...........", "rrrrrss.........", "rrrrsssss.......", "kkrrrssddss.....", "kkkrrrsddssss...", "kkkrrrrrrssssrrr", "kkkrrrrrrrrrrrrr",
           "kkkrrlrlrlrlrlrr", "kkrrrlrlrlrlrlrr", "rrrrrlrlrlrlrlrr", "rrrrrrrrrrrrrrrr"]
SPF = {"r": (240, 40, 60), "l": (150, 16, 50), "s": (214, 224, 248), "d": (140, 156, 206), "k": (70, 8, 34)}
LOCKE = [".gg.", "g..h", "g.g.", ".g.."]


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def extra(bild, f, leer):
    # der Stern: zweimal hinauf und wieder herunter, dann schaut er von oben zu
    if f < 12:
        sx, sy = 30, 11
    elif f < KIPPT - 6:
        u = (f - 12) % 36
        if u < 12:
            sx, sy = bogen(u / 11, 30, 11, TX, 2, 1)
        elif u < 22:
            sx, sy = TX + round(math.sin(u * 1.3)), 2
        elif u < 32:
            p = (u - 22) / 9
            sx, sy = TX + 10 * p, 2 + 9 * p * p
        else:
            sx, sy = 30, 11
    elif f < STEHT + 2:
        p = weich(f, KIPPT - 6, KIPPT + 6)
        sx, sy = 30, 11 - 9 * p
    else:
        p = weich(f, STEHT + 2, OBEN)
        sx, sy = 30 + (TX - 30) * p, 2
    # die Tanne: steht, kippt, steckt im Spitzer, steht wieder
    winkel, fx, fy = 0.0, TX, 13
    kippt = weich(f, KIPPT, LIEGT) - weich(f, RAUS, STEHT)
    if kippt > 0:
        winkel, fy = math.pi / 2 * kippt, 13 - 4 * kippt
        hin = weich(f, LIEGT, DRIN) - weich(f, FERTIG, RAUS)
        fx = TX - 3 * kippt + 12 * hin + 3 * (weich(f, DRIN, FERTIG) if f < FERTIG else 1 - weich(f, FERTIG, RAUS))
    z = list(SPITZ if f >= DRIN + 24 else STUMPF)
    dreht = DRIN <= f < FERTIG
    if dreht:                                           # ein heller Streifen läuft über die Zweige: sie dreht sich
        k = (f // 2) % 9
        z = [r[:k] + ("w" if r[k] in "gh" else r[k]) + r[k + 1:] for r in z[:-1]] + z[-1:]
    um_fuss(bild, fx, fy, z, TF, winkel)
    if f >= STEHT + 4:
        for k, (dx, y, c) in enumerate(((-1, 8, (255, 70, 80)), (2, 10, (255, 215, 60)), (-3, 11, (90, 170, 255)), (0, 12, (255, 120, 220)))):
            if f >= STEHT + 8 + 6 * k:
                bild.setze(TX + dx, y, c if (f // 12 + k) % 3 else (255, 255, 255))
    # der Bleistiftspitzer rollt heran
    x = SX + 40 * (1 - weich(f, KIPPT - 14, LIEGT - 2))
    if x < 64:
        mal(bild, x + 8, 13, SPITZER, SPF)
    # grüne Locken kringeln heraus
    for k in range(7):
        t = DRIN + 5 + 6 * k
        if f >= t:
            zx, zy = 55 + (k * 3) % 7, 13 - (k // 3) * 2
            x, y = bogen((f - t) / 14, SX + 9, 5, zx, zy, 1)
            lk = LOCKE if ((f - t) // 3 + k) % 2 or f > t + 14 else [r[::-1] for r in LOCKE[::-1]]
            mal(bild, x + 2, max(3, y), lk, {"g": (60, 200, 100), "h": (150, 245, 160)})
    # der kleine Bär
    bx = 9
    if kippt > 0:
        bx = 9 + (fx - 7 - 9) * min(1, kippt * 1.2)
    hebt = huepft(f, 2, 9) if f >= OBEN + 4 else 0
    geht = LIEGT <= f < DRIN or FERTIG <= f < RAUS
    baerchen(bild, bx, 13 - hebt, f, froh=f >= OBEN + 4, geht=geht)
    if KIPPT + 4 < f < STEHT - 4:                       # Pfoten am Stamm
        wackelt = (f // 3) % 2 if dreht else 0
        bild.rechteck(round(bx) + 3, 9 + wackelt, 3, 1, (190, 114, 54))
        bild.rechteck(round(bx) + 3, 11 - wackelt, 3, 1, (190, 114, 54))
    if 38 <= f < 50 or 74 <= f < 88:
        frage(bild, 8, 0)
    stern(bild, sx, sy)
    if f >= OBEN:
        funkeln(bild, f, TX, 2, weit=5)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
