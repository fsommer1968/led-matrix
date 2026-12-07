"""Mit dem Bollenhut zur Kirche: Es schneit leise. Eine Schwarzwälderin in Gutacher Tracht (weißer
Strohhut mit drei dicken roten Bollen, weiße Puffärmel, schwarzes Mieder, schwarzer Rock, weiße
Strümpfe) stapft von links an zwei verschneiten Tannen vorbei über das Schneefeld zur Kirche; bei
jedem Schritt wippen die Bollen nacheinander, im Schnee bleiben ihre Tritte. Vor der Kirche klopft
sie den Schnee von den Schuhen, dass die Bollen hüpfen, das Portal geht auf, warmes Licht fällt auf
den Schnee, sie tritt ein. Die Tür mit dem goldenen Kreuz schließt sich, die bunten Kirchenfenster
leuchten auf, die Tritte schneien von links her zu; dann wird es wieder still – 255 Bilder, die
Runde geht ohne Sprung in sich über.

Die Kirche ist groß und angeschnitten (Turmfuß mit hohem Spitzbogenportal, daneben das Schiff mit
Schneedach und zwei Lanzettfenstern), damit die Frau groß sein kann (11 Zeilen mit Hut) und
trotzdem samt Hut durch die Tür passt. Der schwarze Rock hebt sich vom Schneefeld ab statt von der
Nacht, darum reicht das Feld bis hinter ihre Schultern.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum ein glattes Schneefeld in zwei Tönen, Mauern ohne Fugen, zwei
gleiche Fenster, zwei gleiche Tannen, deren Abstand wie der Abstand der Tritte durch drei teilbar
ist (so wiederholen sich die Spalten samt Tritt), vier Flocken, keine Sterne.
"""
from basis import B, HAUT, NACHTBLAU, ROT, SCHWARZ, WEISS, Bild, dimmen

NAME = "bollenhut"
TITEL = "Mit dem Bollenhut zur Kirche"
MODELL = "Fable xhigh"

FELD = (44, 52, 92)                            # Schneefeld hinten, gedämpft (große Fläche)
KANTE = (215, 225, 250)                        # Schneekante vorn
BODEN = (105, 118, 165)                        # darunter; auch die Farbe der Tritte in der Kante
FLOCKE = (150, 160, 200)
FLOCKEN = [(1, 51, 30), (17, 85, 10), (34, 85, 52), (57, 85, 75)]   # x, Periode (teilt 255), Phase
TANNE = (0, 80, 30)
TANNEN = (9, 27)                               # zwei gleiche Tannen, Abstand durch 3 teilbar wie die Tritte
TANNE_FUSS = 10                                # erste Zeile unter der Tanne
TANNE_BREITEN = (1, 1, 3, 3, 5, 3, 5, 7, 5, 7)                      # Breite je Zeile von der Spitze an
TURM = (110, 104, 124)                         # Turmfuß, getüncht
RAHMEN = (165, 160, 180)                       # Gewände des Portals, heller Stein
SCHIFF = (62, 58, 74)                          # Kirchenschiff, dunkler
DACH = (140, 150, 190)                         # Schnee auf dem Dach
HOLZ = (49, 19, 0)                             # Türflügel, Haar (sehr dunkel, sonst leuchtet es orange)
GOLDEN = (255, 190, 0)
LICHT = (255, 190, 70)                         # offene Tür
SCHEIN_KANTE = (255, 225, 160)                 # Lichtschein auf dem Schnee
SCHEIN_BODEN = (200, 150, 70)
GLAS_RAND = (0, 60, 255)                       # Kirchenfenster: blauer Rand, Mitte gold und rot
GLAS_MITTE = ((255, 190, 0), (255, 0, 0))
GLAS_HELL = (0.25, 0.6, 1.0)                   # still, halb, hell
AUGE = (50, 25, 10)

HORIZONT = 7                                   # ab hier Schneefeld
FUSS = 13                                      # unterste Zeile der Figur, darunter die Schneekante
KIRCHE_X = 40                                  # linke Kante des Turms (11 breit), rechts davon das Schiff
PORTAL_X = 45                                  # Mitte des Portals (Öffnung 5 breit)
FENSTER_X = (53, 59)

