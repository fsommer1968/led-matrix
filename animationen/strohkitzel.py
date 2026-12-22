"""Das Kind in der Krippe weint, und die drei Könige halten ihm eine Truhe, einen Kelch und eine Krone hin, doch nichts hilft. Da kommt die Maus mit einem einzigen Strohhalm und kitzelt es an der Nase, und es lacht."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _form import mal, strich
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "strohkitzel"
TITEL = "Der Strohhalm"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (36, 30, 100), (206, 154, 80), (142, 96, 58)
HOLZ, HOLZ_D, HEU, DECKE, HAUT = (186, 112, 54), (126, 70, 34), (255, 222, 100), (80, 165, 250), (252, 214, 180)
GOLD = (255, 205, 50)
KOENIG = ["g.g.g.", "ggggg.", ".hhhh.", ".hhkh.", ".bbbb.", "rrbbr.", "rrrrrh", "rrrrr.", "rrrrr.", "rrrrr.", "rrrrr."]
KOENIGE = ({"r": (225, 40, 70), "h": (246, 205, 170), "b": (235, 235, 245)},
           {"r": (50, 130, 240), "h": (190, 124, 80), "b": (60, 36, 40)},
           {"r": (170, 80, 220), "h": (240, 196, 156), "b": (170, 90, 40)})
GABEN = (["yyyy", "rrrr", "rrrr"], ["ggg", "ggg", ".g.", "ggg"], ["y.y.y", "yyyyy", "yyyyy"])
GF = {"g": (255, 205, 50), "y": (255, 225, 90), "r": (220, 60, 60)}
PLATZ = (27, 16, 5)                                     # vorn, Mitte, hinten; nach jeder Gabe rücken alle auf
KX = 45                                                 # Mitte des Kindergesichts
BEGINN, TAKT, MAUSZEIT, KITZELT, LACHT, ENDE = 14, 34, 118, 146, 172, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)


def kind(bild, f):
    """Großes Kindergesicht im Heu, dahinter die Decke und der Trog."""
    lacht = f >= LACHT
    kitzelt = KITZELT <= f < LACHT
    zappelt = (f // 3) % 2 if not kitzelt and f < KITZELT and (f // 12) % 3 else huepft(f, 1, 5) if lacht else 0
    y = 3 - zappelt
    bild.rechteck(KX - 6, 9, 18, 1, HEU)
    bild.rechteck(KX + 4, 8, 7, 2, DECKE)
    bild.rechteck(KX - 2, y, 5, 1, HAUT)
    bild.rechteck(KX, y - 1, 2, 1, (170, 104, 56))      # ein einziges Löckchen
    bild.setze(KX - 1, y, (170, 104, 56))
    bild.rechteck(KX - 3, y + 1, 7, 5, HAUT)
    bild.rechteck(KX - 2, y + 6, 5, 1, HAUT)
    dunkel = (50, 30, 60)
    if lacht:
        for s in (-1, 1):                               # lachende Augen
            bild.setze(KX + 2 * s, y + 2, dunkel)
            bild.setze(KX + 2 * s - 1, y + 3, dunkel)
            bild.setze(KX + 2 * s + 1, y + 3, dunkel)
        bild.rechteck(KX - 1, y + 5, 3, 2 if (f // 5) % 2 else 1, (220, 50, 70))
    elif kitzelt:                                       # schielt auf den Halm
        for s in (-1, 1):
            bild.rechteck(KX + 2 * s - (1 if s < 0 else 0), y + 2, 2, 2, (255, 255, 255))
            bild.setze(KX + 2 * s - (0 if s < 0 else 0), y + 3, dunkel)
        bild.rechteck(KX, y + 5, 1, 1, (200, 70, 80))
    else:                                               # weint
        for s in (-1, 1):
            bild.setze(KX + 2 * s, y + 2, dunkel)       # fest zugekniffen: > <
            bild.setze(KX + s, y + 3, dunkel)
            bild.setze(KX + 2 * s, y + 4, dunkel)
        bild.rechteck(KX - 1, y + 5, 3, 2 if zappelt else 1, (200, 40, 60))
        for s, k in ((-4, 0), (4, 7)):
            u = (f + k) % 14
            bild.rechteck(KX + s + (s // 4) * (u // 6), y + 3 + u // 4, 1, 2, (130, 205, 255))
    bild.setze(KX, y + 4, (255, 150, 140))              # Nase
    bild.rechteck(KX - 6, 10, 18, 3, HOLZ)
    bild.rechteck(KX - 4, 13, 14, 1, HOLZ_D)


def extra(bild, f, leer):
    kind(bild, f)
    runde = min(3, max(0, (f - BEGINN) // TAKT))        # so viele Könige waren schon vorn
    u = f - BEGINN - runde * TAKT if BEGINN <= f and runde < 3 else 0
    wechsel = weich(u, TAKT - 14, TAKT)
    for n in sorted(range(3), key=lambda n: (n - runde) % 3):
        reihe = (n - runde) % 3
        if reihe == 0:                                  # geht hinter den anderen zurück ans Ende
            x = PLATZ[0] + (PLATZ[2] - PLATZ[0]) * wechsel
        else:
            x = PLATZ[reihe] + (PLATZ[reihe - 1] - PLATZ[reihe]) * wechsel
        geht = 0 < wechsel < 1
        y = 13 - ((f // 3) % 2 if geht else huepft(f + 4 * n, 1, 7) if f >= LACHT + 4 else 0)
        z = list(KOENIG)
        if zu(f, 54, 12 + 15 * n):
            z[3] = ".hhhh."
        zurueck = reihe == 0 and geht
        mal(bild, x, y, z, {**KOENIGE[n], "g": GOLD, "k": (20, 14, 40)}, zurueck)
        zeigt = reihe == 0 and BEGINN <= f and runde < 3 and 2 < u < TAKT - 16
        mal(bild, x - 5 if zurueck else x + 5 + (1 if zeigt else 0), y - (4 + (u // 4) % 2 if zeigt else 2), GABEN[n], GF)
    # die Maus mit dem Strohhalm
    if f >= MAUSZEIT:
        p = weich(f, MAUSZEIT, KITZELT - 12)
        q = min(1, max(0, (f - KITZELT + 12) / 10))
        x = 70 - 6 * p - 8 * q
        y = 13 - (f // 3) % 2 if q == 0 else 13 - 6 * q - 5 * math.sin(math.pi * q)
        if f >= LACHT + 4:
            y = 7 - huepft(f, 2, 8)
        maus(bild, x, y, f, True)
        if q >= 1:                                      # die Halmspitze wandert an der Nase
            z = (f // 3) % 2 if f < LACHT + 24 else -2
            strich(bild, [(x - 3, y), (KX + 1 if f < LACHT + 24 else KX + 5, 7 + z)], HEU)
        else:
            strich(bild, [(x - 3, y - 1), (x - 8, y - 4)], HEU)


bilder = gerafft(szene("kammer", [], [eff("ausruf", MAUSZEIT + 8, 12, 53, 0), eff("herz", LACHT + 8, 24, 38, 4), eff("herz", LACHT + 30, 24, 29, 1)], ende=ENDE, hinten=hinten, extra=extra), 200)
