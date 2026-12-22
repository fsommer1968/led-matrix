"""Beim Versteckspiel stellt sich der große Elefant hinter das winzige Christbäumchen, und seine Ohren schauen links und rechts hervor. Die Maus sucht überall und findet ihn nicht, da tippt er ihr mit dem Rüssel auf die Schulter und kichert, dass alle Kugeln wackeln."""
import math

from szene import eff, szene
from _buehne import weich
from _form import oval, strich, tannenbaum
from _stell import stell, weg, zimmer

NAME = "elefantenversteck"
TITEL = "Das Elefantenversteck"
MODELL = "Opus 5.6"

WAND = (96, 40, 62)
GRAU, GRAU_D, OHR = (158, 168, 205), (112, 120, 160), (240, 175, 195)
BX = 43                                                 # hier steht das Bäumchen
KOMMT, STEHT, DREHT, TIPPT, LACHT, ENDE = 4, 38, 42, 152, 168, 226
GANG = [(0, 8), (46, 8), (64, 22), (80, 22), (98, 60), (110, 60), (138, 13), (300, 13)]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (170, 100, 50), (110, 60, 30))


def elefant(bild, f, mx):
    x = BX + 42 * (1 - weich(f, KOMMT, STEHT))
    schritt = f < STEHT and (f // 6) % 2
    y = 0
    if f >= LACHT:                                      # er kichert am ganzen Leib
        x += (f // 3) % 2
    x = round(x)
    bild.rechteck(x - 9, 7, 19, 6, GRAU)                # Bauch und Beine
    bild.rechteck(x - 9, 13 - (1 if schritt else 0), 6, 1, GRAU_D)
    bild.rechteck(x + 4, 13 - (0 if schritt else 1 if f < STEHT else 0), 6, 1, GRAU_D)
    wedelt = 1 if f >= LACHT and (f // 5) % 2 else 0
    for s in (-1, 1):
        oval(bild, x + s * (11 + wedelt), 6 + y, 5, 5, GRAU)
        oval(bild, x + s * (11 + wedelt), 6 + y, 3, 3, OHR)
    oval(bild, x, 5 + y, 7, 5, GRAU)
    for s in (-5, 4):                                   # Augen: sie schauen der Maus nach
        if f >= LACHT:
            bild.rechteck(x + s, 4, 2, 1, (30, 25, 50))
            bild.setze(x + s + (2 if s < 0 else -1), 5, (30, 25, 50))
        elif f % 60 in (30, 31, 32):
            bild.rechteck(x + s, 4, 2, 1, GRAU_D)
        else:
            bild.rechteck(x + s, 3, 2, 2, (255, 255, 255))
            bild.setze(x + s + (1 if mx > x else 0), 4, (20, 15, 40))
    if f < STEHT:                                       # der Rüssel baumelt vorn
        bild.rechteck(x - 1, 6, 3, 6, GRAU_D)
        bild.rechteck(x - 1 - (f // 8) % 2, 12, 3, 1, GRAU_D)
    return x


def ruessel(bild, f):
    if f < TIPPT:
        return
    p = weich(f, TIPPT, TIPPT + 12)
    n = round(19 * p)
    tippt = 1 if f >= TIPPT + 10 and (f // 4) % 2 else 0
    punkte = [(BX - 5 - k, 8 + round(1.6 * math.sin(k * 0.33)) - (tippt if k > 14 else 0)) for k in range(n + 1)]
    strich(bild, punkte, GRAU_D, 3)
    strich(bild, punkte, GRAU, 2)


def baum(bild, f):
    dx = 0
    if f >= LACHT:
        dx = (0, 1, 0, -1)[(f // 3) % 4]
    tannenbaum(bild, BX, 4, 13, stamm=False)
    for n, (x, y, c) in enumerate(((BX - 2, 9, (255, 60, 70)), (BX + 2, 11, (255, 215, 60)), (BX - 4, 12, (90, 200, 255)))):
        bild.rechteck(x + (0 if dx == 0 else dx * (1 if n % 2 else -1)), y, 2, 2, c)
    bild.rechteck(BX - 1, 3, 3, 1, (255, 225, 80))
    bild.setze(BX, 2, (255, 225, 80))


def maus(bild, f, x, laeuft, links):
    if f < DREHT:                                       # sie zählt mit den Pfoten vor den Augen
        nickt = (f // 10) % 2
        stell(bild, "maeuschen", x, 13 - nickt, "steht", 0, True)
        bild.rechteck(round(x) - 3, 10 - nickt, 2, 2, (195, 198, 215))
        return
    hoch = 1 if laeuft and (f // 4) % 2 else 0
    if not laeuft and f < TIPPT:
        links = (f // 9) % 2 == 0
    if LACHT - 6 <= f < LACHT + 6:                      # huch!
        hoch = round(4 * math.sin(math.pi * (f - LACHT + 6) / 12))
    elif f >= LACHT + 6:
        hoch = round(2 * abs(math.sin(f * 0.25)))
    if f >= LACHT - 6:
        links = False
    elif f >= 138:
        links = True
    stell(bild, "maeuschen", x, 13 - hoch, "geht" if laeuft else "steht", f // 4, links)


def extra(bild, f, leer):
    x, laeuft, links = weg(f, GANG)
    elefant(bild, f, x)
    baum(bild, f)
    ruessel(bild, f)
    maus(bild, f, x, laeuft, links)


bilder = szene("kammer", [], [eff("frage", 66, 14, 22, 2), eff("frage", 136, 14, 12, 2), eff("ausruf", LACHT - 6, 14, 12, 0), eff("herz", LACHT + 14, 30, 20, 3)], ende=ENDE, hinten=hinten, extra=extra)
