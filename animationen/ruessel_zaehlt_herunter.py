"""Der Elefant hebt den Rüssel und biegt ihn zu einer großen 3, und die Maus hüpft vor Freude. Er biegt ihn zu einer 2 und dann zu einer 1. Zuletzt rollt er ihn ringsherum zu einer Null, holt tief Luft, und mitten durch die Null platzt das Feuerwerk."""
import math

from szene import szene
from _brotdose import himmelsfeuer
from _fundus import elefant
from _gestalten import huepft, maus
from _kramkiste import abgetastet, winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import hut

NAME = "ruessel_zaehlt_herunter"
TITEL = "Der Rüssel zählt herunter"
MODELL = "Opus 5.6"

HIMMEL = (16, 26, 96)
BLAU, HELL = (150, 170, 225), (255, 220, 90)
N = 46
EX = 9
#        Wege des Rüssels von der Wurzel an; ab der Stelle AB beginnt die Ziffer
WURZEL = (16, 7)
RUHE = [WURZEL, (19, 8), (20, 11), (21, 13), (23, 13)]
DREI = [WURZEL, (20, 6), (22, 1), (24, 0), (29, 0), (31, 2), (31, 4), (29, 6), (26, 6), (29, 6), (31, 8), (31, 10), (29, 12), (23, 12)]
ZWEI = [WURZEL, (20, 6), (22, 2), (24, 0), (29, 0), (31, 2), (31, 4), (23, 12), (32, 12)]
EINS = [WURZEL, (20, 7), (27, 0), (28, 0), (28, 12)]
NULL = [WURZEL, (22, 7), (22, 3), (25, 0), (30, 0), (33, 3), (33, 9), (30, 12), (25, 12), (22, 9), (22, 7)]
AB = {0: 99, 3: 0.20, 2: 0.24, 1: 0.27, 9: 0.13}
Z3, Z2, Z1, Z0, KNALL, ENDE = 26, 78, 126, 172, 206, 296
BIEGT = 18
BUNT = ((255, 90, 110), (255, 214, 60), (120, 230, 140), (110, 210, 255), (255, 130, 220))


def extra(bild, f, leer):
    winternacht(bild, leer, ((37, 2), (41, 9), (62, 7)), HIMMEL)
    wege = ((0, RUHE, 0), (Z3, DREI, 3), (Z2, ZWEI, 2), (Z1, EINS, 1), (Z0, NULL, 9), (ENDE - 30, RUHE, 0))
    k = max(i for i, (t, _, _) in enumerate(wege) if f >= t)
    t, weg, z = wege[k]
    p = wegpunkt(f, ((t, 0), (t + BIEGT, 1))) if k else 1
    ziel = abgetastet(weg, N)
    alt = abgetastet(wege[max(0, k - 1)][1], N)
    punkte = [(a[0] + (c[0] - a[0]) * p, a[1] + (c[1] - a[1]) * p) for a, c in zip(alt, ziel)]
    froh = f >= KNALL and f < ENDE - 30
    elefant(bild, EX, 13, f, None, froh=froh, zu_=KNALL - 14 <= f < KNALL)
    hut(bild, EX + 3, 2, "party")
    fertig = p >= 1 and z
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(punkte, punkte[1:])):
        farbe = HELL if fertig and i / N >= AB[z] else BLAU
        n = max(1, math.ceil(max(abs(x1 - x0), abs(y1 - y0))))
        for q in range(n + 1):
            x, y = x0 + (x1 - x0) * q / n, y0 + (y1 - y0) * q / n
            bild.rechteck(round(x), round(y), 2, 2, farbe)
    # durch die Null hindurch platzt das Feuerwerk
    if f >= KNALL:
        u = f - KNALL
        for k in range(26):
            v = u - (k * 5) % 26
            if v < 0 or f > ENDE - 34:
                continue
            v %= 26
            w = k * 2.4
            r = v * 0.24
            if r < 5.6:
                x, y = 28.5 + r * math.cos(w) * 0.75, 6.5 + r * math.sin(w) * 0.8
                bild.setze(x, y, BUNT[k % 5])
        himmelsfeuer(bild, f, ((KNALL + 6, 43, 4, 4, BUNT[0]), (KNALL + 22, 56, 3, 3, BUNT[1]), (KNALL + 38, 43, 4, 4, BUNT[3]), (KNALL + 54, 56, 3, 3, BUNT[4])), HIMMEL)
    # die Maus hüpft bei jeder Zahl
    hop = 0
    for t in (Z3, Z2, Z1, Z0):
        if t + BIEGT <= f < t + BIEGT + 24:
            hop = huepft(f - t - BIEGT, 2, 12)
    if froh:
        hop = huepft(f, 1, 9)
    maus(bild, 50, 13 - hop, f, links=True, schal=(255, 80, 120))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
