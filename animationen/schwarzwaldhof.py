"""Schwarzwaldhof: links der Hof unter dem großen, verschneiten Walmdach, aus dem Kamin steigt Rauch
und zieht nach rechts, am Himmel Mond und zwei Sterne. Der Hofhund schläft neben dem Haus. Das erste
Fenster wird hell, er wacht auf, steckt die Nase in den Schnee und schaufelt eine Furche über den
Hof: schieben, bis vor der Nase ein Haufen liegt, Kopf hoch, der Schnee fliegt – viermal, beim
letzten Mal im hohen Bogen. Inzwischen sind alle fünf Fenster hell. Er schnappt nach den fallenden
Flocken, schüttelt den Schnee vom Rücken, trabt zurück und legt sich hin; die Lichter gehen aus,
der Wind weht die Furche zu – 255 Bilder, die Runde schließt.

Sparsam gezeichnet: Himmel, Dach, Wand und Schnee in wenigen Flächen, das Dach mit steilen Walmen
(nur drei verschiedene Spalten je Seite, rechts gespiegelt), fünf gleiche Fenster im festen
Abstand, das jüngste Rauchwölkchen in den Spalten des Kamins, kein Wald dahinter (der Hund steht
frei vor dem dunklen Himmel); die Bytes gehen an den Hund.
"""
from basis import B, NACHTBLAU, Bild, dimmen

NAME = "schwarzwaldhof"
TITEL = "Hofhund am Schwarzwaldhof"
MODELL = "Fable xhigh"

KANTE = (215, 225, 250)                        # Schnee, helle Oberkante
HANG = (78, 90, 140)                           # Schnee in der Fläche (gedämpft)
WAND = (49, 19, 0)                             # Holzwand, auf den LEDs dunkles Braun
GLAS = (8, 12, 48)                             # dunkles Fenster
LICHT = (255, 185, 30)                         # helles Fenster
SCHEIN = (255, 215, 140)                       # Lichtschein auf dem Schnee
KAMIN = (120, 32, 16)                          # Ziegelrot
RAUCH = [(130, 130, 146), (96, 96, 112), (64, 64, 80), (40, 40, 54)]   # jung … alt
STERN = (255, 240, 200)
STERNE = [(3, 1, 0), (36, 2, 25)]              # x, y, Phase; der linke in der Spalte der Firstecke (kostet dort nichts)
MOND = (240, 230, 170)
MOND_XY = (60, 3)
FELL = (155, 46, 0)                            # rotbraun, mit Absicht kräftig: die Hauptfigur vor dunklem Himmel
FELL_D = (96, 26, 0)                           # abgewandte Läufe
OHR = (60, 14, 0)
AUGE = (20, 8, 0)                              # Auge und Nase: auf den LEDs schwarz
WEISS = (255, 255, 255)
FARBEN = {"f": FELL, "s": FELL_D, "d": OHR, "a": AUGE, "n": AUGE, "w": WEISS, "t": WEISS}

# Haus: First in Zeile 4, Traufe in Zeile 9, Wand bis Zeile 12
FIRST_Y = 4
DACH = [3, 3, 2, 2, 1, 0]                      # linke Dachkante je Zeile (rechts gespiegelt): steiler Walm
HAUS_B = 24
WAND_X0, WAND_X1 = 2, 21
FENSTER = [3, 7, 11, 15, 19]                   # linke Spalte, je zwei breit, Zeilen 10–11
AN = [80, 54, 8, 104, 128]                     # ab diesem Bild hell
AUS = [244, 238, 250, 241, 247]                # ab diesem Bild wieder dunkel
KAMIN_X = 15

# Hund (Blick nach rechts), Zeile 0 = y 4, Pfoten in Zeile 8 = y 12
STEHT = ["................",
         "...........fff..",
         ".t........dfaw..",
         ".f........dffw..",
         "..fffffffffww...",
         "..fffffffffw....",
         "..fffffffff.....",
         "..f.s...s.f.....",
         "..w.s...s.w....."]
TRAB = STEHT[:8] + [".w...s.s...w...."]
BESCHNEIT = STEHT[:3] + [".f..w.ww..dffw.."] + STEHT[4:]        # Schnee auf dem Rücken
PFLUG = [".................",                                   # Nase im Schnee, Hinterteil hoch
         ".t...............",
         ".f...............",
         "..fffff..........",
         "..fffffff........",
         "..fffffffff......",
         "..f.s.ffffffdf...",
         "..f.s...fff.dfaw.",
         "..w.s...s.w..wwwn"]
PFLUG_B = PFLUG[:7] + ["..f..s..fff.dfaw.",
                       ".w...s..s.w..wwwn"]
WURF = ["............fw...",                                     # Kopf hochgerissen
        "...........ffaw.",
        ".t........dfff..",
        ".f........dff...",
        "..fffffffffw....",
        "..fffffffffw....",
        "..fffffffff.....",
        "..f.s...s.f.....",
        "..w.s...s.w....."]
