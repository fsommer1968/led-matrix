"""Schlitten-Probefahrt: Beim Weihnachtsmann wird der neue rote Schlitten eingefahren (er glänzt
noch). Der Wichtel sitzt als Testfahrer darin, das Rentier steht im Geschirr vor der Startampel:
Rot, Rot-Gelb (das Rentier scharrt), Grün – das Rentier stemmt sich ins Geschirr und zieht an, der
Wichtel reißt beim Ruck die Arme hoch, das Gespann wird schneller und verschwindet in der Kurve am
Nordpol-Pfahl hinter dem großen Schneehaufen. Klein und fern saust es über die Gegengerade zurück
und kommt links wieder herein – jetzt viel zu schnell, der Schnee stäubt, der Wichtel fuchtelt. An
der Kurve hüpft der Schlitten über die Schneekante, der Wichtel fliegt im hohen Bogen heraus,
dreht anderthalb Salti und steckt kopfüber im Schneehaufen; nur die Beine zappeln. Das Rentier hat
nichts gemerkt, läuft die Runde mit leerem Schlitten zu Ende, hält am Start, schaut sich um und
zuckt zusammen. Der Wichtel taucht mit Schnee auf der Mütze wieder auf, schüttelt sich, sieht
Sternchen – und reckt den Daumen hoch: alles gut. Das Rentier nickt. Er rutscht den Haufen
hinunter, tätschelt dem Rentier im Vorbeigehen die Nase und springt wieder in den Schlitten, die
Ampel steht auf Rot – 255 Bilder, die Runde schließt ohne Sprung.

Rentier ohne Namen und ohne leuchtende Nase (matte, helle Schnauzenspitze). Das Fell ist sehr
dunkel (sonst leuchtet es auf den LEDs orange) und steht immer vor Schwarz oder vor Hellem
(Pfahl, Schnee), nie vor ebenso dunklem Grund; darum auch alle vier Läufe in einer Farbe.

Sparsam gezeichnet (28.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum schwarzer Himmel mit nur drei Sternen (4,2 KB), ebener
Boden, die Gegengerade als eine durchgehende Linie (mit dem kleinen Gespann 2,2 KB), Ampel und
Pfahl aus je zwei gleichen Spalten (6,9 und 4,5 KB), der Schneehaufen einfarbig mit heller Kante,
Schlitten und Leine aus gleichen Spalten, Schnee stiebt nur kurz in fünf Punkten.

0–16     Start: Ampel Rot, Rot-Gelb (das Rentier scharrt), Grün; das Rentier legt sich ins Geschirr
16–59    erste Runde: zieht an (Ruck, Arme hoch), wird schneller, verschwindet hinter dem Haufen
54–78    das Gespann klein auf der Gegengeraden, von rechts nach links
78–104   zweite Runde, viel zu schnell; bei 95 hüpft der Schlitten an der Kurve
95–111   der Wichtel fliegt: anderthalb Salti im hohen Bogen, kopfüber in den Schneehaufen
111–137  die Beine zappeln, die Ampel blinkt gelb; fern läuft das Rentier mit leerem Schlitten (102–126)
130–163  das Rentier kommt mit leerem Schlitten herein, hält am Start, schaut sich um, zuckt zusammen
137–166  die Beine versinken, es rumort, der Wichtel taucht auf (Schnee auf der Mütze), schüttelt
         sich, sieht Sternchen
166–204  Daumen hoch (er pumpt mit der Faust); das Rentier nickt
204–244  rutscht den Haufen hinunter, läuft zurück, tätschelt dem Rentier die Nase (220–228),
         springt in den Schlitten
244–255  sitzt wieder, Ampel Rot, ein Glanzlicht läuft über den Schlitten – alles wie im ersten Bild
"""
import math

from basis import B, GRUEN, HAUT, ROT, WEISS, Bild, dimmen

NAME = "schlitten_test"
TITEL = "Wichtel testet den neuen Schlitten"

