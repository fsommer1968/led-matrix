"""Das Kind steckt die Lichterkette ein, der Christbaum leuchtet. Kaum ist es weg, zieht die Katze den Stecker – zweimal, bis das Kind sich mit ihr unter den Baum setzt."""
from szene import L, P, R, eff, fig, szene

NAME = "stecker_katze"
TITEL = "Wer zieht den Stecker?"
MODELL = "Opus 5.5"

AN = (36, 110, 190)
AUS = (78, 150)
LICHTER = ((8, 5), (11, 7), (6, 8), (12, 10), (9, 11), (5, 11), (10, 4))


def an(f):
    return any(a <= f for a in AN) and not any(a <= f < b for a, b in zip(AUS, AN[1:]))


def extra(bild, f, leer):
    bild.rechteck(54, 9, 3, 3, (220, 220, 220))         # Steckdose
    bild.setze(55, 10, (60, 60, 60))
    drin = an(f)
    ende = 53 if drin else 47
    bild.linie(14, 13, 40, 13, (40, 140, 40))
    bild.linie(40, 13, ende - 1, 11, (40, 140, 40))
    bild.rechteck(ende - 1, 10, 2, 2, (240, 240, 240))
    if drin:
        farben = ((255, 0, 0), (255, 210, 0), (0, 200, 255), (255, 0, 160))
        for k, (x, y) in enumerate(LICHTER):
            bild.setze(x, y, farben[(k + f // 8) % 4])


bilder = szene("kammer", [
    fig("tannenbaum", P(0, 9), P(240, 9)),
    fig("kind_rot", P(0, -6, **R), P(AN[0] - 8, 50, **R), P(AN[0] + 6, 50, haltung="jubelt", **R), P(AN[0] + 12, 50, **L), P(60, 24, **L), P(70, 24, **L),
        P(AUS[0] + 10, 24, **L), P(AUS[0] + 16, 24, **R), P(AN[1] - 4, 50, **R), P(AN[1] + 4, 50, **L), P(AN[1] + 14, 30, **L), P(AUS[1] + 8, 30, **R), P(AN[2] - 8, 50, **R),
        P(AN[2] + 6, 50, **L), P(AN[2] + 20, 22, **L), P(240, 22, haltung="winkt", **R)),
    fig("katze", P(56, 72, **L), P(AUS[0] - 6, 50, **L), P(AUS[0] + 8, 46, haltung="sitzt", **L), P(AN[1] - 6, 58, **R), P(AN[1] + 10, 66, **R), P(AUS[1] - 16, 66, **L), P(AUS[1] - 4, 50, **L),
        P(AUS[1] + 8, 46, haltung="sitzt", **L), P(AN[2] - 8, 58, **R), P(AN[2] + 4, 58, **L), P(AN[2] + 20, 30, haltung="sitzt", **L), P(240, 30, haltung="sitzt", **L))],
    [eff("ausruf", AUS[0] + 12, 18, 24, 0), eff("ausruf", AUS[1] + 6, 18, 30, 0), eff("herz", AN[2] + 26, 30, 26, 2)],
    ende=240, extra=extra)
