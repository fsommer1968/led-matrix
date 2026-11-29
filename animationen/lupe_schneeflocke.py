"""Lupe und Schneeflocke: Ein Kind mit roter Mütze streckt abends im Schnee den dunkelblauen
Fäustling aus, eine Flocke schwebt herab und landet darauf. Es hält die große Lupe mit goldenem
Rand davor – der Blick zoomt hinein, im Lupenkreis wird die Flocke zu einem großen
sechsstrahligen Eiskristall, der funkelt; das Kind staunt mit rundem Mund. Dann schmilzt der
Kristall zu einem Wassertropfen, der Blick zoomt zurück, der Tropfen versickert, und schon
schwebt die nächste Flocke heran. Kein Text – 255 Bilder.

0–22     die Flocke schwebt auf den Fäustling (sie fällt schon seit Bild 226 der Vorrunde)
22–36    sie liegt darauf, das Kind schaut
36–58    durch die Lupe: der Blick zoomt viermal hinein, die Flocke wächst zum Kristall
58–170   der Kristall funkelt, das Kind staunt (Mund rund)
170–200  er schmilzt: die Arme ziehen sich zurück, ein Tropfen bleibt
200–212  der Tropfen glänzt
212–228  der Blick zoomt zurück, auf dem Fäustling liegt ein winziger Tropfen (versickert bis 240)
226–255  die nächste Flocke schwebt herab – geht nahtlos in Bild 0 über

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum Himmel und Schnee als waagerechte Bänder, zwei Sterne, drei leise
Flocken ohne Pendeln, eine Tanne, kein Mond, Glas ohne Tönung; der Kristall ist links-rechts
spiegelgleich um die Lupenmitte, das Funkeln wandert in ruhigem Takt von Spitze zu Spitze, und nur
das Zoomen (22 und 16 Bilder) zeichnet die Lupe ganz neu.
"""
import math

from basis import B, HAUT, NACHTBLAU, ROT, WEISS, Bild, dimmen

NAME = "lupe_schneeflocke"
TITEL = "Schneeflocke unter der Lupe"
MODELL = "Opus 5.5 hoch"

KANTE = (215, 225, 250)                        # Oberkante des Schnees
KOERPER = (90, 102, 155)                       # Schnee darunter, gedämpft
FLOCKE = (95, 105, 150)                        # leise Flocken im Hintergrund
ARM = (150, 170, 230)                          # Arme der fallenden Flocke
STERN = (255, 240, 200)
STERNE = [(6, 2, 0, 32), (44, 1, 11, 40)]                           # x, y, Phase, Periode
TANNE = (0, 95, 35)
STAMM = (33, 18, 7)

FAEUSTLING = (10, 35, 150)                     # dunkelblau, aber vor dem Nachthimmel noch sichtbar
JACKE = (0, 170, 80)
GLAS = NACHTBLAU                               # Himmel durch das Lupenglas (ohne Tönung: spart Speicher)
RAND = (255, 180, 0)                           # goldener Lupenrand
GRIFF = (150, 0, 20)
KRISTALL = (150, 210, 255)                     # Arme hellblau, Spitzen und Mitte weiß
AST = (0, 200, 255)
TROPFEN = (0, 170, 255)
FUNKE = (255, 220, 60)

FARBEN = {"p": WEISS, "m": ROT, "w": WEISS, "h": HAUT, "a": (50, 25, 10), "o": (110, 0, 10),
          "s": (255, 200, 0), "j": JACKE, "k": FAEUSTLING, "b": (60, 64, 110), "g": GRIFF}

# Kind von der Seite (Blick nach rechts zur Lupe), linke Spalte bei KIND_X
KOPF = ["...pp...",
        "..mmmm..",
        ".mmmmmm.",
        ".wwwwww.",
        "..hhhah.",
        "..hhhhhh",
        "..hhhhh.",
        "..sssss."]
KOPF_ZU = KOPF[:4] + ["..hhhhh."] + KOPF[5:]                         # blinzelt
KOPF_OH = KOPF[:6] + ["..hhhho."] + KOPF[7:]                         # staunt: Mund rund
KOPF_OH_ZU = KOPF_ZU[:6] + ["..hhhho."] + KOPF[7:]
RUMPF = [".jjjjjjjjjj..",                      # der rechte Arm reicht schräg hinauf zum Fäustling
         ".jjjjjjk.....",                      # die linke Hand hält den Lupengriff
         "..bb.bbkgggggg",
         "..bb.bb......."]
KIND_X, OBEN = 17, 2                           # Kind: Spalten 17–30, Zeilen 2–13

