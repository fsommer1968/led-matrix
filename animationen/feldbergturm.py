"""Auf den Feldberg: Zwei Wanderer kämpfen sich von links im Schneetreiben zum Gipfelturm hinauf.
Der Sturm ist dunkel, der Wind treibt den Schnee in waagerechten Fahnen von rechts heran, die beiden
stemmen sich vornübergebeugt dagegen (Schal und Bommel flattern, der Vordere mit Stock, die Hintere
hält die Mütze fest); in einer Bö bleiben sie geduckt stehen. Vom Turm sieht man nur den
Schattenriss, die erleuchteten Fenster und das rote Licht am Mast. Dann zieht das Schneetreiben mit
dem Wind nach links ab: Die Wolkenkante wandert durchs Bild, dahinter blauer Himmel, der Turm steht
hell in der Sonne, links kommen die Sonne und über den Schwarzwaldhöhen die Alpenkette heraus. Die
Wanderer richten sich auf, schauen, gehen das letzte Stück, reißen am Turm die Arme hoch und gehen
hinein – da schiebt sich von rechts schon die nächste Schneewand heran. 255 Bilder, die Runde geht
ohne Sprung in sich über.

Sparsam gezeichnet (07.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln
und spaltenweise komprimiert. Darum kein Flockengestöber, sondern wenige waagerechte Schneefahnen
(gleiche Nachbarspalten, nur die beiden Enden kosten) und vier einzelne Flocken; sie liegen hinter
den Figuren, die im Sturm ihre vollen Farben behalten. Sturm und klare Sicht sind zwei Farbsätze
derselben Zeichnung, getrennt durch eine schräge Kante in vier Stufen; Himmel in zwei Streifen, Hang
in drei Stufen, die Fernsicht nur in der linken Ecke.
"""
from basis import B, GELB, H, HAUT, PINK, ROT, TUERKIS, WEISS, Bild

NAME = "feldbergturm"
TITEL = "Aufstieg zum Feldbergturm"
MODELL = "Fable xhigh"

# ── Farben: Sturm ──────────────────────────────────────────────────
S_HIMMEL = (30, 36, 60)                        # dunkles Schiefergrau, kein heller Brei
S_KANTE = (130, 140, 175)                      # Oberkante der Schneedecke
S_BODEN = (62, 70, 104)
FAHNE = (200, 210, 240)                        # Schneefahne nah
FAHNE_MATT = (105, 115, 155)                   # … und fern
RAND = (165, 175, 215)                         # Wolkenkante, von der Sonne beschienen
RAND_MATT = (85, 95, 135)
# ── Farben: klare Sicht ────────────────────────────────────────────
HIMMEL_OBEN = (0, 36, 130)
HIMMEL_UNTEN = (16, 70, 175)
SONNE = (255, 215, 40)
STRAHL = (255, 150, 0)
KANTE = (215, 225, 250)
BODEN = (110, 125, 180)
ALPEN = (225, 232, 255)                        # Schneegipfel in der Ferne
ALPEN_FUSS = (120, 140, 200)
WALD = (0, 50, 30)                             # dunkle Schwarzwaldhöhen davor
LAMPE = (255, 0, 0)
LAMPE_AUS = (90, 0, 0)
# Turm: Zeichen → (klare Sicht, Sturm)
TURM_FARBEN = {"M": ((170, 175, 190), (120, 130, 165)),              # Mast
               "D": (KANTE, (120, 130, 165)),                        # Schnee auf dem Dach
               "K": ((150, 154, 176), (58, 64, 96)),                 # Turmkopf, dunkler verkleidet
               "k": ((88, 92, 118), (58, 64, 96)),                   # … seine Schattenseite
               "G": ((20, 40, 95), (255, 190, 40)),                  # Fenster: Glas / erleuchtet
               "u": ((70, 74, 100), (58, 64, 96)),                   # Schatten unter dem Kopf
               "T": ((205, 210, 228), (78, 86, 122)),                # Schaft in der Sonne
               "t": ((120, 126, 155), (78, 86, 122)),                # … Schattenseite
               "O": ((33, 11, 0), (40, 46, 70))}                     # Holztür (BRAUN) auf hellem Stein
