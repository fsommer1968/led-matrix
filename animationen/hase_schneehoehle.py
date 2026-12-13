"""Der Hase gräbt sich eine gemütliche Höhle in den Schnee. Der Fuchs schnuppert vorbei, findet nichts und zieht weiter – dann lugt der Hase vorsichtig heraus."""
from szene import P, R, L, eff, fig, szene

NAME = "hase_schneehoehle"
TITEL = "Die Schneehöhle"
MODELL = "Opus 5.5"

GRABEN, DRIN, LUGT = 40, 80, 175


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(24, 8, 16, 5, (225, 232, 248))       # Schneewehe
        b.rechteck(27, 7, 10, 1, (225, 232, 248))
    if f >= DRIN - 10:
        bild.rechteck(29, 10, 5, 3, (40, 50, 80))       # Höhleneingang


def extra(bild, f, leer):
    if GRABEN <= f < DRIN:
        for k in range(4):
            bild.setze(20 - (f + k * 3) % 8, 9 + (f // 2 + k) % 3, (240, 245, 255))
    if f >= LUGT:
        bild.rechteck(30, 9, 1, 2, (235, 230, 225))     # Ohren schauen heraus
        bild.rechteck(32, 9, 1, 2, (235, 230, 225))
        bild.setze(31, 11, (0, 0, 0)) if f // 10 % 3 else None


bilder = szene("schneefeld", [
    fig("hase", P(0, -6, **R), P(GRABEN - 5, 27, **R), P(GRABEN, 27, haltung="graebt", **R), P(DRIN, 30, haltung="graebt", **R)),
    fig("fuchs", P(DRIN + 20, 72, **L), P(130, 40, haltung="schleicht", **L), P(140, 40, haltung="lauscht", **L), P(150, 40, haltung="lauscht", **L), P(LUGT, 10, **L), P(LUGT + 15, -12, **L))],
    [eff("frage", 145, 20, 40, 2), eff("herz", 205, 30, 31, 5)],
    ende=240, hinten=hinten, extra=extra)
