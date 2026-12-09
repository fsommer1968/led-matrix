"""Köhler am Kohlenmeiler: Auf der verschneiten Lichtung steht der flache, erdbedeckte Meiler, aus
dem Scheitel steigen Rauchballen und ziehen nach rechts ab, durch die Ritzen der Decke glimmt es
dunkelrot; links eine verschneite Tanne. Der Köhler (blauer Kittel, grauer Filzhut, rotes Halstuch)
kommt mit der langen Stange von links und sticht dem Meiler unten und oben in die Flanke ein
Luftloch – bei jedem Loch sprühen Funken, es leuchtet gelb auf, die Glut wandert innen von Ritze zu
Ritze und die Decke färbt sich rötlich. Er geht vor dem Meiler nach rechts und sticht dort noch
zweimal; dann glüht der Scheitel auf, Funken stieben, der Rauch quillt dick und der ganze Meiler
leuchtet dunkelrot. Der Köhler tritt zurück, stützt sich auf die Stange und sieht zu, dann geht er
nach links zur Tanne zurück, während die Glut wieder zu dunklem Rot zusammensinkt. Die Runde geht
ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein dunkler Himmel mit einem Stern, Schnee in zwei
durchgehenden Zeilen, ein spiegelgleicher Meiler aus sechs Stufen je Seite ohne Umriss an den
Flanken (der kostete 8,5 KB; die Decke ist dafür etwas heller), sechs Ritzen je zwei Pixel breit
(zwei gleiche Spalten kosten nicht mehr als eine), die Stange waagerecht oder senkrecht, höchstens
vier Rauchballen als Rechtecke in drei Graustufen, eine einzige schlanke Tanne. Dass sich die Decke
färbt, kostet nichts (eine Fläche, eine Farbe). Stiefel und Stamm bleiben dunkel; Glut und Funken
dürfen kräftig leuchten, sie tragen die Handlung.
"""
from basis import B, HAUT, NACHTBLAU, Bild, dimmen

NAME = "koehler"
TITEL = "Der Köhler am Meiler"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (150, 160, 200)                        # Schneekante, eine Zeile
BODEN = (62, 72, 112)                          # Schnee darunter, gedämpft
ERDE = (52, 52, 64)                            # Decke des Meilers (große Fläche, gedämpft)
ERDE_WARM = (68, 38, 42)                       # … wenn es drinnen glüht, in zwei Stufen rötlicher
ERDE_HEISS = (90, 24, 22)
RAND = (100, 104, 128)                         # Scheitel des Meilers, eine Zeile
GLUT = [None, (84, 6, 0), (215, 30, 0), (255, 100, 0), (255, 200, 0), (255, 240, 150)]
SCHEIN = (150, 15, 0)
FUNKE = [(255, 240, 150), (255, 200, 0), (255, 200, 0), (255, 100, 0), (255, 100, 0),
         (215, 30, 0), (215, 30, 0), (120, 10, 0)]
RAUCH = [(180, 185, 205), (105, 110, 135), (58, 62, 84)]
STERN = (255, 240, 200)
STERNE = [(15, 1, 0, 32)]                                             # x, y, Phase, Periode
STANGE = (150, 130, 90)
TANNE = (0, 95, 35)
STAMM = (33, 18, 7)
X_TANNE = 3                                    # Mitte der Tanne am linken Rand
FARBEN = {"k": (120, 124, 150), "h": HAUT, "a": (50, 25, 10), "r": (255, 0, 0), "b": (0, 100, 255),
          "p": (84, 88, 110), "s": (62, 30, 4)}

# Köhler (Blick nach rechts), Mitte in Spalte 2; Hut in Zeile 4, Stiefel in Zeile 13
KOERPER = [".kkk.", "kkkkk", ".hha.", ".rrr.", ".bbb.", ".bbb.", ".bbb."]
BEINE = [[".p.p.", ".p.p.", ".s.ss"],          # steht
         [".ppp.", ".p.p.", "ss.ss"],          # Schritt
         ["..p..", "..p..", "..ss."],          # Beine nebeneinander
         [".p.p.", "p...p", "s...ss"]]         # Ausfallschritt beim Stechen

