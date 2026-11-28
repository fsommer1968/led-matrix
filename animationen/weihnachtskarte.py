"""Weihnachtskarte: Ein Kind sitzt bei Kerzenschein am Tisch und schreibt eine Karte – zwei Zeilen
Kringel (kein lesbarer Text) –, holt den gelben Stift und malt einen Stern dazu, der kurz
aufblitzt. Ein roter Umschlag schiebt sich über die Karte, wird umgedreht und bekommt die Anschrift
(wieder nur Kringel); das Kind leckt die Briefmarke an und klebt sie oben rechts auf. Dann schiebt
es den fertigen Brief nach rechts vom Tisch, von links rutscht eine neue leere Karte heran. Am
Fenster fällt Schnee. 255 Bilder, die Runde schließt ohne Sprung: Sie beginnt und endet mit der
leeren Karte, Flocken und Flamme gehen in 255 Bildern auf.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Tischplatte, das Kind
spiegelgleich, Faust und Ärmel aus drei gleichen Spalten, die Kringel als Welle aus zwei
Spaltenmustern, die Umschlagklappe in Stufen von zwei Spalten, alle Glasspalten des Fensters gleich,
drei Flocken ohne Seitwärtsbewegung, eine kleine Flamme mit festem Schein.
"""
from basis import B, GELB, GOLD, HAUT, ROT, WEISS, Bild

NAME = "weihnachtskarte"
TITEL = "Kind schreibt eine Weihnachtskarte"

WAND = (0, 0, 0)
TISCH = (41, 15, 0)                            # Holz dunkel, sonst leuchtet es orange
TISCH_Y = 7                                    # Tischplatte von oben: Zeilen 7 bis 15
PAPIER = (150, 140, 120)                       # große Fläche: gedämpft
TINTE = (0, 60, 255)
STIFT = {"b": (0, 200, 255), "g": GELB}        # blauer Stift zum Schreiben, gelber für den Stern
STERN, STERN_BLITZ = GOLD, (255, 255, 160)
UMSCHLAG, KLAPPE = (170, 0, 20), (255, 80, 80)
ANSCHRIFT = (230, 220, 190)
MARKE_RAND, MARKE = WEISS, (0, 170, 0)
HAAR = (255, 200, 40)
AUGE = (0, 0, 0)
MUND = (255, 40, 60)
PULLI = (0, 150, 40)
KERZE, HALTER = (200, 0, 20), (160, 100, 0)
FLAMME, FLAMME_AUSSEN, SCHEIN = (255, 230, 90), (255, 110, 0), (84, 34, 8)
NACHT = (0, 5, 34)                             # Fensterglas: Nacht draußen
RAHMEN = (84, 76, 67)
SCHNEE = (140, 150, 190)

KX, KY, KB, KH = 18, 8, 28, 8                  # Karte: linke Kante, oberste Zeile, Breite, Höhe
MITTE = 32                                     # Mitte des Kindes
ARM_Y = TISCH_Y - 1                            # ab hier abwärts ist der Ärmel zu sehen
KERZE_X = 51                                   # Docht der Kerze
FENSTER_X = 3                                  # Fenster: Rahmen in den Spalten 3, 9 und 15
# Flocken: Spalte, Startzeile, Durchläufe je Runde (ganzzahlig: schließt ohne Sprung)
FLOCKEN = [(5, 1.0, 5), (12, 4.0, 4), (7, 6.5, 3)]
FALLHOEHE = 8

# Kringel: je Spalte "o" (obere Zeile), "u" (untere Zeile) oder Lücke zwischen zwei Wörtern
ZEILE1 = "ouuoouu ouuouuoo"
ZEILE2 = "uuoouuo ouu"
ZEILEN_X = KX + 2                              # hier beginnen beide Zeilen
ZEILEN_Y = (KY + 1, KY + 5)                    # obere Pixelzeile der beiden Schriftzeilen
ADRESSE1, ADRESSE2 = "ouuoouuouu", "ouuoou"
ADRESSE_X = KX + 5
ADRESSE_Y = (KY + 2, KY + 5)
# Stern 7×6 in der Reihenfolge, in der das Kind ihn malt (dx, dy): erst der Umriss, dann ausmalen
STERN_X, STERN_Y = KX + 19, KY + 1
STERN_PIXEL = [(3, 0), (4, 1), (5, 2), (6, 2), (5, 3), (5, 4), (6, 5), (5, 5), (4, 4), (3, 3),
               (2, 4), (1, 5), (0, 5), (1, 4), (1, 3), (0, 2), (1, 2), (2, 1),
               (3, 1), (2, 2), (3, 2), (4, 2), (4, 3), (2, 3)]
