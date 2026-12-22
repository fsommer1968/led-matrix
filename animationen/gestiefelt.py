"""Der Kater singt nachts auf dem Dach so schaurig, dass ein Fenster aufgeht und ein Stiefel geflogen kommt, er singt weiter, und aus dem anderen Fenster fliegt der zweite, dann noch ein Hut mit Feder. Da zieht er alles an, verbeugt sich als gestiefelter Kater und tanzt unter dem Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft
from _figurinen import bogen
from _form import mal
from _manege import herzen, note
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _strahlen import strahlen
from _truhe import katersitzt
from _werkbank import gedreht

NAME = "gestiefelt"
TITEL = "Ein Ständchen und zwei Stiefel"
MODELL = "Opus 5.6"

NACHT, DACH, DACH_H, WAND, WAND_D = (20, 28, 98), (170, 60, 70), (236, 242, 255), (112, 78, 134), (84, 56, 108)
LICHT, DUNKEL = (255, 224, 120), (40, 34, 80)
STIEFEL = ["rrr..", "rrr..", "rrrr.", "rrrrr"]
HUT = ["......ww..", "..bbbww...", "bbbbbbbb.."]
F = {**KATERF, "r": (240, 40, 60), "b": (70, 130, 255), "y": (255, 215, 70)}
STEHT = [".oowoo..", "oowwwoo.", ".yyyyy..", ".rr.rr..", ".rr.rr..", ".rrrrrr."]
CX = 17
FENSTER = ((41, 3), (53, 3))
SINGT, W1, S2, W2, S3, W3, ZIEHT, PUFF, ENDE = 12, 42, 62, 84, 100, 118, 140, 152, 254
LAND1, LAND2, LAND3 = W1 + 14, W2 + 14, W3 + 14


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(36, 1, 28, 15, WAND)                 # das Haus gegenüber
        b.rechteck(34, 0, 30, 1, DACH_H)
        b.rechteck(0, 14, 33, 1, DACH_H)                # das verschneite Dach
        b.rechteck(0, 15, 33, 1, DACH)
        for x, y in FENSTER:
            b.rechteck(x - 1, y - 1, 9, 9, WAND_D)
            b.rechteck(x, y, 7, 7, DUNKEL)
        b.setze(4, 2, (200, 206, 250))
        b.setze(30, 3, (200, 206, 250))
    for n in range(8):
        strahlen(bild, f, PUFF + 8 + 11 * n, (4, 29, 5, 28, 4, 30, 5, 28)[n], (4, 4, 6, 7, 5, 5, 4, 6)[n],
                 ((255, 250, 210), ((255, 215, 70), (255, 100, 150), (110, 200, 255), (130, 240, 140))[n % 4]), 4, NACHT, 28)


def fenster(b, k, f, t):
    """Licht an, ein grimmiger Kopf mit Schlafmütze; nachher schaut er vergnügt zu."""
    x, y = FENSTER[k]
    if f >= t - 12:
        b.rechteck(x, y, 7, 7, LICHT)
        froh = f > PUFF + 10
        c = (120, 220, 255) if k == 0 else (255, 150, 200)
        h = 1 if froh and (f // 7 + k) % 2 else 0
        mal(b, x + 3.5, y + 6, ["..mm.", ".mmmm", "hkhkh", "hhhhh" if not froh else "hrrrh", ".ggg."], {"m": c, "h": (246, 204, 170), "k": (24, 16, 44), "r": (210, 60, 80), "g": (150, 160, 230)})
        if h:
            b.rechteck(x, y + 3, 1, 1, (246, 204, 170))
            b.rechteck(x + 6, y + 3, 1, 1, (246, 204, 170))


def extra(bild, f, leer):
    fenster(bild, 0, f, W1)
    fenster(bild, 1, f, W2)
    # der Kater
    if f < PUFF:
        singt = SINGT <= f < W1 + 6 or S2 <= f < W2 + 6 or S3 <= f < W3 + 6
        nick = 0
        katersitzt(bild, CX, 13 if not singt else 13 - (f // 6) % 2, f, augen="zu" if singt else "weit" if any(t <= f < t + 12 for t in (LAND1, LAND2, LAND3)) else "auf", maul="auf" if singt else "zu", nickt=nick)
        if singt:                                       # schaurige Töne
            for k in range(2):
                u = (f + 11 * k) % 22
                if f - u >= SINGT - 4:
                    note(bild, CX + 6 + u // 2, 4 + 2 * math.sin(u * 0.9), (190, 240, 90) if k else (240, 110, 220))
        # Stiefel und Hut liegen schon da
        for t, x in ((LAND1, 26), (LAND2, 31)):
            if f >= t:
                mal(bild, x, 13, STIEFEL, F)
                if f < t + 10:
                    ausruf(bild, x, 2)
        # sie kommen geflogen
        for k, (t0, t1, ziel) in enumerate(((W1, LAND1, 26), (W2, LAND2, 31), (W3, LAND3, CX))):
            if t0 <= f < t1:
                p = (f - t0) / (t1 - t0)
                sx = FENSTER[k % 2][0] + 1
                x, y = bogen(p, sx, 6, ziel, 12 if k < 2 else 4, 3)
                if k < 2:
                    gedreht(bild, x, max(2, y), STIEFEL, F, 6.28 * p)
                else:
                    mal(bild, x, max(4, y), HUT, F)
        if LAND3 <= f:                                  # der Hut sitzt schon
            mal(bild, CX + 1, 4, HUT, F)
    if f >= PUFF:
        u = f - PUFF - 14
        beugt = 0 <= u < 18
        tanzt = u >= 18
        x = CX + (round(3 * math.sin(u * 0.14)) if tanzt else 0)
        h = huepft(u, 1, 8) if tanzt else 0
        z = list(STEHT)
        if tanzt and (f // 7) % 2:
            z[0], z[1] = "ooowooo.", "..www..."
            z[3], z[4], z[5] = ".rr..rr.", "rr...rr.", "rrr..rrr"
        y = 13 - h
        mal(bild, x + 1, y, z, F)
        kopf = list(KATER)
        if beugt or tanzt and (f // 9) % 2:
            kopf[3] = "ooooooo"
        dy = 2 if beugt else 0
        dx = 2 if beugt else 0
        mal(bild, x + 0.5 + dx, y - 6 + dy, kopf[2:], F)
        mal(bild, x + 1.5 + dx, y - 10 + dy, HUT, F)
    if ZIEHT <= f < PUFF + 6:                           # ein Wirbel: er zieht alles an
        for k in range(10):
            w = k * 0.63 + f * 0.5
            bild.setze(CX + 9 * math.cos(w), 7 + 5 * math.sin(w), (255, 245, 170) if k % 2 else (200, 210, 255))
    if f > PUFF + 40:
        herzen(bild, f, PUFF + 40, ((29, 11),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
