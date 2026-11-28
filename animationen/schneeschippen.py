"""Schneeschippen: Opa (Hut, weißer Bart) kommt mit der Schneeschaufel aus dem Haus und schippt den
Weg frei – schieben, heben, werfen; jeder Wurf fliegt im Bogen auf den Schneeberg am rechten Rand,
der dabei wächst. Kaum ist er fertig und stützt sich schnaufend auf die Schaufel, flitzt der Enkel
heraus, klopft aus dem buckligen Berg eine Rutsche (die Bahn wird blank wie Eis), klettert hinauf
und saust hinunter. Opa kratzt sich am Hut – und kriecht dann selbst mit der Schaufel den Berg
hinauf, setzt sich auf das Schaufelblatt, zögert und rutscht: so schwungvoll, dass ihm der Hut
davonfliegt und er über den ganzen Weg zurück bis ins Haus schießt (Rums: das Haus macht einen
Satz, das Licht flackert, der Schnee rutscht vom Dach vor die Tür). Hinter ihm sackt die Rutsche
zusammen, es fängt an zu schneien; der Enkel setzt Opas Hut auf und trägt ihn heim, der Weg schneit
wieder zu – und Opa kommt mit der Schaufel heraus und fängt von vorn an. Kein Text – 255 Bilder.

0–88     Opa schippt in acht Zügen von der Haustür bis zum Schneeberg
78–100   der Enkel läuft heraus; Opa geht ein Stück zurück und stützt sich auf die Schaufel
100–120  der Enkel klopft den Berg zur Rutsche; 120–146 klettert er hinauf und rutscht
154–195  Opa geht hin, kriecht hinauf und setzt sich auf die Schaufel
195–216  Opa rutscht bis ins Haus (208 fliegt ihm der Hut davon); die Rutsche sackt zusammen (201–225)
216–222  Rums: Fenster flackert, der Schnee rutscht vom Dach vor die Tür
204–20   es schneit, der Weg schneit zu (230, 240, 249); der Enkel holt den Hut und geht hinein (222–248)

Die Runde schließt ohne Sprung: Am Ende liegt der Schnee wieder glatt auf Weg und Dach, die Tür
steht offen, und die letzten Flocken fallen über die Naht hinweg in die ersten Bilder der nächsten
Runde; die Sterne funkeln im Takt von 51 und 85 Bildern (Teiler von 255).

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum Himmel, Weg und Schneedecke als waagerechte Bänder (gleiche
Spalten), die Rutsche in Stufen von je zwei gleichen Spalten, das Haus eine glatte Wand mit einem
Fenster, eine schlanke Laterne, Figuren drei Spalten breit, drei Sterne, höchstens ein Dutzend
einzelne Flocken und nur am Schluss.
"""
import math

from basis import B, DUNKELROT, GELB, HAUT, NACHTBLAU, ORANGE, ROT, WEISS, Bild, dimmen

NAME = "schneeschippen"
TITEL = "Opa schippt Schnee und rutscht selbst"

KANTE = (215, 225, 250)                        # Oberkante des Schnees
KOERPER = (90, 102, 155)                       # Schnee darunter, gedämpft (große Fläche)
EIS = (0, 190, 255)                            # blanke Rutschbahn
PFAD = (70, 70, 78)                            # freigeschippter Weg (Platten)
FUGE = (35, 35, 40)                            # … alle vier Spalten eine Fuge
LAMPE = (255, 200, 70)
MAST = (60, 60, 72)
LATERNE_X = 22
WAND = (49, 19, 0)                             # Holzhaus, dunkel gehalten (sonst leuchtet es orange)
FENSTER = (255, 190, 40)
FENSTER_AUS = (90, 55, 0)
TUER_ZU = (0, 70, 25)
TUER_AUF = (255, 170, 60)
STIEL = (150, 130, 90)
BLATT = ORANGE
STERN = (255, 240, 200)
STERNE = [(15, 1, 0, 51), (31, 3, 20, 85), (46, 0, 37, 51)]         # x, y, Phase, Periode (teilen 255)