HIMMEL = (0, 0, 0)
KANTE = (215, 225, 250)                        # Oberkante von Schneedecke und Haufen
BODEN = (105, 118, 165)                        # darunter gedämpft (große Fläche)
FERN = (50, 58, 95)                            # ferne Schneekante: die Gegengerade
FELL = (58, 30, 10)                            # auf den LEDs Braun, am Bildschirm fast schwarz
FELL_FERN = (74, 38, 10)                       # das kleine ferne Rentier: eine Spur heller, sonst verschwindet es
GEWEIH = (225, 190, 130)
AUGE = (200, 200, 220)
SCHNAUZE = (120, 105, 95)                      # matte, helle Schnauzenspitze – keine rote Nase
KRAGEN = (255, 0, 0)
GLOCKE = (255, 190, 0)
KORB = (200, 0, 10)                            # Schlittenkasten
KORB_DUNKEL = (110, 0, 10)
KUFE = (255, 170, 0)
LEINE = (200, 140, 0)
PUPILLE = (50, 25, 10)
STIEFEL = (150, 0, 20)
HANDSCHUH = (255, 200, 0)                      # der Daumen: gelber Fäustling
STERNCHEN = (255, 230, 0)
MAST = (70, 70, 80)
PFAHL_ROT = (190, 0, 10)
PFAHL_WEISS = (170, 175, 195)
LAMPEN = ((255, 0, 0), (255, 190, 0), (0, 230, 40))                  # Rot, Gelb, Grün
STERN = (255, 240, 200)
STERNE = [(13, 1, 0, 51), (24, 0, 11, 85), (46, 1, 23, 51)]          # x, y, Phase, Periode (teilen 255)

RUNDE = 255
BODEN_Y = 13                                   # Zeile der Schneekante; Hufe und Kufen stehen auf Zeile 12
FERN_Y = 9                                     # Zeile der Gegengeraden
AMPEL_X = 1
X0 = 5                                         # linke Kante des Schlittens am Start
REN = 14                                       # das Rentier steht so weit vor der Schlittenkante
LANG = 25                                      # Länge des Gespanns

# Schneehaufen am rechten Rand: Oberkante je Spalte ab HAUFEN_X, danach eben bis zum Rand
HAUFEN_X = 44
HAUFEN = [12, 11, 10, 9, 8, 8, 7, 7]
HAUFEN_OBEN = 6

# ── Ablauf ─────────────────────────────────────────────────────────
T_GELB, T_GRUEN, T_LOS = 6, 12, 16
T_WEG1 = 59                                    # erste Runde: hinter dem Haufen verschwunden
T_FERN1 = 54                                   # klein über die Gegengerade
T_REIN2 = 78                                   # zweite Runde, zu schnell
TEMPO2 = 3.5
T_HUPF = T_REIN2 + 17                          # der Schlitten hüpft an der Kurve, der Wichtel fliegt
FLUG = 16
T_STECKT = T_HUPF + FLUG                       # kopfüber im Haufen
T_FERN2 = 102                                  # leerer Schlitten über die Gegengerade
T_REIN3, T_HALT = 130, 150                     # das Rentier kommt mit leerem Schlitten und hält
T_SINKT, T_WACKELT, T_TAUCHT, T_SCHUETTELT = 137, 140, 144, 152
T_UMSEHEN, T_UMSEHEN_ENDE = 152, 163           # das Rentier schaut sich nach dem leeren Schlitten um
T_STERNE = 158                                 # ihm ist schwindlig: zwei Sternchen kreisen
T_DAUMEN, T_DAUMEN_ENDE = 166, 204
T_RUTSCHT, T_LAEUFT, T_SPRINGT, T_SITZT = 204, 212, 236, 244
T_KRAULT, T_WEITER = 220, 228                  # unterwegs: tätschelt dem Rentier die Nase
FERN_TEMPO = 3
STECK_X = 56                                   # linke Spalte des Wichtels im Haufen
GLANZ = 246                                    # ab hier (bis ins nächste Startbild) läuft ein Glanzlicht
PFAHL_X = 37                                   # Pfahl in der Kurve, vor dem Haufen

