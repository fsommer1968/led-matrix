"""Bratwurststand: Abend auf dem Weihnachtsmarkt. Links sitzt ein weißer Hund mit braunem Ohr und
rotem Halsband und wedelt, in der Mitte steht der Grill – drei braune Würste auf dem Rost über
roter Glut, Rauch steigt in kleinen Wolken auf –, rechts die Bude mit rot-weißer Markise, Lampe und
einem Häufchen roher Würste auf dem Tresen. Der Griller mit Kochmütze holt mit der Zange eine helle,
rohe Wurst, legt sie rechts auf den Rost und schiebt die Reihe nach: Die vorderste Wurst kippt über
die Kante, überschlägt sich, hüpft einmal auf und rollt dem Hund vor die Pfoten. Dem Griller hüpft
vor Schreck die Mütze, der Hund ist längst aufgesprungen, schnappt die Wurst, setzt sich und frisst
sie Stück für Stück, leckt sich die Schnauze und wartet wieder. Der Griller geht zurück an den
Tresen, die neue Wurst bräunt in drei Stufen. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein ruhiger, fast schwarzer Grund mit einer Bodenzeile,
Würste mit Glanz oben und dunkler Unterseite statt senkrechter Grillstreifen (vier gleiche Spalten),
die Glut als eine Zeile, die im Ganzen atmet, drei kleine Rauchwolken genau über den Würsten, Hund
und Griller mit paarweise gleichen Spalten, die Bude aus wenigen Spaltenformen. Der Hund ist weiß mit
braunem Ohr: Dackelbraun verschwände auf dem dunklen Grund oder leuchtete orange wie die Würste.
Alle Takte (Rauch 51, Glut 15, Schwanz 17) gehen in 255 auf.
"""
from basis import B, HAUT, NACHTBLAU, ROT, WEISS, Bild

NAME = "bratwurststand"
TITEL = "Bratwurst für den Dackel"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
BODEN = (60, 68, 105)                          # Schneezeile, gedämpft
HOLZ = (49, 19, 0)                             # Tresen, Wand und Pfosten (auf den LEDs Holzbraun)
MARKISE_R = (200, 0, 0)
MARKISE_W = (170, 170, 170)
LAMPE = (255, 190, 40)
ROST = (120, 120, 135)
WANNE = (48, 48, 58)
GLUT = [(255, 30, 0), (255, 30, 0), (255, 95, 0)]                    # atmet im Takt 15
FLAMME = (255, 200, 0)
RAUCH = [(100, 100, 115), (62, 62, 74), (36, 36, 44)]
ZANGE = (150, 150, 170)
HEMD = (220, 20, 10)
SCHUERZE = (215, 215, 225)
HOSE = (40, 60, 160)
AUGE = (50, 25, 10)
FELL = (210, 210, 220)
OHR = (70, 30, 5)
ZUNGE = (255, 70, 120)
# Wurst in vier Stufen: roh, angebraten, braun, knusprig (oben Glanz, unten dunkel) – je
# (oben, Mitte, unten). Keine senkrechten Grillstreifen: Sie kosteten 17 Bytes je Bild.
ROH = (215, 160, 150)
STUFEN = [(ROH, ROH, ROH), ((225, 120, 60),) * 3, ((165, 58, 0),) * 3,
          ((225, 95, 10), (165, 58, 0), (85, 26, 0))]

# ── Figuren ────────────────────────────────────────────────────────
WURST = [".HHHH.", "WWWWWW", ".DDDD."]
SCHRAEG = ["...HH", "..HWW", ".HWD.", "HWD..", "WD..."]                # linkes Ende unten
HOCH = [".W.", "HWD", "HWD", "HWD", "HWD", ".W."]

# Griller, Blick nach links; Spalte 0 bleibt frei (dort setzt der Arm an), der Körper beginnt in Spalte 1
# (Spalten 2 und 3 sind gleich: breiter Stand, Schürze über drei Spalten)
GRILLER = [".wwww", ".wwww", ".www.", ".ahh.", ".hhh.", ".rrrr", ".sssr", ".sssr", ".sssr"]
BEINE = [[".bbbb", ".b..b", ".b..b"], [".bbbb", "..bb.", "..bb."]]

# Hund, Blick nach rechts; der Rücken fällt in Stufen von zwei gleichen Spalten
SITZ = [".....bww..", ".....bwkww", ".....bwwww", ".....ccc..", "...wwwww..", ".wwwwwww..",
        ".wwwwwww..", ".wwww.ww.."]
STEH = ["......bww..", "......bwkww", "......bwwww", ".wwwwwccc..", ".wwwwwwww..", ".ww...ww...",
        ".ww...ww..."]
