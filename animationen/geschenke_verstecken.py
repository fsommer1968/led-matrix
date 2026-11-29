"""Geschenke verstecken: Im hellen Flur steht ein hoher dunkler Kleiderschrank. Mama, einen Turm
bunter Pakete auf dem Arm und eins auf dem Kopf, schaut sich verstohlen nach links und rechts um,
schleicht zum Schrank, öffnet ihn und stopft die Pakete eins nach dem anderen hinein. Die Tür geht
kaum zu, also drückt sie sich mit dem Rücken dagegen, bis Ruhe ist, und schleicht erleichtert
davon – da springt die Tür wieder auf, und eine Lawine bunter Pakete purzelt (sich überschlagend)
heraus auf den Boden. Genau da kommt das Kind um die Ecke. Mama springt breitbeinig mit
ausgebreiteten Armen davor, das Kind macht große Augen und hüpft, um vorbeizuschauen; Mama hält
ihm die Augen zu und schiebt es wieder um die Ecke, eilt zurück und rafft die Pakete in Windeseile
wieder auf den Arm. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet: einfarbige Wand, Schrank und Boden, Pakete einfarbig mit waagerechtem Band
(nur wenn sie sich überschlagen, steht es senkrecht), Figuren fünf Spalten breit, nur ein kleiner
Kranz an der Wandecke. Schrank in den dunklen Brauntönen aus basis.py vor der hellen Wand, das
Innere dunkel blaugrau, damit das Holz sich davon abhebt.
"""
import math

from basis import B, BLAU, BRAUN, GELB, GOLD, HAUT, HELLBRAUN, LILA, ORANGE, PINK, ROT, TUERKIS, WEISS, Bild

NAME = "geschenke_verstecken"
TITEL = "Geschenke verstecken"
MODELL = "Opus 5.5 hoch"

WAND = (80, 86, 104)                           # heller Flur (große Fläche, gedämpft)
ECKE = (62, 66, 82)                            # Kante der Wandecke rechts
BODEN = (40, 40, 52)
INNEN = (12, 12, 30)                           # Schrankinneres, dunkel blaugrau
KNAUF = GOLD
KRANZ = (0, 120, 40)
STANGE = (70, 70, 80)
MAENTEL = [(5, 3, 7, (90, 0, 25)), (9, 3, 6, (0, 35, 110)), (13, 2, 8, (55, 55, 65))]
GRUEN = (0, 200, 60)

HAAR = (70, 0, 45)
KLEID = (0, 150, 70)
SCHUH = (40, 0, 30)
AUGE = (40, 20, 10)
K_HAAR = (255, 200, 40)
SCHLAFANZUG = (0, 150, 255)
WEISS_AUGE = WEISS

# Schrank: Korpus x = 3…16, y = 0…14; Tür x = 4…15, y = 1…13, Angel links
SX, SB = 3, 14
TX, TB, TY, TH = 4, 12, 1, 13
KRANZ_X = 61
ECKE_X = 58                                     # ab hier verdeckt die Wandecke

# Pakete: Breite, Höhe, Papier, Band
PAKETE = [(4, 3, ROT, GELB), (4, 3, BLAU, WEISS), (3, 3, GELB, ROT), (3, 3, PINK, WEISS),
          (4, 3, LILA, GELB), (3, 3, TUERKIS, ROT), (3, 2, ORANGE, BLAU)]
# im Arm: (dx zur linken Kante der Mama, y oben); P6 balanciert auf dem Kopf
ARM = [(-1, 11), (3, 11), (0, 8), (3, 8), (-1, 5), (3, 5), (1, 1)]
# im Schrank (x, y oben), gestopft in der Reihenfolge 6, 5, 4, … (von oben vom Stapel)
FACH = {6: (4, 12), 5: (7, 11), 4: (10, 11), 3: (4, 9), 2: (8, 8), 1: (11, 8), 0: (6, 5)}
# auf dem Boden (x, y oben)
LIEGT = {0: (16, 12), 1: (21, 12), 2: (12, 12), 3: (18, 9), 4: (29, 12), 5: (13, 9), 6: (25, 13)}
REIHE = [6, 5, 4, 3, 2, 1, 0]                   # Stopf-Reihenfolge

