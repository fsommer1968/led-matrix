"""Die Sonne geht auf, doch das Solardach liegt unter Schnee, und der Akku ist fast leer. Dann rutscht der Schnee vom Dach, natürlich genau auf das Kind darunter, und der Akku lädt sich auf."""
from basis import GELB, WEISS, klein_text, mischen
from szene import L, P, eff, fig, szene, zwischen

NAME = "pv_schnee"
TITEL = "Schnee auf dem Solardach"
MODELL = "Opus 5.5"

RUTSCH = 100
HIMMEL = [(40, 66, 140)] * 3 + [(66, 104, 178)] * 3 + [(108, 142, 200)] * 3 + [(170, 178, 210)] * 2
DACH = [(x, y) for k in range(7) for y in [2 + k] for x in range(13 - 2 * k, 16 + 2 * k)]
PANEL, LINIE, RAND = (18, 34, 100), (60, 92, 170), (150, 40, 30)


def ladung(f):
    return 8 if f < RUTSCH + 12 else min(100, 8 + (f - RUTSCH - 12) * 92 // 80)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        for sx, sy in ((30, 1), (37, 4), (60, 0), (27, 6)):
            b.setze(sx, sy, (150, 150, 190))
        for y, c in enumerate(HIMMEL):
            b.rechteck(0, y, 64, 1, c)
        b.rechteck(4, 9, 21, 5, (200, 186, 160))         # das Haus
        b.rechteck(11, 10, 4, 3, (255, 210, 110))
        b.rechteck(17, 10, 3, 4, (110, 60, 40))
        for x, y in DACH:
            rand = x in (13 - 2 * (y - 2), 15 + 2 * (y - 2)) or y == 8
            b.setze(x, y, RAND if rand else LINIE if y % 2 == 0 else PANEL)
        b.rechteck(52, 2, 7, 12, (210, 210, 220))        # der Akku
        b.rechteck(54, 1, 3, 1, (210, 210, 220))
        b.rechteck(53, 3, 5, 10, (20, 20, 30))
    sy = round(zwischen(f, 0, 70, 13, 3))               # die Sonne
    bild.kreis(36, sy, 2, GELB)


def extra(bild, f, leer):
    u = f - RUTSCH
    for x, y in DACH:                                   # der Schnee
        if u < 0:
            if not (f > RUTSCH - 24 and y == 8 and (x + f // 3) % 5 == 0):
                bild.setze(x, y, WEISS if y < 8 else (225, 230, 245))
        elif u < 12:
            s = -1 if x < 14 else 1
            nx, ny = x + s * u, y + u
            if ny <= 8:
                bild.setze(nx, ny, WEISS)
            elif ny - 8 < 6 and (x + y) % 2:
                bild.setze(nx, min(13, ny), WEISS)
    if u >= 6:                                          # die Haufen am Boden
        h = min(3, (u - 6) // 2 + 1)
        for x0 in (0, 27):
            for px in range(x0, x0 + 5):
                hh = max(0, h - abs(px - x0 - 2) // 2)
                bild.rechteck(px, 14 - hh, 1, hh, WEISS)
    if 30 < u < 110 and u % 40 < 14:                    # die Sonne blitzt im Dach
        g = (u % 40) - 2
        for x, y in DACH:
            if x - y * 2 in (g, g + 1) and y < 8:
                bild.setze(x, y, (200, 220, 255))
    p = ladung(f)
    farbe = (255, 40, 30) if p < 25 else (255, 200, 0) if p < 60 else (40, 230, 60)
    n = max(1, p // 10)
    bild.rechteck(53, 13 - n, 5, n, farbe)
    if 0 < u and p < 100 and f % 10 < 6:               # der Blitz beim Laden
        for x, y in ((56, 4), (55, 5), (54, 6), (55, 6), (56, 6), (55, 7), (54, 8)):
            bild.setze(x, y, (255, 255, 120))
    klein_text(bild, 39 if p == 100 else 43, 6, str(p), WEISS if p == 100 and f % 12 < 6 else mischen((0, 0, 0), WEISS, 0.85))


bilder = szene("kammer", [
    fig("schneekind", P(50, 70, **L), P(88, 31, **L), P(92, 31, haltung="schaut", **L), P(RUTSCH + 6, 31, haltung="verschneit", bewegung="wackeln", **L), P(RUTSCH + 40, 31, haltung="verschneit_geht", **L), P(RUTSCH + 60, 31, haltung="verschneit_geht", **L), P(RUTSCH + 96, -8, haltung="verschneit_geht", **L))],
    [eff("frage", 30, 26, 48, 0), eff("ausruf", RUTSCH - 2, 16, 31, 0), eff("stern", RUTSCH + 94, 20, 55, 0), eff("herz", RUTSCH + 98, 24, 47, 0)], ende=212, hinten=hinten, extra=extra)
