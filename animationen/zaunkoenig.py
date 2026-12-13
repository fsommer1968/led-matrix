"""Der winzige Zaunkönig hüpft auf den verschneiten Gartenzaun und schmettert sein Lied. Er singt so laut, dass der Schnee Stück für Stück vom Zaun rieselt."""
from szene import eff, szene
from _winterbild import winterhimmel

NAME = "zaunkoenig"
TITEL = "Der Zaunkönig"
MODELL = "Opus 5.5"

SINGT = (50, 100, 150)
HOLZ, WEISS, VOGEL, BAUCH = (140, 95, 55), (240, 245, 255), (130, 85, 45), (200, 160, 110)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(4, 9, 56, 1, HOLZ)
        for x in range(6, 60, 5):
            b.rechteck(x, 7, 2, 6, HOLZ)
    for i, x in enumerate(range(6, 60, 5)):             # Schnee auf den Pfosten
        weg = sum(1 for t in SINGT if f >= t + 5 + abs(x - 31) // 3)
        if weg < 3 - (i % 3 == 0):
            bild.rechteck(x, 6, 2, 1, WEISS)
            if weg < 1:
                bild.rechteck(x - 1, 8, 4, 1, WEISS)


def extra(bild, f, leer):
    x = 31
    y = 4 if f >= 30 else -4 + f * 8 // 30
    bild.rechteck(x, y, 3, 2, VOGEL)
    bild.setze(x + 1, y + 1, BAUCH)
    bild.setze(x + 3, y, (60, 40, 20))
    bild.setze(x - 1, y - 1, VOGEL)                     # Schwanz nach oben
    for t in SINGT:
        u = f - t
        if 0 <= u < 18 and u % 4 < 2:
            bild.setze(x + 4, y, (255, 200, 60))
            for k in range(3):
                bild.setze(x + 5 + k + u // 3, y - 1 - k % 2, (255, 230, 150))
        if 4 <= u < 20:
            for k in range(6):
                bild.setze(8 + k * 9 + u % 3, 7 + (u - 4) // 3, WEISS)


bilder = szene("kammer", [], [eff("note", 55, 25, 38, 1), eff("note", 105, 25, 38, 1), eff("note", 155, 25, 38, 1), eff("herz", 200, 30, 32, 1)],
               ende=240, hinten=hinten, extra=extra)
