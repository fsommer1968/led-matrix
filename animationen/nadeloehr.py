"""Das Kamel will durch das Nadelöhr und stößt sich den Kopf, da zeigt ihm die Maus, wie man die Luft anhält, und es macht sich so dünn wie ein Faden und schlüpft hindurch. Drüben schaut es sich um, die beiden Höcker sind auf der anderen Seite liegen geblieben, und die Maus wirft sie ihm einen nach dem anderen durch das Öhr hinterher."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _kramladen import benommen
from _pfad import pfad
from _raffen import gerafft
from _stell import zu

NAME = "nadeloehr"
TITEL = "Das Kamel im Nadelöhr"
MODELL = "Opus 5.6"

HIMMEL, SAND, SAND_D = (36, 44, 130), (244, 206, 124), (196, 146, 84)
KAMEL = ["............nn..", "..hh...hh..nckn.", ".hhhh.hhhh.ccccc", ".hhhh.hhhh.cccc.", "ccccccccccccc...", "ccccccccccccc...", "c.cccccccc......", "..cc....cc......", "..cc....cc......"]
KF = {"c": (246, 196, 118), "h": (226, 134, 70), "n": (190, 110, 60), "k": (30, 16, 44)}
HOECKER = [".hh.", "hhhh", "hhhh"]
SILBER, SILBER_H = (190, 204, 240), (255, 255, 255)
NX, NY = 34, 6                                          # Mitte des Öhrs
STOESST, ZEIGT, HOLT_LUFT, DURCH, DRUEBEN, SCHAUT, WIRFT1, WIRFT2, FROH, ENDE = 38, 66, 90, 100, 142, 148, 160, 184, 206, 254


def im_ring(x, y):
    aussen = ((x - NX) / 4.3) ** 2 + ((y - NY + 0.5) / 5.9) ** 2 <= 1
    innen = ((x - NX) / 2.4) ** 2 + ((y - NY + 0.5) / 4.6) ** 2 <= 1
    return aussen and not innen


def nadel(b):
    for y in range(0, 14):
        for x in range(NX - 5, NX + 6):
            if im_ring(x, y):
                b.setze(x, y, SILBER_H if x < NX - 2 and y < 7 else SILBER)
    b.rechteck(NX - 1, 11, 3, 3, SILBER)
    b.rechteck(NX - 1, 11, 1, 3, SILBER_H)
    for x in range(NX, 64):                             # der rote Faden steckt noch im Öhr
        b.setze(x, min(13, 10 + (x - NX) // 2) if x < NX + 8 else 13 - (1 if math.sin(x * 0.5) > 0.7 else 0), (255, 70, 90))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SAND)
        b.rechteck(0, 15, 64, 1, SAND_D)
        for x, y in ((5, 2), (17, 4), (46, 1), (60, 4)):
            b.setze(x, y, (150, 160, 226))
    nadel(bild)


def durch(b, x, y, farbe):
    """Setzt einen Punkt, der rechts hinter dem Ring verschwindet: so läuft er wirklich durch das Öhr."""
    x, y = round(x), round(y)
    if not (x > NX and im_ring(x, y)):
        b.setze(x, y, farbe)


def kamel(b, x, f, links=False, geht=False, drueckt=False, hoecker=(True, True), zu_=False, y=13):
    z = list(KAMEL)
    if zu_ or zu(f, 50, 16):
        z[1] = z[1].replace("k", "c")
    if geht and (f // 4) % 2:
        z[-1] = "...cc..cc......."
        z[-2] = "...cc..cc......."
    x0 = round(x) - 8
    for dy, r in enumerate(z):
        for dx, c in enumerate(r):
            if c == "." or c == "h" and not hoecker[0 if dx > 5 else 1]:
                continue
            px, py = x0 + (15 - dx if links else dx), y - 8 + dy
            if drueckt:                                 # je näher am Öhr, desto dünner
                d = max(0.06, min(1, (abs(px - NX) - 3) / 8))
                py = NY + (py - NY) * d + (0 if d > 0.1 else 0.4 * (dy % 2))
                durch(b, px, py, KF[c])
            else:
                b.setze(px, py, KF[c])


def extra(bild, f, leer):
    # das Kamel
    x = -10 + 27 * weich(f, 4, 28) + 5 * weich(f, 31, STOESST) - 5 * weich(f, STOESST, STOESST + 5) + 36 * weich(f, DURCH, DRUEBEN)
    x0 = round(x) - 8
    da = [True, True]
    for k, dx in enumerate((9, 4)):                     # die Höcker bleiben am Öhr hängen
        if f >= DURCH and x0 + dx >= NX - 5:
            da[k] = False
    drauf = (f >= WIRFT2 + 16, f >= WIRFT1 + 16)
    links = f >= SCHAUT
    kamel(bild, x, f, links, geht=f < STOESST or DURCH <= f < DRUEBEN, drueckt=DURCH - 4 <= f < DRUEBEN + 2,
          hoecker=(drauf[1], drauf[0]) if links else da, zu_=HOLT_LUFT <= f < DURCH + 8 or f >= FROH and (f // 11) % 2 == 0,
          y=13 - (huepft(f, 1, 8) if f >= FROH else 0))
    if STOESST <= f < ZEIGT:
        benommen(bild, f, 23, 2, 3, 5)
    if SCHAUT + 2 <= f < WIRFT1 + 6:
        ausruf(bild, 46, 0, (255, 230, 90))
    # die liegen gebliebenen Höcker, später fliegen sie durch das Öhr
    for k, (platz, t, ziel) in enumerate(((27, WIRFT2, 57), (20, WIRFT1, 52))):
        frei = not da[k] and not drauf[k]
        if frei:
            hx, hy = platz, 13
            if f >= t:
                hx, hy = pfad(f, [(t, platz, 13), (t + 6, 29, 7), (t + 10, 37, 7), (t + 13, 45, 4), (t + 16, ziel, 8)])
            for dy, r in enumerate(HOECKER):
                for dx, c in enumerate(r):
                    if c != ".":
                        durch(bild, round(hx) - 2 + dx, round(hy) - 2 + dy, KF["h"])
    # die Maus macht vor, wie man dünn wird, und wirft
    mx = -14 + 19 * weich(f, 8, 30) + 2 * weich(f, DRUEBEN - 10, DRUEBEN)
    if WIRFT1 - 8 <= f:
        mx += 6 * weich(f, WIRFT1 - 8, WIRFT1) + 7 * weich(f, WIRFT2 - 12, WIRFT2 - 2) + 4 * weich(f, FROH, FROH + 12)
    if ZEIGT <= f < HOLT_LUFT and (f - ZEIGT) % 12 >= 4:
        mal(bild, 5, 13, [".aa.", ".bb.", ".bk.", ".bba", ".bb.", ".bb.", ".bb.", "abb."], {"a": (255, 120, 160), "b": (185, 188, 210), "k": (10, 10, 20)})
    else:
        maus(bild, mx, 13 - (huepft(f, 2, 8) if f >= FROH + 12 else 0), f, zu_=f >= FROH + 12 and (f // 9) % 2 == 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
