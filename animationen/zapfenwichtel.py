"""Die Kinder basteln am Tisch Wichtel aus Tannenzapfen und setzen jedem ein rotes Mützchen auf. Plötzlich wird einer lebendig und hüpft vergnügt davon."""
from szene import P, R, L, eff, fig, szene
from _pfad import pfad

NAME = "zapfenwichtel"
TITEL = "Der Zapfenwichtel"
MODELL = "Opus 5.5"

LEBT = 130
ZAPFEN = (24, 30, 36)
BRAUN, DUNKEL, ROT, HAUT = (150, 90, 40), (100, 55, 25), (230, 30, 30), (220, 180, 150)
SPRUNG = [(LEBT, 30, 6), (LEBT + 10, 27, 3), (LEBT + 20, 24, 6), (LEBT + 32, 18, 0), (LEBT + 44, 12, 5), (LEBT + 56, 6, 10), (LEBT + 66, 2, 7), (LEBT + 76, -6, 10)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(20, 10, 22, 1, (120, 70, 30))        # Tisch
        b.rechteck(22, 11, 1, 3, (120, 70, 30))
        b.rechteck(39, 11, 1, 3, (120, 70, 30))


def zapfen(bild, x, y, mit_muetze):
    bild.rechteck(x, y, 3, 3, BRAUN)
    bild.setze(x + 1, y + 3, BRAUN)
    bild.setze(x, y + 1, DUNKEL)
    bild.setze(x + 2, y + 2, DUNKEL)
    bild.setze(x + 1, y, HAUT)
    if mit_muetze:
        bild.rechteck(x, y - 1, 3, 1, ROT)
        bild.setze(x + 1, y - 2, ROT)


def extra(bild, f, leer):
    for i, x in enumerate(ZAPFEN):
        muetze = f >= 30 + i * 30
        if i == 1 and f >= LEBT:
            px, py = pfad(f, SPRUNG)
            zapfen(bild, round(px), round(py), True)
        else:
            zapfen(bild, x, 6, muetze)


bilder = szene("stube", [
    fig("kind_gelb", P(0, 16, **R), P(LEBT, 16, **R), P(LEBT + 5, 16, haltung="jubelt", **R), P(240, 16, haltung="jubelt", **R)),
    fig("kind_pink", P(0, 45, **L), P(LEBT, 45, **L), P(LEBT + 5, 45, haltung="jubelt", **L), P(240, 45, haltung="jubelt", **L))],
    [eff("ausruf", LEBT + 2, 20, 31, 0), eff("herz", LEBT + 60, 30, 45, 0), eff("stern", LEBT - 4, 10, 31, 3)],
    ende=240, hinten=hinten, extra=extra)
