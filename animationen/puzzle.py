"""Puzzle zwischen den Jahren: Blick von oben auf den Wohnzimmertisch. Links sitzen Vater (blau,
graue Haare) und Mutter (lila, rote Haare), rechts die Tochter (pink, blond); von oben sieht man
Schultern, Hinterkopf und vorn das Gesicht. Teil für Teil entsteht auf dem Tisch ein bunter
Winterwald – Tanne, rotes Haus mit Schneedach und gelbem Fenster, Mond, Schnee. Die Hände holen
die Teile von den Häufchen vor sich und legen sie ein. Daneben schläft die Katze in der blauen
Puzzleschachtel. Am Ende fehlt genau ein Teil, das mit dem Fenster: Alle suchen, die Köpfe drehen
sich nach allen Seiten, die Eltern tasten den Tisch ab, und im Loch erscheint ein Fragezeichen aus
Pünktchen. Da wacht die Katze auf, steht auf – das Teil klebt an ihrem Bauch, rutscht ein Stück mit
und fällt ab – und springt aus der Schachtel. Die Tochter greift es und legt es ein: Jubel, alle
winken, das Fenster leuchtet. Dann schiebt die Mutter das Puzzle spaltenweise wieder auf die
Häufchen, die Katze rollt sich in der Schachtel zusammen, und alles beginnt von vorn – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum sind im Puzzlebild je zwei Nachbarspalten gleich,
Tisch und Schachtel sind einfarbig (ohne Rand und ohne Puzzlematte, das sparte 5 KB), die Köpfe
liegen vor den Schultern statt darauf (gleiche Schulterspalten), die Arme gehen erst kurz schräg
und dann waagerecht, die Häufchen sind übereinandergestapelt, und die Katze ist ein schlichtes
Knäuel mit Ohren und weißer Schwanzspitze. Tisch und Katzenfell sind sehr dunkles Braun (leuchtet
sonst orange); die Katze liegt darum auf der blauen Schachtel und nicht auf dem Holz.
"""
import math

from basis import HAUT, Bild

NAME = "puzzle"
TITEL = "Das letzte Puzzleteil"
MODELL = "Opus 5.5 hoch"

TISCH = (33, 11, 0)                            # Holz von oben, sehr dunkel
SCHACHTEL = (0, 28, 90)                        # Puzzleschachtel (ohne Rand: der kostet 3,6 KB)
FELL = (49, 19, 0)                             # Katze: sehr dunkles Braun (wie HELLBRAUN)
FELL_WEISS = (190, 190, 200)
OHR = (120, 40, 60)
KATZENAUGE = (120, 255, 0)
AUGE = (0, 0, 0)
FUNKE = (255, 230, 120)
FRAGE = (255, 255, 255)

# Puzzlebild 16×12 (vier mal drei Teile zu je 4×4); die Spalten sind paarweise gleich, das
# halbiert ihren Preis: Tanne, rotes Haus mit Schneedach und gelbem Fenster, Mond, Schnee
BILD = [
    "HHHHHHHHHHHHMMHH",
    "HHHHHHHHHHHHMMHH",
    "HHggHHHHHHHHHHHH",
    "HHggHHHHddddHHHH",
    "ggggggddddddddHH",
    "ggggggrrrrrrrrgg",
    "ggggggrryyrrrrgg",
    "ggggggrryyrrrrgg",
    "HHssHHrrrrrrrrss",
    "SSSSSSSSSSSSSSSS",
    "SSSSSSSSSSSSSSSS",
    "SSSSSSSSSSSSSSSS",
]
FARBE = {"H": (0, 35, 110), "M": (240, 220, 90), "g": (0, 150, 40), "d": (210, 220, 250),
         "r": (200, 0, 0), "y": (255, 200, 0), "s": (60, 25, 5),
         "S": (110, 120, 170)}
FENSTER_HELL = (255, 255, 170)
PX, PY = 17, 2                                 # linke obere Ecke des Puzzles
SPALTEN, ZEILEN = 4, 3
LOCH = (2, 1)                                  # das letzte Teil: Dach und Fenster
BOX_X, BOX_Y, BOX_B, BOX_H = 37, 6, 12, 10     # Schachtel (bis zur Unterkante des Bildes)
TEIL_BOX = (42, 10)                            # dort liegt das letzte Teil unter der Katze

