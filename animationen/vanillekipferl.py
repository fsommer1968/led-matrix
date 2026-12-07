"""Vanillekipferl: Ein Kind mit roter Mütze (Gesicht groß, von vorn) nimmt ein goldgelbes Kipferl vom
oberen Blech, hält es hoch und legt es in den Vanillezucker auf dem blauen Teller. Dann wälzt es das
Kipferl hin und her – der Halbmond überschlägt sich und wird Zug um Zug weiß. Beim letzten Zug pufft
eine Zuckerwolke hoch und hüllt das Gesicht ein; als sie sich verzieht, ist die Nase weiß. Das Kind
merkt es nicht gleich, schiebt das fertige Kipferl zu den anderen aufs untere Blech (die Reihe rückt
eins weiter, oben rückt ein goldenes nach), schielt dann auf seine Nase, wischt sie mit dem Ärmel
sauber und greift nach dem nächsten Kipferl – die Runde geht ohne Sprung in sich über, 255 Bilder.

Sparsam gezeichnet (07.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum eine einfarbige dunkle Wand, das Gesicht spiegelgleich
(die rechte Hälfte kostet fast nichts), der Arm beim Wälzen waagerecht, die Kipferl auf den Blechen
als gleiche Kopien im selben Abstand oben wie unten (die zweite Reihe kostet nur 24 Bytes je Bild),
die Wolke aus wenigen runden Ballen statt aus Körnern. Kipferl hell goldgelb statt braun (Braun
leuchtet auf den LEDs orange), der Tisch sehr dunkel; Weiß im Gesicht hat nur die gezuckerte Nase.
"""
import math

from basis import B, HAUT, HELLBRAUN, WEISS, Bild

NAME = "vanillekipferl"
TITEL = "Vanillekipferl wälzen"
MODELL = "Fable xhigh"

WAND = (6, 6, 24)                              # Küchenwand: dunkel, kühl
TISCH = HELLBRAUN
TELLER = (0, 70, 190)
ZUCKER = (150, 160, 200)                       # Zuckerbett: große Fläche, gedämpft
BLECH = (95, 100, 125)
GOLD = (255, 175, 30)                          # Kipferl frisch gebacken
SCHATTEN = (200, 100, 0)                       # Innenkante des Kipferls
CREME = (255, 215, 150)                        # Innenkante unter dem Zucker
MUETZE = (230, 0, 20)
BUND = (150, 0, 15)
PULLI = (0, 140, 50)
AUGE = (40, 20, 10)
MUND = (170, 0, 30)
NASE = (240, 100, 90)
WANGE = (245, 135, 125)
WOLKE = (225, 230, 255)                        # Zuckerwolke: hell
WOLKE_RAND = (130, 140, 185)                   # ihr Schatten rechts unten, Körner

KX = 1                                         # linke Spalte des Kindes
KIND = ["..mmmmmmmm..",                        # Mütze
        "bbbbbbbbbbbb",                        # ihr Bund
        "hhhhhhhhhhhh",                        # Stirn
        "hhhhhhhhhhhh",                        # Augen (Zeilen 3 und 4)
        "hhhhhhhhhhhh",
        "hhhhhhhhhhhh",                        # Nase (Zeilen 5 und 6)
        "hhhhhhhhhhhh",
        "hhhhhhhhhhhh",
        ".hhhhhhhhhh.",                        # Mund
        "..hhhhhhhh..",
        "....hhhh....",
        ".pppppppppp.",                        # Pulli
        "pppppppppppp",
        "pppppppppppp",
        "pppppppppppp"]
AUGEN = {"vorn": [(3, 3), (3, 4), (8, 3), (8, 4)],
         "rechts": [(4, 3), (4, 4), (9, 3), (9, 4)],
         "nase": [(4, 3), (4, 4), (7, 3), (7, 4)],                   # schielt auf die Nase
         "zu": [(2, 4), (3, 4), (8, 4), (9, 4)]}
MUENDER = {"lacht": [(3, 7), (8, 7), (4, 8), (5, 8), (6, 8), (7, 8)],
           "zu": [(4, 8), (5, 8), (6, 8), (7, 8)],
           "o": [(5, 8), (6, 8), (5, 9), (6, 9)]}
