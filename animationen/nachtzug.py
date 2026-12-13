"""Der Nachtzug fährt mit hell erleuchteten Fenstern durch die verschneite Winterlandschaft. In einem Fenster winkt ein Kind hinaus in die Nacht."""
from szene import szene
from _winterbild import winterhimmel

NAME = "nachtzug"
TITEL = "Der Nachtzug"
MODELL = "Opus 5.5"

WAGEN, FENSTER, KIND = (40, 70, 130), (255, 210, 100), (220, 40, 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        for x in range(64):
            h = 7 + abs((x % 24) - 12) // 3
            b.rechteck(x, h, 1, 13 - h, (40, 50, 80))
        b.rechteck(0, 12, 64, 1, (90, 90, 100))


def extra(bild, f, leer):
    x0 = round(70 - f * 0.45)
    for w in range(4):
        x = x0 + w * 15
        if x > 64 or x < -15:
            continue
        bild.rechteck(x, 6, 14, 5, WAGEN)
        bild.rechteck(x, 5, 14, 1, (30, 50, 90))
        for k in range(3):
            fx = x + 2 + k * 4
            if w == 1 and k == 1:
                bild.rechteck(fx, 7, 2, 2, FENSTER)
                bild.setze(fx, 7, KIND)
                if f % 10 < 5:
                    bild.setze(fx - 1, 6, (220, 180, 150))
            else:
                bild.rechteck(fx, 7, 2, 2, FENSTER)
        for rx in (x + 2, x + 11):
            bild.setze(rx, 11, (20, 20, 20))
    if x0 < 64:                                         # Licht vorn
        bild.setze(x0 - 1, 9, (255, 255, 200) if f % 6 < 3 else (220, 220, 160))


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