TURM = ["...M...",
        "DDDDDDD",
        "KKKKKkk",
        "KGGGGGk",
        "KKKKKkk",
        ".uuuuu.",
        ".TTTtt.",
        ".TTTtt.",
        ".TTTtt.",
        ".TTTtt.",
        ".TTOtt.",
        ".TTOtt.",
        ".TTOtt."]
TURM_X, TURM_Y = 51, 1                         # linke obere Ecke; darüber der Mast mit dem Licht
MAST_X = 54
# ── Wanderer ───────────────────────────────────────────────────────
AUGE = (60, 30, 15)
STOCK = (150, 155, 175)
VORN = {"w": WEISS, "m": GELB, "h": HAUT, "a": AUGE, "j": ROT, "r": (0, 60, 255), "g": WEISS,
        "s": STOCK, "b": (0, 130, 50), "c": (0, 200, 80)}
HINTEN = {"w": WEISS, "m": TUERKIS, "h": HAUT, "a": AUGE, "j": PINK, "r": (170, 0, 255), "g": WEISS,
          "s": None, "b": (230, 140, 0), "c": (255, 150, 0)}

# w Bommel, m Mütze, h Gesicht, a Auge, j Jacke, r Rucksack, g Handschuh, s Stock, b Hose.
# Gegen den Wind gestemmt (Blick nach rechts), 7 breit: Kopf zwei Spalten vor den Füßen.
BEUGE = [["....w..", "...mmm.", "...hha.", ".rjjj..", ".rjjjgs", "rjjj..s", ".bbb..s", ".b..b.s", "b...b.s"],
         ["....w..", "...mmm.", "...hha.", ".rjjj..", ".rjjjgs", "rjjj..s", ".bbb..s", "..bb..s", "..b...s"]]
# die Hintere ohne Stock: Arm vor dem Gesicht
BEUGE_ARM = [["....w..", "...mmm.", "...hhag", ".rjjjj.", ".rjjj..", "rjjj...", ".bbb...", ".b..b..", "b...b.."],
             ["....w..", "...mmm.", "...hhag", ".rjjjj.", ".rjjj..", "rjjj...", ".bbb...", "..bb...", "..b...."]]
# in der Bö: geduckt, Arm vor dem Gesicht
DUCKT = [".......", "....w..", "...mmm.", "...hhag", ".rjjjj.", "rjjj..s", "rjjj..s", ".b..b.s", "b...b.s"]
# aufrecht, 6 breit
GEHT = [["..w...", ".mmm..", ".hha..", "rjjj..", "rjjjgs", "rjjj.s", ".bbb.s", ".b.b.s", ".b.b.s"],
        ["..w...", ".mmm..", ".hha..", "rjjj..", "rjjjgs", "rjjj.s", ".bbb.s", "..bb.s", "..b..s"]]
SCHAUT = ["..w...", ".mmmg.", ".hhaj.", "rjjj..", "rjjj.s", "rjjj.s", ".bbb.s", ".b.b.s", ".b.b.s"]
# Jubel ohne Stock (der steckt im Schnee), 7 breit, eine Spalte weiter links gezeichnet
JUBEL = [["g..w..g", ".jmmmj.", "..hha..", ".rjjj..", ".rjjj..", ".rjjj..", "..bbb..", "..b.b..", "..b.b.."],
         ["...w...", "g.mmm.g", ".jhhaj.", ".rjjj..", ".rjjj..", ".rjjj..", "..bbb..", "..b.b..", "..b.b.."]]

# ── Ablauf ─────────────────────────────────────────────────────────
RUNDE = 255
AUF = 105                                      # die Wolkenkante kommt rechts ins Bild …
ZU = 219                                       # … und hier die nächste Schneewand
TEMPO = 2                                      # Spalten je Bild, wie die Schneefahnen
VERSATZ = [0] * 4 + [2] * 4 + [4] * 4 + [6] * 4    # die Kante hängt unten nach
BOE_VON, BOE_BIS = 66, 88                      # die beiden bleiben in der Bö stehen
JUBEL_BIS = 212
TUER_X = 52                                    # hier verschwinden sie im Turm
START = 243                                    # ab hier kommen (für die nächste Runde) die Nächsten
# Weg (Bild, linke Spalte der Figur), dazwischen gleichmäßig; sieht = die Kante ist über sie hinweg,
# los = weiter zum Turm, jubel = Arme hoch
VORN_WEG = dict(weg=[(START - RUNDE, -8), (BOE_VON, 14), (BOE_BIS, 14), (126, 25), (146, 25), (184, 43),
                     (JUBEL_BIS, 43), (230, 52)], sieht=126, los=146, jubel=186, takt=0, zurueck=False)
