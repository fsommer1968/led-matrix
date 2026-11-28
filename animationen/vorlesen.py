"""Vorlesen: In der Weihnachtsstube sitzt die Oma im grünen Ohrensessel und liest zwei Kindern, die
im Schlafanzug vor ihr auf dem Teppich sitzen, aus einem großen Buch vor. Sie blättert um, aus der
Seite steigen Funken auf, und über dem Buch erscheint, wovon die Geschichte erzählt: erst ein
goldener Stern, nach dem nächsten Umblättern ein roter Schlitten, der zu den Kindern hinübergleitet,
zuletzt der Mond mit einem Sternchen. Die Kinder recken sich und staunen mit offenem Mund – dann
werden sie müde: Der Kleine gähnt und reckt den Arm, später auch die Große, beiden fallen die Augen
zu, der Kopf sinkt auf die Brust. Die Oma schaut über das Buch zu ihnen hinüber und liest weiter;
beim nächsten Umblättern sind beide wieder wach. Rechts steht der Christbaum mit Kerzen. 255 Bilder,
die Runde schließt ohne Sprung: Sie beginnt und endet mit den dösenden Kindern.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert; jede Spalte, die sich von ihrer Nachbarin unterscheidet,
kostet 5 bis 15 Bytes. Darum einfarbige Wand, der Sessel aus Rechtecken bis an den Bildrand, kurze
Füße so breit wie die Lehne, die Oma mit zwei gleichen Haarspalten und Hausschuhen ohne Spitze, das
Buch ein Rechteck ohne Schrift (nur der Falz), die Kinder drei Spalten breit mit einem Knie davor,
ein schlanker Baum in der Farbe des Sessels, an dem reihum nur ein Kerzenpaar brennt, und es bewegt
sich immer nur wenig zugleich.
"""
from basis import GELB, GOLD, HAUT, HELLBRAUN, LILA, ROT, Bild, dimmen

NAME = "vorlesen"
TITEL = "Oma liest vor"

WAND = (10, 6, 26)                             # dunkle Stube (wie brettspiel)
TEPPICH = (95, 0, 30)
# Polster: Das Pixel oben links gehört zum Sessel; gleicht ein Bild seinem Vorgänger, zählt basis.py
# dort Blau um 1 hoch – bei (0, 105, 37) bleibt der 16-Bit-Farbwert der Matrix dabei gleich.
POLSTER = (0, 105, 37)                         # Ohrensessel: grün
OHR = (0, 58, 22)                              # das Ohr, dunkler, rahmt den Kopf
HOLZ = HELLBRAUN                               # Sesselfüße und Stamm: sehr dunkel (Holz leuchtet sonst orange)
HAAR_OMA = (205, 205, 225)
BRILLE = (120, 175, 255)
MUND = (150, 0, 20)
KLEID = LILA
SCHUH = (255, 0, 160)
SEITE = (225, 225, 235)
FALZ = (110, 110, 135)
DECKEL = GOLD
AUGE = (50, 25, 10)                            # dunkel, hebt sich aber von der Wand ab
ZU = (150, 110, 90)                            # geschlossenes Auge
HAAR_A, ANZUG_A = (255, 200, 40), ROT          # die Große: blond, roter Schlafanzug
HAAR_B, ANZUG_B = (82, 46, 10), (0, 70, 255)   # der Kleine: dunkles Haar, blauer Schlafanzug
SOCKE = (225, 225, 235)
FUNKE = (255, 230, 120)
STERN_HELL = (255, 240, 140)
MOND = (240, 230, 170)
TANNE = POLSTER                                # gleiche Farbe wie der Sessel (spart Bytes)
KERZE = (255, 190, 0)
KERZEN = [(1, 7), (2, 12), (0, 5)]             # Abstand zur Mitte (links und rechts), Zeile: zwei Paare an den
                                               # Astspitzen und eine Kerze in der Mitte

BUCH_X, BUCH_Y = 15, 6                         # Buch: 11 breit, Seiten in den Zeilen 6 bis 8, Deckel 9
FALZ_X = BUCH_X + 5
BILD_X = 22                                    # Mitte der Bilder über dem Buch (Zeilen 0 bis 4)
KIND_B_X, KIND_A_X = 30, 38                    # linke Spalte der Kinder
BAUM_X = 55

