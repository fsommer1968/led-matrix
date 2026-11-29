"""Huskywelpen: Vor einer verschneiten Holzhütte im hohen Norden liegt eine große Husky-Mutter
(grau-schwarz, weißes Gesicht und weißer Bauch, helle Augen) ruhig im Schnee. Drei Welpen kuscheln
schlafend an ihrem Bauch, wachen auf und tollen los: zwei balgen sich und purzeln übereinander,
der dritte springt kopfüber in den Schneehaufen, bis nur noch die Hinterbeine zappeln, und steigt
mit Schneehaube auf die Kuppe. Der vorwitzigste schleicht zum buschigen Schwanz der Mutter, packt
ihn und zieht; sie hebt den Kopf und schaut sich um. Er lässt los, flitzt vorn herum zu ihrer
Schnauze und springt sie an – sie stupst ihn mit der Nase um, und er kugelt rückwärts in den Schnee
und strampelt auf dem Rücken. Dann kommen alle drei und kuscheln sich wieder an sie, sie legt den
Kopf auf die Pfoten. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum waagerechte Bänder (Nacht, Dämmerung, Schneefeld – alle
Spalten gleich), keine Sterne (sie kosteten über 3000 Bytes), die Hütte links angeschnitten, der
Haufen ein schlichter Block, kein Schneefall; die drei Welpen sind gleich gezeichnet, so kostet
jeder weitere wenig. Das Fell ist nur Schwarzgrau, Grau und Weiß vor dem gedämpft blaugrauen
Schnee, die Augen hellblau; das Holz der Hütte ist sehr dunkles Braun (Braun leuchtet auf den LEDs
orange) und steht vor dem hellen Schnee. Anders als im Hundeschlitten (Gespann im Galopp,
Landschaft zieht vorbei) liegt hier die Mutter still, und nur die Welpen wuseln um sie herum.
"""
import math

from basis import B, BRAUN, HELLBRAUN, Bild

NAME = "huskywelpen"
TITEL = "Huskywelpen toben im Schnee"
MODELL = "Opus 5.5 hoch"

# ── Farben (deutliche Stufen, große Flächen gedämpft) ──
HIMMEL = (2, 6, 34)                            # oben Nacht …
DAEMMER = (8, 24, 74)                          # … zum Horizont heller
FELD = (78, 92, 148)                           # Schneefeld (große Fläche)
KANTE = (215, 225, 250)                        # Schnee auf Dach und Haufen
HAUFEN = (160, 172, 220)
STAUB = (235, 240, 255)
DUNKEL = (34, 36, 46)                          # Fell: Schwarzgrau
GRAU = (105, 108, 122)                         # Fell: Übergang
FELL_W = (235, 235, 245)                       # Fell: weiß
AUGE = (110, 215, 255)                         # helle Augen
NASE = (0, 0, 0)
FENSTER = (255, 160, 30)


FARBEN = {"k": DUNKEL, "g": GRAU, "w": FELL_W, "a": AUGE, "n": NASE, "r": DUNKEL, "t": DUNKEL}

# ── Mutter (Blick nach rechts): k Schwarzgrau, g Grau, w Weiß, a Auge, n Nase ──
MX, MY = 20, 7                                 # linke Spalte und oberste Zeile des Leibs (unten: 12)
LEIB = ["..kkkkk..........",
        ".kkkkkkkkkkkkkk..",
        ".kkkkkkkkkkkkkkkk",
        "kkggggggggggggggw",
        "kggggggggggggggww",
        "wwwwwwwwwwwwwwwww"]
KOPF = ["..k.....",
        ".kkkk...",
        "kkkaww..",
        "kwwwwwwn",
        ".wwwww.."]
KOPF_ZU = KOPF[:2] + ["kkkkww.."] + KOPF[3:]   # Augen zu (schläft, blinzelt)
BRUST = ["www", "www", "www"]                  # unter dem gehobenen Kopf
NACKEN = ["kkk", "kkk"]                        # wenn sie sich umschaut
SCHWANZ = ["..kkkkk", "wwkkkkk"]               # liegt links hinter ihr, weiße Spitze
SCHWANZ_WEDELT = ["wwkkkk.", "..kkkkk"]

