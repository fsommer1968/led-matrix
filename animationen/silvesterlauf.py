"""Silvesterlauf: Silvesternacht, eine verschneite Laufstrecke vor dem dunklen Wald. Fünf Läufer in
bunten Laufjacken mit Bommelmützen kommen als lockere Gruppe von links, jeder mit einer Stirnlampe,
deren heller Kegel vor dem Kopf herleuchtet; die Beine wechseln im Laufrhythmus. Sie laufen durch
den Zielbogen mit bunter Lichterkette, reißen dahinter die Arme hoch und hüpfen, an den Ecken des
Bogens sprühen Wunderkerzen-Funken, die Zuschauer am Rand klatschen im Takt. Ist die Gruppe rechts
hinaus, steigen über dem Wald Silvesterraketen auf – 255 Bilder.

Alles hängt nur am Bild der Runde (die Läufer kommen von außerhalb ins Bild und laufen wieder
hinaus; Lichter, Sterne und Klatschen in Takten, die in 255 aufgehen), darum schließt die Runde
ohne Sprung.

Anders als langlauf.py, spaziergang.py und nachtrodeln.py: Nacht, feste Ansicht ohne Mitfahren,
eine Gruppe im Laufschritt statt Ski oder Rodel, Ziel mit Jubel statt Hütte.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum ein einfarbiger Himmel mit drei Sternen, ein glatter Waldsaum,
einfarbiger Schnee, ein schmaler Bogen aus zwei Pfosten und einem Balken (ohne Schrift). Die
Läufer sind drei Spalten breit, tragen nur zwei Mützenfarben und alle dieselben dunklen
Laufhosen und unterscheiden sich vor allem in der Jacke (dann kann die Matrix die übrigen Spalten
vom Vordermann abschreiben); der Lichtkegel sind zwei Pixel in einer Spalte. Die Zuschauer gibt es in zwei
Farben, je zweimal, und sie klatschen gemeinsam.
"""
import random

from basis import (B, GELB, GOLD, HAUT, LILA, NACHTBLAU, ORANGE, PINK, ROT, TUERKIS, WEISS, Bild,
                   dimmen)

NAME = "silvesterlauf"
TITEL = "Silvesterlauf mit Stirnlampen"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
STERN = (255, 240, 200)
STERNE = [(6, 1, 0, 51), (23, 3, 20, 85), (31, 0, 9, 51)]           # x, y, Phase, Periode (teilt 255)
SAUM = (0, 40, 20)                             # Waldsaum, sehr dunkel
KANTE = (95, 108, 160)                         # Schneekante bei Nacht
BODEN = (34, 42, 80)                           # Schnee, gedämpft (große Fläche)
LAMPE = (255, 255, 235)                        # Stirnlampe
KEGEL = [(190, 185, 140), (90, 88, 64)]        # Lichtkegel: hell, dann schwächer
BEIN = (0, 0, 0)                               # dunkle Laufhose: Schatten vor dem Schnee
AUGE = (40, 20, 10)
MUETZE = (0, 200, 60)                          # grüne Mütze (die anderen tragen Rot)
PFOSTEN = (70, 72, 90)
BALKEN = (120, 0, 30)
LICHTER = [ROT, GELB, (0, 110, 255)]
FUNKE = [WEISS, (255, 230, 120), GOLD]

SAUM_OBEN, SCHNEE_OBEN = 8, 10                 # Waldsaum Zeilen 8–9, Schneekante Zeile 10
FUSS = 14                                      # Läufer: Zeile der Schuhe
ZIEL_L, ZIEL_R = 40, 49                        # Pfosten des Zielbogens
ZIEL = 44                                      # Ziellinie: ab hier jubelt der Läufer
JUBEL_BIS = 56                                 # … bis hierher
X_START = -6

# Läufer: Jacke und Start in der Runde (alle 12 Bilder einer: acht Spalten Abstand)
LAEUFER = [(ROT, MUETZE, 0), ((0, 90, 255), ROT, 16), (GELB, MUETZE, 32), (PINK, ROT, 50), (ORANGE, MUETZE, 66)]

# Läufer (Blick nach rechts), 3 breit, dazu die Stirnlampe vorn: o Bommel, m Mütze, l Stirnlampe,
# h Gesicht, a Auge, j Jacke, g Handschuh, b Bein, s Schuh
SCHRITT = [[".o..", "mmml", "hha.", "jjj.", "jjjg", "bbb.", "b.b.", "s..s"],
           [".o..", "mmml", "hha.", "jjj.", "gjj.", "bbb.", ".bb.", ".s.."]]
ARME_HOCH = [["g.g.", "joj.", "mmml", "hha.", "jjj.", "jjj.", "bbb.", "b.b.", "s..s"],
             ["g.g.", "joj.", "mmml", "hha.", "jjj.", "jjj.", "bbb.", ".bb.", ".s.."]]

