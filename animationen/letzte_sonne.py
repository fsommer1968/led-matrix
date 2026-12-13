"""Am Silvesterabend sinkt die letzte Sonne des Jahres hinter die verschneiten Berge. Ein Wanderer auf dem Gipfel winkt ihr nach, bis die ersten Sterne erscheinen."""
from szene import P, R, eff, fig, szene
from basis import mischen

NAME = "letzte_sonne"
TITEL = "Die letzte Sonne des Jahres"
MODELL = "Opus 5.5"

HIMMEL = ((255, 170, 90), (230, 110, 90), (170, 70, 110), (90, 45, 110), (30, 25, 70), (10, 12, 40))
BERG, SCHNEE = (60, 60, 90), (220, 225, 245)


def hinten(bild, f, leer):
    stufe = min(5, f // 40)
    oben = HIMMEL[stufe]
    unten = HIMMEL[max(0, stufe - 1)]
    for y in range(16):
        bild.rechteck(0, y, 64, 1, mischen(oben, unten, y / 15))
    sy = 3 + f // 20                                    # Sonne sinkt
    if sy < 14:
        bild.rechteck(41, sy, 5, 3, (255, 220, 120))
        bild.rechteck(42, sy - 1, 3, 5, (255, 220, 120))
    for x in range(64):                                 # Berge
        h = 9 + abs((x % 24) - 12) // 3 if x > 20 else 8 - (x < 14) * 0 + max(0, (14 - x) // 4)
        bild.rechteck(x, h, 1, 16 - h, BERG)
        bild.setze(x, h, SCHNEE)
    if f >= 200:
        for sx, sy in ((10, 2), (25, 4), (52, 1), (60, 5)):
            bild.setze(sx, sy, (200, 200, 230))


bilder = szene("kammer", [
    fig("wanderer", P(0, -6, y=8, **R), P(50, 12, y=8, **R), P(60, 12, y=8, haltung="schaut", **R), P(150, 12, y=8, haltung="schaut", **R), P(155, 12, y=8, haltung="jubelt", **R), P(240, 12, y=8, haltung="jubelt", **R))],
    [eff("herz", 210, 25, 12, 0)], ende=240, hinten=hinten)
