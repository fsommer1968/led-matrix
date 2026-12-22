"""Die Maus versteckt sich unter einem von drei Partyhüten, und die Hüte tauschen immer schneller die Plätze. Der Kater hebt einen nach dem anderen hoch, doch alle sind leer, denn die Maus ist längst heimlich unter den Hut auf seinem eigenen Kopf geschlüpft."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen
from _gestalten import maus
from _raffen import gerafft
from _stell import stell, zimmer

NAME = "huetchenspiel"
TITEL = "Das Hütchenspiel"
MODELL = "Opus 5.6"

WAND = (36, 34, 112)
HUTE = (((240, 50, 80), (255, 215, 70)), ((50, 140, 250), (255, 255, 255)), ((60, 200, 100), (255, 130, 210)))
KATERHUT = ((190, 90, 250), (255, 225, 80))
PLATZ = (24, 39, 54)
KX = 5                                                  # Platz des Katers
SCHLUEPFT, TAUSCH0 = 14, 40
TAUSCHE = ((40, 54, 1, 2), (55, 68, 0, 1), (69, 80, 1, 2), (81, 91, 0, 2), (92, 101, 0, 1))
SCHLEICHT, OBEN, SUCHT, TAKT, ZEIGT, ENDE = 106, 138, 146, 21, 216, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 84, 44), dunkel=(90, 46, 26))
    for b in (bild, leer):                              # Lampions
        for x, c in ((22, (255, 90, 110)), (36, (255, 220, 80)), (50, (100, 220, 140))):
            b.rechteck(x, 0, 3, 2, c)


def spitzhut(bild, x, y, farben):
    """Großer Partyhut, 11 breit und 8 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    a, b = farben
    for k, h in enumerate((5, 4, 4, 3, 2, 2, 1)):
        bild.rechteck(x - h, y - k, 2 * h + 1, 1, b if k in (1, 4) else a)
    bild.rechteck(x - 1, y - 7, 3, 1, (255, 255, 255))


def kleinhut(bild, x, y):
    """Der Hut des Katers, 5 breit und 3 hoch."""
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y, 5, 1, KATERHUT[0])
    bild.rechteck(x - 1, y - 1, 3, 1, KATERHUT[1])
    bild.setze(x, y - 2, KATERHUT[0])


def lage(f):
    """Wo steht welcher Hut? Liste (x, y, Nummer, Tiefe)."""
    wo = [0, 1, 2]                                      # wo[Hut] = Platz
    ort = None
    for t0, t1, a, b in TAUSCHE:
        ha, hb = wo.index(a), wo.index(b)
        if t0 <= f < t1:
            p = weich(f, t0, t1)
            ort = {}
            for h, von, nach, tiefe in ((ha, a, b, 1), (hb, b, a, -1)):
                ort[h] = (PLATZ[von] + (PLATZ[nach] - PLATZ[von]) * p, 13 - (0 if tiefe > 0 else 3 * math.sin(math.pi * p)), h, tiefe)
            for h in range(3):
                if h not in ort:
                    ort[h] = (PLATZ[wo[h]], 13, h, 0)
            break
        if f >= t1:
            wo[ha], wo[hb] = b, a
    if ort is None:
        ort = {h: (PLATZ[wo[h]], 13, h, 0) for h in range(3)}
    return ort


def extra(bild, f, leer):
    hute = lage(f)
    nach_platz = {round((x - PLATZ[0]) / 15): h for h, (x, _, _, _) in hute.items()} if f >= SCHLEICHT else {}
    # der Kater
    gang = 0
    for n in range(3):
        t = SUCHT + TAKT * n
        gang += (8 if n == 0 else 15) * weich(f, t, t + 7)
    kx = KX + gang
    laeuft = any(SUCHT + TAKT * n <= f < SUCHT + TAKT * n + 7 for n in range(3))
    schaut_weg = SCHLEICHT - 2 <= f < OBEN + 4
    # die Maus: schlüpft unter den Hut, schleicht später hinter dem Kater hinauf
    if f < SCHLUEPFT + 22:
        p = weich(f, 2, SCHLUEPFT + 14)
        maus(bild, 70 - (70 - PLATZ[1]) * p if p < 1 else PLATZ[1], 13 - ((f // 3) % 2 if p < 1 else 0), f, True)
    elif SCHLEICHT <= f < OBEN:
        if f < SCHLEICHT + 20:
            p = weich(f, SCHLEICHT, SCHLEICHT + 20)
            maus(bild, PLATZ[0] - (PLATZ[0] - 11) * p, 13 - (f // 3) % 2, f, True)
        else:
            x, y = bogen((f - SCHLEICHT - 20) / 12, 11, 13, KX - 1, 8, 2)
            maus(bild, x, max(4, y), f, True)
    # die drei Hüte, der hintere zuerst
    for h, (x, y, _, tiefe) in sorted(hute.items(), key=lambda e: e[1][3]):
        hoch = 0
        if h == 1 and f < TAUSCH0:                      # lüpft sich für die Maus
            hoch = 6 * (weich(f, SCHLUEPFT, SCHLUEPFT + 8) - weich(f, SCHLUEPFT + 16, SCHLUEPFT + 24))
        platz = round((x - PLATZ[0]) / 15)
        if f >= SCHLEICHT and platz == 0:
            hoch = 5 * (weich(f, SCHLEICHT - 4, SCHLEICHT + 2) - weich(f, SCHLEICHT + 10, SCHLEICHT + 16))
        if f >= SUCHT:                                  # hochgehoben, leer, weggeworfen
            t = SUCHT + TAKT * platz + 7
            if f >= t:
                hoch = 6 * weich(f, t, t + 4)
                if f >= t + 9:
                    q = (f - t - 9) / 9
                    if q >= 1:
                        continue
                    hoch += 12 * q
                    x += 10 * q
        spitzhut(bild, x, y - round(hoch), HUTE[h])
    # Kater und sein Hut
    if laeuft:
        stell(bild, "kater", kx + 1, 13, "geht", (f // 3) % 2)
        hut_x, hut_y = kx + 5, 6
    elif schaut_weg:
        stell(bild, "kater", kx, 13, "sitzt", (f // 9) % 2, links=True)
        hut_x, hut_y = kx - 3, 6
    else:
        stell(bild, "kater", kx, 13, "sitzt", (f // 9) % 2)
        hut_x, hut_y = kx + 2, 6
    if OBEN - 8 <= f < OBEN:                            # der Hut lüpft sich für die Maus
        hut_y -= round(4 * (weich(f, OBEN - 8, OBEN - 5) - weich(f, OBEN - 3, OBEN)))
    elif f >= ZEIGT:                                    # hier ist sie!
        p = weich(f, ZEIGT, ZEIGT + 6)
        hoch = round(5 * p)
        maus(bild, hut_x, 6, f, (f // 16) % 2 == 1)
        hut_y -= hoch
        hut_y = max(1, hut_y)
    kleinhut(bild, hut_x, hut_y)


bilder = gerafft(szene("kammer", [], [eff("frage", SUCHT + 11, 12, 8, 1), eff("frage", SUCHT + TAKT + 11, 12, 23, 1), eff("frage", SUCHT + 2 * TAKT + 11, 14, 38, 1), eff("ausruf", ZEIGT + 4, 14, 52, 2), eff("herz", ZEIGT + 14, 20, 32, 4)], ende=ENDE, hinten=hinten, extra=extra), 253)
