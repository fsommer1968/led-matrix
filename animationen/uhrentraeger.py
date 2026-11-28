"""Uhrenträger: Ein Schwarzwälder Uhrenträger (grauer Filzhut, roter Schal, blauer Kittel, weiße
Strümpfe, Wanderstock) stapft bei Mondschein über die verschneite Bergkuppe, hinter ihm ferne
Berge, zwei Fichten und das Gipfelkreuz. Auf dem Rücken trägt er die hohe Kraxe mit drei
Kuckucksuhren übereinander (roter Giebel, rundes helles Zifferblatt, unter der untersten schwingt
das Pendel). Hinten neben den Giebeln fahren die Kuckucke heraus – gelb, türkis, lila – und rufen
durcheinander, zu jedem Ruf treiben zwei Noten in der Farbe des Vogels davon. Am Gipfelkreuz
bleibt er stehen, alle drei rufen auf einmal, ihm hebt es den Hut. Er schaut sich um – sofort
sind alle drinnen und still. Kaum schaut er wieder nach vorn, lugt der oberste heraus und ruft;
er dreht sich noch einmal um, wieder nichts. Er schaut nach vorn, alle drei lugen heraus, und
beim ersten Schritt fängt das Rufen von vorn an; so zieht er über die Kuppe davon, die letzten
Noten verwehen. Am Ende ist die Kuppe leer wie am Anfang – 255 Bilder, die Runde schließt ohne
Sprung (die Sterne funkeln in Perioden, die 255 teilen).

Abgrenzung zu kuckucksuhr.py (eine große Uhr an der Stubenwand mit Pendel, Zeiger und einem
Kuckuck im Giebel): hier draußen am Berg, eine wandernde Figur, drei kleine Uhren als Last.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum drei gleiche Uhren (in sich spiegelgleich), Kuppe und
ferne Berge spiegelgleich und im selben Takt gestuft, zwei gleiche schmale Fichten im selben
Abstand zum Rand, zwei Sterne, ein kantiger Mond, kein Schneefall, Zifferblätter ohne Zeiger.
"""
from basis import B, GELB, GOLD, HAUT, LILA, NACHTBLAU, ORANGE, ROT, TUERKIS, Bild, dimmen

NAME = "uhrentraeger"
TITEL = "Uhrenträger wandert über den Berg"

KANTE = (215, 225, 250)                        # Oberkante der Kuppe
HANG = (78, 90, 140)                           # darunter gedämpft
FERN = (40, 34, 82)                            # ferne Berge im Mondlicht
FERN_SCHNEE = (112, 108, 160)
TANNE = (0, 95, 35)
STAMM = (33, 18, 7)
MOND = (240, 230, 170)
STERN = (255, 240, 200)
STERNE = [(12, 1, 0, 51), (40, 2, 30, 85)]     # x, y, Phase, Periode (teilt 255: kein Sprung am Ende)
KREUZ = (60, 26, 2)                            # Holz, dunkel gehalten (sonst leuchtet es orange)
UHR = (62, 27, 3)                              # Gehäuse der Uhren (dunkles Holz)
NABE = (0, 0, 0)                               # Mitte des Zifferblatts
DACH = (210, 0, 0)
BLATT = (215, 195, 135)                        # Zifferblatt
HUT = (90, 90, 100)
AUGE = (50, 25, 10)
KITTEL = (0, 70, 255)
STRUMPF = (200, 205, 225)
STOCK = (150, 130, 90)
VOGEL = [GELB, TUERKIS, LILA]                  # Kuckuck der oberen, mittleren, unteren Uhr (Noten ebenso)

RUNDE = 255
KOMMT, HALT, WEITER = 2, 84, 164               # geht los, steht am Kreuz, geht weiter (zwei Bilder je Spalte)
X_START, X_HALT = -14, 27                      # linke Spalte der Kraxe
KREUZ_X = 44
TANNEN = (10, 53)

