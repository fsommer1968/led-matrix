"""Hornschlittenrennen: vier Männer mit bunten Bommelmützen sausen auf dem großen Holzschlitten mit
den hochgebogenen Hörnern talwärts – das Bild fährt mit, Tannen und Fähnchen ziehen den Hang hinauf
vorbei. In der Kurve (Fähnchen) rammt der Schlitten einen Schneehaufen, bockt und wirft die vier
von vorn nach hinten ab: Einer nach dem anderen fliegt im Bogen kopfüber in den Schnee und strampelt
mit den Beinen. Sie tauchen wieder auf, jubeln, stapfen zum leeren Schlitten zurück, sitzen auf und
fahren weiter. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet: Der Schlitten steht im Bild still (nur der Hang dahinter wandert), der Hang
ist eine Treppe aus fünf Stufen (jede Stufe kostet Bytes), der Himmel schwarz mit drei Sternen.
Die Fahrer tragen alle die gleiche blaue Jacke und sitzen mit einer Spalte Abstand, so bleiben
vier einzelne Köpfe mit vier Mützenfarben zu lesen; Kufen und Hörner sind ein durchgehender Bogen
aus Holz, die Streben stehen in den Lücken zwischen den Fahrern (gleiche Spalten).
"""
from basis import B, GELB, HAUT, HELLGRUEN, NACHTBLAU, PINK, ROT, WEISS, Bild, dimmen

NAME = "hornschlitten"
TITEL = "Hornschlittenrennen"
MODELL = "Fable xhigh"

KANTE = (215, 225, 250)                        # Oberkante des Hangs
HANG = (78, 90, 140)                           # darunter gedämpft (große Fläche)
HOLZ = (82, 42, 8)                             # Kufen und Hörner (auf den LEDs Holzbraun)
DECK = (49, 19, 0)                             # Sitzbrett und Streben, dunkler
JACKE = (0, 70, 230)
HOSE = (130, 130, 150)
AUGE = (50, 25, 10)
TANNE = (0, 95, 35)
STANGE = (140, 140, 165)
STERN = (255, 240, 200)
STERNE = [(3, 3, 0, 51), (40, 1, 20, 85), (58, 4, 9, 51)]            # x, y, Phase, Periode (teilen 255)
WOLKE = [(190, 200, 235), (140, 150, 190), (70, 80, 120)]            # Schneewolke: drei klare Stufen
MUETZEN = [HELLGRUEN, PINK, GELB, ROT]         # von hinten nach vorn

X0 = 12                                        # linke Kante des Schlittens im Bild
T_STURZ, T_JUBEL, T_GEHEN, T_START = 92, 146, 160, 194
LANDUNG = [36, 42, 48, 55]                     # hier steckt jeder nach dem Flug im Schnee
ABWURF = [11, 8, 5, 2]                         # Bilder nach dem Aufprall: von vorn nach hinten, einzeln
FLUG = [12, 13, 14, 16]                        # Flugdauer in Bildern (vorn fliegt am weitesten)
RAUS = [125, 129, 133, 137]                    # ab hier taucht er wieder auf
BUCKEL = [22, 56, 232]                         # eine Bodenwelle läuft von vorn nach hinten durch

# leerer Schlitten (Blick nach rechts): h Kufe und Horn, d Sitzbrett und Streben
LEER = [".....................",
        ".................hh..",
        "..................hh.",
        "...................hh",
        "...................hh",
        "...................hh",
        "dddddddddddddddddddhh",
        "d...d...d...d...d.hh.",
        "hhhhhhhhhhhhhhhhhhh.."]
SITZT = [".o.", "mmm", "mmm", "ffe", "jjj", "jjj", "..b", "..b"]         # Bein hängt vor dem Brett
AUFRECHT = ["mmm", "mmm", "ffe", "jjj", "jjj", "b.b", "b.b"]            # im Flug: erst aufrecht,
QUER = ["bbjjfmm", "..jjfmm", "bbjjemm"]                                # dann quer, Kopf voran,
KOPFUEBER = ["b.b", "b.b", "jjj", "jjj", "eff", "mmm", "mmm"]           # dann kopfüber in den Schnee
STEHT = ["..o..", ".mmm.", ".mmm.", ".fff.", ".jjj.", ".jjj.", ".jjj.", ".b.b.", ".b.b."]
JUBEL = ["j.o.j", "jmmmj", ".mmm.", ".fff.", ".jjj.", ".jjj.", ".jjj.", ".b.b.", ".b.b."]
GEHT = [[".o.", "mmm", "mmm", "eff", "jjj", "jjj", "jjj", "b.b", "b.b"],
        [".o.", "mmm", "mmm", "eff", "jjj", "jjj", "jjj", ".b.", ".b."]]
