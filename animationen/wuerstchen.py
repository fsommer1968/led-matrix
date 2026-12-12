"""Heiligabend gibt es Kartoffelsalat mit Würstchen. Doch die Würstchen hüpfen eins nach dem anderen aus dem Topf und machen sich davon – nur der Hund freut sich."""
from szene import L, P, R, eff, fig, szene

NAME = "wuerstchen"
TITEL = "Die Würstchen hauen ab"
MODELL = "Opus 5.5"

SPRUENGE = [40, 58, 76, 94]
HUND = 150
WURST = (200, 95, 70)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(14, 9, 30, 1, (230, 230, 240))
        b.rechteck(16, 10, 1, 4, (120, 72, 36))
        b.rechteck(41, 10, 1, 4, (120, 72, 36))
        b.rechteck(16, 6, 6, 3, (255, 220, 110))        # Kartoffelsalat
        b.rechteck(15, 8, 8, 1, (220, 220, 230))
        b.rechteck(30, 4, 9, 5, (150, 150, 165))        # der Topf
        b.rechteck(29, 4, 11, 1, (190, 190, 200))


def extra(bild, f, leer):
    for i, t in enumerate(SPRUENGE):
        u = f - t
        if u < 0:
            bild.rechteck(32 + i, 3 - (f // 5 + i) % 2, 1, 2, WURST)
            continue
        if u < 12:                                      # der Sprung aus dem Topf
            p = u / 12
            x, y = round(33 + 10 * p), round(3 + 6 * p - 10 * p * (1 - p))
        elif u < 18:
            x, y = 43 + (u - 12), 12
        else:
            x, y = 49 + (u - 18), 12 - ((u // 3) % 2)
        if x < 66:
            bild.rechteck(x, y, 3, 1, WURST)
            bild.setze(x + 1 - (u // 4) % 2, y + 1, WURST)
    if f >= HUND + 30:                                  # die Wurst im Hundemaul
        bild.rechteck(46, 8, 3, 1, WURST)


bilder = szene("kammer", [
    fig("mama", P(0, 7, **R), P(SPRUENGE[0] + 4, 7, haltung="steht", bewegung="wackeln", **R), P(SPRUENGE[2], 7, **R), P(HUND + 20, 7, **R), P(244, 7, **R)),
    fig("hund", P(HUND, 72, **L), P(HUND + 26, 50, **L), P(HUND + 30, 50, haltung="sitzt", bewegung="wackeln", **L), P(244, 50, haltung="sitzt", **L))],
    [eff("rauch", 10, 60, 34, 1), eff("ausruf", SPRUENGE[0] + 2, 14, 7, 0), eff("frage", SPRUENGE[3] + 10, 30, 7, 0), eff("herz", HUND + 34, 30, 50, 1), eff("herz", HUND + 54, 30, 47, 1)],
    ende=244, hinten=hinten, extra=extra)
