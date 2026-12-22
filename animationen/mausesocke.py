"""Neben die drei großen Socken am Kamin hängt die Maus ihre winzige, und in der Nacht füllt der Weihnachtsmann eine nach der anderen. In die winzige steckt er einen riesigen Käse, und sie dehnt sich länger als alle anderen bis zum Boden."""
import math

from szene import eff, gestalt, szene
from _buehne import weich
from _pfad import pfad

NAME = "mausesocke"
TITEL = "Die Mausesocke"
MODELL = "Opus 5.6"

WAND, SIMS, SCHNUR, DIELE, FUGE = (58, 20, 22), (170, 96, 34), (120, 60, 14), (120, 60, 14), (70, 32, 6)
SOCKEN = ((3, (230, 20, 40)), (15, (0, 160, 80)), (27, (50, 120, 255)))
KLEIN, WEISS = (255, 90, 190), (250, 250, 255)
GABEN = ((255, 200, 0), (255, 80, 200), (0, 210, 255))
KAESE, LOCH = (255, 205, 30), (200, 130, 0)
AERMEL, HAND = (225, 15, 30), (0, 130, 60)
MAUS, MF = [gestalt("maeuschen", "geht", k)[0] for k in range(2)], {**gestalt("maeuschen")[1], "d": (255, 170, 150)}
SIMS_Y, MX = 5, 45                                      # Zeile des Kaminsimses, Mitte der winzigen Socke
HAENGT, WARTET, FUELLT, ZOEGERT, KAESE_T, PLUMPS, FREUT, ENDE = 26, 44, (52, 74, 96), 118, 138, 154, 172, 240


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, DIELE)
        b.rechteck(0, 15, 64, 1, FUGE)
        b.rechteck(0, SIMS_Y, 64, 1, SIMS)


def grosse_socke(bild, f, k):
    x, farbe = SOCKEN[k]
    t = FUELLT[k] + 10
    voll = f >= t
    d = round(math.sin((f - t) * 0.8) * 1.4) if t <= f < t + 12 else 0
    x += d
    bild.rechteck(x, 6, 6, 1, WEISS)
    if voll:                                            # prall gefüllt, oben schaut etwas heraus
        bild.rechteck(x + 1, 4, 2, 2, GABEN[k])
        bild.rechteck(x + 4, 4, 1, 2, WEISS)
        bild.rechteck(x - 1, 7, 8, 3, farbe)
        bild.rechteck(x, 10, 9, 2, farbe)
        bild.rechteck(x + 1, 8, 1, 2, tuple(min(255, c + 60) for c in farbe))
    else:
        bild.rechteck(x + 1, 7, 4, 2, farbe)
        bild.rechteck(x + 1, 9, 7, 2, farbe)


def kaese(bild, x, y):
    """Ein Käseeck, 10 breit und 6 hoch, linke obere Ecke."""
    for k in range(6):
        b = 3 + 2 * k if k < 4 else 10
        bild.rechteck(x + 10 - min(10, b), y + k, min(10, b), 1, KAESE)
    for dx, dy in ((7, 2), (4, 4), (8, 4)):
        bild.rechteck(x + dx, y + dy, 1 if dy == 2 else 2, 1, LOCH)


def winzige_socke(bild, f):
    if f < PLUMPS:
        if f >= HAENGT:
            bild.rechteck(MX - 1, 6, 3, 1, WEISS)
            bild.rechteck(MX - 1, 7, 2, 2, KLEIN)
            bild.rechteck(MX - 1, 9, 3, 1, KLEIN)
        return
    u = f - PLUMPS                                      # der Käse plumpst hinein, die Socke dehnt sich und federt
    tief = min(8, u * 1.3) - (1.6 * math.sin((u - 6) * 0.7) * math.exp(-(u - 6) * 0.12) if u > 6 else 0)
    unten = min(13, round(5 + tief))
    bild.rechteck(MX - 1, 6, 3, 1, WEISS)
    bild.rechteck(MX - 1, 7, 3, max(1, unten - 10), KLEIN)
    for k in range(5):                                  # das Käseeck spannt die Maschen auf
        yy = unten - 4 + k
        b = (4, 6, 8, 10, 10)[k]
        if yy > 6:
            for x in range(MX + 4 - b, MX + 4):
                bild.setze(x, yy, KLEIN if x % 3 == 0 or k == 4 else KAESE)


def arm(bild, f):
    """Der Weihnachtsmann ist nur an Ärmel, Pelz und Handschuh zu erkennen; er greift von oben herein."""
    for k, t in enumerate(FUELLT):
        u = f - t
        if 0 <= u < 20:
            x = SOCKEN[k][0] + 3
            y = round(3 * math.sin(min(1, u / 9) * math.pi / 2)) if u < 12 else round(3 - (u - 12) * 0.5)
            hand(bild, x, y - 1)
            if u < 10:
                bild.rechteck(x - 1, y + 2, 3, 3, GABEN[k])
            elif u < 13:
                bild.rechteck(x - 1, 5, 3, 2, GABEN[k])
    if ZOEGERT <= f < KAESE_T - 6:                      # nanu, so eine kleine?
        u = f - ZOEGERT
        hand(bild, MX + 1 + ((u // 4) % 2 if 6 < u < 10 else 0), round(2 * math.sin(min(1, u / 6) * math.pi / 2)) - max(0, u - 10))
    if KAESE_T <= f < PLUMPS + 8:
        u = f - KAESE_T
        y = -6 + round(8 * min(1, u / 10))
        if f < PLUMPS - 2:
            kaese(bild, MX - 6, y)
            hand(bild, MX + 1, y - 3)
        else:
            hand(bild, MX + 1, -1 - (f - PLUMPS + 2) // 2)
            if f < PLUMPS + 2:
                kaese(bild, MX - 6, f - PLUMPS + 5)


def hand(bild, x, y):
    bild.rechteck(x - 2, y - 4, 5, 4, AERMEL)
    bild.rechteck(x - 3, y, 7, 1, WEISS)
    bild.rechteck(x - 2, y + 1, 5, 2, HAND)


def maus(bild, f):
    x = pfad(f, [(0, 66, 0), (16, MX - 1, 0), (HAENGT + 4, MX - 1, 0), (WARTET, 56, 0), (FREUT - 6, 56, 0), (FREUT, 53, 0), (ENDE, 53, 0)])[0]
    laeuft = f < 16 or HAENGT + 4 <= f < WARTET
    y = 13
    if 16 <= f < HAENGT + 2:                            # Sprung hinauf zum Sims
        y -= round(5 * math.sin((f - 16) / (HAENGT - 14) * math.pi))
    elif f >= FREUT:
        y -= round(2.6 * abs(math.sin((f - FREUT) * 0.27)))
    links = not (HAENGT + 4 <= f < WARTET)
    if KAESE_T + 4 <= f < FREUT - 6:
        bild.figur(57, 8, gestalt("maeuschen", "schreck")[0], MF)
        return
    bild.figur(round(x), y - 5, MAUS[(f // 3) % 2 if laeuft else 0], MF, spiegeln=links)
    if f < HAENGT:                                      # die winzige Socke im Pfötchen
        bild.rechteck(round(x) - 1, y - 3, 2, 3, KLEIN)
        bild.setze(round(x) - 1, y - 3, WEISS)


def extra(bild, f, leer):
    for k in range(3):
        grosse_socke(bild, f, k)
    winzige_socke(bild, f)
    arm(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("frage", ZOEGERT + 6, 14, 53, 0), eff("herz", FREUT + 4, 26, 55, 2)], ende=ENDE, hinten=hinten, extra=extra)
