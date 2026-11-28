"""Langlauf: klarer Wintertag im Wald, die Sonne steht über dem Waldsaum. Ein Langläufer (rote Jacke)
gleitet im Diagonalschritt in der Loipe, der Blick fährt mit ihm mit – verschneite Tannen ziehen
vorbei, am Waldrand ein Schneemann und später eine Hütte mit Schnee auf dem Dach und rauchendem
Kamin. Von hinten kommt in der zweiten Spur ein schneller Läufer im gelben Rennanzug heran, zieht
vorn vorbei und verschwindet voraus; beide stoßen bei jedem Schritt ein Atemwölkchen aus. Der Weg
ist genau eine Runde lang und die Schritte laufen im Takt der Runde, darum geht sie ohne Sprung in
sich über – 255 Bilder.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein glatter Waldsaum ohne Spitzen, gleich geformte
Tannen (jede weitere ist eine Kopie der ersten), zwei durchgehende Spuren (waagerechte Linien
kosten fast nichts), die Hütte von der Seite (gleiche Spalten), kein Schneefall. Dass der Wald
wandert, kostet nichts – jedes Bild zählt für sich.
"""
from basis import B, GELB, HAUT, PINK, ROT, TUERKIS, Bild

NAME = "langlauf"
TITEL = "Langläufer in der Loipe, einer überholt"

RUNDE = 255
HIMMEL = (22, 72, 145)                         # klarer Wintertag, gedämpft (große Fläche)
SONNE = (255, 225, 120)
SAUM = (0, 52, 26)                             # ferner Waldsaum
TANNE = (0, 115, 45)
KANTE = (215, 225, 250)                        # Schneekante und Schnee auf den Tannen
BODEN = (105, 118, 165)                        # Schneefläche, gedämpft
SPUR = (62, 74, 128)                           # Loipe: eine Rille je Spur
AUGE = (50, 25, 10)
HOSE = (0, 60, 255)
SKI_A = (255, 90, 0)
SKI_B = (170, 0, 255)
HOLZ = (66, 38, 9)
FENSTER = (255, 190, 40)
RAUCH = (120, 125, 150)
HAUCH = [(240, 245, 255), (170, 185, 225), (110, 130, 185)]           # Atemwolke: frisch, dünner, fast fort

SAUM_OBEN, SCHNEE_OBEN = 5, 9                  # Waldsaum Zeilen 5–8, darunter Schnee
SPUR_A, SPUR_B = 11, 15                        # Zeile der Ski: hintere und vordere Spur
SONNE_X = 50                                   # die Sonne steht fest am Himmel, die Tannen ziehen davor vorbei
# Der Weg ist 255 Spalten lang (eine Runde) und zieht je Bild eine Spalte nach links: Tannen an der
# Loipe (Mitte), dazwischen der Schneemann und auf der Lichtung die Hütte (jeweils linke Spalte)
TANNEN = [34, 47, 66, 73, 97, 110, 131, 143, 158, 177, 184, 208, 222, 240]
HUETTE_X = 6
MANN_X = 83

# Hütte von der Seite: w Schnee, k Kamin, o Holz, f Fenster, t Tür
HUETTE = ["..........kk..",
          ".wwwwwwwwwwww.",
          "wwwwwwwwwwwwww",
          ".oooooooooooo.",
          ".offoooootto..",
          ".offoooootto..",
          ".ooooooootto.."]
HUETTE_FARBEN = {"w": KANTE, "k": HOLZ, "o": HOLZ, "f": FENSTER, "t": (33, 11, 0)}

# Schneemann am Waldrand: r Mütze, k Kohleaugen, o Möhre, w Schnee
MANN = [".rrr.",
        ".kwk.",
        ".wow.",
        "wwwww",
        "wwwww",
        "wwwww"]
MANN_FARBEN = {"r": ROT, "k": AUGE, "o": SKI_A, "w": KANTE}

# Läufer (Blick nach rechts), 11 breit, 9 hoch: m Mütze, h Gesicht, a Auge, j Jacke, b Hose,
# s Ski, p Stock. Vier Stellungen, von Beine beisammen bis weit ausgegriffen.
SCHRITT = [
    [".....mmm...",                           # 0: Beine beisammen, aufrecht, Stock zeigt nach hinten
     ".....hha...",
     ".....jjj...",
     ".....jjj...",
     "....pjjj...",
     "...p.bbb...",
     "..p...bb...",
     ".p....bb...",
     "..sssssssss"],
    [".....mmm...",                           # 1: Beine und Arme öffnen sich
     ".....hha...",
     ".....jjj...",
     ".....jjj...",
     "....pjjjp..",
     "...p.bbbp..",
     "..p..bbbp..",
     ".p...b.bp..",
     "..sssssssss"],
    ["......mmm..",                           # 2: halber Schritt, leicht vorgebeugt
     "......hha..",
     ".....jjj...",
     ".....jjjjp.",
     "...pjjjj.p.",
     "..p..bbb.p.",
     ".p...bbb.p.",
     "....bb.bbp.",
     ".ssssssssss"],
    ["......mmm..",                           # 3: weit ausgegriffen – so gleitet er
     "......hha..",
     ".....jjjjjp",
     "....jjjj..p",
     "...j.jjj..p",
     "..p..bbb..p",
     ".p..bb.bb.p",
     "...bb...bb.",
     "sssssssssss"],
]
# Schrittfolge: lange gleiten, Beine schließen, öffnen
TAKT_A = [3, 3, 3, 3, 3, 3, 2, 2, 1, 1, 0, 1, 1, 2, 2]              # 15 Bilder je Schritt (17 Schritte je Runde)
TAKT_B = [3, 3, 3, 3, 2, 2, 1, 0, 1, 2, 2]                          # der Schnelle: 11 Bilder je Schritt

