"""Schlitten-Waschanlage: Die ganze Matrix ist die Waschhalle beim Weihnachtsmann (Decke, Boden,
dunkle Wand), der Schlitten ist die Hauptfigur und füllt die Mitte. Er rollt matt und fleckig von
links herein und hält, die Lampe springt auf Rot. Aus der Decke fällt Schaum, auf dem Schlitten
wächst ein weißer Schaumberg. Dann fahren zwei drehende Bürstenwalzen (blau von links, grün von
rechts) über ihn zur Mitte, schrubben hin und her und fahren wieder hinaus: Wo sie waren, ist der
Schlitten leuchtend rot mit goldenem Rand und blanken Kufen, nur ein paar Schaumflocken kleben
noch. Wasser spült sie von oben nach unten ab (Pfütze am Boden), ein heller Glanz läuft einmal
über den Lack, es funkelt, die Lampe wird grün und der Schlitten rollt nach rechts hinaus. Die
Halle ist kurz leer, dann kommt der nächste schmutzige Schlitten – 255 Bilder, ohne Sprung.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Decke, Wand und Boden als durchgehende Zeilen (alle
Spalten gleich), der Schlitten mit langem geradem Mittelteil (elf gleiche Spalten), Schaum in
Paaren gleicher Spalten, Walzen mit kurzem Muster, Wasser nur in fünf Spalten. Kein Braun: Der
Schmutz ist mattes Dunkelrot mit grauen Flecken, sauber ist kräftiges Rot, Gelbgold und Stahlblau.

0–36     der schmutzige Schlitten rollt herein und hält, Lampe rot
44–76    Schaum fällt aus der Decke, der Schaumberg wächst
76–151   die Walzen fahren zur Mitte, schrubben hin und her und fahren hinaus – dahinter ist er sauber
152–184  Wasser spült die Schaumflocken ab, Pfütze
184–200  die Pfütze geht zurück, ein Glanz läuft über den Schlitten
200–222  er funkelt, Lampe grün
222–250  er rollt hinaus; 250–254 leere Halle
"""
from basis import B, WEISS, Bild

NAME = "schlitten_waschanlage"
TITEL = "Schlitten in der Waschanlage"
MODELL = "Fable xhigh"

WAND = (0, 6, 44)                              # große Fläche, nur schwach sichtbar
DECKE, DECKE_UNTEN = (60, 66, 95), (26, 29, 50)
BODEN, BODEN_UNTEN = (72, 78, 112), (24, 27, 48)
LAMPE_ROT, LAMPE_GRUEN = (255, 0, 0), (0, 230, 0)

# Schlitten von der Seite, Blick nach rechts: R Kasten, G Goldrand, S Strebe, K Kufe
SCHLITTEN = ["GG......................",
             "RRG.....................",
             ".RRG..............GG....",
             ".RRRG............GRRG...",
             ".RRRRGGGGGGGGGGGGRRRR...",
             ".RRRRRRRRRRRRRRRRRRRR...",
             ".RRRRRRRRRRRRRRRRRRR..K.",
             "..RRRRRRRRRRRRRRRRR....K",
             "....S.........S.......K.",
             "KKKKKKKKKKKKKKKKKKKKKK.."]
BREIT, HOCH = len(SCHLITTEN[0]), len(SCHLITTEN)
assert all(len(z) == BREIT for z in SCHLITTEN)
OBEN = [min((r for r in range(HOCH) if SCHLITTEN[r][c] != "."), default=HOCH) for c in range(BREIT)]

SAUBER = {"R": (255, 0, 0), "G": (255, 200, 0), "S": (200, 130, 0), "K": (200, 215, 255)}
SCHMUTZ = {"R": (84, 6, 8), "G": (74, 62, 30), "S": (50, 44, 30), "K": (62, 62, 74)}
FLECK = (86, 84, 70)                           # grauer Dreck auf dem matten Rot
MATSCH = (120, 125, 140)                       # Schneematsch an den Kufen
GLANZLICHT = (255, 120, 120)                   # heller Streifen im sauberen Lack
FLECKEN = [(2, 3), (3, 3), (2, 4), (7, 5), (8, 5), (9, 5), (8, 6), (9, 6), (4, 7), (5, 7),
           (13, 6), (14, 6), (14, 5), (18, 5), (19, 5), (18, 3)]
MATSCHSTELLEN = [(6, 9), (7, 9), (7, 8), (16, 9), (17, 9), (18, 9), (17, 8)]

