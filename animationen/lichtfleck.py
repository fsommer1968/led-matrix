"""Auf der dunklen Bühne wirft die Lampe einen großen runden Lichtfleck auf den Boden, und die Maus kehrt ihn mit dem Besen zusammen, bis nur noch ein kleines leuchtendes Häufchen übrig ist. Das steckt sie unter ihren Zylinder, und es wird stockfinster, doch als sie den Hut umdreht, sprüht ein ganzes Feuerwerk heraus."""
import math

from szene import szene
from _brotdose import himmelsfeuer
from _form import mal, strich
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import WEISS, maus
from _raffen import gerafft

NAME = "lichtfleck"
TITEL = "Das zusammengekehrte Licht"
MODELL = "Opus 5.6"

FINSTER, BODEN, KEGEL, KEGEL_B = (22, 18, 58), (44, 32, 80), (62, 56, 122), (62, 56, 122)
LICHT, LICHT_H = (255, 226, 90), (255, 250, 200)
HUT, HUT_B, LAMPE = (150, 90, 240), (255, 206, 60), (160, 170, 210)
KEHRT = (24, 42, 60, 78, 96)                            # fünf Besenstriche
LINKS = (29, 34, 39, 43.5, 47, 49)                      # so weit ist der linke Rand schon gekehrt
RECHTS, LX = 60, 46
NIMMT, UNTER, FINSTER_, HEBT, FEUER, ENDE = 114, 134, 140, 162, 172, 234


def buehne(b, links=None, lampe=True):
    """Dunkle Bühne; links = linker Rand vom Lichtfleck auf dem Boden, darüber der blasse Lichtschein."""
    b.rechteck(0, 0, 64, 11, FINSTER)
    b.rechteck(0, 11, 64, 5, BODEN)
    if lampe:
        if links is not None:
            rechts = RECHTS - (links - LINKS[0]) * 0.4
            for y in range(3, 13):                      # der Schein wird nach unten breiter
                p = (y - 2) / 11
                x0, x1 = round(LX - 2 + (links + 1 - LX + 2) * p), round(LX + 2 + (rechts - 1 - LX - 2) * p)
                b.rechteck(x0, y, max(1, x1 - x0 + 1), 1, KEGEL)
            m, rx = (links + rechts) / 2, (rechts - links) / 2
            for r, q in ((11, 0.72), (12, 0.94), (13, 1.0), (14, 0.9), (15, 0.62)):
                if rx > 4 or r in (12, 13, 14):
                    b.rechteck(round(m - rx * q), r, round(2 * rx * q) + 1, 1, LICHT_H if r in (12, 13) else LICHT)
        b.rechteck(LX - 2, 0, 5, 2, LAMPE)
        b.rechteck(LX - 3, 2, 7, 1, LICHT_H if links is not None else (90, 96, 140))


def hut(b, x, y, umgedreht=False):
    z = ["..hhhhh..", "..hhhhh..", "..ooooo..", "hhhhhhhhh"]
    mal(b, x + 0.5, y, z[::-1] if umgedreht else z, {"h": HUT, "o": HUT_B})


def besen(b, x, y):
    """Reisigbesen: langer Stiel, rotes Band und ausgefranste Borsten, die unten breiter werden; (x, y) = Mitte am Boden."""
    strich(b, [(x - 7, y - 9), (x - 1, y - 4)], (200, 120, 80))
    b.rechteck(x - 2, y - 4, 3, 1, (240, 60, 90))
    for r, (a, n) in enumerate(((-2, 4), (-3, 6), (-3, 7), (-4, 8))):
        for q in range(n):
            if r < 3 or q % 2 == 0:
                b.setze(x + a + q, y - 3 + r, (222, 170, 90) if (q + (r > 1)) % 2 else (150, 96, 56))


def extra(bild, f, leer):
    buehne(leer)
    n = sum(f >= t + 10 for t in KEHRT)
    k = next((f - t for t in KEHRT if 0 <= f - t < 16), None)
    links = LINKS[n]
    if n < 5 and k is not None and k < 10:
        links += (LINKS[n + 1] - links) * k / 10
    if f >= FINSTER_:
        buehne(bild)
    else:
        buehne(bild, links if f < NIMMT + 4 else None)
    if f < NIMMT:
        # Schwung: der Besen schiebt den Rand vor sich her, dann holt sie wieder aus
        zurueck = 0 if k is None or k < 10 else 4 * math.sin(math.pi * (k - 10) / 6)
        bx = links - 1 - zurueck if f >= KEHRT[0] else 20 + (links - 21) * min(1, f / KEHRT[0])
        x = bx - 10
        maus(bild, x, 13, f)
        hut(bild, x - 1, 5)
        besen(bild, round(bx), 14)
        if k is not None and k < 14:                    # helle Krümel springen vor dem Besen auf
            for q in range(5):
                bild.setze(links + 2 + 2.2 * q, 12 - 5 * math.sin(math.pi * min(1, (k + q) / 14)) * (0.5 + (q % 3) * 0.25), LICHT if q % 2 else LICHT_H)
        return
    x = LINKS[5] - 11
    if f < FINSTER_:                                    # sie lüpft den Hut und steckt das Licht darunter
        p = min(1, (f - NIMMT) / (UNTER - NIMMT))
        maus(bild, x, 13, f)
        hut(bild, x - 1, 5 if f >= UNTER else 3)
        if p < 1:
            lx, ly = 51 + (x + 1 - 51) * p, 13 - 9 * p - 3 * math.sin(math.pi * p)
            bild.rechteck(round(lx) - 1, round(ly) - 1, 3, 3, LICHT)
            bild.setze(lx, ly, WEISS)
    elif f < HEBT:                                      # stockfinster: nur zwei Augen, und unter dem Hut glimmt es
        if (f // 7) % 5 != 4:
            for d in (0, 5):
                bild.rechteck(round(x) - 1 + d, 8, 3, 2, WEISS)
                bild.rechteck(round(x) + 1 + d, 8, 1, 2, (40, 20, 60))
        if f > FINSTER_ + 4 and (f // 3) % 2:
            for d in (-6, -2, 2, 6):
                bild.setze(round(x) - 0 + d, 5, LICHT)
    else:                                               # der umgedrehte Hut sprüht
        froh = f >= FEUER + 10
        hop = huepft(f, 1, 8) if froh else 0
        x -= 8
        maus(bild, x, 13 - hop, f, froh=froh, arm="vor")
        hx = round(x) + 11
        hut(bild, hx, 11 - hop, umgedreht=True)
        for q in range(14):                             # Funken steigen in einer breiten Garbe auf
            u = (f + q * 1.9) % 15
            if u < f - HEBT:
                px, py = hx + (q % 7 - 3) * (0.5 + u * 0.16), 7 - hop - u * 0.7
                bild.setze(px, py, (LICHT, (255, 110, 140), (120, 220, 255))[q % 3])
                bild.setze(px, py + 1, (LICHT, (255, 110, 140), (120, 220, 255))[q % 3])
    if f >= FEUER:
        himmelsfeuer(bild, f, [(FEUER + 2, 57, 6, 5, (255, 110, 140)), (FEUER + 10, 12, 5, 4, (255, 214, 60)), (FEUER + 20, 57, 7, 5, (120, 220, 255)), (FEUER + 32, 11, 5, 4, (140, 240, 140)), (FEUER + 38, 57, 6, 5, (255, 170, 60))], FINSTER)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
