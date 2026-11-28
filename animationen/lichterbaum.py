"""Lichterbaum: Heiligabend im dunklen Wohnzimmer. Mutter und zwei Kinder warten vor dem dunklen
Christbaum, der Vater steht links an der Steckdose, den Stecker der Lichterkette in der Hand. Er
kniet sich hin und steckt ihn ein – ein Funke, ein Lichtpunkt läuft durchs Kabel am Boden zum
Baum, und die Lichter gehen eins nach dem anderen von unten nach oben an; der Baum wird Zeile
für Zeile hell, die Kugeln blitzen auf, zuletzt strahlt der Stern, und das Zimmer leuchtet warm.
Die Kinder hüpfen, die Eltern reißen die Arme hoch; dann stilles Staunen (die Mutter mit der
Hand vor dem Mund, die Tochter zeigt auf den Baum), die Lichter funkeln. Am Ende zieht der Vater
den Stecker noch einmal, die Lichter erlöschen von oben nach unten, die Kinder wippen ungeduldig,
und alles beginnt von vorn. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand, die Figuren drei gleiche Spalten
breit (nur das Auge weicht ab, Arme gibt es nur beim Stecken und beim Jubeln), der Baum in einer
Farbe und aus Spaltenpaaren (immer zwei gleiche Spalten nebeneinander), Lichter und Kugeln zwei
Spalten breit und links wie rechts gleich verteilt (die rechte Baumhälfte ist für die Kompression
eine Kopie der linken), im Dunkeln keine Kugeln, das Kabel liegt in der Bodenzeile und endet am
untersten Zweig, der Stecker sitzt in der Spalte der Steckdose. Wand, Figuren und Geschenk werden
in vier deutlichen Stufen heller (die Matrix kennt nur 32 Helligkeitsstufen).
"""
from basis import B, GELB, GOLD, HAUT, PINK, ROT, WEISS, Bild, dimmen

NAME = "lichterbaum"
TITEL = "Der Christbaum leuchtet auf"

# Helligkeit in vier Stufen: 0 dunkel, 1 erste Lichter, 2 halber Baum, 3 Stern an
WAND = [(2, 3, 24), (30, 9, 2), (40, 12, 3), (50, 15, 3)]
HELL = [0.5, 0.65, 0.8, 1.0]                   # Figuren und Geschenk je Stufe
BODEN = (33, 17, 5)
KABEL = (0, 64, 20)
DOSE = (200, 210, 240)
TANNE_AUS = (0, 48, 14)
TANNE_AN = (0, 120, 30)
STAMM = (41, 21, 5)
LICHT = (255, 200, 80)
STERN_AUS = (60, 42, 0)
BLAU = (0, 90, 255)
LILA = (170, 0, 255)
TUERKIS = (0, 255, 170)
AUGE = (50, 25, 10)
HAAR = (82, 33, 0)
BLOND = (255, 200, 40)
HOSE = (90, 90, 100)

# Baum in Zeile y = 2…13 von M − 2n bis M + 1 + 2n: drei Etagen, immer zwei gleiche Spalten nebeneinander
M = 44
STUFEN = [0, 0, 1, 2, 1, 2, 2, 3, 2, 3, 4, 4]
# Lichter (Paar, y) von unten nach oben – in dieser Reihenfolge gehen sie an
LICHTER = [(-4, 13), (-1, 13), (1, 13), (4, 13), (-2, 11), (2, 11), (-3, 9), (3, 9), (0, 8),
           (-2, 5), (2, 5), (0, 4)]
REIHEN = sorted({y for _, y in LICHTER}, reverse=True)               # funkeln zeilenweise in drei Gruppen
KUGELN = [(-1, 7, ROT), (1, 7, ROT), (0, 6, BLAU), (0, 11, PINK)]    # Paar, y, Farbe (2×1), nur im Licht
N = len(LICHTER)
KABEL_BIS = M - 2 * STUFEN[-1]                 # das Kabel endet am untersten Zweig (Baumhälften bleiben gleich)

