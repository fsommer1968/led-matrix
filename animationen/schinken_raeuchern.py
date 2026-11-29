"""Schinken räuchern: Blick in die dunkle Räucherkammer unter dem Dach eines Schwarzwaldhauses. An
der Stange unter dem Dachbalken hängen dunkelrote Schinken mit hellem Fettrand und ein Stück Speck,
unten glimmt Tannenholz in roter Glut, und graue Rauchschwaden ziehen langsam nach oben und sammeln
sich unter dem First. Dann geht rechts die Luke auf, warmes Licht fällt herein, und der Bauer mit
dem schwarzen Hut schaut nach: Er schnuppert am Rauch, schließt genießerisch die Augen, nickt
zufrieden, greift hinein und klopft an den nächsten Schinken, der leise pendelt. Er nickt noch
einmal, taucht ab, und die Luke geht wieder zu. Anfang und Ende zeigen dieselbe ruhige Kammer,
255 Bilder (Geschichte „Schwarzwald“).

0–62     Ruhe: Glut glimmt, Rauch steigt
62–74    die Luke schwingt auf, das Licht fällt herein
74–86    der Bauer taucht auf; 92–128 schnuppert er (Augen zu), 128–146 nickt er zweimal
150–184  er greift hinein und klopft dreimal an den Schinken, der danach pendelt
188–200  er nickt noch einmal, 200–212 taucht er ab, 214–226 geht die Luke zu

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum eine schwarze Kammer mit einer durchgehenden
Dunstschicht unter dem First, Schinken, Speck und Scheite alle neun Spalten im selben Muster (die
Glut liegt unter allen, so sind die Schinkenspalten Kopien voneinander), der Speck in waagerechten
Streifen. Der Rauch steigt in den vier gleich breiten Lücken zwischen den Schinken auf, als vier
Spalten breite Wölkchen in drei Grautönen, die nur alle paar Bilder eine Zeile höher rücken; die
äußeren und die inneren Lücken gehen im selben Takt (frei verteilte Schwaden kosteten über
20 KB). Der Lichtschein neben der Luke ist ein schmaler Streifen statt eines schrägen Kegels,
der Bauer bewegt sich nur wenig. Holz sehr dunkel (auf den LEDs leuchtet Braun sonst orange), die
Glut rot, die Schinken dunkelrot statt braun, die Haut blass; der schwarze Hut steht als
Schattenriss vor der hellen Luke. Kein Text.
"""
from basis import BRAUN, HAUT, HELLBRAUN, Bild

NAME = "schinken_raeuchern"
TITEL = "Schinken im Rauch"
MODELL = "Opus 5.5 hoch"

DUNST = (34, 34, 40)                           # Rauch, der sich unter dem First sammelt
RAUCH = [(92, 92, 100), (66, 66, 74), (44, 44, 50)]                  # jung, mittel, alt
BODEN = (22, 22, 26)
SCHINKEN = (135, 0, 18)                        # dunkelrot, kein Braun
FETT = (225, 200, 185)                         # heller Fettrand
SCHWARTE = (60, 8, 8)
SCHNUR = (110, 110, 100)
GLUT = (190, 0, 0)
GLUT_DUNKEL = (100, 0, 0)
GLUT_HELL = (255, 30, 0)
LICHT = (255, 200, 60)                         # warmes Licht hinter der Luke
SCHEIN = (46, 40, 26)                          # Lichtschein in der Kammer
SCHEIN_HELL = (80, 68, 40)
HUT = (0, 0, 0)
HUTBAND = (170, 0, 20)
AUGE = (40, 20, 10)
LID = (181, 143, 121)
BART = (200, 200, 210)
JACKE = (0, 110, 40)

STANGE_Y = 2
SCHINKEN_X = [7, 16, 34, 43]                   # linke Kante je Schinken: alle neun Spalten einer
SPECK_X = 25
LX, LY, LB, LH = 52, 4, 9, 9                   # Öffnung der Luke

# Schinken: k Knochen, r rot, f Fett; Speck: s Schwarte
SCHINKEN_FIGUR = ["..k..", ".rrr.", ".rrr.", "rrrrf", "rrrrf", "rrrrf", "frrrf", ".fff."]
SPECK_FIGUR = ["sssss", "fffff", "rrrrr", "fffff", "rrrrr", "rrrrr", "fffff"]
FARBEN = {"k": FETT, "r": SCHINKEN, "f": FETT, "s": SCHWARTE}

# Bauer (Blick nach links): k Hut, b Band, h Haut (vorn die Nase), a Auge, w Bart, j Jacke
BAUER = ["...kkk..", "...bbb..", ".kkkkkkk", "...ahh..", "..hhhh..", "...wwh..", "...jjj..",
         "..jjjjj.", ".jjjjjjj"]

# Rauch: Lücken zwischen den Schinken (linke Kante, Phase)
LUECKEN = [(12, 0), (21, 21), (30, 21), (39, 0)]       # außen und innen je im selben Takt
LEBEN = 85                                     # teilt 255

# Ablauf
AUF, OFFEN = 62, 74                            # Luke geht auf
HOCH, OBEN = 74, 86                            # Bauer taucht auf
SCHNUPPERN, GENUG = 92, 128
NICKEN = [128, 137, 188]                       # je 9 Bilder
GREIFEN, KLOPFEN, ZURUECK, WEG = 150, 158, 179, 186   # klopft bei 158, 165, 172
AB, UNTEN = 200, 212
ZU, DICHT = 214, 226


