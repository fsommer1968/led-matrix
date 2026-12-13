"""Am Neujahrsmittag läuft das Konzert im Fernsehen. Beim letzten Marsch klatscht die ganze Familie im Takt mit – und der Hund wedelt dazu."""
from szene import P, R, L, eff, fig, szene

NAME = "neujahrskonzert"
TITEL = "Das Neujahrskonzert"
MODELL = "Opus 5.5"

MARSCH = 60


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(46, 9, 14, 5, (110, 60, 25))         # Schränkchen
        b.rechteck(47, 2, 12, 7, (40, 40, 50))          # Fernseher
        b.rechteck(48, 3, 10, 5, (60, 90, 140))
    for k in range(5):                                  # Orchester im Bild
        bild.setze(49 + k * 2, 6, (230, 220, 200))
    s = (f // 6) % 2 if f >= MARSCH else 0
    bild.setze(53, 4 - s, (20, 20, 30))                 # Dirigent
    bild.setze(53 + s, 3, (255, 255, 255))


def extra(bild, f, leer):
    if f >= MARSCH:
        zu = (f // 6) % 2
        if zu:
            bild.setze(14, 9, (235, 225, 205))          # Schwanz wedelt
        for x, y in ((11, 6), (33, 7)):                 # Hände klatschen
            bild.setze(x + (0 if zu else 1), y - zu, (214, 173, 143))
            bild.setze(x + 2, y - zu, (214, 173, 143))


def klatscher(name, x, versatz, jubeln=False):
    bahn = [P(0, -6, **R), P(30 + versatz, x, **R)]
    if jubeln:
        for t in range(MARSCH, 240, 12):
            bahn += [P(t, x, **R), P(t + 6, x, haltung="jubelt", **R)]
    return fig(name, *bahn, P(240, x, **R))


bilder = szene("kammer", [
    fig("hund", P(0, -8, **R), P(30, 21, **R), P(36, 21, haltung="sitzt", **R), P(240, 21, haltung="sitzt", **R)),
    klatscher("opa", 9, 0), klatscher("mama", 31, 5), klatscher("kind_gelb", 38, 10, jubeln=True)],
    [eff("note", t, 24, 52, 1) for t in range(MARSCH, 236, 16)],
    ende=240, hinten=hinten, extra=extra)