# ── Personen ───────────────────────────────────────────────────────
# Schultern (x, y, b, h), Kopf (x, y), Haar, Pulli, Arm-Ansatz, Hand in Ruhe, Blick in Ruhe
VATER = dict(schulter=(0, 0, 3, 7), kopf=(3, 1), haar=(100, 100, 115), pulli=(0, 70, 255),
             ansatz=(3, 6), ruhe=(8, 6), blick="r")
MUTTER = dict(schulter=(0, 9, 3, 7), kopf=(3, 10), haar=(160, 52, 0), pulli=(170, 0, 255),
              ansatz=(3, 9), ruhe=(8, 9), blick="r")
KIND = dict(schulter=(61, 4, 3, 8), kopf=(56, 6), haar=(255, 200, 40), pulli=(255, 0, 160),
            ansatz=(60, 11), ruhe=(54, 11), blick="l")
LEUTE = {"v": VATER, "m": MUTTER, "k": KIND}

# Kopf von oben, Blick nach rechts: hinten Haar, vorn Gesicht mit zwei Augen
KOPF_R = ["hhhh.", "hhhsa", "hhhss", "hhhsa", "hhhh."]


def drehen(zeilen):
    """Sprite um 90° gegen den Uhrzeiger (rechts → oben)."""
    n = len(zeilen)
    return ["".join(zeilen[c][n - 1 - r] for c in range(n)) for r in range(n)]


KOPF = {"r": KOPF_R}
KOPF["o"] = drehen(KOPF["r"])
KOPF["l"] = drehen(KOPF["o"])
KOPF["u"] = drehen(KOPF["l"])

# Häufchen loser Teile (2×2, in der Farbe ihres Bildes)
HAUFEN_L = [((11, 8), "r"), ((11, 6), "g"), ((11, 10), "S")]
HAUFEN_K = [((51, 12), "r")]
HAUFEN_PUNKT = {"v": (12, 7), "m": (12, 9), "k": (52, 12)}      # dorthin greift die Hand

# ── Ablauf ─────────────────────────────────────────────────────────
TAKT = 8                                       # alle acht Bilder greift jemand zu
GREIF, TRAG, ZURUECK = 4, 8, 5                 # Hand zum Häufchen, Teil zum Platz, Hand zurück
REIHE = [("v", (0, 0)), ("m", (0, 2)), ("k", (3, 0)), ("v", (0, 1)), ("m", (1, 2)),
         ("k", (3, 1)), ("v", (1, 0)), ("m", (2, 2)), ("k", (2, 0)), ("v", (1, 1)),
         ("m", (3, 2))]
LEGEN = [(wer, platz, 4 + i * TAKT) for i, (wer, platz) in enumerate(REIHE)]
FERTIG = LEGEN[-1][2] + GREIF + TRAG + ZURUECK   # alle Hände wieder in Ruhe
SUCHE = FERTIG + 2                             # Suche beginnt
WACH = SUCHE + 44                              # Katze wacht auf
STEHT = WACH + 10                              # steht auf
GEHT = STEHT + 6                               # geht nach links, das Teil klebt am Bauch
FAELLT = GEHT + 6                              # Teil fällt ab
SPRUNG = FAELLT + 2                            # springt hinaus nach oben
OBEN = SPRUNG + 8                              # sitzt oben auf dem Tisch
GREIFT = OBEN + 4                              # Tochter greift nach dem Teil
EINGELEGT = GREIFT + GREIF + TRAG              # Teil liegt im Loch
JUBEL_BIS = EINGELEGT + 26
ABBAU = JUBEL_BIS                              # Puzzle wird spaltenweise auseinandergeschoben
ABBAU_TAKT = 3
ZURUECK_KATZE = ABBAU + 8                      # Katze springt zurück in die Schachtel
LIEGT = ZURUECK_KATZE + 12                     # liegt wieder zusammengerollt
assert ABBAU + SPALTEN * ABBAU_TAKT <= 250 and LIEGT <= 250, (ABBAU, LIEGT)

