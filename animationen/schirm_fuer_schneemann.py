"""Die Wintersonne scheint so warm, dass der kleine Schneemann zu tropfen beginnt und traurig schaut. Das Kind stellt ihm einen bunten Schirm in den Schnee, und im Schatten strahlt der Schneemann wieder."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "schirm_fuer_schneemann"
TITEL = "Ein Schirm für den Schneemann"
MODELL = "Opus 5.5"

SONNE, STRAHL, TROPFEN, STOCK = (255, 210, 40), (255, 240, 150), (120, 190, 255), (90, 90, 110)
SCHIRM = ((255, 0, 0), (255, 200, 0), (0, 200, 60), (0, 140, 255), (200, 60, 255))
SCHATTEN = (150, 165, 205)
MANN = [".hhh.", "..w..", ".waw.", ".wwn.", "wwwww", "wwkww", "wwwww"]
MANN_F = {"h": (40, 40, 60), "w": (255, 255, 255), "a": (0, 0, 0), "n": (255, 90, 0), "k": (0, 0, 0)}
TRAURIG = [".hhh.", "..w..", ".aaa.", ".wwn.", "wwwww", "wwkww", "wwwww"]   # Augen hängen
KIND, KF = gestalt("schneekind", "steht")
GEHT = [gestalt("schneekind", "geht", k)[0] for k in range(2)]
SX = 34                                             # Schneemann
KWEG = [(0, -8, 0), (90, -8, 0), (118, 24, 0), (240, 24, 0)]
STELLT, AUF = 122, 134


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.kreis(58, 2, 3, SONNE)


def extra(bild, f, leer):
    schatten = f >= AUF
    if not schatten:                                # Sonnenstrahlen wandern zum Schneemann
        for k in range(3):
            u = (f + k * 6) % 18
            bild.setze(54 - u, 4 + u // 3, STRAHL)
        if f > 20:                                  # es tropft
            for k in range(2):
                u = (f + k * 9) % 18
                if u < 12:
                    bild.setze(SX + 1 + 3 * k, 9 + u // 4, TROPFEN)
    else:
        bild.rechteck(SX - 4, 13, 13, 1, SCHATTEN)
    bild.figur(SX, 6, MANN if schatten and f >= AUF + 8 else TRAURIG if f > 30 else MANN, MANN_F)
    # der Schirm: erst unter dem Arm, dann aufgespannt im Schnee
    x = round(pfad(f, KWEG)[0])
    laeuft = pfad(f + 1, KWEG)[0] != pfad(f, KWEG)[0]
    if f < STELLT:
        bild.figur(x, 4 - (1 if laeuft and (f // 4) % 2 else 0), GEHT[(f // 4) % 2] if laeuft else KIND, KF)
        if f >= 90:
            bild.linie(x + 4, 5, x + 7, 10, STOCK)
            bild.rechteck(x + 3, 5, 2, 2, SCHIRM[0])
    else:
        bild.figur(24, 4, KIND, KF)
        mitte = SX + 2
        bild.linie(SX + 7, 4, SX + 7, 12, STOCK)    # der Stock steckt neben dem Schneemann im Schnee
        bild.linie(SX + 7, 3, mitte + 3, 3, STOCK)
        breit = 6 if f >= AUF else 1 + (f - STELLT) // 3
        for i in range(-breit, breit + 1):          # bunter Schirm über dem Schneemann
            y = 2 + (1 if abs(i) >= 4 else 0) + (1 if abs(i) >= 6 else 0)
            farbe = SCHIRM[(i + 6) // 3 % len(SCHIRM)]
            bild.setze(mitte + i, y, farbe)
            if abs(i) <= 4:
                bild.setze(mitte + i, y - 1, farbe)


bilder = szene("kammer", [],
    [eff("frage", 50, 20, SX + 2, 0), eff("ausruf", 104, 14, 22, 0), eff("herz", AUF + 14, 40, SX + 9, 1)],
    ende=240, hinten=hinten, extra=extra)
