"""Der kleine Mond ist von den Raketen aufgewacht und weint, dass die Tränen nur so herunterplatschen, und die Rassel des Bären hilft nicht. Da schwebt die Maus am Luftballon hinauf und steckt ihm den Schnuller in den Mund, er nuckelt und nuckelt und schläft ein, und die letzte Rakete schleicht sich leise davon."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, ausruf
from _buehne import draussen, scheibe, weich
from _form import mal, oval
from _gestalten import maus
from _raffen import gerafft
from _stell import bluete, zu
from _zutaten import zett

NAME = "mondschnuller"
TITEL = "Der Schnuller für den Mond"
MODELL = "Opus 5.6"

HIMMEL = (26, 30, 100)
MOND, MOND_D, AUGE = (255, 240, 176), (232, 200, 120), (70, 46, 96)
MX, MY = 32, 5
KNALL, WEINT, RASSEL, STEIGT, STECKT, SCHLAEFT, UNTEN, SCHLEICHT, ENDE = 14, 32, 62, 98, 126, 148, 168, 182, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for t, x, c in ((KNALL, 8, (255, 90, 110)), (KNALL + 7, 19, (255, 220, 80)), (KNALL + 15, 8, (110, 230, 255))):
        bluete(bild, f, t, x, 4, c, HIMMEL, 4)


def mond(b, f, art):
    y = MY + (1 if art == "weint" and (f // 4) % 2 else 0)
    scheibe(b, MX, y, 5, MOND)
    for dx, dy in ((4, 2), (3, 3), (-4, 2), (2, 4)):
        b.setze(MX + dx, y + dy, MOND_D)
    if art == "weint":                                  # zugekniffene Augen, großer Mund
        for s in (-1, 1):
            b.rechteck(MX + s * 3 - (0 if s > 0 else 1) + (0 if s < 0 else -1), y - 1, 3 if s < 0 else 3, 1, AUGE)
            b.setze(MX + s * 3, y - 2, MOND)
        b.rechteck(MX - 1, y + 1, 3, 3, (150, 40, 80))
        b.rechteck(MX - 1, y + 3, 3, 1, (255, 110, 140))
    elif art == "weit":
        for s in (-1, 1):
            b.rechteck(MX + 2 * s, y - 2, 1, 3, AUGE)
        b.rechteck(MX, y + 2, 1, 1, AUGE)
    else:
        for s in (-1, 1):
            b.rechteck(MX + 2 * s - (1 if s < 0 else 0), y - 1, 2, 1, AUGE)
        if art == "schlaeft":
            b.rechteck(MX - 1, y + 2, 3, 1, AUGE)


def schnuller(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y, 3, 1, (255, 80, 150))
    b.setze(x - 1, y + 1, (80, 200, 255))
    b.setze(x + 1, y + 1, (80, 200, 255))
    b.setze(x, y + 2, (80, 200, 255))


def extra(bild, f, leer):
    art = "schlaeft" if f < KNALL + 4 else "weit" if f < WEINT else "weint" if f < STECKT else "nuckelt"
    mond(bild, f, art)
    if f < KNALL or f >= SCHLAEFT + 10:
        zett(bild, f, MX + 7, 3, (190, 204, 255))
    # Tränen platschen herunter
    if WEINT <= f < STECKT + 6:
        for k in range(4):
            s = -1 if k % 2 else 1
            if s > 0 and f > STEIGT:                    # rechts kommt jetzt die Maus
                continue
            u = (f - WEINT + 7 * k) % 14
            if f - WEINT + 7 * k >= 14 or k < 2:
                y = MY + 1 + u * 0.75
                bild.rechteck(MX + s * (5 + k // 2), round(y), 1, 2 if y < 12.5 else 1, (120, 210, 255))
                if u > 11:
                    for dx in (-1, 1):
                        bild.setze(MX + s * (5 + k // 2) + dx, 13, (190, 236, 255))
    # der Bär mit der Rassel
    bx = -8 + 20 * weich(f, RASSEL - 14, RASSEL)
    rasselt = RASSEL <= f < STEIGT - 6
    if f >= RASSEL - 14:
        z = list(BAER)
        if zu(f, 50, 20) or f >= SCHLAEFT and (f // 14) % 2:
            z[2] = "bbnbbbbnbb"
        mal(bild, bx, 13 - ((f // 4) % 2 if f < RASSEL else 0), z, BAERF)
        s = (f // 3) % 2 if rasselt else 0
        rx = round(bx) + 6 + s
        ry = 4 + s if f < STEIGT else 9
        bild.rechteck(rx + 1, ry + 4, 1, 3 if f < STEIGT else 1, (255, 255, 255))
        bild.rechteck(rx - 1, ry + 1, 5, 2, (255, 90, 110))
        bild.rechteck(rx, ry, 3, 4, (255, 90, 110))
        for dx in (-1, 1, 3):
            bild.setze(rx + dx, ry + 1 + (dx == 1), (255, 235, 100))
        if rasselt and s:
            for dx, dy in ((0, -2), (3, -2)):
                bild.setze(rx + dx, ry + dy, (255, 255, 200))
    # die Maus schwebt am Ballon hinauf
    an = 50
    hoch = weich(f, STEIGT, STECKT - 6) - weich(f, SCHLAEFT, UNTEN)
    x = an - 9 * weich(f, STEIGT + 6, STECKT - 2) + 9 * weich(f, SCHLAEFT - 4, UNTEN)
    y = 13 - 2 * hoch + (round(0.5 + 0.5 * math.sin(f * 0.15)) if hoch > 0.5 else 0)
    maus(bild, x, y, f, links=True)
    bild.linie(round(x) + 1, round(y) - 5, round(x) + 2, round(y) - 7, (230, 230, 250))
    oval(bild, round(x) + 2, round(y) - 9, 1.6, 1.8, (255, 80, 90))
    bild.setze(round(x) + 1, round(y) - 10, (255, 190, 190))
    if STEIGT - 16 <= f < STEIGT - 2:               # sie hat eine Idee
        ausruf(bild, 46, 3, (255, 230, 90))
    if STEIGT - 8 <= f < STECKT - 2:
        schnuller(bild, x - 5, y - 3)
    elif STECKT - 2 <= f < STECKT + 4:
        q = (f - STECKT + 2) / 6
        sx, sy = x - 5, y - 3
        schnuller(bild, sx + (MX - sx) * q, sy + (MY + 2 - sy) * q)
    if f >= STECKT + 4:
        nuckelt = f < SCHLAEFT + 24
        schnuller(bild, MX, MY + 2 + ((f // 5) % 2 if nuckelt else 0))
    # die letzte Rakete schleicht sich davon
    x = 60 + 7 * weich(f, SCHLEICHT, ENDE - 20)
    if x < 66:
        u = max(0, f - SCHLEICHT)
        y = 12 - (1 if (u // 6) % 2 else 0)
        rx = round(x)
        bild.rechteck(rx - 1, y - 5, 3, 5, (255, 100, 120))
        bild.rechteck(rx - 1, y - 6, 3, 1, (255, 220, 90))
        bild.setze(rx, y - 7, (255, 220, 90))
        bild.setze(rx - 1, y - 4, (30, 20, 50))
        bild.setze(rx + 1, y - 4, (30, 20, 50))
        bild.setze(rx - 1 + (u // 6) % 2, y, (240, 240, 255))
        bild.setze(rx + 1, y + (1 if (u // 6) % 2 else 0), (240, 240, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
