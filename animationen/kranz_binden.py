"""Kranz binden: Blick auf den Tisch in der Weihnachtsstube. Zwei Hände legen einen Strohreif hin
und binden ihn rundherum mit Tannengrün ein – eine Hand bringt Zweig um Zweig von unten herauf und
hält ihn zwischen Daumen und Fingern an, die andere wickelt mit der goldenen Drahtrolle darum,
Stück für Stück wird aus dem dünnen gelben Reif ein dicker grüner Kranz. Dann stecken die Hände
vier rote Kerzen hinein (erst außen, dann hinten), heften vorn zwei rote Schleifen an, reißen ein
Streichholz an und zünden die erste Kerze an: Die Flamme wächst, der Kranz leuchtet auf, das
Streichholz wird ausgeblasen (Rauch). Zum Schluss fassen beide Hände den fertigen Kranz und tragen
ihn vom Tisch – der Tisch ist wieder leer. In der Wand rechts ein kleines Fenster mit Schnee auf
dem Sims, draußen fallen zwei Flocken. 255 Bilder, kein Text, die Runde schließt ohne Sprung (sie
beginnt und endet mit dem leeren Tisch, die Flocken fallen in ganzen Durchläufen je Runde).

Anders als advent1–4 (Kranz als Band von der Seite, Kerzen fallen von oben): hier liegt der Kranz
als Ring mit Loch schräg von oben gesehen auf dem Tisch und entsteht unter den Händen.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ist der Kranz links und rechts spiegelgleich, sein
Nadelmuster wiederholt sich in der Mitte alle drei Spalten, die Hände sind senkrechte Streifen aus
gleichen Spalten (Ärmel bis zum unteren Rand), die Wand ist schwarz, das Fenster hat nur eine
Sprosse (kostet mit den zwei Flocken rund 9 KB), der Kranz ist in einem Bild überall gleich hell.
"""
import math
import random

from basis import B, GOLD, HAUT, SCHWARZ, Bild, dimmen

NAME = "kranz_binden"
TITEL = "Hände binden den Adventskranz"

TISCH = (41, 15, 0)                            # Tischplatte: große Fläche, sehr dunkles Holz
TISCH_HELL = (58, 22, 0)                       # … im Kerzenschein (zwei Helligkeitsstufen der Matrix mehr)
TISCH_Y = 7                                    # hintere Tischkante; darüber die schwarze Wand
STROH = {"o": (150, 120, 10), "s": (90, 70, 5)}                      # Strohreif, unten dunkler
NADEL = {"l": (30, 210, 50), "m": (0, 140, 25), "d": (0, 80, 16)}
KERZENROT = (200, 0, 30)
KERZE_OBEN = (255, 60, 60)                     # oberer Rand der Kerze
DOCHT = (110, 85, 60)
BAND = (255, 0, 0)                             # Schleifen
KNOTEN = GOLD
AERMEL, BUND = (0, 40, 130), (200, 200, 220)   # blauer Pulli mit hellem Bündchen
DRAHT = GOLD                                   # Rolle mit Bindedraht
HOLZ = (100, 78, 45)                           # Streichholz (gedämpft, sonst leuchtet Holz orange)
KOPF = (150, 0, 20)                            # … sein Kopf, solange er nicht brennt
RAUCH = (120, 120, 140)
AUS = 188                                      # das Streichholz wird ausgeblasen …
RAUCH_X, RAUCH_Y = 13, 6                       # … und zwar hier (Kopf des Streichholzes)
SCHEIN = (52, 22, 8)                           # warmer Hof um die Flamme
WARM = (255, 150, 70)                          # oberer Rand der brennenden Kerze
NACHT = (0, 5, 34)                             # Fensterglas: Nacht draußen
RAHMEN = (84, 76, 67)                          # Fensterrahmen (gedämpft)
FLOCKE = (170, 180, 215)
SIMS = (95, 105, 140)                          # Schnee auf dem Fenstersims
FENSTER_X, FENSTER_B = 51, 11                  # Fenster in der Wand rechts: Zeilen 0 bis 5, eine Sprosse
# Flocken vor dem Fenster: Spalte, Startzeile, Durchläufe je Runde (ganzzahlig: schließt ohne Sprung)
FLOCKEN = [(53, 1.0, 4), (58, 3.5, 5)]
DUNKEL = 0.75                                  # Helligkeit von Kranz und Kerzen, solange keine brennt