WACH = ["................",                                     # liegt, Kopf oben
        "................",
        "................",
        "...........fff..",
        "..........dfaw..",
        "...ffffff.dffw..",
        "..fffffffffww...",
        "..fffffffffw....",
        "tfffw.....ww...."]
LIEGT = ["................",                                    # schläft, Kopf auf den Pfoten
         "................",
         "................",
         "................",
         "................",
         "...ffffffff.....",
         "..fffffffffdff..",
         "..fffffffffdffw.",
         "tfffw.....wwwww."]

X_HAUS = 23                                    # hier liegt der Hund
NASE = 16                                      # Spalte der Nase im Bild PFLUG
FURCHE_X0 = X_HAUS + NASE + 1
T_WACH, T_AUF, T_NASE = 20, 32, 42
# viermal schieben und werfen: Beginn, Ende des Schiebens, Ende des Wurfs, Weg in Spalten
SCHUEBE = [(46, 62, 69, 5), (69, 85, 92, 5), (92, 106, 113, 4), (113, 131, 141, 5)]
X_FERN = X_HAUS + sum(s[3] for s in SCHUEBE)
HUEPFER = (144, 152)                           # schnappt nach den fallenden Flocken: Beginn der Hüpfer
HUPF = [1, 2, 2, 1]                            # Höhe je Bild
T_SCHNEE, T_SCHUETTELT, T_KEHRT, T_TRAB, T_HEIM, T_DREHT, T_LEGT, T_SCHLAF, T_ZU = 157, 163, 173, 175, 217, 220, 226, 234, 235
# Schneewurf: Start vx, vy je Flocke (klein für die ersten Würfe, groß für den letzten)
WURF_KLEIN = [(-0.5, 1.3), (-0.3, 1.0), (-0.1, 1.4), (0.2, 1.15)]
WURF_GROSS = [(-0.85, 1.4), (-0.7, 1.75), (-0.58, 1.15), (-0.46, 1.55), (-0.34, 1.85), (-0.24, 1.3),
              (-0.14, 1.65), (-0.04, 1.1), (0.05, 1.8), (0.12, 1.4), (0.2, 1.2), (0.28, 1.6)]
SCHUETTELN = [(4, -0.5, 0.7), (6, 0.15, 0.9), (7, 0.55, 0.6)]        # Spalte im Hund, vx, vy
SCHWERE = 0.12
HAUFEN = [(1, 0), (2, 0), (1, 1), (3, 0), (2, 1), (4, 0)]             # wächst in dieser Reihenfolge (dx, Höhe)


def himmel(bild, f):
    for x, y, phase in STERNE:                                       # funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % 51 < 34 else 0.55))
    bild.kreis(*MOND_XY, 2.2, MOND)


def haus(bild, f):
    for k, x0 in enumerate(DACH):                                    # Walmdach, First und Walmkanten hell
        bild.rechteck(x0, FIRST_Y + k, HAUS_B - 2 * x0, 1, HANG if k else KANTE)
        bild.setze(x0, FIRST_Y + k, KANTE)
        bild.setze(HAUS_B - 1 - x0, FIRST_Y + k, KANTE)
    bild.rechteck(WAND_X0, 10, WAND_X1 - WAND_X0 + 1, 3, WAND)
    bild.rechteck(KAMIN_X, FIRST_Y - 1, 2, 2, KAMIN)
    for x, an, aus in zip(FENSTER, AN, AUS):
        hell = an <= f < aus
        bild.rechteck(x, 10, 2, 2, LICHT if hell else GLAS)
        if hell:
            bild.rechteck(x, 13, 2, 1, SCHEIN)


def rauch(bild, f):
    """Alle 17 Bilder ein Wölkchen: steigt über dem Kamin auf, zieht dann nach rechts und verblasst."""
    for k in range(4):
        t = f % 17 + 17 * k
        x = KAMIN_X + round(max(0, t - 17) * 0.29)
        if k == 0:
            bild.rechteck(x, 2, 2, 1, RAUCH[0])
            if t >= 7:
                bild.rechteck(x, 1, 2, 1, RAUCH[0])
        elif k == 1:
            bild.rechteck(x, 0, 2, 2, RAUCH[1])
        else:
            bild.rechteck(x, 0, 3, 1, RAUCH[k])


