"""Tief unten in der Schlucht leuchten die Buden des Weihnachtsmarkts, Leute schlendern von Stand zu Stand. Hoch oben fährt der Zug über den steinernen Viadukt."""
from szene import P, R, L, fig, szene

NAME = "ravennaschlucht"
TITEL = "Weihnachtsmarkt in der Schlucht"
MODELL = "Opus 5.5"

FELS, STEIN, BOGEN = (55, 45, 50), (150, 145, 150), (20, 20, 45)
BUDEN = (8, 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (15, 18, 45))
        for y in range(16):                             # Felswände
            b.rechteck(0, y, max(0, 5 - y // 3), 1, FELS)
            b.rechteck(64 - max(0, 5 - y // 3), y, 5, 1, FELS)
        b.rechteck(0, 3, 64, 2, STEIN)                  # Viadukt
        for x in range(2, 64, 12):                      # Pfeiler und Bögen
            b.rechteck(x, 5, 3, 4, STEIN)
            b.setze(x + 3, 5, STEIN)
            b.setze(x - 1, 5, STEIN)
        b.rechteck(0, 14, 64, 2, (220, 228, 245))
        for x in BUDEN:
            b.rechteck(x, 10, 14, 4, (110, 60, 30))
            b.rechteck(x - 1, 9, 16, 1, (235, 240, 255))
            b.rechteck(x + 2, 11, 10, 2, (255, 190, 80))
    for x in BUDEN:                                     # Lichterkette blinkt langsam
        for d in range(0, 16, 5):
            bild.setze(x - 1 + d, 8, (255, 210, 0) if (d + f // 20) % 2 else (255, 80, 60))
    for start in (10, 110):                             # Zug
        x = (f - start) * 0.7 - 20
        if -20 < x < 70:
            x = round(x)
            bild.rechteck(x, 1, 5, 2, (220, 30, 30))
            for w in (1, 2):
                bild.rechteck(x - 7 * w, 1, 6, 2, (0, 110, 60))
                bild.setze(x - 7 * w + 2, 1, (255, 230, 120))
            if f % 6 < 3:
                bild.setze(x + 1, 0, (180, 180, 190))


bilder = szene("kammer", [
    fig("kind_rot", P(0, -4, y=15, **R), P(60, 16, y=15, **R), P(90, 16, y=15, **R), P(160, 46, y=15, **R), P(200, 46, y=15, **R), P(200, 70, y=15, **R)),
    fig("mama", P(30, 70, y=15, **L), P(100, 30, y=15, **L), P(140, 30, y=15, **L), P(200, -6, y=15, **L))],
    ende=200, hinten=hinten)
