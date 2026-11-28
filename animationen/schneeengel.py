"""Schneeengel: Ein Kind mit Bommelmütze stapft abends über die verschneite Wiese am Waldrand,
breitet die Arme aus und lässt sich rücklings in den Schnee fallen. Dort rudert es mit Armen und
Beinen (das liegende Kind ist von oben gesehen: unter den Armen entstehen die Flügel, unter den
Beinen der Rock), setzt sich auf, kommt vorsichtig auf die Füße und steigt mit ausgebreiteten Armen
in großen Schritten heraus. Es dreht sich um – der Engel leuchtet kurz auf, Flügel weiß, Kopf und
Kleid golden, mit Heiligenschein und Funkeln; das Kind jubelt und stapft weiter. Neuschnee deckt
Engel und Fußstapfen wieder zu. Kein Text – 255 Bilder.

0–41     das Kind stapft von links herein, die Fußstapfen bleiben liegen
41–62    bleibt stehen, breitet die Arme aus und kippt rücklings in den Schnee (Schnee stiebt)
68–124   rudert viermal mit Armen und Beinen: Flügel und Rock entstehen
130–152  setzt sich auf, hockt, steht mit ausgebreiteten Armen
152–178  steigt in drei großen Schritten heraus, balanciert, dreht sich um
178–212  der Engel leuchtet auf (drei Stufen hinauf, drei hinunter), das Kind jubelt und hüpft
212–239  es beginnt zu schneien, das Kind stapft nach rechts hinaus, hinter der Tanne vorbei
226–250  Engel und Spuren verblassen in drei Stufen unter dem Neuschnee

Die Runde schließt ohne Sprung: Am Ende liegt die Wiese wieder unberührt da; die Flocken fallen im
Takt von 255 Bildern über die Naht hinweg (die letzten, während das Kind schon wieder hereinkommt),
die beiden Sterne funkeln mit Perioden, die 255 teilen.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum Himmel, Waldsaum und Schneefeld als waagerechte Bänder, zwei
Sterne, fünf kleine Fichtenspitzen, eine halbe Tanne am Rand (drei Spalten), Fußstapfen nur alle
vier Spalten und Schneefall nur am Ende (16 Flocken, selten mehr als acht zugleich).
"""
import math
import random

from basis import B, GELB, GOLD, HAUT, NACHTBLAU, ROT, WEISS, Bild, mischen

NAME = "schneeengel"
TITEL = "Kind macht einen Schneeengel"

WALD = (0, 52, 26)                             # Waldsaum hinten
FELD = (80, 92, 145)                           # Schneefeld, gedämpft (große Fläche)
MULDE = (34, 42, 100)                          # Abdruck und Fußstapfen: liegen im Schatten
# der Engel leuchtet auf: erst bläulich hell, dann Flügel weiß, Kopf und Kleid golden
LICHT = {"W": [MULDE, (150, 165, 230), (235, 240, 255), (235, 240, 255)],
         "K": [MULDE, (150, 165, 230), (255, 225, 140), (255, 195, 50)]}
SCHIMMER = (135, 150, 215)                     # Schnee rings um den leuchtenden Engel
FLOCKE = (200, 210, 240)
STERN = (255, 240, 200)
STERNE = [(10, 0, 0, 51), (28, 0, 30, 85)]     # x, y, Phase, Periode (teilt 255: funkeln über die Naht)
MOND = (240, 230, 170)
FICHTEN = [(4, 2), (17, 1), (23, 2), (44, 1), (59, 1)]               # Mitte x, Höhe über dem Waldsaum
TANNE = (0, 105, 40)                           # halbe Tanne vorn am rechten Rand
HAUBE = (215, 225, 250)                        # Schnee auf Spitze und Ästen
STAMM = (33, 18, 7)

