"""Zu Hause zieht der Weihnachtsmann nach der langen Nacht die Stiefel aus. Er stellt die Füße ins dampfende Wasser, seufzt glücklich und nickt ein."""
from szene import P, R, eff, fig, schnarchen, szene

NAME = "wm_fussbad"
TITEL = "Fußbad nach der langen Nacht"
MODELL = "Opus 5.5"

AUS, REIN, SCHLAF = 60, 95, 160


def wanne(b):
    b.rechteck(24, 11, 11, 3, (150, 150, 170))
    b.rechteck(25, 11, 9, 1, (90, 170, 255))
    b.rechteck(24, 14, 1, 1, (110, 110, 130))
    b.rechteck(34, 14, 1, 1, (110, 110, 130))


def hinten(bild, f, leer):
    for b in (bild, leer):
        wanne(b)


def extra(bild, f, leer):
    for x, t in ((41, AUS), (45, AUS + 8)):            # ausgezogene Stiefel
        if f >= t:
            bild.rechteck(x, 10, 2, 1, (255, 255, 255))
            bild.rechteck(x, 11, 2, 2, (225, 0, 20))
            bild.rechteck(x, 13, 3, 1, (225, 0, 20))
    if f >= REIN:
        bild.rechteck(24, 12, 11, 2, (150, 150, 170))
    if f >= SCHLAF:
        schnarchen(bild, f, 33, 0)


bilder = szene("stube", [
    fig("weihnachtsmann", P(0, -6, **R), P(AUS - 10, 42, **R), P(AUS + 15, 42, **R), P(REIN - 5, 29, **R), P(REIN, 29, y=12, **R), P(240, 29, y=12, **R)),
    fig("katze", P(130, 70), P(150, 52, haltung="sitzt"), P(240, 52, haltung="sitzt"))],
    [eff("rauch", t, 30, 26 + (t // 20) % 3 * 3, 9) for t in range(REIN, 230, 12)] + [eff("herz", REIN + 10, 30, 29, 0), eff("frage", AUS, 20, 42, 0)],
    ende=240, hinten=hinten, extra=extra)
