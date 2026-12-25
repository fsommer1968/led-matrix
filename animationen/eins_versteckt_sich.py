"""Im Schnee stehen die 3 und die 2 und die 0, doch die 1 ist nicht da, und alle suchen sie. Dabei steht sie die ganze Zeit hinter dem dünnen Laternenpfahl, denn dahinter passt sie genau. Da schaut die Maus nach und findet sie, die 1 hüpft an ihren Platz, und das Feuerwerk platzt."""
from szene import szene
from _beiwerk import ausruf, frage
from _brotdose import himmelsfeuer
from _form import mal
from _gestalten import huepft, maus, wurf
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft

NAME = "eins_versteckt_sich"
TITEL = "Wo steckt die Eins?"
MODELL = "Opus 5.6"

HIMMEL = (14, 24, 90)
DREI = [".cccc.", "cc..cc", "....cc", "..ccc.", "....cc", "cc..cc", ".cccc.", ".f..f."]
ZWEI = [".cccc.", "cc..cc", "....cc", "...cc.", "..cc..", ".cc...", "cccccc", ".f..f."]
NULL = [".cccc.", "cc..cc", "cc..cc", "cc..cc", "cc..cc", "cc..cc", ".cccc.", ".f..f."]
EINS = [".cc", "ccc", ".cc", ".cc", ".cc", ".cc", ".cc", ".f."]
ORTE = {"3": 6, "2": 15, "1": 23, "0": 31}
LX = 52
SUCHT1, SUCHT2, KOMMT, SIEHT, FINDET, HUEPFT, STEHT, KNALL, ENDE = 20, 62, 96, 124, 146, 160, 184, 194, 296
FARBEN = {"3": (255, 90, 110), "2": (120, 230, 130), "1": (255, 214, 50), "0": (110, 200, 255)}


def zahl(b, z, x, y):
    """Ziffer mit kleinen Füßen, 6 breit (die Eins 3) und 8 hoch."""
    muster = {"3": DREI, "2": ZWEI, "0": NULL, "1": EINS}[z]
    mal(b, x + (0.5 if z == "1" else 0), y, muster, {"c": FARBEN[z], "f": (255, 170, 60)})


def laterne(b, f):
    b.rechteck(LX - 1, 5, 3, 9, (92, 100, 150))
    b.rechteck(LX - 1, 5, 1, 9, (130, 140, 196))
    b.rechteck(LX - 2, 13, 5, 1, (92, 100, 150))
    b.rechteck(LX - 2, 1, 5, 4, (255, 236, 140))
    b.rechteck(LX - 3, 0, 7, 1, (92, 100, 150))
    b.rechteck(LX - 2, 5, 5, 1, (92, 100, 150))


def extra(bild, f, leer):
    winternacht(bild, leer, ((38, 2), (60, 6), (27, 1)), HIMMEL)
    b = bild
    froh = f >= KNALL
    # die Eins hinter dem Pfahl: manchmal schaut sie ein Stückchen hervor
    if f < HUEPFT:
        raus = 0
        if 28 <= f < 48 or 74 <= f < 92 or SIEHT + 4 <= f < FINDET:
            raus = 2
        elif f >= FINDET:
            raus = 3
        if raus:
            zahl(b, "1", LX - raus, 13)
    laterne(b, f)
    laterne(leer, f)
    hop = (lambda v: huepft(f + v, 1, 9)) if froh else (lambda v: 0)
    if f >= HUEPFT:                                     # sie hüpft hinter der Null vorbei an ihren Platz
        x, y = wurf(min(1, (f - HUEPFT) / (STEHT - HUEPFT)), LX - 4, 13, ORTE["1"], 13, 3)
        zahl(b, "1", x, max(8, y) - hop(5))
    for k, z in enumerate("320"):
        zahl(b, z, ORTE[z], 13 - hop(3 * k))
    if SUCHT1 <= f < KOMMT + 10:
        frage(b, ORTE["1"] - 1, 3 + (f // 12) % 2)
    if f < STEHT:                                       # der leere Platz
        for x in range(ORTE["1"] - 1, ORTE["1"] + 2, 2):
            b.setze(x, 13, (110, 130, 200))
    # die Maus sucht: erst links, dann rechts, dann am Pfahl
    mx = wegpunkt(f, ((SUCHT1, 41), (SUCHT1 + 14, 38), (SUCHT2, 38), (KOMMT, 38), (SIEHT, 43)))
    links = f < KOMMT and not SUCHT2 <= f < KOMMT or f >= HUEPFT
    geht = SUCHT1 <= f < SUCHT1 + 14 or KOMMT <= f < SIEHT
    h = (f // 3) % 2 if geht else 2 if FINDET <= f < FINDET + 8 else huepft(f, 1, 11) if froh else 0
    maus(b, mx, 13 - h, f, links=links, schal=(255, 80, 120))
    if FINDET <= f < HUEPFT + 4:
        ausruf(b, 43, 1)
    if froh:
        himmelsfeuer(b, f, ((KNALL, 44, 3, 3, (255, 90, 120)), (KNALL + 26, 60, 4, 3, (255, 214, 60)), (KNALL + 42, 44, 3, 3, (120, 220, 255)), (KNALL + 66, 60, 4, 3, (150, 240, 130))), HIMMEL)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
