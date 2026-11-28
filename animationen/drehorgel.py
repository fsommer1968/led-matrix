"""Drehorgel: Auf dem verschneiten Weihnachtsmarkt steht der Drehorgelspieler (Zylinder, Schnurrbart,
Schal) an seiner roten Orgel auf Rädern und kurbelt; rechts leuchtet eine Marktbude mit rot-weißer
Markise. Oben auf der Orgel läuft das Lochband durch, bunte Noten steigen dahinter auf. Ein Kind
kommt von der Bude her, hört zu, wirft eine Münze in den Hut am Boden (sie blinkt auf) und tanzt
einen kleinen Tanz: Arme ausgebreitet, wiegt sich und hüpft; der Spieler lüftet zum Dank den
Zylinder. Dann winkt das Kind und läuft davon. Kurbel (17 Drehungen), Lochband (fünfmal das
Lochmuster) und Noten (15) laufen gleichmäßig durch, die Runde geht ohne Sprung in sich über –
255 Bilder.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Orgelkasten aus gleichen Spalten (Pfeifen im
Zweiertakt, Räder ohne Naben), der Unterarm des Spielers waagerecht in Griffhöhe, nur drei
Lochgruppen im Band, höchstens zwei Noten zugleich, die Bude aus lauter gleichen Spalten, kein
Stern, kein Schneefall. Gemessen: Bude 5,5 KB (eine Lampe darin 3 KB mehr), Löcher im Band 7 KB,
Pfeifen 3,5 KB, Radnaben 2,3 KB, ein Stern 1,5 KB, Notenpaare statt einzelner Noten 1,5 KB.
"""
import math

from basis import B, GELB, GOLD, HAUT, NACHTBLAU, PINK, ROT, WEISS, Bild

NAME = "drehorgel"
TITEL = "Drehorgel auf dem Weihnachtsmarkt"

RUNDE = 255
KURBEL = 15                                    # Bilder je Kurbeldrehung (17 Drehungen je Runde)
BAND_TAKT = 3                                  # alle drei Bilder rückt das Lochband eine Spalte
NOTE_TAKT = 17                                 # alle 17 Bilder eine neue Note (15 je Runde)
NOTE_LEBEN = 30

KANTE = (150, 160, 200)                        # Schnee: Oberkante, darunter gedämpft
BODEN = (78, 90, 140)

# Marktbude am rechten Rand: lauter gleiche Spalten, nur das Dach steht eine Spalte über
BUDE_X = 55
DACH = (200, 0, 20)
STREIFEN = (190, 200, 235)                     # weißer Streifen in der Markise
LICHT = (130, 85, 15)                          # warmes Licht in der Bude (große Fläche, gedämpft)
THEKE = (215, 180, 110)
FRONT = (0, 90, 20)

# Orgel
O = 17                                         # linke Kante des Kastens (15 breit, Zeilen 7 bis 11)
KASTEN = (120, 0, 14)                          # Kasten gedämpft (große Fläche)
MESSING = (170, 95, 0)
PFEIFE = (150, 160, 200)
RAD = (95, 95, 110)
BAND = (215, 180, 110)                         # Lochband aus Karton
LOCH = NACHTBLAU
# Lochmuster, 17 Spalten lang (85 Schritte je Runde = fünfmal das Muster)
LOCH_OBEN = "oo.........o....."
LOCH_UNTEN = ".....oo.........."
NABE_X, NABE_Y = 13, 9                         # Kurbel links am Kasten: Nabe, der Griff kreist im Abstand 2
GRIFF = (200, 200, 220)                        # Kurbelarm

# Drehorgelspieler (Blick nach rechts), Zeilen 1 bis 13: z Zylinder, h Gesicht, a Auge, u Schnurrbart,
# s Schal, j Mantel, b Hose; die beiden mittleren Spalten sind gleich
M_X = 5
MANN = [".zzz.", ".zzz.", "zzzzz", ".hha.", ".hhu.", "ssss.", "jjjj.", "jjjj.", "jjjj.", "jjjj.",
        "jjjj.", "bbbb.", "bbbb."]
KOPF = [".www.", ".hha.", ".hhu."]              # ohne Hut: weißes Haar
ZYLINDER = (70, 70, 95)
MANTEL = (0, 90, 255)
BART = (235, 235, 255)
HOSE = (60, 60, 80)                            # dunkles Grau: Braun verschwände vor dem Nachthimmel
AUGE = (50, 25, 10)
M_FARBEN = {"z": ZYLINDER, "h": HAUT, "a": AUGE, "u": BART, "s": GELB, "j": MANTEL, "b": HOSE, "w": BART}

# Hut am Boden (Krempe oben), darin liegt das Geld
HUT_X = 37
HUT = [".ggg.", "fffff", ".fff.", ".fff."]
FILZ = ZYLINDER

