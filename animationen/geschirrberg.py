"""Nach der Silvesterfeier türmt sich das Geschirr bis unter die Decke. Teller um Teller wandert in die Spülmaschine, die ächzt und wackelt – bis die Küche wieder blitzt."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene

NAME = "geschirrberg"
TITEL = "Der Geschirrberg"
MODELL = "Opus 5.5"

LOS, ZU, FERTIG = 40, 150, 200
TELLER = [(18 + (k % 3) - 1, 13 - k) for k in range(12)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (60, 70, 80))
        b.rechteck(0, 14, 64, 2, (150, 150, 160))
        b.rechteck(10, 14, 20, 1, (120, 72, 36))


def extra(bild, f, leer):
    weg = 0 if f < LOS else min(len(TELLER), (f - LOS) // 9)
    for k, (x, y) in enumerate(TELLER[: len(TELLER) - weg]):
        bild.rechteck(x, y, 6, 1, WEISS if k % 2 else (220, 200, 160))
    w = 1 if ZU <= f < FERTIG and f % 4 < 2 else 0
    bild.rechteck(44 + w, 7, 12, 7, (200, 200, 210))   # Spülmaschine
    bild.rechteck(45 + w, 8, 10, 1, (90, 90, 100))
    bild.setze(54 + w, 10, (60, 220, 90) if f >= FERTIG else (230, 60, 50))
    if ZU <= f < FERTIG and f % 8 < 4:
        bild.setze(50, 5 - (f % 8) // 2, (220, 230, 255))
    if f >= FERTIG and (f // 6) % 3:
        for x, y in ((14, 11), (24, 12), (40, 4)):
            bild.setze(x, y, (255, 255, 200))


bilder = szene("kammer", [
    fig("mama", P(0, 70, **L), P(LOS, 28, **L), *[P(t, 28 if (t // 9) % 2 else 38, **(L if (t // 9) % 2 else R)) for t in range(LOS + 9, ZU, 9)], P(ZU, 36, **R), P(ZU + 4, 36, bewegung="wackeln", **R), P(FERTIG, 36, **R), P(FERTIG + 6, 32, **L), P(240, 32, **L)),
    fig("katze", P(0, 2, haltung="sitzt", **R), P(240, 2, haltung="sitzt", **R))],
    [eff("frage", 10, 26, 34, 0), eff("ausruf", ZU + 2, 16, 50, 0), eff("stern", FERTIG + 4, 20, 50, 0), eff("herz", FERTIG + 14, 30, 32, 0)],
    ende=240, hinten=hinten, extra=extra)
