"""Polarfuchs im Schneesturm: Dunkle Sturmnacht, der Wind jagt Schneefahnen quer durchs Bild. Links
liegt eine Schneewehe – darin zwei Augen und eine Nase, die blinzeln und sich umsehen: der
eingeschneite Polarfuchs. Die Ohren stoßen durch den Schnee, er schüttelt sich frei, steht weiß
vor dem dunklen Himmel, duckt sich und springt in hohem Bogen kopfüber in die Wehe rechts
(Mäusesprung): Schnee stiebt, nur Hinterläufe und Rute ragen heraus und zappeln. Er zieht sich
heraus, schüttelt sich, trabt zurück in seine Kuhle, legt sich hin und wird wieder zugeweht, bis
nur Augen und Nase bleiben – 255 Bilder, die Runde schließt ohne Sprung.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum ein einfarbiger dunkler Himmel, der Boden in zwei Flächen, der
Sturm aus wenigen waagerechten Strichen (gleiche Nachbarspalten) statt aus Flocken; dicht weht er
nur, solange der Fuchs in der Wehe liegt, im Sprung lässt er nach. Der Fuchs ist das einzige reine
Weiß im Bild, der Schnee ist gedämpft bläulich.
"""
from basis import B, SCHWARZ, WEISS, Bild

NAME = "polarfuchs"
TITEL = "Polarfuchs im Schneesturm"
MODELL = "Fable xhigh"

HIMMEL = (8, 12, 40)                           # dunkle Sturmnacht (große Fläche)
BODEN = (62, 74, 120)                          # Schneedecke, gedämpft
SCHNEE = (150, 165, 215)                       # Oberkante, Wehen, stiebender Schnee
SCHATTEN = (125, 138, 185)                     # Bauch und hintere Läufe des Fuchses
FAHNE_HELL = (95, 108, 160)                    # Schneefahnen im Wind
FAHNE_DUNKEL = (45, 55, 100)
FARBEN = {"w": WEISS, "t": WEISS, "s": SCHATTEN, "a": SCHWARZ, "k": SCHWARZ, "n": SCHNEE}

BODEN_Y = 13                                   # Oberkante der Schneedecke; Pfoten stehen auf Zeile 12

# ── Ablauf (Bildnummern) ───────────────────────────────────────────
T_OHREN = 42                                   # bis hier: nur Augen und Nase in der Wehe
T_FREI = 48                                    # schüttelt den Schnee ab
T_SITZT = 54                                   # setzt sich auf (von vorn)
T_STEHT = 60                                   # steht, Blick nach rechts
T_KAUERT = 72                                  # duckt sich zum Sprung
T_SPRUNG = 82                                  # Sprung, 22 Bilder
T_STECKT = 104                                 # steckt kopfüber in der Wehe rechts
T_HERAUS = 140                                 # zieht sich heraus, schüttelt sich
T_WENDET = 148                                 # sitzt kurz von vorn
T_TRAB = 154                                   # trabt zurück nach links
T_HEIM = 192                                   # sitzt in der Kuhle
T_LIEGT = 200                                  # liegt, noch weiß
T_SCHNEIT = 218                                # wird zugeweht, Zeile um Zeile von unten
T_ZU = 247                                     # ab hier wie Bild 0
SPRUNG_BILDER = T_STECKT - T_SPRUNG

# ── Lager links: Wehe über dem liegenden Fuchs, darunter die Kuhle ─
LAGER_X = 7
WEHE = [1, 2, 3, 3, 4, 5, 5, 5, 5, 5, 5, 5, 4, 3, 3, 2, 1]            # Höhe je Spalte, zugeschneit
KUHLE = [1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1]           # leeres Lager mit zwei Rändern
ZIEL_X = 44                                    # Wehe rechts, in die er springt
ZIEL = [1, 1, 2, 2, 3, 3, 3, 3, 3, 3, 2, 2, 1, 1, 1]