FARBEN_A = {"m": TUERKIS, "h": HAUT, "a": AUGE, "j": ROT, "b": HOSE, "s": SKI_A, "p": GELB}
FARBEN_B = {"m": PINK, "h": HAUT, "a": AUGE, "j": GELB, "b": GELB, "s": SKI_B, "p": PINK}

X_A = 27                                       # der ruhige Läufer bleibt im Bild stehen (linke Spalte)
B_KOMMT, B_START = 50, -12                     # der schnelle kommt links ins Bild, alle zwei Bilder eine Spalte

# Atemwolke: je Alter (in Bildern) die Punkte (dx, dy) vor dem Gesicht und die Helligkeitsstufe
WOLKE = [([(0, 0)], 0), ([(0, 0), (1, 0)], 0), ([(0, -1), (1, -1), (1, 0)], 0),
         ([(0, -1), (1, -1), (0, -2)], 0), ([(-1, -2), (0, -2), (0, -1)], 1), ([(-1, -2), (0, -2)], 1),
         ([(-2, -3), (-1, -3)], 1), ([(-3, -3), (-2, -3)], 2), ([(-4, -3)], 2), ([(-5, -4)], 2)]


def tanne(bild, x):
    """Verschneite Tanne an der Loipe: Stufen, auf jeder liegt Schnee."""
    for k in range(9):
        halb = k // 2 if k < 8 else 4
        y = SCHNEE_OBEN - 9 + k
        bild.rechteck(x - halb, y, 2 * halb + 1, 1, TANNE)
        if k % 2 == 1:
            bild.setze(x - halb, y, KANTE)
            bild.setze(x + halb, y, KANTE)
    bild.setze(x, SCHNEE_OBEN - 9, KANTE)


def laeufer(bild, x, zeile, figur, farben, alter):
    """Zeichnet den Läufer mit den Ski in Zeile `zeile`; alter = Bilder seit dem letzten Ausatmen."""
    bild.figur(x, zeile - 8, figur, farben)
    if alter < len(WOLKE):
        punkte, stufe = WOLKE[alter]
        mund = figur[1].index("a") + 1                               # Spalte vor dem Gesicht
        for dx, dy in punkte:
            bild.setze(x + mund + dx, zeile - 7 + dy, HAUCH[stufe])


def am_weg(f, spalte):
    """Spalte im Bild f für etwas, das am Weg in `spalte` steht (bis 20 Spalten links aus dem Bild)."""
    return (spalte - f + 20) % RUNDE - 20


def ein_bild(f):
    bild = Bild(HIMMEL)
    bild.rechteck(SONNE_X, 1, 4, 2, SONNE)                           # Wintersonne: runde Scheibe
    bild.rechteck(SONNE_X + 1, 0, 2, 4, SONNE)
    bild.rechteck(0, SAUM_OBEN, B, SCHNEE_OBEN - SAUM_OBEN, SAUM)
    for mitte in TANNEN:                                             # Tannen an der Loipe ziehen vorbei
        tanne(bild, am_weg(f, mitte))
    x = am_weg(f, HUETTE_X)
    bild.figur(x, SCHNEE_OBEN - len(HUETTE), HUETTE, HUETTE_FARBEN)
    for k in (0, 2):                                                 # zwei Rauchwölkchen über dem Kamin,
        stufe = (k - x // 3) % 4                                     # … im Takt des Wegs (schließt die Runde)
        bild.setze(x + 11 - stufe, 1 - stufe // 2, RAUCH)
    bild.figur(am_weg(f, MANN_X), SCHNEE_OBEN - len(MANN), MANN, MANN_FARBEN)
    bild.rechteck(0, SCHNEE_OBEN, B, 1, KANTE)
    bild.rechteck(0, SCHNEE_OBEN + 1, B, 16 - SCHNEE_OBEN - 1, BODEN)
    bild.rechteck(0, SPUR_A, B, 1, SPUR)
    bild.rechteck(0, SPUR_B, B, 1, SPUR)
    laeufer(bild, X_A, SPUR_A, SCHRITT[TAKT_A[f % 15]], FARBEN_A, f % 15)
    t = f - B_KOMMT                                                  # der Schnelle: nur in der Mitte der Runde
    x_b = B_START + t // 2
    if t >= 0 and x_b < B:
        laeufer(bild, x_b, SPUR_B, SCHRITT[TAKT_B[t % 11]], FARBEN_B, t % 11)
    return bild


def bilder():
    return [ein_bild(f) for f in range(RUNDE)]
