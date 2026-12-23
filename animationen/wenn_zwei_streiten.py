"""Zwei Hunde zerren an einer langen Wurst, der eine nach links und der andere nach rechts, bis sie loslassen und sich anbellen, und keiner schaut mehr hin. Da kommt die Maus aus ihrem Loch und zieht die ganze Wurst hinunter, verdutzt starren die beiden in das Loch, und die Maus schaut kugelrund heraus und reicht jedem ein Stück."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import SCHATTEN, SCHNEE, draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _truhe import hund

NAME = "wenn_zwei_streiten"
TITEL = "Wenn zwei sich streiten"
MODELL = "Opus 5.6"

HIMMEL = (80, 150, 236)
WURST, WURST_H, ZIPFEL = (214, 60, 50), (255, 130, 100), (255, 214, 150)
GRAU = {"h": (176, 186, 226), "b": (90, 96, 160)}
DICK = ["..a...a..", "...bbb...", "..bkbkb..", "...bab...", "..bbbbb..", ".bbwwwbb.", "bbwwwwwbb", "bbwwwwwbb"]
DF = {"a": (255, 120, 160), "b": (185, 188, 210), "k": (10, 10, 20), "w": (240, 240, 250)}
LOS, BELLT, MAUS_DA, WEG, SUCHT, DICKE_DA, GIBT, ENDE = 66, 76, 98, 140, 156, 184, 204, 254
CX = 32


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(CX - 5, 14, 10, 1, (40, 34, 80))     # das Mauseloch
        b.rechteck(CX - 5, 15, 10, 1, (30, 24, 60))


def wurst(b, x0, x1, y, durch=0):
    """Wurst von x0 bis x1, zwei Zeilen hoch; durch = so tief hängt sie in der Mitte."""
    x0, x1 = round(x0), round(x1)
    for x in range(x0, x1 + 1):
        p = (x - x0) / max(1, x1 - x0)
        yy = round(y + durch * 4 * p * (1 - p))
        rand = x in (x0, x1)
        if rand:
            b.setze(x, yy + 1, ZIPFEL)
            continue
        b.setze(x, yy, WURST_H)
        b.setze(x, yy + 1, WURST)


def extra(bild, f, leer):
    zug = 3 * math.sin(f * 0.16) if f < LOS else 0
    # die beiden Hunde
    schritt = 6 * weich(f, SUCHT, SUCHT + 12)
    x1 = 11 + zug + schritt
    x2 = 53 + zug - schritt
    bellt = BELLT <= f < WEG + 4
    froh = f > GIBT + 10
    b1 = bellt and (f // 5) % 2
    b2 = bellt and not b1
    sucht = SUCHT + 8 <= f < DICKE_DA
    hund(bild, x1, 13 - (1 if b1 else huepft(f, 1, 7) if froh else 0), f, geht=f < LOS and (f // 6) % 2 or SUCHT <= f < SUCHT + 12, schnuppert=sucht, froh=froh)
    hund(bild, x2, 13 - (1 if b2 else huepft(f + 3, 1, 7) if froh else 0), f, links=True, geht=f < LOS and (f // 6) % 2 or SUCHT <= f < SUCHT + 12, schnuppert=sucht, froh=froh, farben=GRAU)
    # Bellen: gezackte Striche
    for an, x, s in ((b1, 19, 1), (b2, 44, -1)):
        if an:
            for k, dy in enumerate((-2, 0, 2)):
                bild.rechteck(x + (s if dy else 2 * s) - (2 if s < 0 else 0), 7 + dy, 3, 1, (255, 235, 90))
    # die Wurst
    if f < LOS:
        wurst(bild, 16 + zug, 47 + zug, 7, 1 + math.sin(f * 0.32))
    elif f < WEG:
        q = weich(f, LOS, LOS + 8)
        l, r = 16 + 3 * q, 47 - 3 * q
        y = 7 + 5 * q * q
        zieht = weich(f, MAUS_DA + 10, WEG)
        l, r = l + (CX - 1 - l) * zieht, r - (r - CX) * zieht
        if zieht < 0.98:
            wurst(bild, l, r, y, 0)
        if zieht > 0:                                   # in der Mitte verschwindet sie im Loch
            bild.rechteck(CX - 1, 13, 3, 2, WURST)
    # die Maus holt sie
    if MAUS_DA <= f < MAUS_DA + 34:
        q = weich(f, MAUS_DA, MAUS_DA + 8) - weich(f, MAUS_DA + 10, MAUS_DA + 20)
        if q > 0.05:
            y = 18 - 7 * q
            maus(bild, CX, y, f)
            bild.rechteck(CX - 5, 14, 10, 1, (40, 34, 80))
            bild.rechteck(CX - 5, 15, 10, 1, (30, 24, 60))
            if f < MAUS_DA + 10:
                wurst(bild, 19, 44, 12, 0)
    # wo ist sie geblieben?
    if SUCHT - 6 <= f < DICKE_DA:
        frage(bild, 17, 0, (255, 240, 130))
        frage(bild, 44, 0, (255, 240, 130))
    # die runde Maus reicht jedem ein Stück
    if f >= DICKE_DA:
        q = weich(f, DICKE_DA, DICKE_DA + 10)
        z = list(DICK)
        if f % 40 < 3 or froh and (f // 10) % 2:
            z[2] = "..bbbbb.."
        mal(bild, CX + 0.5, 21 - 8 * q - (huepft(f, 1, 9) if froh else 0), z, DF)
        bild.rechteck(CX - 5, 14, 10, 1, (40, 34, 80))
        bild.rechteck(CX - 5, 15, 10, 1, (30, 24, 60))
        for x in (CX - 7, CX + 6):
            bild.rechteck(x, 14, 2, 1, SCHNEE)
            bild.rechteck(x, 15, 2, 1, SCHATTEN)
        if DICKE_DA + 10 <= f < GIBT + 12:
            g = weich(f, DICKE_DA + 14, GIBT)
            for s in (-1, 1):
                wx = CX + s * (5 + 2 * g)
                bild.rechteck(round(wx) - 1, 10, 3, 2, WURST)
                bild.rechteck(round(wx) - 1, 10, 3, 1, WURST_H)
    if f >= GIBT + 14:
        herzen(bild, f, GIBT + 14, ((22, 2), (39, 2)), farbe=(255, 50, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
