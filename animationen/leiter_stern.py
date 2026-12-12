"""Papa steigt auf die wacklige Leiter, um den leuchtenden Stern ins Fenster zu hängen; das Kind hält unten fest. Oben angekommen hängt er ihn auf – und der Stern strahlt."""
from basis import WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "leiter_stern"
TITEL = "Der Stern im Fenster"
MODELL = "Opus 5.5"

OBEN, HAENGT = 100, 140
GELB = (255, 210, 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(30, 0, 22, 12, (110, 72, 40))        # das Fenster
        b.rechteck(31, 1, 20, 10, (4, 6, 30))
        b.rechteck(40, 1, 1, 10, (110, 72, 40))
        for sx, sy in ((33, 3), (46, 7), (37, 9)):
            b.setze(sx, sy, (150, 150, 190))


def extra(bild, f, leer):
    w = 1 if OBEN - 40 <= f < HAENGT and (f // 5) % 3 == 0 else 0
    for x in (22 + w, 27 + w):                          # die Leiter
        bild.linie(x, 3, x - 2 * (x == 22 + w) + 2 * (x != 22 + w) * 0, 13, (190, 160, 110))
    for y in range(5, 13, 3):
        bild.linie(21 + w, y, 27 + w, y, (190, 160, 110))
    if f < HAENGT:                                      # Papa trägt den Stern
        x = round(zwischen(f, 20, OBEN, 18, 27))
        y = round(zwischen(f, 20, OBEN, 7, 1))
    else:
        x, y = 40, 3
    bild.setze(x, y + 1, GELB)
    bild.rechteck(x - 1, y + 2, 3, 1, GELB)
    bild.setze(x, y + 3, GELB)
    if f >= HAENGT + 4:                                 # Strahlen
        for d in (2, 3):
            if (f // 6 + d) % 2:
                for dx, dy in ((d, 0), (-d, 0), (0, d), (0, -d)):
                    bild.setze(40 + dx, 5 + dy, WEISS)


BAHN = [P(0, -6, **R), P(20, 18, **R)] + [P(t, round(zwischen(t, 20, OBEN, 18, 25)), y=round(zwischen(t, 20, OBEN, 13, 7)), **R) for t in range(30, OBEN + 1, 10)]
BAHN += [P(HAENGT, 25, y=7, bewegung="wackeln", **R), P(HAENGT + 30, 25, y=7, haltung="jubelt"), P(240, 25, y=7, haltung="jubelt")]
bilder = szene("kammer", [
    fig("laeufer", *BAHN),
    fig("kind_gelb", P(0, -14, **R), P(40, 14, **R), P(HAENGT + 4, 14, **R), P(HAENGT + 8, 14, haltung="jubelt", bewegung="huepfen"), P(240, 14, haltung="jubelt"))],
    [eff("ausruf", OBEN - 30, 14, 14, 0), eff("stern", HAENGT, 24, 40, 2), eff("herz", HAENGT + 20, 30, 14, 0)],
    ende=240, hinten=hinten, extra=extra)
