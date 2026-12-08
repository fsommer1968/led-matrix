"""Ochs und Esel: dunkler Stall in der Heiligen Nacht. Von links neigt der Ochse seinen großen Kopf
zur Krippe (helles Horn, blasses Maul), von rechts der graue Esel mit langen Ohren und weißem Maul;
zwischen ihnen steht die Krippe mit Stroh und dem gewickelten Kind, darüber das Fenster mit dem
Stern. Erst haucht der Ochse seinen Atem über die Krippe, dann der Esel, zuletzt beide zusammen:
Die Wolken treffen sich über dem Kind, der Stern strahlt auf, sein Licht fällt herein, färbt den
Atem golden und lässt das Stroh leuchten. Dann wird es wieder still – 255 Bilder, Anfang = Ende.
Beim Einatmen ziehen die Tiere den Kopf einen Pixel zurück, beim Ausatmen schieben sie ihn vor;
dazwischen blinzeln sie, der Esel zuckt mit dem Ohr, der Stern funkelt.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Teuer ist jede Spalte, die anders aussieht als ihre
Nachbarin; billig ist eine Spalte, die der Nachbarin gleicht oder nur um einen Pixel verschoben
ist. Darum schwarzer Grund ohne Wand und Boden, die Köpfe als geneigte Bänder mit Stufen alle
vier Spalten, gerade Hälse, Auge und Horn dort, wo ohnehin eine Stufe liegt, Wolken mit flacher
Ober- und Unterkante, ein einziger Stern. Fell und Holz sind sehr dunkel (auf den LEDs braun
statt orange), das Helle tragen Horn, Maul, Atem und Stern.
"""
from basis import HAUT, WEISS, Bild, dimmen

NAME = "ochs_und_esel"
TITEL = "Ochs und Esel an der Krippe"
MODELL = "Fable xhigh"

FELL = (70, 26, 4)                             # Ochsenkopf (dunkel, sonst orange)
NACKEN = (33, 11, 0)                           # Hals des Ochsen, eine Stufe dunkler
HORN = (230, 220, 170)
MAUL = (170, 125, 105)
ESELGRAU = (95, 95, 110)
ESELHALS = (45, 45, 55)
MEHLMAUL = (215, 215, 225)
DUNKEL = (0, 0, 0)                             # Nüstern, Eselauge
HOLZ = (49, 19, 0)                             # Krippe und Fensterrahmen
STROH = [(150, 115, 0), (215, 170, 0), (255, 215, 60)]              # Ruhe, gewärmt, im Sternlicht
WINDEL = (225, 225, 235)
HIMMEL = (0, 0, 70)
STERNGELB = (255, 225, 90)
STERNGOLD = (200, 150, 0)
STRAHL = [(150, 120, 30), (70, 56, 10)]        # Lichtstrahl: Mitte, Rand
ATEM = (190, 205, 255)
ATEM_GOLD = (255, 225, 150)

# Ochse, Blick nach rechts: h Horn, f Kopf, d Hals, m Maul, n Nüster, w Auge
OCHSE = [
    ".......hh..............",
    "......hh...............",
    "....hhh................",
    "..ffffffffff...........",
    "ddddffffffffffff.......",
    "ddddfffffffwffffff.....",
    "ddddffffffffffffffffff.",
    "ddddffffffffffffffmmmm.",
    "ddddffffffffffffffmmmmm",
    "ddddffffffffffffffmmmnm",
    "ddddffffffffffffffmmmmm",
    "dddd........ffffffmmmmm",
    "dddd............ffmmmm.",
    "dddd...................",
    "dddd...................",
    "dddd...................",
]
# Esel, Blick nach links: g Kopf, d Hals, m Mehlmaul, n Nüster, w Auge
ESEL = [
    ".............gg.gg.....",
    ".............gg.gg.....",
    ".............gg.gg.....",
    ".............gg.gg.....",
    "............ggggggggddd",
    "........ggggggggggggddd",
    "....ggggggggggggggggddd",
    ".mmmgggggggwggggggggddd",
    "mmmmggggggggggggggggddd",
    "mnmmggggggggggggggggddd",
    "mmmmggggggggggggggddddd",
    ".mmmgggg..........ddddd",
    "..................ddddd",
    "..................ddddd",
    "..................ddddd",
    "..................ddddd",
]
ESEL_OHR = [                                   # Ohr zuckt: das vordere Ohr kippt nach vorn
    "............gg..gg.....",
    "............gg..gg.....",
]
MITTE = [                                      # ab x = 26: Fenster (b Himmel), Krippe (h Kind, w Windel)
    "kbbbbbbbbbbbk",
    "kbbbbbbbbbbbk",
    "kbbbbbbbbbbbk",
    "kbbbbbbbbbbbk",
    "kbbbbbbbbbbbk",
    "kkkkkkkkkkkkk",
    ".............",
    ".............",
    ".............",
    ".............",
    "...hhwwwww...",
    "...hhwwwww...",
    "sssssssssssss",
    "kkkkkkkkkkkkk",
    "kkkkkkkkkkkkk",
    ".............",
]
STERN_X, STERN_Y = 32, 2
# Atemwolke in drei Größen (flache Kanten: wenige verschiedene Spalten), dazu die Helligkeit
WOLKE = [([".x.", "xxx", ".x."], 1.0),
         ([".xx.", "xxxx", "xxxx", ".xx."], 0.6),
         ([".xxx.", "xxxxx", "xxxxx", ".xxx."], 0.32)]
GOLD_HELL = {1.0: 1.0, 0.6: 0.8, 0.32: 0.55}   # im Sternlicht bleiben die Wolken heller

