"""Die Maus setzt sich auf einen gemütlichen Schneehaufen. Da öffnet der Haufen zwei gelbe Augen."""
from basis import WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "schneeeule"
TITEL = "Die Schnee-Eule"
MODELL = "Opus 5.5"

SITZT, AUGEN, FLIEHT, DREHT, FLIEGT = 76, 108, 138, 162, 206
SCHNEE, SCHATTEN, GELB_ = (235, 240, 255), (180, 192, 225), (255, 210, 0)
EULE = ["...wwwwwww...", "..wwwwwwwww..", ".wwwwwwwwwww.", ".wwwwwwwwwww.", ".wwwwwwwwwww.", "wwwwwwwwwwwww", "wwswwwwwwwsww", "wwwswwswwswww", "wwsswswwsswww", "wwwwsswwswwww", "swwwwwwwwwwws"]
FLUEGEL = ["w...........................w", "wwww.......wwwww.......wwww", "wwwwwwww..wwwwwww..wwwwwwww", "..wwwwwwwwwwwwwwwwwwwwwww..", "....wwwwwwwwwwwwwwwwwww....", "........wwwwwwwwwww........", "..........wwwwwww.........."]
FLUEGEL2 = ["...........wwwww...........", "..........wwwwwww..........", "........wwwwwwwwwww........", "....wwwwwwwwwwwwwwwwwww....", "..wwwwwwwwwwwwwwwwwwwwwww..", "wwwwwwww..wwwwwww..wwwwwwww", "www........wwwww........www"]
FE = {"w": SCHNEE, "s": SCHATTEN}


def augen(bild, x, y, blick=0, zu=False):
    for s in (0, 5):
        if zu:
            bild.rechteck(x + s, y + 1, 3, 1, (60, 60, 90))
        else:
            bild.rechteck(x + s, y, 3, 3, GELB_)
            bild.setze(x + s + 1 + blick, y + 1, (0, 0, 0))
    bild.rechteck(x + 3, y + 2, 2, 2, (40, 40, 50))


def extra(bild, f, leer):
    if f >= FLIEGT:                             # sie breitet die Flügel aus und schwebt davon
        x = round(zwischen(f, FLIEGT + 8, 246, 18, 70))
        z = FLUEGEL if f // 7 % 2 else FLUEGEL2
        oy = 1 if f // 7 % 2 else 0
        bild.figur(x, 3 + oy, z, FE)
        augen(bild, x + 10, 4 + oy, 1)
    else:
        bild.figur(26, 3, EULE, FE)
        if f < AUGEN:                           # noch sieht sie aus wie Schnee
            bild.rechteck(23, 12, 19, 2, SCHNEE)
        if f >= AUGEN:
            if DREHT <= f < DREHT + 24:         # der Kopf dreht sich einmal ganz herum
                k = (f - DREHT) // 4
                if k in (0, 5):
                    augen(bild, 28 + (-2 if k == 0 else 2), 5, -1 if k == 0 else 1)
                elif k in (1, 4):
                    bild.rechteck(26 if k == 1 else 35, 5, 2, 3, GELB_)
            else:
                blick = -1 if f < FLIEHT else 1 if f < DREHT else 0
                augen(bild, 28, 5, blick, zu=f < AUGEN + 6 or f % 40 in (0, 1, 2))
    if f < FLIEHT:                              # die Maus
        z, farben = gestalt("maeuschen", "sitzt" if f >= SITZT + 8 else "geht", 0)
        if f < SITZT - 12:
            x, y = round(zwischen(f, 6, SITZT - 12, -8, 16)), 14 - len(z) - f // 4 % 2
        elif f < SITZT:
            p = (f - SITZT + 12) / 12
            x, y = round(16 + 12 * p), round(14 - len(z) - 9 * p - 4 * p * (1 - p))
        else:
            x, y = 28, max(0, 3 - len(z) + 1)
        bild.figur(x, y, z, farben)
    elif f < FLIEHT + 40:
        z, farben = gestalt("maeuschen", "schreck" if f < FLIEHT + 8 else "geht", 0)
        u = f - FLIEHT
        x = round(28 + u * 1.1) if u >= 4 else 28
        y = round(min(14 - len(z), max(0, -2 + u * 0.1 * u * 0.2)))
        bild.figur(x, y - (f // 3 % 2 if u > 14 else 0), z, farben)


bilder = szene("schneefeld", [], [eff("herz", SITZT + 8, 20, 42, 1), eff("ausruf", AUGEN + 14, 20, 44, 0)], ende=250, extra=extra)
