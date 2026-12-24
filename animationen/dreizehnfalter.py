"""Auf dem Türchen steht eine große 13. Die 1 und die 3 hüpfen herunter, da klappt die 3 auch noch einen zweiten Flügel auf, und auf einmal ist es ein Schmetterling mitten im Winter. Er zittert vor Kälte, da legt ihm die Maus ihren Schal um, und er flattert fröhlich neben ihr auf und ab."""
import math

from szene import szene
from _buehne import weich
from _figurinen import bogen, zittern
from _fundstuecke import DREI, malfest
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen, nacht, tuerchen
from _stell import mischen, zu
from _stoeberkiste import EINS

NAME = "dreizehnfalter"
TITEL = "Die Dreizehn bekommt Flügel"
MODELL = "Opus 5.6"

STERNE = ((23, 1), (44, 1), (62, 3))
GELB, SCHAL = (255, 214, 60), (40, 200, 90)
# rechter Flügel, 7 breit und 10 hoch: die Form der Drei, ausgefüllt
FLUEGEL = [".ppppp.", "ppppppp", "ppwwwpp", "ppwwwpp", "pppppp.", "bbbbbb.", "bbooobb", "bbooobb", "bbbbbbb", ".bbbbb."]
FF = {"p": (255, 90, 170), "w": (255, 200, 90), "b": (90, 150, 255), "o": (170, 236, 255)}
MITTE = 33                                              # linke der beiden Spalten des Leibs
AB3, AB1, KLAPPT, OFFEN, BUNT, KALT, KOMMT, GIBT, HAT, FLIEGT, ENDE = 22, 42, 66, 84, 88, 112, 124, 148, 162, 174, 272


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def fluegel(b, x, y, breit, rechts, p, eis=0.0):
    """Ein Flügel, auf breit Spalten zusammengedrückt; p = 0 noch gelb wie die Ziffer, 1 bunt."""
    for r in range(10):
        for k in range(breit):
            s = min(6, int((k + 0.5) * 7 / breit))
            bunt, gelb = FLUEGEL[r][s], DREI[r][s]
            if p <= 0:
                c = GELB if gelb != "." else None
            elif bunt != ".":
                c = mischen(GELB, FF[bunt], round(p * 4) / 4) if gelb != "." or p > 0.4 else None
            else:
                c = None
            if c:
                if eis:                                 # vor Kälte wird er ganz blass
                    c = mischen(c, (190, 214, 250), eis)
                b.setze(x + 2 + k if rechts else x - 1 - k - (p > 0.4), y - 9 + r, c)


def leib(b, x, y, f, p, froh, schal):
    """Aus der 1 wird der Leib mit Kopf und Fühlern."""
    if p < 1:
        malfest(b, x - 3, y, EINS, {"y": GELB})
        return
    b.rechteck(x - 1, y - 6, 3, 7, (130, 70, 150))
    b.rechteck(x - 1, y - 9, 3, 1, (255, 226, 170))
    b.rechteck(x - 2, y - 8, 5, 2, (255, 226, 170))
    if not (zu(f, 50, 10) or froh and (f // 9) % 2):
        b.setze(x - 1, y - 8, (24, 14, 40))
        b.setze(x + 1, y - 8, (24, 14, 40))
    b.setze(x - 2, y - 10, (255, 226, 170))
    b.setze(x + 2, y - 10, (255, 226, 170))
    if schal:                                           # der Ringelschal um den Hals, ein Ende weht
        for k in range(5):
            b.rechteck(x - 2 + k, y - 6, 1, 2, SCHAL if k % 2 == 0 else (255, 255, 255))
        weht = (f // 5) % 2
        for k in range(4):
            b.rechteck(x + 2 + (k > 1) * weht, y - 4 + k, 2, 1, SCHAL if k % 2 == 0 else (255, 255, 255))


def extra(bild, f, leer):
    tuerchen(bild, 1, 20, 1, 13)
    klapp = weich(f, KLAPPT, OFFEN)
    bunt = weich(f, BUNT, BUNT + 14)
    froh = f >= FLIEGT
    # die Maus bringt ihren Schal
    mx = wegpunkt(f, ((KOMMT, 69), (GIBT - 6, 50), (HAT + 6, 50), (FLIEGT + 8, 54)))
    maus(bild, mx, 13 - (huepft(f, 2, 9) if froh else 0), f, links=True, schal=SCHAL if f < GIBT else None, zu_=froh and (f // 10) % 2 == 1)
    # die 3 hüpft zur 1
    if f < AB3:
        malfest(bild, 11 + (zittern(f) if f >= AB3 - 10 else 0), 12, DREI, {"y": GELB})
    elif f < AB1 + 18:
        x, y = bogen((f - AB3) / 18, 11, 12, MITTE + 2, 13, 1.5)
        malfest(bild, x, max(9, y), DREI, {"y": GELB})
    if f < AB1:
        malfest(bild, 4 + (zittern(f) if f >= AB1 - 10 else 0), 12, EINS, {"y": GELB})
    elif f < AB1 + 18:
        x, y = bogen((f - AB1) / 18, 4, 12, MITTE - 3, 13, 1.5)
        malfest(bild, x, max(9, y), EINS, {"y": GELB})
    else:
        kalt = KALT <= f < HAT + 4
        x = MITTE + (zittern(f) if kalt or KLAPPT - 10 <= f < KLAPPT else 0)
        y = 13
        flap = 0.0
        if froh:                                        # er flattert in Bögen auf und ab
            u = f - FLIEGT
            y = 13 - round(3 * weich(f, FLIEGT, FLIEGT + 12) * (0.6 + 0.4 * math.sin(u / 7)))
            x = MITTE + round(3 * math.sin(u / 13))
            flap = 0.5 - 0.5 * math.cos(u * 0.7)
        elif BUNT + 14 <= f < KALT:                     # er probiert die Flügel aus
            flap = 0.5 - 0.5 * math.cos((f - BUNT) * 0.45)
        elif kalt:
            flap = 0.6
        eis = round(3 * (weich(f, KALT, KALT + 12) - weich(f, HAT, HAT + 12))) / 3 * 0.6
        if f >= AB1 + 18:
            breit = round(7 - 3 * flap)
            if klapp > 0:
                n = max(1, round(breit * klapp))
                fluegel(bild, x, y, n, False, bunt, eis)
            fluegel(bild, x, y, breit, True, bunt, eis)
        leib(bild, x, y, f, 1 if f >= BUNT + 6 else 0, froh, f >= HAT)
        if kalt and f < HAT:
            for s in (-1, 1):                           # Zitterstriche links und rechts
                for k in range(3):
                    if (f // 3 + k) % 2:
                        bild.rechteck(x + (8 + k % 2 if s > 0 else -9 - k % 2), 4 + 3 * k, 1, 2, (170, 224, 255))
    if GIBT <= f < HAT:                                 # der Schal fliegt hinüber
        x, y = bogen((f - GIBT) / (HAT - GIBT), 48, 10, MITTE + 1, 7, 2)
        for k in range(8):                              # er flattert wie eine Schlange durch die Luft
            bild.rechteck(round(x) - 4 + k, round(y + 1.2 * math.sin(k * 0.9 + f * 0.5)), 1, 2, SCHAL if k % 2 == 0 else (255, 255, 255))
    if froh and f >= FLIEGT + 14:
        herzchen(bild, 54, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
