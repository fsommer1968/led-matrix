"""Lametta: Opa steht in der Stube neben dem Christbaum, zu seinen Füßen ein Haufen Lametta. Er
bückt sich, nimmt ein Büschel, holt aus und wirft es auf den Baum – sechsmal, und jedes Mal hängen
mehr silberne Strähnen an den Zweigen, bis der Baum ganz silbern ist. Schon bei den letzten Würfen
neigt er sich; Opa stemmt noch zufrieden die Hände in die Hüften, da kippt der Baum weiter, Opa
reißt die Arme hoch und weicht zurück – das ganze Lametta rutscht in einem Schwung herunter auf den
Boden, der Baum schnellt grün zurück und wippt aus. Opa kratzt sich am Kopf, zuckt die Schultern und
geht wieder an den Haufen – 255 Bilder.

Die Runde schließt ohne Sprung: Das Lametta liegt am Ende wieder als Haufen dort, wo es am Anfang
lag, der Baum steht gerade und grün, Opa steht am Haufen.

Sparsam gezeichnet: einfarbige Wand, eine Zeile Dielen, ein Fenster mit zwei langsamen Flocken.
Das Lametta ist senkrecht gestreift (zwei Silbertöne je Bildspalte) – so
sieht es nach Fäden aus, und der volle Baum besteht aus fast einfarbigen Spalten.
"""
import random

from basis import GELB, GOLD, HAUT, HELLBLAU, ROT, WEISS, B, Bild

NAME = "lametta"
TITEL = "Zu viel Lametta"
MODELL = "Fable xhigh"

WAND = (24, 8, 14)                             # dunkles Weinrot, kaum sichtbar
DIELE = (60, 26, 4)                            # Boden: eine Zeile Holz, sehr dunkel (sonst orange)
TANNE = (0, 110, 32)
STAMM = (66, 38, 9)
SILBER = (165, 180, 225)                       # Lametta: helle Spalte
SILBER_MATT = (112, 124, 172)                  # Lametta: Nachbarspalte, eine deutliche Stufe dunkler
RAHMEN = (62, 62, 96)
SIMS = (110, 110, 150)
NACHT = (0, 8, 52)
FLOCKE = (150, 165, 215)
JACKE = (0, 80, 230)
HOSE = (84, 84, 108)
SCHUH = (150, 0, 20)
HAAR = (225, 225, 235)
AUGE = (40, 20, 10)

CX = 25                                        # Mitte des Baums
# Baum: Zeile → halbe Breite (drei Etagen); Zeile 14 ist der Stamm, 0 und 1 die Spitze. Beide Hälften
# sind gleich, das spart Platz: die rechten Spalten wiederholen die linken.
REIHEN = {2: 0, 3: 1, 4: 2, 5: 3, 6: 2, 7: 3, 8: 4, 9: 5, 10: 4, 11: 6, 12: 7, 13: 8}
BAUM = [(dx, y) for y, halb in REIHEN.items() for dx in range(-halb, halb + 1)]
# Zipfel: Strähnen hängen an den Zweigspitzen eine Zeile über die Etage hinaus
ZIPFEL = [(-3, 6), (3, 6), (-5, 10), (5, 10), (-7, 14), (-5, 14), (-3, 14), (3, 14), (5, 14), (7, 14)]
KUGELN = [(-1, 5, ROT), (2, 8, GOLD), (-3, 12, HELLBLAU), (5, 13, ROT)]

HX = 38                                        # Lametta-Haufen: linke Spalte
# Höhe je Spalte für die Stufen 0 (leer) bis 6 (alles liegt am Boden); gleiche Nachbarspalten sind billig
HAUFEN = [[0] * 8, [0, 0, 0, 1, 1, 0, 0, 0], [0, 0, 1, 1, 1, 1, 0, 0], [0, 0, 2, 2, 2, 2, 0, 0],
          [1, 1, 2, 2, 2, 2, 1, 1], [1, 1, 3, 3, 3, 3, 1, 1], [2, 2, 3, 3, 3, 3, 2, 2]]
OX = 41                                        # Opa: linke Spalte seiner Figur (Beine bei OX + 6…8)
OY = 4

