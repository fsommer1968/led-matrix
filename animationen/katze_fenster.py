"""Die Katze sitzt am Fenster und beobachtet die Schneeflocken draußen. Immer wieder tatzt sie nach ihnen – doch die Scheibe ist im Weg."""
from szene import P, R, eff, fig, szene

NAME = "katze_fenster"
TITEL = "Die Katze am Fenster"
MODELL = "Opus 5.5"

X0, Y0, B, H = 22, 1, 22, 10
RAHMEN, HIMMEL, FLOCKE = (150, 100, 55), (20, 30, 70), (235, 240, 255)
TATZEN = (60, 105, 150, 190)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(X0 - 1, Y0 - 1, B + 2, H + 2, RAHMEN)
        b.rechteck(X0, Y0, B, H, HIMMEL)
        b.rechteck(X0 + B // 2, Y0, 1, H, RAHMEN)
        b.rechteck(X0, Y0 + H // 2, B, 1, RAHMEN)
        b.rechteck(X0 - 3, Y0 + H + 1, B + 6, 1, RAHMEN)    # Fensterbank
    for k in range(9):                                  # Flocken nur draußen
        x = X0 + (k * 7 + f // 5) % B
        y = Y0 + (f // 2 + k * 4) % H
        if bild.hole(x, y) == HIMMEL:
            bild.setze(x, y, FLOCKE)


def katze(t, x):
    return [P(t - 2, x, y=12, haltung="sitzt", **R), P(t, x, y=12, haltung="tatze", **R), P(t + 10, x, y=12, haltung="tatze", **R), P(t + 12, x, y=12, haltung="sitzt", **R)]


bahn = [P(0, -8, y=13, **R), P(30, 14, y=13, **R), P(40, 24, y=12, haltung="sitzt", bogen=3, **R)]
for t in TATZEN:
    bahn += katze(t, 24)
bilder = szene("stube", [fig("kater", *bahn, P(240, 24, y=12, haltung="sitzt", **R))],
               [eff("frage", 80, 20, 24, 1), eff("ausruf", 170, 15, 24, 1), eff("herz", 210, 30, 24, 1)],
               ende=240, hinten=hinten)
