"""Der Gehweg ist spiegelglatt, Opa traut sich nicht los. Ein kleiner Drache pustet sachte Feuer und taut Stück für Stück den Weg frei – Opa spaziert dankbar hinterher."""
from szene import L, P, R, eff, fig, szene

NAME = "drache_taut"
TITEL = "Streudienst Drache"
MODELL = "Opus 5.5"

AB, BIS = 40, 150


def frei(f):
    return round(4 + 56 * min(1, max(0, (f - AB) / (BIS - AB))))


def extra(bild, f, leer):
    fx = frei(f)
    for x in range(0, 64):
        for y in (14, 15):
            if x >= fx:
                bild.setze(x, y, (150, 210, 255) if (x + y + f // 8) % 7 else (250, 255, 255))
            else:
                bild.setze(x, y, (90, 80, 70) if (x * 7 + y) % 5 else (120, 110, 90))
    if AB <= f < BIS:                                   # sachter Feuerhauch
        for k in range(3):
            bild.setze(fx + k, 13 - (f + k) % 2, (255, 150, 0) if k % 2 else (255, 210, 0))


bilder = szene("strasse", [
    fig("drache", P(AB - 30, -6, y=11, **R), P(AB, frei(AB) - 5, y=11, **R), P(BIS, frei(BIS) - 5, y=11, **R), P(BIS + 8, 56, y=11, bewegung="huepfen", **R), P(240, 56, y=11, **L)),
    fig("opa", P(0, 4, **R), P(AB + 10, 4, bewegung="wackeln", **R), P(AB + 30, 4, **R), P(BIS + 20, 42, **R), P(BIS + 30, 42, **R), P(240, 46, **R))],
    [eff("frage", 12, 30, 4, 0), eff("rauch", AB + 20, 40, 20, 10), eff("rauch", AB + 60, 40, 40, 10), eff("herz", BIS + 30, 40, 46, 0)],
    ende=240, extra=extra)
