"""Mitten auf dem verschneiten Hof sprüht eine Feuerwerksfontäne goldene Funken in die Silvesternacht. Drei Kinder tanzen hüpfend im Kreis um sie herum, mal davor, mal dahinter."""
import math

from szene import gestalt, szene
from _winterbild import winterhimmel

NAME = "fontaene"
TITEL = "Tanz um die Fontäne"
MODELL = "Opus 5.5"

MX, AN, AUS = 32, 20, 222
FUNKEN = ((255, 230, 80), (255, 150, 0), (255, 255, 220))
KINDER = ("kind_rot", "kind_gelb", "kind_pink")


def kinder(bild, f, vorn):
    for i, name in enumerate(KINDER):
        w = f * 0.035 + i * 2 * math.pi / 3
        if (math.sin(w) > 0) != vorn:
            continue
        zeilen, farben = gestalt(name, "geht", f // 4 % 2)
        x = MX + 17 * math.cos(w)
        y = 13 - 2 * abs(math.sin(math.pi * (f + 5 * i) / 10))
        bild.figur(round(x - 3), round(y) - 7, zeilen, farben, spiegeln=math.sin(w) < 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
    kinder(bild, f, False)


def extra(bild, f, leer):
    bild.rechteck(MX - 1, 11, 3, 2, (200, 30, 30))
    bild.setze(MX, 10, (255, 230, 80))
    if AN <= f <= AUS:
        stark = min(1, (f - AN) / 20, (AUS - f) / 15)
        for k in range(14):
            u = (f + k * 5) % 16
            dx = ((k * 7) % 9 - 4) * 0.14 * stark
            bild.setze(MX + dx * u, 10 - u * 1.2 * stark + 0.06 * u * u, FUNKEN[k % 3] if u < 12 else (120, 60, 0))
    kinder(bild, f, True)


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