# ── Ablauf: drei Abschnitte von 85 Bildern (umblättern, Funken, Bild) ──
BLATT = (2, 87, 172)                           # hier blättert die Oma um
BLATT_DAUER = 10
FUNKEN = 6                                     # so lange steigen vorher Funken aus der Seite
STERN_AB, STERN_BIS = 14, 76                   # Funken ab …, das Bild ist bis … zu sehen
SCHLITTEN_AB, SCHLITTEN_BIS = 99, 163
MOND_AB, MOND_BIS = 184, 246
STAUNEN = 16
# Kinder: wach ab, staunt ab (zweimal), gähnt ab (danach döst es bis in die nächste Runde), blinzelt bei
KIND_B = (9, (23, 108), 140, (56, 92))
KIND_A = (6, (26, 110), 196, (66, 134, 176))
BLINZELN = 2
GAEHNEN = 22
OMA_SCHAUT = (224, 244)                        # die Oma schaut zu den dösenden Kindern hinüber

BUCH = ["wwwww.wwwww", "wwwwwswwwww", "wwwwwswwwww", "ccccccccccc"]
STERN = ["..y..", "..y..", "yyyyy", ".yyy.", ".y.y."]
SCHLITTEN = ["rr......", "rr....g.", "rrrrrrg.", ".g..g.g.", "gggggg.."]
MONDSICHEL = ["..mm.", ".mm..", "mmm..", "mmm..", ".mmmm"]

# Kinder (Blick nach links): h Haar, s Haut, a Auge, p Schlafanzug, w Socke; z und y sind bei der
# Großen langes Haar im Nacken, beim Kleinen Haut bzw. Schlafanzug (dann sind zwei Spalten gleich)
KIND = [".hhh", ".hhh", ".asz", ".ssz", ".ppy", "pppp", "pppp", "wppp"]
# staunen: reckt sich eine Zeile höher, Mund offen
KIND_STAUNT = [".hhh", ".hhh", ".asz", ".osz", ".ppy", ".ppp", "pppp", "pppp", "wppp"]
# gähnen: Augen zu, Mund auf; dann reckt es den Arm schräg nach hinten oben
KIND_GAEHNT = [".hhh", ".hhh", ".csz", ".osz", ".ppy", "pppp", "pppp", "wppp"]
KIND_STRECKT = ["......s", ".hhh.p.", ".hhh.p.", ".cszp..", ".oozp..", ".ppy...", "pppp...", "pppp...", "wppp..."]
# müde: Augen zu, der Kopf sinkt auf die Brust
KIND_MUEDE = [".hhh", ".hhh", ".csz", ".ssz", "pppp", "pppp", "wppp"]

# Oma (Blick nach rechts): h Haar, s Haut, b Brille, m Mund, k Kleid; beim Hinüberschauen hebt sie den Kopf
OMA = ["hhhh.", "hhhss", "hhsbs", "hhssm", "kkkk.", "kkkk.", "kkkk."]
OMA_HOCH = ["hhhh.", "hhhss", "hhssb", "hhsss", "hhss.", "kkkk.", "kkkk.", "kkkk."]


def sessel(bild):
    bild.rechteck(0, 0, 4, 13, POLSTER)                              # hohe Lehne
    bild.rechteck(4, 0, 6, 8, OHR)                                   # Ohr: rahmt den Kopf, läuft in die Armlehne
    bild.rechteck(4, 9, 9, 4, POLSTER)                               # Armlehne und Sitz von der Seite
    bild.rechteck(0, 13, 4, 2, HOLZ)                                 # kurze, dicke Holzfüße
    bild.rechteck(10, 13, 3, 2, HOLZ)


def oma(bild, f):
    blaettert = any(0 <= f - start < BLATT_DAUER for start in BLATT)
    schaut = OMA_SCHAUT[0] <= f < OMA_SCHAUT[1]
    liest = f % 15 in (0, 1, 2, 3, 8, 9, 10) and not blaettert and not schaut
    farben = {"h": HAAR_OMA, "s": HAUT, "b": BRILLE, "m": MUND if liest else HAUT, "k": KLEID}
    if schaut:
        bild.figur(4, 1, OMA_HOCH, farben)
    else:
        bild.figur(4, 2, OMA, farben)
    bild.rechteck(8, 8, 5, 1, KLEID)                                 # Arm liegt auf der Lehne
    bild.rechteck(13, 8, 2, 1, HAUT)                                 # Hand am Buch
    bild.rechteck(13, 9, 2, 5, KLEID)                                # Knie und Rock vor dem Sitz
    bild.rechteck(13, 14, 2, 1, SCHUH)                               # Hausschuhe (eine Spitze davor kostete 1,7 KB)


# Umblättern: die Seite schwenkt in fünf Stellungen um den Falz (Versatz der Pixel zum Falz)
SEITE_WEG = [[(1, -1), (2, -1), (3, -2), (4, -2)], [(1, -1), (1, -2), (2, -3), (2, -4)],
             [(0, -1), (0, -2), (0, -3), (0, -4)],
             [(-1, -1), (-1, -2), (-2, -3), (-2, -4)], [(-1, -1), (-2, -1), (-3, -2), (-4, -2)]]


