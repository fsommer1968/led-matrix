"""Nach dem Holzmachen gibt es ein Vesper: Speck, Bauernbrot und ein Krug Most auf dem Holzbrett. Der Hund sitzt daneben und wartet geduldig – zum Schluss fällt die Schwarte für ihn ab."""
from szene import P, R, L, eff, fig, szene

NAME = "vesperbrett"
TITEL = "Das Vesperbrett"
MODELL = "Opus 5.5"

BISSEN = (60, 90, 120, 150)
WURF = 175
SPECK, FETT = (220, 120, 120), (250, 235, 230)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(20, 9, 26, 1, (140, 85, 40))         # Tisch
        b.rechteck(22, 10, 1, 4, (110, 60, 25))
        b.rechteck(43, 10, 1, 4, (110, 60, 25))
        b.rechteck(23, 8, 14, 1, (200, 150, 90))        # Brett
        b.rechteck(37, 6, 3, 2, (150, 90, 40))          # Brot
        b.rechteck(37, 6, 3, 1, (190, 130, 60))
        b.rechteck(41, 4, 2, 4, (150, 160, 190))        # Mostkrug
        b.setze(43, 5, (150, 160, 190))
    for i, t in enumerate(BISSEN):
        if f < t:
            x = 24 + i * 3
            bild.rechteck(x, 7, 2, 1, SPECK)
            bild.setze(x, 7, FETT)


def extra(bild, f, leer):
    u = f - WURF
    if 0 <= u < 14:
        p = u / 14
        bild.rechteck(round(26 + 22 * p), round(7 - 5 * p * (1 - p) * 4 + 4 * p), 2, 1, (180, 110, 60))


bilder = szene("kammer", [
    fig("opa", P(0, -4, **R), P(40, 17, **R), P(240, 17, **R)),
    fig("hund", P(20, 72, **L), P(50, 52, **L), P(56, 52, haltung="sitzt", **L), P(WURF + 10, 52, haltung="sitzt", **L), P(WURF + 14, 50, haltung="steht", **L), P(240, 50, haltung="steht", **L))],
    [eff("frage", 100, 30, 52, 3), eff("herz", WURF + 18, 40, 50, 3)] + [eff("note", t, 12, 17, 0) for t in BISSEN],
    ende=240, hinten=hinten, extra=extra)
