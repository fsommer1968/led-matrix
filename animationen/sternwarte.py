"""Die Kuppel der Sternwarte öffnet sich, das Fernrohr schwenkt zum Himmel. Im Rund erscheint der Saturn – und jemand fliegt davor vorbei."""
import math

from basis import GELB, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "sternwarte"
TITEL = "Die Sternwarte"
MODELL = "Opus 5.5"

CX, CY = 48, 7
AUF, ROHR, BILD = 26, 52, 92


def hinten(bild, f, leer):
    for b in (bild, leer):
        for y in range(2, 8):                   # Kuppel
            halb = round(math.sqrt(max(0, 8.5 ** 2 - (8 - y) ** 2 * 1.9)))
            b.rechteck(18 - halb, y, halb * 2 + 1, 1, (150, 160, 190))
        b.rechteck(9, 8, 19, 6, (95, 50, 30))
        b.rechteck(9, 8, 19, 1, (205, 215, 240))
        b.rechteck(12, 10, 3, 4, (255, 180, 60))
    auf = round(zwischen(f, AUF, AUF + 16, 0, 5))
    if auf:
        for y in range(2, 8):
            x = 20 + (y - 2) // 3
            bild.rechteck(x, y, auf, 1, (10, 8, 24))
    if f >= ROHR:                               # das Fernrohr
        lang = round(zwischen(f, ROHR, ROHR + 18, 0, 9))
        bild.linie(21, 7, 21 + lang, 7 - lang // 2, (235, 190, 90))
        bild.linie(21, 6, 21 + lang, 6 - lang // 2, (235, 190, 90))


def extra(bild, f, leer):
    r = zwischen(f, BILD, BILD + 18, 0, 8)
    if r < 0.6:
        return
    for y in range(16):                         # Blick durchs Fernrohr
        for x in range(34, 64):
            d = math.hypot(x - CX, (y - CY))
            if d <= r:
                bild.px[y][x] = (0, 0, 18) if d < r - 1 else (200, 160, 70)
    if r < 7:
        return
    for x, y in ((43, 3), (52, 11)):
        if (f + x * 5) % 30 > 4:
            bild.setze(x, y, (170, 170, 190))
    u = (f - BILD - 18) / 12
    for dx in range(-6, 7):                     # Ring hinten
        if abs(dx) <= 6:
            bild.setze(CX + dx, CY - dx * 0.25 - 1, (150, 110, 60))
    bild.kreis(CX, CY, 3, (235, 180, 90))
    for dx in range(-6, 7):                     # Ring vorn
        bild.setze(CX + dx, CY - dx * 0.25 + 1, (255, 225, 160))
    if 168 <= f < 214:                          # der Weihnachtsmann fliegt davor vorbei
        z, farben = gestalt("weihnachtsschlitten")
        x0 = round(zwischen(f, 168, 214, CX - 22, CX + 9))
        for dy, zeile in enumerate(z):
            for dx, c in enumerate(zeile):
                if c != "." and math.hypot(x0 + dx - CX, 2 + dy - CY) < 7:
                    bild.setze(x0 + dx, 2 + dy, farben[c])


bilder = szene("schneefeld", [
    fig("kind_rot", P(60, -6, **R), P(88, 5, **R), P(188, 5, haltung="jubelt", bewegung="huepfen", **R), P(232, 5, **R), P(246, 5))],
    [eff("ausruf", 112, 16, 5, 1), eff("frage", 170, 16, 5, 1), eff("herz", 206, 28, 12, 3)], ende=246, hinten=hinten, extra=extra)