# ── Figuren ────────────────────────────────────────────────────────
# Rentier (Blick nach rechts, 11 breit): a Geweih, h Fell, e Auge, s Schnauze, t Schwanz,
# c Halsband, g Glöckchen
R_OBEN = ["......a.a.a", ".......aaa.", ".......hhh.", ".......hehs", "t......hh..", "thhhhhhcc..",
          ".hhhhhhhg.."]
R_TIEF = ["...........", "......a.a.a", ".......aaa.", ".......hhh.", "t......hehs", "thhhhhhcc..",
          ".hhhhhhhg.."]                                              # Kopf gesenkt: legt sich ins Geschirr, nickt
R_UM = [".....a.a.a.", "......aaa..", "......hhh..", ".....sheh..", "t......hh..", "thhhhhhcc..",
        ".hhhhhhhg.."]                                                # schaut nach hinten
R_BEINE = {"stehen": [".h.h..h.h..", ".h.h..h.h..", ".h.h..h.h.."],
           "scharren": [".h.h..h.h..", ".h.h..h..h.", ".h.h..h...."],
           "strecken": [".h.h..h.h..", "h.h....h.h.", "h.h....h.h."],
           "sammeln": [".h.h..h.h..", "..hh..hh...", "...hhhh...."]}
R_FARBEN = {"a": GEWEIH, "h": FELL, "e": AUGE, "s": SCHNAUZE, "t": WEISS, "c": KRAGEN, "g": GLOCKE}

# Schlitten (Blick nach rechts, 11 breit, Zeilen 7 bis 12): r Kasten, d dunkel (Innenwand,
# Unterseite), k Kufe und Knauf
SCHLITTEN = ["k..........",
             "r..........",
             "rrdddddr..k",
             "rrrrrrrr..k",
             "dddddddd.k.",
             "kkkkkkkkk.."]
S_FARBEN = {"r": KORB, "d": KORB_DUNKEL, "k": KUFE}

# Wichtel (Blick nach rechts): w Bommel/Bart, r Mütze, h Gesicht, a Auge, g Gewand, b Stiefel, y Fäustling
W_STEHT = ["w....", ".rr..", ".rrr.", ".hah.", ".gww.", ".ggg.", ".ggg.", ".b.b."]
W_GEHT = [".....", "wrr..", ".rrr.", ".hah.", ".gww.", ".ggg.", ".ggg.", "..b.."]
W_SITZT = ["w....", ".rr..", ".rrr.", ".hah.", ".gww.", ".gggg"]        # im Schlitten, Hände vorn
W_FAHRT = [".....", "wrr..", ".rrr.", ".hah.", ".gww.", ".gggg"]        # die Bommel flattert
W_ARME = [".....", "wrr.g", "grrrg", ".hah.", ".gww.", ".ggg."]         # reißt die Arme hoch
W_KUGEL = ["wrr..", ".rrr.", ".hah.", ".gwwb", ".ggb."]                 # im Salto: zusammengerollt
W_FLUG = ["w....", ".rr..", ".rrr.", ".hah.", "ggwwg", ".ggg.", ".b.b."]    # gestreckt, Arme ausgebreitet
W_BEINE = [[".b...", ".g.b.", ".ggg."], ["...b.", ".b.g.", ".ggg."]]   # kopfüber: nur die Beine zappeln
W_DAUMEN = ["w.....y..", ".rr...y..", ".rrr..yyy", ".hah..yyy", ".gwwgg...", ".ggg.....", ".ggg.....",
            ".b.b....."]                                           # Fäustling groß, der Daumen steht nach oben
W_DAUMEN_TIEF = ["w........", ".rr...y..", ".rrr..y..", ".hah..yyy", ".gwwggyyy", ".ggg.....", ".ggg.....",
                 ".b.b....."]
W_KRAULT = ["w....", ".rr..", ".rrrg", ".hah.", ".gww.", ".ggg.", ".ggg.", ".b.b."]     # Arm hoch zur Rentiernase
W_RUTSCHT = ["w....", ".rr..", ".rrr.", ".hah.", ".gww.", ".ggg.", ".ggbb"]    # auf dem Hosenboden
W_FARBEN = {"w": WEISS, "r": ROT, "h": HAUT, "a": PUPILLE, "g": GRUEN, "b": STIEFEL, "y": HANDSCHUH}

