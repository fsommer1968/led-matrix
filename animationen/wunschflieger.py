"""Ein Kind faltet seinen Wunschzettel zu einem Papierflieger und schickt ihn los. Er segelt über Dächer, Berge und das Meer bis zum Nordpol, wo der Weihnachtsmann ihn auffängt."""
import math

from basis import WEISS
from szene import P, L, eff, fig, szene, zwischen

NAME = "wunschflieger"
TITEL = "Der Wunschflieger"
MODELL = "Opus 5.5"

WURF, STOPP, FANG = 24, 190, 214


def o(f):
    return min(f, STOPP) * 1.1


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (4, 6, 30))
    d = round(o(f))
    for wx in range(0, 300, 9):                         # Sterne, langsamer
        bild.setze((wx * 7 - d // 3) % 64, (wx * 3) % 6, (150, 150, 190))
    for x in range(64):
        w = x + d
        if w < 60:                                      # das Dorf
            bild.rechteck(x, 13, 1, 3, (200, 210, 240))
            if 4 <= w < 20:
                bild.rechteck(x, 6, 1, 7, (130, 100, 90))
                if 9 <= w < 14:
                    bild.rechteck(x, 8, 1, 3, (255, 200, 90))
        elif w < 150:                                   # die Berge
            h = 10 - abs((w - 60) % 40 - 20) // 3
            bild.rechteck(x, 13 - h + 3, 1, 16, (70, 80, 120))
            bild.setze(x, 13 - h + 3, (220, 230, 250))
        elif w < 220:                                   # das Meer
            bild.rechteck(x, 12, 1, 4, (0, 60, 140))
            if (w + f // 3) % 6 == 0:
                bild.setze(x, 12, (150, 200, 255))
        else:                                           # der Nordpol
            bild.rechteck(x, 13, 1, 3, (220, 235, 255))
            if 236 <= w < 240:
                bild.rechteck(x, 9 + (w - 236), 1, 4 - (w - 236), (180, 220, 255))


def extra(bild, f, leer):
    if f < WURF:
        return
    if f < WURF + 16:
        x, y = round(zwischen(f, WURF, WURF + 16, 12, 28)), round(zwischen(f, WURF, WURF + 16, 9, 4))
    elif f < STOPP:
        x, y = 28 + round(2 * math.sin(f / 9)), 4 + round(1.5 * math.sin(f / 5))
    elif f < FANG:
        x, y = round(zwischen(f, STOPP, FANG, 28, 45)), round(zwischen(f, STOPP, FANG, 4, 6))
    else:
        return
    bild.rechteck(x, y, 4, 1, WEISS)                    # der Flieger
    bild.rechteck(x + 1, y + 1, 2, 1, (190, 190, 210))
    bild.setze(x + 4, y, WEISS)


WM = [P(t, round(258 - o(t)), **L) for t in range(0, STOPP + 1, 10)] + [P(FANG, 48, **L), P(FANG + 2, 48, haltung="jubelt"), P(244, 48, haltung="jubelt")]
bilder = szene("kammer", [fig("weihnachtsmann", *WM)], [eff("stern", WURF, 20, 12, 2), eff("herz", FANG + 4, 30, 48, 0), eff("stern", FANG + 10, 24, 40, 0)],
               ende=244, hinten=hinten, extra=extra)
