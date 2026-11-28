"""Nachtrodeln: beleuchtete Rodelbahn zwischen den Jahren. Fackeln stehen am Rand der Bahn und
flackern, drei Rodler mit Stirnlampen sausen nacheinander von rechts oben herab (der Lichtkegel läuft
auf dem Schnee voraus, der Schal flattert, Schnee stäubt), bremsen unten vor der Hütte, reißen die
Arme hoch, stehen auf, nehmen den Rodel hochkant unter den Arm und kehren ein: die Tür geht auf,
warmes Licht fällt auf den Schnee, der Rodler verschwindet als Schatten im Türlicht – 255 Bilder.

Jeder Rodler kommt von außerhalb ins Bild und verschwindet in der Hütte, bevor der nächste kommt
(alle 85 Bilder einer); Fackeln, Rauch und Sterne laufen in Takten, die in 255 aufgehen. Darum geht
die Runde ohne Sprung in sich über.

Anders als rodeln.py: Nacht ohne Mond, die Bahn fällt nach links, die Rodler liegen zurückgelehnt
auf dem Rodel (Füße voraus) und steigen nicht wieder hinauf, sondern kehren ein.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum steigt die Bahn in Stufen von sieben Spalten, auf jeder
Stufe steht an derselben Stelle eine Fackel (gleiche Spalten, der Schein nur in der eigenen Spalte),
die Hütte ist spiegelgleich aus Spaltenpaaren gebaut, die zweite Tanne ist eine Kopie der ersten,
die vier Sterne stehen in Spalten, die ohnehin eigen sind, immer nur ein Rodler im Bild, kein
Schneefall. Holz (Rodel, Hütte, Fackelstiele) nach der Braun-Regel sehr dunkel, warmes Licht
(Flammen, Fenster, Tür) nur gedämpft; am hellsten sind die Stirnlampen.
"""
from basis import B, BRAUN, HAUT, HELLBRAUN, NACHTBLAU, Bild, dimmen

NAME = "nachtrodeln"
TITEL = "Nachtrodeln im Fackelschein"

RUNDE = 255
KANTE = (95, 108, 160)                         # Bahn bei Nacht: Oberkante im Dunkeln
HANG = (34, 42, 80)                            # darunter sehr gedämpft (große Fläche)
SCHEIN = (140, 85, 35)                         # Fackelschein auf dem Schnee (warm, gedämpft)
SCHEIN_TIEF = (80, 50, 30)                     # … und eine Zeile darunter
LAMPE = (255, 250, 225)                        # Stirnlampe
KEGEL = (200, 205, 225)                        # ihr Lichtkegel auf dem Schnee
FLAMME = (220, 120, 0)                         # warmes Licht nur gedämpft
FLAMME_SPITZE = (190, 40, 0)
STIEL = HELLBRAUN
HOLZ = HELLBRAUN                               # Rodel
KUFE = (120, 120, 145)
HOSE = (80, 80, 95)
STERN = (255, 240, 200)
STERN_MATT = (128, 120, 100)
# Sterne: x, y, Phase, Periode (geht in 255 auf); einer zwischen Hütte und Tanne, die anderen über
# Fackeln (diese Spalten sind ohnehin eigen, dort kostet ein Stern am wenigsten)
STERNE = [(13, 1, 0, 51), (28, 3, 20, 85), (35, 0, 30, 51), (49, 1, 9, 85)]
TANNE = (0, 70, 28)
DACH = (150, 165, 215)                         # Schnee auf dem Hüttendach
WAND = HELLBRAUN                               # hebt sich vom Nachthimmel noch ab
TUER = BRAUN
FENSTER = (150, 85, 10)                        # warmes Licht, gedämpft
TUER_OFFEN = (200, 115, 20)                    # offene Tür: der helle Flur
TUERSCHEIN = (170, 100, 35)                    # ihr Licht auf dem Schnee
RAUCH = (60, 60, 70)

