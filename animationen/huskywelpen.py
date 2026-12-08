"""Huskywelpen: Unter dem Nordlicht sitzt eine große Husky-Mutter im Schnee (dunkle Kappe, graues
Fell, weiße Maske und Brust, hellblaues Auge) und schaut zwei Welpen zu, die rechts miteinander
tollen: Sie fordern sich mit tiefer Vorderhand zum Spiel auf, springen sich an, kugeln als
Knäuel durch den Schnee, einer bleibt strampelnd auf dem Rücken liegen, dann jagen sie hinaus
und wieder herein. Der dritte Welpe schleicht derweil von links an ihren buschigen Schwanz,
packt die weiße Spitze und zerrt daran, bis der Schwanz straff gespannt ist und die Mutter sich
ruckweise umdreht. Beim letzten Ruck rutscht ihm der Schwanz aus dem Maul, er purzelt rückwärts,
strampelt auf dem Rücken, setzt sich brav hin – und duckt sich schon wieder zum Anschleichen.
Einer der Tollenden springt zum Schluss an der Schnauze der Mutter hoch. Die Runde geht ohne
Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (08.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum fast schwarzer Himmel und ein Schneeband in zwei
Tönen (alle Spalten gleich), das Nordlicht ein Band über die ganze Breite, das nur in der Zeit
schwingt und aufleuchtet, keine Sterne, kein Schneefall. Die Mutter sitzt aufrecht (elf Pixel
hoch) vor dem dunklen Himmel, nicht vor hellem Schnee; ihr Rücken ist einfarbig (gleiche Läufe je
Spalte). Die Welpen sind sechs Pixel hoch und unterscheiden sich im Fellton. Kein Braun (leuchtet
auf den LEDs orange).
"""
import math

from basis import HELLBLAU, Bild

NAME = "huskywelpen"
TITEL = "Huskywelpen toben im Schnee"
MODELL = "Fable xhigh"

# ── Farben (deutliche Stufen, große Flächen dunkel oder gedämpft) ──
NACHT = (0, 0, 20)
KANTE = (150, 165, 215)                        # Oberkante des Schnees
SCHNEE = (60, 72, 118)                         # darunter gedämpft
STAUB = (190, 200, 235)
WEISS = (235, 240, 255)
DUNKEL = (74, 80, 110)                         # Kappe und Ohren der Mutter
FELL = (124, 131, 160)                         # Rücken und Flanke der Mutter
NASE = (60, 40, 46)
LICHT = [(0, 36, 26), (0, 80, 48), (0, 150, 72)]            # Nordlicht in drei deutlichen Stufen, grün
LICHT_T = [(0, 34, 34), (0, 76, 70), (0, 140, 120)]         # … und einmal je Runde türkis

MUTTER = {"D": DUNKEL, "g": FELL, "w": WEISS, "e": HELLBLAU, "n": NASE}
WELPE_A = {"g": (172, 178, 206), "D": (100, 106, 134), "w": WEISS, "e": HELLBLAU}    # Schwanzzieher, silberhell
WELPE_B = {"g": (72, 84, 124), "D": (72, 84, 124), "w": WEISS, "e": HELLBLAU}        # dunkel
WELPE_C = {"g": (134, 141, 172), "D": (84, 90, 118), "w": WEISS, "e": HELLBLAU}    # grau
KNAEUEL_F = {"b": WELPE_B["g"], "c": WELPE_C["g"], "w": WEISS, "e": HELLBLAU}

MX = 21                                        # linke Spalte der Mutter
BODEN = 13                                     # erste Schneezeile; Figuren stehen auf Zeile 12

# ── Mutter (Blick nach rechts), 12 breit: Kopf fünf Zeilen, Rumpf sechs ──
KOPF = [".....D..D...",
        ".....DD.DD..",
        ".....DDDDD..",
        ".....DDweww.",
        ".....Dwwwwwn"]
KOPF_VORN = ["....D...D...",                   # schaut zum Betrachter (beim Umdrehen)
             "....DD.DD...",
             "....DDwDD...",
             "....DeweD...",
             ".....wnw...."]
