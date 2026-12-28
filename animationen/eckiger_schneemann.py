"""Zwei kugelrunde Schneemänner lachen den dritten aus, denn der ist ganz eckig. Da bläst die Wolke los, und die beiden Runden kullern wie Bälle davon, nur der Eckige bleibt fest stehen und hält sie mit seinen Armen auf, und nun lachen sie alle drei zusammen."""
import math

from szene import szene
from _form import mal, zeichen
from _gestalten import huepft
from _krimskrams import dreh, schneestaub, wegpunkt
from _neubau import WEISS, tag, windstriche
from _setzkasten import herzchen
from _stell import zu
from _wunderkammer import pustewolke

NAME = "eckiger_schneemann"
TITEL = "Der eckige Schneemann"
MODELL = "Opus 5.6"

HIMMEL = (70, 124, 214)
RUND = ["...hhhh...", "..hhhhhh..", "..wwwwww..", ".wwkwwkww.", ".wwwoowww.", ".wwmwwmww.", "..wwmmww..", "..ssssss..", ".wwwwwwww.", "wwwwkkwwww", "wwwwwwwwww", "wwwwkkwwww", ".wwwwwwww.", "..wwwwww.."]
ECKIG = ["..hhhhhhhh..", "..hhhhhhhh..", "..wwwwwwww..", "..wkwwwwkw..", "..wwwoowww..", "..wwwwwwww..", "..wwwmmwww..", "ssssssssssss", "wwwwwwwwwwww", "wwwwwkkwwwww", "wwwwwwwwwwww", "wwwwwkkwwwww", "wwwwwwwwwwww", "wwwwwwwwwwww"]
SF = {"w": WEISS, "k": (40, 70, 170), "o": (255, 140, 40), "m": (40, 70, 170)}
LACHT, WOLKE, BLAEST, KULLERT, DA, HAELT, ENDET, ALLE, ENDE = 14, 62, 84, 92, 126, 126, 152, 162, 212
A0, B0, EX, A1, B1 = 21, 35, 55, 33, 43


def runder(b, x, y, f, hut, schal, augen="auf", lacht=False, versatz=0, winkel=0.0):
    z = list(RUND)
    if augen == "zu" or lacht and (f // 6 + versatz) % 2 or zu(f, 50, 10 + versatz):
        z[3] = ".wggwwggw."
    if augen == "weit":
        z[5], z[6] = ".wwwwwwww.", "..wwmmww.."
    fb = {**SF, "h": hut, "s": schal, "g": (110, 130, 200)}
    if winkel:
        dreh(b, x, y - 6.5, z, fb, winkel)
    else:
        mal(b, x, y, z, fb)


def eckiger(b, x, y, f, traurig=False, froh=False, haelt=False):
    z = list(ECKIG)
    if froh and (f // 9) % 2 or zu(f, 52, 22):
        z[3] = "..wggwwggw.."
    if traurig:
        z[5], z[6] = "..wwwmmwww..", "..wwmwwmww.."
    elif froh:
        z[5], z[6] = "..wwmwwmww..", "..wwwmmwww.."
    mal(b, x, y, z, {**SF, "h": (150, 80, 230), "s": (60, 190, 110), "g": (110, 130, 200)})
    x = round(x)
    if haelt:                                           # der Arm mit dem grünen Handschuh hält die beiden auf
        b.rechteck(x - 8, y - 5, 3, 2, WEISS)
        b.rechteck(x - 10, y - 6, 3, 3, (60, 190, 110))


def extra(bild, f, leer):
    tag(bild, leer, HIMMEL)
    blaest = BLAEST <= f < ENDET
    # die Wolke kommt von links und pustet
    if f >= WOLKE:
        wx = wegpunkt(f, ((WOLKE, -12), (BLAEST - 4, 7), (ALLE + 6, 7)))
        pustewolke(bild, wx, 6, f, pustet=blaest, froh=f >= ALLE)
    if blaest:
        windstriche(bild, f, 15, 63, (1, 5, 9), tempo=2.6)
    froh = f >= ALLE
    # die beiden Runden lachen, kullern los und werden aufgehalten
    for k, (x0, x1, hut, schal) in enumerate(((A0, A1, (236, 40, 66), (255, 206, 50)), (B0, B1, (40, 170, 90), (255, 120, 60)))):
        if f < KULLERT:
            lacht = LACHT <= f < BLAEST - 6
            hop = huepft(f, 1, 4, 3 * k) if lacht else 0
            v = (f // 2) % 2 if BLAEST <= f else 0
            runder(bild, x0 + v, 13 - hop, f, hut, schal, lacht=lacht, versatz=k, augen="weit" if f >= BLAEST else "auf")
        elif f < DA:                                    # eine ganze Umdrehung in Vierteln
            p = (f - KULLERT) / (DA - KULLERT)
            x = x0 + (x1 - x0) * p
            w = math.pi / 2 * (round(p * 8) % 4)
            runder(bild, x, 13, f, hut, schal, augen="weit", winkel=w) if w else runder(bild, x, 13, f, hut, schal, augen="weit")
            for q in range(2):
                bild.setze(round(x) - 6 - q * 2, 12 - (f + 3 * q) % 3, WEISS)
        else:
            hop = huepft(f, 1, 8, 4 * k) if froh else 0
            runder(bild, x1 - (1 if k == 0 else 0), 13 - hop, f, hut, schal, lacht=froh, versatz=k, augen="weit" if f < ENDET else "auf")
        schneestaub(bild, x1, 13, f - DA, 5, WEISS, 10)
    if LACHT <= f < BLAEST - 8:                         # haha! Lachstriche neben ihnen
        for q in range(3):
            if (f // 4 + q) % 3:
                bild.rechteck(42 + (q == 1), 3 + 2 * q, 2, 1, (255, 236, 110))
    eckiger(bild, EX, 13 - (huepft(f, 1, 8) if froh else 0), f, traurig=LACHT + 4 <= f < BLAEST, froh=froh, haelt=KULLERT + 6 <= f < ALLE)
    if froh:
        herzchen(bild, 22, 0 + (f // 10) % 2)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
