"""Schneemaus: Winternacht mit Mond und drei Sternen vor dem dunklen Waldsaum, rechts eine
verschneite Tanne. Die Schneedecke ist im Schnitt zu sehen. Von links gräbt sich eine Maus dicht
unter der Oberfläche einen Gang: ihr Rücken hebt den Schnee, das Hügelchen wandert mit. Von der
Tanne segelt ein Samenkorn herab und fällt in den Schnee – die Maus duckt sich, horcht und
schnuppert, gräbt weiter, stößt nach oben durch und schaut mit einer Schneehaube zwischen den Ohren
heraus (nach links, nach rechts, zwinkert), klettert hinaus, setzt sich auf und knabbert das Korn,
dass die Krümel fallen. Da kommt von links eine Eule vor dem Mond vorbei. Die Maus erschrickt,
flitzt zum Loch und taucht kopfüber ab; die Eule streicht mit vorgestreckten Fängen dicht über das
Loch, Schnee wirbelt auf, und sie fliegt nach rechts davon. Unten im Gang zittert die Maus, knabbert
dann in Ruhe zu Ende, guckt der Eule noch einmal nach und gräbt sich nach rechts aus dem Bild; das
Hügelchen wandert unter der Tanne durch. Hinter ihr sackt der Gang wieder zu – Anfang und Ende
zeigen dieselbe unberührte Schneedecke, die Runde geht ohne Sprung in sich über, 255 Bilder.

Maus und Eule sind grau (Braun leuchtet auf den LEDs orange), Ohren, Nase, Pfoten und Schwanz rosa.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiger Himmel und Schnee, ein waagerechter Gang
(gleiche Nachbarspalten), ein durchgehender Waldsaum mit nur zwei Fichten (jede Schräge kostet je
Spalte), eine einzige Tanne vorn, drei Sterne (ihre Perioden teilen 255), kein Schneefall; die
Flügel der Eule in Stufen aus je zwei gleichen Spalten.
"""
import math

from basis import B, GOLD, H, NACHTBLAU, Bild, dimmen

NAME = "schneemaus"
TITEL = "Maus unter der Schneedecke"

SY = 9                                         # Oberfläche des Schnees (helle Kante); darunter die Decke im Schnitt
GANG_Y, GANG_HOCH = SY + 1, 3                  # der Gang liegt dicht unter der Kante
KANTE = (215, 225, 250)
DECKE = (78, 90, 140)                          # große Fläche gedämpft
GANG = (10, 14, 44)                            # der Gang: dunkel
SACKT = [(27, 33, 68), (44, 52, 92), (61, 71, 116)]                  # der Gang sackt in drei Stufen zu
TANNE_X, TANNE_HOCH = 57, 7
SAUM_OBEN = 6                                  # Waldsaum hinten: Zeilen 6 bis 8, durchgehend
WALD = (0, 52, 26)
FICHTEN = [(3, 3), (24, 4)]                    # Mitte x, Höhe über dem Saum (abseits von Loch und Korn)
TANNE = (0, 115, 45)
STAMM = (33, 19, 8)
MOND = (240, 230, 170)
MOND_X, MOND_Y = 13, 2
STERN = (255, 240, 200)
STERNE = [(20, 0, 0, 51), (32, 1, 30, 85), (63, 1, 20, 51)]          # x, y, Phase, Periode (teilen 255)
MAUS = (150, 150, 165)                         # grau
ROSA = (255, 110, 150)                         # Ohr, Nase, Pfoten, Schwanz
AUGE = (10, 10, 20)
KORN = GOLD
EULE = (160, 160, 178)                         # grau
EULE_DUNKEL = (95, 95, 112)                    # Unterseite der Flügel, Tupfen
SCHLEIER = (205, 205, 220)                     # helles Gesicht
EULE_AUGE = (255, 200, 0)                      # auch die Fänge
KRUEMEL = (150, 90, 0)                         # Krümel vom Korn: gedämpftes Gold
SCHNABEL = (255, 110, 0)
FARBEN = {"m": MAUS, "o": ROSA, "k": ROSA, "t": ROSA, "p": ROSA, "a": AUGE, "g": KORN, "w": KANTE,
          "e": EULE, "d": EULE_DUNKEL, "h": SCHLEIER, "Y": EULE_AUGE, "s": SCHNABEL}

