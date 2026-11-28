"""Dorfbäckerei am frühen Morgen: Das verschneite Dorf liegt noch dunkel, nur die Laterne am Weg
brennt und die goldene Brezel am Ausleger glimmt. In der Backstube flackert die Lampe auf, das Licht
geht an. Der Bäcker (weiße Mütze, rotes Halstuch) legt zwei Brezeln und einen Hefezopf ins
Schaufenster, öffnet die Tür und winkt der ersten Kundin; Duftkringel steigen hinaus in die kalte
Luft. Die Frau mit Kopftuch und Milchkanne geht hinein, der Bäcker holt den Zopf aus dem Fenster,
sie geht mit der Tüte heim. Dann kommt ein Kind mit Bommelmütze und kleiner Kanne und trägt eine
Brezel stolz vor sich her nach Hause. Ist alles verkauft, winkt der Bäcker ihm nach, schließt die
Tür und löscht das Licht; die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein Haus von der Traufseite aus gleichen Spalten
(gerades Schneedach, glatte Wand, Fenster ohne Sprossen), zwei gleiche Brezeln im gleichen Abstand
(die zweite ist eine Kopie), Figuren drei Spalten breit, kein Schneefall. Gemessen: das
Brezelschild kostet rund 9,7 KB, die Laterne 7,8 KB (davon der Lichtfleck 2 KB), ein Stern 1,7 bis
1,9 KB, das verschneite Sims genau in Fensterbreite 0,3 KB (eine Spalte breiter wären es 2,3 KB).
Die Sterne funkeln in Takten, die in 255 aufgehen; alles andere hängt am Ablauf. Kein Text.
"""
from basis import B, BLAU, GELB, HAUT, NACHTBLAU, ROT, WEISS, Bild

NAME = "baeckerei"
TITEL = "Die Dorfbäckerei öffnet"

KANTE = (215, 225, 250)                        # Schneekante am Boden
BODEN = (78, 90, 140)                          # darunter gedämpft
DACHSCHNEE = (150, 160, 200)
TRAUFE = (120, 28, 22)                         # Dachkante
WAND = (30, 33, 52)                            # Hauswand: kühl und dunkel
DUNKEL = (10, 12, 44)                          # Fenster ohne Licht
GLIMMT = (45, 22, 0)                           # Licht geht an: Zwischenstufe
WARM = (100, 52, 0)                            # Backstube im Lampenlicht (große Fläche, gedämpft)
LAMPE = (255, 235, 150)
SCHEIN = (255, 215, 130)                       # Lichtschein auf dem Schnee
TUER = (70, 28, 0)                             # Holztür
OFFEN = (200, 115, 10)                         # offene Tür: heller als das Fenster
BREZEL = (255, 130, 0)
ZOPF = (255, 190, 40)
ZOPF_KERBE = (200, 80, 0)
SCHILD_AUS = (110, 60, 0)                      # Brezel am Ausleger, solange das Haus dunkel ist
SCHILD_AN = (255, 180, 0)
EISEN = (90, 90, 100)
JACKE_B = (235, 235, 255)                      # Bäckerjacke
HOSE_B = (120, 126, 160)
AUGE = (50, 25, 10)
KANNE = (150, 155, 185)
DECKEL = (220, 225, 245)
TUETE = (255, 215, 110)
STIEFEL = (110, 50, 0)                         # dunkler verschwänden die Füße vor der Nacht
STRUMPF = (150, 150, 175)
DUFT = [(255, 220, 160), (160, 125, 85), (85, 62, 40)]              # frisch, verweht, fast fort
STERN = (255, 240, 200)
STERNE = [(62, 1, 0, 51), (4, 1, 20, 85)]      # x, y, Phase, Periode (teilen 255)
MAST = (60, 60, 75)                            # Laterne am Weg
LATERNE_LICHT = (255, 190, 60)
LATERNE_X = 56

