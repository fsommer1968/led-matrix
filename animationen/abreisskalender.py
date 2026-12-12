"""Blatt für Blatt wird der Abreißkalender dünner: 29, 30, 31. Um Mitternacht reißt das Kind das letzte Blatt ab, es flattert davon – und darunter steht die 1."""
from szene import P, R, eff, fig, szene, zwischen

NAME = "abreisskalender"
TITEL = "Das letzte Blatt"
MODELL = "Opus 5.5"

RISSE = [(30, "29"), (60, "30"), (150, "31")]
X0, Y0 = 26, 1


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(X0 - 1, Y0, 20, 13, (230, 230, 235))
        b.rechteck(X0 - 1, Y0, 20, 3, (220, 30, 40))
        b.setze(X0 + 9, Y0 - 1, (120, 120, 130))


def extra(bild, f, leer):
    blatt = sum(1 for t, _ in RISSE if f >= t)
    zahl = RISSE[blatt][1] if blatt < len(RISSE) else "1"
    farbe = (30, 30, 40) if zahl != "1" else (220, 30, 40)
    bild.text(X0 + (3 if len(zahl) == 2 else 6), Y0 + 4, zahl, farbe)
    for t, alt in RISSE:                                # das abgerissene Blatt fliegt
        u = f - t
        if 0 <= u < 26:
            x = round(X0 + 4 + u * (0.8 if alt != "31" else 1.4))
            y = round(Y0 + 4 + u * 0.4 - (6 if alt == "31" else 2) * (u / 26) * (1 - u / 26) * 4)
            bild.rechteck(x, y, 7 - u // 6, 5 - u // 7, (230, 230, 235))


bilder = szene("kammer", [
    fig("kind_rot", P(0, -6, **R), P(24, 18, **R), P(RISSE[1][0] + 4, 18, **R), P(RISSE[2][0] - 40, 18, haltung="steht", bewegung="wackeln", **R), P(RISSE[2][0] - 2, 18, **R), P(RISSE[2][0] + 2, 18, haltung="jubelt", bewegung="huepfen"), P(244, 18, haltung="jubelt"))],
    [eff("frage", 100, 30, 18, 0), eff("konfetti", RISSE[2][0] + 4, 60, 36, 0), eff("stern", RISSE[2][0] + 8, 24, 47, 2), eff("herz", RISSE[2][0] + 40, 30, 18, 0)],
    ende=244, hinten=hinten, extra=extra)