BEUG = [".............", ".............", ".............", ".wwwwwww.....", ".wwwwwwcbww..",
        ".ww...wcbwkww", ".ww...ww.wwww"]

HUND_X = 0
ROST_Y = 10                                    # Würste liegen in den Zeilen 7–9
PLATZ = [19, 26, 33, 40]                       # linke Kante der vier Plätze auf dem Rost
HEIM = 54                                      # Griller am Tresen

# Ablauf (Bildnummern)
HOLEN, GRIFF, TRAGEN, GEHEN, LEGEN, SCHIEBEN, FERTIG = 40, 44, 55, 63, 71, 79, 100
ZURUECK, DAHEIM = 119, 151
KIPPT = SCHIEBEN + 15                          # die vorderste Wurst kippt über die Kante
SCHNAPP, FRISST, SATT, RUHE = 111, 121, 169, 200


def wurst(bild, x, y, stufe, form=WURST, spiegeln=False):
    oben, mitte, unten = STUFEN[stufe]
    bild.figur(x, y, form, {"H": oben, "W": mitte, "D": unten}, spiegeln)


def bude(bild):
    for x in range(50, B):                                           # Markise, drei Spalten je Streifen
        farbe = MARKISE_R if (x - 50) // 3 % 2 == 0 else MARKISE_W
        bild.rechteck(x, 0, 1, 2, farbe)
    bild.rechteck(50, 2, 3, 7, HOLZ)                                 # Seitenwand und Pfosten, so breit
    bild.rechteck(62, 2, 2, 7, HOLZ)                                 # wie die roten Streifen darüber
    bild.rechteck(50, 9, 14, 6, HOLZ)                                # Tresen
    bild.rechteck(59, 3, 3, 2, LAMPE)                                # Lampe genau über den rohen Würsten:
    bild.rechteck(59, 7, 3, 2, ROH)                                  # drei gleiche Spalten