# Katze (Kopf links): schläft eingerollt / wach / steht
KATZE_SCHLAEFT = ["e.e.....", "fffffff.", "ffffffff", "ffffffww"]     # Spalten 3–5 gleich
KATZE_WACH = ["e.e.....", "afafff..", "ffffffff", "ffffffww"]
KATZE_STEHT = ["e.e.......", "afafffffft", "ffffffff.w"]
KATZE_SITZT = ["e...e", "fafaf", "fffff", "fffff", "ffffw"]


def weich(s):
    s = max(0.0, min(1.0, s))
    return s * s * (3 - 2 * s)


def zwischen(a, b, s):
    s = weich(s)
    return (round(a[0] + (b[0] - a[0]) * s), round(a[1] + (b[1] - a[1]) * s))


def platz_xy(platz):
    return PX + 4 * platz[0], PY + 4 * platz[1]


def teil(bild, x0, y0, platz, hell=False):
    """Zeichnet das Teil `platz` mit linker oberer Ecke (x0, y0)."""
    for dy in range(4):
        for dx in range(4):
            c = BILD[4 * platz[1] + dy][4 * platz[0] + dx]
            farbe = FENSTER_HELL if (hell and c == "y") else FARBE[c]
            bild.setze(x0 + dx, y0 + dy, farbe)


def arm(bild, wer, hand):
    p = LEUTE[wer]
    ax, ay = p["ansatz"]
    if wer == "k" and hand[1] < 8:
        ax, ay = 60, 5
    hx, hy = hand
    schritte = min(abs(hy - ay), abs(hx - ax))                       # erst schräg vom Körper weg,
    sx = 1 if hx > ax else -1                                        # dann waagerecht (billig)
    sy = 1 if hy > ay else -1
    for i in range(schritte + 1):
        bild.setze(ax + sx * i, ay + sy * i, p["pulli"])
    bild.linie(ax + sx * schritte, hy, hx, hy, p["pulli"])
    bild.setze(hx, hy, HAUT)


def kopf(bild, wer, blick, dy=0):
    p = LEUTE[wer]
    x, y = p["kopf"]
    bild.figur(x, y + dy, KOPF[blick], {"h": p["haar"], "s": HAUT, "a": AUGE})