# Maus von der Seite (Blick nach rechts): m Fell, o Ohr, a Auge, k Nase, t Schwanz, p Pfote, g Korn
GRAEBT_A = ["....mmmm..",                    # vier Zeilen hoch: der Rücken hebt die Schneekante
            "...mmmomm.",
            "..mmmmmmak",
            "ttmmmmmmm."]
GRAEBT_B = ["....mmmm..",                    # … die Pfote scharrt, der Schwanz wippt
            "...mmmomm.",
            "t.mmmmmmak",
            ".tmmmmmmmp"]
DUCKT = ["...mmmomm.",                       # geduckt im Gang (drei Zeilen: kein Hügel)
         "..mmmmmmak",
         "ttmmmmmmm."]
SCHNUPPERT = ["...mmmommk",                  # … hebt die Nase und schnuppert
              "..mmmmmma.",
              "ttmmmmmmm."]
DUCKT_B = ["...mmmomm.",                     # … zittert: der Schwanz zuckt
           "t.mmmmmmak",
           ".tmmmmmmm."]
DUCKT_KORN_A = ["...mmmomm.",                # … knabbert im Gang
                "..mmmmmmak",
                "ttmmmmmmmg"]
DUCKT_KORN_B = ["...mmmomm.",
                "..mmmmmmag",
                "ttmmmmmmm."]
SITZT_A = ["..oo....",                       # aufgesetzt, das Korn in den Pfoten
           "..mmmm..",
           "..mmmamk",
           ".mmmmm..",
           ".mmmmpg.",
           "tmmmmm.."]
SITZT_B = ["..oo....",                       # … und am Mund
           "..mmmm..",
           "..mmmamk",
           ".mmmmpg.",
           ".mmmmm..",
           "tmmmmm.."]
SCHRECK = ["o...o",                          # von vorn: erschrickt, das Korn vor der Brust
           "mmmmm",
           "mamam",
           ".mkm.",
           ".mgm.",
           "mmmmm"]
TAUCHT = ["..t..",                           # kopfüber ins Loch: Hinterpfoten gespreizt, der Schwanz zuletzt
          "..t..",
          "pmmmp",
          ".mmm.",
          ".mmm."]
# Kopf von vorn: Augen geradeaus, nach links, nach rechts, zu
AUGEN = {"vorn": "mamam", "links": "amamm", "rechts": "mmama", "zu": "mmmmm"}

# Eule von vorn: e grau, h Gesichtsschleier, Y Auge, s Schnabel, d Tupfen
EULE_KOPF = [".eeeee.",
             "ehYhYhe",
             "ehhshhe",
             ".eeeee."]
EULE_RUMPF = ["eeeeeee",
              "edeeede",
              ".eeeee."]
GLEITEN = (0.4, 1.0, 1.0, 0.4)                 # Hub der vier Flügelstufen im Gleiten
SCHLAG = 20                                    # Bilder je Flügelschlag

# Drehbuch
LOCH_X = 34                                    # Mitte des Ausstiegs (drei Spalten breit)
KORN_X = 46                                    # hier landet das Samenkorn
X_START, X_HALT = -10, 26                      # linke Spalte der Maus: am Bildrand, unter dem Ausstieg
TEMPO = 0.75
KORN_AB, KORN_LIEGT = 12, 28                   # das Korn segelt von der Tanne herab
HORCHT, WEITER = 30, 40                        # die Maus duckt sich und horcht
DURCHBRUCH, GUCKT, RAUS, SITZT = 60, 66, 96, 104
MERKT, FLIEHT, UNTEN = 152, 157, 163           # erschrickt, flitzt zum Loch, ist im Gang
KNABBERT_UNTEN, SATT = 180, 198            # im Gang: erst zittern, dann in Ruhe zu Ende knabbern
GUCKT_2, GRAEBT_2, LOCH_ZU = 200, 212, 219
SACKT_AB, SACKT_TEMPO = 226, 2.5               # der Gang sackt von links nach rechts zu
EULE_AB, EULE_TEMPO = 140, 1.5
EULE_START = -12
BOGEN = [1, 2, 2, 1, 0]                        # Flughöhe der Schneebrocken beim Durchbruch
WIRBEL_AB = 174                                # die Eule ist über das Loch gestrichen: Schnee wirbelt auf
WIRBEL = [(-5, 0), (0, 1), (4, 3), (9, 5)]     # Spalte neben dem Loch, Verzögerung
WIRBEL_HOCH = [1, 2, 3, 3, 2, 2, 1, 0]


