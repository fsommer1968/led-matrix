"""Zwei kugelrunde Schneemänner zeigen auf den dritten und lachen ihn aus, denn der ist ganz eckig, und ihm kullert eine Träne herunter. Da bläst die Wolke los, und die beiden Runden kullern wie Bälle davon, nur der Eckige bleibt fest stehen und hält sie auf, und nun haben sie ihn lieb und lachen alle drei zusammen."""
import math

from szene import szene
from _form import mal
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
RUND = ["...hhhh...", "..hhhhhh..", "..wwwwww..", ".wwkwwkww.", ".wwwoowww.", ".wwwwwwww.", "..wwwwww..", "..ssssss..", ".wwwwwwww.", "wwwwkkwwww", "wwwwwwwwww", ".wwwkkwww."]
ECKIG = ["..hhhhhhhh..", "..hhhhhhhh..", "..wwwwwwww..", "..wwkwwkww..", "..wwwoowww..", "..wwwwwwww..", "..wwwwwwww..", "ssssssssssss", "wwwwwwwwwwww", "wwwwwkkwwwww", "wwwwwwwwwwww", "wwwwwkkwwwww"]
SF = {"w": WEISS, "k": (40, 60, 150), "o": (255, 140, 40), "g": (120, 140, 210), "r": (180, 40, 80), "z": (255, 150, 170), "t": (60, 150, 255)}
LACHT, WOLKE, BLAEST, KULLERT, DA, ENDET, ALLE, ENDE = 14, 62, 84, 92, 130, 150, 160, 212
A0, B0, EX, A1, B1 = 13, 27, 55, 30, 42


def runder(b, x, y, f, hut, schal, art="", versatz=0, winkel=0.0, zeigt=False):
    """Runder Schneemann, 10 breit und 12 hoch; art: '', lacht (Mund weit offen, Augen zu) oder weit (erschrocken)."""
    z = list(RUND)
    if art == "lacht":
        z[3], z[5], z[6] = ".wggwwggw.", ".wwrrrrww.", "..wwzzww.."
    elif art == "weit":
        z[5] = ".wwwrrwww."
    else:
        z[5], z[6] = ".wwkwwkww.", "..wwkkww.."
    fb = {**SF, "h": hut, "s": schal}
    if winkel:
        dreh(b, x, y - 5.5, z, fb, winkel)
        return
    mal(b, x, y, z, fb)
    if zeigt:                                           # der Arm zeigt auf den Eckigen
        b.rechteck(round(x) + 5, y - 3, 3, 1, (150, 90, 60))
        b.setze(round(x) + 8, y - 4, (150, 90, 60))


def eckiger(b, x, y, f, art="", haelt=False):
    z = list(ECKIG)
    if art == "traurig":
        z[3], z[5], z[6] = "..wggwwggw..", "..wwwkkwww..", "..wwkwwkww.."
    elif art == "froh":
        if (f // 9) % 2:
            z[3] = "..wggwwggw.."
        z[5], z[6] = "..wwrrrrww..", "..wwwzzwww.."
    elif zu(f, 52, 22):
        z[3] = "..wggwwggw.."
    if art == "":
        z[6] = "..wwkkkkww.."
    mal(b, x, y, z, {**SF, "h": (150, 80, 230), "s": (60, 190, 110)})
    x = round(x)
    if art == "traurig" and f % 22 < 14:                # eine dicke Träne
        b.rechteck(x + 2, y - 7 + (f % 22) // 3, 2, 2, SF["t"])
    if haelt:                                           # halt! ein Arm mit grünem Handschuh
        b.rechteck(x - 8, y - 4, 2, 1, (150, 90, 60))
        b.rechteck(x - 9, y - 6, 2, 4, (60, 190, 110))


def extra(bild, f, leer):
    tag(bild, leer, HIMMEL)
    blaest = BLAEST <= f < ENDET
    if f >= WOLKE:                                      # die Wolke kommt von links und pustet
        wx = wegpunkt(f, ((WOLKE, -12), (BLAEST - 4, 7)))
        if f < BLAEST:
            wx = min(wx, 1)
        else:
            wx = wegpunkt(f, ((BLAEST, 1), (KULLERT + 8, 7)))
        pustewolke(bild, wx, 6, f, pustet=blaest, froh=f >= ALLE)
    if blaest:
        windstriche(bild, f, 14, 63, (1, 5, 9), tempo=2.6)
    froh = f >= ALLE
    lachen = LACHT <= f < BLAEST - 4
    for k, (x0, x1, hut, schal) in enumerate(((A0, A1, (236, 40, 66), (255, 206, 50)), (B0, B1, (40, 170, 90), (255, 120, 60)))):
        t0, t1 = KULLERT + (6 if k == 0 else 0), DA - (0 if k == 0 else 8)     # der Vordere rollt zuerst los
        if f < t0:
            hop = huepft(f, 1, 5, 3 * k) if lachen else 0
            v = (f // 2) % 2 if BLAEST <= f else 0
            runder(bild, x0 + v, 13 - hop, f, hut, schal, art="lacht" if lachen and (f // 5 + k) % 4 else "weit" if f >= BLAEST else "", versatz=k, zeigt=lachen and k == 1)
        elif f < t1:                                    # in Vierteldrehungen über den Schnee
            p = (f - t0) / (t1 - t0)
            x = x0 + (x1 - x0) * p
            w = math.pi / 2 * (round(p * 8) % 4)
            runder(bild, x, 13, f, hut, schal, art="weit", winkel=w)
        else:
            runder(bild, x1, 13 - (huepft(f, 1, 8, 4 * k) if froh else 0), f, hut, schal, art="lacht" if froh else "weit" if f < ENDET else "", versatz=k)
        schneestaub(bild, x1, 13, f - t1, 5, WEISS, 10)
    if lachen:                                          # ha, ha, ha: Lachstriche fliegen zum Eckigen hinüber
        for q in range(3):
            u = (f + 8 * q) % 24
            if u < 14:
                bild.rechteck(35 + u, 2 + 2 * q, 3, 1, (255, 236, 110))
    eckiger(bild, EX, 13 - (huepft(f, 1, 8) if froh else 0), f, art="traurig" if LACHT + 6 <= f < BLAEST else "froh" if froh else "", haelt=KULLERT + 6 <= f < ALLE)
    if froh:
        herzchen(bild, 20, 0 + (f // 10) % 2)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)