# Ablauf (Bildnummern)
BUECKT_AB, KNIET_AB, STECKT, PULS_AB = 8, 13, 20, 22
LICHT_AB = PULS_AB + (KABEL_BIS - 2) // 2      # der Lichtpunkt ist am Baum
TAKT = 5                                       # alle fünf Bilder ein Licht mehr
STERN_AN = LICHT_AB + N * TAKT
AUF_AB, STEHT_AB = 36, 42                      # Vater steht auf und dreht sich zum Baum
RUHE_AB = STERN_AN + 40                        # nach dem Jubel: stilles Staunen
ARME_BIS = STERN_AN + 24                       # so lange reißen die Eltern die Arme hoch
K2_HUEPFT = (LICHT_AB + 8, 18)                 # der Kleine hüpft ab den ersten Lichtern: Beginn, Anzahl Hüpfer
K1_HUEPFT = (LICHT_AB + 36, 8)                 # die Große ab dem halben Baum, im Wechsel mit dem Kleinen
UM_AB, BUECKT2, KNIET2, ZIEHT = 196, 200, 205, 212
BUECKT3, STEHT3 = 228, 234                     # steht mit dem Stecker in der Hand wieder auf
WARTEN_AB = 226                                # im Dunkeln wippen die Kinder ungeduldig (bis der Stecker steckt)
FUNKEN = [[(2, 11)], [(0, 10), (3, 10)], [(1, 9)]]                   # Funke an der Dose, drei Bilder
GESCHENK = (56, 11, 6, 4)                      # x, y, Breite, Höhe; Band in der zweiten Zeile

# Vater (Blick nach rechts; zur Steckdose gespiegelt): h Haar, s Haut, a Auge, j Pullover, b Hose
V_STEHT = ["hhh", "ssa", "sss", "jjj", "jjj", "jjj", "bbb", "b.b", "b.b", "b.b"]
V_STECKER = ["hhh.", "ssa.", "sss.", "jjj.", "jjjs", "jjj.", "bbb.", "b.b.", "b.b.", "b.b."]
V_BUECKT = ["hhh.", "ssa.", "sss.", "jjj.", "jjj.", "jjjs", "bbb.", "b.b.", "b.b."]
V_HALB = ["hhh", "ssa", "sss", "jjj", "jjj", "jjj", "bbb", "b.b", "b.b"]                      # steht gerade auf
V_KNIET = ["hhh.", "ssa.", "sss.", "jjj.", "jjjs", "bbbb", "b..b"]
V_REICHT = ["hhh..", "ssa..", "sss..", "jjj..", "jjjjs", "bbbb.", "b..b."]
V_SCHAUT = ["hhh.", "ssa.", "sss.", "jjj.", "jjj.", "bbbb", "b..b"]
V_JUBEL = ["s...s", "jhhhj", ".ssa.", ".sss.", ".jjj.", ".jjj.", ".jjj.", ".bbb.", ".b.b.", ".b.b.", ".b.b."]
VATER = {"h": HAAR, "s": HAUT, "a": AUGE, "j": BLAU, "b": HOSE}
VX = 6                                         # linke Spalte des Vaters (Rumpf drei Spalten)

# Mutter (Blick nach rechts): h Haar, k Kleid (einfarbig bis zum Boden)
M_STEHT = ["hhh", "hsa", "hss", "kkk", "kkk", "kkk", "kkk", "kkk", "kkk"]
M_STAUNT = ["hhh.", "hsa.", "hsss", "kkk.", "kkk.", "kkk.", "kkk.", "kkk.", "kkk."]       # Hand vor dem Mund
M_JUBEL = ["s...s", "khhhk", ".hsa.", ".hss.", ".kkk.", ".kkk.", ".kkk.", ".kkk.", ".kkk.", ".kkk."]
MUTTER = {"h": BLOND, "s": HAUT, "a": AUGE, "k": ROT}
MX = 14

