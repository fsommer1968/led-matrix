"""Mit dem Bollenhut zur Kirche: Eine Schwarzwälderin in Tracht (schwarzer Samt, weißer Kragen,
weiße Ärmel) mit dem großen weißen Bollenhut stapft von links durch den Schnee, bei jedem Schritt
wippen die roten Bollen eine nach der anderen. Rechts steht die Dorfkirche, im Zwiebelturm dahinter
läutet die Glocke. Vor dem Portal klopft sie sich den Schnee von den Stiefeln, dass die Bollen
hüpfen; die Tür geht auf, warmes Licht fällt auf den Schnee, sie tritt ein, die Tür schließt sich und
die Fenster glühen auf – 255 Bilder, die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein glatter Hügel hinten, Kirche aus Rechtecken,
drei Sterne, vier Flocken und keine Fußspuren (die kosteten 5 KB). Licht in Tür und Fenstern und
der Schein auf dem Schnee ändern nur Farben und kosten darum kaum Speicher.
"""
import math

from basis import B, HAUT, NACHTBLAU, ROT, WEISS, Bild, dimmen, mischen

NAME = "bollenhut"
TITEL = "Mit dem Bollenhut zur Kirche"
MODELL = "Opus 5.5 hoch"

KANTE = (215, 225, 250)                        # Oberkante der Schneedecke
BODEN = (78, 90, 140)
HUEGEL = (40, 46, 82)                          # Hügel hinten, gedämpft
HUEGEL_KANTE = (90, 100, 150)
STERN = (255, 240, 200)
STERNE = [(5, 1, 0, 51), (30, 0, 20, 85), (41, 2, 40, 51)]            # x, y, Phase, Periode (teilt 255)
MOND = (240, 230, 175)
FLOCKE = (150, 160, 200)
FLOCKEN = [(12, 0, 3), (26, 7, 4), (37, 12, 3), (60, 4, 5)]           # x, Phase, Tempo in 1/15 je Bild

# Kirche
MAUER = (74, 64, 100)
DACHSCHNEE = (150, 160, 205)
ZWIEBEL = (0, 100, 80)                         # Kupferdach, grün
KREUZ = (255, 170, 0)
TUER_ZU = (33, 11, 0)                          # Holztür (BRAUN), auf heller Mauer
LICHT = (255, 190, 60)
SCHALL = (14, 6, 0)
FENSTER_DUNKEL = (60, 30, 0)
FENSTER_HELL = (255, 160, 30)
SCHEIN = (255, 200, 120)

# Frau (Blick nach rechts): w Hut/Ärmel, s Haar, h Haut, a Auge, c Kragen, j Samtjacke, r Rock, b Stiefel
SAMT = (24, 24, 58)
ROCK = (20, 14, 48)
HAAR = (12, 6, 0)
AUGE = (50, 25, 10)
STIEFEL = (14, 8, 2)
KOERPER = ["wwwwwwwww",
           "...shhh..",
           "...shah..",
           "...jccj..",
           "...jjjwh.",
           "..jjjjw..",
           "..rrrrrr.",
           ".rrrrrrr."]
FUESSE = ["..bb..bb.", "...bbbb..", "...bb...."]      # Schritt, Füße zusammen, vorderer Fuß gehoben
FARBEN = {"w": WEISS, "s": HAAR, "h": HAUT, "a": AUGE, "c": WEISS, "j": SAMT, "r": ROCK, "b": STIEFEL}
BOLLEN_HINTEN = (120, 0, 10)
BOLLEN_X = [0, 3, 6]                           # drei Bollen vorn, je 2×2, auf der Krempe
KOPF_Y = 5                                     # Zeile der Krempe

# Ablauf
SCHRITT = 3                                    # alle drei Bilder ein Pixel
X0 = -9
HALT = 150                                     # hier steht sie vor der Tür (x = 41)
STAMPF_VON, STAMPF_BIS = 6, 24                 # ab HALT: Schnee von den Stiefeln klopfen
TUER_AUF = 176
HINEIN = 186                                   # geht hinein
TUER_ZU_AB = 216

GIEBEL_X = 51                                  # Mitte der Giebelwand (Spalten 46 … 56)
TUER_X0, TUER_X1, TUER_Y = 49, 53, 4           # Portal (Spalten, oberste Zeile mit dem Rundbogen)
TURM_X = 57                                    # Turm dahinter: Spalten 57 … 63
GLOCKE_VON, GLOCKE_BIS = 40, 214               # so lange läutet die Glocke


def frau_x(f):
    if f < HALT:
        return X0 + f // SCHRITT
    if f < HINEIN:
        return X0 + HALT // SCHRITT
    return X0 + HALT // SCHRITT + (f - HINEIN) // SCHRITT


def sichtbar(x, y, hinein):
    """Beim Hineingehen nur links vom Türrahmen und in der Türöffnung sichtbar."""
    if not hinein or x < TUER_X0:
        return True
    return TUER_X0 <= x <= TUER_X1 and y >= TUER_Y


