"""Skispringen: Schanze im Schwarzwald bei Nacht, links der hölzerne Anlaufturm, dahinter dunkler
Fichtenwald, Mondsichel. Oben sitzt ein Springer auf dem Balken, fährt in der Hocke an, springt am
Schanzentisch ab und fliegt weit über den Aufsprunghang (das Publikum reißt die Arme hoch), landet
im Telemark (Arme breit, Schnee stiebt), bremst im Auslauf und jubelt mit den hüpfenden Zuschauern,
dann gleitet er winkend hinaus. Danach springt der zweite, höher und noch ein Stück weiter. Am Ende
sitzt der nächste Springer schon wieder oben bereit, darum geht die Runde ohne Sprung in sich über –
255 Bilder.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum fallen Anlauf und Hang in wenigen Stufen, der Turm ist
eine einfarbige Fläche unter der Spur, der Wald ein durchgehender dunkler Saum mit drei gleichen
Fichten (eine genau über einer Hangstufe, zwei als Kopien im Auslauf), die drei Zuschauer haben
gleiche Spalten, die Sterne stehen in Spalten, die ohnehin wechseln; kein Schneefall.
"""
from basis import B, GELB, HAUT, NACHTBLAU, PINK, ROT, TUERKIS, WEISS, Bild, dimmen

NAME = "skispringen"
TITEL = "Skispringen im Schwarzwald"

KANTE = (215, 225, 250)                        # Anlaufspur und Oberkante des Hangs
HANG = (78, 90, 140)                           # darunter gedämpft (große Fläche)
TURM = (66, 38, 9)                             # Anlaufturm aus Holz unter der Spur
MOND = (240, 230, 170)
WALD = (0, 52, 26)
HOSE = (0, 40, 130)                            # blau, damit die Beine vor dem dunklen Wald zu sehen sind
STERN = (255, 240, 200)
STERNE = [(22, 1, 0, 51), (36, 3, 40, 85), (45, 0, 30, 85)]      # x, y, Phase, Periode (teilt 255)

RUNDE = 255
TISCH = 16                                     # letzte Spalte des Schanzentischs
X_AB = TISCH - 5                               # linke Spalte der Figur beim Absprung
WALD_OBEN = 10                                 # Waldsaum hinter Aufsprunghang und Auslauf
FICHTEN = (24, 42, 49)                         # die erste füllt genau eine Stufe des Hangs, die beiden im Auslauf sind Kopien
FICHTE_HOCH = 3
X_HALT = 45                                    # hier bleibt der Springer im Auslauf stehen
ZUSCHAUER = [(53, ROT, (0, 190, 70)), (57, GELB, (200, 40, 255)), (61, TUERKIS, (255, 120, 0))]

# Abschnitte im Umlauf eines Springers
LOS, AB, LANDET, STEHT, RAUS, WEG, KOMMT, SITZT = 8, 34, 64, 96, 108, 128, 232, 242
JUBEL_VON, JUBEL_BIS = 62, 116

# Springer: Helm, Anzug, Ski, Start im Umlauf, Landung (linke Spalte der Figur), Höhe des Flugbogens
SPRINGER = [(GELB, ROT, (255, 150, 0), 0, 26, 13), (PINK, (0, 140, 255), GELB, 128, 31, 16)]

# Figuren (Blick nach rechts): m Helm, h Gesicht, j Anzug, s Ski
SITZEN = [".mh.", ".jj.", ".jjj", "ssss"]
HOCKE = ["..jmh.", ".jjj..", "ssssss"]
ABSPRUNG = ["...mh.", "..jj..", ".jj...", "ssssss"]
FLUG = ["....jmh.", "..jjj...", ".jj....s", "sssssss."]
ANFLUG = ["....mh..", "...jj...", "..jj....", "ssssssss"]              # richtet sich vor der Landung auf
TELEMARK = ["...mm..", "...mh..", "jjjjjjj", "..jjj..", ".jj.jj.", "sssssss"]
GLEITEN = ["..mm..", "..mh..", ".jjjj.", ".jjjj.", ".j..j.", "ssssss"]
JUBEL = [["j.mm.j", "j.mh.j", ".jjjj.", ".jjjj.", ".j..j.", "ssssss"],
         ["..mm..", "j.mh.j", ".jjjj.", ".jjjj.", ".j..j.", "ssssss"]]
# Zuschauer: m Mütze, h Gesicht, j Jacke, b Hose; alle drei Spalten gleich
RUHIG = [".mmm.", ".hhh.", ".jjj.", ".jjj.", ".bbb."]
STAUNT = ["jmmmj", ".hhh.", ".jjj.", ".jjj.", ".bbb."]             # Arme hoch, solange der Springer fliegt
HUEPFT = ["jmmmj", ".hhh.", ".jjj.", ".jjj.", ".b.b."]             # eine Zeile höher gezeichnet
# Schneewolke am Aufsprung, je zwei Bilder eine Stufe: (dx, dy) und Helligkeit
STAUB = [([(0, 0), (-1, 0)], 1.0), ([(0, -1), (-1, 0), (-2, -1)], 1.0),
         ([(-1, -2), (-2, -1), (-3, -2)], 0.75), ([(-2, -3), (-4, -2)], 0.5)]


