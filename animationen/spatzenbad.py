"""Spatzenbad: Nahaufnahme einer Pulverschneefläche an einem sonnigen Wintertag, oben blauer
Himmel mit Sonne und rechts ein kahler, verschneiter Zweig. Vier kleine runde Spatzen (graue
Kappe, schwarzer Kehlfleck, helle Wangen) hüpfen von beiden Seiten herbei, wühlen sich in den
Pulverschnee und schlagen mit den Flügeln, dass kleine Schneewölkchen stieben; dazwischen plustern
sie sich kugelrund auf und schütteln sich. Einer wühlt zu wild, purzelt einmal rundherum und schaut
sich verdutzt um. Zum Schluss fliegen alle auf den Zweig, plustern sich dort noch einmal (Schnee
rieselt herab) und fliegen davon. Anfang und Ende zeigen dieselbe leere Schneefläche – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel und Schnee in waagerechten Streifen (gleiche
Spalten), der Zweig aus waagerechten Stücken, kein Schneefall; Schneewolken nur als wenige weiße
Flecken, ein paar Glitzerpunkte. Rücken und Flügel der Spatzen sehr dunkel (Braun leuchtet auf den
LEDs sonst orange), so stehen sie als dunkle Kugeln gut sichtbar vor dem hellen Schnee.
"""
import math

from basis import BRAUN, HELLBRAUN, SCHWARZ, WEISS, Bild

NAME = "spatzenbad"
TITEL = "Spatzen baden im Schnee"
MODELL = "Opus 5.5 hoch"

# sonniger Tag: je Zeile eine Farbe, in deutlichen Stufen, zum Horizont heller
HIMMEL = [(30, 70, 170)] * 3 + [(55, 100, 200)] * 3 + [(95, 135, 220)] * 2
SONNE = (255, 235, 140)
KANTE = (225, 232, 255)                        # Oberkante der Schneefläche (Zeile 8)
SCHNEE_OBEN = (160, 172, 220)                  # Zeilen 9–11
SCHNEE_UNTEN = (122, 136, 192)                 # Zeilen 12–15, große Fläche gedämpft
WALL = (225, 232, 255)                         # aufgeworfener Schnee vor einem badenden Spatz
WOLKE = WEISS                                  # Schneewölkchen
KRUEMEL = (235, 240, 255)
ZWEIG = HELLBRAUN                              # kahler Zweig, sehr dunkel vor hellem Himmel

SCHNEE_Y = 8

SPATZ = {"c": (95, 95, 108),                   # graue Kappe
         "w": (235, 235, 240),                 # helle Wange
         "e": SCHWARZ, "b": SCHWARZ,           # Auge, Kehlfleck
         "k": (45, 45, 55),                    # Schnabel
         "r": BRAUN,                           # Rücken, sehr dunkel
         "t": BRAUN,                           # Schwanz
         "f": (66, 30, 4),                     # Flügel, eine Spur heller
         "u": (135, 132, 130),                 # grauer Bauch
         "l": (50, 35, 25)}                    # Beine

# Figuren (Blick nach rechts), 8 Spalten breit, unterste Zeile = Fußzeile.
# c Kappe, w Wange, e Auge, k Schnabel, b Kehlfleck, r Rücken, t Schwanz, f Flügel, u Bauch, l Bein
SITZT = ["....ccc.",
         "...cwwek",
         "..rrwbb.",
         ".trfbbu.",
         "trrfuuu.",
         "..rruu.."]
GUCKT = ["........",                           # Kopf gesenkt (pickt im Schnee)
         "........",
         "..rrccc.",
         ".trcwwek",
         "trrfubb.",
         "..rruu.."]
PLUSTER = [".....cccc.",                       # kugelrund aufgeplustert
           "....cwwwek",
           "..rrrrwbbb",
           ".trrffbbuu",
           "trrrffuuuu",
           "..rrruuuu."]
