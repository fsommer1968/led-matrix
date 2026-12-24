"""Vier kleine Spatzen sitzen weit auseinander auf dem Draht, jeder für sich, und zittern vor Kälte. Da landet die dicke Eule mitten auf dem Draht, er hängt tief durch, und alle Spatzen rutschen zu ihr hinunter in die Mitte. Nun sitzen sie dicht an dicht, und keiner friert mehr, und alle schlafen ein."""
import math

from szene import szene
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _schatulle import dicke_eule
from _schwenk import flaeche
from _setzkasten import NACHT, herzchen
from _stell import zu
from _zutaten import zett

NAME = "zusammengerutscht"
TITEL = "Dicht an dicht"
MODELL = "Opus 5.6"

KLEIN = [".bbb..", "bbkbo.", "ddwww.", "dwwww.", ".o.o.."]
FARBEN = ({"b": (206, 124, 68), "d": (138, 74, 58)}, {"b": (70, 160, 255), "d": (40, 100, 200)}, {"b": (240, 80, 90), "d": (170, 40, 70)}, {"b": (120, 200, 90), "d": (60, 140, 70)})
SF = {"w": (255, 244, 224), "k": (24, 14, 40), "o": (255, 190, 60)}
STARTE, ZIELE = (6, 18, 46, 58), (17, 24, 41, 48)       # Plätze vorher und nachher
EX = 32
FLIEGT, LANDET, RUTSCHT, DA, WARM, SCHLAF, ENDE = 58, 86, 92, 116, 130, 176, 256


def hinten(bild, f, leer):
    for b in (bild, leer):
        flaeche(b, NACHT)
        b.rechteck(0, 0, 1, 16, (170, 120, 110))        # die beiden Masten
        b.rechteck(63, 0, 1, 16, (170, 120, 110))


def draht(f, x):
    """Zeile des Drahts an der Spalte x: gerade, dann in der Mitte tief."""
    tief = weich(f, LANDET - 2, LANDET + 8)
    if f >= LANDET + 6:                                 # er federt nach
        u = f - LANDET - 6
        tief += 0.16 * math.sin(u * 0.5) * math.exp(-u / 12)
    q = abs(x - 31.5) / 31.5
    return 8 + tief * 5.6 * (1 - q ** 1.5) - 1.2 * tief * q


def extra(bild, f, leer):
    for k, (x, v) in enumerate(((3, 0.16), (27, 0.12), (38, 0.15), (60, 0.13))):  # es schneit ein wenig
        bild.setze(x + round(math.sin(f * 0.07 + k)), (5 * k + f * v) % 17 - 1, (190, 200, 240))
    for x in range(1, 63):
        bild.setze(x, round(draht(f, x)), (190, 196, 232))
    warm, schlaeft = f >= WARM, f >= SCHLAF
    friert = f < LANDET
    for n in range(4):
        x = STARTE[n] + (ZIELE[n] - STARTE[n]) * weich(f, RUTSCHT + 2 * (n % 2), DA)
        links = n >= 2
        zit = 1 if friert and (f // 2 + n) % 6 < 3 and (f // 2) % 2 else 0
        z = list(KLEIN)
        if zu(f, 50, 7 + 9 * n) or schlaeft and f >= SCHLAF + 8 * n or warm and not schlaeft and (f // 10 + n) % 3 == 0:
            z[1] = "bbbbo."
        yd = round(draht(f, x)) - 1
        if LANDET <= f < LANDET + 8:                    # der Ruck wirft sie kurz hoch
            yd -= round(1 * math.sin((f - LANDET) * math.pi / 8))
        if DA <= f < WARM and (f // 4 + n) % 2:
            yd -= 1
        mal(bild, x + zit, yd, z, {**SF, **FARBEN[n]}, links)
        if friert and (f // 5 + n) % 3 == 0:            # Zitterstriche
            for s in (-1, 1):
                bild.rechteck(round(x) + 5 * s, 4, 1, 2, (120, 180, 255))
    # die dicke Eule kommt geflogen und setzt sich in die Mitte
    if f >= FLIEGT:
        p = min(1, (f - FLIEGT) / (LANDET - FLIEGT))
        yd = round(draht(f, EX)) - 1
        if p < 1:
            x, y = EX, -1 + (yd + 1) * p * p
            dicke_eule(bild, x, y, f, fluegel=1 if (f // 3) % 2 else 2)
        else:
            dicke_eule(bild, EX, yd, f, augen="zu" if schlaeft or warm and (f // 12) % 3 == 0 else "auf")
    if warm and not schlaeft:
        herzchen(bild, 20, 1 + (f // 10) % 2)
        herzchen(bild, 44, 2 - (f // 10) % 2)
    if schlaeft and f >= SCHLAF + 26:
        zett(bild, f, 54, 3)
        zett(bild, f + 20, 7, 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
