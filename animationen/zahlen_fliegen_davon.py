"""Über dem dunklen See steht eine 3, die legt sich auf die Seite, und auf einmal ist sie ein Vogel und flattert davon. Die 2 bekommt einen Schnabel und schwimmt als Schwan über das Wasser. Unter der 1 zischt es, sie steigt als Rakete auf, und mitten in der großen 0 platzt das Feuerwerk. Da kommen Schwan und Vogel zurück und schauen zu."""
import math

from szene import szene
from _fundstuecke import DREI, SCHWAN, SCHWANF, ZWEI
from _krimskrams import dreh, puffchen
from _form import mal
from _raffen import gerafft
from _setzkasten import wird
from _stell import zu
from _stoeberkiste import EINS
from _strahlen import strahlen

NAME = "zahlen_fliegen_davon"
TITEL = "Drei, zwei, eins, und weg"
MODELL = "Opus 5.6"

HIMMEL, WASSER, GLANZ = (14, 22, 84), (30, 84, 180), (110, 170, 240)
GELB = {"y": (255, 214, 60), "w": (255, 255, 255), "k": (24, 18, 50), "o": (255, 140, 30)}
X = 32
D_DREHT, D_FLIEGT, D_WEG, Z_DA, Z_WIRD, Z_SCHWIMMT, Z_WEG, E_DA, E_ZISCHT, E_HEBT, N_DA, KNALL, ENDE = 26, 44, 82, 74, 96, 116, 164, 152, 172, 184, 200, 230, 312
NULL = ["..yyyyyyy..", ".yyyyyyyyy.", "yyy.....yyy", "yy.......yy", "yy.......yy", "yy.......yy", "yy.......yy", "yy.......yy", "yy.......yy", "yyy.....yyy", ".yyyyyyyyy.", "..yyyyyyy.."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        for x, y in ((6, 3), (17, 7), (50, 2), (59, 8)):
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 13, 64, 3, WASSER)
    for k in range(4):
        x = (5 + 17 * k + f // 8) % 62
        bild.rechteck(x, 14 + k % 2, 3, 1, GLANZ)


def vogel(b, x, y, u, links=False):
    """Vogel aus zwei Schwingen, wie ihn Kinder malen: die liegende 3; die Flügel schlagen auf und ab."""
    x, y = round(x), round(y)
    hoch = math.sin(u * 0.55)
    c = GELB["y"]
    for s in (-1, 1):
        for k in range(1, 8):
            q = k / 7
            dy = -(2.6 * math.sin(q * 2.4)) * (0.55 + 0.45 * hoch) - 1.6 * q * hoch
            b.rechteck(x + s * k, round(y + dy), 1, 2, c)
    b.rechteck(x - 1, y, 3, 3, c)
    s = -1 if links else 1
    b.setze(x + 2 * s, y, c)
    b.setze(x + 3 * s, y + 1, GELB["o"])                # Schnabel
    b.setze(x + s, y + 1, GELB["k"])


def extra(bild, f, leer):
    # die 3 kippt um und fliegt davon
    if f < D_FLIEGT:
        p = min(1, max(0, (f - D_DREHT) / (D_FLIEGT - D_DREHT - 4)))
        dreh(bild, X, 7.5 - 1.5 * p, DREI, GELB, -math.pi / 2 * p * p * (3 - 2 * p))
    elif f < D_WEG:
        u = f - D_FLIEGT
        vogel(bild, X + max(0, u - 12) * 1.35, 7 - 0.006 * max(0, u - 12) ** 2 + 0.6 * math.sin(u * 0.55), u)
    # die 2 wird ein Schwan
    if Z_DA <= f < Z_WIRD:
        p = min(1, (f - Z_DA) / 8)
        mal(bild, X + 0.5, 12 + round(10 * (1 - p)), ZWEI, GELB)
        bild.rechteck(X - 6, 13, 13, 3, WASSER)
        puffchen(bild, X, 12, f - Z_DA - 6, GLANZ, 6)
    elif Z_WIRD <= f < Z_WEG:
        sx = X + 0.5 - max(0, f - Z_SCHWIMMT) * 1.0
        if f < Z_WIRD + 16:
            wird(bild, sx, 12, [z.ljust(11, ".") for z in ZWEI], SCHWAN, {**SCHWANF, "y": GELB["y"]}, (f - Z_WIRD) / 16)
        else:
            z = list(SCHWAN)
            if zu(f, 40, 6):
                z[1] = z[1].replace("k", "w")
            mal(bild, sx, 13 - (f // 10) % 2, z, SCHWANF)
            if f >= Z_SCHWIMMT:
                for k in range(3):
                    bild.rechteck(round(sx) + 8 + 3 * k, 13 + k % 2, 2, 1, GLANZ)
    # die 1 ist eine Rakete
    if E_DA <= f:
        p = min(1, (f - E_DA) / 8)
        if f < E_HEBT:
            wackelt = (f // 2) % 2 if f >= E_ZISCHT else 0
            mal(bild, X + wackelt, 11 + round(12 * (1 - p)), EINS, GELB)
            bild.rechteck(X - 6, 13, 13, 3, WASSER)
        elif f < E_HEBT + 18:
            mal(bild, X, 11 - round(0.05 * (f - E_HEBT) ** 2), EINS, GELB)
        if E_ZISCHT <= f < E_HEBT + 18:                 # Feuer unter ihr
            y = 12 - round(0.05 * max(0, f - E_HEBT) ** 2)
            lang = 2 + (f // 2) % 2 + (3 if f >= E_HEBT else 0)
            for k in range(lang):
                b = 3 if k < 2 else 1
                bild.rechteck(X - 1 + (3 - b) // 2, y + k, b, 1, (255, 240, 150) if k == 0 else (255, 150, 30) if k < 3 else (240, 70, 40))
    # die große 0, in der es knallt
    if f >= N_DA:
        u = f - KNALL
        p = min(1, (f - N_DA) / 8)
        if u < 12:
            mal(bild, X + 0.5, 12 + round(14 * (1 - p)), NULL, GELB)
        else:                                           # der Ring zerspringt in bunte Funken
            farben = ((255, 80, 90), (255, 214, 60), (90, 200, 255), (120, 230, 130), (255, 130, 220))
            for k in range(20):
                w = k * math.pi / 10
                r = 6 + (u - 12) * 0.55
                if u < 40:
                    bild.rechteck(round(X + r * 1.5 * math.cos(w)), round(6 + r * 0.8 * math.sin(w)), 2 if u < 22 else 1, 2 if u < 22 else 1, farben[k % 5])
        strahlen(bild, f, KNALL, X, 6, ((255, 240, 150), (255, 80, 110)), 3 if u < 12 else 5, HIMMEL, 34)
        strahlen(bild, f, KNALL + 16, 12, 6, ((255, 240, 200), (90, 200, 255)), 5, HIMMEL, 30)
        strahlen(bild, f, KNALL + 22, 42, 6, ((255, 240, 200), (120, 230, 130)), 5, HIMMEL, 30)
        strahlen(bild, f, KNALL + 40, 24, 5, ((255, 240, 200), (255, 130, 220)), 4, HIMMEL, 30)
        strahlen(bild, f, KNALL + 48, 40, 5, ((255, 240, 200), (255, 160, 60)), 4, HIMMEL, 30)
        # Schwan und Vogel kommen zurück und schauen zu
        if u > 28:
            mal(bild, min(8, -8 + (u - 28) * 0.7) + 0.5, 13 - (f // 10) % 2, SCHWAN, SCHWANF, True)
            vogel(bild, max(55, 76 - (u - 28) * 0.8), 6 + 0.8 * math.sin(f * 0.3), f * 0.8, True)
        for y in range(13, 16):                         # das Wasser bleibt vorn
            for x in range(64):
                if u < 6 and p < 1:
                    bild.px[y][x] = WASSER


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