# Haus: Wand von H0 bis H1, Dach eine Spalte weiter; Fenster F0 bis F1 (Zeilen 5 bis 11), Tür T0 bis T1
H0, H1 = 8, 45
F0, F1, F_OBEN, F_UNTEN = 10, 31, 5, 11
T0, T1, T_OBEN = 35, 40, 6
LAMPE_X = 20

BREZEL_FORM = [".o.o.", "o.o.o", "o.o.o", ".ooo."]
ZOPF_FORM = [".oooooo.", "okookook", ".oooooo."]
# Bäcker im Fenster (Blick nach links), Zeilen 5 bis 11: w Mütze, h Gesicht, a Auge, r Halstuch, j Jacke
BAECKER = ["www", "www", "ahh", "hhh", "rrr", "jjj", "jjj"]
BAECKER_R = ["www", "www", "hha", "hhh", "rrr", "jjj", "jjj"]       # geht nach rechts
# … und in der Tür (Blick nach rechts), Zeilen 6 bis 13: s Schürze, b Hose
IN_TUER = ["www", "www", "hha", "rrr", "jjj", "sss", "sss", "b.b"]
B_FARBEN = {"w": WEISS, "h": HAUT, "a": AUGE, "r": ROT, "j": JACKE_B, "s": WEISS, "b": HOSE_B}
# Kundin mit Kopftuch und Milchkanne (Blick nach links), Zeilen 6 bis 13: m Tuch, j Mantel, k Kanne,
# l Deckel, t Tüte; auf dem Heimweg (wird gespiegelt) mit der Tüte in der anderen Hand
FRAU = [["...mmm", "...mmm", "...ahm", ".jjjjj", "ll.jjj", "kk.jjj", "kk.jjj", "...b.b"],
        ["...mmm", "...mmm", "...ahm", ".jjjjj", "ll.jjj", "kk.jjj", "kk.jjj", "....b."]]
FRAU_HEIM = [["...mmm..", "...mmm..", "...ahm..", ".jjjjj..", "ll.jjjtt", "kk.jjjtt", "kk.jjj..", "...b.b.."],
             ["...mmm..", "...mmm..", "...ahm..", ".jjjjj..", "ll.jjjtt", "kk.jjjtt", "kk.jjj..", "....b..."]]
# Kind mit Bommelmütze und kleiner Kanne, Zeilen 7 bis 13; heim trägt es die Brezel stolz vor sich her
KIND = [["", ".....w", "...mmm", "...ahh", ".jjjjj", "ll.jjj", "kk.bbb", "...b.b"],
        ["", ".....w", "...mmm", "...ahh", ".jjjjj", "ll.jjj", "kk.bbb", "....b."]]
KIND_HEIM = [["", "........w...", ".o.o..mmm...", "o.o.o.ahh...", "o.o.ojjjjj..", ".ooo..jjj.ll", "......bbb.kk",
              "......b.b..."],
             ["", "........w...", ".o.o..mmm...", "o.o.o.ahh...", "o.o.ojjjjj..", ".ooo..jjj.ll", "......bbb.kk",
              ".......b...."]]
KUNDEN = [  # Kopfbedeckung, Jacke, Beine, kommt ins Bild, geht hinein, kommt heraus, Figur, Figur heim, Rumpf ab Spalte
    (ROT, (0, 170, 60), STIEFEL, 64, 104, 124, FRAU, FRAU_HEIM, 2),
    (GELB, BLAU, STRUMPF, 127, 167, 190, KIND, KIND_HEIM, 3),
]
TEMPO = 0.8
AN_TUER = 37                                   # hier steht der Rumpf des Kunden vor der Tür