# Schaumberg: Dicke über dem Rand je Spalte (Paare gleicher Spalten), dazu Nasen, die herunterlaufen
SCHAUM_DICKE = [1, 2, 1, 2, 2, 3, 3, 2, 2, 3, 3, 3, 2, 2, 3, 3, 2, 2, 2, 2, 1, 0, 0, 0]
SCHAUM_NASEN = (3, 9, 10, 15)
SCHAUMFLOCKEN = [(1, 1), (3, 4), (6, 5), (9, 4), (8, 7), (12, 6), (14, 4), (16, 5), (19, 3), (18, 6), (11, 9)]
SCHAUMBLAU = (170, 215, 255)
DUESEN = (2, 6, 10, 14, 18)                    # Spalten im Schlitten, über denen es sprüht
WASSER = (70, 180, 255)
PFUETZE = (0, 90, 230)

BLAU_W = ((0, 70, 255), (130, 200, 255), (0, 30, 140))          # Walze: Grund, Borste hell, Rand dunkel
GRUEN_W = ((0, 200, 40), (170, 255, 120), (0, 90, 20))
FUNKEN = [(1, 1, 0), (18, 3, 7), (9, 5, 14), (22, 7, 3)]         # Spalte, Zeile, Versatz
STERN = (255, 240, 150)

EIN, SCHAUM, BUERSTE, SPUELEN, GLANZ, FUNKELN, AUS, ENDE = 36, 44, 76, 148, 182, 198, 222, 250
PARK, MITTE, WALZEN_ZEIT = 2, 29, 69          # Walzenmitte geparkt und am weitesten innen; Dauer des Bürstens
HALT, SY = 20, 4                               # Halteplatz (linke Spalte) und oberste Zeile des Schlittens


def schlitten_x(f):
    """Rollt bremsend herein, steht, rollt beschleunigend hinaus."""
    if f < EIN:
        t = f / EIN
        return round(-BREIT + (HALT + BREIT) * (1 - (1 - t) ** 2))
    if f < AUS:
        return HALT
    t = (f - AUS) / (ENDE - AUS)
    return round(HALT + (B - HALT) * t * t)


def walze_x(f):
    """Mitte der blauen Walze (die grüne spiegelt): vom Parkplatz am Rand bis zur Mitte, ein Stück
    zurück, wieder vor und zügig zurück an den Rand."""
    t = f - BUERSTE
    if t < 0 or t >= WALZEN_ZEIT:
        return PARK
    if t < 27:
        return PARK + t
    if t < 39:
        return MITTE - (t - 27)
    if t < 51:
        return MITTE - 12 + (t - 39)
    return round(MITTE - (t - 51) * 1.5)


