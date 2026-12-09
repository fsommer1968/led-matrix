"""Maus im Lebkuchenhaus: Nachts in der Weihnachtsbäckerei steht ein Lebkuchenhaus auf dem Tisch –
Giebel mit Zuckergussdach, dunkles Fenster, aber keine Tür –, links daneben eine Zuckerstange.
Von links huscht eine graue Maus heran, setzt sich auf, schnuppert an der Zuckerstange und läuft
an die Hauswand. Dort nagt sie sich in drei Anläufen
eine Tür hinein: Das Loch wächst von unten links zum runden Türbogen, Krümel spritzen, zwischendurch
setzt sie sich zurück und kaut. Dann schlüpft sie durch die Tür ins Haus, der Schwanz verschwindet
zuletzt. Kurz bleibt es dunkel, dann geht im Fenster und im Giebel Licht an, die Tür schimmert warm,
und die Maus schaut über das Fensterbrett heraus. Der Blick wandert weiter zum nächsten Haus der
Reihe (wieder mit Zuckerstange), das noch keine Tür hat – 255 Bilder, die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Tischdecke, Giebel und Dach im
Zweierraster (je zwei gleiche Spalten), wenige Krümel. Lebkuchen ist auf den LEDs nur als sehr
dunkles Braun richtig; die Maus ist grau mit rosa Ohr, Nase, Pfoten und Schwanz.
"""
from basis import Bild

NAME = "maus_lebkuchenhaus"
TITEL = "Maus im Lebkuchenhaus"
MODELL = "Fable xhigh"

WAND = (12, 20, 60)                            # Wand der Backstube, gedämpft
TISCH = (0, 55, 25)                            # Tischdecke
TISCHKANTE = (0, 110, 45)
LEBKUCHEN = (50, 18, 0)                        # sehr dunkel (sonst leuchtet es orange)
GUSS = (225, 230, 250)                         # Zuckerguss
LOCH = (6, 2, 0)                               # genagte Tür und dunkles Fenster
LICHT = (255, 190, 40)                         # Licht im Fenster
TUERLICHT = (150, 80, 0)                       # die Tür schimmert warm
KRUEMEL = (190, 110, 0)
MAUS = (150, 150, 165)                         # grau
ROSA = (255, 110, 150)                         # Ohr, Nase, Pfoten, Schwanz
AUGE = (10, 10, 20)
BONBON_ROT = (235, 0, 40)
BONBON_GRUEN = (0, 200, 60)
STANGE_ROT = (235, 0, 40)
FARBEN = {"m": MAUS, "o": ROSA, "k": ROSA, "t": ROSA, "p": ROSA, "a": AUGE, "g": KRUEMEL}

C = 46                                         # Hausmitte: Spalten C-1 und C tragen den First
ABSTAND = 64                                   # so weit steht das nächste Haus der Reihe
TUER_X, TUER_B = C - 9, 7                      # Tür: sieben Spalten, Zeilen 8 bis 13, oben rund
FENSTER_X, FENSTER_B = C + 1, 7                # Fenster: sieben Spalten, Zeilen 8 bis 11
BODEN = 13                                     # unterste Zeile über dem Tisch

# Maus von der Seite (Blick nach rechts): m Fell, o Ohr, a Auge, k Nase, t Schwanz, p Pfote
GEHT_A = ["..........mm...",
          "......mmmmomm..",
          "t...mmmmmmmmmm.",
          ".t.mmmmmmmmmamk",
          "..tmmmmmmmmmmm.",
          "....pp....pp..."]
GEHT_B = ["..........mm...",
          "......mmmmomm..",
          "....mmmmmmmmmm.",
          "tt.mmmmmmmmmamk",
          "..tmmmmmmmmmmm.",
          ".....pp..pp...."]
# aufgerichtet: schnuppert (Nase unten/oben) oder kaut einen Krümel (g)
SITZT_A = [".....mm...",
           "....momm..",
           "....mmmam.",
           "...mmmmmmk",
           "...mmmmpp.",
           "..mmmmmm..",
           "t.mmmmmm..",
           ".tmmmmpp.."]
SITZT_B = [".....mm...",
           "....mommk.",
           "....mmmam.",
           "...mmmmmm.",
           "...mmmmpp.",
           "..mmmmmm..",
           "..mmmmmm..",
           "ttmmmmpp.."]
