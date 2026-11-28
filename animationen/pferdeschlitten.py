"""Pferdeschlitten: Ein Schimmel mit roter Decke und goldenen Glöckchen zieht im Trab den roten
Schlitten durchs verschneite Dorf; vorn sitzt der Kutscher, hinten ein Kind unter der blauen Decke.
Das Pferd schnaubt Dampfwölkchen, am Weg stehen Kinder und winken. Das Gespann bleibt im Bild, das
Dorf zieht vorbei: Häuser mit hellen Fenstern und der Kirchturm langsam, die Kinder am Weg schnell
(Parallaxe). Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (26.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert – jeder Unterschied zwischen Nachbarspalten kostet rund vier
Bytes, hinter dem Gespann noch mehr. Darum sind alle Häuser gleich hoch und haben flache Schneedächer
(Kästen, nur durch Gassen getrennt), die Fenster sitzen so tief, dass Pferdeleib und Schlitten sie
verdecken, der Schlitten besteht aus fünf Spaltensorten, die Pferdedecke aus drei gleichen Spalten,
die Kinder sind drei gleiche Spalten breit. Keine Sterne, kein Schneefall.
"""
from basis import B, GELB, HAUT, NACHTBLAU, PINK, ROT, WEISS, Bild, dimmen

NAME = "pferdeschlitten"
TITEL = "Pferdeschlitten fährt durchs verschneite Dorf"

KANTE = (215, 225, 250)                        # Fahrspur
BODEN = (78, 90, 140)                          # darunter gedämpft
FELD = (20, 27, 58)                            # Schneefeld zwischen Weg und Häusern, dunkel (große Fläche)
DACH = (78, 90, 140)                           # Schnee auf den Dächern, gedämpft (das Pferd ist heller)
FIRST = (150, 160, 200)                        # oberste Dachzeile: heller Schneerand
WAND = (60, 16, 10)
FENSTER = (255, 190, 50)
GRAUFELL = (120, 125, 150)                     # hintere Beine, Mähne, Schweif
AUGE = (60, 60, 75)
SCHELLE = (200, 110, 0)                        # Glöckchen im Schatten (sie blinken im Trab)
DEICHSEL = (150, 130, 90)
KUFE = (255, 190, 0)
KUTSCHER = (0, 110, 60)
HUT = (0, 150, 70)
DECKE = (0, 90, 255)
HOSE = (100, 100, 120)

FUSS = 13                                      # unterste Zeile der Figuren; darunter die Spur
GRUND = 10                                     # unterste Zeile der Häuser
SCHLITTEN_X = 2
PFERD_X = 14
SCHRITTE = 84                                  # Beinstellungen je Runde: 21 Trabtritte, je drei Bilder
ATEM = 17                                      # alle 17 Bilder ein Dampfwölkchen

# Die Runde schließt, weil alle Takte in 255 Bildern aufgehen: Kinder 255 Spalten, Dorf 85 Spalten
# (eine Spalte alle drei Bilder), 84 Beinstellungen (Glöckchen und Winken im selben Takt), Atem 17.
# Dorf: Haus = (Ort in der 85 Spalten langen Welt, Breite, Fenster-Orte im Haus); dazwischen Gassen
HAEUSER = [(0, 16, (3, 9)), (19, 12, (3, 9)), (34, 18, (3, 9)), (55, 12, (3, 9)), (70, 12, (3, 9))]
DACH_OBEN = 4                                  # alle Dächer gleich hoch (Zeilen 4 bis 6)
TURM = 52                                      # Kirchturm, drei Spalten, füllt die Gasse neben dem dritten Haus
# Kinder am Weg (255 Spalten lange Welt): Ort, Mütze, Jacke
KINDER = [(70, ROT, (0, 110, 255)), (76, GELB, (0, 110, 255)), (158, PINK, (0, 190, 70)),
          (243, GELB, (200, 40, 255))]
KIND = ["mmm", "hhh", "jjj", "jjj", "bbb", "bbb"]

# Pferd (Blick nach rechts), 13 breit: w Fell, m Mähne/Schweif, a Auge, d Decke, o Glöckchen
PFERD = [".........w...",
         "........mwww.",
         ".......mwwaww",
         ".......mww.ww",
         "mwwdddwww....",
         "mwwooowww....",
         ".wwwwwwww...."]
# Trab: die Beinpaare greifen über Kreuz aus (g = die hinteren, grauen Beine) und kommen wieder zusammen
BEINE = [["..w....w.....", ".w.g..g.w....", "w...gg...w..."],
         ["..w....w.....", "..w....wg....", "..g....w....."],
         ["..w....w.....", ".g.w..w.g....", "g...ww...g..."],
         ["..w....w.....", "..w....ww....", "..w....g....."]]
