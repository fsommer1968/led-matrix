"""Am Schokoladenbrunnen werden Erdbeeren eingetaucht. Die Maus schaut von oben zu, rutscht ab und kommt als Schokoladenmaus wieder heraus."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "schokobrunnen"
TITEL = "Der Schokoladenbrunnen"
MODELL = "Opus 5.5"

SCHOKO, HELL = (120, 50, 14), (205, 105, 40)
RUTSCH, RAUS = 118, 150


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(31, 1, 3, 2, (205, 210, 228))
        for y, halb in ((5, 5), (9, 10)):       # die Schalen
            b.rechteck(32 - halb, y, 2 * halb + 1, 1, (205, 210, 228))
        b.rechteck(17, 12, 31, 2, (205, 210, 228))
    for oben, unten, halb in ((2, 5, 3), (6, 9, 6), (10, 12, 11)):  # Schokolade fließt herab
        bild.rechteck(32 - halb, oben, 2 * halb + 1, unten - oben, SCHOKO)
        for n, dx in enumerate(range(-halb + 1, halb, 3)):
            y = oben + (f // 4 + n) % (unten - oben)
            bild.rechteck(32 + dx, y, 1, 1, HELL)


def beere(bild, x, y, braun):
    bild.rechteck(x, y, 3, 2, SCHOKO if braun else ROT)
    bild.setze(x + 1, y + 2, SCHOKO if braun else ROT)
    bild.rechteck(x, y - 1, 3, 1, (0, 170, 60))


def extra(bild, f, leer):
    for t, hand, rand, s in ((34, 14, 20, 1), (62, 50, 44, -1), (90, 14, 20, 1)):
        u = f - t
        if 0 <= u < 26:                         # eine Erdbeere wird eingetaucht
            x = hand + (rand - hand) * (1 - abs(u - 12) / 12 if u < 24 else 0)
            bild.linie(hand, 8, round(x), 8, (214, 173, 143))
            beere(bild, round(x) - 1, 8, u >= 12)
    z, farben = gestalt("maeuschen")
    braun = {k: tuple(int(v * 0.3 + w * 0.7) for v, w in zip(c, (190, 95, 30))) for k, c in farben.items()}
    if 50 <= f < RUTSCH:                        # die Maus lugt oben heraus
        hoch = round(zwischen(f, 50, 66, 0, 4))
        wack = 1 if f > 100 and f // 3 % 2 else 0
        bild.figur(30 - 2 + wack, 4 - hoch, z[:max(1, hoch)], farben)
    elif RUTSCH <= f < RUTSCH + 18:
        p = (f - RUTSCH) / 18
        bild.figur(round(29 + 9 * p), round(0 + 9 * p * p), z[:max(1, round(6 - 4 * p))], farben if p < 0.4 else braun)
    if RUTSCH + 16 <= f < RUTSCH + 30:
        u = f - RUTSCH - 16
        for k in range(7):
            bild.setze(41 + (k - 3) * (1 + u / 4), 10 - (3 + k % 3 * 2) * 4 * (u / 14) * (1 - u / 14), HELL if k % 2 else SCHOKO)
    if f >= RAUS:                               # und kommt als Schokoladenmaus heraus
        x = round(zwischen(f, RAUS, RAUS + 20, 44, 54))
        y = 14 - len(z) - (f // 6 % 2 if f > RAUS + 40 else 0)
        bild.figur(x, y, z, braun)


bilder = szene("kammer", [
    fig("kind_rot", P(4, -6, **R), P(28, 11, **R), P(172, 11, **R), P(190, 11, haltung="jubelt", bewegung="huepfen", **R), P(246, 11)),
    fig("kind_pink", P(4, 70, **L), P(28, 53, **L), P(RUTSCH, 53, **L), P(RAUS - 10, 60, **L), P(RAUS + 6, 72, **R))],
    [eff("ausruf", 104, 14, 40, 0), eff("ausruf", RUTSCH + 18, 16, 9, 1), eff("frage", RAUS + 10, 20, 9, 1), eff("herz", RAUS + 44, 26, 50, 1)], ende=246, hinten=hinten, extra=extra)
