"""Weihnachtsmann am Strand: Nach dem Fest liegt der Weihnachtsmann am Abend auf der grünen Liege im
Sand – rote Mütze, Sonnenbrille, weißer Bart, nackter Bauch, rote Badehose, ein Glas Saft in der
Hand; rechts versinkt die Sonne im Meer. Dort stehen zwei Rentiere bis zum Bauch im Wasser und
köpfen sich einen bunten Wasserball zu; bei jedem Kopfball springen sie hoch, und das Wasser
spritzt. Dann fliegt der Ball im hohen Bogen an den
Strand und landet dem Weihnachtsmann auf dem Bauch: Er fährt hoch (Mütze, Arme und Beine fliegen),
der Ball prallt ab und klatscht ins Wasser. Der Weihnachtsmann schimpft mit erhobener Faust, die
Rentiere tauchen ab, bis nur noch Geweih und Augen herausschauen. Dann legt er sich wieder hin und
trinkt, die Rentiere tauchen auf, eins stupst den Ball mit der Schnauze hoch, und das Spiel beginnt
von vorn – 255 Bilder, die Runde schließt ohne Sprung.

Rentiere ohne Namen und ohne leuchtende Nase (matte, helle Schnauze).

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel, Meer und Sand als waagerechte Streifen, beide
Rentiere aus demselben Bild im selben Abstand zum Wasser (das zweite ist eine Kopie des ersten,
solange beide gleich stehen; sie wedeln deshalb im selben Takt), der Weihnachtsmann aus langen
waagerechten Stücken (Liege, Beine, Bauch), die Sonne nur als Viertel am rechten Rand, keine
Sterne, keine Wellen auf dem Meer. Gemessen und verworfen: runder Ball aus vier mal vier Pixeln
(2,5 KB mehr), Sonne mit einer Stufe mehr (2,3 KB), Gischt unter dem springenden Rentier (0,9 KB,
das zweite ist dann keine Kopie mehr), Wasser, das am Ufer auf den Sand läuft (1,2 KB).

0–100    fünf Kopfbälle hin und her; der Weihnachtsmann wackelt mit den Zehen und trinkt (28–58)
100–132  das linke Rentier köpft den Ball im hohen Bogen an den Strand
132–141  der Ball trifft den Bauch, der Weihnachtsmann fährt hoch; die Rentiere tauchen ab (136)
132–158  der Ball prallt ab, fliegt zurück und klatscht vor den Rentieren ins Wasser
141–196  der Weihnachtsmann schimpft mit der Faust; die Rentiere lugen einmal hervor (166–178)
198–222  die Rentiere tauchen auf, der Weihnachtsmann trinkt wieder (214–244)
222–255  das linke Rentier stupst den Ball hoch, er fliegt zum rechten – weiter bei 0
"""
from basis import B, GELB, HAUT, PINK, ROT, WEISS, Bild

NAME = "weihnachtsmann_urlaub"
TITEL = "Weihnachtsmann am Strand"
MODELL = "Fable xhigh"

HIMMEL = (16, 0, 32)                           # Abendhimmel, fast schwarz
MEER = (0, 36, 120)
WELLE = (70, 170, 255)                         # Wasserlinie
SAND = (110, 88, 8)                            # große Fläche gedämpft
SAND_KANTE = (190, 155, 30)
SONNE = (255, 150, 0)
GLANZ = (255, 210, 90)                         # Spiegelung der Sonne auf dem Wasser
LIEGE = (0, 150, 40)
FELL = (70, 36, 10)                            # auf den LEDs Braun, am Bildschirm fast schwarz
GEWEIH = (225, 190, 130)
AUGE = (220, 220, 255)
SCHNAUZE = (130, 115, 105)                     # matte, helle Schnauze – keine rote Nase
BRILLE = (0, 0, 0)                             # Sonnenbrille: zwei dunkle Pixel
TROPFEN = (190, 225, 255)
SAFT = (255, 90, 0)

WASSER = 13                                    # Zeile der Wasserlinie
UFER = 26                                      # ab dieser Spalte Meer
SX, SY = 1, 2                                  # linke obere Ecke des Weihnachtsmanns mit Liege
AX, BX = 30, 45                                # linke Kante der beiden Rentiere
BALL_A, BALL_B = (AX + 3, 3), (BX + 3, 3)      # Mitte des Balls beim Kopfball (über dem Geweih)
BALL_BAUCH = (SX + 10, 4)                      # … auf dem Bauch des Weihnachtsmanns
BALL_WASSER = (28, 12)                         # … wenn er vor dem linken Rentier schwimmt

