"""Im Festsaal stimmt die Kapelle das Badnerlied an. Bei den ersten Takten steht der ganze Saal auf und singt mit – sogar der Hund."""
from szene import P, R, L, eff, fig, szene

NAME = "badnerlied"
TITEL = "Das Badnerlied"
MODELL = "Opus 5.5"

LIED, AUF = 50, 75
GELB, ROT, MESSING = (255, 210, 0), (220, 20, 30), (230, 180, 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        for i, farbe in enumerate((GELB, ROT, GELB)):   # badische Fahne
            b.rechteck(54, 1 + i, 9, 1, farbe)
        b.rechteck(53, 1, 1, 8, (150, 150, 160))
        b.rechteck(0, 11, 18, 3, (90, 60, 40))          # Bühne


def extra(bild, f, leer):
    if f >= LIED:                                       # Instrumente glänzen
        s = (f // 5) % 2
        bild.rechteck(7, 6 - s, 3, 2, MESSING)
        bild.setze(10, 5 - s, MESSING)
        bild.rechteck(14, 7 + s, 1, 3, MESSING)
    else:
        bild.rechteck(7, 6, 3, 2, MESSING)
        bild.rechteck(14, 7, 1, 3, MESSING)
    for x in range(22, 52, 6):                          # Stuhllehnen
        if f < AUF + 5:
            bild.rechteck(x, 11, 4, 1, (120, 70, 30))


SITZT = 17
bilder = szene("kammer", [
    fig("opa", P(0, 5, y=10, **R), P(240, 5, y=10, **R)),
    fig("wanderer", P(0, 13, y=10, **R), P(240, 13, y=10, **R)),
    fig("kind_rot", P(0, 24, y=SITZT, **L), P(AUF, 24, y=SITZT, **L), P(AUF + 6, 24, **L), P(240, 24, **L)),
    fig("mama", P(0, 31, y=SITZT, **L), P(AUF + 3, 31, y=SITZT, **L), P(AUF + 9, 31, **L), P(240, 31, **L)),
    fig("kind_pink", P(0, 38, y=SITZT, **L), P(AUF + 6, 38, y=SITZT, **L), P(AUF + 12, 38, haltung="jubelt", **L), P(240, 38, haltung="jubelt", **L)),
    fig("laeufer", P(0, 44, y=SITZT, **L), P(AUF + 2, 44, y=SITZT, **L), P(AUF + 8, 44, **L), P(240, 44, **L)),
    fig("hund", P(0, 54, haltung="liegt", **L), P(AUF + 20, 54, haltung="liegt", **L), P(AUF + 25, 54, haltung="sitzt", **L), P(240, 54, haltung="sitzt", **L))],
    [eff("note", t, 30, 9 + t % 8, 4) for t in range(LIED, 230, 12)] + [eff("note", t, 30, 26 + (t * 7) % 18, 3) for t in range(AUF + 15, 230, 15)] + [eff("ausruf", AUF + 24, 15, 54, 3)],
    ende=240, hinten=hinten, extra=extra)