def frau(bild, f):
    x0 = frau_x(f)
    if x0 > TUER_X1 + 2:
        return
    staub = []
    if f < HALT or f >= HINEIN:                                      # geht: Bollen wippen nacheinander
        fuesse = FUESSE[(f // (2 * SCHRITT)) % 2]
        wippen = [round(0.5 - 0.5 * math.cos(2 * math.pi * (f - 2 * i) / (4 * SCHRITT))) for i in range(3)]
    else:                                                            # vor der Tür: Schnee abklopfen
        t = f - HALT
        stampf = STAMPF_VON <= t < STAMPF_BIS
        fuesse = FUESSE[2] if stampf and (t // 3) % 2 else FUESSE[1]
        if stampf and (t // 3) % 2 == 0 and t % 3 < 2:               # Fuß setzt auf, Schnee stiebt
            staub = [(x0 + 7, 13), (x0 + 8, 12 - t % 3)]
        wippen = [1 if stampf and ((t + i) // 2) % 2 else 0 for i in range(3)]
    hinein = f >= HINEIN
    teile = []
    for dy, zeile in enumerate(KOERPER):
        for dx, c in enumerate(zeile):
            if c != ".":
                teile.append((x0 + dx, KOPF_Y + dy, FARBEN[c]))
    for dx, c in enumerate(fuesse):
        if c != ".":
            teile.append((x0 + dx, 13, STIEFEL))
    for i, bx in enumerate(BOLLEN_X):                                # die Bollen, je 2×2
        by = KOPF_Y - 2 - wippen[i]
        for kx in range(2):
            for ky in range(2):
                teile.append((x0 + bx + kx, by + ky, ROT))
    teile += [(x0 + bx, KOPF_Y - 1, BOLLEN_HINTEN) for bx in (2, 5)]  # dahinter die nächste Reihe
    teile += [(x, y, WEISS) for x, y in staub]
    for x, y, farbe in teile:
        if sichtbar(x, y, hinein):
            bild.setze(x, y, farbe)


def tuer_offen(f):
    """0 = zu, 5 = ganz offen (Breite der Lichtöffnung)."""
    if f < TUER_AUF:
        return 0
    if f < TUER_ZU_AB:
        return min(5, (f - TUER_AUF) // 2 + 1)
    return max(0, 5 - (f - TUER_ZU_AB) // 2)


def kirche(bild, f):
    """Giebelwand mit großem Rundbogenportal, dahinter der Turm mit Zwiebelhaube und Glocke."""
    x = TURM_X
    bild.setze(x + 3, 0, KREUZ)
    bild.rechteck(x + 2, 1, 3, 1, DACHSCHNEE)                        # Zwiebel, Schnee obenauf
    bild.rechteck(x + 1, 2, 5, 2, ZWIEBEL)
    bild.rechteck(x + 2, 4, 3, 1, ZWIEBEL)
    bild.rechteck(x, 5, 7, 1, DACHSCHNEE)                            # Gesims
    bild.rechteck(x, 6, 7, 8, MAUER)
    bild.rechteck(x + 2, 6, 3, 2, SCHALL)                            # Glockenstube
    if GLOCKE_VON <= f < GLOCKE_BIS:
        lage = (f // 6) % 4                                          # schwingt hin und her
        bild.setze(x + (2, 3, 4, 3)[lage], 7, KREUZ)
    else:
        bild.setze(x + 3, 7, KREUZ)
    glut = 0.0 if f < HINEIN + 10 else min(1.0, (f - HINEIN - 10) / 12)
    if f >= 244:
        glut = max(0.0, (254 - f) / 10)
    bild.rechteck(x + 2, 10, 3, 2, mischen(FENSTER_DUNKEL, FENSTER_HELL, round(glut * 4) / 4))
    for k in range(6):                                               # Giebel mit verschneiten Kanten
        y = 1 + k
        bild.rechteck(GIEBEL_X - k, y, 2 * k + 1, 1, MAUER)
        bild.setze(GIEBEL_X - k, y, DACHSCHNEE)
        bild.setze(GIEBEL_X + k, y, DACHSCHNEE)
    bild.setze(GIEBEL_X, 0, KREUZ)
    bild.rechteck(GIEBEL_X - 5, 7, 11, 7, MAUER)
    # Portal: Holz, beim Öffnen fällt Licht heraus
    offen = tuer_offen(f)
    for tx in range(TUER_X0, TUER_X1 + 1):
        farbe = LICHT if tx - TUER_X0 < offen else TUER_ZU
        bild.rechteck(tx, TUER_Y + 1, 1, 13 - TUER_Y, farbe)
        if TUER_X0 < tx < TUER_X1:
            bild.setze(tx, TUER_Y, farbe)                            # Rundbogen
    return offen


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(34, 1, 1.2, MOND)
        bild.rechteck(0, 11, B, 1, HUEGEL_KANTE)                     # Hügel hinten
        bild.rechteck(0, 12, B, 2, HUEGEL)
        bild.rechteck(14, 10, 20, 1, HUEGEL_KANTE)
        bild.rechteck(14, 11, 20, 1, HUEGEL)
        offen = kirche(bild, f)
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, BODEN)
        if offen:                                                    # Lichtschein auf dem Schnee
            for k in range(offen + 3):
                bild.setze(TUER_X0 - 3 + k, 14, mischen(KANTE, SCHEIN, 0.75))
        frau(bild, f)
        for x, phase, tempo in FLOCKEN:                              # wenige Flocken, nur vor dem Himmel
            y = (phase + f * tempo / 15) % 17 - 1
            x += round(math.sin(2 * math.pi * (f * 5 / 255 + phase / 17)))
            if bild.hole(x, y) == NACHTBLAU:
                bild.setze(x, y, FLOCKE)
        liste.append(bild)
    return liste