HAUFEN = [1, 2, 3, 4, 4, 5, 5, 5, 4, 4, 3, 2, 1]                        # Höhe je Spalte

# Dinge am Hang (Ort an der Strecke in Pixeln), ziehen von rechts nach links durchs Bild; beim
# Sturz steht nichts davon im Bild (jede stehende Tanne kostet in rund 100 Bildern Bytes)
TANNEN = [(40, 9), (100, 7), (150, 9), (180, 8), (265, 8)]            # Mitte, Höhe
FAHNEN = [10, 125]


def _strecke():
    """Zurückgelegter Weg je Bild: volle Fahrt 2 Pixel je Bild, Stillstand nach dem Sturz, sanftes
    Anfahren. Die Summe ist die Länge der Runde, nach 255 Bildern steht alles wieder am Anfang."""
    weg, s = [], 0.0
    for f in range(255):
        weg.append(int(s))
        if f < T_STURZ:
            s += 2
        elif f < T_START:
            pass
        elif f < T_START + 8:
            s += 0.5
        elif f < T_START + 16:
            s += 1
        else:
            s += 2
    return weg, int(s)


WEG, RUNDE = _strecke()
HAUFEN_ORT = WEG[T_STURZ] + X0 + 21            # steht beim Aufprall genau vor den Hörnern


def hang(x):
    """Oberkante des Hangs im Bild: fünf Stufen talwärts, alle sechzehn Spalten eine."""
    return 9 + (max(0, min(B - 1, x)) + 12) // 16


def im_bild(ort, f):
    """Bildspalte eines Ortes an der Strecke (die Strecke schließt sich nach RUNDE Pixeln)."""
    x = (ort - WEG[f]) % RUNDE
    return x - RUNDE if x > RUNDE - 30 else x


def zeichne(bild, x, y, zeilen, farben, im_schnee=False):
    """Figur aus Zeichen; im_schnee: was unter der Hangkante läge, steckt im Schnee (unsichtbar)."""
    for dy, zeile in enumerate(zeilen):
        for dx, z in enumerate(zeile):
            if z != "." and not (im_schnee and y + dy >= hang(x + dx)):
                bild.setze(x + dx, y + dy, farben[z])


