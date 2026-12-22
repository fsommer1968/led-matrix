"""Die Maus hält den Vollmond für einen Käse, klettert auf das höchste Dach und knabbert daran, bis nur noch eine schmale Sichel übrig ist. Darin schläft sie kugelrund ein."""
import math

from szene import schnarchen, szene
from _pfad import pfad

NAME = "mondkaese"
TITEL = "Der Mondkäse"
MODELL = "Opus 5.6"

HIMMEL, STERN = (5, 7, 40), (150, 150, 190)
KAESE, LOCH, RAND = (255, 200, 20), (195, 120, 0), (255, 240, 150)
SCHNEE, ZIEGEL, WAND, LICHT = (230, 236, 255), (130, 22, 14), (60, 40, 90), (255, 190, 40)
MAUS = {"g": (150, 152, 175), "o": (255, 120, 150), "k": (10, 10, 20), "b": (225, 225, 238)}
MX, MY, R = 49, 6.5, 6.7                            # der Mond
TX, TY, TR = 46.4, 3.4, 6.3                         # was sie davon frisst: übrig bleibt eine Sichel wie eine Hängematte
LAEUFT = (["......oo..", "...ggggg..", ".ggggggkg.", "oggggggggo", ".ggggggg..", "..o...o..."],
          ["......oo..", "...ggggg..", "oggggggkg.", ".ggggggggo", ".ggggggg..", "...o.o...."])
SITZT = (["..oo...", ".ogg...", ".ggkgo.", ".gggg..", "oggbbo.", ".ggbb..", "..o.o.."],          # von Biss zu Biss runder
         ["..oo...", ".ogg...", ".ggkgo.", ".ggggg.", "ogggbbo", ".gggbb.", "..o.o.."],
         ["...oo...", "..ogg...", "..ggkgo.", ".gggggg.", "ogggbbbo", ".gggbbb.", "..o..o.."])
SCHLAF = ["....gggg.", "..oogggg.", ".oogggggg", ".gkkggbbg", "oggggbbbg", "..gggggg."]
WINKT, LOS, DRAN, REIN, FERTIG, SCHLAEFT, ENDE = 12, 44, 82, 104, 184, 196, 240
WEG = [(0, 7, 11), (LOS, 7, 11), (52, 16, 11), (62, 28, 8), (70, 28, 8), (76, 36, 8), (REIN, 36, 8), (REIN + 8, 43, 9), (126, 43, 9), (134, 44, 9), (150, 45, 9), (166, 45, 9), (176, 47, 9), (ENDE, 47, 9)]
BISSE = [(84, 42, 6, 2.2), (92, 42.4, 3.6, 2.2), (100, 43.6, 8, 2.4), (116, 45, 5, 2.6), (124, 45, 2, 2.4), (132, 48, 8, 2.4), (140, 47.6, 4.4, 2.6),
         (148, 47.6, 0.6, 2.8), (156, 50.4, 6.4, 2.4), (164, 50, 3, 2.6), (174, 47, 3.5, 9)]
LOECHER = ((46, 9), (52, 10), (50, 2), (45, 4), (53, 5), (48, 6))


def mond(bild, f):
    weg = [(x, y, r) for t, x, y, r in BISSE if f >= t]

    def da(x, y):
        return math.dist((x, y), (MX, MY)) <= R and not (math.dist((x, y), (TX, TY)) <= TR and any(math.dist((x, y), b[:2]) <= b[2] for b in weg))
    for y in range(16):
        for x in range(41, 58):
            if da(x, y):
                loch = any(x in (lx, lx + 1) and y in (ly, ly + 1) for lx, ly in LOECHER)
                bild.setze(x, y, LOCH if loch else KAESE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((3, 2), (28, 1), (61, 3), (60, 12)):
            b.setze(x, y, STERN)
        b.rechteck(0, 12, 20, 1, SCHNEE)                # links ein niedriges, rechts das hohe Dach
        b.rechteck(0, 13, 21, 3, ZIEGEL)
        b.rechteck(24, 9, 15, 1, SCHNEE)
        b.rechteck(23, 10, 17, 1, ZIEGEL)
        b.rechteck(22, 11, 19, 1, ZIEGEL)
        b.rechteck(24, 12, 15, 4, WAND)
        b.rechteck(27, 13, 3, 2, LICHT)
        b.rechteck(33, 13, 3, 2, LICHT)


def gedanke(bild, f):
    """Was sie sich denkt: ein Stück Käse."""
    if not WINKT <= f < LOS - 2:
        return
    u = f - WINKT
    bild.setze(12, 5, SCHNEE)
    if u > 3:
        bild.rechteck(14, 4, 1, 1, SCHNEE)
    if u > 6:
        bild.figur(16, 0, ["......yy", "...yyyyy", "yyyylyyy", "ylyyyyly", "yyyylyyy"], {"y": KAESE, "l": LOCH})


def extra(bild, f, leer):
    mond(bild, f)
    gedanke(bild, f)
    x, y = pfad(f, WEG)
    for t0, t1, hoch in ((52, 62, 2.5), (REIN, REIN + 8, 2)):
        if t0 <= f < t1:
            p = (f - t0) / (t1 - t0)
            y -= hoch * 4 * p * (1 - p)
    if f >= SCHLAEFT:                                   # zusammengerollt in der Sichel, der Bauch geht auf und ab
        zeilen = SCHLAF if (f // 12) % 2 else SCHLAF[1:]
        bild.figur(43, 10 - len(zeilen), zeilen, MAUS)
        schnarchen(bild, f - SCHLAEFT, 37, 5, (150, 170, 240))
        return
    if LOS <= f < 76 or REIN <= f < REIN + 8:              # läuft und springt
        zeilen = LAEUFT[(f // 3) % 2]
    else:
        zeilen = SITZT[0 if f < 116 else 1 if f < 148 else 2]
    x0, y0 = round(x) - len(zeilen[0]) // 2, round(y) - len(zeilen) + 1
    bild.figur(x0, y0, zeilen, MAUS)
    if DRAN <= f < REIN or REIN + 10 <= f < 176:        # sie kaut, Krümel fallen
        if (f // 3) % 2:
            bild.setze(x0 + len(zeilen[0]) - 1, y0 + 3, KAESE)
        u = f % 8
        bild.setze(x0 + len(zeilen[0]) + (f // 8) % 2, y0 + 4 + u // 2, RAND)
    if FERTIG - 6 <= f < SCHLAEFT:                      # satt!
        bild.setze(x0 + 4, y0 + 2, MAUS["g"])


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
