"""Spieluhr: Auf dem Tisch der Weihnachtsstube steht eine rote Spieluhr mit Drehteller. Um das
Tännchen in der Mitte kreisen vier kleine Figuren (Tänzerin, Schneemann, Kind, Zinnsoldat): vorn
ziehen sie nach rechts, hinten gedämpft zurück; die Lichter am Tännchen und die Perlen am
Tellerrand wandern mit, der Stern blinkt im Takt. Links und rechts steigen bunte Noten auf, der
Flügelschlüssel an der Seite dreht sich mit. Dann läuft die Uhr langsamer, die Noten werden
selten, bleiben hängen und verklingen, der Teller steht. Eine Hand greift von rechts den Schlüssel
und zieht die Uhr auf (bei jedem Zug ruckt der Teller ein Stück), und sie läuft wieder wie am
Anfang. Zwei Umdrehungen in 255 Bildern, die Runde geht ohne Sprung in sich über (Teller,
Schlüssel, Lichter und Noten hängen alle am selben Lauf der Uhr).

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum schwarze Wand, ein Kasten aus gleichen Spalten,
spiegelgleiche Figuren von drei Spalten, ein waagerechter Arm und höchstens drei Noten zugleich.
"""
import math

from basis import B, GELB, GOLD, HAUT, PINK, ROT, WEISS, Bild, dimmen

NAME = "spieluhr"
TITEL = "Spieluhr mit Drehteller wird aufgezogen"

RUNDE = 255
UMDREHUNGEN = 2                                # Teller-Umdrehungen je Runde
# Ablauf: volle Fahrt, langsamer werden, Stille, Hand kommt, zieht auf, geht, Anlauf, volle Fahrt
LANGSAM, STEHT, HAND_KOMMT, ZIEHT_AUF, HAND_GEHT, LOS, VOLL = 100, 166, 176, 186, 226, 228, 243
HAND_WEG = LOS + 8
# Auslaufen: Bild → Tempo (dazwischen geradlinig); die Uhr schleicht lange, ehe sie stehen bleibt
AUSLAUF = [(LANGSAM, 1.0), (125, 0.4), (158, 0.15), (STEHT, 0.0)]
# Aufziehen, acht Bilder je halber Schlüsseldrehung: erst dreht die Hand den Schlüssel (Flügel
# hochkant → flach → hochkant, die Finger drehen mit), dann lässt sie los und greift nach
FLUEGEL_ZUG = [2, 1, 0, 1, 2, 2, 2, 2]         # halbe Höhe der Flügel
HAND_ZUG = [(0, 0), (0, 0), (0, 1), (0, 1), (0, 0), (1, 0), (2, 0), (1, 0)]   # Abstand der Hand, Griff
RUCK = [0, 0.5, 0.5, 0.5, 0, 0, 0, 0]          # so ruckt der Teller bei jedem Zug an (Tempo)

CX = 30                                        # Mitte des Drehtellers
BAHN = 10                                      # Bahnradius der Figuren
WENDE = 0.3                                    # so nah am Wendepunkt (Kosinus) ist die Figur halb gedämpft
WAND = (0, 0, 0)
TISCH = (66, 38, 9)
KASTEN = (120, 0, 14)                          # Kasten gedämpft (große Fläche)
DECKEL = (230, 0, 20)
TELLER = (58, 30, 8)                           # Holzteller
RAND = (170, 95, 0)                            # Messing: Tellerrand, Kanten und Sockel des Kastens
SCHLUESSEL = (255, 170, 0)
PERLE = (255, 235, 130)
TANNE = (0, 120, 40)
STAMM = (49, 19, 0)
STERN = (GELB, (255, 255, 170))                # blinkt im Takt
AERMEL = (0, 150, 60)
BUND = (230, 230, 240)

# Figuren, drei Spalten breit, fünf Zeilen hoch, spiegelgleich
TAENZERIN = ["h.h", ".h.", ".k.", "kkk", ".h."]                    # Arme über dem Kopf
TAENZERIN_2 = ["...", ".h.", "hkh", "kkk", ".h."]                  # … und zur Seite, im Wechsel
SCHNEEMANN = [".m.", ".w.", "www", "www", "www"]
KIND = [".m.", ".h.", "jjj", "jjj", "b.b"]
SOLDAT = [".m.", ".h.", "jjj", ".j.", "b.b"]
FIGUREN = [(TAENZERIN, {"h": HAUT, "k": PINK}),
           (SCHNEEMANN, {"m": (0, 60, 255), "w": WEISS}),
           (KIND, {"m": GELB, "h": HAUT, "j": ROT, "b": (0, 60, 255)}),       # Grün verschwände vor dem Tännchen
           (SOLDAT, {"m": ROT, "h": HAUT, "j": (0, 110, 255), "b": WEISS})]

BAUM = ["...g...", "...t...", "..ttt..", "..ttt..", ".ttttt.", ".ttttt.", "ttttttt", "ttttttt", "...s..."]
# Lichter am Tännchen: Zeile, halbe Breite dort, Farben der beiden gegenüberliegenden Lichter
LICHTER = [(3, 1, (255, 40, 0), (255, 210, 0)), (5, 2, (0, 160, 255), (255, 40, 0)),
           (7, 3, (255, 210, 0), (0, 160, 255))]
