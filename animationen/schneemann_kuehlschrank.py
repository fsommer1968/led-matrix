"""Die Sonne kommt heraus, und dem Schneemann läuft schon das Wasser herunter. Das Kind hat eine Idee: Es öffnet den großen Kühlschrank auf der Terrasse, und der Schneemann rutscht hinein."""
from basis import WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "schneemann_kuehlschrank"
TITEL = "Der Kühlschrank"
MODELL = "Opus 5.5"

TAU, AUF, REIN, ZU = 30, 100, 130, 170


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, (110, 170, 230))
        b.rechteck(0, 14, 64, 2, (215, 225, 250))
        b.rechteck(46, 1, 12, 13, (225, 230, 235))      # der Kühlschrank
        b.rechteck(46, 6, 12, 1, (170, 175, 185))
        b.rechteck(56, 3, 1, 2, (120, 120, 130))
        b.rechteck(56, 8, 1, 3, (120, 120, 130))


def sx(f):
    return round(zwischen(f, REIN - 10, REIN + 20, 14, 47))


def extra(bild, f, leer):
    sonne = min(1, max(0, (f - 10) / 20))
    if sonne:
        bild.kreis(6, 3, 2, (255, 220, 60))
    if AUF <= f < ZU:                                   # offene Tür
        bild.rechteck(47, 2, 10, 11, (170, 210, 255))
        bild.rechteck(58, 1, 3, 13, (225, 230, 235))
    zeilen, farben = gestalt("schneemann")
    schmelz = 0 if f < TAU else min(3, (f - TAU) // 25)
    if f < REIN + 22 or AUF <= f < ZU:
        x = sx(f)
        if f < ZU:
            bild.figur(x, 14 - len(zeilen) + schmelz, zeilen[: len(zeilen) - schmelz] if schmelz else zeilen, farben)
    if TAU <= f < REIN and f % 10 < 6:                  # Tropfen
        bild.setze(sx(f) + 2 + (f // 10) % 6, 13, (90, 170, 255))
    if TAU + 10 <= f < REIN:
        bild.rechteck(sx(f) + 1, 14, 8, 1, (150, 200, 255))


bilder = szene("kammer", [
    fig("kind_gelb", P(0, -6, **R), P(TAU + 30, 26, **R), P(TAU + 34, 26, bewegung="wackeln", **R), P(AUF - 10, 40, **R), P(AUF, 40, **R), P(REIN - 20, 28, **L), P(REIN + 10, 30, **R), P(ZU, 40, **R), P(ZU + 6, 36, haltung="jubelt", bewegung="huepfen"), P(240, 36, haltung="jubelt"))],
    [eff("ausruf", TAU + 36, 20, 26, 0), eff("frage", TAU + 50, 20, 26, 0), eff("stern", AUF - 6, 20, 30, 0), eff("herz", ZU + 10, 30, 52, 2), eff("herz", ZU + 30, 30, 36, 0)],
    ende=240, hinten=hinten, extra=extra)