# Fertiger Kranz, schräg von oben: 30 Spalten ab KX, Zeilen KY bis KY+8 (hinten zwei Zeilen und
# Nadelspitzen, Loch, vorn drei Zeilen). Linke Hälfte: sechs Spalten Ende, dann die Kachel aus
# drei Spalten; die rechte Hälfte ist das Spiegelbild. l hell, m mittel, d dunkel.
KX, KY = 17, 7
ENDE = ["......",
        "...mmm",
        ".mmlmm",
        "mlmmmm",
        "mmmlmm",
        "mmmmml",
        ".dmmmm",
        "...ddd",
        "....d."]
KACHEL = [".m.",
          "lmm",
          "mmd",
          "...",
          "...",
          "lmm",
          "mml",
          "dmd",
          ".d."]
KRANZ = [(ende + kachel * 3) + (ende + kachel * 3)[::-1] for ende, kachel in zip(ENDE, KACHEL)]
# Strohreif: dünn, liegt genau unter dem Grün (Zeilen 9 bis 13)
REIF_X, REIF_Y = 18, 9
REIF = ["..oooooooooooooooooooooooo..",
        "oo........................oo",
        "oo........................oo",
        "..oooooooooooooooooooooooo..",
        "..ssssssssssssssssssssssss.."]
ZWEIG = ["lmlml", "mmmmm"]                      # Tannenzweig in der Hand

# Kerzen: linke Spalte, oberste Zeile (drei breit, fünf hoch); Reihenfolge des Steckens
KERZEN = [(18, 6), (43, 6), (26, 4), (35, 4)]
KERZE_AB = [103, 112, 121, 130]                # sieben Bilder später steht die Kerze im Kranz
SCHLEIFEN = [(23, 150), (36, 158)]             # linke Spalte, ab wann sie sitzt (Zeilen 12 bis 14)
SCHLEIFE = ["rr.rr", "rrkrr", "r...r"]          # zwei Schlaufen, Knoten, zwei Enden
ZUEND = 179                                    # die erste Kerze brennt
FX = KERZEN[0][0] + 1                          # Spalte ihres Dochts
FY = KERZEN[0][1] - 1                          # Zeile des Dochts

BINDEN_AB, BINDEN_JE = 16, 14                  # sechs Stücke Grün, je 14 Bilder
REIF_AB = 3                                    # der Strohreif kommt
FORT_AB = 241                                  # der fertige Kranz wird vom Tisch gehoben
FORT = [1, 2, 3, 5, 7, 9, 11, 13, 15, 17]      # … so viele Zeilen ist er dann schon gesunken

# Wege der Hände: (Bild, linke Spalte, Zeile der Fingerspitzen, was sie hält); dazwischen geradlinig.
# zweig, schleife: hält es zwischen Daumen und Fingern; kerze: trägt sie in der Faust herauf;
# draht: hält die Rolle; wickel: wickelt (Hand wippt); holz/blitz/feuer/aus: Streichholz.
# Zeile 16 und mehr = unter dem Tisch.
LINKS = [(3, 15, 17, None), (10, 15, 10, None), (12, 15, 10, None), (15, 10, 18, None),
         # Stück 1 (linkes Ende): wickelt von außen
         (16, 11, 18, "draht"), (20, 11, 9, "wickel"), (25, 11, 9, "draht"), (29, 11, 18, None),
         # Stücke 2 bis 4 (hinten, rechtes Ende): bringt die Zweige
         (30, 18, 16, "zweig"), (34, 18, 6, None), (38, 18, 6, None), (43, 18, 16, None),
         (44, 27, 16, "zweig"), (48, 27, 6, None), (52, 27, 6, None), (57, 27, 16, None),
         (58, 36, 16, "zweig"), (62, 36, 6, None), (66, 36, 6, None), (70, 36, 16, None),
         # Stücke 5 und 6 (vorn): holt die Drahtrolle herauf und wickelt
         (72, 29, 16, "draht"), (76, 29, 10, "wickel"), (83, 25, 10, "draht"), (90, 20, 10, "wickel"),
         (97, 16, 10, "draht"), (100, 16, 18, None),
         # Kerzen 1 und 3
         (102, 17, 20, "kerze"), (107, 17, 8, "kerze"), (108, 17, 8, "kerze"), (109, 17, 9, "kerze"),
         (110, 17, 9, None), (115, 17, 18, None),
         (120, 25, 20, "kerze"), (125, 25, 6, "kerze"), (126, 25, 6, "kerze"), (127, 25, 7, "kerze"),
         (128, 25, 7, None), (133, 25, 18, None),
         # Schleife links
         (143, 17, 16, "schleife"), (148, 17, 11, "schleife"), (150, 17, 11, None), (154, 17, 18, None),
         # Streichholz
         (160, 5, 21, "holz"), (165, 5, 10, "blitz"), (167, 5, 10, "feuer"), (169, 5, 10, "feuer"),
         (177, 10, 9, "feuer"), (182, 10, 9, "feuer"), (AUS, 5, 10, "aus"), (192, 5, 10, "aus"),
         (197, 5, 21, None),
         # fasst den Kranz
         (235, 11, 18, None), (239, 11, 9, None), (241, 13, 9, None)]
