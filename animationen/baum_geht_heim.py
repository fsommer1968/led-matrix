"""Weihnachten ist vorbei, und der kleine Christbaum legt eine Kugel nach der anderen in die Schachtel der Maus und hüpft zurück in den Wald zu den großen Tannen. Dort ist es dunkel, da leuchtet auf einmal sein rotes Lämpchen, denn das hat er behalten. Die großen staunen, und bald leuchtet auf jeder Tanne ein Licht."""
import math

from szene import szene
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _krimskrams import himmelsfarbe
from _raffen import gerafft
from _spielkiste import baeumchen, ball
from _schwenk import Blick
from _stell import mischen, zu

NAME = "baum_geht_heim"
TITEL = "Der kleine Baum geht heim"
MODELL = "Opus 5.6"

HIMMEL = [(110, 156, 226), (74, 70, 160), (10, 14, 58)]
GROSS = [".....g.....", "....ggg....", "....ggg....", "...ggggg...", "..ggggggg..", "...ggggg...", "..ggggggg..", ".ggggggggg.", "..ggggggg..", ".ggggggggg.", "ggggggggggg", ".....s.....", ".....s....."]
KUGELN = ((240, 50, 70), (255, 200, 50), (70, 150, 255))
AMBAUM = ((-4, 0), (4, 0), (0, 0))                   # Plätze der Kugeln am kleinen Baum
WALD = (66, 81, 101, 117)                                # Bühnenspalten der großen Tannen, dazwischen ist sein Platz
PLATZ = 91
LICHTER = ((255, 220, 70), (90, 210, 255), (255, 130, 210), (120, 240, 120))
AB, TAKT, WINKT, GEHT, DA, DUNKEL, LAMPE, STAUNEN, ALLE, ENDE = 26, 20, 90, 104, 160, 158, 190, 200, 214, 284


def nacht_(f):
    """0 = Tag, 1 = Nacht; ganz am Ende dämmert der Morgen."""
    return weich(f, GEHT + 20, DUNKEL + 12) - weich(f, ENDE - 34, ENDE - 8)


def hinten(bild, f, leer):
    p = nacht_(f)
    leer.rechteck(0, 0, 64, 14, HIMMEL[0])
    bild.rechteck(0, 0, 64, 14, himmelsfarbe(HIMMEL, p))
    q = round(p * 6) / 6
    for b, c in ((leer, 0), (bild, q)):
        b.rechteck(0, 14, 64, 1, mischen((240, 244, 255), (110, 124, 190), c))
        b.rechteck(0, 15, 64, 1, mischen((160, 176, 228), (64, 76, 146), c))


def grosse(b, x, f, n, p, wach, licht):
    """Große Tanne mit Augen; p = wie dunkel es ist."""
    c = mischen((20, 128, 92), (34, 108, 128), round(p * 5) / 5)
    mal(b, x + 0.5, 13, GROSS, {"g": c, "s": (120, 80, 90)})
    if wach:
        for s in (-1, 1):
            if zu(f, 50, 9 + 11 * n):
                b.rechteck(x + (1 if s > 0 else -2), 8, 2, 1, (14, 30, 60))
            else:
                b.rechteck(x + (1 if s > 0 else -2), 7, 2, 2, (255, 255, 255))
                b.setze(x + (1 if s > 0 else -2) + (x < PLATZ), 8, (14, 16, 50))      # sie schauen zum kleinen hin
    else:
        for s in (-1, 1):
            b.rechteck(x + (1 if s > 0 else -2), 8, 2, 1, (14, 40, 70))
    if licht:
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            b.setze(x + dx, 1 + dy, LICHTER[n] if (dx, dy) != (0, 0) else (255, 255, 240))
        for k, (dx, dy) in enumerate(((0, 4), (-3, 11), (3, 11), (0, 10))):
            if (f // 10 + k + n) % 3:
                b.setze(x + dx, dy, LICHTER[(n + k + 1) % 4])


def extra(bild, f, leer):
    kam = 60 * weich(f, GEHT + 8, DA - 4)
    b = Blick(bild, kam)
    p = nacht_(f)
    for n, x in enumerate(WALD):
        t = ALLE + 10 * (1 if n == 1 else 2 if n == 2 else 3 if n == 0 else 4)
        grosse(b, x, f, n, p, f >= STAUNEN + 3 * n, f >= t)
    # die Maus und ihre Schachtel
    sx = 13
    winkt = WINKT <= f < DA - 10
    maus(b, 5, 13 - (1 if winkt and (f // 6) % 2 else 0), f, schal=(255, 90, 110))
    b.rechteck(sx - 3, 10, 8, 4, (214, 120, 70))
    b.rechteck(sx - 3, 10, 8, 1, (255, 180, 100))
    drin = [k for k in range(3) if f >= AB + TAKT * k + 14]
    for k in drin:                                      # die Kugeln schauen oben heraus
        b.rechteck(sx - 3 + 3 * k, 8, 2, 1, KUGELN[k])
        b.rechteck(sx - 3 + 3 * k - (k == 2), 9, 3, 1, KUGELN[k])
    # der kleine Baum
    if f < GEHT:
        x, hop = 30, 0
    else:
        u = min(1, (f - GEHT) / (DA - GEHT))
        x = 30 + (PLATZ - 30) * u
        hop = 3 * abs(math.sin(u * math.pi * 7))
    y = 13 - round(hop)
    froh = f >= ALLE
    baeumchen(b, x, y, f, augen=True, froh=froh or winkt and f < GEHT)
    for k, (dx, dy) in enumerate(AMBAUM):
        u = (f - AB - TAKT * k) / 14
        if u < 0:
            ball(b, x + dx, y + dy, KUGELN[k])
        elif u < 1:
            if k:                                  # diese rollt unten am Stamm vorbei und hüpft dann hinein
                bx = x + dx + (sx - 1 + 2 * k - x - dx) * u
                by = 13 - 4.5 * max(0, (u - 0.6) / 0.4) ** 0.6
            else:
                bx, by = bogen(u, x + dx, y + dy, sx - 1 + 2 * k, 9, 2)
            ball(b, bx, by, KUGELN[k])
    if f < LAMPE:                                       # das kleine Lämpchen an der Spitze ist noch aus
        b.setze(x, y - 10, (190, 40, 60))
    if f >= LAMPE:                                      # sein rotes Lämpchen
        an = f >= LAMPE + 8 or (f // 2) % 2
        if an:
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                b.setze(x + dx, y - 10 + dy, (255, 50, 60) if (dx, dy) != (0, 0) else (255, 210, 200))
            if (f // 8) % 2:
                for dx, dy in ((3, -10), (-3, -10), (2, -12), (-2, -12)):
                    b.setze(x + dx, y + dy, (255, 120, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