def bahn(x):
    """Zeile der Spur: Balken oben, Anlauf, Schanzentisch, Aufsprunghang, Auslauf."""
    if x < 3:
        return 4
    if x < 9:
        return 5 + (x - 3) // 2
    if x < 12:
        return 8
    if x <= TISCH:
        return 9
    if x < 38:
        return min(14, 11 + (x - TISCH - 1) // 5)
    return 15


def auf_bahn(bild, x0, zeilen, farben):
    """Zeichnet die Figur so, dass jede Spalte auf der Spur aufsitzt (folgt dem Gefälle)."""
    for dx in range(len(zeilen[0])):
        x = x0 + dx
        unten = bahn(x)
        for dy, zeile in enumerate(zeilen):
            if zeile[dx] != ".":
                bild.setze(x, unten - len(zeilen) + dy, farben[zeile[dx]])


def stehend(bild, x0, zeilen, farben):
    """Figur aufrecht (starr) über ihrer Mitte, nur die Ski (unterste Zeile) folgen der Spur."""
    unten = bahn(x0 + len(zeilen[0]) // 2)
    bild.figur(x0, unten - len(zeilen), zeilen[:-1], farben)
    auf_bahn(bild, x0, zeilen[-1:], farben)


def kulisse(bild, f):
    """Himmel, Wald, Hang und Anlaufturm (alles, was sich außer den Sternen nicht bewegt)."""
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(59, 0, 2, 4, MOND)                                 # Mondsichel
    bild.rechteck(58, 1, 1, 2, MOND)
    bild.rechteck(60, 1, 1, 2, NACHTBLAU)
    bild.rechteck(TISCH + 1, WALD_OBEN, B - TISCH - 1, 16 - WALD_OBEN, WALD)   # Waldsaum
    for x in FICHTEN:
        for k in range(FICHTE_HOCH):
            bild.rechteck(x - k, WALD_OBEN - FICHTE_HOCH + k, 2 * k + 1, 1, WALD)
    for x in range(B):                                               # Hang: unter dem Turm eben
        oben = max(9, bahn(x))
        bild.setze(x, oben, KANTE)
        for y in range(oben + 1, 16):
            bild.setze(x, y, HANG)
    for x in range(12):                                              # Anlaufturm: Spur auf dem Holzgerüst
        y = bahn(x)
        bild.setze(x, y, KANTE)
        bild.rechteck(x, y + 1, 1, 8 - y, TURM)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        kulisse(bild, f)
        jubel = staunen = False
        vorn = []
        for helm, anzug, ski, start, landung, bogen in SPRINGER:
            t = (f - start) % RUNDE
            farben = {"m": helm, "h": HAUT, "j": anzug, "s": ski}
            jubel = jubel or JUBEL_VON <= t < JUBEL_BIS
            staunen = staunen or AB + 8 <= t < JUBEL_VON
            if t < LOS or t >= SITZT:                                # sitzt oben auf dem Balken
                vorn.append(("frei", 0, 3, SITZEN, farben))
            elif t < AB:                                             # Anlauf in der Hocke, immer schneller
                x = int(X_AB * ((t - LOS) / (AB - LOS)) ** 1.7 + 0.5)
                vorn.append(("bahn", x, None, HOCKE, farben))
            elif t < LANDET:                                         # Flug
                s = (t - AB) / (LANDET - AB)
                x = int(X_AB + (landung - X_AB) * s + 0.5)
                y_ziel = bahn(landung + 3) - 1
                y = int(8 + (y_ziel - 8) * s - bogen * s * (1 - s) + 0.5)
                figur = ABSPRUNG if t < AB + 3 else ANFLUG if t >= LANDET - 3 else FLUG
                vorn.append(("frei", x, y, figur, farben))
            elif t < RAUS:                                           # Landung, Auslauf, Jubel
                u = min(1.0, (t - LANDET) / (STEHT - LANDET))
                x = int(landung + (X_HALT - landung) * (1 - (1 - u) ** 1.5) + 0.5)
                if t < LANDET + 12:
                    figur = TELEMARK
                elif t < LANDET + 20:
                    figur = GLEITEN
                else:
                    figur = JUBEL[(t // 4) % 2]
                vorn.append(("starr", x, None, figur, farben))
                if t < LANDET + 8:                                   # Schnee stiebt, wo er aufgesetzt hat
                    punkte, hell = STAUB[(t - LANDET) // 2]
                    for dx, dy in punkte:
                        sx = landung + 1 + dx
                        bild.setze(sx, bahn(sx) - 1 + dy, dimmen(WEISS, hell))
                if STEHT - 8 <= t < STEHT:                           # bremst: Schnee spritzt vor den Skispitzen
                    bild.setze(x + 6, 14, WEISS)
                    bild.setze(x + 7, 14 - t % 2, dimmen(WEISS, 0.75))
            elif t < WEG:                                            # gleitet am Publikum vorbei hinaus
                x = X_HALT + t - RAUS
                vorn.append(("starr", x, None, JUBEL[1] if (t // 4) % 2 else GLEITEN, farben))   # winkt noch
            elif KOMMT <= t:                                         # der nächste rutscht auf den Balken
                x = -5 + (t - KOMMT) // 2
                vorn.append(("frei", x, 3, SITZEN, farben))
        for k, (x, muetze, jacke) in enumerate(ZUSCHAUER):           # Publikum im Auslauf
            farben = {"m": muetze, "h": HAUT, "j": jacke, "b": HOSE}
            if jubel and (f // 4 + k) % 2:
                bild.figur(x - 1, 9, HUEPFT, farben)
            else:
                bild.figur(x - 1, 10, STAUNT if staunen else RUHIG, farben)
        for art, x, y, zeilen, farben in vorn:                       # Springer vor dem Publikum
            if art == "bahn":
                auf_bahn(bild, x, zeilen, farben)
            elif art == "starr":
                stehend(bild, x, zeilen, farben)
            else:                                                    # frei: y ist die Zeile der Ski
                bild.figur(x, y - len(zeilen) + 1, zeilen, farben)
        liste.append(bild)
    return liste
