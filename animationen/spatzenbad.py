"""Spatzenbad: zwei dicke Spatzen (graue Kappe, weiße Wange, schwarzer Latz) am verschneiten
Waldrand. Der linke hüpft in den Pulverschnee, taucht ein und flattert, dass Schneewolken nach
beiden Seiten stieben; dann plustert er sich zur Kugel auf und schüttelt sich. Der rechte hat
aufgeplustert zugesehen, hüpft jetzt herbei und badet auch, der erste macht noch einmal mit – beide
flattern, plustern sich, schütteln sich und hüpfen an ihre Plätze zurück. Die Runde geht ohne
Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein ruhiger, dunkler Grund in waagerechten Streifen
(Himmel, glatter Waldsaum, Schnee in zwei Tönen), kein Schneefall; die Bytes gehen
in die beiden großen Spatzen und ihre Schneewolken. Rücken und Schwanz sehr dunkel (Braun leuchtet
auf den LEDs sonst orange), der hochgeschlagene Flügel zeigt die helle Unterseite.
"""
import random

from basis import B, SCHWARZ, WEISS, Bild

NAME = "spatzenbad"
TITEL = "Spatzen baden im Schnee"
MODELL = "Fable xhigh"

HIMMEL = (0, 12, 50)
WALD = (0, 40, 20)                             # Waldsaum hinten, Zeilen 3 bis 5, ohne Spitzen (gleiche Spalten)
KANTE = (215, 225, 250)                        # Oberkante der Schneefläche (Zeile 6), auch der Schneewall
SCHNEE_OBEN = (85, 98, 150)                    # große Fläche gedämpft
SCHNEE_UNTEN = (66, 78, 125)
HELL = (185, 197, 235)                         # Schneestaub, zweite Stufe
MATT = (125, 140, 195)                         # Schneestaub, dritte Stufe
DUNST = (60, 72, 115)                          # letzter Rest einer Schneewolke vor dem Wald
BODEN = 12                                     # Zeile, auf der die Füße stehen

FARBEN = {"k": (120, 125, 140),                # graue Kappe
          "n": (75, 30, 4),                    # kastanienbrauner Nacken
          "w": (235, 235, 245),                # Wange
          "a": SCHWARZ, "l": SCHWARZ,          # Auge, Latz
          "g": (230, 150, 0),                  # Schnabel
          "b": (170, 162, 148),                # Bauch
          "r": (66, 38, 9), "t": (66, 38, 9),  # Rücken, Schwanz
          "d": (26, 10, 0),                    # dunkle Flügelstreifen
          "u": (160, 150, 135),                # helle Flügelunterseite
          "f": (120, 60, 20)}                  # Füße

# Blick nach rechts, alle 12 breit (gespiegelt für den Blick nach links); der dunkle Flügelfleck
# ist ein Block aus gleichen Spalten statt schräger Streifen (spart Bytes)
STEHT = ["......kkkk..",
         ".....nwwawg.",
         ".....nwwwl..",
         ".t..rrrwwll.",
         ".tt.rddrblb.",
         "..ttrddrbbb.",
         "...trrrbbbb.",
         ".....rbbbb..",
         ".......f.f.."]
FLIEGT = STEHT[:8] + ["......f.f..."]                                # im Hüpfer: Füße nach hinten
KUGEL = [".....kkkk...",                                             # aufgeplustert, acht Zeilen, sitzt auf
         "...rnwwawg..",
         "..rrnwwwlb..",
         ".rrrrrwllbb.",
         "trrddrbbbbb.",
         ".rrddrbbbbb.",
         "..rrrbbbbb..",
         "...rbbbbb..."]
KUGEL_B = ["....kkkkk...",                                           # beim Schütteln: Federn stehen ab
           "..r.nwwawg..",
           ".rrrnwwwlbb.",
           "rrrrrrwllbb.",
           ".rrddrbbbbbb",
           "trrddrbbbbb.",
           ".rrrrbbbbbb.",
           "..rrbbbbb..."]
# im Bad (neun Zeilen, die unterste liegt hinter dem Schneewall)
BAD_AUF = ["...uu.......",                                           # Flügel hochgeschlagen
           "...uuu......",
           "....uu.kkkk.",
           "t...runwwawg",
           "tt.rrrnwwwl.",
           ".ttrrrrwwll.",
           "..trrrrbllb.",
           "..rrrrrbbbb.",
           "...rrrbbbbb."]
BAD_AB = ["............",                                            # Flügel in den Schnee geschlagen
          "............",
          ".......kkkk.",
          "t.....nwwawg",
          "tt.rrrnwwwl.",
          ".ttrrrrwwll.",
          "ddddddrbllb.",
          ".ddddrrbbbb.",
          "...rrrbbbbb."]
TAUCHT = ["............",                                            # Kopf voran in den Schnee, Schwanz hoch
          "tt..........",
          ".tt.........",
          "..ttrr......",
          "..trrrr.....",
          "..rrrrrkkk..",
          "..rrrrnkkkk.",
          "...rrrnwwaw.",
          "....rrnwwwlg"]
