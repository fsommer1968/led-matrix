"""An Silvester wird die Sektflasche im Schnee kaltgestellt – und dann vergessen. Der Winter zieht vorbei, Schnee fällt und taut, und im Frühling findet sie jemand zwischen den Blumen."""
from basis import WEISS
from szene import P, R, L, eff, fig, mischen, szene, zwischen

NAME = "sekt_schnee"
TITEL = "Der vergessene Sekt"
MODELL = "Opus 5.5"

STECKT, WINTER, TAU, FRUEHLING, FUND = 30, 70, 130, 170, 196
FLASCHE = (0, 90, 40)


def hinten(bild, f, leer):
    tag = zwischen(f, TAU, FRUEHLING, 0, 1)
    himmel = mischen((4, 6, 30), (100, 160, 230), tag)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, himmel)
    schnee = zwischen(f, WINTER, TAU - 20, 0, 4) if f < TAU else zwischen(f, TAU, FRUEHLING, 4, 0)
    gras = f >= TAU + 20
    for b in (bild, leer):
        b.rechteck(0, 13, 64, 3, (40, 130, 50) if gras else (215, 225, 250))
    h = round(schnee)
    if h:
        bild.rechteck(0, 13 - h, 64, h, (215, 225, 250))
        bild.rechteck(26, 12 - h, 10, 1, (215, 225, 250))
    if f >= FRUEHLING:                                  # Blumen
        for x, farbe in ((8, (255, 200, 0)), (16, (255, 80, 160)), (40, (255, 255, 255)), (50, (180, 80, 255)), (58, (255, 200, 0))):
            bild.setze(x, 12, (40, 130, 50))
            bild.setze(x, 11, farbe)
    if WINTER <= f < TAU:                               # Tage und Nächte ziehen vorbei
        x = (f * 3) % 80 - 8
        bild.kreis(x, 3, 1, (255, 230, 150) if (f // 27) % 2 else (230, 230, 255))


def extra(bild, f, leer):
    if f >= STECKT:
        h = round(zwischen(f, WINTER, TAU - 20, 0, 4)) if f < TAU else round(zwischen(f, TAU, FRUEHLING, 4, 0))
        sicht = max(0, 6 - h)
        if f < FUND:
            if sicht:
                bild.rechteck(31, 13 - sicht + 0, 2, sicht, FLASCHE)
                bild.setze(31, 13 - sicht, (255, 200, 0))
        else:
            bild.rechteck(40, 5, 2, 6, FLASCHE)
            bild.setze(40, 4, (255, 200, 0))
    if FUND + 14 <= f < FUND + 40:                      # der Korken knallt
        u = f - FUND - 14
        bild.setze(41, 3 - u // 2, (200, 160, 90))
        for k in range(4):
            bild.setze(40 + (k % 2), 4 - (u // 3 + k) % 4, WEISS)


bilder = szene("kammer", [
    fig("wanderer", P(0, -6, **R), P(STECKT - 4, 26, **R), P(STECKT + 6, 26, **L), P(STECKT + 30, -8, **L), P(FRUEHLING + 4, -8, **R), P(FUND - 6, 36, **R), P(FUND, 36, haltung="beugt", **R), P(FUND + 6, 36, haltung="jubelt"), P(244, 36, haltung="jubelt"))],
    [eff("frage", FUND - 4, 20, 36, 0), eff("stern", FUND + 14, 20, 41, 0), eff("herz", FUND + 26, 30, 30, 0)],
    ende=244, hinten=hinten, extra=extra)
