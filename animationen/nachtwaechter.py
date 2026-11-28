"""Nachtwächter: verschneite Dorfgasse bei Nacht, drei Häuser mit warm erleuchteten Fenstern, rechts
endet die Gasse am Waldsaum unter dem Mond. Der Nachtwächter – blauer Mantel mit Schulterkragen,
breiter Hut, Hellebarde in der einen, Laterne in der anderen Hand (ihr Schein liegt auf dem
Schnee) – kommt von links durch die Gasse. Hinter jedem Haus bleibt er stehen und ruft die Stunde
aus: Mund auf, zwei Wellen Klangbögen. Darauf gehen hinter ihm die Fenster aus, eins nach dem
anderen. Ist er rechts aus dem Bild, liegt das Dorf kurz dunkel; dann geht ein Fenster nach dem
anderen wieder an, und er kommt von links zur nächsten Runde. Die Runde schließt ohne Sprung –
255 Bilder.

Sparsam gezeichnet (26.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Häuser von der Traufseite als Rechtecke ohne Giebel
(gleiche Nachbarspalten), Dachschnee und Balken über die ganze Hausbreite, Fenster ohne Sprossen,
die oberen Fenster in denselben Spalten wie die unteren, ein gerader Waldsaum mit zwei gleichen
Fichtenspitzen (die zweite ist eine Kopie), ein Kamin (ein zweiter kostete 2,8 KB), zwei Sterne
(Perioden 51 und 85 teilen 255), kein Schneefall. Der Laternenschein liegt genau unter der
Laterne (keine neue Spalte). Kein Text.
"""
from basis import B, HAUT, HELLBLAU, NACHTBLAU, Bild, dimmen

NAME = "nachtwaechter"
TITEL = "Der Nachtwächter macht seine Runde"

KANTE = (215, 225, 250)                        # Schneekante am Boden und auf den Dächern
BODEN = (78, 90, 140)                          # darunter gedämpft (große Fläche)
STERN = (255, 240, 200)
STERNE = [(7, 0, 0, 51), (54, 1, 30, 85)]      # x, y, Phase, Periode (teilen 255)
MOND = (240, 230, 170)
DACHSCHNEE = (120, 130, 175)                   # Schnee auf der Dachfläche (gedämpft)
TRAUFE = (120, 28, 22)                         # Dachkante darunter
KAMIN = (150, 40, 30)
WALD = (0, 52, 26)                             # Waldsaum am Ende der Gasse
BALKEN = (49, 19, 0)                           # Holzbalken zwischen den Stockwerken
FENSTER = (255, 170, 30)                       # Fenster an: warm, dunkler als die Laterne
GLIMMT = (130, 70, 0)                          # … in zwei Stufen aus und an
DUNKEL = (10, 12, 44)                          # Fenster aus
MANTEL = (0, 60, 255)
HUT = (0, 40, 170)
STRUMPF = (150, 150, 175)
AUGE = (50, 25, 10)
MUND = (120, 0, 0)
STIEL = (150, 130, 90)                         # Schaft der Hellebarde: helles Holz (dunkles verschwände)
STAHL = (200, 200, 215)
BUEGEL = (90, 90, 100)
FLAMME = (255, 225, 70)
SCHEIN = (255, 225, 140)                       # Laternenschein auf dem Schnee
KLANG = HELLBLAU

BODEN_Y = 13
# Häuser: x0, Breite, Dachzeile (Schnee), Wandfarbe, Balkenzeile oder None,
# Fenster (linke Spalte, oberste Zeile, Höhe; alle 3 breit) von links nach rechts
HAEUSER = [(0, 16, 2, (62, 64, 80), None, [(3, 6, 4), (9, 6, 4)]),
           (16, 17, 0, (52, 70, 66), 5, [(20, 3, 2), (20, 6, 4), (26, 3, 2), (26, 6, 4)]),
           (33, 17, 3, (74, 58, 82), None, [(36, 7, 3), (42, 7, 3)])]
KAMINE = [(46, 1)]                             # x, oberste Zeile (Schneehaube), 2 breit
FICHTEN = [52, 57]                             # Spitzen über dem Waldsaum (die zweite ist eine Kopie)
HALT = [11, 28, 44]                            # hier (linke Kante der Figur) bleibt er stehen und ruft
RUF = 20                                       # Bilder je Halt

# Nachtwächter (Blick nach rechts), 10 breit, Zeilen 0 bis 12: s Stahl, p Schaft, m Hut und
# Schulterkragen, h Gesicht und Hände, a Auge, c Mantel, b Strümpfe; die Laterne kommt extra dazu
KOERPER = [".s........",
           "sss.......",
           "ss........",
           ".p.mmm....",
           ".pmmmmm...",
           ".p.hha....",
           ".p.hhh....",
           ".hmmmmm...",
           ".pcccccch.",
           ".pccccc...",
           ".pccccc..."]
