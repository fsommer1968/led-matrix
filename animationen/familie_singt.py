"""Familie singt: Heiligabend zu Hause. In der Mitte des Wohnzimmers leuchtet der Christbaum mit
brennenden Kerzen und goldenem Stern. Links sitzt Opa (weißes Haar, weißer Bart, grüner Pulli) im
Sessel und schlägt die rote Gitarre an – die Hand fährt mit jeder Silbe über die Saiten, die beim
Anschlag aufblitzen. Rechts stehen Mama und Papa im gleichen roten Weihnachtspulli, das Kind mit
pinker Mütze dazwischen; sie singen zum Baum hin, die Münder gehen im Takt des Liedes auf und zu,
bunte Noten steigen von der Gitarre und über den Köpfen auf. Vorn zu Opas Füßen sitzt der graue
Hund und wedelt; mitten im Lied hebt er die Schnauze und heult mit (helle Bögen ziehen schräg nach
oben). Da lachen alle und schütteln sich vor Lachen, der Hund senkt die Schnauze, und dann singen
alle weiter. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und Teppich, der Baum aus Spaltenpaaren
und spiegelgleich (Kugeln kosteten 3,5 KB, darum keine), die Sänger drei Spalten breit im Profil
(Auge und Mund nur in der vorderen Spalte, die beiden anderen gleich) und dicht beieinander, Mama
und Papa im gleichen Pulli (spart 2,5 KB), höchstens zwei Noten zugleich, das Heulen als zwei
kleine Bögen, der Hund dicht an Opa. Alle Takte teilen 255 (Silbe 5 Bilder, Lied 17 Silben).

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange. Darum ist der Gitarrenhals
sehr dunkel (wie HELLBRAUN), die Gitarre rot, der Sessel dunkelviolett, der Hund grau; die Haut
ist blass wie HAUT.
"""
import math

from basis import B, GELB, GOLD, HAUT, HELLBLAU, LILA, PINK, TUERKIS, Bild

NAME = "familie_singt"
TITEL = "Familie singt am Christbaum"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
SILBE = 5                                      # Bilder je Silbe; 255 = 51 Silben
LIED = [1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0]     # Mund auf je Silbe, 3 × 17 Silben

# Ablauf (Bildnummern)
HEULT, HEUL_ENDE = 92, 140                     # Hund hebt die Schnauze, heult, senkt sie
LACHT, LACH_ENDE = 132, 166                    # alle lachen
NOTEN_PAUSE = (100, 170)                       # in dieser Zeit entstehen keine Noten

# Farben
WAND = (26, 20, 62)
TEPPICH = (90, 0, 24)
SESSEL = (70, 0, 85)
OPA_PULLI = (0, 110, 60)
PULLI = (200, 0, 30)                           # Mama und Papa im gleichen Pulli
HOSE = (45, 45, 60)
HAAR_WEISS = (220, 220, 230)
AUGE = (30, 15, 5)
MUND = (120, 0, 0)
GITARRE = (210, 0, 20)
LOCH = (0, 0, 0)
HALS = (49, 19, 0)                             # sehr dunkel, leuchtet sonst orange
SAITE = (255, 230, 150)
TANNE = (0, 120, 35)
TOPF = (150, 0, 20)
WACHS = (230, 230, 220)
FLAMME = [GELB, GOLD]
STERN = (255, 210, 0)
FELL = (150, 150, 165)
OHR = (85, 85, 100)
NASE = (0, 0, 0)
WELLE = (170, 220, 255)

# Christbaum: Mittelspalten CX-1 und CX; oberste grüne Zeile je Spaltenpaar von innen nach außen
CX = 32
STUFEN = [2, 5, 8, 10]

# Sänger: x (linke Spalte), Kopfzeile, Haar, Pulli bzw. Schlafanzug
SAENGER = [
    (46, 3, GOLD, PULLI),                      # Mama: blond, roter Weihnachtspulli
    (49, 7, PINK, (0, 170, 200)),              # Kind: pinke Mütze, türkis Schlafanzug
    (52, 2, (25, 12, 4), PULLI),               # Papa: dunkles Haar, der gleiche Pulli
]
NOTEN_FARBEN = [GOLD, HELLBLAU, PINK, (60, 255, 60), GELB, LILA, TUERKIS]
NOTE = [".n", ".n", "nn"]
NOTE_TAKT, NOTE_LEBEN = 17, 26                 # alle 17 Bilder eine neue Note (abwechselnd von der
                                               # Gitarre und über den Köpfen), sie lebt 26 Bilder


