"""Der Kater malt einen kleinen roten Teufel an die Wand, da zwinkert der, springt herunter und stibitzt einen Keks nach dem anderen vom Teller. Schnell nimmt die Maus den Pinsel und malt einen kleinen Engel daneben, der flattert herab und reicht dem Teufel die Hand, und da tanzen die beiden miteinander durch die Stube."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zimmer, zu
from _truhe import kater
from _wunderkiste import keks

NAME = "wandteufel"
TITEL = "Der Teufel an der Wand"
MODELL = "Opus 5.6"

WAND = (70, 110, 200)
TEUFEL = ["r.....r", "rr...rr", ".rrrrr.", ".rkrkr.", ".rrrrr.", "..www..", ".rrrrr.", "..r.r.."]
TF = {"r": (245, 35, 50), "k": (20, 10, 30), "w": (255, 250, 240)}
ENGEL = ["..yyyyy..", ".........", "..hhhhh..", "..hkskh..", "f.sssss.f", "fffwwwfff", ".fwwwwwf.", "..w...w.."]
EF = {"y": (255, 225, 60), "h": (255, 190, 50), "k": (20, 10, 30), "s": (250, 212, 180), "f": (190, 236, 255), "w": (255, 255, 255)}
MALT1, FERTIG1, LOS, KEKS1, KEKS2, MALT2, FERTIG2, FLIEGT, TANZ, ENDE = 14, 46, 58, 84, 108, 132, 164, 174, 192, 254
BX = 27                                                 # hier entstehen die Bilder an der Wand


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def teufel(b, x, y, f, links=False, kaut=False):
    z = list(TEUFEL)
    if zu(f, 30, 8):
        z[3] = ".rrrkr."
    if kaut and (f // 3) % 2:
        z[5] = "..rkr.."
    mal(b, x, y, z, TF, links)
    s = -1 if links else 1                              # der Schwanz
    x, y = round(x), round(y)
    b.setze(x - s * 3, y - 1, TF["r"])
    b.setze(x - s * 4, y - 1, TF["r"])
    b.setze(x - s * 5, y - 2 - (f // 5) % 2, TF["r"])


def engel(b, x, y, f):
    z = list(ENGEL)
    if zu(f, 40, 12):
        z[3] = "..hsssh.."
    if (f // 4) % 2:
        z[4], z[5] = "..sssss..", "fffwwwfff"
        z[6] = "ffwwwwwff"
    mal(b, x, y, z, EF)


def gemalt(b, x, y, zeilen, farben, p):
    """Vom Bild sind erst die oberen Zeilen da; liefert den Ort der Pinselspitze."""
    zahl = sum(len(z) for z in zeilen) * p
    breit = len(zeilen[0])
    k = 0
    ort = (x, y - len(zeilen) + 1)
    for dy, z in enumerate(zeilen):
        for dx in range(breit) if dy % 2 == 0 else range(breit - 1, -1, -1):
            if k >= zahl:
                return ort
            px, py = round(x - breit / 2) + dx, y - len(zeilen) + 1 + dy
            if z[dx] != ".":
                b.setze(px, py, farben[z[dx]])
            ort = (px, py)
            k += 1
    return ort


def pinsel(b, x0, y0, x1, y1, farbe):
    b.linie(round(x0), round(y0), round(x1), round(y1), (250, 200, 120))
    b.rechteck(round(x1), round(y1), 2, 2, farbe)


def extra(bild, f, leer):
    # Tisch mit Tellern voller Kekse
    bild.rechteck(41, 10, 21, 1, (240, 170, 96))
    bild.rechteck(43, 11, 1, 3, (190, 110, 60))
    bild.rechteck(59, 11, 1, 3, (190, 110, 60))
    for k, x in enumerate((45, 51, 57)):
        weg = (KEKS1, KEKS2, ENDE)[k]
        if f < weg:
            keks(bild, x, 7)
    # der Kater
    zurueck = weich(f, LOS + 6, LOS + 20)
    kx = 13 - 5 * zurueck
    schreck = LOS <= f < MALT2
    kater(bild, kx, 13, f, augen="weit" if schreck else "auf", maul="auf" if LOS <= f < LOS + 26 else "zu", geht=LOS + 6 < f < LOS + 20)
    # der Teufel
    if f < LOS:
        p = min(1, max(0, (f - MALT1) / (FERTIG1 - MALT1)))
        ort = gemalt(bild, BX, 8, TEUFEL, TF, p)
        if f < FERTIG1:
            pinsel(bild, 18, 7, ort[0] - 1, ort[1], TF["r"])
        elif zu(f, 100, FERTIG1 + 6):
            bild.setze(BX - 2, 4, TF["r"])
    else:
        if f < KEKS1:
            p = (f - LOS) / (KEKS1 - 4 - LOS)
            if p < 0.5:
                x, y = bogen(p * 2, BX, 8, 35, 13, 0.6)
            else:
                x, y = 35, 13 - huepft(f, 1, 6)
        elif f < FLIEGT:
            x, y = 35, 13 - huepft(f, 1, 6)
        else:
            x, y = 35, 13
        links = False
        if f >= TANZ:                                   # die beiden drehen sich umeinander
            x, y = 36.5 + 1.2 * math.sin(f * 0.16), 13 - huepft(f, 2, 7)
            links = True
        elif f >= FLIEGT:
            x = 35 + 1.5 * weich(f, FLIEGT, TANZ)
            links = True
        for t, k0 in ((KEKS1, 45), (KEKS2, 51)):        # der Keks fliegt ihm ins Maul
            u = f - t
            if 0 <= u < 12:
                q = u / 12
                keks(bild, k0 + (39 - k0) * q, 7 + 2 * q - 5 * q * (1 - q), 1)
        kaut = any(t + 10 <= f < t + 24 for t in (KEKS1, KEKS2))
        teufel(bild, x, y, f, links=links, kaut=kaut)
        if kaut:
            for k in range(3):
                bild.setze(39 + k, 9 + (f + 3 * k) % 5, (240, 176, 90))
    # die Maus malt den Engel
    mx = 22.5 - 6 * weich(f, FERTIG2 + 2, FLIEGT)
    maus(bild, mx, 13 - (huepft(f + 3, 1, 7) if f >= TANZ else 0), f, zu_=f >= TANZ and (f // 9) % 2 == 0)
    if MALT2 - 12 <= f < TANZ:
        if f < FERTIG2 + 4:
            p = min(1, max(0, (f - MALT2) / (FERTIG2 - MALT2)))
            if p > 0:
                ort = gemalt(bild, BX, 7, ENGEL, EF, p)
                if f < FERTIG2:
                    pinsel(bild, mx + 3, 10, ort[0] - 1, ort[1], (255, 255, 255))
            else:
                pinsel(bild, mx + 3, 10, mx + 5, 7, (255, 255, 255))
    if f >= FLIEGT:
        if f < TANZ:
            x, y = bogen((f - FLIEGT) / (TANZ - FLIEGT), BX, 7, 27.5, 12, 0)
        else:
            x, y = 27.5 + 1.2 * math.sin(f * 0.16), 13 - huepft(f, 2, 7)
        engel(bild, x, y, f)
    if LOS + 14 <= f < KEKS1:
        ausruf(bild, 19, 0, (255, 225, 90))
    if f >= TANZ + 10:
        herzen(bild, f, TANZ + 10, ((47, 2),), farbe=(255, 90, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
