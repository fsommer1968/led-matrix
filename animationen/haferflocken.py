"""Es schneit, und das Rentier streckt die Zunge heraus, da schmecken die Flocken so gut, dass es gar nicht mehr aufhören kann und immer runder wird. Hoch oben auf der Wolke sitzt nämlich die Maus und schüttet eine ganze Schachtel Haferflocken aus, bis das Rentier kugelrund im Schnee sitzt und zufrieden seufzt."""
from szene import szene
from _beiwerk import herz
from _buehne import SCHATTEN, SCHNEE, scheibe, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick, flaeche
from _tiere import RENTIERF

NAME = "haferflocken"
TITEL = "Schnee, der nach Hafer schmeckt"
MODELL = "Opus 5.6"

HIMMEL, FLOCKE = (40, 88, 196), (255, 226, 150)
KOPF = ["g..g.g.g", "gg.g.gg.", ".ggg.g..", "...bbbb.", "...wkbbb", "..bbbbbb", ".nbbbbbb", ".nmmbbbb"]
SCHACHTEL = ["bbbbb", "ryryr", "rryrr", "ryryr", "rryrr", "rryrr", "bbbbb"]      # mit einer Ähre darauf
LIEGEND = ["".join(z[4 - k] for z in SCHACHTEL) for k in range(5)]
SF = {"b": (255, 255, 255), "r": (235, 50, 64), "y": (255, 215, 80)}
RX = 34                                                 # Mitte des Rentiers
FUTTERT, HOCH, OBEN, LEER, RUNTER, UNTEN, ENDE = 16, 100, 122, 160, 176, 198, 254
STUFEN = ((40, 1), (62, 2), (84, 3), (96, 4))


def hinten(bild, f, leer):
    flaeche(bild, HIMMEL)
    flaeche(leer, HIMMEL)
    leer.rechteck(0, 14, 64, 1, SCHNEE)
    leer.rechteck(0, 15, 64, 1, SCHATTEN)


def dicke(f):
    n = 0
    for t, k in STUFEN:
        n = k - 1 + weich(f, t, t + 6) if f >= t else n
    return n


def rund(b, cx, cy, rx, ry, farbe):
    """Oval ohne einzelne Zacken oben und unten."""
    for y in range(int(cy - ry - 1), int(cy + ry + 2)):
        q = 1 - ((y - cy) / (ry + 0.2)) ** 2
        halb = int((rx + 0.2) * q ** 0.5) if q > 0 else 0
        if halb > 1:
            b.rechteck(cx - halb, y, 2 * halb + 1, 1, farbe)


def flocke(b, x, y):
    b.rechteck(round(x), round(y), 2, 1, FLOCKE)


def extra(bild, f, leer):
    cam = round(20 * weich(f, HOCH, OBEN) * (1 - weich(f, RUNTER, UNTEN)))
    b = Blick(bild, 0, -cam)
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    if cam < 14:
        # das Rentier wird immer runder
        d = dicke(f)
        satt = f >= RUNTER
        rx, ry = 5 + 0.9 * d, 2.2 + 0.75 * d
        cy = 11.5 - ry if d < 2 else 13.2 - ry          # am Ende sitzt es
        fell = RENTIERF["b"]
        if d < 2:
            for k, x in enumerate((-3, -1, 2, 4)):
                b.rechteck(RX + x, 11, 1, 2, fell)
                b.setze(RX + x, 13, RENTIERF["d"])
        else:
            for x in (-4, 3):
                b.rechteck(RX + x, 13, 3, 1, RENTIERF["d"])
        rund(b, RX, cy, rx, ry, fell)
        if d > 1:
            rund(b, RX, cy + 0.8, rx - 2.5, ry - 1.8, (240, 190, 130))
        b.rechteck(round(RX + rx), round(cy - 1), 2, 2, (255, 255, 255))
        kx = round(RX - rx + 0.5)
        frisst = FUTTERT + 6 <= f < HOCH + 10
        z = list(KOPF)
        if f % 54 in (10, 11, 12) or satt and f >= UNTEN - 4 and (f // 14) % 3:
            z[4] = "...bbbbb"
        ky = 9 if d < 2 else 8
        mal(b, kx, ky, z, RENTIERF)
        if frisst:                                      # die Zunge fängt die Flocken
            lang = 2 if (f // 6) % 2 else 3
            b.rechteck(kx - 3 - lang, ky, lang, 1, (255, 110, 150))
    # die Flocken fallen
    if FUTTERT - 8 <= f < LEER + 10:
        for k in range(9):
            y = -15 + ((f * 0.75 + 4.6 * k) % 41)
            if f - FUTTERT + 8 > y + 15 or f > 60:
                x = 25 - (y + 15) * 0.3 + k % 3 - 2     # von der Schachtel schräg vor das Maul
                if -15 < y < 8 and not (f >= LEER and y < -15 + (f - LEER) * 1.4):
                    flocke(b, x, y)
    # auf der Wolke sitzt die Maus mit der Schachtel
    if cam > 3:
        for dx, dy, r in ((-9, 1, 2.5), (9, 1, 2.5), (-4, 0, 3), (4, 0, 3)):
            scheibe(b, 42 + dx, -11 + dy, r, (240, 245, 255))
        b.rechteck(32, -11, 21, 4, (240, 245, 255))
        b.rechteck(33, -7, 19, 1, (170, 190, 236))
        schuettelt = f < LEER
        ruck = (f // 3) % 2 if schuettelt else 0
        if f < LEER + 6:
            mal(b, 30.5, -14 - ruck, LIEGEND, SF)
        else:                                           # leer, sie stellt sie ab
            mal(b, 32, -14, SCHACHTEL, SF)
        maus(b, 37, -14 - ruck, f, links=True, zu_=f >= LEER + 6)
    if f >= UNTEN + 6:
        herz(bild, 15, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