# Fäustling am Ende des Arms (Spalten 30–32, Zeilen 8–9) hinter dem Glas, die Flocke landet darauf
FLOCKE_X, FLOCKE_Y = 31, 7
LUPE_X, LUPE_Y = 35, 7                         # Mitte der Lupe
INNEN, AUSSEN = 5.6, 6.6                       # Glas bis INNEN, Goldrand bis AUSSEN
ZOOM = 4                                       # Vergrößerung der Lupe

# Kristall: rechte obere Viertel (dx ≥ 0, dy ≤ 0) mit Stufe (wann der Punkt beim Wachsen
# erscheint) und Art; wird links-rechts und oben-unten gespiegelt → sechs Arme
VIERTEL = [((0, 0), 0, "w"), ((1, 0), 1, "k"),
           ((0, -1), 1, "k"), ((0, -2), 2, "k"), ((0, -3), 3, "k"), ((0, -4), 4, "k"), ((0, -5), 5, "w"),
           ((1, -4), 5, "a"),                                        # Gabel am senkrechten Arm
           ((2, -1), 2, "k"), ((3, -1), 3, "k"), ((4, -2), 4, "w")]  # schräger Arm (etwa 30°)
KRISTALL_PUNKTE = {}
for (dx, dy), stufe, art in VIERTEL:
    for sx in (1, -1):
        for sy in (1, -1):
            KRISTALL_PUNKTE[(dx * sx, dy * sy)] = (stufe, art)
SPITZEN = [(0, -5), (4, -2), (4, 2), (0, 5), (-4, 2), (-4, -2)]      # im Uhrzeigersinn
TROPFEN_FORM = [((0, -2), "t"), ((-1, -1), "t"), ((0, -1), "t"), ((1, -1), "t"),
                ((-1, 0), "w"), ((0, 0), "t"), ((1, 0), "t"), ((0, 1), "t")]

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
FAELLT, LANDET = 226, 22                       # Flocke fällt ab 226 (über die Naht) bis 22
HINEIN, NAH, SCHMILZT, TROPFEN_DA, ZURUECK, FERN, VERSICKERT = 36, 58, 170, 200, 212, 228, 240
FUNKELN = [(-7, -6), (8, -4), (9, 3), (7, -7)]                       # um die Lupe, im Wechsel
# leise Flocken (senkrecht, ohne Pendeln): Spalte, Fallen in Fünfzehntel-Zeilen je Bild
# (ganze Umläufe in 255 Bildern), Phase
LEISE = [(10, 6, 8), (45, 5, 11), (57, 4, 14)]


