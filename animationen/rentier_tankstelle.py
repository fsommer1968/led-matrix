"""Rentier-Tankstelle: Nachts an der verschneiten Tankstelle. Von links trabt das Gespann heran – zwei
Rentiere vor dem grünen Schlitten, darin der Weihnachtsmann und zwei Geschenke – und hält unter dem
Dach an der blauen Zapfsäule (Möhrenbild vorn, leuchtende Kugel obenauf). Aus der Zapfpistole
schiebt sich eine Möhre dem vorderen Rentier geradewegs ins Maul, es kaut sie Stück für Stück weg;
die nächste springt im hohen Bogen über sein Geweih zum hinteren Rentier. So geht es dreimal, die
Anzeige der Säule zählt mit. Dann wirft der Weihnachtsmann eine Goldmünze hinüber, die Kugel
blinkt, die Rentiere machen einen Hüpfer, und das Gespann zieht nach rechts davon. Die Tankstelle
bleibt leer zurück – 255 Bilder, die Runde schließt ohne Sprung.

Rentiere ohne Namen und ohne leuchtende Nase (matte, helle Schnauze).

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum beide Rentiere aus demselben Bild (das zweite ist eine
Kopie des ersten), Schlitten, Säule und Dach aus gleichen Nachbarspalten, die Kufe nur an beiden
Enden mit dem Kasten verbunden (Streben in der Mitte: 3,2 KB), keine Sterne (zwei kosteten
4,4 KB), kein Schneefall, Schneeboden in allen Spalten gleich.

0–3      leere Tankstelle
3–54     das Gespann kommt von links und bremst an der Säule
58–198   sechs Möhren im Wechsel: vorn aus der Pistole ins Maul, hinten im Bogen; kauen
198–208  der Weihnachtsmann wirft eine Münze zur Säule, die Kugel blinkt grün
208–250  Hüpfer und Abfahrt nach rechts, danach leere Tankstelle
"""
from basis import GELB, HAUT, HELLBLAU, NACHTBLAU, ORANGE, PINK, ROT, WEISS, Bild

NAME = "rentier_tankstelle"
TITEL = "Rentiere tanken Karotten"
MODELL = "Fable xhigh"

KANTE = (215, 225, 250)                        # Schneeboden: Oberkante
BODEN = (78, 90, 140)                          # darunter gedämpft
FELL = (70, 36, 10)                            # auf den LEDs Braun, am Bildschirm fast schwarz
GEWEIH = (225, 190, 130)
AUGE = (220, 220, 255)
SCHNAUZE = (130, 115, 105)                     # matte, helle Schnauze – keine rote Nase
KUFE = (140, 140, 165)
KASTEN = (0, 140, 40)                          # Schlittenkasten
PUPILLE = (50, 25, 10)
SAEULE = (0, 50, 230)
SOCKEL = (90, 90, 100)
SCHLAUCH = (90, 90, 100)
PISTOLE = (190, 190, 210)
KRAUT = (40, 220, 40)                          # Möhrengrün
DACH = (210, 0, 0)
DACH_UNTEN = (200, 200, 215)

# Rentier (Blick nach rechts), 11 breit, 9 hoch: a Geweih, h Fell, e Auge, s Schnauze, c Halsband, w Blume
RENTIER = [".....a.a.a.", "......aaa..", ".......heh.", ".......hhhs", ".......ch..",
           "whhhhhhhh..", ".hhhhhhhh.."]
BEINE = {"steht": [".h.h..h.h..", ".h.h..h.h.."],
         "weit": [".h.h..h.h..", "h..h..h..h."],
         "eng": [".h.h..h.h..", "..hh..hh..."]}
R_FARBEN = {"a": GEWEIH, "h": FELL, "e": AUGE, "s": SCHNAUZE, "c": ROT, "w": WEISS}

# Schlitten mit Weihnachtsmann (Blick nach rechts), 13 breit, 10 hoch: r Mantel/Mütze, w Pelz/Bart,
# h Gesicht, a Auge, p/b Geschenke, g Kasten, y Bug, k Kufe
SCHLITTEN = ["...wrr.......", "....rrr......", ".pp.www......", ".pp.hha......", "bbbbwww......",
             "bbbbrrrr....y", "ggggggggggggy", "gggggggggggg.", "k...........k", "kkkkkkkkkkkkk"]
S_FARBEN = {"r": ROT, "w": WEISS, "h": HAUT, "a": PUPILLE, "p": PINK, "b": HELLBLAU, "g": KASTEN,
            "y": GELB, "k": KUFE}

# Zapfsäule, 5 breit: l Kugel, p Gehäuse, d Anzeige, g Kraut, o Möhre
ZAPFSAEULE = [".lll.", ".lll.", "ppppp", "pdddp", "pdddp", "pgggp", "pooop", "pooop", "ppopp"]

FUSS = 12                                      # unterste Zeile der Figuren, darunter der Schnee
SX = 48                                        # linke Kante der Zapfsäule
MAUL_Y = 7                                     # Höhe von Maul und Zapfpistole
HALT = 2                                       # linke Kante des Gespanns an der Säule
HINTEN, VORN = 15, 28                          # Rentiere im Gespann (linke Kante)
LANG = 39                                      # Länge des Gespanns
KOMMT, DA = 3, 54
MOEHREN = [58, 78, 98, 118, 138, 158]          # Beginn je Möhre, abwechselnd vorn und hinten
MUENZE, FAHRT, WEG = 198, 208, 250
FLUG_VON, FLUG_BIS, FLUG_HOCH = 42, HALT + HINTEN + 11, 6.5