# Gespann klein und fern (Blick nach links, 8 breit): Rentier, Leine, Schlitten, Mütze des Wichtels
FERN_MIT = [".a...r..", "hhh.rrr.", "h.hlkkk."]
FERN_OHNE = [".a......", "hhh.rrr.", "h.hlkkk."]
FERN_FARBEN = {"a": GEWEIH, "h": FELL_FERN, "r": KORB, "k": KUFE, "l": LEINE}

# Salto: Vierteldrehungen je Bild des Flugs; ab der sechsten gestreckt kopfüber in den Haufen
DREHUNG = (0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 6, 6)
STURZ = (1, 1, 2, 3)                           # oberste Zeile des gestreckten Wichtels in den letzten vier Bildern
SPUR = ((3, KANTE), (5, BODEN), (7, FERN))     # Flugspur: so viele Bilder zurück, Farbe


def gerundet(x):
    return math.floor(x + 0.5)


def gedreht(zeilen, n):
    """Figur n-mal um 90° im Uhrzeigersinn gedreht."""
    for _ in range(n % 4):
        hoch = len(zeilen)
        zeilen = ["".join(zeilen[hoch - 1 - r][c] for r in range(hoch)) for c in range(len(zeilen[0]))]
    return zeilen


def haufen_y(x):
    """Oberkante des Schneehaufens in Spalte x (BODEN_Y links davon)."""
    if x < HAUFEN_X:
        return BODEN_Y
    k = x - HAUFEN_X
    return HAUFEN[k] if k < len(HAUFEN) else HAUFEN_OBEN


# ── Wo ist das Gespann? ────────────────────────────────────────────
def gespann(f):
    """Linke Kante des Schlittens, Tempo (Pixel je Bild) und ob der Wichtel darin sitzt – oder None,
    wenn das Gespann gerade nicht im Bild ist."""
    if f < T_LOS or f >= T_HALT:
        return X0, 0, f < T_LOS or f >= T_SITZT
    if f < T_WEG1:                                                   # erste Runde: zieht an, bis Tempo 2
        t = f - T_LOS
        return X0 + gerundet(0.04 * t * t if t <= 25 else 25 + 2 * (t - 25)), min(2, 0.08 * t), True
    if T_REIN2 <= f < T_REIN2 + (B + LANG) / TEMPO2:                 # zweite Runde: zu schnell
        return gerundet(-LANG + TEMPO2 * (f - T_REIN2)), TEMPO2, f < T_HUPF
    if T_REIN3 <= f:                                                 # kommt leer zurück und bremst
        u = (f - T_REIN3) / (T_HALT - T_REIN3)
        return gerundet(-LANG + (X0 + LANG) * (2 * u - u * u)), 3 * (1 - u), False
    return None


def fern(f):
    """Das kleine Gespann auf der Gegengeraden: linke Spalte und ob der Wichtel dabei ist – oder None."""
    for start, mit in ((T_FERN1, True), (T_FERN2, False)):
        x = B - FERN_TEMPO * (f - start)
        if start <= f and x > -8:
            return x, mit
    return None


# ── Zeichnen ───────────────────────────────────────────────────────
def ampel(bild, f):
    """Startampel: Rot, Rot-Gelb, Grün; nach dem Sturz blinkt Gelb, bis der Wichtel wieder sitzt."""
    if f < T_GELB or f >= T_SITZT:
        an = (0,)
    elif f < T_GRUEN:
        an = (0, 1)
    elif f < T_STECKT:
        an = (2,)
    else:
        an = (1,) if (f - T_STECKT) // 6 % 2 == 0 else ()
    for k, farbe in enumerate(LAMPEN):
        bild.rechteck(AMPEL_X, 3 + 2 * k, 2, 2, farbe if k in an else dimmen(farbe, 0.14))
    bild.rechteck(AMPEL_X, 9, 2, 4, MAST)


