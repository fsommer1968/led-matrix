"""Kinderkarussell: Groß und nah steht ein kleines Karussell auf dem Weihnachtsmarkt, rot-weiß
gestreiftes Dach mit goldenem Knauf und einer Lichterkante, in der Mitte die goldene Säule. Darauf
ein rotes Feuerwehrauto mit Blaulicht, ein weißes Pferd und ein weißer Schwan, auf jedem sitzt ein
Kind. Erst steht das Karussell, dann läuft es an, dreht sich zweimal und bremst wieder ab, bis
alles wie am Anfang steht. Vorn ziehen die Figuren von links nach rechts vorbei, und die Kinder
winken; hinten fahren sie klein und gedämpft hinter der Säule zurück; das Pferd wippt. Die
Lampengruppen der Lichterkante wechseln im Lauf, umso schneller, je schneller es dreht; im Stand
leuchten alle. Vor dem Karussell stehen links und rechts die Eltern und winken zurück, sobald ihr
Kind vorn vorbeikommt – 255 Bilder; Anfang und Ende stehen still, Winken und Blaulicht laufen im
5er-Takt (teilt 255), die Runde geht ohne Sprung in sich über.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein flaches Dach (abgerundete Ecken kosteten 30 Bytes
je Bild, eine Dachstufe 40), Streifen und Lampen im selben Sechserraster, je zwei Nachbarspalten
gleich; die Lampen schalten in zwei Gruppen statt einzeln zu flimmern. Säule, Kinder und Eltern
aus gleichen Spalten, die Figuren so gezeichnet, dass Nachbarspalten oft gleich sind, hinten nur
kleine Schattenrisse, keine Sterne, kein Schneefall. Die Bühne ist sehr dunkles Holz auf einem
roten Rand (Braun leuchtet auf den LEDs sonst orange), Gesichter in blasser Haut.
"""
import math

from basis import B, BLAU, GELB, GOLD, HAUT, HELLBLAU, NACHTBLAU, ORANGE, PINK, ROT, WEISS, Bild, dimmen

NAME = "kinderkarussell"
TITEL = "Kinderkarussell"
MODELL = "Opus 5.5 hoch"

N = 255
UMDREHUNGEN = 2
RUHE_ANFANG, ANLAUF, AUSLAUF, RUHE_ENDE = 22, 55, 55, 20      # Bilder: steht, läuft an, bremst, steht
LINKS, RECHTS = 6, 57                          # Dach und Bühne
CX, R = 31.5, 21                               # Mitte des Karussells, Radius der Bahn
VORN_Y, HINTEN_Y = 11, 9                       # unterste Zeile der Figuren vorn und hinten
HINTEN = 0.45                                  # Kinder hinten gedämpft
PHASE = 0.1                                    # Stand: das Pferd knapp rechts der Mitte (keine halben Pixel)
LICHT_WECHSEL = 40                             # so oft wechseln die zwei Lampengruppen während der Fahrt

KANTE = (215, 225, 250)                        # Schnee
BODEN = (78, 90, 140)
DACH_ROT = (200, 0, 20)
CREME = (255, 215, 150)
BEHANG = (120, 0, 30)                          # Stoff zwischen den Lichtern
LICHT = GELB                                   # kräftiger als die cremefarbenen Streifen
LICHT_AUS = dimmen(GELB, 0.3)
INNEN = (22, 6, 30)                            # unter dem Dach, gedämpft
SAEULE = GOLD
SPIEGEL = (255, 230, 160)
STANGE = (200, 150, 40)
HOLZ = (49, 19, 0)                             # Bühne: HELLBRAUN, auf rotem Rand
RAND = (150, 0, 20)
RAD = (70, 70, 85)
HOSE = (30, 30, 60)
LEITER = (170, 170, 190)