def grill(bild, f):
    bild.rechteck(18, 13, 1, 2, WANNE)                               # Beine an den Enden (die Spalten
    bild.rechteck(45, 13, 1, 2, WANNE)                               # unter den Würsten bleiben gleich)
    bild.rechteck(18, 12, 28, 1, WANNE)
    bild.setze(18, 11, WANNE)
    bild.setze(45, 11, WANNE)
    bild.rechteck(19, 11, 26, 1, GLUT[f // 5 % 3])
    bild.rechteck(18, ROST_Y, 28, 1, ROST)
    for k, x in enumerate((25, 32, 39)):                             # Fett tropft: kurze Flamme im Rost
        if (f + 17 * k) % 51 in (3, 4, 5):
            bild.setze(x, ROST_Y, FLAMME)


def rauch(bild, f):
    """Drei Wolken, je eine über jeder Wurst: Sie bleiben über den vier gleichen mittleren Spalten
    der Wurst (kostet nur eine neue Spaltenform), werden dabei breiter und blasser."""
    for k in range(3):
        phase = (f + 17 * k) % 51
        if phase >= 36:
            continue
        schritt = phase // 6                                         # 0…5
        dx, breite = ((2, 2), (2, 2), (1, 3), (2, 3), (1, 4), (1, 4))[schritt]
        bild.rechteck(PLATZ[k] + dx, 4 - schritt, breite, 2, RAUCH[schritt // 2])


def wuerste(bild, f):
    """Würste auf dem Rost und die, die herunterfällt."""
    if f < LEGEN:
        for k in range(3):
            wurst(bild, PLATZ[k], 7, 3)
        return
    if f >= FERTIG:
        neu = 0 if f < 140 else 1 if f < 180 else 2 if f < 215 else 3
        wurst(bild, PLATZ[0], 7, 3)
        wurst(bild, PLATZ[1], 7, 3)
        wurst(bild, PLATZ[2], 7, neu)
    else:
        p = max(0, (f - SCHIEBEN) // 3)                              # Reihe rückt 7 Pixel nach links
        wurst(bild, PLATZ[3] - p, 7, 0)
        wurst(bild, PLATZ[2] - p, 7, 3)
        wurst(bild, PLATZ[1] - p, 7, 3)
        if f < KIPPT:
            wurst(bild, PLATZ[0] - p, 7, 3)
    # die Wurst, die über die Kante geht: kippt, überschlägt sich, hüpft und liegt vor dem Hund
    if KIPPT <= f < KIPPT + 3:
        wurst(bild, 13, 7, 3, SCHRAEG)
    elif KIPPT + 3 <= f < KIPPT + 6:
        wurst(bild, 13, 8, 3, HOCH)
    elif KIPPT + 6 <= f < KIPPT + 9:
        wurst(bild, 11, 10, 3, SCHRAEG, spiegeln=True)
    elif KIPPT + 9 <= f < KIPPT + 12:
        wurst(bild, 11, 12, 3)
    elif KIPPT + 12 <= f < KIPPT + 15:
        wurst(bild, 10, 11, 3)
    elif KIPPT + 15 <= f < FRISST:
        wurst(bild, 10, 12, 3)


def griller(bild, f):
    """Stellung je Bild: Ort, Blick, Arm (ruhe, tief, hoch), Ärmellänge, Schritt, Mützenhüpfer."""
    xs, rechts, arm, n, schritt, huepf = HEIM, False, "ruhe", 1, 0, 0
    if HOLEN <= f < TRAGEN:
        rechts = True
        arm = "tief" if f >= GRIFF else "ruhe"
    elif TRAGEN <= f < LEGEN:
        xs = HEIM - max(0, min(2, (f - GEHEN + 1) // 4))
        arm, n = "hoch", 2
        schritt = (f // 4) % 2 if f >= GEHEN else 0
    elif LEGEN <= f < FERTIG:
        p = max(0, (f - SCHIEBEN) // 3)
        xs, n = (52 - p, 2) if p < 7 else (46, 3)
        arm = "tief"
        schritt = (p % 2) if 0 < p < 7 else 0
    elif FERTIG <= f < ZURUECK:
        xs = 46
        huepf = 1 if f in range(103, 107) or f in range(111, 115) else 0
    elif ZURUECK <= f < DAHEIM:
        xs = 46 + (f - ZURUECK + 1) // 4
        rechts = True
        schritt = (f // 4) % 2
    farben = {"w": WEISS, "h": HAUT, "a": AUGE, "r": HEMD, "s": SCHUERZE, "b": HOSE}
    bild.figur(xs - 1, 6, GRILLER[3:], farben, rechts)
    bild.figur(xs - 1, 3 - huepf, GRILLER[:3], farben, rechts)
    bild.figur(xs - 1, 12, BEINE[schritt], farben, rechts)
    r = 1 if rechts else -1                                          # Richtung des Arms
    a = xs + 3 if rechts else xs - 1                                 # erste Spalte vor dem Körper
    if arm == "tief":                                              # Arm waagerecht in Rosthöhe
        for i in range(n):
            bild.setze(a + r * i, 8, HEMD)
        bild.setze(a + r * n, 8, HAUT)
        for i in range(5):
            bild.setze(a + r * (n + 1 + i), 8, ZANGE)
    elif arm == "hoch":                                              # Arm schräg hoch, Wurst an der Zange
        bild.setze(a, 8, HEMD)
        bild.setze(a + r, 7, HEMD)
        bild.setze(a + 2 * r, 6, HAUT)
        wurst(bild, xs - 12, 5, 0)
        for i in range(5):
            bild.setze(a + r * (3 + i), 6, ZANGE)


def hund(bild, f):
    farben = {"w": FELL, "b": OHR, "k": (0, 0, 0), "c": ROT, "t": FELL}
    x = HUND_X
    if 86 <= f < SCHNAPP:                                            # aufgesprungen, wedelt schnell
        bild.figur(x, 8, STEH, farben)
        bild.setze(x, 10, FELL)
        bild.setze(x, 9 if f // 2 % 2 else 11, FELL)
    elif SCHNAPP <= f < FRISST:                                      # Kopf unten an der Wurst
        bild.figur(x, 8, BEUG, farben)
        bild.setze(x, 10, FELL)
        bild.setze(x, 9 if f // 2 % 2 else 11, FELL)
    else:
        if FRISST <= f < SATT:                                       # Wurst im Maul, wird kürzer
            k = max(0, (f - 129) // 8)
            for dy, zeile in enumerate(WURST):
                for dx, c in enumerate(zeile):
                    if c != "." and 9 - k + dx >= 10:
                        bild.setze(9 - k + dx, 8 + dy, STUFEN[3]["HWD".index(c)])
        bild.figur(x, 7, SITZ, farben)
        schnell = FRISST <= f < RUHE
        hoch = f // 2 % 2 if schnell else f % 17 >= 9
        if hoch:
            bild.setze(x, 12, FELL)
            bild.setze(x, 11, FELL)
        else:
            bild.setze(x, 14, FELL)
        if SATT <= f < RUHE and f // 4 % 2:                          # leckt sich die Schnauze
            bild.setze(x + 9, 9, ZUNGE)
            bild.setze(x + 10, 8, ZUNGE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, 15, B, 1, BODEN)
        bude(bild)
        grill(bild, f)
        rauch(bild, f)
        wuerste(bild, f)
        griller(bild, f)
        hund(bild, f)
        liste.append(bild)
    return liste
