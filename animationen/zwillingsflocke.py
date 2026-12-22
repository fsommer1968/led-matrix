"""Keine Schneeflocke gleicht der anderen, die kleine rosa Flocke sucht eine, die aussieht wie sie, doch die eckige passt nicht und die große blaue auch nicht. In der glatten Eiswand schaut ihr endlich eine gleiche entgegen, aber es ist nur ihr Spiegelbild, da schwebt von oben wirklich eine zweite herab, und sie tanzen zusammen."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import draussen, weich
from _form import mal
from _raffen import gerafft
from _stell import platzer, zu

NAME = "zwillingsflocke"
TITEL = "Die Flocke sucht ihren Zwilling"
MODELL = "Opus 5.6"

NACHT = (22, 34, 112)
ROSA = [".....p.....", "...p.p.p...", ".p..ppp..p.", "..p.ppp.p..", ".p.ppppp.p.", "ppppkpkpppp", ".p.ppppp.p.", "..p.ppp.p..", ".p..ppp..p.", "...p.p.p...", ".....p....."]
ECKIG = ["m....m....m", ".m.mmmmm.m.", "..m.....m..", ".m..mmm..m.", ".m.mmmmm.m.", "mm.mkmkm.mm", ".m.mmmmm.m.", ".m..mmm..m.", "..m.....m..", ".m.mmmmm.m.", "m....m....m"]
BLAU = ["b....b....b", ".b..bbb..b.", "..b..b..b..", "...bbbbb...", ".b.bbbbb.b.", "bbbbkbkbbbb", ".b.bbbbb.b.", "...bbbbb...", "..b..b..b..", ".b..bbb..b.", "b....b....b"]
FARBEN = {"p": (255, 140, 200), "m": (190, 255, 215), "b": (110, 200, 255), "k": (24, 16, 60)}
WAND = 45                                               # linke Kante der spiegelnden Eiswand
TRIFFT1, WEG1, TRIFFT2, WEG2, SPIEGEL, STOESST, TRAURIG, KOMMT, DA, TANZ, ENDE = 22, 44, 66, 88, 114, 132, 142, 158, 186, 194, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        b.rechteck(WAND, 1, 19, 13, (120, 170, 236))
        b.rechteck(WAND, 0, 19, 1, (235, 244, 255))
        b.rechteck(WAND, 1, 1, 13, (235, 244, 255))
        for k in range(5):                              # Glanzstreifen
            b.rechteck(60 - k, 3 + k, 2, 1, (165, 205, 248))


def flocke(b, x, y, zeilen, f, versatz=0, traurig=False, froh=False, farben=None):
    """Flocke mit der Mitte bei (x, y)."""
    fb = {**FARBEN, **(farben or {})}
    n = next(i for i, z in enumerate(zeilen) if "k" in z)
    z = list(zeilen)
    if zu(f, 48, 8 + versatz) or froh and (f // 9) % 2:
        c = next(c for c in z[n] if c not in ".k")
        z[n] = z[n].replace("k", c)
    if traurig:
        c = next(c for c in z[n] if c not in ".k")
        z[n + 1] = z[n + 1][:len(z[n]) // 2] + "k" + z[n + 1][len(z[n]) // 2 + 1:]
    mal(b, x + 0.5, round(y) + len(z) // 2, z, fb)


def extra(bild, f, leer):
    sx, sy = 9, 7 + math.sin(f * 0.12)
    kopf = 0
    # erst kommt die eckige, dann die große blaue – beide schütteln den Kopf
    for zeilen, t, weg, r in ((ECKIG, TRIFFT1, WEG1, 5), (BLAU, TRIFFT2, WEG2, 6)):
        if t - 22 <= f < weg + 22:
            q, p = weich(f, t - 22, t), weich(f, weg, weg + 22)
            x, y = 27 - 2 * q + (1 if r > 5 else 0), -8 + 15 * q + 17 * p
            if t + 10 <= f < weg:
                x += round(math.sin((f - t - 10) * 0.9))
                kopf = round(math.sin((f - t - 10) * 0.9 + 1.5))
            flocke(bild, x, y, zeilen, f, r)
            if t + 2 <= f < weg - 2:
                frage(bild, 16, 0)
    # die rosa Flocke
    traurig = STOESST + 6 <= f < DA - 6 or WEG1 <= f < WEG1 + 14 or WEG2 <= f < WEG2 + 14
    if f < WEG2 + 8:
        x, y = sx + kopf, sy
    elif f < TRAURIG:
        x = 9 + 23 * weich(f, WEG2 + 8, SPIEGEL) + 6 * weich(f, STOESST - 8, STOESST) - 7 * weich(f, STOESST + 2, TRAURIG)
        y = 7 + (round(math.sin(f * 0.7)) if SPIEGEL <= f < STOESST - 8 else 0)
    elif f < TANZ:
        x, y = 31, 7 + weich(f, TRAURIG, TRAURIG + 12) - weich(f, DA - 6, DA)
    else:
        w = (f - TANZ) * 0.16                           # Seite an Seite wiegen sie sich im Takt
        x, y = 28 + 4 * math.sin(w * 0.5) + 3 * (1 - weich(f, TANZ, TANZ + 10)), 7 + 1.3 * math.sin(w)
    # ihr Spiegelbild in der Eiswand, blasser und seitenverkehrt
    mx = 2 * WAND - round(x)
    if mx - 5 < 64 and x > 20:
        n = [z for z in ROSA]
        for dy, z in enumerate(n):
            for dx, c in enumerate(z):
                px = mx + 5 - dx
                if c != "." and px > WAND:
                    bild.setze(px, round(y) - 5 + dy, mischen((120, 170, 236), FARBEN[c], 0.62))
    zwilling = None
    if f >= KOMMT:
        if f < TANZ:
            q = weich(f, KOMMT, DA)
            zwilling = (13, -7 + 14 * q)
        else:
            w = (f - TANZ) * 0.16
            zwilling = (16 + 4 * math.sin(w * 0.5) - 3 * (1 - weich(f, TANZ, TANZ + 10)), 7 - 1.3 * math.sin(w))
        flocke(bild, *zwilling, ROSA, f, 5, froh=f > TANZ)
    flocke(bild, x, y, ROSA, f, 0, traurig=traurig, froh=f > TANZ or SPIEGEL + 4 < f < STOESST - 6)
    platzer(bild, f, STOESST, WAND - 1, 4, (255, 255, 255), r=4, dauer=8)
    if SPIEGEL <= f < STOESST - 4:
        herz(bild, 41, 0)
    if DA - 8 <= f < TANZ + 4:
        ausruf(bild, 39, 1)
    if f > TANZ + 8:
        herz(bild, 41, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)
