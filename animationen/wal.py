"""Wal: Polarmeer zwischen zwei verschneiten Eisbergen in der türkisen Dämmerung des hohen Nordens.
Drei Möwen kreisen – je eine um die beiden Gipfel, die dritte langsam über der Stelle in der Mitte.
Dort kräuselt sich das Wasser, ein Wal taucht auf (Auge, helle Kehle, kleine Finne), bläst eine hohe
Fontäne, rollt mit rundem Rücken ab (die Finne wandert darüber), die Schwanzflosse bricht waagerecht
durchs Wasser, hebt sich hoch auf, winkt, Tropfen fallen, und versinkt senkrecht – Spritzer, Ringe
laufen über das Wasser, dann liegt das Meer wieder still. Die Runde geht ohne Sprung in sich über –
255 Bilder.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum waagerechte Bänder (Himmel, Dämmerung, Meer – alle
Spalten gleich), Eisberge in Stufen von zwei, drei gleichen Spalten, ein Wal mit flachem Rücken,
zwei Sterne in derselben Zeile, kein Schnee, drei Wellen (zwei davon in derselben Zeile – gleiche
Spalten kosten fast nichts). Anders als Eisbär (Nacht, Mond, Scholle) und Robbe (violette
Dämmerung, Blick unter das Eis): offenes Meer, türkiser Schein am Horizont. Alles, was sich
wiederholt (Sterne, Wellen, Möwen, Flügelschlag), hat eine Periode, die in 255 aufgeht; die dritte
Möwe ist so getaktet, dass sie vorn nur über dem ruhigen Meer fliegt und Fontäne und Schwanzflosse
nicht kreuzt.
"""
import math

from basis import B, Bild, dimmen

NAME = "wal"
TITEL = "Wal zwischen Eisbergen"

HIMMEL = (0, 4, 26)                            # oben: fast schwarz
DUNST = (0, 24, 34)                            # darunter drei Streifen: es dämmert türkis
SCHEIN = (0, 52, 52)
GLUT = (0, 98, 80)                             # über dem Horizont glimmt es am hellsten
HORIZONT = (0, 60, 130)                        # fernes Wasser
MEER = (0, 24, 78)                             # große Fläche: gedämpft
WELLE = (0, 95, 175)
GISCHT = (170, 215, 255)
EIS_KAPPE = (215, 232, 255)                    # Schnee auf jeder Stufe (nur eine Zeile, darum hell)
EIS_HELL = (105, 155, 228)                     # Eisberg: helle Seite (große Fläche, darum nicht weiß)
EIS = (42, 88, 180)                            # Schattenseite
EIS_FUSS = (22, 58, 132)                       # unterste Zeile über dem Wasser
EIS_TIEF = (8, 38, 98)                         # Spiegelung im Wasser
WAL = (80, 92, 126)                            # schiefergrau
WAL_HELL = (165, 185, 220)                     # nasser Rücken glänzt
AUGE = (0, 0, 0)
KEHLE = (170, 180, 200)                        # helle Kehle am Wasserspiegel
WASSER = (235, 245, 255)                       # Fontäne
TROPFEN = (110, 185, 255)
MOEWE = (255, 255, 255)
MOEWE_FERN = (130, 140, 165)                   # auf der hinteren Hälfte des Kreises
STERN = (255, 240, 200)
STERNE = [(18, 0, 0, 51), (44, 0, 30, 85)]                          # x, y, Phase, Periode (teilt 255)

HORIZONT_Y = 9                                 # oberste Zeile des Meers
WASSER_Y = 12                                  # hier taucht der Wal auf (Zeilen darüber sind Luft)

# Eisberge: (Spalte von, bis, Oberkante, helle Seite?), Fuß (erste Wasserzeile)
BERG_LINKS = ([(0, 1, 5, 1), (2, 3, 3, 1), (4, 5, 1, 1), (6, 7, 2, 0), (8, 9, 5, 0), (10, 12, 8, 1), (13, 14, 10, 0)], 13)
BERG_RECHTS = ([(50, 51, 8, 1), (52, 53, 6, 1), (54, 56, 3, 1), (57, 58, 4, 0), (59, 61, 6, 0), (62, 63, 7, 0)], 11)

# Wal (Blick nach links), 28 breit: w Haut, h nasser Glanz, a Auge, k helle Kehle
WAL_OBEN = ["......hhhhhh................",
            "...hhhwwwwwwhhhhh....h......",
            ".hhwwwwwwwwwwwwwwhhhhwh.....",
            "hwwwwwwwwwwwwwwwwwwwwwwhhh..",
            "hwawwwwwwwwwwwwwwwwwwwwwwwhh",
            "kkkkkkwwwwwwwwwwwwwwwwwwwwww"]