FARBEN = {"p": WEISS, "m": ROT, "h": HAUT, "a": (50, 25, 10), "s": GELB, "j": (0, 190, 70),
          "k": (90, 255, 90), "g": GELB, "b": (150, 0, 230)}

# Kind von der Seite (Blick nach rechts), 7 breit, der Körper in den Spalten 2–4
KOPF = ["...p...",
        "..mmm..",
        "..mmm..",
        "..hha..",
        "..hhh..",
        ".ssss.."]
STEHT = KOPF + ["..jjj..",
                "..jkj..",
                "..jgj..",
                "..bbb..",
                "..bbb.."]
SCHRITT = STEHT[:9] + ["..bbb..",
                       ".bb.bb."]
ARME_AUS = KOPF + ["gkjjjkg",
                   "..jjj..",
                   "..jjj..",
                   "..bbb..",
                   "..bbb.."]
# vorsichtig: balanciert mit den Armen, einmal so, einmal so
WACKELT = [KOPF + ["gkjjj..",
                   "..jjjkg",
                   "..jjj..",
                   "..bbb..",
                   ".bb.bb."],
           KOPF + ["..jjjkg",
                   "gkjjj..",
                   "..jjj..",
                   "..bbb..",
                   "..bbb.."]]
HOCKT = ["......."] * 2 + KOPF + ["gkjjjkg",
                                  "..jjj..",
                                  ".bb.bb."]
JUBEL = ["...p...",
         "g.mmm.g",
         "k.mmm.k",
         "k.hha.k",
         ".khhhk.",
         "..sss..",
         "..jjj..",
         "..jjj..",
         "..jjj..",
         "..bbb..",
         "..bbb.."]
# sitzt im Schnee (Blick nach rechts), Beine nach vorn
OBEN = KOPF + ["..jjj..",
               "..jkj..",
               "..jjkg."]
SITZT = OBEN + ["..bbbbbbb",
                "..bbbbbbb"]

# liegt im Schnee, von oben gesehen, Kopf links: Zeilen −1, 0, +1 um die Körpermitte, Spalte 0 = Bommel
LIEGT = [".mmahsjjjb",
         "pmmhhsjjjb",
         ".mmahsjjjb"]
# Arm (oben; unten gespiegelt) in sieben Stellungen, 0 = am Körper … 6 = schräg über dem Kopf,
# je 22,5 Grad weiter; (Spalte, Zeile), das letzte Feld ist der Handschuh
ARM = [[(6, -2), (7, -2), (8, -2), (9, -2)],
       [(6, -2), (7, -3), (8, -3)],
       [(6, -2), (7, -3), (8, -4)],
       [(6, -2), (6, -3), (7, -4), (7, -5)],
       [(6, -2), (6, -3), (6, -4), (6, -5)],
       [(6, -2), (6, -3), (5, -4), (5, -5)],
       [(6, -2), (5, -3), (4, -4)]]
BEIN = [[(10, -1), (11, -1), (12, -1)],        # Bein (oben; unten gespiegelt): zu, halb, weit
        [(10, -1), (11, -2), (12, -2)],
        [(10, -2), (11, -3), (12, -3)]]
ZUG = [0, 0, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 2, 1]                     # ein Zug: hinauf, kurz halten, zurück
# der Engel im Schnee (Kopf links): W Flügel, K Kopf und Leib, R Rock; Zeilen −5 … +5
ENGEL = ["....WWWWW....",
         "...WWWWWWW...",
         "....WWWWW..RR",
         ".....WWW..RRR",
         "..KK.KKKKRRRR",
         ".KKKKKKKKRRRR",
         "..KK.KKKKRRRR",
         ".....WWW..RRR",
         "....WWWWW..RR",
         "...WWWWWWW...",
         "....WWWWW...."]
SCHEIN = [(-2, -1), (-3, 0), (-1, 0), (-2, 1)]                       # Heiligenschein vor dem Kopf

