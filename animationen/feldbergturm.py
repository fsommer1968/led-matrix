"""Auf den Feldberg: Zwei Wanderer stapfen von rechts im Schneetreiben den Hang hinauf zum
Gipfelturm. Graue Sicht, schräge Flocken im Gegenwind, beide gehen gebückt, der Turm ist nur blass
zu ahnen. Dann klart es auf: der Himmel wird blau, die Sonne kommt durch, der Turm steht klar da,
und rechts hinten zeigt sich über den dunklen Schwarzwaldhöhen die weiße Alpenkette. Oben reißen
die beiden die Arme hoch, drehen sich um und schauen in die Fernsicht, gehen in den Turm und winken
von der Plattform – bis die nächste Wolke den Gipfel wieder einhüllt. 255 Bilder, die Runde geht
ohne Sprung in sich über.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum kein dichtes Gestöber, sondern neun einzelne schräge
Flocken; die gedämpfte Sicht ist ein reiner Farbwechsel (alles wird je nach Entfernung zum Nebelgrau
hin gemischt) und kostet nichts. Hang in gleich breiten Stufen, Himmel in waagerechten Streifen,
Turm aus Rechtecken, Alpen als wenige einfache Spitzen.
"""
import math

from basis import B, GELB, HAUT, ROT, WEISS, Bild, mischen

NAME = "feldbergturm"
TITEL = "Aufstieg zum Feldbergturm"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
NEBEL = (70, 76, 100)                          # Schneetreiben: alles verschwimmt zu diesem Grau
HIMMEL = [(12, 40, 125)] * 4 + [(25, 70, 160)] * 4 + [(45, 100, 185)] * 8     # klar, je Zeile
SONNE = (255, 215, 40)
KANTE = (215, 225, 250)                        # Oberkante der Schneedecke
BODEN = (78, 90, 140)
FLOCKE = (200, 210, 240)
ALPEN = (200, 210, 240)                        # Schneegipfel in der Ferne
ALPEN_FUSS = (130, 140, 195)               # ihre Flanken, etwas dunkler
HOEHEN = (0, 45, 35)                           # dunkle Schwarzwaldhöhen davor
STEIN = (120, 120, 140)                        # Turm
STEIN_DUNKEL = (80, 80, 100)
DACH = (190, 200, 235)                         # Schnee auf dem Dach
GLAS = (30, 50, 95)
TUER = (33, 11, 0)                             # Holztür (BRAUN) auf hellem Stein
LAMPE = (255, 0, 0)                            # Warnlicht auf dem Mast

# Wanderer: Mütze, Jacke, Rucksack
WANDERER = [((255, 210, 0), ROT, (0, 70, 160)),
            (ROT, (0, 110, 255), (0, 120, 40))]
HOSE = (30, 30, 70)
STOCK = (150, 150, 170)

# ── Gelände ────────────────────────────────────────────────────────
# Gipfel links (Spalten 8 bis 27), nach rechts in Stufen zu je acht Spalten hinab
STUFEN = [(0, 10), (8, 9), (28, 10), (36, 11), (44, 12), (52, 13), (60, 14)]
TURM_X = 12                                    # Schaft Spalten 13 … 16, Plattform 12 … 17
TUER_X = 14                                    # Tür Spalten 14 … 15
# Alpen rechts hinten: (Spitze x, Spitze y), Flanken zwei Spalten je Zeile (spart Speicher)
SPITZEN = [(37, 5), (48, 4), (59, 6)]
FERN_UNTEN = 9                                 # Fuß der Alpen; darunter die Höhen

# Wanderer (Blick nach rechts gezeichnet, beim Aufstieg gespiegelt), 5 breit:
# m Mütze, h Gesicht, j Jacke, r Rucksack, b Hose, s Stock
GEBUECKT = [["...m.", "..mh.", "rjjj.", "rjjjs", ".jj.s", ".b.b."],
            ["...m.", "..mh.", "rjjj.", "rjjj.", ".jjs.", "..bs."]]
GEHT = [["..mm.", "..hh.", ".rjj.", ".rjjs", "..jjs", "..b.b"],
        ["..mm.", "..hh.", ".rjj.", ".rjj.", "..jjs", "...bs"]]
STEHT = ["..mm.", "..hh.", ".rjj.", ".rjjs", "..jjs", "..b.b"]
JUBEL = [[".j..j", ".jmmj", "..hh.", ".rjj.", "..jj.", "..b.b"],
         ["....." , "jjmmj", "..hh.", ".rjj.", "..jj.", "..b.b"]]
ZEIGT = ["..mm.", "..hhj", ".rjj.", ".rjj.", "..jj.", "..b.b"]       # Hand über den Augen

# ── Ablauf ─────────────────────────────────────────────────────────
KLAR_AB, KLAR_BIS = 95, 140                    # das Schneetreiben lässt nach, die Sicht klart auf
ZU_AB, ZU_BIS = 222, 254                       # die nächste Wolke hüllt den Gipfel ein
# Wege: (Bild, linke Spalte der Figur)
WEGE = [[(0, 66), (95, 38), (140, 18), (196, 18), (206, TUER_X - 1)],
        [(0, 74), (95, 46), (148, 23), (200, 23), (218, TUER_X - 1)]]
JUBEL_AB, ZEIGT_AB = 150, 172                  # oben: Arme hoch, dann in die Ferne schauen
OBEN = [(214, 240, 13), (228, 246, 15)]        # auf der Plattform: von, bis, Spalte