# Ball: von, bis, Start, Ziel, Bogenhöhe
FLUEGE = [(0, 20, BALL_B, BALL_A, 2), (20, 40, BALL_A, BALL_B, 2), (40, 60, BALL_B, BALL_A, 2),
          (60, 80, BALL_A, BALL_B, 2), (80, 100, BALL_B, BALL_A, 2),
          (100, 132, BALL_A, BALL_BAUCH, 2.7), (132, 158, BALL_BAUCH, BALL_WASSER, 6.5),
          (222, 255, BALL_WASSER, BALL_B, 6.5)]
KOPFBALL = ([20, 60, 100], [0, 40, 80])        # Bilder, in denen das linke / das rechte Rentier köpft
TREFFER, SCHIMPFT, RUHE = 132, 141, 196        # Ball trifft den Bauch, Faust, wieder hinlegen
PLATSCH = 158                                  # Ball klatscht ins Wasser
DUCKEN, LUGEN, LUGEN_ENDE, AUFTAUCHEN = 136, 166, 178, 198
STUPS = 222                                    # das linke Rentier stupst den Ball hoch
TRINKEN = (28, 214)                            # Beginn der beiden Schlucke, je 30 Bilder

# Weihnachtsmann auf der Liege (Blick nach rechts), 20 breit: l Liege, w Bart, h Haut, r Badehose
KOERPER = ["....................", "....................", ".l..................",
           ".ll.................", "..llwwwwwhh.........", "..llwwwwhhhh........",
           "...llwwhhhhrr.......", "...llhhhhhhrrr......", "....llllllllllllllll",
           "....l..............l"]
HUT = ["...wrrr.", "....rrrr"]                 # Zipfel mit Bommel hängt nach hinten
GESICHT = ["...wwwww", "...whaah", "....wwww"]  # Mützenrand, Gesicht mit Sonnenbrille und Nase, Bart
S_FARBEN = {"l": LIEGE, "w": WEISS, "h": HAUT, "r": ROT, "a": BRILLE}
BEINE_HOCH = [(14, 7), (15, 6), (16, 6), (17, 5), (18, 4)]
ARME_HOCH = [(9, 3), (9, 2), (12, 3), (13, 2)]
FAUST = ([(11, 3), (12, 2), (13, 1)], [(10, 3), (10, 2), (10, 1)])

# Rentier (Blick nach links), 11 breit: a Geweih, h Fell, e Auge, s Schnauze, w Blume; unten die Läufe
RENTIER = [".a.a.a.....", "..aaa......", ".hehh......", "shhh.......", "..hhh......",
           "..hhhhhhhhw", "..hhhhhhhh.", "..h.h..h.h."]
WEDELT = RENTIER[:4] + ["..hhh.....w", "..hhhhhhhh."] + RENTIER[6:]     # Blume oben
R_FARBEN = {"a": GEWEIH, "h": FELL, "e": AUGE, "s": SCHNAUZE, "w": WEISS}
R_OBEN = 7                                     # oberste Zeile des Geweihs, wenn das Rentier ruhig steht
BOGEN = (1, 3, 4, 4, 4, 3, 2, 1)               # Höhe eines Tropfens über dem Wasser


def abstand(f, t0):
    """Bilder seit t0, im Umlauf gerechnet (−127 … 127)."""
    return (f - t0 + 127) % 255 - 127


def versatz(f, wer):
    """Wie viele Zeilen das Rentier (0 links, 1 rechts) tiefer (+) oder höher (−) steht."""
    if DUCKEN <= f < AUFTAUCHEN + 4:                                 # abgetaucht: nur Geweih und Augen
        if f < DUCKEN + 2:
            return 1 + (f - DUCKEN)
        if f >= AUFTAUCHEN:
            return 2 - (f - AUFTAUCHEN) // 2
        return 2 if LUGEN <= f < LUGEN_ENDE else 3
    for t0 in KOPFBALL[wer]:                                         # Sprung zum Kopfball
        d = abstand(f, t0)
        if -2 <= d <= 1:
            return -2
        if d in (-3, 2):
            return -1
    if wer == 0:                                                     # Stups: Kopf senken, dann hoch
        d = f - STUPS
        if -6 <= d < -1:
            return 1
        if -1 <= d < 3:
            return -1
    return 0