# ── Meiler: flache Kuppe, Zeilen 5 bis 12, spiegelgleich um die Mitte zwischen Spalte 37 und 38 ──
OBEN = 5
FORM = [(33, 42), (29, 46), (27, 48), (25, 50), (24, 51), (24, 51), (23, 52), (23, 52)]
SPIEGEL = 75                                   # x → 75 − x

# ── Ablauf ─────────────────────────────────────────────────────────
X_START, X_TIEF, X_HOCH = 9, 15, 17            # Mitte des Köhlers links; rechts gespiegelt
STOSS = [0, 0, -1, -3, -3, 2, 4, 4, 1, -1, 2, 4, 4, 4, 2, 0, 0, 0, 0, 0]   # Stange vor und zurück
BLITZ = 14                                     # bei diesem Schritt des Stechens leuchtet das Loch auf
L_TIEF, L_HOCH, R_TIEF, R_HOCH = 18, 42, 112, 136                     # Beginn der vier Stiche
SCHEITEL = 162                                 # der Scheitel glüht auf
ZURUECK = 184                                  # Rückweg nach links
AUS = 196                                      # ab hier sinkt die Glut zusammen

# gestochene Löcher: x, y, Bild des Aufleuchtens, Seite (−1 links, +1 rechts)
LOECHER = [(25, 11, L_TIEF + BLITZ, -1), (27, 8, L_HOCH + BLITZ, -1),
           (49, 11, R_TIEF + BLITZ, 1), (47, 8, R_HOCH + BLITZ, 1)]
# Ritzen in der Decke, durch die die Glut scheint: x, y, Bild, Versatz beim Verlöschen
# (je zwei Pixel breit: zwei gleiche Spalten kosten nicht mehr als eine)
RITZEN = [(30, 10, L_TIEF + BLITZ + 4, 2), (35, 11, L_TIEF + BLITZ + 9, 9),
          (32, 7, L_HOCH + BLITZ + 4, 5),
          (45, 10, R_TIEF + BLITZ + 4, 4), (40, 11, R_TIEF + BLITZ + 9, 7),
          (42, 7, R_HOCH + BLITZ + 4, 10)]
EXTRA = [SCHEITEL + 2, SCHEITEL + 9]           # zwei Rauchballen mehr, wenn der Scheitel aufglüht


