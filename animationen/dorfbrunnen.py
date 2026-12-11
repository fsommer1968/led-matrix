"""Der Hund leckt am gefrorenen Brunnen, und die Zunge klebt fest. Erst Opas Kanne mit warmem Wasser macht ihn wieder frei."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "dorfbrunnen"
TITEL = "Der gefrorene Brunnen"
MODELL = "Opus 5.5"

KLEBT, GIESST, FREI = 70, 176, 206
STEIN, EIS = (120, 122, 140), (130, 205, 255)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(4, 10, 16, 4, STEIN)         # Becken
        b.rechteck(3, 9, 18, 1, (165, 168, 190))
        b.rechteck(9, 1, 5, 8, STEIN)           # Säule
        b.rechteck(8, 0, 7, 1, WEISS)
        b.rechteck(14, 5, 4, 1, (200, 150, 60))  # Rohr
        b.rechteck(5, 8, 14, 1, EIS)
    if f < GIESST + 14:
        bild.rechteck(17, 6, 1, 3, EIS)         # Eiszapfen
        bild.rechteck(18, 5, 1, 3, WEISS)


def hund_x(f):
    if f < KLEBT:
        return round(zwischen(f, 10, 56, 72, 29))
    if f < FREI:
        zug = (f - KLEBT) % 36
        return 29 + (round(min(zug, 12) * 0.75) if zug < 18 else round(max(0, 9 - (zug - 18) * 1.5)))
    return round(29 + 9 * min(1, (f - FREI) / 8)) if f < FREI + 30 else round(zwischen(f, FREI + 30, FREI + 40, 38, 36))


def extra(bild, f, leer):
    x = hund_x(f)
    if x < 70:
        z, farben = gestalt("hund")
        hopp = 0
        if FREI <= f < FREI + 10:
            hopp = 2
        elif f >= FREI + 24:
            hopp = f // 5 % 2
        bild.figur(x - 6, 14 - len(z) - hopp, z, farben, spiegeln=True)
        if 58 <= f < FREI:                      # die Zunge klebt am Eiszapfen
            bild.linie(18, 7, x - 6, 10, (255, 70, 130))
            bild.setze(x - 7, 10, (255, 70, 130))
    if GIESST <= f < FREI + 6:                  # warmes Wasser
        bild.rechteck(22, 0, 5, 3, (230, 60, 30))
        bild.linie(20, 2, 22, 1, (230, 60, 30))
        bild.linie(26, 3, 28, 6, (175, 0, 35))
        for k in range(3):
            bild.setze(19, 3 + (f + k * 2) % 5, (80, 170, 255))
        for k in range(3):
            bild.setze(16 + k * 3, 4 - (f // 3 + k) % 4, (150, 150, 165))


bilder = szene("schneefeld", [
    fig("opa", P(140, 72, **L), P(GIESST - 8, 29, y=13, **L), P(FREI + 10, 29, **L), P(FREI + 30, 52, **R), P(FREI + 34, 52, **L), P(252, 52))],
    [eff("ausruf", KLEBT + 4, 18, 32, 1), eff("frage", 100, 18, 36, 1), eff("ausruf", 126, 18, 34, 1), eff("ausruf", FREI, 16, 36, 1), eff("herz", FREI + 24, 22, 44, 1)], ende=252, hinten=hinten, extra=extra)
