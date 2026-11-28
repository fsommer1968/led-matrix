"""Robbe: Packeis im hohen Norden, von der Seite im Schnitt gesehen – oben das Eis in der
Dämmerung (tiefe Sonne, ferner Eisberg, drei Sterne), darunter das dunkle Meer. Robbenbaby und
Mutter schlafen Nase an Nase; die Mutter wacht auf, robbt zur Eiskante und gleitet zum Fischen ins
Meer. Das Kleine schaut ihr nach, rollt sich auf den Rücken und strampelt, robbt zum Eisloch und
rollt sich noch einmal. Unter dem Eis zieht ein Fisch vorbei: Das Baby beugt sich über den Rand,
taucht kopfüber hinein und jagt ihm unter dem Eis nach – der Fisch entwischt. Dann schaut sein Kopf
aus dem Eisloch, links, geradeaus, duckt sich kurz; unter dem Eis kommt die Mutter herangeschwommen
und taucht neben ihm auf, Nase an Nase (ein Herz steigt auf). Sie zieht sich aufs Eis und robbt
heim, das Kleine hinterher, schüttelt sich, und beide legen sich wieder schlafen. Die Runde geht
ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum waagerechte Bänder (Himmel, Eis, Meer – alle Spalten
gleich), drei Sterne, kein Schnee, Wellen nur als einzelne Punkte im Loch und im offenen Meer.
Anders als beim Eisbären (Nacht, Mond, eine Scholle mitten im Meer): Dämmerung, Eisdecke mit Loch
und der Blick unter das Eis. Alles, was sich wiederholt (Sterne, Welle, Atem), hat eine Periode,
die in 255 aufgeht.
"""
from basis import Bild, dimmen

NAME = "robbe"
TITEL = "Robbenbaby am Eisloch"

HIMMEL = (8, 0, 34)                            # oben: tiefes Violettblau
DUNST = (34, 0, 52)                            # darunter ein violetter Streifen
GLUT = (80, 14, 40)                            # über dem Horizont glimmt es rötlich
SONNE = (255, 110, 0)
EISBERG = (30, 60, 120)
EIS_KANTE = (100, 155, 230)                    # Oberkante, bläulich (die Robben sind heller)
EIS = (34, 76, 150)
EIS_TIEF = (16, 46, 104)
LOCHWAND = (16, 46, 104)                       # Rückwand des Eislochs
MEER = (0, 22, 64)                             # große Fläche: gedämpft
LICHT = (0, 60, 130)                           # Wasserspiegel
WELLE = (0, 120, 200)
FELL = (255, 250, 235)                         # Baby: weiß
FLOSSE = (150, 160, 190)
GRAU = (132, 140, 164)                         # Mutter: silbergrau, kühl (deutlich dunkler als das Baby)
FLECK = (62, 68, 92)
AUGE = (0, 0, 0)
STERN = (255, 240, 200)
FISCH = (255, 150, 0)                          # kleiner Fisch unter dem Eis
TROPFEN = (170, 215, 255)
TAUCHT_B = (120, 140, 180)                     # Baby unter dem Eis
TAUCHT_M = (80, 96, 135)                       # Mutter unter dem Eis
HERZ = (255, 0, 110)

EIS_Y, WASSER_Y = 9, 10                        # Oberkante des Eises, Wasserspiegel in Loch und Meer
LOCH_L, LOCH_R = 8, 19                         # Eisloch (Spalten)
RAND = 54                                      # letzte Eisspalte, rechts davon offenes Meer
M_HEIM, B_HEIM = 38, 28                        # Schlafplätze (linke Spalte der Figur)

# Mutter (Blick nach rechts), 16 breit: g Fell, d Fleck/Flosse/Nase, t Schwanzflosse, a Auge
M_SCHLAEFT = ["....ggggggg.....", "..ggggdgggggggg.", "tgggggggggggdggd", "tt.ggggggddggggg"]
M_LIEGT = ["...........ggg..", "....gggggggagd..", "..ggggdgggggggg.", "tggggggggggggg..", "tt.ggggggddgg..."]
M_WACH = ["...........ggg..", "...........gagd.", "...........ggg..", "....ggggggggg...", "..ggggdgggggg...",
          "tggggggggggggg..", "tt.gggggggdddd.."]
M_BUCKEL = ["......gggg......", "....ggggggg.ggg.", "...gggdgggggagd.", "..gggggggggggg..", ".tgggggggggggg..",
            ".tt.gggggddgg..."]
