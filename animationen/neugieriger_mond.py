"""Der Mond will das Feuerwerk aus der Nähe sehen und sinkt immer tiefer, bis er unten im Schnee aufsitzt. Die Kinder staunen, stellen sich hintereinander auf und schieben ihn mit vereinten Kräften zurück an den Himmel."""
import math

from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "neugieriger_mond"
TITEL = "Der neugierige Mond"
MODELL = "Opus 5.5"

MOND = (["..mmmm.", ".mmm...", "mmm....", "mkm....", "mmmm...", "mmm....", ".mmm...", "..mmmm."],
        {"m": (255, 225, 120), "k": (60, 40, 10)})
SCHNEE = (245, 248, 255)
SINKT, SITZT, MERKEN, LOS, SCHUB, FREI, DAHEIM = 30, 110, 112, 126, 150, 182, 214
# Mond: (Bild, linke Kante, obere Zeile)
WEG = [(0, 3, 1), (SINKT, 3, 1), (55, 8, 2), (75, 13, 2), (95, 19, 4), (SITZT, 24, 6),
       (SCHUB, 24, 6), (SCHUB + 10, 23, 5), (SCHUB + 20, 22, 4), (FREI - 2, 21, 3), (FREI + 12, 13, 1), (DAHEIM, 3, 1),
       (240, 3, 1)]
KINDER = ["kind_rot", "kind_gelb", "kind_pink"]
VORN = [40, 47, 54]                                 # linke Kanten beim Zuschauen
SCHIEBEN = [28, 32, 36]                             # linke Kanten beim Schieben (bezogen auf den sitzenden Mond)
BUNT = [(255, 0, 160), (0, 200, 255), (120, 255, 80), (255, 140, 0)]


def mond(f):
    x, y = pfad(f, WEG)
    if SCHUB <= f < FREI:                               # ruckt bei jedem Schub
        u = (f - SCHUB) % 10
        if u < 3:
            y -= 1
    return round(x), round(y)


def hinten(bild, f, leer):
    x, y = mond(f)
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.figur(x, y, *MOND)


def extra(bild, f, leer):
    for i, t in enumerate(range(6, 240, 17)):           # Feuerwerk über dem Hang
        if not (SITZT + 8 < t < FREI):                  # während der Schieberei ist Pause
            blume(bild, f, t, 46 + (i * 7) % 15, 2 + i % 2, BUNT[i % 4], 3)
    if SITZT <= f < SITZT + 10:                         # Schnee stiebt beim Aufsetzen
        r = 1 + (f - SITZT) // 3
        for dx in (-1, 1):
            bild.setze(27 + dx * (3 + r), 13 - r // 2, SCHNEE)
    mx, my = mond(f)
    for i, name in enumerate(KINDER):
        if f < MERKEN:                                  # schauen dem Feuerwerk zu
            bild.figur(VORN[i], 6, *gestalt(name, "jubelt" if (f // 9 + i) % 5 == 0 else "steht"))
            continue
        if f < LOS:                                     # drehen sich um und staunen
            bild.figur(VORN[i], 6, *gestalt(name), spiegeln=True)
            continue
        if f < SCHUB:                                   # laufen zum Mond
            p = (f - LOS) / (SCHUB - LOS)
            x = round(VORN[i] + (SCHIEBEN[i] - VORN[i]) * p)
            bild.figur(x, 6, *gestalt(name, "geht", (f // 4) % 2), spiegeln=True)
            continue
        x = SCHIEBEN[i] + (mx - 24)
        if f < FREI:                                    # schieben hintereinander
            lehnt = 1 if (f - SCHUB) % 10 < 3 else 0
            haltung = "winkt" if i == 0 else "steht"
            bild.figur(x - lehnt, 6, *gestalt(name, haltung), spiegeln=True)
        else:                                           # jubeln dem Mond hinterher
            p = min(1, (f - FREI) / 10)                 # rücken auseinander, damit die Arme Platz haben
            x = round(SCHIEBEN[i] - 3 + (8 * i - 1 - 4 * i) * p)
            hops = 1 if (f // 6 + i) % 2 and f > FREI + 10 else 0
            bild.figur(x, 6 - hops, *gestalt(name, "jubelt" if hops else "steht"), spiegeln=True)


bilder = szene("kammer", [],
    [eff("ausruf", MERKEN, 14, 50, 0), eff("frage", 118, 10, 43, 0), eff("stern", FREI, 8, 22, 1),
     eff("herz", DAHEIM + 2, 26, 12, 2)],
    ende=240, hinten=hinten, extra=extra)
