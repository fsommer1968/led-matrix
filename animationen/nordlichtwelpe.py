"""Ein grüner Lichtfleck fällt aus dem Nordlicht in den Schnee, und der Huskywelpe jagt ihm hinterher wie einem Ball, doch der Fleck huscht jedes Mal davon. Beim dritten Sprung landet er mitten darin und ist plötzlich selbst ganz grün, bis das Licht weiterzieht und wieder in den Himmel steigt."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "nordlichtwelpe"
TITEL = "Der grüne Husky"
MODELL = "Opus 5.5"

SCHLEIER, SAUM = (0, 70, 40), (30, 190, 110)          # Nordlicht: Vorhang und heller Saum
KERN, RAND, HAUCH, SCHIMMER = (40, 255, 120), (120, 235, 165), (0, 70, 35), (0, 36, 20)
GRUEN = {"a": (0, 100, 45), "b": (30, 200, 90), "c": (170, 255, 190), "d": (0, 200, 255), "e": (0, 100, 45)}
FAELLT, LANDET, FORT, STEIGT = 10, 30, 200, 214
SPRUENGE = ((68, 80, 4), (154, 166, 6))                # (Absprung, Landung, Höhe)
TREFFER = 166
# Weg des Welpen: (Bild, linke Kante, 0)
WEG = [(14, -9, 0), (44, 16, 0), (68, 16, 0), (80, 28, 0), (86, 28, 0), (106, 36, 0), (124, 36, 0), (142, 30, 0),
       (154, 30, 0), (TREFFER, 14, 0), (240, 14, 0)]
# Weg des Lichtflecks: (Bild, Mitte x, y)
FLECK = [(FAELLT, 32, 3), (LANDET, 32, 13), (70, 32, 13), (84, 50, 13), (118, 50, 13), (132, 18, 13), (FORT, 18, 13),
         (STEIGT, 38, 13), (230, 44, 2)]


def nordlicht(b, f):
    """Wehender Vorhang oben am Himmel; die Wellen gehen in den 241 Bildern der Runde genau auf."""
    for x in range(0, 64, 2):
        w = math.sin(x * 0.21 + 2 * math.pi * f * 2 / 241) + 0.5 * math.sin(x * 0.09 - 2 * math.pi * f / 241)
        lang = max(1, round(1.5 + w))
        b.rechteck(x, 0, 2, lang, SCHLEIER)
        b.rechteck(x, lang, 2, 1, SAUM)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        nordlicht(b, f)


def fleck(bild, f):
    if not FAELLT <= f < 230:
        return
    x, y = pfad(f, FLECK)
    x, y = round(x), round(y)
    if y < 13:                                          # als Lichtkugel unterwegs
        bild.rechteck(x - 1, y - 1, 2, 2, KERN)
        bild.setze(x - 1, y - 2 if f < LANDET else y + 1, SAUM)
        return
    breit = min(5, 1 + (f - LANDET) // 2) if f < LANDET + 8 else 5
    hell = KERN if (f // 6) % 3 else RAND               # schimmert ein wenig
    bild.rechteck(x - breit, 14, 2 * breit + 1, 1, RAND)
    bild.rechteck(x - breit + 1, 13, 2 * breit - 1, 1, hell)
    bild.rechteck(x - breit + 2, 15, 2 * breit - 3, 1, RAND)
    bild.rechteck(x - breit + 2, 12, 2 * breit - 3, 1, HAUCH)
    bild.rechteck(x - breit + 3, 11, 2 * breit - 5, 1, SCHIMMER)


def welpe(f):
    """(linke Kante, Höhe über dem Boden, Haltung, Bildnummer, nach links?)"""
    x = round(pfad(f, WEG)[0])
    hoch = 0
    for t0, t1, h in SPRUENGE:
        if t0 <= f < t1:
            hoch = round(h * math.sin(math.pi * (f - t0) / (t1 - t0)))
            return x, hoch, "geht", 0, t0 > 100
    links = 122 <= f < 204
    if 56 <= f < 68 or 112 <= f < 122 or 142 <= f < 154:
        return x, 0, "spielt", 0, links                 # duckt sich zum Sprung
    if f >= 220 or TREFFER + 10 <= f < FORT:
        return x, 0, "sitzt", (f // 5) % 2, links       # sitzt und wedelt
    bewegt = round(pfad(f + 1, WEG)[0]) != x or round(pfad(f - 1, WEG)[0]) != x
    return x, 0, ("geht" if bewegt else "steht"), (f // 3) % 2 if bewegt else 0, links


def extra(bild, f, leer):
    fleck(bild, f)
    if f < 14:
        return
    x, hoch, haltung, k, links = welpe(f)
    zeilen, farben = gestalt("husky", haltung, k)
    if TREFFER <= f < FORT + 6:                         # mitten im Licht: ganz grün
        farben = dict(farben, **GRUEN)
    bild.figur(x, 14 - len(zeilen) - hoch, zeilen, farben, spiegeln=links)


bilder = szene("kammer", [],
    [eff("ausruf", 44, 12, 22, 3), eff("frage", 82, 14, 31, 3), eff("stern", TREFFER + 2, 8, 12, 7),
     eff("stern", TREFFER + 5, 8, 24, 6), eff("herz", TREFFER + 14, 30, 15, 5), eff("frage", 214, 20, 22, 3)],
    ende=240, hinten=hinten, extra=extra)
