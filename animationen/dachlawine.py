"""Dachlawine im verschneiten Dorf: Nachts liegt dick Schnee auf dem langen Dach eines Dorfhauses
(Traufseite zur Straße, warme Fenster, Laterne, Mond). Ein Passant mit roter Pudelmütze, gelbem
Schal und blauem Mantel stapft von links heran, bleibt vor dem Haus stehen – und niest. Das Dach
zittert, ein paar Krümel rieseln, er schaut hinauf, da rutscht ein ganzes Stück Dachschnee ab und
begräbt ihn: Wumms, ein Schneehaufen, Schnee stiebt zur Seite. Stille. Dann gehen im Haufen zwei
Augen auf, schauen links und rechts, der Haufen richtet sich auf und steht als „Schneemann“ mit
roter Frostnase da (oben lugt der Mützenbommel heraus). Er blinzelt, schüttelt sich und wirft
den Schnee in Brocken ab, bis der Passant wieder zum Vorschein kommt. Er schaut verdutzt zum Dach –
plopp, ein letzter Klumpen landet auf der Mütze – und stapft mit weißer Mütze nach rechts davon.
Es schneit leise weiter, das kahle Dachstück wird wieder weiß, die Brocken auf dem Gehweg setzen
sich; Anfang und Ende zeigen dasselbe Bild – 255 Bilder.

0–60     der Passant kommt von links (x −4 → 24)
60–76    er holt Luft und niest (Kopf zurück, Kopf vor, Niesewölkchen)
76–88    das Dachstück zittert, Krümel rieseln, er schaut hinauf
88–106   der Schnee rutscht über die Traufe und fällt; 106 Wumms (Schnee stiebt)
106–146  Haufen; 124 gehen die Augen auf, blinzeln, schauen umher
146–158  der Haufen richtet sich zum Schneemann auf; 158–172 steht er da und blinzelt
172–196  er schüttelt sich frei (drei Stufen, die Brocken fliegen)
196–212  schaut zum Dach; 204 plopp, Klumpen auf der Mütze
212–252  stapft nach rechts davon; 222/240 wächst der Dachschnee nach, 224–245 setzen sich die Brocken

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum ein langes Haus aus waagerechten Bändern (Dachschnee,
Ziegel, Traufe, Wand) mit Fenstern im festen Takt, keine Fachwerkbalken, drei Sterne, sechs
Flocken mit Tempo und Schwanken, die genau in der Runde aufgehen. Schnee in nur zwei Weißtönen,
die Figuren blockig mit möglichst gleichen Nachbarspalten.
"""
import math

from basis import B, BLAU, GELB, HAUT, NACHTBLAU, ROT, WEISS, Bild, dimmen

NAME = "dachlawine"
TITEL = "Dachlawine trifft Passanten"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (215, 225, 250)                        # Oberkante von Dach- und Bodenschnee
DACHSCHNEE = (160, 172, 220)                   # Schnee auf dem Dach, darunter
BODEN = (78, 90, 140)                          # Schneedecke unten, gedämpft
ZIEGEL = (100, 26, 20)                         # nur zu sehen, wo der Schnee abgerutscht ist
TRAUFE = (46, 12, 10)
WAND = (84, 76, 104)                           # Putz, gedämpft (große Fläche)
FENSTER = (255, 185, 60)
TUER = (33, 11, 0)                             # Holztür, sehr dunkel (BRAUN), auf hellerem Putz
LATERNE = (70, 70, 88)
LICHT = (255, 215, 120)
SCHEIN = (215, 210, 190)                       # Laternenlicht auf dem Schnee
MOND = (240, 230, 175)
STERN = (255, 240, 200)
STERNE = [(4, 0, 0, 51), (46, 1, 20, 85), (57, 6, 40, 51)]            # x, y, Phase, Periode (teilt 255)
FLOCKE = (150, 160, 205)
# Flocken: x, Phase, k (Tempo 20·k/255 Zeilen je Bild → nach 255 Bildern genau k Umläufe), Schwanken
FLOCKEN = [(3, 2, 4, 0.0), (15, 11, 5, 2.0), (35, 6, 4, 4.0), (44, 15, 6, 1.0), (55, 9, 5, 3.0),
           (61, 17, 4, 5.0)]
