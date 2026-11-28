"""Sauna: Winternacht an der Saunahütte. Aus dem Ofenrohr zieht eine Dampffahne, das Fenster glüht.
Die Tür fliegt auf, eine Dampfwolke quillt heraus, und ein Saunagänger im roten Handtuch rennt
dampfend hinaus, geht in die Hocke und springt mit einem großen Satz in den Schneehaufen – eine
Schneewolke stiebt auf, Brocken fliegen. Erst ist nur die Mulde zu sehen, dann taucht er mit einer
Schneehaube auf dem Kopf wieder auf: hellblau gefroren, schlotternd, er rubbelt sich die Arme. Er
watet heraus, die Haube rutscht ihm vom Kopf, und er rennt bibbernd zurück in die Hütte. Tür zu,
Aufguss: Die Fenster leuchten hell, zwei dicke Dampfschwälle quellen aus dem Rohr. Kein Text –
255 Bilder.

0–14     die Hütte dampft still vor sich hin
14–24    die Tür geht auf (Licht fällt auf den Schnee), Dampf quillt heraus, er tritt in die Tür
24–47    rennt mit den Armen in der Luft hinaus, die Fußstapfen bleiben liegen; die Tür fällt zu
47–56    bleibt vor dem Haufen stehen, geht in die Hocke
56–69    großer Satz in den Haufen
67–90    die Schneewolke stiebt auf, hebt ab und verzieht sich; im Haufen bleibt eine Mulde
94–126   er taucht auf: Schneehaube, Kopf, Brust, dann bis zur Hüfte – hellblau, schlotternd
126–164  watet heraus und rennt bibbernd zurück; die Tür geht auf (155) und hinter ihm zu (168)
178–208  Aufguss (der Dampf verzieht sich bis 233)
212–236  der Haufen rutscht wieder zusammen, die Fußstapfen verwehen

Die Runde schließt ohne Sprung: Am Ende sind Haufen und Schnee wieder glatt, die Tür ist zu; die
Dampffahne aus dem Rohr läuft im Takt von 17 Bildern, Fenster und Sterne wechseln in Takten, die
255 teilen.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum eine Hüttenwand aus lauter gleichen Spalten (waagerechte Balken),
ein flaches Schneedach, das Ofenrohr in den Spalten des Guckfensters, der Mond über der Hütte (wo
ihn kein Dampf kreuzt), ein Haufen aus nur drei Stufen, drei Sterne, eine schlanke Tanne,
Fußstapfen in gleichmäßigem Dreierabstand und erst rechts vom Dampf, Dampf und Schneewolke
einfarbig in deutlichen Stufen.

Braun-Regel (Matrix 25.11.2026): Braun leuchtet auf den LEDs orange, darum ist das Hüttenholz sehr
dunkel (Helligkeitsstufe 4, 6 und 9 von 31) und steht mit hellem Schneedach vor dem Nachthimmel.
Die Haut ist blass (HAUT), nach dem Schneebad hellblau.
"""
from basis import B, HAUT, NACHTBLAU, Bild, dimmen

NAME = "sauna"
TITEL = "Aus der Sauna in den Schnee"

KANTE = (215, 225, 250)                        # Schneeoberfläche, Dachschnee
BODEN = (90, 102, 150)                         # Schnee darunter, gedämpft
SPUR = (110, 122, 180)                         # Fußstapfen
SPUR_BLASS = (165, 176, 218)
SCHEIN = (255, 215, 140)                       # Licht aus der offenen Tür auf dem Schnee
WAND = (49, 19, 0)                             # Balken der Hütte
FUGE = (33, 11, 0)                             # … und die Fugen dazwischen
TUER = (70, 31, 4)
ROHR = (90, 90, 100)
EIS = (150, 205, 255)                          # Eiszapfen an den Dachecken
GLUT = (215, 130, 20)                          # Fenster und offene Tür: warmes Licht
GLUT_HELL = (255, 190, 50)
TUERLICHT = (175, 95, 10)                      # offene Tür: gedämpft, damit er sich davor abhebt
DAMPF = [(165, 170, 190), (100, 105, 125), (52, 56, 74)]             # hell, mittel, dünn
WOLKE = [(235, 240, 255), (150, 165, 215), (80, 92, 145), (45, 52, 95)]
STERN = (255, 240, 200)
STERNE = [(29, 3, 40, 85), (38, 1, 0, 51), (56, 2, 30, 85)]         # x, y, Phase, Periode (teilt 255)
MOND = (240, 230, 170)
TANNE = (0, 95, 35)
STAMM = (33, 18, 7)
HAAR = (225, 170, 0)
AUGE = (50, 25, 10)
TUCH = (235, 0, 20)                            # Handtuch um die Hüfte
KALT = (160, 190, 255)                         # Haut nach dem Schneebad
KALT_ARM = (95, 125, 225)                      # verschränkte Arme
ZITTER = (120, 220, 255)                       # Zitterstriche

