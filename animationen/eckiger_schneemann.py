"""Zwei runde Schneemänner lachen über den dritten, denn der ist ganz eckig. Da kippt auf einmal der Boden, und die runden kullern davon, nur der eckige bleibt fest stehen. Er hält die beiden auf, und als der Boden wieder gerade ist, lachen sie alle drei zusammen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import zittern
from _form import mal
from _krimskrams import dreh
from _raffen import gerafft
from _schwenk import flaeche
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _stell import zu

NAME = "eckiger_schneemann"
TITEL = "Rund rollt, Eckig steht"
MODELL = "Opus 5.6"

HIMMEL = (16, 40, 120)
RUND = ["...hhh...", "..hhhhh..", "..wwwww..", "..wkwkw..", "..wwoww..", "..wmmmw..", ".wwwwwww.", "wwwwwwwww", "wwwwkwwww", ".wwwwwww."]
ECKIG = ["..hhhhh..", ".hhhhhhh.", ".wwwwwww.", ".wkwwwkw.", ".wwwowww.", ".wwmmmww.", "wwwwwwwww", "wwwwkwwww", "wwwwwwwww", "wwwwkwwww", "wwwwwwwww"]
FARBEN = {"w": (255, 255, 255), "k": (24, 18, 50), "o": (255, 130, 30), "m": (200, 60, 90)}
STERNE = ((5, 1), (30, 0), (47, 2), (62, 1))
HUETE = ((235, 45, 65), (60, 190, 100), (150, 90, 230))
LACHEN, KIPPT, ROLLT, HAELT, ZURUECK, GERADE, FROH, ENDE = 20, 74, 92, 134, 172, 192, 200, 256
X1, X2, X3 = 7, 21, 56


def hinten(bild, f, leer):
    flaeche(leer, HIMMEL)
    flaeche(bild, HIMMEL)
    for x, y in STERNE:
        bild.setze(x, y, (190, 200, 250))


def neigung(f):
    """So viele Zeilen liegt der rechte Rand tiefer als die Mitte."""
    return 2.4 * (weich(f, KIPPT, ROLLT) - weich(f, ZURUECK, GERADE))


def grund(x, q):
    return 13 + round(q * (x - 32) / 32)


def mann(b, muster, x, y, f, hut, mund="zu", winkel=0.0, versatz=0, zu_=False):
    """Schneemann, 9 breit und 10 oder 11 hoch; mund: zu, lacht, traurig; winkel dreht ihn beim Kullern."""
    z = list(muster)
    auge = 3
    if zu_ or zu(f, 50, 9 + versatz):
        z[auge] = z[auge].replace("k", "w")
    m = 5
    if mund == "lacht" and (f // 5) % 2:                # der Mund geht beim Lachen auf und zu
        z[m] = z[m].replace("m", "k")
    if mund == "traurig":
        z[m] = ".wwwmwww."
        z[m] = z[m].replace("wwwmwww", "wwmwmww")
    fb = {**FARBEN, "h": hut}
    if winkel:
        dreh(b, x, y - 4.5, z, fb, round(winkel / math.pi * 2) * math.pi / 2)      # in Vierteldrehungen bleibt das Gesicht lesbar
    else:
        mal(b, x + 0.5, y, z, fb)


def extra(bild, f, leer):
    q = neigung(f)
    for x in range(64):
        y = grund(x, q) + 1
        bild.rechteck(x, y, 1, 1, SCHNEE)
        bild.rechteck(x, y + 1, 1, 15, SCHATTEN)
    lachen = LACHEN <= f < KIPPT - 6 or f >= FROH
    # der eckige steht fest
    e_hop = round(abs(math.sin(f * math.pi / 9)) * 1.4) if f >= FROH else 0
    traurig = LACHEN + 12 <= f < KIPPT
    drueckt = zittern(f) if HAELT - 14 <= f < HAELT + 6 else 0
    mann(bild, ECKIG, X3 + drueckt, grund(X3, q) - e_hop, f, HUETE[2], "traurig" if traurig else "lacht" if f >= FROH else "zu", zu_=f >= FROH and (f // 9) % 2 == 0)
    if traurig and f > LACHEN + 20:
        bild.setze(X3 - 3, 7 + (f // 4) % 4, (100, 180, 255))
    # die runden kullern, zuerst der rechte
    for n, (x0, x1, t0, t1) in enumerate(((X2, 45, ROLLT - 6, HAELT - 16), (X1, 34, ROLLT + 2, HAELT))):
        p = min(1, max(0, (f - t0) / (t1 - t0)))
        p = p * p if p < 1 else 1
        x = x0 + (x1 - x0) * p
        if f >= GERADE:                                 # wieder ein Stück auseinander
            x = x1 - (5 if n == 0 else 10) * weich(f, GERADE - 6, FROH)
        rutscht = -1 if KIPPT + 4 <= f < t0 and (f // 2) % 2 else 0
        hop = round(abs(math.sin((f + 4 * n) * math.pi / 9)) * 1.4) if lachen else 0
        mann(bild, RUND, x + rutscht, grund(round(x), q) - hop, f, HUETE[n], "lacht" if lachen else "zu", 2 * math.pi * p if 0 < p < 1 else 0.0, 14 * n, zu_=lachen and (f // 9 + n) % 2 == 0)
    if KIPPT + 2 <= f < ROLLT - 6:
        ausruf(bild, 14, 0)
    if f >= FROH + 6:
        herzchen(bild, 32, 0 + (f // 10) % 2)
        herzchen(bild, 48, 0 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
