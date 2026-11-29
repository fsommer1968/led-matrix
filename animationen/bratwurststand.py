"""Bratwurststand: Abend auf dem Weihnachtsmarkt. An einem Galgen hängt über der Holzkohle der
Schwenkgrill, darauf brutzeln vier dunkelrote Würste mit hellen Grillstreifen, die Glut leuchtet
kräftig rot, Rauch steigt in wenigen Stufen auf. Der Griller mit Kochmütze steht neben dem Rost und
wendet die Würste mit der langen Zange, hinter ihm die kleine Bude mit Lämpchen und der Schüssel mit
frischen Würsten. Links wartet schon ein Dackel mit rotem Halsband. Der Griller gibt dem Rost einen
Schubs, er schwingt weit aus und kippt dabei, die vordere Wurst rollt Stück für Stück über den Rand
und fällt – der Dackel springt hoch, schnappt sie im Flug und trottet mit wedelndem Schwanz
zufrieden davon. Der Griller schaut verdutzt hinterher (die Mütze hüpft), holt aus der Schüssel
eine rohe Wurst, legt sie auf und wendet weiter; sie bräunt, der Dackel kommt zurück und wartet
wieder. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein Galgen aus geraden Balken statt eines Dreibeins
(schräge Beine kosteten über 60 Bytes je Bild), senkrechte Ketten, quer gestreifte Würste (schräge
Streifen machen jede Spalte anders), eine einfarbig atmende Glut mit zwei Flämmchen, glatter
Schneeboden, die Bude aus gleichen Spalten, zwei Lämpchen, kein Stern, kein Schneefall, zwei kleine
Rauchfahnen; in Ruhe hängt die Zange senkrecht vor der Schürze. Jede neue Spaltenform kostet rund
fünf Bytes. Das Pendeln des Rosts läuft im Takt 17, Glut, Rauch und Lämpchen in Takten, die in 255
aufgehen (die Glut behält am Rundenende einen Takt länger ihre Farbe); die alten Würste werden in der
Runde je zweimal gewendet, die frische einmal.
"""
import math

from basis import B, GELB, HAUT, HELLBLAU, NACHTBLAU, ROT, WEISS, Bild

NAME = "bratwurststand"
TITEL = "Bratwurst für den Dackel"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# Farben (Holz und Fell sehr dunkel, sonst leuchten sie auf den LEDs orange)
KANTE = (150, 160, 200)                        # Schnee: Oberkante, darunter gedämpft
BODEN = (95, 105, 155)
DACHSCHNEE = (190, 200, 235)
BALKEN = (66, 34, 8)                           # Dachrand und Pfosten
WAND = (33, 11, 0)                             # Rückwand der Bude
TRESEN = (90, 46, 10)
FRONT = (49, 19, 0)
SCHUESSEL = (130, 135, 165)
KETTE = (105, 105, 125)
GALGEN = (80, 80, 100)                         # Eisen
ROST = (165, 165, 185)
SCHALE = (60, 60, 75)                          # Feuerschale
GLUT = [(120, 0, 0), (210, 0, 0), (255, 40, 0)]                      # drei deutliche Stufen
FLAMME = (255, 120, 0)
WURST = (140, 0, 18)                           # dunkelrot …
STREIFEN = (255, 140, 110)                     # … mit hellen Grillstreifen
ROH = (230, 120, 130)                          # frische Wurst, blass
HALB = (190, 40, 55)
RAUCH = [(175, 175, 195), (110, 110, 130), (60, 60, 75)]               # frisch, mittel, verweht
ZANGE = (180, 180, 200)
HOSE = (40, 40, 60)
LAMPEN = [GELB, HELLBLAU, ROT]