# rollt ab: runder Rücken, die Finne wandert darüber nach vorn
WAL_BUCKEL = ["......hhhhhh........",
              "...hhhwwwwwwhhh.....",
              ".hhwwwwwwwwwwwwhh...",
              "hwwwwwwwwwwwwwwwwhh.",
              "wwwwwwwwwwwwwwwwwwwh"]
WAL_BOGEN = ["...hhhhhh....",
             ".hhwwwwwwhh..",
             "hwwwwwwwwwwh."]
# Schwanzflosse, 13 breit: bricht waagerecht durchs Wasser (T), dann heben sich die Spitzen (V, Y)
FLUKE_T = ["hhhhhh.hhhhhh",
           "wwwwwwwwwwwww",
           "..wwwwwwwww..",
           "....wwwww....",
           ".....www.....",
           ".....www.....",
           "....wwwww....",
           "....wwwww...."]
FLUKE_V = ["hhh.......hhh",
           "wwwhhh.hhhwww",
           "wwwwwwwwwwwww",
           "..wwwwwwwww..",
           "....wwwww....",
           ".....www.....",
           ".....www.....",
           "....wwwww....",
           "....wwwww...."]
FLUKE_Y = ["hh.........hh",
           "wwhh.....hhww",
           "wwwwhh.hhwwww",
           ".wwwwwwwwwww.",
           "...wwwwwww...",
           ".....www.....",
           ".....www.....",
           "....wwwww....",
           "....wwwww....",
           "....wwwww...."]
WAL_FARBEN = {"w": WAL, "h": WAL_HELL, "a": AUGE, "k": KEHLE}

# Fontäne, 9 breit, wächst von unten: s Strahl (weiß), t Tropfen und Rand (hellblau)
FONTAENE = [[".........", ".........", ".........", ".........", "....s....", "....s...."],
            [".........", ".........", "....s....", "....s....", "....s....", "....s...."],
            ["....s....", "...sss...", "...sss...", "....s....", "....s....", "....s...."],
            [".ss...ss.", "s..sss..s", "t..sss..t", "....s....", "...tst...", "....s...."],
            [".ss...ss.", "s..sss..s", "...sss...", "t..tst..t", "....s....", "...tst..."],
            [".........", "s.......s", "t..sss..t", "t...s...t", "....s....", "........."],
            [".........", ".........", "t.......t", "t...s...t", "t.......t", "........."],
            [".........", ".........", ".........", ".........", "t.......t", "t.......t"]]
FONT_FARBEN = {"s": WASSER, "t": TROPFEN}

# Ablauf (Bildnummern)
KRAEUSELN, AUF, OBEN = 18, 34, 54              # Wasser kräuselt sich, Wal steigt, ist oben
BLAEST, BLAEST_ENDE = 62, 110
ROLLT, BUCKEL, BOGEN, WEG = 114, 122, 136, 150 # Kopf taucht ab, runder Rücken, nur noch ein Bogen, weg
FLUKE_AUF, FLUKE_OBEN, FLUKE_AB, FLUKE_WEG = 146, 164, 186, 206
RINGE_ENDE = 236
WAL_X = 19                                     # linke Spalte des aufgetauchten Wals
BLASLOCH_X = WAL_X + 8
FLUKE_X = 25

# Flügelschlag der Möwen, 17 Bilder (teilt 255): 0 gleiten, 1 Flügel oben, 2 unten
SCHLAG = [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 2, 2, 0, 0]
# Wellen: x am Anfang, Zeile, Breite, Runden je Umlauf (ziehen nach links); gleiche Zeile = billig
WELLEN = [(20, 11, 2, 1), (8, 14, 3, 2), (40, 14, 3, 2)]


def gleiten(f, f0, f1, a, b):
    """Wert zwischen a (bei f0) und b (bei f1), davor und danach fest."""
    t = min(1.0, max(0.0, (f - f0) / (f1 - f0)))
    return a + (b - a) * t


def eisberg(bild, berg):
    """Stufen mit Schneekappe, heller und dunkler Seite; im Wasser spiegelt er sich zwei Zeilen tief."""
    stufen, fuss = berg
    for von, bis, oben, hell in stufen:
        breite = bis - von + 1
        bild.rechteck(von, oben, breite, fuss - oben, EIS_HELL if hell else EIS)
        bild.rechteck(von, oben, breite, 1, EIS_KAPPE)
        bild.rechteck(von, fuss - 1, breite, 1, EIS_FUSS)
        bild.rechteck(von, fuss, breite, 2, EIS_TIEF)


