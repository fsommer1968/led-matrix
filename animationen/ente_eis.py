"""Eine Ente setzt zur Landung auf dem Teich an – doch der ist zugefroren. Sie schlittert quer übers Eis, dreht sich und landet mit einem Plumps im Schilf."""
from szene import eff, szene, zwischen

NAME = "ente_eis"
TITEL = "Landung auf dem Eis"
MODELL = "Opus 5.5"

LAND, HALT = 60, 120
ENTE = ["....gg.", "....ggo", "bbbbbb.", ".bbbbb.", "..o.o.."]
FE = {"g": (0, 130, 70), "o": (255, 140, 0), "b": (150, 120, 85), "w": (200, 190, 170)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, (4, 6, 30))
        for sx, sy in ((6, 2), (19, 6), (33, 1), (44, 4), (58, 2)):
            b.setze(sx, sy, (150, 150, 190))
        b.rechteck(0, 11, 64, 1, (200, 230, 255))
        b.rechteck(0, 12, 64, 4, (110, 160, 220))
        for x in range(54, 64, 2):                      # Schilf
            b.linie(x, 6 + (x % 3), x, 11, (150, 130, 60))
            b.setze(x, 5 + (x % 3), (110, 70, 30))


def extra(bild, f, leer):
    if f < LAND:                                        # Anflug
        x, y = round(zwischen(f, 0, LAND, -8, 8)), round(zwischen(f, 0, LAND, 0, 6))
        bild.figur(x, y, ENTE, FE)
        if (f // 3) % 2:
            bild.rechteck(x + 2, y + 1, 3, 1, FE["w"])
        else:
            bild.rechteck(x + 2, y + 4, 3, 1, FE["w"])
        return
    if f < HALT:                                        # schlittern und drehen
        p = zwischen(f, LAND, HALT, 0, 1)
        x = round(8 + 44 * (1 - (1 - p) ** 2))
        dreh = (f // 6) % 2 if f < HALT - 10 else 0
        bild.figur(x, 6, ENTE, FE, spiegeln=bool(dreh))
        if (f // 2) % 2:
            bild.setze(x - 1, 11, (240, 250, 255))
        return
    bild.figur(52, 6 + (1 if f < HALT + 6 else 0), ENTE, FE)    # im Schilf
    if f > HALT + 80:
        bild.figur(52, 6, ENTE, FE)


bilder = szene("kammer", [], [eff("ausruf", LAND, 14, 10, 0), eff("stern", HALT, 30, 55, 2), eff("frage", HALT + 34, 30, 55, 0), eff("herz", HALT + 80, 30, 55, 0)],
               ende=240, hinten=hinten, extra=extra)
