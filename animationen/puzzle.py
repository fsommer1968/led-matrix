"""Puzzle: Auf dem Tisch liegt ein großes, fast fertiges Puzzle (Winterbild mit Tanne, Haus und
Sonne) – mitten im Bild fehlt ein Teil, genau das mit der Sonne. Eine Hand tippt in die Lücke, zwei
andere tasten den Tisch ab. Rechts schläft die rote Katze. Die Hand stupst sie an: Die Katze wacht
auf, macht einen Buckel – darunter liegt das Teil – und trollt sich zur Seite. Die Hand holt das
Teil und setzt es ein, ein Glanz zieht über das Bild, drei Hände winken. Kaum sind sie weg, holt
sich die Katze das Teil wieder, trägt es an ihren Platz und legt sich darauf. Die Runde geht ohne
Sprung in sich über – 255 Bilder.

Sparsam gezeichnet: Tisch und Puzzle stehen still, die Arme sind gerade Streifen vom Rand (gleiche
Nachbarspalten oder -zeilen), nur die Katze ist aufwendig. Das Bild auf dem Puzzle besteht aus
Bändern und schmalen Dingen neben den Teilgrenzen (jede eigene Spalte kostet rund 16 Bytes je Bild);
die Teilgrenzen sind abgedunkelte gerade Linien, nur die Lücke und das lose Teil haben Nasen und
Kerben.
"""
from basis import HAUT, WEISS, Bild, dimmen, mischen

NAME = "puzzle"
TITEL = "Das letzte Puzzleteil"
MODELL = "Fable xhigh"

TISCH = (0, 34, 8)                             # dunkelgrüne Tischdecke
HIMMEL = (0, 60, 190)
SONNE = (255, 200, 0)
GIPFEL = (215, 225, 250)
HAUS = (215, 0, 0)
SCHNEE = (140, 150, 190)
TANNE = (0, 150, 30)
STAMM = (49, 19, 0)
AERMEL_L = (0, 220, 150)                       # Arm von links
AERMEL_O = (255, 0, 160)                       # Arm von oben
AERMEL_U = (150, 0, 255)                       # Arm von unten rechts
KATZE = {"o": (255, 96, 0), "s": (150, 40, 0), "w": (235, 235, 245), "e": (60, 255, 60),
         "d": (60, 16, 0)}

# ── Puzzle: 5 × 3 Teile zu 6 × 5 Pixeln ────────────────────────────
X0, Y0 = 7, 1
TB, TH, SP, ZL = 6, 5, 5, 3
FEHLT = (2, 1)                                 # das Teil in der Mitte
BODEN = 15                                     # unterste Zeile: Pfoten der Katze, loses Teil


def besitzer(u, v, nasen=True):
    """Zu welchem Teil ein Pixel gehört: das gerade Raster; mit nasen hat das fehlende Teil links
    und rechts eine Nase und oben und unten eine Kerbe (so sieht man Lücke und Teil als Puzzleform)."""
    c, r = u // TB, v // TH
    lu, lv = u % TB, v % TH
    if nasen and r == FEHLT[1]:
        if lv == 2 and ((c == FEHLT[0] - 1 and lu == TB - 1) or (c == FEHLT[0] + 1 and lu == 0)):
            return FEHLT
        if c == FEHLT[0] and lu in (2, 3) and lv in (0, TH - 1):
            return (c, r - 1 if lv == 0 else r + 1)
    return (c, r)


def motiv(u, v):
    """Das Bild auf dem Puzzle: blauer Himmel, Sonne in der Mitte, links eine schlanke Tanne, rechts ein
    rotes Haus mit Schnee auf dem Dach, unten Schnee."""
    if (v in (5, 9) and u in (14, 15)) or (6 <= v <= 8 and 13 <= u <= 16):
        return SONNE
    if v == 12 and u == 2:
        return STAMM
    if 3 <= v <= 11 and abs(u - 2) <= (0 if v <= 5 else 1):          # schlanke Tanne
        return TANNE
    if 24 <= u <= 28 and 8 <= v <= 12:                               # Haus mit hellem Fenster
        return SONNE if u == 26 and v in (10, 11) else HAUS
    if (v == 7 and 24 <= u <= 28) or (v == 6 and 25 <= u <= 27):     # Schnee auf dem Dach
        return GIPFEL
    return SCHNEE if v >= 10 else HIMMEL


