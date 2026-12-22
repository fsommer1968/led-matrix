"""Der Bär geht im Schlaf mit ausgestreckten Armen mitten durch das Silvesterfest, mit einer Luftschlange auf der Nase und einem Hütchen auf dem Kopf, die Mäuse tanzen hinter ihm her. Und als er in seinem Bett aufwacht, wundert er sich über den Hut."""
import math

from szene import schnarchen, szene
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick
from _strahlen import strahlen

NAME = "schlafwandelbaer"
TITEL = "Der schlafwandelnde Bär"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (34, 40, 116), (190, 112, 60), (112, 62, 34)
BAER = ["..bb........", ".bbbbb......", ".bbbbbbb....", ".bbbkkbnn...", ".bbbbbnnk...", "..bbbbnn....", ".bbbbbbaaaaa", ".bbbbbbaaaaa", ".booobb.....", ".bbbbbb.....", ".bb..bb....."]
BAER2 = BAER[:10] + ["..bbbb......"]
LIEGT = ["..bb...bb.", ".bbbbbbbbb", ".bbbbbbbbb", ".bkkbbbkkb", ".bbbnnnbbb", ".bbnnknnbb", "..bbbbbbb."]
BF = {"b": (190, 114, 54), "a": (215, 140, 74), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34), "w": (255, 255, 255)}
GELB, PINK, BLAU = (255, 215, 60), (255, 90, 160), (90, 190, 255)
BETT, DECKE, DECKE_H, KISSEN = (220, 140, 74), (70, 150, 240), (150, 205, 255), (250, 250, 255)
BX = 128                                                # linke Kante des Betts
LOS, SCHLANGE, HUT, AMBETT, LIEGT_T, WACH, ENDE = 6, 62, 96, 176, 192, 218, 254


def baer_x(f):
    return 8 + 108 * min(1, max(0, (f - LOS) / (AMBETT - LOS)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)


def huetchen(b, x, y):
    """Partyhütchen, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y, 4, 1, PINK)
    b.rechteck(x, y - 1, 2, 1, GELB)
    b.rechteck(x, y - 2, 2, 1, PINK)


def extra(bild, f, leer):
    blick = max(0, min(baer_x(f), 116) - 24) + 8 * weich(f, AMBETT - 14, LIEGT_T)
    b = Blick(bild, blick)
    # Fenster mit Feuerwerk
    for wx, t0 in ((34, 14), (92, 92)):
        b.rechteck(wx - 8, 0, 17, 10, BETT)
        b.rechteck(wx - 7, 0, 15, 9, (10, 14, 60))
        for n in range(3):
            t, dx = t0 + 24 * n, (0, -3, 3)[n]
            u = f - t
            if 0 <= u < 26:
                strahlen(b, f, t, wx + dx, 4, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)))[n], 3, (10, 14, 60), 26)
    # Wimpelkette und eine hängende Luftschlange
    for k in range(round(blick) - 6, round(blick) + 66):
        if k < 122 and not (26 <= k <= 42 or 84 <= k <= 100):
            b.setze(k, 0, (150, 160, 220))
            if k % 6 < 3:
                b.setze(k, 1, (PINK, GELB, BLAU, (110, 230, 130))[(k // 6) % 4])
            if k % 6 == 1:
                b.setze(k, 2, (PINK, GELB, BLAU, (110, 230, 130))[(k // 6) % 4])
    haengt = f < SCHLANGE
    sx = baer_x(SCHLANGE) + 4
    if haengt:
        for k in range(8):
            b.setze(sx + (k // 2) % 2, k + 1, (110, 230, 130))
    # das Bett am Schluss
    b.rechteck(BX, 10, 36, 1, BETT)
    b.rechteck(BX, 8, 2, 6, BETT)
    b.rechteck(BX + 33, 3, 3, 11, BETT)
    b.rechteck(BX + 2, 9, 31, 1, KISSEN)
    b.rechteck(BX + 23, 7, 10, 2, KISSEN)
    # der Bär
    x = baer_x(f)
    if f < AMBETT:
        z = BAER2 if (f // 6) % 2 else BAER
        wippt = 1 if (f // 6) % 2 else 0
        mal(b, x, 13 - wippt, z, BF)
        if f >= SCHLANGE:                               # Luftschlange auf der Nase
            for k in range(5):
                b.setze(x + 2 + (k // 2) % 2, 7 + k - wippt, (110, 230, 130))
        if f >= HUT:
            huetchen(b, x - 4, 2 - wippt)
        elif f >= HUT - 9:                              # das Hütchen fällt ihm von der Wimpelkette auf den Kopf
            huetchen(b, x - 4, 2 - (HUT - f) * 0.6)
        schnarchen(b, f, x + 7, 4, (200, 210, 255))
    else:
        if f < LIEGT_T:                                 # plumpst ins Bett
            p = (f - AMBETT) / (LIEGT_T - AMBETT)
            mal(b, x + 34 * p, 13 - 4 * min(1, p * 2), BAER, BF)
            huetchen(b, x - 4 + 34 * p, 2 - 2 * min(1, p * 2))
        else:
            wach = f >= WACH
            z = list(LIEGT)
            if wach:
                z[2], z[3] = ".bwwbbbwwb", ".bwkbbbwkb"
                if f % 28 in (12, 13, 14):
                    z[2], z[3] = LIEGT[2], LIEGT[3]
            mal(b, BX + 27, 9, z, BF)
            huetchen(b, BX + 26, 2)
            for k in range(5):                          # die Luftschlange ist auch noch da
                b.setze(BX + 27 + (k % 2), 8 + k, (110, 230, 130))
            atmet = 1 if not wach and (f // 14) % 2 else 0
            for k in range(BX + 2, BX + 22):
                h = 3 + round(1.4 * math.sin((k - BX - 2) / 20 * math.pi)) + atmet
                b.rechteck(k, 10 - h, 1, h, DECKE_H if k % 5 == 0 else DECKE)
            if not wach:
                schnarchen(b, f, BX + 15, 3, (200, 210, 255))
            elif f < WACH + 20:                         # Fragezeichen
                for dx, dy in ((0, 0), (1, 0), (2, 1), (1, 2), (1, 4)):
                    b.setze(BX + 18 + dx, 0 + dy, GELB)
    # vier Mäuse tanzen hinterher
    if f > 40:
        for n in range(4):
            mx = min(x - 10 - 7 * n, BX - 5 - 7 * n)
            start = 40 + 16 * n
            if f < start:
                continue
            p = weich(f, start, start + 14)
            hopp = huepft(f + 5 * n, 2, 7)
            maus(b, mx - 14 * (1 - p), 13 - hopp, f, schal=(PINK, GELB, BLAU, (110, 230, 130))[n], versatz=6 * n)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
