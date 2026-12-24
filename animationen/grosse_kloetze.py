"""Vor der Maus steht ein Bild aus ein paar riesigen bunten Klötzen, und sie weiß nicht, was es sein soll. Sie hüpft, und die Klötze werden kleiner und mehr, sie hüpft noch einmal, und langsam erkennt man etwas Oranges mit zwei Ohren. Beim letzten Mal ist es der große Kater, er streckt ihr die Zunge heraus, und schnell hüpft sie alles wieder zurück."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _form import oval, strich
from _gestalten import maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schwenk import flaeche
from _spielkiste import vieleck
from basis import Bild

NAME = "grosse_kloetze"
TITEL = "Was ist das bloß?"
MODELL = "Opus 5.6"

GRUND, HINTER = (14, 22, 84), (40, 110, 190)
ORANGE, HELL, DUNKEL = (255, 140, 40), (255, 245, 230), (206, 90, 20)
X0 = 16                                      # das Bild reicht von hier bis zum rechten Rand
CX = 40
# ab wann welche Klotzgröße gilt
STUFEN = ((0, 16), (36, 8), (62, 4), (88, 2), (114, 1), (196, 2), (203, 4), (210, 8), (217, 16))
SPRUENGE = (28, 54, 80, 106, 190, 197, 204, 211)
KLAR, FLUCHT, ENDE = 114, 184, 242


def hinten(bild, f, leer):
    flaeche(leer, GRUND)
    flaeche(bild, GRUND)


def kater(f):
    """Der große Katerkopf in voller Schärfe."""
    b = Bild(HINTER)
    for s in (-1, 1):                                   # Ohren
        vieleck(b, [(CX + s * 14, -1), (CX + s * 14, 8), (CX + s * 3, 4)], ORANGE)
        vieleck(b, [(CX + s * 12.5, 2), (CX + s * 12, 7), (CX + s * 7, 5)], (255, 170, 160))
    oval(b, CX, 10, 15, 7.5, ORANGE)
    for x in (-3, 0, 3):                                # Streifen auf der Stirn
        b.rechteck(CX + x, 3, 1, 3 if x else 4, DUNKEL)
    oval(b, CX, 14, 7, 3, HELL)
    zu = KLAR < f and (f - KLAR) % 44 in (14, 15, 16)
    for s in (-1, 1):
        ex = CX + s * 8
        if zu:
            b.rechteck(ex - 2, 8, 5, 1, (90, 40, 20))
        else:
            oval(b, ex, 8, 2.6, 2, (150, 255, 130))
            b.rechteck(ex - (1 if f >= KLAR + 6 else 0), 6, 2, 4, (24, 12, 40))
            b.setze(ex, 7, (255, 255, 255))
        for k in (0, 1):                                # Schnurrhaare
            strich(b, [(CX + s * 10, 12 + k), (CX + s * 18, 11 + 2 * k)], (255, 255, 255))
    b.rechteck(CX - 1, 11, 3, 1, (255, 90, 130))
    b.setze(CX, 12, (255, 90, 130))
    for s in (-1, 1):                                   # er lächelt
        b.rechteck(CX + s * 2 - 1, 14, 3, 1, (150, 80, 60))
        b.setze(CX + s * 4, 13, (150, 80, 60))
    b.setze(CX, 13, (150, 80, 60))
    if KLAR + 24 <= f < KLAR + 52:                      # und streckt ihr die Zunge heraus
        b.rechteck(CX - 1, 14, 3, 2, (255, 100, 145))
        b.setze(CX, 14, (225, 70, 115))
    return b


def klotz(b, g):
    """Mittelt das Bild in Klötzen der Kante g und stuft die Farben grob."""
    if g == 1:
        return b
    aus = Bild(HINTER)
    for y0 in range(0, 16, g):
        for x0 in range(X0, 64, g):
            r = [0, 0, 0]
            for y in range(y0, y0 + g):
                for x in range(x0, x0 + g):
                    for k in range(3):
                        r[k] += b.px[y][x][k]
            aus.rechteck(x0, y0, g, g, tuple(min(255, round(v / g / g / 24) * 24) for v in r))
    return aus


FERTIG = {}


def extra(bild, f, leer):
    g = [k for t, k in STUFEN if f >= t][-1]
    schluessel = (g, f if g == 1 else 0)
    if schluessel not in FERTIG:
        FERTIG[schluessel] = klotz(kater(f if g == 1 else 0), g)
    b = FERTIG[schluessel]
    for y in range(16):
        for x in range(X0, 64):
            bild.px[y][x] = b.px[y][x]
    blitzt = any(0 <= f - t < 4 for t, _ in STUFEN[1:])
    bild.rechteck(X0 - 1, 0, 1, 16, (255, 255, 255) if blitzt else (255, 200, 90))      # der Bilderrahmen
    if blitzt:
        bild.rechteck(X0, 0, 48, 1, (255, 255, 255))
        bild.rechteck(X0, 15, 48, 1, (255, 255, 255))
    bild.rechteck(0, 14, X0 - 1, 1, (238, 242, 255))
    bild.rechteck(0, 15, X0 - 1, 1, (150, 168, 226))
    x = wegpunkt(f, ((0, 3), (16, 8), (KLAR + 24, 8), (KLAR + 34, 5), (FLUCHT, 5), (FLUCHT + 5, 8)))
    y = 13
    for t in SPRUENGE:
        hoch, lang = (4, 8) if t < KLAR else (3, 6)
        if t <= f < t + lang:
            y = 13 - round(hoch * math.sin(math.pi * (f - t) / lang))
    if KLAR + 24 <= f < FLUCHT:                         # sie zittert vor Schreck
        x += (f // 2) % 2
    maus(bild, x, y, f, schal=(90, 230, 140))
    if any(a <= f < a + 18 for a in (12, 42, 68)):
        frage(bild, 7, 2)
    if KLAR + 6 <= f < KLAR + 24:
        ausruf(bild, 8, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
