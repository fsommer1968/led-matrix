"""Das Kind öffnet am Adventskalender Türchen 13 – es ist leer. Papa daneben kaut verdächtig und hat Schokolade am Mund."""
from basis import klein_text
from szene import L, P, R, eff, fig, szene

NAME = "tuerchen_leer"
TITEL = "Türchen 13"
MODELL = "Opus 5.5"

AUF, ERTAPPT = 70, 120
ROT, GOLD = (170, 20, 30), (255, 200, 0)
TUEREN = [(23 + 6 * (i % 4), 1 + 5 * (i // 4)) for i in range(8)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(21, 0, 26, 11, ROT)
        for x, y in TUEREN:
            b.rechteck(x, y, 5, 4, (120, 10, 20))
        for x, y in TUEREN[:3]:
            b.rechteck(x, y, 5, 4, (60, 30, 20))


def extra(bild, f, leer):
    x, y = TUEREN[3 + 1]
    if f < AUF:
        klein_text(bild, x + 1 - 1, y, "13", GOLD)
    else:
        bild.rechteck(x, y, 5, 4, (20, 10, 10))         # leer
        bild.rechteck(x - 4, y, 4, 4, (150, 10, 20))    # die offene Tür
    if f >= ERTAPPT:                                    # Schokolade an Papas Mund
        bild.setze(54, 5, (110, 60, 20))
        bild.setze(55, 5, (110, 60, 20))


bilder = szene("kammer", [
    fig("kind_gelb", P(0, -6, **R), P(40, 16, **R), P(44, 16, haltung="jubelt", bewegung="huepfen"), P(AUF - 6, 16, **R), P(AUF + 10, 16, **R), P(ERTAPPT, 16, **R), P(ERTAPPT + 4, 16, bewegung="wackeln", **R), P(ERTAPPT + 20, 16, **R), P(240, 16, **R)),
    fig("laeufer", P(0, 55, **L), P(ERTAPPT - 10, 55, bewegung="wackeln", **L), P(ERTAPPT, 55, **L), P(ERTAPPT + 40, 55, **L), P(ERTAPPT + 46, 55, haltung="jubelt"), P(240, 55, haltung="jubelt"))],
    [eff("frage", AUF + 4, 30, 16, 0), eff("frage", AUF + 36, 20, 16, 0), eff("ausruf", ERTAPPT + 2, 16, 16, 0), eff("herz", ERTAPPT + 50, 30, 55, 0), eff("herz", ERTAPPT + 60, 30, 16, 0)],
    ende=240, hinten=hinten, extra=extra)
