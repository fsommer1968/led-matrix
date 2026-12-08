"""Sternsinger: Januarabend auf der Dorfstraße. Drei Kinder als Könige – goldene Zackenkrone,
langes Gewand in Grün, Rot und Blau – stehen vor einer Haustür; das mittlere trägt den goldenen
Stern an der Stange, das vordere hält die rote Spendendose vor sich. Sie singen (Noten steigen
auf), die grüne Tür geht auf, warmes Licht fällt auf den Schnee, die Großmutter mit weißem Haar
und Schürze steht in der Tür und wirft eine Münze, die sich im Bogen dreht und in der Dose landet:
es funkelt, die Kinder recken sich vor Freude, die Großmutter winkt, die Tür geht zu. Dann ziehen
die drei weiter die Straße entlang, an der Laterne vorbei, bis zur nächsten Tür.

Die Kinder bleiben an ihrem Platz im Bild, die Straße zieht hinter ihnen durch: In einer Runde
rückt sie genau um einen Hausabstand weiter, und alle Häuser sind gleich. So schließt die Runde
ohne Sprung – 255 Bilder.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert; teuer ist jede neue Art von Spalte. Darum sind die Kinder spiegelgleich
(von vorn, mit zwei Augen: die hinteren Spalten sind Kopien der vorderen), der Schritt ist es auch,
beim Wippen wird nur das Gewand länger, die Tür hat keinen Rahmen und keinen Knauf, die Fenster
sind schmale Flügel ohne Sprossen, der Stern eine Raute, am Himmel steht ein einziger Stern.
"""
import math

from basis import B, GELB, GOLD, HAUT, NACHTBLAU, WEISS, Bild, dimmen, mischen

NAME = "sternsinger"
TITEL = "Sternsinger ziehen von Tür zu Tür"
MODELL = "Fable xhigh"

RUNDE = 255
# ── Farben ─────────────────────────────────────────────────────────
KANTE = (205, 215, 245)                        # Schnee: Dachkante, Simse, Oberkante der Straße
STRASSE = (70, 80, 120)                        # große Fläche, gedämpft
WAND = (44, 48, 72)                            # Hauswand im Mondlicht, gedämpft
DACH = (110, 10, 10)
FENSTER = (215, 140, 0)
BLATT = (0, 95, 35)                            # grünes Türblatt
INNEN = (170, 85, 0)                           # warmes Licht im Flur
SCHEIN = (255, 170, 60)                        # sein Schein auf dem Schnee
HAAR = (225, 225, 235)
KLEID = (0, 150, 255)
AUGE = (50, 25, 10)                            # wie beim Rodeln
SCHUH = (28, 28, 45)
STAB = (80, 46, 10)                            # Holz, dunkel (leuchtet sonst wie der Stern)
DOSE = (255, 0, 30)
DECKEL = (210, 210, 225)
PFAHL = (60, 60, 78)
LAMPE = (255, 200, 80)
STERN_HIMMEL = (255, 240, 200)
NOTEN = [WEISS, (0, 200, 255), (255, 120, 200)]

# ── Straße ─────────────────────────────────────────────────────────
HAUS_B = 36                                    # Hausbreite
ABSTAND = 80                                   # von Haus zu Haus
HAUS_X = 29                                    # linke Hauskante, wenn die Kinder an der Tür stehen
TUER = 8                                       # Türblatt im Haus: 6 breit, Zeilen 4 bis 12
TUER_B = 6
FENSTER_REL = (18, 21, 27, 30)                 # je zwei schmale Flügel, dazwischen eine Spalte Wand
LATERNE = 44                                   # Laterne in der Lücke hinter dem Haus
TX = HAUS_X + TUER                             # Türblatt auf dem Bild, solange die Kinder stehen
HIMMEL = [(6, 1, 0)]                           # fester Stern am Himmel: x, y, Phase

# ── Ablauf ─────────────────────────────────────────────────────────
HALT = 135                                     # Bilder 0 bis 134 an der Tür, danach zu Fuß weiter
GEHEN = RUNDE - HALT
NOTE_AB, NOTE_TAKT, NOTE_ZAHL, NOTE_DAUER = 4, 6, 6, 21
AUF, ZU = 36, 110                              # Tür geht auf / zu (je Spalte zwei Bilder)
REICHEN = (50, 64)                             # Arm mit der Münze
WURF = (60, 78)                                # Münze fliegt
FUNKELN = (78, 96)
HUEPFEN = (78, 102)
WINKEN = (86, 108)

