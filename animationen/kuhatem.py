"""Auf dem Pfosten vor dem Stall sitzt ein Spatz, vor Kälte ganz blau und steif. Die Kuh schnauft ihn mit ihrem warmen Atem an, einmal, zweimal, dreimal, da wird er wieder braun und kuschelt sich zwischen ihre Hörner."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "kuhatem"
TITEL = "Der warme Kuhatem"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, STALL, FUGE, INNEN, PFOSTEN = (40, 84, 175), (232, 238, 252), (150, 170, 220), (170, 45, 35), (125, 30, 25), (52, 22, 44), (150, 95, 50)
K = {"h": (240, 225, 180), "s": (60, 60, 90), "w": (255, 255, 255), "E": (255, 255, 255), "k": (12, 12, 30), "p": (255, 160, 170), "n": (180, 70, 95), "r": (255, 120, 140)}
KUH = ["..h.........h..", "..hh.......hh..", "...hssswwwwh...", "ss.sssswwwww.ww", "ssssssswwwwwwww", "...sEEswwEEw...", "...sEEswwEEw...", "...ssswwwwww...", "..ppppppppppp..", "..ppnnpppnnpp..", "..ppppppppppp..", "...ppppppppp..."]
SPATZ = ["..bbb...", ".bkbbb..", "yybbbbb.", ".wwbbbbb", ".wwwbbb.", "..wwbb.b", "...y.y.."]
WARM = {"b": (190, 115, 55), "w": (255, 225, 180), "y": (255, 170, 0), "k": (12, 12, 30)}
KALT = {"b": (130, 200, 255), "w": (215, 240, 255), "y": (110, 170, 240), "k": (12, 12, 30)}
WOLKEN = [[".ooo.", "ooooo", ".ooo."], ["..ooo...", ".oooooo.", "oooooooo", ".oooooo."], ["...oooo...", ".oooooooo.", "oooooooooo", "oooooooooo", ".oooooooo."]]
KX, PX = 6, 44                                          # linke Kante der Kuh, linke Kante des Spatzen
PUSTE = [40, 72, 104]
SCHUETTELT, FLIEGT, SITZT, ENDE = 140, 160, 182, 244


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(26, 0, 38, 14, HIMMEL)
        b.rechteck(26, 14, 38, 1, SCHNEE)
        b.rechteck(26, 15, 38, 1, SCHATTEN)
        b.rechteck(0, 0, 26, 16, STALL)
        b.rechteck(4, 0, 19, 16, INNEN)
        b.rechteck(3, 0, 1, 16, SCHNEE)
        b.rechteck(23, 0, 1, 16, SCHNEE)
        b.rechteck(PX + 1, 9, 6, 1, SCHNEE)
        b.rechteck(PX + 2, 10, 4, 5, PFOSTEN)


def kuh(bild, f):
    y = 2 + round(2 * weich(f, FLIEGT - 8, FLIEGT + 4))
    holt = any(t - 12 <= f < t for t in PUSTE)
    pustet = any(t <= f < t + 16 for t in PUSTE)
    x = KX + (1 if pustet else -1 if holt else 0)
    bild.figur(x, y, KUH, K)
    oben = f >= SITZT
    for k, ax in enumerate((x + 4, x + 9)):             # Augen
        bild.rechteck(ax, y + 5, 2, 2, K["w"] if k == 0 else (205, 220, 255))
        if pustet or oben and f % 40 > 22 or f % 60 in (20, 21, 22):
            bild.rechteck(ax, y + 5, 2, 2, K["s"] if k == 0 else K["w"])
            bild.rechteck(ax, y + 6, 2, 1, K["k"])
        else:
            bild.rechteck(ax + 1 - (k if oben else 0), y + 5, 1, 1 if oben else 2, K["k"])
    if pustet or holt:                                  # die Backen sind dick
        bild.rechteck(x + 1, y + 8, 1, 3, K["r"])
        bild.rechteck(x + 13, y + 8, 1, 3, K["r"])


def atem(bild, f):
    for t in PUSTE:
        u = f - t
        if 0 <= u < 30:                                 # eine warme Wolke zieht hinüber
            x = 21 + 1.0 * u
            z = WOLKEN[min(2, u // 5)]
            bild.figur(round(x) - len(z[0]) // 2, 11 - round(u * 0.17) - len(z) // 2, z, {"o": (255, 232, 195) if u < 24 else (225, 205, 190)})


def spatz(bild, f):
    # warm wird er von unten nach oben: Füße, Bauch, Kopf
    getaut = 0
    for n, t in enumerate(PUSTE):
        if f >= t + 24:
            getaut = (2, 4, 7)[n]
    if f < FLIEGT:
        x, y = PX, 2
        if getaut < 7:
            x += (f // 2) % 2 if f % 24 < 14 else 0     # er schlottert
        elif SCHUETTELT <= f < SCHUETTELT + 14:
            x += (0, 1, 0, -1)[(f // 2) % 4]
    else:
        p = weich(f, FLIEGT, SITZT)
        x = PX + (KX + 4 - PX) * p
        y = 2 + (-1) * p - 2.5 * math.sin(math.pi * p)
    x, y = round(x), max(0, round(y))
    ganz = f >= SITZT
    z = SPATZ[:6] if ganz else SPATZ
    for dy, r in enumerate(z):
        warm = dy >= 7 - getaut
        bild.figur(x, y + dy, [r], WARM if warm else KALT)
    if FLIEGT <= f < SITZT and (f // 3) % 2:            # Flügelschlag
        bild.rechteck(x + 4, max(0, y - 1), 3, 3, (140, 80, 35))
    if ganz and f % 40 > 22 or getaut < 7 and f % 48 > 44:
        bild.setze(x + 2, y + 1, (130, 70, 30) if ganz else (70, 130, 220))
    if SCHUETTELT <= f < SCHUETTELT + 14:               # die letzten Tropfen fliegen
        u = f - SCHUETTELT
        for s in (-1, 1):
            for k in range(3):
                bild.setze(PX + 3 + s * (4 + u * 0.7 + k), 3 + 2 * k + u * u * 0.04, (170, 225, 255))


def extra(bild, f, leer):
    kuh(bild, f)
    atem(bild, f)
    spatz(bild, f)


bilder = szene("kammer", [], [eff("herz", SITZT + 6, 26, 30, 5), eff("herz", SITZT + 32, 24, 38, 7)], ende=ENDE, hinten=hinten, extra=extra)
