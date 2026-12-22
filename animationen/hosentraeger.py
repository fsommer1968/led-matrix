"""Der Weihnachtsmann bleibt mit dem Hosenträger an einer kleinen Tanne hängen und merkt es nicht, das Rentier zieht den Schlitten los, der Hosenträger wird länger und länger. Da flutscht die ganze Tanne aus dem Schnee, fliegt in hohem Bogen hinterher und landet aufrecht hinten im Schlitten."""
import math

from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _buehne import draussen, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _requisiten import SANTA, santa
from _tiere import rentier

NAME = "hosentraeger"
TITEL = "Der lange Hosenträger"
MODELL = "Opus 5.6"

NACHT = (22, 32, 100)
HEMD = SANTA[:7] + ["ycwwwwc.", "yccwwcch", "yrrrrrr.", ".rrrrrr.", ".kk..kk."]
HF = {"c": (120, 185, 255), "y": (255, 215, 60)}
GUMMI = (255, 215, 60)
TANNE = ["...w...", "..www..", "..ggg..", ".wgggw.", "..ggg..", ".ggggg.", "wgggggw", "ggggggg", "...b..."]
WURZEL = TANNE + ["..bbb..", ".b.b.b."]
TF = {"w": (240, 246, 255), "g": (0, 150, 70), "b": (170, 100, 50)}
SCHLITTEN = ["rr................", "rrr..............r", "rrrrrrrrrrrrrrrrrr", ".rrrrrrrrrrrrrrrr.", "..g......g.....g..", "ggggggggggggggggg."]
RF = {"r": (228, 40, 56), "g": (255, 205, 70)}
TX, SX = 5, 24                                          # Tanne, linke Kante des Schlittens
GEHT, SITZT, ZIEHT, PLOPP, DRIN, SCHAUT, FORT, ENDE = 16, 66, 82, 128, 152, 158, 192, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((14, 2), (33, 1), (48, 2)):
            b.setze(x, y, (170, 180, 230))


def extra(bild, f, leer):
    zug = 0
    if ZIEHT <= f < PLOPP:                              # das Gummi hält sie zurück
        p = weich(f, ZIEHT, ZIEHT + 20)
        zug = 4 * p + ((f // 3) % 2 if f > ZIEHT + 16 else 0)
    elif PLOPP <= f < FORT:
        zug = 4
    elif f >= FORT:
        zug = 4 + 44 * weich(f, FORT, ENDE)
    zug = round(zug)
    sx = SX + zug
    trab = ZIEHT <= f < PLOPP + 4 or f >= FORT
    # die Tanne: steht, biegt sich, fliegt, sitzt im Schlitten
    biegt = 0
    if f < PLOPP:
        biegt = round(2 * weich(f, ZIEHT + 10, PLOPP - 8))
        bild.rechteck(TX - 4, 13, 10, 1, (225, 232, 250))
        for k, z in enumerate(TANNE):
            hoch = len(TANNE) - 1 - k
            mal(bild, TX + 0.5 + round(biegt * hoch / 8), 13 - hoch, [z], TF)
        ax, ay = TX + 2 + biegt, 9
    elif f < DRIN:
        p = (f - PLOPP) / (DRIN - PLOPP)
        ax, ay = bogen(p, TX, 13, sx + 4, 9, 5)
        ay = max(6, ay)
        mal(bild, ax + 0.5, ay + 2, WURZEL, TF)
        bild.rechteck(TX - 2, 13, 5, 1, (120, 136, 192))
    else:
        mal(bild, sx + 4.5, 9 - (1 if f >= FORT and (f // 5) % 2 else 0), TANNE, TF)
        bild.rechteck(TX - 2, 13, 5, 1, (120, 136, 192))
    # der Weihnachtsmann
    links = False
    if f < SITZT:
        wx = 14 + (SX + 12 - 14) * weich(f, GEHT, SITZT - 8)
        y = 13 - round(3 * weich(f, SITZT - 8, SITZT))
        rx, ry = wx - 4, y - 4
    else:
        wx, y = sx + 12, 10
        rx, ry = wx - 4, 6
        links = SCHAUT <= f < FORT - 6
    if f < SITZT:                                       # zuletzt steigt er in den Schlitten
        n = 12 if f < SITZT - 5 else 10
        santa(bild, wx, y - 12 + n, f, geht=GEHT < f < SITZT - 5, zeilen=HEMD[:n], farben=HF)
    else:
        santa(bild, wx, y, f, links=links, froh=f >= SCHAUT + 14, zeilen=HEMD[:10], farben=HF)
    mal(bild, sx + 9, 13, SCHLITTEN, RF)
    # der Hosenträger spannt sich zwischen beiden
    if f < DRIN:
        ax = min(ax, rx)
        d = rx - ax
        for k in range(max(1, round(d)) + 1):
            q = k / max(1, round(d))
            haengt = 1.5 * math.sin(math.pi * q) if f < ZIEHT + 6 or f >= PLOPP else 0
            zittert = ((f // 2 + k // 4) % 2) if ZIEHT + 24 <= f < PLOPP else 0
            bild.rechteck(round(ax + d * q), round(ay + (ry - ay) * q + haengt) - (zittert if 3 < k < d - 3 else 0), 1, 1, GUMMI)
            if k % 4 < 2:
                bild.setze(ax + d * q, ay + (ry - ay) * q + haengt + 1 - (zittert if 3 < k < d - 3 else 0), (240, 90, 60))
    # das Rentier
    rentier(bild, sx + 28, 13 - (1 if trab and (f // 5) % 2 else 0), f, links=SCHAUT + 6 <= f < FORT - 6, geht=trab)
    bild.linie(sx + 17, 9, sx + 23, 9, (255, 225, 140))
    if ZIEHT + 18 <= f < PLOPP:
        tropfen(bild, f, sx + 27, 2, weit=-1)
    if PLOPP <= f < PLOPP + 8:                          # Schnee spritzt aus dem Loch
        u = f - PLOPP
        for s in (-1, 1):
            for k in (1, 2):
                bild.setze(TX + s * k * (1 + u * 0.4), 12 - k * u * 0.6 + u * u * 0.08, (240, 246, 255))
    if DRIN + 2 <= f < DRIN + 16:
        ausruf(bild, sx + 18, 0)
    if f >= SCHAUT + 16:
        herz(bild, sx + 19, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
