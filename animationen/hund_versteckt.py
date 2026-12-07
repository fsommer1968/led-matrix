"""Hund versteckt sich: Silvesternacht im Wohnzimmer. Kind und Hund sitzen vor dem großen Sofa, der
Hund in die Decke gewickelt. Im Fenster steigt eine Rakete, es knallt, das Zimmer blitzt farbig auf –
der Hund springt aus der Decke und flitzt unters Sofa, dort zittert er im Dunkeln (nur das Auge
leuchtet). Das Kind kniet sich hin, hebt die Decke auf und lockt; der Hund wagt sich vor, ein Knall
scheucht ihn zurück, in der Pause kriecht er heraus, das Kind legt ihm die Decke um. Die nächsten
Raketen sieht er ruhig aus der Decke heraus an, der Schwanz wedelt – 255 Bilder, die Runde endet im
selben stillen Bild, mit dem sie anfängt.

Sparsam gezeichnet: Jedes Bild wird einzeln und spaltenweise komprimiert. Darum das Sofa aus
waagerechten Bändern (gleiche Nachbarspalten), die Decke quer gestreift, die Wand eine Fläche, die
beim Knall als Ganzes die Farbe wechselt, im Fenster nur zwei Sterne und je eine Rakete.
"""
from basis import GOLD, HAUT, HELLBLAU, HELLGRUEN, PINK, SCHWARZ, TUERKIS, WEISS, Bild, dimmen, mischen

NAME = "hund_versteckt"
TITEL = "Der Hund fürchtet das Feuerwerk"
MODELL = "Fable xhigh"

# ── Zimmer ─────────────────────────────────────────────────────────
WAND = (16, 8, 28)
BODEN = (49, 19, 0)
NACHT = (0, 0, 20)                             # Himmel hinter der Scheibe
RAHMEN = (70, 70, 88)
SIMS = (110, 110, 130)
STERN = (150, 140, 110)
SOFA_HELL = (36, 60, 140)                      # Polsterkanten, Armlehnen
SOFA = (20, 34, 86)                            # Rückenlehne
SOFA_TIEF = (12, 20, 52)                       # Sockel
FUSS = (60, 26, 4)
SOFA_X0, SOFA_X1 = 21, 63                      # Armlehne links außen … rechts außen
SPALT_Y = 10                                   # unter dem Sofa: Zeilen 10 bis 14, schwarz

# ── Figuren ────────────────────────────────────────────────────────
FELL = (235, 225, 205)
OHR = (66, 30, 6)
NASE = (70, 60, 70)
HUND = {"c": FELL, "e": OHR, "a": SCHWARZ, "n": NASE, "t": FELL}
HUND_HALB = {"c": (130, 124, 124), "e": (40, 18, 4), "a": SCHWARZ, "n": (50, 44, 50), "t": (130, 124, 124)}
HUND_DUNKEL = {"c": (60, 58, 74), "e": (30, 16, 8), "a": (255, 230, 120), "n": (60, 58, 74), "t": (60, 58, 74)}
KIND = {"H": (255, 200, 40), "h": HAUT, "a": (50, 25, 10), "j": (40, 220, 70), "b": (0, 120, 60)}
DECKE = (230, 20, 30)
STREIF = (255, 170, 0)
TUCH = {"d": DECKE, "s": STREIF}

# Hund sitzt, Blick nach links zum Kind (9 breit, 8 hoch); eingewickelt ersetzt der Deckenberg die
# Zeilen 3 bis 7
SITZ = ["..ccce...", ".cacce...", "ncccce...", "..cccc...", "..ccccc..", "..cccccc.", "..cc.ccc.",
        "..cc.cccc"]
KOPF = SITZ[:3]
BERG = ["..dddd...", ".sssssss.", ".ddddddd.", "sssssssss", "ddddddddd"]
HAUFEN = ["..dddd...", ".sssssss.", "ddddddddd"]                     # abgeworfen am Boden
# Hund rennt nach rechts (13 breit, 6 hoch)
LAUF = [[".........cc..", "t.......ecac.", ".tccccccccccn", "..ccccccccc..", "..cc....cc...", ".c.c....c.c.."],
        [".........cc..", "........ecac.", "ttccccccccccn", "..ccccccccc..", "...cc..cc....", "....c..c....."]]
