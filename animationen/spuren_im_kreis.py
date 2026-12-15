"""Das Kind stapft über das Schneefeld an der Tanne vorbei und kommt, weil der Weg im Kreis führt, von der anderen Seite wieder. Dort entdeckt es Fußspuren, folgt ihnen gespannt bis zur selben Tanne und merkt erst dann, dass es die eigenen sind."""
from szene import P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "spuren_im_kreis"
TITEL = "Wessen Spuren?"
MODELL = "Opus 5.5"

RAUS, REIN, ENTDECKT, WEITER, HALT, MERKT, TX = 70, 84, 100, 128, 176, 200, 46
SPUR = (40, 55, 130)


def kx(f):
    """Mitte des Kindes: erste Runde quer über das Feld, zweite von links bis vor die Tanne."""
    if f <= RAUS:
        return -4 + 72 * f / RAUS
    if f < REIN:
        return None
    if f < ENTDECKT:
        return -4 + 18 * (f - REIN) / (ENTDECKT - REIN)
    if f < WEITER:
        return 14
    return min(36, 14 + 22 * (f - WEITER) / (HALT - WEITER))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
    x0 = kx(f)
    bis = 64 if f > RAUS else x0 - 2                    # Spuren der ersten Runde
    for x in range(0, 64, 5):
        if x < bis:
            bild.rechteck(x, 14, 2, 1, SPUR)
    if f >= WEITER and x0 is not None:                  # die zweite Runde tritt daneben
        for x in range(17, round(x0) - 2, 5):
            bild.rechteck(x, 15, 2, 1, SPUR)


bilder = szene("kammer", [
    fig("tanne", P(0, TX), P(240, TX)),
    fig("schneekind", P(0, -4, **R), P(RAUS, 68, **R)),
    fig("schneekind", P(REIN, -4, **R), P(ENTDECKT, 14, **R), P(ENTDECKT + 2, 14, haltung="schaut", **R),
        P(WEITER, 14, **R), P(HALT, 36, **R), P(HALT + 2, 36, haltung="schaut", **R),
        P(MERKT, 36, haltung="schreck", **R), P(MERKT + 12, 36, **R), P(240, 36, **R))],
    [eff("frage", ENTDECKT + 4, 22, 16, 0), eff("frage", HALT + 4, 20, 38, 0), eff("ausruf", MERKT, 16, 38, 0),
     eff("note", MERKT + 18, 26, 32, 1)],
    ende=240, hinten=hinten)
