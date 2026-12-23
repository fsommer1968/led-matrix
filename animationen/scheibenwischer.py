"""Durch die Windschutzscheibe sieht man die verschneite Straße, doch es schneit so sehr, dass bald alles weiß ist. Da fällt von oben ein orangeroter Katzenschwanz herunter und wedelt hin und her wie ein Scheibenwischer, bis die Scheibe blank ist, und der Kater springt vom Dach auf die Haube und lacht herein."""
import math
import random

from szene import szene
from _beiwerk import herz
from _buehne import scheibe, weich
from _flohmarkt import tanne
from _raffen import gerafft
from _truhe import Ausschnitt, katersitzt

NAME = "scheibenwischer"
TITEL = "Der Katzenschwanz als Scheibenwischer"
MODELL = "Opus 5.6"

HIMMEL, WIESE, STRASSE = (40, 78, 176), (214, 226, 250), (92, 98, 136)
DACH, BRETT, BRETT_H = (40, 34, 74), (52, 40, 88), (110, 90, 170)
WEISS = (246, 250, 255)
FELL = (190, 194, 222)
SCHWANZ, SPITZE = (255, 140, 40), (255, 244, 226)
VOLL, KOMMT, WISCHT, FERTIG, KOPF, ENDE = 84, 96, 108, 196, 206, 254
_z = random.Random(5)
RANG = [[_z.random() for _ in range(64)] for _ in range(16)]    # wann ein Punkt zuschneit


def dreh(f):
    """Ausschlag des Schwanzes; -1,2 bis 1,2 (0 = hängt senkrecht)."""
    return 1.25 * math.sin((f - WISCHT) * math.pi / 13) * weich(f, WISCHT - 6, WISCHT + 6)


def wurzel(f):
    return 3 + 57 * min(1, max(0, (f - WISCHT) / (FERTIG - WISCHT - 6)))


def schwanzpunkte(f):
    """Mittellinie des Schwanzes vom Dach bis zur Spitze; die Spitze schwingt nach."""
    lang = 12.5 * weich(f, KOMMT, WISCHT) * (1 - weich(f, FERTIG, FERTIG + 8))
    x0, orte = wurzel(f), []
    for k in range(14):
        q = k / 13
        a = dreh(f - 2.5 * q)
        orte.append((x0 + lang * q * math.sin(a), 0.5 + lang * q * math.cos(a)))
    return orte, lang


# Saubere Stellen vorab ausrechnen: der Schwanz wischt alles weg, worüber er fährt
SAUBER = [[999] * 64 for _ in range(16)]
for _f4 in range(WISCHT * 4, FERTIG * 4):
    _o, _l = schwanzpunkte(_f4 / 4)
    for _x, _y in _o:
        for _dy in range(-1, 2):
            for _dx in range(-1, 3):
                _px, _py = round(_x) + _dx, round(_y) + _dy
                if 0 <= _px < 64 and 0 <= _py < 16:
                    SAUBER[_py][_px] = min(SAUBER[_py][_px], _f4 / 4)


def aussicht(b, f):
    """Verschneite Landschaft mit Straße; die Tannen kommen näher."""
    b.rechteck(0, 1, 64, 6, HIMMEL)
    b.rechteck(0, 7, 64, 6, WIESE)
    for y in range(7, 13):
        halb = 1 + (y - 7) * 2.6
        b.rechteck(round(32 - halb), y, round(2 * halb) + 1, 1, STRASSE)
    for k in range(3):                                  # Mittelstriche laufen auf uns zu
        q = ((f / 34 + k / 3) % 1) ** 1.8
        y = 7 + q * 6
        if y < 12.6:
            b.rechteck(32, round(y), 1, 1, (255, 240, 170))
    tanne(b, 3, 9, (20, 130, 90))
    tanne(b, 22, 8, (20, 110, 90))
    tanne(b, 47, 8, (20, 110, 90))
    tanne(b, 57, 9, (20, 130, 90))


def rahmen(b, f):
    b.rechteck(0, 0, 64, 1, DACH)
    b.rechteck(0, 13, 64, 3, BRETT)
    b.rechteck(0, 13, 64, 1, BRETT_H)
    w = 1 if math.sin(f / 13) > 0.8 else 0              # die Maus am Steuer, von hinten gesehen
    for x in (8, 16):
        scheibe(b, x + w, 8, 1.7, FELL)
        b.setze(x + w, 8, (255, 140, 175))
    scheibe(b, 12 + w, 13, 4.3, FELL)
    b.rechteck(9 + w, 15, 7, 1, (150, 152, 190))


def hinten(bild, f, leer):
    aussicht(bild, f)
    aussicht(leer, 0)
    rahmen(leer, 0)


def extra(bild, f, leer):
    # Flocken wirbeln auf uns zu
    if f < WISCHT + 40:
        for k in range(12):
            u = ((f + 7 * k) % 26) / 26
            a = k * 2.4
            bild.setze(32 + 34 * u * math.cos(a), 6 + 12 * u * math.sin(a), WEISS) if 1 < 6 + 12 * u * math.sin(a) < 13 else None
    # die Scheibe schneit zu, von unten schneller
    p = (f - 10) / (VOLL - 10)
    for y in range(1, 13):
        for x in range(64):
            if RANG[y][x] < p * 1.25 - 0.25 * (12 - y) / 12 and f < SAUBER[y][x] and f < FERTIG:
                bild.setze(x, y, WEISS if (x * 3 + y * 5) % 11 else (206, 220, 250))
    # der Schwanz
    if KOMMT <= f < FERTIG + 8:
        orte, lang = schwanzpunkte(f)
        if lang > 1:
            for k, (x, y) in enumerate(orte):
                bild.rechteck(round(x), round(y), 3, 2, SPITZE if k >= 11 else SCHWANZ)
    # der Kater springt vom Dach auf die Haube und lacht herein
    if f >= KOPF:
        p = min(1, (f - KOPF) / 9)
        y = 12 * p * p
        katersitzt(Ausschnitt(bild, 0, 1, 63, 12), 40, round(y), f, maul="auf" if f >= KOPF + 14 and (f // 8) % 2 else "zu", augen="zu" if (f // 9) % 4 == 3 else "auf")
    rahmen(bild, f)
    if f >= KOPF + 16:
        herz(bild, 50, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 170)
