"""Fischotter: Zwei Otter rutschen nacheinander bäuchlings die Eisbahn im Schneehang hinunter und
platschen in den Teich. Der erste taucht auf und duckt sich weg, als der zweite angerutscht kommt;
dann schauen beide Köpfe aus dem Wasser, blinzeln, tauchen ab, steigen nacheinander ans Ufer und
hoppeln mit krummem Rücken die Bahn hinauf aus dem Bild – gleich darauf kommen sie wieder
angerutscht. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum fällt der Hang in Stufen von sechs gleichen Spalten, der Schnee
ist eine Fläche, das Wasser hat zwei Töne, am Himmel stehen nur Mond und zwei Sterne. Die Otter
sind groß (17 breit, 6 hoch), dunkel vor dem Schnee, mit hellem Bauch und Gesicht; sie sitzen
spaltenweise auf der Bahn auf und schmiegen sich so ans Gefälle.
"""
from basis import B, NACHTBLAU, WEISS, Bild, dimmen

NAME = "fischotter"
TITEL = "Otter auf der Schneerutsche"
MODELL = "Fable xhigh"

KANTE = (215, 225, 250)                        # Schneekamm vor dem Himmel
SCHNEE = (78, 90, 140)                         # Schneefläche, gedämpft (große Fläche)
EIS = (110, 190, 255)                          # die blank gerutschte Bahn
SPIEGEL = (10, 80, 190)                        # Wasseroberfläche
WASSER = (0, 28, 95)
GISCHT = (150, 210, 255)
MOND = (240, 230, 170)
STERN = (255, 240, 200)
STERNE = [(33, 1, 0, 32), (47, 3, 11, 40)]     # x, y, Phase, Periode
TANNE = (0, 95, 35)
TANNEN = [(7, 7), (19, 5)]                     # vorn am Hangfuß: Mitte x, Höhe
FELL = (74, 40, 11)                            # dunkel: Braun leuchtet auf den LEDs sonst orange
DUNKEL = (30, 12, 2)
CREME = (235, 205, 160)
AUGE = (0, 0, 0)
FARBEN = {"d": FELL, "t": DUNKEL, "p": DUNKEL, "c": CREME, "a": AUGE, "n": AUGE}

UFER = 42                                      # erste Wasserspalte
WASSER_Y = 12                                  # Zeile der Wasseroberfläche

# Otter, Blick nach rechts: d Fell, c heller Bauch/Kehle/Schnauze, t Schwanz, p Pfoten, a Auge, n Nase
RUTSCHT = [["............ddd..", "...........ddadd.", "....dddddddddcccn", "ttdddddddddddcc..",
            "..tddddddddccc...", "...p.cccccccp...."],
           ["............ddd..", "...........ddadd.", "t...dddddddddcccn", ".tdddddddddddcc..",
            "..tddddddddccc...", "...p.cccccccp...."]]
GESTRECKT = ["............ddd..", "...........ddadd.", "...ddddddddddcccn", "ttdddddddddccc...",
             "t..ccccccccc.....", "...p.p....p.p...."]
GEBUCKELT = ["......ddddd......", "....ddddddddddd..", "...ddddddddddadd.", "..dddcccccdddcccn",
             ".tddc.....cdcc...", "tt.pp.....pp....."]
# Kopf von vorn, schaut aus dem Wasser: kleine Ohren, dunkle Augen, helle Schnauze mit dunkler Nase
KOPF = [".d.....d.", "ddddddddd", "ddadddadd", "dddcncddd", ".dcccccd.", "..ccccc.."]
KOPF_ZU = [".d.....d.", "ddddddddd", "ddddddddd", "dddcncddd", ".dcccccd.", "..ccccc.."]         # blinzelt

# Ablauf: Start im Umlauf, Spalte des Kopfes, wann der Kopf aus dem Wasser schaut (von, bis),
# wann der Otter ans Ufer steigt – alles in Bildern seit dem eigenen Start
RUTSCH = 52                                    # Dauer der Abfahrt (Nase von -1 bis weit unter Wasser)
STEIGEN = 98                                   # Dauer des Aufstiegs bis oben aus dem Bild
OTTER = [(0, 44, [(62, 78), (96, 116)], 122),  # der erste duckt sich vor dem Platsch des zweiten
         (40, 54, [(62, 100)], 111)]           # der zweite schaut länger und folgt, wenn die Bahn frei ist
SPRITZER = [(-0.8, -1.1), (-0.45, -1.6), (-0.15, -2.0), (0.2, -2.1), (0.55, -1.7), (0.95, -1.2)]   # Tropfen: vx, vy


def bahn_y(x):
    """Zeile der Eisbahn: alle sechs Spalten eine Stufe tiefer, unten auf Wasserhöhe."""
    return 6 + x // 6


def boden_y(x):
    """Worauf der Otter aufliegt: die Bahn, im Teich eine Rampe unter Wasser."""
    return bahn_y(x) if x < UFER else WASSER_Y + (7 * (x - UFER + 1) + 9) // 10


def kamm_y(x):
    """Oberkante des Schnees: sieben Zeilen über der Bahn, hinter dem Teich ein flaches Ufer."""
    return bahn_y(x) - 7 if x < UFER else 6