# Hund liegt, Blick nach links (13 breit, 5 hoch – passt unter das Sofa)
LIEGT = [["..ccce.......", ".cacceccccc..", "nccccccccccct", "..cccccccccc.", ".ccc..ccccc.."],
         ["..ccce.......", ".cacceccccc..", "nccccccccccct", "..cccccccccc.", "..cc...cccc.."]]

# Kind sitzt, Blick nach rechts (8 hoch): streichelt unten / oben, Arm eingezogen, Arm ausgestreckt
KOPF_K = [".HHH....", ".Hha....", ".Hhh...."]
SITZT_A = KOPF_K + [".jjj....", ".jjjjjh.", ".jjj....", ".jbbbb..", ".bbbbb.."]
SITZT_B = KOPF_K + [".jjjjjh.", ".jjj....", ".jjj....", ".jbbbb..", ".bbbbb.."]
SITZT_SCHRECK = [".HHH.h..", ".Hha.j..", ".Hhhj...", ".jjj....", ".jjj....", ".jjj....", ".jbbbb..", ".bbbbb.."]
SITZT_GREIFT = KOPF_K + [".jjj....", ".jjjjjjh", ".jjj....", ".jbbbb..", ".bbbbb.."]
# Kind kniet (9 hoch): Arme vor, Arme zum Boden, Arme hoch
BEINE_K = ["..bb....", "..bb....", "bbbb...."]
KNIET_VOR = KOPF_K + [".jjj....", ".jjjjjh.", ".jjj...."] + BEINE_K
KNIET_RUNTER = KOPF_K + [".jjj....", ".jjjj...", ".jjj.j.."] + ["..bb..h.", "..bb....", "bbbb...."]
KNIET_HOCH = [".HHH....", ".Hha....", ".Hhh.jh.", ".jjjj...", ".jjj....", ".jjj...."] + BEINE_K

KIND_X, HUND_X, VERSTECK_X = 24, 30, 44

# ── Feuerwerk im Fenster: Zündung, Mitte x, y, Farbe, Stärke des Aufblitzens ──
FENSTER_X0, FENSTER_X1, FENSTER_Y0, FENSTER_Y1 = 1, 15, 0, 10        # Rahmen außen
STREBE_X = 8
RAKETEN = [(30, 5, 4, (255, 200, 60), 1.5), (34, 11, 5, PINK, 1.0),
           (52, 11, 4, TUERKIS, 1.0), (70, 5, 5, (190, 60, 255), 1.0), (88, 11, 5, HELLGRUEN, 1.0),
           (110, 5, 4, (255, 40, 20), 1.2),
           (162, 11, 4, HELLBLAU, 0.8), (184, 5, 5, GOLD, 0.8), (206, 11, 5, PINK, 0.8),
           (226, 6, 4, TUERKIS, 0.8)]
STRAHLEN = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]


def figur(bild, x0, zeilen, farben, unten=14, ab_y=0):
    """Sprite mit der Unterkante auf Zeile `unten`; Zeilen über ab_y fallen weg (unterm Sofa)."""
    y0 = unten - len(zeilen) + 1
    for dy, zeile in enumerate(zeilen):
        if y0 + dy >= ab_y:
            bild.figur(x0, y0 + dy, [zeile], farben)


def blitz(f):
    """Farbe und Stärke des Widerscheins im Zimmer (None = dunkel)."""
    for start, _, _, farbe, staerke in reversed(RAKETEN):
        k = f - start
        if 0 <= k < 8:
            return farbe, staerke * (0.26 if k < 2 else 0.17 if k < 5 else 0.09)
    return None, 0


