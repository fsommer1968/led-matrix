"""Am Südpol warten die Pinguine auf Mitternacht. Als es so weit ist, springen aus dem Eisloch silberne Fische wie Konfetti, und alle jubeln."""
from szene import P, R, L, eff, fig, szene

NAME = "pinguin_silvester"
TITEL = "Silvester am Südpol"
MODELL = "Opus 5.5"

MITTERNACHT = 90
LOCH = 32
FISCHE = [(MITTERNACHT + k * 9, (k * 11) % 23 - 11) for k in range(14)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(LOCH - 5, 13, 11, 1, (10, 30, 90))
        b.rechteck(LOCH - 4, 12, 9, 1, (10, 30, 90))


def extra(bild, f, leer):
    for t, weit in FISCHE:
        u = f - t
        if 0 <= u < 20:
            p = u / 20
            x, y = LOCH + weit * p, 12 - 40 * p * (1 - p)
            farbe = (200, 210, 230) if (t // 9) % 2 else (255, 150, 60)
            bild.rechteck(round(x), round(y), 2, 1, farbe)


J = dict(haltung="jubelt")
bilder = szene("eis", [
    fig("pinguin", P(0, 10, **R), P(MITTERNACHT, 10, **R), P(MITTERNACHT + 4, 10, **J), P(240, 10, **J)),
    fig("pinguin", P(0, 18, **R), P(MITTERNACHT, 18, **R), P(MITTERNACHT + 6, 18, **J), P(240, 18, **J)),
    fig("pinguin_blau", P(0, 46, **L), P(MITTERNACHT, 46, **L), P(MITTERNACHT + 5, 46, **J), P(240, 46, **J)),
    fig("pinguin", P(0, 54, **L), P(MITTERNACHT, 54, **L), P(MITTERNACHT + 3, 54, **J), P(240, 54, **J))],
    [eff("ausruf", MITTERNACHT - 10, 15, 32, 2), eff("konfetti", MITTERNACHT + 60, 40, 32, 0)],
    ende=240, hinten=hinten, extra=extra)