def auf_bahn(bild, x0, zeilen, spiegeln=False):
    """Zeichnet den Otter so, dass jede Spalte auf der Bahn aufsitzt; unter Wasser ist er nicht zu sehen."""
    breite = len(zeilen[0])
    for dx in range(breite):
        x = x0 + dx
        spalte = breite - 1 - dx if spiegeln else dx
        oben = boden_y(x) - len(zeilen)
        for dy, zeile in enumerate(zeilen):
            if zeile[spalte] != "." and (x < UFER or oben + dy < WASSER_Y):
                bild.setze(x, oben + dy, FARBEN[zeile[spalte]])


def tanne(bild, x, hoehe):
    """Kleine Tanne vorn im Schnee: alle zwei Zeilen eine Stufe breiter, Schnee auf Spitze und Astenden."""
    for k in range(hoehe):
        halb = (k + 1) // 2
        y = 16 - hoehe + k
        bild.rechteck(x - halb, y, 2 * halb + 1, 1, TANNE)
        if k % 2:
            bild.setze(x - halb, y, KANTE)
            bild.setze(x + halb, y, KANTE)
    bild.setze(x, 16 - hoehe, KANTE)


def nase_x(t):
    """Abfahrt: gleitet an und wird schneller."""
    u = t / RUTSCH
    return round(-1 + 67 * (0.35 * u + 0.65 * u * u))


PLATSCH = next(t for t in range(RUTSCH) if nase_x(t) >= UFER + 1)       # die Nase trifft das Wasser


def otter(bild, t, kopf_x, schaut, steigt):
    """Ein Otter im Bild t seines Umlaufs."""
    if t < RUTSCH:                                                   # rutscht bäuchlings hinunter
        x0 = nase_x(t) - 16
        auf_bahn(bild, x0, RUTSCHT[(t // 4) % 2])
        if t > 6 and x0 < UFER - 2:                                  # Schnee stäubt hinter ihm auf
            for k in range(2):
                sx = x0 - 1 - 2 * k - t % 2
                bild.setze(sx, bahn_y(sx) - 1 - (k + t) % 2, dimmen(WEISS, 0.9 - 0.3 * k))
    for von, bis in schaut:                                          # Kopf taucht auf und schaut
        if von <= t < bis:
            hoch = min(6, 2 * (t - von + 1), 2 * (bis - t))
            blinzelt = (t - von) % 20 in (11, 12)
            for dy, zeile in enumerate((KOPF_ZU if blinzelt else KOPF)[:hoch]):
                for dx, c in enumerate(zeile):
                    if c != ".":
                        bild.setze(kopf_x + dx, WASSER_Y - hoch + dy, FARBEN[c])
            if (t // 3) % 2:                                         # Ring um den Hals
                bild.setze(kopf_x, WASSER_Y, GISCHT)
                bild.setze(kopf_x + 8, WASSER_Y, GISCHT)
    if steigt - 8 <= t < steigt:                                     # schwimmt zum Ufer: Kielwelle
        x = UFER + 3 + round((kopf_x - UFER) * (steigt - t) / 8)
        bild.setze(x, WASSER_Y, GISCHT)
        bild.setze(x + 2, WASSER_Y, GISCHT)
    elif steigt <= t < steigt + STEIGEN:                             # steigt aus und hoppelt hinauf
        x0 = round(UFER + 3 - (t - steigt) * 0.63)
        auf_bahn(bild, x0, GEBUCKELT if (t // 4) % 2 else GESTRECKT, spiegeln=True)
    # Platsch: Gischt schäumt auf, Tropfen fliegen im Bogen, danach laufen Ringe über das Wasser
    k = t - PLATSCH
    if 0 < k < 10:
        bild.rechteck(UFER, WASSER_Y - 1, 6 if k < 7 else 3, 1, WEISS)
        if 1 < k < 7:
            bild.rechteck(UFER + 1, WASSER_Y - 2, 4, 1, WEISS)
    if 0 < k < 20:
        for vx, vy in SPRITZER:
            for j in (k, k - 1) if k < 6 else (k,):                  # anfangs als Strahl, dann einzelne Tropfen
                y = WASSER_Y - 1 + vy * j + 0.11 * j * j
                if y < WASSER_Y - 0.5:
                    bild.setze(UFER + 2 + vx * j, y, WEISS if k < 8 else GISCHT)
    if 6 < k < 24:
        for x in (UFER + 3 + k // 2, UFER + 3 - k // 2):
            if x >= UFER:
                bild.setze(x, WASSER_Y, GISCHT)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(58, 2, 2.2, MOND)
        for x in range(B):
            y0 = kamm_y(x)
            bild.setze(x, y0, KANTE)
            if x < UFER:
                bild.rechteck(x, y0 + 1, 1, 15 - y0, SCHNEE)
                bild.setze(x, bahn_y(x), EIS)
            else:
                bild.rechteck(x, y0 + 1, 1, WASSER_Y - y0 - 1, SCHNEE)
                bild.setze(x, WASSER_Y, SPIEGEL)
                bild.rechteck(x, WASSER_Y + 1, 1, 3, WASSER)
        for x, hoehe in TANNEN:
            tanne(bild, x, hoehe)
        for start, kopf_x, schaut, steigt in reversed(OTTER):
            otter(bild, (f - start) % 255, kopf_x, schaut, steigt)
        liste.append(bild)
    return liste