def fenster(bild, f, licht):
    def scheibe(x, y, farbe):
        if FENSTER_X0 < x < FENSTER_X1 and FENSTER_Y0 < y < FENSTER_Y1:
            bild.setze(x, y, farbe)

    himmel = mischen(NACHT, licht[0], min(1, licht[1] * 0.9)) if licht[0] else NACHT
    bild.rechteck(FENSTER_X0, FENSTER_Y0, FENSTER_X1 - FENSTER_X0 + 1, FENSTER_Y1 - FENSTER_Y0 + 1, himmel)
    scheibe(4, 2, STERN)
    scheibe(12, 3, STERN)
    for start, cx, cy, farbe, _ in RAKETEN:
        k = f - start
        if not -6 <= k < 13:
            continue
        gerade, schraeg = STRAHLEN[:4], STRAHLEN[4:]
        if k < 0:                                                    # Rakete steigt
            scheibe(cx, cy - k, (255, 220, 150))
            scheibe(cx, cy - k + 1, (120, 70, 20))
        elif k < 2:                                                  # Zündung
            scheibe(cx, cy, WEISS)
            for dx, dy in gerade:
                scheibe(cx + dx, cy + dy, farbe)
        elif k < 4:                                                  # Stern
            scheibe(cx, cy, mischen(farbe, WEISS, 0.5))
            for dx, dy in gerade:
                scheibe(cx + dx, cy + dy, farbe)
                scheibe(cx + dx * 2, cy + dy * 2, farbe)
            for dx, dy in schraeg:
                scheibe(cx + dx, cy + dy, farbe)
        elif k < 7:                                                  # größte Ausdehnung
            for dx, dy in gerade:
                scheibe(cx + dx * 3, cy + dy * 3, farbe)
                scheibe(cx + dx * 2, cy + dy * 2, dimmen(farbe, 0.45))
            for dx, dy in schraeg:
                scheibe(cx + dx * 2, cy + dy * 2, farbe)
                scheibe(cx + dx, cy + dy, dimmen(farbe, 0.45))
        elif k < 10:                                                 # sinkt und verblasst
            for dx, dy in gerade:
                scheibe(cx + dx * 3, cy + dy * 3 + 1, dimmen(farbe, 0.5))
            for dx, dy in schraeg:
                scheibe(cx + dx * 2, cy + dy * 2 + 1, dimmen(farbe, 0.5))
        else:
            for dx, dy in schraeg:
                scheibe(cx + dx * 2, cy + dy * 2 + 2, dimmen(farbe, 0.25))
    farbe, t = licht
    rahmen = mischen(RAHMEN, farbe, min(1, t * 2)) if farbe else RAHMEN
    for x in (FENSTER_X0, STREBE_X, FENSTER_X1):
        bild.rechteck(x, FENSTER_Y0, 1, FENSTER_Y1 - FENSTER_Y0 + 1, rahmen)
    for y in (FENSTER_Y0, FENSTER_Y1):
        bild.rechteck(FENSTER_X0, y, FENSTER_X1 - FENSTER_X0 + 1, 1, rahmen)
    bild.rechteck(FENSTER_X0 - 1, FENSTER_Y1 + 1, FENSTER_X1 - FENSTER_X0 + 3, 1,
                  mischen(SIMS, farbe, min(1, t * 2)) if farbe else SIMS)