# ── Welpen (Blick nach rechts), 8 breit: k Kopf, r Rücken, t Rute ──
W_STEHT = ["....k.k.",
           "tt..kkk.",
           ".rrrrkaw",
           ".wwwwwwn",
           ".w.w.w.."]
W_LAEUFT = ["....k.k.",
            "tt..kkk.",
            ".rrrrkaw",
            ".wwwwwwn",
            "w..ww..w"]
W_SCHNEE = ["....w.w.",                # mit Schneehaube aus dem Haufen
            "tt..www.",
            ".rrrrkaw",
            ".wwwwwwn",
            ".w.w.w.."]
W_SPRUNG = ["....k.k.",
            ".t..kkk.",
            "trrrrkaw",
            "wwwwwwwn"]
W_BUCKEL = ["t.......",                # Spielaufforderung: vorn tief, hinten hoch
            "rr......",
            "rrrr.k.k",
            "wwwwrkkk",
            "w..wwkaw"]
W_RUECKEN = [".w.w.w..",               # auf dem Rücken, Beine in der Luft
             ".wwwwwwn",
             ".rrrrkaw",
             "tt..kkk."]
W_RUECKEN2 = ["w.w.w...",
              ".wwwwwwn",
              ".rrrrkaw",
              "tt..kkk."]
W_SCHLAEFT = ["...k.k",
              ".rrrkk",
              "wrrrwn"]
W_OHR = ["...k..",                     # im Schlaf zuckt ein Ohr
         ".rrrkk",
         "wrrrwn"]
STECKT = [["t..", "w.w", "rrr"], [".t.", ".ww", "rrr"], ["..t", "ww.", "rrr"]]   # kopfüber im Haufen

SCHLAF_X = {"A": 21, "B": 28, "C": 35}         # Kuschelplätze vor dem Bauch der Mutter
STEH_Y, SCHLAF_Y, RUECKEN_Y = 11, 13, 12       # oberste Zeile; unten jeweils Zeile 15
HUEGEL_Y = 5                                   # C steht oben auf dem Haufen

# ── Ablauf (Bildnummern) ──
WACH = {"C": 30, "B": 32, "A": 44}             # stehen auf
HEBT, DREHT, ZURUECK, STUPST, GESTUPST, LEGT = 104, 114, 132, 158, 162, 222
ZIEHT, LAESST = 90, 128                        # A hält den Schwanz
KUSCHELN = {"B": 198, "C": 206, "A": 214}      # legen sich wieder hin


def gleiten(f, f0, f1, a, b):
    """Wert zwischen a (bei f0) und b (bei f1), davor und danach fest."""
    t = min(1.0, max(0.0, (f - f0) / (f1 - f0)))
    return a + (b - a) * t


def bogen(f, f0, f1, hoehe):
    """Sprunghöhe: 0 am Anfang und Ende, hoehe in der Mitte."""
    t = min(1.0, max(0.0, (f - f0) / (f1 - f0)))
    return round(hoehe * math.sin(math.pi * t))


def hintergrund(bild, f):
    bild.rechteck(0, 3, B, 3, DAEMMER)
    bild.rechteck(0, 6, B, 10, FELD)
    # Hütte (links angeschnitten): Schneedach, Wände aus Balken, Fenster mit warmem Licht
    for y, x1 in ((1, 5), (2, 8), (3, 9)):
        bild.rechteck(0, y, x1 + 1, 1, KANTE)
    bild.rechteck(0, 4, 10, 1, HAUFEN)
    for y in range(5, 10):
        bild.rechteck(0, y, 9, 1, BRAUN if y % 2 else HELLBRAUN)
    bild.rechteck(3, 6, 2, 2, FENSTER)
    # Schneehaufen rechts
    bild.rechteck(58, 10, 6, 1, KANTE)
    bild.rechteck(56, 11, 8, 5, HAUFEN)