OPA_F = {"t": (0, 150, 40), "h": HAUT, "a": (50, 25, 10), "w": WEISS, "j": (0, 110, 255),
         "b": (90, 90, 100), "g": HAUT, "o": BLATT, "s": STIEL}
ENKEL_F = {"p": WEISS, "m": ROT, "h": HAUT, "a": (50, 25, 10), "j": GELB, "b": (0, 190, 70), "g": ROT,
           "t": OPA_F["t"]}

HAUS_B = 8                                     # Haus in den Spalten 0–7, die Tür an seiner rechten Kante
DACH_BIS = 10                                  # Dachüberstand bis Spalte 9
BERG_AB = 44                                   # ab hier liegt der Schneeberg
FUSS = 14                                      # unterste Zeile der Figuren auf dem Weg (Weg = Zeile 15)

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
ZYKLUS = 11                                    # ein Zug: 4 schieben, 3 heben, 2 werfen, 2 absetzen
FRONT_VOR = [8, 13, 17, 22, 26, 31, 35, 40, 44]                      # Schneekante vor jedem Zug
SCHIPP_ENDE = 8 * ZYKLUS                       # 88
FLUG = 7                                       # so lange fliegt ein Wurf
OPA_RAST_X, OPA_RAST = 26, 98                  # dort stützt er sich auf die Schaufel
ENKEL_RAUS, ENKEL_BAUT, ENKEL_STEIGT, ENKEL_OBEN, ENKEL_RUTSCHT = 78, 100, 120, 130, 133
BAHN_FERTIG = 119
ENKEL_JUBELT, ENKEL_PLATZ, ENKEL_PLATZ_X = 146, 156, 18             # danach macht er Opa Platz
OPA_LOS, OPA_KRIECHT, OPA_OBEN, OPA_RUTSCHT = 154, 169, 187, 195
OPA_TEMPO = 3.0                                # Spalten je Bild über den Weg
KOLLAPS = 201                                  # die Rutsche sackt in acht Stufen zusammen
HUT_AB = OPA_RUTSCHT + 13                      # 208: der Fahrtwind nimmt Opas Hut mit
HUT_X = 24                                     # dort bleibt er liegen (neben der Laterne)
# der Hut steigt, trudelt und fällt: (Spalte, oberste Zeile) je Bild ab HUT_AB
HUT_BAHN = [(27, 6), (27, 5), (27, 4), (26, 4), (26, 5), (25, 6), (25, 8), (24, 9), (24, 11), (24, 12), (24, 13)]
RUMS = 216
ENKEL_HOLT, ENKEL_HAT_HUT, ENKEL_HEIM = 222, 228, 230                # holt den Hut, setzt ihn auf, geht heim
FLOCKEN_AB = 204
DECKE = (230, 240, 249)                        # der Weg schneit zu: Zeile 15, 14, 13

# ── Figuren (Blick nach rechts) ────────────────────────────────────
OPA_OBEN_ZEILEN = [".ttt.", "ttttt", ".hha.", ".www.", ".jjj.", ".jjj.", ".jjj."]
OPA_GEBEUGT = ["..ttt.", ".ttttt", "..hha.", "..www.", ".jjj..", ".jjj..", ".jjj.."]   # schiebt: Kopf voraus
OPA_BEINE = [[".bbb.", ".b.b.", ".b.b."], [".bbb.", ".bbb.", "..b.."]]
OPA_KRIECHEN = [[".....ttt.", "....ttttt", ".jjjjhha.", "bjjjjwww.", "b.b..j..."],
                [".....ttt.", "....ttttt", ".jjjjhha.", "bjjjjwww.", ".bb...j.."]]
# auf dem Schaufelblatt sitzend: o Blatt, s Stiel (ragt vorn zwischen den Beinen hoch), g Hand
OPA_SITZT = [[".ttt....", "ttttt...", ".hha....", ".www....", ".jjjg..s", ".jjjbbs.", "ooooos.."],
             [".ttt.g..", "ttttj...", ".hha....", ".www....", ".jjj...s", ".jjjbbs.", "ooooos.."]]   # juhu
OHNE_HUT = [["........", ".www...."], [".....g..", ".wwwj..."]]      # der Hut ist weg: weißes Haar
HUT = [".ttt.", "ttttt"]

