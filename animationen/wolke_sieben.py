"""Maus und Mäuserich stehen auf zwei Wolken und schauen sich an, sie hüpfen von Wolke zu Wolke aufeinander zu, eine ist zu weich, eine wackelt, und eine regnet, und in der Mitte schwebt eine rosa Wolke, das ist Wolke sieben. Beide springen gleichzeitig ab und landen mitten darauf, sie versinken bis zum Bauch, die Wolke wird zu einem Herzen, und um sie herum blüht das Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import scheibe, weich
from _figurinen import bogen
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _strahlen import strahlen

NAME = "wolke_sieben"
TITEL = "Wolke sieben"
MODELL = "Opus 5.6"

NACHT = (18, 18, 84)
WEISS, GRAU, ROSA, ROSA_D, HERZROT = (226, 234, 255), (150, 166, 224), (255, 130, 180), (230, 70, 140), (226, 30, 96)
WOLKEN = (4, 12, 21, 32, 43, 52, 60)                    # die vierte ist Wolke sieben
OBEN = (12, 13, 11, 9, 12, 11, 13)                      # oberste Zeile jeder Wolke
H1, H2, TRAUM, H3, LAND, HERZ, ENDE = 34, 78, 112, 136, 150, 164, 254
CX = 32


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
    for x, y in ((9, 2), (26, 1), (45, 3), (57, 1), (17, 6), (50, 7)):
        bild.setze(x, y, (150, 160, 230))
    farben = (((255, 90, 120), (255, 220, 120)), ((120, 230, 255), (255, 255, 255)), ((140, 255, 140), (255, 240, 130)), ((255, 190, 70), (255, 120, 60)))
    if f >= HERZ:
        for k in range(7):
            strahlen(bild, f, HERZ + 4 + 11 * k, (9, 55, 14, 50)[k % 4], (5, 5, 8, 8)[k % 4], farben[k % 4], 5)


def wolke(b, x, y, farbe=WEISS, dunkel=GRAU, breit=4):
    """Flache Wolke, oberste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - breit + 1, y, 2 * breit - 1, 1, farbe)
    b.rechteck(x - breit, y + 1, 2 * breit + 1, 1, farbe)
    b.rechteck(x - breit + 1, y + 2, 2 * breit - 1, 1, dunkel)


def sinkt(k, f):
    """Wie weit die Wolke k gerade nachgibt."""
    if k == 1 and H1 + 12 <= f < H2 + 4:                # zu weich
        return min(2, (f - H1 - 12) / 8)
    if k == 5 and H1 + 12 <= f < H2 + 4:                # zu wacklig
        return (f // 4) % 2
    return 0


HERZ_Z = ["..rrrrr...rrrrr..", ".rrrrrrr.rrrrrrr.", "rrrrrrrrrrrrrrrrr", "rrrrrrrrrrrrrrrrr", ".rrrrrrrrrrrrrrr.", "...rrrrrrrrrrr...", ".....rrrrrrr.....", ".......rrr.......", "........r........"]


def herzwolke(b, p):
    """Aus der rosa Wolke wird ein Herz mit zwei Höckern zum Sitzen, oberste Zeile 7."""
    n = max(3, round(9 * p))
    for dy, z in enumerate(HERZ_Z[:n]):
        for dx, c in enumerate(z):
            if c == "r":
                b.setze(CX - 8 + dx, 7 + dy, HERZROT if p >= 0.5 else ROSA)


def extra(bild, f, leer):
    # die Wolken; nach der Landung verziehen sich die anderen
    weg = weich(f, LAND + 4, HERZ + 6)
    for k, (x, y) in enumerate(zip(WOLKEN, OBEN)):
        if k == 3:
            continue
        s = -1 if k < 3 else 1
        dx = s * 30 * weg
        if abs(dx) < 29:
            wolke(bild, x + dx, y + sinkt(k, f), GRAU if k == 4 else WEISS, (100, 116, 190) if k == 4 else GRAU)
            if k == 4 and f < LAND:                     # sie regnet
                for q in range(3):
                    u = (f + 5 * q) % 9
                    if y + 3 + u // 3 < 16:
                        bild.setze(x - 2 + 2 * q, y + 3 + u // 3, (110, 190, 255))
    if f < HERZ:
        hell = f >= TRAUM and (f // 6) % 2
        wippt = round(0.7 * math.sin(f * 0.08)) if f < TRAUM else 1 if LAND <= f < LAND + 8 else 0
        for q, (y, w) in enumerate(((9, 5), (10, 6), (11, 6), (12, 5))):
            bild.rechteck(CX - w, y + wippt, 2 * w + 1, 1, ROSA if q < 3 else ROSA_D)
        scheibe(bild, CX - 3, 9 + wippt, 1.6, ROSA)
        scheibe(bild, CX + 3, 9 + wippt, 1.6, ROSA)
        if hell:
            for x, y in ((CX - 10, 8), (CX + 10, 8), (CX - 8, 14), (CX + 8, 14)):
                bild.setze(x, y, (255, 210, 235))
    # die beiden Mäuse
    def ort(plaetze):
        zeiten = (H1, H2, H3)
        a = 0
        for n, t in enumerate(zeiten):
            if t <= f < t + 13:
                k0, k1 = plaetze[n], plaetze[n + 1]
                x0, x1 = WOLKEN[k0], WOLKEN[k1] if k1 != 3 else CX + (-4 if k0 < 3 else 4)
                return bogen((f - t) / 12, x0, OBEN[k0] - 1 + sinkt(k0, f), x1, OBEN[k1] - 1, 2 if n < 2 else 3)
            if f >= t + 13:
                a = n + 1
        k = plaetze[a]
        x = WOLKEN[k] if k != 3 else CX + (-4 if plaetze[0] < 3 else 4)
        return x, OBEN[k] - 1 + sinkt(k, f)
    for plaetze, links in (((0, 1, 2, 3), False), ((6, 5, 4, 3), True)):
        x, y = ort(plaetze)
        if f >= LAND:
            y = 8 + round(2 * weich(f, LAND, LAND + 8)) - round(3 * weich(f, HERZ, HERZ + 10))
            x += (1 if links else -1) * weich(f, HERZ, HERZ + 10)
        maus(bild, x, y, f, links=links, zu_=f >= HERZ and (f // 16) % 2 == 0, versatz=7 if links else 0, schal=(255, 230, 80) if links else (110, 210, 255))
        if links:                                       # die Schleife der Mäusin
            bild.rechteck(round(x), round(y) - 5, 1, 1, (255, 235, 120))
            bild.rechteck(round(x) + 2, round(y) - 5, 1, 1, (255, 235, 120))
        if H2 + 14 <= f < H3 and links:
            tropfen(bild, f, x + 3, y - 5, (150, 210, 255))
    if f >= LAND:                                       # sie versinken bis zum Bauch
        if f >= HERZ:
            herzwolke(bild, weich(f, HERZ, HERZ + 12))
        else:
            bild.rechteck(CX - 6, 10, 13, 2, ROSA)
            bild.rechteck(CX - 5, 12, 11, 1, ROSA_D)
    if TRAUM <= f < H3:
        ausruf(bild, CX, 1, (255, 150, 200))
    if f >= HERZ + 10:
        herzen(bild, f, HERZ + 10, ((CX - 1, 4),), farbe=(255, 90, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
