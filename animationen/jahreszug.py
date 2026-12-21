"""Um Mitternacht fährt die kleine Lok durchs Bild, und aus jedem Wagen schaut ein anderes Tier und winkt. Hinter dem letzten Wagen steigen bunte Raketen auf."""
from szene import blume, gestalt, szene
from _winterbild import winterhimmel

NAME = "jahreszug"
TITEL = "Der Neujahrszug"
MODELL = "Opus 5.5"

SCHIENE, WAGEN, RAND, RAD = (110, 110, 135), (0, 90, 200), (255, 200, 0), (90, 90, 110)
LOK, LF = gestalt("lok")
KOEPFE = ((gestalt("katze", "sitzt")[0][:4], gestalt("katze")[1]), (gestalt("welpe")[0][:4], gestalt("welpe")[1]),
          (gestalt("hase", "maennchen")[0][:5], gestalt("hase")[1]))
LANG = 19 + 3 * 12                                  # Lok und drei Wagen
FEUER = ((40, 4, (255, 0, 160)), (76, 4, (0, 200, 255)), (112, 3, (255, 200, 0)), (148, 4, (0, 230, 80)),
         (184, 3, (190, 90, 255)), (214, 4, (255, 60, 0)))
STEIGT = 12


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(0, 13, 64, 1, SCHIENE)


def zug_x(f):
    """Linke Kante des letzten Wagens: der Zug fährt langsam von links nach rechts durch."""
    return round(-LANG + (64 + LANG + 8) * f / 240)


def extra(bild, f, leer):
    x0 = zug_x(f)
    for k in range(3):                              # drei Wagen, das erste Tier sitzt vorn
        wx = x0 + (2 - k) * 12
        kopf, farben = KOEPFE[k]
        hoch = 1 if (f // 6 + k) % 3 == 0 else 0    # winkt mit Kopfnicken
        bild.figur(wx + (10 - len(kopf[0])) // 2, 8 - len(kopf) - hoch, kopf, farben)
        bild.rechteck(wx, 8, 10, 4, WAGEN)
        bild.rechteck(wx, 8, 10, 1, RAND)
        bild.setze(wx + 2, 12, RAD)
        bild.setze(wx + 7, 12, RAD)
        bild.rechteck(wx + 10, 10, 2, 1, RAD)       # Kupplung
    bild.figur(x0 + 36, 4, LOK, LF)
    for t, y, c in FEUER:                           # hinter dem letzten Wagen steigen Raketen auf
        u = f - (t - STEIGT)
        sx = zug_x(t - STEIGT) - 2
        if 0 <= u < STEIGT and 0 <= sx < 64:
            bild.setze(sx, 10 - (10 - y) * u // STEIGT, (255, 220, 150))
            bild.setze(sx, 11 - (10 - y) * u // STEIGT, (120, 60, 0))
        if 0 <= sx < 64:
            blume(bild, f, t, sx, y, c, 3)


bilder = szene("kammer", [], [], ende=240, hinten=hinten, extra=extra)