ENKEL_OBEN_ZEILEN = [".p.", "mmm", "mmm", "hha", "jjj", "jjj"]
ENKEL_BEINE = [["bbb", "b.b"], ["bbb", ".b."]]
ENKEL_KLOPFT = [[".p...", "mmm.g", "mmmg.", "hha..", "jjj..", "jjj..", "bbb..", "b.b.."],     # holt aus
                [".p...", "mmm..", "mmm..", "hha..", "jjjgg", "jjj..", "bbb..", "b.b.."]]     # klopft fest
ENKEL_JUBEL = [["..p..", "gmmmg", ".mmm.", ".hha.", ".jjj.", ".jjj.", ".bbb.", ".b.b."],
               ["..p..", ".mmm.", ".mmm.", ".hha.", "gjjjg", ".jjj.", ".bbb.", ".b.b."]]
ENKEL_MIT_HUT = [".ttt.", "ttttt", ".mmm.", ".hha.", ".jjj.", ".jjj."]         # trägt Opas Hut heim
ENKEL_SITZT = [[".p....", "mmm...", "mmm...", "hha...", "jjjg..", "jjbbb."],
               [".p....", "mmm...", "mmm.g.", "hha...", "jjj...", "jjbbb."]]


# ── Schnee: Kante, Berg, Rutsche ───────────────────────────────────
def front(f):
    """Erste noch verschneite Spalte des Wegs."""
    if f >= SCHIPP_ENDE:
        return BERG_AB
    c, u = divmod(f, ZYKLUS)
    return FRONT_VOR[c] + round((FRONT_VOR[c + 1] - FRONT_VOR[c]) * min(u + 1, 4) / 4)


def wuerfe(f):
    """So viele Würfe sind schon auf dem Berg gelandet."""
    return sum(1 for c in range(8) if f >= c * ZYKLUS + 7 + FLUG)


HAUFEN = [(0, 64), (1, 60), (2, 58), (3, 57), (3, 54), (4, 54), (5, 53), (5, 51), (6, 50)]
DELLEN = (52, 53, 57, 60, 61)                  # der aufgeworfene Berg ist oben bucklig


def haufen_h(stufe, x):
    """Höhe des aufgeworfenen Bergs über der Schneedecke: vorn steil, wächst nach links und oben."""
    hoch, platt = HAUFEN[stufe]
    h = max(0, min(hoch, x - (platt - hoch) + 1))
    return h - 1 if h == hoch and hoch >= 2 and x in DELLEN else h