def moewe(bild, f, cx, cy, rx, ry, periode, phase, vorn):
    """Möwe kreist auf einer liegenden Ellipse; die untere Hälfte ist vorn (weiß, fünf breit), die
    obere hinten (grau, drei breit). Gezeichnet wird nur die verlangte Hälfte."""
    w = 2 * math.pi * ((f + phase) % periode) / periode
    if (math.sin(w) >= 0) != vorn:
        return
    x, y = round(cx + rx * math.cos(w)), round(cy + ry * math.sin(w))
    schlag = SCHLAG[(f + phase) % 17]
    if vorn:
        if schlag == 1:
            punkte = [(-2, -1), (-1, 0), (0, 1), (1, 0), (2, -1)]
        elif schlag == 2:
            punkte = [(-2, 1), (-1, 0), (0, 0), (1, 0), (2, 1)]
        else:
            punkte = [(-2, 0), (-1, 0), (0, 1), (1, 0), (2, 0)]
        farbe = MOEWE
    else:
        dy = {0: 0, 1: -1, 2: 1}[schlag]
        punkte = [(-1, dy), (0, 0), (1, dy)]
        farbe = MOEWE_FERN
    for dx, dy in punkte:
        bild.setze(x + dx, y + dy, farbe)


def moewen(bild, f, vorn):
    moewe(bild, f, 11, 4, 8, 2.5, 85, 50, vorn)                      # um den linken Eisberg
    moewe(bild, f, 50, 4.5, 9, 2.5, 51, 16, vorn)                    # um den rechten
    moewe(bild, f, 32, 2, 14, 2, 255, 49, vorn)                      # langsam über der Stelle, wo der Wal auftaucht