# Eine Uhr, 7 breit, 4 hoch (R Giebel, h Gehäuse, d Zifferblatt, x Nabe); drei übereinander sind die Kraxe
UHR_BILD = ["...R...", ".RdddR.", "hhdxdhh", "hhdddhh"]
BREIT = 7
PENDEL = (-1, 0, 1, 0)                         # das Pendel der untersten Uhr schwingt unter der Kraxe
# Mann (Blick nach rechts), 5 breit: m Hut, h Gesicht, a Auge, s Schal, j Kittel, b Bein; der Stock kommt dazu
GEHT_A = [".mmm.", "mmmmm", ".hha.", ".sss.", "jjjjj", "jjjjj", "jjjjj", ".b.b.", "b...b"]
GEHT_B = [".mmm.", "mmmmm", ".hha.", ".sss.", "jjjjj", "jjjjj", "jjjjj", "..bb.", "..bb."]
STEHT = [".mmm.", "mmmmm", ".hha.", ".sss.", "jjjjj", "jjjjj", "jjjjj", ".b.b.", ".b.b."]
ZURUECK = ["mmm..", "mmmm.", "ahh..", ".sss.", "jjjjj", "jjjjj", "jjjjj", ".b.b.", ".b.b."]     # Kopf nach hinten
SCHRECK = [".mmm.", "mmmmm", ".....", ".hha.", ".sss.", "jjjjj", "jjjjj", "jjjjj", ".b.b.",
           ".b.b."]                            # der Hut hebt sich (eine Zeile höher)
UHR_FARBEN = {"R": DACH, "h": UHR, "d": BLATT, "x": NABE}
MANN_FARBEN = {"m": HUT, "h": HAUT, "a": AUGE, "s": ROT, "j": KITTEL, "b": STRUMPF}
NOTE = [".n", ".n", "nn"]

# Rufe: (Uhr 0 oben … 2 unten, Beginn); ein Ruf dauert RUF Bilder (zweimal heraus: „Ku-ckuck“)
RUF = 10
RUFE = [(2, 32), (0, 41), (1, 49), (2, 56), (0, 62), (1, 67), (2, 72), (0, 77),  # unterwegs, immer dichter
        (1, 82), (0, 84), (2, 86), (1, 92), (0, 95), (2, 97),                    # am Kreuz: alle auf einmal
        (0, 136),                                                                # der Freche
        (1, 166), (0, 168), (2, 171),                                            # kaum geht er, alle wieder
        (1, 178), (0, 184), (2, 190), (1, 196), (0, 202), (2, 208), (1, 214), (0, 220), (2, 225), (1, 229)]
UMSCHAU = [(107, 125), (144, 157)]             # er schaut zurück: alle Kuckucke sofort still
LUGT = [(0, 130, 136), (1, 160, 166), (0, 161, 168), (2, 162, 171)]      # (Uhr, von, bis): schaut nur ein Stück
NOTE_LEBT = 13                                 # so viele Bilder schwebt eine Note


def kante_y(x):
    """Oberkante der Kuppe: an den Rändern tief, in der Mitte zwei Stufen höher (spiegelgleich)."""
    d = min(x, B - 1 - x)
    return 15 if d < 6 else 14 if d < 14 else 13


def fern_y(x):
    """Oberkante der fernen Berge, im Takt der Kuppe gestuft; in der Mitte hinter der Kuppe (99)."""
    d = min(x, B - 1 - x)
    return 11 if d < 6 else 10 if d < 14 else 12 if d < 20 else 99


def tanne(bild, x, hoehe=7):
    """Schmale Fichte (drei Spalten, die äußeren gleich), Schneehaube, Stamm."""
    fuss = kante_y(x)
    bild.rechteck(x, fuss - hoehe + 1, 1, hoehe - 2, TANNE)
    bild.rechteck(x - 1, fuss - hoehe + 3, 3, hoehe - 4, TANNE)
    bild.setze(x, fuss - 1, STAMM)
    bild.setze(x, fuss - hoehe, KANTE)


def grund(f):
    """Nachthimmel, Mond, ferne Berge, Fichten, Kuppe und Gipfelkreuz."""
    bild = Bild(NACHTBLAU)
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(56, 1, 2, 4, MOND)                                 # Mond: vier Spalten, die mittleren gleich
    bild.rechteck(55, 2, 4, 2, MOND)
    for x in range(B):
        y0 = fern_y(x)
        if y0 < 16:
            bild.setze(x, y0, FERN_SCHNEE)
            bild.rechteck(x, y0 + 1, 1, 15 - y0, FERN)
    for x in TANNEN:
        tanne(bild, x)
    for x in range(B):
        y0 = kante_y(x)
        bild.setze(x, y0, KANTE)
        bild.rechteck(x, y0 + 1, 1, 15 - y0, HANG)
    bild.rechteck(KREUZ_X, 8, 1, 5, KREUZ)                           # Gipfelkreuz mit Schneehaube
    bild.rechteck(KREUZ_X - 1, 9, 3, 1, KREUZ)
    bild.setze(KREUZ_X, 7, KANTE)
    return bild


