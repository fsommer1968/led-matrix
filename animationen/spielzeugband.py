"""Spielzeugband (beim Weihnachtsmann): Ein Fließband läuft von links nach rechts durch die
Spielzeugmaschine. Links fahren drei bunte Klötze heran und verschwinden in der Maschine; sie
rumpelt, im Guckfenster wirbeln die Klotzfarben, aus dem Schlot sprühen Funken – wird das Fenster
grün, kommt rechts ein fertiges Spielzeug heraus: ein rotes Auto, ein Teddy, eine Lok. Der Wichtel
(rote Zipfelmütze, weißer Bart, grüne Jacke) tritt heran und prüft es: Das Auto stupst er an, es
rollt zur Maschine und zurück; der Teddy winkt und schickt Herzchen; die Lok dreht die Räder und
dampft. Dann jubelt der Wichtel, und das Band fährt einen Platz weiter. Die Runde geht ohne Sprung
in sich über – 255 Bilder.

Takt 85 Bilder (3 Takte = 255): 22 Bilder fährt das Band einen Platz weiter (ein Bildpunkt je
Bild), 63 Bilder steht es. Plätze im Abstand von 22: Klötze (A), in der Maschine (M), Prüfplatz (T),
danach aus dem Bild.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum eine einfarbige dunkle Wand, Maschine und Klötze aus
gleichen Nachbarspalten, nur ein Wichtel (dafür groß, mit Beinen, vor dem Band, spiegelgleich
gezeichnet), Band ohne Stützen (zwei Stützen kosteten 4700 Bytes, die Nähte kosten 6000). Teddyfell
sehr dunkles Braun (leuchtet sonst orange), Schnauze und Bauch blass wie HAUT, damit er sich von
der Wand abhebt.
"""
from basis import B, BLAU, GELB, GOLD, GRUEN, HAUT, HELLBLAU, PINK, ROT, WEISS, Bild

NAME = "spielzeugband"
TITEL = "Spielzeug vom Fließband"
MODELL = "Fable xhigh"

WAND = (0, 0, 22)
BAND_OBEN = (150, 150, 170)
BAND = (45, 45, 60)
NAHT = (110, 110, 130)
MASCH = (75, 0, 115)                           # gedämpftes Lila (große Fläche)
SOCKEL = (40, 0, 65)
SCHLOT = (120, 120, 145)
FERTIG = (60, 255, 60)
FELL = (80, 31, 0)                             # Teddy, Helligkeitsstufe 10
AUGE = (0, 0, 0)
RAD = (90, 90, 100)
DAMPF = (150, 150, 170)

TAKT, FAHRT = 85, 22                           # 3 Takte = 255; 3 × 22 = 66 = 11 Nähte
NAHT_ABSTAND = 6
A, M, T = 3, 25, 47                            # Plätze: Klötze, Maschine, Prüfplatz
W_X = 55                                       # Wichtel (linke Spalte der Figur) in Ruhe
ARBEIT_AB, ARBEIT_BIS = 3, 50                  # Maschine arbeitet (Bilder seit dem Halt)

# Klötze je Spielzeug (unten links, unten rechts, oben): Auto, Teddy, Lok
KLOETZE = [(ROT, ROT, HELLBLAU), (FELL, FELL, PINK), (BLAU, ROT, GELB)]

# Spielzeug (Blick nach rechts), steht auf dem Band (unterste Zeile y 11)
AUTO = [["..rrrr...",
         ".rhhrhr..",
         "rrrrrrrrr",
         "rrrrrrrry",
         ".kw...kw."],
        ["..rrrr...",
         ".rhhrhr..",
         "rrrrrrrrr",
         "rrrrrrrry",
         ".wk...wk."]]
AUTO_F = {"r": ROT, "h": HELLBLAU, "y": GELB, "k": RAD, "w": WEISS}
TEDDY = [["ff...ff",                           # Arme unten
          ".fffff.",
          ".fafaf.",
          ".fhhhf.",
          "ffpppff",
          ".fhhhf.",
          ".ff.ff."],
         ["ff...ff",                           # Arme oben (winkt)
          ".fffff.",
          ".fafaf.",
          "ffhhhff",
          ".fpppf.",
          ".fhhhf.",
          ".ff.ff."]]