def pfahl(bild):
    """Der Nordpol-Pfahl markiert die Kurve: rot-weiß geringelt mit goldener Kugel, zwei gleiche Spalten."""
    bild.rechteck(PFAHL_X, 3, 2, 2, KUFE)
    for y in range(5, BODEN_Y):
        bild.rechteck(PFAHL_X, y, 2, 1, PFAHL_ROT if (y // 2) % 2 == 0 else PFAHL_WEISS)


def rentier(bild, x, f, tempo, oben=R_OBEN):
    """Rentier bei Spalte x: steht, trabt oder galoppiert je nach Tempo."""
    beine, hoch = "stehen", 0
    if tempo > 0:
        takt = 3 if tempo < 1.2 else 2
        beine = "strecken" if (f // takt) % 2 else "sammeln"
        hoch = 1 if beine == "sammeln" and tempo >= 1.2 else 0
    elif T_GELB + 1 <= f < T_GRUEN and (f // 2) % 2:                 # scharrt mit dem Vorderhuf
        beine = "scharren"
    elif T_GRUEN <= f < T_LOS:                                       # stemmt sich ins Geschirr
        beine = "strecken"
    elif T_UMSEHEN + 3 <= f < T_UMSEHEN + 5:                         # der Schlitten ist leer – es zuckt zusammen
        hoch = 1
    zeilen = oben + R_BEINE[beine]
    bild.figur(x, BODEN_Y - len(zeilen) - hoch, zeilen, R_FARBEN)


def stieben(bild, f, start, x, y0):
    """Schnee stiebt am Aufschlag hoch und fällt wieder: fünf Punkte, zehn Bilder."""
    a = f - start
    if not 0 <= a < 10:
        return
    for vx, vy in ((-1.3, 0.9), (-0.7, 1.4), (0.1, 1.6), (0.6, 1.3), (1.0, 0.8)):
        y = y0 - (vy * a - 0.17 * a * a)
        if y <= y0:
            bild.setze(x + vx * a, y, KANTE if a < 6 else BODEN)


def flugort(k):
    """Mitte des fliegenden Wichtels im k-ten Bild: hoher Bogen von der Schlittenbank bis in den Haufen."""
    t = (k + 1) / FLUG
    x_ab = gerundet(-LANG + TEMPO2 * (T_HUPF - T_REIN2)) + 4
    return x_ab + (STECK_X + 2 - x_ab) * t, 6.5 - 4 * 4.6 * t * (1 - t)


def flug(bild, k):
    """Der Wichtel im Flug: anderthalb Salti – erst zusammengerollt, zuletzt gestreckt kopfüber. Dahinter
    drei Punkte, die den Bogen nachzeichnen (wo er vor 3, 5 und 7 Bildern war) und nach der Landung verlöschen."""
    for zurueck, farbe in SPUR:
        if 0 <= k - zurueck < FLUG - 2:
            bild.setze(*flugort(k - zurueck), farbe)
    if k >= FLUG:
        return
    mx, my = flugort(k)
    if DREHUNG[k] < 6:
        bild.figur(gerundet(mx - 2), gerundet(my - 2), gedreht(W_KUGEL, DREHUNG[k]), W_FARBEN)
    else:
        bild.figur(gerundet(mx - 2), STURZ[k - FLUG + len(STURZ)], gedreht(W_FLUG, 2), W_FARBEN)


def wichtel_hinten(bild, f):
    """Der Wichtel, soweit er hinter dem Schneehaufen gezeichnet wird: im Flug, steckend, auftauchend."""
    if T_HUPF <= f < T_STECKT + SPUR[-1][0]:                         # Salto (die Spur verlischt danach)
        flug(bild, f - T_HUPF)
    if T_STECKT <= f < T_SINKT:                                      # steckt kopfüber, zappelt
        bild.figur(STECK_X, HAUFEN_OBEN - 3, W_BEINE[(f // 3) % 2], W_FARBEN)
    elif T_SINKT <= f < T_WACKELT:                                   # die Beine versinken
        bild.figur(STECK_X, HAUFEN_OBEN - 2 + (f - T_SINKT), W_BEINE[0], W_FARBEN)
    elif T_TAUCHT <= f < T_RUTSCHT:                                  # taucht auf, Blick nach links
        hoch = min(6, f - T_TAUCHT + 1)
        x = STECK_X
        zeilen = W_STEHT
        if T_SCHUETTELT <= f < T_SCHUETTELT + 6:                     # schüttelt den Schnee ab
            x += 1 if f % 2 else -1
        if T_DAUMEN <= f < T_DAUMEN_ENDE:
            k = f - T_DAUMEN                                         # pumpt dreimal, später noch zweimal
            pumpt = (8 <= k < 20 or 24 <= k < 33) and k // 3 % 2 == 0
            zeilen = W_DAUMEN_TIEF if pumpt or f < T_DAUMEN + 2 or f >= T_DAUMEN_ENDE - 2 else W_DAUMEN
        bild.figur(x - (len(zeilen[0]) - 5), HAUFEN_OBEN - hoch, zeilen, W_FARBEN, spiegeln=True)
        if f < T_SCHUETTELT:                                         # Schnee auf der Mütze
            bild.rechteck(x + 1, HAUFEN_OBEN - hoch, 3, 1, KANTE)
        elif f < T_SCHUETTELT + 6:                                   # … fliegt beim Schütteln davon
            a = f - T_SCHUETTELT
            bild.setze(STECK_X - a, a // 2, KANTE if a < 4 else BODEN)
            bild.setze(STECK_X + 4 + a, 1 + a // 2, KANTE if a < 4 else BODEN)
        elif T_STERNE <= f < T_DAUMEN:                               # sieht Sternchen
            w = (f - T_STERNE) * 0.8
            for k in (0, 1):
                bild.setze(STECK_X + 2 + 3.4 * math.cos(w + k * math.pi), 1 + 1.2 * math.sin(w + k * math.pi),
                           STERNCHEN)


def wichtel_vorn(bild, f):
    """Der Wichtel vor allem anderen: rutscht den Haufen hinunter, läuft zurück, tätschelt das Rentier,
    springt in den Schlitten."""
    sitz_x = X0 + 2
    x_unten, x_ren, x_sprung = HAUFEN_X - 3, X0 + REN + 11, sitz_x + 10
    if T_RUTSCHT <= f < T_LAEUFT:                                    # rutscht die Flanke hinunter
        k = f - T_RUTSCHT
        x = gerundet(STECK_X - 1 + (x_unten - STECK_X + 1) * k / (T_LAEUFT - T_RUTSCHT))
        bild.figur(x, haufen_y(x + 2) - 7, W_RUTSCHT, W_FARBEN, spiegeln=True)
    elif T_LAEUFT <= f < T_SPRINGT:                                  # läuft zurück zum Schlitten
        zeilen = W_GEHT if (f // 2) % 2 else W_STEHT
        if f < T_KRAULT:                                             # … bis vor das Rentier
            x = x_unten + (x_ren - x_unten) * (f - T_LAEUFT + 1) / (T_KRAULT - T_LAEUFT)
        elif f < T_WEITER:                                           # tätschelt ihm die Nase: alles gut
            x, zeilen = x_ren, W_KRAULT if (f - T_KRAULT) // 2 % 2 == 0 else W_STEHT
        else:                                                        # … und weiter, am Rentier vorbei
            x = x_ren + (x_sprung - x_ren) * (f - T_WEITER + 1) / (T_SPRINGT - T_WEITER)
        bild.figur(gerundet(x), BODEN_Y - 8, zeilen, W_FARBEN, spiegeln=True)
    elif T_SPRINGT <= f < T_SITZT:                                   # Sprung in den Schlitten
        t = (f - T_SPRINGT + 1) / (T_SITZT - T_SPRINGT + 1)
        x = gerundet(x_sprung + (sitz_x - x_sprung) * t)
        y = gerundet(5 - t - 16 * t * (1 - t))
        bild.figur(x, y, W_SITZT if t > 0.5 else W_STEHT[:-1] + [".bb.."], W_FARBEN, spiegeln=t <= 0.5)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(HIMMEL)
        for x, y, phase, periode in STERNE:                          # wenige Sterne, funkeln langsam
            bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.5))
        bild.rechteck(0, FERN_Y, B, 1, FERN)                         # Gegengerade
        weit = fern(f)
        if weit:
            x, mit = weit
            zeilen = FERN_MIT if mit else FERN_OHNE
            if (f // 2) % 2:                                         # Läufe im Wechsel
                zeilen = zeilen[:2] + [".h" + zeilen[2][2:]]
            bild.figur(x, FERN_Y - 3, zeilen, FERN_FARBEN)
        ampel(bild, f)
        pfahl(bild)

        g = gespann(f)
        if g:
            x, tempo, mit = g
            hupf = (1, 2, 2, 1)[f - T_HUPF] if T_HUPF <= f < T_HUPF + 4 else 0   # hüpft über die Schneekante
            oben = R_OBEN
            if T_GRUEN <= f < T_LOS + 4 or T_KRAULT <= f < T_WEITER + 1 or (
                    T_DAUMEN + 12 <= f < T_DAUMEN + 24 and (f - T_DAUMEN) // 3 % 2 == 0):
                oben = R_TIEF                                        # stemmt sich ein / nickt / wird getätschelt
            elif T_UMSEHEN <= f < T_UMSEHEN_ENDE:
                oben = R_UM
            bild.rechteck(x + 11, 10 - hupf, REN - 10, 1, LEINE)
            bild.figur(x, 7 - hupf, SCHLITTEN, S_FARBEN)
            if tempo == 0 and (f - GLANZ) % RUNDE < 14:              # der neue Schlitten glänzt
                bild.setze(x + 1 + (f - GLANZ) % RUNDE // 2, 10, WEISS)
            if mit:
                ruck = 1 if T_LOS + 1 <= f < T_LOS + 7 else 0        # der Ruck beim Anziehen: kippt nach hinten
                zeilen = W_FAHRT if tempo > 0 and (f // 2) % 2 else W_SITZT
                if ruck or (T_HUPF - 10 <= f < T_HUPF and (f // 2) % 2 == 0):    # … und: viel zu schnell!
                    zeilen = W_ARME
                bild.figur(x + 2 - ruck, 4, zeilen, W_FARBEN)
            rentier(bild, x + REN, f, tempo, oben)
            if T_GRUEN <= f < T_LOS + 2:                             # Schnee spritzt unter den Hufen
                bild.setze(x + REN - 1 - (f % 2), BODEN_Y - 1 - (f % 2), KANTE)
            if tempo >= 2:                                           # Schnee stäubt hinter den Kufen
                for k in range(3 if tempo >= 3 else 2):
                    sx = x - 1 - k * 2 - (f % 2)
                    bild.setze(sx, BODEN_Y - 1 - ((k + f) % 3 if k else 0), dimmen(WEISS, 0.9 - k * 0.25))

        wichtel_hinten(bild, f)
        for x in range(HAUFEN_X, B):                                 # Schneehaufen
            y0 = haufen_y(x)
            bild.setze(x, y0, KANTE)
            bild.rechteck(x, y0 + 1, 1, BODEN_Y - y0 - 1, BODEN)
        if T_WACKELT <= f < T_TAUCHT:                                # es rumort im Haufen
            bild.setze(STECK_X + 1 + (f % 2) * 2, HAUFEN_OBEN - 1, KANTE)
        bild.rechteck(0, BODEN_Y, B, 1, KANTE)                       # Schneedecke
        bild.rechteck(0, BODEN_Y + 1, B, 2, BODEN)
        stieben(bild, f, T_HUPF, HAUFEN_X, BODEN_Y - 1)              # Schnee stiebt an der Kurve …
        stieben(bild, f, T_STECKT, STECK_X + 2, HAUFEN_OBEN - 1)     # … und beim Einschlag
        wichtel_vorn(bild, f)
        liste.append(bild)
    return liste
