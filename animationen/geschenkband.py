"""Geschenkband: In der Packstube beim Weihnachtsmann wartet ein blaues Paket auf seine Schleife;
links stehen schon zwei fertige Geschenke, rechts hängt eine Bandrolle an der Wand. Ein Wichtel
(gelbe Zipfelmütze, grünes Gewand) rollt eine große Rolle rotes Geschenkband herein, hüpft mit dem
Bandende aufs Paket, zieht Band nach, legt es vorn ums Paket und will oben die Schleife binden. Die
Schlinge rutscht ihm über den Kopf; er dreht sich, um sie loszuwerden – und wickelt sich dabei
selbst ein: Das Band läuft vom Paket und von der Rolle auf ihn, Schlaufen stehen ab, bis er als
rundes, über Kreuz verschnürtes Päckchen mit Schleife auf dem Kopf dasitzt. Ihm ist schwindelig
(Sternchen), er stemmt sich gegen das Band, strampelt, kippelt, kullert vom Paket und holpert über
Schleife und Mütze davon. Das Paket steht wieder ohne Band da – 255 Bilder, die Runde schließt
ohne Sprung.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum schwarze Wand, eine Zeile Dielen, Pakete aus lauter
gleichen Spalten (Band senkrecht), eine einzige kleine Figur, kein Fenster. Die zwei Geschenke
links kosten rund 15 KB, die Bandrolle an der Wand rund 13 KB (eine zweite Rolle daneben hätte
noch einmal rund 10 KB gekostet). Mütze gelb und Stiefel hell statt rot, damit sich das rote Band
abhebt.
"""
import math

from basis import B, GELB, GRUEN, HAUT, ROT, WEISS, Bild

NAME = "geschenkband"
TITEL = "Wichtel verheddert sich im Geschenkband"

WAND = (0, 0, 0)
BODEN = (66, 30, 4)                            # Dielen (dunkel, sonst leuchtet Holz orange)
PAPIER = (0, 45, 150)                          # Paket: große Fläche gedämpft
PAPIER_HELL = (60, 110, 235)                   # … Oberkante
BAND = ROT
BAND_DUNKEL = (150, 0, 20)                     # Marke auf der Rolle (zeigt das Drehen)
KERN = (255, 190, 0)                           # Pappkern der Rolle
AUGE = (50, 25, 10)
STIEFEL = (220, 220, 235)
LILA_PAPIER = (100, 0, 150)                    # fertige Geschenke links
GOLDBAND = (255, 170, 0)
GRUENES_PAPIER = (0, 120, 105)
WEISSBAND = (200, 200, 215)
TUERKISROLLE = (0, 160, 150)                   # Bandrolle auf dem Wandbrett rechts
PAPPE = (120, 120, 135)

PX, PB, PY = 33, 14, 10                        # Paket: linke Kante, Breite, oberste Zeile (bis Zeile 14)
FUSS_Y = 14                                    # hier stehen die Füße auf dem Boden (Dielen in Zeile 15)
OBEN_Y = PY - 1                                # … und hier auf dem Paket
WX = 37                                        # linke Spalte des Wichtels, wenn er mitten auf dem Paket steht
MITTE = WX + 2                                 # seine Mittelspalte
ROLLE_X = 27                                   # linke Spalte der Rolle, wenn sie neben dem Paket liegt
START_X = ROLLE_X - 6                          # dort steht dann der Wichtel
STREIFEN_X = 39                                # Band vorn am Paket (zwei Spalten)

