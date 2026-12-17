"""In der Silvesternacht platzt jede Rakete ein Stück höher als die vorige, und aus jedem Funkenregen bleibt ein leuchtender Stern am Himmel stehen. Der Wichtel hüpft von Stern zu Stern hinauf, bis er oben in der Mondsichel landet und von dort jubelnd herunterwinkt."""
import math

from szene import blume, gestalt, sternchen, szene
from basis import WEISS, mischen

NAME = "funkentreppe"
TITEL = "Die Funkentreppe"
MODELL = "Opus 5.5"

HIMMEL, BODEN, KANTE, FUNKEL = (4, 6, 30), (200, 215, 240), (240, 245, 255), (150, 150, 190)
MOND = ["..mm.....", ".mmm.....", "mmm......", "mmm......", "mmm......", "mmm......", "mmm......", "mmmm....m",
        ".mmmmmmm.", "..mmmmm.."]
MOND_F = {"m": (190, 160, 60)}
MX, MY = 52, -14                                     # Mond: linke Kante, oberste Weltzeile
WICHTEL, JUBEL = gestalt("wichtel"), gestalt("wichtel", "jubelt")
GOLD = (255, 210, 60)
# Raketen: (Start, Platzen, Sternmitte x, Weltzeile des Sterns, Farbe)
RAKETEN = [(34, 46, 16, 10, (255, 0, 160)), (72, 84, 26, 6, (0, 200, 255)), (108, 120, 36, 2, (0, 220, 90)),
           (144, 156, 46, -2, (255, 120, 0))]
# Sprünge des Wichtels: (Beginn, Landung, Mitte x, Fußzeile, Bogenhöhe)
SPRUENGE = [(52, 64, 16, 9, 3), (90, 102, 26, 5, 3), (126, 138, 36, 1, 3), (162, 174, 46, -3, 3), (186, 198, MX + 6, MY + 7, 2)]
START = (6, 13)
WINKT = 202
KAMERA = [(0, -14), (10, -14), (34, 0), (72, 0), (88, -4), (108, -4), (124, -8), (144, -8), (160, -12), (174, -12),
          (186, -14), (240, -14)]                   # schwenkt schon hoch, während die Rakete steigt
STERNE = ((4, -12), (20, -9), (33, -13), (44, -6), (12, -2), (30, 4), (58, 2), (40, 9), (8, 6), (22, -5))


def kamera(f):
    """Oberste sichtbare Weltzeile; weich geblendet zwischen den Stützpunkten."""
    for (t0, k0), (t1, k1) in zip(KAMERA, KAMERA[1:]):
        if f <= t1:
            p = (f - t0) / (t1 - t0)
            return round(k0 + (k1 - k0) * (1 - math.cos(math.pi * p)) / 2)
    return KAMERA[-1][1]


def hinten(bild, f, leer):
    k = kamera(f)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for sx, sy in STERNE:
            b.setze(sx, sy - k, FUNKEL)
        b.figur(MX, MY - k, MOND, MOND_F)
        if 13 - k < 16:                             # verschneiter Boden mit zwei Tannen
            b.rechteck(0, 13 - k, 64, 3, BODEN)
            b.rechteck(0, 13 - k, 64, 1, KANTE)
            for tx in (52, 59):
                b.figur(tx, 4 - k, *gestalt("tanne"))


def wichtel(f):
    """(Mitte x, Fußzeile in Weltkoordinaten, in der Luft?)"""
    x, y = START
    for t0, t1, x1, y1, h in SPRUENGE:
        if f < t0:
            return x, y, False
        if f < t1:
            p = (f - t0) / (t1 - t0)
            return x + (x1 - x) * p, y + (y1 - y) * p - h * math.sin(math.pi * p), True
        x, y = x1, y1
    return x, y, False


def extra(bild, f, leer):
    k = kamera(f)
    for i, (start, platzt, sx, sy, farbe) in enumerate(RAKETEN):
        if start <= f < platzt:                     # Rakete steigt vom Boden auf
            p = (f - start) / (platzt - start)
            ry = round(13 + (sy - 13) * p) - k
            bild.setze(sx, ry, GOLD)
            bild.setze(sx, ry + 1, (150, 80, 0))
            bild.setze(sx, ry + 2, (60, 30, 0))
        blume(bild, f, platzt, sx, sy - k, farbe, 4)
        weg = SPRUENGE[i + 1][0] + 4                # danach leuchtet der Stern als Treppenstufe ruhig weiter
        if platzt + 4 <= f < weg:
            sternchen(bild, sx, sy - k, farbe=WEISS if (f // 4) % 2 else GOLD)
        elif f >= weg:
            sternchen(bild, sx, sy - k, farbe=mischen(HIMMEL, GOLD, 0.6))
    x, y, luft = wichtel(f)
    zeilen, farben = JUBEL if luft else WICHTEL
    if f >= WINKT:                                  # winkt oben aus der Mondsichel
        zeilen, farben = JUBEL if (f // 6) % 2 else WICHTEL
    bild.figur(round(x) - 2, round(y) - 7 - k, zeilen, farben)
    if f >= WINKT:                                  # zur Feier noch zwei Raketen unten
        blume(bild, f, WINKT + 6, 30, 9, (255, 0, 160), 4)
        blume(bild, f, WINKT + 18, 16, 6, (0, 200, 255), 3)


bilder = szene("kammer", [], [], ende=240, hinten=hinten, extra=extra)