RECHTS = [(3, 44, 17, None), (10, 44, 10, None), (12, 44, 10, None), (15, 49, 18, None),
          # Stück 1: bringt den Zweig
          (16, 23, 16, "zweig"), (20, 23, 10, None), (24, 23, 10, None), (28, 23, 16, None),
          # Stücke 2 bis 4: holt die Drahtrolle herauf und wickelt
          (30, 30, 16, "draht"), (34, 30, 6, "wickel"), (41, 34, 6, "draht"), (48, 39, 6, "wickel"),
          (55, 43, 6, "draht"), (62, 48, 9, "wickel"), (68, 48, 9, "draht"), (71, 48, 17, None),
          # Stücke 5 und 6: bringt die Zweige
          (72, 41, 16, "zweig"), (76, 41, 10, None), (80, 41, 10, None), (85, 41, 16, None),
          (86, 32, 16, "zweig"), (90, 32, 10, None), (94, 32, 10, None), (99, 32, 16, None),
          # Kerzen 2 und 4
          (111, 42, 20, "kerze"), (116, 42, 8, "kerze"), (117, 42, 8, "kerze"), (118, 42, 9, "kerze"),
          (119, 42, 9, None), (124, 42, 18, None),
          (129, 34, 20, "kerze"), (134, 34, 6, "kerze"), (135, 34, 6, "kerze"), (136, 34, 7, "kerze"),
          (137, 34, 7, None), (142, 34, 18, None),
          # Schleife rechts
          (151, 42, 16, "schleife"), (156, 42, 11, "schleife"), (158, 42, 11, None), (162, 42, 18, None),
          # fasst den Kranz
          (235, 48, 18, None), (239, 48, 9, None), (241, 46, 9, None)]
WIPPEN = [-2, -1, 1, 2, 1, -1]                 # die wickelnde Hand geht über den Kranz und wieder zurück


def runden(wert):
    return int(math.floor(wert + 0.5))


def spur(punkte):
    """Stützpunkte → {Bild: (x, y, ding)}; zwischen zwei Stützpunkten geradlinig. Nach dem letzten
    Stützpunkt bleibt die Hand, wo sie ist (sie hält den Kranz)."""
    weg = {}
    for (f0, x0, y0, ding), (f1, x1, y1, _) in zip(punkte, punkte[1:]):
        for f in range(f0, f1):
            a = (f - f0) / (f1 - f0)
            weg[f] = (runden(x0 + (x1 - x0) * a), runden(y0 + (y1 - y0) * a), ding)
    f0, x, y, ding = punkte[-1]
    for f in range(f0, 255):
        weg[f] = (x, y, ding)
    return weg


def stelle(x, y):
    """Wo ein Pixel des Kranzes auf dem Weg des Bindens liegt (0 … 1): vorn links beginnt es, läuft
    um das linke Ende, hinten entlang nach rechts, um das rechte Ende und vorn zurück."""
    if x <= 22:                                                      # linkes Ende: von vorn nach hinten
        stueck, a = 0, math.atan2(22.5 - x, (y - 10.5) * 2.2) / math.pi
    elif x >= 41:                                                    # rechtes Ende: von hinten nach vorn
        stueck, a = 3, math.atan2(x - 40.5, (10.5 - y) * 2.2) / math.pi
    elif y <= 9:                                                     # hinten: nach rechts
        stueck, a = (1, (x - 22.5) / 9) if x <= 31 else (2, (x - 31.5) / 9)
    else:                                                            # vorn: nach links
        stueck, a = (4, (40.5 - x) / 9) if x >= 32 else (5, (31.5 - x) / 9)
    return (stueck + min(0.999, max(0.0, a))) / 6