HINTEN_WEG = dict(weg=[(START - RUNDE, -17), (BOE_VON, 5), (BOE_BIS, 5), (126, 15), (148, 15), (188, 34),
                       (JUBEL_BIS, 34), (242, 52)], sieht=131, los=148, jubel=190, takt=4, zurueck=True)

# Schneefahnen: Zeile, Start, Tempo, Periode, Länge, Farbe (Tempo × 255 ist ein Vielfaches der Periode)
FAHNEN = [(0, 5, 2, 102, 4, FAHNE), (2, 60, 3, 85, 6, FAHNE), (4, 30, 1, 85, 3, FAHNE_MATT),
          (8, 15, 3, 153, 6, FAHNE), (10, 50, 1, 51, 2, FAHNE_MATT), (12, 40, 2, 102, 4, FAHNE)]
# einzelne Flocken: Start x, Start y; zwei Spalten je Bild nach links, alle drei Bilder eine Zeile tiefer
FLOCKEN = [(10, 2), (38, 7), (66, 13)]
# Bö: Zeile, Bild, in dem die Fahne rechts ins Bild kommt (vier Spalten je Bild, acht lang)
BOE = [(1, 60), (5, 64), (9, 62), (3, 70), (7, 74), (12, 68), (0, 76), (10, 78)]

STRAHLEN = [[(6, 0), (12, 0), (6, 6), (12, 6)], [(5, 3), (13, 3), (9, 7)]]
WALD_OBEN = [13] * 11 + [14] * 3                                     # Fernsicht links unten, je Spalte
ALPEN_OBEN = [12, 12, 11, 11, 12, 12, 11, 10, 10, 11, 12, 12, 13, 14]


def hang_y(x):
    """Oberkante der Schneedecke: links eine Stufe tiefer, dann die Gipfelfläche."""
    return 15 if x < 14 else 14


def klar(x, y, f):
    """Ist an dieser Stelle klare Sicht? Die erste Kante gibt sie frei, die zweite deckt sie zu."""
    offen = x >= B + TEMPO * (AUF - f) + VERSATZ[y]
    zu = x >= B + TEMPO * (ZU - f) + VERSATZ[y]
    return offen and not zu


def weg(punkte, f):
    """Linke Spalte der Figur im Bild f (zwischen den Wegpunkten gleichmäßig)."""
    if f >= START:
        f -= RUNDE
    for (f0, x0), (f1, x1) in zip(punkte, punkte[1:]):
        if f0 <= f <= f1:
            return x0 + (x1 - x0) * (f - f0) / max(1, f1 - f0)
    return None