NASE_XY = [(5, 5), (6, 5), (5, 6), (6, 6)]
SCHULTER = (KX + 12, 12)                       # hier setzt der Ärmel an (untere Zeile)

# Kipferl: Bogen nach oben, 9 breit; 1 Außenkante (wird zuerst weiß), 2 Mitte, 3 Innenkante
GERADE = ["..11111..",
          ".1222221.",
          "123...321",
          "13.....31",
          "1.......1"]
# um 45° im Uhrzeigersinn gedreht (Bogen nach rechts oben)
SCHRAEG = [".1111..",
           "133221.",
           "...3221",
           "....321",
           ".....31",
           ".....31",
           ".....1."]


def drehen(zeilen):
    """Sprite um 90° im Uhrzeigersinn."""
    h, b = len(zeilen), len(zeilen[0])
    return ["".join(zeilen[h - 1 - c][r] for c in range(h)) for r in range(b)]


LAGEN = [GERADE, SCHRAEG]
for _ in range(6):
    LAGEN.append(drehen(LAGEN[-2]))            # acht Lagen in 45°-Schritten

TELLER_X0, TELLER_X1 = 15, 33
BLECH_X = 35                                   # ab hier die beiden Bleche
REIHE = (36, 46, 56)                           # linke Spalte der Kipferl auf den Blechen
ABSTAND = 10
OBEN, UNTEN = 7, 14                            # unterste Zeile der Kipferl oben (gold) und unten (weiß)
IM_ZUCKER = 12                                 # unterste Zeile des Kipferls auf dem Teller
RUHE_X = 17                                    # linke Spalte des Kipferls vor dem Wälzen

# Ablauf (Bildnummern)
GREIFEN, NEHMEN, ZEIGEN, LEGEN, WAELZEN = 6, 16, 30, 38, 44
ZUG = 16                                       # Bilder je Zug, vier Züge
WOLKE_AB = WAELZEN + 4 * ZUG                   # 108
WOLKE_BIS = WOLKE_AB + 38
SCHIEBEN, SCHIEBEN_BIS, ZURUECK_BIS = 156, 192, 202
SCHIELEN, WISCHEN, WISCHEN_BIS = 204, 220, 240


def weich(t):
    """0…1 weich an- und auslaufend."""
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def kipferl(bild, links, boden, lage, stufe):
    """Kipferl mit der linken Spalte `links`, unterste Zeile `boden`; stufe 0 gold … 3 weiß."""
    zeilen = LAGEN[lage % 8]
    farben = {"1": WEISS if stufe >= 1 else GOLD, "2": WEISS if stufe >= 2 else GOLD,
              "3": CREME if stufe >= 3 else SCHATTEN}
    bild.figur(links, boden - len(zeilen) + 1, zeilen, farben)


def kind(bild, augen, mund, nase):
    bild.figur(KX, 0, KIND, {"m": MUETZE, "b": BUND, "h": HAUT, "p": PULLI})
    for x in (1, 10):
        bild.setze(KX + x, 6, WANGE)
    for x, y in AUGEN[augen]:
        bild.setze(KX + x, y, AUGE)
    for x, y in MUENDER[mund]:
        bild.setze(KX + x, y, MUND)
    for x, y in NASE_XY:
        bild.setze(KX + x, y, nase)


def arm(bild, hx, hy):
    """Ärmel von der Schulter zur Hand (2×2, rechte untere Ecke hx+1, hy)."""
    sx, sy = SCHULTER
    n = max(hx - 1 - sx, abs(hy - sy), 1)
    flach = hx - 1 - sx >= abs(hy - sy)
    for i in range(n + 1):
        x, y = round(sx + (hx - 1 - sx) * i / n), round(sy + (hy - sy) * i / n)
        bild.setze(x, y, PULLI)
        if flach:
            bild.setze(x, y - 1, PULLI)
        else:
            bild.setze(x + 1, y, PULLI)
    bild.rechteck(hx, hy - 1, 2, 2, HAUT)


