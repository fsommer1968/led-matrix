"""Der Wolf zieht sich ein weißes Schaffell über und schleicht sich mitten in die Herde, da kichern die Schafe. Eines nach dem anderen klappt sein Fell zurück, und darunter stecken lauter Wölfe, und alle lachen."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _stell import platzer, zu

NAME = "wolfspelz"
TITEL = "Der Wolf im Schafspelz"
MODELL = "Opus 5.6"

HIMMEL = (44, 86, 178)
# Blick nach rechts
WOLF = [".........g.g.", ".........ggg.", "g.......ggkgg", "gg......ggggn", ".gggggggggww.", "..gggggggg...", "..gggggggg...", "..gg....gg...", "..gg....gg..."]
SCHAF = ["...wwwwww....", "..wwwwwwwwtt.", ".wwwwwwwwftkf", ".wwwwwwwwfffn", ".wwwwwwwwwff.", ".wwwwwwwwww..", "..wwwwwwww...", "..ss....ss...", "..ss....ss..."]
C = {"g": (150, 160, 196), "k": (15, 12, 30), "n": (30, 20, 40), "w": (252, 252, 255), "f": (250, 205, 180), "s": (120, 96, 120), "t": (252, 252, 255), "r": (230, 50, 80)}
FELL = [".wwwww.", "wwwwwww", "wwwwwww"]                # das abgelegte Fell
PLATZ = [31, 44, 57]                                    # die drei Schafe
SCHLUPF, DRIN, MITTEN, KICHERT, KLAPP, SELBST, LACHT, ENDE = 34, 60, 96, 106, (122, 138, 154), 176, 190, 246


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def tier(bild, x, y, wolf, f, links=False, versatz=0, froh=False, huelle=0.0, geht=False, augen=None):
    """Ein Schaf oder ein Wolf; huelle > 0: das Fell ist so weit zurückgeklappt."""
    z = list(WOLF if wolf else SCHAF)
    if geht and (f // 4) % 2:
        z[8] = "...gg..gg...." if wolf else "...ss..ss...."
    if froh and (f // 7) % 2 or zu(f, 48, 6 + versatz):
        z[2] = z[2].replace("k", "n" if wolf else "s")
        if not wolf and froh:
            z[2] = z[2].replace("s", "k")
    if froh and wolf:                                   # das Maul steht offen
        z[4] = z[4].replace("ww.", "rr.")
    mal(bild, x, y, z, C, links)
    if huelle > 0:                                      # das Fell liegt nur noch hinten auf dem Rücken
        s = 1 if links else -1
        bild.figur(round(x + s * (1 + 2.5 * huelle)) - 3, round(y) - 7, FELL if huelle < 1 else FELL[:2], C)


def schafe(bild, f):
    for n, x in enumerate(PLATZ):
        t = KLAPP[2 - n]
        wolf = f >= t
        kichert = KICHERT <= f < t
        hoch = 0
        dx = 0
        if kichert:
            dx = (f // 3 + n) % 2                       # sie prusten schon los
        if t <= f < t + 8:
            hoch = round(3 * math.sin(math.pi * (f - t) / 8))
        elif f >= LACHT:
            hoch = 1 if (f // 7 + n) % 2 else 0
        links = n > 0 if f < DRIN else True
        tier(bild, x + dx, 13 - hoch, wolf, f, links, 12 * n, froh=f >= t + 8 or kichert, huelle=min(1, 0.3 + (f - t) / 10) if wolf else 0)
        platzer(bild, f, t, x, 7, (255, 255, 255), 7, 9)


def held(bild, f):
    if f < DRIN:
        x = -8 + 20 * weich(f, 2, SCHLUPF - 6)
        geht = f < SCHLUPF - 6
        if f < SCHLUPF + 12:
            tier(bild, x, 13, True, f, geht=geht)
        else:                                           # hinein in den Pelz
            tier(bild, x + (f // 2) % 2, 13, False, f)
        if f < SCHLUPF + 12:                            # das Fell hängt erst im Maul, dann fliegt es über ihn
            if f < SCHLUPF:
                bild.figur(round(x) + 5, 10, [r[:5] for r in FELL], C)
            else:
                p = (f - SCHLUPF) / 12
                bild.figur(round(x + 5 - 9 * p), round(10 - 5 * p - 12 * p * (1 - p)), FELL, C)
        return
    p = weich(f, DRIN, MITTEN)                          # auf Zehenspitzen zur Herde
    x = 12 + 5 * p
    if f < SELBST:
        geht = 0 < p < 1
        tier(bild, x, 13 - (1 if geht and (f // 8) % 2 else 0), False, f, geht=geht)
        if KLAPP[0] <= f:                               # ihm fällt die Kinnlade herunter
            bild.rechteck(round(x) + 4, 11, 2, 1, C["r"])
    else:
        t = SELBST
        hoch = round(3 * math.sin(math.pi * (f - t) / 8)) if f < t + 8 else 1 if (f // 7) % 2 and f >= LACHT else 0
        tier(bild, x, 13 - hoch, True, f, froh=f >= LACHT, huelle=min(1, 0.3 + (f - t) / 10))
        platzer(bild, f, t, x, 7, (255, 255, 255), 7, 9)


def extra(bild, f, leer):
    schafe(bild, f)
    held(bild, f)


bilder = szene("kammer", [], [eff("ausruf", KLAPP[0] + 6, 14, 24, 0), eff("frage", KLAPP[2] + 8, 14, 23, 0), eff("herz", LACHT + 8, 34, 24, 3)], ende=ENDE, hinten=hinten, extra=extra)