FUSS = 13                                      # unterste Zeile der Figur; Schnee in Zeile 14 und 15
WAND_OBEN = 6
TUER_X, TUER_B = 13, 4                         # Türöffnung: Spalten 13–16
HUETTE_BIS = 19                                # rechte Wand
ROHR_X = 14                                    # Ofenrohr über der Tür: dieselben Spalten wie das Guckfenster

# Saunagänger, 7 breit, der Körper in den Spalten 2–4 (Blick nach rechts): o Haar, h Haut, a Auge,
# t Handtuch, c verschränkte Arme
STEHT = ["..ooo..", "..hha..", "..hhh..", "..hhh..", "..ttt..", "..ttt..", "..h.h..", "..h.h.."]
RAUS = [["h.ooo..", "h.hha..", ".hhhhh.", "..hhh.h", "..ttt..", "..ttt..", "..h.h..", ".h...h."],
        ["..ooo.h", "..hha.h", ".hhhhh.", "h.hhh..", "..ttt..", "..ttt..", "..hh...", "...hh.."]]
HOCKE = ["..ooo..", "..hha..", "hhhhh..", "..ttt..", "..ttt..", "..hhhh.", "..h.h.."]
SPRUNG = ["h.ooo.h", "h.hha.h", ".hhhhh.", "..hhh..", "..ttt..", "..ttt..", ".hh.hh.", "h.....h"]
JUBEL = ["h.ooo.h", "h.hha.h", ".hhhhh.", "..hhh..", "..ttt..", "..ttt..", "..h.h..", "..h.h.."]
BIBBER = [["..ooo..", "..hha..", "..hhh..", "..ccc..", "..ttt..", "..ttt..", "..h.h..", "..h.h.."],
          ["..ooo..", "..hha..", "..hhh..", "..ccc..", "..ttt..", "..ttt..", "..hh...", "...hh.."]]
REIBT = [BIBBER[0], BIBBER[0][:2] + ["..ccc..", "..hhh.."] + BIBBER[0][4:]]         # rubbelt sich die Arme
TANNE_FORM = ["..s..", "..g..", "..g..", ".ggg.", ".ggg.", ".ggg.", "ggggg", "ggggg", "ggggg", "..b.."]

# Schneehaufen: Höhe je Spalte ab HAUFEN_X
HAUFEN_X = 41
HAUFEN = [2, 2, 4, 4, 5, 5, 5, 5, 5, 5, 5, 4, 4, 2, 2]              # nur drei Stufen (billig)
KRATER = (45, 51)                              # hier landet er: Spalten von … bis
MITTE = 48                                     # Mitte des Haufens
X_SPRUNG, X_HAUFEN = 34, 45                    # linke Spalte der Figur beim Absprung und im Haufen
# Schneewolke: oberste Zeile je Spalte, von der Mitte nach außen (spiegelgleich), in drei Größen
WOLKE_FORM = [[6, 6, 7], [4, 4, 5, 5, 7], [3, 3, 4, 5, 4, 4, 6, 8]]
BROCKEN = [(-1.1, -1.3), (-0.6, -1.7), (0.5, -1.8), (1.0, -1.4), (-0.3, -2.0), (0.8, -1.0)]

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
AUF1, ZU1 = 14, 33                             # Tür auf und zu beim Hinausrennen
KOMMT, RENNT, HAELT = 16, 24, 47
HOCKT, SPRINGT, LANDET = 51, 56, 69
STIEBT = 67                                    # die Schneewolke
TAUCHT_AUF, STEHT_DA, ZURUECK = 94, 105, 126   # erst ist nur die Mulde zu sehen, dann die Schneehaube
ABGESCHUETTELT = ZURUECK + 6                   # hier fällt ihm die Schneehaube vom Kopf
AUF2, DRIN, ZU2 = 155, 164, 168                # ein Pixel je Bild zurück, Tür auf, hinein, Tür zu
AUFGUSS, AUFGUSS_ENDE = 178, 208
FUELLT = [212, 224, 236]                       # der Haufen rutscht in drei Stufen wieder zusammen
VERWEHT = [216, 232]                           # die Fußstapfen verblassen und verschwinden
SPUR_AB = 26                                   # Fußstapfen erst rechts vom Dampf (gleichmäßiges Muster ist billig)


