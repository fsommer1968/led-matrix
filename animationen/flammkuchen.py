"""Flammkuchen: Auf dem Weihnachtsmarkt steht links ein gemauerter Holzofen mit Schneehaube, im
Gewölbe brennt seitlich das Feuer. Der Bäcker schießt den rohen Flammkuchen mit dem Schieber ein,
stellt den Schieber neben sich und wartet; im Ofen schlägt die Flamme über, der Teig wirft Blasen
und wird vom Rand her goldbraun. Dann holt er ihn knusprig heraus, er dampft, wird nach rechts
weitergereicht, und von dort kommt der nächste rohe – 255 Bilder, die Runde schließt ohne Sprung.

Sparsam gezeichnet: Der Flammkuchen ist die Hauptfigur (14 Spalten, schräg von oben gesehen). Der
Ofen hat eine gestufte Kuppel mit lauter gleichen Spalten in der Mitte, die Flammen bestehen aus
wenigen Spaltenformen (gleiche Höhe = gleiche Spalte), der Bäcker hat zwei gleiche Spalten, rechts
bleibt die Nacht leer (schon fünf Lichter einer Lichterkette kosteten 7 KB). Stein grau statt
braun, damit auf den LEDs nur Feuer und Kruste orange leuchten.
"""
from basis import B, BLAU, GELB, HAUT, NACHTBLAU, ORANGE, ROT, SCHNEE, SCHNEEDECKE, WEISS, Bild

NAME = "flammkuchen"
TITEL = "Flammkuchen aus dem Holzofen"
MODELL = "Fable xhigh"

STEIN = (80, 70, 72)                           # Kuppel
RAND = (150, 135, 130)                         # Bogen um das Ofenloch, Ofenbank
SOCKEL = (52, 46, 48)
GLUT = (45, 6, 0)                              # Gewölbe innen
GLUT_HEISS = (70, 10, 0)
KLOTZ = (150, 30, 0)                           # brennende Scheite
FLAMME_ROT = (255, 30, 0)
SCHIEBER = (170, 170, 190)
STIEL = (95, 95, 110)
DAMPF = (120, 120, 140)
AUGE = (50, 25, 10)
HOSE = (70, 70, 100)

# Ofen: Spalten 0 bis 31, Ofenloch 5 bis 27 (oben 7 bis 25), Ofenbank in Zeile 11
OFEN_B = 32
PROFIL = [7, 4, 2, 2]                          # Oberkante der Kuppel vom Rand her, danach Zeile 1
LOCH_X0, LOCH_X1 = 5, 27
BOGEN_X0, BOGEN_X1 = 7, 25
FEUER_X = 7
# Flammenhöhen je Spalte; gleiche Höhe = gleiche Spalte (spart Speicher)
FEUER = [[2, 4, 5, 4, 2], [2, 5, 4, 2, 2], [3, 4, 4, 5, 3], [2, 2, 4, 5, 4]]

# Flammkuchen (14 breit, 4 hoch): e Rand, w Schmand, s Speck, g Schnittlauch
KUCHEN = [".eeeeeeeeeeee.",
          "ewsswwwwwsswwe",
          "ewwwwggwwwwgge",
          ".eeeeeeeeeeee."]
KUCHEN_Y = 7
FLECK = (4, 10)                                # dunkle Stellen im knusprigen vorderen Rand
RAND_FARBE = [(150, 140, 110), (215, 170, 85), (255, 170, 30), (255, 140, 0)]
SCHMAND = (240, 238, 215)
SPECK = [(255, 60, 90), (255, 40, 60), (230, 0, 20), (230, 0, 20)]
LAUCH = [(0, 210, 50), (0, 210, 50), (0, 150, 30), (0, 150, 30)]
BRAUN_KROSS = (110, 40, 0)
BLASE_HELL = (255, 250, 200)
BLASEN = [(5, 28, True), (11, 44, True), (2, 60, False), (8, 76, False)]       # dx, ab, groß

