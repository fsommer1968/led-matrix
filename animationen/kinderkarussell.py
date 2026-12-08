"""Kinderkarussell: Ein kleines Karussell auf dem Weihnachtsmarkt, von der Seite gesehen und so
groß, wie die Matrix es hergibt. Oben das rot-weiß gestreifte Dach mit Schnee darauf und einer
Lichterkante, in der Mitte die goldene Säule, unten das rote Podest im Schnee. Darauf drehen drei
Figuren ihre Runde, auf jeder sitzt ein Kind: ein rotes Feuerwehrauto mit Leiter und Blaulicht,
ein weißes Pferd an der goldenen Stange (es steigt und sinkt) und ein weißer Schwan mit
orangem Schnabel. Vorn ziehen sie groß von links nach rechts vorbei, und die Kinder winken; hinten
fahren sie als dunkle Schattenrisse hinter der Säule zurück. Die Lichterkante blinkt im Wechsel.

Die Runde: Das Karussell dreht sich in 255 Bildern genau einmal, gleichmäßig. Das Blaulicht hat
15 Bilder, das Wippen des Pferds 51 (beides teilt 255). Die Lichterkante wechselt alle 8, die
winkende Hand alle 4 Bilder; am Ende der Runde ist ein Abschnitt ein Bild kürzer, der Wechsel
bleibt. Das letzte Bild geht ohne Sprung ins erste über.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert; teuer ist jede Spalte, die anders ist als ihre Nachbarin. Darum
Dachstreifen und Lichter im selben Zwölferraster über die ganze Breite (ein schräges Dach oder
einzelne Lampen kosteten 10 bis 20 KB), die Säule einfarbig, die Kinder aus drei gleichen Spalten,
hinten nur grobe Schattenrisse (je zwei Spalten gleich), keine Sterne, kein Schneefall, keine
Zuschauer. Gesichter in blasser Haut, kein Braun (leuchtet auf den LEDs orange).
"""
import math

from basis import (B, BLAU, GELB, GOLD, GRUEN, HAUT, HELLBLAU, NACHTBLAU, ORANGE, PINK, ROT, TUERKIS,
                   WEISS, Bild)

NAME = "kinderkarussell"
TITEL = "Kinderkarussell"
MODELL = "Fable xhigh"

N = 255
MITTE = 31.5                                   # Drehachse
RADIUS = 25                                    # so weit schwingen die Figuren nach links und rechts
OBEN = 5                                       # oberste Zeile der Figuren vorn (hinten eine höher)
SCHATTEN_ROT = (75, 0, 0)                      # Rückseite: einfarbige Schattenrisse
SCHATTEN_WEISS = (50, 50, 75)

DACH_ROT = (165, 0, 0)                         # große Flächen gedämpft
DACH_WEISS = (150, 150, 155)
DACH_SCHNEE = (200, 210, 240)
KANTE = (120, 70, 0)                           # Lichterkante, Felder, die gerade nicht hell sind
LAMPE = GELB
PODEST = (190, 0, 0)
BODEN = (70, 80, 125)                          # Schnee vor dem Karussell
SAEULE = (140, 85, 0)
STANGE = (230, 140, 0)
REIFEN = (100, 100, 120)
FLUEGEL = (130, 140, 180)
AUGE = (0, 0, 40)

# Alle Figuren blicken nach rechts (Fahrtrichtung vorn), neun Zeilen hoch.
# k Mütze, h Gesicht, j Jacke – das Kind, drei gleiche Spalten.
AUTO = ["....kkk.......",
        "....hhh...ll..",                      # l Blaulicht auf dem Führerhaus
        "....jjj..rrrr.",
        "ssssjjj..rffr.",                      # s Leiter, f Fenster
        "rrrrrrrrrrffr.",
        "rrrrrrrrrrrrrr",
        "rrrrrrrrrrrrrg",                      # g Scheinwerfer
        ".ooo.....ooo..",                      # o Reifen
        ".ooo.....ooo.."]
PFERD = ["..kkk.......",
         "..hhh...ww..",
         "..jjj..wwaw.",                       # a Auge
         "t.jjj.www.ww",                       # t Schweif
         "twwbwwwww...",                       # b Bein des Kinds
         "t.wbwwwww...",
         "..ww...ww...",
         ".ww.....ww..",
         ".w.......w.."]
