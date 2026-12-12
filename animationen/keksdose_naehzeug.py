"""Zwei Kinder entdecken die blaue Keksdose und öffnen sie voller Vorfreude. Drin ist nur Nähzeug – bis Mama mit echten Plätzchen kommt."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "keksdose_naehzeug"
TITEL = "Die Keksdose"
MODELL = "Opus 5.5"

AUF, MAMA = 96, 160
TISCH, DOSE, MUSTER = (120, 72, 36), (20, 50, 170), (150, 170, 230)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(20, 10, 24, 1, TISCH)
        b.rechteck(22, 11, 1, 3, TISCH)
        b.rechteck(41, 11, 1, 3, TISCH)
        b.rechteck(25, 6, 14, 4, DOSE)
        for x in range(26, 38, 3):
            b.setze(x, 7, MUSTER)
            b.setze(x + 1, 8, MUSTER)


def extra(bild, f, leer):
    p = zwischen(f, AUF, AUF + 10, 0, 1)
    dx, dy = round(24 + 20 * p), round(5 - 3 * p - 3 * p * (1 - p) * 4)
    if f >= AUF + 2:                                    # das Nähzeug
        for x, farbe in ((27, (220, 30, 40)), (30, (0, 170, 60)), (33, (255, 200, 0))):
            bild.rechteck(x, 5, 2, 1, farbe)
            bild.setze(x, 4, (200, 200, 210))
        bild.linie(36, 2, 36, 5, (210, 210, 225))       # die Nadel mit Faden
        bild.setze(37, 3, (220, 30, 40))
        bild.rechteck(29, 4, 1, 1, (255, 120, 160))
    bild.rechteck(dx, dy, 16, 1, (40, 80, 210))         # der Deckel
    bild.setze(dx + 7, dy - 1, MUSTER)
    bild.setze(dx + 8, dy - 1, MUSTER)
    if f >= MAMA:                                       # Mamas Teller mit Plätzchen
        mx = round(zwischen(f, MAMA, MAMA + 22, -6, 5))
        bild.rechteck(mx + 3, 8, 6, 1, (200, 200, 215))
        for k, farbe in enumerate(((190, 120, 50), (240, 200, 120), (150, 80, 30))):
            bild.rechteck(mx + 3 + 2 * k, 7, 2, 1, farbe)


bilder = szene("kammer", [
    fig("kind_rot", P(0, -6, **R), P(36, 16, **R), P(50, 16, haltung="jubelt", bewegung="huepfen"), P(AUF - 4, 16, **R), P(MAMA + 24, 16, **L), P(MAMA + 30, 16, haltung="jubelt", bewegung="huepfen"), P(240, 16, haltung="jubelt")),
    fig("kind_pink", P(0, 70, **L), P(40, 50, **L), P(52, 50, haltung="jubelt", bewegung="huepfen"), P(AUF - 4, 50, **L), P(MAMA + 30, 50, haltung="jubelt", bewegung="huepfen"), P(240, 50, haltung="jubelt")),
    fig("mama", P(MAMA, -6, **R), P(MAMA + 22, 5, **R), P(240, 5, **R))],
    [eff("frage", AUF + 10, 40, 15, 0), eff("frage", AUF + 16, 36, 49, 0), eff("stern", AUF + 6, 16, 36, 0), eff("herz", MAMA + 32, 30, 16, 0), eff("herz", MAMA + 40, 30, 49, 0)],
    ende=240, hinten=hinten, extra=extra)
