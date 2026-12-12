"""Um Mitternacht halten alle ihr Handy hoch und filmen das Feuerwerk. Nur der Hund schaut es sich wirklich an – und als die Akkus leer sind, sehen alle endlich hin."""
from basis import GELB, HELLBLAU, PINK, ROT, WEISS

FARBEN = [ROT, GELB, HELLBLAU, PINK]
from szene import P, R, blume, eff, fig, szene

NAME = "handy_feuerwerk"
TITEL = "Feuerwerk durchs Handy"
MODELL = "Opus 5.5"

LEER = 160
LEUTE = [14, 26, 50]


def extra(bild, f, leer):
    for k, t in enumerate(range(4, 210, 34)):           # das Feuerwerk
        blume(bild, f, t, 8 + (k * 19) % 50, 3 + k % 3, FARBEN[k % len(FARBEN)], r=3)
    for i, x in enumerate(LEUTE):                       # die Handys
        if f < LEER + i * 6:
            bild.rechteck(x + 1, 2, 3, 2, (40, 40, 50))
            bild.setze(x + 2, 2, FARBEN[(f // 6 + i) % len(FARBEN)])
            bild.setze(x + 3, 3, (120, 170, 255))
            bild.linie(x + 1, 4, x, 5, (214, 173, 143))
        elif f < LEER + i * 6 + 20:
            bild.rechteck(x + 1, 2, 3, 2, (40, 40, 50))
            if f % 6 < 3:
                bild.setze(x + 2, 2, (255, 0, 0))
    if f >= 30 and f % 10 < 5:                          # die Augen des Hundes leuchten
        bild.setze(40, 7, WEISS)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))


bilder = szene("kammer", [
    fig("laeufer", P(0, LEUTE[0], **R), P(LEER + 20, LEUTE[0], **R), P(LEER + 30, LEUTE[0], haltung="jubelt"), P(220, LEUTE[0], haltung="jubelt")),
    fig("laeuferin", P(0, LEUTE[1], **R), P(LEER + 26, LEUTE[1], **R), P(LEER + 34, LEUTE[1], haltung="jubelt"), P(220, LEUTE[1], haltung="jubelt")),
    fig("hund", P(0, 38, haltung="sitzt", **R), P(220, 38, haltung="sitzt", **R)),
    fig("kind_gelb", P(0, LEUTE[2], **R), P(LEER + 38, LEUTE[2], **R), P(LEER + 42, LEUTE[2], haltung="jubelt"), P(220, LEUTE[2], haltung="jubelt"))],
    [eff("herz", 60, 30, 38, 0), eff("frage", LEER + 6, 24, 12, 0), eff("herz", LEER + 50, 30, 30, 0)],
    ende=220, hinten=hinten, extra=extra)
