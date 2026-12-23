"""Am Himmel ist kein einziger Stern, da setzt sich die Maus an die Nähmaschine und näht lauter goldene Sterne auf ein langes blaues Tuch, der Bär zieht es Stück für Stück heraus. Dann werfen sie es hoch, es deckt den ganzen Himmel zu, und als Mond bekommt es noch einen dicken goldenen Knopf."""
import math

from szene import szene
from _beiwerk import baer, herz
from _buehne import draussen, scheibe, weich
from _figurinen import bogen
from _form import mal, strich
from _gestalten import huepft, maus
from _raffen import gerafft

NAME = "naehmaschine"
TITEL = "Der genähte Himmel"
MODELL = "Opus 5.6"

TUCH, TUCH_H = (34, 62, 176), (70, 110, 226)
MASCHINE = ["....rr........", "...bbbbbbbbbbb", "yyybbbbbbbbbbb", "ydybbyyb...bbb", "yyybbbbb...bbb", "...bbbb.......", "...bbbb.......", "..bbbbbbbbbbbb", "dddddddddddddd"]
MF = {"b": (30, 180, 190), "y": (255, 140, 180), "r": (255, 90, 130), "d": (16, 110, 140)}
MX, NADEL, BX = 16, 21, 56                              # Maschine (9 bis 22), Nadel, Bär
NAEHT, STICHE, TAKT = 18, 5, 18
FERTIG = NAEHT + STICHE * TAKT                          # 108
WIRFT, DECKT, KNOPF, HAENGT, ENDE = 124, 156, 172, 188, 254
HIMMEL = ((3, 2), (14, 1), (24, 2), (28, 9), (45, 10), (48, 1))
MOND = (36, 5)


def tuch(f):
    """Ränder des Tuchs (links, rechts, oben, unten), wenn es hinauffliegt und sich über den Himmel breitet."""
    q, h = weich(f, WIRFT + 8, DECKT), weich(f, WIRFT, WIRFT + 14)
    y0 = 10 - 8 * h - 2 * q
    return 23 * (1 - q), 48 + 15 * q, y0, y0 + 2 + 11 * q


def weht(f, x):
    return 1.3 * math.sin(x * 0.35 + f * 0.4) * weich(f, WIRFT, WIRFT + 8) * (1 - weich(f, DECKT - 12, DECKT))


def hinten(bild, f, leer):
    draussen(bild, leer)
    if f >= WIRFT:                                      # das Tuch deckt den Himmel zu
        x0, x1, y0, y1 = tuch(f)
        for x in range(round(x0), round(x1) + 1):
            a, e = max(0, round(y0 + weht(f, x))), min(13, round(y1 + weht(f, x)))
            bild.rechteck(x, a, 1, e - a + 1, TUCH)


def sternlein(b, x, y, hell=True):
    x, y = round(x), round(y)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        b.setze(x + dx, y + dy, (255, 222, 80) if hell or (dx, dy) == (0, 0) else (214, 160, 60))


def extra(bild, f, leer):
    naeht = NAEHT <= f < FERTIG
    froh = f >= HAENGT + 6
    s = 5 * min(STICHE, max(0, (f - NAEHT) / TAKT))     # so weit ist das Tuch schon gezogen
    # der Bär zieht das Tuch
    zug = (f // 5) % 2 if naeht and f > NAEHT + 20 else 0
    wirft = WIRFT - 8 <= f < DECKT
    baer(bild, BX, 13 - (huepft(f, 2, 9) if froh else 1 if wirft and f < WIRFT + 6 else 0), f, froh=froh)
    if wirft and f < DECKT - 6:                         # er wirft es mit beiden Armen hoch
        h = weich(f, WIRFT - 4, WIRFT + 6)
        for s in (-1, 1):
            strich(bild, [(BX + 4 * s - (s < 0), 9), (BX + 6 * s - (s < 0), 9 - 6 * h)], (222, 142, 74), 2)
    # Tuch mit Sternen, solange es noch an der Maschine hängt
    if f < WIRFT:
        lang = 1 + min(25, round(s))
        ende = 23 + lang
        bild.rechteck(23, 10, lang, 3, TUCH)
        bild.rechteck(23, 13, lang, 1, TUCH_H)
        for k in range(STICHE + 1):
            x = 24 + s - 5 * k - 1
            if x >= 23 and f >= NAEHT + TAKT * k:
                sternlein(bild, x, 11)
        if ende >= 40:                                  # Pfote am Tuch
            strich(bild, [(BX - 5, 9), (max(ende - 1, BX - 7) - zug, 10)], (176, 102, 46), 2)
    else:                                               # die Sterne fliegen mit dem Tuch hinauf
        x0, x1, y0, y1 = tuch(f)
        q = weich(f, WIRFT + 8, DECKT)
        for k, (zx, zy) in enumerate(HIMMEL):           # Orte auf dem Tuch: erst in einer Reihe, dann verstreut
            u, v = (5 * k + 0.5) / 25, 0.5
            u, v = u + (zx / 63 - u) * q, v + (zy / 13 - v) * q
            x = x0 + (x1 - x0) * u
            y = y0 + (y1 - y0) * v + weht(f, x)
            sternlein(bild, x, max(1, y), hell=q < 1 or (f // 12 + k) % 4 != 0)
    # die Nähmaschine
    mal(bild, MX, 13, MASCHINE, MF)
    tief = (f // 2) % 2 if naeht else 0
    bild.rechteck(NADEL, 10 + tief, 1, 2, (240, 246, 255))
    if naeht:                                           # das Handrad dreht sich
        for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))[(f // 2) % 4:][:1]:
            bild.setze(10 + dx, 8 + dy, (255, 255, 255))
    # der Knopf als Mond
    if f >= KNOPF:
        p = min(1, (f - KNOPF) / (HAENGT - KNOPF))
        x, y = bogen(p, 9, 4, *MOND, -0.8)
        r = 2.3 if p < 0.6 else 3.3                     # ganze Halbmesser, damit er rund bleibt
        x, y = round(x), round(max(r, y))
        scheibe(bild, x, y, r, (255, 206, 60))
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            bild.setze(x + dx, y + dy, (170, 90, 20))
        if p >= 1:
            for k in range(8):                          # er strahlt
                w = k * math.pi / 4
                if (f // 8 + k) % 2:
                    bild.setze(x + 5.4 * math.cos(w), y + 5.4 * math.sin(w), (255, 236, 150))
    # die Maus an der Maschine
    hops = huepft(f, 2, 8) if froh else huepft(f, 1, 4) if naeht else 0
    if KNOPF - 6 <= f < KNOPF + 6:
        hops = 2
    if KNOPF - 14 <= f < KNOPF:
        scheibe(bild, 9, 5 - (1 if f >= KNOPF - 6 else 0), 2.3, (255, 206, 60))
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            bild.setze(9 + dx, 5 + dy - (1 if f >= KNOPF - 6 else 0), (170, 90, 20))
    maus(bild, 6, 13 - hops, f, zu_=froh and (f // 9) % 2)
    if f >= HAENGT + 12:
        herz(bild, 44, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