# ── Ablauf ─────────────────────────────────────────────────────────
ZYKLUS, WUERFE = 25, 6                         # bücken, greifen, ausholen, werfen: sechsmal
FERTIG = ZYKLUS * WUERFE                       # 150: der Baum ist ganz silbern
SCHRECK_AB, RUTSCH, RUHE, KRATZT_AB, ZUCKT_AB, GEHT_AB = 161, 176, 194, 202, 228, 240
# Ziel jedes Wurfs am Baum (dx, y) und Anteil der Strähnen: jedes Mal mehr
ZIELE = [(0, 4), (-3, 8), (3, 9), (-5, 12), (5, 12), (0, 11)]
ANTEIL = [0.08, 0.12, 0.15, 0.19, 0.21, 0.25]
# Neigung der Spitze in Spalten nach rechts: (ab Bild, Wert). Ein Wurf stößt den Baum erst kurz
# weg, die späteren drücken ihn mit ihrem Gewicht herüber; ab 180 schnellt er zurück und wippt aus.
NEIGUNG = [(0, 0), (50, -1), (52, 0), (75, -1), (77, 0), (100, 2), (102, 1), (125, 3), (127, 2), (150, 4),
           (152, 3), (159, 4), (165, 5), (170, 6), (174, 7), (180, 4), (181, 1), (182, -1), (184, -2),
           (187, -1), (189, 1), (192, 0)]
WEG = [0, 1, 1, 2, 3, 4, 5, 7, 8, 10, 11, 13, 14]                    # so weit ist das Lametta je Bild gerutscht

# ── Opa (Blick nach links zum Baum), 12 breit, 11 hoch; s Haut, a Auge, w Haar und Schnauzbart,
#    j Strickjacke, b Hose, p Hausschuh, h Hand, L Lametta in der Hand ──
BEINE = ["......bbb...", "......b.b...", ".....pp.p..."]
SCHRITT = ["......bbb...", ".......b....", "......pp...."]
KOPF = ["......sss...", "......asw...", ".....wwsw..."]
LEER = "............"


def _pose(oben, beine=None):
    return [LEER] * (8 - len(oben)) + oben + (beine or BEINE)


STEHT = _pose(KOPF + ["......jjj..."] * 4)
STEHT_SCHRITT = _pose(KOPF + ["......jjj..."] * 4, SCHRITT)
STAUNT = _pose(KOPF + [".....jjjjj..", "....j.jjj.j.", ".....jjjjj..", "......jjj..."])        # Hände in den Hüften
HOLT = _pose(KOPF + ["......jjj...", "...Lhjjjj...", "...LL.jjj...", "...L..jjj..."])
AUSHOLEN = _pose(["......sss.hL", "......aswjLL", ".....wwswj.L", "......jjjj..", "......jjj...", "......jjj...",
                  "......jjj..."])
WURF = _pose(["......sss...", "...h..asw...", "....jwwsw...", ".....jjjj...", "......jjj...", "......jjj...",
              "......jjj..."])
BEUGT = _pose([".....sss....", ".....asw....", "....wwswj...", ".....jjjj...", "......jjj...", "......jjj..."])
GREIFT = [LEER, LEER, ".....sss....", ".....asw....", "....wwswj...", "....jjjjj...", "...h..jjj...", "...L..jjj...",
          "..LL..bbb...", "...L..b.b...", ".....pp.p..."]
BUECKT = [LEER, LEER, LEER, LEER, "......jjj...", "..sssjjjj...", "..aswjjjj...", ".wwsw.bbb...", "...j..bbb...",
          "...h..b.b...", ".....pp.p..."]
SCHRECK_OBEN = ["...h..sss..h", "...j..asw..j", "....jwwsw.j.", ".....jjjjj..", "......jjj...", "......jjj...",
                "......jjj..."]
SCHRECK = _pose(SCHRECK_OBEN)
SCHRECK_SCHRITT = _pose(SCHRECK_OBEN, SCHRITT)
KRATZT = [_pose([k, "......sssj..", "......aswj..", ".....wwswj..", "......jjjj..", "......jjj...", "......jjj...",
                 "......jjj..."]) for k in ("........h...", ".......h....")]
ZUCKT = _pose(KOPF + ["...h..jjj.h.", "....jjjjjj..", "......jjj...", "......jjj..."])
OPA_FARBEN = {"s": HAUT, "h": HAUT, "a": AUGE, "w": HAAR, "j": JACKE, "b": HOSE, "p": SCHUH, "L": SILBER}


