"""In der Winternacht steigt ein Fackelzug durch den Schnee hinauf zur Burgruine über der Stadt. Oben sammeln sich die Lichter rund um den alten Turm."""
from szene import szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "kastelburg"
TITEL = "Fackelzug zur Burgruine"
MODELL = "Opus 5.5"

STEIN, DUNKEL = (130, 125, 135), (60, 55, 65)
WEG = [(0, -2, 14), (60, 18, 13), (110, 30, 10), (150, 40, 7), (175, 44, 6)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
        for x in range(64):                             # Burgberg
            h = 14 if x < 16 else max(6, 14 - (x - 16) // 3)
            b.rechteck(x, h, 1, 16 - h, (215, 222, 242))
        b.rechteck(46, 1, 6, 6, STEIN)                  # Turm
        for x in (46, 48, 50):
            b.setze(x, 0, STEIN)
        b.rechteck(48, 3, 2, 2, DUNKEL)
        b.rechteck(53, 3, 7, 3, STEIN)                  # Mauerrest
        b.setze(56, 4, DUNKEL)
        b.setze(55, 2, STEIN)
        b.setze(58, 2, STEIN)
        for x in (2, 7, 12):                            # Häuser der Stadt unten
            b.rechteck(x, 13, 3, 3, (70, 45, 40))
            b.setze(x + 1, 14, (255, 200, 80))


def extra(bild, f, leer):
    for k in range(7):
        t = f - k * 14
        if t < 0:
            continue
        x, y = pfad(min(t, 175), WEG)
        if t >= 175:                                    # oben im Kreis
            x, y = 40 + (k % 4) * 3 + (k > 3) * 12, 6 - (k % 2)
        x, y = round(x), round(y)
        bild.rechteck(x, y - 2, 1, 2, (40, 40, 60))
        bild.setze(x + 1, y - 3, (255, 150, 30) if (f + k) % 4 < 2 else (255, 220, 80))


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