SCHUETTELT = ["....cccc..",                    # Kopf zur Seite geworfen
              "...cwwwek.",
              "..rrrrwbbb",
              ".trrffbbuu",
              "trrrffuuuu",
              "..rrruuuu."]
BAD_A = ["f...ccc.",                           # im Schnee, Flügel hoch
         "ff.cwwek",
         ".frrwbb.",
         ".trfbbu.",
         "trrfuuu.",
         "..rruu.."]
BAD_B = ["....ccc.",                           # im Schnee, Flügel schlagen seitlich
         "...cwwek",
         "ffrrwbbf",
         ".trfbbu.",
         "trrfuuu.",
         "..rruu.."]
FLIEGT_A = ["..fff....",
            "...fff.cc",
            "ttrrrrwek",
            "...ruubb.",
            "........."]
FLIEGT_B = [".......cc",
            "ttrrrrwek",
            "...fffbb.",
            "...ff....",
            "........."]


def drehen(zeilen):
    """Figur um 90° im Uhrzeigersinn drehen (für den Purzelbaum)."""
    h, b = len(zeilen), len(zeilen[0])
    return ["".join(zeilen[h - 1 - c][r] for c in range(h)) for r in range(b)]


PURZEL = [SITZT]
for _ in range(3):
    PURZEL.append(drehen(PURZEL[-1]))


# Spatzen: von wo, Badeplatz x, Fußzeile, Start des Herbeihüpfens, Platz auf dem Zweig, Blick dort
SPATZEN = [
    {"von": -9, "x": 9, "fuss": 14, "start": 0, "ast": 21, "ast_links": False},
    {"von": -9, "x": 21, "fuss": 14, "start": 12, "ast": 32, "ast_links": False},
    {"von": 72, "x": 37, "fuss": 14, "start": 4, "ast": 43, "ast_links": True},
    {"von": 72, "x": 50, "fuss": 14, "start": 16, "ast": 54, "ast_links": True},
]
# Was jeder Spatz auf dem Badeplatz tut: (Beginn, Tätigkeit, Dauer)
PROGRAMM = [
    [(34, "baden", 26), (66, "plustern", 20), (112, "baden", 24), (150, "plustern", 20)],
    [(58, "baden", 22), (86, "plustern", 18), (112, "baden", 10), (122, "purzeln", 30),
     (168, "plustern", 16)],
    [(50, "baden", 24), (92, "plustern", 20), (128, "baden", 22), (151, "plustern", 16)],
    [(46, "plustern", 16), (74, "baden", 24), (132, "baden", 22), (164, "plustern", 18)],
]
PURZEL_WEG = 6                                 # so weit rollt der Purzler nach rechts
AUF_AST = [186, 190, 194, 198]                 # Abflug zum Zweig
ANFLUG = 16
AST_PLUSTER = (214, 228)                       # auf dem Zweig noch einmal aufplustern
FORT = [230, 234, 238, 242]                    # Abflug aus dem Bild
FORTFLUG = 12
AST_FUSS = 5                                   # Fußzeile auf dem Zweig


def grund(bild):
    for y, farbe in enumerate(HIMMEL):
        bild.rechteck(0, y, 64, 1, farbe)
    bild.rechteck(3, 0, 4, 5, SONNE)                                # Sonne: nur zwei Spaltenarten
    bild.rechteck(2, 1, 1, 3, SONNE)
    bild.rechteck(7, 1, 1, 3, SONNE)
    bild.rechteck(0, SCHNEE_Y, 64, 1, KANTE)
    bild.rechteck(0, 9, 64, 3, SCHNEE_OBEN)
    bild.rechteck(0, 12, 64, 4, SCHNEE_UNTEN)


def schnee_farbe(y):
    return KANTE if y <= SCHNEE_Y else (SCHNEE_OBEN if y < 12 else SCHNEE_UNTEN)


