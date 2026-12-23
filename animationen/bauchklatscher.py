"""Zwei Pinguine springen einer nach dem anderen elegant ins Wasserloch, und es spritzt kaum. Da nimmt der dicke Elefant Anlauf und macht den größten Bauchklatscher der Welt, das ganze Wasser fliegt in die Luft, und dann sitzt er im leeren Loch, und auf seinem Kopf zappelt ein Fisch."""
import math

from szene import szene
from _beiwerk import ausruf
from _figurinen import PINGU, PINGUF, bogen, pinguin
from _fundus import elefant
from _gestalten import huepft
from _raffen import gerafft
from _spielkiste import fisch
from _werkbank import gedreht

NAME = "bauchklatscher"
TITEL = "Der größte Bauchklatscher der Welt"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_H, EIS_D = (56, 116, 212), (130, 196, 246), (236, 248, 255), (84, 146, 220)
WASSER, WASSER_H, GRUND = (0, 96, 200), (110, 206, 255), (40, 60, 130)
L0, L1, EISZEILE = 20, 41, 11                           # Loch von Spalte bis Spalte, oberste Eiszeile
SPRUNG1, SPRUNG2, PLATZ1, PLATZ2 = 16, 42, 59, 50
RENNT, HEBT_AB, KLATSCH, REGEN, SITZT, FROH, ENDE = 92, 114, 130, 156, 162, 196, 254


def hinten(bild, f, leer):
    for b, voll in ((bild, f < KLATSCH), (leer, True)):
        b.rechteck(0, 0, 64, EISZEILE, HIMMEL)
        b.rechteck(0, EISZEILE, 64, 5, EIS)
        b.rechteck(0, EISZEILE, 64, 1, EIS_H)
        b.rechteck(0, 15, 64, 1, EIS_D)
        b.rechteck(L0, EISZEILE, L1 - L0 + 1, 4, HIMMEL if not voll else WASSER)
        if voll:
            b.rechteck(L0, EISZEILE, L1 - L0 + 1, 1, HIMMEL)
            b.rechteck(L0, EISZEILE + 1, L1 - L0 + 1, 1, WASSER_H)
        else:                                           # leer, nur noch nasse Wände
            b.rechteck(L0, EISZEILE, L1 - L0 + 1, 4, GRUND)
            b.rechteck(L0, EISZEILE, L1 - L0 + 1, 1, HIMMEL)


def spritz(b, u, x, y, n, kraft, farbe=WASSER_H):
    if 0 <= u < 22:
        for k in range(n):
            w = math.pi * (k + 0.5) / n
            v = kraft * (0.75 + 0.25 * (k % 2))
            py = y - v * math.sin(w) * u * 0.5 + 0.06 * u * u
            if py <= y + 1:
                b.setze(x + v * math.cos(w) * u * 0.4, py, farbe)


def springer(bild, f, t, start, platz, k):
    """Ein Pinguin springt mit dem Kopf voran ins Loch und kommt rechts wieder heraus."""
    ab, rein, auf, da = t + 10, t + 24, t + 36, t + 46
    if f < t:
        pinguin(bild, start, EISZEILE - 1, f, versatz=9 * k)
    elif f < ab:
        pinguin(bild, start + (17 - start) * (f - t) / (ab - t), EISZEILE - 1, f, geht=True)
    elif f < rein:
        p = (f - ab) / (rein - ab)
        x, y = bogen(p, 18, 6, 31, 11, 1.4)
        zeile = [list(z) for z in bild.px[12:]]
        gedreht(bild, x, y, PINGU, PINGUF, 0.4 + 2.2 * p)
        bild.px[12:] = zeile                            # was unter Wasser ist, sieht man nicht
    elif f < auf:
        spritz(bild, f - rein, 31, 11, 5, 1.3)
    elif f < da:
        p = (f - auf) / (da - auf)
        x, y = bogen(p, 38, 14, platz, EISZEILE - 1, 1.6)
        pinguin(bild, x, y, f, links=False)
        bild.rechteck(L0, 12, L1 - L0 + 1, 1, WASSER_H)
        bild.rechteck(L0, 13, L1 - L0 + 1, 2, WASSER)
    else:
        froh = da <= f < da + 20 or f >= FROH
        nass = KLATSCH + 6 <= f < FROH
        pinguin(bild, platz, EISZEILE - 1 - (huepft(f + 5 * k, 2, 8) if froh else 0), f, links=True, froh=froh and f >= FROH, versatz=7 * k)
        if nass:                                        # es tropft von ihnen
            for d in (-3, 0, 2):
                bild.setze(platz + d, 4 + (f // 3 + 2 * d) % 7, WASSER_H)


def extra(bild, f, leer):
    springer(bild, f, SPRUNG1, 12, PLATZ1, 0)
    springer(bild, f, SPRUNG2, 4, PLATZ2, 1)
    # der Elefant nimmt Anlauf
    if RENNT <= f < HEBT_AB:
        p = (f - RENNT) / (HEBT_AB - RENNT)
        elefant(bild, -10 + 21 * p ** 1.4, EISZEILE - 1, f * 2, [(0, 0), (2, 1), (4, 2)], geht=True)
    elif HEBT_AB <= f < KLATSCH:                        # und springt mit dem Bauch voran
        p = (f - HEBT_AB) / (KLATSCH - HEBT_AB)
        x, y = bogen(p, 11, 9, 30, 13, 0.8)
        elefant(bild, x, max(8, y), f, [(0, 0), (2, -1), (4, -3)], beine=False)
        for d in (-9, 4):                               # alle Beine von sich gestreckt
            bild.rechteck(round(x) + d, round(max(8, y)) - 1, 3, 2, (104, 122, 184))
    elif f >= KLATSCH:
        platsch = f < KLATSCH + 4
        y = 12 if platsch else 14
        froh = f >= FROH
        elefant(bild, 30, y, f, [(0, 0), (2, 1), (3, 4)] if not froh else [(0, 0), (2, -1), (4, -3)], beine=not platsch, zu_=f < KLATSCH + 10, froh=froh)
    # das ganze Wasser fliegt in die Luft
    u = f - KLATSCH
    if 0 <= u < 30:
        for x in range(12, 46):
            d = abs(x - 30.5)
            if 8 <= d <= 24:
                hoch = 15 * math.sin(math.pi * min(1, (u + 2) / 26)) * (1 - (d - 8) / 26) * (0.75 + 0.25 * math.sin(x * 2.1))
                mitte = 11 - hoch * 0.55 - (4 if u > 14 else 0) + max(0, u - 14) * 0.7
                dick = max(0, hoch * 0.5)
                for y in range(round(mitte - dick), min(EISZEILE, round(mitte + dick) + 1)):
                    if u < 14 or (x * 3 + y * 5 + u) % 4 < 2:
                        bild.setze(x, y, WASSER_H if y < mitte - dick + 1.5 else (60, 160, 240))
    # danach regnet es
    if REGEN - 8 <= f < FROH - 8:
        for k in range(8):
            y = (f * 0.9 + 5 * k) % 15 - 2
            if y < EISZEILE:
                bild.rechteck(6 + (k * 17) % 56, round(y), 1, 2, WASSER_H)
    # auf dem Kopf zappelt ein Fisch
    if f >= KLATSCH + 12:
        q = min(1, (f - KLATSCH - 12) / 14)
        y = -4 + 6 * q
        zappelt = (f // 4) % 2
        fisch(bild, 33 + zappelt, y - (zappelt if q >= 1 else 0), links=zappelt == 1)
    if SITZT + 6 <= f < FROH - 4:
        ausruf(bild, 43, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
