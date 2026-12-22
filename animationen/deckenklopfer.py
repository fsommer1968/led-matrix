"""Oben feiern die Mäuse und stampfen, unten will der Bär schlafen und klopft mit dem Besen an die Decke, doch die Mäuse halten das für den Takt und tanzen noch wilder. Da bricht die Decke durch, alle plumpsen auf seinen weichen Bauch, er brummt, dann lacht er, und nun hüpfen sie gemeinsam auf dem Bett."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import huepft
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "deckenklopfer"
TITEL = "Der Bär klopft an die Decke"
MODELL = "Opus 5.6"

OBEN, UNTEN, PUTZ, PUTZ_D = (150, 66, 110), (26, 34, 96), (244, 218, 176), (180, 134, 112)
KOPF = [".bb...bb.", ".bbbbbbb.", "bbkbbbkbb", "bbbnnnbbb", "bbbnknbbb", ".bbbbbbb."]
KF = {"b": (204, 118, 58), "n": (245, 205, 150), "k": (24, 14, 34), "w": (255, 255, 255), "m": (180, 40, 60)}
DECKE, DECKE_H = (90, 170, 255), (190, 225, 255)
BX = 40                                                 # Mitte des dicken Bauchs unter der Bettdecke
WACH, KLOPFT, WILD, RISS, BRICHT, BRUMMT, LACHT, ENDE = 34, 50, 92, 124, 142, 160, 178, 254
PLATZ = (31, 40, 49)


def hinten(bild, f, leer):
    n = 0 if f < BRICHT else round(15 * min(1, (f - BRICHT) / 5))
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 5, OBEN)
        b.rechteck(0, 5, 64, 1, PUTZ)
        b.rechteck(0, 6, 64, 1, PUTZ_D)
        b.rechteck(0, 7, 64, 9, UNTEN)
        b.rechteck(12, 14, 42, 1, (226, 150, 90))       # das Bett
        b.rechteck(12, 15, 1, 1, (226, 150, 90))
        b.rechteck(53, 15, 1, 1, (226, 150, 90))
        b.rechteck(12, 9, 1, 5, (226, 150, 90))
        b.rechteck(13, 12, 9, 2, (250, 250, 255))
    if n:
        bild.rechteck(BX - n, 5, 2 * n + 1, 1, OBEN)
        bild.rechteck(BX - n, 6, 2 * n + 1, 1, UNTEN)
        for s in (-1, 1):                               # die zackigen Ränder hängen herunter
            bild.setze(BX + s * n, 6, PUTZ)
            bild.setze(BX + s * n, 7, PUTZ_D)


def bauch(b, f, delle):
    """Der dicke Bauch unter der blauen Bettdecke."""
    atmet = 0.6 if f < WACH and (f // 16) % 2 else 0
    frei = KLOPFT - 8 <= f < BRICHT                     # hier hält er den Besen heraus
    for x in range(30 if frei else 22, 52):
        if x < 30:
            b.rechteck(x, 11, 1, 3, DECKE)
            b.setze(x, 11, DECKE_H)
        h = 5.4 - atmet - 1.4 * delle
        y = round(14 - h * max(0, 1 - ((x - BX) / 13) ** 2) ** 0.55)
        if y < 14:
            b.rechteck(x, y, 1, 14 - y, DECKE)
            b.setze(x, y, DECKE_H)


def extra(bild, f, leer):
    klopft = KLOPFT <= f < BRICHT - 2
    takt = 10 if f < WILD else 7
    schlag = klopft and f % takt < 3
    spring = [huepft(f + 6 * k, 5, 14) for k in range(3)] if f >= LACHT else [0, 0, 0]
    delle = 1 if f >= BRICHT + 8 and (f < BRICHT + 14 or f >= LACHT and min(spring) < 2) else 0
    bauch(bild, f, delle)
    # der Kopf auf dem Kissen
    z = list(KOPF)
    if f < WACH or f < BRICHT and zu(f, 50, 8):
        z[2] = "bbbbbbbbb"
    elif f < BRICHT:                                    # böser Blick
        z[1], z[2] = ".kbbbbbk.", "bbkbbbkbb"
    elif f < BRUMMT:                                    # große Augen
        z[1], z[2], z[4] = ".bwbbbwb.", "bbkbbbkbb", "bbbkkkbbb"
    elif f < LACHT:
        z[1], z[4] = ".kbbbbbk.", "bbbkkkbbb"
    else:
        z[2] = "bbbbbbbbb" if (f // 9) % 2 else z[2]
        z[4], z[5] = "bbmmmmmbb", ".bbmmmbb."
    mal(bild, 18, 13, z, KF)
    if f < WACH:                                        # er schläft
        u = f % 30
        if u < 22:
            for dx, dy in ((0, 0), (1, 0), (2, 0), (1, 1), (0, 2), (1, 2), (2, 2)):
                bild.setze(25 + u // 11 + dx, 7 + dy, (210, 220, 255))
    # der Besen stößt von unten an die Decke
    if KLOPFT - 8 <= f < BRICHT:
        yo = 7 if schlag else 8
        bild.rechteck(23, 11, 4, 2, KF["b"])            # die Tatze
        bild.rechteck(27, yo, 1, 13 - yo, (250, 190, 110))
        bild.rechteck(26, yo + 5, 3, 1, (240, 60, 70))
        bild.rechteck(25, yo + 6, 5, 1, (255, 205, 90))
        bild.setze(27, 11, KF["n"])
        if schlag:
            for dx, dy in ((-3, 8), (3, 8), (-2, 7), (2, 7)):
                bild.setze(27 + dx, dy, (255, 235, 120))
    # die Mäuse
    if f < BRICHT:
        for k, x in enumerate(PLATZ):
            t = 16 if f < KLOPFT else takt
            h = 1 if ((f % t) < t // 2) == (k % 2 == 0 or f >= KLOPFT) else 0
            x2 = x + (0 if f < WILD else 2 * math.sin(f * 0.35 + k))
            maus(bild, x2, 5 - h, f, links=(f // (14 if f < KLOPFT else 7) + k) % 2 == 1, versatz=9 * k)
        if f >= RISS:                                   # die Decke bekommt Risse
            for k in range(min(12, (f - RISS) // 2 + 2)):
                s = -1 if k % 2 else 1
                for q in (0, 1):
                    bild.setze(BX + s * ((k // 2 + 1) * 2 - q), 5 + (k // 2 + q) % 2, (90, 50, 70))
        if f % takt < 5 and f > 14:                     # es rieselt
            for k in range(2 if f < WILD else 4):
                bild.setze(PLATZ[k % 3] + 3 * k - 5, 7 + f % takt, PUTZ)
    else:
        u = f - BRICHT
        if u < 9:                                       # Brocken fallen mit
            for k in range(8):
                y = 6 + u * 0.7 + (k % 3)
                if y < 13:
                    bild.rechteck(BX - 12 + 3 * k, round(y), 2, 1, PUTZ)
        for k, x in enumerate((34, 40, 46)):
            if u < 8:
                p = u / 8
                xx, y = PLATZ[k] + (x - PLATZ[k]) * p, 5 + 4 * p * p
            elif f < LACHT:
                xx, y = x, 9 - round(3 * abs(math.sin((u - 8) * 0.35)) * math.exp(-(u - 8) / 14))
            else:
                xx, y = x, 9 + delle - spring[k]
            maus(bild, xx, max(4, y), f, versatz=9 * k, links=k == 2)
        if BRUMMT - 6 <= f < LACHT and (f // 5) % 2:    # er brummt
            for dx in (0, 2, 4):
                bild.setze(4 + dx, 9 + (dx // 2) % 2, (255, 120, 90))
        if f >= LACHT + 6:
            herz(bild, 6, 8 + (f // 10) % 2)
    # Musik
    for x, c in ((8, (255, 235, 120)), (57, (120, 230, 255))):
        y = (f // takt) % 2
        bild.rechteck(x + 1, y, 1, 4, c)
        bild.setze(x + 2, y, c)
        bild.setze(x, y + 3, c)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
