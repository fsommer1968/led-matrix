"""Zwei Wichtel tragen eine Leiter über den dunklen Himmel, einer klettert hinauf und hängt Stern für Stern auf. Am Ende funkelt der ganze Nachthimmel."""
from szene import L, P, R, eff, fig, sternchen, szene
from _pfad import pfad

NAME = "sterne_aufhaengen"
TITEL = "Wer hängt die Sterne auf?"
MODELL = "Opus 5.5"

STATIONEN = ((12, 30), (28, 76), (44, 122), (58, 168))   # Leiter bei x, Ankunft t
STERNE = [((x - 3, 2), t + 16) for x, t in STATIONEN] + [((x + 3, 4), t + 22) for x, t in STATIONEN]
LEITER = [(0, -6, 0)] + [p for x, t in STATIONEN for p in ((t, x, 0), (t + 40, x, 0))]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, (3, 4, 24))
        b.rechteck(0, 14, 64, 2, (60, 70, 120))
    x = round(pfad(f, LEITER)[0])
    for dx in (-2, 1):
        bild.linie(x + dx, 8, x + dx, 13, (170, 120, 60))
    for y in (9, 11, 13):
        bild.linie(x - 2, y, x + 1, y, (170, 120, 60))


def extra(bild, f, leer):
    for i, ((x, y), t) in enumerate(STERNE):
        if f >= t:
            hell = (f + i * 5) // 9 % 4
            sternchen(bild, x, y, gross=hell != 0, farbe=(255, 230, 120) if hell else (200, 170, 60))


def kletterer():
    p = [P(0, -10, **R)]
    for x, t in STATIONEN:
        p += [P(t, x, **R), P(t + 8, x, y=8, **R), P(t + 26, x, y=8, haltung="jubelt", **R), P(t + 32, x, y=13, **R), P(t + 40, x, **R)]
    return p + [P(220, 40, haltung="jubelt", **L), P(240, 40, haltung="jubelt", **L)]


bilder = szene("kammer", [
    fig("wichtel", *[P(t, x + 5, y=14) for t, x, _ in LEITER], P(220, 48, y=14, haltung="jubelt", **L), P(240, 48, y=14, haltung="jubelt", **L)),
    fig("wichtel", *kletterer())],
    [eff("herz", 222, 30, 44, 4)],
    ende=240, hinten=hinten, extra=extra)
