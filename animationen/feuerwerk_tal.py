"""Feuerwerk im Tal: Silvesternacht im Schwarzwaldtal. Zwischen zwei bewaldeten Talflanken liegen
die Dörfer mit warmen Fenstern, dazwischen die Kirche. Um Mitternacht beginnt die Glocke im Turm zu
schwingen (der Klang geht in kleinen Bögen hinaus), aus den Dörfern steigen Raketen auf und öffnen
sich zu Blüten, Sternen und Goldregen, die sich unten im verschneiten Talgrund spiegeln; der Schnee
leuchtet kurz in ihrer Farbe auf. Nach dem Finale mit zwei Goldregen zugleich wird es wieder still –
255 Bilder, die Runde schließt ohne Sprung (Anfang und Ende sind das stille Tal).

Anders als feuerwerk.py (Stadt-Silhouette, große Kugeln, Jahreszahl): Tal mit Dörfern und Kirche,
kleine Blüten, Spiegelbild im Schnee, kein Text.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum sind die Blüten klein und um die senkrechte Achse gespiegelt (die
rechte Hälfte wiederholt die Spalten der linken), ihr Spiegelbild liegt in denselben Spalten, die
Flanken fallen in gleichen Stufen (rechts gespiegelt), alle Häuser bestehen aus denselben Spalten,
vier Sterne, kein Schneefall. Das linke Dorf ist die Vorlage für alle anderen Häuser: Über ihm
platzt nichts, sonst müsste die Matrix jedes weitere Haus neu speichern (das kostete je Rakete
rund 400 Bytes mehr) – links gehen die Blüten deshalb über der freien Wiese auf.
"""
import math

from basis import (B, GELB, GOLD, HELLBLAU, HELLGRUEN, LILA, ORANGE, PINK, ROT, TUERKIS, WEISS, Bild,
                   dimmen, mischen)

NAME = "feuerwerk_tal"
TITEL = "Silvester im Schwarzwaldtal"

HIMMEL = (0, 0, 16)
FLANKE = (0, 46, 26)                           # bewaldete Talflanken
GRAT = (70, 80, 120)                           # verschneite Oberkante
FERN = (0, 26, 34)                             # ferner Höhenzug hinter den Dörfern
DACH = (120, 130, 175)                         # verschneite Dächer
WAND = (40, 34, 52)
FENSTER = (255, 170, 40)
TURM = (72, 66, 92)
HELM = (150, 160, 205)
STUBE = (0, 0, 0)                              # Schallöffnung im Turm
GLOCKE = (255, 190, 0)
KLANG = (140, 105, 0)                          # Klang neben dem Turm: erst nah, dann ferner und schwächer
KLANG_FERN = (80, 60, 0)
RAKETE = (255, 235, 170)
KANTE = (110, 120, 165)                        # oberste Zeile des Talgrunds
SCHNEE = (46, 54, 96)
STERN = (255, 240, 200)
# Sterne (x, y, Phase, Periode): drei stehen in Spalten, die ohnehin eigens gespeichert werden (neben
# dem Turmhelm und über der rechten Flanke) und kosten dort fast nichts, der linke rund 1300 Bytes;
# wo die Blüten aufgehen, steht keiner
STERNE = [(8, 1, 0, 51), (38, 0, 20, 85), (58, 1, 40, 51), (62, 0, 10, 51)]

BODEN = 11                                     # ab hier Talgrund (Schnee), darin die Spiegelbilder
# Talflanken: (bis Spalte einschließlich, oberste Zeile) vom Bildrand aus; rechts genau gespiegelt,
# damit die Spalten der rechten Flanke die der linken wiederholen
FLANKE_STUFEN = [(1, 4), (3, 5), (5, 6), (7, 7), (9, 8)]
HOF = [".ddd.", "ddddd", "wfwfw"]              # Schwarzwaldhof mit großem Dach
HAUS = ["ddd", "wfw"]
TURM_BILD = ["..h..", ".hhh.", "ttttt", "tooot", "tooot", "ttttt", "ttttt", "ttttt", "ttttt"]
SCHIFF = HOF                                   # Kirchenschiff: gebaut wie der Hof (gleiche Spalten)
TURM_X = 33
# Das linke Dorf steht am Fuß der Flanke, darüber platzt nichts: seine Spalten sind die Vorlage, die
# Kirchenschiff und rechtes Dorf nur wiederholen. Die Blüten links öffnen sich über der freien Wiese.
GEBAEUDE = [(10, HAUS), (14, HOF), (TURM_X, TURM_BILD), (TURM_X + 5, SCHIFF), (45, HAUS), (49, HOF)]
FARBEN = {"d": DACH, "w": WAND, "f": FENSTER, "t": TURM, "h": HELM, "o": STUBE}
EINZELHOEFE = [(59, 8)]                        # einsames Licht an der rechten Flanke

