"""In der Werkstatt legen die Wichtel ihr Werkzeug nieder und streiken. Erst als ein Tablett mit heißem Kakao kommt, wird wieder fröhlich gehämmert."""
from szene import P, R, L, eff, fig, szene

NAME = "wichtel_streik"
TITEL = "Die Wichtel streiken"
MODELL = "Opus 5.5"

STREIK, KAKAO = 50, 140
WICHTEL = (20, 30, 40)
HOLZ, METALL = (150, 90, 40), (180, 180, 190)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(16, 11, 30, 1, HOLZ)                 # Werkbank
        b.rechteck(17, 12, 1, 2, HOLZ)
        b.rechteck(44, 12, 1, 2, HOLZ)
        b.rechteck(24, 9, 4, 2, (220, 40, 40))          # Spielzeug
        b.rechteck(35, 9, 3, 2, (40, 120, 220))
    if STREIK <= f < KAKAO + 10:                        # Streikschild
        bild.rechteck(48, 3, 9, 4, (240, 240, 230))
        bild.rechteck(49, 4, 7, 2, (220, 30, 30))
        bild.rechteck(52, 7, 1, 6, HOLZ)


def extra(bild, f, leer):
    arbeiten = f < STREIK or f >= KAKAO + 15
    for i, x in enumerate(WICHTEL):
        if arbeiten:
            auf = (f // 4 + i) % 2
            bild.rechteck(x + 3, 6 + auf * 2, 1, 2, HOLZ)
            bild.rechteck(x + 2, 6 + auf * 2, 3, 1, METALL)
            if not auf and f % 8 < 2:
                bild.setze(x + 4, 9, (255, 230, 120))
        else:
            bild.rechteck(x + 2, 12, 3, 1, METALL)      # Hammer liegt
    if f >= KAKAO:
        for i, x in enumerate(WICHTEL):                 # Tassen
            bild.rechteck(x - 2, 10, 2, 1, (120, 60, 30))


bilder = szene("kammer", [
    *[fig("wichtel", P(0, x + 2, **R), P(STREIK, x + 2, **R), P(STREIK + 2, x + 2, haltung="steht", **L), P(KAKAO + 12, x + 2, **L), P(KAKAO + 15, x + 2, haltung="jubelt", **R), P(KAKAO + 30, x + 2, **R), P(240, x + 2, **R)) for x in WICHTEL],
    fig("mama", P(KAKAO - 40, 72, **L), P(KAKAO - 5, 52, **L), P(KAKAO + 30, 52, **L), P(240, 72, **R))],
    [eff("ausruf", STREIK + 5, 20, 32, 0), eff("frage", STREIK + 40, 30, 52, 0), eff("rauch", KAKAO, 30, 20, 7), eff("herz", KAKAO + 20, 30, 32, 0)],
    ende=240, hinten=hinten, extra=extra)
