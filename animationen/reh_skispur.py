"""Ein Skifahrer gleitet über die verschneite Lichtung und hinterlässt eine glatte Spur, in die ein neugieriges Reh hineinstapft. Prompt rutscht es auf allen vieren breitbeinig die Spur entlang, rappelt sich auf und hüpft dem Skifahrer lieber im Bogen hinterher."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "reh_skispur"
TITEL = "Glatte Spur"
MODELL = "Opus 5.5"

SPUR = (150, 165, 215)
DREHT, WEITER = 140, 175
RUTSCH, LIEGT, AUF, HOPS = 100, 140, 178, 192
WZ, WF = gestalt("wanderer")
SKI = (WZ + ["oooooooo"], {**WF, "o": (255, 150, 0)})        # Wanderer mit Skiern
RF = {"f": (66, 39, 14), "d": (33, 18, 7), "e": (66, 39, 14), "a": (20, 8, 2), "k": (20, 8, 2), "w": (255, 255, 255)}
REH = ([".......e.e", ".......fff", ".......fafk", "wffffffff.", "wffffffff.", ".f.d..d.f.", ".f.d..d.f."],
       [".......e.e", ".......fff", ".......fafk", "wffffffff.", "wffffffff.", "..fd..fd..", ".f..d..d.f"])
GRAETSCHT = ([".........e.e", ".........fff", ".........fafk", "..wffffffff.", "..wffffffff.", ".f.d....d.f.", "f..........f"],
             [".........e.e", ".........fff", ".........fafk", "..wffffffff.", ".fwffffffff.", "f..d....d..f", "............"])
FLACH = [".........e.e", ".........fff", ".........fafk", "..wffffffff.", "ffwffffffffff"]
SKIWEG = [(0, -10), (50, 44), (WEITER, 44), (215, 70)]
REHWEG = [(40, -12), (RUTSCH, 10), (RUTSCH + 12, 11), (LIEGT, 27), (HOPS, 27), (238, 62)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def weg(f, punkte):
    return round(pfad(f, [(t, x, 0) for t, x in punkte])[0])


def extra(bild, f, leer):
    sx = weg(f, SKIWEG)
    weit = min(sx, 44) if f < WEITER else 64
    if weit > 0:                                    # die Spur bleibt hinter ihm liegen
        bild.rechteck(0, 14, weit + 1, 1, SPUR)
    zeilen, farben = SKI
    bild.figur(sx, 4, zeilen, farben, spiegeln=DREHT <= f < WEITER)
    if (f < 50 or f >= WEITER) and (f // 8) % 2:    # stößt sich mit dem Stock ab
        bild.setze(sx + 6, 12, WF["g"])
    rx = weg(f, REHWEG)
    if f < 40:
        return
    if f < RUTSCH:                                  # stapft in der Spur heran
        bild.figur(rx, 7, REH[(f // 6) % 2], RF)
    elif f < LIEGT:                                 # rutscht breitbeinig auf allen vieren
        bild.figur(rx - 1, 7, GRAETSCHT[(f // 4) % 2], RF)
    elif f < AUF:
        bild.figur(rx - 1, 9, FLACH, RF)
    elif f < HOPS:
        bild.figur(rx, 7, REH[0], RF)
    else:                                           # hüpft in Bögen hinterher
        u = (f - HOPS) % 15
        bild.figur(rx, 7 - round(3 * math.sin(math.pi * u / 15)), REH[1 if u < 8 else 0], RF)


bilder = szene("kammer", [],
    [eff("ausruf", RUTSCH + 2, 14, 18, 0), eff("frage", LIEGT + 8, 28, 36, 1), eff("herz", DREHT + 6, 26, 50, 0)],
    ende=240, extra=extra, hinten=hinten)
