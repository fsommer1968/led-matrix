"""Dem Christbaum fehlt die Spitze, und die Maus schaut ratlos hinauf, da kugelt der Igel in den Topf mit dem Goldglitzer und hüpft goldglänzend wieder heraus. Er springt auf das dicke Kissen, fliegt im hohen Bogen nach oben und sitzt als stachliger Stern auf dem Baum."""
import math

from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import glanz, mal, tannenbaum
from _gestalten import maus
from _stell import platzer, zu

NAME = "goldigel"
TITEL = "Der goldene Igel"
MODELL = "Opus 5.6"

WAND = (66, 34, 92)
GOLD, GOLD_H = (255, 200, 40), (255, 245, 170)
IGEL = ["..s.s.s...", ".sdsdsds..", "sdsdsdshh.", "dsdsdshkhh", "sdsdshhhhn", ".h.h..h.h."]
IF = {"s": (185, 118, 66), "d": (120, 70, 44), "h": (250, 212, 160), "k": (20, 10, 20), "n": (20, 10, 20)}
TX, KISSEN = 48, 31                                     # Baum und Kissen
SCHAUT, ROLLT, REIN, RAUS, PLUMPS, HOCH, OBEN, ENDE = 26, 46, 62, 90, 108, 112, 138, 248


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, (170, 95, 40))
        b.rechteck(0, 15, 64, 1, (100, 52, 20))
    tannenbaum(bild, TX, 5, 12)
    for n, (dx, dy) in enumerate(((0, 8), (-3, 11), (3, 11))):
        c = ((240, 50, 60), (70, 170, 255), (255, 90, 170))[n]
        bild.rechteck(TX + dx, dy, 2, 2, c)
        bild.setze(TX + dx, dy, (255, 220, 230))
    # das Kissen, es gibt nach
    drueck = PLUMPS - 2 <= f < HOCH
    bild.rechteck(KISSEN - 5, 12 if drueck else 11, 11, 2 if drueck else 3, (225, 50, 75))
    bild.rechteck(KISSEN - 4, 12 if drueck else 11, 9, 1, (255, 130, 140))
    bild.setze(KISSEN - 6, 13, GOLD)
    bild.setze(KISSEN + 6, 13, GOLD)


def topf(bild, f):
    dx = (f // 2) % 2 if REIN <= f < RAUS else 0
    bild.rechteck(12 + dx, 9, 9, 5, (50, 125, 235))
    bild.rechteck(11 + dx, 8, 11, 1, (130, 190, 255))
    bild.rechteck(15 + dx, 10, 3, 3, GOLD)              # ein Stern ist darauf
    bild.setze(16 + dx, 11, GOLD_H)
    if f < REIN or f >= RAUS:
        bild.rechteck(13, 7, 7, 1, GOLD)
        bild.setze(15, 7, GOLD_H)


def kugeligel(bild, x, y, w, gold, gross=False):
    """Eingerollt: runde Mitte und acht Stacheln."""
    c, d = (GOLD, GOLD_H) if gold else (IF["s"], IF["d"])
    scheibe(bild, x, y, 2, c)
    for k in range(8):
        u = w + k * math.pi / 4
        for r in ((3, 4) if gross and k % 2 == 0 else (3,)):
            bild.setze(x + r * math.cos(u), y + r * math.sin(u), d if k % 2 else c)
    if not gold:
        bild.setze(x + math.cos(w), y + math.sin(w), d)
        bild.setze(x - math.cos(w), y - math.sin(w), d)


def extra(bild, f, leer):
    if f < ROLLT:                                       # der Igel kommt und schaut hinauf
        x = -7 + 13 * weich(f, 0, SCHAUT)
        z = list(IGEL)
        if f < SCHAUT and (f // 4) % 2:
            z[5] = "h.h..h.h.."
        if zu(f, 60, 36):
            z[3] = z[3].replace("k", "h")
        mal(bild, x, 13, z, IF)
        topf(bild, f)
    elif f < REIN:
        p = (f - ROLLT) / (REIN - ROLLT)
        x, y = bogen(p, 6, 10, 16, 8, 3)
        kugeligel(bild, x, max(3.4, y), f * 0.5, False)
        topf(bild, f)
    elif f < RAUS:                                      # es rumort und glitzert
        topf(bild, f)
        for k in range(7):
            q = ((f + 4 * k) % 16) / 16
            x, y = bogen(q, 16 + (k - 3), 7, 16 + (k - 3) * 2.6, 8, 4 + k % 2)
            bild.setze(x, y, GOLD if k % 2 else GOLD_H)
    else:
        if f < PLUMPS:
            p = (f - RAUS) / (PLUMPS - RAUS)
            x, y = bogen(p, 16, 5, KISSEN, 9, 2)
        elif f < HOCH:
            x, y = KISSEN, 9
        else:
            p = min(1, (f - HOCH) / (OBEN - HOCH))
            x, y = bogen(p, KISSEN, 9, TX, 3, 3)
        topf(bild, f)
        sitzt = f >= OBEN
        kugeligel(bild, round(x), round(y), 0 if sitzt else f * 0.4, True, sitzt and (f // 12) % 2 == 0)
        if not sitzt:                                   # eine Spur aus Glitzer
            for k in range(1, 4):
                if (f + k) % 2:
                    bild.setze(x - 3 - k, y + k % 3, GOLD_H)
        if f > OBEN + 14:                               # er schaut heraus und zwinkert
            bild.rechteck(TX - 1, 2, 3, 3, IF["h"])
            if not zu(f, 44, 20):
                bild.setze(TX - 1, 2, IF["k"])
                bild.setze(TX + 1, 2, IF["k"])
            bild.setze(TX, 3, (240, 70, 90))
            for n in range(3):
                glanz(bild, f + 8 * n, TX + (0, -3, 3)[n], (7, 9, 10)[n])
    maus(bild, 60, 13 - (huepft(f, 2) if f > OBEN + 4 else 0), f, True)
    platzer(bild, f, REIN, 16, 6, GOLD, 6, 12)
    platzer(bild, f, OBEN, TX, 3, GOLD, 9, 12)


bilder = szene("kammer", [], [eff("frage", 14, 26, 58, 2), eff("ausruf", PLUMPS + 4, 16, 60, 1), eff("herz", OBEN + 30, 26, 59, 4)], ende=ENDE, hinten=hinten, extra=extra)