# Bäcker (Blick nach links), 4 breit, 12 hoch ab Zeile 3; die beiden hinteren Spalten sind gleich
BAECKER = [[".www", ".www", ".ahh", ".hhh", ".sss", ".pjj", ".pjj", "jjjj", "h.jj", ".bbb", ".bbb", ".bbb"],
           [".www", ".www", ".ahh", ".hhh", ".sss", ".pjj", ".pjj", "jjjj", "h.jj", ".bbb", ".bbb", ".b.b"]]
BAECKER_FARBEN = {"w": WEISS, "h": HAUT, "a": AUGE, "s": ROT, "p": WEISS, "j": BLAU, "b": HOSE}

DRAUSSEN, DRIN, FORT = 35, 13, 67              # linke Kante des Flammkuchens auf dem Schieber
STAND = 54                                     # Bäcker steht hier, beim Einschießen geht er vor
# Ablauf
SCHIEBEN, EIN, RUCK, LEER = 12, 35, 38, 52     # hinein, Ruck, leer zurück
HOCH, RUNTER, UNTER, ZIEHEN = 54, 151, 171, 175   # Schieber steht, kommt herunter, fährt darunter
HERAUS, WEG, AUS, NEU = 198, 218, 234, 238     # zeigen, nach rechts reichen, der nächste kommt


def weg(f, f0, f1, a, b):
    """Gleichmäßig von a (bei f0) nach b (bei f1), gerundet."""
    return round(a + (b - a) * (f - f0) / (f1 - f0))


def schieber_x(f):
    if f < SCHIEBEN:
        return DRAUSSEN
    if f < EIN:
        return weg(f, SCHIEBEN, EIN, DRAUSSEN, DRIN)
    if f < RUCK:
        return DRIN + (f - EIN) * 3                                  # Ruck: der Flammkuchen bleibt liegen
    if f < LEER:
        return weg(f, RUCK, LEER, DRIN + 9, DRAUSSEN)
    if f < RUNTER:
        return DRAUSSEN
    if f < UNTER:
        return weg(f, RUNTER, UNTER, DRAUSSEN, DRIN)
    if f < ZIEHEN:
        return DRIN
    if f < HERAUS:
        return weg(f, ZIEHEN, HERAUS, DRIN, DRAUSSEN)
    if f < WEG:
        return DRAUSSEN
    if f < AUS:
        return weg(f, WEG, AUS, DRAUSSEN, FORT)
    if f < NEU:
        return FORT
    return weg(f, NEU, 255, FORT, DRAUSSEN)