# ── Fuchs (Blick nach rechts): w Fell, t Rute, s Schatten, a Auge, k Nase ──
STEHT = ["...............w.w...",
         "..............wwwww..",
         ".ttt..........wwawwk.",
         "ttttt..wwwwwwwwwwww..",
         "tttttwwwwwwwwwwwww...",
         "tttttwwwwwwwwwwww....",
         ".tts..wsssssssssw....",
         "......ww.ss..ww.ss...",
         "......ww.ss..ww.ss..."]
TRAB_A = STEHT[:8] + [".....ww...ss.ww...ss."]
TRAB_B = STEHT[:8] + [".......wwss...wwss..."]
KAUERT = [".....................",
          ".....................",
          ".tt.............w.w..",
          "tttt...........wwwww.",
          "ttttt..wwwww...wwawwk",
          ".ttttwwwwwwwwwwwwwww.",
          "..ttwwwwwwwwwwwwwww..",
          "....wwssssssssswww...",
          "....www.ss....www.ss."]
AUF = ["................w.w...",               # steigt: Vorderläufe voraus, Hinterläufe gestreckt
       "...............wwwww..",
       "...........wwwwwwawwk.",
       ".......wwwwwwwwwwww...",
       ".tt.wwwwwwwwwwwwww....",
       "ttttwwwwwwwwwwww.ww...",
       "tttttwwwwwwww.....ww..",
       ".ttt.wwww.............",
       "....ww.ss.............",
       "...ww.ss.............."]
OBEN = ["........wwwwww........",              # Scheitel: gewölbter Rücken, Läufe angezogen
        ".tt..wwwwwwwwwww......",
        "ttttwwwwwwwwwwww.w.w..",
        "ttttwwwwwwwwwwwwwwwww.",
        ".tt.wwwsssss.wwwwwawwk",
        "....ww.ss....ww.wwww..",
        "....w..s....ww........"]
AB = ["..tt................",                 # taucht ab: Kopf und Vorderpfoten voran, Rute oben
      ".ttttwwww...........",
      ".ttttwwwwwww........",
      "..ttwwwwwwwwww......",
      "...ww.wwwwwwww......",
      "..ww.ss..wwwwwww.w..",
      "...........wwwwwww..",
      "............wwwwaww.",
      ".............wwwwwwk",
      "..............ww.ww.",
      "...............w..w."]
STECKT_A = [".........ttt..",                   # nur das Hinterteil ragt aus dem Schnee:
            "ww..ww..ttttt.",                   # dünne Läufe strampeln nach links, buschige Rute steht hoch
            ".w..w...ttttt.",
            "..w..w..tttt..",
            "..ww.w.ttt....",
            "..wwwwwwww....",
            "..wwwwwwww....",
            "...wwwwww.....",
            "...wwwwww.....",
            "...wwwwww.....",
            "...wwwwww.....",
            "...wwwwww....."]
STECKT_B = ["..............",                   # Läufe gerade hoch, Rute kippt nach rechts
            ".ww.ww.....tt.",
            "..w..w...ttttt",
            "..w..w..tttttt",
            "..ww.ww.tttttt",
            "..wwwwwwwttt..",
            "..wwwwwwww....",
            "...wwwwww.....",
            "...wwwwww.....",
            "...wwwwww.....",
            "...wwwwww.....",
            "...wwwwww....."]
SITZT = ["..w.....w..",                         # von vorn
         "..ww...ww..",
         "..wwwwwww..",
         ".wwawwwaww.",
         "..wwwwwww..",
         "...wwkww...",
         "..wwwwwww..",
         ".wwwswswwwt",
         ".wwwswswwtt"]

# ── Sturm: Zeile, Phase, Tempo (Pixel je Bild), Länge, hell; Umlauf 85 Spalten ──
UMLAUF = 85                                    # 255 · Tempo ist immer ein Vielfaches von 85
FAHNEN_IMMER = [(1, 0, 4, 5, 1), (4, 37, 3, 4, 0), (7, 61, 5, 6, 1), (9, 20, 3, 4, 0), (11, 70, 4, 5, 0),
                (2, 55, 5, 6, 0)]
