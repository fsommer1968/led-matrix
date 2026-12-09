"""Sternsinger: Die drei Könige reiten bei Nacht auf ihren Kamelen durch die Wüste, dem Stern nach.
Rechts oben steht der große Stern mit seinem Schweif, links ziehen die drei im Gänsemarsch über die
Dünen: vorn der Alte im roten Gewand mit weißem Bart, dann der Grüne, hinten der Blaue mit grauem
Bart, jeder mit goldener Krone, die Kamele hell sandfarben vor dem Nachthimmel. Vier Schritte:
1. Die Karawane reitet, die Dünen ziehen unter ihr durch, jedes Kamel steigt und sinkt mit dem Sand.
2. An der hohen Düne halten sie an – der vordere König steht oben auf dem Kamm, die anderen
   gestaffelt darunter.
3. Der Stern strahlt auf (lange und schräge Strahlen, der Dünenkamm wird hell), nacheinander heben
   die Könige den Arm und zeigen hinauf.
4. Die Arme sinken, die Kamele setzen sich wieder in Gang und es geht weiter dem Stern nach.

Die Kamera reist mit: Die Düne zieht in einer Runde um genau 96 Spalten nach links (ihr Muster
wiederholt sich nach 96 Spalten), der Schritt der Kamele hängt am Weg, Funkeln und Atmen des
Schweifs haben Perioden, die 255 teilen – darum schließt die Runde ohne Sprung – 255 Bilder.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln
und spaltenweise komprimiert. Drei verschiedene Reiter wären zu teuer, darum sind die drei Kamele
dieselbe Zeichnung im Gleichschritt (nur Gewand, Bart und Arm unterscheiden sich, der König hat drei
gleiche Spalten) und der Kompressor kopiert das zweite und dritte vom ersten. Damit das auch klappt,
wenn sie verschieden hoch stehen, ist die Düne ein Band aus Kamm und zwei Zeilen Sand, das nach
unten ins Dunkel verläuft; darunter steht wieder die Himmelsfarbe. So ist ein höher stehendes Kamel
im Datenstrom dasselbe Kamel, nur um ein Pixel verschoben. Aus demselben Grund gibt es keine zweite
Düne dahinter und nur drei kleine Sterne. Die Kamele sind hell (dunkles Braun wäre vor dem
Nachthimmel nicht zu sehen), der Sand gedämpft.
"""
from basis import B, GELB, HAUT, NACHTBLAU, ROT, Bild, mischen

NAME = "drei_koenige"
TITEL = "Drei Könige folgen dem Stern"
MODELL = "Fable xhigh"

RUNDE = 255
REITEN_BIS, HALT_AB, HALT_BIS, RAMPE = 87, 97, 150, 10   # reiten, bremsen, Halt, anlaufen, reiten
STRECKE = 96                                   # Spalten, die die Düne je Runde wandert

KAMEL = (176, 132, 80)                         # hell sandfarben, steht vor dem Nachthimmel
KAMEL_FERN = (96, 66, 34)                      # Beine der abgewandten Seite, Schwanz
SAND = (70, 50, 12)                            # Sand unter dem Kamm, gedämpft
SAND_TIEF = (36, 25, 6)                        # … und darunter verläuft er ins Dunkel
KAMM = (128, 98, 34)                           # Dünenkamm im Sternenlicht
KAMM_HELL = (215, 175, 80)                     # … wenn der Stern aufstrahlt
DECKE = (120, 0, 95)                           # Satteldecke, bei allen gleich
KERN = (255, 255, 235)
SCHWEIF = [(255, 215, 110), (150, 105, 30)]
STERNCHEN = (255, 240, 200)
STERNE = [(14, 0, 0, 51), (47, 8, 20, 85), (62, 9, 9, 51)]    # x, y, Phase, Periode
STERN_X, STERN_Y = 57, 3
BART_WEISS, BART_GRAU = (235, 235, 245), (120, 120, 135)

# Könige von hinten nach vorn: x des Kamels, Gewand, Bart, Arm hoch von … bis
KOENIGE = [(1, (0, 70, 255), BART_GRAU, 116, 141),
           (17, (0, 190, 30), HAUT, 111, 143),
           (33, ROT, BART_WEISS, 106, 145)]

# Kamel, Blick nach rechts, ohne Beine (die folgen dem Sand): c Fell, t Schwanz
KAMEL_HOCH = [".........cc.", ".........ccc", ".........cc.", "......c.cc..",
              ".ccccccccc..", "tccccccccc..", "tccccccccc.."]
KAMEL_NICKT = ["............", ".........cc.", ".........ccc", "......c.cc..",
               ".ccccccccc..", "tccccccccc..", "tccccccccc.."]
# König (ab Kamel-Spalte 3, drei gleiche Spalten): g Krone, h Haut, b Bart, r Gewand, d Decke
KOENIG = ["g.g..", "ggg..", "hhh..", "bbb..", "rrrh.", "rrr..", "rrr..", "ddd.."]
KOENIG_ZEIGT = ["g.g..", "ggg..", "hhh..", "bbb.h", "rrrr.", "rrr..", "rrr..", "ddd.."]
# Schritt im Passgang: Versatz der zugewandten Beine (die abgewandten gegenläufig), 0 = beieinander
SCHRITT = [1, 0, -1, 0]


