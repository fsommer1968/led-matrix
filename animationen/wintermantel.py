"""Auf der grünen Herbstwiese steht ein alter Mann mit langem weißem Bart und einem dicken blauen Mantel, er knöpft ihn auf, und heraus wirbelt der ganze Winter, die Wiese wird weiß und der bunte Baum auch, und das Kind baut einen Schneemann. Da knöpft der Alte den Mantel wieder zu, aller Schnee fliegt hinein, sogar der Schneemann, und der Baum wird grün, und im Gras blüht die erste Blume."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import huepft, scheibe, weich
from _figurinen import kind
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import mischen, zu

NAME = "wintermantel"
TITEL = "Der Wintermantel"
MODELL = "Opus 5.6"

HIMMEL, HIMMEL_W = (110, 176, 244), (84, 120, 206)
GRAS, GRAS_D, SCHNEE, SCHNEE_D = (56, 170, 74), (36, 120, 64), (240, 246, 255), (160, 180, 234)
LAUB, LAUB2, STAMM = (255, 130, 40), (255, 190, 60), (150, 80, 60)
JUNG, BLUETE = (70, 200, 80), (255, 150, 200)            # das neue Laub im Frühling
MANTEL, MANTEL_H, INNEN, GOLD = (44, 60, 190), (90, 120, 250), (206, 236, 255), (255, 210, 70)
ALTER = ["...ppppp...", "...ppppp...", "..wwwwwww..", "...hkhkh...", "...hhnhh...", "..wwwwwww..", "..wwwwwww..", ".mmwwwwwmm.", "mmmmwwwmmmm", "mmmmmwmmmmm", "mmmmmgmmmmm", "mmmmmmmmmmm", "mmmmmgmmmmm"]
AF = {"p": (70, 90, 230), "w": (255, 255, 255), "h": (250, 204, 168), "k": (24, 18, 60), "n": (255, 130, 120), "m": MANTEL, "g": GOLD}
AUF, WEISS, KOMMT, BAUT, STEHT, ZU, WEG, BLUEHT, ENDE = 26, 70, 84, 100, 142, 168, 206, 218, 254
MX, BX, SX = 30, 9, 49                                  # der Alte, der Baum, der Schneemann


def kaelte(x, f):
    """Wie winterlich ist es in Spalte x: 0 (Herbst) bis 1 (Winter); vom Mantel aus nach außen und zurück."""
    d = abs(x - MX)
    return weich(f, AUF + 10 + d * 0.9, AUF + 18 + d * 0.9) - weich(f, WEG - 12 - d * 0.9, WEG - 4 - d * 0.9)


def hinten(bild, f, leer):
    for b, g in ((bild, f), (leer, 0)):
        p = round(min(1, max(0, weich(g, AUF + 8, WEISS) - weich(g, ZU + 4, WEG))) * 4) / 4
        b.rechteck(0, 0, 64, 14, mischen(HIMMEL, HIMMEL_W, p))
        for x in range(64):
            k = kaelte(x, g) > 0.5
            b.setze(x, 14, SCHNEE if k else GRAS)
            b.setze(x, 15, SCHNEE_D if k else GRAS_D)


def flocken(b, f):
    """Der Winter wirbelt aus dem Mantel heraus und am Ende wieder hinein."""
    for k in range(16):
        w0 = k * 2.399
        if AUF + 6 <= f < WEISS + 14:
            u = (f - AUF - 6 + 2 * k) % 34
            if f - AUF - 6 + 2 * k < 34 and u > f - AUF - 6:
                continue
        elif ZU <= f < WEG + 2:
            u = 34 - (f - ZU + 2 * k) % 34
            if f > WEG - 10 and u > 20:
                continue
        else:
            continue
        w = w0 + u * 0.05
        x, y = MX + u * math.cos(w), 10 + u * 0.42 * math.sin(w)
        if y < 13.5 and u > 3:
            b.setze(x, y, (255, 255, 255))


def alter(b, f, offen):
    z = list(ALTER)
    if zu(f, 52, 14):
        z[3] = "...hhhhh..."
    n = round(3 * offen)
    if n:                                               # die Mantelflügel schwingen auf
        for k in range(8, 13):
            z[k] = "iiii" + z[k][4:7] + "iiii"
        z[8] = "iiiiwwwiiii"
        z[9], z[10], z[11], z[12] = "iiiiiwiiiii", "iiiiiiiiiii", "iiiiiiiiiii", "iiiiiiiiiii"
    mal(b, MX + 0.5, 13, z, {**AF, "i": INNEN})
    if n:
        for s in (-1, 1):
            for k in range(n):
                x = MX + s * (5 + k)
                b.rechteck(x, 7 + (k > 1), 1, 7 - (k > 1), MANTEL if k == n - 1 else MANTEL_H)
            b.rechteck(MX + s * (5 + n - 1), 7, 1, 1, GOLD)
        for k in range(3):                              # drinnen schneit es
            b.setze(MX - 3 + 3 * k, 9 + (f // 4 + 2 * k) % 5, (90, 140, 240))


def extra(bild, f, leer):
    offen = weich(f, AUF, AUF + 10) - weich(f, WEG - 8, WEG)
    # der Baum
    bild.rechteck(BX, 8, 2, 6, STAMM)
    kalt = kaelte(BX, f) > 0.5
    scheibe(bild, BX + 0.5, 5, 4.4, SCHNEE if kalt else JUNG if f > ZU else LAUB)
    for dx, dy in ((-2, -1), (1, 1), (2, -2), (-1, 2), (3, 1), (0, -3)):
        bild.setze(BX + dx, 5 + dy, SCHNEE_D if kalt else BLUETE if f > ZU else LAUB2)
    alter(bild, f, offen)
    flocken(bild, f)
    # der Schneemann wächst Kugel für Kugel, am Ende fliegt er in den Mantel
    p = weich(f, BAUT, BAUT + 34)
    weg = weich(f, ZU + 6, ZU + 26)
    if p > 0 and weg < 1:
        x, y = SX + (MX - SX) * weg, 13 - 5 * math.sin(weg * math.pi / 2) * (weg > 0)
        g = 1 - 0.75 * weg
        scheibe(bild, x, y - 2.5 * g + 0.5, min(1, p * 3) * 3.2 * g, (255, 255, 255))
        if p > 0.4:
            scheibe(bild, x, y - 7 * g, min(1, (p - 0.4) * 3) * 2.2 * g, (255, 255, 255))
        if p >= 1 and weg < 0.4:
            for dx, dy, c in ((-1, 7, (24, 18, 60)), (1, 7, (24, 18, 60)), (0, 6, (255, 130, 30)), (0, 3, (24, 18, 60)), (0, 1, (24, 18, 60))):
                bild.setze(x + dx, y - dy, c)
            bild.rechteck(round(x) - 2, round(y) - 10, 5, 1, (230, 50, 90))
            bild.rechteck(round(x) - 1, round(y) - 11, 3, 1, (230, 50, 90))
    # das Kind
    if f >= KOMMT:
        x = 70 - 12 * weich(f, KOMMT, KOMMT + 14)
        froh = STEHT <= f < ZU or f >= BLUEHT + 6
        hoch = huepft(f, 2, 9) if froh and f < 246 else 0
        baut = BAUT <= f < BAUT + 34
        kind(bild, x, 13 - hoch - (1 if baut and (f // 5) % 2 else 0), f, links=True, geht=f < KOMMT + 14, froh=froh)
        if ZU + 20 <= f < WEG + 6:
            frage(bild, 57, 0)
    # die erste Blume
    if f >= BLUEHT:
        h = round(4 * weich(f, BLUEHT, BLUEHT + 10))
        bild.rechteck(47, 14 - h, 1, h, (120, 230, 90))
        if h >= 4:
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(47 + dx, 9 + dy, (255, 235, 90) if (dx, dy) == (0, 0) else (255, 100, 170))
        if f >= BLUEHT + 10:
            herzen(bild, f, BLUEHT + 10, ((51, 5),), farbe=(240, 40, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