# Lage
BODEN_Y = 11                                   # Schneekante, darunter Boden
ROST_L, ROST_R, ROST_Y = 13, 33, 7             # Rost (pendelt um dx)
SLOTS = [14, 19, 24, 29]                       # Würste: linke Spalte (4 breit, 2 hoch), auf dem Rost
MAST = 36                                      # Galgen: Mast, oben der Arm nach links
HUETTE = 47                                    # linker Pfosten der Bude
SCHUESSEL_X = 51
G_RUHE = 39                                    # Griller: Spalte der Nase in Ruhe (Blick nach links)
D_X = 1                                        # Dackel wartet hier (linke Spalte)

# Wurstmuster: zwei Seiten, s = Grillstreifen (quer, wie die Stäbe des Rosts), r = Wurst
SEITE = [["rsrr", "rsrr"], ["rrsr", "rrsr"]]
WURST_GLATT = ["rrrr", "rrrr"]

# Griller (Blick nach links), 5 breit, Zeilen 2 bis 15: m Kochmütze, h Gesicht, a Auge, j Jacke,
# s Schürze, b Hose
GRILLER = [".mmmm", ".mmmm", ".mmmm", ".ahhh", "hhhhh", ".hhhh", ".jjjj", ".ssss", ".ssss", ".ssss",
           ".ssss", ".bbbb", ".bbbb", ".bbbb"]
G_FARBEN = {"m": WEISS, "h": HAUT, "a": (40, 20, 10), "j": ROT, "s": (175, 180, 210), "b": HOSE,
            "o": (90, 0, 0), "w": WEISS, "H": (49, 19, 0)}

# Dackel (Blick nach rechts), 10 breit, 5 hoch: f Fell, d dunkel (Ohr, Läufe), r Halsband, a Auge
DACKEL = [".......fa.", "t.....rfff", ".ffffffd..", ".ffffff...", ".d.d.d.d.."]
DACKEL_B = [".......fa.", "......rfff", "tffffffd..", ".ffffff...", ".d.d.d.d.."]
DACKEL_TROTT = [".......fa.", "t.....rfff", ".ffffffd..", ".ffffff...", "..dd..dd.."]
DACKEL_SPRUNG = [".......fa.", "......rfff", "tffffffd..", ".ffffff...", "d.......d."]
D_FARBEN = {"f": (49, 19, 0), "t": (49, 19, 0), "d": (33, 11, 0), "r": (255, 0, 40), "a": (0, 0, 0)}

# Zeitplan
WENDEN = [(6, 3), (22, 2), (38, 1), (190, 3), (206, 0), (222, 2), (238, 1)]   # Bild, Wurst
WENDE_DAUER = 14
T_SCHUBS = 54                                  # Zange schiebt den Rost an
T_WEIT, T_RUHIG, T_STILL = 62, 92, 122         # Ausschlag wächst, bleibt, klingt ab
T_ROLLT = 70                                   # ab hier rollt die vordere Wurst, wenn der Rost kippt
T_HOLT = 130                                   # Griller holt eine frische Wurst aus der Schüssel
T_LEGT = 164                                   # … legt sie auf
T_HALB = 188                                   # die frische Wurst bräunt, beim Wenden (206) ist sie gar
T_KOMMT, T_DA = 192, 232                       # Dackel kommt zurück


def ausschlag(f):
    if f < T_WEIT:
        return 1
    if f < T_WEIT + 8:
        return 1 + 2 * (f - T_WEIT) / 8
    if f < T_RUHIG:
        return 3
    if f < T_STILL:
        return 3 - 2 * (f - T_RUHIG) / (T_STILL - T_RUHIG)
    return 1


def pendel(f):
    return round(ausschlag(f) * math.sin(2 * math.pi * f / 17))


def kippt(f):
    return pendel(f) <= -2


def roll_verlauf():
    """Rollweg der vorderen Wurst je Bild (Spalten nach links) und das Bild, in dem sie abfällt."""
    weg, w, fall = [], 0, None
    for f in range(RUNDE):
        if fall is None and f >= T_ROLLT and kippt(f) and f % 3 == 0:
            w -= 1                                                   # eine Spalte je drei Bilder
            if w <= -4:
                fall = f
        weg.append(w)
    return weg, fall