def ofen(bild, f, heiss):
    for x in range(OFEN_B):                                          # Kuppel mit Schneehaube
        k = min(x, OFEN_B - 1 - x)
        oben = PROFIL[k] if k < len(PROFIL) else 1
        bild.rechteck(x, oben, 1, 11 - oben, STEIN)
        if oben <= 2:
            bild.setze(x, oben, SCHNEEDECKE)
    bild.rechteck(0, 11, OFEN_B, 1, RAND)                            # Ofenbank
    bild.rechteck(1, 12, OFEN_B - 2, 3, SOCKEL)
    innen = GLUT_HEISS if heiss else GLUT                            # Ofenloch mit hellem Bogen
    bild.rechteck(BOGEN_X0, 3, BOGEN_X1 - BOGEN_X0 + 1, 1, RAND)
    bild.rechteck(LOCH_X0, 4, LOCH_X1 - LOCH_X0 + 1, 1, RAND)
    bild.rechteck(LOCH_X0 - 1, 5, LOCH_X1 - LOCH_X0 + 3, 6, RAND)
    bild.rechteck(BOGEN_X0, 4, BOGEN_X1 - BOGEN_X0 + 1, 1, innen)
    bild.rechteck(LOCH_X0, 5, LOCH_X1 - LOCH_X0 + 1, 6, innen)
    for k, h in enumerate(FEUER[(f // 3) % 4]):                      # Feuer links im Gewölbe
        x = FEUER_X + k
        h += 1 if heiss else 0
        bild.setze(x, 10, KLOTZ)
        bild.rechteck(x, 10 - h, 1, h, GELB)
        bild.setze(x, 11 - h, ORANGE)
        bild.setze(x, 10 - h, FLAMME_ROT)
    if heiss:                                                        # die Flamme schlägt über das Gewölbe
        lang = (4, 7, 10, 8, 5, 9)[(f // 4) % 6]
        bild.rechteck(BOGEN_X0, 4, lang, 1, ORANGE)
        bild.setze(BOGEN_X0 + lang, 4, FLAMME_ROT)


def flammkuchen(bild, x, t):
    """Flammkuchen mit linker Kante x; t = Bilder im Ofen (unter 0: roh)."""
    stufe = 0 if t < 24 else 1 if t < 52 else 2 if t < 87 else 3
    farben = {"e": RAND_FARBE[stufe], "w": SCHMAND, "s": SPECK[stufe], "g": LAUCH[stufe]}
    bild.figur(x, KUCHEN_Y, KUCHEN, farben)
    if stufe == 3:
        for dx in FLECK:
            bild.setze(x + dx, KUCHEN_Y + 3, BRAUN_KROSS)
    for dx, ab, gross in BLASEN:                                     # Blasen am hinteren Rand
        alter = t - ab
        if alter < 0:
            continue
        farbe = BLASE_HELL if alter < 3 else RAND_FARBE[max(stufe, 1)]
        bild.rechteck(x + dx, KUCHEN_Y - 1, 2, 1, farbe)
        if gross and alter >= 8:                                     # große Blase: Kuppe wird dunkel
            bild.rechteck(x + dx, KUCHEN_Y - 2, 2, 1, BRAUN_KROSS if alter >= 30 else farbe)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, 15, B, 1, SCHNEE)
        t = f - RUCK                                                 # Backzeit
        heiss = RUCK + 14 <= f < RUNTER
        ofen(bild, f, heiss)
        if EIN <= f < ZIEHEN:                                        # liegt im Ofen
            flammkuchen(bild, DRIN, t)
        sx = schieber_x(f)
        steht = HOCH <= f < RUNTER - 2
        kippt = f in (HOCH - 2, HOCH - 1, RUNTER - 2, RUNTER - 1)    # Schieber schräg: auf dem Weg hoch/herunter
        x0 = STAND - round(max(0, DRAUSSEN - sx) * 8 / 22) if not steht else STAND
        rechts = sx + 7 > x0 + 1                                     # schaut dem Flammkuchen nach
        geht = (x0 % 2 == 1 and x0 != STAND) or (steht and 30 <= (f % 40) < 34)
        bild.figur(x0, 3, BAECKER[1 if geht else 0], BAECKER_FARBEN, spiegeln=rechts)
        if kippt:
            bild.linie(x0 - 1, 11, x0 - 7, 5, STIEL)
            bild.rechteck(x0 - 11, 2, 4, 3, SCHIEBER)
        elif steht:                                                  # Schieber steht neben ihm
            bild.rechteck(x0 - 2, 6, 1, 9, STIEL)
            bild.rechteck(x0 - 3, 2, 3, 4, SCHIEBER)
            bild.setze(x0 - 2, 11, HAUT)
            bild.setze(x0 - 1, 11, HAUT)
        else:
            if sx + 15 < x0:
                bild.rechteck(sx + 15, 11, x0 - sx - 15, 1, STIEL)
            elif sx - 1 > x0 + 4:
                bild.rechteck(x0 + 4, 11, sx - 1 - x0 - 4, 1, STIEL)
            bild.rechteck(sx - 1, 11, 16, 1, SCHIEBER)
            if f < EIN or f >= NEU:
                flammkuchen(bild, sx, -1)
            elif ZIEHEN <= f < AUS:
                flammkuchen(bild, sx, t)
                if HERAUS <= f < WEG:                                # knusprig: ein Glanzlicht wandert
                    bild.setze(sx + (2, 7, 11, 5)[(f // 5) % 4], KUCHEN_Y + 3, BLASE_HELL)
                if HERAUS - 4 <= f < WEG + 2:                        # er dampft
                    for k, dx in enumerate((3, 9)):
                        p = ((f + k * 6) % 12) // 3                  # zwei Fähnchen steigen versetzt
                        bild.setze(sx + dx + p % 2, 4 - p, DAMPF)
                        bild.setze(sx + dx + 1 - p % 2, 3 - p, DAMPF)
        liste.append(bild)
    return liste
