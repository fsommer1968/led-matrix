"""Zwei Kinder rollen eine Schneekugel über die Wiese, und mit jedem Schritt wird sie dicker, bis sie größer ist als die beiden. Oben an der Kuppe rollt sie plötzlich ganz allein den Hang hinab und davon, und die Kinder rennen ihr hinterher."""
import math

from szene import P, R, L, eff, fig, gestalt, szene

NAME = "schneekugel_rollt"
TITEL = "Zu dick gerollt"
MODELL = "Opus 5.5"

HIMMEL, SCHNEE, KANTE = (110, 160, 220), (200, 215, 240), (240, 245, 255)
KUGEL, SCHATTEN, SPUR = (245, 248, 255), (150, 165, 215), (120, 130, 180)
KUPPE, LOS, WEG, HINTERHER = 30, 140, 186, 156


def boden(x):
    """Oberste Schneezeile: oben flach, ab der Kuppe fällt der Hang nach rechts ab."""
    return 12 if x < KUPPE else min(15, 12 + (x - KUPPE) * 3 // 18)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):
            b.rechteck(x, boden(x), 1, 16, SCHNEE)
            b.setze(x, boden(x), KANTE)


def kugel(f):
    """Mitte x und Radius der Kugel."""
    if f < LOS:
        p = f / LOS
        return 14 + 16 * p, 1.2 + 4.2 * p
    u = f - LOS                                     # rollt den Hang hinab und wird immer schneller
    return 30 + 0.04 * u * u + 0.2 * u, 5.4


def extra(bild, f, leer):
    x, r = kugel(f)
    if x - r < 64:
        cy = min(boden(round(x)), boden(round(x + r / 2))) - r - 0.3
        bild.kreis(x, cy, r, SCHATTEN)
        bild.kreis(x - 0.6, cy - 0.6, r - 0.7, KUGEL)
        w = x / max(r, 1.5)                          # ein Fleck dreht sich mit
        bild.setze(x + (r - 1) * math.cos(w), cy + (r - 1) * math.sin(w), SPUR)
    for i, name in enumerate(("kind_rot", "kind_pink")):
        if f < LOS:                                 # schieben hinter der Kugel her
            kx = round(x - r) - 6 - 5 * i
            haltung, k = "geht", (f // 6 + i) % 2
        elif f < HINTERHER:                         # bleiben stehen und staunen
            kx = round(kugel(LOS)[0] - 5.4) - 6 - 5 * i
            haltung, k = ("jubelt", 0) if (f - LOS) // 6 % 2 else ("steht", 0)
        else:                                       # rennen hinterher
            kx = round(kugel(LOS)[0] - 5.4) - 6 - 5 * i + (f - HINTERHER) // 2
            haltung, k = "geht", (f // 4 + i) % 2
        zeilen, farben = gestalt(name, haltung, k)
        bild.figur(kx, boden(kx + 3) - 8, zeilen, farben)


bilder = szene("kammer", [],
    [eff("ausruf", LOS + 2, 14, 22, 0), eff("ausruf", LOS + 18, 14, 14, 0)],
    ende=240, extra=extra, hinten=hinten)