KAUT_A = SITZT_A[:4] + ["...mmmmppg"] + SITZT_A[5:]
KAUT_B = SITZT_A[:3] + ["...mmmmmgk", "...mmmmpp."] + SITZT_B[5:]
# von vorn im Fenster (von unten her zu sehen, soweit sie über das Fensterbrett schaut)
GESICHT = ["mo.om",
           "mmmmm",
           "mamam",
           ".mkm."]

# Zuckerstange, steht links vom Haus: r rot, w Guss; je zwei gleiche Spalten
STANGE_X = 11
STANGE = [".wwrr.",
          "rr..ww",
          "rr..ww",
          "....rr",
          "....rr",
          "....ww",
          "....ww",
          "....rr",
          "....rr",
          "....ww"]

# Ablauf
LOS, HALT, WEITER, WAND_DA = 2, 13, 26, 42     # huscht herein, schnuppert, läuft an die Wand
NAGEN = [(47, 67), (79, 99), (111, 131)]       # drei Anläufe; dazwischen sitzt sie zurück und kaut
HINEIN = 146                                   # ab hier schlüpft sie durch die Tür
DRIN = HINEIN + 23
LICHT_AN = 175
SCHAUT = 182                                   # der Kopf taucht im Fenster auf
SCHWENK = 191                                  # ab hier wandert der Blick zum nächsten Haus (64 Bilder)
MX_HALT, MX_WAND = -3, 21                      # linke Spalte der Maus beim Schnuppern / an der Wand
SITZ_X = 26                                    # linke Spalte der sitzenden Maus vor der Tür


def tuer_punkte():
    """Alle Punkte der Tür, geordnet nach dem Abstand von der Ecke unten links: so wächst das Loch."""
    p = [(x, y) for x in range(TUER_X, TUER_X + TUER_B) for y in range(8, BODEN + 1)
         if not (y == 8 and x in (TUER_X, TUER_X + TUER_B - 1))]
    return sorted(p, key=lambda q: ((q[0] - TUER_X) ** 2 + ((BODEN - q[1]) * 1.2) ** 2, q[0]))


TUER = tuer_punkte()


def haus(bild, ox, loch=0, licht=0, kopf=None, kruemel=0, augen=True):
    """Lebkuchenhaus von vorn mit Zuckerstange, um ox verschoben; loch = Zahl der weggenagten
    Türpunkte, licht = 0 aus, 1 Fenster, 2 auch Tür, 3 auch Giebel; kopf = wie viele Zeilen die
    Maus über das Fensterbrett schaut."""
    c = C + ox
    bild.figur(STANGE_X + ox, BODEN - 9, STANGE, {"r": STANGE_ROT, "w": GUSS})
    bild.rechteck(c - 1, 0, 2, 1, GUSS)                              # First
    for r in range(1, 7):                                            # Giebel mit Gussdach in Zweierstufen
        bild.rechteck(c - 1 - 2 * r, r, 4 * r + 2, 1, GUSS)
        bild.rechteck(c + 1 - 2 * r, r, 4 * r - 2, 1, LEBKUCHEN)
    bild.rechteck(c - 11, 7, 22, 7, LEBKUCHEN)                       # Wand
    bild.rechteck(c - 1, 3, 2, 2, LICHT if licht >= 3 else LOCH)          # Giebelfenster
    bild.rechteck(c - 6, 5, 2, 1, BONBON_ROT)                        # zwei Bonbons im Giebel
    bild.rechteck(c + 4, 5, 2, 1, BONBON_GRUEN)
    bild.rechteck(FENSTER_X + ox, 8, FENSTER_B, 4, LICHT if licht else LOCH)
    bild.rechteck(FENSTER_X + ox - 1, 12, FENSTER_B + 2, 1, GUSS)    # Fensterbrett aus Guss
    for x, y in TUER[:loch]:
        bild.setze(x + ox, y, TUERLICHT if licht >= 2 else LOCH)
    if kopf:
        for dy in range(kopf):                                       # Kopf von oben her, unten am Brett abgeschnitten
            for dx, z in enumerate(GESICHT[dy]):
                if z != ".":
                    farbe = MAUS if (z == "a" and not augen) else FARBEN[z]
                    bild.setze(FENSTER_X + ox + 1 + dx, 12 - kopf + dy, farbe)
    for k in range(kruemel):                                         # Krümel bleiben vor der Tür liegen
        bild.setze(C - 14 + (0, 2, -2, 3, -4)[k] + ox, BODEN, KRUEMEL)