# Wichtel, 5 breit: w Bommel/Bart, y Mütze, h Gesicht, a Auge, g Gewand, s Stiefel
# von der Seite (Blick nach rechts)
SEITE = ["w....", ".yy..", ".yyy.", ".hah.", ".gww.", ".ggg.", ".ggg.", ".s.s."]
SCHIEBT = ["w.....", ".yy...", ".yyy..", ".hah..", ".gwwgg", ".ggg..", ".ggg..", ".s.s.."]
SCHIEBT_GEHT = ["......", "wyy...", ".yyy..", ".hah..", ".gwwgg", ".ggg..", ".ggg..", "..s..."]
SPRINGT = ["w....", ".yy..", ".yyy.", ".hah.", "ggww.", ".ggg.", ".ggg.", "s...s"]
BUECKT = [".....", "w....", ".yy..", ".yyy.", ".hah.", ".gwwg", ".gggg", ".s.s."]
ARME_SEIT = ["w....", ".yy..", ".yyy.", ".hah.", "ggwwg", ".ggg.", ".ggg.", ".s.s."]
ARME_HOCH = ["w....", "gyy.g", "gyyyg", ".hah.", ".gww.", ".ggg.", ".ggg.", ".s.s."]
# von vorn und von hinten (beim Drehen)
VORN = ["..w..", "..y..", ".yyy.", ".hhh.", ".www.", ".ggg.", ".ggg.", ".s.s."]
HINTEN = ["..w..", "..y..", ".yyy.", ".yyy.", ".ggg.", ".ggg.", ".ggg.", ".s.s."]
DREHUNG = [(SEITE, False), (VORN, False), (SEITE, True), (HINTEN, False)]
FARBEN = {"w": WEISS, "y": GELB, "h": HAUT, "a": AUGE, "g": GRUEN, "s": STIEFEL, "R": BAND, "k": KERN}

# Rolle Geschenkband
ROLLE = [".RRR.", "RRRRR", "RRkRR", "RRRRR", ".RRR."]
MARKE = [(1, 1), (1, 3), (3, 3), (3, 1)]       # (Zeile, Spalte) der dunklen Marke, im Uhrzeigersinn
ROLLE_KLEIN = ["RRR", "RkR", "RRR"]

# Verschnürter Wichtel als rundes Päckchen, 11×11 um die Mitte (5, 5): Schleife und Bommel oben,
# Gesicht mit Band über der Nase, Band über Kreuz, Stiefel unten
BALL_A = ["...........",
          "..RR.w.RR..",
          "...RRyRR...",
          "...haRah...",
          "..gggRggg..",
          "..RRRRRRR..",
          "..gggRggg..",
          "...ggRgg...",
          "....sRs....",
          "...........",
          "..........."]
BALL_ZU = BALL_A[:3] + ["...hhRhh..."] + BALL_A[4:]                 # blinzelt
BALL_STRAMPELT = [BALL_A[:8] + ["...s.R.s...", "...........", "..........."], BALL_A]
# stemmt sich mit zugekniffenen Augen gegen das Band: einen Pixel breiter
BALL_STEMMT = BALL_A[:3] + ["...hhRhh...", ".ggggRgggg.", ".RRRRRRRRR.", ".ggggRgggg."] + BALL_A[7:]
# dasselbe um 45° im Uhrzeigersinn gedreht (Schleife rechts oben)
BALL_B = ["......R....",
          "......RR...",
          "....ghR.w..",
          "...Rggay.R.",
          "..ggRgRaRRR",
          "..gggRggh..",
          "..sgRgRgg..",
          "...RgggR...",
          "....sgg....",
          "...........",
          "..........."]

# Ablauf
T_KOMMT, T_DA, T_SPRUNG, T_OBEN = 3, 37, 47, 57
T_LEGT, T_ENDEN, T_SCHLINGE, T_RUTSCHT = 67, 81, 89, 101
T_WIRBEL, T_PAKET, T_KIPPT, T_ROLLT = 109, 171, 212, 224
# Kippeln vor dem Abrollen: (Versatz, Lage) je Bild; zuletzt holt er nach links Schwung (Lage 7)
KIPPELN = [(-1, 0), (-1, 0), (0, 0), (1, 0), (1, 0), (0, 0), (-1, 0), (-1, 7), (-2, 7), (-2, 7), (-1, 7),
           (0, 0)]
SCHLAUFEN = [((1, 6), (2, 5)), ((1, 8), (2, 7)), (), ((-1, 5), (-2, 4))]     # stehen beim Wickeln ab
ABROLLEN = 9                                   # so viele Bilder rollt das Päckchen noch auf dem Paket
# Sternchen kreisen um den Kopf (ihm ist schwindelig): Versatz zur Mitte und Zeile, vorn herum
STERNBAHN = [(-5, 3), (-4, 1), (-2, 0), (1, 0), (4, 1), (5, 3)]


def drehen(zeilen):
    """Dreht ein quadratisches Sprite um 90° im Uhrzeigersinn."""
    n = len(zeilen)
    return ["".join(zeilen[n - 1 - c][r] for c in range(n)) for r in range(n)]


