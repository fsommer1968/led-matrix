"""Die Maus sucht mit dem Fernglas den Himmel ab, und durch die zwei runden Gläser sieht sie den Mond und einen großen Stern. Da ist auf einmal alles orange, und mittendrin geht ein riesiges grünes Auge auf und blinzelt. Erschrocken nimmt sie das Fernglas herunter, und direkt vor ihr sitzt der Kater und lacht."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import oval
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _naehkaestchen import Welt
from _raffen import gerafft
from _sammelsurium import mond
from _schatulle import grosskater
from _setzkasten import NACHT, SCHATTEN, SCHNEE, grosser_stern, herzchen, nacht

NAME = "schreck_im_fernglas"
TITEL = "Ein Auge im Fernglas"
MODELL = "Opus 5.6"

STERNE = ((8, 2), (28, 1), (61, 5))
RAND = (6, 6, 20)                                       # schwarz um die beiden Gläser
G1, G2, R = 23, 40, 9.8                             # Mitten und Halbmesser der Gläser
FELL, STREIF = (255, 140, 40), (206, 92, 24)
SCHAUT, BLICK, MOND, STERN, KATER, AUGE, RUNTER, SCHRECK, FROH, ENDE = 16, 36, 46, 88, 124, 142, 184, 196, 222, 284


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def landschaft(b, f):
    """Der Himmel, über den das Fernglas wandert: Mond bei 32, Stern bei 92, dahinter lauter Fell."""
    for x, y in ((8, 3), (14, 11), (50, 3), (58, 12), (66, 5), (74, 11), (80, 2), (108, 4), (112, 12)):
        b.setze(x, y, (200, 210, 255))
    mond(b, 32, 8, 6, f, blick=0)
    grosser_stern(b, 92, 8, (255, 214, 60) if (f // 8) % 2 else (255, 240, 150))
    b.rechteck(122, 0, 100, 16, FELL)
    for y in range(16):                                 # der Fellrand ist zackig
        b.rechteck(119 + (y % 4 if y % 4 < 3 else 1), y, 4, 1, FELL)
    for x0 in (128, 172, 178):                          # Streifen
        b.rechteck(x0, 0, 2, 6, STREIF)
        b.rechteck(x0 + 1, 11, 2, 5, STREIF)
    # das Auge: erst nur ein Strich, dann riesengroß
    auf = weich(f, AUGE, AUGE + 8)
    if AUGE + 18 <= f < AUGE + 24:
        auf = 0
    cx = 154
    if auf < 0.15:
        b.rechteck(cx - 9, 8, 19, 1, (120, 50, 20))
    else:
        oval(b, cx, 8, 10, 6.4 * auf, (120, 50, 20))
        oval(b, cx, 8, 9, 5.6 * auf, (150, 250, 120))
        oval(b, cx, 8, 1.7, 5.2 * auf, (16, 12, 30))
        b.rechteck(cx + 2, 5, 2, 2, (255, 255, 255))


def extra(bild, f, leer):
    if BLICK <= f < RUNTER:                             # durch das Fernglas gesehen
        welt = Welt(0, 0, 200, 16, NACHT)
        landschaft(welt, f)
        mx = wegpunkt(f, ((MOND, 24), (MOND + 12, 32), (STERN - 14, 32), (STERN, 92), (KATER - 14, 92), (KATER, 154)))
        zit = (f // 2) % 2 if AUGE + 6 <= f < AUGE + 18 else 0
        for y in range(16):
            for x in range(64):
                d = min(math.hypot(x - G1, y - 7.5), math.hypot(x - G2, y - 7.5))
                if d <= R:
                    bild.px[y][x] = welt.hole(math.floor(x - 31.5 + mx + zit + 0.5), y) or NACHT
                else:
                    bild.px[y][x] = (70, 80, 150) if d <= R + 1.3 else RAND
        return
    # draußen: die Maus steht im Schnee und hebt das Fernglas
    mausx = 14
    schreck = SCHRECK <= f < SCHRECK + 16
    froh = f >= FROH
    if f >= RUNTER:                                     # der große Kater direkt vor ihr
        grosskater(bild, 42, 8, "froh" if froh and (f // 14) % 3 != 1 else "auf", "lacht" if f >= FROH - 8 else "zu", blick=-1)
        bild.rechteck(0, 14, 64, 1, SCHNEE)
        bild.rechteck(0, 15, 64, 1, SCHATTEN)
    hop = huepft(f, 4, 8) if schreck else huepft(f, 2, 9) if froh else 0
    maus(bild, mausx, 13 - hop, f, schal=(255, 90, 160))
    oben = SCHAUT <= f < SCHRECK - 6
    x, y = (mausx + 1, 10) if oben else (mausx + 4, 13)
    if f >= SCHRECK - 6:
        x, y = mausx - 8, 13                            # es liegt im Schnee
    if oben:                                            # vor den Augen
        bild.rechteck(x, y, 5, 2, (90, 130, 255))
        bild.rechteck(x + 5, y - 1, 2, 4, (170, 200, 255))
    else:
        bild.rechteck(x, y - 1, 5, 2, (90, 130, 255))
        bild.rechteck(x + 5, y - 2, 1, 3, (170, 200, 255))
    if schreck:
        ausruf(bild, mausx + 6, 0)
    if froh:
        herzchen(bild, 14, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
