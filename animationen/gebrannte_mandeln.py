"""Gebrannte Mandeln: Blick in den Marktstand, oben das rote Dach mit hellem Saum. Der Händler (rote
Mütze mit Pelzrand, weißer Schnurrbart, grüne Jacke) steht hinter der großen Kupferpfanne über der
blauen Gasflamme und rührt mit dem langen Holzspatel im Kreis, die Mandeln wandern in der Pfanne mit.
Links steigen Duftwölkchen auf, rechts löst sich eine große rosa Duftwolke und zieht unterm Dach
hinaus – ein Kind kommt von rechts, schnuppert, hüpft und rennt zur Theke. Der Händler legt den
Spatel ab und schöpft dreimal mit der Schaufel Mandeln in die spitze, rot-weiß gestreifte Tüte im
Ständer (der Berg wächst, das Kind reckt sich), reicht sie hinüber und winkt; das Kind freut sich und
geht mit seiner Tüte davon. Der Händler steckt eine neue Tüte auf und rührt weiter – die Runde geht
ohne Sprung in sich über, 255 Bilder.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert, und jede Spalte, die anders ist als ihre Nachbarn, kostet etwa
zehn Bytes. Darum reicht die Pfanne links aus dem Bild (kein Rand), die Mandeln sind ein Muster mit
drei Spalten Periode, Dach und Theke laufen einfarbig über die ganze Breite (kostet nichts und füllt
die rechte Seite), die Flamme pulsiert als Ganzes, die Arme haben einen rechten Winkel (waagerecht,
dann senkrecht), der abgelegte Spatel liegt waagerecht, es gibt keinen Boden und keinen Baum.
"""
import math

from basis import B, BLAU, GELB, HAUT, NACHTBLAU, ROT, WEISS, Bild

NAME = "gebrannte_mandeln"
TITEL = "Gebrannte Mandeln"
MODELL = "Fable xhigh"

RUNDE = 255
UMLAUF = 17                                    # Bilder je Rührkreis (255 = 15 Kreise)
RUEHR_BIS, RUEHR_AB = 68, 204                  # dazwischen liegt der Spatel quer über der Pfanne
SCHOEPF_AB, SCHOEPF_JE = 76, 22                # drei Schaufeln zu je 22 Bildern
SCHOEPF_BIS = SCHOEPF_AB + 3 * SCHOEPF_JE      # 142
GREIFT, HEBT, KIND_HAT, WINKT, WINK_ENDE = 148, 152, 158, 162, 180
NEU_AB, NEU_BIS = 186, 196                     # neue Tüte kommt hinter der Theke hoch
WOLKE_AB = 239                                 # die Duftwolke löst sich, sobald wieder gerührt wird

DACH_ROT, DACH_WEISS = (150, 0, 0), (150, 150, 160)
KUPFER_HELL, KUPFER, KUPFER_DUNKEL = (255, 120, 40), (170, 60, 5), (95, 30, 0)
MANDEL, SPALT = (80, 30, 0), (16, 4, 0)
MANDEL_HELL = (120, 45, 0)                     # in Schaufel und Tüte (vor dunklem Grund)
STIEL, BLATT = (150, 120, 80), (200, 165, 110)
SILBER = (170, 175, 200)
JACKE = (0, 150, 30)
AUGE = (50, 25, 10)
THEKE, THEKE_DUNKEL = (120, 120, 130), (110, 0, 8)
DUFT, DUFT_DUNKEL = (150, 85, 110), (85, 48, 62)
KIND_JACKE, KIND_HOSE = (0, 110, 255), (60, 70, 140)

# Händler von vorn hinter der Pfanne (ab Zeile 2): r Mütze, w Pelzrand/Schnurrbart, h Haut,
# a Augen, g Jacke; die unterste Zeile verschwindet hinter den Mandeln
HAENDLER = ["..rrrr..", ".rrrrrr.", ".wwwwww.", ".hahhah.", ".hwwwwh.", "gggggggg", "gggggggg", "gggggggg"]
HAENDLER_X, SCHULTER = 9, (16, 7)
HAENDLER_FARBEN = {"r": ROT, "w": WEISS, "h": HAUT, "a": AUGE, "g": JACKE}

