"""Über dem stillen See steigen in der Silvesternacht die Raketen auf, und jedes Feuerwerk spiegelt sich im Wasser. Die Ente schaut verwundert erst nach oben, dann nach unten."""
from szene import szene, eff
from _winterbild import winterhimmel
import math

NAME = "feuerwerk_see"
TITEL = "Feuerwerk über dem See"
MODELL = "Opus 5.5"

UFER = 9
WASSER = (10, 25, 60)
RAKETEN = [(15, 16, (255, 80, 80)), (60, 44, (120, 200, 255)), (105, 28, (255, 210, 60)), (150, 52, (200, 120, 255)), (190, 12, (120, 255, 140))]
ENTE = (["..g.", ".ggy", "bbb.", "bbbb"], {"g": (0, 140, 70), "y": (255, 190, 0), "b": (140, 100, 60)})


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
        b.rechteck(0, UFER, 64, 16 - UFER, WASSER)
        b.rechteck(0, UFER, 64, 1, (40, 40, 55))


def setze_beide(bild, x, y, farbe):
    if 0 <= y < UFER:
        bild.setze(x, y, farbe)
        sy = 2 * UFER + 1 - y
        if sy < 16 and (x + sy) % 2 == 0:
            bild.setze(x, sy, tuple(c // 2 for c in farbe))


def extra(bild, f, leer):
    for t, x, farbe in RAKETEN:
        u = f - t
        if 0 <= u < 10:
            setze_beide(bild, x, UFER - 1 - u // 2, (255, 230, 180))
        elif 10 <= u < 34:
            r = (u - 10) / 5
            for k in range(10):
                w = k * math.pi / 5
                setze_beide(bild, round(x + r * math.cos(w)), round(3 + r * math.sin(w) * 0.8), farbe if u < 28 else tuple(c // 2 for c in farbe))
    oben = (f // 40) % 2 == 0
    zeilen, farben = ENTE
    z = list(zeilen)
    if not oben:
        z = ["....", ".ggg", "bbby", "bbbb"]
    bild.figur(30, 10 + (f // 10) % 2, z, farben, False)


bilder = szene("kammer", [], [eff("frage", 120, 25, 32, 2)], ende=240, hinten=hinten, extra=extra)
