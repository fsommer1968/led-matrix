"""Ein rotes, ein grünes und ein blaues Licht tanzen durch die dunkle Nacht, und jedes will das schönste sein. Wo sich zwei berühren, leuchtet es gelb oder rosa oder türkis, und sie staunen. Da rücken sie alle drei ganz eng zusammen, und auf einmal sind sie weiß und rund und der Mond, und er lacht, und ringsum platzt das Feuerwerk."""
import math

from szene import szene
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import mond
from _schwenk import flaeche
from _setzkasten import feuerblume
from _stell import zu

NAME = "farblichter"
TITEL = "Rot, Grün und Blau"
MODELL = "Opus 5.6"

NACHT, DUNKEL = (6, 10, 40), (10, 10, 30)
STERNE = ((2, 1), (21, 0), (43, 1), (62, 2))
FARBEN = ((255, 0, 0), (0, 255, 0), (0, 0, 255))
R = 5.3
# Wege der drei Lichter: erst tanzt jedes für sich, dann treffen sich je zwei, dann alle drei
WEGX = (((0, 10), (66, 10), (86, 20), (122, 20), (142, 28), (166, 28), (188, 32)),
        ((0, 32), (66, 32), (86, 27), (122, 38), (142, 32), (166, 32), (188, 32)),
        ((0, 54), (102, 54), (122, 45), (142, 36), (166, 36), (188, 32)))
STAUNT1, STAUNT2, ENG, WEISS, LACHT, ENDE = 86, 122, 166, 188, 196, 268


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    flaeche(bild, NACHT)
    for b in (bild, leer):
        for x, y in STERNE:
            b.setze(x, y, (170, 180, 240))
        b.rechteck(0, 15, 64, 1, (206, 218, 250))      # verschneiter Boden


def ort(n, f):
    """Mitte des n-ten Lichts; solange es allein ist, tanzt es auf und ab."""
    allein = f < (66, 66, 102)[n]
    x = wegpunkt(f, WEGX[n])
    hub = 1.8 if allein else 0.6 if f < ENG else 0
    y = 7 + hub * math.sin(f / 7 + 2.1 * n)
    if f < 60:
        x += 2.2 * math.sin(f / 9 + 1.7 * n) * min(1, (60 - f) / 10)
    if 142 <= f < 188:                                  # Grün rückt nach oben, damit man alle Mischfarben sieht
        y += (-2.4 if n == 1 else 1.9) * min(1, (f - 142) / 10) * min(1, (188 - f) / 18)
    return round(x), round(y)


def extra(bild, f, leer):
    if f < WEISS:
        orte = [ort(n, f) for n in range(3)]
        for y in range(16):
            for x in range(64):
                c = [0, 0, 0]
                an = 0
                for (cx, cy), farbe in zip(orte, FARBEN):
                    if math.hypot(x - cx, y - cy) <= R:
                        an += 1
                        c = [min(255, a + b) for a, b in zip(c, farbe)]
                if an:
                    # Blau allein ist auf den Leuchtpunkten dunkel, darum ein wenig heller
                    if c == [0, 0, 255]:
                        c = [40, 70, 255]
                    bild.setze(x, y, tuple(c))
        for n, (cx, cy) in enumerate(orte):
            if f >= 134 or n == 1 and f >= 122:         # wo sich alle überlagern, sieht man nur noch Farben
                continue
            # die Augen: erst eitel nach vorn, dann staunend zum Nachbarn
            staunt = f >= (STAUNT1, STAUNT1, STAUNT2)[n]
            hin = 0
            if staunt:
                hin = -2 if n == 0 else 2 if n == 2 else 0
            ax, ay = round(cx) + hin, round(cy) - 1
            for s in (-1, 1):
                if zu(f, 50, 9 + 12 * n) or f < 60 and (f // 14 + n) % 3 == 0:
                    bild.rechteck(ax + 2 * s - (s > 0), ay + 1, 2, 1, DUNKEL)
                else:
                    bild.rechteck(ax + 2 * s, ay, 1, 2, DUNKEL)
            if staunt:
                bild.rechteck(ax, ay + 3, 1, 2, DUNKEL)
            else:
                bild.rechteck(ax - 1, ay + 4, 3, 1, DUNKEL)       # jedes lächelt
                bild.setze(ax - 2, ay + 3, DUNKEL)
                bild.setze(ax + 2, ay + 3, DUNKEL)
    else:
        r = 6.3 if f >= WEISS + 6 else 5.6 + 0.7 * (f - WEISS) / 6
        lacht = f >= LACHT
        blitz = f < WEISS + 5
        mond(bild, 32, 7 - (1 if lacht and (f // 8) % 2 and f < 250 else 0), r, f, mund="auf" if lacht and (f // 8) % 2 else "froh", zu_=lacht and (f // 16) % 2 == 1,
             farbe=(255, 255, 255) if blitz else (255, 252, 232), dunkel=(255, 255, 255) if blitz else (222, 218, 200))
        # und rundherum platzt rotes, grünes und blaues Feuerwerk
        for k, (t, x, c) in enumerate(((10, 10, (255, 60, 60)), (20, 53, (60, 255, 80)), (32, 19, (90, 130, 255)), (42, 45, (255, 90, 230)), (50, 7, (255, 230, 60)), (56, 57, (60, 240, 255)))):
            feuerblume(bild, f - WEISS - t, x, 5 + (k % 2) * 2, c, 4, 28)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