WALL_A = [2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2]                        # Schneewall vor dem Badenden: Höhe je Spalte
WALL_B = [1, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2, 1]
WALL_FLACH = [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]
GROSS = [".ooo.", "ooooo", "ooooo", ".ooo."]
WOLKEN = [(["oo", "oo"], WEISS), ([".oo.", "oooo", "oooo"], WEISS), (GROSS, WEISS), (GROSS, HELL),
          ([".ooo.", "ooooo", ".ooo."], MATT), ([".ooo.", ".ooo."], DUNST)]                # je drei Bilder

HEIM, MITTE, BAD = 3, 9, 16                    # linke Spalte des linken Spatzes; der rechte ist gespiegelt
SCHUEBE_A = [(38, 56), (62, 80), (86, 98), (150, 168), (172, 188)]   # Flatter-Schübe des linken
SCHUEBE_B = [(130, 148), (152, 168), (172, 188)]                     # … und des rechten
SCHUETTELN_A = [(100, 118), (130, 134), (190, 206)]
SCHUETTELN_B = [(190, 204)]


def schnee_farbe(y):
    return KANTE if y == 6 else SCHNEE_OBEN if y < 13 else SCHNEE_UNTEN


def grund(bild):
    bild.rechteck(0, 3, B, 3, WALD)
    for y in range(6, 16):
        bild.rechteck(0, y, B, 1, schnee_farbe(y))


def hupf(t, n, von, nach, hoch=3):
    """Hüpfer in n Bildern: Spalte und Höhe (negativ = oben)."""
    a = t / n
    return von + round((nach - von) * a), -round(hoch * 4 * a * (1 - a))


def im_bad(f, schuebe):
    """Pose im Bad: in einem Schub erst eintauchen, dann flattern; dazwischen sitzt er still."""
    for von, bis in schuebe:
        if von <= f < bis:
            if f - von < 3:
                return "taucht"
            return "auf" if (f - von - 3) // 2 % 2 == 0 else "ab"
    return "ruhe"