FAHNEN_DICHT = [(0, 50, 3, 4, 0), (2, 14, 5, 6, 0), (3, 75, 4, 5, 1), (5, 30, 4, 4, 0),
                (6, 5, 3, 5, 1), (8, 44, 4, 5, 0), (10, 66, 5, 6, 1), (11, 9, 3, 4, 0),
                (4, 22, 5, 5, 0), (7, 80, 3, 4, 1)]
DICHT_AB, DICHT_BIS = 200, 40                  # Fahnen, die in dieser Zeit ins Bild kommen

# stiebender Schnee: Start, x, y, vx, vy
STAUB = ([(T_FREI + k // 2, 15 + dx, 8, dx * 0.22, -1.0 + abs(dx) * 0.1) for k, dx in enumerate((-5, 5, -2, 3, -7, 7))]
         + [(T_STECKT, 51 + dx, 10, dx * 0.3, -1.5 + abs(dx) * 0.15) for dx in (-5, -3, -1, 2, 4, 6)]
         + [(T_HERAUS + 2 + k, 48 + dx, 5, dx * 0.4, -0.6) for k, dx in enumerate((-2, 2, -1, 3))])
STAUB_DAUER = 9


def sturm(bild, f):
    for i, (zeile, phase, tempo, laenge, hell) in enumerate(FAHNEN_IMMER + FAHNEN_DICHT):
        p = (phase + tempo * f) % UMLAUF
        if i >= len(FAHNEN_IMMER):
            start = (f - p // tempo) % 255     # Bild, in dem die Fahne rechts hereinkam
            if not (start >= DICHT_AB or start < DICHT_BIS):
                continue
        y = zeile + p // 30                    # der Wind drückt sie langsam nach unten
        if y >= BODEN_Y:
            continue
        for k in range(laenge):
            bild.setze(B + 6 - p + k, y, FAHNE_HELL if hell else FAHNE_DUNKEL)


def haufen(bild, x0, hoehen, farbe, ab_zeile=0):
    for dx, h in enumerate(hoehen):
        for y in range(max(BODEN_Y - h, ab_zeile), BODEN_Y):
            bild.setze(x0 + dx, y, farbe)


def lager(bild, f):
    """Das Lager links: leere Kuhle, liegender weißer Fuchs oder zugewehte Wehe mit Augen und Nase."""
    liegt = f < T_SITZT or f >= T_LIEGT
    if not liegt:
        haufen(bild, LAGER_X, KUHLE, SCHNEE)
        return
    # ab welcher Zeile nach unten Schnee über dem Fuchs liegt (8 = ganz zu, 13 = ganz frei)
    if f < T_FREI or f >= T_ZU:
        schnee_ab = 8
    elif f < T_SITZT:
        schnee_ab = (10, 12, 13)[(f - T_FREI) // 2]                  # schüttelt von oben frei
    else:
        schnee_ab = max(8, 13 - (f - T_SCHNEIT) // 5) if f >= T_SCHNEIT else 13
    haufen(bild, LAGER_X, WEHE, WEISS)
    haufen(bild, LAGER_X, WEHE, SCHNEE, ab_zeile=schnee_ab)
    haufen(bild, LAGER_X, KUHLE, SCHNEE)
    # Ohren: 0 keine, 1 nur die Ansätze, 2 ganz
    if f < T_OHREN or f >= T_ZU:
        ohren = 0
    elif f < T_OHREN + 3 or f >= T_ZU - 3:
        ohren = 1
    else:
        ohren = 2
    if ohren:
        for dx in (5, 6, 10, 11):
            bild.setze(LAGER_X + dx, 7, WEISS)
    if ohren == 2:
        for dx in (5, 11):
            bild.setze(LAGER_X + dx, 6, WEISS)
    # Augen und Nase
    blinzelt = f in (14, 15, 34, 35, 208, 209)
    blick = 1 if 22 <= f < 30 else 0
    if not blinzelt:
        bild.setze(LAGER_X + 6 + blick, 9, SCHWARZ)
        bild.setze(LAGER_X + 10 + blick, 9, SCHWARZ)
    bild.setze(LAGER_X + 8, 11, SCHWARZ)


def sprung(bild, k):
    """Sprung in 22 Bildern: die Leibesmitte folgt einem Bogen von der Kuhle zur Wehe rechts."""
    u = k / (SPRUNG_BILDER - 1)
    cx = 15 + 30 * u
    cy = 8 - 18 * u * (1 - u)
    if k < 7:
        bild.figur(round(cx - 10), min(3, max(0, round(cy - 5))), AUF, FARBEN)
    elif k < 15:
        bild.figur(round(cx - 11), max(0, round(cy - 3)), OBEN, FARBEN)
    else:
        bild.figur(round(cx - 10), max(0, round(cy - 5)), AB, FARBEN)


def staub(bild, f):
    for start, x, y, vx, vy in STAUB:
        t = f - start
        if 0 <= t < STAUB_DAUER:
            py = y + vy * t + 0.11 * t * t
            if py < BODEN_Y:
                bild.setze(x + vx * t, py, SCHNEE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        sturm(bild, f)
        bild.rechteck(0, BODEN_Y, B, 1, SCHNEE)
        bild.rechteck(0, BODEN_Y + 1, B, 2, BODEN)
        lager(bild, f)
        vorn = None                                                  # Fuchs vor der Wehe rechts
        if T_SITZT <= f < T_STEHT:
            bild.figur(LAGER_X + 3, 4, SITZT, FARBEN)
        elif T_STEHT <= f < T_KAUERT:
            bild.figur(5, 4, STEHT, FARBEN)
        elif T_KAUERT <= f < T_SPRUNG:
            bild.figur(5, 4, KAUERT, FARBEN)
        elif T_SPRUNG <= f < T_STECKT:
            sprung(bild, f - T_SPRUNG)
            bild.rechteck(0, BODEN_Y, B, 1, SCHNEE)                  # Pfoten tauchen in den Schnee, nicht davor
        elif T_STECKT <= f < T_HERAUS:
            t = f - T_STECKT
            tief = 0 if t < 2 or t >= 33 else 1                      # sackt ein, stemmt sich am Ende hoch
            zappelt = t < 18 or t >= 26                              # dazwischen hält er kurz still
            bild.figur(ZIEL_X + 1, tief, STECKT_B if zappelt and (t // 4) % 2 else STECKT_A, FARBEN)
        elif T_HERAUS <= f < T_WENDET:
            t = f - T_HERAUS
            vorn = (31 + (1 if t >= 2 and t % 2 else 0), 4, STEHT, False)   # schüttelt sich
        elif T_WENDET <= f < T_TRAB:
            vorn = (36, 4, SITZT, False)
        elif T_TRAB <= f < T_HEIM:
            t = f - T_TRAB
            x = 31 - round(26 * t / (T_HEIM - T_TRAB - 1))
            vorn = (x, 4, TRAB_A if (t // 3) % 2 else TRAB_B, True)
        elif T_HEIM <= f < T_LIEGT:
            bild.figur(LAGER_X + 3, 4, SITZT, FARBEN)
        haufen(bild, ZIEL_X, ZIEL, SCHNEE)
        if vorn:
            x, y, zeilen, spiegeln = vorn
            bild.figur(x, y, zeilen, FARBEN, spiegeln)
            if T_HERAUS <= f < T_HERAUS + 3:                         # Schnee auf Kopf und Schnauze
                for dx, dy in ((15, 1), (16, 1), (17, 1), (18, 2)):
                    bild.setze(x + dx, y + dy, SCHNEE)
        staub(bild, f)
        liste.append(bild)
    return liste
