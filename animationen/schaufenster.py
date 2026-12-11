"""Das Kind drückt sich am Spielzeugladen die Nase platt, drinnen fährt die kleine Eisenbahn. Da kommt die Verkäuferin mit einem Päckchen heraus."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "schaufenster"
TITEL = "Am Schaufenster"
MODELL = "Opus 5.5"

TUER, GIBT = 128, 176


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(4, 0, 46, 14, (84, 42, 30))  # der Laden
        for x in range(4, 50, 6):               # Markise
            b.rechteck(x, 0, 3, 2, ROT)
            b.rechteck(x + 3, 0, 3, 2, WEISS)
        b.rechteck(9, 4, 25, 8, (255, 190, 80))  # Schaufenster
        b.rechteck(10, 5, 23, 6, (16, 14, 50))
        b.rechteck(10, 10, 23, 1, (200, 120, 50))
        b.rechteck(39, 5, 7, 9, (150, 80, 35))  # Tür
    zug = round(f * 0.35) % 48 - 14 if f < 139 else 99             # die kleine Eisenbahn
    for dy, zeile in enumerate(("...........k.k", "gggg.bbbb.kkkr", "gggg.bbbb.rrrr", ".oo...oo...o.o")):
        for dx, c in enumerate(zeile):
            x = 10 + zug + dx
            if c != "." and 10 <= x < 33:
                bild.setze(x, 6 + dy, {"g": (0, 200, 90), "b": (0, 140, 255), "r": (255, 40, 40), "k": (255, 200, 0), "o": (200, 200, 215)}[c])
    if TUER <= f < TUER + 26 or GIBT + 34 <= f < GIBT + 52:
        bild.rechteck(40, 6, 5, 8, (255, 200, 90))


def extra(bild, f, leer):
    if TUER + 8 <= f < GIBT:                    # das Päckchen in der Hand
        x = round(zwischen(f, TUER + 8, TUER + 34, 42, 33))
        bild.rechteck(x - 5, 9, 4, 4, (0, 120, 240))
        bild.rechteck(x - 4, 9, 1, 4, GELB)
    elif f >= GIBT:
        hopp = f // 5 % 2 if f >= GIBT + 8 else 0
        bild.rechteck(24, 9 - hopp * 2, 4, 4, (0, 120, 240))
        bild.rechteck(25, 9 - hopp * 2, 1, 4, GELB)
    if 60 <= f < TUER and f // 14 % 2:          # der Atem beschlägt die Scheibe
        bild.rechteck(24, 7, 3, 2, (235, 220, 190))


bilder = szene("schneefeld", [
    fig("kind_gelb", P(4, 70, **L), P(46, 22, **L), P(TUER + 10, 22, **L), P(TUER + 20, 22, **R), P(GIBT + 8, 22, bewegung="huepfen", **R), P(250, 22, **R)),
    fig("mama", P(TUER + 8, 42, **L), P(TUER + 34, 34, **L), P(GIBT + 20, 34, **R), P(GIBT + 44, 42, **R))],
    [eff("herz", 70, 24, 26, 1), eff("herz", 100, 24, 28, 1), eff("frage", TUER + 22, 18, 22, 0), eff("ausruf", GIBT - 14, 14, 22, 0), eff("herz", GIBT + 10, 28, 30, 1), eff("herz", GIBT + 30, 26, 20, 1)], ende=250, hinten=hinten, extra=extra)
