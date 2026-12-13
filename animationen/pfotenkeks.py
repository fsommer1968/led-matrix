"""Das Kind sticht am Tisch Sterne aus dem Plätzchenteig aus. Da spaziert die Katze mitten über den Teig – und der schönste Keks am Ende trägt einen Pfotenabdruck."""
from szene import P, R, L, eff, fig, sternchen, szene

NAME = "pfotenkeks"
TITEL = "Der Pfotenkeks"
MODELL = "Opus 5.5"

KATZE, FERTIG = 110, 185
TEIG, FORM, PFOTE = (235, 205, 150), (190, 140, 80), (110, 55, 25)
STERNE = (26, 30, 34, 38)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(20, 11, 24, 1, (120, 70, 30))        # Tisch
        b.rechteck(22, 12, 1, 2, (120, 70, 30))
        b.rechteck(41, 12, 1, 2, (120, 70, 30))
        b.rechteck(24, 10, 17, 1, TEIG)


def extra(bild, f, leer):
    if f < FERTIG:
        for i, x in enumerate(STERNE):                  # ausgestochene Sterne
            if f >= 30 + i * 18:
                bild.setze(x, 10, FORM)
                bild.setze(x + 1, 10, FORM)
        if f >= KATZE + 15:
            for x in (28, 33, 37):
                if f >= KATZE + 15 + (x - 28) * 2:
                    bild.setze(x, 10, PFOTE)
    else:                                               # der große Pfotenkeks
        bild.rechteck(29, 2, 6, 5, TEIG)
        bild.rechteck(30, 1, 4, 7, TEIG)
        bild.rechteck(31, 4, 2, 2, PFOTE)
        for x, y in ((30, 2), (32, 2), (33, 3), (29, 3)):
            bild.setze(x + (x == 32), y, PFOTE)
        if f % 10 < 5:
            sternchen(bild, 36, 1, gross=False)


bilder = szene("stube", [
    fig("kind_gelb", P(0, -4, **R), P(25, 16, **R), P(KATZE + 18, 16, **R), P(KATZE + 20, 16, haltung="jubelt", **R), P(KATZE + 28, 16, **R), P(FERTIG + 5, 16, **R), P(FERTIG + 8, 16, haltung="jubelt", **R), P(240, 16, haltung="jubelt", **R)),
    fig("katze", P(KATZE - 20, 72, **L), P(KATZE, 46, **L), P(KATZE + 8, 40, y=9, haltung="springt", **L), P(KATZE + 30, 26, y=9, **L), P(KATZE + 40, 14, y=13, haltung="springt", **L), P(KATZE + 60, -10, **L))],
    [eff("ausruf", KATZE + 10, 20, 16, 0), eff("herz", FERTIG + 15, 40, 40, 1)], ende=240, hinten=hinten, extra=extra)
