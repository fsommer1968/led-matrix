"""Der Christbaum wartet am Straßenrand auf die Müllabfuhr. Als sie kommt, haben die Rehe nur noch das Gerippe übrig gelassen."""
import baukasten as bk
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "baumabholung"
TITEL = "Baumabholung"
MODELL = "Opus 5.5"

AUTO = ["..oooooooooooooo......", ".oooooooooooooooo.....", ".oooooooooooooooorrrr.", ".oooooooooooooooorffr.", ".oooooooooooooooorffrr", ".oooooooooooooooorrrrr", ".ooooooooooooooorrrrrl", "kkkkkkkkkkkkkkkkkkkkkk", "..ggg....ggg.....ggg..", "..ggg....ggg.....ggg.."]
FARBEN = {"o": (255, 120, 0), "r": (255, 170, 60), "f": (110, 200, 255), "k": (60, 60, 75), "g": (95, 95, 110), "l": (255, 245, 170)}
KOMMT, LAEDT, FAHRT = 168, 206, 222


def extra(bild, f, leer):
    kahl = zwischen(f, 74, 156, 0, 1)
    if f < LAEDT:
        for k in range(10):                     # der Baum wird von unten nach oben kahl
            y = 12 - k
            halb = [4, 4, 3, 4, 3, 2, 3, 2, 1, 0][k]
            for dx in range(-halb, halb + 1):
                rang = k / 14 + ((dx * 7 + k * 5) % 9) / 30
                if rang >= kahl:
                    bild.setze(31 + dx, y, (0, 125, 45) if (dx + k) % 3 else (0, 95, 38))
                elif k % 3 == 1 and abs(dx) <= halb:
                    bild.setze(31 + dx, y, (120, 62, 22))
            bild.setze(31, y, (120, 62, 22) if k / 14 + 0.1 < kahl or k == 0 else (0, 125, 45))
        bild.rechteck(31, 13, 1, 1, (120, 62, 22))
    if f >= KOMMT:
        x = round(zwischen(f, KOMMT, KOMMT + 26, -24, 5)) if f < FAHRT else round(5 + (f - FAHRT) * 2.4)
        bild.figur(x, 4 - (f // 5 % 2 if KOMMT + 26 <= f < FAHRT else 0), AUTO, FARBEN)
        if f // 5 % 2:
            bild.rechteck(x + 18, 3, 2, 1, GELB)
    if LAEDT <= f < FAHRT:                      # das Gerippe fliegt hinein
        p = (f - LAEDT) / 12
        if p < 1:
            x, y = 31 - 20 * p, 7 - 6 * p * (1 - p) * 4 + 2 * p
            for k in range(-4, 5):
                bild.setze(x + k, y, (120, 62, 22))
                if k % 3 == 0:
                    bild.setze(x + k, y - 1, (120, 62, 22))
                    bild.setze(x + k, y + 1, (120, 62, 22))


bilder = szene("schneefeld", [
    fig("reh", P(24, 72, **L), P(60, 41, **L), P(68, 41, haltung="frisst", bewegung="wackeln", **L), P(150, 41, **L), P(160, 41, **R), P(190, 78, **R)),
    fig("reh", P(48, -10, **R), P(82, 20, **R), P(90, 20, haltung="frisst", bewegung="wackeln", **R), P(144, 20, **L), P(172, -12, **L))],
    [eff("ausruf", 152, 14, 44, 0), eff("frage", KOMMT + 24, 16, 36, 0), eff("herz", 112, 22, 44, 1), eff("herz", 126, 22, 18, 1)], ende=250, extra=extra)