RUMPF = ["....gggww...",                       # einfarbiger Rücken: gleiche Läufe je Spalte (sparsam)
         "...ggggww...",
         "..gggggwww..",
         ".ggggggwww..",
         ".ggggwwgww..",
         ".ggwwwwgwww."]
# Schwanz in Ruhe (7 breit, endet an der Mutter), liegt und wedelt träge mit der Spitze
SCHWANZ_LIEGT = [".......", ".ggggg.", "wwggggg"]
SCHWANZ_WEDEL = ["w......", "wggggg.", "..ggggg"]
SCHWANZ_HOCH = [["wg.....", ".gg....", "..gg...", "...ggg.", ".....gg"],        # peitscht nach dem Loslassen
                [".......", "w......", "wggg...", "..gggg.", "....ggg"]]

# ── Welpen (Blick nach rechts), 8 breit ──
STEH = [[".....D.D", "w....ggg", "g....wew", ".ggggwww", ".ggggw..", ".w...w.."],
        [".....D.D", ".....ggg", "wg...wew", ".ggggwww", ".ggggw..", ".w...w.."]]
LAUF = [[".....D.D", ".....ggg", "wg...wew", "..gggwww", ".ggggw..", "w.....w."],
        [".....D.D", "w....ggg", ".g...wew", ".ggggwww", ".ggggw..", "..w.w..."]]
SITZ = [[".....D.D", ".....ggg", ".....wew", "...ggwww", "..gggww.", "wggggww."],
        [".....D.D", ".....ggg", ".....wew", "...ggwww", "w.gggww.", ".ggggww."]]
BOGEN = [["w.......", "gg......", ".gg..D.D", ".ggg.ggg", ".wgggwew", ".w..wwww"],  # Spielaufforderung
         [".w......", ".g......", ".gg..D.D", ".ggg.ggg", ".wgggwew", ".w..wwww"]]
SCHLEICH = [[".....D.D", "wg...ggg", "..gggwew", ".w..wwww"],
            [".....D.D", "wg...ggg", "..gggwew", "..w.wwww"]]
ZIEH = [".....D.D", ".....ggg", "....gwew", "..gggwww", "ggggww..", "ww...w.."]      # stemmt sich zurück
RUECKEN = [["..w..w..", "..w..w..", ".wwwwwgg", "wgggggew", ".ggggggw"],     # Bauch oben, Beine strampeln
           [".w..w...", "..w..w..", ".wwwwwgg", "wgggggew", ".ggggggw"]]
KUGEL = [".gggg.", "gggwwD", "ggwweg", "ggwwwg", "ggggwg", ".gggg."]                # purzelt
KNAEUEL = ["..bbb.w", ".bbbwc.", "bbewwcc", "bbwwccc", "bwwwecc", ".bwccc.", "w.ccc.."]   # Pfoten ragen heraus


def drehen(zeilen, n):
    """Dreht ein Sprite n Vierteldrehungen im Uhrzeigersinn."""
    for _ in range(n % 4):
        zeilen = ["".join(zeilen[len(zeilen) - 1 - r][c] for r in range(len(zeilen)))
                  for c in range(len(zeilen[0]))]
    return zeilen


def setzen(bild, x, zeilen, farben, links=False, hoch=0):
    """Sprite mit der Unterkante auf den Schnee stellen (hoch = Pixel über dem Boden)."""
    bild.figur(x, BODEN - len(zeilen) - hoch, zeilen, farben, spiegeln=links)


def staub(bild, x, f, anzahl=2):
    for k in range(anzahl):
        bild.setze(x + 2 * k, BODEN - 1 - (f + k) % 2, STAUB)