HAUFEN = (228, 234, 252)                       # der abgerutschte Schnee, der „Schneemann“
BROCKEN = (190, 200, 235)                      # liegengebliebene Brocken auf dem Gehweg
KOHLE = (0, 0, 0)

# ── Haus ───────────────────────────────────────────────────────────
HAUS_X0, HAUS_X1 = 5, 46                       # Wand (einschließlich)
DACH_X0, DACH_X1 = 3, 48                       # Dach etwas breiter
LAWINE_X0, LAWINE_X1 = 19, 31                  # dieses Dachstück rutscht ab (13 Spalten)
FENSTER_X = [9, 15, 37, 42]                    # je 2×2 (Zeilen 8–9)
TUER_X = 32                                    # Tür 3 breit, Zeilen 9–13, gleich rechts neben dem Dachstück
LATERNE_X = 53

# ── Passant (Blick nach rechts) ────────────────────────────────────
# o Bommel, m Mütze, h Haut, a Auge, s Schal, j Mantel, b Hose; Zeilen 6–13
KOPF = ["o..", "mmm", "hha"]
KOERPER = [["sss", "jjj", "jjj", "b.b", "b.b"],                       # Schritt
           ["sss", "jjj", "jjj", ".b.", ".b."]]                       # Beine zusammen
FARBEN = {"o": WEISS, "m": ROT, "h": HAUT, "a": (40, 20, 10), "s": GELB, "j": BLAU,
          "b": (28, 28, 52), "w": HAUFEN, "k": KOHLE, "r": ROT, "n": (255, 40, 40)}
STEH_X = 24                                    # hier niest er (Spalten 24–26)

# Haufen (Zeilen 8–13, Spalten 19–31)
HAUFEN_FORM = ["....wwwww....",
               "..wwwwwwwww..",
               ".wwwwwwwwwww.",
               "wwwwwwwwwwwww",
               "wwwwwwwwwwwww",
               "wwwwwwwwwwwww"]
# Aufrichten: zwei Zwischenstufen, dann der Schneemann (Zeilen 4–13, Spalten 21–29)
AUFRICHTEN = [[".............", "....wwwww....", "...wwwwwww...", "..wwwwwwwww..", ".wwwwwwwwwww.",
               ".wwwwwwwwwww.", ".wwwwwwwwwww.", "wwwwwwwwwwwww"],
              ["....wwwww....", "...wwwwwww...", "...wwwwwww...", "...wwwwwww...", "..wwwwwwwww..",
               "..wwwwwwwww..", "..wwwwwwwww..", "..wwwwwwwww..", ".wwwwwwwwwww."]]
SCHNEEMANN = ["....r....",                     # Bommel lugt heraus
              "...www...",
              "..wwwww..",
              "..wkwkw..",                     # Augen
              "..wwnww..",                     # rote Frostnase
              "...www...",
              ".wwwwwww.",
              "wwwwwwwww",
              "wwwwwwwww",
              ".wwwwwww."]
BLINZELN = "..wwwww.."

# ── Ablauf ─────────────────────────────────────────────────────────
HALT = 60
HOLT_LUFT, NIEST, NIESEN_AUS = 62, 70, 76
ZITTERN, SCHAUT_HOCH = 76, 82
RUTSCHT, FAELLT, WUMMS = 88, 100, 106
AUGEN_AUF, AUFSTEHEN, STEHT_DA = 124, 146, 158
SCHUETTELN, FREI = 172, 196
PLOPP_AB, PLOPP = 199, 205
LOS, WEG = 212, 252
DACH_1, DACH_2 = 222, 240                      # Dachschnee wächst in zwei Schichten nach