# Kinder (Blick nach rechts): Mädchen im Kleid mit weißen Strümpfen, kleiner Junge
K1_STEHT = ["hhh", "ssa", "sss", "ppp", "ppp", "ppp", "www"]
K1_ZEIGT = ["hhh.", "ssa.", "sss.", "ppps", "ppp.", "ppp.", "www."]
K1_JUBEL = ["s...s", "phhhp", ".ssa.", ".sss.", ".ppp.", ".ppp.", ".ppp.", ".www."]
KIND1 = {"h": (255, 90, 0), "s": HAUT, "a": AUGE, "p": LILA, "w": DOSE}
K1X = 21
K2_STEHT = ["hhh", "ssa", "ttt", "ttt", "bbb", "b.b"]
K2_JUBEL = ["s...s", "thhht", ".ssa.", ".ttt.", ".ttt.", ".bbb.", ".b.b."]
KIND2 = {"h": BLOND, "s": HAUT, "a": AUGE, "t": TUERKIS, "b": BLAU}
K2X = 27


def lichter_an(f):
    """Wie viele Lichter brennen (0 … N)."""
    if f < LICHT_AB:
        return 0
    if f < ZIEHT:
        return min(N, 1 + (f - LICHT_AB) // TAKT)
    return max(0, N - (f - ZIEHT))             # Stecker gezogen: von oben nach unten aus


def stufe(f):
    n = lichter_an(f)
    if STERN_AN <= f < ZIEHT:
        return 3
    return 0 if n == 0 else 1 if n < N // 2 else 2


def huepfer(t):
    """Höhe über dem Boden im Hüpfer (acht Bilder)."""
    return [0, 1, 2, 2, 2, 1, 0, 0][t % 8]


def baum(bild, f):
    n = lichter_an(f)
    stern = STERN_AN <= f < ZIEHT
    front = 2 if stern else LICHTER[n - 1][1] if n else 99           # ab dieser Zeile ist der Baum hell
    for r, s in enumerate(STUFEN):
        y = 2 + r
        bild.rechteck(M - 2 * s, y, 2 + 4 * s, 1, TANNE_AN if y >= front else TANNE_AUS)
    bild.rechteck(M, 14, 2, 1, STAMM)
    if stern:                                                        # Stern strahlt, die Strahlen blinken
        hell = (f // 6) % 2 or f < STERN_AN + 4
        if hell:
            bild.rechteck(M - 2, 1, 6, 1, GOLD)
        bild.rechteck(M, 0, 2, 2, WEISS if hell else GELB)
    else:
        bild.rechteck(M, 0, 2, 2, STERN_AUS)
    for k, y, farbe in KUGELN:
        if y >= front:
            bild.rechteck(M + 2 * k, y, 2, 1, farbe)
    for i, (k, y) in enumerate(LICHTER[:n]):
        if f < ZIEHT and i == n - 1 and (f - LICHT_AB) % TAKT < 2 and not stern:
            farbe = WEISS                                            # eben angegangen: blitzt auf
        elif stern and (f // 17) % 3 == REIHEN.index(y) % 3:
            farbe = dimmen(LICHT, 0.4)                               # funkeln: eine Gruppe ruht
        else:
            farbe = LICHT
        bild.rechteck(M + 2 * k, y, 2, 1, farbe)


def hand_y(f):
    """Zeile der Hand mit dem Stecker, solange er nicht in der Dose steckt."""
    if f < BUECKT_AB or f >= STEHT3:
        return 9
    if f < KNIET_AB or f >= BUECKT3:
        return 11
    return 12


def kabel(bild, f):
    """Steckdose, Kabel in der Bodenzeile und der Stecker (in der Hand oder in der Dose)."""
    bild.rechteck(0, 12, 2, 2, dimmen(DOSE, HELL[stufe(f)]))
    drin = STECKT <= f < ZIEHT
    kniet = KNIET_AB <= f < BUECKT3
    x0 = 1 if drin else 3 if kniet else 4      # hier steigt das Kabel vom Boden auf
    bild.rechteck(x0, 15, KABEL_BIS - x0, 1, KABEL)
    if drin:                                   # Stecker in der Dose, das Kabel hängt herab
        bild.rechteck(1, 13, 1, 2, KABEL)
        if f < STECKT + len(FUNKEN):                                 # Funke
            bild.rechteck(0, 12, 2, 1, GELB)
            for x, y in FUNKEN[f - STECKT]:
                bild.setze(x, y, GELB)
        if PULS_AB <= f < LICHT_AB:                                  # Lichtpunkt läuft zum Baum
            x = 2 + (f - PULS_AB) * 2
            bild.rechteck(x, 15, 2, 1, GELB)
            bild.setze(x - 1, 15, GOLD)
    else:
        hand = hand_y(f)
        bild.setze(x0, hand, WEISS)
        bild.rechteck(x0, hand + 1, 1, 14 - hand, KABEL)


def vater(f):
    """Liefert (Zeilen, gespiegelt, linke Spalte)."""
    if f < BUECKT_AB or f >= STEHT3:
        return V_STECKER, True, VX - 1
    if f < KNIET_AB or BUECKT3 <= f:
        return V_BUECKT, True, VX - 1
    if f < STECKT or f >= ZIEHT:
        return V_KNIET, True, VX - 2
    if f < STECKT + 6:
        return V_REICHT, True, VX - 4
    if f < AUF_AB:
        return V_SCHAUT, False, VX - 1
    if f < STEHT_AB:
        return V_HALB, False, VX
    if f < STERN_AN:
        return V_STEHT, False, VX
    if f < ARME_BIS:
        return V_JUBEL, False, VX - 1
    if f < UM_AB:
        return V_STEHT, False, VX
    if f < BUECKT2:
        return V_STEHT, True, VX
    if f < KNIET2:
        return V_BUECKT, True, VX - 1
    return V_REICHT, True, VX - 4


def bilder():
    liste = []
    for f in range(255):
        st = stufe(f)
        hell = HELL[st]
        bild = Bild(WAND[st])
        bild.rechteck(0, 15, B, 1, BODEN)
        baum(bild, f)
        kabel(bild, f)
        gx, gy, gb, gh = GESCHENK
        bild.rechteck(gx, gy, gb, gh, dimmen(ROT, hell))
        bild.rechteck(gx, gy + 1, gb, 1, dimmen(GELB, hell))

        def figur(x, zeilen, farben, hoch=0, gespiegelt=False):
            bild.figur(x, 15 - len(zeilen) - hoch, zeilen,
                       {k: dimmen(v, hell) for k, v in farben.items()}, spiegeln=gespiegelt)

        zeilen, gespiegelt, x = vater(f)
        figur(x, zeilen, VATER, 0, gespiegelt)
        if STERN_AN <= f < ARME_BIS:                                 # Mutter
            figur(MX - 1, M_JUBEL, MUTTER)
        elif LICHT_AB + 30 <= f < ZIEHT + 4:
            figur(MX, M_STAUNT, MUTTER)
        else:
            figur(MX, M_STEHT, MUTTER)
        u = (f - WARTEN_AB) % 255                                    # Kinder
        warten = f >= WARTEN_AB or f < STECKT
        for x, steht, jubel, zeigt, farben, (ab, anzahl), versatz in (
                (K1X, K1_STEHT, K1_JUBEL, K1_ZEIGT, KIND1, K1_HUEPFT, 0),
                (K2X, K2_STEHT, K2_JUBEL, None, KIND2, K2_HUEPFT, 2)):
            hoch = huepfer(f - ab) if ab <= f < ab + 8 * anzahl else 0
            if warten:                                               # ungeduldig: wippen
                figur(x, steht, farben, ((u + versatz) // 5) % 2)
            elif hoch:                                               # im Sprung die Arme hoch
                figur(x - 1, jubel, farben, hoch)
            elif zeigt and RUHE_AB <= f < ZIEHT:                     # die Große zeigt auf den Baum
                figur(x, zeigt, farben)
            else:
                figur(x, steht, farben)
        liste.append(bild)
    return liste