def wanderer(bild, f, plan, farben):
    x = weg(plan["weg"], f)
    if x is None:
        return
    xi = round(x)
    schritt = int((x + 40) / 1.5) % 2                                # Schritt hängt am Weg: kein Gleiten
    boden = hang_y(xi + 2)
    stock = farben["s"] is not None
    dx, spiegeln = 0, False
    if f >= START or not klar(min(max(xi + 3, 0), B - 1), boden - 5, f):     # im Sturm
        if BOE_VON + 2 <= f < BOE_BIS - 2:
            zeilen, kopf = DUCKT, 3
        else:
            zeilen, kopf = (BEUGE if stock else BEUGE_ARM)[schritt], 2
        bild.setze(xi + 2, boden - 9 + kopf, farben["c"])            # Schal flattert nach hinten
        bild.setze(xi + 1, boden - 9 + kopf - (f // 3) % 2, farben["c"])
    elif plan["jubel"] <= f < JUBEL_BIS:                             # am Turm: Arme hoch, Stock steckt
        hoch = ((f + plan["takt"]) // 4) % 2
        zeilen = JUBEL[hoch]
        if stock:
            for k in range(5):
                bild.setze(xi + 5, boden - 1 - k, farben["s"])
        dx = -1
        boden -= 1 - hoch                                            # Hüpfer
    elif plan["sieht"] + 3 <= f < plan["los"] - 2:                   # aufgerichtet: Hand über die Augen,
        zeilen, spiegeln = SCHAUT, plan["zurueck"]                   # die Hintere dreht sich zur Fernsicht um
    else:
        zeilen = GEHT[schritt]
    for dy, zeile in enumerate(zeilen):
        for k, c in enumerate(zeile):
            x = xi + dx + (4 - k if spiegeln else k)
            if c != "." and x < TUER_X:
                bild.setze(x, boden - 9 + dy, farben[c])


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(S_HIMMEL)
        k = [[klar(x, y, f) for x in range(B)] for y in range(H)]
        # Himmel: klar zwei blaue Streifen, im Sturm dunkel mit Schneefahnen und Flocken
        for y in range(H):
            for x in range(B):
                if k[y][x]:
                    bild.setze(x, y, HIMMEL_OBEN if y < 8 else HIMMEL_UNTEN)
        for zeile, start, tempo, periode, laenge, farbe in FAHNEN:
            x0 = (start - tempo * f) % periode - laenge
            for x in range(x0, x0 + laenge):
                if 0 <= x < B and not k[zeile][x]:
                    bild.setze(x, zeile, farbe)
        for start_x, start_y in FLOCKEN:
            x, y = (start_x - 2 * f) % 85, (start_y + f // 3) % 17
            if x < B and y < H and not k[y][x]:
                bild.setze(x, y, FAHNE)
        for zeile, start in BOE:
            x0 = B + 4 * (start - f)
            for x in range(x0, x0 + 8):
                if 0 <= x < B and not k[zeile][x]:
                    bild.setze(x, zeile, FAHNE)
        if not k[2][TURM_X - 1]:                                     # Schneefahne am Turmdach
            for x in range(TURM_X - 2 - (f // 3) % 3, TURM_X):
                bild.setze(x, TURM_Y + 1, FAHNE_MATT)
        # Wolkenkante: heller Saum auf der Sturmseite
        for y in range(H):
            for x in range(B):
                if not k[y][x]:
                    if (x > 0 and k[y][x - 1]) or (x < B - 1 and k[y][x + 1]):
                        bild.setze(x, y, RAND)
                    elif (x > 1 and k[y][x - 2]) or (x < B - 2 and k[y][x + 2]):
                        bild.setze(x, y, RAND_MATT)
        # Sonne, Alpen und Schwarzwaldhöhen: nur bei klarer Sicht
        for y in range(1, 6):
            for x in range(7, 12):
                if k[y][x] and (x - 9) ** 2 + (y - 3) ** 2 <= 7:
                    bild.setze(x, y, SONNE)
        for x, y in STRAHLEN[(f // 8) % 2] if STRAHLEN else []:
            if k[y][x]:
                bild.setze(x, y, STRAHL)
        for x, (wald, alpen) in enumerate(zip(WALD_OBEN, ALPEN_OBEN)):
            for y in range(alpen, hang_y(x)):
                if k[y][x]:
                    bild.setze(x, y, WALD if y >= wald else ALPEN if y == alpen else ALPEN_FUSS)
        # Schneedecke
        for x in range(B):
            y0 = hang_y(x)
            bild.setze(x, y0, KANTE if k[y0][x] else S_KANTE)
            for y in range(y0 + 1, H):
                bild.setze(x, y, BODEN if k[y][x] else S_BODEN)
        # Wanderer (hinter dem Turm, in den sie am Ende gehen)
        wanderer(bild, f, HINTEN_WEG, HINTEN)
        wanderer(bild, f, VORN_WEG, VORN)
        # Turm: Mast mit Licht, Schneedach, Kopf mit Fensterband, Schaft mit Tür
        bild.setze(MAST_X, 0, LAMPE if f % 17 < 7 else LAMPE_AUS)
        for dy, zeile in enumerate(TURM):
            for dx, c in enumerate(zeile):
                if c != ".":
                    x, y = TURM_X + dx, TURM_Y + dy
                    bild.setze(x, y, TURM_FARBEN[c][0 if k[y][x] else 1])
        liste.append(bild)
    return liste
