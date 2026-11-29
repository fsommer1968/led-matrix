"""Silvesternacht im Wohnzimmer: Draußen knallt das Feuerwerk, durchs Fenster blitzen bunte Raketen
und das Zimmer flackert in ihrer Farbe. Der schwarz-weiß gefleckte Hund schreckt aus dem Schlaf,
zittert, duckt sich und kriecht unters Sofa – im Dunkeln darunter glänzen nur noch seine Augen,
der Schwanz schaut zitternd heraus. Ein Kind im Schlafanzug kommt mit seiner Decke, legt sich vor
das Sofa und hebt die Decke an; der Hund robbt rückwärts heraus und schlüpft darunter, nur sein Kopf
schaut neben dem Kind heraus. Das Kind legt den Arm um ihn, draußen wird es ruhig, beide schlafen
ein, und das Bild verdämmert in die Nacht. Die Runde geht über ein dunkles Bild ohne Sprung in sich
über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Wand, Boden, Vorhänge und Sofa aus einfarbigen Flächen,
das Feuerwerk nur als Farbe der Fensterscheiben mit einem kleinen Funkenkreis darin (die Wand färbt
sich dabei einfarbig mit), unterm Sofa ein schwarzer Spalt, in dem der Hund nur als graue Ahnung
mit zwei Lichtpunkten zu sehen ist.
"""
from basis import (BLAU, GOLD, HAUT, HELLBLAU, HELLBRAUN, LILA, PINK, ROT, SCHWARZ, TUERKIS, WEISS,
                   Bild, dimmen, mischen)

NAME = "hund_versteckt"
TITEL = "Der Hund fürchtet das Feuerwerk"
MODELL = "Opus 5.5 hoch"

# ── Farben (große Flächen gedämpft, Figuren kräftig) ──
WAND = (14, 12, 38)                            # Wohnzimmer bei Nacht, kein Licht an
BODEN = (40, 18, 56)                           # Teppich
VORHANG = (90, 0, 28)
RAHMEN = (70, 70, 96)                          # Fensterkreuz
SIMS = (115, 115, 145)
SCHEIBE = (0, 8, 50)                           # Nachthimmel hinter der Scheibe
STERN = (255, 240, 200)
SOFA = (0, 72, 82)
SOFA_HELL = (0, 120, 130)                      # Kanten von Lehne, Armlehnen und Sitzkissen
NAHT = (0, 38, 46)
SPALT = SCHWARZ                                # Dunkel unter dem Sofa
FELL = (225, 225, 235)                         # Hund: weiß mit schwarzen Flecken (kein Braun)
FELL_SCHATTEN = (44, 44, 58)                   # sein Fell im Dunkel unterm Sofa
GLANZ = (255, 235, 140)                        # Augen glänzen im Dunkeln
HAAR = (255, 200, 0)
SCHLAFANZUG = HELLBLAU
DECKE = PINK
DECKE_RAND = (255, 120, 200)
FARBEN_RAKETE = [ROT, GOLD, (0, 220, 60), PINK, BLAU, TUERKIS, LILA]

# ── Raum ──
GRUND = 14                                     # unterste Zeile der Figuren vorn im Zimmer
BODEN_Y = 13                                   # ab hier Teppich
SCHEIBEN = ((5, 9), (11, 15))                  # zwei Scheiben (x von–bis), Zeilen 2 bis 8
SCHEIBE_Y = (2, 8)
SOFA_L, SOFA_R = 37, 60                        # Sofa samt Beinen
SPALT_X = (38, 59)                             # Spalt unterm Sofa, Zeilen 9 bis 12
SPALT_Y = (9, 12)
SPALT_GRUND = 12

# ── Ablauf (Bildnummern) ──
EIN, AUS = 3, 248                              # einblenden bis, ausblenden ab
WACH, STEHT, DUCKT, KRIECHT, HINEIN, DRUNTER = 28, 34, 56, 64, 72, 86
K_KOMMT, K_DA, K_KNIET, K_LIEGT, K_DECKE = 100, 130, 138, 144, 150
RAUS, RAUS_ENDE = 158, 176                     # Hund robbt rückwärts unter die Decke
ARM, H_SCHLAEFT_AB, K_SCHLAEFT = 184, 198, 206
# Raketen: Bild des Knalls, Farbe (Index), Mitte in der Scheibe, Stärke
RAKETEN = [(28, 0, 7, 4, 1.0), (40, 1, 13, 3, 1.0), (50, 2, 7, 5, 1.0), (58, 3, 13, 5, 1.0),
           (68, 4, 7, 3, 1.0), (78, 1, 13, 4, 1.0), (86, 6, 8, 5, 1.0), (96, 5, 13, 3, 1.0),
           (106, 0, 7, 4, 1.0), (116, 3, 13, 5, 1.0), (128, 1, 7, 3, 1.0), (140, 4, 13, 4, 0.8),
           (152, 2, 7, 4, 0.6), (166, 6, 13, 3, 0.4)]