# Figur ohne Hut und Hand (Blick nach rechts), 8 breit wie die Krempe:
# k Haar, h Haut, a Auge, w Bluse, b Mieder, s Rock, l Strumpf
KOERPER = ["..khha..", "..khhh..", "..bwwb..", "..bwwb..", "..ssss..", ".ssssss.", ".ssssss."]
BEINE = ["..l..l..", "...ll...", "...l....", "....l..."]             # Ausfallschritt, zusammen, ein Fuß gehoben
FARBEN = {"k": HOLZ, "h": HAUT, "a": AUGE, "w": WEISS, "b": SCHWARZ, "s": SCHWARZ, "l": WEISS}
# Ein Schritt sind 9 Bilder und 3 Pixel: 5 Bilder Ausfallschritt (tief), 4 Bilder Beine zusammen
# (hoch). Beim Aufsetzen bleiben die Bollen (hinten, Mitte, vorn) kurz oben und setzen sich nacheinander.
SCHRITT = 9
WIPPEN = [(-1, -1, -1), (0, -1, -1), (0, 0, -1)] + [(0, 0, 0)] * 6

# Ablauf
X_START = -9                                   # linke Hutspalte in Bild 0 (noch außerhalb)
X_HALT = 33                                    # hier bleibt sie vor der Kirche stehen
X_DRIN = PORTAL_X + 3                          # ab hier ist sie ganz im Portal verschwunden
DA = (X_HALT - X_START) * 3                    # Bild, in dem sie ankommt (1 Pixel je 3 Bilder)
KLOPFT_BIS = DA + 20                           # so lange klopft sie den Schnee ab
DRIN = KLOPFT_BIS + (X_DRIN - X_HALT) * 3
TUER_AUF, TUER_ZU = DA + 8, DRIN + 2           # Portal beginnt aufzugehen / sich zu schließen
HELL_AB, HELL_BIS = TUER_ZU + 7, 242           # Fenster werden heller / wieder still
SCHNEIT_ZU_AB = 200                            # ab hier schneien die Tritte von links zu, 1 Spalte je Bild


def frau(bild, x0, beine, hoch, bollen, hand=1, im_portal=False):
    """Zeichnet die Frau; x0 linke Spalte des Huts, beine Index in BEINE, hoch 0/1 Körper
    angehoben, bollen drei Versätze (0 oder -1) für hinten, Mitte, vorn, hand 1 vorn, -1 hinten,
    0 am Körper. im_portal: Was rechts vom Bogen des Portals wäre, ist schon in der Kirche und fehlt."""
    def setze(x, y, farbe):
        if not im_portal or x <= PORTAL_X + min(2, max(0, y - 1)):
            bild.setze(x, y, farbe)
    oben = FUSS - 10 - hoch                    # oberste Zeile (Bollen)
    for k, dy in enumerate(bollen):
        for dx in range(2):
            x = x0 + 3 * k + dx
            setze(x, oben + dy, ROT)
            setze(x, oben + dy + 1, ROT)
            if dy:                             # gehobene Bolle: darunter schaut der weiße Hut hervor
                setze(x, oben + 1, WEISS)
    for dx in range(8):
        setze(x0 + dx, oben + 2, WEISS)        # Krempe
    for dy, zeile in enumerate(KOERPER):
        for dx, c in enumerate(zeile):
            if c != ".":
                setze(x0 + dx, oben + 3 + dy, FARBEN[c])
    if hand:
        setze(x0 + (6 if hand > 0 else 1), oben + 6, HAUT)
    for dx, c in enumerate(BEINE[beine]):
        if c != ".":
            for y in range(oben + 10, FUSS + 1):
                setze(x0 + dx, y, FARBEN[c])


