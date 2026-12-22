"""Unter dem Bett leuchten zwei große Augen, das Kind zieht sich erschrocken die Decke über die Nase. Doch das kleine Monster zittert nur vor Kälte, da hebt das Kind die Decke, und bald schlafen beide nebeneinander."""
import math

from szene import eff, szene
from _buehne import weich
from _figurinen import schlaf
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "bettmonster"
TITEL = "Das Monster unter dem Bett"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D, NACHT = (40, 34, 104), (120, 68, 40), (76, 42, 28), (8, 14, 60)
HOLZ, DUNKEL, KISSEN, DECKE, DECKE_H = (210, 130, 66), (14, 10, 40), (250, 250, 255), (235, 60, 80), (255, 150, 160)
HAUT, HAAR, AUGE = (246, 204, 170), (190, 110, 50), (24, 18, 44)
MONSTER = [".y.....y.", ".mm...mm.", "mmmmmmmmm", "mwwmmmwwm", "mwkmmmwkm", "mmmmmmmmm", "mmmkkkmmm", "mmwmmmwmm", ".mmmmmmm.", ".mm...mm."]
MF = {"y": (255, 215, 80), "m": (80, 220, 180), "w": (255, 255, 255), "k": (24, 18, 44)}
BL, BR = 18, 62                                         # Bett von … bis …
AUGEN_AN, SCHRECK, KOMMT, STEHT, HEBT, STEIGT, LIEGT, ENDE = 26, 44, 74, 100, 132, 146, 172, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
        b.rechteck(3, 1, 10, 7, HOLZ)                   # Fenster: draußen schneit es
        b.rechteck(4, 2, 8, 5, NACHT)
    for k in range(4):
        y = (f // 4 + 2 * k) % 5
        bild.setze(4 + (3 * k) % 8, 2 + y, (220, 230, 255))
    bild.rechteck(3, 8, 10, 1, (240, 246, 255))


def monster(bild, x, y, f, zeilen=None, zittert=False, zu_=False, oben=None):
    z = list(MONSTER)
    if zu_ or zu(f, 46, 30):
        z[3], z[4] = "mmmmmmmmm", "mkkmmmkkm"
    if zittert:
        x += (f // 2) % 2
        z[6] = "mmkwkwkmm" if (f // 2) % 2 else "mmwkwkwmm"
    z = z[:oben] if oben else z
    mal(bild, x, y - len(MONSTER) + len(z), z, MF)


def extra(bild, f, leer):
    liegt = f >= LIEGT
    # unter dem Bett ist es dunkel
    bild.rechteck(BL + 2, 11, BR - BL - 3, 3, DUNKEL)
    if AUGEN_AN <= f < KOMMT + 8:
        dx = round(1.4 * math.sin((f - AUGEN_AN) * 0.12)) if f < KOMMT else -round(12 * weich(f, KOMMT, KOMMT + 8))
        if not zu(f, 26, 14):
            for ax in (31, 37):
                bild.rechteck(ax + dx, 11, 3, 3, (255, 240, 120))
                bild.rechteck(ax + dx, 12, 1, 2, AUGE)
    # Bettgestell, Kopfende rechts
    bild.rechteck(BL, 10, BR - BL + 1, 1, HOLZ)
    bild.rechteck(BL, 7, 2, 7, HOLZ)
    bild.rechteck(BR - 1, 2, 2, 12, HOLZ)
    bild.rechteck(BL + 2, 9, BR - BL - 3, 1, (240, 244, 255))
    bild.rechteck(53, 7, 8, 3, KISSEN)
    # das Kind: der Kopf auf dem Kissen, schaut nach links
    hoch = 1 if SCHRECK <= f < SCHRECK + 6 else 0
    schlaeft = f < AUGEN_AN - 4 or f >= LIEGT + 18
    ky = 4 - hoch
    bild.rechteck(53, ky, 6, 6, HAUT)
    bild.rechteck(53, ky - 1, 7, 2, HAAR)
    bild.rechteck(58, ky, 2, 5, HAAR)
    if schlaeft or zu(f, 51, 40):
        bild.rechteck(53, ky + 3, 2, 1, AUGE)
        bild.rechteck(56, ky + 3, 2, 1, AUGE)
    else:
        weit = SCHRECK <= f < STEHT
        for ax in (53, 56):
            bild.rechteck(ax, ky + 2, 2, 2, (255, 255, 255) if weit else HAUT)
            bild.rechteck(ax, ky + 2, 1, 2, AUGE)
    if not SCHRECK <= f < STEHT:
        bild.rechteck(54, ky + 5, 2, 1, (220, 80, 90))
    # Monster steigt ins Bett: unter die Decke neben das Kind
    if STEIGT <= f:
        p = weich(f, STEIGT, LIEGT)
        mx = 12 + 30 * p
        my = 13 - 1.5 * p - 5 * math.sin(math.pi * min(1, p * 1.15)) * (p < 0.87)
        if p < 0.9:
            monster(bild, mx, my, f)
        else:
            monster(bild, 44, 11, f, oben=8, zu_=f >= LIEGT + 26)
    # die Decke, reicht sonst bis zum Hals, beim Erschrecken bis über die Nase
    kante = 52
    if SCHRECK <= f < STEHT:
        bild.rechteck(50, ky + 4, 9, 6 - ky, DECKE)
        bild.rechteck(50, ky + 4, 9, 1, DECKE_H)
        for hx in (52, 57):                             # zwei Hände halten sie fest
            bild.rechteck(hx, ky + 4, 1, 1, HAUT)
    if HEBT <= f < LIEGT - 4:                           # hebt einladend die Decke
        for k in range(28):
            h = round(5 * math.sin(math.pi * min(1, k / 27) * 0.5))
            bild.rechteck(48 - k, 4 + round(k * 0.1), 1, 2, DECKE if k % 6 else DECKE_H)
        bild.rechteck(49, 4, 3, 6, DECKE)
    else:
        for x in range(BL + 2, kante):
            h = 2 + round(1.2 * math.sin((x - BL) / (kante - BL) * math.pi)) + (1 if x > 40 else 0)
            if liegt and 37 <= x <= 51:                 # darunter liegt jetzt noch jemand
                h = 3
            atmet = 1 if schlaeft and (f // 16) % 2 and 26 < x < 40 else 0
            bild.rechteck(x, 10 - h - atmet, 1, h + atmet, DECKE_H if (x - BL) % 7 == 0 else DECKE)
    # das Monster kommt hervor und bibbert
    if KOMMT + 4 <= f < STEIGT:
        p = weich(f, KOMMT + 4, KOMMT + 18)
        monster(bild, 21 - 10 * p, 13, f, zittert=f >= STEHT - 6)
        if f >= STEHT - 6:
            for k in range(3):
                bild.setze(4 + (k + f // 3) % 2, 6 + 2 * k, (150, 220, 255))
                bild.setze(17 + (k + f // 3) % 2, 6 + 2 * k, (150, 220, 255))
    if f >= LIEGT + 26:
        schlaf(bild, f, 34, 4)


bilder = gerafft(szene("kammer", [], [eff("ausruf", SCHRECK, 14, 46, 1), eff("herz", LIEGT + 6, 24, 36, 4)], ende=ENDE, hinten=hinten, extra=extra), 230)
