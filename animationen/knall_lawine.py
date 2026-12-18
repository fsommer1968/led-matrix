"""Beim großen Knall um Mitternacht rutscht der ganze Schnee vom Dach und begräbt den Schneemann unter einem dicken Haufen. Die Kinder graben ihn eilig aus, doch heraus kommt ein doppelt so dicker Schneemann."""
import math

from szene import blume, eff, gestalt, szene

NAME = "knall_lawine"
TITEL = "Die Dachlawine"
MODELL = "Opus 5.5"

WAND, DACH, FENSTER = (40, 46, 80), (120, 25, 20), (255, 190, 0)
SCHNEE, HAUFEN, KANTE = (245, 248, 255), (205, 218, 245), (240, 245, 255)
SF = {"k": (70, 70, 85), "w": (245, 248, 255), "b": (20, 20, 40), "o": (255, 120, 0), "r": (255, 0, 30)}
SCHLANK = ["...kkk...", "..kkkkk..", "...www...", "..wbwbw..", "...wwwoo.", "..rrrrr..", ".wwwwwww.", "wwwwbwwww",
           "wwwwwwwww", ".wwwwwww."]
DICK = [".....kkk......", "....kkkkk.....", "...wwwwwww....", "...wbwwwbw....", "...wwwwwwwoo..", "...rrrrrrr....",
        ".wwwwwwwwwwww.", "wwwwwwbwwwwwww", "wwwwwwwwwwwwww", "wwwwwwbwwwwwww", ".wwwwwwwwwwww."]
SX, DX = 21, 19                                     # linke Kante des schlanken und des dicken Schneemanns
TRAUFE = 18                                         # rechte Dachkante
KNALL, RUTSCH, LIEGT, GRABEN, FERTIG, STAUNT = 80, 88, 106, 124, 184, 196
KINDER = [("kind_rot", 44, 36), ("kind_gelb", 52, 43)]  # (Figur, Platz beim Zuschauen, Platz beim Graben)
BUNT = [(255, 0, 160), (0, 200, 255), (120, 255, 80), (255, 140, 0)]


def dach(x):
    """Zeile der Dachfläche über Spalte x (Stufen von zwei Spalten sparen Speicher)."""
    return 1 + abs(math.floor(x) - 8) // 2 * 1.2


def haufen(x, f):
    """Höhe des Schneehaufens über Spalte x im Bild f."""
    if f < RUTSCH + 6 or not 16 <= x <= 35:
        return 0
    x -= x % 2
    voll = 11.5 - ((x - 25) / 10) ** 2 * 11
    wachsen = min(1, (f - RUTSCH - 6) / (LIEGT - RUTSCH - 6))
    schrumpfen = 1 - min(1, max(0, (f - GRABEN) / (FERTIG - GRABEN)))
    return max(0, round(voll * wachsen * schrumpfen))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 3, (200, 215, 240))
        b.rechteck(0, 13, 64, 1, KANTE)
        for x in range(-1, TRAUFE + 1):
            b.rechteck(x, round(dach(x)), 1, 9 - round(dach(x)), DACH)
        b.rechteck(1, 8, 16, 5, WAND)
        b.rechteck(4, 9, 3, 2, FENSTER)


def extra(bild, f, leer):
    for i, t in enumerate(range(12, 76, 20)):            # Feuerwerk vor dem großen Knall
        blume(bild, f, t, 42 + (i * 9) % 18, 3, BUNT[i % 4], 3)
    blume(bild, f, KNALL, 40, 5, (255, 210, 0), 7)
    for i, t in enumerate((206,)):
        blume(bild, f, t, 50 + i * 8, 3, BUNT[i + 1], 3)
    # Schnee auf dem Dach; rechts rutscht er nach dem Knall ab
    zittert = (f // 2) % 2 if KNALL <= f < RUTSCH else 0
    for x in range(-1, TRAUFE + 1):
        y = round(dach(x))
        if x <= 8:
            bild.rechteck(x, y - 2, 1, 2, SCHNEE)
        elif f < RUTSCH:
            bild.rechteck(x + zittert, y - 2, 1, 2, SCHNEE)
        elif f < LIEGT:                                 # rutscht und fliegt über die Traufe
            d = (f - RUTSCH) * 1.2
            nx = x + d
            if nx <= TRAUFE:
                bild.rechteck(round(nx), round(dach(nx)) - 2, 1, 2, SCHNEE)
            else:
                u = nx - TRAUFE
                fx, fy = TRAUFE + u * 0.8, dach(TRAUFE) - 2 + u * u * 0.12
                if fy < 13 - haufen(round(fx), f):
                    bild.rechteck(round(fx), round(fy), 1, 2, SCHNEE)
    # Schneemann: vorher schlank, unter dem Haufen wird er dick
    if f < LIEGT:
        bild.figur(SX, 3, SCHLANK, SF)
    else:
        bild.figur(DX, 2, DICK, SF)
    for x in range(16, 36):                             # der Haufen deckt alles zu
        h = haufen(x, f)
        if h:
            bild.rechteck(x, 13 - h, 1, h, HAUFEN)
            bild.setze(x, 13 - h, KANTE)
    if GRABEN <= f < FERTIG and f % 6 < 4:              # Schnee fliegt beim Graben
        for k in range(2):
            u = (f + k * 3) % 6
            bild.setze(34 + k * 3 + u, 8 - u + (u * u) // 4, KANTE)
    for i, (name, platz, graben) in enumerate(KINDER):
        if f < KNALL + 4:                               # schauen dem Feuerwerk zu
            bild.figur(platz, 5, *gestalt(name, "jubelt" if (f // 10 + i) % 4 == 0 else "steht"))
        elif f < LIEGT + 6:                             # drehen sich erschrocken um
            bild.figur(platz, 5, *gestalt(name), spiegeln=True)
        elif f < GRABEN:                                # laufen zum Haufen
            p = (f - LIEGT - 6) / (GRABEN - LIEGT - 6)
            bild.figur(round(platz + (graben - platz) * p), 5, *gestalt(name, "geht", (f // 4) % 2), spiegeln=True)
        elif f < FERTIG:                                # graben eifrig
            bueckt = 1 if (f // 4 + i) % 2 else 0
            zeilen, farben = gestalt(name)
            bild.figur(graben, 5 + bueckt, zeilen[:8 - bueckt], farben, spiegeln=True)
        else:                                           # staunen, dann jubeln
            jubel = f >= STAUNT + 8 and (f // 6 + i) % 2
            bild.figur(graben + 2, 5 - (1 if jubel else 0), *gestalt(name, "jubelt" if jubel else "steht"), spiegeln=True)


bilder = szene("kammer", [],
    [eff("ausruf", KNALL + 6, 14, 48, 0), eff("frage", FERTIG + 2, 18, 39, 0), eff("herz", STAUNT + 14, 26, 26, 0)],
    ende=230, hinten=hinten, extra=extra)