# Ablauf: Beginn eines Atemzugs (EIN Bilder einatmen, dann AUS Bilder ausatmen), Zahl der Wolken
OCHSE_ATMET = [(8, 4), (166, 4)]
ESEL_ATMET = [(88, 4), (166, 4)]
EIN, AUS = 12, 28
ABSTAND, LEBEN = 8, 32                         # Wolken eines Atemzugs: Abstand, Lebensdauer
OCHSE_BLINZELT = [(78, 81), (150, 153)]
ESEL_BLINZELT = [(2, 5), (62, 65), (158, 161)]
ESEL_ZUCKT = [(52, 58), (136, 142)]
STERN_STARK = (196, 244)                       # der Stern strahlt auf, sein Licht fällt herein
GLUT = [(40, 78, 1), (120, 158, 1), (198, 204, 1), (204, 240, 2), (240, 248, 1)]


def in_zeit(f, spannen):
    return any(a <= f < b for a, b in spannen)


def stufe(f, tabelle):
    for a, b, s in tabelle:
        if a <= f < b:
            return s
    return 0


def kopf_versatz(f, atemzuege):
    """Beim Einatmen zieht das Tier den Kopf einen Pixel zurück (-1), beim Ausatmen schiebt es ihn
    zur Krippe (+1); dazwischen kurz die Ruhelage, damit es kein Sprung um zwei Pixel wird."""
    for start, _ in atemzuege:
        t = f - start
        if 0 <= t < EIN - 2:
            return -1
        if EIN <= t < EIN + AUS:
            return 1
    return 0


def mitte(bild, f, glut, stark):
    bild.figur(26, 0, MITTE, {"k": HOLZ, "b": HIMMEL, "h": HAUT, "w": WINDEL, "s": STROH[glut]})
    x, y = STERN_X, STERN_Y
    funkelt = 20 <= f % 51 < 28
    if stark:                                                        # breite Strahlen, Licht fällt herein
        for d in (-3, -2, 2, 3):
            bild.setze(x + d, y, STERNGELB if abs(d) == 2 else STERNGOLD)
        for d in (-2, 2):
            bild.setze(x, y + d, STERNGELB)
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            bild.setze(x + dx, y + dy, STERNGOLD)
        bild.rechteck(x - 1, 6, 3, 4, STRAHL[1])
        bild.rechteck(x, 6, 1, 4, STRAHL[0])
    elif funkelt:
        for d in (-2, 2):
            bild.setze(x + d, y, STERNGOLD)
            bild.setze(x, y + d, STERNGOLD)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        bild.setze(x + dx, y + dy, STERNGELB)
    bild.setze(x, y, WEISS)
    if glut == 2:                                                    # Schein um den Kopf des Kindes
        for hx, hy in ((28, 10), (29, 9), (30, 9)):
            bild.setze(hx, hy, STERNGELB)


def wolken(bild, f, atemzuege, x_start, richtung, gold):
    """Atemwolken: lösen sich vor dem Maul, ziehen über die Krippe, steigen, wachsen, verblassen."""
    liste = []
    for start, anzahl in atemzuege:
        for k in range(anzahl):
            alter = f - (start + EIN + 1 + ABSTAND * k)
            if 0 <= alter < LEBEN:
                liste.append((alter, k))
    for alter, k in sorted(liste, reverse=True):                     # die frischen, hellen zuoberst
        p = alter / LEBEN
        weg = (6 + 2 * (k % 2)) * (1 - (1 - p) ** 2)                 # schnell los, dann langsamer
        zeilen, hell = WOLKE[0 if alter < 7 else (1 if alter < 19 else 2)]
        breite = len(zeilen[0])
        cx = x_start + richtung * weg
        x0 = round(cx - breite / 2 + (0.5 if richtung < 0 else 0))
        y0 = round(9 - 3.0 * p - len(zeilen) / 2)
        if gold and 27 <= cx <= 37:                                  # im Sternlicht über der Krippe
            farbe = dimmen(ATEM_GOLD, GOLD_HELL[hell])
        else:
            farbe = dimmen(ATEM, hell)
        bild.figur(x0, y0, zeilen, {"x": farbe})


def ochse(bild, f):
    zeilen = [z[0] + z for z in OCHSE]                               # Rand für den Versatz
    auge = FELL if in_zeit(f, OCHSE_BLINZELT) else WEISS
    bild.figur(-1 + kopf_versatz(f, OCHSE_ATMET), 0, zeilen,
               {"f": FELL, "d": NACKEN, "h": HORN, "m": MAUL, "n": DUNKEL, "w": auge})


def esel(bild, f):
    zeilen = list(ESEL)
    if in_zeit(f, ESEL_ZUCKT):
        zeilen[0:2] = ESEL_OHR
    zeilen = [z + z[-1] for z in zeilen]                             # Rand für den Versatz
    auge = ESELGRAU if in_zeit(f, ESEL_BLINZELT) else DUNKEL
    bild.figur(41 - kopf_versatz(f, ESEL_ATMET), 0, zeilen,
               {"g": ESELGRAU, "d": ESELHALS, "m": MEHLMAUL, "n": DUNKEL, "w": auge})


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        stark = STERN_STARK[0] <= f < STERN_STARK[1]
        mitte(bild, f, stufe(f, GLUT), stark)
        wolken(bild, f, OCHSE_ATMET, 24, 1, stark)
        wolken(bild, f, ESEL_ATMET, 39, -1, stark)
        ochse(bild, f)
        esel(bild, f)
        liste.append(bild)
    return liste