BEINE = [[".p.b.b....", ".p.b.b...."], [".p.bbb....", ".p..b....."]]
FARBEN = {"s": STAHL, "p": STIEL, "m": HUT, "h": HAUT, "a": AUGE, "c": MANTEL, "b": STRUMPF}
LATERNE = [".k.", "yyy", "yyy"]
# Klangbögen vor dem Mund: (dx, dy) zur Bogenmitte
BOGEN = [[(0, -1), (0, 0), (0, 1)],
         [(2, -2), (3, -1), (3, 0), (3, 1), (2, 2)],
         [(5, -3), (6, -2), (6, -1), (6, 0), (6, 1), (6, 2), (5, 3)]]
WELLE = [1, 1, 2, 2, 3, 3, 3, 3, 0]            # so viele Bögen je Bild einer Welle


def ablauf():
    """Liefert je Bild (x0, ruf): linke Kante der Figur und Bild im Ruf (None = er geht)."""
    plan, x = [], -10.0
    for ziel in HALT + [B + 1]:
        while x < ziel:
            plan.append((int(x // 1), None))
            x += 0.5
        if ziel <= B:
            plan += [(ziel, t) for t in range(RUF)]
    return plan


PLAN = ablauf()
T_HALT = [PLAN.index((h, 0)) for h in HALT]
T_FORT = len(PLAN)                             # er ist aus dem Bild
T_AN = T_FORT + 10                             # danach gehen die Fenster wieder an
AN_FOLGE = [3, 6, 0, 5, 1, 7, 2, 4]            # Reihenfolge beim Wiederangehen (Nummern der Fenster)
assert T_AN + 4 * len(AN_FOLGE) <= 255         # alle Fenster sind wieder an, bevor die Runde endet


def fenster_farbe(nr, haus, k, f):
    """Farbe des Fensters nr (durchgezählt; das k-te seines Hauses) zum Bild f."""
    anzahl = len(HAEUSER[haus][5])
    aus = T_HALT[haus] + 7 + k * (10 // anzahl + 1)                 # während er ruft, eins nach dem anderen
    an = T_AN + 4 * AN_FOLGE.index(nr)
    if f < aus or f >= an + 2:
        return FENSTER
    if f < aus + 2 or f >= an:
        return GLIMMT
    return DUNKEL


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.kreis(61, 2, 2.2, MOND)
        bild.rechteck(50, 10, B - 50, 3, WALD)                       # Waldsaum, wo die Gasse endet
        for x in FICHTEN:
            bild.setze(x, 8, WALD)
            bild.rechteck(x - 1, 9, 3, 1, WALD)
        for kx, ky in KAMINE:
            bild.rechteck(kx, ky, 2, 1, KANTE)
            bild.rechteck(kx, ky + 1, 2, 1, KAMIN)
        nr = 0
        for haus, (x0, breite, dach_y, wand, balken, fenster) in enumerate(HAEUSER):
            bild.rechteck(x0, dach_y, breite, 1, KANTE)              # Dach von der Traufseite: Schnee, Kante
            bild.rechteck(x0, dach_y + 1, breite, 1, DACHSCHNEE)
            bild.rechteck(x0, dach_y + 2, breite, 1, TRAUFE)
            bild.rechteck(x0, dach_y + 3, breite, BODEN_Y - dach_y - 3, wand)
            if balken:
                bild.rechteck(x0, balken, breite, 1, BALKEN)
            for k, (fx, fy, hoch) in enumerate(fenster):
                bild.rechteck(fx, fy, 3, hoch, fenster_farbe(nr, haus, k, f))
                nr += 1
        bild.rechteck(0, BODEN_Y, B, 1, KANTE)
        bild.rechteck(0, BODEN_Y + 1, B, 2, BODEN)
        if f < len(PLAN):
            x0, t = PLAN[f]
            schritt = 0 if t is not None else (f // 4) % 2           # im Stehen beide Beine am Boden
            bild.figur(x0, 0, KOERPER + BEINE[schritt], FARBEN)
            if t is not None and 2 <= t < RUF:                       # ruft: Mund auf, zwei Wellen Klangbögen
                bild.setze(x0 + 5, 6, MUND)
                for bogen in BOGEN[:WELLE[(t - 2) % 9]]:
                    for dx, dy in bogen:
                        bild.setze(x0 + 8 + dx, 5 + dy, KLANG)
            bild.figur(x0 + 7, 9 + schritt, LATERNE, {"k": BUEGEL, "y": FLAMME})   # schaukelt im Schritt
            bild.rechteck(x0 + 7, BODEN_Y, 3, 1, SCHEIN)             # Laternenschein auf dem Schnee
        liste.append(bild)
    return liste
