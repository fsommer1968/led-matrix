"""Eine große 3, eine kleinere 2 und eine kleine 1 stehen da wie eine Treppe, und die Maus hüpft hinunter, und jede Zahl leuchtet auf. Unten wartet die 0, die legt sich flach hin und ist ein Trampolin, und die Maus saust hoch hinauf zum Mond und wieder herunter und wieder hinauf, und links und rechts von ihr platzt das Feuerwerk."""
import math

from szene import szene
from _buehne import weich
from _figurinen import bogen, zittern
from _gestalten import maus
from _raffen import gerafft
from _raritaeten import ring
from _sammelsurium import mond
from _schwenk import Blick, flaeche
from _setzkasten import NACHT, SCHATTEN, SCHNEE, feuerblume, herzchen

NAME = "null_trampolin"
TITEL = "Drei, zwei, eins, hopp!"
MODELL = "Opus 5.6"

MATT = (92, 98, 190)
ZIFFERN = ((["yyyyyyy", "yyyyyyy", ".....yy", "..yyyyy", "..yyyyy", ".....yy", ".....yy", "yyyyyyy", "yyyyyyy"], 2, (255, 70, 90)),
           (["yyyyyy", "yyyyyy", "....yy", "yyyyyy", "yy....", "yyyyyy", "yyyyyy"], 13, (255, 206, 50)),
           (["..yy.", ".yyy.", "..yy.", "..yy.", "yyyyyy"], 22, (80, 230, 120)))
NULLF = (90, 210, 255)
NX = 42                                                 # die 0
AUF = ((18, 5, 4), (36, 16, 6), (54, 25, 8))            # (Bild der Landung, Spalte, Zeile der Füße) auf den Ziffern
KIPPT, FLACH, SPRUNG, UNTEN1, UNTEN2, UNTEN3, ENDE = 62, 78, 84, 100, 130, 194, 262
MOND_Y = -24
STERNE = ((4, 2), (24, -4), (58, -6), (12, -14), (36, -12), (5, -27), (33, -31), (61, -18), (22, -22))
FEUER = ((148, 14, -18, (255, 90, 160)), (160, 28, -25, (255, 214, 60)), (168, 8, -26, (110, 240, 130)), (202, 16, -4, (255, 160, 50)), (210, 58, -3, (110, 210, 255)), (222, 28, 1, (255, 100, 200)), (232, 56, 4, (255, 214, 60)))


def hoehe(f):
    """Zeile der Füße der Maus über dem Trampolin."""
    for a, e, h in ((UNTEN1, UNTEN2, 9), (UNTEN2, UNTEN3, 33), (UNTEN3, UNTEN3 + 40, 14), (UNTEN3 + 40, UNTEN3 + 58, 3), (UNTEN3 + 58, UNTEN3 + 76, 3)):
        if a <= f < e:
            p = (f - a) / (e - a)
            return 10 - 4 * h * p * (1 - p)
    return 10


def kamera(f):
    if f < UNTEN1:
        return 0
    return max(0, round(6 - hoehe(f)))


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    flaeche(bild, NACHT)
    for b, dy in ((leer, 0), (bild, kamera(f))):
        q = Blick(b, 0, -dy)
        q.rechteck(0, 14, 64, 1, SCHNEE)
        q.rechteck(0, 15, 64, 20, SCHATTEN)


def extra(bild, f, leer):
    b = Blick(bild, 0, -kamera(f))
    for x, y in STERNE:
        b.setze(x, y, (190, 200, 250))
    for t, x, y, c in FEUER:
        feuerblume(b, f - t, x, y, c, 5, 34)
    oben = abs(f - (UNTEN2 + UNTEN3) / 2) < 14
    mond(b, 54, MOND_Y + 2, 5, f, blick=-1, mund="o" if UNTEN2 + 14 <= f < UNTEN2 + 24 else "froh", zu_=oben)
    # die Ziffern als Treppe
    for (z, x0, c), (t, _, _) in zip(ZIFFERN, AUF):
        an = f >= t
        farbe = (255, 255, 255) if t <= f < t + 4 else c if an else MATT
        b.figur(x0, 13 - len(z) + 1, z, {"y": farbe})
    # die 0 steht, wackelt und legt sich hin
    druck = 0
    for t in (UNTEN1, UNTEN2, UNTEN3, UNTEN3 + 40, UNTEN3 + 58):
        if t - 1 <= f < t + 4:
            druck = 1
    if f < FLACH:
        p = weich(f, KIPPT, FLACH)
        x = NX + (zittern(f) if KIPPT - 12 <= f < KIPPT else 0)
        ring(b, x, 8.5 + 3 * p, 3 + 6 * p, 5 - 3 * p, NULLF, 2 - 0.6 * p)
    else:
        b.rechteck(NX - 8, 12, 1, 2, (150, 170, 230))   # Beine
        b.rechteck(NX + 8, 12, 1, 2, (150, 170, 230))
        ring(b, NX, 11, 9, 1.6, NULLF, 1.4)
        b.rechteck(NX - 6, 11 + druck, 13, 1, (40, 70, 170))
    # die Maus hüpft die Treppe hinunter und auf das Trampolin
    if f < AUF[0][0]:
        x, y = 5, 4 - round(1.5 * abs(math.sin(f * math.pi / 9)))
    elif f < SPRUNG:
        x, y = AUF[0][1], AUF[0][2]
        for (t0, x0, y0), (t1, x1, y1) in zip(AUF, AUF[1:]):
            if f >= t1 - 10:
                x, y = bogen((f - t1 + 10) / 10, x0, y0, x1, y1, 0.8)
    elif f < UNTEN1:
        x, y = bogen((f - SPRUNG) / (UNTEN1 - SPRUNG), AUF[2][1], AUF[2][2], NX, 10, 1.4)
    else:
        x, y = NX, hoehe(f) + druck
    maus(b, x, max(4, y) if f < UNTEN1 else y, f, schal=(255, 90, 150), zu_=oben)
    if UNTEN2 + 26 <= f < UNTEN3 - 18:
        herzchen(b, 48, MOND_Y - 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
