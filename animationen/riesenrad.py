"""Riesenrad: Auf dem Weihnachtsmarkt dreht sich zwischen zwei Buden ein kleines Riesenrad. An der
Felge laufen zwölf Lichter mit um, unter jedem zweiten hängt eine bunte Gondel mit Fahrgästen, und
die sechs Gondeln schaukeln beim Fahren leicht hin und her. In der roten Gondel sitzt eine Familie
(Vater, Mutter, in der Mitte das Kind mit gelber Mütze); kommt sie oben an, winken Vater und Mutter
im Wechsel herunter, und das Kind unten neben dem Einstieg winkt zurück. Die Lichterketten der
Buden wechseln die Farbe, zwei Sterne funkeln – 255 Bilder, das Rad dreht sich genau zweimal, die
Runde geht ohne Sprung in sich über (Schaukeln und Lichterkette laufen im 17er-Takt, die Sterne im
51er- und 85er-Takt, alles Teiler von 255; gewinkt wird nur oben, nie an der Naht).

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Das Rad kostet in jedem Bild gut zwei Drittel davon (jede
seiner 17 Spalten ist anders). Darum nur drei Speichen statt sechs (sechs kosten 13 Bytes je Bild
mehr), Gondeln als schlichte Klötze, drei Spalten breit, der Einstieg verdeckt das untere Viertel
des Rades, die rechte Bude ist eine genaue Kopie der linken (Markise und Lichterkette im
Zweierraster), das Kind unten hat drei gleiche Spalten, und es gibt nur zwei Sterne in Spalten, in
denen sie wenig kosten. Die Lage zählt: Die linke Bude braucht zwei leere Spalten davor, sonst
kostet sie 7 Bytes je Bild mehr; ein Stern kostet je nach Spalte 2 bis 11 Bytes je Bild.
"""
import math

from basis import B, GELB, HAUT, NACHTBLAU, PINK, ROT, WEISS, Bild, dimmen

NAME = "riesenrad"
TITEL = "Riesenrad auf dem Weihnachtsmarkt"

RUNDE = 255
UMLAEUFE = 2                                   # volle Umdrehungen je Runde
CX, CY, R = 32, 8, 8                           # Rad: Mitte und Radius (Zeilen 0 bis 16, unten verdeckt)
GONDELN = 6
SPEICHEN = 3                                   # zu jeder zweiten Gondel
LICHTER = 12                                   # Lichter an der Felge, jedes zweite trägt eine Gondel
EINSTIEG_Y, EINSTIEG_HALB = 13, 10             # Einstieg vor dem Rad: oberste Zeile, halbe Breite
TAKT = 17                                      # Bilder je Schwung der Gondeln und je Farbe der Lichterkette
WINK_TAKT = 3                                  # Bilder je Armstellung beim Winken
OBEN = 0.7                                     # die Familie winkt, solange sie so nah am höchsten Punkt ist

KANTE = (215, 225, 250)                        # Schnee
STAHL = (40, 55, 120)                          # Felge und Speichen: gedämpftes Stahlblau
MAST = (70, 90, 150)                           # der Mast steht still, etwas heller
LICHT = (255, 200, 90)                         # warmes Gold: satter als Gesichter, blasser als die gelbe Gondel
HOLZ = (41, 22, 7)
FENSTER = (150, 85, 20)                        # warm erleuchtet, gedämpft (große Fläche)
CREME = (255, 215, 150)
DACH = (150, 0, 20)                            # Dach über dem Einstieg
BLAU = (0, 110, 255)
EISBLAU = (0, 200, 255)
GRUEN = (0, 190, 60)
MINT = (0, 220, 120)
HOSE = (41, 27, 15)
GONDEL_FARBEN = [ROT, BLAU, GELB, GRUEN, PINK, EISBLAU]
# Fahrgäste je Gondel: (Spalte −1…1, Mütze, Gesicht). Die Familie sitzt in Gondel 0, ihr Kind in
# der Mitte schaut nur mit der gelben Mütze über den Rand; sonst abwechselnd Paare und Einzelne.
GAESTE = [[(-1, BLAU, HAUT), (0, None, GELB), (1, MINT, HAUT)],
          [(-1, GELB, HAUT), (1, GELB, HAUT)],
          [(0, ROT, HAUT)],
          [(-1, PINK, HAUT), (1, PINK, HAUT)],
          [(0, EISBLAU, HAUT)],
          [(-1, ROT, HAUT), (1, ROT, HAUT)]]
BUDEN_X, BUDE_B, BUDE_Y = (2, 50), 13, 8       # zwei gleiche Buden: linke Kanten, Breite, oberste Zeile
KETTE = [GELB, ROT, EISBLAU, PINK, GRUEN]      # Farben der Lichterkette, 15 Wechsel je Runde
STERN = (255, 240, 200)
STERNE = [(19, 2, 0, 51), (48, 4, 20, 85)]     # x, y, Phase, Periode (Teiler von 255)
KIND_X, KIND_Y = 45, 10                        # das Kind unten rechts neben dem Einstieg
KIND = ["mmm", "hhh", "jjj", "jjj", "bbb"]     # drei gleiche Spalten
KIND_FARBEN = {"m": PINK, "h": HAUT, "j": (170, 0, 255), "b": HOSE}