AX = 23                                        # Spalte des Bommels, wenn das Kind liegt
MITTE = 9                                      # Zeile der Körpermitte im Liegen
FUSS = 10                                      # unterste Zeile des stehenden Kindes
X_FALL = AX + 10                               # linke Spalte der stehenden Figur vor dem Fallen
X_AUF = AX + 8                                 # … nach dem Aufstehen
X_SCHAUT = AX + 17                             # … beim Anschauen
FUNKEN = [(-6, -3), (1, 4), (11, -5), (1, -4), (-5, 3), (11, 5)]     # Funkeln um den Engel, zwei Gruppen

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
KOMMT = 2
DA = KOMMT + X_FALL + 6                        # ein Pixel je Bild von links herein
ARME, FAELLT, LANDET, RUDERT = DA + 5, DA + 13, DA + 21, DA + 27
ZUEGE = 4                                      # viermal hinauf und zurück
RUHT = RUDERT + ZUEGE * len(ZUG)
SETZT, SITZT_DA, HOCH, STEHT_DA = RUHT + 6, RUHT + 14, RUHT + 20, RUHT + 24
STEIGT = STEHT_DA + 4
SCHRITTE = 3                                   # drei große Schritte zu je drei Spalten, je 6 Bilder
DREHT = STEIGT + SCHRITTE * 6 + 4
LEUCHTET = DREHT + 4
DUNKEL = LEUCHTET + 34
GEHT = DUNKEL + 4
SCHNEIT_ZU = GEHT + 10                         # ab hier verblassen Engel und Spuren in drei Stufen
STUFE = 8
# Neuschnee: Flocken fallen nur am Ende der Runde und über die Naht hinweg (Start, Spalte, Zielzeile)
_z = random.Random(60)
FLOCKEN = [(DUNKEL - 2 + 3 * k, (5 + 23 * k) % 62 + 1, _z.randrange(4, 16)) for k in range(16)]
FALL = 0.4                                     # Zeilen je Bild


def gedreht(bild, zeilen, px, py, qx, qy, grad, farben):
    """Zeichnet die Figur um den Punkt (px, py) der Figur gegen den Uhrzeiger gedreht; der Punkt
    liegt im Bild bei (qx, qy)."""
    w = math.radians(grad)
    c, s = math.cos(w), math.sin(w)
    r = len(zeilen) + 3
    for y in range(int(qy) - r, int(qy) + r + 1):
        for x in range(int(qx) - r, int(qx) + r + 1):
            dx, dy = x - qx, y - qy
            sx, sy = math.floor(px + dx * c - dy * s + 0.5), math.floor(py + dx * s + dy * c + 0.5)
            if 0 <= sy < len(zeilen) and 0 <= sx < len(zeilen[sy]) and zeilen[sy][sx] != ".":
                bild.setze(x, y, farben[zeilen[sy][sx]])


def stellung(f):
    """Armstellung beim Rudern (0 … 6)."""
    if not RUDERT <= f < RUHT:
        return 0
    return ZUG[(f - RUDERT) % len(ZUG)]