MARKE_X, MARKE_Y = KX + KB - 7, KY + 1         # Briefmarke 5×4 oben rechts

KOPF = ["..hhhhh..",
        ".hhhhhhh.",
        "shfffffhs",
        "zhfffffhz",
        "z.fffff.z"]
RUMPF = ["..ppppp..",
         "ppppppppp"]
RUHE_L, RUHE_R = (MITTE - 8, 4), (MITTE + 6, 4)     # Faust in Ruhe: links oder rechts neben der Schulter
SCHUB = 16                                     # so viele Bilder dauert ein Schub über den Tisch
NEU_NACH = 10                                  # so viele Bilder nach dem Brief setzt sich die neue Karte in Bewegung
WENDEN = [6, 4, 2, 2, 4, 6]                    # Höhe des Umschlags beim Umdrehen
FLACKERN = [0, 0, 0, 1, 1, 0, 0, 0, 0, -1, -1, 0, 0, 0, 2, 0, 0]   # 17 Bilder: 255 = 15 Durchläufe


def weich(a):
    """Sanft anfahren und abbremsen (0 … 1)."""
    a = max(0.0, min(1.0, a))
    return a * a * (3 - 2 * a)


def drehbuch():
    """Die Hand je Bild – (fx, fy, ding): linke obere Ecke der Faust und was sie hält ("b"/"g" Stift,
    "m" Marke, "M" Marke beim Andrücken, "" nichts), None = Hand unter dem Tisch –, die Zeitpunkte
    des Ablaufs und die Bilder, in denen sich der Kopf zur Hand neigt."""
    hand, t = [(*RUHE_L, "b")], {}
    malt = set()                                                     # in diesen Bildern folgt der Kopf der Hand

    def bleiben(n):
        hand.extend([hand[-1]] * n)

    def gehen(fx, fy, n, ding=None):
        x0, y0, alt = hand[-1]
        for k in range(1, n + 1):
            hand.append((round(x0 + (fx - x0) * k / n), round(y0 + (fy - y0) * k / n),
                         alt if ding is None else ding))

    def holen(ding, ort):
        """Die Hand taucht unter den Tisch und kommt mit etwas anderem wieder herauf."""
        x0, y0, alt = hand[-1]
        hand.extend([(x0, y0 + 1, alt), None, None, (ort[0], ort[1] + 1, ding), (*ort, ding)])

    def schreiben(x, y, muster, kopf=True):
        """Zwei Bilder je Spalte; die Spitze steht in der Zeile des Kringels, in der Lücke darüber."""
        for k, c in enumerate(muster):
            sy = y + {"o": 0, "u": 1, " ": -1}[c]
            if kopf:
                malt.update((len(hand), len(hand) + 1))
            hand.extend([(x + k + 1, sy - 3, hand[-1][2])] * 2)

    bleiben(5)
    t["z1"] = len(hand)
    schreiben(ZEILEN_X, ZEILEN_Y[0], ZEILE1)
    gehen(ZEILEN_X + 1, ZEILEN_Y[1] - 3, 4)
    t["z2"] = len(hand)
    schreiben(ZEILEN_X, ZEILEN_Y[1], ZEILE2)
    gehen(*RUHE_L, 4)
    holen("g", RUHE_L)                                               # gelben Stift holen
    gehen(STERN_X + 4, STERN_Y - 3, 5)
    t["stern"] = len(hand)
    for sx, sy in STERN_PIXEL:                                       # ein Pixel je Bild
        malt.add(len(hand))
        hand.append((STERN_X + sx + 1, STERN_Y + sy - 3, "g"))
    t["fertig"] = len(hand)                                          # Stern blitzt, Kind freut sich
    gehen(*RUHE_R, 3)
    bleiben(7)
    t["umschlag"] = len(hand)                                        # Umschlag schiebt sich von rechts über die Karte
    bleiben(4)
    holen("b", RUHE_L)                                               # wieder den blauen Stift
    bleiben(t["umschlag"] + SCHUB + 8 - len(hand))                   # die Klappe ist noch acht Bilder zu sehen
    t["wenden"] = len(hand)
    bleiben(len(WENDEN) + 2)
    gehen(ADRESSE_X + 1, ADRESSE_Y[0] - 3, 2)
    t["a1"] = len(hand)
    schreiben(ADRESSE_X, ADRESSE_Y[0], ADRESSE1, kopf=False)
    gehen(ADRESSE_X + 1, ADRESSE_Y[1] - 3 + 1, 3)
    t["a2"] = len(hand)
    schreiben(ADRESSE_X, ADRESSE_Y[1], ADRESSE2, kopf=False)
    gehen(*RUHE_L, 3)
    holen("m", (MITTE + 5, 2))                                       # Marke holen …
    gehen(MITTE + 5, 0, 1)
    t["lecken"] = len(hand)
    bleiben(8)                                                       # … anlecken …
    gehen(MARKE_X + 1, MARKE_Y - 2, 5)                               # … und aufkleben
    hand.extend([(MARKE_X + 1, MARKE_Y - 1, "M")] * 3)               # die Faust drückt sie an
    t["klebt"] = len(hand)
    hand.append((MARKE_X + 1, MARKE_Y - 2, ""))
    gehen(*RUHE_R, 3)
    bleiben(9)
    gehen(MITTE + 1, KY + 2, 2)                                      # Hand auf den Brief …
    t["weg"] = len(hand)
    for k in range(1, 5):                                            # … und nach rechts schieben
        hand.append((MITTE + 1 + schub(k), KY + 2, ""))
    gehen(*RUHE_R, 3)
    bleiben(2)
    holen("b", RUHE_L)
    bleiben(255 - len(hand))
    assert len(hand) == 255, len(hand)
    return hand, t, malt