# Ablauf
T_LAMPE, T_GLIMMT, T_AN = 3, 6, 8              # Licht geht an (die Lampe flackert einmal)
T_TUER_AUF, T_TUER_ZU = 74, 234
T_GLIMMT2, T_LAMPE2, T_AUS = 239, 241, 243     # Licht geht aus
TUER_STEHT = [(78, 93, 81, 91), (214, 233, 218, 230)]               # Bäcker in der Tür: von, bis, winkt von, bis
# Bäcker im Fenster: (Bild, linke Spalte, wie tief gebückt, trägt); rechts von Spalte 32 ist er fort
WEG = [(0, 38, 0, None), (10, 38, 0, "B"), (31, 17, 0, "B"), (32, 17, 0, None), (34, 17, 0, None),
       (40, 23, 0, None), (43, 23, 6, None), (45, 23, 6, "B"), (48, 23, 0, "B"), (50, 23, 0, None),
       (52, 23, 0, None), (54, 25, 0, None), (57, 25, 6, None), (59, 25, 6, "Z"), (62, 25, 0, "Z"),
       (64, 25, 0, None), (66, 25, 0, None), (73, 32, 0, None),
       (104, 32, 0, None), (111, 25, 0, None), (113, 25, 0, "Z"), (122, 34, 0, "Z"), (123, 38, 0, None),
       (167, 32, 0, None), (176, 23, 0, None), (178, 23, 0, "B"), (184, 17, 0, "B"), (185, 17, 0, "B"),
       (188, 17, 6, "B"), (189, 38, 0, None), (255, 38, 0, None)]
# Ware im Fenster: Art, linke Spalte, liegt von … bis
WARE = [("B", 11, 32, 182), ("B", 17, 50, 178), ("Z", 23, 64, 113)]
DUFT_TAKT, DUFT_DAUER = 15, 36


def baecker(f):
    """→ (linke Spalte, gebückt um … Zeilen, trägt None/"B"/"Z", geht nach rechts?)."""
    for (f0, x0, t0, traegt), (f1, x1, t1, _) in zip(WEG, WEG[1:]):
        if f0 <= f < f1:
            a = (f - f0) / (f1 - f0)
            return round(x0 + (x1 - x0) * a), round(t0 + (t1 - t0) * a), traegt, x1 > x0
    return 38, 0, None, False


def im_fenster(bild, x0, y0, zeilen, farben):
    """Zeichnet nur, was hinter der Scheibe liegt."""
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != "." and F0 <= x0 + dx <= F1 and F_OBEN <= y0 + dy <= F_UNTEN:
                bild.setze(x0 + dx, y0 + dy, farben[c])