def tropfen(bild, x, seite, t):
    """Zwei Tropfen springen von x zur Seite auf und fallen zurück (t ab 0, acht Bilder)."""
    if 0 <= t < len(BOGEN):
        bild.setze(x + seite * (1 + t // 2), WASSER - BOGEN[t], TROPFEN)
    if 0 <= t - 1 < len(BOGEN):
        bild.setze(x + seite * ((t - 1) // 2), WASSER - max(1, BOGEN[t - 1] - 1), TROPFEN)


def rentier(bild, x0, tiefer, wedelt):
    """Rentier im Wasser: was unter der Wasserlinie liegt, sieht man nicht."""
    for dy, zeile in enumerate(WEDELT if wedelt else RENTIER):
        y = R_OBEN + tiefer + dy
        if y < WASSER:
            for dx, c in enumerate(zeile):
                if c != ".":
                    bild.setze(x0 + dx, y, R_FARBEN[c])


def strand(bild):
    """Sand links (eine Zeile höher als das Wasser), Meer rechts, die Sonne am Rand."""
    bild.rechteck(0, 12, UFER, 1, SAND_KANTE)
    bild.rechteck(0, 13, UFER, 3, SAND)
    bild.rechteck(UFER, 13, B - UFER, 1, WELLE)
    bild.rechteck(UFER, 14, B - UFER, 2, MEER)
    bild.rechteck(60, 10, 4, 3, SONNE)                               # Sonne geht rechts im Meer unter:
    bild.rechteck(61, 9, 3, 1, SONNE)                                # Viertelscheibe, nur eine Stufe
    bild.rechteck(60, 13, 4, 1, GLANZ)                               # … und spiegelt sich im Wasser


def weihnachtsmann(bild, f):
    schreck = TREFFER <= f < SCHIMPFT
    schimpft = SCHIMPFT <= f < RUHE
    bild.figur(SX, SY, KOERPER, S_FARBEN)
    if schreck:                                                      # Beine fliegen hoch
        for dx, dy in BEINE_HOCH:
            bild.setze(SX + dx, SY + dy, HAUT)
    else:                                                            # ausgestreckt, die Zehen wackeln
        bild.rechteck(SX + 14, SY + 7, 5, 1, HAUT)
        bild.setze(SX + 18 - (f // 8) % 2, SY + 6, HAUT)
    kx, ky = (0, -1) if schreck else ((1, -1) if schimpft else (0, 0))
    bild.figur(SX + kx, SY + 2 + ky, GESICHT, S_FARBEN)
    bild.figur(SX + kx, SY + ky - (1 if schreck else 0), HUT, S_FARBEN)
    stufe = 0                                                        # Glas: 0 auf dem Bauch, 1 unterwegs, 2 am Mund
    for start in TRINKEN:
        t = f - start
        if 0 <= t < 30:
            stufe = 1 if t < 4 or t >= 26 else 2
    if stufe == 2:
        bild.setze(SX + 8, SY + 3, GELB)                             # Halm am Mund
        bild.setze(SX + 9, SY + 3, SAFT)
        bild.setze(SX + 10, SY + 3, HAUT)                            # Hand
    else:
        bild.setze(SX + 12 - stufe, SY + 4 - stufe, GELB)
        bild.setze(SX + 12 - stufe, SY + 5 - stufe, SAFT)
    if schreck:
        for dx, dy in ARME_HOCH:
            bild.setze(SX + dx, SY + dy, HAUT)
    elif schimpft:                                                   # Faust geht hin und her
        for dx, dy in FAUST[(f // 3) % 2]:
            bild.setze(SX + dx, SY + dy, HAUT)


def ball_ort(f):
    """Mitte des Balls im Bild f."""
    for von, bis, (x0, y0), (x1, y1), hoch in FLUEGE:
        if von <= f < bis:
            u = (f - von) / (bis - von)
            return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 4 * hoch * u * (1 - u)
    return BALL_WASSER                                               # schwimmt vor dem linken Rentier


def ball(bild, f):
    """Wasserball, drei mal drei Pixel in drei Streifen (rund kostete 2,5 KB mehr); dreht sich im Flug."""
    x, y = ball_ort(f)
    x, y = round(x), round(y)
    streifen = (PINK, WEISS, GELB)
    if (f // 5) % 2 and (x, y) != BALL_WASSER:
        streifen = streifen[::-1]
    for dy in (-1, 0, 1):
        if y + dy < WASSER:                                          # schwimmt er, schaut nur der obere Teil heraus
            bild.rechteck(x - 1, y + dy, 3, 1, streifen[dy + 1])


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        strand(bild)
        weihnachtsmann(bild, f)
        for wer, x0 in enumerate((AX, BX)):
            rentier(bild, x0, versatz(f, wer), (f // 6) % 2)       # beide wedeln im selben Takt
            for t0 in KOPFBALL[wer]:                                 # nach dem Sprung spritzt es
                t = abstand(f, t0) - 3
                tropfen(bild, x0, -1, t)
                tropfen(bild, x0 + 10, 1, t)
        ball(bild, f)
        tropfen(bild, BALL_WASSER[0] - 2, -1, f - PLATSCH)           # Ball klatscht ins Wasser
        tropfen(bild, BALL_WASSER[0] + 2, 1, f - PLATSCH)
        tropfen(bild, AX, -1, f - STUPS)                             # Stups mit der Schnauze
        liste.append(bild)
    return liste
