"""Der Wanderer stapft durch den Tiefschnee und sinkt bei jedem Schritt ein Stückchen tiefer ein, bis nur noch seine Mütze über den Schnee wandert. Da hoppelt ein Hase ganz leicht obenauf vorbei, springt munter über die Mütze hinweg und ist schon wieder fort."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "tiefschnee_hut"
TITEL = "Nur noch die Mütze"
MODELL = "Opus 5.5"

OBEN = 10                                           # Schneedecke
SPUR = (160, 175, 215)
SINKT, TIEF, SCHRITT = 30, 7, 12                    # ab hier jeder Schritt tiefer, tiefste Stufe, Bilder je Schritt
WEISS = (240, 245, 255)
# Hase von rechts nach links: Landepunkte (Bild, linke Kante) und Höhe des Satzes dorthin
HASE = [(142, 66, 0), (152, 55, 3), (162, 45, 3), (182, 45, 0), (194, 26, 5), (204, 13, 3), (214, -12, 4)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=OBEN)


def wanderer_x(f):
    return -6 + f * 0.24


def tiefe(f):
    if f < SINKT:
        return 0
    return min(TIEF, 1 + (f - SINKT) // SCHRITT)


def hase(bild, f):
    if not HASE[0][0] <= f < HASE[-1][0]:
        return
    for (t0, x0, _), (t1, x1, bogen) in zip(HASE, HASE[1:]):
        if f < t1:
            p = (f - t0) / (t1 - t0)
            if x0 == x1:                                # hält an und wundert sich über die Mütze
                zeilen, farben = gestalt("hase", "maennchen" if f - t0 > 6 else "steht")
                x, y = x0 + 2, OBEN - 1
            else:
                zeilen, farben = gestalt("hase", "satz", 0 if p < 0.6 else 1)
                x, y = x0 + (x1 - x0) * p, OBEN - 1 - bogen * math.sin(math.pi * p)
            bild.figur(round(x), round(y) - len(zeilen) + 1, zeilen, farben, spiegeln=True)
            return


def extra(bild, f, leer):
    x = round(wanderer_x(f))
    s = tiefe(f)
    start = round(wanderer_x(SINKT))
    if x > start:                                       # Spur im Schnee hinter ihm
        bild.rechteck(start + 1, OBEN, x - start, 1, SPUR)
    k = (f // 6) % 2
    zeilen, farben = gestalt("wanderer", "geht", k)
    oben = 1 + s                                        # ganz unten schaut nur noch die Mütze heraus
    sichtbar = zeilen[:max(0, OBEN - oben)]
    bild.figur(x, oben, sichtbar, farben)
    if s >= 2 and f % SCHRITT < 3:                      # Schnee stiebt bei jedem Schritt
        bild.setze(x + 4 + f % SCHRITT, OBEN - 1, WEISS)
        bild.setze(x - 1 - f % SCHRITT, OBEN - 1, WEISS)
    hase(bild, f)


bilder = szene("kammer", [],
    [eff("frage", 82, 24, 17, 0), eff("frage", 170, 14, 56, 1)],
    ende=240, extra=extra, hinten=hinten)
