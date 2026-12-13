"""Der Hund schnüffelt im Schnee, buddelt wie wild, der Schnee fliegt nach hinten. Er findet seinen roten Ball vom Sommer, das Kind wirft ihn, und los geht die Jagd."""
from szene import L, P, R, eff, fig, szene

NAME = "hund_buddelt"
TITEL = "Der Sommerball"
MODELL = "Opus 5.5"

GRABEN, FUND, WURF = 40, 100, 160


def extra(bild, f, leer):
    if GRABEN <= f < FUND:                              # Schnee fliegt nach hinten
        for k in range(3):
            u = (f * 3 + k * 7) % 12
            bild.setze(26 - u, 11 - u // 2 + (u * u) // 30, (235, 240, 255))
    if f >= GRABEN + 20:                                # Loch und Haufen
        bild.rechteck(32, 13, 5, 1, (40, 40, 70))
        bild.rechteck(22, 12, 5, 1, (235, 240, 255))
    if FUND <= f < WURF:
        bild.rechteck(37, 9 if f < FUND + 10 else 10, 2, 2, (230, 30, 30))
    elif WURF <= f < WURF + 30:
        p = (f - WURF) / 30
        bild.rechteck(round(14 + 50 * p), round(9 - 10 * p * (1 - p) * 2), 2, 2, (230, 30, 30))


bilder = szene("schneefeld", [
    fig("hund", P(0, -8, **R), P(GRABEN - 10, 30, **R), P(GRABEN, 30, bewegung="wackeln", **R), P(FUND, 30, **R), P(FUND + 6, 30, bewegung="huepfen", **R),
        P(FUND + 30, 30, **L), P(WURF - 20, 20, **L), P(WURF, 20, haltung="sitzt", **R), P(WURF + 4, 24, **R), P(WURF + 34, 70, **R), P(240, 70, **R)),
    fig("kind_rot", P(FUND + 10, -6, **R), P(WURF - 20, 12, **R), P(WURF - 6, 12, **R), P(WURF, 12, haltung="jubelt", **R), P(WURF + 20, 12, haltung="winkt", **R), P(240, 12, haltung="winkt", **R))],
    [eff("ausruf", FUND, 16, 30, 0), eff("herz", FUND + 30, 30, 28, 1), eff("herz", WURF + 50, 30, 12, 1)],
    ende=240, extra=extra)