ROLLWEG, T_FAELLT = roll_verlauf()
FALL_X = SLOTS[0] + pendel(T_FAELLT) - 4       # linke Spalte der Wurst beim Abrollen
FALL_Y = ROST_Y - 1                            # obere Zeile (gekippt)


def fall_pos(t):
    return FALL_X - 0.25 * t, FALL_Y + 0.2 * t * t


# Fangen: der Dackel springt so ab, dass sein Maul (Spalte 8 bis 11, Zeile 2 der Figur) die Wurst trifft
T_FANG = T_FAELLT + next(t for t in range(20) if fall_pos(t)[1] >= 8)
FANG_X = round(fall_pos(T_FANG - T_FAELLT)[0]) - 8      # linke Spalte des Dackels beim Fang
FANG_Y = round(fall_pos(T_FANG - T_FAELLT)[1]) - 2      # oberste Zeile beim Fang
T_SPRUNG = T_FANG - 3
T_LANDET = T_FANG + 4
T_TROTTET = T_LANDET + 14                      # trottet davon
T_VERDUTZT = T_FANG + 40


def wende_zustand(f, i):
    """→ (Seite, angehoben?) der Wurst i; jede Wurst wird in der Runde gerade oft gewendet."""
    seite, hoch = 0, 0
    for start, k in WENDEN:
        if k == i and i > 0:
            t = f - start
            if t >= 8:
                seite ^= 1
            elif 6 <= t < 8:
                hoch = 1
        elif k == i and 6 <= f - start < 8:
            hoch = 1
    return seite, hoch


def mischen_xy(a, b, t):
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


RUHE_SPITZE = (G_RUHE, 12)                     # Zange hängt vor der Schürze


def zange(f, dx):
    """→ (Nase des Grillers, Zangenspitze (x, y), dreht sich zur Schüssel?)."""
    for start, k in WENDEN:
        t = f - start
        if 0 <= t < WENDE_DAUER:
            ziel = (SLOTS[k] + dx + 2, 5)
            stand = G_RUHE - (4 if k < 2 else 3 if k == 2 else 1)
            if t < 4:                                                # geht hin, Zange hoch
                a = t / 4
                return round(G_RUHE + (stand - G_RUHE) * a), mischen_xy(RUHE_SPITZE, (ziel[0], 4), a), False
            if t < 10:                                               # greift, hebt, wendet, legt ab
                return stand, (ziel[0], 4 if 6 <= t < 8 else 5), False
            a = (t - 10) / 4
            return round(stand + (G_RUHE - stand) * a), mischen_xy((ziel[0], 5), RUHE_SPITZE, a), False
    t = f - T_SCHUBS
    if 0 <= t < 10:                                                  # schubst den Rost am rechten Ende an
        x = ROST_R + dx + 1 + (-1 if 3 <= t < 6 else 0)
        return G_RUHE, (x, ROST_Y), False
    t = f - T_HOLT
    if 0 <= t < 14:                                                  # dreht sich zur Schüssel um
        return G_RUHE, (SCHUESSEL_X + 2, 5 if 4 <= t < 9 else 4), True
    if T_HOLT + 14 <= f < T_LEGT + 4:                                # geht mit der rohen Wurst zum Rost
        a = min(1, (f - T_HOLT - 14) / (T_LEGT - T_HOLT - 14))
        return round(G_RUHE - 3 * a), (round(SLOTS[0] + dx + 2 + (1 - a) * 8), 4), False
    t = f - (T_LEGT + 4)
    if 0 <= t < 6:
        a = t / 6
        return round(G_RUHE - 3 + 3 * a), mischen_xy((SLOTS[0] + dx + 2, 4), RUHE_SPITZE, a), False
    return G_RUHE, RUHE_SPITZE, False


def wurst(bild, x, y, muster, farbe_r):
    for dy, zeile in enumerate(muster):
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(x + dx, y + dy, STREIFEN if c == "s" else farbe_r)


