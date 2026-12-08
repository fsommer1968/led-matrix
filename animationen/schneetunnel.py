"""Schneetunnel: Zwei Kinder kommen morgens mit der Schaufel an die hohe Schneewand, knien sich
links und rechts davor und graben sich Stich für Stich hinein – die Schneebrocken fliegen hinter
ihnen aus dem Loch. In der Mitte bricht die letzte Schicht, die beiden sehen sich, jubeln und
klatschen ab. Dann krabbeln sie wieder hinaus, winken und gehen heim; in der Nacht (Mond, Sterne,
Flocken) weht der Tunnel zu, und am Morgen geht es von vorn los. Die Runde schließt ohne Sprung –
255 Bilder.

Sparsam gezeichnet: Die Wand ist eine ruhige Fläche mit gleichen Nachbarspalten, der Tunnel ein
schwarzer Schnitt darin; Farbe tragen nur die beiden Kinder. Das rechte Kind ist das gespiegelte
linke und gräbt zwei Bilder versetzt, damit es nicht wie ein Spiegel wirkt.
"""
from basis import DUNKELGRUEN, GELB, HAUT, ORANGE, PINK, ROT, SCHNEE, WEISS, Bild, dimmen

NAME = "schneetunnel"
TITEL = "Kinder graben einen Schneetunnel"
MODELL = "Fable xhigh"

# Tag, Dämmerung, Nacht: Himmel, Wand (große Fläche, gedämpft), Schneekante
HIMMEL = [(0, 20, 64), (0, 8, 38), (0, 0, 16)]
WAND = [(78, 90, 140), (62, 72, 118), (46, 54, 96)]
KANTE = [(215, 225, 250), (170, 180, 215), (130, 140, 185)]
HELL = [(124, 136, 184), (98, 108, 152), (74, 84, 126)]              # Zeile unter der Kante
HOHL = (0, 0, 0)                               # im Tunnel ist es dunkel
AUGE = (50, 25, 10)
STIEL = (150, 150, 165)
MOND = (240, 230, 170)
STERN = (255, 240, 200)
STERNE = [(4, 2, 0, 16), (23, 0, 5, 20), (43, 0, 11, 16), (9, 7, 3, 20)]             # x, y, Phase, Periode

# Kinder: Mütze, Jacke, Hose, Handschuh und Schal, Schaufelblatt, Spiegelbild, Versatz beim Graben
KINDER = [(ROT, (0, 110, 255), (0, 40, 170), GELB, ORANGE, False, 0),
          (PINK, (0, 200, 70), DUNKELGRUEN, WEISS, GELB, True, 2)]

W0, W1 = 13, 50                                # Wand von Spalte … bis …
W_OBEN = 2                                     # Oberkante der Wand
T_OBEN, T_UNTEN = 6, 13                        # Tunnel: acht Zeilen hoch
STICHE = 19                                    # je Seite 19 Spalten, dann ist die Wand durch
TAKT = 5                                       # Bilder je Stich: stechen, stechen, heben, werfen, werfen

KOMMEN = 12                                    # 0–11 hereinlaufen
GRABEN = 16                                    # ab hier graben (bis 110 bzw. 112)
DURCH = 110                                    # die letzte Schicht fällt
JUBEL = 119                                    # 119–134 jubeln
RUECKEN = 135                                  # ein Stück aufeinander zu
KLATSCH = 137                                  # 137–150 abklatschen und Hände halten
HINAUS = 153                                   # 153–182 hinauskrabbeln
WINKEN = 183                                   # 183–192 draußen stehen und winken
HEIM = 193                                     # 193–204 heimgehen
NACHT = 205                                    # 205–246 Nacht
ZUWEHEN = 210                                  # ab hier weht der Tunnel zu
MORGEN = 247                                   # 247–251 Morgendämmerung
TAG = 252                                      # wieder hell, noch bevor die Runde von vorn beginnt

# Alle Figuren blicken nach rechts (linkes Kind); m Mütze, h Haut, a Auge, j Jacke, b Hose,
# p Bommel, g Handschuh, c Schal, s Stiel, S Schaufelblatt, w Schnee auf der Schaufel
STEHT = ["..p...", ".mmm..", ".mmm.S", "chha.S", ".jjj.s", ".jjjgs", ".jjj.s", ".b.b.s", ".b.b.s", ".b.b.s"]
GEHT = ["..p...", ".mmm..", ".mmm.S", "chha.S", ".jjj.s", ".jjjgs", ".jjj.s", ".b.b.s", "..b..s", "..b..s"]
WINKT = [["..p...", "gmmm..", "jmmm.S", "jhha.S", ".jjj.s", ".jjjgs", ".jjj.s", ".b.b.s", ".b.b.s", ".b.b.s"],
         ["..p...", ".mmm..", "gmmm.S", "jhha.S", ".jjj.s", ".jjjgs", ".jjj.s", ".b.b.s", ".b.b.s", ".b.b.s"]]