def ort(f):
    """Linke Spalte der Kraxe und Zeile des Hutes – oder None, wenn er nicht im Bild ist."""
    if f < KOMMT:
        return None
    if f < HALT:
        bx = X_START + (f - KOMMT) // 2
    elif f < WEITER:
        bx = X_HALT
    else:
        bx = X_HALT + (f - WEITER) // 2
    if bx > B:
        return None
    return bx, kante_y(bx + BREIT + 2) - 9                           # er steht auf der Kuppe unter seiner Mitte


def umschau(f):
    return any(a <= f < b for a, b in UMSCHAU)


def kuckuck(f, uhr):
    """Wie weit schaut der Kuckuck der Uhr heraus? 0 = drinnen, 1 = lugt, 2 = ganz (ruft)."""
    if umschau(f):
        return 0
    if any(u == uhr and von <= f < bis for u, von, bis in LUGT):
        return 1
    for u, beginn in RUFE:
        c = f - beginn
        if u == uhr and 0 <= c < RUF:
            return 2 if 1 <= c < 4 or 6 <= c < 9 else 1
    return 0


def noten(f):
    """Alle Noten, die im Bild f schweben: (x, y, Farbe). Sie bleiben in der Luft stehen, wo der
    Kuckuck gerufen hat, und treiben nach links oben davon."""
    liste = []
    for uhr, beginn in RUFE:
        for k, ab in enumerate((1, 6)):                              # zwei Töne je Ruf, der zweite tiefer
            start = beginn + ab
            alter = f - start
            if not 0 <= alter < NOTE_LEBT or umschau(start) or ort(start) is None:
                continue
            bx, ty = ort(start)
            x = bx - 4 - alter * 3 // 5
            y = max(0, ty - 5 + 4 * uhr + k - alter // 5)
            liste.append((x, y, dimmen(VOGEL[uhr], 1.0 if alter < 9 else 0.5)))
    return liste


def kraxe(bild, f, bx, ty):
    """Drei Uhren übereinander (die oberste ragt vier Zeilen über den Hut), Kuckucke und Pendel."""
    for uhr in range(3):
        y = ty - 4 + 4 * uhr
        bild.figur(bx, y, UHR_BILD, UHR_FARBEN)
        weit = kuckuck(f, uhr)                                       # Kuckuck hinten neben dem Giebel
        if weit:
            bild.setze(bx + 2, y, VOGEL[uhr])
        if weit == 2:
            bild.rechteck(bx, y, 2, 1, VOGEL[uhr])
            bild.setze(bx - 1, y, ORANGE)                            # Schnabel
    bild.setze(bx + 3 + PENDEL[f // 3 % 4], ty + 8, GOLD)


def mann(bild, f, bx, ty):
    """Der Träger vor der Kraxe; der Stock wird bei jedem Schritt zwei Spalten voraus eingesetzt
    und bleibt dort stehen, bis der Mann heran ist."""
    x = bx + BREIT
    geht = f < HALT or f >= WEITER
    if geht:
        zeilen = GEHT_A if (f // 4) % 2 else GEHT_B
    elif HALT + 2 <= f < HALT + 8:
        zeilen = SCHRECK
    else:
        zeilen = ZURUECK if umschau(f) else STEHT
    bild.figur(x, ty + 9 - len(zeilen), zeilen, MANN_FARBEN)
    voraus = 1 if geht and f % 4 < 2 else 0
    if voraus:
        bild.setze(x + 5, ty + 4, KITTEL)                            # der Arm reicht zum Stock
    bild.rechteck(x + 5 + voraus, ty + 4, 1, 5, STOCK)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = grund(f)
        wo = ort(f)
        if wo:
            kraxe(bild, f, *wo)
            mann(bild, f, *wo)
        for x, y, farbe in noten(f):
            bild.figur(x, y, NOTE, {"n": farbe})
        liste.append(bild)
    return liste