def hintergrund(bild, f):
    """Bude, Boden, Galgen, Feuerschale mit Glut."""
    bild.rechteck(HUETTE - 1, 0, B - HUETTE + 1, 1, DACHSCHNEE)
    bild.rechteck(HUETTE - 1, 1, B - HUETTE + 1, 1, BALKEN)
    bild.rechteck(HUETTE + 1, 2, B - HUETTE - 2, 6, WAND)
    for k, x in enumerate((HUETTE + 5, HUETTE + 7)):               # zwei Lämpchen, ruhen abwechselnd
        bild.setze(x, 2, LAMPEN[k] if (f // 17) % 5 != k else (60, 50, 30))
    for x in (HUETTE, B - 1):
        bild.rechteck(x, 2, 1, 9, BALKEN)
    bild.rechteck(HUETTE, 8, B - HUETTE, 1, TRESEN)
    bild.rechteck(HUETTE, 9, B - HUETTE, 2, FRONT)
    bild.rechteck(SCHUESSEL_X, 7, 4, 1, SCHUESSEL)                  # Schüssel mit frischen Würsten
    bild.rechteck(0, BODEN_Y, B, 1, KANTE)
    bild.rechteck(0, BODEN_Y + 1, B, 16 - BODEN_Y - 1, BODEN)
    bild.rechteck(MAST, 0, 1, BODEN_Y, GALGEN)                       # Galgen
    bild.rechteck(ROST_L - 1, 0, MAST - ROST_L + 1, 1, GALGEN)
    bild.rechteck(ROST_L + 1, 10, ROST_R - ROST_L - 1, 1, SCHALE)    # Feuerschale
    bild.rechteck(ROST_L + 1, 9, ROST_R - ROST_L - 1, 1, GLUT[1 + (f // 17) % 2])   # Glut atmet
    for k, x in enumerate((ROST_L + 5, ROST_L + 12)):                # zwei Flämmchen züngeln
        if (f // 3 + 2 * k) % 5 < 2:
            bild.setze(x + (f // 15) % 2, 8, FLAMME)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        hintergrund(bild, f)
        dx = pendel(f)
        schief = kippt(f)

        # Rost an zwei Ketten (pendelt, kippt bei großem Ausschlag links ab)
        mitte = (ROST_L + ROST_R) // 2 + dx
        links_y = ROST_Y + (1 if schief else 0)
        bild.rechteck(ROST_L + dx + 1, 1, 1, links_y - 1, KETTE)
        bild.rechteck(ROST_R + dx - 1, 1, 1, ROST_Y - 1, KETTE)
        bild.rechteck(ROST_L + dx, links_y, mitte - ROST_L - dx, 1, ROST)
        bild.rechteck(mitte, ROST_Y, ROST_R + dx - mitte + 1, 1, ROST)

        # Würste
        for i, sx in enumerate(SLOTS):
            x = sx + dx
            y = ROST_Y - 2 + (1 if schief and x < mitte else 0)
            seite, hoch = wende_zustand(f, i)
            farbe, muster = WURST, SEITE[seite]
            if i == 0:
                if T_FAELLT <= f < T_LEGT:
                    continue                                          # liegt nicht auf dem Rost
                if T_ROLLT <= f < T_FAELLT:
                    x += ROLLWEG[f]
                    muster = SEITE[(-ROLLWEG[f]) % 2]                 # rollt: Streifen wandern
                elif T_LEGT <= f < WENDEN[4][0] + 8:                  # frisch aufgelegt, bräunt
                    farbe, muster = (ROH if f < T_HALB else HALB), WURST_GLATT
            wurst(bild, x, y - hoch, muster, farbe)

        # Rauch: zwei Fahnen, je 17 Bilder, steigt in drei Stufen und verweht nach rechts
        for quelle, phase in ((1, 0), (3, 8)):
            t = (f + phase) % 17
            ry = ROST_Y - 3 - t // 4
            if ry >= 1:
                rx = SLOTS[quelle] + dx + 1 + t // 6
                bild.setze(rx, ry, RAUCH[min(2, t // 6)])

        # Fallende Wurst (überschlägt sich)
        if T_FAELLT <= f < T_FANG:
            px, py = fall_pos(f - T_FAELLT)
            muster = ["rs..", ".rr."] if (f - T_FAELLT) % 2 else SEITE[1]
            wurst(bild, round(px), round(py), muster, WURST)

        dackel(bild, f)
        griller(bild, f, dx)
        liste.append(bild)
    return liste


def dackel(bild, f):
    wedelt = (f // 4) % 2
    if T_SPRUNG <= f < T_LANDET:                                     # springt und schnappt
        t = f - T_SPRUNG
        hoehe = [1, 2, 3, 3, 2, 1, 0][t]
        x = round(D_X + (FANG_X - D_X) * min(1, t / 3))
        y = BODEN_Y - round((BODEN_Y - FANG_Y) * hoehe / 3)
        bild.figur(x, y, DACKEL_SPRUNG, D_FARBEN)
        if f >= T_FANG:
            wurst(bild, x + 8, y + 2, ["rsrr"], WURST)
        return
    if T_LANDET <= f < T_TROTTET:                                    # steht stolz mit der Wurst
        bild.figur(FANG_X, BODEN_Y, DACKEL if (f // 2) % 2 else DACKEL_B, D_FARBEN)
        wurst(bild, FANG_X + 8, BODEN_Y + 2, ["rsrr"], WURST)
        return
    if T_TROTTET <= f < T_KOMMT:                                     # trottet nach links davon
        x = round(FANG_X - (f - T_TROTTET) * 0.3)
        if x > -11:
            bild.figur(x, BODEN_Y, DACKEL_TROTT if (f // 3) % 2 else DACKEL_B, D_FARBEN, spiegeln=True)
            wurst(bild, x - 2, BODEN_Y + 2, ["rrsr"], WURST)
        return
    if T_KOMMT <= f < T_DA:                                          # kommt zurück
        x = round(-11 + (D_X + 11) * (f - T_KOMMT) / (T_DA - T_KOMMT))
        bild.figur(x, BODEN_Y, DACKEL_TROTT if (f // 3) % 2 else DACKEL, D_FARBEN)
        return
    bild.figur(D_X, BODEN_Y, DACKEL if wedelt else DACKEL_B, D_FARBEN)  # wartet und wedelt


def griller(bild, f, dx):
    nase, (zx, zy), rechts = zange(f, dx)
    zeilen = list(GRILLER)
    if T_FANG <= f < T_VERDUTZT:                                     # verdutzt: große Augen, Mund offen
        zeilen[3] = ".wahh"
        zeilen[5] = ".ohhh"
    if rechts:
        bild.figur(nase, 2, zeilen, G_FARBEN, spiegeln=True)
        hand, schritt = nase + 5, 1
    else:
        if T_FANG <= f < T_FANG + 6:                                 # die Mütze hüpft
            bild.figur(nase, 1, zeilen[:3] + [".HHHH"], G_FARBEN)
            bild.figur(nase, 5, zeilen[3:], G_FARBEN)
        else:
            bild.figur(nase, 2, zeilen, G_FARBEN)
        hand, schritt = nase - 1, -1
    if (zx, zy) == RUHE_SPITZE:                                      # in Ruhe: Zange hängt vor der Schürze
        bild.setze(nase, 9, HAUT)
        bild.rechteck(nase, 10, 1, 3, ZANGE)
        return
    bild.setze(hand, 9, HAUT)
    bild.linie(hand + schritt, 9, round(zx), round(zy), ZANGE)
    if T_HOLT + 9 <= f < T_LEGT:                                     # rohe Wurst in der Zange
        bild.rechteck(round(zx) - 1, round(zy) + 1, 4, 1, ROH)