TEDDY_F = {"f": FELL, "a": AUGE, "h": HAUT, "p": PINK}
LOK = [["rrrr...yy.",
        "rhhr...yy.",
        "rhhr.bbbbb",
        "rrrrbbbbbb",
        "rrrrbbbbbb",
        "rrrrrrrrrr",
        ".ow.ow.ow."],
       ["rrrr...yy.",
        "rhhr...yy.",
        "rhhr.bbbbb",
        "rrrrbbbbbb",
        "rrrrbbbbbb",
        "rrrrrrrrrr",
        ".wo.wo.wo."]]
LOK_F = {"r": ROT, "h": GELB, "b": BLAU, "y": GELB, "o": GOLD, "w": WEISS}
HERZ = ["p.p", "ppp", ".p."]
WOLKE = [".d.", "ddd", ".d."]
RING = [".ooo.", "o...o", "o...o", "o...o", ".ooo."]
BOGEN = [(0, 1), (1, 0), (2, 0), (3, 1), (4, 2), (5, 3)]      # Funken: Spalte ab Schlot, Zeile
AUTO_WEG = [(8, 0), (20, -8), (24, -8), (38, 0)]              # (Bild, Versatz): hin, halten, zurück

# Wichtel von vorn, 13 hoch (y 3–15), steht vor dem Band; spiegelgleich (vier verschiedene Spalten)
WICHTEL = ["....w....",
           "....r....",
           "...rrr...",
           "..rrrrr..",
           "..hhhhh..",
           "..hkhkh..",
           "..gwwwg..",
           ".gggwggg.",
           ".ggggggg.",
           "..yyyyy..",
           "..ggggg..",
           "..gg.gg..",
           "..rr.rr.."]
JUBEL = ["....w....",
         "....r....",
         "...rrr...",
         "..rrrrr..",
         "h.hhhhh.h",
         "g.hkhkh.g",
         ".ggwwwgg.",
         "..ggwgg..",
         "..ggggg..",
         "..yyyyy..",
         "..ggggg..",
         "..gg.gg..",
         "..rr.rr.."]
WICHTEL_F = {"w": WEISS, "r": ROT, "h": HAUT, "k": AUGE, "g": GRUEN, "y": GOLD}


def band(bild, weg):
    """Band mit Nähten (wandern mit)."""
    bild.rechteck(0, 12, B, 1, BAND_OBEN)
    bild.rechteck(0, 13, B, 1, BAND)
    for x in range(B):
        if (x - weg) % NAHT_ABSTAND == 0:
            bild.setze(x, 13, NAHT)


def kloetze(bild, cx, sorte):
    links, rechts, oben = KLOETZE[sorte]
    bild.rechteck(cx - 3, 9, 3, 3, links)
    bild.rechteck(cx + 1, 9, 3, 3, rechts)
    bild.rechteck(cx - 1, 6, 3, 3, oben)


def spielzeug(bild, sorte, cx, phase=0):
    """Spielzeug sorte (0 Auto, 1 Teddy, 2 Lok) mit Mitte cx auf dem Band."""
    if sorte == 0:
        bild.figur(cx - 4, 7, AUTO[phase], AUTO_F)
    elif sorte == 1:
        bild.figur(cx - 3, 5, TEDDY[phase], TEDDY_F)
    else:
        bild.figur(cx - 5, 5, LOK[phase], LOK_F)