# Kind (Blick nach links), 3 breit, Zeilen 6 bis 13: w Bommel, m Mütze, j Jacke
K_X = 45
K_STEHT = ["..w", "mmm", "mmm", "ahh", "jjj", "jjj", "bbb", "b.b"]
K_GEHT = ["..w", "mmm", "mmm", "ahh", "jjj", "jjj", "bbb", ".b."]
# Tanz, 7 breit (je zwei Spalten für die ausgebreiteten Arme): gerade, nach links und nach rechts geneigt
K_ARME = ["....w..", "..mmm..", "..mmm..", "..ahh..", "hjjjjjh", "..jjj..", "..bbb..", "..b.b.."]
K_NEIGT_L = ["....w..", "..mmm..", "..mmm..", "h.ahh..", ".jjjjj.", "..jjj.h", "..bbb..", "..b...."]
K_NEIGT_R = ["....w..", "..mmm..", "..mmm..", "..ahh.h", ".jjjjj.", "h.jjj..", "..bbb..", "....b.."]
TANZ = [(K_ARME, 0, 0), (K_NEIGT_L, -1, -1), (K_ARME, 0, 0), (K_NEIGT_R, 1, -1)]     # Figur, dx, dy
TANZ_TAKT = 5                                  # Bilder je Tanzschritt
JACKE = (0, 220, 220)                          # Türkis: hebt sich auch vor der grünen Bude ab
K_FARBEN = {"w": WEISS, "m": ROT, "h": HAUT, "a": AUGE, "j": JACKE, "b": (0, 40, 170)}

# Noten steigen hinter der Orgel auf: einzelne Achtel und ein Paar mit Balken; linke Spalte, Farbe, Form
NOTE = [".nn", ".n.", "nn.", "nn."]
PAAR = [".nnnn", ".n..n", "nn.nn", "nn.nn"]
NOTEN = [(O + 1, GOLD, NOTE), (O + 9, (0, 200, 255), PAAR), (O + 4, PINK, NOTE), (O + 11, GELB, NOTE),
         (O + 4, (60, 255, 60), PAAR)]

# Ablauf
T_KIND, T_KIND_DA = 30, 66                     # Kind kommt von rechts (halbe Spalte je Bild)
T_WIRFT, T_FLUG, T_PLING = 78, 82, 90          # holt aus, Münze fliegt, landet im Hut
T_DANK, T_DANK_BIS = 94, 112                   # Spieler lüftet den Zylinder
T_TANZ, T_TANZ_BIS = 105, 185                  # vier Runden aus vier Tanzschritten
T_WINKT, T_LAEUFT = 190, 208                   # winkt, dreht sich um und läuft davon


def bude(bild):
    """Marktbude: Schnee auf dem Dach, rot-weiße Markise, warmes Licht, Theke, grüne Front."""
    breit = B - BUDE_X
    bild.rechteck(BUDE_X - 1, 1, breit + 1, 1, KANTE)
    bild.rechteck(BUDE_X - 1, 2, breit + 1, 3, DACH)
    bild.rechteck(BUDE_X - 1, 3, breit + 1, 1, STREIFEN)
    bild.rechteck(BUDE_X, 5, breit, 5, LICHT)
    bild.rechteck(BUDE_X, 10, breit, 1, THEKE)
    bild.rechteck(BUDE_X, 11, breit, 3, FRONT)


def kurbel(f):
    """Griff der Kurbel: 15 Bilder je Umdrehung im Uhrzeigersinn um die Nabe."""
    w = 2 * math.pi * (f % KURBEL) / KURBEL
    return NABE_X + round(2 * math.cos(w)), NABE_Y + round(2 * math.sin(w))


