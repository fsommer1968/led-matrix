"""Springerle, die badischen Bildplätzchen, in vier Schritten mit drei großen Plätzchen.
1. Model: Auf dem Tisch liegt der ausgerollte Anisteig. Zwei Hände senken das dunkle Holzmodel mit
   den drei geschnitzten Bildern (Herz, Stern, Tanne) darauf, drücken zweimal und heben es wieder ab –
   die Bilder stehen hell im Teig.
2. Schneiden: Ein Messer trennt den Streifen an zwei Stellen, die drei Stücke rücken auseinander.
3. Trocknen: Es wird Nacht, die Mondsichel zieht über die Plätzchen, ihre Oberfläche wird Stufe um
   Stufe weiß.
4. Backen: Ofenwände, Blech und der glühende Heizstab erscheinen. Ein Springerle nach dem anderen
   geht auf: Das weiße Bild hebt sich, darunter wächst das goldgelbe „Füßchen“.
Zum Schluss dampfen sie kurz, das Blech wird nach rechts herausgezogen, dahinter rollt das
Nudelholz schon den nächsten Teig aus – damit ist die Runde wieder am Anfang, ohne Sprung. 255 Bilder.

Sparsam gezeichnet: schwarzer Tisch, die Plätzchen als glatte Flächen mit einem Bild aus wenigen
Punkten, Model, Ofen und Blech aus waagerechten Streifen (gleiche Nachbarspalten), drei Sterne.
Holz sehr dunkel (Braun leuchtet auf den LEDs sonst orange), der Teig gedämpft, das Bild hell.
Kein Text.
"""
import math

from basis import HAUT, Bild, dimmen, mischen

NAME = "springerle"
TITEL = "Springerle aus dem Model"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
TEIG_ROH, TEIG_TROCKEN = (125, 112, 68), (135, 135, 150)        # Fläche des Plätzchens (gedämpft)
BILD_ROH, BILD_TROCKEN = (250, 225, 140), (255, 255, 255)      # das erhabene Bild (hell)
FUSS = (255, 185, 25)                                          # das Füßchen: goldgelb
HOLZ = (49, 19, 0)                                             # Model und Nudelholz
KERBE = (125, 55, 0)                                           # geschnitzte Bilder im Model
HOLZ_HELL = (95, 42, 0)
AERMEL = (0, 80, 220)
KLINGE = (200, 215, 245)
GRIFF = (200, 0, 0)
NACHT = (0, 0, 40)
MOND = (240, 230, 170)
STERN = (255, 240, 200)
STERNE = [(21, 1, 0, 26), (41, 3, 9, 34), (60, 2, 17, 30)]     # x, y, Phase, Periode
WAND = (70, 70, 85)
BLECH = (120, 125, 150)
DAMPF = (95, 95, 110)
GLUT = (55, 0, 0)                                              # Schein im Ofen
STAB = [(0, 0, 0), (90, 0, 0), (200, 30, 0), (255, 90, 0)]     # Heizstab: aus, warm, heiß, glüht

# ── Bilder im Model (9 breit, 7 hoch) ──────────────────────────────
HERZ = [".XX...XX.", "XXXX.XXXX", "XXXXXXXXX", ".XXXXXXX.", "..XXXXX..", "...XXX...", "....X...."]
STERNBILD = ["....X....", "...XXX...", "XXXXXXXXX", ".XXXXXXX.", "..XXXXX..", ".XXX.XXX.", ".X.....X."]
TANNE = ["....X....", "...XXX...", "..XXXXX..", "...XXX...", "..XXXXX..", ".XXXXXXX.", "....X...."]
MOTIVE = [HERZ, STERNBILD, TANNE]
SICHEL = [".XXX", "XX..", "XX..", "XX..", ".XXX"]

# ── Maße ───────────────────────────────────────────────────────────
BREIT, HOCH = 13, 9                            # ein Springerle
OBEN = 6                                       # Oberkante auf dem Tisch (Zeilen 6 bis 14)
FELD_X = [11, 25, 39]                          # im Teigstreifen (dazwischen je eine Spalte für den Schnitt)
ZIEL_X = [6, 25, 45]                           # nach dem Auseinanderrücken
SCHNITT_X = [24, 38]
STREIFEN = (11, 51)                            # Teigstreifen von bis
MODEL = (9, 45, 11)                            # x, Breite, Höhe; sitzt gedrückt auf Zeilen 5 bis 15
HAENDE = (17, 42)                              # linke Kante der beiden Hände