RING = [[(0, 0)], [(0, -1), (1, 0), (0, 1), (-1, 0)],
        [(0, -2), (2, 0), (0, 2), (-2, 0), (1, -1), (1, 1), (-1, 1), (-1, -1)]]

# ── Hund (Blick nach rechts): w Fell, k schwarz, a Auge, n Nase, g Augenglanz ──
H_SCHLAEFT = [".......kk.",
              "kwkkwwwwww",
              ".wkkwwwwwn"]
H_LIEGT = [".......kk.",
           "kwkkwwwwaw",
           ".wkkwwwwwn"]
H_STEHT = [".......kk.",
           "k......waw",
           ".w.....wwn",
           ".wkkwwwww.",
           ".wkkwwwww.",
           ".w.w..w.w."]
H_DUCKT = ["......kk..",
           ".wkkwwwwaw",
           "kwkkwwwwwn",
           ".w.w..w.w."]
H_KRIECHT = [["......kk..",                    # flach auf dem Bauch, Schwanz eingeklemmt
              "kwkkwwwwaw",
              "wwkkwwwwwn"],
             ["......kk..",
              ".wkkwwwwaw",
              "kwkkwwwwwn"]]
# unterm Sofa, Kopf zum Betrachter (zwei Augen); Spalte 0–2: Schwanz schaut heraus
H_UNTER = [["w........k.k",
            ".w.......gwg",
            "..wwkkwwwwnw",
            "...wkkwwwww."],
           [".........k.k",
            "ww.......gwg",
            "..wwkkwwwwnw",
            "...wkkwwwww."]]
HUND_FARBEN = {"w": FELL, "k": SCHWARZ, "a": SCHWARZ, "n": SCHWARZ, "g": GLANZ}
SCHATTEN_FARBEN = {"w": FELL_SCHATTEN, "k": SPALT, "a": SPALT, "n": SPALT, "g": GLANZ}
HUND_X, H_UNTER_X, H_ENDE_X = 20, 35, 26

# ── Kind (Blick nach rechts): g Haar, h Haut, a Auge, s Schlafanzug, d Decke, D Deckenrand ──
K_GEHT = [[".ggg..", ".gha..", ".ghh..", ".sss..", ".ssDD.", ".sddd.", ".sddd.", ".s.s..", ".s.s..", ".h.h.."],
          [".ggg..", ".gha..", ".ghh..", ".sss..", ".ssDD.", ".sddd.", ".sddd.", ".ss...", "..s...", "..h..."]]
K_KNIEND = [".ggg..", ".gha..", ".ghh..", ".ssDD.", ".sddd.", ".sddd.", "hsss.."]
KIND_FARBEN = {"g": HAAR, "h": HAUT, "a": SCHWARZ, "s": SCHLAFANZUG, "d": DECKE, "D": DECKE_RAND}
KIND_X = 17                                    # Kopf des liegenden Kindes; Decke von 21 bis 32
DECKE_X = (21, 32)
BUCKEL_X = 25                                  # ab hier wölbt der Hund die Decke
# angehobene Ecke (ab DECKE_X[1] - 4, Zeile 10); h die Hand, darunter die dunkle Höhle
LAPPEN = ["...DDh",
          "DDDdd.",
          "ddd...",
          "dd....",
          "dd...."]
HOEHLE = [(31, 12), (32, 12), (30, 13), (31, 13), (32, 13), (30, 14), (31, 14), (32, 14)]


def anteil(f, von, bis):
    return min(1.0, max(0.0, (f - von) / (bis - von)))


def im_spalt(x, y):
    return SPALT_X[0] <= x <= SPALT_X[1] and SPALT_Y[0] <= y <= SPALT_Y[1]


def hund_zeichnen(bild, x0, grund, zeilen, augen_zu=False):
    """Hund mit unterster Zeile auf `grund`; was im Spalt unterm Sofa liegt, steht im Dunkeln."""
    y0 = grund - len(zeilen) + 1
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c == ".":
                continue
            if augen_zu and c in "ag":
                c = "w"
            x, y = x0 + dx, y0 + dy
            bild.setze(x, y, (SCHATTEN_FARBEN if im_spalt(x, y) else HUND_FARBEN)[c])


def raketen(f):
    """→ Liste (Bilder seit dem Knall k, Farbe, cx, cy, Stärke) der gerade sichtbaren Raketen."""
    return [(f - t, FARBEN_RAKETE[i], cx, cy, s) for t, i, cx, cy, s in RAKETEN if -4 <= f - t <= 5]


def knallt(f):
    return any(0 <= k <= 3 for k, *_ in raketen(f))