X_FLACH, STUFE = 24, 7                         # bis Spalte 24 flacher Auslauf, dann alle sieben Spalten eine Zeile höher
FACKELN = [21, 28, 35, 42, 49, 56]             # auf jeder Stufe an derselben Stelle
FLACKERN = "10110100101101001"                 # Flammenspitze je Dreiertakt (17 × 3 = 51 Bilder, geht in 255 auf)
TANNEN = [(14, 13), (60, 7)]                   # linke Spalte, Fuß; gleich geformt
TANNE_FORM = [".k.", ".t.", "ktk", ".t.", "ttt", "ttt", ".s."]       # k Schnee, t Grün, s Stamm
HUETTE_X = 1
TUER_X = HUETTE_X + 5                          # linke Spalte der Tür (zwei breit)
ABSTAND = 85                                   # alle 85 Bilder ein Rodler (drei je Runde)
X_START, X_BREMST, X_HALT = 65, 29, 12         # linke Spalte des Rodels: Start, ab hier bremsen, Halt
SITZT, STEHT = 8, 4                            # so lange bleibt er sitzen (und jubelt), so lange steht er auf dem Rodel
X_TUER = TUER_X - 1                            # so steht der Träger vor der Tür
TUER_VOR, DRIN, TUER_NACH = 5, 4, 4            # Tür geht vorher auf, er steht darin, sie bleibt noch offen

# Rodler: Helm, Jacke, Schal
RODLER = [((255, 0, 0), (0, 110, 255), (255, 210, 0)),
          ((255, 0, 160), (0, 190, 70), (0, 200, 255)),
          ((255, 210, 0), (200, 40, 255), (60, 255, 60))]

# Rodler (fährt nach links, zurückgelehnt, Füße voraus), 10 breit: m Helm, l Stirnlampe, h Gesicht,
# j Jacke, b Beine, s Schal, w Holz, r Kufe (vorn hochgebogen), x Schneestaub
FAHRT = [[".....mmm..", "....lhhm..", "..jjjjjjs.", "rbbbjjjj..", "rwwwwwwwwx", ".rrrrrrrr."],
         [".....mmm..", "....lhhms.", "..jjjjjj..", "rbbbjjjj..", "rwwwwwwww.", ".rrrrrrrrx"]]
# angekommen: der Schal hängt, die Arme fliegen hoch
RUHT = [[".....mmm..", "....lhhm..", "..jjjjjj..", "rbbbjjjjs.", "rwwwwwwww.", ".rrrrrrrr."],
        ["....jmmmj.", "....lhhm..", "...jjjjj..", "rbbbjjjjs.", "rwwwwwwww.", ".rrrrrrrr."]]
# steht auf
AUF = ["....mmm...", "...lhhm...", "....jjj...", "....jjj...", "rwwwbbbww.", ".rrrbbbrr."]
# trägt den Rodel hochkant unter dem Arm zur Hütte, 7 breit
TRAGEN = [[".mmm.rr", "lhhm.wr", ".jjjjwr", ".jjj.wr", ".bbb.wr", ".b.b..."],
          [".mmm.rr", "lhhm.wr", ".jjjjwr", ".jjj.wr", ".bbb.wr", "..b...."]]

# Hütte (Giebel zum Betrachter, spiegelgleich aus Spaltenpaaren), 12 breit: d Schnee auf dem Dach,
# o Holz, f Fenster, t Tür
HUETTE = [".....dd.....",
          "...ddoodd...",
          ".ddoooooodd.",
          "dooooooooood",
          ".oooooooooo.",
          ".ooffttffoo.",
          ".ooffttffoo.",
          ".oooottoooo."]


def hang_y(x):
    """Oberkante der Bahn: links der flache Auslauf, dann nach rechts oben gleichmäßig hinauf."""
    if x <= X_FLACH:
        return 13
    return 12 - (x - X_FLACH - 1) // STUFE


def auf_hang(bild, x0, zeilen, farben):
    """Zeichnet die Figur so, dass jede Spalte auf der Bahn aufsitzt (folgt dem Gefälle)."""
    for dx in range(len(zeilen[0])):
        x = x0 + dx
        boden = hang_y(x)
        for dy, zeile in enumerate(zeilen):
            if zeile[dx] != ".":
                bild.setze(x, boden - len(zeilen) + dy, farben[zeile[dx]])


def _abfahrt():
    """Linke Spalte des Rodels je Bild: den Hang hinab schneller werdend, im Auslauf ausgleiten.
    Dazu, ob er in diesem Bild bremst (Schnee stäubt vorn)."""
    x, v, weg = float(X_START), 1.3, []
    while round(x) > X_HALT:
        bremst = x <= X_BREMST
        weg.append((round(x), bremst and v > 0.9))
        v = max(0.5, v * 0.86) if bremst else min(2.3, v + 0.06)
        x -= v
    return weg


