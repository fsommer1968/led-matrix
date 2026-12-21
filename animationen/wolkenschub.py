"""Im Dorf liegt noch kein Schnee, da schiebt der kleine Engel eine dicke Wolke über die Häuser, und unter ihr wird Dach für Dach weiß. Die Wolke schneit sich dabei immer kleiner, und den letzten Rest setzt er sich zum Schluss als Mütze auf."""
from szene import gestalt, szene
from _pfad import pfad

NAME = "wolkenschub"
TITEL = "Der Engel schiebt die Wolke"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE2 = (4, 6, 30), (0, 80, 25), (0, 55, 18)
KANTE, SCHNEE, FLOCKE = (240, 245, 255), (200, 215, 240), (190, 205, 245)
DACH, WAND, FENSTER, DUNKEL = (170, 20, 10), (95, 60, 45), (255, 190, 40), (40, 24, 20)
WOLKE, SCHATTEN, TANNE = (215, 222, 245), (130, 140, 185), (0, 120, 50)
FLIEGT = [gestalt("engel", "geht", k)[0] for k in range(2)]
SINGT = [gestalt("engel", "singt", k)[0] for k in range(2)]
EF = gestalt("engel")[1]
HAEUSER, TANNEN = (3, 23, 44), (18, 39)
# linke Kante der Wolke; sie wird unterwegs kleiner
WEG = [(8, -21, 0), (176, 58, 0), (240, 58, 0)]
MUETZE, AUF = 180, 200


def breite(f):
    return max(5, 21 - f * 16 // 176)


def wolke(bild, x, f):
    b = breite(f)
    h = 2 if b < 8 else 3 if b < 13 else 4
    bild.rechteck(x, h - 1, b, 2, WOLKE)
    bild.rechteck(x + 1, h + 1, b - 2, 1, SCHATTEN)
    bild.rechteck(x + 1 + b // 6, h - 2, b // 2, 1, WOLKE)
    if h > 2:
        bild.rechteck(x + b // 2, h - 3 + (h > 3) * 0, b // 3, 2, WOLKE)
    if h > 3:
        bild.rechteck(x + 1 + b // 6, h - 3, b // 3, 1, WOLKE)


def hinten(bild, f, leer):
    # bis hierhin (Spalte) hat es schon geschneit
    bis = pfad(f, WEG)[0] + breite(f) - 4 + max(0, f - 164) if f < MUETZE else 64
    for b, grenze in ((bild, bis), (leer, -99)):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, WIESE)
        b.rechteck(0, 14, 64, 2, WIESE2)
        for sx, sy in ((3, 3), (24, 1), (39, 4), (61, 2)):
            b.setze(sx, sy, (150, 150, 190))
        for x in TANNEN:
            for k in range(5):
                b.rechteck(x - k // 2, 8 + k, 2 * (k // 2) + 1, 1, TANNE)
        for x in HAEUSER:
            b.rechteck(x + 1, 10, 9, 3, WAND)
            b.rechteck(x, 9, 11, 1, DACH)
            b.rechteck(x + 1, 8, 9, 1, DACH)
            b.rechteck(x + 2, 7, 7, 1, DACH)
            an = grenze > x + 12
            b.rechteck(x + 2, 10, 2, 2, FENSTER if an else DUNKEL)
            b.rechteck(x + 7, 10, 2, 2, FENSTER if an else DUNKEL)
            for k, (dx, dy, n) in enumerate(((2, 7, 7), (1, 8, 9))):
                n = max(0, min(n, round(grenze) - x - dx))
                b.rechteck(x + dx, dy, n, 1, KANTE)
        n = max(0, min(64, round(grenze)))
        b.rechteck(0, 13, n, 1, KANTE)
        b.rechteck(0, 14, n, 2, SCHNEE)
        for x in TANNEN:
            if grenze > x + 2:
                b.setze(x, 8, KANTE)
                b.setze(x - 1, 10, KANTE)
                b.setze(x + 2, 12, KANTE)


def extra(bild, f, leer):
    x = round(pfad(f, WEG)[0])
    if f < 178:                                     # es schneit nur unter der Wolke
        b = breite(f)
        for k in range(max(3, b // 3)):
            weg = (f // 2 + k * 5) % 8
            bild.setze(x + 1 + (k * 7 + (f // 2 + k * 5) // 8 * 3) % max(1, b - 2), 5 + weg, FLOCKE)
    if f < MUETZE:
        wolke(bild, x, f)
        bild.figur(x - 6, 0 + (f // 10) % 2, FLIEGT[(f // 5) % 2], EF)
        for k in range(2):                          # die Ärmchen schieben
            bild.setze(x - 2 + k, 3, EF["h"])
        return
    p = min(1, (f - MUETZE) / (AUF - MUETZE))       # er landet und setzt sich den Rest auf den Kopf
    ex, ey = round(x - 6 + 4 * p), round(6 * p) + (1 if p == 1 else 0)
    if f >= AUF:
        ey = 7 - (f // 6) % 2
    bild.figur(ex, ey, SINGT[(f // 6) % 2], EF)
    mx, my = round(x + (ex + 1 - x) * p), max(1, ey - 2)
    bild.rechteck(mx, my, 5, 2, WOLKE)
    bild.rechteck(mx + 1, my - 1, 3, 1, WOLKE)
    if f >= AUF + 8 and (f // 8) % 3:
        bild.figur(58, 0, ["x.x", "xxx", ".x."], {"x": (255, 0, 60)})


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
