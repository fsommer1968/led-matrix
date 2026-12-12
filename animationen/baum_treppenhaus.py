"""Der Christbaum passt nicht ins Treppenhaus, also wird er am Seil in den vierten Stock gezogen. Am Balkon bleibt er hängen, bis die Kinder unten kräftig mitschieben."""
from basis import HAUT
from szene import P, R, eff, fig, gestalt, szene, zwischen

NAME = "baum_treppenhaus"
TITEL = "Der Baum am Seil"
MODELL = "Opus 5.5"

HAENGT, LOS, OBEN = 80, 150, 196
WAND, FENSTER = (110, 90, 120), (255, 200, 90)
BAUM, FB = gestalt("tanne")


def by(f):
    if f < HAENGT:
        return round(zwischen(f, 20, HAENGT, 7, 1)) if f >= 20 else 7
    if f < LOS:
        return 1 + ((f // 4) % 2 if f % 40 < 20 else 0)
    return round(zwischen(f, LOS, OBEN, 1, -10))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(32, 0, 30, 14, WAND)
        for y in (1, 5, 9):
            for x in (36, 44, 52):
                b.rechteck(x, y, 4, 3, FENSTER)
        b.rechteck(44, 11, 4, 3, (90, 50, 20))          # Haustür
        b.rechteck(28, 8, 8, 1, (60, 60, 70))           # der Balkon
        b.linie(28, 6, 28, 7, (60, 60, 70))


def extra(bild, f, leer):
    y = by(f)
    bild.linie(30, -1, 30, y + 6, (200, 180, 140))     # das Seil
    bild.figur(27, y + 5, BAUM, FB)
    bild.rechteck(36, 1, 4, 3, (60, 50, 50))           # Opa oben im Fenster
    bild.rechteck(37, 1, 2, 1, (230, 230, 240))
    bild.rechteck(37, 2, 2, 2, HAUT)
    zug = (f // 5) % 2 if f < OBEN else 0
    bild.linie(36, 3 - zug, 31, 1 - zug, HAUT)


bilder = szene("strasse", [
    fig("kind_rot", P(0, -6, **R), P(LOS - 20, 22, **R), P(LOS - 10, 25, haltung="jubelt", bewegung="huepfen"), P(LOS + 6, 25, **R), P(OBEN, 22, haltung="jubelt"), P(244, 22, haltung="jubelt")),
    fig("kind_gelb", P(0, -14, **R), P(LOS - 20, 15, **R), P(LOS - 10, 18, haltung="jubelt", bewegung="huepfen"), P(LOS + 6, 18, **R), P(OBEN, 15, haltung="jubelt"), P(244, 15, haltung="jubelt"))],
    [eff("ausruf", HAENGT + 4, 16, 30, 0), eff("frage", HAENGT + 30, 30, 37, 0), eff("stern", OBEN + 4, 24, 38, 0), eff("herz", OBEN + 10, 30, 20, 0)],
    wetter="schnee", ende=244, hinten=hinten, extra=extra)