def runden(v):
    """Kaufmännisch runden (round() rundet halbe Werte zur geraden Zahl: Figuren würden zucken)."""
    return int(math.floor(v + 0.5))


def zeichne(bild, x0, y0, zeilen, unter=H, spiegeln=False):
    """Sprite aus Zeichen; '.' = durchsichtig. Zeilen ab `unter` bleiben weg (stecken im Schnee)."""
    breite = max(len(z) for z in zeilen)
    for dy, zeile in enumerate(zeilen):
        if y0 + dy >= unter:
            break
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(x0 + (breite - 1 - dx if spiegeln else dx), y0 + dy, FARBEN[c])


def grund(bild, f):
    for x, y, phase, periode in STERNE:                              # wenige Sterne, funkeln langsam
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.kreis(MOND_X, MOND_Y, 2.2, MOND)
    bild.rechteck(0, SAUM_OBEN, B, SY - SAUM_OBEN, WALD)             # hinten: dunkler Waldsaum
    for x, h in FICHTEN:                                             # … aus dem Fichten ragen
        for k in range(h):
            bild.rechteck(x - k, SAUM_OBEN - h + k, 2 * k + 1, 1, WALD)
    bild.rechteck(0, SY, B, 1, KANTE)
    bild.rechteck(0, SY + 1, B, H - SY - 1, DECKE)


def tanne(bild):
    """Tanne aus Stufen (je drei Zeilen), Schnee auf Spitze und Astenden."""
    for k in range(TANNE_HOCH):
        halb = k // 3 + k % 3
        y = SY - 1 - TANNE_HOCH + k
        bild.rechteck(TANNE_X - halb, y, 2 * halb + 1, 1, TANNE)
        if k % 3 == 2:
            bild.setze(TANNE_X - halb, y, KANTE)
            bild.setze(TANNE_X + halb, y, KANTE)
    bild.setze(TANNE_X, SY - 1, STAMM)
    bild.setze(TANNE_X, SY - 1 - TANNE_HOCH, KANTE)


def unter_x(f):
    """Linke Spalte der Maus im Gang."""
    if f < HORCHT:                                                   # gräbt von links heran
        return runden(X_START + f * TEMPO)
    if f < WEITER:
        return runden(X_START + HORCHT * TEMPO)
    if f < GRAEBT_2:
        return min(X_HALT, runden(X_START + (f - (WEITER - HORCHT)) * TEMPO))
    return X_HALT + (f - GRAEBT_2)                                   # gräbt sich nach rechts hinaus


