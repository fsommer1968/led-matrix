"""Der Wichtel kommt mit dem Einpacken nicht nach, da hilft der Krake und wickelt mit allen Armen zugleich Paket um Paket ein. Am Ende sind alle fertig, nur seine eigenen Arme sind zu einer großen Schleife verknotet."""
import math

from szene import eff, szene
from _buehne import weich
from _stell import stell, zimmer, zu

NAME = "krakenschleife"
TITEL = "Die Krakenschleife"
MODELL = "Opus 5.6"

WAND = (18, 70, 66)
K = {"p": (235, 90, 200), "d": (160, 40, 140), "h": (255, 170, 235), "w": (255, 255, 255), "k": (12, 10, 30)}
KOPF = [
    "...pppppppp...",
    "..phhpppppppp.",
    ".phhpppppppppp",
    ".phppppppppppp",
    ".ppwwwppwwwppp",
    ".ppwwwppwwwppp",
    ".ppwwwppwwwppp",
    ".pppppppppppp.",
    "..pppppppppp..",
]
# (x links, y unten, Papier, Band) der Pakete
PAKETE = [(9, 13, (230, 40, 50), (255, 220, 80)), (48, 13, (50, 110, 240), (255, 255, 255)), (9, 7, (250, 180, 30), (220, 30, 60)), (48, 7, (60, 190, 80), (255, 230, 90))]
KARTON, KARTON_D = (205, 170, 130), (150, 110, 80)
MX = 32
KOMMT, DA, PACKT, FERTIG, ZIEHT, SCHAUT, LACHT, ENDE = 26, 50, 58, 132, 140, 160, 174, 212


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (170, 90, 30), (110, 54, 16))


