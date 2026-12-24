"""Draußen ist alles voller Wolken, und Maus und kleiner Bär sind traurig, weil kein Stern zu sehen ist. Da sticht der Kater lauter Löcher in einen großen Karton und lässt die beiden hinein, und drinnen ist es dunkel, und über ihnen funkelt ein ganzer Sternenhimmel."""
from szene import szene
from _buehne import scheibe, weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _requisiten import katerkopf
from _sammelsurium import baerchen, iris
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _truhe import kater
from basis import Bild

NAME = "sternenkiste"
TITEL = "Der Himmel im Karton"
MODELL = "Opus 5.6"

HIMMEL, WOLKE, WOLKE_D = (34, 42, 92), (110, 120, 160), (80, 90, 134)
PAPPE, KANTE, LOCH = (214, 150, 90), (160, 100, 60), (60, 34, 50)
NACHT = (10, 14, 62)
KX = 36                                                 # Mitte des Kartons
LOECHER = ((5, -9), (1, -7), (-5, -8), (6, -5), (-2, -4), (3, -2), (-7, -3))
STERNE = ((7, 5, 1), (14, 2, 0), (17, 9, 0), (20, 4, 1), (39, 2, 0), (39, 8, 1), (59, 11, 0), (8, 11, 0), (43, 11, 0), (59, 3, 0), (51, 4, 1))
GX = 51                                                 # hier schaut später der Kater herein
STICHT, TAKT, KLAPPE, GEHT, HINEIN, DRIN, GUCKT, ENDE = 32, 9, 98, 106, 136, 152, 184, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def karton(b, x, y, n, klappe=False):
    """Großer Karton, 19 breit und 12 hoch; n = so viele Löcher hat er schon, klappe = links geht es hinein."""
    x, y = round(x), round(y)
    b.rechteck(x - 9, y - 11, 19, 12, PAPPE)
    b.rechteck(x - 9, y - 11, 19, 1, (240, 184, 120))
    b.rechteck(x - 9, y - 11, 1, 12, KANTE)
    b.rechteck(x + 9, y - 11, 1, 12, KANTE)
    b.rechteck(x - 9, y, 19, 1, KANTE)
    b.rechteck(x - 1, y - 11, 2, 12, (240, 200, 150))   # Klebeband
    for dx, dy in LOECHER[:n]:
        b.rechteck(x + dx, y + dy, 2, 2, LOCH)
    if klappe:                                          # die Seite ist hochgeklappt
        b.rechteck(x - 9, y - 9, 1, 10, LOCH)
        b.rechteck(x - 14, y - 11, 6, 1, PAPPE)
        b.rechteck(x - 14, y - 10, 6, 1, KANTE)


def drinnen(f):
    """Im Karton: dunkle Wände aus Pappe, darüber die Löcher als Sterne."""
    b = Bild(NACHT)
    b.rechteck(0, 14, 64, 1, (120, 136, 200))
    b.rechteck(0, 15, 64, 1, (80, 94, 160))
    for x in (0, 62):
        b.rechteck(x, 0, 2, 14, (104, 62, 52))
    b.rechteck(0, 0, 64, 1, (104, 62, 52))
    for k, (x, y, gross) in enumerate(STERNE):
        an = (f // 6 + 3 * k) % 9 > 0
        c = (255, 236, 150) if an else (150, 130, 110)
        b.setze(x, y, (255, 255, 230) if an else c)
        if gross:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                b.setze(x + dx, y + dy, c)
    # eine Klappe geht auf, und der Kater schaut herein
    q = weich(f, GUCKT, GUCKT + 10)
    if q > 0.1:
        h = round(5 * q)
        b.rechteck(GX - 6, 6 - h, 13, 2 * h + 1, (150, 96, 66))
        b.rechteck(GX - 5, 7 - h, 11, 2 * h - 1, (90, 130, 220))
        if q > 0.9:
            katerkopf(b, GX + 0.5, 10, blick=-1, zu_=f % 46 < 5, zunge=False)
    froh = f >= DRIN + 8
    baerchen(b, 24, 13 - (huepft(f, 1, 9) if froh else 0), f, froh=froh and (f // 30) % 2 == 0)
    maus(b, 33, 13 - (huepft(f + 5, 2, 10) if froh else 0), f, links=f < GUCKT + 6)
    if f >= DRIN + 16:
        herzchen(b, 29, 1 + (f // 10) % 2)
    return b


def extra(bild, f, leer):
    if f < DRIN:
        # dicke Wolken ziehen langsam über den ganzen Himmel
        s = f * 0.06
        for x, y in ((6, 2), (16, 3), (25, 2), (48, 3), (58, 2)) if f < 28 else ():      # ein paar Sterne, dann ziehen Wolken davor
            bild.setze(x, y, (255, 244, 190))
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(x + dx, y + dy, (200, 190, 150))
        zieht = round(8 * (1 - weich(f, 8, 28)))
        for k, r in enumerate((3, 2.4, 3.3, 2.6, 3, 2.4, 3.3, 2.6, 3)):
            x = -4 + 9 * k - s
            scheibe(bild, x, 1 - zieht, r + 0.3, WOLKE)
            scheibe(bild, x + 4, 2 - zieht, 2.3, WOLKE_D)
        # erst sitzen die beiden traurig da, dann gehen sie unter der Klappe hindurch hinein
        q = max(0, f - GEHT)
        geht = q > 0
        bx, mx = min(KX, 8 + q * 0.62), min(KX, 17 + q * 0.62)
        baerchen(bild, bx, 13, f, zu_=(f // 20) % 3 == 0 and f < STICHT, geht=geht)
        maus(bild, mx, 13, f, links=f < STICHT and (f // 16) % 2 == 0)
        n = 0 if f < STICHT else min(7, (f - STICHT) // TAKT + 1)
        karton(bild, KX, 13, n, f >= KLAPPE)
        kx = 82 - 29 * weich(f, 4, STICHT - 4)
        kater(bild, kx, 13, f, links=True, geht=4 < f < STICHT - 4)
        if STICHT <= f < STICHT + 7 * TAKT:             # ein Pfotenstoß, und jedes Mal blitzt ein Loch auf
            u = (f - STICHT) % TAKT
            dx, dy = LOECHER[min(6, (f - STICHT) // TAKT)]
            if u < 6:                                   # die Pfote haut auf den Karton
                bild.rechteck(KX + 10, 10 - (u > 3), 4, 2, (255, 140, 40))
                bild.rechteck(KX + 9, 10 - (u > 3), 2, 2, (255, 245, 230))
            if u < 5:
                x, y = KX + dx, 13 + dy
                bild.rechteck(x - 1, y, 4, 2, (255, 246, 200))
                bild.rechteck(x, y - 1, 2, 4, (255, 246, 200))
    if f >= HINEIN:
        r = 60 * weich(f, HINEIN, DRIN)
        iris(bild, drinnen(f), KX, 8, r)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