def weich(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def tanne(bild, x, hoehe):
    """Schlanke Tanne mit Schneehaube, Fuß auf Zeile 13."""
    for k in range(hoehe - 1):
        halb = min(2, (k + 1) // 3)
        bild.rechteck(x - halb, 13 - hoehe + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, 12, STAMM)
    bild.setze(x, 13 - hoehe, KANTE)


def welt(x, y):
    """Was hinter der Lupe liegt (für die vergrößerte Ansicht): Arm, Fäustling, Himmel."""
    if 29.5 <= x < 32.5 and 7.5 <= y < 9.5:
        return FAEUSTLING
    if x < 29.5 and 8.5 <= y < 9.5:
        return JACKE
    return GLAS


def lupe(bild, s, kristall_stufe, tropfen, kraft=1.0):
    """Lupe mit Vergrößerung s (1 = Glas ohne Zoom). Vergrößert um die Flocke: der Punkt unter
    der Lupenmitte wandert mit wachsendem s von der Lupenmitte zur Flocke."""
    a = (s - 1) / (ZOOM - 1)
    mx = LUPE_X + (FLOCKE_X - LUPE_X) * a
    my = LUPE_Y + (FLOCKE_Y - LUPE_Y) * a
    for y in range(LUPE_Y - 7, LUPE_Y + 8):
        for x in range(LUPE_X - 7, LUPE_X + 8):
            d = math.hypot(x - LUPE_X, y - LUPE_Y)
            if d <= INNEN:
                if s == 1:
                    if bild.hole(x, y) == NACHTBLAU:
                        bild.setze(x, y, GLAS)
                else:
                    bild.setze(x, y, welt(mx + (x - LUPE_X) / s, my + (y - LUPE_Y) / s))
            elif d <= AUSSEN:
                bild.setze(x, y, RAND)
    # Flocke bzw. Kristall: liegt bei s an der Lupenmitte + (Flocke − mx) · s
    cx = round(LUPE_X + (FLOCKE_X - mx) * s)
    cy = round(LUPE_Y + (FLOCKE_Y - my) * s)
    if kristall_stufe is not None:
        for (dx, dy), (stufe, art) in KRISTALL_PUNKTE.items():
            if stufe <= kristall_stufe and math.hypot(cx + dx - LUPE_X, cy + dy - LUPE_Y) <= INNEN:
                farbe = WEISS if art == "w" else (AST if art == "a" else KRISTALL)
                bild.setze(cx + dx, cy + dy, dimmen(farbe, kraft))
    if tropfen:
        for (dx, dy), art in TROPFEN_FORM:
            if math.hypot(cx + dx - LUPE_X, cy + dy - LUPE_Y) <= INNEN:
                bild.setze(cx + dx, cy + dy, WEISS if art == "w" else TROPFEN)
    return cx, cy


def fallende_flocke(bild, x, y):
    x, y = round(x), round(y)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        if bild.hole(x + dx, y + dy) in (NACHTBLAU, GLAS):
            bild.setze(x + dx, y + dy, ARM)
    bild.setze(x, y, WEISS)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        for x, tempo, phase in LEISE:                                # leise Flocken, hinter allem
            y = (phase + f * tempo / 15) % 17 - 1
            bild.setze(x, y, FLOCKE)
        tanne(bild, 50, 11)
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, KOERPER)

        # ── Kind ──
        staunt = NAH + 4 <= f < SCHMILZT + 14
        zu = f % 60 in (40, 41) or (staunt and f in (100, 101, 140, 141))
        if staunt:
            kopf = KOPF_OH_ZU if zu else KOPF_OH
        else:
            kopf = KOPF_ZU if zu else KOPF
        bild.figur(KIND_X, OBEN, kopf, FARBEN)
        bild.figur(KIND_X, OBEN + 8, RUMPF, FARBEN)
        bild.rechteck(28, 9, 2, 1, JACKE)                            # Unterarm
        bild.rechteck(30, 8, 3, 2, FAEUSTLING)

        # ── Lupe ──
        if HINEIN <= f < NAH:                                        # hineinzoomen, Flocke wächst
            t = weich((f - HINEIN) / (NAH - HINEIN))
            lupe(bild, 1 + (ZOOM - 1) * t, round(5 * t), False)
        elif NAH <= f < SCHMILZT:                                    # Kristall funkelt
            cx, cy = lupe(bild, ZOOM, 5, False)
            u = f - NAH
            dx, dy = SPITZEN[(u // 6) % 6]
            if (u % 6) < 4:
                bild.setze(cx + dx, cy + dy, FUNKE)
            dx, dy = FUNKELN[(u // 10) % 4]
            if (u % 10) < 6:
                bild.setze(LUPE_X + dx, LUPE_Y + dy, FUNKE)
        elif SCHMILZT <= f < TROPFEN_DA:                             # schmilzt zum Tropfen
            t = (f - SCHMILZT) / (TROPFEN_DA - SCHMILZT)
            stufe = 5 - round(5 * t)
            lupe(bild, ZOOM, stufe if t < 0.85 else None, t > 0.55, 1.0 - 0.4 * t)
        elif TROPFEN_DA <= f < ZURUECK:                              # Tropfen glänzt
            cx, cy = lupe(bild, ZOOM, None, True)
            if (f - TROPFEN_DA) // 3 % 2 == 0:
                bild.setze(cx - 1, cy - 1, WEISS)
        elif ZURUECK <= f < FERN:                                    # zurückzoomen
            t = weich((f - ZURUECK) / (FERN - ZURUECK))
            s = ZOOM - (ZOOM - 1) * t
            if s > 2.2:
                lupe(bild, s, None, True)
            else:
                cx, cy = lupe(bild, s, None, False)
                bild.setze(cx, cy, TROPFEN)
        else:
            lupe(bild, 1, None, False)
            if FERN <= f < VERSICKERT:                               # winziger Tropfen versickert
                bild.setze(FLOCKE_X, FLOCKE_Y, dimmen(TROPFEN, 1.0 if f < VERSICKERT - 5 else 0.5))

        # ── fallende Flocke (über die Naht) und die liegende ──
        t = (f - FAELLT) % 255
        dauer = (LANDET - FAELLT) % 255
        if t < dauer:
            a = t / dauer
            x = 35 + (FLOCKE_X - 35) * a + math.sin(t / 6) * 1.2 * (1 - a)
            y = -2 + (FLOCKE_Y - -2) * a
            fallende_flocke(bild, x, y)
        elif LANDET <= f < HINEIN:
            bild.setze(FLOCKE_X, FLOCKE_Y, WEISS)
        liste.append(bild)
    return liste
