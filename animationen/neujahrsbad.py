"""Um Mitternacht springen die Pinguine einer nach dem anderen ins eisige Wasser. Nur der letzte zögert an der Kante, bis ihn die Robbe mit der Nase anstupst."""
from szene import blume, eff, gestalt, szene
from _pfad import pfad

NAME = "neujahrsbad"
TITEL = "Das Neujahrsbad"
MODELL = "Opus 5.5"

HIMMEL, EIS, EIS_S, WASSER, WELLE, GISCHT = (4, 6, 30), (225, 240, 255), (150, 190, 230), (0, 40, 120), (60, 110, 190), (255, 255, 255)
KANTE = 37                                          # ab hier Wasser
PING, PF = gestalt("pinguin", "steht")
GEHT = [gestalt("pinguin", "geht", k)[0] for k in range(2)]
MUETZEN = ((255, 0, 0), (0, 190, 60), (255, 200, 0))
FARBEN = [dict(PF, m=m) for m in MUETZEN]
ROBBE, RF = gestalt("robbe", "steht")
RGEHT = [gestalt("robbe", "geht", k)[0] for k in range(2)]
# je Pinguin: Startplatz, Ankunft an der Kante, Sprung, Platz im Wasser
SPRUENGE = ((24, 0, 30, 40), (13, 50, 66, 48), (2, 86, 150, 56))
ROBBE_WEG = [(0, -18, 0), (104, -18, 0), (132, 10, 0), (140, 13, 0), (150, 10, 0), (240, 10, 0)]
FEUER = ((14, 10, 3, (255, 0, 160)), (60, 50, 3, (0, 200, 255)), (110, 30, 2, (255, 200, 0)),
         (170, 54, 3, (0, 230, 80)), (200, 12, 3, (190, 90, 255)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(0, 12, KANTE, 4, EIS_S)
        b.rechteck(0, 12, KANTE, 1, EIS)
        b.rechteck(KANTE, 12, 64 - KANTE, 4, WASSER)
    for x in range(KANTE + 3, 64, 7):
        bild.rechteck(x + (f // 14) % 2, 13 + (x // 7) % 2, 2, 1, WELLE)


def platsch(bild, f, t, x):
    u = f - t
    if 0 <= u < 14:
        for dx, h in ((-3, 3), (0, 5), (3, 3)):
            bild.setze(x + dx, 11 - max(0, h - abs(u - 5) * h // 6), GISCHT)


def extra(bild, f, leer):
    for t, x, y, c in FEUER:
        blume(bild, f, t, x, y, c, 3)
    for i, (start, los, sprung, ziel) in enumerate(SPRUENGE):
        farben = FARBEN[i]
        if f < los:
            bild.figur(start, 2, PING, farben)
        elif f < los + 14 and start != 24:          # watschelt zur Kante
            x = round(start + (28 - start) * (f - los) / 14)
            bild.figur(x, 2 - (f // 4) % 2, GEHT[(f // 4) % 2], farben)
        elif f < sprung:                            # steht an der Kante (der letzte zittert)
            zittert = i == 2 and (f // 3) % 2
            bild.figur(28 if start != 24 else 24 + min(4, f - los) if f >= los else 24, 2, PING, farben)
            if zittert:
                bild.setze(27, 6, (255, 255, 255))
        elif f < sprung + 14:                       # Sprung im Bogen
            p = (f - sprung) / 14
            x0 = 28
            x = x0 + (ziel - x0) * p
            y = 2 - 6 * 4 * p * (1 - p) + 8 * p * p
            bild.figur(round(x), round(y), PING, farben)
            bild.rechteck(KANTE, 12, 64 - KANTE, 4, WASSER)
        else:                                       # im Wasser: nur der Kopf
            h = min(5, (f - sprung - 14) // 3)
            if h:
                bild.figur(ziel, 12 - h, PING[:h], farben)
        platsch(bild, f, sprung + 14, ziel + 3)
    rx = round(pfad(f, ROBBE_WEG)[0])
    if pfad(f + 1, ROBBE_WEG)[0] != pfad(f, ROBBE_WEG)[0]:
        bild.figur(rx, 7, RGEHT[(f // 6) % 2], RF)
    else:
        bild.figur(rx, 5, ROBBE, RF)


bilder = szene("kammer", [],
    [eff("frage", 112, 22, 31, 0), eff("ausruf", 142, 10, 31, 0), eff("herz", 184, 40, 50, 1)],
    ende=240, hinten=hinten, extra=extra)