def wedeln(zeilen, f):
    """Rute: jedes zweite Mal kippt die Spitze nach hinten (im Liegen hebt sie sich)."""
    if (f // 3) % 2 == 0:
        return zeilen
    zeilen = list(zeilen)
    for i, z in enumerate(zeilen):
        if z[1] == "t":
            zeilen[i] = "t." + z[2:]
            break
        if z[0] == "t":
            zeilen[i] = "." + z[1:]
            zeilen[i - 1] = "t" + zeilen[i - 1][1:]
            break
    return zeilen


def flocken(f):
    """Schnee in der Luft: von der Nase hochgeworfen, später vom Rücken geschüttelt."""
    liste = []
    x0 = FURCHE_X0
    for von, bis, ende, weg in SCHUEBE:
        x0 += weg
        t = f - bis
        if 0 <= t < 40:
            for vx, vy in (WURF_GROSS if ende == SCHUEBE[-1][2] else WURF_KLEIN):
                x, y = x0 + vx * t, 11 - vy * t + SCHWERE / 2 * t * t
                if y < 12.5:
                    liste.append((x, y))
    t = f - T_SCHUETTELT
    if 0 < t < 30:
        for spalte, vx, vy in SCHUETTELN:
            x, y = X_FERN + spalte + vx * t, 7 - vy * t + SCHWERE / 2 * t * t
            if y < 12.5:
                liste.append((x, y))
    return liste


def hund(f):
    """Liefert (Zeilen, x, Höhe über dem Boden, gespiegelt, Nasenspalte beim Schieben, Größe des Haufens)."""
    if f < T_WACH or f >= T_SCHLAF:                                  # schläft, atmet
        zeilen = list(LIEGT)
        if (f // 9) % 2:
            zeilen[5] = "....ffffff......"
        return zeilen, X_HAUS, 0, False, None, 0
    if f < T_AUF or f >= T_LEGT:                                     # hebt den Kopf
        return wedeln(WACH, f), X_HAUS, 0, False, None, 0
    if f < T_NASE:                                                   # steht auf
        return wedeln(STEHT, f), X_HAUS, 0, False, None, 0
    if f < SCHUEBE[0][0]:                                            # Nase in den Schnee
        return wedeln(PFLUG, f), X_HAUS, 0, False, None, 0
    x = X_HAUS
    for von, bis, ende, weg in SCHUEBE:
        if f < bis:                                                  # schiebt
            a = (f - von) / (bis - von)
            x += round(weg * a)
            haufen = 1 + int(a * (5.99 if ende == SCHUEBE[-1][2] else 3.99))    # der letzte Haufen wird der größte
            return wedeln(PFLUG_B if (f // 4) % 2 else PFLUG, f), x, 0, False, x + NASE, haufen
        x += weg
        if f < ende:                                                 # wirft
            return wedeln(WURF if f < bis + 5 else STEHT, f), x, 0, False, x + NASE, 0
    if f < T_KEHRT:                                                  # schnappt nach den Flocken, schüttelt sich
        for start in HUEPFER:
            if start <= f < start + len(HUPF):
                return wedeln(WURF, f), X_FERN, HUPF[f - start], False, None, 0
        if T_SCHNEE <= f < T_SCHUETTELT:
            return wedeln(BESCHNEIT, f), X_FERN, 0, False, None, 0
        ruck = 1 if T_SCHUETTELT <= f < T_SCHUETTELT + 8 and (f // 2) % 2 else 0
        return wedeln(STEHT, f), X_FERN + ruck, 0, False, None, 0
    if f < T_HEIM:                                                   # trabt zurück
        a = min(1.0, max(0.0, (f - T_TRAB) / (T_HEIM - T_TRAB - 2)))
        x = X_FERN + round((X_HAUS - X_FERN) * a) - 3
        geht = 0 < a < 1 and (f // 3) % 2
        return wedeln(TRAB if geht else STEHT, f), x, 0, True, None, 0
    if f < T_DREHT:
        return STEHT, X_HAUS - 3, 0, True, None, 0
    return wedeln(STEHT, f), X_HAUS, 0, False, None, 0               # dreht sich um


def bilder():
    liste = []
    furche = FURCHE_X0 - 1                                           # bis hierhin reicht die Furche
    for f in range(255):
        bild = Bild(NACHTBLAU)
        himmel(bild, f)
        rauch(bild, f)
        bild.rechteck(0, 13, B, 1, KANTE)
        bild.rechteck(0, 14, B, 2, HANG)
        haus(bild, f)
        zeilen, x, hoch, gespiegelt, nase, haufen = hund(f)
        if nase is not None:
            furche = max(furche, nase)
        zu = FURCHE_X0 + (f - T_ZU + 1) * 2 if f >= T_ZU else FURCHE_X0   # der Wind weht die Furche zu
        for fx in range(zu, furche + 1):
            bild.setze(fx, 13, HANG)
        if f >= T_ZU and zu <= furche:
            bild.setze(zu, 12, WEISS)
        bild.figur(x, 4 - hoch, zeilen, FARBEN, spiegeln=gespiegelt)
        if haufen:                                                   # Haufen vor der Nase, obenauf hüpft ein Krümel
            for dx, dy in HAUFEN[:haufen]:
                bild.setze(nase + dx, 12 - dy, WEISS)
            if f % 4 < 2:
                bild.setze(nase + 2, 9 if haufen > 4 else 10, WEISS)
        for fx, fy in flocken(f):
            bild.setze(fx, fy, WEISS)
        liste.append(bild)
    return liste
