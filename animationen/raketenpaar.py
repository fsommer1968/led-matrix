"""Eine rote und eine blaue Rakete stehen nebeneinander im Schnee und trauen sich kaum, sich anzuschauen. Um Mitternacht steigen sie zusammen auf und tanzen umeinander herum, und oben platzen sie nicht jede für sich, sondern malen zusammen ein einziges großes Herz an den Himmel."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, weich
from _form import mal
from _raffen import gerafft
from _stell import platzer

NAME = "raketenpaar"
TITEL = "Zwei Raketen, ein Herz"
MODELL = "Opus 5.6"

ROT, BLAU = (255, 60, 80), (70, 150, 255)
RAKETE = ["...c...", "..ccc..", ".cwwwc.", "cwkwkwc", "crwwwrc", ".ccccc.", "cc.c.cc"]
LX, RX = 23, 41
GUCKT1, GUCKT2, BEIDE, START, TANZ, FUNKE, HERZ, VOLL, ENDE = 20, 44, 66, 90, 106, 168, 169, 200, 254


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((5, 3), (15, 1), (48, 2), (59, 5)):
            b.setze(x, y, (130, 140, 190))


def rakete(b, x, y, c, blick, f, zu_=False, feuer=False, rosig=False):
    """Rakete mit Gesicht, 7 breit und 7 hoch; y = unterste Zeile; blick = -1, 0 oder 1: sie beugt sich dorthin."""
    z = list(RAKETE)
    x += blick
    if zu_:
        z[3] = "cwwwwwc"
    if not rosig:
        z[4] = "cwwwwwc"
    mal(b, x + 0.5, y, z, {"c": c, "w": (255, 240, 226), "k": (30, 20, 60), "r": (255, 130, 140)})
    if feuer:
        for k in range(2 + (f // 2) % 2):
            b.setze(x, y + k, (255, 220, 90) if k < 2 else (255, 140, 40))


def tanzort(f, seite):
    """Platz auf der gemeinsamen Schraube; seite = -1 (rot) oder 1 (blau)."""
    w = (f - TANZ) * 2 * math.pi / 31 + (0 if seite > 0 else math.pi)
    r = 9 + 2 * weich(f, TANZ - 4, TANZ + 4)
    r *= 1 - weich(f, FUNKE - 12, FUNKE)
    return 32 + r * math.cos(w), 8 + 1.6 * math.sin(w) * (1 - weich(f, FUNKE - 12, FUNKE)), math.sin(w)


def herzpunkt(t):
    """Umriss des Herzens; t = 0 unten in der Mitte, t = 1 oben in der Mitte."""
    a = math.pi * (1 - t)
    x = 16 * math.sin(a) ** 3
    y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
    return 0.72 * x, 6.0 - 0.42 * y


def extra(bild, f, leer):
    if f < START:                                       # schüchtern im Schnee
        l = 1 if GUCKT1 <= f < GUCKT1 + 16 or f >= BEIDE else -1 if GUCKT1 + 16 <= f < BEIDE else 0
        r = -1 if GUCKT2 <= f < GUCKT2 + 16 or f >= BEIDE else 1 if GUCKT2 + 16 <= f < BEIDE else 0
        hopp = 1 if f >= BEIDE + 8 and (f // 4) % 2 else 0
        for x in (LX + l, RX + r):                      # die Holzstäbe
            bild.rechteck(x, 11 - hopp, 1, 3 + hopp, (206, 140, 90))
        rakete(bild, LX, 10 - hopp, ROT, l, f, rosig=f >= GUCKT1, zu_=f % 50 in (12, 13, 14))
        rakete(bild, RX, 10 - hopp, BLAU, r, f, rosig=f >= GUCKT2, zu_=f % 46 in (30, 31, 32))
        if f >= BEIDE + 4:
            herz(bild, 32, 2 + (f // 7) % 2)
        return
    if f < FUNKE:
        # Funkenschweif auf der Schraube
        for k in range(1, 13):
            g = f - k
            if g < START:
                continue
            for s, c in ((-1, ROT), (1, BLAU)):
                if g < TANZ:
                    p = (g - START) / (TANZ - START)
                    x, y = (LX if s < 0 else RX), 12 - 3 * p
                else:
                    x, y, _ = tanzort(g, s)
                if k > 3 and (k + f) % 2 == 0 and y + 3 < 14:
                    bild.setze(x, y + 3, c if k < 9 else tuple(v // 2 for v in c))
        teile = []
        for s, c in ((-1, ROT), (1, BLAU)):
            if f < TANZ:
                q = weich(f, START, TANZ)
                x0, x1 = (LX if s < 0 else RX), tanzort(TANZ, s)[0]
                x, y, tief = x0 + (x1 - x0) * q, 10 - 0.8 * q - 1.2 * math.sin(math.pi * q), 0
            else:
                x, y, tief = tanzort(f, s)
            teile.append((tief, x, y, c, s))
        for tief, x, y, c, s in sorted(teile, key=lambda t: t[0]):
            rakete(bild, round(x), round(y), c, 0, f, feuer=True, rosig=True)
        return
    # beide werden zu Funken und malen je eine Hälfte des Herzens
    platzer(bild, f, FUNKE, 32, 8, (255, 250, 210), 8, 14)
    p = weich(f, HERZ, VOLL)
    n = 90
    for k in range(n + 1):
        t = k / n
        if t > p:
            break
        x, y = herzpunkt(t)
        for s, c in ((-1, ROT), (1, BLAU)):
            hell = f >= VOLL and (k // 6 + f // 5) % 5 == 0
            c2 = (255, 255, 230) if hell else c
            bild.setze(32 + s * x, y, c2)
            bild.setze(32 + s * max(0, x - 1), y, c2)
    if 0 < p < 1:                                       # die Funken an der Spitze
        x, y = herzpunkt(p)
        for s in (-1, 1):
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(32 + s * x + dx, y + dy, (255, 250, 200))
    if f >= VOLL:                                       # rings herum glitzert es, und innen schlägt ein kleines Herz
        for k, (x, y) in enumerate(((10, 4), (14, 10), (50, 9), (54, 4), (6, 8), (58, 11))):
            if (f // 6 + k) % 3 == 0:
                for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, (255, 220, 120))
        herz(bild, 32, 5, (255, 120, 190), gross=(f // 10) % 2 == 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