def in_scheibe(x, y):
    return SCHEIBE_Y[0] <= y <= SCHEIBE_Y[1] and any(a <= x <= b for a, b in SCHEIBEN)


def hintergrund(f):
    aktiv = raketen(f)
    tint_wand, tint_scheibe = None, None
    for k, farbe, cx, cy, s in aktiv:            # Widerschein des Knalls
        if 0 <= k <= 3:
            tint_scheibe = (farbe, (0.45, 0.3, 0.18, 0.08)[k] * s)
        if 0 <= k <= 1:
            tint_wand = (farbe, (0.15, 0.07)[k] * s)
    wand = mischen(WAND, tint_wand[0], tint_wand[1]) if tint_wand else WAND
    scheibe = mischen(SCHEIBE, tint_scheibe[0], tint_scheibe[1]) if tint_scheibe else SCHEIBE
    bild = Bild(wand)
    bild.rechteck(0, BODEN_Y, 64, 16 - BODEN_Y, BODEN)
    # Fenster mit Vorhängen
    bild.rechteck(2, 0, 2, 11, VORHANG)
    bild.rechteck(17, 0, 2, 11, VORHANG)
    bild.rechteck(4, 1, 13, 9, RAHMEN)
    for a, b in SCHEIBEN:
        bild.rechteck(a, SCHEIBE_Y[0], b - a + 1, SCHEIBE_Y[1] - SCHEIBE_Y[0] + 1, scheibe)
    bild.rechteck(3, 9, 15, 1, SIMS)
    ruhig = f < RAKETEN[0][0] - 6 or f > RAKETEN[-1][0] + 14
    if ruhig:                                    # zwei Sterne, wenn es still ist
        bild.setze(7, 3, dimmen(STERN, 1.0 if f % 40 < 26 else 0.5))
        bild.setze(14, 6, dimmen(STERN, 1.0 if (f + 17) % 32 < 20 else 0.5))
    for k, farbe, cx, cy, s in aktiv:            # Rakete steigt, Funkenkreis platzt
        punkte = []
        if k < 0:
            punkte = [((cx, cy - k), dimmen(GOLD, 0.6 * s))]
        elif k <= 2:
            punkte = [((cx + dx, cy + dy), WEISS if k == 0 else dimmen(farbe, s)) for dx, dy in RING[k]]
        else:
            punkte = [((cx + dx, cy + dy + k - 2), dimmen(farbe, (0.55, 0.3, 0.15)[k - 3] * s))
                      for dx, dy in RING[2] if dy >= 0 or k == 3]
        for (x, y), c in punkte:
            if in_scheibe(x, y):
                bild.setze(x, y, c)
    # Sofa
    bild.rechteck(SOFA_L + 3, 2, 18, 5, SOFA)            # Rückenlehne
    bild.rechteck(SOFA_L + 3, 2, 18, 1, SOFA_HELL)
    bild.rechteck(48, 3, 1, 4, NAHT)
    for x in (SOFA_L, SOFA_R - 2):                       # Armlehnen
        bild.rechteck(x, 4, 3, 5, SOFA)
        bild.rechteck(x, 4, 3, 1, SOFA_HELL)
    bild.rechteck(SOFA_L + 3, 7, 18, 1, SOFA_HELL)       # Sitzkissen
    bild.rechteck(SOFA_L + 3, 8, 18, 1, SOFA)
    bild.rechteck(SPALT_X[0], SPALT_Y[0], SPALT_X[1] - SPALT_X[0] + 1, 4, SPALT)
    for x in (SOFA_L, SOFA_R):
        bild.rechteck(x, SPALT_Y[0], 1, 4, HELLBRAUN)    # Beine
    return bild