def zweig(bild):
    """Kahler Zweig von rechts, mit Schneeauflage; die Spitze biegt sich nach oben."""
    bild.rechteck(19, 6, 45, 1, ZWEIG)
    bild.rechteck(19, 5, 45, 1, KANTE)
    bild.rechteck(18, 3, 1, 3, ZWEIG)                                # Spitze biegt sich nach oben
    bild.setze(18, 2, KANTE)


GLITZER = [(14, 10, 0, 51), (30, 13, 17, 51), (44, 9, 30, 85), (58, 11, 60, 85)]


def glitzern(bild, f):
    for x, y, phase, periode in GLITZER:
        if (f + phase) % periode < 3 and bild.hole(x, y) == schnee_farbe(y):
            bild.setze(x, y, WEISS)


def spatz(bild, x, fuss, figur, links=False):
    """Spatz mit Mitte bei x + 4 (breitere Figuren wachsen nach beiden Seiten)."""
    x -= (len(figur[0]) - 8) // 2
    bild.figur(round(x), round(fuss) - len(figur) + 1, figur, SPATZ, spiegeln=links)


def wolke(bild, x, y, alter, richtung):
    """Schneewölkchen: erst ein Fleck, dann zerstiebend nach oben und zur Seite."""
    if alter < 0 or alter > 5:
        return
    if alter < 2:
        bild.rechteck(x, y - alter, 2, 1, WOLKE)
    elif alter < 4:
        bild.setze(x + richtung * (alter - 1), y - alter, WOLKE)
        bild.setze(x + 1 - richtung, y - alter - 1, WOLKE)
    else:
        bild.setze(x + richtung * 3, y - alter + 1, KRUEMEL)


def _hupfen(von, nach, t):
    """Herbeihüpfen: alle fünf Bilder ein Sprung um vier Spalten. Liefert x, Höhe, angekommen?"""
    weite = abs(nach - von)
    k, u = divmod(t, 5)
    if 4 * k >= weite:
        return nach, 0, True
    schritt = min(4 * k + (4 * (u + 1) / 3 if u < 3 else 4), weite)
    hoch = (1, 2, 1, 0, 0)[u]
    return von + (schritt if nach > von else -schritt), hoch, False


def _flug(von, nach, a, bogen):
    e = a * a * (3 - 2 * a)
    return von[0] + (nach[0] - von[0]) * e, von[1] + (nach[1] - von[1]) * e - bogen * math.sin(math.pi * a)