def passant_x(f):
    if f < HALT:
        return -4 + (f / HALT) * (STEH_X + 4)
    if f < LOS:
        return STEH_X
    return STEH_X + (f - LOS) * 1.0


def passant(bild, x, f, kopf_dx=0, schritt=None, weisse_muetze=False, flecken=()):
    """Passant an Spalte x (Zeilen 6–13); kopf_dx schiebt den Kopf vor oder zurück."""
    if schritt is None:
        schritt = 1
    farben = dict(FARBEN)
    if weisse_muetze:
        farben["m"] = KANTE
    bild.figur(x + kopf_dx, 6, KOPF, farben)
    bild.figur(x, 9, KOERPER[schritt], farben)
    for dx, dy in flecken:
        bild.setze(x + dx, dy, HAUFEN)


# Brocken: (Start, x0, y0, vx, vy, bleibt liegen bis) – fliegen im Bogen, liegen dann auf dem Gehweg
def _brocken():
    liste = []
    # Wumms: Schnee stiebt zu beiden Seiten (verschwindet beim Aufsetzen)
    for i, (vx, vy) in enumerate([(-1.0, -1.2), (-0.7, -1.6), (1.0, -1.2), (0.7, -1.6), (-1.4, -0.6),
                                  (1.4, -0.6)]):
        liste.append((WUMMS, 25 + (6 if vx > 0 else -6), 11, vx, vy, None))
    # Schütteln: drei Stufen, je zwei bis drei Brocken, die liegen bleiben
    stufen = [(SCHUETTELN + 2, 6, [(-1.1, -1.0), (1.2, -1.1), (0.8, -1.5)]),
              (SCHUETTELN + 10, 9, [(-1.3, -0.8), (1.0, -1.3), (-0.6, -1.4)]),
              (SCHUETTELN + 18, 11, [(1.4, -0.7), (-1.0, -1.0)])]
    k = 0
    for start, y0, wuerfe in stufen:
        for vx, vy in wuerfe:
            liste.append((start, 25 + (2 if vx > 0 else -2), y0, vx, vy, 224 + k * 3))
            k += 1
    return liste


BROCKEN_LISTE = _brocken()


def brocken_zeichnen(bild, f):
    for start, x0, y0, vx, vy, bis in BROCKEN_LISTE:
        t = f - start
        if t < 0:
            continue
        y = y0 + vy * t + 0.15 * t * t
        if y < 13:
            bild.setze(x0 + vx * t, y, HAUFEN)
        elif bis is not None and f < bis:                            # liegt auf dem Gehweg
            # Aufsetzpunkt: erstes t mit y ≥ 13
            tl = t
            while tl > 0 and y0 + vy * (tl - 1) + 0.15 * (tl - 1) ** 2 >= 13:
                tl -= 1
            bild.setze(x0 + vx * tl, 13, BROCKEN)


