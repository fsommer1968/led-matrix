"""Ein Windstoß durchs Fenster bläst alle Kerzen am Adventskranz aus, und das Kind zündet sie geduldig wieder an. Kaum brennen sie, pustet die Katze sie neugierig wieder aus."""
from szene import P, R, L, eff, fig, flamme, szene

NAME = "adventskranz_wind"
TITEL = "Wind am Adventskranz"
MODELL = "Opus 5.5"

KERZEN = (27, 31, 35, 39)
WIND, ANZUENDEN, KATZE, WIEDER = 40, 90, 160, 205
GRUEN, ROT = (0, 120, 50), (210, 30, 40)


def brennt(f, i):
    if f < WIND:
        return True
    if ANZUENDEN + i * 8 <= f < KATZE:
        return True
    return f >= WIEDER + i * 6


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(22, 11, 24, 1, (120, 70, 30))        # Tisch
        b.rechteck(24, 12, 1, 2, (120, 70, 30))
        b.rechteck(43, 12, 1, 2, (120, 70, 30))
        b.rechteck(25, 10, 18, 1, GRUEN)                # Kranz
        b.rechteck(26, 9, 16, 1, GRUEN)
        for x in KERZEN:
            b.rechteck(x, 6, 2, 3, ROT)


def extra(bild, f, leer):
    for i, x in enumerate(KERZEN):
        if brennt(f, i):
            flamme(bild, f, x, 5)
        elif (WIND <= f < WIND + 15) or (KATZE <= f < KATZE + 15):
            bild.setze(x + (f // 3) % 2, 4 - (f % 15) // 5, (150, 150, 160))
    if WIND - 12 <= f < WIND + 4:                       # Windstriche vom Fenster
        for k in range(3):
            xx = 12 + (f - WIND + 12) * 2 + k * 3
            bild.linie(xx, 3 + k * 2, xx + 3, 3 + k * 2, (200, 215, 240))
    if KATZE - 6 <= f < KATZE + 2:                      # Pusten der Katze
        bild.setze(43 - (f - KATZE + 6) // 2, 6, (220, 230, 255))


bilder = szene("stube", [
    fig("kind_gelb", P(0, -4, **R), P(ANZUENDEN - 15, 20, **R), P(KATZE + 10, 20, **R), P(KATZE + 12, 20, **R), P(WIEDER - 5, 20, **R), P(WIEDER + 30, 20, haltung="jubelt", **R), P(240, 20, haltung="jubelt", **R)),
    fig("katze", P(120, 72, **L), P(KATZE - 10, 50, y=10, **L), P(KATZE + 30, 50, y=10, haltung="sitzt", **L), P(240, 50, y=10, haltung="sitzt", **L))],
    [eff("ausruf", WIND + 4, 15, 20, 0), eff("frage", KATZE + 12, 25, 20, 0), eff("herz", 228, 12, 33, 1)],
    ende=240, hinten=hinten, extra=extra)
