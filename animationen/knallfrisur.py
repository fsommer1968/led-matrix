"""Bei jedem Knall steht dem weißen Schaf die Wolle anders vom Kopf ab, erst als roter Kamm, dann als blaue Stacheln, dann als riesige bunte Kugel. Beim letzten Knall ist es kahl und lacht, denn die bunte Kugel sitzt jetzt auf der Maus."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, scheibe
from _figurinen import bogen
from _form import bunt, mal
from _gestalten import maus
from _stell import bluete

NAME = "knallfrisur"
TITEL = "Die Knallfrisur"
MODELL = "Opus 5.6"

HIMMEL = (16, 24, 96)
WOLLE, WOLLE_D, FELL, FELL_D = (250, 250, 255), (180, 194, 236), (142, 120, 156), (108, 88, 126)
SX, MX = 20, 42
KNALL = (28, 64, 100, 142)
FARBEN = ((255, 60, 80), (90, 170, 255), (255, 210, 70), (225, 120, 255))
ORTE = ((56, 4), (52, 5), (57, 4), (54, 5))
ENDE = 212
GESICHT = ["....ffffffff....", "...ffffffffff...", "dddfwkffffwkfddd", "dpddwkffffwkddpd", ".dd.ffffffff.dd.", "....ffnffnff....", ".....ffnnff.....", ".....ffffff....."]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 2), (38, 1), (62, 8)):
            b.setze(x, y, (180, 190, 240))
    for t, (x, y), c in zip(KNALL, ORTE, FARBEN):
        u = f - t + 14
        if 0 <= u < 14:
            h = round(13 - (13 - y) * u / 14)
            for k, q in enumerate(((255, 255, 255), (255, 200, 60), (190, 100, 20))):
                if h + k < 14:
                    bild.setze(x, h + k, q)
        bluete(bild, f, t, x, y, c, HIMMEL, 5)


def bunte_kugel(bild, x, y, r):
    scheibe(bild, x, y, r, bunt(1))
    for k, q in enumerate((r - 1.6, r - 3.2, r - 4.8)):
        if q > 0:
            scheibe(bild, x, y, q, ((90, 170, 255), (255, 80, 150), (120, 235, 120))[k])


def frisur(bild, f, y):
    """Die Wolle über der Stirn, y = Zeile des Scheitels."""
    n = sum(f >= t for t in KNALL)
    u = f - KNALL[n - 1] if n else 99
    wuchs = min(1, (u + 1) / 4)                         # schießt in vier Bildern hoch
    if n == 0:                                          # dicke weiße Locken rund um den Kopf
        for dx, dy in ((-7, 5), (7, 5), (-7, 2), (7, 2), (-5, -1), (5, -1), (-2, -3), (2, -3), (0, -1)):
            scheibe(bild, SX + 0.5 + dx, y + dy, 2, WOLLE)
        for dx, dy in ((-7, 4), (7, 4), (-5, 0), (5, 0), (-2, -2), (2, -2)):
            bild.rechteck(round(SX + 0.5 + dx), y + dy, 2, 1, WOLLE_D)
    elif n == 1:                                        # roter Hahnenkamm
        h = round(6 * wuchs)
        bild.rechteck(SX - 1, y - h, 4, h + 1, FARBEN[0])
        bild.rechteck(SX, y - h - 1, 2, 1, FARBEN[0])
        for k in range(0, h, 2):
            bild.rechteck(SX - 1, y - k, 1, 1, (255, 150, 60))
    elif n == 2:                                        # blaue Stacheln
        for k in range(7):
            w = math.pi * (0.06 + 0.88 * k / 6)
            for q in range(round((8 if k % 2 == 0 else 6.5) * wuchs)):
                bx, by = SX + 0.5 + (4 + q) * math.cos(w), y + 2 - (2 + q * 0.9) * math.sin(w)
                bild.rechteck(round(bx), round(by), 2 if q < 4 else 1, 1, FARBEN[1] if q < 5 else (210, 240, 255))
    elif n == 3:                                        # die riesige bunte Kugel
        bunte_kugel(bild, SX + 0.5, y + 1, 8.5 * wuchs)
    return n, u


def extra(bild, f, leer):
    n = sum(f >= t for t in KNALL)
    u = f - KNALL[n - 1] if n else 99
    erschrickt = u < 14
    y = 6 - (1 if u < 6 else 0)
    if n == 4 and u > 26:
        y -= (f // 6) % 2 if (f // 24) % 2 else 0
    frisur(bild, f, y)
    # Körper und Gesicht
    for k in range(7):                                  # wolliger Körper
        scheibe(bild, SX - 8.5 + 3 * k, 14.5 - (1 if k % 2 else 0), 2, WOLLE)
    for k in range(3):
        bild.rechteck(SX - 6 + 5 * k, 15, 2, 1, WOLLE_D)
    z = list(GESICHT)
    lacht = n == 4 and u > 22
    if lacht or f % 50 < 3 and not erschrickt:
        z[2], z[3] = "dddffffffffffddd", "dpddkkffffkkddpd"
    if erschrickt:
        z[1] = "...fwwffffwwf..."
        z[2], z[3] = "dddfwkffffwkfddd", "dpddwwffffwwddpd"
    schielt = 10 <= f < 24 or n in (1, 2, 3) and u > 16 and (u // 10) % 2
    if schielt and not lacht:                           # schielt zum Spiegel hinüber
        z[2], z[3] = "dddfwwffffwwfddd", "dpddwkffffwkddpd"
    if lacht or erschrickt:
        z[6] = ".....fkkkkf....."
        z[7] = ".....ffrrff....."
    mal(bild, SX + 0.5, y + 7, z, {"f": FELL, "d": FELL_D, "p": (255, 150, 170), "w": (255, 255, 255), "k": (24, 14, 40), "n": (60, 40, 80), "r": (255, 100, 120)})
    if n == 4:                                          # kahl, nur ein Haar steht noch
        bild.setze(SX, y - 1, WOLLE)
        bild.setze(SX + 1, y - 2, WOLLE)
        if (f // 9) % 3 == 0:                           # die Glatze blitzt
            bild.rechteck(SX - 3, y, 2, 1, (255, 255, 255))
    # die Maus mit dem Spiegel
    hoch = 0
    if n and 14 <= u < 40 or n == 4:
        hoch = huepft(f, 2, 7)
    if n < 4 or u < 22:
        maus(bild, MX, 13 - hoch, f, True)
        zeigt = n and n < 4 and u >= 12
        if n < 4:
            hy = 8 - hoch if zeigt else 10 - hoch
            bild.rechteck(MX - 6, hy - 3, 4, 5, (255, 200, 70))
            bild.rechteck(MX - 5, hy - 2, 2, 3, (190, 235, 255) if not zeigt else (FARBEN[0], FARBEN[1], (255, 150, 90))[n - 1])
            bild.rechteck(MX - 5, hy + 2, 1, 2, (255, 200, 70))
        else:                                           # die Perücke fliegt zu ihr hinüber
            p = min(1, u / 18)
            px, py = bogen(p, SX + 2, 0, MX, 6, 2)
            bunte_kugel(bild, px, py, 8 - 2.6 * p)
    else:
        maus(bild, MX, 13 - hoch, f, True)
        bunte_kugel(bild, MX, 5 - hoch, 5.2)
        maus_unten(bild, 13 - hoch, f)


def maus_unten(bild, y, f):
    """Unter der bunten Kugel schaut das Gesicht der Maus hervor."""
    maus(bild, MX, y, f, True)
    for x in range(MX - 4, MX + 5):
        for yy in range(y - 4, y - 2):
            if math.hypot(x - MX, yy - (y - 8)) <= 5.4:
                bild.setze(x, yy, bunt(1))


bilder = szene("kammer", [], [eff("ausruf", KNALL[0] + 2, 12, 34, 1), eff("ausruf", KNALL[1] + 2, 12, 36, 1), eff("herz", KNALL[3] + 36, 30, 31, 4)], ende=ENDE, hinten=hinten, extra=extra)