def singt(f):
    """Mund offen? Silbenmuster des Liedes, Pause beim Lachen."""
    if LACHT <= f < LACH_ENDE:
        return False
    return LIED[(f // SILBE) % len(LIED)] == 1


def lacht(f):
    return LACHT <= f < LACH_ENDE


def stube(bild):
    bild.rechteck(0, 15, B, 1, TEPPICH)


# Opa im Sessel (Zeilen 3 bis 14, Blick nach rechts): s Sessel, p Pulli, g Gitarre, l Schallloch,
# n Hals, H Hose. Kopf und Hände kommen extra.
OPA = ["............",
       "............",
       "ss..........",
       "ss..........",
       "sspppp......",
       "ssppggg.....",
       "ssppglgnnnnn",
       "ssppggg.....",
       "ssHHH.......",
       "ssHHH.......",
       "ssHHH.......",
       "ssHHH......."]
OPA_FARBEN = {"s": SESSEL, "p": OPA_PULLI, "g": GITARRE, "l": LOCH, "n": HALS, "H": HOSE}


def opa(bild, f):
    """Opa sitzt nach rechts gewandt, die Gitarre auf dem Schoß, der Hals zeigt zum Baum."""
    la = lacht(f)
    bild.figur(0, 3, OPA, OPA_FARBEN)
    y = 3 + ((f // 3) % 2 if la else 0)                              # schüttelt sich vor Lachen
    bild.rechteck(2, y, 3, 1, HAAR_WEISS)
    bild.rechteck(2, y + 1, 3, 1, HAUT)
    bild.rechteck(2, y + 2, 3, 2 - (y - 3), HAAR_WEISS)              # Bart
    if not la:
        bild.setze(4, y + 1, AUGE)
    if singt(f) or la:
        bild.setze(4, y + 2, MUND)
    if la:
        bild.setze(6, 7, HAUT)
        return
    t = f % SILBE                                                    # ein Anschlag je Silbe
    bild.setze(6, 10 if t < 2 else 7, HAUT)
    if t == 0:                                                       # die Saite blitzt beim Anschlag
        bild.setze(6, 9, SAITE)


def baum(bild, f):
    """Stufenbaum aus Spaltenpaaren, spiegelgleich; auf jeder Stufe außen eine Kerze."""
    for i, oben in enumerate(STUFEN):
        for x in (CX - 2 * i - 2, CX + 2 * i):                      # linkes und rechtes Spaltenpaar
            bild.rechteck(x, oben, 2, 13 - oben, TANNE)
            if i:
                bild.rechteck(x, oben - 1, 2, 1, WACHS)
                bild.rechteck(x, oben - 2, 2, 1, FLAMME[(f // 5 + i) % 3 == 0])
    bild.rechteck(CX - 1, 0, 2, 2, STERN)
    bild.rechteck(CX - 1, 13, 2, 2, TOPF)


def saenger(bild, f):
    """Mama, Kind und Papa, drei Spalten breit, singen nach links zum Baum hin (Auge und Mund vorn)."""
    la = lacht(f)
    for i, (x, oben, haar, kleid) in enumerate(SAENGER):
        y = oben + ((f // 3 + i) % 2 if la else 0)
        bild.rechteck(x, y, 3, 1, haar)
        bild.rechteck(x, y + 1, 3, 2, HAUT)
        if la:
            bild.rechteck(x, y + 2, 3, 1, MUND)                     # lacht: Augen zu, Mund weit auf
        else:
            bild.setze(x, y + 1, AUGE)
            if singt(f):
                bild.setze(x, y + 2, MUND)
        bild.rechteck(x, y + 3, 3, 15 - y - 3, kleid)
        if i != 1:
            bild.rechteck(x, 11, 3, 4, HOSE)


# Hund (Blick nach rechts, Zeilen 6 bis 14): f Fell, o Ohr, a Auge, n Nase
KOERPER = [".ffff."] * 4
HUND = ["......", "......", "...o..", "...faf", "...ffn"] + KOERPER
HUND_HALB = ["......", ".....n", "...off", "...fa.", "...ff."] + KOERPER
HUND_HEULT = [".....n", "....ff", "...ofa", "...ff.", "...ff."] + KOERPER
HUND_FARBEN = {"f": FELL, "o": OHR, "a": AUGE, "n": NASE}
HX = 12


def hund(bild, f):
    t = f - HEULT
    if 0 <= t < HEUL_ENDE - HEULT:                                   # Schnauze hoch, dazwischen halb
        zeilen = HUND_HALB if t < 3 or t >= HEUL_ENDE - HEULT - 3 else HUND_HEULT
        bild.figur(HX, 6, zeilen, HUND_FARBEN)
        return
    bild.figur(HX, 6, HUND, HUND_FARBEN)
    bild.setze(HX, 12 + (f % 5 < 2), FELL)                          # Schwanz wedelt


def wellen(bild, f):
    """Das Heulen: helle Bögen ziehen von der Schnauze schräg nach oben."""
    if not HEULT + 6 <= f < HEUL_ENDE - 2:
        return
    for k in range(2):
        alter = (f - HEULT - 6 + k * 9) % 18
        x, y = HX + 6 + alter // 4, 5 - alter // 4
        bild.setze(x, y - 1, WELLE)
        bild.setze(x + 1, y, WELLE)
        bild.setze(x, y + 1, WELLE)


def noten(bild, f):
    for k in range(RUNDE // NOTE_TAKT):
        geburt = k * NOTE_TAKT
        if NOTEN_PAUSE[0] <= geburt < NOTEN_PAUSE[1]:
            continue
        alter = (f - geburt) % RUNDE
        if alter >= NOTE_LEBEN:
            continue
        a = alter / NOTE_LEBEN
        if k % 2:                                                    # aus der Lücke über dem Kind
            x, y = 49 + round(a * 5 + math.sin(a * 6) * 0.8), 4 - round(a * 10)
        else:                                                        # von der Gitarre
            x, y = 9 + round(a * 6), 6 - round(a * 9)
        bild.figur(x, y, NOTE, {"n": NOTEN_FARBEN[k % len(NOTEN_FARBEN)]})


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        stube(bild)
        baum(bild, f)
        opa(bild, f)
        saenger(bild, f)
        hund(bild, f)
        wellen(bild, f)
        noten(bild, f)
        liste.append(bild)
    return liste
