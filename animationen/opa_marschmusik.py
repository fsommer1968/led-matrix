"""Opas Marschmusik: Heiligabend zu Hause. Links steht das Grammophon mit dem goldenen Trichter auf
dem Schränkchen, in der Mitte der Christbaum, rechts Mama (blond, rotes Kleid) und das Kind. Opa
(weißes Haar, weißer Bart, lila Strickjacke, rote Pantoffeln) zeigt den beiden stolz die
Schallplatte und wippt dabei, dreht sich um und legt sie auf. Die Platte läuft, Noten steigen aus
dem Trichter – und Opa marschiert mit hohem Knie und Taktstock zweimal um den Christbaum: vorn
vorbei nach rechts, hinter dem Baum zurück. Mama und Kind halten sich die Ohren zu (Ellbogen nach
außen, Mund offen), die Kugeln an den Zweigen schwingen im Takt, die Sternspitze wackelt mit.
Zurück am Grammophon nimmt Opa die Platte ab, die beiden lassen die Hände sinken – und Opa zeigt
die Platte schon wieder vor. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert; gleiche Nachbarspalten kosten fast nichts, jeder Farbwechsel
in einer Spalte rund fünf Bytes. Darum: einfarbige Wand ohne Bodenzeile, das Schränkchen ein
Block, der Trichter ein Keil, der bis auf die Decke reicht (mit Hals und Lücken 1,6 KB mehr). Der
Baum ist ein glatter Kegel, rechts wie links gleich; die Kugeln sitzen außen auf den Stufen und
schwingen gespiegelt (mit Astlücken und bunt gemischten Kugeln 7 KB mehr). Die Familie sind zwei
statt drei (Papa kostete 9 KB), dafür mit Ellbogen; Mund über die ganze Kopfbreite. Höchstens zwei
Noten zugleich. Alles, was im Takt geht, läuft nur, solange die Platte liegt; die Naht der Runde
liegt in der stillen Zeit.

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange. Darum steht das Grammophon
auf einer dunkelroten Decke, die Platte ist graublau statt schwarz, die Haut blass wie HAUT.
"""
from basis import GELB, GOLD, HAUT, HELLBLAU, LILA, PINK, ROT, TUERKIS, WEISS, Bild

NAME = "opa_marschmusik"
TITEL = "Opas Marschmusik"
MODELL = "Fable xhigh"

RUNDE = 255
WAND = (14, 8, 36)
MUND = (70, 0, 10)

# ── Ablauf ─────────────────────────────────────────────────────────
SENKEN = 6                                     # Opa dreht sich zum Grammophon und senkt die Platte
MUSIK_AN = SENKEN + 10                         # die Platte liegt und läuft
MARSCH = 20                                    # Opa marschiert los
STRECKE = 50                                   # Bilder je Strecke; vier Strecken = zwei Runden um den Baum
MARSCH_ENDE = MARSCH + 4 * STRECKE             # 220: wieder am Grammophon
MUSIK_AUS = 222                                # Opa hebt die Platte ab
ZEIGEN = MUSIK_AUS + 10                        # … dreht sich um und zeigt sie der Familie (bis SENKEN)
TAKT = 8                                       # ein Marschschritt
NOTEN_TAKT = 20                                # alle 20 Bilder eine Note, jede lebt 28 Bilder

# ── Grammophon (links) ─────────────────────────────────────────────
DECKE = (110, 0, 20)                           # Schränkchen unter dunkelroter Decke
PLATTE = (80, 80, 110)
TRICHTER = [8, 7, 5, 2]                        # Spalten 0 bis 3: oberste Zeile, jede reicht bis auf die Decke
RUND = [".xxx.", "xxxxx", "xxrxx", "xxxxx", ".xxx."]
OVAL = [".xxxxx.", "xxxrxxx", ".xxxxx."]
FLACH = ["xxxrxxx"]

# ── Christbaum (Mitte) ─────────────────────────────────────────────
BAUM_X = 31
TANNE = (0, 120, 30)
HALB = [1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5]                    # halbe Breite der Zeilen 2 bis 15
KUGELN = [(3, 6, ROT), (4, 9, HELLBLAU), (5, 12, GOLD)]              # Abstand zur Mitte, Zeile, Farbe (rechts wie links)
WACKELN = [0, 1, 1, 0, 0, -1, -1, 0]

