"""Der großen Uhr ist kurz vor Mitternacht der lange Zeiger heruntergefallen. Da springt die Maus hinauf, hält sich in der Mitte fest, macht sich ganz lang und ist der Mauszeiger, sie streckt sich höher und höher bis zur Zwölf, und das Feuerwerk geht los."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _raritaeten import ring
from _strahlen import strahlen

NAME = "mauszeiger"
TITEL = "Der Mauszeiger"
MODELL = "Opus 5.6"

NACHT = (12, 18, 74)
CX, CY, R = 32, 7.5, 7.7
BLATT, RAND, MARKE = (40, 60, 170), (255, 200, 70), (240, 244, 255)
FELL, ROSA, TINTE = (206, 210, 232), (255, 120, 160), (18, 12, 34)
FAELLT, LIEGT, SPRUNG, DRAN, STRECKT, ZWOELF, ENDE = 30, 48, 70, 86, 96, 158, 254
VON = -math.pi / 3                                      # hier, bei zehn vor zwölf, hing der lange Zeiger
KOPF = ["a...a", "abbba", "bkbkb", ".bnb."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, 14, 64, 1, (225, 232, 250))
        b.rechteck(0, 15, 64, 1, (120, 136, 192))


def zeiger(b, x, y, w, lang, farbe, breit=False):
    for k in range(round(lang * 2) + 1):
        q = k / 2
        b.setze(x + q * math.sin(w), y - q * math.cos(w), farbe)
        if breit and q < lang - 1.5:
            b.setze(x + q * math.sin(w) + math.cos(w) * 0.8, y - q * math.cos(w) + math.sin(w) * 0.8, farbe)


def extra(bild, f, leer):
    los = f >= ZWOELF
    for k in range(6):                                  # Sterne
        bild.setze((5, 13, 20, 46, 54, 60)[k], (3, 8, 1, 2, 7, 4)[k], (150, 160, 230))
    if los:
        for n, (dt, x, y, c) in enumerate(((2, 9, 4, (255, 90, 110)), (12, 55, 4, (255, 214, 60)), (26, 14, 6, (110, 220, 255)), (38, 51, 6, (150, 240, 120)), (52, 8, 5, (255, 130, 220)), (62, 56, 5, (255, 160, 60)))):
            strahlen(bild, f, ZWOELF + dt, x, y, ((255, 250, 210), c), r=4, grund=NACHT, dauer=32)
    scheibe(bild, CX, CY, R, BLATT)
    ring(bild, CX, CY, R, R, RAND)
    for k in range(12):                                 # Stundenmarken, oben die Zwölf
        w = k * math.pi / 6
        c = MARKE if k else (255, 236, 120)
        bild.setze(CX + 6.1 * math.sin(w), CY - 6.1 * math.cos(w), c)
    if los and (f // 6) % 2:
        bild.rechteck(31, 1, 3, 1, (255, 240, 120))
    # kurzer Zeiger steht schon fast auf der Zwölf
    zeiger(bild, CX, CY, -0.12 * (1 - weich(f, STRECKT, ZWOELF)), 3.5, (255, 214, 90))
    # der lange Zeiger löst sich und fällt in den Schnee
    weiss = (255, 110, 70)
    if f < FAELLT:
        w = VON + (0.12 if f > FAELLT - 14 and (f // 2) % 2 else 0)
        zeiger(bild, CX, CY, w, 6, weiss, True)
    elif f < LIEGT:
        p = (f - FAELLT) / (LIEGT - FAELLT)
        x, y = bogen(p, CX - 3, 6, 15, 13, 0.6)
        zeiger(bild, x + 3 * math.cos(p * 5), y, VON - p * 5.4, 6, weiss, True)
    else:
        bild.rechteck(12, 13, 7, 1, weiss)
    # die Maus springt hinauf und wird zum Zeiger
    if f < DRAN:
        if f < SPRUNG:
            x, y = 54 + 14 * (1 - weich(f, 4, 24)) - 6 * weich(f, LIEGT + 4, SPRUNG - 2), 13
        else:
            x, y = bogen((f - SPRUNG) / (DRAN - SPRUNG), 48, 13, CX - 2, 9, 1.6)
        maus(bild, x, y, f, links=True)
        if FAELLT <= f < LIEGT + 10:
            ausruf(bild, 54, 3)
    else:
        w = VON * (1 - weich(f, STRECKT, ZWOELF))
        zittert = 0.06 * math.sin(f * 1.1) * (1 - weich(f, ZWOELF - 10, ZWOELF)) if f > STRECKT + 20 else 0
        w += zittert
        lang = 3 + 1.6 * weich(f, STRECKT, ZWOELF)      # sie wird immer länger
        z = list(KOPF)
        if los and (f // 9) % 2 or f % 47 in (5, 6, 7):
            z[2] = "bbbbb"
        wedel = (f // 8) % 2                            # Füße und ein kurzer Ringelschwanz
        for dx, dy in ((2, 9), (3, 10), (4, 10 - wedel)):
            bild.setze(CX + dx, dy, ROSA)
        bild.setze(CX - 1, 9, FELL)
        bild.setze(CX + 1, 9, FELL)
        if los:                                         # geschafft: sie wirft die Arme hoch
            for s in (-1, 1):
                bild.setze(CX + 2 * s, 6, FELL)
                bild.setze(CX + 3 * s, 5 + (wedel if s > 0 else 1 - wedel), FELL)
        for q in range(round(lang * 2) + 1):            # der Leib von der Mitte bis zum Kopf, das Gesicht bleibt aufrecht
            bild.rechteck(round(CX + q / 2 * math.sin(w)) - 1, round(8 - q / 2 * math.cos(w)), 3, 1, FELL)
        mal(bild, CX + lang * math.sin(w) + 0.5, 9 - lang * math.cos(w) - 0.6, z, {"a": ROSA, "b": FELL, "k": TINTE, "n": ROSA})


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
