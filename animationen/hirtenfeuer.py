"""Hirtenfeuer: Nacht auf dem Feld. In der Mitte lodert ein großes Lagerfeuer, links sitzt ein Hirte
im blauen Umhang auf einem Stamm und wärmt die Hände, rechts lehnt der zweite im grünen Umhang an
seinem Krummstab, außen liegen zwei Schafe. Der Sitzende stochert im Feuer, es flammt auf und ein
Schwarm Funken steigt. Dann zieht von links ein heller Stern mit Schweif über den Himmel: die Schafe
heben nacheinander den Kopf, der Hirte am Stab zeigt hinauf und dreht den Kopf mit, der andere steht
auf und zeigt dem Stern nach, bis er rechts verschwunden ist; dann setzt er sich wieder ans Feuer –
255 Bilder.

Die Runde schließt ohne Sprung: Am Anfang und am Ende sitzt und steht alles wie zuvor, der Himmel
ist leer; Flammen (15 Bilder) und Sternfunkeln laufen in Perioden, die 255 teilen, die Funken sind
über die Runde verteilt und laufen über das Ende hinweg weiter.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiger Himmel mit drei Sternen in sonst leeren
Spalten (über einer Figur kostet ein Stern das Doppelte), Boden aus zwei Zeilen, Feuerschein nur
schmal unter dem Feuer, Umhänge als gleiche Spalten bis zum Boden, zwei gleiche Schafe (das rechte
gespiegelt), Schweif in zwei Farben. Stab und Sitzstamm sind sehr dunkel braun (Braun leuchtet auf
den LEDs sonst orange).
"""
from basis import B, HAUT, NACHTBLAU, WEISS, Bild, dimmen

NAME = "hirtenfeuer"
TITEL = "Hirten am Feuer sehen den Stern"
MODELL = "Fable xhigh"

RUNDE = 255
KANTE = (10, 60, 25)                           # Wiese: obere Zeile
WIESE = (4, 30, 14)                            # untere Zeile, gedämpft
SCHEIN = (95, 38, 0)                           # Feuerschein auf der Wiese
HOLZ = (66, 38, 9)                             # Krummstab
STAMM = (49, 19, 0)                            # Sitzstamm und Scheite
GLUT = (170, 20, 0)
FLAMME = {"r": (255, 25, 0), "o": (255, 110, 0), "y": (255, 215, 0)}
WOLLE = (165, 172, 190)
KOPF = (88, 88, 100)                           # dunkles Schafgesicht
BART = (160, 160, 165)
STERN = (255, 240, 200)
STERNE = [(11, 6, 0, 15), (49, 6, 23, 51), (37, 2, 9, 17)]           # x, y, Phase, Periode (freie Spalten)

# Hirte A (links, blau): k Kopftuch, h Haut, m Umhang, g Gürtel
A_FARBEN = {"k": (150, 175, 255), "h": HAUT, "m": (0, 55, 255), "g": (255, 190, 0), "w": HOLZ}
# Hirte B (rechts, grün, mit Bart): k Kopftuch, b Bart
B_FARBEN = {"k": (190, 0, 30), "h": HAUT, "b": BART, "m": (0, 150, 40), "g": (255, 190, 0), "w": HOLZ}

A_X, FEUER_X, B_X = 16, 28, 39
SCHAF_L, SCHAF_R = 3, 53

A_SITZT = ["..kkk..",                         # Zeilen 7–13, Blick nach rechts zum Feuer
           "..kkhh.",
           "..kkhh.",
           "..mmm..",
           "..mmmmh",
           "..mmmmm",
           "......m"]
A_STOCHERT = ["...kkk....",                    # vorgebeugt, Stock im Feuer
              "...kkhh...",
              "...kkhh...",
              "..mmmm....",
              "..mmmmmhww",
              "..mmmmm...",
              "......m..."]
A_STEHT = ["...kkk.",                          # Zeilen 5–13, einen Schritt vor dem Stamm
           "...kkhh",
           "...kkhh",
           "...mmm.",
           "...mmm.",
           "...ggg.",
           "...mmm.",
           "...mmm.",
           "...mmm."]
