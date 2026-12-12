"""Der Weihnachtsmann rollt seine Wunschliste aus – sie rollt und rollt über die ganze Bühne, ein Wichtel muss drüberspringen. Dann liest er sie Zeile für Zeile ab."""
from szene import L, P, R, eff, fig, szene

NAME = "lange_liste"
TITEL = "Die lange Liste"
MODELL = "Opus 5.5"

AB, BIS, X0, X1 = 30, 110, 13, 61


def ende(f):
    return round(X0 + (X1 - X0) * min(1, max(0, (f - AB) / (BIS - AB))))


def extra(bild, f, leer):
    e = ende(f)
    if f < AB:
        bild.rechteck(12, 8, 3, 3, (240, 235, 210))     # Rolle in der Hand
        return
    bild.rechteck(X0, 12, e - X0, 1, (240, 235, 210))
    for x in range(X0 + 1, e - 1, 3):
        bild.setze(x, 12, (120, 120, 140))
    if f < BIS + 4:
        bild.rechteck(e - 1, 10, 3, 3, (240, 235, 210))
        bild.setze(e, 11, (180, 170, 150))


SPRUNG = AB + round((46 - X0) / (X1 - X0) * (BIS - AB))
bilder = szene("kammer", [
    fig("weihnachtsmann", P(0, -6, **R), P(AB - 10, 8, **R), P(BIS + 20, 8, **R), P(200, 48, **R), P(206, 48, haltung="jubelt", **R), P(240, 48, haltung="jubelt", **R)),
    fig("wichtel", P(0, 46, **L), P(SPRUNG - 4, 46, bogen=7, **L), P(SPRUNG + 6, 46, haltung="jubelt", **L), P(BIS + 20, 46, **L), P(BIS + 40, 58, **R), P(240, 58, haltung="jubelt", **L)),
    fig("katze", P(AB + 10, -8, **R), P(BIS, 58, **R), P(BIS + 8, 58, haltung="sitzt", **L), P(240, 58, haltung="sitzt", **L))],
    [eff("ausruf", SPRUNG - 10, 14, 46, 0), eff("frage", 140, 20, 24, 0), eff("frage", 170, 20, 36, 0), eff("herz", 208, 30, 48, 0)],
    ende=240, extra=extra)