def gang(bild, f):
    """Der gegrabene Gang bis vor die Nase der Maus; am Ende sackt er von links her wieder zu."""
    bis = unter_x(f) + 9
    front = (f - SACKT_AB) * SACKT_TEMPO if f >= SACKT_AB else -1
    for x in range(0, min(B, bis + 1)):
        alter = int((front - x) // 2)
        if alter < 0:
            farbe = GANG
        elif alter < len(SACKT):
            farbe = SACKT[alter]
        else:
            continue
        bild.rechteck(x, GANG_Y, 1, GANG_HOCH, farbe)
    if DURCHBRUCH + 3 <= f < GRAEBT_2 + 4:                           # Ausstieg mit aufgeworfenem Rand
        bild.rechteck(LOCH_X - 1, SY, 3, 1, GANG)
        bild.setze(LOCH_X - 2, SY - 1, KANTE)
        bild.setze(LOCH_X + 2, SY - 1, KANTE)
    elif GRAEBT_2 + 4 <= f < LOCH_ZU:                                # der Rand rutscht hinein
        bild.setze(LOCH_X, SY, GANG)


def huegel(bild, x):
    """Der Rücken der Maus hebt die Schneekante: das Hügelchen."""
    bild.rechteck(x + 3, SY - 1, 6, 1, KANTE)


def guckt(bild, hoch, augen="vorn", haube=False):
    """Kopf von vorn, `hoch` Zeilen über dem Schnee; der Rumpf steht aufrecht im Ausstieg. Beim
    Blick zur Seite neigt sich der Kopf mit; haube: zwischen den Ohren liegt noch Schnee."""
    neigung = {"links": -1, "rechts": 1}.get(augen, 0)
    zeilen = ["owwwo" if haube else "o...o", "mmmmm", AUGEN[augen], ".mkm."]
    zeichne(bild, LOCH_X - 2 + neigung, SY - hoch, zeilen, unter=SY)
    bild.rechteck(LOCH_X - 1, SY, 3, 4, MAUS)
    bild.rechteck(LOCH_X - 3, SY + 3, 2, 1, ROSA)


def maus(bild, f):
    x = unter_x(f)
    if f < HORCHT or WEITER <= f < DURCHBRUCH:                       # gräbt: das Hügelchen wandert
        huegel(bild, x)
        zeichne(bild, x, SY, GRAEBT_B if (f // 3) % 2 else GRAEBT_A)
    elif f < WEITER:                                                 # duckt sich, horcht und schnuppert
        zeichne(bild, x, GANG_Y, SCHNUPPERT if (f - HORCHT) in (3, 4, 7, 8) else DUCKT)
    elif f < GUCKT:                                                  # stößt nach oben durch
        u = f - DURCHBRUCH
        if u < 3:
            bild.rechteck(LOCH_X - 2, SY - 1, 5, 1, KANTE)
            bild.rechteck(LOCH_X - 1, SY - 2, 3, 1, KANTE)
            huegel(bild, x)
            zeichne(bild, x, SY, GRAEBT_A)
        else:
            guckt(bild, u - 2, haube=True)
        if 2 <= u:                                                   # Schneebrocken fliegen
            for k in (-1, 1):
                bild.setze(LOCH_X + k * (2 + u), SY - 2 - BOGEN[u - 2 if u - 2 < len(BOGEN) else -1], KANTE)
    elif f < RAUS:                                                   # schaut sich um
        u = f - GUCKT
        augen = "links" if 4 <= u < 12 else "rechts" if 15 <= u < 24 or u >= 26 else "zu" if u >= 24 else "vorn"
        guckt(bild, 4, augen, haube=u < 4)
        if 4 <= u < 7:                                               # schüttelt die Schneehaube ab
            bild.setze(LOCH_X + 3, SY - 8 + u, KANTE)
    elif f < SITZT:                                                  # klettert hinaus, läuft zum Korn
        u = f - RAUS
        zeichne(bild, LOCH_X - 5 + u, SY - min(4, 2 + u), GRAEBT_B if u % 2 else GRAEBT_A, unter=SY)
    elif f < MERKT:                                                  # sitzt und knabbert
        u = f - SITZT
        ruht = u < 3 or 21 <= u < 27                                 # hält inne und schnuppert
        zeilen = SITZT_A if ruht or (u // 3) % 2 else SITZT_B
        if u % 14 in (10, 11):                                       # ab und zu zuckt der Schwanz
            zeilen = zeilen[:4] + ["t" + zeilen[4][1:], "." + zeilen[5][1:]]
        zeichne(bild, KORN_X - 6, SY - 6, zeilen)
        if not ruht and u % 6 >= 4:                                  # Krümel fallen
            bild.setze(KORN_X + 1, SY - 6 + u % 6, KRUEMEL)
    elif f < FLIEHT:                                                 # erschrickt
        u = f - MERKT
        zeichne(bild, KORN_X - 5, SY - 6 - (1 if 1 <= u < 3 else 0), SCHRECK)
    elif f < UNTEN:                                                  # flitzt zum Loch und taucht ab
        u = f - FLIEHT
        if u < 2:
            zeichne(bild, LOCH_X + 4 - 2 * u, SY - 4, GRAEBT_B if u else GRAEBT_A, spiegeln=True)
        else:
            zeichne(bild, LOCH_X - 2, SY - 5 + 2 * (u - 2), TAUCHT, unter=SY)
            bild.rechteck(LOCH_X - 1, SY, 3, 4, MAUS)
    elif f < GUCKT_2:                                                # sitzt geduckt im Gang
        if KNABBERT_UNTEN <= f < SATT:
            zeichne(bild, x - 2, GANG_Y, DUCKT_KORN_A if (f // 2) % 2 else DUCKT_KORN_B)
        elif f < KNABBERT_UNTEN:                                     # zittert, solange die Eule über ihr ist
            zeichne(bild, x - 2, GANG_Y, DUCKT_B if (f // 2) % 2 else DUCKT)
        else:
            zeichne(bild, x - 2, GANG_Y, DUCKT)
    elif f < GRAEBT_2:                                               # guckt noch einmal hinaus
        u = f - GUCKT_2
        hoch = min(4, u + 1, GRAEBT_2 - f)
        guckt(bild, hoch, "rechts" if 4 <= u < 9 else "vorn")        # der Eule nach
    elif x < B:                                                      # gräbt sich nach rechts davon
        huegel(bild, x)
        zeichne(bild, x, SY, GRAEBT_B if (f // 2) % 2 else GRAEBT_A)


def korn(bild, f):
    """Das Samenkorn löst sich von einer Astspitze der Tanne, segelt schaukelnd herab und bleibt im
    Schnee liegen, bis die Maus es nimmt."""
    if KORN_AB <= f < KORN_LIEGT:
        t = (f - KORN_AB) / (KORN_LIEGT - KORN_AB)
        x = TANNE_X - 3 - (TANNE_X - 3 - KORN_X) * t + 0.8 * math.sin(3 * math.pi * t)
        bild.setze(runden(x), runden(3 + (SY - 4) * t), KORN)
    elif KORN_LIEGT <= f < SITZT:
        bild.setze(KORN_X, SY - 1, KORN)


def fluegel(bild, cx, y, hub):
    """Beide Flügel ab der Schulterzeile y, acht Spalten lang; hub[s] = Zeilen, um die Stufe s (je
    zwei gleiche Nachbarspalten) gehoben ist. Innen drei Zeilen dick, außen eine; unten dunkel."""
    stufen, vorher = [], 0
    for wert in hub:                                                 # höchstens eine Zeile je Stufe: keine Lücken
        vorher = max(vorher - 1, min(vorher + 1, runden(wert)))
        stufen.append(vorher)
    for seite in (-1, 1):
        for d in range(1, 9):
            oben = y - stufen[(d - 1) // 2]
            dick = min(3, 1 + (8 - d) // 2)
            for k in range(dick):
                if oben + k < SY:
                    bild.setze(cx + seite * (3 + d), oben + k, EULE_DUNKEL if k and k == dick - 1 else EULE)


def eule(bild, f):
    """Die Eule fliegt von links nach rechts vorbei, in der Mitte am tiefsten."""
    if f < EULE_AB:
        return
    cx = runden(EULE_START + (f - EULE_AB) * EULE_TEMPO)
    if cx > B + 12:
        return
    t = (cx - EULE_START) / (B + 12 - EULE_START)
    y = runden(-1 + 2 * math.sin(math.pi * t))
    phase = 2 * math.pi * (f - EULE_AB) / SCHLAG
    hub = [ruhe + s * math.sin(phase - 0.35 * (s - 1)) for s, ruhe in zip((1, 2, 3, 4), GLEITEN)]
    fluegel(bild, cx, y + 4, hub)
    zeichne(bild, cx - 3, y, EULE_KOPF + EULE_RUMPF, unter=SY)
    if abs(cx - LOCH_X) <= 6:                                        # über dem Loch: die Fänge greifen ins Leere
        bild.setze(cx - 2, y + 7, EULE_AUGE)
        bild.setze(cx + 2, y + 7, EULE_AUGE)


def wirbel(bild, f):
    """Der Flügelschlag der Eule wirbelt Schnee auf, der hinter ihr wieder sinkt."""
    for dx, spaet in WIRBEL:
        u = f - WIRBEL_AB - spaet
        if 0 <= u < len(WIRBEL_HOCH):
            bild.setze(LOCH_X + dx + u // 2, SY - 1 - WIRBEL_HOCH[u], KANTE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        grund(bild, f)
        gang(bild, f)
        maus(bild, f)
        korn(bild, f)
        tanne(bild)
        wirbel(bild, f)
        eule(bild, f)
        liste.append(bild)
    return liste