def ware(bild, art, x, y):
    if art == "B":
        im_fenster(bild, x, y, BREZEL_FORM, {"o": BREZEL})
    else:
        im_fenster(bild, x, y + 1, ZOPF_FORM, {"o": ZOPF, "k": ZOPF_KERBE})


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        licht = 2 if T_AN <= f < T_GLIMMT2 else 1 if T_GLIMMT <= f < T_LAMPE2 else 0
        lampe = T_LAMPE <= f < T_AUS and f != T_LAMPE + 1
        for x, y, phase, periode in STERNE:                          # zwei Sterne, funkeln langsam
            bild.setze(x, y, STERN if (f + phase) % periode < periode * 0.66 else (130, 120, 100))
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, BODEN)
        # Haus
        bild.rechteck(H0 - 1, 1, H1 - H0 + 3, 2, DACHSCHNEE)
        bild.rechteck(H0 - 1, 3, H1 - H0 + 3, 1, TRAUFE)
        bild.rechteck(H0, 4, H1 - H0 + 1, 10, WAND)
        bild.rechteck(F0, F_OBEN, F1 - F0 + 1, F_UNTEN - F_OBEN + 1, (DUNKEL, GLIMMT, WARM)[licht])
        if lampe:
            bild.rechteck(LAMPE_X, F_OBEN, 2, 1, LAMPE)
        bild.rechteck(F0, F_UNTEN + 1, F1 - F0 + 1, 1, DACHSCHNEE)         # verschneites Fenstersims
        if licht == 2:
            bild.rechteck(F0, 14, F1 - F0 + 1, 1, SCHEIN)
        # Laterne am Weg: Schneehaube, Licht, Mast, Lichtfleck im Schnee
        bild.rechteck(LATERNE_X - 1, 3, 3, 1, KANTE)
        bild.rechteck(LATERNE_X - 1, 4, 3, 2, LATERNE_LICHT)
        bild.rechteck(LATERNE_X, 6, 1, 8, MAST)
        bild.rechteck(LATERNE_X - 1, 14, 3, 1, SCHEIN)
        # Brezel am Ausleger links: leuchtet, sobald Licht brennt
        bild.rechteck(2, 4, 6, 1, EISEN)
        bild.setze(3, 5, EISEN)
        bild.figur(1, 6, BREZEL_FORM, {"o": SCHILD_AN if licht == 2 else SCHILD_AUS})
        # Tür: geht als heller Spalt auf
        bild.rechteck(T0, T_OBEN, T1 - T0 + 1, 14 - T_OBEN, TUER)
        spalt = max(0, min(6, (f - T_TUER_AUF) * 2, (T_TUER_ZU + 3 - f) * 2))
        if spalt:
            bild.rechteck(T0, T_OBEN, spalt, 14 - T_OBEN, OFFEN)
            bild.rechteck(T0, 14, spalt, 1, SCHEIN)
        for von, bis, winkt_von, winkt_bis in TUER_STEHT:
            if von <= f < bis:
                bild.figur(T0 + 1, T_OBEN, IN_TUER, B_FARBEN)
                if winkt_von <= f < winkt_bis:
                    hoch = (f // 3) % 2
                    bild.setze(T0 + 4, 9 - hoch, JACKE_B)
                    bild.setze(T0 + 5, 8 - hoch, HAUT)
        # Bäcker und Ware im Fenster
        if licht:
            bx, tief, traegt, rechts = baecker(f)
            im_fenster(bild, bx, F_OBEN + tief, BAECKER_R if rechts else BAECKER, B_FARBEN)
            for art, x, von, bis in WARE:
                if von <= f < bis:
                    ware(bild, art, x, 8)
            if traegt == "B":
                ware(bild, "B", bx - 6, 7 + tief)
                im_fenster(bild, bx - 1, 9 + tief, ["j"], B_FARBEN)
            elif traegt == "Z":
                ware(bild, "Z", bx - 2, 7 + tief)
        # Duftkringel steigen aus der offenen Tür nach rechts oben
        for start in range(T_TUER_AUF + 3, T_TUER_ZU - DUFT_DAUER, DUFT_TAKT):
            t = f - start
            if 0 <= t < DUFT_DAUER:
                x, y, w = 41 + t // 3, 6 - t // 6, (t // 3) % 2
                farbe = DUFT[0 if t < 14 else 1 if t < 28 else 2]
                for k in range(4):
                    bild.setze(x + (k + w) % 2, y + k, farbe)
        # Kunden
        for kopf, jacke, beine, kommt, hinein, heraus, figur, figur_heim, rumpf in KUNDEN:
            farben = {"m": kopf, "w": WEISS, "h": HAUT, "a": AUGE, "j": jacke, "k": KANNE, "l": DECKEL,
                      "t": TUETE, "b": beine, "o": BREZEL}
            if kommt <= f < hinein:
                x = max(AN_TUER, round(B + 3 - (f - kommt) * TEMPO))
                bild.figur(x - 3, 6, figur[(f // 3) % 2 if x > AN_TUER else 0], farben)
            elif f >= heraus:
                x = round(AN_TUER + (f - heraus) * TEMPO)
                if x - rumpf < B:
                    bild.figur(x - rumpf, 6, figur_heim[(f // 3) % 2], farben, spiegeln=True)
        liste.append(bild)
    return liste
