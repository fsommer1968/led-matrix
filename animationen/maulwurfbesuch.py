"""Oben tobt der Schneesturm, und tief in seinem Bau trinkt der Hase gemütlich Tee. Da bröckelt die Wand, der Maulwurf bricht mitten ins Wohnzimmer, putzt sich verlegen die Pfoten und bekommt auch eine Tasse."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "maulwurfbesuch"
TITEL = "Der Maulwurf kommt zu Besuch"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, ERDE, ERDE_H, STUBE, BODEN = (70, 90, 150), (235, 240, 255), (84, 44, 16), (130, 76, 32), (112, 40, 70), (200, 120, 50)
TISCH, KANNE, TASSE, DAMPF = (200, 120, 50), (255, 190, 0), (255, 255, 255), (190, 170, 200)
F = {"b": (250, 250, 255), "i": (255, 140, 170), "k": (16, 10, 20), "r": (60, 120, 235), "g": (205, 212, 235), "n": (255, 110, 140)}
# der Hase, Blick nach rechts; der Maulwurf mit Grubenhelm schaut nach links
HASE = ["b.b....", "bib....", "bib....", "bbbb...", "bbkbb..", "bbbbn..", ".bbb...", "rrrrr..", "rrrrrb.", "bbbbb.."]
MF = {"m": (120, 108, 160), "p": (255, 130, 150), "y": (255, 200, 0), "l": (255, 255, 230), "k": (10, 8, 14), "n": (255, 80, 120)}
MAULWURF = ["...yyyy...", ".lyyyyyy..", "..yyyyyyy.", "..mmmmmmm.", "..mkmmmmmm", "nnmmmmmmmm", "nnmmmmmmmm", "..mmmmmmmm", "ppmmmmmmmm", "pp.mmmmmm."]
HX, OBEN, UNTEN = 12, 4, 14                             # der Hase, Decke und Boden der Höhle
WAND_X = 42                                             # hier endet die Stube, dahinter ist Erde
TRINKT, BEBT, BRICHT, STEHT, SCHAEMT, TASSE_T, SETZT, PROST, ENDE = 14, 56, 88, 104, 112, 146, 168, 184, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 2, HIMMEL)
        b.rechteck(0, 2, 64, 1, SCHNEE)
        b.rechteck(0, 3, 64, 13, ERDE)
        b.rechteck(6, OBEN, WAND_X - 6, UNTEN - OBEN, STUBE)
        b.rechteck(5, OBEN + 1, 1, UNTEN - OBEN - 1, STUBE)
        b.rechteck(5, UNTEN, WAND_X - 5, 1, BODEN)
    for k in range(3):                                  # der Sturm fegt waagerecht darüber
        x = (f * 1.7 + k * 24) % 72 - 4
        bild.rechteck(round(x), k % 2, 3, 1, SCHNEE)


def stube(bild, f):
    """Ein Tischchen mit der Teekanne."""
    bild.rechteck(24, 11, 9, 1, TISCH)
    bild.rechteck(28, 12, 1, 2, TISCH)
    bebt = 1 if BEBT <= f < BRICHT and (f // 2) % 2 else 0
    bild.rechteck(27, 8 - bebt, 4, 3, KANNE)
    bild.setze(28, 7 - bebt, KANNE)
    bild.setze(26, 9 - bebt, KANNE)
    bild.setze(31, 9 - bebt, KANNE)


def tasse(bild, x, y, f):
    """Weiße Tasse, 3 breit und 2 hoch, darüber dampft es."""
    bild.rechteck(x, y, 3, 2, TASSE)
    u = (f // 6) % 3
    bild.setze(x + 1 + u % 2, y - 1 - u, DAMPF)


def hase(bild, f):
    trinkt = TRINKT <= f < TRINKT + 12 or TRINKT + 24 <= f < BEBT - 4 and (f // 14) % 2 == 0 or f >= PROST + 12 and (f // 16) % 2 == 0
    schreck = BEBT <= f < STEHT + 6
    steht = TASSE_T <= f < SETZT
    d = (f // 2) % 2 if schreck and f < BRICHT + 8 else 0
    bild.figur(HX + d, OBEN, HASE, F)
    if schreck:
        bild.rechteck(HX + 2 + d, OBEN + 3, 2, 2, (255, 255, 255))
        bild.setze(HX + 3 + d, OBEN + 4, F["k"])
    elif trinkt:
        bild.setze(HX + 2, OBEN + 4, F["b"])
        bild.rechteck(HX + 1, OBEN + 4, 2, 1, F["k"])
    if steht:                                           # er schiebt eine Tasse hinüber
        p = weich(f, TASSE_T, SETZT)
        tasse(bild, round(19 + 12 * p), round(8 - 3 * math.sin(math.pi * p)), f)
    if trinkt:
        tasse(bild, HX + 5, 9, f)
    else:
        tasse(bild, HX + 6, 11, f)


def maulwurf(bild, f):
    if f < BRICHT:                                      # erst bröckelt nur die Wand
        if f >= BEBT:
            for k in range(1 + (f - BEBT) // 8):
                bild.setze(WAND_X - 1 - k % 2, 6 + (k * 5) % 8, ERDE)
                u = (f * 2 + 7 * k) % 16
                if 6 + u < UNTEN:
                    bild.rechteck(WAND_X - 3 - (k * 3) % 4, 6 + u, 1 + k % 2, 1, ERDE)
        return
    # das Loch und der Gang dahinter
    p = weich(f, BRICHT, BRICHT + 8)
    bild.rechteck(WAND_X, 14 - round(9 * p), 22, round(9 * p), (46, 22, 8))
    for k in range(4):
        bild.rechteck(WAND_X - 1 + 2 * (k % 2) - 2, 13 - k // 2, 2, 1, ERDE)
    if p < 0.6:
        return
    x = 48 - 10 * weich(f, BRICHT + 2, STEHT)
    y = 4
    schaemt = SCHAEMT <= f < TASSE_T
    if schaemt:                                         # verlegen dreht er sich hin und her
        x += round(0.8 * math.sin((f - SCHAEMT) * 0.35))
    froh = f >= PROST
    if froh:
        y -= 1 if (f // 7) % 2 else 0
    x = round(x)
    bild.figur(x, y, MAULWURF, MF)
    if schaemt:
        bild.rechteck(x + 3, y + 6, 2, 1, (255, 110, 130))          # rote Backen
        k = (f // 4) % 2                                # er putzt sich die Pfoten
        bild.rechteck(x - 1 + k, y + 7, 2, 1, MF["p"])
        bild.rechteck(x + 1 - k, y + 8, 2, 1, MF["p"])
        for i in range(2):
            u = (f + 6 * i) % 12
            if y + 9 + u // 4 < 14:
                bild.setze(x - 1 + i, y + 9 + u // 4, ERDE)
    if froh and f % 40 < 24:
        bild.setze(x + 3, y + 4, MF["m"])
        bild.rechteck(x + 2, y + 5, 2, 1, MF["k"])
    if f >= SETZT:
        trinkt = f >= PROST + 6 and (f // 16) % 2
        tasse(bild, x - 3, y + (5 if trinkt else 7), f)
    if BRICHT <= f < BRICHT + 16:                       # Brocken fliegen
        u = f - BRICHT
        for k in range(9):
            by = 10 - (0.9 - 0.1 * (k % 4)) * u + 0.09 * u * u
            if OBEN <= by < UNTEN:
                bild.rechteck(round(WAND_X - 2 - (0.3 + 0.14 * k) * u), round(by), 1 + k % 2, 1, ERDE if k % 2 else ERDE_H)


def extra(bild, f, leer):
    stube(bild, f)
    maulwurf(bild, f)
    hase(bild, f)


bilder = szene("kammer", [], [eff("ausruf", BRICHT + 2, 12, 21, 5), eff("herz", PROST + 4, 24, 23, 6)], ende=ENDE, hinten=hinten, extra=extra)