def _puzzle_tafel(nasen):
    """Je Pixel: Teil, Farbe (an der rechten und unteren Teilkante abgedunkelt), Farbe ohne Kante."""
    tafel = {}
    for v in range(TH * ZL):
        for u in range(TB * SP):
            wer = besitzer(u, v, nasen)
            kante = ((u + 1 < TB * SP and besitzer(u + 1, v, nasen) != wer)
                     or (v + 1 < TH * ZL and besitzer(u, v + 1, nasen) != wer))
            farbe = motiv(u, v)
            tafel[u, v] = (wer, dimmen(farbe, 0.45) if kante else farbe, farbe)
    return tafel


LUECKIG = _puzzle_tafel(True)                  # solange das Teil fehlt: Lücke in Puzzleform
FERTIG = _puzzle_tafel(False)                  # fertiges Puzzle: gerades Raster (spart Speicher)
TEIL = [(u - FEHLT[0] * TB, v - FEHLT[1] * TH, farbe)
        for (u, v), (wer, _, farbe) in LUECKIG.items() if wer == FEHLT]
LUECKE_X, LUECKE_Y = X0 + FEHLT[0] * TB, Y0 + FEHLT[1] * TH          # 19, 6


def puzzle(bild, komplett, glanz=None):
    """Das Puzzle; glanz = linke Spalte eines hellen Streifens, der über das fertige Bild zieht."""
    for (u, v), (wer, farbe, _) in (FERTIG if komplett else LUECKIG).items():
        if wer == FEHLT and not komplett:
            continue
        if glanz is not None and glanz <= u < glanz + 2:
            farbe = mischen(farbe, WEISS, 0.6)
        bild.setze(X0 + u, Y0 + v, farbe)


def teil(bild, x, y, hell=False):
    for du, dv, farbe in TEIL:
        bild.setze(x + du, y + dv, mischen(farbe, WEISS, 0.5) if hell else farbe)


# ── Katze (17 breit, Blick nach rechts; unterste Zeile auf BODEN) ──
SCHLAEFT = ["...ooooooooo.....",
            "..ooooosoosoo....",
            ".oooooosoosoo...o",
            "soooooosoosoooooo",
            "soooooooooooododo",
            "ssoooooooooooowoo",
            ".sssssswooowwooo."]
LIEGT = ["............o...o",
         "...oooooooooooooo",
         "..ooooosoosooeoeo",
         ".oooooosoosooowoo",
         "soooooosoosooooo.",
         "soooooooooooooo..",
         "ssoooooooooooww..",
         ".sssssswooooooww."]
STEHT = [["s................",
          "s...........o...o",
          ".s..........ooooo",
          "..oooosoosoooeoeo",
          "..oooosoosoooowoo",
          "..oooosoosoo.ooo.",
          "..oooooooooo.....",
          "..oo......oo.....",
          "..oo......oo.....",
          "..ww......ww....."],
         ["s................",
          "s...........o...o",
          ".s..........ooooo",
          "..oooosoosoooeoeo",
          "..oooosoosoooowoo",
          "..oooosoosoo.ooo.",
          "..oooooooooo.....",
          "...oo....oo......",
          "...oo....oo......",
          "...ww....ww......"]]
BUCKEL = [".....ooooo.......",
          "s..ooosoosoo.....",
          "s.oooosoosooo...o",
          ".sooo......oooooo",
          "..oo.......ooeoeo",
          "..oo.......ooowoo",
          "..oo.......ooooo.",
          "..oo.......oo....",
          "..oo.......oo....",
          "..oo.......oo....",
          "..ww.......ww...."]
# sitzend, 8 breit, Blick nach links (zum Puzzle); zwei Fassungen für die Schwanzspitze
SITZT = [["o...o...", "ooooo...", "oeoeo...", "oowoo...", ".oooo...", ".wwooo..", ".wwoooo.",
          ".owooooo", ".owooooo", ".wwoosss"],
         ["o...o...", "ooooo...", "oeoeo...", "oowoo...", ".oooo...", ".wwooo..", ".wwoooo.",
          ".owooooo", ".owoooos", ".wwoooss"]]