# Figuren vorn mit Blick nach rechts; das Kind sitzt in den Spalten 2–4 (Feuerwehr 3–5).
# Die Spalten unter dem Kind sind gleich, die Räder paarweise.
FEUERWEHR = ["lll...hb",
             "rrrrrrrr",
             "rrrrrrrr",
             ".ss...ss"]
PFERD = ["......ww",
         "t....mw.",
         "twwwwww.",
         ".w....w.",
         ".w....w."]
SCHWAN = ["......wo",
          "w.....w.",
          "w.....w.",
          "wwwwwww."]
# Hinten (weiter weg): kleiner, Blick nach links, gedämpfter Schattenriss; v Figur, k Kind
PFERD_HINTEN = ["..mmm", "v.kkk", "vvvvv", "v...v"]
FEUERWEHR_HINTEN = [".mmm.", ".kkk.", "vvvvv", "vvvvv"]
SCHWAN_HINTEN = ["v....", "v.mmm", "v.kkk", "vvvvv"]
GRAU_HINTEN = (80, 80, 100)
# (vorn, Farben, erste Spalte des Kindes, Zeile seiner Jacke, hinten, Farbe hinten, wippt, Mütze, Jacke)
FIGUREN = [
    (PFERD, {"w": WEISS, "m": GOLD, "t": GOLD}, 2, 1, PFERD_HINTEN, GRAU_HINTEN, True,
     PINK, (0, 190, 60)),
    (FEUERWEHR, {"l": LEITER, "r": ROT, "h": HELLBLAU, "b": BLAU, "s": RAD}, 3, 0, FEUERWEHR_HINTEN,
     (110, 0, 10), False, GELB, BLAU),
    (SCHWAN, {"w": WEISS, "o": ORANGE}, 2, 2, SCHWAN_HINTEN, GRAU_HINTEN, False, ROT, (170, 0, 255)),
]
# Eltern vorn: x, Mütze, Mantel, ihre Kinder (Index in FIGUREN)
ELTERN = [(0, PINK, (0, 110, 255), (0, 1)), (61, (0, 190, 60), (0, 110, 255), (2,))]


def winkel(f):
    """Drehwinkel: steht, läuft weich an, dreht gleichmäßig, bremst weich, steht (zwei Umdrehungen)."""
    def tempo(t):
        if t < RUHE_ANFANG or t >= N - RUHE_ENDE:
            return 0.0
        if t < RUHE_ANFANG + ANLAUF:
            return (1 - math.cos(math.pi * (t - RUHE_ANFANG) / ANLAUF)) / 2
        if t >= N - RUHE_ENDE - AUSLAUF:
            return (1 - math.cos(math.pi * (N - RUHE_ENDE - t) / AUSLAUF)) / 2
        return 1.0
    summe = sum(tempo(t) for t in range(N))
    return 2 * math.pi * UMDREHUNGEN * sum(tempo(t) for t in range(f)) / summe


WINKEL = [winkel(f) for f in range(N)]


DACH_ZEILEN = ((1, LINKS, RECHTS), (2, LINKS, RECHTS), (3, LINKS, RECHTS))