def maschine(bild, q, sorte):
    """Maschine über M; q = Bilder seit dem Halt (negativ, solange das Band fährt)."""
    arbeitet = ARBEIT_AB <= q < ARBEIT_BIS
    dy = -1 if arbeitet and (q // 3) % 2 else 0          # rumpelt
    x0 = M - 8
    bild.rechteck(x0 + 11, 2 + dy, 3, 3, SCHLOT)
    bild.rechteck(x0, 5 + dy, 17, 9, MASCH)
    bild.rechteck(x0, 14 + dy, 17, 2, SOCKEL)
    bild.rechteck(x0, 5 + dy, 17, 1, GOLD)
    if arbeitet:                                         # im Fenster wirbeln die Klotzfarben
        innen = KLOETZE[sorte][(q // 2) % 3]
        if innen == FELL:                                # Braun wäre im Fenster kaum zu sehen
            innen = GOLD
    elif 0 <= q < ARBEIT_AB:
        innen = AUGE
    else:                                                # fertig: grün, bis das Spielzeug draußen ist
        innen = FERTIG
    bild.rechteck(M - 1, 8 + dy, 3, 3, innen)
    bild.figur(M - 2, 7 + dy, RING, {"o": GELB})
    if arbeitet:                                         # Funken aus dem Schlot, je ein Bogen links/rechts
        for k in range(2):
            sx, sy = BOGEN[(q + 3 * k) % 6]
            x = x0 + 14 + sx if k == 0 else x0 + 10 - sx
            bild.setze(x, sy, (GELB, WEISS, GOLD)[(q + k) % 3])


def versatz(q, punkte):
    """Geradlinig zwischen den Stützpunkten (Bild, Versatz)."""
    alt_q, alt = 0, 0
    for bis, ziel in punkte:
        if q < bis:
            return round(alt + (ziel - alt) * (q - alt_q) / (bis - alt_q))
        alt_q, alt = bis, ziel
    return alt


def pruefen(bild, sorte, q):
    """Das Spielzeug am Prüfplatz T zeigt, was es kann; q = Bilder seit dem Halt."""
    if sorte == 0:                                       # Auto rollt zur Maschine und zurück
        dx = versatz(q, AUTO_WEG)
        rollt = AUTO_WEG[0][0] <= q < AUTO_WEG[-1][0] and not 20 <= q < 24
        spielzeug(bild, 0, T + dx, (q // 2) % 2 if rollt else 0)
    elif sorte == 1:                                     # Teddy winkt, Herzchen steigen
        winkt = 12 <= q < 44
        spielzeug(bild, 1, T, (q // 4) % 2 if winkt else 0)
        for k, start in enumerate((12, 22, 32)):
            t = q - start
            if 0 <= t < 16:
                bild.figur(37 + 2 * (k % 2), 6 - t // 2, HERZ, {"p": ROT if k % 2 else PINK})
    else:                                                # Lok dreht die Räder und dampft
        laeuft = 10 <= q < 44
        spielzeug(bild, 2, T, (q // 2) % 2 if laeuft else 0)
        for start in (10, 18, 26, 34):
            t = q - start
            if 0 <= t < 3:
                bild.rechteck(T + 2, 3, 2, 2, WEISS)
            elif 3 <= t < 12:
                bild.figur(T + 1 - t // 4, 4 - t // 2, WOLKE, {"d": WEISS if t < 7 else DAMPF})


def wichtel(bild, q):
    """Tritt zum Prüfen zwei Schritte vor, stupst das Spielzeug an, tritt zurück und jubelt."""
    vor = 0
    if 2 <= q < 4 or 44 <= q < 46:
        vor = 1
    elif 4 <= q < 44:
        vor = 2
    x0 = W_X - vor
    if 48 <= q < 60:
        bild.figur(x0, 3 - (1 if (q - 48) // 3 % 2 == 0 else 0), JUBEL, WICHTEL_F)
        return
    bild.figur(x0, 3, WICHTEL, WICHTEL_F)
    if 6 <= q < 12:                                      # Arm ausgestreckt
        bild.setze(x0, 10, GRUEN)
        bild.setze(x0 - 1, 10, HAUT)


def bilder():
    liste = []
    for f in range(255):
        takt, p = divmod(f, TAKT)
        m = min(p + 1, FAHRT)                            # in diesem Takt gefahrene Bildpunkte
        q = p - FAHRT                                    # Bilder seit dem Halt (negativ: fährt)
        bild = Bild(WAND)
        band(bild, takt * FAHRT + m)
        if q < 0:
            kloetze(bild, A - FAHRT + m, takt % 3)       # neue Klötze fahren herein
            kloetze(bild, A + m, (takt - 1) % 3)         # Klötze fahren in die Maschine
            spielzeug(bild, (takt - 2) % 3, M + m)       # fertiges Spielzeug kommt heraus
            spielzeug(bild, (takt - 3) % 3, T + m)       # geprüftes fährt hinaus
        else:
            kloetze(bild, A, takt % 3)
            pruefen(bild, (takt - 2) % 3, q)
        maschine(bild, q, (takt - 1) % 3)
        wichtel(bild, q)
        liste.append(bild)
    return liste