def hang_y(x):
    y = STUFEN[0][1]
    for x0, zeile in STUFEN:
        if x >= x0:
            y = zeile
    return y


def nebel(f):
    """0 = klare Sicht, 1 = dichtes Schneetreiben (weich übergeblendet)."""
    def weich(t):
        t = max(0.0, min(1.0, t))
        return t * t * (3 - 2 * t)
    if f < KLAR_AB:
        return 1.0
    if f < ZU_AB:
        return 1 - weich((f - KLAR_AB) / (KLAR_BIS - KLAR_AB))
    return weich((f - ZU_AB) / (ZU_BIS - ZU_AB))


def wegpunkt(weg, f):
    for (f0, x0), (f1, x1) in zip(weg, weg[1:]):
        if f0 <= f < f1:
            return x0 + (x1 - x0) * (f - f0) / (f1 - f0), x1 != x0
    return weg[-1][1], False


def figur(bild, x0, zeilen, farben, spiegeln, dunst):
    """Figur so zeichnen, dass jede Spalte auf dem Hang aufsitzt."""
    breite = len(zeilen[0])
    for dx in range(breite):
        x = x0 + dx
        sx = breite - 1 - dx if spiegeln else dx
        boden = hang_y(x)
        for dy, zeile in enumerate(zeilen):
            c = zeile[sx]
            if c != ".":
                bild.setze(x, boden - len(zeilen) + dy, dunst(farben[c], 0.3))


def bilder():
    liste = []
    for f in range(255):
        n = round(nebel(f) * 7) / 7             # acht deutliche Stufen (begrenzt die Farben)

        def dunst(farbe, tiefe):                 # je weiter weg, desto mehr Nebelgrau
            return mischen(farbe, NEBEL, n * tiefe)

        bild = Bild()
        for y in range(16):                      # Himmel
            bild.rechteck(0, y, B, 1, dunst(HIMMEL[y], 1.0))
        if n < 0.45:                             # erst wenn es aufklart
            bild.kreis(40, 2.5, 2, dunst(SONNE, 0.6))
        # Fernsicht rechts: Alpen und Schwarzwaldhöhen (im Nebel gleich dem Himmel)
        for sx, sy in SPITZEN:
            for y in range(sy, FERN_UNTEN):
                halb = 2 * (y - sy)
                bild.rechteck(sx - halb, y, 2 * halb + 2, 1, dunst(ALPEN if y - sy < 3 else ALPEN_FUSS, 1.0))
        bild.rechteck(28, FERN_UNTEN, 36, 7, dunst(HOEHEN, 1.0))
        # Turm
        t = 0.75
        bild.rechteck(TURM_X + 1, 3, 4, 6, dunst(STEIN, t))
        bild.rechteck(TURM_X, 1, 6, 1, dunst(DACH, t))
        bild.rechteck(TURM_X, 2, 6, 1, dunst(GLAS, t))
        bild.setze(TURM_X, 2, dunst(STEIN_DUNKEL, t))
        bild.setze(TURM_X + 5, 2, dunst(STEIN_DUNKEL, t))
        bild.rechteck(TURM_X, 3, 6, 1, dunst(STEIN_DUNKEL, t))
        bild.rechteck(TURM_X + 2, 0, 2, 1, dunst(STEIN_DUNKEL, t))
        if (f // 17) % 3 == 0:                   # blinkt (geht in der Runde auf)
            bild.setze(TURM_X + 2, 0, dunst(LAMPE, 0.4))
        bild.rechteck(TUER_X, 7, 2, 2, dunst(TUER, t))
        # Hang
        for x in range(B):
            y0 = hang_y(x)
            bild.setze(x, y0, dunst(KANTE, 0.35))
            bild.rechteck(x, y0 + 1, 1, 15 - y0, dunst(BODEN, 0.35))
        # Wanderer
        for i, (muetze, jacke, rucksack) in enumerate(WANDERER):
            farben = {"m": muetze, "h": HAUT, "j": jacke, "r": rucksack, "b": HOSE, "s": STOCK}
            x, laeuft = wegpunkt(WEGE[i], f)
            x = round(x)
            if f >= WEGE[i][-1][0]:
                continue                         # im Turm
            schritt = (f // 5) % 2
            if f < WEGE[i][1][0] + 25 and laeuft:
                zeilen, spiegeln = GEBUECKT[schritt], True
            elif laeuft:
                zeilen, spiegeln = GEHT[schritt], True
            elif f < JUBEL_AB + 6 * i:
                zeilen, spiegeln = STEHT, True
            elif f < ZEIGT_AB + 4 * i:
                zeilen, spiegeln = JUBEL[((f - i * 3) // 4) % 2], False
            else:
                zeilen, spiegeln = ZEIGT, False
            figur(bild, x, zeilen, farben, spiegeln, dunst)
        # oben auf der Plattform winken
        for i, (von, bis, x) in enumerate(OBEN):
            if von <= f < bis:
                muetze, jacke, _ = WANDERER[i]
                bild.setze(x, 1, dunst(muetze, 0.75))
                bild.setze(x, 2, dunst(HAUT, 0.75))
                if (f // 4 + i) % 2:
                    bild.setze(x + (1 if i else -1), 1, dunst(jacke, 0.75))
        # schräge Flocken im Gegenwind (Bahn schließt nach 255 Bildern)
        if n > 0.05:
            for k in range(9):
                if k / 9 >= n:
                    continue
                x = (k * 23 + f * 3 * B / 255) % B
                y = (k * 7 + f / 3) % 17 - 1
                bild.setze(x, y, FLOCKE)
        liste.append(bild)
    return liste
