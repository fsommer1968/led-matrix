"""Mitten im Zimmer steht eine Schüssel mit heißem Brei, und der Kater schleicht um sie herum und traut sich nicht, eine Runde nach der anderen. Als er wieder einmal vorn vorbeikommt, sitzt plötzlich die Maus am Rand, pustet auf ihren Löffel und isst, und mit jeder Runde wird der Brei weniger, und als er sich endlich traut, ist die Schüssel leer."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _gestalten import maus
from _raffen import gerafft
from _truhe import kater

NAME = "heisser_brei"
TITEL = "Um den heißen Brei"
MODELL = "Opus 5.6"

WAND, BODEN = (70, 60, 150), (190, 116, 84)
BREI, BREI_H = (255, 214, 110), (255, 240, 180)
CX = 32
RUNDE = 46                                              # Bilder je Runde
START, HALT, SCHAUT, ENDE = 6, 190, 198, 254
MAUS_AB = 63                                            # hier läuft er vorn vorbei, danach sitzt sie da


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 10, WAND)
        b.rechteck(0, 10, 64, 6, BODEN)
        b.rechteck(0, 10, 64, 1, (230, 160, 120))


def ort(f):
    """Bahn des Katers: Ellipse um die Schüssel; liefert (x, y, vorn?)."""
    w = math.pi + 2 * math.pi * (min(f, HALT) - START) / RUNDE
    x, tiefe = CX + 22 * math.cos(w), math.sin(w)       # tiefe > 0 = hinten
    return x, 12.5 - 2.5 * tiefe, tiefe < 0


def schuessel(b, f, voll):
    b.rechteck(CX - 7, 9, 15, 1, (240, 246, 255))
    b.rechteck(CX - 7, 10, 15, 1, (90, 190, 255))
    b.rechteck(CX - 6, 11, 13, 1, (255, 255, 255))
    b.rechteck(CX - 5, 12, 11, 1, (90, 190, 255))
    b.rechteck(CX - 3, 13, 7, 1, (50, 130, 220))
    if voll > 0.05:                                     # der Breiberg
        h = round(3 * voll)
        for k in range(max(1, h)):
            w = 6 - 2 * k
            b.rechteck(CX - w, 8 - k, 2 * w + 1, 1, BREI_H if k == h - 1 else BREI)
    if voll > 0.4:                                      # er dampft
        for k in range(3):
            u = (f + 8 * k) % 24
            if u < 18:
                b.rechteck(CX - 3 + 3 * k + (u // 6) % 2, 5 - u // 5, 1, 2, (220, 226, 255))


def kater_malen(b, f):
    x, y, _ = ort(f)
    w = math.pi + 2 * math.pi * (min(f, HALT) - START) / RUNDE
    links = -math.sin(w) < 0                            # hinten läuft er nach links
    steht = f >= HALT
    kater(b, x, y, f, links=links and not steht, geht=START < f < HALT, augen="weit" if SCHAUT <= f < SCHAUT + 24 else "auf")


def extra(bild, f, leer):
    _, _, vorn = ort(f)
    voll = 1 if f < MAUS_AB else 1 - 0.34 * sum(f >= t for t in (MAUS_AB + 30, MAUS_AB + 70, MAUS_AB + 112))
    if not vorn and f < HALT:
        kater_malen(bild, f)
    schuessel(bild, f, voll)
    if f >= MAUS_AB:                                    # die Maus sitzt am Rand
        satt = f >= HALT - 6
        maus(bild, CX + 5, 8 + max(0, 4 - (f - MAUS_AB)), f, links=True, zu_=satt and (f // 12) % 2 == 0)
        if not satt:
            v = (f // 6) % 4
            lx, ly = (CX - 1, 5) if v in (1, 2) else (CX - 2, 7)
            bild.rechteck(lx, ly, 3, 1, (240, 246, 255))
            bild.rechteck(lx - 1, ly - 1, 2, 1, BREI_H)
            if v == 2:                                  # sie pustet
                bild.setze(lx - 3, ly - 1, (255, 255, 255))
                bild.setze(lx - 4, ly - 2, (255, 255, 255))
    if vorn or f >= HALT:
        kater_malen(bild, f)
    if SCHAUT <= f < SCHAUT + 22:
        ausruf(bild, 22, 0, (255, 230, 90))
    if f >= SCHAUT + 24:
        frage(bild, 21, 0, (255, 230, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