def aermel_wischt(bild, s, ab=0):
    """Unterarm quer übers Gesicht, das Ärmelende auf der Nase (s = Versatz beim Wischen,
    ab = so viele Zeilen fehlen oben noch: der Arm kommt herauf oder geht hinunter)."""
    for i in range(ab, 7):
        bild.rechteck(KX + 4 + s + i, 5 + i, 3, 1, PULLI)


BALLEN = [(0, 0, 4.6), (-1.4, -0.5, 3.2), (1.5, -0.3, 3.2), (0.3, -1.2, 2.8), (-0.8, 0.9, 2.6),
          (1.1, 0.9, 2.6), (2.4, -1.0, 2.0)]                         # Richtung x, y und größter Radius


def wolke(bild, t):
    """Zuckerwolke, t Bilder nach dem Puff: wächst, zieht vors Gesicht, zerfällt in Ballen."""
    dauer = WOLKE_BIS - WOLKE_AB
    groesse = weich(t / 8) * (1 - weich((t - 20) / (dauer - 20)))
    weg = weich(t / 14)
    mx, my = 20 - 9 * weg, 10 - 4 * weg - max(0, t - 14) * 0.08
    streuen = 2.2 * weich(t / 10) + 5 * weich((t - 18) / (dauer - 18))
    ballen = [(mx + dx * streuen, my + dy * streuen, r * groesse) for dx, dy, r in BALLEN]
    for x, y, r in ballen:                                           # erst der Schatten …
        if r >= 0.5:
            bild.kreis(x + 0.7, y + 0.7, r, WOLKE_RAND)
    for x, y, r in ballen:                                           # … dann die hellen Ballen
        if r >= 1.2:
            bild.kreis(x, y, r, WOLKE)