def ort(f):
    """Linke Spalte der stehenden Figur (solange das Kind auf den Füßen ist)."""
    if f < DA:
        return X_FALL - (DA - f)
    if f < STEIGT:
        return X_FALL if f < LANDET else X_AUF
    if f < DREHT:
        t = f - STEIGT
        n = min(SCHRITTE, t // 6)
        return X_AUF + 3 * n + (0 if n == SCHRITTE else 2 if t % 6 < 3 else 3)   # Fuß vor, dann nachziehen
    return X_SCHAUT + max(0, f - GEHT)


def verweht(f):
    """Wie weit der Neuschnee Engel und Spuren zugedeckt hat: 0, ¼, ½, ¾, 1."""
    return min(4, max(0, (f - SCHNEIT_ZU) // STUFE + 1)) / 4 if f >= SCHNEIT_ZU else 0


def spuren(bild, f):
    """Fußstapfen: wo das Kind gegangen ist, bleibt alle vier Spalten ein Tritt (links, rechts versetzt)."""
    if f < KOMMT or verweht(f) == 1:
        return
    farbe = mischen(MULDE, FELD, verweht(f))
    hinein = ort(f) + 1 if f < LANDET else AX - 5                    # den Rest deckt der Engel zu
    hinaus = ort(f) + 1 if f >= STEIGT else -1
    for x in range(2, B, 4):
        if x <= hinein or AX + 14 <= x <= hinaus:
            bild.setze(x, FUSS + (x // 4) % 2, farbe)


def engel(bild, f):
    """Der Abdruck im Schnee: wächst mit dem Rudern, leuchtet auf, schneit zu."""
    if f < LANDET or verweht(f) == 1:
        return
    weit = 6 if f >= RUDERT + 7 else stellung(f)                     # so weit waren die Arme schon
    t, dauer = f - LEUCHTET, DUNKEL - LEUCHTET
    hell = min(3, t // 2 + 1, (dauer - 1 - t) // 2 + 1) if 0 <= t < dauer else 0
    for dy, zeile in enumerate(ENGEL):
        for dx, c in enumerate(zeile):
            if c == ".":
                continue
            if c == "W":                                             # Flügel: erst, wenn der Arm darüber war
                winkel = math.degrees(math.atan2(abs(dy - 5) - 1.5, dx - 6))
                if winkel > weit * 22.5 + 23:
                    continue
            if c == "R" and abs(dy - 5) - 1 > weit // 2:             # Rock: erst, wenn das Bein dort war
                continue
            farbe = LICHT["W" if c == "W" else "K"][hell]
            bild.setze(AX + dx, MITTE - 5 + dy, mischen(farbe, FELD, verweht(f)))
    if hell == 3:
        for dy, zeile in enumerate(ENGEL):                           # Schimmer auf dem Schnee ringsum
            for dx in range(-1, len(zeile) + 1):
                x, y = AX + dx, MITTE - 5 + dy
                if bild.hole(x, y) == FELD and any(
                        bild.hole(x + a, y + b) in (LICHT["W"][3], LICHT["K"][3])
                        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    bild.setze(x, y, SCHIMMER)
        for dx, dy in SCHEIN:                                        # Heiligenschein
            bild.setze(AX + dx, MITTE + dy, GOLD)
        for k, (dx, dy) in enumerate(FUNKEN):                        # Funkeln, zwei Gruppen im Wechsel
            if (t // 3) % 2 == k // 3:
                bild.setze(AX + dx, MITTE + dy, GELB if k % 2 else WEISS)


def flocken(bild, f):
    for start, x, ziel in FLOCKEN:
        y = (f - start) % 255 * FALL - 1
        if y <= ziel:
            bild.setze(x + round(math.sin((f - start) % 255 / 7 + x)), y, FLOCKE)


def liegend(bild, f):
    """Kind auf dem Rücken, von oben gesehen; Arme und Beine nach Stellung."""
    s = stellung(f)
    bild.figur(AX, MITTE - 1, LIEGT, FARBEN)
    for k, (x, y) in enumerate(ARM[s]):
        farbe = FARBEN["g" if k == len(ARM[s]) - 1 else "k"]
        bild.setze(AX + x, MITTE + y, farbe)
        bild.setze(AX + x, MITTE - y, farbe)
    for x, y in BEIN[min(s // 2, 2)]:
        bild.setze(AX + x, MITTE + y, FARBEN["b"])
        bild.setze(AX + x, MITTE - y, FARBEN["b"])


def kind(bild, f):
    if f < KOMMT:
        return
    oben = FUSS - 10
    if f < DA:                                                       # stapft von links herein
        bild.figur(ort(f), oben, SCHRITT if (f // 3) % 2 else STEHT, FARBEN)
    elif f < ARME:
        bild.figur(X_FALL, oben, STEHT, FARBEN)
    elif f < FAELLT:                                                 # breitet die Arme aus
        bild.figur(X_FALL, oben, ARME_AUS, FARBEN)
    elif f < LANDET:                                                 # kippt rücklings
        t = (f - FAELLT + 1) / (LANDET - FAELLT + 1)
        gedreht(bild, ARME_AUS, 1.5, 10.5, X_FALL + 1.5, FUSS + 0.5, 90 * t * t, FARBEN)
    elif f < SETZT:                                                  # liegt und rudert
        liegend(bild, f)
        if f < LANDET + 4:                                           # Schnee stiebt beim Aufprall
            t = f - LANDET
            for k, dx in enumerate((1, 4, 7, 10)):
                bild.setze(AX + dx + (k % 2), MITTE - 3 - t + (k % 2), WEISS)
                bild.setze(AX + dx + (k % 2), MITTE + 3 + t - (k % 2), WEISS)
    elif f < SITZT_DA:                                               # setzt sich auf
        t = (f - SETZT + 1) / (SITZT_DA - SETZT + 1)
        bild.figur(AX + 5, MITTE, SITZT[9:], FARBEN)
        gedreht(bild, OBEN, 3, 8.5, AX + 8, MITTE - 0.4, 90 * (1 - t), FARBEN)
    elif f < HOCH:
        bild.figur(AX + 5, MITTE - 9, SITZT, FARBEN)
    elif f < STEHT_DA:                                               # kommt auf die Füße
        bild.figur(X_AUF, oben, HOCKT, FARBEN)
    elif f < STEIGT:
        bild.figur(X_AUF, oben, ARME_AUS, FARBEN)
    elif f < DREHT - 4:                                              # steigt vorsichtig heraus
        bild.figur(ort(f), oben, WACKELT[0 if (f - STEIGT) % 6 < 3 else 1], FARBEN)
    elif f < DREHT:
        bild.figur(X_SCHAUT, oben, STEHT, FARBEN)
    elif f < GEHT:                                                   # dreht sich um, staunt, jubelt
        t = f - LEUCHTET
        if 6 <= t < DUNKEL - LEUCHTET - 4:
            bild.figur(X_SCHAUT, oben - (t // 3) % 2, JUBEL, FARBEN, spiegeln=True)
        else:
            bild.figur(X_SCHAUT, oben, STEHT, FARBEN, spiegeln=True)
    else:                                                            # stapft nach rechts hinaus
        bild.figur(ort(f), oben, SCHRITT if (f // 3) % 2 else STEHT, FARBEN)


def tanne(bild):
    """Halbe Tanne vorn am rechten Rand: alle drei Zeilen eine Spalte breiter, Schnee auf den Stufen."""
    for k in range(10):
        breit = min(3, k // 3 + 1)
        bild.rechteck(B - breit, 2 + k, breit, 1, HAUBE if k % 3 == 0 and k < 9 else TANNE)
    bild.setze(B - 1, 12, STAMM)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, STERN if (f + phase) % periode < periode - 10 else mischen(STERN, NACHTBLAU, 0.5))
        bild.rechteck(51, 0, 2, 1, MOND)                             # der Mond geht hinter dem Wald auf
        bild.rechteck(50, 1, 4, 1, MOND)
        bild.rechteck(0, 2, B, 1, WALD)                              # Waldsaum in der Ferne …
        for x, h in FICHTEN:                                         # … einzelne Fichten ragen heraus
            for k in range(h):
                bild.rechteck(x - k, 2 - h + k, 2 * k + 1, 1, WALD)
        bild.rechteck(0, 3, B, 13, FELD)
        spuren(bild, f)
        engel(bild, f)
        flocken(bild, f)
        kind(bild, f)
        tanne(bild)                                                  # steht vorn: das Kind geht dahinter hinaus
        liste.append(bild)
    return liste