# kniend im Tunnel, acht Zeilen (in der obersten nur die Bommel, dort fliegen die Brocken)
STICH = ["..p.....", ".mmm....", ".mmm....", "chha....", ".jjj....", ".jjjgssS", ".jjj...S", "bbbb...."]
HEBEN = ["..p.....", ".mmm....", ".mmm....", "chha..w.", ".jjj..S.", ".jjjgs..", ".jjj....", "bbbb...."]
BEREIT = ["..p.....", ".mmm....", ".mmm....", "chha....", ".jjj..S.", ".jjjgs..", ".jjj....", "bbbb...."]
WURF = ["..p.S...", ".mmms...", ".mmmg...", "chhaj...", ".jjj....", ".jjj....", ".jjj....", "bbbb...."]
KNIET = ["..p....", ".mmm...", ".mmm...", "chha...", ".jjj...", ".jjj...", ".jjj...", "bbbb..."]
HOCH = [["..p....", "gmmmg..", "jmmmj..", "jhhaj..", ".jjj...", ".jjj...", ".jjj...", "bbbb..."],
        ["..p....", ".mmm...", ".mmm...", "ghhag..", "jjjjj..", ".jjj...", ".jjj...", "bbbb..."]]
HAND_VOR = ["..p....", ".mmm...", ".mmm...", "chha...", ".jjjjg.", ".jjj...", ".jjj...", "bbbb..."]
HAND_DRAN = ["..p....", ".mmm...", ".mmm...", "chha..g", ".jjjjj.", ".jjj...", ".jjj...", "bbbb..."]
# auf allen vieren, die Schaufel schleift hinterher
KRIECHT = [[".......p.", "......mmm", "......mmm", "...jjjhha", "...jjjjj.", "Sssb...g."],
           [".......p.", "......mmm", "......mmm", "...jjjhha", "...jjjjj.", "Sss.b.g.."]]
MONDSICHEL = [".mmm", "mm..", "mm..", ".mmm"]

FLOCKEN = [(3, 205), (9, 212), (20, 207), (29, 214), (38, 206), (46, 211), (54, 208), (61, 215),
           (6, 216), (57, 216), (26, 217), (42, 217)]                 # Spalte, erstes Bild


def licht(f):
    """0 Tag, 1 Dämmerung, 2 Nacht."""
    if 160 <= f < NACHT or MORGEN <= f < TAG:
        return 1
    return 2 if NACHT <= f < MORGEN else 0


def zeichne(bild, x0, y0, zeilen, farben, links=False, spiegel=False):
    """Figur ab (x0, y0); links = Blick nach links, spiegel = rechtes Kind (ganzes Bild gespiegelt)."""
    breite = len(zeilen[0])
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != ".":
                x = x0 + (breite - 1 - dx if links else dx)
                bild.setze(63 - x if spiegel else x, y0 + dy, farben[c])


def gegraben(f, versatz):
    """Offene Spalten auf einer Seite."""
    if f >= GRABEN + versatz + STICHE * TAKT:
        return STICHE
    t = f - GRABEN - versatz
    return 0 if t < 0 else t // TAKT + (t % TAKT >= 2)


def zugeweht(x, f):
    """Höhe des hereingewehten Schnees in Spalte x (0–8): von den Eingängen her zur Mitte."""
    if f < ZUWEHEN:
        return 0
    d = min(x - W0, W1 - x)
    return max(0, min(8, int((f - ZUWEHEN) * 0.55 - d * 0.33 + 0.5)))