A_SCHAUT = ["...kkhh", "...kkhh", "...kkk."]   # Kopf gehoben (ersetzt die drei Kopfzeilen)

B_STEHT = ["....w.",                           # Zeilen 3–13, Blick nach links zum Feuer, Stab rechts
           "...w.w",
           ".kkk.w",
           "hhkk.w",
           "bbkk.w",
           ".mmm.w",
           ".mmmhw",
           ".ggg.w",
           ".mmm.w",
           ".mmm.w",
           ".mmm.w"]
B_SCHAUT_L = ["hhkk", "bbkk", ".kkk"]          # Kopf gehoben, nach links
B_SCHAUT_R = ["kkhh", "kkbb", "kkk."]          # Kopf gehoben, nach rechts gedreht

SCHAF_RUHT = ["........", ".wwwww..", "wwwwwwkk", "wwwwwwkk"]         # Zeilen 10–13, Kopf rechts
SCHAF_WACH = ["......kk", ".wwwwwkk", "wwwwwww.", "wwwwwww."]

# Flammen: 7 breit, Zeilen 7–12; wechseln alle drei Bilder (Periode 15)
FLAMMEN = [["...r...", "...o...", "..roo..", "..oyor.", ".royyo.", ".oyyyo."],
           [".......", "..r.o..", "..oro..", ".royo..", ".oyyor.", ".oyyyo."],
           ["....r..", "...ro..", "..ooo..", ".royyr.", ".oyyyo.", "royyyor"],
           [".......", "...o...", "..oyr..", "..oyo..", ".ryyyo.", ".oyyyor"],
           ["..r....", "..or...", "..ooy..", ".royor.", ".oyyyo.", "royyyo."]]

STOCHERN = (226, 238)                          # A stochert im Feuer
LODERN = (230, 250)                            # danach brennt es höher
S0 = 44                                        # Stern: Mitte bei x = -3 + (f - S0) // 2
STERN_ENDE = S0 + 156

# Funken: Startbild, Start-x, Drift je Höhenstufe
DRIFT = [(0, 0, 1, 1, 1, 2, 2, 2), (0, 0, -1, -1, -1, -2, -2, -3), (0, 1, 1, 0, 0, -1, -1, -1),
         (0, -1, -1, 0, 0, 1, 1, 2)]
FUNKEN = [(k * 11 + 3, 30 + k % 3, DRIFT[k % 4]) for k in range(23)]
FUNKEN += [(232 + k * 3, 29 + (k * 2) % 4, DRIFT[(k + 1) % 4]) for k in range(6)]     # Schwarm nach dem Stochern
FUNKEN_FARBEN = [(255, 225, 90), (255, 150, 0), (230, 70, 0), (130, 28, 0)]