def schub(k):
    """Weg eines Schubs nach k Bildern: von der Tischmitte bis über den rechten Rand."""
    return round((B - KX) * weich(k / SCHUB))


def kringel(bild, x, y, muster, n, farbe):
    """Die ersten n Spalten einer Kringelzeile."""
    for k, c in enumerate(muster[:max(0, n)]):
        if c != " ":
            bild.setze(x + k, y + (c == "u"), farbe)


def fenster(bild, f):
    for k in (0, 6, 12):
        bild.rechteck(FENSTER_X + k, 0, 1, TISCH_Y, RAHMEN)
    for k in (1, 7):
        bild.rechteck(FENSTER_X + k, 0, 5, 5, NACHT)
        bild.rechteck(FENSTER_X + k, 5, 5, 1, SCHNEE)                # Schnee auf dem Sims
        bild.rechteck(FENSTER_X + k, 6, 5, 1, RAHMEN)
    for x, start, runden in FLOCKEN:
        y = int((start + f * runden * FALLHOEHE / 255) % FALLHOEHE)
        if y < 5:
            bild.setze(x, y, SCHNEE)


def kerze(bild, f):
    x = KERZE_X
    bild.rechteck(x - 1, 3, 3, 4, KERZE)
    bild.rechteck(x - 2, TISCH_Y, 5, 1, HALTER)
    z = FLACKERN[f % len(FLACKERN)]
    for dx in (-1, 1):                                               # Schein auf der Wand
        bild.rechteck(x + dx, 0, 1, 3, SCHEIN)
        bild.setze(x + 2 * dx, 1, SCHEIN)
    bild.setze(x, 2, FLAMME)
    if z == 2:                                                       # duckt sich kurz
        bild.setze(x, 1, FLAMME_AUSSEN)
    else:
        bild.rechteck(x - 1, 1, 3, 1, FLAMME_AUSSEN)
        bild.setze(x, 1, FLAMME)
        bild.setze(x + z, 0, FLAMME_AUSSEN)


def kind(bild, dx, lacht, blinzelt, zunge):
    """Kopf (dx: neigt sich zur Hand) und Pulli; die Brust lehnt an der Tischkante."""
    bild.figur(MITTE - 4 + dx, 0, KOPF, {"h": HAAR, "f": HAUT, "z": HAAR, "s": ROT})
    bild.figur(MITTE - 4, 5, RUMPF, {"p": PULLI})
    bild.rechteck(MITTE - 5, TISCH_Y, 11, 1, PULLI)
    if not blinzelt:
        bild.setze(MITTE - 1 + dx, 3, AUGE)
        bild.setze(MITTE + 1 + dx, 3, AUGE)
    if lacht:
        bild.setze(MITTE + dx, 4, MUND)
    if zunge:
        bild.setze(MITTE + 3, 4, MUND)


def hand(bild, fx, fy, ding):
    """Faust 3×2, der Ärmel hinauf zur Tischkante, der Ellbogen seitlich am Körper; Stift oder Marke
    hängen links unten an der Faust."""
    bild.rechteck(fx, ARM_Y, 3, max(0, fy - ARM_Y), PULLI)
    if fx < MITTE - 5:
        bild.rechteck(fx, ARM_Y, MITTE - 5 - fx, 2, PULLI)
    if fx + 2 > MITTE + 5:
        bild.rechteck(MITTE + 6, ARM_Y, fx - MITTE - 3, 2, PULLI)
    if ding in ("m", "M"):
        briefmarke(bild, fx - 1, fy + (2 if ding == "m" else 1))
    elif ding:
        bild.setze(fx - 1, fy + 3, STIFT[ding])
        bild.setze(fx, fy + 2, STIFT[ding])
    bild.rechteck(fx, fy, 3, 2, HAUT)