# Mama, fünf Spalten breit, y = 3…14 (12 Zeilen)
KOPF = {0: [".HHH.", "HasaH", "HsssH"],
        -1: ["HHHH.", "asHH.", "ssH.."],                       # nach links gedreht
        1: [".HHHH", ".HHsa", "..Hss"]}
RUMPF = [".kkk.", "kkkkk", "kkkkk", "skkks", ".kkk.", ".kkk.", "kkkkk"]
BEINE = [[".s.s.", ".b.b."], [".s.s.", "b..b."], [".s.s.", ".b..b"]]
TRAEGT = [".kkk.", "kkkkk", "kkkkk", "kkkkk", ".kkk.", ".kkk.", "kkkkk"]     # Hände am Stapel
# breitbeinig, Arme ausgebreitet (9 breit, linke Kante 2 links von der normalen)
BREIT = ["...HHH...", "..HasaH..", "..HsssH..", "...kkk...", "skkkkkkks", "...kkk...", "...kkk...",
         "...kkk...", "..kkkkk..", "..kkkkk..", ".s.....s.", "bb.....bb"]
BREIT_HOCH = ["s.......s", "k..HHH..k", "k.HasaH.k", "kkHsssHkk", "...kkk...", "...kkk...",
              "...kkk...", "...kkk...", "..kkkkk..", "..kkkkk..", ".s.....s.", "bb.....bb"]
# Hände hoch vor Schreck (7 breit, linke Kante 1 links), Mund offen
SCHRECK = ["s.HHH.s", "kHasaHk", "kHsasHk", "kkkkkkk", "..kkk..", "..kkk..", "..kkk..", "..kkk..",
           "..kkk..", ".kkkkk.", "..s.s..", "..b.b.."]
# Hände abklopfen (normaler Rumpf mit Händen vor dem Bauch)
KLOPFT = [[".kkk.", "kkkkk", "kkkkk", "kssk.", ".kkk.", ".kkk.", "kkkkk"],
          [".kkk.", "kkkkk", "kkkkk", ".kssk", ".kkk.", ".kkk.", "kkkkk"]]

# Kind (Blick nach links), fünf Spalten breit, y = 7…14
K_KOPF = [".hhh.", "sahh.", "sssh."]
K_GROSS = [".hhh.", "wwhh.", "awsh."]          # große Augen
K_ZU = [".hhh.", "HHhh.", "sssh."]             # Mamas Hand über den Augen (H = Haut der Mama)
K_RUMPF = [".ppp.", "pppp.", ".ppp."]
K_BEINE = [[".p.p.", ".s.s."], ["p..p.", "s...s"], [".pp..", "..s.."]]

FARBEN = {"H": HAAR, "a": AUGE, "s": HAUT, "k": KLEID, "b": SCHUH, "h": K_HAAR, "p": SCHLAFANZUG,
          "w": WEISS_AUGE}
K_FARBEN = {**FARBEN, "H": HAUT}

# Ablauf (Bildnummern)
XS = 26                                         # hier steht Mama am Anfang mit allen Paketen
SCHLEICHT, AM_SCHRANK = 26, 40                  # schleicht von XS nach X_SCHRANK
X_SCHRANK = 17
AUF1 = 41                                       # Tür öffnet sich
STOPFT, TAKT = 47, 5                            # Paket k fliegt ab STOPFT + k·TAKT in den Schrank
ZU1 = 84                                        # Tür wird zugedrückt
AN_TUER, DRUECKT, LOS = 89, 94, 116             # Mama stellt sich mit dem Rücken davor, drückt, geht
X_TUER, X_WEG = 7, 30
ERLEICHTERT = 128                               # klopft die Hände ab
AUF2 = 136                                      # Tür springt auf, Lawine
KIND_KOMMT, KIND_DA = 148, 162
X_KIND = 48
X_STOPP = 52                                    # bis hierhin geht Mama mit
SPRINGT, STEHT_BREIT = 152, 158
X_BREIT = 41
HUEPF = [(170, 176), (182, 188)]
HAELT = 194
SCHIEBT, WEG = 204, 222                         # beide nach rechts, Kind verschwindet um die Ecke
ZURUECK = 224                                   # Mama eilt zurück
RAFFT = 236                                     # Paket k fliegt ab RAFFT + k·2 zurück in den Arm