def stern_zeichnen(bild, f):
    """Heller Stern mit Schweif, zieht von links nach rechts in flachem Bogen."""
    if not S0 <= f < STERN_ENDE:
        return
    x = -3 + (f - S0) // 2
    y = 2 + (1 if abs(x - 32) > 20 else 0)
    schweif = [(255, 160, 20)] * 3 + [(140, 65, 0)] * 3
    for k, farbe in enumerate(schweif):
        bild.setze(x - 3 - k, y, farbe)
    spitze = (255, 200, 40)
    if (f // 4) % 2:                                                 # funkelt: großes Kreuz …
        for d in (-2, 2):
            bild.setze(x + d, y, spitze)
            bild.setze(x, y + d, spitze)
    else:                                                            # … oder kleines mit Schrägen
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            bild.setze(x + dx, y + dy, dimmen(spitze, 0.6))
        bild.setze(x - 2, y, spitze)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        bild.setze(x + dx, y + dy, (255, 235, 130))
    bild.setze(x, y, WEISS)


def bilder():
    liste = []
    schaf_farben = {"w": WOLLE, "k": KOPF}
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:
            bild.setze(x, y, dimmen(STERN, 0.8 if (f + phase) % periode < periode * 0.6 else 0.4))
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, WIESE)
        lodert = LODERN[0] <= f < LODERN[1]
        flamme = FLAMMEN[(f // 3) % 5]
        weit = 1 if (f // 3) % 5 in (2, 4) or lodert else 0
        bild.rechteck(FEUER_X - 1 - weit, 14, 9 + 2 * weit, 1, SCHEIN)

        # Schafe: das linke hebt den Kopf, wenn der Stern kommt, das rechte, wenn er vorüberzieht
        bild.figur(SCHAF_L, 10, SCHAF_WACH if S0 + 10 <= f < S0 + 80 else SCHAF_RUHT, schaf_farben)
        bild.figur(SCHAF_R, 10, SCHAF_WACH if S0 + 100 <= f < STERN_ENDE + 8 else SCHAF_RUHT, schaf_farben,
                   spiegeln=True)

        # Hirte B am Stab
        bild.figur(B_X, 3, B_STEHT, B_FARBEN)
        if S0 + 26 <= f < STERN_ENDE + 4:                            # sieht den Stern
            rechts = f >= S0 + 96                                    # ist über ihn hinweggezogen
            bild.rechteck(B_X, 5, 4, 3, NACHTBLAU)
            bild.figur(B_X, 5, B_SCHAUT_R if rechts else B_SCHAUT_L, B_FARBEN)
            if S0 + 32 <= f < S0 + 92:                               # zeigt nach links oben
                bild.setze(B_X, 9, B_FARBEN["m"])
                bild.setze(B_X - 1, 8, B_FARBEN["m"])
                bild.setze(B_X - 2, 7, HAUT)

        # Hirte A: sitzt, stochert, steht auf und zeigt dem Stern nach
        bild.rechteck(A_X, 13, 5, 1, STAMM)
        auf, ab = S0 + 42, STERN_ENDE + 12                           # Beginn Aufstehen / Hinsetzen
        if auf + 6 <= f < ab:
            bild.figur(A_X, 5, A_STEHT, A_FARBEN)
            bild.rechteck(A_X + 3, 5, 4, 3, NACHTBLAU)
            bild.figur(A_X, 5, A_SCHAUT, A_FARBEN)
            if S0 + 62 <= f < STERN_ENDE - 4:                        # zeigt nach rechts oben
                bild.setze(A_X + 6, 9, A_FARBEN["m"])
                bild.setze(A_X + 7, 8, A_FARBEN["m"])
                bild.setze(A_X + 8, 7, HAUT)
        elif auf <= f < auf + 6 or ab <= f < ab + 6:                 # halb aufgerichtet
            stufe = (f - auf) // 3 if f < ab else 1 - (f - ab) // 3
            bild.figur(A_X, 7 - stufe, A_STEHT[:7 + stufe], A_FARBEN)
        elif STOCHERN[0] <= f < STOCHERN[1]:
            bild.figur(A_X, 7, A_STOCHERT, A_FARBEN)
        else:
            bild.figur(A_X, 7, A_SITZT, A_FARBEN)

        # Feuer: Scheite mit Glut, Flammen, Funken
        bild.rechteck(FEUER_X, 13, 7, 1, STAMM)
        for x in (FEUER_X + 1, FEUER_X + 3, FEUER_X + 5):
            bild.setze(x, 13, GLUT)
        if lodert:                                                   # höher: eine Zeile mehr
            bild.figur(FEUER_X, 6, flamme, FLAMME)
            bild.figur(FEUER_X, 12, flamme[5:], FLAMME)
        else:
            bild.figur(FEUER_X, 7, flamme, FLAMME)
        for start, x0, drift in FUNKEN:
            alter = (f - start) % RUNDE
            if alter < 24:
                bild.setze(x0 + drift[alter // 3], 6 - alter // 3, FUNKEN_FARBEN[alter // 6])

        stern_zeichnen(bild, f)
        liste.append(bild)
    return liste
