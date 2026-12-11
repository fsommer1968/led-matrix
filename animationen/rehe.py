"""Die Rehe scharren im Schnee nach Gras. Da knackt es – alle springen davon. Es war aber nur der kleine Hase."""
import baukasten as bk
from szene import L, P, R, eff, fig, szene

NAME = "rehe"
TITEL = "Die Rehe am Waldrand"
MODELL = "Opus 5.5"


def hinten(bild, f, leer):
    for b in (bild, leer):
        bk._tanne(b, 3, 10)
        bk._tanne(b, 11, 6)


def reh(x, t):
    return fig("reh", P(0, x, haltung="frisst", **R), P(50 + t, x, haltung="steht", **R), P(62 + t, x, haltung="frisst", **R), P(98, x, haltung="steht", **L), P(126 + t, x, haltung="springt", bogen=4, **R), P(134 + t, x + 18, haltung="springt", bogen=4, **R), P(142 + t, x + 36, haltung="springt", bogen=4, **R), P(150 + t, x + 60, **R))


bilder = szene("schneefeld", [
    reh(26, 8), reh(40, 4), reh(54, 0),
    fig("hase", P(148, 4, haltung="geht", **R), P(160, 14, haltung="satz", bogen=3, **R), P(170, 22, haltung="satz", bogen=3, **R), P(180, 30, haltung="maennchen", **R), P(206, 30, haltung="maennchen", **L), P(220, 30, haltung="frisst", **R), P(252, 30)),
    fig("reh", P(206, 72, **L), P(228, 56, haltung="steht", **L), P(252, 56))],
    [eff("ausruf", 100, 20, 30, 1), eff("ausruf", 100, 20, 44, 1), eff("ausruf", 100, 20, 58, 1), eff("funken", 94, 14, 10, 11), eff("frage", 184, 22, 32, 0), eff("herz", 230, 20, 44, 4)], ende=252, hinten=hinten)
