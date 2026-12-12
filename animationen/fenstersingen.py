"""Ein Kind singt am dunklen Mehrfamilienhaus ein Weihnachtslied. Ein Fenster nach dem anderen geht an, die Nachbarn singen mit, bis das ganze Haus leuchtet."""
from szene import L, P, R, eff, fig, szene

NAME = "fenstersingen"
TITEL = "Das singende Haus"
MODELL = "Opus 5.5"

FENSTER = [(26, 10), (36, 10), (46, 10), (26, 5), (36, 5), (46, 5), (26, 1), (36, 1), (46, 1)]
REIHE = [4, 0, 8, 2, 6, 1, 7, 3, 5]


def an(f, i):
    return f >= 40 + REIHE.index(i) * 16


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, (4, 6, 30))
        b.rechteck(0, 14, 64, 2, (215, 225, 250))
        for sx, sy in ((4, 2), (14, 5), (58, 1), (60, 8)):
            b.setze(sx, sy, (150, 150, 190))
        b.rechteck(23, 0, 30, 14, (90, 60, 60))


def extra(bild, f, leer):
    for i, (x, y) in enumerate(FENSTER):
        farbe = (255, 200, 90) if an(f, i) else (30, 30, 50)
        bild.rechteck(x, y, 5, 3, farbe)
        if an(f, i) and f % 20 < 12:                    # Sänger im Fenster
            bild.rechteck(x + 2, y + 1, 1, 2, (90, 60, 60))


NOTEN = [eff("note", t, 24, 14 + (t % 3) * 2, 0) for t in range(10, 230, 20)]
NOTEN += [eff("note", 40 + k * 16 + 4, 24, FENSTER[REIHE[k]][0] + 2, max(0, FENSTER[REIHE[k]][1] - 6)) for k in range(0, 9, 2)]
bilder = szene("kammer", [
    fig("kind_rot", P(0, -6, **R), P(20, 12, **R), P(24, 12, haltung="winkt", **R), P(190, 12, haltung="winkt", **R), P(194, 12, haltung="jubelt", bewegung="huepfen"), P(240, 12, haltung="jubelt"))],
    NOTEN + [eff("herz", 196, 30, 12, 0), eff("stern", 200, 30, 38, 0)],
    ende=240, hinten=hinten, extra=extra)
