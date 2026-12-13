"""Das Kind packt ein riesiges Geschenk aus – darin steckt ein kleineres, darin ein noch kleineres. Ganz zum Schluss liegt da ein einziges, glänzendes Bonbon."""
from szene import P, L, eff, fig, szene

NAME = "geschenk_im_geschenk"
TITEL = "Das Geschenk im Geschenk"
MODELL = "Opus 5.5"

STUFEN = [(0, 12, 8, (40, 110, 210)), (55, 9, 6, (220, 40, 50)), (100, 6, 4, (40, 160, 70)), (140, 4, 3, (240, 190, 0))]
BONBON = 180


def extra(bild, f, leer):
    aktuell = [s for s in STUFEN if f >= s[0]][-1]
    t, w, h, farbe = aktuell
    if f < BONBON:
        x0 = 32 - w // 2
        hoch = max(0, 3 - (f - t) // 3) if t else 0     # springt kurz hoch
        y0 = 14 - h - hoch
        bild.rechteck(x0, y0, w, h, farbe)
        bild.rechteck(x0 + w // 2, y0, 1, h, (255, 255, 255))
        bild.rechteck(x0, y0 + h // 2, w, 1, (255, 255, 255))
        if w > 3:
            bild.setze(x0 + w // 2 - 1, y0 - 1, (255, 255, 255))
            bild.setze(x0 + w // 2 + 1, y0 - 1, (255, 255, 255))
    else:
        bild.rechteck(31, 11, 3, 2, (230, 60, 160))     # Bonbon
        bild.setze(30, 11, (255, 200, 230))
        bild.setze(34, 12, (255, 200, 230))
    for t, *_ in STUFEN[1:] + [(BONBON,)]:              # Papierfetzen
        u = f - t
        if 0 <= u < 14:
            for k in range(6):
                bild.setze(32 + (k - 3) * (2 + u // 3), 4 + u // 2 + k % 3, ((255, 255, 255), (220, 40, 50), (40, 110, 210))[k % 3])


bilder = szene("stube", [
    fig("kind_pink", P(0, 70, **L), P(40, 42, **L), P(BONBON, 42, **L), P(BONBON + 15, 42, haltung="jubelt", **L), P(240, 42, haltung="jubelt", **L))],
    [eff("frage", 70, 20, 42, 0), eff("frage", 115, 20, 42, 0), eff("ausruf", 150, 15, 42, 0), eff("herz", BONBON + 20, 40, 32, 7)],
    ende=240, extra=extra)
