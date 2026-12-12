"""Bei der Weihnachtsfeier im Büro tanzt der Chef mit Rentiergeweih. Der Kopierer macht mit und druckt Stern um Stern."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, sternchen, szene

NAME = "bueroweihnacht"
TITEL = "Die Büroweihnachtsfeier"
MODELL = "Opus 5.5"

TANZ, KOPIE = 40, 90
GEWEIH = (150, 100, 50)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(44, 6, 14, 8, (200, 200, 210))       # der Kopierer
        b.rechteck(44, 5, 14, 1, (150, 150, 160))
        b.rechteck(58, 10, 4, 1, (200, 200, 210))
        b.rechteck(2, 9, 12, 1, (120, 72, 36))          # Schreibtisch
        b.rechteck(3, 10, 1, 4, (120, 72, 36))
        b.rechteck(12, 10, 1, 4, (120, 72, 36))
        b.rechteck(5, 6, 5, 3, (40, 40, 50))
        b.rechteck(6, 7, 3, 1, (80, 160, 255))


def extra(bild, f, leer):
    x = 26
    if f < TANZ - 10:
        return
    for d in (-1, 1):                                   # das Geweih
        y = 4 if (f >= TANZ and (f // 8) % 2) else 5
        bild.setze(x + d, y - 1, GEWEIH)
        bild.setze(x + 2 * d, y - 2, GEWEIH)
        bild.setze(x + 2 * d, y - 3, GEWEIH)
        bild.setze(x + 3 * d, y - 2, GEWEIH)
    sterne(bild, f)


def sterne(bild, f):
    if f >= KOPIE:                                      # die Sterne aus dem Kopierer
        n = (f - KOPIE) // 14
        for k in range(min(n, 6)):
            bild.rechteck(58 + (k % 2), 9 - k, 3, 1, WEISS)
            bild.setze(59 + (k % 2), 9 - k, GELB)
        u = (f - KOPIE) % 14
        if n < 8:
            sternchen(bild, 61, 9 - u // 3, gross=u > 4)
        bild.setze(50, 7, (0, 255, 0) if f % 8 < 4 else (0, 90, 0))


CHEF = [P(0, -6, **R), P(TANZ - 10, 26, **R)] + [P(t, 26, haltung="jubelt" if (t // 8) % 2 else "steht") for t in range(TANZ, 231, 8)]
bilder = szene("kammer", [
    fig("wanderer", *CHEF),
    fig("laeuferin", P(0, 16, **R), P(TANZ, 16, **R), P(TANZ + 20, 16, haltung="jubelt", bewegung="huepfen"), P(230, 16, haltung="jubelt", bewegung="huepfen")),
    fig("laeufer", P(0, 36, **L), P(TANZ + 30, 36, **L), P(TANZ + 50, 36, haltung="jubelt", bewegung="huepfen"), P(230, 36, haltung="jubelt", bewegung="huepfen"))],
    [eff("note", t, 28, 33 + (t % 2) * 4, 0) for t in range(TANZ, 220, 30)] + [eff("ausruf", KOPIE + 2, 14, 50, 0), eff("herz", 200, 30, 50, 0)],
    ende=230, hinten=hinten, extra=extra)