# Felge: alle Bildpunkte im Abstand R von der Mitte, nach Winkel sortiert (Bildschirm: y nach unten)
FELGE = sorted((math.atan2(dy, dx) % (2 * math.pi), dx, dy)
               for dx in range(-R, R + 1) for dy in range(-R, R + 1) if 57 <= dx * dx + dy * dy <= 71)


def auf_felge(winkel):
    """Der Felgenpunkt, der dem Winkel am nächsten liegt."""
    w = winkel % (2 * math.pi)
    _, dx, dy = min(FELGE, key=lambda p: min(abs(p[0] - w), 2 * math.pi - abs(p[0] - w)))
    return dx, dy


def drehwinkel(f):
    """Winkel der Gondel 0 (Familie): bei f = 0 ganz unten hinter dem Einstieg (Bildschirmwinkel
    90°), dann im Uhrzeigersinn; nach 255 Bildern genau UMLAEUFE volle Umdrehungen."""
    return math.pi / 2 + 2 * math.pi * UMLAEUFE * f / RUNDE


def familie_oben(f):
    return math.sin(drehwinkel(f)) < -OBEN


def speiche(bild, w):
    """Speiche von der Nabe bis kurz vor die Felge."""
    c, s = math.cos(w), math.sin(w)
    if abs(c) >= abs(s):
        for i in range(1, round((R - 1) * abs(c)) + 1):
            bild.setze(CX + (i if c > 0 else -i), CY + round(i * s / abs(c)), STAHL)
    else:
        for i in range(1, round((R - 1) * abs(s)) + 1):
            bild.setze(CX + round(i * c / abs(s)), CY + (i if s > 0 else -i), STAHL)


def rad(bild, f):
    """Felge, Speichen, Mast und Nabe; die Lichter laufen mit dem Rad um."""
    a = drehwinkel(f)
    for _, dx, dy in FELGE:
        bild.setze(CX + dx, CY + dy, STAHL)
    for k in range(SPEICHEN):
        speiche(bild, a + k * 2 * math.pi / SPEICHEN)
    bild.rechteck(CX, CY + 1, 1, EINSTIEG_Y - CY - 1, MAST)
    bild.setze(CX, CY, LICHT)
    for k in range(LICHTER):
        dx, dy = auf_felge(a + k * 2 * math.pi / LICHTER)
        bild.setze(CX + dx, CY + dy, LICHT)


def gondeln(bild, f):
    """Die Gondeln hängen unter jedem zweiten Licht: Mützen, Gesichter, darunter die Wanne, deren
    untere Zeile hin- und herschwingt (jede Gondel um sechs Bilder versetzt)."""
    a = drehwinkel(f)
    for k in range(GONDELN):
        dx, dy = auf_felge(a + k * 2 * math.pi / GONDELN)
        x, y = CX + dx, CY + dy
        schaukel = max(-1, min(1, round(1.3 * math.sin(2 * math.pi * (f + k * 6) / TAKT))))
        bild.rechteck(x - 1, y + 3, 3, 1, GONDEL_FARBEN[k])
        bild.rechteck(x - 1 + schaukel, y + 4, 3, 1, GONDEL_FARBEN[k])
        for gx, muetze, gesicht in GAESTE[k]:
            bild.setze(x + gx, y + 1, muetze)
            bild.setze(x + gx, y + 2, gesicht)
        if k == 0 and familie_oben(f):                               # Vater und Mutter winken im Wechsel
            hoch = (f // WINK_TAKT) % 2
            bild.setze(x - 2, y + 1 if hoch else y + 2, WEISS)
            bild.setze(x + 2, y + 2 if hoch else y + 1, WEISS)


def einstieg(bild):
    """Einstieg vor dem Rad: rotes Dach über einem hellen Band, verdeckt die unteren Gondeln."""
    bild.rechteck(CX - EINSTIEG_HALB, EINSTIEG_Y, 2 * EINSTIEG_HALB + 1, 1, DACH)
    bild.rechteck(CX - EINSTIEG_HALB, EINSTIEG_Y + 1, 2 * EINSTIEG_HALB + 1, 1, FENSTER)


def bude(bild, x0, f):
    """Bude: Lichterkette auf dem verschneiten Dach, gestreifte Markise (steht links und rechts
    eine Spalte über), darunter das helle Fenster und die Theke."""
    lampe = KETTE[(f // TAKT) % len(KETTE)]
    for k in range(BUDE_B):
        x = x0 + k
        bild.setze(x, BUDE_Y, lampe if k % 2 == 0 else KANTE)
        bild.setze(x, BUDE_Y + 1, ROT if k % 2 == 0 else CREME)
        if 0 < k < BUDE_B - 1:
            bild.rechteck(x, BUDE_Y + 2, 1, 3, FENSTER)
            bild.rechteck(x, BUDE_Y + 5, 1, 2, HOLZ)


def kind(bild, f):
    """Das Kind am Boden winkt zurück, solange die Familie oben ist."""
    bild.figur(KIND_X, KIND_Y, KIND, KIND_FARBEN)
    if familie_oben(f):
        bild.setze(KIND_X - 1, KIND_Y + (f // WINK_TAKT) % 2, WEISS)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        for x0 in BUDEN_X:
            bude(bild, x0, f)
        rad(bild, f)
        gondeln(bild, f)
        einstieg(bild)
        bild.rechteck(0, 15, B, 1, KANTE)                            # Schnee am Boden, auch vor dem Einstieg
        kind(bild, f)
        liste.append(bild)
    return liste