# ── Figuren ────────────────────────────────────────────────────────
# Kind von vorn: g Krone, h Gesicht, a Augen, c Kragen, r Gewand, b Schuhe. Spiegelgleich –
# die vierte und fünfte Spalte sind Kopien der zweiten und ersten und kosten fast nichts.
KIND = ["g.g.g", "ggggg", ".aha.", ".hhh.", "ccccc", "rrrrr", "rrrrr", "rrrrr", "rrrrr"]
SCHUHE = [".b.b.", "..b..", ".b.b."]           # stehend, Schritt eng, Schritt weit (spiegelgleich)
KIND_Y = 4
# (linke Spalte, Kragen, Gewand)
KINDER = [(18, GELB, (0, 60, 255)),            # vorn: Spendendose
          (8, WEISS, (235, 0, 30)),            # Mitte: Stern
          (1, (170, 0, 255), (0, 170, 0))]     # hinten
STANGE_X = 14
DOSE_X = 23
# Großmutter in der Tür, Blick nach links: w Haar mit Dutt, h Gesicht, a Auge, d Kleid, s Schürze
OMA = ["www.", "ahhw", "hhh.", "dddd", "dddd", "ssdd", "ssdd", "ssdd", "dddd"]
OMA_FARBEN = {"w": HAAR, "h": HAUT, "a": AUGE, "d": KLEID, "s": HAAR}
# Stern an der Stange: heller Kern, vier Strahlen, dazwischen funkelt es in drei Stufen
STERN = ["..p..", ".xpx.", "ppwpp", ".xpx.", "..p.."]


def weg(f):
    """Wie weit die Straße seit der Tür gerückt ist: sanft anlaufen und abbremsen."""
    if f < HALT:
        return 0
    t = (f - HALT + 1) / GEHEN
    return round(ABSTAND * (t - 0.08 * math.sin(2 * math.pi * t)))


def haus(bild, x0):
    """Haus: Schnee auf der Dachkante, erleuchtete Fenster, grüne Tür mit Schnee auf dem Sturz;
    in der Lücke dahinter die Straßenlaterne."""
    bild.rechteck(x0 - 1, 0, HAUS_B + 2, 1, KANTE)                   # Dach steht eine Spalte über
    bild.rechteck(x0 - 1, 1, HAUS_B + 2, 1, DACH)
    bild.rechteck(x0, 2, HAUS_B, 11, WAND)
    for fx in FENSTER_REL:
        bild.rechteck(x0 + fx, 5, 2, 5, FENSTER)
        bild.rechteck(x0 + fx, 10, 2, 1, KANTE)                      # Schnee auf dem Sims
    bild.rechteck(x0 + TUER, 3, TUER_B, 1, KANTE)                    # Schnee auf dem Türsturz
    bild.rechteck(x0 + TUER, 4, TUER_B, 9, BLATT)
    # Laterne in der Lücke dahinter
    lx = x0 + LATERNE
    bild.rechteck(lx, 5, 1, 8, PFAHL)
    bild.rechteck(lx - 1, 3, 3, 2, LAMPE)
    bild.rechteck(lx - 1, 2, 3, 1, KANTE)


