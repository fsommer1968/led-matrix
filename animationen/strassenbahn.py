"""Mitten auf der Strecke geht der Straßenbahn der Strom aus. Da spannt der Weihnachtsmann kurzerhand sein Rentier davor."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "strassenbahn"
TITEL = "Die Straßenbahn"
MODELL = "Opus 5.5"

AUS, ZUG = 70, 170
KOEPFE = [(255, 40, 120), (255, 200, 0), (0, 170, 255), (90, 60, 30), (230, 230, 240)]


def ort(f):
    if f < AUS:
        return round(zwischen(f, 6, AUS - 6, -42, -8))
    return round(-8 + max(0, f - ZUG) * 0.85)


def bahn(bild, x, licht):
    rot, creme = ((215, 20, 25), (245, 225, 180)) if licht else ((105, 12, 18), (110, 100, 85))
    bild.rechteck(x + 1, 3, 36, 1, (90, 92, 110))
    bild.rechteck(x, 4, 38, 5, creme)
    bild.rechteck(x, 9, 38, 4, rot)
    for wx in (x + 5, x + 10, x + 27, x + 32):
        bild.rechteck(wx, 13, 2, 1, (95, 95, 110))
    for k in range(5):
        wx = x + 2 + k * 7
        bild.rechteck(wx, 5, 5, 4, (255, 215, 110) if licht else (14, 14, 30))
        farbe = KOEPFE[k] if licht else tuple(c // 3 for c in KOEPFE[k])
        bild.rechteck(wx + 1, 6, 3, 1, farbe)
        bild.rechteck(wx + 1, 7, 3, 2, (214, 173, 143) if licht else (75, 60, 50))
    bild.setze(x + 37, 10, (255, 250, 200) if licht else (60, 60, 60))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 1, (80, 84, 105))  # Fahrdraht


def extra(bild, f, leer):
    x = ort(f)
    if x > 64:
        return
    licht = f < AUS or f >= ZUG + 6
    if AUS <= f < AUS + 14:
        licht = f // 2 % 2 == 0
    bild.rechteck(x + 18, 1, 1, 2, (150, 155, 180))
    if AUS - 2 <= f < AUS + 14:
        for k in range(5):
            bild.setze(x + 15 + (k * 7 + f) % 8, (f + k) % 3, GELB if k % 2 else WEISS)
    bahn(bild, x, licht)
    if f >= 152:                                # die Zugleine
        rx = 42 if f < ZUG else 42 + (f - ZUG) * 0.85
        bild.linie(x + 38, 10, round(rx) - 4, 9, (190, 110, 40))


bilder = szene("schneefeld", [
    fig("weihnachtsmann", P(104, 72, **L), P(128, 57, **L), P(150, 57, **L), P(ZUG - 4, 57, bewegung="huepfen", **R), P(ZUG, 57, **R), P(ZUG + 20, 80, **R)),
    fig("rentier", P(112, 80, **L), P(144, 42, **L), P(152, 42, **R), P(ZUG, 42, **R), P(246, 42 + round(76 * 0.85), **R))],
    [eff("ausruf", AUS + 4, 18, 8, 0), eff("frage", AUS + 22, 20, 28, 0), eff("herz", ZUG, 24, 20, 0), eff("herz", ZUG + 12, 22, 34, 0)], ende=246, hinten=hinten, extra=extra)
