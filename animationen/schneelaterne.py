"""Die Kinder stapeln Schneebälle zu einem Kegel und stellen ein Licht hinein. Da leuchtet es warm aus allen Ritzen."""
from basis import WEISS, mischen
from szene import L, P, R, eff, fig, szene

NAME = "schneelaterne"
TITEL = "Die Schneelaterne"
MODELL = "Opus 5.5"

BAELLE = [(32 - (n - 1) * 2 + 4 * k, 12 - 3 * r) for r, n in enumerate((5, 4, 3, 2)) for k in range(n)]
LICHT = 178


def kugel(bild, x, y, warm):
    hell = (255, 190, 110) if warm else WEISS
    matt = (210, 110, 40) if warm else (120, 135, 185)
    bild.rechteck(x - 1, y, 3, 1, hell)
    bild.rechteck(x, y - 1, 1, 3, hell)
    bild.setze(x + 1, y + 1, matt)
    bild.setze(x - 1, y + 1, matt)
    bild.setze(x - 1, y - 1, hell)
    bild.setze(x + 1, y - 1, hell)


def extra(bild, f, leer):
    warm = f >= LICHT
    if warm:
        hell = 0.5 if f // 5 % 3 else 0.4
        for y in range(1, 16):                  # Lichtschein
            for x in range(16, 49):
                d = abs(x - 32) + abs(y - 8)
                if d < 20:
                    bild.px[y][x] = mischen(bild.px[y][x], (255, 120, 20), hell if d < 12 else hell / 2)
        bild.rechteck(25, 5, 15, 8, (255, 150 + f // 3 % 3 * 25, 30))
        for x0, y0, b, h in ((22, 5, 5, 5), (38, 5, 5, 5)):
            pass
    for k, (x, y) in enumerate(BAELLE):
        t = 34 + 9 * k
        u = f - t
        if u >= 10:
            kugel(bild, x, y, warm and (f // 7 + k) % 9 == 0)
        elif u >= 0:                            # fliegt im Bogen
            p = u / 10
            von = 15 if x <= 32 else 49
            kugel(bild, round(von + (x - von) * p), round(9 + (y - 9) * p - 4 * p * (1 - p) * 4), False)


def kind(name, x, rand, blick):
    wurf = [P(34 + 18 * k, x, haltung="winkt" if k % 2 else None, **blick) for k in range(8)]
    return fig(name, P(4, rand, **blick), P(30, x, **blick), *wurf, P(176, x, **blick), P(196, x, haltung="jubelt", bewegung="huepfen", **blick), P(226, x, **blick), P(254, x))


bilder = szene("schneefeld", [kind("kind_pink", 12, -6, R), kind("kind_gelb", 52, 70, L)],
    [eff("ausruf", LICHT + 2, 14, 12, 1), eff("herz", 212, 26, 18, 4), eff("herz", 224, 26, 46, 4)], extra=extra)