def maus(bild, x, zeilen, bis=None):
    """Maus mit den Pfoten auf dem Tisch; bis = letzte sichtbare Spalte (dahinter ist sie im Haus)."""
    y0 = BODEN + 1 - len(zeilen)
    for dy, zeile in enumerate(zeilen):
        for dx, z in enumerate(zeile):
            if z != "." and (bis is None or x + dx <= bis):
                bild.setze(x + dx, y0 + dy, FARBEN[z])


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 14, 64, 1, TISCHKANTE)
        bild.rechteck(0, 15, 64, 1, TISCH)
        s = max(0, f - SCHWENK)                                      # Schwenk: alles rückt nach links

        # wie weit ist die Tür genagt, wie viele Krümel liegen schon?
        loch, kruemel, phase = 0, 0, None
        for k, (a, b) in enumerate(NAGEN):
            if f >= b:
                loch, kruemel = len(TUER) * (k + 1) // 3, 2 * (k + 1) - 1
            elif f >= a:
                phase = (k, (f - a) / (b - a))
                loch = round(len(TUER) * (k + phase[1]) / 3)
                kruemel = 2 * k + (1 if f - a > 10 else 0)
        kopf = None
        if f >= SCHAUT:
            kopf = min(3, 1 + (f - SCHAUT) // 2)
        augen = not (f >= SCHAUT + 8 and (f - SCHAUT) % 24 in (20, 21))       # blinzelt
        licht = min(3, max(0, 1 + (f - LICHT_AN) // 3)) if f >= LICHT_AN else 0
        haus(bild, -s, loch, licht, kopf, kruemel, augen)
        if s:
            haus(bild, ABSTAND - s)                                  # das nächste Haus, noch ohne Tür

        # die Maus
        if f < LOS:                                                  # noch ist niemand da
            pass
        elif f < HALT:                                               # huscht herein
            x = round(-15 + (MX_HALT + 15) * (f - LOS) / (HALT - LOS))
            maus(bild, x, GEHT_A if (f // 2) % 2 else GEHT_B)
        elif f < WEITER:                                             # setzt sich auf und schnuppert
            maus(bild, MX_HALT + 4, SITZT_B if (f // 3) % 2 else SITZT_A)
        elif f < WAND_DA:                                            # läuft an die Wand
            x = round(MX_HALT + (MX_WAND - MX_HALT) * (f - WEITER + 1) / (WAND_DA - WEITER))
            maus(bild, x, GEHT_A if (f // 2) % 2 else GEHT_B)
        elif f < NAGEN[0][0]:                                        # schnuppert an der Wand
            maus(bild, MX_WAND + (f // 2) % 2, GEHT_A)
        elif phase:                                                  # nagt: stößt vor, Krümel spritzen
            k, p = phase
            vor = round((k + p) / 3 * 5)
            t = (f - NAGEN[k][0]) % 5
            if t < 4:                                                # ein Krümel fliegt über den Kopf, einer fällt
                nx = MX_WAND + 15 + vor
                bild.setze(nx - t, 9 - (1, 2, 2, 1)[t], KRUEMEL)
                bild.setze(nx + (t > 2), 10 + t, KRUEMEL)
            maus(bild, MX_WAND + 1 + vor + (f // 2) % 2, GEHT_A if (f // 4) % 2 else GEHT_B)
        elif f < HINEIN:                                             # sitzt zurück und kaut / besieht die Tür
            if f < HINEIN - 5:
                maus(bild, SITZ_X, KAUT_A if (f // 3) % 2 else KAUT_B)
            else:
                maus(bild, MX_WAND, GEHT_B)
        elif f < DRIN:                                               # schlüpft durch die Tür
            x = MX_WAND + (f - HINEIN) + 1
            maus(bild, x, GEHT_A if (f // 2) % 2 else GEHT_B, bis=TUER_X + TUER_B - 1)
        liste.append(bild)
    return liste