def paket(bild, k, x, y, gedreht=False):
    w, h, papier, band = PAKETE[k]
    x, y = round(x), round(y)
    if gedreht:                                                    # überschlägt sich: Band senkrecht
        w, h = h, w
        bild.rechteck(x, y, w, h, papier)
        bild.rechteck(x + w // 2, y, 1, h, band)
    else:                                                          # Band waagerecht (gleiche Spalten)
        bild.rechteck(x, y, w, h, papier)
        bild.rechteck(x, y + h // 2, w, 1, band)


def bogen_bahn(a, b, s, hub):
    """Punkt auf einem Bogen von a nach b (s = 0…1), hub Pixel über der Geraden."""
    return (a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s - hub * math.sin(math.pi * s))


def tuerbreite(f):
    """Sichtbare Breite des Türblatts (wird zur Angel hin schmal, wenn sie offen steht)."""
    if f < AUF1:
        return TB
    if f < ZU1:
        return max(2, TB - (f - AUF1) * 2)
    if f < ZU1 + 4:                                                # Mama drückt sie mit den Händen zu
        return 2 + (f - ZU1) * 3
    if f < AN_TUER + 1:                                            # springt ein Stück wieder auf
        return TB if f == ZU1 + 4 else 9
    if f < AUF2:
        w = min(TB, 9 + (f - AN_TUER) // 2)                        # Mama lehnt sich mit dem Rücken dagegen
        if DRUECKT <= f < LOS - 6 and (f // 3) % 2:
            w = TB - 1                                              # klappert, Spalt
        return w
    if f < AUF2 + 2:
        return TB - 6 * (f - AUF2 + 1)
    if f < AUF2 + 8:
        return [3, 2, 4, 2, 3, 2][f - AUF2 - 2]                    # schwingt nach
    if f < ZURUECK:
        return 2
    return min(TB, 2 + (f - ZURUECK) // 2)                         # schwingt langsam von selbst zu


def schrank(bild, f):
    bild.rechteck(SX - 1, 0, SB + 2, 1, HELLBRAUN)                 # Gesims
    bild.rechteck(SX, 1, SB, 14, BRAUN)
    bild.rechteck(SX, 14, 1, 1, HELLBRAUN)                         # Füße
    bild.rechteck(SX + SB - 1, 14, 1, 1, HELLBRAUN)
    bild.rechteck(TX, TY, TB, TH, INNEN)
    if tuerbreite(f) < TB:                                         # Stange mit Mänteln
        bild.rechteck(TX, 2, TB, 1, STANGE)
        for x, b, h, farbe in MAENTEL:
            bild.rechteck(x, 3, b, h, farbe)


def tuer(bild, f):
    w = tuerbreite(f)
    bild.rechteck(TX, TY, w, TH, BRAUN)
    bild.rechteck(TX, TY, 1, TH, HELLBRAUN)
    bild.rechteck(TX + w - 1, TY, 1, TH, HELLBRAUN)
    if w > 4:
        bild.setze(TX + w - 3, 7, KNAUF)


def wo_paket(k, f):
    """Liefert (x, y, gedreht, hinter_tuer) oder None, wenn Mama es trägt (dann zeichnet sie es)."""
    i = REIHE.index(k)
    start = STOPFT + i * TAKT
    if f < start:
        return None
    arm = (X_SCHRANK + ARM[k][0], ARM[k][1])
    if f < start + TAKT:                                           # fliegt in den Schrank
        s = (f - start + 1) / TAKT
        x, y = bogen_bahn(arm, FACH[k], s, 3)
        return x, y, False, False
    if f < AUF2 + 1:
        return FACH[k][0], FACH[k][1], False, True
    # Lawine: die oberen zuerst
    los = AUF2 + 1 + (6 - i) * 2
    dauer = 9
    if f < los:
        return FACH[k][0], FACH[k][1], False, True
    if f < los + dauer:
        s = (f - los + 1) / dauer
        x, y = bogen_bahn(FACH[k], LIEGT[k], s, 4)
        return x, y, (f - los) % 4 >= 2, False
    rafft = RAFFT + (6 - i) * 2
    if f < rafft:
        y = LIEGT[k][1] - (1 if f - los - dauer in (0, 1) else 0)  # federt einmal
        return LIEGT[k][0], y, False, False
    if f < rafft + 5:                                              # zurück in den Arm
        s = (f - rafft + 1) / 5
        x, y = bogen_bahn(LIEGT[k], (XS + ARM[k][0], ARM[k][1]), s, 3)
        return x, y, False, False
    return None


def im_arm(k, f):
    """Trägt Mama Paket k gerade?"""
    i = REIHE.index(k)
    return f < STOPFT + i * TAKT or f >= RAFFT + (6 - i) * 2 + 5


def mama(f):
    """Liefert (x links, Zeilen, Kopf-Versatz für das Kopfpaket oder None, Arm zum Kind)."""
    blick = 0
    if f < SCHLEICHT:
        blick = [0, -1, -1, 1, 1, -1, 0][min(6, f // 4)]
        x = XS
        beine = 0
    elif f < AM_SCHRANK:
        t = f - SCHLEICHT
        x = round(XS + (X_SCHRANK - XS) * t / (AM_SCHRANK - SCHLEICHT))
        beine = 1 + (t // 2) % 2
        blick = -1 if t < 7 else 1
    elif f < AN_TUER:
        x, beine = X_SCHRANK, 0
        blick = -1 if f < ZU1 + 2 else 0
    elif f < DRUECKT:
        t = f - AN_TUER
        x = round(X_SCHRANK + (X_TUER - X_SCHRANK) * (t + 1) / (DRUECKT - AN_TUER))
        beine = 1 + t % 2
    elif f < LOS:
        x = X_TUER + (1 if (f // 3) % 2 and f < LOS - 6 else 0)
        return x - 2, BREIT, None, None
    elif f < ERLEICHTERT:
        t = f - LOS
        x = round(X_TUER + (X_WEG - X_TUER) * (t + 1) / (ERLEICHTERT - LOS))
        beine = 1 + (t // 2) % 2
        blick = -1
    elif f < AUF2:
        zeilen = KOPF[0] + KLOPFT[(f // 2) % 2] + BEINE[0]
        return X_WEG, zeilen, None, None
    elif f < SPRINGT:
        return X_WEG - 1, SCHRECK, None, None
    elif f < STEHT_BREIT:
        t = f - SPRINGT
        x = round(X_WEG + (X_BREIT - X_WEG) * (t + 1) / (STEHT_BREIT - SPRINGT))
        return x - 2, BREIT, None, None
    elif f < HAELT:
        x = X_BREIT
        for a, b in HUEPF:                                         # Kind hüpft, Mama reckt sich
            if a <= f < b:
                return x - 2, BREIT_HOCH, None, None
        return x - 2, BREIT, None, None
    elif f < WEG:
        t = max(0, f - SCHIEBT)
        x = min(X_STOPP, round(X_KIND - 5 + t * 0.8))
        zeilen = KOPF[1] + RUMPF + BEINE[(1 + (t // 2) % 2) if t else 0]
        return x, zeilen, None, (x + 5, kind(f)[0])
    elif f < ZURUECK:
        return X_STOPP, KOPF[-1] + RUMPF + BEINE[0], None, None
    else:
        t = f - ZURUECK
        x = max(XS, round(X_STOPP - t * 2.4))
        beine = 1 + (t // 2) % 2 if x > XS else 0
        blick = -1 if x > XS else 0
    zeilen = KOPF[blick] + (TRAEGT if any(im_arm(k, f) for k in range(6)) else RUMPF) + BEINE[beine]
    return x, zeilen, blick, None


def kind(f):
    """Liefert (x links, Zeilen, Farben, gespiegelt, hoch) oder None."""
    if f < KIND_KOMMT or f >= WEG + 2:
        return None
    if f < KIND_DA:
        t = f - KIND_KOMMT
        x = round(ECKE_X + 1 + (X_KIND - ECKE_X - 1) * (t + 1) / (KIND_DA - KIND_KOMMT))
        return x, K_KOPF + K_RUMPF + K_BEINE[1 + (t // 2) % 2], False, 0
    if f < HAELT:
        kopf = K_GROSS if f >= KIND_DA + 4 else K_KOPF
        hoch = 0
        for a, b in HUEPF:
            if a <= f < b:
                hoch = [1, 2, 2, 2, 1, 0][f - a]
        return X_KIND, kopf + K_RUMPF + K_BEINE[0], False, hoch
    if f < SCHIEBT:
        return X_KIND, K_ZU + K_RUMPF + K_BEINE[0], False, 0
    t = f - SCHIEBT
    x = round(X_KIND + t * 0.8)
    return x, K_ZU + K_RUMPF + K_BEINE[1 + (t // 2) % 2], True, 0


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 15, B, 1, BODEN)
        schrank(bild, f)
        lagen = [wo_paket(k, f) for k in range(7)]
        for k, lage in enumerate(lagen):                           # im Schrank, hinter der Tür
            if lage and lage[3]:
                paket(bild, k, lage[0], lage[1])
        tuer(bild, f)
        # Mama
        x, zeilen, blick, arm = mama(f)
        y0 = 15 - len(zeilen)
        if len(zeilen) == 12 and len(zeilen[0]) == 5 and f % 4 in (1, 2) and SCHLEICHT <= f < AM_SCHRANK:
            y0 -= 1                                                # wippt beim Schleichen
        bild.figur(x, y0, zeilen, FARBEN)
        if blick is not None:
            for k in range(7):
                if im_arm(k, f):
                    dx, y = ARM[k]
                    if k == 6:
                        dx += blick
                        y += y0 - 3
                    paket(bild, k, x + dx, y)
            if any(im_arm(k, f) for k in range(6)):
                bild.setze(x - 2, 10, HAUT)                        # Hände am Stapel
                bild.setze(x + 7, 10, HAUT)
        # Kind
        k_lage = kind(f)
        if k_lage:
            kx, kz, gespiegelt, hoch = k_lage
            bild.figur(kx, 15 - len(kz) - hoch, kz, K_FARBEN, spiegeln=gespiegelt)
        if arm and arm[1] > x + 5:                                 # Mamas Arm bis zu den Augen
            bild.rechteck(x + 5, 8, arm[1] - x - 5, 1, KLEID)
        for k, lage in enumerate(lagen):                           # fliegend und am Boden, vorn
            if lage and not lage[3]:
                paket(bild, k, lage[0], lage[1], lage[2])
        bild.rechteck(ECKE_X, 0, B - ECKE_X, 15, WAND)             # Wandecke verdeckt den Gang
        bild.rechteck(ECKE_X, 0, 1, 15, ECKE)
        bild.kreis(KRANZ_X, 4, 1.5, KRANZ)                         # Kranz an der Wandecke
        bild.setze(KRANZ_X, 4, WAND)
        bild.rechteck(KRANZ_X - 1, 6, 3, 1, ROT)                   # Schleife
        liste.append(bild)
    return liste
