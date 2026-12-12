"""Ein eiskalter Wintermorgen: Zwei Kinder pusten um die Wette Atemwolken in die Luft. Die Wolken werden immer größer – und die letzte wird ein Herz."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "atemwolken"
TITEL = "Atemwolken"
MODELL = "Opus 5.5"

PUSTEN = [(30, 0), (60, 1), (90, 0), (120, 1), (150, 0)]
HERZ = 180
WOLKE = (210, 220, 240)
HERZFORM = ["0110110", "1111111", "1111111", "0111110", "0011100", "0001000"]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False)


def extra(bild, f, leer):
    for k, (t, wer) in enumerate(PUSTEN):
        u = f - t
        if 0 <= u < 40:
            r = min(1 + k // 2 + 1, 1 + u // 6)
            x = 22 + u // 4 if wer == 0 else 40 - u // 4
            y = 6 - u // 10
            bild.kreis(x, y, r, WOLKE)
    u = f - HERZ
    if u >= 0:
        dy = min(4, u // 8)
        for zy, zeile in enumerate(HERZFORM):
            for zx, c in enumerate(zeile):
                if c == "1":
                    bild.setze(28 + zx, 6 - dy + zy, (255, 150, 170) if u > 20 else WOLKE)


bilder = szene("kammer", [
    fig("kind_rot", P(0, -6, **R), P(20, 14, **R), *[P(t + 2, 14, bewegung="wackeln", **R) for t, w in PUSTEN if w == 0], P(HERZ, 14, **R), P(HERZ + 24, 14, haltung="jubelt"), P(240, 14, haltung="jubelt")),
    fig("kind_pink", P(0, 70, **L), P(20, 44, **L), *[P(t + 2, 44, bewegung="wackeln", **L) for t, w in PUSTEN if w == 1], P(HERZ, 44, **L), P(HERZ + 24, 44, haltung="jubelt"), P(240, 44, haltung="jubelt"))],
    [eff("stern", HERZ + 24, 20, 31, 0)],
    ende=240, hinten=hinten, extra=extra)