def geht(bild, x0, t, im_portal=False):
    """Ein Bild des Gehens: im Ausfallschritt schwingt der Arm abwechselnd vor und zurück."""
    p = t % SCHRITT
    tief = p < 5
    frau(bild, x0, 0 if tief else 1, 0 if tief else 1, WIPPEN[p],
         (1 if t // SCHRITT % 2 == 0 else -1) if tief else 0, im_portal)


def tanne(bild, x):
    """Tanne in Stufen; Schnee auf der Spitze und auf den Astspitzen jeder Stufe."""
    n = len(TANNE_BREITEN)
    for k, breite in enumerate(TANNE_BREITEN):
        y = TANNE_FUSS - n + k
        bild.rechteck(x - breite // 2, y, breite, 1, TANNE)
        if k and (k + 1 == n or TANNE_BREITEN[k + 1] < breite):
            bild.setze(x - breite // 2, y, KANTE)
            bild.setze(x + breite // 2, y, KANTE)
    bild.setze(x, TANNE_FUSS - n, KANTE)


def kirche(bild, tuer, hell):
    """tuer 0 (zu) bis 3 (ganz offen), hell 0–2 (Fenster still, halb, hell)."""
    bild.rechteck(KIRCHE_X, 0, 11, FUSS + 1, TURM)
    bild.rechteck(KIRCHE_X + 11, 2, B - KIRCHE_X - 11, FUSS - 1, SCHIFF)
    bild.rechteck(KIRCHE_X + 11, 0, B - KIRCHE_X - 11, 1, DACH)
    bild.rechteck(KIRCHE_X + 11, 1, B - KIRCHE_X - 11, 1, KANTE)
    for dx in range(-3, 4):                    # hohes Spitzbogenportal mit Gewände, öffnet sich von der Mitte
        y0 = abs(dx)
        bild.rechteck(PORTAL_X + dx, y0, 1, FUSS + 1 - y0 if abs(dx) == 3 else 1, RAHMEN)
        if abs(dx) < 3:
            bild.rechteck(PORTAL_X + dx, y0 + 1, 1, FUSS - y0, LICHT if abs(dx) < tuer else HOLZ)
    if not tuer:                               # goldenes Kreuz auf der geschlossenen Tür
        bild.rechteck(PORTAL_X, 4, 1, 5, GOLDEN)
        bild.rechteck(PORTAL_X - 1, 5, 3, 1, GOLDEN)
    for x in FENSTER_X:                        # Lanzettfenster, Scheiben je zwei Zeilen hoch
        for y in range(4, 12):
            bild.setze(x + 1, y, dimmen(GLAS_MITTE[y // 2 % 2], GLAS_HELL[hell]))
            if y > 4:
                bild.setze(x, y, dimmen(GLAS_RAND, GLAS_HELL[hell]))
                bild.setze(x + 2, y, dimmen(GLAS_RAND, GLAS_HELL[hell]))


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, HORIZONT, B, FUSS + 1 - HORIZONT, FELD)
        bild.rechteck(0, FUSS + 1, B, 1, KANTE)
        bild.rechteck(0, FUSS + 2, B, 1, BODEN)
        for x in TANNEN:
            tanne(bild, x)
        tuer = min(3, max(0, (f - TUER_AUF) // 3), max(0, (TUER_ZU + 9 - f) // 3))
        hell = min(2, max(0, (f - HELL_AB) // 4), max(0, (HELL_BIS + 8 - f) // 4))
        kirche(bild, tuer, hell)
        if tuer:                               # Lichtschein aus dem Portal auf dem Schnee
            bild.rechteck(PORTAL_X - tuer - 2, FUSS + 1, 2 * tuer + 5, 1, SCHEIN_KANTE)
            bild.rechteck(PORTAL_X - tuer - 4, FUSS + 2, 2 * tuer + 9, 1, SCHEIN_BODEN)
        if hell == 2:                          # die hellen Fenster werfen Licht auf den Schnee
            for x in FENSTER_X:
                bild.rechteck(x, FUSS + 1, 3, 1, SCHEIN_KANTE)
        for x, periode, phase in FLOCKEN:      # wenige Flocken, sinken langsam und pendeln eine Spalte
            y = (f + phase) % periode * 17 // periode - 2
            x += y // 3 % 2
            if bild.hole(x, y) in (NACHTBLAU, FELD, TANNE, SCHIFF):
                bild.setze(x, y, FLOCKE)
        # wo ist sie?
        if f < DA:
            x0 = X_START + f // 3
        elif f < KLOPFT_BIS:
            x0 = X_HALT
        else:
            x0 = min(X_DRIN, X_HALT + (f - KLOPFT_BIS) // 3)
        # Tritte in der Schneekante: alle drei Spalten, hinter ihr; am Ende schneien sie von links zu
        for x in range(max(0, f - SCHNEIT_ZU_AB), min(x0 + 2, PORTAL_X)):
            if x % 3 == 0:
                bild.setze(x, FUSS + 1, SCHEIN_BODEN if bild.hole(x, FUSS + 1) == SCHEIN_KANTE else BODEN)
        if f < DA:
            geht(bild, x0, f)
        elif f < KLOPFT_BIS:                   # klopft den Schnee von den Schuhen, abwechselnd links und rechts
            t = f - DA
            unten = t % 4 >= 2                 # zwei Bilder Fuß gehoben, zwei Bilder aufgestampft
            seite = t // 4 % 2
            frau(bild, x0, 2 + seite if not unten else 1, 0 if unten else 1,
                 (-1, 0, -1) if unten else (0, 0, 0))
            if unten:                          # Schnee spritzt neben dem Fuß
                bild.setze(x0 + 1 + seite * 5, FUSS, KANTE)
        elif f < DRIN:
            geht(bild, x0, f - KLOPFT_BIS, im_portal=True)
        liste.append(bild)
    return liste
