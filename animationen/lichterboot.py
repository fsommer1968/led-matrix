"""Ein kleines Boot mit einer bunten Lichterkette gleitet über den dunklen See. Die Lichter blinken und spiegeln sich zitternd im Wasser."""
from szene import szene
from _winterbild import winterhimmel

NAME = "lichterboot"
TITEL = "Das Lichterboot"
MODELL = "Opus 5.5"

UFER, WASSER = 10, (10, 25, 60)
FARBEN = ((255, 60, 60), (255, 210, 0), (60, 200, 255), (100, 255, 120), (255, 120, 220))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
        b.rechteck(0, UFER, 64, 16 - UFER, WASSER)


def extra(bild, f, leer):
    x = round(-16 + f * 0.36)
    bild.rechteck(x, UFER - 1, 14, 1, (130, 80, 40))    # Rumpf
    bild.rechteck(x + 1, UFER, 12, 1, (100, 60, 30))
    bild.rechteck(x + 7, 2, 1, 7, (170, 170, 180))      # Mast
    lichter = [(x + 7 - k, 2 + k) for k in range(1, 7)] + [(x + 7 + k, 2 + k) for k in range(1, 7)]
    for i, (lx, ly) in enumerate(lichter):
        if (i + f // 6) % 4:
            farbe = FARBEN[i % 5]
            bild.setze(lx, ly, farbe)
            sy = 2 * UFER - ly
            if sy < 16 and (f // 3 + i) % 2:
                bild.setze(lx + (f // 4) % 2, sy, tuple(c // 3 for c in farbe))


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