# ── Opa (von der Seite, Blick nach rechts; Spalte 0 liegt hinter dem Rücken) ──
X_LINKS, X_RECHTS = 12, 41                     # linke Körperspalte am Grammophon und am Wendepunkt
JACKE = LILA
HOSE_OPA = (110, 110, 150)
RUMPF = [".www", ".whh", ".hhhh", ".wwww", ".jjj", ".jjj", ".jjj", ".jjj"]       # ab Zeile 4
BEINE = {"steht": [".ggg", ".ggg", ".ggg", ".ssss"],
         "knie": [".gggg", ".gg.g", ".gg.ss", ".sss"],
         "schritt": [".ggg", ".ggg", "gg.gg", "ss..ss"]}
# Arm mit Taktstock: (Spalte, Zeile im Sprite, Farbe). Schräg nach vorn oben, waagerecht, schräg nach
# unten; senkrecht neben dem Kopf wäre er 0,9 KB billiger, verschmilzt aber mit Haar und Bart.
TAKT_OBEN = [(4, 5, "j"), (5, 4, "h"), (6, 3, "t"), (7, 2, "t"), (8, 1, "t")]
TAKT_MITTE = [(4, 5, "j"), (5, 5, "h"), (6, 5, "t"), (7, 5, "t"), (8, 5, "t")]
TAKT_UNTEN = [(4, 5, "j"), (5, 6, "h"), (6, 7, "t"), (7, 8, "t"), (8, 9, "t")]
SCHLAG = [TAKT_OBEN, TAKT_OBEN, TAKT_MITTE, TAKT_MITTE, TAKT_UNTEN, TAKT_UNTEN, TAKT_MITTE, TAKT_MITTE]
# Platte in der Hand: Form, linke Spalte, oberste Zeile, Arm – vom Vorzeigen (0) bis auf den Teller (4);
# 5 = über dem Kopf (beim Umdrehen, damit die Platte nicht von einer Seite zur anderen springt)
HALTEN = [(RUND, 6, -2, [(4, 4, "j"), (5, 3, "j"), (6, 2, "h")]),
          (RUND, 6, -1, [(4, 4, "j"), (5, 4, "j"), (6, 3, "h")]),
          (RUND, 6, 0, [(4, 4, "j"), (5, 4, "j"), (6, 4, "h")]),
          (OVAL, 5, 2, [(4, 4, "j"), (5, 4, "h")]),
          (FLACH, 5, 5, [(4, 4, "j"), (4, 5, "h")]),
          (RUND, 0, -5, [])]
AUFLEGEN = [5, 1, 2, 3, 4]                     # je zwei Bilder; abnehmen in umgekehrter Folge
OPA_FARBEN = {"w": WEISS, "h": HAUT, "j": JACKE, "g": HOSE_OPA, "s": ROT, "t": WEISS,
              "x": PLATTE, "r": ROT}

# ── Familie (rechts, von vorn; die drei Kopfspalten sind gleich) ────
BLOND = (255, 200, 40)
HOSE = (70, 70, 110)
MAMA_X, KIND_X = 52, 58                        # linke Kopfspalte
MAMA = ["yyy", "yyy", "hhh", "hhh", "mmm", "rrr", "rrr", "rrr", "rrr"]           # ab Zeile 4
KIND = ["yyy", "hhh", "hhh", "mmm", "ttt", "ttt", "ggg"]                         # ab Zeile 9


def musik(f):
    return MUSIK_AN <= f < MUSIK_AUS


def wackeln(f):
    """Ausschlag der Kugeln und des Sterns im Marschtakt, nur solange die Platte läuft."""
    return WACKELN[(f - MARSCH) % TAKT] if MUSIK_AN + 2 <= f < MUSIK_AUS else 0


def grammophon(bild, f):
    bild.rechteck(0, 10, 11, 6, DECKE)
    for x, oben in enumerate(TRICHTER):                              # Trichter, die Öffnung nach rechts
        bild.rechteck(x, oben, 1, 10 - oben, GELB if x == 3 else GOLD)
    if musik(f):                                                     # die Platte liegt
        bild.figur(4, 9, FLACH, {"x": PLATTE, "r": ROT})


