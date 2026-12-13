"""Im verschneiten Höllental steht ein Hirsch am Rand der Felsen. Mit einem gewaltigen Satz springt er über die enge Schlucht, während tief unten der Zug hindurchfährt."""
from szene import szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "hirschsprung"
TITEL = "Der Hirschsprung"
MODELL = "Opus 5.5"

ABSPRUNG, LANDUNG = 110, 135
FELS, SCHNEE = (85, 75, 80), (230, 236, 250)
STEHT = ["......k.k.", ".......kk.", "......bbk.", "......bbbn", "bbbbbbbb..", "bbbbbbbb..", ".bbbbbb...", ".b.b..b.b.", ".b.b..b.b."]
FLIEGT = STEHT[:7] + ["b......b..", "b.......b."]
FARBEN = {"k": (210, 190, 150), "b": (150, 85, 35), "n": (40, 20, 10)}
WEG = [(0, -12, 0), (60, 4, 0), (90, 13, 0), (ABSPRUNG, 13, 0), (LANDUNG, 43, 0), (240, 43, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
        b.rechteck(54, 1, 3, 3, (240, 240, 200))        # Mond
        for x in range(64):                             # Felsen links und rechts, Schlucht dazwischen
            if x < 25 or x > 40:
                b.rechteck(x, 9, 1, 7, FELS)
                b.setze(x, 9, SCHNEE)
                if (x * 7) % 5 == 0:
                    b.setze(x, 11 + x % 4, (65, 55, 60))
            else:
                b.setze(x, 15, (60, 60, 70))
    x = (f - 80) * 0.9 - 6                              # Zug tief unten
    if -10 < x < 70:
        for dx in range(10):
            if 25 <= round(x) + dx <= 40:
                bild.setze(round(x) + dx, 14, (220, 30, 30) if dx > 6 else (255, 210, 80))


def extra(bild, f, leer):
    x, _ = pfad(f, WEG)
    if f >= 220:
        return
    luft = ABSPRUNG <= f < LANDUNG
    p = (f - ABSPRUNG) / (LANDUNG - ABSPRUNG)
    y = -round(8 * p * (1 - p)) if luft else 0
    zeilen = FLIEGT if luft else STEHT
    if f > 60 and f // 10 % 9 == 0 and not luft:
        zeilen = STEHT
    bild.figur(round(x) - 5, y, zeilen, FARBEN, f >= LANDUNG + 40 and f < LANDUNG + 70)


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
