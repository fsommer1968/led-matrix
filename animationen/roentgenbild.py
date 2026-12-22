"""Dem Schneemann rumpelt es im Bauch, die Eule schiebt den großen Röntgenschirm vor ihn, und darin sieht man in seinem Bauch ein Mäuschen im Bett unter einer Lampe schlafen. Es wacht auf, macht ein kleines Fenster auf und winkt heraus."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import schlaf
from _form import mal, oval
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "roentgenbild"
TITEL = "Das Röntgenbild"
MODELL = "Opus 5.6"

HIMMEL = (32, 48, 140)
MANN, MANN_D, HUT, MOEHRE, AUGE = (252, 252, 255), (190, 204, 240), (160, 100, 240), (255, 140, 40), (24, 20, 44)
RAHMEN, SCHIRM, STRAHL, STRAHL_H = (250, 190, 60), (4, 18, 40), (60, 200, 230), (190, 250, 255)
EULE = [".b.....b.", ".bbbbbbb.", "bwwwbwwwb", "bwkwbwkwb", "bwwwowwwb", "bbbbobbbb", "bbyyyyybb", "bbyyyyybb", ".byyyyyb.", "..o...o.."]
EF = {"b": (176, 112, 70), "w": (255, 255, 255), "k": (20, 16, 36), "o": (255, 160, 40), "y": (240, 206, 150)}
SX, RUMPELT, KOMMT, DA, AN, WECKT, FORT, FENSTER, ENDE = 40, 10, 40, 82, 92, 142, 172, 200, 254


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((4, 3), (57, 2), (61, 9)):
            b.setze(x, y, (140, 155, 225))


def schneemann(bild, f):
    rumpelt = f < AN and (f // 24) % 2 == 0 and f > RUMPELT
    dx = (1 if (f // 2) % 2 else -1) * (1 if rumpelt else 0)
    froh = f >= FENSTER + 12
    hoch = huepft(f, 1, 9) if froh else 0
    oval(bild, SX + dx, 9.4 - hoch, 6 + (0.5 if rumpelt else 0), 4.6, MANN)
    x, y = SX, 4 - hoch
    oval(bild, x, y - 0.2, 3, 2.6, MANN)
    bild.rechteck(x - 3, y - 3, 7, 1, HUT)
    bild.rechteck(x - 2, y - 4, 5, 1, HUT)
    for s in (-1, 1):
        bild.setze(x + (2 if s < 0 else 1) * s, y - 1, AUGE if not zu(f, 50) else (150, 165, 205))
    bild.rechteck(x - 3 - 1, y + 0, 3, 1, MOEHRE)
    for s in (-1, 1):                                   # Zweigarme
        for k in range(3):
            bild.setze(x + s * (7 + k), 8 - hoch - (k if froh else 0) + (0 if froh else k // 2), (150, 96, 60))
    if rumpelt:                                         # es grummelt: kleine Zacken am Bauch
        for k in range(3):
            bild.setze(x + dx + 8, 9 + k * 2, (255, 225, 90))
            bild.setze(x + dx - 8, 9 + k * 2, (255, 225, 90))


def bett(bild, f, x, wach):
    """Was der Schirm zeigt: Bett, Lampe und Mäuschen in leuchtenden Strichen; x = Mitte."""
    bild.rechteck(x - 7, 12, 14, 1, STRAHL)             # Bettkasten
    bild.rechteck(x - 7, 8, 1, 5, STRAHL)
    bild.rechteck(x + 6, 10, 1, 3, STRAHL)
    bild.rechteck(x - 2, 10, 8, 2, (60, 110, 230))      # Decke
    bild.rechteck(x + 3, 2, 1, 2, STRAHL)               # Lampe
    bild.rechteck(x + 2, 4, 3, 1, STRAHL_H if not wach else (255, 240, 140))
    k = 0 if not wach else 2
    bild.rechteck(x - 6, 9 - k, 4, 3, STRAHL_H)         # Kopf
    bild.rechteck(x - 6, 8 - k, 1, 1, (255, 150, 180))
    bild.rechteck(x - 3, 8 - k, 1, 1, (255, 150, 180))
    if wach:
        bild.rechteck(x - 5, 11, 3, 1, STRAHL_H)
        bild.setze(x - 5, 8, (10, 20, 50))
        bild.setze(x - 3, 8, (10, 20, 50))
        if (f // 5) % 2:
            bild.rechteck(x - 1, 6, 1, 2, STRAHL_H)
        else:
            bild.rechteck(x - 1, 7, 2, 1, STRAHL_H)
    else:
        bild.rechteck(x - 5, 10, 2, 1, (30, 90, 130))
        schlaf(bild, f, x - 2, 6, STRAHL)


def extra(bild, f, leer):
    schneemann(bild, f)
    if f >= FENSTER:                                    # Fensterchen im Bauch, die Maus winkt
        p = weich(f, FENSTER, FENSTER + 8)
        hoch = huepft(f, 1, 9) if f >= FENSTER + 12 else 0
        b = round(3 * p)
        bild.rechteck(SX - b, 7 - hoch, 2 * b + 1, 5, (255, 214, 100))
        if p >= 1:
            bild.rechteck(SX - 2, 7 - hoch, 2, 1, (255, 120, 160))
            bild.rechteck(SX + 1, 7 - hoch, 2, 1, (255, 120, 160))
            bild.rechteck(SX - 2, 8 - hoch, 5, 4, (178, 182, 208))
            bild.setze(SX - 1, 9 - hoch, AUGE)
            bild.setze(SX + 1, 9 - hoch, AUGE)
            bild.setze(SX, 10 - hoch, (255, 120, 160))
            if (f // 5) % 2:
                bild.setze(SX + 3, 8 - hoch, (178, 182, 208))
            else:
                bild.setze(SX + 3, 10 - hoch, (178, 182, 208))
    # die Eule schiebt den Schirm herbei und wieder fort
    p = weich(f, KOMMT, DA) - weich(f, FORT, FORT + 24)
    ex = -28 + 47 * p
    geht = 0 < p < 1
    if f >= KOMMT and p > 0:
        x = round(ex) + 21                              # Mitte des Schirms
        bild.rechteck(x - 10, 0, 21, 14, RAHMEN)
        bild.rechteck(x - 9, 1, 19, 12, SCHIRM)
        if f >= AN and (f >= AN + 10 or (f // 2) % 2):
            bild.rechteck(x - 9, 1, 19, 12, SCHIRM)
            for k in range(28):                         # der Bauch als leuchtender Umriss
                w = k * math.pi / 14
                bild.setze(x + 8.6 * math.cos(w), 6.5 + 5.4 * math.sin(w), (30, 110, 140))
            bett(bild, f, x, f >= WECKT + 6)
        for s in (-7, 7):
            bild.rechteck(x + s - 1, 13, 2, 1, (40, 34, 60))
    if f >= KOMMT:
        z = list(EULE)
        if zu(f, 41, 5) or f >= FENSTER + 10:
            z[3] = "bkkkbkkkb"
        klopft = WECKT <= f < WECKT + 10
        x = ex + 4 if f < FORT + 24 else -28 + 47 * 0 + 32 * weich(f, FENSTER - 8, FENSTER + 8) + 4
        if f < FORT + 24 or f >= FENSTER - 8:
            mal(bild, x, 13 - ((f // 4) % 2 if geht else (f // 3) % 2 if klopft else huepft(f, 1, 9) if f > FENSTER + 20 else 0), z, EF)


bilder = gerafft(szene("kammer", [], [eff("frage", RUMPELT + 14, 18, 53, 1), eff("ausruf", WECKT, 12, 18, 0), eff("herz", FENSTER + 24, 24, 24, 3)], ende=ENDE, hinten=hinten, extra=extra), 253)