# Kind (Blick nach links, zum Stand): m Mütze, h Haut, a Auge, j Jacke, b Beine
KIND = ["mmmm", "mmmm", "hahh", "hhhh", "jjjj", "jjjj", "jjjj"]
KIND_BEINE = [["bbbb", "bbbb"], ["bbbb", "b..b"]]
KIND_FARBEN = {"m": GELB, "h": HAUT, "a": AUGE, "j": KIND_JACKE, "b": KIND_HOSE}
KIND_Y, KIND_STEHT, KIND_SCHNUPPERT = 7, 35, 49

TUETE = ["wrwrw", "wrwrw", ".rwr.", ".rwr.", "..w..", "..w.."]
TUETE_FARBEN = {"w": WEISS, "r": ROT}
STAENDER = (28, 6)                             # Tüte im Ständer auf der Theke: linke Spalte, oberste Zeile
BERG = [[], [".aaa."], ["..a..", "aaaaa"], [".aaa.", "aaaaa"]]       # Mandeln über dem Tütenrand, je Füllstand

# Schaufel je Bild einer Schöpfrunde: linke Spalte, Zeile, Zustand (l leer, v voll, 1/2/3 kippen)
SCHAUFEL = [(20, 10, "l"), (20, 10, "l"), (21, 10, "l"), (21, 10, "v"), (21, 9, "v"), (21, 8, "v"),
            (21, 7, "v"), (22, 6, "v"), (22, 5, "v"), (23, 4, "v"), (24, 4, "v"), (25, 4, "v"),
            (25, 4, "1"), (25, 4, "2"), (25, 4, "3"), (25, 4, "3"), (24, 4, "l"), (23, 5, "l"),
            (22, 7, "l"), (21, 8, "l"), (21, 9, "l"), (20, 10, "l")]
FAELLT = 14                                    # ab diesem Bild der Schöpfrunde liegt die Ladung in der Tüte
HAND_STIEL, HAND_PFANNE, HAND_TUETE, HAND_OBEN = (9, 8), (19, 10), (27, 8), (19, 3)
HEBEN = [(28, 5), (28, 5), (29, 5), (29, 5), (30, 5), (30, 6)]       # Tüte aus dem Ständer zum Kind

WOLKE_KLEIN = [".x.", "xxx"]
WOLKE_MITTEL = [".x.x.", "xxxxx", ".xxx."]
WOLKE_GROSS = [".xx.xx.", "xxxxxxx", "xxxxxxx", ".xxxxx."]
PFANNE_BIS, THEKE_X, MITTE = 25, 28, 12.5       # Mandeln bis vor diese Spalte, Theke ab hier, Mitte des Händlers
FLAMME_HELL = (0, 130, 255)


def zwischen(p, q, t):
    return (round(p[0] + (q[0] - p[0]) * t), round(p[1] + (q[1] - p[1]) * t))


def ruehrt(f):
    return f < RUEHR_BIS or f >= RUEHR_AB


def hintergrund(bild, f):
    bild.rechteck(0, 0, B, 1, DACH_ROT)                              # Standdach mit hellem Saum, ganze Breite
    bild.rechteck(0, 1, B, 1, DACH_WEISS)
    a = f % 15                                                       # links steigt alle 15 Bilder ein Duftwölkchen auf
    y = 7 - a // 3
    bild.figur(5, y, WOLKE_KLEIN, {"x": DUFT if y > 4 else DUFT_DUNKEL})


def theke(bild):
    """Theke mit hellem Tuch bis zum rechten Rand; verdeckt die neue Tüte, solange sie von unten kommt."""
    bild.rechteck(THEKE_X, 12, B - THEKE_X, 1, THEKE)
    bild.rechteck(THEKE_X, 13, B - THEKE_X, 3, THEKE_DUNKEL)