def _lagen():
    """Acht Lagen des rollenden Päckchens, je 45° weiter im Uhrzeigersinn, und wie weit jede Lage
    unter den Ballrand (Zeile 8) hinausragt – so hoch holpert das Päckchen über Schleife und Mütze."""
    lagen, a, b = [], BALL_A, BALL_B
    for _ in range(4):
        lagen += [a, b]
        a, b = drehen(a), drehen(b)
    hupf = [max(r for r, zeile in enumerate(lage) if zeile.strip(".")) - 8 for lage in lagen]
    return lagen, hupf


LAGEN, HUPF = _lagen()


def rolle(bild, x, y, groesse, dreh):
    """Bandrolle im 5×5-Feld ab (x, y); groesse 2 = voll, 1 = klein, 0 = nur noch der Kern."""
    if groesse == 2:
        bild.figur(x, y, ROLLE, FARBEN)
        r, c = MARKE[dreh % 4]
        bild.setze(x + c, y + r, BAND_DUNKEL)
    elif groesse == 1:
        bild.figur(x + 1, y + 2, ROLLE_KLEIN, FARBEN)
    else:
        bild.setze(x + 2, y + 4, KERN)


def kulisse(bild):
    """Dielen, links zwei fertige Geschenke, rechts das Wandbrett, in der Mitte das Paket ohne Band."""
    bild.rechteck(0, 15, B, 1, BODEN)
    bild.rechteck(2, 10, 8, 5, LILA_PAPIER)
    bild.rechteck(5, 10, 2, 5, GOLDBAND)
    bild.rechteck(3, 6, 6, 4, GRUENES_PAPIER)
    bild.rechteck(5, 6, 2, 4, WEISSBAND)
    bild.rechteck(4, 5, 4, 1, WEISSBAND)                             # Schleife
    bild.setze(4, 4, WEISSBAND)
    bild.setze(7, 4, WEISSBAND)
    bild.rechteck(56, 5, 6, 1, BODEN)                                # Wandbrett mit einer Bandrolle,
    bild.figur(57, 0, ROLLE, {"R": TUERKISROLLE, "k": PAPPE})
    bild.rechteck(62, 4, 1, 4, TUERKISROLLE)                         # … ihr Ende hängt herunter
    bild.rechteck(PX, PY, PB, 5, PAPIER)
    bild.rechteck(PX, PY, PB, 1, PAPIER_HELL)


def drehschritt(u):
    """Wie oft sich der Wichtel bis zum Bild u des Wirbels weitergedreht hat (wird immer schneller)."""
    if u < 16:
        return u // 3
    if u < 36:
        return 5 + (u - 16) // 2
    return 15 + (u - 36)