LAEUTEN_AB, LAEUTEN_BIS, SCHWUNG = 6, 246, 15  # die Glocke schwingt (Periode in Bildern), 16 volle Schwünge
STEIG = 9                                      # so viele Bilder steigt eine Rakete
# Arten: Winkel der rechten Hälfte in Grad (-90 = nach oben; die linke Hälfte ist das Spiegelbild),
# Radius, Fallen, Dauer in Bildern
ARTEN = {"bluete": ((-90, -45, 0, 45, 90), 3.5, 0.008, 20),          # acht Blütenblätter um eine Mitte
         "stern": ((-90, -30, 30, 90), 4.0, 0.006, 20),              # sechs lange Strahlen
         "weide": ((-90, -50, -10), 3.4, 0.022, 26)}                 # Goldregen, der herabsinkt
# Raketen: Start, Spalte am Boden, Spalte der Blüte, Höhe der Blüte, Farbe, Farbe der Mitte, Art.
# Links platzen sie in den Spalten 23 bis 28 (über der Wiese; vom linken Dorf oder von der Kirche
# her schräg hinauf), rechts in 44 bis 52 über dem Dorf. Die letzte ist bei Bild 232 verloschen.
RAKETEN = [(12, 51, 51, 3, ROT, GELB, "bluete"), (26, 22, 27, 3, HELLBLAU, WEISS, "stern"),
           (39, 46, 46, 4, GOLD, GELB, "weide"), (50, 20, 24, 4, PINK, WEISS, "bluete"),
           (60, 52, 52, 3, HELLGRUEN, GELB, "stern"), (69, 30, 28, 4, LILA, PINK, "bluete"),
           (78, 49, 49, 4, TUERKIS, WEISS, "bluete"), (87, 20, 24, 4, GOLD, GELB, "weide"),
           (96, 45, 45, 3, PINK, GELB, "stern"), (104, 27, 27, 3, ROT, GELB, "bluete"),
           (112, 50, 50, 4, HELLBLAU, WEISS, "bluete"), (120, 20, 24, 3, HELLGRUEN, GELB, "stern"),
           (128, 44, 44, 3, GOLD, GELB, "weide"), (136, 30, 28, 3, TUERKIS, WEISS, "bluete"),
           (144, 51, 51, 4, ROT, GELB, "stern"), (152, 21, 24, 4, GELB, WEISS, "bluete"),
           (159, 45, 45, 4, LILA, PINK, "bluete"),
           # Finale: dichter, zum Schluss zwei Goldregen zugleich
           (166, 28, 28, 3, PINK, WEISS, "bluete"), (169, 51, 51, 3, TUERKIS, WEISS, "stern"),
           (175, 20, 24, 4, HELLGRUEN, GELB, "bluete"), (178, 46, 46, 3, ROT, GELB, "bluete"),
           (185, 27, 27, 3, WEISS, HELLBLAU, "stern"), (187, 51, 51, 4, GELB, WEISS, "bluete"),
           (197, 25, 25, 3, GOLD, GELB, "weide"), (197, 46, 46, 3, GOLD, GELB, "weide")]


def _stufe(h):
    """Helligkeit auf deutliche Stufen (feine Abstufungen zeigt die Matrix nicht)."""
    return 1.0 if h > 0.85 else 0.7 if h > 0.55 else 0.45 if h > 0.3 else 0.25 if h > 0.15 else 0.0


def _flanke(x):
    """Oberste Zeile der Talflanke in Spalte x (None: dort ist offenes Tal)."""
    for bis, zeile in FLANKE_STUFEN:
        if min(x, B - 1 - x) <= bis:
            return zeile
    return None


def landschaft(bild, f):
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.rechteck(0, 9, B, 2, FERN)                                  # ferner Höhenzug schließt das Tal
    for x in range(B):
        oben = _flanke(x)
        if oben is not None:
            bild.rechteck(x, oben + 1, 1, BODEN - oben - 1, FLANKE)
            bild.setze(x, oben, GRAT)
    for x, y in EINZELHOEFE:
        bild.setze(x, y, FENSTER)