def _tempo(f):
    if f < REITEN_BIS or f >= HALT_BIS + RAMPE:
        return 1.0
    if f < HALT_AB:
        return (HALT_AB - f - 0.5) / RAMPE
    if f < HALT_BIS:
        return 0.0
    return (f - HALT_BIS + 0.5) / RAMPE


def _wege():
    """Zurückgelegter Weg je Bild in Spalten (eine halbe Spalte je Bild); nach 255 Bildern genau STRECKE."""
    summe, wege = 0.0, []
    for f in range(RUNDE):
        wege.append(summe)
        summe += _tempo(f)
    return [round(w * STRECKE / summe, 3) for w in wege]


WEG = _wege()
PROFIL = ((14, 13), (20, 12), (30, 11), (36, 12), (60, 13), (76, 12), (93, 11))


def kamm_y(wx):
    """Kamm der Düne: eine kleine und eine hohe Düne mit steiler Leeseite, Muster 96 Spalten."""
    wx %= 96
    for bis, y in PROFIL:
        if wx < bis:
            return y
    return 12


def glanz(f):
    """0 … 1: wie stark der Stern während des Halts aufstrahlt."""
    if f < 100 or f >= 150:
        return 0.0
    return min(1.0, (f - 99) / 8, (150 - f) / 8)


def stern(bild, f):
    g = glanz(f)
    lang = (f % 17) < 9                                              # Funkeln: lange Strahlen oder schräge
    hell = 4 + (f % 17) // 6 if g == 0 else 7                        # heller Teil des Schweifs atmet
    for x in range(46, 56):                                          # Schweif nach links
        bild.setze(x, STERN_Y, SCHWEIF[0] if 56 - x <= hell else SCHWEIF[1])
    for x in (54, 55):
        bild.setze(x, STERN_Y - 1, SCHWEIF[1])
        bild.setze(x, STERN_Y + 1, SCHWEIF[1])
    n = 4 if g > 0.6 else 3 if (lang or g > 0) else 2
    for i in range(1, n + 1):
        for dx, dy in ((0, -1), (0, 1), (1, 0)):
            bild.setze(STERN_X + dx * i, STERN_Y + dy * i, SCHWEIF[0])
    schraeg = 2 if g > 0.6 else 1 if (not lang or g > 0) else 0
    for i in range(1, schraeg + 1):
        for dx, dy in ((1, -1), (1, 1), (-1, -1), (-1, 1)):
            bild.setze(STERN_X + dx * i, STERN_Y + dy * i, SCHWEIF[0])
    bild.setze(STERN_X, STERN_Y, KERN)
    bild.setze(STERN_X - 1, STERN_Y, KERN)


def kamel(bild, x0, weg, versatz, nickt, koenig, gewand, bart):
    def boden(x):
        return kamm_y(x + weg) - 1                                   # unterste freie Zeile über dem Sand

    y0 = (boden(x0 + 1) + boden(x0 + 8) + 1) // 2 - 9                # Rumpf in der Mitte zwischen den Füßen
    for huefte in (1, 8):
        for v, farbe in ((-versatz, KAMEL_FERN), (versatz, KAMEL)):  # abgewandtes Bein zuerst
            x = x0 + huefte + v
            bild.setze(x0 + huefte, y0 + 7, farbe)
            for y in range(y0 + 8, boden(x) + 1):                    # jedes Bein reicht bis auf seinen Sand
                bild.setze(x, y, farbe)
    bild.figur(x0, y0, KAMEL_NICKT if nickt else KAMEL_HOCH, {"c": KAMEL, "t": KAMEL_FERN})
    bild.figur(x0 + 3, y0 - 1, koenig, {"g": GELB, "h": HAUT, "b": bart, "r": gewand, "d": DECKE})


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        weg = int(WEG[f])
        g = glanz(f)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            hell = (f + phase) % periode < periode * 0.6
            bild.setze(x, y, STERNCHEN if hell else mischen(STERNCHEN, NACHTBLAU, 0.6))
        stern(bild, f)
        kamm = mischen(KAMM, KAMM_HELL, round(g * 2) / 2)
        for x in range(B):                                           # Düne: heller Kamm, zwei Zeilen Sand
            y0 = kamm_y(x + weg)
            bild.setze(x, y0, kamm)
            bild.setze(x, y0 + 1, SAND)
            bild.setze(x, y0 + 2, SAND_TIEF)
        steht = HALT_AB <= f < HALT_BIS
        takt = int(WEG[f] / 2) % 4                                   # alle drei im Gleichschritt
        for x0, gewand, bart, arm_ab, arm_bis in KOENIGE:
            kamel(bild, x0, weg, 0 if steht else SCHRITT[takt], takt >= 2 and not steht,
                  KOENIG_ZEIGT if arm_ab <= f < arm_bis else KOENIG, gewand, bart)
        liste.append(bild)
    return liste