def aus_dem_wasser(bild, f, x0, zeilen, tief=0):
    """Zeichnet die Figur über dem Wasserspiegel; `tief` Zeilen stecken noch im Wasser. Wo sie aus
    dem Wasser ragt, schäumt es links und rechts."""
    sichtbar = zeilen[:len(zeilen) - tief] if tief > 0 else zeilen
    if not sichtbar:
        return
    bild.figur(x0, WASSER_Y - len(sichtbar), sichtbar, WAL_FARBEN)
    unten = sichtbar[-1]
    links = len(unten) - len(unten.lstrip("."))
    rechts = len(unten.rstrip(".")) - 1
    k = (f // 3) % 2
    bild.setze(x0 + links - 1 - k, WASSER_Y, GISCHT)
    bild.setze(x0 + rechts + 1 + k, WASSER_Y, GISCHT)


def hintergrund(bild, f):
    bild.rechteck(0, 6, B, 1, DUNST)
    bild.rechteck(0, 7, B, 1, SCHEIN)
    bild.rechteck(0, 8, B, 1, GLUT)
    bild.rechteck(0, HORIZONT_Y, B, 1, HORIZONT)
    bild.rechteck(0, HORIZONT_Y + 1, B, 16 - HORIZONT_Y - 1, MEER)
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    for x0, y, breite, runden in WELLEN:
        bild.rechteck(round(x0 - f * runden * B / 255) % B, y, breite, 1, WELLE)


def finne(bild, x0, zeilen, spalte):
    """Die Rückenfinne sitzt bei `spalte` auf dem runden Rücken (zwei Pixel breit)."""
    oben = min(next(i for i, z in enumerate(zeilen) if z[c] != ".") for c in (spalte, spalte + 1))
    y = WASSER_Y - len(zeilen) + oben - 1
    bild.rechteck(x0 + spalte, y, 2, 1, WAL_HELL)


def wal(bild, f):
    if KRAEUSELN <= f < AUF:                                         # das Wasser kräuselt sich
        n = (f - KRAEUSELN) // 4
        for k in range(n + 1):
            bild.setze(WAL_X + 13 - 2 * k - (f // 2) % 2, WASSER_Y, WELLE)
            bild.setze(WAL_X + 14 + 2 * k + (f // 2) % 2, WASSER_Y, WELLE)
    elif f < ROLLT:                                                  # steigt auf und liegt oben
        x = round(gleiten(f, AUF, OBEN, WAL_X + 3, WAL_X))
        aus_dem_wasser(bild, f, x, WAL_OBEN, round(gleiten(f, AUF, OBEN, 6, 0)))
    elif f < BUCKEL:                                                 # der Kopf taucht ab
        aus_dem_wasser(bild, f, WAL_X - (f - ROLLT) // 4, WAL_OBEN, 1 + (f - ROLLT) // 4)
    elif f < BOGEN:                                                  # runder Rücken, die Finne wandert darüber
        x = round(gleiten(f, BUCKEL, BOGEN, WAL_X + 2, WAL_X - 1))
        tief = round(gleiten(f, BOGEN - 6, BOGEN, 0, 1))
        aus_dem_wasser(bild, f, x, WAL_BUCKEL, tief)
        finne(bild, x, WAL_BUCKEL, round(gleiten(f, BUCKEL, BOGEN, 15, 3)))
    elif f < WEG:                                                    # der Bogen versinkt
        x = round(gleiten(f, BOGEN, WEG, WAL_X + 2, WAL_X))
        aus_dem_wasser(bild, f, x, WAL_BOGEN, round(gleiten(f, BOGEN + 2, WEG, 0, 3)))
    if BLAEST <= f < BLAEST_ENDE:                                    # Fontäne
        t = f - BLAEST
        ende = BLAEST_ENDE - f
        if t < 6:
            stufe = t // 2
        elif ende <= 9:
            stufe = 7 - (ende - 1) // 3
        else:
            stufe = 3 + (t // 3) % 2
        bild.figur(BLASLOCH_X - 4, 0, FONTAENE[stufe], FONT_FARBEN)
    if FLUKE_AUF <= f < FLUKE_WEG:                                   # Schwanzflosse
        if f < FLUKE_AUF + 12:                                       # bricht waagerecht durchs Wasser
            figur, tief = FLUKE_T, round(gleiten(f, FLUKE_AUF, FLUKE_AUF + 12, 7, 2))
        elif f < FLUKE_OBEN - 2:                                     # die Spitzen heben sich
            figur, tief = FLUKE_V, 2 if f < FLUKE_AUF + 15 else 1
        elif f < FLUKE_AB:
            figur, tief = FLUKE_Y, 1 if f < FLUKE_OBEN + 2 else 0
            if (f - FLUKE_OBEN) % 11 >= 8 and f > FLUKE_OBEN + 2:    # winkt
                figur, tief = FLUKE_V, -1
        else:                                                        # versinkt senkrecht
            figur, tief = FLUKE_Y, round(gleiten(f, FLUKE_AB, FLUKE_WEG, 0, 10))
        if tief < 0:
            bild.figur(FLUKE_X, WASSER_Y - len(figur) + tief, figur, WAL_FARBEN)
            aus_dem_wasser(bild, f, FLUKE_X, ["....wwwww...."], 0)
        else:
            aus_dem_wasser(bild, f, FLUKE_X, figur, tief)
        if FLUKE_AUF + 12 <= f < FLUKE_AB + 6:                       # Tropfen fallen von den Spitzen
            t = (f - FLUKE_AUF) % 12
            if t < 7:
                bild.setze(FLUKE_X, WASSER_Y - 7 + t, TROPFEN)
                bild.setze(FLUKE_X + 12, WASSER_Y - 7 + t, TROPFEN)
    if FLUKE_WEG <= f < RINGE_ENDE:                                  # Ringe laufen auseinander
        t = f - FLUKE_WEG
        r = 1 + t // 2
        farbe = GISCHT if t < 10 else (WELLE if t < 22 else dimmen(WELLE, 0.6))
        mitte = FLUKE_X + 6
        bild.rechteck(mitte - r - 1, WASSER_Y, 2, 1, farbe)
        bild.rechteck(mitte + r, WASSER_Y, 2, 1, farbe)
        if t < 8:                                                    # Spritzer
            for vx in (-0.6, 0.6):
                y = WASSER_Y - 1 - 1.4 * t + 0.2 * t * t
                if y < WASSER_Y:
                    bild.setze(mitte + vx * t, y, TROPFEN)


def bild_nr(f):
    bild = Bild(HIMMEL)
    hintergrund(bild, f)
    moewen(bild, f, vorn=False)                                      # hintere Hälfte: hinter Eisbergen und Wal
    eisberg(bild, BERG_RECHTS)                                       # der rechte liegt weiter hinten
    wal(bild, f)
    eisberg(bild, BERG_LINKS)
    moewen(bild, f, vorn=True)
    return bild


def bilder():
    return [bild_nr(f) for f in range(255)]