def dach(bild, f, laeuft):
    """Flaches Zeltdach mit abgerundeten Ecken, Streifen je drei Spalten, darunter die Lichterkante:
    jede zweite Spalte eine Lampe, drei Gruppen; im Lauf leuchtet reihum eine Gruppe, im Stand alle."""
    for y, x0, x1 in DACH_ZEILEN:
        for x in range(x0, x1 + 1):
            bild.setze(x, y, DACH_ROT if ((x - LINKS) // 3) % 2 else CREME)
    bild.rechteck(31, 0, 2, 1, GOLD)                                 # Knauf auf der Spitze
    an = int(WINKEL[f] / (2 * math.pi * UMDREHUNGEN) * LICHT_WECHSEL) % 2  # schneller, je schneller es dreht
    for x in range(LINKS, RECHTS + 1):
        k, zwischen = divmod(x - LINKS, 3)
        if zwischen == 2:
            bild.setze(x, 4, BEHANG)
        else:
            bild.setze(x, 4, LICHT if (not laeuft or k % 2 == an) else LICHT_AUS)


def kind(bild, x, y, muetze, jacke, winkt, f):
    """Kind (3 gleiche Spalten) mit der Jacke auf Zeile y; winkt mit dem rechten Arm."""
    bild.rechteck(x, y - 2, 3, 1, muetze)
    bild.rechteck(x, y - 1, 3, 1, HAUT)
    bild.rechteck(x, y, 3, 1, jacke)
    if winkt:
        hoch = f % 5 < 3                                             # 5er-Takt, teilt 255
        bild.setze(x + 3, y - 1, jacke)
        bild.setze(x + 3 + hoch, y - 2, HAUT)


def figur(bild, i, th, f):
    sprite, farben, sitz_x, sitz_y, hinten, schatten, wippt, muetze, jacke = FIGUREN[i]
    vorn = math.cos(th) > 0
    if not vorn:
        sprite = hinten
    breite = len(sprite[0])
    x0 = round(CX + R * math.sin(th) - breite / 2)
    y0 = (VORN_Y if vorn else HINTEN_Y) - len(sprite) + 1
    if wippt:
        y0 -= round(0.5 + 0.5 * math.sin(3 * th))
    if vorn:
        kx, ky = x0 + sitz_x, y0 + sitz_y                            # Kind: erste Spalte, Jackenzeile
        bild.rechteck(kx + 1, 5, 1, ky - 7, STANGE)                  # Stange über dem Kopf
        farben = dict(farben)
        if "b" in farben and f % 5 < 2:                           # Blaulicht
            farben["b"] = HELLBLAU
        bild.figur(x0, y0, sprite, farben)
        kind(bild, kx, ky, muetze, jacke, math.cos(th) > 0.2, f)
    else:
        bild.figur(x0, y0, sprite, {"v": schatten, "m": dimmen(muetze, HINTEN), "k": dimmen(jacke, HINTEN)})


def eltern(bild, x, muetze, mantel, winkt, f):
    """Erwachsener (3 gleiche Spalten), winkt zur Karussellseite hin."""
    bild.rechteck(x, 8, 3, 1, muetze)
    bild.rechteck(x, 9, 3, 1, HAUT)
    bild.rechteck(x, 10, 3, 3, mantel)
    bild.rechteck(x, 13, 3, 2, HOSE)
    if winkt:
        hoch = f % 5 < 3
        seite = x + 3 if x < CX else x - 1
        bild.setze(seite, 10, mantel)
        bild.setze(seite, 9 - hoch, HAUT)


def bilder():
    liste = []
    for f in range(N):
        bild = Bild(NACHTBLAU)
        phi = WINKEL[f]
        laeuft = RUHE_ANFANG <= f < N - RUHE_ENDE
        bild.rechteck(LINKS, 5, RECHTS - LINKS + 1, 7, INNEN)
        dach(bild, f, laeuft)
        th = [phi + PHASE + i * 2 * math.pi / 3 for i in range(3)]
        reihe = sorted(range(3), key=lambda i: math.cos(th[i]))     # hinten zuerst
        for i in reihe:
            if math.cos(th[i]) <= 0:
                figur(bild, i, th[i], f)
        for y in range(5, 12):                                       # Mittelsäule, gleiche Spalten
            bild.rechteck(30, y, 4, 1, SPIEGEL if y % 2 else SAEULE)
        for i in reihe:
            if math.cos(th[i]) > 0:
                figur(bild, i, th[i], f)
        bild.rechteck(LINKS, 12, RECHTS - LINKS + 1, 1, HOLZ)        # Bühne
        bild.rechteck(LINKS, 13, RECHTS - LINKS + 1, 1, RAND)
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, BODEN)
        for x, muetze, mantel, kinder in ELTERN:
            eltern(bild, x, muetze, mantel, any(math.cos(th[k]) > 0.2 for k in kinder), f)
        liste.append(bild)
    return liste