PERLEN = 6                                     # Perlen rund um den Tellerrand
# Hand: ein Finger liegt vor dem hochkant stehenden Flügel; liegt der Flügel flach, fassen
# Daumen und Finger von oben und unten
HAND = [[".hh", "hhh", ".hh"], ["hhh", ".hh", "hhh"]]

# Noten: einzelne Achtel und ein Paar mit Balken
NOTE = [".nn", ".n.", ".n.", "nn.", "nn."]
PAAR = [".nnnn", ".n..n", ".n..n", "nn.nn", "nn.nn"]
# linke Spalte, Farbe, Form – im Wechsel links und rechts vom Kasten
NOTEN = [(8, GOLD, NOTE), (52, (0, 200, 255), PAAR), (3, PINK, PAAR), (58, GELB, NOTE), (11, (60, 255, 60), NOTE),
         (54, PINK, NOTE), (5, (0, 200, 255), NOTE), (56, GOLD, PAAR), (9, GELB, PAAR), (53, (60, 255, 60), NOTE)]
NOTE_ABSTAND = UMDREHUNGEN / len(NOTEN)        # so viele Umdrehungen liegen zwischen zwei Noten
NOTE_LEBEN = 0.46                              # so viele Umdrehungen lang steigt eine Note
NOTE_UNTEN, NOTE_HUB = 9, 11                   # oberste Zeile am Anfang, Hub: oben ragt sie halb hinaus
NOTE_ENDE = 0.85                               # ab diesem Teil des Wegs nur noch halb hell
VERKLINGT = 5                                  # Bilder je Stufe, wenn die Uhr steht: hell, halb, weg (ehe die Hand kommt)


def _tempo(f):
    """Lauf der Uhr je Bild, 0 (steht) bis 1 (volle Fahrt)."""
    if f < LANGSAM or f >= VOLL:
        return 1.0
    if f < STEHT:
        for (f0, t0), (f1, t1) in zip(AUSLAUF, AUSLAUF[1:]):
            if f < f1:
                return t0 + (t1 - t0) * (f - f0) / (f1 - f0)
    if ZIEHT_AUF <= f < HAND_GEHT:
        return RUCK[(f - ZIEHT_AUF) % len(RUCK)]
    if f < LOS:
        return 0.0
    return (f - LOS + 1) / (VOLL - LOS + 1)


_SUMME = sum(_tempo(f) for f in range(RUNDE))
# Stand der Uhr in Teller-Umdrehungen zu jedem Bild; nach 255 Bildern genau UMDREHUNGEN
STAND = [UMDREHUNGEN * sum(_tempo(g) for g in range(f)) / _SUMME for f in range(RUNDE)]
STAND_HALT, STAND_LOS = STAND[STEHT], STAND[LOS]
# Die Noten entstehen in gleichen Abständen im Lauf der Uhr (langsame Uhr, seltene Noten); die
# vorletzte gleich nach dem Aufziehen, sobald der Teller wieder läuft (links, wo kein Arm ist)
NOTE_VERSATZ = (STAND_LOS + 0.01) % NOTE_ABSTAND
GEBURT = [NOTE_VERSATZ + k * NOTE_ABSTAND for k in range(len(NOTEN))]
GEBURT_BILD = [next(f for f in range(RUNDE) if STAND[f] >= g) for g in GEBURT]
assert not any(STAND_HALT <= g < STAND_LOS for g in GEBURT)          # keine Note beim Aufziehen


def kasten(bild, winkel):
    """Tisch, Kasten und Drehteller (schräg von oben: hinten kürzer); Perlen wandern am Rand."""
    bild.rechteck(0, 15, B, 1, TISCH)
    bild.rechteck(CX - 13, 11, 27, 4, RAND)
    bild.rechteck(CX - 12, 11, 25, 3, KASTEN)
    bild.rechteck(CX - 12, 11, 25, 1, DECKEL)
    bild.rechteck(CX - 10, 8, 21, 1, TELLER)
    bild.rechteck(CX - 12, 9, 25, 1, TELLER)
    bild.rechteck(CX - 12, 10, 25, 1, RAND)
    for k in range(PERLEN):
        w = winkel + 2 * math.pi * (k + 0.5) / PERLEN
        if math.cos(w) > 0:
            bild.setze(CX + round(12 * math.sin(w)), 10, PERLE)


def baum(bild, f, winkel):
    """Tännchen mitten auf dem Teller; seine Lichter drehen sich mit: Je Zeile wandert eines
    vorn nach rechts, dann kommt links das gegenüberliegende hervor."""
    bild.figur(CX - 3, 0, BAUM, {"g": STERN[int(STAND[f] * 8) % 2], "t": TANNE, "s": STAMM})
    for y, halb, licht, gegenueber in LICHTER:
        w = winkel + y                                               # jede Zeile anders verdreht
        if math.cos(w) >= 0:
            bild.setze(CX + round(halb * math.sin(w)), y, licht)
        else:
            bild.setze(CX - round(halb * math.sin(w)), y, gegenueber)