def a_x(f):
    """Wo Welpe A beim Ziehen steht (linke Spalte); er stemmt sich ruckweise nach hinten."""
    return 5 - ((f - ZIEHT) // 3) % 2 - (1 if f - ZIEHT > 16 else 0)


def mutter(bild, f):
    """Leib (atmet), Vorderpfoten, Schwanz und Kopf je nach Ablauf."""
    leib = LEIB if (f % 51) < 26 else ["." * 17] + LEIB[1:]
    bild.figur(MX, MY, leib, FARBEN)
    bild.rechteck(MX + 15, 12, 7, 1, FELL_W)
    # Schwanz: A zieht ihn lang bis zu seinem Maul, sonst liegt er; ab und zu wedelt er
    if ZIEHT <= f < LAESST:
        x0 = a_x(f) + 8
        for x in range(x0, MX):
            t = (x - x0) / (MX - 1 - x0)
            y = round(12.6 - 1.6 * t)
            farbe = FELL_W if x < x0 + 2 else (GRAU if x < x0 + 4 else DUNKEL)
            bild.setze(x, y, farbe)
            bild.setze(x, y + 1, farbe if x < x0 + 4 else GRAU)
    else:
        wedelt = LAESST <= f < LAESST + 8 and f % 4 < 2 or (f % 85) in range(60, 64)
        bild.figur(MX - 7, 11, SCHWANZ_WEDELT if wedelt else SCHWANZ, FARBEN)
    # Kopf
    if f < HEBT or f >= LEGT + 6:                                    # liegt auf den Pfoten
        schlaeft = f < WACH["C"] - 4 or f >= LEGT + 14
        bild.figur(MX + 14, MY + 1, KOPF_ZU if schlaeft or f % 51 == 20 else KOPF, FARBEN)
    elif DREHT <= f < ZURUECK:                                       # schaut sich nach A um
        bild.figur(MX + 14, MY + 1, NACKEN, FARBEN)
        bild.figur(MX + 8, MY - 2, KOPF, FARBEN, spiegeln=True)
    elif STUPST <= f < GESTUPST:                                     # stupst: Schnauze vor und hinunter
        bild.figur(MX + 14, MY + 3, BRUST[:2], FARBEN)
        bild.figur(MX + 15, MY, KOPF, FARBEN)
    elif LEGT <= f < LEGT + 6 or HEBT <= f < HEBT + 3:              # senkt oder hebt den Kopf
        bild.figur(MX + 14, MY + 3, BRUST[:2], FARBEN)
        bild.figur(MX + 14, MY, KOPF, FARBEN)
    else:                                                            # Kopf gehoben
        bild.figur(MX + 14, MY + 2, BRUST, FARBEN)
        bild.figur(MX + 14, MY - 2, KOPF_ZU if f % 51 == 40 else KOPF, FARBEN)


def staub(bild, f, cx, cy, n=3):
    """Ein paar Schneekrümel, die um (cx, cy) stieben."""
    for k in range(n):
        dx = (k * 5 + f * (k + 1)) % 7 - 3
        dy = -((f + k * 3) % 4)
        bild.setze(cx + dx, cy + dy, STAUB)


def lauf(f):
    return W_STEHT if (f // 2) % 2 else W_LAEUFT


def heimweg(f, x0, x1, f0, f1):
    """Trabt von x0 nach x1 zurück zum Kuschelplatz."""
    return [(lauf(f), gleiten(f, f0, f1, x0, x1), STEH_Y, x1 < x0)]


def welpe(bild, f, name):
    """Zeichnet einen Welpen je nach Ablauf."""
    farben = FARBEN
    sx = SCHLAF_X[name]
    wach, kuschelt = WACH[name], KUSCHELN[name]
    if f < wach or f >= kuschelt + 6:                                # schläft angekuschelt
        ohr = name == "B" and (f % 85) in range(40, 44)
        figuren = [(W_OHR if ohr else W_SCHLAEFT, sx, SCHLAF_Y, False)]
    elif f < wach + 4:                                               # steht auf
        figuren = [(W_STEHT, sx, STEH_Y, False)]
    elif f >= kuschelt:                                              # dreht sich ein und legt sich
        figuren = [(W_BUCKEL, sx, STEH_Y, False)]
    elif name == "A":
        figuren = welpe_a(f)
    elif name == "B":
        figuren = welpe_b(f)
    else:
        figuren = welpe_c(f, bild)
    for zeilen, x, y, spiegeln in figuren:
        bild.figur(round(x), round(y), zeilen, farben, spiegeln)


def welpe_a(f):
    """A schnüffelt zur Hütte, lauert vor dem Schwanz, packt und zieht, flitzt vorn herum zur
    Schnauze der Mutter, springt sie an, wird umgestupst und kugelt rückwärts, strampelt, trabt heim."""
    if f < 66:                                                       # trottet nach links
        return [(lauf(f) if f % 12 < 8 else W_STEHT, gleiten(f, 48, 64, 21, 3), STEH_Y, True)]
    if f < 76:                                                       # dreht um, schnüffelt
        return [(W_BUCKEL if f % 8 < 3 else W_STEHT, 3, STEH_Y, False)]
    if f < 84:                                                       # lauert, das Hinterteil wackelt
        return [(W_BUCKEL, 3 + (f % 4 < 2), STEH_Y, False)]
    if f < ZIEHT:                                                    # springt drauf
        return [(W_SPRUNG, gleiten(f, 84, ZIEHT, 3, 5), STEH_Y - bogen(f, 84, ZIEHT, 2), False)]
    if f < LAESST:                                                   # zieht und stemmt sich
        return [(W_STEHT, a_x(f), STEH_Y, False)]
    if f < LAESST + 6:                                               # plumpst auf den Rücken
        return [(W_RUECKEN, 2, RUECKEN_Y, False)]
    if f < 152:                                                      # flitzt vorn herum zur Schnauze
        return [(lauf(f), gleiten(f, LAESST + 6, 151, 2, 43), STEH_Y, False)]
    if f < STUPST:                                                   # springt sie an, kläfft
        return [(W_SPRUNG, 43, STEH_Y - bogen(f, 152, STUPST, 3), True)]
    if f < GESTUPST + 18:                                            # kugelt rückwärts davon
        t = f - STUPST
        zeilen = (W_STEHT, W_SPRUNG, W_RUECKEN, W_RUECKEN2)[(t // 3) % 4]
        y = STEH_Y if zeilen in (W_STEHT, W_SPRUNG) else RUECKEN_Y
        return [(zeilen, 43 + t * 0.15, y, zeilen in (W_STEHT, W_SPRUNG))]
    if f < 188:                                                      # liegt auf dem Rücken, strampelt
        return [(W_RUECKEN if (f // 3) % 2 else W_RUECKEN2, 46, RUECKEN_Y, False)]
    if f < 192:
        return [(W_STEHT, 46, STEH_Y, True)]
    return heimweg(f, 46, SCHLAF_X["A"], 192, KUSCHELN["A"])


def balgen(f, f0, xb, xc):
    """B und C balgen: fordern sich auf, purzeln übereinander, springen auseinander (24 Bilder).
    Liefert die Figuren von B und von C."""
    t = (f - f0) % 24
    mitte = (xb + xc) // 2
    if t < 8:                                                        # Spielaufforderung, abwechselnd
        return [(W_BUCKEL if t < 4 else W_STEHT, xb, STEH_Y, False)], \
               [(W_STEHT if t < 4 else W_BUCKEL, xc, STEH_Y, True)]
    if t < 18:                                                       # Knäuel: einer oben, einer unten
        oben = (t // 3) % 2
        unten_fig = (W_RUECKEN if t % 2 else W_RUECKEN2, mitte - 4, RUECKEN_Y, oben == 1)
        oben_fig = (W_SPRUNG, mitte - 3 + oben * 2, STEH_Y - 3, oben == 0)
        return ([unten_fig] if oben else [oben_fig]), ([oben_fig] if oben else [unten_fig])
    h = bogen(t, 17, 24, 2)
    return [(W_SPRUNG, gleiten(t, 17, 23, mitte - 4, xb), STEH_Y - h, False)], \
           [(W_SPRUNG, gleiten(t, 17, 23, mitte - 4, xc), STEH_Y - h, True)]


def welpe_b(f):
    """B: balgt mit C, wälzt sich im Schnee, schaut A zu, trabt heim."""
    if f < 46:                                                       # läuft zum Spielplatz
        return [(lauf(f), gleiten(f, 36, 46, 28, 42), STEH_Y, False)]
    if f < 94:
        return balgen(f, 46, 42, 51)[0]
    if f < 124:                                                      # wälzt sich auf dem Rücken
        return [(W_RUECKEN if (f // 4) % 2 else W_RUECKEN2, 43, RUECKEN_Y, (f // 8) % 2 == 0)]
    if f < 128:
        return [(W_STEHT, 43, STEH_Y, False)]
    if f < 140:                                                      # hüpft zur Seite
        return [(W_SPRUNG, gleiten(f, 128, 140, 43, 53), STEH_Y - bogen(f, 128, 140, 2), False)]
    if f < 178:                                                      # schaut zu A, wedelt
        return [(W_STEHT if f % 6 < 3 else ["t...k.k."] + W_STEHT[1:], 53, STEH_Y, True)]
    return heimweg(f, 53, SCHLAF_X["B"], 178, KUSCHELN["B"])


def welpe_c(f, bild):
    """C: balgt mit B, springt kopfüber in den Schneehaufen, zappelt, steigt mit Schneehaube auf
    die Kuppe, schüttelt sich, schaut zu, springt hinunter und trabt heim."""
    if f < 46:                                                       # läuft zum Spielplatz
        return [(lauf(f), gleiten(f, 34, 46, 35, 51), STEH_Y, False)]
    if f < 94:
        return balgen(f, 46, 42, 51)[1]
    if f < 98:                                                       # dreht sich zum Haufen
        return [(W_BUCKEL, 50, STEH_Y, False)]
    if f < 106:                                                      # Sprung kopfüber hinein
        t = (f - 98) / 8
        return [(W_SPRUNG, 50 + 7 * t, STEH_Y - round(5 * math.sin(math.pi * t * 0.8)), False)]
    if f < 126:                                                      # steckt fest, zappelt
        if f < 110 or f % 6 < 2:
            staub(bild, f, 60, 9, 4 if f < 110 else 2)
        return [(STECKT[(f // 2) % 3], 59, 7, False)]
    if f < 132:                                                      # kommt heraus und steigt auf die Kuppe
        return [(W_SCHNEE, 56, HUEGEL_Y - bogen(f, 126, 132, 2), False)]
    if f < 144:                                                      # Schneehaube, dann schüttelt er sich
        if f >= 138:
            staub(bild, f, 60, 5, 3)
        return [(W_SCHNEE if f < 138 else W_STEHT, 56 + (f >= 138 and f % 2), HUEGEL_Y, False)]
    if f < 184:                                                      # schaut von oben zu
        return [(W_STEHT, 56, HUEGEL_Y - (1 if 166 <= f < 170 else 0), True)]
    if f < 190:                                                      # springt hinunter
        return [(W_SPRUNG, gleiten(f, 184, 190, 56, 50), gleiten(f, 184, 190, HUEGEL_Y, STEH_Y) - bogen(f, 184, 190, 2), True)]
    return heimweg(f, 50, SCHLAF_X["C"], 190, KUSCHELN["C"])


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        hintergrund(bild, f)
        mutter(bild, f)
        for name in "CBA":
            welpe(bild, f, name)
        liste.append(bild)
    return liste
