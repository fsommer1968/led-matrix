"""Der Kater jagt einem hellen Lichtfleck nach, der über den Schnee huscht und auf den Schneemann hüpft. Beim größten Sprung landet ihm der ganze Schneemannkopf auf den Ohren, und am Zaun kichert die Maus mit dem kleinen Spiegel in der Pfote."""
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import oval
from _gestalten import maus
from _stell import stell

NAME = "spiegelfleck"
TITEL = "Der Spiegelfleck"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE = (52, 92, 190), (134, 158, 222)
LICHT, LICHT_H = (255, 230, 90), (255, 252, 210)
LATTE, LATTE_D, WEISS_ = (190, 116, 60), (130, 74, 40), (250, 252, 255)
SM = 40                                                 # der Schneemann
# Weg des Lichtflecks (Bild, x, y); der Kater springt immer dorthin, wo er eben noch war
WEG = ((6, 10, 13), (30, 10, 13), (36, 22, 13), (58, 22, 13), (64, 8, 13), (86, 8, 13), (94, 28, 13), (112, 28, 13), (118, SM, 10), (128, SM, 3), (150, SM, 3))
SPRUENGE = ((30, 38, 10), (58, 66, 22), (86, 94, 8), (112, 122, 28))
ANLAUF, KRACH, ZEIGT, ENDE = 138, 150, 178, 244


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 12, 64, 1, WEISS_)
        b.rechteck(0, 13, 64, 3, SCHNEE)
        scheibe(b, 3, 1, 3, (255, 225, 80))             # die Sonne
        for x in range(52, 64, 4):                      # der Zaun
            b.rechteck(x, 6, 3, 7, LATTE)
            b.setze(x + 1, 5, LATTE)
        b.rechteck(51, 8, 13, 1, LATTE_D)


def fleck(f):
    for (t0, x0, y0), (t1, x1, y1) in zip(WEG, WEG[1:]):
        if t0 <= f < t1:
            p = weich(f, t0, t1)
            return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    return None if f < WEG[0][0] else WEG[-1][1:]


def kopf(bild, x, y):
    """Schneemannkopf mit Hut, unterste Zeile y."""
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 4, 5, 5, WEISS_)
    bild.rechteck(x - 3, y - 3, 7, 3, WEISS_)
    bild.setze(x - 2, y - 2, (30, 20, 50))
    bild.setze(x + 1, y - 2, (30, 20, 50))
    bild.rechteck(x - 4, y - 1, 4, 1, (255, 130, 30))
    bild.rechteck(x - 3, y - 5, 7, 1, (40, 30, 90))
    bild.rechteck(x - 2, y - 7, 5, 2, (40, 30, 90))
    bild.rechteck(x - 2, y - 6, 5, 1, (230, 50, 70))


def extra(bild, f, leer):
    # der Schneemann
    wackelt = (f // 2) % 2 if KRACH <= f < KRACH + 14 else 0
    oval(bild, SM + wackelt, 10.5, 5, 3.5, WEISS_)
    for y in (9, 11):
        bild.setze(SM + wackelt - 1, y, (40, 30, 90))
    if f < KRACH:
        kopf(bild, SM, 6)
    # der Lichtfleck
    o = fleck(f)
    zu_ende = f >= KRACH and f < ZEIGT
    if o and not zu_ende:
        x, y = o
        if f >= ZEIGT:                                  # tanzt der Maus zum Spaß weiter
            x, y = 30 + 5 * (1 if (f // 16) % 2 else -1) * 1.0, 14
        zitter = (f // 5) % 2
        if y > 11:
            oval(bild, x + zitter, 14, 3, 1, LICHT)
            bild.rechteck(round(x) - 1 + zitter, 14, 3, 1, LICHT_H)
        else:
            oval(bild, x, y, 2.4, 1.8, LICHT)
            bild.rechteck(round(x) - 1, round(y), 3, 1, LICHT_H)
    # der Kater
    kx, ky, links, haltung, k = 26, 14, True, "lauert", f // 7
    orte = [26] + [s[2] for s in SPRUENGE]
    for n, (t0, t1, ziel) in enumerate(SPRUENGE):
        if f >= t1:
            kx = ziel
        elif t0 <= f < t1:
            p = (f - t0) / (t1 - t0)
            kx, ky = bogen(p, orte[n], 14, ziel, 14, 5)
            haltung = "springt"
    if o:
        links = o[0] < kx if f < KRACH else True
    if any(t0 <= f < t1 for t0, t1, _ in SPRUENGE):
        n = next(i for i, (t0, t1, _) in enumerate(SPRUENGE) if t0 <= f < t1)
        links = SPRUENGE[n][2] < orte[n]
    if ANLAUF <= f < KRACH:                             # der große Sprung auf den Schneemann
        p = (f - ANLAUF) / (KRACH - ANLAUF)
        kx, ky = bogen(p, 28, 14, 36, 6, 2)
        haltung, links = "springt", False
    elif f >= KRACH:
        p = min(1, (f - KRACH) / 12)
        kx, ky = bogen(p, 36, 6, 24, 14, 2)
        haltung, links = ("springt" if p < 1 else "sitzt"), False
        if p >= 1 and f < ZEIGT and (f // 3) % 2:
            kx += 1
    stell(bild, "kater", kx, ky, haltung, k, links)
    if f >= KRACH:                                      # der Kopf fliegt hoch und stülpt sich über ihn
        q = min(1, (f - KRACH) / 20)
        x, y = bogen(q, SM, 6, 25, 11, 5)
        kopf(bild, x, max(4, y) if q < 1 else 11)
    if KRACH <= f < KRACH + 9:
        u = f - KRACH
        for s in (-1, 1):
            for v in (0, 2, 4):
                bild.setze(SM + s * (4 + u * 0.7), 4 + v - u * 0.3, WEISS_)
    # die Maus kommt hinter dem Zaun hervor
    if f >= ZEIGT:
        hoch = weich(f, ZEIGT, ZEIGT + 8)
        y = 9 - 4 * hoch - (huepft(f, 1, 5) if f > ZEIGT + 10 else 0)
        maus(bild, 58, y, f, True)
        for x in range(52, 64, 4):
            bild.rechteck(x, 6, 3, 7, LATTE)
            bild.setze(x + 1, 5, LATTE)
        bild.rechteck(51, 8, 13, 1, LATTE_D)
        if hoch >= 1:                                   # der Spiegel und sein Strahl
            bild.rechteck(51, 1, 3, 4, (190, 235, 255))
            bild.rechteck(51, 5, 3, 1, (255, 200, 60))
            if (f // 8) % 3:
                bild.setze(52, 2, WEISS_)
            if o:
                sx = 30 + 5 * (1 if (f // 16) % 2 else -1)
                for k in range(3, 14, 2):
                    p = k / 14
                    bild.setze(51 + (sx - 51) * p, 4 + 9 * p, LICHT)


bilder = szene("kammer", [], [eff("frage", KRACH + 14, 14, 14, 3), eff("ausruf", ZEIGT + 14, 14, 14, 3)], ende=ENDE, hinten=hinten, extra=extra)