def wirbel(bild, f):
    """Der Wichtel dreht sich und wickelt sich ein; Band läuft vom Paket und von der Rolle auf ihn."""
    u = f - T_WIRBEL
    rest = 5 - min(5, max(0, (u - 8) // 2))                          # das Band läuft vom Paket herunter
    bild.rechteck(STREIFEN_X, PY, 2, rest, BAND)
    halb = 2 if u < 20 else 3                                        # halbe Breite des Wickels
    if u < 46:                                                       # Rolle dreht sich und wird kleiner
        groesse = 2 if u < 22 else 1 if u < 40 else 0
        rolle(bild, ROLLE_X, 10, groesse, drehschritt(u))
        bild.linie(ROLLE_X + 2, (9, 11, 13)[2 - groesse], MITTE - halb - 1, 7, BAND)
    elif u < 50:                                                     # das Ende schnellt mit dem Kern hinterher
        k = u - 46
        ex, ey = ROLLE_X + 2 + 2 * k, 13 - 2 * k
        bild.linie(ex, ey, MITTE - halb - 1, 7, BAND)
        bild.setze(ex, ey, KERN)
    pose, spiegeln = DREHUNG[drehschritt(u) % 4]
    if u < 34:
        bild.figur(WX, OBEN_Y - 7, pose, FARBEN, spiegeln)
        zeilen = [(7, 2)] if u < 8 else [(6, 2), (7, halb), (8, 2)]
    else:                                                            # nur noch Mütze und Stiefel schauen heraus
        bild.figur(WX, OBEN_Y - 7, pose[:3], FARBEN, spiegeln)
        bild.figur(WX, OBEN_Y, [".s.s."], FARBEN)
        zeilen = [(5, 2), (6, 3), (7, 3), (8, 2)] if u < 50 else [(4, 2), (5, 3), (6, 3), (7, 3), (8, 2)]
    for y, h in zeilen:                                              # Bandlagen wandern
        rot = (y + u // 2) % 2 == 0 or u < 8
        bild.rechteck(MITTE - h, y, 2 * h + 1, 1, BAND if rot else GRUEN)
    if 12 <= u < 58:                                                 # Schlaufen stehen ab
        for dx, y in SCHLAUFEN[(u // 3) % 4]:
            bild.setze(MITTE + dx + (halb if dx > 0 else -halb), y, BAND)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        kulisse(bild)

        if T_KOMMT <= f < T_DA:                                      # schiebt die Rolle herein
            x = round(-11 + (f - T_KOMMT) * (START_X + 11) / (T_DA - T_KOMMT))
            rolle(bild, x + 6, 10, 2, (x + 12) // 3)
            bild.figur(x, FUSS_Y - 7, SCHIEBT_GEHT if (f // 3) % 2 else SCHIEBT, FARBEN)
        elif T_DA <= f < T_SPRUNG:                                   # freut sich aufs Paket, greift das Bandende
            u = f - T_DA
            rolle(bild, ROLLE_X, 10, 2, 0)
            if u < 7:
                hopst = 1 if u in (2, 3, 5, 6) else 0
                bild.figur(START_X, FUSS_Y - 7 - hopst, ARME_HOCH if hopst else SEITE, FARBEN)
            else:
                bild.figur(START_X, FUSS_Y - 7, SCHIEBT, FARBEN)
                bild.setze(ROLLE_X - 1, 10, BAND)
        elif T_SPRUNG <= f < T_OBEN:                                 # springt mit dem Bandende aufs Paket
            s = (f - T_SPRUNG + 1) / (T_OBEN - T_SPRUNG)
            x = round(START_X + (WX - START_X) * s)
            fuss = round(FUSS_Y - (FUSS_Y - OBEN_Y) * s - 4 * math.sin(math.pi * s))
            rolle(bild, ROLLE_X, 10, 2, f // 2)
            bild.linie(ROLLE_X + 2, 9, x, fuss - 3, BAND)
            bild.figur(x, fuss - 7, SPRINGT, FARBEN)
        elif T_OBEN <= f < T_LEGT:                                   # zieht Band nach (Blick zur Rolle)
            zug = (f - T_OBEN) % 4 < 2
            rolle(bild, ROLLE_X, 10, 2, (f - T_OBEN) // 2)
            if zug:
                bild.linie(ROLLE_X + 2, 9, WX - 1, OBEN_Y - 3, BAND)
                bild.figur(WX - 1, OBEN_Y - 7, SCHIEBT, FARBEN, spiegeln=True)
            else:
                bild.linie(ROLLE_X + 2, 9, WX, OBEN_Y - 3, BAND)
                bild.figur(WX, OBEN_Y - 7, ARME_SEIT, FARBEN, spiegeln=True)
        elif T_LEGT <= f < T_ENDEN:                                  # legt das Band vorn ums Paket
            u = f - T_LEGT
            rolle(bild, ROLLE_X, 10, 2, u // 3 if u < 10 else 0)
            bild.linie(ROLLE_X + 2, 9, WX - 1, OBEN_Y - 3, BAND)
            bild.rechteck(STREIFEN_X, PY, 2, min(5, u // 2 + 1), BAND)
            hopst = 1 if u in (11, 12) else 0
            bild.figur(WX, OBEN_Y - 7 - hopst, BUECKT if u < 10 else SEITE, FARBEN)
        elif T_ENDEN <= f < T_RUTSCHT:                               # nimmt beide Enden, schlägt die Schlinge
            rolle(bild, ROLLE_X, 10, 2, 0)
            bild.rechteck(STREIFEN_X, PY, 2, 5, BAND)
            if f < T_SCHLINGE:                                       # ein Ende in jeder Hand
                bild.linie(ROLLE_X + 2, 9, WX - 1, OBEN_Y - 3, BAND)
                bild.figur(WX, OBEN_Y - 7, ARME_SEIT, FARBEN)
                bild.rechteck(WX + 5, OBEN_Y - 3, 1, 2 + (f - T_ENDEN) // 4, BAND)
            else:                                                    # Arme hoch: Schlinge über dem Kopf
                u = f - T_SCHLINGE
                bild.linie(ROLLE_X + 2, 9, WX - 1, OBEN_Y - 5, BAND)
                bild.figur(WX, OBEN_Y - 7, ARME_HOCH, FARBEN)
                if u < 3:
                    bild.rechteck(WX + 5, OBEN_Y - 5, 1, 2, BAND)
                elif (u // 3) % 2:                                   # weite Schlinge …
                    bild.rechteck(WX - 1, 1, 1, 2, BAND)
                    bild.rechteck(WX + 5, 1, 1, 2, BAND)
                    bild.rechteck(WX, 0, 5, 1, BAND)
                else:                                                # … und enge
                    bild.setze(WX, 1, BAND)
                    bild.setze(WX + 4, 1, BAND)
                    bild.rechteck(WX + 1, 0, 3, 1, BAND)
        elif T_RUTSCHT <= f < T_WIRBEL:                              # die Schlinge rutscht ihm über den Kopf
            u = f - T_RUTSCHT
            rolle(bild, ROLLE_X, 10, 2, 0)
            bild.rechteck(STREIFEN_X, PY, 2, 5, BAND)
            y = min(OBEN_Y - 2, 2 + u)
            bild.linie(ROLLE_X + 2, 9, WX - 1, max(y, OBEN_Y - 5), BAND)
            hopst = 1 if u in (6, 7) else 0
            bild.figur(WX, OBEN_Y - 7 - hopst, ARME_HOCH if u < 4 else SEITE, FARBEN)
            bild.rechteck(WX, y - hopst, 5, 1, BAND)
        elif T_WIRBEL <= f < T_PAKET:                                # dreht sich und wickelt sich ein
            wirbel(bild, f)
        elif T_PAKET <= f < T_KIPPT:                                 # sitzt verschnürt da
            u = f - T_PAKET
            hopst = 1 if u in (0, 1, 32, 33, 36, 37) else 0          # die Schleife springt auf; später hopst er
            zeilen = BALL_A
            if u in (6, 7, 12, 13, 39, 40):
                zeilen = BALL_ZU
            elif 19 <= u < 23 or 26 <= u < 30:                       # stemmt sich zweimal gegen das Band
                zeilen = BALL_STEMMT
            elif 32 <= u < 38:                                       # strampelt
                zeilen = BALL_STRAMPELT[(u // 2) % 2]
            bild.figur(MITTE - 5, OBEN_Y - 8 - hopst, zeilen, FARBEN)
            if 2 <= u < 16:                                          # ihm ist schwindelig: zwei Sternchen kreisen
                for versatz in (0, 4):
                    k = ((u - 2) // 2 + versatz) % 8
                    if k < len(STERNBAHN):
                        bild.setze(MITTE + STERNBAHN[k][0], STERNBAHN[k][1], GELB)
        elif T_KIPPT <= f < T_ROLLT:                                 # kippelt und holt Schwung
            dx, lage = KIPPELN[f - T_KIPPT]
            bild.figur(MITTE - 5 + dx, OBEN_Y - 8, LAGEN[lage], FARBEN)
        elif f >= T_ROLLT:                                           # kullert vom Paket und holpert davon
            t = f - T_ROLLT
            if t <= ABROLLEN:                                        # rollt an bis zur Kante
                weg, unten = 0.5 * t + 0.05 * t * t, OBEN_Y
            else:                                                    # fällt, springt einmal auf, rollt weiter
                k = t - ABROLLEN
                weg = 0.5 * ABROLLEN + 0.05 * ABROLLEN ** 2 + 1.3 * k
                unten = min(FUSS_Y, round(OBEN_Y + 0.7 * k * k)) - (0, 0, 0, 0, 1, 2, 1)[k if k < 7 else 0]
            lage = int(weg / 2.75) % 8
            cx = round(MITTE + weg)
            grund = OBEN_Y if cx - 3 < PX + PB else FUSS_Y           # über dem Paket oder über den Dielen
            unten = min(unten, grund - HUPF[lage])                   # holpert über Schleife und Mütze
            if cx < B + 6:
                bild.figur(cx - 5, unten - 8, LAGEN[lage], FARBEN)
        liste.append(bild)
    return liste