def huette(bild, f):
    for y in range(WAND_OBEN, FUSS + 1):
        bild.rechteck(1, y, HUETTE_BIS, 1, WAND if (y - WAND_OBEN) % 2 == 0 else FUGE)
    bild.rechteck(0, WAND_OBEN - 1, HUETTE_BIS + 2, 1, KANTE)       # Schneedach, steht beidseits über
    bild.setze(0, WAND_OBEN, EIS)                                    # ein Eiszapfen an jeder Dachecke
    bild.setze(HUETTE_BIS + 1, WAND_OBEN, EIS)
    bild.rechteck(ROHR_X, WAND_OBEN - 3, 2, 2, ROHR)
    hell = AUFGUSS <= f < AUFGUSS_ENDE or f % 51 < 6
    bild.rechteck(4, 8, 3, 3, GLUT_HELL if hell else GLUT)
    if AUF1 <= f < ZU1 or AUF2 <= f < ZU2:
        bild.rechteck(TUER_X, WAND_OBEN, TUER_B, FUSS + 1 - WAND_OBEN, TUERLICHT)
        bild.rechteck(TUER_X + TUER_B, WAND_OBEN, 1, FUSS + 1 - WAND_OBEN, TUER)   # Türblatt von der Kante
    else:
        bild.rechteck(TUER_X, WAND_OBEN, TUER_B, FUSS + 1 - WAND_OBEN, TUER)
        bild.rechteck(TUER_X + 1, WAND_OBEN + 1, 2, 2, GLUT_HELL if hell else GLUT)   # Guckfenster


def mann_x(f):
    """Linke Spalte der Figur auf dem Rückweg."""
    return max(8, X_HAUFEN - (f - ZURUECK))


def haufen_hoehe(x, f):
    i = x - HAUFEN_X
    if not 0 <= i < len(HAUFEN):
        return 0
    h = HAUFEN[i]
    if f > STIEBT:                                                   # Mulde, flacher Rand, ausgetretene Gasse
        mulde = KRATER[0] <= x <= KRATER[1] or (f >= ZURUECK and KRATER[0] > x >= mann_x(f) + 2)
        h = min(h, (2 if mulde else 3) + sum(f >= t for t in FUELLT))
    return h


def mann(bild, x0, zeilen, kalt=False, links=False, tiefer=0, ab_x=0, haube=False, wackelt=0):
    """Zeichnet den Saunagänger mit den Füßen auf Zeile FUSS + tiefer; links = gespiegelt,
    ab_x = nur Spalten ab hier (er kommt hinter dem Türrahmen hervor), haube = Schnee auf dem Kopf,
    wackelt = Kopf und Brust um so viele Spalten versetzt (er schlottert im Laufen)."""
    farben = {"o": HAAR, "h": KALT if kalt else HAUT, "a": AUGE, "t": TUCH, "c": KALT_ARM, "w": KANTE}
    if haube:
        zeilen = ["..www.."] + zeilen
    oben = FUSS + tiefer - len(zeilen) + 1
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            x = x0 + (6 - dx if links else dx) + (wackelt if dy < len(zeilen) - 4 else 0)
            if c != "." and x >= ab_x and oben + dy <= FUSS:
                bild.setze(x, oben + dy, farben[c])


def dampf(bild, x, y, farbe):
    """Dampf deckt nur, was dunkler ist als er selbst (Schnee, Mond und Licht scheinen durch)."""
    alt = bild.hole(x, y)
    if alt is not None and max(alt) < max(farbe):
        bild.setze(x, y, farbe)