PFERD_FARBEN = {"w": WEISS, "m": GRAUFELL, "g": GRAUFELL, "a": AUGE, "d": ROT}

# Schlitten, 10 breit, aus fünf Spaltensorten: Lehne (trägt hinten die Kufe), Kind und Kutscher je zwei
# gleiche Spalten, dazwischen die Decke, vorn das Spritzbrett, vor dem sich die Kufe hochbiegt.
# z Hut, h Gesicht, j Kutscher, p Mütze des Kindes, e Decke, R Kasten, k Kufe
SCHLITTEN = [".......zz.",
             ".pp....hh.",
             "Rhh....jjR",
             "ReeeeeejjR",
             "ReeeeeeeeR",
             "RRRRRRRRRR",
             "RRRRRRRRRk",
             "k........k",
             "kkkkkkkkk."]
SCHLITTEN_FARBEN = {"z": HUT, "h": HAUT, "j": KUTSCHER, "p": PINK, "e": DECKE, "R": ROT, "k": KUFE}
# Dampfwölkchen vor den Nüstern: je Bild (dx, dy, Breite, Helligkeit); es quillt vor, steigt und vergeht
DAMPF = [(1, 0, 1, 1.0), (1, 0, 2, 1.0), (1, 0, 2, 1.0), (2, -1, 2, 0.7), (2, -1, 2, 0.7), (2, -1, 2, 0.7),
         (2, -2, 2, 0.4), (2, -2, 2, 0.4), (3, -3, 1, 0.4)]


def dorf_spalten():
    """Je Weltspalte: None (Gasse), False (Wand) oder True (Fenster). Die Fenster sitzen tief (Zeilen 8
    und 9): Hinter Pferdeleib und Schlitten sind sie verdeckt, dort bleibt der Grund gleichförmig."""
    spalten = [None] * 85
    for ort, breite, fenster in HAEUSER:
        for dx in range(breite):
            spalten[(ort + dx) % 85] = any(dx in (k, k + 1) for k in fenster)
    return spalten


DORF = dorf_spalten()


def dorf(bild, welt):
    """Häuserzeile mit Schneedächern und Kirchturm, um welt Spalten nach links verschoben."""
    for x in range(B):
        wx = (x + welt) % 85
        if DORF[wx] is not None:
            bild.rechteck(x, DACH_OBEN, 1, 7 - DACH_OBEN, DACH)
            bild.setze(x, DACH_OBEN, FIRST)
            bild.rechteck(x, 7, 1, GRUND - 6, WAND)
            if DORF[wx]:
                bild.rechteck(x, 8, 1, 2, FENSTER)
        if 0 <= (wx - TURM) % 85 < 3:                                # Kirchturm mit Schneehaube
            mitte = (wx - TURM) % 85 == 1
            bild.rechteck(x, 1 - mitte, 1, 1 + mitte, DACH)
            bild.rechteck(x, 2, 1, GRUND - 1, WAND)
            if mitte:
                bild.setze(x, 4, FENSTER)                            # Schallfenster


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        dorf(bild, f // 3)                                           # Dorf: eine Spalte alle drei Bilder
        bild.rechteck(0, GRUND + 1, B, FUSS - GRUND, FELD)
        bild.rechteck(0, FUSS + 1, B, 1, KANTE)                      # die Spur
        bild.rechteck(0, FUSS + 2, B, 1, BODEN)
        schritt = f * SCHRITTE // 255 % 4
        for wx, muetze, jacke in KINDER:                             # Kinder hinter dem Gespann: eine Spalte je Bild
            x = (wx - f) % 255 - 8
            bild.figur(x, FUSS - 5, KIND, {"m": muetze, "h": HAUT, "j": jacke, "b": HOSE})
            bild.setze(x + 3, FUSS - 5 + schritt % 2, jacke)         # winkt
        bild.figur(SCHLITTEN_X, FUSS - 8, SCHLITTEN, SCHLITTEN_FARBEN)
        bild.rechteck(SCHLITTEN_X + 10, FUSS - 3, PFERD_X + 1 - SCHLITTEN_X - 10, 1, DEICHSEL)
        bild.figur(PFERD_X, FUSS - 9, PFERD + BEINE[schritt],
                   {**PFERD_FARBEN, "o": GELB if schritt % 2 else SCHELLE})
        if schritt % 2:
            bild.setze(PFERD_X, FUSS - 3, GRAUFELL)                  # Schweifspitze schwingt mit
        t = f % ATEM                                                 # schnaubt Dampf
        if t < len(DAMPF):
            dx, dy, breite, hell = DAMPF[t]
            bild.rechteck(PFERD_X + 13 + dx, FUSS - 6 + dy, breite, 1, dimmen(WEISS, hell))
        liste.append(bild)
    return liste