def staub(bild, x, y, alter, anzahl, richtung):
    """Ein paar Zuckerkörner stieben vom Kipferl weg (nach jedem Zug mehr)."""
    for i in range(anzahl):
        bild.setze(x + richtung * (i * 0.7 + alter * 0.25), y - i % 2 - alter * (0.5 + 0.15 * i),
                   ZUCKER if alter < 4 else WOLKE_RAND)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 15, B, 1, TISCH)
        breite = TELLER_X1 - TELLER_X0 + 1                           # Teller mit Zuckerbett
        bild.rechteck(TELLER_X0, 15, breite, 1, TELLER)
        bild.setze(TELLER_X0, 14, TELLER)
        bild.setze(TELLER_X1, 14, TELLER)
        bild.rechteck(TELLER_X0 + 1, 14, breite - 2, 1, ZUCKER)
        bild.rechteck(TELLER_X0 + 2, 13, breite - 4, 1, ZUCKER)
        bild.rechteck(TELLER_X0 + 6, 12, breite - 12, 1, ZUCKER)     # kleiner Hügel in der Mitte
        bild.rechteck(BLECH_X, OBEN + 1, B - BLECH_X, 1, BLECH)      # oberes und unteres Blech
        bild.rechteck(BLECH_X, UNTEN + 1, B - BLECH_X, 1, BLECH)

        # ── Gesicht ──
        if f < GREIFEN or f >= WISCHEN_BIS:
            augen, mund = "vorn", "lacht"
        elif f < WOLKE_AB + 3:
            augen, mund = "rechts", "lacht"
        elif f < WOLKE_BIS - 4:
            augen, mund = "zu", "zu"
        elif f < SCHIEBEN - 4:                  # die Wolke ist weg: schaut verdutzt
            augen, mund = "vorn", "zu"
        elif f < SCHIELEN:
            augen, mund = "rechts", "lacht"
        elif f < WISCHEN + 3:
            augen, mund = "nase", "o"
        else:
            augen, mund = "zu", "zu"
        if f in (147, 148, 249, 250):           # blinzelt
            augen = "zu"
        gezuckert = WOLKE_AB + 14 <= f < WISCHEN + 8
        kind(bild, augen, mund, WEISS if gezuckert else NASE)

        # ── Hand und Kipferl ──
        hand = None                             # (hx, hy)
        k = None                                # (linke Spalte, Boden, Lage, Stufe)
        schub = 0                               # so weit ist die untere Reihe schon weitergerückt
        if GREIFEN <= f < NEHMEN:               # greift zum oberen Blech
            u = weich((f - GREIFEN) / (NEHMEN - 1 - GREIFEN))
            hand = (round(13 + 21 * u), round(13 - 6 * u))
        elif NEHMEN <= f < LEGEN:               # nimmt das Kipferl herunter und hält es hoch
            u = weich((f - NEHMEN) / (ZEIGEN - NEHMEN))
            k = (round(REIHE[0] + (RUHE_X - REIHE[0]) * u), round(OBEN + u - 2 * math.sin(math.pi * u)), 0, 0)
        elif LEGEN <= f < WAELZEN:              # legt es in den Zucker
            u = weich((f - LEGEN) / (WAELZEN - 2 - LEGEN))
            k = (RUHE_X, round(OBEN + 1 + (IM_ZUCKER - OBEN - 1) * u), 0, 0)
        elif WAELZEN <= f < WOLKE_AB:           # wälzt: vier Züge, je eine halbe Drehung
            zug, i = divmod(f - WAELZEN, ZUG)
            p = max(0.0, min(1.0, (i - 1) / (ZUG - 3)))              # Fortschritt im Zug, an den Enden kurz Ruhe
            u = p if zug % 2 == 0 else 1 - p                         # 0 links … 1 rechts
            lage = round(4 * u)
            stufe = (0 if p < 0.5 else 1, 1, 1 if p < 0.5 else 2, 2 if p < 1 else 3)[zug]
            k = (round(RUHE_X + 4.5 + 6 * u - len(LAGEN[lage][0]) / 2), IM_ZUCKER, lage, stufe)
        elif WOLKE_AB <= f < SCHIEBEN:
            k = (RUHE_X, IM_ZUCKER, 0, 3)
        elif SCHIEBEN <= f < SCHIEBEN_BIS:      # schiebt es aufs untere Blech, die Reihe rückt weiter
            links = round(RUHE_X + (REIHE[0] - RUHE_X) * weich((f - SCHIEBEN) / (SCHIEBEN_BIS - 1 - SCHIEBEN)))
            boden = IM_ZUCKER if links < 26 else (IM_ZUCKER + 1 if links < 29 else UNTEN)
            schub = max(0, links + ABSTAND - REIHE[0])
            k = (links, boden, 0, 3)
        elif SCHIEBEN_BIS <= f < ZURUECK_BIS:   # Arm zurück
            hand = (round(34 - 22 * weich((f - SCHIEBEN_BIS) / (ZURUECK_BIS - SCHIEBEN_BIS))), 12)

        # oberes Blech: ist das linke Kipferl genommen, rücken die anderen nach (von rechts kommt eins dazu)
        nach = round(ABSTAND * (1 - weich((f - NEHMEN - 6) / 22))) if f >= NEHMEN else 0
        for x in REIHE:
            kipferl(bild, x + nach, OBEN, 0, 0)
            kipferl(bild, x + schub, UNTEN, 0, 3)                    # unteres Blech
        if k:
            kipferl(bild, *k)
            if hand is None:
                hand = (k[0] - 2, min(k[1], 12))
        if hand and hand[0] > SCHULTER[0] + 1:
            arm(bild, *hand)
        if WISCHEN <= f < WISCHEN_BIS:          # wischt die Nase mit dem Ärmel
            i = f - WISCHEN
            ab = max(0, 5 - 2 * i, 2 * (i - (WISCHEN_BIS - WISCHEN - 1)) + 5)
            aermel_wischt(bild, (1, 1, 1, 0, -1, -1, 0, 1, 1, 0, -1, -1, 0, 1, 1, 0, 0, 0, 0, 0)[i], ab)
        for zug in range(3):                    # nach jedem Zug stiebt etwas Zucker
            alter = f - (WAELZEN + (zug + 1) * ZUG - 3)
            if 0 <= alter < 7:
                staub(bild, 15 if zug % 2 else 32, 10, alter, zug + 2, -1 if zug % 2 else 1)
        if WOLKE_AB <= f < WOLKE_BIS:
            wolke(bild, f - WOLKE_AB)
        liste.append(bild)
    return liste
