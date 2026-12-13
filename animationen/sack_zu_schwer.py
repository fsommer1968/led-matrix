"""Der Weihnachtsmann zerrt am Geschenkesack, doch der ist viel zu schwer. Alle Wichtel packen mit an – da hebt der Sack plötzlich ab und nimmt die ganze Mannschaft ein Stück mit in die Luft."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "sack_zu_schwer"
TITEL = "Der schwere Sack"
MODELL = "Opus 5.5"

HELFEN, HEBT, LANDET = 90, 140, 200
SACK, DUNKEL = (150, 100, 50), (110, 70, 35)


def hoehe(f):
    if f < HEBT:
        return 0
    if f < LANDET:
        return min(6, (f - HEBT) // 6)
    return max(0, 6 - (f - LANDET))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    dy = -hoehe(f)
    ruck = (f // 3) % 2 if 30 <= f < HEBT else 0
    bild.rechteck(29, 7 + dy - ruck, 8, 6, SACK)
    bild.rechteck(30, 6 + dy - ruck, 6, 1, SACK)
    bild.rechteck(32, 4 + dy - ruck, 2, 2, DUNKEL)
    for x in (30, 35):
        bild.setze(x, 9 + dy - ruck, DUNKEL)


def hochgehoben(x, t0, richtung):
    return [P(HEBT, x, **richtung), P(HEBT + 36, x, y=7, **richtung), P(LANDET, x, y=7, **richtung), P(LANDET + 6, x, **richtung)]


bilder = szene("kammer", [
    fig("weihnachtsmann", P(0, -6, haltung="geht", **R), P(25, 24, **R), P(30, 24, bewegung="wackeln", **R), *hochgehoben(24, 0, R), P(LANDET + 20, 24, haltung="jubelt", **R), P(240, 24, haltung="jubelt", **R)),
    *[fig("wichtel", P(HELFEN - 30 + i * 6, 72, **L), P(HELFEN + i * 6, x, **L), *hochgehoben(x, 0, L), P(LANDET + 20, x, haltung="jubelt", **L), P(240, x, haltung="jubelt", **L)) for i, x in enumerate((39, 45, 51))]],
    [eff("frage", 60, 25, 24, 0), eff("ausruf", HEBT + 5, 20, 45, 0), eff("stern", LANDET + 6, 12, 33, 12), eff("herz", LANDET + 25, 30, 33, 1)],
    ende=240, hinten=hinten, extra=extra)
