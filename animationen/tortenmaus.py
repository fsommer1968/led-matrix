"""Auf dem Tisch steht die große Silvestertorte, und eine Kerze nach der anderen verschwindet heimlich darin. Der Kater schaut immer verdutzter, da klappt um Mitternacht der Deckel auf, und drei Mäuse feiern in der Torte ihr eigenes Fest."""
import math

from basis import BUNT
from szene import eff, gestalt, szene
from _buehne import weich

NAME = "tortenmaus"
TITEL = "Die Mäusetorte"
MODELL = "Opus 5.6"

WAND, TISCH, KANTE, PLATTE = (40, 34, 110), (150, 90, 70), (205, 140, 105), (225, 230, 245)
SAHNE, SAHNE_S, ROSA, ROSA_D, BODEN, KIRSCHE, INNEN = (255, 248, 240), (225, 205, 220), (255, 140, 180), (225, 95, 145), (215, 150, 90), (235, 30, 60), (90, 40, 60)
KERZEN = [(26, (90, 200, 255)), (31, (255, 220, 70)), (36, (130, 240, 130)), (41, (255, 130, 210)), (46, (255, 160, 60))]
WEG = [26, 52, 76, 96, 112]                             # wann welche Kerze verschwindet
REIHE = [2, 4, 0, 3, 1]
L, R, OBEN = 22, 51, 7                                  # Torte
RUMMS, OFFEN, HUT, ENDE = 134, 144, 178, 248


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, KANTE)
        b.rechteck(0, 15, 64, 1, TISCH)


def deckel(bild, x, y):
    """Die Sahnedecke mit Kirschen."""
    bild.rechteck(x, y, R - L + 1, 2, SAHNE)
    for q in range(1, R - L, 4):
        bild.rechteck(x + q, y + 2, 2, 1, SAHNE)
    for q in range(3, R - L, 6):
        bild.setze(x + q - 1, y, KIRSCHE)


def torte(bild, f):
    bild.rechteck(L - 2, 13, R - L + 5, 1, PLATTE)
    bild.rechteck(L, OBEN + 1, R - L + 1, 5, BODEN)
    bild.rechteck(L, OBEN + 2, R - L + 1, 1, ROSA)
    bild.rechteck(L, OBEN + 4, R - L + 1, 1, ROSA_D)
    if f >= RUMMS:
        bild.rechteck(L + 1, OBEN, R - L - 1, 1, INNEN)


def kerze(bild, x, y, farbe, f, n, brennt=True):
    bild.rechteck(x, y - 3, 1, 4, farbe)
    if brennt:
        bild.setze(x, y - 4, (255, 170, 40))
        if (f // 5 + n) % 2:
            bild.setze(x, y - 5, (255, 235, 120))


def kerzen(bild, f):
    for n, k in enumerate(REIHE):
        x, farbe = KERZEN[k]
        t = WEG[n]
        if f >= t + 14:
            continue
        sinkt = 0
        if f >= t:
            sinkt = round(5 * weich(f, t + 4, t + 14))
        wackelt = 1 if t <= f < t + 6 and (f // 2) % 2 else 0
        h = 4 - sinkt
        if h > 0:
            bild.rechteck(x + wackelt, OBEN - h, 1, h, farbe)
        if h > -1:
            fy = OBEN - h - 1
            if fy < OBEN:
                bild.setze(x + wackelt, fy, (255, 170, 40))
                if (f // 5 + n) % 2:
                    bild.setze(x + wackelt, fy - 1, (255, 235, 120))


KOPF = [".aa...aa.", ".aabbbaa.", "..bbbbb..", "..bkbkb..", "..bbabb..", "...bbb..."]
MC = {"a": (255, 130, 165), "b": (175, 175, 195), "k": (14, 12, 26)}


def maeuse(bild, f):
    if f < RUMMS + 2:
        return
    for n, x in enumerate((27, 36, 45)):
        t = RUMMS + 3 + 4 * n
        if f < t:
            continue
        h = round(6 * weich(f, t, t + 8))
        hop = 1 if f > OFFEN + 6 and (f // 6 + n) % 2 else 0
        y = OBEN + 1 - h - hop
        z = KOPF[:h + hop]
        if z:
            bild.figur(x - 4, y, z, MC)
        if h >= 6:
            if (f // 24 + n) % 3 == 0 and f > OFFEN + 10:
                bild.rechteck(x - 2, y + 3, 5, 1, MC["b"])
                bild.setze(x - 1, y + 3, (110, 110, 135))
                bild.setze(x + 1, y + 3, (110, 110, 135))
            farbe = KERZEN[2 * n][1]                    # in der Pfote die stibitzte Kerze
            kerze(bild, x + 4, y + 4, farbe, f, n)
            bild.setze(x + 4, y + 4, MC["b"])


def fliegender_deckel(bild, f):
    if f < RUMMS:
        dx = (f // 2) % 2 if f > RUMMS - 14 else 0
        deckel(bild, L + dx, OBEN - (1 if f > RUMMS - 14 and (f // 3) % 2 else 0))
    elif f < RUMMS + 22:                                # er fliegt hoch und zur Seite aus dem Bild
        p = (f - RUMMS) / 22
        deckel(bild, round(L + 46 * p * p), round(OBEN - 1 - 9 * p))


def kater(bild, f):
    x = 3
    huepf = 0
    h, k = "sitzt", (f // 16) % 2
    if RUMMS <= f < RUMMS + 16:
        h, k = "buckel", 0
        huepf = round(3 * math.sin(math.pi * (f - RUMMS) / 16))
    elif f >= HUT and (f // 6) % 2:
        huepf = 1
    z, c = gestalt("kater", h, k)
    y = 14 - len(z) - huepf
    bild.figur(x, y, z, c)
    if f >= HUT:                                        # auch er bekommt ein Hütchen
        hx = x + (6 if h == "sitzt" else 8)
        bild.rechteck(hx - 1, y - 1, 3, 1, (255, 215, 60))
        bild.rechteck(hx - 1, y - 2, 2, 1, (90, 210, 255))
        bild.setze(hx, y - 3, (255, 90, 150))


def extra(bild, f, leer):
    if RUMMS <= f < OFFEN + 100:                  # Konfetti
        for n in range(8):
            v = (f - RUMMS) * 0.3 - (n * 5 % 11)
            if v >= 0:
                v %= 15
                x = (19 + n * 13) % 62
                if v < 13:
                    bild.setze(x + round(math.sin(v * 0.7 + n)), v, BUNT[n % len(BUNT)])
    if f < RUMMS:
        kerzen(bild, f)
    maeuse(bild, f)
    torte(bild, f)
    fliegender_deckel(bild, f)
    kater(bild, f)


bilder = szene("kammer", [], [eff("frage", WEG[0] + 14, 16, 15, 2), eff("frage", WEG[2] + 12, 16, 15, 2), eff("ausruf", WEG[4] + 12, 12, 15, 2), eff("note", HUT + 8, 24, 57, 4), eff("note", HUT + 34, 24, 18, 4)], ende=ENDE, hinten=hinten, extra=extra)