def zeichne_spatz(bild, i, f, vorn):
    s, programm = SPATZEN[i], PROGRAMM[i]
    links_rein = s["von"] > s["x"]
    platz = s["x"]
    for beginn, was, dauer in programm:                              # nach dem Purzeln liegt er weiter rechts
        if was == "purzeln" and f >= beginn + 12:
            platz = s["x"] + PURZEL_WEG
    # zum Zweig und fort
    if f >= FORT[i]:
        a = (f - FORT[i]) / FORTFLUG
        if a > 1:
            return
        x, y = _flug((s["ast"], AST_FUSS), (72, -3), a, 1.5)
        spatz(bild, x, y, (FLIEGT_A, FLIEGT_B)[(f // 2) % 2])
        return
    if f >= AUF_AST[i] + ANFLUG:                                     # sitzt auf dem Zweig
        if AST_PLUSTER[0] + i <= f < AST_PLUSTER[1] + i:
            u = f - AST_PLUSTER[0] - i
            figur = SCHUETTELT if 4 <= u < 10 and u % 2 else PLUSTER
            spatz(bild, s["ast"], AST_FUSS, figur, s["ast_links"])
            if 5 <= u < 12:                                          # Schnee rieselt vom Zweig
                for k in (1, 6):
                    bild.setze(s["ast"] + k, 7 + (u - 5) * 1.3, KRUEMEL)
        else:
            spatz(bild, s["ast"], AST_FUSS, SITZT, s["ast_links"])
        return
    if f >= AUF_AST[i]:                                              # fliegt hinauf
        a = (f - AUF_AST[i]) / ANFLUG
        x, y = _flug((platz, s["fuss"]), (s["ast"], AST_FUSS), a, 3)
        spatz(bild, x, y, (FLIEGT_A, FLIEGT_B)[(f // 2) % 2], s["ast"] < platz)
        if f - AUF_AST[i] < 4:                                       # Schnee stiebt beim Abheben
            wolke(bild, platz + 2, s["fuss"], f - AUF_AST[i], -1)
        return
    t = f - s["start"]
    if t < 0:
        return
    x, hoch, da = _hupfen(s["von"], s["x"], t)
    if not da:
        spatz(bild, x, s["fuss"] - hoch, SITZT, links_rein)
        if hoch == 0 and t % 5 == 3:                                 # Landung stäubt
            bild.setze(x + 3, s["fuss"] + 1, KRUEMEL)
        return
    blick = links_rein
    for beginn, was, dauer in programm:
        u = f - beginn
        if was == "baden" and 0 <= u < dauer + 6:                    # Wölkchen klingen nach
            for w in range(3, dauer - 3, 4):
                seite = 1 if (w // 4) % 2 else -1
                wx = platz + (8 if seite > 0 else -1)                 # abwechselnd links und rechts
                wolke(bild, wx, s["fuss"] - 1, u - w, seite)
        if not 0 <= u < dauer:
            continue
        if was == "baden":
            sinken = min(3, 1 + u // 2, 1 + (dauer - 1 - u) // 2)       # sinkt ein, taucht wieder auf
            figur = SITZT if sinken == 1 else (BAD_A, BAD_B)[(u // 2) % 2]
            spatz(bild, platz, s["fuss"] + sinken, figur, blick)
            vorn.append((platz, s["fuss"]))
            return
        if was == "plustern":
            figur = PLUSTER if u >= 2 else SITZT
            if 8 <= u < 14 and u % 2:                                # schüttelt sich
                figur = SCHUETTELT
            spatz(bild, platz, s["fuss"], figur, blick)
            if 9 <= u < 14:
                for k, (ox, oy) in enumerate(((-1, -4), (8, -3), (3, -6))):
                    bild.setze(platz + ox + (u - 9) * (1 if ox > 3 else -1) * (k != 2),
                               s["fuss"] + oy - (u - 9) * (k == 2), KRUEMEL)
            return
        if was == "purzeln":
            if u < 12:                                               # einmal rundherum
                stufe = u // 3
                rx = s["x"] + PURZEL_WEG * u / 12
                spatz(bild, rx, s["fuss"] - (1 if stufe in (1, 2) else 0), PURZEL[stufe])
                if u % 3 == 0:
                    wolke(bild, round(rx) - 1, s["fuss"], 0, -1)
            elif u < 16:
                wolke(bild, round(platz) - 2, s["fuss"], u - 12 + 2, -1)
                spatz(bild, platz, s["fuss"], SITZT, False)
            else:                                                    # verdutzt umschauen
                spatz(bild, platz, s["fuss"], SITZT, ((u - 16) // 3) % 2 == 0)
            return
    # sonst sitzen und ab und zu in den Schnee picken
    figur = GUCKT if (f + i * 7) % 19 < 3 else SITZT
    spatz(bild, platz, s["fuss"], figur, blick)


def schneewall(bild, x, fuss):
    """Aufgeworfener Pulverschnee vor dem badenden Spatz: deckt seinen Bauch zu."""
    for dx in range(-1, 9):
        bild.setze(x + dx, fuss + 1, WALL)
        for y in range(fuss + 2, 16):
            bild.setze(x + dx, y, schnee_farbe(y))


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        grund(bild)
        zweig(bild)
        glitzern(bild, f)
        vorn = []
        for i in range(len(SPATZEN)):
            zeichne_spatz(bild, i, f, vorn)
        for x, fuss in vorn:
            schneewall(bild, x, fuss)
        liste.append(bild)
    return liste