ABFAHRT = _abfahrt()
T_HALT = len(ABFAHRT)                          # ab hier steht der Rodel
T_AUF = T_HALT + SITZT                         # steht auf
T_GEHT = T_AUF + STEHT                         # nimmt den Rodel und geht los
X_GEHT = X_HALT + 3                            # linke Spalte des Trägers beim Losgehen
T_TUER = T_GEHT + (X_GEHT - X_TUER) * 2        # steht in der Tür (zwei Bilder je Spalte)
T_WEG = T_TUER + DRIN                          # ist drinnen
assert T_WEG + TUER_NACH < ABSTAND, T_WEG


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, STERN if (f + phase) % periode < periode * 0.6 else STERN_MATT)
        for x, fuss in TANNEN:                                       # Tannen hinter der Bahn
            bild.figur(x, fuss - len(TANNE_FORM), TANNE_FORM, {"k": KANTE, "t": TANNE, "s": STIEL})
        for x in range(B):                                           # die Bahn
            y0 = hang_y(x)
            bild.setze(x, y0, KANTE)
            for y in range(y0 + 1, 16):
                bild.setze(x, y, HANG)
        for k, x in enumerate(FACKELN):                              # Fackeln am Rand, Schein auf dem Schnee
            y0 = hang_y(x)
            bild.setze(x, y0, SCHEIN)
            bild.setze(x, y0 + 1, SCHEIN_TIEF)
            bild.rechteck(x, y0 - 2, 1, 2, STIEL)
            bild.setze(x, y0 - 3, FLAMME)
            if FLACKERN[(f // 3 + k * 5) % len(FLACKERN)] == "1":    # flackern: mal mit, mal ohne Spitze
                bild.setze(x, y0 - 4, FLAMME_SPITZE)
        # Hütte unten am Auslauf; die Tür steht offen, wenn einer einkehrt
        t = f % ABSTAND
        offen = T_TUER - TUER_VOR <= t < T_WEG + TUER_NACH
        bild.figur(HUETTE_X, 13 - len(HUETTE), HUETTE,
                   {"d": DACH, "o": WAND, "f": FENSTER, "t": TUER_OFFEN if offen else TUER})
        if offen:                                                    # warmes Licht fällt auf den Schnee
            bild.rechteck(TUER_X - 1, 13, 4, 1, SCHEIN)
            bild.rechteck(TUER_X, 13, 2, 1, TUERSCHEIN)
        rauch = (f // 5) % 3                                         # Rauch steigt über dem First auf und treibt ab
        bild.setze(TUER_X + 1 + rauch // 2, 4 - rauch, RAUCH)
        # der Rodler dieser Runde
        helm, jacke, schal = RODLER[f // ABSTAND]
        farben = {"m": helm, "l": LAMPE, "h": HAUT, "j": jacke, "b": HOSE, "s": schal,
                  "w": HOLZ, "r": KUFE, "x": KANTE}
        if t < T_GEHT:                                               # auf dem Rodel
            x, bremst = ABFAHRT[t] if t < T_HALT else (X_HALT, False)
            for dx in range(2, 7):                                   # Lichtkegel der Stirnlampe auf dem Schnee
                bild.setze(x - dx, hang_y(x - dx), KEGEL)
            if t < T_HALT:
                auf_hang(bild, x, FAHRT[(f // 2) % 2], {**farben, "x": None if bremst else KANTE})
                if bremst:                                           # Schnee stäubt vor den Kufen
                    bild.setze(x - 1, hang_y(x - 1) - 1 - f % 2, KANTE)
                    bild.setze(x - 2, hang_y(x - 2) - 2 + f % 2, KANTE)
            else:
                auf_hang(bild, x, RUHT[(t - T_HALT) // 2 % 2] if t < T_AUF else AUF, farben)
        elif t < T_WEG:                                              # trägt den Rodel zur Tür
            x = max(X_TUER, X_GEHT - (t - T_GEHT) // 2)
            if t < T_TUER:                                           # die Stirnlampe leuchtet ihm voraus
                for dx in range(2, 5):
                    bild.setze(x - dx, 13, KEGEL)
            if t >= T_TUER + DRIN // 2:                              # tritt ein: nur noch ein Schatten im Türlicht
                farben = {z: dimmen(farbe, 0.45) for z, farbe in farben.items()}
            bild.figur(x, 13 - 6, TRAGEN[(t - T_GEHT) // 2 % 2 if t < T_TUER else 0], farben)
        liste.append(bild)
    return liste