def wolke(bild, f):
    """Eine Duftwolke löst sich rechts aus der Pfanne, steigt unters Dach und zieht nach rechts hinaus."""
    a = (f - WOLKE_AB) % RUNDE
    if a >= 124:
        return
    x = 18 + a * 3 // 8
    y = max(2, 6 - a // 4)
    if x >= 40:
        y = 4
    elif x >= 36:
        y = 3
    form = WOLKE_KLEIN if a < 4 else WOLKE_MITTEL if a < 9 else WOLKE_GROSS
    bild.figur(x, y, form, {"x": DUFT if a < 100 else DUFT_DUNKEL})


def pfanne(bild, f):
    """Die Pfanne reicht links aus dem Bild; die Mandeln wandern mit dem Spatel im Kreis (hinten nach
    rechts, vorn nach links), Muster mit drei Spalten Periode."""
    k = (f % UMLAUF) * 6 // UMLAUF if ruehrt(f) else 0
    for y, richtung, versatz in ((9, -1, 0), (10, 0, 1), (11, 1, 0)):   # so versetzt, dass nie alle Zeilen gleich stehen
        for x in range(PFANNE_BIS):
            bild.setze(x, y, SPALT if (x + richtung * k + versatz) % 3 == 2 else MANDEL)
    bild.rechteck(0, 12, PFANNE_BIS, 1, KUPFER_HELL)
    bild.rechteck(0, 13, PFANNE_BIS - 1, 1, KUPFER)
    bild.rechteck(0, 14, PFANNE_BIS - 1, 1, KUPFER_DUNKEL)
    bild.rechteck(PFANNE_BIS, 12, 2, 1, KUPFER)                      # Griff
    bild.rechteck(0, 15, PFANNE_BIS - 1, 1, FLAMME_HELL if f // 5 % 3 == 0 else BLAU)    # Gasflamme, pulsiert als Ganzes


def spatel(bild, f):
    """Holzspatel: oben in der Hand vor der Brust, das Blatt kreist in den Mandeln; in den Pausen
    liegt er quer über dem Pfannenrand."""
    if not ruehrt(f):
        bild.rechteck(0, 8, HAENDLER_X, 1, STIEL)                    # ragt links aus dem Bild: gleiche Spalten
        return
    phi = math.pi + 2 * math.pi * (f % UMLAUF) / UMLAUF
    bx, by = round(MITTE + 7.5 * math.cos(phi)), round(10 + math.sin(phi))
    tx = round(MITTE + 2 * math.cos(phi))
    n = max(abs(bx - tx), by - 7)
    punkte = [(round(tx + (bx - tx) * i / n), round(7 + (by - 7) * i / n)) for i in range(n + 1)]
    for x, y in punkte:
        bild.setze(x, y, STIEL)
    bild.setze(bx, by, BLATT)
    if by < 11:
        bild.setze(bx, by + 1, BLATT)
    bild.setze(*punkte[0], HAUT)                                     # beide Hände am Stiel
    bild.setze(*punkte[1], HAUT)


def tuete(bild, x, y, stand):
    bild.figur(x, y, TUETE, TUETE_FARBEN)
    berg = BERG[stand]
    if berg:
        bild.figur(x, y - len(berg), berg, {"a": MANDEL_HELL})


def arm(bild, hand):
    """Arm mit Ellbogen: waagerecht von der Schulter, dann senkrecht zur Hand (gleiche Nachbarspalten)."""
    x, y = hand
    for ax in range(SCHULTER[0] + 1, x + 1):
        bild.setze(ax, SCHULTER[1], JACKE)
    for ay in range(min(y, SCHULTER[1]), max(y, SCHULTER[1]) + 1):
        if x > SCHULTER[0]:
            bild.setze(x, ay, JACKE)
    bild.setze(x, y, HAUT)


def haendler_arbeit(bild, f):
    """Der rechte Arm zwischen den Rührzeiten: schöpfen, Tüte reichen, winken, neue Tüte aufstecken."""
    stand = 0                                                        # Füllstand der Tüte im Ständer
    ort = STAENDER
    if f < SCHOEPF_AB:
        hand = zwischen(HAND_STIEL, HAND_PFANNE, (f - RUEHR_BIS) / (SCHOEPF_AB - RUEHR_BIS))
    elif f < SCHOEPF_BIS:
        n, s = divmod(f - SCHOEPF_AB, SCHOEPF_JE)
        stand = n + (s >= FAELLT)
        x, y, zustand = SCHAUFEL[s]
        hand = (x - 1, y)
        if zustand in "lv":
            bild.rechteck(x, y, 3, 1, SILBER)
            if zustand == "v":
                bild.rechteck(x, y - 1, 3, 1, MANDEL_HELL)
        else:                                                        # gekippt: vorn tiefer, Mandeln rutschen hinaus
            for dx, dy in ((0, 0), (1, 0), (2, 1)):
                bild.setze(x + dx, y + dy, SILBER)
            if zustand == "1":
                bild.setze(x + 1, y - 1, MANDEL_HELL)
                bild.setze(x + 2, y, MANDEL_HELL)
            elif zustand == "2":
                bild.setze(x + 2, y, MANDEL_HELL)
                bild.setze(x + 3, y + 1, MANDEL_HELL)
    elif f < GREIFT:
        stand = 3
        hand = zwischen(HAND_PFANNE, HAND_TUETE, (f - SCHOEPF_BIS) / (GREIFT - SCHOEPF_BIS))
    elif f < KIND_HAT:
        stand = 3
        if f >= HEBT:
            ort = HEBEN[f - HEBT]
        hand = (ort[0] - 1, ort[1] + 2)
    elif f < WINKT:
        ort = None
        hand = zwischen((29, 8), HAND_OBEN, (f - KIND_HAT) / (WINKT - KIND_HAT))
    elif f < WINK_ENDE:
        ort = None
        hand = (HAND_OBEN[0] + (f - WINKT) // 3 % 2, HAND_OBEN[1])
    elif f < NEU_AB:
        ort = None
        hand = zwischen(HAND_OBEN, (27, 12), (f - WINK_ENDE) / (NEU_AB - WINK_ENDE))
    elif f < NEU_BIS:
        ort = (STAENDER[0], 12 - (f - NEU_AB + 1) * 6 // (NEU_BIS - NEU_AB))
        hand = (ort[0] - 1, ort[1] + 2)
    else:
        hand = zwischen(HAND_TUETE, HAND_STIEL, (f - NEU_BIS) / (RUEHR_AB - NEU_BIS))
    arm(bild, hand)
    if ort:
        tuete(bild, *ort, stand)


def kind(bild, f):
    """Kommt von rechts, schnuppert an der Wolke, rennt zum Stand, wartet, bekommt die Tüte, geht."""
    hupf, nach_rechts, hat_tuete = 0, False, False
    if f < 6 or f >= 240:
        return
    if f < 36:
        x = 64 - (f - 6) // 2
    elif f < 50:
        x = KIND_SCHNUPPERT
        hupf = 1 if (f - 36) % 6 in (2, 3, 4) else 0
    elif f < 64:
        x = KIND_SCHNUPPERT - (f - 50)
    elif f < WINK_ENDE:
        x = KIND_STEHT
        hat_tuete = f >= KIND_HAT
        if SCHOEPF_AB <= f < SCHOEPF_BIS:                            # reckt sich, wenn die Mandeln fallen
            hupf = 1 if (f - SCHOEPF_AB) % SCHOEPF_JE in (13, 14, 15, 16) else 0
        elif f >= WINKT:                                             # freut sich
            hupf = 1 if (f - WINKT) % 6 < 3 else 0
    else:
        x = KIND_STEHT + (f - WINK_ENDE + 1) // 2
        nach_rechts = hat_tuete = True
    y = KIND_Y - hupf
    beine = KIND_BEINE[x % 2 if x != KIND_STEHT and x != KIND_SCHNUPPERT else 0]
    bild.figur(x, y, KIND + beine, KIND_FARBEN, spiegeln=nach_rechts)
    if hat_tuete:
        tuete(bild, x + 4 if nach_rechts else x - 5, y - 1, 3)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        hintergrund(bild, f)
        wolke(bild, f)
        bild.figur(HAENDLER_X, 2, HAENDLER, HAENDLER_FARBEN)
        pfanne(bild, f)
        spatel(bild, f)
        if ruehrt(f):
            tuete(bild, *STAENDER, 0)
        else:
            haendler_arbeit(bild, f)
        theke(bild)
        kind(bild, f)
        liste.append(bild)
    return liste