def ballen(bild, cx, cy, r, farbe):
    for y in range(int(cy - r - 1), int(cy + r + 2)):
        for x in range(int(cx - r - 1), int(cx + r + 2)):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r + r * 0.8:
                dampf(bild, x, y, farbe)


def rohrdampf(bild, f):
    """Aus dem Ofenrohr: alle 17 Bilder ein Wölkchen, das schräg nach rechts oben abzieht, breiter
    und dünner wird; beim Aufguss quellen dicke Ballen in kurzer Folge heraus."""
    for start in [s + d for s in range(-34, 255, 17) for d in (0, 8)]:
        a = f - start
        if not 0 <= a < 34:
            continue
        x = ROHR_X + a // 4
        if a < 6:
            form = (2, 1, 2, 0)                                      # Breite, Höhe, unterste Zeile, Stufe
        elif a < 17:
            form = (2, 2, 2, 0 if a < 11 else 1)
        elif a < 28:
            form = (3, 2, 1, 1 if a < 23 else 2)
        else:
            form = (3, 1, 0, 2)
        for dx in range(form[0]):
            for dy in range(form[1]):
                dampf(bild, x + dx, form[2] - dy, DAMPF[form[3]])
    for start in (AUFGUSS + 2, AUFGUSS + 15):
        schwall(bild, f - start, ROHR_X + 1.5, 2, 0.3, -0.03, True)


def schwall(bild, a, x0, y0, vx, vy, gross):
    """Ein Dampfschwall aus drei Ballen: quillt auf, zieht weg und wird in zwei Stufen dünner."""
    if not 0 <= a < (40 if gross else 28):
        return
    stufe = (0 if a < 12 else 1 if a < 26 else 2) if gross else (0 if a < 8 else 1 if a < 18 else 2)
    cx, cy = x0 + a * vx, y0 + a * vy
    r = 1.0 + min(1.8 if gross else 1.0, a * 0.15)
    for x, y, rr in [(cx, cy, r), (cx + r, cy - 0.8, r * 0.65), (cx - r * 0.9, cy + 0.6, r * 0.6)]:
        ballen(bild, round(x), round(y), rr, DAMPF[stufe])


