"""Familie singt: Heiligabend zu Hause. Links steht der Christbaum mit Stern und flackernden Kerzen,
daneben singen Mama (blond, rotes Kleid), das Kind und Papa (Nikolausmütze, blauer Pulli) von vorn,
die Münder gehen im Takt auf und zu. Opa mit weißem Haar und Bart hält die Gitarre vor dem Bauch,
die Schlaghand fährt über die Saiten, der Hals ragt schräg nach rechts oben; bunte Noten steigen
über dem Kind und neben der Gitarre auf. Rechts sitzt der weiße Hund mit braunem Schlappohr und
wedelt; dann hebt er die Schnauze und heult zweimal lang mit (hellblaue Wellen steigen auf), das
Kind reißt die Arme hoch und hüpft. Danach senkt er den Kopf, wedelt wieder und alle singen weiter.
Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert; gleiche Nachbarspalten kosten fast nichts, ein einzelner
Punkt mitten in einer Fläche dagegen viel. Darum: einfarbige Wand ohne Bodenzeile (die Figuren
stehen auf dem unteren Rand), der Baum ein glatter Kegel, rechts wie links, die Kerzen auf den
Stufenkanten (Kugeln mitten im Grün kosteten 0,8 KB je Paar). Bei den Sängern sind die drei
Kopfspalten gleich: der Mund geht über die ganze Breite (ein Mundpunkt in der Mitte kostete
3,3 KB), Mama ohne Dutt. Opas Kopf sitzt genau über dem Korpus, die Schlaghand ist so breit wie
der Kopf; der Hals ist eine Schräge vor der leeren Wand (jede Spalte ist die vorige, um eine
Zeile verschoben – fast umsonst), ohne Greifhand (2,4 KB). Beim Hund sitzt das Ohr an der
Oberkante der Spalte. Höchstens zwei Noten zugleich. Alle Takte teilen 255 (Silbe 5, Anschlag 15,
Kerzen 15 und 17, Note alle 17 Bilder).

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange. Darum ist die Gitarre gleich
orange mit hellem Hals, der Hund weiß mit dunklem Ohr, die Haut blass wie HAUT.
"""
import math

from basis import GELB, GOLD, HAUT, HELLBLAU, PINK, ROT, TUERKIS, WEISS, Bild

NAME = "familie_singt"
TITEL = "Familie singt am Christbaum"
MODELL = "Fable xhigh"

RUNDE = 255
WAND = (14, 8, 36)
MUND = (70, 0, 10)

# ── Christbaum (links): glatter Kegel, rechts wie links ────────────
BAUM_X = 4
TANNE = (0, 120, 30)
STUFEN = [0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4]                  # halbe Breite der Zeilen 2 bis 15
KERZEN = [(2, 6, 0, 15), (3, 9, 6, 17), (4, 12, 3, 15)]              # Abstand zur Mitte, Zeile, Phase, Periode

# ── Sänger (von vorn; die drei Kopfspalten sind gleich, der Mund geht über die ganze Breite) ──
BLOND = (255, 200, 40)
BLAUER_PULLI = (0, 70, 255)
HOSE = (70, 70, 110)
MAMA_X, KIND_X, PAPA_X = 12, 19, 24
MAMA = [".yyy.", ".yyy.", ".hhh.", ".hhh.", ".mmm.", ".rrr.", ".rrr.", ".rrr.", ".rrr.", "rrrrr",
        "rrrrr", "rrrrr"]                                                                              # ab Zeile 4
PAPA = ["rrr", "rrr", "www", "hhh", "hhh", "mmm", "bbb", "bbb", "bbb", "bbb", "ggg", "ggg", "ggg"]    # ab Zeile 3
KIND = ["yyy", "hhh", "hhh", "mmm", "ttt", "ttt", "ggg"]                                              # ab Zeile 9
ARM = ["h", "t", "t"]                          # Kind jubelt: Arme hoch, neben dem Kopf

# ── Opa mit Gitarre (Kopf, Jacke, Korpus und Füße in denselben drei Spalten) ──
OPA_X = 35                                     # Mitte
JACKE = (0, 150, 60)
DECKE = (230, 110, 0)                          # Gitarre: orange Decke, heller Hals
HALS = (190, 150, 90)
ANSCHLAG = [0, 0, 1, 2, 3, 3, 2, 1, 0, 0, 1, 2, 3, 2, 1]             # Zeile der Schlaghand auf dem Korpus, 15 Bilder

# ── Hund (Blick nach links) ────────────────────────────────────────
HUND_X = 50
FELL = (235, 225, 200)
OHR = (120, 50, 0)
NASE = (80, 25, 0)
AUGE = (20, 10, 0)
SITZT = ["..wwe..", "nwawe..", "wwwww..", "..www..", "..www..", "..wwwww", "..wwwww", "..wwwww"]     # ab Zeile 8
HEULT = ["n......", "ww.....", ".ww....", "..awe..", "..wwe..", "..www..", "..www..", "..www..",
         "..wwwww", "..wwwww", "..wwwww"]                                                             # ab Zeile 5
HEBEN, HEUL1, PAUSE, HEUL2, SENKEN = 94, 98, 142, 150, 200