def sofa(bild):
    """Sofa von vorn aus waagerechten Bändern: je Seite nur zwei verschiedene Spalten."""
    innen, breite = SOFA_X0 + 4, SOFA_X1 - SOFA_X0 - 7
    bild.rechteck(innen, 1, breite, 1, SOFA_HELL)                    # Rückenlehne mit heller Kante
    bild.rechteck(innen, 2, breite, 4, SOFA)
    bild.rechteck(innen, 6, breite, 2, SOFA_HELL)                    # Sitzpolster
    bild.rechteck(innen, 8, breite, 2, SOFA_TIEF)                    # Sockel
    bild.rechteck((SOFA_X0 + SOFA_X1) // 2, 6, 1, 2, SOFA)           # Naht zwischen den Polstern
    bild.rechteck(SOFA_X0, SPALT_Y, SOFA_X1 - SOFA_X0 + 1, 5, SCHWARZ)       # Dunkel unter dem Sofa
    for x, fuss in ((SOFA_X0, SOFA_X0), (SOFA_X1 - 3, SOFA_X1 - 1)):         # Armlehnen, Füße außen
        bild.rechteck(x, 4, 4, 6, SOFA_HELL)
        bild.rechteck(fuss, SPALT_Y, 2, 5, FUSS)


def tuch(bild, x0, y0, breite, hoehe):
    """Decke als Rechteck, quer gestreift (rot, gold, rot …)."""
    for dy in range(hoehe):
        bild.rechteck(x0, y0 + dy, breite, 1, STREIF if dy % 2 else DECKE)


def kind_x(f):
    if 60 <= f < 128:
        return KIND_X + min(3, (f - 60) // 4 + 1)                    # rutscht auf Knien zum Hund
    if 128 <= f < 137:
        return KIND_X + 3 - min(3, (f - 128) // 3 + 1)               # lockt ihn rückwärts heraus
    return KIND_X


def zittert(f):
    """Nach jedem Knall zittert der Hund im Versteck ein paar Bilder lang."""
    return any(0 <= f - start < 14 for start, *_ in RAKETEN) and f % 4 < 2


def bilder():
    liste = []
    for f in range(255):
        licht = blitz(f)
        bild = Bild(mischen(WAND, licht[0], min(1, licht[1])) if licht[0] else WAND)
        fenster(bild, f, licht)
        bild.rechteck(0, 15, 64, 1, BODEN)
        sofa(bild)
        kx = kind_x(f)

        # ── Hund im Versteck (hinter Kind und Decke) ──
        if 34 <= f < 48:                                             # flitzt nach rechts unters Sofa
            farben = HUND if f < 37 else HUND_HALB if f < 41 else HUND_DUNKEL
            figur(bild, HUND_X + 1 + (f - 34), LAUF[(f // 2) % 2], farben, ab_y=0 if f < 37 else SPALT_Y)
        elif 48 <= f < 128:                                          # liegt und zittert
            vor = min(3, max(0, (f - 98) // 3)) if f < 112 else (1 if f == 112 else 0)
            figur(bild, VERSTECK_X - vor + (1 if zittert(f) else 0), LIEGT[0], HUND_DUNKEL)
        elif 128 <= f < 146:                                         # kriecht heraus
            x = VERSTECK_X - round((VERSTECK_X - HUND_X) * (f - 128) / 17)
            farben = HUND_DUNKEL if f < 133 else HUND_HALB if f < 138 else HUND
            figur(bild, x, LIEGT[(f // 3) % 2], farben)

        # ── Kind ──
        if f < 30 or f >= 154:
            figur(bild, kx, SITZT_B if (f // 6) % 2 else SITZT_A, KIND)
        elif f < 38:
            figur(bild, kx, SITZT_SCHRECK, KIND)
        elif f < 48:
            figur(bild, kx, SITZT_GREIFT, KIND)
        elif f < 56:
            figur(bild, kx, KNIET_RUNTER, KIND)
        elif f < 134 or f >= 148:
            figur(bild, kx, KNIET_VOR, KIND)
        else:
            figur(bild, kx, KNIET_HOCH, KIND)

        # ── Decke und Hund vorn ──
        if f < 30 or f >= 150:                                       # eingewickelt
            figur(bild, HUND_X, BERG, TUCH)
            duckt = 1 if 162 <= f < 171 else 0
            figur(bild, HUND_X, KOPF, HUND, unten=9 + duckt)
            if (f < 28 or f >= 176) and (f // 4) % 2:                # Schwanz wedelt
                bild.setze(HUND_X + 9, 13, FELL)
            else:
                bild.setze(HUND_X + 9, 14, FELL)
        elif f < 34:                                                 # springt erschrocken hoch
            figur(bild, HUND_X, HAUFEN, TUCH)
            figur(bild, HUND_X, SITZ, HUND, unten=12 if f < 32 else 13)
        elif f < 56:
            figur(bild, HUND_X, HAUFEN, TUCH)
        elif f < 134:                                                # hängt aus den Händen, lockt
            wiegt = 1 if f >= 74 and (f // 8) % 2 else 0
            tuch(bild, kx + 7 + wiegt, 11, 5, 3)
            bild.rechteck(kx + 7 + wiegt, 10, 3, 1, DECKE)           # oben in der Hand gerafft
            bild.rechteck(kx + 6 + wiegt, 14, 7, 1, STREIF)          # unten schleift sie am Boden
        elif f < 148:                                                # ausgebreitet über dem Platz
            tuch(bild, HUND_X + 1, 6, 8, 3)
            if f >= 146:
                figur(bild, HUND_X, SITZ, HUND)
        else:                                                        # sinkt auf den Hund
            figur(bild, HUND_X, SITZ, HUND)
            tuch(bild, HUND_X + 1, 9, 8, 3)
            figur(bild, HUND_X, KOPF, HUND, unten=9)
        liste.append(bild)
    return liste