def karte(bild, x, n1, n2, n_stern, blitz):
    bild.rechteck(x, KY, KB, KH, PAPIER)
    dx = x - KX
    kringel(bild, ZEILEN_X + dx, ZEILEN_Y[0], ZEILE1, n1, TINTE)
    kringel(bild, ZEILEN_X + dx, ZEILEN_Y[1], ZEILE2, n2, TINTE)
    for sx, sy in STERN_PIXEL[:max(0, n_stern)]:
        bild.setze(STERN_X + dx + sx, STERN_Y + sy, STERN_BLITZ if blitz else STERN)
    if blitz:                                                        # zwei Funken neben den Zacken
        bild.setze(STERN_X + dx - 1, STERN_Y, STERN_BLITZ)
        bild.setze(STERN_X + dx + 7, STERN_Y, STERN_BLITZ)


def umschlag_hinten(bild, x):
    bild.rechteck(x, KY, KB, KH, UMSCHLAG)
    for k in range(KB // 2):                                         # Klappe: Stufen von zwei Spalten
        y = KY + min(5, k // 2)
        bild.setze(x + k, y, KLAPPE)
        bild.setze(x + KB - 1 - k, y, KLAPPE)


def umschlag_vorn(bild, x, n1, n2, marke):
    bild.rechteck(x, KY, KB, KH, UMSCHLAG)
    dx = x - KX
    kringel(bild, ADRESSE_X + dx, ADRESSE_Y[0], ADRESSE1, n1, ANSCHRIFT)
    kringel(bild, ADRESSE_X + dx, ADRESSE_Y[1], ADRESSE2, n2, ANSCHRIFT)
    if marke:
        briefmarke(bild, MARKE_X + dx, MARKE_Y)


def briefmarke(bild, x, y):
    bild.rechteck(x, y, 5, 4, MARKE_RAND)
    bild.rechteck(x + 1, y + 1, 3, 2, MARKE)


def bilder():
    liste = []
    haende, t, malt = drehbuch()
    for f in range(255):
        bild = Bild(WAND)
        fenster(bild, f)
        bild.rechteck(0, TISCH_Y, B, 16 - TISCH_Y, TISCH)
        kerze(bild, f)
        h = haende[f]
        dx = 0                                                       # der Kopf folgt der schreibenden Hand …
        if f in malt:
            dx = -1 if h[0] < MITTE - 6 else (1 if h[0] > MITTE + 4 else 0)
        elif 2 <= f - t["umschlag"] < SCHUB - 3 or 2 <= f - t["weg"] < 9:
            dx = 1                                                   # … schaut dem Umschlag entgegen und dem Brief nach …
        elif 3 <= f - t["weg"] - NEU_NACH < SCHUB - 3:
            dx = -1                                                  # … und der neuen Karte entgegen
        lacht = t["fertig"] + 2 <= f < t["umschlag"] + 8 or t["klebt"] + 2 <= f < t["weg"]
        zunge = (f - t["lecken"]) in (1, 2, 5, 6)
        kind(bild, dx, lacht, f % 64 in (30, 31), zunge)
        if f < t["umschlag"]:                                        # Karte schreiben
            n1 = (f - t["z1"]) // 2 + 1 if f >= t["z1"] else 0
            n2 = (f - t["z2"]) // 2 + 1 if f >= t["z2"] else 0
            blitz = 0 <= f - t["fertig"] < 8 and (f - t["fertig"]) % 4 < 2
            karte(bild, KX, n1, n2, f - t["stern"] + 1, blitz)
        elif f < t["wenden"]:                                        # Umschlag schiebt sich über die Karte
            karte(bild, KX, 99, 99, 99, False)
            umschlag_hinten(bild, B - schub(f - t["umschlag"] + 1))
        elif f < t["wenden"] + len(WENDEN):                          # umdrehen
            hoch = WENDEN[f - t["wenden"]]
            bild.rechteck(KX, KY + (KH - hoch) // 2, KB, hoch, UMSCHLAG)
        elif f < t["weg"]:                                           # Anschrift und Marke
            n1 = (f - t["a1"]) // 2 + 1 if f >= t["a1"] else 0
            n2 = (f - t["a2"]) // 2 + 1 if f >= t["a2"] else 0
            umschlag_vorn(bild, KX, n1, n2, f >= t["klebt"])
        else:                                                        # Brief hinaus, neue Karte herein
            umschlag_vorn(bild, KX + schub(f - t["weg"] + 1), 99, 99, True)
            karte(bild, KX - (B - KX) + schub(f - t["weg"] + 1 - NEU_NACH), 0, 0, 0, False)
        if h:
            hand(bild, *h)
        liste.append(bild)
    return liste