CX_LIEGT, CX_SEITE, CX_PUZZLE, CX_ABLEGEN, SITZ_X = 38, 47, 23, 27, 56
TEIL_X, TEIL_Y = CX_LIEGT + 4, BODEN - 4       # das Teil unter der Katze: 42, 11

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
WACH, AUFSTEHEN, BUCKEL0, BUCKEL1, WEG0, WEG1 = 56, 64, 66, 80, 82, 100
GREIFEN, EINSETZEN, DRIN, JUBEL1, HAENDE_WEG = 111, 141, 143, 165, 171
KLAU0, HIN0, HIN1, RAUS, WENDE, AB0, AB1, HEIM0, HEIM1, SCHLAF = 170, 173, 209, 213, 217, 223, 227, 228, 241, 247


def weg(f, punkte):
    """Stückweise gerade Bahn durch (Bild, Wert)-Punkte, gerundet."""
    if f <= punkte[0][0]:
        return punkte[0][1]
    for (f0, a), (f1, b) in zip(punkte, punkte[1:]):
        if f <= f1:
            return round(a + (b - a) * (f - f0) / (f1 - f0))
    return punkte[-1][1]


def katze(bild, x, zeilen, rechts=True):
    bild.figur(x, BODEN - len(zeilen) + 1, zeilen, KATZE, spiegeln=not rechts)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(TISCH)
        komplett = DRIN <= f < RAUS
        glanz = (f - DRIN - 3) * 2 if DRIN + 3 <= f < DRIN + 19 else None
        puzzle(bild, komplett, glanz)

        # ── das lose Teil ──────────────────────────────────────────
        if GREIFEN <= f < DRIN:                                      # die Hand trägt es zur Lücke
            px = weg(f, [(GREIFEN + 3, TEIL_X), (EINSETZEN - 3, LUECKE_X)])
            py = weg(f, [(GREIFEN, TEIL_Y), (GREIFEN + 3, TEIL_Y - 3), (EINSETZEN - 3, LUECKE_Y - 1),
                         (EINSETZEN, LUECKE_Y - 1), (DRIN, LUECKE_Y)])
            teil(bild, px, py)
        elif RAUS <= f < WENDE:                                      # im Maul, Blick nach links
            px, py = CX_PUZZLE - 5, LUECKE_Y + 2
            teil(bild, px, py)
        elif WENDE <= f < AB1:                                       # im Maul nach rechts, dann fallen lassen
            cx = weg(f, [(WENDE, CX_PUZZLE), (AB0, CX_ABLEGEN)])
            px, py = cx + 15, weg(f, [(AB0, LUECKE_Y + 2), (AB1, TEIL_Y)])
            teil(bild, px, py)
        elif not komplett:
            px, py = TEIL_X, TEIL_Y
            teil(bild, px, py)
        if DRIN <= f < DRIN + 3:                                     # eingerastet: blitzt kurz auf
            teil(bild, LUECKE_X, LUECKE_Y, hell=True)

        # ── Katze ──────────────────────────────────────────────────
        schritt = (f // 3) % 2
        if f < WACH or f >= SCHLAF:                                  # schläft auf dem Teil, atmet
            zeilen = list(SCHLAEFT)
            if ((f + 8) % 255 // 16) % 2:
                zeilen[0] = "....ooooooo......"
            katze(bild, CX_LIEGT, zeilen)
        elif f < AUFSTEHEN:
            katze(bild, CX_LIEGT, LIEGT)
        elif f < BUCKEL0 or BUCKEL1 <= f < WEG0:
            katze(bild, CX_LIEGT, STEHT[0])
        elif f < BUCKEL1:                                            # Buckel: darunter liegt das Teil
            katze(bild, CX_LIEGT, BUCKEL)
        elif f < WEG1:                                               # trollt sich nach rechts
            katze(bild, weg(f, [(WEG0, CX_LIEGT), (WEG1, CX_SEITE)]), STEHT[schritt])
        elif f < KLAU0:                                              # sitzt und sieht zu
            katze(bild, SITZ_X, SITZT[1 if (f // 9) % 3 == 0 else 0])
        elif f < HIN0:
            katze(bild, CX_SEITE, STEHT[0], rechts=False)
        elif f < HIN1:                                               # schleicht über das Puzzle zur Mitte
            katze(bild, weg(f, [(HIN0, CX_SEITE), (HIN1, CX_PUZZLE)]), STEHT[schritt], rechts=False)
        elif f < WENDE:                                              # packt das Teil
            katze(bild, CX_PUZZLE, STEHT[0], rechts=False)
        elif f < AB0:                                                # trägt es zurück
            katze(bild, weg(f, [(WENDE, CX_PUZZLE), (AB0, CX_ABLEGEN)]), STEHT[schritt])
        elif f < HEIM0:
            katze(bild, CX_ABLEGEN, STEHT[0])
        elif f < HEIM1:                                              # steigt über das Teil
            katze(bild, weg(f, [(HEIM0, CX_ABLEGEN), (HEIM1, CX_LIEGT)]), STEHT[schritt])
        else:
            katze(bild, CX_LIEGT, LIEGT)

        # ── Arm von links: tastet den Tisch ab ─────────────────────
        lx = weg(f, [(4, -3), (8, 3), (62, 3), (66, -3), (DRIN - 3, -3), (DRIN + 1, 3), (JUBEL1, 3),
                     (HAENDE_WEG, -3)])
        ly = weg(f, [(20, 3), (26, 10), (40, 10), (46, 6)])
        if 8 <= f < 62:
            lx -= (f // 4) % 2                                       # tastet
        elif DRIN + 3 <= f < JUBEL1:
            ly += (0, -1, 0, 1)[(f // 3) % 4]                        # winkt
        if lx > -3:
            bild.rechteck(0, ly, lx, 3, AERMEL_L)
            bild.rechteck(lx, ly, 3, 3, HAUT)

        # ── Arm von oben: zeigt in die Lücke, stupst die Katze, setzt das Teil ein ──
        if GREIFEN <= f < DRIN:
            tx, ty = px + 2, py - 2
        else:
            tx = weg(f, [(31, 21), (46, 44), (GREIFEN, 44), (GREIFEN + 1, 21)])
            ty = weg(f, [(6, -3), (11, 2), (13, 4), (16, 2), (19, 4), (22, 2), (25, 4), (28, 2), (31, 0),
                         (46, 0), (50, 5), (52, 7), (54, 5), (56, 7), (58, 5), (62, 0),
                         (100, 0), (108, TEIL_Y - 2), (GREIFEN, TEIL_Y - 2),
                         (DRIN, LUECKE_Y - 2), (DRIN + 3, 1), (JUBEL1, 1), (HAENDE_WEG, -3)])
            if DRIN + 3 <= f < JUBEL1:
                tx += (0, 1, 0, -1)[(f // 3) % 4]                    # winkt
        if ty > -3:
            bild.rechteck(tx, 0, 3, ty, AERMEL_O)
            bild.rechteck(tx, ty, 3, 2, HAUT)
            if f < 62:                                               # Zeigefinger
                bild.setze(tx + 1, ty + 2, HAUT)
            else:
                bild.rechteck(tx, ty + 2, 3, 1, HAUT)

        # ── Arm von unten: tastet neben der Katze, winkt am Schluss mit ──
        rx = 58 if f < 100 else 48
        ry = weg(f, [(10, 16), (14, 11), (24, 8), (34, 12), (44, 9), (58, 10), (62, 16),
                     (DRIN, 16), (DRIN + 4, 10), (JUBEL1, 10), (HAENDE_WEG, 16)])
        if DRIN + 4 <= f < JUBEL1:
            rx += (0, -1, 0, 1)[(f // 3) % 4]                        # winkt
        if ry < 16:
            bild.rechteck(rx, ry, 3, 3, HAUT)
            bild.rechteck(rx, ry + 3, 3, 13 - ry, AERMEL_U)
        liste.append(bild)
    return liste