def noten(bild, f):
    """Noten quellen aus dem Trichter und steigen nach rechts oben."""
    note = [".xx", ".x.", "xx.", "xx."]
    farben = [GELB, PINK, TUERKIS, (255, 90, 0), HELLBLAU]
    for i in range((MUSIK_AUS - MUSIK_AN) // NOTEN_TAKT + 1):
        start = MUSIK_AN + 2 + i * NOTEN_TAKT
        t = f - start
        if 0 <= t < 28 and start < MUSIK_AUS - 4:
            bild.figur(5 + t // 3, 3 - t // 4, note, {"x": farben[i % 5]})


def baum(bild, f):
    w = wackeln(f)
    for k, halb in enumerate(HALB):
        bild.rechteck(BAUM_X - halb, 2 + k, 2 * halb + 1, 1, TANNE)
    bild.setze(BAUM_X + w, 0, GELB)                                  # Stern, die Spitze wackelt mit
    bild.rechteck(BAUM_X - 1, 1, 3, 1, GELB)
    for k, (dx, y, farbe) in enumerate(KUGELN):                      # Kugeln auf den Stufen: schwingen nach
        aus = w if k % 2 else -w                                     # außen (dabei eine Zeile höher) und
        y -= aus > 0                                                 # innen, reihum versetzt
        bild.setze(BAUM_X - dx - aus, y, farbe)
        bild.setze(BAUM_X + dx + aus, y, farbe)


def opa(bild, xb, rechts, beine="steht", arm=(), platte=None):
    """Opa mit der linken Körperspalte xb; rechts = Blick nach rechts."""
    def punkt(c, r, z):
        bild.setze(xb - 1 + c if rechts else xb + 3 - c, 4 + r, OPA_FARBEN[z])

    for r, zeile in enumerate(RUMPF + BEINE[beine]):
        for c, z in enumerate(zeile):
            if z != ".":
                punkt(c, r, z)
    if platte is not None:
        form, c0, r0, arm = HALTEN[platte]
        for r, zeile in enumerate(form):
            for c, z in enumerate(zeile):
                if z != ".":
                    punkt(c0 + c, r0 + r, z)
    for c, r, z in arm:
        punkt(c, r, z)


def opa_bild(bild, f, vorn):
    """Zeichnet Opa in seinem Abschnitt der Runde; vorn = vor dem Baum (sonst dahinter)."""
    if MARSCH <= f < MARSCH_ENDE:                                    # marschiert um den Baum
        strecke, u = divmod(f - MARSCH, STRECKE)
        hin = strecke % 2 == 0
        if hin != vorn:
            return
        weg = (X_RECHTS - X_LINKS) * u // STRECKE
        p = (f - MARSCH) % TAKT
        opa(bild, X_LINKS + weg if hin else X_RECHTS - weg, hin,
            "knie" if p < 4 else "schritt", SCHLAG[p])
        return
    if not vorn:
        return
    if f >= ZEIGEN or f < SENKEN:                                    # zeigt der Familie die Platte
        opa(bild, X_LINKS, True, "knie" if f % 12 < 4 else "steht", platte=0)
    elif f < MUSIK_AN:                                               # legt sie auf
        opa(bild, X_LINKS, False, platte=AUFLEGEN[(f - SENKEN) // 2])
    elif f < MARSCH:                                                 # Taktstock hoch: Achtung!
        opa(bild, X_LINKS, True, arm=TAKT_OBEN)
    elif f < MUSIK_AUS:                                              # angekommen
        opa(bild, X_LINKS, False)
    else:                                                            # nimmt die Platte wieder ab
        opa(bild, X_LINKS, False, platte=AUFLEGEN[4 - (f - MUSIK_AUS) // 2])


def ohren_zu(bild, x, y, aermel):
    """Hände an den Ohren, Ellbogen nach außen; x = linke Kopfspalte, y = Zeile der Hände."""
    for s, kante in ((-1, x), (1, x + 2)):
        bild.setze(kante + s, y, HAUT)
        bild.setze(kante + 2 * s, y + 1, aermel)
        bild.setze(kante + s, y + 2, aermel)


def familie(bild, f):
    def zu(spaeter):                                                 # hält sich die Ohren zu (Mama etwas später)
        return MUSIK_AN + 2 + spaeter <= f < MUSIK_AUS + 4 + 2 * spaeter

    m = zu(2)
    bild.figur(MAMA_X, 4, MAMA, {"y": BLOND, "h": HAUT, "m": MUND if m else HAUT, "r": ROT})
    bild.rechteck(MAMA_X - 1, 13, 5, 3, ROT)                         # Rock
    if m:
        ohren_zu(bild, MAMA_X, 6, ROT)
    k = zu(0)
    bild.figur(KIND_X, 9, KIND, {"y": (255, 90, 0), "h": HAUT, "m": MUND if k else HAUT,
                                 "t": TUERKIS, "g": HOSE})
    if k:
        ohren_zu(bild, KIND_X, 10, TUERKIS)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        grammophon(bild, f)
        noten(bild, f)
        opa_bild(bild, f, vorn=False)
        baum(bild, f)
        opa_bild(bild, f, vorn=True)
        familie(bild, f)
        liste.append(bild)
    return liste