def hintergrund(bild, f, dach_frei):
    """Himmel, Mond, Haus, Laterne und Boden; dach_frei: Zeilen des Dachstücks ohne Schnee."""
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
    bild.kreis(60, 2, 2.2, MOND)
    # Dach: Ziegel Zeilen 2–4, Traufe Zeile 5, Schnee Zeile 1 (Kante) bis 3
    bild.rechteck(DACH_X0, 2, DACH_X1 - DACH_X0 + 1, 3, ZIEGEL)
    bild.rechteck(DACH_X0, 5, DACH_X1 - DACH_X0 + 1, 1, TRAUFE)
    for x in range(DACH_X0, DACH_X1 + 1):
        frei = dach_frei if LAWINE_X0 <= x <= LAWINE_X1 else 0
        if frei < 3:
            bild.setze(x, 1, KANTE if frei == 0 else None)
            if frei == 0:
                bild.rechteck(x, 2, 1, 2, DACHSCHNEE)
            elif frei == 1:
                bild.setze(x, 2, KANTE)
                bild.setze(x, 3, DACHSCHNEE)
            else:
                bild.setze(x, 3, KANTE)
    # Wand mit Fenstern und Tür
    bild.rechteck(HAUS_X0, 6, HAUS_X1 - HAUS_X0 + 1, 8, WAND)
    for x in FENSTER_X:
        bild.rechteck(x, 8, 2, 2, FENSTER)
    bild.rechteck(TUER_X, 9, 3, 5, TUER)
    bild.setze(TUER_X + 1, 7, FENSTER)                               # Oberlicht über der Tür
    # Laterne
    bild.rechteck(LATERNE_X, 6, 1, 8, LATERNE)
    bild.rechteck(LATERNE_X - 1, 4, 3, 1, LATERNE)
    bild.rechteck(LATERNE_X - 1, 5, 3, 1, LICHT)
    # Boden
    bild.rechteck(0, 14, B, 1, KANTE)
    bild.rechteck(0, 15, B, 1, BODEN)
    bild.rechteck(LATERNE_X - 2, 15, 5, 1, SCHEIN)                   # Lichtschein auf dem Schnee


def flocken(bild, f):
    for x, phase, k, schwanken in FLOCKEN:
        y = (phase + f * 20 * k / RUNDE) % 20 - 2
        dx = round(math.sin(2 * math.pi * 3 * f / RUNDE + schwanken))
        bild.setze(x + dx, y, FLOCKE)


