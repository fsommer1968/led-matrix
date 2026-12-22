"""Der Hund heult den Mond so schief an, dass der sich Ohrenschützer aufsetzt, da lässt der Hund traurig die Ohren hängen. Ganz leise versucht er es noch einmal, der Mond nimmt die Schützer ab, setzt sie einem Stern auf und wiegt sich im Takt."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "mondkonzert"
TITEL = "Das Mondkonzert"
MODELL = "Opus 5.6"

HIMMEL, STERN, SCHNEE, SCHATTEN = (8, 14, 60), (150, 150, 190), (225, 232, 250), (120, 136, 192)
MOND, AUGE, MUND, WANGE = (255, 226, 120), (30, 20, 40), (150, 40, 30), (255, 160, 110)
POLSTER, POLSTER_H, BUEGEL = (255, 40, 90), (255, 130, 160), (90, 200, 255)
SCHRILL, SANFT = ((255, 70, 40), (255, 150, 0)), ((60, 255, 170), (120, 190, 255))
HF = {"c": (238, 220, 184), "b": (176, 96, 36), "k": (10, 8, 16), "n": (30, 16, 16), "r": (225, 20, 40), "m": (190, 20, 50), "y": (255, 205, 0)}
# der Hund sitzt links und schaut nach rechts zum Mond hinauf
LEIB = ["....rrryr..", "....cccccc.", "...ccccccc.", "..cccccccc.", ".ccccccccc.", ".cccc.cc.c.", "ccccc.cc.cc"]
KOPF = ["...ccccc...", "..bbccccc..", "..bbckcccnn", "..bbccccccc", "..bbcccccc."]
KOPF_HEULT = ["........nn.", "......cccc.", "...cccccmm.", "..bcckccm..", ".bbccccc...", ".bb.cccc..."]
KOPF_TRAURIG = ["...........", "..bcccccb..", ".bbcccccbb.", ".bbckckcbb.", ".bbcccccbb.", ".bb.cnc.bb."]
KOPF_LEISE = ["...ccccc...", "..bbccccnn.", "..bbckccc..", "..bbccccmm.", "..bb.cccc.."]
HX, MX, MY = 3, 40, 8
HALB = (2, 4, 5, 5, 6, 6, 6, 5, 5, 4, 2)                 # halbe Breite des Mondes je Zeile ab MY - 5
SX = 57                                                 # der Stern, der zuletzt die Ohrenschützer trägt
STERNCHEN = ["..s..", "sssss", ".sss.", ".s.s."]
HEULT1, SETZT_AUF, SITZT, STILL, LEISE, LAUSCHT, AB, HAENGT, ENDE = 12, 42, 56, 72, 98, 122, 138, 154, 232


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.setze(28, 1, STERN)
        b.figur(SX - 2, 4, STERNCHEN, {"s": (255, 205, 20)})
        b.rechteck(0, 14, 20, 1, SCHNEE)                # der Hund sitzt auf einem Hügel, der Mond hängt frei am Himmel
        b.rechteck(0, 15, 24, 1, SCHATTEN)
        b.rechteck(20, 15, 4, 1, SCHNEE)


def mond_dx(f):
    if f < HAENGT:
        return 0
    return round(2.4 * math.sin((f - HAENGT) * 2 * math.pi / 32))


def mond(bild, f):
    x = MX + mond_dx(f)
    schrill = HEULT1 + 8 <= f < STILL - 10
    if HEULT1 + 8 <= f < SITZT:
        x += (f // 2) % 2
    for k, h in enumerate(HALB):
        bild.rechteck(x - h, MY - 5 + k, 2 * h + 1, 1, MOND)
    if schrill and f < SITZT + 6:                       # das tut in den Ohren weh: > <
        for ax, s in ((x - 3, 0), (x + 2, 1)):
            for dy, sx in ((-2, s), (-1, 1 - s), (0, s)):
                bild.setze(ax + sx, MY + dy, AUGE)
        for i in range(5):
            bild.setze(x - 2 + i, MY + 3 - (i + f // 3) % 2, MUND)
    elif f < HEULT1 + 8:
        for ax in (x - 3, x + 2):
            bild.rechteck(ax, MY - 1 - (0 if f % 60 > 2 else -1), 2, 2 if f % 60 > 2 else 1, AUGE)
        bild.rechteck(x - 1, MY + 3, 3, 1, MUND)
    elif f < LAUSCHT:                                   # hinter den Schützern ist Ruhe
        for ax in (x - 3, x + 2):
            bild.rechteck(ax, MY, 2, 1, AUGE)
        bild.rechteck(x - 1, MY + 3, 3, 1, MUND)
    elif f < HAENGT:                                    # nanu, das klingt ja schön
        for ax in (x - 3, x + 1):
            bild.rechteck(ax, MY - 2, 2, 3, AUGE)
            bild.setze(ax, MY - 2, (255, 255, 255))
        bild.rechteck(x - 1, MY + 3, 2, 2, MUND)
    else:                                               # er wiegt sich mit geschlossenen Augen
        for ax in (x - 3, x + 2):
            bild.rechteck(ax, MY - 1, 2, 1, AUGE)
            bild.setze(ax - 1, MY, AUGE)
            bild.setze(ax + 2, MY, AUGE)
        bild.rechteck(x - 2, MY + 2, 1, 1, MUND)
        bild.rechteck(x + 2, MY + 2, 1, 1, MUND)
        bild.rechteck(x - 1, MY + 3, 3, 1, MUND)
        bild.setze(x - 4, MY + 2, WANGE)
        bild.setze(x + 4, MY + 2, WANGE)


def polster(bild, x, y):
    """Ein flauschiges rundes Polster, 4×5, linke obere Ecke bei (x, y)."""
    bild.rechteck(x, y + 1, 4, 3, POLSTER)
    bild.rechteck(x + 1, y, 2, 5, POLSTER)
    bild.setze(x + 1, y + 1, POLSTER_H)
    bild.setze(x + 2, y + 2, POLSTER_H)


def schuetzer(bild, x, y, auf=0):
    """Plüschige Ohrenschützer; der Bügel schmiegt sich an die Mondoberkante, wenn y = MY - 6. auf = so weit gelupft."""
    b = 6 + auf
    bild.rechteck(x - 2, y, 5, 1, BUEGEL)
    for s in (-1, 1):
        for dx, dy, h in ((3, 1, 1), (4, 1, 1), (5, 2, 2), (b, 4, 1)):
            bild.rechteck(x + s * dx, y + dy, 1, h, BUEGEL)
        polster(bild, x + b - 1 if s > 0 else x - b - 2, y + 4)


def ohrenschuetzer(bild, f):
    if SETZT_AUF <= f < AB:
        y = round(pfad(f, [(SETZT_AUF, -9, 0), (SITZT - 4, MY - 6, 0)])[0])         # sie schweben von oben herab
        schuetzer(bild, MX, y, 1 if LAUSCHT + 4 <= f else 0)                        # er lupft sie, um besser zu hören
    elif f >= AB:                                       # ab an den Stern damit
        p = min(1, (f - AB) / 14)
        x = MX + (SX - MX) * p
        if p < 1:
            schuetzer(bild, round(x), round(2 - 3 * math.sin(math.pi * p)))
        else:
            bild.rechteck(SX - 2, 2, 5, 1, BUEGEL)
            for s in (-1, 1):
                bild.rechteck(SX + 3 * s, 3, 1, 1, BUEGEL)
                bild.rechteck(SX + (3 if s > 0 else -5), 4, 3, 4, POLSTER)
                bild.setze(SX + 4 * s, 5, POLSTER_H)


def hund(bild, f):
    heult = HEULT1 <= f < SITZT + 10
    leise = f >= LEISE
    traurig = STILL <= f < LEISE - 6
    froh = f >= HAENGT
    wedelt = (f // 5) % 2 if froh or f < HEULT1 else 0
    # der Schwanz
    bild.rechteck(HX - 1, 11 - wedelt, 1, 2, HF["c"])
    bild.setze(HX - 2, 10 - wedelt, HF["c"])
    bild.figur(HX, 7, LEIB, HF)
    if heult:
        bild.figur(HX + 2, 1 + (f // 3) % 2, KOPF_HEULT, HF)
    elif traurig:
        bild.figur(HX + 2, 2, KOPF_TRAURIG, HF)
        u = f % 24
        if f > STILL + 6 and u < 16:                    # eine Träne kullert
            bild.setze(HX + 9, 6 + u // 3, (90, 190, 255))
    elif leise:
        bild.figur(HX + 2, 2 + ((f // 16) % 2 if froh else 0), KOPF_LEISE, HF)
    else:
        bild.figur(HX + 2, 2, KOPF, HF)


def toene(bild, f):
    for t in range(HEULT1 + 2, SITZT + 6, 9):           # schrille Zacken
        u = f - t
        if 0 <= u < 12:
            x, k = 15 + u * 1.3, t % 2
            for i in range(6):
                bild.setze(x + i, 4 + (i + k) % 2 * 2 - (1 if i % 4 == 0 else 0) + round(1.5 * math.sin(t)), SCHRILL[k])
    for n, t in enumerate(range(LEISE + 4, ENDE - 10, 18)):     # kleine Noten auf einer weichen Welle
        u = f - t
        if 0 <= u < 28:
            x, y = 16 + u * 0.5, 5 + 1.6 * math.sin(u * 0.28)
            farbe = SANFT[n % 2]
            x, y = round(x), round(y)
            bild.rechteck(x, y + 2, 2, 2, farbe)
            bild.rechteck(x + 1, y - 1, 1, 4, farbe)
            bild.setze(x + 2, y - 1, farbe)


def extra(bild, f, leer):
    mond(bild, f)
    ohrenschuetzer(bild, f)
    toene(bild, f)
    hund(bild, f)


bilder = szene("kammer", [], [eff("herz", HAENGT + 18, 34, 55, 12)], ende=ENDE, hinten=hinten, extra=extra)
