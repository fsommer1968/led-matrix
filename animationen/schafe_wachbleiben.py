"""Vier Schafe sitzen in der Silvesternacht vor der Uhr und wollen unbedingt bis Mitternacht wach bleiben, doch eines nach dem anderen nickt ein und schnarcht. Kurz bevor der Zeiger oben ankommt, schläft auch das letzte, aber da knallt das Feuerwerk los, und alle springen hellwach auf und staunen."""
import math

from szene import blume, eff, gestalt, schnarchen, szene
from _winterbild import winterhimmel

NAME = "schafe_wachbleiben"
TITEL = "Bis Mitternacht wach"
MODELL = "Opus 5.5"

WACH, SCHLAEFT = gestalt("schaf"), gestalt("schaf", "frisst")
SCHAFE = [(4, 44), (14, 74), (24, 104), (34, 156)]  # (linke Kante, schläft ein ab Bild)
NICKT = 124                                         # das letzte Schaf kämpft gegen den Schlaf
KNALL = 176
UX, UY = 53, 5                                      # Mitte des Uhrblatts
BLATT, ZEIGER, PFOSTEN = (200, 200, 160), (20, 20, 40), (90, 90, 110)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(UX, UY + 4, 1, 4, PFOSTEN)
        b.kreis(UX, UY, 3, (150, 110, 30))
        b.kreis(UX, UY, 2, BLATT)


def extra(bild, f, leer):
    # Uhr: der große Zeiger wandert bis Mitternacht nach oben, der kleine steht kurz davor
    w = -math.pi / 2 * (1 - min(1, f / KNALL))
    for r in (1, 2):
        bild.setze(UX + round(r * math.sin(w)), UY - round(r * math.cos(w)), ZEIGER)
    bild.setze(UX - 1, UY - 1, ZEIGER)
    bild.setze(UX, UY, ZEIGER)
    for t, x, y, farbe in ((KNALL, 30, 4, (255, 0, 160)), (KNALL + 8, 44, 3, (0, 200, 255)), (KNALL + 18, 18, 3, (255, 210, 0)),
                           (KNALL + 30, 36, 4, (0, 220, 90)), (KNALL + 42, 24, 3, (255, 90, 0))):
        blume(bild, f, t, x, y, farbe, 3)
    for i, (x, ein) in enumerate(SCHAFE):
        schlaeft = ein <= f < KNALL
        if i == 3 and NICKT <= f < ein and (f // 8) % 3 == 2:
            schlaeft = True                         # Kopf sackt kurz weg und schnellt wieder hoch
        y = 9
        if KNALL + 2 + i * 2 <= f < KNALL + 10 + i * 2:
            y -= 2                                  # hellwach aufgesprungen
        if f >= KNALL + 30 and (f + i * 9) % 40 < 4:
            y -= 1                                  # hüpfen vor Freude
        bild.figur(x, y, *(SCHLAEFT if schlaeft else WACH))
        if ein + 6 <= f < KNALL:
            schnarchen(bild, f + i * 11, x + 4, 5)


bilder = szene("kammer", [],
    [eff("ausruf", KNALL + 2, 14, 10, 2), eff("ausruf", KNALL + 4, 14, 30, 2), eff("herz", KNALL + 22, 30, 7, 3)],
    ende=240, hinten=hinten, extra=extra)
