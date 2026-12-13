"""In der Silvesternacht stehen drei Kinder im Schnee, jedes mit einem grauen Stäbchen in der Hand. Sie knicken es, es leuchtet plötzlich bunt auf, und dann tanzen alle hüpfend und schwenken ihre Lichter durch die Nacht."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "knicklichter"
TITEL = "Knicklichter"
MODELL = "Opus 5.5"

KINDER = (("kind_rot", 14, (0, 255, 60), 40), ("kind_gelb", 32, (255, 0, 200), 52), ("kind_pink", 50, (0, 200, 255), 64))
TANZ, SCHLUSS = 80, 215


def stab(f, i, x):
    """Spitze und Fuß des Stäbchens; im Tanz kreist die Spitze um die Hand."""
    hx, hy = x + 2, 6
    if TANZ <= f < SCHLUSS:
        w = (f - TANZ) * 0.22 + i * 2.1
        return (hx, hy), (hx + 3 * math.cos(w), hy - 3 * abs(math.sin(w)) - 1)
    return (hx, hy + 1), (hx, hy - 2)


def strich(bild, a, b, farbe):
    for k in range(5):
        p = k / 4
        bild.setze(a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p, farbe)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    for i, (name, x0, farbe, knick) in enumerate(KINDER):
        x = x0 + (round(4 * math.sin((f - TANZ) * 0.05 + i)) if TANZ <= f < SCHLUSS else 0)
        y = 6
        if TANZ <= f < SCHLUSS:
            y -= round(2 * abs(math.sin(math.pi * (f + 3 * i) / 9)))
        haltung = "jubelt" if f >= SCHLUSS else "steht"
        zeilen, farben = gestalt(name, haltung)
        bild.figur(x - 3, y, zeilen, farben)
        if f >= SCHLUSS:
            continue
        a, b = stab(f, i, x)
        a, b = (a[0], a[1] + y - 6), (b[0], b[1] + y - 6)
        if f < knick:
            strich(bild, a, b, (90, 90, 100))
        elif f < knick + 6:                             # Knick: kurz geknickt, dann gerade
            bild.setze(a[0], a[1], (90, 90, 100))
            bild.setze(a[0] + 1, a[1] - 2, (90, 90, 100))
            bild.setze(a[0], a[1] - 1, farbe)
        else:
            if TANZ <= f < SCHLUSS:                     # Leuchtspur hinter der Spitze
                for k in (2, 4):
                    _, alt = stab(f - k, i, x)
                    bild.setze(alt[0], alt[1] + y - 6, tuple(c // (k) for c in farbe))
            strich(bild, a, b, farbe)
    if f >= SCHLUSS:                                    # zum Schluss: alle Lichter hoch in die Luft
        for _, x0, farbe, _ in KINDER:
            for k in range(4):
                bild.setze(x0 + 3, 3 + k, farbe)
            bild.setze(x0 + 3, 2, (255, 255, 255) if f // 6 % 2 else farbe)

bilder = szene("kammer", [], [eff("frage", 20, 18, 32, 1), eff("funken", 40, 10, 16, 3), eff("funken", 52, 10, 34, 3),
                             eff("funken", 64, 10, 52, 3), eff("ausruf", 70, 12, 32, 0)],
               ende=240, hinten=hinten, extra=extra)
