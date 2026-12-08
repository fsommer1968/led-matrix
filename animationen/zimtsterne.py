"""Zimtsterne: Blick von oben auf den Backtisch. Links liegt die dunkle Teigbahn, in der Mitte wird
glasiert, rechts wartet das Blech. Der blanke Ausstecher senkt sich auf den Teig, drückt, trägt
einen großen sechszackigen Stern heraus (im Teig bleibt das Sternloch) und legt ihn ab. Von oben
läuft weißer Guss über den Stern, bis er ganz weiß ist; der Heber schiebt ihn aufs Blech, von
hinten nach vorn, Stern für Stern. Liegen drei, funkeln sie kurz, das Blech fährt nach rechts in
den Ofen (die Glut leuchtet am Rand), ein leeres kommt von unten – 255 Bilder, die Runde schließt
ohne Sprung.

Sparsam gezeichnet: schwarzer Tisch, die Teigbahn nur 13 Spalten breit und sehr dunkel (Braun
leuchtet auf den LEDs orange), das Blech fast schwarz mit grauem Rand. Die Sterne sind 9×10 Pixel
und spiegelgleich, alle liegen auf derselben Höhe; es bewegt sich immer nur ein Ding.
"""
from basis import BRAUN, DUNKELROT, HELLBRAUN, SCHWARZ, WEISS, Bild

NAME = "zimtsterne"
TITEL = "Zimtsterne ausstechen"
MODELL = "Fable xhigh"

TEIG = BRAUN                                   # Teigbahn: große Fläche, sehr dunkel
TEIGRAND = HELLBRAUN                           # bemehlte Kante rechts
ROH = (72, 30, 4)                              # ausgestochener Stern: Zimtbraun, klein genug für etwas Glut
GUSS = WEISS
BLANK = (150, 156, 185)                        # Ausstecher
BLITZ = (235, 240, 255)                        # Ausstecher beim Drücken
BLECH = (18, 18, 28)                           # Blechboden, gerade noch sichtbar
BLECHRAND = (62, 66, 92)
HEBER = (120, 126, 155)
GRIFF = DUNKELROT
GLUT = [(120, 20, 0), (255, 90, 0)]            # Ofen am rechten Rand
GLANZ = (255, 215, 90)                         # Funkeln über den fertigen Sternen

# sechszackiger Stern, 9 breit und 10 hoch
STERN = ["....#....", "...###...", "#########", ".#######.", "..#####..",
         "..#####..", ".#######.", "#########", "...###...", "....#...."]
PUNKTE = [(dx, dy) for dy, zeile in enumerate(STERN) for dx, c in enumerate(zeile) if c == "#"]
RAND = sorted({(dx + ax, dy + ay) for dx, dy in PUNKTE
               for ax, ay in ((1, 0), (-1, 0), (0, 1), (0, -1))} - set(PUNKTE))   # Ausstecher: Umriss

Y = 3                                          # alle Sterne liegen in den Zeilen 3 bis 12
X_TEIG, X_GUSS = 2, 17                         # Stern im Teig, Stern beim Glasieren
PLAETZE = [53, 43, 33]                         # Plätze auf dem Blech, der hinterste zuerst
TEIG_KANTE = [12, 12, 13, 13, 12, 11, 11, 12, 12, 13, 12, 12, 11, 12, 13, 12]   # rechte Kante je Zeile
BLECH_X0, BLECH_X1, BLECH_Y0, BLECH_Y1 = 31, 63, 1, 14

