"""Die Vogelscheuche steht frierend im verschneiten Feld, und das Kind setzt ihr eine warme Mütze auf. Prompt landen drei Krähen auf Mütze und Armen und machen es sich gemütlich."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "vogelscheuche"
TITEL = "Die Vogelscheuche"
MODELL = "Opus 5.5"

MUETZE = 70
KRAEHEN = [(110, 33, 1), (135, 26, 5), (160, 39, 5)]
HOLZ, MANTEL, KOPF, SCHWARZ = (120, 80, 40), (90, 110, 60), (225, 200, 140), (25, 25, 30)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(32, 5, 1, 8, HOLZ)
        b.rechteck(26, 6, 13, 1, HOLZ)
        b.rechteck(30, 7, 5, 4, MANTEL)
        b.rechteck(31, 3, 3, 3, KOPF)
        b.setze(31, 4, SCHWARZ)
        b.setze(33, 4, SCHWARZ)


def kraehe(bild, x, y, flug):
    bild.rechteck(x, y, 3, 1, SCHWARZ)
    bild.setze(x + 3, y - 1, SCHWARZ)
    bild.setze(x + 4, y - 1, (230, 170, 0))
    if flug:
        bild.setze(x + 1, y - 1 - flug % 2, SCHWARZ)


def extra(bild, f, leer):
    if f >= MUETZE:
        bild.rechteck(30, 2, 5, 1, (220, 30, 40))
        bild.rechteck(31, 1, 3, 1, (220, 30, 40))
        bild.setze(32, 0, (255, 255, 255))
    for t, x, y in KRAEHEN:
        u = f - t + 30
        if u < 0:
            continue
        if u < 30:
            kraehe(bild, round(x + 30 - u), round(y - 6 + u // 5), u // 3)
        else:
            kraehe(bild, x, y, 0)


bilder = szene("kammer", [
    fig("kind_rot", P(0, -4, **R), P(MUETZE - 15, 24, **R), P(MUETZE + 20, 24, **R), P(MUETZE + 40, 12, **L), P(KRAEHEN[-1][0] + 10, 12, **R), P(KRAEHEN[-1][0] + 15, 12, haltung="jubelt", **R), P(240, 12, haltung="jubelt", **R))],
    [eff("herz", MUETZE + 5, 25, 32, 0), eff("note", 175, 30, 33, 0), eff("frage", 205, 25, 12, 0)],
    ende=240, hinten=hinten, extra=extra)