# Zuschauer (von vorn), 3 breit, je zwei nebeneinander; Mütze, Jacke
ZUSCHAUER_FARBEN = [(ROT, (0, 150, 0)), ((0, 110, 255), LILA)]
ZUSCHAUER = [(6, 0), (10, 1), (54, 0), (58, 1)]
ZUSCHAUER_FORM = ["mmm", "hhh", "jjj", "jjj", "b.b"]
HAND = GELB

# Raketen über dem Wald: Start, x, Höhe des Knalls, Farbe
RAKETEN = [(196, 17, 3, PINK), (210, 30, 4, (0, 200, 255)), (224, 22, 2, GOLD)]


def laeufer_x(t):
    return X_START + t // 2                                      # eine Spalte je zwei Bilder


def rakete(bild, f, start, x, y, farbe):
    t = f - start
    steig = 8
    if 0 <= t < steig:                                               # steigt mit glimmendem Schweif
        bild.setze(x, SAUM_OBEN - 1 - t * (SAUM_OBEN - 1 - y) / steig, GOLD)
    elif steig <= t < steig + 14:                                    # Sternbukett, wird größer und matter
        u = t - steig
        r = min(4, 1 + u // 2)
        hell = 1.0 if u < 7 else (0.55 if u < 11 else 0.3)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (0.7, 0.7), (-0.7, 0.7), (0.7, -0.7), (-0.7, -0.7)):
            bild.setze(x + dx * r, y + dy * r, dimmen(farbe, hell))
        if u < 3:
            bild.setze(x, y, WEISS)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        for r in RAKETEN:
            rakete(bild, f, *r)
        bild.rechteck(0, SAUM_OBEN, B, SCHNEE_OBEN - SAUM_OBEN, SAUM)
        bild.rechteck(0, SCHNEE_OBEN, B, 1, KANTE)
        bild.rechteck(0, SCHNEE_OBEN + 1, B, 16 - SCHNEE_OBEN - 1, BODEN)

        laeufer = []                                                 # (x, t, Jacke) der Läufer im Bild
        for jacke, muetze, start in LAEUFER:
            t = (f - start) % RUNDE
            x = laeufer_x(t)
            if x <= B:
                laeufer.append((x, t, jacke, muetze))
        jubeln = [x for x, *_ in laeufer if ZIEL <= x + 1 < JUBEL_BIS]

        # Zuschauer klatschen gemeinsam (Fünfertakt), solange Läufer im Bild sind
        klatschen = any(0 <= x < B - 2 for x, *_ in laeufer)
        for zx, art in ZUSCHAUER:
            muetze, jacke = ZUSCHAUER_FARBEN[art]
            bild.figur(zx, SCHNEE_OBEN - 4, ZUSCHAUER_FORM, {"m": muetze, "h": HAUT, "j": jacke, "b": BEIN})
            if klatschen and f % 5 < 2:                              # Hände zusammen vor der Brust
                bild.setze(zx + 1, SCHNEE_OBEN - 2, HAND)
            else:                                                    # Hände auseinander
                bild.setze(zx, SCHNEE_OBEN - 2, HAND)
                bild.setze(zx + 2, SCHNEE_OBEN - 2, HAND)

        # Zielbogen: zwei Pfosten, Balken, Lichterkette (Fünfertakt: 15 Bilder je Umlauf)
        for px in (ZIEL_L, ZIEL_R):
            bild.rechteck(px, 4, 1, FUSS - 3, PFOSTEN)
        bild.rechteck(ZIEL_L, 2, ZIEL_R - ZIEL_L + 1, 2, BALKEN)
        for k, x in enumerate(range(ZIEL_L + 1, ZIEL_R, 2)):
            bild.setze(x, 1, LICHTER[(k + f // 5) % 3])
        if jubeln:                                                   # Wunderkerzen an den Ecken sprühen
            z = random.Random(f)
            for px in (ZIEL_L, ZIEL_R):
                bild.setze(px, 1, WEISS)
                for _ in range(3):
                    bild.setze(px + z.choice((-2, -1, 1, 2)), z.randint(0, 2), z.choice(FUNKE))

        for x, t, jacke, muetze in laeufer:
            schritt = (t // 3) % 2
            farben = {"o": WEISS, "m": muetze, "l": LAMPE, "h": HAUT, "a": AUGE, "j": jacke,
                      "g": muetze, "b": BEIN, "s": muetze}
            if ZIEL <= x + 1 < JUBEL_BIS:                            # im Ziel: Arme hoch, hüpft
                y = FUSS - 8 - schritt
                bild.figur(x, y, ARME_HOCH[schritt], farben)
                y += 2
            else:
                y = FUSS - 7
                bild.figur(x, y, SCHRITT[schritt], farben)
            bild.setze(x + 4, y + 1, KEGEL[0])                       # Lichtkegel vor der Stirn
            bild.setze(x + 4, y + 2, KEGEL[1])
        liste.append(bild)
    return liste
