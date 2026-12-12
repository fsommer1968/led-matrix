"""Um Mitternacht soll die Lichterkette per App angehen. Sie blinkt in allen falschen Farben, bis das Update durch ist."""
from basis import BUNT, GELB, WEISS, klein_text
from szene import blume, szene, zwischen

NAME = "smarthome_licht"
TITEL = "Das smarte Licht zu Silvester"
MODELL = "Opus 5.5"

NULL, UPDATE, RICHTIG = 100, 156, 204
KETTE = [(x, 6) for x in range(24, 60, 4)] + [(x, 2) for x in (38, 44)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        b.rechteck(24, 7, 36, 6, (62, 64, 92))           # das Haus
        for k in range(5):
            b.rechteck(40 - 4 * k, 2 + k, 4 + 8 * k, 1, (120, 38, 40))
        b.rechteck(2, 1, 13, 14, (40, 40, 50))          # das Handy
        b.rechteck(3, 2, 11, 11, (0, 0, 0))
        b.setze(8, 14, (120, 120, 130))


def extra(bild, f, leer):
    if f < NULL:                                        # Countdown in der App
        zahl = max(0, 10 - (f - 10) // 9) if f >= 10 else 10
        klein_text(bild, 4 if zahl == 10 else 7, 5, str(zahl), WEISS)
    elif f < UPDATE:
        bild.rechteck(3, 2, 11, 11, (255, 0, 0) if f // 3 % 2 else (0, 0, 0))
        bild.rechteck(7, 4, 3, 5, WEISS)
        bild.rechteck(7, 10, 3, 1, WEISS)
    elif f < RICHTIG:                                   # das Update läuft
        bild.rechteck(4, 7, round(zwischen(f, UPDATE, RICHTIG - 6, 0, 9)), 2, (60, 200, 255))
        bild.rechteck(4, 6, 9, 1, (60, 60, 70))
        bild.rechteck(4, 9, 9, 1, (60, 60, 70))
    else:
        bild.rechteck(5, 6, 7, 4, (0, 170, 60))
        bild.setze(7, 8, WEISS)
        bild.setze(8, 9, WEISS)
        bild.setze(9, 8, WEISS)
        bild.setze(10, 7, WEISS)
    for i, (x, y) in enumerate(KETTE):
        if f < NULL:
            farbe = (58, 58, 70)
        elif f < RICHTIG:
            farbe = BUNT[(i * 5 + f // 2) % len(BUNT)] if (i + f // 2) % 3 else (0, 0, 0)
        else:
            farbe = (255, 200, 90) if (i + f // 10) % 4 else GELB
        bild.rechteck(x, y, 2, 1, farbe)
    if NULL <= f < RICHTIG:                             # die Fenster blinken mit
        for x in (30, 50):
            bild.rechteck(x, 9, 4, 3, BUNT[(x + f // 3) % len(BUNT)])
    elif f >= RICHTIG:
        for x in (30, 50):
            bild.rechteck(x, 9, 4, 3, (255, 200, 90))
    for t, x, y, farbe in ((RICHTIG + 6, 30, 3, (255, 60, 60)), (RICHTIG + 16, 54, 2, GELB), (RICHTIG + 26, 22, 4, (60, 200, 255)), (RICHTIG + 34, 44, 3, (180, 80, 255))):
        blume(bild, f, t, x, y, farbe, r=4)


bilder = szene("kammer", [], [], ende=246, hinten=hinten, extra=extra)