GRUEN_PIXEL = [(KX + dx, KY + dy, c, stelle(KX + dx, KY + dy))
               for dy, zeile in enumerate(KRANZ) for dx, c in enumerate(zeile) if c != "."]


def gebunden(f):
    """Wie weit der Reif im Bild f schon eingebunden ist (0 … 1): Der Zweig liegt an, sobald die
    Hand ihn gebracht hat (das halbe Stück, so breit wie der Zweig), der Rest wächst beim Wickeln."""
    k, t = divmod(f - BINDEN_AB, BINDEN_JE)
    if f < BINDEN_AB:
        return 0.0
    if k >= 6:
        return 1.0
    if t < 4:
        return k / 6
    return (k + min(1.0, 0.5 + 0.5 * (t - 4) / 6)) / 6


def hand(bild, x, y, daumen):
    """Hand von unten: fünf Spalten breit, Fingerspitzen in Zeile y, Daumen innen (daumen = +1
    rechts an der Hand, -1 links), Bündchen, Ärmel bis zum unteren Rand."""
    bild.rechteck(x + 1, y, 3, 1, HAUT)
    bild.rechteck(x, y + 1, 5, 3, HAUT)
    bild.setze(x + 2 + 3 * daumen, y + 2, HAUT)
    bild.rechteck(x, y + 4, 5, 1, BUND)
    bild.rechteck(x, y + 5, 5, 16, AERMEL)


def kerze(bild, x, y, farben, docht=True):
    """Kerze, drei breit und fünf hoch: oben ein heller Rand, rechts die Schattenseite."""
    bild.rechteck(x, y, 3, 5, farben["kerze"])
    bild.rechteck(x + 2, y, 1, 5, farben["schatten"])
    bild.rechteck(x, y, 3, 1, farben["oben"])
    if docht:
        bild.setze(x + 1, y - 1, DOCHT)


def flamme(bild, y, alter, z):
    """Tropfenförmige Flamme über dem Docht der ersten Kerze (Zeile y); alter = Bilder seit dem
    Zünden."""
    stufe = alter // 5                                               # 0 Funke, 1 klein, 2 mittel, ab 3 voll
    gelb, orange = (255, 220, 60), (255, 130, 0)
    bild.setze(FX, y, gelb)
    if stufe == 0:
        return
    bild.setze(FX, y - 1, orange if stufe == 1 else (255, 250, 200))
    if stufe == 1:
        return
    bild.setze(FX - 1, y - 1, orange)
    bild.setze(FX + 1, y - 1, orange)
    bild.setze(FX, y - 2, gelb)
    if stufe == 2:
        return
    form = z.choice((0, 0, 0, 1, 2, 3))                              # 0 ruhig, 1 hoch, 2/3 geneigt
    bild.setze(FX + {2: -1, 3: 1}.get(form, 0), y - 3, orange)
    if form == 1:
        bild.setze(FX, y - 3, gelb)
        bild.setze(FX, y - 4, (230, 60, 0))


HOF = [(dx, dy) for dx in range(-3, 4) for dy in range(-5, 2)
       if (dx / 3.2) ** 2 + ((dy + 1.5) / 3.6) ** 2 <= 1]


