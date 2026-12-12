"""Eisdisco auf dem See: bunte Scheinwerfer, eine Glitzerkugel, und alle laufen im Takt hin und her. Nur einer fährt immer rückwärts – und kommt trotzdem als Erster an."""
import math

from basis import BUNT, WEISS
from szene import L, P, R, eff, fig, szene

NAME = "eisdisco"
TITEL = "Die Eisdisco"
MODELL = "Opus 5.5"

TAKT = 40


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, (6, 4, 20))
        b.rechteck(0, 11, 64, 1, (200, 230, 255))
        b.rechteck(0, 12, 64, 4, (90, 130, 200))
        b.linie(32, 0, 32, 1, (120, 120, 130))


def extra(bild, f, leer):
    for k in range(3):                                  # die Scheinwerfer
        w = math.sin(f / 14 + k * 2.1)
        x = round(32 + 26 * w)
        farbe = BUNT[(f // 20 + k * 3) % len(BUNT)]
        for y in range(12, 16):
            bild.setze(x + (y - 12) - 1, y, farbe)
            bild.setze(x + (y - 12), y, farbe)
    bild.kreis(32, 3, 1, (200, 200, 210))               # die Glitzerkugel
    bild.setze(31 + (f // 3) % 3, 2 + (f // 5) % 3, WEISS)


def laeufer(name, x0, rueck=False):
    bahn = []
    for t in range(0, 241, TAKT):
        rechts = (t // TAKT) % 2 == 0
        blick = (L if rechts else R) if rueck else (R if rechts else L)
        bahn.append(P(t, x0 + (0 if rechts else 16), y=12, **blick))
    return fig(name, *bahn)


bilder = szene("kammer", [laeufer("laeufer", 6), laeufer("laeuferin", 20), laeufer("kind_pink", 34, rueck=True), laeufer("kind_gelb", 46)],
               [eff("note", t, 30, 26, 4) for t in range(10, 230, 36)] + [eff("frage", 90, 24, 42, 0), eff("herz", 200, 30, 42, 0)],
               ende=240, hinten=hinten, extra=extra)
