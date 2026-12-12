"""Am Abend gehen alle Lichterketten an, und der Hausakku versorgt sie die ganze Nacht; sein Balken sinkt Strich um Strich. Am Morgen geht die Sonne auf, die Solarzellen glänzen, und der Akku füllt sich wieder."""
from basis import BUNT, WEISS
from szene import eff, mischen, szene, zwischen

NAME = "hausakku_licht"
TITEL = "Der Hausakku in der Nacht"
MODELL = "Opus 5.5"

AN, MORGEN, VOLL = 20, 130, 220
NACHT, TAG = (4, 6, 30), (90, 140, 210)


def himmel(f):
    return mischen(NACHT, TAG, zwischen(f, MORGEN, MORGEN + 30, 0, 1))


def hinten(bild, f, leer):
    h = himmel(f)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, h)
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        b.rechteck(6, 7, 24, 6, (150, 110, 90))         # das Haus
        for k in range(5):
            b.rechteck(8 - k, 6 - k, 20 + 2 * k, 1, (40, 50, 110) if k % 2 else (60, 75, 140))
        b.rechteck(16, 9, 4, 4, (90, 50, 20))
        b.rechteck(40, 5, 10, 8, (230, 230, 235))       # der Akku
        b.rechteck(43, 4, 4, 1, (230, 230, 235))
        b.rechteck(41, 6, 8, 6, (20, 20, 30))
    if f >= MORGEN:                                     # die Sonne
        y = round(zwischen(f, MORGEN, MORGEN + 40, 12, 1))
        bild.kreis(58, y, 2, (255, 210, 60))


def stand(f):
    if f < AN:
        return 6
    if f < MORGEN + 20:
        return max(1, 6 - (f - AN) // 22)
    return min(6, 1 + (f - MORGEN - 20) // 14)


def extra(bild, f, leer):
    s = stand(f)
    for k in range(s):                                  # Ladebalken
        farbe = (255, 40, 40) if s <= 1 else (255, 200, 0) if s <= 3 else (0, 220, 80)
        bild.rechteck(42, 11 - k, 6, 1, farbe)
    if f >= MORGEN + 20 and f % 10 < 5 and s < 6:       # Laden
        bild.rechteck(44, 2, 2, 1, (255, 230, 0))
        bild.setze(45, 1, (255, 230, 0))
    licht = AN <= f < MORGEN + 34
    for i, x in enumerate(range(7, 30, 3)):             # Lichterkette am Dach
        bild.setze(x, 7, BUNT[(i + f // 6) % len(BUNT)] if licht else (70, 60, 60))
    if licht:
        bild.rechteck(9, 9, 3, 2, (255, 200, 90))
        bild.rechteck(24, 9, 3, 2, (255, 200, 90))
        for x in range(30, 40, 2):                      # Kabel mit Stromfluss
            bild.setze(x, 12, (255, 220, 0) if (x + f // 3) % 4 == 0 else (90, 90, 100))
    if f >= MORGEN + 20:
        for k in range(6):                              # Glanz auf dem Solardach
            bild.setze(9 + 3 * k + (f // 8) % 3, 3 + k % 2, WEISS if (f // 4 + k) % 3 == 0 else (90, 110, 170))


bilder = szene("kammer", [], [eff("stern", AN, 20, 18, 0), eff("herz", VOLL, 30, 45, 0)], ende=244, hinten=hinten, extra=extra)