def hund(bild, f):
    zittern = 1 if knallt(f) and f % 2 else 0
    if f < WACH:
        hund_zeichnen(bild, HUND_X, GRUND, H_SCHLAEFT)
    elif f < STEHT:
        hund_zeichnen(bild, HUND_X + zittern, GRUND, H_LIEGT)
    elif f < DUCKT:
        zeilen = H_STEHT
        if 40 <= f < 48:                                 # schaut zum Fenster
            zeilen = [z[::-1] for z in H_STEHT]
        hund_zeichnen(bild, HUND_X + zittern, GRUND, zeilen)
    elif f < KRIECHT:
        hund_zeichnen(bild, HUND_X + zittern, GRUND, H_DUCKT)
    elif f < HINEIN:                                     # nach hinten zum Sofa
        a = anteil(f, KRIECHT, HINEIN)
        x = round(HUND_X + 8 * a)
        hund_zeichnen(bild, x, GRUND - round(2 * a), H_KRIECHT[(f // 2) % 2])
    elif f < DRUNTER:                                    # in den Spalt
        x = round(HUND_X + 8 + (H_UNTER_X + 2 - HUND_X - 8) * anteil(f, HINEIN, DRUNTER - 1))
        hund_zeichnen(bild, x, SPALT_GRUND, H_KRIECHT[(f // 2) % 2])
    elif f < RAUS:                                       # versteckt: Augen und Schwanz
        blinzelt = (f - DRUNTER) % 34 in (20, 21)
        takt = 2 if f < RAKETEN[-1][0] + 6 else 6
        hund_zeichnen(bild, H_UNTER_X, SPALT_GRUND, H_UNTER[(f // takt) % 2], blinzelt)
    elif f < RAUS_ENDE:                                  # rückwärts heraus und unter die Decke
        a = anteil(f, RAUS, RAUS_ENDE - 1)
        x = round(H_UNTER_X + 2 + (H_ENDE_X - H_UNTER_X - 2) * a)
        grund = SPALT_GRUND + max(0, min(2, (H_UNTER_X + 2 - x) - 3))
        hund_zeichnen(bild, x, grund, H_KRIECHT[(f // 2) % 2])
    else:
        zu = f >= H_SCHLAEFT_AB or (f - RAUS_ENDE) % 26 in (12, 13)       # blinzelt, schläft ein
        hund_zeichnen(bild, H_ENDE_X, GRUND, H_SCHLAEFT if zu else H_LIEGT)


def hoehle(bild, f):
    """Unter der angehobenen Deckenecke ist es dunkel (vor dem Hund gezeichnet)."""
    if K_DECKE <= f < RAUS_ENDE:
        for x, y in HOEHLE:
            bild.setze(x, y, SPALT)


def kind(bild, f):
    """Das Kind kommt, kniet sich hin und liegt ab K_LIEGT mit der Decke vor dem Sofa."""
    k = KIND_FARBEN
    if f < K_KOMMT:
        return
    if f < K_DA:
        x = round(-6 + (KIND_X + 6) * anteil(f, K_KOMMT, K_DA))
        bild.figur(x, GRUND - 9, K_GEHT[(f // 3) % 2] if f < K_DA - 1 else K_GEHT[0], k)
        return
    if f < K_KNIET:
        bild.figur(KIND_X, GRUND - 9, K_GEHT[0], k)
        return
    if f < K_LIEGT:
        bild.figur(KIND_X, GRUND - 6, K_KNIEND, k)
        return
    # liegt: Kopf links, Kragen, Decke bis DECKE_X[1] (breitet sich erst aus)
    ende = round(DECKE_X[0] + 2 + (DECKE_X[1] - DECKE_X[0] - 2) * anteil(f, K_LIEGT, K_DECKE))
    offen = K_DECKE <= f < RAUS_ENDE
    for x in range(DECKE_X[0], min(ende, DECKE_X[1] - 5 if offen else ende) + 1):
        bild.setze(x, 12, DECKE_RAND)
        bild.rechteck(x, 13, 1, 2, DECKE)
    if offen:                                            # Ecke angehoben, die Hand hält sie
        bild.figur(DECKE_X[1] - 4, 10, LAPPEN, KIND_FARBEN)
    if f >= RAUS_ENDE:                                   # Hund darunter: Buckel, atmet
        atem = (f // 20) % 2
        bild.rechteck(BUCKEL_X + atem, 11, DECKE_X[1] - BUCKEL_X - atem + 1, 1, DECKE_RAND)
        bild.rechteck(BUCKEL_X + atem, 12, DECKE_X[1] - BUCKEL_X - atem + 1, 1, DECKE)
    if f >= ARM:                                         # Arm über dem Hund
        bild.rechteck(BUCKEL_X + 1, 11, 6, 1, SCHLAFANZUG)
        bild.setze(BUCKEL_X + 7, 11, HAUT)
    bild.rechteck(KIND_X + 3, 12, 1, 2, SCHLAFANZUG)     # Kragen
    bild.rechteck(KIND_X, 12, 1, 2, HAAR)
    bild.rechteck(KIND_X + 1, 12, 2, 2, HAUT)
    if f < K_SCHLAEFT:
        bild.setze(KIND_X + 2, 12, SCHWARZ)


def dunkel(f):
    if f < EIN:
        return (0.0, 0.35, 0.7)[f]
    if f >= AUS:
        return max(0.0, 1 - (f - AUS + 1) * 0.15) if f < 254 else 0.0
    return 1.0


def bilder():
    liste = []
    for f in range(255):
        bild = hintergrund(f)
        hoehle(bild, f)
        hund(bild, f)                                    # der Hund kriecht unter die Decke
        kind(bild, f)
        d = dunkel(f)
        if d < 1:
            for zeile in bild.px:
                for x, c in enumerate(zeile):
                    zeile[x] = dimmen(c, round(d * 4) / 4 if d else 0)
        liste.append(bild)
    return liste