M_VORN = [".......ggg......", "......gagag.....", "......ggdgg.....", ".....ggggggg....", "...ggggggggggg..",
          "..ggggggggggggg.", "..ddgggggggggdd."]                              # dreht sich um: schaut uns kurz an
M_KOPF = [".ggg.", ".gagd", "gggg.", "gggg.", "gggg."]
M_TAUCHT = [["tt..ssssss....", ".ssssssssssas.", "..ssssssssssss", "....ssssss...."],
            ["....ssssss....", ".ssssssssssas.", "tt.sssssssssss", "....ssssss...."]]
M_FARBEN = {"g": GRAU, "d": FLECK, "t": FLECK, "a": AUGE, "s": TAUCHT_M}

# Baby (Blick nach rechts), 10 breit; das Gesicht schaut uns an – zwei Augen und die Nase im weißen
# Fell: w Fell, f Flosse (und geschlossene Augen), a Auge und Nase
B_SCHLAEFT = [".wwwwwwww.", "wwwwwfwfww", "fwwwwwwaww"]
B_LIEGT = [".....wwwww", ".wwwwwawaw", "wwwwwwwaww", "fwwwwfwww."]
B_WACH = [".....wwwww", ".....wawaw", "..wwwwwaww", ".wwwwwwww.", "fwwwwfwww."]
B_BUCKEL = ["..ww.wwwww", ".wwwwwawaw", ".wwwwwwaww", ".fwwwfwww."]
B_SEITE = ["....f.....", ".wwwwwwaww", "wwwwwwwwaw", "fwwwwwwaww"]
B_RUECKEN = [["...f......", "f..f.f....", "wwwwwwwaww", "wwwwwwawaw", ".wwwwwwww."],   # Bauch oben, die
             [".....f....", "...f.f....", "fwwwwwwaww", "wwwwwwawaw", ".wwwwwwww."]]   # Flossen strampeln
B_VORN = ["..wwwww...", "..wawaw...", ".wwwawww..", ".wwwwwww..", "fwwwwwwwf."]    # dreht sich um
B_KOPF = [".www.", "wawaw", "wwaww", "wwwww"]                                 # schaut uns an
B_KOPF_SEITE = [".www.", "wwawa", "wwwaw", "wwwww"]                           # schaut nach rechts
B_TAUCHT = [["tt.ssss..", ".tsssssss", "...ssss.."], ["...ssss..", ".tsssssss", "tt.ssss.."]]
B_FARBEN = {"w": FELL, "f": FLOSSE, "a": AUGE, "s": TAUCHT_B, "t": TAUCHT_B}

# Ablauf (Bildnummern)
M_HEBT, M_AUF, M_DREHT, M_LOS, M_WEG = 6, 10, 15, 19, 36   # Mutter wacht auf, dreht sich, robbt los, ist im Meer
B_AUGEN, B_AUF = 29, 33                                  # Baby wacht auf
ROLLE1, DREHT, ROBBT1, ROLLE2, ROBBT2 = 40, 62, 64, 72, 94
SCHAUT_REIN, SPRUNG, UNTEN, KOPF_RAUS = 99, 103, 111, 137
B_ROLLT_X = 24                                           # hier rollt es sich zum zweiten Mal
F_KOMMT, F_FLIEHT, F_WEG = 62, 105, 121                  # ein Fisch zieht unter dem Eis vorbei
M_KOMMT, M_KOPF_RAUS, KUSS, KUSS_ENDE = 150, 172, 178, 190
M_STEIGT, M_DAHEIM, M_SCHAUT = 193, 219, 222
B_ZUM_RAND, B_STEIGT, B_DAHEIM, B_TROCKEN = 207, 211, 227, 235
M_LEGT_SICH, M_SCHLAF, B_LEGT_SICH, B_SCHLAF = 238, 243, 239, 245
STERNE = [(22, 1, 0, 51), (36, 0, 30, 85), (49, 1, 12, 51)]          # x, y, Phase, Periode (teilt 255)


def gleiten(f, f0, f1, a, b):
    """Wert zwischen a (bei f0) und b (bei f1), davor und danach fest."""
    t = min(1.0, max(0.0, (f - f0) / (f1 - f0)))
    return a + (b - a) * t


