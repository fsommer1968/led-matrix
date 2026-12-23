"""Die Maus will das erste Geschenk aufmachen, da schlägt die Schleife mit den Flügeln und flattert davon wie ein Schmetterling, und die zweite gleich hinterher, und beide setzen sich auf den kahlen Christbaum. Die dritte hält sie mit beiden Pfoten fest, da hebt sie mit ihr ab, trägt sie quer durch die Stube und setzt sie oben auf die Spitze."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _pfad import pfad
from _raffen import gerafft
from _stell import zimmer

NAME = "schleifenfalter"
TITEL = "Schleifen wie Schmetterlinge"
MODELL = "Opus 5.6"

WAND = (52, 60, 150)
BAUM = ["....g....", "...ggg...", "..ggggg..", ".ggggggh.", "..ggggg..", ".ggggggh.", "ggggggggh", "...sss..."]
BF = {"g": (20, 140, 74), "h": (70, 200, 110), "s": (190, 120, 80)}
AUF = ["bb.bb", "bbkbb", "b...b"]
HALB = [".b.b.", ".bkb.", ".b.b."]
RUHT = ["bb.bb", "bbbbb", "b...b"]
PAKETE = ((14, (240, 60, 80), (255, 225, 90)), (25, (70, 140, 255), (255, 150, 210)), (36, (90, 210, 120), (255, 90, 90)))
FLUG1, HOPS1, FLUG2, HOPS2, FLUG3, OBEN, ENDE = 34, 62, 86, 114, 138, 216, 254
BX = 53
WEG1 = ((FLUG1, 14, 9), (FLUG1 + 10, 11, 3), (FLUG1 + 22, 24, 2), (FLUG1 + 36, 43, 3), (FLUG1 + 50, 49, 13))
WEG2 = ((FLUG2, 25, 9), (FLUG2 + 10, 28, 2), (FLUG2 + 24, 44, 2), (FLUG2 + 36, 59, 4), (FLUG2 + 48, 56, 11))
WEG3 = ((FLUG3, 36, 5), (FLUG3 + 12, 34, 2), (FLUG3 + 30, 12, 2), (FLUG3 + 44, 22, 3), (FLUG3 + 64, 48, 2), (OBEN, BX, 2))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (214, 130, 84), (130, 84, 60), zeile=15)


def falter(b, x, y, f, farbe, schlaegt=True, takt=3):
    """Schleife als Schmetterling, 5 breit und 3 hoch, unterste Zeile y."""
    z = (HALB if (f // takt) % 2 else AUF) if schlaegt else RUHT
    mal(b, x + 0.5, y, z, {"b": farbe, "k": tuple(c // 2 for c in farbe)})


def extra(bild, f, leer):
    mal(bild, BX + 0.5, 14, BAUM, BF)
    for k, (x, farbe, band) in enumerate(PAKETE):
        bild.rechteck(x - 3, 10, 7, 5, farbe)
        bild.rechteck(x, 10, 1, 5, band)
        t = (FLUG1, FLUG2, FLUG3)[k]
        if f < t:                                       # die Schleife zuckt schon
            falter(bild, x, 9 - (4 * weich(f, t - 8, t) if k == 2 else 0), f, band, schlaegt=t - 10 < f and (k == 2 or f % 6 < 3))
    # zwei Falter fliegen voraus und setzen sich auf den Baum
    for weg, k in ((WEG1, 0), (WEG2, 1)):
        if f >= weg[0][0]:
            x, y = pfad(f, weg)
            da = f >= weg[-1][0]
            falter(bild, x, y + (0 if da else round(math.sin(f * 0.5))), f, PAKETE[k][2], takt=14 if da else 3)
    # die Maus
    if f < HOPS1:
        x, y = -6 + 13 * weich(f, 2, 24), 14
        if 26 <= f < FLUG1 + 4:
            y = 13
        elif f > FLUG1 + 4 and f < HOPS1 - 8:
            y = 14 - ((f // 4) % 2)
    elif f < HOPS2:
        x, y = bogen((f - HOPS1) / 12, 7, 14, 14, 9, 3)
        if FLUG2 - 6 < f < HOPS2 - 8 and (f // 4) % 2:
            y -= 1
    elif f < FLUG3:
        if f < FLUG3 - 10:
            x, y = bogen((f - HOPS2) / 12, 14, 9, 25, 9, 2)
        else:
            x, y = bogen((f - FLUG3 + 10) / 10, 25, 9, 36, 10, 0.5)
    # die dritte Schleife trägt sie davon
    if f >= FLUG3:
        sx, sy = pfad(f, WEG3)
        oben = f >= OBEN
        maus(bild, sx, 6 if oben else max(6, min(14, sy + 5)), f, zu_=oben and (f // 9) % 2 == 0)
        falter(bild, sx, 2 if oben else sy + 0, f, PAKETE[2][2], takt=12 if oben else 2)
        if oben and (f // 4) % 3 == 0:
            for dx, dy in ((-5, 3), (5, 3), (-4, 0), (4, 0)):
                bild.setze(BX + dx, dy + 1, (255, 250, 200))
    else:
        maus(bild, x, y, f)
    if FLUG1 + 4 <= f < FLUG1 + 18:
        ausruf(bild, 4, 3)
    if FLUG2 + 4 <= f < FLUG2 + 18:
        ausruf(bild, 8, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
