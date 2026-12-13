"""Der Schildermaler bemalt das Schild einer Kuckucksuhr: erst rote Blumen, dann Tannen, ein Hirschkopf und zuletzt das Zifferblatt. Kaum ist der letzte Strich getan, springt das Türchen auf und der Kuckuck ruft."""
from szene import P, R, L, eff, fig, szene

NAME = "schildermaler"
TITEL = "Der Schildermaler"
MODELL = "Opus 5.5"

BLUMEN, TANNEN, HIRSCH, UHR, KUCKUCK = 40, 80, 115, 150, 190
GRUND, ROT, GRUEN, BRAUN = (240, 225, 190), (220, 30, 40), (0, 120, 40), (130, 75, 35)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(24, 2, 18, 12, (110, 60, 25))        # Rahmen
        b.rechteck(25, 3, 16, 10, GRUND)
        for d in range(5):
            b.rechteck(24 + d * 2, 1 - (d > 2) + 0, 18 - d * 4, 1, (110, 60, 25)) if d < 2 else None
    if f >= BLUMEN:
        for x, y in ((26, 4), (39, 4), (26, 11), (39, 11)):
            bild.setze(x, y, ROT)
            bild.setze(x + (1 if x < 30 else -1), y, (255, 210, 0))
    if f >= TANNEN:
        for x in (28, 37):
            bild.setze(x, 8, GRUEN)
            bild.rechteck(x - 1, 9, 3, 2, GRUEN)
    if f >= HIRSCH:
        bild.rechteck(32, 9, 2, 3, BRAUN)
        bild.setze(31, 8, BRAUN)
        bild.setze(34, 8, BRAUN)
    if f >= UHR:
        bild.rechteck(31, 4, 4, 4, (255, 255, 255))
        bild.setze(32, 5, (0, 0, 0))
        bild.setze(32, 6, (0, 0, 0))
        bild.setze(33, 6, (0, 0, 0))


def extra(bild, f, leer):
    u = (f - KUCKUCK) % 25
    if f >= KUCKUCK and u < 12:                         # Kuckuck
        bild.rechteck(32, 0, 3, 2, (110, 60, 25))
        bild.rechteck(32, 0, 2, 1, (150, 120, 80))
        bild.setze(31, 0, (255, 160, 0))
    if f < KUCKUCK:
        s = (f // 4) % 3
        bild.linie(21, 10, 24 + s, 7 + s, (230, 200, 120))   # Pinsel


bilder = szene("kammer", [
    fig("opa", P(0, -4, **R), P(30, 19, **R), P(KUCKUCK, 19, **R), P(KUCKUCK + 4, 18, **L), P(240, 18, **R))],
    [eff("ausruf", KUCKUCK + 2, 20, 18, 3), eff("note", KUCKUCK + 1, 20, 37, 1), eff("note", KUCKUCK + 26, 20, 37, 1), eff("herz", 225, 15, 18, 3)],
    ende=240, hinten=hinten, extra=extra)