def blick_suche(wer, f):
    """Blickrichtung beim Suchen: jeder in seinem eigenen Takt."""
    folge = {"v": "roruro", "m": "rurorl", "k": "louloo"}[wer]
    takt = {"v": 7, "m": 9, "k": 8}[wer]
    return folge[(f - SUCHE) // takt % len(folge)]


def tasten(wer, f):
    """Hand tastet beim Suchen über den Tisch (eine Folge von Stellen)."""
    stellen = {"v": [(8, 6), (14, 6), (10, 6), (15, 6), (11, 6)],     # in der Zeile des Arms: billig
               "m": [(8, 9), (13, 9), (15, 9), (9, 9), (12, 9)]}[wer]
    t = (f - SUCHE - 8) / {"v": 6, "m": 7}[wer]
    i = int(t)
    a, b = stellen[i % len(stellen)], stellen[(i + 1) % len(stellen)]
    return zwischen(a, b, t - i)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(TISCH)

        # gelegte Teile (direkt auf dem Tisch: eine Matte kostete 1,8 KB)
        gelegt = {platz for _, platz, t0 in LEGEN if f >= t0 + GREIF + TRAG}
        if f >= EINGELEGT:
            gelegt.add(LOCH)
        if f >= ABBAU:                                               # spaltenweise von rechts zurück
            weg = (f - ABBAU) // ABBAU_TAKT + 1
            gelegt = {p for p in gelegt if p[0] < SPALTEN - weg}
        jubel = EINGELEGT <= f < JUBEL_BIS
        for platz in gelegt:
            teil(bild, *platz_xy(platz), platz, hell=jubel and f // 3 % 2 == 0)

        # Häufchen (schrumpfen beim Legen, wachsen beim Abbau)
        for haufen, leute in ((HAUFEN_L, "vm"), (HAUFEN_K, "k")):
            gesamt = sum(1 for w, _, _ in LEGEN if w in leute)
            rest = gesamt - sum(1 for w, _, t0 in LEGEN if w in leute and f >= t0 + GREIF)
            if f >= ABBAU:
                rest = round(gesamt * min(1, (f - ABBAU + 1) / (SPALTEN * ABBAU_TAKT)))
            n = math.ceil(rest * len(haufen) / gesamt)
            for (x, y), c in haufen[:n]:
                bild.rechteck(x, y, 2, 2, FARBE[c])

        # Schachtel, letztes Teil, Katze
        bild.rechteck(BOX_X, BOX_Y, BOX_B, BOX_H, SCHACHTEL)
        katze = {"f": FELL, "w": FELL_WEISS, "e": OHR, "a": KATZENAUGE, "t": FELL}
        tx, ty = TEIL_BOX
        if GEHT <= f < FAELLT:                                       # klebt am Bauch und rutscht mit
            tx -= (f - GEHT) // 2
        elif FAELLT <= f:
            tx -= (FAELLT - GEHT) // 2
        if f < GREIFT + GREIF and f >= STEHT:
            teil(bild, tx, ty, LOCH)
        if f < WACH or f >= LIEGT:                                   # schläft, atmet
            atem = f // 10 % 2
            bild.figur(BOX_X + 2, BOX_Y + 2 - atem, KATZE_SCHLAEFT[:1], katze)
            bild.figur(BOX_X + 2, BOX_Y + 3, KATZE_SCHLAEFT[1:], katze)
        elif f < STEHT:                                              # wacht auf, Ohren zucken
            sprite = KATZE_WACH if f >= WACH + 4 else KATZE_SCHLAEFT
            bild.figur(BOX_X + 2, BOX_Y + 2 - (f // 2 % 2 if f < WACH + 6 else 0), sprite[:1], katze)
            bild.figur(BOX_X + 2, BOX_Y + 3, sprite[1:], katze)
        elif f < SPRUNG:                                             # steht und geht ein Stück
            dx = -min(f - GEHT, 4) // 2 if f >= GEHT else 0
            bild.figur(BOX_X + 1 + dx, BOX_Y + 3, KATZE_STEHT, katze)
        elif f < OBEN:                                               # springt nach oben hinaus
            y = round(BOX_Y + 3 - (f - SPRUNG + 1) * (BOX_Y + 3) / (OBEN - SPRUNG))
            bild.figur(BOX_X - 1, y, KATZE_STEHT, katze)
        elif f < ZURUECK_KATZE:                                      # sitzt oben und schaut zu
            bild.figur(BOX_X + 3, 0, KATZE_SITZT, {**katze, "t": FELL if f // 6 % 2 else None,
                                                   "w": FELL_WEISS})
        else:                                                        # springt zurück und rollt sich ein
            y = round((f - ZURUECK_KATZE) * (BOX_Y + 3) / (LIEGT - ZURUECK_KATZE))
            bild.figur(BOX_X + 1, y, KATZE_STEHT, katze)

        # Personen: Schultern, Arme, Köpfe
        haende = {}
        for wer, platz, t0 in LEGEN:
            t = f - t0
            ziel = platz_xy(platz)
            griff = (ziel[0] + (3 if wer == "k" else 0), ziel[1] + 1)
            if 0 <= t < GREIF:
                haende[wer] = (zwischen(LEUTE[wer]["ruhe"], HAUFEN_PUNKT[wer], (t + 1) / GREIF), None)
            elif GREIF <= t < GREIF + TRAG:
                h = zwischen(HAUFEN_PUNKT[wer], griff, (t - GREIF + 1) / TRAG)
                haende[wer] = (h, (h[0] - griff[0] + ziel[0], h[1] - griff[1] + ziel[1], platz))
            elif GREIF + TRAG <= t < GREIF + TRAG + ZURUECK:
                haende[wer] = (zwischen(griff, LEUTE[wer]["ruhe"], (t - GREIF - TRAG + 1) / ZURUECK), None)
        suche = SUCHE <= f < GREIFT
        if SUCHE + 8 <= f < WACH:                                    # Eltern tasten den Tisch ab
            for wer in "vm":
                haende[wer] = (tasten(wer, f), None)
        t = f - GREIFT                                               # Tochter holt das letzte Teil
        ziel = platz_xy(LOCH)
        griff = (ziel[0] + 3, ziel[1] + 1)
        von = (tx + 3, ty + 1)
        if 0 <= t < GREIF:
            haende["k"] = (zwischen(KIND["ruhe"], von, (t + 1) / GREIF), None)
        elif GREIF <= t < GREIF + TRAG:
            h = zwischen(von, griff, (t - GREIF + 1) / TRAG)
            haende["k"] = (h, (h[0] - 3, h[1] - 1, LOCH))
        elif GREIF + TRAG <= t < GREIF + TRAG + ZURUECK:
            haende["k"] = (zwischen(griff, KIND["ruhe"], (t - GREIF - TRAG + 1) / ZURUECK), None)
        if ABBAU <= f < ABBAU + SPALTEN * ABBAU_TAKT:                # Mutter schiebt zusammen
            spalte = SPALTEN - 1 - (f - ABBAU) // ABBAU_TAKT
            haende["m"] = ((PX + 4 * spalte + 2, PY + 6 + (f % 3) - 1), None)

        for wer, p in LEUTE.items():
            bild.rechteck(*p["schulter"], p["pulli"])
        for wer, p in LEUTE.items():
            x, y = p["kopf"]
            hoch = f // 3 % 2
            if jubel and wer == "k":                                 # Tochter winkt mit beiden Armen
                for dy in (-2 - hoch, 6 + hoch):
                    hand = (x + 2 - (3 + hoch), y + dy)
                    bild.linie(x + 3, y + (0 if dy < 0 else 4), hand[0], hand[1], p["pulli"])
                    bild.setze(*hand, HAUT)
                continue
            if jubel:                                                # Eltern winken mit dem äußeren Arm
                aussen = (y - 1) if wer == "v" else (y + 5)
                hand = (x + 6 + hoch, aussen)
                bild.linie(x + 4, y + (0 if wer == "v" else 4), hand[0], hand[1], p["pulli"])
                bild.setze(*hand, HAUT)
            hand, getragen = haende.get(wer, (p["ruhe"], None))
            arm(bild, wer, hand)
            if getragen:
                teil(bild, getragen[0], getragen[1], getragen[2])
                bild.setze(hand[0], hand[1], HAUT)
        for wer, p in LEUTE.items():
            blick = p["blick"]
            if suche:
                blick = blick_suche(wer, f)
            if wer == "k" and STEHT + 6 <= f < GREIFT:
                blick = "l" if f >= FAELLT else "o"
            kopf(bild, wer, blick, (f // 3 % 2) if jubel else 0)

        # Fragezeichen aus Pünktchen im Loch
        if SUCHE + 6 <= f < GREIFT + GREIF:
            x, y = platz_xy(LOCH)
            punkte = [(1, -1), (2, -1), (3, 0), (2, 1), (1, 2), (1, 4)]
            n = min(len(punkte), (f - SUCHE - 6) // 2 + 1)
            if f < STEHT or f // 4 % 2:
                for dx, dy in punkte[:n]:
                    bild.setze(x + dx, y + dy, FRAGE)

        # Funkeln: Teil entdeckt, Puzzle fertig
        if FAELLT <= f < GREIFT:
            for dx, dy in ((-1, -1), (4, -1), (-1, 4), (4, 4))[f // 2 % 4:][:1]:
                bild.setze(tx + dx, ty + dy, FUNKE)
        if jubel:
            for k in range(2):
                x = PX - 1 + (k * 9 + f) % (4 * SPALTEN + 2)
                bild.setze(x, PY - 1 if k % 2 else PY + 4 * ZEILEN, FUNKE)
        liste.append(bild)
    return liste