def figuren(bild, winkel, hinten):
    """Figuren auf der Kreisbahn: vorn hell und eine Zeile tiefer, hinten gedämpft und eine
    Zeile höher, an den Wendepunkten eine Zwischenstufe in der Helligkeit. Die Tänzerin wechselt
    achtmal je Umdrehung die Armhaltung."""
    for k, (zeilen, farben) in enumerate(FIGUREN):
        if zeilen is TAENZERIN and int(winkel / math.pi * 4) % 2:
            zeilen = TAENZERIN_2
        w = winkel + 2 * math.pi * k / len(FIGUREN)
        tiefe = math.cos(w)                                          # 1 ganz vorn, -1 ganz hinten
        if (tiefe < 0) != hinten:
            continue
        x = CX + round(BAHN * math.sin(w)) - 1
        y = 4 + round(1.2 * tiefe)
        if tiefe < WENDE:
            hell = 0.7 if tiefe > -WENDE else 0.4
            farben = {c: dimmen(farbe, hell) for c, farbe in farben.items()}
        bild.figur(x, y, zeilen, farben)


def noten(bild, f):
    """Noten steigen mit dem Lauf der Uhr und klingen am oberen Rand aus; steht sie, bleiben sie
    hängen und verklingen."""
    for k, (x0, farbe, form) in enumerate(NOTEN):
        alter = STAND[f] - GEBURT[k]
        hell = 1.0
        if alter < 0:                                                # aus der Runde davor
            if GEBURT[k] < STAND_HALT:
                continue                                             # … längst verklungen
            alter += UMDREHUNGEN
        elif GEBURT[k] < STAND_HALT and f >= STEHT:                  # die Uhr steht: verklingt
            if f >= STEHT + 2 * VERKLINGT:
                continue
            hell = 0.5 if f >= STEHT + VERKLINGT else 1.0
        if alter >= NOTE_LEBEN:
            continue
        a = alter / NOTE_LEBEN
        if (f - GEBURT_BILD[k]) % RUNDE < 3 or a >= NOTE_ENDE:
            hell = 0.5                                               # klingt an, klingt oben aus
        y = NOTE_UNTEN - round(a * NOTE_HUB)
        x = x0 + round(math.sin(a * 2 * math.pi + k))
        bild.figur(x, y, form, {"n": dimmen(farbe, hell)})


def schluessel(bild, f):
    """Flügelschlüssel rechts am Kasten: dreht sich mit dem Lauf der Uhr (sechs Drehungen vom
    Aufziehen bis zum Stillstand), beim Aufziehen schnell; im Stand stehen die Flügel hochkant."""
    if ZIEHT_AUF <= f < HAND_GEHT:
        halb = FLUEGEL_ZUG[(f - ZIEHT_AUF) % len(FLUEGEL_ZUG)]
    elif STEHT <= f < LOS:
        halb = 2
    else:
        lauf = (STAND[f] - STAND_LOS) % UMDREHUNGEN / (UMDREHUNGEN - STAND_LOS + STAND_HALT)
        hoch = abs(math.cos(lauf * 6 * 2 * math.pi))
        halb = 2 if hoch > 0.8 else 1 if hoch > 0.35 else 0
    bild.rechteck(CX + 14, 12, 3, 1, SCHLUESSEL)
    bild.rechteck(CX + 17, 12 - halb, 2, 2 * halb + 1, SCHLUESSEL)


def hand(bild, f):
    """Hand mit Ärmel kommt von rechts, dreht den Schlüssel und geht wieder."""
    if not HAND_KOMMT <= f < HAND_WEG:
        return
    ziel = CX + 18                                                   # die Finger liegen vor dem Flügel
    griff = 0
    if f < ZIEHT_AUF:
        x = ziel + round((B - ziel) * (1 - (f - HAND_KOMMT + 1) / (ZIEHT_AUF - HAND_KOMMT)) ** 2)
    elif f < HAND_GEHT:
        dx, griff = HAND_ZUG[(f - ZIEHT_AUF) % len(HAND_ZUG)]
        x = ziel + dx
    else:
        x = ziel + round((B - ziel) * ((f - HAND_GEHT + 1) / (HAND_WEG - HAND_GEHT)) ** 2)
    bild.figur(x, 11, HAND[griff], {"h": HAUT})
    bild.rechteck(x + 3, 11, 2, 3, BUND)
    bild.rechteck(x + 5, 11, B - x - 5, 3, AERMEL)


def bilder():
    liste = []
    for f in range(RUNDE):
        winkel = 2 * math.pi * STAND[f]
        bild = Bild(WAND)
        kasten(bild, winkel)
        figuren(bild, winkel, hinten=True)
        baum(bild, f, winkel)
        figuren(bild, winkel, hinten=False)
        noten(bild, f)
        schluessel(bild, f)
        hand(bild, f)
        liste.append(bild)
    return liste