# ── Ablauf ─────────────────────────────────────────────────────────
SENKEN_BIS, DRUCK_BIS, HEBEN_BIS = 12, 34, 47
DRUCK = ((16, 21), (26, 31))                   # in diesen Bildern drücken die Hände das Model nieder
# Messer: (Bild, x, Zeile der Spitze)
MESSER = [(53, 24, -2), (57, 24, 5), (63, 24, 14), (65, 24, 14), (69, 24, 4), (73, 38, 4),
          (79, 38, 14), (81, 38, 14), (87, 38, -2)]
RUECKEN, RUECKEN_BIS = 89, 97
NACHT_AN, MOND_AB, MOND_BIS, NACHT_AUS = 98, 101, 148, 150
OFEN_AN = 152
AUFGEHEN = (166, 180, 194)                     # Beginn je Plätzchen, alle 5 Bilder eine Zeile höher
OFEN_AUS = 214
RAUS = 232                                     # Blech fährt hinaus, das Nudelholz rollt den neuen Teig aus
TEMPO = 3


def weich(a):
    a = max(0.0, min(1.0, a))
    return a * a * (3 - 2 * a)


def motiv(bild, x, y, zeilen, farbe):
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c == "X":
                bild.setze(x + dx, y + dy, farbe)


def springerle(bild, x, nr, trocken, hub=0, mit_bild=True):
    """Ein Plätzchen: Fläche mit Bild; hub Zeilen angehoben steht es auf dem Füßchen."""
    t = trocken / 3
    bild.rechteck(x, OBEN - hub, BREIT, HOCH, mischen(TEIG_ROH, TEIG_TROCKEN, t))
    if mit_bild:
        motiv(bild, x + 2, OBEN - hub + 1, MOTIVE[nr], mischen(BILD_ROH, BILD_TROCKEN, t))
    if hub:
        bild.rechteck(x + 1, OBEN + HOCH - hub, BREIT - 2, hub, FUSS)


def model(bild, dy):
    """Holzmodel mit den drei geschnitzten Bildern, darauf die beiden Hände; dy 0 = fest gedrückt."""
    x, b, h = MODEL
    bild.rechteck(x, 5 + dy, b, h, HOLZ)
    for nr, fx in enumerate(FELD_X):
        motiv(bild, fx + 2, 7 + dy, MOTIVE[nr], KERBE)
    for hx in HAENDE:
        bild.rechteck(hx, 0, 5, max(0, dy + 2), AERMEL)
        bild.rechteck(hx, dy + 2, 5, 3, HAUT)


def messer_lage(f):
    for (f0, x0, y0), (f1, x1, y1) in zip(MESSER, MESSER[1:]):
        if f0 <= f <= f1:
            a = (f - f0) / (f1 - f0)
            return round(x0 + (x1 - x0) * a), round(y0 + (y1 - y0) * a)
    return None


def messer(bild, x, spitze):
    """Klinge zwei Spalten breit mit schräger Spitze (die Schneide sitzt im Schnitt), roter Griff."""
    bild.rechteck(x, spitze - 6, 1, 7, KLINGE)
    bild.rechteck(x + 1, spitze - 6, 1, 5, KLINGE)
    bild.rechteck(x, spitze - 10, 2, 4, GRIFF)


def nudelholz(bild, x):
    """Von oben gesehen: senkrechte Walze, fünf Spalten breit mit hellem Streifen, oben der Griff."""
    bild.rechteck(x, 3, 5, 13, HOLZ_HELL)
    bild.rechteck(x + 2, 3, 1, 13, KERBE)
    bild.rechteck(x + 2, 0, 1, 3, HOLZ_HELL)