def streichholz(bild, x, y, ding, f):
    """Streichholz in der Hand (x, y): Stiel schräg nach rechts oben, Kopf vier Zeilen über den
    Fingerspitzen; blitz = wird angerissen, feuer = brennt, aus = ausgeblasen."""
    kx, ky = x + 8, y - 4
    for k in range(1, 5):
        bild.setze(kx - k, ky + k, HOLZ)
    if ding == "holz":
        bild.setze(kx, ky, KOPF)
    elif ding == "blitz":
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(kx + dx, ky + dy, (255, 255, 200) if dx == dy == 0 else (255, 180, 60))
    elif ding == "feuer":
        bild.setze(kx, ky, (255, 240, 170))
        bild.setze(kx, ky - 1, (255, 200, 40))
        bild.setze(kx + (f // 2) % 2 - (f // 3) % 2, ky - 2, (255, 120, 0))
    else:
        bild.setze(kx, ky, (60, 30, 20))


def rauch(bild, t):
    """Zwei Rauchwölkchen steigen von dort auf, wo das Streichholz ausgeblasen wurde (t = Bilder
    seitdem); sie schlängeln sich und verblassen."""
    for k in range(2):
        a = t - k * 3
        if 0 <= a < 8:
            bild.setze(RAUCH_X + (a // 2) % 2, RAUCH_Y - 1 - a // 2, RAUCH if a < 5 else dimmen(RAUCH, 0.5))


def fenster(bild, f):
    """Fenster mit einer Sprosse; draußen liegt Schnee auf dem Sims, zwei Flocken fallen."""
    bild.rechteck(FENSTER_X, 0, FENSTER_B, 6, NACHT)
    bild.rechteck(FENSTER_X, 4, FENSTER_B, 1, SIMS)
    for x, start, laeufe in FLOCKEN:
        y = (start + f * laeufe * 6 / 255) % 6
        if 1 <= y < 4:
            bild.setze(x, int(y), FLOCKE)
    bild.rechteck(FENSTER_X, 0, FENSTER_B, 1, RAHMEN)
    bild.rechteck(FENSTER_X, 5, FENSTER_B, 1, RAHMEN)
    for x in (FENSTER_X, FENSTER_X + FENSTER_B // 2, FENSTER_X + FENSTER_B - 1):
        bild.rechteck(x, 0, 1, 6, RAHMEN)


def bilder():
    links, rechts = spur(LINKS), spur(RECHTS)
    liste = []
    for f in range(255):
        bild = Bild(SCHWARZ)
        ab = FORT[min(f - FORT_AB - 1, len(FORT) - 1)] if f > FORT_AB else 0   # der Kranz wird fortgetragen
        brennt = f - ZUEND if f >= ZUEND and ab < 12 else None       # (unter dem Rand ist die Flamme fort)
        voll = brennt is not None and brennt >= 10                   # die Flamme ist groß: Kerzenschein
        bild.rechteck(0, TISCH_Y, B, 16 - TISCH_Y, TISCH_HELL if voll else TISCH)
        fenster(bild, f)
        hell = DUNKEL if brennt is None else min(1.0, 0.8 + 0.1 * (brennt // 5))
        farben = {"kerze": dimmen(KERZENROT, hell), "schatten": dimmen(KERZENROT, 0.6 * hell),
                  "oben": dimmen(KERZE_OBEN, hell),
                  "r": dimmen(BAND, hell), "k": dimmen(KNOTEN, hell)}
        gruen = {c: dimmen(farbe, hell) for c, farbe in NADEL.items()}

        # Strohreif und Tannengrün
        weit = gebunden(f)
        if REIF_AB <= f and weit < 1:
            bild.figur(REIF_X, REIF_Y + max(0, 10 - f), REIF, STROH)  # kommt mit den Händen herauf
        for x, y, c, s in GRUEN_PIXEL:
            if s < weit:
                bild.setze(x, y + ab, gruen[c])
        # Kerzen und Schleifen, die schon stecken
        for (x, y), beginn in zip(KERZEN, KERZE_AB):
            if f >= beginn + 7:
                an = brennt is not None and x == KERZEN[0][0]
                kerze(bild, x, y + ab, farben, docht=not an)
                if an and voll:                                      # vom Feuer erhellt
                    bild.rechteck(x, y + ab, 3, 1, WARM)
        for x, sitzt in SCHLEIFEN:
            if f >= sitzt:
                bild.figur(x, 12 + ab, SCHLEIFE, farben)
        if brennt is not None:
            if voll:
                for dx, dy in HOF:
                    if bild.hole(FX + dx, FY + dy + ab) == SCHWARZ:
                        bild.setze(FX + dx, FY + dy + ab, SCHEIN)
            flamme(bild, FY + ab, brennt, random.Random((f // 3) * 31))   # flackert alle drei Bilder

        rauch(bild, f - AUS)

        # Hände
        for weg, daumen in ((links, 1), (rechts, -1)):
            if f not in weg:
                continue
            x, y, ding = weg[f]
            y += ab
            if ding == "wickel":
                y += WIPPEN[f % 6]
            innen = x + 2 + 3 * daumen                               # Spalte des Daumens
            if ding == "kerze":
                kerze(bild, x + 1, y - 3, farben)
            elif ding in ("holz", "blitz", "feuer", "aus"):
                streichholz(bild, x, y, ding, f)
            elif ding == "zweig":
                bild.figur(min(innen, innen + 4 * daumen), y + 2, ZWEIG, gruen)
            elif ding == "schleife":
                bild.figur(min(innen + daumen, innen + 5 * daumen), y + 1, SCHLEIFE, farben)
            hand(bild, x, y, daumen)
            if ding in ("draht", "wickel"):
                bild.rechteck(innen + daumen, y + 1, 1, 2, DRAHT)
        liste.append(bild)
    return liste