def welpe_a(t):
    """Schwanzzieher links: (Zeilen, x, hoch) – schleicht, packt, zerrt, purzelt, sitzt, duckt sich."""
    if t < 30:                                                       # anschleichen
        return SCHLEICH[(t // 4) % 2], t * 6 // 30, 0
    if t < 38:                                                       # Hinterteil wackelt vor dem Sprung
        return SCHLEICH[(t // 2) % 2], 6, 0
    if t < 42:                                                       # Satz auf die Schwanzspitze
        return LAUF[0], 6 + (t - 38) // 2, (2, 2, 1, 0)[t - 38]
    if t < 98:                                                       # zerren: zurückstemmen, nachfassen
        stark = (t - 42) % 12 < 7
        return (ZIEH if stark else STEH[0]), (5 if stark else 6), 0
    if t < 104:                                                      # der große Ruck
        return ZIEH, 5 - (t - 98) // 2, 0
    if t < 116:                                                      # Schwanz rutscht weg: rückwärts purzeln
        k = t - 104
        return drehen(KUGEL, -(k // 3)), 3 - k // 4, (2, 3, 3, 2, 2, 1, 0, 1, 1, 0, 0, 0)[k]
    if t < 150:                                                      # strampelt auf dem Rücken
        return RUECKEN[(t // 4) % 2], 0, 0
    if t < 236:                                                      # sitzt brav, Schwanz wedelt
        return SITZ[(t // 6) % 2 if t > 170 else 0], 0, 0
    return SCHLEICH[(t // 3) % 2 if t < 252 else 0], 0, 0            # duckt sich wieder


def rompers(t):
    """Die zwei Tollenden rechts: Liste (Zeilen, x, hoch, links, Farben) und Knäuel-x oder None."""
    b = c = None
    knaeuel = None
    wedel = (t // 3) % 2
    if t < 14:                                                       # B fordert auf
        b, c = (BOGEN[wedel], 37, 0, False), (STEH[wedel], 54, 0, True)
    elif t < 28:                                                     # C antwortet
        b, c = (STEH[wedel], 37, 0, False), (BOGEN[wedel], 54, 0, True)
    elif t < 40:                                                     # beide springen sich an
        a = (t - 28) / 12
        hoch = round(3 * math.sin(math.pi * a))
        b, c = (LAUF[0], 37 + round(6 * a), hoch, False), (LAUF[0], 54 - round(6 * a), hoch, True)
    elif t < 76:                                                     # Knäuel rollt hin und her
        a = (t - 40) / 18
        knaeuel = 46 + round(8 * (a if a < 1 else 2 - a))
    elif t < 110:                                                    # C strampelt, B steht darüber
        b = (BOGEN[wedel] if 90 <= t < 104 else STEH[wedel], 40, 0, False)
        c = (RUECKEN[(t // 4) % 2], 50, 0, False)
    else:
        if t < 118:                                                  # C rappelt sich auf, B wartet
            b = (STEH[wedel], 40, 0, False)
        elif t < 142:                                                # B jagt hinterher, hinaus
            b = (LAUF[wedel], 40 + round((t - 118) * 26 / 24), wedel, False)
        elif 160 <= t < 186:                                         # B kommt zurück, zur Mutter
            b = (LAUF[wedel], 64 - round((t - 160) * 30 / 26), wedel, True)
        elif 186 <= t < 228:                                         # springt an ihrer Schnauze hoch
            hoch = (0, 0, 1, 2, 3, 3, 2, 1, 0, 0, 0, 0)[(t - 186) % 12] if t >= 190 else 0
            b = (STEH[wedel] if hoch == 0 else LAUF[1], 34, hoch, True)
        elif 228 <= t < 240:                                         # dreht um, zurück auf den Platz
            b = (LAUF[wedel], 34 + (t - 228) // 4, wedel, False)
        elif t >= 240:
            b = (STEH[wedel], 37, 0, False)
        if t < 116:
            c = (STEH[0], 50, (0, 1, 2, 2, 1, 0)[t - 110], False)
        elif t < 136:                                                # C flieht nach rechts hinaus
            c = (LAUF[wedel], 50 + round((t - 116) * 16 / 20), wedel, False)
        elif 170 <= t < 182:                                         # kommt zurück
            c = (LAUF[wedel], 64 - round((t - 170) * 10 / 12), wedel, True)
        elif 182 <= t < 240:                                         # sitzt und wedelt
            c = (SITZ[(t // 5) % 2], 54, 0, True)
        elif t >= 240:
            c = (STEH[wedel], 54, 0, True)
    return b, c, knaeuel


def nordlicht(bild, f):
    """Nordlicht als Band am oberen Rand, über die ganze Breite gleich: So kostet es fast nichts
    (jede Kante im Himmel kostete rund 4000 Bytes). Es lebt in der Zeit – das Band (heller Kern,
    dunklere Ränder) schwingt einmal je Runde um eine Zeile auf und ab und leuchtet dreimal auf,
    im mittleren Drittel türkis statt grün."""
    mitte = 1 + round(math.sin(2 * math.pi * f / 255))               # Zeile des Kerns: 0, 1 oder 2
    hell = 2 if math.cos(2 * math.pi * f / 85) < 0.2 else 1
    farben = LICHT_T if 85 <= f < 170 else LICHT
    for y, stufe in ((mitte - 1, hell - 1), (mitte, hell), (mitte + 1, hell - 1)):
        if y >= 0:
            bild.rechteck(0, y, 64, 1, farben[stufe])


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHT)
        nordlicht(bild, f)
        bild.rechteck(0, BODEN, 64, 1, KANTE)
        bild.rechteck(0, BODEN + 1, 64, 2, SCHNEE)

        zeilen_a, xa, hoch_a = welpe_a(f)
        zerrt = 42 <= f < 104
        ruck = -1 if zerrt and ((f - 42) % 12 < 3 or f >= 98) else 0   # die Mutter wird mitgezogen
        mx = MX + ruck

        # Schwanz der Mutter
        if zerrt:                                                    # straff bis ins Maul des Welpen
            x0 = xa + 8                                              # die Spitze steckt im Maul
            for x in range(x0, mx + 2):                              # waagerecht über dem Schnee, zur Mutter hin dicker
                bild.setze(x, 10, FELL)
                if x >= mx - 3:
                    bild.setze(x, 11, FELL)
        elif f < 42 or f >= 200:
            setzen(bild, MX - 6, SCHWANZ_WEDEL if (f // 8) % 2 else SCHWANZ_LIEGT, MUTTER)
        elif f < 150:
            setzen(bild, MX - 6, SCHWANZ_HOCH[(f // 4) % 2], MUTTER)
        else:
            setzen(bild, MX - 6, SCHWANZ_WEDEL if f < 170 else SCHWANZ_LIEGT, MUTTER)

        # Mutter: Rumpf, dann der Kopf (rechts, vorn oder zurück zum Schwanzzieher)
        setzen(bild, mx, RUMPF, MUTTER)
        if 55 <= f < 158:
            bild.figur(mx + 2, 2, KOPF, MUTTER, spiegeln=True)
        elif 52 <= f < 161:
            bild.figur(mx, 2, KOPF_VORN, MUTTER)
        else:
            stups = 1 if 190 <= f < 228 and (f - 186) % 12 in (4, 5, 6) else 0
            bild.figur(mx + stups, 2 + stups, KOPF, MUTTER)

        # die Tollenden
        b, c, knaeuel = rompers(f)
        if knaeuel is not None:
            schritt = (f - 40) // 3
            rechts = f < 58
            setzen(bild, knaeuel, drehen(KNAEUEL, schritt if rechts else -schritt), KNAEUEL_F,
                   hoch=1 if schritt % 2 else 0)
            staub(bild, knaeuel - 3 if rechts else knaeuel + 8, f)
        for welpe, farben in ((c, WELPE_C), (b, WELPE_B)):
            if welpe:
                setzen(bild, welpe[1], welpe[0], farben, links=welpe[3], hoch=welpe[2])

        # der Schwanzzieher
        setzen(bild, xa, zeilen_a, WELPE_A, hoch=hoch_a)
        if 108 <= f < 120:
            staub(bild, 7, f)
        liste.append(bild)
    return liste