def walze(bild, cx, f, farben, richtung, dreht):
    """Stehende Walze, fünf Spalten breit: schräge helle Borstenstreifen wandern, der Rand franst
    aus; geparkt steht das Muster still."""
    grund, hell, rand = farben
    ph = f // 2 if dreht else 0
    for y in range(2, 14):
        for d in range(-2, 3):
            if abs(d) == 2 and (y + ph) % 2:
                continue
            if (richtung * d + y + ph) % 4 == 0:
                farbe = hell
            else:
                farbe = rand if abs(d) == 2 else grund
            bild.setze(cx + d, y, farbe)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 0, B, 1, DECKE)
        bild.rechteck(0, 1, B, 1, DECKE_UNTEN)
        bild.rechteck(0, 14, B, 1, BODEN)
        bild.rechteck(0, 15, B, 1, BODEN_UNTEN)
        bild.rechteck(54, 2, 2, 2, LAMPE_ROT if EIN <= f < FUNKELN else LAMPE_GRUEN)

        sx = schlitten_x(f)
        xb = walze_x(f)
        # bis wohin die Walzen schon geschrubbt haben (blau von links, grün von rechts)
        dreht = BUERSTE - 6 <= f < BUERSTE + WALZEN_ZEIT + 4
        if f < BUERSTE:
            links, rechts = -99, 99
        else:
            weit = PARK + min(f - BUERSTE, 27)
            links, rechts = weit + 2, 61 - weit
        schmutzig = f < BUERSTE + 27

        def sauber(x):
            return not schmutzig or x <= links or x >= rechts

        # Schlitten
        for r, zeile in enumerate(SCHLITTEN):
            for c, z in enumerate(zeile):
                if z != ".":
                    x = sx + c
                    bild.setze(x, SY + r, (SAUBER if sauber(x) else SCHMUTZ)[z])
        for c in range(2, 9):
            if sauber(sx + c):
                bild.setze(sx + c, SY + 5, GLANZLICHT)
        for c, r in FLECKEN:
            if not sauber(sx + c):
                bild.setze(sx + c, SY + r, FLECK)
        for c, r in MATSCHSTELLEN:
            if not sauber(sx + c):
                bild.setze(sx + c, SY + r, MATSCH)

        # Schaum: Tropfen aus der Decke, der Berg wächst; hinter den Walzen bleiben nur Flocken
        if SCHAUM <= f < SPUELEN:
            g = min(1.0, (f - SCHAUM) / (BUERSTE - SCHAUM - 6))
            for c in range(BREIT):
                x = sx + c
                if SCHAUM_DICKE[c] and not sauber(x):
                    n = round((SCHAUM_DICKE[c] + 1) * g)
                    for k in range(n):
                        bild.setze(x, SY + OBEN[c] - k, WEISS)
                    if n > 2:
                        bild.setze(x, SY + OBEN[c] - n + 2, SCHAUMBLAU if c % 4 == 1 else WEISS)
                    if g >= 1 and c in SCHAUM_NASEN:
                        bild.setze(x, SY + OBEN[c] + 1, WEISS)
            if f < BUERSTE - 4:
                for i, c in enumerate(DUESEN):
                    y = 2 + (f + i * 2) % 5
                    if y < SY + OBEN[c] - round((SCHAUM_DICKE[c] + 1) * g):
                        bild.setze(sx + c, y, WEISS)
        if BUERSTE <= f < GLANZ:
            vorn = (f - SPUELEN) / (GLANZ - SPUELEN - 6) * (HOCH + 1) if f >= SPUELEN else -1
            for c, r in SCHAUMFLOCKEN:
                if sauber(sx + c) and r >= vorn:
                    bild.setze(sx + c, SY + r, WEISS)

        # Spülen: Wasserstrahlen aus der Decke, Spritzer, Pfütze unter dem Schlitten
        if SPUELEN <= f < GLANZ - 4:
            for i, c in enumerate(DUESEN):
                for y in range(2, SY + OBEN[c]):
                    if (y - f + i) % 3 != 2:
                        bild.setze(sx + c, y, WASSER)
                bild.setze(sx + c + (1 if (f + i) % 2 else -1), SY + OBEN[c] - 1, WEISS)
        if SPUELEN + 4 <= f < FUNKELN:
            halb = min(13, (f - SPUELEN - 4) // 2, (FUNKELN - f))
            bild.rechteck(sx + 11 - halb, 14, 2 * halb + 1, 1, PFUETZE)

        # Glanz: ein schräger heller Streifen läuft einmal über den Lack
        if GLANZ <= f < FUNKELN:
            p = (f - GLANZ) * 2.3 - 2
            for r, zeile in enumerate(SCHLITTEN):
                for c, z in enumerate(zeile):
                    if z != "." and 0 <= c + r - p < 2:
                        bild.setze(sx + c, SY + r, WEISS)

        # Walzen vor dem Schlitten
        walze(bild, xb, f, BLAU_W, 1, dreht)
        walze(bild, 63 - xb, f, GRUEN_W, -1, dreht)
        if xb + 2 >= sx and dreht:                                   # Schaum fliegt von den Borsten
            for k, (dx, y) in enumerate(((3, 3 + f * 5 % 9), (-3, 4 + f * 3 % 8))):
                if (f + k) % 3:
                    bild.setze(xb + dx, y, WEISS)
                    bild.setze(63 - xb - dx, y + 1 - 2 * k, WEISS)

        # Funkeln: kleine Sterne blitzen nacheinander auf, auch beim Hinausrollen
        if FUNKELN <= f < ENDE:
            for c, r, versatz in FUNKEN:
                t = (f - FUNKELN - versatz) % 21
                if f - FUNKELN >= versatz and t < 7:
                    x, y = sx + c, SY + r
                    if 1 <= t <= 5:
                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            bild.setze(x + dx, y + dy, WEISS if 2 <= t <= 4 else STERN)
                            if 2 <= t <= 4:
                                bild.setze(x + 2 * dx, y + 2 * dy, STERN)
                    bild.setze(x, y, WEISS)
        liste.append(bild)
    return liste
