"""Der Skikurs fährt brav hinter der Lehrerin her wie kleine Enten. Das letzte Kind fällt hin – und überholt dann alle auf dem Po."""
from basis import WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "skikurs"
TITEL = "Der Skikurs"
MODELL = "Opus 5.5"


def hang(x):
    return 8 + 5 * min(63, max(0, x)) / 63


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in range(64):
            y = round(hang(x)) + 1
            b.rechteck(x, y, 1, 16 - y, (60, 75, 135))
            b.setze(x, y, (215, 225, 255))
    if f >= 206:                                # der Schneehaufen, in dem es landet
        b = bild
        b.kreis(58, 14, 4, WEISS)


def fahrt(name, t0, t1, a=-6, b=70, haltung=None):
    n = 8
    punkte = []
    for k in range(n + 1):
        x = a + (b - a) * k / n
        tief = haltung or ("tief" if k % 2 else "steht")
        punkte.append(P(t0 + (t1 - t0) * k // n, x, y=hang(x), haltung=tief, **R))
    return fig(name, *punkte)


def extra(bild, f, leer):
    sitzt, farben = gestalt("kind_rot", "jubelt")
    if 96 <= f < 118:                           # hingefallen
        z, fa = gestalt("kind_rot", liegend=True)
        bild.figur(18, round(hang(22)) - len(z) + 1 - (2 if f < 100 else 0), z, fa)
    elif 118 <= f < 136:
        bild.figur(18, round(hang(22)) - 5, sitzt[:6], farben)
    elif 136 <= f < 206:                        # auf dem Po hinterher – und vorbei
        x = zwischen(f, 136, 206, 22, 58)
        bild.figur(round(x) - 4, round(hang(x)) - 5, sitzt[:6], farben)
        for k in range(4):
            bild.setze(x - 5 - k * 2, hang(x) - (f + k) % 3, WEISS)
    elif f >= 206:
        u = f - 206
        if u < 18:
            for k in range(9):
                bild.setze(58 + (k - 4) * u / 4, 11 - (4 + k % 3 * 2) * 4 * (u / 18) * (1 - u / 18), WEISS)
        if f >= 220:
            hoch = min(6, (f - 220) // 2 + 1)
            bild.figur(55, 12 - hoch, sitzt[:hoch], farben)


bilder = szene("schneefeld", [
    fahrt("skifahrerin", 6, 110), fahrt("skifahrer", 20, 124), fahrt("skifahrer", 34, 138), fahrt("skifahrer", 48, 152),
    fig("kind_rot", P(62, -6, y=hang(0), **R), P(96, 22, y=hang(22), **R)),
    fahrt("skifahrerin", 150, 250), fahrt("skifahrer", 160, 260), fahrt("skifahrer", 170, 270)],
    [eff("ausruf", 98, 18, 22, 0), eff("herz", 228, 24, 50, 5)], hinten=hinten, extra=extra)