# Ablauf je Stern (Bilder seit Beginn des Durchgangs)
DA, SCHNITT, LOS, ABGELEGT, WEG = 6, 8, 13, 25, 31      # Ausstecher: da, schneidet, trägt, legt ab, fort
GIESSEN = 32                                   # Guss beginnt
HEBER_KOMMT, FAHRT = 51, 55                    # Heber schiebt sich unter den Stern, fährt zum Blech
ROLLT = 50                                     # Teigbahn rückt nach, das Loch wandert hinaus
FAHRZEIT = [(x - X_GUSS) // 2 + 2 for x in PLAETZE]
LAENGE = [FAHRT + z + 4 for z in FAHRZEIT]     # 79, 74, 69 Bilder
BEGINN = [0, LAENGE[0], LAENGE[0] + LAENGE[1]]
VOLL = sum(LAENGE)                             # 222: drei Sterne liegen
RAUS, REIN, FERTIG = VOLL + 8, VOLL + 20, VOLL + 31     # Blech fährt in den Ofen, neues kommt


def sanft(a):
    """Weiches Anfahren und Abbremsen zwischen 0 und 1."""
    a = max(0.0, min(1.0, a))
    return a * a * (3 - 2 * a)


def stern(bild, x0, y0, farbe):
    for dx, dy in PUNKTE:
        bild.setze(x0 + dx, y0 + dy, farbe)


def ausstecher(bild, x0, y0, farbe):
    for dx, dy in RAND:
        bild.setze(x0 + dx, y0 + dy, farbe)


def teigbahn(bild, schub, loch):
    """Teig am linken Rand; schub (0–16) schiebt Kante und Loch nach unten aus dem Bild."""
    for y in range(16):
        kante = TEIG_KANTE[(y - schub) % 16]
        bild.rechteck(0, y, kante, 1, TEIG)
        bild.setze(kante, y, TEIGRAND)
    if loch:                                                         # Sternloch mit hellerer Schnittkante
        ausstecher(bild, X_TEIG, Y + schub, TEIGRAND)
        stern(bild, X_TEIG, Y + schub, SCHWARZ)


def blech(bild, dx, dy, belegt):
    """Blech mit abgerundeten Ecken; dx/dy verschieben es samt den Sternen auf den Plätzen."""
    x0, x1, y0, y1 = BLECH_X0 + dx, BLECH_X1 + dx, BLECH_Y0 + dy, BLECH_Y1 + dy
    bild.rechteck(x0 + 1, y0 + 1, x1 - x0 - 1, y1 - y0 - 1, BLECH)
    bild.rechteck(x0 + 1, y0, x1 - x0 - 1, 1, BLECHRAND)
    bild.rechteck(x0 + 1, y1, x1 - x0 - 1, 1, BLECHRAND)
    bild.rechteck(x0, y0 + 1, 1, y1 - y0 - 1, BLECHRAND)
    bild.rechteck(x1, y0 + 1, 1, y1 - y0 - 1, BLECHRAND)
    for x in belegt:
        stern(bild, x + dx, Y + dy, GUSS)


def heber(bild, x0, dy):
    """Heber von unten: Blatt unter der unteren Sternhälfte, roter Griff zum Bäcker hin."""
    bild.rechteck(x0, 9 + dy, 9, 4, HEBER)
    bild.rechteck(x0 + 1, 13 + dy, 7, 1, HEBER)
    bild.rechteck(x0 + 3, 14 + dy, 3, 2, GRIFF)


def guss_stern(bild, x0, stand):
    """Roher Stern, über den der Guss von der oberen Spitze her läuft (in der Mitte voraus)."""
    for dx, dy in PUNKTE:
        bild.setze(x0 + dx, Y + dy, GUSS if dy + 0.5 * abs(dx - 4) < stand else ROH)


def funkeln(bild, a, x0):
    """Kleines Kreuz in der Kerbe rechts oben am Stern: Punkt, Kreuz, Kreuz, Punkt."""
    if 0 <= a < 4:
        bild.setze(x0 + 7, Y, GLANZ)
        if a in (1, 2):
            for ax, ay in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(x0 + 7 + ax, Y + ay, GLANZ)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(SCHWARZ)
        if f >= VOLL:                                                # Blechwechsel
            teigbahn(bild, 0, False)
            if f < REIN:
                weg = round(34 * sanft((f - RAUS) / (REIN - RAUS - 1)))
                blech(bild, weg, 0, PLAETZE)
                for i, x in enumerate(PLAETZE):                      # die drei Sterne funkeln der Reihe nach
                    funkeln(bild, f - VOLL - 2 * i, x)
                if f >= RAUS - 2:                                    # Ofenglut am rechten Rand
                    bild.rechteck(63, 0, 1, 16, GLUT[RAUS - 1 <= f < REIN - 2])
            else:
                blech(bild, 0, round(16 * (1 - sanft((f - REIN + 1) / (FERTIG - REIN)))), [])
            liste.append(bild)
            continue

        k = max(i for i in range(3) if f >= BEGINN[i])               # der wievielte Stern
        t = f - BEGINN[k]
        platz = PLAETZE[k]
        schub = max(0, min(16, t - ROLLT))
        teigbahn(bild, schub, SCHNITT <= t and schub < 16)
        blech(bild, 0, 0, PLAETZE[:k])

        if t < LOS:                                                  # Ausstecher senkt sich und drückt
            sx, sy = X_TEIG, Y - round(15 * (1 - sanft(t / DA)))
            if t >= SCHNITT:
                stern(bild, sx, Y, ROH)
            ausstecher(bild, sx, sy, BLITZ if SCHNITT <= t < SCHNITT + 3 else BLANK)
        elif t < ABGELEGT:                                           # trägt den Stern zur Mitte
            sx = X_TEIG + round((X_GUSS - X_TEIG) * sanft((t - LOS) / (ABGELEGT - LOS)))
            stern(bild, sx, Y, ROH)
            ausstecher(bild, sx, Y, BLANK)
        elif t < GIESSEN:                                            # hebt ab, der Stern bleibt liegen
            stern(bild, X_GUSS, Y, ROH)
            ausstecher(bild, X_GUSS, Y - round(15 * sanft((t - ABGELEGT) / (WEG - ABGELEGT))), BLANK)
        elif t < HEBER_KOMMT:                                        # Guss läuft über den Stern
            u = t - GIESSEN
            guss_stern(bild, X_GUSS, (u - 2) * 0.6)
            for y in range(3):                                       # dicker Strahl fällt, wird dünn, reißt ab
                if y <= u < 13:
                    bild.rechteck(X_GUSS + 3, y, 3, 1, GUSS)
                elif 13 <= u < 14 + y:
                    bild.setze(X_GUSS + 4, y, GUSS)
        else:                                                        # Heber bringt ihn aufs Blech
            a = sanft((t - FAHRT) / FAHRZEIT[k])
            sx = X_GUSS + round((platz - X_GUSS) * a)
            ende = FAHRT + FAHRZEIT[k]
            if t < FAHRT:
                dy = (FAHRT - 1 - t) * 2
            else:
                dy = max(0, t - ende) * 2
            if dy < 8:
                heber(bild, sx, dy)
            stern(bild, sx, Y, GUSS)
        liste.append(bild)
    return liste