SCHWAN = ["........ww..",
          "...kkk..wwss",                      # s Schnabel
          "...hhh..w...",
          "...jjj.w....",
          "w..jjj.www..",
          "wwwwwwwwwww.",
          "wwfffffwwww.",                      # f Flügel
          ".wwwwwwwww..",
          "..wwwwwww..."]

# Figur, Farben, Spalte des Kinds (linke der drei), Zeile der Mütze, Platz im Kreis (Drittel)
FIGUREN = [
    (AUTO, {"k": GELB, "h": HAUT, "j": GRUEN, "r": ROT, "s": WEISS, "f": HELLBLAU, "l": BLAU,
            "g": GELB, "o": REIFEN}, 4, 0),
    (PFERD, {"k": PINK, "h": HAUT, "j": BLAU, "b": BLAU, "w": WEISS, "a": AUGE, "t": GOLD}, 2, 0),
    (SCHWAN, {"k": ROT, "h": HAUT, "j": TUERKIS, "w": WEISS, "s": ORANGE, "f": FLUEGEL}, 3, 1),
]


def schattenriss(zeilen):
    """Grober Schattenriss für die Rückseite: je zwei Nachbarspalten zusammengelegt (halb so teuer)."""
    return ["".join("." if z[x - x % 2] == z[x - x % 2 + 1] == "." else "#" for x in range(len(z)))
            for z in zeilen]


def dach(bild, f):
    """Dach: Schnee, zwei Zeilen Streifen, darunter die Lichterkante. Die Lichter sitzen im Raster
    der Streifen (keine zusätzlichen Spaltenwechsel, alles wiederholt sich alle zwölf Spalten) und
    blinken im Wechsel: erst die Felder unter Rot hell, dann die unter Weiß."""
    bild.rechteck(0, 0, B, 1, DACH_SCHNEE)
    for x in range(B):
        feld = (x + 1) // 6                                          # Streifen sechs breit, Mitte über der Säule
        bild.rechteck(x, 1, 1, 2, DACH_ROT if feld % 2 else DACH_WEISS)
        bild.setze(x, 3, LAMPE if (feld + f // 8) % 2 == 0 else KANTE)


def bilder():
    liste = []
    for f in range(N):
        bild = Bild(NACHTBLAU)
        dach(bild, f)
        bild.rechteck(1, 14, B - 2, 1, PODEST)
        bild.rechteck(0, 15, B, 1, BODEN)
        vorn = []
        for i, (zeilen, farben, kind_x, kind_y) in enumerate(FIGUREN):
            winkel = 2 * math.pi * (f / N + i / 3)
            x0 = round(MITTE + RADIUS * math.sin(winkel) - (len(zeilen[0]) - 1) / 2)
            if math.cos(winkel) < 0:                                 # Rückseite: gespiegelt, Schattenriss, eine Zeile höher
                schatten = SCHATTEN_ROT if zeilen is AUTO else SCHATTEN_WEISS
                bild.figur(x0, OBEN - 1, schattenriss(zeilen), {"#": schatten}, spiegeln=True)
            else:
                vorn.append((x0, zeilen, farben, kind_x, kind_y))
        bild.rechteck(30, 4, 4, 10, SAEULE)                          # goldene Säule, vor den Schatten
        for x0, zeilen, farben, kind_x, kind_y in vorn:
            y0 = OBEN
            if zeilen is PFERD:                                      # Stange fest, das Pferd steigt und sinkt
                bild.rechteck(x0 + 5, 4, 1, 10, STANGE)
                y0 -= 1 if (f % 51) < 25 else 0
            if zeilen is AUTO:                                       # Blaulicht blitzt
                farben = {**farben, "l": HELLBLAU if (f // 5) % 3 == 0 else BLAU}
            bild.figur(x0, y0, zeilen, farben)
            arm_x, kopf_y = x0 + kind_x - 1, y0 + kind_y             # das Kind winkt nach hinten oben
            bild.setze(arm_x, kopf_y + 1, farben["j"])
            bild.setze(arm_x - (f // 4) % 2, kopf_y, HAUT)
        liste.append(bild)
    return liste