# ── Noten ──────────────────────────────────────────────────────────
NOTE = [".xx", ".x.", "xx.", "xx."]
NOTEN_TAKT, NOTEN_LEBEN = 17, 30
BAHNEN = [(18, 4), (29, 6)]                    # x und oberste Zeile beim Start: über dem Kind, zwischen Papa und Gitarre
NOTENFARBEN = [GELB, PINK, TUERKIS, (255, 90, 0), (170, 0, 255)]
WELLE = (["x.x.", ".x.x"], [".x.x", "x.x."])


def heult(f):
    return HEUL1 <= f < PAUSE or HEUL2 <= f < SENKEN


def baum(bild, f):
    for k, halb in enumerate(STUFEN):
        bild.rechteck(BAUM_X - halb, 2 + k, 2 * halb + 1, 1, TANNE)
    bild.setze(BAUM_X, 0, GELB)                                      # Stern
    bild.rechteck(BAUM_X - 1, 1, 3, 1, GELB)
    for dx, y, phase, periode in KERZEN:                             # Flammen an den Stufen, flackern paarweise
        farbe = GELB if (f + phase) % periode < periode * 0.6 else GOLD
        bild.setze(BAUM_X - dx, y, farbe)
        bild.setze(BAUM_X + dx, y, farbe)


def mama(bild, f):
    auf = f % 15 < 9
    bild.figur(MAMA_X, 4, MAMA, {"y": BLOND, "h": HAUT, "m": MUND if auf else HAUT, "r": ROT})


def kind(bild, f):
    farben = {"y": (255, 90, 0), "h": HAUT, "t": TUERKIS, "g": HOSE, "m": MUND}
    if heult(f):                                                     # Arme hoch, hüpft
        y = 9 - (f // 5) % 2
        bild.figur(KIND_X - 1, y + 1, ARM, farben)
        bild.figur(KIND_X + 3, y + 1, ARM, farben)
    else:
        y = 9
        farben["m"] = MUND if f % 5 < 3 else HAUT
    bild.figur(KIND_X, y, KIND, farben)
    bild.rechteck(KIND_X, 15, 3, 1, HOSE)


def papa(bild, f):
    auf = f % 15 in (0, 1, 2, 3, 8, 9, 10, 11)
    bild.figur(PAPA_X, 3, PAPA, {"r": ROT, "w": WEISS, "h": HAUT, "m": MUND if auf else HAUT,
                                 "b": BLAUER_PULLI, "g": HOSE})


def opa(bild, f):
    x = OPA_X
    bild.rechteck(x - 1, 5, 3, 1, WEISS)                             # Haar
    bild.rechteck(x - 1, 6, 3, 1, HAUT)
    bild.rechteck(x - 1, 7, 3, 2, WEISS)                             # Bart
    bild.rechteck(x - 1, 9, 3, 2, JACKE)
    bild.rechteck(x - 1, 15, 3, 1, HOSE)
    bild.rechteck(x - 2, 11, 4, 4, DECKE)                            # Gitarre: Korpus vor dem Bauch
    bild.rechteck(x - 3, 12, 1, 2, DECKE)
    for k in range(6):                                               # Hals steigt schräg nach rechts
        bild.setze(x + 2 + k, 10 - k, HALS)
    bild.rechteck(x + 8, 3, 1, 2, DECKE)                             # Kopfplatte
    bild.rechteck(x - 1, 11 + ANSCHLAG[f % 15], 3, 1, HAUT)          # Schlaghand fährt über die Saiten


def hund(bild, f):
    farben = {"w": FELL, "n": NASE, "e": OHR, "a": AUGE}
    x = HUND_X
    if heult(f):
        bild.figur(x, 5, HEULT, farben)
        bild.setze(x + 7, 15, FELL)                                  # Rute liegt still
    else:
        hoch = HEBEN <= f < SENKEN + 4
        bild.figur(x, 7 if hoch else 8, SITZT, farben)
        bild.rechteck(x + 2, 15, 5, 1, FELL)
        bild.setze(x + 7, 15 - (0 if hoch else f % 5 < 2), FELL)     # wedelt


def noten(bild, f):
    for i in range(RUNDE // NOTEN_TAKT):
        t = (f - i * NOTEN_TAKT) % RUNDE
        if t >= NOTEN_LEBEN:
            continue
        x, y = BAHNEN[i % 2]
        x += round(math.sin(t / 5))
        bild.figur(x, y - t // 3, NOTE, {"x": NOTENFARBEN[i % 5]})


def heulen(bild, f):
    """Hellblaue Wellen steigen von der Schnauze schräg nach links oben."""
    for start in (HEUL1, HEUL2):
        dauer = (PAUSE if start == HEUL1 else SENKEN) - start
        for k in range(dauer // 14):
            t = f - start - 2 - k * 14
            if 0 <= t < 14:
                bild.figur(HUND_X - 2 - t // 3, 3 - t // 4, WELLE[(t // 2) % 2], {"x": HELLBLAU})


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        baum(bild, f)
        mama(bild, f)
        kind(bild, f)
        papa(bild, f)
        opa(bild, f)
        hund(bild, f)
        noten(bild, f)
        heulen(bild, f)
        liste.append(bild)
    return liste