def noten(bild, f):
    """Noten steigen hinter der Orgel auf und verschwinden am oberen Rand."""
    for k in range(RUNDE // NOTE_TAKT):
        alter = (f - k * NOTE_TAKT) % RUNDE
        if alter < NOTE_LEBEN:
            x, farbe, form = NOTEN[k % len(NOTEN)]
            bild.figur(x, 5 - alter // 3, form, {"n": farbe})


def orgel(bild, f):
    """Kasten auf Rädern, vorn die Pfeifen, oben läuft das Lochband nach rechts."""
    bild.rechteck(O, 7, 15, 5, MESSING)
    bild.rechteck(O, 8, 15, 3, KASTEN)
    for x in range(O + 3, O + 12, 2):
        bild.rechteck(x, 8, 1, 3, PFEIFE)
    for x in (O, O + 12):
        bild.rechteck(x, 11, 3, 3, RAD)
    schritt = f // BAND_TAKT
    bild.rechteck(O, 5, 15, 2, BAND)
    for x in range(O, O + 15):
        k = (x - schritt) % len(LOCH_OBEN)
        if LOCH_OBEN[k] == "o":
            bild.setze(x, 5, LOCH)
        if LOCH_UNTEN[k] == "o":
            bild.setze(x, 6, LOCH)


def spieler(bild, f):
    """Der Spieler kurbelt; nach der Münze lüftet er kurz den Zylinder."""
    bild.figur(M_X, 1, MANN, M_FARBEN)
    if T_DANK <= f < T_DANK_BIS:                                     # Hut ab: weißes Haar
        weit = min(2, (f - T_DANK) // 2, (T_DANK_BIS - 1 - f) // 2)   # hebt ihn an, schwenkt ihn nach hinten
        bild.rechteck(M_X, 1, 5, 3, NACHTBLAU)
        bild.figur(M_X, 3, KOPF, M_FARBEN)
        bild.figur(M_X - weit, 0, MANN[:3], M_FARBEN)
        bild.rechteck(M_X - 1, 4, 1, 3, MANTEL)                      # der linke Arm hält ihn an der Krempe
        bild.setze(M_X - (1 if weit else 0), 3, HAUT)
    gx, gy = kurbel(f)
    bild.rechteck(NABE_X, NABE_Y, O - NABE_X, 1, MESSING)            # Achse zum Kasten
    bild.rechteck(M_X + 4, gy, gx - M_X - 4, 1, MANTEL)              # Unterarm waagerecht in Griffhöhe
    bild.linie(NABE_X, NABE_Y, gx, gy, GRIFF)                        # Kurbelarm von der Nabe zum Griff
    bild.setze(NABE_X, NABE_Y, MESSING)
    bild.setze(gx, gy, HAUT)                                         # Hand am Griff


def hut(bild, f):
    """Hut am Boden mit dem Geld darin; landet die Münze, blinkt es kurz weiß auf."""
    pling = T_PLING <= f < T_PLING + 8                               # die Münze blinkt auf
    bild.figur(HUT_X, 10, HUT, {"f": FILZ, "g": WEISS if pling and (f - T_PLING) % 4 < 2 else GELB})
    if pling:
        bild.setze(HUT_X + 2, 9, GELB)


def kind(bild, f):
    """Das Kind kommt, hört zu, wirft die Münze im Bogen in den Hut, tanzt, winkt und läuft davon."""
    if T_KIND <= f < T_KIND_DA:                                      # kommt von rechts
        x = K_X + (T_KIND_DA - f) // 2
        bild.figur(x, 6, K_GEHT if (f // 3) % 2 else K_STEHT, K_FARBEN)
    elif T_KIND_DA <= f < T_WIRFT:                                   # hört zu, wippt
        bild.figur(K_X, 6 - (1 if (f // 5) % 3 == 0 else 0), K_STEHT, K_FARBEN)
    elif T_WIRFT <= f < T_TANZ:                                      # wirft die Münze
        bild.figur(K_X, 6, K_STEHT, K_FARBEN)
        if f < T_FLUG:                                               # holt aus
            bild.setze(K_X - 1, 9, JACKE)
            bild.setze(K_X - 1, 8, HAUT)
            bild.setze(K_X - 1, 7, GELB)
        elif f < T_PLING:                                            # Münze fliegt im Bogen zum Hut
            a = (f - T_FLUG) / (T_PLING - T_FLUG)
            bild.setze(K_X - 1, 10, JACKE)
            bild.setze(K_X - 2, 10, HAUT)
            mx = K_X - 2 + (HUT_X + 2 - (K_X - 2)) * a
            my = 8 + (10 - 8) * a - 14 * a * (1 - a)
            bild.setze(mx, my, GELB)
    elif T_TANZ <= f < T_TANZ_BIS:                                   # kleiner Tanz: wiegt sich und hüpft
        schritt = (f - T_TANZ) // TANZ_TAKT
        zeilen, dx, dy = TANZ[schritt % len(TANZ)]
        dreht = schritt // len(TANZ) == 2                             # in der dritten Runde andersherum
        bild.figur(K_X - 2 + dx, 6 + dy, zeilen, K_FARBEN, spiegeln=dreht)
    elif T_TANZ_BIS <= f < T_LAEUFT:                                 # winkt
        bild.figur(K_X, 6, K_STEHT, K_FARBEN)
        if f >= T_WINKT:
            bild.setze(K_X - 1, 9, JACKE)
            bild.setze(K_X - 1 - (f // 3) % 2, 8, HAUT)
    elif f >= T_LAEUFT:                                              # läuft davon
        x = K_X + (f - T_LAEUFT) // 2
        if x < B:
            bild.figur(x, 6, K_GEHT if (f // 3) % 2 else K_STEHT, K_FARBEN, spiegeln=True)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, BODEN)
        bude(bild)
        noten(bild, f)
        orgel(bild, f)
        spieler(bild, f)
        hut(bild, f)
        kind(bild, f)
        liste.append(bild)
    return liste