def rutsche_h(x):
    """Fertige Rutsche: alle zwei Spalten eine Stufe, oben eine Plattform."""
    return max(0, min(6, (x - BERG_AB) // 2 + 1))


def berg_h(f, x):
    if f < ENKEL_BAUT:
        return haufen_h(wuerfe(f), x)
    if f < BAHN_FERTIG:                                              # der Enkel klopft die Rutsche zurecht
        j = min(4, (f - ENKEL_BAUT) // 4)
        return int(haufen_h(8, x) + (rutsche_h(x) - haufen_h(8, x)) * j / 4 + 0.5)
    c = max(0, min(8, (f - KOLLAPS) // 3))                           # … und hinter Opa sackt sie zusammen
    return int(rutsche_h(x) * (1 - c / 8) + 0.5)


def zunge(f, x):
    """Schnee der zusammengesackten Rutsche läuft auf den Weg: Dicke 0–2."""
    if x < 32 or f < KOLLAPS:
        return 0
    c = min(8, (f - KOLLAPS) // 3)
    return max(0, min(2 if x >= 38 else 1, (c - (43 - x) // 4) // 2))


def oben(f, x):
    """Oberste Schneezeile der Spalte (16 = keine, der Weg liegt frei)."""
    if x >= BERG_AB:
        return 13 - berg_h(f, x)
    o = 13 if x >= front(f) else 16
    o = min(o, 16 - zunge(f, x))
    if f >= RUMS + 6 and 8 <= x <= 11:                               # der Schnee vom Dach liegt vor der Tür
        o = min(o, 14)
    for k, ab in enumerate(DECKE):                                   # es schneit zu
        if f >= ab:
            o = min(o, 15 - k)
    return o


# ── Opa ────────────────────────────────────────────────────────────
def schaufel(bild, x, pose, rechts=True):
    """Schaufel und Arm zum stehenden Opa (linke Spalte x)."""
    def p(dx, y, farbe):
        bild.setze(x + dx if rechts else x + 4 - dx, y, farbe)

    jacke = OPA_F["j"]
    if pose == "tief":                                               # schiebt
        p(4, 10, jacke)
        p(5, 11, STIEL), p(6, 12, STIEL)
        for dx in (7, 8):
            p(dx, 13, BLATT), p(dx, 14, BLATT)
    elif pose in ("heben1", "heben2", "leer"):
        y = 12 if pose == "heben1" else 10
        p(4, 10, jacke)
        p(5, y if pose != "heben1" else 11, STIEL)
        for dx in (6, 7):
            p(dx, y, BLATT)
            if pose != "leer":
                p(dx, y - 1, KANTE), p(dx, y - 2, KANTE)
    elif pose == "wurf":
        p(4, 8, jacke)
        p(5, 7, STIEL), p(5, 6, STIEL)
        for dx in (6, 7):
            p(dx, 5, BLATT), p(dx, 4, BLATT)
    elif pose == "ruht":                                             # stützt sich auf
        p(4, 9, jacke)
        for y in range(8, 13):
            p(5, y, STIEL)
        for dx in (5, 6):
            p(dx, 13, BLATT), p(dx, 14, BLATT)
    elif pose == "traegt":                                           # Blatt nach oben vor sich
        p(4, 10, jacke)
        for y in range(6, 12):
            p(5, y, STIEL)
        for dx in (5, 6):
            p(dx, 4, BLATT), p(dx, 5, BLATT)


def opa_steht(bild, x, pose, rechts=True, schritt=0, gebeugt=False):
    oben_zeilen = OPA_GEBEUGT if gebeugt else OPA_OBEN_ZEILEN
    bild.figur(x, 5, oben_zeilen + OPA_BEINE[schritt], OPA_F, spiegeln=not rechts)
    schaufel(bild, x, pose, rechts)


def rutsch_x(t, start, anlauf, tempo, bremse=0.0):
    """Sitzmitte beim Rutschen: `anlauf` Bilder schneller werdend die Rampe hinunter bis BERG_AB,
    dann mit `tempo` über den Weg (mit `bremse` langsamer werdend bis zum Halt)."""
    if t <= anlauf:
        return start - (start - BERG_AB) * (t / anlauf) ** 1.8
    u = t - anlauf
    if bremse:
        u = min(u, tempo / bremse)
    return BERG_AB - (tempo * u - bremse * u * u / 2)


def sitz_zeile(x):
    """Zeile, auf der ein Rutschender in Spalte x sitzt (heile Rutsche)."""
    return 12 - rutsche_h(int(round(x))) if x >= BERG_AB else FUSS


def auf_berg(bild, f, x0, zeilen, farben):
    """Zeichnet die Figur so, dass jede Spalte auf dem Schnee aufsitzt (folgt der Rampe)."""
    for dx in range(len(zeilen[0])):
        x = x0 + dx
        boden = 13 - berg_h(f, x) if x >= BERG_AB else 15
        for dy, zeile in enumerate(zeilen):
            if zeile[dx] != ".":
                bild.setze(x, boden - len(zeilen) + dy, farben[zeile[dx]])


def opa(bild, f):
    if f < SCHIPP_ENDE:                                              # schippt
        c, u = divmod(f, ZYKLUS)
        x = front(f) - 9
        if u < 4:
            opa_steht(bild, x, "tief", schritt=u % 2, gebeugt=True)
            for k in range(u):                                       # der Schnee türmt sich vor dem Blatt
                bild.setze(x + 9 + k // 2, 12 - k % 2, KANTE)
        elif u < 7:
            opa_steht(bild, x, "heben1" if u == 4 else "heben2")
        elif u < 9:
            opa_steht(bild, x, "wurf")
        else:
            opa_steht(bild, x, "leer" if u == 9 else "tief")
    elif f < OPA_RAST:                                               # geht ein Stück zurück
        x = round(35 + (OPA_RAST_X - 35) * (f - SCHIPP_ENDE) / (OPA_RAST - SCHIPP_ENDE))
        opa_steht(bild, x, "traegt", rechts=False, schritt=(f // 2) % 2)
    elif f < OPA_LOS:                                                # stützt sich auf die Schaufel
        opa_steht(bild, OPA_RAST_X, "ruht")
        u = f - OPA_RAST
        if 4 <= u < 12:                                              # wischt sich die Stirn
            bild.setze(OPA_RAST_X + 4, 8, OPA_F["j"])
            bild.setze(OPA_RAST_X + 4 - (u // 2) % 2, 7, HAUT)
        elif f >= ENKEL_JUBELT + 1:                                  # „Soll ich auch?“ – kratzt sich am Hut
            bild.setze(OPA_RAST_X + 4, 7, OPA_F["j"])
            bild.setze(OPA_RAST_X + 4 - (f // 2) % 2, 6 - (f // 2) % 2, HAUT)
        elif u % 16 < 5 and u > 12:                                  # schnauft: Atemwolke
            bild.setze(OPA_RAST_X + 5 + (u % 16) // 2, 7 - (u % 16) // 3, dimmen(WEISS, 0.45))
    elif f < OPA_KRIECHT:                                            # geht zur Rutsche
        x = round(OPA_RAST_X + (40 - OPA_RAST_X) * (f - OPA_LOS) / (OPA_KRIECHT - OPA_LOS))
        opa_steht(bild, x, "traegt", schritt=(f // 2) % 2)
    elif f < OPA_OBEN:                                               # kriecht hinauf, die Schaufel voraus
        x = round(39 + (53 - 39) * (f - OPA_KRIECHT) / (OPA_OBEN - OPA_KRIECHT))
        auf_berg(bild, f, x, OPA_KRIECHEN[(f // 3) % 2], OPA_F)
        for k in range(4):
            sx = x + 9 + k
            if sx < B:
                bild.setze(sx, 12 - berg_h(f, sx), STIEL if k < 2 else BLATT)
    elif f < OPA_RUTSCHT:                                            # setzt sich auf die Schaufel, zögert
        if f < OPA_OBEN + 3:                                         # sitzt noch falsch herum
            bild.figur(54, 0, OPA_SITZT[0], OPA_F)
        else:
            wackelt = 1 if f >= OPA_OBEN + 4 and (f // 2) % 2 else 0
            bild.figur(53 - wackelt, 0, OPA_SITZT[0], OPA_F, spiegeln=True)
    else:                                                            # rutscht bis ins Haus
        t = f - OPA_RUTSCHT
        mitte = rutsch_x(t, 58, 8, OPA_TEMPO)
        x = round(mitte) - 5
        if x > -9:
            y = sitz_zeile(mitte)
            arm = 1 if t > 3 and (f // 2) % 2 else 0
            zeilen = OPA_SITZT[arm] if f < HUT_AB else OHNE_HUT[arm] + OPA_SITZT[arm][2:]
            bild.figur(x, y - 6, zeilen, OPA_F, spiegeln=True)
            if t > 4:                                                # Schnee stäubt hinter ihm
                for k in range(2):
                    bild.setze(x + 9 + k * 2 + f % 2, y - (k + f) % 3, dimmen(WEISS, 0.9 - k * 0.3))


# ── Enkel ──────────────────────────────────────────────────────────
def enkel(bild, f):
    def steht(x, schritt=0, rechts=True, unten=FUSS):
        bild.figur(x, unten - 7, ENKEL_OBEN_ZEILEN + ENKEL_BEINE[schritt], ENKEL_F, spiegeln=not rechts)

    if f < ENKEL_RAUS or f >= ENKEL_HEIM + 22:
        return
    if f < ENKEL_BAUT:                                               # läuft heraus zum Berg
        x = round(6 + (41 - 6) * (f - ENKEL_RAUS) / (ENKEL_BAUT - ENKEL_RAUS))
        steht(x, (f // 2) % 2)
    elif f < ENKEL_STEIGT:                                           # klopft die Rutsche zurecht
        bild.figur(41, FUSS - 7, ENKEL_KLOPFT[(f // 2) % 2], ENKEL_F)
        if (f // 2) % 2:                                             # Schnee stäubt beim Klopfen
            bild.setze(47, 11 - berg_h(f, 47) - f % 2, dimmen(WEISS, 0.6))
    elif f < ENKEL_OBEN:                                             # klettert hinauf
        x = round(41 + (55 - 41) * (f - ENKEL_STEIGT) / (ENKEL_OBEN - ENKEL_STEIGT))
        steht(x, (f // 2) % 2, unten=12 - berg_h(f, x + 1))
    elif f < ENKEL_RUTSCHT:                                          # oben: Arme hoch
        bild.figur(54, 6 - 7, ENKEL_JUBEL[0], ENKEL_F, spiegeln=True)
    elif f < ENKEL_JUBELT:                                           # rutscht
        t = f - ENKEL_RUTSCHT
        mitte = rutsch_x(t, 56, 7, 2.9, 0.53)
        bild.figur(round(mitte) - 4, sitz_zeile(mitte) - 5, ENKEL_SITZT[(f // 2) % 2], ENKEL_F, spiegeln=True)
    elif f < ENKEL_PLATZ:                                            # jubelt und hüpft
        hupf = 1 if (f // 3) % 2 else 0
        bild.figur(33, FUSS - 7 - hupf, ENKEL_JUBEL[hupf], ENKEL_F)
    elif f < ENKEL_PLATZ + 12:                                       # macht Opa Platz
        x = round(34 + (ENKEL_PLATZ_X - 34) * (f - ENKEL_PLATZ) / 12)
        steht(x, (f // 2) % 2, rechts=False)
    elif f < ENKEL_HOLT:                                             # schaut zu, winkt, hüpft
        winkt = OPA_OBEN <= f < OPA_RUTSCHT and (f // 2) % 2
        u = f - HUT_AB                                               # Opa rauscht vorbei: Sprung
        hupf = (2, 3, 3, 3, 2, 1)[u] if 0 <= u < 6 else (1 if f >= RUMS and (f // 2) % 2 else 0)
        if winkt or hupf:
            bild.figur(ENKEL_PLATZ_X - 1, FUSS - 7 - hupf, ENKEL_JUBEL[0 if hupf else (f // 4) % 2], ENKEL_F)
        else:
            steht(ENKEL_PLATZ_X)
    elif f < ENKEL_HAT_HUT:                                          # läuft zu Opas Hut
        x = round(ENKEL_PLATZ_X + (HUT_X + 1 - ENKEL_PLATZ_X) * (f - ENKEL_HOLT) / (ENKEL_HAT_HUT - 1 - ENKEL_HOLT))
        steht(min(x, HUT_X + 1), (f // 2) % 2)
    else:                                                            # setzt ihn auf und geht ins Haus
        x = round(HUT_X - max(0, f - ENKEL_HEIM) * 1.1)
        beine = ["." + z + "." for z in ENKEL_BEINE[(f // 2) % 2 if f >= ENKEL_HEIM else 0]]
        bild.figur(x, FUSS - 7, ENKEL_MIT_HUT + beine, ENKEL_F, spiegeln=True)


# ── Haus ───────────────────────────────────────────────────────────
def haus(bild, f):
    hupf = 1 if f in (RUMS, RUMS + 1) else 0                         # Rums: das Haus macht einen Satz
    bild.rechteck(0, 3 - hupf, HAUS_B, 13, WAND)
    bild.rechteck(0, 2 - hupf, DACH_BIS, 1, DUNKELROT)
    flackert = RUMS <= f < RUMS + 6 and f % 2 == 0
    bild.rechteck(2, 6 - hupf, 3, 3, FENSTER_AUS if flackert else FENSTER)
    auf = (ENKEL_RAUS - 2 <= f < ENKEL_RAUS + 4 or RUMS - 3 <= f < RUMS + 3
           or f >= ENKEL_HEIM + 12 or f < 5)                         # bleibt offen, bis Opa wieder draußen ist
    bild.rechteck(HAUS_B - 1, 6 - hupf, 1, 9, TUER_AUF if auf else TUER_ZU)
    # Schnee auf dem Dach: rutscht beim Rums herunter und schneit später wieder auf
    t = f - (RUMS + 1)
    if t < 0 or f >= DECKE[2]:
        bild.rechteck(0, 1 - hupf, DACH_BIS, 1, KANTE)
    elif f >= DECKE[1]:
        bild.rechteck(0, 1, DACH_BIS, 1, KOERPER)
    elif t < 3:
        bild.rechteck(3 * t + 3, 1 - hupf, DACH_BIS - 3 * t - 3, 1, KANTE)
    if -1 <= t < 2:                                                  # Rums: Sterne an der Tür
        for k, (dx, y) in enumerate(((1, 9), (3, 6), (2, 12))):
            bild.setze(HAUS_B + dx + t + 1, y - (t + 1) * (k % 2), GELB)
    if 1 <= t < 5:                                                   # der Klumpen fällt vor die Tür
        bild.rechteck(DACH_BIS - 2, 3 * t, 4, 2, KANTE)


# Flocken: Spalte, Start (Bilder nach FLOCKEN_AB). Jede fällt einmal, alle zwei Bilder eine Zeile;
# die letzten landen erst in der nächsten Runde (über die Naht hinweg).
FLOCKEN = [(37, 0), (16, 3), (52, 6), (27, 9), (44, 13), (12, 16), (59, 19), (33, 22), (19, 26),
           (48, 29), (40, 33), (14, 36), (56, 39), (29, 42)]


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.rechteck(LATERNE_X, 6, 1, 9, MAST)                         # Laterne am Weg
        bild.rechteck(LATERNE_X - 1, 4, 3, 2, LAMPE)
        # Würfe fliegen im Bogen auf den Berg
        for c in range(8):
            t = f - (c * ZYKLUS + 7)
            if 0 <= t < FLUG:
                p = (t + 1) / FLUG
                x0, y0 = FRONT_VOR[c + 1] - 9 + 7, 3
                x1 = 57 - c
                y1 = 12 - haufen_h(c, x1)
                hoch = 3 + (x1 - x0) / 8
                x = round(x0 + (x1 - x0) * p)
                y = round(y0 + (y1 - y0) * p - hoch * 4 * p * (1 - p))
                bild.rechteck(x, y, 2, 2, KANTE)
            elif FLUG <= t < FLUG + 2:                               # gelandet: es stäubt
                x1 = 57 - c
                y1 = 11 - haufen_h(c + 1, x1) - (t - FLUG)
                bild.setze(x1 - 2 - (t - FLUG), y1, dimmen(WEISS, 0.5))
                bild.setze(x1 + 2 + (t - FLUG), y1, dimmen(WEISS, 0.5))
        # Schnee und Weg
        bahn = BAHN_FERTIG <= f < KOLLAPS
        for x in range(HAUS_B, B):
            o = oben(f, x)
            if o > 15:
                bild.setze(x, 15, FUGE if x % 4 == 3 else PFAD)
                continue
            glanz = bahn and (53 - x) // 2 == f - BAHN_FERTIG        # ein Glanz läuft die neue Bahn hinunter
            bild.setze(x, o, (WEISS if glanz else EIS) if bahn and BERG_AB <= x < 54 else KANTE)
            for y in range(o + 1, 16):
                bild.setze(x, y, KOERPER)
        opa(bild, f)
        if HUT_AB <= f < ENKEL_HAT_HUT:                              # Opas Hut trudelt neben die Laterne
            hx, hy = HUT_BAHN[min(f - HUT_AB, len(HUT_BAHN) - 1)]
            bild.figur(hx, hy, HUT, OPA_F)
        enkel(bild, f)
        # ein paar Flocken, nur vor dem Himmel
        for x, spaet in FLOCKEN:
            t = (f - FLOCKEN_AB - spaet) % 255
            x += round(math.sin((t + spaet) / 5))
            if t < 30 and bild.hole(x, t // 2 - 1) == NACHTBLAU:
                bild.setze(x, t // 2 - 1, KANTE)
        haus(bild, f)
        liste.append(bild)
    return liste