def gespann_x(f):
    """Linke Kante des Gespanns; None, solange es nicht im Bild ist."""
    if f < KOMMT or f >= WEG:
        return None
    if f < DA:
        return round(HALT - (LANG + HALT) * (1 - (f - KOMMT) / (DA - KOMMT)) ** 1.6)
    if f < FAHRT:
        return HALT
    return round(HALT + (64 - HALT) * ((f - FAHRT) / (WEG - FAHRT)) ** 1.8)


def rentier(bild, x, y, beine, kaut):
    bild.figur(x, y, RENTIER + BEINE[beine], R_FARBEN)
    if kaut:                                                         # Unterkiefer klappt auf
        bild.rechteck(x + 9, y + 4, 2, 1, SCHNAUZE)


def moehre(bild, x, stueck):
    """Möhre waagerecht vor dem Maul: links die Spitze, rechts das Kraut; stueck = sichtbare Länge."""
    for k in range(stueck):
        bild.setze(x + k, MAUL_Y, KRAUT if k == stueck - 1 else ORANGE)


def moehre_flug(bild, s):
    """Möhre im Bogen von der Zapfpistole zum hinteren Rentier, s von 0 bis 1."""
    for k in (3, 2, 1, 0):
        u = s - k * 0.065
        x = FLUG_VON + (FLUG_BIS - FLUG_VON) * u
        y = MAUL_Y - 4 * FLUG_HOCH * u * (1 - u) if u > 0 else MAUL_Y
        if round(x) < SX - 3:                                        # steckt sonst noch in der Pistole
            bild.setze(x, y, KRAUT if k == 3 else ORANGE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, 13, 64, 1, KANTE)
        bild.rechteck(0, 14, 64, 2, BODEN)
        # Tankstelle: Dach auf einer Stütze, darunter die Zapfsäule mit Schlauch und Pistole
        bild.rechteck(SX - 4, 0, 20, 1, DACH)
        bild.rechteck(SX - 4, 1, 20, 1, DACH_UNTEN)
        bild.rechteck(SX + 11, 2, 2, 11, SOCKEL)
        gezapft = sum(1 for start in MOEHREN if f >= start) if f < WEG - 10 else 0
        zapft = any(0 <= f - start < 4 for start in MOEHREN)
        blinkt = MUENZE + 8 <= f < FAHRT and (f // 2) % 2
        kugel = WEISS if zapft else ((60, 255, 60) if blinkt else GELB)
        bild.figur(SX, 3, ZAPFSAEULE, {"l": kugel, "p": SAEULE, "d": (0, 0, 0), "g": KRAUT, "o": ORANGE})
        for k in range(gezapft):                                     # Anzeige zählt die Möhren
            bild.setze(SX + 1 + k % 3, 7 - k // 3, GELB)
        bild.rechteck(SX - 1, FUSS, 7, 1, SOCKEL)
        bild.rechteck(SX - 3, MAUL_Y, 3, 1, PISTOLE)
        bild.rechteck(SX - 2, MAUL_Y + 1, 1, 3, SCHLAUCH)
        bild.setze(SX - 1, MAUL_Y + 3, SCHLAUCH)

        gx = gespann_x(f)
        if gx is not None:
            faehrt = f < DA or f >= FAHRT
            beine = ("weit" if (f // 3) % 2 else "eng") if faehrt else "steht"
            kaut = [False, False]                                    # vorn, hinten
            for i, start in enumerate(MOEHREN):
                t = f - start - (6 if i % 2 == 0 else 16)            # ab hier ist die Möhre am Maul
                if 0 <= t < 24 and (t // 2) % 2:
                    kaut[i % 2] = True
            huepf = 1 if MUENZE + 10 <= f < MUENZE + 13 else 0
            bild.figur(gx, FUSS - 9, SCHLITTEN, S_FARBEN)
            if MUENZE - 2 <= f < MUENZE + 9:                         # Arm hoch: wirft die Münze
                bild.setze(gx + 7, FUSS - 4, NACHTBLAU)
                bild.setze(gx + 7, FUSS - 5, ROT)
            bild.rechteck(gx + 13, 9, 2, 1, GELB)                    # Zugstränge
            bild.rechteck(gx + HINTEN + 9, 9, 4, 1, GELB)
            rentier(bild, gx + HINTEN, FUSS - 8 - huepf, beine, kaut[1])
            rentier(bild, gx + VORN, FUSS - 8 - huepf, beine, kaut[0])

        for i, start in enumerate(MOEHREN):                          # Möhren
            t = f - start
            if i % 2 == 0:                                           # vorn: aus der Pistole ins Maul
                maul = HALT + VORN + 11
                if 0 <= t < 6:
                    moehre(bild, SX - 4 - t // 2, 1 + t // 2)
                    bild.setze(SX - 4, MAUL_Y, ORANGE)               # … noch ohne Kraut
                elif 6 <= t < 22:
                    moehre(bild, maul, 4 - (t - 6) // 4)
            else:                                                    # hinten: im Bogen übers Geweih
                maul = HALT + HINTEN + 11
                if 0 <= t < 4:
                    bild.rechteck(SX - 4 - t // 2, MAUL_Y, 1 + t // 2, 1, ORANGE)
                elif 4 <= t < 16:
                    moehre_flug(bild, (t - 4) / 11)
                elif 16 <= t < 32:
                    moehre(bild, maul, 4 - (t - 16) // 4)
        if MUENZE <= f < MUENZE + 10:                                # Goldmünze vom Schlitten zur Säule
            s = (f - MUENZE) / 9
            bild.setze(HALT + 9 + (SX + 1 - HALT - 9) * s, 6 - 4 * 5.5 * s * (1 - s), GELB)
        liste.append(bild)
    return liste