def _straehnen():
    """Teilt Baumfläche und Zipfel in senkrechte Strähnen (2 bis 3 lang) und verteilt sie auf die
    sechs Würfe: bevorzugt nahe am Ziel des Wurfs, der Rest gestreut. → je Wurf [(dx, y oben, Länge)]."""
    z = random.Random(12)
    flaeche = set(BAUM) | set(ZIPFEL)
    stuecke = []
    for dx in range(-8, 9):
        rest = sorted(y for x, y in flaeche if x == dx)
        while rest:
            n = 1
            while n < len(rest) and rest[n] == rest[n - 1] + 1:
                n += 1
            lauf, rest = rest[:n], rest[n:]
            while lauf:
                k = z.choice([2, 3, 3])
                if len(lauf) - k < 2:
                    k = len(lauf)
                stuecke.append((dx, lauf[0], k))
                lauf = lauf[k:]
    gesamt = sum(k for _, _, k in stuecke)
    frei = [round(a * gesamt) for a in ANTEIL]
    wahl = sorted((((dx - zx) ** 2 + (y + k / 2 - zy) ** 2) ** 0.5 / 6 + z.random() * 1.5, nr, i)
                  for nr, (dx, y, k) in enumerate(stuecke) for i, (zx, zy) in enumerate(ZIELE))
    wurf = {}
    for _, nr, i in wahl:
        if nr not in wurf and frei[i] > 0:
            wurf[nr] = i
            frei[i] -= stuecke[nr][2]
    return [[s for nr, s in enumerate(stuecke) if wurf.get(nr, WUERFE - 1) == i] for i in range(WUERFE)]


STRAEHNEN = _straehnen()


def neigung(f):
    wert = 0
    for ab, n in NEIGUNG:
        if f >= ab:
            wert = n
    return wert


def versatz(y, n):
    """Um so viele Spalten ist Zeile y bei Neigung n verschoben (der Fuß bleibt stehen)."""
    v = int(abs(n) * (14 - y) / 12 + 0.5)
    return v if n >= 0 else -v