def glut(bild, f):
    """Glimmendes Tannenholz: Scheite über roter Glut, die langsam auf- und abglimmt."""
    bild.rechteck(5, 14, 43, 1, GLUT)
    bild.rechteck(5, 15, 43, 1, GLUT_DUNKEL)
    for x, phase in LUECKEN:                   # unter jeder Lücke glimmt es auf und ab
        if (f + phase) % 85 < 30:
            bild.rechteck(x + 1, 14, 2, 1, GLUT_HELL)
    for x in range(6, 47, 9):                  # unter jedem Schinken ein Scheit
        bild.rechteck(x, 13, 7, 1, HELLBRAUN)


def schwaden(bild, f):
    """Rauch steigt in den Lücken zwischen den Schinken auf (gleiche Spalten, billig) und sammelt
    sich oben im Dunst; je zwei Lücken im selben Takt."""
    for x, phase in LUECKEN:
        for k in range(2):
            t = (f + phase + k * LEBEN // 2) % LEBEN
            a = t / LEBEN
            y = round(12 - a * 14)
            farbe = RAUCH[min(2, int(a * 3))]
            bild.rechteck(x + 1, y, 2, 1, farbe)          # oben gerundet
            bild.rechteck(x, y + 1, 4, 2, farbe)


def luke_offen(f):
    """0 = zu, 1 = ganz offen."""
    if f < AUF or f >= DICHT:
        return 0
    if f < OFFEN:
        return (f - AUF) / (OFFEN - AUF)
    if f < ZU:
        return 1
    return 1 - (f - ZU) / (DICHT - ZU)


def schein(bild, o):
    """Lichtschein, der aus der offenen Luke in den Rauch fällt (zwei Stufen)."""
    if o <= 0.3:
        return
    bild.rechteck(48, LY - 1, 3, LH + 3, SCHEIN)
    bild.rechteck(49, LY, 2, LH + 2, SCHEIN_HELL)


def bauer(bild, f):
    """Kopf und Schultern des Bauern in der Luke; liefert die Pendelauslenkung des Schinkens."""
    if not HOCH <= f < UNTEN:
        return 0
    if f < OBEN:
        y0 = LY + round(LH * (1 - (f - HOCH) / (OBEN - HOCH)))
    elif f >= AB:
        y0 = LY + round(LH * (f - AB) / (UNTEN - AB))
    else:
        y0 = LY
    for n in NICKEN:
        if n <= f < n + 9 and (f - n) % 9 in (2, 3, 4, 5):
            y0 += 1
    vor = 1 if SCHNUPPERN <= f < GENUG and (f - SCHNUPPERN) % 12 in (0, 1, 4, 5) else 0
    augen_zu = SCHNUPPERN + 6 <= f < GENUG + 18
    farben = {"k": HUT, "b": HUTBAND, "h": HAUT, "a": LID if augen_zu else AUGE, "w": BART, "j": JACKE}
    for dy, zeile in enumerate(BAUER):
        for dx, c in enumerate(zeile):
            x, y = LX + dx - (vor if dy < 6 else 0), y0 + dy
            if c != "." and LX <= x < LX + LB and LY <= y < LY + LH:
                bild.setze(x, y, farben[c])
    if SCHNUPPERN <= f < GENUG:                # Rauch zieht ihm in die Nase
        t = (f - SCHNUPPERN) % 12
        bild.setze(48 + t // 2, LY + 4, RAUCH[0])
    pendel = 0
    if GREIFEN <= f < WEG and y0 == LY:
        if f < KLOPFEN:
            spitze = 52 - (f - GREIFEN) * 3 // (KLOPFEN - GREIFEN)
        elif f < ZURUECK:
            schlag = (f - KLOPFEN) % 7
            spitze = 48 if schlag in (0, 1) else 49
            pendel = -1 if schlag in (1, 2, 3) else 0
        else:
            spitze = 49 + (f - ZURUECK) * 3 // (WEG - ZURUECK)
        bild.rechteck(spitze + 1, LY + 5, LX - spitze, 1, JACKE)
        bild.setze(spitze, LY + 5, HAUT)
    return pendel


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        bild.rechteck(0, 0, 64, 2, DUNST)
        bild.rechteck(0, 15, 64, 1, BODEN)
        o = luke_offen(f)
        schein(bild, o)
        schwaden(bild, f)
        bild.rechteck(2, STANGE_Y, 48, 1, HELLBRAUN)
        glut(bild, f)
        bild.rechteck(LX - 1, LY - 1, LB + 2, LH + 2, HELLBRAUN)
        tuer = round(LB * (1 - o)) if o < 1 else 1
        bild.rechteck(LX, LY, LB, LH, LICHT)
        bild.rechteck(LX + LB - tuer, LY, tuer, LH, BRAUN)
        pendel = bauer(bild, f)
        for x in SCHINKEN_X + [SPECK_X]:
            bild.setze(x + 2, STANGE_Y + 1, SCHNUR)
            figur = SPECK_FIGUR if x == SPECK_X else SCHINKEN_FIGUR
            for dy, zeile in enumerate(figur):  # der letzte Schinken pendelt nach dem Klopfen
                dx = pendel if x == SCHINKEN_X[-1] and dy >= 3 else 0
                bild.figur(x + dx, STANGE_Y + 2 + dy, [zeile], FARBEN)
        liste.append(bild)
    return liste