def glut(f, an, ruhe, spitze, versatz=0):
    """Stufe der Glut (0 = nichts zu sehen): leuchtet ab `an` auf, glimmt, sinkt ab AUS zusammen."""
    if f < an or f >= AUS + versatz + 28:
        return ruhe
    if f >= AUS + versatz + 14:
        return max(1, ruhe)
    if f >= AUS + versatz:
        return 2
    d = f - an
    if d < 3:
        return spitze
    if d < 8:
        return spitze - 1
    return spitze - 1 if (f // 6 + versatz) % 3 == 0 else spitze - 2


def meiler(bild, f):
    if SCHEITEL <= f < AUS:                                          # die Decke färbt sich mit der Hitze
        erde = ERDE_HEISS
    elif L_HOCH + BLITZ <= f < AUS + 20:
        erde = ERDE_WARM
    else:
        erde = ERDE
    for y, (x0, x1) in enumerate(FORM, start=OBEN):
        bild.rechteck(x0, y, x1 - x0 + 1, 1, erde)
    bild.rechteck(FORM[0][0], OBEN, FORM[0][1] - FORM[0][0] + 1, 1, RAND)
    for x, y, an, versatz in RITZEN:
        stufe = glut(f, an, 1, 4, versatz)
        bild.rechteck(x, y, 2, 1, GLUT[stufe])
    for x, y, an, seite in LOECHER:
        stufe = glut(f, an, 0, 5, 3)
        if stufe:
            bild.rechteck(x, y, 2, 1, GLUT[stufe])
        d = f - an
        if 0 <= d < 3:                                               # Schein um das frische Loch
            bild.rechteck(x, y - 1, 2, 1, SCHEIN)
            bild.rechteck(x, y + 1, 2, 1, SCHEIN)
        if 0 <= d < 8:                                               # Funken sprühen nach außen
            for vx, vy in ((0.7, -0.9), (1.1, -0.4), (0.3, -1.2)):
                fx = x + (0 if seite < 0 else 1) + seite * (1 + vx * d)
                bild.setze(fx, y + vy * d + 0.07 * d * d, FUNKE[d])
        if 3 <= d < 15:                                              # ein Rauchfähnchen aus dem Loch
            bild.setze(x + (0 if seite < 0 else 1) + seite * (1 + d // 5), y - 1 - d // 3, RAUCH[1 if d < 9 else 2])
    stufe = glut(f, SCHEITEL, 0, 5, 6)                               # Scheitel: glüht zuletzt auf
    if stufe:
        bild.rechteck(37, OBEN, 2, 1, GLUT[stufe])
    d = f - SCHEITEL
    if 0 <= d < 8:
        for vx, vy in ((-0.6, -0.5), (0.4, -0.8), (1.3, -0.5), (1.0, -0.2)):
            bild.setze(37.5 + vx * d, OBEN - 1 + vy * d + 0.05 * d * d, FUNKE[d])


def tanne(bild, x, hoehe=10):
    """Schlanke Tanne: alle drei Zeilen eine Stufe breiter (höchstens fünf Spalten), Schneehaube, Stamm."""
    for k in range(hoehe - 1):
        halb = min(2, (k + 1) // 3)
        bild.rechteck(x - halb, 13 - hoehe + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, 12, STAMM)
    bild.setze(x, 13 - hoehe, KANTE)


def rauch(bild, f):
    """Rauchballen aus dem Scheitel: steigen, biegen mit dem Wind nach rechts ab und verblassen.
    Alle 17 Bilder ein neuer Ballen, jeder lebt 51 Bilder; dick, solange die Glut hell ist."""
    for geburt in list(range(0, 255, 17)) + EXTRA:
        a = (f - geburt) % 255
        if a >= 51:
            continue
        x = 37 + round(0.009 * a * a)
        if L_TIEF + BLITZ <= geburt < AUS + 15:                      # dicker Rauch
            if a < 5:
                bild.rechteck(x, 4, 2, 1, RAUCH[0])
            elif a < 11:
                bild.rechteck(x, 3, 2, 2, RAUCH[0])
            elif a < 18:
                bild.rechteck(x, 2, 3, 2, RAUCH[0])
            elif a < 27:
                bild.rechteck(x, 1, 3, 2, RAUCH[1])
            elif a < 40:
                bild.rechteck(x, 0, 4, 2, RAUCH[1 if a < 33 else 2])
            else:
                bild.rechteck(x, 0, 3, 1, RAUCH[2])
        else:                                                        # dünner Rauch
            if a < 6:
                bild.setze(x + 1, 4, RAUCH[0])
            elif a < 14:
                bild.rechteck(x, 3, 2, 1, RAUCH[0])
            elif a < 24:
                bild.rechteck(x, 2, 2, 1, RAUCH[1])
            elif a < 36:
                bild.rechteck(x, 1, 2, 1, RAUCH[2])


def figur(bild, xm, y0, zeilen, r):
    """Sprite mit der Mitte in Spalte 2, Blick nach rechts (r = 1) oder links (r = −1)."""
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(xm + r * (dx - 2), y0 + dy, FARBEN[c])


def geht(bild, xm, r, schritt):
    """Köhler mit der Stange als Wanderstab in der vorderen Hand."""
    figur(bild, xm, 4, KOERPER, r)
    figur(bild, xm, 11, BEINE[schritt], r)
    hub = 1 if schritt == 2 else 0
    bild.rechteck(xm + 3 * r, 2 - hub, 1, 12, STANGE)
    bild.setze(xm + 2 * r, 9, FARBEN["b"])
    bild.setze(xm + 3 * r, 9, HAUT)


def sticht(bild, xm, r, s, hoch):
    """Köhler im Ausfallschritt, die Stange in beiden Händen; s schiebt sie vor (+) oder zurück (−)."""
    vor = 1 if s > 1 else 0
    figur(bild, xm + vor * r, 4, KOERPER, r)
    figur(bild, xm, 11, BEINE[3], r)
    spitze = xm + r * (7 + s)                                        # Ruhe: Spitze knapp vor dem Meiler
    if hoch:
        y_hand, y_spitze = 8, 8
    else:
        y_hand, y_spitze = 10, 11
    ende = spitze - 11 * r
    bild.linie(ende, y_hand, spitze, y_spitze, STANGE)
    h = max(-2, min(1, s))
    for dx in (0, 3):
        bild.setze(xm + r * (dx + h + vor), y_hand, HAUT)
    bild.setze(xm + r * (2 + h + vor), y_hand - 1 if not hoch else y_hand, FARBEN["b"])


def weg(f):
    """→ (Mitte, Blick, Haltung, Wert): Haltung 'geht' (Wert = Schritt), 'tief'/'hoch' (Wert = Stoß)."""
    rechts_tief, rechts_hoch = SPIEGEL - X_TIEF, SPIEGEL - X_HOCH
    schritt = (1, 0, 2, 0)[(f // 3) % 4]
    if f < 6:
        return X_START, 1, "geht", 0
    if f < L_TIEF:                                                   # von links zum Meiler
        return X_START + round((X_TIEF - X_START) * (f - 6) / (L_TIEF - 6)), 1, "geht", schritt
    if f < L_TIEF + 20:
        return X_TIEF, 1, "tief", STOSS[f - L_TIEF]
    if f < L_HOCH:                                                   # zwei Schritte näher
        return X_TIEF + (f - L_TIEF - 20 + 1) // 2, 1, "geht", schritt
    if f < L_HOCH + 20:
        return X_HOCH, 1, "hoch", STOSS[f - L_HOCH]
    if f < R_TIEF - 2:                                               # vor dem Meiler nach rechts
        a = (f - L_HOCH - 20) / (R_TIEF - 2 - L_HOCH - 20)
        return X_HOCH + round((rechts_tief - X_HOCH) * a), 1, "geht", schritt
    if f < R_TIEF:
        return rechts_tief, -1, "geht", 0
    if f < R_TIEF + 20:
        return rechts_tief, -1, "tief", STOSS[f - R_TIEF]
    if f < R_HOCH:
        return rechts_tief - (f - R_TIEF - 20 + 1) // 2, -1, "geht", schritt
    if f < R_HOCH + 20:
        return rechts_hoch, -1, "hoch", STOSS[f - R_HOCH]
    if f < ZURUECK:                                                  # stützt sich auf die Stange, sieht zu
        return rechts_hoch + min(2, (f - R_HOCH - 20) // 2), -1, "geht", 0
    if f < 248:                                                      # zurück nach links
        a = (f - ZURUECK) / (248 - ZURUECK)
        return rechts_tief + round((X_START - rechts_tief) * a), -1, "geht", schritt
    return X_START, (-1 if f < 251 else 1), "geht", 0


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.rechteck(0, 13, B, 1, KANTE)
        bild.rechteck(0, 14, B, 2, BODEN)
        tanne(bild, X_TANNE)
        rauch(bild, f)
        meiler(bild, f)
        xm, r, haltung, wert = weg(f)
        if haltung == "geht":
            geht(bild, xm, r, wert)
        else:
            sticht(bild, xm, r, wert, haltung == "hoch")
        liste.append(bild)
    return liste
