"""Der Wichtel zählt das Spielzeug im Regal, doch jedes Mal fehlt eines. Der Teddy schaut immer wieder hinter dem Regal hervor – bis der Wichtel ihn endlich entdeckt."""
from szene import P, R, eff, fig, szene

NAME = "wichtel_inventur"
TITEL = "Die Inventur"
MODELL = "Opus 5.5"

HOLZ, BRAUN, HELL = (140, 90, 45), (160, 100, 50), (220, 180, 130)
SPIELZEUG = [(32, 4, (220, 40, 50)), (37, 4, (40, 120, 220)), (42, 4, (240, 190, 0)), (47, 4, (40, 170, 70)),
             (32, 10, (200, 80, 200)), (37, 10, (240, 120, 30)), (42, 10, (60, 200, 220))]
GUCKT = (50, 100, 150)
ENTDECKT = 195


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(30, 1, 24, 1, HOLZ)
        b.rechteck(30, 6, 24, 1, HOLZ)
        b.rechteck(30, 12, 24, 1, HOLZ)
        b.rechteck(30, 1, 1, 12, HOLZ)
        b.rechteck(53, 1, 1, 12, HOLZ)
        for x, y, farbe in SPIELZEUG:
            b.rechteck(x, y + 1, 3, 2, farbe)


def teddy(bild, x, y):
    bild.rechteck(x, y, 3, 4, BRAUN)
    bild.setze(x, y - 1, BRAUN)
    bild.setze(x + 2, y - 1, BRAUN)
    bild.setze(x + 1, y + 2, HELL)


def extra(bild, f, leer):
    if any(t <= f < t + 15 for t in GUCKT) or f >= ENTDECKT:
        teddy(bild, 54 if f < ENTDECKT else 47, 9 if f < ENTDECKT else 8)
    zeiger = (f // 10) % 7
    if f < ENTDECKT:
        x, y, _ = SPIELZEUG[zeiger]
        bild.setze(x + 1, y, (255, 255, 255))


bilder = szene("kammer", [fig("wichtel", P(0, -4, **R), P(20, 22, **R), P(ENTDECKT - 5, 22, bewegung="wackeln", **R), P(ENTDECKT, 22, haltung="jubelt", **R), P(240, 22, haltung="jubelt", **R))],
               [eff("frage", 70, 20, 22, 0), eff("frage", 120, 20, 22, 0), eff("frage", 170, 20, 22, 0), eff("ausruf", ENTDECKT, 15, 22, 0), eff("herz", ENTDECKT + 15, 30, 48, 3)],
               ende=240, hinten=hinten, extra=extra)
