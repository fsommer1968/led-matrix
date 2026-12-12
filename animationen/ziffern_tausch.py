"""Um Mitternacht steigt ein Arbeiter auf die Leiter an der großen Jahreszahl über der Stadt, nimmt die alte letzte Ziffer ab und hängt die neue auf. Dann geht das Feuerwerk los."""
from basis import BUNT, NEUES_JAHR, klein_text
from szene import L, P, R, eff, fig, szene, zwischen
from _silvesterbild import rakete

NAME = "ziffern_tausch"
TITEL = "Die neue Ziffer"
MODELL = "Opus 5.5"

AB, DRAN = 90, 130
GOLD = (255, 200, 60)
X0 = 22


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (4, 6, 30))
        b.rechteck(0, 14, 64, 2, (60, 60, 80))
        for x, h in ((0, 4), (6, 6), (50, 5), (57, 7)):
            b.rechteck(x, 14 - h, 5, h, (30, 30, 50))
        b.rechteck(X0 - 1, 1, 17, 7, (60, 40, 30))
        klein_text(b, X0, 2, str(NEUES_JAHR)[:3], GOLD)
        b.rechteck(36, 8, 2, 6, (190, 160, 110))       # Leiter
        for y in (9, 11, 13):
            b.setze(37, y, (190, 160, 110))


def extra(bild, f, leer):
    alt, neu = str(NEUES_JAHR - 1)[3], str(NEUES_JAHR)[3]
    if f < AB:
        klein_text(bild, X0 + 12, 2, alt, GOLD)
    elif f < AB + 14:
        klein_text(bild, X0 + 12 + round(zwischen(f, AB, AB + 14, 0, 8)), round(zwischen(f, AB, AB + 14, 2, 9)), alt, (150, 120, 60))
    if AB + 20 <= f < DRAN:
        klein_text(bild, X0 + 20 - round(zwischen(f, AB + 20, DRAN, 0, 8)), round(zwischen(f, AB + 20, DRAN, 9, 2)), neu, GOLD)
    if f >= DRAN:
        klein_text(bild, X0 + 12, 2, neu, GOLD if f % 10 < 6 or f > DRAN + 30 else (255, 255, 255))
        for i, t in enumerate(range(DRAN + 10, 235, 12)):
            rakete(bild, f, t, (8, 50, 15, 58, 4, 45)[i % 6], BUNT[i % len(BUNT)], fenster=(0, 0, 64, 14))


bilder = szene("kammer", [
    fig("laeufer", P(0, -6, **R), P(40, 36, **R), P(60, 36, y=8, **R), P(AB, 36, y=8, **L), P(AB + 4, 36, y=8, bewegung="wackeln", **L), P(DRAN, 36, y=8, bewegung="wackeln", **L), P(DRAN + 6, 36, y=8, haltung="jubelt"), P(240, 36, y=8, haltung="jubelt"))],
    [eff("stern", DRAN, 20, 38, 0), eff("konfetti", DRAN + 20, 60, 30, 0)],
    ende=240, hinten=hinten, extra=extra)