def doerfer(bild, f):
    for x, zeilen in GEBAEUDE:
        bild.figur(x, BODEN - len(zeilen), zeilen, FARBEN)
    # Glocke: oben aufgehängt, der Körper schwingt nach links und rechts
    s = 0
    if LAEUTEN_AB <= f < LAEUTEN_BIS:
        t = (f - LAEUTEN_AB) % SCHWUNG
        s = 1 if 2 <= t <= 6 else -1 if 9 <= t <= 13 else 0
        for seite, ab in ((1, 2), (-1, 9)):                          # Anschlag: der Klang geht zur Seite hinaus
            if ab <= t < ab + 4:
                weit = 2 if t < ab + 2 else 4
                bild.rechteck(TURM_X + 2 + seite * (2 + weit), 5, 1, 2, KLANG if weit == 2 else KLANG_FERN)
    bild.setze(TURM_X + 2, 5, GLOCKE)
    bild.setze(TURM_X + 2 + s, 6, GLOCKE)


def funken(x, cy, farbe, farbe2, art, k):
    """Funken einer Blüte k Bilder nach dem Platzen: Liste (x, y, Farbe, Helligkeit). Immer paarweise
    links und rechts der Mitte, damit die rechte Hälfte die Spalten der linken wiederholt."""
    if k == 0:                                                       # Blitz
        return [(x + dx, cy + dy, WEISS, 1.0) for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1))]
    winkel, radius, fall, dauer = ARTEN[art]
    hell = 1.0 if k <= 9 else 1 - (k - 9) / (dauer - 9) * 0.8
    if art == "weide":
        c = GELB if k < 5 else GOLD if k < 19 else ORANGE
        spur = ((0, 1.0, 1.0), (2, 1.0, 0.6), (4, 1.0, 0.3))         # Rückblick, Anteil am Radius, Helligkeit
    else:
        c = mischen(farbe, WEISS, 0.5) if k < 3 else farbe
        spur = ((0, 1.0, 1.0), (0, 0.55, 0.5)) if art == "stern" or k <= 9 else ((0, 1.0, 1.0),)
    liste = []
    for i, grad in enumerate(winkel):
        if k >= dauer - 8 and (i + k // 2) % 2:                      # verlöschen funkelnd
            continue
        w = math.radians(grad)
        for zurueck, anteil, h in spur:
            kk = k - zurueck
            if kk < 0:
                continue
            r = radius * (1 - math.exp(-(kk + 0.5) / 2.6)) * anteil
            dx = round(r * math.cos(w) * 1.15)
            y = round(cy + r * math.sin(w) * 0.85 + fall * kk * kk)
            liste.append((x + dx, y, c, hell * h))
            if dx:
                liste.append((x - dx, y, c, hell * h))
    if art != "weide" and 1 <= k <= (11 if art == "bluete" else 5):
        liste.append((x, cy, farbe2, 1.0))                           # Blütenmitte
    return liste


def feuerwerk(f):
    """Alle Lichtpunkte am Himmel zum Bild f (x, y, Farbe, Helligkeit) und der Schein des frischesten
    Blitzes auf dem Schnee (Stärke 0, 1 oder 2 und seine Farbe)."""
    punkte, schein = [], (0, WEISS)
    for start, x0, x, cy, farbe, farbe2, art in RAKETEN:
        t = f - start
        if t < 0 or t >= STEIG + ARTEN[art][3]:
            continue
        if t < STEIG:                                                # steigt: schnell los, oben langsamer
            def ort(tt):
                s = 1 - (1 - max(0.0, tt) / STEIG) ** 2
                return round(x0 + (x - x0) * s), round(9 - (9 - cy) * s)
            kopf = ort(t)
            if ort(t - 1.5) != kopf:
                punkte.append((*ort(t - 1.5), GOLD, 0.45))
            punkte.append((*kopf, RAKETE, 1.0))
        else:
            k = t - STEIG
            punkte += funken(x, cy, farbe, farbe2, art, k)
            stark = 2 if k < 2 else 1 if k < 5 else 0
            if stark > schein[0]:
                schein = (stark, GOLD if art == "weide" else farbe)
    return punkte, schein


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        punkte, (stark, farbe) = feuerwerk(f)
        landschaft(bild, f)
        for x, y, c, h in punkte:
            if y < BODEN and _stufe(h):
                bild.setze(x, y, dimmen(c, _stufe(h)))
        doerfer(bild, f)
        # Talgrund: Schnee, im Schein eines frischen Blitzes leicht gefärbt
        bild.rechteck(0, BODEN, B, 1, mischen(KANTE, farbe, stark * 0.07))
        bild.rechteck(0, BODEN + 1, B, 15 - BODEN, mischen(SCHNEE, farbe, stark * 0.07))
        for x, y, c, h in punkte:                                    # Spiegelbild, auf halbe Höhe gestaucht
            if y < BODEN - 1 and _stufe(h) >= 0.7:
                bild.setze(x, BODEN + (BODEN - 2 - y) // 2, mischen(SCHNEE, c, 0.6 * _stufe(h)))
        liste.append(bild)
    return liste
