"""Der Eisbär tapst neugierig auf eine kleine Eisscholle – die kippt, und platsch liegt er im Wasser. Prustend klettert er zurück und schüttelt sich, das Eisbärkind lacht."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene

NAME = "scholle_kippt"
TITEL = "Die kippelige Scholle"
MODELL = "Opus 5.5"

KIPP, RAUS = 80, 140


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, (110, 160, 220))
        b.rechteck(0, 12, 24, 4, (225, 235, 250))        # großes Eis links
        b.rechteck(0, 12, 24, 1, WEISS)


def extra(bild, f, leer):
    for y in range(13, 16):
        for x in range(24, 64):
            bild.setze(x, y, (20, 70, 160) if (x + y + f // 6) % 5 else (60, 120, 210))
    if KIPP <= f < KIPP + 30:                           # kippende Scholle
        k = min(4, (f - KIPP) // 3)
        bild.linie(36, 12 + k, 48, 12 - k, WEISS)
        bild.linie(36, 13 + k, 48, 13 - k, (200, 220, 240))
    else:
        bild.rechteck(36, 12, 13, 2, WEISS)


bilder = szene("kammer", [
    fig("eisbaer_gross", P(0, -10, y=11, **R), P(KIPP - 30, 14, y=11, **R), P(KIPP - 20, 14, y=11, haltung="schnuppert", **R), P(KIPP - 4, 42, y=11, **R),
        P(KIPP, 42, y=11, **R), P(KIPP + 8, 46, y=18, **R), P(KIPP + 24, 44, y=18, **L), P(RAUS - 20, 26, y=16, **L), P(RAUS, 16, y=11, **L),
        P(RAUS + 4, 16, y=11, bewegung="wackeln", **L), P(RAUS + 30, 16, y=11, haltung="liegt", **L), P(240, 16, y=11, haltung="liegt", **L)),
    fig("baerchen", P(0, -20, y=11, **R), P(KIPP - 20, 4, y=11, **R), P(KIPP + 10, 4, y=11, bewegung="huepfen", **R), P(RAUS, 4, y=11, **R), P(RAUS + 40, 6, y=11, **R), P(240, 6, y=11, haltung="sitzt", **R))],
    [eff("ausruf", KIPP + 2, 14, 42, 0), eff("funken", KIPP + 8, 20, 46, 11), eff("rauch", RAUS + 4, 20, 12, 4),
     eff("funken", RAUS + 6, 16, 16, 6), eff("herz", RAUS + 50, 30, 10, 1)],
    ende=240, hinten=hinten, extra=extra)