def haufen(bild, f, tag, spiegel, versatz):
    """Der Aushub wächst draußen zu einem kleinen Haufen und verweht in der Nacht."""
    n = max(0, min(STICHE, (f - GRABEN - versatz - 8) // TAKT))
    if f >= 224:
        n = 0
    elif f >= 214:
        n = min(n, 8)
    for a, b, y, ab in ((3, 6, 13, 3), (1, 8, 13, 7), (3, 6, 12, 12), (0, 9, 13, 16)):
        if n >= ab:
            for x in range(a, b + 1):
                xx = 63 - x if spiegel else x
                bild.setze(xx, y, KANTE[tag])
                if y == 12:
                    bild.setze(xx, 13, WAND[tag])


def brocken(bild, f, spiegel, versatz):
    """Bei jedem Wurf fliegt ein Schneebrocken unter der Decke entlang zum Eingang hinaus und fällt."""
    for c in range(STICHE):
        alter = f - (GRABEN + versatz + c * TAKT + 3)
        if not 0 <= alter < 12:
            continue
        x, y = 8 + c, T_OBEN
        for _ in range(alter):
            if x >= W0:
                x -= 3
            else:
                x, y = x - 2, y + 2
        if y <= 13 and x >= 0:
            for xx in (x, x + 1):
                bild.setze(63 - xx if spiegel else xx, y, WEISS)


def kind(bild, f, nr):
    muetze, jacke, hose, handschuh, blatt, spiegel, versatz = KINDER[nr]
    farben = {"m": muetze, "h": HAUT, "a": AUGE, "j": jacke, "b": hose, "g": handschuh, "c": handschuh,
              "s": STIEL, "S": blatt, "w": WEISS, "p": WEISS}
    fertig = GRABEN + versatz + STICHE * TAKT

    def z(x0, y0, zeilen, links=False):
        zeichne(bild, x0, y0, zeilen, farben, links, spiegel)

    if f < KOMMEN:                                                   # mit der Schaufel heran
        z(f - 5, 4, GEHT if f // 3 % 2 else STEHT)
    elif f < GRABEN + versatz:                                       # hinknien, Schaufel bereit
        z(6, T_OBEN, BEREIT)
    elif f < fertig:                                                 # Stich um Stich hinein
        c, p = divmod(f - GRABEN - versatz, TAKT)
        z(6 + c, T_OBEN, STICH if p < 2 else HEBEN if p == 2 else WURF)
    elif f < HINAUS:
        zeichne(bild, 29, T_UNTEN, ["ssS"], farben, False, spiegel)  # Schaufel liegt am Boden
        if f < JUBEL:                                                # durch! Die beiden sehen sich
            z(24, T_OBEN, KNIET)
        elif f < RUECKEN:                                            # Arme hoch
            z(24, T_OBEN, HOCH[((f - JUBEL) // 4 + nr) % 2])
        elif f < KLATSCH:
            z(25, T_OBEN, KNIET)
        elif f < KLATSCH + 8:                                        # zweimal abklatschen
            z(25, T_OBEN, HAND_DRAN if (f - KLATSCH) % 4 >= 2 else HAND_VOR)
        elif f < HINAUS - 2:                                         # Hände halten
            z(25, T_OBEN, HAND_DRAN)
        else:
            z(25, T_OBEN, KNIET)
    elif f < WINKEN:                                                 # umdrehen und hinauskrabbeln
        x0 = 23 - round(19 * (f - HINAUS) / (WINKEN - 1 - HINAUS))
        z(x0, 8, KRIECHT[(f - HINAUS) // 3 % 2], links=True)
    elif f < HEIM:                                                   # draußen: winken
        z(4, 4, WINKT[((f - WINKEN) // 3 + nr) % 2])
    elif f < NACHT:                                                  # heim
        z(3 - (f - HEIM + 1), 4, GEHT if (f - HEIM) // 3 % 2 else STEHT, links=True)


def bilder():
    liste = []
    for f in range(255):
        tag = licht(f)
        bild = Bild(HIMMEL[tag])
        if tag == 2:                                                 # Mond und Sterne, an den Rändern der Nacht blasser
            hell = 0.5 if f < NACHT + 3 or f >= MORGEN - 3 else 1.0
            for x, y, phase, periode in STERNE:
                bild.setze(x, y, dimmen(STERN, hell * (1.0 if (f + phase) % periode < periode * 0.6 else 0.5)))
            zeichne(bild, 57, 1, MONDSICHEL, {"m": dimmen(MOND, hell)})
            for x, start in FLOCKEN:
                if f >= start:
                    bild.setze(x, (f - start) // 2 - 1, SCHNEE)
        bild.rechteck(0, 14, 64, 1, KANTE[tag])                      # Boden
        bild.rechteck(0, 15, 64, 1, WAND[tag])
        for nr in (0, 1):
            haufen(bild, f, tag, KINDER[nr][5], KINDER[nr][6])
        offen = [gegraben(f, KINDER[0][6]), gegraben(f, KINDER[1][6])]
        for x in range(W0, W1 + 1):                                  # Schneewand mit runden Ecken
            oben = W_OBEN + (2 if x in (W0, W1) else 1 if x in (W0 + 1, W1 - 1) else 0)
            bild.setze(x, oben, KANTE[tag])
            bild.setze(x, oben + 1, HELL[tag])
            bild.rechteck(x, oben + 2, 1, 12 - oben, WAND[tag])
            if x < W0 + offen[0] or x > W1 - offen[1]:               # Tunnel
                h = zugeweht(x, f)
                bild.rechteck(x, T_OBEN, 1, 8 - h, HOHL)
                if 0 < h < 8:
                    bild.setze(x, T_UNTEN - h + 1, KANTE[tag])
        for nr in (0, 1):
            kind(bild, f, nr)
            brocken(bild, f, KINDER[nr][5], KINDER[nr][6])
        if DURCH <= f < DURCH + 3:                                   # die letzte Schicht zerstiebt
            k = f - DURCH
            for x, y in ((31 - k, 9 - k), (32 + k, 9 - k), (31 - k, 10 + k), (32 + k, 10 + k)):
                bild.setze(x, y, WEISS)
        if f in (KLATSCH + 2, KLATSCH + 6):                          # Klatsch: gelber Funke über den Händen
            for x, y in ((31, 8), (32, 8)):
                bild.setze(x, y, GELB)
        if f in (KLATSCH + 3, KLATSCH + 7):
            for x, y in ((30, 7), (33, 7), (31, 6), (32, 6)):
                bild.setze(x, y, GELB)
        liste.append(bild)
    return liste