def am_baum(f):
    """Lametta, das am Baum hängt: {(dx, y)}. Jede Strähne rollt nach der Landung des Büschels
    von oben nach unten ab; ab RUTSCH hängt nichts mehr."""
    if f >= RUTSCH:
        return set()
    haengt = set()
    for i, straehnen in enumerate(STRAEHNEN):
        k = f - ZYKLUS * (i + 1)
        if k >= 0:
            for dx, y, n in straehnen:
                haengt.update((dx, y + j) for j in range(min(n, 1 + k // 2)))
    return haengt


def haufen_stufe(f):
    """0 (leer) bis 6 (alles Lametta liegt am Boden)."""
    if f < FERTIG:
        i, t = divmod(f, ZYKLUS)
        return WUERFE - i - (1 if t >= 5 else 0)
    if f < RUTSCH:
        return 0
    t = f - RUTSCH
    return 6 if t >= len(WEG) else max(0, int(6 * (WEG[t] - 4) / 10 + 0.5))   # wächst, sobald es ankommt


def opa(f):
    """→ (Figur, Schritte nach rechts)."""
    if f < FERTIG:
        t = f % ZYKLUS
        if t < 3:
            return BEUGT, 0
        if t < 7:
            return BUECKT, 0
        if t < 10:
            return GREIFT, 0
        if t < 13:
            return HOLT, 0
        if t < 16:
            return AUSHOLEN, 0
        if t < 20:
            return WURF, 0
        return STEHT, 0
    if f < SCHRECK_AB:
        return STAUNT, 0
    if f < RUHE:                                                     # weicht drei Schritte zurück
        weg = min(3, max(0, (f - SCHRECK_AB - 1) // 3))
        return (SCHRECK_SCHRITT if weg < 3 and (f - SCHRECK_AB) % 3 == 1 and f > SCHRECK_AB + 1 else SCHRECK), weg
    if f < KRATZT_AB:
        return STEHT, 3
    if f < ZUCKT_AB:
        return KRATZT[(f // 4) % 2], 3
    if f < ZUCKT_AB + 2 or f >= GEHT_AB + 12:
        return STEHT, 3 if f < GEHT_AB else 0
    if f < GEHT_AB - 3:
        return ZUCKT, 3
    if f < GEHT_AB:
        return STEHT, 3
    t = f - GEHT_AB                                                  # zurück an den Haufen
    return (STEHT_SCHRITT if t % 4 < 2 else STEHT), 2 - t // 4


def lametta(bild, x, y, hell=None):
    """Ein Pixel Lametta: zwei Silbertöne im Wechsel der Bildspalten."""
    x = int(round(x))
    bild.setze(x, y, SILBER if (x % 2 if hell is None else hell) else SILBER_MATT)


def stube(bild, f):
    """Fenster links (draußen zwei langsame Flocken), eine Zeile Dielen."""
    bild.rechteck(2, 2, 9, 9, RAHMEN)
    bild.rechteck(3, 3, 7, 7, NACHT)
    for spalte, phase, takt in ((4, 0, 6), (8, 23, 8)):
        y = 3 + (f + phase) // takt % 11
        if y <= 9:
            bild.setze(spalte, y, FLOCKE)
    bild.rechteck(6, 3, 1, 7, RAHMEN)
    bild.rechteck(3, 6, 7, 1, RAHMEN)
    bild.rechteck(1, 11, 11, 1, SIMS)
    bild.rechteck(0, 15, B, 1, DIELE)


def baum(bild, f, haengt):
    n = neigung(f)
    bild.rechteck(CX - 1, 14, 3, 1, STAMM)
    for dx, y in BAUM:
        bild.setze(CX + dx + versatz(y, n), y, TANNE)
    for dx, y, farbe in KUGELN:
        bild.setze(CX + dx + versatz(y, n), y, farbe)
    for dx, y in haengt:
        lametta(bild, CX + dx + versatz(y, n), y)
    if len(haengt) >= 24:                                             # Glitzern: wenige Lichter, alle drei Bilder neu
        z = random.Random(f // 3)
        for dx, y in z.sample(sorted(haengt), len(haengt) // 24):
            bild.setze(CX + dx + versatz(y, n), y, WEISS)
    bild.setze(CX + versatz(0, n), 0, GELB)                          # Spitze
    bild.rechteck(CX - 1 + versatz(1, n), 1, 3, 1, GELB)


def rutschen(bild, f):
    """Das Lametta rutscht als Ganzes vom geneigten Baum, staut sich am Boden und läuft im Haufen
    zusammen."""
    t = f - RUTSCH
    if not 0 <= t < len(WEG):
        return
    d = WEG[t]
    mitte = HX + 3.5
    for dx, y in sorted(am_baum(RUTSCH - 1)):
        x = CX + dx + versatz(y, 7)
        lametta(bild, x + (mitte - x) * (d / 14) ** 1.3, min(14, y + d), dx % 2)


def haufen(bild, f):
    stufe = haufen_stufe(f)
    for i, h in enumerate(HAUFEN[stufe]):
        bild.rechteck(HX + i, 15 - h, 1, h, SILBER)
    if stufe >= 3:                                                   # ein Glanzlicht wandert langsam
        bild.setze(HX + 2 + f // 8 % 4, 15 - HAUFEN[stufe][3], WEISS)


def bueschel(bild, f):
    """Das geworfene Büschel fliegt im Bogen von Opas Hand zu seinem Ziel am Baum."""
    if f >= FERTIG:
        return
    i, t = divmod(f, ZYKLUS)
    if t < 16:
        return
    a = (t - 15) / 9
    zx, zy = ZIELE[i]
    x0, y0 = OX + 2, OY + 1
    x1 = CX + zx + versatz(zy, neigung(f))
    x = round(x0 + (x1 - x0) * a)
    y = round(y0 + (zy - y0) * a - 3 * 4 * a * (1 - a))
    bild.rechteck(x, y, 2, 2, SILBER)
    bild.setze(x, y, WEISS)
    bild.setze(x + 2, y + 1, SILBER_MATT)                            # ein Faden flattert hinterher


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        stube(bild, f)
        baum(bild, f, am_baum(f))
        haufen(bild, f)
        rutschen(bild, f)
        figur, weg = opa(f)
        bild.figur(OX + weg, OY, figur, OPA_FARBEN)
        bueschel(bild, f)
        liste.append(bild)
    return liste
