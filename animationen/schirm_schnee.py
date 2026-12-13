"""Das Kind spaziert mit einem Regenschirm durch den Schneefall. Auf dem Schirm türmt sich der Schnee immer höher, bis er schließlich zuklappt und das Kind ganz weiß ist."""
from szene import P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "schirm_schnee"
TITEL = "Der Regenschirm im Schnee"
MODELL = "Opus 5.5"

ZU = 170
SCHIRM, WEISS = (220, 40, 160), (240, 245, 255)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def extra(bild, f, leer):
    for k in range(12):
        bild.setze((k * 11 + f // 7) % 64, (f // 2 + k * 5) % 13, WEISS)
    x = round(min(30, -4 + f * 0.25))
    if f < ZU:
        bild.rechteck(x - 4, 4, 9, 1, SCHIRM)
        bild.rechteck(x - 3, 3, 7, 1, SCHIRM)
        bild.rechteck(x, 5, 1, 2, (90, 90, 100))
        h = min(4, f // 40)
        for i in range(h):
            bild.rechteck(x - 3 + i, 2 - i, 7 - 2 * i, 1, WEISS)
    else:
        bild.rechteck(x, 2, 1, 5, SCHIRM)
        u = f - ZU
        if u < 12:
            for k in range(8):
                bild.setze(x - 4 + k, 3 + u // 2 + k % 3, WEISS)


bilder = szene("kammer", [
    fig("schneekind", P(0, -4, **R), P(136, 30, **R), P(ZU, 30, **R), P(ZU + 6, 30, haltung="verschneit", **R), P(240, 30, haltung="verschneit", **R))],
    [eff("frage", 120, 25, 30, 0), eff("ausruf", ZU + 6, 15, 30, 0), eff("herz", 215, 25, 30, 0)],
    ende=240, hinten=hinten, extra=extra)