def paket(bild, n, f):
    x, y, papier, band = PAKETE[n]
    t = PACKT + 18 * n
    fertig = f >= t + 16
    arbeitet = t <= f < t + 16
    dy = (f // 2) % 2 if arbeitet else 0
    if not fertig and not (arbeitet and (f - t) // 3 % 2):
        bild.rechteck(x, y - 5 - dy, 8, 6, KARTON)
        bild.rechteck(x, y - 5 - dy, 8, 1, KARTON_D)
        bild.rechteck(x + 3, y - 5 - dy, 2, 3, KARTON_D)
        return
    bild.rechteck(x, y - 4 - dy, 8, 5, papier)
    bild.rechteck(x + 3, y - 4 - dy, 2, 5, band)
    bild.rechteck(x, y - 2 - dy, 8, 1, band)
    if fertig:
        for dx, hy in ((1, 5), (2, 5), (3, 5), (4, 5), (5, 5), (6, 5)) if n < 2 else ((1, 6), (2, 6), (5, 6), (6, 6), (3, 5), (4, 5), (1, 5), (6, 5)):
            bild.setze(x + dx, y - hy, band)


def arm(bild, x0, y0, x1, y1, bauch, f, n):
    """Ein Fangarm als Bogen, zwei Pixel dick, mit wippender Spitze."""
    f = f // 3 * 3
    weite = max(4, round(abs(x1 - x0) + abs(y1 - y0)))
    for k in range(weite + 1):
        p = k / weite
        x = x0 + (x1 - x0) * p
        y = y0 + (y1 - y0) * p + bauch * math.sin(math.pi * p) + (0.8 * math.sin(f * 0.5 + n * 2 + p * 5) if f < FERTIG else 0) * p
        bild.rechteck(round(x), round(y), 2, 2, K["p"] if (k // 2) % 3 else K["d"])


def schleife(bild, x, p):
    """Die verknoteten Arme: zwei Schlaufen, ein Knoten, zwei Enden; p = 0 locker bis 1 festgezogen."""
    for k in range(5):                                  # die Enden mit den Spitzen
        for s in (-1, 1):
            bild.rechteck(x + s * (2 + k) - 1, 11 + (k + 1) // 2, 2, 2, K["d"] if k % 2 else K["p"])
    for s in (-1, 1):
        for k, h in enumerate((1, 1, 2, 2, 3, 3, 4, 4, 4, 3, 2)):
            if p < 0.5:
                h = max(1, h - 1)
            sx = x + s * (2 + k) - (1 if s < 0 else 0)
            bild.rechteck(sx, 9 - h, 1, 2 * h + 1, K["d"] if 2 < k < 9 else K["p"])
            bild.setze(sx, 9 - h, K["p"])
            bild.setze(sx, 9 + h, K["p"])
            if k in (4, 7):                             # Saugnäpfe
                bild.setze(sx, 9, K["h"])
    bild.rechteck(x - 2, 7, 4, 5, K["h"])
    bild.rechteck(x - 1, 8, 2, 3, K["d"])


def krake(bild, f):
    if f < KOMMT:
        return
    x = MX + round(38 * (1 - weich(f, KOMMT, DA)))
    if f < DA:                                          # er schwebt heran, die Arme schlenkern
        y = round(1 + math.sin(f * 0.4))
        for n in range(5):
            arm(bild, x - 6 + 3 * n, y + 8, x - 9 + 5 * n, 12, 0.5, f, n)
    elif f < FERTIG:
        y = 1 + (f // 4) % 2 if f >= PACKT else 1
        n = min(3, max(0, (f - PACKT) // 18))
        for a in (-5, -1, 3):                           # Standarme
            arm(bild, x + a, 9, x + a + (a + 1) // 2, 12, 0, 0, a)
        for q in (0, 1, 2, 3):
            px, py, _a, _b = PAKETE[q]
            links = px < MX
            sx = x - 5 if links else x + 4
            tx = px + 8 if links else px - 2
            w = f // 3 * 3 * 0.7 + q * 1.7
            if q == n and f >= PACKT:
                arm(bild, sx, 7, tx + round(1.2 * math.cos(w)), py - 3 + round(2.5 * math.sin(w)), -2, f, q)
            else:
                arm(bild, sx, 8, tx + (-1 if links else 1) + (4 if links else -4), py - 1 + round(math.sin(w)), -1 if q > 1 else 1, f, q)
    else:
        y = 0
        if f < ZIEHT:
            p = 0
        else:
            p = weich(f, ZIEHT, ZIEHT + 8)
        ruck = (f // 2) % 2 if ZIEHT <= f < SCHAUT - 6 or SCHAUT + 6 <= f < LACHT and (f // 8) % 2 else 0
        x += ruck
        schleife(bild, x, p)
    bild.figur(x - 7, y if f < FERTIG else y - 1, KOPF, K)
    ky = y if f < FERTIG else y - 1
    # Augen und Mund
    for ax in (x - 4, x + 1):
        if zu(f) or f >= LACHT + 4 and (f // 9) % 2:
            bild.rechteck(ax, ky + 4, 3, 2, K["p"])
            bild.rechteck(ax, ky + 6, 3, 1, K["k"])
        elif f >= SCHAUT - 4:
            bild.rechteck(ax + 1, ky + 5, 1, 2, K["k"])     # er schaut an sich hinunter
        elif f >= PACKT and f < FERTIG:
            n = min(3, (f - PACKT) // 18)
            bild.rechteck(ax + (0 if PAKETE[n][0] < MX else 2), ky + (5 if n < 2 else 4), 1, 2, K["k"])
        else:
            bild.rechteck(ax, ky + 5, 1, 2, K["k"])


def wichtel(bild, f):
    x = 4
    if f < DA:                                          # hektisch, er schafft es einfach nicht
        x += (f // 3) % 2
        haltung = "jubelt" if (f // 6) % 2 else "steht"
        if (f // 5) % 3 == 0 and f < KOMMT + 6:
            bild.setze(1, 4, (150, 210, 255))
            bild.setze(7, 5, (150, 210, 255))
    elif f < SCHAUT:
        haltung = "steht"
    else:
        haltung = "jubelt"
        x += (f // 3) % 2 if f < LACHT + 20 else 0
    y = 13 - (1 if f >= LACHT and (f // 6) % 2 else 0)
    stell(bild, "wichtel", x, y, haltung, f // 5)


def extra(bild, f, leer):
    for n in range(4):
        paket(bild, n, f)
    krake(bild, f)
    wichtel(bild, f)


bilder = szene("kammer", [], [eff("ausruf", KOMMT + 4, 14, 26, 3), eff("ausruf", SCHAUT, 14, 43, 1), eff("herz", LACHT + 8, 28, 22, 2)], ende=ENDE, hinten=hinten, extra=extra)