def buch(bild, f):
    bild.figur(BUCH_X, BUCH_Y, BUCH, {"w": SEITE, "s": FALZ, "c": DECKEL})
    for start in BLATT:
        u = f - start
        if 0 <= u < BLATT_DAUER:
            for dx, dy in SEITE_WEG[u // 2]:
                bild.setze(FALZ_X + dx, BUCH_Y + 1 + dy, SEITE)


def blende(f, ab, bis):
    """Helligkeit eines Bildes über dem Buch: 0, dann drei deutliche Stufen hinauf, am Ende hinunter."""
    if not ab + FUNKEN <= f < bis:
        return 0
    return (0.3, 0.6, 1.0)[min((f - ab - FUNKEN) // 2, (bis - 1 - f) // 2, 2)]


def funken(bild, f, ab):
    """Drei Funken steigen nacheinander aus der rechten Seite auf."""
    u = f - ab
    if 0 <= u < FUNKEN + 2:
        for k, dx in enumerate((1, -1, 0)):
            y = BUCH_Y - 1 - u + 2 * k
            if 1 <= y < BUCH_Y:
                bild.setze(BILD_X + dx, y, FUNKE)


def kind(bild, x, f, haar, anzug, plan, klein):
    wach, staunt, gaehnt, blinzelt = plan
    farben = {"h": haar, "s": HAUT, "a": AUGE, "c": ZU, "o": MUND, "p": anzug, "w": SOCKE,
              "z": HAUT if klein else haar, "y": anzug if klein else haar}
    if f < wach or f >= gaehnt + GAEHNEN:
        zeilen = KIND_MUEDE
    elif f >= gaehnt:
        zeilen = KIND_STRECKT if 3 <= f - gaehnt < GAEHNEN - 4 else KIND_GAEHNT
    elif any(0 <= f - start < STAUNEN for start in staunt):
        zeilen = KIND_STAUNT
    else:
        zeilen = KIND
        if any(0 <= f - start < BLINZELN for start in blinzelt):
            farben["a"] = ZU
    if klein:
        zeilen = zeilen[:-2] + zeilen[-1:]                           # eine Zeile kürzer
    bild.figur(x, 15 - len(zeilen), zeilen, farben)


def baum(bild, f):
    bild.rechteck(BAUM_X, 2, 1, 11, TANNE)                           # schlank: Spitze und zwei Stufen
    bild.rechteck(BAUM_X - 1, 4, 3, 9, TANNE)
    bild.rechteck(BAUM_X - 2, 8, 5, 5, TANNE)
    bild.rechteck(BAUM_X, 13, 1, 2, HOLZ)
    bild.setze(BAUM_X, 1, GELB)
    dx, y = KERZEN[(f // 17) % 3]                                    # reihum eines, 15 Wechsel je Runde
    bild.setze(BAUM_X - dx, y, KERZE)
    bild.setze(BAUM_X + dx, y, KERZE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 15, 64, 1, TEPPICH)
        baum(bild, f)
        sessel(bild)
        oma(bild, f)
        buch(bild, f)
        # Bilder über dem Buch
        for ab in (STERN_AB, SCHLITTEN_AB, MOND_AB):
            funken(bild, f, ab)
        h = blende(f, STERN_AB, STERN_BIS)
        if h:
            farbe = STERN_HELL if h == 1 and (f // 8) % 2 else GELB  # funkelt langsam
            bild.figur(BILD_X - 2, 0, STERN, {"y": dimmen(farbe, h)})
        h = blende(f, SCHLITTEN_AB, SCHLITTEN_BIS)
        if h:                                                        # gleitet vom Buch zu den Kindern
            a = (f - SCHLITTEN_AB - FUNKEN) / (SCHLITTEN_BIS - SCHLITTEN_AB - FUNKEN)
            x = round(15 + 12 * a)
            bild.figur(x, 0, SCHLITTEN, {"r": dimmen(ROT, h), "g": dimmen(GOLD, h)})
            if h == 1:                                               # zwei Funken stieben hinterher
                bild.setze(x - 2, 3 - f // 3 % 2, FUNKE)
                bild.setze(x - 4, 2 + f // 3 % 2, dimmen(FUNKE, 0.5))
        h = blende(f, MOND_AB, MOND_BIS)
        if h:
            bild.figur(BILD_X - 2, 0, MONDSICHEL, {"m": dimmen(MOND, h)})
            if h == 1 and (f // 8) % 2:                              # ein Sternchen blinkt daneben
                bild.setze(BILD_X + 5, 1, STERN_HELL)
        kind(bild, KIND_B_X, f, HAAR_B, ANZUG_B, KIND_B, True)
        kind(bild, KIND_A_X, f, HAAR_A, ANZUG_A, KIND_A, False)
        liste.append(bild)
    return liste