def dach_frei(f):
    """Wie viele Schneezeilen dem Dachstück fehlen (0 voll … 3 kahl); beim Rutschen extra."""
    if f < RUTSCHT or f >= DACH_2:
        return 0
    if f >= DACH_1:
        return 1
    if f >= FAELLT:
        return 3
    return 0                                                         # rutscht noch: wird eigens gezeichnet


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        rutschen = RUTSCHT <= f < FAELLT
        hintergrund(bild, f, 3 if rutschen else dach_frei(f))
        # Dachstück: zittert vor dem Abrutschen, rutscht dann über die Traufe
        if rutschen or ZITTERN <= f < RUTSCHT:
            dy = (f - RUTSCHT) * 4 // (FAELLT - RUTSCHT) if rutschen else 0
            dx = ((f // 2) % 2) if not rutschen else 0
            bild.rechteck(LAWINE_X0 + dx, 1 + dy, LAWINE_X1 - LAWINE_X0 + 1, 1, KANTE)
            bild.rechteck(LAWINE_X0 + dx, 2 + dy, LAWINE_X1 - LAWINE_X0 + 1, 2, DACHSCHNEE)
        if ZITTERN + 2 <= f < RUTSCHT + 4:                           # Krümel rieseln von der Traufe
            for i, x in enumerate((22, 27, 30)):
                y = 6 + (f - ZITTERN - 2 - i * 3) * 0.7
                if 6 <= y < 13:
                    bild.setze(x, y, HAUFEN)
        flocken(bild, f)

        # ── Passant ──
        if f < HALT:
            passant(bild, round(passant_x(f)), f, schritt=(f // 4) % 2)
        elif f < WUMMS:
            kopf = 0
            if HOLT_LUFT <= f < NIEST:
                kopf = -1                                            # holt Luft
            elif NIEST <= f < NIEST + 3:
                kopf = 1                                             # Hatschi!
            elif f >= SCHAUT_HOCH:
                kopf = -1                                            # schaut hinauf
            passant(bild, STEH_X, f, kopf_dx=kopf)
            if NIEST <= f < NIESEN_AUS:                              # Niesewölkchen
                for i in range(3):
                    if f - NIEST >= i:
                        bild.setze(STEH_X + 4 + i, 8 - (i == 2) + (f - NIEST - i) // 3, dimmen(WEISS, 0.8 - i * 0.2))
        if FAELLT <= f < WUMMS:                                      # der Schnee fällt
            t = f - FAELLT
            oben, unten = min(6, 4 + t), min(13, 6 + 2 * t)           # stürzt über ihn bis zum Boden
            bild.rechteck(LAWINE_X0, oben, LAWINE_X1 - LAWINE_X0 + 1, unten - oben + 1, HAUFEN)
        elif WUMMS <= f < AUFSTEHEN:                                 # Haufen
            bild.figur(LAWINE_X0, 8, HAUFEN_FORM, FARBEN)
            if f >= AUGEN_AUF:
                u = f - AUGEN_AUF
                blinzelt = u in (6, 7, 15)
                blick = -1 if 10 <= u < 14 else (1 if 16 <= u < 20 else 0)
                if not blinzelt:
                    bild.setze(24 + blick, 10, KOHLE)
                    bild.setze(26 + blick, 10, KOHLE)
                if u >= 18 and (f // 2) % 2:                         # zittert, gleich geht's los
                    bild.setze(LAWINE_X0 + 4, 8, None)
                    bild.setze(LAWINE_X0 + 4, 7, HAUFEN)
        elif AUFSTEHEN <= f < STEHT_DA:                              # richtet sich auf
            stufe = AUFRICHTEN[(f - AUFSTEHEN) * 2 // (STEHT_DA - AUFSTEHEN)]
            bild.figur(LAWINE_X0, 14 - len(stufe), stufe, FARBEN)
            bild.setze(24, 14 - len(stufe) + 2, KOHLE)
            bild.setze(26, 14 - len(stufe) + 2, KOHLE)
        elif STEHT_DA <= f < SCHUETTELN:                             # „Schneemann“
            u = f - STEHT_DA
            zeilen = list(SCHNEEMANN)
            if u in (5, 6, 11):
                zeilen[3] = BLINZELN
            bild.figur(21, 4, zeilen, FARBEN)
        elif SCHUETTELN <= f < FREI:                                 # schüttelt sich frei
            u = f - SCHUETTELN
            dx = (-1, 0, 1, 0)[(f // 1) % 4] if u < 20 else 0
            if u < 8:                                                # noch ganz eingeschneit
                bild.figur(21 + dx, 4, SCHNEEMANN, FARBEN)
            elif u < 16:                                             # Kopf frei, Körper im Schnee
                passant(bild, STEH_X + dx, f)
                bild.figur(22 + dx, 9, [".wwwww.", "wwwwwww", "wwwwwww", "wwwwwww", ".wwwww."], FARBEN)
                bild.setze(STEH_X + 1 + dx, 7, HAUFEN)               # Schnee auf der Mütze
            else:                                                    # fast frei, ein paar Flecken
                passant(bild, STEH_X + dx, f, flecken=[(0, 10), (2, 11), (1, 7)] if u < 20 else [(2, 11)])
        elif FREI <= f < LOS:                                        # verdutzt, schaut hinauf – plopp
            muetze = f >= PLOPP
            passant(bild, STEH_X, f, kopf_dx=-1 if f < PLOPP + 3 else 0, weisse_muetze=muetze)
            if PLOPP_AB <= f < PLOPP:
                y = 5 + (f - PLOPP_AB) * 0.4
                bild.rechteck(STEH_X - 1, round(y), 3, 1, HAUFEN)
            if PLOPP <= f < PLOPP + 3:                               # Krümel spritzen ab
                bild.setze(STEH_X - 3, 6 - (f - PLOPP) // 2, HAUFEN)
                bild.setze(STEH_X + 2, 6 - (f - PLOPP) // 2, HAUFEN)
        elif LOS <= f < WEG:                                         # stapft davon
            passant(bild, round(passant_x(f)), f, schritt=(f // 3) % 2, weisse_muetze=True)
        brocken_zeichnen(bild, f)
        liste.append(bild)
    return liste
