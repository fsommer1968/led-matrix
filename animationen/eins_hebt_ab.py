"""Kurz vor Mitternacht hüpfen die Ziffern herein, erst die 3, dann die 2 und zuletzt die 1. Die wackelt, bekommt einen Feuerschweif und hebt ab wie eine Rakete, und hoch oben platzt sie zu einer riesigen bunten Null, und die 3 und die 2 staunen hinauf."""
import math

from szene import szene
from _buehne import weich
from _figurinen import bogen, zittern
from _form import mal
from _raffen import gerafft
from _raritaeten import ring
from _setzkasten import SCHATTEN, SCHNEE, feuerblume, sternenfeld
from _stell import zu

NAME = "eins_hebt_ab"
TITEL = "Drei, zwei, eins, null"
MODELL = "Opus 5.6"

HIMMEL = (14, 20, 80)
STERNE = sternenfeld(22, -28, 10)
DREI = [".ccccc.", "ccccccc", "ccccccc", "....ccc", "..cccc.", "....ccc", ".....cc", "cc..ccc", "ccccccc", ".ccccc."]
ZWEI = [".ccccc.", "ccccccc", "ccccccc", ".....cc", "....ccc", "...ccc.", "..ccc..", ".ccc...", "ccccccc", "ccccccc"]
EINS = ["...cc.", "..cec.", ".cccc.", "ccccc.", "...cc.", "...cc.", "...cc.", "...cc.", "...cc.", ".ccccc"]
CD, CZ, CE = (90, 200, 255), (255, 110, 190), (255, 214, 60)
XD, XZ, XE = 11, 28, 48
R1, R2, R3, ZITTERT, HEBT, OBEN, RING, ENDE = 6, 36, 66, 98, 112, 146, 150, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)


def ziffer(b, x, y, zeilen, farbe, f, versatz, platt=False):
    """Große Ziffer auf zwei Füßchen, mit Augen im obersten Strich."""
    x, y = round(x), round(y)
    z = zeilen[:4] + zeilen[5:] if platt else zeilen
    mal(b, x + 0.5, y - 1, z, {"c": farbe})
    b.setze(x - 2, y, farbe)
    b.setze(x + 2, y, farbe)
    if not zu(f, 52, versatz):
        for dx in (-1, 1):
            b.setze(x + dx, y - len(z) + 1, (20, 14, 50))


def extra(bild, f, leer):
    # die Kamera steigt mit der Eins hinauf und kommt wieder herunter
    p1 = min(1, max(0, (f - HEBT) / (OBEN + 4 - HEBT)))
    kam = round(max(0, min(26, 32 * p1 ** 1.6 - 3)) * (1 - weich(f, RING + 48, RING + 74)))
    for x, y in STERNE:
        if y < -4 or x > 56:
            bild.setze(x, y + kam, (190, 200, 250))
    bild.rechteck(0, 14 + kam, 64, 1, SCHNEE) if kam < 2 else None
    bild.rechteck(0, 15 + kam, 64, 1, SCHATTEN) if kam < 1 else None

    def herein(t, ziel, von):
        """Zwei Sprünge herein, dann steht die Ziffer; liefert (x, y, platt)."""
        u = f - t
        if u < 0:
            return None
        if u < 24:
            n = int(u // 12)
            p = (u % 12) / 12
            a, e = von + (ziel - von) * n / 2, von + (ziel - von) * (n + 1) / 2
            x, y = bogen(p, a, 13, e, 13, 2)
            return x, y, u % 12 < 2 and u > 2
        return ziel, 13, u < 27

    froh = f >= RING + 74
    for t, ziel, von, z, c, v in ((R1, XD, -8, DREI, CD, 10), (R2, XZ, 72, ZWEI, CZ, 24)):
        ort = herein(t, ziel, von)
        if ort:
            x, y, platt = ort
            if froh or HEBT + 2 <= f < HEBT + 12:
                y -= round(1.4 * abs(math.sin((f + v) * 0.3)))
            if y + kam - 11 < 16:
                ziffer(bild, x, y + kam, z, c, f, v, platt=platt)
    # die Eins kommt zuletzt
    if R3 <= f < HEBT:
        u = min(1, (f - R3) / 20)
        y = 13 - 14 * (1 - u) ** 2
        r = zittern(f) if f >= ZITTERT else 0
        if y > -2:
            mal(bild, XE + r, y, EINS, {"c": CE, "e": (20, 14, 50)})
        if f >= ZITTERT:
            for k in range(4):
                bild.setze(XE - 2 + k + r, 14 - (f + k) % 2, (255, 120, 40))
    elif HEBT <= f < OBEN + 4:
        y = 12 - 32 * p1 ** 1.6 + kam
        mal(bild, XE, y, EINS, {"c": CE, "e": (20, 14, 50)})
        for k in range(7):                              # Feuerschweif
            w = 5 - k // 2 if k < 6 else 1
            c = ((255, 255, 230), (255, 214, 60), (255, 130, 40), (230, 60, 60))[min(3, (k + f % 2) // 2)]
            if y + 1 + k < 14 + kam:
                bild.rechteck(XE - w // 2, round(y) + 1 + k, w, 1, c)
    # oben platzt sie zur großen Null
    u = f - OBEN - 4
    if u >= 0:
        cy = 7 - 26 + kam
        r = min(1, max(0, u - 5) / 9)
        feuerblume(bild, u, XE, cy, (255, 240, 170), 6, 14)      # ein Knall, und daraus wird die Null
        if u < 74:
            hell = u < 54 or (f // 2) % 2
            if hell:
                def muster(w):
                    n = int((w + math.pi) / (2 * math.pi) * 12 + f * 0.12)
                    return ((255, 90, 90), (255, 214, 60), (90, 220, 130), (90, 190, 255), (200, 110, 255), (255, 120, 200))[n % 6]
                ring(bild, XE, cy, 4.3 * r + 0.5, 6 * r + 0.4, None, 2.2, muster)
                if r >= 1 and f % 46 > 3:               # auch die Null hat Augen
                    for dx in (-1, 1):
                        bild.setze(XE + dx, cy - 5, (20, 14, 50))
            for k in range(10):                         # Funken ringsum
                w = k * math.pi / 5 + 0.3
                q = 9 + u * 0.35 + (k % 2) * 2
                if u < 34:
                    bild.setze(XE + q * 1.5 * math.cos(w), cy + q * 0.75 * math.sin(w), (255, 240, 170))
    for n, (x, y, c) in enumerate(((42, 5, (255, 214, 60)), (57, 6, (120, 240, 130)))):
        feuerblume(bild, f - (RING + 72) - 9 * n, x, y, c, 4, 34)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)