def bilder():
    liste = []
    for f in range(255):
        # ── Hintergrund: Tisch, Nacht oder Ofen ──
        nacht = NACHT_AN <= f < NACHT_AUS
        ofen = 0                                                     # 0 aus … 3 glüht
        if OFEN_AN <= f < OFEN_AUS:
            ofen = min(3, (f - OFEN_AN) // 3 + 1)
        elif OFEN_AUS <= f < OFEN_AUS + 6:
            ofen = 2 - (f - OFEN_AUS) // 3
        bild = Bild(NACHT if nacht else dimmen(GLUT, ofen / 3))
        if nacht:
            for x, y, phase, periode in STERNE:
                bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
            if MOND_AB <= f < MOND_BIS:
                a = (f - MOND_AB) / (MOND_BIS - MOND_AB)
                motiv(bild, round(-5 + 70 * a), 1 - round(math.sin(math.pi * a)), SICHEL, MOND)
        schub = TEMPO * (f - RAUS) if f >= RAUS else 0               # Blech fährt nach rechts hinaus
        if ofen:
            bild.rechteck(0, 0, 2, 16, dimmen(WAND, ofen / 3))
            bild.rechteck(62, 0, 2, 16, dimmen(WAND, ofen / 3))
            farbe = STAB[ofen]
            if ofen == 3 and (f // 6) % 2:
                farbe = (255, 50, 0)                                 # der Stab glüht ruhig pulsierend
            bild.rechteck(4, 0, 56, 2, farbe)
        if f >= OFEN_AN:
            bild.rechteck(2 + schub, 15, 60, 1, BLECH if f >= OFEN_AN + 3 else dimmen(BLECH, 0.5))

        # ── Teig und Plätzchen ──
        if f < MESSER[0][0] or f >= RAUS:                            # Teigstreifen (glatt oder geprägt)
            rechts = STREIFEN[1]
            if f >= RAUS:
                walze = -5 + schub                                   # das Nudelholz rollt ihn aus
                rechts = min(rechts, walze - 1)
                nudelholz(bild, walze)
            bild.rechteck(STREIFEN[0], OBEN, rechts - STREIFEN[0] + 1, HOCH, TEIG_ROH)
            if DRUCK[0][0] <= f < RAUS:
                for nr, fx in enumerate(FELD_X):
                    motiv(bild, fx + 2, OBEN + 1, MOTIVE[nr], BILD_ROH)
        if MESSER[0][0] <= f < RUECKEN:                              # geprägter Streifen wird zerschnitten
            bild.rechteck(STREIFEN[0], OBEN, STREIFEN[1] - STREIFEN[0] + 1, HOCH, TEIG_ROH)
            for nr, fx in enumerate(FELD_X):
                motiv(bild, fx + 2, OBEN + 1, MOTIVE[nr], BILD_ROH)
            lage = messer_lage(f)
            for k, sx in enumerate(SCHNITT_X):
                tief = 0                                             # so weit ist der Schnitt schon
                if f >= MESSER[2 + 4 * k][0]:
                    tief = 14
                elif lage and lage[0] == sx and f >= MESSER[1 + 4 * k][0]:
                    tief = lage[1]
                if tief >= OBEN:
                    bild.rechteck(sx, OBEN, 1, tief - OBEN + 1, (0, 0, 0))
            if lage:
                messer(bild, *lage)
        if RUECKEN <= f:                                             # drei einzelne Springerle
            a = weich((f - RUECKEN) / (RUECKEN_BIS - RUECKEN))
            trocken = 0
            if f >= MOND_AB:
                trocken = min(3, int((f - MOND_AB) / (MOND_BIS - MOND_AB) * 4.2))
            for nr in range(3):
                x = round(FELD_X[nr] + (ZIEL_X[nr] - FELD_X[nr]) * a) + schub
                hub = max(0, min(3, (f - AUFGEHEN[nr]) // 5 + 1)) if f >= AUFGEHEN[nr] else 0
                springerle(bild, x, nr, trocken, hub)
                if OFEN_AUS + 4 <= f < RAUS:                         # frisch gebacken: ein Dampffähnchen
                    k = ((f + 3 * nr) // 4) % 2 * 2 - 1
                    for y, dx in ((2, 0), (1, k), (0, 0)):
                        bild.setze(x + 6 + dx, y, DAMPF)

        # ── Model mit den Händen ──
        if f < HEBEN_BIS:
            if f < SENKEN_BIS:
                dy = -16 + round(15 * weich(f / SENKEN_BIS))
            elif f < DRUCK_BIS:
                dy = 0 if any(a <= f < b for a, b in DRUCK) else -1
            else:
                dy = -1 - round(15 * weich((f - DRUCK_BIS) / (HEBEN_BIS - DRUCK_BIS)))
            model(bild, dy)
        liste.append(bild)
    return liste
