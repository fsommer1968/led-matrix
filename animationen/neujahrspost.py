"""Am Neujahrsmorgen klopft eine Taube mit einer Karte im Schnabel ans Fenster. Das Kind öffnet, nimmt die Karte – und darauf leuchten ein Herz und ein Glücksklee."""
from szene import P, R, L, eff, fig, szene

NAME = "neujahrspost"
TITEL = "Post zum Neujahr"
MODELL = "Opus 5.5"

X0, Y0, B, H = 6, 1, 14, 9
KLOPFT, AUF, KARTE = 60, 110, 140
RAHMEN, HIMMEL = (150, 100, 55), (160, 200, 240)
TAUBE = (["..ww.", ".wwwy", "wwww.", ".gg.."], {"w": (220, 220, 230), "y": (255, 170, 0), "g": (150, 150, 160)})


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(X0 - 1, Y0 - 1, B + 2, H + 2, RAHMEN)
        b.rechteck(X0, Y0, B, H, HIMMEL)
        b.rechteck(X0 - 2, Y0 + H + 1, B + 4, 1, RAHMEN)
    if f < AUF:
        bild.rechteck(X0 + B // 2, Y0, 1, H, RAHMEN)


def extra(bild, f, leer):
    zeilen, farben = TAUBE
    if f < KLOPFT:
        x, y = -5 + f * 0.3, 2 + (f // 6) % 2
    elif f < AUF:
        x, y = 13 + ((f // 4) % 2 if f < AUF - 10 else 0), 6
    else:
        x, y = 13 - (f - AUF) * 0.5, 6 - (f - AUF) // 8
    bild.figur(round(x), round(y), zeilen, farben, False)
    if f < AUF + 8:                                     # Karte im Schnabel
        bild.rechteck(round(x) + 5, round(y) + 1, 2, 2, (255, 255, 255))
    if f >= KARTE:                                      # große Karte
        bild.rechteck(27, 1, 13, 9, (255, 250, 235))
        bild.rechteck(27, 1, 13, 1, (220, 40, 50))
        for dx, dy in ((0, 0), (2, 0), (-1, 1), (0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (1, 2), (2, 2), (1, 3)):
            bild.setze(29 + dx, 4 + dy, (220, 30, 40))
        for dx, dy in ((1, 0), (0, 1), (2, 1), (1, 2), (1, 3), (1, 4)):
            bild.setze(35 + dx, 3 + dy, (40, 160, 60))


bilder = szene("stube", [
    fig("kind_pink", P(KLOPFT - 10, 70, **L), P(AUF - 15, 23, **L), P(KARTE, 23, **L), P(KARTE + 5, 23, haltung="jubelt", **L), P(240, 23, haltung="jubelt", **L))],
    [eff("note", KLOPFT + 5, 30, 16, 1), eff("ausruf", KLOPFT + 20, 15, 50, 1), eff("herz", KARTE + 30, 50, 46, 1)],
    ende=240, hinten=hinten, extra=extra)
