"""Das kleine Schiff steckt seit Jahren in seiner Flasche fest, um Mitternacht springt der Korken heraus. Das Schiff legt den Mast um, gleitet durch den Flaschenhals, setzt draußen die Segel und fährt hinaus aufs Meer mitten in das Feuerwerk."""
import math

from szene import eff, szene
from _buehne import weich
from _gestalten import wurf
from _stell import bluete, platzer

NAME = "flaschenschiff"
TITEL = "Das Schiff aus der Flasche"
MODELL = "Opus 5.6"

HIMMEL, MEER, MEER_H = (16, 24, 92), (10, 74, 160), (90, 170, 240)
GLAS, INNEN, INNEN_M = (150, 215, 225), (34, 62, 132), (30, 110, 190)
RUMPF, RUMPF_D, SEGEL, SEGEL_S = (225, 110, 50), (150, 62, 34), (255, 252, 238), (190, 205, 235)
SEHNT, KNALL, MAST, GLEITET, DRAUSSEN, SETZT, FAHRT, ENDE = 20, 66, 84, 98, 136, 142, 158, 254


def kamera(f):
    """So weit ist die Flasche schon nach links aus dem Bild gerückt."""
    return 62 * weich(f, GLEITET + 8, FAHRT + 34)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, MEER_H)
        b.rechteck(0, 14, 64, 2, MEER)
    for k, (x, y) in enumerate(((9, 1), (33, 2), (59, 1), (80, 3), (104, 2))):
        bild.setze(x - round(kamera(f) * 0.4), y, (180, 190, 235))
    for t, x, y, c in ((KNALL - 4, 58, 4, (255, 90, 130)), (FAHRT + 6, 12, 4, (255, 215, 70)), (FAHRT + 24, 54, 4, (110, 230, 255)), (FAHRT + 40, 18, 5, (140, 250, 130)), (FAHRT + 52, 50, 5, (220, 140, 255)), (FAHRT + 64, 9, 4, (255, 150, 70))):
        u = f - t + 10
        if 0 <= u < 10:
            bild.setze(x, round(12 - (12 - y) * u / 10), (255, 230, 150))
        bluete(bild, f, t, x, y, c, HIMMEL, 4)
    for k in range(4):                                  # Wellen
        x = (20 * k - f // 4 - round(kamera(f))) % 80 - 8
        bild.rechteck(x, 14, 5, 1, MEER_H)


def flasche(bild, dx, vorn, korken):
    """Liegende Flasche: Bauch links, Hals rechts; erst das Innere, zuletzt das Glas."""
    x = 5 - dx
    if not vorn:
        bild.rechteck(x + 1, 3, 32, 10, INNEN)
        bild.rechteck(x + 33, 5, 2, 7, INNEN)
        bild.rechteck(x + 35, 6, 9, 5, INNEN)
        bild.rechteck(x + 1, 11, 32, 2, INNEN_M)
        bild.rechteck(x + 33, 11, 2, 1, INNEN_M)
        return
    bild.rechteck(x + 1, 2, 32, 1, GLAS)                # Umriss
    bild.rechteck(x + 1, 13, 32, 1, GLAS)
    bild.rechteck(x, 3, 1, 10, GLAS)
    for a, b in ((33, 3), (34, 4), (33, 12), (34, 12)):
        bild.setze(x + a, b, GLAS)
    bild.rechteck(x + 35, 5, 10, 1, GLAS)
    bild.rechteck(x + 35, 11, 10, 1, GLAS)
    bild.setze(x + 44, 4, GLAS)
    bild.setze(x + 44, 12, GLAS)
    bild.rechteck(x + 3, 4, 7, 1, (235, 250, 255))      # Glanz
    bild.rechteck(x + 3, 5, 2, 1, (235, 250, 255))
    if korken:
        bild.rechteck(x + 43, 6, 5, 5, (215, 150, 90))
        bild.rechteck(x + 45, 6, 1, 5, (160, 100, 60))


def schiff(bild, x, y, mast, f):
    """Schiffchen nach rechts, 13 breit; mast 1 = Segel gesetzt, 0 = Mast umgelegt. y = unterste Zeile des Rumpfs."""
    x, y = round(x), round(y)
    bild.rechteck(x - 6, y - 2, 13, 1, RUMPF)
    bild.rechteck(x - 5, y - 1, 11, 1, RUMPF)
    bild.rechteck(x - 4, y, 9, 1, RUMPF_D)
    bild.setze(x + 7, y - 2, (255, 220, 90))
    w = math.pi / 2 * mast
    if mast < 0.15:
        bild.rechteck(x - 6, y - 3, 9, 1, SEGEL_S)      # Mast und Segel liegen an Deck
        return
    for k in range(1, 8):                               # Mast, unten am Deck
        bild.setze(x - k * math.cos(w), y - 2 - k * math.sin(w), (190, 130, 80))
    if mast > 0.9:
        bild.rechteck(x + 1, y - 8, 1, 1, SEGEL)
        for k in range(5):                              # großes Segel vorn, kleines hinten
            bild.rechteck(x + 1, y - 7 + k, 2 + k if k < 4 else 5, 1, SEGEL if k != 2 else (240, 70, 80))
            bild.rechteck(x - 1 - (k + 2) // 2, y - 6 + k if k < 4 else y - 3, (k + 2) // 2, 1, SEGEL_S)
        bild.rechteck(x - 2, y - 9 if y > 9 else y - 8, 2, 1, (240, 50, 70))


def extra(bild, f, leer):
    dx = round(kamera(f))
    if dx < 60:
        flasche(bild, dx, False, False)
    # das Schiff: schaukelt, stößt vorn ans Glas, gleitet hinaus
    if f < KNALL:
        x = 17 + (5 * math.sin((f - SEHNT) * 0.13) if f > SEHNT else 0)
        y, mast = 11 + (f // 14) % 2, 1.0
    elif f < GLEITET:
        x, y = 17, 11
        mast = 1 - weich(f, MAST - 4, GLEITET - 2)
    else:
        x = 17 + (60 + 34 - 17) * weich(f, GLEITET, FAHRT + 34) - dx
        y = 10 + 3 * weich(f, DRAUSSEN - 6, SETZT) + (0 if f < SETZT else -((f // 12) % 2))
        mast = weich(f, SETZT + 4, FAHRT + 4)
    schiff(bild, x, y, mast, f)
    if dx < 60:
        flasche(bild, dx, True, f < KNALL)
    if KNALL <= f < KNALL + 26:                         # plopp, der Korken fliegt davon
        p = (f - KNALL) / 26
        kx, ky = wurf(p, 50, 8, 68, 15, 6)
        bild.rechteck(round(kx) - 1, round(ky) - 1, 4, 3, (215, 150, 90))
    platzer(bild, f, KNALL, 51, 8, (255, 255, 255), 6, 10)


bilder = szene("kammer", [], [eff("ausruf", KNALL + 6, 14, 20, -2), eff("herz", FAHRT + 40, 26, 40, 2)], ende=ENDE, hinten=hinten, extra=extra)
