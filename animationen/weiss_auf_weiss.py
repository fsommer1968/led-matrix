"""Alles ist weiß vor lauter Schnee, und mittendrin sieht die Maus nur drei schwarze Punkte. Sie schaut sie von allen Seiten an, da blinzeln zwei davon. Dann wird es Abend und der Himmel dunkelblau, und nun sieht man, wem sie gehören, dem riesigen weißen Eisbären, der die ganze Zeit vor ihr saß und jetzt lacht."""
from szene import szene
from _beiwerk import ausruf, frage
from _gestalten import huepft
from _krimskrams import himmelsfarbe, wegpunkt
from _raffen import gerafft
from _schatulle import DUNKEL, baerkopf, dunkle_maus
from _schwenk import flaeche
from _setzkasten import herzchen

NAME = "weiss_auf_weiss"
TITEL = "Drei schwarze Punkte"
MODELL = "Opus 5.6"

WEISS = (188, 198, 232)                                 # so weiß ist alles
ABEND = (WEISS, (150, 150, 220), (96, 84, 190), (40, 44, 140), (14, 22, 84))
BX = 38
KOMMT, FRAGT, STUPST, BLINZELT, DUNKELT, NACHT, LACHT, ENDE = 14, 40, 84, 92, 124, 164, 176, 262


def hinten(bild, f, leer):
    flaeche(leer, WEISS)
    c = himmelsfarbe(ABEND, (f - DUNKELT) / (NACHT - DUNKELT))
    flaeche(bild, c)
    if f >= NACHT - 14:
        for k, (x, y) in enumerate(((4, 3), (16, 1), (58, 2), (61, 9))):
            if f >= NACHT - 14 + 5 * k:
                bild.setze(x, y, (255, 255, 230) if (f // 9 + k) % 4 else (180, 190, 250))
    if f >= DUNKELT:                                    # auch der Schnee am Boden hebt sich ab
        bild.rechteck(0, 14, 64, 2, WEISS)


def extra(bild, f, leer):
    lacht = f >= LACHT
    zu_ = BLINZELT <= f < BLINZELT + 5 or BLINZELT + 10 <= f < BLINZELT + 15
    if f < DUNKELT:                                     # nur Augen und Nase sind zu sehen
        for s in (-1, 1):
            if zu_:
                bild.rechteck(BX + 7 * s - 2, 7, 5, 1, DUNKEL)
            else:
                bild.rechteck(BX + 7 * s - 1, 5, 3, 3, DUNKEL)
        bild.rechteck(BX - 1, 9, 3, 2, DUNKEL)
    else:                                               # vor dem dunklen Himmel wird der ganze Bär sichtbar
        p = min(1, max(0, (f - NACHT + 6) / 12))
        ohr = tuple(round(a + (b - a) * p) for a, b in zip(WEISS, (150, 170, 236)))
        hell = tuple(round(a + (b - a) * p) for a, b in zip(WEISS, (236, 240, 255)))
        augen = "froh" if lacht and (f // 14) % 3 == 2 else "auf"
        if f < LACHT:
            baerkopf(bild, BX, 8, WEISS, hell, ohr, augen, "froh" if f >= NACHT else "ohne")
            if f < NACHT:                               # der Mund kommt erst mit dem Lachen
                bild.setze(BX, 11, hell)
                bild.rechteck(BX - 3, 12, 7, 2, hell)
        else:
            baerkopf(bild, BX, 8, WEISS, hell, ohr, augen, "lacht")
    # die Maus schaut, stupst die Nase an und staunt
    x = wegpunkt(f, ((KOMMT, -5), (FRAGT - 4, 14), (62, 14), (STUPST - 4, 24), (BLINZELT, 24), (BLINZELT + 14, 12), (DUNKELT, 12)))
    hop = 3 if STUPST <= f < STUPST + 6 else huepft(f, 3, 9) if BLINZELT <= f < BLINZELT + 14 or NACHT - 8 <= f < NACHT + 10 else huepft(f, 2, 9) if lacht else 0
    dunkel = (f - DUNKELT) / (NACHT - DUNKELT) > 0.36
    dunkle_maus(bild, x, 13 - hop, f, schal=(255, 80, 130), fell=(208, 212, 236) if dunkel else (112, 114, 158))
    if FRAGT <= f < 62:
        frage(bild, 12, 1, (210, 60, 30))
    if BLINZELT + 15 <= f < DUNKELT - 2:
        ausruf(bild, 12, 1, (210, 60, 30))
    if lacht and f >= LACHT + 8:
        herzchen(bild, 9, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