def tuer(bild, r):
    """Die Tür schwingt Spalte für Spalte auf, dahinter der helle Flur und die Großmutter."""
    if AUF <= r < ZU:
        offen = min(TUER_B, (r - AUF) // 2 + 1)
    elif ZU <= r < ZU + 2 * (TUER_B - 1):
        offen = TUER_B - 1 - (r - ZU) // 2
    else:
        return
    bild.rechteck(TX, 4, TUER_B, 9, INNEN)
    bild.figur(TX + 1, 4, OMA, OMA_FARBEN)
    bild.rechteck(TX + offen, 4, TUER_B - offen, 9, BLATT)           # der Teil, der noch zu ist
    bild.rechteck(TX - 1, 13, TUER_B + 2, 1, mischen(KANTE, SCHEIN, 0.5))    # Schein auf dem Schnee
    bild.rechteck(TX - 1, 14, TUER_B + 2, 2, mischen(STRASSE, SCHEIN, 0.3))
    if offen < TUER_B:
        return
    if REICHEN[0] <= r < REICHEN[1]:                                 # streckt den Arm heraus
        bild.rechteck(TX - 1, 8, 2, 1, KLEID)
        bild.setze(TX - 2, 8, HAUT)
        if r < WURF[0]:                                              # Münze blinkt in der Hand
            bild.setze(TX - 3, 8, GELB)
            bild.setze(TX - 3, 7, WEISS if (r // 2) % 2 else GELB)
    elif WINKEN[0] <= r < WINKEN[1]:                                 # winkt
        hoch = ((r - WINKEN[0]) // 3) % 2
        bild.setze(TX, 7, KLEID)
        bild.setze(TX - 1, 6, KLEID)
        bild.setze(TX - 1 - hoch, 5, HAUT)


def kind(bild, i, y, schuhe, singt):
    """Kind i; y < KIND_Y: es reckt sich (Kopf höher, das Gewand reicht weiter bis zu den Schuhen)."""
    x, kragen, gewand = KINDER[i]
    farben = {"g": GELB, "h": HAUT, "a": AUGE, "c": kragen, "r": gewand, "b": SCHUH}
    bild.rechteck(x, KIND_Y + 5, 5, 4, gewand)
    bild.figur(x, y, KIND, farben)
    bild.figur(x, KIND_Y + 9, [SCHUHE[schuhe]], farben)
    if singt:
        bild.setze(x + 2, y + 3, AUGE)                               # Mund auf
    if i == 0:                                                       # hält die Spendendose vor sich
        bild.rechteck(DOSE_X, y + 4, 2, 1, DECKEL)
        bild.rechteck(DOSE_X, y + 5, 2, 2, DOSE)
    if i == 1:                                                       # Arm an der Sternstange
        bild.setze(x + 5, y + 5, gewand)


def stern(bild, f):
    """Stern an der Stange; er funkelt in drei Stufen à fünf Bilder (255 = 17 · 15)."""
    funkeln = (GOLD, GELB, dimmen(GOLD, 0.6))[(f // 5) % 3]
    bild.rechteck(STANGE_X, 5, 1, 8, STAB)
    bild.figur(STANGE_X - 2, 0, STERN, {"p": GELB, "x": funkeln, "w": WEISS})
    bild.setze(STANGE_X, KIND_Y + 5, HAUT)                           # Hand


def note(bild, x, y, farbe):
    bild.setze(x + 1, y, farbe)
    bild.setze(x + 1, y + 1, farbe)
    bild.setze(x, y + 2, farbe)
    bild.setze(x + 1, y + 2, farbe)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        steht = f < HALT
        r = f                                                        # Bilder seit der Ankunft
        u = f - HALT                                                 # Bilder zu Fuß

        for x, y, phase in HIMMEL:                                   # feste Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN_HIMMEL, 1.0 if (f + phase) % 51 < 30 else 0.5))
        s = weg(f)
        for k in range(-1, 3):
            x0 = HAUS_X + k * ABSTAND - s
            if x0 - 1 < B and x0 + LATERNE + 1 >= 0:
                haus(bild, x0)
        bild.rechteck(0, 13, B, 1, KANTE)
        bild.rechteck(0, 14, B, 2, STRASSE)

        if steht:
            tuer(bild, r)

        # Kinder
        singen = steht and NOTE_AB <= r < AUF + 10
        for i in range(3):
            y, schuhe = KIND_Y, 0
            if not steht:
                schritt = ((u + i * 3) // 4) % 2
                schuhe = 1 + schritt
                if i != 1 and schritt:                               # die beiden ohne Stern wippen
                    y -= 1
            elif i != 1 and HUEPFEN[0] <= r < HUEPFEN[1] and ((r + i * 3) // 3) % 2:
                y -= 1                                               # recken sich vor Freude
            kind(bild, i, y, schuhe, singen and ((r + i * 4) // 4) % 3 == 0)
        stern(bild, f)

        if steht:
            # Noten steigen über den Kindern auf
            for n in range(NOTE_ZAHL):
                t = r - (NOTE_AB + n * NOTE_TAKT)
                if 0 <= t < NOTE_DAUER:
                    nx = (2, 19, 27)[n % 3] + ((t // 6) % 2)
                    farbe = NOTEN[n % 3]
                    note(bild, nx, 2 - t // 3, farbe if t < NOTE_DAUER - 6 else dimmen(farbe, 0.5))
            # Münze fliegt im Bogen in die Dose und dreht sich dabei
            if WURF[0] <= r < WURF[1]:
                t = (r - WURF[0]) / (WURF[1] - WURF[0] - 1)
                mx = round(TX - 3 + (DOSE_X - (TX - 3)) * t)
                my = round(8 - 5 * math.sin(math.pi * t))
                if (r // 2) % 2:                                     # von der Seite: schmal
                    bild.rechteck(mx, my - 1, 1, 2, WEISS)
                else:
                    bild.rechteck(mx, my - 1, 2, 2, GELB)
                    bild.setze(mx, my - 1, WEISS)
            if FUNKELN[0] <= r < FUNKELN[1]:
                t = r - FUNKELN[0]
                if t < 3:                                            # Deckel blitzt
                    oben = KIND_Y + (3 if bild.hole(DOSE_X, KIND_Y + 3) == DECKEL else 4)
                    bild.rechteck(DOSE_X, oben, 2, 1, WEISS)
                for k, (dx, dy) in enumerate(((0, -3), (3, -1), (2, -4), (4, 1), (-1, -5), (3, -3))):
                    if (t + k * 2) % 6 < 3:
                        bild.setze(DOSE_X + dx, KIND_Y + 4 + dy, WEISS if k % 2 else GELB)
        liste.append(bild)
    return liste