def robbe(bild, x0, zeilen, farben, spiegeln=False, kante=None, seite=0):
    """Zeichnet die Robbe aufs Eis. Jenseits der Kante (seite +1: rechts davon Wasser, -1: links
    davon) sinkt sie Spalte für Spalte tiefer und verschwindet im Wasser – so gleitet sie hinein
    und zieht sich wieder heraus."""
    x0 = round(x0)
    breite = len(zeilen[0])
    for dx in range(breite):
        x = x0 + (breite - 1 - dx if spiegeln else dx)
        tief = max(0, (x - kante) * seite) if seite else 0
        for dy, zeile in enumerate(zeilen):
            y = EIS_Y - len(zeilen) + dy + tief
            if zeile[dx] != "." and y < WASSER_Y:
                bild.setze(x, y, farben[zeile[dx]])


def kopf(bild, x, zeilen, farben, spiegeln=False, tief=0):
    """Kopf schaut aus dem Eisloch (tief = so viele Zeilen noch unter Wasser)."""
    sichtbar = zeilen[:len(zeilen) - tief] if tief else zeilen
    bild.figur(round(x), WASSER_Y - len(sichtbar), sichtbar, farben, spiegeln)


def hintergrund(bild, f):
    bild.rechteck(0, 5, 64, 2, DUNST)
    bild.rechteck(0, 7, 64, 2, GLUT)
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    for k, halb in enumerate((1, 2, 3)):                             # tiefe Sonne hinter dem Eis
        bild.rechteck(4 - halb, 6 + k, 2 * halb + 1, 1, SONNE)
    for k, halb in enumerate((0, 1, 2)):                             # ferner Eisberg über dem Meer
        bild.rechteck(60 - halb, 6 + k, 2 * halb + 1, 1, EISBERG)
    bild.rechteck(0, EIS_Y, RAND + 1, 1, EIS_KANTE)
    bild.rechteck(0, EIS_Y + 1, RAND + 1, 1, EIS)
    bild.rechteck(0, EIS_Y + 2, RAND + 1, 1, EIS_TIEF)
    bild.rechteck(0, EIS_Y + 3, 64, 4, MEER)
    bild.rechteck(RAND + 1, EIS_Y, 64 - RAND - 1, 1, EISBERG)        # Horizont über dem offenen Meer
    bild.rechteck(RAND + 1, WASSER_Y, 64 - RAND - 1, 1, LICHT)
    bild.rechteck(RAND + 1, WASSER_Y + 1, 64 - RAND - 1, 1, MEER)
    bild.rechteck(LOCH_L, EIS_Y, LOCH_R - LOCH_L + 1, 1, LOCHWAND)   # Eisloch
    bild.rechteck(LOCH_L, WASSER_Y, LOCH_R - LOCH_L + 1, 1, LICHT)
    bild.rechteck(LOCH_L, WASSER_Y + 1, LOCH_R - LOCH_L + 1, 1, MEER)
    bild.setze(LOCH_L - 1, EIS_Y - 1, EIS_KANTE)                     # Schneewulst an beiden Rändern
    bild.setze(LOCH_R + 1, EIS_Y - 1, EIS_KANTE)
    bild.rechteck(RAND + 2 + 3 * ((f // 17) % 3), WASSER_Y, 2, 1, WELLE)   # eine Welle im offenen Meer


def platsch(bild, f, start, x, links, rechts):
    """Tropfen spritzen auf, der Wasserspiegel zwischen links und rechts kräuselt sich."""
    t = f - start
    if 0 <= t < 9:
        for vx, vy in ((-0.7, -1.5), (0.0, -2.0), (0.7, -1.5)):
            y = EIS_Y + vy * t + 0.22 * t * t
            if y < WASSER_Y and links <= round(x + vx * t) <= rechts:
                bild.setze(x + vx * t, y, TROPFEN)
    if 0 <= t < 14:
        for wx in range(links, rechts + 1):
            if (wx + t // 2) % 3 == 0:
                bild.setze(wx, WASSER_Y, WELLE)


def mutter(bild, f):
    if f < M_HEBT or f >= M_SCHLAF:                                  # schläft Nase an Nase mit dem Kleinen
        atem = ((f - M_SCHLAF) % 255 // 8) % 2                       # der Rücken hebt und senkt sich
        robbe(bild, M_HEIM, M_SCHLAEFT if atem else ["................"] + M_SCHLAEFT[1:], M_FARBEN, spiegeln=True)
    elif f < M_AUF or f >= M_LEGT_SICH:
        robbe(bild, M_HEIM, M_LIEGT, M_FARBEN, spiegeln=True)
    elif M_DREHT <= f < M_DREHT + 2 or M_SCHAUT <= f < M_SCHAUT + 2:   # dreht sich um
        robbe(bild, M_HEIM, M_VORN, M_FARBEN)
    elif f < M_LOS:                                                  # richtet sich auf, wendet sich zum Meer
        robbe(bild, M_HEIM, M_WACH, M_FARBEN, spiegeln=f < M_DREHT)
    elif f < M_WEG:                                                  # robbt zur Kante und gleitet ins Meer
        x = gleiten(f, M_LOS, M_WEG, M_HEIM, M_HEIM + 27)
        robbe(bild, x, M_BUCKEL if (f // 3) % 2 else M_LIEGT, M_FARBEN, kante=RAND, seite=1)
    elif f < M_KOMMT:
        pass                                                         # fischt draußen im Meer
    elif f < M_KOPF_RAUS:                                            # schwimmt unter dem Eis heran
        x = gleiten(f, M_KOMMT, M_KOPF_RAUS, 64, 13)
        bild.figur(round(x), 12, M_TAUCHT[(f // 3) % 2], M_FARBEN, spiegeln=True)
    elif f < M_STEIGT:                                               # taucht im Loch auf
        tief = max(0, 3 - (f - M_KOPF_RAUS))
        nah = 1 if KUSS <= f < KUSS_ENDE else 0
        kopf(bild, 15 - nah, M_KOPF, M_FARBEN, spiegeln=f < KUSS_ENDE, tief=tief)
    elif f < M_DAHEIM:                                               # zieht sich aufs Eis und robbt heim
        x = gleiten(f, M_STEIGT, M_DAHEIM, 7, M_HEIM)
        robbe(bild, x, M_BUCKEL if (f // 3) % 2 else M_LIEGT, M_FARBEN, kante=LOCH_R + 1, seite=-1)
    else:                                                            # wendet sich dem Kleinen zu
        robbe(bild, M_HEIM, M_WACH, M_FARBEN, spiegeln=f >= M_SCHAUT)


def rolle(bild, t, x, spiegeln):
    """Das Baby dreht sich auf den Rücken, strampelt und dreht sich zurück (22 Bilder)."""
    if t < 3 or 17 <= t < 20:
        robbe(bild, x, B_SEITE, B_FARBEN, spiegeln)
    elif t < 17:
        robbe(bild, x, B_RUECKEN[(t // 3) % 2], B_FARBEN, spiegeln)
    else:
        robbe(bild, x, B_LIEGT, B_FARBEN, spiegeln)


def baby(bild, f):
    if f < B_AUGEN or f >= B_SCHLAF:                                 # schläft, atmet im Gegentakt zur Mutter
        atem = ((f - M_SCHLAF) % 255 // 8) % 2
        robbe(bild, B_HEIM, B_SCHLAEFT if not atem else ["..wwwwww.."] + B_SCHLAEFT[1:], B_FARBEN)
    elif f < B_AUF or f >= B_LEGT_SICH:
        robbe(bild, B_HEIM, B_LIEGT, B_FARBEN)
    elif f < ROLLE1:                                                 # schaut auf: die Mutter ist weg
        robbe(bild, B_HEIM, B_WACH, B_FARBEN)
    elif f < DREHT:
        rolle(bild, f - ROLLE1, B_HEIM, False)
    elif f < ROBBT1:                                                 # dreht sich zum Eisloch um
        robbe(bild, B_HEIM, B_VORN, B_FARBEN)
    elif f < ROLLE2:                                                 # robbt Richtung Loch
        x = gleiten(f, ROBBT1, ROLLE2, B_HEIM, B_ROLLT_X)
        robbe(bild, x, B_BUCKEL if (f // 3) % 2 else B_LIEGT, B_FARBEN, spiegeln=True)
    elif f < ROBBT2:
        rolle(bild, f - ROLLE2, B_ROLLT_X, True)
    elif f < SCHAUT_REIN:
        x = gleiten(f, ROBBT2, SCHAUT_REIN, B_ROLLT_X, LOCH_R + 1)
        robbe(bild, x, B_BUCKEL if (f // 3) % 2 else B_LIEGT, B_FARBEN, spiegeln=True)
    elif f < SPRUNG:                                                 # beugt sich über den Rand und schaut hinein
        robbe(bild, LOCH_R - 1, B_LIEGT, B_FARBEN, spiegeln=True, kante=LOCH_R + 1, seite=-1)
    elif f < UNTEN:                                                  # kopfüber hinein
        x = gleiten(f, SPRUNG, UNTEN, LOCH_R - 1, LOCH_R - 13)
        robbe(bild, x, B_LIEGT, B_FARBEN, spiegeln=True, kante=LOCH_R + 1, seite=-1)
    elif f < KOPF_RAUS:                                              # eine Runde unter dem Eis
        mitte = (UNTEN + KOPF_RAUS) // 2
        zurueck = f >= mitte
        x = round(gleiten(f, mitte, KOPF_RAUS, 38, 8) if zurueck else gleiten(f, UNTEN, mitte, 10, 38))
        bild.figur(x, 12, B_TAUCHT[(f // 2) % 2], B_FARBEN, spiegeln=zurueck)
    elif f < B_ZUM_RAND:                                             # schaut aus dem Eisloch
        t = f - KOPF_RAUS
        tief = max(0, 3 - t)                                         # taucht auf …
        if 16 <= t < 20:                                             # … und duckt sich einmal kurz
            tief = (1, 2, 2, 1)[t - 16]
        farben = {**B_FARBEN, "a": FLOSSE} if t in (12, 13, 41, 42) else B_FARBEN    # blinzelt
        if f >= M_KOMMT + 12:                                        # nach rechts: dort kommt die Mutter
            kopf(bild, 9, B_KOPF_SEITE, farben, tief=tief)
        elif t < 8:                                                  # nach links
            kopf(bild, 9, B_KOPF_SEITE, farben, spiegeln=True, tief=tief)
        else:                                                        # schaut uns an
            kopf(bild, 9, B_KOPF, farben, tief=tief)
        if t >= 14:                                                  # das Wasser im Loch schwappt leise
            bild.setze(LOCH_L if (f // 6) % 2 else 14, WASSER_Y, WELLE)
    elif f < B_STEIGT:                                               # schwimmt zum Rand
        kopf(bild, gleiten(f, B_ZUM_RAND, B_STEIGT, 9, 15), B_KOPF_SEITE, B_FARBEN)
    elif f < B_DAHEIM:                                               # zieht sich aufs Eis und robbt heim
        x = gleiten(f, B_STEIGT, B_DAHEIM, 11, B_HEIM)
        robbe(bild, x, B_BUCKEL if (f // 3) % 2 else B_LIEGT, B_FARBEN, kante=LOCH_R + 1, seite=-1)
    elif f < B_TROCKEN:                                              # schüttelt sich
        robbe(bild, B_HEIM - (f // 2) % 2, B_WACH, B_FARBEN)
        for k in range(3):
            bild.setze(B_HEIM + k * 4 + (f + k) % 3, EIS_Y - 6 - (f + k) % 2 * 2, TROPFEN)
    else:
        robbe(bild, B_HEIM, B_WACH, B_FARBEN)


def fisch(bild, f):
    """Ein kleiner Fisch zieht unter dem Eis nach links; als das Baby eintaucht, flitzt er davon."""
    if F_KOMMT <= f < F_FLIEHT:
        x = round(gleiten(f, F_KOMMT, F_FLIEHT, 64, 25))
        bild.rechteck(x, 13, 3, 1, FISCH)
        bild.setze(x + 3, 12 + (f // 3) % 2 * 2, FISCH)              # Schwanzflosse schlägt
    elif F_FLIEHT <= f < F_WEG:
        x = round(gleiten(f, F_FLIEHT, F_WEG, 26, 64))
        bild.rechteck(x, 13, 3, 1, FISCH)
        bild.setze(x - 1, 12 + f % 2 * 2, FISCH)


def herz(bild, f):
    """Nase an Nase: ein kleines Herz steigt auf."""
    t = f - KUSS - 2
    if 0 <= t < 12:
        farbe = dimmen(HERZ, 1.0 if t < 8 else 0.5)
        bild.figur(13, 2 - t // 4, ["p.p", "ppp", ".p."], {"p": farbe})


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        hintergrund(bild, f)
        platsch(bild, f, M_LOS + 6, RAND + 3, RAND + 1, 63)
        platsch(bild, f, SPRUNG + 2, LOCH_R - 3, LOCH_L, LOCH_R)
        platsch(bild, f, KOPF_RAUS, 11, LOCH_L, LOCH_R)
        platsch(bild, f, M_KOPF_RAUS, 17, LOCH_L, LOCH_R)
        fisch(bild, f)
        mutter(bild, f)
        baby(bild, f)
        herz(bild, f)
        liste.append(bild)
    return liste