def tanne(bild, x, hoehe):
    """Schlanke Tanne hinter der Bahn: alle drei Zeilen breiter (höchstens fünf Spalten), Schneehaube."""
    fuss = hang(x)
    for k in range(hoehe - 1):
        halb = min(2, (k + 1) // 3)
        bild.rechteck(x - halb, fuss - hoehe + 1 + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, fuss - hoehe, KANTE)


def schlitten(bild, sitzt, versatz):
    """Schlitten in fünf starren Stücken (vier Sitzplätze, Hörner); jedes sitzt auf seiner Stufe
    des Hangs, so neigt sich der Schlitten talwärts und kein Fahrer wird zerschnitten."""
    def oben(spalte):
        g = min(spalte // 4, 4)
        return hang(X0 + 4 * g) - 9 + versatz[g]

    for r, zeile in enumerate(LEER):
        for c, z in enumerate(zeile):
            if z != ".":
                bild.setze(X0 + c, oben(c) + r, HOLZ if z == "h" else DECK)
    for i in range(4):
        if sitzt[i]:
            zeichne(bild, X0 + 1 + 4 * i, oben(1 + 4 * i), SITZT, farben(i))
    if sitzt[3]:                                                     # der Vordermann lenkt an den Hörnern
        y = oben(16) + 4
        bild.setze(X0 + 16, y, JACKE)
        bild.setze(X0 + 17, y, JACKE)
        bild.setze(X0 + 18, y, HAUT)


def farben(i, schnee=False):
    return {"o": WEISS, "m": MUETZEN[i], "s": WEISS if schnee else MUETZEN[i], "f": HAUT, "e": AUGE,
            "j": JACKE, "b": HOSE}


def wolke(bild, t):
    """Schneewolke beim Aufprall: wächst, wird in drei Stufen dunkler und fällt zusammen."""
    radius = [2, 4, 5, 6, 6, 6, 6, 6, 5, 5, 5, 4, 3, 2][t]
    farbe = WOLKE[0 if t < 6 else 1 if t < 10 else 2]
    cx = X0 + 27
    cy = hang(cx) - 3
    for y in range(cy - 7, cy + 8):
        for x in range(cx - 7, cx + 8):
            if (x - cx) ** 2 + (y - cy) ** 2 <= radius * radius + radius * 0.8 and y < hang(x):
                bild.setze(x, y, farbe)


def fahrer(bild, i, f):
    """Ein Fahrer, solange er nicht auf dem Schlitten sitzt: Flug, im Schnee, auftauchen, jubeln, zurück."""
    sitz = X0 + 1 + 4 * i
    xl = LANDUNG[i]
    boden = hang(xl + 1)
    landet = T_STURZ + ABWURF[i] + FLUG[i]
    if f < landet:                                                   # im Bogen durch die Luft
        u = (f - T_STURZ - ABWURF[i]) / FLUG[i]
        ys = hang(X0 + 4 * i) - 8
        x = round(sitz + (xl - sitz) * u)
        y = round(ys + (boden - 5 - ys) * u - 16 * u * (1 - u))
        if u < 0.2:
            zeichne(bild, x, y, AUFRECHT, farben(i))
        elif u < 0.55:
            zeichne(bild, x - 2, y + 2, QUER, farben(i))
        else:
            zeichne(bild, x, y, KOPFUEBER, farben(i), im_schnee=True)
    elif f < RAUS[i]:                                                # steckt kopfüber, die Beine strampeln
        beine = ["b..", "b.b", "b.b"] if ((f + i) // 3) % 2 else ["..b", "b.b", "b.b"]
        zeichne(bild, xl, boden - 5, beine + KOPFUEBER[2:], farben(i), im_schnee=True)
        if f < landet + 4:                                           # Schnee spritzt beim Einschlag
            hoch = (f - landet) // 2
            bild.setze(xl - 1, boden - 1 - hoch, WOLKE[0])
            bild.setze(xl + 3, boden - 2 - hoch, WOLKE[0])
    elif f < T_GEHEN:                                                # taucht auf, steht, jubelt
        k = min(9, 4 + (f - RAUS[i]))
        arme = f >= T_JUBEL and ((f - T_JUBEL) // 3 + i) % 2 == 0
        zeilen = list(JUBEL if arme else STEHT)
        if f < RAUS[i] + 10:                                         # noch Schnee auf der Mütze
            zeilen[1] = zeilen[1].replace("m", "s")
        zeichne(bild, xl - 1, boden - k, zeilen, farben(i, schnee=True), im_schnee=True)
    else:                                                            # stapft zum Schlitten zurück
        x = xl - (f - T_GEHEN)
        zeichne(bild, x, hang(x + 1) - 9, GEHT[(f // 2) % 2], farben(i))


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        for ort, hoehe in TANNEN:                                    # hinter der Bahn
            tanne(bild, im_bild(ort, f), hoehe)
        for ort in FAHNEN:                                           # Fähnchen an der Rennstrecke
            x = im_bild(ort, f)
            bild.rechteck(x, hang(x) - 6, 1, 6, STANGE)
            bild.rechteck(x + 1, hang(x) - 6, 2, 2, ROT)
        for x in range(B):                                           # der Hang
            bild.setze(x, hang(x), KANTE)
            bild.rechteck(x, hang(x) + 1, 1, 16, HANG)
        if f < T_STURZ + 3:                                          # Schneehaufen in der Kurve
            x0 = im_bild(HAUFEN_ORT, f)
            for dx, h in enumerate(HAUFEN):
                bild.rechteck(x0 + dx, hang(x0 + dx) - h, 1, h, WOLKE[1])
                bild.setze(x0 + dx, hang(x0 + dx) - h, KANTE)
            bild.rechteck(x0 + 6, hang(x0 + 6) - 9, 1, 4, STANGE)     # Fähnchen obendrauf: hier ist die Kurve
            bild.rechteck(x0 + 7, hang(x0 + 6) - 9, 2, 2, ROT)

        faehrt = f < T_STURZ or f >= T_START + 8
        versatz = [0] * 5
        for tb in BUCKEL:                                            # Bodenwelle hebt Stück für Stück
            for g in range(5):
                if 0 <= f - tb - (4 - g) * 2 < 2:
                    versatz[g] = -1
        t = f - T_STURZ
        for i in range(4):                                           # Aufprall: der Schlitten bockt, ein Sitz
            if 0 <= t - ABWURF[i] + 2 < 4:                           # nach dem anderen schlägt hoch und wirft ab
                versatz[i] = -1 if t == ABWURF[i] - 2 else -2
        sitzt = [t < ABWURF[i] or f >= T_GEHEN + LANDUNG[i] - (X0 + 1 + 4 * i) for i in range(4)]
        schlitten(bild, sitzt, versatz)
        if 0 <= t < 14:
            wolke(bild, t)
        for i in range(4):
            if not sitzt[i]:
                fahrer(bild, i, f)
        if faehrt:                                                   # Schnee stäubt hinter den Kufen
            for dx, dy, stufe in [[(1, 0, 0), (3, 1, 1)], [(2, 0, 0), (4, 2, 1)],
                                  [(1, 1, 0), (3, 0, 1), (5, 1, 1)]][f % 3]:
                bild.setze(X0 - dx, hang(X0 - dx) - 1 - dy, WOLKE[stufe])
        liste.append(bild)
    return liste
