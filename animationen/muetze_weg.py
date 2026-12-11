"""Der Wind weht einem Kind die Bommelmütze vom Kopf. Es rennt hinterher, doch am Ende trägt sie der Schneemann."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, szene
import baukasten as bk

NAME = "muetze_weg"
TITEL = "Die Mütze ist weg"
MODELL = "Opus 5.5"

KIND = fig("kind_gelb", P(0, 6, **R), P(44, 22, haltung="geht", **R), P(62, 22, haltung="winkt", **R), P(74, 22), P(104, 38), P(112, 38, haltung="jubelt", bewegung="huepfen", **R), P(132, 38, **R), P(140, 38, haltung="geht", **L), P(160, 26), P(178, 42, **R), P(196, 42, haltung="winkt", **R), P(216, 42, haltung="jubelt", bewegung="huepfen", **R), P(254, 42))
WEG = [(50, 22, 5), (66, 34, 2), (84, 46, 4), (100, 44, 11), (110, 44, 11), (122, 36, 2), (140, 22, 3), (156, 30, 6), (172, 46, 1), (184, 55, 1), (192, 55, 2)]


def muetze(bild, x, y):
    """Bommelmütze, untere Mitte bei (x, y)."""
    bild.rechteck(x - 2, y, 5, 1, WEISS)
    bild.rechteck(x - 2, y - 2, 5, 2, ROT)
    bild.rechteck(x - 1, y - 3, 3, 1, ROT)
    bild.rechteck(x, y - 4, 1, 1, WEISS)


def extra(bild, f, leer):
    if f < WEG[0][0]:
        x, y, *_ = bk.zustand(KIND, f, 13)
        muetze(bild, round(x), 6)
    else:
        i = max(k for k, p in enumerate(WEG) if p[0] <= f)
        a, b = WEG[i], WEG[min(i + 1, len(WEG) - 1)]
        p = (f - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0
        muetze(bild, round(a[1] + (b[1] - a[1]) * p), max(3, round(a[2] + (b[2] - a[2]) * p)))
    if 40 <= f < 190:                           # Wind
        for k in range(4):
            x = (f * 3 + k * 23) % 90 - 12
            bild.rechteck(x, 2 + k * 3, 6, 1, (70, 90, 150))


bilder = szene("schneefeld", [fig("schneemann", P(0, 55, **L), P(194, 55, bewegung="wackeln", **L), P(212, 55, **L), P(254, 55)), KIND],
    [eff("ausruf", 52, 20, 14, 2), eff("herz", 214, 34, 46, 2)], extra=extra)