def kugel(f, schuetteln):
    for von, bis in schuetteln:
        if von <= f < bis:
            return ("kugel_b" if (f - von) // 2 % 2 == 0 else "kugel", (f - von) // 2 % 2)
    return ("kugel", 0)


def hin(f, start):
    """Zwei Hüpfer vom Platz ins Bad und einsinken (30 Bilder ab start): Pose, x, dy, tief."""
    t = f - start
    if t < 8:
        return ("fliegt",) + hupf(t, 8, HEIM, MITTE) + (0,)
    if t < 12:
        return "steht", MITTE, 0, 0
    if t < 20:
        return ("fliegt",) + hupf(t - 12, 8, MITTE, BAD) + (0,)
    if t < 24:
        return "steht", BAD, 0, 0
    return "steht", BAD, 0, 1 if t < 26 else 2


def zurueck(f, start):
    """Umdrehen und zwei Hüpfer zurück (ab start, 31 Bilder): Pose, x, dy, tief, gespiegelt."""
    t = f - start
    if t < 4:
        return "steht", BAD, 0, 0, False
    if t < 8:                                                        # dreht sich im Hüpfer um
        return "fliegt", BAD, -(1, 2, 2, 1)[t - 4], 0, t >= 6
    if t < 16:
        return ("fliegt",) + hupf(t - 8, 8, BAD, MITTE) + (0, True)
    if t < 20:
        return "steht", MITTE, 0, 0, True
    if t < 28:
        return ("fliegt",) + hupf(t - 20, 8, MITTE, HEIM) + (0, True)
    return "steht", HEIM, 0, 0, True


def linker(f):
    """Pose, x, dy, tief (0–2 Zeilen eingesunken), gespiegelt."""
    if f < 10:
        return "steht", HEIM, 0, 0, False
    if f < 38:
        return hin(f, 10) + (False,)
    if f < 98:
        return im_bad(f, SCHUEBE_A), BAD, 0, 2, False
    if f < 100:
        return "steht", BAD, 0, 1, False
    if f < 146:                                                      # plustert sich, schüttelt sich, sieht zu
        pose, dx = kugel(f, SCHUETTELN_A)
        return pose, BAD + dx, 0, 0, False
    if f < 150:
        return "steht", BAD, 0, 1 if f < 148 else 2, False
    if f < 188:
        return im_bad(f, SCHUEBE_A), BAD, 0, 2, False
    if f < 190:
        return "steht", BAD, 0, 1, False
    if f < 212:
        pose, dx = kugel(f, SCHUETTELN_A)
        return pose, BAD + dx, 0, 0, False
    if f < 243:
        return zurueck(f, 212)
    if f < 247:
        return "steht", HEIM, 0, 0, True
    if f < 251:                                                      # dreht sich wieder zum Schnee
        return "fliegt", HEIM, -(1, 2, 2, 1)[f - 247], 0, f < 249
    return "steht", HEIM, 0, 0, False


def rechter(f):
    """Wie linker(), in den Spalten des linken gerechnet; bilder() spiegelt ihn nach rechts."""
    if f < 44:
        pose, dx = kugel(f, [(22, 26)])                              # sitzt aufgeplustert, ruckt einmal
        return pose, HEIM + dx, 0, 0, False
    if f < 100:                                                      # wird neugierig, hüpft auf der Stelle
        if 66 <= f < 70 or 88 <= f < 92:
            return "fliegt", HEIM, -(1, 2, 2, 1)[(f - 66) % 22], 0, False
        return "steht", HEIM, 0, 0, False
    if f < 130:
        return hin(f, 100) + (False,)
    if f < 188:
        return im_bad(f, SCHUEBE_B), BAD, 0, 2, False
    if f < 190:
        return "steht", BAD, 0, 1, False
    if f < 208:
        pose, dx = kugel(f, SCHUETTELN_B)
        return pose, BAD + dx, 0, 0, False
    if f < 239:                                                      # etwas früher zurück als der linke
        return zurueck(f, 208)
    if f < 243:
        return "steht", HEIM, 0, 0, True
    if f < 247:
        return "fliegt", HEIM, -(1, 2, 2, 1)[f - 243], 0, f < 245
    return "kugel", HEIM, 0, 0, False


POSEN = {"steht": STEHT, "fliegt": FLIEGT, "kugel": KUGEL, "kugel_b": KUGEL_B,
         "auf": BAD_AUF, "ab": BAD_AB, "taucht": TAUCHT}


def spatz(bild, f, zustand, rechts):
    pose, x, dy, tief, gespiegelt = zustand
    flattert = pose in ("auf", "ab")
    if pose == "ruhe":
        pose = "steht"
    zeilen = POSEN[pose]
    if pose in ("auf", "ab", "taucht"):                              # unterste Zeile liegt hinter dem Wall,
        oben = BODEN - 9 - (pose == "auf")                           # beim Aufschlagen hebt es ihn eine Zeile
    else:
        oben = BODEN - len(zeilen) + 1 + dy + min(tief, 1)
    if rechts:
        x, gespiegelt = B - 12 - x, not gespiegelt
    bild.figur(x, oben, zeilen, FARBEN, gespiegelt)
    if tief:                                                         # Schnee verdeckt, was eingesunken ist
        for xx in range(x, x + 12):
            for y in range(BODEN, 16):
                bild.setze(xx, y, schnee_farbe(y))
        wall = WALL_FLACH if tief == 1 else WALL_B if flattert and f // 2 % 2 else WALL_A
        for k, hoehe in enumerate(wall):
            for j in range(hoehe):
                bild.setze(x + k, BODEN - 1 - j, KANTE)


def _staub():
    """Schneestaub (einzelne Körner auf Wurfbahnen) und Schneewolken, die beim Flattern aufstieben."""
    z = random.Random(8)
    koerner, wolken = [], []
    for rechts, schuebe, schuetteln in ((False, SCHUEBE_A, SCHUETTELN_A), (True, SCHUEBE_B, SCHUETTELN_B)):
        mitte = (B - 12 - BAD if rechts else BAD) + 5.5
        for von, bis in schuebe:
            for f in range(von + 3, bis):
                seite = 1 if f % 2 else -1
                koerner.append((f, mitte + seite * 4, BODEN - 2, seite * z.uniform(0.3, 0.9), z.uniform(0.9, 1.6)))
                if (f - von) % 3 == 0:                               # dazu Körner hoch über den Rücken
                    koerner.append((f, mitte + z.uniform(-2, 1), BODEN - 5, z.uniform(-0.35, 0.35), z.uniform(1.0, 1.5)))
                if (f - von - 3) % 7 == 0:
                    wolken.append((f, mitte - 6, -1))
                    wolken.append((f, mitte + 6, 1))
        for von, bis in schuetteln:                                  # beim Schütteln fällt Schnee aus dem Gefieder
            for f in range(von, bis, 2):
                seite = 1 if f // 2 % 2 else -1
                koerner.append((f, mitte + seite * 5, BODEN - 5, seite * z.uniform(0.3, 0.7), z.uniform(0.2, 0.7)))
    return koerner, wolken


KOERNER, WOLKEN_ZEIT = _staub()


def staub(bild, f):
    for start, x, seite in WOLKEN_ZEIT:
        alter = f - start
        if 0 <= alter < 18:                                          # wächst, treibt zur Seite und steigt vor den Wald
            form, farbe = WOLKEN[alter // 3]
            cx, unten = x + seite * 0.45 * alter, BODEN - 2 - (alter + 1) // 3
            bild.figur(round(cx - len(form[0]) / 2), unten - len(form) + 1, form, {"o": farbe})
    for start, x, y, vx, vy in KOERNER:
        t = f - start
        if t < 0 or t > 24:
            continue
        yy = y - vy * t + 0.08 * t * t
        if yy > BODEN - 1:                                           # gelandet
            continue
        a = t * 0.08 / vy                                            # Anteil der Flugzeit
        bild.setze(x + vx * t, yy, WEISS if a < 0.45 else HELL if a < 0.8 else MATT)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        grund(bild)
        staub(bild, f)
        spatz(bild, f, linker(f), False)
        spatz(bild, f, rechter(f), True)
        liste.append(bild)
    return liste