def schneewolke(bild, f):
    """Beim Eintauchen stiebt eine buckelige Wolke aus dem Haufen, hebt ab, schrumpft und verzieht sich."""
    a = f - STIEBT
    if not 0 <= a < 23:
        return
    # Größe, Stufe, um so viele Zeilen gehoben, unterste Zeile
    if a < 11:
        form, stufe, hoch, unten = (0 if a < 2 else 1 if a < 5 else 2), (0 if a < 8 else 1), 0, 15
    elif a < 15:
        form, stufe, hoch, unten = 2, 2, 1, 8
    elif a < 19:
        form, stufe, hoch, unten = 1, 2, 3, 5
    else:
        form, stufe, hoch, unten = 0, 3, 5, 2
    tops = WOLKE_FORM[form]
    for dx in range(-len(tops) + 1, len(tops)):
        for y in range(tops[abs(dx)] - hoch, unten + 1):
            if bild.hole(MITTE + dx, y) == NACHTBLAU:
                bild.setze(MITTE + dx, y, WOLKE[stufe])
    if a < 20:                                                       # Schneebrocken fliegen weg
        for vx, vy in BROCKEN:
            px, py = MITTE + vx * a, 9 + vy * a + 0.11 * a * a
            if py < 14 - haufen_hoehe(round(px), f):
                bild.setze(px, py, WOLKE[0])


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        for x, y, phase, periode in STERNE:
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.rechteck(7, 1, 4, 2, MOND)                             # kleiner runder Mond
        bild.rechteck(8, 0, 2, 4, MOND)
        bild.figur(59, 4, TANNE_FORM, {"s": KANTE, "g": TANNE, "b": STAMM})
        huette(bild, f)
        offen = AUF1 <= f < ZU1 or AUF2 <= f < ZU2
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, BODEN)
        if offen:                                                    # Licht fällt aus der Tür
            bild.rechteck(TUER_X, 14, 9, 1, SCHEIN)

        # Fußstapfen: hinaus bis zum Absprung, zurück vom Haufen bis zur Tür
        if f < VERWEHT[1]:
            farbe = SPUR if f < VERWEHT[0] else SPUR_BLASS
            hin = 11 + min(f, HAELT) - RENNT + 3 if f >= RENNT else -1
            her = mann_x(f) + 3 if f >= ZURUECK else 99
            for x in range(SPUR_AB, HAUFEN_X):
                if (x % 3 == 0 and x < hin and x < X_SPRUNG + 4) or (x % 3 == 1 and x > her):
                    if bild.hole(x, 14) == KANTE:
                        bild.setze(x, 14, farbe)

        # der Saunagänger
        wisch = zittert = None
        if KOMMT <= f < RENNT:                                       # tritt in die Tür
            wisch = min(11, 8 + f - KOMMT)
            mann(bild, wisch, STEHT, ab_x=TUER_X)
        elif RENNT <= f < HAELT:                                     # rennt hinaus, Arme in der Luft
            wisch = 11 + f - RENNT
            mann(bild, wisch, RAUS[(f // 2) % 2], ab_x=TUER_X)
        elif HAELT <= f < HOCKT:                                     # hält vor dem Haufen
            wisch = X_SPRUNG
            mann(bild, X_SPRUNG, STEHT)
        elif HOCKT <= f < SPRINGT:
            mann(bild, X_SPRUNG, HOCKE)
        elif SPRINGT <= f < LANDET:                                  # großer Satz in den Haufen
            t = (f - SPRINGT) / (LANDET - SPRINGT)
            x = round(X_SPRUNG + (X_HAUFEN - X_SPRUNG) * t)
            mann(bild, x, SPRUNG if t < 0.55 else JUBEL, tiefer=-round(20 * t * (1 - t)))
        elif TAUCHT_AUF <= f < ZURUECK:                              # taucht blau gefroren wieder auf
            a = f - TAUCHT_AUF                                       # Haube, Kopf, Brust, bis zur Hüfte
            tiefer = 5 if a < 3 else 4 if a < 7 else 2 if f < STEHT_DA else 0
            mann(bild, X_HAUFEN + (f % 2 if a >= 3 else 0), REIBT[(f // 3) % 2], kalt=True,
                 links=f >= STEHT_DA + 10, tiefer=tiefer, haube=True)
            if f >= STEHT_DA:
                zittert = X_HAUFEN
        elif ZURUECK <= f < DRIN:                                    # rennt bibbernd zurück
            x = mann_x(f)
            mann(bild, x, BIBBER[(f // 2) % 2], kalt=True, links=True, wackelt=f % 2,
                 ab_x=TUER_X if x < 14 else 0, haube=f < ABGESCHUETTELT)
            a = f - ABGESCHUETTELT
            if 0 <= a < 5:                                           # die Schneehaube rutscht ihm vom Kopf
                bild.rechteck(mann_x(ABGESCHUETTELT) + 5, FUSS - 7 + 2 * a - (a > 3), 2, 1, KANTE)
            if x >= 16:
                zittert = x
        if wisch is not None:                                        # er dampft in der Kälte
            p = (f // 3) % 2
            dampf(bild, wisch + 2 + 2 * p, FUSS - 9, DAMPF[1])
            dampf(bild, wisch + 3, FUSS - 10 - p, DAMPF[2])

        # Schneehaufen (vor dem Mann: er steckt darin)
        for x in range(HAUFEN_X, HAUFEN_X + len(HAUFEN)):
            h = haufen_hoehe(x, f)
            bild.rechteck(x, 14 - h, 1, h + 1, BODEN)
            bild.setze(x, 14 - h, KANTE)

        if zittert is not None and (f // 2) % 2:                     # Zitterstriche neben den Schultern
            bild.setze(zittert, 8, ZITTER)
            bild.setze(zittert + 7, 8, ZITTER)

        schneewolke(bild, f)
        rohrdampf(bild, f)
        schwall(bild, f - AUF1, 16.5, 7, 0.28, -0.16, True)          # aus der offenen Tür
        schwall(bild, f - AUF2, 16.5, 7, 0.28, -0.16, False)
        liste.append(bild)
    return liste
