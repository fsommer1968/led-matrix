"""Eine kleine grüne Raupe kriecht herbei und hat Hunger, sie frisst die 3 und dann die 2 und dann die 1, und mit jeder Zahl wird sie länger und bunter. Kugelrund und satt rollt sie sich zusammen, und nun ist sie selbst die 0. Da knallt es, und heraus fliegt ein riesiger Schmetterling mit Flügeln wie ein Feuerwerk."""
import math

from szene import szene
from _form import mal, oval
from _fundstuecke import DREI, ZWEI
from _krabbelkiste import raupe
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _stoeberkiste import EINS
from _strahlen import strahlen

NAME = "raupe_frisst_zahlen"
TITEL = "Die Raupe, die Zahlen frisst"
MODELL = "Opus 5.6"

HIMMEL = (14, 22, 84)
GRUEN, GRUEN_D = (90, 210, 80), (50, 160, 70)
F3, F2, F1 = (255, 214, 60), (255, 100, 130), (90, 190, 255)
ZIFFERN = ((DREI, 22, F3), (ZWEI, 37, F2), (EINS, 52, F1))
KOMMT, BISS = 4, (46, 82, 118)
ROLLT, RUND, ZITTERT, PLATZT, ENDE = 142, 172, 184, 202, 284


def hinten(bild, f, leer):
    winternacht(bild, leer, ((3, 2), (61, 3)))


def falter(b, x, y, f, gross):
    """Riesiger Schmetterling: vier Flügel mit Augen und funkelndem Rand."""
    schlag = 0.72 + 0.28 * abs(math.cos(f * math.pi / 11))
    for s in (-1, 1):
        for dx, dy, rx, ry, c, innen in ((7.6, -2.4, 6.6, 3.9, (255, 90, 140), (255, 230, 90)), (5.6, 3.2, 4.4, 2.6, (90, 180, 255), (150, 240, 140))):
            wx = x + s * dx * schlag * gross
            oval(b, wx, y + dy * gross, rx * schlag * gross, ry * gross, c)
            oval(b, wx + s * 0.6, y + dy * gross, rx * 0.5 * schlag * gross, ry * 0.45 * gross, innen)
    b.rechteck(round(x) - 1, round(y - 4 * gross), 2, round(8 * gross) + 1, GRUEN)
    for s in (0, 1):
        b.setze(round(x) - 2 + 3 * s, round(y - 4 * gross) - 1, F3)
        b.setze(round(x) - 1 + s, round(y - 4 * gross) + 1, (16, 20, 34))


def extra(bild, f, leer):
    # die Ziffern; von links her werden sie weggeknabbert
    for (z, x, c), t in zip(ZIFFERN, BISS):
        weg = max(0, (f - t) / 16) * 7.5
        if weg < 7.5:
            zeilen = ["".join("." if k < weg - (r % 3 == 1) else q for k, q in enumerate(r_)) for r, r_ in enumerate(z)]
            mal(bild, x + 0.5, 13, zeilen, {"y": c})
    # die Raupe wird mit jeder Zahl länger und bunter
    satt = sum(1 for t in BISS if f >= t + 14)
    farben = [GRUEN, GRUEN_D, GRUEN, GRUEN_D] + [c for (_, _, c), n in zip(ZIFFERN, range(satt)) for _ in range(3)]
    n = len(farben)
    if f < PLATZT:
        kopf = wegpunkt(f, ((KOMMT, -6), (BISS[0], 15), (BISS[0] + 16, 23), (BISS[1] - 4, 30), (BISS[1] + 16, 38), (BISS[2] - 4, 45), (BISS[2] + 16, 54), (ROLLT, 54)))
        kaut = any(t <= f < t + 16 for t in BISS)
        orte = []
        for k in range(n):
            x = kopf - 3.1 * k - (0.6 if k else 0)
            y = 11 - 1.6 * abs(math.sin(f * 0.16 - k * 0.8)) * (1 if k and f < ROLLT else 0)
            if k == 0:
                y = 10 - (1 if kaut and (f // 3) % 2 else 0)
            orte.append((x, y))
        p = wegpunkt(f, ((ROLLT, 0), (RUND, 1)))
        if p > 0:                                       # sie rollt sich zu einer 0 zusammen
            for k in range(n):
                w = -math.pi / 2 + 2 * math.pi * k / n
                zx, zy = 32 + 6.4 * math.cos(w), 7.2 + 5.0 * math.sin(w)
                orte[k] = (orte[k][0] + (zx - orte[k][0]) * p, orte[k][1] + (zy - orte[k][1]) * p)
        zitt = (1 if (f // 2) % 2 else -1) if f >= ZITTERT else 0
        orte = [(x + zitt, y) for x, y in orte]
        raupe(bild, orte, farben, f, zu_=RUND <= f)
        if f >= RUND:                                   # satt und zufrieden
            bild.setze(round(orte[0][0]), round(orte[0][1]) + 1, (230, 50, 80))
        if kaut:                                        # Krümel
            c = [c for (_, _, c), t in zip(ZIFFERN, BISS) if t <= f < t + 16][0]
            for k in range(3):
                u = (f + 4 * k) % 11
                bild.setze(kopf + 3 + k + u * 0.3, 8 + u * 0.5, c)
    else:
        u = f - PLATZT
        for k in range(20):                             # der bunte Ring zerspringt
            w = k * math.pi / 10
            r = 6 + u * 1.1
            if u < 24:
                bild.rechteck(round(32 + r * 1.4 * math.cos(w)), round(7 + r * 0.8 * math.sin(w)), 2 if u < 14 else 1, 2 if u < 14 else 1, (F3, F2, F1, GRUEN)[k % 4])
        for z in (14, 15):
            bild.px[z] = list(leer.px[z])
        strahlen(bild, f, PLATZT + 16, 8, 5, ((255, 250, 210), F3), 4, HIMMEL, 30)
        strahlen(bild, f, PLATZT + 26, 56, 5, ((255, 250, 210), F2), 4, HIMMEL, 30)
        strahlen(bild, f, PLATZT + 44, 9, 6, ((255, 250, 210), F1), 4, HIMMEL, 30)
        strahlen(bild, f, PLATZT + 52, 55, 5, ((255, 250, 210), (150, 240, 140)), 4, HIMMEL, 30)
        falter(bild, 32, 6.4 + 0.7 * math.sin(f / 8), f, min(1, 0.3 + u / 16))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
